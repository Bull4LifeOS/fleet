"""Huge-int meter readings must not crash ``superleader.pass_ledger._readings``.

Row t_2612150533283723fe (SL-GOAL study git42, fill18 cycle495). Test-only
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
- BEST: reuse-after-audit, gap only. ``pass_ledger._readings`` promises
  "Numeric meter readings of a value" (pass_ledger.py:441-446, read
  2026-12-15) and its docstring says "Anything else yields no readings"
  (pass_ledger.py:446, 2026-12-15). Siblings already guard the same cast:
  ``_finite_number`` in fleet_rate.py, meter.py (2026-12-15) and
  ``_coerce_number`` in zombie.py (2026-12-15) catch OverflowError.
  Gap: five sites in pass_ledger._readings cast ``float(...)`` unguarded -
  the int/float branch (pass_ledger.py:451, 2026-12-15), the dict item
  branch (pass_ledger.py:466, 2026-12-15), the list sum branch
  (pass_ledger.py:471, 2026-12-15), the object attribute branch
  (pass_ledger.py:481, 2026-12-15) and the str branch's except only names
  ValueError (pass_ledger.py:455-456, 2026-12-15) - so a huge int
  (``10**400``) raises ``OverflowError: int too large to convert to float``
  instead of yielding no readings. Public impact: ``decide``
  (pass_ledger.py:593, 2026-12-15) calls ``_readings`` on both snapshots
  (pass_ledger.py:570-571, 2026-12-15), so one huge meter reading crashes
  the keep/revert verdict instead of reverting on "meter did not improve"
  (pass_ledger.py:583, 2026-12-15).
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``_readings(10**400)``, ``_readings({'a': 10**400})``,
  ``_readings([10**400, 1])``, ``_readings(obj with score=10**400)`` all
  raise ``OverflowError: int too large to convert to float`` (2026-12-15);
  ``decide(10**400, 10**400)`` raises the same (2026-12-15). Controls
  green 2026-12-15: ``_readings(5) == {'_value': 5.0}``;
  ``_readings(2.5) == {'_value': 2.5}``; ``_readings(True) == {}``;
  ``_readings(None) == {}``; ``_readings(' 3 ') == {'_value': 3.0}``;
  ``_readings({'a': 5, 'b': True}) == {'a': 5.0}``;
  ``_readings([1, 2, 3]) == {'_value': 6.0}``. Baseline 2026-12-15:
  ``tests/test_pass_ledger.py`` passes with no huge-int case anywhere in
  it (grep 2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail red under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and ``tests/test_pass_ledger.py`` pass;
  (3) revert ``superleader/pass_ledger.py`` byte-identical so the branch
  stays test-only and the ``xfail(strict=True)`` marks keep the suite
  green; (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now; the five huge-int pins fail red now and
  pass green with the patch; full suite green; committed diff is this
  file only (pre-existing harness ``opencode.json`` change excepted, never
  staged); ranked recipe below with a named winner; >= 5 dated lines.

READY-PATCH (apply to ``superleader/pass_ledger.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it
landed):

    --- a/superleader/pass_ledger.py
    +++ b/superleader/pass_ledger.py
    @@ _readings, pass_ledger.py:449-482
         if isinstance(value, bool):
             return {}
         if isinstance(value, (int, float)):
    -        return {prefix or "_value": float(value)}
    +        try:
    +            return {prefix or "_value": float(value)}
    +        except (TypeError, ValueError, OverflowError):
    +            return {}
         if isinstance(value, str):
             try:
                 return {prefix or "_value": float(value.strip())}
    -        except ValueError:
    +        except (ValueError, OverflowError, TypeError):
                 pass
         ...
         if isinstance(value, dict):
             out = {}
             for key, item in value.items():
                 ...
                 if isinstance(item, (int, float)):
    -                out[name] = float(item)
    +                try:
    +                    out[name] = float(item)
    +                except (TypeError, ValueError, OverflowError):
    +                    continue
                 elif isinstance(item, str):
                     try:
                         out[name] = float(item.strip())
    -                except ValueError:
    +                except (ValueError, OverflowError, TypeError):
                         continue
         if isinstance(value, (list, tuple)):
             if value and all(...):
    -            return {prefix or "_value": float(sum(value))}
    +            try:
    +                return {prefix or "_value": float(sum(value))}
    +            except (TypeError, ValueError, OverflowError):
    +                pass
         ...
         if isinstance(item, (int, float)):
    -            out[prefix + name] = float(item)
    +            try:
    +                out[prefix + name] = float(item)
    +            except (TypeError, ValueError, OverflowError):
    +                continue

Ranked recipe (deciding numbers from the measurements above):
1. WINNER - guard each ``float()`` at its own site in
   ``_readings`` and drop the unreadable reading on ``OverflowError``
   (patch above): mirrors ``_finite_number`` (fleet_rate.py, meter.py,
   2026-12-15) and ``_coerce_number`` (zombie.py, 2026-12-15), which
   already catch ``OverflowError`` for the same cast; a dropped reading
   makes ``decide`` see "meter did not improve" (pass_ledger.py:583,
   2026-12-15) and revert, instead of crashing. "Anything else yields no
   readings" (pass_ledger.py:446, 2026-12-15) is the contract a huge int
   already fails to meet.
2. Saturate huge ints to +/-inf, as ``model_filter._as_number``
   (model_filter.py:84-88, 2026-12-15) does - rejected: ``_readings``
   feeds ``decide``'s comparisons (pass_ledger.py:574-578, 2026-12-15),
   and an infinite reading would make a huge waste look like it fell
   (inf > old) or never worsened - the same silent-wrong-answer shape as
   today, with the sign flipped.
3. Widen ``decide`` with a try/except around ``_readings`` - rejected:
   ``decide`` has two call sites (pass_ledger.py:570-571, 2026-12-15)
   and swallowing there would hide other defects and lose the per-reading
   granularity the docstring promises; the coercion helper is the trust
   boundary every caller already funnels through.
4. Reject huge ints at ingestion - rejected: ``pass_ledger`` has no
   ingestion layer distinct from ``_readings``; it is the only chokepoint.
"""

