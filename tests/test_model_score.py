import math
import pytest

pytest.importorskip("superleader.model_score")

from superleader import model_score as ms


def _free():
    return {"id": "free", "name": "free", "score": 5,
            "cost": {"input": 0, "output": 0}}


def _paid():
    return {"id": "paid", "name": "paid", "score": 5,
            "cost": {"input": 1, "output": 2}}


def test_free_ranks_above_paid_at_equal_score():
    models = [_paid(), _free()]
    ranked = ms.rank(models)
    assert [m["id"] for m in ranked] == ["free", "paid"]


def test_free_score_per_cost_is_infinite():
    assert ms.score(_free()) == float("inf")
    assert ms.score_per_cost(_free()) == float("inf")
    assert ms.value(_free()) == float("inf")


def test_paid_score_per_cost():
    # 5 / (1+2) = 1.666...
    assert abs(ms.score(_paid()) - 5.0 / 3.0) < 1e-9


def test_zero_or_missing_cost_free_only_both_zero():
    # both zero -> free
    assert ms.is_free({"score": 1, "cost": {"input": 0, "output": 0}}) is True
    # only input zero -> not free
    assert ms.is_free({"score": 1, "cost": {"input": 0, "output": 5}}) is False
    # only output zero -> not free
    assert ms.is_free({"score": 1, "cost": {"input": 5, "output": 0}}) is False
    # missing both -> free
    assert ms.is_free({"score": 1}) is True
    # missing one side with other >0 -> not free
    assert ms.is_free({"score": 1, "cost": {"input": 5}}) is False
    assert ms.is_free({"score": 1, "cost": {"output": 5}}) is False


def test_task_kind_selection():
    m = {"id": "m", "cost": {"input": 1, "output": 1},
         "scores": {"coding": 8, "chat": 3}}
    assert ms.score(m, "coding") == 8.0 / 2.0
    assert ms.score(m, "chat") == 3.0 / 2.0


def test_annotate():
    out = ms.annotate(_free(), "coding")
    assert out["free"] is True
    assert out["score_per_cost"] == float("inf")


def test_best():
    assert ms.best([_paid(), _free()])["id"] == "free"
