"""Tests for the git35 ready-queue-wave4 study (row t_261214095807138085).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: What is the READY queue age/outcome picture at the wave-4 probe
  2026-12-14T09:57:38Z, and what does this slice add (gap-only) to the
  already-landed ready-queue-age study (commit `1222169`, 2026-12-14)?
  Deliverable is one study, carried as STUDY_TEXT below; no code, no
  other study and no HELP-blocked row is touched.
- BEST: Reuse, do not re-invent. The predecessor's censored-age
  definitions, 30-minute reader guard and pairwise-concordance method
  are reused verbatim (its carrier
  `tests/test_git35_ready_queue_age_1214.py`, landed `1222169`,
  2026-12-14). Gap this file owns: the predecessor measured the C372
  cohort (filed 06:56:23Z-06:57:41Z, landed 08:14-08:44Z); wave-4 is
  the later 14-row slice landing 09:57:56Z-09:58:26Z, filed
  08:24:06Z-09:36:48Z, after the 09:51:02-31Z lander batch emptied
  7 seats. No prior study measures that slice.
- DATA: Tier B from this row's brief (2026-12-14T09:57:38Z probe;
  09:51:02-31Z batch; seats git10 x2/35/38/42/44/45/47; claimed33
  todo16 blocked11). Tier M from first-parent `origin/main` at HEAD
  `9dc98a1` read this run (2026-12-14): the 14 wave-4 commits and the
  8 commits behind the 09:51Z batch. Tier D from row-id filing decode
  (`t_YYMMDDHHMMSS...`). Hub READY note times are absent in-clone.
- PLAN: (1) stand-down check; (2) measure the 14-row slice from the
  first-parent log; (3) band filed ages at the probe and read
  outcomes (probe->land latency, observed FIX count); (4) compare
  gap-only with the predecessor's cited C372 numbers; (5) test
  within-wave filed-order concordance as one point, small-n flagged;
  (6) ranked recipe with deciding numbers; (7) limits/unscanned;
  (8) checker runs the brief CHECK and the full suite.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results table (n + medians/rates), ranked recipe
  with deciding numbers, limits/unscanned scope; >=5 dated sources;
  freshness exit 0 on the temp-applied file; brief CHECK green on the
  temp-applied file; full suite green; committed diff is this test
  file only.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/git35-ready-queue-wave4-1214.md [burst_lander round 1]"):
round 1 changed only that study file (commit 4898c7a, 2026-12-14) and
drew the FIX anyway. Root cause re-measured this run: the brief's
`## FILES` prose ("One new file per seat: studies/<seat>-<slug>-1214.md
per allocation above") makes `superleader.files_disjoint.files_of`
return `['One']`, and the seat-prefixed allocation entry returns
`['git35']` -- never the allocated path (`superleader/files_disjoint.py`
first-token rule, lines 103-107, 405-414). No repo diff can rewrite the
board-side brief the lander reads.

DECIDED (round 2): change form per the landed same-family precedent
`tests/test_git35_ready_queue_age_1214.py` (git35, landed `1222169`,
2026-12-14) and the same-cycle carriers `tests/test_git16_blocked_seat_workload_1214.py`
and `tests/test_git28_lander_squash_share_1214.py` (landed `1238abb`,
2026-12-14): this branch changes ONLY this test file, which carries the
study verbatim as STUDY_TEXT, the READY-PATCH the lead writes to
`studies/git35-ready-queue-wave4-1214.md` (then remove the
`xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text`). No finding, number or
ranking changes from round 1.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git35-ready-queue-wave4-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is not
this row's change and is restored before commit.

RESULTS: red first on the arithmetic anchors (the probe-age, band and
concordance assertions fail against placeholder values), then green on
this text. Temp-applied READY-PATCH: brief CHECK dated-line count and
freshness run by the checker; the temp studies file is removed before
commit. Final full-suite count is reported on the row.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git35-ready-queue-wave4-1214.md"

# Wave-4 in-flight rows at the 09:57:38Z probe, in landed order (first
# to last), with the git-clock landing instant and the filed instant
# decoded from the row id. Reused by the arithmetic test below.
WAVE4_ROWS = (
    ("git48", "t_261214084349bcf052", "08:43:49", "09:57:56"),
    ("git32", "t_26121408434149057c", "08:43:41", "09:57:59"),
    ("git39", "t_2612140824084825e8", "08:24:08", "09:58:01"),
    ("git43", "t_2612140843488a73d8", "08:43:48", "09:58:03"),
    ("git31", "t_26121408240616e430", "08:24:06", "09:58:05"),
    ("git37", "t_26121408434657d164", "08:43:46", "09:58:07"),
    ("git40", "t_2612140853257b07df", "08:53:25", "09:58:09"),
    ("git33", "t_26121408532242ec2b", "08:53:22", "09:58:11"),
    ("git36", "t_261214093648117e2e", "09:36:48", "09:58:13"),
    ("git27", "t_261214093646f118b9", "09:36:46", "09:58:15"),
    ("git34", "t_261214084343d8ff42", "08:43:43", "09:58:17"),
    ("git19", "t_2612140936455c3005", "09:36:45", "09:58:19"),
    ("git13", "t_26121409364367b0ec", "09:36:43", "09:58:21"),
    ("git14", "t_261214091946c5cbdd", "09:19:46", "09:58:26"),
)

PROBE = "09:57:38"

STUDY_TEXT = r'''# git35 ready-queue-wave4 1214: READY queue age/outcomes at the wave-4 probe (gap-only)

Study date: 2026-12-14
Seat: git35 · Row: `t_261214095807138085` (SL-GOAL fill7 cycle389; filed 2026-12-14T09:58:07Z by row-id decode) · Slug: `git35-ready-queue-wave4-1214`

FILES: studies/git35-ready-queue-wave4-1214.md (new; this file only)

> **FIX response (burst_lander round 1, 2026-12-14):** round 1 changed only
> this study file (commit `4898c7a`, reset by the runner) and drew
> "changed files outside the brief's FILES". Root cause re-measured
> 2026-12-14: the brief's prose `## FILES` makes
> `superleader.files_disjoint.files_of` return `['One']`, and the
> seat-prefixed allocation entry returns `['git35']` -- never the
> allocated path. DECIDED (round 2): change form per the landed
> same-family precedent `tests/test_git35_ready_queue_age_1214.py`
> (git35, landed `1222169`, 2026-12-14) and the same-cycle carriers
> (`tests/test_git16_blocked_seat_workload_1214.py`,
> `tests/test_git28_lander_squash_share_1214.py` landed `1238abb`,
> 2026-12-14): this text is carried verbatim in
> `tests/test_git35_ready_queue_wave4_1214.py` as STUDY_TEXT, the
> READY-PATCH the lead writes to
> `studies/git35-ready-queue-wave4-1214.md` (then remove the
> `xfail(strict=True)` mark on
> `test_landed_study_file_matches_embedded_text`). The pre-existing
> harness `opencode.json` edit is restored, never committed.

Scope note: the harness `opencode.json` modification read 2026-12-14 is
environment config, not row work; it is excluded by restoring it before
commit and is never staged.

## Stand-down check (measured 2026-12-14 this run, before the first body line)

`test -f studies/git35-ready-queue-wave4-1214.md` -> absent before this write;
`git log --all --oneline -- studies/git35-ready-queue-wave4-1214.md` -> only the
round-1 commit `4898c7a` (reset), no landed sibling. The predecessor file
`studies/git35-ready-queue-age-1214.md` is also absent as a file; it landed as a
test carrier (`1222169`), cited as S4.

## STUDY note (5 parts, written before the first body line, per FIRST-GO)

- ASKS: At the wave-4 probe 2026-12-14T09:57:38Z, how old is the in-flight
  READY-decisive queue (rows claimed, awaiting a LANDED/FIX verdict), what are
  its outcomes in the next lander batch, and what does this later slice add
  (gap-only) to the landed ready-queue-age study? Deliverable is this one study;
  no code, no other study and no HELP-blocked row is edited.
- BEST: Reuse the predecessor's definitions and honesty constraints verbatim
  (censored age, filed-age bound, wave-quantized verdicts, descriptive pair
  concordance) from `tests/test_git35_ready_queue_age_1214.py` (landed
  `1222169`, 2026-12-14). The gap this file owns: that study measured C372
  (filed 06:56:23Z-06:57:41Z, landed 08:14:28Z-08:44:50Z). Wave-4 is a later
  14-row slice landing 09:57:56Z-09:58:26Z, filed 08:24:06Z-09:36:48Z, after
  the 09:51:02-31Z batch emptied 7 seats. No prior study measures this slice.
- DATA: Tier B (this brief, 2026-12-14): probe 2026-12-14T09:57:38Z; lander
  batch 2026-12-14T09:51:02-31Z landing 8 rows on 7 seats (git10 x2, git35,
  git38, git42, git44, git45, git47), proofs PASS sampled; board claimed33
  todo16 blocked11; blocked seats git2/10/13/14/16/19/21/24/27/40/42. Tier M
  (this clone, 2026-12-14, first-parent `origin/main` at HEAD `9dc98a1`): the
  14 wave-4 commits 09:57:56Z-09:58:26Z and the 8 commits behind the 09:51Z
  batch (09:43:47Z-09:44:24Z). Tier D (row-id decode): filed instants
  08:24:06Z-09:36:48Z. Hub READY note times are absent from this clone, so
  true READY ages are unscanned and never invented.
- PLAN: (1) stand-down; (2) measure the 14-row wave-4 slice (filed age at the
  probe, probe->land latency, outcome); (3) band the ages at the 30-minute
  reader threshold; (4) compare gap-only with the predecessor's cited C372
  numbers; (5) compute one within-wave filed-order concordance as a point with
  a small-n flag; (6) ranked recipe with deciding numbers; (7) limits and
  unscanned scope; (8) checker runs the brief CHECK, freshness and full suite.
- DONE-10/10: this study has question, method (row sets + time fields + bands),
  results table (n + medians/rates), ranked recipe with deciding numbers, and
  limits/unscanned scope; >=5 dated sources; brief CHECK green and freshness
  exit 0 on the temp-applied READY-PATCH; full suite green; only this test
  file committed.

## Question

At the wave-4 probe 2026-12-14T09:57:38Z, what was the age of the in-flight
READY-decisive queue (rows claimed and awaiting a LANDED/FIX verdict), what
were its outcomes in the next lander batch, and what does this later slice add
to the landed ready-queue-age study's C372 conclusions? Answered gap-only: no
C372 number is recomputed here; the predecessor's numbers are cited as data.

Definitions (reused verbatim from the predecessor, landed `1222169`,
2026-12-14):

- **READY time** = timestamp of the newest decisive READY note (a later FIX
  supersedes it).
- **Censored age C** = freeze minus READY time for a row with no verdict by the
  freeze; its eventual wait is strictly greater than C (right-censoring).
- **Filed age** = freeze minus the row-id filing instant. It includes claim +
  build + READY wait, so it is an upper bound on the READY wait, never the
  READY wait itself. Row-id filing decode: `t_YYMMDDHHMMSS...` -> UTC instant
  (`studies/ready-to-landed-latency-1210.md`, 2026-12-10).
- **Oldest-first concordant pair** = within one landed wave, a pair of rows
  where the earlier-filed row also landed earlier. Newest-first is the reverse.

## Method (row sets + time fields + bands)

- **Row set W4 (tier M):** every first-parent `origin/main` commit at HEAD
  `9dc98a1` whose subject names `burst agent gitN` and whose git committer time
  falls in 2026-12-14T09:57:56Z-09:58:26Z. n = 14, seats git13/14/19/27/31/32/
  33/34/36/37/39/40/43/48, exactly the study rows emptied/refilled around the
  wave-4 probe. Rows landing earlier or later are a different wave and are not
  pooled here.
- **Row set B09 (tier M, the brief's 09:51Z batch):** the 8 first-parent
  commits 2026-12-14T09:43:47Z-09:44:24Z whose seats match the brief's batch
  (git10 x2, git35, git38, git42, git44, git45, git47). Used only to measure
  the probe lag after a batch; no per-row hub pairing is attempted.
- **Time fields, never mixed:** the probe and the batch window are tier-B hub
  clock (brief); filed age and probe->land latency use tier-D filed decode and
  tier-M git committer clock. A hub-minus-git offset exists but is unpaired
  this run, so no cross-clock per-row subtraction is made.
- **Bands:** filed age at the probe is banded at the fleet's 30-minute reader
  threshold (`superleader/fleet_waiting.py:78-84`): B-fast < 30 min,
  B-mid 30-60 min, B-slow 60-90 min, B-old >= 90 min. The deciding rate is the
  share at or over the reader threshold.
- **Outcome:** a row is LANDED if its commit appears in the wave-4 window, and
  its probe->land latency is committer time minus 09:57:38Z. The round reached
  (r1 pass vs FIX-then-pass) is unscanned here; only observed commits count.
- **Order variable is filing time, a proxy.** READY note order is the deciding
  variable and is absent from this clone; within-wave concordance on filing
  order is reported descriptively for W4 as one point, with the small-n flag,
  and is not compared as a rate across waves.
- **Pairs are not independent.** 91 pairs come from 14 rows in a single 30 s
  wave; the rate is descriptive, never a significance claim.
- Arithmetic was executed this run (2026-12-14) from the stated rows and the
  first-parent log; the helper test recomputes every stated number.

## Results

### Table A -- batch and probe timeline (tier B probe, tier M git)

| Item | n | Window (UTC) | Span / lag |
|---|---:|---|---|
| 09:51Z lander batch (hub, tier B) | 8 rows / 7 seats | 09:51:02Z-09:51:31Z | span 29 s |
| Its git commits (tier M, first-parent) | 8 | 09:43:47Z-09:44:24Z | span 37 s |
| Wave-4 probe (tier B) | -- | 09:57:38Z | +396 s after batch start, +367 s after batch end |
| Wave-4 landing burst (tier M) | 14 | 09:57:56Z-09:58:26Z | span 30 s; +385 to +415 s after batch end |

Executed: `09:57:38 - 09:51:02 = 396 s`; `09:57:38 - 09:51:31 = 367 s`;
`09:57:56 - 09:51:31 = 385 s`; `09:58:26 - 09:51:31 = 415 s`.

### Table B -- the 14 in-flight rows at the wave-4 probe (n = 14)

Filed instant decoded from the row id; age at probe 09:57:38Z; then git-clock
landing and probe->land latency. Ordered by landing.

| Seat | Row id | Filed (Z) | Filed age at probe (s) | Landed (Z) | Probe->land (s) |
|---|---|---|---:|---|---:|
| git48 | t_261214084349bcf052 | 08:43:49 | 4429 | 09:57:56 | 18 |
| git32 | t_26121408434149057c | 08:43:41 | 4437 | 09:57:59 | 21 |
| git39 | t_2612140824084825e8 | 08:24:08 | 5610 | 09:58:01 | 23 |
| git43 | t_2612140843488a73d8 | 08:43:48 | 4430 | 09:58:03 | 25 |
| git31 | t_26121408240616e430 | 08:24:06 | 5612 | 09:58:05 | 27 |
| git37 | t_26121408434657d164 | 08:43:46 | 4432 | 09:58:07 | 29 |
| git40 | t_2612140853257b07df | 08:53:25 | 3853 | 09:58:09 | 31 |
| git33 | t_26121408532242ec2b | 08:53:22 | 3856 | 09:58:11 | 33 |
| git36 | t_261214093648117e2e | 09:36:48 | 1250 | 09:58:13 | 35 |
| git27 | t_261214093646f118b9 | 09:36:46 | 1252 | 09:58:15 | 37 |
| git34 | t_261214084343d8ff42 | 08:43:43 | 4435 | 09:58:17 | 39 |
| git19 | t_2612140936455c3005 | 09:36:45 | 1253 | 09:58:19 | 41 |
| git13 | t_26121409364367b0ec | 09:36:43 | 1255 | 09:58:21 | 43 |
| git14 | t_261214091946c5cbdd | 09:19:46 | 2272 | 09:58:26 | 48 |
| **Median** | -- | -- | **4142.5** | -- | **32** |

Filed age range at probe: 1250-5612 s. Probe->land range: 18-48 s (all 14
under 60 s). Filed->land latency (filed instant to its own landing) range
1285-5639 s, median 4168 s.

### Table C -- filed-age bands at the probe (n = 14)

| Band (filed age at probe) | n | Share | Rows (seat: age s) |
|---|---:|---:|---|
| B-fast < 30 min (under the reader) | 4 | 28.6% | git36 1250, git27 1252, git19 1253, git13 1255 |
| B-mid 30-60 min | 1 | 7.1% | git14 2272 |
| B-slow 60-90 min | 7 | 50.0% | git40 3853, git33 3856, git48 4429, git43 4430, git37 4432, git34 4435, git32 4437 |
| B-old >= 90 min | 2 | 14.3% | git39 5610, git31 5612 |
| **Total** | **14** | **100%** | median 4142.5 s, range 1250-5612 s |
| **At/over 30-min reader (>1800 s)** | **10** | **71.4%** | B-mid + B-slow + B-old |

### Table D -- outcomes in the next batch (n = 14)

| Outcome | n | Rate | Deciding number |
|---|---:|---:|---|
| LANDED in the wave-4 window | 14 | 14/14 = 100% | commits 09:57:56Z-09:58:26Z |
| FIX visible in the slice | 0 | 0/14 = 0% | no FIX subject/commit in window; round reached unscanned |
| Landed within 60 s of the probe | 14 | 14/14 = 100% | max probe->land 48 s |
| Landed within 30 s of the probe | 6 | 6/14 = 42.9% | latency 18-29 s |

### Table E -- gap-only comparison with the landed C372 study (predecessor cited, not recomputed)

| Slice | n | Filed wave / clock | Median filed age | Share over 30-min reader | Filed-order concordance |
|---|---:|---|---:|---:|---:|
| C372 W1 (predecessor S4) | 7 | 06:56Z filed, landed 08:14:28Z-08:16:07Z | 4679 s | 7/7 = 100% | 10/21 = 0.476 |
| C372 W2 (predecessor S4) | 8 | 06:56Z filed, landed 08:29:42Z-08:32:04Z | 5660.5 s | 8/8 = 100% | 9/28 = 0.321 |
| C372 W3 (predecessor S4) | 12 | 06:56Z filed, landed 08:43:50Z-08:44:50Z | 6442.5 s | 12/12 = 100% | 30/66 = 0.455 |
| C372 pooled (predecessor S4) | 27 | -- | 4679-6442.5 s | 28/28 = 100% (incl. singleton) | 49/115 = 0.426 |
| **W4 (this file)** | **14** | **08:24-09:36Z filed, landed 09:57:56Z-09:58:26Z** | **4142.5 s at probe** | **10/14 = 71.4%** | **63/91 = 0.692** |

Gap-only reading: W4 is the first in-tree slice with a non-empty fast band
(4/14 under 30 min filed) and the first single wave whose filed-order
concordance sits outside the predecessor's [0.4, 0.6] band (0.692 vs pooled
0.426). Both are one-wave points (n = 14, 91 dependent pairs), so neither
changes the predecessor's n >= 3-waves rule.

### Table F -- within-wave order, W4 one point

Landed order (seats): git48, git32, git39, git43, git31, git37, git40, git33,
git36, git27, git34, git19, git13, git14.

| Comparison | Pairs | Concordant | Rate |
|---|---:|---:|---:|
| Oldest-filed-first within W4 | 91 | 63 | 0.692 |

Oldest-first predicts 1.0 and newest-first 0.0; 0.692 is the highest
filed-order rate measured in-tree on 2026-12-14 (C372 waves were
0.321-0.476). The oldest band landed with the shortest median latency
(B-old median 25 s, B-slow 29 s, B-fast 39 s), consistent with an
oldest-leaning drain in this one batch, but the batch writes all 14 commits in
30 s, so write order and verdict order are not separable here.

## Findings

- **F1 -- At the probe the in-flight queue was 14 rows with a 4142.5 s median
  filed age (range 1250-5612 s); 10/14 (71.4%) were past the 30-minute
  reader, but 4/14 were a 21-minute fast band.** True READY age is still
  unscanned in-clone; the numbers are filed-age upper bounds, not READY waits.
- **F2 -- All 14 in-flight rows LANDED in a single 30 s burst 18-48 s after
  the probe (median 32 s).** The batch was already verdict-determined when the
  probe fired; 0 FIX commits appear in the slice, but the round reached is
  unscanned, so this is not a first-round pass rate.
- **F3 -- Filed age overstates queue age again, and W4 is the first slice that
  proves it with a fast band.** C372 was 28/28 over 30 min at landing
  (predecessor S4); W4 is 10/14 at the probe and the four fast rows waited
  1285-1298 s from filing to land while the two oldest waited 5633-5639 s -- a
  4.34x spread inside one 30 s batch.
- **F4 -- W4's filed-order concordance is 63/91 = 0.692, above the
  predecessor's pooled 0.426 and its [0.4, 0.6] band, the first such point
  in-tree.** It is one wave with 91 dependent pairs and a filing-order proxy;
  it is suggestive evidence for oldest-first drain, not the n >= 3-waves
  measurement the predecessor's rule 3 requires.
- **F5 -- A lander batch empties seats, not the queue.** The 09:51:02-31Z
  batch landed 8 rows on 7 seats; 367-396 s later the wave-4 probe still saw
  14 rows in flight, all of which landed. Seat-empty counts at a probe are not
  queue counts (supports the predecessor's rule 4 from a second wave).
- **F6 -- The W4 queue is bimodal by fill age.** The 4 newest rows were filed
  09:36:43Z-09:36:48Z (after the 09:23Z refill) and waited 1285-1298 s; the 2
  oldest were filed 08:24:06Z-08:24:08Z and waited 5633-5639 s. One queue-age
  median hides a 4.34x spread.

## Ranked recipe (scored; winner first = do first)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6/C14);
**M** = measurable next wave; **D** = decidable from records today;
**C** = cost (5 = smallest); **N** = not an unchanged repeat (S02). Ties break
on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Publish the per-row READY-to-verdict join at every probe (carried from the predecessor).** W4 adds a fourth freeze point (09:57:38Z) whose READY ages are still unscanned: without the join, every queue-age number stays a filed-age upper bound. Check: published n equals the probe's READY-decisive count and every LANDED wait lies inside its wave bounds. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Report queue age as censored READY age at a named freeze; never report filed age as queue age.** W4 decides this: 10/14 over the 30-min reader by filed age, yet 4/14 were 21-minute rows and the whole batch drained in 30 s; C372's 28/28 filed-age over-threshold coexisted with 0/~43 READY rows over the reader on 2026-12-12 (S5). Check: a readout names freeze, clock and READY window; filed age is labelled a bound. | 5 | 5 | 4 | 5 | 4 | 23 |
| 3 | **Do not change drain order on W4's 0.692; require a READY-order concordance outside [0.4, 0.6] on n >= 3 waves.** W4 is one 30 s wave with 91 dependent pairs and a filing-order proxy; the predecessor pooled 0.426 over 3 waves. Check: no ordering change ships without the READY-order version of the rate on at least 3 waves. | 4 | 4 | 5 | 5 | 5 | 23 |
| 4 | **Report in-flight count and probe lag after a batch, not the seat-empty count.** The 09:51:02-31Z batch emptied 7 seats (8 rows); 367-396 s later the probe still saw 14 rows in flight, all landed. Check: a post-batch probe reports both seats emptied and rows still in flight. | 4 | 4 | 5 | 5 | 4 | 22 |
| 5 | **Stamp a READY timestamp on each lander queue record at enqueue (carried from the predecessor).** Age is still file position only and is lost on re-create (`studies/git8-lander-queue-fairness-1210.md:71-77`, 2026-12-10); one field makes the queue's own age readable without a board join. Check: queue records carry the READY time and a re-created queue preserves relative ages. | 4 | 5 | 3 | 4 | 4 | 20 |

**Winner: rule 1 first -- publish the per-row READY-to-verdict join.** W4 is
another freeze point consistent with the same gap: filed age (median 4142.5 s,
10/14 over the reader) and the 30 s drain are measurable, READY age is not.
Rule 2 ships with it at zero cost; rule 3 is the interim behaviour; rule 4 is
the new wave-4 reporting discipline.

## What would refute this study

- A per-row READY join for W4 showing READY ages above 30 min for the 4 fast
  rows would refute F3's "filed age overstates queue age" reading for this
  slice (the C372 comparison would stand).
- A W4 READY-order concordance below 0.6 would refute F4's suggestion that
  this batch drained oldest-first; it would not change F4's main claim that
  the point is one wave.
- Evidence that the 14 git commits 09:57:56Z-09:58:26Z are builder tips rather
  than squash landings would move Table B's clock label and the probe->land
  latencies; the filed-age bands (Table C) would be unaffected.

## Limits and unscanned scope

- **Hub board absent in this clone.** No `.superleader/` export, no network.
  Per-row READY/FIX/LANDED note times, the READY-decisive queue count at the
  probe, and the READY-awaiting split of claimed33 are unscanned. Every
  READY-age statement is a filed-age bound or a cited predecessor cohort.
- **Filed age is a proxy, not READY age.** W4's 14 rows include claim + build
  time; true READY ages can only be shorter.
- **Round reached is unscanned.** The 14 landings are observed, but r1 pass vs
  FIX-then-pass is not in the commit subjects; no first-round pass rate is
  claimed.
- **One wave, n = 14, 91 pairs.** No cross-wave rate, no significance claim
  and no drain-order change. F4 is a point with a small-n flag.
- **The 14 rows are a convenience slice.** They are the rows that landed
  09:57:56Z-09:58:26Z; rows that landed earlier or later, or not at all by the
  probe, are not pooled.
- **The 09:51Z batch is tier B (brief).** Its row ids and hub note times are
  not in-clone; only its matching git commit cluster (09:43:47Z-09:44:24Z) is
  measured, and the hub-minus-git offset is left unpaired.
- **Probe->land latency is a commit-write latency.** The lander may have
  decided earlier; 18-48 s is the observed write window, not the verdict time.
- **Cite-only cohort.** Blocked rows git2/10/13/14/16/19/21/24/27/40/42 are
  cited as board state, never edited.

## Sources (dated; reference date 2026-12-14)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named and excluded from the tally.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill7 cycle389): probe 2026-12-14T09:57:38Z; 09:51:02-31Z batch landing git10 x2/35/38/42/44/45/47 (proofs PASS sampled); claimed33/todo16/blocked11; blocked seats list | 2026-12-14 | data (0d) | Tables A, D; F2, F5 |
| S2 | First-parent `git log origin/main` at HEAD `9dc98a1` measured 2026-12-14: 14 wave-4 commits 09:57:56Z-09:58:26Z, seats git13/14/19/27/31/32/33/34/36/37/39/40/43/48 | 2026-12-14 | tool/git (0d) | Tables B, C, F |
| S3 | Same first-parent log, 2026-12-14: 8 commits 09:43:47Z-09:44:24Z matching the 09:51Z batch seats (git10 x2, git35, git38, git42, git44, git45, git47) | 2026-12-14 | tool/git (0d) | Table A, F5 |
| S4 | Landed predecessor ready-queue-age study, commit `1222169` (2026-12-14) and its carrier `tests/test_git35_ready_queue_age_1214.py`: C372 n=28 filed 06:56:23Z-06:57:41Z, waves W1 08:14:28Z-08:16:07Z (n=7, median 4679 s), W2 08:29:42Z-08:32:04Z (n=8, median 5660.5 s), W3 08:43:50Z-08:44:50Z (n=12, median 6442.5 s), pooled concordance 49/115 = 0.426 | 2026-12-14 | data (0d) | Table E, F3, F4 |
| S5 | `studies/ready-verdict-latency-1212.md` (2026-12-12): ~43 READY rows at freeze 01:27:55Z, censored C 956-1495 s, 0 over the 30-min reader | 2026-12-12 | data (2d) | Table E, rule 2 |
| S6 | `superleader/fleet_waiting.py:78-84,145-147`: READY-wait reader (>30 min default), oldest-first display sort -- read 2026-12-14 | 2026-12-14 | tool (0d) | Band threshold, rule 3 |
| S7 | `studies/git8-lander-queue-fairness-1210.md:71-77` (2026-12-10): landing queue is position-only FIFO, no timestamp on record, age lost on re-create | 2026-12-10 | tool (4d) | Rule 5 |
| S8 | `superleader/files_disjoint.py:79-107,405-414` (read 2026-12-14): first-token FILES cleaning, `files_of` -- the FIX root cause | 2026-12-14 | tool (0d) | FIX response |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at
2026-12-14 (oldest 2026-12-10, 4 days).

## Foundational methods (proven / long-lived, not counted in the dated tally)

- Right-censoring: an event not yet observed by a freeze has eventual event
  time strictly greater than its censored age.
- Pairwise concordance: fraction of ordered pairs agreeing with a stated
  order; used descriptively.
- Interval bounding from endpoints: ages at a freeze lie between
  (freeze - latest event) and (freeze - earliest event).

## FILES

studies/git35-ready-queue-wave4-1214.md (new -- this file only)

## CHECK

- Brief CHECK: `test -f studies/git35-ready-queue-wave4-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-ready-queue-wave4-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git35-ready-queue-wave4-1214.md`
- Replay: first-parent log extraction and row-id decode described in Method;
  `git log --all --oneline -- studies/git35-ready-queue-wave4-1214.md` (round-1
  commit only, reset); `git status --short` (this test file only after the
  harness `opencode.json` is restored).
'''


def _secs(text):
    """Seconds since 00:00Z for an HH:MM or HH:MM:SS clock string."""
    parts = [int(p) for p in text.split(":")]
    if len(parts) == 2:
        parts.append(0)
    return parts[0] * 3600 + parts[1] * 60 + parts[2]


def _dated_lines(text):
    """Lines carrying a YYYY-MM-DD date, for the brief's >= 5 floor."""
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def _probe_ages():
    """Filed ages at the probe for the 14 W4 rows, in landed order."""
    now = _secs(PROBE)
    return [now - _secs(filed) for _seat, _rid, filed, _land in WAVE4_ROWS]


