# B-goal-contract-retire

## INTENT
Retire superleader/goal_contract.py and its test, since the live harness does not call it and no kit runtime needs it.

## OPEN ROWS
none: no open row touches these files

## DONE WHEN
- superleader/goal_contract.py and its tests are deleted.
- superleader/goal_contract.py imports are removed from superleader/ and full test suite passes.
- tests/retired_modules.txt records superleader/goal_contract.py.

## FILES
- superleader/goal_contract.py
- tests/test_goal_contract.py
- tests/retired_modules.txt

## CHECK
python3 -m pytest -q tests/
