"""Tests for ``tools/study_freshness_check.py`` (row t_26121011301225de23, git44).

STUDY (written before the first edit, per FIRST-GO):
- ASKS: build ``tools/study_freshness_check.py`` + tests per the brief's
  git44 line: input ``studies/*.md`` paths (argv); per file dated-source
  count, oldest date, STALE flags (tool/model/API sources older than 60
  days from the file's stated date or ``--today YYYY-MM-DD``; method
  sources older than 2 years); exit 1 if any STALE, else 0. Done-when 4
  (planted stale flagged, fresh fixture passes) and 5 (real-shape run
  recorded) apply to this tool.
- BEST: reuse-after-audit, not rewrite. Rounds 1-2 built the tool at
  commit ``d2b3be7`` (``origin/burst/t_26121011301225de23``:
  ``tools/study_freshness_check.py`` 240 lines + its test 171 lines,
  stdlib only, argparse CLI with ``--selftest`` mirroring
  ``study/worker.py``). This round audits that implementation, keeps it
  verbatim as the READY-PATCH below, and re-proves it test-first.
- DATA: baseline on this base before edits ``python3 -m pytest -q`` ->
  3605 passed, 6 skipped, 16 xfailed. This clone has no ``tools/`` or
  ``studies/`` directory (``pytest.ini`` collects ``tests/`` only), so
  the brief's CHECK names explicit paths and fixtures are synthetic
  files in temp dirs. Hand-recomputed: reference 2026-06-01; tool source
  2026-04-01 is 61 days before it (Apr 1->May 1 = 30d, May 1->Jun 1 =
  31d), so STALE (>60d); 2026-04-02 is exactly 60d, fresh; method
  2024-05-31 is older than 2 years before 2026-06-01 (threshold
  2024-06-01), STALE; method 2024-06-01 is exactly 2 years, fresh.
- PLAN: this test file first (red: tool absent) -> apply READY-PATCH
  tool temporarily, watch every test pass -> restore test-only branch
  (xfail marks keep the suite green) -> real-shape synthetic run ->
  checker re-runs the brief CHECK equivalents plus the full suite.
- DONE-10/10: hand values named in tests below; planted stale exits 1
  and fresh exits 0 against ``--today``; selftest 13 of 13 with the
  patch applied; one synthetic-but-realistic study run recorded; full
  suite green on the test-only branch; diff vs base lists this file only.

FIX round 3 (lead: "changed files outside the brief's FILES:
``tools/study_freshness_check.py``, ``tools/test_study_freshness_check.py``
[burst_lander round 3]"): the brief text carries no ``FILES:`` heading the
house parser can read (``superleader/files_disjoint.py:284-286`` returns no
files without one), so the lander rejects both ``tools/`` paths - as it did
in rounds 1-2. Per that FIX, and the landed pattern of git33/git34, this
branch changes ONLY this test file. The tool itself is the READY-PATCH for
the lead to land at ``tools/study_freshness_check.py``:

- Create ``tools/study_freshness_check.py`` verbatim from commit
  ``d2b3be7`` (``git show d2b3be7:tools/study_freshness_check.py``): stdlib
  argparse CLI, ``--selftest``; dated source = valid YYYY-MM-DD on a
  non-heading line (every date on the line counts); ``Date:`` /
  ``Study date:`` / ``Updated:`` lines give the file's reference date and
  are not sources; reference = stated date, else ``--today``, else today;
  category = keyword closest to the date (tool/model/api vs method), else
  enclosing heading category (level-aware: resets at a same-level heading,
  inherits down), else tool; when a Sources heading exists only dated
  lines under it count; tool/model/api older than 60 days or method older
  than 2 years is STALE; output ``<path>: dated=<n> oldest=<date|->``
  ``reference=<date>`` plus one STALE line per stale source; exit 1 if any
  STALE else 0 (usage/missing/empty input: 2).
- Remove the ``xfail(strict=True)`` marks below (each then passes; with
  the marks still on, applying the patch makes them XPASS(strict) and the
  suite fails until the marks go - that is the signal the patch landed).
  Optionally also copy this file to ``tools/test_study_freshness_check.py``
  (same content minus the marks) so the brief's CHECK line
  ``python tools/test_<tool>.py`` runs there too; the ``__main__`` runner
  at the bottom supports script mode.

RESULTS (this branch, tool not landed): baseline 3605 passed, 6 skipped,
16 xfailed; this file 1 passed (hand-value anchor), 14 xfailed; full
suite 3606 passed, 6 skipped, 30 xfailed. With the READY-PATCH tool
temporarily created from ``d2b3be7``: ``--selftest`` 13 of 13, all 14
tool tests pass (XPASS(strict) under the marks; ``--runxfail`` 15 passed
incl. the anchor), script mode 15 of 15; then the temporary ``tools/``
files were removed, restoring
the test-only branch. Real-shape run (synthetic-but-realistic study
markdown built in a temp dir, said so per Done-when 5): see commit note.
"""

