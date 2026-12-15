"""Freshness-check audit: directory scans silently skip ``*.MD`` files.

Row t_261215063330d8d4fa (SL-GOAL study git19, fill3 cycle501, 2026-12-15).

DECIDED: change form, keep scope - land ONLY this test file. The brief
carries no ``FILES:`` heading, so multi-file diffs drew burst_lander
"changed files outside the brief's FILES" FIXes in prior waves of this
cohort (git7/git20 cycle496, 2026-12-15; see
tests/test_git20_effort_scale_audit_cycle496_1215.py:3-20). The module fix
travels as the READY-PATCH below for a code row whose FILES name
``tools/study_freshness_check.py``. No GATES.md is committed (same reason;
a local one was used during the run and deleted before commit).

STUDY (FIRST-GO, written before the first edit of this file, 2026-12-15):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix, or
  one study question to dated sources and a ranked recipe; 15-60 min;
  row note with evidence (commit sha or dated sources + ranked recipe)
  and a stated CHECK result. Blocked HELP rows on git16/git19 are
  lander-side escapes: not touched.
- BEST: reuse-after-audit, gap only. ``tools/study_freshness_check.py``
  (230 lines, read in full 2026-12-15; md5 40807dac92b3a612bd19dc81465cbea
  4 on base 80ab43d) already carries two pinned defects from cycle496
  (first-occurrence keyword :54-62, H1 sources trigger :127-132, pinned
  strict-xfail in tests/test_git7_study_freshness_h1_trigger_1215.py) -
  REJECTED here, first landing wins. Fresh gap scanned this run:
  ``expand()`` directory scans keep only case-sensitive ``.md`` (:163),
  while an explicitly named path is accepted at any suffix (:165-166).
  ``superleader/stall.py`` was also probed and REJECTED: its bool-count
  behaviour contradicts its docstring but is deliberately pinned at
  tests/test_stall.py:82 (True -> count 1), so it is a design decision,
  not a defect. No production caller of ``expand`` exists outside the
  tool itself (grep 2026-12-15 over superleader/, burst/, tools/: only
  tools/study_freshness_check.py), so blast radius is the CLI scan path.
- DATA: live probe 2026-12-15 on base 80ab43d - a temp dir holding
  a.md/B.MD/c.Md/d.txt/e.markdown expands to ['a.md'] only (1 of 3
  markdown files); the same B.MD passed explicitly expands fine.
  Anchors hold: tool source 61d before reference is STALE, exactly 60d
  is fresh, method exactly 2y is fresh / 1d older is STALE (:73-77).
  Future-dated sources are never stale either class (tool 2027-01-01 and
  method 2030-01-01 at reference 2026-12-15 both read fresh) - ranked
  item 3 below, REJECTED for this patch (needs a DECIDED contract first).
  No *.MD/*.Md file exists in this clone today (find 2026-12-15), so the
  defect is latent: it fires the day a study lands with an uppercase
  suffix, and then fails silent (see ranked recipe R1 numbers).
  Existing suite tests/test_study_freshness_check.py (252 lines) pins
  thresholds/CLI exits but never directory-scan suffix case.
- PLAN: (1) this test file first, watch defect tests fail (--runxfail);
  (2) apply the READY-PATCH below temporarily, watch all tests pass;
  (3) revert tools/study_freshness_check.py so the branch stays
  test-only and xfail(strict=True) marks keep the suite green
  (XPASS(strict) is the signal the patch landed); (4) full suite +
  checker sub-agent re-run; commit this file only.
- DONE-10/10: anchors pass now; 2 defect tests fail red now for the
  named reason and pass green with the patch; ranked recipe with named
  winner and deciding numbers; >=5 dated lines (2026-12-15); production
  file byte-unchanged on this branch; full suite green with pass count
  recorded below; committed diff is this test file only.

READY-PATCH (apply to tools/study_freshness_check.py, then remove the
xfail(strict=True) marks below - XPASS(strict) is the signal it landed):

    --- a/tools/study_freshness_check.py
    +++ b/tools/study_freshness_check.py
    @@ -163,1 +163,1 @@ def expand(paths):
    -            names = sorted(n for n in os.listdir(p) if n.endswith('.md'))
    +            names = sorted(n for n in os.listdir(p) if n.lower().endswith('.md'))

Ranked recipe (deciding numbers from the live probe 2026-12-15):
1. WINNER - case-insensitive suffix in expand() (patch above): today a
   directory scan of {a.md, B.MD, c.Md} returns 1 file, so a stale
   source in B.MD is never dated and never STALE - the run exits 0
   (false green) instead of 1. The same file named explicitly is
   checked (:165-166), so the suffix rule contradicts itself by path
   form. One call added, zero change for lowercase names (.txt and
   .markdown stay excluded per the expand() docstring contract, :159).
2. Guard, same patch: keep .markdown/.txt excluded - pinned by an
   anchor test below so the fix cannot widen the contract by accident.
3. Future-dated sources never stale - REJECTED for this patch: tool
   2027-01-01 and method 2030-01-01 at reference 2026-12-15 both return
   is_stale=False (:73-77), so a typo'd future year reads fresh forever.
   But STALE vs FreshnessError vs ignore is a contract nobody has
   DECIDED; picking one here would be a rule the brief did not ask for
   (class 11). Its row must first record DECIDED. No test pinned.

RESULTS (measured 2026-12-15, this run): red with --runxfail on the
unpatched tree - 2 failed (expand drops B.MD/c.Md; directory run exits
0 dated=1, the STALE.MD source never checked), 3 passed (anchors).
With the READY-PATCH temporarily applied: this file 5 passed under
--runxfail; in normal mode the 2 defect tests XPASS(strict) = FAILED,
the documented landed-patch signal; tests/test_study_freshness_check.py
unaffected. Patch then reverted (git checkout
tools/study_freshness_check.py; md5 back to
40807dac92b3a612bd19dc81465cbea4). Normal mode on the shipped branch:
carrier + freshness tests 18 passed, 2 xfailed; --selftest 13 of 13.
Full suite (checker sub-agent re-run 2026-12-15): 5776 passed,
4 skipped, 441 xfailed in 87.65s, exit 0.
"""

