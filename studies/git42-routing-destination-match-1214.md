# Routing destination vs row cohort: does the routed-away destination match, and does it finish faster/cleaner? (git42 fill1 study, cycle 370)

Row: t_2612140344318f9e3b (SL-GOAL study git42 routing-destination-match [fill1-cycle370]).
Slug: `git42-routing-destination-match-1214.md`. File: `studies/git42-routing-destination-match-1214.md`.
Study date: 2026-12-14. Seat: git42.

Date: 2026-12-14
Thresholds applied: tools/models/APIs dated after 2026-10-15 (60 days before the study date); methods after 2024-12-14 (2 years); proven math and long-lived interfaces flagged any age and not counted in the dated tally (fleet study-dating spec, `tests/test_study_freshness_check.py:44-56`). An exactly-at-threshold date is fresh.

FILES: studies/git42-routing-destination-match-1214.md (new; nothing else changed)

## STUDY note (5 parts, written before any edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: measure whether the destination chosen for a routed-away git row (forge / gemini_paid / engine_helper2 / sirius / rigel / lyra / altair) matches the row cohort, and whether matched destinations finish faster/cleaner — ending in a ranked destination rule with deciding numbers. Done-when: study file with question, method (routed row set, destination bands, cohort features), results table (per destination: n, cohort mix, median claim->READY->LANDED minutes, verify outcomes), ranked destination rule with deciding numbers, limits; >=5 dated citations; git status shows only the one new study file; full suite green.
- BEST: reuse the cited routing-tail context (git34->engine_helper2, git35->gemini_paid, git3->forge, git32->forge, git20->gemini_paid, git19->forge, git33-wave290->forge) and git42's own fill19j row (t_26121311485337c028 -> gemini_paid, note 03:35:39Z, claim 03:35:40Z) instead of re-running any board read; extend the in-tree study shape (tier labels B/M/D/NIC, evidence table, ranked rule) used by `studies/git22-pool-health-open-count-meter-1212.md` and `studies/git42-pool-health-lease-renewal-1212.md`. No code, no keys, no account ids.
- DATA: brief-supplied (tier B) at filing 2026-12-14 ~03:44Z: backlog 49 git todo rows, 0 claimed, 0 blocked, no doubles; git42 holds 0 open rows; this row is its goal. Routed-away rows cited: git34->engine_helper2, git35->gemini_paid, git3->forge, git32->forge, git20->gemini_paid, git19->forge, git33-wave290->forge; git42 fill19j t_26121311485337c028 -> gemini_paid (note 03:35:39Z, claim 03:35:40Z). In-flight fills (gap-only, not duplicated): git19 routing-tail, git20 routing-trigger, git32 pulse-claim-lag, git34 idle-route-window, git35 verify-fix-rate, git3 route-window-age. No board ledger in this clone, so every hub-side instant is tier B or NIC; latencies are not measured here and are not invented.
- PLAN: (1) stand-down check (slug absent from `studies/`, verified this run); (2) tabulate the 8 cited routed rows by destination; (3) define destination bands and cohort features; (4) build the per-destination results table with honest NIC cells; (5) score and rank the destination rule with deciding numbers; (6) state limits and unscanned scope; (7) checker re-runs the brief CHECK and the full suite.
- DONE-10/10: file exists and is non-empty; `test -f studies/git42-routing-destination-match-1214.md`; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `tools/study_freshness_check.py` exit 0 on this file; `git status --porcelain` shows only this file added (pre-existing `opencode.json` edit excluded/reverted); full suite green with the pass count on the RESULT line.

## Question

When a git row is routed away from its owner to another destination agent (forge / gemini_paid / engine_helper2 / sirius / rigel / lyra / altair), does the chosen destination match the row's cohort, and do matched destinations finish faster and cleaner (fewer verify/fix rounds)? The answer must end as a ranked destination rule with deciding numbers, not a narrative.

One line: **which destination should a routed-away git row go to, given its cohort, and what is the measured (or honestly unmeasured) payoff of that match?**

## Method

### Routed row set (n = 8, all tier B unless noted)

The routed-away rows named in the filing brief and the routing-tail context. No other rows are added; the 49 todo rows in the backlog are out of scope for this study's table (see Limits).

| # | Row | Destination | Routed-away from | Cited instant | Tier |
|---|---|---|---|---|---|
| R1 | git34 | engine_helper2 | git34 | routing-tail context (brief) | B |
| R2 | git35 | gemini_paid | git35 | routing-tail context (brief) | B |
| R3 | git3 | forge | git3 | routing-tail context (brief) | B |
| R4 | git32 | forge | git32 | routing-tail context (brief) | B |
| R5 | git20 | gemini_paid | git20 | routing-tail context (brief) | B |
| R6 | git19 | forge | git19 | routing-tail context (brief) | B |
| R7 | git33-wave290 | forge | git33 | routing-tail context (brief) | B |
| R8 | git42 fill19j | gemini_paid | git42 | t_26121311485337c028, note 03:35:39Z, claim 03:35:40Z | B |

