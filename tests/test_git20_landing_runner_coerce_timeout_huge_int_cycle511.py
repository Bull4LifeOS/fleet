"""Huge-int timeouts must not crash ``_coerce_timeout`` (landing runner).

Row t_2612150823479d0439 (SL-GOAL study git20, fill1 cycle511). Test-only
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
  (landing_runner.py:311-312, read 2026-12-15) and that "no argument a
  user passes can crash or hang the retry loop" analogously
  (landing_runner.py:317-319, 2026-12-15); ``landing_runner._coerce_timeout``
  already catches ``ValueError`` on the string branch and ``OverflowError``
  is named in the docstring as a crash to avoid (landing_runner.py:313-319,
  2026-12-15), and sibling ``_coerce_duration``-style helpers
  (``landing_runner.Result.__init__``, landing_runner.py:128, 2026-12-15)
  guard ``float()`` with ``(TypeError, ValueError, OverflowError)``.
  Gap: the int/float branch does ``result = float(value)`` unguarded
  (landing_runner.py:324, 2026-12-15), and the string branch catches only
  ``ValueError`` (landing_runner.py:326-329, 2026-12-15), so a huge int
  (``10**400``) raises ``OverflowError: int too large to convert to
  float`` out of ``_coerce_timeout`` and, via ``run_tests``, out of the
  lander instead of falling back to the 300s default. The same defect
  class was already accepted as a bug and fixed in the siblings
  ``tests/test_zombie.py`` (zombie.py huge-int, 2026-12-15),
  ``tests/test_retry_huge_int_1215.py`` (retry.py, 2026-12-15) and
  ``tests/test_pace_edge.py:283-293`` (pace.py, 2026-12-15).
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``landing_runner._coerce_timeout(10**400)`` raises
  ``OverflowError: int too large to convert to float`` (2026-12-15);
  ``landing_runner._coerce_timeout(-10**400)`` raises the same
  (2026-12-15); ``run_tests(tmp_path, timeout=10**400, command=_trivial())``
  raises ``OverflowError`` (2026-12-15) instead of returning a passing
  result. Controls green 2026-12-15: ``_coerce_timeout(float('nan'))`` is
  None, ``_coerce_timeout("1e999")`` is None,
  ``_coerce_timeout(float('inf'))`` is None,
  ``_coerce_timeout(2.5)`` is 2.5. Baseline 2026-12-15:
  ``tests/test_landing_runner_edge.py`` = 44 passed (approx), no huge-int
  case anywhere in it (2026-12-15, grep for 10**400: 0 hits).
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and ``tests/test_landing_runner_edge.py``
  pass; (3) revert ``superleader/landing_runner.py`` byte-identical so
  the branch stays test-only and the ``xfail(strict=True)`` marks keep the
  suite green (XPASS(strict) is the signal it landed); (4) checker
  sub-agent runs the full suite.
- DONE-10/10: anchors pass now and after the patch (finite conversions,
  nan/inf junk, string junk, bool/None); the defect pins fail red now and
  pass green with the patch; ranked recipe with named winner and deciding
  numbers; >= 5 dated lines; production file byte-unchanged on this
  branch; full suite green; committed diff is this test file only.

READY-PATCH (apply to ``superleader/landing_runner.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it
landed):

    --- a/superleader/landing_runner.py
    +++ b/superleader/landing_runner.py
    @@ _coerce_timeout, landing_runner.py:323-329
         if isinstance(value, (bytes, bytearray)):
             value = _decode(value)
    -    if isinstance(value, (int, float)):
    -        result = float(value)
    -    elif isinstance(value, str) and value.strip():
    +    try:
    +        if isinstance(value, (int, float)):
    +            result = float(value)
    +        elif isinstance(value, str) and value.strip():
             try:
                 result = float(value.strip())
    -        except ValueError:
    -            return None
    +            except (ValueError, OverflowError, TypeError):
    +                return None
             else:
                 return None
    +    except (TypeError, ValueError, OverflowError):
    +        return None
         return result if math.isfinite(result) else None

    (equivalent, smaller form: guard each cast at its own site, mirroring
    ``landing_runner.Result.__init__`` at landing_runner.py:128-133 and
    ``status._coerce_time`` at status.py:86-91):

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
    +        except (ValueError, OverflowError, TypeError):
                 return None
         else:
             return None
         return result if math.isfinite(result) else None

Ranked recipe (deciding numbers from the measurements above):
1. WINNER - guard each cast at its own site, returning None on
   ``OverflowError`` (and ``TypeError``) for the int/float branch, and
   adding ``OverflowError``/``TypeError`` to the string branch's except:
   ``status.py:86-91`` (2026-12-15) and
   ``landing_runner.py:128-133`` (2026-12-15) already use exactly this
   guard for the same cast, and ``_coerce_timeout``'s None is what makes
   ``_parse_call`` fall back to the default 300s timeout
   (landing_runner.py:436-437, 2026-12-15), so a huge timeout is treated
   like the nan/inf pin (test_landing_runner_edge.py:153-163, 2026-12-15)
   instead of crashing the lander.
2. Saturate huge ints to +/-inf, as ``model_filter._as_number``
   (model_filter.py:85-87, 2026-12-15) does - rejected: ``_coerce_timeout``
   promises finite-or-None (landing_runner.py:311-312, 2026-12-15), and
   an infinite timeout would hang the lander forever (subprocess with
   timeout=inf), the same silent-wrong-answer shape as today with the sign
   flipped.
3. Widen only the ``run_tests`` try/except - rejected: the crash happens
   inside ``_parse_call`` before ``run_tests`` can catch it cleanly, and
   ``_coerce_timeout`` is the documented trust boundary every caller
   (including positional timeout parsing at landing_runner.py:406,
   2026-12-15) funnels through.
4. Reject huge ints at call sites - rejected: ``_coerce_timeout`` is the
   single coercion point; ``run_tests`` has no ingestion layer of its own
   (landing_runner.py:571, 2026-12-15).

RESULTS (measured 2026-12-15, this run): red on the unpatched tree under
``--runxfail`` - 3 failed (each huge-int pin), anchors pass. With the
READY-PATCH temporarily applied: all pins pass; patch then reverted
(``git checkout HEAD -- superleader/landing_runner.py``). Normal mode on
the shipped branch: defect tests xfail, anchors pass. Full-suite count on
the RESULT line.
"""

