## INTENT
Harden superleader/stall.py against an empty event log, a single event, and a None timestamp so stall detection reports no stall instead of crashing on a new repo.

## OPEN ROWS
Tests superleader/stall only; FILES are disjoint from every other row.

## DONE WHEN
- `tests/test_stall_edge.py` passes under `python3 -m pytest -q` with cases for an empty log, one event, and a None now value.
- The new tests import superleader.stall and assert a safe no-stall verdict, not a crash.

## FILES
- tests/test_stall_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_stall_edge.py`
