# Harden worktree_changes.py: edge cases and bad input

## INTENT
Add edge-case tests for `superleader/worktree_changes.py` covering missing paths, bad git output, unicode filenames, empty diffs and malformed entries, so worktree change detection never raises and reports clean or dirty reliably.

## OPEN ROWS
`superleader/worktree_changes.py` already implements change detection and `tests/test_worktree_changes.py` covers the happy paths. No other row touches worktree_changes now.

## DONE WHEN
- `tests/test_worktree_changes_edge.py` passes, covering missing paths, bad git output, unicode filenames, empty diffs and malformed entries
- change detection returns a clear result and no input raises
- `python3 -m pytest -q` stays green with the standard library only

## FILES
- tests/test_worktree_changes_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_worktree_changes_edge.py tests/test_worktree_changes.py` then `python3 -m pytest -q`