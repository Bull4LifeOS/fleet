# INTENT
The module branch_prune.py is unused. Runner worktrees are managed by the supervisor, which handles pruning of stale branches. Retiring this unused module simplifies the kit.

# OPEN ROWS
none

# DONE WHEN
1. branch_prune.py and its test are deleted.
2. All imports of branch_prune.py are removed from superleader/.
3. Full test suite passes.
4. 'tests/retired_modules.txt' contains 'superleader/branch_prune.py'.

# FILES
superleader/branch_prune.py, tests/test_branch_prune.py, tests/retired_modules.txt

# CHECK
python3 -m pytest -q tests/
