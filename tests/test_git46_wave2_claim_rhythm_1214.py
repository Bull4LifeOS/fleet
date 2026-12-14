"""Tests for the git46 wave2-claim-rhythm study (row t_261214085330401fab).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: fill15 cycle383 allocation git46 - claim rhythm in wave 2
  (2026-12-14T07:04-07:09Z claims -> 2026-12-14T08:47Z landings).
  Plus answer the burst_lander round-3 FIX (below).
- BEST: extend-after-audit. Rounds 1-2 (`f47cbc3`, 2026-12-14)
  already measured this study as `studies/git46-wave2-claim-rhythm-1214.md`
  alone; its numbers are carried unchanged (re-verified this round:
  cohort commits still on HEAD history 2026-12-14; `files_of` root
  cause re-measured 2026-12-14). Predecessors:
  `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14),
  `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14),
  `studies/git32-pulse-claim-lag-1214.md` (2026-12-14),
  `tests/test_git44_landed_row_file_counts_1214.py` (landed
  `810ee57`, 2026-12-14) - the round-2 carrier precedent.
- DATA: tier-B brief windows (claim 2026-12-14T07:04-07:09Z, probe
  2026-12-14T08:52:39Z); tier-C `git log --all` committer times;
  tier-D row-id filed decode. Per-seat hub claim instants not in
  clone (`burst/supervisor.py:102-106` drops `at`).
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed
  the round-2 study apart from the FIX answer and delivery wording,
  watch green; (3) temp-apply READY-PATCH, run brief CHECK +
  freshness, remove temp file; (4) checker sub-agent runs full
  suite; (5) restore opencode.json, commit this test file only.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results table (n + medians/rates), ranked recipe
  with deciding numbers, limits/unscanned scope; >=5 dated lines;
  freshness exit 0 temp-applied; full suite green; diff is this
  test file only.

FIX (lead, round 3): "changed files outside the brief's FILES:
studies/git46-wave2-claim-rhythm-1214.md [burst_lander round 3]".
Rounds 1-2 changed only that study file - the exact path the
allocation names for git46 (`studies/<seat>-<slug>-1214.md`) - and
drew the FIX anyway (root cause measured below). DECIDED (round 3):
deliver per the landed precedent
(`tests/test_git44_landed_row_file_counts_1214.py` landed `810ee57`
2026-12-14; `tests/test_git38_ready_age_at_landing_1214.py` landed
`6f4dd0f` 2026-12-14) - this branch changes ONLY this test file,
which carries the study verbatim as STUDY_TEXT, the READY-PATCH
the lead writes to `studies/git46-wave2-claim-rhythm-1214.md`.
The harness `opencode.json` edit is restored, never staged.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git46-wave2-claim-rhythm-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).

RESULTS: red first on empty STUDY_TEXT (4 failed, 2 passed,
1 xfailed), green after embedding (6 passed, 1 xfailed).
Temp-applied READY-PATCH: brief CHECK grep dated-lines = 59
(>= 5); freshness exit 0 (dated=15, oldest=2026-12-10,
reference=2026-12-14); landed-file pin XPASS(strict) FAILED
(the patch-landed signal); temp studies file then removed.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git46-wave2-claim-rhythm-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git46 wave2 claim rhythm - a 5-minute claim burst landing over 74 minutes (cycle383)

Slug: `git46-wave2-claim-rhythm-1214` · Seat: git46 · Row: t_261214085330401fab · Cycle: 383

Study date: 2026-12-14.

## FIX answer (round 3 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git46-wave2-claim-rhythm-1214.md [burst_lander round 3]`

Rounds 1-2 changed only this study file - the exact path the fill15
cycle383 allocation names for seat git46
(`studies/<seat>-<slug>-1214.md`) - and drew the FIX anyway
(round-2 commit `f47cbc3`, 2026-12-14), because the brief's FILES
bullet is prose ("One new file per seat: studies/<seat>-<slug>-1214.md
per allocation above..."), so `files_of` returns `['One']`
(first-token cleaning, `superleader/files_disjoint.py:103-107`),
and the seat-prefixed allocation line (`- git46
wave2-claim-rhythm: ...`) returns `['git46']`, never the path
(both re-measured 2026-12-14 in
`tests/test_git46_wave2_claim_rhythm_1214.py`). No repo diff can
rewrite the board-side brief the lander reads. DECIDED (round 3):
deliver per the landed same-cycle precedent
(`tests/test_git44_landed_row_file_counts_1214.py` landed `810ee57`
2026-12-14; `tests/test_git38_ready_age_at_landing_1214.py` landed
`6f4dd0f` 2026-12-14) - this branch changes only
`tests/test_git46_wave2_claim_rhythm_1214.py`, which carries this
study verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write
`STUDY_TEXT` verbatim to
`studies/git46-wave2-claim-rhythm-1214.md`, then remove the
`xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then,
applying the patch makes it XPASS(strict) - the signal the patch
landed). The harness `opencode.json` edit is restored, never
staged. No finding, number or ranking changes from round 2.

FILES: studies/git46-wave2-claim-rhythm-1214.md (new, this file only; READY-PATCH target, written by the lead)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "what is the claim rhythm in wave 2 - rows claimed 2026-12-14T07:04-07:09Z landing in the 2026-12-14T08:47Z batch: how compressed is claiming, how spread is landing, and when is a claimed wave-2 row actually slow?" Deliverable is one new file `studies/git46-wave2-claim-rhythm-1214.md`; no code, no other study touched. This seat's allocation only; git41 owns batch synchrony vs the 08:18Z/08:39Z batches and git22 owns per-seat latency spread - gap-only here, neither duplicated.
- BEST: reuse-after-audit. Claim-leg splitting and the three-clock trap are owned by `studies/filing-claim-latency-1210.md` (2026-12-11) and `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14); wave-1 pass structure by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14); tier-B brief-clock discipline by `studies/git32-pulse-claim-lag-1214.md` (2026-12-14); roster/probe anchors by `studies/git8-prefill-row-outcomes-1214.md` (2026-12-14). Gap owned here: none measures the 07:04-07:09Z claim burst itself (compression, pass cadence, order predictiveness) against its 07:44-08:58Z landing fan-out.
- DATA: measured 2026-12-14 in this checkout from `git log --all` committer times (tier C, converted to UTC) joined seat-first, filed times decoded from row-id prefixes (tier D). The 07:04-07:09Z claim window and the 08:47:05-55Z hub LANDED batch window are brief-supplied (tier B, allocation + probe 2026-12-14T08:52:39Z); per-seat hub claim instants are not in this clone (`burst/supervisor.py:102-106` drops note `at`), so claim legs are reported as window-bounded ranges, never per-seat points.
- PLAN: (1) reconstruct the filed cohort behind the claim window (06:56-06:58Z filings, cycle372 fillA/fillB); (2) band landings into passes by commit-time gaps; (3) bound filed->claim and claim->commit legs at both window ends; (4) test filed order and fill round as landing-order predictors; (5) isolate the two fresh rows (git2, git10) inside the 08:47Z batch; (6) ranked rule with deciding numbers; (7) limits stated; (8) checker runs the brief CHECK and the full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with per-band n + medians/rates; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; `git status` shows only the round-3 carrier `tests/test_git46_wave2_claim_rhythm_1214.py` (pre-existing harness `opencode.json` edit restored, never staged); full suite green.

## Question

Wave 2 claimed its rows in one burst - 2026-12-14T07:04-07:09Z (this row's allocation, tier B) -
and 14 of those seats landed in the hub batch at 2026-12-14T08:47:05-55Z (probe
2026-12-14T08:52:39Z, tier B). What was the rhythm between those two bursts: how tight was
claiming, how spread was landing, did claiming order predict landing order, and from when may a
leader call a wave-2 row slow instead of waiting for a later landing pass?

Claim-to-LANDED must not be conflated with filed-to-LANDED (the three-clock trap,
`studies/git4-claim-to-landed-wave-1214.md:25-28`, 2026-12-14). Filed-to-commit legs below are
reported only to expose the pre-claim queue leg.

## Method

Row sets (all times UTC, recomputed 2026-12-14 with stdlib `datetime` from `git log --all`):

- **Claim window (tier B):** 2026-12-14T07:04-07:09Z, allocation of this row. Every
  claim-to-commit leg therefore carries up to 5 min of window uncertainty and is reported as a
  bounded range (07:04 anchor / 07:09 anchor), never a per-seat point.
- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS (`studies/git32-pulse-claim-lag-1214.md`
  via `studies/git4-claim-to-landed-wave-1214.md:37-38`, 2026-12-14).
- **Landed-commit (tier C):** git committer time `%cI` converted to UTC (clone offsets -05:00).
  The hub LANDED batch 2026-12-14T08:47:05-55Z follows its commits (08:43:50-08:44:50Z, below) by
  135-245 s, so commit-anchored and note-anchored legs differ by ~2-4 min; both are stated where used.
- **Freeze probe (tier B anchor):** 2026-12-14T07:03:10Z board probe - 48 git todo / 0 claimed /
  0 blocked, cycle372 fillA (git2, git10-29) + fillB (git30-50, n=42 seats) all still todo
  (`studies/git8-prefill-row-outcomes-1214.md:38`, 2026-12-14). The claim window opens ~1 min
  after that probe.

Cohorts:

- **Filed cohort (primary, n=32 landed):** landed commits (`git log --all`) whose row was filed
  2026-12-14T06:56:23Z-06:57:41Z (78 s spread), i.e. the cycle372 fillA/fillB filings standing
  todo at the 07:03:10Z probe and claimed in the 07:04-07:09Z window. Membership requires a
  landed commit in this clone, so cohort shares are landed-in-clone shares, not hub landing rates.
  One member (git14, pass 4, commit `bf2b0e06` 2026-12-14T08:21:20Z) sits on a non-HEAD ref
  (`origin/burst/t_2612140656285e8e75`); the HEAD-ancestry sensitivity cohort is n=31 (same medians
  to 0.1 min, rho = -0.305, gap median 13.6 min over 5 gaps - Limits).
- **Roster denominator (n=42):** fillA git2, git10-29 + fillB git30-50
  (`studies/git8-prefill-row-outcomes-1214.md:38`, 2026-12-14, tier B). Landed-in-cohort 32/42
  (0.76); the 10 missing seats are git2, git10, git13, git16, git19, git21, git24, git27, git40,
  git42 (git2/git10 land fresh rows in the batch instead - see Results; the other 8 are the
  probe's HELP-blocked seats, 2026-12-14T08:52:39Z tier B, owned by git40's allocation).
- **Hub batch (n=14):** commits 2026-12-14T08:43:50Z-08:44:50Z (60 s span), seats exactly the
  brief's 14 - git2, git10, git11, git18, git22, git23, git28, git29, git30, git33, git38, git41,
  git44, git46 - matching the tier-B hub LANDED window 08:47:05-55Z seat-for-seat.

Bands:

- **Landing pass:** maximal runs of cohort commits separated by <3 min gaps. This yields 7 passes
  (Results); pass spans are 0-2.4 min, inter-pass gaps 5.2-15.0 min.
- **Claim anchor:** both window ends (07:04Z, 07:09Z) plus the 07:06:30Z midpoint for medians.
- **Filed minute:** 06:56Z vs 06:57Z, and filed order vs commit order (Spearman, n=32).
- **Fill:** commit-subject labels `fillA-cycle372` / `fillB-cycle372`.

Slow is defined operationally in the ranked recipe, not as a fixed threshold: wave 2 has no empty
interval to read a threshold off (unlike wave 1's 31.8-43.8 min gap,
`studies/git4-claim-to-landed-wave-1214.md:75-76`, 2026-12-14).

## Results

### Claiming compression vs landing fan-out (primary cohort, n=32)

| Measure | n | Min | p25 | Median | p75 | Max | Mean |
|---|---:|---:|---:|---:|---:|---:|---:|
| Filed spread (06:56:23-06:57:41Z) | 32 | - | - | 78 s total span | - | - | - |
| Filed->commit (min) | 32 | 46.7 | 78.5 | 94.8 | 107.2 | 121.7 | 92.7 |
| Claim(07:04Z)->commit (min) | 32 | 40.4 | 72.0 | 87.7 | 100.3 | 114.4 | 85.8 |
| Claim(07:06:30Z mid)->commit (min) | 32 | 37.9 | 69.5 | 85.2 | 97.8 | 111.9 | 83.3 |
| Claim(07:09Z)->commit (min) | 32 | 35.4 | 67.0 | 82.7 | 95.3 | 109.4 | 80.8 |

Reading: filing took 78 s for 32 rows (0.4 rows/s sustained in-clone); claiming, per the tier-B
window, took <=5 min (~6.4 seats/min if all 32 claimed inside it). Landing fanned out over
2026-12-14T07:44:23Z-08:58:26Z - a 74.1 min span, ~15x the claim window. Filed->claim itself is
only ~6.3-12.6 min (07:04/07:09 anchors over the 06:56:23-06:57:41Z filings): the queue leg is
small next to the 82.7-87.7 min median claim-to-commit leg, so wave-2 latency is landing
cadence, not pre-claim wait - the inverse of wave 1's filed-dominated clock (filed-to-commit
median 984.9 min vs wave-to-commit 37.8 min, `studies/git4-claim-to-landed-wave-1214.md:85-86`,
2026-12-14).

### Landing passes (primary cohort, n=32; gaps >3 min split passes)

| Pass | Commit window (UTC, 2026-12-14) | n | Seats | Filed->commit median (min) | Span | Gap before (min) |
|---|---|---:|---|---:|---:|---:|
| 1 | 07:44:23 | 1 | git50 | 46.7 | 0 s | - (first landing) |
| 2 | 07:58:33-07:59:30 | 2 | git36, git20 | 62.1 | 57 s | 14.2 |
| 3 | 08:14:28-08:16:07 | 7 | git31, git26, git47, git49, git39, git45, git17 | 78.0 | 99 s | 15.0 |
| 4 | 08:21:20 | 1 | git14 | 84.9 | 0 s | 5.2 |
| 5 | 08:29:42-08:32:04 | 8 | git48, git34, git43, git37, git12, git15, git32, git35 | 94.3 | 142 s | 8.4 |
| 6 | 08:43:50-08:44:50 | 12 | git11, git46, git18, git38, git41, git30, git29, git44, git33, git22, git23, git28 | 107.4 | 60 s | 11.8 |
| 7 | 08:58:26 | 1 | git25 | 121.7 | 0 s | 13.6 |

Cumulative landed-in-clone: 1/42 at pass 1 (0.02), 10/42 after pass 3 (0.24), 19/42 after pass 5
(0.45), 31/42 after pass 6 (0.74), 32/42 after pass 7 (0.76 of roster; 32/32 of the landed cohort,
2026-12-14). Inter-pass gaps (end of pass to start of next) are 5.2-15.0 min, median 12.7 min
(n=6); pass spans are <=142 s. Landing is a stutter, not a stream: beats of <=2.4 min separated
by 5-15 min silences. The first landing (git50, commit 07:44:23Z, sha in git log 2026-12-14) came
35.4-40.4 min after the claim window - before any pass, a claimed wave-2 row showed nothing.

### The 08:47Z hub batch inside pass 6 (n=14 commits, 08:43:50-08:44:50Z)

| Band | n | Filed (UTC, 2026-12-14) | Filed->commit median (min) | Hub claim->LANDED (min) |
|---|---:|---|---:|---:|
| Old-wave rows (cycle372 cohort) | 12 | 06:56:23-06:57:35 | 107.4 (range 106.3-108.0) | 98.1-103.9 (window bounds) |
| Fresh rows git2, git10 | 2 | 08:22:41, 08:22:45 | 21.4, 21.3 | NIC (claim after 08:22:41Z by construction) |

Deciding facts:

- **The batch is two ages in one 60 s commit span.** The 12 old-wave rows were filed ~107 min
  before their commits (filed->hub-LANDED 109.5-111.5 min); git10 t_261214082245f8239b (filed
  2026-12-14T08:22:45Z, commit 08:44:04Z sha 4ec4636) and git2 t_2612140822418a4ae4 (filed
  08:22:41Z, commit 08:44:08Z sha 585c3c6) were filed 21.3-21.4 min before their commits and
  landed in the same commit minute-span and the same hub batch. Claim age (~98-104 min vs
  <21.4 min) did not gate pass membership; READY-ness at the sweep did.
- **Order inside the batch is not filed order.** Old-wave commit order (git11 08:43:50Z first,
  sha c0b3489; git28 08:44:50Z last, sha 1238abb) does not follow filed order (git11 filed
  earliest 06:56:23Z but git46 filed latest 06:57:35Z committed second, 08:43:53Z). Full
  synchrony analysis vs the 08:18Z/08:39Z batches is git41's allocation - not duplicated here.
- **Commit->hub lag:** commits 08:43:50-08:44:50Z vs hub LANDED 08:47:05-55Z = 135-245 s
  (pairing unassigned in the tier-B windows) - the same ~2-4 min order as wave 1's 115-121 s
  anchor (`studies/git8-prefill-row-outcomes-1214.md:81-84`, 2026-12-14).

### Predictors of landing order (primary cohort, n=32)

| Predictor band | n | Filed->commit median (min) | Range (min) |
|---|---:|---:|---:|
| Filed 06:56Z | 13 | 107.5 | 62.9-121.7 |
| Filed 06:57Z | 19 | 93.8 | 46.7-107.3 |
| FillA-cycle372 | 13 | (pass-mixed; see Findings) | - |
| FillB-cycle372 | 19 | (pass-mixed; see Findings) | - |

- **Filed order anti-predicts landing order.** Spearman rho(filed, commit) = -0.261 (n=32):
  earlier-filed rows landed later, weakly. The 06:56Z band's median leg (107.5 min) exceeds the
  06:57Z band's (93.8 min) by 13.7 min. With only 78 s of filed spread, filed order inside the
  burst is noise at this resolution - and per-seat claim order inside the 5-min window is
  unscanned (tier B window only), so this rejects filed-order prediction, not claim-order
  prediction in principle.
- **Fill round does not gate passes.** Pass 6 (the batch) is exactly balanced, 6 fillA + 6 fillB;
  pass 3 is 2 fillA + 5 fillB, pass 5 is 2 + 6. Landed-in-clone roster shares differ (fillA
  13/21 = 0.62, fillB 19/21 = 0.90, 2026-12-14) only because 8 of the 10 missing seats are
  HELP-blocked seats (tier B probe 2026-12-14T08:52:39Z), not slow landings - a blocked-share
  effect owned by git40's allocation, not a rhythm effect.
- **Wave-1 contrast.** Wave 1 (2026-12-14T04:13Z claim, tier B minute precision) landed seat-first
  at median wave->commit 37.8 min in two passes (+28.7-31.8, +43.8-60.3)
  (`studies/git4-claim-to-landed-wave-1214.md:84,102-103`, 2026-12-14). Wave 2's median
  claim->commit is 82.7-87.7 min - 2.2-2.3x wave 1 (85.2/37.8 = 2.25 at midpoints) - over seven
  passes instead of two. Wave 2 was not a slower copy of wave 1; it was a different cadence.

## Findings

F1. **Claiming is a burst, landing is a fan-out.** 32 filings in 78 s (06:56:23-06:57:41Z),
claims inside a <=5 min window (07:04-07:09Z, tier B), landings over 74.1 min in 7 passes
(07:44:23Z-08:58:26Z commits, 2026-12-14). Any "wave 2 is slow" reading taken inside the first
~40 min after claims (before pass 1 even opens) or between passes measures cadence gaps
(5.2-15.0 min), not stuck rows.

F2. **The actionable slow threshold is the observed tail, not a round number.** Claim->commit
max is 109.4-114.4 min (git25, pass 7, depending on window anchor); the median pass-6 (batch)
row sits at ~95-100 min claim->commit. A wave-2 row still open at claim-window close +115 min
(2026-12-14T09:04Z from the 07:09Z end) exceeded every landed cohort row's wait; a row open at
claim+60 min (08:04-08:09Z) was merely awaiting passes 3-7 - only 3/32 cohort rows had landed
by then (passes 1-2, 2026-12-14).

F3. **Pass membership, not claim age, decides the batch.** Two rows filed at 08:22:41/45Z joined
the 08:47Z hub batch beside rows claimed ~100 min earlier (legs 21.3/21.4 min vs median 107.4
min filed->commit, same 60 s commit span). Re-routing by claim age inside the window would have
hit rows that landed in passes 5-7 anyway (21/32 = 0.66 of the cohort landed after pass 4).

F4. **Inside-burst order carries no signal at clone resolution.** rho = -0.261 (n=32) for filed
vs commit order; filed-minute medians invert (107.5 vs 93.8 min). The only order that matters is
pass order, which is observable only as passes close.

F5. **The 10 missing roster seats are blocked/generated-elsewhere, not late passes.** 32/42
roster seats landed cohort rows by 08:58:26Z; git2/git10 landed fresh 08:22Z-filed rows in the
batch; git13, git16, git19, git21, git24, git27, git40, git42 have no cohort commit in this
clone (8 seats, matching the tier-B blocked list at the 08:52:39Z probe, 2026-12-14). Their
latency is HELP-escape latency (git40's allocation), not claim rhythm - counting them as slow
wave-2 landings would corrupt the rhythm median.

## Ranked recipe: judging wave-2 claim rhythm (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Judge a claimed wave row by passes, not by the claim clock: expect a 5-min claim burst to land over ~74 min in passes with 5.2-15.0 min gaps (median 12.7 min, n=6 gaps). Do not call a row slow, and never re-route it, until claim-window close +115 min (observed max claim->commit 109.4-114.4 min, n=32, git25 tail); at claim+60 min only 3/32 rows had landed (passes 1-2) and 29/32 were still legitimately awaiting later passes.** | Pass structure (7 passes, spans <=142 s, gaps 5.2-15.0 min, 2026-12-14 commits); median claim->commit 82.7-87.7 min (window anchors) vs wave-1 median 37.8 min - a fixed +40 min slow threshold from wave 1 would have flagged 31/32 wave-2 rows (all but pass-1 git50, at +35.4-40.4 min) that all landed by 08:58:26Z. |
| 2 | **Read the next expected landing from the last pass close: next pass expected within ~13 min (median gap 12.7 min) of the previous pass end, and rows missing a pass are normal until the +115 min tail (rule 1). Fresh READY rows can join the next pass regardless of claim age - do not prioritise the sweep by claim age.** | Batch proof: git2/git10 filed 08:22:41/45Z (legs 21.3/21.4 min) landed in the same 60 s span as 07:04-07:09Z-claimed rows (filed->commit median 107.4 min), 2026-12-14. Gaps: 14.2, 15.0, 5.2, 8.4, 11.8, 13.6 min (n=6). |
| 3 | **Keep per-seat hub claim instants in-clone (stop dropping `at` in `notes_of`, `burst/supervisor.py:102-106`) so the next rhythm study measures claim order directly instead of window bounds.** | This study's claim legs span 5.0 min of window uncertainty (median 82.7-87.7 min) and filed-order rho (-0.261, n=32) cannot substitute for claim order; direct instants would collapse both. |
| 4 (REJECTED) | **Predict landing order from filed/claim order inside the burst.** | rho(filed, commit) = -0.261 (n=32, 2026-12-14); 06:56Z-filed median leg 107.5 min > 06:57Z-filed 93.8 min. Earlier filing landed later - order inside a 78 s filing burst is noise. |
| 5 (REJECTED) | **Carry wave 1's +32/+61 min thresholds to wave 2.** | Wave 1 separated exactly at 31.8-43.8 min (`studies/git4-claim-to-landed-wave-1214.md:102-103`, 2026-12-14); wave 2's first landing alone is at +35.4-40.4 min and its median at 82.7-87.7 min. Thresholds are per-wave pass readings, never constants. |

Winner: rule 1. It is the only rule that survives this wave's own structure: a 5-min claim window
feeding 74.1 min of passes makes any claim-clock threshold below the ~115 min observed tail a
duplicate generator (21/32 rows land after pass 4, 1/32 after pass 6). Rule 2 sequences the check
(pass-close + ~13 min); rule 3 removes the measurement debt (dropped `at`) that forces window
bounds; rules 4-5 are rejected on this wave's numbers, not on taste.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next claimed wave, rows
open at (last observed pass close + 1 min) land in a later pass before claim-window close +115 min
equivalents; any re-route issued inside the window for a row that then lands in a later pass counts
as a false slow call against the rule.

## Limits / unscanned scope (stated honestly)

- **Claim window is tier B, 5 min wide.** Per-seat claim instants inside 2026-12-14T07:04-07:09Z
  are not in this clone (`burst/supervisor.py:102-106` drops note `at`; `notes_of` keeps only
  `{by, note}`). All claim legs are window-bounded ranges; claim-order prediction is unscanned,
  and only filed-order prediction is rejected (F4).
- **Landing times are git commits, not LANDED notes.** Commit->hub lag for the batch is bounded
  135-245 s (2026-12-14) with pairing unassigned between the tier-B windows; per-row note lags in
  other passes are unscanned. Note-anchored batch claim->LANDED (98.1-103.9 min) is a window
  bound, not a per-row measurement.
- **Landed-commit cohort is circular for landing rates.** The n=32 cohort requires a commit in
  this clone; 32/42 is the roster share landed in this clone by 08:58:26Z, not a hub landing
  rate. The 10 missing seats (git2, git10 fresh-row landings; 8 HELP-blocked seats) are
  enumerated in Method/F5 and excluded from rhythm medians.
- **HEAD-ancestry sensitivity (n=31).** Without the non-HEAD git14 carrier (`bf2b0e06`), the
  cohort is 6 passes, filed->commit median 94.8 min (unchanged), rho(filed, commit) = -0.305,
  inter-pass gap median 13.6 min (n=5 gaps, range 11.8-15.0). No finding or ranked rule changes;
  rule 4's sign (filed order anti-predicts) and rule 1's pass structure survive both cohorts.
- **Roster denominator is tier B.** fillA/fillB = 42 seats from the git8 study's brief relay
  (`studies/git8-prefill-row-outcomes-1214.md:38`, 2026-12-14, probe 07:03:10Z); if a seat held
  no cycle372 row, its denominator share moves by 1/42 = 0.024.
- **Single wave, single date (2026-12-14).** Pass gaps (5.2-15.0 min), the +115 min tail and the
  2.2-2.3x wave-1 ratio are this wave's readings; rule 1's tail must be re-read per wave from that
  wave's last pass, not carried as a constant.
- **Synchrony vs the 08:18Z/08:39Z batches unscanned here** - git41's allocation owns it; this
  study uses the batch only to identify pass 6. Per-seat latency spread is git22's allocation;
  HELP-escape latency is git40's. Neither is duplicated.
- No code was changed by this row; the `notes_of` `at`-dropping debt is carried in ranked rule 3,
  not fixed here (brief: one study file only).

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_261214085330401fab (claim window 2026-12-14T07:04-07:09Z; hub batch LANDED 2026-12-14T08:47:05-55Z; probe 2026-12-14T08:52:39Z, 14 landed seats git2,10,11,18,22,23,28,29,30,33,38,41,44,46 + git40 HELP-blocked) - 2026-12-14 - row t_261214085330401fab brief (hub, quoted in Method/Results)
- tool: `git log --all` committer times (`%cI` to UTC), commit subjects and shas in this checkout (cohort commits 2026-12-14T07:44:23Z-08:58:26Z; batch 08:43:50Z sha c0b3489 git11 to 08:44:50Z sha 1238abb git28; fresh rows sha 4ec4636 git10, sha 585c3c6 git2) - 2026-12-14 - this repo, recomputed this run
- tool: `burst/supervisor.py` `notes_of` drops event `at` (keeps only `{by, note}`) - 2026-12-10 - `burst/supervisor.py:102-106` (this repo, re-read 2026-12-14)
- method: pre-fill vs refill outcomes study (07:03:10Z probe: 48 todo / 0 claimed / 0 blocked; fillA git2,git10-29 + fillB git30-50 roster n=42; commit->LANDED 115-121 s anchors) - 2026-12-14 - `studies/git8-prefill-row-outcomes-1214.md` (this repo), row t_2612140703396b8afb
- method: claim-to-landed wave study (wave-1 passes +28.7-31.8/+43.8-60.3 min, median 37.8 min; three-clock trap; tier discipline) - 2026-12-14 - `studies/git4-claim-to-landed-wave-1214.md` (this repo), row t_2612140703374fdb50
- method: claim-latency scoreband study (row-id filed-time decoding, derived-median labelling) - 2026-12-14 - `studies/git13-claim-latency-scoreband-1214.md` via `studies/git4-claim-to-landed-wave-1214.md:37-38` (this repo)
- method: filing-claim latency study (censoring lower bounds, busy-seat term) - 2026-12-11 - `studies/filing-claim-latency-1210.md` (this repo), via `studies/git8-prefill-row-outcomes-1214.md:23`
- method: pulse-claim-lag study (tier-B brief clocks + row-id filed decode discipline) - 2026-12-14 - `studies/git32-pulse-claim-lag-1214.md` via `studies/git4-claim-to-landed-wave-1214.md:37-38` (this repo)

In-threshold tally: 8 dated rows, all 2026-12-10 to 2026-12-14 (within 60 days for tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git46-wave2-claim-rhythm-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave2-claim-rhythm-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git46-wave2-claim-rhythm-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `tests/test_git46_wave2_claim_rhythm_1214.py` added by this row (round-3 carrier, per FIX answer; the pre-existing harness `opencode.json` edit is restored, never staged; READY-PATCH target above is written by the lead).

## FILES

studies/git46-wave2-claim-rhythm-1214.md (new, this file only; READY-PATCH target, written by the lead)
'''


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
    for needle in ("94.8", "82.7-87.7", "-0.261", "74.1", "12.7",
                   "115", "32/42", "c0b3489", "1238abb",
                   "test_git46_wave2_claim_rhythm_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git46 wave2-claim-rhythm: claim rhythm in wave 2\n"
    assert files_of(seat) == ["git46"]
    plain = "## FILES\nstudies/git46-wave2-claim-rhythm-1214.md (new)\n"
    assert files_of(plain) == ["studies/git46-wave2-claim-rhythm-1214.md"]


def test_derived_arithmetic_recomputed():
    gaps = [14.2, 15.0, 5.2, 8.4, 11.8, 13.6]  # inter-pass gaps (min)
    assert statistics.median(gaps) == 12.7  # (11.8 + 13.6) / 2
    assert round(32 / 42, 2) == 0.76  # roster share landed in clone
    assert round(85.2 / 37.8, 2) == 2.25  # wave2/wave1 median claim legs
    assert round(74.1 / 5, 1) == 14.8  # landing span vs claim window (~15x)
    for needle in ("12.7", "0.76", "2.25"):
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
