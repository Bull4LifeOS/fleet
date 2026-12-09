# Harden superleader/worktree_status.py: edge cases and bad input

## INTENT
Harden superleader/worktree_status.py scan and status against missing roots, symlinked paths, and wrong-typed arguments so a fleet status scan reports errors per worktree instead of aborting.

## OPEN ROWS
superleader/worktree_status.py already implements the scan; tests/test_worktree_status.py covers the happy path; no edge tests exist yet. Changes only worktree_status.py and adds tests/test_worktree_status_edge.py.

## DONE WHEN
- scan returns an empty list for a missing root
- symlinked and out-of-tree paths are skipped safely
- wrong-typed arguments do not raise
- python3 -m pytest -q tests/test_worktree_status_edge.py tests/test_worktree_status.py passes

## FILES
- superleader/worktree_status.py (changed)
- tests/test_worktree_status_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_worktree_status_edge.py tests/test_worktree_status.py`