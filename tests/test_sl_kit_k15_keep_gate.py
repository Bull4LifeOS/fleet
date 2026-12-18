"""Tests for SL-KIT K15 KEEP-GATE (superleader/pass_ledger.py).

The verdict: keep_gate keeps a changed harness only when its pass share improves on
held-out rows (rows that did not select the change and appear in every parent run) AND
the held-out rows it newly breaks sit under the parent's own run-to-run self-noise,
measured from at least two runs of the unchanged parent. Fewer than two parent runs or
no held-out row fails closed to revert, never a guess. Spec: docs/research/sl-q16.md
"Take first" (line 218), copying its source 3 (ErrorBook-RSI, which measured a change
whose gains rose while its collateral regressions ran above the 13.0% self-noise,
producing negative held-out net change - exactly what an aggregate keep gate keeps).

Red-first: keep_gate and record_keep_gate do not exist on fleet main, and the first
test documents the hole itself - decide() on the aggregate pass counts says "keep" for
precisely the change that breaks held-out rows above the parent's noise.
"""

import json

import pytest

from superleader import pass_ledger

# Two runs of the unchanged parent on the same 8 rows. They disagree only on the
# noisy row x6 (True in run 1, False in run 2), so the parent's self-noise on the
# 6 held-out rows is 1/6.
PARENT_RUN_1 = {
    "x1": True, "x2": True, "x3": True,
    "x4": False, "x5": False, "x6": True,
    "s1": False, "s2": False,
}
PARENT_RUN_2 = {
    "x1": True, "x2": True, "x3": True,
    "x4": False, "x5": False, "x6": False,
    "s1": False, "s2": False,
}
# The changed harness fixes the two rows that chose it (s1, s2) and two held-out rows
# (x4, x5) but newly breaks held-out x2 and x3 - a break the parent's own noise cannot
# explain - so the aggregate rises (4 -> 6 passes) while the held-out rows get worse.
CHILD_RUN = {
    "x1": True, "x2": False, "x3": False,
    "x4": True, "x5": True, "x6": True,
    "s1": True, "s2": True,
}
SELECTED = {"s1", "s2"}


def test_decide_on_aggregate_counts_keeps_what_breaks_held_out_rows():
    # The hole on main: the aggregate pass count rises, so decide() keeps the change...
    assert pass_ledger.decide(4, 6, higher_is_better=True) == "keep"
    # ...while the keep gate reverts it for collateral damage above self-noise.
    result = pass_ledger.keep_gate([PARENT_RUN_1, PARENT_RUN_2], CHILD_RUN, SELECTED)
    assert result["decision"] == "revert"
    assert "newly broken" in result["reason"]
    assert "above self-noise" in result["reason"]


def test_keep_gate_measures_gain_noise_and_newly_broken():
    result = pass_ledger.keep_gate([PARENT_RUN_1, PARENT_RUN_2], CHILD_RUN, SELECTED)
    assert result["held_out"] == ["x1", "x2", "x3", "x4", "x5", "x6"]
    # Child passes 4/6 held-out; parents pass 4/6 and 3/6 -> mean 3.5/6.
    assert result["held_out_gain"] == pytest.approx(4 / 6 - 3.5 / 6)
    # Only x6 differs between the two parent runs.
    assert result["self_noise"] == pytest.approx(1 / 6)
    # x2 and x3 pass in every parent run and fail in the child.
    assert result["newly_broken"] == pytest.approx(2 / 6)
    assert result["decision"] == "revert"


def test_keep_gate_keeps_a_held_out_gain_within_self_noise():
    parents = [
        {"x1": True, "x2": True, "x3": False, "s1": False},
        {"x1": True, "x2": False, "x3": False, "s1": False},
    ]
    child = {"x1": True, "x2": True, "x3": True, "s1": True}
    result = pass_ledger.keep_gate(parents, child, {"s1"})
    assert result["decision"] == "keep"
    assert result["held_out_gain"] == pytest.approx(1.0 - 0.5)
    assert result["self_noise"] == pytest.approx(1 / 3)
    assert result["newly_broken"] == 0.0


def test_newly_broken_at_exactly_self_noise_is_kept():
    parents = [
        {"x1": True, "x2": True, "x3": True, "x4": True, "x5": False},
        {"x1": False, "x2": True, "x3": True, "x4": True, "x5": False},
    ]
    # x2 is newly broken (1/5) and the noisy x1 makes self-noise 1/5: at the
    # parent's noise, not above it, and the gain (+0.1) holds, so the change keeps.
    child = {"x1": True, "x2": False, "x3": True, "x4": True, "x5": True}
    result = pass_ledger.keep_gate(parents, child, set())
    assert result["decision"] == "keep"
    assert result["newly_broken"] == pytest.approx(result["self_noise"])


def test_keep_gate_reverts_a_flat_held_out_gain_naming_the_gain_side():
    parents = [{"x1": True, "x2": False}, {"x1": True, "x2": False}]
    child = {"x1": True, "x2": False}
    result = pass_ledger.keep_gate(parents, child, set())
    assert result["decision"] == "revert"
    assert result["held_out_gain"] == 0.0
    assert "held-out gain" in result["reason"]
    # The collateral side did not fail, so the reason does not name it.
    assert "newly broken" not in result["reason"]


