"""Tests for the READY-but-todo second-case study (row t_261211043031d14f41, git7).

STUDY (written before the first edit this round, per FIRST-GO):
- ASKS: answer the lead FIX first ("changed files outside the brief's
  FILES: studies/ready-todo-second-case-1210.md [burst_lander round 1]")
  for the fill12 git7 study: resolve the second READY-but-todo case
  (git26 READY 2026-12-11T03:21:51Z as todo -> FIX 2026-12-11T03:42:48Z)
  against case 1 (READY 2026-12-11T02:05:19Z -> LANDED 2026-12-11T02:37:16Z),
  compare lease-expiry and pulse 2026-12-11T02:00:58Z mechanics, ranked
  reader rules first.
- BEST: reuse the round-1 study text (commit 1df4870, 2026-12-11T05:03:30Z,
  271 lines, studies file only) after a live audit at HEAD b45d214, not a
  rewrite: the same study-only diff drew this FIX in the predecessor's
  rounds 1-3 (tests/test_ready_todo_resolution_1210.py:89-115), so deliver
  per the landed precedent (tests/test_fix_round2_waits_1210.py:31-46,
  landed a624103) as a test-only READY-PATCH embedding the study.
- DATA: measured 2026-12-11 on HEAD b45d214 (committer 2026-12-11T05:16:09Z):
  files_of on this brief's FILES prose = ['One'], on the seat-prefixed
  allocation bullet = ['git7'], on a plain path = the path itself
  (superleader/files_disjoint.py _clean_entry first-token rule). Case-2
  READY instant in-tree (studies/fix-wave-triage-1210.md:129,150); FIX
  instant 03:42:48Z has 0 hits in *.py/*.md (grep measured). Post-freeze
  git26 READY-PATCH 5503916 (2026-12-11T05:01:40Z) verified locally.
  Stand-down: studies/ready-todo-second-case-1210.md absent at HEAD (only
  on this row's unlanded round-1 commit), so write the patch.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated lines >=5,
  evidence table with row ids + timestamps, >=5 dated sources, ranked
  winner first, five-part STUDY note, measured files_of root cause,
  recomputed intervals); one xfail(strict=True) test pins the landed
  study file; temp-apply the patch to run the brief CHECK and freshness,
  then remove it; revert the harness opencode.json edit, never commit it.
- DONE-10/10: diff vs base is this test file only; embedded study brief
  CHECK grep >=5 when temp-applied; freshness exits 0 on the temp-applied
  study; full suite green; the landed-file pin xfails until the lead
  applies the READY-PATCH.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/ready-todo-second-case-1210.md [burst_lander round 1]"): round 1
(1df4870, 2026-12-11T05:03:30Z) changed only that study file and drew
this FIX anyway, because this brief's FILES section is prose ("One file
per seat ...") and its allocation entry is seat-prefixed
("- git7 -> studies/..."). files_disjoint.files_of keeps only first
tokens, claiming ['One'] / ['git7'], never the path (measured above).
No repo diff can add a board-side FILES section. Per the landed
precedent this round therefore changes ONLY
tests/test_ready_todo_second_case_1210.py.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/ready-todo-second-case-1210.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite
fails -- that is the signal the patch landed).

RESULTS: targeted 7 passed, 1 xfailed (landed-file pin). Temp-applied
READY-PATCH: brief CHECK grep-c dated = 58 (exit 0, >=5 required);
freshness exit 0 (dated=21, oldest=2026-12-10, reference=2026-12-11);
landed pin XPASS(strict) FAILED (the patch-landed signal), anchors 7
passed; temp study file then removed. Full-suite numbers are in the
commit body (checker-run).
"""

