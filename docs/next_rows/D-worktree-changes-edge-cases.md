# Harden superleader/worktree_changes.py: edge cases and bad input

## INTENT
Harden superleader/worktree_changes.py changes() against missing worktrees, malformed porcelain output, unicode paths and wrong-typed arguments so change detection never raises on lead or builder input and returns a clear result instead.

## OPEN ROWS
superleader/worktree_changes.py already implements change detection; tests/test_worktree_changes.py covers the happy path; no edge tests exist yet. Changes only worktree_changes.py and adds tests/test_worktree_changes_edge.py.

## DONE WHEN
- tests/test_worktree_changes_edge.py passes
- changes returns an empty or error result rather than raising for None, missing and non-directory worktrees
- malformed and unicode porcelain output does not crash
- python3 -m pytest -q tests/test_worktree_changes_edge.py tests/test_worktree_changes.py passes

## FILES
- superleader/worktree_changes.py (changed)
- tests/test_worktree_changes_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_worktree_changes_edge.py tests/test_worktree_changes.py`