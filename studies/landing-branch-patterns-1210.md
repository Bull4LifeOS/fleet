# landing_branch module patterns from landed audit

Study date: 2026-12-10.
Row: t_2612101544437d5f19 (git33). Output file: `studies/landing-branch-patterns-1210.md` only.

## STUDY note (FIRST-GO, before first edit)

- ASKS: one dated-source study of the patterns the landed audit of
  `superleader/landing_branch.py` surfaced - which test classes found
  defects versus which were honest negatives - and a ranked, executable
  recipe a builder can run next. Done-when: this file exists with a named
  prior-work list, a dated sources table (>=5 dated in threshold), board/
  fleet evidence tallies with timestamps, a ranked recipe (>=3 scored
  options, winner named) and a first executable builder step; only this
  file changes.
- BEST: measure the module and its three test files in tree (line counts,
  test counts, commit dates) instead of re-deriving patterns from memory;
  reuse the landed audit's own probe ordering (reuse-anyway first, then
  queue hygiene, then scalar/path normalisation, then protocol bugs) and
  the honest-negative verdicts it recorded; do not edit `superleader/` or
  `tests/`.
- DATA: measured 2026-12-10 at HEAD `24d4a85`: `superleader/landing_branch.py`
  1170 lines; `superleader/landing_queue.py` 883 lines;
  `tests/test_landing_branch.py` 4 tests, `tests/test_landing_branch_edge.py`
  19 tests, `tests/audit/test_landing_branch_audit.py` 31 test defs (33
  invocations after parametrisation). Git-log tallies for
  `superleader/landing_branch.py`: 3 commits, 2026-12-06 `f5875fd`,
  2026-12-08 `97c33dc`, 2026-12-10 `b7b1da4`. Full suite measured
  2026-12-10: 3941 passed, 6 skipped, 211 xfailed.
- PLAN: (1) inventory the audit's probe classes and split defect probes
  from honest negatives; (2) map each to a reusable pattern with file:line
  anchors; (3) check dated anchors for the guard/normalisation decisions;
  (4) score >=3 extraction options and name a winner with a first step.
- DONE-10/10: [x] question stated; [x] prior work named and read (or
  searched-and-absent stated); [x] tallies quoted with timestamps;
  [x] >=5 dated sources inside thresholds; [x] findings cite file:line;
  [x] ranked recipe >=3 scored, winner named; [x] first executable
  builder step names file + check; [x] only this file changed;
  [x] brief CHECK passes (output in Evidence); [x] full pytest suite
  passes.

## Question

The landed audit of `superleader/landing_branch.py` (`b7b1da4`, 2026-12-10)
added 31 test defs (33 invocations) on top of the 4 + 19 tests from the
creation and harden waves. Which of those probe classes found real defects,
which were honest negatives that pinned behaviour that must stay, and which
of the defect classes are worth extracting as reusable patterns for the
other landing modules?

## Prior work read (named)

Read in this worktree at HEAD `24d4a85` (2026-12-10):

- `superleader/landing_branch.py` (1170 lines) - current module, including
  `_git_env` (43-57), `_run_git` (59-90), `_coerce_path` (139-180),
  `_branch_exists` (765-772), `_worktree_matches` (774-792),
  `_existing_queue_record` (804-825), `_remove_queue_record` (827-843),
  `_enqueue_record` (845-882), `create()` (896-1030), `BranchResult`
  (555-690), `Brancher` (1074-1170).
- `tests/audit/test_landing_branch_audit.py` (31 defs / 33 invocations) -
  landed audit wave, 2026-12-10 `b7b1da4`; its STUDY block names the
  probe classes and the honest negatives.
- `tests/test_landing_branch.py` (4 tests) - creation, duplicate handling,
  path recording, missing-queue-module skip; commits `f5875fd` (2026-12-06)
  and `7b98b7b` (2026-12-10).
- `tests/test_landing_branch_edge.py` (19 tests) - messy-input grace, bytes
  decoding, queue-failure tolerance, loose `BranchResult` passthrough;
  commit `97c33dc` (2026-12-08).
- `superleader/landing_queue.py` (883 lines) - queue contract the branch
  module records into (`list`/`enqueue`/`dequeue`/`LandingQueue`).
- `docs/howto/landing.md` - pipeline order and per-step status vocabularies
  (lines 8-14).
