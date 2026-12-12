# git15 resume: applied 06:25:08Z, no pickup in 4 h — runner cadence vs stall

Slug: `git33-pool-health-git15-resume-1212` · Study date: 2026-12-12 · Seat: git33 ·
Row: t_261212103423e2056e (SL-GOAL fill38, cycle 168 replacement). Subject:
git15 seat + its row `t_261210102432740d25` (paused with FIX row
`t_261212021054a428f4`, resumed 2026-12-12T06:25:08Z, unclaimed at the
cycle-168 freeze).

FILES: studies/git33-pool-health-git15-resume-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For the git15 seat: its row `t_261210102432740d25` was resumed
  (status todo, claimable) at 2026-12-12T06:25:08Z (spine seq1162812) and is
  still unclaimed at the cycle-168 freeze 2026-12-12T10:24:31Z-10:28:04Z
  (~4 h later). Is the no-pickup a runner-cadence gap (no active runner for
  git15 / feeder not redispatched) or a row stall (row not workable: status,
  brief unreadable, try limit)? Deliverable: this one file only. Cite row ids +
  note timestamps; state freeze times; never invent numbers.
- **BEST:** Reuse-after-audit the in-tree evidence this clone carries:
  `git log` for git15's commit history and the 06:25-10:24 UTC window; the
  brief's "Other open rows" lines (cycle 168, tier B); `burst/supervisor.py`
  constants (IDLE_S 20 min, NAP_S 60 s, 5.5 h loop, claim/refusal logic);
  and the predecessor studies that already tracked git15's pause/resume
  (fill16b/fill23b/fill21c briefs, cited not duplicated). Add one new
  measurement no predecessor made: git15's commit count in the post-resume
  window vs the other 49 seats. No board DB exists in this clone
  (`.superleader/` absent), so claim/READY seconds stay NIC and are never
  invented.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `9590ec7` (last commit 2026-12-12T05:24:40-05:00 = 2026-12-12T10:24:40Z,
  matching the cycle-168 freeze). Git15's last commit anywhere:
  2026-12-10T16:14:28Z (`SL-GOAL study: dispatch snapshot timing...`,
  row t_261210145046b3ba3d). In the window 2026-12-12T06:25:00Z to
  2026-12-12T10:25:00Z, `git log` names 49 of 50 seats as committers; git15
  is the only seat with zero commits. Brief (tier B): resume confirmed
  2026-12-12T06:25:08Z (spine seq1162812), seat not yet claimed; cycle-168
  freeze 2026-12-12T10:24:31Z-10:28:04Z with Open=11 (11 todo, 0 claimed);
  11 todo rows queued across git1/3/4/6-12/15. Code (M): IDLE_S = 20 min,
  NAP_S = 60 s, job length 5.5 h, `waiting()` filters rows with a READY of
  the seat's own after the newest FIX, claim refused (403) sets may_claim=False.
- **PLAN:** (1) stand-down slug check (RED first); (2) decode the git15 row
  timeline from row-id prefixes and brief timestamps; (3) measure git15's
  commit activity in the post-resume window vs the other 49 seats (M);
  (4) compute elapsed resume->freeze and last-commit->resume legs; (5) grade
  each note-chain leg M/B/D/NIC; (6) test the two hypotheses (cadence vs
  stall) against the evidence; (7) ranked conclusion with the first executable
  check; (8) checker runs brief CHECK, freshness tool, full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK grep >= 5 passes with
  measured output recorded; freshness check exits 0; note chain tabulated with
  a tier per timestamp; hypothesis test stated with its evidence; `git status`
  shows only this studies file added; full suite green via
  `python3 -m pytest -q`.

## Question

The git15 seat's row `t_261210102432740d25` was paused with FIX row
`t_261212021054a428f4` (claimed by engine_helper2), had its FIX closed on
fleet main at 2026-12-12T04:14:26Z (`3adb381`), was re-offered todo by the
site at 2026-12-12T05:13:35Z, and was finally resumed (status todo,
claimable) at 2026-12-12T06:25:08Z (spine seq1162812) with the seat not
yet having claimed it. By the cycle-168 freeze 2026-12-12T10:24:31Z-10:28:04Z
it is still unclaimed — roughly 4 h after the resume. Is that a runner-cadence
gap (no active runner for git15, or the feeder has not redispatched since the
resume) or a row stall (the row is not workable: wrong status, unreadable
brief, or its try budget exhausted)? And what should the first check be?

