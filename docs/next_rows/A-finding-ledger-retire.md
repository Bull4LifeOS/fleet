INTENT: Retire finding_ledger.py, an unused module that does not interface with the live harness and has no callers on main. The harness functionality is entirely separate from this module.
OPEN ROWS: no other open rows touch this module or the files it imports.
DONE WHEN: The module superleader/finding_ledger.py and its test file tests/test_finding_ledger.py are deleted. The module path is added to tests/retired_modules.txt. The full test suite must pass without regressions.
FILES: superleader/finding_ledger.py, tests/test_finding_ledger.py, tests/retired_modules.txt
CHECK: python3 -m pytest -q tests/
