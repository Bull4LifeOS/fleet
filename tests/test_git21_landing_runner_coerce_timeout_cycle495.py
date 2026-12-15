"""Huge-int timeouts must fall back, not crash, in ``superleader.landing_runner``.

Row t_261215053259dfb1da (SL-GOAL study git21, fill18 cycle495). Test-only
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
- BEST: reuse-after-audit, gap only. ``landing_runner._coerce_timeout``
  promises "a finite float timeout, or None" (landing_runner.py:311-340,
  read 2026-12-15) and its docstring names ``OverflowError`` among the
  reasons subprocess would crash (landing_runner.py:313-318, 2026-12-15);
  ``_parse_call`` (landing_runner.py:374-438, 2026-12-15) funnels every
  timeout (keyword and positional) through it, and a ``None`` result falls
  back to ``_DEFAULT_TIMEOUT`` (300.0, landing_runner.py:42, 2026-12-15).
  Siblings already guard the same cast:
  ``fleet_data._coerce_now`` (fleet_data.py:78-95, 2026-12-15) catches
  ``(TypeError, ValueError, OverflowError)`` for the int/float branch;
  ``effort_scale._cap_value`` (effort_scale.py:58-70, 2026-12-15) catches
  ``(TypeError, ValueError)`` and the inf-cap study pins the missing
  ``OverflowError`` there. Gap: the int/float branch of
  ``_coerce_timeout`` does ``result = float(value)`` with no guard
  (landing_runner.py:326, 2026-12-15), so a huge int (``10**400``) raises
  ``OverflowError: int too large to convert to float`` instead of
  returning ``None``; the str branch catches only ``ValueError``
  (landing_runner.py:328-330, 2026-12-15), inconsistent with the
  docstring and with ``_coerce_command``/siblings. Public impact: a row
  whose timeout is a huge int (a damaged board field, a forwarded note,
  or a mis-typed call) crashes ``_parse_call`` and the lander instead of
  using the 300s default - the opposite of the fall-through contract
  pinned for junk at tests/test_landing_runner_edge.py:150-163
  (2026-12-15). Measured live 2026-12-15 in this checkout (stdlib,
  direct calls): ``_coerce_timeout(10**400)`` and
  ``_coerce_timeout(-(10**400))`` both raise
  ``OverflowError: int too large to convert to float``;
  ``_parse_call((), {'timeout': 10**400})`` raises the same;
  ``_parse_call((10**400,), {})`` raises the same. Controls green
  2026-12-15: ``_coerce_timeout(float('inf'))``,
  ``_coerce_timeout(float('nan'))``, ``_coerce_timeout('1e999')`` and
  ``_coerce_timeout('bogus')`` are all ``None``; ``_coerce_timeout(0)``
  is ``0.0`` and ``_coerce_timeout(-1)`` is ``-1.0`` (returned as-is so
  the caller applies the default). Baseline 2026-12-15:
  tests/test_landing_runner.py + tests/test_landing_runner_edge.py
  pass with no huge-int case anywhere in them (grep, 2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and the two landing_runner suites pass;
  (3) revert ``superleader/landing_runner.py`` byte-identical so the
  branch stays test-only and the ``xfail(strict=True)`` marks keep the
  suite green; (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now (finite/junk/boundary behaviour pinned
  by tests/test_landing_runner_edge.py:150-163); the huge-int pins fail
  red now and pass green with the patch; full suite green; committed
  diff is this file only (pre-existing harness ``opencode.json`` change
  excepted, never staged); ranked recipe below with a named winner;
  >= 5 dated source lines above.

READY-PATCH (apply to ``superleader/landing_runner.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/landing_runner.py
    +++ b/superleader/landing_runner.py
    @@ _coerce_timeout, landing_runner.py:324-331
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
    +        except (ValueError, OverflowError, TypeError):
                 return None
         else:
             return None
         return result if math.isfinite(result) else None

Ranked recipe (deciding numbers from the measurements above):
1. WINNER - guard the int/float cast at its own site, returning None on
   ``OverflowError`` (and ``TypeError``/``ValueError``), and widen the str
   branch to the same tuple, matching ``fleet_data._coerce_now``
   (fleet_data.py:78-95, 2026-12-15) and the sibling int-cast guards:
   ``status.py:88-93``, ``zombie`` (per test_git20), ``routing.py:18-22``
   (2026-12-15). None is what makes ``_parse_call`` fall back to
   ``_DEFAULT_TIMEOUT`` (300.0, landing_runner.py:437, 2026-12-15), so a
   huge timeout behaves exactly like the junk case pinned at
   tests/test_landing_runner_edge.py:164-170 (2026-12-15) instead of
   crashing the lander.
2. Saturate huge ints to +/-inf, as ``model_filter.py:86-87`` (2026-12-15)
   does - rejected: ``_coerce_timeout`` promises finite-or-None
   (landing_runner.py:313, 2026-12-15), and an infinite timeout would let a
   lander hang forever on a single row - the same silent-wrong-answer shape
   as today, with the sign flipped.
3. Widen the ``_parse_call`` except around the whole call - rejected:
   ``_parse_call`` has no try/except today (landing_runner.py:374, 2026-12-15);
   adding one would hide other defects (a bad path, a broken command) and
   defeat the fall-through contract the junk pins rely on.
4. Reject huge ints at call ingestion - rejected: ``landing_runner`` has no
   ingestion layer of its own; ``_coerce_timeout`` is the trust boundary
   every caller (``_parse_call`` positional/keyword, and external callers
   per tests/test_landing_runner.py) already funnels through.
"""

