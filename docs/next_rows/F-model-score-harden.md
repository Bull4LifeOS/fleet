## INTENT
Harden model_score tests for edge cases and bad input so scoring never crashes on malformed candidates.

## OPEN ROWS
model_score.py stamps task kind, raw score, total cost and score per cost onto model copies.

## DONE WHEN
- tests/test_model_score_harden.py (new) covers missing costs, non-numeric scores and empty task kinds.
- tests/test_model_score_harden.py (new) covers free model infinite score per cost deterministically.
- `python3 -m pytest -q tests/test_model_score_harden.py` passes.

## FILES
- tests/test_model_score_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_model_score_harden.py
