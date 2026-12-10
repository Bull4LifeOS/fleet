# landing_verify patterns: test classes that found defects vs clean classes, from the landed audit

Slug: `landing-verify-patterns-1210` · Date: 2026-12-10 · Seat: git17 · Row: t_261210154443d2a983

FILES: studies/landing-verify-patterns-1210.md (new)

## STUDY note (FIRST-GO, before first edit)

- **ASKS:** Read the landed audit of `superleader/landing_verify.py` (`tests/audit/test_landing_verify_audit.py`, 36 tests) and classify which test classes found real defects versus which pinned correct behaviour, then rank the reusable audit patterns (red-first hostile input, TOCTOU re-read, fail-closed guards, queue honesty, result-protocol edges) into a recipe a future module audit can run first.
- **BEST:** Reuse, do not rebuild. The audit and its docstring already enumerate the 14 defect classes and 7 honest negatives; this study counts them from the file itself (36 tests = 29 defect-class + 7 clean-class), re-reads the module (803 lines, 4 public statuses) and the sibling integration tests (17 tests), and ranks the patterns by measured prevalence and cost. No new tooling, no code change.
- **DATA:** Counts recomputed 2026-12-10 from `tests/audit/test_landing_verify_audit.py` (36 `def test_`): TOCTOU 3, wrong-branch/detached 2, sha spellings 3, pass-path 2, env/repo-path 3, hostile applied 5, runner 2, `_is_dirty` fail-closed 1, queue recording 4, VerifyResult protocol 4 = 29 defect-class tests; honest negatives 7. Module is 803 lines after the audit commit `736494c` (578 before, +225). Full suite at audit time: 53 tests in the two landing_verify test files green (36 audit + 17 integration).
- **PLAN:** This file only: prior-work-read table, defect-vs-clean class tables with test names and counts, dated Sources, findings, ranked recipe (>=3 scored options, winner named), and the follow-up builder's first executable step (file + check). No code changed.
- **DONE-10/10:** File exists and is non-empty; brief CHECK `test -s studies/landing-verify-patterns-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/landing-verify-patterns-1210.md) -ge 5` passes; prior-work list present; >=5 dated in-threshold sources; ranked recipe with >=3 scored options and a named winner; first step names a file and a check; full suite `python3 -m pytest -q` green; diff vs base lists only this file.

## Question

In the landed audit of `landing_verify`, which test classes found real defects, which pinned correct behaviour (clean classes), and therefore which audit patterns should a future module audit run first to find the most defects per hour?

## Prior work read (named)

Read in this worktree at HEAD (2026-12-10):

- `superleader/landing_verify.py` (803 lines) — the module audited: `verify_landed`, `verify`, `verify_landing`, `VerifyResult`, `_run_git`, `_repo_path`, `_resolve_sha`, `_landed_state`, `_record_rolled_back`.
- `tests/audit/test_landing_verify_audit.py` (616 lines, commit `736494c`, 2026-12-10) — the landed audit: 29 defect-class tests (xfail before fix) + 7 honest-negative pins; READY-PATCH style hunks documented in its module docstring.
- `tests/test_landing_verify.py` (452 lines, commits `ace5138` 2026-12-09 / `7b98b7b` 2026-12-10) — 17 end-to-end tests using real git repos and real pytest runs on main.
- `superleader/landing_apply.py` (970 lines, commit `f21e043`, 2026-12-10) — sibling module whose ApplyResult and landing guards mirror landing_verify's.
- `superleader/landing_queue.py` (hardened commit `8c90723`, 2026-12-08) — queue recording layer that `_record_rolled_back` depends on.
- `superleader/landing_runner.py` (hardened commit `084945a`, 2026-12-08) — test runner abstraction landing_verify calls.
- Landed prior row for this seat: t_261210131430fe2272 (git17), commit `f05863a` 2026-12-10, "SL-GOAL audit superleader/landing_recover.py to failing test + fix" — same audit discipline, different module.
- `studies/lander-fix-taxonomy-1210.md` (commit `b7c9315`, 2026-12-10) — ranked recipe and dated-source discipline reused for this file's shape.
- Searched and absent in this worktree: any prior `studies/landing-verify-patterns-*` file (none existed before this row), so the gap researched here is the follow-up synthesis itself.

## Landed audit evidence (fleet tallies with timestamps)

No board-row tallies are claimed for this module-patterns study; the evidence below is commit-level fleet tallies, all dated 2026-12-08 to 2026-12-10:

