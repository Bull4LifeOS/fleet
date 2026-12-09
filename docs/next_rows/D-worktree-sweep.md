INTENT: sweep all per-row worktrees in one pass, removing only clean merged ones and reporting blocked dirty trees so a lead can clean up safely
OPEN ROWS: worktree_prune.py handles one worktree; worktree_status.py reports dirty state; no module sweeps every worktree; no worktree_sweep module exists
DONE WHEN:
- tests/test_worktree_sweep.py passes
- sweep never removes a dirty or unmerged worktree
FILES: superleader/worktree_sweep.py (new), tests/test_worktree_sweep.py (new)
CHECK: `python3 -m pytest tests/test_worktree_sweep.py -q`