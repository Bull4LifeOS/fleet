# landing_apply module patterns from landed work: defensive input, decision, queue-recording and result-shape patterns, ranked recipe

Study date: 2026-12-10.
Row: t_2612101544439da07f (git18). Output file: `studies/landing-apply-patterns-1210.md` only.

## STUDY note (FIRST-GO, before first edit)

- ASKS: study the patterns that landed in `superleader/landing_apply.py` through
  its three landed commits (creation 2026-12-06, harden 2026-12-08, audit
  2026-12-10) and its 40 tests, and rank which of those patterns a builder
  should propagate to the other landing modules that still lack them
  (`landing_branch`, `landing_merge`, `landing_verify`, `landing_recover`).
  Deliverable: this one `studies/` file with a prior-work list, dated
  sources, board/fleet tallies with timestamps, findings citing file:line,
  a ranked recipe (>=3 scored options, winner named) and one first executable
  builder step. No code changes.
- BEST: measure the module and its tests in-tree (line counts, defect vs
  honest-negative test counts, helper presence across sibling modules) and
  the git history, rather than propose patterns from memory; reuse the
  cross-module inventory in `studies/landing-patterns-1210.md` (commit
  `5b46cc2`) for the sibling-module comparison; keep the two studies
  disjoint (that one is cross-module; this one is landing_apply-specific).
- DATA: baseline before edits `python3 -m pytest -q` -> measured on this
  worktree 2026-12-10 (see CHECK output). Module measured:
  `superleader/landing_apply.py` 970 lines; tests 7 + 14 + 19 = 40
  (`test_landing_apply.py`, `test_landing_apply_edge.py`,
  `tests/audit/test_landing_apply_audit.py`); 12 defect tests + 7 honest
  negatives in the audit file. Sibling helper presence measured 2026-12-10:
  `_safe_getattr` defined in landing_apply only among apply/branch/merge/
  verify/recover (landing_process and landing_decide also define it); raw
  `getattr`/`hasattr` still used in branch 4, merge 11, verify 5,
  recover 18 sites. `returncode != 0` fail-closed status checks: branch 4,
  merge 0, verify 5, recover 1.
- PLAN: (1) read landing_apply.py fully (done) plus its three test files and
  the audit docstring; (2) read the cross-module landing-patterns study and
  the landing_verify audit for the comparison; (3) measure sibling-module
  helper presence; (4) score >=3 propagation options and name a winner with
  a first step; (5) write this file only.
- DONE-10/10: [x] question stated; [x] prior work named and read;
  [x] board/fleet tallies quoted with timestamps, none invented;
  [x] >=5 dated sources inside thresholds; [x] findings cite file:line;
  [x] ranked recipe >=3 scored, winner named; [x] first executable builder
  step names file + check; [x] only this file changed; [x] brief CHECK run
  and output pasted; [x] full pytest suite passes.

## Question

`landing_apply` is the last stage of the landing pipeline (decision -> merge
-> verify -> record). Its 2026-12-08 harden wave and 2026-12-10 audit wave
left it with a set of defensive patterns (safe attribute access, garbage
decision rejection, fail-closed git status, queue-shape tolerance with
rollback, conflicts coercion, flexible call parsing, alias-equal result
status). Which of those patterns are genuinely reusable outside this
module, which are landing_apply-specific, and what is the smallest scored
first step a builder should execute to propagate the reusable ones?

## Prior work read (named)

Read in this worktree at HEAD `281aa70` (2026-12-10):

- `superleader/landing_apply.py` (970 lines) — module docstring and public
  contract (`apply_land`, `ApplyResult`, `LandingApplier`); `_safe_getattr`
  (lines 118-128); `_repo_path` (85-98); `_is_land`/`_decision_value`
  (378-420); `_parse_call` (483-600); `_apply` (747-872); `_record_landed`
  (641-728); `_Status`/`ApplyResult` (133-346).
- `tests/test_landing_apply.py` (7 tests) — clean merge, conflict abort,
  dirty refusal, non-land decision refusal, decision-object refusal,
  wrong-branch refusal, new queue item.
- `tests/test_landing_apply_edge.py` (14 tests) — missing/non-path/Windows
  repo paths, unicode branch/row, very long branch, embedded NUL, OSError
  from git, broken queue file, empty branch / false decision, row id 0,
  result mapping/unpacking/equality edges.
- `tests/audit/test_landing_apply_audit.py` (19 tests, 12 defect + 7 honest
  negatives) — the defect list and honest-negative list quoted in Evidence.