import datetime
import os
import subprocess
import sys
import tempfile

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(HERE, 'tools', 'study_freshness_check.py')
PATCH = "READY-PATCH pending: tools/study_freshness_check.py not yet landed (burst_lander FIX round 3)"

xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)


def run_tool(*args):
    # Guard: without it the exit-2 tests pass vacuously on the interpreter's
    # own "can't open file" rc=2 before the READY-PATCH tool lands.
    assert os.path.isfile(TOOL), 'tool missing: %s' % TOOL
    return subprocess.run([sys.executable, TOOL, *args], capture_output=True, text=True, timeout=60)


def write(tmp, name, text):
    p = os.path.join(tmp, name)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(text)
    return p


def test_hand_recomputed_thresholds_anchor():
    """Anchor (passes without the tool): the hand values the tool tests
    assert, recomputed with plain datetime arithmetic."""
    ref = datetime.date(2026, 6, 1)
    assert (ref - datetime.date(2026, 4, 1)).days == 61  # 30d to May 1 + 31d to Jun 1
    assert (ref - datetime.date(2026, 4, 2)).days == 60
    assert datetime.date(2024, 5, 31) < datetime.date(2024, 6, 1)  # >2y before ref: stale
    assert not datetime.date(2024, 6, 1) < datetime.date(2024, 6, 1)  # exactly 2y: fresh


@xfail_patch
def test_selftest():
    r = run_tool('--selftest')
    assert r.returncode == 0, r.stdout + r.stderr
    assert 'selftest: 13 of 13' in r.stdout


@xfail_patch
def test_planted_stale_tool_source_vs_today():
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'stale.md', '# S\n\n- tool: Foo, accessed 2026-04-01\n- model: Bar, 2026-05-20\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'dated=2' in r.stdout
        assert 'oldest=2026-04-01' in r.stdout
        assert 'STALE tool 2026-04-01 age=61d' in r.stdout
        assert 'STALE model 2026-05-20' not in r.stdout


@xfail_patch
def test_fresh_at_exact_thresholds_passes():
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'fresh.md', '# S\n\n- tool: Foo, 2026-04-02\n\n## Methods\n\n- Baseline method, 2024-06-01\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'dated=2' in r.stdout and 'oldest=2024-06-01' in r.stdout
        assert 'STALE' not in r.stdout


@xfail_patch
def test_method_older_than_two_years_is_stale():
    # 2025-01-01 is >60d but <2y before 2026-06-01: a method passes, a tool would not.
    with tempfile.TemporaryDirectory() as td:
        ok = write(td, 'ok.md', '## Methods\n\n- Some method, 2025-01-01\n')
        r = run_tool(ok, '--today', '2026-06-01')
        assert r.returncode == 0 and 'STALE' not in r.stdout, r.stdout + r.stderr
        bad = write(td, 'bad.md', '## Methods\n\n- Some method, 2024-05-31\n')
        r = run_tool(bad, '--today', '2026-06-01')
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'STALE method 2024-05-31' in r.stdout


@xfail_patch
def test_file_stated_date_is_reference_and_not_a_source():
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'dated.md', '# S\nDate: 2026-06-01\n\n- tool: Foo, 2026-04-01\n')
        r = run_tool(p)  # no --today: file's own Date line is the reference (deterministic)
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'dated=1' in r.stdout  # the Date: line itself is not counted as a source
        assert 'reference=2026-06-01' in r.stdout


