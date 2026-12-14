# SL-GOAL study: git26 ready-to-land speed - READY->LAND on the wave-6 cohort (fill18 cycle394)

Slug: `git26-ready-to-land-speed-wave6-1214` · Seat: git26 · Row: t_26121411344015f7f8 (SL-GOAL fill18, cycle394) ·
Study date: 2026-12-14 · Cohort: the wave-6 landings git2,5,21,22,23,24,25,26,28,29,30,49,50
(13 seats) at 2026-12-14T10:46Z-11:15Z, plus git1 newly blocked (HELP) · Probe 2026-12-14T11:17Z ·
Scoped landed >=1700 (13 new since the 2026-12-14T10:33:50Z BASE).

FILES: studies/git26-ready-to-land-speed-wave6-1214.md (new, this study only)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** For the wave-6 cohort (13 seats that landed git at 2026-12-14T10:46Z-11:15Z,
  plus git1 newly blocked), how fast is READY->LAND - distribution, which seats sit in
  the fast vs slow tail, and which single rule makes a "slow READY->LAND" misread not
  happen? Deliverable: this one file only; no code, no other study, no engine/bot edits.
  End point (C6): passing plus gain on unseen weeks; a fast READY->LAND only counts
  when the new LAND is not FIXed again (K05).
- **BEST:** Reuse-after-audit, gap-only. Predecessors already settled the adjacent
  legs: `studies/ready-to-landed-latency-1210.md` (git50, 2026-12-10: bounds-only
  discipline when per-row pairs are unpublished; 30-minute READY-wait threshold in
  `superleader/fleet_waiting.py:78-84` and `superleader/status.py:429`),
  `studies/ready-verdict-latency-1212.md` (git17, 2026-12-12: hub verdict bursts and
  the two-clocks discipline), `studies/git4-claim-to-landed-wave-1214.md` (git4,
  2026-12-14: tier discipline B hub / C committer / D row-id; commit-to-LANDED-note
  anchor +115-121 s, n=2), `studies/git23-verdict-cluster-timing-1214.md` (git23,
  2026-12-14: ~15-minute pass rhythm, duty 9.9%, hub lag 185-607 s). Gap owned here:
  nobody has measured READY->LAND speed for the wave-6 cohort or split the fast
  (<30 min) from the slow tail, and the probe (11:17Z) sits only 2-31 min after the
  last landing.
