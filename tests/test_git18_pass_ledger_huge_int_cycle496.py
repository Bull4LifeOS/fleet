"""Huge-int meters must not crash ``pass_ledger.decide``.

Row t_261215053831c97184 (SL-GOAL study git18, fill23 cycle496). Test-only
carrier; the production fix ships as the READY-PATCH below for the lead to
land, because module paths sit outside a burst seat's brief (git23
``board_backup`` round-1 precedent, 2026-12-15). DECIDED: no separate
``GATES.md`` or ``studies/`` file is committed - the FIRST-GO note lives in
this docstring; the harness ``opencode.json`` edit stays unstaged, never
committed. ``tools/test_study_door.py`` does not exist in this checkout
(2026-12-15, ``tools/`` holds only ``study_freshness_check.py``), so no door
pass is claimed - the STUDY note below is the house substitute.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix,
  15-60 min (brief CHANGE ONLY, Done when, CHECK of cycle496). Done when:
  a row note with evidence (failing test here + commit sha of this file on
  landing, dated sources, ranked recipe) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``superleader/pass_ledger.py`` promises
  in :func:`decide` that "a meter that did not move, worsened, or cannot be
  read at all is reverted, never kept on a guess"
  (``pass_ledger.py:593-607``, read 2026-12-15), and its own pinned test
  ``test_decide_reverts_when_no_improvement_can_be_read``
  (``tests/test_pass_ledger.py:428-434``) encodes that "cannot be read ->
  revert" rule. Gap: ``_readings`` calls bare ``float(...)`` on every
  numeric reading (``pass_ledger.py:453,470,483,496``, read 2026-12-15), so
  an integer too large to convert (``10**400``, e.g. from damaged board or
  census data) raises ``OverflowError`` inside that call and escapes
  :func:`decide` / :func:`record_decision` instead of being treated as an
  unreadable meter and reverted. The str branch catches only ``ValueError``
  and a huge-int *string* saturates to ``inf`` (not ``OverflowError``), so
  only the int/float paths are exposed. The git23 audit flagged
  "pass_ledger huge-int (unscanned)" on 2026-12-15; this row prices it.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``decide(10**400, 1)``, ``decide(-(10**400), 1)``,
  ``decide({"idle_minutes": 10**400}, {"idle_minutes": 1})``,
  ``decide([10**400], [1])`` and ``record_decision(10**400, 1)`` all raise
  ``OverflowError: int too large to convert to float``. Controls green
  2026-12-15: ``decide(10, 8)`` == "keep"; ``decide(None, None)`` ==
  "revert"; ``decide("no reading", "still none") == "revert";
  ``decide(float("inf"), 1) == "keep"`` (a float inf *is* representable, so
  it is read and compared, not rejected). A grep of
  ``tests/test_pass_ledger.py`` (2026-12-15) finds no ``10**``/``Overflow``
  case. Baseline this run: full suite ``5855 passed, 4 skipped, 551
  xfailed`` (2026-12-15).
- PLAN: (1) this carrier first, watch the huge-int pins fail under
  ``--runxfail`` while the anchors pass; (2) apply the READY-PATCH
  temporarily, watch this file and ``tests/test_pass_ledger.py`` pass;
  (3) revert ``superleader/pass_ledger.py`` byte-identical so the branch
  stays test-only and the ``xfail(strict=True)`` marks keep the suite
  green (XPASS(strict) is the signal the patch landed); (4) checker
  sub-agent runs the row CHECK plus the full suite.
- DONE-10/10: anchors pass now (readable meters, unreadable non-numbers);
  the huge-int pins fail red now for ``OverflowError`` and pass green with
  the patch; full suite green with its count below; committed diff is this
  test file only; ranked recipe with a named winner; no new cap, config or
  dependency; stdlib only; >= 5 dated lines.

READY-PATCH (apply to ``superleader/pass_ledger.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/pass_ledger.py
    +++ b/superleader/pass_ledger.py
    @@ after _summary_totals, before _readings @@
    +def _as_float(value):
    +    '''*value* as a float, or None when it cannot be represented as one.
    +
    +    A meter reading too large for a float (a huge int from damaged board
    +    data) is unreadable, not an improvement: catching OverflowError here
    +    keeps decide's "cannot be read -> revert" promise instead of crashing.
    +    '''
    +    try:
    +        return float(value)
    +    except (TypeError, ValueError, OverflowError):
    +        return None
    +
     def _readings(value, prefix=""):
    @@ _readings, pass_ledger.py:452-458 @@
         if isinstance(value, (int, float)):
    -        return {prefix or "_value": float(value)}
    +        reading = _as_float(value)
    +        return {} if reading is None else {prefix or "_value": reading}
         if isinstance(value, str):
    -        try:
    -            return {prefix or "_value": float(value.strip())}
    -        except ValueError:
    -            pass
    +        reading = _as_float(value.strip())
    +        if reading is not None:
    +            return {prefix or "_value": reading}
             totals = _summary_totals([value])
    @@ _readings, pass_ledger.py:469-477 @@
             if isinstance(item, (int, float)):
    -                out[name] = float(item)
    +                reading = _as_float(item)
    +                if reading is not None:
    +                    out[name] = reading
                 elif isinstance(item, dict):
                     out.update(_readings(item, name + "."))
                 elif isinstance(item, str):
    -                try:
    -                    out[name] = float(item.strip())
    -                except ValueError:
    -                    continue
    +                reading = _as_float(item.strip())
    +                if reading is not None:
    +                    out[name] = reading
    @@ _readings, pass_ledger.py:479-483 @@
             if value and all(
                     isinstance(item, (int, float)) and not isinstance(item, bool)
                     for item in value):
    -            return {prefix or "_value": float(sum(value))}
    +            total = _as_float(sum(value))
    +            return {} if total is None else {prefix or "_value": total}
    @@ _readings, pass_ledger.py:495-496 @@
             if isinstance(item, (int, float)):
    -            out[prefix + name] = float(item)
    +            reading = _as_float(item)
    +            if reading is not None:
    +                out[prefix + name] = reading
             elif isinstance(item, dict):

No other line changes: the patch makes every numeric read go through one
guard, so a huge integer is skipped exactly as a non-numeric value already
is, and :func:`decide` then returns "revert" per its pinned rule.

Ranked recipe (deciding evidence from the pins above):
1. WINNER - one ``_as_float`` guard on every numeric read in ``_readings``
   (patch above): an unrepresentable integer is skipped, so the meter is
   "not read" and :func:`decide` reverts (``test_decide_reverts_when_no_improvement_can_be_read``,
   ``tests/test_pass_ledger.py:428-434``), matching the documented contract
   at ``pass_ledger.py:596-601``. Readable keys in the same dict still
   decide (see the mixed-score pin), so no working meter is lost.
2. (rejected) Saturate a huge int to ``+/-inf`` then compare: it turns an
   unreadable reading into a definite huge waste, so ``decide(1, 10**400)``
   would read a worsening and ``decide(10**400, 1)`` a huge improvement -
   keeping a verdict on a number the code cannot actually represent.
3. (rejected) Wrap each of the four ``float(...)`` calls inline: correct
   but repeats the same try/except four times; one helper is the single
   choke point and adds no new dependency.
4. (rejected) Widen only the int/float branch: misses the list-sum and the
   object-attribute reads, which raise the same ``OverflowError``
   (measured above).
5. (rejected) Raise a typed error instead of reverting: violates
   :func:`decide`'s "cannot be read -> revert" promise and crashes callers
   that route damaged board data through a keep-or-revert decision.

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - ``python3 -m pytest -q tests/test_git18_pass_ledger_huge_int_cycle496.py
--runxfail`` gave ``8 failed, 9 passed``; every failure is ``OverflowError``
at ``superleader/pass_ledger.py:453/470/483/496`` and the 9 anchors/note
checks stayed green. With the READY-PATCH temporarily applied,
``tests/test_git18_pass_ledger_huge_int_cycle496.py tests/test_pass_ledger.py
--runxfail`` gave ``81 passed``; patch then reverted
(``git checkout -- superleader/pass_ledger.py``), leaving this file only.
Normal mode on the shipped branch: ``9 passed, 8 xfailed`` for this file;
full suite green (count in the landing report).

## Sources

| Source | Date | What it proved |
|---|---|---|
| `superleader/pass_ledger.py:593-607` | 2026-12-15 | contract: unreadable meter reverts, never kept on a guess |
| `superleader/pass_ledger.py:441-499` | 2026-12-15 | `_readings` calls bare `float(...)` on int/float, dict, list-sum and object reads |
| `tests/test_pass_ledger.py:428-434` | 2026-12-15 | pinned rule: no readable improvement -> revert |
| `tests/test_pass_ledger.py:344-383` | 2026-12-15 | pinned readable-meter behaviour the patch must not change |
| git23 audit note (row t_2612150538386294aa) | 2026-12-15 | flagged "pass_ledger huge-int" as unscanned |
| live probe (this run) | 2026-12-15 | huge int -> OverflowError; readable meters and inf controls green |

## FILES

- tests/test_git18_pass_ledger_huge_int_cycle496.py (new; this carrier, committed)
- superleader/pass_ledger.py (fix; READY-PATCH above, lead lands)
"""

