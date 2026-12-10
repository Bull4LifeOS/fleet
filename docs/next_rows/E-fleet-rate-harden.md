## INTENT
Harden fleet_rate tests for edge cases and bad input so damaged event logs never crash rate calculations.

## OPEN ROWS
fleet_rate.py computes landed per hour; fleet_enrich joins it onto the report.

## DONE WHEN
- tests/test_fleet_rate_harden.py (new) covers empty logs, non-positive windows and bad timestamps without raising.
- tests/test_fleet_rate_harden.py (new) covers per-agent grouping and inclusive window bounds.
- `python3 -m pytest -q tests/test_fleet_rate_harden.py` passes.

## FILES
- tests/test_fleet_rate_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_fleet_rate_harden.py