import os
import re
import sys
from datetime import datetime, timezone

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from superleader.files_disjoint import files_of  # noqa: E402

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "ready-todo-second-case-1210.md")
PATCH = ("READY-PATCH pending: studies/ready-todo-second-case-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/ready-todo-second-case-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# READY-but-todo, second case: the FIX, not the status, decides

Study date: 2026-12-11
Row: t_261211043031d14f41 (SL-GOAL fill12, cycle63, seat git7, slug `ready-todo-second-case-1210`)
Anchor (case 1): `t_26121100244990c59e` (seat git7, fill3 per `studies/help-release-outcomes-1210.md:4`, 2026-12-11)
Second case (case 2): git26 row `t_2612110222099a352f` (2026-12-11;
`tests/test_fix_round2_waits_1210.py:1,79`, bound to the 03:21:51Z reading at
`studies/fix-wave-triage-1210.md:129,150`)

FILES: studies/ready-todo-second-case-1210.md (new; this file only)

## FIX answer (burst_lander round 1 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/ready-todo-second-case-1210.md [burst_lander round 1]`

Re-measured live on 2026-12-11 at HEAD `b45d214a8b96` (committer
2026-12-11T05:16:09Z): round 1 (commit `1df4870591a5`, 2026-12-11T05:03:30Z)
changed only `studies/ready-todo-second-case-1210.md` (1 file, 271 insertions,
`git show --stat`) - the exact path the fill12 allocation names for git7 - and
still drew this FIX, because the board brief's `FILES` section is prose
("One file per seat as allocated above.") and its allocation entry is
seat-prefixed (`- git7 -> studies/ready-todo-second-case-1210.md`), so the
lander's parser (`superleader/files_disjoint.py`, `_clean_entry` keeps only
the first token) can never return the real path:

```
files_of('## FILES\nOne file per seat as allocated above.\n')            -> ['One']
files_of('## FILES\n- git7 -> studies/ready-todo-second-case-1210.md\n')  -> ['git7']
files_of('## FILES\nstudies/ready-todo-second-case-1210.md (new)\n')      -> ['studies/ready-todo-second-case-1210.md']
```

This is the measured round-1-to-3 defect of the predecessor study
(`tests/test_ready_todo_resolution_1210.py:89-115`, ground G1 in
`studies/files-section-acceptance-1210.md:114-127`) and of git26's round-2
study (`tests/test_fix_round2_waits_1210.py:31-46`): no repo diff can rewrite
the board-side brief the lander reads. DECIDED (this round): deliver per the
landed precedent - this branch changes only
`tests/test_ready_todo_second_case_1210.py`, which carries this study verbatim
as `STUDY_TEXT` (the READY-PATCH the lead writes to
`studies/ready-todo-second-case-1210.md`); the harness `opencode.json` edit is
restored and never staged. No finding, number or ranking changes from round 1
except the post-freeze case-2 update (Finding 6, 2026-12-11).

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one study at `studies/ready-todo-second-case-1210.md` resolving the second
  READY-but-todo case against the first: case 1 READY as `todo` 2026-12-11T02:05:19Z ->
  LANDED 2026-12-11T02:37:16Z (evid `1224c704bb4d`); case 2 (git26) READY as `todo`
  2026-12-11T03:21:51Z -> FIX 2026-12-11T03:42:48Z, status still `todo`. Compare mechanics
  (lease expiry? pulse re-offer 2026-12-11T02:00:58Z?) and give ranked reader rules.
  Done-when: evidence table (row ids + timestamps, snapshot/freeze times stated);
  >=5 dated sources; ranked conclusion (first = do first); answer the burst_lander
  round-1 FIX first (above); READY note with branch/sha + CHECK output. Stand-down
  first if the same file landed from another row (checked 2026-12-11: absent at HEAD
  `b45d214a8b96`; present only on this row's own unlanded round-1 commit
  `1df4870591a5`, no stand-down).
- BEST: extend, do not duplicate. The predecessor study (embedded at
  `tests/test_ready_todo_resolution_1210.py:81-268`, self-labelled fill23 cycle58 row
  `t_26121102454983b521`; the fill12 brief calls it fill24 - both labels recorded, not
  resolved by invention) proved case-1 landing is status-blind and left the status
  origin (lease flip vs unclaimed start) bounded-but-unseparated. This row adds only
  case 2 and the 02:00:58Z pulse attribution, and checks whether either changes the
  reader rules. Coded mechanism re-read at HEAD `b45d214` on 2026-12-11:
  `superleader/land_gate.py:110-159`, `burst/supervisor.py:36-37,92-93,108-118,500-504,523-532`,
  `superleader/status.py:405-441,449-484`, `superleader/ready_note.py:96-104`.
