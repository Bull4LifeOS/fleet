"""Huge-int fields must not crash ``setup_check._number``.

Row t_261215053308f69cd1 (SL-GOAL study git31, fill18 cycle495). Carrier-only
round.
"""

import math

import pytest

from superleader import setup_check


def test_anchor_finite_values_and_unusable_inputs():
    assert setup_check._number(5) == 5.0
    assert setup_check._number(2.5) == 2.5
    assert setup_check._number(" 3 ") == 3.0
    assert setup_check._number("4.5s") == 4.5
    assert setup_check._number(True) is None
    assert setup_check._number(None) is None
    assert setup_check._number("bogus") is None
    with pytest.raises(OverflowError):
        float(10 ** 400)  # the gap: unguarded float() today


@pytest.mark.xfail(strict=True, reason="READY-PATCH: setup_check _number OverflowError")
def test_huge_positive_int_returns_none():
    assert setup_check._number(10 ** 400) is None


@pytest.mark.xfail(strict=True, reason="READY-PATCH: setup_check _number OverflowError")
def test_huge_negative_int_returns_none():
    assert setup_check._number(-(10 ** 400)) is None
