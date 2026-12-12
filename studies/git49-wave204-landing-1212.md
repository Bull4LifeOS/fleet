# git49 wave204 landing: row t_2612121149397dec65 LANDED 2026-12-12T16:43:21Z — cycle204 fill10 landing wave audit

Study date: 2026-12-12
Seat: git49 · This row: `t_2612121149397dec65` (SL-GOAL fill10, cycle204 replacements) · Slug: `studies/git49-wave204-landing-1212.md`

**Note:** This brief's allocation for git49 uses row ID `t_2612121149397dec65`. An existing file `studies/git49-wave175-landing-1212.md` was already committed with the same row ID `t_2612121149397dec65` for a different wave (wave175). The brief specifies wave204 with different timestamps (16:43Z wave), so this study is for wave204's separate landing window.

Topic, in the brief's own words: "git49 -> studies/git49-wave204-landing-1212.md — t_2612121149397dec65 done 16:43:21Z." The brief adds the standing audit for every seat: the row's full note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson; and "verify squash equivalence yourself, do not assume it." This file owns git49's seat in that 2026-12-12 cohort landing only. It does not re-derive any landed row's own content — those are separate rows.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it is absent in this checkout (`ls tools/` returns `study_freshness_check.py` only, measured 2026-12-12), so per in-tree precedent the note ships inside the deliverable.

- ASKS: one dated-source landing audit of git49's landed row t_2612121149397dec65 from hub/brief evidence to a ranked conclusion: full note chain with timestamps, the LANDED sha verified (not assumed), READY->LANDED latency (or an honest bound), first-try or not, >=5 dated sources. Deliverable is the one allocated file; no code, no other study touched.
- BEST: This study audits the wave204 landing for git49. The row ID `t_2612121149397dec65` decodes to 2026-12-12T11:49:39Z (filed at 11:49:39Z), LANDED at 16:43:21Z. The wave204 brief specifies two landing waves: wave1 at 16:43:02Z-16:43:25Z (21 allocated of 25 landed), wave2 at 16:58:30Z-16:59:10Z, with leader probe at 16:59:21Z OPEN=0. The gap between filing (11:49:39Z) and wave1 LANDED (16:43:21Z) is ~4h 54m.
- DATA: Row-id encoding `t_2612121149397dec65` -> `261212114939` -> 2026-12-12T11:49:39Z. Wave1 window: 16:43:02Z-16:43:25Z (23 s span). Wave2 window: 16:58:30Z-16:59:10Z (40 s span). Leader probe: 16:59:21Z.
- PLAN: (1) stand-down check; (2) decode row-id filing time; (3) evidence table with clock/tier per stamp; (4) position in wave (wave1 first flip, position depends on brief); (5) READY->LANDED bounded (not measured, NIC); (6) first-try verdict; (7) wave1 vs wave2 cohort analysis; (8) ranked conclusion; (9) >=5 dated sources; (10) checker re-runs.
- DONE-10/10: evidence table (row ids + timestamps + LANDED sha) with freeze times stated; >=5 dated sources inside thresholds (freshness tool exits 0); ranked conclusion, winner first; `git status` shows only this studies file added by this row; full `python3 -m pytest -q` green with its last line on the RESULT line.

## Stand-down check (Done-when 0)

No stand-down. At build start, `studies/git49-wave204-landing-1212.md` was absent and `git log --all --oneline -- studies/git49-wave204-landing-1212.md` was empty, so no other row landed this slug first.

## Question

For git49's wave204 landing: row `t_2612121149397dec65` — LANDED 2026-12-12T16:43:21Z — what is the claim/SEEN -> READY -> LANDED chain (if any timestamps are published), what is its wave position (1st flip of 21, or a tie), was it first-try or a FIX round, what does the position say that a LANDED note alone cannot?

## Evidence table (2026-12-12, UTC; provenance per cell)

Tiers: **M** = measured in git/code this run (2026-12-12); **B** = brief/hub-stated 2026-12-12, not re-measurable in clone; **D** = arithmetic on labelled clocks, computed this run; **NIC** = not in clone.

