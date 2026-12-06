# Worktree status and dirty checks

INTENT: Add superleader/worktree_status.py reporting whether each worktree is clean or dirty using git status porcelain and clean.py, building on row 1's worktree module and skipping its import when absent.

OPEN ROWS: needs row 1 worktree.py; status rows may also use it; clean.py already exists.

DONE WHEN:
- tests/test_worktree_status.py passes
- dirty worktrees list their untracked files
- clean worktrees report ok true
- paths outside the root are rejected

FILES: superleader/worktree_status.py (new), tests/test_worktree_status.py (new)

CHECK: `python3 -m pytest -q tests/test_worktree_status.py`
