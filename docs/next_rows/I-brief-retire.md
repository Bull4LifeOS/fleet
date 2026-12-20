# INTENT
The module brief.py is unused, as brief management is now handled directly by the supervisor or through automated board interactions. Retiring this unused module simplifies the kit.

# OPEN ROWS
none

# DONE WHEN
1. brief.py and its test are deleted.
2. All imports of brief.py are removed from superleader/.
3. Full test suite passes.
4. 'tests/retired_modules.txt' contains 'superleader/brief.py'.

# FILES
superleader/brief.py, tests/test_brief.py, tests/retired_modules.txt

# CHECK
python3 -m pytest -q tests/