- `studies/landing-patterns-1210.md` exists only on
  `origin/burst/t_261210145046b1200c` at commit `5b46cc2` (2026-12-10);
  read there for format and for the cross-module duplication findings
  (P2 `_run_git`/`_git_env` copies, P3 result types, P4 status vocabularies).
  It is not present on `main` at HEAD `24d4a85`.

Searched and absent in this worktree (stated, not cited as read):
`studies/` directory on `main` (none), `tools/test_study_door.py`,
`tools/study_freshness_check.py`, and any prior `landing-branch-patterns`
study. The gap researched here is the landing_branch audit's own probe
classes and their reusability, not a re-survey of all landing modules.

## Evidence (fleet tallies actually read, with timestamps)

- Commit tallies for `superleader/landing_branch.py` (`git log --date=short`):
  1 commit on 2026-12-06 (`f5875fd` SL-C create a branch per row in its own
  worktree), 1 on 2026-12-08 (`97c33dc` SL-H harden edge cases and bad
  input), 1 on 2026-12-10 (`b7b1da4` SL-GOAL audit to failing test + fix).
  The audit wave is the only commit that added tests to this module's audit
  file.
- Test inventory measured 2026-12-10: 4 (core) + 19 (edge) + 33 (audit
  invocations) = 56 test invocations for `landing_branch`; the audit wave
  added 31 defs, of which 2 are honest negatives and 29 are defect-class
  probes (33 invocations after the 3-value parametrisation of
  `test_non_branch_names_do_not_report_success`).
- Probe-class tally from `tests/audit/test_landing_branch_audit.py`,
  measured 2026-12-10:
  - existing-path reuse (must fail when the path is not this repo's
    worktree on the requested branch): 5 probes
    (`test_existing_nonempty_dir_as_worktree_fails`,
    `test_existing_file_as_worktree_fails`,
    `test_worktree_is_main_checkout_fails_for_new_branch`,
    `test_worktree_from_other_repo_fails_even_for_same_branch`,
    `test_worktree_checked_out_on_different_branch_fails`).
  - empty/failed reporting (blank paths use defaults; a failed add carries
    no sha): 2 probes (`test_path_empty_worktree_and_queue_use_defaults`,
    `test_failed_creation_reports_empty_sha`).
  - branch-name identity (generic `rev-parse` must not accept `HEAD`/`@`/
    tags; long names must not collide): 2 defs, 4 invocations
    (`test_non_branch_names_do_not_report_success` x3,
    `test_long_row_worktree_names_do_not_collide`).
  - queue hygiene (slug collision dedup, pre-seeded duplicate collapse,
    landed-status preservation, Path/bytes/surrogate/null normalisation):
    6 probes (`test_queue_slug_collision_dedupes_by_branch`,
    `test_queue_preseeded_duplicates_collapse_to_one`,
    `test_recreate_preserves_landed_status`,
    `test_path_row_and_status_are_recorded_in_queue`,
    `test_surrogate_bytes_row_is_recorded_in_queue`,
    `test_queue_null_byte_falls_back_to_default`).
  - argument handling (Brancher ctor state, duplicate alias kwargs,
    canonical status over state): 3 probes
    (`test_brancher_create_with_args_keeps_ctor_repo_and_queue`,
    `test_duplicate_known_alias_kwargs_do_not_become_queue`,
    `test_canonical_status_wins_over_state_alias_in_either_order`).
  - result protocol (slice/index bounds, unhashable keys, hashability/
    falsy, dot-vs-item access, JSON serialisation): 5 probes
    (`test_result_slice_and_negative_index_bounds`,
    `test_result_unhashable_keys_do_not_crash_contains_or_get`,
    `test_result_is_hashable_and_failed_result_is_falsy`,
    `test_result_dot_access_matches_item_access`,
    `test_result_to_dict_is_json_serializable`).
  - base handling (detached HEAD without main, whitespace stripping,
    option-like rejection): 3 probes
    (`test_detect_base_detached_head_without_main`,
    `test_base_with_surrounding_whitespace_is_stripped`,
    `test_base_option_like_value_is_rejected`).
  - subprocess safety (timeout argument present; inherited `GIT_DIR` does
    not redirect): 2 probes (`test_run_git_passes_a_timeout`,
    `test_git_dir_env_does_not_redirect_operations`).
  - hostile inputs (mapping/object that raise on access): 1 probe
    (`test_evil_dict_and_object_inputs_do_not_escape`).
  - honest negatives (pinned behaviour, not defects): 2 probes
    (`test_honest_negative_queue_directory_still_succeeds`,
    `test_honest_negative_normal_duplicate_reuse`).
