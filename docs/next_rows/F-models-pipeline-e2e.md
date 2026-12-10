## INTENT
Exercise model selection end to end from models.dev-shaped data and a leaderboard through model_pipeline.

## OPEN ROWS
model_pipeline.assign wires all five model steps and returns assignments plus diagnostics.

## DONE WHEN
- tests/test_models_pipeline_e2e.py (new) runs assign on the documented fixtures and asserts coding and chat winners.
- tests/test_models_pipeline_e2e.py (new) asserts diagnostics list unmatched models deterministically.
- `python3 -m pytest -q tests/test_models_pipeline_e2e.py` passes.

## FILES
- tests/test_models_pipeline_e2e.py (new)

## CHECK
python3 -m pytest -q tests/test_models_pipeline_e2e.py
