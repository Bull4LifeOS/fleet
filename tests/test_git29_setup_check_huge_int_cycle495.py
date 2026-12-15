"""Huge-int numbers must not crash ``superleader.setup_check._number``.

Row t_2612150533066a1755 (SL-GOAL study git29, fill18 cycle495). Test-only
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
- BEST: reuse-after-audit, gap only. ``setup_check._number`` promises to
  "Return ``value`` as a float when it reads as a number, else ``None``"
  (``superleader/setup_check.py:101-116``, read 2026-12-15), and rejects
  bools/None/unparseable text by returning None. Gap: for an ``int``/``float``
  input it returns ``float(value)`` with no guard
  (``superleader/setup_check.py:108``, read 2026-12-15), so a huge int
  (``10**400``) raises ``OverflowError: int too large to convert to float``
  instead of the contract's ``None``. Downstream, ``run`` calls ``_number``
  on every settings value it walks (``setup_check.py:344,619,650``,
  2026-12-15), so one huge timeout/counter in a settings file crashes
  the whole setup meter instead of being treated as "not a number". The
  same defect class was already accepted as a bug, and fixed, in the
  siblings ``tests/test_git20_zombie_huge_int_cycle509.py`` (2026-12-15)
  and ``tests/test_retry_huge_int_1215.py`` (2026-12-15).
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``_number(10**400)`` -> ``OverflowError: int too large to convert to
  float`` (2026-12-15); ``_number(-10**400)`` same. Controls green
  2026-12-15: ``_number(5) == 5.0``, ``_number("20s") == 20.0``,
  ``_number(True) is None``, ``_number(None) is None``,
  ``_number("soon") is None``, ``_number(2.5) == 2.5``. Baseline 2026-12-15:
  ``test_setup_check.py`` + ``test_setup_check_edge.py`` = passed (no
  ``_number`` case anywhere in them, grep 2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and ``test_setup_check*.py`` pass;
  (3) revert ``superleader/setup_check.py`` so the branch stays test-only
  and the ``xfail(strict=True)`` marks keep the suite green; (4) checker
  sub-agent runs the full suite.
- DONE-10/10: anchors pass now (finite conversions, junk/bool/None);
  the two huge-int pins fail red now and pass green with the patch; full
  suite green; committed diff is this file only (pre-existing harness
  ``opencode.json`` change excepted, never staged); ranked recipe below
  with a named winner; >= 5 dated lines.

READY-PATCH (apply to ``superleader/setup_check.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/setup_check.py
    +++ b/superleader/setup_check.py
    @@ _number, setup_check.py:106-116
         if isinstance(value, bool) or value is None:
             return None
         if isinstance(value, (int, float)):
    -        return float(value)
    +        try:
    +            return float(value)
    +        except (TypeError, ValueError, OverflowError):
    +            return None
         if isinstance(value, str):
             match = re.match(r"\\s*(-?\\d+(?:\\.\\d+)?)", value)
             if match:
    -            return float(match.group(1))
    +            try:
    +                return float(match.group(1))
    +            except (TypeError, ValueError, OverflowError):
    +                return None
         return None

Ranked recipe (deciding numbers from the measurements above):
1. WINNER - guard each ``float()`` at its own site and return ``None`` on
   ``OverflowError`` (patch above): mirrors ``status._coerce_time``
   (``superleader/status.py:84-93``, 2026-12-15) and ``fleet_data``'s
   ``_as_number`` (``superleader/fleet_data.py:80-95``, 2026-12-15), which
   already catch ``OverflowError`` for the same cast; ``None`` is what
   ``run`` already skips (``setup_check.py:344,619,650``, 2026-12-15), so a
   huge timeout/counter is treated as "not a number" instead of crashing
   the meter.
2. Saturate huge ints to +/-inf, as ``model_filter._as_number``
   (``superleader/model_filter.py:84-88``, 2026-12-15) does - rejected:
   ``_number``'s contract is finite-or-None (``setup_check.py:101-104``,
   2026-12-15), and an infinite counter would make ``number > 3`` true
   (``setup_check.py:620-623``, 2026-12-15), falsely flagging a setup as
   over the boundary - the same silent-wrong-answer shape as today.
3. Widen the ``run`` loop with a try/except around ``_number`` -
   rejected: ``run`` has no single call site that owns the value's
   contract (three sites, ``setup_check.py:344,619,650``, 2026-12-15), and
   swallowing there would hide other defects; the coercion helper is the
   trust boundary every caller already funnels through.
4. Reject huge ints at file ingestion - rejected: ``setup_check`` has no
   ingestion layer distinct from ``_walk_dicts`` (``setup_check.py:300-330``,
   2026-12-15); ``_number`` is the only chokepoint, so the fix belongs
   there.
"""

import pytest

from superleader import setup_check

HUGE = 10**400


# --- anchors: pass now, must keep passing after the patch -------------------

def test_anchor_number_finite_and_junk():
    assert setup_check._number(5) == 5.0
    assert setup_check._number(2.5) == 2.5
    assert setup_check._number("20s") == 20.0
    assert setup_check._number("  -3.5x") == -3.5
    assert setup_check._number(True) is None
    assert setup_check._number(None) is None
    assert setup_check._number("soon") is None
    assert setup_check._number(object()) is None


# --- defects: red now, green with the READY-PATCH ---------------------------

@pytest.mark.xfail(strict=True, reason="huge int overflows _number cast")
def test_number_huge_int_is_none():
    assert setup_check._number(HUGE) is None
    assert setup_check._number(-HUGE) is None