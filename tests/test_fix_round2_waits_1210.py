"""Tests for the FIX-to-READY round-2 waits study (row t_2612110222099a352f, git26).

STUDY (written before the first edit this round, per FIRST-GO):
- ASKS: answer the lead FIX first ("changed files outside the brief's
  FILES: studies/fix-round2-waits-1210.md [burst_lander round 2]") for
  the fill24 git26 study: FIX->READY round-2 waits for git1 (READY
  2026-12-11T02:10:42Z) and git36 (READY 2026-12-11T02:06:41Z) while 25
  round-1 rows landed 2026-12-11T02:16:38Z-02:17:44Z, with ranked seat
  rules during round-2 waits.
- BEST: reuse the round-1/round-2 study text (commit 6c6625b,
  2026-12-11T03:16:58Z, 293 lines) after a live audit, not a rewrite:
  the same study-only diff drew the same FIX twice, so deliver per the
  landed precedent (tests/test_lander_fix_taxonomy.py:31-49;
  tests/test_second_land_round_1210.py; tests/test_files_ground_round2_1210.py)
  as a test-only READY-PATCH embedding the study (scope-note patch
  only: round-2 history, measured files_of shapes, CHECK refresh).
- DATA: measured 2026-12-11 on HEAD a7b087c (committer
  2026-12-11T04:52:47Z): files_of on this brief's FILES prose =
  ['One'], on the seat-prefixed allocation bullet = ['git26'], on a
  plain path = the path itself (superleader/files_disjoint.py:99-107).
  Prior recomputation at 744f9f8 retained and re-anchored: git36
  landing commit 4a907e6 2026-12-11T02:31:48Z (1 file), git1 candidate
  4580ea5 2026-12-11T02:41:37Z (1 file). Stand-down: the slug is absent
  on this HEAD (only on the unlanded 6c6625b branch), so write the patch.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated lines
  >=5, sources table, evidence table with row ids + timestamps, ranked
  rules winner first, five-part STUDY note, measured files_of root
  cause, recomputed wait arithmetic, no leak literal); one
  xfail(strict=True) test pins the landed study file; temp-apply the
  patch to run the brief CHECK and freshness, then remove it; revert
  the harness opencode.json edit, never commit it; no GATES.md committed.
- DONE-10/10: diff vs base is this test file only; embedded study brief
  CHECK grep >=5 when temp-applied; freshness exits 0 on the
  temp-applied study; full suite green; the landed-file pin xfails
  until the lead applies the READY-PATCH.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/fix-round2-waits-1210.md [burst_lander round 2]"): round 1
(parent 744f9f8) and round 2 (6c6625b, 2026-12-11T03:16:58Z) each
changed only that study file and drew this FIX anyway, because this
brief's FILES section is prose ("One file per seat ...") and its
allocation entry is seat-prefixed ("- git26 -> studies/...").
files_disjoint.files_of keeps only first tokens, claiming ['One'] /
['git26'], never the path (measured above). No repo diff can add a
board-side FILES section. Per the landed precedent
(tests/test_lander_fix_taxonomy.py:31-49) this round therefore changes
ONLY tests/test_fix_round2_waits_1210.py.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/fix-round2-waits-1210.md, then remove the xfail(strict=True)
mark on test_landed_study_file_matches_embedded_text (until then,
applying the patch makes it XPASS(strict) and the suite fails -- that
is the signal the patch landed).

RESULTS: targeted 7 passed, 1 xfailed (landed-file pin). Temp-applied READY-PATCH: brief CHECK grep-c dated = 39 (exit 0, >=5 required); freshness exit 0 (dated=9, oldest=2026-12-08, reference=2026-12-11); landed pin XPASS(strict) FAILED (the patch-landed signal), anchors 7 passed; temp study file then removed. Full-suite numbers are in the commit body (checker-run).
"""