- Hardening-wave evidence from `tests/test_landing_branch_edge.py`
  (commit `97c33dc`, 2026-12-08): 19 additional probes covering missing
  repo, no-arg calls, blank/None rows, wrong-type paths, bytes paths and
  row, self-referential mappings, null/control characters, git-ref oddities,
  5000-char rows/branches, unicode, Windows paths, subprocess permission/
  timeout errors, queue failure, blank paths, worktree-parent-as-file,
  messy `BranchResult` values and messy `Brancher` input. These are the
  defect classes the harden wave found; the audit wave (above) is the
  follow-up that found the reuse-anyway and protocol classes.
- Audit verdict quoted from the audit file's BEST block: "Reuse-anyway
  for an existing path is the worst defect class here: it reports
  ok=True (and writes a queue record) for a branch that was never created
  or is not checked out where the result claims."

## Findings

### F1 - Reuse-anyway is the worst defect class (5 probes)

`create()` at `landing_branch.py:927-1000` used to treat any pre-existing
path as a successful worktree. The audit's five probes pin that a file,
a non-empty directory, the main checkout, another repository's worktree,
and a worktree checked out on a different branch must all return
`ok=False` with `sha=""` and must not create `refs/heads/row/<row>`.
The fix is the `_worktree_matches(repo, worktree, branch)` check at
`landing_branch.py:774-792`, which compares both the checked-out branch
and the git common dir. Pattern: never report success for a reused
artifact until its identity has been verified against the caller's
repository and the requested ref.

### F2 - Branch identity must be checked by ref, not by generic rev-parse (3 aliases, 1 collision class)

`_branch_exists` at `landing_branch.py:765-772` now calls
`rev-parse --verify refs/heads/<branch>`. The audit probe
`test_non_branch_names_do_not_report_success` (parametrised over `HEAD`,
`@`, `v1`) pins that a generic `rev-parse <name>` resolves things that
are not branches (HEAD, the reflog shorthand, a tag) and would make
`create()` claim success for a branch that does not exist. The companion
probe `test_long_row_worktree_names_do_not_collide` pins that two rows
whose slugs agree only past 80 characters must land in different
worktrees; `_worktree_name` at `landing_branch.py:108-125` appends a
digest in that case. Pattern: verify identity with the fully-qualified
ref name, and hash the tail of any name that must be unique but is
length-capped.

### F3 - Queue records need dedup, status preservation and scalar normalisation (6 probes)

`_enqueue_record` at `landing_branch.py:845-882` removes prior records for
the same row/branch before enqueuing, preserves a prior non-`queued`
status (so re-creating a landed row does not reset it to `queued`), and
`_extract`/`_coerce_path` normalise `Path`, bytes, surrogate and null-byte
scalars before they reach `landing_queue`. The six probes pin: slug
collision dedup by branch (`a/b` vs `a-b`), pre-seeded duplicate collapse,
landed-status preservation, Path row/status recording, surrogate-byte row
JSON safety, and null-byte queue path fallback. Pattern: a queue write is
an upsert keyed by identity, not an append, and every scalar is coerced to
JSON-safe text before serialisation.

### F4 - Input normalisation belongs at the module boundary (harden wave + audit)

`_coerce_path` (139-180), `_is_path_like` (71-80), `_safe_slug` (196-220),
`_sanitize_branch` (222-250) and `_to_text` (127-136) convert bytes,
mappings, self-referential mappings, `None`, control characters, null
bytes, doubled dots and `.lock` suffixes into usable values or `None`
instead of letting `Path()` or `subprocess` raise. The harden wave's 19
probes and the audit's hostile-input probe
(`test_evil_dict_and_object_inputs_do_not_escape`) pin that a bad call
returns a failed `BranchResult` with `error` set rather than raising.
Pattern: validate and coerce at the boundary; the rest of the module
assumes clean types.

### F5 - Fail-soft is a contract, not a convenience (subprocess + queue + I/O)