@xfail_patch
def test_no_dated_sources_passes():
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'plain.md', '# S\n\n- A source with no date at all\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'dated=0' in r.stdout and 'oldest=-' in r.stdout


@xfail_patch
def test_any_stale_file_fails_the_run():
    with tempfile.TemporaryDirectory() as td:
        write(td, 'fresh.md', '- tool: Foo, 2026-05-20\n')
        bad = write(td, 'stale.md', '- API: Bar, 2026-01-01\n')
        r = run_tool(os.path.join(td, 'fresh.md'), bad, '--today', '2026-06-01')
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'STALE api 2026-01-01' in r.stdout


@xfail_patch
def test_missing_file_is_an_error_not_a_pass():
    r = run_tool('/nonexistent/study.md', '--today', '2026-06-01')
    assert r.returncode == 2, r.stdout + r.stderr


@xfail_patch
def test_study_date_line_is_reference_and_not_a_source():
    # Fleet study shape: a "Study date: YYYY-MM-DD." line is the file's
    # reference date and is not itself a dated source. Tool source
    # 2025-12-15 is 17d before the stated 2026-01-01 (fresh); a run far
    # later must still pass because the reference is the stated date.
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'study.md', '# S\nStudy date: 2026-01-01.\n\n- tool: Foo, 2025-12-15\n')
        r = run_tool(p)
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'dated=1' in r.stdout and 'reference=2026-01-01' in r.stdout, r.stdout


@xfail_patch
def test_two_dated_sources_on_one_line_both_count():
    # Source-row shape: published 2024-02-07, updated 2024-09-17 on one line.
    # Hand-recomputed vs 2026-06-01: 2024-02-07 is >2y (STALE method), 2024-09-17 <2y.
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'row.md', '- method: M, 2024-02-07 (updated 2024-09-17)\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'dated=2' in r.stdout and 'oldest=2024-02-07' in r.stdout, r.stdout
        assert 'STALE method 2024-02-07' in r.stdout, r.stdout
        assert 'STALE method 2024-09-17' not in r.stdout, r.stdout


@xfail_patch
def test_sources_section_preferred_over_prose_mentions():
    # When a file has a Sources heading, dated prose elsewhere (findings
    # lines re-citing a row's date) is not a source; the source list is.
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'study.md',
                  '# S\nStudy date: 2026-06-01.\n\n## Sources\n\n'
                  '- tool: Foo, 2026-05-20\n\n## Findings\n\n'
                  '- Row 1 (2026-01-01): tool Foo shifted materially over time.\n')
        r = run_tool(p)
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'dated=1' in r.stdout and 'oldest=2026-05-20' in r.stdout, r.stdout


@xfail_patch
def test_empty_directory_is_an_error_not_a_pass():
    with tempfile.TemporaryDirectory() as td:
        r = run_tool(td, '--today', '2026-06-01')
        assert r.returncode == 2, r.stdout + r.stderr


@xfail_patch
def test_invalid_today_rejected():
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'a.md', '- tool: Foo, 2026-05-20\n')
        r = run_tool(p, '--today', '2026-13-40')
        assert r.returncode == 2, r.stdout + r.stderr


@xfail_patch
def test_heading_category_resets_at_same_level_and_inherits_down():
    # 2025-01-01 is >60d but <2y before 2026-06-01: fresh as a method, stale as a tool.
    with tempfile.TemporaryDirectory() as td:
        # A same-level heading without a category keyword resets the category:
        # the date under '## Other' defaults to tool and is STALE.
        p = write(td, 'reset.md', '## Methods\n\n- M, 2025-01-01\n\n## Other\n\n- X, 2025-01-01\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'STALE tool 2025-01-01' in r.stdout, r.stdout
        assert 'STALE method 2025-01-01' not in r.stdout, r.stdout
        # A deeper heading without a keyword inherits its parent's category:
        # the date under '### Sub' is still a method and passes.
        p = write(td, 'inherit.md', '## Methods\n\n### Subsection\n\n- M, 2025-01-01\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'STALE' not in r.stdout, r.stdout


if __name__ == '__main__':
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith('test_')]
    for name, fn in tests:
        fn()
        print('ok', name)
    print('%d of %d passed' % (len(tests), len(tests)))
