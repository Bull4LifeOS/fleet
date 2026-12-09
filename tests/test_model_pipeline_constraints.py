"""Constraint tests for superleader.model_pipeline.assign.

The pipeline is the one call a lead makes, so a per-task-kind constraint must
drop candidates before the pick. These tests use only in-memory dict sources
and pin each supported constraint, the boundary cases, the validation errors
and the diagnostics shape.
"""

import json

import pytest

from superleader import model_pipeline
from superleader.model_pipeline import assign


def _models():
    """In-memory models.dev shape covering every constraint dimension."""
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
                "paid-cheap": {
                    "id": "paid-cheap",
                    "name": "Paid Cheap",
                    "cost": {"input": 1, "output": 1},
                    "modalities": {"input": ["text", "image"], "output": ["text"]},
                    "limit": {"context": 128000},
                },
                "paid-pricey": {
                    "id": "paid-pricey",
                    "name": "Paid Pricey",
                    "cost": {"input": 5, "output": 5},
                    "modalities": {"input": ["text", "image"], "output": ["text"]},
                    "limit": {"context": 128000},
                },
                "paid-vision": {
                    "id": "paid-vision",
                    "name": "Paid Vision",
                    "cost": {"input": 2, "output": 2},
                    "modalities": {"input": ["text", "image"], "output": ["text"]},
                    "limit": {"context": 64000},
                },
                "small-only": {
                    "id": "small-only",
                    "name": "Small Only",
                    "cost": {"input": 1, "output": 1},
                    "modalities": {"input": ["text"], "output": ["text"]},
                    "limit": {"context": 100},
                },
                "boundary": {
                    "id": "boundary",
                    "name": "Boundary",
                    "cost": {"input": 1, "output": 2},
                    "modalities": {"input": ["text", "image"], "output": ["text"]},
                    "limit": {"context": 32768},
                },
                "at-score": {
                    "id": "at-score",
                    "name": "At Score",
                    "cost": {"input": 2, "output": 2},
                    "modalities": {"input": ["text"], "output": ["text"]},
                    "limit": {"context": 32768},
                },
            },
        }
    }


def _rejected_ids(result):
    return [entry["model_id"] for entry in result["diagnostics"]["rejected"]]


def test_min_context_drops_free_model_too_small_for_the_task():
    board = {
        "free-coder": {"coding": 5},
        "paid-cheap": {"coding": 4},
        "paid-pricey": {"coding": 4},
    }

    unfiltered = assign(_models(), board)
    assert unfiltered["assignments"]["coding"] == "free-coder"

    result = assign(
        _models(), board, constraints={"coding": {"min_context": 32768}}
    )
    # paid-cheap has the best score-per-cost among the kept paid models.
    assert result["assignments"]["coding"] == "paid-cheap"
    assert _rejected_ids(result) == ["free-coder"]


def test_require_modality_drops_free_model_without_it():
    board = {
        "free-coder": {"coding": 5, "vision": 9},
        "paid-vision": {"vision": 1},
    }

    unfiltered = assign(_models(), board)
    assert unfiltered["assignments"]["vision"] == "free-coder"

    result = assign(
        _models(),
        board,
        constraints={"vision": {"require_modality": "image"}},
    )
    assert result["assignments"]["vision"] == "paid-vision"
    # A constraint for one task kind does not leak into another.
    assert result["assignments"]["coding"] == "free-coder"
    assert _rejected_ids(result) == ["free-coder"]


def test_max_cost_drops_candidate_over_the_combined_limit():
    board = {
        "paid-cheap": {"coding": 1},
        "paid-pricey": {"coding": 10},
    }

    unfiltered = assign(_models(), board)
    assert unfiltered["assignments"]["coding"] == "paid-pricey"

    result = assign(
        _models(), board, constraints={"coding": {"max_cost": 2}}
    )
    # paid-cheap costs exactly 2 (input 1 + output 1), so it is kept.
    assert result["assignments"]["coding"] == "paid-cheap"
    assert _rejected_ids(result) == ["paid-pricey"]


def test_free_only_drops_every_paid_candidate():
    board = {
        "free-coder": {"budget": 1},
        "paid-cheap": {"budget": 5},
        "paid-pricey": {"paid-only": 8},
    }

    result = assign(
        _models(),
        board,
        constraints={
            "budget": {"free_only": True},
            "paid-only": {"free_only": True},
        },
    )
    assert result["assignments"]["budget"] == "free-coder"
    assert result["assignments"]["paid-only"] is None
    assert sorted(_rejected_ids(result)) == ["paid-cheap", "paid-pricey"]


