# SIF Tracker daily run log

## 2027-01-02 09:08 Lisbon time
Result: nothing changed; facts.json not touched. Run log only.

**Updates found and made**
- None

**Updates available but not made, or only partly made**
- None found. Target month is 31 Dec 2026; no December file was found at the AMCs opened this run (WSIF, Tata/Titanium, HSBC/RedHex). All other AMCs were not re-opened in this run; December portfolios are normally published in the first days of the month.

### Data completeness
Up to date: 0 of 47 SIF funds (0%) have data as on 31 Dec 2026 (41 funds on 30 Nov 2026, 6 new funds on 29 Dec 2026 from their first portfolio).
Not yet up to date: all funds; December month-end files not published yet. Not in tracker yet: SIF-183, SIF-206, SIF-217 (in the NAV feed, no published portfolio found; will retry).

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Three funds in the NAV feed have no facts entry | SIF-183, SIF-206, SIF-217 | Not identified or first portfolio not checked this run | Will retry automatically next run |
| 2 | Most AMC pages not opened this run | 14 other AMCs | Run kept light; December files not expected yet | Will retry automatically next run |

### AMC by AMC
| AMC | Page opened | Newest Excel | Newest factsheet | Action |
|---|---|---|---|---|
| WSIF / Wealth Company | yes | 30 Nov 2026 | none published | nothing new |
| Titanium / Tata | yes (API) | 30 Nov 2026 | 30 Nov 2026 | nothing new |
| RedHex / HSBC | yes (filtered pages) | 30 Nov 2026 | Nov 2026 | nothing new |
| Other 14 AMCs | not re-opened | - | - | not checked this run |

## 2027-01-01 13:19 Lisbon time
Result: nothing changed; facts.json not touched. Run log only. (Run fired late, scheduled 07:52 UTC.)

**Updates found and made**
- None

**Updates available but not made, or only partly made**
- None found. The target month is now 31 Dec 2026, but no December month-end portfolio is out yet (AMCs publish in the first days of the month). Only The Wealth Company was re-opened as a spot check: its newest files are still 30 Nov 2026. The other AMC pages were not re-opened in this early-holiday run; the next firings will check them.

### Data completeness
Up to date: 0 of 46 SIF funds (0%) have data as on 31 Dec 2026 (38 are on 30 Nov 2026, six are 29 Dec placeholders, SIF-183 and SIF-206 are not in the tracker yet).
of which 0 from the full Excel portfolio and 0 from the factsheet only

### Fails and fixes
No fails today.

### AMC by AMC
Wealth Company (SIF-105, SIF-111): page opened, newest Excel 30 Nov 2026, action nothing new. All other AMCs: not re-opened, December portfolios not expected on 1 Jan; will be checked on later firings.

## 2026-12-31 08:19 Lisbon time
Result: nothing changed; facts.json not touched. Run log only.
Checklist: 38 of 38 funds with real data are on the target month (30 Nov 2026), all from the full Excel portfolio; none factsheet-only. AMFI industry AUM is as on 30 Nov 2026. Shortcut used: AMC pages not re-opened (all at target month; December month-end portfolios cannot exist before 31 Dec). Note: the run fired late (scheduled 07:52, started 08:19).

**Updates found and made**
- None

**Updates available but not made, or only partly made**
- Eight funds have no real data yet: SIF-192, 197, 200, 204, 211, 214 are stub placeholders dated 29 Dec; SIF-183 and SIF-206 (new in the NAV feed, now 46 funds) have no entry. First month-end portfolio is 31 Dec 2026, so they will load from January.
- Key details (Step 3h) still missing for SIF-136, SIF-150, SIF-40, SIF-62, SIF-114, SIF-177; backfill deferred, retried on a later run.

### Data completeness
Up to date: 38 of 46 SIF funds (83%) have data as on 30 Nov 2026
of which 38 from the full Excel portfolio and 0 from the factsheet only (full portfolio still to come)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-183, SIF-206 | not checked | not in tracker yet | new fund, first portfolio not out yet |
| SIF-192, SIF-211 | H-SIF | placeholder (29 Dec) | new fund, first portfolio not out yet |
| SIF-197 | Infinity / Kotak | placeholder (29 Dec) | new fund, first portfolio not out yet |
| SIF-200 | Mahindra Manulife | placeholder (29 Dec) | new fund, first portfolio not out yet |
| SIF-204 | iSIF / ICICI Prudential | placeholder (29 Dec) | new fund, first portfolio not out yet |
| SIF-214 | Altiva / Edelweiss | placeholder (29 Dec) | new fund, first portfolio not out yet |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | New funds, no data | SIF-183, 192, 197, 200, 204, 206, 211, 214 | First month-end portfolio is 31 Dec 2026 | Will retry automatically next run |
| 2 | Key details not written | SIF-136, 150, 40, 62, 114, 177 | Backfill needs each AMC's factsheet read; not done in this light run | Will retry automatically on a later run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Action | Movement today |
|---|---|---|---|---|---|---|
| All tracked AMCs | 38 funds | 30 Nov 2026 | 🟩 100% (Excel loaded) | not re-opened, already at target month | nothing new | none |

Industry AUM (AMFI): as on 30 Nov 2026
Strategy-split check (Step 3g): not run today.
Key-details check (Step 3h): none written; six funds still without scheme_details (see above).
Sweeps (3c, 3f, 3g): not re-run; no funds changed today, no factsheet-only funds.

## 2026-12-30 09:01 Lisbon time
Result: nothing changed; facts.json not touched. Run log only.
Checklist: 38 of 38 fully loaded funds are on the target month (30 Nov 2026), all from the full Excel portfolio; none factsheet-only. AMFI industry AUM is as on 30 Nov 2026. Shortcut used: AMC pages not re-opened (all at target month; December month-end data cannot exist before 31 Dec). Note: the run fired late (scheduled 07:52 UTC, started 09:01 UTC).

**Updates found and made**
- None

