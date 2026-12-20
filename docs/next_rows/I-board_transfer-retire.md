# INTENT
The module board_transfer.py is unused. Data transfer between board implementations is not a required feature of the current live harness. Retiring this module simplifies the kit.

# OPEN ROWS
none

# DONE WHEN
1. board_transfer.py and its test are deleted.
2. All imports of board_transfer.py are removed from superleader/.
3. Full test suite passes.
4. 'tests/retired_modules.txt' contains 'superleader/board_transfer.py'.

# FILES
superleader/board_transfer.py, tests/test_board_transfer.py, tests/retired_modules.txt

# CHECK
python3 -m pytest -q tests/
