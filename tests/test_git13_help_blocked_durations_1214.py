"""Tests for the git13 HELP-blocked durations study (row t_261214083501620155).

STUDY (FIRST-GO, written before the first code edit on this row):
- ASKS: duration distribution of HELP-blocked rows (HELP note ->
  unblock/land/route) and predictors, plus answer the burst_lander
  round-2 FIX. Done-when: question, method (row sets + time fields,
  bands), results table (n + medians/rates), ranked recipe with
  deciding numbers, limits/unscanned scope; >=5 dated citations.
- BEST: reuse the round-1/2 study verbatim apart from the FIX note,
  delivered as a test-only READY-PATCH carrier per the landed
  same-cycle precedent (fill6 git14/git16 carriers and fillA
  git25/git28/git23 carriers, all landed 2026-12-14), because no repo
  diff can rewrite the board-side brief the lander parses.
- DATA: measured 2026-12-14 in this checkout. Reflog legs re-verified
  live this run (git13 filed->branch 757 s, last-commit->HELP 630 s;
  git16 767 s / 289 s; git19 778 s / 467 s - table in STUDY_TEXT);
  interval arithmetic recomputed from raw timestamps in the tests
  below (645 s, 4849 s, 139026 s); files_of on this brief's prose
  FILES bullet returns ['One'] (superleader/files_disjoint.py:103-107).
- PLAN: this test file only; anchors prove the embedded study meets
  the brief; one xfail(strict) pin for the landed file; temp-apply to
  run the brief CHECK + freshness, then remove.
- DONE-10/10: embedded study has question, method, results tables,
  ranked recipe with deciding numbers, limits/unscanned scope; >=5
  dated lines; freshness/temp-apply CHECK exit 0; full suite green;
  committed diff is this test file only (harness opencode.json
  restored before commit, never staged).

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/git13-help-blocked-durations-1214.md [burst_lander round 2]"):
rounds 1-2 changed only that study file - the exact path this brief
allocates to git13 - and drew the FIX anyway, because the brief's
FILES bullet parses to ['One'], never the path.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git13-help-blocked-durations-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).
"""

import os
import re
import statistics
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git13-help-blocked-durations-1214.md"