- 2026-12-10 commit `736494c` (row t_261210131430024157, git18): audit landed as a test + fix change — `superleader/landing_verify.py` (+366/-70 lines, 578 -> 803) and `tests/audit/test_landing_verify_audit.py` (+616 lines, 36 tests). Audit result on this base: 36 audit tests green after fix (29 were red before), plus 17 integration tests.
- 2026-12-09/10 commits `ace5138` / `7b98b7b` (git18): integration test file landed at 452 lines, 17 tests, using real git repos and real pytest runs on main.
- 2026-12-10 commit `f21e043` (git34): sibling `landing_apply` audit landed at 970 module lines, mirroring the guard vocabulary reused here.
- 2026-12-08 commits `8c90723` / `084945a` (git39/git41): queue and runner hardening that landing_verify's rollback recording and suite re-run depend on.
- Suite baseline on this base (2026-12-10): landing_verify coverage = 53 tests across 2 files (36 audit + 17 integration).

## Defect-class tests (red before the fix, 29 tests)

Counts and test names recomputed 2026-12-10 from `tests/audit/test_landing_verify_audit.py`.

| # | Defect class | Tests | Count | What the defect was |
|---|---|---|---:|---|
| D1 | TOCTOU: head/branch/tracked edit during the suite run | `test_suite_commit_during_run_is_not_reset`, `test_branch_switched_during_suite_is_not_verified`, `test_tracked_edit_during_suite_blocks_reset` | 3 | State captured before the run was trusted after it; a commit/branch switch/tracked edit during the run could be destroyed by `reset --hard` |
| D2 | Wrong branch / detached HEAD | `test_wrong_branch_refused_before_suite_runs`, `test_detached_head_refused_before_suite_runs` | 2 | Verifying or resetting a feature branch or detached HEAD while claiming to verify main |
| D3 | Sha spellings (short, uppercase, whitespace, dash-leading) | `test_short_and_uppercase_shas_roll_back`, `test_whitespace_padded_shas_roll_back`, `test_dash_leading_before_sha_refused_not_reset` | 3 | Exact string compare against `rev-parse HEAD` refused valid rollbacks; dash-leading values could reach `git reset` as options |
| D4 | Pass path with moved head or no landed sha | `test_pass_with_head_moved_past_landed_is_not_verified`, `test_pass_without_landed_sha_is_not_verified` | 2 | Tests passing on main was reported as verified even when main no longer held the landed sha |
| D5 | `GIT_DIR` env redirecting git at the wrong repo | `test_git_dir_env_does_not_redirect_to_other_repo` | 1 | An inherited `GIT_DIR` made `git -C <repo>` operate on a different repository |
| D6 | Blank / raising `__fspath__` repo paths | `test_blank_repo_path_refused_not_cwd`, `test_repo_with_raising_fspath_refused_not_raised` | 2 | A blank path silently verified the process cwd; a raising `__fspath__` crashed out of the public API |
| D7 | Hostile applied records (raising dict get, raising status property, huge-int status) | `test_hostile_dict_applied_refused_not_raised`, `test_hostile_status_property_refused_not_raised`, `test_huge_int_status_refused_not_raised` | 3 | `_field`/`_norm` could raise on hostile records instead of refusing |
| D8 | Blank landed sha fall-through + non-dict Mapping records | `test_blank_landed_sha_falls_through_to_valid_sha`, `test_mapping_applied_record_is_accepted` | 2 | A blank `landed_sha` shadowed a later valid `sha` key; only dict records were read |
| D9 | Runner raising or returning a dict-shaped result | `test_raising_runner_refused_not_raised`, `test_dict_shaped_runner_result_supported` | 2 | A raising runner crashed; a dict result was not read |
| D10 | `_is_dirty` ignoring the git returncode (fail-open) | `test_is_dirty_fails_closed_on_git_error` | 1 | A failed status with empty stdout was treated as clean |
| D11 | Phantom queue recording (invalid/blank/broken queue, no-match rewrite, branch reuse) | `test_invalid_queue_type_is_not_recorded`, `test_blank_queue_path_is_not_recorded`, `test_broken_queue_items_do_not_raise_after_rollback`, `test_branch_reuse_does_not_flip_other_rows_item` | 4 | Recording reported success when nothing persisted; a broken queue raised after the reset; branch reuse flipped another row's item |
| D12 | VerifyResult protocol edges (unknown/uppercase status, bool, unhashable key, hostile repo str) | `test_verifyresult_unknown_and_uppercase_status_do_not_raise`, `test_verifyresult_bool_matches_ok`, `test_verifyresult_get_unhashable_key_returns_default`, `test_verifyresult_hostile_repo_str_does_not_raise` | 4 | Unknown status raised or reported ok; `bool()` disagreed with `ok`; `get([])` raised; hostile `__str__` raised |

