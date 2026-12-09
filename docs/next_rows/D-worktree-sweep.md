INTENT: sweep stale worktrees in one call by combining stale detection, clean checks and prune so a lead can tidy all idle worktrees without wiring three modules
OPEN: worktree_stale reports old clean worktrees, worktree_clean applies clean.py checks, worktree_prune removes merged ones; no single sweep module exists
DONE WHEN:
- tests/test_worktree_sweep.py passes
- sweep returns removed paths and skips dirty or locked worktrees
FILES: superleader/worktree_sweep.py (new), tests/test_worktree_sweep.py (new)
CHECK: python3 -m pytest tests/test_worktree_sweep.py -q
