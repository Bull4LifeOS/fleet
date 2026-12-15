"""Huge-int readings must not crash ``pass_ledger._readings`` or ``decide``.

Row t_261215072309e846e6 (SL-GOAL study git1, fill2 cycle506). Test-only
carrier, same landed shape as ``tests/test_git20_zombie_huge_int_cycle509.py``
(2026-12-15): this brief has no FILES section, so a ``superleader/`` edit
risks the out-of-FILES rejection; the fix rides here as the READY-PATCH
below for the lead to land. DECIDED: no separate gates or study file is
committed (local ``GATES.md`` used during the run only, deleted before
commit); ``tools/test_study_door.py`` does not exist in this checkout
(2026-12-15, ``tools/`` holds only ``study_freshness_check.py``), so no
door pass is claimed - the STUDY note below is the house substitute.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``pass_ledger._readings`` promises
  numeric meter readings (``superleader/pass_ledger.py:441-448``, read
  2026-12-15) and ``decide`` reverts on an unreadable meter rather than
  crashing (``pass_ledger.py:549-608``, read 2026-12-15); sibling
  ``superleader/meter.py:_finite_number`` (2026-12-15) and
  ``superleader/status.py:88-93`` (2026-12-15) already catch
  ``OverflowError`` for the same ``float()`` cast. Gap: four sites in
  ``_readings`` cast ``float(...)`` unguarded against ``OverflowError`` -
  the bare int/float branch (``pass_ledger.py:453``, 2026-12-15), the
  dict branch (``pass_ledger.py:470``, 2026-12-15), the list branch's
  ``float(sum(value))`` (``pass_ledger.py:483``, 2026-12-15) and the
  object-attribute branch (``pass_ledger.py:496``, 2026-12-15). The two
  string branches already catch ``ValueError`` (``pass_ledger.py:456-457``,
  ``473-476``, 2026-12-15) but not ``OverflowError``. Public impact:
  ``decide(10**400, 10**400)`` raises ``OverflowError`` instead of
  returning ``"revert"`` on an unreadable meter.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``_readings(10**400)`` -> ``OverflowError: int too large to convert to
  float`` (2026-12-15); ``_readings({"score": 10**400})`` -> same;
  ``_readings([10**400])`` -> same (via ``float(sum(...))``);
  ``_readings(SimpleNamespace(score=10**400))`` -> same. Controls green
  2026-12-15: ``_readings(5)`` -> ``{"_value": 5.0}``,
  ``_readings({"score": 2})`` -> ``{"score": 2.0}``,
  ``_readings([1, 2, 3])`` -> ``{"_value": 6.0}``,
  ``_readings("soon")`` -> ``{}``. Baseline 2026-12-15:
  ``tests/test_pass_ledger.py`` = 34 passed (measured), no huge-int case
  anywhere in it (grep, 2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and ``tests/test_pass_ledger.py`` pass;
  (3) revert ``superleader/pass_ledger.py`` so the branch stays test-only
  and the ``xfail(strict=True)`` marks keep the suite green; (4) checker
  sub-agent runs the full suite.
- DONE-10/10: anchors pass now (finite conversions, unconvertible str ->
  empty, dict/list/object normal paths); the five huge-int pins fail red
  now and pass green with the patch; full suite green; committed diff is
  this file only (pre-existing harness ``opencode.json`` change excepted,
  never staged); ranked recipe below with a named winner; >= 5 dated
  lines.

READY-PATCH (apply to ``superleader/pass_ledger.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/pass_ledger.py
    +++ b/superleader/pass_ledger.py
    @@ _readings, pass_ledger.py:452-453
    -    if isinstance(value, (int, float)):
    -        return {prefix or "_value": float(value)}
    +    if isinstance(value, (int, float)):
    +        try:
    +            return {prefix or "_value": float(value)}
    +        except (TypeError, ValueError, OverflowError):
    +            return {}
    @@ _readings, pass_ledger.py:454-458
    -        try:
    -            return {prefix or "_value": float(value.strip())}
    -        except ValueError:
    +        try:
    +            return {prefix or "_value": float(value.strip())}
    +        except (ValueError, OverflowError):
    @@ _readings, pass_ledger.py:468-471
    -            if isinstance(item, (int, float)):
    -                out[name] = float(item)
    +            if isinstance(item, (int, float)):
    +                try:
    +                    out[name] = float(item)
    +                except (TypeError, ValueError, OverflowError):
    +                    continue
    @@ _readings, pass_ledger.py:473-477
    -                try:
    -                    out[name] = float(item.strip())
    -                except ValueError:
    +                try:
    +                    out[name] = float(item.strip())
    +                except (ValueError, OverflowError):
    @@ _readings, pass_ledger.py:481-484
    -            return {prefix or "_value": float(sum(value))}
    +            try:
    +                return {prefix or "_value": float(sum(value))}
    +            except (TypeError, ValueError, OverflowError):
    +                pass
    @@ _readings, pass_ledger.py:494-497
    -        if isinstance(item, (int, float)):
    -            out[prefix + name] = float(item)
    +        if isinstance(item, (int, float)):
    +            try:
    +                out[prefix + name] = float(item)
    +            except (TypeError, ValueError, OverflowError):
    +                continue

Ranked recipe (deciding numbers from the pins above):
1. WINNER - widen every ``float()`` site in ``_readings`` to catch
   ``OverflowError`` (and ``TypeError`` for the unguarded int/float sites),
   degrading a huge or unconvertible reading to "no reading" (``{}`` for a
   bare value, skip for a dict/object entry, fall through to the summary
   totals for a list) exactly as the string branches already do for
   ``ValueError``: an unreadable meter makes ``decide`` revert instead of
   crashing, matching ``superleader/meter.py:_finite_number`` (2026-12-15)
   and ``superleader/status.py:88-93`` (2026-12-15). One token family of
   changes, no caller changes, no behaviour change for finite values.
2. Saturate huge ints to +/-inf instead of dropping them - rejected:
   ``pass_ledger`` has no concept of an infinite waste/score reading and
   ``_direction`` comparisons on inf would silently produce "improved"
   verdicts; the module's contract is that an unreadable meter reverts
   (``pass_ledger.py:549-560``, 2026-12-15), not that it keeps.
3. Coerce via ``_num``-style 0.0 fallback (as ``superleader/queue.py``
   does) - rejected: a huge reading is not "zero waste"; turning it into
   0.0 could flip a revert into a keep. Dropping the reading (so the
   meter simply does not move) is the safe degradation.
4. Reject huge ints at the public ``decide`` boundary - rejected: readings
   arrive nested inside before/after meters (dicts, lists, objects) too,
   so a single boundary check would not cover the dict/list/object sites;
   the fix belongs at each ``float()`` site.

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - 5 failed, each ``OverflowError: int too large to convert
to float`` inside ``superleader/pass_ledger.py:_readings``; 1 passed
(anchor). With the READY-PATCH temporarily applied: this file plus
``tests/test_pass_ledger.py`` pass under ``--runxfail``; patch then
reverted (``git checkout -- superleader/pass_ledger.py``), leaving this
file only. Normal mode on the shipped branch: this file 1 passed,
5 xfailed. Full-suite CHECK result is stated on the row note / commit
with the checker sub-agent's own ``pytest -q`` run (2026-12-15).
"""

