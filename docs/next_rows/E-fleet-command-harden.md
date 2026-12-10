## INTENT
Harden fleet_command tests for edge cases and bad input so the CLI entry point never crashes on bad args.

## OPEN ROWS
fleet_command.py parses args and reads rows and events for the fleet report.

## DONE WHEN
- tests/test_fleet_command_harden.py (new) covers bad flags, missing files and unreadable JSON.
- tests/test_fleet_command_harden.py (new) covers board mode with a missing config without crashing.
- `python3 -m pytest -q tests/test_fleet_command_harden.py` passes.

## FILES
- tests/test_fleet_command_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_fleet_command_harden.py
