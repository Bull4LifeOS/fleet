"""Edge-case hardening tests for superleader.model_score.

These pin behaviour on the messy input a lead agent meets in a user's
repository: empty/missing models, wrong types, hostile task kinds, huge
and non-finite numbers, cyclic or deeply nested containers, unicode and
Windows-style path strings, injected I/O failures, and boundary values.
Tests whose docstring says "Bug found" crashed, recursed forever, or
misranked under the old code; the fix is in superleader/model_score.py.
"""

import builtins
import math
import socket
import subprocess
from decimal import Decimal
from fractions import Fraction

import pytest

from superleader import model_score as ms


def test_empty_and_missing_input_never_crashes():
    """Pin: None/empty containers score as empty lists or missing (free)."""
    assert ms.score_models(None) == []
    assert ms.score_models([]) == []
    assert ms.score_models(()) == []
    assert ms.rank(None) == []
    assert ms.rank([]) == []
    assert ms.best(None) is None
    assert ms.best([]) is None
    assert ms.raw_score(None) is None
    assert ms.raw_score({}) is None
    assert ms.cost(None) == 0.0
    assert ms.cost({}) == 0.0
    # Missing cost on both sides counts as free, so an empty model is free.
    assert ms.is_free(None) is True
    assert ms.is_free({}) is True
    assert ms.score({}) == float("inf")
    out = ms.annotate(None)
    assert out["score"] == 0.0
    assert out["free"] is True
    assert out["score_per_cost"] == float("inf")


def test_wrong_types_are_missing_not_crashes():
    """Pin: bool/bytes/complex/list values are missing; numeric strings coerce."""
    # bool is not a number here, bytes/complex are not parsed numbers.
    assert ms.raw_score({"score": True, "cost": 1}) is None
    assert ms.score({"score": True, "cost": 1}) == 0.0
    assert ms.raw_score({"score": b"5", "cost": 1}) is None
    assert ms.raw_score({"score": 1 + 2j, "cost": 1}) is None
    assert ms.raw_score({"score": [5], "cost": 1}) is None
    assert ms.cost({"cost": [1, 2]}) == 0.0
    assert ms.cost({"cost": b"3"}) == 0.0
    # A bare string is one (weird) model, never iterated character by character.
    assert ms.rank("hello") == ["hello"]
    scored = ms.score_models("hello")
    assert len(scored) == 1
    assert scored[0]["model"] == "hello"
    # Numeric strings, including surrounding whitespace, still coerce.
    assert ms.score({"score": " 9 ", "cost": " 3 "}) == 3.0
    assert ms.raw_score({"score": "   ", "cost": 1}) is None


def test_decimal_and_fraction_scores_are_numbers():
    """Bug found: Decimal/Fraction scores and costs were treated as missing
    (both sides missing made the model free, hence infinite value)."""
    assert ms.score({"score": Decimal("5"), "cost": Decimal("2")}) == 2.5
    assert ms.score({"score": Fraction(5, 1), "cost": Fraction(2, 1)}) == 2.5
    assert ms.cost({"cost": Decimal("3")}) == 3.0
    assert ms.is_free({"score": Decimal("5"), "cost": Decimal("2")}) is False


def test_unhashable_or_hostile_task_kind_falls_back_to_single_score():
    """Bug found: a list/dict/set task_kind (or one whose __str__ raises)
    crashed with TypeError in score/annotate/rank instead of falling back."""
    model = {"score": 4, "cost": {"input": 1, "output": 1}}
    for task_kind in (["coding"], {"coding": 1}, {"coding"}):
        assert ms.score(model, task_kind) == 2.0
        assert ms.raw_score(model, task_kind) == 4.0
        assert ms.annotate(model, task_kind)["score_per_cost"] == 2.0
    # The fallback also applies when the requested task is only in a mapping.
    mapped = {"scores": {"coding": 9}, "score": 4, "cost": 2}
    assert ms.raw_score(mapped, ["coding"]) == 4.0
    ranked = ms.rank(
        [{"id": "b", "score": 1, "cost": 1}, {"id": "a", "score": 4, "cost": 1}],
        ["coding"],
    )
    assert [m["id"] for m in ranked] == ["a", "b"]

    class _BadStr:
        def __str__(self):
            raise RuntimeError("boom __str__")

    assert ms.score(model, _BadStr()) == 2.0


