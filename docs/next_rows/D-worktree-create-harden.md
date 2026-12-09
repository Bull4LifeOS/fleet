## INTENT
Add hardening tests for worktree.create so a path escaping the tree or a symlink is refused before git runs.

## OPEN ROWS
worktree.create_worktree uses create and the landing branch builder calls it to make a tree per row.

## DONE WHEN
- tests/test_worktree_create_harden.py (new) asserts a target resolving outside the repo raises ValueError first.
- tests/test_worktree_create_harden.py (new) asserts a symlinked path and the repo root itself are both refused.
- `python3 -m pytest -q tests/test_worktree_create_harden.py` passes.

## FILES
- tests/test_worktree_create_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_worktree_create_harden.py