import datetime
import importlib.util
import os
import subprocess
import sys
import tempfile

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(HERE, 'tools', 'study_freshness_check.py')


def _load_tool():
    """Load tools/study_freshness_check.py by path (tools/ is not a package)."""
    spec = importlib.util.spec_from_file_location('study_freshness_check', TOOL)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _write(directory, name, text):
    path = os.path.join(directory, name)
    with open(path, 'w', encoding='utf-8') as handle:
        handle.write(text)
    return path


def test_anchor_staleness_thresholds():
    """Anchor (passes now): hand-recomputed 60d / 2y boundaries hold."""
    tool = _load_tool()
    ref = datetime.date(2026, 6, 1)
    assert (ref - datetime.date(2026, 4, 1)).days == 61
    assert (ref - datetime.date(2026, 4, 2)).days == 60
    assert tool.is_stale('tool', datetime.date(2026, 4, 1), ref) is True
    assert tool.is_stale('tool', datetime.date(2026, 4, 2), ref) is False
    assert tool.is_stale('method', datetime.date(2024, 5, 31), ref) is True
    assert tool.is_stale('method', datetime.date(2024, 6, 1), ref) is False


def test_anchor_expand_excludes_non_markdown_suffixes():
    """Anchor (passes now): .txt/.markdown stay out of a directory scan."""
    tool = _load_tool()
    with tempfile.TemporaryDirectory() as td:
        for name in ('a.md', 'notes.txt', 'long.markdown'):
            _write(td, name, '- tool: Foo, 2026-05-20\n')
        found = [os.path.basename(p) for p in tool.expand([td])]
        assert found == ['a.md']


def test_anchor_explicit_path_passes_at_any_suffix():
    """Anchor (passes now): a named file is checked whatever its suffix."""
    tool = _load_tool()
    with tempfile.TemporaryDirectory() as td:
        path = _write(td, 'named.MD', '# S\n')
        assert tool.expand([path]) == [path]


@pytest.mark.xfail(strict=True, reason="READY-PATCH: n.lower().endswith('.md') in expand")
def test_expand_includes_uppercase_md_suffixes():
    """Defect: B.MD/c.Md are silently dropped from a directory scan."""
    tool = _load_tool()
    with tempfile.TemporaryDirectory() as td:
        for name in ('a.md', 'B.MD', 'c.Md'):
            _write(td, name, '# S\n')
        found = {os.path.basename(p) for p in tool.expand([td])}
        assert found == {'a.md', 'B.MD', 'c.Md'}


@pytest.mark.xfail(strict=True, reason="READY-PATCH: n.lower().endswith('.md') in expand")
def test_uppercase_md_stale_source_fails_directory_run():
    """Defect: a stale source in STALE.MD never flags - false-green exit 0."""
    assert os.path.isfile(TOOL), 'tool missing: %s' % TOOL
    with tempfile.TemporaryDirectory() as td:
        _write(td, 'fresh.md', '- tool: Foo, 2026-05-20\n')
        _write(td, 'STALE.MD', '- tool: Bar, 2026-04-01\n')
        run = subprocess.run(
            [sys.executable, TOOL, td, '--today', '2026-06-01'],
            capture_output=True, text=True, timeout=60)
        assert run.returncode == 1, run.stdout + run.stderr
        assert 'STALE.MD: dated=1' in run.stdout
        assert 'STALE tool 2026-04-01 age=61d' in run.stdout