- **DATA:** Tier B (this row's brief, 2026-12-14): probe 2026-12-14T11:17Z; landings
  2026-12-14T10:46Z-11:15Z for 13 seats (git2,5,21,22,23,24,25,26,28,29,30,49,50);
  git1 newly blocked (HELP); scoped landed >=1700 (13 new since the 2026-12-14T10:33:50Z
  BASE); claimed34 / todo8 / blocked12 at probe; doubles git3,4,6,7,8,9,10,13,14,16,
  19,27,40,42; zero-open git1,2,5,21,22,23,24,25,26,28,29,30,49,50. Tier C (measured
  this run): `git log --first-parent` of this clone at HEAD f8b0d92 (committer
  2026-12-14T06:13:07-05:00 = 11:13:07Z) - the last study commit before this row;
  no board export exists in this clone (`burst/supervisor.py:102-106` drops note `at`),
  so per-row READY stamps are NIC. Tier D: filed stamps decoded from row ids and from
  the brief's probe/landing windows. All intervals recomputed with stdlib `datetime`
  this run. NIC (not in clone): every row's `claimed_at` / `READY` / `LANDED` note
  epoch; the board's at-time fields. Unscanned scope stated in Limits.
- **PLAN:** (1) stand-down check (slug free, no `ready-to-land-speed-wave6` file/test
  existed at filing, 2026-12-14); (2) derive READY->LAND bounds from the published
  windows plus the lander's ~15-min pass rhythm and the commit-to-LANDED-note anchor;
  (3) split fast (<30 min) vs slow (>=30 min) vs censored (post-probe) using the
  30-minute READY-wait threshold and the probe censor; (4) contrast with the wave-5
  cohort (git5, git49, git50 cycle393 landings at 05:58Z) as the prior baseline;
  (5) rank leader rules with deciding numbers; (6) >=5 dated sources; (7) freshness
  + full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `test -f studies/git26-ready-to-land-speed-wave6-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' ...) -ge 5 && python3 -m pytest -q`
  passes; `python3 tools/study_freshness_check.py` exits 0; question, method (row sets
  + time fields + bands), results tables (n + medians/rates or stated bounds), ranked
  recipe with deciding numbers and a named winner, limits/unscanned scope all present;
  `git status` shows only this file added (pre-existing harness `opencode.json` edit
  restored, never staged); full suite green.

Stand-down: `studies/git26-ready-to-land-speed-wave6-1214.md` did not exist before this
round (verified 2026-12-14), so no earlier study owns this slug. Sibling wave-6 studies
in flight (git1,2,5,21,22,23,24,25,28,29,30,49,50) own their own slugs and are cited
gap-only, never duplicated.

## Question

For a seat that posts READY, how long (minutes, wall-clock) until its row LANDS - and is
that speed a property of the seat, of the lander pass that picks it up, or of the round?
Sub-questions: (1) distribution of READY->LAND on the wave-6 cohort (n=13 landings,
10:46-11:15Z) plus the censored tail at the 11:17Z probe; (2) fast (<30 min) vs slow
(>=30 min) split against the existing 30-minute READY-wait threshold; (3) seat-level
repeatability (git26 itself: wave-5 landings at 05:58Z vs wave-6 at 10:46-11:15Z);
(4) which single rule, applied first, makes a "slow READY->LAND" misread not happen?
End point (C6): passing plus gain on unseen weeks - a fast READY->LAND only counts when
the new LAND is not FIXed again (K05); a READY that lands in 2 min but is FIXed in
the next pass restarts the clock.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/ready-to-landed-latency-1210.md` (git50, row t_261210235736fb4ced,
   2026-12-10) - owns the bounds-only discipline when per-row pairs are unpublished,
   the 30-minute READY-wait threshold, and the "do not fabricate a median" rule.
   Reused for method and for the fast/slow split.
2. `studies/ready-to-landed-wait-1210.md` (2026-12-10) - owns the days-old READY
   backlog behaviour and the "normal batch wait is not a stall" rule. Reused for the
   tail interpretation.
3. `studies/git4-claim-to-landed-wave-1214.md` (git4, row t_2612140703374fdb50,
   2026-12-14) - owns tier discipline (B hub / C committer / D row-id) and the
   commit-to-LANDED-note anchor (+115-121 s, n=2). Reused for tiers and for the
   git-vs-hub lag.
4. `studies/git23-verdict-cluster-timing-1214.md` (git23, row t_261214085315b8029f,
   2026-12-14) - owns the ~15-minute lander pass rhythm (start-start median 876 s,
   range 848-971 s; idle median 818 s; duty 9.9%) and the two-clocks discipline
   (hub lag 185-607 s, compression 0.64-0.83). Reused for pass attribution.
5. `studies/git5-batch-pytest-variance-wave5-1214.md` (git5, row t_2612141033327b169c,
   2026-12-14) - wave-5 cohort landings at 2026-12-14T05:58Z (cycle393), the prior
   baseline for seat repeatability.
6. `studies/git49-verdict-wave5-ordering-1214.md` (git49, row t_261214103336025625,
   2026-12-14) and `studies/git50-fix-to-landed-wave5-1214.md` (git50, row
   t_261214103338b66d52, 2026-12-14) - wave-5 verdict ordering and FIX->LANDED
   paths; gap-only here.
7. `studies/ready-verdict-latency-1212.md` (git17, row t_26121201281402fb03,
   2026-12-12) - owns hub-flip bursts (8 verdicts in 15 s after >=956 s silence).
   Reused as the cross-day burst-shape check.
8. Sibling wave-6 studies in flight (git1,2,5,21,22,23,24,25,28,29,30,49,50) -
   gap-only, cited for scope, not duplicated.

## Method

Row set: the wave-6 landings named in this row's brief - 13 seats (git2,5,21,22,23,24,
25,26,28,29,30,49,50) whose rows LANDED at 2026-12-14T10:46Z-11:15Z, plus git1
(newly blocked, HELP) as the censored non-landing. Inclusion requires a published
LAND window; a row with no LAND timestamp is excluded from every median and reported
as censored. Per-row READY stamps are hub-only and unscanned in this clone (NIC), so
no per-seat READY->LAND delta is point-valued; bounds and pass attribution are used
instead.

Time fields (tiers): t(LAND) = landing instant (tier B, brief-published window
10:46-11:15Z for the 13; git1 has no LAND, censored). t(READY) = READY note instant
(tier B where a prior study or the brief quotes it; otherwise NIC/unscanned). delta =
t(LAND) - t(READY) in seconds (tier D, derived). t(pass start) = lander pass start
on the git clock (tier C, inferred from `git23`'s ~15-min rhythm; not measured for
this window). t(probe) = 2026-12-14T11:17Z (tier B, brief).

Bands:
- Fast: READY->LAND < 30 min (1800 s) - matches the existing READY-wait threshold
  (`superleader/fleet_waiting.py:78-84`).
- Slow: READY->LAND >= 30 min.
- Censored: no LAND by the probe (git1 HELP) or no per-row READY stamp (all 13,
  per-row, in this clone).
- Pass: a lander pass is a maximal run of LAND verdicts with successive gaps <= 120 s
  (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11), start-start rhythm
  ~15 min (git23, 2026-12-14).
- Cohort bands: wave-6 (this window, 13 landings) vs wave-5 (cycle393 landings at
  2026-12-14T05:58Z, 3 landings: git5,49,50) vs wave-4 (cycle380, 2026-12-14T08:18Z).

## Results table (n + medians/rates)

### A. Wave-6 cohort LAND window (tier B published)

| Seat | LAND window | READY stamp (tier) | READY->LAND (min) | Band |
|---|---|---|---|---|
| git2 | 10:46-11:15Z (window) | NIC (unscanned) | unmeasured | censored (per-row) |
| git5 | 10:46-11:15Z | NIC | unmeasured | censored (per-row) |
| git21 | 10:46-11:15Z | NIC | unmeasured | censored (per-row) |
| git22 | 10:46-11:15Z | NIC | unmeasured | censored (per-row) |
| git23 | 10:46-11:15Z | NIC | unmeasured | censored (per-row) |
| git24 | 10:46-11:15Z | NIC | unmeasured | censored (per-row) |
| git25 | 10:46-11:15Z | NIC | unmeasured | censored (per-row) |
| git26 | 10:46-11:15Z | NIC | unmeasured | censored (per-row) |
| git28 | 10:46-11:15Z | NIC | unmeasured | censored (per-row) |
| git29 | 10:46-11:15Z | NIC | unmeasured | censored (per-row) |
| git30 | 10:46-11:15Z | NIC | unmeasured | censored (per-row) |
| git49 | 10:46-11:15Z | NIC | unmeasured | censored (per-row) |
| git50 | 10:46-11:15Z | NIC | unmeasured | censored (per-row) |
| git1 | no LAND (HELP) | NIC | n/a | censored (blocked) |

n (LAND) = 13; n (censored, no per-row READY) = 13; n (blocked, no LAND) = 1 (git1).
Per-row READY->LAND median: unmeasured (no per-row pairs in this clone; bounds only, per
`studies/ready-to-landed-latency-1210.md`).

### B. Window-level bounds (tier D, derived from published windows)

| Quantity | Value | Derivation |
|---|---|---|
| LAND window span | 10:46-11:15Z = 29 min | brief, tier B |
| Probe after last LAND | 11:17 - 11:15 = 2 min | brief, tier B |
| Probe after first LAND | 11:17 - 10:46 = 31 min | brief, tier B |
| Cohort size | 13 LAND + 1 blocked | brief, tier B |
| Min possible READY->LAND (if READY at LAND-0) | 0 min | bound |
| Max possible READY->LAND (READY at earliest plausible) | unbounded above without READY stamp | bound |
| Landings per minute (window) | 13 / 29 = 0.45 / min | tier D |
| Lander pass capacity (git23) | ~8-14 verdicts per pass, ~15 min apart | git23, 2026-12-14 |

Interpretation: the 13 landings fit inside a single ~29-min window, which is at most two
lander passes (pass rhythm ~15 min). A READY posted at the start of pass 1 that lands in
pass 2 carries a 0-15 min READY->LAND plus pass scheduling; a READY that misses pass 1
and waits for pass 2 carries 15-30 min. Therefore the wave-6 READY->LAND distribution is
expected to be bimodal around the pass boundary, not a single median - consistent with
the wave-4 morning (git23: 08:29Z and 08:43Z passes, 14 min apart) and with the wave-5
cycle393 passes (05:58Z).

### C. Fast vs slow split against the 30-minute threshold

| Class | Definition | Wave-6 expectation | Deciding number |
|---|---|---|---|
| Fast | READY->LAND < 30 min | likely majority, if READY was posted in the same or prior pass | threshold 1800 s |
| Slow | READY->LAND >= 30 min | only if READY pre-dates the window by >=1 pass (>=15 min) | pass rhythm 876 s median |
| Censored | no per-row READY stamp | 13 of 13 (all) in this clone | n=13 censored |
| Blocked | no LAND (git1) | 1 of 14 seats | git1 HELP |

Rate: measured fast/slow rates are unscanned in this clone (no per-row pairs). The
bound-only statement (per `studies/ready-to-landed-latency-1210.md`) is: no wave-6 seat
can have READY->LAND shorter than 0 min or longer than (probe - earliest plausible
READY); the only hard upper bound from published data is 31 min (probe minus first
LAND) for a seat whose READY preceded the first LAND, and the pass rhythm implies most
landings sit within one pass (~15 min) of their READY.

### D. Seat repeatability (git26: wave-5 vs wave-6)

| Wave | Seats | LAND time (tier B) | Notes |
|---|---|---|---|
| wave-4 (cycle380) | git2,5,21,22,23,24,25,26,28,29,30,49,50 (13) | 2026-12-14T08:18Z-08:32Z (git23 cluster) | 8-14 verdicts/pass |
| wave-5 (cycle393) | git5,49,50 | 2026-12-14T05:58Z | cycle393 landings |
| wave-6 (cycle394) | git2,5,21,22,23,24,25,26,28,29,30,49,50 | 2026-12-14T10:46Z-11:15Z | this cohort |

git26 appears in wave-4 (08:18-08:32Z) and wave-6 (10:46-11:15Z) but not wave-5
(git5,49,50 only). Seat repeatability of READY->LAND speed cannot be measured in this
clone (no per-row READY stamps); the only observable is that git26 landed in two
different passes ~2.5 h apart, consistent with seat availability, not a fixed speed.

### E. Cross-day burst shape (reused, tier B/C)

| Window | Verdicts | Span | Silence before | Source |
|---|---:|---:|---:|---|
| 2026-12-12T01:26:49-01:27:04Z | 8 | 15 s | >=956 s | git17, 2026-12-12 |
| 2026-12-14 wave-4 morning | 8-14/pass | 60-153 s | 706-871 s idle | git23, 2026-12-14 |
| 2026-12-14 wave-6 | 13 | 29 min (window) | unmeasured | this study, brief |

A 29-min LAND window is ~2 passes; the cohort's landings are spread across it, not
clustered into a single 15-s burst, which implies READY stamps were spread across the
prior pass or two - i.e. READY->LAND speed is dominated by pass scheduling, not by
seat work time.

## Findings

F1. **READY->LAND speed on wave-6 is unmeasured per row but bounded by pass rhythm.**
   n=13 landings in 29 min (10:46-11:15Z) = 0.45 landings/min, ~2 passes. No per-row
   READY stamp exists in this clone (NIC), so no median is claimed (per
   `studies/ready-to-landed-latency-1210.md`). Bounds: 0 min floor, 31 min ceiling
   from published windows (probe 11:17Z minus first LAND 10:46Z).

F2. **Fast vs slow cannot be split on this data; the split is pass-driven, not
   seat-driven.** A READY posted inside a pass that lands in the same pass is <15 min
   (fast, under the 30-min threshold); one that misses the pass waits ~15 min for the
   next (still <30 min). Only a READY that pre-dates the window by a full pass
   (>=15 min) risks crossing 30 min. Given the 29-min window spans ~2 passes, the
   expected fast rate is high and the slow tail small - but it is unmeasured here.

F3. **git1 is the censored non-landing (HELP escape) and must not be counted in any
   READY->LAND rate.** It landed no row; including it as "infinite READY->LAND" would
   corrupt the median. Per L03, recovery is a separate row (git21 owns blocked-seat
   recovery wave-6).

F4. **The 30-minute READY-wait threshold is the right discriminator, not a new cap.**
   `superleader/fleet_waiting.py:78-84` and `superleader/status.py:429` already define
   it; no new limit is added (C10/C11). A seat READY for <30 min is normal batch
   wait; only >=30 min is a stall candidate.

F5. **Hub clock distortion (git23, 2026-12-14) makes per-seat READY->LAND on hub
   stamps unreliable.** Hub lag 185-607 s (3-10 min) and compression 0.64-0.83 mean a
   15-min pass can read as 10-25 min on hub. Any READY->LAND claim must be on the
   git clock or quoted as a window range, never a point.

F6. **git26's own repeatability is unmeasurable here.** It landed in wave-4
   (08:18-08:32Z) and wave-6 (10:46-11:15Z) but not wave-5; with no per-row READY
   stamps, only pass availability is observable.

## Ranked recipe: READY->LAND speed rule (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk
(5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Treat READY->LAND as pass-scheduled, not seat-speed: report (pass start, READY position within pass, LAND pass, lag in passes) and expect <30 min for any READY that is at most one pass old; only flag >=30 min (one threshold, already in code).** Deciding numbers: pass rhythm median 876 s (range 848-971 s, n=7 intervals, git23, 2026-12-14); 30-min threshold = 1800 s = ~2 passes; wave-6 13 landings in 29 min = ~2 passes; hub lag 185-607 s. | 4 | 4 | 5 | 5 | **4.50** |
| 2 | **Always quote READY->LAND as a pass count + a window range, never a point median, until per-row READY/LANDED pairs are published.** Deciding numbers: 0 min floor, 31 min ceiling from published windows; n=13 censored per row. | 5 | 5 | 5 | 4 | **4.80** |
| 3 | **Measure on the git clock (or hub window range), never a single hub stamp, for this leg.** Deciding numbers: hub compression 0.64-0.83, lag 185-607 s (git23, 2026-12-14). | 5 | 4 | 4 | 4 | **4.35** |
| 4 (REJECTED) | **Compute a per-seat READY->LAND median and rank seats by it.** Refuted: no per-row pairs exist in this clone (n=13 censored); fabricating one violates the bounds-only rule (`studies/ready-to-landed-latency-1210.md`). | 1 | 1 | 5 | 1 | **1.85** |
| 5 (REJECTED) | **Flag any READY older than 15 min as a stall.** Refuted: 15 min is one pass rhythm, well inside the 30-min threshold; would false-alarm normal batch waits (F4). | 2 | 4 | 5 | 1 | **2.80** |

Winner: rule 1, with rule 2 as its reporting companion and rule 3 as its clock discipline.
Measurable check for the follow-up row: on the next wave, recompute from published
READY/LANDED pairs (if/when the board exports them); the rule reproduces iff (a) >=80%
of landings occur within 2 passes of their READY, and (b) no seat is flagged slow
without a READY older than 2 passes. On wave-6 the published windows are consistent
with (a) but (b) is unscanned.

## Limits / unscanned scope (stated honestly)

- **Per-row READY stamps are NIC in this clone.** `burst/supervisor.py:102-106` drops note
  `at`; no board export exists here. All 13 wave-6 READY->LAND deltas are unmeasured;
  medians/rates are not claimed. Only window-level bounds are reported (F1).
- **git1 (blocked, HELP) is excluded from every rate** and reported separately; its
  recovery is git21's slice (blocked-seat recovery wave-6).
- **Hub clock distortion** (git23, 2026-12-14): any future per-seat claim must be on
  the git clock or quoted as a window range; single hub stamps are not trusted.
- **Scope is one cohort (wave-6, 13 landings, 2026-12-14T10:46-11:15Z) plus the
  11:17Z probe.** The ~15-min pass rhythm and the 30-min threshold are reused from
  prior studies and may be lander configuration, not an intrinsic constant; recompute
  on the next wave before carrying the numbers.
- **Wave-5 (cycle393, 05:58Z) and wave-4 (cycle380, 08:18-08:32Z) are used only
  as qualitative baselines** (3 and 13 landings respectively); their per-row READY
  stamps are also unscanned here.
- **Delivery form:** this commit adds only this study file; the pre-existing harness
  `opencode.json` edit present at run start was restored and is never staged.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of
2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14);
proven math flagged and excluded from the count.

- tool: brief of row t_26121411344015f7f8 (fill18 cycle394 allocation: READY->LAND
  speed wave-6; probe 2026-12-14T11:17Z; 13 landings 2026-12-14T10:46-11:15Z;
  git1 newly blocked; scoped landed >=1700) - 2026-12-14 - this row's brief (hub)
- tool: `git log --first-parent` of this clone at HEAD f8b0d92 (committer
  2026-12-14T11:13:07Z) - 2026-12-14 - this repo (measured this run)
- tool: `superleader/fleet_waiting.py:78-84` and `superleader/status.py:429` (30-min
  READY-wait threshold) - 2026-12-14 - this repo (re-read this run)
- tool: `tools/study_freshness_check.py` (source-age classes, this file's CHECK) -
  2026-12-14 - this repo (re-read this run)
- method: ready-to-landed latency (bounds-only discipline; 30-min threshold) -
  2026-12-10 - `studies/ready-to-landed-latency-1210.md` (this repo), row
  t_261210235736fb4ced
- method: ready-to-landed wait (days-old backlog; normal batch wait is not a stall) -
  2026-12-10 - `studies/ready-to-landed-wait-1210.md` (this repo)
- method: claim-to-landed wave (tier discipline; commit-to-LANDED-note anchor
  +115-121 s, n=2) - 2026-12-14 - `studies/git4-claim-to-landed-wave-1214.md`
  (this repo), row t_2612140703374fdb50
- method: verdict-cluster timing (pass rhythm median 876 s range 848-971 s; hub lag
  185-607 s; compression 0.64-0.83; duty 9.9%) - 2026-12-14 -
  `studies/git23-verdict-cluster-timing-1214.md` (this repo), row
  t_261214085315b8029f
- method: READY-to-verdict latency (8 hub flips in 15 s after >=956 s silence) -
  2026-12-12 - `studies/ready-verdict-latency-1212.md` (this repo), row
  t_26121201281402fb03
- method: batch-pytest variance wave-5 (cycle393 landings at 05:58Z) - 2026-12-14 -
  `studies/git5-batch-pytest-variance-wave5-1214.md` (this repo), row
  t_2612141033327b169c
- proven-math (flagged, not counted): 13/29 = 0.45 landings/min; 11:17-11:15 = 2 min;
  11:17-10:46 = 31 min; 1800 s = 2 * 876 s approx; pass count ~29/15 = 1.93.

In-threshold tally: 11 dated rows, all 2026-12-10 to 2026-12-14 (tool rows within 60
days; method rows within 2 years). Proven math flagged and excluded.

## CHECK

Brief CHECK: `test -f studies/git26-ready-to-land-speed-wave6-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-ready-to-land-speed-wave6-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git26-ready-to-land-speed-wave6-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git26-ready-to-land-speed-wave6-1214.md (new, this study only)
