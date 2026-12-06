# Match models to leaderboard entries

INTENT: Match each model record to its leaderboard entry by id, canonical id, name, or a normalized slug, so scores attach to the right model even when the two sources name them differently. No model_match module exists yet.

OPEN ROWS: Needs F-models-dev.md and F-leaderboard.md; if either has not landed, skip imports with pytest.importorskip and match on plain dicts.

DONE WHEN:
- tests/test_model_match.py matches by canonical id and by normalized name.
- `python3 -m pytest -q tests/test_model_match.py` passes.
- Unmatched models are returned with no score, not dropped.

FILES:
- superleader/model_match.py (new)
- tests/test_model_match.py (new)

CHECK: `python3 -m pytest -q tests/test_model_match.py`