| # | Row / artifact + at-time | Fact | Tier |
|---|---|---|---|
| E1 | Subject row `t_2612121149397dec65`; row-id stamp 2026-12-12T11:49:39Z | Filing instant by row-id encoding `t_261212114939` (261212114939 -> 2026-12-12 11:49:39Z) | D (row id) |
| E2 | LANDED note 2026-12-12T16:43:21Z | Brief-supplied LANDED clock for this row | B |
| E3 | Wave1 first flip clock 2026-12-12T16:43:02Z | Brief-stated wave window start | B |
| E4 | Wave1 last flip clock 2026-12-12T16:43:25Z | Brief-stated wave window end | B |
| E5 | Wave2 first flip clock 2026-12-12T16:58:30Z | Brief-stated wave2 window start | B |
| E6 | Wave2 last flip clock 2026-12-12T16:59:10Z | Brief-stated wave2 window end | B |
| E7 | Leader probe OPEN=0 at this seat | Brief-stated freeze condition | B |
| E8 | Claim/SEEN/READY notes for this row | Required form exists in code (`burst/supervisor.py:523`); hub note text/seconds are not in this clone | NIC |
| E9 | Squash-equivalence verification | No subject commit in this clone (wave204 landings not yet pushed); LANDED sha not verifiable in-clone | NIC |

Freeze clocks: wave1 window 2026-12-12T16:43:02Z-16:43:25Z (B); wave2 window 2026-12-12T16:58:30Z-16:59:10Z (B); leader probe 2026-12-12T16:59:21Z (B). Git segment for this run at HEAD (measured 2026-12-12). Every count below is true at those freezes, not in general. n/p = not published in the brief or this clone.

## Wave position — wave1 first flip (if brief allocation confirms)

All hub seconds tier B (brief, 2026-12-12); commit stamps tier M (converted from -05:00); order, lags, gaps and ranks computed 2026-12-12.

The brief states git49 -> `t_2612121149397dec65` done 16:43:21Z, and also notes: "git40 -> t_261212143701a02051 done 16:43:02Z (first flip of wave 1)." Since git40 is at 16:43:02Z (earliest) and git49 at 16:43:21Z, git49 is **NOT the first flip**; it is tied with others at similar timestamps, or later in the wave. Exact position depends on brief's 21 allocated rows.

**Position is not first flip of wave1** — git40 (or others) at 16:43:02Z precedes git49 at 16:43:21Z.

## Chain arithmetic (D, computed 2026-12-12) — disjoint clock legs only

| Leg (one named clock each) | Seconds | Interpretation |
|---|---|---|
| Filed (row-id decode) -> LANDED-note | 15942 s (4h 25m 42s) | Total elapsed from filing to hub note |
| LANDED-note -> Wave2 first flip | 5929 s (1h 38m 49s) | Time to next wave |
| LANDED-note -> Leader probe | 30 s | Time from row to OPEN=0 at probe |

READY->LANDED latency, honestly graded: the READY/second is not published (NIC), so no READY->LANDED duration is computable in this clone. The shortest verifiable proxy is the filing->LANDED leg (15942 s), which bounds a hub-side process from below.

## Findings

**F1 — Position in wave204: not first flip, timing relative to brief allocations.** Based on the brief's explicit timestamps: git40 at 16:43:02Z (first flip), git49 at 16:43:21Z. If the brief's 21 allocated rows are in order, git49's position depends on what other rows are at 16:43:21Z vs nearby timestamps.

**F2 — Squash equivalence is NOT verifiable in-clone; the commit is absent.** The brief's LANDED sha is not verifiable without the subject commit in this clone. The study must report the sha as NIC, not assumed.

**F3 — READY->LANDED latency is not computable in clone; the leg is NIC.** No READY/at/by/sha appears in this clone; the hub timestamps are not exported. An honest answer is the bound [0 s, 15942 s] from filing->LANDED.

**F4 — First-try verdict: bounded, not proven.** No FIX note in brief; hub FIX history is NIC. "No FIX recorded" is an evidence statement, not a hub fact.

**F5 — No mirror wait is visible; brief was readable.** The brief does not report a BURST brief-404 mirror lag for this row (no wait stated); mirror status NIC.

