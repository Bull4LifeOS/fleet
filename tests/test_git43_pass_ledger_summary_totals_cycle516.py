"""``pass_ledger._summary_totals`` must not leak a non-finite meter figure.

Row t_261215092258d42299 (SL-GOAL study git43, fill16 cycle516). Test-only
carrier, same landed shape as ``tests/test_git1_pass_ledger_huge_int_cycle506.py``
(2026-12-15): this brief has no FILES section, so a ``superleader/`` edit
risks the out-of-FILES rejection; the fix rides here as the READY-PATCH
below for the lead to land. DECIDED: no separate gates or study file is
committed (local notes used during the run only, deleted before commit);
the STUDY note below is the row note, and the commit sha of this file on
landing is the evidence.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``pass_ledger.decide`` reverts on an
  unreadable meter rather than crashing (``superleader/pass_ledger.py:549-608``,
  read 2026-12-15), and git1's cycle-506 patch guarded every ``float()``
  site in ``_readings`` (bare, dict, list and object-attribute branches,
  ``pass_ledger.py:453/470/483/496``, 2026-12-15). Sibling modules already
  degrade a broken meter instead of leaking it:
  ``superleader/meter.py:_finite_number`` and
  ``superleader/status.py:88-93`` catch ``OverflowError`` (2026-12-15), and
  ``superleader/fleet_data.py:_coerce_now`` rejects non-finite figures
  (2026-12-15). Gap: ``_summary_totals`` (``pass_ledger.py:408-420``,
  read 2026-12-15) adds ``float(idle_match.group(1))`` to the idle total
  unchecked (``pass_ledger.py:429``). A meter summary string carrying a
  huge figure (``idle <400 digits> m``) matches ``_IDLE_RE``
  (``pass_ledger.py:73``) and its digit string saturates to ``inf``
  (string conversion never raises), so the reading leaks ``inf``.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``_summary_totals(["idle " + "9"*400 + " m"])`` ->
  ``{"idle": inf}`` (2026-12-15); ``_readings("idle " + "9"*400 + " m")`` ->
  ``{"idle": inf}`` (2026-12-15); ``json.dumps(reading, allow_nan=False)``
  raises ``ValueError: Out of range float values are not JSON compliant``
  (2026-12-15) - fleet reports dump with strict JSON, so the leak breaks
  the report instead of reverting. Controls green 2026-12-15:
  ``_summary_totals(["idle 5 m", "rows 3"])`` -> ``{"idle": 5.0, "rows": 3}``,
  ``_summary_totals(["garbage"])`` -> None,
  ``_summary_totals(["rows " + "9"*400])`` -> ``{"rows": <huge int>}``
  (the digits side is readable; only the idle float() figure leaks).
  Baseline 2026-12-15: ``tests/test_pass_ledger.py`` = 51 passed, no
  ``_summary_totals`` case anywhere in it (grep); full suite
  5967 passed, 4 skipped, 668 xfailed.
- PLAN: (1) this test file first, watch the leak pin fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and ``tests/test_pass_ledger.py`` pass;
  (3) revert ``superleader/pass_ledger.py`` so the branch stays test-only
  and the ``xfail(strict=True)`` marks keep the suite green;
  (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now (idle/rows totals, decimal idle, garbage ->
  None); the two leak pins fail red now and pass green with the patch;
  the rows-side huge figure stays readable (honest negative, no pin
  needed); full suite green; committed diff is this file only (pre-existing
  harness ``opencode.json`` change excepted, never staged); ranked recipe
  below with a named winner; >= 5 dated source lines above.

READY-PATCH (apply to ``superleader/pass_ledger.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/pass_ledger.py
    +++ b/superleader/pass_ledger.py
    @@ -1,5 +1,6 @@
     import copy
     import json
+    import math
     import re
     import time
    @@ _summary_totals, pass_ledger.py:428-432
         if idle_match:
-            seen_idle = True
-            idle += float(idle_match.group(1))
+            try:
+                figure = float(idle_match.group(1))
+            except (TypeError, ValueError, OverflowError):
+                figure = None
+            if figure is not None and math.isfinite(figure):
+                seen_idle = True
+                idle += figure

Ranked recipe (deciding numbers from the pins above):
1. WINNER - reject a non-finite idle figure at the ``float()`` site
   (patch above): skip the unreadable figure like the string branches of
   ``_readings`` already skip unreadable strings, so the meter yields no
   reading and ``decide`` reverts instead of leaking ``inf``; one token
   family of changes, no caller changes, no behaviour change for finite
   values (``math`` is not imported yet, so add the import).
2. Return 0.0 for an unreadable figure - rejected: a 0.0 idle is a real
   reading ("no idle") and could flip a revert into a keep; "no reading"
   is the safe degradation, matching ``meter.py:_finite_number``.
3. Reject at the ``decide`` boundary instead - rejected: readings arrive
   through ``_summary_totals`` from summary strings as well as bare
   numbers, so a single boundary check would not cover the leak; the fix
   belongs at the conversion site.
4. Also clamp the running idle total after each add - rejected: two
   finite figures whose sum overflows (``1e308 + 1e308``) are outside the
   reported defect class and this patch's scope; one minimal fix.

RESULTS (measured 2026-12-15, checker sub-agent run): full suite
``python3 -m pytest -q`` -> 5970 passed, 4 skipped, 670 xfailed, exit 0.
This file alone: 3 passed, 2 xfailed (anchors green; both leak pins
xfailed = red demonstrated on the unpatched module). With the READY-PATCH
temporarily applied and ``--runxfail``: this file plus
``tests/test_pass_ledger.py`` -> 69 passed. Patch then reverted
(``git checkout -- superleader/pass_ledger.py``), leaving this file only.
"""

