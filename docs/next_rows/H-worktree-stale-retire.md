## INTENT
Retire superleader/worktree_stale.py: it reports the linked worktrees whose last commit is older than max_age_days (default 7) so the lead can hand idle per-row worktrees to the cleanup modules, and its only importer is superleader/worktree_sweep.py, the dead cleanup-report composition layer retired by H-worktree-sweep-retire this round. Nothing in burst/, study/ or .github/ calls it and no example runs it, so once worktree_sweep is gone it has no caller at all.

## OPEN ROWS
none touches worktree_stale.py's files except its own retire row. Its importer worktree_sweep.py is deleted by H-worktree-sweep-retire, which is built first; this row is built after it so no surviving file imports an already-deleted module. The mentions in tests/test_queue_manifest_maintenance.py, tests/test_validate_next_rows.py, docs/howto/worktrees.md, docs/research/sl-q9.md and the skills reference are text, not imports, and no test asserts this module exists.

## DONE WHEN
- Delete superleader/worktree_stale.py and every test file listed in FILES.
- Remove every import of worktree_stale inside superleader/ (its only importer, worktree_sweep.py, is deleted by H-worktree-sweep-retire) and the cli dispatch entry (none expected).
- `python3 -m pytest -q` passes with the full suite green, run once H-worktree-sweep-retire has landed.

## FILES
- superleader/worktree_stale.py
- tests/test_worktree_stale.py
- tests/test_worktree_stale_edge.py

## CHECK
python -m pytest -q