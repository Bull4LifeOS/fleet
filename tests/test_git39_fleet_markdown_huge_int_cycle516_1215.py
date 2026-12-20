"""READY-PATCH carrier: ``fleet_markdown`` crashes on out-of-float-range integers.

Row t_261215092257d03622 (SL-GOAL study git39, fill16 cycle516, 2026-12-15).
This redo answers the burst_lander FIX (round 1, 2026-12-15): the previous
turn's commit ``ae0983b`` edited ``superleader/fleet_data.py`` (and another
row's test file), files this brief does not allocate, so it was sent back.
DECIDED: change form, keep scope - land ONLY this test file; every
production file stays byte-unchanged on this branch (verified against HEAD
``85dc534``), and the module fix rides below as the READY-PATCH for a code
row whose FILES name ``superleader/fleet_markdown.py``. No GATES.md is
committed (a local one was used during the run and deleted before commit).

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix, or
  one study question to dated sources and a ranked recipe; 15-60 min with
  sub-agents; row note with evidence and a stated CHECK result. The four
  blocked HELP rows on other seats are lander-side escapes: not touched.
- BEST: reuse-after-audit, gap only. The huge-int class is already pinned
  for its siblings (tests/test_fleet_html_edge.py:263-275 pins the identical
  ``_fmt_num`` guard in ``fleet_html``; meter.py:23-39 and
  fleet_rate.py:27-41 wrap ``float(value)``). The gap is the markdown twin:
  ``superleader/fleet_markdown.py`` *is* the same renderer family (same
  ``_find``/``_collect_*`` shapes) but its ``_fmt_num`` (fleet_markdown.py:
  432-437) calls ``format(value, "g")`` unguarded and its ``_finite_number``
  (fleet_markdown.py:80-91) rejects non-finite *floats* but not an int too
  large for float. Probed live 2026-12-15 (stdlib, direct calls):
  ``fleet_markdown._fmt_num(10**400)`` raises ``OverflowError: int too
  large to convert to float`` while ``fleet_html._fmt_num(10**400)``
  returns the exact 401-digit decimal text; the crash reaches the public
  entry ``fleet_markdown.render`` through three inputs - ``idle_minutes``
  (line 517), a landed dict value (line 529) and a landed scalar (line
  544) - because ``render`` wraps no collector in a ``_collect_safely``
  (contrast fleet_html.render:468-471), and a huge event ``t`` also reaches
  the span division ``(max(ts) - min(ts)) / 3600.0`` (line 457) because
  ``_finite_number(10**400)`` returns the value unchanged, breaking that
  helper's own docstring promise (fleet_markdown.py:83-84). A lead whose
  fleet report carries one oversized idle value or event timestamp loses
  the whole markdown report instead of the one bad number.
- DATA: dated sources read 2026-12-15 - fleet_markdown.py (full file,
  580+ lines); fleet_html.py:394-407 (guarded twin, docstring names the
  exact defect); meter.py:23-39 and fleet_rate.py:27-41 (the reuse shapes);
  tests/test_fleet_markdown_edge.py:294-308 (``test_boundary_numbers_
  render`` pins ``10 ** 30`` only - ``format(10**30, "g")`` = "1e+30"
  stays inside float range, so the existing boundary pin never crosses
  1.8e308) and :214-235 (NaN/inf/bool ``t`` are skipped; no huge int
  anywhere: ``grep -rn '10 \\*\\* [0-9]\\{3,\}' tests/*.py`` returns zero
  fleet_markdown hits). ``_to_number`` (fleet_markdown.py:340-357) passes a
  huge int through unchanged (``isinstance(10**400, int)`` is true).
- PLAN: (1) this carrier first, watch the 4 defect pins fail (raise
  OverflowError) under ``--runxfail`` while the 3 anchors pass; (2) apply
  the READY-PATCH below temporarily, watch this file pass 7/7 under
  ``--runxfail`` and the markdown edge suite stay green; (3) revert
  ``superleader/fleet_markdown.py`` so the branch stays test-only and the
  ``xfail(strict=True)`` marks keep the suite green (XPASS(strict) in
  normal mode is the signal the patch landed); (4) checker sub-agent runs
  the full suite.
- DONE-10/10: 3 anchors pass now; 4 defect tests xfail(strict) now and pass
  green with the patch; ranked recipe with named winner and deciding
  numbers; >=5 dated lines above; production files byte-unchanged on this
  branch; full suite green; committed diff is this file plus nothing else
  (the pre-existing unstaged harness ``opencode.json`` edit is measured as
  a pre-existing change and never staged - DECIDED, per the precedent in
  studies/own-wave18-other-rows-1210.md).

READY-PATCH (apply to ``superleader/fleet_markdown.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) in normal mode is the
signal it landed):

    --- a/superleader/fleet_markdown.py
    +++ b/superleader/fleet_markdown.py
    @@ _fmt_num, fleet_markdown.py:432-437
     def _fmt_num(value):
         if isinstance(value, bool):
             return str(value)
         if isinstance(value, (int, float)):
    -        return format(value, "g")
    +        try:
    +            return format(value, "g")
    +        except Exception:  # noqa: BLE001 - huge int: use exact decimal text
    +            return _safe_str(value)
         return _safe_str(value)
    @@ _finite_number, fleet_markdown.py:86-91
         if isinstance(value, bool) or not isinstance(value, (int, float)):
             return None
         if isinstance(value, float) and not _math.isfinite(value):
             return None
    +    if isinstance(value, int):
    +        try:
    +            float(value)
    +        except Exception:  # noqa: BLE001 - out-of-float-range int is not a stamp
    +            return None
         return value

    Mirrors the already-landed sibling shapes verbatim: the try/except of
    fleet_html.py:402-407 and the float-conversion guard of
    meter.py:36-39. A huge int now renders as its exact decimal text (the
    html twin already does) and is skipped as an event stamp (as NaN/inf/
    bool already are), so one oversized value costs one number, not the
    report. Every other value keeps its exact old code path.

Ranked recipe (deciding numbers from the live probes 2026-12-15):
1. WINNER - the two-guard patch above. Today ``render({"idle_minutes":
   {"a": 10**400}})`` raises ``OverflowError`` after 3 measured public
   inputs (idle dict, landed dict value, landed scalar) and
   ``render`` with a huge event ``t`` raises at the span division; with
   the patch all 4 render exactly (verified by temporarily applying it:
   7/7 pass under ``--runxfail``, then reverted). Four existing pins stay
   green, including ``test_boundary_numbers_render`` (``10 ** 30`` still
   renders "1e+30" - inside float range the guard changes nothing).
2. Reuse: call ``meter._finite_number``/``fleet_rate._finite_number``
   instead of patching the local helper. REJECTED - those return
   ``float(value)`` for every accepted input, so int stamps would become
   floats module-wide (a type change beyond the crash fix; class 11); the
   local guard keeps ``0`` an int. No test pinned.
3. Wrap ``render``'s body in one ``_collect_safely`` like fleet_html.
   REJECTED - it converts the crash into a silently wrong report (a
   missing "Rows landed per hour" section reads as "none"), which is how
   the html twin's lander section already degrades; the guard fixes the
   cause instead of hiding it (H03). No test pinned.
4. Strip oversized values in ``_to_number``. REJECTED - ``_to_number``
   feeds formatting, and stripping there loses the exact value the
   winning patch preserves as text. No test pinned.

RESULTS (measured 2026-12-15, this run): on the shipped (unpatched) tree,
``python3 -m pytest -q tests/test_git39_fleet_markdown_huge_int_cycle516_1215.py``
= 3 passed, 4 xfailed; ``--runxfail`` on the same file = 3 passed,
4 failed (each defect test dies with ``OverflowError``). With the
READY-PATCH temporarily applied: 7 passed under ``--runxfail``; in normal
mode the 4 defect tests XPASS(strict) = FAILED, the documented
landed-patch signal. Patch reverted (``git checkout
superleader/fleet_markdown.py``, tree verified byte-identical to HEAD
``85dc534``). Full suite (checker sub-agent re-run 2026-12-15): see the
row's CHECK line; the landing commit carries the numbers.

UPDATE 2026-12-20 (row t_261220200608baff10): ``superleader/fleet_html.py``
was retired, so its sibling anchor and the twin comparison above were
removed with it; the markdown anchors and the 4 xfail defect pins are
unchanged (the counts in the dated RESULTS paragraph above describe that
2026-12-15 run, one anchor more than today's file).

CHECK (row): pytest on this file, the markdown edge suites, and the full
suite, run 2026-12-15 - numbers pasted on the row and in the commit
message.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest

from superleader import fleet_markdown

HUGE = 10 ** 400
DECIMAL_TEXT = str(HUGE)


def _heading_lines(md):
    return [line for line in md.splitlines() if line.startswith("## ")]


def _section(md, heading):
    """Return the text between ``heading`` and the next heading."""
    rest = md.split(heading, 1)[1]
    return rest.split("## ", 1)[0]


# --------------------------------------------------------------------------- #
# Anchors -- correct before and after the fix
# --------------------------------------------------------------------------- #


def test_anchor_render_normal_report_unchanged():
    """Anchor: a normal report renders its four sections and values."""
    md = fleet_markdown.render({
        "idle_minutes": {"agent-a": 4.0},
        "rows_landed_per_hour": 3.0,
    })
    assert _heading_lines(md) == list(fleet_markdown.SECTION_HEADINGS)
    assert "- agent-a: 4 minutes" in md
    assert _section(md, "## Rows landed per hour").strip() == "3"


def test_anchor_fmt_num_in_range_formats_with_g():
    """Anchor: in-range values keep the exact old 'g' formatting."""
    assert fleet_markdown._fmt_num(10 ** 30) == "1e+30"
    assert fleet_markdown._fmt_num(2.5) == "2.5"
    assert fleet_markdown._fmt_num(-0.0) == "-0"
    assert fleet_markdown._fmt_num(True) == "True"
    assert fleet_markdown._fmt_num("soon") == "soon"


# --------------------------------------------------------------------------- #
# Defects -- RED on the unmodified module, GREEN after its named fix
# --------------------------------------------------------------------------- #


@pytest.mark.xfail(strict=True, reason="fleet_markdown._fmt_num unguarded format() on huge int")
def test_fmt_num_huge_int_returns_decimal_text():
    """Defect: 10**400 must format as exact text, not raise OverflowError."""
    assert fleet_markdown._fmt_num(HUGE) == DECIMAL_TEXT


@pytest.mark.xfail(strict=True, reason="idle_minutes huge int crashes render")
def test_render_idle_minutes_huge_int_does_not_crash():
    """Defect: a huge idle value must render as text, not kill the report."""
    md = fleet_markdown.render({"idle_minutes": {"agent-a": HUGE}})
    assert _heading_lines(md) == list(fleet_markdown.SECTION_HEADINGS)
    assert "- agent-a: %s minutes" % DECIMAL_TEXT in md


@pytest.mark.xfail(strict=True, reason="landed scalar huge int crashes render")
def test_render_landed_scalar_huge_int_does_not_crash():
    """Defect: a huge landed-per-hour scalar must render as text."""
    md = fleet_markdown.render({"rows_landed_per_hour": HUGE})
    assert _section(md, "## Rows landed per hour").strip() == DECIMAL_TEXT


@pytest.mark.xfail(strict=True, reason="huge event t crashes the rate span division")
def test_render_huge_event_timestamp_skipped_in_rate():
    """Defect: a huge event t must be skipped, as NaN/inf/bool already are."""
    md = fleet_markdown.render({
        "events": [
            {"kind": "row_done", "t": 0},
            {"kind": "row_done", "t": 3600},
            {"kind": "row_done", "t": HUGE},
        ],
    })
    # Three row_done events; the huge stamp is skipped, the 0..3600 span
    # stands, so the rate is 3 over one hour.
    assert _section(md, "## Rows landed per hour").strip() == "3"


if __name__ == '__main__':
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith('test_')]
    for name, fn in tests:
        fn()
        print('ok', name)
    print('%d of %d passed' % (len(tests), len(tests)))