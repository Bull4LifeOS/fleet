# INTENT
The module board_backup.py is unused. The live harness uses ephemeral state or direct persistence managed by the supervisor, making this backup module redundant. Retiring it reduces technical debt.

# OPEN ROWS
none

# DONE WHEN
1. board_backup.py and its test are deleted.
2. All imports of board_backup.py are removed from superleader/.
3. Full test suite passes.
4. 'tests/retired_modules.txt' contains 'superleader/board_backup.py'.

# FILES
superleader/board_backup.py, tests/test_board_backup.py, tests/retired_modules.txt

# CHECK
python3 -m pytest -q tests/