def test_huge_integers_saturate_instead_of_overflow():
    """Bug found: float(10**400) raised OverflowError from every public
    function instead of saturating to infinity like float('1e400').

    A single call still sees the saturated value; a batch instead drops
    the row whose cost saturates, so it cannot win with a zero
    denominator.
    """
    assert ms.raw_score({"score": 10**400}) == float("inf")
    assert ms.raw_score({"score": -(10**400)}) == float("-inf")
    assert ms.cost({"cost": 10**400}) == float("inf")
    assert ms.is_free({"cost": 10**400}) is False
    assert ms.score({"score": 10**400, "cost": 1}) == float("inf")
    huge_cost = {"id": "huge", "score": 5, "cost": {"input": 10**400, "output": 1}}
    assert ms.score(huge_cost) == 0.0
    # One unscoreable row must not make the batch look like a bargain.
    assert [m["id"] for m in ms.score_models([huge_cost, {"id": "ok", "score": 1, "cost": 1}])] == ["ok"]


def test_cyclic_values_and_containers_terminate():
    """Bug found: a self-referential score/cost wrapper recursed in
    _as_number, and a self-referential container model recursed forever
    through annotate -> score_per_cost -> score_models (RecursionError;
    a branching cycle could run effectively forever, timing out the suite)."""
    cyclic = {}
    cyclic["value"] = cyclic
    assert ms.score({"scores": {"coding": cyclic}, "cost": 1}, "coding") == 0.0
    assert ms.cost({"score": 5, "cost": {"input": cyclic, "output": 1}}) == 1.0

    container = {}
    container["models"] = [container, container]
    scored = ms.score(container)
    assert len(scored) == 2
    assert isinstance(scored[0]["score_per_cost"], float)
    annotated = ms.annotate(container)
    assert isinstance(annotated["score_per_cost"], float)
    assert math.isinf(annotated["score_per_cost"])


def test_deeply_nested_models_do_not_blow_up_repr():
    """Bug found (the 600 s timeout): annotate stored the list result of
    score_per_cost under both score_per_cost and value, so repr() of a
    nested annotated model doubled at every level and never finished;
    deeply nested value wrappers also hit RecursionError in _as_number."""
    deep_value = 7
    for _ in range(50):
        deep_value = {"value": deep_value}
    assert ms.raw_score({"scores": {"coding": deep_value}, "cost": 1}, "coding") == 7.0

    absurd_value = 7
    for _ in range(5000):
        absurd_value = {"value": absurd_value}
    # Beyond the unwrap cap the value is treated as missing, not a crash.
    assert ms.raw_score({"scores": {"coding": absurd_value}, "cost": 1}, "coding") is None

    nested = [{"score": 1, "cost": 1}]
    for _ in range(60):
        nested = [nested]
    annotated = ms.annotate(nested)
    assert isinstance(annotated["score_per_cost"], float)
    # Linear, not exponential: the old code's repr here never terminated.
    assert len(repr(annotated)) < 5000
    scored = ms.score(nested)
    assert len(scored) == 1
    assert isinstance(scored[0]["score_per_cost"], float)


def test_nan_scores_sink_to_the_bottom_of_rank():
    """Bug found: a NaN score-per-cost made rank's tuple comparisons
    arbitrary, so a NaN model could outrank finite positive models."""
    assert math.isnan(ms.score({"score": float("nan"), "cost": 1}))
    models = [
        {"id": "nan", "score": float("nan"), "cost": 1},
        {"id": "neg", "score": -1, "cost": 1},
        {"id": "pos", "score": 1, "cost": 1},
        {"id": "free", "score": 0, "cost": 0},
    ]
    assert [m["id"] for m in ms.rank(models)] == ["free", "pos", "neg", "nan"]
    # A NaN cost sinks the same way, below a finite paid model.
    models = [
        {"id": "nancost", "score": 100, "cost": {"input": float("nan"), "output": 0}},
        {"id": "pos", "score": 1, "cost": 1},
    ]
    assert [m["id"] for m in ms.rank(models)] == ["pos", "nancost"]


def test_negative_and_cancelling_costs_are_not_free():
    """Bug found: rank rewarded a non-free model whose summed cost was
    zero or negative as if it had infinite value, while is_free said
    False.  score_per_cost keeps its legacy inf signal (model_pick
    relies on it to detect an invalid cost), but rank now sinks such
    rows instead of ranking them above finite paid models."""
    cancelling = {"score": 6, "cost": {"input": -1, "output": 1}}
    assert ms.is_free(cancelling) is False
    assert ms.cost(cancelling) == 0.0
    assert ms.score(cancelling) == float("inf")
    negative = {"score": 6, "cost": -2}
    assert ms.is_free(negative) is False
    assert ms.score(negative) == float("inf")
    models = [
        {"id": "neg", "score": 1, "cost": -5},
        {"id": "paid", "score": 100, "cost": 1},
        {"id": "free", "score": 0, "cost": 0},
    ]
    assert [m["id"] for m in ms.rank(models)] == ["free", "paid", "neg"]