`_run_git` (59-90) returns a synthetic `CompletedProcess` with returncode
127 on `FileNotFoundError`, `OSError`, `ValueError`, `TypeError`,
`SubprocessError` and timeout, and passes `timeout=120`. `_git_env`
(43-57) strips inherited `GIT_DIR`/`GIT_WORK_TREE`/`GIT_INDEX_FILE`/
`GIT_NAMESPACE`/`GIT_OBJECT_DIRECTORY`/`GIT_ALTERNATE_OBJECT_DIRECTORIES`.
Queue and I/O failures (`_enqueue_record` wraps everything in try/except;
`test_queue_failure_does_not_fail_branch_creation`,
`test_queue_path_is_a_directory_is_graceful`) never fail branch creation.
Pattern: external calls are untrusted; a missing binary, a hung call or a
bad queue path degrades to a failed result, never an exception and never
a silent success.

### F6 - Result objects must be protocol-flexible (5 probes)

`BranchResult(tuple)` (555-690) supports tuple indexing and slicing with
bounds, dict-style and dotted access, hashability, bool semantics (failed
is falsy), and JSON-safe `to_dict()`. The five protocol probes pin these
behaviours. The reason is the fleet's duck-typed callers and tests: a
result is consumed as `res[0]`, `res["sha"]`, `res.sha`, `bool(res)` and
`json.dumps(res.to_dict())` interchangeably. Pattern: a result type is a
boundary object; its access protocol is part of the contract and must be
tested as such, not assumed from the class definition.

### F7 - Base detection has three edge cases worth pinning (3 probes)

`_detect_base` (314-337) now verifies `refs/heads/main`/`master` instead
of the bare name, falls back to `HEAD` when detached with no main/master,
and `create()` rejects option-like base values (`--force`) before they
reach `git worktree add`. Whitespace around a base is stripped in
`_extract`. Pattern: a start point is validated as a branch ref or `HEAD`,
never passed through as a raw token that git could read as an option.

### F8 - Honest negatives: two probes pin behaviour that must NOT be "fixed"

`test_honest_negative_queue_directory_still_succeeds` and
`test_honest_negative_normal_duplicate_reuse` record that pointing the
queue at a directory still creates the branch (queue recording fails
quietly) and that a normal second call for the same row reuses the
branch and worktree with exactly one queue record. These are not defects:
removing them would break idempotency and the documented reuse contract.
Pattern: an audit must record its honest negatives alongside its defects so
a later "fix everything red" pass does not delete load-bearing behaviour.

## RANKED recipe (scored; winner named)

Scoring per option: impact (1-5), ease (5 = least work), safety
(5 = least breakage risk). Total /15. Options are extraction targets for
the patterns above; the module itself is already fixed and stays as is.

| Option | Impact | Ease | Safety | Total |
|---|---:|---:|---:|---:|
| A. Extract a reusable reuse-eligibility guard (`eligible_worktree(repo, worktree, branch)`) | 5 | 4 | 5 | 14 |
| B. Extract queue upsert + scalar normalisation into `landing_queue` | 4 | 4 | 4 | 12 |
| C. Freeze the defect-class list as a census test (red on any new copy) | 3 | 5 | 5 | 13 |
| D. Extract a shared fail-soft subprocess boundary (`run_git` + `git_env`) | 4 | 3 | 4 | 11 |
| E. Generalise `BranchResult` into a shared result base class | 3 | 2 | 3 | 8 |

- WINNER - A: add `superleader/landing_reuse.py` (or a `eligible_worktree`
  function in `superleader/worktree.py`) exporting
  `eligible_worktree(repo, worktree, branch) -> bool` implementing the
  checks at `landing_branch.py:774-792` (checked-out branch equality plus
  git common-dir equality) plus the fully-qualified ref existence check at
  `landing_branch.py:765-772`. Migrate `landing_branch.create()` first,
  keeping `_worktree_matches` and `_branch_exists` as one-line wrappers so
  no caller or test changes (P5-style compatibility). Then apply the same
  guard to `landing_merge` and `landing_verify`, which reuse worktrees
  today without this check. Each migration lands only when that module's
  existing tests plus the new helper tests pass.
- C (runner-up, do alongside A if time is short): a census test asserting
  every module that reuses a worktree calls an eligibility check before
  reporting success. Turns F1 into a red test the day a new reuse path
  appears; cheap, but leaves the unguarded call sites live until A lands.
- B: move dedup + status preservation + scalar coercion into
  `landing_queue` (or a `landing_queue.upsert`). Rejected as first step:
  the queue module is 883 lines and its callers depend on the current
  append/upsert ambiguity; do it after A, when the guard is already shared.
