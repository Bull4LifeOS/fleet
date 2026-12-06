import pytest

from superleader import model_match


def test_matches_by_canonical_id():
    models = [
        {"id": "gpt-4", "canonical_id": "openai/gpt-4", "name": "GPT-4"},
        {"id": "claude", "canonical_id": "anthropic/claude", "name": "Claude"},
    ]
    leaderboard = [
        {"id": "openai/gpt-4", "score": 91},
        {"id": "anthropic/claude", "score": 88},
    ]
    out = model_match.match(models, leaderboard)
    assert len(out) == 2
    assert out[0]["score"] == 91
    assert out[1]["score"] == 88


def test_matches_by_normalized_name():
    models = [{"id": "m1", "name": "GPT 4 Turbo"}]
    leaderboard = [{"name": "gpt-4-turbo", "score": 77}]
    out = model_match.match(models, leaderboard)
    assert len(out) == 1
    assert out[0]["score"] == 77


def test_unmatched_returned_without_score():
    models = [
        {"id": "known", "name": "Known", "canonical_id": "known"},
        {"id": "unknown", "name": "Unknown"},
    ]
    leaderboard = [{"id": "known", "score": 5}]
    out = model_match.match(models, leaderboard)
    assert len(out) == 2
    assert out[0]["score"] == 5
    assert "score" not in out[1]


def test_mapping_leaderboard_shape():
    models = [{"id": "m1", "name": "Model One"}]
    leaderboard = {"m1": {"coding": 9, "chat": 7}}
    out = model_match.match(models, leaderboard)
    assert out[0]["scores"] == {"coding": 9, "chat": 7}


def test_slug_helper():
    assert model_match.normalize_slug("Foo Bar/Baz") == "foo-bar-baz"
    # basename variant
    assert "baz" in model_match._slug_variants("Foo Bar/Baz")


def test_importorskip_pattern():
    # module loads on its own
    assert model_match is not None
