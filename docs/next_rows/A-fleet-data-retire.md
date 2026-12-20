# A-fleet-data-retire.md

## INTENT
RETIRE superleader/fleet_data.py. Data normalization for the fleet is now handled by more specialized modules integrated into burst/supervisor.py.

## OPEN ROWS: none
none
none

## DONE WHEN
- superleader/fleet_data.py and its tests are deleted.
- All imports of superleader.fleet_data are removed from superleader/.
- tests/retired_modules.txt contains "superleader/fleet_data.py".
- The full test suite passes.

## FILES
superleader/fleet_data.py, tests/test_fleet_data.py, tests/test_fleet_data_edge.py, tests/retired_modules.txt, superleader/

## CHECK
python3 -m pytest -q tests/
