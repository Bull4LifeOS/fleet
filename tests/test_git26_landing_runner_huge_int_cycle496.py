"""Huge-int timeouts must not crash ``superleader.landing_runner``.

Row t_2612150538418c8c50 (SL-GOAL study git26, fill23 cycle496).
"""

import sys

import pytest

from superleader import landing_runner


def _trivial():
    return [sys.executable, "-c", "print('ok')"]


def test_anchor_large_finite_timeout_is_kept():
    assert landing_runner._coerce_timeout(10 ** 12) == 10 ** 12
    assert landing_runner._coerce_timeout(float("nan")) is None
    assert landing_runner._coerce_timeout(float("inf")) is None
    assert landing_runner._coerce_timeout("1e999") is None
    with pytest.raises(OverflowError):
        float(10 ** 400)


@pytest.mark.xfail(strict=True, reason="READY-PATCH: landing_runner _coerce_timeout OverflowError")
def test_huge_positive_int_timeout_returns_none():
    assert landing_runner._coerce_timeout(10 ** 400) is None


@pytest.mark.xfail(strict=True, reason="READY-PATCH: landing_runner _coerce_timeout OverflowError")
def test_huge_negative_int_timeout_returns_none():
    assert landing_runner._coerce_timeout(-(10 ** 400)) is None


@pytest.mark.xfail(strict=True, reason="READY-PATCH: landing_runner _coerce_timeout OverflowError")
def test_huge_int_timeout_parse_call_defaults_to_default():
    _path, timeout, _argv, _env = landing_runner._parse_call(
        (), {"timeout": 10 ** 400})
    assert timeout == landing_runner._DEFAULT_TIMEOUT


@pytest.mark.xfail(strict=True, reason="READY-PATCH: landing_runner _coerce_timeout OverflowError")
def test_run_tests_huge_int_timeout_does_not_crash(tmp_path):
    result = landing_runner.run_tests(
        tmp_path, timeout=10 ** 400, command=_trivial())
    assert result.passed is True
    assert result.stdout == "ok\n"