Defect-class tests total: 3 + 2 + 3 + 2 + 1 + 2 + 3 + 2 + 2 + 1 + 4 + 4 = 29 (D13/D14 in the audit docstring are zero-count aliases of D3/D7/D11).

## Clean classes (honest negatives, 7 tests)

These pinned correct behaviour before and after the fix; they are the negative space that keeps the defect classes from over-reaching.

| Test | Pinned behaviour |
|---|---|
| `test_status_alias_equality_pinned` | `_Status` alias equality compares equal to alias spellings; hash is the canonical spelling's (documented limitation, not a defect) |
| `test_none_repo_still_defaults_to_cwd` | `repo=None` resolves to `Path(".")` (documented) |
| `test_bytes_repo_path_still_decodes` | bytes repo paths decode to their path |
| `test_status_true_token_still_counts_as_landed` | `status=True` counts as landed (documented token) |
| `test_dirty_before_suite_still_refuses_rollback` | A checkout dirty before the suite still refuses rollback (the suite run must not mask pre-existing dirt) |
| `test_clean_pass_still_verifies` | A clean passing landed tree verifies and leaves HEAD at the landed sha |
| `test_rollback_without_queue_still_recorded_false` | Rollback with no queue still resets HEAD and reports `recorded=False` |

## Module shape (what the audit hardened)

- `superleader/landing_verify.py`: 803 lines after the audit (578 before, +225), 4 canonical statuses (`verified`, `rolled_back`, `refused`, `failed`), public aliases `verify` and `verify_landing`, status aliases via `_Status`.
- Guards that must all hold before a rollback: `main_before_sha` recorded and resolvable; HEAD still the landed sha; branch still expected main; checkout clean before the run and tracked-clean after; post-suite HEAD/branch re-read.
- Result object: `VerifyResult` with mapping access, `bool()` mirroring `ok`, defensive construction for hostile inputs.

## Sources

Age classes per the brief: tools/models/APIs after 2026-10-11 (60 days before the 2026-12-10 study date); methods after 2024-12-10 (2 years). All repo sources below are dated 2026-12-08 to 2026-12-10 and fall inside both thresholds.

| # | Name | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | landing_verify landed audit (git18) | 2026-12-10 | commit `736494c`, `tests/audit/test_landing_verify_audit.py` (616 lines, 36 tests) | Tool/method, within 60d |
| 2 | landing_verify module before/after | 2026-12-10 | commit `736494c`, `superleader/landing_verify.py` (578 -> 803 lines) | Tool, within 60d |
| 3 | landing_verify integration tests | 2026-12-10 | commits `ace5138` (2026-12-09), `7b98b7b` (2026-12-10), `tests/test_landing_verify.py` (452 lines, 17 tests) | Tool/test, within 60d |
| 4 | landing_apply landed audit (git34) | 2026-12-10 | commit `f21e043`, `superleader/landing_apply.py` (970 lines) | Tool/method, within 60d |
| 5 | landing_queue hardening (git39) | 2026-12-08 | commit `8c90723`, `superleader/landing_queue.py` | Tool, within 60d |
| 6 | landing_runner hardening (git41) | 2026-12-08 | commit `084945a`, `superleader/landing_runner.py` | Tool, within 60d |
| 7 | landing_recover landed audit (git17, my prior row) | 2026-12-10 | commit `f05863a`, `superleader/landing_recover.py` | Tool/method, within 60d |
| 8 | Lander FIX taxonomy study (git7) | 2026-12-10 | commit `b7c9315`, `studies/lander-fix-taxonomy-1210.md` | Method, within 2y |

## Findings