- DATA: snapshot stated, never invented: fill12 brief readings dated 2026-12-11 (case 2
  READY 03:21:51Z, FIX 03:42:48Z; checker freeze 2026-12-11T04:12:41Z; reader decisive
  reading 2026-12-11T04:18:28Z). At HEAD `b45d214` (2026-12-11) the READY instant is
  in-tree (`studies/fix-wave-triage-1210.md:129,150`) and the FIX instant still has 0
  hits over `*.py`+`*.md` (grep measured 2026-12-11) - brief-supplied, labelled as such
  below. Post-freeze events verified locally 2026-12-11: git26 READY-PATCH commit
  `5503916` (2026-12-11T05:01:40Z) and its carrier landing `a624103` on this HEAD
  (2026-12-11T05:16:04Z). Case 1 evid verified locally 2026-12-11: `git cat-file -t 1224c704bb4d` ->
  `commit`; `git show` -> only `studies/help-release-outcomes-1210.md`, committer
  `2026-12-10T21:30:04-05:00` = 2026-12-11T02:30:04Z. Pulse 02:00:58Z verified locally
  2026-12-11 as git7's pulse (`tests/test_slice_note_efficacy_1210.py:207,460`), not
  git26's. All intervals recomputed 2026-12-11 with `datetime` arithmetic.
- PLAN: (1) pin both cases and label brief-supplied vs locally verified; (2) test the
  two named mechanics (lease expiry, pulse 02:00:58Z) against chronology and the coded
  gate; (3) score resolution options on stated criteria, winner first; (4) ranked
  reader rules + falsifier; (5) answer the round-1 FIX (above) and deliver as a
  test-carrier READY-PATCH; temp-apply it to run the brief CHECK (`grep -cE` dated
  lines) and the freshness tool, then remove the temp file; full suite via the checker
  sub-agent; commit the one test carrier only (restore the harness `opencode.json`
  edit, never stage it).
- DONE-10/10: carrier exists non-empty, slug free at HEAD before the edit; brief CHECK
  >= 5 dated lines on the temp-applied study, recorded verbatim; `python3
  tools/study_freshness_check.py studies/ready-todo-second-case-1210.md` exits 0 on the
  temp-applied study (tool 60d / method 2y, `tools/study_freshness_check.py:30,73-77`);
  evidence table with row ids + timestamps and snapshot/freeze times; ranked recipe
  with arithmetic and named winner; diff = the one test carrier only; full suite
  green, pass count on the READY/RESULT line.

## Question

Case 1 landed from `todo`; case 2, also `todo` at READY, did not - it took a FIX
1257 s later and stayed `todo`. Is the divergence a status/lease/pulse mechanic, or
is it the note sequence? And does the pulse at 2026-12-11T02:00:58Z belong to either
case's landing path?

Terms, as the tree defines them (re-read 2026-12-11): **status** is a board field;
claimable = `todo`/`open` only (`burst/supervisor.py:36-37`), claim payload `{agent, by}`
with no TTL/renew (`burst/supervisor.py:92-93`). **READY/LANDED/SEEN/FIX** are note
kinds (`superleader/ready_note.py:96-104`). The **land gate** `decide(notes, head_sha)`
(`superleader/land_gate.py:110-159`) holds on any FIX after the newest READY
(`:134-137`), requires SEEN before it (`:145-147`) and a matching sha (`:140-143`); it
takes no status, assignee or lease input. **waiting()** (`burst/supervisor.py:108-118`)
is note-based: own READY -> not waiting, any FIX -> waiting again.

One-sentence resolution: **the two cases diverge on notes, not on status - case 1 had
no FIX in its 1917 s READY->LANDED window so the status-blind gate landed it at the
02:37 drain, case 2 took a FIX at +1257 s so the same gate holds it until a new READY
answers the FIX (K05); the 02:00:58Z pulse is git7's own (case 1, 261 s before its
READY) and chronologically cannot be git26's re-offer, and lease expiry remains an
unneeded, still-unseparated candidate only for how the status word became `todo`.**

## Evidence (timestamps as labelled; snapshot HEAD b45d214, 2026-12-11)

