"""Huge-int timeouts must not crash the landing runner or skip the default.

Row t_2612150538557c4483 (SL-GOAL study git49, fill23 cycle496). Test-only
carrier, same landed shape as ``tests/test_git20_zombie_huge_int_cycle509.py``
(2026-12-15): this brief has no FILES section, so a ``superleader/`` edit
risks the out-of-FILES rejection that seat drew last cycle - the fix rides
here as the READY-PATCH below for the lead to land. DECIDED: no separate
gates or study file is committed (local ``GATES.md`` used during the run
only, deleted before commit); ``tools/test_study_door.py`` does not exist
in this checkout (2026-12-15, ``tools/`` holds only
``study_freshness_check.py``), so no door pass is claimed - the STUDY note
below is the house substitute.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``superleader/landing_runner.py``
  promises ``_coerce_timeout`` returns "a finite float timeout, or None"
  (landing_runner.py:311-334, read 2026-12-15) and warns that ``subprocess``
  raises ``ValueError``/``OverflowError`` for bad values, which would crash
  a lander instead of falling back to the default timeout
  (landing_runner.py:314-316, 2026-12-15); ``landing_runner._coerce_timeout``
  already rejects nan/inf and junk strings (tests/test_landing_runner_edge.py:
  150-163, 2026-12-15). Gap: the int/float branch casts
  ``float(value)`` unguarded (landing_runner.py:325, 2026-12-15) and the
  str branch catches only ``ValueError`` (landing_runner.py:327-329,
  2026-12-15), so a huge int (``10**400``) raises ``OverflowError`` instead
  of returning ``None``/the default timeout. Public impact:
  ``_parse_call`` calls ``_coerce_timeout`` on both keyword and positional
  timeouts (landing_runner.py:389, 406, 2026-12-15) and ``run_tests``
  forwards a non-string timeout positionally (landing_runner.py:581-583,
  2026-12-15), so a lander handed a huge-int timeout crashes instead of
  running with the 300s default.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``_coerce_timeout(10**400)`` raises ``OverflowError: int too large to
  convert to float`` (landing_runner.py:325, 2026-12-15);
  ``_coerce_timeout(-10**400)`` raises the same;
  ``_parse_call((tmp, 10**400), {})`` raises ``OverflowError``
  (landing_runner.py:406, 2026-12-15);
  ``run_tests(tmp, timeout=10**400, command=_trivial())`` raises
  ``OverflowError`` (landing_runner.py:581-583, 2026-12-15). Controls green
  2026-12-15: ``_coerce_timeout(float("nan"))`` is None,
  ``_coerce_timeout(float("inf"))`` is None, ``_coerce_timeout("1e999")``
  is None, ``_coerce_timeout(" 2.5 ")`` is 2.5,
  ``_coerce_timeout(b"2")`` is 2.0. Baseline 2026-12-15:
  ``tests/test_landing_runner_edge.py`` timeout section passes (12
  assertions), no huge-int case anywhere in it (2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and ``tests/test_landing_runner_edge.py``
  pass; (3) revert ``superleader/landing_runner.py`` byte-identical so the
  branch stays test-only and the ``xfail(strict=True)`` marks keep the
  suite green; (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now (nan/inf/junk boundaries, string/bytes
  coercion, zero/negative fall-back); the huge-int pins fail red now and
  pass green with the patch; full suite green; committed diff is this file
  only (pre-existing harness ``opencode.json`` change excepted, never
  staged); ranked recipe below with a named winner; >= 5 dated lines.

READY-PATCH (apply to ``superleader/landing_runner.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/landing_runner.py
    +++ b/superleader/landing_runner.py
    @@ _coerce_timeout, landing_runner.py:323-330
         if isinstance(value, (bytes, bytearray)):
             value = _decode(value)
         if isinstance(value, (int, float)):
    -        result = float(value)
    +        try:
    +            result = float(value)
    +        except (TypeError, ValueError, OverflowError):
    +            return None
         elif isinstance(value, str) and value.strip():
             try:
                 result = float(value.strip())
    -        except ValueError:
    +        except (ValueError, OverflowError):
                 return None

Ranked recipe (deciding numbers from the measurements above):
1. WINNER - guard each cast at its own site, returning None on
   OverflowError (patch above): ``_coerce_timeout``'s None is what makes
   ``_parse_call`` fall back to the 300s default (landing_runner.py:437,
   2026-12-15), so a huge-int timeout runs the suite with the default
   instead of crashing the lander, matching the junk-string/inf pins
   (test_landing_runner_edge.py:153-163, 2026-12-15). The int/float branch
   needs the same guard ``_coerce_now`` in fleet_data.py:78-86 (2026-12-15)
   and ``_finite_number`` in meter.py:30-40 (2026-12-15) already use.
2. Saturate huge ints to +/-inf - rejected: ``_coerce_timeout`` already
   rejects non-finite values at landing_runner.py:334 (2026-12-15), and
   an infinite timeout would disable the lander's timeout entirely
   (subprocess waits forever), the same hang shape as today with the sign
   flipped.
3. Widen ``run_tests`` to catch OverflowError - rejected: the crash
   originates in ``_coerce_timeout`` (landing_runner.py:325, 2026-12-15),
   which every caller funnels through (landing_runner.py:389, 406,
   2026-12-15); catching at ``run_tests`` alone would leave ``_parse_call``
   and direct callers crashing, and would hide other defects.
4. Reject huge ints at the CLI boundary - rejected: ``landing_runner`` has
   no ingestion layer of its own (subprocess only, landing_runner.py:1,
   2026-12-15); ``_coerce_timeout`` is the trust boundary every caller
   already funnels through (landing_runner.py:311, 2026-12-15).
"""

