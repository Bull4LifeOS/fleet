## INTENT
Harden fleet_diff tests for edge cases and bad input so comparing two reports never crashes on missing fields.

## OPEN ROWS
fleet_diff.py compares two fleet reports and renders the differences as markdown.

## DONE WHEN
- tests/test_fleet_diff_harden.py (new) covers missing keys, None reports and type mismatches without raising.
- tests/test_fleet_diff_harden.py (new) covers appeared rows, cleared waits and landed rows deterministically.
- `python3 -m pytest -q tests/test_fleet_diff_harden.py` passes.

## FILES
- tests/test_fleet_diff_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_fleet_diff_harden.py
