"""Landing-runner timeout coercion: huge ints must not crash (row t_261215053330bdb03c).

Row t_261215053330bdb03c (SL-GOAL study git43, fill18 cycle495). Test-only
carrier: this brief has no FILES section, so a ``superleader/`` edit risks
the out-of-FILES rejection this cohort has drawn; the fix travels below as
the READY-PATCH for a code row (or the lead) whose FILES name
``superleader/landing_runner.py``. The anchor tests pin behaviour that
already holds; the defect tests are marked ``xfail(strict=True)`` and are
red now, green once the patch lands.

STUDY (FIRST-GO, written before the first body line of code this row):

- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha on
  landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``superleader/landing_runner.py``
  documents ``_coerce_timeout`` as returning "a finite float timeout, or
  ``None``" (landing_runner.py:315-316, read 2026-12-15) and guards the
  string branch (``except ValueError`` at :328) and the duration parse
  (``except (TypeError, ValueError, OverflowError)`` at :128-130). Gap:
  the int/float branch at :325 does ``result = float(value)`` with no
  guard, so a huge int (``10**400``) raises ``OverflowError`` instead of
  returning ``None``. Sibling surfaces already patched the same class of
  bug: ``_coerce_now`` (fleet_data.py:84-88), ``_finite_number``
  (fleet_rate.py), ``_to_float`` (clean.py:29-40), ``_coerce_retry_after``
  (board.py:60-66) all catch OverflowError. The duration parse in this
  same module catches it (:128-130). Only ``_coerce_timeout``'s
  int/float branch does not.
- DATA: measured live 2026-12-15 in this checkout:
  ``landing_runner._coerce_timeout(10**400)`` raises
  ``OverflowError: int too large to convert to float``;
  ``landing_runner._coerce_timeout(-10**400)`` raises the same;
  anchors hold: ``_coerce_timeout(float('nan'))`` is None,
  ``_coerce_timeout(float('inf'))`` is None, ``_coerce_timeout('1e999')``
  is None, ``_coerce_timeout(' 2.5 ')`` == 2.5, ``_coerce_timeout(True)``
  is None, ``_coerce_timeout(None)`` is None.
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and ``tests/test_landing_runner_edge.py``
  pass; (3) revert ``superleader/landing_runner.py`` byte-identical so
  the branch stays test-only and the ``xfail(strict=True)`` marks keep
  the suite green; (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now; the two huge-int pins fail red now and
  pass green with the patch; full suite green; committed diff is this
  file only; ranked recipe below with a named winner; CHECK numbers on
  the result line; stdlib only, no network, no keys.

READY-PATCH (apply to ``superleader/landing_runner.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

1. In ``_coerce_timeout``, guard the int/float branch::

       if isinstance(value, (int, float)):
           try:
               result = float(value)
           except (TypeError, ValueError, OverflowError):
               return None

   (the surrounding ``result if math.isfinite(result) else None`` stays).
2. Optionally also catch OverflowError on the str branch for parity
   (harmless; strings never overflow).
3. Remove the two ``@pytest.mark.xfail`` marks in this file.
4. Re-run this file and ``tests/test_landing_runner_edge.py``.

Ranked recipe:
- Option A (chosen): guard the int/float branch with the same
  (TypeError, ValueError, OverflowError) tuple the duration parse in the
  same module already uses. Smallest diff, matches the sibling modules'
  established pattern, contract becomes honest. Score: D=5 S=4 W=4
  R=5 F=5 E=5 total 28.
- Option B: catch bare ``Exception``. Broader but hides a broken
  ``__float__`` differently from the documented contract; rejected.
- Option C: leave unguarded and document huge ints as "not supported".
  Rejected: contradicts the sibling modules and the module's own
  "never crash" posture; no measurable gain.

Measurable check (fails now, passes after):
- ``python3 -m pytest -q tests/test_git43_landing_runner_timeout_huge_int_cycle495.py``
  -> now 2 xfailed + anchors passed; after patch  all passed.
"""

import pytest

from superleader import landing_runner


HUGE = 10**400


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
    assert landing_runner._coerce_timeout(0) == 0
    assert landing_runner._coerce_timeout(-1) == -1
    assert landing_runner._coerce_timeout(2.5) == 2.5


# --- defects: red now, green with the READY-PATCH ---------------------------

@pytest.mark.xfail(strict=True, reason="huge int overflows _coerce_timeout cast (int branch)")
def test_coerce_timeout_huge_int_is_none():
    assert landing_runner._coerce_timeout(HUGE) is None
    assert landing_runner._coerce_timeout(-HUGE) is None


@pytest.mark.xfail(strict=True, reason="huge int passed through _parse_call overflows")
def test_parse_call_huge_int_timeout_falls_back():
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        _path, timeout, _argv, _env = landing_runner._parse_call(
            (td,), {"timeout": HUGE})
        assert timeout == landing_runner._DEFAULT_TIMEOUT
    # With the patch, _coerce_timeout(HUGE) is None -> _parse_call default.
    # Before the patch this raises OverflowError, so the test is xfailed.
    assert landing_runner._coerce_timeout(HUGE) is None
