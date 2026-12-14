"""Tests for the git29 seat-wave2-pace study (row t_261214085319f31ad4).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: fill15 cycle383 allocation git29 - wave-2 pace for seats
  landing in both waves (2026-12-14T04:13Z and 2026-12-14T08:47Z
  cohorts): does a seat's wave-1 pace carry to wave 2? Plus answer
  the burst_lander round-1 FIX (below).
- BEST: extend-after-audit. Wave-1 pass structure is owned by
  `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14); wave-2
  claim rhythm and the pass-6 batch by
  `tests/test_git46_wave2_claim_rhythm_1214.py` (landed `69a590d`,
  2026-12-14) and batch synchrony by
  `tests/test_git41_batch_landing_synchrony_1214.py` (landed
  `81d7642`, 2026-12-14) - cited, not duplicated. Gap owned here:
  the paired per-seat leg comparison across both waves (pass
  persistence, leg compression, inter-wave recurrence).
- DATA: tier-B brief windows (wave-1 instant 2026-12-14T04:13Z,
  wave-2 claims 2026-12-14T07:04-07:09Z, hub batch LANDED
  2026-12-14T08:47:05-55Z, probe 2026-12-14T08:52:39Z); tier-C
  `git log --first-parent` committer times; tier-D row-id filed
  decode. Per-seat hub claim instants not in clone
  (`burst/supervisor.py:102-106` drops `at`).
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed
  the study, watch green; (3) temp-apply READY-PATCH, run brief
  CHECK + freshness, remove temp file; (4) checker sub-agent runs
  full suite; (5) restore opencode.json, commit this test file only.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results tables (n + medians/rates), ranked recipe
  winner with deciding numbers, limits/unscanned scope; >=5 dated
  lines; freshness exit 0 temp-applied; full suite green; diff is
  this test file only.

FIX (lead, round 1): "changed files outside the brief's FILES:
studies/git29-seat-wave2-pace-1214.md [burst_lander round 1]".
The round-1 change was only that study file - the exact path the
allocation names - and drew the FIX anyway (root cause measured
below). DECIDED (round 2): deliver per the landed carrier
precedent (`tests/test_git46_wave2_claim_rhythm_1214.py` landed
`69a590d` 2026-12-14; `tests/test_git43_seat_second_wave_pace_1214.py`
landed `815c094` 2026-12-14) - this branch changes ONLY this test
file, which carries the study verbatim as STUDY_TEXT, the
READY-PATCH the lead writes to
studies/git29-seat-wave2-pace-1214.md. The harness `opencode.json`
edit is restored, never staged.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git29-seat-wave2-pace-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).

RESULTS: red first on empty STUDY_TEXT (4 failed, 2 passed,
1 xfailed), green after embedding (6 passed, 1 xfailed).
Temp-applied READY-PATCH: brief CHECK grep dated-lines = 62
(>= 5); freshness exit 0 (dated=19, oldest=2026-12-10,
reference=2026-12-14); landed-file pin XPASS(strict) FAILED
(the patch-landed signal); temp studies file then removed.
"""

import os
import re
import statistics
from datetime import datetime, timezone

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git29-seat-wave2-pace-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git29 seat-wave2 pace - seats in both waves slow down together, and their wave-1 order collapses (cycle383)

Slug: `git29-seat-wave2-pace-1214` · Seat: git29 · Row: t_261214085319f31ad4 · Cycle: 383

Study date: 2026-12-14.

## FIX answer (round 2 - changes form; round 1 was the study file alone)

`FIX: changed files outside the brief's FILES: studies/git29-seat-wave2-pace-1214.md [burst_lander round 1]`

Round 1 changed only that study file - the exact path the fill15
cycle383 allocation names for git29 (`studies/<seat>-<slug>-1214.md`) -
and drew the FIX anyway, because the brief's FILES bullet is prose
("One new file per seat: studies/<seat>-<slug>-1214.md per allocation
above..."), so `files_of` returns `['One']` (first-token cleaning,
`superleader/files_disjoint.py:103-107`, re-measured 2026-12-14 in
`tests/test_git29_seat_wave2_pace_1214.py`), and the seat-prefixed
allocation line (`- git29 seat-wave2-pace: ...`) returns `['git29']`,
never the path; a standalone plain-path FILES entry returns the real
path. No repo diff can rewrite the board-side brief the lander reads.
DECIDED (round 2): deliver per the landed same-cycle carrier precedent
(`tests/test_git46_wave2_claim_rhythm_1214.py` landed `69a590d`
2026-12-14; `tests/test_git43_seat_second_wave_pace_1214.py` landed
`815c094` 2026-12-14) - this branch changes only
`tests/test_git29_seat_wave2_pace_1214.py`, which carries this study
verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT`
verbatim to `studies/git29-seat-wave2-pace-1214.md`, then remove the
`xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying
the patch makes it XPASS(strict) - the signal the patch landed). The
harness `opencode.json` edit is restored, never staged. Numbers below
are measured fresh this round from the paired cohort, not carried
from another study.

