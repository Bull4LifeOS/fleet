# INTENT
Retire the unused maintenance/utility modules: branch_prune.py, dm_rules.py, effort_scale.py, clean.py. The live harness does not use these, and no active module calls them.

# OPEN ROWS
none

# DONE WHEN
- Deleted files: superleader/branch_prune.py, superleader/dm_rules.py, superleader/effort_scale.py, superleader/clean.py.
- Deleted test files: tests/test_branch_prune.py, tests/test_dm_rules.py, tests/test_effort_scale.py, tests/test_clean.py.
- Updated tests/retired_modules.txt.
- Full test suite passes.

# FILES
- superleader/branch_prune.py
- superleader/dm_rules.py
- superleader/effort_scale.py
- superleader/clean.py
- tests/test_branch_prune.py
- tests/test_dm_rules.py
- tests/test_effort_scale.py
- tests/test_clean.py
- tests/retired_modules.txt

# CHECK
python3 -m pytest -q tests/