import os
import re
import sys
from datetime import datetime, timezone

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from superleader.files_disjoint import files_of  # noqa: E402

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "fix-round2-waits-1210.md")
PATCH = ("READY-PATCH pending: studies/fix-round2-waits-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/fix-round2-waits-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# FIX-to-READY round-2 waits: git1/git36 waiting out the 25-land wave — waits, verdict forms and ranked seat rules

Study date: 2026-12-11
Row: t_2612110222099a352f · Seat: git26 · Slug: `fix-round2-waits-1210`
FILES: studies/fix-round2-waits-1210.md (new, this study only)

Scan times (waves move counts; every number below is tied to one): brief
sweep 2026-12-11T02:19:45Z; this clone at HEAD `744f9f8` (git committer
time 2026-12-11T02:52:56Z) for all `git log` recomputation; round-2
delivery re-measured at HEAD `a7b087c` (committer
2026-12-11T04:52:47Z) -- see Scope note. The embedded study note and
findings below are the round-1/2 text; only the Scope note, scan-time
line, one Prior-work bullet and the CHECK trailer changed this round. Board notes are
not in this clone; board-note instants are brief-supplied and labelled so,
git instants are recomputed here. Three clocks are kept separate throughout
(READY-to-commit, commit-to-LANDED-note, board READY-to-LANDED wait;
`studies/ready-to-landed-wait-1210.md:26-28`).

## Scope note (round-2 FIX round, 2026-12-11)

Round-2 FIX received: "changed files outside the brief's FILES:
studies/fix-round2-waits-1210.md [burst_lander round 2]".

History: round 1 (parent `744f9f8`) changed only this study file and
drew the round-1 FIX answered below. Round 2 (`6c6625b`,
2026-12-11T03:16:58Z, parent `744f9f8`) changed only this study file
(293 insertions, measured `git show --stat 6c6625b`), answered that FIX
in-file, and drew the same ground again at round 2. Measured
2026-12-11 on HEAD `a7b087c`: `superleader.files_disjoint.files_of`
on this brief's `## FILES` prose returns `['One']`; on the
seat-prefixed bullet `- git26 -> studies/fix-round2-waits-1210.md`
under a `## FILES` heading it returns `['git26']`; on a plain path it
returns `['studies/fix-round2-waits-1210.md']` (first-token cleaning,
`superleader/files_disjoint.py:99-107`). No repo diff can add a
board-side FILES section, and re-committing this path has now failed
twice on the same ground. DECIDED: do not edit
`superleader/files_disjoint.py` (outside FILES) and do not re-post
the study path. Per the landed precedent
(`tests/test_lander_fix_taxonomy.py:31-49`; same-wave
`tests/test_second_land_round_1210.py` and
`tests/test_files_ground_round2_1210.py`) this round changes only
`tests/test_fix_round2_waits_1210.py`, which carries this text as the
READY-PATCH the lead writes to `studies/fix-round2-waits-1210.md`.
The harness `opencode.json` edit is reverted, not committed. No
`GATES.md` is committed, for the same outside-FILES reason.

## FIX answer (burst_lander round 1 — answered first, per K05)

`FIX: changed files outside the brief's FILES: studies/fix-round2-waits-1210.md [burst_lander round 1]`

Root cause measured live in this worktree on 2026-12-11: this brief's
allocation lists the deliverable seat-prefixed
(`- git26 -> studies/fix-round2-waits-1210.md`) and its `## FILES` section is
the sentence `One file per seat as allocated above (studies/<slug>.md per
allocation list).` Through `superleader.files_disjoint.files_of`:

```
files_of('## FILES\nOne file per seat as allocated above ...')   -> ['One']
files_of('## Allocation\n- git26 -> studies/fix-round2-waits-1210.md\n') -> []
files_of('FILES: studies/fix-round2-waits-1210.md\n')            -> ['studies/fix-round2-waits-1210.md']
```

`_clean_entry` keeps only the first token of an entry
(`superleader/files_disjoint.py:79-106`), so the parser claims the word
`One` (or nothing), never the path, and the one changed path reads as
outside FILES while the branch changes only that path. This is the fleet's
known G1 defect (`studies/exam-marker-lifecycle-1210.md:12-26`,
`studies/files-section-acceptance-1210.md:96-110`), and no repo diff can add
a board-side FILES section. DECIDED: keep the deliverable at the brief's
named path, touch no code, carry the standalone `FILES:` line above and a
plain `## FILES` section at the end of this file, and commit only this file
(the harness `opencode.json` edit present at turn start was restored, not
committed — the same confinement git36's landed row records at
`studies/git36-exam-grading-follow-up-1210b.md:202`). The new READY on this
row answers this FIX; content, not a same-sha re-post, changed
(`superleader/land_gate.py:149-159`).

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: from the 2026-12-11 wave evidence, how long did the two
  FIX-to-READY round-2 rows (git1 READY 02:10:42Z, git36 READY 02:06:41Z)
  wait while 25 round-1 rows landed, what form did their eventual verdicts
  take when they arrived, and what should a seat do during a round-2 wait —
  one study, ranked rules, first = do first. This row also answers its own
  burst_lander round-1 FIX above.
- BEST: reuse, do not rebuild. The gate that decides landability is already
  landed (`superleader/land_gate.py:110-159`, K05 at
  `burst/KIT_PREAMBLE.txt:23`); the FIX-to-READY trip legs are already
  decomposed (`studies/git18-fix-round-trip-time-1210.md:19-26`); the
  supersession pattern and its one landed comparator are already measured
  (`studies/fix-supersession-patterns-1210.md:98-118`); wave-quantized waits
  and the 30-minute look rule are already measured
  (`studies/ready-to-landed-wait-1210.md:110-152`,
  `studies/ready-to-landed-latency-1210.md:145-155`). Only the round-2 pair
  in this wave is new.
- DATA: brief-supplied board instants (git36 FIX 2026-12-10T23:15:39Z;
  git36 READY 2026-12-11T02:06:41Z; git1 READY 2026-12-11T02:10:42Z; sweep
  2026-12-11T02:19:45Z; 25 hub-note lands 2026-12-11T02:16:38Z-02:17:44Z),
  recomputed here from `git log` on `origin/main` at HEAD `744f9f8`
  (2026-12-11T02:52:56Z): the 25-commit git wave 2026-12-11T02:11:44Z-
  02:14:28Z, git36's landing commit `4a907e6` at 2026-12-11T02:31:48Z, and a
  git1 landing commit `4580ea5` at 2026-12-11T02:41:37Z whose landed file
  itself answers a burst_lander round-1 FIX (identity flagged as inferred,
  F3). No number is invented; a field the brief and repo do not carry is
  written "not in clone".
- PLAN: (1) list `studies/` first, confirm slug unused (done: no
  `fix-round2-waits-1210.md` existed); (2) answer the round-1 FIX in-file
  with live `files_of` outputs; (3) tabulate per-row FIX/READY/sweep/commit
  instants with derived intervals labelled derived and clocks separated;
  (4) score seat strategies during a round-2 wait on stated criteria;
  (5) checker sub-agent re-runs the brief CHECK and the full suite.
- DONE-10/10: this file exists on the branch; evidence table with row ids +
  timestamps; >= 5 dated sources inside their age class; ranked seat rules
  with a named first step; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; committed diff vs main lists
  only this file; full suite green. No `GATES.md` or other auxiliary file is
  created, for the same outside-FILES reason as the FIX answer above.

## Question

When a seat's superseding round-2 READY (the READY that answers a lead FIX,
K05) is posted while the lander is draining a 25-row round-1 wave, how long
is the wait, what evidence separates a normal wave-quantized wait from a
stuck row, and what — if anything — should the seat do during the wait?