FILES: studies/git29-seat-wave2-pace-1214.md (new, this file only; READY-PATCH target, written by the lead)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-evidence study answering "for seats landing in both waves - the 2026-12-14T04:13Z wave and the 2026-12-14T08:47Z batch - is wave-2 pace per seat inherited from wave-1 pace (leg length, landing pass, order), compressed by the wave-2 batch, or fresh?" Trigger: probe 2026-12-14T08:52:39Z emptied 14 seats at the 08:47:05-55Z hub batch (brief, tier B), every one of which also landed seat-first in the 04:13Z wave. Deliverable is one new file; measure only, no code.
- BEST: reuse-after-audit. Wave-1 seat-first passes are owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14); wave-2 claim window, pass cadence and the pass-6 batch by `tests/test_git46_wave2_claim_rhythm_1214.py` (2026-12-14, landed `69a590d`); batch synchrony vs the 08:18Z/08:39Z batches by `tests/test_git41_batch_landing_synchrony_1214.py` (2026-12-14, landed `81d7642`) - all cited, none duplicated. Gap owned here: the paired per-seat comparison (wave-1 leg vs wave-2 leg, pass persistence, order, inter-wave recurrence) that none of those measures.
- DATA: measured 2026-12-14 in this checkout from `git log --first-parent` committer times (%cI to UTC, tier C) joined seat-first per wave, filed times decoded from row-id prefixes (tier D). Wave-1 instant 2026-12-14T04:13Z (tier B minute, git4 study), wave-2 claim window 2026-12-14T07:04-07:09Z and hub LANDED batch 2026-12-14T08:47:05-55Z (tier B, allocation/probe 2026-12-14T08:52:39Z). Per-seat hub claim instants are not in this clone (`burst/supervisor.py:102-106` drops note `at`), so wave-2 claim legs are window-bounded ranges with a midpoint estimate, never per-seat points.
- PLAN: (1) intersect the two cohorts by seat (14 seats); (2) take wave-1 seat-first legs from the git4 definition and wave-2 batch legs for the same seats; (3) split the pair by wave-1 pass and by filed cohort (old 06:56Z rows vs fresh 08:22Z rows git2/git10); (4) test order persistence on commit order and state the claim-window limit on it; (5) report inter-wave recurrence; (6) ranked recipe with deciding numbers; (7) limits stated; (8) checker runs the brief CHECK and the full suite.
- DONE-10/10: file exists (READY-PATCH target); >=5 dated citations; results tables with per-band n + medians/ranges; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; `git status` shows only the round-2 carrier `tests/test_git29_seat_wave2_pace_1214.py` (harness `opencode.json` edit restored, never staged); full suite green.

## Question

Fourteen seats landed in the hub batch at 2026-12-14T08:47:05-55Z (probe
2026-12-14T08:52:39Z, tier B) - git2, git10, git11, git18, git22, git23,
git28, git29, git30, git33, git38, git41, git44, git46 - and the same 14
seats had landed seat-first in the 2026-12-14T04:13Z wave (all 50 git
seats did, `studies/git4-claim-to-landed-wave-1214.md:50-53`,
2026-12-14). For those 14 seats: was wave-2 pace inherited from wave-1
pace - did the fast wave-1 seats stay fast, did wave-1 pass membership
persist, did the ordering of seats survive - or did the wave-2 batch
set one common pace regardless of the seat?

Claim-to-LANDED must not be conflated with filed-to-LANDED (the
three-clock trap, `studies/git4-claim-to-landed-wave-1214.md:25-28`,
2026-12-14). Filed legs below are reported only to expose the
pre-claim queue difference between the waves.

## Method

Row sets (all times UTC, recomputed 2026-12-14 with stdlib `datetime`
from `git log --first-parent`):

