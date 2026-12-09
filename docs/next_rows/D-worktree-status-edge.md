# Harden superleader/worktree_status.py: edge cases and bad input

## INTENT
Harden `superleader/worktree_status.py` so `status` and `scan` survive missing roots, non-git directories, unreadable worktree paths, and wrong-typed arguments instead of raising, matching edge-case coverage already given to sibling worktree modules. A status scan over an arbitrary repository must report a clear error, not crash.

## OPEN ROWS
Builds on `superleader/worktree_status.py` (`status`, `scan`) and its existing `tests/test_worktree_status.py`; the module is already implemented and hardened in place, and this row adds the missing edge-case test file. Standard library only; temp git repos only, no network.

## DONE WHEN
- missing or non-git roots return an empty or error result without raising
- unreadable worktree paths are reported clearly instead of crashing
- a normal clean worktree is still reported as clean
- `python3 -m pytest -q tests/test_worktree_status_edge.py tests/test_worktree_status.py` passes

## FILES
- superleader/worktree_status.py
- tests/test_worktree_status_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_worktree_status_edge.py tests/test_worktree_status.py`