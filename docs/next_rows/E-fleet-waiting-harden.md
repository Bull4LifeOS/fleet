## INTENT
Harden fleet_waiting tests for edge cases and bad input so malformed ready notes never crash waiting reports.

## OPEN ROWS
fleet_waiting.py joins status note extraction with ready_note parsing for rows waiting on the lead.

## DONE WHEN
- tests/test_fleet_waiting_harden.py (new) covers missing notes, bad timestamps and non-dict rows without raising.
- tests/test_fleet_waiting_harden.py (new) covers branch, sha and age fields for valid waiting rows.
- `python3 -m pytest -q tests/test_fleet_waiting_harden.py` passes.

## FILES
- tests/test_fleet_waiting_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_fleet_waiting_harden.py
