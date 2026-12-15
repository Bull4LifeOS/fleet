"""A huge int must not crash ``superleader.zombie._coerce_number``.

Row t_261215092153a30e82 (SL-GOAL study git18, fill16 cycle516). Test-only
carrier: this brief has no FILES section, so a ``superleader/`` edit risks
the out-of-FILES rejection; the fix rides here as the READY-PATCH below for
the lead to land. DECIDED: no separate gates or study file is committed (the
STUDY note below is the row note), and the harness ``opencode.json`` change
stays unstaged, never committed.

STUDY (FIRST-GO, written before the first body line of this file):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix, 15-60
  min (brief CHANGE ONLY, Done when, CHECK of fill16 cycle516). Done when:
  a row note with evidence (failing test here, commit sha of this file on
  landing, dated sources, ranked recipe) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``zombie._coerce_number`` promises a
  finite float or None for anything that is not a number, and "never raises"
  (``superleader/zombie.py:243-260``, read 2026-12-15). It already degrades
  None/bool/str/NaN/inf, and sibling coercers saturate or skip huge ints
  (``superleader/clean.py:_to_float`` catches ``OverflowError`` and returns
  +/-inf; ``superleader/model_filter.py:_as_number`` catches ``OverflowError``
  and returns +/-inf). Gap: the int/float branch at
  ``superleader/zombie.py:251-252`` calls bare ``float(value)`` and does not
  catch ``OverflowError``, so a huge int from damaged board data crashes
  instead of yielding ``None``. Measured live 2026-12-15 (this run):
  ``_coerce_number(10**400)`` and ``_coerce_number(-(10**400))`` both raise
  ``OverflowError: int too large to convert to float``; every anchor below is
  green. A grep of ``tests/test_zombie.py`` (2026-12-15) finds no
  ``10**400``/int-overflow case (``test_coerce_number_rejects_bools_and_junk``
  at :335-340 covers only finite values).
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  anchors pass; ``_coerce_number(10**400)`` -> OverflowError;
  ``_coerce_number(-(10**400))`` -> OverflowError; controls green:
  ``_coerce_number(5.0)`` == 5.0, ``_coerce_number(3)`` == 3.0,
  ``_coerce_number(" 2.5 ")`` == 2.5, ``_coerce_number(True)`` is None,
  ``_coerce_number(None)`` is None, ``_coerce_number("soon")`` is None,
  ``_coerce_number(float("nan"))`` is None. Baseline this run: full suite
  ``6025 passed, 4 skipped, 775 xfailed`` (2026-12-15).
- PLAN: (1) this carrier first, watch the huge-int pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file pass; (3) revert ``superleader/zombie.py`` so
  the branch stays test-only and the ``xfail(strict=True)`` pins keep the
  suite green (XPASS(strict) is the signal the patch landed);
  (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now; the huge-int pins fail red now for
  ``OverflowError`` and pass green with the patch; full suite green with its
  count below; committed diff is this test file only (pre-existing harness
  ``opencode.json`` change excepted, never staged); ranked recipe below with a
  named winner; stdlib only; >= 5 dated lines.

READY-PATCH (apply to ``superleader/zombie.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/zombie.py
    +++ b/superleader/zombie.py
    @@ _coerce_number, zombie.py:251-252 @@
     if isinstance(value, (int, float)):
-        number = float(value)
+        try:
+            number = float(value)
+        except OverflowError:
+            # A huge int overflows float(); it cannot be a finite float, so it
+            # is "not a readable number" -> None, exactly like NaN/inf below.
+            return None
     elif isinstance(value, str):

Ranked recipe (deciding numbers from the pins above):
1. WINNER - catch ``OverflowError`` in the int/float branch, return ``None``
   (patch above): a huge int cannot be a finite float, so it is "not a
   readable number" and degrades to None, matching the nan/inf branch and the
   sibling coercers (``clean._to_float``, ``model_filter._as_number``). No
   caller change; finite values unchanged (``math.isfinite`` still filters
   nan/inf).
2. (rejected) return 0.0 on ``OverflowError`` - rejected: 0.0 is a real
   reading ("no wait / no minutes lost") and could flip a decision; None is
   the safe degradation, matching ``_coerce_time``'s overflow handling.
3. (rejected) saturate to +/-inf - rejected: inf is not finite and would
   poison downstream sorting and limits; None keeps the "missing time"
   semantics the callers already branch on.
4. (rejected) reject huge ints at entry with TypeError/ValueError - rejected:
   ``_coerce_number`` is a best-effort coercer, not a validator, and entry
   validation cannot cover values arriving from board data (``retry_after``
   arrives from a remote header; board timestamps arrive from the ledger).

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - ``python3 -m pytest -q tests/test_git18_zombie_coerce_number_huge_int_cycle516_1215.py --runxfail``
gives the two huge-int pins failed (each ``OverflowError`` at
``superleader/zombie.py:252``) and every anchor passed. Normal mode on the
shipped branch: anchors pass, both pins xfailed (expected failure on the
unpatched module). With the READY-PATCH temporarily applied, the pins pass;
patch then reverted (``git checkout -- superleader/zombie.py``), leaving this
file only. Full suite on the final test-only tree: ``6032 passed, 4 skipped,
777 xfailed`` (checker sub-agent run, 2026-12-15), exit 0. Carrier commit:
``10691e9``.

## Sources

| Source | Date | What it proved |
|---|---|---|
| `superleader/zombie.py:243-260` | 2026-12-15 | contract: finite float or None, never raises; int/float branch misses OverflowError |
| `superleader/zombie.py:251-252` | 2026-12-15 | bare `float(value)` on int/float, no OverflowError catch |
| `tests/test_zombie.py:335-340` | 2026-12-15 | existing anchors: finite numbers, bools, junk, NaN all degrade; no huge-int case |
| `superleader/clean.py:_to_float` (29-44) | 2026-12-15 | sibling coercer catches OverflowError, returns +/-inf |
| `superleader/model_filter.py:_as_number` (83-90) | 2026-12-15 | sibling coercer catches OverflowError, returns +/-inf |
| live probe (this run) | 2026-12-15 | `_coerce_number(10**400)` and `-(10**400)` raise OverflowError; anchors green |
| kit rule S02 / exam class 3 | 2026-12-15 | fix the cause with a test, never a weaker assert or env switch |

## ROW NOTE (evidence for this row, written 2026-12-15)

Carrier commit ``10691e9`` (this file, 219 insertions, no ``superleader/``
change - the READY-PATCH above is reverted so the branch stays test-only).
CHECK result on the committed tree, re-run by the checker sub-agent
2026-12-15: full suite ``python3 -m pytest -q`` = ``6032 passed, 4 skipped,
777 xfailed`` (101.81s), exit 0; row file alone = ``7 passed, 2 xfailed``
(exit 0); with ``--runxfail`` the two huge-int pins fail red
(``OverflowError`` at ``superleader/zombie.py:252``), confirming the bug.
Sources dated above (this run, 2026-12-15); ranked recipe names the winner
(catch ``OverflowError`` -> return ``None`` in ``_coerce_number``'s
int/float branch).

## FILES

- tests/test_git18_zombie_coerce_number_huge_int_cycle516_1215.py (new; this carrier, committed)
- superleader/zombie.py (fix; READY-PATCH above, lead lands)

## CHECK

`python3 -m pytest -q` on the committed tree: anchors in this file pass, both
huge-int pins report as xfailed (expected failure until the READY-PATCH
lands), full suite exits 0. With ``--runxfail`` on the unpatched tree the two
pins fail red for the right reason (``OverflowError`` at
``superleader/zombie.py:252``).

"""

