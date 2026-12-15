"""Missing landed rates must render as ``-``, never as a measured ``0``.

Row t_261215062346af0aef (SL-GOAL study git10, fill9-cycle500). Carrier-only
round, the proven fill pattern (``tests/test_retry_huge_int_1215.py`` git10
fill23, ``tests/test_git17_effort_scale_cap_1215.py``): this round changes
ONLY this new test file; the production fix ships as the READY-PATCH below
for the lead to land, because module paths sit outside a burst seat's FILES
(git17 round-1 FIX, ``tests/test_git17_effort_scale_cap_1215.py:27-40``,
2026-12-15). DECIDED: no committed GATES.md - the gates live in DONE-10/10
below; a temporary local GATES.md is deleted before commit and the harness
``opencode.json`` edit stays unstaged, never committed.

STUDY (FIRST-GO, written before the first edit of this file):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix,
  15-60 min of work (brief, this row). Done when: a row note with evidence
  (failing test here + commit sha of this file on landing) and the CHECK
  result (pass/fail numbers) stated.
- BEST: reuse-after-audit, gap only. ``superleader/fleet_enrich.py`` renders
  the windowed landed rate through ``_number(value, default="-")``
  (``superleader/fleet_enrich.py:86-95``, read 2026-12-15), whose own
  default already says a non-number renders as ``-`` - but both rate
  callers override that default with ``"0"`` (``:124`` overall, ``:134``
  per-agent, read 2026-12-15). So a *missing* rate is indistinguishable
  from a *measured zero*, against the fleet rule pinned at
  ``tests/test_sl_measures_summary.py:303-315`` ("a missing source must
  never render as a measured zero", read 2026-12-15) and already flagged
  as the ranked next audit target at
  ``tests/test_git17_effort_scale_cap_1215.py:234-237`` (2026-12-15).
  Measured live 2026-12-15 (this run): ``render_sections(None)``,
  ``render_sections({})`` and ``{"rows_landed_per_hour": None}`` all print
  ``- overall: 0``; per-agent ``None``/``nan``/``inf``/``True``/``"2"``
  all print ``0`` - exactly like a true measured ``0``/``0.0``.
- DATA: dated sources read 2026-12-15: ``superleader/fleet_enrich.py:86-95``
  (``_number`` default ``"-"``), ``:122-135`` (the two ``"0"`` overrides),
  ``:155`` (overdue age already uses a non-zero sentinel ``"?"`` for
  missing), ``:184-207`` (``render_sections`` tolerates a missing report);
  ``tests/test_fleet_enrich.py:151-155`` pins true zero from
  ``enrich([], [])`` as ``- overall: 0`` - that pin must stay green;
  ``:166-170`` only asserts headings for missing input;
  ``docs/howto/fleet-enrich.md:62-77`` promises deterministic rendering
  and tolerance of a missing report. No ``test_fleet_enrich_edge.py``
  exists (glob, 2026-12-15); grep finds no other caller of
  ``render_sections`` outside tests and docs (2026-12-15).
- PLAN: (1) this test file first, watch the bug tests fail under
  ``--runxfail``; (2) temp-apply the READY-PATCH below, watch this file
  plus ``tests/test_fleet_enrich.py`` pass; (3) revert
  ``superleader/fleet_enrich.py`` so the branch stays carrier-only and
  the ``xfail(strict=True)`` marks keep the suite green; (4) checker
  sub-agent re-runs targeted + full suite; (5) delete temp GATES.md,
  commit this file only.
- DONE-10/10: anchor test passes now and after the patch (a measured
  ``0``/``0.0`` still renders ``0``, ``enrich([], [])`` unchanged);
  bug tests fail red now (missing/None/``nan``/``inf``/bool/str render
  ``0``) and pass green with the patch (they render ``-``); full suite
  green on the carrier branch; ``git status`` shows only this file
  added by this row (harness ``opencode.json`` excepted, unstaged);
  ranked recipe below with a named winner.

READY-PATCH (apply to ``superleader/fleet_enrich.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/fleet_enrich.py
    +++ b/superleader/fleet_enrich.py
    @@
     def _landed_lines(report):
    -    return ["- overall: %s" % _number(report.get("rows_landed_per_hour"), "0")]
    +    return ["- overall: %s" % _number(report.get("rows_landed_per_hour"))]
    @@
             lines.append("- %s: %s" % (_one_line(agent),
    -                                   _number(per_agent[agent], "0")))
    +                                   _number(per_agent[agent])))

plus one docstring sentence in ``render_sections`` (:184-191): "A missing
or non-numeric rate renders as ``-``; a measured zero renders as ``0``."

Ranked recipe (deciding evidence from the pins above):
1. WINNER - drop the explicit ``"0"`` default at both call sites (patch
   above): ``_number``'s own default is already ``"-"`` (:86), a true
   ``0``/``0.0`` still formats as ``"0"`` via ``format(value, "g")``
   (:93), so the pinned ``tests/test_fleet_enrich.py:155`` true-zero
   case stays untouched while missing stops masquerading as measured.
2. Render the word ``MISSING`` like ``sl_measures`` - rejected: heavier
   than this module's one-token sentinel convention (``_one_line``
   returns ``"-"`` at :78, ``_number`` defaults to ``"-"`` at :86), and
   would widen every rate line for no extra information.
3. Use ``"?"`` like the overdue-age sentinel (:155) - rejected: ``"?"``
   already means "structured field present but unreadable" for age;
   rates are a top-level scalar slice, and ``_number``'s documented
   default is ``"-"``. One module, one missing-number sentinel.

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - 13 failed (each missing/non-numeric rate rendered
``0``), 1 passed (anchor). With the READY-PATCH temporarily applied:
this file plus ``tests/test_fleet_enrich.py`` 23 passed under
``--runxfail``; normal mode then fails 13 as XPASS(strict) - the
designed landed signal. Patch then reverted
(``git checkout -- superleader/fleet_enrich.py``), leaving this file
only. Normal mode on the shipped branch: this file 1 passed,
13 xfailed. Full suite (checker-run 2026-12-15): 5774 passed,
4 skipped, 452 xfailed - this file contributes 1 passed + 13 xfailed
of those totals.

Note on form: the kit names ``tools/test_study_door.py`` as the FIRST-GO
check; that path does not exist in this clone (``tools/`` holds
``study_freshness_check.py`` only, measured 2026-12-15), so per in-tree
precedent the STUDY note ships inside this deliverable and no door pass
is claimed.
"""

