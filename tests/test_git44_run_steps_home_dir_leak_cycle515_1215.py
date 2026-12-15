"""Audit of ``land_tests/run_steps.py:main`` per-step temp HOME dir leak (row t_261215091115452906, SL-GOAL study git44, fill17-cycle515).

STUDY (FIRST-GO, written before the first body line of this file, 2026-12-15):
- ASKS: audit one fleet-repo module to a failing test and a fix recipe; commit only this test file; the production fix rides as the READY-PATCH. Target: ``land_tests/run_steps.py:main``.
- BEST: reuse-after-audit, minimal change. ``main`` already resets the bundle tree after each step with ``git checkout`` + ``git clean`` (run_steps.py:44-45); the only missing step is removing the per-step temp HOME dir it allocated with ``tempfile.mkdtemp`` (run_steps.py:29). The winning primitive is ``shutil.rmtree(home, ignore_errors=True)`` right after the per-step reset, plus ``import shutil``. One import, one line, stdlib only.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls, no network). Probed ``main`` with a two-step bundle and a captured ``tempfile.mkdtemp``: two steps create two temp dirs under the system temp, and after ``main`` returns both dirs still exist on disk (leak reproduced 2026-12-15). A budget-spent step creates no dir (control, measured 2026-12-15).
- PLAN: (1) this carrier first - watch the leak pin fail red under ``--runxfail`` while the run and budget-skip controls pass; (2) temp-apply the READY-PATCH below, watch this file pass (pin XPASS(strict)); (3) revert so the branch stays test-only and the ``xfail(strict=True)`` mark keeps the suite green (XPASS(strict) is the landing signal); (4) checker sub-agent runs the full suite; (5) commit this file only.
- DONE-10/10: the controls prove main runs steps and writes rows.json and that a budget-spent step creates no dir; the leak pin fails red now (dirs remain) and passes green with the patch; full suite green with its count on the RESULT line; every function this file adds has a test; the docstring states what and why; >= 5 dated lines (reference 2026-12-15).

DECIDED: ship only this carrier test file (branch = this file only); the fix rides as the READY-PATCH for the lead to land. Nothing under ``superleader/`` is touched.

READY-PATCH (apply to ``land_tests/run_steps.py``, then remove the ``xfail(strict=True)`` mark below - XPASS(strict) is the signal it landed):

    --- a/land_tests/run_steps.py
    +++ b/land_tests/run_steps.py
    @@ import block (run_steps.py:15-18) @@
     import json
     import os
     import subprocess
    +import shutil
     import sys
     import tempfile
     import time
    @@ run_steps.py:main, per-step loop tail (@@ run_steps.py:44-45) @@
         subprocess.run(['git', 'checkout', '-q', '--', '.'], cwd=bundle)
         subprocess.run(['git', 'clean', '-fdq'], cwd=bundle)
    +    shutil.rmtree(home, ignore_errors=True)
     with open(os.path.join(out, 'rows.json'), 'w', encoding='utf-8') as f:

Ranked recipe (deciding evidence from the live probe 2026-12-15):
1. (WINNER) Remove each step's temp HOME dir right after the per-step git reset: ``shutil.rmtree(home, ignore_errors=True)`` plus ``import shutil``. Reuses the loop's existing per-step scope, cleans every dir exactly once, one import + one line, stdlib only, smallest blast radius.
2. (rejected) Wrap the step body in try/finally around rmtree: also correct, but moves more lines and changes the loop structure; the per-step reset already runs unconditionally (git checkout/clean are best-effort), so placing rmtree beside them is equally safe here.
3. (rejected) Clean all leaked dirs at the end of main: leaves dirs piled up during the run, defeating the purpose of a long-running runner holding a job slot.
4. (rejected) Do nothing / document the leak: zero code risk, but a long-running land test silently accumulates temp dirs until the runner's disk fills.

## Limits

- Only the per-step temp HOME dir leak in ``main`` was probed; step argv validation and timeout coercion are unchanged.
- ``shutil.rmtree(..., ignore_errors=True)`` mirrors the module's existing defensive style (missing dirs never raise).
- No live land-test bundle was searched; this audit prices the code path, not traffic.

## Sources

- `land_tests/run_steps.py:15-18` - imports (no ``shutil`` yet).
- `land_tests/run_steps.py:29` - ``home = tempfile.mkdtemp(prefix='lt_home_')``, the leaked allocation.
- `land_tests/run_steps.py:44-45` - per-step ``git checkout``/``git clean`` reset beside which the rmtree goes.
- Live probe of ``main`` with a captured ``mkdtemp`` - measured this run, 2026-12-15 (tool).

## CHECK

- Brief CHECK (row): run the row checks (tests / selftest) and paste pass/fail numbers on the row. Measured 2026-12-15: the leak pin fails red under ``--runxfail`` on unpatched code (temp dirs remain after main), passes green with the READY-PATCH temp-applied (run and budget-skip controls stay green), then reverted; ``python3 -m pytest -q`` full suite - numbers on the RESULT line.
- Dated lines in this study: >= 5 (reference 2026-12-15).
- Committed diff this round: this test file only (2026-12-15; harness ``opencode.json`` edit never staged).
"""