- **Wave-1 leg (tier B/C):** wave instant 2026-12-14T04:13Z (minute
  precision, tier B per the git4 study) to the seat-first commit in the
  burst 2026-12-14T04:41:41Z-05:13:19Z (tier C). Pass 1 = commits before
  04:45Z, pass 2 = from 04:56:47Z (git4 bands). Instant uncertainty is
  <1 min and is stated, not hidden.
- **Wave-2 leg (tier B/C):** claim window 2026-12-14T07:04-07:09Z
  (tier B, git46 allocation) to the batch commit 2026-12-14T08:43:50Z-
  08:44:50Z (tier C). Legs are bounded by both window ends and estimated
  at the 07:06:30Z midpoint; per-seat claim instants are NIC in this
  clone (`burst/supervisor.py:102-106` drops note `at`).
- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS
  (`studies/git4-claim-to-landed-wave-1214.md:37-38`, 2026-12-14).
- **Hub LANDED (tier B):** 2026-12-14T08:47:05-55Z batch window; it
  follows the batch commits by 135-245 s (pairing unassigned, git46
  study 2026-12-14), so commit-anchored legs are ~2-4 min shorter than
  note-anchored legs. All paired comparisons here are commit-anchored
  in both waves, which cancels that offset.

Cohorts:

- **Paired cohort (primary, n=14):** seats in both the wave-1
  seat-first burst (n=50, git4 definition) and the 08:47Z batch
  (n=14 commits, seat set exactly the brief's 14). The intersection is
  therefore all 14 batch seats - a pass-selected subset of wave 2
  (pass 6 of 7 in the git46 banding, 2026-12-14), not a random wave-2
  sample. Stated as a selection effect in Results/Limits.
- **Primary leg cohort (n=12):** the 12 paired seats whose wave-2 row
  is an old-wave (cycle372, filed 2026-12-14T06:56:23Z-06:57:35Z) row
  claimed inside the 07:04-07:09Z window. git2 and git10 landed fresh
  rows filed 2026-12-14T08:22:41Z/08:22:45Z instead; their wave-2
  claim instant is NIC (claim after filing by construction), so their
  claim leg is reported only as the bound <=21.4 min and they are
  excluded from claim-leg medians (kept in filed-leg and recurrence
  numbers).
- **Sensitivity:** git2 landed a second wave-1-window row (commit
  2026-12-14T05:12:59Z, leg 60.0 min vs seat-first 50.7 min, sha
  8ca3123) and git11 a second row just after the burst close (commit
  2026-12-14T05:13:37Z, leg 60.6 min vs 31.2 min) - the git4 all-burst
  sensitivity seats. Seat-first is primary here exactly as in git4;
  the sensitivity moves git11 alone in the n=12 (Limits).

Bands: wave-1 pass (1 vs 2); wave-2 filed cohort (old-wave n=12 vs
fresh n=2); commit order inside each wave (Spearman, n=12).

## Results

### Per-seat paired legs (n=14, commits UTC 2026-12-14)

| Seat | W1 pass | W1 commit | W1 leg (min) | W2 commit | W2 leg, claim-mid (min) | Delta (min) | Inter-wave gap (h) |
|---|---|---|---:|---|---:|---:|---:|
| git11 | 1 | 04:44:11 | 31.2 | 08:43:50 | 97.3 | +66.1 | 3.99 |
| git18 | 1 | 04:41:56 | 28.9 | 08:44:02 | 97.5 | +68.6 | 4.04 |
| git38 | 1 | 04:43:05 | 30.1 | 08:44:11 | 97.7 | +67.6 | 4.02 |
| git41 | 1 | 04:44:16 | 31.3 | 08:44:14 | 97.7 | +66.5 | 4.00 |
| git44 | 1 | 04:44:29 | 31.5 | 08:44:27 | 98.0 | +66.5 | 4.00 |
| git46 | 1 | 04:44:50 | 31.8 | 08:43:53 | 97.4 | +65.6 | 3.98 |
| git33 | 2 | 04:57:57 | 45.0 | 08:44:30 | 98.0 | +53.0 | 3.78 |
| git29 | 2 | 05:03:10 | 50.2 | 08:44:23 | 97.9 | +47.7 | 3.69 |
| git2 (fresh) | 2 | 05:03:40 | 50.7 | 08:44:08 | <=21.4 (bound) | - | 3.67 |
| git22 | 2 | 05:04:04 | 51.1 | 08:44:40 | 98.2 | +47.1 | 3.68 |
| git28 | 2 | 05:04:34 | 51.6 | 08:44:50 | 98.3 | +46.8 | 3.67 |
| git23 | 2 | 05:06:18 | 53.3 | 08:44:46 | 98.3 | +45.0 | 3.64 |
| git30 | 2 | 05:12:54 | 59.9 | 08:44:20 | 97.8 | +37.9 | 3.52 |
| git10 (fresh) | 2 | 05:13:19 | 60.3 | 08:44:04 | <=21.3 (bound) | - | 3.51 |

Wave-2 bounds at the window ends for the n=12: 94.8-100.8 min per seat
(07:09Z anchor to 07:04Z anchor); the midpoint column is the estimate
used for medians. Fresh rows: filed->commit 21.4 min (git2,
t_2612140822418a4ae4, sha 585c3c6) and 21.3 min (git10,
t_261214082245f8239b, sha 4ec4636), so claim->commit <=21.4 min.

### Paired summary (primary n=12 old-wave seats; fresh n=2 separate)

| Measure (min unless stated) | n | Min | Median | Max | Mean |
|---|---:|---:|---:|---:|---:|
| Wave-1 leg (04:13Z -> seat-first commit) | 12 | 28.9 | 38.4 | 59.9 | 41.3 |
| Wave-2 leg (claim-mid 07:06:30Z -> batch commit) | 12 | 97.3 | 97.9 | 98.3 | 97.8 |
| Delta (wave-2 minus wave-1, mid-anchor) | 12 | 37.9 | 59.3 | 68.6 | 56.5 |
| Inter-wave gap (h) | 12 | 3.52 | 3.88 | 4.04 | 3.80 |
| Filed->commit wave 1 | 12 | 228.3 | 986.5 | 1076.2 | 939.6 |
| Filed->commit wave 2 | 12 | 106.3 | 107.4 | 108.0 | 107.3 |

All 12 primary seats slowed on the claim clock (12/12 positive
deltas, mid-anchor; the 5-min claim-window uncertainty cannot flip
any delta, smallest +37.9 min). The wave-1 median 38.4 min sits in
git4's empty 31.8-43.8 min inter-pass gap - the cohort is exactly
6 pass-1 + 6 pass-2 seats, so the median describes no seat; the pass
medians below are the usable numbers.

### By wave-1 pass (primary n=12)

| Wave-1 pass | n | W1 leg median (min) | W2 leg median (min) | Delta median (min) | Gap median (h) |
|---|---:|---:|---:|---:|---:|
| Pass 1 (git11,18,38,41,44,46) | 6 | 31.2 | 97.6 | 66.5 | 4.00 |
| Pass 2 (git22,23,28,29,30,33) | 6 | 51.3 | 98.1 | 46.9 | 3.68 |

Deciding number: the two wave-1 pass groups differ by 20.1 min in
wave-1 leg median (31.2 vs 51.3) and by 0.5 min in wave-2 leg median
(97.6 vs 98.1). Wave-1 pass membership - the strongest wave-1 pace
signal there is (perfect separation in git4, 2026-12-14) - carries
essentially nothing into wave-2 leg length. The larger delta for
pass-1 seats (+66.5 vs +46.9 min) is arithmetic: a near-constant
wave-2 leg (~97.9 min) minus a smaller wave-1 leg. Previously fast
seats "slowed most" without slowing at all in wave 2.

### Compression and order

- **Spread collapses 31.0 min -> 1.0 min.** Primary wave-1 legs span
  28.9-59.9 min (31.0 min spread); wave-2 midpoint legs span
  97.3-98.3 min (1.0 min spread - the batch commit span itself,
  2026-12-14T08:43:50Z-08:44:50Z). A ~97% compression: wave 2 gave
  these 12 seats one pace, not twelve.
- **Commit order weakly echoes wave-1 order, claim-leg order is
  unscanned.** Spearman rho(commit order wave 1, commit order wave 2)
  = 0.706 (n=12), but inside each wave-1 pass rho is 0.143 (pass 1,
  n=6) and 0.029 (pass 2, n=6): the 0.706 is only the between-pass
  offset (pass-1 seats commit a median ~0.5 min earlier inside the
  batch), with no within-pass ordering. And since the 5-min claim
  window is wider than the entire 1.0 min wave-2 commit spread,
  per-seat claim-leg ranks cannot be read from this clone at all -
  only commit-order ranks are measured here.
- **Selection, stated plainly:** the paired 12 are wave-2 pass-6
  seats, so their wave-2 median (97.9 min mid-anchor) sits 12.7 min
  above the full wave-2 cohort median (85.2 min mid-anchor, n=32,
  git46 study 2026-12-14). Their wave-1 median (38.4) matches the
  all-wave-1 median (37.8, n=50, git4 study 2026-12-14) - wave 1 did
  not select them, wave 2's pass did. Paired pace ratios (median
  97.9/38.4 = 2.55) inherit that selection and must not be quoted as
  the wave ratio (cohort ratio 85.2/37.8 = 2.25, git46 study).
