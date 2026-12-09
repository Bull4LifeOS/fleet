INTENT: delete git branches that have merged into main after their worktrees are removed so stale row branches do not accumulate in the repository
OPEN: worktree_prune removes merged worktrees but leaves the underlying branches; no branch_prune module exists
DONE WHEN:
- tests/test_branch_prune.py passes
- merged branches are deleted and unmerged branches are kept
FILES: superleader/branch_prune.py (new), tests/test_branch_prune.py (new)
CHECK: python3 -m pytest tests/test_branch_prune.py -q
