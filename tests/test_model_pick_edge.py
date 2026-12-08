"""Edge cases for superleader.model_pick: messy input must never crash a pick.

The lead agent runs this kit on a user's repository, so empty boards,
missing files, odd types, unicode titles and failing helpers have to
degrade to a sane answer (``None``/{}, a missing-cost zero, the fallback
scoring path) instead of raising.  Tests that found a real bug say so in
their docstring; the rest pin behaviour that already held so a fix for one
bug does not silently break another edge.
"""

import math

import pytest

from superleader import model_pick as mp


def _cand(name, task="t", score=1, cost=1, **extra):
    cand = {"task_kind": task, "id": name, "name": name, "score": score, "cost": cost}
    cand.update(extra)
    return cand


def test_empty_and_missing_input():
    """Empty/missing input yields {} or None, never a crash."""
    assert mp.pick() == {}
    assert mp.pick(None) == {}
    assert mp.pick(None, "coding") is None
    assert mp.pick([], "coding") is None
    assert mp.pick({}) == {}
    assert mp.pick({}, "coding") is None
    # Missing model data counts as zero cost (as in model_score), not an error.
    assert mp.is_free(None) is True
    assert mp.cost(None) == 0.0
    assert mp.raw_score(None) is None
    assert mp.ModelPick().run() == {}
    assert mp.ModelPick([]).run() == {}
    picked = mp.pick([_cand("a")])
    assert picked["missing"] is None


def test_unhashable_task_kind_does_not_crash():
    """Bug found: a list/dict task_kind crashed pick() with TypeError.

    Task kinds are used as dict keys when grouping candidates, so an
    unhashable one (messy JSON can produce that) must be skipped, and an
    unhashable query task must simply match nothing.
    """
    cands = [
        _cand("list-task", task=["coding"], score=99),
        _cand("dict-task", task={"kind": "coding"}, score=99),
        _cand("good", task="coding", score=1),
    ]
    assert mp.pick(cands, "coding") == "good"
    picked = mp.pick(cands)
    assert len(picked) == 1
    assert picked["coding"] == "good"
    assert mp.pick(cands, ["coding"]) is None
    assert mp.ModelPick(models=cands).run()["coding"] == "good"
    # raw_score with an unhashable task falls through to the single
    # mapping entry, exactly as it does for a mismatched string task.
    assert mp.raw_score({"scores": {"coding": 3}}, ["coding"]) == 3.0
    assert mp.score_per_cost(_cand("good", task="coding"), ["coding"]) == 1.0


def test_huge_int_score_and_cost_do_not_overflow():
    """Bug found: float(10**400) raised OverflowError out of cost/raw_score.

    A huge int is clamped to +/-inf, matching what float("1e999") already
    returns for the same magnitude written as a string.
    """
    assert mp.cost({"cost": 10**400}) == math.inf
    assert mp.cost({"cost": -(10**400)}) == -math.inf
    assert mp.raw_score({"score": 10**400}) == math.inf
    finite = _cand("finite", score=1, cost=1)
    huge_cost = _cand("huge-cost", score=1, cost=10**400)
    assert mp.pick([huge_cost, finite], "t") == "finite"
    huge_score = _cand("huge-score", score=10**400, cost=1)
    assert mp.pick([finite, huge_score], "t") == "huge-score"


def test_infinite_scores_rank_at_the_right_end():
    """Bug found: +inf score-per-cost was sorted as if it were 0, and -inf
    beat finite negative values, so infinite scores ranked backwards."""
    cands = [
        _cand("a-finite", score=100, cost=1),
        _cand("z-infinite", score=math.inf, cost=1),
    ]
    assert mp.pick(cands, "t") == "z-infinite"
    neg = [
        _cand("a-neginf", score=-math.inf, cost=1),
        _cand("z-neg5", score=-5, cost=1),
    ]
    assert mp.pick(neg, "t") == "z-neg5"