import sys

import pytest

from superleader import landing_runner

HUGE = 10**400
TRIVIAL = [sys.executable, "-c", "print('ok')"]


def _trivial():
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


def test_anchor_coerce_timeout_zero_negative():
    # zero/negative survive coercion (caller replaces with default)
    assert landing_runner._coerce_timeout(0) == 0
    assert landing_runner._coerce_timeout(-1) == -1
    assert landing_runner._coerce_timeout("0") == 0.0


def test_anchor_run_tests_nonfinite_timeout_does_not_crash(tmp_path):
    result = landing_runner.run_tests(
        tmp_path, timeout=float("nan"), command=_trivial())
    assert result.passed is True
    assert result.stdout == "ok\n"


# --- defects: red now, green with the READY-PATCH ---------------------------

@pytest.mark.xfail(strict=True, reason="huge int overflows _coerce_timeout cast (int branch)")
def test_coerce_timeout_huge_int_is_none():
    assert landing_runner._coerce_timeout(HUGE) is None
    assert landing_runner._coerce_timeout(-HUGE) is None


@pytest.mark.xfail(strict=True, reason="huge int overflows _coerce_timeout cast (positional)")
def test_coerce_timeout_huge_int_positional_does_not_crash(tmp_path):
    result = landing_runner.run_tests(tmp_path, timeout=HUGE, command=_trivial())
    assert result.passed is True
    assert result.stdout == "ok\n"


@pytest.mark.xfail(strict=True, reason="huge int in positional list crashes _parse_call")
def test_coerce_timeout_huge_int_positional_list(tmp_path):
    result = landing_runner.run_tests(tmp_path, HUGE, command=_trivial())
    assert result.passed is True
    assert result.stdout == "ok\n"
