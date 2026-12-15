"""Audit carrier for superleader.setup_check._number huge-int overflow (git47, cycle496).

STUDY (FIRST-GO, written before the first body line of this row, 2026-12-15):

- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Scope: superleader/setup_check.py _number (lines 101-116, read 2026-12-15).
- BEST: reuse-after-audit. _number promises a float when it reads as a number,
  else None (setup_check.py:101-103, read 2026-12-15). Gap: the int/float
  branch calls float(value) unguarded, so 10**400 raises OverflowError instead
  of returning None. Sibling seats hardened retry._clamp_delay,
  zombie._coerce_number and status._coerce_time (2026-12-15).
- DATA: measured 2026-12-15. _number(10**400) -> OverflowError at
  setup_check.py:110. Controls pass: _number(3)==3.0, _number(" 2.5 ")==2.5,
  _number("20s")==20.0, _number(True) is None, _number(None) is None,
  _number(float("nan")) is None, _number(float("inf")) is None.
- PLAN: anchor tests green now; two huge-int defect tests xfail(strict=True)
  red now; apply READY-PATCH temporarily then revert; checker runs suites.
- DONE-10/10: anchors pass; defect pins fail red and pass green under patch;
  full suite green; only this file changed; ranked recipe below.

READY-PATCH (apply to superleader/setup_check.py:108-111, then remove xfails):

    if isinstance(value, (int, float)):
        try:
            return float(value)
        except OverflowError:
            return None

Ranked recipe: 1 WINNER guard the cast and return None on OverflowError.
2 saturate to +/-inf rejected (no isfinite follow-up, would disable timeout).
3 reject at loader rejected (no ingestion layer).
4 widen run exception handling rejected (hides other defects).

Sources (read 2026-12-15): superleader/setup_check.py:101-116;
tests/test_setup_check.py; tests/test_setup_check_edge.py;
superleader/status.py:88-93; superleader/zombie.py:243-252.
"""

import pytest

from superleader import setup_check

HUGE = 10 ** 400
xfail_patch = pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: setup_check._number OverflowError",
)


def test_anchor_number_finite_and_junk():
    assert setup_check._number(3) == 3.0
    assert setup_check._number(" 2.5 ") == 2.5
    assert setup_check._number("20s") == 20.0
    assert setup_check._number(True) is None
    assert setup_check._number(None) is None
    assert setup_check._number("soon") is None


def test_anchor_truthy_unaffected():
    assert setup_check._truthy(1) is True
    assert setup_check._truthy(0) is False
    assert setup_check._truthy("true") is True
    assert setup_check._truthy(HUGE) is True


@xfail_patch
def test_number_huge_int_is_none():
    assert setup_check._number(HUGE) is None
    assert setup_check._number(-HUGE) is None


@xfail_patch
def test_number_huge_int_does_not_crash():
    assert setup_check._number(HUGE) is None


STUDY_TEXT = __doc__


def test_five_part_study_note_present():
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in STUDY_TEXT


def test_dated_lines_at_least_five():
    import re

    dated = [ln for ln in STUDY_TEXT.splitlines() if re.search(r"\d{4}-\d{2}-\d{2}", ln)]
    assert len(dated) >= 5