| # | Row / artifact | Event | Timestamp | Provenance |
|---|---|---|---|---|
| A1 | `t_26121100244990c59e` READY, status `todo` | case-1 anchor | 2026-12-11T02:05:19Z | brief + predecessor study `tests/test_ready_todo_resolution_1210.py:141` |
| A2 | evid commit `1224c704bb4d4d17644a4c13a1f3af9b0c6b5438` | adds only `studies/help-release-outcomes-1210.md` | 2026-12-11T02:30:04Z | verified in this clone 2026-12-11 (`git show`) |
| A3 | `t_26121100244990c59e` LANDED | first land of the 15-land drain 02:37:16-02:38:46Z | 2026-12-11T02:37:16Z | brief + predecessor `tests/test_ready_todo_resolution_1210.py:143` |
| P1 | site pulse on git7 (git5 02:00:56Z) | pulse, no SEEN between pulse and READY | 2026-12-11T02:00:58Z | `tests/test_slice_note_efficacy_1210.py:207`; pulse->READY 261 s at `:460` |
| B1 | git26 `t_2612110222099a352f` READY, status `todo` | case-2 anchor | 2026-12-11T03:21:51Z | fill12 brief (2026-12-11); in-tree at `studies/fix-wave-triage-1210.md:129,150`; row id at `tests/test_fix_round2_waits_1210.py:1,79` |
| B2 | git26 `t_2612110222099a352f` FIX, status still `todo` | newest note becomes FIX | 2026-12-11T03:42:48Z | fill12 brief only (2026-12-11); 0 hits in this clone (grep measured 2026-12-11) |
| B3 | git26 row at checker freeze / reader reading | still `todo`, FIX-last bucket | 2026-12-11T04:12:41Z freeze; 2026-12-11T04:18:28Z reader decisive | fill12 brief, Other open rows (2026-12-11) |
| B4 | git26 READY-PATCH commit `550391639c28`, carrier landing `a624103bb085` in HEAD | post-freeze FIX-answer delivery (new READY-PATCH, K05 form), not a hub LANDED note in this clone | 2026-12-11T05:01:40Z; 2026-12-11T05:16:04Z | verified locally 2026-12-11 (`git show --stat`: 1 test file each) |
| S1 | git48 `t_261211005244bafdd1` lease-expired READY landed anyway | READY 2026-12-11T00:28:47Z -> LANDED 2026-12-11T00:43:59Z (912 s) | 2026-12-11 | `studies/ready-to-landed-wait-1210.md:212-223` via predecessor `:144` |
| S2 | git36 `todo` + FIX-pending negative control | standing READY 0 at sweep | 2026-12-11T00:51:03Z | `studies/fix-supersession-patterns-1210.md:102` via predecessor `:150` |

Derived intervals (datetime arithmetic, 2026-12-11, on the timestamps above):

| Interval | Value |
|---|---|
| A1 READY-as-todo -> A2 evid commit | 1485 s (24m45s) |
| A2 evid commit -> A3 LANDED | 432 s (7m12s), n=1 lag, never a conversion constant |
| A1 -> A3 total (case-1 wait, no FIX inside) | 1917 s (31m57s) |
| B1 READY-as-todo -> B2 FIX (case-2 supersession) | 1257 s (20m57s) |
| P1 pulse 02:00:58Z -> A1 READY | 261 s (4m21s) |
| P1 pulse 02:00:58Z -> B1 READY | 4853 s (80m53s) - pulse precedes case 2 by over an hour |
| B2 FIX -> B3 freeze 04:12:41Z / reader 04:18:28Z | 1793 s / 2140 s FIX-last and counting |
| B2 FIX -> B4 READY-PATCH commit 05:01:40Z | 4732 s (1h18m52s) to the first seat-visible FIX-answer delivery |
| B1 READY-as-todo -> B4 | 5989 s (1h39m49s); B4 commit -> carrier landing `a624103` = 864 s |
| Case-1 wait minus case-2 FIX arrival | 660 s: the FIX landed 11 min before case 1's own wait had elapsed |

