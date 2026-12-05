#!/usr/bin/env python3
"""Fetch SIF360's AMC-wise SIF AUM compilation (best-effort, secondary source).

AMFI's monthly SIF report (site/aum.json, scripts/fetch_monthly_aum.py) stays the
official industry figure and is published about a month in arrears. SIF360
(https://www.sif360.com/sif-aum) compiles AMC-wise AUM as of the latest month-end
from AMC disclosures, so it is usually a month ahead. It is provisional and
labelled as such. Output: site/aum_sif360.json. Never touches site/aum.json.
A failed fetch or a parse that does not look right leaves the previous file as it is.
"""
import html, json, re, sys, urllib.request
from datetime import datetime, timezone
from pathlib import Path

URL = "https://www.sif360.com/sif-aum"
OUT = Path(__file__).resolve().parent.parent / "site" / "aum_sif360.json"
MONTHS = {m: i for i, m in enumerate(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}


def num(s):
    m = re.search(r"-?[\d,]+(?:\.\d+)?", s or "")
    return float(m.group(0).replace(",", "")) if m else None


def cells(row):
    out = []
    for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S):
        c = re.sub(r"<!--.*?-->", "", c)
        c = html.unescape(re.sub(r"<[^>]+>", "", c)).strip()
        out.append(c)
    return out


def parse(page):
    text = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<!--.*?-->", "", page, flags=re.S)))
    text = re.sub(r"\s+", " ", text)
    m = re.search(r"managed ₹\s?([\d,]+(?:\.\d+)?) Cr as of (\d{1,2}) (\w{3})\w* (\d{4})", text)
    if not m:
        raise ValueError("headline total / date not found")
    total = float(m.group(1).replace(",", ""))
    as_of = "%04d-%02d-%02d" % (int(m.group(4)), MONTHS[m.group(3)[:3]], int(m.group(2)))
    tbl = re.search(r"<table.*?</table>", page, re.S)
    if not tbl:
        raise ValueError("table not found")
    amcs = []
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", tbl.group(0), re.S):
        c = cells(row)
        if len(c) < 8 or not c[0].isdigit():
            continue
        amcs.append({
            "rank": int(c[0]), "sif": c[1], "amc": c[2], "aum_cr": num(c[3]),
            "share_pct": num(c[4]),
            "change_cr": None if c[5] == "New" else num(c[5]),
            "change_pct": None if c[6] in ("—", "New") else num(c[6]),
            "new": c[5] == "New",
        })
    if len(amcs) < 10:
        raise ValueError("only %d AMC rows" % len(amcs))
    s = sum(a["aum_cr"] for a in amcs)
    if abs(s - total) > max(5, total * 0.005):
        raise ValueError("AMC rows add to %.0f, headline says %.0f" % (s, total))
    return {"as_of": as_of, "total_aum_cr": total, "amcs": amcs}


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (sif-tracker data check)"})
    page = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
    d = parse(page)
    if OUT.exists():
        try:
            old = json.loads(OUT.read_text())
            if old.get("as_of", "") > d["as_of"]:
                print("existing file is newer, keeping it")
                return
        except Exception:
            pass
    out = {
        "source": "SIF360 AMC-wise compilation (provisional, not AMFI)",
        "source_url": URL,
        "fetched_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        **d,
    }
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print("SIF360 AUM as of %s: Rs %.0f cr across %d AMCs" % (d["as_of"], d["total_aum_cr"], len(d["amcs"])))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("SIF360 AUM fetch failed:", e, file=sys.stderr)
        sys.exit(1)
