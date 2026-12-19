## INTENT
Retire superleader/fleet_command.py: the fleet report command has no caller in the live harness or cli dispatch, and nothing in the live harness needs a fleet report, so this report entry point is unused dead code.

## OPEN ROWS
none open in this worktree.

## DONE WHEN
- Delete superleader/fleet_command.py and tests/test_fleet_command.py, tests/test_fleet_command_edge.py, tests/test_git11_fleet_command_now_huge_int_cycle516_1215.py, and tests/test_git9_fleet_command_now_overflow_cycle516.py.
- Remove every import of fleet_command inside superleader/ (none expected) and the cli dispatch entry (none expected).
- `python3 -m pytest -q` passes with the full suite green.

## FILES
- superleader/fleet_command.py
- tests/test_fleet_command.py
- tests/test_fleet_command_edge.py
- tests/test_git11_fleet_command_now_huge_int_cycle516_1215.py
- tests/test_git9_fleet_command_now_overflow_cycle516.py

## CHECK
python -m pytest -q