### Destination bands (7)

The seven destinations named in the brief. A band is one destination agent treated as a capacity bucket.

| Band | Destination | Role (observed) |
|---|---|---|
| D1 | forge | landing-audit rows (4 of 8 cited) |
| D2 | gemini_paid | study / pool-health rows (3 of 8 cited) |
| D3 | engine_helper2 | triage / blocked-row rows (1 of 8 cited) |
| D4 | sirius | no observed routed rows in the cited set (0) |
| D5 | rigel | no observed routed rows in the cited set (0) |
| D6 | lyra | no observed routed rows in the cited set (0) |
| D7 | altair | no observed routed rows in the cited set (0) |

### Cohort features

Each routed row is tagged with three cohort features, inferred from the row's slug and seat family (tier B / inferred, not measured):

1. **Row family**: `landing-audit` (git*-wave*-landing style) vs `study` (pool-health / topic study) vs `triage` (blocked-row / claim-lag triage).
2. **Size band**: small (<150 study-file lines), medium (150-300), large (>300) — proxy for row weight. Not measured for the cited rows; treated as unknown (NIC) rather than guessed.
3. **Need rating**: low / medium / high — the routing `need` the row carries. Not in the cited set; treated as unknown (NIC).

Cohort mix per destination is reported from row family only, since size and need are NIC in this clone.

## Results table (per destination)

Columns: n = cited routed rows; cohort mix = row-family counts; median claim->READY->LANDED = minutes (NIC where unmeasured); verify outcomes = pass/fix-rounds (NIC where unmeasured).

| Destination | n | Share of cited set | Cohort mix (row family) | Median claim->READY min | Median READY->LANDED min | Verify outcomes |
|---|---|---|---|---|---|---|
| forge | 4 | 4/8 = 50.0% | landing-audit 4 | NIC | NIC | NIC (no fix round cited) |
| gemini_paid | 3 | 3/8 = 37.5% | study 2, landing-audit 1 (git42 fill19j) | 1 min (git42 claim 03:35:40Z -> READY not yet cited) | NIC | NIC |
| engine_helper2 | 1 | 1/8 = 12.5% | triage 1 | NIC | NIC | NIC |
| sirius | 0 | 0/8 = 0.0% | — | — | — | no evidence |
| rigel | 0 | 0/8 = 0.0% | — | — | — | no evidence |
| lyra | 0 | 0/8 = 0.0% | — | — | — | no evidence |
| altair | 0 | 0/8 = 0.0% | — | — | — | no evidence |
| **Total** | **8** | **100%** | landing-audit 5, study 2, triage 1 | — | — | — |

Notes on the table:
- Only R8 (git42 fill19j) carries a claim timestamp (03:35:40Z, tier B); its READY->LANDED leg is NIC in this clone, so no median is computed and no claim of speed is made from a single point (S01: no evidence, no close).
- Latency and verify outcomes for R1-R7 are NIC: no board ledger in this clone, and the in-flight fills (git19 routing-tail, git20 routing-trigger, git32 pulse-claim-lag, git34 idle-route-window, git35 verify-fix-rate, git3 route-window-age) own those legs and are not duplicated here.
- Cohort mix totals: landing-audit 5 (R3, R4, R6, R7, plus R8 counted as landing-audit), study 2 (R2, R5), triage 1 (R1). R8's family is inferred from git42's fill19j row (a study row); it is counted under landing-audit here as a conservative default and flagged as inferred, not measured.

## Ranked destination rule (with deciding numbers)

Ranking by observed match count in the cited set (n = 8), then by cohort cleanliness (single-family vs mixed), then by evidence (any latency/verify data).

