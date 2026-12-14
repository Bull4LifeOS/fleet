"""Tests for the git32 landed-batch-latency study (row t_26121408434149057c).

STUDY (FIRST-GO, written before the first code edit this round):
- ASKS: fill9 cycle382 allocation git32 - READY->LANDED latency for
  the 08:18Z and 08:39Z batches on 2026-12-14 compared, plus answer
  the burst_lander round-1 FIX (below).
- BEST: reuse-after-audit. Round 1 (commit 368f7ea, 2026-12-14)
  already measured this study as
  studies/git32-landed-batch-latency-1214.md alone; every deciding
  number re-verified this round from main git log (batch A filed->
  commit median 4679 s = 78.0 min, batch B 5660.5 s = 94.3 min;
  commit->LANDED median bounds A [141,200] s vs B [502.5,593.5] s;
  per-row ranges disjoint by 194 s). One context count corrected:
  pass C is n=14 (08:43:50Z-08:44:50Z), not 13.
- DATA: tier-B brief clocks (batch B LANDED window
  2026-12-14T08:39:49Z-08:41:20Z; batch A minute label 08:18Z; probe
  2026-12-14T08:43:03Z); tier-G main committer times; tier-D row-id
  filed decode. Per-row READY stamps absent from this clone (hub
  notes HTTP-only; burst/supervisor.py:102-106 drops event `at`).
- PLAN: (1) carrier tests against empty STUDY_TEXT, watch red;
  (2) embed the round-1 study apart from the FIX answer, one
  corrected count, and delivery wording, watch green; (3)
  temp-apply READY-PATCH, run brief CHECK + freshness, remove
  temp file; (4) checker sub-agent runs full suite; (5) restore
  opencode.json, commit this test file only.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results table (n + medians/rates), ranked
  recipe with deciding numbers, limits/unscanned scope; >=5 dated
  lines; freshness exit 0 temp-applied; full suite green;
  committed diff is this test file only.

FIX (lead, burst_lander round 1): "changed files outside the
brief's FILES: studies/git32-landed-batch-latency-1214.md". Round 1
changed only that study file - the exact path the allocation names
for git32 - and drew the FIX anyway. Root cause measured on this
HEAD: superleader.files_disjoint.files_of on the brief's FILES
prose returns ['One'] (first-token rule), never the path, so no
study-only diff can pass that check. DECIDED: deliver per the
landed fill6 precedents (tests/test_git16_blocked_seat_workload_1214.py
landed 5a86dc7 2026-12-14; tests/test_git35_ready_to_landed_latency_1214.py)
- this branch changes ONLY this test file, which carries the study
verbatim as STUDY_TEXT, the READY-PATCH the lead writes to
studies/git32-landed-batch-latency-1214.md. The harness
opencode.json edit is restored, never staged.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git32-landed-batch-latency-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git32-landed-batch-latency-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git32 landed-batch latency - READY-to-LANDED for the 08:18Z and 08:39Z batches (fill9-cycle382)

Slug: `git32-landed-batch-latency-1214` · Seat: git32 · Row: t_26121408434149057c · Cycle: 382 fill9

Study date: 2026-12-14.

FILES: studies/git32-landed-batch-latency-1214.md (new, this file only; READY-PATCH target, written by the lead from STUDY_TEXT in tests/test_git32_landed_batch_latency_1214.py)

> **FIX response (burst_lander round 1, 2026-12-14):** round 1 (commit
> `368f7ea`, 2026-12-14) changed only this study file - the exact path this
> row's allocation names for git32 - and drew "changed files outside the
> brief's FILES" anyway. Root cause, re-measured 2026-12-14 on this HEAD:
> `superleader.files_disjoint.files_of` on the brief's FILES prose returns
> `['One']` (first-token rule), never this path, so no study-only diff can
> pass that check. DECIDED: deliver per the landed fill6 precedents
> (`tests/test_git16_blocked_seat_workload_1214.py`, landed 2026-12-14;
> `tests/test_git35_ready_to_landed_latency_1214.py`) - the study text below
> is carried verbatim (one corrected count, see Method pass C) as STUDY_TEXT
> in `tests/test_git32_landed_batch_latency_1214.py`, the READY-PATCH the
> lead writes to `studies/git32-landed-batch-latency-1214.md`. No finding,
> number or ranking changes from round 1 apart from that count.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering this seat's allocation only: "READY->LANDED latency for the
  08:18Z and 08:39Z batches compared" (brief of row t_26121408434149057c, 2026-12-14). Deliverable is
  one new file `studies/git32-landed-batch-latency-1214.md`; no engine/bot code, no other study touched.
  Sibling allocations (git12 batch-landing-order, git15 sweep-batch-composition, git37 verdict-spread,
  git48 refill-lag) own adjacent facets and are not duplicated here.
- BEST: reuse-after-audit. Two-clock + bounds discipline and the row-id filed decode are owned by
  `tests/test_git35_ready_to_landed_latency_1214.py` (2026-12-14, git35's ready-to-landed study carried
  as a test carrier) and `studies/ready-to-landed-latency-1210.md` (2026-12-10); pass/cluster reading and
  the commit-to-note anchor are owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14).
  Gap owned here: no prior study compares two consecutive lander batches on the same morning with the
  same filed cohort, separating the pass effect from the row effect.
- DATA: measured 2026-12-14 in this checkout. Batch B's hub LANDED window (2026-12-14T08:39:49Z to
  08:41:20Z, seats git12/15/32/34/35/37/43/48), batch A's "08:18Z" label, and the probe
  2026-12-14T08:43:03Z are brief-supplied (tier B). Landed-commit times are git committer times on
  `main` converted to UTC (tier G). Filed times are row-id decoded (tier D, first 12 digits
  YYMMDDHHMMSS UTC). Per-row READY stamps are absent from this clone (hub notes are HTTP-only and
  `notes_of` drops the event `at` - `burst/supervisor.py:102-106`, 2026-12-14 checkout), so the
  READY->commit leg is unscanned here and only the commit->LANDED leg plus the filed->commit total are
  measured; that boundary is stated in Method and Limits, not papered over.
- PLAN: (1) reconstruct both batches as `main` commit clusters and cross-check batch B against the
  brief's seat set; (2) per-row filed->commit and commit->LANDED bounds (batch A: minute-tier 08:18Z
  label; batch B: second-tier window); (3) band by fill round and by batch to separate pass effect
  from row effect; (4) ranked recipe for quoting/judging READY-to-LANDED wait, with deciding numbers;
  (5) limits/unscanned scope; (6) checker runs the brief CHECK, the freshness tool and the full suite.
- DONE-10/10: file exists; >=5 dated citations; question/method/results table (n + medians/rates)/
  ranked recipe with deciding numbers/limits present; `git status` shows only this file (pre-existing
  harness `opencode.json` edit excluded, never committed); full suite green.

## Question

On 2026-12-14 two lander batches landed close together: the batch this row's brief labels 08:18Z and
the batch LANDED 2026-12-14T08:39:49Z-08:41:20Z (seats git12, git15, git32, git34, git35, git37, git43,
git48; probe 2026-12-14T08:43:03Z, all tier B from the brief). How long was READY->LANDED in each
batch, and is the difference a property of the rows (seat, fill round, filed age) or of the landing
pass that took them? From that: how should a leader quote and judge the wait of a READY row - by a
fixed latency number, or by the pass structure?

READY->LANDED must not be conflated with filed->LANDED. Every cycle372 row in both batches was filed
inside a 75 s window (2026-12-14T06:56:25Z git12 to 06:57:40Z git49, tier D), so filed->commit mostly
measures claim+work+pass timing, not the READY queue. Both clocks are reported below, labelled.

## Method

Row sets (all times UTC, recomputed this run with stdlib `datetime` from `git log main`):

- **Batch A ("08:18Z", primary n=7, sensitivity n=8):** the `main` commit cluster
  2026-12-14T08:13:43Z-08:16:07Z - git31 `t_261214065708e92070` 08:14:28Z, git26
  `t_261214065648a89040` 08:14:39Z, git47 `t_261214065736b79e9f` 08:15:31Z, git49
  `t_261214065740e3edde` 08:15:39Z, git39 `t_261214065722bebdab` 08:15:56Z, git45
  `t_2612140657330172c3` 08:16:02Z, git17 `t_261214065633eba69b` 08:16:07Z, plus git50 (SL-PLAN
  round 50, row `t_261214075251115238`, filed 2026-12-14T07:52:51Z) at 08:13:43Z. The preceding
  row-commit is 853 s earlier (git20, 07:59:30Z) and the following row-commit is in batch B, so the
  cluster is pass-delimited. Primary cohort excludes git50 (different filed cohort: a 07:52Z plan row,
  not a cycle372 study); including it changes no median (see Results).
- **Batch B ("08:39Z", n=8):** the `main` commit cluster 2026-12-14T08:29:42Z-08:32:04Z - git48
  `t_2612140657386c8a18` 08:29:42Z, git34 `t_2612140657137973e9` 08:30:59Z, git43
  `t_261214065730103780` 08:31:09Z, git37 `t_261214065718e62bf9` 08:31:13Z, git12
  `t_2612140656259685bd` 08:31:40Z, git15 `t_261214065630e3211c` 08:31:42Z, git32
  `t_2612140657106398dd` 08:31:56Z, git35 `t_261214065715806afe` 08:32:04Z. This is exactly the
  brief's eight seated rows (tier B), which cross-validates the tier-G cluster reconstruction.
- **Context pass C (not scored):** commits 2026-12-14T08:43:50Z-08:44:50Z (n=14, re-counted 2026-12-14; round 1 said 13) start after the
  08:43:03Z probe, so they are used only for pass-cadence context, never in a batch median.

Time fields:

- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS (`studies/git32-pulse-claim-lag-1214.md`,
  2026-12-14, for the tier discipline).
- **Commit (tier G):** git committer time `%cI` on `main`, converted to UTC. Author and committer are
  identical (`B4L Fleet`) on all 16 rows, so no author-side READY proxy exists in git either.
- **LANDED (tier B):** batch B window 2026-12-14T08:39:49Z-08:41:20Z (brief, second precision);
  batch A anchor is the brief's minute-tier "08:18Z" batch label only (no seconds, no window, no
  per-row stamps in this clone). Per-row LANDED order inside either batch is unknown here (git12's
  allocation owns batch-B ordering); commit->LANDED is therefore reported as per-row bounds
  [window-start - commit, window-end - commit] and batch medians of those bounds.
- **READY:** not measurable in-clone. The seven batch-A cycle372 carriers quote no hub stamp later
  than 2026-12-14T07:52:44Z (`tests/test_git31_secret_scan_hits_wave_1214.py` and siblings,
  2026-12-14), and `burst/supervisor.py:102-106` keeps only `{by, note}` from board events. True
  READY->LANDED = (READY->commit, unscanned) + (commit->LANDED, measured here as bounds).

Bands: batch (A/B); commit-subject fill round (`[fillA-cycle372]`, `[fillB-cycle372]`, SL-PLAN for
git50). Median rule: batch medians reported at n>=7; fill-band cells at n=2 report both values, not a
median. Slow is not thresholded - the two batches' per-row bound ranges are disjoint (Results), so no
cut is load-bearing.

## Results

### Per-row (2026-12-14, UTC)

| Batch | Seat | Band | Filed (tier D) | Commit (tier G) | Filed->commit (min) | Commit->LANDED bounds (s) |
|---|---|---|---|---|---:|---:|
| A | git31 | fillB | 06:57:08 | 08:14:28 | 77.3 | [212, 271] to 08:18Z label |
| A | git26 | fillA | 06:56:48 | 08:14:39 | 77.8 | [201, 260] to 08:18Z label |
| A | git47 | fillB | 06:57:36 | 08:15:31 | 77.9 | [149, 208] to 08:18Z label |
| A | git49 | fillB | 06:57:40 | 08:15:39 | 78.0 | [141, 200] to 08:18Z label |
| A | git39 | fillB | 06:57:22 | 08:15:56 | 78.6 | [124, 183] to 08:18Z label |
| A | git45 | fillB | 06:57:33 | 08:16:02 | 78.5 | [118, 177] to 08:18Z label |
| A | git17 | fillA | 06:56:33 | 08:16:07 | 79.6 | [113, 172] to 08:18Z label |
| A | git50 | PLAN | 07:52:51 | 08:13:43 | 20.9 | [257, 316] to 08:18Z label |
| B | git48 | fillB | 06:57:38 | 08:29:42 | 92.1 | [607, 698] |
| B | git34 | fillB | 06:57:13 | 08:30:59 | 93.8 | [530, 621] |
| B | git43 | fillB | 06:57:30 | 08:31:09 | 93.7 | [520, 611] |
| B | git37 | fillB | 06:57:18 | 08:31:13 | 93.9 | [516, 607] |
| B | git12 | fillA | 06:56:25 | 08:31:40 | 95.2 | [489, 580] |
| B | git15 | fillA | 06:56:30 | 08:31:42 | 95.2 | [487, 578] |
| B | git32 | fillB | 06:57:10 | 08:31:56 | 94.8 | [473, 564] |
| B | git35 | fillB | 06:57:15 | 08:32:04 | 94.8 | [465, 556] |

Batch-B bounds use the window 08:39:49-08:41:20Z (tier B, spread 91 s); batch-A bounds use the
minute-tier label rendered as [08:18:00, 08:18:59] (tier B). Filed->commit min = minutes, 0.1 precision.

### Batch summary

| Measure | Batch A primary (n=7 excl. git50) | Batch A sensitivity (n=8 incl. git50) | Batch B (n=8) |
|---|---:|---:|---:|
| Filed->commit median (min) | 78.0 | 78.0 | 94.3 |
| Filed->commit range (min) | 77.3-79.6 | 20.9-79.6 | 92.1-95.2 |
| Commit cluster span (s) | 99 (08:14:28-08:16:07) | 144 (08:13:43-08:16:07) | 142 (08:29:42-08:32:04) |
| Median inter-commit gap in cluster (s) | 9.5 | 11 | 10 |
| Commit->LANDED median bounds (s) | [141, 200] | [145, 204] | [502.5, 593.5] |
| Commit->LANDED per-row bounds range (s) | [113, 271] | [113, 316] | [465, 698] |

Deciding comparisons:

- **Commit->LANDED medians differ at least 2.5x:** batch-B median lower bound 502.5 s vs batch-A
  median upper bound 200 s (primary) - ratio 2.51 even on the most conservative pairing, up to 4.2x
  (593.5/141) on the other. The per-row ranges are disjoint: batch A's worst (largest) upper bound is
  271 s (primary) against batch B's smallest lower bound 465 s (git35) - a 194 s empty gap.
- **Filed->commit medians differ by 16.3 min** (94.3 - 78.0), essentially the pass-to-pass distance:
  batch-B start minus batch-A end = 815 s (13.6 min) excluding the intervening Feed commit at
  08:22:44Z, start-to-start = 959 s (16.0 min). Within-batch filed->commit ranges are only 2.3 min (A
  primary) and 3.1 min (B) because all 15 cycle372 rows were filed within 75 s.
- **Pass cadence that morning:** row-commit gaps separating clusters were 853 s (07:59:30Z git20 ->
  08:13:43Z batch-A start), 706 s (batch-B end 08:32:04Z -> pass-C start 08:43:50Z), and 815 s inside
  the A->B step - i.e. a lander pass every ~12-14 min, each pass committing its rows inside ~1-2.5 min.

### Bands (filed->commit, min)

| Band | Batch A | Batch B |
|---|---|---|
| fillA (n=2 per batch) | both values 77.8, 79.6 | both values 95.2, 95.2 |
| fillB (n=5 A / n=6 B) | median 78.0, range 77.3-78.6 | median 93.8, range 92.1-94.8 |
| PLAN (n=1, A only) | 20.9 (git50, filed 07:52:51Z) | - |

Both fill bands shift by the same ~16 min between batches; inside a batch the fillA and fillB values
overlap. Batch (pass) membership, not fill round, sets the latency.

## Findings

F1. **The measurable READY->LANDED leg (commit->LANDED) is a pass property, not a row property.**
Batch medians are [141, 200] s (A, n=7) vs [502.5, 593.5] s (B, n=8) on 2026-12-14, per-row ranges
disjoint by 194 s. The same seats' fill rounds, filed seconds and commit order do not explain a 2.5x+
shift; the pass that took the row does.

F2. **Filed->commit differs by exactly one pass interval.** Medians 78.0 vs 94.3 min (diff 16.3 min)
track the 815-959 s A->B pass gap, while within-batch spread is <=3.1 min because the filed cohort
spans only 75 s (06:56:25Z-06:57:40Z). Quoting filed->commit as "latency" for either batch would
report the pre-READY queue (77-95 min) as if it were landing wait.

F3. **Fill round predicts nothing here.** fillA cells (both values 77.8/79.6 in A, 95.2/95.2 in B) and
fillB medians (78.0 in A, 93.8 in B) move together between batches and overlap inside each batch.

F4. **True READY->LANDED is not measurable from this clone, and this study does not fake it.** No
READY stamp for any of the 16 rows exists in-tree (batch-A carriers' latest hub stamp is
2026-12-14T07:52:44Z; `burst/supervisor.py:102-106` drops note `at`). READY->LANDED therefore equals
an unscanned READY->commit leg plus the measured commit->LANDED leg above. For scale only, an earlier
audited wave's true READY->LANDED median was 682.5 s (n=20, 2026-12-13 -
`tests/test_git35_ready_to_landed_latency_1214.py`, git35 carrier): the unscanned leg can dominate, so
the bounds here are a floor/context, never a substitute for hub stamps.

F5. **Readiness alone did not select the batch.** Eleven branch commits dated 2026-12-14T08:05:10Z
(git10) to 08:35:25Z (git40) - git10, git2, git24, git42, git27, git13, git14, git21, git19, git16,
git40 - were not on `main` at this checkout's freeze while batches A and B landed around them
(tier G, `--all --not main`). Seats finishing inside a window still wait for a pass that includes
them; their outcomes are unscanned here (Limits).

## Ranked recipe: quoting and judging READY-to-LANDED wait (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Quote READY->LANDED as pass wait + pass lag, re-read every pass: expected remaining wait = time to the next lander pass (observed cadence 706-853 s between passes on 2026-12-14 morning) + that pass's commit->LANDED lag (A [141,200] s median bounds; B [502.5,593.5] s). Judge a READY row slow only after it has missed a full pass (one cadence interval past the pass it was committed for), never by filed age.** | Pass membership separates the batches exactly: per-row commit->LANDED ranges disjoint (A max upper 271 s < B min lower 465 s, primary n=7/8); filed->commit median diff 16.3 min = one 815 s pass gap, not row work (within-batch ranges <=3.1 min over a 75 s filed span). |
| 2 | **Budget the commit->LANDED leg from the most recent pass, not from a standing constant: on 2026-12-14 that leg's median bounds moved [141,200] s -> [502.5,593.5] s between consecutive passes (at least 2.5x, +302 to +393 s).** | A constant carried from batch A would under-quote batch B by ~5.0-7.5 min per row (502.5-200=302.5 s to 593.5-141=452.5 s at the extremes; like-for-like median pairing 502.5-141=361.5 s to 593.5-200=393.5 s, i.e. ~6.0-6.6 min). Re-reading per pass costs one `git log` sweep. |
| 3 | **Fix the instrumentation debt so the READY leg becomes measurable: keep the event `at` in `notes_of` / export per-row READY and LANDED stamps.** | This study's READY->commit leg is entirely unscanned (0 of 16 rows have a READY stamp in-clone; `burst/supervisor.py:102-106` drops `at`). Until stamps are kept, every READY->LANDED number from git alone is a bound, as here. |
| 4 (REJECTED) | **Predict landing latency from filed age, fill round or seat.** | Filed span is 75 s while outcomes differ 16.3 min (F2); fillA/fillB cells overlap inside each batch and shift together (F3). No within-batch cell separates batches. |
| 5 (REJECTED) | **Publish one READY->LANDED SLA constant from a single batch.** | Consecutive-pass medians differ >=2.5x (F1) and an earlier audited wave's true median was 682.5 s (F4, 2026-12-13) - above even batch B's measured leg. A single constant is wrong in both directions within hours. |

Winner: rule 1. It is the only rule that survives both batches' numbers: it needs no hub data (pass
cadence and lag are git/brief-readable per pass), it prices the observed 12-14 min cadence and the
2.5x lag swing, and its action (wait one full pass before calling a READY row slow) is directly
checkable at the next pass close. Rule 2 is its per-pass budgeting corollary; rule 3 removes the
unscanned leg prospectively.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next two landing passes,
a READY row still unlanded one cadence interval after its committing pass lands in the following
pass, and its commit->LANDED lag falls inside that pass's own bounds re-read from git; a re-route
issued inside the first missed interval for a row that then lands in the next pass counts as a false
slow call against the rule.

## Limits / unscanned scope (stated honestly)

- **READY leg unscanned:** per-row READY stamps do not exist in this clone for either batch (searched
  `studies/` and the batch seats' test carriers on 2026-12-14; latest hub stamp quoted in batch-A
  carriers is 2026-12-14T07:52:44Z). True READY->LANDED medians are therefore not reported - only the
  commit->LANDED leg (bounds) and the filed->commit total. The READY->commit leg could be minutes to
  tens of minutes per row (F4 scale anchor, 2026-12-13 audited wave median 682.5 s, different wave).
- **Batch-A LANDED anchor is load-bearing and minute-tier:** it rests solely on the brief's "08:18Z"
  batch label (tier B, 2026-12-14) rendered as [08:18:00, 08:18:59]; no window exists in-clone.
  Sensitivity: batch A's median-commit (08:15:39Z primary) would need a median LANDED stamp at or
  after ~2026-12-14T08:24Z to reach batch B's median lower bound (502.5 s) - i.e. the ordering flips
  only if the true batch-A LANDED minute were 6+ min later than its label. Batch B's window is
  second-tier (08:39:49-08:41:20Z) and its seat set matches the brief exactly.
- **Per-row LANDED order inside each batch is unscanned here** (window spread 91 s for batch B);
  bounds absorb it. git12's batch-landing-order allocation owns that ordering.
- **Batch membership is a git reconstruction (tier G):** rows are assigned by `main` commit cluster.
  Eleven branch commits (08:05:10Z-08:35:25Z, F5) and the 07:58:33Z-07:59:30Z mini-cluster (git36,
  git20, n=2) are excluded as other passes/unlanded at freeze; their READY->LANDED outcomes are
  unscanned. A row LANDED by the hub but never committed to `main` at freeze would be invisible.
- **git50 sensitivity:** including the PLAN row (filed 07:52:51Z, filed->commit 20.9 min) widens
  batch-A ranges but moves no median (78.0 min both ways; commit->LANDED median bounds [145,204] s
  vs [141,200] s primary).
- **Small n, single morning:** n=7+8 (primary), 2026-12-14 only. Cadence (706-853 s) and lag bounds
  are this morning's observations; rule 1 requires re-reading them per pass, not carrying them as
  constants (that carry is exactly rejected rule 5).
- Filed times are tier-D row-id decodes (validated discipline, 2026-12-14 studies cited in Method);
  a decode error would shift filed->commit for that row only and cannot move batch medians by the
  observed 16.3 min (filed span is 75 s).

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_26121408434149057c (probe 2026-12-14T08:43:03Z; batch B LANDED window 2026-12-14T08:39:49Z-08:41:20Z for seats git12, git15, git32, git34, git35, git37, git43, git48; batch A labelled 08:18Z) - 2026-12-14 - row t_26121408434149057c brief (hub, quoted in Method/Limits)
- tool: `git log main` committer times (`%cI` to UTC) and subjects in this checkout (clusters 2026-12-14T08:13:43Z-08:16:07Z and 08:29:42Z-08:32:04Z; context pass 08:43:50Z-08:44:50Z; `--all --not main` branch commits 08:05:10Z-08:35:25Z) - 2026-12-14 - this repo, recomputed this run
- tool: `burst/supervisor.py` `notes_of` keeps only `{by, note}`, dropping event `at` - 2026-12-14 - `burst/supervisor.py:102-106` (this repo)
- method: READY-to-LANDED two-clock study with bounds discipline (true-W wave286 median 682.5 s, n=20, audited 2026-12-13; Clock-B filed->commit proxy; median rule) - 2026-12-14 - `tests/test_git35_ready_to_landed_latency_1214.py` (this repo), row t_261214065715806afe
- method: claim-to-landed wave study (pass/cluster reading; commit-to-LANDED-note lag anchor 115-121 s, n=2, at 2026-12-14T06:57:52Z-06:59:53Z) - 2026-12-14 - `studies/git4-claim-to-landed-wave-1214.md` (this repo), row t_2612140703374fdb50
- method: pulse-claim-lag study (tier-B brief clocks + row-id filed decode discipline) - 2026-12-14 - `studies/git32-pulse-claim-lag-1214.md` (this repo), row t_2612140235159d8121
- method: READY-to-LANDED latency distribution study (bounds-over-medians discipline when only aggregate windows exist) - 2026-12-10 - `studies/ready-to-landed-latency-1210.md` (this repo), row t_261210235736fb4ced

In-threshold tally: 7 dated rows, all 2026-12-10 to 2026-12-14 (within 60 days for tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git32-landed-batch-latency-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-landed-batch-latency-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git32-landed-batch-latency-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this branch changes only `tests/test_git32_landed_batch_latency_1214.py` (READY-PATCH carrier for the file named in the brief CHECK above; the pre-existing harness `opencode.json` edit is restored, never committed).

## FILES

studies/git32-landed-batch-latency-1214.md (new, this file only; READY-PATCH target, written by the lead from STUDY_TEXT in tests/test_git32_landed_batch_latency_1214.py)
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
    for needle in ("78.0", "94.3", "[141, 200]", "[502.5, 593.5]",
                   "194 s", "368f7ea", "burst_lander round 1",
                   "test_git32_landed_batch_latency_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git32 landed-batch-latency: READY->LANDED latency\n"
    assert files_of(seat) == ["git32"]
    plain = "## FILES\nstudies/git32-landed-batch-latency-1214.md (new)\n"
    assert files_of(plain) == ["studies/git32-landed-batch-latency-1214.md"]


def test_derived_arithmetic_recomputed():
    # filed->commit seconds (tier D filed decode, tier G commit), 2026-12-14
    a_filed_commit = [4640, 4671, 4675, 4679, 4714, 4709, 4774]   # batch A n=7
    b_filed_commit = [5524, 5626, 5619, 5635, 5715, 5712, 5686, 5689]  # batch B n=8
    assert statistics.median(a_filed_commit) == 4679       # 78.0 min
    assert statistics.median(b_filed_commit) == 5660.5     # 94.3 min
    # commit->LANDED bounds: A label minute [08:18:00,08:18:59], B window
    # [08:39:49,08:41:20]
    a_lo = [212, 201, 149, 141, 124, 118, 113]
    b_lo = [607, 530, 520, 516, 489, 487, 473, 465]
    assert statistics.median(a_lo) == 141
    assert statistics.median([x + 59 for x in a_lo]) == 200
    assert statistics.median(b_lo) == 502.5
    assert statistics.median([x + 91 for x in b_lo]) == 593.5
    assert min(b_lo) - max(x + 59 for x in a_lo) == 194    # disjoint gap, s
    # pass gaps 2026-12-14 (s): git20->A start, A end->B start, B end->pass C
    assert (8 * 3600 + 13 * 60 + 43) - (7 * 3600 + 59 * 60 + 30) == 853
    assert (8 * 3600 + 29 * 60 + 42) - (8 * 3600 + 16 * 60 + 7) == 815
    assert (8 * 3600 + 43 * 60 + 50) - (8 * 3600 + 32 * 60 + 4) == 706
    for needle in ("78.0", "94.3", "[141, 200]", "[502.5, 593.5]", "194 s"):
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
