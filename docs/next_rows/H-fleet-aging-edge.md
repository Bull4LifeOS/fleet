# Harden fleet_aging.py: edge cases and bad input

## INTENT
Add edge-case tests for `superleader/fleet_aging.py` covering missing timestamps, bad now values, empty rows, unicode ids, and malformed inputs, so fleet aging reports stay stable and never raise on messy board data.

## OPEN ROWS
`superleader/fleet_aging.py` already implements the aging helpers and `tests/test_fleet_aging.py` covers the happy paths. No other row touches fleet_aging now.

## DONE WHEN
- `tests/test_fleet_aging_edge.py` passes, covering None and missing timestamps, empty and None row lists, bad now values, unicode and empty ids, and malformed entries
- aging values stay non-negative and no input raises
- `python3 -m pytest -q` stays green with the standard library only

## FILES
- tests/test_fleet_aging_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_fleet_aging_edge.py tests/test_fleet_aging.py` then `python3 -m pytest -q`