def test_boundary_values():
    """Pin: zero, negative zero, tiny, infinite, and negative scores."""
    assert ms.score({"score": 0, "cost": 1}) == 0.0
    assert ms.score({"score": 0, "cost": 0}) == float("inf")
    assert ms.is_free({"score": 1, "cost": -0.0}) is True
    assert ms.score({"score": 1, "cost": {"input": 1e-12, "output": 0}}) == 1e12
    assert ms.score({"score": 5, "cost": {"input": float("inf"), "output": 0}}) == 0.0
    assert ms.score({"score": float("inf"), "cost": 1}) == float("inf")
    # A paid infinite score still ranks below a free model.
    models = [
        {"id": "paidinf", "score": float("inf"), "cost": 1},
        {"id": "free", "score": 1, "cost": 0},
    ]
    assert [m["id"] for m in ms.rank(models)] == ["free", "paidinf"]
    models = [
        {"id": "neg", "score": -5, "cost": 1},
        {"id": "zero", "score": 0, "cost": 1},
        {"id": "pos", "score": 5, "cost": 1},
    ]
    assert [m["id"] for m in ms.rank(models)] == ["pos", "zero", "neg"]


def test_unicode_windows_paths_and_very_long_strings():
    """Pin: unicode task kinds/names, Windows path ids and task kinds, and
    very long strings are preserved and compared by code point."""
    assert ms.score({"scores": {"codage-\U0001f600": 8}, "cost": 2}, "codage-\U0001f600") == 4.0
    win_id = r"C:\models\a.onnx"
    assert ms.annotate({"id": win_id, "score": 2, "cost": 1})["id"] == win_id
    assert ms.raw_score({"scores": {r"C:\coding": 5}, "cost": 1}, r"C:\coding") == 5.0
    tied = [
        {"id": r"C:\b", "score": 1, "cost": 1},
        {"id": r"C:\a", "score": 1, "cost": 1},
    ]
    assert [m["id"] for m in ms.rank(tied)] == [r"C:\a", r"C:\b"]
    tied = [
        {"id": "\U0001f600", "score": 1, "cost": 1},
        {"id": "é", "score": 1, "cost": 1},
        {"id": "a", "score": 1, "cost": 1},
    ]
    assert [m["id"] for m in ms.rank(tied)] == ["a", "é", "\U0001f600"]
    long_name = "é" * 5000
    assert ms.annotate({"id": long_name, "score": 1, "cost": 1})["id"] == long_name
    assert ms.raw_score({"score": "9" * 5000}) == float("inf")
    assert ms.raw_score({"score": "a" * 5000}) is None


def test_injected_io_subprocess_and_network_failures_are_never_used():
    """Pin: the module is pure computation; faking every I/O, subprocess,
    and network entry point to raise must not affect scoring at all."""
    def boom(*args, **kwargs):
        raise OSError("injected failure")

    import unittest.mock as mock

    with mock.patch.object(builtins, "open", boom), \
            mock.patch.object(socket, "create_connection", boom), \
            mock.patch.object(socket, "socket", boom), \
            mock.patch.object(subprocess, "run", boom), \
            mock.patch.object(subprocess, "Popen", boom):
        paid = {"id": "paid", "score": 5, "cost": {"input": 1, "output": 2}}
        free = {"id": "free", "score": 5, "cost": {"input": 0, "output": 0}}
        assert ms.score_per_cost(paid) == pytest.approx(5.0 / 3.0)
        assert [m["id"] for m in ms.rank([paid, free])] == ["free", "paid"]
        assert ms.annotate(free)["free"] is True


def test_objects_with_raising_attributes_keep_readable_ones():
    """Bug found: _candidates built the attribute dict in one comprehension,
    so a single property that raised discarded every readable attribute."""
    class _Partial:
        score = 6
        input_cost = 1
        output_cost = 1

        @property
        def name(self):
            raise RuntimeError("boom name property")

    assert ms.score(_Partial()) == 3.0

    class _BadDir:
        def __dir__(self):
            raise RuntimeError("boom __dir__")

    # An unreadable object scores as a missing/free model, never a crash.
    assert ms.score(_BadDir()) == float("inf")


def test_annotate_does_not_mutate_the_input_model():
    """Pin: annotate returns a copy; the caller's dict is unchanged."""
    model = {"score": 1, "cost": 1}
    out = ms.annotate(model)
    assert model == {"score": 1, "cost": 1}
    assert out["score_per_cost"] == 1.0
