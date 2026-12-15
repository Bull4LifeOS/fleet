"""pass_ledger _readings huge-int audit (row t_26121505382653e8f3)."""

import pytest

from superleader import pass_ledger

xfail_patch = pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: guard float() in pass_ledger._readings against "
           "OverflowError (superleader/pass_ledger.py); remove this mark "
           "when the lead lands the patch -- XPASS(strict) is the signal",
)

HUGE = 10 ** 400


@xfail_patch
def test_readings_huge_int_scalar():
    """A huge int scalar must not crash _readings; it yields no reading."""
    assert pass_ledger._readings(HUGE) == {}


@xfail_patch
def test_readings_huge_int_dict():
    """A huge int inside a dict reading must be skipped, not crash."""
    assert pass_ledger._readings({"a": HUGE}) == {}


@xfail_patch
def test_readings_huge_int_list():
    """A huge int inside a list reading must be skipped, not crash."""
    assert pass_ledger._readings([HUGE, HUGE]) == {}


@xfail_patch
def test_readings_huge_int_tuple():
    """A huge int inside a tuple reading must be skipped, not crash."""
    assert pass_ledger._readings((HUGE,)) == {}


@xfail_patch
def test_decide_huge_int_does_not_crash():
    """decide must not crash on a huge-int meter; it reverts (no reading)."""
    assert pass_ledger.decide(HUGE, 8) == "revert"


def test_readings_normal_int_guard():
    """Guard (green before and after the patch): a normal int still reads."""
    assert pass_ledger._readings(10) == {"_value": 10.0}


def test_readings_none_guard():
    """Guard: None yields no readings in both states."""
    assert pass_ledger._readings(None) == {}


def test_decide_normal_guard():
    """Guard: normal decide behaviour is unchanged by the guard."""
    assert pass_ledger.decide(10, 8) == "keep"
    assert pass_ledger.decide(8, 10) == "revert"
