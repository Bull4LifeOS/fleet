## INTENT
Harden worktree removal tests so a link or a path outside the tree is refused before git deletes anything.

## OPEN ROWS
worktree.remove_worktree is used by prune and cleanup; clean.verdict gates which trees may be removed.

## DONE WHEN
- tests/test_worktree_remove_harden.py (new) asserts a path through a symbolic link is refused with no deletion.
- tests/test_worktree_remove_harden.py (new) asserts the repository root itself is refused and never removed.
- `python3 -m pytest -q tests/test_worktree_remove_harden.py` passes.

## FILES
- tests/test_worktree_remove_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_worktree_remove_harden.py
