# Worktree prune merged branches

INTENT: Add superleader/worktree_prune.py that removes worktrees whose branch is merged into main, using row 1 worktrees and row 2 cleanup guards, and skips imports that have not landed yet.

OPEN ROWS: needs row 1 (worktree.py) and row 2 (worktree_clean.py); works alone when either is missing via importorskip.

DONE WHEN:
- tests/test_worktree_prune.py passes
- merged worktrees are removed
- unmerged worktrees are kept
- links outside the root are never followed

FILES: superleader/worktree_prune.py (new), tests/test_worktree_prune.py (new)

CHECK: `python3 -m pytest -q tests/test_worktree_prune.py`
