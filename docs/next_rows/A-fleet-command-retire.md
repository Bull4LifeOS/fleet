# INTENT (12+ words): The module superleader/fleet_command.py is completely unused in the main branch. Fleet command functionality is already handled by the supervisor. It will be retired to reduce maintenance overhead and remove dead code.
# OPEN ROWS: none
# DONE WHEN: 1. The file superleader/fleet_command.py is deleted. 2. Any imports of this module in the superleader/ directory are removed. 3. The module name 'fleet_command' is added to the list in tests/retired_modules.txt. 4. Executing 'python3 -m pytest -q tests/' passes every test in the suite, confirming no regressions.
# FILES: superleader/fleet_command.py, tests/retired_modules.txt
# CHECK: python -m pytest -q tests/