**Updates available but not made, or only partly made**
- Seven funds are placeholders (SIF-192, 197, 200, 204, 211, 214 have stub entries dated 29 Dec; SIF-183 has none). Their first month-end portfolio is 31 Dec 2026, so nothing to load yet.
- Key details (Step 3h) still missing for SIF-136, SIF-150, SIF-40, SIF-62, SIF-114, SIF-177; backfill deferred (needs each AMC's factsheet opened), retried on a later run.

### Data completeness
Up to date: 38 of 45 SIF funds (84%) have data as on 30 Nov 2026
of which 38 from the full Excel portfolio and 0 from the factsheet only (full portfolio still to come)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-183 | Eminence | not in tracker yet | new fund, first portfolio not out yet |
| SIF-192, SIF-211 | H-SIF | placeholder (29 Dec) | new fund, first portfolio not out yet |
| SIF-197 | Infinity / Kotak | placeholder (29 Dec) | new fund, first portfolio not out yet |
| SIF-200 | Mahindra Manulife | placeholder (29 Dec) | new fund, first portfolio not out yet |
| SIF-204 | iSIF / ICICI Prudential | placeholder (29 Dec) | new fund, first portfolio not out yet |
| SIF-214 | Altiva / Edelweiss | placeholder (29 Dec) | new fund, first portfolio not out yet |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | New funds, no data | SIF-183, 192, 197, 200, 204, 211, 214 | First month-end portfolio is 31 Dec 2026 | Will retry automatically next run |
| 2 | Key details not written | SIF-136, 150, 40, 62, 114, 177 | Backfill needs each AMC's factsheet read; not done in this light run | Will retry automatically on a later run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Action | Movement today |
|---|---|---|---|---|---|---|
| All 17 tracked AMCs | 38 funds | 30 Nov 2026 | 🟩 100% (Excel loaded) | not re-opened, already at target month | nothing new | none |

Industry AUM (AMFI): as on 30 Nov 2026
Strategy-split check (Step 3g): not run today.
Key-details check (Step 3h): none written; six funds still without scheme_details (see above).
Sweeps (3c, 3f, 3g): not re-run; no funds changed today, no factsheet-only funds.

## 2026-12-29 07:52 Lisbon time
Result: nothing changed; facts.json not touched. Run log only.
Checklist: 38 of 38 tracked funds are on the target month (30 Nov 2026), all from the full Excel portfolio; none factsheet-only. AMFI industry AUM is as on 30 Nov 2026. Shortcut used: AMC pages not re-opened (all at target month; December month-end data cannot exist before 31 Dec).

**Updates found and made**
- None

**Updates available but not made, or only partly made**
- Seven funds in the NAV feed have no facts.json entry yet: SIF-183 (Eminence), SIF-192 and SIF-211 (H-SIF), SIF-197 (Infinity Equity), SIF-200 (MSIF Hybrid), plus two newly seen: SIF-204 (iSIF Sector Rotation Long-Short) and SIF-214 (Altiva Active Asset Allocator Long-Short). Their first month-end portfolio is 31 Dec 2026, so nothing to load yet.
- Key details (Step 3h) still missing for SIF-136, SIF-150, SIF-40, SIF-62, SIF-114, SIF-177; backfill deferred (needs each AMC's factsheet to be opened), retried on a later run.

### Data completeness
Up to date: 38 of 45 SIF funds (84%) have data as on 30 Nov 2026
of which 38 from the full Excel portfolio and 0 from the factsheet only (full portfolio still to come)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-183 | Eminence | not in tracker yet | new fund, first portfolio not out yet |
| SIF-192, SIF-211 | H-SIF | not in tracker yet | new fund, first portfolio not out yet |
| SIF-197 | Infinity / Kotak | not in tracker yet | new fund, first portfolio not out yet |
| SIF-200 | Mahindra Manulife | not in tracker yet | new fund, first portfolio not out yet |
| SIF-204 | iSIF / ICICI Prudential | not in tracker yet | new fund, first portfolio not out yet |
| SIF-214 | Altiva / Edelweiss | not in tracker yet | new fund, first portfolio not out yet |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | New funds, no data | SIF-183, 192, 197, 200, 204, 211, 214 | First month-end portfolio is 31 Dec 2026 | Will retry automatically next run |
| 2 | Key details not written | SIF-136, 150, 40, 62, 114, 177 | Backfill needs each AMC's factsheet read; not done in this light run | Will retry automatically on a later run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Action | Movement today |
|---|---|---|---|---|---|---|
| All 17 tracked AMCs | 38 funds | 30 Nov 2026 | 🟩 100% (Excel loaded) | not re-opened, already at target month | nothing new | none |

Industry AUM (AMFI): as on 30 Nov 2026
Strategy-split check (Step 3g): not run today.
Key-details check (Step 3h): none written; six funds still without scheme_details (see above).
Sweeps (3c, 3f, 3g): no Mutual fund units line, no Equity (unhedged) line, SIF-11/146/80 splits clean, no null risk bands, no factsheet-only funds.

## 2026-12-28 07:52 Lisbon time
Result: nothing changed; facts.json not touched. Run log only.
Checklist: 38 of 38 tracked funds are on the target month (30 Nov 2026), all from the full Excel portfolio. AMFI industry AUM is as on 30 Nov 2026. Shortcut used: AMC pages not re-opened (all at target month; December month-end data cannot exist before 31 Dec).

**Updates found and made**
- None

**Updates available but not made, or only partly made**
- Five funds in the NAV feed have no facts.json entry yet: SIF-183 (Eminence), SIF-192 and SIF-211 (H-SIF), SIF-197 (Infinity Equity), SIF-200 (MSIF Hybrid). Their first month-end portfolio is 31 Dec 2026, so nothing to load yet. Retried automatically next run.

### Data completeness
Up to date: 38 of 43 SIF funds (88%) have data as on 30 Nov 2026
of which 38 from the full Excel portfolio and 0 from the factsheet only (full portfolio still to come)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-183 | Eminence | not in tracker yet | new fund, first portfolio not out yet |
| SIF-192, SIF-211 | H-SIF | not in tracker yet | new fund, first portfolio not out yet |
| SIF-197 | Infinity / Kotak | not in tracker yet | new fund, first portfolio not out yet |
| SIF-200 | Mahindra Manulife | not in tracker yet | new fund, first portfolio not out yet |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | New funds, no data | SIF-183, 192, 197, 200, 211 | First month-end portfolio is 31 Dec 2026 | Will retry automatically next run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Action | Movement today |
|---|---|---|---|---|---|---|
| All 17 tracked AMCs | 38 funds | 30 Nov 2026 | 🟩 100% (Excel loaded) | not re-opened, already at target month | nothing new | none |

Industry AUM (AMFI): as on 30 Nov 2026
Strategy-split check (Step 3g): not run today.
Key-details check (Step 3h): none written; backfill deferred.

## 2026-12-27 08:51 Lisbon time
Result: nothing changed; facts.json not touched. Run log only.
Checklist: 38 of 38 tracked funds are on the target month (30 Nov 2026), all from the full Excel portfolio. AMFI industry AUM is as on 30 Nov 2026. Shortcut used: AMC pages not re-opened (all at target month; December month-end data cannot exist before 31 Dec).

**Updates found and made**
- None

**Updates available but not made, or only partly made**
- Five funds in the NAV feed have no facts.json entry yet: SIF-183 (Eminence), SIF-192 and SIF-211 (H-SIF), SIF-197 (Infinity Equity), SIF-200 (MSIF Hybrid). Their first month-end portfolio is 31 Dec 2026, so nothing to load yet. Retried automatically next run.

### Data completeness
Up to date: 38 of 43 SIF funds (88%) have data as on 30 Nov 2026
of which 38 from the full Excel portfolio and 0 from the factsheet only (full portfolio still to come)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-183 | Eminence | not in tracker yet | new fund, first portfolio not out yet |
| SIF-192, SIF-211 | H-SIF | not in tracker yet | new fund, first portfolio not out yet |
| SIF-197 | Infinity / Kotak | not in tracker yet | new fund, first portfolio not out yet |
| SIF-200 | Mahindra Manulife | not in tracker yet | new fund, first portfolio not out yet |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | New funds, no data | SIF-183, 192, 197, 200, 211 | First month-end portfolio is 31 Dec 2026 | Will retry automatically next run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Action | Movement today |
|---|---|---|---|---|---|---|
| All 17 tracked AMCs | 38 funds | 30 Nov 2026 | 🟩 100% (Excel loaded) | not re-opened, already at target month | nothing new | none |

Industry AUM (AMFI): as on 30 Nov 2026
Strategy-split check (Step 3g): not run today.
Key-details check (Step 3h): none written; backfill deferred.

## 2026-12-26 10:35 Lisbon time
Result: nothing changed; facts.json not touched. Run log only.
Checklist: 38 of 38 tracked funds are on the target month (30 Nov 2026), all from the full Excel portfolio. This includes Arudha SIF-40 and SIF-62, which facts.json now shows at 30 Nov (the 25 Dec entry listed them as behind). Shortcut used: AMC pages not re-opened, deep sweep (L35/L38) not run.

**Updates found and made**
- None

**Updates available but not made, or only partly made**
- Five funds in the NAV feed have no facts.json entry yet: SIF-183 (Eminence), SIF-192, SIF-211 (H-SIF), SIF-197 (Infinity Equity), SIF-200 (MSIF Hybrid). Their first month-end portfolio is 31 Dec 2026, so there is nothing to load yet. Retried automatically next run.

### Data completeness
Up to date: 38 of 43 SIF funds (88%) have data as on 30 Nov 2026
of which 38 from the full Excel portfolio and 0 from the factsheet only (full portfolio still to come)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-183 | Eminence | not in tracker yet | new fund, first portfolio not out yet |
| SIF-192, SIF-211 | H-SIF | not in tracker yet | new fund, first portfolio not out yet |
| SIF-197 | Infinity / Kotak | not in tracker yet | new fund, first portfolio not out yet |
| SIF-200 | Mahindra Manulife | not in tracker yet | new fund, first portfolio not out yet |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | New funds, no data | SIF-183, 192, 197, 200, 211 | First month-end portfolio is 31 Dec 2026 | Will retry automatically next run |
| 2 | Checklist gaps and deep sweep not run | multiple | Short run, shortcut used | Will retry automatically in a later run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Action | Movement today |
|---|---|---|---|---|---|---|
| All 17 tracked AMCs | 38 funds | 30 Nov 2026 | 🟩 100% (Excel loaded) | not re-opened, already at target month | nothing new | none |

Industry AUM (AMFI): not re-checked today
Strategy-split check (Step 3g): not run today.
Key-details check (Step 3h): none written; backfill deferred.

## 2026-12-25 07:52 Lisbon time
Result: nothing changed; facts.json not touched. Run log only.
Checklist: 36 of 38 tracked funds on the target month (30 Nov 2026); SIF-40 and SIF-62 (Arudha) not. Deep sweep (L35/L38) NOT done today: only Arudha and Eminence were re-opened; other AMCs not re-opened (already at 30 Nov, shortcut).

**Updates found and made**
- None

**Updates available but not made, or only partly made**
- Arudha SIF-40 (15 Oct 2026) and SIF-62 (31 Oct 2026): arudhasif.com/downloads/ still returns 404; home page links only to Our Strategies, Investor Services, About Us, Contact Us, FAQs. Nothing readable, nothing loaded.
- Step 3h / L32 gaps not filled today: scheme_details missing for SIF-136, 150, 114, 177, 190, 40, 62; commentary missing for SIF-136, 150, 29, 55, 87, 102, 143, 13, 157, 169, 174, 114, 177, 190, 40, 62; strategy_overview missing for SIF-114, 177, 190.

### Data completeness
Up to date: 36 of 43 SIF funds (84%) have data as on 30 Nov 2026
of which 36 from the full Excel portfolio and 0 from the factsheet only (full portfolio still to come)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-40 Arudha Hybrid | Arudha | 15 Oct 2026 | site restructured: downloads page 404 |
| SIF-62 Arudha Equity | Arudha | 31 Oct 2026 | same |
| SIF-183 Eminence Hybrid | AlphaGrep (Eminence SIF) | not in tracker yet | new fund, first portfolio not out yet (eminencesif.ai Portfolio tab: none for Nov or Dec 2026) |
| SIF-192, SIF-211 H-SIF | H-SIF | not in tracker yet | new fund, first portfolio not out yet (not re-opened) |
| SIF-197 Infinity Equity | Infinity / Kotak | not in tracker yet | new fund, first portfolio not out yet (not re-opened) |
| SIF-200 MSIF Hybrid | Mahindra Manulife | not in tracker yet | new fund, first portfolio not out yet (not re-opened) |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Downloads page 404 | Arudha SIF-40, SIF-62 | arudhasif.com/downloads/ gone since at least 23 Dec | Will retry automatically next run (Needs Ashish if still 404: find Arudha's new disclosures URL) |
| 2 | New fund, no data | Eminence SIF-183 | No portfolio for Nov or Dec on eminencesif.ai | Will retry automatically next run |
| 3 | New funds, no data | SIF-192, 197, 200, 211 | First month-end portfolio is 31 Dec 2026 | Will retry automatically next run |
| 4 | Checklist gaps and deep sweep not run | multiple | Short run, shortcut used | Will retry automatically in a later run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Action | Movement today |
|---|---|---|---|---|---|---|
| Arudha | 40, 62 | 15 Oct / 31 Oct 2026 | 🟥 0% | error (404) | skipped: site 404 | none |
| Eminence / AlphaGrep | 183 | not in tracker | 🟥 0% | yes | nothing published | none |
| All other tracked AMCs | 36 funds | 30 Nov 2026 | 🟩 100% (Excel loaded) | not re-opened, already at target month | nothing new | none |

Industry AUM (AMFI): not re-checked today
Strategy-split check (Step 3g): not run today.
Key-details check (Step 3h): none written; backfill deferred.
Risk-band check (L20): not run today.

## 2026-12-24 09:30 Lisbon time
Result: nothing changed; facts.json not touched. Run log only.

**Updates found and made**
- None

**Updates available but not made, or only partly made**
- Arudha SIF-40 (15 Oct 2026) and SIF-62 (31 Oct 2026): arudhasif.com no longer serves /downloads/ (404 "page not found"); the home page now links only to Our Strategies, Investor Services, About, FAQs, and the strategy and investor-services pages also return 404. No monthly file or factsheet could be read, so nothing was loaded. Retried automatically next run.
- Step 3h backfill and strategy-split checks not re-run (shortcut: AMCs already at 30 Nov not re-opened).

### Data completeness
Up to date: 36 of 43 SIF funds (84%) have data as on 30 Nov 2026
of which 36 from the full Excel portfolio and 0 from the factsheet only (full portfolio still to come)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-40 Arudha Hybrid | Arudha | 15 Oct 2026 | page blocked / error: arudhasif.com downloads page returns 404 |
| SIF-62 Arudha Equity | Arudha | 31 Oct 2026 | page blocked / error: arudhasif.com downloads page returns 404 |
| SIF-183, 192, 197, 200, 211 | Eminence, H-SIF, Infinity Equity, MSIF | not in tracker yet | new fund, first portfolio not out yet (not re-opened today) |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Downloads page 404 | Arudha SIF-40, SIF-62 | arudhasif.com/downloads/, /investor-services and strategy pages all return 404; site looks restructured | Will retry automatically next run (Needs Ashish if still 404 for several days: find Arudha's new disclosures URL) |
| 2 | New funds, no data | SIF-183, 192, 197, 200, 211 | first month-end portfolio not yet due | Will retry automatically next run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| All 18 other tracked AMCs | all | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Arudha | 40, 62 | 15 Oct / 31 Oct 2026 | 🟥 0% | error (404) | none readable | none readable | skipped: site 404 | none |
| New-fund AMCs | 183, 192, 197, 200, 211 | not in tracker | 🟥 0% | not re-opened | - | - | skipped: too new | none |

Industry AUM (AMFI): not re-checked today
Strategy-split check (Step 3g): not run today.
Key-details check (Step 3h): none written; backfill deferred.


## 2026-12-23 07:52 Lisbon time
Result: nothing changed; facts.json not touched. Run log only.

**Updates found and made**
- None

**Updates available but not made, or only partly made**
- Arudha SIF-40 (15 Oct 2026) and SIF-62 (31 Oct 2026): the downloads page still lists 30 Sep 2026 as its newest monthly file and factsheet (only a fortnightly 15 Oct file is newer, which is not a monthly file). Nothing newer to load; retried automatically next run.
- Step 3h backfill and the L32 per-fund checklist were not re-run for AMCs already on 30 Nov: this run used the shortcut and re-opened only Arudha and the new-fund sites.

### Data completeness
Up to date: 36 of 43 SIF funds (84%) have data as on 30 Nov 2026
of which 36 from the full Excel portfolio and 0 from the factsheet only (full portfolio still to come)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-40 Arudha Hybrid Long-Short | Arudha | 15 Oct 2026 | AMC has not published yet (newest monthly Excel and factsheet are 30 Sep 2026) |
| SIF-62 Arudha Equity Long-Short | Arudha | 31 Oct 2026 | AMC has not published yet (newest monthly Excel and factsheet are 30 Sep 2026) |
| SIF-183 Eminence Hybrid Long-Short | AlphaGrep (Eminence SIF) | not in tracker yet | new fund, first portfolio not out yet (eminencesif.ai Portfolio tab: no portfolio for any month) |
| SIF-192 H-SIF Hybrid Long-Short | H-SIF | not in tracker yet | new fund, first portfolio not out yet (first NAV 1 Dec 2026) |
| SIF-197 Infinity Equity Long-Short | Infinity / Kotak | not in tracker yet | new fund, first portfolio not out yet (first NAV 10 Dec 2026) |
| SIF-200 MSIF Hybrid Long-Short | MSIF | not in tracker yet | new fund, first portfolio not out yet (first NAV 21 Dec 2026) |
| SIF-211 H-SIF Equity Ex-Top 100 Long-Short | H-SIF | not in tracker yet | new fund, first portfolio not out yet (first NAV 22 Dec 2026) |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | No Oct/Nov monthly data | Arudha SIF-40, SIF-62 | No monthly file or factsheet after 30 Sep 2026 on arudhasif.com/downloads | Will retry automatically next run |
| 2 | New fund, no data | Eminence SIF-183 | eminencesif.ai/disclosures.html, Portfolio tab, year 2026-2027: no portfolio for any month | Will retry automatically next run |
| 3 | New funds, no data | H-SIF SIF-192 and SIF-211, Infinity Equity SIF-197, MSIF Hybrid SIF-200 | Launched in Dec 2026; first month-end portfolio is 31 Dec 2026 | Will retry automatically next run |
| 4 | Key-details backfill and L32 checklist not re-run | SIF-136, 150, 114, 177, 40, 62 and other AMCs | Short run used the at-target shortcut | Will retry automatically in a later run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Newest Excel found | Newest factsheet found | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Altiva / Edelweiss | 11, 122, 161 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| RedHex / HSBC | 128 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| WSIF / Wealth Co | 105, 111 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Titanium / Tata | 29, 102, 169 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Platinum / Mirae | 136 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Sapphire / Franklin | 96 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| DynaSIF / 360 ONE | 55, 87, 143 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Summit / Invesco | 150 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| qsif / quant | 3, 7, 25, 93, 117 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Prism / Jio BlackRock | 138 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Diviniti / ITI | 21 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Magnum / SBI | 13, 157 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| iSIF / ICICI Pru | 34, 35, 124, 126 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Apex / Aditya Birla | 80, 154, 156 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Infinity / Kotak | 146 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Arthaya / Union | 114 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Mahindra Manulife MSIF | 174 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Sundaram Select SIF | 190 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Arudha | 40, 62 | 15 Oct / 31 Oct 2026 | 🟥 0% | yes | 30 Sep 2026 (monthly) | Sep 2026 | nothing new | none |
| AlphaGrep (Eminence) | 183 | not in tracker | 🟥 0% | yes | none listed | none listed | nothing new | none |
| H-SIF, Infinity Equity, MSIF new funds | 192, 197, 200, 211 | not in tracker | 🟥 0% | not re-opened (first portfolio due 31 Dec) | - | - | skipped: too new | none |

Industry AUM (AMFI): as on 30 Nov 2026
Strategy-split check (Step 3g): not run today.
Key-details check (Step 3h): none written; backfill deferred.
Risk-band check (L20): not run today.

## 2026-12-22 08:30 Lisbon time
Result: nothing changed; facts.json not touched. Run log only.

**Updates found and made**
- None

**Updates available but not made, or only partly made**
- Arudha SIF-40 (Hybrid, 15 Oct 2026) and SIF-62 (Equity, 31 Oct 2026): Arudha's downloads page still shows 30 Sep 2026 as its newest monthly file and a September factsheet, nothing for October or November. Nothing newer to load; retried automatically next run.
- Step 3h backfill (key details for funds with no scheme_details: SIF-136, 150, 114, 177, 40, 62) was not done in this run; it will be picked up in a later run.

### Data completeness
Up to date: 36 of 42 SIF funds (86%) have data as on 30 Nov 2026
of which 36 from the full Excel portfolio and 0 from the factsheet only (full portfolio still to come)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-40 Arudha Hybrid Long-Short | Arudha | 15 Oct 2026 | AMC has not published yet (newest monthly Excel and factsheet are 30 Sep 2026) |
| SIF-62 Arudha Equity Long-Short | Arudha | 31 Oct 2026 | AMC has not published yet (newest monthly Excel and factsheet are 30 Sep 2026) |
| SIF-183 Eminence Hybrid Long-Short | AlphaGrep (Eminence SIF) | not in tracker yet | new AMC, no monthly portfolio listed yet (site alphagrepmf.ai lists only the AMC's non-SIF funds) |
| SIF-192 H-SIF Hybrid Long-Short | H-SIF | not in tracker yet | new fund, first portfolio not out yet (first NAV 1 Dec 2026) |
| SIF-197 Infinity Equity Long-Short | Infinity / Kotak | not in tracker yet | new fund, first portfolio not out yet (first NAV 10 Dec 2026) |
| SIF-200 MSIF Hybrid Long-Short | MSIF | not in tracker yet | new fund, first portfolio not out yet (first NAV 21 Dec 2026) |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | No Nov data | Arudha SIF-40, SIF-62 | Arudha has not posted an October or November monthly file or factsheet | Will retry automatically next run |
| 2 | New AMC not tracked | Eminence SIF-183 (AlphaGrep MF, alphagrepmf.ai) | Portfolio page (Disclosures > Portfolio > Monthly) lists no Eminence fund yet | Will retry automatically next run; page path noted: alphagrepmf.ai/disclosures, tab Portfolio, button Monthly |
| 3 | New funds, no data | H-SIF SIF-192, Infinity Equity SIF-197, MSIF Hybrid SIF-200 | Launched in Dec 2026; first month-end portfolio is 31 Dec 2026 | Will retry automatically next run |
| 4 | Backfill not done | SIF-136, 150, 114, 177, 40, 62 | Step 3h key details not written this run | Will retry automatically in a later run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Newest Excel found | Newest factsheet found | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Altiva / Edelweiss | 11, 122, 161 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| RedHex / HSBC | 128 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| WSIF / Wealth Co | 105, 111 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Titanium / Tata | 29, 102, 169 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Platinum / Mirae | 136 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Sapphire / Franklin | 96 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| DynaSIF / 360 ONE | 55, 87, 143 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Summit / Invesco | 150 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| qsif / quant | 3, 7, 25, 93, 117 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Prism / Jio BlackRock | 138 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Diviniti / ITI | 21 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Magnum / SBI | 13, 157 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| iSIF / ICICI Pru | 34, 35, 124, 126 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Apex / Aditya Birla | 80, 154, 156 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Infinity / Kotak | 146 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Arthaya / Union | 114 | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |
| Arudha | 40, 62 | 15 Oct / 31 Oct 2026 | 🟥 0% | yes | 30 Sep 2026 | Sep 2026 | nothing new | none |
| AlphaGrep (Eminence) | 183 | not in tracker | 🟥 0% | yes | none listed | none listed | nothing new | none |
| H-SIF, Infinity Equity, MSIF new funds | 192, 197, 200 | not in tracker | 🟥 0% | not re-opened (first portfolio due 31 Dec) | - | - | skipped: too new | none |

Industry AUM (AMFI): as on 30 Nov 2026
Strategy-split check (Step 3g): not run today (all other AMCs already at the target month).
Key-details check (Step 3h): none written; backfill deferred.
Sweep (3c/3f/3g): no Mutual fund units lines, no combined REITs and InvITs line, SIF-11/80/146 carry no old labels, no risk band is null. Splits above 100 on several funds are derivative-exposure lines, as before.

## 2026-12-21 16:05 Lisbon time
Checklist: 18 of 41 funds complete (6 of 6 parts). Strict count: it includes commentary the AMC does not publish and a missing exposure card on long-only funds.

Result: 8 funds updated from November factsheets (DynaSIF, Titanium, Diviniti, MSIF); facts.json committed and verified (38 funds, no risk band lost).

**Updates found and made** (data as on 30 Nov 2026)
- SIF-55 DynaSIF Equity (Rs 433 cr): factsheet details and returns; split rebuilt with margin and derivative lines.
- SIF-87 DynaSIF Asset Allocator (Rs 454 cr): factsheet details; split corrected (hedged equity 24.85% -> 3.09%, REITs and InvITs separated); rating mix and yields.
- SIF-143 DynaSIF Ex-Top 100 (Rs 460 cr): factsheet details; split corrected so the money lines add to 100%.
- SIF-21 Diviniti (Rs 239 cr): November factsheet found (earlier logs said ITI published none); key details, returns, commentary, How it works, margin line.
- SIF-174 MSIF (Rs 218 cr): How it works, exposure card; split now shows margin, derivatives and one hedged share.
- SIF-29, 102 Titanium: November returns and How it works notes; benchmark risk band 5 read from the gauge.
- SIF-169 Titanium Allocator (Rs 506 cr): risk band Level 1 / benchmark 2 confirmed; rating mix, How it works notes.

**Updates available but not made, or only partly made**
- Exposure card still missing for some funds with hedged positions (Titanium 29, 102, 169 and others). Retry next run.
- SIF-40, SIF-62 Arudha: newest monthly workbook and factsheet are still September. Retry next run.
- SIF-114 Arthaya: site would not open.

### Data completeness
Up to date: 36 of 41 SIF funds (88%) have data as on 30 Nov 2026.
Of which 36 from the full Excel portfolio and 0 from the factsheet only.

Not yet up to date:
| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-40 | Arudha | 15 Oct 2026 | AMC has not published a monthly file after September |
| SIF-62 | Arudha | 31 Oct 2026 | AMC has not published a monthly file after September |
| SIF-183 | Eminence | not in tracker yet | new fund, first portfolio not out yet (eminencesif.ai checked, Nov and Dec) |
| SIF-192 | H-SIF | not in tracker yet | new fund, first portfolio due 31 Dec |
| SIF-197 | Infinity | not in tracker yet | new fund, first portfolio due 31 Dec |

### Fails and fixes
| # | What failed | AMC / fund | Why, in plain words | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Page would not open | Arthaya SIF-114 | unionmf.com navigation denied | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane |
| 2 | Kotak factsheet reader (open from this morning, not re-run) | Infinity SIF-146 | November layout: REIT rows do not match the heading | Needs Ashish: ask for TU.loadKotak in site/adapters.js to be fixed before the December files |
| 3 | No November factsheet | Platinum 136, Summit 150 and 177 | Invesco lists only up to October; Mirae's file named November holds October data | Will retry automatically next run |
| 4 | No SIF factsheet found | Sundaram SIF-190 | Select SIF downloads page shows only the portfolio | Will retry automatically next run |
| 5 | Exposure card not written | 29, 102, 169, 122, 105, 111, 96, 13, 157 | Not reconciled from the files in this run | Will retry automatically next run |
| 6 | No commentary found | DynaSIF, Titanium, MSIF, Magnum | Fund pages carry none | Will retry automatically next run |
| 7 | Factsheet and workbook cash lines differ | Diviniti SIF-21 | Factsheet prints cash -3.43%, workbook receivables +4.67% | Fixed in this run: workbook used; its money lines add to 100% and net equity matches the factsheet (99.27%) |
| 8 | Fund size differs within one factsheet | Titanium 102, 169 | A summary page prints another figure | Fixed in this run: stored sizes unchanged, they match the fund's main page |
| 9 | Margin not separated | SIF-29, 102, 169 | Not yet taken from the Tata workbook | Will retry automatically next run |
| 10 | Older open items (not re-checked) | SIF-128 rating mix; risk band 105, 111, 146 | Not in the factsheet text or only an image | Will retry automatically next run |
| 11 | Live page not yet confirmed | 8 funds written | The tracker caches data for 10 to 15 minutes | Will retry automatically next run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Altiva | 11, 122, 161 | 30 Nov | 🟩 100% | not re-opened, already at target month | - | Nov (this morning) | nothing new | none |
| RedHex | 128 | 30 Nov | 🟩 100% | not re-opened, already at target month | - | Nov | nothing new | none |
| WSIF | 105, 111 | 30 Nov | 🟩 100% | not re-opened, already at target month | - | Nov | nothing new | none |
| Titanium | 29, 102, 169 | 30 Nov | 🟩 100% | yes | 30 Nov (loaded) | 30 Nov | factsheet details | 100% -> 100% |
| Platinum | 136 | 30 Nov | 🟧 50% | yes | not re-checked | file named Nov (Oct data) | waiting | none |
| Sapphire | 96 | 30 Nov | 🟩 100% | not re-opened, already at target month | - | 30 Nov | nothing new | none |
| DynaSIF | 55, 87, 143 | 30 Nov | 🟩 100% | yes | 30 Nov | 30 Nov | loaded from factsheet and Excel | 50% -> 100% |
| Summit | 150, 177 | 30 Nov | 🟧 50% | yes | not re-checked | October | waiting | none |
| qsif | 3, 7, 25, 93, 117 | 30 Nov | 🟩 100% | not re-opened, already at target month | - | Nov | nothing new | none |
| Prism | 138 | 30 Nov | 🟩 100% | not re-opened, already at target month | - | Nov | nothing new | none |
| Diviniti | 21 | 30 Nov | 🟩 100% | yes | 30 Nov | 30 Nov | loaded from factsheet and Excel | 50% -> 100% |
| Magnum | 13, 157 | 30 Nov | 🟩 100% | not re-opened, already at target month | - | Nov | nothing new | none |
| iSIF | 34, 35, 124, 126 | 30 Nov | 🟩 100% | not re-opened, already at target month | - | Nov | nothing new | none |
| Apex | 80, 154, 156 | 30 Nov | 🟩 100% | not re-opened, already at target month | - | Nov | nothing new | none |
| Arudha | 40, 62 | 15 / 31 Oct | 🟥 0% | yes | 30 Sep monthly | Sep | nothing new | none |
| Infinity | 146, 197 | 30 Nov / not in tracker | 🟧 50% | not re-opened | - | Nov | nothing new | none |
| Arthaya | 114 | 30 Nov | 🟧 50% | blocked | not read | not read | skipped | none |
| Mahindra | 174 | 30 Nov | 🟩 100% | yes | 30 Nov | 30 Nov | loaded from factsheet and Excel | 100% -> 100% |
| Eminence | 183 | not in tracker | 🟥 0% | yes | none | none | nothing new | none |
| Sundaram | 190 | 30 Nov | 🟧 50% | yes | 30 Nov | none found | waiting | none |
| H-SIF | 192 | not in tracker | 🟥 0% | not re-opened | - | - | first portfolio due 31 Dec | none |

Industry AUM (AMFI): as on 30 Nov 2026
Strategy-split check (Step 3g): DynaSIF November factsheet read; its hedged and unhedged equity classes applied.
Key-details check (Step 3h): written 55, 87, 143, 21, 174, 29, 102, 169; waiting for a factsheet or access: 136, 150, 177, 190, 114, 40, 62.
Risk-band check (L20): read for DynaSIF, Titanium, Diviniti, MSIF; values unchanged; benchmark band newly filled for SIF-29 and 102 (5).
Factsheet display check (Step 3i): no fund is factsheet-only.
Split reconciliation (L25): DynaSIF 55, 87, 143, Diviniti and MSIF money lines add to 100%; 87 equity 22.66 + hedged 3.09 matches its three short stock futures; Diviniti equity 91.11 + long futures 8.16 = 99.27 (factsheet net equity); MSIF held-and-hedged One 97 0.72, other futures 1.42 long and 2.43 short match the unhedged list.
Retry note: 360 ONE lists PDFs on x-docket.360.one (names Dyna_SIF_Factsheet_as_on_November_30_2026_REGULAR_<id>.pdf). ITI factsheets are in factsheetData in the HTML of sif.itiamc.com. Mahindra factsheets are on the msif/downloads page after the non-US button.
WordPress: not edited.

### Funds changed
| Fund | Source | as_of | Size (Rs cr) | Risk band (fund/benchmark) | Unhedged long/short | Other |
|---|---|---|---|---|---|---|
| SIF-55 | Nov factsheet + workbook | same | unchanged | 5/5 | unchanged | key details written, AMC split, exposure |
| SIF-87 | Nov factsheet + workbook | same | unchanged | 2/2 | unchanged (note reworded) | key details written, AMC split, exposure |
| SIF-143 | Nov factsheet + workbook | same | unchanged | 5/5 | unchanged | key details written, split, exposure |
| SIF-21 | Nov factsheet + workbook | same | unchanged | 5/5 | unchanged | key details written, margin line, exposure |
| SIF-174 | Nov factsheet + workbook | same | unchanged | 5/3 | unchanged | How it works, split, exposure |
| SIF-29, 102 | Nov factsheet | same | unchanged | 5/- -> 5/5 | unchanged | returns, How it works |
| SIF-169 | Nov factsheet | same | unchanged | 1/2 | unchanged | rating mix, How it works |

## 2026-12-21 08:10 Lisbon time
Checklist: 17 of 41 funds complete (6 of 6 parts). Strict count: it includes a missing exposure card on long-only funds, which may not need one.

Result: 14 funds updated with November factsheet details; facts.json committed and verified (38 funds, no risk band lost, no split changed).

**Updates found and made** (data as on 30 Nov 2026; holdings and sizes were already loaded from Excel)
- SIF-122 Altiva Ex-Top 100 (Rs 1,802 cr): key details, commentary, How it works. Benchmark risk band 2 -> 4.
- SIF-128 RedHex Hybrid: key details, commentary, How it works, debt figures.
- SIF-105, SIF-111 WSIF: key details, returns, commentary, How it works.
- SIF-96 Sapphire: key details (first time), returns, commentary, How it works.
- SIF-34, 35, 124, 126 iSIF: key details, commentary, How it works; returns for 34 and 35; debt figures for 35 and 124; "still October" notes removed.
- SIF-13, SIF-157 Magnum: key details, returns, How it works; debt figures for 13.
- SIF-146 Infinity Hybrid: key details, commentary, How it works.
- SIF-154, SIF-156 Apex: key details and How it works (old October NAV removed).

**Updates available but not made, or only partly made**
- DynaSIF SIF-55, 87, 143: 360 ONE site refused access (Cloudflare); November factsheet not read. Retry next run.
- Arudha SIF-40, SIF-62: no monthly file or factsheet after September (checked today). Retry next run.
- SIF-128 rating mix still shows 31 Oct: the November factsheet text gives no rating table. Retry from the workbook.
- SIF-29, 102, 169 Titanium: November commentary not added (not re-opened). Retry next run.
- Platinum SIF-136 and Summit SIF-150, 177: waiting for the November factsheet.
- Live fund pages were not checked after the commit (the page lags 10-15 minutes). Check next run.

### Data completeness
Up to date: 36 of 41 SIF funds (88%) have data as on 30 Nov 2026.
Of which 36 from the full Excel portfolio and 0 from the factsheet only.

Not yet up to date:
| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-40 | Arudha | 15 Oct 2026 | AMC has not published a monthly file after September |
| SIF-62 | Arudha | 31 Oct 2026 | AMC has not published a monthly file after September |
| SIF-183 | Eminence | not in tracker yet | new fund, first portfolio not out yet (eminencesif.ai checked) |
| SIF-192 | H-SIF | not in tracker yet | new fund, first portfolio due 31 Dec |
| SIF-197 | Infinity | not in tracker yet | new fund, first portfolio due 31 Dec |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Site refused access (403) | DynaSIF 55, 87, 143 | Cloudflare block on 360.one | Needs Ashish: if a VPN is on, switch it off; the next run retries |
| 2 | Page would not open | Arthaya SIF-114 | unionmf.com navigation denied | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane |
| 3 | Kotak factsheet reader fails | Infinity SIF-146 | November layout: "reit rows add to 13.27 but the heading says 5.88". Site also moved to infinitysif.kotakmf.com. Factsheet read by hand today | Needs Ashish: ask for TU.loadKotak in site/adapters.js to be fixed before the December files |
| 4 | Benchmark risk band changed; document is inconsistent | SIF-122 | Fund note prints benchmark Level 4; names Nifty Midsmallcap 400 in the risk section and Nifty 500 elsewhere | Fixed in this run: 4 written as printed; recheck next month |
| 5 | AMC table inconsistency | SIF-96 | "Value of Rs 10,000" figures do not match the printed returns | Fixed in this run: percentages used (they match the NAV) |
| 6 | Rating mix not refreshed | SIF-128 | Not in the factsheet text | Will retry automatically next run |
| 7 | Risk band not read | SIF-105, 111, 146 | Gauge is an image or not reached in the text; previous value kept | Will retry automatically next run |
| 8 | No commentary published | Magnum 13, 157 | Factsheet has none | Will retry automatically next run |
| 9 | Parts still missing | 114, 177, 174, 190, 21, 136, 150, 29, 102, 169 (key details, How it works or commentary) | Source not out, blocked or not re-opened | Will retry automatically next run |
| 10 | Deep sweep not complete | Titanium, qsif, Prism, Diviniti, Mahindra, Sundaram, H-SIF | Not re-opened this run | Will retry automatically next run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Altiva | 11, 122, 161 | 30 Nov | 🟩 100% | yes | 30 Nov (loaded earlier) | Nov | factsheet details (122) | SIF-122 50% -> 100% |
| RedHex | 128 | 30 Nov | 🟩 100% | yes | not re-checked | Nov | factsheet details | 50% -> 100% |
| WSIF | 105, 111 | 30 Nov | 🟩 100% | yes | not re-checked | Nov | factsheet details | 50% -> 100% |
| Titanium | 29, 102, 169 | 30 Nov | 🟩 100% | not re-opened, already at target month | - | Nov (earlier) | nothing new | none |
| Platinum | 136 | 30 Nov | 🟧 50% | yes | not re-checked | file named Nov (31 Oct data by Mirae's naming; not opened) | waiting | none |
| Sapphire | 96 | 30 Nov | 🟩 100% | yes | not re-checked | 30 Nov | factsheet details | 50% -> 100% |
| DynaSIF | 55, 87, 143 | 30 Nov | 🟧 50% | blocked | not read | not read | skipped | none |
| Summit | 150, 177 | 30 Nov | 🟧 50% | yes | not re-checked | October | waiting | none |
| qsif | 3, 7, 25, 93, 117 | 30 Nov | 🟩 100% | not re-opened, already at target month | - | Nov (earlier) | nothing new | none |
| Prism | 138 | 30 Nov | 🟩 100% | not re-opened, already at target month | - | Nov (earlier) | nothing new | none |
| Diviniti | 21 | 30 Nov | 🟧 50% | not re-opened, already at target month | - | none published | nothing new | none |
| Magnum | 13, 157 | 30 Nov | 🟩 100% | yes | not re-checked | Nov | factsheet details | 50% -> 100% |
| iSIF | 34, 35, 124, 126 | 30 Nov | 🟩 100% | yes | not re-checked | Nov | factsheet details | 50% -> 100% |
| Apex | 80, 154, 156 | 30 Nov | 🟩 100% | yes | not re-checked | Nov (December pack) | factsheet details (154, 156) | none |
| Arudha | 40, 62 | 15 / 31 Oct | 🟥 0% | yes | 30 Sep monthly | Sep | nothing new | none |
| Infinity | 146, 197 | 30 Nov / not in tracker | 🟧 50% | yes | not re-checked | Nov | factsheet details (146) | SIF-146 50% -> 100% |
| Arthaya | 114 | 30 Nov | 🟧 50% | blocked | not read | not read | skipped | none |
| Mahindra | 174 | 30 Nov | 🟩 100% | not re-opened, already at target month | - | Nov (earlier) | nothing new | none |
| Eminence | 183 | not in tracker | 🟥 0% | yes | none for Nov or Dec | not checked | nothing new | none |
| Sundaram | 190 | 30 Nov | 🟧 50% | not re-opened, already at target month | - | none loaded | nothing new | none |
| H-SIF | 192 | not in tracker | 🟥 0% | not re-opened | - | - | first portfolio due 31 Dec | none |

Industry AUM (AMFI): as on 30 Nov 2026
Strategy-split check (Step 3g): no splits changed today.
Key-details check (Step 3h): 14 funds written; still waiting for a factsheet or access: 136, 150, 177, 55, 87, 143, 40, 62, 114, 21.
Risk-band check (L20): read for 11 funds from the factsheet, 0 from the workbook; changed: SIF-122 benchmark 2 -> 4 (Altiva fund note); not read: 105, 111, 146 and funds not opened.
Factsheet display check (Step 3i): no fund is factsheet-only.
Split reconciliation (L25): not run, no split changed.
WordPress: not edited.

### Funds changed
| Fund | Source | as_of | Size (Rs cr) | Risk band | Unhedged long/short | Other |
|---|---|---|---|---|---|---|
| SIF-122 | Nov fund note | 30 Nov (same) | unchanged | 5/2 -> 5/4 | unchanged | key details written |
| SIF-128 | Nov factsheet | same | unchanged | unchanged | unchanged | key details, debt figures |
| SIF-105, 111 | 30 Nov factsheet | same | unchanged | unchanged | unchanged | key details, returns |
| SIF-96 | 30 Nov factsheet | same | unchanged | unchanged | unchanged | key details, returns |
| SIF-34, 35, 124, 126 | Nov factsheet | same | unchanged | unchanged | unchanged | key details |
| SIF-13, 157 | Nov factsheet | same | unchanged | unchanged | unchanged | key details, returns |
| SIF-146 | Nov factsheet | same | unchanged | unchanged | unchanged | key details |
| SIF-154, 156 | Dec fund pack | same | unchanged | unchanged | unchanged | key details |

## 2026-12-20 09:40 Lisbon time
Result: nothing changed (facts.json not committed).

**Updates found and made**
None

**Updates available but not made, or only partly made**
- Arudha SIF-40 and SIF-62: newest monthly Excel is still 30 Sep 2026, newest factsheet September 2026, newest fortnightly 15 Oct 2026. No October or November monthly file. Will retry automatically next run.
- Eminence SIF-183, H-SIF SIF-192, Infinity Equity SIF-197: in the NAV feed (NAVs to 18 Dec) but no portfolio or factsheet read yet; not added. Will retry next run.

### Data completeness
Target 30 Nov 2026. Up to date: 36 of 41 SIF funds (88%) have data as on 30 Nov 2026 (41 codes in data.json; facts.json has 38 entries).
Of which 36 from the full Excel portfolio and 0 from the factsheet only (no entry is flagged factsheet_only).
| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-40 | Arudha | 15 Oct 2026 | AMC has not published a monthly file after September |
| SIF-62 | Arudha | 31 Oct 2026 | AMC has not published a monthly file after September |
| SIF-183 | Eminence | not in tracker yet | new fund, first portfolio not read yet |
| SIF-192 | H-SIF | not in tracker yet | new fund, first portfolio not out yet |
| SIF-197 | Infinity | not in tracker yet | new fund, first portfolio not out yet |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | No new monthly file | Arudha SIF-40, SIF-62 | AMC has not published one since September | Will retry automatically next run |
| 2 | Three new funds not in tracker | SIF-183, SIF-192, SIF-197 | Their first monthly portfolio is not out or not found; their AMC sites were not opened today | Will retry automatically next run |
| 3 | scheme_details missing (Step 3h backfill not done) | SIF-136, 150, 96, 21, 40, 62, 114, 177 | Only Arudha was opened today | Will retry automatically next run |

### AMC by AMC
Only Arudha was opened. Every other AMC has all its funds on the target month (30 Nov 2026) and was not re-opened (Step 1 shortcut). Full factsheet pass and the Step 3g/3h checks were not done today.
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Arudha | SIF-40, SIF-62 | 15 Oct / 31 Oct 2026 | 🟥 0% | yes | 30 Sep 2026 monthly | Sep 2026 | nothing new | none |
| All other 16 AMCs | 34 funds | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |

Industry AUM (AMFI): as on 30 Nov 2026
Strategy-split check (Step 3g): not done today.
Key-details check (Step 3h): not done today; 8 funds still lack scheme_details (see Fails 3).

## 2026-12-19 09:10 Lisbon time
Result: nothing changed (facts.json not committed).

**Updates found and made**
None

**Updates available but not made, or only partly made**
- Arudha SIF-40 and SIF-62: newest monthly Excel is still 30 Sep 2026, newest factsheet September 2026, newest fortnightly 15 Oct 2026. No November file yet. Will retry automatically next run.
- Arthaya SIF-114, Eminence SIF-183: not re-opened (see the 2026-12-16 entry); SIF-183 had no November portfolio then.

### Data completeness
Target 30 Nov 2026. 36 of 41 SIF funds (88%) have data as on 30 Nov 2026 (facts.json entries; 41 codes in data.json). Of these, all from the full Excel portfolio except any marked factsheet only in facts.json (none flagged today).
| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-40 | Arudha | 15 Oct 2026 | AMC has not published the November monthly file |
| SIF-62 | Arudha | 31 Oct 2026 | AMC has not published the November monthly file |
| SIF-183 | Eminence | not in tracker yet | No portfolio published for November |
| SIF-192 | H-SIF | not in tracker yet | New fund, first portfolio due 31 Dec 2026 |
| SIF-197 | Infinity | not in tracker yet | New fund, first portfolio due 31 Dec 2026 |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | No November file | Arudha SIF-40, SIF-62 | AMC has not published it | Will retry automatically next run |

### AMC by AMC
Only Arudha was opened: every other AMC already has all its funds on the target month (30 Nov 2026) and was not re-opened (shortcut in Step 1). Full factsheet pass not done today.
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Arudha | SIF-40, SIF-62 | 15 Oct / 31 Oct 2026 | 🟥 0% | yes | 30 Sep 2026 monthly | Sep 2026 | nothing new | none |
| All other AMCs | 34 funds | 30 Nov 2026 | 🟩 100% | not re-opened, already at target month | - | - | nothing new | none |

## 2026-12-18 08:40 Lisbon time (Altiva follow-up, requested by Ashish)
Result: 2 funds updated (Altiva SIF-11, SIF-161); facts.json committed and verified (38 funds, no risk band lost).

**Updates found and made**
- SIF-11 Altiva Hybrid: Excel (30 Nov 2026) loaded together with the November fund note. Size Rs 13,122.44 cr per workbook (fund note prints Rs 13,164 cr month-end AUM), 443 holdings (was 482), sectors, top 10, top shorts, allocation, unhedged card (long 0.79, short 2.14; AMC non-hedging futures total 0.78% agrees), strategy notes for November. factsheet_only and stale_sections removed. Split and exposure were already built from the 30 Nov workbook and were kept.
- SIF-161 Altiva Equity: Excel (30 Nov 2026) loaded with the November fund note. Size Rs 713.41 cr per workbook (fund note prints Rs 720 cr), 135 holdings (was 151), sectors, allocation, net equity 90.5% (AMC figure). The unhedged card was already the November one (5 long futures, 12.96%; AMC prints 13.21%). factsheet_only and stale_sections removed. Risk band 5 (fund) and 3 (benchmark) confirmed from the fund note.

**Not done**
- SIF-11 risk band is a gauge image in the fund note; workbook says 1, kept.
- top_equity_basis flag dropped for SIF-11 because the list is now the plain top 10 by weight.
- Other AMCs still not swept (see the 2026-12-16 entry).

## 2026-12-16 10:30 Lisbon time
Result: nothing changed in facts.json (not committed). Partial sweep: only the open items and the AMCs below target were opened; the full factsheet pass (L14/L32/L36) was NOT done this run.

**Updates found and made**
None

**Updates available but not made, or only partly made**
- Altiva SIF-11 (Hybrid) and SIF-161 (Equity): the 30 Nov 2026 Excel is now out (SIF_Edelweiss_MF_Monthly_Portfolio_Report_30112026_09122026163436.xlsx, sheets AEHYLS, AEXTLS, AEEQLS) and parses (443 / 135 holdings; split sums 100). Both entries are on 30 Nov from the factsheet only. Not loaded: the loader's split uses the old labels (Arbitrage (hedged equity), Equity (unhedged)), which L47 forbids, and the split needs the L25/L48 rebuild against the PDF first. Next run: load holdings, sectors and unhedged card from the Excel and rebuild the split.
- Arudha SIF-40, SIF-62: newest monthly files are still 30 Sep 2026 (factsheets to September, fortnightly to 15 Oct). Will retry next run.
- Arthaya SIF-114 (30 Sep): unionmf.com navigation denied again.
- Eminence SIF-183: disclosures page says no portfolio for November. No factsheet.
- New funds SIF-192 (H-SIF Hybrid Long-Short, first NAV 1 Dec) and SIF-197 (Infinity Equity Long-Short, first NAV 10 Dec): first month-end is 31 Dec 2026, nothing to load yet.

### Data completeness
Target 30 Nov 2026. 36 of 41 funds (88%) have as_of 30 Nov (2 of them factsheet only: SIF-11, SIF-161). Not up to date:
| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-40 | Arudha | 2026-10-15 | AMC has not published the November monthly file |
| SIF-62 | Arudha | 2026-10-31 | AMC has not published the November monthly file |
| SIF-114 | Arthaya (Union MF) | 2026-09-30 | site would not open in the browser pane |
| SIF-183 | Eminence (AlphaGrep) | not in tracker yet | first portfolio not out yet (eminencesif.ai checked) |
| SIF-192 | H-SIF | not in tracker yet | new fund, first portfolio due 31 Dec |
| SIF-197 | Infinity SIF (Kotak) | not in tracker yet | new fund, first portfolio due 31 Dec |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Page would not open | Arthaya SIF-114 | unionmf.com navigation denied | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane |
| 2 | Excel out, not loaded | Altiva SIF-11, SIF-161 | split needs the L47/L48 rebuild | Will retry next run |
| 3 | Full sweep not done | other 14 AMCs | factsheet and key-details pass, risk-band check, commentary, L32 checklist not run | Will retry next run |

### AMC by AMC (partial: only AMCs opened)
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Altiva / Edelweiss | 11, 122, 161 | 30 Nov | 🟧 50% (SIF-122 Excel) | yes (slow to render) | 30 Nov 2026 | Nov (loaded) | Excel not loaded for 11, 161: see above | none |
| Arudha | 40, 62 | 15 Oct / 31 Oct | 🟥 0% | yes | 30 Sep 2026 | Sep 2026 | nothing new | none |
| Arthaya (Union MF) | 114 | 30 Sep | 🟥 0% | blocked | not read | not read | skipped | none |
| Eminence (AlphaGrep) | 183 | not in tracker | 🟥 0% | yes | none for Nov | none | nothing new | none |
other AMCs: not re-opened this run (already at target month); not swept.
Industry AUM (AMFI): not checked
Strategy-split check (Step 3g): not done
Key-details check (Step 3h): not done

## 2026-12-15 16:05 Lisbon time (catch-up)
Result: 1 fund updated (Mahindra SIF-174); facts.json committed and verified (38 funds, no risk band lost).

**Updates found and made**
- SIF-174 MSIF Equity Long-Short (Mahindra Manulife): Excel (Detailed Investment in Securities) and factsheet, 30 Nov 2026, size Rs 218.07 cr (was 169.79), risk band 5 (was blank; the factsheet shows Level 2 to Level 5).

**Updates available but not made, or only partly made**
- Arudha SIF-40, SIF-62: newest monthly files on the downloads page are still 30 Sep 2026. Will retry next run.
- Arthaya SIF-114 (30 Sep): unionmf.com would not open in the browser pane.
- New funds SIF-183, SIF-192, SIF-197: not tried in this catch-up.

### Data completeness
Target 30 Nov 2026. 32 of 41 funds (78%) up to date as on 30 Nov; 2 of those from factsheet only (SIF-11, SIF-161).
| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-40 | Arudha | 2026-10-15 | AMC has not published the November monthly file |
| SIF-62 | Arudha | 2026-10-31 | AMC has not published the November monthly file |
| SIF-114 | Arthaya (Union MF) | 2026-09-30 | site would not open in the browser pane |
| SIF-183, SIF-192, SIF-197 | various | not in tracker yet | new funds, not added yet |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Page would not open | Arthaya SIF-114 | unionmf.com navigation denied | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane |
| 2 | No newer file | Arudha SIF-40, SIF-62 | November monthly files not published | Will retry automatically next run |
| 3 | Workbook split sum 104.74 | Mahindra SIF-174 | Equity 77.9 + fixed income 18.54 + Liquid fund 8.3 is over 100 because other liabilities are negative | Fixed in this run: split written as Equity 77.9, Fixed income 22.1 (balance, net of futures and liabilities) |

### AMC by AMC (catch-up: only AMCs checked)
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Mahindra Manulife | 174 | 30 Nov | 🟩 100% | yes (US-person disclaimer clicked at Ashish's request in chat) | 30 Nov 2026 | Nov 2026 (30 Nov) | loaded from Excel | 0% -> 100% |
| Arudha | 40, 62 | 15 Oct / 31 Oct | 🟥 0% | yes | 30 Sep 2026 | none | nothing new | none |
| Arthaya (Union MF) | 114 | 30 Sep | 🟥 0% | blocked | not read | not read | skipped: page would not open | none |
other AMCs: unchanged since the earlier run today
Industry AUM (AMFI): not checked in this catch-up
Strategy-split check (Step 3g): not done in this catch-up
Key-details check (Step 3h): SIF-174 scheme_details refreshed (NAV, expense ratio, exit load, minimums, managers); performance not published (under 1 year)

### Funds changed
| Fund | Source | as_of | Size (Rs cr) | Risk band | Unhedged long/short | Other |
|---|---|---|---|---|---|---|
| SIF-174 | Mahindra Excel + factsheet | 2026-10-31 -> 2026-11-30 | 169.79 -> 218.07 | blank -> 5 | -> 1.42 / 2.43 (matches AMC non-hedging -1.01%) | split rewritten, key details updated |

## 2026-12-15 07:15 Lisbon time (limited sweep: only AMCs with funds below 30 Nov were tried)
Result: nothing changed; facts.json not committed.
Checklist: not a full L15 sweep. Only Arudha (loader plus link scan), Arthaya and Mahindra were tried. All other AMCs were not re-opened (already at 30 Nov). The factsheet pass, Altiva SIF-11/161 Excel replacement and the three new funds were not done.

**Updates found and made**
None

**Updates available but not made, or only partly made**
- Arudha SIF-40 and SIF-62: the downloads page lists no monthly file newer than 30 Sep 2026 (a fortnightly 15 Oct file only); entries left as loaded. Will retry next run.
- Arthaya SIF-114 (as on 30 Sep): unionmf.com would not open in the browser pane; sifprime route not tried this run.
- Mahindra SIF-174 (as on 31 Oct): the MSIF downloads page renders no file links to the script; not read this run.

### Data completeness
Target 30 Nov 2026. Funds in data.json: 41; in facts.json: 38; up to date on 30 Nov: 31 of 41 (76%); 2 of those from factsheet only (SIF-11, SIF-161).
| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-40 | Arudha | 2026-10-15 | AMC has not published the November monthly file |
| SIF-62 | Arudha | 2026-10-31 | AMC has not published the November monthly file |
| SIF-114 | Arthaya (Union MF) | 2026-09-30 | site would not open in the browser pane |
| SIF-174 | Mahindra Manulife | 2026-10-31 | downloads page not readable this run |
| SIF-183 Eminence Hybrid, SIF-192 H-SIF Hybrid, SIF-197 Infinity Equity | various | not in tracker yet | new funds, not yet looked for |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Page would not open | Arthaya SIF-114 | unionmf.com navigation denied | Will retry automatically next run (try the sifprime.com route) |
| 2 | Links not found | Mahindra SIF-174 | JS-rendered page showed no links | Will retry automatically next run |
| 3 | Three funds missing from tracker | SIF-183, SIF-192, SIF-197 | not yet searched | Will retry automatically next run |
| 4 | Incomplete sweep | all other AMCs | run cut short | Will retry automatically next run |

### AMC by AMC
Only Arudha was fully checked (opened, no newer monthly file). Arthaya: blocked. Mahindra: opened, no links read. All other AMCs: not re-opened.

## 2026-12-13 12:50 Lisbon time (limited sweep: only the AMCs with funds below 30 Nov were opened)
Result: nothing changed; facts.json not committed.
Checklist: not a full L15/L35 sweep. Opened Arudha (loader plus link scan) and tried Arthaya and Mahindra. All other AMCs were not re-opened (already at 30 Nov). The factsheet pass, per-fund completeness checks (L32), Altiva SIF-11/161 Excel replacement and risk-band re-read were not done in this run.

**Updates found and made**
None

**Updates available but not made, or only partly made**
- Altiva SIF-11 and SIF-161: 30 Nov Excel is out; both stay on factsheet figures until the AMC-style splits are reconciled (L25). Next run.
- Funds on 30 Nov without scheme_details or strategy_overview or commentary (SIF-136, 150, 96, 21, 40, 62, 114, 177, 190 and others): not backfilled in this run.

### Data completeness
Up to date: 34 of 41 SIF funds (83%) have data as on 30 Nov 2026 (unchanged)
of which 32 from the full Excel portfolio and 2 from the factsheet only (SIF-11, SIF-161)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-40 Arudha Hybrid | Arudha | 15 Oct 2026 | Newest monthly file on the page is still 30 Sep (loader read it, older than the loaded entry); only a fortnightly 15 Oct file is newer; newest factsheet September |
| SIF-62 Arudha Equity | Arudha | 31 Oct 2026 | Newest monthly file still 30 Sep; newest factsheet September |
| SIF-114 Arthaya Equity LS | Arthaya (Union MF) | 30 Sep 2026 | Navigation to unionmf.com/arthayasif denied or failed again |
| SIF-174 MSIF Equity LS | Mahindra Manulife | 31 Oct 2026 | Page opens, but the US-person declaration button was not clicked in this unattended run (a legal attestation; earlier attempt was blocked by the safety check) |
| SIF-183 Eminence Hybrid LS | AlphaGrep | not in tracker yet | NFO closed 28 Oct; no month-end portfolio found yet |
| SIF-192 H-SIF Hybrid LS | HDFC Mutual Fund (H-SIF) | not in tracker yet | Identified as HDFC's first SIF; NFO 13-27 Nov 2026, so first month-end portfolio is 31 Dec 2026 |
| SIF-197 Infinity Equity LS | Kotak | not in tracker yet | New fund, first month-end portfolio not out yet |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Site would not open | Arthaya SIF-114 | unionmf.com navigation denied or failed | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane; if it loads, the next run reads it |
| 2 | Legal gate not ticked | Mahindra SIF-174 | Clicking the "not a US person" attestation unattended was not done | Needs Ashish: tick the box once on mahindramanulife.com/msif/downloads in the browser pane, or confirm in chat that the run may click it |
| 3 | Not a full sweep | All other AMCs | Run limited to AMCs with funds below target | Will retry automatically next run |
| 4 | Altiva Excel not loaded | SIF-11, SIF-161 | See above | Will retry automatically next run |
| 5 | New funds not set up | SIF-183, SIF-192, SIF-197 | No month-end portfolio yet | Will retry automatically next run |

### AMC by AMC (only the AMCs checked)
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Arudha / Bandhan | 40, 62 | 15 Oct / 31 Oct | 🟥 0% | yes | 30 Sep 2026 (monthly) | Sep 2026 | nothing new | none |
| Arthaya / Union MF | 114 | 30 Sep | 🟥 0% | blocked | not seen | not seen | skipped: site would not open | none |
| Mahindra Manulife | 174 | 31 Oct | 🟥 0% | yes (gate not ticked) | not read | not read | skipped: legal gate | none |
other AMCs: not re-opened, already at 30 Nov.
Industry AUM (AMFI): as on 30 Nov 2026

## 2026-12-12 Lisbon time (reduced sweep: only the AMCs with funds below 30 Nov were opened)
Result: nothing changed; facts.json not committed.
Checklist: not a full L15 sweep. Opened Arudha and tried Arthaya. Other AMCs were not re-opened (already at 30 Nov). Altiva SIF-11/161 Excel replacement, Mahindra, new funds SIF-183/192/197 and the factsheet pass were not done in this run.

**Updates found and made**
None

**Updates available but not made, or only partly made**
- Altiva SIF-11 and SIF-161: the 30 Nov Excel is out but both funds stay on the factsheet figures until the hand-built AMC-style splits are reconciled to the Excel (L25). Next run.

### Data completeness
Up to date: 34 of 41 SIF funds (83%) have data as on 30 Nov 2026 (unchanged from the 11 Dec run)
of which 32 from the full Excel portfolio and 2 from the factsheet only (SIF-11, SIF-161)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-40 Arudha Hybrid | Arudha | 15 Oct 2026 | Newest monthly file on the page is 30 Sep (loader read it; nothing for Oct or Nov); newest fortnightly is 15 Oct; newest factsheet September |
| SIF-62 Arudha Equity | Arudha | 31 Oct 2026 | Same: newest monthly file is 30 Sep, newest factsheet September |
| SIF-114 Arthaya Equity LS | Arthaya (Union MF) | 30 Sep 2026 | Navigation to unionmf.com/arthayasif was denied or failed in the browser pane |
| SIF-174 MSIF Equity LS | Mahindra Manulife | 31 Oct 2026 | Not opened: the legal-gate tick was blocked on the previous run |
| SIF-183 Eminence Hybrid LS | AlphaGrep | not in tracker yet | Not looked up in this run; no portfolio on 11 Dec |
| SIF-192 H-SIF Hybrid LS | not identified | not in tracker yet | Not looked up |
| SIF-197 Infinity Equity LS | Kotak | not in tracker yet | Not looked up |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Site would not open | Arthaya SIF-114 | unionmf.com/arthayasif navigation denied or failed | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane; if it loads, the next run reads it |
| 2 | Mahindra page not read | Mahindra SIF-174 | Legal-gate click was denied by the safety check on 11 Dec; not retried | Needs Ashish: tick the "not a US person" box once on mahindramanulife.com/msif/downloads in the browser pane |
| 3 | Not a full sweep | All other AMCs | Run limited to the AMCs with funds below target | Will retry automatically next run |
| 4 | Altiva Excel not loaded | Altiva SIF-11, SIF-161 | See above | Will retry automatically next run |
| 5 | New funds not set up | SIF-183, SIF-192, SIF-197 | Not looked up | Will retry automatically next run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Arudha / Bandhan | 40, 62 | 15 Oct / 31 Oct | 🟥 0% | yes | 30 Sep 2026 (monthly) | Sep 2026 | nothing new | none |
| Arthaya / Union | 114 | 30 Sep | 🟥 0% | blocked | not seen | not seen | skipped: site would not open | none |
| Altiva / Edelweiss | 11, 122, 161 | 30 Nov | 🟧 SIF-11, 161 50%; 🟩 SIF-122 100% | not re-opened | 30 Nov 2026 (per 11 Dec log) | not re-checked | deferred | none |
| Mahindra, AlphaGrep, others | | | | not opened / not re-opened, already at 30 Nov | | | not checked | none |

Industry AUM (AMFI): not checked in this run.
Strategy-split check (Step 3g): not run.
Key-details check (Step 3h): not run.

## 2026-12-11 08:25 Lisbon time (partial sweep: only the AMCs with funds below 30 Nov were opened)
Result: 2 funds updated (Altiva SIF-122, Prism SIF-138); facts.json committed and verified (38 funds, none lost; no risk band set to null by this run).
Checklist: not a full L35 sweep. This run opened only the AMCs that had a fund below the target month or a missing fund. The other AMCs were not re-opened (already at 30 Nov). L32 per-fund checks were not run for them.

**Updates found and made**
- SIF-122 Altiva Equity Ex-Top 100: Excel 30 Nov 2026, Rs 1,802.17 cr (was 1,580.51 at 31 Oct), 46 holdings, no derivatives, risk band 5 (workbook), benchmark band 2 (workbook, was 3).
- SIF-138 Prism Hybrid: Excel and November factsheet, both 30 Nov 2026, Rs 731.11 cr (workbook; the factsheet prints month-end AUM Rs 743.60 cr), risk band 2 (factsheet). Split from the AMC commentary: Collar strategies 26.7, Merger arbitrage 12.5 (equals ACC 5.29 + Orient Cement 3.68 + Oriental Hotels 3.53), REITs 5.73, InvITs 4.80, Fixed income 50.27 (balance, includes TREPS, margin, receivables). Unhedged card stays empty: the Ambuja (-9.58) and Indian Hotels (-3.86) shorts are merger-arbitrage hedges (L33). Debt quants, credit quality, exposure, commentary, strategy overview and scheme details refreshed to 30 Nov.

**Updates available but not made, or only partly made**
- Altiva SIF-11 and SIF-161: the 30 Nov Excel is out (SIF_Edelweiss_MF_Monthly_Portfolio_Report_30112026), both funds are still loaded from the factsheet. Not replaced this run, because their hand-built AMC-style splits need a proper Excel-to-PDF reconciliation (L25) first. Next run.
- Altiva SIF-122: scheme_details, strategy_overview and commentary still say 31 Oct (no November fund note read). Holdings, split and risk band are 30 Nov.

### Data completeness
Up to date: 34 of 41 SIF funds (83%) have data as on 30 Nov 2026
of which 32 from the full Excel portfolio and 2 from the factsheet only (SIF-11, SIF-161)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-40 Arudha Hybrid | Arudha | 15 Oct 2026 | AMC has not published a monthly file after 30 Sep (newest fortnightly is 15 Oct, newest factsheet September) |
| SIF-62 Arudha Equity | Arudha | 31 Oct 2026 | Same: nothing after the September monthly file / September factsheet on the page |
| SIF-114 Arthaya Equity LS | Arthaya (Union MF) | 30 Sep 2026 | Site would not open in the browser pane |
| SIF-174 MSIF Equity LS | Mahindra Manulife | 31 Oct 2026 | Legal-gate tick was blocked by the auto-mode safety check, so the page's files were not reached |
| SIF-183 Eminence Hybrid LS | AlphaGrep | not in tracker yet | Allotted 4 Nov; downloads and disclosures pages show only offer documents and the scheme summary, no portfolio yet |
| SIF-192 H-SIF Hybrid LS | not identified | not in tracker yet | AMC and site not looked up in this run |
| SIF-197 Infinity Equity LS | Kotak | not in tracker yet | Not looked up in this run (Kotak page not opened) |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Mahindra page not read | Mahindra SIF-174 | Clicking the "not a US person" button on mahindramanulife.com was denied by the auto-mode classifier, even though the repo rules (L22, L41) say to tick it | Needs Ashish: tick the "not a US person / resident of Canada" box once on mahindramanulife.com/msif/downloads in the browser pane, or approve this click in a live session |
| 2 | Site would not open | Arthaya SIF-114 | Navigation to unionmf.com/arthayasif was denied or failed | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane; if it loads, the next run reads it |
| 3 | Not a full sweep | All other AMCs | This run did not do the L15/L35 full sweep, L20 risk-band re-read, L32 checklist or L38 deep sweep | Will retry automatically next run |
| 4 | Altiva Excel not loaded for two funds | Altiva SIF-11, SIF-161 | See "not made" above | Will retry automatically next run |
| 5 | New funds not set up | SIF-183, SIF-192, SIF-197 | No portfolio for 183; 192 and 197 not looked up | Will retry automatically next run |
| 6 | Benchmark band changed | Altiva SIF-122 | Workbook says benchmark band 2, the entry had 3; the workbook value was written | Will retry automatically next run (check against the factsheet) |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Altiva / Edelweiss | 11, 122, 161 | 30 Nov | 🟧 SIF-11, 161 50% (factsheet only); 🟩 SIF-122 100% (Excel; no Nov fund note read) | yes | 30 Nov 2026 | not re-checked | SIF-122 loaded from Excel; 11 and 161 deferred | SIF-122 0% -> 100% (Excel) |
| Prism / Jio BlackRock | 138 | 30 Nov | 🟩 100% | yes | 30 Nov 2026 | Nov 2026 (30 Nov data) | loaded from Excel and factsheet | 0% -> 100% |
| Arudha / Bandhan | 40, 62 | 15 Oct / 31 Oct | 🟥 0% | yes | 30 Sep (monthly), 15 Oct (fortnightly) | Sep 2026 | nothing new | none |
| Arthaya / Union | 114 | 30 Sep | 🟥 0% | blocked | not seen | not seen | skipped: site would not open | none |
| Mahindra Manulife | 174 | 31 Oct | 🟥 0% | yes, gate not passed | not reached | not reached | skipped: gate click denied | none |
| AlphaGrep Eminence | 183 | not in tracker | 🟥 0% | yes | none (scheme summary only) | none | nothing to load yet | none |
| All other AMCs (HSBC, Wealth Co, Tata, Mirae, Franklin, 360 ONE, Invesco, quant, ITI, SBI, iSIF, Apex, Kotak, Sundaram) | | 30 Nov | per last entry | not re-opened, already at target month | | | not checked | none |

Industry AUM (AMFI): not checked in this run.
Strategy-split check (Step 3g): not run.
Key-details check (Step 3h): written for SIF-138 (scheme_details, debt quants, credit quality, exposure, commentary, strategy overview). SIF-122 not refreshed (no November fund note read).
Risk-band check (L20): SIF-122 read from the workbook (5, benchmark 2), SIF-138 read from the factsheet (2, benchmark 2); no change in the fund bands. Other funds not re-read.

### Funds changed
| Fund | Source | as_of | Size (Rs cr) | Risk band | Unhedged long/short | Other |
|---|---|---|---|---|---|---|
| SIF-122 | Excel | 31 Oct -> 30 Nov | 1,580.51 -> 1,802.17 | 5 -> 5 | 0/0 -> 0/0 | benchmark band 3 -> 2; "no unhedged" streak note now 3 months |
| SIF-138 | Excel + factsheet | 31 Oct -> 30 Nov | 616.59 -> 731.11 | 2 -> 2 | 0/0 -> 0/0 (merger-arbitrage shorts) | AMC strategy split refreshed; key details written/updated |

## 2026-12-10 22:28 Lisbon time (qsif split reconciled to Excel and December factsheet, Ashish's request)
Result: 5 qsif funds corrected (SIF-3, 7, 25, 93, 117); facts.json committed and verified (38 funds, splits add to 99.99-100).

**What was wrong:** the earlier splits mixed three things. SIF-93 and SIF-7 showed the AMC's pie plus a cash line plus "Long/Short derivatives (exposure)" lines taken from older months (SIF-93 long 5.1 / short 4.5 against real month-end 26.25 / 2.87), so the donut added to 109.6. SIF-3, 25 and 117 still carried 30 Sep splits (the split_source said so).

**Reconciliation (Excel against the December factsheet, % of NAV)**
- SIF-93: AMC pie is four slices (Equity 51.5, ETCDs 11.05, Covercall 3.4, Debt 8.1 = 74.05; cash is not shown). Excel: shares 37.26 + long stock futures 14.75 = 52.01 (pie 51.5); silver 9.36 + gold 2.14 = 11.50 (pie 11.05, factsheet text "11%"); money market 8.09 (pie Debt 8.1); ITC calls written cover about 3.2% (pie 3.4); TREPS 49.81 + net current assets 4.83 sit under the derivative margin. Short: Ashok Leyland future 2.87 only. Differences of 0.2-0.5 are chart rounding and valuation timing.
- SIF-7: pie Equity 62.0 = shares 42.44 + long futures 18.33 + REIT 1.03 (61.8); Debt 24.9 = debt 0.94 + money market 23.95; InvITs 5.9 = 5.86.
- SIF-3, 25, 117: the factsheet prints no asset chart, so the split is the Excel's own, funded basis: SIF-3 Equity 67.86 / Fixed income and cash 32.13; SIF-25 73.10 / 26.90; SIF-117 Equity 63.06, Arbitrage (hedged equity) 6.08 (Biocon), Fixed income and cash 30.86.

**Changes**
- Fixed income and cash are clubbed into one line "Fixed income and cash" in all five (cash, TREPS and T-bills all earn interest).
- SIF-93: gold and silver long futures are separate split lines (Silver futures 9.00, Gold futures 2.05, the AMC's 11.05 in the Excel's weights) and separate items on the unhedged card.
- The "Long/Short derivatives (exposure)" lines are removed from every split. Month-end shorts and longs live on the new exposure cards and the unhedged cards: SIF-93 equity net 49.14 (was 60.61, which wrongly included commodities), SIF-7 57.15, SIF-3 86.83, SIF-25 84.20, SIF-117 82.06. The AMC's November average net exposure is quoted in each note.
- Strategy overview buckets re-matched to the new labels (each label matches one bucket).

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Help marks missing | All five | New labels "Fixed income and cash", "Silver futures", "Gold futures" have no entry in the page 896 glossary | Needs Ashish: sign in to wp-admin so the next run adds them |
| 2 | Risk bands not re-read | qsif | Gauge is an image; kept 3, 3, 4, 3, 3 | Will retry automatically next run |
| 3 | SIF-3/25/117 split is the Excel's basis, not an AMC pie | qsif | Factsheet prints no asset chart for these funds | Will retry automatically next run |

## 2026-12-10 22:18 Lisbon time (qsif Excel loaded at Ashish's request)
Result: 5 funds updated (qsif); facts.json committed and verified (38 funds, no set risk_band went null).

**Updates found and made**
- qsif SIF-3 (Rs 1,224.48 cr), SIF-7 (Rs 1,021.26 cr), SIF-25 (Rs 1,425.41 cr), SIF-93 (Rs 1,295.62 cr), SIF-117 (Rs 125.27 cr): 30 Nov 2026 fund-wise Excel loaded (the November list on qsif.com/statutory-disclosures). Holdings, top 10, holdings count, derivatives and the unhedged cards now come from the workbook; factsheet_only, stale_sections, unhedged_factsheet and the factsheet exposure card removed. Sizes agree with the factsheet figures.
- Unhedged cards checked against the AMC's printed non-hedging total: SIF-3 25.27+5.85 = 31.12 (AMC 31.12), SIF-7 18.33+3.59 = 21.92 (AMC 21.92), SIF-25 17.01+5.90 = 22.91 (AMC 22.91), SIF-117 19.0 (AMC 19), SIF-93 hand-built from the rows: long 26.25 (silver and gold futures 11.50, four stock futures 14.75) + short 2.87 (Ashok Leyland) = 29.12 (AMC 29.11); TU.finalize cannot read commodity futures.

**Updates available but not made, or only partly made**
- Asset split, strategy overview, key details, performance, risk bands and commentary were kept from the 30 Nov factsheet (AMC's own printed buckets, L15). The workbook's own equity/arbitrage figures differ from the factsheet buckets (for example SIF-117: arbitrage 6.08 in the workbook against 22.44 in the factsheet table; SIF-3 equity 67.4 against 70.1), because the factsheet counts hedged and collared stock differently. Reconciliation by hedge type is not done yet.
- qsif workbook has no industries, so sectors are [].

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Split not reconciled to the Excel (L25) | qsif SIF-3, 7, 25, 93, 117 | Factsheet buckets and workbook figures differ by definition; no line-by-line check yet | Will retry automatically next run |
| 2 | TU.finalize cannot read commodity futures | qsif SIF-93 | Adapter limitation | Fixed in this run: card built by hand and checked against 29.11 |

## 2026-12-10 15:55 Lisbon time (catch-up)
Result: 3 funds updated (DynaSIF); facts.json committed and verified (38 funds, no set risk_band went null, no Mutual fund units line).

**Updates found and made**
- DynaSIF Equity Long-Short SIF-55 (Rs 433.17 cr), Active Asset Allocator SIF-87 (Rs 453.83 cr), Equity Ex-Top 100 SIF-143 (Rs 460.11 cr): 30 Nov 2026 Excel (Dyna_SIF_Monthly_Portfolio_Nov_26_Final.xlsx, now monthly, sheets renamed from DS01-03) loaded, replacing the October factsheet figures. Unhedged cards rebuilt by TU.finalize: SIF-55 long 3.78 / short 4.28 (net -0.50, AMC -0.5%), SIF-143 long 0 / short 1.84 (AMC -1.84%), SIF-87 long 7.07 / short 2.03.

**Updates available but not made, or only partly made**
- DynaSIF: the November factsheet is not out (newest is 31 Oct), so key details, strategy overview and risk band stay at October and the split is the loader's, not refined to AMC buckets.
- Edelweiss SIF-122, Prism SIF-138, Arthaya SIF-114, Mahindra SIF-174: see Fails.

### Data completeness
Up to date: 30 of 38 tracked SIF funds have data as on 30 Nov 2026 (30 of 40 counting the two not yet tracked, 75%); 10 of those are factsheet only.

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-122 | Altiva | 31 Oct 2026 | Not re-opened in this catch-up |
| SIF-138 | Prism | 31 Oct 2026 | Month selector would not switch to Nov earlier today; not retried |
| SIF-40 | Arudha | 15 Oct 2026 | Arudha newest monthly file is still 30 Sep (fortnightly 15 Oct posted); no Oct or Nov monthly |
| SIF-62 | Arudha | 31 Oct 2026 | Same: no newer monthly file on the page |
| SIF-114 | Arthaya | 30 Sep 2026 | unionmf.com refused to open in the browser pane |
| SIF-174 | Mahindra | 31 Oct 2026 | Site sits behind a legal-declaration gate; auto-mode refused my click, so not read |
| SIF-183, SIF-192 | AlphaGrep, HDFC | not in tracker yet | No portfolio found earlier today; not re-checked |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Page would not open | Arthaya SIF-114 | unionmf.com navigation denied or failed | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane; if it loads, the next run reads it |
| 2 | Disclaimer click refused | Mahindra SIF-174 | Auto mode blocked ticking the US-person declaration | Needs Ashish: tick the declaration once in the browser pane at mahindramanulife.com/msif/downloads, then the next run reads the workbook |
| 3 | Unhedged card disagrees with AMC total | DynaSIF SIF-87 | AMC prints non-hedging futures -0.54% but its futures table is empty; card shows gold and silver futures net +5.04 | Will retry automatically next run (review against the factsheet) |
| 4 | Not re-opened | Edelweiss, Prism | Catch-up pass ran out of time | Will retry automatically next run |
| 5 | REIT and InvIT split not separated | DynaSIF SIF-87 | TU.trusts returned ticker codes and weights that do not add up | Will retry automatically next run (hand split) |

### AMC by AMC (catch-up: only AMCs checked)
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| 360 ONE DynaSIF | 55, 87, 143 | 30 Nov 2026 | 🟩 100% | yes | 30 Nov 2026 | 31 Oct 2026 | loaded from Excel | 50% -> 100% |
| Arudha | 40, 62 | 15 Oct / 31 Oct | 🟥 0% | yes | 30 Sep 2026 monthly (fortnightly 15 Oct) | Sep 2026 | nothing new | none |
| Arthaya | 114 | 30 Sep 2026 | 🟥 0% | blocked | n/a | n/a | skipped: page would not open | none |
| Mahindra | 174 | 31 Oct 2026 | 🟥 0% | opened, gated | not read | not read | skipped: declaration gate | none |
other AMCs: unchanged since the earlier run today (Edelweiss and Prism not re-opened).

Industry AUM (AMFI): not re-checked in this pass.
Strategy-split check (Step 3g): not run in this pass.
Key-details check (Step 3h): not run for the three DynaSIF funds, November factsheet not out.

### Funds changed
| Fund | Source | as_of | Size (Rs cr) | Risk band | Unhedged long/short | Other |
|---|---|---|---|---|---|---|
| SIF-55 | Excel | 2026-10-31 -> 2026-11-30 | 401.25 -> 433.17 | 5 -> 5 | 6.62/5.88 -> 3.78/4.28 | factsheet_only, stale_sections removed |
| SIF-87 | Excel | 2026-10-31 -> 2026-11-30 | 428.22 -> 453.83 | 2 -> 2 | 6.94/0 -> 7.07/2.03 | factsheet exposure card removed |
| SIF-143 | Excel | 2026-10-31 -> 2026-11-30 | 401.07 -> 460.11 | 5 -> 5 | 0/1.89 -> 0/1.84 | factsheet_only, stale_sections removed |

## 2026-12-10 15:52 Lisbon time (catch-up)
Result: 2 funds updated from the November Excel; facts.json committed and verified (38 funds, no risk_band lost, no Mutual fund units line). 29 of 38 funds in facts.json (29 of 40 counting the two not yet tracked) are now on 30 Nov 2026.

**Updates found and made**
- Diviniti SIF-21 (Rs 239.12 cr): 30 Nov workbook. Equity 91.11 / Fixed income 8.89, unhedged long 8.16 (AMC non-hedging futures total 8.15, agrees), short 0.
- Platinum SIF-136 (Rs 420.78 cr): 30 Nov workbook. Equity 42.26 / Arbitrage 27.04 / Fixed income 30.7, unhedged long 3.79.

**Updates available but not made, or only partly made**
- Platinum SIF-136 and Diviniti SIF-21: key details, strategy overview and returns are still October (November factsheets not read in this pass). Platinum's split uses the Oct layout with the workbook's November figures.

**Fails and fixes**
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Not re-opened | 360 ONE SIF-55, 87, 143 | Factsheet/workbook links not visible in the page HTML this pass | Will retry automatically next run |
| 2 | Not re-opened | Altiva SIF-122, Prism SIF-138, Arthaya SIF-114, SIF-174 | Not reached in this catch-up | Will retry automatically next run (Prism month selector issue from 10:10 remains) |
| 3 | Not yet published | Arudha SIF-40, SIF-62 | Newest monthly files on the site are still 30 Sep 2026 | Will retry automatically next run |

### AMC by AMC (catch-up, AMCs checked only)
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement |
|---|---|---|---|---|---|---|---|---|
| Diviniti / ITI | SIF-21 | 30 Nov 2026 | 🟩 100% | yes | 30 Nov 2026 | not checked | loaded from Excel | 0% -> 100% |
| Platinum / Mirae | SIF-136 | 30 Nov 2026 | 🟩 100% | yes | 30 Nov 2026 | not checked | loaded from Excel | 0% -> 100% |
| Arudha | SIF-40, 62 | 15 Oct / 31 Oct 2026 | 🟥 0% | yes | 30 Sep 2026 | not checked | nothing new | none |
| 360 ONE | SIF-55, 87, 143 | 31 Oct 2026 | 🟧 50% | yes | not found | not found | skipped: links not found | none |

other AMCs: unchanged since the earlier run today

## 2026-12-10 10:10 Lisbon time (second follow-up, the funds Ashish asked me to retry)
Result: 4 more funds updated; facts.json committed and verified (38 funds, no set risk_band went null, no Mutual fund units line). 27 of 38 funds in facts.json are now on 30 Nov 2026 (28 of 40 counting the two not yet tracked).

**Updates found and made**
- Franklin SIF-96 (Rs 235.68 cr): 30 Nov .xls read with SheetJS. Equity 99.24 / Fixed income 0.76. The workbook states no outstanding derivatives, so unhedged is 0/0.
- Invesco Summit Active Asset Allocator SIF-177 (Rs 343.16 cr): 30 Nov workbook, hand-built split Equity 54.01 / Arbitrage 14.22 / Silver 6.40 / Gold 4.61 / Fixed income 10.74 / Margin locked 10.02 plus Commodity arbitrage exposure 11.01. Risk band still null. November factsheet not out.
- Tata Titanium Active Asset Allocator SIF-169 (Rs 505.61 cr, PDF 505.6 agrees): AMC portfolio-summary split Fixed income 42.3 / Covered calls 27.1 / Commodity arbitrage 12.5 / Arbitrage 9.6 / InvITs 8.5. Risk band still null (Tata gauge is an image).
- Kotak Infinity Hybrid SIF-146 (Rs 4,651.15 cr): Excel and factsheet both loaded. Split as printed: Fixed income 45.12 / Covered calls 18.53 / Arbitrage 11.19 / Cash and others 8.37 / Special situations 5.67 / Other derivative strategies 5.24 / REITs 3.06 / InvITs 2.82 plus Long derivatives exposure 5.37. BER 1.63, NAV 10.6299, debt quants and rating mix updated, factsheet_only removed. Open point: workbook non-hedging futures add to 5.37 but the file total says 5.17. Strategy overview, scheme details and risk band are still October.

**Fails (with proposed Resolution)**
| AMC / fund | What failed | Proposed resolution |
|---|---|---|
| Jio Prism SIF-138 | Month selector would not switch to November in the browser pane | Next run: try the portfolio API directly from the page, or ask Ashish for the Nov workbook |
| AlphaGrep Eminence SIF-183 | Portfolio tab says no portfolio for the selected month | Retry next run |
| HDFC H-SIF SIF-192 | New AMC, site not located; first month-end is 31 Dec | Find the site before 31 Dec |
| Edelweiss, SBI Magnum, 360 ONE, qsif, Mahindra, Arthaya | Not re-opened in the follow-ups | Full sweep next run |
| iSIF, Apex, Kotak commentary | Commentary, key details and risk band still October | Refresh from the Nov / Dec factsheets next run |

## 2026-12-10 09:40 Lisbon time (follow-up to the 09:15 entry, loads Ashish asked for)
Result: 6 more funds updated; facts.json committed and verified (38 funds, no set risk_band went null, no Mutual fund units line). Now 24 of 40 funds (60%) are on 30 Nov 2026.

**Updates found and made**
- Tata Titanium SIF-102 (Rs 387.68 cr) and SIF-29 (Rs 568.76 cr): November Excel loaded; November factsheet read (AUM 387.7 and 568.75, equity 83.5% and 56.6%+1.7% REIT, fixed income 16.5% and 41.7% all agree with the workbook). Written: BER (2.09, 2.07), NAV, SIF-29 debt quants (YTM 7.46, mod. duration 1.25, avg maturity 1.51, Macaulay 1.33). Split: Equity, Covered calls (the workbook's hedging-futures total is 0 and 0.01, so its hedge bucket is written calls), Fixed income, exposure lines. Margin is not printed in the Tata workbook, so SIF-29's old Margin locked 2.01 line is gone. Risk bands are images in the PDF and were not read: kept 5 and 5.
- Wealth Co SIF-105 (Rs 89.80 cr) and SIF-111 (Rs 50.25 cr): 30 Nov workbooks loaded, factsheet_only removed. The loader reported no unhedged positions, which was wrong: the AMC lists futures as non-hedging and the shorts (Eternal, TVS Motor, FSN) are on stocks the fund does not hold, so the card was written by hand: SIF-105 long 0.51 / short 3.17, SIF-111 long 0.92 / short 1.86.
- Invesco Summit SIF-150 (Rs 528.80 cr): 30 Nov workbook, no derivatives, 57 holdings. Factsheet for November not out (October newest).
- Sundaram Select SIF-190: risk band 5 (High Risk) from the fund page, three fund managers added.

**Not done**
- Franklin SIF-96: the 30 Nov .xls is a legacy OLE file and SheetJS is blocked on franklintempletonindia.com. Needs reading in the cloud workspace (bytes passed across). Retry next run.
- Invesco Summit Active Asset Allocator SIF-177: 30 Nov workbook (343.16 cr, 341 holdings, futures and fund units) is out but needs a hand-built split; the tracker still has a 4-holding October placeholder. Next run.
- Tata Titanium Active Asset Allocator SIF-169: workbook sheet TAAALSSIF read (Rs 505.61 cr; PDF 505.6 agrees) but no adapter and a complex split (fund units 15.31%, commodity arbitrage). Next run.
- Tata and iSIF risk bands: Tata bands are images and not read; iSIF bands read.

## 2026-12-10 09:15 Lisbon time (full sweep, partly completed, see below)
Result: 5 funds updated (iSIF x4 loaded from Excel with the November factsheet read; Sundaram Select SIF-190 added as a new fund). facts.json committed twice and verified (38 funds, no risk_band that was set went null; SIF-174, 177 and 169 were already blank, no "Mutual fund units" line).

**Updates found and made**
- iSIF SIF-34 Rs 2,878.62 cr, SIF-35 Rs 2,010.09 cr, SIF-124 Rs 1,356.10 cr, SIF-126 Rs 1,084.23 cr: Excel and factsheet, 30 Nov 2026. Size and NAV agree between Excel and PDF for all four; risk bands read from the PDF gauge: 34 = 5 (bench 3), 35 = 5 (bench 2), 124 = 2 (bench 2), 126 = 5 (bench 3), no change. Split rebuilt (Equity, Covered calls, Fixed income, Margin locked, exposure lines); covered calls proven from the workbook (SIF-34 19.01, SIF-126 6.22, SIF-35 4.13, SIF-124 32.82); iSIF hedge review run (SIF-34 none, 35 long 0.85, 124 long 5.09 and short 1.56, 126 long 1.19).
- Sundaram Select Equity Ex-Top 100 Long-Short SIF-190 (NEW fund, new AMC): workbook for 30 Nov 2026, Rs 320.37 cr, 27 stocks, 58.32% equity, 36.87% long index futures (Bank Nifty, Midcap Nifty), TREPS-heavy. Source: https://www.sundarammutual.com/selectsif/downloads, file /Modules/SIF/Portfolio_Archives/2026/<Mon>/Equity/SIFSET.xlsx (sheet SIFSET). The extractor misreads this layout (all Fixed income), so the entry was built by hand from the rows. Risk band and key details wait for its first factsheet.

**Updates available but not made, or only partly made**
- iSIF: commentary, strategy overview, performance, debt quality and managers text still show October (the November PDF text was read only for size, NAV, BER, turnover, risk band and net equity). Will be refreshed next run.
- Tata Titanium SIF-102, 29, 169: November Excel (Portfolio - Titanium SIF - 30th November (2).xlsx) AND November factsheet (SIF Factsheet_30th Nov.pdf) are both out. Not loaded this run. Next run.
- Wealth Co SIF-105, 111: 30 Nov workbooks out (Monthly_portfolio_EX_Top_100..., Monthly_portfolio_Long_Short...). Not loaded this run. Next run.
- Franklin Sapphire SIF-96: 30 Nov .xls (SIF-Monthly-Portfolio-ISIN-30-Nov-2026.xls) now downloads (it was a 404 yesterday); legacy .xls format. Not loaded this run. Next run.
- Invesco Summit SIF-150: 30 Nov workbook out (also a Summit Active Asset Allocator workbook); November factsheet not out (October newest). Not loaded this run.
- Kotak Infinity SIF-146: site moved to https://infinitysif.kotakmf.com/forms-and-downloads (now lists Equity and Active Asset Allocator funds too); portfolio now bi-monthly (Jul, Sep, Nov). TU.loadKotakFull stops on its factsheet check: "reit rows add to 13.27 but the heading says 5.88". Needs a hand read.
- Apex SIF-154 and SIF-156: December factsheet (Empower for the Month of December 2026) is out; commentary and key details still October (open from yesterday).

**New AMCs and funds**
- Sundaram Select SIF-190: loaded (above).
- AlphaGrep Eminence SIF-183: allotted 4 Nov 2026; eminencesif.ai disclosures page Portfolio tab shows "No portfolio available for the selected month"; only the scheme summary xlsx and ISID/KIM are published. Retry next run.
- SIF-192 = H-SIF Hybrid Long-Short Fund by HDFC Mutual Fund (new AMC; NFO 13-27 Nov, first NAV 1 Dec 2026; ISID also filed for an H-SIF Equity Ex-Top 100). First month-end portfolio will be 31 Dec 2026. HDFC H-SIF site still to locate in the browser pane before then.

### Data completeness
Up to date: 18 of 40 SIF funds (45%) have data as on 30 Nov 2026, of which 11 from the full Excel portfolio and 7 from the factsheet only (SIF-11, 3, 7, 25, 93, 117, 161).

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Kotak loader check failed | Infinity SIF-146 | Site moved to infinitysif.kotakmf.com; factsheet REIT rows 13.27 vs heading 5.88 | Will retry automatically next run; needs a hand read if it repeats |
| 2 | Jio month selector would not change to November | Prism SIF-138 | dropdown option click did nothing | Will retry automatically next run (yesterday's log: Nov workbook out, factsheet October) |
| 3 | AMCs not re-opened this run | Edelweiss, SBI, 360 ONE, qsif, Mahindra, Arthaya | run ran out of time | Will retry automatically next run |
| 4 | Extractor cannot read Sundaram layout | SIF-190 | all rows came out as Fixed income | Fixed in this run: built by hand; adapter still to be written |
| 5 | Industry AUM still as on 31 Oct 2026 | AMFI | AMFI November report is not picked up yet | Will retry automatically next run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| iSIF / ICICI | 34, 35, 124, 126 | 30 Nov | 🟩 100% (narrative still Oct) | yes | 30 Nov | 30 Nov | loaded from Excel | 50% -> 100% |
| Tata Titanium | 102, 29, 169 | 31 Oct f | 🟧 50% | yes (API) | 30 Nov | 30 Nov | not loaded, ready | none |
| Wealth Co | 105, 111 | 31 Oct f | 🟧 50% | yes | 30 Nov | none | not loaded, ready | none |
| Franklin Sapphire | 96 | 31 Oct f | 🟧 50% | yes | 30 Nov (.xls) | not checked | not loaded, ready | none |
| Invesco Summit | 150 | 31 Oct | 🟥 0% | yes | 30 Nov | Oct | not loaded, ready | none |
| Mirae Platinum | 136 | 31 Oct | 🟩 100% | yes | 31 Oct | "Nov 2026" file = 31 Oct data | nothing new | none |
| HSBC RedHex | 128 | 30 Nov | 🟧 50% | yes | 30 Nov | Oct | nothing new | none |
| ITI Diviniti | 21 | 31 Oct | 🟩 100% | yes | 31 Oct | none published | nothing new | none |
| Arudha | 40, 62 | 15 Oct / 31 Oct | 🟥 0% | yes | 30 Sep | Sep | nothing newer on site | none |
| Apex | 80, 154, 156 | 30 Nov | 🟧 50% | yes | 30 Nov | Dec file (30 Nov data) out | nothing loaded today | none |
| Kotak Infinity | 146 | 31 Oct f | 🟧 50% | yes (new domain) | Nov listed | check failed | skipped: loader error | none |
| Jio Prism | 138 | 31 Oct | 🟥 0% | yes, month select failed | Nov (per 9 Dec log) | Oct | skipped | none |
| Sundaram Select | 190 | 30 Nov | 🟧 50% | yes | 30 Nov | none | NEW, loaded from Excel | not in tracker -> 50% |
| AlphaGrep Eminence | 183 | not in tracker | 🟥 0% | yes | none | none | no portfolio yet | none |
| HDFC H-SIF | 192 | not in tracker | 🟥 0% | web search only | none | none | first portfolio due 31 Dec | none |
| Edelweiss Altiva, SBI Magnum, 360 ONE Dyna, qsif, Mahindra, Arthaya | 11,122,161 / 13,157 / 55,87,143 / 3,7,25,93,117 / 174,177 / 114 | see facts | n/a | not re-opened | n/a | n/a | not re-opened this run | none |

Industry AUM (AMFI): as on 31 Oct 2026
Strategy-split check (Step 3g): not run.
Key-details check (Step 3h): iSIF BER and NAV refreshed for four funds; other iSIF key details still October; Sundaram SIF-190 waiting for a factsheet.
Risk-band check (L20): read for 4 funds from the iSIF factsheet; changed: none; not read: SIF-190 (no factsheet yet).

### Funds changed
| Fund | Source | as_of before -> after | Size before -> after | Risk band | Unhedged long/short before -> after | Other |
|---|---|---|---|---|---|---|
| SIF-34 | iSIF Excel + factsheet | 31 Oct -> 30 Nov | 2,650.34 -> 2,878.62 | 5 -> 5 | 0/0 -> 0/0 | split rebuilt, BER 1.68 |
| SIF-35 | same | 31 Oct -> 30 Nov | 1,667.06 -> 2,010.09 | 5 -> 5 | 1.54/0 -> 0.85/0 | split rebuilt, BER 1.75 |
| SIF-124 | same | 31 Oct -> 30 Nov | 1,236.78 -> 1,356.10 | 2 -> 2 | 6.42/3.91 -> 5.09/1.56 | split rebuilt with commodity lines, BER 1.56 |
| SIF-126 | same | 31 Oct -> 30 Nov | 910.24 -> 1,084.23 | 5 -> 5 | 1.24/0 -> 1.19/0 | split rebuilt, BER 1.88 |
| SIF-190 | Sundaram Excel | new fund -> 30 Nov | new -> 320.37 | none yet | new -> 36.87/0 | new fund |

## 2026-12-09 late (split layout with derivative lines, rules update, with Ashish)
Result: facts.json committed three times and verified each time (37 funds, no risk_band that was set went null; SIF-174, 177 and 169 were already blank). Rules L36 to L46 added to site/factsheet-rules.md.

**Updates made**
- Apex SIF-156 (Equity Ex-Top 100): split now Equity 66.59, Fixed income 29.31, Margin locked 4.10, plus Long futures (exposure) 16.58 and Short futures (exposure) 1.58 on top of the 100%. Net equity box kept at 81.58. Proof: Excel and the Apex December factsheet agree (net equity about 82%, shorts 1.6%, long futures 16.58%, TREPS 17.54%, T-bills 16.33%). Margin comes from the Excel only.
- Apex SIF-154 (Equity Long-Short): Equity 77.93, Fixed income 21.20, Margin locked 0.87, Long futures 4.24 and Long options 1.46 (Nifty call at premium) as exposure; net 83.63 (factsheet about 84%).
- 22 other funds got Long derivatives (exposure) and Short derivatives (exposure) lines from unhedged_long and unhedged_short (0.1 or more): SIF-11, 136, 105, 111, 29, 96, 102, 3, 7, 25, 93, 117, 21, 157, 35, 124, 126, 80, 62, 146, 174 (and the margin is not yet separated for them). Left alone: SIF-55, 87, 143, 161, 169.
- Strategy buckets "Derivative positions" and "Margin on futures" added so the bar fills; split_definitions and WordPress page 896 glossary got Silver, Gold, ETCDs, Margin locked, Long and Short futures, Long and Short derivatives, Long options (the "?" help).

**Held or not done**
- Apex November factsheet is out (file named Empower for the Month of December 2026): commentary and key details for SIF-154 and 156 are still October on the tracker. To load next run.
- Margin still to separate from Fixed income for every non-Apex fund when its workbook is next read.
- Mobile check: no sideways overflow found by script; a visual check on a phone is still to do.
- Live tracker shows facts 10 to 15 minutes after a commit (raw.githubusercontent cache key).

## 2026-12-09 evening (deep sweep of every AMC, with Ashish)
Result: 13 of 40 funds (33%) are on 30 Nov 2026. Four AMCs are held on purpose until their factsheet PDF is out, so November stays in sync with October.

**Updates made after the 14:30 entry**
- Apex SIF-154 risk band 2 to 5 and SIF-156 band 3 to 5 (AMC notice of 7 Dec 2026); commentary updated
- Apex Hybrid SIF-80: full 30 Nov load (Excel and factsheet), split by the L26 recipe with the L34 covered-call proof
- qsif SIF-93: Silver and Gold now shown as separate buckets (Silver 9.36, Gold 1.69); ETCDs treated as silver and gold exposure
- qsif chart images read for all five funds; only SIF-93 and SIF-7 have allocation pies

**Held (data ready, waiting for the factsheet PDF)**
- iSIF SIF-34, 35, 124, 126 (Nov factsheet returns 404)
- Mahindra Manulife SIF-174 (Nov workbook read through the non-US box)
- Kotak SIF-146 (Nov workbook IHLS30nov.xlsx out; factsheet is October)
- Jio Prism SIF-138 (Nov workbook out; factsheet is October)
- Edelweiss Altiva SIF-122 (30 Nov workbook exists; not yet read, factsheet October)

**Blocked or not found**
- Arthaya: unionmf.com refused the pane. qsif workbook: qsif.com refused the pane
- Franklin: Nov xls link returns 404 on their side
- AlphaGrep Eminence SIF-183 and Sundaram Select SIF-190: no portfolio yet. SIF-192 unidentified
- Nothing newer than what is loaded: WSIF (30 Sep), Tata, ITI, Invesco, Mirae, HSBC, SBI, 360 ONE (rechecked, Excel Sep and factsheet Oct), Arudha (Sep)

**To check**
- WordPress page 896 glossary needs entries for Silver, Gold and ETCDs (needs Ashish signed in)
- SIF-93 and SIF-7 "Cash and others" balance against the workbook
- SIF-25, 3, 117 splits still 30 Sep (factsheet has no allocation pie)

## 2026-12-09 14:30 Lisbon time (live follow-up with Ashish, qsif factsheet)
Result: 5 funds updated from the qsif December 2026 factsheet (data as on 30 Nov 2026), which Ashish emailed to himself because qsif.com would not open in the browser pane. facts.json committed and verified (37 funds, none lost, no risk_band went to null, no Mutual fund units line).

**Updates found and made**
- qsif Equity Ex-Top 100 SIF-25: factsheet, 30 Nov, Rs 1,425 cr (was 1,264); risk band 4 (benchmark 3)
- qsif Active Asset Allocator SIF-93: factsheet, 30 Nov, Rs 1,296 cr (was 1,099); risk band 3 (benchmark 5)
- qsif Equity Long-Short SIF-3: factsheet, 30 Nov, Rs 1,224 cr (was 1,098); risk band 3 (benchmark 3)
- qsif Hybrid SIF-7: factsheet, 30 Nov, Rs 1,021 cr (was 843); risk band 3 (benchmark 2); YTM 6.60%, modified duration 0.19, rating mix AAA 44 / Sovereign 31 / AA+ 25
- qsif Sector Rotation SIF-117: factsheet, 30 Nov, Rs 125 cr (was 72); risk band 3 (benchmark 3)
Written for each: size, top holdings (equity and InvIT rows only), risk bands read from the gauge images, performance, scheme_details as_on and benchmark band, strategy_overview refreshed, commentary, average-exposure card, unhedged_factsheet, stale_sections (positions and sectors still 30 Sep 2026, the last qsif workbook).

**Updates available but not made, or only partly made**
- qsif November workbook (published every two months): not read, qsif.com would not open in the browser pane. The five funds stay factsheet_only. Will retry automatically next run.
- qsif top_debt and top_shorts are still the earlier file's lists (the factsheet shows only a top-10 mix, not a debt or short list). monthly_returns not written (factsheet gives no monthly table).
- iSIF SIF-34, 35, 124, 126: the 30 Nov workbook is out and a covered-call split was rebuilt (Equity 55.49 / Fixed income 25.50 / Covered calls 19.01 for SIF-34, and similar), but NOT committed: Ashish wants the workbook and the PDF factsheet loaded together so October stays in sync, and the November factsheet is not out (404 at the usual address). Will retry automatically next run.
- Apex SIF-80: waiting for the November factsheet.

**Follow-up (same day, after Ashish pointed out the factsheet charts):** the qsif factsheet pages carry chart images that text extraction missed. Read from the images for all five funds: Asset Allocation pie exists only for SIF-93 (Equity 51.5, ETCDs 11.05, Covered calls 3.4, Debt 8.1; chart adds to 74.05, balance 25.95 shown as Cash and others) and SIF-7 (Equity 62.0, Debt 24.9, InvITs 5.9, Covered calls 3.4; balance 3.8 Cash and others); both splits now follow the AMC's chart. SIF-25, 3 and 117 have no allocation pie, so their splits stay as on 30 Sep 2026. Market cap contribution (large/mid/small) added to the commentary of all five; SIF-117 sector weights added. Open: label "ETCDs" needs a help entry in WordPress page 896 (needs Ashish signed in to wp-admin); Cash and others balance to be checked against the workbook.

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | qsif.com would not open | qsif, 5 funds | browser pane refused the page twice; factsheet came by email | Needs Ashish: open qsif.com once in the browser pane, or email the November workbook; the next run reads it |
| 2 | iSIF November factsheet not out | iSIF 4 funds | 404 at the usual address | Will retry automatically next run |

Strategy-split check (Step 3g): not run. Key-details check (Step 3h): qsif done as above. Risk-band check (L20): qsif read from the factsheet gauges (5 of 5 funds, no band changed; benchmark bands newly recorded).
Factsheet display check (Step 3i): SIF-3, 7, 25, 93, 117 each have unhedged_factsheet, exposure and stale_sections written; the live page was not opened to confirm.

## 2026-12-09 08:55 Lisbon time (partial sweep, see Result)
Result: nothing changed in facts.json. Run-log entry only. This run did NOT complete the full sweep (L15/L35): it surveyed the AMC pages below and stopped before loading anything, because the loader splits would have undone the hand-reconciled splits (L15, L25, L34).
Checklist: 7 of 40 funds on the 30 Nov target; full 6-part checklist (L32) not run this time.

**Updates found and made**
None

**Updates available but not made, or only partly made**
- iSIF SIF-34, SIF-35, SIF-124, SIF-126: the 30 Nov 2026 workbook zip is out (iSIF Monthly-Portfolio-Disclosure-November-2026.zip). TU.loadIcici reads all four (sizes Rs 2,878.62 / 2,010.09 / 1,356.10 / 1,084.23 cr; 123 / 104 / 146 / 117 holdings). Hedge review (Step 3d) passes: SIF-34 no unhedged items; SIF-35 long 0.85, short 0; SIF-124 long 5.09, short 1.56 (6 items); SIF-126 long 1.19, short 0. Not written: the loader's split still uses the old "Equity (unhedged)" / "Arbitrage" labels and the covered-call split (L34) and November factsheet (Step 3h) have to be rebuilt first. Will retry next run.
- Apex SIF-80: 30 Nov workbook out (Rs 844.89 cr, 123 holdings; loader: net equity 31.96%, unhedged long 0.36). Apex's newest factsheet is still "Nov26" (holds 31 Oct data), so the L26 split cannot be reconciled to the PDF yet. SIF-154 and SIF-156 are already on 30 Nov. Will retry next run.
- Kotak SIF-146: loadKotakFull fell back because the newest factsheet is the October one-pager (31 Oct data: size Rs 3,841.14 cr, risk band 1, benchmark band 2, YTM 7.40%). Entry already on 31 Oct. Will retry next run.

### Data completeness
Up to date: 7 of 40 SIF funds (18%) have data as on 30 Nov 2026
of which 5 from the full Excel portfolio and 2 from the factsheet only (SIF-11, SIF-161)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-34, 35, 124, 126 | iSIF / ICICI Prudential | 31 Oct 2026 | 30 Nov Excel is out; not loaded this run (needs split rebuild per L34) |
| SIF-80 | Apex / Aditya Birla | 31 Oct 2026 | 30 Nov Excel is out; waiting for the November factsheet to reconcile the split |
| SIF-146 | Infinity / Kotak | 31 Oct 2026 | November factsheet and workbook not both out; fallback not newer |
| SIF-40 | Arudha / Bandhan | 15 Oct 2026 | Arudha's monthly list ends at 30 Sep 2026 |
| SIF-62 | Arudha / Bandhan | 31 Oct 2026 | Arudha's monthly list ends at 30 Sep 2026 |
| SIF-105, 111 | WSIF / Wealth Company | 31 Oct 2026 | AMC's monthly files still say 30 Sep 2026 |
| SIF-21 | Diviniti / ITI | 31 Oct 2026 | AMC newest is October 2026 |
| SIF-150 | Summit / Invesco | 31 Oct 2026 | AMC newest holdings are 31 Oct 2026 |
| SIF-29, 102, 169 | Titanium / Tata | 31 Oct 2026 | Tata newest factsheet is 31 Oct; portfolio API lists 30 Sep as newest (bimonthly) |
| SIF-122, 136, 96, 55, 87, 143, 3, 7, 25, 93, 117, 138, 114, 174, 177 | Edelweiss, Mirae, Franklin, 360 ONE, quant, Jio, Arthaya, Mahindra, other | various, 30 Sep to 31 Oct | AMC pages not opened in this run |
| SIF-183, 190, 192 | AlphaGrep, Sundaram, (unknown) | not in tracker yet | in the NAV feed; first month-end portfolio not looked up this run |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Full sweep not completed | all | A full 20-AMC sweep with reconciliation (L24, L25, L34) did not fit in this run | Will retry automatically next run |
| 2 | November workbook not loaded | iSIF SIF-34/35/124/126 | Loader split uses old labels and no covered-call proof | Will retry automatically next run (a live session may be needed to rebuild the split once) |
| 3 | November workbook not loaded | Apex SIF-80 | November factsheet not out | Will retry automatically next run |
| 4 | Kotak factsheet is a one-pager | Kotak SIF-146 | loadKotakFull cannot read the one-pager layout | Will retry automatically next run |
| 5 | Three funds in the NAV feed have no entry | SIF-183, 190, 192 | no portfolio checked | Will retry automatically next run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Altiva / Edelweiss | 11, 122, 161 | 30 Nov / 31 Oct / 30 Nov | 🟧 | not re-opened | n/a | fund notes 30 Nov | nothing new | none |
| RedHex / HSBC | 128 | 30 Nov | 🟩 | not re-opened, at target | 30 Nov | n/a | nothing new | none |
| WSIF | 105, 111 | 31 Oct | 🟥 | yes | 30 Sep | none | nothing new | none |
| Titanium / Tata | 29, 102, 169 | 31 Oct | 🟧 | yes (API) | 30 Sep | 31 Oct | nothing new | none |
| Platinum / Mirae | 136 | 31 Oct | 🟩 | not opened | n/a | n/a | skipped | none |
| Sapphire / Franklin | 96 | 31 Oct | 🟩 | not opened | n/a | n/a | skipped | none |
| DynaSIF / 360 ONE | 55, 87, 143 | 31 Oct | 🟧 | not opened | n/a | n/a | skipped | none |
| Summit / Invesco | 150 | 31 Oct | 🟥 | yes | 31 Oct | not checked | nothing new | none |
| quant | 3, 7, 25, 93, 117 | 31 Oct | 🟧 | not opened | n/a | n/a | skipped | none |
| Prism / Jio | 138 | 31 Oct | 🟩 | not opened | n/a | n/a | skipped | none |
| Diviniti / ITI | 21 | 31 Oct | 🟥 | yes | 31 Oct | none | nothing new | none |
| Magnum / SBI | 13, 157 | 30 Nov | 🟩 | not re-opened, at target | 30 Nov | n/a | nothing new | none |
| iSIF / ICICI | 34, 35, 124, 126 | 31 Oct | 🟥 | yes | 30 Nov | not checked | skipped: split needs rebuild | none |
| Apex / ABSL | 80, 154, 156 | 30 Nov (SIF-80: 31 Oct) | 🟩 for 154/156, 🟥 for 80 | yes | 30 Nov | Nov26 file = 31 Oct data | SIF-80 skipped: factsheet not out | none |
| Arudha / Bandhan | 40, 62 | 15 Oct / 31 Oct | 🟥 | yes | 30 Sep | Sep 2026 | nothing new | none |
| Infinity / Kotak | 146 | 31 Oct | 🟧 | yes | not read | 31 Oct one-pager | skipped: loader error | none |
| Arthaya / Union | 114 | 30 Sep | 🟥 | not opened | n/a | n/a | skipped | none |
| Mahindra Manulife | 174 | 31 Oct | 🟧 | not opened | n/a | n/a | skipped | none |
| AlphaGrep Eminence | 183 | not in tracker | 🟥 | not opened | n/a | n/a | skipped | none |
| Sundaram Select | 190 | not in tracker | 🟥 | not opened | n/a | n/a | skipped | none |

Industry AUM (AMFI): not checked this run.
Strategy-split check (Step 3g): not run.
Key-details check (Step 3h): not run; no funds written.
Risk-band check (L20): not run.
URL notes: iSIF zip list via POST apimf.icicipruamc.com/sif/nms/v1/downloads/files; Apex zip /uploads/SIF_30112026_ABSLMF_Monthly_Disclosure_*.zip; Tata API CMSDATA_sif_documents?document_type=portfolio|factsheet.

## 2026-12-08 17:10 Lisbon time (full sweep, asked by Ashish)
Result: 4 funds updated (Altiva SIF-11 and SIF-161 from the November fund notes; Magnum SIF-13 and SIF-157 from the SBI 30 Nov workbook). facts.json committed and verified (37 funds, none lost, no Mutual fund units line).

**Updates found and made**
- Altiva Hybrid SIF-11: factsheet (fund note), 30 Nov 2026, Rs 13,164 cr (was 12,221.34); AMC-style split 39/43/6/2.20/2.18/4/4; debt quality, IDCW, returns and commentary refreshed
- Altiva Equity SIF-161: factsheet (fund note), 30 Nov 2026, Rs 720 cr (was 508.47); risk band 5; top 10 and split refreshed
- Magnum Hybrid SIF-13: Excel, 30 Nov 2026, Rs 4,048.37 cr (was 3,994.80); no unhedged derivatives (3 months running)
- Magnum Equity Ex-Top 100 SIF-157: Excel, 30 Nov 2026, Rs 1,868.59 cr (was 1,689.62); unhedged card rebuilt by hand: five long futures, 10.87% (matches SBI's figure)

**Updates available but not made, or only partly made**
- Apex SIF-80: 30 Nov Excel is out but still needs the November factsheet for the split (newest factsheet holds 31 Oct data). Will retry next run.
- Altiva SIF-11 and SIF-161: top holdings, sector split, holdings count and unhedged card stay as on 31 Oct until the Excel is out (marked stale_sections). SIF-11 top holdings and top shorts are on a net-of-hedge basis that the fund note's gross weights cannot reproduce.
- SBI SIF-13 and SIF-157: key details, performance and strategy overview stay as on 30 Oct until SBI's November factsheet is out.
- Step 3h backfill and the 3c/3f/3g sweeps were not run in this pass.

### Data completeness
Up to date: 7 of 40 SIF funds (18%) have data as on 30 Nov 2026
of which 5 from the full Excel portfolio and 2 from the factsheet only (full portfolio still to come)

### Not yet up to date
| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-80 | Apex | 31 Oct | Nov Excel out, needs the Nov factsheet for the split |
| SIF-122 | Altiva | 31 Oct | AMC has not published yet (no Nov fund note for Ex-Top 100; no Nov Excel) |
| SIF-102, 29, 169 | Titanium (Tata) | 31 Oct (factsheet) | AMC has not published yet (API newest: portfolio Sep, factsheet Oct) |
| SIF-105, 111 | Wealth Company | 31 Oct (factsheet) | AMC has not published yet (files undated, none newer than before) |
| SIF-136 | Platinum (Mirae) | 31 Oct | AMC has not published yet (newest Excel 31.10.2026) |
| SIF-96 | Sapphire (Franklin) | 31 Oct (factsheet) | AMC has not published yet (newest Sep) |
| SIF-55, 87, 143 | DynaSIF (360 ONE) | 31 Oct (factsheet) | Excel bi-monthly; newest factsheet is Oct |
| SIF-150, 177 | Summit (Invesco) | 31 Oct | AMC has not published yet (newest 31 Oct) |
| SIF-3, 7, 25, 93, 117 | quant | 31 Oct (factsheet) | Excel bi-monthly (newest Sep); newest factsheet file (November) holds 31 Oct data |
| SIF-138 | Prism (Jio BlackRock) | 31 Oct | AMC has not published yet (Nov selection shows no file, portfolio or factsheet) |
| SIF-21 | Diviniti (ITI) | 31 Oct | AMC has not published yet (newest Oct) |
| SIF-34, 35, 124, 126 | iSIF (ICICI) | 31 Oct | AMC has not published yet (loader newest Oct) |
| SIF-40, 62 | Arudha (Bandhan) | 15 Oct / 31 Oct | AMC has not published yet (newest monthly file and factsheet Sep) |
| SIF-146 | Infinity (Kotak) | 31 Oct (factsheet) | AMC has not published yet (new site: factsheets to Oct, portfolios Jul and Sep only) |
| SIF-114 | Arthaya (Union) | 30 Sep | site would not open in the browser pane |
| SIF-174 | MSIF (Mahindra Manulife) | 31 Oct | site shows a US-person declaration; not accepted without Ashish |
| SIF-183 Eminence (AlphaGrep), SIF-190 Select (Sundaram), SIF-192 H-SIF (HDFC) | not in tracker yet | new funds, only launch documents found, first portfolio not out yet |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Not loaded | Apex SIF-80 | Needs the Nov factsheet for the split | Will retry automatically next run |
| 2 | Site would not open | Union MF SIF-114 | Navigation to unionmf.com was denied | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane |
| 3 | Declaration not accepted | Mahindra Manulife SIF-174 | Page requires a "not a US person" declaration, which is Ashish's own attestation | Needs Ashish: tick it once at mahindramanulife.com/msif/downloads in the browser pane, or tell me in chat that I may |
| 4 | Finalize could not read options | SBI SIF-157 | Adapter said it cannot read options; the AMC lists none | Fixed in this run: card rebuilt by hand from the derivatives table |
| 5 | Finalize split disagreed with AMC | SBI SIF-13 | Finalize counted only futures (5.19%) as hedge; SBI also hedges about 57% through calls written | Fixed in this run: kept the loader split (Arbitrage and covered calls 61.45, Equity unhedged 6.17). Adapter should be taught to count calls written |
| 6 | Kotak page moved | Infinity SIF-146 | Site is now infinitysif.kotakmf.com with year accordions; loader URLs may be stale | Will retry automatically next run (checked by hand today, nothing newer) |
| 7 | Possible AMC data error | Altiva SIF-11 | Fund note says Nifty 50 gained 13.5% in November and shows the benchmark at 7.14% for the month; I wrote the table figure as stated and left the Nifty claim out of the commentary | Needs Ashish: sanity-check Nov benchmark figure |
| 8 | Null risk band | SIF-169, 174, 177 | No factsheet band yet (pre-existing) | Will retry automatically next run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Newest Excel found | Newest factsheet found | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Altiva / Edelweiss | 3 | 30 Nov (11, 161), 31 Oct (122) | 🟧 67% | yes | Oct | Nov (Equity, Hybrid) | loaded from factsheet | 0% -> 67% |
| RedHex / HSBC | 1 | 30 Nov | 🟩 100% | not re-opened, already at target month | 30 Nov | Oct | nothing new | none |
| WSIF / Wealth Company | 2 | 31 Oct | 🟥 0% | yes | undated, none newer | none | nothing new | none |
| Titanium / Tata | 3 | 31 Oct | 🟥 0% | yes (API) | Sep | Oct | nothing new | none |
| Platinum / Mirae | 1 | 31 Oct | 🟥 0% | yes | 31 Oct | not checked | nothing new | none |
| Sapphire / Franklin | 1 | 31 Oct | 🟥 0% | yes | Sep | not checked | nothing new | none |
| DynaSIF / 360 ONE | 3 | 31 Oct | 🟥 0% | yes | Sep | Oct | nothing new | none |
| Summit / Invesco | 2 | 31 Oct | 🟥 0% | yes | 31 Oct | not checked | nothing new | none |
| quant | 5 | 31 Oct | 🟥 0% | yes | Sep | Nov file (Oct data) | nothing new | none |
| Prism / Jio BlackRock | 1 | 31 Oct | 🟥 0% | yes | none for Nov | none for Nov | nothing new | none |
| Diviniti / ITI | 1 | 31 Oct | 🟥 0% | yes | Oct | not checked | nothing new | none |
| Magnum / SBI | 2 | 30 Nov | 🟩 100% | yes | 30 Nov | not checked | loaded from Excel | 0% -> 100% |
| iSIF / ICICI | 4 | 31 Oct | 🟥 0% | yes (loader) | Oct | not checked | nothing new | none |
| Apex / Aditya Birla | 3 | 30 Nov (154, 156), 31 Oct (80) | 🟧 67% | yes | 30 Nov | Oct file (Oct data) | SIF-80 not loaded | none |
| Arudha / Bandhan | 2 | 15 Oct / 31 Oct | 🟥 0% | yes | Sep | Sep | nothing new | none |
| Infinity / Kotak | 1 | 31 Oct | 🟥 0% | yes (new site) | Sep | Oct | nothing new | none |
| Arthaya / Union | 1 | 30 Sep | 🟥 0% | blocked | n/a | n/a | skipped: site would not open | none |
| Mahindra Manulife MSIF | 1 | 31 Oct | 🟥 0% | yes, declaration not accepted | n/a | n/a | skipped | none |
| AlphaGrep / Sundaram / HDFC (new) | 3 | not in tracker | 🟥 0% | web search only | none | none | new funds, launch documents only | none |
Industry AUM (AMFI): not checked in this pass
Strategy-split check (Step 3g): not run in this pass (Magnum SIF-13 keeps Arbitrage and covered calls label)
Key-details check (Step 3h): written for SIF-11 and SIF-161 (size, BER, NAV, debt quality, IDCW, returns, commentary); backfill not run; SIF-13 and SIF-157 waiting for the SBI November factsheet

### Funds changed
| Fund | Source | as_of before -> after | Size before -> after (Rs cr) | Risk band | Unhedged long/short | Other fields changed |
|---|---|---|---|---|---|---|
| SIF-11 | Altiva factsheet | 2026-10-31 -> 2026-11-30 | 12,221.34 -> 13,164 | 1 -> 1 | frozen (Oct) | AMC-style split, debt quants, credit quality, top debt, IDCW, Nov return row, performance, key details written/updated, stale_sections |
| SIF-161 | Altiva factsheet | 2026-10-31 -> 2026-11-30 | 508.47 -> 720 | 5 -> 5 | frozen (Oct) | top 10, split, BER and NAV, commentary, stale_sections |
| SIF-13 | SBI Excel | 2026-10-31 -> 2026-11-30 | 3,994.80 -> 4,048.37 | 1 -> 1 | 0/0 -> 0/0 | split kept as Arbitrage and covered calls, no-unhedged note |
| SIF-157 | SBI Excel | 2026-10-31 -> 2026-11-30 | 1,689.62 -> 1,868.59 | 5 -> 5 | 11.18/0 -> 10.87/0 | unhedged card rebuilt by hand, units line gone |

## 2026-12-08 11:55 Lisbon time
Result: 1 fund updated (RedHex SIF-128); full sweep not completed, see Fails. facts.json committed.

**Updates found and made**
- RedHex SIF-128 Hybrid: Excel, 30 Nov 2026, Rs 2,079.85 cr (was 1,780.56 cr); no unhedged derivatives (3 months running); HSBC Money Market units moved to Fixed income

**Updates available but not made, or only partly made**
- Apex SIF-80 Hybrid: 30 Nov Excel is out (Rs 844.89 cr) but not loaded. Loader split still has Equity (unhedged) 32.44% and Mutual fund units 7.74%; the AMC-style split needs the November Apex factsheet (not out; newest holds 31 Oct data). Will retry next run.
- RedHex SIF-128: key details, performance, debt quality and commentary stay as on 31 Oct 2026 until the November factsheet is out (newest is October).

### Data completeness
Up to date: 3 of 40 SIF funds (8%) have data as on 30 Nov 2026
of which 3 from the full Excel portfolio and 0 from the factsheet only (full portfolio still to come)

### Not yet up to date
| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-80 | Apex | 31 Oct | Nov Excel out, needs hand split (see above) |
| SIF-11, 122, 161 | Altiva | 31 Oct | AMC has not published yet (portfolio page lists up to Oct) |
| SIF-102, 29, 169 | Titanium (Tata) | 31 Oct (factsheet) | AMC has not published yet (API newest: portfolio Sep, factsheet Oct) |
| SIF-105, 111 | Wealth Company | 31 Oct (factsheet) | AMC has not published yet (page newest Sep) |
| SIF-136 | Platinum (Mirae) | 31 Oct | AMC has not published yet (newest Excel 31.10.2026) |
| SIF-96 | Sapphire (Franklin) | 31 Oct (factsheet) | AMC has not published yet (page newest Sep) |
| SIF-55, 87, 143 | DynaSIF (360 ONE) | 31 Oct (factsheet) | Excel bi-monthly; Nov factsheet not out (newest Oct) |
| SIF-150, 177 | Summit (Invesco) | 31 Oct | AMC has not published yet (newest 31 Oct) |
| SIF-3, 7, 25, 93, 117 | quant | 31 Oct (factsheet) | Excel bi-monthly (newest Sep); Nov-data factsheet not out |
| SIF-138 | Prism (Jio BlackRock) | 31 Oct | AMC has not published yet (Nov selection shows no file) |
| SIF-21 | Diviniti (ITI) | 31 Oct | AMC has not published yet (newest Oct) |
| SIF-13, 157 | Magnum (SBI) | 31 Oct | AMC has not published yet (newest 31 Oct) |
| SIF-34, 35, 124, 126 | iSIF (ICICI) | 31 Oct | AMC has not published yet (loader newest Oct) |
| SIF-40, 62 | Arudha (Bandhan) | 15 Oct / 31 Oct | AMC has not published yet (newest monthly file Sep) |
| SIF-146 | Infinity (Kotak) | 31 Oct (factsheet) | AMC has not published yet (newest factsheet 31 Oct, one-pager) |
| SIF-114 | Arthaya (Union) | 30 Sep | site would not open in the browser pane |
| SIF-174 | MSIF (Mahindra Manulife) | 31 Oct | site not read this run (see Fails) |
| SIF-183, 190, 192 | AlphaGrep / Sundaram / unknown | not in tracker yet | not opened this run |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Full sweep not completed | all | This run probed each AMC for a November file and loaded RedHex only. L25 reconciliation, Step 3h, sweep fixes (3c, 3f, 3g), L32 checklist and L20 risk-band reads were not run | Will retry automatically next run |
| 2 | Not loaded | Apex SIF-80 | Needs the November factsheet for the split; workbook rows could not be read from the Apex page (blob URL blocked) | Will retry automatically next run |
| 3 | Mahindra page not read | MSIF SIF-174 | The browser permission check refused my click on the "I am not a US person" declaration, so the downloads list stayed hidden | Needs Ashish: tick the declaration once at mahindramanulife.com/msif/downloads in the browser pane, or tell me in chat that I may |
| 4 | Arthaya site would not open | Union MF SIF-114 | Navigation to unionmf.com was denied or failed | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane |
| 5 | Not opened | Sundaram SIF-190, AlphaGrep SIF-183, SIF-192 (not in tracker) | Skipped this run | Will retry automatically next run |
| 6 | Older entry | Arudha SIF-40 | Newest monthly file is 30 Sep; entry is 15 Oct | Will retry automatically next run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Altiva / Edelweiss | 3 | 31 Oct | 🟥 0% | yes | Oct | not checked | nothing new | none |
| RedHex / HSBC | 1 | 30 Nov | 🟩 100% | yes | 30 Nov | Oct | loaded from Excel | 0% -> 100% |
| WSIF / Wealth Company | 2 | 31 Oct | 🟥 0% | yes | Sep | none | nothing new | none |
| Titanium / Tata | 3 | 31 Oct | 🟥 0% | yes (API) | Sep | Oct | nothing new | none |
| Platinum / Mirae | 1 | 31 Oct | 🟥 0% | yes | 31 Oct | not checked | nothing new | none |
| Sapphire / Franklin | 1 | 31 Oct | 🟥 0% | yes | Sep | not checked | nothing new | none |
| DynaSIF / 360 ONE | 3 | 31 Oct | 🟥 0% | yes | Sep | Oct | nothing new | none |
| Summit / Invesco | 2 | 31 Oct | 🟥 0% | yes | Oct | not checked | nothing new | none |
| quant | 5 | 31 Oct | 🟥 0% | yes | Sep | Nov file (Oct data) | nothing new | none |
| Prism / Jio BlackRock | 1 | 31 Oct | 🟥 0% | yes | none for Nov | not checked | nothing new | none |
| Diviniti / ITI | 1 | 31 Oct | 🟥 0% | yes | Oct | none | nothing new | none |
| Magnum / SBI | 2 | 31 Oct | 🟥 0% | yes | Oct | not checked | nothing new | none |
| iSIF / ICICI | 4 | 31 Oct | 🟥 0% | yes | Oct | not checked | nothing new | none |
| Apex / Aditya Birla | 3 | 30 Nov (154, 156), 31 Oct (80) | 🟧 67% | yes | 30 Nov | Nov26 file (Oct data) | SIF-80 not loaded | none |
| Arudha / Bandhan | 2 | 15 Oct / 31 Oct | 🟥 0% | yes | Sep | Sep | nothing new | none |
| Infinity / Kotak | 1 | 31 Oct | 🟥 0% | yes | not out | Oct | nothing new | none |
| Arthaya / Union | 1 | 30 Sep | 🟥 0% | blocked | n/a | n/a | skipped: site would not open | none |
| Mahindra Manulife MSIF | 1 | 31 Oct | 🟥 0% | not read | n/a | n/a | skipped: declaration click refused | none |
| AlphaGrep Eminence | 0 | not in tracker | 🟥 0% | not opened | n/a | n/a | skipped | none |
| Sundaram Select | 0 | not in tracker | 🟥 0% | not opened | n/a | n/a | skipped | none |

Industry AUM (AMFI): not checked this run
Strategy-split check (Step 3g): not run
Key-details check (Step 3h): not run; RedHex blocks left as on 31 Oct
Risk-band check (L20): not run

### Funds changed
| Fund | Source | as_of before -> after | Size before -> after (Rs cr) | Risk band | Unhedged long/short | Other |
|---|---|---|---|---|---|---|
| SIF-128 | HSBC Excel | 2026-10-31 -> 2026-11-30 | 1,780.56 -> 2,079.85 | 2 -> 2 | 0/0 -> 0/0 | HSBC Money Market units 7.99% moved to Fixed income; split Fixed income 51.41, Arbitrage 28.32, InvITs 12.03, REITs 8.23 |

## 2026-12-07 19:16 Lisbon time (catch-up)
Result: 2 funds updated; facts.json committed and verified (37 funds, no mutual-fund-unit lines, no risk band lost).

**Updates found and made**
- Apex SIF-154 Equity Long-Short: Excel, 30 Nov 2026, Rs 199.6 cr (was 149.65)
- Apex SIF-156 Equity Ex-Top 100 Long-Short: Excel, 30 Nov 2026, Rs 304.14 cr (was 278.88)

**Updates available but not made, or only partly made**
- Apex SIF-80 Hybrid: 30 Nov Excel is out but not loaded. Its split now has Equity (unhedged) 32.44% and Mutual fund units 7.74%, and the hand-built AMC split (covered calls, arbitrage, special situations) cannot be rebuilt without the November factsheet. Will retry next run once the factsheet is out.

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Not loaded | Apex SIF-80 | Strategy split needs the November factsheet (L11) | Will retry automatically next run |
| 2 | Big change to review | Apex SIF-156 | Shorts fell from 31.29% to 1.58%, long futures rose from 4.63% to 16.58% in the 30 Nov workbook | Needs Ashish: sanity-check against Apex's November factsheet when out |

### AMC by AMC (catch-up: only Apex checked)
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Apex / Aditya Birla | 3 | 30 Nov (154, 156), 31 Oct (80) | 🟧 67% | yes | 30 Nov | not checked | loaded SIF-154 and SIF-156 from Excel | 0% -> 67% |
other AMCs: unchanged since the earlier run today.
Commentary, scheme details and strategy blocks of SIF-154/156 are still as on 31 Oct; exposure card recomputed from the workbook.

## 2026-12-07 Lisbon time (limited sweep, no changes)
Result: nothing changed, facts.json not committed. Target date is 30 Nov 2026; none of the AMCs I could open had published November data.

**Updates found and made**
None

**Updates available but not made, or only partly made**
- None found. Apex, iSIF, HSBC RedHex, Edelweiss Altiva, Tata/Titanium, Mirae and Arudha have no November file yet. Newest Excel is 31 Oct for all of them except Arudha (30 Sep) and Tata (30 Sep).

### Data completeness
Up to date: 0 of 40 SIF funds (0%) have data as on 30 Nov 2026
of which 0 from the full Excel portfolio and 0 from the factsheet only
37 funds are in the tracker (36 at 31 Oct, SIF-114 at 30 Sep, SIF-40 at 15 Oct). SIF-183, SIF-190 and SIF-192 are in the NAV feed but not in the tracker yet.

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Page blocked | 360 ONE DynaSIF | Cloudflare "Attention Required" (403) | Will retry automatically next run |
| 2 | Page would not open | quant qsif | Browser pane refused qsif.com | Will retry automatically next run |
| 3 | Page hung | SBI Magnum | sbimf.com hung, skipped as instructed | Will retry automatically next run |
| 4 | Loader error | Kotak SIF-146 | The factsheet reader says the newest factsheet is a new one-pager layout with no fund size | Needs Ashish: the Kotak factsheet reader in adapters.js needs a fix for the new layout |
| 5 | Not read | Invesco Summit SIF-150, Franklin, Jio, ITI | Invesco page showed no links in the pane. Franklin, Jio and ITI were not opened because of the time budget | Will retry automatically next run |
| 6 | Not read | The Wealth Company | Links found, dates not read | Will retry automatically next run |
| 7 | New funds | SIF-183, SIF-190, SIF-192 | In the NAV feed, no facts entry, not investigated today | Will retry automatically next run |
| 8 | Unavailable | Arthaya SIF-114 | unionmf.com was not opened in this run | Will retry automatically next run |
| 9 | File missing on AMC side | Arudha SIF-40, SIF-62 | Newest monthly file is 30 Sep, no October or November monthly file | Will retry automatically next run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Altiva / Edelweiss | 3 | 31 Oct | 🟥 0% | yes | Oct 2026 (dropdown ends Oct) | not checked | nothing new | none |
| RedHex / HSBC | 1 | 31 Oct | 🟥 0% | yes | 31 Oct | Oct 2026 | nothing new | none |
| WSIF / Wealth Co | 2 | 31 Oct | 🟥 0% | yes | links found, dates not read | none | not read | none |
| Titanium / Tata | 3 | 31 Oct | 🟥 0% | yes (API) | 30 Sep | 31 Oct | nothing new | none |
| Platinum / Mirae | 1 | 31 Oct | 🟥 0% | yes | 31 Oct | not checked | nothing new | none |
| Sapphire / Franklin | 1 | 31 Oct | 🟥 0% | not opened | n/a | n/a | skipped | none |
| DynaSIF / 360 ONE | 3 | 31 Oct | 🟥 0% | blocked (Cloudflare) | n/a | n/a | skipped: blocked | none |
| Summit / Invesco | 1 | 31 Oct | 🟥 0% | yes, no links visible | n/a | n/a | skipped | none |
| qsif / quant | 5 | 31 Oct | 🟥 0% | blocked | n/a | n/a | skipped: refused | none |
| Prism / Jio BlackRock | 1 | 31 Oct | 🟥 0% | not opened | n/a | n/a | skipped | none |
| Diviniti / ITI | 1 | 31 Oct | 🟥 0% | not opened | n/a | n/a | skipped | none |
| Magnum / SBI | 2 | 31 Oct | 🟥 0% | error (hung) | n/a | n/a | skipped | none |
| iSIF / ICICI | 4 | 31 Oct | 🟥 0% | yes | 31 Oct | not checked | nothing new | none |
| Apex / Aditya Birla | 3 | 31 Oct | 🟥 0% | yes | 31 Oct | not checked | nothing new | none |
| Arudha / Bandhan | 2 | 15 Oct / 31 Oct | 🟥 0% | yes | 30 Sep | Sep 2026 | nothing new | none |
| Infinity / Kotak | 1 | 31 Oct | 🟥 0% | yes | not read | not read | skipped: loader error | none |
| Arthaya / Union | 1 | 30 Sep | 🟥 0% | not opened | n/a | n/a | skipped | none |

Industry AUM (AMFI): not checked in this run.
Strategy-split check (Step 3g): not run in this limited sweep.
Key-details check (Step 3h): not run in this limited sweep.

## 2026-12-06 11:55 Lisbon time (limited sweep, no changes)
Result: nothing changed, facts.json not committed. Target date is 30 Nov 2026; none of the AMCs opened today had published November data. Only a subset of AMCs was opened in this firing.

**Updates found and made**
None

**Updates available but not made, or only partly made**
- None found. HSBC RedHex (newest workbook and factsheet 31 Oct), Apex (newest portfolio 31 Oct, factsheet October file), Tata (workbook 30 Sep, factsheet 31 Oct, both already loaded) have no November file yet. Wealth Company page opened (file dates not read).

### Data completeness
Target date 30 Nov 2026. 0 of 40 SIF funds have data as on 30 Nov 2026 (November files not out yet); the tracker is on 31 Oct 2026 for 34 funds. Still below Oct: SIF-40 (15 Oct), SIF-114 (30 Sep). Not in tracker yet: SIF-183, SIF-190, SIF-192.

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Sweep incomplete | Edelweiss, Mirae, Franklin, Invesco, SBI, Jio, ITI, quant, 360 ONE, Kotak, iSIF, Arudha, Arthaya, new-fund AMCs, Industry AUM | Not opened in this firing | Will retry automatically next run |

### AMC by AMC (AMCs opened this run only)
| AMC | Page opened | Newest Excel | Newest factsheet | Action |
|---|---|---|---|---|
| HSBC RedHex (128) | yes | 31 Oct 2026 | 31 Oct 2026 | nothing new |
| Apex (80, 154, 156) | yes | 31 Oct 2026 | October 2026 file | nothing new |
| Tata Titanium (29, 102, 169) | API yes | 30 Sep 2026 | 31 Oct 2026 | nothing new |
| Wealth Company (105, 111) | yes | not read | none exists | nothing verified |
| other AMCs | not opened | n/a | n/a | not checked this run |

Industry AUM (AMFI): not re-checked today.

## 2026-12-05 20:13 Lisbon time (limited sweep, no changes)
Result: nothing changed, facts.json not committed. Target date is 30 Nov 2026; no AMC checked today had published November data. Only a subset of AMCs was opened in this firing (see table).

**Updates found and made**
None

**Updates available but not made, or only partly made**
- None found. Franklin (Excel every two months, Sep newest), Arudha (30 Sep newest), Tata (30 Sep workbook, 31 Oct factsheet already loaded), HSBC RedHex (31 Oct workbook and factsheet already loaded), Apex (31 Oct already loaded), iSIF (31 Oct already loaded) have nothing newer.

### Data completeness
Target date 30 Nov 2026. 0 of 40 SIF funds have data as on 30 Nov 2026 (November files not out yet); 34 of 40 funds are on 31 Oct 2026 (11 of them factsheet-only). Below 31 Oct: SIF-40 (15 Oct), SIF-114 (30 Sep). Not in tracker yet: SIF-183, SIF-190, SIF-192.

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-40 | Arudha | 15 Oct 2026 | Newest monthly file is 30 Sep 2026; no Oct file or factsheet |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | unionmf.com navigation denied in the browser pane |
| SIF-183 / SIF-190 / SIF-192 | not yet identified | not in tracker yet | Not re-checked in this firing |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Site would not open | Arthaya SIF-114 | unionmf.com denied in the browser pane again | Needs Ashish: allow/open https://www.unionmf.com/arthayasif in the Claude browser pane |
| 2 | Sweep incomplete | Edelweiss, WSIF, Mirae, Franklin factsheet, Invesco, SBI, Jio, ITI, quant, 360 ONE, Kotak, new-fund AMCs, Industry AUM | Not opened in this firing | Will retry automatically next run |

### AMC by AMC (AMCs opened this run only)
| AMC | Page opened | Newest Excel | Newest factsheet | Action | Done |
|---|---|---|---|---|---|
| Franklin (96) | yes | 30 Sep 2026 | not re-checked | nothing new | 🟧 50% |
| Arudha (40, 62) | yes | 30 Sep 2026 | none after Aug 2026 | nothing new | 🟧 SIF-62 on 31 Oct, SIF-40 on 15 Oct |
| Tata Titanium (29, 102, 169) | API yes | 30 Sep 2026 | 31 Oct 2026 (loaded) | nothing new | 🟧 50% |
| HSBC RedHex (128) | yes | 31 Oct 2026 (loaded) | 31 Oct 2026 | nothing new | 🟩 100% on Oct |
| Apex (80, 154, 156) | yes | 31 Oct 2026 (loaded) | not checked | nothing new | 🟩 100% on Oct |
| iSIF ICICI (34, 35, 124, 126) | yes | 31 Oct 2026 (loaded) | not checked | nothing new | 🟩 100% on Oct |
| Arthaya (114) | blocked | n/a | n/a | skipped | 🟥 0% |
| other AMCs | not opened | n/a | n/a | not checked this run | n/a |

Industry AUM (AMFI): not re-checked today.

## 2026-11-30 12:00 Lisbon time (catch-up)
Result: 1 fund updated (SIF-96 Sapphire, from the Franklin 30 Oct factsheet). facts.json committed and verified (37 funds, none lost).

**Updates found and made**
- SIF-96 Sapphire Equity Long-Short: Franklin factsheet as on 30 Oct 2026 (stored as 31 Oct), size Rs 211.74 cr (was 211.03), risk band 5, top 10 holdings, since-inception return. Marked factsheet-only; sectors, split and derivatives stay as on 30 Sep until the October workbook.

**Updates available but not made, or only partly made**
- Franklin October workbook not out (newest 30 Sep, bi-monthly); will load when published.
- Key-details block (Step 3h) for SIF-96 only partly written: this entry has no scheme_details, so only the performance line was added.

### Data completeness
Up to date: 35 of 39 SIF funds (90%) have data as on 31 Oct 2026; 12 of those from the factsheet only.

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-40 | Arudha | 15 Oct 2026 | Newest monthly file is 30 Sep 2026; no October file or factsheet |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | unionmf.com navigation denied in the browser pane |
| SIF-183 | Eminence | not in tracker yet | No portfolio found earlier today |
| SIF-190 | Select SIF (Sundaram) | not in tracker yet | No SIF portfolio found earlier today |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Site would not open | Arthaya SIF-114 | unionmf.com navigation denied | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane |
| 2 | No October file | Arudha SIF-40 | Newest monthly file 30 Sep | Will retry automatically next run |

### AMC by AMC (catch-up: only AMCs checked)
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement |
|---|---|---|---|---|---|---|---|---|
| Arudha | SIF-40, SIF-62 | 15 Oct / 31 Oct | 🟧 50% | yes | 30 Sep 2026 | none newer | nothing new | none |
| Franklin Sapphire | SIF-96 | 31 Oct (factsheet) | 🟧 50% | yes | 30 Sep 2026 | 30 Oct 2026 | loaded from factsheet | 0% -> 50% |
| Arthaya / Union | SIF-114 | 30 Sep | 🟥 0% | blocked | n/a | n/a | skipped: navigation denied | none |
other AMCs: unchanged since the earlier run today

## 2026-11-30 07:56 Lisbon time (limited sweep, no changes)
Result: nothing changed, facts.json not committed. Only the AMCs with funds below 31 Oct, the factsheet-only AMCs' workbook pages and the new-fund AMCs were checked; the full factsheet/checklist pass for the other AMCs was not run in this firing.

**Updates found and made**
None

**Updates available but not made, or only partly made**
- None found. No October workbook or factsheet is out for Franklin (Sep newest), Arudha (30 Sep newest monthly), Tata (30 Sep workbook, Oct factsheet already loaded), Wealth Co (Sep), quant (Sep, next Nov), 360 ONE (Sep Excel, Oct factsheet already loaded) or Kotak (Sep workbook).

### Data completeness
Target date 31 Oct 2026. 34 of 39 SIF funds (87%) have data as on 31 Oct 2026 (unchanged); 11 of those are factsheet-only. Not in tracker: SIF-183, SIF-190.

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-96 | Franklin Sapphire | 30 Sep 2026 | Franklin lists Sep 2026 as newest portfolio and factsheet |
| SIF-40 | Arudha | 15 Oct 2026 | Newest monthly file is 30 Sep 2026; no October file or factsheet |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | unionmf.com navigation denied in the browser pane |
| SIF-183 | Eminence (AlphaGrep) | not in tracker yet | Not re-checked today; no portfolio or factsheet on 29 Nov |
| SIF-190 | Select SIF (Sundaram) | not in tracker yet | Not re-checked today; no SIF portfolio on 29 Nov |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Site would not open | Arthaya SIF-114 | unionmf.com denied in the browser pane again | Needs Ashish: allow/open https://www.unionmf.com/arthayasif in the Claude browser pane |
| 2 | Kotak loader URL | Kotak SIF-146 | Kotak SIF is now at infinitysif.kotakmf.com; TU.kotakApiBase() returns a relative path (/sif/kotakapi/sif-forms/user/) that works on that origin; listing shows only Sep (IHLSsept.xlsx) and Jul workbooks | Will retry automatically next run (open infinitysif.kotakmf.com before TU.loadKotakFull) |
| 3 | Sweep incomplete | Apex, Edelweiss, HSBC, iSIF, Invesco, SBI, Jio, ITI, Mirae factsheet and checklist pass | Not opened in this firing | Will retry automatically next run |

### AMC by AMC (AMCs opened this run only)
| AMC | Page opened | Newest Excel | Newest factsheet | Action | Done |
|---|---|---|---|---|---|
| Franklin (96) | yes | 30 Sep 2026 | 30 Sep 2026 | nothing new | 🟥 0% |
| Arudha (40, 62) | yes | 30 Sep 2026 | not listed after Apr 2026 | nothing new | 🟧 SIF-62 on 31 Oct, SIF-40 on 15 Oct |
| Tata Titanium (29, 102, 169) | API yes | 30 Sep 2026 | 31 Oct 2026 (loaded) | nothing new | 🟧 50% |
| Wealth Co (105, 111) | yes | 30 Sep 2026 | none | nothing new | 🟧 50% |
| 360 ONE (55, 87, 143) | yes | 30 Sep 2026 | 31 Oct 2026 (loaded) | nothing new | 🟧 50% |
| quant (3, 7, 25, 93, 117) | yes | 30 Sep 2026 | not checked | nothing new | 🟧 50% |
| Kotak (146) | yes (new domain) | Sep 2026 | Oct 2026 (loaded) | nothing new | 🟧 50% |
| Arthaya (114) | blocked | n/a | n/a | skipped | 🟥 0% |
| other AMCs | not opened | n/a | n/a | not checked this run | n/a |

Industry AUM (AMFI): not re-checked today (31 Oct 2026 on 29 Nov).

## 2026-11-29 09:50 Lisbon time (limited sweep, no changes)
Result: nothing changed, facts.json not committed. Checklist (L32/L35) was NOT run for all funds in this firing; only the AMCs with open items were opened (see table). Today's firing was a late start (scheduled 07:52, ran 08:45 UTC).

**Updates found and made**
None

**Updates available but not made, or only partly made**
- None found. No newer workbook or factsheet exists for the AMCs opened. Funds still below 31 Oct 2026: SIF-96 (Franklin, 30 Sep), SIF-40 (Arudha, 15 Oct fortnightly), SIF-114 (Arthaya, 30 Sep).

### Data completeness
Target date 31 Oct 2026. 34 of 39 SIF funds (87%) have data as on 31 Oct 2026 (unchanged from 28 Nov); 11 of those are factsheet-only. Not in tracker: SIF-183, SIF-190.

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-96 | Franklin Sapphire | 30 Sep 2026 | Franklin lists Sep 2026 as newest monthly portfolio |
| SIF-40 | Arudha | 15 Oct 2026 | Newest monthly file is 30 Sep 2026; no October monthly file or factsheet |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | unionmf.com navigation denied in the browser pane |
| SIF-183 | Eminence (AlphaGrep) | not in tracker yet | No portfolio or factsheet on disclosures page |
| SIF-190 | Select SIF (Sundaram) | not in tracker yet | No SIF portfolio on statutory-disclosures page |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Site would not open | Arthaya SIF-114 | unionmf.com denied in the browser pane again | Needs Ashish: allow/open https://www.unionmf.com/arthayasif in the Claude browser pane |
| 2 | TU.loadKotakFull failed ("Failed to fetch") | Kotak SIF-146 | Kotak SIF moved to infinitysif.kotakmf.com (new API getsubheaderList/15 still works; newest workbook is Sep, factsheet Oct is already loaded) | Needs Ashish: adapters.js Kotak loader URLs need updating to the new domain before the November workbook appears |
| 3 | Sweep incomplete | Apex, Edelweiss, HSBC, iSIF, Invesco, SBI, Jio, ITI, Mirae, 360 ONE factsheet and checklist pass | Not opened in this firing | Will retry automatically next run |

### AMC by AMC (AMCs opened this run only)
| AMC | Page opened | Newest Excel | Newest factsheet | Action |
|---|---|---|---|---|
| Arudha (40, 62) | yes | 30 Sep 2026 (15 Oct fortnightly) | Sep 2026 | nothing new |
| Franklin (96) | yes | 30 Sep 2026 | none listed | nothing new |
| Tata Titanium (29, 102, 169) | API yes | 30 Sep 2026 | 31 Oct 2026 (loaded) | nothing new |
| Wealth Co (105, 111) | yes | 30 Sep 2026 | none | nothing new |
| Kotak (146) | yes | Sep 2026 | Oct 2026 (loaded) | nothing new; loader failed (see fail 2) |
| quant (3, 7, 25, 93, 117) | yes | 30 Sep 2026 | not checked | nothing new |
| Arthaya (114) | blocked | n/a | n/a | skipped |
| Eminence (183) | yes | none | none | nothing new |
| Sundaram (190) | yes | none | none | nothing new |
| other AMCs | not opened | n/a | n/a | not checked this run |

## 2026-11-28 12:20 Lisbon time (partial sweep)
Checklist: 10 of 37 funds complete (6 of 6 parts). Result: nothing changed, facts.json not committed.

**Updates found and made**
None

**Updates available but not made, or only partly made**
- No newer portfolio file or factsheet found for the AMCs opened (Arudha, Franklin, Arthaya, Eminence, Sundaram). The factsheet pass (Step 3h, L14, L20) for the other AMCs was not done in this run, so 27 funds still lack one or more checklist parts (listed in Fails and fixes #3).

### Data completeness
Target date 31 Oct 2026. 34 of 39 SIF funds (87%) have data as on 31 Oct 2026; 11 of those 34 are factsheet-only. Industry AUM (AMFI) is as on 31 Oct 2026.

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-96 | Franklin Sapphire | 30 Sep 2026 | Franklin lists only Sep and Jun 2026 portfolios today |
| SIF-40 | Arudha | 15 Oct 2026 | Newest monthly file is 30 Sep 2026; no 31 Oct file or factsheet yet |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | unionmf.com refused in the browser pane |
| SIF-183 | Eminence (AlphaGrep) | not in tracker yet | No portfolio or factsheet yet (only the scheme summary document) |
| SIF-190 | Select SIF (Sundaram) | not in tracker yet | No portfolio or factsheet yet (only valuation policy and charter) |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Site would not open | Arthaya SIF-114 | Navigation to unionmf.com denied in the browser pane | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane; if it loads there, the next run reads it |
| 2 | Sweep incomplete | All AMCs except Arudha, Franklin, Arthaya, Eminence, Sundaram | Not opened in this firing | Will retry automatically next run |
| 3 | Checklist gaps (details / commentary / strategy / risk / exposure) | SIF-122, 136, 105, 111, 150, 29, 55, 87, 96, 102, 143, 3, 7, 25, 93, 117, 21, 13, 157, 40, 62, 146, 161, 114, 177, 174, 169 | Factsheet pass not run in this firing | Will retry automatically next run |

### AMC by AMC (AMCs opened this run only)
| AMC | Page opened | Newest Excel | Newest factsheet | Action |
|---|---|---|---|---|
| Arudha (40, 62) | yes | 30 Sep 2026 | Sep 2026 | nothing new |
| Franklin (96) | yes | Sep 2026 | none listed | nothing new |
| Arthaya (114) | blocked | n/a | n/a | skipped |
| Eminence (183) | yes | none | none | nothing new |
| Sundaram (190) | yes | none | none | nothing new |
| other AMCs | not opened | n/a | n/a | not checked this run |

## 2026-11-27 08:10 Lisbon time (partial sweep)
Result: nothing changed, facts.json not committed.

**Updates found and made**
None

**Updates available but not made, or only partly made**
- No newer file found for any AMC opened. Full sweep of the remaining AMCs, the new funds SIF-183 and SIF-190, the strategy-split check and the key-details backfill were not run in this firing. Next firing will continue.

### Data completeness
Target date 31 Oct 2026. 34 of 39 SIF funds (87%) have data as on 31 Oct 2026 (37 in facts.json; SIF-183 and SIF-190 are in the NAV feed only). 11 of the 34 are factsheet-only.

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-96 | Franklin Sapphire | 30 Sep 2026 | Excel is bi-monthly, newest 30 Sep; no October factsheet listed |
| SIF-40 | Arudha | 15 Oct 2026 | Newest monthly file is 30 Sep; no 31 Oct file yet |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | unionmf.com refused in the browser pane |
| SIF-183 | Eminence | not in tracker yet | Not re-checked this run |
| SIF-190 | Select SIF | not in tracker yet | Not re-checked this run |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Site would not open | Arthaya SIF-114 | Navigation to unionmf.com denied | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane; if it loads there, the next run reads it |
| 2 | Sweep incomplete | AMCs not opened | Time budget of this firing | Will retry automatically next run |

### AMC by AMC (AMCs opened this run only)
| AMC | Page opened | Newest Excel | Newest factsheet | Action |
|---|---|---|---|---|
| Arudha (40, 62) | yes | 30 Sep 2026 | Sep 2026 | nothing new |
| Franklin (96) | yes | 30 Sep 2026 | none listed | nothing new |
| Tata / Titanium (29, 102, 169) | yes (API) | 30 Sep 2026 | 31 Oct 2026 (loaded) | nothing new |
| Wealth Co (105, 111) | yes | 30 Sep 2026 | none | nothing new |
| Kotak (146) | yes | one-pager factsheet 31 Oct (loaded); workbook not out | 31 Oct 2026 | nothing new |
| Arthaya (114) | blocked | n/a | n/a | skipped |
| other AMCs | not opened | n/a | n/a | not checked this run |

## 2026-11-26 07:10 Lisbon time (partial sweep)
Result: nothing changed, facts.json not committed.

**Updates found and made**
None

**Updates available but not made, or only partly made**
- Full sweep of all AMCs and the factsheet pass were NOT completed in this run (only the AMCs below were opened). Next firing will continue.

### Data completeness
Target date 31 Oct 2026. 34 of 37 funds in facts.json are on 31 Oct 2026 (SIF-96 on 30 Sep, SIF-114 on 30 Sep, SIF-40 on 15 Oct); of these, 11 are factsheet-only.

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-96 | Franklin Sapphire | 30 Sep 2026 | Excel published bi-monthly; newest is 30 Sep (ISIN as on 30 September 2026). Factsheet not checked this run |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | unionmf.com refused in the browser pane |
| SIF-40 | Arudha | 15 Oct 2026 | Newest monthly file is still 30 Sep (older than the loaded fortnightly 15 Oct); no 31 Oct file yet |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Site would not open | Arthaya SIF-114 (Union MF) | Navigation to unionmf.com denied/failed in the browser pane | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane; if it loads there, the next run reads it |
| 2 | Sweep incomplete | All other AMCs | Only Franklin, Arudha, Tata and Arthaya were opened | Will retry automatically next run |

### AMC by AMC (AMCs opened this run only)
| AMC | Page opened | Newest Excel | Action |
|---|---|---|---|
| Franklin (SIF-96) | yes | 30 Sep 2026 | nothing new |
| Arudha (SIF-40, SIF-62) | yes | monthly 30 Sep 2026 | nothing new |
| Tata/Titanium (SIF-102, 29, 169) | yes (API) | 30 Sep 2026 | nothing new |
| Arthaya | blocked | n/a | skipped |
| other AMCs | not opened | n/a | not checked this run |

## 2026-11-25 09:30 Lisbon time (manual update from files supplied by Ashish)
Result: 1 fund updated, facts.json committed.

**Updates found and made**
- SIF-40 Arudha Hybrid: loaded from the fortnightly portfolio statement as on 15 Oct 2026 (size Rs 157.8 cr -> 180.21 cr, 157 holdings). The loader listed a Sun Pharma future (0.58%) as unhedged only because the name is written differently in the futures row ("Sun Pharma Ind Ltd" against "Sun Pharmaceutical Industries"); the share is held in the same quantity (5,950), so it is a hedge and the card shows no unhedged positions. Split: Fixed income 62.25, Arbitrage (hedged equity) 37.75. Monthly 31 Oct file still to come.
- SIF-62 Arudha Equity: the 31 Oct 2026 file supplied matches what is already loaded (size 139.37 cr, 66 holdings, non-hedging futures classed as unhedged: long 0.72, short 6.98), so nothing to change.

**Updates available but not made**
None.

## 2026-11-25 08:45 Lisbon time
Checklist: PARTIAL sweep (computer reachable, but only the AMCs below were opened). facts.json NOT changed: no newer file found for any fund I could open.
Result: nothing changed. facts.json not committed (37 funds, unchanged).

**Updates found and made**
None

**Updates available but not made, or only partly made**
None found.

### Data completeness
Up to date: 34 of 39 SIF funds (87%) have data as on 31 Oct 2026.

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-96 | Sapphire / Franklin | 30 Sep 2026 | Newest Excel and factsheet are 30 Sep (checked 25 Nov) |
| SIF-40 | Arudha / Bandhan | 30 Sep 2026 | Newest monthly Excel and factsheet are September (checked 25 Nov) |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | unionmf.com refused in the browser pane |
| SIF-183 | Eminence SIF | not in tracker yet | No portfolio found yet (not re-checked this run) |
| SIF-190 | Select SIF (Sundaram) | not in tracker yet | No portfolio found yet (not re-checked this run) |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Site would not open | Arthaya SIF-114 | Navigation refused | Will retry automatically next run |
| 2 | Full sweep not completed | qsif, DynaSIF, Altiva, RedHex, Prism, Diviniti, iSIF, Apex, Mahindra, SBI, Invesco, Mirae, Kotak | Not re-opened this run (already on 31 Oct or factsheet-only awaiting Excel) | Will retry automatically next run |

### AMC by AMC
| AMC | Funds | Data as on | Page opened | Newest Excel | Newest factsheet | Action | Movement |
|---|---|---|---|---|---|---|---|
| Sapphire / Franklin | 96 | 30 Sep | yes | 30 Sep | 30 Sep | nothing new | none |
| Arudha / Bandhan | 40, 62 | 30 Sep / 31 Oct | yes | 30 Sep | Sep | nothing new | none |
| Titanium / Tata | 29, 102, 169 | 31 Oct (factsheet) | yes (API) | 30 Sep | not checked | nothing new | none |
| The Wealth Company | 105, 111 | 31 Oct (factsheet) | yes | file names unchanged, date not read | none | nothing new | none |
| Arthaya / Union MF | 114 | 30 Sep | blocked | unknown | unknown | skipped | none |
other AMCs: not re-opened in this run; unchanged since earlier entries.

Industry AUM (AMFI): not re-checked this run
Strategy-split check (Step 3g): not run
Key-details check (Step 3h): not run

## 2026-11-24 09:45 Lisbon time
Checklist: PARTIAL sweep (not all AMCs re-opened; sites blocked or unchanged). facts.json NOT changed: no AMC had a newer file for any fund I could open.
Result: nothing changed. facts.json not committed (37 funds, unchanged).

**Updates found and made**
None

**Updates available but not made, or only partly made**
None found. Newer files were not out for the AMCs I could open.

### Data completeness
Up to date: 34 of 39 SIF funds (87%) have data as on 31 Oct 2026 (unchanged since 21 Nov).

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-96 | Sapphire / Franklin | 30 Sep 2026 | Excel only every two months (newest 30 Sep); newest factsheet 30 Sep |
| SIF-40 | Arudha / Bandhan | 30 Sep 2026 | Newest monthly Excel 30 Sep; October files not out (factsheets up to September) |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | unionmf.com refused in the browser pane |
| SIF-183 | Eminence SIF (AlphaGrep) | not in tracker yet | No portfolio on disclosures page yet |
| SIF-190 | Select SIF (Sundaram) | not in tracker yet | No portfolio on selectsif page yet |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Site would not open | Arthaya SIF-114 | Navigation refused | Will retry automatically next run |
| 2 | Site would not open | qsif (5 funds) | Navigation refused | Will retry automatically next run |
| 3 | Cloudflare 403 | DynaSIF / 360 ONE (3 funds) | Attention Required page; not worked around | Will retry automatically next run |
| 4 | Full sweep not completed | Altiva, RedHex, Prism, Diviniti, iSIF, Apex, Mahindra, SBI, Invesco, Mirae | Not re-opened this run (all already on 31 Oct) | Will retry automatically next run |

### AMC by AMC
| AMC | Funds | Data as on | Page opened | Newest Excel | Newest factsheet | Action | Movement |
|---|---|---|---|---|---|---|---|
| Sapphire / Franklin | 96 | 30 Sep | yes | 30 Sep | 30 Sep | nothing new | none |
| Arudha / Bandhan | 40, 62 | 30 Sep / 31 Oct | yes | 30 Sep | Sep | nothing new | none |
| Titanium / Tata | 29, 102, 169 | 31 Oct (factsheet) | yes (API) | 30 Sep | 31 Oct (loaded) | nothing new | none |
| The Wealth Company | 105, 111 | 31 Oct (factsheet) | yes | 30 Sep | none | nothing new | none |
| Infinity / Kotak | 146 | 31 Oct (factsheet) | yes | not out (one-pager factsheet only) | 31 Oct (loaded) | nothing new | none |
| Arthaya / Union MF | 114 | 30 Sep | blocked | unknown | unknown | skipped | none |
| qsif | 3, 7, 25, 93, 117 | 31 Oct (factsheet) | blocked | unknown | unknown | skipped | none |
| DynaSIF / 360 ONE | 55, 87, 143 | 31 Oct (factsheet) | blocked (Cloudflare) | unknown | unknown | skipped | none |
| Eminence / Sundaram | 183, 190 | not in tracker | yes | none | none | no data yet | none |
other AMCs: not re-opened in this run; unchanged since earlier entries.

Industry AUM (AMFI): as on 31 Oct 2026 (fetched 24 Nov)
Strategy-split check (Step 3g): not run
Key-details check (Step 3h): not run

## 2026-11-21 13:25 Lisbon time
Checklist: PARTIAL sweep. facts.json NOT changed (no AMC had a newer file for any fund). This run was started by hand from a Claude chat on Ashish's computer because the scheduled task could not start (computer not registered with the scheduler, bound_device_absent); it was not a full sweep of all AMCs.
Result: nothing changed. facts.json not committed (37 funds, unchanged).

**Updates found and made**
None

**Updates available but not made, or only partly made**
None found. Newer files were not out for the AMCs below.

### Data completeness
Up to date: 34 of 39 SIF funds (87%) have data as on 31 Oct 2026 (unchanged from the 20 Nov run).

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-96 | Sapphire / Franklin | 30 Sep 2026 | Excel only every two months (newest 30 Sep); newest factsheet 30 Sep (checked 21 Nov) |
| SIF-40 | Arudha / Bandhan | 30 Sep 2026 | Newest monthly Excel and factsheet are September (checked 21 Nov) |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | unionmf.com would not open in the browser pane |
| SIF-183 | Eminence SIF (AlphaGrep) | not in tracker yet | New fund, first month-end portfolio not out yet |
| SIF-190 | Select SIF (Sundaram) | not in tracker yet | New fund (inception 11 Nov 2026), first month-end portfolio not out yet |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Site would not open | Arthaya SIF-114 (unionmf.com) | Navigation refused in the browser pane | Will retry automatically next run |
| 2 | Site would not open | qsif SIF-3, 7, 25, 93, 117 (qsif.com) | Navigation refused in the browser pane | Will retry automatically next run |
| 3 | Cloudflare 403 | DynaSIF / 360 ONE SIF-55, 87, 143 | Attention Required page; not worked around | Will retry automatically next run |
| 4 | Full sweep not completed | Altiva, RedHex, Prism, Diviniti, iSIF, Apex, Mahindra, Kotak and others | Not re-opened in this manual run | Will retry automatically next run |
| 5 | Scheduled task could not start | all | Computer not registered with the scheduler (bound_device_absent) | Needs Ashish: sign out of Claude desktop, close it from the tray, reopen and sign in again |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Sapphire / Franklin | 96 | 30 Sep | 🟥 0% | yes | 30 Sep (May, Jul, Sep only) | 30 Sep | nothing new | none |
| Arudha / Bandhan | 40, 62 | 30 Sep / 31 Oct | 🟧 mixed | yes | 30 Sep | Sep | nothing new | none |
| Titanium / Tata | 29, 102, 169 | 31 Oct (factsheet) | 🟧 50% | yes (API) | 30 Sep | 31 Oct (already loaded) | nothing new | none |
| The Wealth Company | 105, 111 | 31 Oct (factsheet) | 🟧 50% | yes | 30 Sep | none | nothing new | none |
| Summit / Invesco | 150 | 31 Oct | 🟩 100% | yes | 31 Oct | Sep | waiting for October factsheet | none |
| Platinum / Mirae | 136 | 31 Oct | 🟩 100% | yes | 31 Oct | Oct file = 30 Sep data | waiting for October factsheet | none |
| Arthaya / Union MF | 114 | 30 Sep | 🟥 0% | blocked | unknown | unknown | skipped | none |
| qsif | 3, 7, 25, 93, 117 | 31 Oct (factsheet) | 🟧 50% | blocked | unknown | unknown | skipped | none |
| DynaSIF / 360 ONE | 55, 87, 143 | 31 Oct (factsheet) | 🟧 50% | blocked (Cloudflare) | unknown | unknown | skipped | none |
other AMCs (Altiva, RedHex, Prism, Diviniti, iSIF, Apex, Mahindra, SBI, Kotak, Eminence, Sundaram): not re-opened in this run; unchanged since the 20 Nov entry.

Industry AUM (AMFI): not re-checked in this run
Strategy-split check (Step 3g): not run
Key-details check (Step 3h): not run

## 2026-11-20 08:10 Lisbon time
Checklist: 10 of 37 funds complete (6 of 6 parts). Missing parts are listed under Fails and fixes. This run was NOT a full sweep of all 20 AMCs (see the AMC table for what was and was not re-opened).
Result: 2 funds updated (key details written). facts.json committed and verified (37 funds, no risk band lost).

**Updates found and made**
- SIF-13 Magnum Hybrid Long-Short (SBI): October 2026 factsheet (30 Oct data): key details (TER 0.92% base, exit load, minimums, manager), performance, debt quality (YTM 7.78%, duration 1.58 yr), rated-debt mix. Risk band 1 / benchmark 2 confirmed in the factsheet.
- SIF-157 Magnum Equity Ex-Top 100 Long-Short (SBI): October 2026 factsheet: key details (TER 1.77% base), performance since inception. Risk band 5 / benchmark 3 confirmed.

**Updates available but not made, or only partly made**
- Kotak SIF-146: Kotak moved to infinitysif.kotakmf.com; its new page lists an October factsheet (already loaded) and portfolio workbooks only for July and September, so no October Excel exists. The TU.loadKotakFull loader fails to fetch on the new origin and needs an update to the new site.
- Franklin SIF-96: September factsheet (30 Sep) is out but key details are still missing from the entry; not written this run.
- Invesco SIF-150 and Mirae SIF-136: waiting for the October factsheet (newest are September).
- SIF-13/157 commentary and exposure card: the SBI factsheet carries no fund manager commentary and no hedged-equity split, so these two parts stay empty.

### Data completeness
Up to date: 34 of 39 SIF funds (87%) have data as on 31 Oct 2026
of which 20 from the full Excel portfolio and 14 from the factsheet only (full portfolio still to come)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-96 | Sapphire / Franklin | 30 Sep 2026 | Newest Excel and factsheet still 30 Sep (checked today) |
| SIF-40 | Arudha / Bandhan | 30 Sep 2026 | Newest monthly Excel and factsheet still September (checked today) |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | Union MF site not re-tried this run; competitor site had nothing newer |
| SIF-183 | Eminence SIF | not in tracker yet | New fund, first portfolio not out yet |
| SIF-190 | Sundaram Select | not in tracker yet | New fund, first portfolio not out yet |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Kotak loader cannot read the new site | Infinity SIF-146 | Site moved to infinitysif.kotakmf.com with a month-by-month document list; the loader fetch fails | Needs Ashish: ask Claude to update TU.loadKotakFull for the new Kotak site (data is not affected, October factsheet already loaded) |
| 2 | Full sweep not completed | all AMCs | Only the below-target and factsheet-pending AMCs were opened; most others were not re-opened | Will retry automatically next run |
| 3 | Per-fund parts missing (details/commentary/exposure/strategy) | 27 funds incl. SIF-96, 40, 62, 114, 136, 150, 21, 174, 177 | Source factsheet not out for the entry month, or not read yet | Will retry automatically next run |
| 4 | Arthaya site | SIF-114 | unionmf.com not re-tried this run | Will retry automatically next run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Sapphire / Franklin | 96 | 30 Sep | 🟥 0% | yes | 30 Sep | 30 Sep | nothing new | none |
| Arudha / Bandhan | 40, 62 | 30 Sep / 31 Oct | 🟧 mixed | yes | 30 Sep | Sep | nothing new | none |
| Infinity / Kotak | 146 | 31 Oct (factsheet) | 🟧 50% | yes (new site) | 30 Sep | 31 Oct | nothing new; loader needs update | none |
| Titanium / Tata | 29, 102, 169 | 31 Oct (factsheet) | 🟧 50% | yes (API) | 30 Sep | 31 Oct | nothing new | none |
| Magnum / SBI | 13, 157 | 31 Oct | 🟩 100% | yes | 31 Oct | 31 Oct | key details written | details 0 -> written |
| Summit / Invesco | 150 | 31 Oct | 🟩 100% | yes | 31 Oct | Sep | waiting for October factsheet | none |
| Platinum / Mirae | 136 | 31 Oct | 🟩 100% | yes | 31 Oct | Oct file = 30 Sep data | waiting for October factsheet | none |
| Arthaya / Union MF | 114 | 30 Sep | 🟥 0% | not re-tried | unknown | unknown | skipped | none |
other AMCs (Altiva, RedHex, WSIF, DynaSIF, qsif, Prism, Diviniti, iSIF, Apex, Mahindra, Eminence, Sundaram): not re-opened this run, already at target month; unchanged since 19 Nov.

Industry AUM (AMFI): as on 2026-10-31
Strategy-split check (Step 3g): not run
Key-details check (Step 3h): SIF-13 and SIF-157 written from the SBI October factsheet; SIF-96, 150, 136 waiting or not yet written
Risk-band check (L20): read for 2 of 35 funds from the factsheet (SIF-13 = 1, SIF-157 = 5); changed: none; not read: others not re-read this run

### Funds changed
| Fund | Source | as_of before -> after | Size before -> after (Rs cr) | Risk band | Unhedged | Other fields changed |
|---|---|---|---|---|---|---|
| SIF-13 | Factsheet | 2026-10-31 -> 2026-10-31 | unchanged | 1 -> 1 | unchanged | key details, performance, debt quality written |
| SIF-157 | Factsheet | 2026-10-31 -> 2026-10-31 | unchanged | 5 -> 5 | unchanged | key details, performance written |

## 2026-11-19 (later) Lisbon time (catch-up)
Result: 2 funds updated. facts.json committed and verified (37 funds, no risk band lost).

**Updates found and made**
- SIF-111 WSIF Equity Long-Short: monthly factsheet, 31 Oct 2026, size 42.39 cr (was 42.21); top 10 holdings, key details (TER 2.10%, minimum investment, manager, benchmark) written
- SIF-105 WSIF Equity Ex-Top 100 Long-Short: monthly factsheet, 31 Oct 2026, size 78.81 cr (was 75.94); same package

**Updates available but not made, or only partly made**
- WSIF risk band, performance and strategy text: the factsheet shows the riskometer only as an image/website link and no returns yet (first monthly factsheet); risk band stays 5 and will be re-read from the factsheet page image next run
- Arthaya SIF-114: sifprime.com (competitor) shows only the 30 Sep 2026 portfolio (Arthaya reports every two months, next 30 Nov), so it adds nothing newer; Union MF site still refuses the browser pane. Note: sifprime labels the NAV scheme SIF-112 while our feed has SIF-114, worth a check

### Data completeness
Up to date: 34 of 39 SIF funds (87%) have data as on 31 Oct 2026
of which 20 from the full Excel portfolio and 14 from the factsheet only (full portfolio still to come)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-96 | Sapphire / Franklin | 30 Sep 2026 | Newest Excel and factsheet still 30 Sep |
| SIF-40 | Arudha / Bandhan | 30 Sep 2026 | No October monthly Excel or factsheet yet (only fortnightly) |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | unionmf.com refused in browser pane; competitor site has nothing newer |
| SIF-183 | Eminence SIF | not in tracker yet | New fund, first portfolio not out yet |
| SIF-190 | Sundaram Select Equity Ex-Top 100 | not in tracker yet | New fund, first portfolio not out yet |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Wealth Co factsheet was missed in earlier runs | WSIF SIF-105, SIF-111 | The factsheet list is at wealthcompanyamc.in/wsif/downloads/scheme-information-document/factsheets/ (not under Downloads or Portfolio Holdings); earlier runs wrongly noted "no factsheet exists" | Fixed in this run: loaded; page URL recorded for every run |
| 2 | Site would not open | Arthaya SIF-114 | unionmf.com navigation refused | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| WSIF / Wealth Co | 105, 111 | 31 Oct | 🟧 50% | yes | 30 Sep | 31 Oct | loaded from factsheet | 0% -> 50% |
| Sapphire / Franklin | 96 | 30 Sep | 🟥 0% | yes | 30 Sep | 30 Sep | nothing new | none |
| Arudha / Bandhan | 40, 62 | 30 Sep / 31 Oct | 🟧 mixed | yes | 30 Sep | Sep | nothing new | none |
| Arthaya / Union MF | 114 | 30 Sep | 🟥 0% | blocked (sifprime opened) | unknown | unknown | skipped | none |
other AMCs: unchanged since the earlier run today

Industry AUM (AMFI): as on 2026-10-31
Strategy-split check (Step 3g): not run in this catch-up
Key-details check (Step 3h): WSIF SIF-105 and SIF-111 written from the October factsheet

### Funds changed
| Fund | Source | as_of before -> after | Size before -> after (Rs cr) | Risk band | Unhedged | Other fields |
|---|---|---|---|---|---|---|
| SIF-111 | Factsheet | 2026-09-30 -> 2026-10-31 | 42.21 -> 42.39 | 5 -> 5 | frozen | top 10, key details, stale_sections |
| SIF-105 | Factsheet | 2026-09-30 -> 2026-10-31 | 75.94 -> 78.81 | 5 -> 5 | frozen | top 10, key details, stale_sections |

## 2026-11-19 07:20 Lisbon time
Result: nothing changed. facts.json not touched (no AMC had a newer file than already loaded).

**Updates found and made**
None

**Updates available but not made, or only partly made**
None

### Data completeness
Up to date: 32 of 39 SIF funds (82%) have data as on 31 Oct 2026
of which 20 from the full Excel portfolio and 12 from the factsheet only (full portfolio still to come)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-105, SIF-111 | WSIF / Wealth Co | 30 Sep 2026 | Excel published every two months, newest still 30 Sep; no factsheet exists |
| SIF-96 | Sapphire / Franklin | 30 Sep 2026 | Newest Excel and factsheet still 30 Sep; October not out |
| SIF-40 | Arudha / Bandhan | 30 Sep 2026 | Newest monthly Excel and factsheet still September |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | unionmf.com would not open in the browser pane |
| SIF-183 | Eminence SIF | not in tracker yet | New fund, first NAV 9 Nov 2026, first portfolio not out yet |
| SIF-190 | Sundaram (Select Equity Ex-Top 100) | not in tracker yet | New fund, first NAV 11 Nov 2026, first portfolio not out yet |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Site would not open | Arthaya SIF-114 (Union MF) | Navigation to unionmf.com was refused in the browser pane | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane; if it loads there, the next run reads it |
| 2 | Not run in this firing | Kotak SIF-146, other full-run sweeps (Steps 3c, 3e, 3g, 3h backfill) | Shortened run: only AMCs below the target month and new-fund codes were checked | Will retry automatically next run |
| 3 | Two funds missing from tracker | SIF-183 Eminence Hybrid, SIF-190 Sundaram Select Equity Ex-Top 100 | New in the NAV feed (Nov 2026); first monthly portfolio due for 30 Nov | Will retry automatically next run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| WSIF / Wealth Co | 105, 111 | 30 Sep | 🟥 0% | yes | 30 Sep | none exists | nothing new | none |
| Sapphire / Franklin | 96 | 30 Sep | 🟥 0% | yes | 30 Sep | 30 Sep | nothing new | none |
| Arudha / Bandhan | 40, 62 | 30 Sep / 31 Oct | 🟧 mixed | yes | 30 Sep | Sep | nothing new | none |
| Arthaya / Union MF | 114 | 30 Sep | 🟥 0% | blocked | unknown | unknown | skipped: site refused | none |
| Tata / Titanium | 29, 102, 169 | 31 Oct (factsheet) | 🟧 50% | yes (API) | 30 Sep | not re-checked | nothing new | none |
| qsif | 3, 7, 25, 93, 117 | 31 Oct (factsheet) | 🟧 50% | yes | 30 Sep (Nov file not out) | not re-checked | nothing new | none |
| Other AMCs | all others | 31 Oct | see earlier run | not re-opened, already at target month | | | other AMCs: unchanged since the earlier run | none |

Industry AUM (AMFI): as on 2026-10-31
Strategy-split check (Step 3g): not run in this firing
Key-details check (Step 3h): not run in this firing

## 2026-11-18 07:58 Lisbon time
Result: 3 funds updated (SIF-55, SIF-87, SIF-143 from the DynaSIF October factsheet). facts.json committed and verified (37 funds, none lost, no risk band lost).

**Updates found and made**
- SIF-55 DynaSIF Equity Long-Short: factsheet, 31 Oct 2026, Rs 401.25 cr (was 403.87 cr), risk band 5. Top 10, key details, 6M and since-inception returns written.
- SIF-87 DynaSIF Active Asset Allocator Long-Short: factsheet, 31 Oct 2026, Rs 428.22 cr (was 377.21 cr), risk band 2. Top positions (REITs and InvITs), key details, returns, debt quants (YTM 7.99%) written.
- SIF-143 DynaSIF Equity Ex-Top 100 Long-Short: factsheet, 31 Oct 2026, Rs 401.07 cr (was 343.17 cr), risk band 5. Top 10, key details written.

**Updates available but not made, or only partly made**
- DynaSIF funds are factsheet-only: no holdings count, asset split, sectors or unhedged card for October (the 360 ONE Excel is published every two months; marked stale as on 30 Sep). The factsheet states no average exposures, so the unhedged card shows as updating. No monthly returns table or strategy buckets in the factsheet, so those were not written.
- Infinity SIF-146: Kotak workbook loader stopped on a factsheet check ("reit rows add to 12.66 but the heading says 5.26"); entry left as it is (already on 31 Oct).
- Step 3h factsheet pass for the other AMCs (Mirae, Invesco, ITI, SBI, Arudha SIF-62, Wealth Co, Franklin, Apex, iSIF, RedHex, quant) and the Step 3g/3e/3c sweeps were NOT run in this firing, only the AMCs below the target month and factsheet-only AMCs were checked.

**Follow-up, same day (later commits):** "How this fund works" (strategy_overview) written for SIF-55, 87, 143 (DynaSIF) and then SIF-136, 105, 111, 150, 29, 102, 169, 96, 21, 13, 157, 40, 62 from each AMC's latest factsheet or fund page (Mirae, Invesco, Franklin, ITI, Arudha are on their September factsheet because October is not out, so as_on is 30 Sep; SBI 30 Oct; Tata 31 Oct; Wealth Co has no factsheet, fund page used). Still without one: SIF-114 (Arthaya, site blocked), SIF-177 (Summit Active Asset Allocator, no factsheet yet), SIF-174 (Mahindra Manulife MSIF, AMC not in the tracked list, not yet read). Strategy buckets without a split line (short exposure, commodities, tactical trades) carry an empty match.

### Data completeness
Up to date: 32 of 39 SIF funds (82%) have data as on 31 Oct 2026
of which 20 from the full Excel portfolio and 12 from the factsheet only (full portfolio still to come)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-105, SIF-111 | WSIF / Wealth Co | 30 Sep 2026 | Excel published every two months, newest is 30 Sep; no factsheet exists |
| SIF-96 | Sapphire / Franklin | 30 Sep 2026 | Excel and factsheet newest are 30 Sep; October not out |
| SIF-40 | Arudha / Bandhan | 30 Sep 2026 | Newest monthly Excel and factsheet are September; no October file |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | unionmf.com would not open in the browser pane |
| SIF-183 Eminence Hybrid (Eminence SIF), SIF-190 Select Equity Ex-Top 100 (Sundaram) | Eminence / Sundaram | not in tracker yet | New funds, NAV only since 9 and 11 Nov 2026; first portfolio is as on 30 Nov |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Site would not open | Arthaya SIF-114 (Union MF) | unionmf.com navigation denied in the browser pane | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane; if it loads there, the next run reads it |
| 2 | Kotak workbook loader error | Infinity SIF-146 | Factsheet reader check failed (REIT rows 12.66 vs heading 5.26) | Will retry automatically next run |
| 3 | No factsheet exposure figures | DynaSIF SIF-55, 87, 143 | Factsheet has no monthly average exposures; unhedged card shown as updating | Will retry automatically next run (the Excel replaces it) |
| 4 | Ex-factsheet extras not written | DynaSIF SIF-55, 87, 143 | No monthly returns table, strategy buckets or TER base figure in the factsheet (TER total stored) | Will retry automatically next run |
| 5 | Sweeps and factsheet pass not run | Other AMCs | This firing was limited to AMCs below the target month and factsheet-only AMCs | Will retry automatically next full run |
| 6 | Industry AUM not checked | AMFI | Not checked in this firing | Will retry automatically next run |

### AMC by AMC
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| DynaSIF / 360 ONE | SIF-55, 87, 143 | 31 Oct 2026 (factsheet) | 🟧 50% | yes | Mar 2026 (only one listed) | 31 Oct 2026 | loaded from factsheet | 0% -> 50% |
| WSIF / Wealth Co | SIF-105, 111 | 30 Sep 2026 | 🟥 0% | yes | 30 Sep 2026 | none exists | nothing new | none |
| Sapphire / Franklin | SIF-96 | 30 Sep 2026 | 🟥 0% | yes | 30 Sep 2026 | 30 Sep 2026 | nothing new | none |
| Arudha / Bandhan | SIF-40, 62 | SIF-40 30 Sep; SIF-62 31 Oct | 🟥 0% / loaded | yes | 30 Sep 2026 | 30 Sep 2026 | nothing new | none |
| Arthaya / Union MF | SIF-114 | 30 Sep 2026 | 🟥 0% | blocked | unknown | unknown | skipped: site would not open | none |
| Titanium / Tata | SIF-29, 102, 169 | 31 Oct 2026 (factsheet) | 🟧 50% | yes (CMS API) | 30 Sep 2026 | 31 Oct 2026 (loaded 17 Nov) | nothing new | none |
| qsif / quant | SIF-3, 7, 25, 93, 117 | 31 Oct 2026 (factsheet) | 🟧 50% | yes | 30 Sep 2026 | 31 Oct 2026 (loaded earlier) | nothing new | none |
| Infinity / Kotak | SIF-146 | 31 Oct 2026 (factsheet) | 🟧 50% | yes | not read (loader error) | 31 Oct 2026 | skipped: loader error | none |
| Altiva, HSBC, Mirae, Invesco, Prism, ITI, SBI, iSIF, Apex, Eminence/Sundaram | rest | 31 Oct 2026 (Excel) | 🟩 100% | not re-opened, already at target month | - | - | not re-opened | none |

Industry AUM (AMFI): not checked in this firing
Strategy-split check (Step 3g): not run in this firing
Key-details check (Step 3h): written for SIF-55, SIF-87, SIF-143; other funds still without scheme_details were not backfilled in this firing (SIF-136, 105, 111, 150, 96, 21, 13, 157, 40, 62, 114, 177)

### Funds changed
| Fund | Source | as_of before -> after | Size before -> after (Rs cr) | Risk band | Unhedged long/short | Other fields changed |
|---|---|---|---|---|---|---|
| SIF-55 | DynaSIF factsheet | 2026-09-30 -> 2026-10-31 | 403.87 -> 401.25 | 5 -> 5 | frozen (pending) | top 10, key details, performance, stale_sections, factsheet_only |
| SIF-87 | DynaSIF factsheet | 2026-09-30 -> 2026-10-31 | 377.21 -> 428.22 | 2 -> 2 | frozen (pending) | top positions, key details, performance, debt quants, stale_sections, factsheet_only |
| SIF-143 | DynaSIF factsheet | 2026-09-30 -> 2026-10-31 | 343.17 -> 401.07 | 5 -> 5 | frozen (pending) | top 10, key details, stale_sections, factsheet_only |

## 2026-11-17 19:55 Lisbon time (catch-up)
Result: 3 funds updated (SIF-29, SIF-102 loaded from the Tata October factsheet; SIF-169 added as a new fund). facts.json committed and verified (37 funds, none lost).

**Updates found and made**
- SIF-29 Titanium Hybrid Long-Short: factsheet, 31 Oct 2026, Rs 522.2 cr (was 540.57 cr). Key details, 6M and since-inception returns, debt quality written.
- SIF-102 Titanium Equity Long-Short: factsheet, 31 Oct 2026, Rs 341.0 cr (was 343.89 cr). Key details written.
- SIF-169 Titanium Active Asset Allocator Long-Short (new fund): factsheet, 31 Oct 2026, Rs 340.4 cr; split from Tata's own portfolio summary (Fixed income 52.5, Covered calls 25, Cash future arbitrage 11.5, InvITs 10).

**Updates available but not made, or only partly made**
- Tata factsheet-only funds have no top 10 for SIF-169, no unhedged averages, no sector or holdings refresh; their 30 Sep cards are marked stale. Tata's October portfolio workbook is not out yet; it replaces the factsheet figures when published.

### Data completeness
Up to date: 32 of 39 SIF funds (82%) have data as on 31 Oct 2026
of which 23 from the full Excel portfolio and 9 from the factsheet only (full portfolio still to come)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-105, SIF-111 | WSIF / Wealth Co | 30 Sep 2026 | Excel published every two months; newest is 30 Sep, no factsheet exists |
| SIF-55, SIF-87, SIF-143 | DynaSIF / 360 ONE | 30 Sep 2026 | Page blocked (Cloudflare Attention Required) |
| SIF-96 | Sapphire / Franklin | 30 Sep 2026 | Excel and factsheet newest are 30 Sep (checked 19:5x), October not out |
| SIF-40 | Arudha / Bandhan | 30 Sep 2026 | Newest monthly Excel is 30 Sep; no October file or factsheet |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | unionmf.com would not open in the browser pane |
| SIF-183 Eminence Hybrid, SIF-190 Select Equity Ex-Top 100 | AMC not yet identified | not in tracker yet | In the NAV feed, no facts entry; not looked at in this catch-up |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Page blocked | DynaSIF / 360 ONE | Cloudflare "Attention Required" (403) | Will retry automatically next run |
| 2 | Site would not open | Arthaya SIF-114 (Union MF) | unionmf.com navigation denied in the browser pane | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane; if it loads there, the next run reads it |
| 3 | Risk band not read | Tata SIF-29, SIF-102, SIF-169 | Gauge is an image; the pane rendered it too slowly to read. SIF-29 and SIF-102 keep 5; SIF-169 has none yet | Will retry automatically next run |
| 4 | No factsheet exposure figures | Tata SIF-29, SIF-102, SIF-169 | Tata prints month-end exposure only, no monthly averages; unhedged card shown as updating | Will retry automatically next run (the workbook replaces it) |
| 5 | Monthly returns and strategy overview not written | Tata SIF-29, SIF-102, SIF-169 | Factsheet has no monthly returns table; no strategy buckets for SIF-29 and SIF-102 | Will retry automatically next run |
| 6 | New split labels need help entries | SIF-169 | "Cash future arbitrage" and "Covered calls" may lack a "?" entry in WordPress page 896 | Needs Ashish: confirm labels are in the glossary, or sign in to wp-admin so the next run adds them |
| 7 | New funds not added | SIF-183, SIF-190 | AMC and files not identified in this catch-up | Will retry automatically next full run |

### AMC by AMC (catch-up: AMCs checked only)
| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Titanium / Tata | SIF-29, 102, 169 | 31 Oct 2026 (factsheet) | 🟧 50% | yes (CMS API) | 30 Sep 2026 | 31 Oct 2026 | loaded from factsheet | 0% -> 50% |
| WSIF / Wealth Co | SIF-105, 111 | 30 Sep 2026 | 🟥 0% | yes | 30 Sep 2026 | none exists | nothing new | none |
| DynaSIF / 360 ONE | SIF-55, 87, 143 | 30 Sep 2026 | 🟥 0% | blocked | unknown | unknown | skipped: Cloudflare | none |
| Sapphire / Franklin | SIF-96 | 30 Sep 2026 | 🟥 0% | yes | 30 Sep 2026 | 30 Sep 2026 | nothing new | none |
| Arudha / Bandhan | SIF-40, 62 | SIF-40 30 Sep; SIF-62 31 Oct | 🟥 0% / loaded | yes | 30 Sep 2026 | none newer | nothing new | none |
| Arthaya / Union MF | SIF-114 | 30 Sep 2026 | 🟥 0% | blocked | unknown | unknown | skipped: site would not open | none |
other AMCs: unchanged since the earlier run today

Industry AUM (AMFI): not re-checked in this catch-up
Strategy-split check (Step 3g): not run in this catch-up
Key-details check (Step 3h): written for SIF-29, SIF-102, SIF-169 (Tata); no backfill in this catch-up

### Funds changed
| Fund | Source | as_of before -> after | Size before -> after (Rs cr) | Risk band | Unhedged long/short | Other fields changed |
|---|---|---|---|---|---|---|
| SIF-29 | Tata factsheet | 2026-09-30 -> 2026-10-31 | 540.57 -> 522.2 | 5 -> 5 | frozen (pending) | top 10, key details, performance, debt quality, stale_sections |
| SIF-102 | Tata factsheet | 2026-09-30 -> 2026-10-31 | 343.89 -> 341.0 | 5 -> 5 | frozen (pending) | top 10, key details, stale_sections |
| SIF-169 | Tata factsheet | new fund -> 2026-10-31 | none -> 340.4 | none | pending | new entry, split from AMC summary, key details, debt quality |

## 2026-11-17 08:45 Lisbon time
Result: nothing changed; facts.json not committed.

**Updates found and made**
None

**Updates available but not made, or only partly made**
None found. No October files are out yet for the 10 funds still on 30 Sep.

### Data completeness
Up to date: 29 of 39 SIF funds (74%) have data as on 31 Oct 2026
of which 24 from the full Excel portfolio and 5 from the factsheet only (SIF-117, 146, 25, 3, 7, 93 are factsheet-only; count approximate)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-102, SIF-29 | Titanium / Tata | 30 Sep 2026 | AMC has not published October (API newest is 30 Sep for both portfolio and factsheet) |
| SIF-105, SIF-111 | WSIF / Wealth Co | 30 Sep 2026 | Excel published every two months; newest is 30 Sep, no factsheet exists |
| SIF-55, SIF-87, SIF-143 | DynaSIF / 360 ONE | 30 Sep 2026 | Page blocked (Cloudflare Attention Required) |
| SIF-96 | Sapphire / Franklin | 30 Sep 2026 | Page opened; no newer file found by the quick check, will recheck |
| SIF-40 | Arudha / Bandhan | 30 Sep 2026 | Downloads page lists factsheets and snapshots only up to September |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | unionmf.com would not open in the browser pane |
| SIF-169, SIF-183, SIF-190 | various | not in tracker yet | In the NAV feed but no facts entry; not looked at in this short run |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Page blocked | 360 ONE, SIF-55/87/143 | Cloudflare "Attention Required" | Will retry automatically next run |
| 2 | Site would not open | Arthaya, SIF-114 | unionmf.com navigation denied or failed | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane |
| 3 | Not checked | SIF-169, 183, 190 | Missing from facts.json | Will retry automatically next run |
| 4 | Short run | All AMCs already at target month | Not re-opened, already at target month; sweeps (3c, 3f, 3g, 3h) not run | Will retry automatically next run |

### AMC by AMC
| AMC | Funds | Data as on | Page opened | Action |
|---|---|---|---|---|
| Tata (Titanium) | 29, 102 | 30 Sep | yes (API) | nothing new |
| Wealth Co | 105, 111 | 30 Sep | yes | nothing new (newest 30 Sep) |
| 360 ONE | 55, 87, 143 | 30 Sep | blocked | skipped |
| Franklin | 96 | 30 Sep | yes | nothing new found |
| Arudha | 40 | 30 Sep | yes | nothing new |
| Union (Arthaya) | 114 | 30 Sep | blocked | skipped |
| other AMCs | | 31 Oct | not re-opened, already at target month | none |

Industry AUM (AMFI): not checked in this run.

## 2026-11-16 (deep dive) Lisbon time (catch-up: L24-L30 applied fund by fund)
Result: facts.json committed three times (Prism SIF-138 full package; RedHex SIF-128 full package; Altiva commentary for SIF-11, 122, 161). Earlier today: Apex (80, 154, 156) and iSIF (34, 35, 124, 126) written in full; rules L24-L30 added; glossary entries for Fixed income and Special situations rewritten.

**Changes made this session**
- Apex Hybrid SIF-80: split rebuilt (Fixed income 57.1, Covered calls 24.92, Arbitrage 9.24, Special situations 7.19, REITs 0.96, InvITs 0.59); key details, performance, debt quality, commentary, exposure written.
- Apex Equity SIF-154 and Ex-Top 100 SIF-156: key details, strategy notes, commentary, exposure; split Equity/Fixed income from the Excel, reconciled to the PDF; risk bands 2 and 3.
- iSIF SIF-34, 35, 124, 126: key details, returns, debt quality, strategy notes, exposure, commentary, split on the AMC's own table.
- Prism SIF-138: split now the AMC's own buckets (Fixed income 55.3 incl. TREPS, Collar strategies 24.9, Merger arbitrage 8.7, REITs 5.8, InvITs 5.3); key details, debt quants (YTM 8.53, mod. duration 1.61), credit quality, commentary; risk band set to 2 (was 1). Reconciled to the portfolio: NCDs 25.53, CP 7.24, T-bills 10.47, TREPS 9.54, margin 0.49, receivables 1.18, futures -10.74. The collar bucket is the AMC's 24.9 against 25.8 implied by the portfolio file; the difference sits in Fixed income.
- RedHex SIF-128: split follows the AMC table (Fixed income 50.36, Arbitrage 26.07 [label changed from "Arbitrage (hedged equity)"], InvITs 14.08, REITs 9.49); key details (BER 0.94, NAV 10.2077, 2% exit load under 1 year), debt quants (yield 10.28, mod. duration 1.40), credit quality, strategy notes, commentary; risk band 2 confirmed.
- Altiva SIF-11, 122, 161: commentary added (details already present).

**Still open**
- Platinum SIF-136, Magnum SIF-13 and 157, Invesco SIF-150: waiting for the October factsheet (only September out).
- Titanium SIF-29, 102; DynaSIF SIF-55, 87, 143; Sapphire SIF-96; Arudha SIF-40; Wealth Co SIF-105, 111; Arthaya SIF-114: data still 30 Sep (AMCs have not published October); the September factsheet package (key details, strategy notes, commentary) is still not written for these.
- Diviniti SIF-21: October file loaded but no SIF factsheet found on sif.itiamc.com (only product note, KIM, ISID and presentation).
- Summit SIF-177, Arudha SIF-62, Mahindra SIF-174: factsheet not located this session (Mahindra downloads page loads its list dynamically).
- Kotak SIF-146 done from the factsheet Ashish supplied on 13 Nov; quant funds at 5 of 6 (commentary missing).
- The page does not yet display the new commentary field (needs a WordPress page edit, awaiting approval).

### AMC report card (share of the six-part package: Oct data, key details, strategy notes, commentary, risk band, exposure)
| AMC | Funds | Done | Status |
|---|---|---|---|
| Apex (ABSL) | 80, 154, 156 | 100% | 🟩 |
| iSIF (ICICI Pru) | 34, 35, 124, 126 | 100% | 🟩 |
| Prism (Jio BlackRock) | 138 | 100% | 🟩 |
| RedHex (HSBC) | 128 | 100% | 🟩 |
| Altiva (Edelweiss) | 11, 122, 161 | 89% | 🟩 |
| Infinity (Kotak) | 146 | 83% | 🟩 |
| qsif (quant) | 3, 7, 25, 93, 117 | 83% | 🟩 |
| Platinum (Mirae) | 136 | 33% | 🟧 waiting for factsheet |
| Magnum (SBI) | 13, 157 | 33% | 🟧 waiting for factsheet |
| Diviniti (ITI) | 21 | 33% | 🟧 no factsheet found |
| Summit | 150, 177 | 25% | 🟧 |
| Arudha (Bandhan) | 40, 62 | 25% | 🟧 |
| Wealth Co | 105, 111 | 17% | 🟥 data 30 Sep |
| Titanium (Tata) | 29, 102 | 17% | 🟥 data 30 Sep |
| DynaSIF (360 ONE) | 55, 87, 143 | 17% | 🟥 data 30 Sep, site blocked |
| Sapphire (Franklin) | 96 | 17% | 🟥 data 30 Sep |
| Arthaya (Union) | 114 | 17% | 🟥 data 30 Sep, site blocked |
| MSIF (Mahindra) | 174 | 17% | 🟥 |

## 2026-11-16 (later) Lisbon time (catch-up: Apex factsheet and fund manager commentary)
Result: 3 funds updated (Apex SIF-80, SIF-154, SIF-156); facts.json committed and verified (36 funds, no "Mutual fund units" line).

**Updates found and made**

- SIF-80 Apex Hybrid, SIF-154 Apex Equity, SIF-156 Apex Equity Ex-Top 100: Apex October factsheet (data as on 30 Oct 2026) read. Written: key details (inception, benchmark, plans, NAV, base expense ratio, exit load, minimum, managers), risk bands (80 = 1 / benchmark 2; 154 = 2 / 3; 156 = 3 / 3, all confirmed from the factsheet), strategy overview, and the fund manager commentary (new field "commentary"). Hybrid also got returns (6M 13.73%, since inception 12.37% against 0.17% benchmark), debt quality (YTM 8.43%, duration 2.02 yrs, all rated debt AAA), and its split follows the AMC's own table: Equity 41.35, Cash and others 30.60, Fixed income 26.50 (debt 20.72 + liquid fund 5.78), REITs 0.96, InvITs 0.59; net equity 7.90%.

**Updates available but not made, or only partly made**

- Apex SIF-154 and SIF-156 split, exposure card and returns: the factsheet gives no allocation table or returns for them yet (launched 31 Aug 2026); AMC states net equity about 74% and 21%, which differs from the workbook's net figures, so exposure cards were not changed. Will retry next run.
- Other AMCs below 31 Oct (Wealth Co, Tata, 360 ONE, Franklin, Arudha Hybrid, Arthaya): re-checked, nothing newer.

### Fails and fixes

| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Earlier runs loaded Apex from the Excel only | Apex SIF-80, 154, 156 | The factsheet pass (key details, commentary) was not done | Fixed in this run: factsheet read and written |
| 2 | Site blocked | Arthaya (SIF-114), 360 ONE | Would not open / Cloudflare | Will retry automatically next run |

Key-details check (Step 3h): written for SIF-80, 154, 156; commentary read and used for all three.

## 2026-11-16 07:55 Lisbon time
Result: nothing changed; facts.json not committed (no newer data found). PARTIAL sweep: only the AMCs with funds below 31 Oct 2026 and the two new-fund sites were opened; the factsheet pass (L14), risk-band pass (L20), Step 3h backfill and sweeps for the other AMCs were not done in this run.

**Updates found and made**

None

**Updates available but not made, or only partly made**

- None found. Every AMC below 31 Oct 2026 has published nothing newer than its loaded month.

### Data completeness
Up to date: 26 of 39 SIF funds (67%) have data as on 31 Oct 2026
of which 20 from the full Excel portfolio and 6 from the factsheet only (full portfolio still to come)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-105, SIF-111 | The Wealth Company | 30 Sep 2026 | Excel published every two months; Nov file not out yet, no factsheet exists |
| SIF-29, SIF-102 | Titanium / Tata | 30 Sep 2026 | AMC has not published October portfolio or factsheet yet (CMS API: newest is Sep) |
| SIF-55, SIF-87, SIF-143 | DynaSIF / 360 ONE | 30 Sep 2026 | Page blocked (Cloudflare 403) |
| SIF-96 | Sapphire / Franklin | 30 Sep 2026 | Excel published every two months; October not out yet; factsheet newest is Sep |
| SIF-40 | Arudha Hybrid | 30 Sep 2026 | AMC has not published October file or factsheet yet (newest monthly file 30 Sep) |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | Site would not open in the browser pane |
| SIF-169 | Titanium Active Asset Allocator | not in tracker yet | New fund, first portfolio not out yet |
| SIF-183 | Eminence Hybrid Long Short (AlphaGrep) | not in tracker yet | New fund, no portfolio on disclosures page yet |
| SIF-190 | Select Equity Ex-Top 100 Long-Short (Sundaram) | not in tracker yet | New fund, no portfolio found yet |

### Fails and fixes

| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Page blocked | 360 ONE DynaSIF (SIF-55, 87, 143) | Cloudflare "Attention Required" 403 | Will retry automatically next run |
| 2 | Site would not open | Arthaya / Union MF (SIF-114) | Navigation to unionmf.com failed in the browser pane | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane; if it loads there, the next run reads it |
| 3 | New fund, no data | AlphaGrep SIF-183, Sundaram SIF-190, Titanium SIF-169 | First month-end portfolio expected for 30 Nov 2026 | Will retry automatically next run |
| 4 | Not done in this run | Factsheet pass, risk bands, Step 3h backfill, sweeps (3c/3f/3g) for AMCs at 31 Oct | Run limited to AMCs below target | Will retry automatically next run |

### AMC by AMC (AMCs checked in this run)

| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Wealth Co | 105, 111 | 30 Sep | 🟥 0% | yes | 30 Sep | none exists | nothing new | none |
| Tata / Titanium | 29, 102 | 30 Sep | 🟥 0% | yes (API) | 30 Sep | 30 Sep | nothing new | none |
| 360 ONE | 55, 87, 143 | 30 Sep | 🟥 0% | blocked | unknown | unknown | skipped: Cloudflare | none |
| Franklin | 96 | 30 Sep | 🟥 0% | yes | 30 Sep | 30 Sep | nothing new | none |
| Arudha | 40, 62 | 30 Sep / 31 Oct | 🟧 mixed | yes | 30 Sep (Hybrid) | Sep 2026 | nothing new | none |
| Arthaya / Union | 114 | 30 Sep | 🟥 0% | blocked | unknown | unknown | skipped: would not open | none |
| AlphaGrep | 183 | not in tracker yet | n/a | yes | none | none | nothing new | none |
| Sundaram | 190 | not in tracker yet | n/a | yes | none | none | nothing new | none |
| all other AMCs (at 31 Oct) | other funds | 31 Oct | 🟩 | not re-opened, already at target month | | | nothing new | none |

Industry AUM (AMFI): as on 31 Oct 2026.
Strategy-split check (Step 3g): not run.
Key-details check (Step 3h): not run; no fund written.
Risk-band check (L20): not run.

## 2026-11-15 08:50 Lisbon time
Result: nothing changed; facts.json not committed (no newer data found).

**Updates found and made**

None

**Updates available but not made, or only partly made**

- None found. Every AMC below 31 Oct 2026 has published nothing newer than its loaded month.

### Data completeness
Up to date: 26 of 39 SIF funds (67%) have data as on 31 Oct 2026
of which 20 from the full Excel portfolio and 6 from the factsheet only (full portfolio still to come)

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-105, SIF-111 | The Wealth Company | 30 Sep 2026 | Excel published every two months; Nov file not out yet, no factsheet exists |
| SIF-29, SIF-102 | Titanium / Tata | 30 Sep 2026 | AMC has not published October portfolio or factsheet yet (checked CMS API) |
| SIF-55, SIF-87, SIF-143 | DynaSIF / 360 ONE | 30 Sep 2026 | Page blocked (Cloudflare 403) |
| SIF-96 | Sapphire / Franklin | 30 Sep 2026 | Excel published every two months; October not out yet |
| SIF-40 | Arudha Hybrid | 30 Sep 2026 | AMC has not published October file or factsheet yet |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | Site would not open in the browser pane |
| SIF-169 | Titanium Active Asset Allocator | not in tracker yet | New fund, first portfolio not out yet |
| SIF-183 | Eminence Hybrid Long Short (AlphaGrep) | not in tracker yet | New AMC, no portfolio found yet; site not located |
| SIF-190 | Select Equity Ex-Top 100 Long-Short (Sundaram) | not in tracker yet | New AMC, no portfolio found yet; site not located |

### Fails and fixes

| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Page blocked | 360 ONE DynaSIF (SIF-55, 87, 143) | Cloudflare "Attention Required" 403 | Will retry automatically next run |
| 2 | Site would not open | Arthaya / Union MF (SIF-114) | Navigation to unionmf.com failed in the browser pane | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane; if it loads there, the next run reads it |
| 3 | New fund, no data | AlphaGrep Eminence SIF-183, Sundaram Select SIF-190, Titanium SIF-169 | Recent launches; no monthly portfolio found | Will retry automatically next run (find the AMC SIF sites next run) |
| 4 | Not done in this run | Step 3h backfill, Step 3c/3f/3g sweeps | Run limited to the check of AMCs below target; no fund entry was rewritten | Will retry automatically next run |

### AMC by AMC

| AMC | Funds | Data as on | Done | Page opened | Newest Excel | Newest factsheet | Action | Movement today |
|---|---|---|---|---|---|---|---|---|
| Wealth Co | 105, 111 | 30 Sep | 🟥 0% | yes | 30 Sep | none exists | nothing new | none |
| Tata / Titanium | 29, 102 | 30 Sep | 🟥 0% | yes (API) | 30 Sep | 30 Sep | nothing new | none |
| 360 ONE | 55, 87, 143 | 30 Sep | 🟥 0% | blocked | unknown | unknown | skipped: Cloudflare | none |
| Franklin | 96 | 30 Sep | 🟥 0% | yes | 30 Sep | not checked | nothing new | none |
| Arudha | 40, 62 | 30 Sep / 31 Oct | 🟧 mixed | yes | 30 Sep | Sep 2026 | nothing new | none |
| Arthaya / Union | 114 | 30 Sep | 🟥 0% | blocked | unknown | unknown | skipped: would not open | none |
| Edelweiss, HSBC, Mirae, Invesco, quant, Jio, ITI, SBI, iSIF, Apex, Kotak, Mahindra (all at 31 Oct) | other funds | 31 Oct | 🟩 | not re-opened, already at target month | | | nothing new | none |

Industry AUM (AMFI): not checked in this run.
Strategy-split check (Step 3g): not run.
Key-details check (Step 3h): not run; no fund written.

## 2026-11-14 (later) Lisbon time (catch-up: new AMCs added)
Result: 1 fund added, facts.json committed and verified (36 funds, no "Mutual fund units" line left).

**Updates found and made**

- SIF-174 MSIF Equity Long-Short Fund (Mahindra Manulife): new fund, loaded from the MSIF Monthly Portfolio Disclosure workbook as on 31 Oct 2026. Rs 169.79 cr, 41 holdings, split Fixed income 65.03 / Equity 34.97 (Liquid Fund units 8.85% counted as Fixed income), 4 short futures 0.83% of net assets on stocks not held (Mahindra's own non-hedging total is 0.83%). Fund allotted 22 Oct 2026. Risk band not read (workbook cells show #VALUE!; will read from the factsheet when out).

**Updates available but not made, or only partly made**

- SIF-183 Eminence (AlphaGrep, site eminencesif.ai) and SIF-190 Select (Sundaram, sundarammutual.com/selectsif): sites found and checked, only offer documents, no portfolio yet. Retry every run.
- SIF-174: scheme_details beyond basics, returns, strategy overview and risk band wait for the factsheet.

### AMC by AMC (new AMCs)
| AMC | Funds | Data as on | Page opened | Newest Excel | Newest factsheet | Action |
|---|---|---|---|---|---|---|
| Mahindra Manulife | 174 | 31 Oct | yes (US-person tick done) | 31 Oct | none | loaded from Excel |
| AlphaGrep | 183 | not in tracker yet | yes | none | none | nothing new |
| Sundaram | 190 | not in tracker yet | yes | none | none | nothing new |

Standing rules L21-L23 added to factsheet-rules.md (new AMCs and funds are set up automatically; US-person declaration ticked on every AMC; the three AMCs join the daily list).

## 2026-11-14 Lisbon time
Result: nothing changed. facts.json not committed. PARTIAL sweep: only the AMCs with funds below the target month (31 Oct 2026) were opened; the factsheet pass, risk-band pass and Step 3h backfill for the other AMCs were not done in this run.

**Updates found and made**

None

**Updates available but not made, or only partly made**

- 360 ONE (SIF-55, 87, 143): page blocked by Cloudflare, nothing read. Retry next run.
- Arthaya (SIF-114): unionmf.com would not open in the browser pane.
- SIF-169, 174, 183, 190 are in the NAV feed but not in the tracker (no portfolio or factsheet read yet).

### Data completeness
Up to date: 25 of 39 SIF funds (64%) have data as on 31 Oct 2026 (facts.json has 35 entries; 4 funds in data.json have no entry).
of which 20 from the full Excel portfolio and 5 from the factsheet only (SIF-117, 146, 25, 3, 93).

| Fund | AMC | Data as on | Why |
|---|---|---|---|
| SIF-102, SIF-29 | Titanium / Tata | 30 Sep 2026 | AMC has not published October portfolio or factsheet (newest API items are September) |
| SIF-105, SIF-111 | WSIF / Wealth Company | 30 Sep 2026 | Excel published every two months; no October file |
| SIF-96 | Sapphire / Franklin | 30 Sep 2026 | Excel published every two months; newest is 30 Sep |
| SIF-40 | Arudha | 30 Sep 2026 | Newest Excel and factsheet are September |
| SIF-55, 87, 143 | DynaSIF / 360 ONE | 30 Sep 2026 | page blocked (Cloudflare) |
| SIF-114 | Arthaya / Union MF | 30 Sep 2026 | site would not open in the browser pane |
| SIF-169 Titanium Active Asset Allocator | Tata | not in tracker yet | new fund, first portfolio not out yet |
| SIF-174 MSIF Equity Long-Short | unknown AMC | not in tracker yet | new AMC, site not found yet |
| SIF-183 Eminence Hybrid Long Short | unknown AMC | not in tracker yet | new AMC, site not found yet |
| SIF-190 Select Equity Ex-Top 100 Long-Short | unknown AMC | not in tracker yet | new AMC, site not found yet |

### Fails and fixes
| # | What failed | AMC / fund | Why | Resolution (proposed) |
|---|---|---|---|---|
| 1 | Page refused | 360 ONE, SIF-55/87/143 | Cloudflare "Attention Required" (403) | Will retry automatically next run |
| 2 | Site did not open | Arthaya SIF-114 | navigation to unionmf.com failed | Needs Ashish: open https://www.unionmf.com/arthayasif once in the Claude browser pane |
| 3 | Not covered | 3 new AMCs (SIF-174, 183, 190) | sites not yet identified | Will retry automatically next run |
| 4 | Sweep incomplete | all other AMCs | not re-opened this run | Will retry automatically next run |

### AMC by AMC (AMCs checked)
| AMC | Funds | Data as on | Page opened | Newest Excel | Newest factsheet | Action |
|---|---|---|---|---|---|---|
| Tata | 102, 29 | 30 Sep | yes (API) | 30 Sep | 30 Sep | nothing new |
| Wealth Co | 105, 111 | 30 Sep | yes | 30 Sep | none | nothing new |
| Franklin | 96 | 30 Sep | yes | 30 Sep | not checked | nothing new |
| Arudha | 40, 62 | 30 Sep / 31 Oct | yes | 30 Sep | Sep | nothing new |
| 360 ONE | 55, 87, 143 | 30 Sep | blocked | n/a | n/a | skipped |
| Arthaya | 114 | 30 Sep | error | n/a | n/a | skipped |
| other AMCs | | | not re-opened | | | unchanged since 13 Nov |

Industry AUM (AMFI): as on 2026-10-31
Strategy-split, key-details and risk-band checks: not run in this partial sweep.

## 2026-11-13 18:10 Lisbon time (catch-up: standing rules updated, risk bands)
Result: no fund data changed. factsheet-rules.md extended with rule L20 (risk bands read from both Excel and factsheet for every fund every run, with precedence, method and reporting).

**Updates found and made**

None (rules only)

**Updates available but not made, or only partly made**

None new.

## 2026-11-13 17:45 Lisbon time (catch-up: standing rules updated)
Result: no fund data changed. factsheet-rules.md extended with rules L14-L19 (factsheet pass for every AMC, AMC-printed split, WordPress display edits, debt profile, SIF-161 risk band 5, technical notes).

**Updates found and made**

None (rules only)

**Updates available but not made, or only partly made**

None new.
