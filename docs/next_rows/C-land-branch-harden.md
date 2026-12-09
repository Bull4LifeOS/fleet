## INTENT
Harden landing_branch tests so reuse, a missing queue, and an odd row id never create a wrong branch or tree.

## OPEN ROWS
landing_queue records the branch and worktree; worktree.create_worktree builds the on-disk tree for the row.

## DONE WHEN
- tests/test_landing_branch_harden.py (new) asserts re-running create reuses the existing branch and worktree.
- tests/test_landing_branch_harden.py (new) asserts an invalid row id raises before any git worktree add runs.
- `python3 -m pytest -q tests/test_landing_branch_harden.py` passes.

## FILES
- tests/test_landing_branch_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_landing_branch_harden.py
