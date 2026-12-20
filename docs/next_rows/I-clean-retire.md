# I-clean-retire.md: retire the dirty-tree verdict no live seat asks for

## INTENT
Retire superleader/clean.py, the single verdict on whether a git tree is dirty: it reads porcelain status output for untracked entries and a list of temporary files with their mtimes for stale ones, and combines the two into one verdict. Nothing live asks it. The census grep over burst/, study/ and .github/ names no caller, and its only four importers are kit modules the open H rows delete: superleader/worktree_changes.py:21, worktree_clean.py:11, worktree_prune.py:31 and worktree_status.py:20. The live harness does the whole worktree job with raw git instead: burst/supervisor.py:1185 removes the row worktree with `git worktree remove --force` and re-adds it fresh for every row, so no seat ever consults a dirty verdict before removing anything. None of the measured gaps (47 % of seat time left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) is a missing dirty-tree check, so this retires rather than wires.

## OPEN ROWS
- H-worktree-changes-retire, H-worktree-clean-retire, H-worktree-prune-retire and H-worktree-status-retire (fed 4d47ac7c and a523944c, open: all four worktree modules are on main) delete the four importers of this module. worktree_changes.py:21 imports clean with no fallback at all, so this row builds only after those four land. This row names none of their files.
- D-ledger-retire (fed dc5caee9, open) edits tests/test_paths.py and tests/test_review_8_14.py to drop ledger, and F-review-retire (fed 32535e18, open) deletes tests/test_review_8_14.py. Both shared files also import clean (test_paths.py:4, test_review_8_14.py:3) and hold its tests, so this row edits only the clean parts of each; the edits are line-disjoint from theirs and build after those two rows land.
- No open row names superleader/clean.py, tests/test_clean.py, tests/test_clean_edge.py or docs/howto/cleanup-verdict.md.

## DONE WHEN
- superleader/clean.py, tests/test_clean.py and tests/test_clean_edge.py are deleted, and docs/howto/cleanup-verdict.md is deleted with them: that page pins only clean and the four worktree modules, and no test file mentions it (`git grep -ln cleanup-verdict -- tests` prints nothing).
- No superleader/ file imports clean once the four H rows have landed: `git grep -n "import clean" -- superleader` prints nothing.
- tests/test_paths.py drops clean from its import line and removes test_clean_untracked_crlf_and_spaces; tests/test_review_8_14.py drops the clean import and its three clean tests, keeping every other assertion: `python3 -m pytest -q tests/test_paths.py tests/test_review_8_14.py` passes.
- tests/retired_modules.txt gains one line (superleader/clean.py), union-merged.
- `python3 -m pytest -q tests/` passes whole.
- The build commit carries `TEST-CHANGE-OK: retires clean` because tests/test_paths.py and tests/test_review_8_14.py are edited rather than deleted.

## FILES
- superleader/clean.py (deleted)
- tests/test_clean.py, tests/test_clean_edge.py (deleted)
- docs/howto/cleanup-verdict.md (deleted)
- tests/test_paths.py, tests/test_review_8_14.py (edited)
- tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q tests/