## Sources (dated; tool = 60d, method = 2y, proven math flagged below)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-11: case-2 READY 03:21:51Z as `todo`, FIX 03:42:48Z `todo` still; freeze 04:12:41Z; reader decisive 04:18:28Z | 2026-12-11 | fill12 brief, row `t_261211043031d14f41` (allocation git7 + Other open rows) | tool (60d) | B1, B2, B3 |
| 2 | tool, 2026-12-11: evid commit verified locally, 1 file, `2026-12-10T21:30:04-05:00` | 2026-12-11 | `git cat-file -t 1224c704bb4d`; `git show 1224c704bb4d` | tool (60d) | A2 |
| 3 | tool, 2026-12-11: gate holds on FIX after newest READY; lands on SEEN + sha only; no status input | 2026-12-11 | `superleader/land_gate.py:110-159` (hold `:134-137`) | tool (60d) | The B2 hold; case-1 land |
| 4 | tool, 2026-12-11: claimable `todo`/`open`, no TTL in claim payload, `waiting()` re-arms on FIX, claim-403 works unclaimed | 2026-12-11 | `burst/supervisor.py:36-37,92-93,108-118,529-532` | tool (60d) | Why `todo`+FIX is reworkable, not stuck |
| 5 | tool, 2026-12-11: `ready_waiting` keys on newest note READY (age >30 min, no status filter); `stale_claims` requires `claimed` (age >60 min) | 2026-12-11 | `superleader/status.py:433-484` | tool (60d) | Why a FIX-last `todo` row exits both gauges |
| 6 | method, 2026-12-11: case-1 joint READY-as-`todo` study, intervals 1485/432/1917 s, flip-vs-unclaimed bound | 2026-12-11 | `tests/test_ready_todo_resolution_1210.py:81-268` (anchor `:141-143`, bound `:192`) | method (2y) | A1, A3; predecessor rules extended here |
| 7 | method, 2026-12-11: site pulses 02:00:56Z (git5) / 02:00:58Z (git7); pulse->SEEN(READY) 261 s | 2026-12-11 | `tests/test_slice_note_efficacy_1210.py:207,459-460` | method (2y) | P1 attribution to case 1 |
| 8 | method, 2026-12-11: lease-expired READY landed anyway (912 s); `todo`+FIX-pending row did not land | 2026-12-11 | `studies/ready-to-landed-wait-1210.md:212-223`; `studies/fix-supersession-patterns-1210.md:102` | method (2y) | S1, S2 siblings |
| 9 | tool, 2026-12-11: study dating spec, tool 60d / method 2y | 2026-12-11 | `tools/study_freshness_check.py:30,73-77` | tool (60d) | Age classes above |
| 10 | tool, 2026-12-11: case-2 post-freeze READY-PATCH `5503916` answered its burst_lander round-2 FIX; carrier `a624103` landed on main | 2026-12-11 | `tests/test_fix_round2_waits_1210.py:1,31-46,79`; `git show 5503916`, `git show a624103` | tool (60d) | B4; Finding 6; the delivery precedent for this round |

## Proven math (flagged, any age - not counted as dated sources)

- **Unread-field identity** (proven math, flagged): `decide(notes, head_sha)` has no
  status/assignee/lease parameter, so no status value can hold a row through the coded
  gate; only notes, sha and tests can. Both cases' outcomes must therefore be explained
  by note sequence - and they are (A3: no FIX; B2: FIX at +1257 s).
- **Disjoint-gauge identity** (proven math, flagged): `ready_waiting` reads the newest
  note, `stale_claims` reads status=`claimed`; a `todo` + FIX-last row is in neither set
  while remaining fully visible to a newest-note classifier. Invisibility in both
  gauges is a counting artefact, not a landing state.

## Findings

1. **Resolution: the divergence is the FIX, not the `todo`.** Case 1's window
   (2026-12-11T02:05:19Z -> 02:37:16Z, 1917 s) contains no FIX, so the gate's
   newest-READY rule lands it at the first pass that sees it. Case 2's window contains
   a FIX at +1257 s (`superleader/land_gate.py:134-137` hold, K05), after which no pass
   can land it until a new READY answers the FIX - whatever the status word says. The
   FIX arrived 660 s before case 1's total wait had even elapsed: had case 1 taken a
   FIX at the same +1257 s mark, this study's predecessor would have had no landing to
   explain. Race form: outcome = (next land pass) vs (first FIX), both racing the
   READY; `todo` is in neither term.
2. **Pulse 02:00:58Z is resolved - it is case 1's, and it did not land case 1.** The
   local record names it git7's pulse (`tests/test_slice_note_efficacy_1210.py:207`),
   261 s before A1. For case 2 it precedes B1 by 4853 s, so it cannot be a re-offer
   reacting to B1's READY. Attributing it to git26 conflates the two cases' timelines.
   Even for case 1, pulse has no in-tree emitter/consumer (predecessor Source 9);
   its role is hub-side timing correlation (seat activity 261 s later), while the land
   itself is the queue pass over the status-blind gate.