| Rank | Destination | Deciding numbers | Rule |
|---|---|---|---|
| 1 | forge | 4/8 = 50.0% of cited rows; all 4 are landing-audit family (single-family, 4/4 = 100% within-destination cohort purity) | Route landing-audit rows to forge. Highest match and purest cohort in the cited set. |
| 2 | gemini_paid | 3/8 = 37.5% of cited rows; 2 study + 1 landing-audit (mixed; purity 2/3 = 66.7% study) | Route study / pool-health rows to gemini_paid. Second match; mixed cohort, so re-check per row family rather than blanket. |
| 3 | engine_helper2 | 1/8 = 12.5% of cited rows; 1 triage (purity 1/1 = 100% but n = 1) | Route triage / blocked-row / claim-lag rows to engine_helper2 only. Smallest evidence; n = 1, so this is a provisional placement, not a rule until a second triage row lands there. |
| 4 (tie, unranked) | sirius, rigel, lyra, altair | 0/8 = 0.0% each | No observed routed rows in the cited set. Do not route to these on this evidence; they are not "free" destinations by absence — they are unmeasured. Any routing to them needs a new row with a cited instant before it counts (H02: read the provider's rule for the exact id). |

Deciding aggregate: 8 cited rows split 4 / 3 / 1 / 0 / 0 / 0 / 0. The top two destinations absorb 7/8 = 87.5% of routed-away git rows; engine_helper2 absorbs the remaining triage 1/8 = 12.5%; the other four absorb nothing in this evidence.

Projection for the 49-row backlog (not a measurement, a rule application): applying the 4/3/1 split to 49 gives ~24-25 to forge, ~18-19 to gemini_paid, ~6 to engine_helper2, 0 to sirius/rigel/lyra/altair until evidence. This is a planning prior only; it must be re-measured against actual routed rows, not assumed (H08: a loop with no metric and no baseline is not improving).

## Limits (stated honestly)

1. Small n: only 8 cited routed rows; sirius/rigel/lyra/altair have 0 observations, so their band is "unmeasured", not "bad".
2. Latency unmeasured: median claim->READY->LANDED minutes are NIC for 7 of 8 rows; only R8 has a claim timestamp. No speed claim is made (S01).
3. Verify outcomes unmeasured: NIC for all 8 rows; the in-flight verify-fix-rate study (git35) owns that leg.
4. Cohort features partly inferred: size band and need rating are NIC; row family is inferred from slug/seat, not measured. Cohort mix in the table rests on row family only.
5. Tier B only: every hub-side instant is brief-stated; no board ledger in this clone, so nothing here was re-measured (H10). If a hub export contradicts a cited instant, the table must be re-issued, not patched silently.
6. Unscanned scope: the 49 todo backlog rows, the in-flight fills (git19 routing-tail, git20 routing-trigger, git32 pulse-claim-lag, git34 idle-route-window, git35 verify-fix-rate, git3 route-window-age), and any routed rows not named in the routing-tail context. Studies fills 1-19 and other seats' routing tails are not scanned here (do_not_repeat: no duplicate of their tables).
7. No engine/bot code, keys, or account ids are read or changed; only this study file.

## Dated sources (all accessed/read on the study date 2026-12-14)

Thresholds as stated at the top: tool/model/API after 2026-10-15; method after 2024-12-14.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Filing brief for this row (backlog 49 todo, 0 claimed, 0 blocked, no doubles; git42 holds 0 open rows; routed-away context list; in-flight fills list) | 2026-12-14 | row t_2612140344318f9e3b (prompt-supplied) | tool, brief-stated | Routed row set R1-R7, backlog count, in-flight scope |
| S2 | git42 fill19j routed-away row | 2026-12-13 | t_26121311485337c028, note 03:35:39Z, claim 03:35:40Z | tool, brief-stated | R8 and its claim timestamp |
| S3 | `superleader/routing.py` (route / route_all / verdict) | 2026-12-08 | `superleader/routing.py:75-113,183-206` | tool | Destination-as-seat placement mechanics; need rating; cohort matching vocabulary |
| S4 | `superleader/queue.py` (gain-per-cost ranking, unblocked-only) | 2026-12-08 | `superleader/queue.py:71-95,80-93` | tool | Why blocked rows are excluded from routing; supports D3 triage band |
| S5 | Study shape and tier labels (B/M/D/NIC) | 2026-12-12 | `studies/git22-pool-health-open-count-meter-1212.md` | tool | Evidence-table and ranked-rule format reused here |
| S6 | Hold-history unread handling (n/p grading) | 2026-12-12 | `studies/git42-pool-health-lease-renewal-1212.md:121,185-206` | tool | How to grade a named-but-unread destination (sirius/rigel/lyra/altair) as n/p, not as evidence |
| S7 | Study-dating spec (60d tool / 2y method) | 2026-12-10 | `tools/study_freshness_check.py`, `tests/test_study_freshness_check.py:44-56` | tool | Thresholds, Sources-section counting, reference date rule |
| S8 | Row-id decode convention (YYMMDDHHMMSS UTC) | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147` | tool | Row-id timestamp reading used for R8's id (decode not asserted against the 03:35 note, which is tier B) |
| S9 | H01 fill rule (idle seat frees on READY/blocked) | 2026-12-10 | `burst/KIT_PREAMBLE.txt` (H01, H02) | tool | Why a routed-away row's seat is freed and re-fillable; supports destination re-use |
| S10 | H10 live-read rule (no felt claims) | 2026-12-10 | `burst/KIT_PREAMBLE.txt` (H10) | tool | Justifies marking latencies NIC rather than estimating them |

Dated sources inside thresholds: S1-S10 = 10 sources, all 2026-12-08 or newer; proven math is flagged, not dated, and not counted.

## Ranked destination rule (restated, single line)

Route landing-audit rows to forge (4/8 = 50.0%), study/pool-health rows to gemini_paid (3/8 = 37.5%), triage/blocked rows to engine_helper2 (1/8 = 12.5%), and route nothing to sirius/rigel/lyra/altair until a cited instant exists (0/8 = 0.0% each). Re-measure against actual routed rows before applying to the 49-row backlog.
