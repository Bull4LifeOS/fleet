"""Tests for the git40 help-companion-landing study (row t_2612141007509b6452).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: for the 5 seats whose HELP-blocked original row is still held while
  the seat landed a companion row in the 2026-12-14T10:05:11-41Z batch
  (git13, git14, git19, git27, git40), what are the workload and escape
  implications? Answer the burst_lander round-1 FIX on this row (changed
  files outside the brief's FILES) first.
- BEST: reuse round-1 content (commit a6c999d, 2026-12-14) with the recipe
  arithmetic corrected; deliver as a test-only READY-PATCH carrier per the
  landed precedents tests/test_git23_checker_fix_rounds_wave_1214.py and
  tests/test_git33_landed_after_fix_share_1214.py (both 2026-12-14).
- DATA: files_of on the brief prose FILES returns ['One'], on the
  seat-prefixed allocation ['git40'] (superleader/files_disjoint.py,
  measured 2026-12-14). Batch/probe sets are this row's brief (tier B);
  cohort stamps are studies/git27-help-landed-recovery-1214.md and
  tests/test_git16_blocked_seat_workload_1214.py:142-154 (tier B/D).
- PLAN: red on empty STUDY_TEXT; embed the corrected round-1 study; temp-apply
  it to run the brief CHECK + freshness, then remove; checker runs the full
  suite; commit this test file only (harness opencode.json restored).
- DONE-10/10: embedded study has question, method (row sets + time fields,
  bands), results table (n + medians/rates), ranked recipe with deciding
  numbers, limits/unscanned scope; >=5 dated lines; freshness exit 0
  temp-applied; full suite green; diff is this file only.

FIX round 1 (lead): "changed files outside the brief's FILES:
studies/git40-help-companion-landing-1214.md [burst_lander round 1]".
Round 1 changed only that file (+199 lines, commit a6c999d, 2026-12-14)
and drew this FIX.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git40-help-companion-landing-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal the
patch landed).
"""

import datetime
import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git40-help-companion-landing-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git40 help-companion-landing 1214 -- HELP-blocked originals whose seat landed a companion row

Slug: `git40-help-companion-landing-1214` - Seat: git40 - This row: `t_2612141007509b6452`
(SL-GOAL fill14 cycle390) - Study date: 2026-12-14.

FILES: studies/git40-help-companion-landing-1214.md (new; delivered this round as
STUDY_TEXT in tests/test_git40_help_companion_landing_1214.py -- READY-PATCH, see the FIX answer).

## FIX answer (this resubmit is the new READY that answers the round-1 FIX)

Round-1 lander ground (2026-12-14, `[burst_lander round 1]`): "changed files outside
the brief's FILES: studies/git40-help-companion-landing-1214.md". That path is this
row's own allocated deliverable (allocation: `git40 help-companion-landing`), and the
round-1 commit `a6c999d` (2026-12-14, `git show --stat a6c999d`) changed only that
file (+199 lines). The ground is the documented brief-side parser defect, not an
out-of-scope edit: the brief's `## FILES` entry is the seat-template line "One new
file per seat: studies/<seat>-<slug>-1214.md ...", whose first token is not a path,
and `superleader/files_disjoint.py` (`_clean_entry`) keeps only the first token.
Re-measured live 2026-12-14 on this HEAD: `files_of` on that prose returns `['One']`,
on the seat-prefixed allocation line returns `['git40']`, and on a plain-path FILES
entry returns the exact path. No repo diff may rewrite the board-side brief the
lander reads.

