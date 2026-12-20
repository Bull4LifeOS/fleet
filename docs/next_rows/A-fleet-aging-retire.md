# INTENT (12+ words): The module superleader/fleet_aging.py is completely unused in the main branch. Fleet aging logic is not part of the active harness. It will be retired to simplify the repository structure and remove dead code.
# OPEN ROWS: none
# DONE WHEN: 1. The file superleader/fleet_aging.py is deleted. 2. Any imports of this module in the superleader/ directory are removed. 3. The module name 'fleet_aging' is added to the list in tests/retired_modules.txt. 4. Executing 'python3 -m pytest -q tests/' passes every test in the suite, confirming no regressions.
# FILES: superleader/fleet_aging.py, tests/retired_modules.txt
# CHECK: python -m pytest -q tests/
