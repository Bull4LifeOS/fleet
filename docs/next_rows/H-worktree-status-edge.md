## INTENT
Harden superleader/worktree_status.py against a stale lock, a missing directory, and a path with a trailing separator so status stays accurate on a busy machine.

## OPEN ROWS
Tests superleader/worktree_status only; FILES are disjoint from every other row.

## DONE WHEN
- `tests/test_worktree_status_edge.py` passes under `python3 -m pytest -q` with cases for a missing dir, a trailing slash, and a None path.
- The new tests import superleader.worktree_status and assert safe status, not a crash.

## FILES
- tests/test_worktree_status_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_worktree_status_edge.py`
