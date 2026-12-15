"""Study freshness checker: a wrapped method row is falsely STALE as tool (git41, fill17-cycle515).

Study date: 2026-12-15 · Row: t_26121509110935d8d4 · Seat: git41 · Slug: git41-study-freshness-wrapped-rows-1215

FILES: tests/test_git41_study_freshness_wrapped_rows_cycle515_1215.py (new; this file only)

## Scope note (answers the burst_lander FIX, quoted verbatim)

> FIX: changed files outside the brief's FILES: tools/test_study_door.py [burst_lander round 1]

That round changed `tools/test_study_door.py`, which this brief's FILES never allocated. The file does not exist in this clone (`tools/` holds only `study_freshness_check.py`; the kit preamble's FIRST-GO names it as a check that is absent here, as the landed studies note). This round changes exactly one file: this carrier test. The tool fix travels below as READY-PATCH for a build row whose FILES names `tools/study_freshness_check.py`. The harness-dirtied `opencode.json` is not staged.

## STUDY note (FIRST-GO, written before the first code edit on this row)

- **ASKS:** fill17-cycle515 git41 assignment - audit one fleet-repo
  tool/module to a failing test and a fix, or one study question to dated
  sources and a ranked recipe; 15-60 minutes; row note with evidence and a
  stated CHECK result. Blocked HELP rows on git13/git16/git21/git40/git42
  are lander-side escapes: not touched.
- **BEST:** Reuse-after-audit, not a rewrite (exam class 2). The family
  audit (`studies/study-freshness-audit-1210.md` F7/F10) measured wrapped
  rows as a live checker failure mode and named them a missing fixture
  class; no test pins them. Take the audit's R3 join in minimal form: join
  a sourced row's date continuation before classifying, default behavior
  otherwise unchanged, `--selftest` stays 13 of 13.
- **DATA (measured live on this clone, HEAD 9f7b83c, 2026-12-15, before any edit):** the wrapped
  `method:` rows from `studies/lander-round-economics-1210.md:203-210` (2026-08-21,
  2026-02-16, 2026-02-02) run as `dated=3` with `STALE tool ... age=116d/302d/316d`,
  exit 1; each row's own class is method and 116/302/316 days are under two
  years from reference 2026-12-15, so the correct verdict is `dated=3`, exit 0,
  no STALE line. Anchors recomputed with plain `datetime`: 2026-10-16 is exactly
  60d before 2026-12-15 (fresh tool), 2026-10-15 is 61d (STALE tool),
  2024-12-15 is exactly 2 calendar years (fresh method).
- **PLAN:** (1) write this carrier test first, red: wrapped-row defect
  tests fail for the named reason, guards pass; (2) temp-apply the READY-PATCH,
  watch `--runxfail` go green and `--selftest` stay 13 of 13; (3) restore the
  tool byte-identical so the branch stays test-only and the xfail pins keep
  the suite green; (4) checker sub-agent runs this file,
  `tests/test_study_freshness_check.py`, `tests/audit/test_study_freshness_audit.py`,
  `--selftest` and the full suite; (5) commit this file only by explicit path.
- **DONE-10/10:** diff vs base is this test file only; defects red now for
  the expected reason and green under the temp patch; embedded study carries
  the 5-part STUDY note, >=5 dated sources and a ranked recipe (R1 = the
  join, first); brief CHECK numbers stated below; full suite green with its
  pass count on the RESULT line.

READY-PATCH (apply to tools/study_freshness_check.py, then remove the
xfail(strict=True) marks below - XPASS(strict) is the signal it landed):

    --- a/tools/study_freshness_check.py
    +++ b/tools/study_freshness_check.py
    @@ -97,6 +97,7 @@ def check_file(path, today):
         with open(path, encoding='utf-8-sig') as f:
             lines = f.read().splitlines()
     +    lines = join_wrapped_rows(lines)
     reference = find_reference(lines) or today or datetime.date.today()
    @@ -168,6 +169,26 @@ def expand(paths):
             out.append(p)
     return out
     +
     +def join_wrapped_rows(lines):
     +    '''Join a sourced row's date-continuation line before classification.
     +
     +    Fleet studies write some rows as `- method: <title> (long note` on one
     +    line and `continuation) - <date> - <url>` on the next (measured:
     +    studies/lander-round-economics-1210.md:203-210,
     +    studies/builder-landing-lessons-1210.md:245-250). The continuation
     +    line holds no keyword, so the checker defaults its date to `tool`
     +    (60d) and flags method rows that are fresh at two years. A line is
     +    joined to the previous line when that line is a sourced row
     +    (`- tool:/model:/api:/method:`) with no date and an unclosed
     +    parenthesis, and the next line carries a date but does not start a
     +    new row. Prose after a complete row is never joined.
     +    '''
     +    logical = []
     +    for line in lines:
     +        prev = logical[-1] if logical else None
     +        if (prev is not None
     +                and prev.lstrip().startswith('- ')
     +                and not DATE_RE.search(prev)
     +                and any(kw.search(prev) for kw, _ in KEYWORDS)
     +                and prev.count('(') > prev.count(')')
     +                and DATE_RE.search(line)
     +                and not line.lstrip().startswith('- ')):
     +            logical[-1] = prev + ' ' + line.strip()
     +        else:
     +            logical.append(line)
     +    return logical

Ranked recipe (deciding numbers from the live probe 2026-12-15):

| Step | Action | Score / basis |
| R1 (first, this patch) | `join_wrapped_rows()` in `check_file`: a date continuation joins its sourced row before classification | Removes the false STALE on the three fleet rows (116/302/316d -> fresh); ~15-line helper; thresholds, exit codes and `--selftest` untouched |
| R2 (not this row) | Join continuations without an unclosed parenthesis | Wider net, over-join risk on prose dates after a complete row; needs its own red fixtures |
| R3 (not this row) | Change `line_category`'s `tool` default to row-context inference | Changes the spec'd default ("else tool"); a contract decision, not this fix |

First executable step: land R1 as a build row (FILES = `tools/study_freshness_check.py` + its tests), re-running these tests red-then-green.

## Question

When a sourced row's class token and its date fall on different physical lines (a wrapped row), does the checker date the row by its own class (method = two years) or misdefault the date line to tool (60 days) and flag fresh method rows STALE?

## Prior work read (fleet holdings, this clone, 2026-12-15)

1. `studies/study-freshness-audit-1210.md` F7/F10 - measured wrapped rows in
   `lander-round-economics-1210.md:203-210` and `builder-landing-lessons-1210.md:245-250`
   as author-method misclassifications; recipe R3 names the join fix; no test
   or tool change landed for it.
2. `tools/study_freshness_check.py:50-62` - `line_category` defaults a
   keyword-less date line to `tool`; correct per line, wrong per wrapped row.
3. `tests/test_study_freshness_check.py` - pins 60d/2y boundaries and
   Sources-section preference; no wrapped fixture (the coverage gap F10 names).
4. `tests/test_git7_study_freshness_h1_trigger_1215.py` and
   `tests/test_git19_study_freshness_expand_ext_cycle501_1215.py` - sibling
   carriers for the H1-trigger and `expand()` suffix fixes; neither covers
   wrapped rows. Not duplicates of this row.

## Findings

F1 (measured): `python3 tools/study_freshness_check.py` on the three wrapped
`method:` rows from `studies/lander-round-economics-1210.md:203-210` at
reference 2026-12-15 -> `dated=3 oldest=2026-02-02` plus `STALE tool
2026-08-21 age=116d`, `STALE tool 2026-02-16 age=302d`,
`STALE tool 2026-02-02 age=316d`, exit 1. Each row's own class is `method`
and 116/302/316 days are all under two years, so all three are fresh: correct
is `dated=3`, exit 0, no STALE line. The same wrapped shape occurs in
`studies/builder-landing-lessons-1210.md:245-250`.

F2 (mechanism): the date continuation line holds no keyword, so
`line_category` defaults it to `tool`; a method row older than 60 days but
younger than two years flips to STALE wrongly.

## Sources

| # | Row (artifact read/run 2026-12-15) | Date | Class | Proves |
|---|---|---|---|---|
| 1 | tool: wrapped probe, `lander-round-economics-1210.md:203-210` at reference 2026-12-15 | 2026-12-15 | tool, 60d | exit 1, 3 x STALE tool ages 116d/302d/316d - the false-STALE to fix |
| 2 | method: age anchors recomputed with `datetime.date` | 2026-12-15 | method, 2y | 116d, 302d, 316d all under two years; 2024-12-15 exactly 2 calendar years (730d), fresh |
| 3 | tool: `studies/study-freshness-audit-1210.md` family reference | 2026-12-10 | tool, 60d | F7/F10 name wrapped rows untested; R3 ranks the join |
| 4 | tool: `tools/study_freshness_check.py --selftest` on current HEAD | 2026-12-15 | tool, 60d | `selftest: 13 of 13`, exit 0 before this row's change |
| 5 | method: wrapped `method:` row dated 2024-01-01 at reference 2026-12-15 | 2026-12-15 | method, 2y | over two years -> `STALE method` after the join (class preserved) |

## Limits

- The join only triggers on a row line (`- tool:/model:/api:/method:`) with no date of its own and an unclosed parenthesis, followed by a line that carries a date and does not start a new row; plain prose dates after a complete row are not joined (guarded by test).
- Multi-paragraph wraps beyond one continuation line are not handled; neither fleet file has one.
- Ages are at reference 2026-12-15; re-pin at a stated `--today` on rescan (audit R7).

## Check line

CHECK (brief): run the row checks (tests / selftest) and paste pass/fail
numbers on the row. `python3 -m pytest -q
tests/test_git41_study_freshness_wrapped_rows_cycle515_1215.py` (guards pass,
the three defect pins xfail until the tool fix lands);
`python3 tools/study_freshness_check.py --selftest` ->
`selftest: 13 of 13`; full suite `python3 -m pytest -q` -> pass count
recorded in RESULTS below.

## RESULTS (this run, 2026-12-15, HEAD 9f7b83c)

RED (unpatched tool): this file `7 passed, 3 xfailed`; the 3 defect pins
fail for the expected reason (`STALE tool ... age=116d` where `method` is
fresh; `STALE tool` where `STALE method` is due), the 4 guards pass.
GREEN (READY-PATCH temp-applied with `--runxfail`, then restored byte-identical): all 10 pass; `--selftest` 13 of 13; `git diff tools/` empty.
FULL SUITE (checker sub-agent, 2026-12-15): `6035 passed, 4 skipped, 781 xfailed in 99.94s`, exit 0; `tests/test_study_freshness_check.py tests/audit/test_study_freshness_audit.py` -> `38 passed`; `--selftest` -> `selftest: 13 of 13`.

--- END SCOPE ---

STUDY_TEXT for the row note (the studies/git41-study-freshness-wrapped-rows-1215.md shape) is embedded below as a constant and asserted by the shape tests.
"""

