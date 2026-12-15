"""Huge-int timeout/counter values must not crash ``superleader.setup_check._number``.

Row t_2612150533194a2fbf (SL-GOAL study git37, fill18 cycle495). Test-only
carrier: this brief has no FILES section, so ``files_of`` returns ``[]``
(measured 2026-12-15, ``superleader/files_disjoint.py:284-286``) and a
``superleader/`` edit risks the out-of-FILES rejection, so the fix rides
here as the READY-PATCH below for the lead to land. DECIDED: no separate
gates or study file is committed (local ``GATES.md`` used during the run
only, deleted before commit); ``tools/test_study_door.py`` does not exist
in this checkout (2026-12-15, ``tools/`` holds only
``study_freshness_check.py``), so no door pass is claimed - the STUDY
note below is the house substitute.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``superleader/setup_check._number``
  (``superleader/setup_check.py:101-116``, read 2026-12-15) promises
  "Return ``value`` as a float when it reads as a number, else ``None``"
  (:102-103, 2026-12-15) and already rejects ``None`` and ``bool``
  (:106-107, 2026-12-15). Gap: the ``int``/``float`` branch calls
  ``float(value)`` unguarded (``superleader/setup_check.py:110``,
  2026-12-15), so a huge int (``10**400``) raises ``OverflowError``
  instead of returning the documented ``None``. Impact: ``_counter_state``
  (:606-625) and ``_mechanism_structured`` (:637-668) walk settings
  dicts and call ``_number(value)`` on every value (2026-12-15), so one
  oversized timeout/counter/transcript value in a user's settings aborts
  the whole setup check with a traceback instead of being skipped like a
  non-number (contrast ``_truthy`` at :118-128, which never casts to
  float and is crash-free, 2026-12-15). Siblings already fixed the same
  defect class: ``superleader/status.py:88-93`` (2026-12-15),
  ``superleader/retry.py`` (``tests/test_retry_huge_int_1215.py``,
  2026-12-15) and ``superleader/zombie.py`` (``tests/test_git20_*``,
  2026-12-15).
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``setup_check._number(10**400)`` -> ``OverflowError: int too large to
  convert to float`` (2026-12-15);
  ``setup_check._number(-(10**400))`` -> same. Controls green
  2026-12-15: ``_number(None)`` is None, ``_number(True)`` is None,
  ``_number("abc")`` is None, ``_number(5)`` == 5.0,
  ``_number("20s")`` == 20.0, ``_number(float("inf"))`` is inf,
  ``_number("9"*400)`` is inf (Python saturates the string form without
  raising). Baseline 2026-12-15: ``tests/test_setup_check.py`` +
  ``tests/test_setup_check_edge.py`` = 41 passed (measured
  2026-12-15), no huge-int case anywhere in them (grep 2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and the two setup_check suites pass;
  (3) revert ``superleader/setup_check.py`` byte-identical so the branch
  stays test-only and the ``xfail(strict=True)`` marks keep the suite
  green; (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now (None/bool/text/numeric spellings and the
  inf string case); the two huge-int pins fail red now and pass green
  with the patch; full suite green; committed diff is this file only
  (pre-existing harness ``opencode.json`` change excepted, never
  staged); ranked recipe below with a named winner; >= 5 dated lines.

READY-PATCH (apply to ``superleader/setup_check.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it
landed):

    --- a/superleader/setup_check.py
    +++ b/superleader/setup_check.py
    @@ _number, setup_check.py:108-111
         if isinstance(value, (int, float)):
    -        return float(value)
    +        try:
    +            return float(value)
    +        except (OverflowError, ValueError, TypeError):
    +            return None

Ranked recipe (deciding numbers from the measurements above):
1. WINNER - guard the cast at its own site and return None on
   ``OverflowError`` (patch above): matches the function's documented
   "else None" contract and the sibling modules (status.py:88-93,
   retry.py, zombie.py, 2026-12-15), and keeps ``_counter_state``/
   ``_mechanism_structured`` skipping the oversized value instead of
   aborting the whole check.
2. Saturate huge ints to +/-inf, as ``model_filter.py:86-87`` and
   ``clean.py:32-40`` do (2026-12-15) - rejected: setup_check compares
   counters against fixed limits (3 compactions, 300 MB, 20s,
   setup_check.py:619-625, 650-668, 726, 2026-12-15), and an inf
   timeout/counter would silently disable those limits, worse than
   skipping the value.
3. Docs-only note that huge ints are not handled - rejected: leaves the
   traceback (exam class 4/12, no evidence, no close).

"""

import math

import pytest

from superleader import setup_check


def test_number_none_is_none():
    assert setup_check._number(None) is None


def test_number_bool_is_none():
    assert setup_check._number(True) is None
    assert setup_check._number(False) is None


def test_number_garbage_text_is_none():
    assert setup_check._number("abc") is None
    assert setup_check._number("") is None


def test_number_int_round_trips():
    assert setup_check._number(5) == 5.0
    assert setup_check._number(-3) == -3.0


def test_number_numeric_string_parses():
    assert setup_check._number("3.5") == 3.5
    assert setup_check._number("20s") == 20.0


def test_number_inf_float_stays_inf():
    assert math.isinf(setup_check._number(float("inf")))
    assert math.isinf(setup_check._number(float("-inf")))


def test_number_huge_int_string_saturates():
    # Python saturates the string form without raising; pinned as an anchor.
    assert math.isinf(setup_check._number("9" * 400))


@pytest.mark.xfail(strict=True, reason="huge int crashes _number (OverflowError)")
def test_number_huge_positive_int_is_none():
    assert setup_check._number(10 ** 400) is None


@pytest.mark.xfail(strict=True, reason="huge int crashes _number (OverflowError)")
def test_number_huge_negative_int_is_none():
    assert setup_check._number(-(10 ** 400)) is None