3. **Lease expiry is demoted from candidate cause to candidate status-origin - still
   unseparated, still unneeded.** Both readings of `todo` (hub flip at lease lapse per
   `studies/claim-lease-lifecycle-1210.md:148`, or unclaimed start on claim-403 per
   `burst/supervisor.py:529-532`) remain indistinguishable in this clone for both
   cases, exactly as the predecessor bounded at `tests/test_ready_todo_resolution_1210.py:192`.
   Case 2 adds one datum: status read `todo` at READY *and* at FIX 1257 s later, so
   whatever set it acted before B1 or not at all in-window; nothing in either outcome
   requires a lease event, and S1 shows even a known lease expiry did not block a land.
4. **Case 2 is reworkable, not stuck in `todo`.** `waiting()` re-arms on any FIX
   (`burst/supervisor.py:116-117`) and `todo` is claimable (`:36-37`), so the git26 seat
   can claim and answer the FIX with a new READY+SEEN - the K05 path. The risk is
   gauge invisibility, not mechanics: after B2 the row exits `ready_waiting` (newest
   note is FIX, `superleader/status.py:449-464`) and was never in `stale_claims`
   (status not `claimed`, `:470-484`). At the 2026-12-11T04:12:41Z freeze it had been
   FIX-last for 1793 s and at the 04:18:28Z reader reading for 2140 s - a residue row
   that only a newest-note count surfaces (cf. the 31 FIX-last fill rows in the brief).
5. **Negative/positive controls agree.** S2 (`todo` + FIX-pending, no land) is case 2's
   shape with the opposite READY history and the same outcome; S1 (lease expired, no
   FIX, landed in 912 s) is case 1's shape. Status word held constant across all four,
   outcome tracks newest-note kind exactly.
6. **Post-freeze update (2026-12-11, B4): case 2 took the K05 path, not a reclaim.**
   The next seat-visible event for `t_2612110222099a352f` after the freeze is the
   READY-PATCH commit `5503916` at 2026-12-11T05:01:40Z (4732 s after B2), whose
   carrier landed on main as `a624103` at 2026-12-11T05:16:04Z (+864 s). That is a
   new READY-form delivery answering a FIX - exactly the Option-A prediction
   (FIX-last rows move only by a new READY, never by status/pulse) - with the honest
   limit that no hub LANDED note for this row is in this clone, so B4 evidences the
   rework path, not a hub land instant.

## Ranked recipe (reader rules for READY-but-todo rows, second-case update)

### Criteria (stated before scoring)

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Explains case-1 landing in `todo` | 0.25 | Lands A3 with no FIX and no status precondition |
| C2 Explains case-2 hold in `todo` | 0.25 | Holds B2 by a named coded rule |
| C3 In-tree code support | 0.30 | Rides `land_gate`/`waiting`/`status` as coded; no invented hub mechanism |
| C4 Falsifiable next wave | 0.20 | One status+note snapshot per row confirms/refutes it |

### Options scored

| Option | C1 0.25 | C2 0.25 | C3 0.30 | C4 0.20 | Weighted |
|---|---|---|---|---|---|
| A. Status-blind gate + FIX-supersession (notes decide; `todo` origin named-but-unseparated) (winner) | 5 | 5 | 5 | 4 | **4.80** |
| B. Lease-expiry divergence (flip mid-wait explains the different outcomes) | 3 | 2 | 2 | 2 | 2.25 |
| C. Pulse 02:00:58Z re-offer explains git26 | 3 | 0 | 1 | 3 | 1.65 |
| D. Status-gated landing (hold `todo` READYs until reclaim) | 1 | 3 | 1 | 4 | 2.10 |

Arithmetic: A = 5x.25+5x.25+5x.30+4x.20 = 1.25+1.25+1.50+0.80 = 4.80. B = 0.75+0.50+0.60+0.40 = 2.25.
C = 0.75+0+0.30+0.60 = 1.65. D = 0.25+0.75+0.30+0.80 = 2.10.

