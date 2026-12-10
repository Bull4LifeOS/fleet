#!/usr/bin/env python3
"""trunk_gate.py - R-06 (RELEASE-1209): may this landed tree go to master? The stage 2 trunk smoke.

The live loop's stage 2 judges every arm against the TRUNK (studies/stage2_ab.py builds the trunk's env and runs it on
engines/bull4life_backtest_alt_v1.py). On 12-08 19:30Z-23:4xZ an AUDIT-FIX refusal in _wt_extra refused the _hi split the
trunk carried, so every trunk run raised and stage 2 judged nothing for 4 h (fixed in 40fe02e9c). tools/land.py and
tools/engine_autoland.py ask this module before they push: a change under engines/, the loop or tools/ runs the landed
tree's own tools/trunk_smoke.py, and a tree that breaks the trunk read is refused at the gate.

`smoke_needed(paths)` is pure. `trunk_smoke(wt)` runs the landed tree's script: a tree without it (an older branch) is not
blamed - an unavailable check never holds a land; a smoke that runs and fails, or does not finish, is a refusal.
"""
import os
import subprocess
import sys

NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
TRUNK_PATHS = ('engines/', 'tools/', 'studies/stage2_ab.py', 'studies/multistart_survival.py')   # the stage-2 read
SMOKE_TIMEOUT = 300                     # the smoke is ~1 s; a cut is a refusal, never a hang


def smoke_needed(paths):
    """True when a landed path can reach the stage 2 trunk read: engines/, the loop and tools/ (which carry the loop),
    and the stage-2 runner itself. Docs, plans and the generated map pay nothing."""
    for p in paths or ():
        p = str(p).replace('\\', '/')
        if p.startswith('./'):
            p = p[2:]
        if p.startswith(TRUNK_PATHS):
            return True
    return False


def trunk_smoke(wt, run=None, timeout=SMOKE_TIMEOUT):
    """(ok, why): run the landed tree's own tools/trunk_smoke.py, so the code about to land reads the stage 2 trunk once."""
    script = os.path.join(wt, 'tools', 'trunk_smoke.py')
    if not os.path.isfile(script):
        return True, 'no tools/trunk_smoke.py in the landed tree (nothing to run)'
    run = run or subprocess.run
    try:
        r = run([sys.executable, '-X', 'utf8', '-B', script], cwd=wt, capture_output=True, text=True,
                encoding='utf-8', errors='replace', timeout=timeout, **NOWIN)
    except OSError as e:                                    # no interpreter: the check never blames
        return True, 'the trunk smoke could not start (%s)' % e
    except subprocess.TimeoutExpired:
        return False, 'the trunk smoke did not finish in %d s' % timeout
    if getattr(r, 'returncode', 1) == 0:
        return True, ''
    return False, ((getattr(r, 'stdout', '') or '') + (getattr(r, 'stderr', '') or '')).strip()[-800:]
