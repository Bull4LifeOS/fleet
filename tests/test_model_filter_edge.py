"""Edge-case tests for superleader.model_filter.

The existing suite (test_model_filter.py) pins the happy paths. These tests
pin what happens on the messy input a new user actually feeds the kit:
empty/missing boards, wrong types, unicode and very long strings,
Windows-style paths, injected failures in the delegated scoring calls, and
boundary values. Tests that exposed a bug say so in their docstring.
"""

from collections import namedtuple

from superleader import model_filter
from superleader.model_filter import filter_candidates


def _candidate(cid, **overrides):
    """A candidate satisfying every constraint, with ``overrides`` applied."""
    cand = {
        "id": cid,
        "name": cid,
        "task_kind": "coding",
        "score": 10,
        "cost": {"input": 1, "output": 1},
        "modalities": {"input": ["text", "image"], "output": ["text"]},
        "context_limit": 128000,
    }
    cand.update(overrides)
    return cand


def test_empty_missing_and_single_value_candidates():
    """Empty, None and single non-list candidates never crash the filter."""
    assert filter_candidates(None) == ([], [])
    assert filter_candidates([]) == ([], [])
    assert filter_candidates(()) == ([], [])
    assert filter_candidates({}, min_context=1)[0] == []
    # A bare string/bytes/int is one candidate, not a container of them.
    assert filter_candidates("hello") == (["hello"], [])
    assert filter_candidates(b"hello") == ([b"hello"], [])
    assert filter_candidates(42) == ([42], [])
    kept, rejected = filter_candidates("hello", min_context=1)
    assert kept == []
    assert rejected[0]["candidate"] == "hello"
    assert rejected[0]["constraint"] == "context_limit"
    # A wrapper dict whose value is not a list is one candidate itself.
    wrapper = {"candidates": "not-a-list"}
    kept, rejected = filter_candidates(wrapper, min_context=1)
    assert kept == []
    assert rejected[0]["candidate"] is wrapper
    # A generator of candidates works like a list.
    valid = _candidate("valid")
    kept, rejected = filter_candidates(iter([valid]), min_context=1)
    assert kept == [valid]
    assert rejected == []


def test_mixed_wrong_type_entries_are_preserved_and_filtered():
    """Wrong-type entries survive untouched when unconstrained.

    With a constraint set they are rejected under that constraint; the
    original objects are handed back verbatim in both lists.
    """
    valid = _candidate("valid")
    entries = [None, 42, "text", [valid], valid, {"id": "bare"}]
    kept, rejected = filter_candidates(entries)
    assert kept == entries
    assert rejected == []

    kept, rejected = filter_candidates(entries, min_context=1000)
    assert kept == [valid]
    assert [r["candidate"] for r in rejected] == entries[:4] + [entries[5]]
    assert all(r["constraint"] == "context_limit" for r in rejected)


def test_wrong_type_thresholds_task_kind_and_free_only():
    """Garbage thresholds disable their constraint; usable ones still apply."""
    base = _candidate("base", context_limit=999)
    # Unparseable and bool/list thresholds are not numbers: constraint off.
    kept, rejected = filter_candidates(
        [base], min_context="abc", max_cost=[1], min_score=True
    )
    assert kept == [base]
    assert rejected == []
    # Numeric strings and {"value": ...} dicts are numbers, as before.
    kept, rejected = filter_candidates([base], min_context="1000")
    assert kept == []
    assert rejected[0]["constraint"] == "context_limit"
    kept, _ = filter_candidates([_candidate("big")], min_context={"value": 1000})
    assert [c["id"] for c in kept] == ["big"]
    # An unhashable or non-string task_kind falls back to the score field.
    low = _candidate("low", score=3)
    high = _candidate("high", score=9)
    for weird_kind in (123, ["coding"], {"kind": "coding"}):
        kept, rejected = filter_candidates(
            [low, high], task_kind=weird_kind, min_score=5
        )
        assert [c["id"] for c in kept] == ["high"]
        assert rejected[0]["constraint"] == "min_score"
    # free_only follows ordinary truthiness for plain values.
    paid = _candidate("paid")
    kept, _ = filter_candidates([paid], free_only="yes")
    assert kept == []
    kept, _ = filter_candidates([paid], free_only="")
    assert kept == [paid]
    kept, _ = filter_candidates([paid], free_only=1)
    assert kept == []