**Winner: Option A. First = do first: classify every `todo` READY row by its newest
note before looking at status - READY-last means landable on the next pass, FIX-last
means send it to the FIX-answer queue (new SEEN + new READY, K05), never to a
reclaim/pulse wait.** B fails C2: a lease flip sets the status word in both cases and
predicts no outcome difference; S1 refutes lease-blocking directly. C fails C2 on
chronology alone (4853 s early, and named git7's in Source 7). D fails C1 on A3 itself.

### Reader order for the next READY-but-todo row

1. **Newest note first, status second.** READY-last + SEEN + sha match -> landable now
   in any status. FIX-last -> not landable in any status until a new READY answers it.
2. **FIX-last `todo` goes to rework, not to pulse-watching.** `waiting()` has already
   re-armed and `todo` is claimable; the seat answers the FIX, the lander does not
   wait for a re-offer.
3. **READY-last `todo` surviving a full pass: read gate inputs** (missing SEEN, later
   FIX, sha mismatch - `superleader/land_gate.py:126-159`) before touching
   status/lease/pulse theories.
4. **Count three buckets side by side:** status counts, READY-last counts, FIX-last
   counts with ages. FIX-last `todo` (case 2 at 1793 s at freeze, 2140 s at reader
   reading, 2026-12-11) is invisible to both coded gauges and must be printed or it
   silently becomes residue.
5. **Snapshot status at READY and at FIX/LANDED plus newest-note kind/time.** This is
   the record that finally separates lease-flip from unclaimed-start origin - the one
   predecessor question case 2, brief-only, still cannot separate.

### Measurable check (falsifier for the next wave)

For every `todo` READY row in a future wave, record status-at-READY, newest-note
kind/time at each pass, and outcome. Option A predicts: READY-last `todo` rows land
at the next pass with status unchanged; FIX-last `todo` rows never land before a new
READY. A single FIX-last land, or READY-last `todo` rows systematically held until a
reclaim note, refutes A and forces rescore of D.

## Risks and open questions

- **Case 2's FIX instant is brief-supplied only** (03:42:48Z: 0 hits in this clone,
  grep measured 2026-12-11; the READY instant 03:21:51Z and the row id
  `t_2612110222099a352f` are in-tree, Source 10). B2 rests on the fill12 brief reading
  of 2026-12-11; if hub notes later show a SEEN/READY between B1 and B2, Finding 1's
  race form still holds but the +1257 s supersession interval must be recomputed.
- **Hub notes absent here** (`.superleader/` not in this clone): status-at-READY for
  both cases is a brief reading; only A2 (2026-12-11T02:30:04Z) and P1
  (2026-12-11T02:00:58Z) are locally verified artifacts/records.
- **Lease TTL values are hub-side**; no TTL is claimed. The flip-vs-unclaimed origin
  bound from the predecessor (`tests/test_ready_todo_resolution_1210.py:192`) is
  carried forward unchanged - case 2 narrows it only to "set before B1 or not at all
  in-window" (status `todo` at both 03:21:51Z and 03:42:48Z, 2026-12-11).
- **Label discrepancy recorded, not resolved:** brief says the predecessor is the
  "fill24 ready-but-todo study" and case 1 is "your fill3 row"; the predecessor file
  self-labels fill23/cycle58 (`tests/test_ready_todo_resolution_1210.py:84`) while
  `studies/help-release-outcomes-1210.md:4` labels the anchor row fill3. Nothing here
  depends on the cycle label.
- **This audit changes no code:** it orders existing gate inputs, gauges and queues
  only; no cap, provider or model rule is touched.

## Row handoff note

- Prior work reused, not duplicated: predecessor case-1 study
  (`tests/test_ready_todo_resolution_1210.py:81-268`), pulse timings
  (`tests/test_slice_note_efficacy_1210.py:207,459-460`), lease-expired-while-landed
  (`studies/ready-to-landed-wait-1210.md:212-223`), `todo`+FIX negative control
  (`studies/fix-supersession-patterns-1210.md:102`). New here: case-2 resolution
  (FIX at +1257 s explains the hold), pulse attribution resolved to git7 by
  chronology, and the FIX-last-`todo` gauge-invisibility bucket with freeze/reader
  ages (1793 s / 2140 s, 2026-12-11).
- Only file changed on this branch: `tests/test_ready_todo_second_case_1210.py`
  (new; carries this study as the READY-PATCH - see FIX answer). First rule for
  future READY-but-todo rows: newest note decides - READY-last lands, FIX-last
  goes to rework; status and pulse are never the hold reason.

## Check lines

Recorded after the checks run on this branch (temp-applied study, then removed);
outputs quoted verbatim in the READY line.

