"""run_steps.py - the runner half of the engine's Land Tests lane (TESTS-TO-RUNNERS, row t_261210121444c40d60).

Reads <bundle>/steps.json ([{i, name, argv, timeout}]), runs each step's argv with this runner's python in the bundle
folder - a temp HOME, no bytecode, the tree restored by git after each step - and writes <out>/rows.json:
[{i, rc, secs, tail}]. A failing step is a ROW, never a failed job; the script exits 0 when it wrote its rows.
The public log gets the step index, exit code and seconds only.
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
    rows = []
    for s in steps:
        home = tempfile.mkdtemp(prefix='lt_home_')
        env = dict(os.environ, HOME=home, USERPROFILE=home, PYTHONDONTWRITEBYTECODE='1', B4L_FLEET_RUNNER='1')
        t0 = time.time()
        try:
            p = subprocess.run([sys.executable] + [str(a) for a in s['argv']], cwd=bundle, env=env, capture_output=True,
                               text=True, encoding='utf-8', errors='replace', timeout=int(s.get('timeout') or 900))
            rc, text = p.returncode, (p.stdout or '') + (p.stderr or '')
        except subprocess.TimeoutExpired:
            rc, text = 124, 'timed out after %s s on the runner' % s.get('timeout')
        secs = round(time.time() - t0, 1)
        rows.append({'i': s['i'], 'rc': rc, 'secs': secs, 'tail': '\n'.join(text.splitlines()[-40:])[-4000:]})
        print('step %s: rc %s, %.1f s' % (s['i'], rc, secs), flush=True)
        subprocess.run(['git', 'checkout', '-q', '--', '.'], cwd=bundle)
        subprocess.run(['git', 'clean', '-fdq'], cwd=bundle)
    with open(os.path.join(out, 'rows.json'), 'w', encoding='utf-8') as f:
        json.dump(rows, f)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