def test_unicode_and_very_long_strings():
    """Unicode ids/modalities and very long strings pass through unchanged."""
    uni = _candidate("café-🖼", modalities=["TÉXT", "🖼"])
    kept, rejected = filter_candidates([uni], require_modality="téxt")
    assert kept == [uni]
    assert rejected == []
    kept, _ = filter_candidates([uni], require_modality="🖼")
    assert kept == [uni]

    long_id = "modèle-" + "é" * 20000
    long_cand = _candidate(long_id)
    kept, rejected = filter_candidates(
        [long_cand], require_modality="image", min_context=1000
    )
    assert kept == [long_cand]
    assert kept[0]["id"] == long_id
    assert rejected == []

    # A very long required modality rejects cleanly with a named reason.
    kept, rejected = filter_candidates([uni], require_modality="x" * 5000)
    assert kept == []
    assert rejected[0]["constraint"] == "modality"
    assert rejected[0]["reason"].startswith("modality: requires 'xxxx")
    assert rejected[0]["candidate"] is uni


def test_windows_style_paths_do_not_affect_filtering():
    """Backslashes in ids/paths are data: kept/rejected by the constraints."""
    win = _candidate(
        "win", id=r"C:\work\dev\models\vision.json", context_limit=64000
    )
    win["path"] = r"\\server\share\models\vision.json"
    posix = _candidate("posix", id="/work/dev/models/vision.json")
    small_win = _candidate(
        "small-win", id=r"D:\models\tiny.json", context_limit=10
    )
    kept, rejected = filter_candidates(
        [win, posix, small_win], min_context=1000
    )
    assert kept == [win, posix]
    assert kept[0] is win
    assert kept[0]["path"] == r"\\server\share\models\vision.json"
    assert rejected[0]["candidate"] is small_win
    assert rejected[0]["candidate"]["id"] == r"D:\models\tiny.json"
    assert rejected[0]["constraint"] == "context_limit"


def test_boundary_and_negative_values():
    """Zero and negative limits behave exactly as their comparisons read."""
    at_zero_ctx = _candidate("zero-ctx", context_limit=0)
    missing_ctx = _candidate("missing-ctx")
    del missing_ctx["context_limit"]
    neg_ctx = _candidate("neg-ctx", context_limit=-5)
    kept, rejected = filter_candidates(
        [at_zero_ctx, missing_ctx, neg_ctx], min_context=0
    )
    assert kept == [at_zero_ctx]
    assert [r["candidate"]["id"] for r in rejected] == ["missing-ctx", "neg-ctx"]

    free = _candidate("free", cost={"input": 0, "output": 0})
    cent = _candidate("cent", cost={"input": 0, "output": 0.01})
    kept, rejected = filter_candidates([free, cent], max_cost=0)
    assert kept == [free]
    assert rejected[0]["constraint"] == "cost"
    # A negative budget rejects even a free candidate: 0 > -1.
    kept, rejected = filter_candidates([free], max_cost=-1)
    assert kept == []
    assert rejected[0]["constraint"] == "cost"

    zero_score = _candidate("zero-score", score=0)
    neg_score = _candidate("neg-score", score=-1)
    no_score = _candidate("no-score")
    del no_score["score"]
    kept, rejected = filter_candidates(
        [zero_score, neg_score, no_score], min_score=0
    )
    assert kept == [zero_score, no_score]
    assert rejected[0]["candidate"]["id"] == "neg-score"
    assert rejected[0]["constraint"] == "min_score"

    # A negative minimum admits a negative context, but missing still fails.
    kept, rejected = filter_candidates(
        [neg_ctx, missing_ctx], min_context=-10
    )
    assert kept == [neg_ctx]
    assert rejected[0]["candidate"]["id"] == "missing-ctx"


