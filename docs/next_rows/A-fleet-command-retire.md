# A-fleet-command-retire.md

## INTENT
RETIRE superleader/fleet_command.py. Command management for the fleet is handled by burst/supervisor.py, and this module is not called by the live harness.

## OPEN ROWS: none
none
none

## DONE WHEN
- superleader/fleet_command.py and its test are deleted.
- All imports of superleader.fleet_command are removed from superleader/.
- tests/retired_modules.txt contains "superleader/fleet_command.py".
- The full test suite passes.

## FILES
superleader/fleet_command.py, tests/retired_modules.txt, superleader/

## CHECK
python3 -m pytest -q tests/
