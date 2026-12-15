"""Huge-int timeouts must not crash ``superleader.landing_runner._coerce_timeout``.

Row t_26121505331894e22e (SL-GOAL study git36, fill18 cycle495). Test-only
carrier, same landed shape as ``tests/test_retry_huge_int_1215.py:3-10``
(2026-12-15): a round-1 production edit to this very module was rejected
by the burst lander as outside that row's FILES, so the fix rides here as
the READY-PATCH below for the lead to land. DECIDED: no separate gates
file is committed - it would itself risk the same out-of-FILES rejection;
gates live in DONE-10/10 below (local GATES.md used during the run only).

STUDY (FIRST-GO, written before the first code edit of this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``landing_runner._coerce_timeout``
  promises "Return *value* as a finite float timeout, or ``None``" and
  rejects non-finite values (nan/inf, including strings like ``"1e999"``)
  (``superleader/landing_runner.py:314-340``, read 2026-12-15); the
  int/float branch does ``result = float(value)`` with no guard
  (``superleader/landing_runner.py:325``, read 2026-12-15). Gap:
  ``float(10**400)`` raises ``OverflowError``, which is not caught, so a
  huge-int timeout crashes ``_coerce_timeout`` (and ``_parse_call`` /
  ``run_tests``) instead of falling back to the default timeout. Measured
  live 2026-12-15 in this checkout (stdlib, direct call):
  ``landing_runner._coerce_timeout(10**400)`` ->
  ``OverflowError: int too large to convert to float``
  (``superleader/landing_runner.py:325``, 2026-12-15). Controls green
  2026-12-15: ``_coerce_timeout(float('nan'))`` is None,
  ``_coerce_timeout(float('inf'))`` is None, ``_coerce_timeout("1e999")``
  is None, ``_coerce_timeout(" 2.5 ")`` == 2.5, ``_coerce_timeout(2)``
  == 2.0. The string path is already safe because ``float('1'*400)``
  returns ``inf`` rather than raising (measured 2026-12-15), then
  ``isfinite`` rejects it. The house fix already exists in siblings:
  ``status._coerce_time`` catches ``(TypeError, ValueError, OverflowError)``
  (``superleader/status.py:88-93``, 2026-12-15) and
  ``fleet_data._coerce_now`` does the same (``superleader/fleet_data.py:83-90``,
  2026-12-15).
- DATA: existing pins cover nan/inf strings/bool/None/bogus only
  (``tests/test_landing_runner_edge.py:150-163``, 2026-12-15); no
  ``10**400`` int case exists in that file (grep, 2026-12-15). Dated
  sources read 2026-12-15: ``superleader/landing_runner.py:314-340``,
  ``tests/test_landing_runner_edge.py:150-163``,
  ``superleader/status.py:88-93``, ``superleader/fleet_data.py:83-90``.
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and ``tests/test_landing_runner_edge.py``
  pass; (3) revert ``superleader/landing_runner.py`` so the branch stays
  test-only and the ``xfail(strict=True)`` marks keep the suite green;
  (4) checker sub-agent runs the full suite.
- DONE-10/10: anchor tests pass now (neighbouring contract); 4 huge-int
  pins fail red now for ``OverflowError`` and pass green with the patch;
  full suite green; ``git status`` shows only this file added by this row
  (pre-existing harness ``opencode.json`` change excepted, never staged);
  ranked recipe below with a named winner; at least 5 dated source lines
  above.

READY-PATCH (apply to ``superleader/landing_runner.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/landing_runner.py
    +++ b/superleader/landing_runner.py
    @@ _coerce_timeout, landing_runner.py:322-332
         if isinstance(value, (int, float)):
             result = float(value)
    +        # float(10**400) raises OverflowError; a huge int is not a
    +        # usable finite timeout, so fall back to None (the default).
    +    except OverflowError:
    +        return None
         elif isinstance(value, str) and value.strip():
             try:
                 result = float(value.strip())
    -        except ValueError:
    +        except (ValueError, OverflowError):
                 return None

    (i.e. change ``result = float(value)`` line to be wrapped:
         if isinstance(value, (int, float)):
             try:
                 result = float(value)
             except OverflowError:
                 return None
     and widen the str branch's except to ``(ValueError, OverflowError)``.)

Ranked recipe (deciding numbers from the pins above):
1. WINNER - treat a huge int as unusable (``None``) in ``_coerce_timeout``
   (patch above): consistent with the docstring rule that non-finite
   values are rejected (``landing_runner.py:314-318``, 2026-12-15) and
   with the siblings ``status._coerce_time`` (2026-12-15) and
   ``fleet_data._coerce_now`` (2026-12-15), which both return None on
   ``OverflowError``. One try/except token, no caller changes: ``_parse_call``
   already substitutes ``_DEFAULT_TIMEOUT`` for None.
2. Saturate to ``+inf`` then reject via ``isfinite`` - rejected: the
   int branch has no isfinite check today (``landing_runner.py:325-326``,
   2026-12-15); adding saturation plus a second check duplicates work the
   one-token ``except OverflowError -> None`` already does, and inf is
   already rejected one line later for floats.
3. Reject huge ints at entry with TypeError/ValueError - rejected: a
   timeout can arrive from board data / a hostile value, not only our
   caller, and the module's rule is "fall back to the default, never
   crash" (``landing_runner.py:316-318``, 2026-12-15); raising would move
   the crash to every caller.

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - 4 failed (each ``OverflowError: int too large to convert
to float`` at ``superleader/landing_runner.py:325``), 1 passed (anchor).
With the READY-PATCH temporarily applied: this file 5 passed under
``--runxfail``, and ``tests/test_landing_runner.py`` +
``tests/test_landing_runner_edge.py`` + this file green; patch then
reverted (``git checkout -- superleader/landing_runner.py``), leaving this
file only. Normal mode on the shipped branch: this file 1 passed, 4
xfailed. Full-suite CHECK result is stated on the row note / commit with
the checker sub-agent's own ``pytest -q`` run (2026-12-15); this file
contributes 1 passed + 4 xfailed of those totals - arithmetic, not a
re-measured baseline.
"""

