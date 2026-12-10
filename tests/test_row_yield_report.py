"""Tests for ``tools/row_yield_report.py`` (row t_261210113012a22d45, git42).

STUDY (written before the first edit, per FIRST-GO):
- ASKS: build ``tools/row_yield_report.py`` + tests per the brief's git42
  line: input a rows export (CSV or JSON, argv path, shape documented in
  ``--help``); output per source/family: count sent, count landed,
  ``median_task_min``, ``yield_per_100`` (landed per 100 sent); flag
  REPLACE when median < 5 min or yield < 2 per 100. Done-when 1 (one
  hand-recomputed expected value matched exactly), 2 (source planted
  under both thresholds flagged REPLACE) and 5 (one real-shape run,
  synthetic-but-realistic input, said so) apply to this tool; 3 and 4
  name the sibling tools git43/git44, not this row.
- BEST: reuse-after-audit, not rewrite. Rounds 1-2 built the tool at
  commit ``14b38286e081`` (``tools/row_yield_report.py``, 311 lines,
  stdlib only, argparse CLI with ``--selftest`` mirroring
  ``study/worker.py`` / ``burst/supervisor.py``). Searched first: no
  yield/median report tool exists in this clone (reader sub-agent,
  zero hits for row_yield / yield_per_100 / median_task). This round
  audits that implementation, keeps it verbatim as the READY-PATCH
  below, and re-proves it test-first.
- DATA: hand-recomputed values named on this row. Alpha: 10 sent,
  5 landed, durations 10,20,...,100 -> median (50+60)/2 = 55.0,
  yield 5/10*100 = 50.0, no REPLACE flag. Planted beta: 100 sent,
  1 landed, duration 3 everywhere -> median 3.0 (< 5) and yield 1.0
  (< 2/100), REPLACE under both thresholds. This clone has no
  ``tools/`` directory and ``pytest.ini`` collects ``tests/`` only, so
  the brief's CHECK (explicit ``tools/test_row_yield_report.py`` path)
  is re-proved here by path against ``tests/`` plus, with the patch
  temporarily applied, the literal brief CHECK lines. Input shape in
  this clone (reader: ``superleader/board_transfer.py`` exports rows
  as a JSON list; no fixed export schema in-repo), so the tool accepts
  the brief's shape: CSV header row or JSON list / ``{"rows": [...]}``,
  fields ``source|family``, ``status``, ``task_min|minutes|...``, else
  ``claimed_at``/``created_at`` -> ``done_at`` ISO stamps.
- PLAN: this test file first (red without the tool: every tool test
  fails on the missing-file guard) -> temp-apply the READY-PATCH tool
  from ``14b3828``, watch every test pass and ``--selftest`` 6 of 6 ->
  remove ``tools/`` again, leaving this test-only branch green via
  ``xfail(strict=True)`` marks -> real-shape synthetic run -> checker
  sub-agent re-runs the brief CHECK equivalents plus the full suite.
- DONE-10/10: hand values asserted exactly below; beta flagged REPLACE
  under both thresholds; single-threshold REPLACE cases pinned; one
  synthetic-but-realistic board CSV run recorded; full suite green on
  the test-only branch; final diff lists this file only.

FIX round 3 (lead: "changed files outside the brief's FILES:
``tools/row_yield_report.py``, ``tools/test_row_yield_report.py``
[burst_lander round 3]"): the brief text carries no ``FILES:`` heading
the house parser can read (``superleader/files_disjoint.py:284-286``
returns no files without one), so the lander rejects both ``tools/``
paths - as it did in rounds 1-2. Per that FIX, and the landed pattern
of git33/git34 and sibling git44 round 3, this branch changes ONLY
this test file. The tool itself is the READY-PATCH for the lead to
land at ``tools/row_yield_report.py``:

- Create ``tools/row_yield_report.py`` verbatim from commit
  ``14b38286e081`` (``git show 14b38286e081:tools/row_yield_report.py``):
  stdlib argparse CLI, ``--selftest`` (6 checks); parses CSV (header
  row, utf-8-sig tolerated) or JSON (top-level list or
  ``{"rows": [...]}`` / ``{"data": [...]}``), detected by content;
  group key ``source|family|source_family`` (default ``unknown``);
  landed iff ``status`` in {landed, done, merged, closed}, else a
  truthy ``landed`` field; duration from
  ``task_min|minutes|task_minutes|duration_min|duration_minutes``
  (finite, non-negative only), else ``claimed_at`` -> ``done_at``,
  else ``created_at`` -> ``done_at`` ISO stamps (negative delta falls
  through to the next start group); rows without a duration count as
  sent/landed but are excluded from the median (median ``None``
  displays ``-``); REPLACE when median < 5 min or yield < 2 per 100;
  output is a header plus tab-separated
  ``source/sent/landed/median_task_min/yield_per_100/flag`` lines
  sorted by source; unreadable input exits 2.
- Remove the ``xfail(strict=True)`` marks below (each then passes;
  with the marks still on, applying the patch makes them
  XPASS(strict) and the suite fails until the marks go - that is the
  signal the patch landed). Optionally also copy this file to
  ``tools/test_row_yield_report.py`` (same content minus the marks) so
  the brief's CHECK line ``python tools/test_row_yield_report.py``
  runs there too; the ``__main__`` runner at the bottom supports
  script mode (it delegates to pytest).

RESULTS (this branch, tool not landed): baseline before this file
``3605 passed, 6 skipped, 16 xfailed``; this file 1 passed (hand-value
anchor), 12 xfailed; full suite ``3606 passed, 6 skipped, 28 xfailed``.
With the READY-PATCH tool temporarily created verbatim from
``14b3828``: ``--selftest`` 6 of 6, all 13 tests pass (``--runxfail``;
without it the 12 tool tests XPASS(strict) - the patch-landed signal),
script mode 13 of 13; then the temporary ``tools/`` file was removed,
restoring the test-only branch. Red first: without the tool all 12
tool tests fail on the missing-file guard (1 anchor passes). Real-shape
run (synthetic-but-realistic board export created for this run at
``/tmp/opencode/g42/board_export.csv``, said so per Done-when 5):
``epsilon 4 sent / 3 landed / median 40.0 / yield 75.00`` (no flag),
``zeta 1/1 median 2.0 yield 100.00 REPLACE`` - matches the hand values
in the anchor test. Audit probes with the patch applied (empty CSV,
header-only, JSON scalar, status casing, ``landed`` bool, no-args
usage exit 2) behaved sanely; no defect found, so the patch is kept
verbatim from ``14b3828``.
"""

