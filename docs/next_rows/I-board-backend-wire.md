# INTENT
Plan module `board_backend.py`: `superleader/board_backend.py` defines the shared `BoardBackend` base class used by `sqlite_board.py` and board configuration checking.

# OPEN ROWS
- none

# DONE WHEN
- The module status is recorded as live and tested.
- `python3 -m pytest -q tests/test_board_backend.py` passes successfully.

# FILES
- superleader/board_backend.py
- tests/test_board_backend.py

# CHECK
python3 -m pytest -q tests/test_board_backend.py
