# Harden superleader/worktree_status.py: edge cases and bad input

## INTENT
Harden superleader/worktree_status.py scan() and status() against missing roots, symlinked paths, malformed porcelain output and wrong-typed arguments so status never raises on lead or builder input and returns a clear verdict instead.

## OPEN ROWS
superleader/worktree_status.py already implements status scanning; tests/test_worktree_status.py covers the happy path; no edge tests exist yet. Changes only worktree_status.py and adds tests/test_worktree_status_edge.py.

## DONE WHEN
- tests/test_worktree_status_edge.py passes
- scan returns an empty or error result rather than raising for None, missing and non-directory roots
- symlinked and escaped paths are not followed out of the root
- python3 -m pytest -q tests/test_worktree_status_edge.py tests/test_worktree_status.py passes

## FILES
- superleader/worktree_status.py (changed)
- tests/test_worktree_status_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_worktree_status_edge.py tests/test_worktree_status.py`