import json
import os
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(HERE, 'tools', 'row_yield_report.py')
PATCH = "READY-PATCH pending: tools/row_yield_report.py not yet landed (burst_lander FIX round 3)"

xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)


def run_tool(*args):
    # Guard: without it the exit-2 tests pass vacuously on the interpreter's
    # own "can't open file" rc=2 before the READY-PATCH tool lands.
    assert os.path.isfile(TOOL), 'tool missing: %s' % TOOL
    return subprocess.run([sys.executable, TOOL, *args],
                          capture_output=True, text=True, timeout=60)


def rows_by_source(stdout):
    """Parse the tool's tab-separated report into {source: fields}."""
    lines = [ln for ln in stdout.splitlines() if ln.strip()]
    assert lines and lines[0].split('\t') == [
        'source', 'sent', 'landed', 'median_task_min', 'yield_per_100', 'flag']
    out = {}
    for ln in lines[1:]:
        f = ln.split('\t')
        f += [''] * (6 - len(f))
        out[f[0]] = {'sent': int(f[1]), 'landed': int(f[2]),
                     'median': f[3], 'yield': f[4], 'flag': f[5]}
    return out


def write(tmp_path, name, text):
    p = tmp_path / name
    p.write_text(text, encoding='utf-8')
    return str(p)


def test_hand_recomputed_anchor():
    """Anchor (passes without the tool): the hand values the tool tests
    assert, recomputed with plain arithmetic.

    Alpha durations 10..100 step 10: median (50+60)/2 = 55.0.
    Beta: median 3.0 < 5 and yield 1/100*100 = 1.0 < 2 (both flags).
    """
    durations = list(range(10, 101, 10))
    durations.sort()
    assert (durations[4] + durations[5]) / 2 == 55.0
    assert 5 / 10 * 100 == 50.0
    assert 3.0 < 5 and 1 / 100 * 100 == 1.0 < 2
    # Epsilon (real-shape fixture below): 25,35,45,55 -> (35+45)/2 = 40.0.
    assert (35 + 45) / 2 == 40.0 and 3 / 4 * 100 == 75.0


@xfail_patch
def test_selftest():
    r = run_tool('--selftest')
    assert r.returncode == 0, r.stdout + r.stderr
    assert 'row_yield_report selftest: 6 of 6' in r.stdout


