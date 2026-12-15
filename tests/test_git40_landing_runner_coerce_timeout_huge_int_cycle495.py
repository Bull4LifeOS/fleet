"""Huge-int timeouts must not crash ``landing_runner`` helpers.

Row t_261215053326f45912 (SL-GOAL study git40, fill18 cycle495). Test-only
carrier, same landed shape as ``tests/test_git20_zombie_huge_int_cycle509.py``
(2026-12-15): this brief has no FILES section, so a ``superleader/`` edit
risks the out-of-FILES rejection that seat drew last cycle - the fix rides
here as the READY-PATCH below for the lead to land. DECIDED: no separate
gates or study file is committed; ``tools/test_study_door.py`` does not
exist in this checkout (2026-12-15, ``tools/`` holds only
``study_freshness_check.py``), so no door pass is claimed - the STUDY note
below is the house substitute.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``superleader/landing_runner.py``
  promises ``_coerce_timeout`` returns "a finite float timeout, or None"
  (landing_runner.py:311-335, read 2026-12-15) and documents that
  non-finite values (nan/inf, including strings like ``"1e999"``) are
  rejected so ``subprocess`` does not crash (landing_runner.py:313-318,
  2026-12-15); the existing edge tests pin nan/inf/``"1e999"``/bool/None
  (tests/test_landing_runner_edge.py:157-171, 2026-12-15). Gap: the
  ``int``/``float`` branch calls ``float(value)`` unguarded
  (landing_runner.py:324, 2026-12-15), so a huge int (``10**400``) raises
  ``OverflowError`` instead of returning the contract value. The string
  branch already rejects huge digit strings via the finite check
  (landing_runner.py:326-330, 2026-12-15) but only catches ``ValueError``.
  Public impact: ``run_tests(timeout=10**400)`` crashes out of the lander
  instead of falling back to the 300s default, the same silent-wrong-
  answer shape the edge tests were written to prevent.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``_coerce_timeout(10**400)`` raises ``OverflowError: int too large to
  convert to float`` (2026-12-15); ``_coerce_timeout(-10**400)`` raises
  the same (2026-12-15); ``_coerce_timeout(str(HUGE))`` returns None and
  ``_coerce_timeout("9"*400)`` returns None (2026-12-15). Controls green
  2026-12-15: ``_coerce_timeout(float("nan"))`` is None,
  ``_coerce_timeout(float("inf"))`` is None, ``_coerce_timeout("1e999")``
  is None, ``_coerce_timeout(True)`` is None, ``_coerce_timeout(None)``
  is None, ``_coerce_timeout(" 2.5 ")`` is 2.5. Baseline 2026-12-15:
  ``tests/test_landing_runner.py`` + ``tests/test_landing_runner_edge.py``
  pass (2026-12-15); no huge-int case anywhere in them (2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and the landing_runner tests pass;
  (3) revert ``superleader/landing_runner.py`` byte-identical so the
  branch stays test-only and the ``xfail(strict=True)`` marks keep the
  suite green; (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now (finite conversions, nan/inf/1e999 junk,
  bool/None); the huge-int pins fail red now and pass green with the
  patch; full suite green; committed diff is this file only (pre-existing
  harness ``opencode.json`` change excepted, never staged); ranked recipe
  below with a named winner; >= 5 dated lines.

READY-PATCH (apply to ``superleader/landing_runner.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/landing_runner.py
    +++ b/superleader/landing_runner.py
    @@ _coerce_timeout, landing_runner.py:323-331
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
         else:
             return None

Ranked recipe (deciding numbers from the measurements above):
1. WINNER - guard the cast at its own site, returning None on
   ``OverflowError`` (patch above): matches ``_coerce_timeout``'s documented
   contract (landing_runner.py:311-318, 2026-12-15) and the existing
   nan/inf/``"1e999"`` pins (test_landing_runner_edge.py:157-171,
   2026-12-15), so a huge timeout falls back to the 300s default instead
   of crashing the lander.
2. Saturate huge ints to +/-inf - rejected: ``_coerce_timeout`` rejects
   non-finite values (landing_runner.py:313-318, 2026-12-15) and an
   infinite timeout would hang ``subprocess`` forever, the same crash
   shape the edge tests prevent.
3. Widen the except in ``run_tests`` around the whole call - rejected:
   that catch-all would hide other defects (a broken command, a missing
   worktree) and the coercion helper is the trust boundary every caller
   already funnels through (landing_runner.py:374-420, 2026-12-15).
4. Reject huge ints at call sites - rejected: ``_coerce_timeout`` is the
   single choke point for both keyword and positional timeouts
   (landing_runner.py:389, 406, 2026-12-15); duplicating the guard at
   every caller invites drift.
"""

import sys

import pytest

from superleader import landing_runner

HUGE = 10**400


def _trivial():
    """A one-line command that succeeds anywhere, as a list argv."""
    return [sys.executable, "-c", "print('ok')"]


# --- anchors: pass now, must keep passing after the patch -------------------

def test_anchor_coerce_timeout_finite_and_junk():
    assert landing_runner._coerce_timeout(3) == 3.0
    assert landing_runner._coerce_timeout(2.5) == 2.5
    assert landing_runner._coerce_timeout(" 2.5 ") == 2.5
    assert landing_runner._coerce_timeout(b"2") == 2.0
    assert landing_runner._coerce_timeout(True) is None
    assert landing_runner._coerce_timeout(None) is None
    assert landing_runner._coerce_timeout("bogus") is None
    assert landing_runner._coerce_timeout(float("nan")) is None
    assert landing_runner._coerce_timeout(float("inf")) is None
    assert landing_runner._coerce_timeout(float("-inf")) is None
    assert landing_runner._coerce_timeout("nan") is None
    assert landing_runner._coerce_timeout("inf") is None
    assert landing_runner._coerce_timeout("1e999") is None


def test_anchor_coerce_timeout_huge_string_is_none():
    assert landing_runner._coerce_timeout(str(HUGE)) is None
    assert landing_runner._coerce_timeout("9" * 400) is None


# --- defects: red now, green with the READY-PATCH ---------------------------

@pytest.mark.xfail(strict=True, reason="huge int overflows _coerce_timeout cast")
def test_coerce_timeout_huge_int_is_none():
    assert landing_runner._coerce_timeout(HUGE) is None
    assert landing_runner._coerce_timeout(-HUGE) is None


@pytest.mark.xfail(strict=True, reason="huge int timeout crashes run_tests")
def test_run_tests_huge_timeout_does_not_crash(tmp_path):
    result = landing_runner.run_tests(tmp_path, timeout=HUGE, command=_trivial())
    assert result.passed is True
    assert result.stdout.strip() == "ok"