## Freeze times, stated once

- Cycle-168 census freeze: 2026-12-12T10:24:31Z to 2026-12-12T10:28:04Z
  (brief, tier B). Open fell to 11 (11 todo, 0 claimed) at that freeze.
- git15 resume: 2026-12-12T06:25:08Z (spine seq1162812, brief, tier B).
- This clone's HEAD: `9590ec7` at 2026-12-12T10:24:40Z (measured
  `git log -1`, tier M), i.e. the freeze itself; no post-freeze object exists
  in the clone.
- Resume->freeze elapsed: 2026-12-12T06:25:08Z -> 2026-12-12T10:24:31Z =
  3 h 59 m 23 s (14,363 s), arithmetic recomputed 2026-12-12.

## Stand-down check

`studies/git33-pool-health-git15-resume-1212.md` did not exist in this
worktree before this write (verified 2026-12-12: brief CHECK grep exits 2, no
`*git15-resume*` file; `git log --all --oneline -- <path>` empty). No other
row landed this slug first in this clone, so no stand-down. The brief CHECK
was RED first (grep exit 2, file absent).

## Evidence table — git15 row note chain (tiered)

| # | Leg / instant | Value | Class + source |
|---|---|---|---|
| T1 | Filed (row-id prefix decoded) | 2026-12-10T10:24:32Z | D: id `261210102432` (method S8, validated in S3/S4) |
| T2 | Paused with FIX row | FIX row `t_261212021054a428f4` filed 2026-12-12T02:10:54Z, claimed by engine_helper2 | B: fill15/fill23b briefs (S1/S2); row id decode (D) |
| T3 | FIX closed on fleet main | 2026-12-12T04:14:26Z, commit `3adb38101f92` (hygiene sweep naming this row) | M: `git show 3adb381` 2026-12-12 (S9); B names the same instant |
| T4 | Re-offered todo by site | 2026-12-12T05:13:35Z (pause ask standing, FIX closed) | B: fill16b brief (S1) |
| T5 | Resumed (status todo, claimable) | 2026-12-12T06:25:08Z (spine seq1162812), seat not yet claimed | B: fill21c/fill17b briefs (S2/S3) |
| T6 | Cycle-168 freeze (still unclaimed) | 2026-12-12T10:24:31Z-10:28:04Z, Open=11 (11 todo, 0 claimed) | B: cycle-168 brief (S0) |
| T7 | git15 last commit (any) | 2026-12-10T16:14:28Z (`SL-GOAL study: dispatch snapshot timing...`, row t_261210145046b3ba3d) | M: `git log --all` 2026-12-12 (S10) |
| T8 | git15 commits in post-resume window | 0 of 49+ seats; git15 is the only seat with zero commits in 2026-12-12T06:25:00Z-10:25:00Z | M: `git log` filtered by seat, recomputed 2026-12-12 (S10) |
| T9 | Resume->freeze elapsed | 3 h 59 m 23 s (14,363 s) | Arithmetic on T5/T6 |
| T10 | Last-commit->resume elapsed | 2026-12-10T16:14:28Z -> 2026-12-12T06:25:08Z = 1 d 14 h 10 m 40 s (137,440 s) | Arithmetic on T7/T5 |

Derived legs (arithmetic recomputed 2026-12-12): filed->resume (T1->T5)
= 1 d 20 h 0 m 36 s (158,436 s); resume->freeze (T5->T6) = 3 h 59 m 23 s.
The 14,363 s resume->freeze leg is the whole "no pickup in 4 h" the brief
names, and it is measured against the freeze start, not the probe.

## Hypothesis test — cadence vs stall

Two hypotheses for the unclaimed git15 row at freeze:

- **H-cadence (runner not active for this seat):** git15's runner is not
  running in the post-resume window, or the burst_feeder has not redispatched
  since 2026-12-12T06:25:08Z. Prediction: git15 makes zero commits in the
  window while other seats commit; the 11 todo rows stay 0 claimed.
