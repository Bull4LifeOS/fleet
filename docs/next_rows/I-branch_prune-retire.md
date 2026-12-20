# INTENT
Retire superleader/branch_prune.py as the live harness's worktree pruning already handles row cleanup, and nothing calls it.

# OPEN ROWS
none

# DONE WHEN
1. superleader/branch_prune.py, tests/test_branch_prune.py deleted.
2. All imports of superleader.branch_prune removed from the codebase.
3. tests/retired_modules.txt updated.
4. The full suite passes.

# FILES
superleader/branch_prune.py
tests/test_branch_prune.py
tests/retired_modules.txt

# CHECK
python3 -m pytest -q tests/