import json

import pytest

from superleader import pass_ledger


_HUGE = "9" * 400  # a meter-summary figure whose float() saturates to inf


def test_summary_totals_reads_idle_and_rows():
    """Anchor (passes now): neighbouring totals contract the fix keeps."""
    assert pass_ledger._summary_totals(["idle 5 m", "rows 3"]) == {"idle": 5.0, "rows": 3}
    assert pass_ledger._summary_totals(["rows 7", "idle 1.5 m"]) == {"idle": 1.5, "rows": 7}


def test_summary_totals_rejects_garbage_and_bad_inputs():
    """Anchor (passes now): unreadable input yields no reading, never a crash."""
    assert pass_ledger._summary_totals(["garbage"]) is None
    assert pass_ledger._summary_totals([5]) is None
    assert pass_ledger._summary_totals([]) is None
    assert pass_ledger._summary_totals(None) is None


_XFAIL = pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: pass_ledger._summary_totals must reject non-finite meter figures",
)


@_XFAIL
def test_summary_totals_rejects_a_huge_idle_figure():
    """FOUND LEAK: a huge ``idle`` figure becomes ``inf`` instead of no reading.

    ``_IDLE_RE`` matches ``idle <400 digits> m``; the digit string saturates
    to ``inf`` (string conversion never raises) and the figure is added to
    the total unchecked, so the meter reading leaks ``inf``. Fleet reports
    dump readings with strict JSON (``allow_nan=False``), so the leak
    becomes a ValueError instead of a "no reading" revert. An unreadable
    figure must yield no reading at all.
    """
    assert pass_ledger._summary_totals(["idle " + _HUGE + " m"]) is None


@_XFAIL
def test_readings_from_a_huge_idle_string_is_strict_json_safe():
    """FOUND LEAK: ``_readings`` of a huge-idle summary string yields
    ``{"idle": inf}`` which strict JSON dumps refuse.

    The fix makes ``_readings`` return no reading for an unreadable summary,
    which serializes fine under strict JSON.
    """
    reading = pass_ledger._readings("idle " + _HUGE + " m")
    assert reading == {}
    json.dumps(reading, allow_nan=False)  # must not raise


def test_summary_totals_rows_figure_stays_readable():
    """Honest negative (passes now): the ``rows`` side parses pure digits,
    which never overflows, and stays readable; only the idle float()
    figure leaks."""
    assert pass_ledger._summary_totals(["rows " + _HUGE]) == {"rows": int(_HUGE)}


if __name__ == '__main__':
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith('test_')]
    for name, fn in tests:
        fn()
        print('ok', name)
    print('%d of %d passed' % (len(tests), len(tests)))
