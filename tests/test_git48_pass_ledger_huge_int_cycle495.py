"""Huge-int readings must not crash ``superleader.pass_ledger._readings``.

Row t_2612150533321940f7 (SL-GOAL study git48, fill18 cycle495). Test-only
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
- BEST: reuse-after-audit, gap only. ``pass_ledger._readings``
  (pass_ledger.py:441-499, read 2026-12-15) promises "Numeric meter
  readings of a value" and "Anything else yields no readings"
  (pass_ledger.py:441-446, 2026-12-15); it converts with ``float(...)`` at
  pass_ledger.py:448, 460, 468 and 486 with no guard, and the str branches
  catch only ``ValueError`` (pass_ledger.py:450-454, 462-465,
  2026-12-15). Sibling modules already guard the same cast:
  ``model_match._score_from_entry`` (model_match.py, audited 2026-12-15)
  and ``zombie._coerce_number`` (zombie.py, audited 2026-12-15) treat a
  huge int as an unusable value instead of raising. Gap: a huge int
  (``10**400``) makes ``_readings`` raise ``OverflowError`` instead of
  yielding no readings, so ``decide`` (pass_ledger.py:569-591, 2026-12-15)
  crashes on a meter that contains one instead of reverting.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``_readings(10**400)`` raises
  ``OverflowError: int too large to convert to float`` (2026-12-15);
  ``_readings({'a': 10**400})`` raises the same (2026-12-15);
  ``_readings([10**400, 10**400])`` raises the same (2026-12-15);
  ``_readings(SimpleNamespace(value=10**400))`` raises the same
  (2026-12-15); ``decide(10**400, 5)`` raises the same (2026-12-15).
  Controls green 2026-12-15: ``_readings(10)`` == ``{'_value': 10.0}``;
  ``_readings({'a': 10})`` == ``{'a': 10.0}``;
  ``_readings([1, 2])`` == ``{'_value': 3.0}``;
  ``decide(10, 5)`` == ``'keep'``; ``decide(5, 10)`` == ``'revert'``.
  Baseline 2026-12-15: ``tests/test_pass_ledger.py`` passes with no
  huge-int case anywhere in it (grep 2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail red under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and ``tests/test_pass_ledger.py`` pass;
  (3) revert ``superleader/pass_ledger.py`` byte-identical so the branch
  stays test-only and the ``xfail(strict=True)`` marks keep the suite
  green; (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now; the six huge-int pins fail red now and
  pass green with the patch; full suite green; committed diff is this
  file only (pre-existing harness ``opencode.json`` change excepted, never
  staged); ranked recipe below with a named winner; >= 5 dated lines.

READY-PATCH (apply to ``superleader/pass_ledger.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it
landed):

    --- a/superleader/pass_ledger.py
    +++ b/superleader/pass_ledger.py
    @@ _readings, pass_ledger.py:447-449 (bare number)
    -    if isinstance(value, (int, float)):
    -        return {prefix or "_value": float(value)}
    +    if isinstance(value, (int, float)):
    +        try:
    +            return {prefix or "_value": float(value)}
    +        except (TypeError, ValueError, OverflowError):
    +            return {}
    @@ _readings, pass_ledger.py:457-461 (dict item)
                 if isinstance(item, (int, float)):
    -                out[name] = float(item)
    +                try:
    +                    out[name] = float(item)
    +                except (TypeError, ValueError, OverflowError):
    +                    continue
    @@ _readings, pass_ledger.py:466-470 (list of numbers)
             if value and all(
                     isinstance(item, (int, float)) and not isinstance(item, bool)
                     for item in value):
    -            return {prefix or "_value": float(sum(value))}
    +            try:
    +                return {prefix or "_value": float(sum(value))}
    +            except (TypeError, ValueError, OverflowError):
    +                pass
    @@ _readings, pass_ledger.py:483-487 (object attribute)
             if isinstance(item, (int, float)):
    -                out[prefix + name] = float(item)
    +                try:
    +                    out[prefix + name] = float(item)
    +                except (TypeError, ValueError, OverflowError):
    +                    continue
    @@ str branches (pass_ledger.py:450-454, 462-465)
    -        except ValueError:
    +        except (ValueError, OverflowError):

Ranked recipe (2026-12-15): winner = guard each ``float()`` of an
``int``/``float`` value in ``_readings`` with
``except (TypeError, ValueError, OverflowError)`` and skip that reading
(return ``{}`` for a bare value, ``continue`` for a dict item or object
attribute, and fall through to ``_summary_totals`` for a list), so a huge
int is treated as an unusable reading and ``decide`` reverts instead of
crashing. Rejected alternatives: (1) saturate huge ints to ``+/-inf`` like
``clean._to_float`` - rejected because an ``inf`` reading would dominate
every comparison and falsely flip keep/revert; (2) pre-filter huge ints
before ``float()`` - rejected as a second code path duplicating the
conversion; (3) widen to ``except Exception`` - rejected because it would
also swallow programming errors such as a broken ``__float__`` that the
str branch already handles narrowly. Date sources: this repository's own
modules ``superleader/model_match.py`` and ``superleader/zombie.py``
(2026-12-15) already use the narrower ``OverflowError`` catch;
Python 3 stdlib ``float()`` documents ``OverflowError`` for out-of-range
integers.
"""

from __future__ import annotations

import pytest

from types import SimpleNamespace

from superleader import pass_ledger


# ---------------------------------------------------------------- anchors (green now)
def test_anchor_readings_bare_number():
    assert pass_ledger._readings(10) == {"_value": 10.0}


def test_anchor_readings_dict():
    assert pass_ledger._readings({"a": 10}) == {"a": 10.0}


def test_anchor_readings_list():
    assert pass_ledger._readings([1, 2]) == {"_value": 3.0}


def test_anchor_decide_keep():
    assert pass_ledger.decide(10, 5) == "keep"


def test_anchor_decide_revert():
    assert pass_ledger.decide(5, 10) == "revert"


# ---------------------------------------------------------------- defect pins (xfail until READY-PATCH lands)
@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: OverflowError")
def test_pin_readings_bare_huge_int():
    assert pass_ledger._readings(10 ** 400) == {}


@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: OverflowError")
def test_pin_readings_dict_huge_int():
    assert pass_ledger._readings({"a": 10 ** 400}) == {}


@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: OverflowError")
def test_pin_readings_list_huge_int():
    assert pass_ledger._readings([10 ** 400, 10 ** 400]) == {}


@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: OverflowError")
def test_pin_readings_object_huge_int():
    assert pass_ledger._readings(SimpleNamespace(value=10 ** 400)) == {}


@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: OverflowError")
def test_pin_decide_huge_int_before():
    assert pass_ledger.decide(10 ** 400, 5) == "revert"


@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: OverflowError")
def test_pin_decide_huge_int_after():
    assert pass_ledger.decide(5, 10 ** 400) == "revert"