- **H-stall (row not workable):** the row's status/brief/try budget blocks
  pickup. Prediction: git15's runner IS running and attempting the row, but
  the row is skipped (no commit, and the seat's other rows land).

Evidence against H-stall / for H-cadence (measured 2026-12-12):

1. **Commit activity (M):** in 2026-12-12T06:25:00Z-10:25:00Z, 49 of 50
   seats committed (git1-14, git16-50 each have >=1 commit; git5/git6/git33
   etc. 2-4). git15 has zero commits in that window and zero since
   2026-12-10T16:14:28Z (T7). If git15's runner were active and the row
   merely stalled, the seat would still land its other fill studies (as every
   other seat did); it did not. So the seat is not running at all — cadence,
   not stall.
2. **Open count (B):** Open=11 (11 todo, 0 claimed) at freeze means no runner
   claimed ANY of the 11 resumed/todo rows, not just git15's. If the rows were
   individually stalled, at least one of the 10 seats that ARE running
   (git1/3/4/6-12) would have claimed its own row during a 4 h window; none
   did. That points to the rows not being in those seats' workable set, or to
   the runners for those seats having ended (idle) before the resume — both
   cadence/timing, not a per-row stall.
3. **Idle-end (M, code):** `IDLE_S = 20 min` (`burst/supervisor.py:32`). An
   agent with no row it can work ends after 20 min and its runner job ends;
   `burst_feeder` dispatches a new run only when rows are open again. A resume
   at 06:25:08Z that lands between feeder polls leaves the seat idle until the
   next dispatch — exactly the "no pickup in 4 h" shape. This is the mechanism
   H-cadence predicts.
4. **Try budget (M, code):** `waiting()` returns False once a row carries a
   READY of the seat's own after the newest FIX, and a row with an unreadable
   brief is tried at most twice then marked done-trying (`tries[k] = 2` for
   `nobrief`/`workflow`). If git15's row were a stall, we would expect git15's
   runner to have attempted it and posted a `nobrief`/`workflow` note; no such
   note is evidenced in the clone, and git15 made no commits at all. So the
   row has not been attempted — consistent with no active runner, not with a
   failed attempt.

What would refute H-cadence (not available in this clone, NIC): a board
claim event on `t_261210102432740d25` after 06:25:08Z, or a runner log
showing git15 active in the window. Absence of those in the clone is not
proof of absence (board not in clone); but the commit side (M) is decisive for
git15 specifically, because a running git15 seat that worked any row would
have pushed a branch and landed a commit.

Verdict: **H-cadence is supported; H-stall is not evidenced.** The git15 seat
has had no active runner since 2026-12-10T16:14:28Z, so its resumed row has
not been attempted. The broader 11-row "pickup lag" is consistent with the
same cadence/timing gap (0 claimed across 11 rows in 4 h) rather than 11
independent stalls. The row itself is not shown to be unworkable (no
nobrief/403/READY evidence in clone); its workability is NIC and must be
checked live before concluding.

## Findings

**F1 — git15 is the only seat with zero commits post-resume (T8).** 49 of 50
seats committed in 2026-12-12T06:25:00Z-10:25:00Z (counts 1-4 per seat);
git15 committed none and none since 2026-12-10T16:14:28Z (T7). A seat that
is running lands rows; a seat that is not running lands nothing. The commit
record is the decisive, in-clone evidence.

**F2 — 0 of 11 resumed/todo rows claimed at freeze (T6).** Open=11, all todo,
0 claimed, 0 running. If the rows were individually workable and their seats
active, at least one claim would be expected in 4 h. None is evidenced —
consistent with either idle-ended runners or rows not in the workable set, both
cadence/timing rather than per-row stalls.

**F3 — Idle-end is the named mechanism (code).** IDLE_S = 20 min, NAP_S =
60 s, job length 5.5 h (`burst/supervisor.py:32-35`). An agent with no
workable row ends after 20 min; `burst_feeder` redispatches only when rows are
open. A resume landing between feeder polls leaves the seat idle until the next
dispatch — the predicted shape of "no pickup in 4 h".

**F4 — No failed attempt is evidenced (code + clone).** `waiting()` and the
try budget (`tries[k] < 2`, `nobrief`/`workflow` -> `tries[k] = 2`) mean a
stalled row produces a posted note and a commit is not required for the
attempt, but a running seat that works other rows would land them. git15
landed nothing, so no attempt is evidenced. Workability of the row is NIC.

**F5 — The resume->freeze leg is the whole "4 h" (T9).** 3 h 59 m 23 s from
06:25:08Z to the freeze start 10:24:31Z; the brief's "no pickup in 4 h" matches
this leg to the minute. The last-commit->resume leg (T10) is 1 d 14 h 10 m
40 s, i.e. git15 was already idle ~38 h before the resume.

**F6 — Workability must be checked live before closing.** Whether
`t_261210102432740d25` is status todo, claimable by git15, and has a
readable brief_rel is NIC in this clone (no board). H-cadence is supported by
commit evidence; H-stall is not refuted, only unevidenced. The first check
must read the live row.

## Ranked conclusion (first = do first)

1. **Verify git15's runner dispatch first (cadence).** Read the live board
   row `t_261210102432740d25` (status, assignee, brief_rel, events) and the
   runner/feeder state for git15. If status is todo and assignee git15 but no
   runner is active, dispatch a burst run for git15 (or reassign the row to an
   active seat with capacity, per the board's own rules) — do not raise a time
   limit or add a cap (H03, C10). Evidence: F1, F3.
2. **Check the row's workability second (stall).** If a runner IS active for
   git15 and the row still is not claimed, read `notes_of(row)` for a
   `nobrief`/`workflow`/`FIX` note and `hub.row(id)` for status and brief_rel;
   an unreadable brief means wait for BRIEF-MIRROR rather than rebuild the
   brief (brief KEEP). A 403 claim refusal sets may_claim=False and the seat
   works unclaimed (code) — not a stall. Evidence: F4.
3. **Apply the same check to the other 10 todo rows.** git1/3/4/6-12 each
   have an assigned resumed/blocked row and are active on fill studies; 0
   claims across all 11 in 4 h (F2). For each, read status + brief_rel +
   notes before assuming pickup lag. Evidence: F2, F6.
4. **Do not treat "no pickup in 4 h" as a row failure.** The elapsed leg
   (3 h 59 m 23 s, F5) is a runner-cadence interval, not seat work time; do
   not quote it as git15's working time or as a stall duration for the row.
5. **Keep measuring commit activity as the cadence proxy.** git15's zero
   commits in the window is the cheapest, in-clone signal that a seat is not
   running (F1). Re-run the same filter after any dispatch to confirm the
   seat resumed committing; if it still commits nothing, escalate from
   cadence to a row-level investigation (F4).

## Sources

Age classes per the brief: tool/data sources newer than 60 days;
method sources newer than 2 years; proven math flagged in prose
and deliberately not counted. Reference date: 2026-12-12 (Study date line).

- tool: cycle-168 brief for row t_261212103423e2056e (freeze 10:24:31Z-10:28:04Z,
  Open=11 (11 todo, 0 claimed), 11 todo rows across git1/3/4/6-12/15, git15
  resume 06:25:08Z, HELP7, scoped landed >=751) — 2026-12-12 — brief (tier B)
- tool: fill16b brief (git15 re-offered todo 05:13:35Z, pause ask standing,
  FIX closed main `3adb381`) — 2026-12-12 — predecessor brief (tier B)
- tool: fill21c / fill17b briefs (git15 resumed 06:25:08Z spine seq1162812,
  seat not yet claimed) — 2026-12-12 — predecessor briefs (tier B)
- tool: fill23b / fill15 briefs (git15 paused with FIX row
  t_261212021054a428f4, engine_helper2) — 2026-12-12 — predecessor briefs
  (tier B)
- tool: git replay in this worktree: commit `3adb38101f92` at
  2026-12-12T04:14:26Z naming row t_261210102432740d25; git15's last
  commit 2026-12-10T16:14:28Z; 49/50 seats committed in the post-resume
  window; HEAD `9590ec7` at 2026-12-12T10:24:40Z — 2026-12-12 — M
- tool: `burst/supervisor.py` (IDLE_S=20 min, NAP_S=60 s, 5.5 h job,
  `waiting()`, try budget, claim-refusal handling) — 2026-12-12 (read) — M
- method: row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), validated
  in predecessor studies — 2026-12-12 — D

Proven math (resume->freeze 3 h 59 m 23 s, last-commit->resume 1 d 14 h 10 m
40 s, filed->resume 1 d 20 h 0 m 36 s) is arithmetic with inputs shown above,
not counted as dated sources.

## Risks and what would refute this study

- The claim that git15 is not running rests on zero commits in the window (M).
  A seat could in principle run and fail every row without committing; but 49
  peers under the same conditions committed, so a silent total failure of git15
  alone is less likely than an inactive runner. A runner log or claim event
  would settle it (NIC in this clone).
- Workability of `t_261210102432740d25` (status, assignee, brief_rel,
  events) is NIC: no board in this clone. If the row is not status todo or
  its brief is unreadable, H-stall would gain support and the first
  recommendation (dispatch a runner) would not fix it. Check live first (F6).
- The 11-row "pickup lag" is brief-tier (B) and decays as rows move; the
  open=11 / 0-claimed snapshot is true only at the cycle-168 freeze.
- Freeze 2026-12-12T10:24:31Z-10:28:04Z: any post-freeze commit touching
  git15's history would change T7/T8 and must be re-checked before reusing
  the cadence verdict.

## FILES

- studies/git33-pool-health-git15-resume-1212.md (new; the only file added by
  this row)

## CHECK output (measured, not claimed)

- Stand-down: `git log --all --oneline -- studies/git33-pool-health-git15-resume-1212.md`
  -> empty; no branch tree carried this file before this row, so nothing is
  stood down.
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-pool-health-git15-resume-1212.md`
  -> `51`, exit 0 (>= 5 required).
- `python3 tools/study_freshness_check.py studies/git33-pool-health-git15-resume-1212.md`
  -> exit 0, no STALE line;
  `studies/git33-pool-health-git15-resume-1212.md: dated=11 oldest=2026-12-10 reference=2026-12-12`.
- `git status --porcelain=v1` before commit: the only added file is
  `studies/git33-pool-health-git15-resume-1212.md` (`??`); `opencode.json` is
  the harness seat configuration, left uncommitted and not part of this change.
- `python3 -m pytest -q` -> last line: `5069 passed, 4 skipped, 309 xfailed in 162.20s (0:02:42)`.

## Row handoff note (for row t_261212103423e2056e)

- STUDY (FIRST-GO): ASKS git15 resume 06:25:08Z, no pickup in 4 h: runner
  cadence vs stall -> cadence supported (git15 zero commits post-resume while
  49/50 seats committed; 0 of 11 rows claimed; idle-end 20 min mechanism).
  BEST reuse-after-audit (git log, brief tier B, supervisor constants,
  predecessor pause/resume studies); DATA as measured above, no invented
  numbers. PLAN: stand-down check, timeline decode, commit-activity
  measurement, elapsed legs, tiered grading, hypothesis test, ranked
  conclusion with live-verify-first step, checker runs.
- DATA: resume 2026-12-12T06:25:08Z -> freeze 2026-12-12T10:24:31Z =
  3 h 59 m 23 s; git15 last commit 2026-12-10T16:14:28Z; 0 commits in
  window; 49/50 seats committed; Open=11 (11 todo, 0 claimed) at freeze.
- First executable builder step: read the live board row
  `t_261210102432740d25` (status, assignee, brief_rel, notes) and git15
  runner/feeder state; dispatch or reassign if status is todo+assignee git15
  with no active runner. Red-then-green not applicable (no code change in this
  row); the check is the live read plus
  `python3 -m pytest -q` staying green.
- Only file changed: `studies/git33-pool-health-git15-resume-1212.md` (new).
  The `opencode.json` modification in the worktree is harness seat
  configuration, left uncommitted, not this row's work.
"""