- Brief CHECK (temp-applied): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/ready-todo-second-case-1210.md` -> recorded in the carrier RESULTS line
  (>= 5 required).
- Freshness (temp-applied): `python3 tools/study_freshness_check.py
  studies/ready-todo-second-case-1210.md` -> recorded in the carrier RESULTS line.
- Full suite: `python3 -m pytest -q` -> recorded in the carrier RESULTS line
  (checker sub-agent, this branch; re-run fresh before commit).

## FILES

- studies/ready-todo-second-case-1210.md (new)
'''

# --- END studies/ready-todo-second-case-1210.md (READY-PATCH) ---


def test_brief_check_dated_lines_and_anchors():
    """Brief CHECK floor plus both cases' row ids and timestamps present."""
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)
    for anchor in ("t_26121100244990c59e", "t_2612110222099a352f",
                   "2026-12-11T02:05:19Z", "2026-12-11T02:37:16Z",
                   "2026-12-11T03:21:51Z", "2026-12-11T03:42:48Z",
                   "2026-12-11T02:00:58Z", "1224c704bb4d",
                   "snapshot HEAD b45d214", "04:12:41Z"):
        assert anchor in STUDY_TEXT, anchor


def test_sources_at_least_five_dated():
    """Sources table carries >=5 dated rows with age classes named."""
    rows = re.findall(r"^\| \d+ \| (tool|method), 2026-12-11:", STUDY_TEXT, re.M)
    assert len(rows) >= 5, rows
    assert "tool (60d)" in STUDY_TEXT and "method (2y)" in STUDY_TEXT


def test_intervals_recomputed():
    """Hand-recomputed intervals match the study's labelled arithmetic."""
    z = timezone.utc

    def p(s):
        return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=z)

    cases = [
        ("2026-12-11T02:05:19Z", "2026-12-11T02:30:04Z", 1485),
        ("2026-12-11T02:30:04Z", "2026-12-11T02:37:16Z", 432),
        ("2026-12-11T02:05:19Z", "2026-12-11T02:37:16Z", 1917),
        ("2026-12-11T03:21:51Z", "2026-12-11T03:42:48Z", 1257),
        ("2026-12-11T02:00:58Z", "2026-12-11T02:05:19Z", 261),
        ("2026-12-11T02:00:58Z", "2026-12-11T03:21:51Z", 4853),
        ("2026-12-11T03:42:48Z", "2026-12-11T04:12:41Z", 1793),
        ("2026-12-11T03:42:48Z", "2026-12-11T05:01:40Z", 4732),
        ("2026-12-11T03:21:51Z", "2026-12-11T05:01:40Z", 5989),
        ("2026-12-11T05:01:40Z", "2026-12-11T05:16:04Z", 864),
    ]
    for a, b, want in cases:
        assert (p(b) - p(a)).total_seconds() == want, (a, b)
    for anchor in ("1917 s", "1257 s", "4853 s", "4732 s", "5989 s", "864 s"):
        assert anchor in STUDY_TEXT, anchor


def test_ranked_winner_first():
    """Ranked recipe: Option A wins with stated arithmetic, first rule first."""
    assert "Winner: Option A" in STUDY_TEXT
    assert STUDY_TEXT.index("Winner: Option A") < STUDY_TEXT.index("Reader order")
    for total in ("4.80", "2.25", "1.65", "2.10"):
        assert total in STUDY_TEXT, total
    assert 5 * .25 + 5 * .25 + 5 * .30 + 4 * .20 == 4.80


def test_study_note_and_fix_answer_present():
    """FIRST-GO five parts and the burst_lander round-1 FIX answer present."""
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part
    assert "## FIX answer (burst_lander round 1" in STUDY_TEXT
    assert "1df4870591a5" in STUDY_TEXT
    assert "tests/test_ready_todo_second_case_1210.py" in STUDY_TEXT


def test_files_of_root_cause_measured_live():
    """Root cause, measured live: claimed set never holds the allocated path."""
    prose = "## FILES\nOne file per seat as allocated above.\n"
    assert files_of(prose) == ["One"]
    bullet = "## FILES\n- git7 -> studies/ready-todo-second-case-1210.md\n"
    assert files_of(bullet) == ["git7"]
    plain = "## FILES\nstudies/ready-todo-second-case-1210.md (new)\n"
    assert files_of(plain) == ["studies/ready-todo-second-case-1210.md"]
    assert "['One']" in STUDY_TEXT and "['git7']" in STUDY_TEXT


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    """Landed-file pin: after READY-PATCH lands, xfail goes XPASS(strict)."""
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    """No email-shaped or home-path literal ships in the study text."""
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)