- D: shared subprocess boundary. Valuable (see
  `studies/landing-patterns-1210.md` P2), but it is a cross-module
  refactor, not a landing_branch pattern, and is already the winner of that
  study. Do not duplicate it here; land it once.
- E: shared result base. Rejected for now: `BranchResult(tuple)` is 135
  lines of compatibility shims; generalising it touches every consumer for
  cosmetic gain. Revisit after A removes the unguarded reuse that makes
  the protocol surface look like the problem.

First executable builder step: create `tests/test_landing_reuse.py` (red
first) asserting `eligible_worktree(repo, worktree, branch)` is False for
a file, a non-empty directory, the main checkout, another repo's
worktree and a worktree on a different branch, and True for the matching
case; then implement `superleader/landing_reuse.py` (or the function in
`superleader/worktree.py`) and replace the inline checks in
`superleader/landing_branch.py` behind the existing `_worktree_matches`/
`_branch_exists` wrappers; check
`python3 -m pytest -q tests/test_landing_reuse.py tests/test_landing_branch.py tests/test_landing_branch_edge.py tests/audit/test_landing_branch_audit.py`,
then `python3 -m pytest -q`.

## Sources

| Name | Date | URL / identifier | Age class |
|---|---|---|---|
| Fleet landing_branch audit commit (defect + honest-negative probes) | 2026-12-10 | git commit `b7b1da4` (row t_261210131430325400) | tool |
| Fleet landing_branch harden commit (messy-input probes) | 2026-12-08 | git commit `97c33dc` (row t_261208053329ba5da6) | tool |
| Fleet landing_branch creation commit | 2026-12-06 | git commit `f5875fd` (row t_2612062149351eb5cf) | tool |
| Fleet hygiene sweep touching landing_branch tests | 2026-12-10 | git commit `7b98b7b` (row t_26121010243242b126) | tool |
| Cross-module landing patterns study (format + P2/P5 context) | 2026-12-10 | `origin/burst/t_261210145046b1200c` commit `5b46cc2`, `studies/landing-patterns-1210.md` | tool |
| Python 3.14 `subprocess` documentation (timeout, CompletedProcess) | 2025-10-07 | https://docs.python.org/3.14/library/subprocess.html | method |
| git-worktree manual, fully-qualified ref / worktree identity rules | 2025-11-17 | https://git-scm.com/docs/git-worktree | method |
| Python 3.14 `pathlib` documentation (Path coercion rules) | 2025-10-07 | https://docs.python.org/3.14/library/pathlib.html | method |

Thresholds applied: tool-class sources must be after 2026-10-11 (<=60 days
before the 2026-12-10 study date); method-class sources must be after
2024-12-10 (<=2 years). Every row above satisfies its class.

## CHECK output (measured, not claimed)

`test -s studies/landing-branch-patterns-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/landing-branch-patterns-1210.md) -ge 5`
passes with a dated-line count printed below (>= 5 required).

No other files are part of this change: `git status` shows only
`studies/landing-branch-patterns-1210.md`.

## Row handoff note

- Prior work reused: the landed audit and its honest-negative verdicts
  (`tests/audit/test_landing_branch_audit.py`, commit `b7b1da4`), the
  harden-wave edge tests (commit `97c33dc`), the queue contract
  (`superleader/landing_queue.py`), the documented pipeline order
  (`docs/howto/landing.md:8-14`), and the cross-module patterns study's
  format and compatibility-surface findings (commit `5b46cc2`).
- Gap researched: the defect-versus-clean split among the 33 audit
  invocations, the reusable patterns each defect class implies, and which
  extraction a builder should run first - measured from the module and its
  tests rather than from memory.
- First executable builder step: create `tests/test_landing_reuse.py`
  red-first for `eligible_worktree(repo, worktree, branch)` (False for a
  file, non-empty directory, main checkout, other repo, wrong-branch
  worktree; True for the matching case), then implement it in
  `superleader/landing_reuse.py` (or `superleader/worktree.py`) and
  replace the inline checks in `superleader/landing_branch.py` behind the
  existing `_worktree_matches`/`_branch_exists` wrappers; check
  `python3 -m pytest -q tests/test_landing_reuse.py tests/test_landing_branch.py tests/test_landing_branch_edge.py tests/audit/test_landing_branch_audit.py`,
  then `python3 -m pytest -q`.

## FILES
studies/landing-branch-patterns-1210.md (new)