def test_missing_fields_under_each_constraint():
    """An empty candidate: kept unless a constraint needs the missing field."""
    empty = {}
    assert filter_candidates([empty]) == ([empty], [])
    # Missing cost counts as zero, so budget and free-only both pass it.
    assert filter_candidates([empty], max_cost=0) == ([empty], [])
    assert filter_candidates([empty], free_only=True) == ([empty], [])
    # Missing score counts as zero for model_score, so only a positive
    # minimum rejects it.
    assert filter_candidates([empty], min_score=0) == ([empty], [])
    for kwargs, constraint in (
        ({"require_modality": "text"}, "modality"),
        ({"min_context": 1}, "context_limit"),
        ({"min_context": 0}, "context_limit"),
        ({"min_score": 1}, "min_score"),
    ):
        kept, rejected = filter_candidates([empty], **kwargs)
        assert kept == []
        assert rejected[0]["candidate"] is empty
        assert rejected[0]["constraint"] == constraint
        assert constraint in rejected[0]["reason"]


def test_nan_is_treated_as_missing_not_as_passing():
    """Bug found: NaN comparisons are all False, so NaN values passed every
    limit silently. NaN now reads as "not a usable number" (missing)."""
    nan_ctx = _candidate("nan-ctx", context_limit=float("nan"))
    nan_str_ctx = _candidate("nan-str-ctx", context_limit="NaN")
    kept, rejected = filter_candidates(
        [nan_ctx, nan_str_ctx], min_context=1000
    )
    assert kept == []
    assert [r["constraint"] for r in rejected] == [
        "context_limit", "context_limit",
    ]
    # Unconstrained, the same candidates are kept as before.
    kept, _ = filter_candidates([nan_ctx])
    assert kept == [nan_ctx]

    nan_score = _candidate("nan-score", score=float("nan"))
    kept, rejected = filter_candidates([nan_score], min_score=5)
    assert kept == []
    assert rejected[0]["constraint"] == "min_score"
    kept, _ = filter_candidates([nan_score], min_score=0)
    assert kept == [nan_score]

    # A NaN threshold is unusable, like any other unparseable threshold.
    base = _candidate("base")
    kept, rejected = filter_candidates(
        [base],
        min_context=float("nan"),
        max_cost=float("nan"),
        min_score=float("nan"),
    )
    assert kept == [base]
    assert rejected == []


def test_huge_integers_and_infinities_do_not_crash():
    """Bug found: float(10**400) raised OverflowError out of the filter.

    Huge integers now saturate to signed infinity, preserving ordering
    against finite limits; genuine infinities keep their meaning.
    """
    huge_ctx = _candidate("huge-ctx", context_limit=10**400)
    kept, rejected = filter_candidates([huge_ctx], min_context=10**6)
    assert kept == [huge_ctx]
    assert rejected == []

    neg_huge_ctx = _candidate("neg-huge-ctx", context_limit=-(10**400))
    kept, rejected = filter_candidates([neg_huge_ctx], min_context=1)
    assert kept == []
    assert rejected[0]["constraint"] == "context_limit"

    base = _candidate("base")
    kept, rejected = filter_candidates([base], min_context=10**400)
    assert kept == []
    assert "inf" in rejected[0]["reason"]

    huge_cost = _candidate("huge-cost", cost=10**400)
    kept, rejected = filter_candidates([huge_cost], max_cost=5)
    assert kept == []
    assert rejected[0]["constraint"] == "cost"
    assert "inf" in rejected[0]["reason"]

    huge_score = _candidate("huge-score", score=10**400)
    kept, _ = filter_candidates([huge_score], min_score=5)
    assert kept == [huge_score]

    # Long digit strings overflow to infinity through float() the same way.
    str_ctx = _candidate("str-ctx", context_limit="9" * 5000)
    kept, _ = filter_candidates([str_ctx], min_context=1000)
    assert kept == [str_ctx]

    inf_ctx = _candidate("inf-ctx", context_limit=float("inf"))
    inf_cost = _candidate("inf-cost", cost=float("inf"))
    kept, rejected = filter_candidates(
        [inf_ctx, inf_cost], min_context=1000, max_cost=5
    )
    assert kept == [inf_ctx]
    assert rejected[0]["candidate"] is inf_cost
    kept, rejected = filter_candidates([inf_cost], max_cost=5)
    assert kept == []
    assert rejected[0]["constraint"] == "cost"


