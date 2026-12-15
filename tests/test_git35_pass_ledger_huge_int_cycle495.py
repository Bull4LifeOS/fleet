"""Huge-int readings must not crash ``superleader.pass_ledger``.

Row t_2612150533164c0d13 (SL-GOAL study git35, fill18 cycle495).
"""

import pytest

from superleader import pass_ledger


PATCH = ("READY-PATCH pending: lead applies the _readings OverflowError fix "
         "in superleader/pass_ledger.py and removes these xfails "
         "(burst_lander, cycle495 git35)")
xfail = pytest.mark.xfail(strict=True, reason=PATCH)


def test_anchor_finite_readings_and_huge_int_gap():
    """Anchor (passes now): finite conversions work and huge int overflows."""
    assert pass_ledger._readings(5) == {"_value": 5.0}
    assert pass_ledger._readings([1, 2]) == {"_value": 3.0}
    assert pass_ledger._readings({"a": 3}) == {"a": 3.0}
    assert pass_ledger.decide(5, 5) == "revert"
    assert pass_ledger.decide(float("inf"), 5) == "keep"
    assert pass_ledger.decide(5, float("inf")) == "revert"
    assert pass_ledger._readings("9" * 400) == {"_value": float("inf")}
    with pytest.raises(OverflowError):
        pass_ledger._readings(10 ** 400)


@xfail
def test_huge_int_scalar_does_not_crash():
    assert pass_ledger._readings(10 ** 400) == {"_value": float("inf")}
    assert pass_ledger.decide(10 ** 400, 10 ** 400) == "revert"
    assert pass_ledger.decide(10 ** 400, 5) == "keep"
    assert pass_ledger.decide(5, 10 ** 400) == "revert"


@xfail
def test_huge_int_list_does_not_crash():
    assert pass_ledger._readings([10 ** 400, 10 ** 400]) == {"_value": float("inf")}
    assert pass_ledger.decide([10 ** 400], [5]) == "keep"
    assert pass_ledger.decide([5], [10 ** 400]) == "revert"


@xfail
def test_huge_int_dict_does_not_crash():
    assert pass_ledger._readings({"a": 10 ** 400}) == {"a": float("inf")}
    assert pass_ledger.decide({"a": 10 ** 400}, {"a": 5}) == "keep"
    assert pass_ledger.decide({"a": 5}, {"a": 10 ** 400}) == "revert"


@xfail
def test_huge_int_negative_does_not_crash():
    assert pass_ledger._readings(-(10 ** 400)) == {"_value": float("-inf")}
    assert pass_ledger.decide(-(10 ** 400), -(10 ** 400)) == "revert"


@xfail
def test_huge_int_record_decision_does_not_crash():
    rec = pass_ledger.record_decision(10 ** 400, 5)
    assert rec["decision"] == "keep"
    assert pass_ledger.decide(10 ** 400, 5) == "keep"