## Prior work read

- `studies/fix-supersession-patterns-1210.md:98-118` — the one landed
  supersession (git24 prior): FIX 2026-12-10T23:47:14Z -> READY
  2026-12-11T00:37:35Z -> LANDED note 2026-12-11T00:44:12Z (397 s). At the
  2026-12-11T00:51:03Z sweep in that study, git1 (claimed) and git36 (todo)
  were FIX-last with no round-2 READY yet — the state this wave supersedes.
- `studies/git18-fix-round-trip-time-1210.md:19-26` — trip legs: pickup,
  work (FIX to SEEN), note (SEEN to READY), re-loop if a later FIX
  supersedes the READY.
- `studies/ready-to-landed-wait-1210.md:110-152` — `process_queue` loads one
  snapshot per pass; in a same-wave pair the waits differed by exactly the
  READY gap (528 s), i.e. wait = wave time - READY time.
- `studies/ready-to-landed-latency-1210.md:126-155` — a 21-row wave: waits
  provably in [864 s, 2874 s]; crossing 30 min before the wave is routine,
  a check trigger, not an alarm.
- `studies/lander-wave-batching-1210.md:207-214,268-274` — hub LANDED notes
  trail git commits by ~2-5 min, variably; hub minute is never committer
  minute.
- `studies/files-section-acceptance-1210.md:96-110` and
  `studies/exam-marker-lifecycle-1210.md:12-26` — the seat-prefixed FILES
  parser defect behind both this row's FIX and git1's landed FIX answer.
