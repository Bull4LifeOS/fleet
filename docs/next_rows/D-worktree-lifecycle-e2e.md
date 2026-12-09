## INTENT
Add an end-to-end test of the worktree lifecycle: create, list, status, repair, prune and safe removal.

## OPEN ROWS
worktree.py is the primitive; worktree_status, worktree_repair and worktree_prune build directly on it.

## DONE WHEN
- tests/test_worktree_lifecycle_e2e.py (new) creates a row worktree, lists it, then removes it after a clean merge.
- tests/test_worktree_lifecycle_e2e.py (new) asserts a linked ghost registration is repaired before any removal.
- `python3 -m pytest -q tests/test_worktree_lifecycle_e2e.py` passes.

## FILES
- tests/test_worktree_lifecycle_e2e.py (new)

## CHECK
python3 -m pytest -q tests/test_worktree_lifecycle_e2e.py
