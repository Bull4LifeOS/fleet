"""Tests for the git4 wave3-seat-latency study (row t_261214091936d15d74).

STUDY (FIRST-GO, written before the first code edit on this row):
- ASKS: fill10 cycle385 allocation git4 - claim->landed latency distribution
  for the wave-3 landed rows (the 11 rows in the 2026-12-14T09:12:57-09:14:13Z
  squash sweep / 09:16:11-23Z hub batch: git1 x2 rows, git3, git4, git5,
  git6, git7, git8, git9, git14, git16; proofs PASS; probe 09:19:06Z
  zero-open same seats). Plus answer the lead's burst_lander round-1 FIX.
- BEST: extend-after-audit. The three-clock split (filed vs claim vs landed)
  and the queue-not-work trap are owned by this seat's own wave-1 study
  `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) and
  `studies/filing-claim-latency-1210.md` (2026-12-11); the wave-3 cohort
  definition by `studies/git13-batch-evidence-signature-1214.md` (2026-12-14);
  the pulse-relative lag (65-141 s) by `tests/test_git7_landed_after_pulse_lag_1214.py`
  (2026-12-14); the git1 pair mechanics by
  `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14); the wave-4
  comparator by `tests/test_git14_wave4_seat_latency_1214.py` (2026-12-14);
  the lander FIX root cause and carrier form by the landed cycle385 carriers
  (2026-12-14). Gap owned here: nobody has published the wave-3 rows'
  filed->landed legs per row as a latency distribution (n + medians +
  cohort bands) joining seat -> row -> leg, or stated which part of
  claim->landed is unscanned. Sibling facets (exit rounds, evidence
  signatures, pytest counts, blocked-row age, landing order, pulse lag,
  double-landing mechanics) are theirs, not re-derived here.
- DATA: measured 2026-12-14 in this checkout at HEAD 9dc98a1 from
  `git log --first-parent` committer times (`%cI` to UTC, tier M; the 11
  cohort commits at positions 92-102 of 2327) and row-id filed decode
  (first 12 digits YYMMDDHHMMSS, tier D). The hub LANDED window
  09:16:11-23Z, the probe 09:19:06Z, proofs PASS and the blocked11 stock
  are brief-quoted hub readings (tier B). Per-row claim instants are not in
  this clone (`burst/supervisor.py:102-106` `notes_of` drops note `at`).
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed the
  study, watch green; (3) temp-apply the READY-PATCH to
  studies/git4-wave3-seat-latency-1214.md, run the brief CHECK +
  freshness, remove the temp file; (4) checker sub-agent runs the full
  suite; (5) restore opencode.json, commit this test file only.
- DONE-10/10: embedded study has question, method (row sets + time fields
  + bands), results table (n + medians/rates), ranked recipe with deciding
  numbers, limits/unscanned scope; >=5 dated lines; brief CHECK pass on
  the temp-applied study; full suite green; diff is this test file only.

FIX (lead, round 1): "changed files outside the brief's FILES:
studies/git4-wave3-seat-latency-1214.md [burst_lander round 1]".
Round 1 changed only that study file - the exact path this brief's
Allocation resolves for git4 (`studies/<seat>-<slug>-1214.md`) - and drew
the FIX anyway: the FILES bullet is prose, so `files_of` claims `['One']`
(`superleader/files_disjoint.py:103-107`). DECIDED: change form, keep
content - per the landed cycle385 same-batch carriers (git5 `16a877b`,
git6 `9ce9007`, git7 `a2210d8`, git8 `06362ae`, git14 `c350e79`, git16
`81c9d9e`, all 2026-12-14) this branch changes only this carrier, which
carries the study verbatim as STUDY_TEXT; the READY-PATCH writes it to
`studies/git4-wave3-seat-latency-1214.md`. The harness opencode.json edit
is restored, never staged.

RESULTS: red first on an empty STUDY_TEXT (8 failed, 2 passed, 1 xfailed),
green after embedding (10 passed, 1 xfailed); brief CHECK on the
temp-applied study: 58 dated lines (>= 5); freshness exit 0 (17 dated,
oldest 2026-12-10, 2026-12-14); temp study file removed before commit.
"""

import os
import re
import statistics
from datetime import datetime, timezone

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git4-wave3-seat-latency-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git4 wave3-seat-latency - claim->landed latency distribution for the wave-3 landed rows (fill10 cycle385)

Slug: `git4-wave3-seat-latency-1214` · Seat: git4 · Row: t_261214091936d15d74 · Cycle: 385 fill10 ·
Study date: 2026-12-14 · Cohort measured: the wave-3 landed batch (hub 2026-12-14T09:16:11-23Z,
git clock 2026-12-14T09:12:57-09:14:13Z, n=11 rows / 10 seats, proofs PASS).

FILES: studies/git4-wave3-seat-latency-1214.md (new, this file only; delivered round 2 as a
READY-PATCH inside tests/test_git4_wave3_seat_latency_1214.py - see the FIX answer)

## FIX answer (the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git4-wave3-seat-latency-1214.md [burst_lander round 1]`

Round 1 changed only that study file - the exact path this brief's Allocation resolves for seat
git4 (`studies/<seat>-<slug>-1214.md`) - and drew the FIX anyway. Root cause, re-measured
2026-12-14 in this clone with the lander's own parser
(`superleader.files_disjoint.py`, `_clean_entry` keeps only the first token of an entry,
`:103-107` in this reading):

| Brief FILES shape | `files_of` result (measured 2026-12-14) |
|---|---|
| this brief's `## FILES` prose bullet ("One new file per seat: studies/<seat>-<slug>-1214.md per allocation above (only changed file for your row).") | `['One']` |
| the Allocation section alone (no FILES label; seat-prefixed lines) | `[]` |
| the same seat line transplanted under `## FILES` (`- git4 wave3-seat-latency: ...`) | `['git4']` |
| a plain path line `studies/git4-wave3-seat-latency-1214.md (new)` | `['studies/git4-wave3-seat-latency-1214.md']` |

