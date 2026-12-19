## INTENT
Retire superleader/board_config_check.py: no caller anywhere in burst/, study/, .github/ or superleader/ uses it, and the live harness (burst/supervisor.py) reads board settings through the hub token instead; offline settings validation is not one of the measured gaps (47% commit rate, 41% no-change doors, 1560s first write), so the module gains nothing.

## OPEN ROWS
none (no open row touches these files).

## DONE WHEN
- Delete superleader/board_config_check.py and the test files listed below.
- Remove every import of board_config_check inside superleader/ (including any cli.py dispatch line).
- The full test suite passes.

## FILES
- superleader/board_config_check.py
- tests/test_board_config_check.py
- tests/test_board_config_check_edge.py
- tests/test_board_config_check_permissions.py

## CHECK
python -m pytest -q
