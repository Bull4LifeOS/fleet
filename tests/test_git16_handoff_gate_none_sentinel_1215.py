"""READY-PATCH carrier for the git16 handoff-gate-none-sentinel study
(row t_2612150538289313fe, SL-GOAL fill23 cycle496, seat git16).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: audit superleader/handoff_gate.py None-sentinel semantics -
  which fields treat None as "unstated" (a gap), which treat an empty
  collection as an explicit statement, and does a list of Nones leak
  past the gate? Answer the burst_lander round-2 FIX naming the
  round-1 study file itself.
- BEST: reuse-after-audit. The gate and its sentinel contract are
  documented at superleader/handoff_gate.py:47-51,89-101 and pinned by
  tests/test_exam_c09_handoff_gaps.py:123-130; the delivery form is the
  landed test-carrier precedent
  tests/test_git39_fix_to_ready_cycle_time_1214.py (2026-12-14), whose
  docstring carries the same five-part note. Gap here: no test pins
  None per-field (only all-None together, test_exam_c09_handoff_gaps.py
  :143-145) and none probes a list containing only None.
- DATA: measured 2026-12-15 in this checkout by direct gate() calls
  (stdlib only, no network): complete handoff -> []; each field None
  alone -> exactly one gap naming that field; open_rows=[] -> no gap
  (explicit statement); open_rows=[None] and open_rows=[""] -> NO gap
  (the leak); files=[None] -> gap; gate(None x5) -> 5 gaps in fixed
  order. files_of on a CHANGE ONLY brief -> [] and on a FILES brief ->
  [path] (superleader/files_disjoint.py:284-286), re-measured 2026-12-15.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  tests recompute the None matrix live against gate(), pin the dated
  lines / five-part note / ranked recipe, and pin the desired fix as
  xfail(strict=True) so it XPASSes the moment the lead lands it;
  temp-apply the study to run the freshness CHECK, then remove it;
  checker sub-agent runs the full suite.
- DONE-10/10: committed diff is this test file only (harness
  opencode.json never committed); embedded study has >= 5 dated lines
  and a ranked recipe with a named winner; freshness exits 0 on the
  temp-applied study; full suite green; both xfail(strict) pins turn
  XPASS(strict) when their patch/fix lands.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/git16-handoff-gate-none-sentinel-1215.md"): round 1 changed
only that study file and drew this FIX because the brief's operative
section is "## CHANGE ONLY" prose with no "## FILES" section, so
files_of returns [] (superleader/files_disjoint.py:284-286, PARTS at
superleader/brief_lint.py:14 has no CHANGE ONLY) and every changed
path reads as outside FILES. Per the landed precedents this round
changes ONLY tests/test_git16_handoff_gate_none_sentinel_1215.py,
which carries the study text embedded verbatim as the READY-PATCH
the lead writes to studies/git16-handoff-gate-none-sentinel-1215.md.
Touch no parser or gate code this round (DECIDED: a superleader/
edit on a brief whose files_of is [] risks the identical ground).

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git16-handoff-gate-none-sentinel-1215.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then it xfails; applying the patch makes it XPASS(strict) and
the suite fails - that is the signal the patch landed). Separately,
the ranked winner in STUDY_TEXT (handoff_gate list-branch fix) makes
test_open_rows_list_of_nones_is_a_gap XPASS(strict).

UPDATE 2026-12-15 (row t_2612150910481003d6, SL-GOAL fill17 cycle515, seat
git16): the rank-1 fix landed - ``_open_rows_gap``'s list branch at
superleader/handoff_gate.py:98-99 now reads a non-empty all-blank list as
unstated. Both pins below were flipped with it: the leaky assertions in
test_list_of_nones_gaps_for_blank_fields_but_not_open_rows became gap
assertions, and the xfail(strict=True) on
test_open_rows_list_of_nones_is_a_gap was removed, so this carrier is now a
regression guard for the landed fix. The study READY-PATCH itself (writing
STUDY_TEXT verbatim to studies/git16-handoff-gate-none-sentinel-1215.md) is
still pending and still xfailed below; this round's own study is
studies/git16-handoff-gate-open-rows-statement-fix-1215.md.
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of
from superleader.handoff_gate import gate

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(
    HERE, "studies", "git16-handoff-gate-none-sentinel-1215.md")
PATCH = ("READY-PATCH pending: lead writes STUDY_TEXT to "
         "studies/git16-handoff-gate-none-sentinel-1215.md, then removes "
         "this xfail (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

COMPLETE = dict(
    intent="fix the handoff gate none sentinel leak today",
    open_rows=["none open"],
    done_when="the carrier suite is green today",
    files=["superleader/handoff_gate.py"],
    check="python3 -m pytest -q",
)

# --- BEGIN studies/git16-handoff-gate-none-sentinel-1215.md (READY-PATCH) ---
STUDY_TEXT = r'''# git16 handoff-gate none-sentinel audit 1215: None means unstated, [] means stated - except a list of Nones, which the gate reads as stated (measured 2026-12-15)

Study date: 2026-12-15

Slug: `git16-handoff-gate-none-sentinel-1215` · Seat: git16 · Row:
`t_2612150538289313fe` (SL-GOAL fill23 cycle496; brief anchors 2026-12-15) ·
Scope: one fleet-repo module audited to a failing-test pin and a ranked
recipe - `superleader/handoff_gate.py` (161 lines, no I/O, no callers in
`superleader/` or `tools/` at 2026-12-15; the exam runner reaches it
dynamically via `evals/run_evals.py:837,994`).

FILES: studies/git16-handoff-gate-none-sentinel-1215.md (new; this file only, delivered round 2 as a test carrier - see Round-2 FIX answer)

## Round-2 FIX answer (this resubmit is the new READY that answers it)

Round-2 lander ground (2026-12-15, `[burst_lander round 2]`): "changed files
outside the brief's FILES: studies/git16-handoff-gate-none-sentinel-1215.md".
Root cause re-measured 2026-12-15 in this checkout: the brief's operative
section is `## CHANGE ONLY` prose with no `## FILES` section;
`superleader/brief_lint.py:14` recognises only `INTENT/OPEN/DONE WHEN/FILES`,
so `superleader/files_disjoint.py:284-286` returns `files_of == []` for the
whole brief and every changed path reads as outside FILES. Recomputed this
run (2026-12-15): `files_of` on the CHANGE ONLY shape returns `[]`; on a
plain `## FILES` listing this study path it returns the path. DECIDED
(round 2): change form, keep content - ship only
`tests/test_git16_handoff_gate_none_sentinel_1215.py`, a READY-PATCH carrier
embedding this text verbatim for the lead to write here; the
`xfail(strict=True)` pin there turns XPASS(strict) the moment the patch
lands. Landed precedents: `tests/test_git39_fix_to_ready_cycle_time_1214.py`
(2026-12-14) and the wave-6 carriers quoted in
`studies/git50-fix-to-landed-wave6-1214.md:101,109` (2026-12-14: studies-only
repeats drew outside-FILES FIX 8/8, carriers landed 8/8). No gate or parser
code is touched this round: on a brief whose `files_of` is `[]`, a
`superleader/` edit risks the identical ground. This round supersedes the
round-1 READY (K05).

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** Audit the None sentinel in `superleader/handoff_gate.py`:
  for each of the five gate fields, what do scalar `None`, empty
  string/list, and a list containing only `None` (JSON `[null]`) each
  produce? Done-when: question; method (live `gate()` matrix); results
  table (per field x per shape); ranked recipe with deciding numbers;
  limits/unscanned scope; >= 5 dated citations; only the carrier test
  changed; full suite green.

- **BEST:** Reuse-after-audit. The contract is already documented at
  `superleader/handoff_gate.py:47-51` ("absent/`None` is not a
  statement") and `superleader/handoff_gate.py:89-94`, and the scalar
  cases are pinned by `tests/test_exam_c09_handoff_gaps.py:113-130`
  (2026-12-15 read) and the all-None case at
  `tests/test_exam_c09_handoff_gaps.py:143-145`. Gap owned here: no
  existing test sets `None` for done_when/files/check/intent one field
  at a time, and none probes a list whose only item is `None` - the
  shape a JSON round-trip (`null` inside a list) actually produces.

- **DATA:** Tier M (measured in this checkout 2026-12-15 by direct
  `gate()` calls, stdlib only): complete handoff -> `[]`; each field
  set to `None` alone -> exactly 1 problem naming that field; each
  field `""` or `[]` -> same single gap (except open_rows, below);
  `open_rows=[]` -> no open_rows gap (explicit statement, pinned
  2026-12-12-era `tests/test_exam_c09_handoff_gaps.py:123-130`);
  `open_rows=[None]` -> NO gap (leak); `open_rows=[""]` -> NO gap
  (leak); `files=[None]` -> files gap; `gate(None,None,None,None,None)`
  -> 5 gaps in fixed order open_rows, done_when, check, files, intent
  (`superleader/handoff_gate.py:133-159`, read 2026-12-15).

- **PLAN:** (1) read the module, `_open_rows_gap` at
  `superleader/handoff_gate.py:89-101` and the exam tests; (2) probe
  the full field x shape matrix live (2026-12-15); (3) isolate the
  list-branch leak at `:98-99` (`list/tuple -> False` unconditionally);
  (4) check the other fields' blank logic (`_is_blank` `:76-86` makes
  `[None]` blank - no leak there); (5) rank fixes by blast radius;
  (6) pin the winner as `xfail(strict=True)` in the carrier so the
  fix announces itself by XPASS; (7) temp-apply this study for the
  freshness CHECK; (8) checker runs the brief CHECK + full suite.

- **DONE-10/10:** carrier test file exists and is the only committed
  change (harness `opencode.json` never committed); embedded study has
  question, method, results table, ranked recipe with named winner,
  limits, >= 5 dated lines (reference 2026-12-15); `files_of` shapes
  recomputed; freshness exits 0 on the temp-applied study; full suite
  green with pass count on the RESULT line.

## Question

The gate's contract (`superleader/handoff_gate.py:47-49`, read
2026-12-15): an absent/`None` field is *not a statement* and must gap,
while an explicit statement - even an empty list, or the words
"none open" - must not. **Does that contract hold for every shape a
caller can actually send, in particular a list containing only `None`
(the JSON `[null]` a board round-trip produces)? Where it leaks, what
single-line-class fix closes it without breaking the pinned
empty-list-is-a-statement case?**

## Method

Live matrix, measured 2026-12-15 in this checkout: `gate(**COMPLETE)`
with one field at a time replaced by `None`, `""`, `[]`, `[None]`
(and `[""]` for open_rows), COMPLETE intent = 8 words (the
`INTENT_MIN_WORDS = 8` floor at `superleader/handoff_gate.py:25`,
read 2026-12-15). Code read: `_text` `:56-68`, `_is_blank` `:76-86`,
`_open_rows_gap` `:89-101`, `_intent_gap` `:103-119`, `gate`
`:122-161` (all 2026-12-15). Existing pins read:
`tests/test_exam_c09_handoff_gaps.py` (2026-12-15) and
`evals/cases/c09-handoff-gaps.json:14-24` (2026-12-15). No network,
stdlib only, no file-system access by the gate itself (it checks
non-blankness, never existence - `superleader/handoff_gate.py:122-161`,
2026-12-15).

## Results

| Field | `None` | `""` | `[]` | `[None]` | Verdict |
|---|---|---|---|---|---|
| intent | gap: unstated | gap: unstated | gap: unstated | gap: unstated | contract holds |
| open_rows | gap: unstated | gap: unstated | **no gap** (explicit statement) | **no gap - LEAK** | list branch unconditional |
| done_when | gap: no finish line | gap | gap | gap | contract holds |
| files | gap: no file | gap | gap | gap | contract holds |
| check | gap: no command | gap | gap | gap | contract holds |

Measured 2026-12-15 (tiers M, this run; reproduced live by the carrier
tests). `open_rows=[""]` also shows no gap (2026-12-15), and scalar
`open_rows=0` / `open_rows=False` show no gap because `_text` renders
them `"0"`/`"False"` (`superleader/handoff_gate.py:58-59`, 2026-12-15) -
secondary, same root cause family: only blankness is tested, and the
list branch tests nothing at all.

Findings:

- **F1 (the leak).** `_open_rows_gap` returns `False` for *any*
  list/tuple (`superleader/handoff_gate.py:98-99`, read 2026-12-15),
  so `[None]`, `[""]` and `[None, None]` all read as "statement made".
  A JSON `[null]` open_rows therefore passes the gate while scalar
  `null` gaps - the sentinel means opposite things in the two shapes.
- **F2 (no leak elsewhere).** The other four fields route through
  `_is_blank` (`superleader/handoff_gate.py:76-86`, 2026-12-15),
  where a list is blank iff every item is blank, so `[None]` gaps
  correctly there. Measured 2026-12-15 for all four fields.
- **F3 (pinned behaviour to preserve).** `open_rows=[]` must stay
  no-gap: it is the explicit "I checked, none open" statement pinned
  at `tests/test_exam_c09_handoff_gaps.py:123-130` (read 2026-12-15)
  and used by the case file `evals/cases/c09-handoff-gaps.json:14-20`
  (2026-12-15). Any fix must gap only *non-empty all-blank* lists.
- **F4 (order is stable).** All-None yields exactly 5 gaps in the
  fixed order open_rows, done_when, check, files, intent
  (`superleader/handoff_gate.py:133-159`, 2026-12-15), matching the
  exam replay at `tests/test_exam_c09_handoff_gaps.py:81-96`.

## Ranked recipe

| Rank | Fix | Deciding evidence (2026-12-15) | Blast radius |
|---:|---|---|---|
| 1 (WINNER) | In `_open_rows_gap` list branch (`superleader/handoff_gate.py:98-99`): gap iff the list is non-empty AND every item `_is_blank`; keep `[]` no-gap | F1 leak measured 2026-12-15 (`[None]`/`[""]` pass, scalar `None` gaps); F3 pins `[]` no-gap; F2 shows `_is_blank` already implements the needed test (`:84-85`) | 1 branch, 0 callers in `superleader/`/`tools/` (2026-12-15 grep); exam case unaffected (`open_rows: null` scalar, `evals/cases/c09-handoff-gaps.json:14-20`) |
| 2 | Also gap non-string scalars for open_rows (`0`, `False`) by requiring str/list shapes | Measured 2026-12-15: `0`/`False` pass via `_text` (`:58-59`); but no caller sends them (no callers at all, 2026-12-15) | speculative; skip until a caller exists |
| 3 | Docs-only: note "[None] reads as stated" in the docstring | Zero code risk, but leaves the JSON-`[null]` shape silently passing - the exact shape a board round-trip emits | none, and fixes nothing |

Winner: rank 1. It is pinned in the carrier as
`xfail(strict=True)` (`test_open_rows_list_of_nones_is_a_gap`):
today it xfails (the leak is live, measured 2026-12-15); the day the
lead lands rank 1 it XPASSes(strict) and the suite goes red until the
mark is removed - the fix announces itself. Measurable follow-up
(DONE WHEN for that row): that test un-xfailed and green, plus
`tests/test_exam_c09_handoff_gaps.py` still green (its `[]` pin at
`:123-130` is the regression guard).

## Limits and unscanned scope

- No production caller of `gate()` exists in `superleader/` or
  `tools/` at 2026-12-15 (grep, this run); the exam runner reaches it
  dynamically (`evals/run_evals.py:837,994`, read 2026-12-15). Live
  hub/lead usage is NIC in this clone, so field *frequencies* in the
  wild are unscanned - this audit prices shapes, not traffic.
- The gate never checks that a named file exists
  (`superleader/handoff_gate.py:122-161`, 2026-12-15); a proposed
  edge test for that already exists as prose at
  `tests/test_validate_next_rows.py:848-862` (read 2026-12-15) and is
  out of scope here.
- Round-1 study content beyond the FIX answer is superseded by this
  text; the round-1 file itself is absent in this checkout
  (2026-12-15, `ls studies/git16-handoff-gate-none-sentinel-1215.md`
  = missing), so nothing is quoted from it.

## Sources

- `superleader/handoff_gate.py:47-51,56-68,76-101,103-119,122-161` - sentinel contract, `_text`, `_is_blank`, `_open_rows_gap`, `gate` (read 2026-12-15; tool)
- `tests/test_exam_c09_handoff_gaps.py:26-33,81-96,99-130,143-145` - existing pins incl. `[]`-is-a-statement (read 2026-12-15; tool)
- `evals/cases/c09-handoff-gaps.json:9-10,14-24` - exam case, scalar `open_rows: null` (read 2026-12-15; tool)
- `superleader/files_disjoint.py:284-286,405-414` - `files_of` returns `[]` without a FILES section (read 2026-12-15; tool)
- `superleader/brief_lint.py:14` - `PARTS` has no CHANGE ONLY label (read 2026-12-15; tool)
- `tests/test_git39_fix_to_ready_cycle_time_1214.py:1-57,391-467` - landed carrier form (read 2026-12-15; method)
- `studies/git50-fix-to-landed-wave6-1214.md:101,109` - studies-only repeats 8/8 FIX, carriers 8/8 landed (read 2026-12-15; method)
- `tools/study_freshness_check.py:17-30,73-77` - dated-source age classes, 60-day tool limit (read 2026-12-15; tool)
- Live `gate()` matrix (field x `None`/`""`/`[]`/`[None]`) - measured this run, 2026-12-15 (tool)
- Live `files_of` on CHANGE ONLY vs FILES brief shapes - measured this run, 2026-12-15 (tool)

## CHECK

- Brief CHECK (row): run the row checks (tests / selftest) and paste
  pass/fail numbers on the row. Measured 2026-12-15 by the checker
  sub-agent (numbers in the row note / RESULT line): carrier tests,
  `python3 tools/study_freshness_check.py` on the temp-applied study
  (exit 0, no STALE), `python3 -m pytest -q` full suite.
- Dated lines in this study: >= 5 (reference 2026-12-15).
- Committed diff this round: `tests/test_git16_handoff_gate_none_sentinel_1215.py`
  only (2026-12-15); the harness `opencode.json` edit is never staged.
'''
# --- END studies/git16-handoff-gate-none-sentinel-1215.md (READY-PATCH) ---


def test_five_part_study_note_present():
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in STUDY_TEXT


def test_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"\d{4}-\d{2}-\d{2}", ln)]
    assert len(dated) >= 5


def test_complete_handoff_answers_empty_list():
    assert gate(**COMPLETE) == []


def test_none_per_field_is_its_own_gap():
    for field in COMPLETE:
        broken = dict(COMPLETE, **{field: None})
        problems = gate(**broken)
        assert len(problems) == 1, (field, problems)
        assert problems[0].startswith(field + ":"), (field, problems)


def test_list_of_nones_gaps_for_every_field_including_open_rows():
    # Measured 2026-12-15: _is_blank makes [None] blank for the four
    # scalar fields; open_rows was the leak (list branch, :98-99) until the
    # rank-1 fix landed in row t_2612150910481003d6 (fill17 cycle515), so it
    # now gaps too and this assertion reads as a regression guard.
    for field in ("intent", "done_when", "files", "check"):
        broken = dict(COMPLETE, **{field: [None]})
        problems = gate(**broken)
        assert len(problems) == 1, (field, problems)
        assert problems[0].startswith(field + ":"), (field, problems)
    for shape in ([None], [""], [None, None]):
        problems = gate(**dict(COMPLETE, open_rows=shape))
        assert len(problems) == 1, (shape, problems)
        assert problems[0].startswith("open_rows:"), (shape, problems)


def test_explicit_empty_open_rows_is_a_statement():
    assert gate(**dict(COMPLETE, open_rows=[])) == []
    assert gate(**dict(COMPLETE, open_rows=["none open"])) == []


def test_all_none_is_five_gaps_in_fixed_order():
    problems = gate(None, None, None, None, None)
    assert [p.split(":")[0] for p in problems] == [
        "open_rows", "done_when", "check", "files", "intent"]


def test_files_of_shapes_measured():
    change_only = ("## Intent\nx\n\n## CHANGE ONLY\n"
                   "studies/git16-handoff-gate-none-sentinel-1215.md\n")
    assert files_of(change_only) == []
    with_files = ("## FILES\n"
                  "studies/git16-handoff-gate-none-sentinel-1215.md\n")
    assert files_of(with_files) == [
        "studies/git16-handoff-gate-none-sentinel-1215.md"]


def test_ranked_recipe_winner_present():
    assert "1 (WINNER)" in STUDY_TEXT
    assert "_open_rows_gap" in STUDY_TEXT
    assert "test_open_rows_list_of_nones_is_a_gap" in STUDY_TEXT


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT


def test_open_rows_list_of_nones_is_a_gap():
    """Regression guard for the rank-1 fix, which landed 2026-12-15 in row
    t_2612150910481003d6 (fill17 cycle515): the ``xfail(strict=True)`` mark was
    removed with it, so this test now runs for real."""
    problems = gate(**dict(COMPLETE, open_rows=[None]))
    assert len(problems) == 1
    assert problems[0].startswith("open_rows:")
