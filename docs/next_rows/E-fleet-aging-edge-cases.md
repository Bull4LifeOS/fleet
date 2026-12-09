# Harden superleader/fleet_aging.py: edge cases and bad input

## INTENT
Harden superleader/fleet_aging.py aging calculations against missing timestamps, wrong-typed rows, unicode and empty input so fleet aging never raises on lead or builder input and returns a clear result instead.

## OPEN ROWS
superleader/fleet_aging.py already implements fleet aging; tests/test_fleet_aging.py covers the happy path; no edge tests exist yet. Changes only fleet_aging.py and adds tests/test_fleet_aging_edge.py.

## DONE WHEN
- tests/test_fleet_aging_edge.py passes
- aging returns a clear result rather than raising for None, empty and malformed rows
- missing and wrong-typed timestamps do not crash
- python3 -m pytest -q tests/test_fleet_aging_edge.py tests/test_fleet_aging.py passes

## FILES
- superleader/fleet_aging.py (changed)
- tests/test_fleet_aging_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_fleet_aging_edge.py tests/test_fleet_aging.py`