def test_nan_score_and_cost_never_win_by_input_order():
    """Bug found: NaN score-per-cost made sorting depend on input order
    (the NaN candidate won when listed first, lost when listed last)."""
    nan_score = _cand("nan-score", score=math.nan, cost=1)
    finite = _cand("finite", score=1, cost=1)
    assert mp.pick([nan_score, finite], "t") == "finite"
    assert mp.pick([finite, nan_score], "t") == "finite"
    nan_cost = _cand("nan-cost", score=100, cost=math.nan)
    assert mp.pick([nan_cost, finite], "t") == "finite"
    assert mp.pick([finite, nan_cost], "t") == "finite"
    # score_per_cost itself still propagates NaN; pick() must not reward it.
    assert math.isnan(mp.score_per_cost({"score": math.nan, "cost": 1}))


def test_negative_cost_is_not_rewarded():
    """Boundary pin: a negative (invalid) cost must not be rewarded.

    score_per_cost reports inf for a non-positive cost, so the infinite
    handling in pick() has to check the cost sign instead of treating
    every inf as a wonderful model.
    """
    neg = _cand("a-negative-cost", score=10, cost=-1)
    pos = _cand("z-positive", score=1, cost=1)
    assert mp.pick([neg, pos], "t") == "z-positive"
    assert mp.pick([pos, neg], "t") == "z-positive"


def test_cyclic_and_deeply_nested_number_dicts_do_not_recurse_forever():
    """Bug found: a cyclic {"value": itself} dict, or one nested ~5000
    deep, recursed in _as_number until RecursionError escaped pick()."""
    cycle = {}
    cycle["value"] = cycle
    assert mp.raw_score({"scores": {"t": cycle}}, "t") is None
    assert mp.cost({"cost": {"input": cycle, "output": 2}}) == 2.0

    deep = {"value": 1}
    for _ in range(5000):
        deep = {"value": deep}
    assert mp.raw_score({"scores": {"t": deep}}, "t") is None

    bad = {"task_kind": "t", "id": "cyclic", "scores": {"t": cycle}, "cost": 1}
    good = _cand("good", score=5, cost=1)
    assert mp.pick([bad, good], "t") == "good"


def test_huge_int_task_kind_and_name_do_not_crash_str_conversion():
    """Bug found: str() of an int with >4300 digits raises ValueError.

    Picking converts task kinds and names to str for lookups and
    tie-breaks; a huge-int task kind or name must degrade to "" there
    instead of aborting the pick.
    """
    big = 10**5000
    cand = {"task_kind": big, "id": "a", "score": 1, "cost": 1}
    picked = mp.pick([cand], big)
    assert picked == "a"
    assert mp.raw_score({"score": 7}, big) == 7.0

    big_name = _cand(big, score=1, cost=1)
    other = _cand("b", score=1, cost=1)
    picked = mp.pick([big_name, other], "t")
    # Either winner is fine; what matters is that sorting did not crash.
    assert picked["id"] in (big, "b")


def test_unstringifiable_name_and_task_do_not_crash():
    """Bug found: a value whose __str__ raises crashed sorting/equality.

    Wrong-typed names and task kinds come from user data; converting them
    for tie-breaks must fall back to "" instead of propagating.
    """

    class Unstringifiable:
        def __str__(self):
            raise RuntimeError("no str")

    bad = _cand(Unstringifiable(), score=10, cost=1)
    good = _cand("good", score=1, cost=1)
    picked = mp.pick([bad, good], "t")
    assert picked["id"] is bad["id"]
    assert not (picked == "something-else")  # False, and must not raise
    assert picked != "something-else"

    odd_task = {"task_kind": Unstringifiable(), "id": "a", "score": 1, "cost": 1}
    result = mp.pick([odd_task])
    assert list(result.values())[0]["id"] == "a"


def test_unicode_long_and_surrogate_strings():
    """Unicode, very long, and lone-surrogate strings pass through intact."""
    task = "codage-✓-🤖"
    cands = [
        _cand("modèle-🤖", task=task, score=1, cost=1),
        _cand("paid", task=task, score=100, cost={"input": 1, "output": 1}),
    ]
    # Unpaid-cost candidate in _cand's default cost=1 is not free; make the
    # unicode one the pc winner by giving it the better score per cost.
    cands[0]["score"] = 50
    assert mp.pick(cands, task) == "modèle-🤖"

    long_task = "t" * 100_000
    long_cand = _cand("a", task=long_task, score=1, cost=1)
    assert mp.pick([long_cand], long_task) == "a"

    surrogate = _cand("\udcff", score=1, cost=1)
    assert mp.pick([surrogate], "t") == "\udcff"

    # Tie-break between very long names differing only at the end.
    base = "n" * 10_000
    a = _cand(base + "a", score=1, cost=1)
    b = _cand(base + "b", score=1, cost=1)
    assert mp.pick([b, a], "t") == base + "a"