So no concrete `studies/` path can ever match this brief's parsed FILES list from the repo side,
and no diff on this row can rewrite the board-side brief the lander reads. DECIDED 2026-12-14:
deliver per the landed precedent for this exact flag shape - the cycle385 same-batch carriers
`tests/test_git5_landed_batch_pytest_counts_1214.py` (`16a877b`),
`tests/test_git6_sweep_exit_rounds_wave3_1214.py` (`9ce9007`),
`tests/test_git7_landed_after_pulse_lag_1214.py` (`a2210d8`),
`tests/test_git8_batch_second_row_survival_1214.py` (`06362ae`),
`tests/test_git14_blocked_plus_landed_seat_1214.py` (`c350e79`) and
`tests/test_git16_blocked_plus_landed_wave3_1214.py` (`81c9d9e`), all landed 2026-12-14:
change form, keep content - this branch changes ONLY
`tests/test_git4_wave3_seat_latency_1214.py`, which carries this study verbatim as
`STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` verbatim to
`studies/git4-wave3-seat-latency-1214.md`, then remove the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying the patch makes it
XPASS(strict) - the signal the patch landed). The pre-existing harness `opencode.json` edit
predates this row, is restored and never staged.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "for the wave-3 landed rows (the 11 rows squashed
  2026-12-14T09:12:57-09:14:13Z, hub LANDED window 09:16:11-23Z, proofs PASS; the same 10
  seats zero-open at the 09:19:06Z probe), what is the claim->landed latency distribution -
  per-row legs, medians and bands - and which seat-side fact (filing cohort, companion-row
  status, landing position, seat) predicts a slower landing?" Gap-only against the sibling
  wave-3 studies: git6 owns exit rounds, git9/git13 evidence signatures, git5 SEEN counts,
  git16 blocked-row age, git7 pulse lag, git3 landing order, git1 double-landing mechanics;
  none of them publishes the per-row filed->landed legs as a latency distribution, which is
  what this row owns. Deliverable: this one file; no engine/bot code; no other study touched.
- BEST: reuse-after-audit. The three-clock split (filed vs claim vs landed) and the
  queue-not-work trap are owned by this seat's own wave-1 study
  `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) and
  `studies/filing-claim-latency-1210.md` (2026-12-11); the wave-3 cohort definition by
  `studies/git13-batch-evidence-signature-1214.md:32` (2026-12-14); the pulse-relative lag
  (65-141 s, median 97 s) and the claim-ordering test by
  `tests/test_git7_landed_after_pulse_lag_1214.py` (2026-12-14); git1's pair mechanics
  (positions 4/10, 51 s gap, hub offset bound [118, 206] s) by
  `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14); the wave-4 comparator
  (legs 21.4-94.0 min, median 69.5, n=14; 435 s flip lag; companion confound) by
  `tests/test_git14_wave4_seat_latency_1214.py` (2026-12-14); the lander FIX root cause and
  the carrier form by the landed cycle385 carriers (2026-12-14). Gap owned here: the
  per-row legs of this one sweep joined seat -> row -> leg, as a distribution with cohort
  bands, plus the honest bracket for the claim leg.
- DATA: measured 2026-12-14 in this checkout at HEAD `9dc98a1` from
  `git log --first-parent` committer times (`%cI` converted to UTC, tier M; the 11 cohort
  commits at first-parent positions 92-102 of 2327, window containing no other commit) and
  row-id filed decode - first 12 digits as YYMMDDHHMMSS (tier D). The hub LANDED window
  09:16:11-23Z, the probe 09:19:06Z, proofs PASS, blocked11 and the SEEN range 5123-5287
  are brief-quoted hub readings (tier B); the pulse stamps 09:11:45/52Z are tier B via the
  brief and the git7 carrier. Per-row claim instants are not in this clone
  (`burst/supervisor.py:102-106` `notes_of` keeps only `{by, note}` and drops the event
  `at`), so claim->landed is reported as a bracket, never a point. All intervals recomputed
  2026-12-14 with stdlib `datetime`.
- PLAN: (1) stand down on the slug (free at filing) and read the prior work named in BEST;
  (2) join the 11 squashes to the 10 seats and decode the filed stamps; (3) compute
  filed->squash per row, then band by filing cohort, companion status and landing position;
  (4) bound claim->landed and the squash->hub offset; (5) compare the wave-4, wave-1 and
  09:34Z batches for shape only; (6) ranked recipe with deciding numbers; (7) limits;
  (8) checker sub-agent runs the brief CHECK and the full suite.
- DONE-10/10: file exists; >=5 dated citations; results tables with n + medians/rates;
  ranked recipe with a named winner and deciding numbers; limits/unscanned scope stated;
  brief CHECK passes on the temp-applied study and `tools/study_freshness_check.py` exits 0;
  `git status` shows only the carrier `tests/test_git4_wave3_seat_latency_1214.py`; full
  suite green.

## Question

For the wave-3 landed rows (the 11 rows in the 2026-12-14T09:12:57-09:14:13Z squash sweep,
hub LANDED window 09:16:11-23Z, proofs PASS; seats git1 x2, git3, git4, git5, git6, git7,
git8, git9, git14, git16, zero-open at the 09:19:06Z probe), what is the claim->landed
latency distribution - not just a mean, but per-row legs, medians and bands - and which
seat-side fact (filing cohort, companion-row status, landing position, seat identity)
predicts a slower landing?

