# Harden superleader/worktree_changes.py: malformed status and bad input

## INTENT
Harden superleader/worktree_changes.py against malformed git status output, missing paths, and wrong-typed inputs so change detection returns its normal result instead of raising, matching the edge coverage given to sibling worktree modules.

## OPEN ROWS
superleader/worktree_changes.py reports changed files in a worktree; tests/test_worktree_changes.py covers the happy path; no edge tests exist yet. Changes only worktree_changes.py and adds tests/test_worktree_changes_edge.py.

## DONE WHEN
- malformed or empty status output yields an empty or normal result without raising
- missing or wrong-typed paths are handled without crashing
- Unicode and quoted paths are preserved as the base tests expect
- `python3 -m pytest -q tests/test_worktree_changes_edge.py tests/test_worktree_changes.py` passes, standard library only

## FILES
- superleader/worktree_changes.py (changed)
- tests/test_worktree_changes_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_worktree_changes_edge.py tests/test_worktree_changes.py`