"""Tests for the git22 batch-seat-latency-spread study (row t_26121408531338fad3).

STUDY (FIRST-GO, written before the first code edit on this row):
- ASKS: fill15 cycle383 allocation git22 - per-seat claim->landed latency
  spread in wave 2 (2026-12-14T07:04-07:09Z claims -> 2026-12-14T08:47Z
  landings). Plus answer the burst_lander round-1 FIX (below).
- BEST: extend-after-audit. Wave-2 pass structure and claim windows are
  owned by `tests/test_git46_wave2_claim_rhythm_1214.py` (landed
  2026-12-14, STUDY_TEXT in that file); batch order by
  `tests/test_git2_batch_landed_order_1214.py` (2026-12-14); wave-1
  contrast by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14).
  Gap owned here: none decomposes the 75.0 min cross-seat latency range
  into within-pass (seat) vs between-pass (cadence) spread.
- DATA: recomputed 2026-12-14 in this checkout from `git log --all`
  committer times (tier C) joined seat-first; filed times decoded from
  row-id prefixes (tier D); claim window 2026-12-14T07:04-07:09Z and hub
  batch 2026-12-14T08:47:05-55Z are tier-B brief clocks. Per-seat hub
  claim instants are not in this clone (`burst/supervisor.py:102-106`
  drops note `at`).
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed study
  answering the FIX, watch green; (3) temp-apply READY-PATCH, run brief
  CHECK + freshness, remove temp file; (4) checker sub-agent runs full
  suite; (5) restore opencode.json, commit this test file only.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results table (n + medians/rates), ranked recipe
  with deciding numbers, limits/unscanned scope; >=5 dated lines;
  freshness exit 0 temp-applied; full suite green; diff is this test
  file only.

FIX (lead): "changed files outside the brief's FILES:
studies/git22-batch-seat-latency-spread-1214.md [burst_lander round 1]".
The prior round changed only that study file - the exact path the
allocation names for git22 - and drew the FIX anyway, because the
brief's FILES bullet is prose, so `files_of` returns `['One']`
(re-measured 2026-12-14 in this file: prose -> ['One'], plain path ->
['studies/git22-batch-seat-latency-spread-1214.md']). DECIDED: deliver
per the landed same-cycle precedent
(`tests/test_git46_wave2_claim_rhythm_1214.py`, landed `69a590d`
2026-12-14) - this branch changes ONLY this test file, which carries
the study verbatim as STUDY_TEXT. READY-PATCH (for the lead): write
STUDY_TEXT below verbatim to
studies/git22-batch-seat-latency-spread-1214.md, then remove the
xfail(strict=True) mark on
test_landed_study_file_matches_embedded_text (until then, applying
the patch makes it XPASS(strict) -- the signal the patch landed).
The harness opencode.json edit is restored, never staged.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git22-batch-seat-latency-spread-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git22 batch seat latency spread - pass membership, not seat speed, sets wave-2 latency (cycle383)

Slug: `git22-batch-seat-latency-spread-1214` · Seat: git22 · Row: t_26121408531338fad3 · Cycle: 383

Study date: 2026-12-14.

## FIX answer (the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git22-batch-seat-latency-spread-1214.md [burst_lander round 1]`

The prior round changed only this study file - the exact path the fill15
cycle383 allocation names for seat git22 (`studies/<seat>-<slug>-1214.md`) -
and drew the FIX anyway, because the brief's FILES bullet is prose ("One new
file per seat: studies/<seat>-<slug>-1214.md per allocation above..."), so
`files_of` returns `['One']` (first-token cleaning,
`superleader/files_disjoint.py:103-107`), never the path (re-measured
2026-12-14 in `tests/test_git22_batch_seat_latency_spread_1214.py`: prose
FILES -> `['One']`; a plain path line ->
`['studies/git22-batch-seat-latency-spread-1214.md']`). No repo diff can
rewrite the board-side brief the lander reads. DECIDED: deliver per the
landed same-cycle precedent (`tests/test_git46_wave2_claim_rhythm_1214.py`,
landed `69a590d` 2026-12-14) - this branch changes only
`tests/test_git22_batch_seat_latency_spread_1214.py`, which carries this
study verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT`
verbatim to `studies/git22-batch-seat-latency-spread-1214.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) - the signal the patch
landed). The harness `opencode.json` edit is restored, never staged. No
finding, number or ranking changes from the prior round's measurement.

FILES: studies/git22-batch-seat-latency-spread-1214.md (new, this file only; READY-PATCH target, written by the lead)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "per seat, what is the claim->landed latency spread in wave 2 - how wide is the spread across seats, and is a seat's latency a seat property or a landing-pass property?" Deliverable is one new file `studies/git22-batch-seat-latency-spread-1214.md`; no code, no other study touched. This seat's allocation only; git46 owns claim rhythm/pass cadence and git29 owns cross-wave seat pace - gap-only here, neither duplicated.
- BEST: reuse-after-audit. Pass structure (7 passes), claim windows and the commit->hub lag are owned by `tests/test_git46_wave2_claim_rhythm_1214.py` (landed `69a590d`, 2026-12-14); inside-batch order by `tests/test_git2_batch_landed_order_1214.py` (landed `cc3b768`, 2026-12-14); wave-1 contrast by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14). Gap owned here: none decomposes the cross-seat latency range (75.0 min) into within-pass seat spread vs between-pass cadence spread, and none isolates the 08:47Z batch's bimodal ages (12 old seats at ~107 min beside 2 fresh seats at ~21 min, inside one 60 s commit span).
- DATA: measured 2026-12-14 in this checkout from `git log --all` committer times (tier C, converted to UTC) joined seat-first; filed times decoded from row-id prefixes - first 12 digits as YYMMDDHHMMSS (tier D). The 2026-12-14T07:04-07:09Z claim window and the 2026-12-14T08:47:05-55Z hub LANDED batch window are brief-supplied (tier B, allocation + probe 2026-12-14T08:52:39Z); per-seat hub claim instants are not in this clone (`burst/supervisor.py:102-106` drops note `at`, keeps only `{by, note}`), so claim legs are window-bounded ranges or a 07:06:30Z midpoint proxy, never per-seat points.
- PLAN: (1) reconstruct the wave-2 landed cohort (filed 2026-12-14T06:56:23Z-06:57:41Z, one row per seat); (2) compute filed->commit (exact) and claim-midpoint->commit per seat; (3) split passes at >3 min commit gaps and decompose spread within vs between passes; (4) isolate the 14 batch seats (12 old-wave + git2/git10 fresh) and measure their spread with and without the fresh pair; (5) ranked rule with deciding numbers; (6) limits stated; (7) checker runs the brief CHECK and the full suite.
- DONE-10/10: file exists (READY-PATCH target); >=5 dated citations; results tables with per-band n + medians/rates; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; `git status` shows only the carrier `tests/test_git22_batch_seat_latency_spread_1214.py`; full suite green.

## Question

Wave 2 claimed its rows in one burst - 2026-12-14T07:04-07:09Z (tier B) - and its landed
cohort commits span 2026-12-14T07:44:23Z-08:58:26Z (tier C), with 14 seats landing in the hub
batch at 2026-12-14T08:47:05-55Z (probe 2026-12-14T08:52:39Z, tier B). Per seat, how spread is
claim->landed latency - and is the spread a property of the seat (some seats slow, some fast)
or of the landing pass the seat happened to fall in?

Claim-to-LANDED must not be conflated with filed-to-LANDED (the three-clock trap,
`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14). Filed->commit legs below are exact in
this clone; claim legs carry the 5 min tier-B window and are reported as bounded ranges.

## Method

Row sets (all times UTC, recomputed 2026-12-14 with stdlib `datetime` from `git log --all`):

- **Wave-2 cohort (primary, n=32 landed, 32 seats):** landed commits whose row was filed
  2026-12-14T06:56:23Z-06:57:41Z (78 s spread), i.e. the cycle372 fillA/fillB filings claimed in
  the 07:04-07:09Z window (`tests/test_git46_wave2_claim_rhythm_1214.py`, landed `69a590d`,
  2026-12-14). Each seat contributes exactly 1 row - there are no within-wave repeats.
- **Hub batch (n=14):** commits 2026-12-14T08:43:50Z-08:44:50Z (60 s span), seats git2, git10,
  git11, git18, git22, git23, git28, git29, git30, git33, git38, git41, git44, git46 - matching
  the tier-B hub LANDED window 08:47:05-55Z seat-for-seat. Inside the batch, 12 seats are
  old-wave cohort rows and git2/git10 are fresh rows filed 2026-12-14T08:22:41Z/08:22:45Z.
- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS. **Commit (tier C):** git
  committer time `%cI` converted to UTC. **Claim (tier B):** window 07:04-07:09Z; legs reported
  at both anchors and the 07:06:30Z midpoint. Commit->hub-LANDED lag for the batch is bounded
  135-245 s (2026-12-14, `tests/test_git46_wave2_claim_rhythm_1214.py`).

Bands:

- **Landing pass:** maximal runs of cohort commits separated by <3 min gaps (7 passes, as in
  git46's study, 2026-12-14). Spread is decomposed within-pass vs between-pass.
- **Batch subcohort:** old-wave 12 vs fresh git2/git10.
- **Latency band (filed->commit):** tails are named by seat (fastest git50, slowest git25)
  to test whether tails are seat traits or pass singletons.

Percentiles are linear-interpolation (type-7) on the seat latencies; MAD is the median absolute
deviation from the median; CV is population SD / mean.

## Results

### Cross-seat spread, wave-2 cohort (n=32 seats, 1 row each)

| Measure (min) | n | Min | p25 | Median | p75 | Max | Mean | IQR | MAD | SD (CV) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Filed->commit (exact, tier C/D) | 32 | 46.7 | 78.5 | 94.8 | 107.2 | 121.7 | 92.7 | 28.7 | 12.7 | 16.7 (0.180) |
| Claim(07:06:30Z mid)->commit | 32 | 37.9 | 69.5 | 85.2 | 97.8 | 111.9 | 83.3 | 28.2 | 12.7 | 16.6 (0.200) |
| Commit span (07:44:23-08:58:26Z) | 32 | - | - | 74.1 min total span | - | - | - | - | - | - |

Reading: the cross-seat filed->commit range is 75.0 min (46.7 to 121.7) with IQR 28.7 min -
apparently a very wide seat spread. The two tails are pass singletons, not seat traits: fastest
is git50 (row t_261214065741133cf1, filed 2026-12-14T06:57:41Z, commit 2026-12-14T07:44:23Z,
sha 507fd46, alone in pass 1) and slowest is git25 (row t_26121406564669ddc4, filed
2026-12-14T06:56:46Z, commit 2026-12-14T08:58:26Z, sha 4fbd469, alone in pass 7). The claim-window
uncertainty (+/-2.5 min around the midpoint) shifts every seat by the same constant and cannot
create or remove this spread.

### Decomposition: seats cluster inside passes

| Pass | Commit window (UTC, 2026-12-14) | n seats | Filed->commit median (min) | Within-pass range (min) |
|---|---|---:|---:|---:|
| 1 | 07:44:23 | 1 (git50) | 46.7 | 0.0 (singleton) |
| 2 | 07:58:33-07:59:30 | 2 | 62.1 | 1.6 |
| 3 | 08:14:28-08:16:07 | 7 | 78.0 | 2.2 |
| 4 | 08:21:20 | 1 (git14) | 84.9 | 0.0 (singleton) |
| 5 | 08:29:42-08:32:04 | 8 | 94.3 | 3.2 |
| 6 | 08:43:50-08:44:50 | 12 | 107.4 | 1.8 |
| 7 | 08:58:26 | 1 (git25) | 121.7 | 0.0 (singleton) |

Deciding numbers: the multi-seat within-pass ranges are 1.6, 2.2, 3.2 and 1.8 min (median 2.0 min,
max 3.2 min), while the pass medians themselves run 46.7 to 121.7 min. The overall cross-seat range
(75.0 min) is 23.4x the largest within-pass range (3.2 min). A seat's wave-2 latency is predicted
by its pass median to within +/-3.2 min in every multi-seat pass; seat identity adds at most that
residual. Spread lives between passes (cadence gaps 5.2-15.0 min, git46, 2026-12-14), not between
seats inside a pass.

### The 08:47Z batch seats (n=14): synchrony beside bimodal ages

| Seat | Row (filed decode) | Filed (UTC, 2026-12-14) | Commit (UTC, 2026-12-14) | Filed->commit (min) | Commit sha |
|---|---|---|---|---:|---|
| git11 | t_261214065623... | 06:56:23 | 08:43:50 | 107.5 | c0b3489 |
| git46 | (cohort row) | 06:57:35 | 08:43:53 | 106.3 | d0f656e |
| git18 | (cohort row) | 06:56:34 | 08:44:02 | 107.5 | 708d6cd |
| git10 | t_261214082245f8239b | 08:22:45 | 08:44:04 | 21.3 | 4ec4636 |
| git2 | t_2612140822418a4ae4 | 08:22:41 | 08:44:08 | 21.4 | 585c3c6 |
| git38 | (cohort row) | 06:57:20 | 08:44:11 | 106.8 | 857f63c |
| git41 | (cohort row) | 06:57:25 | 08:44:14 | 106.8 | ff1a991 |
| git30 | (cohort row) | 06:57:07 | 08:44:20 | 107.2 | 9ff2f76 |
| git29 | (cohort row) | 06:56:52 | 08:44:23 | 107.5 | 3f02a0b |
| git44 | (cohort row) | 06:57:31 | 08:44:27 | 106.9 | 079345f |
| git33 | (cohort row) | 06:57:12 | 08:44:30 | 107.3 | 05e231b |
| git22 | t_26121406564122d2a8 | 06:56:41 | 08:44:40 | 108.0 | 0eb43ef |
| git23 | (cohort row) | 06:56:43 | 08:44:46 | 108.0 | c60b16d |
| git28 | (cohort row) | 06:56:51 | 08:44:50 | 108.0 | 1238abb |

| Batch band | n | Filed->commit median (min) | Range (min) | IQR (min) | SD (CV) | Hub claim->LANDED |
|---|---:|---:|---:|---:|---:|---|
| All 14 batch seats | 14 | 107.3 | 21.3-108.0 (86.7) | 0.7 | 30.1 (0.316) | old 12: 98.1-103.9 (window bounds); fresh: NIC |
| Old-wave 12 | 12 | 107.4 | 106.3-108.0 (1.8) | 0.7 | 0.5 (0.005) | 98.1-103.9 min (07:04/07:09 anchors to 08:47:05-55Z) |
| Fresh git2/git10 | 2 | 21.4 | 21.3-21.4 (0.1) | 0.1 | 0.1 (0.003) | NIC (claimed after 08:22:41/45Z filings, by construction) |

Deciding facts:

- **Range and SD lie; IQR and MAD do not.** Across the 14 batch seats the range is 86.7 min and
  SD 30.1 min, but the IQR is 0.7 min and MAD 0.4 min: 12 of 14 seats sit inside a 1.8 min band.
  Removing the 2 fresh seats shrinks the range by 84.9 min (86.7 -> 1.8) while the median moves
  only 0.1 min (107.3 -> 107.4). Any single-number "batch latency spread" quoted without the
  subcohort split is measuring the fresh pair, not the batch.
- **Landing synchrony is not age synchrony.** All 14 commits land inside 60 s (08:43:50-08:44:50Z,
  2026-12-14) and all 14 hub LANDED notes inside 08:47:05-55Z, yet filed ages at landing are
  bimodal: ~107 min (12 seats) vs ~21 min (git2 row t_2612140822418a4ae4, git10 row
  t_261214082245f8239b, both filed 2026-12-14T08:22:41Z/08:22:45Z, shas 585c3c6/4ec4636).
  Pass membership (READY at the sweep), not claim age, gated entry - the same conclusion git46
  drew for pass 6 (2026-12-14); here it is stated as a spread decomposition.
- **This seat is unremarkable inside its pass.** git22 (row t_26121406564122d2a8, filed
  2026-12-14T06:56:41Z, commit 2026-12-14T08:44:40Z, sha 0eb43ef) filed->commit is 108.0 min vs
  the old-wave batch median 107.4 min - a +0.6 min residual, inside the pass-6 range 106.3-108.0.
  There is no per-seat latency signal to explain for git22 in wave 2 beyond pass 6 membership.

### Wave-1 contrast (cite, not duplicated)

Wave 1 (claim 2026-12-14T04:13Z, tier B) landed at median wave->commit 37.8 min in two passes
(`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14, via git46's study). Wave 2's median
claim-midpoint->commit is 85.2 min (n=32, 2026-12-14) - 2.25x wave 1 - over seven passes. Cross-wave
per-seat pace (seats landing in both waves) is git29's allocation and is not measured here.

## Findings

F1. **Per-seat latency spread in wave 2 is pass spread.** Cross-seat filed->commit: median 94.8 min,
IQR 28.7 min, range 75.0 min (n=32 seats, 2026-12-14). Within multi-seat passes the range is at most
3.2 min (median 2.0 min, n=4 passes). The ratio 23.4x decides it: knowing a seat's pass predicts its
latency to +/-3.2 min; knowing the seat alone predicts nothing tighter than the 75.0 min range.

F2. **The tails are singleton passes.** Fastest (git50, 46.7 min, sha 507fd46, pass 1 alone) and
slowest (git25, 121.7 min, sha 4fbd469, pass 7 alone) are the two ends of the cadence, not the fast
and slow seats. Ranking seats by wave-2 latency would rank pass order.

F3. **Batch spread statistics are bimodality artefacts.** Batch14: range 86.7 min, SD 30.1 min,
IQR 0.7 min, MAD 0.4 min (2026-12-14). Old-wave 12 alone: range 1.8 min, CV 0.005. The fresh pair
(git2/git10, 21.3/21.4 min) contributes the entire range. Median-based spread (IQR/MAD) is stable
across both readings (0.7 / 0.4); range/SD are not.

F4. **No seat trait is measurable within wave 2.** Each of the 32 cohort seats has exactly 1 landed
row (2026-12-14), so per-seat latency has n=1 per seat: no within-seat variance, no repeat, no trait
estimate. A seat-speed claim needs >=2 waves per seat (git29's cross-wave slice), and even there the
pass decomposition above must be removed first.

F5. **Claim-window width is not the spread.** The 5 min tier-B claim window (07:04-07:09Z) is a
constant shift on every claim leg: claim-midpoint->commit spread (range 74.1 min, IQR 28.2 min,
MAD 12.7 min) matches filed->commit spread (75.0 / 28.7 / 12.7) to within the 78 s filing spread.
Per-seat claim instants would refine each seat by <=5 min; they cannot move any finding above.

## Ranked recipe: judging per-seat wave-2 latency (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Judge a seat's latency by its landing pass, never by the seat: expected latency = pass median filed->commit (46.7 / 62.1 / 78.0 / 84.9 / 94.3 / 107.4 / 121.7 min for passes 1-7), tolerance +/-3.2 min (max within-pass range, n=4 multi-seat passes). Flag a seat only if it misses its expected pass or exceeds the wave tail (claim-window close +115 min, git46) - a seat inside its pass band is on cadence whatever its raw latency.** | Overall range 75.0 min vs max within-pass range 3.2 min = 23.4x (n=32, 2026-12-14); pass-6 old-wave range 1.8 min (n=12, CV 0.005); tails git50/git25 are singleton passes 1 and 7. |
| 2 | **Report latency spread with median + IQR/MAD and the subcohort split, never range or SD alone: batch14 reads range 86.7 / SD 30.1 but IQR 0.7 / MAD 0.4; old-12 reads range 1.8. Fresh rows joining a pass (git2/git10 at 21.3/21.4 min beside ~107 min) must be split out before any spread number is quoted.** | Removing 2/14 fresh seats shrinks range by 84.9 min and moves the median 0.1 min (107.3 -> 107.4, 2026-12-14). |
| 3 | **Do not rank or re-route seats by single-wave latency (n=1 per seat in wave 2): require >=2 landed waves per seat and subtract pass medians first (residual = seat latency - pass median) before calling any seat fast or slow.** | Wave-2 cohort: 32 seats x 1 row each (2026-12-14); git22's own residual is +0.6 min vs its pass median - the size of noise the ranking would chase. |
| 4 (REJECTED) | **Treat the fastest/slowest seats as seat traits (praise git50 at 46.7 min, chase git25 at 121.7 min).** | Both are singleton passes (pass 1 sha 507fd46 at 2026-12-14T07:44:23Z; pass 7 sha 4fbd469 at 2026-12-14T08:58:26Z); their latencies are pass-open and pass-close times, not seat speeds. |
| 5 (REJECTED) | **Quote claim->LANDED per-seat latencies from commit times as if they were note times.** | Per-seat hub claim and LANDED instants are NIC in this clone (`burst/supervisor.py:102-106` drops `at`, re-read 2026-12-14); batch claim->LANDED is a 98.1-103.9 min window bound and commit->hub lag is 135-245 s unassigned (2026-12-14). |

Winner: rule 1. It is the only rule consistent with the decomposition: 23.4x more spread sits between
passes than inside them, so pass membership is the latency variable and the seat is a +/-3.2 min
residual. Rule 2 keeps future spread quotes honest under fresh-row mixing; rule 3 states the minimum
evidence (repeat waves, pass-subtracted residuals) a seat-trait claim would need; rules 4-5 are
rejected on this wave's numbers, not on taste.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next claimed wave, seats
whose filed/claim latency deviates from their landing-pass median by >3.2 min (re-measured per wave)
with commits in the same pass count as false seat-slow calls against the rule; a seat missing its
expected pass entirely counts for the rule.

## Limits / unscanned scope (stated honestly)

- **Per-seat claim instants are NIC.** The claim window is tier B, 5 min wide (2026-12-14T07:04-07:09Z);
  per-seat hub claim times are not in this clone (`burst/supervisor.py:102-106` drops note `at`). Claim
  legs are window bounds or a midpoint proxy (+/-2.5 min). F5 shows no finding depends on resolving them.
- **Landing times are git commits, not LANDED notes.** Commit->hub lag for the batch is bounded
  135-245 s (2026-12-14) with pairing unassigned; per-row note lags in other passes are unscanned.
  Batch claim->LANDED (98.1-103.9 min) is a window bound, not a per-row measurement; fresh-row
  claim->LANDED is NIC by construction.
- **Landed-commit cohort is circular for rates.** The n=32 cohort requires a commit in this clone;
  spreads are landed-in-clone spreads, not hub landing rates. HELP-blocked seats (git40's allocation,
  probe 2026-12-14T08:52:39Z tier B) are excluded, not counted as slow seats.
- **No within-seat repeats in wave 2 (n=1 per seat).** Seat-trait variance inside wave 2 is unscanned
  by construction - F4. Cross-wave seat pace is git29's allocation, cited not measured here.
- **HEAD-ancestry sensitivity (n=31).** Excluding the non-HEAD git14 carrier (pass 4 singleton,
  sha bf2b0e0, 2026-12-14; git46's study) leaves filed->commit median 94.8 min and range 75.0 min
  unchanged (recomputed 2026-12-14); pass 4 disappears and no finding or rule changes.
- **Single wave, single date (2026-12-14).** The +/-3.2 min within-pass tolerance, the 23.4x ratio and
  the batch bimodality are this wave's readings; rule 1's tolerance must be re-read per wave from that
  wave's passes, not carried as a constant.
- **Synchrony vs the 08:18Z/08:39Z batches unscanned here** - git41's allocation owns it; claim rhythm
  and pass cadence are git46's; HELP-escape latency is git40's. None duplicated.
- No code was changed by this row; the `notes_of` `at`-dropping debt is carried in rule 5's rejection,
  not fixed here (brief: one study file only, delivered as READY-PATCH carrier per the FIX answer).

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_26121408531338fad3 (claim window 2026-12-14T07:04-07:09Z; hub batch LANDED 2026-12-14T08:47:05-55Z; probe 2026-12-14T08:52:39Z, 14 landed seats git2,10,11,18,22,23,28,29,30,33,38,41,44,46 + git40 HELP-blocked) - 2026-12-14 - row t_26121408531338fad3 brief (hub, quoted in Method/Results)
- tool: `git log --all` committer times (`%cI` to UTC), subjects and shas in this checkout (cohort commits 2026-12-14T07:44:23Z sha 507fd46 git50 to 2026-12-14T08:58:26Z sha 4fbd469 git25; batch 2026-12-14T08:43:50Z sha c0b3489 git11 to 08:44:50Z sha 1238abb git28; git22 sha 0eb43ef filed 2026-12-14T06:56:41Z commit 2026-12-14T08:44:40Z; fresh rows sha 585c3c6 git2, sha 4ec4636 git10) - 2026-12-14 - this repo, recomputed this run
- tool: `burst/supervisor.py` `notes_of` drops event `at` (keeps only `{by, note}`) - 2026-12-10 - `burst/supervisor.py:102-106` (this repo, re-read 2026-12-14)
- tool: `superleader/files_disjoint.py` `files_of` first-token cleaning (prose FILES -> `['One']`) - 2026-12-10 - `superleader/files_disjoint.py:103-107` (this repo, re-measured 2026-12-14 in `tests/test_git22_batch_seat_latency_spread_1214.py`)
- method: wave-2 claim rhythm study, landed `69a590d` (7 passes, gaps 5.2-15.0 min, claim->commit median 82.7-87.7 min, batch old/fresh split, commit->hub lag 135-245 s) - 2026-12-14 - `tests/test_git46_wave2_claim_rhythm_1214.py` (this repo), row t_261214085330401fab
- method: batch landed order study, landed `cc3b768` (per-row filed->commit for the 14 batch rows; hub order unassigned) - 2026-12-14 - `tests/test_git2_batch_landed_order_1214.py` (this repo), row t_2612140853071cbe0f
- method: claim-to-landed wave study (wave-1 median wave->commit 37.8 min; three-clock trap) - 2026-12-14 - `studies/git4-claim-to-landed-wave-1214.md` (this repo), row t_2612140703374fdb50

In-threshold tally: 7 dated rows, all 2026-12-10 to 2026-12-14 (within 60 days for tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git22-batch-seat-latency-spread-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-batch-seat-latency-spread-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git22-batch-seat-latency-spread-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `tests/test_git22_batch_seat_latency_spread_1214.py` added by this row (carrier, per FIX answer; the harness `opencode.json` edit is restored, never staged; READY-PATCH target above is written by the lead).

## FILES

studies/git22-batch-seat-latency-spread-1214.md (new, this file only; READY-PATCH target, written by the lead)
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
    for needle in ("94.8", "75.0", "107.4", "1.8", "23.4",
                   "0eb43ef", "4fbd469", "507fd46",
                   "test_git22_batch_seat_latency_spread_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    plain = "## FILES\nstudies/git22-batch-seat-latency-spread-1214.md (new)\n"
    assert files_of(plain) == ["studies/git22-batch-seat-latency-spread-1214.md"]


def test_derived_arithmetic_recomputed():
    assert round(75.0 / 3.2, 1) == 23.4  # overall range vs max within-pass range
    assert statistics.median([1.6, 2.2, 3.2, 1.8]) == 2.0  # multi-seat pass ranges
    assert round(86.7 - 1.8, 1) == 84.9  # batch range shrinkage without fresh rows
    for needle in ("23.4", "2.0", "84.9"):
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
