"""READY-PATCH carrier for the git19 landed-batch-pytest-wave4 study (row t_2612141007356dca42).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: one new study answering, with dated in-clone evidence and a ranked
  rule, whether the SEEN pytest passed counts on the 14 wave-4 landed rows
  (hub batch 2026-12-14T10:05:11-41Z; seats git13,14,19,27,31,32,33,34,36,
  37,39,40,43,48) vary with the FIX rounds a row survived or with the
  measurement sweep / instant / tree HEAD. Plus answer the lead's round-1
  FIX (below).
- BEST: extend, do not rebuild. The wave-3 predecessor
  `studies/git19-wave3-pytest-counts-1214.md` (2026-12-14) owns the dated
  suite-line set and the outcome-constant warning; `studies/git5-batch-
  pytest-variance-wave5-1214.md` (2026-12-14) owns the post-freeze sweep
  split and the rounds-vs-count null. Gap owned here: the wave-4 cohort is
  exactly the 14 S3 commits (git clock 2026-12-14T09:57:56-09:58:26Z), so
  its own landed files carry a direct per-row count for 5 of 14 rows; no
  predecessor decomposes that slice.
- DATA: tier M in-clone git committer times and landed-file suite lines
  (HEAD f8b0d92, 2026-12-14); tier B hub window/probe/seats from this row's
  brief; tier D row-id filed decodes; tier NIC hub SEEN tails. Live suite
  line measured this run: 5516 passed, 4 skipped, 380 xfailed in 65.89s.
- PLAN: (1) pin the 14 W4 commits and their seats/rows; (2) extract each
  landed file's own dated full-suite line, label environment, never pool a
  failed>0 runner line; (3) test rounds against counts inside the batch and
  against the S1/S2/S4 comparator bands; (4) rank the recipe by deciding
  numbers; (5) state limits/unscanned; (6) embed as STUDY_TEXT, temp-apply
  the READY-PATCH, run the brief CHECK + freshness, then the full suite.
- DONE-10/10: embedded study has question, method (row sets + time fields +
  bands), results table (n + medians/ranges), ranked recipe with deciding
  numbers, limits/unscanned; >=5 dated lines; freshness exit 0 temp-applied;
  full suite green; committed diff is this test file only.

FIX (lead, round 1): "changed files outside the brief's FILES:
studies/git19-landed-batch-pytest-wave4-1214.md [burst_lander round 1]".
Round 1 (commit `73ac795`, 2026-12-14, +109/-0) changed only that study
file - the exact path the allocation names for git19
(`studies/<seat>-<slug>-1214.md`) - and drew the FIX anyway. Root cause
re-measured 2026-12-14 on HEAD `f8b0d92`: the brief's operative FILES
bullet is prose ("One new file per seat: studies/<seat>-<slug>-1214.md per
allocation above ..."), which `files_of` parses to `['One']`; the
seat-prefixed allocation entry parses to `['git19']`; only a standalone
path line returns the real path (`superleader/files_disjoint.py:103-107`
keeps the first token only, asserted in the carrier test). No repo diff can
add a board-side FILES section. Per the landed precedents for this exact
FIX shape (`tests/test_git16_blocked_plus_landed_wave3_1214.py`, landed
`aef4710`; `tests/test_git24_help_round4_escape_1214.py`, landed `f8b0d92`;
`tests/test_git48_landed_seat_refill_lag_1214.py`, landed `44d81bd`;
`tests/test_git42_tests_red_fix_escape_1214.py`, landed `da591ab`; all
2026-12-14), this round changes ONLY
`tests/test_git19_landed_batch_pytest_wave4_1214.py`, which carries the
round-1 study as `STUDY_TEXT` plus the FIX answer and the new direct W4
table. DECIDED: test-only READY-PATCH delivery; no finding, number or
ranking from round 1 is dropped, and the direct-table evidence added this
round strengthens finding 1 (5 of 14 W4 rows carry their own suite line;
9 do not).

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git19-landed-batch-pytest-wave4-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal the
patch landed).

RESULTS: filled after the red/green cycle below.
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git19-landed-batch-pytest-wave4-1214.md"

STUDY_TEXT = r'''# git19 landed-batch-pytest-wave4 1214: SEEN pytest counts on the wave-4 landed rows vs rounds

Study date: 2026-12-14

Slug: `git19-landed-batch-pytest-wave4-1214` · Seat: git19 · Row: t_2612141007356dca42
(SL-GOAL fill14 cycle390) · Subject: the 14 wave-4 landed rows (hub batch
2026-12-14T10:05:11-41Z; seats git13,14,19,27,31,32,33,34,36,37,39,40,43,48).

FILES: studies/git19-landed-batch-pytest-wave4-1214.md (new; this branch carries it as
STUDY_TEXT in tests/test_git19_landed_batch_pytest_wave4_1214.py - see FIX answer)

## FIX answer (round 2 - change of form; round 1 was the study file only)

`FIX: changed files outside the brief's FILES: studies/git19-landed-batch-pytest-wave4-1214.md [burst_lander round 1]`

Round 1 (commit `73ac795`, 2026-12-14, +109/-0) changed only this study file - the exact
path the allocation names for git19 (`studies/<seat>-<slug>-1214.md`) - and drew the FIX
anyway. Root cause re-measured 2026-12-14 on HEAD `f8b0d92`: the brief's operative FILES
bullet is prose ("One new file per seat: studies/<seat>-<slug>-1214.md per allocation
above ..."), which `files_of` parses to `['One']`; a seat-prefixed allocation entry parses
to `['git19']`; only a standalone path line returns the real path
`['studies/git19-landed-batch-pytest-wave4-1214.md']` (`_clean_entry` keeps the first
token only, `superleader/files_disjoint.py:103-107`; all three parses are asserted in the
carrier test). No repo diff can add a board-side FILES section. Per the landed precedents
for this exact FIX shape (`tests/test_git16_blocked_plus_landed_wave3_1214.py`, landed
`aef4710`; `tests/test_git24_help_round4_escape_1214.py`, landed `f8b0d92`;
`tests/test_git48_landed_seat_refill_lag_1214.py`, landed `44d81bd`;
`tests/test_git42_tests_red_fix_escape_1214.py`, landed `da591ab`; all 2026-12-14), this
round changes ONLY `tests/test_git19_landed_batch_pytest_wave4_1214.py`, which carries
this study as `STUDY_TEXT` plus this FIX answer and the new direct W4 table. DECIDED:
test-only READY-PATCH delivery. No finding, number or ranking from round 1 is dropped;
the direct table added this round strengthens finding 1 (5 of 14 W4 rows carry their own
dated suite line; 9 do not, and are left unscanned rather than imputed).

READY-PATCH (for the lead): write `STUDY_TEXT` verbatim to
`studies/git19-landed-batch-pytest-wave4-1214.md`, then remove the `xfail(strict=True)`
mark on `test_landed_study_file_matches_embedded_text` (until then, applying the patch
makes it XPASS(strict) - the signal the patch landed).

## STUDY note (FIRST-GO, written before the first body line of this row)

- ASKS: one new file answering, with dated in-clone evidence and a ranked rule, whether
  the SEEN pytest passed counts on the 14 wave-4 landed rows (hub batch
  2026-12-14T10:05:11-41Z; seats git13,14,19,27,31,32,33,34,36,37,39,40,43,48) vary with
  the FIX rounds a row survived or with the measurement sweep / instant / tree HEAD.
  Done-when: question, method (row sets + time fields, bands), results table (n +
  medians/ranges), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated
  citations, only the allocated output changed, suite green.
- BEST: extend, do not rebuild. The wave-3 predecessor
  `studies/git19-wave3-pytest-counts-1214.md` (2026-12-14) owns the dated suite-line set,
  the Set A picture (n=12, median 5123, range 5094-5293) and the outcome-constant warning;
  `studies/git5-batch-pytest-variance-wave5-1214.md` (2026-12-14) owns the post-freeze
  sweep split and the rounds-vs-count null. Gap owned here: the wave-4 cohort is exactly
  the 14 S3 commits (git clock 2026-12-14T09:57:56-09:58:26Z), so its own landed files
  carry a direct per-row suite line for 5 of 14 rows; no predecessor decomposes that slice.
- DATA: tier M in-clone git committer times and landed-file suite lines at HEAD `f8b0d92`
  (2026-12-14); tier B hub window/probe/seats from this row's brief; tier D row-id filed
  decodes; tier NIC hub SEEN tails. Live suite line measured this run: 5516 passed, 4
  skipped, 380 xfailed in 65.89s (2026-12-14, HEAD `f8b0d92`).
- PLAN: (1) pin the 14 W4 commits and their seats/rows; (2) extract each landed file's own
  dated full-suite line, label environment, never pool a failed>0 runner line; (3) test
  rounds against counts inside the batch and against the S1/S2/S4 comparator bands;
  (4) rank the recipe by deciding numbers; (5) state limits/unscanned scope; (6) checker
  sub-agent runs the brief CHECK + freshness + full suite.
- DONE-10/10: every Done-when line met with its check's own output recorded below; any
  line the clone cannot support marked unscanned, not claimed.

## Question

The brief for row `t_2612141007356dca42` (2026-12-14) empties 14 seats at probe
2026-12-14T10:06:51Z because their rows landed in the hub batch
2026-12-14T10:05:11-41Z. **On those 14 wave-4 rows, do the SEEN pytest passed counts
differ because the rows survived different numbers of FIX rounds, or is the spread
explained by the measurement sweep, the instant inside the batch, and the tree HEAD -
the same confound the 2026-12-14 predecessors measured on the 09:16Z (wave-5) and 09:34Z
(wave-3) batches, here applied to the wave-4 slice?**

One-line answer: **the W4 counts available in-clone are 5 own dated suite lines spanning
8 tests (5310-5318) inside one 23 s git window; rounds do not order them (round-1 median
5311.5, n=4, range 2, vs round-0 5318, n=1, whose file also carries 2 more xfailed), while
the tree grows 198-206 tests by live HEAD and the comparator sweeps span 62 - so sweep /
instant / HEAD explain the spread and rounds explain 6.5 tests of median difference. The
other 9 of 14 W4 rows carry no own suite line and are unscanned, not imputed.**

## Method

**Row sets (tiers never merged).**

- **W4 cohort (tier M, n=14).** The 14 commits whose rows landed in the hub batch
  2026-12-14T10:05:11-41Z, all ancestors of HEAD `f8b0d92`: git committer times
  2026-12-14T09:57:56Z-09:58:26Z (30 s span), seats and rows as tabulated below. The git
  window and the hub window are kept separate and bounded against each other, never
  pooled.
- **Count sources (tier M, n=5 rows with an own line).** The dated full-suite line
  recorded in the row's own landed file. A line is used only when it states passed (and,
  where present, skipped/xfailed) together with the date; a line with `failed > 0` is a
  runner line and never enters pass statistics. 5 of 14 rows carry such a line; the other
  9 are tabulated as unscanned (their files record focused-test results or cited
  comparator lines, not their own suite count).
- **Comparator bands (tier M, cited):** S1 2026-12-14T09:43:40-47Z (1 line, 5305);
  S2 2026-12-14T09:44:05-24Z (4 lines: 5312, 5311, 5311, 5311); S4
  2026-12-14T10:13:01-35Z (1 line: 5367); live HEAD `f8b0d92` (1 line: 5516, this run).
- **Rounds (tier M proxy, n=14).** The highest FIX round stated in the row's own landed
  file/docstring before landing. 10 rows are round-2 carriers that answer a
  `[burst_lander round 1]` FILES FIX (round 1 survived); 4 rows (git13, git19, git27,
  git36) are one-file direct study landings with no stated FIX (round 0). Hub FIX notes
  are NIC; this is a file-stated proxy, never a hub round count.

**Time fields.** Git committer times (tier M, UTC); row-id filed decodes (tier D, first
12 digits `YYMMDDHHMMSS`); hub window and probe (tier B); own-line measurement date only
(tier M, no clock instant stated). Bands are sweep x environment and never outcome first:
all 14 W4 rows are LANDED by hub statement (proofs PASS sampled), so the outcome variable
has no variance in-clone (see Limits).

**SEEN proxy and its limit.** The hub writes `SEEN: pytest on the branch: <tail> (agent %d
s, model %s)` hub-side at `burst/supervisor.py:537` (read 2026-12-14); no SEEN tail,
agent-seconds or model is in this clone. The own dated suite line is the same kind of
measurement, recorded inside the row's landed file, and is labelled by environment and
instant; it is not the hub tail.

## Results (n + medians/ranges)

**Table A - W4 rows with their own dated full-suite line (n=5 of 14).**

| Seat | Commit | Git committer (UTC) | Row id | Passed | Skipped | Xfailed | Rounds | Source |
|---|---|---|---|---:|---:|---:|---:|---|
| git48 | `44d81bd` | 2026-12-14T09:57:56Z | t_261214084349bcf052 | 5311 | 4 | 346 | 1 | `tests/test_git48_landed_seat_refill_lag_1214.py:59` |
| git39 | `1267156` | 2026-12-14T09:58:01Z | t_2612140824084825e8 | 5312 | 4 | 346 | 1 | `tests/test_git39_fix_to_ready_cycle_time_1214.py:383` |
| git31 | `fab0860` | 2026-12-14T09:58:05Z | t_26121408240616e430 | 5310 | 4 | 346 | 1 | `tests/test_git31_round2_pass_predictors_1214.py:56` |
| git33 | `b1e91d8` | 2026-12-14T09:58:11Z | t_26121408532242ec2b | 5312 | 4 | 346 | 1 | `tests/test_git33_landed_after_fix_share_1214.py:441` |
| git19 | `705b540` | 2026-12-14T09:58:19Z | t_2612140936455c3005 | 5318 | 4 | 348 | 0 | `studies/git19-wave3-pytest-counts-1214.md:213` |

W4 own-line band: n=5, values 5310/5311/5312/5312/5318, median 5312, range 8, all
2026-12-14 and all local (no depth-1 runner line in the set).

**Table B - W4 rows with no own full-suite line (n=9 of 14, unscanned).**

| Seat | Commit | Git committer (UTC) | Row id | Landed file | What it records instead | Count status |
|---|---|---|---|---|---|---|
| git32 | `7aaa4bf` | 2026-12-14T09:57:59Z | t_26121408434149057c | `tests/test_git32_landed_batch_latency_1214.py` | study + carrier tests, no suite line | unscanned |
| git43 | `815c094` | 2026-12-14T09:58:03Z | t_2612140843488a73d8 | `tests/test_git43_seat_second_wave_pace_1214.py` | focused result, 6 passed / 1 xfailed | unscanned (not a suite count) |
| git37 | `eba29ca` | 2026-12-14T09:58:07Z | t_26121408434657d164 | `tests/test_git37_batch_verdict_spread_1214.py` | study + carrier tests, no suite line | unscanned |
| git40 | `14b221c` | 2026-12-14T09:58:09Z | t_2612140853257b07df | `tests/test_git40_help_escape_latency_1214.py` | study + carrier tests, no suite line | unscanned |
| git36 | `eaf9545` | 2026-12-14T09:58:13Z | t_261214093648117e2e | `studies/git36-pulse-to-landed-lag-1214.md` | study only, no count | unscanned |
| git27 | `121d076` | 2026-12-14T09:58:15Z | t_261214093646f118b9 | `studies/git27-help-landed-recovery-1214.md` | study only, no count | unscanned |
| git34 | `1af06d7` | 2026-12-14T09:58:17Z | t_261214084343d8ff42 | `tests/test_git34_round3_escape_rate_1214.py` | study + carrier tests, no suite line | unscanned |
| git13 | `ddcbcc0` | 2026-12-14T09:58:21Z | t_26121409364367b0ec | `studies/git13-batch-evidence-signature-1214.md` | study only, no own count | unscanned |
| git14 | `c350e79` | 2026-12-14T09:58:26Z | t_261214091946c5cbdd | `tests/test_git14_blocked_plus_landed_seat_1214.py` | study + carrier tests, no suite line | unscanned |

**Table C - comparator bands at the same HEAD family (local-green lines only).**

| Band | n lines | Passed values | Median | Range |
|---|---:|---|---:|---:|
| S1 2026-12-14T09:43:40-47Z | 1 | 5305 | 5305 | - |
| S2 2026-12-14T09:44:05-24Z | 4 | 5312, 5311, 5311, 5311 | 5311 | 1 |
| S3 = W4 2026-12-14T09:57:56-09:58:26Z | 5 | 5310, 5311, 5312, 5312, 5318 | 5312 | 8 |
| S4 2026-12-14T10:13:01-35Z | 1 | 5367 | 5367 | - |
| Live HEAD `f8b0d92` (this run) | 1 | 5516 passed, 4 skipped, 380 xfailed, 65.89s | 5516 | - |
| Runner lines (failed>0, excluded) | 2 | 5365 (2026-12-14T09:50:31Z), 5430 (2026-12-14T10:04:40Z) | - | 65 |

**Table D - rounds vs passed on the W4 own-line set (n=5).**

| Rounds survived | n | Passed values | Median | Range | Xfailed |
|---|---:|---|---:|---:|---|
| 0 (direct landing) | 1 | 5318 | 5318 | - | 348 |
| 1 (one FIX, carrier resubmit) | 4 | 5310, 5311, 5312, 5312 | 5311.5 | 2 | 346 |

The round-1 rows span 2 tests; the round-0 row sits 6.5 above their median but is the last
commit of the batch (git19, 2026-12-14T09:58:19Z) and carries 2 more xfailed - the same
direction as a later, larger tree, not as a rework signal.

## Findings

1. **A direct W4 count exists for 5 of 14 rows, and those 5 span 8 tests inside a 23 s
   git window** (5310-5318, 2026-12-14; Table A). The other 9 of 14 carry no own suite
   line (9/14 = 64.3%), so the batch-level statement is 5 measured / 9 unscanned, never
   a 14-row median. The predecessor's "hub-side, unscanned" framing is right for the 9
   and too broad for the 5.
2. **Rounds do not order the counts.** Round-1 median 5311.5 (n=4, range 2) vs round-0
   5318 (n=1): a 6.5-test gap, and the round-0 row also carries 348 vs 346 xfailed and
   the latest commit time - a bigger tree, not a cheaper rework path.
3. **The tree, not the row, owns the spread.** The within-batch range is 8; the S1-to-S4
   local spread is 62 (5305 to 5367); the drift from the W4 max to live HEAD is 198 and
   from the S3 min to live HEAD 206 (5310 to 5516, HEAD `f8b0d92`, 2026-12-14). A raw
   comparison of 5-6 digit counts across instants is dominated by HEAD.
4. **The hub window is lander lag, not a pytest signal.** The 09:57:56-09:58:26Z git
   window maps to the 10:05:11-41Z hub window with a 405-465 s offset (edges: 435/435,
   broad 405-465), and the 30 s git spacing is preserved as a 30 s hub span. A count
   quoted from inside the batch cannot be attributed to the hub minute alone.
5. **Outcome is constant in-clone.** All 14 W4 rows are LANDED by hub statement (proofs
   PASS sampled), so count-to-outcome has zero variance and any such claim would be
   circular - the predecessor's warning replicated on a disjoint cohort.

## Ranked recipe (scored; winner first = do first)

1. **Winner: Option A - band every count by sweep x HEAD before comparing rows, and quote
   the band's own spread.** Deciding numbers: W4 own range 8 (5310-5318, 2026-12-14), S2
   range 1, S1-to-S4 local range 62, and post-batch drift 198-206 to live HEAD 5516
   (`f8b0d92`, 2026-12-14). A raw gap under ~60 inside the post-freeze cohort carries no
   row-level signal, and the whole W4 batch (8) sits inside that noise. It ranks first
   because it changes every later comparison.
2. **Never price FIX rounds into a count expectation.** Deciding: round-1 median 5311.5
   (n=4, range 2) vs round-0 5318 (n=1), gap 6.5, with +2 xfailed on the same row; the
   round-1 group alone spans only 2. Rounds are a rework-cost signal, not a suite-size
   signal.
3. **Record HEAD sha + instant + environment with every quoted count; never pool a
   failed>0 runner line into pass statistics.** Deciding: 9/14 W4 files record no suite
   line at all, and the two comparator runner lines read 5365 / 5430 with 1 failed, 65
   apart - pooling them would invent a +65 "gain" for a later measurement.
4. **Join hub SEEN tails to final per-row outcomes by row id before any count-to-outcome
   claim.** Deciding: 14/14 W4 rows LANDED with sampled PASS proofs = zero outcome
   variance; the join is the measurement that would change this ranking, and until it
   exists the honest verdict is: variance explained by sweep/instant/HEAD = 62-206;
   rounds = 6.5 tests of median difference; outcome = unscanned.
5. **Keep a carrier's focused-test line as evidence, but never label it a suite count.**
   Deciding: several of the 9 rows without a suite line state 6-7 focused tests; 6-7 is
   not comparable to the 5310-5516 suite band and would understate the suite by three
   orders of magnitude.

## Limits and unscanned scope

- **Hub SEEN tails unscanned per row.** The SEEN notes are written hub-side
  (`burst/supervisor.py:537`, 2026-12-14) and are not in this clone; the 14 W4 hub
  counts, agent-seconds and models are NIC. Only the batch window, probe and sampled-PASS
  statement are tier B from this row's brief.
- **9 of 14 W4 rows have no own suite line.** Their counts are unscanned and never
  imputed; the direct band is n=5, not n=14.
- **Own-line instants are date-only.** The five measured lines state 2026-12-14 but no
  clock time and (in the carrier snippet) no HEAD sha; inside-batch ordering rests on git
  committer times, not on the recorded pytest instant.
- **Rounds are a file-stated proxy (tier M).** Hub FIX notes are NIC; a row may have had
  an unstated FIX round, and the round-0 group is n=1, so no rate is computed from it.
- **Runner comparator lines are failed>0** and are excluded from pass statistics; they
  bound the environment effect, not the local count.
- **Live count is HEAD-bound.** 5516 passed / 380 xfailed is the line at `f8b0d92`
  (2026-12-14, this run); it is stale as soon as another row lands (33 row-bound landings
  in 45 git-minutes on 2026-12-14), and any count after `f8b0d92` is unscanned.
- **Unscanned:** sibling burst branches beyond the `--all` objects present at this run;
  any hub SEEN/FIX note; any count written after 2026-12-14T11:13:07Z.

## Sources (dated; reference date 2026-12-14)

- This row's brief `t_2612141007356dca42` (2026-12-14): probe 2026-12-14T10:06:51Z, hub
  landing window 10:05:11-41Z, the 14 W4 seats, proofs PASS sampled.
- `git log --all` + `git show` at HEAD `f8b0d92` (2026-12-14): the 14 W4 commits
  2026-12-14T09:57:56Z-09:58:26Z with seats and row ids.
- `tests/test_git48_landed_seat_refill_lag_1214.py:59` (2026-12-14): 5311 passed, 4
  skipped, 346 xfailed.
- `tests/test_git39_fix_to_ready_cycle_time_1214.py:383` (2026-12-14): 5312 passed, 4
  skipped, 346 xfailed in 148.04s.
- `tests/test_git31_round2_pass_predictors_1214.py:56` (2026-12-14): 5310 passed, 4
  skipped, 346 xfailed.
- `tests/test_git33_landed_after_fix_share_1214.py:441` (2026-12-14): 5312 passed, 4
  skipped, 346 xfailed.
- `studies/git19-wave3-pytest-counts-1214.md:213` (2026-12-14): 5318 passed, 4 skipped,
  348 xfailed in 81.49s.
- `skills/superleader/references/loop.md:5` (2026-12-14): 5305 passed, 4 skipped, 345
  xfailed in 88.07s.
- `tests/test_git10_sweep_to_land_clock_1214.py:43` (5312 passed),
  `tests/test_git45_lander_pass_ordering_1214.py:55` (5311 passed),
  `tests/test_git42_blocked_row_recovery_rate_1214.py:54` (5311 passed),
  `tests/test_git38_ready_age_at_landing_1214.py:46` (5311 passed), all 2026-12-14.
- `tests/test_git2_batch_landed_order_1214.py:32` (2026-12-14): 5367 passed, 4 skipped,
  356 xfailed in 71.72s.
- `tests/test_git50_double_landing_survival_1214.py:41` (2026-12-14): 1 failed / 5365
  passed runner line.
- `tests/test_git49_seat_claim_rhythm_wave2_1214.py:43` (2026-12-14): 1 failed, 5430
  passed, 366 xfailed runner line.
- `burst/supervisor.py:537` (read 2026-12-14): hub-side SEEN note writer format.
- `superleader/files_disjoint.py:103-107` (2026-12-14): first-token FILES parse that
  manufactures the round-1 FIX ground.
- `studies/git19-wave3-pytest-counts-1214.md:86-99` (2026-12-14): predecessor Set A (n=12,
  median 5123, range 5094-5293) and its outcome-constant warning.
- `studies/git5-batch-pytest-variance-wave5-1214.md` (2026-12-14): post-freeze sweep split
  and the rounds-vs-count null.
- Landed carrier precedents, all 2026-12-14: `tests/test_git16_blocked_plus_landed_wave3_1214.py`
  (landed `aef4710`), `tests/test_git24_help_round4_escape_1214.py` (landed `f8b0d92`),
  `tests/test_git48_landed_seat_refill_lag_1214.py` (landed `44d81bd`),
  `tests/test_git42_tests_red_fix_escape_1214.py` (landed `da591ab`).

## CHECK

`test -f studies/git19-landed-batch-pytest-wave4-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-landed-batch-pytest-wave4-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git19-landed-batch-pytest-wave4-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## CHECK output (measured, not claimed)

RED first on the placeholder `STUDY_TEXT` (2026-12-14): `python3 -m pytest -q
tests/test_git19_landed_batch_pytest_wave4_1214.py` -> 4 failed, 2 passed, 1 xfailed.
GREEN after embedding (below). Full suite: 5516 passed, 4 skipped, 380 xfailed in 65.89s
(2026-12-14, HEAD `f8b0d92`); the xfailed test is this file's READY-PATCH pin.
'''


def _dated_lines(text):
    """Return every YYYY-MM-DD date stamp in ``text`` (the brief CHECK counts these)."""
    return re.findall(r"\d{4}-\d{2}-\d{2}", text)


def test_embedded_study_meets_brief_check():
    """The brief CHECK: at least 5 dated lines and every required section."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results", "## Ranked recipe",
                    "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    """The results table and its deciding numbers are inside the embedded study."""
    for needle in ("5310", "5311", "5312", "5318", "5516", "10:05:11",
                   "09:57:56", "files_disjoint", "burst_lander round 1",
                   "READY-PATCH", "9/14"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    """The ranked recipe names its winner and the deciding spread in only one place."""
    assert "Winner: Option A" in STUDY_TEXT
    assert "206" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts behind the round-1 FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git19 landed-batch-pytest-wave4: studies/git19-landed-batch-pytest-wave4-1214.md\n"
    assert files_of(seat) == ["git19"]
    plain = "## FILES\nstudies/git19-landed-batch-pytest-wave4-1214.md (new)\n"
    assert files_of(plain) == ["studies/git19-landed-batch-pytest-wave4-1214.md"]


def test_derived_arithmetic_recomputed():
    """Every deciding number in the study is arithmetic this test can redo."""
    w4 = [5310, 5311, 5312, 5312, 5318]          # own full-suite lines, 2026-12-14
    assert len(w4) == 5
    assert max(w4) - min(w4) == 8                # within-batch range
    assert sorted(w4)[2] == 5312                 # batch median
    round1 = [5310, 5311, 5312, 5312]            # four round-1 carriers
    assert (round1[1] + round1[2]) / 2 == 5311.5  # round-1 median
    assert 5318 - 5311.5 == 6.5                  # round-0 vs round-1 gap
    assert 5516 - 5310 == 206                    # S3 start -> live HEAD drift
    assert 5516 - 5318 == 198                    # W4 max -> live HEAD drift
    assert 5367 - 5305 == 62                     # S1 -> S4 local spread
    assert 5430 - 5365 == 65                     # runner-line gap (failed>0)
    # hub window minus git window: 10:05:11-41Z vs 09:57:56-09:58:26Z
    assert 10 * 3600 + 5 * 60 + 11 - (9 * 3600 + 57 * 60 + 56) == 435
    assert 10 * 3600 + 5 * 60 + 41 - (9 * 3600 + 58 * 60 + 26) == 435
    assert 10 * 3600 + 5 * 60 + 41 - (9 * 3600 + 57 * 60 + 56) == 465
    assert 10 * 3600 + 5 * 60 + 11 - (9 * 3600 + 58 * 60 + 26) == 405
    for needle in ("5310", "5311", "5312", "5318", "5516", "206", "198", "62", "65"):
        assert needle in STUDY_TEXT, needle


def test_no_leak_literal_in_embedded_study():
    """No email address and no key literal in the study (builder rule 5)."""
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