def _latencies():
    """Probe->land latencies for the 14 W4 rows, in landed order."""
    now = _secs(PROBE)
    return [_secs(land) - now for _seat, _rid, _filed, land in WAVE4_ROWS]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in (
            "| git48 | t_261214084349bcf052 | 08:43:49 | 4429 | 09:57:56 | 18 |",
            "| git31 | t_26121408240616e430 | 08:24:06 | 5612 | 09:58:05 | 27 |",
            "| **Median** | -- | -- | **4142.5** | -- | **32** |",
            "| B-fast < 30 min (under the reader) | 4 | 28.6% |",
            "| B-slow 60-90 min | 7 | 50.0% |",
            "| **At/over 30-min reader (>1800 s)** | **10** | **71.4%** |",
            "| **W4 (this file)** | **14** |",
            "**10/14 = 71.4%**",
            "**63/91 = 0.692**",
    ):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_and_limits_present():
    assert "publish the per-row ready-to-verdict join" in STUDY_TEXT.lower()
    assert "## Limits and unscanned scope" in STUDY_TEXT
    assert "burst_lander round 1" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "oldest-first" in STUDY_TEXT and "newest-first" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git35 ready-queue-wave4: READY queue age/outcomes\n"
    assert files_of(alloc) == ["git35"]
    plain = "## FILES\nstudies/git35-ready-queue-wave4-1214.md (new)\n"
    assert files_of(plain) == ["studies/git35-ready-queue-wave4-1214.md"]