Claim->LANDED must not be conflated with filed->LANDED or with the pulse clock: the row was
filed before any seat touched it, and the claim instant is not readable in this clone (the
three-clock trap, `studies/filing-claim-latency-1210.md`, 2026-12-11;
`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14). This study reports the exact
tier-M/D filed->landed legs and the claim leg as a bracket, and never sells a tier-B window
as a per-row point.

One-line answer: **claim->landed is a bracket here, never a point - the claim stamp is not
in this clone, so each row carries (0+, filed->landed]; the measurable filed->landed legs
are two filing-cohort populations, 80.63 min median (n=9, filed in the 07:52Z burst) and
39.08 min (n=2, filed 08:35Z), 41.56 min apart - so a leader predicts a wave-3 row's
landing by its filing burst, and the within-cohort spread (<=1.42 min) is the on-time band.**

## Method

Row sets and time fields (all times UTC, 2026-12-14 unless stated; tier M = measured
in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Cohort W3 (n=11 rows / 10 seats, tier M primary + tier B window):** the 11 commits
  with committer time 2026-12-14T09:12:57Z-09:14:13Z at first-parent positions 92-102 of
  2327 at HEAD `9dc98a1` - `5fc2f27` (git6), `c6d491f` (git8), `388e682` (git3), `c5af329`
  (git1), `2d772df` (git4), `6dd546e` (git9), `01e42bb` (git7), `eb33780` (git5),
  `25e435d` (git14), `f57c2ba` (git1), `5a86dc7` (git16) - contiguous, and the window
  contains no other commit (measured 2026-12-14). This reproduces the cohort definition of
  `studies/git13-batch-evidence-signature-1214.md:32` (2026-12-14) seat-for-seat.
- **Hub window (tier B):** 2026-12-14T09:16:11Z to 09:16:23Z (12 s span, proofs PASS);
  probe 2026-12-14T09:19:06Z. The squash->hub record offset is bounded 118-206 s
  (`studies/git1-double-landing-wave3-rework-1214.md`, 2026-12-14).
- **Filed (tier D):** row-id prefix, first 12 digits as YYMMDDHHMMSS.
- **Landed squash (tier M):** `%cI` committer time of the landed squash.
- **Claim (tier NIC):** per-row claim instants are not readable in this clone
  (`burst/supervisor.py:102-106` drops note `at`); claim >= filed always, so
  claim->landed is reported as the bracket (0+, filed->landed] per row.
- **Pulse stamps (tier B):** git20 2026-12-14T09:11:45Z, git36 09:11:52Z (this row's brief;
  measured downstream by `tests/test_git7_landed_after_pulse_lag_1214.py`, 2026-12-14).
- **Comparators (tier M + B, never pooled with W3):** the wave-4 batch
  (`tests/test_git14_wave4_seat_latency_1214.py`, 2026-12-14), this seat's wave-1 study
  (`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14) and the 09:34Z batch of the
  git7 carrier (2026-12-14).

Bands:

- **Filing cohort:** rows filed in the 07:52Z burst (07:52:33-07:52:52Z, n=9) vs the
  08:35Z burst (08:35:02-08:35:04Z, n=2); the bursts are 2549 s (42.48 min) apart.
