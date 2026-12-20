# B-fleet-waiting-retire

## INTENT
Retire superleader/fleet_waiting.py and its test, since the live harness does not call it, superleader/status.py and superleader/fleet_aging.py already handle age/wait tracking, and no kit runtime needs it.

## OPEN ROWS
none: no open row touches these files

## DONE WHEN
- superleader/fleet_waiting.py and its tests are deleted.
- superleader/fleet_waiting.py imports are removed from superleader/ and full test suite passes.
- tests/retired_modules.txt records superleader/fleet_waiting.py.

## FILES
- superleader/fleet_waiting.py
- tests/test_fleet_waiting.py
- tests/retired_modules.txt

## CHECK
python3 -m pytest -q tests/