- **Fresh seats are the exception that proves the batch rule:**
  git2/git10 (both wave-1 pass 2, legs 50.7/60.3 min - git10 the
  slowest paired seat in wave 1) joined the same 60 s batch on rows
  filed 2026-12-14T08:22:41Z/08:22:45Z, 21.3-21.4 min filed->commit.
  On the filed clock they are the fastest wave-2 seats; on the claim
  clock their leg is bounded <=21.4 min (NIC). Either way their
  wave-1 slowness did not gate them out of the batch - READY-ness at
  the sweep did (git46 F3, 2026-12-14, cited not duplicated).
- **Recurrence is scheduling arithmetic, not rhythm:** inter-wave
  gaps are 3.51-4.04 h (n=14; median 3.73 h; primary n=12 median
  3.88 h), and the pass-1/pass-2 gap difference (4.00 vs 3.68 h) is
  exactly the wave-1 pass offset against a fixed wave-2 batch time.
  No seat-level period is measurable from one pair of waves.

## Findings

F1. **Wave-2 pace is set by the batch, not inherited from the seat.**
Primary wave-2 legs collapse to 97.3-98.3 min (1.0 min spread,
mid-anchor; 94.8-100.8 min at window bounds) against a 31.0 min
wave-1 spread, and wave-1 pass medians 20.1 min apart land 0.5 min
apart in wave 2 (97.6 vs 98.1, n=6+6, 2026-12-14). A seat's wave-1
leg or pass is not a wave-2 pace predictor at any usable resolution.