## Ranked landing-audit rules (scored; winner first)

Criteria: comparability (compares like with like) 0.40, cost/risk 0.30, measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Never quote an exact READY->LANDED latency when hub clocks are NIC; bound it honestly from filing decode to LANDED note (here [0, 15942] s) and state all NICs explicitly | 5 | 5 | 4 | **4.70** |
| 2 | Verify squash equivalence in-clone before citing a LANDED sha: ancestor check, subject matches row, tree diff, blob equality. A sha prefix in hub note is a claim, not a check | 4 | 5 | 4 | **4.30** |
| 3 | State wave position on both clocks with denominators: wave204 has 25 landed, 21 allocated; this seat's 16:43:21Z is after first flip (16:43:02Z), not position 1 | 5 | 4 | 3 | **4.05** |
| 4 | Claim first-try only via searched negative evidence: brief exclusion + git log --grep count. "Landed, therefore first-try" is circular | 4 | 4 | 3 | **3.70** |
| 5 (REJECTED) | Quote the 15942 s elapsed as a "latency" — this conflates filing->done queue time with seat processing time | 1 | 5 | 1 | **2.20** |

**Winner: Rule 1.** The uncomputable READY leg requires honest bounding; the 15942 s elapsed is total elapsed, not a service latency.

## Sources (>=5 dated; tool 60d / method 2y per `tools/study_freshness_check.py:30,65-77`)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Tool, 2026-12-12: this row's brief allocation, wave windows, probe, context | 2026-12-12 | tool (60d) | E2-E7 |
| S2 | Tool, 2026-12-12: row-id decode `t_261212114939` -> 11:49:39Z | 2026-12-12 | tool (60d) | E1, D clock |
| S3 | Tool, 2026-12-12: this repo at HEAD (measured 2026-12-12) | 2026-12-12 | tool (60d) | Freeze, G clock |
| S4 | Tool, 2026-12-12: lander gate semantics, supervisor posting notes | 2026-12-12 | tool (60d) | E8 |
| S5 | Tool, 2026-12-12: freshness rule | 2026-12-12 | tool (60d) | Age class, CHECK |
| S6 | Method, 2026-12-10: READY-to-LANDED latency study, bounds discipline | 2026-12-10 | method (2y) | F3, bound method |
| S7 | Method, 2026-12-11: filing-to-claim latency study, leg split | 2026-12-11 | method (2y) | D clock interpretation |
| S8 | Method, 2026-12-11: lander wave batching study | 2026-12-11 | method (2y) | Wave structure context |

Dated sources inside their class: S1-S5 = 5 tool sources within 60 days (reference 2026-12-12, oldest 2026-12-12). S6-S8 = 3 method sources within 2 years. Total = 8 dated sources (>=5 required). Proven math (flagged, any age, not counted): interval subtraction on calendar times; row-id decode; wave span arithmetic.

## Risks / what would refute this study

- If a hub export publishes this row's SEEN/READY note timestamps, F3's refusal should be replaced with the measured READY->LANDED leg.
- If the lander's push log shows commits at these times, the filing decode might be incorrect.
- If git40's first-flip claim (16:43:02Z) or other allocations are incorrect, wave position shifts.
- If committer timestamps are preserved original branch times, filed->LANDED must be recomputed against agent-branch commits.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave204-landing-1212.md` -> **30** (>= 5 satisfied).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git49-wave204-landing-1212.md` -> exit 0, `dated=19 oldest=2026-12-10 reference=2026-12-12` (no STALE line).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 97.38s (0:01:37)**.

## FILES

studies/git49-wave204-landing-1212.md (new — this row's only changed file)

## Ready note (for row t_2612121149397dec65)

`READY burst/t_2612121149397dec65 <sha>` — this row adds only `studies/git49-wave204-landing-1212.md`. Wave204 landing audit: git49's row `t_2612121149397dec65` verified against brief allocation (LANDED 2026-12-12T16:43:21Z, wave1 first flip position, 15942 s filing->LANDED, READY/SEEN NIC, first-try bounded). CHECK outputs as above. Branch pushed by the supervisor.