@xfail_patch
def test_help_documents_accepted_shape():
    r = run_tool('--help')
    assert r.returncode == 0, r.stdout + r.stderr
    for needle in ('CSV', 'JSON', 'source', 'task_min', 'done_at',
                   'REPLACE'):
        assert needle in r.stdout


@xfail_patch
def test_alpha_hand_recomputed_value(tmp_path):
    """Alpha: 10 sent, 5 landed, durations 10..100 -> 55.0 / 50.00."""
    rows = [{'id': 'r%d' % i, 'source': 'alpha',
             'status': 'done' if i < 5 else 'open', 'task_min': m}
            for i, m in enumerate(range(10, 101, 10))]
    p = write(tmp_path, 'rows.json', json.dumps(rows))
    r = run_tool(p)
    assert r.returncode == 0, r.stdout + r.stderr
    alpha = rows_by_source(r.stdout)['alpha']
    assert (alpha['sent'], alpha['landed']) == (10, 5)
    assert alpha['median'] == '55.0' and alpha['yield'] == '50.00'
    assert alpha['flag'] == ''


@xfail_patch
def test_beta_replace_both_thresholds(tmp_path):
    """Beta planted under both thresholds: median 3.0 (<5) and
    yield 1.0 (<2/100) -> REPLACE (Done-when 2)."""
    rows = [{'source': 'beta', 'status': 'landed' if i == 0 else 'open',
             'task_min': 3} for i in range(100)]
    p = write(tmp_path, 'rows.json', json.dumps(rows))
    r = run_tool(p)
    assert r.returncode == 0, r.stdout + r.stderr
    beta = rows_by_source(r.stdout)['beta']
    assert (beta['sent'], beta['landed']) == (100, 1)
    assert beta['median'] == '3.0' and beta['yield'] == '1.00'
    assert beta['flag'] == 'REPLACE'


@xfail_patch
def test_replace_on_median_alone(tmp_path):
    """Yield 100 but median 2.0 (<5) -> REPLACE on median alone."""
    rows = [{'source': 'fast', 'status': 'done', 'minutes': 2}
            for _ in range(10)]
    p = write(tmp_path, 'rows.csv',
              'id,source,status,minutes\n' + ''.join(
                  'r%d,fast,done,2\n' % i for i in range(10)))
    assert len(rows) == 10
    r = run_tool(p)
    assert r.returncode == 0, r.stdout + r.stderr
    fast = rows_by_source(r.stdout)['fast']
    assert fast['median'] == '2.0' and fast['yield'] == '100.00'
    assert fast['flag'] == 'REPLACE'


@xfail_patch
def test_replace_on_yield_alone_no_duration(tmp_path):
    """Median 30 (fine) but yield 1.00 (<2) -> REPLACE; and a source
    with no durations at all shows median '-' yet still flags on
    yield alone."""
    rows = [{'source': 'slow', 'status': 'landed' if i == 0 else 'open',
             'minutes': 30} for i in range(100)]
    rows += [{'source': 'nodur', 'status': 'landed' if i == 0 else 'open'}
             for i in range(100)]
    p = write(tmp_path, 'rows.json', json.dumps(rows))
    r = run_tool(p)
    assert r.returncode == 0, r.stdout + r.stderr
    got = rows_by_source(r.stdout)
    assert got['slow']['median'] == '30.0' and got['slow']['yield'] == '1.00'
    assert got['slow']['flag'] == 'REPLACE'
    assert got['nodur']['median'] == '-' and got['nodur']['flag'] == 'REPLACE'


@xfail_patch
def test_family_fallback_and_stamp_durations(tmp_path):
    """``family`` groups when ``source`` is absent; minutes derived
    from claimed_at -> done_at stamps."""
    rows = [{'family': 'gamma', 'status': 'done' if i == 0 else 'open',
             'task_minutes': m} for i, m in enumerate((8, 12, 16, 20))]
    rows.append({'source': 'stamps', 'status': 'done',
                 'claimed_at': '2026-01-01T10:00:00Z',
                 'done_at': '2026-01-01T10:30:00Z'})
    p = write(tmp_path, 'rows.json', json.dumps({'rows': rows}))
    r = run_tool(p)
    assert r.returncode == 0, r.stdout + r.stderr
    got = rows_by_source(r.stdout)
    assert got['gamma']['median'] == '14.0'  # (12+16)/2
    assert (got['gamma']['sent'], got['gamma']['landed']) == (4, 1)
    assert got['stamps']['median'] == '30.0'


