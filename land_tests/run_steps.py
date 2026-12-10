"""run_steps.py - the runner half of the engine's Land Tests lane (TESTS-TO-RUNNERS, row t_261210121444c40d60).

Reads <bundle>/steps.json ([{i, name, argv, timeout}]), runs each step's argv with this runner's python in the bundle
folder - a temp HOME, no bytecode, the tree restored by git after each step - and writes <out>/rows.json after EVERY
step: [{i, rc, secs, tail}]. No step starts after LT_BUDGET_S (default 720 s) from the start, so the sender (which waits
900 s for the whole run) still reads what was done; a step not started has no row and runs on the sender's machine.
A failing step is a ROW, never a failed job; the script exits 0. The public log gets the index, exit code and seconds.
"""
import json
import os
import subprocess
import sys
import tempfile
import time


def main(bundle, out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(bundle, 'steps.json'), encoding='utf-8') as f:
        steps = json.load(f)
    budget = float(os.environ.get('LT_BUDGET_S') or 720)
    t_start = time.time()
    rows = []
    for s in steps:
        left = budget - (time.time() - t_start)
        if left < 30:
            print('step %s: not started (budget spent)' % s['i'], flush=True)
            continue
        home = tempfile.mkdtemp(prefix='lt_home_')
        env = dict(os.environ, HOME=home, USERPROFILE=home, PYTHONDONTWRITEBYTECODE='1', B4L_FLEET_RUNNER='1')
        t0 = time.time()
        limit = int(min(float(s.get('timeout') or 900), left))
        try:
            p = subprocess.run([sys.executable] + [str(a) for a in s['argv']], cwd=bundle, env=env, capture_output=True,
                               text=True, encoding='utf-8', errors='replace', timeout=limit)
            rc, text = p.returncode, (p.stdout or '') + (p.stderr or '')
        except subprocess.TimeoutExpired:
            rc, text = 124, 'timed out after %s s on the runner' % limit
        secs = round(time.time() - t0, 1)
        rows.append({'i': s['i'], 'rc': rc, 'secs': secs, 'tail': '\n'.join(text.splitlines()[-40:])[-4000:]})
        print('step %s: rc %s, %.1f s' % (s['i'], rc, secs), flush=True)
        with open(os.path.join(out, 'rows.json'), 'w', encoding='utf-8') as f:
            json.dump(rows, f)
        subprocess.run(['git', 'checkout', '-q', '--', '.'], cwd=bundle)
        subprocess.run(['git', 'clean', '-fdq'], cwd=bundle)
    with open(os.path.join(out, 'rows.json'), 'w', encoding='utf-8') as f:
        json.dump(rows, f)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