DECIDED (round 2): change form, not scope. Per the landed 2026-12-14 precedents
`tests/test_git23_checker_fix_rounds_wave_1214.py` and
`tests/test_git33_landed_after_fix_share_1214.py`, this round changes ONLY
`tests/test_git40_help_companion_landing_1214.py`, which carries this study verbatim
as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` verbatim to
`studies/git40-help-companion-landing-1214.md`, then remove the `xfail(strict=True)`
mark on `test_landed_study_file_matches_embedded_text` (until then, applying the
patch makes it XPASS(strict) -- the signal the patch landed). This supersedes
round 1's direct-delivery DECIDED; the same unchanged delivery is not retried.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** For the 5 seats that landed a companion row in the 2026-12-14T10:05:11-41Z
  batch while their HELP-blocked original is still held (git13, git14, git19, git27,
  git40), what are the workload and escape implications? One new study file only; no
  engine/bot code, keys or account ids; every number traced to a named row id plus
  timestamp or a dated in-tree source; unscanned scope stated honestly. Gap-only vs
  the sibling git27 companion-landing-outcome study (same cohort, outcome framing)
  and the in-flight git13/git14/git19/git48 studies.
- **BEST:** reuse-after-audit. The two-gauge rule is owned by
  `studies/git27-help-landed-recovery-1214.md` and
  `studies/blocked-to-todo-migration-1210.md`; the fresh-cohort clock and pickup
  medians by `tests/test_git16_blocked_seat_workload_1214.py:142-154`; the HELP ask
  definition by `studies/git16-help-escalation-threshold-1210.md:16-24`; the
  seat-free rule by H01. Gap owned here: nobody has joined the 10:05:11-41Z landing
  batch to the 10:06:51Z blocked list and read, per original row, "the seat landed a
  companion AND the original is still HELP-blocked" as one escape/workload statement.
- **DATA:** Tier B = this row's brief (probe 2026-12-14T10:06:51Z; batch
  10:05:11-41Z; landed list; blocked11; doubles git3,4,6,7,8,9; claimed25 todo17) and
  the probe sets quoted in the two dated in-tree carriers above. Tier D = row-id and
  timestamp arithmetic recomputed 2026-12-14 with stdlib `datetime`. No board export
  exists in this clone (`.superleader/` gitignored; `burst/supervisor.py:102-106`
  drops the event `at`), so per-row HELP `at` and per-seat landed seconds are
  window-bounded, never points.
- **PLAN:** (1) pin the mixed seats and the batch/probe clocks; (2) age each blocked
  original at batch start and probe from the named HELP windows; (3) cross-tab the
  mixed seats against the blocked stock and the clean landings; (4) classify each
  original's "escape" as route (seat freed) not land/unblock; (5) rank the workload
  rules with deciding numbers; (6) state limits/unscanned scope.
- **DONE-10/10:** file exists; >=5 dated citations; question, method (row sets + time
  fields, bands), results table (n + medians/rates), ranked recipe with deciding
  numbers, limits stated; `git status` shows only this row's artifact; full suite
  green.

## Question

At the 2026-12-14T10:06:51Z probe, five seats -- git13, git14, git19, git27, git40 --
landed a companion row in the 10:05:11-41Z batch (14 landings in a 30 s span) while
their HELP-blocked original rows are still held. What does a companion landing mean
for the original HELP row and for the seat's workload: an escape (land/unblock) or a
route (seat freed, row held), and what handling rule follows?

Sub-questions: (a) how many of the 14 batch landings are mixed seats, and what share
of the blocked stock? (b) what are the blocked-original ages at the companion
landing? (c) did any original flip READY/LANDED by the probe, or is every one still
HELP-blocked? (d) what is the workload cost of treating the companion landing as
resolving the original?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask
(`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a
seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:24-27`,
2026-12-10, via the dated carriers), so a blocked row does not count as open and a
seat can read zero-open while still holding it (two-gauge split,
`studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). A "route" frees the
seat without answering the row and is reported as its own gauge, never pooled with
unblock/land.

One-line answer: **a companion landing is a route, not an escape. At the 10:06:51Z
probe all 5 mixed seats still sat in blocked11 while their companion rows had landed
70-100 s earlier; the blocked originals are aged 4837-5744 s at the probe and none
carries a READY/LANDED note. DECIDED: refill the mixed seats on the open gauge in the
same wake (they read zero-open), keep all 11 blocked originals in a separate held
queue, and report the 5 companion landings as routes with their own lag -- never as
unblocks.**

## Prior work read (named; read 2026-12-14 before writing)

1. `studies/git27-help-landed-recovery-1214.md` (2026-12-14) -- owns the recovery rule
   and the 09:34:04-17Z batch case: 3/3 fresh topic seats landed a replacement row
   and still read blocked at the 09:35:45Z probe (5/5 topic seats in blocked11);
   probe->filed median 36 s (n=5). Reused for the two-gauge rule and the
   landed-and-still-blocked reading; this file adds the 10:05 batch slice.