def test_cyclic_and_deeply_nested_values_do_not_crash():
    """Bug found: self-referential dicts recursed until RecursionError.

    Cyclic and over-deep number/modality wrappers now read as missing.
    """
    cyclic_number = {}
    cyclic_number["value"] = cyclic_number
    cand = _candidate("cyclic-num", context_limit=cyclic_number)
    kept, _ = filter_candidates([cand])
    assert kept == [cand]
    kept, rejected = filter_candidates([cand], min_context=1)
    assert kept == []
    assert rejected[0]["constraint"] == "context_limit"

    cyclic_modalities = {}
    cyclic_modalities["input"] = cyclic_modalities
    cand = _candidate("cyclic-mod", modalities=cyclic_modalities)
    kept, rejected = filter_candidates([cand], require_modality="text")
    assert kept == []
    assert rejected[0]["constraint"] == "modality"

    # Ordinary nesting still resolves; absurd depth reads as missing.
    shallow = _candidate(
        "shallow", context_limit={"value": {"value": {"value": 123}}}
    )
    kept, _ = filter_candidates([shallow], min_context=100)
    assert kept == [shallow]

    deep = {"value": 123}
    for _ in range(300):
        deep = {"value": deep}
    deep_cand = _candidate("deep", context_limit=deep)
    kept, rejected = filter_candidates([deep_cand], min_context=100)
    assert kept == []
    assert rejected[0]["constraint"] == "context_limit"


def test_record_objects_namedtuple_slots_and_raising_vars():
    """Bug found: slots/namedtuple records read as empty, and an object
    whose ``__dict__`` raises propagated out of vars()."""
    record_type = namedtuple(
        "Record", ["id", "score", "context_limit", "modalities", "cost"]
    )
    record = record_type("nt", 10, 128000, ["text"], 1)
    kept, rejected = filter_candidates(
        [record],
        require_modality="text",
        min_context=1000,
        max_cost=5,
        min_score=5,
    )
    assert kept == [record]
    assert rejected == []

    class Slotted:
        __slots__ = ("id", "score", "context_limit", "modalities", "cost")

        def __init__(self):
            self.id = "slots"
            self.score = 9
            self.context_limit = 128000
            self.modalities = ["text"]
            self.cost = 1

    slotted = Slotted()
    kept, rejected = filter_candidates(
        [slotted],
        require_modality="text",
        min_context=1000,
        max_cost=5,
        min_score=5,
    )
    assert kept == [slotted]
    assert rejected == []

    class RaisingDict:
        @property
        def __dict__(self):
            raise RuntimeError("no dict available")

    broken = RaisingDict()
    kept, _ = filter_candidates([broken])
    assert kept == [broken]
    kept, rejected = filter_candidates([broken], min_context=1)
    assert kept == []
    assert rejected[0]["candidate"] is broken
    assert rejected[0]["constraint"] == "context_limit"


def test_dict_subclass_that_raises_on_access_does_not_crash():
    """Bug found: a dict whose get/__contains__ raise aborted the filter.

    Such a candidate reads as all-fields-missing through the safe accessors.
    """

    class EvilDict(dict):
        def get(self, *args, **kwargs):
            raise RuntimeError("get failed")

        def __contains__(self, key):
            raise RuntimeError("contains failed")

    evil = EvilDict(_candidate("evil"))
    kept, _ = filter_candidates([evil])
    assert kept == [evil]
    kept, rejected = filter_candidates([evil], min_context=1)
    assert kept == []
    assert rejected[0]["candidate"] is evil
    assert rejected[0]["constraint"] == "context_limit"
    # As the top-level argument it is one unreadable candidate, not a crash.
    kept, rejected = filter_candidates(evil, require_modality="text")
    assert kept == []
    assert rejected[0]["constraint"] == "modality"
    # Cost/free checks fall back to missing-cost (zero) instead of raising.
    kept, _ = filter_candidates([evil], max_cost=5, free_only=True)
    assert kept == [evil]


