INTENT: delete git branches that have been merged into main after their worktree is removed so stale row branches do not accumulate in the repository
OPEN ROWS: worktree_prune.py removes worktrees but leaves branches; git branch deletion is not wrapped anywhere; no branch_prune module exists
DONE WHEN:
- tests/test_branch_prune.py passes
- prune refuses to delete unmerged or current branch
FILES: superleader/branch_prune.py (new), tests/test_branch_prune.py (new)
CHECK: `python3 -m pytest tests/test_branch_prune.py -q`