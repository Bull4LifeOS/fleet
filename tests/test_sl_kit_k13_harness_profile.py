"""K13 HARNESS-PROFILE: a recorded score carries its harness; picks compare inside it.

RED-FIRST (the brief's own check): on fleet main this file fails, because
superleader/harness_profile.py does not exist and because pick(..., harness=Y)
returns model A (46.0 under X) by score_per_cost alone; on the branch the same
call returns model B (44.8 under Y) and comparable(A, B) is False.
"""

import pytest

from superleader import model_pick as mp

try:
    from superleader import harness_profile as hp
except ImportError:  # keeps the red-first run a test failure, not a collection error
    hp = None


def _module():
    assert hp is not None, "K13 harness_profile module must exist"
    return hp


def _profiles():
    module = _module()
    x = module.profile(
        tools_n=4,
        compaction_trigger="auto",
        token_cap=32768,
        stop_rule="tests green",
        subagents=True,
    )
    y = module.profile(
        tools_n=8,
        compaction_trigger="none",
        token_cap=65536,
        stop_rule="tests green",
        subagents=False,
    )
    return x, y


def _candidates():
    x, y = _profiles()
    a = {
        "name": "model-a",
        "task_kind": "coding",
        "score": 46.0,
        "cost": {"input": 1.0, "output": 0.0},
        "harness": x,
    }
    b = {
        "name": "model-b",
        "task_kind": "coding",
        "score": 44.8,
        "cost": {"input": 1.0, "output": 0.0},
        "harness": y,
    }
    return a, b


def _pick(candidates, **kwargs):
    return mp.pick(candidates, task_kind="coding", **kwargs)


def test_red_first_pick_flips_to_the_candidate_measured_under_this_harness():
    a, b = _candidates()
    # On main, the harness kwarg is ignored and 46.0 beats 44.8 by score_per_cost.
    picked = _pick([a, b], harness=b["harness"]["key"])
    assert picked is not None
    assert picked["name"] == "model-b"


def test_no_harness_given_keeps_todays_pick_unchanged():
    a, b = _candidates()
    picked = _pick([a, b])
    assert picked["name"] == "model-a"


def test_unstamped_candidate_is_kept_only_when_no_stamped_candidate_exists():
    a, b = _candidates()
    plain = {
        "name": "plain",
        "task_kind": "coding",
        "score": 50.0,
        "cost": {"input": 1.0, "output": 0.0},
    }
    # A stamped candidate with another key is always dropped, even when none
    # matches the requested harness; then only the unstamped one remains.
    picked = _pick([a, b, plain], harness="no-such-profile-key")
    assert picked["name"] == "plain"
    # With a matching stamped candidate present, the unstamped one is not used.
    picked = _pick([a, b, plain], harness=b["harness"]["key"])
    assert picked["name"] == "model-b"


def test_profile_key_is_stable_and_changes_with_one_field():
    module = _module()
    x, y = _profiles()
    again = module.profile(
        tools_n=4,
        compaction_trigger="auto",
        token_cap=32768,
        stop_rule="tests green",
        subagents=True,
    )
    assert again["key"] == x["key"]
    assert x["key"] != y["key"]
    changed = module.profile(
        tools_n=4,
        compaction_trigger="auto",
        token_cap=32769,
        stop_rule="tests green",
        subagents=True,
    )
    assert changed["key"] != x["key"]
    assert changed["token_cap"] == 32769


def test_stamp_preserves_every_other_key_and_counts():
    module = _module()
    module.reset_counters()
    x, _ = _profiles()
    record = {"model": "m", "score": 12.5, "cost": 3.0, "task": "coding"}
    stamped = module.stamp(record, x)
    assert stamped["score"] == 12.5
    assert stamped["cost"] == 3.0
    assert stamped["task"] == "coding"
    assert stamped["model"] == "m"
    assert stamped["harness"] is x
    assert record == {"model": "m", "score": 12.5, "cost": 3.0, "task": "coding"}
    assert module.counters["stamped"] == 1


def test_comparable_only_inside_one_profile():
    module = _module()
    a, b = _candidates()
    same_profile = dict(a)
    assert module.comparable(a, same_profile) is True
    assert module.comparable(a, b) is False
    plain = {"name": "plain", "score": 1.0}
    assert module.comparable(a, plain) is False
    assert module.comparable(plain, dict(plain)) is False


def test_bridges_only_for_a_model_scored_under_two_profiles():
    module = _module()
    module.reset_counters()
    a, b = _candidates()
    x, y = _profiles()
    c1 = {"model": "c", "score": 40.0, "harness": x}
    c2 = {"model": "c", "score": 41.0, "harness": y}
    table = module.bridges([a, b, c1, c2])
    assert sorted(set(table["c"])) == sorted({x["key"], y["key"]})
    assert len(set(table[a["name"]])) == 1
    assert len(set(table[b["name"]])) == 1
    assert module.counters["bridges_found"] == 1


def test_rank_never_ranks_an_unstamped_record():
    module = _module()
    a, b = _candidates()
    x, y = _profiles()
    plain = {"model": "plain", "score": 99.0}
    result = module.rank([a, b, plain], y["key"])
    assert [r["name"] for r in result["ranked"]] == ["model-b"]
    assert result["unstamped"] == 1
    # A different key sees only model-a, and still no unstamped record ranked.
    other = module.rank([a, b, plain], x["key"])
    assert [r["name"] for r in other["ranked"]] == ["model-a"]


def test_counters_exposed_as_the_measure():
    module = _module()
    module.reset_counters()
    a, b = _candidates()
    x, y = _profiles()
    module.stamp({"model": "m", "score": 1.0}, x)
    picked = _pick([a, b], harness=y["key"])
    assert picked["name"] == "model-b"
    assert module.counters["cross_profile_refused"] == 1
    plain = {"model": "plain", "score": 1.0}
    module.rank([plain], x["key"])
    assert module.counters["unstamped_seen"] >= 1
    module.comparable(a, b)
    assert module.counters["unstamped_seen"] >= 1
    module.bridges([a, b])
    assert module.counters["bridges_found"] == 0


def test_module_docstring_names_research_and_counters():
    module = _module()
    doc = module.__doc__ or ""
    assert "sl-q12" in doc
    assert "harness" in doc.lower()
    for name in ("stamped", "unstamped_seen", "cross_profile_refused", "bridges_found"):
        assert name in doc
