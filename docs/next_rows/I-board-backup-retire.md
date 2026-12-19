## INTENT
Retire superleader/board_backup.py: no caller anywhere in burst/, study/, .github/ or superleader/ uses it, and the live harness (burst/supervisor.py) never backs up a board file; offline SQLite copying is not one of the measured gaps (47% commit rate, 41% no-change doors, 1560s first write), so the module gains nothing.

## OPEN ROWS
none (no open row touches these files).

## DONE WHEN
- Delete superleader/board_backup.py and the test files listed below.
- Remove every import of board_backup inside superleader/ (including any cli.py dispatch line).
- The full test suite passes.

## FILES
- superleader/board_backup.py
- tests/test_board_backup.py
- tests/test_git23_board_backup_typeerror_cycle496.py

## CHECK
python -m pytest -q
