# Chain public data into per-task model picks

INTENT: Chain the landed models_dev, leaderboard, model_match, model_score and model_pick steps behind one call that takes a models.dev api.json source and a leaderboard source and returns a per-task-kind assignment plus diagnostics, so a lead gets picks without hand-wiring five modules. Expose `assign(models_source, leaderboard_source)` returning `{"assignments": {task_kind: model_id or None}, "diagnostics": {...}}` where diagnostics names the unmatched models. Standard library only, no network.

OPEN ROWS: Builds only on the five landed F modules named in INTENT. Neighbours F-r2-cli-models.md and F-r2-howto-models.md expose the same flow as a command and an example, share no files with this row, and are not imported here.

DONE WHEN:
- tests/test_model_pipeline.py loads tiny in-memory models and leaderboard sources, checks the assignment for two task kinds, and checks the unmatched model is named in diagnostics
- tests/test_model_pipeline.py checks the result serialises with `json.dumps(result, allow_nan=False)` even when a free model wins
- `python3 -m pytest -q tests/test_model_pipeline.py` passes

FILES:
- superleader/model_pipeline.py (new)
- tests/test_model_pipeline.py (new)

CHECK: python3 -m pytest -q tests/test_model_pipeline.py
