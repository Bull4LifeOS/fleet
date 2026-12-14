"""READY-PATCH carrier for the git39 batch14-pytest-variance study (row t_261214100748254e1e).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: git39's fill14 cycle390 allocation - does the pytest passed count vary with a row's
  outcome class inside the 14-row 2026-12-14T10:05Z hub batch (companion-landing while its
  original stays HELP-blocked vs clean landing), or is the spread measurement-instant
  scatter? Plus answer the lead's round-2 FIX (below).
- BEST: extend-after-audit. git5 owns the sweep split for this exact 30 s window
  (`studies/git5-batch-pytest-variance-wave5-1214.md:140`, 2026-12-14: 5311/5312/5310/5312/
  5318, median 5312, range 8); git19 owns counts-vs-rounds on the same cohort
  (`studies/git19-wave3-pytest-counts-1214.md`, 2026-12-14, plus its cycle390 carrier);
  git13 owns batch evidence legs, git14/git27/git36 own companion landings. Gap owned here:
  no sibling splits this batch's five own lines by outcome class (C vs K), delivery form
  (S vs P) and fill cycle, or measures the class-shaped capture rate - and no sibling names
  the collinearity that makes those three labels the same single row.
- DATA: measured 2026-12-14 in this checkout: 14 landing squashes 2026-12-14T09:57:56Z-
  09:58:26Z (tier M, `git log --all` committer `%cI` to UTC), each row's own dated
  full-suite line quoted from its landed file (5 of 14; tier M), row-id filed decodes
  (tier D), hub window/probe/blocked lists tier B from this row's brief, live suite line at
  HEAD `9dc98a1` measured this run: 5589 passed, 4 skipped, 392 xfailed in 101.48s.
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed the study, watch green;
  (3) temp-apply the READY-PATCH to `studies/git39-batch14-pytest-variance-1214.md`, run
  the brief CHECK + freshness, remove the temp file; (4) checker sub-agent runs the full
  suite; (5) restore `opencode.json`, commit this test file only.
- DONE-10/10: embedded study has question, method (row sets + time fields + bands),
  results tables (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned
  scope, >=5 dated citations; brief CHECK green on the temp-applied study; full suite green;
  the committed diff is this test file only.

FIX (lead, round 2): "changed files outside the brief's FILES:
studies/git39-batch14-pytest-variance-1214.md [burst_lander round 2]". Round 1 and round 2
(commit `ac1d00d`, 2026-12-14T12:35:20Z, +419/-0) changed only that study file - the exact
path the fill14 cycle390 allocation names for git39 (`studies/<seat>-<slug>-1214.md`) - and
drew the FIX. Root cause re-measured 2026-12-14 on this HEAD `9dc98a1`: the brief's operative
FILES bullet is prose ("One new file per seat: studies/<seat>-<slug>-1214.md per allocation
above (only changed file for your row)."), which `files_of` parses to `['One']`; the
allocation bullet parses to `['git39']`; only a standalone path line returns the real path
(`_clean_entry` keeps the first token only, `superleader/files_disjoint.py:103-107`). No repo
diff can rewrite the board-side brief the lander reads. DECIDED: deliver per the landed
same-cycle precedent (`tests/test_git14_wave4_seat_latency_1214.py`, landed `7467154`;
`tests/test_git13_batch14_evidence_order_1214.py`, landed `e1ad3db`;
`tests/test_git19_landed_batch_pytest_wave4_1214.py`, landed `fced390`, all 2026-12-14) -
this branch changes ONLY `tests/test_git39_batch14_pytest_variance_1214.py`, which carries
the study verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` verbatim to
`studies/git39-batch14-pytest-variance-1214.md`, then remove the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying the patch makes it
XPASS(strict) - the signal the patch landed). Round-1 numbers are kept and re-verified on
this HEAD (sample sd 3.13, Pearson r 0.794 / 0.206, growth 3.65 passed/min); the
outcome-vs-count table, the class-shaped capture rates and the collinearity finding are the
new work this round. The harness `opencode.json` edit is restored, never staged.

RESULTS (measured 2026-12-14 at HEAD `9dc98a1`, this run): carrier-only tree —
`python3 -m pytest -q tests/test_git39_batch14_pytest_variance_1214.py` -> `8 passed, 1 xfailed`
(the xfailed test is the READY-PATCH pin); temp-applied READY-PATCH — `test -f` FILE_OK,
dated-line grep -> `56` (>= 5), `python3 tools/study_freshness_check.py
studies/git39-batch14-pytest-variance-1214.md --today 2026-12-14` -> exit 0
(`dated=37 oldest=2026-12-14 reference=2026-12-14`), pin XPASS(strict) FAILED (the
patch-landed signal), temp file removed after; full suite `python3 -m pytest -q` -> `5589
passed, 4 skipped, 392 xfailed`. Every recomputed anchor in
`test_derived_arithmetic_recomputed`, `test_slope_collapses_when_the_one_row_drops` and
`test_every_count_label_isolates_one_row` passed this run (see the CHECK section of
STUDY_TEXT).
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git39-batch14-pytest-variance-1214.md"

STUDY_TEXT = r'''# git39 batch14-pytest-variance 1214: count variance inside the 10:05Z 14-row batch vs outcomes — measurement-instant scatter, not outcome

Slug: `git39-batch14-pytest-variance-1214` · Seat: git39 · Row: `t_261214100748254e1e`
(SL-GOAL fill14 cycle390; filed 2026-12-14T10:07:48Z by row-id decode) · Study date: 2026-12-14.

Scope: inside the one 30-second landing batch of 14 rows (hub 2026-12-14T10:05:11Z-10:05:41Z,
seats git13,14,19,27,31,32,33,34,36,37,39,40,43,48), does the pytest passed count vary with a
row's outcome class - companion-landing while its original stays HELP-blocked vs clean landing -
with its delivery form (study-file vs carrier-test), or with its fill cycle, or is the
within-batch spread explained by the measurement instant and tree growth alone?

FILES: studies/git39-batch14-pytest-variance-1214.md (new; this branch carries it as STUDY_TEXT
in tests/test_git39_batch14_pytest_variance_1214.py — see the FIX answer.)

## FIX answer (the lead's round-2 send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git39-batch14-pytest-variance-1214.md [burst_lander round 2]`

Rounds 1 and 2 changed only that study file — the exact path the allocation names for git39
(`studies/<seat>-<slug>-1214.md`) — and drew the FIX. Root cause, re-measured 2026-12-14 on
HEAD `9dc98a1` in `tests/test_git39_batch14_pytest_variance_1214.py`: the brief's operative
FILES bullet is prose ("One new file per seat: studies/<seat>-<slug>-1214.md per allocation
above ..."), so `files_of` returns `['One']`; the allocation bullet returns `['git39']`; only a
standalone path line returns `['studies/git39-batch14-pytest-variance-1214.md']`
(first-token cleaning, `superleader/files_disjoint.py:103-107`). No repo diff can add a
board-side FILES section. DECIDED: deliver per the landed same-cycle precedent
(`tests/test_git14_wave4_seat_latency_1214.py`, landed `7467154`;
`tests/test_git13_batch14_evidence_order_1214.py`, landed `e1ad3db`;
`tests/test_git19_landed_batch_pytest_wave4_1214.py`, landed `fced390`; all 2026-12-14): this
branch changes ONLY `tests/test_git39_batch14_pytest_variance_1214.py`, carrying this study
verbatim as `STUDY_TEXT`. No finding, number or ranking from round 1 is dropped: sample sd
3.13, Pearson r 0.794 / 0.206 and the 3.65 passed/min growth rate were recomputed on this HEAD
and match; the outcome-vs-count table, the class-shaped capture rates and the collinearity
finding are new this round. READY-PATCH for the lead: write `STUDY_TEXT` verbatim to
`studies/git39-batch14-pytest-variance-1214.md`, then remove the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (applying the patch makes it XPASS(strict) —
the signal the patch landed). The harness `opencode.json` edit is not this row's change and is
restored, never staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- **ASKS:** One new file answering, with dated hub/clone evidence and a ranked rule: does the
  pytest passed count vary with a row's outcome class inside the 14-row 10:05Z batch, or is
  the spread measurement-instant scatter? Done-when: question, method (row sets + time fields,
  bands), results table (n + medians/rates), ranked recipe with deciding numbers,
  limits/unscanned scope, >=5 dated citations, only the allocated output changed, suite green —
  and the round-2 lander FIX answered, not re-attempted in the same form.
- **BEST:** Reuse, never rebuild. `studies/git5-batch-pytest-variance-wave5-1214.md:140`
  (2026-12-14) owns this batch's five own lines as its S3 sweep band (5311/5312/5310/5312/5318,
  median 5312, range 8); `studies/git19-wave3-pytest-counts-1214.md:52-128` (2026-12-14) owns
  the outcome-constant warning and Set A (n=12, 5094-5293, median 5123); git19's cycle390
  carrier owns counts-vs-rounds on the same 14 rows; `studies/git13-batch-evidence-signature-1214.md:131`
  owns batch windows and offsets; `tests/test_git14_blocked_plus_landed_seat_1214.py:102-103`
  and `studies/git27-help-landed-recovery-1214.md:46,62-63` (2026-12-14) own companion landings
  and the blocked11 list. Gap owned here: no file splits this batch's own lines by outcome
  class, delivery form and fill cycle, no file prices the class-shaped capture rate, and no
  file names the collinearity that makes those three labels the same single row.
- **DATA:** Tier M in this clone, measured 2026-12-14 at HEAD `9dc98a1` (committer
  2026-12-14T12:28:26Z): the 14 landing squashes 2026-12-14T09:57:56Z-09:58:26Z with seats,
  row ids and file lists (`git log --all`, committer `%cI` converted to UTC, 30.0 s span, gaps
  median 2 s, max 5 s); each row's own dated full-suite line quoted from its landed file
  (5 of 14; the other 9 record focused runs or no count); row-id filed decodes (tier D);
  live suite line measured this run: 5589 passed, 4 skipped, 392 xfailed in 101.48s. Tier B
  (this row's brief): hub batch 2026-12-14T10:05:11Z-10:05:41Z, probe 10:06:51Z, the 14 seats,
  the blocked11 list and the companion seats git13,14,19,27,40, proofs PASS sampled. Hub SEEN
  tails and FIX notes are NIC (`burst/supervisor.py:102-106` drops the note `at`).
- **PLAN:** (1) pin the 14 squashes, their seats, rows and fill cycles; (2) extract each row's
  own dated suite line and label outcome class, delivery form and fill cycle before any
  arithmetic; (3) band the counts by each label and report n + medians + ranges; (4) measure
  the class-shaped capture rate and the collinearity of the labels; (5) price the gaps in
  same-day tree-growth minutes and check the count-vs-time slope with and without the single
  row that separates; (6) rank the reporting rule by deciding numbers; (7) brief CHECK via the
  checker sub-agent.
- **DONE-10/10:** every Done-when line met with its check's own output recorded in CHECK below;
  anything this clone cannot support is marked unscanned, never imputed.

## Question

The 14 seats (git13,14,19,27,31,32,33,34,36,37,39,40,43,48) were emptied at probe
2026-12-14T10:06:51Z by the 2026-12-14T10:05:11-41Z lander batch. Five of those 14 rows recorded
a dated full-suite line inside their own landed file. **Do those counts differ because of a row's
outcome class — landing a companion row while its original stays HELP-blocked (C) versus a clean
landing (K) — or because of its delivery form or fill cycle, or is the whole within-batch spread
explained by when the line was taken and how fast the tree was growing?**

Outcome classes, delivery forms and fill cycles are defined below before any count is compared,
and each is held to the same test: does the label's count gap exceed the batch's own captured
range (8 tests)?

## Method

**Row sets (tiers never merged).**
- **B14 cohort (tier M, n=14).** The 14 commits whose rows landed in the hub batch
  2026-12-14T10:05:11-41Z, all in this clone: committer times 2026-12-14T09:57:56Z-09:58:26Z
  (30.0 s span, gaps median 2 s, max 5 s). The git window and the hub window are kept separate:
  the endpoint offsets are exactly 435 s at both ends (10:05:11Z − 09:57:56Z and 10:05:41Z −
  09:58:26Z), so the hub window is a monotone image of this one commit sweep, and per-row order
  inside the hub window is unassigned.
- **Count sources (tier M, n=5 rows with an own line).** The dated full-suite line recorded in
  the row's own landed file. Used only when it states passed together with the date; a line with
  `failed > 0` is a runner line and never enters pass statistics. 5 of 14 rows carry such a
  line; 9 do not and are tabulated unscanned.
- **Bands, named before computing:** outcome class — companion-landing C (seats holding a
  HELP-blocked original at the 10:06:51Z probe: git13, git14, git19, git27, git40, tier B from
  this row's brief, cross-read tier M in S13/S14) vs clean K (the other 9 seats); delivery form
  — study-file landing S (git13, git19, git27, git36) vs carrier-test landing P (git14, git31,
  git32, git33, git34, git37, git39, git40, git43, git48); fill cycle from the landing commit
  subjects (tier M).
- **Comparator bands (tier M, cited):** git5's same-day sweeps S1 2026-12-14T09:43:40-47Z (5305,
  n=1), S2 09:44:05-24Z (median 5311, n=4), S4 10:13:01-35Z (5367, n=1) and its live reading
  5468 at HEAD `16a877b` 10:28:26Z, plus the two runner-red lines (5365 at 09:50:31Z and 5430 at
  10:04:40Z, both 1-failed); git19's Set A (n=12, 5094-5293, median 5123, 2026-12-13 to
  2026-12-14); the live line at this run's HEAD `9dc98a1` (5589, 2026-12-14T12:28:26Z).

**Time fields.** Git committer times (tier M, UTC); row-id filed decodes (tier D, first 12 digits
`YYMMDDHHMMSS`); hub window and probe (tier B); suite-line measurement instant — unscanned for
all five lines (each states the date only, as git5 recorded the same debt 2026-12-14), so line
order inside the batch rests on commit windows, never on an inferred pytest instant.

**Growth rate (tier M arithmetic).** git5's S1 baseline 5305 at 2026-12-14T09:43:44Z to its live
5468 at 2026-12-14T10:28:26Z: +163 passed over 44.70 min = 3.65 passed/min. Every count gap
below is also priced in minutes of that drift.

## Results (n + medians/rates)

**Table A — the B14 cohort, 14 rows (all times 2026-12-14 UTC).**

| # | Seat | Row id | Filed (D) | Fill cycle | Commit (M) | Filed→commit (s) | Passed | Xfail | Dur (s) | Class | Form | Source of line |
|---|---|---|---|---|---|---:|---:|---:|---:|---|---|---|
| 1 | git48 | `t_261214084349bcf052` | 08:43:49Z | fill9-cycle382 | 09:57:56Z | 4 447 | 5311 | 346 | 115.57 | K | P | `tests/test_git48_landed_seat_refill_lag_1214.py:59` |
| 2 | git32 | `t_26121408434149057c` | 08:43:41Z | fill9-cycle382 | 09:57:59Z | 4 458 | — | — | — | K | P | none in artifact |
| 3 | git39 | `t_2612140824084825e8` | 08:24:08Z | fill9-cycle380 | 09:58:01Z | 5 633 | 5312 | 346 | 148.04 | K | P | `tests/test_git39_fix_to_ready_cycle_time_1214.py:383` |
| 4 | git43 | `t_2612140843488a73d8` | 08:43:48Z | fill9-cycle382 | 09:58:03Z | 4 455 | — | — | — | K | P | carrier-only run `6 passed, 1 xfailed` (:48-49) |
| 5 | git31 | `t_26121408240616e430` | 08:24:06Z | fill9-cycle380 | 09:58:05Z | 5 639 | 5310 | 346 | — | K | P | `tests/test_git31_round2_pass_predictors_1214.py:56` |
| 6 | git37 | `t_26121408434657d164` | 08:43:46Z | fill9-cycle382 | 09:58:07Z | 4 461 | — | — | — | K | P | none in artifact |
| 7 | git40 | `t_2612140853257b07df` | 08:53:25Z | fill15-cycle383 | 09:58:09Z | 3 884 | — | — | — | C | P | none in artifact |
| 8 | git33 | `t_26121408532242ec2b` | 08:53:22Z | fill15-cycle383 | 09:58:11Z | 3 889 | 5312 | 346 | — | K | P | `tests/test_git33_landed_after_fix_share_1214.py:441` |
| 9 | git36 | `t_261214093648117e2e` | 09:36:48Z | fill4-cycle387 | 09:58:13Z | 1 285 | — | — | — | K | S | none in artifact |
| 10 | git27 | `t_261214093646f118b9` | 09:36:46Z | fill4-cycle387 | 09:58:15Z | 1 289 | — | — | — | C | S | none in artifact |
| 11 | git34 | `t_261214084343d8ff42` | 08:43:43Z | fill9-cycle382 | 09:58:17Z | 4 474 | — | — | — | K | P | none in artifact |
| 12 | git19 | `t_2612140936455c3005` | 09:36:45Z | fill4-cycle387 | 09:58:19Z | 1 294 | 5318 | 348 | 81.49 | C | S | `studies/git19-wave3-pytest-counts-1214.md:213` |
| 13 | git13 | `t_26121409364367b0ec` | 09:36:43Z | fill4-cycle387 | 09:58:21Z | 1 298 | — | — | — | C | S | none in artifact |
| 14 | git14 | `t_261214091946c5cbdd` | 09:19:46Z | fill10-cycle385 | 09:58:26Z | 2 320 | — | — | — | C | P | none in artifact |

**Table B — count bands by label (own dated full-suite lines, local-green, 2026-12-14).**

| Band | n lines / rows | Passed values | Median | Range | Mean | Sample sd |
|---|---:|---|---:|---:|---:|---:|
| All captured B14 lines | 5 / 14 | 5310, 5311, 5312, 5312, 5318 | 5312 | 8 | 5312.6 | 3.13 |
| Companion-landing C | 1 / 5 | 5318 | point (n=1) | — | 5318 | n/a |
| Clean K | 4 / 9 | 5310, 5311, 5312, 5312 | 5311.5 | 2 | 5311.25 | 0.96 |
| Study-file delivery S | 1 / 4 | 5318 | point (n=1) | — | 5318 | n/a |
| Carrier delivery P | 4 / 10 | 5310, 5311, 5312, 5312 | 5311.5 | 2 | 5311.25 | 0.96 |
| fill9-cycle380 | 2 / 2 | 5310, 5312 | 5311 | 2 | 5311 | 1.41 |
| fill9-cycle382 | 1 / 5 | 5311 | point | — | 5311 | n/a |
| fill15-cycle383 | 1 / 2 | 5312 | point | — | 5312 | n/a |
| fill4-cycle387 | 1 / 4 | 5318 | point | — | 5318 | n/a |
| fill10-cycle385 | 0 / 1 | none | — | — | — | — |
| Uncaptured rows | 9 / 14 | no own line | — | — | — | — |

The whole B14 band reproduces git5's S3 reading exactly (same five lines, median 5312, range 8,
`studies/git5-batch-pytest-variance-wave5-1214.md:140`, 2026-12-14).

**Table C — capture rate by label: the instrument, not the count, varies by class.**

| Label | Rows | With own line | Capture rate |
|---|---:|---:|---:|
| Whole batch | 14 | 5 | 35.7% |
| Companion-landing C | 5 | 1 | 20.0% |
| Clean K | 9 | 4 | 44.4% |
| Study-file S | 4 | 1 | 25.0% |
| Carrier P | 10 | 4 | 40.0% |

**Table D — every count label isolates the same single row (the collinearity).**

| Label applied to the captured 5 | Rows it isolates with a line | n | Its median |
|---|---|---:|---:|
| Outcome class C (companion-landing) | {git19} | 1 | 5318 |
| Delivery form S (study-file) | {git19} | 1 | 5318 |
| fill4-cycle387 (only cycle with a line) | {git19} | 1 | 5318 |
| Round-0 direct landing (git19's carrier, tier M proxy) | {git19} | 1 | 5318 |

**Table E — gaps priced (2026-12-14).**

| Gap | Tests | Minutes of same-day growth at 3.65 passed/min | Inside the batch's own range (8)? |
|---|---:|---:|:-:|
| C − K median (5318 − 5311.5) | 6.5 | 1.78 | yes |
| C − K max (5318 − 5312) | 6.0 | 1.64 | yes |
| C − K min (5318 − 5310) | 8.0 | 2.19 | yes (equals it) |
| S − P median (5318 − 5311.5) | 6.5 | 1.78 | yes |
| Batch range (5318 − 5310) | 8.0 | 2.19 | — |
| Batch range → live HEAD (5310 → 5589) | 279 | 76.4 | no |

**Slope check (tier M arithmetic).** Pearson(count, seconds from the batch's first commit) over
the captured 5 = 0.794; drop the one companion-landing row (git19) and it collapses to 0.206
(n=4, range 2); Spearman with average ranks over n=5 = 0.616. The apparent monotone
count-vs-commit-time reading is one row.

**Timing legs (tier M + tier B, 2026-12-14).** Commit span 30.0 s (gaps median 2 s, max 5 s);
hub span 30 s with endpoint offsets exactly 435 s at both ends; filed→commit median 4 168 s
(69.5 min), range 1 285-5 639 s (21.4-94.0 min). The five lines were taken at unscanned instants
inside work windows 21.4-94.0 min wide — the window, not the row, is where the instant lives.

## Findings

1. **Outcome class does not explain the within-batch spread.** The only label that separates the
   captured rows is C (companion-landing), n=1, at 5318 against K's n=4 median of 5311.5: a
   6.5-test gap, inside the batch's own 8-test range (sample sd 3.13) and equal to 1.78 min of
   same-day tree growth at 3.65 passed/min (Table E). Outcome explains 0.0 tests of the 8.
2. **The labels are collinear, so no label can claim the 6.5.** C, S, the only fill cycle with a
   line (cycle387) and the round-0 landing axis each isolate the same single row, git19
   (`t_2612140936455c3005`), n=1 vs n=4 (Table D). Dropping that row collapses the
   count-vs-time slope from 0.794 to 0.206. A 6.5-test gap carried by one row, separable by
   four different labels, is a measurement instant, not an effect.
3. **Coverage is what actually varies by outcome class, and asymmetrically.** 9 of 14 rows
   (64.3%) left no own full-suite line: the 6 carrier rows whose docstrings record the checker
   run without quoting a tail (git32, git37, git40, git34, git14 — plus git43's carrier-only
   `6 passed, 1 xfailed`, `tests/test_git43_seat_second_wave_pace_1214.py:48-49`, 2026-12-14) and
   the 3 study-file rows whose CHECK sections record no tail (git36
   `studies/git36-pulse-to-landed-lag-1214.md:283`, git27
   `studies/git27-help-landed-recovery-1214.md:284`, git13
   `studies/git13-batch-evidence-signature-1214.md:182`, all 2026-12-14). Capture runs 20.0% in C
   against 44.4% in K (Table C), so any count-vs-outcome statistic computed on the missing 9 by
   assumption would be invented, and the class with the weaker instrument is the companion-landing
   class — exactly the class whose count claims look highest.
4. **The count kept moving after the batch, so every quoted number is stale within the hour.**
   git5's dated readings (2026-12-14): 5305 at 09:43:44Z → 5367 at 10:13:35Z → 5468 at 10:28:26Z;
   this run's live suite at HEAD `9dc98a1` reads 5589 passed / 392 xfailed (2026-12-14T12:28:26Z),
   +121 over git5's reading two hours later with no B14 row involved. The batch's own five lines
   were taken minutes-to-hours before their commits at unscanned instants.
5. **The commit→hub lag is a sweep property, so counts and legs must be banded per sweep.**
   The endpoint offsets are exactly 435 s at both ends of this batch, against 173-181 s for the
   10:15Z batch (`studies/git46-wave5-seat-latency-1214.md`, 2026-12-14), 118-206 s (W3) and
   123-242 s (B34) in git13's measurement (`studies/git13-batch-evidence-signature-1214.md:131`,
   2026-12-14), the 115-121 s anchor (`studies/git8-prefill-row-outcomes-1214.md:81-84`,
   2026-12-14) and 348/293 s for an escaped pair
   (`studies/git36-pulse-to-landed-lag-1214.md:110,178`, 2026-12-14). One constant carried across
   sweeps is wrong by a factor of ~3.8 here.

## Ranked recipe (scored; winner first = do first)

| # | Rule | Deciding numbers | Why it ranks here |
|---|---|---|---|
| **1 (WINNER)** | **Band every count by sweep × HEAD × environment, and split the batch into "own line" (n=5) vs "unscanned" (n=9) before any label comparison; quote deltas against the sweep's own median (B14: 5312), never as absolutes.** | B14 range 8 (sd 3.13); every label gap 6.0-8.0 tests = 1.64-2.19 min of growth at 3.65/min; pooled local range 62; live drift 279 from the batch min to 5589 | A raw 5-6 digit count has no denominator; the band median plus its spread is the denominator. It changes every later comparison. |
| 2 | Never attribute a within-sweep count gap to an outcome class, delivery form or fill cycle while the label sets are collinear on one row (n=1 vs n=4). | C = S = cycle387-with-line = round-0 = {git19}; r(count, commit) 0.794 → 0.206 when it is dropped | A one-row "effect" is indistinguishable from the row's measurement instant; naming the confound costs nothing and prevents a fake 6.5-test finding. |
| 3 | Report each label's capture rate beside its count statistic; treat the class with the lower capture as the weaker claim. | C 1/5 = 20.0% vs K 4/9 = 44.4%; batch 5/14 = 35.7%; S 25.0% vs P 40.0% | The class with the missing lines is the class whose count claims are least testable; the asymmetry is itself the finding here. |
| 4 | Record tail + instant + HEAD sha + environment (local vs runner) with every suite line; never pool a `failed > 0` line into pass statistics. | 9/14 B14 rows left no line; the two runner-red lines read 5365 (09:50:31Z) and 5430 (10:04:40Z), 65 apart, both 1-failed — pooling them invents a +65 "gain" | Every unscanned instant is a silent confound; the runner pair is the measured cost of pooling. |
| 5 | Join the hub SEEN tails to per-row outcomes by row id before any count-to-outcome claim (today NIC). | All 14 rows LANDED with sampled PASS proofs; SEEN notes are hub-side (`burst/supervisor.py:102-106` drops `at`) | The join is the measurement that would move findings 1-3; until it exists, report counts-vs-outcome as unscanned with the confound named, never as null. |

Rejected options, with the deciding number: (a) "companion-landing rows carry higher counts" —
rejected on the 20.0% capture rate and the single row behind the 6.5 (rule 2/3); (b) "fill cycle
384/387 rows are newer trees" — rejected because the cycle axis and the C/S axes are the same row
(Table D) and its filed→commit leg (1 294 s, 21.6 min) already prices the instant; (c) "quote the
batch's counts as a 14-row median" — rejected because 9 of 14 rows have no line.

## Limits and unscanned scope

- **9 of 14 rows have no own suite line.** Their counts are unscanned and never imputed; the
  direct band is n=5, not n=14.
- **Suite-line instants are date-only.** The five lines state 2026-12-14 but no clock time and no
  HEAD sha; inside-batch ordering rests on commit windows, never on an inferred pytest instant,
  and each line sits somewhere inside a 21.4-94.0 min work window.
- **C's captured line is n=1.** No median, sd or rate is computed from a single point; C's row is
  stated as a point and the C-K comparison is stated as a gap inside the batch range.
- **Outcome-class membership is tier B** (this row's brief: git13,14,19,27,40 hold blocked HELP
  originals at the 10:06:51Z probe), cross-read tier M in S13/S14; per-seat HELP originals and
  their ages are not readable hub-side in this clone.
- **Rounds are a file-stated proxy.** The round-0 axis comes from git19's carrier (2026-12-14);
  hub FIX notes are NIC, so a row may have had an unstated FIX round.
- **Hub SEEN tails, agent-seconds and models are NIC** (`burst/supervisor.py:102-106`); only the
  batch window, probe, seats and sampled-PASS statement are tier B.
- **The live count is HEAD-bound.** 5589 passed / 392 xfailed is the line at `9dc98a1`
  (2026-12-14T12:28:26Z, this run); it is stale as soon as another row lands.
- **Sibling facets unscanned here.** Verdict order, READY age, double landings, refill lag and
  the counts-vs-rounds axis are owned by the other fill14 allocations (git31, git33, git34, git37,
  git40, git43, git48, git19); this file uses the batch only to join row → outcome class → count.
- **No engine/bot code changed** (brief: one study file only; this round: one carrier file).

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill14 cycle390, allocation git39 batch14-pytest-variance): probe 2026-12-14T10:06:51Z; lander batch 2026-12-14T10:05:11-41Z; the 14 seats; blocked11 list and companion seats git13,14,19,27,40; proofs PASS sampled | 2026-12-14 | tool (row brief) | Cohort, hub window, outcome classes |
| S2 | `git log --all` + `git show` at HEAD `9dc98a1` (2026-12-14): the 14 squashes 2026-12-14T09:57:56Z-09:58:26Z, shas `44d81bd`, `7aaa4bf`, `1267156`, `815c094`, `fab0860`, `eba29ca`, `14b221c`, `b1e91d8`, `eaf9545`, `121d076`, `1af06d7`, `705b540`, `ddcbcc0`, `c350e79`, with seats, rows and fill cycles | 2026-12-14 | tool (git measurement) | Tier-M times, forms, cycles |
| S3 | `tests/test_git48_landed_seat_refill_lag_1214.py:59` (2026-12-14): 5311 passed, 4 skipped, 346 xfailed in 115.57s | 2026-12-14 | tool | K, P band count |
| S4 | `tests/test_git39_fix_to_ready_cycle_time_1214.py:383` (2026-12-14): 5312 passed, 4 skipped, 346 xfailed in 148.04s | 2026-12-14 | tool | K, P band count |
| S5 | `tests/test_git31_round2_pass_predictors_1214.py:56` (2026-12-14): 5310 passed, 4 skipped, 346 xfailed | 2026-12-14 | tool | K, P band count |
| S6 | `tests/test_git33_landed_after_fix_share_1214.py:441` (2026-12-14): 5312 passed, 4 skipped, 346 xfailed | 2026-12-14 | tool | K, P band count |
| S7 | `studies/git19-wave3-pytest-counts-1214.md:52-128,213` (2026-12-14): Set A n=12, 5094-5293, median 5123, within-one-filed-minute spread 23; own line 5318 passed, 4 skipped, 348 xfailed in 81.49s | 2026-12-14 | tool | C, S band count; outcome-constant warning |
| S8 | `studies/git5-batch-pytest-variance-wave5-1214.md:138-144,151-152,163-168` (2026-12-14): S1 5305 (09:43:44Z), S2 median 5311, S3 = this batch's five lines (median 5312, range 8), S4 5367, runner pair 5365 (09:50:31Z) / 5430 (10:04:40Z), live 5468 at 10:28:26Z | 2026-12-14 | tool | Comparator bands, growth rate, pooling cost |
| S9 | `studies/git46-wave5-seat-latency-1214.md` (2026-12-14): 173-181 s commit→hub bracket for the 10:15Z batch | 2026-12-14 | tool | Sweep-property flip lag |
| S10 | `studies/git13-batch-evidence-signature-1214.md:131` (2026-12-14): W3 offset 118-206 s, B34 123-242 s | 2026-12-14 | tool | Sweep-property flip lag |
| S11 | `studies/git8-prefill-row-outcomes-1214.md:81-84` (2026-12-14): 115-121 s commit→hub anchor | 2026-12-14 | tool | Sweep-property flip lag |
| S12 | `studies/git36-pulse-to-landed-lag-1214.md:110,178` (2026-12-14): escaped pair 348/293 s, median 320.5 s | 2026-12-14 | tool | Sweep-property flip lag |
| S13 | `tests/test_git14_blocked_plus_landed_seat_1214.py:102-103` (2026-12-14): blocked11 list at the 2026-12-14T09:19:06Z probe (git2, git10, git13, git14, git16, git19, git21, git24, git27, git40, git42) and the companion-landing cases | 2026-12-14 | tool | C-class cross-read, tier B corroboration |
| S14 | `studies/git27-help-landed-recovery-1214.md:46,62-63` (2026-12-14): seats landing a companion row while still held in the blocked list | 2026-12-14 | tool | C-class interpretation |
| S15 | `superleader/files_disjoint.py:103-107` (first-token cleaning: prose FILES → `['One']`) and `burst/supervisor.py:102-106` (`notes_of` drops the note `at`), both re-read 2026-12-14 | 2026-12-14 | tool | FIX root cause; SEEN NIC |
| S16 | Live suite line, this run at HEAD `9dc98a1` (committer 2026-12-14T12:28:26Z): 5589 passed, 4 skipped, 392 xfailed in 101.48s, measured before this carrier's own 9 tests were collected — the same suite with them reads 5597 passed, 393 xfailed in 86.40s (2026-12-14) | 2026-12-14 | tool (git measurement) | Post-batch drift, staleness |

Dated tally: S1-S16 = 16 dated sources, all 2026-12-14 (the study's reference date), inside the
60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git39-batch14-pytest-variance-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-batch14-pytest-variance-1214.md) -ge 5 && python3 -m pytest -q`

Check output, measured 2026-12-14 (this branch's carrier form): temp-applied READY-PATCH
(`STUDY_TEXT` written verbatim to `studies/git39-batch14-pytest-variance-1214.md` for this check
only, then removed) — `test -f` FILE_OK; dated-line grep `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` →
`56` lines (>= 5); `python3 tools/study_freshness_check.py studies/git39-batch14-pytest-variance-1214.md
--today 2026-12-14` → exit 0 (`dated=37 oldest=2026-12-14 reference=2026-12-14`, no STALE line).
Carrier-only tree (study file absent): `python3 -m pytest -q tests/test_git39_batch14_pytest_variance_1214.py`
→ `8 passed, 1 xfailed`; full suite `python3 -m pytest -q` → `5589 passed, 4 skipped, 392 xfailed`
(measured 2026-12-14 at HEAD `9dc98a1`; the xfailed test is the READY-PATCH pin, and the pin
XPASS(strict) FAILED on the temp-applied file — the patch-landed signal — before the temp file was
removed; full suite on the same tree (carrier collected): `5597 passed, 4 skipped, 393 xfailed`
in 86.40s, i.e. 5589 + this carrier's 9). Scope: this branch changes only `tests/test_git39_batch14_pytest_variance_1214.py`; the
READY-PATCH target is written by the lead. The pre-existing harness `opencode.json` edit is not
this row's change and is restored, never staged.

FILES: studies/git39-batch14-pytest-variance-1214.md (new, this file only; READY-PATCH target,
written by the lead)
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: the date-pattern grep on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results", "## Ranked recipe",
                    "## Limits", "## Sources"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    """Every headline number the tables and findings quote is present."""
    for needle in ("5310", "5311", "5312", "5311.5", "5318", "6.5", "3.13",
                   "0.794", "0.206", "0.616", "3.65", "1.78", "2.19", "435",
                   "30.0", "4 168", "69.5", "1 285", "5 639", "35.7%", "20.0%",
                   "44.4%", "25.0%", "40.0%", "64.3%", "5589", "5468", "5305",
                   "5367", "5365", "5430", "279",
                   "44d81bd", "c350e79", "t_2612140936455c3005",
                   "t_261214084349bcf052"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| **1 (WINNER)** |" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = ("## FILES\n- git39 batch14-pytest-variance: pytest count variance "
            "within the 14-row batch vs outcomes.\n")
    assert files_of(seat) == ["git39"]
    plain = "## FILES\nstudies/git39-batch14-pytest-variance-1214.md (new)\n"
    assert files_of(plain) == ["studies/git39-batch14-pytest-variance-1214.md"]


def test_derived_arithmetic_recomputed():
    """Recompute the headline numbers from the five captured lines and the bands."""
    rows = [("git48", 5311, 346), ("git39", 5312, 346), ("git31", 5310, 346),
            ("git33", 5312, 346), ("git19", 5318, 348)]
    counts = [c for _s, c, _x in rows]
    assert counts == [5311, 5312, 5310, 5312, 5318]
    assert len(counts) == 5 and len(rows) == 14 - 9
    assert statistics.median(counts) == 5312
    assert round(statistics.mean(counts), 1) == 5312.6
    assert max(counts) - min(counts) == 8
    assert round(statistics.stdev(counts), 2) == 3.13
    clean = [c for s, c, _x in rows if s != "git19"]
    assert len(clean) == 4
    assert statistics.median(clean) == 5311.5
    assert round(statistics.mean(clean), 2) == 5311.25
    assert round(statistics.stdev(clean), 2) == 0.96
    assert max(clean) - min(clean) == 2
    # outcome / delivery / cycle gaps, priced in growth minutes
    for gap in (5318 - statistics.median(clean), 5318 - max(clean),
                5318 - min(clean)):
        assert 0 < gap <= 8
    assert round((5468 - 5305) / ((10 * 60 + 28 + 26 / 60) - (9 * 60 + 43 + 44 / 60)), 2) == 3.65
    assert round(6.5 / 3.647, 2) == 1.78
    assert round(8.0 / 3.647, 2) == 2.19
    assert round((5589 - 5310), 0) == 279
    # capture rates by label
    for numerator, denominator, rate in ((5, 14, 35.7), (1, 5, 20.0), (4, 9, 44.4),
                                        (1, 4, 25.0), (4, 10, 40.0), (9, 14, 64.3)):
        assert round(100.0 * numerator / denominator, 1) == rate
    for needle in ("5312.6", "5311.25", "3.13", "0.96", "3.65", "1.78", "2.19",
                   "279", "35.7", "20.0", "44.4"):
        assert needle in STUDY_TEXT, needle


def test_slope_collapses_when_the_one_row_drops():
    """The count-vs-time slope is the one companion-landing row, not an effect."""
    def pearson(x, y):
        """Pearson r of two equal-length numeric sequences."""
        mx, my = statistics.mean(x), statistics.mean(y)
        num = sum((a - mx) * (b - my) for a, b in zip(x, y))
        den = (sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y)) ** 0.5
        return num / den

    seconds = [56, 61, 65, 71, 79]           # seconds from the batch's first commit
    counts = [5311, 5312, 5310, 5312, 5318]   # same row order
    assert round(pearson(seconds, counts), 3) == 0.794
    assert round(pearson(seconds[:4], counts[:4]), 3) == 0.206
    assert 0.794 > 0.206
    for needle in ("0.794", "0.206"):
        assert needle in STUDY_TEXT, needle


def test_every_count_label_isolates_one_row():
    """C, S, the only cycle with a line and the round-0 axis are the same single row."""
    companion_seats = {"git13", "git14", "git19", "git27", "git40"}
    study_form_seats = {"git13", "git19", "git27", "git36"}
    captured = {"git48", "git39", "git31", "git33", "git19"}
    clean = captured - companion_seats
    assert len(companion_seats & captured) == 1
    assert len(study_form_seats & captured) == 1
    assert (companion_seats & captured) == (study_form_seats & captured) == {"git19"}
    assert clean == {"git48", "git39", "git31", "git33"}
    assert len(captured) == 5 and len(companion_seats) == 5
    for needle in ("collinear", "collinearity"):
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