def test_min_score_drops_below_the_minimum_and_keeps_the_boundary():
    board = {
        "paid-cheap": {"quality": 3},
        "paid-pricey": {"quality": 9},
        "at-score": {"quality": 5},
    }

    unfiltered = assign(_models(), board)
    assert unfiltered["assignments"]["quality"] == "paid-cheap"

    result = assign(
        _models(), board, constraints={"quality": {"min_score": 5}}
    )
    # paid-cheap (3) is below the minimum; at-score is exactly 5 and kept.
    assert result["assignments"]["quality"] == "at-score"
    assert _rejected_ids(result) == ["paid-cheap"]


def test_candidates_exactly_at_every_limit_are_kept():
    board = {"boundary": {"limit-task": 5}}
    result = assign(
        _models(),
        board,
        constraints={
            "limit-task": {
                "require_modality": "text",
                "min_context": 32768,
                "max_cost": 3,
                "min_score": 5,
            }
        },
    )
    assert result["assignments"]["limit-task"] == "boundary"
    assert result["diagnostics"]["rejected"] == []

    free_board = {"free-coder": {"free-limit": 5}}
    free_result = assign(
        _models(),
        free_board,
        constraints={
            "free-limit": {
                "require_modality": "text",
                "min_context": 8192,
                "max_cost": 0,
                "free_only": True,
                "min_score": 5,
            }
        },
    )
    assert free_result["assignments"]["free-limit"] == "free-coder"
    assert free_result["diagnostics"]["rejected"] == []


def test_rejected_diagnostics_name_model_task_constraint_and_reason_and_are_json_safe():
    board = {
        "free-coder": {"coding": 5},
        "paid-cheap": {"coding": 4},
    }
    result = assign(
        _models(), board, constraints={"coding": {"min_context": 32768}}
    )

    rejected = result["diagnostics"]["rejected"]
    assert isinstance(rejected, list)
    assert len(rejected) == 1
    entry = rejected[0]
    assert entry["model_id"] == "free-coder"
    assert entry["task_kind"] == "coding"
    assert entry["constraint"] == "context_limit"
    assert "context_limit" in entry["reason"]

    # The scored candidates carry an infinite score-per-cost internally; the
    # public diagnostics must stay JSON-safe all the same.
    restored = json.loads(json.dumps(result, allow_nan=False))
    assert restored["diagnostics"]["rejected"] == rejected


def test_all_candidates_rejected_assigns_none():
    board = {"small-only": {"tiny": 5}}
    result = assign(
        _models(), board, constraints={"tiny": {"min_context": 100000}}
    )
    assert result["assignments"]["tiny"] is None
    assert _rejected_ids(result) == ["small-only"]
    json.dumps(result, allow_nan=False)


def test_unknown_constraint_key_raises_before_any_pick(monkeypatch):
    def fail_if_called(*args, **kwargs):
        raise AssertionError("pick ran before the constraints were validated")

    monkeypatch.setattr(model_pipeline.model_pick, "pick", fail_if_called)

    with pytest.raises(ValueError) as excinfo:
        assign(
            _models(),
            {"free-coder": {"coding": 5}},
            constraints={"coding": {"bogus": 1}},
        )
    message = str(excinfo.value)
    assert "coding" in message
    assert "bogus" in message


def test_non_mapping_per_kind_value_raises_before_any_pick(monkeypatch):
    def fail_if_called(*args, **kwargs):
        raise AssertionError("pick ran before the constraints were validated")

    monkeypatch.setattr(model_pipeline.model_pick, "pick", fail_if_called)

    with pytest.raises(ValueError) as excinfo:
        assign(
            _models(),
            {"free-coder": {"coding": 5}},
            constraints={"coding": ["min_context", 5]},
        )
    assert "coding" in str(excinfo.value)


def test_without_constraints_every_result_is_unchanged():
    board = {
        "free-coder": {"coding": 5, "vision": 9},
        "paid-cheap": {"coding": 4},
        "paid-pricey": {"coding": 4},
        "paid-vision": {"vision": 1},
    }
    baseline = assign(_models(), board)

    for constraints in (None, {}):
        result = assign(_models(), board, constraints=constraints)
        assert result["assignments"] == baseline["assignments"]
        assert result["diagnostics"]["rejected"] == []
