"""STUDY note (FIRST-GO, written before the first code edit on row
t_261215092058d36f57, SL-GOAL study git1 fill16-cycle516). Written
2026-12-15 in this checkout (stdlib only, no network).

- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (this file's commit sha once the
  branch lands) and the CHECK result stated (``python3 -m pytest -q``
  pass/fail numbers).
- BEST: reuse-after-audit, gap only. ``pass_ledger._readings`` promises
  numeric meter readings (superleader/pass_ledger.py:441-499, read
  2026-12-15) and ``decide`` reverts on an unreadable meter rather than
  crashing (pass_ledger.py:593-606, read 2026-12-15). Sibling
  ``superleader/meter.py:_finite_number`` (read 2026-12-15) and
  ``superleader/status.py:88-93`` (read 2026-12-15) already catch
  ``OverflowError`` for the same ``float()`` cast. Gap: six sites in
  ``_readings`` cast ``float(...)`` unguarded against ``OverflowError`` -
  the bare int/float branch (pass_ledger.py:453), the str branch (456),
  the dict int/float branch (470) and str branch (475), the list branch's
  ``float(sum(value))`` (483) and the object-attribute branch (496).
  Public impact: ``decide(10**400, 10**400)`` raises ``OverflowError``
  instead of returning ``"revert"``.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``_readings(10**400)`` -> OverflowError; ``_readings({"score": 10**400})``
  -> OverflowError; ``_readings([10**400])`` -> OverflowError;
  ``_readings(SimpleNamespace(score=10**400))`` -> OverflowError; and the
  fix was temporarily applied: all six sites then degrade to no reading and
  this file's six tests pass. Controls green 2026-12-15:
  ``_readings(5)`` -> {"_value": 5.0},
  ``_readings({"score": 2})`` -> {"score": 2.0},
  ``_readings([1, 2, 3])`` -> {"_value": 6.0}, ``_readings("soon")`` -> {}.
  Baseline 2026-12-15: this file = 1 passed, 5 xfailed (the five huge-int
  pins fail red under --runxfail); tests/test_pass_ledger.py = 34 passed,
  no huge-int case anywhere (grep).
- PLAN: (1) this STUDY note first (this block); (2) the fix is documented
  as the READY-PATCH below (guard every ``float()`` in ``_readings`` with
  ``except (TypeError, ValueError, OverflowError)``); (3) it was applied
  temporarily - this file 6 passed, but it flips the six sibling carriers
  (git13/git18/git35/git38/git42/git48) whose pins picked an incompatible
  ranked recipe (saturation to +/-inf vs drop-to-no-reading) to XPASS
  (strict) failures, so per the fill16-cycle516 carrier precedent
  (git50 fill16-cycle516, precompact) the branch stays TEST-ONLY; (4)
  the patch is reverted so ``superleader/pass_ledger.py`` is byte-identical
  and the xfail(strict=True) marks keep the suite green; (5) checker
  sub-agent runs the full suite; (6) commit this file only.
- DONE-10/10: anchors pass now (finite conversions, unconvertible str ->
  empty, dict/list/object normal paths); the five huge-int pins fail red
  now (xfail strict) and pass green with the READY-PATCH; full suite green
  (pytest -q last line); committed diff is this file only (pre-existing
  harness opencode.json change excepted, never staged); ranked recipe below
  with a named winner; >= 5 dated lines (this block, 2026-12-15).

READY-PATCH (for the lead; apply to ``superleader/pass_ledger.py``, then
remove the ``xfail(strict=True)`` marks below - XPASS(strict) is the signal
it landed):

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
    +            pass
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
    +                    continue
    @@ _readings, pass_ledger.py:481-484
    -            return {prefix or "_value": float(sum(value))}
    +            try:
    +                return {prefix or "_value": float(sum(value))}
    +                except (TypeError, ValueError, OverflowError):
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
   ``OverflowError`` (and ``TypeError`` at the unguarded int/float sites),
   degrading a huge or unconvertible reading to no reading (``{}`` for a
   bare value, skip for a dict/object entry, fall through to summary
   totals for a list) exactly as the str branches already do for
   ``ValueError``: an unreadable meter makes ``decide`` revert instead of
   crashing, matching ``meter.py:_finite_number`` and ``status.py``. One
   token family of changes, no caller changes, no behaviour change for
   finite values. This is the majority carrier recipe (git13, git18, git38,
   git42, git48).
2. Saturate huge ints to +/-inf instead of dropping - rejected: this is
   git35's recipe, but it makes ``decide(10**400, 5) == "keep"`` while the
   majority recipe makes it ``"revert"``; the two recipes are mutually
   exclusive on ``decide``'s verdict, so no single fix keeps every
   carrier's xfail(strict=True) pin green - the lead picks the recipe when
   the patch lands.
3. Coerce via 0.0 fallback - rejected: a huge reading is not zero waste;
   0.0 could flip a revert into a keep. Dropping the reading is the safe
   degradation.
4. Reject huge ints at the public ``decide`` boundary - rejected: readings
   arrive nested inside before/after meters (dicts, lists, objects), so a
   single boundary check would not cover every ``float()`` site; the fix
   belongs at each site.

tools/test_study_door.py does not exist in this checkout (2026-12-15,
``tools/`` holds only study_freshness_check.py), so no door pass is
claimed; this STUDY note is the house substitute.

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - 5 failed, each ``OverflowError: int too large to convert
to float`` inside ``superleader/pass_ledger.py:_readings``; 1 passed
(anchor). With the READY-PATCH temporarily applied: this file 6 passed;
the patch was then reverted (``git checkout -- superleader/pass_ledger.py``)
so the branch stays test-only and this file's 5 xfail(strict=True) pins
keep the suite green. Full-suite CHECK result is stated on the row note /
commit with the checker sub-agent's own ``pytest -q`` run (2026-12-15).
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