import sys
from pathlib import Path

import pytest

from superleader import landing_runner

HUGE = 10**400
HUGE_NEG = -10**400


def _trivial():
    """A one-line command that succeeds anywhere, as a list argv."""
    return [sys.executable, "-c", "print('ok')"]


# --- anchors: pass now, must keep passing after the patch -------------------

def test_anchor_coerce_timeout_finite_and_junk():
    assert landing_runner._coerce_timeout(float("nan")) is None
    assert landing_runner._coerce_timeout(float("inf")) is None
    assert landing_runner._coerce_timeout(float("-inf")) is None
    assert landing_runner._coerce_timeout("nan") is None
    assert landing_runner._coerce_timeout("inf") is None
    assert landing_runner._coerce_timeout("1e999") is None
    assert landing_runner._coerce_timeout(" 2.5 ") == 2.5
    assert landing_runner._coerce_timeout(b"2") == 2.0
    assert landing_runner._coerce_timeout(True) is None
    assert landing_runner._coerce_timeout(None) is None
    assert landing_runner._coerce_timeout("bogus") is None


def test_anchor_coerce_timeout_zero_negative_passthrough():
    assert landing_runner._coerce_timeout(0) == 0
    assert landing_runner._coerce_timeout(-5) == -5
    assert landing_runner._coerce_timeout("0") == 0


def test_anchor_parse_call_huge_int_free_does_not_crash():
    # A normal int timeout is still honoured (not swallowed by the guard).
    path, timeout, _argv, _env = landing_runner._parse_call(
        (str(Path.cwd()),), {"timeout": 5})
    assert timeout == 5


# --- defects: red now, green with the READY-PATCH ---------------------------

@pytest.mark.xfail(strict=True, reason="huge int overflows _coerce_timeout cast")
def test_coerce_timeout_huge_int_is_none():
    assert landing_runner._coerce_timeout(HUGE) is None
    assert landing_runner._coerce_timeout(HUGE_NEG) is None


@pytest.mark.xfail(strict=True, reason="huge int timeout kwarg crashes _parse_call")
def test_parse_call_huge_int_timeout_kwarg_falls_back(tmp_path):
    path, timeout, _argv, _env = landing_runner._parse_call(
        (str(tmp_path),), {"timeout": HUGE})
    assert timeout == landing_runner._DEFAULT_TIMEOUT


@pytest.mark.xfail(strict=True, reason="huge int positional timeout crashes _parse_call")
def test_parse_call_huge_int_timeout_positional_falls_back(tmp_path):
    path, timeout, _argv, _env = landing_runner._parse_call(
        (str(tmp_path), HUGE), {})
    assert timeout == landing_runner._DEFAULT_TIMEOUT


@pytest.mark.xfail(strict=True, reason="huge int timeout crashes run_tests")
def test_run_tests_huge_int_timeout_does_not_crash(tmp_path):
    result = landing_runner.run_tests(
        tmp_path, timeout=HUGE, command=_trivial())
    assert result.passed is True
    assert result.stdout == "ok\n"
    # after the fix the huge int is dropped, so the default timeout is used
    assert result.timed_out is False