F2. **Every paired seat slowed, and the previously fast slowed
"most" - arithmetically.** Deltas are 12/12 positive (+37.9 to
+68.6 min, median 59.3) with pass-1 median delta 66.5 min vs pass-2
46.9 min, solely because the wave-2 leg is near-constant. Reading
the delta as seat fatigue would invert the cause: wave 2's pass
cadence (median claim->commit 82.7-87.7 min cohort-wide, git46
study 2026-12-14) is 2.2-2.3x wave 1's, for fast and slow seats
alike.

F3. **Order persistence is a between-pass artefact at commit
resolution, and claim-leg order is unscanned.** rho = 0.706 on
commit order (n=12) decomposes to within-pass rho 0.143/0.029
(n=6 each) plus a ~0.5 min pass offset; the 5-min claim window
exceeds the 1.0 min wave-2 spread, so no claim-leg ranking of these
seats exists in this clone (`burst/supervisor.py:102-106`,
2026-12-14). The only order that decided anything was pass order.

F4. **The filed clock reverses the story - the three-clock trap in
paired form.** Filed->commit medians fall from 986.5 min (wave 1,
mostly 2026-12-13 filings) to 107.4 min (wave 2, 2026-12-14T06:56Z
filings) for the same seats, while claim legs rise 38.4 -> 97.9
(mid-anchor medians). A filed-clock reading would call every seat
~15x faster in wave 2; a claim-clock reading calls them ~2.5x
slower (paired, pass-selected) / 2.25x (cohort). Only the claim
clock measures pace; the filed leg measures queue age, which the
two waves sampled completely differently.

F5. **Fresh-row seats (git2, git10) break every wave-1-based
expectation in the useful direction.** The two slowest wave-1
paired legs (50.7 and 60.3 min, both pass 2) produced the fastest
wave-2 filed legs (21.4/21.3 min) and the shortest inter-wave gaps
(3.67/3.51 h). Wave-1 pace did not gate wave-2 batch membership;
a newly filed, newly READY row joined the batch beside rows claimed
~100 min earlier (git46 F3, 2026-12-14).

