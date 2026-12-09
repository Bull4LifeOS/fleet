# Harden superleader/clean.py: edge cases and bad input

## INTENT
Harden `superleader/clean.py` so `verdict`, `untracked` and `stale` survive missing paths, non-git directories, unreadable status output, malformed tmp-file entries, and wrong-typed timestamps instead of raising, matching edge-case coverage already given to sibling worktree modules. A cleanup pass over an arbitrary path should report a clear error, not crash.

## OPEN ROWS
Builds on `superleader/clean.py` (`verdict`, `untracked`, `stale`) and its existing `tests/test_clean.py`; the module is already implemented and hardened in place, and this row adds the missing edge-case test file. Standard library only; temp git repos only, no network.

## DONE WHEN
- missing or non-git paths return an empty or error result without raising
- malformed tmp-file entries and bad timestamps are ignored or reported clearly
- tracked and untracked files are still classified for a normal worktree
- `python3 -m pytest -q tests/test_clean_edge.py tests/test_clean.py` passes

## FILES
- superleader/clean.py
- tests/test_clean_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_clean_edge.py tests/test_clean.py`