import pytest

from superleader import pass_ledger

HUGE = 10 ** 400


class _HugeAttr:
    """An object carrying a huge-int score attribute."""

    score = HUGE


# --- anchors: pass now, must keep passing after the patch -------------------

def test_anchor_readings_finite_and_junk():
    assert pass_ledger._readings(5) == {"_value": 5.0}
    assert pass_ledger._readings(2.5) == {"_value": 2.5}
    assert pass_ledger._readings(True) == {}
    assert pass_ledger._readings(None) == {}
    assert pass_ledger._readings(" 3 ") == {"_value": 3.0}
    assert pass_ledger._readings({"a": 5, "b": True}) == {"a": 5.0}
    assert pass_ledger._readings([1, 2, 3]) == {"_value": 6.0}


# --- defects: red now, green with the READY-PATCH ---------------------------

@pytest.mark.xfail(strict=True, reason="huge int overflows _readings int/float cast")
def test_readings_huge_int_is_empty():
    assert pass_ledger._readings(HUGE) == {}
    assert pass_ledger._readings(-HUGE) == {}


@pytest.mark.xfail(strict=True, reason="huge int in dict overflows _readings cast")
def test_readings_huge_int_dict_is_empty():
    assert pass_ledger._readings({"a": HUGE}) == {}


@pytest.mark.xfail(strict=True, reason="huge int in list overflows _readings cast")
def test_readings_huge_int_list_is_empty():
    assert pass_ledger._readings([HUGE, 1]) == {}


@pytest.mark.xfail(strict=True, reason="huge int attribute overflows _readings cast")
def test_readings_huge_int_attr_is_empty():
    assert pass_ledger._readings(_HugeAttr()) == {}


@pytest.mark.xfail(strict=True, reason="huge int crashes decide instead of reverting")
def test_decide_huge_int_does_not_crash():
    assert pass_ledger.decide(HUGE, HUGE) == "revert"
    assert pass_ledger.decide({"a": HUGE}, {"a": HUGE}) == "revert"
