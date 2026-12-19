## INTENT
Retire superleader/board_transfer.py: no caller anywhere in burst/, study/, .github/ or superleader/ uses it, and the live harness (burst/supervisor.py) never exports or imports board rows; moving rows between backends is not one of the measured gaps (47% commit rate, 41% no-change doors, 1560s first write), so the module gains nothing.

## OPEN ROWS
none (no open row touches these files).

## DONE WHEN
- Delete superleader/board_transfer.py and the test files listed below.
- Remove every import of board_transfer inside superleader/ (including any cli.py dispatch line).
- The full test suite passes.

## FILES
- superleader/board_transfer.py
- tests/test_board_transfer.py
- tests/test_board_transfer_edge.py
- tests/test_docs_board_transfer.py

## CHECK
python -m pytest -q
