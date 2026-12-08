"""Edge-case hardening tests for superleader.model_pipeline.

These pin how the public ``assign`` (and its aliases) treat empty,
missing, wrongly-typed, unicode, very long, and otherwise hostile
input from a user's repository, so a lead agent never crashes on it.
Tests that found a bug say so in their docstring.
"""

import io
import json
from pathlib import Path

from superleader import model_pipeline
from superleader.model_pipeline import assign, assign_models, run


def _models(*ids, cost=None):
    """Tiny in-memory models.dev shape with one model per id."""
    cost = {"input": 1, "output": 1} if cost is None else cost
    return {
        "provider-a": {
            "id": "provider-a",
            "models": {
                model_id: {"id": model_id, "name": model_id, "cost": cost}
                for model_id in ids
            },
        }
    }


def _assert_empty(result):
    assert result["assignments"] == {}
    assert result["diagnostics"]["model_count"] == 0
    assert result["diagnostics"]["unmatched_models"] == []
    json.dumps(result, allow_nan=False)


class _BoomReader:
    """Fake file-like whose read() fails like a broken I/O source."""

    def __init__(self, error):
        self._error = error

    def read(self, *args, **kwargs):
        raise self._error


def test_empty_and_missing_inputs_assign_nothing():
    """Empty/missing sources give empty assignments, not a crash."""
    _assert_empty(assign())
    _assert_empty(assign(None, None))
    _assert_empty(assign({}, {}))
    _assert_empty(assign([], []))
    _assert_empty(assign("", ""))
    _assert_empty(assign("   ", "\n\t"))
    missing = Path("/no/such/dir/api.json")
    _assert_empty(assign(missing, missing))
    _assert_empty(assign("/no/such/api.json", "/no/such/board.json"))


def test_wrong_types_assign_nothing_without_crashing():
    """Wrongly-typed sources (numbers, objects, sets, bad bytes) degrade to empty."""
    for source in (123, 3.5, True, object(), {1, 2}, (1, 2), b"\xff\xfe\x00"):
        _assert_empty(assign(source, source))
    _assert_empty(assign(models=123, leaderboard=object()))
    _assert_empty(assign(data=None, scores=None, nonsense=object()))


def test_bad_json_and_non_object_json_assign_nothing():
    """Malformed or non-object JSON text is treated as no data."""
    _assert_empty(assign("{not json", "[also not"))
    _assert_empty(assign("null", "42"))
    _assert_empty(assign(io.StringIO(""), io.StringIO("  ")))
    _assert_empty(assign(io.BytesIO(b"\xff\xfe"), io.BytesIO(b"\x00")))


def test_unicode_and_very_long_strings_survive():
    """Unicode ids/tasks and very long strings round-trip intact."""
    model_id = "café-modèle-🚀"
    long_task = "tâche-" + "é" * 2000
    source = _models(model_id)
    # Give the model a very long display name as well.
    source["provider-a"]["models"][model_id]["name"] = "Modèle " + "é" * 5000
    board = {model_id: {"codïng-🚀": 9, long_task: 1}}
    result = assign(source, board)
    assert result["assignments"]["codïng-🚀"] == model_id
    assert result["assignments"][long_task] == model_id
    assert result["diagnostics"]["matched_models"] == [model_id]
    json.dumps(result, allow_nan=False)


def test_windows_style_paths_do_not_crash():
    """Windows-style paths that do not exist here degrade to empty."""
    _assert_empty(assign(r"C:\Users\someone\api.json", r"D:\boards\board.json"))
    _assert_empty(assign(Path(r"C:\missing\api.json"), r"C:\missing\board.json"))


def test_directory_and_invalid_utf8_paths_do_not_crash(tmp_path):
    """Bug found: a directory Path raised IsADirectoryError and a
    non-UTF-8 file raised UnicodeDecodeError out of the models reader."""
    bad = tmp_path / "api.json"
    bad.write_bytes(b"\xff\xfe\x00not json")
    _assert_empty(assign(bad, bad))
    _assert_empty(assign(tmp_path, tmp_path))
    _assert_empty(assign(tmp_path, {}))
    _assert_empty(assign({}, tmp_path))


def test_raising_file_like_never_crashes_pipeline():
    """Bug found: a file-like whose read() raises propagated out of
    assign() when used as the models source."""
    board = {"m": {"coding": 5}}
    result = assign(_BoomReader(OSError("fake io failure")), board)
    # The board still publishes the task kind; it just has no candidate.
    assert result["assignments"] == {"coding": None}
    assert result["diagnostics"]["model_count"] == 0
    json.dumps(result, allow_nan=False)

    result = assign(_models("m"), _BoomReader(RuntimeError("fake read failure")))
    assert result["assignments"] == {}
    assert result["diagnostics"]["unmatched_models"] == ["m"]

    _assert_empty(assign(_BoomReader(OSError("boom")), _BoomReader(OSError("boom"))))


def test_injected_reader_failure_keeps_board_task_slots(monkeypatch):
    """Bug found: an injected failure of the models reader (the module's
    only I/O) crashed assign(); now the board's slots survive as None."""

    def boom(source=None):
        raise OSError("injected reader failure")

    monkeypatch.setattr(model_pipeline.models_dev, "read", boom)
    result = assign(_models("m"), {"m": {"coding": 5}})
    assert result["assignments"] == {"coding": None}
    assert result["diagnostics"]["task_kinds"] == ["coding"]
    json.dumps(result, allow_nan=False)


