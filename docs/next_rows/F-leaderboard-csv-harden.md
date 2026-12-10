## INTENT
Harden leaderboard_csv tests for edge cases and bad input so CSV parsing never crashes on malformed files.

## OPEN ROWS
leaderboard_csv.py parses leaderboard numbers from CSV into the normalized score mapping.

## DONE WHEN
- tests/test_leaderboard_csv_harden.py (new) covers missing headers, bad numbers and empty files.
- tests/test_leaderboard_csv_harden.py (new) covers quoted fields and unicode model ids deterministically.
- `python3 -m pytest -q tests/test_leaderboard_csv_harden.py` passes.

## FILES
- tests/test_leaderboard_csv_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_leaderboard_csv_harden.py
