# Score models by score per cost

INTENT: Compute a score-per-cost value for each matched model and task kind, treating free models as infinite value so they rank first, so the lead picks the cheapest model that is good enough. No model_score module exists yet.

OPEN ROWS: Needs F-match-models.md (and transitively models_dev and leaderboard); if not landed, skip imports with pytest.importorskip.

DONE WHEN:
- tests/test_model_score.py checks free models rank above paid at equal score.
- `python3 -m pytest -q tests/test_model_score.py` passes.
- A model with zero or missing cost is treated as free only when both input and output cost are zero.

FILES:
- superleader/model_score.py (new)
- tests/test_model_score.py (new)

CHECK: `python3 -m pytest -q tests/test_model_score.py`