def test_keep_gate_reason_names_both_sides_when_both_fail():
    parents = [{"x1": True, "x2": True}, {"x1": True, "x2": True}]
    child = {"x1": False, "x2": False}
    result = pass_ledger.keep_gate(parents, child, set())
    assert result["decision"] == "revert"
    assert "held-out gain" in result["reason"]
    assert "newly broken" in result["reason"]


def test_keep_gate_fails_closed_with_fewer_than_two_parent_runs():
    for runs in ([], [PARENT_RUN_1]):
        result = pass_ledger.keep_gate(runs, CHILD_RUN, SELECTED)
        assert result["decision"] == "revert"
        assert result["reason"] == "no self-noise measured"
        assert result["held_out_gain"] is None
        assert result["self_noise"] is None
        assert result["newly_broken"] is None


def test_a_bare_parent_dict_counts_as_one_run_and_still_fails_closed():
    # A caller handing one run as a bare dict does not get a silent guess:
    # it is one parent run, so there is no self-noise to measure.
    result = pass_ledger.keep_gate(PARENT_RUN_1, CHILD_RUN, SELECTED)
    assert result["decision"] == "revert"
    assert result["reason"] == "no self-noise measured"


def test_keep_gate_fails_closed_with_no_held_out_row():
    parents = [{"s1": False}, {"s1": False}]
    result = pass_ledger.keep_gate(parents, {"s1": True}, {"s1"})
    assert result["decision"] == "revert"
    assert result["reason"] == "no held-out row"
    assert result["held_out"] == []
    assert result["held_out_gain"] is None


def test_held_out_rows_skip_selected_and_rows_a_parent_missed():
    # y1 is missing from the first parent run, so it is not held-out even though
    # the child ran it; s1 chose the change, so it is not held-out either.
    parents = [{"x1": True}, {"x1": True, "s1": False}]
    child = {"x1": True, "y1": True, "s1": True}
    result = pass_ledger.keep_gate(parents, child, {"s1"})
    assert result["held_out"] == ["x1"]


def test_keep_gate_counters_track_each_outcome():
    pass_ledger.reset_counters()
    # A flat held-out gain reverts for gain only.
    pass_ledger.keep_gate(
        [{"x1": True}, {"x1": True}], {"x1": True}, set())
    # The collateral case from the red-first test reverts for collateral only.
    pass_ledger.keep_gate([PARENT_RUN_1, PARENT_RUN_2], CHILD_RUN, SELECTED)
    # A clean held-out gain keeps.
    pass_ledger.keep_gate(
        [{"x1": True, "x2": False}, {"x1": True, "x2": False}],
        {"x1": True, "x2": True}, set())
    # A gate with nothing to measure fails closed.
    pass_ledger.keep_gate([], CHILD_RUN, SELECTED)
    assert pass_ledger.counters() == {
        "gates_run": 4,
        "kept": 1,
        "reverted_for_gain": 1,
        "reverted_for_collateral": 1,
        "reverted_for_no_measurement": 1,
    }


def test_a_revert_that_fails_both_sides_counts_under_both_counters():
    pass_ledger.reset_counters()
    pass_ledger.keep_gate(
        [{"x1": True, "x2": True}, {"x1": True, "x2": True}],
        {"x1": False, "x2": False}, set())
    assert pass_ledger.counters() == {
        "gates_run": 1,
        "kept": 0,
        "reverted_for_gain": 1,
        "reverted_for_collateral": 1,
        "reverted_for_no_measurement": 0,
    }


def test_record_keep_gate_returns_a_json_fileable_record():
    record = pass_ledger.record_keep_gate(
        [PARENT_RUN_1, PARENT_RUN_2], CHILD_RUN, SELECTED)
    assert record["decision"] == "revert"
    assert "newly broken" in record["reason"]
    assert record["parents"] == 2
    assert record["selected"] == ["s1", "s2"]
    assert record["held_out"] == ["x1", "x2", "x3", "x4", "x5", "x6"]
    # Filed as one JSON line exactly the way append_record files its records.
    parsed = json.loads(json.dumps(record))
    assert parsed["held_out_gain"] == pytest.approx(1 / 12)
    assert parsed["self_noise"] == pytest.approx(1 / 6)


def test_record_keep_gate_defaults_to_no_selected_rows():
    record = pass_ledger.record_keep_gate(
        [{"x1": True}, {"x1": True}], {"x1": True})
    assert record["selected"] == []
    # Nothing chosen means every child row is held-out; a flat gain reverts.
    assert record["decision"] == "revert"
    assert "held-out gain" in record["reason"]


def test_a_string_selection_is_refused_not_guessed():
    # set("x1") would silently become {"x", "1"}: a bare string is refused.
    with pytest.raises(ValueError):
        pass_ledger.keep_gate(
            [{"x1": True}, {"x1": True}], {"x1": True}, "x1")


def test_a_non_dict_run_is_refused_not_guessed():
    with pytest.raises(ValueError):
        pass_ledger.keep_gate([["x1"], ["x1"]], {"x1": True}, set())
    with pytest.raises(ValueError):
        pass_ledger.keep_gate([{"x1": True}, {"x1": True}], ["x1"], set())
