# INTENT
The module clean.py is unused. Runner workspace cleanup is managed by the supervisor, which handles stale file deletion. Retiring this unused module simplifies the kit.

# OPEN ROWS
none

# DONE WHEN
1. clean.py and its test are deleted.
2. All imports of clean.py are removed from superleader/.
3. Full test suite passes.
4. 'tests/retired_modules.txt' contains 'superleader/clean.py'.

# FILES
superleader/clean.py, tests/test_clean.py, tests/retired_modules.txt

# CHECK
python3 -m pytest -q tests/
