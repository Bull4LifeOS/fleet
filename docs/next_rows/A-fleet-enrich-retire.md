## INTENT
Retire superleader/fleet_enrich.py: the fleet report enrichment join has no caller in the live harness, and the live harness already does no fleet reporting, so this report slice joiner is unused dead code.

## OPEN ROWS
none open in this worktree.

## DONE WHEN
- Delete superleader/fleet_enrich.py and tests/test_fleet_enrich.py, tests/test_git10_fleet_enrich_missing_zero_1215.py, and tests/test_git17_fleet_enrich_missing_rate_1215.py.
- Remove every import of fleet_enrich inside superleader/ (none expected) and the cli dispatch entry (none expected).
- `python3 -m pytest -q` passes with the full suite green.

## FILES
- superleader/fleet_enrich.py
- tests/test_fleet_enrich.py
- tests/test_git10_fleet_enrich_missing_zero_1215.py
- tests/test_git17_fleet_enrich_missing_rate_1215.py

## CHECK
python -m pytest -q
