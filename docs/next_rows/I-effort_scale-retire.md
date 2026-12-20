INTENT
The superleader module effort_scale is an unused estimation module with no callers in burst/, study/, or .github/, so it is retired.

OPEN
none: no open row touches these files

DONE WHEN
- superleader/effort_scale.py and its test file (if any) are removed.
- tests/retired_modules.txt lists superleader/effort_scale.py.
- python3 -m pytest -q passes successfully across the test suite.

FILES
- superleader/effort_scale.py
- tests/retired_modules.txt

CHECK
python3 -m pytest -q
