## INTENT
Harden superleader/zombie.py against no running processes, a stale pid file, and a non-numeric pid so zombie detection reports clean instead of crashing on a healthy host.

## OPEN ROWS
Tests superleader/zombie only; FILES are disjoint from every other row.

## DONE WHEN
- `tests/test_zombie_edge.py` passes under `python3 -m pytest -q` with cases for an empty process list, a stale pid, and a non-numeric pid value.
- The new tests import superleader.zombie and assert a safe clean verdict, not a crash.

## FILES
- tests/test_zombie_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_zombie_edge.py`
