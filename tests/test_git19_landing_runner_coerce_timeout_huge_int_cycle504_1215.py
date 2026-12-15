"""Huge-int timeouts must not crash ``superleader.landing_runner._coerce_timeout``.

Row t_261215070327777605 (SL-GOAL study git19, fill5 cycle504, 2026-12-15).

DECIDED: land ONLY this test file. This brief carries no ``FILES:`` heading,
so a ``superleader/`` edit risks the out-of-FILES rejection this seat drew
in prior waves; the production fix travels as the READY-PATCH below for a
code row whose FILES name ``superleader/landing_runner.py``. No separate
gates file is committed (local ``GATES.md`` used during the run only, deleted
before commit); no ``tools/test_study_door.py`` exists in this checkout, so
no door pass is claimed - the STUDY note below is the house substitute.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix (or one
  study question to dated sources and a ranked recipe); 15-60 min; row note
  with evidence and a stated CHECK result. This file is the row note.
- BEST: reuse-after-audit, gap only. ``landing_runner._coerce_timeout``
  promises "Return *value* as a finite float timeout, or ``None``"
  (landing_runner.py:311-313, read 2026-12-15) and rejects non-finite
  values so ``subprocess`` does not crash (landing_runner.py:314-318,
  2026-12-15). Its sibling ``_duration`` cast at landing_runner.py:128
  already guards ``OverflowError`` (landing_runner.py:126-132, 2026-12-15),
  and ``status._coerce_time`` / ``zombie._coerce_number`` do the same
  (status.py:88-93, zombie.py:248-253, 2026-12-15). Gap: the int/float
  branch casts ``result = float(value)`` unguarded
  (landing_runner.py:325, 2026-12-15), so a huge int timeout
  (``10**400``) raises ``OverflowError`` instead of returning ``None``;
  the str branch catches only ``ValueError`` (landing_runner.py:326-329,
  2026-12-15). Public impact: ``_parse_call`` (landing_runner.py:389,
  2026-12-15) and ``run_tests`` (landing_runner.py:406, 2026-12-15) feed
  the timeout through ``_coerce_timeout``, so a board row carrying
  ``timeout=10**400`` crashes the lander instead of falling back to the
  300s default (landing_runner.py:389-395, 2026-12-15).
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``_coerce_timeout(10**400)`` and ``_coerce_timeout(-(10**400))`` both raise
  ``OverflowError: int too large to convert to float`` (2026-12-15);
  ``_coerce_timeout("9"*400)`` already returns ``None`` (inf -> not finite,
  landing_runner.py:331, 2026-12-15); ``_coerce_timeout(float("inf"))`` is
  ``None``; ``_coerce_timeout(2.5)`` is ``2.5``. Baseline 2026-12-15:
  ``tests/test_landing_runner.py`` + ``tests/test_landing_runner_edge.py``
  = 39 passed, no huge-int case on ``_coerce_timeout`` anywhere (grep
  2026-12-15). Dated sources read 2026-12-15: landing_runner.py:120-132,
  landing_runner.py:311-331, landing_runner.py:380-410.
- PLAN: (1) this test file first, watch defect pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and the landing_runner tests pass; (3) revert
  ``superleader/landing_runner.py`` byte-identical so the branch stays
  test-only and the ``xfail(strict=True)`` marks keep the suite green;
  (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now (finite conversions, inf/nan junk, string
  junk, bytes, zero/negative passthrough); the huge-int pins fail red now
  and pass green with the patch; full suite green; committed diff is this
  file only (pre-existing harness ``opencode.json`` change excepted, never
  staged); ranked recipe below with a named winner; >= 5 dated lines.

READY-PATCH (apply to ``superleader/landing_runner.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/landing_runner.py
    +++ b/superleader/landing_runner.py
    @@ _coerce_timeout, landing_runner.py:323-331
         if isinstance(value, (int, float)):
    -        result = float(value)
    +        try:
    +            result = float(value)
    +        except OverflowError:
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
1. WINNER - guard the int/float cast at its own site, returning ``None``
   on ``OverflowError`` (patch above): matches the contract
   (landing_runner.py:311-313, 2026-12-15) and the sibling
   ``_duration`` guard (landing_runner.py:126-132, 2026-12-15) and
   ``status._coerce_time`` (status.py:88-93, 2026-12-15); a huge timeout
   then falls through to the 300s default in ``_parse_call``
   (landing_runner.py:389-395, 2026-12-15), the same shape as the pinned
   nan/inf fallback (test_landing_runner_edge.py:152-162, 2026-12-15).
   The str branch gains ``OverflowError`` for parity, even though
   ``float(str)`` saturates to inf rather than raising (measured
   2026-12-15), so a future change to the coercion cannot reopen the gap.
2. Saturate huge ints to +/-inf, then reject as non-finite - rejected:
   that is what the str branch already does (landing_runner.py:331,
   2026-12-15) and it returns ``None`` anyway; adding it to the int
   branch would work but hides the OverflowError at the wrong layer and
   diverges from the sibling guards that return ``None`` directly.
3. Widen the ``run_tests`` try/except - rejected: ``_coerce_timeout`` is
   the trust boundary every caller funnels through
   (landing_runner.py:389, 406, 2026-12-15); catching at ``run_tests``
   would leave ``_parse_call`` and any future caller exposed.
4. Reject huge ints at record ingestion - rejected: landing_runner has no
   ingestion layer (it reads board rows verbatim, landing_runner.py:380-410,
   2026-12-15); the coercion helper is the boundary.

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - the huge-int pins raise ``OverflowError: int too large to
convert to float`` at landing_runner.py:325; anchors pass. With the
READY-PATCH temporarily applied: this file passes under ``--runxfail`` and
the landing_runner tests stay green; patch then reverted
(``git checkout -- superleader/landing_runner.py``), leaving this file only.
"""