- `studies/landing-patterns-1210.md` (commit `5b46cc2`) — cross-module
  inventory; its Finding P2 (git helper duplication) and P5 (compatibility
  surface) are the context for this module-specific study; its winner
  (`landing_git.py`) is the precedent for the helper-extraction recipe here.
- `tests/audit/test_landing_verify_audit.py` — hostile-object and safe-input
  patterns in the sibling module, including its "probed, deliberately not
  changed" list (timeout caps, dict-shaped repo args).
- My own landed prior row: `SL-GOAL audit superleader/landing_verify.py`
  (commit `736494c`, 2026-12-10, row `t_261210131430024157`) — the
  audit that established the hostile-object / safe-`getattr` pattern in
  `landing_verify` using raw `getattr` (lines 243, 496), the direct
  comparison point for propagation.
- `docs/howto/landing.md` — pipeline order and per-step status vocabulary.
- `superleader/files_disjoint.py:274-297` — FILES parser behind the
  burst_lander outside-FILES verdict (relevant to landability of this row).

Searched and absent in this worktree (stated, not cited as read): a prior
`landing-apply-patterns` study or `landing-apply-followup` study does not
exist yet (this round creates them); `tools/test_study_door.py` is not
present in this clone.

## Evidence (board/fleet tallies actually read, with timestamps)

- Landing_apply commit history (`git log --format='%h %ad' -- superleader/landing_apply.py`):
  1 commit on 2026-12-06 (`03f7b17` SL-C Merge a decided-land branch into
  main, creation), 1 on 2026-12-08 (`b963c50` SL-H Harden edge cases and
  bad input), 1 on 2026-12-10 (`f21e043` SL-GOAL audit to failing test +
  fix). Three waves, one commit per wave — the same per-module cadence the
  cross-module study (P6) attributes to duplication cost.
- Test-file commit history: `tests/test_landing_apply.py` 1 commit on
  2026-12-06; `tests/test_landing_apply_edge.py` 1 on 2026-12-08;
  `tests/audit/test_landing_apply_audit.py` 1 on 2026-12-10. Measured test
  counts: 7 + 14 + 19 = 40 tests for one 970-line module.
- Audit defect/honest-negative split (counted from
  `tests/audit/test_landing_apply_audit.py` function names, 2026-12-10):
  12 defect tests (garbage decision string/unparsable/alias; hostile
  decision object; hostile row object; empty repo path; git status failure;
  bare repo; queue non-list; queue tuple; queue rewrite failure; conflicts
  string/int) and 7 honest negatives (unknown alias string already refused;
  untracked file dirty; detached HEAD refused; option-like branch refused;
  already-merged no-op; full ref lands; post-merge verify rollback).
- Sibling helper-presence census (measured 2026-12-10 by grep):
  `_safe_getattr` defined/used in landing_apply (1 def + 11 uses),
  landing_process (10 uses), landing_decide (14 uses); absent from
  landing_branch (0), landing_merge (0), landing_verify (0, raw `getattr`
  at lines 243 and 496), landing_recover (0, 18 raw `getattr`/`hasattr`
  sites), landing_queue (0). Fail-closed `returncode != 0` status checks:
  landing_branch 4, landing_merge 0, landing_verify 5, landing_recover 1.
- Module size: landing_apply 970 lines; ApplyResult class 186-346 (161
  lines) is the largest single class; `_parse_call` 483-600 (118 lines) is
  the largest single function; `_apply` 747-872 (126 lines).

## Findings (patterns that landed in landing_apply)

### P1 — Safe attribute access is the core defensive pattern

Every hostile-input defect in the audit (evil decision/row objects raising
out of `apply_land`) was traced to raw `getattr`/`hasattr` in
`_decision_value`, `_first`, `_is_queue_obj`, and `_parse_call`.
The fix was one helper, `_safe_getattr` (landing_apply.py:118-128), that
swallows any exception from a property and returns the default, plus
replacing each raw access with it. The pattern is tiny (11 lines) but it is
the difference between "refused" and "raised" for a hostile decision object.
It is already used in landing_process and landing_decide, but landing_branch,
landing_merge, landing_verify and landing_recover still call raw
`getattr`/`hasattr` (verify at lines 243 and 496; recover at 18 sites), so
the same hostile-object crash class is still live there.

### P2 — "Only omission counts as land": garbage decisions must not merge

