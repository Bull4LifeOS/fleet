## INTENT
Retire superleader/fleet_diff.py: the fleet report diff helper has no caller in the live harness or anywhere else, and the live harness already does no fleet reporting, so this comparison helper is unused dead code.

## OPEN ROWS
none open in this worktree.

## DONE WHEN
- Delete superleader/fleet_diff.py and tests/test_fleet_diff.py and tests/test_fleet_diff_edge.py.
- Remove every import of fleet_diff inside superleader/ (none expected) and the cli dispatch entry (none expected).
- `python3 -m pytest -q` passes with the full suite green.

## FILES
- superleader/fleet_diff.py
- tests/test_fleet_diff.py
- tests/test_fleet_diff_edge.py

## CHECK
python -m pytest -q
