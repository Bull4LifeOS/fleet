"""Tests for superleader.model_filter.

The filter runs before model_pick: a free model wins in model_pick even when
it cannot do the task (no required modality, or too little context), so these
tests pin that such candidates are rejected first, with a reason naming the
failed constraint, and that the kept list still feeds model_pick unchanged.
"""

from superleader import model_pick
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


def _reasons(rejected):
    return [entry["reason"] for entry in rejected]


def _rejected_ids(rejected):
    return [entry["candidate"]["id"] for entry in rejected]


def test_require_modality_rejects_free_model_that_would_otherwise_win():
    free_text = _candidate(
        "free-text",
        score=99,
        cost={"input": 0, "output": 0},
        modalities={"input": ["text"], "output": ["text"]},
    )
    paid_vision = _candidate("paid-vision", score=1)

    # Unfiltered, the free model wins outright in model_pick.
    assert model_pick.pick([free_text, paid_vision], "coding") == "free-text"

    kept, rejected = filter_candidates(
        [free_text, paid_vision], task_kind="coding", require_modality="image"
    )

    assert kept == [paid_vision]
    assert _rejected_ids(rejected) == ["free-text"]
    assert "modality" in _reasons(rejected)[0]
    # The kept list feeds model_pick unchanged.
    assert model_pick.pick(kept, "coding") == "paid-vision"


def test_min_context_rejects_free_model_that_would_otherwise_win():
    free_small = _candidate(
        "free-small",
        score=99,
        cost={"input": 0, "output": 0},
        context_limit=8192,
    )
    paid_big = _candidate("paid-big", score=1, context_limit=128000)

    assert model_pick.pick([free_small, paid_big], "coding") == "free-small"

    kept, rejected = filter_candidates(
        [free_small, paid_big], task_kind="coding", min_context=32768
    )

    assert kept == [paid_big]
    assert _rejected_ids(rejected) == ["free-small"]
    assert "context_limit" in _reasons(rejected)[0]
    assert model_pick.pick(kept, "coding") == "paid-big"


def test_max_cost_rejects_combined_input_plus_output_over_limit():
    cheap = _candidate("cheap", cost={"input": 1, "output": 1})
    # Each side alone is under the limit; the combined cost is not.
    pricey = _candidate("pricey", cost={"input": 2, "output": 2})
    at_limit = _candidate("at-limit", cost={"input": 3, "output": 0})

    kept, rejected = filter_candidates(
        [cheap, pricey, at_limit], max_cost=3
    )

    assert [c["id"] for c in kept] == ["cheap", "at-limit"]
    assert _rejected_ids(rejected) == ["pricey"]
    assert "cost" in _reasons(rejected)[0]


def test_free_only_rejects_paid_candidates():
    free = _candidate("free", cost={"input": 0, "output": 0})
    paid = _candidate("paid", cost={"input": 1, "output": 1})
    # Free means both sides zero; a zero input alone is not free.
    half_free = _candidate("half-free", cost={"input": 0, "output": 5})

    kept, rejected = filter_candidates(
        [paid, free, half_free], free_only=True
    )

    assert kept == [free]
    assert _rejected_ids(rejected) == ["paid", "half-free"]
    assert all("free" in reason for reason in _reasons(rejected))


def test_min_score_rejects_below_minimum_raw_score_for_task_kind():
    low = _candidate("low", scores={"coding": 3, "chat": 9})
    del low["score"]
    high = _candidate("high", scores={"coding": 9, "chat": 1})
    del high["score"]
    at_minimum = _candidate("at-minimum", score=5)

    no_score = _candidate("no-score")
    del no_score["score"]

    kept, rejected = filter_candidates(
        [low, high, at_minimum, no_score], task_kind="coding", min_score=5
    )

    assert [c["id"] for c in kept] == ["high", "at-minimum"]
    assert _rejected_ids(rejected) == ["low", "no-score"]
    assert "score" in _reasons(rejected)[0]


def test_missing_context_fails_only_when_min_context_is_set():
    missing = _candidate("no-context")
    del missing["context_limit"]

    kept, rejected = filter_candidates([missing])
    assert kept == [missing]
    assert rejected == []

    kept, rejected = filter_candidates([missing], min_context=1000)
    assert kept == []
    assert _rejected_ids(rejected) == ["no-context"]
    assert "context_limit" in _reasons(rejected)[0]


