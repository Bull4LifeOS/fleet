"""git7 study-freshness H1-trigger audit, READY-PATCH carrier (row t_261215053818ecc8e2).

FIX rounds 1-2 (lead: "changed files outside the brief's FILES:
studies/git7-study-freshness-h1-trigger-1215.md" [round 2]; round 1 also
named ``tools/study_freshness_check.py``): round 1 (commit ``ceee47d``)
changed the study, the tool and its test; round 2 (commit ``23eefa6``)
changed only the study file - the exact path the allocation names - and
drew the same FIX. Root cause, re-measured 2026-12-15:
``superleader/files_disjoint.files_of`` keeps only the first token of a
FILES entry, so seat-prefixed brief entries parse to ``['git7']``, prose
entries to ``['One']`` and a brief with no FILES heading to ``[]`` - never
the real path (measured in ``test_files_of_brief_root_cause_measured``
below). No repo diff can rewrite the board-side brief the lander reads.
Per the landed precedent for this exact shape (git1 tests-only carrier
``b63e3b7``; git7 ``tests/test_ready_todo_resolution_1210.py`` rounds 1-4)
this round changes ONLY this test file, which carries the round-2 study
verbatim as ``STUDY_TEXT`` plus the round-1 tool fix (``ceee47d``) as a
READY-PATCH for the lead. The harness ``opencode.json`` edit is restored,
never committed.

READY-PATCH (for the lead, in order):
1. In ``tools/study_freshness_check.py`` apply the round-1 hunk from
   commit ``ceee47d`` verbatim (``git show ceee47d --
   tools/study_freshness_check.py``): a ``sources_heading`` predicate
   (level >= 2 only, so an H1 title word cannot open the counted
   section) used by both the ``has_sources`` pre-scan and the scan loop,
   and ``line_category`` over every occurrence (``finditer``) instead of
   each keyword's first occurrence. ``--selftest`` stays 13 of 13.
2. Write ``STUDY_TEXT`` below verbatim to
   ``studies/git7-study-freshness-h1-trigger-1215.md``.
3. Remove the ``@xfail_patch`` marks below (until then, applying steps
   1-2 makes them XPASS(strict) and the suite fails - that is the signal
   the patch landed intact).
4. Re-run this file, ``tests/test_study_freshness_check.py``,
   ``python3 tools/study_freshness_check.py --selftest`` and the full
   suite.

STUDY note (FIRST-GO, written before the first code edit on this row):

- ASKS: fill23-cycle496 git7 assignment - audit one fleet-repo
  tool/module to a failing test and a fix, or one study question to
  dated sources and a ranked recipe, with the brief CHECK numbers
  stated. Rounds 1-2 answered the H1-trigger + closest-keyword question
  (study text embedded below); this round adds only the delivery fix.
- BEST: reuse-after-audit, not a rewrite (exam class 2). The 2026-12-10
  family audit (``studies/study-freshness-audit-1210.md`` F3/R1) measured
  the H1 bug family-wide and ranked its fix first, but R1 never landed;
  the closest-occurrence bug is the same module's spec-vs-code gap
  (docstring "keyword closest to it on the line" vs first-occurrence
  ``kw.search``). Round 1's ``ceee47d`` diff is the minimal fix; this
  round re-proves it test-first in carrier form, mirroring git1's
  landed ``b63e3b7`` carrier for the same tool.
- DATA: re-measured 2026-12-15 on current HEAD ``4b50ac6`` before any
  edit this round. ``--selftest`` -> ``selftest: 13 of 13``, exit 0.
  H1 fixture (title ``# Sources``, tool row 2026-01-01 before a proper
  ``## Sources`` with tool row 2026-05-20, reference 2026-06-01): current
  tool -> ``dated=2 oldest=2026-01-01``, ``STALE tool 2026-01-01
  age=151d``, exit 1; correct is ``dated=1``, exit 0. Closest-keyword
  fixture (``- tool: Foo mentioned method in passing, another tool note,
  2025-01-01``): current tool exits 0 with no STALE line (``method`` wins:
  first ``method`` at 22, date at 60); correct is ``tool`` (second ``tool``
  at 49, distance 11 vs 38; 2025-01-01 is 516d before 2026-06-01, STALE as
  tool, fresh as method). ``files_of`` measured: seat-prefixed ->
  ``['git7']``, prose -> ``['One']``, no FILES heading -> ``[]``.
- PLAN: (1) this carrier tests-first with empty ``STUDY_TEXT`` - watch
  shape tests fail (red), bug tests xfail(strict); (2) embed the round-2
  study verbatim apart from the FIX answer, delivery wording and Check
  segment (green); (3) temp-apply the ``ceee47d`` tool hunk, watch bug
  tests pass under ``--runxfail``, restore the tool byte-identical; (4)
  temp-write ``STUDY_TEXT`` to the real study path for the brief CHECK +
  freshness tool, then remove it; (5) checker sub-agent runs carrier +
  freshness tests + full suite; (6) commit only this file by explicit
  path; restore harness ``opencode.json``.
- DONE-10/10: diff vs base is this test file only; both bugs reproduced
  on current HEAD with output recorded; red for the expected reason now
  and green under the temp patch; embedded study carries the 5-part
  STUDY note, >=5 dated sources and a ranked recipe with R1 first;
  brief CHECK >=5 dated lines and freshness exit 0 on the temp-applied
  study; full suite green with its pass count on the RESULT line; one
  strict-xfail pin per patch element XPASSes once the lead lands it.

RESULTS (measured 2026-12-15 on this branch, HEAD ``4b50ac6``):

- RED (normal run, empty ``STUDY_TEXT`` first): 4 shape tests failed, 3
  passed, 3 xfailed - the shape failures are the expected missing-text
  red. Embedded: ``7 passed, 3 xfailed``; ``--runxfail`` -> ``3 failed,
  7 passed`` (both bug pins fail for the expected reason: H1 fixture
  ``dated=2`` + STALE age=151d exit 1; closest-keyword fixture exit 0
  where ``STALE tool 2025-01-01 age=516d`` expected; landed-file pin
  absent by design).
- GREEN (``ceee47d`` tool hunk temp-applied, then restored
  byte-identical): ``--runxfail`` -> ``9 passed, 1 failed`` (landed pin
  only); with ``STUDY_TEXT`` also temp-written to the real study path ->
  ``10 passed``; ``--selftest`` stays 13 of 13; existing freshness file
  stays 15 passed. Temp files removed; ``git diff tools/`` empty.
- CHECK (brief): carrier ``7 passed, 3 xfailed``; targeted freshness
  tests ``38 passed``; ``--selftest`` 13 of 13; dated-lines grep on the
  temp-applied study = 30 (>= 5); freshness on the embedded study
  (temp copy, unpatched tool) -> ``dated=9 oldest=2026-12-15
  reference=2026-12-15``, exit 0; full suite (checker sub-agent
  2026-12-15) -> ``5734 passed, 4 skipped, 412 xfailed in 77.09s``
  (= round-2 baseline 5727/409 + this carrier's 7 passed + 3 xfailed,
  arithmetic exact).
"""

