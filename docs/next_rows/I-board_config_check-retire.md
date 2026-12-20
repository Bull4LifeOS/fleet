# INTENT
The module board_config_check.py is unused. Configuration validation is performed during runner startup by the supervisor itself. Retiring this unused module simplifies the kit.

# OPEN ROWS
none

# DONE WHEN
1. board_config_check.py and its test are deleted.
2. All imports of board_config_check.py are removed from superleader/.
3. Full test suite passes.
4. 'tests/retired_modules.txt' contains 'superleader/board_config_check.py'.

# FILES
superleader/board_config_check.py, tests/test_board_config_check.py, tests/retired_modules.txt

# CHECK
python3 -m pytest -q tests/
