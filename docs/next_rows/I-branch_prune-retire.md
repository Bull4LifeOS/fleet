# INTENT
The module superleader/branch_prune.py is orphaned or superseded by live branch management in burst/supervisor.py and git operations, with no callers anywhere in superleader/, burst/, study/, or .github/. Retiring it removes dead code, its test file tests/test_branch_prune.py, its entry in retired_modules.txt, and updates tests/retired_modules.txt.

# OPEN ROWS
none: no open row touches these files

# DONE WHEN
- superleader/branch_prune.py and tests/test_branch_prune.py are deleted from the repository.
- tests/retired_modules.txt contains superleader/branch_prune.py.
- python3 -m pytest -q passes fully across the entire test suite.

# FILES
- superleader/branch_prune.py
- tests/test_branch_prune.py
- tests/retired_modules.txt

# CHECK
python3 -m pytest -q
