INTENT
The superleader module board_backend is an unused helper with no callers in burst/, study/, or .github/, so it is retired to reduce codebase dead weight.

OPEN
none: no open row touches these files

DONE WHEN
- superleader/board_backend.py and tests/test_board_backend.py are removed.
- tests/retired_modules.txt lists superleader/board_backend.py.
- python3 -m pytest -q passes successfully across the test suite.

FILES
- superleader/board_backend.py
- tests/test_board_backend.py
- tests/retired_modules.txt

CHECK
python3 -m pytest -q