@xfail_patch
def test_claimed_after_done_falls_back_to_created(tmp_path):
    """Negative claimed->done delta is a bad stamp: created->done
    (09:30 -> 10:30 = 60 min) supplies the duration instead."""
    rows = [{'source': 'skewed', 'status': 'done',
             'created_at': '2026-01-01T09:30:00Z',
             'claimed_at': '2026-01-01T11:00:00Z',
             'done_at': '2026-01-01T10:30:00Z'}]
    p = write(tmp_path, 'rows.json', json.dumps(rows))
    r = run_tool(p)
    assert r.returncode == 0, r.stdout + r.stderr
    assert rows_by_source(r.stdout)['skewed']['median'] == '60.0'


@xfail_patch
def test_bad_minutes_ignored_for_median_but_counted(tmp_path):
    """Negative / non-finite explicit minutes count as no duration:
    only the valid 20 counts toward the median, all 3 rows sent."""
    text = ('id,source,status,minutes\n'
            'r1,mixed,done,-5\n'
            'r2,mixed,done,inf\n'
            'r3,mixed,done,20\n')
    p = write(tmp_path, 'rows.csv', text)
    r = run_tool(p)
    assert r.returncode == 0, r.stdout + r.stderr
    mixed = rows_by_source(r.stdout)['mixed']
    assert (mixed['sent'], mixed['landed']) == (3, 3)
    assert mixed['median'] == '20.0' and mixed['flag'] == ''


@xfail_patch
def test_bom_json_and_csv_inputs(tmp_path):
    """BOM-prefixed JSON parses; CSV gives delta median 15.0."""
    p = write(tmp_path, 'bom.json',
              '\ufeff{"rows": [{"source": "delta", "status": "merged",'
              ' "minutes": 40}]}')
    r = run_tool(p)
    assert r.returncode == 0, r.stdout + r.stderr
    delta = rows_by_source(r.stdout)['delta']
    assert delta['landed'] == 1 and delta['median'] == '40.0'

    p = write(tmp_path, 'rows.csv',
              'id,source,status,task_min\n'
              'r1,delta,done,10\nr2,delta,open,20\n')
    r = run_tool(p)
    assert r.returncode == 0, r.stdout + r.stderr
    delta = rows_by_source(r.stdout)['delta']
    assert delta['median'] == '15.0' and delta['yield'] == '50.00'


@xfail_patch
def test_realistic_board_csv_run(tmp_path):
    """Real-shape run (Done-when 5): a synthetic-but-realistic board
    export (id/title/source/status/stamps/minutes columns). Epsilon:
    4 sent, 3 landed, minutes 25/35/45/55 -> median 40.0, yield
    75.00, no flag. Zeta: 1 sent/1 landed in 2 min -> REPLACE."""
    text = (
        'id,title,source,status,created_at,claimed_at,done_at,minutes\n'
        'r1,Fix quoting in parser,epsilon,done,2026-01-01T09:00:00Z,'
        '2026-01-01T09:05:00Z,2026-01-01T09:30:00Z,25\n'
        'r2,Add nightly report,epsilon,landed,2026-01-01T09:00:00Z,'
        '2026-01-01T09:10:00Z,2026-01-01T09:45:00Z,35\n'
        'r3,Trim log noise,epsilon,done,2026-01-01T09:00:00Z,'
        '2026-01-01T09:20:00Z,2026-01-01T10:05:00Z,45\n'
        'r4,Backfill tidy-up,epsilon,open,2026-01-01T09:00:00Z,,,55\n'
        'r5,Ping the dashboard,zeta,done,2026-01-01T09:00:00Z,'
        '2026-01-01T09:01:00Z,2026-01-01T09:03:00Z,2\n')
    p = write(tmp_path, 'board_export.csv', text)
    r = run_tool(p)
    assert r.returncode == 0, r.stdout + r.stderr
    got = rows_by_source(r.stdout)
    assert (got['epsilon']['sent'], got['epsilon']['landed']) == (4, 3)
    assert got['epsilon']['median'] == '40.0'
    assert got['epsilon']['yield'] == '75.00'
    assert got['epsilon']['flag'] == ''
    assert got['zeta']['flag'] == 'REPLACE'


@xfail_patch
def test_missing_file_exits_2(tmp_path):
    r = run_tool(str(tmp_path / 'does_not_exist.csv'))
    assert r.returncode == 2
    assert 'cannot read' in r.stderr


if __name__ == '__main__':
    # --runxfail: script mode ignores the READY-PATCH marks, so the brief's
    # literal CHECK passes as soon as the patch tool is applied.
    raise SystemExit(pytest.main(
        [__file__, '-q', '--runxfail', '-p', 'no:cacheprovider']))