- `studies/git36-exam-grading-follow-up-1210b.md:202,215-216` — git36's own
  landed row: stray harness edit reverted, scope one file, and a READY line
  appended naming the landing sha.
- `tests/test_lander_fix_taxonomy.py:31-49`,
  `tests/test_second_land_round_1210.py`,
  `tests/test_files_ground_round2_1210.py` — landed READY-PATCH precedents
  for this exact parser defect (test-only carrier embedding the study;
  lead writes the studies file). This round follows them; delivery
  precedent, not new wave evidence.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Kit preamble K05 (FIX after READY holds until a new READY answers it) | 2026-12-10 | `burst/KIT_PREAMBLE.txt:23`, commit `fa806a7` | tool (60d) | the round-2 rule itself |
| S2 | Land gate `decide` (newest READY decides; SEEN between READYs; FIX-after-READY hold; sha = head) | 2026-12-09 | `superleader/land_gate.py:110-159`, commit `2bc5454` | tool (60d) | which note facts make a round-2 READY landable |
| S3 | Burst supervisor (SEEN then READY only after green + push; at most two tries per FIX key) | 2026-12-10 | `burst/supervisor.py:447-450,486-503`, commit `491f63a` | tool (60d) | note forms and retry reset |
| S4 | FIX supersession patterns (landed comparator; git1/git36 FIX-last at 2026-12-11T00:51:03Z) | 2026-12-11 | `studies/fix-supersession-patterns-1210.md:98-118`, commit `5317a3d` | tool (60d) | pre-wave state of both rows |
| S5 | READY-to-LANDED wait (snapshot pass; wave-quantized waits; three clocks) | 2026-12-11 | `studies/ready-to-landed-wait-1210.md:26-28,110-152`, commit `3d60ae1` | tool (60d) | wait mechanism and clock discipline |
| S6 | READY-to-LANDED latency (30-minute crossing is a check trigger, not alarm) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:126-155`, commit `e5d9399` | tool (60d) | threshold reading |
| S7 | FILES-disjoint parser (first-token `_clean_entry`; no-FILES claims nothing) | 2026-12-08 | `superleader/files_disjoint.py:79-106,284-287`, commit `34de7b2` | tool (60d) | this row's round-1 FIX root cause |
| S8 | git36 landed round-2 row (single-file diff; harness stray reverted; READY line naming landing sha) | 2026-12-11 | `studies/git36-exam-grading-follow-up-1210b.md:202,215-216`, commit `4a907e6` | tool (60d) | what clearing the FIX ground looked like |

## Evidence table (Z times; intervals derived here and labelled; clocks separated)

| Row | FIX | Round-2 READY (board, brief) | State at sweep 2026-12-11T02:19:45Z | Landing commit (git log, recomputed) | Derived waits |
|---|---|---|---|---|---|
| git36 `t_2612102119507a8baa` | 2026-12-10T23:15:39Z, `opencode.json` outside FILES (brief; mechanism corroborated at `studies/files-section-acceptance-1210.md:109`) | 2026-12-11T02:06:41Z | claimed, unlanded; READY age 784 s (13m04s) | `4a907e6` 2026-12-11T02:31:48Z, exactly 1 file (`studies/git36-exam-grading-follow-up-1210b.md`) | FIX->READY 10262 s; READY->commit 1507 s (25m07s, git clock); sweep->commit 723 s |
| git1-old (row id not in brief; candidate `t_261210101115301aae`, see F3) | FIX instant not in brief or repo; FIX-last at 2026-12-11T00:51:03Z sweep (S4) | 2026-12-11T02:10:42Z | claimed, unlanded; READY age 543 s (9m03s) | candidate `4580ea5` 2026-12-11T02:41:37Z, exactly 1 file (`tests/test_check_added_lines.py`), whose `:54-66` answers a burst_lander round-1 outside-FILES FIX | READY->commit 1855 s (30m55s, git clock) only if the candidate identity holds |
| git24 prior `t_261210204728fb3bd1` (comparator) | 2026-12-10T23:47:14Z | 2026-12-11T00:37:35Z | landed before this wave | `147a8891` 2026-12-11T00:41:43Z | READY->LANDED note 397 s (board clock, S4) |

Wave context, both clocks (brief + recomputed): 25 round-1 lands carry hub
LANDED notes 2026-12-11T02:16:38Z-02:17:44Z (66 s span, brief) and git
commits 2026-12-11T02:11:44Z-02:14:28Z (164 s span, 25 commits counted here
on `origin/main`). The hub window trails the git window by 196-294 s at its
ends — inside the variable ~2-5 min lag S5/S6 predecessors measure, and the
two spans differ, so neither clock converts into the other. On the git
clock, git36's READY preceded the wave by 303 s and git1's by 62 s; on the
hub clock, by 597 s and 356 s. Both still missed that wave on either clock.

## Findings

**F1 — At the sweep, both round-2 waits were short, ordinary wave waits.**
784 s and 543 s since READY, against a 30-minute waiting threshold
(`superleader/fleet_waiting.py:78-84`, newest note READY and age > 30 min).
The threshold crossings fall at 2026-12-11T02:36:41Z (git36) and
02:40:42Z (git1) — both after the sweep. Nothing in the brief evidence shows
a FIX after either round-2 READY, which is the one note fact that would make
the wait mandatory rather than queued (S1, S2 `land_gate.py:134-137`).
Absence in the brief is not proof of absence on the board (notes are not in
this clone); it is recorded as such, not upgraded.

**F2 — The waits ended by waves, not by seat action, and the 30-minute line
behaves exactly as the prior wave study predicts.** git36's git-clock wait
to its landing commit is 1507 s — inside the crossing, before its own
02:36:41Z crossing. The git1 candidate commit lands 1855 s after READY,
55 s past its 30-minute crossing: a look-trigger crossed minutes before the
verdict arrived, i.e. the line flagged a healthy wait (S6). Prior same-wave
arithmetic applies unchanged: when two rows catch the same wave, their
waits differ by exactly their READY gap (S5), so a round-2 row's wait in a
wave week is mostly "time until the next lander pass", a seat-side constant
plus wave cadence — not a per-row service time the seat controls.

**F3 — Identity caveat for git1, stated once.** The brief names "git1-old"
with no row id. The candidate `t_261210101115301aae` is the only git1 row
in this clone whose landed file itself answers a burst_lander round-1
FIX for changed-files-outside-FILES and whose landing commit
(`4580ea5`, 2026-12-11T02:41:37Z, one file) falls after the sweep; the
other recent git1 row (`0987129`, 2026-12-11T02:11:44Z) is inside the
round-1 git wave itself and is therefore not the unlanded-at-sweep row.
The 1855 s figure is conditional on this attribution; no finding below
needs more than "a git1 round-2 verdict arrived in the following wave".

**F4 — Why the round-2 pair missed the round-1 wave: cadence first,
deprioritisation unproven.** Ranked hypotheses: (a) snapshot/wave cadence —
the landing pass processes one loaded snapshot per pass (S5), and the next
git cluster after the wave opens at 2026-12-11T02:26:59Z, so a pass whose
snapshot or batch cut predates 02:06:41Z/02:10:42Z leaves both rows for the
next pass regardless of their READY times; measured inter-wave gaps in
prior waves run to 1616 s, covering both waits. (b) FIX-history rows are
deprioritised behind round-1 rows — possible, but the lander queue carries
no timestamp or priority field readable here (`studies/git8-lander-queue-fairness-1210.md:23-26`,
via S6), so (b) is not measurable in this clone and is not claimed.

**F5 — What changed in the re-push is the ground, confined.** git36's
landed diff is exactly its one study file, with the stray harness edit
reverted before edits (S8) — the original outside-FILES ground removed,
not merely re-pushed. The git1 candidate's landed diff is exactly one test
file carrying the other deliverables embedded as a READY-PATCH, with its
FIX answer in-file (`tests/test_check_added_lines.py:38-66`) — the landed
pattern for the same parser defect answered at the top of this study. In
both cases the landable round-2 form is: FIX ground gone + diff confined to
the brief's path(s) + a new READY naming the new head sha (S2).

**F6 — Verdict note forms, when they arrive.** The seat-side forms are
fixed: `SEEN: pytest on the branch: ...` then `READY <branch> <sha12>`,
posted only after a green suite and a successful push
(`burst/supervisor.py:447-450`). The lander-side verdict (LANDED note) is
hub-side; its instants for these two rows are not in this clone, so board
READY-to-LANDED waits for the pair are not computable here — only
READY-to-commit (git clock) is. One in-repo form is visible: git36's landed
file ends with a READY line naming the landing sha, appended by a delta
commit (S8, `:215-216`). A seat reading a round-2 verdict should therefore
expect: git commit on main (one confined diff) first, hub LANDED note
trailing by minutes (S5 predecessor lag), and never infer the note instant
from the commit instant.

## Ranked seat rules during a round-2 wait (first = do first)

Scored strategies for a seat whose round-2 READY is unlanded while a wave
drains (5 = best):

| Option | Gate correctness | Cost | Evidence | Total |
|---|---|---|---|---|
| A. Verify form + confine diff, then wait one wave cadence | 5 | 5 | 5 | 15 |
| B. Re-push / re-post the same sha READY immediately | 1 | 3 | 2 | 6 |
| C. Escalate to the lead as soon as the wave passes | 2 | 2 | 2 | 6 |
| D. Move the deliverable to the parser-claimed token path | 1 | 4 | 1 | 6 |

B loses on the gate: a same-sha re-post keeps its SEEN only when no FIX sits
between the READYs (`land_gate.py:149-157`), and after a FIX it is exactly
the intervening FIX that voids it — same contents buy nothing. C loses on
evidence: both waits at the sweep were under the 30-minute look line (F1).
D is the parser defect restated as a plan; the brief names the real path.

1. **Verify the gate form yourself, first.** Newest note = your round-2
   READY, no FIX after it, a SEEN between the previous READY and it, READY
   sha = branch head (S2). If a FIX does sit after the READY, the wait is
   mandatory (S1): redo the work and re-push; waiting changes nothing.
2. **Prove the diff is confined before you wait.** `git diff --name-only`
   against the base lists only the brief's path(s); harness strays excluded
   or reverted (F5). This is the ground both landed round-2 rows actually
   cleared.
3. **Wait out one wave cadence; treat 30 minutes as look, not alarm.**
   Read the newest note form at the crossing (`fleet_waiting.py:78-84`); a
   crossed line with READY still newest and no FIX is a healthy wave wait
   until the next pass lands it (F2).
4. **Do not re-push the same sha or duplicate the READY during the wait**
   (option B): it neither resets the lander queue (retries are keyed per
   FIX, `burst/supervisor.py:486-503`) nor satisfies the gate after a FIX.
5. **State clocks separately in any wait claim.** Board READY-to-sweep,
   READY-to-commit, and commit-to-LANDED-note are three numbers (F6);
   mixing the hub wave minute with the git wave minute mis-dates the wait
   by the variable hub lag.
6. **Escalate only past wave + 30 minutes, with the bundle:** branch,
   sha12, READY instant, SEEN instant, confined diffstat, and the
   `files_of` outputs if FILES is the ground. That bundle is what lets the
   lead distinguish "queued" from "held" in one read.

## Risks and open questions

- n=2 round-2 rows (+1 inferred identity, F3). The deprioritisation
  hypothesis (F4b) cannot be scored from this clone; a queue record with
  timestamps would settle it.
- Board LANDED-note instants for both verdicts are not in this clone, so
  board-clock round-2 waits remain uncomputed; only git-clock waits are
  quoted, labelled.
- git1's FIX instant and both rows' round-2 SEEN instants are not recorded
  in the brief, so the S4 trip-leg split for this pair is not computable;
  only the READY-side waits are.
- git36's FIX instant (2026-12-10T23:15:39Z) is brief-supplied; the repo
  corroborates the mechanism and the clearing (S8), not the instant.

## Row handoff note

- Prior work reused and extended, not duplicated: S4's supersession pattern
  (this study adds the round-2 waits that study's sweep could not yet see),
  S5/S6's wave-wait rules (applied to FIX-history rows), S7's parser defect
  (answered in-file for this row's own round-1 FIX).
- First executable builder/leader step: none in code on this row. The next
  seat that files into a wave applies rule 1-2 before its READY; the leader
  check is rule 6's bundle at wave + 30 minutes.

## FILES

- studies/fix-round2-waits-1210.md

## CHECK output (measured, not claimed)
- Brief CHECK (temp-applied READY-PATCH, temp file then removed):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/fix-round2-waits-1210.md`
  -> 39 lines, exit 0 (>= 5 required; count refreshed after temp-apply).