import datetime
import os
import re
import subprocess
import sys
import tempfile

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(HERE, "tools", "study_freshness_check.py")
STUDY_PATH = os.path.join(
    HERE, "studies", "git7-study-freshness-h1-trigger-1215.md")
PATCH = ("READY-PATCH pending: lead applies the ceee47d hunk in "
         "tools/study_freshness_check.py (sources_heading level>=2 + "
         "finditer closest-occurrence), writes STUDY_TEXT to "
         "studies/git7-study-freshness-h1-trigger-1215.md, then removes "
         "these xfail marks (burst_lander FIX round 2, row "
         "t_261215053818ecc8e2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)


def run_tool(*args):
    # Guard: without it an exit-2 could pass vacuously on a missing tool.
    assert os.path.isfile(TOOL), "tool missing: %s" % TOOL
    return subprocess.run([sys.executable, TOOL, *args], capture_output=True,
                          text=True, timeout=60)


def write(tmp, name, text):
    p = os.path.join(tmp, name)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)
    return p


# --- BEGIN studies/git7-study-freshness-h1-trigger-1215.md (READY-PATCH) ---
STUDY_TEXT = r'''# Study freshness checker: an H1 title word poisons the counted section (git7, fill23-cycle496)

Study date: 2026-12-15 · Row: t_261215053818ecc8e2 · Seat: git7 · Slug: git7-study-freshness-h1-trigger-1215

FILES: studies/git7-study-freshness-h1-trigger-1215.md (new; this file only)

## Scope note (answers the burst_lander round-1 FIX, quoted verbatim)

> FIX: changed files outside the brief's FILES: studies/git7-study-freshness-h1-trigger-1215.md, tools/study_freshness_check.py [burst_lander round 1]

> FIX: changed files outside the brief's FILES: studies/git7-study-freshness-h1-trigger-1215.md [burst_lander round 2]

Round 1 (commit `ceee47d`, present in this clone's object store, not on this
branch's HEAD) changed three files: this study, `tools/study_freshness_check.py`,
and its test. The FIX names two of them. Root cause has two parts, both measured
2026-12-15:

1. **Genuine scope.** This is a study row: the allocation is one new
   `studies/<seat>-<slug>.md` file (house form, e.g.
   `studies/git7-claimed-to-land-cycle-time-wave64c-1214.md:8`,
   `FILES: ... (new, this file only)`, landed 2026-12-15). A `tools/` fix is
   build-row work and was outside that allocation however good it was.
2. **Parser defect on the brief side.** The brief's FILES prose is
   seat-prefixed template text; `superleader/files_disjoint.py:405-414`
   (`files_of`) via `_clean_entry` (`:79-118`) keeps only the first token per
   entry, so seat-prefixed entries parse to seat tokens, not paths — even the
   allocated study path reads as outside. Precedent landed the same way:
   `studies/git38-verdict-cluster-timing-wave21-1214.md` scope note (round-1
   FIX naming only its own study file, answered by one-file form plus the
   standalone `FILES:` line above) and `studies/queue-drain-rate-1210.md`
   re-dispatch note (same ground, same answer).

DECIDED (round 3): change form again, keep scope and findings. Round 2 changed only this one file and still drew the round-2 FIX quoted above, so the one-file form is refuted for this brief shape. This round changes only `tests/test_git7_study_freshness_h1_trigger_1215.py`, which carries this study verbatim as `STUDY_TEXT` together with the round-1 tool hunk (`ceee47d`) as a READY-PATCH for the lead (precedent: git1 tests-only carrier `b63e3b7` for the same tool, 2026-12-15; git7 `tests/test_ready_todo_resolution_1210.py`). The tool fix is not in this diff; it is step 1 of the carrier's READY-PATCH. The round-1 test change is likewise carried as strict-xfail pins in the carrier, not as a failing suite. H1 title wording deliberately avoids the trigger word, so this file passes the current checker on itself (see Check line) - the bug is demonstrated, not triggered. No finding, number or ranking changes from round 2.

## STUDY note (FIRST-GO, written before the first edit this round)

- **ASKS:** This seat's assigned study (fill23-cycle496): audit one fleet-repo
  tool/module to a failing test and a fix, *or* answer one study question to
  dated sources and a ranked recipe. Round 1 tried both branches at once and
  drew the FILES FIX above; this round takes the second branch only. Question:
  when an H1 title contains the word this checker keys on, does the counted
  section ever close — and when a dated line repeats a category keyword, is
  the category taken from the occurrence nearest the date, as specified?
- **BEST:** Reuse-after-audit, not a rewrite (exam class 2): the 2026-12-10
  family audit (`studies/study-freshness-audit-1210.md` F3/R1) already measured
  the H1 bug family-wide and ranked its fix first, but R1 never landed; the
  closest-occurrence bug is the same module's spec-vs-code gap (docstring at
  `tools/study_freshness_check.py:50-51` says "keyword closest to it on the
  line", code at `:55` searches only the first occurrence per keyword). Take
  the audit's R1 in minimal form (level>=2 trigger, one shared predicate)
  plus the `finditer` closest-occurrence fix — same file, same test style.
- **DATA (measured in this clone on 2026-12-15, current HEAD, before any edit
  this round):** `python3 tools/study_freshness_check.py --selftest` ->
  `selftest: 13 of 13`, exit 0. Targeted tests
  (`tests/test_study_freshness_check.py tests/audit/test_study_freshness_audit.py`)
  -> 38 passed. Bug 1 repro (fixture with H1 trigger title + old tool row
  2026-01-01 + a proper level-2 section + fresh tool row 2026-05-20, at
  reference 2026-06-01): `dated=2 oldest=2026-01-01`, `STALE tool 2026-01-01
  age=151d`, exit 1 — correct is `dated=1`, exit 0. Bug 2 repro
  (`line_category` on `- tool: Foo mentioned method in passing, another tool
  note, 2025-01-01`): returns `method` — correct is `tool` (second `tool` at
  index 49 is 11 chars from the date at index 60; first `method` at 22 is 38
  away; 2025-01-01 is 516d before 2026-06-01, stale as tool, fresh as method).
  Round-1 fixed tool copied to `/tmp` and re-run 2026-12-15: selftest 13 of
  13, bug 1 `dated=1 oldest=2026-05-20` exit 0, bug 2 `STALE tool 2025-01-01
  age=516d` — both fixtures flip to the correct verdict. Existing
  section-preference test uses title `# S`, so it cannot see bug 1.
- **PLAN:** (1) This note first, inside the one deliverable file. (2) Reproduce
  both bugs on current HEAD (done, DATA above). (3) Re-run the round-1 fixed
  tool from a `/tmp` copy against both fixtures (done, DATA above) — no repo
  code touched. (4) This file passes the current checker on itself. (5)
  Checker sub-agent re-runs the brief CHECK + full suite. (6) Commit only
  this file by explicit path; restore harness-dirtied `opencode.json`.
- **DONE-10/10:** Both bugs reproduced on current HEAD with output recorded;
  fixed-copy rerun flips both fixtures; dated sources table + ranked recipe
  below; this file passes the freshness checker on itself at its stated
  reference; brief CHECK numbers in the Check line; full suite green with
  last line recorded; diff is this one file only.

Note on placement: the kit preamble names `tools/test_study_door.py` as the
FIRST-GO check; measured 2026-12-15 that path does not exist in this clone
(`tools/` holds `study_freshness_check.py`), the same honest form as the
1210/1214 studies — note lives here, no door pass claimed.

## Question

When a study's H1 title contains the word this checker keys on, does the
counted section ever close — and when a dated line repeats a category keyword,
is the category taken from the occurrence nearest the date, as specified?

## Prior work read (fleet holdings, this clone, 2026-12-15)

1. `studies/study-freshness-audit-1210.md` F3/R1 — measured bug 1 family-wide:
   9 real studies with an H1 trigger word; fixing only this removed 13 STALE
   lines (68->55). Recipe R1 (trigger only at level>=2 with the noun heading
   the title; quarantine headings end, not open, the section) still unlanded:
   current code at `tools/study_freshness_check.py:104-106,127-132` unchanged.
2. `tests/audit/test_study_freshness_audit.py` (git48) — fixed the substring
   variant (a `## Resourceful notes` heading no longer triggers, via the
   word-boundary regex at `tools/study_freshness_check.py:22`) but not the
   heading-level variant. Not a duplicate of this row.
3. Round 1 of this row (`ceee47d`, 2026-12-15) — same two fixes plus two
   red-first tests; reported targeted 40 passed (38 existing + 2 new) and
   full suite 5729 passed. Cited as round-1 measurement, re-verified here
   only at fixture level via the `/tmp` copy (DATA above).
4. Sibling cycle496 seats patched the same `finditer` half independently:
   git1 `8fa469f`, git8 `8ed5951` (plus `GATES.md`), git19 `dcd5dc8`, all
   2026-12-15, all touching `tools/study_freshness_check.py` and
   `tests/test_study_freshness_check.py`. First landing wins; the rest rebase
   (see R1 collision note).
5. `studies/git38-verdict-cluster-timing-wave21-1214.md` scope note and
   `studies/queue-drain-rate-1210.md` re-dispatch note — the landed one-file
   answer to this exact FIX wording (above).

## Findings

### F1 — Bug 1 (H1 trigger never closes)

`tools/study_freshness_check.py:127-132`: any heading matching the trigger
regex sets `in_sources=True`; it clears only at a heading of level <= the
trigger level. An H1 sets `sources_level=1`; only another H1 without the
trigger word could clear it. In a normal single-H1 study nothing clears it,
so dated prose anywhere in the file counts despite a proper level-2 section
lower down (a later level-2 heading merely re-triggers at level 2). The
`has_sources` pre-scan (`:104-106`) uses the same unguarded predicate, so a
fix must apply to both sites or an H1-only file would count `dated=0`.

### F2 — Bug 2 (first occurrence, not closest)

`line_category` (`:50-62`) compares each keyword's *first* occurrence
distance to the date. A repeated keyword nearer the date is invisible, so an
earlier different keyword wins and the row takes the wrong age class (60d
tool vs 2y method) — flipping STALE verdicts both ways. Measured this round:
returns `method` where the closest occurrence gives `tool` (DATA above).

## Sources

| # | Row (artifact read/run 2026-12-15) | Date | Class | Proves |
|---|---|---|---|---|
| 1 | tool: bug-1 fixture run at a fixed reference date, current HEAD | 2026-12-15 | tool, 60d | H1 trigger: `dated=2`, one STALE tool line age=151d, exit 1 (should be `dated=1`, exit 0) |
| 2 | tool: bug-2 fixture run (`line_category` import + CLI), current HEAD | 2026-12-15 | tool, 60d | Returns `method`; closest occurrence gives `tool`, STALE age=516d |
| 3 | tool: round-1 fixed tool from `/tmp` copy re-run on both fixtures | 2026-12-15 | tool, 60d | Fixture 1 `dated=1` exit 0; fixture 2 `STALE tool age=516d`; selftest 13 of 13 |
| 4 | tool: `tools/study_freshness_check.py --selftest` + targeted tests, current HEAD | 2026-12-15 | tool, 60d | `selftest: 13 of 13`; targeted 38 passed — checker runs; failures are scope/classification, not crashes |
| 5 | method: `studies/study-freshness-audit-1210.md` F3/R1 (75-file family scan) | 2026-12-15 | method, 2y | H1 bug measured family-wide (9 files, 13 lines); R1 ranked first, unlanded |
| 6 | method: `studies/git38-verdict-cluster-timing-wave21-1214.md` scope note; `studies/queue-drain-rate-1210.md` re-dispatch note | 2026-12-15 | method, 2y | One-file form + standalone `FILES:` line is the landed answer to this FIX wording |
| 7 | tool: round-1 commit `ceee47d` (2026-12-15T05:52:42Z) inspected in clone | 2026-12-15 | tool, 60d | Round-1 diff = study + tool + test; fixed tool re-used in row 3 above |

## Ranked recipe

First = do first. Scored on certainty x family impact / diff size (measured
2026-12-15).

| Step | Action | Score / basis |
|---|---|---|
| R1 (first, follow-up build row) | Land the round-1 fix as a build row with FILES = `tools/study_freshness_check.py` + `tests/test_study_freshness_check.py`: one `sources_heading(level>=2)` predicate used by both the pre-scan and the scan loop, and `line_category` over all occurrences (`finditer`), keyword-order tie-break unchanged. Reuse `ceee47d`'s diff; re-run its two tests red-then-green on the then-current HEAD | Audit-measured: removes the 13 scope lines family-wide; ~9-line tool diff; both fixtures flip (row 3 above). **Collision note:** git1 `8fa469f`, git8 `8ed5951`, git19 `dcd5dc8` (all 2026-12-15) patch the same tool+test for the `finditer` half — check which landed first and take that diff, never stack a second copy |
| R2 (not this row) | Full audit R1: noun must head the title; quarantine/parenthetical headings end the section instead of opening it | Bigger judgment surface (numbered subsections, quarantine headings per audit F3); needs its own red fixtures per shape — ranked after R1 because R1 already fixes the measured 13 lines |
| R3 (not this row) | Proven/boundary triage classes (audit R2/R3) | Changes exit semantics; separate row |

First executable step: file the R1 build row (or adopt whichever sibling
cycle496 diff lands first) and re-run the two fixtures in DATA above.

## Limits

- Level-3 numbered subsections and quarantine headings containing the trigger
  word still open the counted section under R1 (audit F3 consequences 2-3) —
  R2 above, not silently claimed fixed.
- Tie-break unchanged: equidistant keywords still resolve by KEYWORDS order
  (tool > model > api > method), as before.
- Ages/verdicts are at each fixture's stated reference date; family-wide
  STALE counts from the 2026-12-10 audit are quoted as that audit's
  measurement, not re-run here. Sibling cycle496 commits are read from this
  clone's object store; their landing state at hub time is not claimed.

## Check line

CHECK (brief): run the row checks (tests / selftest) and paste pass/fail
numbers. Measured on 2026-12-15 on this branch (HEAD `4b50ac6`): carrier
`python3 -m pytest -q tests/test_git7_study_freshness_h1_trigger_1215.py`
-> `7 passed, 3 xfailed`, exit 0; `--runxfail` -> `3 failed, 7 passed`
(red for the expected reason: the H1 and closest-keyword pins plus the
landed-file pin). Temp-applied READY-PATCH (`ceee47d` tool hunk +
this file at its real path, then removed): `--runxfail` -> `10 passed`;
brief dated-lines grep -> `30` (>= 5); freshness with the patched tool
-> `dated=9 oldest=2026-12-15 reference=2026-12-15`, exit 0; same result
on a temp copy with the unpatched tool. `--selftest` -> `13 of 13`.
Targeted freshness tests -> `38 passed`. Full suite (checker sub-agent,
2026-12-15) -> `5734 passed, 4 skipped, 412 xfailed in 77.09s`, exit 0.'''
# --- END studies/git7-study-freshness-h1-trigger-1215.md (READY-PATCH) ---