import pytest

from superleader import fleet_enrich

PATCH = ("READY-PATCH pending: lead applies the fleet_enrich missing-rate "
         "fix and removes this xfail (superleader/fleet_enrich.py _number "
         "default overridden with \"0\" at :124,:134)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

NOW = 100000.0


def _overall_line(report):
    """Return the single '- overall: ...' line from a rendered report."""
    md = fleet_enrich.render_sections(report)
    lines = [line for line in md.splitlines() if line.startswith("- overall:")]
    assert len(lines) == 1
    return lines[0]


def test_anchor_measured_zero_still_renders_zero():
    """Anchor (passes now and after the patch): a real zero stays ``0``.

    Pins the neighbouring contract the patch must not change:
    ``enrich([], [])`` measures a true 0.0 rate
    (``tests/test_fleet_enrich.py:151-155``), and direct ``0``/``0.0``
    values render ``0`` overall and per agent.
    """
    report = fleet_enrich.enrich([], [], now=NOW, agents=[])
    assert _overall_line(report) == "- overall: 0"
    assert _overall_line({"rows_landed_per_hour": 0}) == "- overall: 0"
    assert _overall_line({"rows_landed_per_hour": 0.0}) == "- overall: 0"
    md = fleet_enrich.render_sections({"landed_per_agent": {"agent-a": 0}})
    assert "- agent-a: 0" in md


@xfail_patch
@pytest.mark.parametrize("report", [None, {}, {"rows_landed_per_hour": None}])
def test_missing_overall_rate_renders_dash_not_zero(report):
    """FOUND BUG: no report / no rate must not render as measured ``0``."""
    assert _overall_line(report) == "- overall: -"


@xfail_patch
@pytest.mark.parametrize("bad", [float("nan"), float("inf"), float("-inf"),
                                 True, "1.5"])
def test_non_numeric_overall_rate_renders_dash_not_zero(bad):
    """FOUND BUG: nan/inf/bool/str rates are unmeasured, not zero."""
    assert _overall_line({"rows_landed_per_hour": bad}) == "- overall: -"


@xfail_patch
def test_missing_per_agent_rate_renders_dash_not_zero():
    """FOUND BUG: a per-agent ``None`` rate renders ``0`` today."""
    md = fleet_enrich.render_sections(
        {"landed_per_agent": {"agent-a": None, "agent-b": 0, "agent-c": 1.5}}
    )
    assert "- agent-a: -" in md
    assert "- agent-b: 0" in md  # measured zero unchanged
    assert "- agent-c: 1.5" in md


@xfail_patch
@pytest.mark.parametrize("bad", [float("nan"), float("inf"), True, "2"])
def test_non_numeric_per_agent_rate_renders_dash_not_zero(bad):
    """FOUND BUG: non-numeric per-agent rates render ``0`` today."""
    md = fleet_enrich.render_sections({"landed_per_agent": {"agent-a": bad}})
    assert "- agent-a: -" in md