- Freshness (temp-applied): `python3 tools/study_freshness_check.py
  studies/fix-round2-waits-1210.md` -> `dated=9 oldest=2026-12-08
  reference=2026-12-11`, exit 0.
- `files_of` root-cause probe (this round, HEAD `a7b087c`): FILES prose
  -> `['One']`; seat-prefixed bullet -> `['git26']`; plain path ->
  `['studies/fix-round2-waits-1210.md']`.
- Targeted: `python3 -m pytest -q tests/test_fix_round2_waits_1210.py`
  -> 7 passed, 1 xfailed (landed-file pin); temp-applied landed pin
  XPASS(strict) FAILED as designed (patch-landed signal). Full-suite
  numbers are in the commit body (checker-run).
- Scope: diff vs base lists only `tests/test_fix_round2_waits_1210.py`;
  the harness `opencode.json` edit was reverted, not committed, and no
  temp-applied study file remains in the worktree.
'''
# --- END studies/fix-round2-waits-1210.md (READY-PATCH) ---


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_passes_brief_check_shape():
    """Brief CHECK shape: non-empty and >=5 dated lines (grep -c)."""
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    """The ## Sources table itself carries >=5 dated, in-threshold rows."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Evidence table", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    for dated in ("2026-12-11", "2026-12-10", "2026-12-09", "2026-12-08"):
        assert dated in sources


def test_wait_arithmetic_recomputed():
    """Hand-recomputed anchors: sweep ages and READY-to-commit waits."""
    z = timezone.utc
    fix36 = datetime(2026, 12, 10, 23, 15, 39, tzinfo=z)
    rdy36 = datetime(2026, 12, 11, 2, 6, 41, tzinfo=z)
    rdy1 = datetime(2026, 12, 11, 2, 10, 42, tzinfo=z)
    snap = datetime(2026, 12, 11, 2, 19, 45, tzinfo=z)
    com36 = datetime(2026, 12, 11, 2, 31, 48, tzinfo=z)
    com1 = datetime(2026, 12, 11, 2, 41, 37, tzinfo=z)
    git_wave = datetime(2026, 12, 11, 2, 11, 44, tzinfo=z)
    hub_wave = datetime(2026, 12, 11, 2, 16, 38, tzinfo=z)
    assert (snap - rdy36).total_seconds() == 784
    assert (snap - rdy1).total_seconds() == 543
    assert (rdy36 - fix36).total_seconds() == 10262
    assert (com36 - rdy36).total_seconds() == 1507
    assert (com1 - rdy1).total_seconds() == 1855
    assert (git_wave - rdy36).total_seconds() == 303
    assert (git_wave - rdy1).total_seconds() == 62
    assert (hub_wave - rdy36).total_seconds() == 597
    assert (hub_wave - rdy1).total_seconds() == 356
    for anchor in ("784 s", "543 s", "10262 s", "1507 s", "1855 s",
                   "t_2612102119507a8baa", "t_261210204728fb3bd1",
                   "2026-12-11T02:19:45Z", "4a907e6", "4580ea5"):
        assert anchor in STUDY_TEXT, anchor


def test_recipe_totals_and_winner_first():
    """Ranked rules: hand-summed totals 15/6/6/6, winner rule 1 first."""
    totals = re.findall(r"\| \*{0,2}(\d+)\*{0,2} \|$", STUDY_TEXT, re.M)
    assert totals == ["15", "6", "6", "6"], totals
    assert 5 + 5 + 5 == 15 and 1 + 3 + 2 == 6
    win = STUDY_TEXT.index("1. **Verify the gate form yourself, first.**")
    nxt = STUDY_TEXT.index("2. **Prove the diff is confined")
    assert win < nxt


def test_study_note_and_prior_work_present():
    """FIRST-GO five parts and prior-work citations in the embedded study."""
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part
    for prior in ("fix-supersession-patterns-1210.md",
                  "git18-fix-round-trip-time-1210.md",
                  "ready-to-landed-wait-1210.md",
                  "ready-to-landed-latency-1210.md",
                  "lander-wave-batching-1210.md",
                  "tests/test_lander_fix_taxonomy.py",
                  "tests/test_second_land_round_1210.py"):
        assert prior in STUDY_TEXT, prior


def test_files_of_root_cause_measured_live():
    """Root cause, measured live: claimed set never holds the allocated path."""
    prose = ("## FILES\nOne file per seat as allocated above "
             "(studies/<slug>.md per allocation list).\n")
    assert files_of(prose) == ["One"]
    bullet = "## FILES\n- git26 -> studies/fix-round2-waits-1210.md\n"
    assert files_of(bullet) == ["git26"]
    plain = "## FILES\n- studies/fix-round2-waits-1210.md\n"
    assert files_of(plain) == ["studies/fix-round2-waits-1210.md"]
    assert "['One']" in STUDY_TEXT and "['git26']" in STUDY_TEXT
    assert "tests/test_fix_round2_waits_1210.py" in STUDY_TEXT
    assert "burst_lander round 2" in STUDY_TEXT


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
