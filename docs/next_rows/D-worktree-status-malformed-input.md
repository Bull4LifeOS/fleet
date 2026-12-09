# Harden superleader/worktree_status.py: malformed status and bad input

## INTENT
Harden superleader/worktree_status.py against malformed git status output, missing paths, and wrong-typed inputs so status reporting returns its normal result instead of raising, matching the edge coverage given to sibling worktree modules.

## OPEN ROWS
superleader/worktree_status.py reports clean or dirty state for a worktree; tests/test_worktree_status.py covers the happy path; no edge tests exist yet. Changes only worktree_status.py and adds tests/test_worktree_status_edge.py.

## DONE WHEN
- malformed or empty status output yields a defined clean or dirty result without raising
- missing or wrong-typed paths are handled without crashing
- Unicode paths and untracked files are reported as the base tests expect
- `python3 -m pytest -q tests/test_worktree_status_edge.py tests/test_worktree_status.py` passes, standard library only

## FILES
- superleader/worktree_status.py (changed)
- tests/test_worktree_status_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_worktree_status_edge.py tests/test_worktree_status.py`