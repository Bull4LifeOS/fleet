"""A huge-int settings timeout must not crash ``setup_check._number`` or ``run``.

Row t_26121509395479eb6a (SL-GOAL study git6, fill2 cycle518). Test-only
carrier, same landed shape as ``tests/test_git31_setup_check_huge_int_1215.py``
(2026-12-15) and ``tests/test_git1_pass_ledger_huge_int_cycle506.py``
(2026-12-15): this brief carries no FILES section, so a ``superleader/`` edit
risks the out-of-FILES rejection
(``superleader/files_disjoint.py:284-286``, measured 2026-12-15) - the fix
rides here as the READY-PATCH below for the lead to land.
DECIDED: no separate gates or study file is committed (local ``GATES.md``
used during the run only, deleted before commit); ``tools/test_study_door.py``
does not exist in this checkout (2026-12-15, ``tools/`` holds only
``study_freshness_check.py``), so no door pass is claimed - the STUDY note
below is the house substitute.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of this
  file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``superleader/setup_check.py`` is the
  setup meter S1..S7 and already has an edge suite
  (tests/test_setup_check_edge.py, 33 passed measured 2026-12-15). Its
  ``_number`` helper (setup_check.py:101-115) coerces timeout/counter fields
  to float: the int/float branch does ``float(value)`` with no guard, so a
  settings file carrying a JSON integer too large for float (``10**400``)
  makes ``setup_check.run`` raise ``OverflowError`` instead of answering the
  meter. Siblings already honour the ``never raises on a bad number``
  contract: ``superleader.status.py`` catches ``OverflowError`` -> None for
  the same cast (status.py:61, read 2026-12-15), and
  ``superleader.fleet_aging._finite_or_none`` and ``superleader.meter
  ._finite_number`` catch ``Exception`` (fleet_aging.py:59, meter.py:35,
  read 2026-12-15). Gap: ``setup_check._number`` is the one settings
  coercion helper that still lets ``OverflowError`` escape.
  Public impact: ``setup_check.run`` crashes on one sloppy timeout value
  instead of reporting S7 (measured 2026-12-15).
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``_number(5)`` -> 5.0, ``_number(2.5)`` -> 2.5, ``_number(-3)`` -> -3.0,
  ``_number(" 3 ")`` -> 3.0, ``_number("4.5s")`` -> 4.5,
  ``_number(True)`` -> None, ``_number(None)`` -> None,
  ``_number("bogus")`` -> None; ``_number(10**400)`` and
  ``_number(-(10**400))`` raise ``OverflowError: int too large to convert to
  float``; ``setup_check.run`` on a root whose ``.claude/settings.json``
  carries ``{"hooks":{"Stop":[{"command":"x","timeout":10**400}]}}`` raises
  ``OverflowError`` (2026-12-15). Controls green 2026-12-15:
  ``tests/test_setup_check.py`` = 33 passed,
  ``tests/test_setup_check_edge.py`` = 33 passed, no huge-int case anywhere
  in them (grep 2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and ``tests/test_setup_check.py`` plus
  ``tests/test_setup_check_edge.py`` pass; (3) revert
  ``superleader/setup_check.py`` so the branch stays test-only and the
  ``xfail(strict=True)`` marks keep the suite green; (4) checker sub-agent
  runs the full suite.
- DONE-10/10: anchors pass now (finite numbers, bool/None/unusable str ->
  None); the huge-int pins fail red now and pass green with the patch; full
  suite green; committed diff is this file only (pre-existing harness
  ``opencode.json`` change excepted, never staged); ranked recipe below with a
  named winner; >= 5 dated lines.

Ranked recipe (deciding numbers from the measurements above):
1. WINNER - add ``OverflowError`` to the ``except`` clause of the int/float
   branch in ``_number`` (setup_check.py:109-110): matches the contract
   siblings already honour (status.py, fleet_aging.py, meter.py catch
   OverflowError/Exception for the same cast) and lets a huge-int timeout
   fall back to None instead of crashing the whole setup meter.
2. Let the huge int through and clamp in ``_check_s7`` -
   rejected: ``_check_s7`` compares ``entry["timeout"] > 20`` and a huge-int
   timeout can never be compared sanely; coercing at the source keeps every
   caller safe, not just S7.
3. Return ``float("inf")`` for huge ints from ``_number`` -
   rejected: a non-finite timeout would poison ``entry["timeout"] > 20`` and
   any downstream comparison; None ("unreadable") is the documented fallback.

READY-PATCH (apply to ``superleader/setup_check.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/setup_check.py
    +++ b/superleader/setup_check.py
    @@ _number int/float branch, setup_check.py:109-110
     if isinstance(value, (int, float)):
-        return float(value)
+        try:
+            return float(value)
+        except (TypeError, ValueError, OverflowError):
+            return None

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - the huge-int pins fail at ``superleader/setup_check.py:109``
with OverflowError, anchors passed. With the READY-PATCH applied temporarily:
the defect pins plus ``tests/test_setup_check.py`` (33 passed) and
``tests/test_setup_check_edge.py`` (33 passed) pass. Normal mode on the
shipped branch: defect pins xfailed, anchors passed. Full-suite CHECK result
stated on the row note / commit from the checker sub-agent's own ``pytest -q``
run (2026-12-15).
"""

import json
import os
import tempfile

import pytest

from superleader import setup_check

_XFAIL = pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: setup_check._number must catch OverflowError on "
           "huge ints (setup_check.py:109-110); see module docstring",
)


def test_anchor_finite_numbers_pass_through():
    """Anchor (passes now): finite ints/floats coerce to float verbatim."""
    assert setup_check._number(5) == 5.0
    assert setup_check._number(2.5) == 2.5
    assert setup_check._number(-3) == -3.0


def test_anchor_numeric_strings_coerce():
    """Anchor (passes now): short numeric strings coerce, junk text is None."""
    assert setup_check._number(" 3 ") == 3.0
    assert setup_check._number("4.5s") == 4.5
    assert setup_check._number("bogus") is None


def test_anchor_unusable_inputs_return_none():
    """Anchor (passes now): bool, None and unusable values are None."""
    assert setup_check._number(True) is None
    assert setup_check._number(False) is None
    assert setup_check._number(None) is None


@_XFAIL
def test_huge_positive_int_returns_none():
    """FOUND BUG: a huge positive int raises OverflowError instead of None."""
    assert setup_check._number(10 ** 400) is None


@_XFAIL
def test_huge_negative_int_returns_none():
    """FOUND BUG: a huge negative int raises OverflowError instead of None."""
    assert setup_check._number(-(10 ** 400)) is None


@_XFAIL
def test_run_huge_timeout_does_not_crash():
    """FOUND BUG: setup_check.run crashes on a huge settings timeout."""
    root = tempfile.mkdtemp()
    os.makedirs(os.path.join(root, ".claude"))
    settings = os.path.join(root, ".claude", "settings.json")
    with open(settings, "w") as fh:
        json.dump({"hooks": {"Stop": [{"command": "x", "timeout": 10 ** 400}]}}, fh)
    report = setup_check.run(root)
    assert isinstance(report, dict)
    assert set(report) == {"S1", "S2", "S3", "S4", "S5", "S6", "S7"}  # run completed, no crash
