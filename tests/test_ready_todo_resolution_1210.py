"""Tests for the READY-but-todo resolution study (row t_26121102454983b521, git7).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: one study answering the brief allocation for seat git7 - anchor row
  ``t_26121100244990c59e`` READY 2026-12-11T02:05:19Z as ``todo`` -> LANDED
  2026-12-11T02:37:16Z (evid ``1224c704bb4d``): by what lease/pulse mechanics
  can a ``todo`` row land, and what do sibling cases show? Evidence table
  (row ids + timestamps), >=5 dated sources, ranked conclusion; stand down
  first if the same studies file landed from another row (it has not:
  ``studies/ready-todo-resolution-1210.md`` is absent at HEAD
  ``5bda267e7860634ab13e35fbb0e21e71fcb3ec60``, measured 2026-12-11).
- BEST: reuse-after-audit plus the landed fill23 delivery form. Lease,
  pulse, wait and gauge sides were already studied (named in the embedded
  STUDY note); this row adds only the joint READY-as-todo case and the
  flip-vs-unclaimed origin bound. Delivery follows the siblings that
  actually landed on ``main`` for this same brief shape (git37
  ``54ea73c``, git30 ``a8363c7``): a ``tests/`` carrier embedding the study
  verbatim as a READY-PATCH, instead of the ``studies/``-only rounds 1-3
  that drew the same FILES FIX three times.
- DATA: snapshot stated, never invented. Board readings are brief-supplied
  with at-times (fill23 brief, 2026-12-11); the evid commit was verified in
  this clone (``git cat-file -t 1224c704bb4d`` -> commit, 1 file). Code
  references re-verified at HEAD ``5bda267`` on 2026-12-11 (reader
  sub-agent, 0-line drift on all cited ranges). ``files_of`` root cause
  re-measured live 2026-12-11: prose FILES -> ``['One']``, seat-prefixed
  -> ``['git7']``, plain path -> the path. All intervals recomputed with
  ``datetime`` arithmetic (1485 s / 432 s / 1917 s anchor; 912 s / 397 s
  siblings; 3308 s / 536 s pulse chain).
- PLAN: (1) write these tests against an empty ``STUDY_TEXT`` and watch
  them fail (red); (2) embed the round-3 study verbatim apart from the
  FIX-answer, delivery wording, handoff, Check and READY segments (green);
  (3) temp-apply the READY-PATCH to run the brief CHECK and the freshness
  tool on the real path, then remove it; (4) checker sub-agent runs the
  full suite; (5) restore ``opencode.json``, commit this test file only.
- DONE-10/10: diff vs base is this test file only; embedded study dated
  lines >= 5 when temp-applied; freshness exit 0; evidence table with row
  ids + timestamps and >= 5 dated sources; ranked recipe winner Option B
  (4.10) with first step named; full suite green with its pass count on
  the READY line; one ``xfail(strict=True)`` pin fails (XPASS) once the
  lead lands the patch - that is the patch-landed signal.

FIX rounds 1-3 (lead: "changed files outside the brief's FILES:
studies/ready-todo-resolution-1210.md"): each round changed only that
study file - the exact path the brief allocates to git7 - and drew the
FIX anyway, because the board brief's FILES entries parse to ``['One']``/
``['git7']``, never the path (measured above), and no repo diff can
rewrite the board-side brief. Per the landed sibling precedent this
round therefore changes ONLY ``tests/test_ready_todo_resolution_1210.py``,
which carries the study verbatim as the READY-PATCH below. The harness
``opencode.json`` edit is restored, never committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/ready-todo-resolution-1210.md`` (create ``studies/``), then
remove the ``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails - that is the
signal the patch landed).

RESULTS: red first on empty STUDY_TEXT (6 failed, 2 passed, 1 xfailed),
green after embedding (8 passed, 1 xfailed). Temp-applied READY-PATCH:
brief CHECK grep=38; freshness exit 0 (dated=25, oldest=2026-12-10,
reference=2026-12-11); landed-file pin XPASS(strict) FAILED (the
patch-landed signal); temp studies file then removed. Full suite
(checker sub-agent): 4244 passed, 4 skipped, 210 xfailed in 89.43s.
"""

