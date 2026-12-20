# INTENT
The module events.py is unused, as the supervisor handles event logging and processing internally. Retiring this unused module simplifies the kit.

# OPEN ROWS
none

# DONE WHEN
1. events.py and its test are deleted.
2. All imports of events.py are removed from superleader/.
3. Full test suite passes.
4. 'tests/retired_modules.txt' contains 'superleader/events.py'.

# FILES
superleader/events.py, tests/test_events.py, tests/retired_modules.txt

# CHECK
python3 -m pytest -q tests/
