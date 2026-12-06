import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import leaderboard


def test_object_shape(tmp_path):
    data = {
        "gpt-4": {"coding": 90, "math": 80},
        "claude": {"coding": 85, "math": 82, "missing": None, "bad": "x"},
    }
    path = tmp_path / "lb.json"
    path.write_text(json.dumps(data))
    result = leaderboard.parse(path)
    assert result["gpt-4"] == {"coding": 90, "math": 80}
    assert result["claude"] == {"coding": 85, "math": 82}


def test_list_shape(tmp_path):
    data = [
        {"model": "gpt-4", "scores": {"coding": 90, "math": 80}},
        {"name": "claude", "results": {"coding": 85, "math": 82}},
        {"id": "gemini", "coding": 70, "math": 75, "rank": 3},
    ]
    result = leaderboard.load(data)
    assert result["gpt-4"]["coding"] == 90
    assert result["claude"]["math"] == 82
    # flat numeric fields become scores (non-score metadata included as numeric)
    assert result["gemini"]["coding"] == 70


def test_list_long_format():
    data = [
        {"model": "gpt-4", "task": "coding", "score": 90},
        {"model": "gpt-4", "task": "math", "score": 80},
        {"model": "claude", "task_kind": "coding", "value": 85},
    ]
    result = leaderboard.read(data)
    assert result["gpt-4"] == {"coding": 90, "math": 80}
    assert result["claude"] == {"coding": 85}


def test_missing_and_non_numeric_skipped():
    data = {"m": {"a": 1, "b": None, "c": "no", "d": True, "e": 2.5}}
    result = leaderboard.parse(data)
    assert result["m"] == {"a": 1, "e": 2.5}


def test_empty_and_none():
    assert leaderboard.parse(None) == {}
    assert leaderboard.parse({}) == {}
    assert leaderboard.parse([]) == {}


def test_wrapper_object():
    data = {"models": [{"model": "m1", "scores": {"x": 5}}]}
    result = leaderboard.parse(data)
    assert result["m1"] == {"x": 5}


def test_file_string_path(tmp_path):
    data = {"m": {"t": 7}}
    path = tmp_path / "x.json"
    path.write_text(json.dumps(data))
    result = leaderboard.parse(str(path))
    assert result == data