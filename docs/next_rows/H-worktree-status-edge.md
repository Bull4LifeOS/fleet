# Harden worktree_status.py: edge cases and bad input

## INTENT
Add edge-case tests for `superleader/worktree_status.py` covering missing paths, bad git output, unicode branch names, empty status and malformed entries, so worktree status never raises and reports clean or dirty reliably.

## OPEN ROWS
`superleader/worktree_status.py` already implements status checks and `tests/test_worktree_status.py` covers the happy paths. No other row touches worktree_status now.

## DONE WHEN
- `tests/test_worktree_status_edge.py` passes, covering missing paths, bad git output, unicode branch names, empty status and malformed entries
- status checks return a clear result and no input raises
- `python3 -m pytest -q` stays green with the standard library only

## FILES
- tests/test_worktree_status_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_worktree_status_edge.py tests/test_worktree_status.py` then `python3 -m pytest -q`