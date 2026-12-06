import math
import pytest

from superleader import model_pick as mp


def _candidates():
    return [
        {
            "task_kind": "coding",
            "id": "paid-coder",
            "name": "paid-coder",
            "score": 8,
            "cost": {"input": 1, "output": 1},
        },
        {
            "task_kind": "coding",
            "id": "free-coder",
            "name": "free-coder",
            "score": 5,
            "cost": {"input": 0, "output": 0},
        },
        {
            "task_kind": "chat",
            "id": "chat-a",
            "name": "chat-a",
            "score": 3,
            "cost": {"input": 1, "output": 1},
        },
        {
            "task_kind": "chat",
            "id": "chat-b",
            "name": "chat-b",
            "score": 6,
            "cost": {"input": 2, "output": 2},
        },
    ]


def test_picks_expected_model_for_two_task_kinds():
    picked = mp.pick(_candidates())
    assert picked["coding"] == "free-coder"
    assert picked["chat"] == "chat-a"


def test_task_kind_no_candidates_returns_none():
    assert mp.pick(_candidates(), "nope") is None
    assert mp.pick([], "coding") is None
    assert mp.pick([]) == {}


def test_free_ranks_above_paid():
    cands = [
        {"task_kind": "t", "id": "paid", "name": "paid", "score": 100,
         "cost": {"input": 1, "output": 1}},
        {"task_kind": "t", "id": "free", "name": "free", "score": 1,
         "cost": {"input": 0, "output": 0}},
    ]
    assert mp.pick(cands, "t") == "free"


def test_tie_break_by_name():
    cands = [
        {"task_kind": "t", "id": "b", "name": "b", "score": 4, "cost": {"input": 1, "output": 1}},
        {"task_kind": "t", "id": "a", "name": "a", "score": 4, "cost": {"input": 1, "output": 1}},
    ]
    assert mp.pick(cands, "t") == "a"


def test_missing_task_kind_in_mapping():
    picked = mp.pick(_candidates())
    assert picked["missing"] is None


def test_importorskip_style():
    import superleader.model_pick as m
    assert m is not None
    assert hasattr(m, "pick")
