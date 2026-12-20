# INTENT
The module board_backend.py is unused in the current harness and does not close any measured gaps, as the live harness interacts with boards through direct API calls or specialized handlers. Retiring it simplifies the kit.

# OPEN ROWS
none

# DONE WHEN
1. board_backend.py and its test are deleted.
2. All imports of board_backend.py are removed from superleader/.
3. Full test suite passes.
4. 'tests/retired_modules.txt' contains 'superleader/board_backend.py'.

# FILES
superleader/board_backend.py, tests/test_board_backend.py, tests/retired_modules.txt

# CHECK
python3 -m pytest -q tests/