def test_missing_modality_fails_only_when_require_modality_is_set():
    missing = _candidate("no-modality")
    del missing["modalities"]

    kept, rejected = filter_candidates([missing])
    assert kept == [missing]
    assert rejected == []

    kept, rejected = filter_candidates([missing], require_modality="text")
    assert kept == []
    assert _rejected_ids(rejected) == ["no-modality"]
    assert "modality" in _reasons(rejected)[0]


def test_unconstrained_candidates_are_all_kept_in_original_order():
    cands = [
        _candidate("zeta", cost={"input": 9, "output": 9}, context_limit=10),
        _candidate("alpha", cost={"input": 0, "output": 0}, score=1),
        _candidate("middle", modalities={"input": ["text"]}),
    ]

    kept, rejected = filter_candidates(cands)
    assert kept == cands
    assert [c["id"] for c in kept] == ["zeta", "alpha", "middle"]
    assert rejected == []

    # task_kind on its own is not a filter: it only guides score lookup.
    kept, rejected = filter_candidates(cands, task_kind="coding")
    assert kept == cands
    assert rejected == []


def test_constraints_at_exact_boundary_pass():
    cand = _candidate(
        "boundary",
        score=5,
        cost={"input": 1, "output": 2},
        context_limit=32768,
    )

    kept, rejected = filter_candidates(
        [cand],
        task_kind="coding",
        require_modality="image",
        min_context=32768,
        max_cost=3,
        min_score=5,
    )

    assert kept == [cand]
    assert rejected == []


def test_empty_and_none_input_keep_nothing():
    assert filter_candidates([]) == ([], [])
    assert filter_candidates(None) == ([], [])


def test_raw_record_shapes_are_accepted():
    # Unflattened shapes: modalities as a plain list and the context limit
    # only under limit.context, as in a raw provider record.
    raw = _candidate("raw", modalities=["text", "image"])
    del raw["context_limit"]
    raw["limit"] = {"context": 64000}

    kept, rejected = filter_candidates(
        iter([raw]), require_modality="image", min_context=32768
    )

    assert kept == [raw]
    assert rejected == []


def test_filter_accepts_models_dev_records():
    # The flat record shape models_dev.read used to return, inlined because
    # that module was retired (row E-model-score-retire): modalities dict,
    # context_limit, cost dict and a free flag, before any leaderboard
    # scores are attached.
    records = [
        {
            "id": "free-text",
            "model_id": "free-text",
            "modelId": "free-text",
            "name": "free-text",
            "provider": "provider-a",
            "provider_id": "provider-a",
            "providerId": "provider-a",
            "cost": {"input": 0, "output": 0},
            "costs": {"input": 0, "output": 0},
            "cost_per_million": {"input": 0, "output": 0},
            "cost_per_million_tokens": {"input": 0, "output": 0},
            "input_cost": 0,
            "output_cost": 0,
            "cost_input": 0,
            "cost_output": 0,
            "modalities": {"input": ["text"], "output": ["text"]},
            "context": 8192,
            "context_limit": 8192,
            "context_window": 8192,
            "max_context": 8192,
            "limit": {"context": 8192},
            "free": True,
            "is_free": True,
            "free_model": True,
        },
        {
            "id": "paid-vision",
            "model_id": "paid-vision",
            "modelId": "paid-vision",
            "name": "paid-vision",
            "provider": "provider-a",
            "provider_id": "provider-a",
            "providerId": "provider-a",
            "cost": {"input": 1, "output": 1},
            "costs": {"input": 1, "output": 1},
            "cost_per_million": {"input": 1, "output": 1},
            "cost_per_million_tokens": {"input": 1, "output": 1},
            "input_cost": 1,
            "output_cost": 1,
            "cost_input": 1,
            "cost_output": 1,
            "modalities": {"input": ["text", "image"], "output": ["text"]},
            "context": 128000,
            "context_limit": 128000,
            "context_window": 128000,
            "max_context": 128000,
            "limit": {"context": 128000},
            "free": False,
            "is_free": False,
            "free_model": False,
        },
    ]

    kept, rejected = filter_candidates(
        records, require_modality="image", min_context=32768
    )

    assert [c["id"] for c in kept] == ["paid-vision"]
    assert _rejected_ids(rejected) == ["free-text"]
    # The first failing constraint in pipeline order is modality.
    assert "modality" in _reasons(rejected)[0]
