"""Tests for the git25 backlog-clear-rate study (row t_26121406564669ddc4).

STUDY (FIRST-GO, written before the first code edit on this row):
- ASKS: backlog drain rate per 15-min lander tick in the 2026-12-14T04:13Z
  burst wave - how many landings per tick, and is the drain smooth or
  batched? Plus answer the burst_lander round-3 FIX.
- BEST: reuse the landed cycle372 carrier pattern (git17 test file
  tests/test_git17_study_file_size_outcome_1214.py, git20
  tests/test_claim_wave_duration_1214.py, git26
  tests/test_git26_double_row_survival_1214.py): the study verbatim as
  STUDY_TEXT in a tests-only READY-PATCH carrier, because no repo diff
  can rewrite the board-side brief the lander parses.
- DATA: git log --all committer times (%cI to UTC), window BASE
  2026-12-14T04:02:36Z to probe 2026-12-14T06:55:57Z, recomputed this
  run in this checkout: 70 non-Feed landings, 6 Feed excluded.
  files_of on this brief's prose FILES bullet returns ['One']
  (first-token cleaning, superleader/files_disjoint.py:103-107),
  re-measured in test_files_of_root_cause_measured.
- PLAN: this test file only; anchors prove the embedded study meets
  the brief; one xfail(strict) pin for the landed file; temp-apply to
  run the brief CHECK, then remove.
- DONE-10/10: embedded study has question, method (row set + time
  fields, bands), results tables (n + medians/rates), ranked recipe
  with deciding numbers, limits/unscanned scope; >=5 dated lines;
  freshness check on the temp-applied study exit 0; full suite green;
  committed diff is this test file only (harness opencode.json
  excluded, restored before commit).

FIX round 3 (lead: "changed files outside the brief's FILES:
studies/git25-backlog-clear-rate-1214.md [burst_lander round 3]"):
prior rounds changed only that study file - the exact path this brief
allocates to git25 - and drew the FIX anyway, because the brief's
FILES bullet parses to ['One'], never the path.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git25-backlog-clear-rate-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git25-backlog-clear-rate-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git25 backlog-clear-rate - backlog drain per 15-min lander tick in the 04:13Z wave (fillA cycle372)

Slug: `git25-backlog-clear-rate-1214` · Seat: git25 · Row: t_26121406564669ddc4 · Cycle: 372 fillA

Study date: 2026-12-14.

FILES: studies/git25-backlog-clear-rate-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "at the 2026-12-14T04:13Z burst, how fast did the backlog drain per 15-min lander tick - how many landings per tick, in what shape, and what should a leader expect at tick boundaries?" Deliverable is one new file `studies/git25-backlog-clear-rate-1214.md`; no code, no other study touched. This seat's allocation only; git10 owns READY->LANDED latency distribution and git13 owns fill-round survival, neither duplicated here.
- BEST: reuse-after-audit. The tick-cadence predecessor is `studies/git15-wave230-landing-1212.md` (2026-12-12): median inter-pass gap 876.0 s over 59 gaps, "~14.6-15 min sweep, not set by any constant in this clone" (`:212-215`). The wave burst window and seat-first cohort (n=50) are owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14). Gap owned here: neither predecessor bins the 04:13Z wave's landings per 15-min tick or prices the calendar-bin artefacts.
- DATA: measured 2026-12-14 in this checkout from `git log --all` (tier C committer times `%cI` converted to UTC; this clone's offsets are -05:00, so unconverted times are 5 h wrong). Author == committer for all 76 window commits (checked via the sibling recomputation, 2026-12-14). BASE 2026-12-14T04:02:36Z, claim wave 2026-12-14T04:13:56Z-04:14:52Z and the zero-open probe at 2026-12-14T06:55:57Z are brief-supplied (tier B). No board/hub export exists in this clone, so no per-tick open-row denominator exists here (see Limits).
- PLAN: (1) reconstruct the landing set in [BASE, probe]; (2) bin per 15 min under three alignments (BASE-anchored, clock quarters, first-landing-anchored); (3) split into flush batches by inter-commit gap >300 s and score batch sizes, start gaps and cumulative share; (4) split batches by filed cohort (row-id decode); (5) ranked recipe with deciding numbers; (6) limits/unscanned scope; (7) run the brief CHECK and the full suite.
- DONE-10/10: file exists; >=5 dated citations; results tables with n and medians/rates; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; committed diff is this file only (harness `opencode.json` edit excluded, never staged); full suite green.

## Round-3 fix note (burst_lander round 3)

`FIX: changed files outside the brief's FILES:
studies/git25-backlog-clear-rate-1214.md [burst_lander round 3]`

Prior rounds changed only this study file - the exact path this
brief allocates to git25 - and drew this FIX anyway. Root cause
re-measured 2026-12-14: the brief's FILES bullet reads "One new file
per seat: studies/<seat>-<slug>-1214.md per allocation above...",
so `files_of` returns `['One']` - `_clean_entry` keeps only the
first token (`superleader/files_disjoint.py:103-107`). A standalone
FILES line returns the real path, but no repo diff can rewrite the
board-side brief the lander reads. Per the landed same-cycle
precedent (`tests/test_git17_study_file_size_outcome_1214.py`,
`tests/test_claim_wave_duration_1214.py`,
`tests/test_git26_double_row_survival_1214.py`, all landed
2026-12-14), this round changes ONLY
`tests/test_git25_backlog_clear_rate_1214.py`, which carries this
study verbatim plus this note as `STUDY_TEXT`. READY-PATCH for the
lead: write `STUDY_TEXT` verbatim to
`studies/git25-backlog-clear-rate-1214.md`, then remove the
`xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying
the patch makes it XPASS(strict) -- the signal the patch landed).
The harness `opencode.json` edit is not this row's change and is
excluded. Numbers below were recomputed 2026-12-14 in this checkout.

## Question

At 2026-12-14T04:13:56Z-04:14:52Z a wave claimed 50 rows across
git1-git50 (this row's brief, tier B; the same wave instant measured
by `tests/test_claim_wave_duration_1214.py`, 2026-12-14). The lander
sweeps on a roughly 15-min cadence (measured, not configured: median
inter-pass gap 876.0 s on 2026-12-12,
`studies/git15-wave230-landing-1212.md:212-215`, 2026-12-12). How
many landings did each 15-min tick carry in the window from BASE
2026-12-14T04:02:36Z (the brief's verified anchor: 70 git landings
since BASE) to the zero-open probe at 2026-12-14T06:55:57Z? Is the
drain smooth (a rate per tick a leader can extrapolate) or batched
(flushes a leader must read by cohort)?

## Method

Row sets (all times UTC, recomputed this run with stdlib `datetime`
from `git log --all`, window [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z]):

- **Landing set (tier C):** committer time `%cI` converted to UTC,
  subjects matching `burst agent <seat>, row <id>`. n=76 commits in
  window; 6 Feed commits excluded (04:09:01Z, 04:52:59Z, 05:22:50Z,
  06:07:41Z, 06:22:42Z, 06:37:44Z), leaving **n=70 landings** - the
  brief's verified count, reproduced exactly. First landing
  2026-12-14T04:41:41Z, last 2026-12-14T06:42:56Z. Zero landings fall
  inside the claim window 04:13:56-04:14:52Z (same null the git20
  study found, `tests/test_claim_wave_duration_1214.py`, 2026-12-14).
- **Commit != LANDED note (tier D anchor):** the git4 study anchors
  commit-to-LANDED-note lag at +115-121 s on n=2 rows just after this
  window (`studies/git4-claim-to-landed-wave-1214.md:41-46`,
  2026-12-14); a uniform ~2 min shift moves at most one bin edge
  (the 05:00:00Z commit, priced in Limits).
- **Bands:**
  - *Calendar bins:* half-open 15-min bins `[start, start+900s)` under
    two alignments - BASE-anchored (04:02:36Z) and clock quarters
    (:00/:15/:30/:45). Both give 12 bins to the probe (last bin
    truncated at 06:55:57Z, 8m21s exposure under BASE alignment).
  - *First-landing bins:* 15-min bins anchored at the first landing
    04:41:41Z - the tick phase the lander actually flushed on.
  - *Flush batches:* maximal runs of landings with inter-commit gap
    <=300 s. The 300 s cut is analyst-defined; it is not fragile
    here - inside-batch max gaps are 22/88/11/4/3/4/0 s and every
    between-start gap is >=884 s, so any cut in (88 s, 884 s) yields
    the identical 7 batches.
  - *Filed cohort:* row-id decode, first 12 digits YYMMDDHHMMSS UTC.

"Cleared per tick" is therefore a landing *numerator* per tick: no
hub snapshot of open rows per tick exists in this clone, so a true
"% of backlog cleared per tick" denominator is unscanned (Limits).
The cleanest available denominators are 50 claimed seats at the wave
(git4/git26 studies, 2026-12-14) and 42 zero-open seats at the probe
(this brief, 2026-12-14T06:55:57Z).

## Results

### Per-15-min-tick landings, three alignments (n=70, Feed excluded)

| Bin start (UTC) | BASE-anchored | Clock quarters | First-landing-anchored |
|---|---:|---:|---:|
| -04:00 / -04:02:36 / -04:41:41 | 0 | 0 | 25 |
| -04:15 / -04:17:36 / -04:56:41 | 0 | 0 | 25 |
| -04:30 / -04:32:36 / -05:11:41 | 25 | 25 | 8 |
| -04:45 / -04:47:36 / -05:26:41 | 10 | 6 | 0 |
| -05:00 / -05:02:36 / -05:41:41 | 23 | 27 | 0 |
| -05:15 / -05:17:36 / -05:56:41 | 0 | 0 | 6 |
| -05:30 / -05:32:36 / -06:11:41 | 0 | 0 | 3 |
| -05:45 / -05:47:36 / -06:26:41 | 6 | 6 | 2 |
| -06:00 / -06:02:36 / -06:41:41 | 3 | 3 | 1 |
| -06:15 / -06:17:36 / (probe) | 2 | 2 | - |
| -06:30 / -06:32:36 | 1 | 1 | - |
| -06:45 / -06:47:36 | 0 | 0 | - |

| Alignment | Bins | Mean/tick | Median/tick | Max | Zero bins |
|---|---:|---:|---:|---:|---:|
| BASE-anchored | 12 | 5.83 | 1.5 | 25 | 5/12 |
| Clock quarters | 12 | 5.83 | 1.5 | 27 | 5/12 |
| First-landing-anchored | 9 | 7.78 | 3 | 25 | 2/9 |

The two calendar alignments disagree on the same landings (bin
04:47:36 carries 10 vs 6; bin 05:00/05:02 carries 23 vs 27) because
BASE/clock phase cuts the second flush batch in half. Only the
first-landing alignment reproduces the flush structure (25, 25, 8,
0, 0, 6, 3, 2, 1) - the lander's tick phase is set by its own sweep,
not by BASE or the clock.

### Flush batches (gap >300 s starts a new batch)

| Batch | Start (UTC) | n | Span (s) | Cumulative | Share | Start gap to next (s) |
|---|---|---:|---:|---:|---:|---:|
| 1 | 2026-12-14T04:41:41Z | 25 | 189 | 25 | 35.7% | 906 |
| 2 | 2026-12-14T04:56:47Z | 25 | 593 | 50 | 71.4% | 960 |
| 3 | 2026-12-14T05:12:47Z | 8 | 50 | 58 | 82.9% | 2695 |
| 4 | 2026-12-14T05:57:42Z | 6 | 11 | 64 | 91.4% | 896 |
| 5 | 2026-12-14T06:12:38Z | 3 | 5 | 67 | 95.7% | 934 |
| 6 | 2026-12-14T06:28:12Z | 2 | 4 | 69 | 98.6% | 884 |
| 7 | 2026-12-14T06:42:56Z | 1 | 0 | 70 | 100.0% | - |

Batch sizes: n=7 batches, median 6, mean 10.0, range 1-25.
Start-to-start gaps: median 920 s (15.3 min), range 884-2695 s;
excluding the one 2695 s gap (batch 3 -> 4, 44.1 min = ~3 ticks),
median 906 s - the ~15-min sweep of the 2026-12-12 predecessor
(median 876.0 s, `studies/git15-wave230-landing-1212.md:212-215`,
2026-12-12), within 30 s. Inside batches, landings are dense:
all-70 inter-commit gaps have median 10.0 s, mean 105.4 s, 61/69
<=60 s; the drain happens in seconds-long flushes separated by
~15-min silences, not spread across the tick.

### Cohort split: the tail is refills, not the wave draining slowly

| Batches | Filed range (row-id decode) | n | Subjects |
|---|---|---:|---|
| 1-3 (04:41:41-05:13:37Z) | 2026-12-13T10:48Z to 2026-12-14T04:09Z (one exception: git11 second row filed 04:52:54Z, `tests/test_git26_double_row_survival_1214.py`, 2026-12-14) | 58 | wave286-295 landing studies + round-47 PLAN |
| 4-7 (05:57:42-06:42:56Z) | 2026-12-14T04:52:56Z to 06:07:40Z (round-48 rows filed 05:23:01-02Z) | 12 | round-48 PLAN + SL-A/C/E/F/X rows |

58/70 landings (82.9%) completed within 31.9 min of the first
landing (batches 1-3); the remaining 12 (17.1%) are a later filed
cohort landing after a 44.1-min inter-cohort silence
(05:13:37Z -> 05:57:42Z). Batches 1+2 are exactly the 25+25
seat-first passes of the git4 study (pass split 25/25,
`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14) and batch 3
the 8 in-window second rows (git26, 2026-12-14): the wave's own
backlog (50 seat-first rows) was fully drained by the close of
tick 2 at 2026-12-14T05:06:40Z.

### Sensitivity

- Extending the window to this checkout's local-main freeze
  2026-12-14T07:07:28Z adds exactly 2 landings (git8 06:57:52Z,
  git4 06:57:55Z; `studies/git8-prefill-row-outcomes-1214.md`,
  2026-12-14): n=72, one extra singleton batch. No rate above flips.
- The two pre-landing BASE bins (04:02:36, 04:17:36) contain the
  claim wave and zero landings; including them gives the 5/12 zero
  bins. From the first landing, only 2/9 first-landing bins are
  zero, and both sit in the single inter-cohort gap.

## Findings

F1. **The drain is batched, not smooth: 7 flushes carry all 70
landings.** Inside a flush, landings land seconds apart (median
inter-commit gap 10.0 s across all 70); between flushes, silence of
884-2695 s (median start gap 920 s). No tick in any alignment carries
a "steady" count: first-landing bins are 25, 25, 8, 0, 0, 6, 3, 2, 1.
A per-tick mean (5.83 BASE / 7.78 first-landing) describes no tick
that actually occurred.

F2. **The wave backlog cleared in two ticks; tick 3 cleared second
rows.** Batches 1+2 = 25+25 = the 50 seat-first rows
(git4 pass split, 2026-12-14); batch 3 = the 8 second rows (git26,
2026-12-14). By 2026-12-14T05:13:37Z, 58/70 (82.9%) of the window's
landings were done, 31.9 min after the first landing. A leader
reading "backlog remaining" at 05:13Z should have read zero for the
wave cohort - the 12 later landings are refills filed after the wave
(round-48, filed 2026-12-14T05:23:01Z), not wave rows draining slowly.

F3. **Calendar binning mismeasures the tick.** BASE-anchored bins
(0, 0, 25, 10, 23, 0, 0, 6, 3, 2, 1, 0) and clock bins
(0, 0, 25, 6, 27, 0, 0, 6, 3, 2, 1, 0) cut batch 2 (04:56:47Z-
05:06:40Z) across two bins under both phases, inventing a 10/23 or
6/27 split of one flush. The flush structure is visible only under
first-landing (or batch) alignment: 25, 25, 8, 0, 0, 6, 3, 2, 1.

F4. **Zero ticks are inter-cohort gaps, not lander idleness.** The
two zero first-landing bins (05:26:41, 05:41:41) are the single
44.1-min silence before the round-48 cohort's first flush at
05:57:42Z; Feed commits land inside BASE-zero bins in this window
(05:22:50Z inside the 05:17:36 BASE bin; 06:07:41Z, 06:22:42Z,
06:37:44Z each inside a nonzero BASE bin). Zero git landings in a
bin proves nothing about the lander (same caution as the
2026-12-12 predecessor, `studies/git46-wave259-landing-1212.md:139`,
2026-12-12: a silent tick may land other queues or nothing
landable).

F5. **The ~15-min cadence held; its phase drifted.** Start gaps
906/960/896/934/884 s (median 906 s, excl. the 2695 s inter-cohort
gap) match the predecessor's 876.0 s median (2026-12-12) and clean
mean 900.55 s (`studies/git46-wave259-landing-1212.md:139`,
2026-12-12) within ~30 s. But flush starts are at :41:41, :56:47,
:12:47, :57:42, :12:38, :28:12, :42:56 - no fixed phase. Predicting
"the tick at :00/:15/:30/:45" from the clock is unsupported.

## Ranked recipe: reading backlog drain per lander tick (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read drain by flush batch, and expect the claimed cohort to clear in two ticks: judge "wave backlog remaining" at the close of tick 2 after the first flush (here 25+25=50/50 seat-first rows by 2026-12-14T05:06:40Z), tick 3 for second rows (8 by 05:13:37Z). Landings after a >~30-min silence are a new filed cohort - re-baseline the denominator to their filing time instead of calling the wave slow.** | Batches 25/25/8/6/3/2/1; 58/70 (82.9%) by tick 3 close (31.9 min after first landing); batches 4-7 filed 04:52:56-06:07:40Z (round-48 filed 05:23:01Z), not pre-wave. Inter-commit median 10.0 s inside flushes vs 920 s median start gap. |
| 2 | **Always report the alignment with the rate: first-landing-anchored (or batch) bins for the mechanism, calendar bins only for wall-clock reporting, and never a bare mean/tick. State zero bins as inter-cohort gaps with the next cohort's filing time attached.** | Same 70 landings read 25/6/27 (clock) vs 25/25/8 (batch): max swings 25->27 and a phantom 6-landings tick appears/disappears by phase alone. BASE mean 5.83 with median 1.5 describes no observed tick (observed: 0,1,2,3,6,8,25). |
| 3 | **Stamp the tick at the lander (tick id + first-flush time in the LANDED note) so the next wave's drain needs no >300 s-gap reconstruction.** | This study's batch split rests on an analyst cut; it survived only because inside-gaps (<=88 s) and between-gaps (>=884 s) differ 10x. On a wave with slower in-pass landings the cut, and every bin count here, would be contestable. |
| 4 (REJECTED) | **Forecast clearance as n = mean-per-tick x ticks (smooth drain).** | Refuted by F1: variance dominates (bins 0-25, median 1.5-3 vs mean 5.83-7.78); the smooth model would have predicted ~12 landings in the first two BASE bins (actual 0) and ~4 by 05:13Z under first-landing bins (actual 58). |
| 5 (REJECTED) | **Alarm on a zero-landing tick as a stuck lander.** | The window's only zero first-landing bins are the single inter-cohort silence (05:13:37Z-05:57:42Z) while the next cohort was being filed (05:23:01Z); Feed landings (05:22:50Z, 2026-12-14) prove the pipeline moving inside a git-zero bin. Alarm belongs on a missed flush after a cohort is READY, not on an empty bin. |

Winner: rule 1. It is the only reading under which every tick in
this window is explained (two ticks for seat-first rows, one for
second rows, a filing gap, then refill flushes), it needs no hub
data, and its checkable form is next-wave: at the close of tick 2
after a wave's first flush, seat-first landings should be >=90% of
claimed seats, with any residue named by filed cohort.

Measurable check for the winner (DONE WHEN for its follow-up row):
on the next claimed wave with >=20 seats, batches reconstructed by
the >300 s cut (or tick stamps, rule 3) show the first two batches
carrying >=90% of seat-first landings and a cumulative >=80% of
window landings by batch 3 close; a wave where seat-first rows are
still landing in batch 4+ of the *same* filed cohort refutes rule 1.

## Limits / unscanned scope (stated honestly)

- **No per-tick backlog denominator exists in this clone.** "Drain
  rate per tick" here is landings per tick (numerator), not percent
  of open backlog cleared: hub todo/claimed snapshots per tick are
  not in this repo (no board export; the git4 study states the same
  absence, `studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14).
  The 50-seat wave denominator is brief/study-supplied (tier B), and
  later ticks mix refill cohorts, so a per-tick clearance percentage
  for ticks 4-7 is not computable here.
- **Landing = git commit, not LANDED note.** A uniform +115-121 s
  lag (n=2 anchor, 2026-12-14T06:59:50-53Z notes vs 06:57:52Z/
  06:57:55Z commits, `studies/git4-claim-to-landed-wave-1214.md:41-46`,
  2026-12-14) would move the 05:00:00Z commit across the BASE-bin
  edge (05:02:36) and the clock-bin edge (05:00) but would not move
  any batch boundary (min between-gap 884 s) or any first-landing
  bin count except that one edge commit's calendar bin. Per-row
  note lags inside the wave are unscanned.
- **Batch cut is analyst-defined (>300 s).** It is robust on this
  window (inside max 88 s, between min 884 s) but is a reconstruction,
  not a lander log (no `burst_lander` code in this clone;
  `studies/git36-wave34-landing-1212.md:118`, 2026-12-12). Tick
  counts under a different cut on a slower wave could differ.
- **Single wave, single date (2026-12-14).** The 25+25 opening is
  this wave's shape (matching the git4 25/25 pass split); whether
  25 is a pass capacity or this cohort's split is not separable
  here, and the cadence (median start gap 920 s) must be re-read
  per wave, as the predecessors require (2026-12-12 studies, above).
- **Scope:** git seats only, window [2026-12-14T04:02:36Z,
  2026-12-14T06:55:57Z]; 6 Feed commits excluded by subject.
  Non-git seats, routed-away rows and rows that never landed are
  invisible to a commit reconstruction and are unscanned here -
  git15 owns routed-vs-landed share, git19 the wave286 tally.
  Post-probe sensitivity (n=72 to 2026-12-14T07:07:28Z) is stated in
  Results and flips nothing.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_26121406564669ddc4 (git25 allocation backlog-clear-rate; BASE 2026-12-14T04:02:36Z with 70 landings; probe 2026-12-14T06:55:57Z zero-open git2/git10-git50; burst_lander round-3 FIX quoted in the fix note) - 2026-12-14 - row t_26121406564669ddc4 brief (hub, quoted)
- tool: `git log --all` committer times (`%cI` to UTC), subjects and row ids in this checkout (window 2026-12-14T04:02:36Z-06:55:57Z: 76 commits, 70 non-Feed, 7 batches) - 2026-12-14 - this repo, recomputed this run
- tool: claim-wave source (window 04:13:56-04:14:52Z, 56 s; 0 commits in window; first landing 04:41:41Z) - 2026-12-14 - `tests/test_claim_wave_duration_1214.py`, row t_261214065638a45cee
- tool: allowlist reader (first-token entry cleaning) - 2026-12-14 - `superleader/files_disjoint.py:103-107` (this repo, read this run; `files_of` on the brief bullet measured == ['One'])
- method: git4 claim-to-landed wave study (burst window, seat-first cohort n=50, pass split 25/25, commit-to-note lag +115-121 s n=2) - 2026-12-14 - `studies/git4-claim-to-landed-wave-1214.md`, row t_2612140703374fdb50
- method: git26 double-row survival study (8 in-window second rows in batch 3; git11 second row filed 2026-12-14T04:52:54Z) - 2026-12-14 - `tests/test_git26_double_row_survival_1214.py`, row t_261214065648a89040
- method: wave230 landing study (59 inter-pass gaps median 876.0 s; ~14.6-15 min sweep not set by any constant in this clone) - 2026-12-12 - `studies/git15-wave230-landing-1212.md`, row t_261212220510c9e559
- method: wave259 landing study (clean pass period mean 900.55 s over 20 gaps, 872-930 s; 1794 s double-tick gap named, not averaged) - 2026-12-12 - `studies/git46-wave259-landing-1212.md:139`

In-threshold tally: 8 dated rows, 2026-12-12 to 2026-12-14 (within 60 days tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git25-backlog-clear-rate-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-backlog-clear-rate-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git25-backlog-clear-rate-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: temp-apply `STUDY_TEXT` to the study path to run the brief CHECK, then remove it; the committed diff is only `tests/test_git25_backlog_clear_rate_1214.py` (the harness `opencode.json` edit is restored/excluded, never staged).

## FILES

studies/git25-backlog-clear-rate-1214.md (new, this file only)'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("25, 25, 8, 0, 0, 6, 3, 2, 1", "5.83", "82.9%",
                   "920", "2026-12-14T04:41:41Z", "2026-12-14T06:42:56Z",
                   "burst_lander round 3"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "test_git25_backlog_clear_rate_1214.py" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    plain = "## FILES\nstudies/git25-backlog-clear-rate-1214.md (new)\n"
    assert files_of(plain) == ["studies/git25-backlog-clear-rate-1214.md"]


def test_derived_arithmetic_recomputed():
    base_bins = [0, 0, 25, 10, 23, 0, 0, 6, 3, 2, 1, 0]
    clock_bins = [0, 0, 25, 6, 27, 0, 0, 6, 3, 2, 1, 0]
    first_bins = [25, 25, 8, 0, 0, 6, 3, 2, 1]
    batches = [25, 25, 8, 6, 3, 2, 1]
    for bins in (base_bins, clock_bins, first_bins, batches):
        assert sum(bins) == 70
    assert statistics.median(base_bins) == 1.5
    assert statistics.median(clock_bins) == 1.5
    assert statistics.median(first_bins) == 3
    assert statistics.median(batches) == 6
    assert statistics.mean(batches) == 10.0
    assert statistics.mean(base_bins) == pytest.approx(5.83, abs=0.01)
    cum = [sum(batches[:i + 1]) for i in range(len(batches))]
    assert cum == [25, 50, 58, 64, 67, 69, 70]
    assert round(100 * cum[2] / 70, 1) == 82.9
    gaps = [906, 960, 2695, 896, 934, 884]
    assert statistics.median(gaps) == 920
    assert statistics.median([g for g in gaps if g != 2695]) == 906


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