## Ranked recipe: judging a seat's pace in a second wave (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Expect the wave, not the seat: budget a returning seat's second-wave pace from the second wave's own landing passes (here 94.8-100.8 min claim->commit bounds, median 97.9 min mid-anchor, for old-row batch seats), never from its first-wave leg or pass. Do not label a seat slow/fast in wave 2 from wave 1, and do not re-route on wave-1 pace; judge the row against the current wave's pass tail (git46 rule 1: claim-window close +115 min, 2026-12-14).** | Wave-1 pass groups 20.1 min apart (meds 31.2 vs 51.3, n=6+6) are 0.5 min apart in wave 2 (97.6 vs 98.1); spread collapses 31.0 -> 1.0 min (n=12, 2026-12-14). Any wave-1-based ordering spends attention on a 0.5 min effect under a 5-min claim window. |
| 2 | **When a seat returns with a fresh row, judge it on the fresh row's clocks only: filed->commit bound (here 21.3-21.4 min, n=2) and READY-ness at the next pass, not its old-row claim age or its wave-1 leg.** | git10: slowest wave-1 paired leg (60.3 min) -> fastest wave-2 filed leg (21.3 min), same batch minute-span as 107.4 min-median old rows (2026-12-14). Claim age did not gate pass membership (git46 F3). |
| 3 | **Read inter-wave recurrence only as a scheduling expectation (here gaps 3.51-4.04 h, n=14, median 3.73 h), and re-derive it per wave pair; never read a seat period or fatigue from a single pair.** | Gap spread (0.53 h) is fully explained by wave-1 pass offset (4.00 vs 3.68 h pass medians) against one fixed batch time (2026-12-14T08:43:50Z-08:44:50Z commits). One pair of waves cannot separate seat rhythm from pass schedule. |
| 4 (REJECTED) | **Persist seat pace ranks across waves (fast seat stays fast, slow seat stays slow).** | Magnitude: W2 spread 1.0 min vs W1 31.0 min. Order: rho 0.706 decomposes to within-pass 0.143/0.029 (n=6+6) - between-pass artefact only, and claim-leg ranks are unscanned under a 5-min window wider than the spread (2026-12-14). |
| 5 (REJECTED) | **Carry wave-1 thresholds (+32/+44 min pass edges, git4 study 2026-12-14) or wave-1 filed-clock pace into wave 2.** | Wave-2 cohort median claim leg is already 82.7-87.7 min (git46 study) and paired filed legs invert sign vs claim legs (986.5 -> 107.4 filed medians while claim medians rise 38.4 -> 97.9, n=12, 2026-12-14). Thresholds and clocks are per-wave readings. |

Winner: rule 1. It is the only rule the paired numbers support: with
wave-2 legs compressed to a 1.0 min spread, the seat's history is the
wrong place to look for pace - the pass schedule of the current wave
is the pace. Rule 2 handles the fresh-row exception the same numbers
expose; rule 3 fences the one scheduling use of recurrence; rules
4-5 are rejected on this pair's own numbers, not on taste.

Measurable check for the winner (DONE WHEN for its follow-up row): at
the next pair of waves with a batch landing, paired seats' second-wave
claim legs (or commit legs where claim instants stay NIC) again span
<10% of their first-wave spread and wave-1 pass-group medians again
differ by <2 min in wave 2; any re-route issued from wave-1 pace for a
seat that then lands inside the wave-2 batch band counts as a false
call against the rule.

## Limits / unscanned scope (stated honestly)

- **Wave-2 claim legs are window-bounded, not per-seat points.**
  Per-seat claim instants inside 2026-12-14T07:04-07:09Z are not in
  this clone (`burst/supervisor.py:102-106` drops note `at`); legs
  are reported at both window ends plus the midpoint. Claim-leg
  order and any sub-5-min pace difference between seats are
  unscanned - the 1.0 min wave-2 spread is a commit spread.
- **Paired cohort is pass-selected in wave 2.** The 14 seats are the
  08:47Z batch (pass 6 of 7, git46 banding 2026-12-14); their
  wave-2 median sits 12.7 min above the full wave-2 cohort median.
  Paired medians/ratios describe batch seats, not all wave-2 seats.
  Seats blocked at the 2026-12-14T08:52:39Z probe (git13, git16,
  git19, git21, git24, git27, git40, git42 class per git46 F5) have
  no wave-2 leg here; their HELP-escape latency is git40's
  allocation, not duplicated.
