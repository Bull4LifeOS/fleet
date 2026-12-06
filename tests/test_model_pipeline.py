import json

from superleader.model_pipeline import assign


def _models_source():
    """Tiny in-memory models.dev api.json shape."""
    return {
        "provider-a": {
            "id": "provider-a",
            "name": "Provider A",
            "models": {
                "free-coder": {
                    "id": "free-coder",
                    "name": "Free Coder",
                    "cost": {"input": 0, "output": 0},
                    "modalities": {"input": ["text"], "output": ["text"]},
                    "limit": {"context": 8192},
                },
                "paid-coder": {
                    "id": "paid-coder",
                    "name": "Paid Coder",
                    "cost": {"input": 1, "output": 1},
                    "modalities": {"input": ["text"], "output": ["text"]},
                    "limit": {"context": 8192},
                },
                "chat-a": {
                    "id": "chat-a",
                    "name": "Chat A",
                    "cost": {"input": 1, "output": 1},
                    "modalities": {"input": ["text"], "output": ["text"]},
                    "limit": {"context": 8192},
                },
                "chat-b": {
                    "id": "chat-b",
                    "name": "Chat B",
                    "cost": {"input": 2, "output": 2},
                    "modalities": {"input": ["text"], "output": ["text"]},
                    "limit": {"context": 8192},
                },
                "mystery-model": {
                    "id": "mystery-model",
                    "name": "Mystery Model",
                    "cost": {"input": 1, "output": 1},
                    "modalities": {"input": ["text"], "output": ["text"]},
                    "limit": {"context": 8192},
                },
            },
        }
    }


def _leaderboard_source():
    """Tiny in-memory leaderboard: free-coder for coding, chat-a for chat."""
    return {
        "free-coder": {"coding": 5},
        "paid-coder": {"coding": 90},
        "chat-a": {"chat": 6},
        "chat-b": {"chat": 8},
    }


def test_assigns_model_per_task_kind_for_two_kinds():
    result = assign(_models_source(), _leaderboard_source())
    # Free model wins coding despite the paid model's higher raw score;
    # chat-a wins chat on score per cost (6/2 beats 8/4).
    assert result["assignments"]["coding"] == "free-coder"
    assert result["assignments"]["chat"] == "chat-a"


def test_unmatched_model_named_in_diagnostics():
    result = assign(_models_source(), _leaderboard_source())
    assert "mystery-model" in result["diagnostics"]["unmatched_models"]


def test_result_serialises_even_when_free_model_wins():
    result = assign(_models_source(), _leaderboard_source())
    assert result["assignments"]["coding"] == "free-coder"
    # A free model's score-per-cost is infinite internally; the public
    # result must carry plain ids so strict JSON encoding never fails.
    text = json.dumps(result, allow_nan=False)
    restored = json.loads(text)
    assert restored["assignments"] == result["assignments"]
    assert "mystery-model" in restored["diagnostics"]["unmatched_models"]


def test_task_kind_without_candidate_is_none():
    board = {
        "ghost-model": {"vision": 10},
        "chat-a": {"chat": 6},
    }
    result = assign(_models_source(), board)
    assert result["assignments"]["vision"] is None
    assert result["assignments"]["chat"] == "chat-a"


def test_assign_from_file_paths(tmp_path):
    models_path = tmp_path / "api.json"
    models_path.write_text(json.dumps(_models_source()), encoding="utf-8")
    board_path = tmp_path / "leaderboard.json"
    board_path.write_text(json.dumps(_leaderboard_source()), encoding="utf-8")

    result = assign(models_path, board_path)
    assert result["assignments"]["coding"] == "free-coder"
    assert result["assignments"]["chat"] == "chat-a"
    assert "mystery-model" in result["diagnostics"]["unmatched_models"]


def test_empty_sources_assign_nothing():
    result = assign({}, {})
    assert result["assignments"] == {}
    assert result["diagnostics"]["unmatched_models"] == []
    json.dumps(result, allow_nan=False)
