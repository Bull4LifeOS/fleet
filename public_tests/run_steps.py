"""public_tests/run_steps.py - the runner half of the place 'github' (GITHUB-FOURTH, engine mended 12-27).

Reads STEPS from the environment ([{i, name, argv, timeout}]), runs each step in this repository's public checkout
(cwd = the checked-out ref), and writes <out>/rows.json after every step:
[{i, rc, secs, tail, out}]. No file of our private repositories is here or is sent: only the public ref and the steps
arrive from the one list. No step starts after PUBLIC_BUDGET_S (default 720 s) from the start, so the sender that waits
900 s still reads what was done. A failing step is a row, never a failed job; the script exits 0.
"""
import json
import os
import subprocess
import sys
import tempfile
import time


def main(out):
    steps = json.loads(os.environ.get('STEPS') or '[]')
    budget = float(os.environ.get('PUBLIC_BUDGET_S') or 720)
    t_start = time.time()
    os.makedirs(out, exist_ok=True)
    rows = []
    for s in steps:
        left = budget - (time.time() - t_start)
        if left < 30:
            print('step %s: not started (budget spent)' % s.get('i'), flush=True)
            continue
        home = tempfile.mkdtemp(prefix='pt_home_')
        env = dict(os.environ, HOME=home, USERPROFILE=home, PYTHONDONTWRITEBYTECODE='1', B4L_FLEET_RUNNER='1')
        t0 = time.time()
        limit = int(min(float(s.get('timeout') or 900), left))
        argv = [str(a) for a in (s.get('argv') or [])]
        try:
            p = subprocess.run(argv, cwd=os.getcwd(), env=env, capture_output=True, text=True, encoding='utf-8',
                               errors='replace', timeout=limit)
            rc, text = p.returncode, (p.stdout or '') + (p.stderr or '')
        except subprocess.TimeoutExpired:
            rc, text = 124, 'timed out after %s s on the runner' % limit
        except OSError as e:
            rc, text = 127, 'could not start: %s' % e
        secs = round(time.time() - t0, 1)
        rows.append({'i': s.get('i'), 'rc': rc, 'secs': secs,
                     'tail': '\n'.join(text.splitlines()[-40:])[-4000:], 'out': text[-262144:]})
        print('step %s: rc %s, %.1f s' % (s.get('i'), rc, secs), flush=True)
        with open(os.path.join(out, 'rows.json'), 'w', encoding='utf-8') as f:
            json.dump(rows, f)
        subprocess.run(['git', 'checkout', '-q', '--', '.'], check=False)
        subprocess.run(['git', 'clean', '-fdq'], check=False)
    with open(os.path.join(out, 'rows.json'), 'w', encoding='utf-8') as f:
        json.dump(rows, f)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