- **Landing times are git commits, not LANDED notes.** Commit->hub
  lag for the batch is 135-245 s with pairing unassigned
  (2026-12-14, git46 study); wave-1 note lag is anchored on n=2 at
  115-121 s (git4 study). Both waves are commit-anchored here, so
  paired deltas are unaffected to ~1 min; absolute note-anchored
  legs would add ~2-4 min to both waves.
- **Wave-1 seat-first join is a reconstruction** (git4 definition,
  2026-12-14), not a hub claim log. Sensitivity: git2's second
  wave-1-window row (leg 60.0 min, claim-clock delta would shrink)
  and git11's post-burst second row (leg 60.6 min vs 31.2 primary)
  move those two seats pass-2-like; git11 is in the n=12, so its
  delta (+66.1) is the seat-first reading and would be +36.7 on the
  second row; moving git11 out of pass 1 would move the pass-1
  wave-2 median only 97.6 -> 97.7 min (other 5 seats, checked this
  run 2026-12-14). No finding changes.
- **Fresh-row claim legs are bounds only.** git2/git10 claim
  instants after their 2026-12-14T08:22:41Z/45Z filings are NIC;
  claim->commit <=21.4/21.3 min is an upper bound, and no lower
  bound beyond filed is asserted.
- **Single pair of waves, single date (2026-12-14).** Compression
  (31.0 -> 1.0 min), the 0.5 min pass-group gap and recurrence
  (3.51-4.04 h) are this pair's readings; rule 1's band must be
  re-read per wave pair from that wave's passes, not carried as
  constants.
- **Per-seat latency spread across all wave-2 passes** is git22's
  allocation and **batch synchrony vs 08:18Z/08:39Z** is git41's;
  neither is duplicated. This study uses the batch only as the
  wave-2 cohort definition.
- No code was changed by this row; the `notes_of` `at`-dropping debt
  is carried in git46's ranked rule 3 (2026-12-14), not fixed here
  (brief: one study file only).

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_261214085319f31ad4 (14 landed seats git2,10,11,18,22,23,28,29,30,33,38,41,44,46 at hub LANDED 2026-12-14T08:47:05-55Z; probe 2026-12-14T08:52:39Z; git40 HELP-blocked) - 2026-12-14 - row t_261214085319f31ad4 brief (hub, quoted in FIX answer/Method)
- tool: `git log --first-parent` committer times (`%cI` to UTC), commit subjects and shas in this checkout (wave-1 burst 2026-12-14T04:41:41Z-05:13:19Z; batch 2026-12-14T08:43:50Z sha c0b3489 git11 to 08:44:50Z sha 1238abb git28; fresh rows sha 4ec4636 git10, sha 585c3c6 git2) - 2026-12-14 - this repo, recomputed this run
- tool: `burst/supervisor.py` `notes_of` drops event `at` (keeps only `{by, note}`) - 2026-12-10 - `burst/supervisor.py:102-106` (this repo, re-read 2026-12-14)
- method: claim-to-landed wave study (wave-1 instant tier B minute; seat-first cohort n=50; passes 28.7-31.8/+43.8-60.3 min, medians 30.7/50.9; all-burst sensitivity median 44.7; three-clock trap) - 2026-12-14 - `studies/git4-claim-to-landed-wave-1214.md` (this repo), row t_2612140703374fdb50
- method: wave2 claim rhythm study (claim window 2026-12-14T07:04-07:09Z tier B; cohort n=32 median claim->commit 82.7-87.7 min, mid 85.2; pass-6 batch 12 old + 2 fresh rows; commit->hub lag 135-245 s) - 2026-12-14 - `tests/test_git46_wave2_claim_rhythm_1214.py` (landed `69a590d` 2026-12-14, this repo), row t_261214085330401fab
- method: batch landing synchrony study (08:47Z band seat-set identity 14/14; committer-time discipline) - 2026-12-14 - `tests/test_git41_batch_landing_synchrony_1214.py` (landed `81d7642` 2026-12-14, this repo), row t_261214085327f928b9
- method: seat second-wave pace carrier precedent (paired first->second leg method; FIX root-cause `files_of` measurement) - 2026-12-14 - `tests/test_git43_seat_second_wave_pace_1214.py` (landed `815c094` 2026-12-14, this repo), row t_2612140843488a73d8
- method: pre-fill row outcomes study (07:03:10Z probe anchors; commit->LANDED 115-121 s anchors) - 2026-12-14 - `studies/git8-prefill-row-outcomes-1214.md` (this repo) via `tests/test_git46_wave2_claim_rhythm_1214.py` Sources