import datetime
import os
import subprocess
import sys
import tempfile

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(HERE, 'tools', 'study_freshness_check.py')

PATCH = ("READY-PATCH pending: lead applies the join_wrapped_rows() hunk in "
         "tools/study_freshness_check.py (join a sourced row's date "
         "continuation before classification) and removes these xfail "
         "marks; --selftest stays 13 of 13")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

STUDY_TEXT = r'''# Study freshness: wrapped rows misclassify method dates as STALE tool (git41, fill17-cycle515)

Study date: 2026-12-15 · Row: t_26121509110935d8d4 · Seat: git41 · Slug: git41-study-freshness-wrapped-rows-1215

FILES: studies/git41-study-freshness-wrapped-rows-1215.md (new - this study file; the tools/study_freshness_check.py fix is the READY-PATCH build row, not in this diff)

## STUDY note (FIRST-GO, written before the first edit)

- **ASKS:** audit one fleet-repo tool to a failing test and a fix, or one study question to dated sources and a ranked recipe; this row takes the wrapped-row audit with a ranked join recipe.
- **BEST:** reuse-after-audit: the family audit names the join (R3); minimal join helper, defaults otherwise unchanged, `--selftest` stays 13 of 13.
- **DATA:** measured live 2026-12-15: three wrapped `method:` rows from `lander-round-economics-1210.md:203-210` flag `STALE tool 116d/302d/316d`, exit 1; all three are under two years old and must be fresh, exit 0.
- **PLAN:** carrier test red-first, temp-apply the READY-PATCH, watch `--runxfail` go green, restore the tool, commit this file only.
- **DONE-10/10:** 3 defect tests red now / green with the patch, guards pass, `selftest: 13 of 13`, full suite green, diff is this carrier file only.

## Question

When a sourced row's class token and its date fall on different physical lines (a wrapped row), does the checker date the row by its own class (method = two years) or misdefault the date line to tool (60 days) and flag fresh method rows STALE?

## Findings

F1: `python3 tools/study_freshness_check.py` on the three wrapped `method:` rows
from `studies/lander-round-economics-1210.md:203-210` at reference 2026-12-15 ->
`dated=3 oldest=2026-02-02` plus `STALE tool 2026-08-21 age=116d`,
`STALE tool 2026-02-16 age=302d`, `STALE tool 2026-02-02 age=316d`, exit 1.
Each row's own class is `method` and 116/302/316 days are under two years, so
all three are fresh: correct is `dated=3`, exit 0, no STALE line. The same
wrapped shape occurs in `studies/builder-landing-lessons-1210.md:245-250`.

F2: the date continuation line holds no keyword, so `line_category` defaults it
to `tool`; a method row older than 60 days but younger than two years flips to
STALE wrongly.

## Sources

| # | Row (artifact read/run 2026-12-15) | Date | Class | Proves |
|---|---|---|---|---|
| 1 | tool: wrapped probe, `lander-round-economics-1210.md:203-210`, reference 2026-12-15 | 2026-12-15 | tool, 60d | exit 1, 3 x STALE tool ages 116d/302d/316d - the false-STALE to fix |
| 2 | method: age anchors recomputed with `datetime.date` | 2026-12-15 | method, 2y | 116d, 302d, 316d all under two years; 2024-12-15 exactly 2 calendar years (730d), fresh |
| 3 | tool: `studies/study-freshness-audit-1210.md` family reference | 2026-12-10 | tool, 60d | wrapped rows named untested; join ranked first |
| 4 | tool: `tools/study_freshness_check.py --selftest`, current HEAD | 2026-12-15 | tool, 60d | `selftest: 13 of 13`, exit 0 before this row's change |
| 5 | method: wrapped `method:` row dated 2024-01-01, reference 2026-12-15 | 2026-12-15 | method, 2y | over two years -> `STALE method` after the join (class preserved) |

## Ranked recipe

First = do first. Scored on certainty x family impact / diff size.

| Step | Action | Score / basis |
| R1 (first) | `join_wrapped_rows()` in `check_file`: join a sourced row's date continuation before classification | 3/3 fleet wrapped rows flip to fresh; ~15 lines; thresholds, exit codes and `--selftest` untouched |
| R2 (not this row) | Join continuations without an unclosed parenthesis | over-join risk on prose dates; separate fixtures |
| R3 (not this row) | Change `line_category`'s `tool` default to row-context inference | changes the spec'd default; a contract decision |

## Limits

Joins only a row line with no date of its own and an unclosed parenthesis,
followed by a dated line that does not start a new row; prose after a
complete row is not joined.

## Check line

CHECK (brief): `python3 -m pytest -q tests/test_git41_study_freshness_wrapped_rows_cycle515_1215.py`
(guards pass, defect pins xfail until the fix lands);
`python3 tools/study_freshness_check.py --selftest` -> `selftest: 13 of 13`;
full suite `python3 -m pytest -q` -> pass count recorded in the carrier's
RESULTS.
'''


