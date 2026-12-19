## INTENT
Retire superleader/worktree_repair.py: it forgets git worktree registrations whose directory vanished (a crashed builder or an rm -rf'd worktree), running git worktree prune --expire now in apply mode and listing the ghosts in dry-run, and its only importer is superleader/worktree_sweep.py, the dead cleanup-report composition layer retired by H-worktree-sweep-retire this round. Nothing in burst/, study/ or .github/ calls it and no example runs it, so once worktree_sweep is gone it has no caller at all.

## OPEN ROWS
none touches worktree_repair.py's files except its own retire row. Its importer worktree_sweep.py is deleted by H-worktree-sweep-retire, which is built first; this row is built after it so no surviving file imports an already-deleted module. The regression-brief fixtures in tests/test_validate_next_rows.py and the study-note mentions are embedded text, not imports, and no test asserts this module exists.

## DONE WHEN
- Delete superleader/worktree_repair.py and every test file listed in FILES.
- Remove every import of worktree_repair inside superleader/ (its only importer, worktree_sweep.py, is deleted by H-worktree-sweep-retire) and the cli dispatch entry (none expected).
- `python3 -m pytest -q` passes with the full suite green, run once H-worktree-sweep-retire has landed.

## FILES
- superleader/worktree_repair.py
- tests/test_worktree_repair.py
- tests/test_worktree_repair_edge.py

## CHECK
python -m pytest -q