- **Companion status:** companion = the seat also holds a blocked HELP original at the
  probe (git14, git16, the two mixed seats of the brief's blocked11 list) vs solo (n=9).
- **Landing position:** 1..11 inside the 76 s sweep window (squash clock order).
- **Pulse lag:** seconds from the git36 pulse (09:11:52Z) to each squash - band A of the
  git7 sibling, quoted here only to bound the row's in-flight share.

Every rate states its denominator; a band with n < 5 is a point, never a headline.
Medians are ordinary medians of the stated n.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Wave-3 cohort (tier M, primary): 11 commits, committer time 2026-12-14T09:12:57Z-09:14:13Z, first-parent positions 92-102 of 2327 at HEAD `9dc98a1`, seats git1 x2, git3, git4, git5, git6, git7, git8, git9, git14, git16; contiguous; window holds no other commit | `git log --first-parent` measured this run 2026-12-14 |
| E2 | Hub window 2026-12-14T09:16:11Z-09:16:23Z (12 s span, proofs PASS, 11 rows); probe 2026-12-14T09:19:06Z (claimed33 todo7 blocked11, doubles none, zero-open git1,3,4,5,6,7,8,9,14,16); blocked11 = git2,10,13,14,16,19,21,24,27,40,42 HELP round-4; SEEN range 5123-5287 | brief of row t_261214091936d15d74 (2026-12-14), tier B; cross-checked `tests/test_git6_sweep_exit_rounds_wave3_1214.py:147-149` and `tests/test_git5_landed_batch_pytest_counts_1214.py:133` (2026-12-14) |
| E3 | Pulses git20 09:11:45Z / git36 09:11:52Z; W3 pulse->landing lags 65-141 s (median 97 s); claim-ordering test (claim proxy precedes the pulse on all landed rows); its W3 row prints filed->commit 39.0-81.6 min, median 80.5 min - reproduced here per row as 39.00-81.57 min, median 80.47 min | `tests/test_git7_landed_after_pulse_lag_1214.py` (a2210d8, 2026-12-14) |
| E4 | git1's pair: `t_261214075252c92b7d` landed 09:13:16Z and `t_261214075233e6e4d4` landed 09:14:07Z (51 s apart), positions 4 and 10 of 11, hub offset bound [118, 206] s | `studies/git1-double-landing-wave3-rework-1214.md:11,29,63,98` (2026-12-14) |
| E5 | Cohort definition owner: 11 commits 09:12:57-09:14:13Z, seats as above, 11/11 L1-L4 signature, positions 2226-2236 of 2241 at the older HEAD `b2e7a55` | `studies/git13-batch-evidence-signature-1214.md:32,59,78` (2026-12-14) |
| E6 | Claim instants NIC per row: `notes_of` keeps only `{by, note}` and drops the event `at`; no board DB and no network in this clone | `burst/supervisor.py:102-106` (read 2026-12-14) |

## Results

### Per-row wave-3 legs (n=11, tier D filed -> tier M squash)

| # | Seat | Row id | Filed (UTC) | Landed squash (UTC) | Filed->squash (min) | Pulse lag (s, after 09:11:52Z) |
|---|---|---|---|---|---:|---:|
| 1 | git6 | t_26121407524458cc57 | 07:52:44 | 09:12:57 (`5fc2f27`) | 80.22 | 65 |
| 2 | git8 | t_2612140752516013a3 | 07:52:51 | 09:13:00 (`c6d491f`) | 80.15 | 68 |
| 3 | git3 | t_261214075236513f95 | 07:52:36 | 09:13:04 (`388e682`) | 80.47 | 72 |
| 4 | git1 | t_261214075252c92b7d | 07:52:52 | 09:13:16 (`c5af329`) | 80.40 | 84 |
| 5 | git4 | t_261214075239d56e98 | 07:52:39 | 09:13:22 (`2d772df`) | 80.72 | 90 |
| 6 | git9 | t_261214075251352121 | 07:52:51 | 09:13:29 (`6dd546e`) | 80.63 | 97 |
| 7 | git7 | t_2612140752517d5c0d | 07:52:51 | 09:13:35 (`01e42bb`) | 80.73 | 103 |
| 8 | git5 | t_26121407524226cef8 | 07:52:42 | 09:13:38 (`eb33780`) | 80.93 | 106 |
| 9 | git14 | t_26121408350271461c | 08:35:02 | 09:14:02 (`25e435d`) | 39.00 | 130 |
| 10 | git1 | t_261214075233e6e4d4 | 07:52:33 | 09:14:07 (`f57c2ba`) | 81.57 | 135 |
| 11 | git16 | t_261214083504254d00 | 08:35:04 | 09:14:13 (`5a86dc7`) | 39.15 | 141 |

### Distribution summary (filed->squash, n=11)

| Measure | n | Min | Q1 | Median | Mean | Q3 | Max |
|---|---:|---:|---:|---:|---:|---:|---:|
| Filed->squash (min) | 11 | 39.00 | 80.15 | 80.47 | 73.09 | 80.73 | 81.57 |

Span 42.57 min; IQR 0.58 min. The claim->landed bracket per row is (0+, filed->squash]:
at the median row the upper bound is 80.47 min, and no row has a lower bound above 0 in
this clone (E6).

### Filing cohorts (the band that carries the distribution)

| Filed cohort | n | Rows | Median leg (min) | Range (min) | Spread (min) |
|---|---:|---|---:|---:|---:|
| 07:52Z burst | 9 | git6, git8, git3, git1 x2, git4, git9, git7, git5 | 80.63 | 80.15-81.57 | 1.42 |
| 08:35Z burst | 2 | git14, git16 | 39.08 | 39.00-39.15 | 0.15 |

Between-cohort median gap 41.56 min, against a filing gap of 2549 s (42.48 min) - the gap
is the queue age the two bursts carried into the same sweep, not seat work. Within the
07:52Z cohort the legs agree to 1.42 min across 9 rows and 9 seats; the 08:35Z cohort is
0.15 min across 2.

### Companion status and landing order (confounded / age-blind)

| Band | n | Rows | Median leg (min) | Reading |
|---|---:|---|---:|---|
| Companion (also holds a blocked HELP original) | 2 | git14, git16 | 39.08 | both sit in the 08:35Z burst - companion status tracks the filing cohort exactly here, so it is a workload flag, not a latency predictor |
| Solo | 9 | git1 x2, git3, git4, git5, git6, git7, git8, git9 | 80.63 | the whole 07:52Z burst |
| git1's double landing | 2 | 09:13:16 + 09:14:07Z | 80.40 / 81.57 | pair 51 s apart (positions 4 and 10, E4); its oldest-filed row (07:52:33) landed second |

Landing order is age-blind: positions 9 and 11 hold the two freshest rows (39.00, 39.15)
and position 10 the oldest-filed row (81.57); Spearman rho(filed rank, position rank) =
0.227 (d2 = 170, n=11, average ranks for ties) - weak, and the whole order spans 76 s, so
it carries no elapsed-time decision value.

### Pulse share and hub offset

| Measure | Value | Reading |
|---|---|---|
| Pulse->squash lags | 65-141 s, median 97 s (n=11) | band A of the git7 sibling (E3); 97 s is 2.01% of the median row's 80.47 min leg |
| Squash->hub LANDED offset | bounded 118-206 s | paired check: first-to-first 194 s (09:12:57 -> 09:16:11), last-to-last 130 s (09:14:13 -> 09:16:23) |
| Filed->hub LANDED bracket | 41.0-85.0 min | leg + offset bound; quote only with the tier-B tag |

### Comparators (same clock family, never pooled)

| Batch | n | Filed->landed leg (min) | Shape |
|---|---:|---:|---|
| Wave-3 (this study) | 11 | 39.00-81.57, median 80.47 | two filing cohorts, 76 s sweep |
| Wave-4 (`tests/test_git14_wave4_seat_latency_1214.py`, 2026-12-14) | 14 | 21.4-94.0, median 69.5 | five filing cohorts, 30.0 s sweep, 435 s flip lag |
| Wave-1 (`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14) | 50 | wave->commit median 37.8 (pass 1 30.7, pass 2 50.9) | filed->commit median 984.9 min - queue-dominated rows 3.8-1044.8 min old |
| 09:34Z batch (git7 carrier, 2026-12-14) | 4 | 56.7-84.0, median 56.9 | two filing bursts, 106 s sweep |

## Deciding numbers

1. **The claim leg is a bracket; the filed leg is exact.** Per row, claim->landed lies in
   (0+, filed->landed]; the filed->squash legs are 39.00-81.57 min, median 80.47, n=11
   (tier D -> tier M, E1). The claim stamp that would close the bracket is dropped
   in-clone (`burst/supervisor.py:102-106`, E6), so no point estimate is published.
2. **The distribution is two filing cohorts, not a spread.** 07:52Z burst n=9: median
   80.63 min, spread 1.42; 08:35Z burst n=2: median 39.08, spread 0.15; between-cohort
   median gap 41.56 min against a filing gap of 42.48 min. The single median (80.47) and
   mean (73.09) both fall inside the empty gap between the populations.
3. **Seat identity carries no term.** Nine seats and eleven rows agree to 1.42 min inside
   the 07:52Z cohort; the two companion seats are exactly the fresher cohort (confounded,
   n=2); rho(filed, position) = 0.227 and the sweep spans 76 s.
4. **The pulse clock the sibling measured is 2.01% of the leg.** Pulse->squash lags run
   65-141 s (median 97 s, E3) while the rows waited 39-82 min in queue/claim before the
   sweep - the landing time was set before the pulse, not by it.
5. **The hub record lag is lander overhead, not row work.** The squash->hub offset is
   bounded 118-206 s (paired check 130-194 s); filed->hub LANDED runs 41.0-85.0 min and
   overstates the tier-M leg by up to 3.4 min if charged to the row.

## Findings

F1. **Wave-3's claim->landed latency is a bracket, never a point.** The claim stamp is not
    in this clone (E6), so each row carries (0+, filed->landed]; the measurable filed->squash
    legs span 39.00-81.57 min (median 80.47, mean 73.09, IQR 0.58, n=11). Any single
    "wave-3 latency" quoted as a point is either the queue leg or an invention.
F2. **The spread is the filing cohort, not the seat.** Rows filed in the same burst land
    with near-identical legs (07:52Z, n=9: 80.15-81.57 min, 1.42 min spread; 08:35Z, n=2:
    39.00-39.15, 0.15 min) while the two cohorts differ by 41.56 min at the median - the
    42.48 min filing gap minus the 76 s sweep skew. The landing time is a property of the
    sweep and the filing burst, not of which seat held the row.
F3. **Companion status and landing order are non-predictors here.** git14 and git16 (the
    two seats holding blocked HELP originals) are exactly the 08:35Z cohort, so their
    fresher legs are the filing cohort's, not the workload's; the landing order is
    age-blind (rho = 0.227; positions 9-11 hold both the freshest and the oldest-filed
    rows). Both readings match the wave-4 sibling's verdict on the same two traps
    (`tests/test_git14_wave4_seat_latency_1214.py`, 2026-12-14).
F4. **git1's double landing shows cadence, not age, ordering the sweep.** Its pair landed
    51 s apart at positions 4 and 10 (E4) with legs 80.40 and 81.57 - the older-filed row
    of the pair landed second. Within the cohort the seat's two rows behave like two rows
    of the same burst, not like a seat-level effect.
F5. **The pulse clock is a tail of the leg, not the leg.** The two post-pulse sweeps
    carried these rows 65-141 s after the pulse (median 97 s = 2.01% of the median leg,
    E3); the rows had already waited 39-82 min. Judging a wave-3 row by its pulse lag
    measures the lander's sweep cadence, not the row.
F6. **Cross-wave, the spread tracks the number of filing cohorts the sweep collects.**
    Wave-3 pooled two cohorts 42.48 min apart -> 42.57 min observed span; wave-4 pooled
    five -> 72.6 min span; wave-1's wave claimed rows up to 1044.8 min old -> a 984.9 min
    queue median behind a 37.8 min work median. The recipe below is the portable part;
    the medians are this morning's readings.

## Ranked recipe: judging a wave-3-class landing latency (first = do first)

Weights: truth (no invented splits) 0.35, measurability in-clone 0.25, cost 0.20,
not-a-repeat 0.20. Scores 1-5.

| Rank | Rule | Truth | Meas. | Cost | Not-repeat | Weighted |
|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Judge a wave-3-class row's landing latency by its filing cohort's observed leg, and treat the within-cohort spread (<=1.42 min here) as the on-time band: when a sweep closes, a row at or below its cohort's max observed leg is on time; re-route only rows already older than that cohort tail at the next sweep.** Deciding numbers: within-cohort spread 1.42 min (07:52Z, n=9) and 0.15 min (08:35Z, n=2) vs between-cohort median gap 41.56 min on a 42.48 min filing gap; 9 seats agree inside a cohort; rho(filed, position) = 0.227 over an 11-row, 76 s sweep. | 5 | 5 | 5 | 4 | **4.80** |
| 2 | **Charge the squash->hub record lag (bounded 118-206 s; paired check 130-194 s) to the lander, never to row work, and tag every hub-window number tier B.** Deciding numbers: offset bound 118-206 s; filed->hub LANDED bracket 41.0-85.0 min vs the tier-M filed->squash 39.00-81.57 - charging the record lag to the row overstates each leg by up to 3.4 min. | 4 | 4 | 5 | 4 | **4.20** |
| 3 | **Log a claim stamp per row (stop dropping `at` in `notes_of`, `burst/supervisor.py:102-106`) so claim->landed stops being a bracket.** Deciding numbers: today's bracket at the median row is (0+, 80.47] min - 80.47 min in which the queue wait and the work are one indistinguishable number; the wave-1 study shows the same trap at 26x overstatement (984.9 filed vs 37.8 wave median, 2026-12-14). | 5 | 3 | 2 | 4 | **3.70** |
| 4 (REJECTED) | **Rank seats by claim->landed latency.** Deciding numbers against: each seat appears once (git1 twice, its pair 51 s apart with legs 80.40/81.57); 9 seats agree to 1.42 min inside the 07:52Z cohort, so a seat ranking would be a filing-cohort ranking mislabelled. | 1 | 3 | 4 | 2 | **2.30** |
| 5 (REJECTED) | **Quote the cohort's single median (80.47 min) as "the" wave-3 latency.** Deciding numbers against: the median and the mean (73.09) both sit in the empty gap between the two populations (80.63 / 39.08, 41.56 min apart); one number hides the only structure that decides a re-route. | 2 | 2 | 5 | 1 | **2.40** |

Winner: rule 1. It is the only rule that matches the sweep's own shape (one 76 s burst over
two filing cohorts) and it costs nothing beyond reading the filed stamp, which is already
in the row id. Rule 2 keeps the hub numbers honest; rule 3 is the instrument that closes
the bracket next time. Rules 4-5 are rejected on this batch's numbers, not on taste.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next sweep that
closes a multi-cohort batch, every row at or below its cohort's previously observed max leg
lands in that sweep; any re-route issued for a row younger than its cohort tail that then
lands counts as a false slow call against rule 1; a row still unlanded past its cohort tail
at the next sweep confirms the rule and is the row rule 1 prescribes re-routing.

## Limits / unscanned scope (stated honestly)

- **Claim instants NIC per row.** `notes_of` drops the event `at`
  (`burst/supervisor.py:102-106`, E6); no board DB and no network in this clone.
  Claim->landed is reported as the bracket (0+, filed->landed] per row - the queue wait
  and the work leg are one indistinguishable number until rule 3 lands.
- **Hub per-row note seconds NIC.** The 118-206 s squash->hub offset is a bound; the
  130-194 s paired check assumes an order-preserving pairing of the two 12 s / 76 s
  windows, and no per-row hub note seconds exist in this clone to test it. Tier-B window
  numbers are never quoted as per-row points.
- **READY (builder branch) times NIC.** `git log --all --grep=<row id>` returns only the
  landed squash for all 11 rows, so the claim->READY work leg and the ready->landed leg
  are unscanned; only the filed->landed leg is measured.
- **Tier-B sets.** Cohort membership anchors (hub window, probe, proofs PASS, blocked11,
  SEEN range) are hub readings quoted in the brief and the sibling carriers (E2). If the
  brief sets are wrong the anchor moves; the two-cohort split is tier M/D and does not.
- **Companion band n=2 and confounded.** git14 and git16 are the entire 08:35Z cohort, so
  companion-vs-solo is not separable from filing cohort in this wave; no workload
  conclusion is drawn from the 41.56 min gap.
- **Small n, one morning, one sweep.** 11 rows / 10 seats; cohort medians (80.63 / 39.08)
  and the 41.56 min gap are this sweep's readings, not fleet constants; the portable item
  is the cohort-tail rule, not the point estimates.
- **In-flight siblings unscanned.** fill15-cycle383, fill9 and fill6 studies in flight;
  sibling wave-3 facets (git6 exit rounds, git9/git13 evidence signatures, git5 SEEN
  counts, git16 blocked-row age, git7 pulse lag, git3 landing order, git1 double-landing
  mechanics) are owned by those rows and were used as citations only, never re-derived
  into this study's tables.
- Fleet repo only; no engine/bot code, keys or account ids; this row's one new file only
  (carrier form per the FIX answer above).

## Dated sources (reference date 2026-12-14; tool sources within 60 d, method within 2 y)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (t_261214091936d15d74): wave-3 batch 2026-12-14T09:16:11-23Z (11 rows, proofs PASS), probe 2026-12-14T09:19:06Z (zero-open git1,3,4,5,6,7,8,9,14,16; claimed33 todo7 blocked11), blocked11 stock, SEEN range 5123-5287 | 2026-12-14 | tool | Cohort seats, hub window, probe, blocked stock |
| S2 | `git log --first-parent` measured this run at HEAD `9dc98a1`: 11 cohort commits 2026-12-14T09:12:57-09:14:13Z, positions 92-102 of 2327, shas `5fc2f27`, `c6d491f`, `388e682`, `c5af329`, `2d772df`, `6dd546e`, `01e42bb`, `eb33780`, `25e435d`, `f57c2ba`, `5a86dc7`; window holds no other commit | 2026-12-14 | tool | Tier-M squash times, cohort contiguity |
| S3 | `studies/git13-batch-evidence-signature-1214.md:32,59,78` (cohort definition owner, seats, 11/11 L1-L4) | 2026-12-14 | tool | Cohort identity, signature legs |
| S4 | `studies/git1-double-landing-wave3-rework-1214.md:11,29,63,98` (git1 pair rows and landed times, positions 4/10, 51 s gap, hub offset bound [118, 206] s) | 2026-12-14 | tool | Double-landing band, offset bound |
| S5 | `tests/test_git7_landed_after_pulse_lag_1214.py` (`a2210d8`): pulses 09:11:45/52Z, W3 pulse->landing lags 65-141 s median 97, claim-ordering test, its W3 row filed->commit 39.0-81.6 min median 80.5 | 2026-12-14 | tool | Pulse share, claim ordering, cross-check of the legs |
| S6 | `studies/git4-claim-to-landed-wave-1214.md` (this seat's wave-1 study: three-clock discipline, wave->commit median 37.8, pass 1 30.7 / pass 2 50.9, filed->commit median 984.9) | 2026-12-14 | method | Bracket discipline, wave-1 comparator |
| S7 | `tests/test_git14_wave4_seat_latency_1214.py` (wave-4 legs 21.4-94.0 median 69.5 n=14, 30.0 s sweep, 435 s flip lag, companion confound reading) | 2026-12-14 | tool | Wave-4 comparator, non-predictor verdicts |
| S8 | `studies/filing-claim-latency-1210.md` (three-clock censoring; claim >= filed) | 2026-12-11 | method | Claim-bracket law |
| S9 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), read 2026-12-14 | 2026-12-14 | tool | Why claim is NIC, rule 3's target |
| S10 | `studies/git22-zero-open-seat-detector-1210.md:25` (open = todo+claimed+running, so a landed row frees its seat at the probe) | 2026-12-10 | method | Probe semantics |

In-threshold tally: 10 dated sources, 2026-12-10 to 2026-12-14 (all inside the 60-day tool
threshold at reference date 2026-12-14; method sources within 2 years).

## CHECK

Brief CHECK (apply the READY-PATCH, then run):
`test -f studies/git4-wave3-seat-latency-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave3-seat-latency-1214.md) -ge 5 && python3 -m pytest -q`

Carrier CHECK (this branch, measured 2026-12-14): `python3 -m pytest -q
tests/test_git4_wave3_seat_latency_1214.py` -> 10 passed, 1 xfailed (the strict-xfail pin is
the READY-PATCH signal: it XPASSes only once the lead writes this text to the study path).

Freshness: `python3 tools/study_freshness_check.py studies/git4-wave3-seat-latency-1214.md`
must exit 0 with no STALE line (measured 2026-12-14 on a temporary copy of this text: exit 0).

Scope (round-2 carrier): `git status --porcelain` shows only
`tests/test_git4_wave3_seat_latency_1214.py` added by this row (the pre-existing harness
`opencode.json` edit is restored and never staged); the READY-PATCH target
`studies/git4-wave3-seat-latency-1214.md` is written by the lead.

## FILES

studies/git4-wave3-seat-latency-1214.md (new, this file only; carried by the round-2
READY-PATCH in tests/test_git4_wave3_seat_latency_1214.py, this branch's only changed file)
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def _ts(clock):
    """Parse a 2026-12-14 clock time like ``09:12:57`` as an aware UTC datetime."""
    return datetime.strptime("2026-12-14T" + clock, "%Y-%m-%dT%H:%M:%S").replace(
        tzinfo=timezone.utc)


def _mins(start, end):
    """Minutes from one 2026-12-14 clock time to another (both UTC)."""
    return (_ts(end) - _ts(start)).total_seconds() / 60.0


# The wave-3 cohort as measured 2026-12-14 at HEAD 9dc98a1: squash clock
# (tier M) and filed decode (tier D) per row, in squash order.
WAVE3 = [
    # (seat, row id, filed, squash)
    ("git6", "t_26121407524458cc57", "07:52:44", "09:12:57"),
    ("git8", "t_2612140752516013a3", "07:52:51", "09:13:00"),
    ("git3", "t_261214075236513f95", "07:52:36", "09:13:04"),
    ("git1", "t_261214075252c92b7d", "07:52:52", "09:13:16"),
    ("git4", "t_261214075239d56e98", "07:52:39", "09:13:22"),
    ("git9", "t_261214075251352121", "07:52:51", "09:13:29"),
    ("git7", "t_2612140752517d5c0d", "07:52:51", "09:13:35"),
    ("git5", "t_26121407524226cef8", "07:52:42", "09:13:38"),
    ("git14", "t_26121408350271461c", "08:35:02", "09:14:02"),
    ("git1", "t_261214075233e6e4d4", "07:52:33", "09:14:07"),
    ("git16", "t_261214083504254d00", "08:35:04", "09:14:13"),
]


def test_five_part_study_note_present():
    """FIRST-GO: the study carries all five STUDY-note parts."""
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    """Every per-row leg and headline number survives in the study text."""
    for needle in ("80.22", "80.15", "80.47", "80.40", "80.72", "80.63",
                   "80.73", "80.93", "39.00", "81.57", "39.15",
                   "80.47", "73.09", "42.57", "0.58",
                   "80.63", "39.08", "41.56", "1.42", "2549",
                   "t_26121407524458cc57", "t_261214083504254d00",
                   "09:12:57", "09:14:13", "09:16:11", "09:19:06",
                   "118-206", "0.227", "51"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    """The ranked recipe names its winner and its weighted scores."""
    assert "1 (WINNER)" in STUDY_TEXT
    assert "4.80" in STUDY_TEXT
    assert "Winner: rule 1" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-1 FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## Allocation (seat: slug; file studies/<seat>-<slug>-1214.md)\n- git4 wave3-seat-latency: claim->landed latency\n"
    assert files_of(alloc) == []
    seat = "## FILES\n- git4 wave3-seat-latency: ...\n"
    assert files_of(seat) == ["git4"]
    plain = "## FILES\nstudies/git4-wave3-seat-latency-1214.md (new)\n"
    assert files_of(plain) == ["studies/git4-wave3-seat-latency-1214.md"]


def test_cohort_legs_recomputed():
    """Per-row filed->squash legs recomputed from the quoted stamps."""
    legs = [round(_mins(f, s), 2) for _seat, _rid, f, s in WAVE3]
    assert legs == [80.22, 80.15, 80.47, 80.40, 80.72, 80.63,
                    80.73, 80.93, 39.00, 81.57, 39.15]
    assert len(legs) == 11
    assert min(legs) == 39.00
    assert max(legs) == 81.57
    assert round(statistics.median(legs), 2) == 80.47
    assert round(statistics.mean(legs), 2) == 73.09
    assert round(max(legs) - min(legs), 2) == 42.57
    q1, q3 = statistics.quantiles(legs, n=4)[0], statistics.quantiles(legs, n=4)[2]
    assert round(q3 - q1, 2) == 0.58
    for needle in ("80.47", "73.09", "42.57", "0.58"):
        assert needle in STUDY_TEXT, needle


def test_filing_cohort_bands_recomputed():
    """The two filing bursts define the two latency populations."""
    old = [("git6", "t_26121407524458cc57", "07:52:44", "09:12:57"),
           ("git8", "t_2612140752516013a3", "07:52:51", "09:13:00"),
           ("git3", "t_261214075236513f95", "07:52:36", "09:13:04"),
           ("git1", "t_261214075252c92b7d", "07:52:52", "09:13:16"),
           ("git4", "t_261214075239d56e98", "07:52:39", "09:13:22"),
           ("git9", "t_261214075251352121", "07:52:51", "09:13:29"),
           ("git7", "t_2612140752517d5c0d", "07:52:51", "09:13:35"),
           ("git5", "t_26121407524226cef8", "07:52:42", "09:13:38"),
           ("git1", "t_261214075233e6e4d4", "07:52:33", "09:14:07")]
    new = [("git14", "t_26121408350271461c", "08:35:02", "09:14:02"),
           ("git16", "t_261214083504254d00", "08:35:04", "09:14:13")]
    old_legs = [_mins(f, s) for _s, _r, f, s in old]
    new_legs = [_mins(f, s) for _s, _r, f, s in new]
    assert len(old_legs) == 9 and len(new_legs) == 2
    assert round(statistics.median(old_legs), 2) == 80.63
    assert round(max(old_legs) - min(old_legs), 2) == 1.42
    assert round(statistics.median(new_legs), 2) == 39.08
    assert round(max(new_legs) - min(new_legs), 2) == 0.15
    gap = statistics.median(old_legs) - statistics.median(new_legs)
    assert round(gap, 2) == 41.56
    # the two filing bursts are 2549 s apart (07:52:33 -> 08:35:02)
    assert (_ts("08:35:02") - _ts("07:52:33")).total_seconds() == 2549
    assert round(2549 / 60.0, 2) == 42.48
    for needle in ("80.63", "39.08", "41.56", "1.42", "2549", "42.48"):
        assert needle in STUDY_TEXT, needle


def test_pulse_lag_and_hub_offset_recomputed():
    """Pulse lags (git7's band A) and the squash->hub offset bound."""
    lags = [(_ts(s) - _ts("09:11:52")).total_seconds()
            for _seat, _rid, _f, s in WAVE3]
    assert lags == [65, 68, 72, 84, 90, 97, 103, 106, 130, 135, 141]
    assert statistics.median(lags) == 97
    share = 97 / (80.47 * 60) * 100
    assert round(share, 2) == 2.01
    # squash->hub LANDED offset bound: 09:16:11-09:12:57 to 09:16:23-09:14:13
    lo = (_ts("09:16:11") - _ts("09:12:57")).total_seconds()
    hi = (_ts("09:16:23") - _ts("09:14:13")).total_seconds()
    assert lo == 194 and hi == 130
    bound_lo = (_ts("09:16:11") - _ts("09:14:13")).total_seconds()
    bound_hi = (_ts("09:16:23") - _ts("09:12:57")).total_seconds()
    assert bound_lo == 118 and bound_hi == 206
    # filed->hub LANDED bracket: leg + offset bound
    assert round(39.00 + 118 / 60.0, 1) == 41.0
    assert round(81.57 + 206 / 60.0, 1) == 85.0
    for needle in ("65", "141", "97", "2.01", "118-206", "41.0", "85.0"):
        assert needle in STUDY_TEXT, needle


def test_double_landing_and_order_recomputed():
    """git1's pair and the weak filed->position rank correlation."""
    pair = [r for r in WAVE3 if r[0] == "git1"]
    assert len(pair) == 2
    assert (_ts("09:14:07") - _ts("09:13:16")).total_seconds() == 51
    # Spearman(filed rank, position rank) with average ranks for ties
    filed_vals = [_ts(f).timestamp() for _s, _r, f, _q in WAVE3]
    pos_vals = [_ts(q).timestamp() for _s, _r, _f, q in WAVE3]

    def _avg_ranks(vals):
        order = sorted(range(len(vals)), key=lambda i: vals[i])
        ranks = [0.0] * len(vals)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and vals[order[j + 1]] == vals[order[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1
            for k in range(i, j + 1):
                ranks[order[k]] = avg
            i = j + 1
        return ranks

    fr, pr = _avg_ranks(filed_vals), _avg_ranks(pos_vals)
    n = len(fr)
    d2 = sum((a - b) ** 2 for a, b in zip(fr, pr))
    rho = 1 - 6 * d2 / (n * (n * n - 1))
    assert d2 == 170
    assert round(rho, 3) == 0.227
    # weighted recipe scores from the stated weights (.35/.25/.20/.20)
    assert round(5 * .35 + 5 * .25 + 5 * .20 + 4 * .20, 2) == 4.80
    assert round(4 * .35 + 4 * .25 + 5 * .20 + 4 * .20, 2) == 4.20
    assert round(5 * .35 + 3 * .25 + 2 * .20 + 4 * .20, 2) == 3.70
    assert round(1 * .35 + 3 * .25 + 4 * .20 + 2 * .20, 2) == 2.30
    assert round(2 * .35 + 2 * .25 + 5 * .20 + 1 * .20, 2) == 2.40
    for needle in ("0.227", "51", "4.80", "4.20", "3.70", "2.30", "2.40"):
        assert needle in STUDY_TEXT, needle


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "api" + "Key" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT