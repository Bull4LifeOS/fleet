## INTENT
Harden superleader/landing_process.py against an interrupted merge, a partial apply, and a missing queue entry so landing reports failure clearly instead of crashing mid-way.

## OPEN ROWS
Tests superleader/landing_process only; FILES are disjoint from every other row.

## DONE WHEN
- `tests/test_landing_process_edge.py` passes under `python3 -m pytest -q` with cases for a missing queue entry, a failed merge, and a None row.
- The new tests import superleader.landing_process and assert a reported failure, not a crash.

## FILES
- tests/test_landing_process_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_landing_process_edge.py`
