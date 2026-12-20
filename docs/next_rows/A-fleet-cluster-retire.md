# A-fleet-cluster-retire.md

## INTENT
Retire the fleet module cluster (finding_ledger.py, fleet_aging.py, fleet_command.py, fleet_data.py, fleet_diff.py, fleet_enrich.py, fleet_files.py, fleet_html.py, fleet_markdown.py, fleet_orphans.py, fleet_rate.py). These modules are for fleet reporting and analysis which is now either unused, covered by the live harness, or otherwise dead code. Nothing in the live harness (burst/supervisor.py, study/worker.py) depends on these modules for core operation.

## OPEN ROWS
None.

## DONE WHEN
The modules are removed, their tests are removed, and the full suite passes.

## FILES
superleader/finding_ledger.py, tests/test_finding_ledger.py,
superleader/fleet_aging.py, tests/test_fleet_aging.py,
superleader/fleet_command.py, tests/test_fleet_command.py,
superleader/fleet_data.py, tests/test_fleet_data.py,
superleader/fleet_diff.py, tests/test_fleet_diff.py,
superleader/fleet_enrich.py, tests/test_fleet_enrich.py,
superleader/fleet_files.py, tests/test_fleet_files.py,
superleader/fleet_html.py, tests/test_fleet_html.py,
superleader/fleet_markdown.py, tests/test_fleet_markdown.py,
superleader/fleet_orphans.py, tests/test_fleet_orphans.py,
superleader/fleet_rate.py, tests/test_fleet_rate.py,
tests/retired_modules.txt

## CHECK
python3 -m pytest -q tests/
