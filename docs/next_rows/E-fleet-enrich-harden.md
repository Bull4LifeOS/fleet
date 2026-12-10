## INTENT
Harden fleet_enrich tests for edge cases and bad input so joining slices never crashes on damaged reports.

## OPEN ROWS
fleet_enrich.py joins fleet_rate, fleet_waiting, fleet_aging and fleet_orphans onto collect.

## DONE WHEN
- tests/test_fleet_enrich_harden.py (new) covers missing slices, None inputs and bad hours without raising.
- tests/test_fleet_enrich_harden.py (new) covers markdown section headings for all five slices.
- `python3 -m pytest -q tests/test_fleet_enrich_harden.py` passes.

## FILES
- tests/test_fleet_enrich_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_fleet_enrich_harden.py