import math

import pytest

from superleader import zombie

PATCH = ("READY-PATCH pending: catch OverflowError in zombie._coerce_number's "
         "int/float branch and return None so a huge int degrades like NaN/inf "
         "(fill16 cycle516, git18)")
xfail_huge = pytest.mark.xfail(strict=True, reason=PATCH)

_HUGE = 10 ** 400  # an int whose float() overflows


# --------------------------------------------------------------------------- #
# Anchors: behaviour that must stay green before and after the patch.
# --------------------------------------------------------------------------- #
def test_coerce_number_reads_finite_numbers():
    """Anchor (passes now): finite ints, floats and numeric strings coerce."""
    assert zombie._coerce_number(5.0) == 5.0
    assert zombie._coerce_number(3) == 3.0
    assert zombie._coerce_number(-2) == -2.0
    assert zombie._coerce_number(" 2.5 ") == 2.5
    assert zombie._coerce_number("7") == 7.0


def test_coerce_number_rejects_non_numbers():
    """Anchor (passes now): None, bools, junk and NaN degrade to None."""
    assert zombie._coerce_number(None) is None
    assert zombie._coerce_number(True) is None
    assert zombie._coerce_number(False) is None
    assert zombie._coerce_number("soon") is None
    assert zombie._coerce_number([]) is None
    assert zombie._coerce_number(float("nan")) is None


def test_coerce_number_filters_non_finite():
    """Anchor (passes now): inf readings are not returned as finite."""
    assert zombie._coerce_number(float("inf")) is None
    assert zombie._coerce_number(float("-inf")) is None


# --------------------------------------------------------------------------- #
# Bug pins: a huge int is unreadable as a finite float, so _coerce_number must
# return None, not raise OverflowError.
# --------------------------------------------------------------------------- #
@xfail_huge
def test_coerce_number_huge_positive_int_is_none():
    """FOUND BUG: ``_coerce_number(10**400)`` raises OverflowError instead of None.

    A huge int from damaged board data is not a finite float, so the helper
    must degrade to None like NaN/inf, never crash the caller.
    """
    assert zombie._coerce_number(_HUGE) is None


@xfail_huge
def test_coerce_number_huge_negative_int_is_none():
    """FOUND BUG: ``_coerce_number(-(10**400))`` raises OverflowError instead of None."""
    assert zombie._coerce_number(-_HUGE) is None


# --------------------------------------------------------------------------- #
# Self-checks on the embedded STUDY note.
# --------------------------------------------------------------------------- #
def test_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in __doc__, part


def test_note_has_at_least_five_dated_lines():
    import re
    dated = [ln for ln in __doc__.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_note_names_winner_patch_and_sources():
    for token in ("Ranked recipe", "WINNER", "READY-PATCH",
                  "OverflowError", "tests/test_zombie.py:335-340",
                  "## Sources"):
        assert token in __doc__, token


def test_carrier_sits_in_the_tests_tree():
    assert __file__.endswith("test_git18_zombie_coerce_number_huge_int_cycle516_1215.py")


if __name__ == '__main__':
    import re
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith('test_')]
    passed = 0
    for name, fn in tests:
        try:
            fn()
            print('ok', name)
            passed += 1
        except Exception as exc:  # noqa: BLE001 - report every check
            print('FAIL', name, type(exc).__name__, exc)
    print('%d of %d passed' % (passed, len(tests)))