def test_huge_int_score_does_not_crash_and_other_tasks_still_assign():
    """Bug found: a score of 10**400 raised OverflowError inside the
    matcher (float conversion), losing every other assignment too."""
    board = {"big": {"huge": 10**400}, "m": {"coding": 5}}
    result = assign(_models("big", "m"), board)
    assert result["assignments"]["huge"] is None
    assert result["assignments"]["coding"] == "m"
    json.dumps(result, allow_nan=False)


def test_huge_int_cost_does_not_crash():
    """Bug found: a cost of 10**400 raised OverflowError while scoring,
    crashing the whole pipeline instead of leaving the task unassigned."""
    result = assign(_models("m", cost={"input": 10**400, "output": 1}), {"m": {"coding": 5}})
    assert result["assignments"] == {"coding": None}
    assert result["diagnostics"]["matched_models"] == ["m"]
    json.dumps(result, allow_nan=False)


def test_self_referential_inputs_do_not_crash():
    """Bug found: a self-referential leaderboard dict recursed until
    RecursionError escaped leaderboard parsing and crashed assign()."""
    board = {}
    board["self"] = board
    result = assign(_models("m"), board)
    assert result["assignments"] == {}
    assert result["diagnostics"]["unmatched_models"] == ["m"]
    json.dumps(result, allow_nan=False)

    weird = {}
    weird["self"] = weird
    _assert_empty(assign(weird, {}))


def test_boundary_scores_zero_negative_and_non_finite_are_json_safe():
    """Boundary scores (0, negative, inf, -inf, nan) never break the
    JSON-safe public result; zero/negative scores still assign."""
    for score in (0, 0.0, -5):
        result = assign(_models("m"), {"m": {"coding": score}})
        assert result["assignments"]["coding"] == "m"
        json.dumps(result, allow_nan=False)
    for score in (float("inf"), float("-inf"), float("nan")):
        result = assign(_models("m"), {"m": {"coding": score}})
        assert set(result["assignments"]) == {"coding"}
        json.dumps(result, allow_nan=False)


def test_non_finite_costs_do_not_crash():
    """Inf/nan costs are treated as ordinary (if odd) costs, not crashes."""
    for cost in ({"input": float("inf"), "output": 1}, {"input": float("nan"), "output": 1}):
        result = assign(_models("m", cost=cost), {"m": {"coding": 5}})
        assert result["assignments"]["coding"] == "m"
        json.dumps(result, allow_nan=False)


def test_odd_ids_and_key_types_do_not_crash():
    """Int/None task keys, int model ids, and empty ids degrade sanely."""
    # Int model id is stringified, matching the "42" leaderboard key.
    result = assign(_models(42), {"42": {"coding": 5}})
    assert result["assignments"]["coding"] == "42"

    # Non-string task keys become their string form, as the board parser does.
    result = assign(_models("m"), {"m": {42: 5, None: 6}})
    assert set(result["assignments"]) == {"42", "None"}
    assert set(result["assignments"].values()) == {"m"}

    # A model with no usable id can match a slot but reports None.
    source = {"p": {"models": {"x": {"id": "", "name": "", "cost": {"input": 1, "output": 1}}}}}
    result = assign(source, {"x": {"coding": 5}})
    assert result["assignments"]["coding"] is None

    # Board values that are not score mappings publish no task kinds.
    for board in ({"m": None}, {"m": [1, 2]}, {"m": "hi"}):
        result = assign(_models("m"), board)
        assert result["assignments"] == {}
        assert result["diagnostics"]["unmatched_models"] == ["m"]
        json.dumps(result, allow_nan=False)


def test_scoring_failure_for_one_task_does_not_lose_the_other(monkeypatch):
    """Bug found (via injection): if scoring raised for one task kind,
    assign() crashed instead of leaving only that kind unassigned."""
    original = model_pipeline.model_score.score_models

    def flaky(models, task_kind=None):
        if task_kind == "boom":
            raise RuntimeError("injected scoring failure")
        return original(models, task_kind)

    monkeypatch.setattr(model_pipeline.model_score, "score_models", flaky)
    result = assign(_models("m"), {"m": {"coding": 5, "boom": 9}})
    assert result["assignments"]["coding"] == "m"
    assert result["assignments"]["boom"] is None
    json.dumps(result, allow_nan=False)


def test_pick_failure_leaves_task_unassigned_not_crashing(monkeypatch):
    """Bug found (via injection): if picking raised, assign() crashed;
    now that task kind is simply unassigned."""

    def boom(models, task_kind=None):
        raise RuntimeError("injected pick failure")

    monkeypatch.setattr(model_pipeline.model_pick, "pick", boom)
    result = assign(_models("m"), {"m": {"coding": 5}})
    assert result["assignments"] == {"coding": None}
    assert result["diagnostics"]["matched_models"] == ["m"]
    json.dumps(result, allow_nan=False)


def test_matcher_failure_falls_back_to_unmatched_models(monkeypatch):
    """Bug found (via injection): if matching raised, assign() crashed;
    now every model is reported unmatched instead of being lost."""

    def boom(models, board):
        raise RuntimeError("injected matching failure")

    monkeypatch.setattr(model_pipeline.model_match, "match", boom)
    result = assign(_models("m"), {"m": {"coding": 5}})
    assert result["assignments"] == {"coding": None}
    assert result["diagnostics"]["unmatched_models"] == ["m"]
    assert result["diagnostics"]["model_count"] == 1
    json.dumps(result, allow_nan=False)


def test_run_and_assign_models_aliases_handle_bad_input():
    """The run/assign_models aliases share assign()'s hardening."""
    assert run is assign
    assert assign_models is assign
    _assert_empty(run(None, None))
    _assert_empty(assign_models(_BoomReader(OSError("boom")), {}))
