## INTENT
Harden fleet_orphans tests for edge cases and bad input so roster comparisons never crash on malformed rows.

## OPEN ROWS
fleet_orphans.py compares row owners against the live agent roster to find orphan rows.

## DONE WHEN
- tests/test_fleet_orphans_harden.py (new) covers empty rosters, None rows and unicode owners without raising.
- tests/test_fleet_orphans_harden.py (new) covers claimed rows whose owner left the roster.
- `python3 -m pytest -q tests/test_fleet_orphans_harden.py` passes.

## FILES
- tests/test_fleet_orphans_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_fleet_orphans_harden.py