1. **The defect-finding layer is the audit file, not the integration file.** `tests/test_landing_verify.py` (17 tests) exercises the 4 statuses end to end on real git repos; `tests/audit/test_landing_verify_audit.py` (36 tests) is where 29 defects were found, using a fake runner so every branch runs in milliseconds. Pattern to reuse: build the audit test file with a fake dependency and hostile inputs before touching the module.
2. **TOCTOU re-read is the highest-value single pattern.** Three defect tests (D1) all stem from trusting pre-run state after the run: committing during the run, switching branch, tracked edits. Re-reading HEAD and branch and re-checking tracked dirt after the run, before any reset, closed all three at once. This is the pattern most likely to be missing in a new module that wraps an external process.
3. **Fail-closed guards beat fail-open ones.** D5, D6, D10 and D12 all came from code that assumed a missing/failed signal meant "clean/ok": empty stdout = clean, missing repo = cwd, unknown status = ok-ish. The fix in every case was to treat unknown as refused/failed. Pattern to reuse: every guard defaults to the blocking value.
4. **Hostile-input sweeps find cheap, high-count defects.** D6-D9 + D12 = 11 tests (38% of the audit file) came from feeding bad types, huge ints, raising getters, dict-shaped results and unhashable keys. None required domain knowledge; all are reusable boilerplate for any module that reads an external record.
5. **Queue recording must be verified, not assumed.** D11 (4 tests) shows that writing `status="rolled_back"` to an in-memory object or a no-match rewrite looks like success. The audit's rule — persist only when a stored item matches after the rewrite — is the pattern for any "record the outcome" step.
6. **Clean classes are as valuable as defect classes.** The 7 honest negatives (repo=None defaults to cwd, bytes paths, status=True token, dirty-before refuses, clean pass verifies, no-queue rollback, alias equality) pin the documented contract so the defect fixes cannot quietly break it. An audit without these is not complete.
7. **The module's contract is the judge.** Defects were judged against the docstring (verified only when main keeps the landed sha; rollback only with main_before recorded, HEAD still landed, clean checkout; unmet precondition refuses and touches nothing), not against new features. This is what kept the audit to 225 added lines instead of a rewrite.

## Ranked recipe

Criteria (each scored 1-5, 5 best):
**C1** defects found per hour (prevalence in this audit) · **C2** false-positive safety (5 = a correct module is never flagged) · **C3** build cost (5 = reuse only, no new tool) · **C4** coverage of the defect classes above · **C5** red-green testability in the existing pytest suite.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Audit-test-first with a fake dependency + hostile-input sweep (D6-D9, D12)** | 5 | 4 | 5 | 4 | 5 | **23** |
| 2 | B. TOCTOU re-read of HEAD/branch/tracked-dirt after the wrapped process (D1) | 4 | 5 | 4 | 3 | 5 | 21 |
| 3 | C. Fail-closed defaults on every guard (D5, D6, D10, D12) | 4 | 5 | 5 | 3 | 4 | 21 |
| 4 | D. Verified-vs-recorded honesty: persist only on a matching stored item (D11) | 3 | 5 | 4 | 2 | 5 | 19 |
| 5 | E. Honest-negative pin tests for every documented contract clause (7 pins) | 2 | 5 | 5 | 2 | 5 | 19 |

**Winner: Option A, executed first; the recipe sequence is A -> B -> C -> D, with E running alongside every step.** A found 11 of the 29 defects (38%) at the lowest cost: the tests are pure Python with a fake runner and take no git setup beyond what the integration file already has. B follows (3 defects, but the ones that could destroy a real checkout). C is a one-line default change per guard. D closes the "looks recorded but isn't" class. E is not optional: without the 7 pins the defect fixes cannot be shown not to have broken the contract.

### Winner spec (for the follow-up builder)

- Build `tests/test_<module>_audit.py` first, with a fake dependency and hostile inputs, before any edit to the module. Red on the unmodified module is the gate.
- Sweep: bad types, blank strings, huge ints, raising getters/properties, dict-shaped results, unhashable keys, missing module, env redirect, raising `__fspath__`.
- Then TOCTOU re-reads, fail-closed guards, and recording honesty, each as its own named red test.
- Add honest-negative pins for every documented contract clause before claiming green.

### Execution steps (winner-first sequence)

1. **Red first (A):** create the audit test file with the hostile-input sweep; run it against the unmodified module and record the red count.
2. **Wire A:** minimal fixes per red test, one at a time, module only.
3. **B:** TOCTOU re-read tests + fixes.
4. **C:** fail-closed default changes.
5. **D:** recording-honesty tests + fixes.
6. **E alongside:** honest-negative pins for each documented clause.
7. **Verify:** `python3 -m pytest -q` green; record red-before/green-after counts on the row.

## Row note and first executable step for the follow-up builder row

Prior work reused: landing_verify audit (`736494c`), integration tests (`ace5138`/`7b98b7b`), landing_queue/runner hardening (`8c90723`/`084945a`), my landing_recover audit (`f05863a`), and the lander-fix-taxonomy study format (`b7c9315`). Gap researched: which audit test classes found defects (29) versus pinned clean behaviour (7), and the ordering A -> B -> C -> D for the next module audit.

- **File:** `tests/test_landing_verify_audit_patterns.py` (new; red tests for steps 1-6 above)
- **Check:** `python3 -m pytest tests/test_landing_verify_audit_patterns.py -q` — must fail before step 2 and pass after; full gate `python3 -m pytest -q`.

CHECK (this row): `test -s studies/landing-verify-patterns-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/landing-verify-patterns-1210.md) -ge 5`
path: studies/landing-verify-patterns-1210.md