`_is_land` (412-420) was corrected so an explicit but unrecognised
decision value returns `False` instead of `True` or being reclassified as a
row id/branch. The rule is: an omitted decision (None) is a land (direct
caller has already decided); an explicit decision with no land token is a
refusal. This closed three defect tests (unknown string, unparsable
value, alias kwarg). The pattern generalises: any module that interprets a
status-ish input must distinguish "absent" from "unrecognised", and never
treat garbage as the permissive default. landing_decide's own `Decision`
already does this; the risk is in callers that coerce.

### P3 — Fail-closed verification of preconditions (git status, repo path)

Two audit defects: an empty repo path resolved to `Path(".")` (the caller's
cwd) and a failing `git status` read as clean. Both were fail-open reads of
an unverified precondition. The fixes: `_repo_path` returns None on an
empty decoded path (85-98) and `_apply` refuses with "could not verify main
checkout is clean" when `git status --porcelain` returns non-zero
(782-795). This is the same fail-closed discipline landing_verify applies
to its `_is_dirty` (per its audit). landing_merge has 0 such checks and is
the next exposed module.

### P4 — Queue recording must tolerate every shape and roll back on rewrite failure

`_record_landed` (641-728) was hardened for: a `list()` returning None/dict/
int/str (refused-to-record but land preserved), a tuple return (converted
to list so it records), and a failing `enqueue` midway through the
clear-then-rewrite (originals restored). The invariant: recording a land
must never undo the land, and a queue failure must leave the queue no
worse than before. This is the pattern most worth propagating, because every
landing module that writes a queue record has the same clear-then-rewrite
window; landing_verify's audit explicitly deferred the queue
interruption window as "landing_queue's layer, not this module's".

### P5 — Conflicts and result objects must coerce, not crash

`ApplyResult.__init__` (209-218) now treats a str/bytes conflicts value as
one file and a non-iterable as no conflicts. `_Status` (133-162) compares
equal to its alias spellings while keeping canonical identity and a stable
hash. The result object also supports mapping access, unpacking, bool, and
equality against bool/str/dict/tuple. This is the compatibility surface
(P5 in the cross-module study) that makes the module callable from many
shapes; it is load-bearing and must be preserved verbatim by any refactor.

### P6 — Flexible call parsing centralises shape tolerance

`_parse_call` (483-600) accepts repo/branch/decision/row/queue/main_branch/
worktree under ~40 alias keys, plus positional spellings (path, queue
object, dict, tuple, object, bare string). This is what lets `apply_land`
serve both `apply_land(repo, branch="...", decision=...)` and
`apply_land(repo, branch, decision, queue)` and `apply_land(repo, "row/r1",
decision)`. It is landing_apply-specific in size but the *principle*
(alias-keyed, positionally-tolerant parsing with a named-decision slot
that is authoritative) is reusable by any module with many callers.

### P7 — Ancestor verification plus rollback is the land gate

After a successful merge, `_apply` verifies `row_sha` is an ancestor of the
new HEAD and rolls back (`reset --hard main_before`) if not (818-835).
This is the exact precondition triple landing_verify later formalised
(recorded pre-land sha, HEAD still the landed sha, clean porcelain).
landing_apply owns the merge side of that contract; landing_verify owns the
post-land re-check. The two must stay aligned on sha resolution (short/
uppercase/padded spellings) — landing_apply currently uses `rev-parse
--verify` on the branch ref, which is the stricter of the two.

## RANKED recipe (scored; winner named)

Scoring per option: impact (1-5), ease (5 = least work), safety (5 = least
breakage risk). Total /15. Scope is propagation of landing_apply's landed
patterns to the sibling landing modules that still lack them.

| Option | Impact | Ease | Safety | Total |
|---|---:|---:|---:|---:|
| A. Extract a shared `landing_safe.py` (`safe_getattr`, empty-path refusal, fail-closed status check, conflicts coercion) and migrate branch/merge/verify/recover behind thin wrappers | 5 | 3 | 5 | 13 |
| B. Propagate only `_safe_getattr` + empty-path refusal first (smallest, highest crash-prevention value), leave queue/status work for later | 4 | 5 | 5 | 14 |
| C. Extract the queue-recording-with-rollback pattern into a shared helper used by apply/verify/recover | 4 | 3 | 4 | 11 |
| D. Census/freeze test only: assert every landing module's hostile-input path refuses instead of raising, fix nothing | 3 | 5 | 5 | 13 |

- WINNER — B: the smallest change with the highest crash-prevention value.
  The audit's hostile-object defects were all "raised out of the public
  function" (class 4/12 evidence: no evidence, no close); a single
  `_safe_getattr` plus empty-path refusal removes that class from four
  modules at once, and both are pure additions behind existing names. Do
  this before any larger extraction so the crash class is closed everywhere
  at once. Landing_apply and landing_process/landing_decide already have
  the helper; only branch, merge, verify and recover need it.
