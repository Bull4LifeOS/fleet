## INTENT
Harden fleet_aging tests for edge cases and bad input so malformed rows never crash age calculations.

## OPEN ROWS
fleet_aging.py ages every open row; fleet_data and fleet_enrich consume its output.

## DONE WHEN
- tests/test_fleet_aging_harden.py (new) covers empty input, None and non-dict rows without raising.
- tests/test_fleet_aging_harden.py (new) covers duplicate ids and unicode owners deterministically.
- `python3 -m pytest -q tests/test_fleet_aging_harden.py` passes.

## FILES
- tests/test_fleet_aging_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_fleet_aging_harden.py
