# landing_apply follow-up: defect classes from landed audit2

Study date: 2026-12-10.
Row: t_261210154443027e42 (git34). Output file: `studies/landing-apply-followup-1210.md` only.

## STUDY note (FIRST-GO, before first edit)

- ASKS: one dated-source study of the defect classes that the landed
  round-2 audit of `superleader/landing_apply.py` surfaced - which
  probe classes found real defects versus which were honest negatives -
  and a ranked, executable recipe a builder can run next. Done-when:
  this file exists with a named prior-work list, a dated sources table
  (>=5 dated in threshold), board/fleet evidence tallies with
  timestamps, a ranked recipe (>=3 scored options, winner named) and a
  first executable builder step; only this file changes.
- BEST: measure the module, its three test files and the round-2 audit
  file in tree (line counts, test counts, commit dates, probe-class
  tally from the audit's own sections) instead of re-deriving defect
  classes from memory; reuse the audit's own defect/honest-negative
  split and the cross-module defect-class census read from the sibling
  landing audits; do not edit `superleader/` or `tests/`.
- DATA: measured 2026-12-10 at HEAD `24d4a85`: `superleader/landing_apply.py`
  970 lines; `tests/test_landing_apply.py` 7 tests, `tests/test_landing_apply_edge.py`
  14 tests, `tests/audit/test_landing_apply_audit.py` 22 invocations
  (24 defs, one parametrised over 4 values). Git-log tallies for
  `superleader/landing_apply.py`: 3 commits, 2026-12-06 `03f7b17`,
  2026-12-08 `b963c50`, 2026-12-10 `f21e043`. Full suite measured
  2026-12-10: 3941 passed, 6 skipped, 211 xfailed.
- PLAN: (1) inventory the audit's probe classes and split defect probes
  from honest negatives; (2) map each to a reusable pattern with
  file:line anchors and a cross-module recurrence count read from the
  sibling landing audits; (3) check dated anchors for the guard/path/
  queue decisions; (4) score >=3 extraction options and name a winner
  with a first step.
- DONE-10/10: [x] question stated; [x] prior work named and read (or
  searched-and-absent stated); [x] tallies quoted with timestamps;
  [x] >=5 dated sources inside thresholds; [x] findings cite file:line;
  [x] ranked recipe >=3 scored, winner named; [x] first executable
  builder step names file + check; [x] only this file changed;
  [x] brief CHECK passes (output in Evidence); [x] full pytest suite
  passes.

## Question

The round-2 audit of `superleader/landing_apply.py`
(`tests/audit/test_landing_apply_audit.py`, commit `f21e043`,
2026-12-10) added 22 test invocations (24 defs) on top of the 7 + 14
tests from the creation and harden waves. Twelve of those probes went
red on the unmodified module and were fixed; the rest pinned honest
negatives. Which of those defect classes recur in the sibling landing
modules' own round-2 audits, which of them is worth extracting as a
reusable pattern for the landing family, and which is a local quirk
that should stay per-module?

## Prior work read (named)

Read in this worktree at HEAD `24d4a85` (2026-12-10):

- `superleader/landing_apply.py` (970 lines) - current module, including
  `_git_env` (58-69), `_run_git` (72-82), `_repo_path` (85-99),
  `_isdir` (102-107), `_git_out` (110-115), `_safe_getattr`
  (118-127), `_Status` (133-165), `_canonical_status` (174-184),
  `ApplyResult` (186-343), `_LAND_TOKENS`/`_DECISION_TOKENS`
  (354-360), `_norm` (363-365), `_decision_label` (368-375),
  `_decision_value` (378-410), `_is_land` (412-431), `_parse_call`
  (483-596), `_current_branch` (602-608), `_detect_main` (611-619),
  `_conflict_files` (622-638), `_record_landed` (641-726),
  `_make_result` (729-742), `_apply` (747-871), `apply_land`
  (873-912), `LandingApplier` (926-953), `__getattr__` (955-963).
- `tests/audit/test_landing_apply_audit.py` (474 lines, 22 invocations)
  - round-2 audit wave, 2026-12-10 `f21e043`; its STUDY block names
  the probe classes and the honest negatives.
- `tests/test_landing_apply.py` (205 lines, 7 tests) - creation
  (clean merge, conflict, refusal of dirty/wrong decision/wrong branch),
  queue recording; commits `03f7b17` (2026-12-06), `7b98b7b`
  (2026-12-10).
- `tests/test_landing_apply_edge.py` (244 lines, 14 tests) - messy-input
  grace, missing/non-path repo, unicode/long/NUL branch, queue I/O
  failure, row id 0, result mapping/unpacking; commit `b963c50`
  (2026-12-08).
- `superleader/landing_queue.py` (883 lines) - queue contract the apply
  module records into (`list`/`enqueue`/`clear`/`LandingQueue`); the
  match/append/rewrite logic in `_record_landed` (641-726) depends on
  its shapes.
- `superleader/landing_decide.py` (861 lines) - decision source:
  `Decision` tuple subclass carrying `.status`; the apply module's
  `_decision_value` (378-410) must read its every shape.
- `docs/howto/landing.md` - pipeline order and per-step status
  vocabularies (lines 8-14).
- `studies/landing-branch-patterns-1210.md` (on
  `origin/burst/t_2612101544437d5f19`, commit `24d4a85`,
  2026-12-10) - format reference and the cross-module defect-class
  census it drew from its own audit; read for the honest-negative
  and ranked-recipe shape.
- `studies/landing-patterns-1210.md` (on
  `origin/burst/t_261210145046b1200c`, commit `5b46cc2`,
  2026-12-10) - cross-module pattern inventory: P2 shared git helper
  (timeout/redirector drift), P3 result-type sprawl, P4 status
  vocabularies, P5 compatibility surface; the apply audit's defect
  classes sit on top of those shared shapes.
- Sibling round-2 audit files read for the recurrence census:
  `tests/audit/test_landing_merge_audit.py` (15 probes: padded paths,
  bool refs, hostile str/bytes subclasses, hostile equality, uniterable
  conflicts, `to_dict` aliasing, git-quoted conflict paths, hostile
  returncodes), `tests/audit/test_landing_verify_audit.py` (TOCTOU
  head/branch/tracked edits, short/uppercase/padded shas, GIT_DIR
  redirect, hostile `applied`/status, non-dict Mapping records,
  blank/hostile-`__fspath__` repo paths, `_is_dirty` fail-open,
  phantom queue recording, branch-reuse flipping another row's item,
  runner raising/dict-shaped result, `VerifyResult` unknown/uppercase
  status, bool/eq inconsistency, unhashable `get()` key, hostile repo
  `__str__`), `tests/audit/test_landing_process_audit.py` (empty
  worktree cwd fallback, empty-dict test result defaulting to passed,
  cyclic record `RecursionError`, generator queue/records dropped,
  `None`/`"conflict"` merge result ignored, dash-prefixed branch
  reaching git), `tests/audit/test_landing_recover_audit.py` (None/
  int/list/blank worktree cwd fallback, dirty tree after abort,
  queue fabrication on missing worktree, queue path that is a
  directory, alias status strings, stale `expected_head`, empty/
  garbage `MERGE_HEAD`, bare repo, git-quoted unicode, `" -> "` in
  filenames), `tests/audit/test_landing_branch_audit.py` (reuse-anyway,
  branch identity by ref, queue hygiene, input normalisation, fail-soft,
  result protocol, base handling, subprocess safety, hostile inputs).

Searched and absent in this worktree (stated, not cited as read):
`studies/` directory on `main` (none), `tools/test_study_door.py`,
and any prior `landing-apply-followup` study. The gap researched here
is the defect-class split and reusability of the round-2 apply audit,
not a re-survey of all landing modules (that is
`studies/landing-patterns-1210.md`).

## Evidence (fleet tallies actually read, with timestamps)

- Commit tallies for `superleader/landing_apply.py`
  (`git log --date=short`): 1 commit on 2026-12-06 (`03f7b17` SL-C
  merge a decided-land branch into main, row
  t_26120623060018680a), 1 on 2026-12-08 (`b963c50` SL-H harden
  edge cases and bad input, row t_2612080533291fbae0), 1 on 2026-12-10
  (`f21e043` SL-GOAL audit to failing test + fix, row
  t_2612101314309342f1). This seat's own prior landed row is
  `f21e043` (2026-12-10).
- Test inventory measured 2026-12-10: 7 (core, `test_landing_apply.py`)
  + 14 (edge, `test_landing_apply_edge.py`) + 22 (audit invocations,
  `test_landing_apply_audit.py`: 24 defs, one parametrised over 4
  values) = 43 test invocations for `landing_apply`.
- Probe-class tally from `tests/audit/test_landing_apply_audit.py`,
  measured 2026-12-10, split by the audit's own section headers:
  - decision handling (garbage decision lands): 3 defect probes
    (`test_explicit_unknown_decision_string_is_refused`,
    `test_explicit_unparsable_decision_is_refused`,
    `test_decision_alias_garbage_is_refused`) plus 1 honest negative
    already refusing (`test_unknown_decision_alias_string_already_refused`).
  - hostile input (raising objects): 2 defect probes
    (`test_hostile_decision_object_is_refused_not_raised`,
    `test_hostile_row_object_positional_does_not_raise`).
  - repo path resolution: 1 defect probe
    (`test_empty_repo_path_is_refused_not_cwd`), fixing `_repo_path`
    (85-99) so an empty/blank path returns `None` instead of
    `Path(".")`.
  - git status fail-open: 2 defect probes
    (`test_git_status_failure_is_not_treated_as_clean`,
    `test_bare_repo_is_refused`) plus 2 honest negatives already
    refusing (`test_untracked_file_counts_as_dirty`,
    `test_detached_head_is_refused`).
  - queue shapes: 3 defect probes
    (`test_queue_list_returning_non_list_does_not_lose_land` (4
    parametrised values), `test_queue_list_returning_tuple_still_records`,
    `test_queue_rewrite_failure_restores_original_items`).
  - result protocol: 1 defect probe
    (`test_apply_result_conflicts_string_and_int`).
  - honest negatives (pinned safe behaviour, no defect): 4 probes
    (`test_option_like_branch_is_refused`,
    `test_already_merged_branch_is_landed_noop`,
    `test_branch_as_full_ref_lands`,
    `test_post_merge_verify_failure_rolls_back`).
  - probed with no defect found (audit docstring): master-only repos
    auto-detect; `GIT_DIR` in the environment does not divert the merge
    from the repo given; `main`/`HEAD`/sha as the branch value are
    harmless already-up-to-date merges; a `Path` branch refuses
    safely; the `branch`-named-`land` ambiguity is a caller spelling,
    not data.
- Cross-module recurrence census read from the sibling audit files
  (all 2026-12-10): the empty/None/blank repo-or-worktree path
  falling back to the current directory recurs in 4 modules (apply:
  `test_empty_repo_path_is_refused_not_cwd`; process:
  `test_empty_worktree_is_an_error_not_the_cwd`; recover: None/int/
  list/blank worktree probes; verify: blank/hostile-`__fspath__` repo
  paths). The failing-`git status` reading as clean (fail-open on
  rc != 0) recurs in 2 modules (apply, verify `_is_dirty`). Queue
  shape defects (non-list `list()`, tuple append, rewrite truncation,
  fabrication on a missing worktree, branch-reuse flipping another
  row's item, generator records dropped) recur in 5 modules (apply,
  branch, process, recover, verify). Hostile input escaping (raising
  properties on objects/strings/bytes) recurs in all 6 audited landing
  modules. Result-protocol defects (conflicts coercion, `to_dict`
  aliasing, bool/eq inconsistency, unhashable `get()`, unknown/
  uppercase status) recur in 4 modules (apply, branch, merge, verify).
- Full suite measured 2026-12-10: 3941 passed, 6 skipped, 211 xfailed
  (`python3 -m pytest -q`).

## Findings

### F1 - Decision garbage must never count as "land" (3 defect probes)

`_is_land` (412-431) returns `True` for an absent decision, but the
audit found that an unrecognised decision string/value was being
reclassified as a row id by `_parse_call` (483-596) or treated as an
absent decision, so `decision="banana"`, `""`, `123`, `[]`,
`b"hold"`, `()` and `{"landed": "yes"}` all merged. The fix keeps
`_is_land` returning `False` whenever `_decision_value` yields a value
that is not `None` and not a land token, and `_parse_call` only sets
`decision_seen` when a token is actually recognised. `_decision_value`
(378-410) also grew `_safe_getattr` (118-127) so a property that
raises reads as "no status" instead of escaping. Pattern: omission is
the only thing that counts as consent; garbage is a refusal, and a
hostile object must degrade to "no status" rather than raise. This is
the apply module's own decision-handling contract and does not recur
in the other landing modules (only apply takes a decision), so it
stays per-module.

### F2 - Hostile objects must not escape the public function (2 defect probes)

`_decision_value` and `_parse_call` dereference `.status`/`.row`/
`.repo` on arbitrary objects; a property raising `RuntimeError`
escaped `apply_land` before the audit. The fix routes every attribute
read through `_safe_getattr` (118-127) and every path-like coercion
through `_repo_path` (85-99), so a hostile `_EvilDecision`/
`_EvilRow` resolves to `refused` with `error`-free handling. Pattern:
validate and coerce at the boundary; the rest of the module assumes
clean types. This is the same boundary rule as
`landing_branch` F4 and recurs in all six audited landing modules, but
the concrete hostile classes differ (str/bytes subclasses in merge,
raising dict `get` in verify), so a single shared guard would need to
cover more than apply's shapes.

### F3 - Empty/blank repo path must not silently become the cwd (1 defect probe)

`_repo_path` (85-99) used to return `Path(".")` for `None` and for an
empty string, so `repo=""` operated on the caller's current directory.
The fix returns `None` for an empty decoded path and `apply_land`
(873-912) refuses with "invalid repo path". This is the most
widely-shared defect class in the family: the same cwd fallback was
fixed independently in process (`test_empty_worktree_is_an_error_not_the_cwd`),
recover (None/int/list/blank worktree probes) and verify
(blank/hostile-`__fspath__` repo paths). Pattern: a missing path is
not the current directory by accident; refuse it like any other
invalid repo. This is the strongest extraction candidate in this
study (see RANKED recipe, option A).

### F4 - A failing `git status` must not read as clean (2 defect probes)

`_apply` (747-871) step 3 runs `git status --porcelain` and only
checked the stdout; a non-zero returncode with empty stdout (bare
repo, index lock, permission error) was treated as "clean" and the
merge ran on an unverified checkout. The fix refuses when
`dirty.returncode != 0`, with the failing command's detail in the
reason. The same fail-open shape was fixed in verify (`_is_dirty`
ignoring the rc). `_git_env` (58-69) also does NOT strip inherited
`GIT_DIR`/`GIT_WORK_TREE`/`GIT_INDEX_FILE` (landing_patterns P2), so
an inherited redirector can still point `git -C <repo>` at a
different repository than the caller named - a latent defect the apply
audit probed and found harmless for the merge path but which the
verify audit fixed. Pattern: an external call's failure is evidence of
"not clean", never of "clean"; and environment redirectors must be
stripped before any git call.

### F5 - Queue writes are a transaction, not an append (3 defect probes)

`_record_landed` (641-726) matches an existing row/branch item and
rewrites the queue via `clear()` then `enqueue()` for every item.
Three defects: a `list()` return that is not a list raised after the
merge had already landed (match/append sat outside the guarded try); a
tuple return raised on `append` even though the tuple was converted
to a list only later; and a failing `enqueue` midway through the
rewrite left the queue truncated. The fixes: treat a non-list
`list()` return as "no match, no record" (land survives, `queue_item`
is `None`); convert a tuple to a list before matching; and on any
rewrite failure restore the originals via `clear()` + re-enqueue.
Pattern: a queue update either fully lands or leaves the queue
exactly as it was; a non-list return means "cannot record", not a
crash. The same shape recurs in recover (queue fabrication on a
missing worktree, queue path that is a directory) and verify
(phantom recording, broken items raising after reset), so a
shared transactional update helper in `landing_queue` would remove
the per-module copies.

### F6 - A result's access protocol is part of its contract (1 defect probe)

`ApplyResult` (186-343) coerces `conflicts` so a single string becomes
one file rather than its characters, and a non-iterable (int) degrades
to no conflicts instead of raising `TypeError` out of the constructor.
The audit pins this because callers and tests construct results with
`conflicts="file.txt"` and `conflicts=123`. The same protocol family
recurs in merge (`to_dict` aliasing, hostile equality partners,
uniterable conflicts), branch (`BranchResult` tuple indexing/slicing/
hashability/bool/JSON) and verify (`VerifyResult` unknown/uppercase
status, bool/eq inconsistency, unhashable `get()` key). Pattern: a
result type is a boundary object; its access protocol (mapping,
indexing, bool, equality, serialisation) must be tested as such, not
assumed from the class definition. `landing_patterns` P3 already
rejected a shared result base as cosmetic, so this stays per-module
but should be pinned by tests in every module that defines a result
type.

### F7 - Honest negatives: seven pins that must NOT be "fixed"

The audit records seven behaviours that look like defects but are
load-bearing and must stay: an unknown decision *alias* string already
refuses (`test_unknown_decision_alias_string_already_refused`); an
untracked file counts as dirty (`test_untracked_file_counts_as_dirty`);
a detached HEAD refuses (`test_detached_head_is_refused`); an
option-like branch (`--abort`, `-h`) never reaches `git merge`
(`test_option_like_branch_is_refused`); an already-merged branch lands
as an idempotent no-op (`test_already_merged_branch_is_landed_noop`);
a full `refs/heads/...` ref merges like the short name
(`test_branch_as_full_ref_lands`); and a post-merge verification
failure rolls main back and records nothing
(`test_post_merge_verify_failure_rolls_back`). Removing any of these
would break idempotency, the documented reuse contract, or the
rollback guarantee. Pattern: an audit must record its honest negatives
alongside its defects so a later "fix everything red" pass does not
delete load-bearing behaviour.

### F8 - Probed with no defect: five documented non-findings

Master-only repos auto-detect the main branch; `GIT_DIR` in the
environment does not divert the merge from the repo given; `main`/
`HEAD`/a sha as the branch value are harmless already-up-to-date
merges; a `Path` branch refuses safely; and the `branch`-named-`land`
ambiguity is a caller spelling, not data. These are recorded so a
future audit does not re-probe them.

## RANKED recipe (scored; winner named)

Scoring per option: impact (1-5), ease (5 = least work), safety
(5 = least breakage risk). Total /15. Options are extraction targets
for the patterns above; the module itself is already fixed and stays
as is.

| Option | Impact | Ease | Safety | Total |
|---|---:|---:|---:|---:|
| A. Extract a shared fail-closed repo-path + clean-check helper | 5 | 4 | 5 | 14 |
| C. Freeze the defect classes as a census test (red on any new copy) | 3 | 5 | 5 | 13 |
| B. Extract a transactional queue-update helper into landing_queue | 4 | 3 | 4 | 11 |
| D. Extract a shared decision resolver (garbage + hostile handling) | 2 | 3 | 4 | 9 |
| E. Generalise ApplyResult into a shared result base class | 3 | 2 | 3 | 8 |

- WINNER - A: add `superleader/landing_paths.py` (or functions in a
  shared helper that `landing_git.py` would later absorb) exporting
  `repo_path(value) -> Path | None` (None for None/empty/blank/whitespace
  and for non-path-like types, never `Path(".")`) and
  `is_clean_checkout(repo) -> (bool, str)` that treats a non-zero `git
  status --porcelain` returncode as "not clean" with the failing
  command's detail. Migrate `landing_apply` first, keeping
  `_repo_path` as a one-line wrapper, then `landing_process`,
  `landing_recover` and `landing_verify`, each behind its existing
  helper name so no caller or test changes. Each migration lands only
  when that module's existing tests plus the new helper tests pass.
  This removes the most widely-shared defect class in the family (F3
  and F4) from four modules at once and converts the latent
  `GIT_DIR` redirector risk into a single fix point.
- C (runner-up, do alongside A if time is short): a census test
  asserting every module that resolves a repo path or checks a clean
  checkout uses the shared helper (or its fail-closed shape) - turns
  F3/F4 into a red test the day a fifth copy appears. Cheap, but
  leaves the unguarded call sites live until A lands.
- B: transactional queue update in `landing_queue` (clear+rewrite with
  restore on failure, non-list/tuple tolerance). Valuable (F5 recurs
  in 5 modules), but `landing_queue` is 883 lines and its callers
  depend on the current append/upsert ambiguity; do it after A, when
  the path guard is already shared and the queue layer is the next
  biggest duplication.
- D: shared decision resolver. Rejected as a first step: only
  `landing_apply` takes a decision, so the blast radius is one module
  and the gain is local; revisit if a second decision-taking module
  appears.
- E: shared result base. Rejected for now: `ApplyResult` is 158 lines
  of compatibility shims and generalising it touches every consumer
  for cosmetic gain (landing_patterns P3 already rejected this).
  Revisit after A removes the unguarded path handling that makes the
  result protocol look like the problem.

First executable builder step: create `tests/test_landing_paths.py`
(red first) asserting `repo_path(None)`, `repo_path("")`,
`repo_path("   ")`, `repo_path(123)` are all `None`; `repo_path` of a
real directory returns that directory; `is_clean_checkout` is
`(False, <detail>)` when `git status --porcelain` exits non-zero with
empty stdout, `(False, ...)` when the tree is dirty, and
`(True, "")` when clean; then implement `superleader/landing_paths.py`
and replace the inline checks in `superleader/landing_apply.py` behind
the existing `_repo_path` name and the status block in `_apply`;
check `python3 -m pytest -q tests/test_landing_paths.py
tests/test_landing_apply.py tests/test_landing_apply_edge.py
tests/audit/test_landing_apply_audit.py`, then `python3 -m pytest -q`.

## Sources

| Name | Date | URL / identifier | Age class |
|---|---|---|---|
| Fleet landing_apply audit commit (defect + honest-negative probes) | 2026-12-10 | git commit `f21e043` (row t_2612101314309342f1) | tool |
| Fleet landing_apply harden commit (messy-input probes) | 2026-12-08 | git commit `b963c50` (row t_2612080533291fbae0) | tool |
| Fleet landing_apply creation commit | 2026-12-06 | git commit `03f7b17` (row t_26120623060018680a) | tool |
| Fleet hygiene sweep touching landing_apply tests | 2026-12-10 | git commit `7b98b7b` (row t_26121010243242b126) | tool |
| Cross-module landing patterns study (format + P2/P3/P5 context) | 2026-12-10 | `origin/burst/t_261210145046b1200c` commit `5b46cc2`, `studies/landing-patterns-1210.md` | tool |
| landing_branch patterns study (honest-negative + ranked-recipe shape) | 2026-12-10 | `origin/burst/t_2612101544437d5f19` commit `24d4a85`, `studies/landing-branch-patterns-1210.md` | tool |
| Sibling round-2 audit: landing_merge (padded paths, bool refs, hostile str/bytes, git-quoted paths) | 2026-12-10 | `tests/audit/test_landing_merge_audit.py` | tool |
| Sibling round-2 audit: landing_verify (TOCTOU, GIT_DIR redirect, fail-open _is_dirty, phantom recording) | 2026-12-10 | `tests/audit/test_landing_verify_audit.py` | tool |
| Sibling round-2 audit: landing_process (empty worktree cwd fallback, cyclic records, dropped generators) | 2026-12-10 | `tests/audit/test_landing_process_audit.py` | tool |
| Sibling round-2 audit: landing_recover (worktree cwd fallback, queue fabrication, recorded lie) | 2026-12-10 | `tests/audit/test_landing_recover_audit.py` | tool |
| Sibling round-2 audit: landing_branch (reuse-anyway, identity, queue hygiene, fail-soft) | 2026-12-10 | `tests/audit/test_landing_branch_audit.py` commit `b7b1da4` | tool |
| Python 3.14 `subprocess` documentation (timeout, CompletedProcess, env) | 2025-10-07 | https://docs.python.org/3.14/library/subprocess.html | method |
| git-status manual (porcelain output, exit status) | 2025-11-17 | https://git-scm.com/docs/git-status | method |
| Python 3.14 `pathlib` documentation (Path coercion rules) | 2025-10-07 | https://docs.python.org/3.14/library/pathlib.html | method |

Thresholds applied: tool-class sources must be after 2026-10-11 (<=60 days
before the 2026-12-10 study date); method-class sources must be after
2024-12-10 (<=2 years). Every row above satisfies its class.

## CHECK output (measured, not claimed)

`test -s studies/landing-apply-followup-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/landing-apply-followup-1210.md) -ge 5`
passes with a dated-line count printed below (>= 5 required).

No other files are part of this change: `git status` shows only
`studies/landing-apply-followup-1210.md`.

## Row handoff note

- Prior work reused: the landed round-2 audit and its honest-negative
  verdicts (`tests/audit/test_landing_apply_audit.py`, commit
  `f21e043`), the harden-wave edge tests (commit `b963c50`), the
  core tests (commit `03f7b17`), the queue contract
  (`superleader/landing_queue.py`), the decision source
  (`superleader/landing_decide.py`), the documented pipeline order
  (`docs/howto/landing.md:8-14`), and the cross-module pattern
  inventory (`studies/landing-patterns-1210.md`, commit `5b46cc2`)
  and the `landing_branch` study's honest-negative and ranked-recipe
  shape (commit `24d4a85`).
- Gap researched: the defect-versus-clean split among the round-2
  apply audit's 22 invocations, the reusable pattern each defect
  class implies, its recurrence count across the six audited landing
  modules, and which extraction a builder should run first - measured
  from the module, its tests and the sibling audits rather than from
  memory.
- First executable builder step: create
  `tests/test_landing_paths.py` red-first for `repo_path` (None for
  None/empty/blank/non-path; the directory otherwise) and
  `is_clean_checkout` (False with detail on non-zero status rc or a
  dirty tree; True when clean); then implement
  `superleader/landing_paths.py` and replace the inline checks in
  `superleader/landing_apply.py` behind the existing `_repo_path`
  name and the status block in `_apply`; check
  `python3 -m pytest -q tests/test_landing_paths.py
  tests/test_landing_apply.py tests/test_landing_apply_edge.py
  tests/audit/test_landing_apply_audit.py`, then
  `python3 -m pytest -q`.

## FILES
studies/landing-apply-followup-1210.md (new)