import math

import pytest

from superleader import landing_runner


def test_anchor_neighbouring_contract_still_holds():
    """Anchor (passes now): neighbouring _coerce_timeout contract the
    patch keeps. Non-finite/bool/None/bogus become None; finite values
    (including ints and numeric strings) are preserved; and float() of a
    huge int raises OverflowError in stdlib (the gap below)."""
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
    assert landing_runner._coerce_timeout(2) == 2.0
    assert landing_runner._coerce_timeout(0) == 0
    with pytest.raises(OverflowError):
        float(10**400)  # the gap: _coerce_timeout lets this escape today


@pytest.mark.xfail(strict=True, reason="READY-PATCH: landing_runner.py _coerce_timeout OverflowError")
def test_huge_int_timeout_returns_none():
    """FOUND BUG: ``_coerce_timeout(10**400)`` crashes with OverflowError.

    A huge int is not a usable finite timeout, so like nan/inf it must
    become None and let ``_parse_call`` substitute the default timeout.
    """
    assert landing_runner._coerce_timeout(10**400) is None


@pytest.mark.xfail(strict=True, reason="READY-PATCH: landing_runner.py _coerce_timeout OverflowError")
def test_negative_huge_int_timeout_returns_none():
    """FOUND BUG: ``_coerce_timeout(-10**400)`` crashes the same way."""
    assert landing_runner._coerce_timeout(-10**400) is None


@pytest.mark.xfail(strict=True, reason="READY-PATCH: landing_runner.py _coerce_timeout OverflowError")
def test_parse_call_with_huge_int_timeout_uses_default(tmp_path):
    """FOUND BUG: ``_parse_call`` inherits the crash through ``_coerce_timeout``."""
    _path, timeout, _argv, _env = landing_runner._parse_call(
        (str(tmp_path),), {"timeout": 10**400})
    assert timeout == landing_runner._DEFAULT_TIMEOUT


@pytest.mark.xfail(strict=True, reason="READY-PATCH: landing_runner.py _coerce_timeout OverflowError")
def test_run_tests_with_huge_int_timeout_does_not_crash(tmp_path):
    """FOUND BUG: ``run_tests(timeout=10**400)`` must not raise."""
    import sys as _sys

    def _trivial():
        return [_sys.executable, "-c", "print('ok')"]

    result = landing_runner.run_tests(
        tmp_path, timeout=10**400, command=_trivial())
    assert result.passed is True
"""
