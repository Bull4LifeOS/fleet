# INTENT
Retire the unused board management cluster: board_backend.py, board_backup.py, board_config_check.py, board_doctor.py, board_transfer.py. The live harness does not use these, and no active module calls them; they only appear in test files and documentation that are now obsolete.

# OPEN ROWS
none

# DONE WHEN
- Deleted files: superleader/board_backend.py, superleader/board_backup.py, superleader/board_config_check.py, superleader/board_doctor.py, superleader/board_transfer.py.
- Deleted test files: tests/test_board_backend.py, tests/test_board_backend_edge.py, tests/test_board_config_check_edge.py, tests/test_board_transfer.py, tests/test_docs_board_transfer.py, tests/test_docs_howto_boards.py.
- Updated tests/retired_modules.txt.
- Full test suite passes.

# FILES
- superleader/board_backend.py
- superleader/board_backup.py
- superleader/board_config_check.py
- superleader/board_doctor.py
- superleader/board_transfer.py
- tests/test_board_backend.py
- tests/test_board_backend_edge.py
- tests/test_board_config_check_edge.py
- tests/test_board_transfer.py
- tests/test_docs_board_transfer.py
- tests/test_docs_howto_boards.py
- tests/retired_modules.txt
- docs/howto/boards.md
- docs/howto/board-transfer.md

# CHECK
python3 -m pytest -q tests/