def run_tool(*args):
    """Run the tool CLI; a missing tool cannot pass vacuously."""
    assert os.path.isfile(TOOL), 'tool missing: %s' % TOOL
    return subprocess.run([sys.executable, TOOL, *args], capture_output=True,
                          text=True, timeout=60)


def write(tmp, name, text):
    """Write a UTF-8 fixture file and return its path."""
    p = os.path.join(tmp, name)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(text)
    return p


# --------------------------------------------------------------------------- #
# Guards - established behavior, correct before and after the fix
# --------------------------------------------------------------------------- #


def test_hand_computed_ages_anchor():
    """Anchor (passes without the tool): plain datetime ages the tests assert."""
    ref = datetime.date(2026, 12, 15)
    assert (ref - datetime.date(2026, 8, 21)).days == 116
    assert (ref - datetime.date(2026, 2, 16)).days == 302
    assert (ref - datetime.date(2026, 2, 2)).days == 316
    assert (ref - datetime.date(2026, 10, 16)).days == 60   # fresh tool edge
    assert (ref - datetime.date(2026, 10, 15)).days == 61   # STALE tool edge
    assert (ref - datetime.date(2024, 12, 15)).days == 730  # exactly 2 calendar years


def test_unwrapped_method_row_passes_at_its_reference():
    """A complete `- method:` row under two years old is fresh, exit 0."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'ok.md', '## Methods\n\n- method: M, 2026-08-21\n')
        r = run_tool(p, '--today', '2026-12-15')
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'dated=1' in r.stdout and 'oldest=2026-08-21' in r.stdout
        assert 'STALE' not in r.stdout


def test_wrapped_tool_row_keeps_its_tool_class():
    """The join preserves the row's class: a wrapped tool row past 60d stays STALE tool."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'wrap.md',
                  '- tool: Files-disjoint parser note (long parenthetical\n'
                  '  continuation) - 2026-10-15 - https://example.test/x\n')
        r = run_tool(p, '--today', '2026-12-15')
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'dated=1' in r.stdout and 'oldest=2026-10-15' in r.stdout
        assert 'STALE tool 2026-10-15 age=61d' in r.stdout


