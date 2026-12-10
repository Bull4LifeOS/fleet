## INTENT
Harden fleet_files tests for edge cases and bad input so writing reports never leaves a half-written file.

## OPEN ROWS
fleet_files.py renders and writes fleet.md and fleet.html with atomic rename.

## DONE WHEN
- tests/test_fleet_files_harden.py (new) covers missing directory, permission errors and bad report objects.
- tests/test_fleet_files_harden.py (new) covers atomic replacement of existing report files.
- `python3 -m pytest -q tests/test_fleet_files_harden.py` passes.

## FILES
- tests/test_fleet_files_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_fleet_files_harden.py
