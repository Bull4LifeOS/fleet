## INTENT
Add hardening tests for worktree_prune so merged, dirty, locked and main-branch trees are each handled right.

## OPEN ROWS
worktree_prune.prune removes merged trees; landing_branch and branch_prune share the merge-base check it uses.

## DONE WHEN
- tests/test_worktree_prune_harden.py (new) asserts a clean merged tree is removed and an unmerged one is kept.
- tests/test_worktree_prune_harden.py (new) asserts a locked or dirty tree is kept and a dry run changes nothing.
- `python3 -m pytest -q tests/test_worktree_prune_harden.py` passes.

## FILES
- tests/test_worktree_prune_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_worktree_prune_harden.py
