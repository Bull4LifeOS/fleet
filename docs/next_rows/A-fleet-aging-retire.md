# A-fleet-aging-retire.md

## INTENT
RETIRE superleader/fleet_aging.py. Fleet aging is managed directly by burst/supervisor.py based on run-time metrics, making this module obsolete.

## OPEN ROWS: none
none
none

## DONE WHEN
- superleader/fleet_aging.py and tests/test_fleet_aging.py are deleted.
- All imports of superleader.fleet_aging are removed from superleader/.
- tests/retired_modules.txt contains "superleader/fleet_aging.py".
- The full test suite passes.

## FILES
superleader/fleet_aging.py, tests/retired_modules.txt, superleader/

## CHECK
python3 -m pytest -q tests/
