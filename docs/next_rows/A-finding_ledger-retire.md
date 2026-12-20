# INTENT
The module finding_ledger.py is unused. Finding and status tracking are managed by the supervisor's internal state mechanism. Retiring this unused module simplifies the kit.

# OPEN ROWS
none

# DONE WHEN
1. finding_ledger.py and its test are deleted.
2. All imports of finding_ledger.py are removed from superleader/.
3. Full test suite passes.
4. 'tests/retired_modules.txt' contains 'superleader/finding_ledger.py'.

# FILES
superleader/finding_ledger.py, tests/test_finding_ledger.py, tests/retired_modules.txt

# CHECK
python3 -m pytest -q tests/