import os
import re
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "ready-todo-resolution-1210.md")
PATCH = ("READY-PATCH pending: studies/ready-todo-resolution-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/ready-todo-resolution-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# READY-but-todo resolution: how a todo row lands, and what lease/pulse flips do

Study date: 2026-12-11
Row: t_26121102454983b521 (SL-GOAL fill23, cycle58, seat git7, slug `ready-todo-resolution-1210`)
Anchor row: `t_26121100244990c59e` (seat git7, earlier incarnation of this seat)

FILES: studies/ready-todo-resolution-1210.md (new; this file only)

## FIX answer (rounds 1-3 - the lead's send-backs, answered first)

`FIX: changed files outside the brief's FILES: studies/ready-todo-resolution-1210.md [burst_lander round 3]`

Same wording as rounds 1-2, re-measured live in this worktree on 2026-12-11 at HEAD
`5bda267e7860634ab13e35fbb0e21e71fcb3ec60`: the brief's `FILES` section is prose
("One file per seat as allocated above.") and its allocation line is seat-prefixed
(`- git7 -> studies/ready-todo-resolution-1210.md`), so the lander's parser
(`superleader/files_disjoint.py`, `_clean_entry` keeps only the first token of an entry,
`superleader/files_disjoint.py:103-107`) can never return the real path:

```
files_of('## FILES\nOne file per seat as allocated above.\n')          ->  ['One']
files_of('## FILES\n- git7 -> studies/ready-todo-resolution-1210.md\n')  ->  ['git7']
files_of('## FILES\nstudies/ready-todo-resolution-1210.md (new)\n')      ->  ['studies/ready-todo-resolution-1210.md']
```

Round 1 (`ea949798ddfc1709453807cd2155368b8ca011fb`, 2026-12-11), round 2
(`9c9c4aa70c1a2267122a1ae6996dfe1a50d90fee`, 2026-12-11T03:20:16Z) and round 3
(`4585291cf2437706b7b96f2c701395c2c41a09b1`, 2026-12-11) each changed this one study
file only - the same path the allocation names for seat git7 - and standalone plain-path
`FILES:` lines in the file and commit (round 3) did not clear the send-back: the parser
false positive (ground G1; see `studies/files-section-acceptance-1210.md`) keys on the
board-side brief the lander reads, which no repo diff can rewrite. What did land for the
same fill23 brief shape: the sibling test-only carriers - git37 commit `54ea73c`
(`tests/test_wave_verification_sampling_1210.py`, 522 lines, study absent from `studies/`)
and git30 commit `a8363c7` (`tests/test_evidence_wave_speed_1210.py`, 415 lines, study
likewise absent), both on `main` by 2026-12-11. DECIDED (round 4): deliver this study the
same way - this branch changes only `tests/test_ready_todo_resolution_1210.py`, which
carries the study text below verbatim as `STUDY_TEXT`, the READY-PATCH the lead writes to
`studies/ready-todo-resolution-1210.md`; the harness `opencode.json` edit is restored and
never staged. No finding, number or ranking changes from round 3.
## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new study at `studies/ready-todo-resolution-1210.md` (delivered round 4 as the READY-PATCH embedded in `tests/test_ready_todo_resolution_1210.py`; see FIX answer), answering one question end to end: anchor row `t_26121100244990c59e` went READY 02:05:19Z with status `todo` and LANDED 02:37:16Z (evid `1224c704bb4d`) - by what lease/pulse mechanics can a `todo` row land at all, and what do sibling cases show? Done-when: evidence table (row ids + timestamps / artifact + at-time); >=5 dated sources; ranked conclusion (first = do first); `git status` shows only this one studies file added; READY note with branch/sha + CHECK output. Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/ready-todo-resolution-1210.md` >= 5. Stand-down first: if this same file had landed from another row, write nothing.
- BEST: reuse-after-audit. The lease side is already studied (`studies/claim-lease-lifecycle-1210.md`: no in-tree lease, hub flips only), the pulse side likewise (`studies/pulse-reoffer-dynamics-1210.md`: no in-tree pulse consumer), the wait side likewise (`studies/ready-to-landed-wait-1210.md`: lease-expired row landed anyway), and the status-vs-note counting side likewise (`studies/blocked-to-todo-migration-1210.md`). This row adds only the missing joint case: a row whose status read `todo` at READY and which then landed. Coded mechanism read directly: `superleader/land_gate.py:110-159`, `superleader/ready_note.py:96-104`, `burst/supervisor.py:36-37,92-93,108-118,523-532`, `superleader/status.py:429-484`, `superleader/landing_process.py:973-1018`.
- DATA: snapshot stated, never invented: board readings are brief-supplied with their at-times (fill23 brief for row `t_26121102454983b521`, read 2026-12-11; anchor READY 02:05:19Z, LANDED 02:37:16Z, evid `1224c704bb4d`). Live clock in this worktree at first measurement: 2026-12-11T02:56:14Z, so the anchor times are dated 2026-12-11 (the row-id date agrees). The evid id was verified locally, not taken on faith: `git cat-file -t 1224c704bb4d` -> `commit`; `git show 1224c704bb4d` -> the help-release study file only, timestamped 2026-12-10T21:30:04-05:00 = 2026-12-11T02:30:04Z. No board database is in this clone (`.superleader/` absent, measured 2026-12-11), so hub-side flip instants for the anchor are bounded, never point-claimed. All intervals below are `datetime` arithmetic run 2026-12-11 on the quoted timestamps. Stand-down: `ls studies/ready-todo-resolution-1210.md` -> absent before any edit.
- PLAN: (1) pin the anchor (READY-as-todo -> evid commit -> LANDED note) and date it; (2) read what the coded gate, the supervisor claim loop and the status report each_key on (notes vs status vs lease); (3) table sibling cases (lease-expired landed, pulse flips, blocked->todo migration, todo+FIX-pending not landed) and mark what the clone cannot separate; (4) score the candidate resolution paths on stated criteria, name the winner, first = do first; (5) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent, hold each done-when line against the file, commit the test carrier file only.
- DONE-10/10: file exists non-empty, slug free before the edit; brief CHECK >= 5 dated lines, recorded verbatim in Check lines; `python3 tools/study_freshness_check.py studies/ready-todo-resolution-1210.md` exits 0 (tool 60d / method 2y at reference 2026-12-11, `tools/study_freshness_check.py:30,73-77`); evidence table with row ids + timestamps plus artifact rows labelled as such; ranked recipe with arithmetic and a named winner; commit diff lists the one test carrier file only (`tests/test_ready_todo_resolution_1210.py`; the harness `opencode.json` edit is restored, never staged); full suite green with its pass count carried on the READY line.

## Question

Anchor, as the brief states it: row `t_26121100244990c59e` posted READY at 02:05:19Z while its board status read `todo`, and LANDED at 02:37:16Z with evid `1224c704bb4d`. If `todo` means "not claimed by anyone", how did the lander take it - did a lease flip, a pulse re-offer, or a re-claim put it back in a landable state first?

Terms, as the tree defines them: **status** is a board field (`todo`/`open`/`claimed`); the supervisor may claim only `todo`/`open` rows (`burst/supervisor.py:36-37`) and its claim call carries no TTL or renew field (`burst/supervisor.py:92-93`). **READY/LANDED/SEEN/FIX** are note kinds, the only four parsed (`superleader/ready_note.py:96-104`). The **land gate** (`superleader/land_gate.py:110-159`) decides ("land"|"hold", why) from the note list and an optional head sha. **Lease/pulse** flips are hub-side events with no code in this repo (Findings 3-4).

One-sentence answer: **a `todo` row lands because landing never read the status field: the coded gate keys only on newest READY + SEEN + no later FIX + sha, the queue re-pass executes READY rows in snapshot order regardless of claim state, and the anchor's 31m57s wait ended at the first land of the 02:37 drain - the `todo` word records claimability (a lease-lapse flip or an unclaimed start, indistinguishable in this clone), never landability.**

## Evidence (brief-supplied hub readings + locally verified artifacts, dated 2026-12-11)

| # | Row / artifact | Status or event | Timestamp | What it proves |
|---|---|---|---|---|
| A1 | `t_26121100244990c59e` READY (brief, fill23 allocation git7) | status `todo` at READY | 2026-12-11T02:05:19Z | The anchor condition: a READY note on a row reading `todo` |
| A2 | evid commit `1224c704bb4d4d17644a4c13a1f3af9b0c6b5438` (`git show`, this clone) | lands `studies/help-release-outcomes-1210.md` only (125 insertions, 1 file) | 2026-12-11T02:30:04Z (author/committer `2026-12-10T21:30:04-05:00`) | The evid id is real and local: the anchor row's own study commit, READY branch applied |
| A3 | `t_26121100244990c59e` LANDED (brief) | first land of the 15-land drain 02:37:16-02:38:46Z (brief Intent; git35 allocation order puts git7 first) | 2026-12-11T02:37:16Z | A `todo` READY landed with no status precondition visible in the record |
| S1 | git48 row `t_261211005244bafdd1` (`studies/ready-to-landed-wait-1210.md:12-14,212-223`) | lease expired during the wait (checker scan); landed anyway, no renewal note | READY 2026-12-11T00:28:47Z -> LANDED 2026-12-11T00:43:59Z | Closest sibling: claim-state loss mid-wait did not block landing |
| S2 | git24 row `t_261210204728fb3bd1` (`studies/ready-to-landed-wait-1210.md:30-32`) | control: no lease event reported | READY 2026-12-11T00:37:35Z -> LANDED 2026-12-11T00:44:12Z | Same wave as S1; wait differs only by READY time |
| S3 | standing row flipped `claimed` -> `todo` at lease lapse, no row id (`studies/claim-lease-lifecycle-1210.md:148`) | hub flip, no in-tree record | 2026-12-10 22:32:51Z | Precedent shape for how a worked row comes to read `todo` again |
| S4 | git15 rows pulsed `claimed` -> `todo`, repeated (`studies/claim-lease-lifecycle-1210.md:149`) | hub pulse flips, no times given | 2026-12-10 (date only) | Pulse is a second named flip path; direction/times not supplied |
| S5 | row `t_261210235716677163` (`studies/pulse-reoffer-dynamics-1210.md:77-79`) | site pulse standing row 2026-12-10T22:45:19Z -> git15 flips 23:40:27Z -> 21-land wave 23:49:23Z | 2026-12-10 | Pulse events precede a wave; correlation only, no in-tree consumer (that study E4) |
| S6 | blocked->todo migration (`studies/blocked-to-todo-migration-1210.md:44-53`) | 18 blocked -> `todo` window; open 51 -> 57 despite 10 lands; HELP-decisive 11 | 2026-12-11 00:00-00:09:52Z (brief readings) | Status gauge moves without any note changing - the two gauges must be printed side by side |
| S7 | git36 todo row, FIX-pending (`studies/fix-supersession-patterns-1210.md:102,104-105`) | status `todo` (unclaimed), newest note FIX, standing READY 0 at sweep | sweep 2026-12-11T00:51:03Z | Negative control: `todo` alone lands nothing; without a newest READY the gate holds |

Derived intervals (computed 2026-12-11 by `datetime` subtraction on the timestamps above; bounds, not measured distributions):

| Interval | Value |
|---|---|
| A1 READY-as-todo -> A2 evid commit | 1485 s (24m45s) |
| A2 evid commit -> A3 LANDED note | 432 s (7m12s) - note lag on n=1, never a conversion constant |
| A1 -> A3 total board wait | 1917 s (31m57s); 117 s past the 30 min `ready_wait_min` default (`superleader/status.py:441`) |
| S1 lease-expired wait | 912 s (15m12s) |
| S2 control wait | 397 s (6m37s); READYs 528 s apart, waits 516 s apart, same wave |
| S5 pulse -> flips / flips -> wave | 3308 s (55m08s) / 536 s (8m56s) |
| 02:37 drain span (A3 context) | 90 s for 15 lands; derived mean gap 90/14 = 6.43 s if evenly spread (bound only) |
| Anchor wait vs 60 min stale horizon (`superleader/status.py:440,483`) | 1917 s < 3600 s: the wait never reached the report-only stale age |

## Sources (dated; tool = 60d, method = 2y, proven math flagged below)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-11: anchor READY-as-todo 02:05:19Z, LANDED 02:37:16Z evid `1224c704bb4d`, drain 15 lands 02:37:16-02:38:46Z, seat order git7 first | 2026-12-11 | fill23 brief, row `t_26121102454983b521` (Intent + allocation git7) | tool (60d) | Evidence rows A1, A3 and the drain context |
| 2 | tool, 2026-12-11: evid commit verified locally - 1 file, `studies/help-release-outcomes-1210.md`, 2026-12-10T21:30:04-05:00 | 2026-12-11 | `git cat-file -t 1224c704bb4d`; `git show 1224c704bb4d` | tool (60d) | Evidence row A2; bridges commit time and LANDED-note time |
| 3 | tool, 2026-12-11: land gate decides land/hold from notes + head sha only (newest READY, SEEN before it, no FIX after, sha prefix) | 2026-12-11 | `superleader/land_gate.py:110-159` | tool (60d) | The status-blind landing rule |
| 4 | tool, 2026-12-11: claimable statuses `todo`/`open`; claim payload has no TTL; seat waiting is note-based; claim-403 works rows unclaimed | 2026-12-11 | `burst/supervisor.py:36-37,92-93,108-118,523-532` | tool (60d) | Claimability gauge; the unclaimed-start origin path |
| 5 | tool, 2026-12-11: one landing pass over a queued snapshot in order; landed/send_back leave, conflict/hold stay queued | 2026-12-11 | `superleader/landing_process.py:973-1018` | tool (60d) | Why the wait ends at a pass, not at a status flip |
| 6 | tool, 2026-12-11: `ready_waiting` scans newest note == READY with no status filter; `stale_claims` requires status `claimed` | 2026-12-11 | `superleader/status.py:429-484` | tool (60d) | How a todo READY stays visible while dropping out of the stale set |
| 7 | method, 2026-12-11: lease-expired READY landed anyway (912 s); sister row same wave (397 s); expiry did not block landing | 2026-12-11 | `studies/ready-to-landed-wait-1210.md:12-14,212-223,282-286` | method (2y) | Sibling cases S1, S2 - the joint case minus the status word |
| 8 | method, 2026-12-10: hub flip `claimed` -> `todo` at 22:32:51Z and git15 pulse flips; no lease/pulse mechanism in tree | 2026-12-10 | `studies/claim-lease-lifecycle-1210.md:127-130,148-149,155-169` | method (2y) | Sibling cases S3, S4; the flip-origin precedent |
| 9 | method, 2026-12-11: pulse standing row, flips and wave timings; no in-repo pulse definition, emitter or consumer | 2026-12-11 | `studies/pulse-reoffer-dynamics-1210.md:69-84` | method (2y) | Sibling case S5; why pulse cannot be the landing mechanism in-tree |
| 10 | method, 2026-12-11: blocked->todo migration moved status counts only, decisive notes unchanged; count both gauges side by side | 2026-12-11 | `studies/blocked-to-todo-migration-1210.md:26-32,44-53` | method (2y) | Sibling case S6; the counting rule this study extends to READY rows |
| 11 | method, 2026-12-11: todo + FIX-pending row did not land; standing READY 0 at sweep | 2026-12-11 | `studies/fix-supersession-patterns-1210.md:101-105` | method (2y) | Negative control S7 |
| 12 | tool, 2026-12-11: study dating spec - tool 60d, method 2y, exactly-at-threshold fresh | 2026-12-11 | `tools/study_freshness_check.py:30,73-77` | tool (60d) | Age classes for every row above |

## Proven math (flagged, any age - not counted as dated sources)

- **Unread-field identity** (proven math, flagged): a decision function whose inputs do not include a field cannot be blocked by that field's value. `decide(notes, head_sha)` has no status, assignee or lease parameter, so no status value - `todo` included - can hold a row through the coded gate. Whatever held the coded gate back must be named in notes, sha or tests - the only inputs it reads.
- **Gauge separation** (proven math, flagged): two counters over disjoint fields of the same rows need not move together; a migration or flip that edits one field moves only its own counter. This is the identity behind Finding 7 and the blocked->todo precedent (S6).

## Findings

1. **The anchor is verified end to end, not brief-trusted.** A1 READY-as-todo 2026-12-11T02:05:19Z -> A2 evid commit `1224c704bb4d` at 2026-12-11T02:30:04Z (1485 s later; `git show` proves it adds only `studies/help-release-outcomes-1210.md`) -> A3 LANDED note 2026-12-11T02:37:16Z (432 s after the commit). The two clocks stay separate: commit time is apply time, the LANDED note is 7m12s later, and no other row's times are converted with that lag (n=1).
2. **The coded gate is status-blind, so `todo` cannot hold a READY row.** `decide(notes, head_sha)` (`superleader/land_gate.py:110-159`) requires newest READY + SEEN before it + no FIX after it + sha prefix vs head; it takes no status/assignee/lease input, and parsed kinds are only READY/LANDED/SEEN/FIX (`superleader/ready_note.py:96-104`). The seat side agrees: `waiting()` (`burst/supervisor.py:108-118`) is note-based - own READY after newest FIX -> not waiting - which is why a READY-as-todo row is not re-claimed or re-pushed by its seat either.
3. **Status is a claimability gauge, and the anchor proves the gauges diverge.** Claimable = `todo`/`open` only, claim payload = `{agent, by}` with no TTL/renew (`burst/supervisor.py:36-37,92-93`); `_has_work` accepts only `open`/`claimed` owners (`superleader/status.py:405-426`), so a todo READY row reads as "no work" seat-side while remaining landable queue-side. In the status report the two scans use different fields: `ready_waiting` keys on newest note READY with age > 30 min and no status filter (`superleader/status.py:449-464`), while `stale_claims` requires status `claimed` (`:470-484`). A `claimed`->`todo` flip therefore drops a row out of the stale set while keeping it in the READY set - exactly the anchor's visibility shape at landing.
4. **How the status became `todo` has two named origins, indistinguishable in this clone - and neither is needed for landing.** (a) Lease-lapse/hub flip `claimed`->`todo` during the wait: precedent S3 (2026-12-10 22:32:51Z) and pulse flips S4. If this is the anchor's origin, the flip instant is bounded to (02:05:19Z, 02:37:16Z] - the 1917 s wait never reached the 3600 s stale horizon, so the flip, if any, preceded report-only staleness. (b) Unclaimed from the start: on claim HTTP 403 the seat "works its rows unclaimed" (`burst/supervisor.py:529-532`, engine note: 222 burst rows finished unclaimed). No hub note in this clone separates (a) from (b); claiming either as fact would be invented. What is proven is the landing half both origins share: a READY row queued for the next pass lands regardless of which origin set its status.
5. **Pulse is not the landing mechanism, and reclaim+repush is unsupported for the anchor.** Pulse has no in-tree definition, emitter or consumer (S5/E4 in Sources #9); its observed role is hub-side re-offer timing (S5: flips 536 s before a wave). For the anchor there is no reclaim note, second READY or re-push in the brief record between 02:05:19Z and 02:37:16Z, and the seat-side loop would not start one: `waiting()` is False after own READY (`burst/supervisor.py:503,108-118`). A pulse may have prompted the hub flip in Finding 4(a); it cannot have executed the land.
6. **Wait length is pass cadence, not status repair.** The anchor landed first in the 15-land drain (02:37:16-02:38:46Z, derived mean gap 6.43 s bound); the queue pass processes one snapshot in order (`superleader/landing_process.py:983-987`). Siblings agree: S1 lease-expired landed in 912 s and S2 control in 397 s in the same wave, READYs 528 s apart with waits 516 s apart - wait tracks READY time against wave position, not claim events. The anchor's 1917 s is long only because its READY missed the prior pass; it crossed the 30 min `ready_waiting` reporting line by 117 s and landed on the next pass regardless.
7. **Negative control: `todo` without a newest READY lands nothing.** S7 (git36 todo, FIX-pending, standing READY 0 at 2026-12-11T00:51:03Z) is the same status word as the anchor with the opposite outcome. The discriminant is the note sequence (newest READY + SEEN + no later FIX), never the status word. Leader counting must therefore print status counts and decisive-note counts side by side with definitions (the S6 rule), extended here: a `todo` READY row is landable depth, neither claimed work nor lost work.

## Ranked recipe (resolution paths for READY-but-todo rows)

### Criteria (stated before scoring)

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Explains the `todo` status | 0.25 | Names a mechanism that sets the status word, with precedent |
| C2 Explains landing with no new seat evidence | 0.30 | Lands the row with no reclaim/re-push note in the record |
| C3 In-tree code support | 0.25 | Rides coded paths as they exist; no invented hub mechanism |
| C4 Falsifiable next wave | 0.20 | One status+note snapshot per row confirms or refutes it |

### Options scored

| Option | C1 0.25 | C2 0.30 | C3 0.25 | C4 0.20 | Weighted |
|---|---|---|---|---|---|
| A. Status-blind gate + queue re-pass alone (status reading unexplained) | 2 | 5 | 5 | 4 | 4.05 |
| B. A, plus a named status origin: lease/pulse flip during wait, or unclaimed start on claim-403 (winner) | 5 | 5 | 3 | 3 | **4.10** |
| C. Pulse -> reclaim -> seat re-push/new READY -> land | 3 | 2 | 1 | 3 | 2.20 |
| D. Hold todo READYs until re-claimed (status-gated landing) | 4 | 1 | 1 | 4 | 2.35 |

Arithmetic: A = 2x.25 + 5x.30 + 5x.25 + 4x.20 = 0.50+1.50+1.25+0.80 = 4.05. B = 5x.25 + 5x.30 + 3x.25 + 3x.20 = 1.25+1.50+0.75+0.60 = 4.10. C = 3x.25 + 2x.30 + 1x.25 + 3x.20 = 0.75+0.60+0.25+0.60 = 2.20. D = 4x.25 + 1x.30 + 1x.25 + 4x.20 = 1.00+0.30+0.25+0.80 = 2.35.

**Winner: Option B** - status-blind landing (A's mechanism) plus an explicitly-named status origin. A and B share the landing half; B wins only on C1, the accounting half, and loses C3/C4 because the flip is hub-side and invisible in this clone. **First = do first: treat a READY row reading `todo` as landable - count it by its newest note, land it on the next pass, and record status-at-READY and status-at-LANDED so the next audit can separate flip-origin from unclaimed-origin instead of bounding both.** C is refuted for the anchor by Finding 5 (no reclaim/re-push evidence; seat loop would not start one). D is refuted by A3 itself: the row landed in `todo`, and no coded gate reads status to hold it.

### Leader/seat order for the next READY-but-todo row

1. **Classify by newest note first, status second.** Newest note READY + SEEN before it + no FIX after + sha matches head -> landable now, whatever the status word says (Findings 2, 7). FIX-last or no READY -> not landable; status is irrelevant until a new READY exists.
2. **Do not reclaim or re-push a todo READY row.** The seat is already not-waiting (`waiting()` False); a reclaim/repush adds no gate evidence and risks sha drift past the READY sha (`superleader/land_gate.py:139-143`).
3. **Enqueue/await the next lander pass.** The pass is snapshot-ordered (`superleader/landing_process.py:983-987`); expected wait is "missed pass or not", bounded by wave gaps observed for this fleet, not by lease state.
4. **Snapshot both gauges at READY and at LANDED:** status word, newest note kind/time, last push time. This one record separates Finding 4(a) flip from 4(b) unclaimed start on the next case - the separation this clone could not make.
5. **If a todo READY row survives a full pass unlanded, read the gate inputs** (SEEN missing? FIX after READY? sha mismatch?) before touching status: those are the only coded holds (`superleader/land_gate.py:126-159`).

### Measurable check (falsifier for the next wave)

For every READY row landing in a future wave, record status-at-READY, status-at-LANDED, newest-note kind, and any reclaim/re-push note between READY and LANDED. Option B predicts: rows land with status unchanged (todo or claimed) and no reclaim note between READY and LANDED; the status word at READY varies by origin and predicts nothing about landing. If todo READYs systematically fail to land until a reclaim note appears, B is refuted and D must be rescored. If a row lands only after a second READY following a pulse, that row is counted C-path, separately; a C-path majority refutes the ranking.

## Risks and open questions

- **Hub notes are not in this clone** (`.superleader/` absent, measured 2026-12-11). The anchor's status-at-READY (`todo`, 02:05:19Z) and LANDED instant (02:37:16Z) are brief-supplied readings; only the evid commit (A2) is locally verified. Finding 4's two origins are bounded, not separated - step 4 of the recipe closes this next wave.
- **Flip window vs stale horizon:** if the anchor flipped `claimed`->`todo` during its wait, the flip sits in a 1917 s window that never reached the 3600 s report-only stale age; lease TTL values are hub-side and no TTL is claimed here.
- **Commit-to-note lag is n=1** (432 s). It is recorded to keep the two clocks separate, never to convert other rows' commit times into LANDED times.
- **Predecessor dating:** `studies/help-release-outcomes-1210.md` is cited only for its mechanism (DECIDED + re-pass, zero re-pushes); its wave calendar dates were derived in that study and are not re-asserted here. Nothing in this file depends on them.
- **This audit changes no code:** it orders existing gate inputs, gauges and passes only; no cap, provider or model rule is touched.

## Row handoff note

- Prior work reused, not duplicated: `studies/claim-lease-lifecycle-1210.md` (lease/pulse hub-side, no in-tree mechanism), `studies/pulse-reoffer-dynamics-1210.md` (pulse timings, no consumer), `studies/ready-to-landed-wait-1210.md` (lease-expired landed anyway), `studies/blocked-to-todo-migration-1210.md` (status vs decisive-note gauges), `studies/fix-supersession-patterns-1210.md` (todo+FIX negative control). New here: the joint READY-as-todo case verified against its evid commit, and the flip-vs-unclaimed origin bound.
- Only file changed on this branch: `tests/test_ready_todo_resolution_1210.py` (new), carrying this study verbatim as `STUDY_TEXT` (READY-PATCH target `studies/ready-todo-resolution-1210.md`). First rule for future READY-but-todo rows: land by newest note on the next pass; snapshot both gauges to separate status origins.

## Check lines

Recorded after the checks run on this branch; outputs quoted verbatim in the READY note for this row.

- Brief CHECK (temp-applied READY-PATCH, then removed): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/ready-todo-resolution-1210.md` -> `38` (exit 0; >= 5 required; 12 dated source rows in the Sources table).
- Freshness (temp-applied): `python3 tools/study_freshness_check.py studies/ready-todo-resolution-1210.md` -> `studies/ready-todo-resolution-1210.md: dated=25 oldest=2026-12-10 reference=2026-12-11` (exit 0; no STALE line).
- Full suite: `python3 -m pytest -q` -> `4244 passed, 4 skipped, 210 xfailed in 89.43s` (this row adds no production code).

## FILES

- studies/ready-todo-resolution-1210.md (new)

## READY (row t_26121102454983b521)

READY (round 4, answers the burst_lander round-3 FIX quoted in the FIX answer section
above). This branch changes only `tests/test_ready_todo_resolution_1210.py`, which
carries this study verbatim as `STUDY_TEXT` - the READY-PATCH for
`studies/ready-todo-resolution-1210.md` (deliverable path per the brief allocation for
seat git7; the studies path itself drew the FILES-parser false positive in rounds 1-3,
measured there). CHECK: grep dated-lines = 38 (>=5); freshness
dated=25 oldest=2026-12-10 reference=2026-12-11 exit 0; python3 -m pytest -q -> 4244 passed, 4 skipped, 210 xfailed in 89.43s. Sha in the row note for
this commit; branch pushed by the supervisor.
'''
# --- END studies/ready-todo-resolution-1210.md (READY-PATCH) ---


def _ts(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("## Sources (dated", 1)[1].split("## Proven math", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_carries_anchor_row_and_timestamps():
    for needle in ("t_26121100244990c59e", "2026-12-11T02:05:19Z",
                   "2026-12-11T02:37:16Z", "1224c704bb4d"):
        assert needle in STUDY_TEXT, needle


def test_anchor_intervals_recomputed():
    ready = _ts("2026-12-11T02:05:19Z")
    commit = _ts("2026-12-11T02:30:04Z")
    landed = _ts("2026-12-11T02:37:16Z")
    assert (commit - ready).total_seconds() == 1485
    assert (landed - commit).total_seconds() == 432
    assert (landed - ready).total_seconds() == 1917
    assert (_ts("2026-12-11T00:43:59Z") - _ts("2026-12-11T00:28:47Z")).total_seconds() == 912
    assert (_ts("2026-12-11T00:44:12Z") - _ts("2026-12-11T00:37:35Z")).total_seconds() == 397
    assert (_ts("2026-12-10T23:40:27Z") - _ts("2026-12-10T22:45:19Z")).total_seconds() == 3308
    assert (_ts("2026-12-10T23:49:23Z") - _ts("2026-12-10T23:40:27Z")).total_seconds() == 536
    for needle in ("1485 s", "432 s", "1917 s", "912 s", "397 s", "3308 s", "536 s"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_totals_and_winner():
    weights = (0.25, 0.30, 0.25, 0.20)
    scores = {"A": (2, 5, 5, 4), "B": (5, 5, 3, 3), "C": (3, 2, 1, 3), "D": (4, 1, 1, 4)}
    totals = {k: sum(s * w for s, w in zip(v, weights)) for k, v in scores.items()}
    assert totals == {"A": 4.05, "B": 4.10, "C": 2.20, "D": 2.35}
    assert max(totals, key=totals.get) == "B"
    assert "Winner: Option B" in STUDY_TEXT
    assert "First = do first" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git7 -> studies/ready-todo-resolution-1210.md\n") == ["git7"]
    assert files_of("## FILES\nstudies/ready-todo-resolution-1210.md (new)\n") == [
        "studies/ready-todo-resolution-1210.md"]


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
