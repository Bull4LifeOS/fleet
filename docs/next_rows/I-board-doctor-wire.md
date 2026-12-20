# INTENT
Plan module `board_doctor.py`: `superleader/board_doctor.py` provides read-only inspection of stored SQLite board files, tested by `tests/test_board_doctor.py`.

# OPEN ROWS
- none

# DONE WHEN
- The module status is recorded as live and tested.
- `python3 -m pytest -q tests/test_board_doctor.py` passes successfully.

# FILES
- superleader/board_doctor.py
- tests/test_board_doctor.py

# CHECK
python3 -m pytest -q tests/test_board_doctor.py
