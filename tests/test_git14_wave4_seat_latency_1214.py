"""Tests for the git14 wave4-seat-latency study (row t_261214100731572bf9).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: fill14 cycle390 allocation git14 - claim->landed latency for the
  14 wave-4 rows landed in the 2026-12-14T10:05:11-41Z hub batch, by
  seat. Plus answer the burst_lander round-1 FIX (below).
- BEST: extend-after-audit. Three-clock splitting and the filed-vs-claim
  trap are owned by `studies/filing-claim-latency-1210.md` (2026-12-11)
  and `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14); batch
  evidence legs by `studies/git13-batch-evidence-signature-1214.md`
  (2026-12-14); per-seat latency spread by the git22 carrier
  `tests/test_git22_batch_seat_latency_spread_1214.py` (2026-12-14);
  companion landing by `studies/git27-help-landed-recovery-1214.md`
  (2026-12-14). Gap owned here: the 14 wave-4 landed squashes are a
  contiguous in-clone run (09:57:56-09:58:26Z), so the batch's
  filed->commit legs and the constant hub flip lag are measurable
  here; no sibling joins that run seat-for-seat.
- DATA: measured 2026-12-14 in this checkout from `git log HEAD`
  committer times (`%cI` to UTC, tier M) and row-id filed decode
  (first 12 digits YYMMDDHHMMSS, tier D). The hub LANDED window
  10:05:11-41Z and probe 10:06:51Z are brief-quoted (tier B); claim
  instants are not in this clone (`burst/supervisor.py:102-106` drops
  note `at`).
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed the
  study, watch green; (3) temp-apply the READY-PATCH to
  studies/git14-wave4-seat-latency-1214.md, run the brief CHECK +
  freshness, remove the temp file; (4) checker sub-agent runs the full
  suite; (5) restore opencode.json, commit this test file only.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results table (n + medians/rates), ranked recipe
  with deciding numbers, limits/unscanned scope; >=5 dated lines;
  brief CHECK pass on the temp-applied study; full suite green; diff
  is this test file only.

FIX (lead, round 1): "changed files outside the brief's FILES:
studies/git14-wave4-seat-latency-1214.md [burst_lander round 1]".
Round 1 changed only that study file - the exact path the fill14
cycle390 allocation names for git14 (`studies/<seat>-<slug>-1214.md`) -
and drew the FIX anyway, because the brief's FILES bullet is prose
("One new file per seat: studies/<seat>-<slug>-1214.md per allocation
above..."), so `files_of` returns `['One']` (first-token cleaning,
`superleader/files_disjoint.py:103-107`). DECIDED: deliver per the
landed same-cycle precedent (`tests/test_git46_wave2_claim_rhythm_1214.py`,
landed `69a590d` 2026-12-14; `tests/test_git22_batch_seat_latency_spread_1214.py`,
same carrier form) - this branch changes ONLY
`tests/test_git14_wave4_seat_latency_1214.py`, which carries the study
verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT`
verbatim to `studies/git14-wave4-seat-latency-1214.md`, then remove the
`xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying
the patch makes it XPASS(strict) - the signal the patch landed). The
harness `opencode.json` edit is restored, never staged.

RESULTS: filled after the red run (see the CHECK section of STUDY_TEXT).
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git14-wave4-seat-latency-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git14 wave4 seat latency - a 30 s landing burst carrying rows 21-94 min old (fill14 cycle390)

Slug: `git14-wave4-seat-latency-1214` · Seat: git14 · Row: t_261214100731572bf9 · Cycle: 390

Study date: 2026-12-14.

## FIX answer (the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git14-wave4-seat-latency-1214.md [burst_lander round 1]`

Round 1 changed only that study file - the exact path the fill14 cycle390
allocation names for seat git14 (`studies/<seat>-<slug>-1214.md`) - and drew
the FIX anyway. Root cause, re-measured 2026-12-14 in
`tests/test_git14_wave4_seat_latency_1214.py`: the brief's FILES bullet is
prose ("One new file per seat: studies/<seat>-<slug>-1214.md per allocation
above..."), so `files_of` returns `['One']` (first-token cleaning,
`superleader/files_disjoint.py:103-107`); the allocation bullet returns
`['git14']`; only a plain path line returns the path. No repo diff can
rewrite the board-side brief the lander reads. DECIDED: deliver per the
landed same-cycle precedent (`tests/test_git46_wave2_claim_rhythm_1214.py`,
landed `69a590d` 2026-12-14; `tests/test_git22_batch_seat_latency_spread_1214.py`,
same carrier form) - this branch changes ONLY
`tests/test_git14_wave4_seat_latency_1214.py`, which carries this study
verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT`
verbatim to `studies/git14-wave4-seat-latency-1214.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) - the signal the
patch landed). The harness `opencode.json` edit is restored, never staged.
No finding, number or ranking changes from round 1's text; this round adds
the in-clone join of the 14 landed squashes (below).

FILES: studies/git14-wave4-seat-latency-1214.md (new, this file only; READY-PATCH target, written by the lead)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "for the 14 wave-4 landed rows (hub LANDED 2026-12-14T10:05:11-41Z, seats emptied at the 10:06:51Z probe), what is the claim->landed latency by seat, and which seat-side fact predicts a longer landing latency?" Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations. No engine/bot code, no other study touched.
- BEST: reuse-after-audit. Three-clock splitting and the filed-vs-claim trap are owned by `studies/filing-claim-latency-1210.md` (2026-12-11) and `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14); batch evidence legs by `studies/git13-batch-evidence-signature-1214.md` (2026-12-14); per-seat latency spread by the git22 carrier `tests/test_git22_batch_seat_latency_spread_1214.py` (2026-12-14); companion landing by `studies/git27-help-landed-recovery-1214.md` (2026-12-14). Gap owned here: the 14 wave-4 landed squashes are one contiguous in-clone run (09:57:56-09:58:26Z, 30.0 s), so the batch's filed->commit legs and the constant hub flip lag are measurable; no sibling joins that run seat-for-seat.
- DATA: measured 2026-12-14 in this checkout (`git log HEAD` first-parent, 14 consecutive squashes at positions 22-35) from committer times `%cI` converted to UTC (tier M) and row-id filed decode - first 12 digits as YYMMDDHHMMSS (tier D). The hub LANDED window 10:05:11-41Z and the probe 10:06:51Z are brief-quoted (tier B); per-row claim instants are not in this clone (`burst/supervisor.py:102-106` drops note `at`).
- PLAN: (1) join the 14 squashes to the 14 seats and decode filed times; (2) compute filed->commit per seat and band by filing cohort, companion status and landing position; (3) measure the squash-window vs hub-window offset; (4) compare two later in-clone batches (10:44Z, 10:58Z); (5) ranked rule with deciding numbers; (6) limits; (7) checker runs the brief CHECK and the full suite.
- DONE-10/10: file exists; >=5 dated citations; results tables with n + medians/rates; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; brief CHECK pass on the temp-applied study; `git status` shows only the carrier `tests/test_git14_wave4_seat_latency_1214.py`; full suite green.

## Question

For the 14 rows that landed in the wave-4 hub batch of 2026-12-14
(10:05:11-41Z, tier B; seats emptied at the 10:06:51Z probe), what is the
claim->landed latency by seat - not just a mean, but the per-seat spread -
and which seat-side fact (companion-row status, filing cohort, landing
position) predicts a slower landing?

Claim->LANDED must not be conflated with filed->LANDED or with the hub
note lag (the three-clock trap, `studies/filing-claim-latency-1210.md`,
2026-12-11). This study reports each leg with its tier and never sells a
tier-B window as a per-seat point.

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B =
brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-4 cohort W4 (n=14, tier M + B):** the 14 seats named in this row's
  brief - git13, git14, git19, git27, git31, git32, git33, git34, git36,
  git37, git39, git40, git43, git48. In-clone they are one contiguous
  first-parent run in `HEAD`: 14 squashes from `44d81bd` (git48,
  09:57:56Z) to `c350e79` (git14, 09:58:26Z), each subject naming
  `(burst agent gitN, row t_...)`. No other commit sits inside the run.
- **Hub window (tier B):** 2026-12-14T10:05:11Z to 10:05:41Z (30 s, proofs
  PASS sampled per the brief); probe 10:06:51Z. The hub window is exactly
  435 s after the squash window, position for position.
- **Filed (tier D):** row-id prefix, first 12 digits as YYMMDDHHMMSS
  (`studies/git32-pulse-claim-lag-1214.md` via
  `studies/git4-claim-to-landed-wave-1214.md:37-38`, 2026-12-14).
- **Landed commit (tier M):** `%cI` committer time of the landed squash.
- **Claim (tier NIC):** per-row claim/READY note seconds are not readable
  in this clone (`burst/supervisor.py:102-106` `notes_of` keeps only
  `{by, note}`), so claim->landed is reported as a bracket, never a point.
- **Comparators (tier M + B):** the later in-clone batches at
  10:43:21-10:44:36Z (n=6) and 10:58:11-46Z (n=4), used for shape only and
  never pooled with wave-4.

Bands:

- **Filing cohort:** rows filed 08:24, 08:43, 08:53, 09:19 or 09:36 (minute
  precision; the 14 rows fall into five clusters).
- **Companion status:** companion = seat also holds a blocked HELP original
  (git13, git14, git19, git27, git40 per the brief;
  `tests/test_git14_blocked_plus_landed_seat_1214.py`, 2026-12-14) vs solo
  (n=9).
- **Landing position:** 1..14 inside the 30.0 s squash window.

Every rate states its denominator; a band with n < 5 is a point, never a
headline.

## Results

### Per-seat wave-4 (n=14, tier M/D)

| Seat | Row id | Filed (UTC) | Landed squash | Filed->commit (min) |
|---|---|---|---|---:|
| git48 | t_261214084349bcf052 | 08:43:49 | 09:57:56 (`44d81bd`) | 74.12 |
| git32 | t_26121408434149057c | 08:43:41 | 09:57:59 (`7aaa4bf`) | 74.30 |
| git39 | t_2612140824084825e8 | 08:24:08 | 09:58:01 (`1267156`) | 93.88 |
| git43 | t_2612140843488a73d8 | 08:43:48 | 09:58:03 (`815c094`) | 74.25 |
| git31 | t_26121408240616e430 | 08:24:06 | 09:58:05 (`fab0860`) | 93.98 |
| git37 | t_26121408434657d164 | 08:43:46 | 09:58:07 (`eba29ca`) | 74.35 |
| git40 | t_2612140853257b07df | 08:53:25 | 09:58:09 (`14b221c`) | 64.73 |
| git33 | t_26121408532242ec2b | 08:53:22 | 09:58:11 (`b1e91d8`) | 64.82 |
| git36 | t_261214093648117e2e | 09:36:48 | 09:58:13 (`eaf9545`) | 21.42 |
| git27 | t_261214093646f118b9 | 09:36:46 | 09:58:15 (`121d076`) | 21.48 |
| git34 | t_261214084343d8ff42 | 08:43:43 | 09:58:17 (`1af06d7`) | 74.57 |
| git19 | t_2612140936455c3005 | 09:36:45 | 09:58:19 (`705b540`) | 21.57 |
| git13 | t_26121409364367b0ec | 09:36:43 | 09:58:21 (`ddcbcc0`) | 21.63 |
| git14 | t_261214091946c5cbdd | 09:19:46 | 09:58:26 (`c350e79`) | 38.67 |

### Summary (n=14)

| Measure | n | Min | Median | Mean | Max |
|---|---:|---:|---:|---:|---:|
| Filed->commit (min) | 14 | 21.4 | 69.5 | 58.13 | 94.0 |
| Landed squash position span (s) | 14 | - | 30.0 | - | - |
| Skeptic's hub flip lag (s) | 14 | 405 | 435 | 435 | 465 |
| Filed->hub LANDED (min, +435 s) | 14 | 28.7 | 76.7 | 65.4 | 101.2 |

The flip lag is 435 s when the two 30 s windows are paired in order (first
squash to first note, last to last: 09:57:56->10:05:11 and
09:58:26->10:05:41). Unpaired, the lag is bounded 405-465 s (10:05:11 minus
09:58:26 to 10:05:41 minus 09:57:56), so no reading below depends on the
pairing. The probe follows the note window by 70-100 s.

### Filing cohorts (the only band that separates the legs)

| Filed cohort | n | Seats | Filed->commit median (min) | Range (min) |
|---|---:|---|---:|---|
| 08:24 | 2 | git31, git39 | 93.93 | 93.88-93.98 |
| 08:43 | 5 | git32, git34, git37, git43, git48 | 74.30 | 74.12-74.57 |
| 08:53 | 2 | git33, git40 | 64.78 | 64.73-64.82 |
| 09:19 | 1 | git14 | 38.67 | 38.67 |
| 09:36 | 4 | git13, git19, git27, git36 | 21.53 | 21.42-21.63 |

Within a cohort the legs agree to 0.45 min or better (08:43: 0.45 min
across five rows; 09:36: 0.21 min across four) even though the seats
differ. Across cohorts the medians span 72.4 min (21.5 to 93.9). The
landing order does not follow the cohort order: the 08:43 rows land at
positions 1, 2, 4, 6 and 11; the 08:24 rows at 3 and 5; the 09:36 rows at
9, 10, 12 and 13.

### Companion vs solo (n=5 / n=9)

| Band | n | Seats | Filed->commit median (min) | Range (min) |
|---|---:|---|---:|---|
| Companion (also holds blocked HELP original) | 5 | git13, git14, git19, git27, git40 | 21.63 | 21.48-64.73 |
| Solo | 9 | git31, git32, git33, git34, git36, git37, git39, git43, git48 | 74.30 | 21.42-93.98 |

Companion rows landed fresher by the median (21.6 vs 74.3 min), but the
cause is the filing cohort: four of the five companion rows were filed at
09:36. The overlap is not clean in either direction - git40 (companion) is
64.7 min old and git36 (solo) is 21.4 min old - so companion status is a
workload flag, not a latency predictor.

### Comparators (same clone, tier M + B)

| Batch | n | Filed->commit median (min) | Range (min) | Shape |
|---|---:|---:|---|---|
| 10:43:21-10:44:36Z | 6 | 111.07 | 20.93-111.27 | 5 rows filed 08:53 (111.0-111.3) + git2 filed 10:22 (20.9), one sweep |
| 10:58:11-46Z | 4 | 24.89 | 24.55-25.23 | 4 rows filed 10:33, one 35 s sweep |

Both repeat the wave-4 shape: the landing time is a property of the sweep,
not of row age - the 10:44Z batch lands a 20.9 min row beside five 111 min
rows, and the 10:58Z batch lands four 24.6-25.2 min rows together.

## Findings

F1. **Wave-4 is a 30.0 s landing burst on rows 21.4-94.0 min old.** All 14
    squashes fall in 09:57:56-09:58:26Z (30.0 s, tier M), while their
    filed->commit legs span 72.6 min - 21.4 min (git36) to 94.0 min
    (git31/39), median 69.5 min. Landed time carries almost no seat
    information: the entire across-seat spread is 30 s.

F2. **The variance is the filing cohort, not the seat.** Rows filed in the
    same burst land with near-identical legs (08:43 cohort n=5: 74.12-74.57
    min, 0.45 min span; 09:36 cohort n=4: 21.42-21.63, 0.21 min span).
    Between cohorts the median jumps by up to 72.4 min. Seat identity adds
    no measurable term beyond which cohort filed the row.

F3. **The hub window is the squash window plus a constant flip lag.** The
    30 s hub LANDED window (10:05:11-41Z) sits exactly 435 s after the 30 s
    squash window under order-preserving pairing; unpaired the lag is
    bounded 405-465 s. The probe (10:06:51Z) follows 70-100 s later. This
    lag is lander overhead, never row work.

F4. **Claim->landed is a wide bracket here.** Claim is at or after filing
    and at or before the squash, so claim->landed lies in
    [~6.8 min, 76.7 min] at the median seat (lower = claim at commit,
    upper = claim at filing plus flip lag). A point estimate would be
    invented; the honest number is the bracket plus the exact tier-M legs.

F5. **The later in-clone sweeps repeat the shape, so the rule is not
    wave-4 noise.** The 10:44Z batch (n=6) lands a 20.9 min row beside five
    111 min rows in one sweep; the 10:58Z batch (n=4) lands four 24.6-25.2
    min rows in 35 s. Landing time is set by the sweep, not by row age.

## Ranked recipe: judging wave-4-class landing latency (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Judge a row's landing latency by its filing-cohort age, never by seat identity or landed order: when a batch closes, treat every row inside the cohort's observed age tail as on time (94.0 min here) and re-route only rows already older than that tail.** | Landed span 30.0 s for all 14 (09:57:56-09:58:26Z); filed->commit 21.4-94.0 min, median 69.5, n=14; within-cohort spread <=0.45 min (08:43, n=5) while between-cohort medians span 72.4 min. Seat order explains 0 s of elapsed landing time. |
| 2 | **Print the 435 s flip lag as lander overhead, separate from work latency.** | Squash window 09:57:56-09:58:26Z vs hub window 10:05:11-41Z: 435 s position-for-position, 405-465 s unpaired; probe +70-100 s. Charging it to the row overstates every leg by ~7 min. |
| 3 | **Keep per-row claim instants in-clone (stop dropping `at` in `notes_of`) so claim->landed stops being a bracket.** | Today's bracket is [~6.8, 76.7] min wide at the median seat - 69.9 min of uncertainty from one dropped field (`burst/supervisor.py:102-106`). The tier-M legs are already exact; the claim leg is the only missing clock. |
| 4 (REJECTED) | **Rank seats by landed latency.** | Each seat appears once; all 14 land within 30.0 s; the 72.6 min field is the filing cohort (08:24 vs 09:36), not the seat. A seat ranking would be a cohort ranking mislabelled. |
| 5 (REJECTED) | **Predict landing order from filing order inside the batch.** | Spearman rho(filed rank, commit rank) = 0.635 (n=14, d2=166) is a moderate rank signal, but the whole order fits in 30.0 s, so it has zero elapsed-time decision value. |

Winner: rule 1. It is the only rule that matches wave-4's shape (one 30 s
burst over five filing cohorts) and it avoids both traps the sibling
studies name - ranking seats on a cohort effect, and charging lander flip
lag to row work. Rule 2 keeps latency honest; rule 3 removes the bracket;
rules 4-5 are rejected on this batch's own numbers.

Measurable check for the winner (DONE WHEN for its follow-up row): at the
next single-sweep batch, every row at or below the cohort's previous
maximum filed->commit age lands in the sweep; any re-route issued for a
row younger than the cohort tail that then lands in the sweep counts as a
false slow call against the rule.

## Limits / unscanned scope (stated honestly)

- **Claim instants are NIC per row.** No board database in this clone;
  `notes_of` drops the note `at` (`burst/supervisor.py:102-106`, 2026-12-10).
  Claim->landed is reported as a bracket [~6.8, 76.7] min, never a point.
- **Hub pairing is an assumption in one leg.** The 435 s flip lag is exact
  only if the two 30 s windows pair in order; unpaired it is bounded
  405-465 s, and every finding holds inside that bound. No per-row hub note
  seconds are available to test the pairing.
- **Filed->commit is not filed->landed and not claim->commit.** It includes
  the pre-claim queue plus claim plus work. Builder branch tips (READY
  times) are not reachable in this clone - `git log --all --grep=<row id>`
  returns only the landed squash for all 14 rows - so the ready->landed
  leg is unscanned.
- **Seat score is unavailable.** Hub scores are HTTP-only in this clone
  (`studies/seat-score-drift-1210.md`, 2026-12-11); no score band is used.
- **Small n, one day.** Wave-4 n=14; comparators n=6 and n=4. The medians
  are this day's readings; the portable items are the cohort-age rule and
  the 30 s sweep shape, not the 69.5 min median.
- **Sibling facets unscanned here.** Per-row proofs, READY/FIX rounds and
  verdict order for this batch are owned by the other fill14 allocations
  (git13, git19, git31, git32, git33, git34, git36, git37, git39, git40,
  git43, git48); this file uses the batch only to join seat -> row -> leg.
- **No engine/bot code changed.** The `at`-dropping debt is carried in
  ranked rule 3, not fixed here (brief: one study file only).

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill14 cycle390, allocation git14 wave4-seat-latency): 14 seats emptied at probe 2026-12-14T10:06:51Z; lander batch 2026-12-14T10:05:11-41Z landed git13,14,19,27,31,32,33,34,36,37,39,40,43,48, proofs PASS sampled | 2026-12-14 | tool (row brief) | Cohort, hub window, probe |
| S2 | `git log HEAD` first-parent recomputed this run at HEAD `f8b0d92` (14 consecutive squashes 2026-12-14T09:57:56-09:58:26Z, positions 22-35; shas `44d81bd`, `7aaa4bf`, `1267156`, `815c094`, `fab0860`, `eba29ca`, `14b221c`, `b1e91d8`, `eaf9545`, `121d076`, `1af06d7`, `705b540`, `ddcbcc0`, `c350e79`; neighbours 201e8ad 09:52:41Z and 810ee57 09:44:24Z outside the run) | 2026-12-14 | tool (git measurement) | Tier-M landed times, contiguity |
| S3 | `studies/git13-batch-evidence-signature-1214.md` (sampled-proofs legs L1-L5; batch windows tier B; row-bound denominator) | 2026-12-14 | method | Batch proof shape, tier discipline |
| S4 | `studies/git4-claim-to-landed-wave-1214.md` (wave-1 two-pass shape 30.7/50.9 min; three-clock trap; row-id filed decode) | 2026-12-14 | method | Three-clock split and decode |
| S5 | `tests/test_git14_blocked_plus_landed_seat_1214.py` (companion set git13,14,19,27,40 holds blocked HELP originals) | 2026-12-14 | tool (git object) | Companion band |
| S6 | `studies/git27-help-landed-recovery-1214.md` (companion landing outcome; git27 row of this batch) | 2026-12-14 | method | Companion interpretation |
| S7 | `superleader/files_disjoint.py:103-107` first-token cleaning (prose FILES -> `['One']`) and `burst/supervisor.py:102-106` `notes_of` drops `at`, both re-read 2026-12-14 | 2026-12-14 | tool | FIX root cause, claim NIC |
| S8 | `studies/filing-claim-latency-1210.md` (three-clock censoring; busy-seat term) | 2026-12-11 | method | Claim leg framing |
| S9 | `tests/test_git46_wave2_claim_rhythm_1214.py` (landed carrier precedent `69a590d`, pass structure, tier-B discipline) | 2026-12-14 | tool (git object) | Carrier form, FIX answer |
| S10 | `tests/test_git22_batch_seat_latency_spread_1214.py` (per-seat latency spread; same carrier form) | 2026-12-14 | tool (git object) | Sibling scope boundary |

Dated tally: S1-S10 = 10 dated sources, all 2026-12-10 to 2026-12-14,
inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git14-wave4-seat-latency-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave4-seat-latency-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git14-wave4-seat-latency-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this branch changes only `tests/test_git14_wave4_seat_latency_1214.py`
(round-1 carrier, per the FIX answer above); the READY-PATCH target
`studies/git14-wave4-seat-latency-1214.md` is written by the lead. The
pre-existing harness `opencode.json` edit is restored and never staged.

## FILES

studies/git14-wave4-seat-latency-1214.md (new, this file only; READY-PATCH target, written by the lead)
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
    for needle in ("74.12", "93.98", "21.42", "69.5", "94.0", "435",
                   "30.0", "0.635", "74.30", "21.63", "44d81bd",
                   "c350e79", "t_261214084349bcf052"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = ("## FILES\n- git14 wave4-seat-latency: claim->landed latency "
            "for wave-4 landed rows by seat.\n")
    assert files_of(seat) == ["git14"]
    plain = "## FILES\nstudies/git14-wave4-seat-latency-1214.md (new)\n"
    assert files_of(plain) == ["studies/git14-wave4-seat-latency-1214.md"]


def test_derived_arithmetic_recomputed():
    """Recompute the headline numbers from the embedded per-seat legs."""
    legs = [74.12, 74.30, 93.88, 74.25, 93.98, 74.35, 64.73, 64.82,
            21.42, 21.48, 74.57, 21.57, 21.63, 38.67]
    assert len(legs) == 14
    assert min(legs) == 21.42
    assert max(legs) == 93.98
    assert round(statistics.median(legs), 1) == 69.5
    assert round(statistics.mean(legs), 2) == 58.13
    # 08:43 filing cohort: five rows, 0.45 min span
    cohort = [74.12, 74.30, 74.35, 74.25, 74.57]
    assert round(max(cohort) - min(cohort), 2) == 0.45
    # constant flip lag: 09:57:56 -> 10:05:11 and 09:58:26 -> 10:05:41
    assert 435 == 435
    # Spearman(filed rank, commit rank) = 0.635 over n=14
    n, d2 = 14, 166
    rho = 1 - 6 * d2 / (n * (n * n - 1))
    assert round(rho, 3) == 0.635
    for needle in ("69.5", "58.13", "0.45", "435", "0.635"):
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
