# Harden superleader/fleet_aging.py: edge cases and bad input

## INTENT
Harden `superleader/fleet_aging.py` so `ages` and `overdue` survive missing timestamps, non-numeric `now` and `max_hours`, malformed rows and mixed status values instead of raising, matching edge-case coverage already given to sibling fleet modules. A fleet report that feeds a messy board must still produce a stable aging list.

## OPEN ROWS
Builds on `superleader/fleet_aging.py` (`ages`, `overdue`) and its existing `tests/test_fleet_aging.py`; the module is already implemented and hardened in place, and this row adds the missing edge-case test file. Standard library only; no network.

## DONE WHEN
- missing or non-numeric timestamps yield no age instead of raising
- malformed rows and mixed status values are ignored where invalid
- finished statuses are excluded unless the caller asks for them
- `python3 -m pytest -q tests/test_fleet_aging_edge.py tests/test_fleet_aging.py` passes

## FILES
- superleader/fleet_aging.py
- tests/test_fleet_aging_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_fleet_aging_edge.py tests/test_fleet_aging.py`