# INTENT
The module config.py is unused, as the supervisor manages its own configuration lifecycle. Retiring this unused module simplifies the kit.

# OPEN ROWS
none

# DONE WHEN
1. config.py and its test are deleted.
2. All imports of config.py are removed from superleader/.
3. Full test suite passes.
4. 'tests/retired_modules.txt' contains 'superleader/config.py'.

# FILES
superleader/config.py, tests/test_config.py, tests/retired_modules.txt

# CHECK
python3 -m pytest -q tests/
