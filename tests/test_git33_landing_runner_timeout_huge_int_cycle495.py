"""Huge-int timeouts must coerce to None, not crash, in ``superleader.landing_runner``.

Row t_261215053313a70250 (SL-GOAL study git33, fill18 cycle495). Test-only
carrier: this brief has no FILES section, so a ``superleader/`` edit risks the
out-of-FILES rejection; the fix rides here as the READY-PATCH below for the
lead to land. DECIDED: no separate gates or study file is committed (local
``GATES.md`` used during the run only, deleted before commit);
``tools/test_study_door.py`` does not exist in this checkout (2026-12-15,
``tools/`` holds only ``study_freshness_check.py``), so no door pass is
claimed - the STUDY note below is the house substitute.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix. Done
  when: a row note with evidence (failing test here, commit sha of this file
  on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``_coerce_timeout`` promises to return
  "a finite float timeout, or None" (``superleader/landing_runner.py:311-314``,
  read 2026-12-15) and rejects non-finite values, bools and junk so
  ``subprocess`` cannot crash a lander
  (``landing_runner.py:315-335``, 2026-12-15); the sibling ``_coerce_now``
  in ``superleader/fleet_data.py:78-95`` (2026-12-15) catches
  ``OverflowError`` for the same cast, and ``landing_runner._coerce_path``
  (``landing_runner.py:248-270``, 2026-12-15) catches ``(TypeError,
  ValueError)``. Gap: the ``int``/``float`` branch of ``_coerce_timeout``
  casts ``float(value)`` with no guard (``landing_runner.py:325``,
  2026-12-15), so a huge int (``10**400``) raises ``OverflowError``
  instead of returning ``None``; the str branch catches only ``ValueError``
  (``landing_runner.py:326-330``, 2026-12-15). Public impact:
  ``_parse_call`` (``landing_runner.py:376-412``, 2026-12-15) calls
  ``_coerce_timeout`` on every positional/keyword timeout, so a lander
  handed a huge-int timeout crashes out of the run instead of falling back
  to the 300s default (``landing_runner.py:437``, 2026-12-15).
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``_coerce_timeout(10**400)`` -> ``OverflowError: int too large to convert
  to float`` (``landing_runner.py:325``, 2026-12-15); same for
  ``-(10**400)``. ``_coerce_timeout(10**12)`` -> ``1000000000000.0``
  (fits, finite). ``_coerce_timeout(float("nan"))`` -> ``None`` (pinned
  green at ``tests/test_landing_runner_edge.py:153``, 2026-12-15). Baseline
  2026-12-15: ``tests/test_landing_runner.py`` + ``test_landing_runner_edge.py``
  = 52 passed, no huge-int timeout case anywhere in them (grep 2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and the landing_runner suites pass; (3)
  revert ``superleader/landing_runner.py`` so the branch stays test-only
  and the ``xfail(strict=True)`` marks keep the suite green; (4) checker
  sub-agent runs the full suite; freshness on this file.
- DONE-10/10: anchors pass now (finite values, nan/inf, str/bytes, bool,
  None, bogus, zero/negative); defect tests fail red now for
  ``OverflowError`` and pass green with the patch; full suite green;
  committed diff is this file only (pre-existing harness ``opencode.json``
  change excepted, never staged); ranked recipe below with a named winner;
  >= 5 dated lines.

READY-PATCH (apply to ``superleader/landing_runner.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it
landed):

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
1. WINNER - guard the cast in ``_coerce_timeout`` and return ``None`` on
   ``OverflowError`` (patch above): matches the contract "finite float or
   None" (``landing_runner.py:311-314``, 2026-12-15) and the sibling
   ``_coerce_now`` in ``fleet_data.py:78-95`` (2026-12-15) which already
   catches ``OverflowError`` for the same cast; a huge-int timeout then
   falls back to the 300s default (``landing_runner.py:437``, 2026-12-15)
   instead of crashing the lander.
2. Saturate huge ints to +/-inf - rejected: an infinite timeout would never
   fire (``subprocess`` rejects inf), and the function's contract is
   finite-or-None, not saturate; the caller already treats ``None`` as "use
   default", which is the safe reading.
3. Reject huge ints at ``_parse_call`` entry - rejected: ``_parse_call``
   (``landing_runner.py:376-412``, 2026-12-15) delegates coercion to
   ``_coerce_timeout`` for both keyword and positional paths, so the guard
   belongs at that single boundary, not duplicated at the caller.
4. Catch ``Exception`` broadly - rejected: would hide a broken ``__float__``
   or a non-numeric subclass's crash as ``None`` silently; the sibling
   helpers catch the specific conversion errors (``TypeError``, ``ValueError``,
   ``OverflowError``) and nothing more.

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - the defect pins raise ``OverflowError`` at
``superleader/landing_runner.py:325``; anchors pass. With the READY-PATCH
temporarily applied: this file's anchors + defects pass, plus
``tests/test_landing_runner.py`` and ``tests/test_landing_runner_edge.py``.
Patch then reverted (``git checkout -- superleader/landing_runner.py``),
leaving this file only. Normal mode on the shipped branch: anchors pass,
defects xfail; full suite green.
"""

