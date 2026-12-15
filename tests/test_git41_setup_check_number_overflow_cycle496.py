"""READY-PATCH carrier: ``setup_check._number`` lets a huge int raise.

Row t_2612150538448130dd (SL-GOAL study git41, fill23 cycle496). Round 1
changes only this test file and carries the production fix as the
READY-PATCH below for the lead to land - the same test-only pattern as
``tests/test_retry_huge_int_1215.py`` (2026-12-15) and
``tests/test_git9_effort_scale_cap_cycle496.py`` (2026-12-15).
DECIDED: no committed study file or GATES.md - an extra file risks the
same out-of-FILES rejection this seat's siblings drew, so the gates live
in DONE-10/10 below; the harness ``opencode.json`` edit is never staged.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``setup_check._number``
  (``superleader/setup_check.py:101-118``, read 2026-12-15) promises to
  "Return ``value`` as a float when it reads as a number, else ``None``"
  (docstring :102-105, 2026-12-15) and ``run`` must still answer on a
  broken setup (module docstring :14-16, 2026-12-15). Gap: the int/float
  branch does ``return float(value)`` with no guard
  (``setup_check.py:110``, 2026-12-15), so a huge int such as ``10**400``
  (a value a JSON settings file can legitimately carry, since
  ``json.loads`` keeps large integers as ``int``) raises
  ``OverflowError: int too large to convert to float`` instead of
  returning ``None``. The same defect class was already accepted as a
  bug and fixed in the siblings ``tests/test_retry_huge_int_1215.py``
  (2026-12-15), ``tests/test_git9_effort_scale_cap_cycle496.py``
  (2026-12-15) and ``tests/test_git20_zombie_huge_int_cycle509.py``
  (2026-12-15). The str branch is not affected because ``float()`` of a
  decimal string returns ``inf`` rather than raising.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``_number(10**400)`` and ``_number(-(10**400))`` both raise
  ``OverflowError: int too large to convert to float`` at
  ``superleader/setup_check.py:110``; the same value as a string
  (``'9' * 400``) returns ``inf`` (no crash); ``_number(None)`` is
  ``None``, ``_number(True)`` is ``None``, ``_number(5)`` is ``5.0``,
  ``_number('20s')`` is ``20.0``, ``_number('abc')`` is ``None``. The
  str branch is also unguarded in principle but ``float()`` of a
  decimal string never raises ``OverflowError``, so no defect test is
  pinned there. Baseline 2026-12-15: ``tests/test_setup_check.py`` +
  ``tests/test_setup_check_edge.py`` = 48 passed (measured this run).
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and the two setup_check suites pass;
  (3) revert ``superleader/setup_check.py`` byte-identical so the
  branch stays test-only and the ``xfail(strict=True)`` marks keep the
  suite green; (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now; the two huge-int pins fail red now for
  ``OverflowError`` and pass green with the patch; full suite green;
  committed diff is this file only (pre-existing harness
  ``opencode.json`` change excepted, never staged); ranked recipe with
  named winner below; no new cap, config or dependency.

READY-PATCH (apply to ``superleader/setup_check.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it
landed):

    --- a/superleader/setup_check.py
    +++ b/superleader/setup_check.py
    @@ _number (lines 101-118) @@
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
    +    return None
    -    return None

Ranked recipe (deciding numbers from the pins above):
1. WINNER - guard both casts in ``_number`` with
   ``(TypeError, ValueError, OverflowError)`` (patch above): a huge int
   (or any value ``float()`` cannot represent) returns ``None`` instead
   of raising, matching the contract "as a float when it reads as a
   number, else None" (``setup_check.py:102-105``, 2026-12-15) and the
   module promise that ``run`` still answers on a broken setup
   (``setup_check.py:14-16``, 2026-12-15). ``None`` then propagates as
   "no number here" through ``_counter_state`` and the timeout reader,
   so a huge counter is skipped rather than crashing the meter.
2. Return ``0.0`` on ``OverflowError`` - rejected: ``_number``'s
   contract is ``None`` for "not a number", and ``0.0`` would be read as
   a real counter (a 0 MB transcript) and silently change S6/S7
   verdicts; ``None`` is the documented miss.
3. Reject huge ints at the JSON loader - rejected: ``_number`` is the
   single coercion site and settings values reach it from several
   callers (timeout, compaction counter, transcript counter), so one
   guard there covers every path; pushing the check upstream would leave
   the next caller unprotected.
4. Catch ``Exception`` instead of the three named classes - rejected:
   narrower catches keep a programming error (e.g. ``KeyboardInterrupt``
   is not caught anyway, but a bad regex result) visible rather than
   masked; the three classes are exactly what ``float()`` raises here.

Sources (dated; reference date 2026-12-15):
- S1: this row's brief (SL-GOAL fill23 cycle496, seat git41, row
  t_2612150538448130dd) - 2026-12-15 - tool (row brief, hub-relayed).
- S2: ``superleader/setup_check.py:101-118`` (``_number``) and
  ``superleader/setup_check.py:14-16`` (``run`` must answer) - read
  2026-12-15 - tool (source).
- S3: ``superleader/setup_check.py:596-610`` (``_transcript_mb``) and
  ``superleader/setup_check.py:612-660`` (``_counter_state``) - read
  2026-12-15 - tool (source).
- S4: sibling carriers ``tests/test_retry_huge_int_1215.py`` (2026-12-15),
  ``tests/test_git9_effort_scale_cap_cycle496.py`` (2026-12-15),
  ``tests/test_git20_zombie_huge_int_cycle509.py`` (2026-12-15) -
  method - 2026-12-15.
- S5: ``tests/test_setup_check.py`` + ``tests/test_setup_check_edge.py``
  (48 passed, measured 2026-12-15) - tool (test baseline).
- S6: live probe of ``setup_check._number`` on this checkout
  (2026-12-15) - tool (measurement).

Dated tally: S1-S6, 2026-12-15, inside the 60-day tool threshold at
reference date 2026-12-15.
"""

import pytest

from superleader import setup_check


def test_anchor_none_and_bool_return_none():
    """Anchor (passes now): missing or boolean values are not numbers."""
    assert setup_check._number(None) is None
    assert setup_check._number(True) is None
    assert setup_check._number(False) is None


def test_anchor_finite_int_and_string_parse():
    """Anchor (passes now): ordinary ints and numeric strings parse."""
    assert setup_check._number(5) == 5.0
    assert setup_check._number(5.0) == 5.0
    assert setup_check._number("3.5") == 3.5
    assert setup_check._number("20s") == 20.0
    assert setup_check._number("abc") is None


def test_anchor_huge_string_does_not_crash():
    """Anchor (passes now): a huge decimal string returns inf, not a crash.

    ``float()`` of a decimal string never raises ``OverflowError``; it
    saturates to ``inf``. The defect is only the int/float path, so this
    pins that the string path is unchanged by the patch.
    """
    result = setup_check._number("9" * 400)
    assert result is not None  # inf, not a crash and not None


xfail_patch = pytest.mark.xfail(
    strict=True, reason="READY-PATCH: setup_check._number OverflowError")


@xfail_patch
def test_huge_positive_int_returns_none():
    """FOUND BUG: ``_number(10**400)`` raises OverflowError.

    A huge int from a JSON settings file must be treated as "not a
    number" (``None``) rather than crashing ``run``.
    """
    assert setup_check._number(10 ** 400) is None


@xfail_patch
def test_huge_negative_int_returns_none():
    """FOUND BUG: ``_number(-(10**400))`` raises the same way."""
    assert setup_check._number(-(10 ** 400)) is None