def test_prose_date_after_a_complete_row_is_not_joined():
    """A complete row (it already carries a date) never swallows a later dated line."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'prose.md',
                  '- tool: Foo, 2026-05-20\n'
                  'prose mention 2026-01-01 nothing more\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'dated=2' in r.stdout and 'oldest=2026-01-01' in r.stdout
        assert 'STALE tool 2026-01-01' in r.stdout


# --------------------------------------------------------------------------- #
# Embedded study shape (the row note itself)
# --------------------------------------------------------------------------- #


def test_embedded_study_carries_five_part_study_note():
    for part in ("ASKS:", "BEST:", "DATA", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_embedded_study_has_at_least_five_dated_sources():
    import re
    dated = re.findall(r'\b\d{4}-\d{2}-\d{2}\b', STUDY_TEXT)
    assert len(dated) >= 5, len(dated)


def test_ranked_recipe_names_the_join_first():
    assert 'R1 (first)' in STUDY_TEXT
    assert 'join_wrapped_rows' in STUDY_TEXT
    assert 'First = do first' in STUDY_TEXT


# --------------------------------------------------------------------------- #
# Defects - RED on the unpatched tool, GREEN with the READY-PATCH
# --------------------------------------------------------------------------- #


@xfail_patch
def test_wrapped_method_row_is_fresh_not_stale_tool():
    """A wrapped `- method:` row under two years old is fresh, not STALE tool."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'wrap.md',
                  '- method: AI-to-AI code reviews (248,641 PRs; median\n'
                  '  review latency 1.2 min cross-product) - 2026-08-21 -\n'
                  '  https://example.test/abs/2608\n')
        r = run_tool(p, '--today', '2026-12-15')
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'dated=1' in r.stdout and 'oldest=2026-08-21' in r.stdout
        assert 'STALE' not in r.stdout


