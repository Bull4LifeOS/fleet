## INTENT
Harden model_pipeline tests for edge cases and bad input so end-to-end assignment never crashes on bad sources.

## OPEN ROWS
model_pipeline.py wires models_dev, leaderboard, model_match, model_score and model_pick together.

## DONE WHEN
- tests/test_model_pipeline_harden.py (new) covers missing sources, empty data and malformed constraints.
- tests/test_model_pipeline_harden.py (new) covers diagnostics for unmatched models deterministically.
- `python3 -m pytest -q tests/test_model_pipeline_harden.py` passes.

## FILES
- tests/test_model_pipeline_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_model_pipeline_harden.py
