## INTENT
Harden leaderboard tests for edge cases and bad input so malformed score files never crash parsing.

## OPEN ROWS
leaderboard.py normalizes object and list score shapes into model to task kind mapping.

## DONE WHEN
- tests/test_leaderboard_harden.py (new) covers missing scores, non-numeric values and empty input.
- tests/test_leaderboard_harden.py (new) covers list-of-records and single-model shapes deterministically.
- `python3 -m pytest -q tests/test_leaderboard_harden.py` passes.

## FILES
- tests/test_leaderboard_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_leaderboard_harden.py