import os
import re
from types import SimpleNamespace

import pytest

from superleader import pass_ledger

PATCH = ("READY-PATCH pending: guard every numeric read in pass_ledger._readings "
         "with one _as_float that returns None on OverflowError "
         "(burst_lander FIX round, cycle496 git18)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)


# --------------------------------------------------------------------------- #
# Anchors: behaviour that must stay green before and after the patch.
# --------------------------------------------------------------------------- #
def test_anchor_bare_numbers_still_keep_and_revert():
    """Anchor: readable bare meters decide as before (lower is better)."""
    assert pass_ledger.decide(10, 8) == "keep"
    assert pass_ledger.decide(8, 10) == "revert"
    assert pass_ledger.decide(8, 8) == "revert"
    assert pass_ledger.decide(2.5, 2.4) == "keep"
    assert pass_ledger.decide(8, 10, higher_is_better=True) == "keep"


def test_anchor_unreadable_non_numbers_revert():
    """Anchor: a value with no readable meter is reverted (the pinned rule)."""
    assert pass_ledger.decide(None, None) == "revert"
    assert pass_ledger.decide({}, {}) == "revert"
    assert pass_ledger.decide("no reading", "still none") == "revert"


def test_anchor_named_readings_and_snapshots_unchanged():
    """Anchor: named waste/score keys and feature snapshots still decide."""
    assert pass_ledger.decide({"idle_minutes": 30}, {"idle_minutes": 12}) == "keep"
    assert pass_ledger.decide({"idle_minutes": 12}, {"idle_minutes": 30}) == "revert"
    assert pass_ledger.decide({"score": 5}, {"score": 9}) == "keep"
    before = [{"feature": "login", "passes": False}]
    gained = [{"feature": "login", "passes": True}]
    assert pass_ledger.decide(before, gained) == "keep"
    assert pass_ledger.decide(gained, before) == "revert"


def test_anchor_readings_helper_is_present():
    """Anchor: the audited helper exists and reports plain readings."""
    assert pass_ledger._readings(4.0) == {"_value": 4.0}
    assert pass_ledger._readings({"idle_minutes": 5}) == {"idle_minutes": 5.0}
    assert pass_ledger._readings(True) == {}


# --------------------------------------------------------------------------- #
# Bug pins: a huge int is unreadable, so decide/record must revert, not crash.
# --------------------------------------------------------------------------- #
@xfail_patch
def test_huge_int_bare_meter_reverts():
    """FOUND BUG: ``decide(10**400, 1)`` must revert, not raise OverflowError."""
    assert pass_ledger.decide(10 ** 400, 1) == "revert"


@xfail_patch
def test_huge_int_negative_bare_meter_reverts():
    """FOUND BUG: ``decide(-(10**400), 1)`` must revert, not raise OverflowError."""
    assert pass_ledger.decide(-(10 ** 400), 1) == "revert"


@xfail_patch
def test_huge_int_dict_meter_reverts():
    """FOUND BUG: a huge int inside a dict meter is unreadable, so revert."""
    assert pass_ledger.decide({"idle_minutes": 10 ** 400},
                              {"idle_minutes": 1}) == "revert"


@xfail_patch
def test_huge_int_nested_dict_meter_reverts():
    """FOUND BUG: a huge int in a nested dict meter is unreadable, so revert."""
    assert pass_ledger.decide({"a": {"idle": 10 ** 400}},
                              {"a": {"idle": 1}}) == "revert"


@xfail_patch
def test_huge_int_list_meter_reverts():
    """FOUND BUG: a list of huge ints sums to an unreadable float, so revert."""
    assert pass_ledger.decide([10 ** 400], [1]) == "revert"


@xfail_patch
def test_huge_int_object_attribute_reverts():
    """FOUND BUG: a huge int on a meter attribute is unreadable, so revert."""
    before = SimpleNamespace(idle_minutes=10 ** 400)
    after = SimpleNamespace(idle_minutes=1)
    assert pass_ledger.decide(before, after) == "revert"


@xfail_patch
def test_record_decision_huge_int_does_not_raise():
    """FOUND BUG: record_decision carries the revert verdict, before 10**400."""
    record = pass_ledger.record_decision(10 ** 400, 1)
    assert record["decision"] == "revert"
    assert record["before"] == 10 ** 400
    assert record["after"] == 1


@xfail_patch
def test_huge_unreadable_key_does_not_block_a_readable_score():
    """An unreadable huge key is skipped; a readable score still decides keep."""
    assert pass_ledger.decide(
        {"idle_minutes": 10 ** 400, "score": 4},
        {"idle_minutes": 5, "score": 9},
    ) == "keep"


# --------------------------------------------------------------------------- #
# Self-checks on the embedded STUDY note.
# --------------------------------------------------------------------------- #
def test_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in __doc__, part


def test_note_has_at_least_five_dated_lines():
    dated = [ln for ln in __doc__.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_note_names_winner_patch_and_sources():
    for token in ("Ranked recipe", "WINNER", "READY-PATCH",
                  "OverflowError", "tests/test_pass_ledger.py:428-434",
                  "## Sources"):
        assert token in __doc__, token


def test_note_has_no_person_or_home_leak():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(__doc__)
    assert not home_re.search(__doc__)


def test_carrier_sits_in_the_tests_tree():
    assert os.path.basename(__file__).startswith("test_git18_pass_ledger_huge_int")
