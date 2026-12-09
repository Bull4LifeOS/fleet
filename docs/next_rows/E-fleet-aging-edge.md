# Harden superleader/fleet_aging.py: edge cases and bad input

## INTENT
Harden superleader/fleet_aging.py ages and overdue against malformed rows, wrong-typed timestamps, and None inputs so fleet aging reports never raise on bad board or event data.

## OPEN ROWS
superleader/fleet_aging.py already implements aging; tests/test_fleet_aging.py covers the happy path; no edge tests exist yet. Changes only fleet_aging.py and adds tests/test_fleet_aging_edge.py.

## DONE WHEN
- ages returns an empty list for None and non-list input
- wrong-typed timestamps and missing ids do not raise
- overdue handles bad max_hours and include_done values gracefully
- python3 -m pytest -q tests/test_fleet_aging_edge.py tests/test_fleet_aging.py passes

## FILES
- superleader/fleet_aging.py (changed)
- tests/test_fleet_aging_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_fleet_aging_edge.py tests/test_fleet_aging.py`