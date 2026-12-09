## INTENT
Harden worktree_changes tests so every state is reported and an outside-tree path is refused cleanly.

## OPEN ROWS
worktree_changes.changes feeds cleanup; worktree_status.status also reports the dirty verdict for a tree.

## DONE WHEN
- tests/test_worktree_changes_harden.py (new) asserts staged, unstaged, untracked, deleted and conflicted are split.
- tests/test_worktree_changes_harden.py (new) asserts a path outside the repo root raises before git status runs.
- `python3 -m pytest -q tests/test_worktree_changes_harden.py` passes.

## FILES
- tests/test_worktree_changes_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_worktree_changes_harden.py
