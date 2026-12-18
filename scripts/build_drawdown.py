#!/usr/bin/env python3
"""Build site/drawdown.json: every SIF's worst dip and the days it took to heal.

Reads site/data.json (daily NAV history, rebuilt earlier in the daily workflow) and writes
site/drawdown.json. Definitions (same as the investingtfd.com "Worst dip and days to heal" block):

  worst dip     deepest fall of the NAV from an earlier NAV high, since the fund's own launch
  trough        the date of that lowest NAV
  days to heal  calendar days from the trough until the NAV first got back to the earlier high
  gap_now       if not healed yet: how far the latest NAV still sits below that earlier high

Regular plan, growth option only. Best-effort step: a failure here must never block the NAV publish.
"""
import json
import statistics
import sys
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "site" / "data.json"
OUT = ROOT / "site" / "drawdown.json"

MIN_POINTS = 3  # same floor the tracker uses before it shows any fund


def d(s):
    y, m, dd = s.split("-")
    return date(int(y), int(m), int(dd))


def analyse(series):
    """Return the drawdown facts for one NAV series (list of {date, nav}, oldest first)."""
    peak = series[0]["nav"]
    peak_date = series[0]["date"]
    worst = 0.0
    w_peak = w_peak_date = w_trough_date = None
    for p in series:
        nav = p["nav"]
        if nav > peak:
            peak, peak_date = nav, p["date"]
        dd = nav / peak - 1.0
        if dd < worst:
            worst, w_trough_date, w_peak, w_peak_date = dd, p["date"], peak, peak_date

    last = series[-1]
    rec = {
        "first": series[0]["date"],
        "points": len(series),
        "dip": round(worst * 100, 2),
    }
    if worst == 0.0:
        rec.update(trough=None, peak=None, heal_days=None, healed=None, gap_now=None)
        return rec

    healed_on = None
    for p in series:
        if p["date"] > w_trough_date and p["nav"] >= w_peak:
            healed_on = p["date"]
            break
    rec["trough"] = w_trough_date
    rec["peak"] = w_peak_date
    if healed_on:
        rec["healed"] = healed_on
        rec["heal_days"] = (d(healed_on) - d(w_trough_date)).days
        rec["gap_now"] = None
    else:
        rec["healed"] = None
        rec["heal_days"] = None
        rec["gap_now"] = round((last["nav"] / w_peak - 1.0) * 100, 2)
    return rec


def main():
    data = json.loads(SRC.read_text(encoding="utf-8"))
    funds = {}
    for s in data.get("schemes", []):
        if s.get("plan") != "Regular":
            continue
        opt = (s.get("option") or "").lower()
        if "idcw" in opt or "dividend" in opt or "payout" in opt:
            continue
        series = [p for p in (s.get("series") or []) if p.get("nav")]
        if len(series) < MIN_POINTS:
            continue
        rec = analyse(series)
        rec["provider"] = s.get("provider")
        rec["scheme_name"] = s.get("scheme_name")
        funds[s["scheme_code"]] = rec

    if not funds:
        print("No funds to analyse; leaving drawdown.json untouched", file=sys.stderr)
        return 1

    healed_days = [f["heal_days"] for f in funds.values() if f["heal_days"] is not None]
    with_dip = [f for f in funds.values() if f["trough"]]
    troughs = Counter(f["trough"] for f in with_dip)
    low_date, low_n = troughs.most_common(1)[0] if troughs else (None, 0)

    out = {
        "as_of": data.get("generated_at_data_date"),
        "total": len(funds),
        "healed": len(healed_days),
        "median_heal_days": statistics.median(healed_days) if healed_days else None,
        "common_low": {"date": low_date, "funds": low_n},
        "funds": funds,
    }
    new = json.dumps(out, separators=(",", ":"), sort_keys=True)
    if OUT.exists() and OUT.read_text(encoding="utf-8") == new:
        print("drawdown.json unchanged")
        return 0
    OUT.write_text(new, encoding="utf-8")
    print("drawdown.json: %d funds, %d healed, median %s days" % (len(funds), len(healed_days), out["median_heal_days"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
