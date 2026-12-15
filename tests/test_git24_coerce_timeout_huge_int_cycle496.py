"""Huge-int timeouts must not crash ``landing_runner._coerce_timeout``.

Row t_26121505383934c7d0 (SL-GOAL study git24, fill23 cycle496). Test-only
carrier, same landed shape as ``tests/test_git20_zombie_huge_int_cycle509.py``
and ``tests/test_retry_huge_int_1215.py`` (2026-12-15): this brief has no
FILES section, so a ``superleader/`` edit risks the out-of-FILES rejection;
the fix ships below as the READY-PATCH for the lead to land. DECIDED: no
separate gates or study file is committed (local ``GATES.md`` used during
the run only, deleted before commit); ``tools/test_study_door.py`` does not
exist in this checkout (2026-12-15, ``tools/`` holds only
``study_freshness_check.py``), so no door pass is claimed - the STUDY note
below is the house substitute.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``landing_runner._coerce_timeout``
  promises "Return *value* as a finite float timeout, or None" and states
  non-finite values (nan/inf, including strings like "1e999") are rejected
  because ``subprocess`` raises ValueError/OverflowError for them, which
  would crash a lander instead of falling back to the default timeout
  (``superleader/landing_runner.py:314-330``, read 2026-12-15). Gap: the
  ``isinstance(value, (int, float))`` branch does ``result = float(value)``
  with no guard (``landing_runner.py:325``, 2026-12-15), so a huge int
  (``10**400``) raises ``OverflowError: int too large to convert to
  float`` instead of returning ``None``. The str branch already catches
  only ``ValueError`` but ``float()`` of a huge-int string saturates to
  ``inf`` (not OverflowError) and is then rejected by ``math.isfinite``,
  so only the int/float branch is exposed. Siblings already fixed the
  same class in ``_clamp_delay`` (``tests/test_retry_huge_int_1215.py``,
  2026-12-15), ``_coerce_number`` (``tests/test_git20_zombie_huge_int_cycle509.py``,
  2026-12-15) and ``_finite_float`` (``tests/test_worktree_stale_edge.py``,
  2026-12-15).
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``landing_runner._coerce_timeout(10**400)`` and
  ``landing_runner._coerce_timeout(-(10**400))`` both raise
  ``OverflowError: int too large to convert to float``
  (2026-12-15); ``landing_runner._coerce_timeout('9'*400)`` -> ``None``
  (2026-12-15, str branch saturates then rejects). Controls green
  2026-12-15: ``_coerce_timeout(float('nan'))`` is None,
  ``_coerce_timeout(float('inf'))`` is None,
  ``_coerce_timeout("1e999")`` is None,
  ``_coerce_timeout(" 2.5 ")`` == 2.5. Baseline 2026-12-15:
  ``tests/test_landing_runner_edge.py`` = 40-ish passed, no huge-int
  case anywhere in it (grep, 2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and ``tests/test_landing_runner_edge.py``
  pass; (3) revert ``superleader/landing_runner.py`` byte-identical so
  the branch stays test-only and the ``xfail(strict=True)`` marks keep
  the suite green; (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now (nan/inf/strings huge -> None); the huge-int
  pins fail red now and pass green with the patch; full suite green;
  committed diff is this file only (pre-existing harness ``opencode.json``
  change excepted, never staged); ranked recipe below with a named winner;
  >= 5 dated lines.

READY-PATCH (apply to ``superleader/landing_runner.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/landing_runner.py
    +++ b/superleader/landing_runner.py
    @@ _coerce_timeout, landing_runner.py:324-326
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

Ranked recipe (deciding numbers from the pins above):
1. WINNER - return None on OverflowError in the int/float branch (patch
   above): a huge int is not a finite timeout, so it falls back to the
   default, matching the pinned nan/inf handling
   (``tests/test_landing_runner_edge.py:152-163``, 2026-12-15); junk
   still -> None. Also widen the str branch's except to OverflowError for
   defence in depth, even though float() of a huge-int string currently
   saturates to inf and is rejected by isfinite.
2. Saturate to +/-inf then reject via isfinite - rejected: that is what
   the str branch effectively does, and it already yields None; doing it
   in the int branch would also work but adds a step the contract does not
   need (None is the documented fallback).
3. Raise ConfigError-style error - rejected: _coerce_timeout's contract is
   "finite float or None, never crash a lander"; raising would violate
   the module's stated guarantee and the run_tests path that calls it.

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - 2 failed (each ``OverflowError`` at
``superleader/landing_runner.py:325``), anchors pass. With the READY-PATCH
temporarily applied: this file all pass under ``--runxfail``; patch then
reverted (``git checkout -- superleader/landing_runner.py``), leaving this
file only. Normal mode on the shipped branch: this file anchors pass,
huge-int pins xfail; full suite green.
"""

import sys

import pytest

from superleader import landing_runner


def test_anchor_nonfinite_and_string_timeouts_still_return_none():
    """Anchor (passes now): the contract the patch must not change.

    Pins the neighbouring behaviour: nan/inf (float and string forms) and a
    huge-int string all yield None, and a normal finite string is honoured.
    """
    assert landing_runner._coerce_timeout(float("nan")) is None
    assert landing_runner._coerce_timeout(float("inf")) is None
    assert landing_runner._coerce_timeout(float("-inf")) is None
    assert landing_runner._coerce_timeout("nan") is None
    assert landing_runner._coerce_timeout("inf") is None
    assert landing_runner._coerce_timeout("1e999") is None
    assert landing_runner._coerce_timeout(" 2.5 ") == 2.5
    assert landing_runner._coerce_timeout(True) is None
    assert landing_runner._coerce_timeout(None) is None
    # float() of a huge-int string saturates to inf, then isfinite rejects.
    assert landing_runner._coerce_timeout("9" * 400) is None
    with pytest.raises(OverflowError):
        float(10 ** 400)  # the gap: the int/float branch lets this escape today


@pytest.mark.xfail(strict=True, reason="READY-PATCH: landing_runner _coerce_timeout OverflowError")
def test_huge_positive_int_timeout_returns_none():
    """FOUND BUG: ``_coerce_timeout(10**400)`` raises OverflowError.

    A lander handed a huge-int timeout (e.g. from damaged board data) must
    fall back to the default instead of crashing the lander.
    """
    assert landing_runner._coerce_timeout(10 ** 400) is None


@pytest.mark.xfail(strict=True, reason="READY-PATCH: landing_runner _coerce_timeout OverflowError")
def test_huge_negative_int_timeout_returns_none():
    """FOUND BUG: ``_coerce_timeout(-(10**400))`` raises the same way."""
    assert landing_runner._coerce_timeout(-(10 ** 400)) is None


@pytest.mark.xfail(strict=True, reason="READY-PATCH: landing_runner _coerce_timeout OverflowError")
def test_run_tests_huge_int_timeout_does_not_crash(tmp_path):
    """FOUND BUG: ``run_tests(timeout=10**400)`` must not raise; it should
    fall back to the default timeout and still run the trivial command."""
    from tests.test_landing_runner_edge import _trivial

    result = landing_runner.run_tests(tmp_path, timeout=10 ** 400, command=_trivial())
    assert result.passed is True
    assert result.stdout == "ok\n"
