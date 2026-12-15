"""Idle-minutes ``inf`` leak in ``superleader.fleet_markdown._to_number``.

Row t_261215085505c1669e (SL-GOAL study git17, fill9 cycle514, 2026-12-15).
Change: audit one fleet-repo tool/module to a failing test and a fix (brief:
audit one fleet-repo tool/module to a failing test and a fix, or one study
question to dated sources and a ranked recipe; 15-60 min with sub-agents).
Land ONLY this test file; every production file stays byte-unchanged on this
branch, and the module fix rides below as the READY-PATCH for a code row
whose FILES names superleader/fleet_markdown.py. No GATES.md is committed (a
local one was used during the run and deleted before commit).

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (the failing test here, the commit sha
  of this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. The idle-minute renderer already guards
  its siblings: ``fleet_rate._finite_number`` (fleet_rate.py:27-41) and
  ``meter._finite_number`` (meter.py:23-39) reject non-finite floats,
  ``pass_ledger._summary_totals`` now rejects a non-finite idle figure at its
  ``float()`` site (git43, cycle516), and ``fleet_markdown._finite_number``
  (fleet_markdown.py:80-91) rejects non-finite floats. The gap:
  ``_to_number`` (fleet_markdown.py:340-357) calls ``float(value)`` on a
  decimal string whose ``float()`` overflow saturates to ``inf`` without
  raising (``float("9"*400 + ".5")`` -> inf, measured 2026-12-15), and the
  ``except ValueError`` never fires, so ``inf`` leaks into the idle-minutes
  line of the rendered report (``- agent-a: inf minutes``). ``_fmt_num``
  then formats it as ``format(inf, "g")`` == "inf". A fleet report whose idle
  minutes arrives as a huge-digit decimal string loses its idle figure to
  ``inf`` instead of degrading to readable text.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``fleet_markdown._to_number("9"*400 + ".5")`` -> inf (finite False);
  ``_to_number("15")`` -> 15, ``_to_number("2.5")`` -> 2.5,
  ``_to_number("9"*400)`` -> the exact 400-digit int (int branch untouched),
  ``_to_number(10**400)`` -> the exact huge int, ``_to_number("nope")`` ->
  "nope"; ``_collect_idle({"idle_minutes": {"agent-a": "9"*400 + ".5"}})``
  -> {"agent-a": inf}; and ``render({"idle_minutes":
  {"agent-a": "9"*400 + ".5"}})`` renders "- agent-a: inf minutes" (inf in
  the markdown). Controls green now: the int branch, the unconvertible
  branch, and in-range strings keep their exact old paths; a normal report
  still renders its four sections and values. Baseline 2026-12-15: no
  existing test pins ``_to_number`` on a non-finite overflow (grep of tests/
  for "_to_number" returns no defect pin); full suite green on the unpatched
  tree (6025 passed, 4 skipped, 775 xfailed, exit 0).
- PLAN: (1) this carrier first, watch the defect pins fail (return inf /
  render "inf") under ``--runxfail`` while anchors pass; (2) apply the
  READY-PATCH below temporarily, watch this file pass and the markdown edge
  suite stay green; (3) revert superleader/fleet_markdown.py so the branch
  stays test-only and the xfail(strict=True) marks keep the suite green
  (XPASS(strict) in normal mode is the signal the patch landed);
  (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now (15, 2.5, 400-digit int, huge int, "nope",
  normal idle, normal render); the three idle-inf defect pins fail red now
  and pass green with the patch; finite/unconvertible values keep their exact
  old code paths (no behaviour change); _math is already imported
  (fleet_markdown.py:10) so the fix needs no new import; >= 5 dated source
  lines above; production files byte-unchanged on this branch; full suite
  green on the carrier; committed diff is this file only (the pre-existing
  unstaged harness opencode.json change is never staged, per the git39/git43
  precedent).

READY-PATCH (apply to superleader/fleet_markdown.py, then remove the
xfail(strict=True) marks below - XPASS(strict) in normal mode is the signal
it landed):

    --- a/superleader/fleet_markdown.py
    +++ b/superleader/fleet_markdown.py
    @@ _to_number, fleet_markdown.py:348-351
         if isinstance(value, str):
             try:
                 if "." in value:
-                    return float(value)
+                    number = float(value)
+                    if not _math.isfinite(number):
+                        return value   # an overflow to inf/nan is not a usable number
+                    return number
                 return int(value)

    _math is already imported (fleet_markdown.py:10, ``math as _math``), so no
    new import is needed. A non-finite figure now renders as its original
    text instead of ``inf``, matching the module's existing ``except ValueError:
    return value`` convention for unconvertible strings; every finite and
    unconvertible value keeps its exact old code path.

Ranked recipe (deciding numbers from the live probes above):
1. WINNER - reject a non-finite float at the ``float()`` site and return the
   original value (patch above): one guard, no caller changes, no new import
   (_math already imported), finite values unchanged (15 -> 15, 2.5 -> 2.5),
   huge-digit text stays readable instead of becoming ``inf``.
2. Return 0.0 for a non-finite figure - rejected: 0.0 is a real reading
   ("no idle") and could flip a displayed value into a measured zero, the
   behaviour change the house rule forbids.
3. Wrap _collect_idle / render in a try that drops the agent - rejected:
   hides the cause and loses the whole agent's idle line instead of fixing
   the conversion (H03: fix the cause, don't degrade around it).
4. Reject at the _fmt_num boundary - rejected: _to_number feeds _fmt_num and
   other collectors; the leak belongs at the single conversion site.

RESULTS (measured 2026-12-15, this run): this file alone = 4 passed,
3 xfailed in normal mode (anchors green; the three idle-inf pins xfail =
red demonstrated on the unpatched module), and 3 failed, 4 passed under
``--runxfail`` (each defect test dies with the inf leak). With the
READY-PATCH temporarily applied: 7 passed under ``--runxfail`` (pins pass
green) and XPASS(strict) in normal mode = the documented landing signal.
Patch then reverted (``git checkout superleader/fleet_markdown.py``; tree
verified byte-identical to HEAD apart from this file). Full suite
(checker run): ``python3 -m pytest -q`` -> 6029 passed, 4 skipped, 778
xfailed, exit 0 (baseline on the unpatched tree without this file:
6025 passed, 4 skipped, 775 xfailed, exit 0 - this file adds exactly its
4 anchors and 3 pins, no existing test touched).

CHECK (row): pytest on this file and the full suite, run 2026-12-15 -
this file: 4 passed, 3 xfailed (normal mode); full suite: 6029 passed,
4 skipped, 778 xfailed, exit 0. Numbers pasted on the row and in the
commit message.
"""