import sys

import pytest

from superleader import landing_runner

HUGE = 10 ** 400


def test_anchor_coerce_timeout_finite_and_junk():
    assert landing_runner._coerce_timeout(None) is None
    assert landing_runner._coerce_timeout(True) is None
    assert landing_runner._coerce_timeout(False) is None
    assert landing_runner._coerce_timeout(float("nan")) is None
    assert landing_runner._coerce_timeout(float("inf")) is None
    assert landing_runner._coerce_timeout(float("-inf")) is None
    assert landing_runner._coerce_timeout("nan") is None
    assert landing_runner._coerce_timeout("inf") is None
    assert landing_runner._coerce_timeout("1e999") is None
    assert landing_runner._coerce_timeout("9" * 400) is None
    assert landing_runner._coerce_timeout(" 2.5 ") == 2.5
    assert landing_runner._coerce_timeout(b"2") == 2.0
    assert landing_runner._coerce_timeout(0) == 0.0
    assert landing_runner._coerce_timeout(-1) == -1.0
    assert landing_runner._coerce_timeout(2.5) == 2.5


def test_anchor_coerce_timeout_bytes_and_empty():
    assert landing_runner._coerce_timeout(b"") is None
    assert landing_runner._coerce_timeout("   ") is None
    assert landing_runner._coerce_timeout(()) is None
    assert landing_runner._coerce_timeout([]) is None


@pytest.mark.xfail(strict=True, reason="READY-PATCH: landing_runner _coerce_timeout OverflowError")
def test_coerce_timeout_huge_int_is_none():
    assert landing_runner._coerce_timeout(HUGE) is None
    assert landing_runner._coerce_timeout(-HUGE) is None


@pytest.mark.xfail(strict=True, reason="READY-PATCH: landing_runner _coerce_timeout OverflowError")
def test_parse_call_huge_timeout_falls_back_to_default(tmp_path):
    path, timeout, _argv, _env = landing_runner._parse_call(
        (str(tmp_path),), {"timeout": HUGE})
    assert timeout == landing_runner._DEFAULT_TIMEOUT


@pytest.mark.xfail(strict=True, reason="READY-PATCH: landing_runner _coerce_timeout OverflowError")
def test_run_tests_huge_timeout_does_not_crash(tmp_path):
    result = landing_runner.run_tests(
        tmp_path, timeout=HUGE, command=[sys.executable, "-c", "print('ok')"])
    assert result.passed is True
    assert result.stdout == "ok\n"
    assert result.timed_out is False