def test_injected_scoring_failures_fall_back_to_local_fields(monkeypatch):
    """The module does no I/O itself; the calls it delegates to
    model_score are faked to raise (as an I/O/subprocess/network failure
    there would surface), and the local fallback must carry the decision."""

    def boom(*args, **kwargs):
        raise OSError("simulated scoring failure")

    cheap = _candidate("cheap", cost={"input": 1, "output": 1}, score=9)
    pricey = _candidate("pricey", cost={"input": 3, "output": 3}, score=1)
    free = _candidate("free", cost={"input": 0, "output": 0}, score=9)

    # model_filter._model_score is None (the scoring module was retired), so
    # each constraint below is decided by the module's own local fallback
    # (_total_cost, _is_free, _raw_score) rather than a delegated call.
    kept, rejected = filter_candidates([cheap, pricey], max_cost=3)
    assert kept == [cheap]
    assert rejected[0]["constraint"] == "cost"

    kept, rejected = filter_candidates([cheap, free], free_only=True)
    assert kept == [free]
    assert rejected[0]["constraint"] == "free_only"

    kept, rejected = filter_candidates([cheap, pricey], min_score=5)
    assert kept == [cheap]
    assert rejected[0]["constraint"] == "min_score"

    class FailingScore:
        cost = staticmethod(boom)
        is_free = staticmethod(boom)
        raw_score = staticmethod(boom)

    monkeypatch.setattr(model_filter, "_model_score", FailingScore())
    kept, rejected = filter_candidates(
        [cheap, free],
        require_modality="image",
        min_context=1000,
        max_cost=3,
        free_only=True,
        min_score=5,
    )
    assert kept == [free]
    assert [r["candidate"]["id"] for r in rejected] == ["cheap"]
    assert rejected[0]["constraint"] == "free_only"


def test_raising_iterables_and_bool_are_truncated_not_fatal():
    """Bug found: a candidates iterable raising mid-iteration (and a
    free_only object whose __bool__ raises) aborted the whole filter."""
    first = _candidate("first")
    second = _candidate("second", context_limit=10)

    def flaky():
        yield first
        yield second
        raise RuntimeError("stream failed")

    kept, rejected = filter_candidates(flaky(), min_context=1000)
    assert kept == [first]
    assert rejected[0]["candidate"] is second
    assert rejected[0]["constraint"] == "context_limit"

    class ImmediateFailure:
        def __iter__(self):
            raise RuntimeError("cannot iterate")

    assert filter_candidates(ImmediateFailure()) == ([], [])
    assert filter_candidates(ImmediateFailure(), min_context=1) == ([], [])

    class RaisingBool:
        def __bool__(self):
            raise RuntimeError("bool failed")

    paid = _candidate("paid")
    kept, rejected = filter_candidates([paid], free_only=RaisingBool())
    assert kept == [paid]
    assert rejected == []


def test_wrong_type_fields_read_as_missing():
    """Wrong-type candidate fields behave like missing fields, per field."""
    weird = _candidate(
        "weird",
        context_limit=["not", "a", "number"],
        modalities=123,
        score={"value": "not-a-number"},
    )
    kept, _ = filter_candidates([weird])
    assert kept == [weird]
    kept, rejected = filter_candidates([weird], require_modality="text")
    assert kept == []
    assert rejected[0]["constraint"] == "modality"
    kept, rejected = filter_candidates([weird], min_context=1)
    assert kept == []
    assert rejected[0]["constraint"] == "context_limit"
    kept, rejected = filter_candidates([weird], min_score=1)
    assert kept == []
    assert rejected[0]["constraint"] == "min_score"

    # String numbers in fields are usable numbers, as before.
    stringy = _candidate(
        "stringy", context_limit="64000", score="7", cost="2"
    )
    kept, rejected = filter_candidates(
        [stringy], min_context=1000, max_cost=5, min_score=5
    )
    assert kept == [stringy]
    assert rejected == []


def test_many_candidates_and_duplicates_keep_order():
    """A long board with duplicates is filtered in order, without excuses."""
    valid = _candidate("valid")
    small = _candidate("small", context_limit=1)
    board = [valid, small] * 1000
    kept, rejected = filter_candidates(board, min_context=1000)
    assert len(kept) == 1000
    assert all(c is valid for c in kept)
    assert len(rejected) == 1000
    assert all(r["candidate"] is small for r in rejected)
