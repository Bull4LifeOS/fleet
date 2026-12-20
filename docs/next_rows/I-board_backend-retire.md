# INTENT
Retire superleader/board_backend.py; its contract is effectively part of the board implementations now and it is not independently run.

# OPEN ROWS
none

# DONE WHEN
1. superleader/board_backend.py, tests/test_board_backend.py, tests/test_board_backend_edge.py deleted.
2. All imports of superleader.board_backend removed.
3. tests/retired_modules.txt updated.
4. The full suite passes.

# FILES
superleader/board_backend.py
tests/test_board_backend.py
tests/test_board_backend_edge.py
tests/retired_modules.txt

# CHECK
python3 -m pytest -q tests/