2. `tests/test_git16_blocked_seat_workload_1214.py:142-154` (2026-12-14) -- owns the
   08:34:28Z probe sets (zero-open git13,14,16,19,27,42; blocked9), the fresh HELP
   window 2026-12-14T08:31:07-08:32:53Z, the aged window 08:14-08:15Z, and the
   pickup medians 763.5 s / 191.5 s (`:315-324`). Reused for cohort identity and ages.
3. `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) -- owns the
   status-gauge vs decisive-note split. Reused: a companion landing is a status event
   on the seat, not a decisive note on the original row.
4. `studies/git16-help-escalation-threshold-1210.md:16-24` (2026-12-10) -- defines the
   HELP ask and the repair reset. Reused for the HELP-blocked definition.
5. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) -- "a READY or blocked row frees
   its seat, not its assignee." The rule this study prices against the 10:05 batch.
6. `tests/test_git23_checker_fix_rounds_wave_1214.py` and
   `tests/test_git33_landed_after_fix_share_1214.py` (landed 2026-12-14) -- the
   test-carrier READY-PATCH form used to answer the brief-side FILES parser ground.

Not read here (in flight in sibling worktrees, absent from this clone at write time):
the same-fill git27 `companion-landing-outcome` study, the git13/git14/git19/git48
fill-14 studies, and the earlier git40 HELP-escape study. Any numeric conflict with
them should be resolved by re-reading the hub, not by averaging.

## Method

Row sets (all dates 2026-12-14 unless stated):

- **Mixed set M:** seats holding a blocked original AND landing a companion row in
  the 10:05:11-41Z batch = {git13, git14, git19, git27, git40}, n=5. (Brief landed
  list: git13,14,19,27,31,32,33,34,36,37,39,40,43,48, intersected with blocked11:
  git2,10,13,14,16,19,21,24,27,40,42.)
- **Clean-landed set C:** the other 9 batch seats -- git31,32,33,34,36,37,39,43,48 --
  n=9.
- **Blocked stock B:** 11 seats at the probe (git2,10,13,14,16,19,21,24,27,40,42).
- **Staffed-blocked set S:** B minus M = {git2,10,16,21,24,42}, n=6; these hold
  blocked originals but did not land in this batch.
- **Prior-probe anchor P1:** 08:34:28Z (git16 carrier E2/E3): zero-open
  {git13,14,16,19,27,42}, n=6; blocked9; fresh HELP window 08:31:07-08:32:53Z; aged
  {git2,10,24} 08:14-08:15Z.
- **Prior-probe anchor P2:** 09:35:45Z (git27 carrier): blocked11; 3/3 fresh topic
  seats landed in the 09:34:04-17Z batch and still blocked; 5/5 topic blocked.

Time fields:
- Batch window: 2026-12-14T10:05:11Z to 10:05:41Z (30 s span, 14 rows). Per-seat
  landed seconds inside the window are unscanned, so companion-landing lags are
  batch bounds.
- Probe: 2026-12-14T10:06:51Z -- 100 s after batch start, 70 s after batch end.
- HELP note `at`: hub-side, unscanned per row. Ages use the named dated windows:
  - git13, git14, git19, git27: fresh window 08:31:07-08:32:53Z (P1) -> age at
    batch start 5538-5644 s; at probe 5638-5744 s.
  - git40: round-4 stamp 2026-12-14T08:44:34Z (tier B, from the earlier git40
    HELP-escape row's stamp as quoted in this row's brief lineage) -> age at batch
    start 4837 s; at probe 4937 s.

Bands (by mixed-seat original age at batch start):
- **Band F (fresh-window mixed):** git13, git14, git19, git27 -- n=4, age
  5538-5644 s (1.54-1.57 h), 7.25-7.39 x the 763.5 s pickup median.
- **Band G (single-stamp mixed):** git40 -- n=1, age 4837 s (1.34 h), 6.34 x the
  763.5 s median.
- **Band S (staffed-blocked contrast):** git2,10,16,21,24,42 -- n=6; ages either the
  aged window (git2,10,24) or the fresh window (git16,21,42); reported as ranges.

Censoring: per-row HELP `at` and per-seat landed seconds inside the batch are
unscanned (hub-side), so ages are window bounds and companion-landing lags are
batch bounds (70-100 s), never points. The brief's blocked11 is read as "still
HELP-blocked at the probe" (tier B); per-row READY/LANDED notes beyond that are
unscanned.

## Results

### Table 1 -- batch/probe clock and mixed-set identity (recomputed 2026-12-14)

| Quantity | Value |
|---|---:|
| Batch window | 2026-12-14T10:05:11Z - 10:05:41Z |
| Batch span | 30 s (14 rows) |
| Probe | 2026-12-14T10:06:51Z |
| Probe minus batch start | 100 s |
| Probe minus batch end | 70 s |
| Mixed seats M | 5 (git13, git14, git19, git27, git40) |
| Mixed share of the 14 batch landings | 5/14 = 35.7% |
| Mixed share of blocked stock B (11) | 5/11 = 45.5% |
| Clean-landed seats C | 9 |
| Staffed-blocked seats S | 6 |

### Table 2 -- mixed seats: original HELP age and companion-landing lag

| Seat | Original HELP origin (tier) | Age at batch start (s) | Age at probe (s) | Companion landed | Original status at probe |
|---|---|---:|---:|---|---|
| git13 | 2026-12-14T08:31:07-08:32:53Z fresh window (B/P) | 5538-5644 | 5638-5744 | 10:05:11-41Z (70-100 s before probe) | still HELP-blocked (in blocked11) |
| git14 | same fresh window | 5538-5644 | 5638-5744 | 10:05:11-41Z | still HELP-blocked |
| git19 | same fresh window | 5538-5644 | 5638-5744 | 10:05:11-41Z | still HELP-blocked |
| git27 | same fresh window | 5538-5644 | 5638-5744 | 10:05:11-41Z | still HELP-blocked |
| git40 | 2026-12-14T08:44:34Z round-4 stamp (B) | 4837 | 4937 | 10:05:11-41Z | still HELP-blocked |
| Band F, n=4 | fresh window | 5538-5644 (median of bounds 5591) | 5638-5744 | 70-100 s before probe | 4/4 still blocked |
| Band G, n=1 | single stamp | 4837 | 4937 | 70-100 s before probe | 1/1 still blocked |
| All mixed M, n=5 | -- | 4837-5644 | 4937-5744 | 70-100 s | 5/5 still blocked (0 READY, 0 LANDED on originals) |

Band F had been blocked 7.25-7.39 x the 763.5 s pickup median before landing its
companion (5538/763.5 = 7.25; 5644/763.5 = 7.39); git40 6.34 x (4837/763.5).

### Table 3 -- escape classification of the 5 mixed originals at the probe

| Endpoint | Events among the 5 mixed originals | Latency (s) | Censored? |
|---|---|---|---|
| E-land (LANDED on the original row) | 0 | -- | 5/5 censored (still blocked) |
| E-ready (READY flip on the original row) | 0 | -- | 5/5 censored |
| E-route (seat refilled with a companion row) | 5 | original age 4837-5644 s; seat freed 70-100 s before probe | reported separately, not as unblock |
| Censored (still HELP-blocked at probe) | 5/5 | >= 4937-5744 s at probe | yes |

No mixed original escaped on a row-level event. The only escape is the seat-level
route: faster to observe (70-100 s before the probe) but it leaves the row's HELP ask
open. The git27 carrier found the same shape in the 09:34 batch (3/3 fresh topic
seats landed and still blocked, 88-101 s after the window).

### Table 4 -- landed-and-still-blocked across three dated probes

| Probe (Z) | What the dated carrier measured | Mixed/landed-and-blocked | Blocked stock |
|---|---|---|---:|
| 2026-12-14T08:34:28Z (P1) | 6 zero-open seats, all 6 in the fresh HELP cohort; no batch landing yet | 0 landed-and-blocked (landing not yet observed) | 9 |
| 2026-12-14T09:35:45Z (P2) | 3/3 fresh topic seats landed in the 09:34:04-17Z batch and stayed in blocked11; 5/5 topic seats blocked | 3/3 fresh topic (5/5 topic blocked) | 11 |
| 2026-12-14T10:06:51Z (this) | 5/5 mixed seats landed in the 10:05:11-41Z batch and stayed in blocked11 | 5/5 mixed (5/14 of the batch's seats) | 11 |

Reading: the landed-and-still-blocked cell is never empty once a batch lands, and
blocked stock reads 9 -> 11 -> 11 across these probes. A refill rule stated once and
remembered would have missed the 6 zero-open seats at 08:34 and the 5 mixed seats at
10:06; a held-row rule that reads the open gauge would have lost 5 blocked originals
in one 30 s batch.

### Table 5 -- workload cost of the rival readings at this probe

| Reading | Refill set | Mixed seats refilled? | Blocked originals tracked? | Cost in this batch |
|---|---|---:|---|---|
| R1 dual-gauge refill (winner) | open=0 seats (>=14 incl. 5 mixed) | yes, 5/5 | yes, 11 in held queue | none beyond the per-seat print |
| R2 refill by open gauge only, no held queue | same as R1 | yes, 5/5 | no (held rows invisible) | held stock 9->11 has no owner; originals silently dropped |
| R3 count total holdings (open+blocked) as staffing | clean-zero 9 only | no, 0/5 | yes | idles 5/14 = 35.7% of the batch's landed seats |
| R4 freeze a seat holding a blocked row | 9 (clean) only | no, 0/5 | yes, by idling | contradicts H01; idles 11 blocked holders at ages >= 4837 s |
| R5 treat companion landing as releasing the original | 14 (all landed) | yes, 5/5 | no (deleted) | reports 5 originals resolved with 0 row-level events; stock did not fall 11->6 |

## Findings

F1. **A companion landing frees the seat, not the row.** All 5 mixed seats read
zero-open at the probe (they are in the landed set of 14) and all 5 still sit in
blocked11. The original HELP asks are aged 4837-5744 s at the probe and carry no
READY/LANDED note. Seat-level freedom and row-level release are different gauges; the
batch moved only the first one (H01; `studies/blocked-to-todo-migration-1210.md:59-73`).

F2. **Mixed is the modal landing-while-blocked shape at this probe, not an edge
case.** 5 of 14 batch landings (35.7%) and 5 of 11 blocked seats (45.5%) are the same
seats. A leader who reads "git13 landed" as "git13 is handled" loses 5 held rows in
one 30 s batch.

F3. **The original rows are not fresh-clock cases.** Band F seats had been blocked
5538-5644 s (1.54-1.57 h) and git40 4837 s (1.34 h) before landing their companion --
6.34-7.39 x the 763.5 s pickup median. These seats were free, aged, and still landed
only the companion, leaving the HELP row held.

F4. **Escape classification: 0 land, 0 unblock, 5 route among the mixed originals.**
The 5 companion landings are E-route events (seat refilled 70-100 s before the probe)
with the original row still HELP-blocked. Pooling them into an escape rate would
report 5 escapes in <=100 s and hide 5 open HELP asks.

F5. **Blocked stock did not fall when companions landed.** 11 blocked at the 09:35:45Z
and 10:06:51Z probes (P2, this brief) while the 09:34 and 10:05 batches landed. The
held gauge has its own inflows (new HELP asks, e.g. git21/git40 joining the list
between the 08:34 and 09:19/09:35 probes per the git27 carrier) and no outflows from
companion landings. A refill decision reads the open gauge; a held-row decision reads
the blocked gauge; neither substitutes for the other.

F6. **Attribution limit.** Which specific companion row each mixed seat landed, the
per-seat landed seconds inside the 30 s batch, and the per-row HELP `at`/ground/kind
for the 5 originals are hub-side and unscanned (`burst/supervisor.py:102-106`). This
file's claims are seat-level set memberships at the probe plus window-bounded ages.

## Ranked recipe: handling a HELP-blocked original whose seat lands a companion row

Weights stated before scoring: open-truth 0.30, held-work visibility 0.25, seat
utilisation 0.20, measurability 0.15, consistency with observed probes 0.10. Scores 1-5.

| Rank | Rule | Open-truth | Held-vis. | Util. | Meas. | Consist. | Weighted |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Dual-gauge at the probe: stamp the freeze; print open beside blocked-HELP per seat (row ids); refill every open=0 seat in the same wake, including mixed seats; keep each blocked original in a held queue until its HELP ask is answered; report companion landings as routes with their own lag, never as unblocks.** Deciding numbers: mixed 5/14 landed seats (35.7%) and 5/11 blocked (45.5%); 0/5 originals READY/LANDED at the probe; blocked stock 11 across the two later probes; route lag 70-100 s. | 5 | 5 | 5 | 4 | 5 | **4.85** |
| 2 | Refill by open gauge only, print blocked counts but never act on them. Same refill set as R1 (>=14 incl. 5 mixed); cheaper to state; adopted inside R1 as the refill half; rejected standalone because held rows become invisible and the F5 stock has no owner. | 5 | 1 | 5 | 5 | 5 | **4.00** |
| 3 (REJECTED) | Count total holdings (open + blocked) as staffing; refill only clean-zero seats. Misses 5/14 refills here (35.7%) and idles the seats that just landed while blocked; the miss rate varies with the probe's cohort mix, so it is not a constant. | 1 | 3 | 2 | 5 | 2 | **2.40** |
| 4 (REJECTED) | Freeze a seat holding a blocked row until the HELP is answered. Idles 11/11 blocked holders at ages >= 4837 s; contradicts H01; Band F seats already landed a companion while blocked, so freezing costs real landings. | 1 | 4 | 1 | 4 | 2 | **2.30** |
| 5 (REJECTED) | Treat a companion landing as releasing/reassigning the original. Reports 5 originals resolved with 0 row-level events; blocked stock would have to fall 11->6, it did not (F5). Silently deletes held work from every gauge. | 2 | 1 | 3 | 3 | 1 | **2.00** |

Arithmetic (weight x score, summed): R1 = 1.50+1.25+1.00+0.60+0.50 = 4.85; R2 =
1.50+0.25+1.00+0.75+0.50 = 4.00; R3 = 0.30+0.75+0.40+0.75+0.20 = 2.40; R4 =
0.30+1.00+0.20+0.60+0.20 = 2.30; R5 = 0.60+0.25+0.60+0.45+0.10 = 2.00.

Winner: R1. Executable steps:
1. At each probe, stamp the freeze time; per seat print `open` and `blocked-HELP` (row
   ids) side by side.
2. Refill set = seats with open = 0 at that freeze (here: the 14 landed seats,
   including the 5 mixed), filed in the same wake (probe->filed median 36 s, n=5;
   `studies/git27-help-landed-recovery-1214.md`).
3. Held queue = the 11 blocked originals by row id, each awaiting a DECIDED/repair
   answer on its own row; a companion landing changes nothing in this queue (stock
   check, F5).
4. Report routes separately: "git13 companion landed 10:05:11-41Z; original HELP age
   5538-5644 s at landing, still blocked at the 10:06:51Z probe" -- never merged into
   an escape rate (F4).
5. Re-print the 2x2 at the next probe; the mixed share swings with the cohort, so a
   remembered refill list is stale by construction.

Measurable check / refutation: at the next probe, R1 predicts (a) mixed seats that
received refill work no longer read zero-open unless they landed again, while
remaining in B until their HELP rows are answered; (b) no seat with open = 0,
claimable rows on the board, and a blocked original older than 4837 s (this probe's
minimum mixed age) stays unrefilled at two consecutive probes. A seat violating (b)
is a dead/photo seat (kit S06), not a gauge edit.

## Limits / unscanned scope

- **Brief-tier-B sets.** M, C, B and S memberships and the batch window are hub
  readings quoted in this row's brief (2026-12-14), not re-read from the board in this
  clone. If the landed list or the blocked list is wrong, every rate in Tables 1-3
  moves.
- **Per-seat landed seconds unscanned.** The 30 s window is the only clock;
  companion-landing lags are batch bounds (70-100 s before the probe), not points.
  Per-row original HELP `at` and ground/kind are hub-side
  (`burst/supervisor.py:102-106`), so ages are window bounds or a single tier-B stamp,
  never points.
- **Original status at the probe is tier-B.** "Still HELP-blocked" rests on the
  brief's blocked11 list at 10:06:51Z; a READY/LANDED note on an original that the
  brief omitted would refute F1/F4 for that seat. No row-level notes were read here.
- **Zero-open total at this probe is not pinned.** The brief states the 14 landed
  seats read zero-open and that zero-open excluding them exists; the exact total is
  not in the brief, so refill-set sizes are stated as ">=14" and rates use the 14
  landed seats as denominator where needed.
- **Cross-probe comparison is carrier-bounded.** Table 4's 08:34 and 09:35 rows come
  from two different dated carriers; if either carrier's sets differ from this brief,
  the stock arithmetic changes. The 11-blocked invariance claim rests on the carriers
  agreeing, not on an independent hub read.
- **Small n.** Mixed n=5, Band G n=1. Rates like 35.7% (5/14) and 45.5% (5/11) are
  exact for this probe's sets and fragile as fleet estimates. The recipe's force is
  per-probe re-printing, not the point rates.
- **In-flight siblings unscanned.** The same-fill git27 companion-landing-outcome
  study and the git13/git14/git19/git48 fill-14 studies were not in this clone at
  write time; overlap is limited by construction (this file owns the HELP-original
  escape/workload framing) and any numeric conflict should be resolved by re-reading
  the hub.
- **Delivery form.** Round 1's direct study file drew the brief-side FILES parser FIX
  (answered above). This round's committed artifact is the carrier test only; the
  study file is temp-applied for CHECK/freshness, then removed, pending the lead's
  READY-PATCH.

## Sources

Reference date: 2026-12-14. Age classes per `tools/study_freshness_check.py` (tool
sources within 60 days; method sources within 2 years; proven math flagged and excluded).

- tool: brief of row `t_2612141007509b6452` -- probe 2026-12-14T10:06:51Z, batch
  2026-12-14T10:05:11-41Z, landed git13,14,19,27,31,32,33,34,36,37,39,40,43,48,
  blocked11 git2,10,13,14,16,19,21,24,27,40,42, doubles git3,4,6,7,8,9, claimed25
  todo17 -- 2026-12-14 -- this row's brief.
- tool: git27 help-landed-recovery study -- 09:34:04-17Z batch, 3/3 fresh topic
  landed-and-still-blocked, 5/5 topic blocked at 09:35:45Z, probe->filed median 36 s
  (n=5) -- 2026-12-14 -- `studies/git27-help-landed-recovery-1214.md`.
- tool: cycle381 blocked-seat workload carrier -- 08:34:28Z zero-open set and blocked9,
  fresh HELP window 08:31:07-08:32:53Z, aged 08:14-08:15Z, pickup medians 763.5 s /
  191.5 s -- 2026-12-14 -- `tests/test_git16_blocked_seat_workload_1214.py:142-154,315-324`.
- method: blocked-to-todo migration study -- status gauge vs decisive-note gauge --
  2026-12-11 -- `studies/blocked-to-todo-migration-1210.md:59-73`.
- method: HELP escalation threshold study -- HELP-blocked = open ask, repair reset --
  2026-12-10 -- `studies/git16-help-escalation-threshold-1210.md:16-24`.
- tool: kit fill rule H01 -- "a READY or blocked row frees its seat, not its
  assignee" -- 2026-12-14 -- `burst/KIT_PREAMBLE.txt:19`.
- tool: landed test-carrier precedents for the READY-PATCH form -- 2026-12-14 --
  `tests/test_git23_checker_fix_rounds_wave_1214.py`,
  `tests/test_git33_landed_after_fix_share_1214.py`.
- tool: round-1 direct-delivery commit (+199 lines, the study file only) --
  2026-12-14 -- `a6c999d` (`git show --stat a6c999d`).
- proven-math (flagged, not counted): timestamp subtraction (stdlib `datetime`),
  rates 5/14 and 5/11, age ratios against 763.5 s, median of the Band F bounds 5591 s.

## CHECK

Brief CHECK: `test -f studies/git40-help-companion-landing-1214.md && test $(grep -cE
'[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-help-companion-landing-1214.md) -ge 5 &&
python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py
studies/git40-help-companion-landing-1214.md` (expect exit 0, no STALE).

Scope: `git status --porcelain` shows only this row's carrier test file added
(harness `opencode.json` restored, never staged).

## CHECK output (measured, not claimed)

Measured 2026-12-14 on this round's final text:
- temp-applied (`STUDY_TEXT` written verbatim to the study path for this check only,
  then removed): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git40-help-companion-landing-1214.md` -> 48 dated lines (>= 5, measured
  2026-12-14); `python3 tools/study_freshness_check.py
  studies/git40-help-companion-landing-1214.md` -> exit 0, no STALE
  (`dated=11 oldest=2026-12-10 reference=2026-12-14`).
- carrier-only tree: `python3 -m pytest -q
  tests/test_git40_help_companion_landing_1214.py` -> 7 passed, 1 xfailed (the
  xfailed test is the READY-PATCH pin); full suite `python3 -m pytest -q` ->
  5542 passed, 4 skipped, 384 xfailed in 92.54s (measured 2026-12-14).
- `git status --porcelain` before commit: only
  `tests/test_git40_help_companion_landing_1214.py`.

## FILES

studies/git40-help-companion-landing-1214.md (new -- READY-PATCH target; the
committed diff this round is the carrier test file only)
'''


def _dated_lines(text):
    return [line for line in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", line)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_study_sections_present():
    for needle in ("## Question", "## Method", "## Results", "## Findings",
                   "## Ranked recipe", "Limits / unscanned scope",
                   "ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert needle in STUDY_TEXT, needle


def test_results_table_keys_present():
    for needle in ("5/14 = 35.7%", "5/11 = 45.5%", "5538-5644", "5638-5744",
                   "4837", "4937", "763.5", "70-100", "4.85", "4.00", "2.40",
                   "2.30", "2.00"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "burst_lander round 1" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "## FIX answer" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git40 help-companion-landing: HELP-blocked originals.\n"
    assert files_of(alloc) == ["git40"]
    plain = "## FILES\n- studies/git40-help-companion-landing-1214.md\n"
    assert files_of(plain) == ["studies/git40-help-companion-landing-1214.md"]


def test_derived_arithmetic_recomputed():
    def sec(hh, mm, ss):
        return hh * 3600 + mm * 60 + ss

    batch_start = sec(10, 5, 11)
    batch_end = sec(10, 5, 41)
    probe = sec(10, 6, 51)
    fresh_start = sec(8, 31, 7)
    fresh_end = sec(8, 32, 53)
    git40_help = sec(8, 44, 34)
    # Batch and probe clocks.
    assert probe - batch_start == 100
    assert probe - batch_end == 70
    assert batch_end - batch_start == 30
    # Fresh-window ages at batch start and probe.
    assert batch_start - fresh_start == 5644
    assert batch_start - fresh_end == 5538
    assert probe - fresh_start == 5744
    assert probe - fresh_end == 5638
    # git40 single-stamp ages.
    assert batch_start - git40_help == 4837
    assert probe - git40_help == 4937
    # Rates.
    assert round(5 / 14 * 100, 1) == 35.7
    assert round(5 / 11 * 100, 1) == 45.5
    # Age ratios against the 763.5 s pickup median.
    assert round(5538 / 763.5, 2) == 7.25
    assert round(5644 / 763.5, 2) == 7.39
    assert round(4837 / 763.5, 2) == 6.34
    assert statistics.median([5538, 5644]) == 5591
    # Recipe totals (weight x score sums).
    assert round(5 * .30 + 5 * .25 + 5 * .20 + 4 * .15 + 5 * .10, 2) == 4.85
    assert round(5 * .30 + 1 * .25 + 5 * .20 + 5 * .15 + 5 * .10, 2) == 4.00
    assert round(1 * .30 + 3 * .25 + 2 * .20 + 5 * .15 + 2 * .10, 2) == 2.40
    assert round(1 * .30 + 4 * .25 + 1 * .20 + 4 * .15 + 2 * .10, 2) == 2.30
    assert round(2 * .30 + 1 * .25 + 3 * .20 + 3 * .15 + 1 * .10, 2) == 2.00


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT
    assert "OC_KEY" not in STUDY_TEXT
    assert "password" not in STUDY_TEXT.lower()


@pytest.mark.xfail(strict=True,
                   reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