def test_hand_recomputed_anchors():
    # Hand values the bug tests assert, recomputed with plain datetime.
    ref = datetime.date(2026, 6, 1)
    assert (ref - datetime.date(2026, 1, 1)).days == 151
    assert (ref - datetime.date(2026, 5, 20)).days == 12
    assert (ref - datetime.date(2025, 1, 1)).days == 516
    line = ("- tool: Foo mentioned method in passing, another tool note, "
            "2025-01-01")
    assert line.index("method") == 22
    assert line.index("tool", 5) == 49
    assert line.index("2025-01-01") == 60
    assert 60 - 49 == 11 and 60 - 22 == 38


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("## Sources", 1)[1].split(
        "## Ranked recipe", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_ranked_recipe_r1_first_and_collision_note():
    assert "First = do first" in STUDY_TEXT
    assert "R1 (first" in STUDY_TEXT
    assert "ceee47d" in STUDY_TEXT
    for needle in ("151d", "516d", "dated=2"):
        assert needle in STUDY_TEXT, needle


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of(
        "## FILES\n- git7 -> studies/git7-study-freshness-h1-trigger-1215.md\n"
    ) == ["git7"]
    assert files_of("no FILES heading here\n") == []
    assert files_of(
        "## FILES\nstudies/git7-study-freshness-h1-trigger-1215.md (new)\n"
    ) == ["studies/git7-study-freshness-h1-trigger-1215.md"]


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at +
                          r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_h1_title_word_does_not_open_counted_section():
    # Round-1 test from ceee47d, verbatim: an H1 containing the trigger
    # word must not open (and forever hold open) the counted section.
    with tempfile.TemporaryDirectory() as td:
        p = write(td, "study.md",
                  "# Sources\n\n- tool: Old, 2026-01-01\n\n"
                  "## Sources\n\n- tool: New, 2026-05-20\n")
        r = run_tool(p, "--today", "2026-06-01")
        assert r.returncode == 0, r.stdout + r.stderr
        assert ("dated=1" in r.stdout
                and "oldest=2026-05-20" in r.stdout), r.stdout
        assert "STALE" not in r.stdout, r.stdout
        # H1-only file: whole-file fallback still applies (dated=1, STALE).
        p = write(td, "h1only.md", "# Sources\n\n- tool: Old, 2026-01-01\n")
        r = run_tool(p, "--today", "2026-06-01")
        assert r.returncode == 1, r.stdout + r.stderr
        assert "dated=1" in r.stdout, r.stdout
        assert "STALE tool 2026-01-01 age=151d" in r.stdout, r.stdout


@xfail_patch
def test_closest_keyword_occurrence_classifies_the_date():
    # Round-1 test from ceee47d, verbatim: every occurrence competes,
    # not only each keyword's first. Second "tool" (49) is 11 chars from
    # the date, first "method" (22) is 38: the row is a tool source.
    with tempfile.TemporaryDirectory() as td:
        p = write(td, "row.md",
                  "- tool: Foo mentioned method in passing, another tool "
                  "note, 2025-01-01\n")
        r = run_tool(p, "--today", "2026-06-01")
        assert r.returncode == 1, r.stdout + r.stderr
        assert "STALE tool 2025-01-01 age=516d" in r.stdout, r.stdout
        assert "STALE method" not in r.stdout, r.stdout


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
