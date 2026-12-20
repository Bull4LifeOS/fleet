INTENT
The superleader module board_config_check is an unused module with no callers in burst/, study/, or .github/, so it is retired.

OPEN
none: no open row touches these files

DONE WHEN
- superleader/board_config_check.py and tests/test_board_config_check.py are removed.
- tests/retired_modules.txt lists superleader/board_config_check.py.
- python3 -m pytest -q passes successfully across the test suite.

FILES
- superleader/board_config_check.py
- tests/test_board_config_check.py
- tests/retired_modules.txt

CHECK
python3 -m pytest -q