import pytest

from superleader import fleet_markdown

HUGE_STR = "9" * 400 + ".5"
HUGE_INT = 10 ** 400


# --------------------------------------------------------------------------- #
# Anchors -- correct before and after the fix
# --------------------------------------------------------------------------- #


def test_to_number_in_range_keeps_old_paths():
    """Anchor: in-range strings and ints keep their exact old code paths."""
    assert fleet_markdown._to_number("15") == 15
    assert fleet_markdown._to_number("2.5") == 2.5
    assert fleet_markdown._to_number("9" * 400) == int("9" * 400)  # int branch, no dot
    assert fleet_markdown._to_number(HUGE_INT) == HUGE_INT   # int passthrough


def test_to_number_unconvertible_returns_itself():
    """Anchor: an unconvertible string returns itself (text, never inf)."""
    assert fleet_markdown._to_number("nope") == "nope"


def test_collect_idle_normal_unaffected():
    """Anchor: a normal idle-minutes dict still collects finite values."""
    assert fleet_markdown._collect_idle({"idle_minutes": {"agent-a": 4.0}}) == {
        "agent-a": 4.0
    }


def test_render_normal_report_unchanged():
    """Anchor: a normal report renders its four sections and idle value."""
    md = fleet_markdown.render({"idle_minutes": {"agent-a": 4.0}, "rows_landed_per_hour": 3.0})
    assert md.count("## ") == len(fleet_markdown.SECTION_HEADINGS)
    assert "- agent-a: 4 minutes" in md


# --------------------------------------------------------------------------- #
# Defects -- RED on the unmodified module, GREEN after its named fix
# --------------------------------------------------------------------------- #


@pytest.mark.xfail(
    strict=True,
    reason="_to_number lets float() overflow to inf on a huge-digit decimal string",
)
def test_to_number_huge_decimal_string_not_inf():
    """Defect: a huge-digit decimal string must not become ``inf``."""
    assert fleet_markdown._to_number(HUGE_STR) == HUGE_STR


@pytest.mark.xfail(
    strict=True,
    reason="idle inf leaks into _collect_idle's output",
)
def test_collect_idle_huge_decimal_string_not_inf():
    """Defect: _collect_idle must not return an inf idle figure."""
    assert fleet_markdown._collect_idle({"idle_minutes": {"agent-a": HUGE_STR}}) == {
        "agent-a": HUGE_STR
    }


@pytest.mark.xfail(
    strict=True,
    reason="render writes inf into the idle-minutes markdown line",
)
def test_render_idle_huge_decimal_string_not_inf():
    """Defect: the rendered idle-minutes line must not contain ``inf``."""
    md = fleet_markdown.render({"idle_minutes": {"agent-a": HUGE_STR}})
    assert "inf" not in md.lower()
