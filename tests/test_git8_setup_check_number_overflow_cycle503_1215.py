"""Huge-int timeouts must not crash superleader.setup_check._number.

Row t_2612150653119a206b (SL-GOAL study git8, fill3 cycle503).

STUDY (FIRST-GO, 2026-12-15):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
- BEST: reuse-after-audit, gap only. superleader/setup_check._number
  (setup_check.py:101-116) returns value as float or None, but the int/float
  branch does float(value) unguarded (setup_check.py:108), so 10**400 raises
  OverflowError; siblings status.py:88-93 and loop.py:70-77 already catch it.
- DATA: measured 2026-12-15: _number(10**400) and _number(-(10**400)) raise
  OverflowError; _number(10**12) == 1000000000000.0; _number(None) is None;
  _number(True) is None; _number('20s') == 20.0.
- PLAN: this test file only; defect pins xfail(strict=True); patch travels as
  READY-PATCH in the test docstring below.
- DONE-10/10: anchors pass now; 2 huge-int pins fail red now and pass green
  with the patch; full suite green.

READY-PATCH (apply to superleader/setup_check.py, then remove xfails):
    if isinstance(value, (int, float)):
        try:
            return float(value)
        except (TypeError, ValueError, OverflowError):
            return None
"""

import importlib.util
import os

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODULE = os.path.join(HERE, "superleader", "setup_check.py")


def _load():
    spec = importlib.util.spec_from_file_location("setup_check_under_test", MODULE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_anchor_finite_values_pass_through():
    sc = _load()
    assert sc._number(7) == 7.0
    assert sc._number(3.5) == 3.5
    assert sc._number(10 ** 12) == 1000000000000.0


def test_anchor_junk_and_bools_are_none():
    sc = _load()
    assert sc._number(None) is None
    assert sc._number(True) is None
    assert sc._number(False) is None
    assert sc._number("not a number") is None
    assert sc._number(object()) is None


def test_anchor_string_spellings_convert():
    sc = _load()
    assert sc._number("20s") == 20.0
    assert sc._number("  3.5  ") == 3.5
    assert sc._number("-2") == -2.0


@pytest.mark.xfail(strict=True, reason="READY-PATCH: setup_check._number OverflowError")
def test_huge_positive_int_returns_none():
    sc = _load()
    assert sc._number(10 ** 400) is None


@pytest.mark.xfail(strict=True, reason="READY-PATCH: setup_check._number OverflowError")
def test_huge_negative_int_returns_none():
    sc = _load()
    assert sc._number(-(10 ** 400)) is None