import pytest

from superleader import landing_runner

HUGE = 10**400


class _BadFloatInt(int):
    """An int subclass whose __float__ raises, mimicking a broken number."""

    def __float__(self):
        raise OverflowError("boom")


# --- anchors: pass now, must keep passing after the patch -------------------

def test_anchor_finite_and_junk():
    assert landing_runner._coerce_timeout(2.5) == 2.5
    assert landing_runner._coerce_timeout(" 2.5 ") == 2.5
    assert landing_runner._coerce_timeout(b"2") == 2.0
    assert landing_runner._coerce_timeout(float("nan")) is None
    assert landing_runner._coerce_timeout(float("inf")) is None
    assert landing_runner._coerce_timeout(float("-inf")) is None
    assert landing_runner._coerce_timeout("nan") is None
    assert landing_runner._coerce_timeout("inf") is None
    assert landing_runner._coerce_timeout("1e999") is None
    assert landing_runner._coerce_timeout(True) is None
    assert landing_runner._coerce_timeout(None) is None
    assert landing_runner._coerce_timeout("bogus") is None
    assert landing_runner._coerce_timeout(0) == 0.0
    assert landing_runner._coerce_timeout(-1) == -1.0


def test_anchor_parse_call_junk_falls_back():
    path, timeout, _argv, _env = landing_runner._parse_call(
        (None,), {"timeout": "bogus"})
    assert timeout == landing_runner._DEFAULT_TIMEOUT


# --- defects: red now, green with the READY-PATCH ---------------------------

@pytest.mark.xfail(strict=True, reason="huge int overflows _coerce_timeout cast")
def test_coerce_timeout_huge_int_is_none():
    assert landing_runner._coerce_timeout(HUGE) is None
    assert landing_runner._coerce_timeout(-HUGE) is None


@pytest.mark.xfail(strict=True, reason="broken __float__ overflows _coerce_timeout cast")
def test_coerce_timeout_broken_float_int_is_none():
    assert landing_runner._coerce_timeout(_BadFloatInt(5)) is None


@pytest.mark.xfail(strict=True, reason="huge int timeout crashes _parse_call")
def test_parse_call_huge_int_timeout_falls_back():
    path, timeout, _argv, _env = landing_runner._parse_call(
        (), {"timeout": HUGE})
    assert timeout == landing_runner._DEFAULT_TIMEOUT


@pytest.mark.xfail(strict=True, reason="huge int positional crashes _parse_call")
def test_parse_call_huge_int_positional_falls_back():
    path, timeout, _argv, _env = landing_runner._parse_call((HUGE,), {})
    assert timeout == landing_runner._DEFAULT_TIMEOUT
