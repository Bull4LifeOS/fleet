## INTENT
Harden model_match tests for edge cases and bad input so joining scores never crashes on malformed models.

## OPEN ROWS
model_match.py joins leaderboard scores onto model records by id, name and slug.

## DONE WHEN
- tests/test_model_match_harden.py (new) covers empty inputs, None models and missing score keys.
- tests/test_model_match_harden.py (new) covers unmatched models kept and slug fallback deterministically.
- `python3 -m pytest -q tests/test_model_match_harden.py` passes.

## FILES
- tests/test_model_match_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_model_match_harden.py