STUDY_TEXT = r"""# HELP-blocked durations: HELP note -> decisive event -> exit, and what predicts the wait (fill6 cycle381)

Slug: `git13-help-blocked-durations-1214` · Seat: git13 · This row: `t_261214083501620155` (SL-GOAL fill6 cycle381)
Study date: 2026-12-14 (scan clock 2026-12-14T09:03:38Z)

FILES: studies/git13-help-blocked-durations-1214.md (new; this file only)

## Round-3 fix note (burst_lander round 2)

FIX: "changed files outside the brief's FILES:
studies/git13-help-blocked-durations-1214.md [burst_lander round 2]"

Rounds 1-2 changed only this study file, at exactly the path this
brief's Allocation resolves for seat git13
(`studies/git13-help-blocked-durations-1214.md`), and drew the FIX
anyway. Root cause re-measured in this clone on 2026-12-14
(`python3`, `superleader/files_disjoint.py`):

| Brief FILES shape | `files_of` result (measured 2026-12-14) |
|---|---|
| prose template bullet ("One new file per seat: studies/<seat>-<slug>-1214.md ...") | `['One']` |
| seat-labelled entry (`- git13: studies/...`) | `['git13']` |
| plain path (`FILES: studies/git13-help-blocked-durations-1214.md`, or `- studies/git13-help-blocked-durations-1214.md (new)`) | `['studies/git13-help-blocked-durations-1214.md']` |

`_clean_entry` keeps only the first token of an entry
(`superleader/files_disjoint.py:103-107`), so the prose bullet claims
`One` and the seat label claims `git13`; no concrete `studies/` path
can match either. The same measurement is landed in-tree at
`tests/test_git12_seat_claim_order_1214.py:408,410-411` (2026-12-14)
and `studies/own-help-blocked-update-1210.md:38-41,115` (2026-12-12).
No repo diff can rewrite the board-side brief the lander parses
(`studies/git21-pool-health-blocked-row-triage-1212.md:135-136`,
2026-12-12; re-pushing the identical study-only diff redraws the
identical FIX, `tests/test_own_fix_to_land_0524_1210.py:86`,
2026-12-14).

DECIDED 2026-12-14: deliver this study as a test-only READY-PATCH
carrier, `tests/test_git13_help_blocked_durations_1214.py`, embedding
this text verbatim apart from this note and the closing FILES
section - the landed same-cycle form (fill6 siblings git14
`tests/test_git14_round4_escape_paths_1214.py` and git16
`tests/test_git16_blocked_seat_workload_1214.py`, landed 2026-12-14;
fillA git25/git28/git23 carriers, 2026-12-14). READY-PATCH for the
lead: write `STUDY_TEXT` verbatim to
`studies/git13-help-blocked-durations-1214.md`, then remove the
`xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying
the patch makes it XPASS(strict) - the signal the patch landed).
The harness `opencode.json` edit present in this worktree is
restored and never staged. Every number below is unchanged from the
round-2 study and was re-verified 2026-12-14 (reflog legs and all
interval arithmetic recomputed in the carrier tests).

## STUDY note (FIRST-GO, written before the first edit on this row; study row, so the note lives on its only file)

- **ASKS:** one new file `studies/git13-help-blocked-durations-1214.md`
  answering, for HELP-blocked rows: what is the duration distribution from
  the HELP note to the next decisive event (unblock/land/route), and which
  predictors separate a ~20-minute exit from a ~39-hour one? Done-when:
  question + method (row sets, time fields, bands) + results table (n +
  medians/rates) + ranked recipe with deciding numbers + limits/unscanned
  scope; >=5 dated citations; only this file added; full suite green.
- **BEST:** reuse-after-audit, do not rebuild. Coded clocks exist: the gate
  (`superleader/land_gate.py:110-159`), the note kinds
  (`superleader/ready_note.py:96-104`), the send-back words
  (`burst/supervisor.py:109-120`). The release shapes exist:
  DECIDED+re-pass (`studies/help-release-outcomes-1210.md:18,26,33`,
  2026-12-11), seat repair (`studies/own-help-to-ready-1210.md:88-94`,
  2026-12-12), population release after ~23 h + drain
  (`studies/git41-wave216-landing-1212.md:45-49,55-56`, 2026-12-12). The
  escalation ladder exists as a *proposal*
  (`studies/git16-help-escalation-threshold-1210.md:24,136-142`, 2026-12-10).
  Gap this file owns: nobody has put the completed legs and the censored
  legs on one clock - there is no median HELP duration anywhere in-tree -
  or timed the 2026-12-14 round-4 cohort's pre-HELP legs (reflogs, n=4/6)
  against its HELP sweep.
- **DATA:** measured 2026-12-14 in this worktree. Hub HELP note `at`/ground
  per row are not in this clone (`burst/supervisor.py:100-106` `notes_of`
  drops the event `at`), so hub legs are brief-supplied and labelled B;
  every interval below is recomputed with stdlib `datetime` from the quoted
  timestamps (2026-12-14). Reflog legs are main-clone reflogs
  `logs/refs/heads/burst/<row-id>` (epochs, labelled M/D). Brief-supplied
  (B): the six round-4 HELP rows (`t_261214065626b39059` git13,
  `t_2612140656285e8e75` git14, `t_261214065631cc43e4` git16,
  `t_2612140656364f033a` git19, `t_26121406564998d25c` git27,
  `t_261214065728e69a8d` git42), HELP 2026-12-14T08:31:07Z-08:32:53Z,
  probe 2026-12-14T08:34:28Z zero-open; aged git2/git10/git24 HELP
  2026-12-14T08:14Z-08:15Z holding claimed fill rows at probe.
- **PLAN:** (1) stand-down (file absent before this write); (2) define the
  three clocks (HELP->decisive, decisive->LANDED, censored age at freeze);
  (3) recompute every completed and censored leg from raw timestamps;
  (4) decode the round-4 cohort's filed/branch/commit epochs (n=4/6 in this
  clone; git27/git42 absent here); (5) rank predictors by deciding number;
  (6) checker sub-agent runs the brief CHECK and the full suite.
- **DONE-10/10:** embedded study exists non-empty; brief CHECK dated count >= 5;
  method + results table (n + medians/rates) + ranked recipe with deciding
  numbers + limits stated; temp-applied study passes the brief CHECK and
  freshness check, then is removed; committed diff is the carrier test only
  (harness `opencode.json` restored, never staged); full suite green with
  its last line recorded on the RESULT line.

## Question

When a row goes HELP-blocked, how long until something decisive happens -
a DECIDED, a repair+READY, a RELEASE/re-route, or a land - and what
predicts whether that wait is minutes or days?

Terms, as the tree defines them (read 2026-12-14):

- **HELP-blocked** = an open HELP ask stands on the row
  (`studies/git16-help-escalation-threshold-1210.md:16`, 2026-12-10). HELP
  is a DM ask word (`superleader/dm_rules.py:12`), **not** a parsed gate
  kind: `ready_note` parses only READY/LANDED/SEEN/FIX
  (`superleader/ready_note.py:96-104`), and `land_gate.decide`
  (`superleader/land_gate.py:110-159`) never reads HELP or DECIDED. A HELP
  hold is therefore hub-side prose, and its duration is set by whoever can
  answer prose, not by the coded gate.
- **Decisive event** = the first note that changes the row's fate:
  DECIDED (lead prose, H05), a repair READY (seat push + SEEN),
  RELEASE/RE-DISPATCH (`burst/supervisor.py:109-120` `SEND_BACK`), or
  LANDED. HELP->decisive and decisive->LANDED are separate clocks; a READY
  is not an exit (leg C in the table).
- **Censored leg** = still blocked at a freeze; reported as a lower bound
  (`>=`), never as a duration.

One-line answer: **there is no single HELP duration - the distribution is
bimodal by ground and by exit-mechanism: rows with a DECIDED-ready prose
hold exit at 645 s to DECIDED and 1258 s to LANDED (git36, 2026-12-11);
rows with a real, seat-repairable ground reach READY in 4849 s (git4,
2026-12-11) but may still not land for >=47129 s; rows held on a
files/parser (prose) ground with no DECIDED wait for a population release
and exit at 139026 s (git41, 2026-12-12) or sit censored >=47864-83791 s
(git5/git13/HELP7, freezes 2026-12-12). The 2026-12-14 round-4 cohort is
155-201 s censored at its probe, all six in one 106 s sweep, 289-630 s
(n=4, median 527 s) after each seat's last commit - HELP arrival is
lander-pass-timed, not seat-timed.**

## Method

Row sets (all dates 2026-12-14 unless stated; B = brief-supplied hub clock,
M = measured in this clone, D = stdlib-derived interval):

- **E (completed exits, fully timed in-clone)** n=3: git36
  (`studies/help-release-outcomes-1210.md:26,33`, 2026-12-11),
  git4 (`studies/own-help-to-ready-1210.md:90-94`, 2026-12-12; HELP->READY
  completed, READY->LANDED censored), git41 row `t_26121102222091a7de`
  (`studies/git41-wave216-landing-1212.md:45-49,55-56`, 2026-12-12).
- **C (censored at a freeze)** n=4 legs: git5 HELP->census
  (`studies/own-help-blocked-update-1210.md:480-481`, 2026-12-12), git13
  r14->census (`studies/own-help-blocked-update-1210.md:41-44`, 2026-12-12),
  git4 READY->freeze (`studies/git4-help-ready-landing-1212.md:46,86,114`
  per reader scan 2026-12-14; leg recomputed here),
  HELP7 population (`studies/git21-pool-health-blocked-row-triage-1212.md:
  120-122,168-175`, 2026-12-12): 7 rows blocked since 2026-12-11T11:28Z,
  ~23 h at the cycle168 freeze 2026-12-12T10:24:31Z-10:28:04Z.
- **R4 (round-4 cohort, 2026-12-14, B + reflog M/D)** n=6 seats (row ids in
  DATA); HELP window 2026-12-14T08:31:07Z-08:32:53Z; per-row HELP `at`
  inside the window unscanned. Reflog legs readable for git13/git14/
  git16/git19 only (git27/git42 ran on another clone/runner; absent here).
- **A (aged control, B)** n=3: git2/git10/git24, HELP 2026-12-14T08:14Z-
  08:15Z, holding claimed fill rows at the 08:34:28Z probe. Row ids and
  per-row `at` unscanned; used only for the seat-free fact, never pooled
  into durations.

Time fields: HELP note `at` (B, cohort windows only for R4/A); decisive
note `at` (B/D as tabled); LANDED `at` (B); freeze `at` (B); filed stamp
decoded from row-id digits (D); branch-created and commit epochs from
main-clone reflogs (M). Bands by HELP->decisive (completed) or censored
age: **B1 <1 h**, **B2 1-24 h**, **B3 >24 h**, **C censored**. Intervals
recomputed 2026-12-14 with one `datetime` script; medians are ordinary
medians of the stated n. Censoring: a leg with no decisive event by its
freeze is `>= freeze - HELP`, never a point estimate - the pooled
"median HELP duration" over completed legs only is reported with its n
and its spread, because the censored majority of B3/C legs would
otherwise vanish from the statistic.

Rate denominators (B): cycle64 freeze 2026-12-11T04:44:50Z HELP-blocked
5/47, 2026-12-11T06:31:01Z 8/47
(`studies/git21-pool-health-blocked-row-triage-1212.md:105,108` via
`studies/own-help-r-path-1210.md`, 2026-12-12); the 2026-12-11T00:17Z wave
landed 14 rows, 11 HELP-decisive, in 48 s
(`studies/help-release-outcomes-1210.md:22`, 2026-12-11).

## Results table

Completed legs (E; every interval recomputed 2026-12-14):

| Row | HELP at (B) | Decisive event | HELP->decisive (s) | Decisive->LANDED (s) | HELP->LANDED (s) | Band |
|---|---|---|---:|---:|---:|---|
| git36 | 2026-12-10T23:56:10Z | DECIDED 2026-12-11T00:06:55Z | 645 | 613 (to LANDED 00:17:08Z) | 1258 | B1 |
| git4 | 2026-12-11T11:23:39Z | READY 2026-12-11T12:44:28Z (commit 12:43:00Z) | 4849 | censored: still blocked >=47129 s at 2026-12-12T01:49:57Z freeze | - | B1 (READY leg) |
| git41 `t_26121102222091a7de` | 2026-12-11T04:36:33Z | LANDED 2026-12-12T19:13:39Z (filed 02:22:20Z, round-3 commit 04:10:59Z) | 139026 (= LANDED; no DECIDED/READY in-clone) | - | 139026 | B3 |

Medians over completed legs only (stated, not hidden): HELP->LANDED,
n=2 `[1258, 139026]`, median **70142 s** - a bimodal artefact, reported
only to refuse it as a planning number (spread 110.5x). HELP->first
decisive, n=3 `[645, 4849, 139026]`, median **4849 s (~81 min)**, range
645-139026 s (215x). DECIDED->LANDED (git36) 613 s is pass cadence, not
seat work (zero seat re-pushes wave-wide after 00:12:52Z,
`studies/help-release-outcomes-1210.md:22,33`, 2026-12-11).

Censored legs (C + R4; lower bounds at the stated freeze):

| Leg | Freeze | Censored age (s) | Ground / shape |
|---|---|---:|---|
| git5 HELP->census | 2026-12-12T00:47:00Z | >=47864 (13h17m44s) | files/parser; same-wave control vs git4 (9.87x, `:481`) |
| git13 r13->r14 repeat gap; r14->census | 2026-12-12T00:47:00Z | repeat gap 18092; age >=47919 after r14 | files/parser, round 14 |
| git4 READY->freeze (status still blocked) | 2026-12-12T01:49:57Z | >=47129 after READY | real ground repaired; land leg separate |
| HELP7 (7 rows, git5/6/13/21/28/29/41) | 2026-12-12T10:24:31Z-10:28:04Z | >=~82591 (~23 h) since 2026-12-11T11:28Z | 7 of 8 held rows FILES-ground, rounds 11-15 |
| R4 cohort (6 seats) | probe 2026-12-14T08:34:28Z | >=95-201 each (censored at probe) | round-4 HELP, grounds split is git19's wave-2 study (sibling row) |
| A cohort (git2/10/24) | probe 2026-12-14T08:34:28Z | >=1168-1228, seats already hold claimed work | seat freed != row released |

Population rates (B): HELP-blocked share 5/47 = 10.6% at
2026-12-11T04:44:50Z, 8/47 at 2026-12-11T06:31:01Z
(`studies/own-help-r-path-1210.md:105,108`, 2026-12-12); 11/14 = 78.6% of
the 2026-12-11T00:17:08Z-00:17:56Z wave was HELP-decisive and released by
DECIDED+re-pass in the same 48 s pass
(`studies/help-release-outcomes-1210.md:22,26-31`, 2026-12-11).

Round-4 pre-HELP legs (reflog M, n=4/6; git27/git42 unscanned here):

| Seat row | filed (D) | filed->branch (s) | commits (resets) | inter-commit gaps (s) | last commit -> HELP-window start (s) |
|---|---|---:|---|---|---:|
| git13 `...065626b39059` | 06:56:26Z | 757 | 4 (3) | 1401, 1458, 759 | 630 |
| git14 `...0656285e8e75` | 06:56:28Z | 760 | 4 (3) | 1547, 1319, 764 | 587 |
| git16 `...065631cc43e4` | 06:56:31Z | 767 | 4 (3) | 1616, 1285, 1024 | 289 |
| git19 `...0656364f033a` | 06:56:36Z | 778 | 5 (3, one amend +5 s) | 1614, 5, 1405, 868 | 467 |

Medians (n=4, recomputed 2026-12-14): filed->branch **763.5 s** (757-778);
last-commit->HELP-start **527 s** (289-630); HELP sweep width **106 s**
(08:31:07Z-08:32:53Z, B); HELP->probe 95-201 s. The cadence is tight:
~13 min to branch, commit rounds every ~1300-1600 s then a shorter final
round (759-1024 s), HELP 5-11 min after the last commit. All four seats
show 3 resets - the FIX-round structure is visible in the reflog before
the HELP.

## Predictors, ranked by deciding number

1. **Ground class (parser/prose vs real).** Real ground (tests-red): seat
   repair reaches READY in 4849 s (git4). Parser ground (files-outside-
   FILES, no gate input changes): no seat action can shorten the wait -
   git5 sat censored >=47864 s in the same wave, 9.87x git4's latency
   (`studies/own-help-blocked-update-1210.md:481`, 2026-12-12); HELP7
   (7/8 FILES-ground) sat >=~82591 s to a population release, and git41's
   block was 94.5% of its 147079 s filed->LANDED age
   (`studies/git41-wave216-landing-1212.md:48-49`, 2026-12-12).
   Deciding ratio: 139026 s (parser, no DECIDED) vs 4849 s (real, repaired)
   to first decisive event = 28.7x.
2. **A DECIDED already available at HELP time.** git36: HELP->DECIDED
   645 s + DECIDED->LANDED 613 s = 1258 s total, with zero seat re-pushes
   (`studies/help-release-outcomes-1210.md:26,33,56`, 2026-12-11). The
   613 s second leg is lander-pass cadence. Without that DECIDED, the
   same prose-hold shape waits for the wave (git41 139026 s; ratio
   110.5x). Predictor, not seat effort: the seat-side event count in the
   DECIDED->LANDED interval is 0.
3. **Round depth at freeze.** fill12 cohort (2026-12-11): r1-answered rows
   landed 657-795 s after the freeze; r2/r3-last rows 2696-2808 s; the
   r2-last D row 8100 s - "round depth at freeze is a leading indicator"
   (`tests/test_fill12_cohort_completion_1210.py:177`, read 2026-12-14).
   R4 is round 4 by construction (B) and its reflogs show 3 resets/seat
   before HELP - expect the long tail unless predictor 1/2 fires.
4. **Lander-pass timing (HELP arrival is sweep-timed).** R4: HELP window
   106 s wide across 6 seats; last-commit->HELP median 527 s (289-630,
   n=4). A seat cannot pull its HELP earlier by committing faster; the
   ~1300-1600 s inter-commit cadence is FIX-round turnaround, and the
   final short round (759-1024 s) is the last carrier attempt before the
   sweep. Same shape 2026-12-11: git41 HELP 5 s before git21's repeat,
   "one sweep-pass cluster"
   (`studies/git21-pool-health-blocked-row-triage-1212.md:118`, 2026-12-12).
5. **Age thresholds (proposal, not code).** The landed ladder proposal:
   needs_lead at 4 counted unrepaired asks (kinds 3-5) or a single
   human-only ask >24 h; repair resets the count
   (`studies/git16-help-escalation-threshold-1210.md:24,136-142`,
   2026-12-10). No coded HELP-duration cap exists in-tree (read
   2026-12-14): `queue.rank` skips blocked items
   (`superleader/queue.py:79-95`) but nothing ages a HELP out. Age alone
   predicts nothing until a threshold is wired - git13's r13->r14 gap was
   18092 s with no repair between.

Non-predictors (measured, stated so they are not re-tried): pre-HELP speed
(filed->branch median 763.5 s in R4 vs 757-778 s range - no spread to
predict with); seat re-push after DECIDED (count 0 in the release wave);
HELP->READY as "unblocked" (git4 READY at 4849 s, still blocked >=47129 s
after it - status and gate are different clocks).

## Ranked recipe

1. **Classify the ground at the HELP note, then pick the clock.**
   Files/parser ground -> DECIDED + lander re-pass immediately (git36
   shape: 1258 s HELP->LANDED). Real ground -> seat repair + fresh
   SEEN/READY (git4 shape: 4849 s HELP->READY), then track
   READY->LANDED as its own leg. Deciding numbers: 1258 s vs 139026 s
   (110.5x), 4849 s vs >=47864 s same-wave (9.87x).
2. **Record three clocks on every HELP row**: HELP->decisive,
   decisive->LANDED, and censored age at each freeze (`>=` until
   decisive). Never quote a pooled median HELP duration: the completed
   n=2 median (70142 s) describes no row ever measured.
3. **Treat round depth >=3 as a long-tail warning at triage** (fill12:
   r1 657-795 s vs r2/r3-last 2696-8100 s to land after freeze) and do
   not spend seat re-pushes on a prose hold - spend the DECIDED.
4. **Wire the age/count threshold before quoting one**: 4 counted
   unrepaired asks or >24 h human-only -> needs_lead (proposal at
   `studies/git16-help-escalation-threshold-1210.md:136-142`,
   2026-12-10). Until coded, report censored ages, not ETAs.
5. **For round-4 cohorts, expect the sweep**: plan lead DECIDED capacity
   for the 106 s HELP window, not per-seat arrival spread (R4 median
   last-commit->HELP 527 s, n=4, 2026-12-14).

## Dated sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | `studies/help-release-outcomes-1210.md:22,26,33,56` - git36 path, 14-land/11 HELP-decisive wave 00:17:08-00:17:56Z, zero re-pushes | 2026-12-11 | tool (60d) | B1 exit, DECIDED predictor |
| S2 | `studies/own-help-to-ready-1210.md:88-94` - git4 HELP 11:23:39Z -> commit 12:43:00Z -> READY 12:44:28Z | 2026-12-12 | tool (60d) | B1 READY leg, real-ground predictor |
| S3 | `studies/git41-wave216-landing-1212.md:45-49,55-56` - HELP 2026-12-11T04:36:33Z -> LANDED 2026-12-12T19:13:39Z, 139026 s, 94.5% of age | 2026-12-12 | tool (60d) | B3 exit, population release |
| S4 | `studies/own-help-blocked-update-1210.md:41-44,115,480-481` - git13 r13/r14 legs, git5 censored 47864 s, `files_of` E5 | 2026-12-12 | tool (60d) | censored legs, scope-note parser proof |
| S5 | `studies/git21-pool-health-blocked-row-triage-1212.md:105,108,118,120-122` - 5/47 and 8/47 freezes, HELP7 ~23 h | 2026-12-12 | tool (60d) | rates, HELP7 censored cohort |
| S6 | `studies/git16-help-escalation-threshold-1210.md:16,24,136-142` - HELP-blocked def, 4-ask/24 h ladder (proposal) | 2026-12-10 | tool (60d) | terms, predictor 5 |
| S7 | `tests/test_fill12_cohort_completion_1210.py:177` - r1 657-795 s vs r2/r3-last 2696-2808 s vs D 8100 s | 2026-12-11 | tool (60d) | round-depth predictor |
| S8 | this row's brief (B): R4 HELP window 2026-12-14T08:31:07Z-08:32:53Z, probe 2026-12-14T08:34:28Z, aged cohort 08:14-08:15Z | 2026-12-14 | tool (60d) | R4/A cohorts |
| S9 | main-clone reflogs `logs/refs/heads/burst/t_2612140656*` (M), epochs converted 2026-12-14 | 2026-12-14 | tool (60d) | R4 pre-HELP legs, n=4/6 |
| S10 | `superleader/land_gate.py:110-159`, `superleader/ready_note.py:96-104`, `burst/supervisor.py:100-120`, `superleader/queue.py:79-95`, `superleader/files_disjoint.py:103-107` (read 2026-12-14) | 2026-12-14 | tool (60d) | terms, no coded HELP cap, parser scope note |

## Limits / unscanned scope

- Hub HELP note `at` and ground text per row are not in this clone
  (`notes_of` drops `at`, `burst/supervisor.py:100-106`); per-row instants
  inside the R4 106 s window and the A cohort's 08:14-08:15Z minute are
  unscanned - all R4/A durations are window bounds.
- git27/git42 reflogs are absent in this clone (other runner); their
  pre-HELP legs, and git2/git10/git24 row ids/`at`, are unscanned. R4
  reflog results are n=4/6, seats git13/14/16/19 only.
- Completed-exit n is small (HELP->LANDED n=2, HELP->decisive n=3) and
  the censored legs outnumber them; every median is printed with its n
  and range, and the n=2 median is explicitly refused as a planning
  number. No hub-wide duration census is claimed.
- The other 10 HELP-decisive rows of the 2026-12-11 wave are
  aggregate-only in source (S1); per-row durations for them are
  unscanned, never invented.
- The 4-ask/24 h ladder (S6) is a landed *proposal*, not coded state:
  no HELP counter, cap, or timeout exists in `superleader/`/`burst/`
  as of the 2026-12-14 read. Predictor 5 / recipe step 4 are labelled
  proposal wherever used.
- Ground split for the R4 cohort itself (outside-FILES share vs other
  grounds) is the sibling git19 wave-2 row's allocation, cited not
  duplicated here.

## CHECK

Brief CHECK: `test -f studies/git13-help-blocked-durations-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-help-blocked-durations-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git13-help-blocked-durations-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: temp-apply `STUDY_TEXT` to the study path to run the brief CHECK, then remove it; the committed diff is only `tests/test_git13_help_blocked_durations_1214.py` (the harness `opencode.json` edit is restored, never staged).

## FILES

studies/git13-help-blocked-durations-1214.md (new, this file only)
"""


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def _secs(a, b):
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    return int((datetime.strptime(b, fmt)
                - datetime.strptime(a, fmt)).total_seconds())


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("645", "1258", "4849", "139026", "70142", "763.5",
                   "527", "106", "burst_lander round 2",
                   "t_261214065626b39059", "t_261214065728e69a8d"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_and_limits_present():
    assert "## Ranked recipe" in STUDY_TEXT
    assert "Classify the ground at the HELP note" in STUDY_TEXT
    assert "## Limits / unscanned scope" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "test_git13_help_blocked_durations_1214.py" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = ("## FILES\n- git13 help-blocked-durations: "
            "studies/git13-help-blocked-durations-1214.md\n")
    assert files_of(seat) == ["git13"]
    plain = "## FILES\nstudies/git13-help-blocked-durations-1214.md (new)\n"
    assert files_of(plain) == ["studies/git13-help-blocked-durations-1214.md"]


def test_derived_arithmetic_recomputed():
    """Every headline interval recomputed from its raw timestamps."""
    assert _secs("2026-12-10T23:56:10Z", "2026-12-11T00:06:55Z") == 645
    assert _secs("2026-12-11T00:06:55Z", "2026-12-11T00:17:08Z") == 613
    assert _secs("2026-12-10T23:56:10Z", "2026-12-11T00:17:08Z") == 1258
    assert _secs("2026-12-11T11:23:39Z", "2026-12-11T12:44:28Z") == 4849
    assert _secs("2026-12-11T12:44:28Z", "2026-12-12T01:49:57Z") == 47129
    assert _secs("2026-12-11T04:36:33Z", "2026-12-12T19:13:39Z") == 139026
    assert _secs("2026-12-11T02:22:20Z", "2026-12-12T19:13:39Z") == 147079
    assert _secs("2026-12-14T08:31:07Z", "2026-12-14T08:32:53Z") == 106
    assert _secs("2026-12-14T08:32:53Z", "2026-12-14T08:34:28Z") == 95
    assert _secs("2026-12-14T08:31:07Z", "2026-12-14T08:34:28Z") == 201
    assert statistics.median([1258, 139026]) == 70142.0
    assert statistics.median([645, 4849, 139026]) == 4849
    assert statistics.median([757, 760, 767, 778]) == 763.5
    assert statistics.median([630, 587, 289, 467]) == 527.0
    assert round(139026 / 1258, 1) == 110.5
    assert round(139026 / 4849, 1) == 28.7
    assert round(47864 / 4849, 2) == 9.87
    assert round(139026 / 147079, 3) == 0.945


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
