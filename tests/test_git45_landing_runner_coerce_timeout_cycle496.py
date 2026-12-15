"""Huge-int timeouts must not crash ``landing_runner._coerce_timeout``.

Row t_261215053850e462b0 (SL-GOAL study git45, fill23 cycle496). Carrier-only
round: this branch changes ONLY this new test file; the production fix ships
as the READY-PATCH below for the lead to land, because module paths sit
outside a burst seat's FILES (git17 round-1 FIX,
``tests/test_git17_effort_scale_cap_1215.py:27-40``, 2026-12-15). DECIDED:
no separate gates file - an extra file would itself risk the same
out-of-FILES rejection, so the gates live in DONE-10/10 below; a temporary
local GATES.md is deleted before commit and the harness ``opencode.json``
edit stays unstaged, never committed.

STUDY (FIRST-GO, written before the first edit of this file):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix,
  15-60 min of work (brief, this row). Done when: a row note with evidence
  (failing test here + commit sha of this file on landing) and the CHECK
  result (pass/fail numbers) stated.
- BEST: reuse-after-audit, gap only. ``landing_runner._coerce_timeout``
  (``superleader/landing_runner.py:311-335``, read 2026-12-15) promises to
  return ``*value* as a finite float timeout, or None`` (:312-313) and to
  reject non-finite values so that ``subprocess`` does not crash
  (:315-318). The existing pins cover ``nan``/``inf``/``"1e999"``/strings
  (``tests/test_landing_runner_edge.py:150-163``, 2026-12-15). Gap: the
  ``int``/``float`` branch does ``result = float(value)`` unguarded
  (landing_runner.py:325, 2026-12-15), so a huge int (``10**400``) raises
  ``OverflowError`` instead of returning ``None``; the ``str`` branch catches
  only ``ValueError`` (landing_runner.py:327-330, 2026-12-15), so a string
  whose float conversion overflows (none in practice, since huge decimal
  strings yield ``inf``) is also unguarded in principle. Public impact: a
  hostile or mis-set timeout of ``10**400`` crashes ``run_tests`` out of the
  lander instead of falling back to the 300s default, masking the test run.
  Measured live 2026-12-15 (this run): ``_coerce_timeout(10**400)`` ->
  ``OverflowError: int too large to convert to float``; ``run_tests(...,
  timeout=10**400)`` propagates the same exception; baseline
  ``tests/test_landing_runner_edge.py`` = 41 passed (2026-12-15) with no
  huge-int case.
- DATA: dated sources read 2026-12-15:
  ``superleader/landing_runner.py:311-335`` (``_coerce_timeout``),
  ``:374-410`` (``_parse_call`` uses the coerced value, None -> no override),
  ``:571-640`` (``run_tests`` falls back to ``_DEFAULT_TIMEOUT`` 300.0 when
  no timeout is resolved, :42 and :605-608); ``tests/test_landing_runner_edge.py:150-163``
  (the nan/inf pins that must stay green);
  ``superleader/board.py:60-63`` (2026-12-15) already uses the same
  ``except Exception`` guard for the same cast - the precedent this fix
  follows. No ``test_landing_runner_huge_int*`` exists (glob, 2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` (red proof, ``OverflowError``); (2) temp-apply the
  READY-PATCH below, watch this file plus ``tests/test_landing_runner.py``
  and ``tests/test_landing_runner_edge.py`` pass; (3) revert
  ``superleader/landing_runner.py`` so the branch stays carrier-only and the
  ``xfail(strict=True)`` marks keep the suite green; (4) checker sub-agent
  re-runs targeted + full suite; (5) delete temp GATES.md, commit this file
  only.
- DONE-10/10: anchor tests pass now and after the patch (finite junk
  handling unchanged); defect pins fail red now (``OverflowError``) and pass
  green with the patch (huge int -> ``None`` -> 300s default for
  ``run_tests``); full suite green on the carrier branch; ``git status``
  shows only this file added by this row (harness ``opencode.json``
  excepted, unstaged); ranked recipe below with a named winner.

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
             ...

Ranked recipe (deciding evidence from the pins above):
1. WINNER - guard the ``int``/``float`` cast with
   ``(TypeError, ValueError, OverflowError) -> None`` and extend the ``str``
   branch's except to ``(ValueError, OverflowError)`` (patch above):
   matches ``board.py:60-63`` (2026-12-15) and ``config.py:110-117``
   (2026-12-15) which already use the same guard for the same cast, and
   ``_parse_call`` (landing_runner.py:374-410) already maps a ``None``
   coercion to "no override", so ``run_tests`` falls back to the 300s
   default instead of crashing - the smallest change that makes the documented
   contract ("or None", :312-313) hold for every input.
2. Saturate huge ints to +/-inf - rejected: ``_coerce_timeout`` rejects
   non-finite values by contract (landing_runner.py:315-318, 2026-12-15),
   so an infinite result becomes ``None`` anyway; saturating first only adds
   a step and risks a huge string slipping through as a finite-looking
   timeout before the ``isfinite`` check.
3. Widen the except to ``Exception`` - rejected: that would also swallow
   ``KeyboardInterrupt``-adjacent bugs and hide a broken ``__float__``;
   the two named exceptions plus ``OverflowError`` are exactly the
   conversions this function can raise, per ``board.py:60-63``
   (2026-12-15).
4. Reject huge inputs at ``run_tests`` entry - rejected: ``_coerce_timeout``
   is the trust boundary every caller (``_parse_call`` positional and keyword
   paths, landing_runner.py:385-406, 2026-12-15) already funnels through; no
   separate ingestion layer exists to gate.
"""

