## INTENT
Retire superleader/board_doctor.py: no caller anywhere in burst/, study/, .github/ or superleader/ uses it, and the live harness (burst/supervisor.py) never inspects a stored board file; read-only board diagnostics are not one of the measured gaps (47% commit rate, 41% no-change doors, 1560s first write), so the module gains nothing.

## OPEN ROWS
none (no open row touches these files).

## DONE WHEN
- Delete superleader/board_doctor.py and the test files listed below.
- Remove every import of board_doctor inside superleader/ (including any cli.py dispatch line).
- The full test suite passes.

## FILES
- superleader/board_doctor.py
- tests/test_board_doctor.py

## CHECK
python -m pytest -q
