# INTENT
Plan module `board_backup.py`: `superleader/board_backup.py` provides live SQLite board backups without torn files, used by CLI and diagnostics.

# OPEN ROWS
- none

# DONE WHEN
- The module status is recorded as live and tested.
- `python3 -m pytest -q tests/test_board_backup.py` passes successfully.

# FILES
- superleader/board_backup.py
- tests/test_board_backup.py

# CHECK
python3 -m pytest -q tests/test_board_backup.py