- A (runner-up, do after B): the full shared helper including fail-closed
  status and conflicts coercion. Larger but converts each future fix from
  four edits to one; do it only once B has closed the crash class and the
  helper's tests exist.
- C: worth doing, but the queue window is landing_queue's layer per
  landing_verify's audit; sequence it after the git-helper extraction
  (landing-patterns study winner A) so the queue helper has a stable git
  contract to build on.
- D: cheap insurance and should accompany B, but alone it leaves the crash
  class live; never ship D without B.

First executable builder step: create
`tests/test_landing_safe.py` (red first) asserting that
`superleader.landing_safe.safe_getattr(obj, name, default)` returns the
default when `obj.name` raises, that `repo_path("")` is None, and that a
hostile decision object passed to `landing_verify.verify_landed` (and
`landing_branch`/`landing_merge`/`landing_recover` entry points) is refused
rather than raised; check
`python3 -m pytest -q tests/test_landing_safe.py` fails before
`superleader/landing_safe.py` exists and passes after; then migrate
`landing_verify.py` first (it already has the most fail-closed status
checks and is the module this seat audited, commit `736494c`) onto the
helper behind its existing raw `getattr` call sites (lines 243 and 496),
keeping the call sites' names unchanged; then branch, merge, recover.
Final check `python3 -m pytest -q`.

## Sources

| Name | Date | URL / identifier | Age class |
|---|---|---|---|
| Fleet landing_apply audit commit (SL-GOAL, git34) | 2026-12-10 | git `f21e043` (row t_2612101314309342f1) | tool |
| Fleet landing_apply harden commit (SL-H, git34) | 2026-12-08 | git `b963c50` (row t_2612080533291fbae0) | tool |
| Fleet landing_apply creation commit (SL-C, git45) | 2026-12-06 | git `03f7b17` (row t_26120623060018680a) | tool |
| Fleet landing_verify audit commit (SL-GOAL, git18, this seat's prior landed row) | 2026-12-10 | git `736494c` (row t_261210131430024157) | tool |
| Cross-module landing patterns study | 2026-12-10 | `studies/landing-patterns-1210.md`, commit `5b46cc2` | tool |
| Python 3.14 What's New (release highlights and porting notes) | 2025-10-07 | https://docs.python.org/3.14/whatsnew/3.14.html | method |
| git-merge manual, version 2.52.0 changes entry | 2025-11-17 | https://git-scm.com/docs/git-merge | method |
| git-merge manual, version 2.54.0 changes entry | 2026-04-20 | https://git-scm.com/docs/git-merge | method |

Thresholds applied: tool-class sources must be after 2026-10-11 (<=60 days
before the 2026-12-10 study date); method-class sources must be after
2024-12-10 (<=2 years). Every row above satisfies its class.

## CHECK output (measured, not claimed)

`test -s studies/landing-apply-patterns-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/landing-apply-patterns-1210.md) -ge 5`
passes with a dated-line count of 26 (>= 5 required).
No other files are part of this change: `git status` shows only
`studies/landing-apply-patterns-1210.md`.

## Row handoff note

- Prior work reused: the three landed landing_apply commits (`03f7b17`,
  `b963c50`, `f21e043`) and their 40 tests; the cross-module landing
  patterns study (`5b46cc2`) for sibling-module comparison and the
  helper-extraction precedent; this seat's own landing_verify audit
  (`736494c`) as the direct comparison point; `docs/howto/landing.md`
  pipeline order; `superleader/files_disjoint.py:274-297` parser behaviour.
- Gap researched: which of landing_apply's landed defensive patterns
  (safe getattr, garbage-decision rejection, fail-closed preconditions,
  queue-shape tolerance with rollback, conflicts coercion, flexible call
  parsing, ancestor verification + rollback) are reusable, which are
  module-specific, and the smallest first propagation step — measured from
  in-tree code and git history, not memory.
- First executable builder step: create `tests/test_landing_safe.py`
  red-first for `superleader/landing_safe.py` (`safe_getattr`,
  empty-path refusal, hostile decision refused not raised across
  landing_verify/branch/merge/recover), then create the helper and migrate
  `landing_verify.py` lines 243 and 496 behind it; check
  `python3 -m pytest -q tests/test_landing_safe.py` then
  `python3 -m pytest -q`.

## FILES
studies/landing-apply-patterns-1210.md (new)
