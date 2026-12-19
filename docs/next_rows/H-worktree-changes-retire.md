## INTENT
Retire superleader/worktree_changes.py: it reports the tracked changes in one worktree by state (staged, unstaged, untracked, deleted, renamed, conflicted) from git status --porcelain=v1, and its only importer is superleader/worktree_sweep.py, the dead cleanup-report composition layer retired by H-worktree-sweep-retire this round. Nothing in burst/, study/ or .github/ calls it and no example runs it, so once worktree_sweep is gone it has no caller at all.

## OPEN ROWS
none touches worktree_changes.py's files except its own retire row. Its importer worktree_sweep.py is deleted by H-worktree-sweep-retire, which is built first; this row is built after it so no surviving file imports an already-deleted module. worktree_status.py is imported here for inside_root and is NOT retired (examples/howto_worktrees.py uses it), so it stays.

## DONE WHEN
- Delete superleader/worktree_changes.py and every test file listed in FILES.
- Remove every import of worktree_changes inside superleader/ (its only importer, worktree_sweep.py, is deleted by H-worktree-sweep-retire) and the cli dispatch entry (none expected).
- `python3 -m pytest -q` passes with the full suite green, run once H-worktree-sweep-retire has landed.

## FILES
- superleader/worktree_changes.py
- tests/test_worktree_changes.py
- tests/test_worktree_changes_edge.py

## CHECK
python -m pytest -q