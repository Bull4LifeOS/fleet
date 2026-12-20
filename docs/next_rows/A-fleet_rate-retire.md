# A-fleet_rate-retire

## INTENT
Retire superleader/fleet_rate.py because the live harness and supervisor loops already perform its functions or have no dependency on it.

## OPEN ROWS
none: no open row touches these files

## DONE WHEN
- superleader/fleet_rate.py is deleted and its entry recorded in tests/retired_modules.txt.
- The full pytest suite passes successfully.

## FILES
superleader/fleet_rate.py
tests/retired_modules.txt

## CHECK
python3 -m pytest -q
