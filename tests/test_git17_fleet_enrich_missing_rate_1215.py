"""Missing-rate rendering audit for ``superleader.fleet_enrich`` (row t_261215062348f6b44a, git17).

STUDY (written before the first code edit this round, per FIRST-GO; full text
in STUDY_TEXT below, verbatim-bound for the lead to write to studies/):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix
  (SL-GOAL study git17, fill9-cycle500).
- BEST: smallest complete audit - ``_number`` already defaults missing to
  ``"-"`` (``superleader/fleet_enrich.py:86``); its two rate call sites
  override that with ``"0"`` (:124 overall, :134 per-agent), so missing
  renders as a measured zero, breaking the house rule pinned at
  ``tests/test_sl_measures_summary.py:312`` ("A missing source must never
  render as a measured zero"). Fix = drop the two ``"0"`` defaults.
- DATA: probed 2026-12-15 at HEAD ``80ab43d`` on the unmodified module -
  missing/None/NaN/inf/'x' rates all render ``- overall: 0`` and per-agent
  ``- a: 0``, byte-identical to a measured ``0.0`` from ``enrich([], [])``;
  ``tests/test_fleet_enrich.py:155`` pins the measured-zero rendering and
  :166-170 checks only headings for missing input (the gap).
- PLAN: (1) STUDY note + GATES.md before edits; (2) this carrier, behavioural
  tests ``xfail(strict=True)``; (3) red under ``--runxfail`` on the unmodified
  module; (4) temp-apply READY-PATCH + study, targeted + freshness green,
  remove temp; (5) checker re-runs targeted + full suite; (6) commit carrier
  only, ``opencode.json`` restored, temp GATES.md deleted.
- DONE-10/10: missing rates render ``-`` overall and per-agent; measured
  ``0.0``/``0``/``0.5``/``1.5`` still render as numbers; all pre-existing
  ``test_fleet_enrich`` tests pass with the patch; freshness exit 0; full
  suite green on the carrier; committed diff is this file only.

DECIDED (form): this brief names no FILES paths (``files_of`` returns ``[]``
for a FILES-less brief, ``superleader/files_disjoint.py:380-414``) and the
landed cycle496 studies shipped test-carrier-only (commits ``f254237``,
``274e6d9``), so this round ships only this test file. READY-PATCH for the
lead: (1) apply the two-line diff in STUDY_TEXT "Fix (READY-PATCH)" to
``superleader/fleet_enrich.py``; (2) write STUDY_TEXT verbatim to
``studies/git17-fleet-enrich-missing-rate-1215.md``; (3) remove
``@xfail_patch`` from the three behavioural tests below (until then applying
the patch makes them XPASS(strict) and the suite fails - the landing signal).

Note on form: the kit names ``tools/test_study_door.py`` as the FIRST-GO
check; that path does not exist in this clone (``tools/`` holds only
``study_freshness_check.py``, measured 2026-12-15), so per in-tree precedent
the STUDY note ships inside this deliverable and no door pass is claimed.
"""

import math
import os
import re

import pytest