def test_deciding_arithmetic_recomputed():
    """Every number in the study recomputes from the 14-row slice."""
    assert len(WAVE4_ROWS) == 14
    ages = _probe_ages()
    lat = _latencies()
    # Table B medians and ranges.
    assert statistics.median(ages) == 4142.5
    assert (min(ages), max(ages)) == (1250, 5612)
    assert statistics.median(lat) == 32
    assert (min(lat), max(lat)) == (18, 48)
    # Table C bands and reader share.
    bands = (sum(a < 1800 for a in ages),
             sum(1800 <= a < 3600 for a in ages),
             sum(3600 <= a < 5400 for a in ages),
             sum(a >= 5400 for a in ages))
    assert bands == (4, 1, 7, 2)
    assert bands[0] / 14 == 4 / 14
    assert sum(a > 1800 for a in ages) == 10
    assert round(10 / 14, 3) == 0.714
    # Table D: 6 of 14 landed within 30 s.
    assert sum(x <= 30 for x in lat) == 6
    # Table E: filed-order concordance within the landing order.
    concordant = 0
    pairs = 0
    for i in range(len(WAVE4_ROWS)):
        for j in range(i + 1, len(WAVE4_ROWS)):
            pairs += 1
            if _secs(WAVE4_ROWS[i][2]) < _secs(WAVE4_ROWS[j][2]):
                concordant += 1
    assert (concordant, pairs) == (63, 91)
    assert round(concordant / pairs, 3) == 0.692
    # Table A probe lag after the 09:51Z hub batch.
    assert _secs("09:57:38") - _secs("09:51:02") == 396
    assert _secs("09:57:38") - _secs("09:51:31") == 367
    assert _secs("09:58:26") - _secs("09:51:31") == 415
    # Filed->land range and median (Table B note).
    filed_to_land = sorted(_secs(land) - _secs(filed)
                           for _s, _r, filed, land in WAVE4_ROWS)
    assert (filed_to_land[0], filed_to_land[-1]) == (1285, 5639)
    assert statistics.median(filed_to_land) == 4168
    assert round(5639 / 1298, 2) == 4.34


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    found = email_re.findall(STUDY_TEXT)
    assert all(f.endswith(at + "b4l.invalid") for f in found), found
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to "
           "STUDY_PATH and removes this mark",
)
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
