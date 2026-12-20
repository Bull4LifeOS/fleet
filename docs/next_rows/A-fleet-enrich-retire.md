# INTENT (12+ words): The module superleader/fleet_enrich.py is completely unused in the main branch. Enrichment of fleet data is not used by the current harness. It will be retired to remove unused functionality from the codebase.
# OPEN ROWS: none
# DONE WHEN: 1. The file superleader/fleet_enrich.py is deleted. 2. Any imports of this module in the superleader/ directory are removed. 3. The module name 'fleet_enrich' is added to the list in tests/retired_modules.txt. 4. Executing 'python3 -m pytest -q tests/' passes every test in the suite, confirming no regressions.
# FILES: superleader/fleet_enrich.py, tests/retired_modules.txt
# CHECK: python -m pytest -q tests/