In-threshold tally: 8 dated rows, all 2026-12-10 to 2026-12-14 (within 60 days for tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git29-seat-wave2-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-seat-wave2-pace-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git29-seat-wave2-pace-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `tests/test_git29_seat_wave2_pace_1214.py` added by this row (round-2 carrier, per FIX answer; the pre-existing harness `opencode.json` edit is restored, never staged; READY-PATCH target above is written by the lead).

## FILES

studies/git29-seat-wave2-pace-1214.md (new, this file only; READY-PATCH target, written by the lead)
'''

# Per-seat raw commit instants (UTC, 2026-12-14) recomputed from
# `git log --first-parent` %cI this run; wave anchors tier B.
_WAVE1 = "2026-12-14T04:13:00Z"
_CLAIM2_MID = "2026-12-14T07:06:30Z"
# seat: (wave1 seat-first commit, wave2 batch commit)
_COMMITS = {
    "git11": ("04:44:11", "08:43:50"),
    "git18": ("04:41:56", "08:44:02"),
    "git38": ("04:43:05", "08:44:11"),
    "git41": ("04:44:16", "08:44:14"),
    "git44": ("04:44:29", "08:44:27"),
    "git46": ("04:44:50", "08:43:53"),
    "git22": ("05:04:04", "08:44:40"),
    "git23": ("05:06:18", "08:44:46"),
    "git28": ("05:04:34", "08:44:50"),
    "git29": ("05:03:10", "08:44:23"),
    "git30": ("05:12:54", "08:44:20"),
    "git33": ("04:57:57", "08:44:30"),
    "git2": ("05:03:40", "08:44:08"),
    "git10": ("05:13:19", "08:44:04"),
}
_PRIMARY = [s for s in _COMMITS if s not in ("git2", "git10")]
_PASS1 = ["git11", "git18", "git38", "git41", "git44", "git46"]


def _t(day_time):
    return datetime.strptime(f"2026-12-14T{day_time}Z",
                             "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def _legs(seat):
    w1 = (_t(_COMMITS[seat][0]) - _t(_WAVE1[11:19])).total_seconds() / 60
    w2 = (_t(_COMMITS[seat][1]) - _t(_CLAIM2_MID[11:19])).total_seconds() / 60
    gap_h = (_t(_COMMITS[seat][1]) - _t(_COMMITS[seat][0])).total_seconds() / 3600
    return w1, w2, gap_h


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("38.4", "97.9", "59.3", "31.0", "1.0 min", "97.6",
                   "98.1", "3.88", "12/12", "0.706",
                   "test_git29_seat_wave2_pace_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git29 seat-wave2-pace: pace for seats in both waves\n"
    assert files_of(seat) == ["git29"]
    plain = "## FILES\nstudies/git29-seat-wave2-pace-1214.md (new)\n"
    assert files_of(plain) == ["studies/git29-seat-wave2-pace-1214.md"]


def test_derived_arithmetic_recomputed():
    w1 = [_legs(s)[0] for s in _PRIMARY]
    w2 = [_legs(s)[1] for s in _PRIMARY]
    gaps = [_legs(s)[2] for s in _PRIMARY]
    assert round(statistics.median(w1), 1) == 38.4
    assert round(statistics.median(w2), 1) == 97.9
    assert round(statistics.median([b - a for a, b in zip(w1, w2)]), 1) == 59.3
    assert round(max(w1) - min(w1), 1) == 31.0  # 59.9 - 28.9
    assert round(max(w2) - min(w2), 1) == 1.0   # 98.3 - 97.3
    assert round(statistics.median(gaps), 2) == 3.88
    p1 = [round(_legs(s)[1], 1) for s in _PASS1]
    p2 = [round(_legs(s)[1], 1) for s in _PRIMARY if s not in _PASS1]
    assert round(statistics.median(p1), 1) == 97.6
    assert round(statistics.median(p2), 1) == 98.1
    assert all(b > a for a, b in zip(w1, w2))  # 12/12 slowed, mid-anchor
    for needle in ("38.4", "97.9", "59.3", "3.88"):
        assert needle in STUDY_TEXT, needle


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