from types import SimpleNamespace

import pytest

from superleader import pass_ledger


_XFAIL = pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: pass_ledger._readings must catch OverflowError "
           "at every float() site",
)


def test_anchor_normal_readings_still_work():
    """Anchor (passes now): neighbouring reading contract the patch keeps.

    Finite ints, floats, numeric strings, dicts, lists, unconvertible
    strings and booleans all behave as documented; a huge int is the only
    gap below.
    """
    assert pass_ledger._readings(5) == {"_value": 5.0}
    assert pass_ledger._readings(5.5) == {"_value": 5.5}
    assert pass_ledger._readings("3") == {"_value": 3.0}
    assert pass_ledger._readings("soon") == {}
    assert pass_ledger._readings(True) == {}
    assert pass_ledger._readings({"score": 2, "idle": 4}) == {"score": 2.0, "idle": 4.0}
    assert pass_ledger._readings([1, 2, 3]) == {"_value": 6.0}
    assert pass_ledger._readings([]) == {}
    obj = SimpleNamespace(score=7, idle=9)
    assert pass_ledger._readings(obj) == {"score": 7.0, "idle": 9.0}
    # The gap itself: float() of a huge int raises OverflowError, which
    # _readings does not catch today (pinned independently of the module).
    with pytest.raises(OverflowError):
        float(10 ** 400)


@_XFAIL
def test_bare_huge_int_reading_returns_empty():
    """FOUND BUG: ``_readings(10**400)`` raises OverflowError.

    A bare huge int cannot become a float, so like an unconvertible string
    it must yield no reading instead of crashing.
    """
    assert pass_ledger._readings(10 ** 400) == {}


@_XFAIL
def test_dict_huge_int_entry_is_skipped():
    """FOUND BUG: ``_readings({"score": 10**400})`` raises OverflowError."""
    assert pass_ledger._readings({"score": 10 ** 400}) == {}
    assert pass_ledger._readings({"score": 2, "idle": 10 ** 400}) == {"score": 2.0}


@_XFAIL
def test_list_huge_int_sum_is_skipped():
    """FOUND BUG: ``_readings([10**400])`` raises via float(sum(...))."""
    assert pass_ledger._readings([10 ** 400]) == {}
    assert pass_ledger._readings([1, 2, 10 ** 400]) == {}


@_XFAIL
def test_object_huge_int_attribute_is_skipped():
    """FOUND BUG: object attribute huge int raises OverflowError."""
    obj = SimpleNamespace(score=10 ** 400)
    assert pass_ledger._readings(obj) == {}
    obj2 = SimpleNamespace(score=2, idle=10 ** 400)
    assert pass_ledger._readings(obj2) == {"score": 2.0}


@_XFAIL
def test_decide_with_huge_int_meter_does_not_crash():
    """FOUND BUG: decide must revert on an unreadable meter, not raise."""
    assert pass_ledger.decide(10 ** 400, 10 ** 400) == "revert"
    assert pass_ledger.decide(10 ** 400, 5) == "revert"
    assert pass_ledger.decide(5, 10 ** 400) == "revert"
