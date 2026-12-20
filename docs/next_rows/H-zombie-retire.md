## INTENT
Plan the retirement of the zombie module (superleader/zombie.py) because the live harness already implements agent classification and idle gating directly in burst/supervisor.py, rendering superleader/zombie.py unused by any non-test caller.

## OPEN ROWS
none: no open row touches these files

## DONE WHEN
- superleader/zombie.py and tests/test_zombie.py are removed from the repository.
- tests/retired_modules.txt records superleader/zombie.py.
- The full test suite passes green without error.

## FILES
- superleader/zombie.py
- tests/test_zombie.py
- tests/retired_modules.txt

## CHECK
python3 -m pytest -q
