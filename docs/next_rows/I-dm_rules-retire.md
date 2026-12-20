# INTENT
The module dm_rules.py is unused. Communication rules are enforced by the supervisor and runner protocols directly. Retiring this unused module simplifies the kit.

# OPEN ROWS
none

# DONE WHEN
1. dm_rules.py and its test are deleted.
2. All imports of dm_rules.py are removed from superleader/.
3. Full test suite passes.
4. 'tests/retired_modules.txt' contains 'superleader/dm_rules.py'.

# FILES
superleader/dm_rules.py, tests/test_dm_rules.py, tests/retired_modules.txt

# CHECK
python3 -m pytest -q tests/