import pytest

from superleader import landing_runner

HUGE = 10**400


# --- anchors: pass now, must keep passing after the patch -------------------

def test_anchor_coerce_timeout_finite_and_boundaries():
    """Anchor (passes now): finite values round-trip; nan/inf/strs coerce."""
    assert landing_runner._coerce_timeout(3) == 3.0
    assert landing_runner._coerce_timeout(10**12) == 1e12
    assert landing_runner._coerce_timeout(float("nan")) is None
    assert landing_runner._coerce_timeout(float("inf")) is None
    assert landing_runner._coerce_timeout(float("-inf")) is None
    assert landing_runner._coerce_timeout(" 2.5 ") == 2.5
    assert landing_runner._coerce_timeout("1e999") is None
    assert landing_runner._coerce_timeout(b"2") == 2.0
    assert landing_runner._coerce_timeout(True) is None
    assert landing_runner._coerce_timeout(None) is None
    assert landing_runner._coerce_timeout("bogus") is None
    assert landing_runner._coerce_timeout(0) == 0.0
    assert landing_runner._coerce_timeout(-1) == -1.0


def test_anchor_parse_call_huge_timeout_falls_back_to_default(tmp_path):
    """Anchor (passes now): a non-numeric timeout already falls back to 300s."""
    _path, timeout, _argv, _env = landing_runner._parse_call(
        (str(tmp_path),), {"timeout": "bogus"})
    assert timeout == landing_runner._DEFAULT_TIMEOUT


# --- defects: red now, green with the READY-PATCH ---------------------------

@pytest.mark.xfail(strict=True, reason="READY-PATCH: landing_runner _coerce_timeout OverflowError")
def test_coerce_timeout_huge_positive_int_is_none():
    assert landing_runner._coerce_timeout(HUGE) is None


@pytest.mark.xfail(strict=True, reason="READY-PATCH: landing_runner _coerce_timeout OverflowError")
def test_coerce_timeout_huge_negative_int_is_none():
    assert landing_runner._coerce_timeout(-HUGE) is None


@pytest.mark.xfail(strict=True, reason="READY-PATCH: landing_runner _coerce_timeout OverflowError")
def test_parse_call_huge_timeout_keyword_falls_back_to_default(tmp_path):
    _path, timeout, _argv, _env = landing_runner._parse_call(
        (str(tmp_path),), {"timeout": HUGE})
    assert timeout == landing_runner._DEFAULT_TIMEOUT


@pytest.mark.xfail(strict=True, reason="READY-PATCH: landing_runner _coerce_timeout OverflowError")
def test_parse_call_huge_timeout_positional_falls_back_to_default(tmp_path):
    _path, timeout, _argv, _env = landing_runner._parse_call(
        (str(tmp_path), HUGE), {})
    assert timeout == landing_runner._DEFAULT_TIMEOUT
