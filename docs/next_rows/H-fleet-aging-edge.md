## INTENT
Harden superleader/fleet_aging.py against empty event logs, a None timestamp, and non-numeric idle minutes so the fleet report stays useful on a fresh repo.

## OPEN ROWS
Tests superleader/fleet_aging only; FILES are disjoint from every other row.

## DONE WHEN
- `tests/test_fleet_aging_edge.py` passes under `python3 -m pytest -q` with cases for an empty log, a None now, and a malformed event line.
- The new tests import superleader.fleet_aging and assert safe zero/empty output, not a crash.

## FILES
- tests/test_fleet_aging_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_fleet_aging_edge.py`
