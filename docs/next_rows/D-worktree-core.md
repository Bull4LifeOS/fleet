# Worktrees: create, list and remove safely

INTENT: Add superleader/worktree.py to create, list and remove per-row git worktrees safely using only the standard library subprocess module, never following a link outside the repository tree, so landing and cleanup agents get isolated branches without escaping the tree.

OPEN ROWS: area C landing queue depends on this module; clean.py already exists for later cleanup rows.

DONE WHEN:
- tests/test_worktree.py passes
- create refuses a path outside the repository root
- remove refuses a symlinked worktree path
- list parses `git worktree list --porcelain`

FILES: superleader/worktree.py (new), tests/test_worktree.py (new)

CHECK: `python3 -m pytest -q tests/test_worktree.py`
