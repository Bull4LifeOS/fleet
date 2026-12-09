# Harden superleader/worktree_changes.py: edge cases and bad input

## INTENT
Harden `superleader/worktree_changes.py` so `changes` survives missing paths, non-git directories, binary and renamed files, and unreadable worktrees instead of raising, matching edge-case coverage already given to sibling worktree modules. A cleanup pass that feeds an arbitrary path must report a clear error, not crash.

## OPEN ROWS
Builds on `superleader/worktree_changes.py` (`changes`) and its existing `tests/test_worktree_changes.py`; the module is already implemented and hardened in place, and this row adds the missing edge-case test file. Standard library only; temp git repos only, no network.

## DONE WHEN
- missing or non-git paths return an empty or error result without raising
- binary and renamed files are classified by state without crashing
- tracked edits are still reported for a normal worktree
- `python3 -m pytest -q tests/test_worktree_changes_edge.py tests/test_worktree_changes.py` passes

## FILES
- superleader/worktree_changes.py
- tests/test_worktree_changes_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_worktree_changes_edge.py tests/test_worktree_changes.py`