import json
import os
import subprocess
import tempfile
from unittest.mock import patch

import pytest

from land_tests import run_steps

PATCH = ("READY-PATCH pending: remove each step's leaked temp HOME dir in "
         "land_tests/run_steps.py:main (fill17 cycle515, git44)")
xfail_home_leak = pytest.mark.xfail(strict=True, reason=PATCH)


def _write_steps(bundle, steps):
    """Write ``steps.json`` into ``bundle`` from a list of step dicts.

    Why: shared fixture builder so every control and pin feeds main the same
    shaped input; keeps the test bodies short and the input shape in one place.
    """
    with open(os.path.join(bundle, 'steps.json'), 'w', encoding='utf-8') as f:
        json.dump(steps, f)


def _fake_completed_process(*args, **kwargs):
    """Stand-in for subprocess.run: a finished, successful process, no output.

    Why: main runs each step's argv and the per-step git reset/clean through
    subprocess.run; faking it keeps the test offline, fast, and deterministic
    (no real subprocess, no git, no network).
    """
    return subprocess.CompletedProcess(list(args[0]) if args else [], 0, '', '')


def _capturing_mkdtemp(real, created):
    """Wrap real mkdtemp to record every temp dir it creates (dirs stay real).

    Why: the leak is that mkdtemp-created dirs are never freed. Creating real
    dirs (under the system temp) and recording them lets the pin assert they
    still exist after main returns - direct, filesystem-level evidence.
    """
    def capturing(prefix=None, *a, **k):
        d = real(prefix=prefix or 'lt_home_', *a, **k)
        created.append(d)
        return d
    return capturing


def test_main_runs_each_step_and_writes_rows(tmp_path):
    """Control: main runs every step and writes one row per step to rows.json.

    Why: proves the happy path (the module's actual job) works before the leak
    pin exercises the same path; measured, not assumed.
    """
    bundle = tmp_path / 'bundle'
    bundle.mkdir()
    out = tmp_path / 'out'
    out.mkdir()
    _write_steps(bundle, [{'i': 0, 'argv': ['alpha']}, {'i': 1, 'argv': ['beta']}])
    created = []
    real_mkdtemp = tempfile.mkdtemp
    with patch.object(tempfile, 'mkdtemp', _capturing_mkdtemp(real_mkdtemp, created)), \
         patch.object(subprocess, 'run', _fake_completed_process):
        rc = run_steps.main(str(bundle), str(out))
    assert rc == 0
    rows = json.loads((out / 'rows.json').read_text(encoding='utf-8'))
    assert [r['i'] for r in rows] == [0, 1]
    assert all(r['rc'] == 0 for r in rows)
    assert len(created) == 2, 'each step allocates one temp HOME dir'


@xfail_home_leak
def test_step_home_dir_is_removed_after_run(tmp_path):
    """Defect: each step's temp HOME dir is never removed (resource leak).

    Why: main allocates home = tempfile.mkdtemp(...) per step (run_steps.py:29)
    and never frees it, so dirs pile up across steps until the runner's disk
    fills. Patched code removes each home dir after the per-step reset.
    """
    bundle = tmp_path / 'bundle'
    bundle.mkdir()
    out = tmp_path / 'out'
    out.mkdir()
    _write_steps(bundle, [{'i': 0, 'argv': ['alpha']}])
    created = []
    real_mkdtemp = tempfile.mkdtemp
    with patch.object(tempfile, 'mkdtemp', _capturing_mkdtemp(real_mkdtemp, created)), \
         patch.object(subprocess, 'run', _fake_completed_process):
        run_steps.main(str(bundle), str(out))
    for d in created:
        assert not os.path.exists(d), 'leaked temp dir: %s' % d


def test_budget_spent_step_creates_no_home_dir(tmp_path):
    """Control: a step skipped because the budget is spent creates no home dir.

    Why: the budget gate (run_steps.py:26-28) must short-circuit before any
    allocation; proves mkdtemp is only reached for steps that actually run.
    """
    bundle = tmp_path / 'bundle'
    bundle.mkdir()
    out = tmp_path / 'out'
    out.mkdir()
    _write_steps(bundle, [{'i': 0, 'argv': ['alpha']}])
    created = []
    real_mkdtemp = tempfile.mkdtemp
    with patch.object(tempfile, 'mkdtemp', _capturing_mkdtemp(real_mkdtemp, created)), \
         patch.dict(os.environ, {'LT_BUDGET_S': '0'}):
        run_steps.main(str(bundle), str(out))
    assert created == [], 'no step should run when the budget is spent'
