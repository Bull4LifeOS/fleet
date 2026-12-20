# INTENT
The module board_doctor.py is unused. Diagnostic and repair tasks are handled by the supervisor or specialized runner logic. Retiring this unused module simplifies the kit.

# OPEN ROWS
none

# DONE WHEN
1. board_doctor.py and its test are deleted.
2. All imports of board_doctor.py are removed from superleader/.
3. Full test suite passes.
4. 'tests/retired_modules.txt' contains 'superleader/board_doctor.py'.

# FILES
superleader/board_doctor.py, tests/test_board_doctor.py, tests/retired_modules.txt

# CHECK
python3 -m pytest -q tests/
