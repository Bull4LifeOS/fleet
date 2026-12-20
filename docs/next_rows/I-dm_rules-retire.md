INTENT
The superleader module dm_rules is an unused rule check module with no callers in burst/, study/, or .github/, so it is retired.

OPEN
none: no open row touches these files

DONE WHEN
- superleader/dm_rules.py and tests/test_dm_rules.py are removed.
- tests/retired_modules.txt lists superleader/dm_rules.py.
- python3 -m pytest -q passes successfully across the test suite.

FILES
- superleader/dm_rules.py
- tests/test_dm_rules.py
- tests/retired_modules.txt

CHECK
python3 -m pytest -q