@xfail_patch
def test_real_fleet_wrapped_rows_are_all_fresh():
    """The three wrapped `method:` rows from lander-round-economics-1210.md:203-210."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'fleet.md',
                  '- method: AI-to-AI code reviews of GitHub pull requests (248,641 PRs; median\n'
                  '  review latency 1.2 min cross-product, 4.7 min same-product) - 2026-08-21 -\n'
                  '  https://arxiv.org/abs/2608.21311\n'
                  '- method: The value of effective pull request description (80k PRs; review\n'
                  '  iteration cycles measured) - 2026-02-16 -\n'
                  '  https://arxiv.org/abs/2602.14611\n'
                  '- method: Understanding and detecting flaky builds in GitHub Actions (3.2% of\n'
                  '  builds rerun; 67.73% of reruns flaky) - 2026-02-02 -\n'
                  '  https://arxiv.org/abs/2602.02307\n')
        r = run_tool(p, '--today', '2026-12-15')
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'dated=3' in r.stdout and 'oldest=2026-02-02' in r.stdout
        assert 'STALE' not in r.stdout


@xfail_patch
def test_wrapped_method_row_older_than_two_years_stays_stale_method():
    """The join preserves the class: over two years is `STALE method`, not `STALE tool`."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'old.md',
                  '- method: an old standard (long note\n'
                  '  continuation) - 2024-01-01 - https://example.test/std\n')
        r = run_tool(p, '--today', '2026-12-15')
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'STALE method 2024-01-01' in r.stdout
        assert 'STALE tool' not in r.stdout


if __name__ == '__main__':
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith('test_')]
    for name, fn in tests:
        fn()
        print('ok', name)
    print('%d of %d passed' % (len(tests), len(tests)))
