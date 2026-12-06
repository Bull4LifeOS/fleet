# Pick a model per task kind

INTENT: Pick one model per task kind from scored candidates by highest score per cost with free models first and a stable tie-break by name, so a fleet gets a ready model assignment per task kind. No model_pick module exists yet.

OPEN ROWS: Needs F-score-models.md; if not landed, skip import with pytest.importorskip and accept scored dicts directly.

DONE WHEN:
- tests/test_model_pick.py picks the expected model for two task kinds.
- `python3 -m pytest -q tests/test_model_pick.py` passes.
- Task kinds with no scored candidates return None.

FILES:
- superleader/model_pick.py (new)
- tests/test_model_pick.py (new)

CHECK: `python3 -m pytest -q tests/test_model_pick.py`