# Harden superleader/fleet_aging.py: malformed rows and bad input

## INTENT
Harden superleader/fleet_aging.py against malformed rows, missing timestamps, and wrong-typed inputs so aging reports return their normal result instead of raising, matching the edge coverage given to sibling fleet modules.

## OPEN ROWS
superleader/fleet_aging.py computes idle minutes and row ages for the fleet report; tests/test_fleet_aging.py covers the happy path; no edge tests exist yet. Changes only fleet_aging.py and adds tests/test_fleet_aging_edge.py.

## DONE WHEN
- malformed or missing rows yield an empty or normal report without raising
- missing or wrong-typed timestamps are handled without crashing
- None and objects in row fields are skipped or defaulted as the base tests expect
- `python3 -m pytest -q tests/test_fleet_aging_edge.py tests/test_fleet_aging.py` passes, standard library only

## FILES
- superleader/fleet_aging.py (changed)
- tests/test_fleet_aging_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_fleet_aging_edge.py tests/test_fleet_aging.py`