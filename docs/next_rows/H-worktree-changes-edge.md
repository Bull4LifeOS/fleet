## INTENT
Harden superleader/worktree_changes.py against Windows backslash paths, a binary file, and a missing worktree so change detection stays correct on a real checkout.

## OPEN ROWS
Tests superleader/worktree_changes only; FILES are disjoint from every other row.

## DONE WHEN
- `tests/test_worktree_changes_edge.py` passes under `python3 -m pytest -q` with cases for a backslash path, a binary blob, and a None worktree.
- The new tests import superleader.worktree_changes and assert safe output, not a crash.

## FILES
- tests/test_worktree_changes_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_worktree_changes_edge.py`