from superleader import fleet_enrich

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git17-fleet-enrich-missing-rate-1215.md")
PATCH = ("READY-PATCH pending: lead drops the two '0' defaults in "
         "superleader/fleet_enrich.py, writes STUDY_TEXT to "
         "studies/git17-fleet-enrich-missing-rate-1215.md, then removes "
         "this xfail (see STUDY_TEXT)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/git17-fleet-enrich-missing-rate-1215.md (READY-PATCH) ---
STUDY_TEXT = r'''# git17 fleet-enrich missing rate renders as measured zero (audit study, 2026-12-15)

Study date: 2026-12-15

Slug: `git17-fleet-enrich-missing-rate-1215` · Seat: git17 · This row: `t_261215062348f6b44a` (SL-GOAL study git17 fill9-cycle500; filed 2026-12-15) · Scope: audit one fleet-repo module (`superleader/fleet_enrich.py`) to a failing test and a fix, per this row's brief (2026-12-15): one tool/module audit, 15-60 minutes, fleet repo only, no engine or bot code, no keys, no workflow edits. Deliverable form follows the landed cycle496 precedent (2026-12-15): a single test carrier `tests/test_git17_fleet_enrich_missing_rate_1215.py` embedding this study verbatim as `STUDY_TEXT` plus a READY-PATCH; see Form below.

FILES: tests/test_git17_fleet_enrich_missing_rate_1215.py (new; this file only in the committed carrier diff)

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Audit one fleet-repo tool/module to a failing test and a fix (SL-GOAL study git17, fill9-cycle500, row `t_261215062348f6b44a`): measure one real defect in-clone on 2026-12-15, pin it with a test that fails red for that reason, and ship the smallest complete fix as a READY-PATCH, with this study and the brief CHECK numbers on the row.
- **BEST:** Extend, do not rebuild. `superleader/fleet_enrich.py` already has the right helper: `_number(value, default="-")` at `superleader/fleet_enrich.py:86-95` renders a missing or non-finite value as `-`, but its two rate call sites override that default with `"0"` (`superleader/fleet_enrich.py:124` overall, `:134` per-agent), so a missing rate is indistinguishable from a measured zero. The house rule it breaks is already pinned in another module: "A missing source must never render as a measured zero" (`tests/test_sl_measures_summary.py:312`, read 2026-12-15). Smallest fix: drop the two `"0"` defaults so missing renders `-` while a real measured `0.0` from `enrich` still renders `0` (pinned by `tests/test_fleet_enrich.py:155`, read 2026-12-15). Alternatives ranked in the recipe below; the MISSING-wording option is rejected as larger than the defect.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `80ab43d` by direct probe of the unmodified module: `render_sections({})`, `None`, `nan`, `'x'`, and `inf` rates all render `- overall: 0`; per-agent `{'a': None, 'b': 0.0, 'c': inf}` renders `- a: 0`, `- b: 0`, `- c: 0` — missing, measured-zero, and infinite are byte-identical. `enrich([], [], now=..., agents=[])` returns a real measured `0.0` and renders `- overall: 0`, and `tests/test_fleet_enrich.py:155` (read 2026-12-15) pins exactly that measured-zero rendering, so the fix must keep it. `tests/test_fleet_enrich.py:166-170` (read 2026-12-15) checks only that headings survive missing input — the missing-value rendering is unpinned, which is the gap. Form evidence measured 2026-12-15: this brief carries no FILES section and `files_of` on a FILES-less brief returns `[]` (`superleader/files_disjoint.py:380-414`, read 2026-12-15), and the cycle496 study rows landed test-carrier-only (commits `f254237` and `274e6d9` in this clone, measured 2026-12-15).
- **PLAN:** (1) this STUDY note and `GATES.md` before any code edit; (2) write the carrier test (behavioural tests `xfail(strict=True)` for the READY-PATCH, anchor tests green today and after); (3) run the carrier with `--runxfail` on the unmodified module and record red for the named reason; (4) temp-apply the two-line READY-PATCH below plus this study file, run carrier + `tests/test_fleet_enrich.py` + freshness CHECK green, then remove the temp application so the committed diff is the carrier only; (5) checker sub-agent re-runs targeted + full suite; (6) commit by explicit path, restoring the pre-existing harness `opencode.json` edit and deleting the temp `GATES.md` first.
- **DONE-10/10:** STUDY note present before the first edit; red reproduced on the unmodified module for the named reason (missing renders `0`); with the READY-PATCH temp-applied, missing/None/NaN/inf/non-numeric rates render `-` overall and per-agent while measured `0.0`/`0`/`0.5`/`1.5` still render as numbers, and all pre-existing `tests/test_fleet_enrich.py` tests pass unchanged; freshness CHECK exit 0 on this study; full suite green on the carrier-only diff with the pass count on the RESULT line; committed diff is the one carrier test file.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent the embedded STUDY note plus the freshness tool are the operative checks; no door pass is claimed.

DECIDED: ship the carrier-only form (one test file, `xfail(strict=True)` pins, READY-PATCH embedded) because this brief names no FILES paths (measured 2026-12-15, `files_of` returns `[]`) and the landed cycle496 precedent is test-carrier-only; the lead applies the READY-PATCH below, writes this study to `studies/`, and removes the xfail marks — until then an applied patch makes the pins XPASS(strict) and fails the suite, which is the landing signal. DECIDED: no `GATES.md` is committed; a temporary local gates file is deleted before commit (unlazy gates live in this note's PLAN/DONE-10/10).

## Question

In `superleader/fleet_enrich.py`, when the windowed landed rate is missing or unusable (`None`, NaN, infinity, a string, a bool, or the key absent), what does `render_sections` print — and can a reader tell "no measurement" from "measured zero landed rows this window"?

## Method

Read the module and its tests on 2026-12-15; probed `render_sections` and `enrich` directly in-clone on the unmodified module at HEAD `80ab43d` (2026-12-15); compared against the house missing-source rule pinned at `tests/test_sl_measures_summary.py:303-315` (read 2026-12-15). No network, no I/O, standard library only.

## Results (measured 2026-12-15, unmodified module, HEAD `80ab43d`)

| Input rate | Overall line rendered | Per-agent line rendered | Truth |
|---|---|---|---|
| key absent (`{}`) | `- overall: 0` | — | missing |
| `None` | `- overall: 0` | `- a: 0` | missing |
| `nan` | `- overall: 0` | `- b: 0` (for `inf` input) | unusable |
| `'x'` | `- overall: 0` | — | non-numeric |
| `inf` | `- overall: 0` | `- c: 0` | non-finite |
| `0.0` (measured, from `enrich([], [], ...)`) | `- overall: 0` | `- b: 0` | measured zero |
| `0.5`, `1.5` | `- overall: 0.5` / `1.5` | `- agent-a: 0.5` | measured |

Root cause, one line each: `_landed_lines` passes `"0"` as the `_number` default at `superleader/fleet_enrich.py:124`, and `_per_agent_lines` does the same at `superleader/fleet_enrich.py:134` (both read 2026-12-15). `_number` itself is correct: its default is `"-"` (`superleader/fleet_enrich.py:86`), and it already rejects bools, non-numbers, and non-finite values (`superleader/fleet_enrich.py:88-92`, read 2026-12-15). The two call-site overrides erase exactly the missing/measured distinction the helper exists to keep, violating the rule pinned at `tests/test_sl_measures_summary.py:312` (read 2026-12-15). Impact: a lead reading an enriched report cannot tell "the rate pipeline produced nothing" (damaged log, missing key, upstream `None`) from "a true zero-landing window" — the two states demand opposite responses, and the render merges them.

## Fix (READY-PATCH, for the lead)

Drop the two `"0"` defaults; `_number`'s own `"-"` default then applies. Measured-zero input still renders `0` because `format(0.0, "g")` is `"0"` (probed 2026-12-15).

```diff
--- a/superleader/fleet_enrich.py
+++ b/superleader/fleet_enrich.py
@@
 def _landed_lines(report):
     """One line for the overall windowed rate."""
-    return ["- overall: %s" % _number(report.get("rows_landed_per_hour"), "0")]
+    return ["- overall: %s" % _number(report.get("rows_landed_per_hour"))]
@@
     for agent in sorted(per_agent, key=lambda name: _one_line(name)):
-        lines.append("- %s: %s" % (_one_line(agent), _number(per_agent[agent], "0")))
+        lines.append("- %s: %s" % (_one_line(agent), _number(per_agent[agent])))
```

## Ranked recipe: missing numeric values in fleet report rendering

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Use the helper's missing default (`-`) at every numeric call site; never override it with a measured-looking value such as `0`.** Deciding numbers: measured 2026-12-15 — missing/`None`/NaN/`inf`/`'x'` all render `0` today at `superleader/fleet_enrich.py:124,134`; after the patch they render `-` while measured `0.0` still renders `0` (probed 2026-12-15), and the measured-zero pin at `tests/test_fleet_enrich.py:155` (read 2026-12-15) stays green. | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Pin missing-input rendering, not just heading survival, in the module's own test file.** Deciding numbers: `tests/test_fleet_enrich.py:166-170` (read 2026-12-15) asserts only headings for missing input; the carrier adds the value-level pins (missing renders `-`, measured zero renders `0`). | 4 | 5 | 4 | 4 | **4.15** |
| 3 | **Keep `enrich`'s computed rate numeric (measured `0.0` stays `0.0`) and fix only the renderer.** Deciding numbers: `enrich([], [], ...)` returns `0.0` measured 2026-12-15; changing the producer to `None` would break `tests/test_fleet_enrich.py:155` and every numeric consumer for a rendering defect. | 4 | 4 | 5 | 4 | **4.20** |
| 4 (REJECTED) | **Render missing as `MISSING` (the `sl_measures` wording) in `fleet_enrich`.** Refuted on fit, not principle: the `MISSING (name)` form at `tests/test_sl_measures_summary.py:307-311` (read 2026-12-15) names a source file, which a per-agent rate line has no counterpart for; `-` is this module's existing missing cell (`_number` default, `superleader/fleet_enrich.py:86`, read 2026-12-15) and matches `_one_line` empty-cell rendering. Bonus wording would be a format change larger than the defect. | 2 | 4 | 2 | 3 | **2.65** |

Winner: rule 1 (5.00). Measurable check for a follow-up row: after the lead lands the READY-PATCH, the carrier's three `xfail(strict=True)` pins must XPASS — remove the marks and re-run `python3 -m pytest -q tests/test_git17_fleet_enrich_missing_rate_1215.py tests/test_fleet_enrich.py` (2026-12-15 form); any remaining `0` for a missing rate reopens this study.

## Limits / unscanned scope

- Scanned: `superleader/fleet_enrich.py` whole (207 lines, read 2026-12-15), its test file, and the `sl_measures` missing-source rule. Unscanned: other renderers' numeric defaults (the same `"0"`-default pattern may exist elsewhere; a repo-wide grep for `_number(` defaults is a follow-up row, not this audit's scope).
- Bool rates: `_number` rejects bools (`superleader/fleet_enrich.py:88`, read 2026-12-15), so `True` renders `-` after the patch (and `0` before it); probed-equivalent via the non-numeric class on 2026-12-15, pinned in the carrier's parametrized missing cases only where listed.
- The fix changes rendered text for missing-rate reports only; numeric reports are byte-identical (measured-zero pin, 2026-12-15).
- Delivery form: the committed carrier diff is only `tests/test_git17_fleet_enrich_missing_rate_1215.py`; this study file and the module patch are temp-applied for verification, then removed (DECIDED above, 2026-12-15). The pre-existing harness `opencode.json` edit (present before this row's first edit, measured 2026-12-15) is restored before commit and never staged.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Direct probe of unmodified `fleet_enrich.render_sections`/`enrich` in this worktree at HEAD `80ab43d`: missing/`None`/NaN/`'x'`/`inf` render `0`; measured `0.0` renders `0`; `0.5`/`1.5` render as numbers | 2026-12-15 | tool (measurement) | Defect reproduction, fix safety for measured zero |
| S2 | `superleader/fleet_enrich.py:86-95,122-135` (`_number` default `"-"`; `"0"` overrides at the two rate call sites) | 2026-12-15 | tool (code) | Root cause (two lines) |
| S3 | `tests/test_sl_measures_summary.py:303-315` ("A missing source must never render as a measured zero") | 2026-12-15 | tool (code) | House rule the render violates |
| S4 | `tests/test_fleet_enrich.py:151-170` (measured-zero pin at `:155`; missing-input test asserts headings only) | 2026-12-15 | tool (code) | Fix must preserve measured `0`; the unpinned gap |
| S5 | `superleader/files_disjoint.py:380-414` (`files_of` returns `[]` for a FILES-less brief) and landed cycle496 carrier commits `f254237`, `274e6d9` in this clone | 2026-12-15 | tool (code, git) | Carrier-only delivery form (DECIDED) |
| S6 | `tools/study_freshness_check.py:2-8,73-77` (dated-source classes; reference-date rule) | 2026-12-15 | tool (code) | Freshness CHECK discipline |
| S7 | This row's brief `t_261215062348f6b44a` (SL-GOAL study git17 fill9-cycle500): one tool/module audit to a failing test and a fix, fleet repo only | 2026-12-15 | tool (brief) | Scope, CHECK form |

Dated tally: S1-S7 = 7 dated sources, all 2026-12-15, inside the 60-day tool class at reference date 2026-12-15. Proven math flagged and excluded from the count: `format(0.0, "g") == "0"` rendering identity; weighted-recipe arithmetic.

## CHECK

Brief CHECK: run the carrier tests and the pre-existing module tests, red first on the unmodified module (`--runxfail`), then green with the READY-PATCH temp-applied, then the full suite on the carrier-only diff via the checker sub-agent; pass/fail numbers recorded on this row's READY/RESULT note.

Freshness: `python3 tools/study_freshness_check.py studies/git17-fleet-enrich-missing-rate-1215.md --today 2026-12-15` (expect exit 0, no STALE line) — run while this study is temp-applied.

Suite: `python3 -m pytest -q` in this worktree — pass count carried on this row's RESULT line, measured by the checker sub-agent.

## FILES

tests/test_git17_fleet_enrich_missing_rate_1215.py (new, only changed file in the committed carrier diff)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
'''

# --- END studies/git17-fleet-enrich-missing-rate-1215.md ---


def _overall_line(report):
    """Render ``report`` and return its single overall-rate line."""
    md = fleet_enrich.render_sections(report)
    lines = [ln for ln in md.splitlines() if ln.startswith("- overall:")]
    assert len(lines) == 1
    return lines[0]


def _per_agent_lines(report):
    """Render ``report`` and return its per-agent section lines."""
    md = fleet_enrich.render_sections(report)
    section = md.split("## Landed per hour per agent", 1)[1].split("\n## ", 1)[0]
    return [ln for ln in section.splitlines() if ln.startswith("- ")]


# --- READY-PATCH behavioural pins (red today, green after the patch) -------


@xfail_patch
@pytest.mark.parametrize("report", [
    {},
    {"rows_landed_per_hour": None},
    {"rows_landed_per_hour": float("nan")},
    {"rows_landed_per_hour": float("inf")},
    {"rows_landed_per_hour": float("-inf")},
    {"rows_landed_per_hour": "x"},
    {"rows_landed_per_hour": True},
])
def test_missing_overall_rate_never_renders_as_measured_zero(report):
    # A missing/unusable rate must render "-" (the _number default), never
    # "0": a measured zero and no measurement demand opposite responses.
    assert _overall_line(report) == "- overall: -"


@xfail_patch
def test_missing_per_agent_rates_never_render_as_measured_zero():
    report = {"landed_per_agent": {
        "a": None, "b": float("nan"), "c": float("inf"),
        "d": "x", "e": True,
    }}
    assert _per_agent_lines(report) == [
        "- a: -", "- b: -", "- c: -", "- d: -", "- e: -",
    ]


# --- anchors: green today and after the patch -------------------------------


def test_measured_zero_still_renders_as_zero():
    assert _overall_line({"rows_landed_per_hour": 0.0}) == "- overall: 0"
    assert _overall_line({"rows_landed_per_hour": 0}) == "- overall: 0"
    assert _per_agent_lines(
        {"landed_per_agent": {"b": 0.0}}) == ["- b: 0"]
    # The producer path: enrich computes a real measured 0.0 for no events.
    report = fleet_enrich.enrich([], [], now=1000.0, agents=[])
    assert _overall_line(report) == "- overall: 0"


def test_real_rates_still_render_as_numbers():
    assert _overall_line({"rows_landed_per_hour": 1.5}) == "- overall: 1.5"
    assert _overall_line({"rows_landed_per_hour": 0.5}) == "- overall: 0.5"
    assert _per_agent_lines(
        {"landed_per_agent": {"agent-a": 0.5}}) == ["- agent-a: 0.5"]


def test_study_note_five_parts_present():
    """The embedded study carries the FIRST-GO STUDY note tokens."""
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in STUDY_TEXT


def test_embedded_study_has_dated_sources():
    """At least five dated (YYYY-MM-DD) non-heading lines, per house form."""
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"\d{4}-\d{2}-\d{2}", ln) and not ln.startswith("#")]
    assert len(dated) >= 5


def test_no_personal_paths_in_embedded_study():
    """No home-directory or email tokens leak into the shipped study."""
    assert not re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", STUDY_TEXT)
    assert "/home/" not in STUDY_TEXT


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    """Green once the lead writes STUDY_TEXT to studies/ (READY-PATCH step 2)."""
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
