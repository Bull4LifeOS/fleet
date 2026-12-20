# I-branch-prune-retire.md: retire the unused merged-branch cleaner

## INTENT
Retire superleader/branch_prune.py (deletes local row branches already merged into main, only after the safe -d check). Nothing runs it: no burst/, study/ or .github/ caller, and its only kit importer is the guarded worktree import (branch_prune.py:33-36) which degrades to the porcelain path once worktree.py is gone. The live harness removes and re-adds worktrees with raw git in run_row (burst/supervisor.py:1170-1172) and never calls branch_prune; the measured gaps (47% of seat time left a commit, 41% went to no-change doors, a good turn's first write after a median 1560 s) are not a missing branch cleaner. The dropped H-worktree-cluster brief (round 91) planned to edit this file but never filed; the nine open H-worktree single-module rows name their own modules and tests, not branch_prune.py.

## OPEN ROWS
- H-worktree-cluster-retire (round 91, dropped at feed b4226cb0): planned an edit to branch_prune.py (removing the guarded worktree import) but never filed. This row supersedes that edit by deleting the module.
- The nine open H-worktree single-module rows (rounds 78/82/85) name their own modules and tests and do not name branch_prune.py.

## DONE WHEN
- superleader/branch_prune.py is deleted; `git grep -n branch_prune -- superleader` prints nothing.
- Deleted test: tests/test_branch_prune.py.
- tests/retired_modules.txt gains one line (superleader/branch_prune.py), union-merged.
- `python3 -m pytest -q tests/` passes whole.

## FILES
- superleader/branch_prune.py (deleted)
- tests/test_branch_prune.py (deleted)
- tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q tests/