def test_windows_style_paths_are_plain_names():
    """Windows paths appear as ids/names/task kinds: they are data here.

    model_pick does no file I/O, so backslashes, drive letters and UNC
    prefixes must be preserved verbatim and never interpreted as paths.
    """
    task = r"tools\coder"
    win_id = r"C:\models\free-coder"
    cands = [
        _cand(r"D:\models\paid-coder", task=task, score=100, cost=1),
        _cand(win_id, task=task, score=1, cost={"input": 0, "output": 0}),
        _cand(r"\\server\share\model", task=r"..\chat", score=1, cost=1),
    ]
    picked = mp.pick(cands, task)
    assert picked == win_id
    assert picked["id"] == win_id
    assert picked["task_kind"] == task
    grouped = mp.pick(cands)
    assert grouped[task] == win_id
    assert grouped[r"..\chat"] == r"\\server\share\model"


def test_model_score_failure_falls_back(monkeypatch):
    """Injected failure of the module's only external call must not crash.

    model_pick makes no I/O, subprocess or network calls itself; it
    delegates scoring to model_score.  Fake that delegation raising (and
    then absent entirely, as if its import failed) and pin that the
    built-in fallback still picks correctly.
    """

    def boom(*args, **kwargs):
        raise RuntimeError("injected failure")

    delegate = mp._model_score_mod
    assert delegate is not None
    for attr in ("is_free", "cost", "raw_score", "score_per_cost", "_cost_pair"):
        monkeypatch.setattr(delegate, attr, boom)

    free_cand = _cand("free", score=1, cost={"input": 0, "output": 0})
    paid = _cand("paid", score=8, cost={"input": 1, "output": 1})
    assert mp.is_free(free_cand) is True
    assert mp.is_free(paid) is False
    assert mp.cost(paid) == 2.0
    assert mp.raw_score(paid, "t") == 8.0
    assert mp.score_per_cost(paid, "t") == 4.0
    assert mp.pick([paid, free_cand], "t") == "free"

    monkeypatch.setattr(mp, "_model_score_mod", None)
    assert mp.pick([paid, free_cand], "t") == "free"
    assert mp.cost(paid) == 2.0


def test_wrong_types_inside_candidates_do_not_crash():
    """Garbage-typed scores/costs degrade to missing (None / 0.0)."""
    assert mp.cost({"cost": [1, 2]}) == 0.0
    assert mp.cost({"cost": True}) == 0.0
    assert mp.raw_score({"score": True}) is None
    assert mp.raw_score({"score": "not-a-number"}) is None
    assert mp.raw_score({"score": [1, 2]}) is None
    assert mp.is_free({"cost": "not-a-number"}) is True
    assert mp.pick([None, 42, "text", ["nested"]], "t") is None
    weird = {
        "task_kind": "t",
        "id": "weird",
        "score": {"value": "x"},
        "cost": {"input": [1]},
    }
    assert mp.pick([weird], "t") == "weird"


def test_zero_boundaries():
    """Zero on one cost side is not free; zero score loses to positive."""
    assert mp.is_free({"cost": {"input": 0, "output": 0}}) is True
    assert mp.is_free({"cost": {"input": 0, "output": 1}}) is False
    assert mp.is_free({"cost": {"input": 1, "output": 0}}) is False
    assert mp.is_free({"cost": "0"}) is True
    assert mp.score_per_cost({"score": 0, "cost": 1}) == 0.0

    zero = _cand("zero", score=0, cost=1)
    positive = _cand("positive", score=1, cost=1)
    negative = _cand("negative", score=-5, cost=1)
    assert mp.pick([zero, positive], "t") == "positive"
    assert mp.pick([negative, zero], "t") == "zero"
