# INTENT
The module effort_scale.py is unused. Work effort estimation is not utilized in the current runner harness. Retiring this unused module simplifies the kit.

# OPEN ROWS
none

# DONE WHEN
1. effort_scale.py and its test are deleted.
2. All imports of effort_scale.py are removed from superleader/.
3. Full test suite passes.
4. 'tests/retired_modules.txt' contains 'superleader/effort_scale.py'.

# FILES
superleader/effort_scale.py, tests/test_effort_scale.py, tests/retired_modules.txt

# CHECK
python3 -m pytest -q tests/
