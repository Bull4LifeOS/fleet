# I-board_config_check-retire

## INTENT
Retire superleader/board_config_check.py, the offline settings check for a board backend. It has no caller in burst/, study/ or .github/ and no importer inside superleader/ (only comments in board_factory), so the live harness never runs it and the module gains nothing. Delete the module, its four tests, its docs/howto page and doc test, drop its reference from examples/howto_own_board.py, and record it in tests/retired_modules.txt. TEST-CHANGE-OK: retires board_config_check.

## OPEN ROWS
- none: no open row touches these files.

## DONE WHEN
- superleader/board_config_check.py is deleted.
- tests/test_board_config_check.py, tests/test_board_config_check_edge.py, tests/test_board_config_check_permissions.py and tests/audit/test_board_config_check_audit.py are deleted.
- docs/howto/board-check.md and tests/test_docs_board_check.py are deleted.
- examples/howto_own_board.py no longer references board_config_check (or is deleted), and tests/test_example_own_board.py is updated to match.
- tests/retired_modules.txt contains superleader/board_config_check.py.
- python -m pytest -q passes for the whole suite.

## FILES
- superleader/board_config_check.py
- tests/test_board_config_check.py
- tests/test_board_config_check_edge.py
- tests/test_board_config_check_permissions.py
- tests/audit/test_board_config_check_audit.py
- docs/howto/board-check.md
- tests/test_docs_board_check.py
- examples/howto_own_board.py
- tests/test_example_own_board.py
- tests/retired_modules.txt

## CHECK
`python -m pytest -q`