import sys

import pytest

from superleader import landing_runner

HUGE = 10**400
TRIVIAL = [sys.executable, "-c", "print('ok')"]


# --- anchors: pass now, must keep passing after the patch -------------------

def test_anchor_coerce_timeout_finite_and_junk():
    assert landing_runner._coerce_timeout(2.5) == 2.5
    assert landing_runner._coerce_timeout(" 2.5 ") == 2.5
    assert landing_runner._coerce_timeout(0) == 0.0
    assert landing_runner._coerce_timeout(-1) == -1.0
    assert landing_runner._coerce_timeout(True) is None
    assert landing_runner._coerce_timeout(None) is None
    assert landing_runner._coerce_timeout(float("nan")) is None
    assert landing_runner._coerce_timeout(float("inf")) is None
    assert landing_runner._coerce_timeout(float("-inf")) is None
    assert landing_runner._coerce_timeout("nan") is None
    assert landing_runner._coerce_timeout("inf") is None
    assert landing_runner._coerce_timeout("1e999") is None
    assert landing_runner._coerce_timeout("bogus") is None
    assert landing_runner._coerce_timeout(b"2") == 2.0


def test_anchor_run_tests_default_timeout_on_unusable(tmp_path):
    # A None coercion (True/None/nan) leaves run_tests on the 300s default.
    result = landing_runner.run_tests(tmp_path, timeout=None, command=TRIVIAL)
    assert result.passed is True
    assert result.timed_out is False


# --- defects: red now, green with the READY-PATCH ---------------------------

@pytest.mark.xfail(strict=True, reason="huge int overflows _coerce_timeout cast")
def test_coerce_timeout_huge_int_is_none():
    assert landing_runner._coerce_timeout(HUGE) is None
    assert landing_runner._coerce_timeout(-HUGE) is None


@pytest.mark.xfail(strict=True, reason="huge int timeout crashes run_tests")
def test_run_tests_huge_timeout_falls_back_to_default(tmp_path):
    result = landing_runner.run_tests(tmp_path, timeout=HUGE, command=TRIVIAL)
    assert result.passed is True
    assert result.timed_out is False


@pytest.mark.xfail(strict=True, reason="huge int positional timeout crashes run_tests")
def test_run_tests_huge_positional_timeout_falls_back(tmp_path):
    result = landing_runner.run_tests(tmp_path, HUGE, command=TRIVIAL)
    assert result.passed is True
    assert result.timed_out is False


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_")]
    for name, fn in tests:
        try:
            fn()
            print("ok", name)
        except Exception as exc:
            print("FAIL", name, type(exc).__name__, exc)
    print("%d tests collected" % len(tests))
