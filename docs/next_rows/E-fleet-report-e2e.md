## INTENT
Exercise the full fleet report from temp files through fleet_command and verify both output files are written.

## OPEN ROWS
fleet_command reads rows and events, fleet_files writes fleet.md and fleet.html.

## DONE WHEN
- tests/test_fleet_report_e2e.py (new) runs fleet_command.main on temp rows and events and asserts exit code zero.
- tests/test_fleet_report_e2e.py (new) asserts fleet.md and fleet.html exist, are non-empty and name the sample agent.
- `python3 -m pytest -q tests/test_fleet_report_e2e.py` passes.

## FILES
- tests/test_fleet_report_e2e.py (new)

## CHECK
python3 -m pytest -q tests/test_fleet_report_e2e.py
