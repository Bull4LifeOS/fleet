# Harden superleader/worktree_changes.py: edge cases and bad input

## INTENT
Harden superleader/worktree_changes.py changes() against missing paths, non-git directories, and malformed porcelain output so a scan never raises and reports an empty or unknown change set instead.

## OPEN ROWS
superleader/worktree_changes.py already implements change detection; tests/test_worktree_changes.py covers the happy path; no edge tests exist yet. Changes only worktree_changes.py and adds tests/test_worktree_changes_edge.py.

## DONE WHEN
- changes returns an empty result for a missing or non-git worktree
- malformed porcelain lines are skipped without raising
- categorised counts stay non-negative on bad input
- python3 -m pytest -q tests/test_worktree_changes_edge.py tests/test_worktree_changes.py passes

## FILES
- superleader/worktree_changes.py (changed)
- tests/test_worktree_changes_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_worktree_changes_edge.py tests/test_worktree_changes.py`