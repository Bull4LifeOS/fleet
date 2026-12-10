"""ENGINE-LEARN (engine 11-05): the learned key pace re-learns itself once a day, just after 00:05Z.

The admin's rule is NO CAPS: `fleet_budget.py --learn --write` writes compute/fleet_kit/room_lane/key_day_learned.json
from the two full UTC days before, and that file paces only a key that hit its day cap, to the most it gave on a capped
day; every other key runs unpaced. Nothing here adds a fixed number.

If the learned file changed, this commits THAT FILE ALONE, pushes, and publishes the room kit (the windows read it at
their start). It is run once a UTC day by the orchestrator through `fleet_ctl run keys.learn`.

    python -X utf8 -B tools/key_learn.py [--dry]
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEARNED = os.path.join('compute', 'fleet_kit', 'room_lane', 'key_day_learned.json')
MSG = ('key_day_learned: the day pace re-learned from the two full UTC days before (fleet_budget --learn --write); only a '
       'key that hit its day cap is paced, to the most it gave')


def run(cmd, timeout=300):
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout)


def last(r):
    out = [x for x in ((r.stdout or '') + (r.stderr or '')).strip().splitlines() if x.strip()]
    return out[-1][:200] if out else 'exit %d' % r.returncode


def main(argv):
    dry = '--dry' in argv
    r = run([sys.executable, '-X', 'utf8', '-B', os.path.join(ROOT, 'tools', 'fleet_budget.py'), '--learn'] +
            ([] if dry else ['--write']))
    if r.returncode != 0:
        print('FAIL keys.learn: fleet_budget --learn --write: %s' % last(r))
        return r.returncode
    st = run(['git', 'status', '--porcelain', '--', LEARNED], timeout=60).stdout.strip()
    if not st:
        print('OK keys.learn: unchanged %s, nothing to commit' % LEARNED)
        return 0
    print('changed %s' % LEARNED)
    if dry:
        print('OK keys.learn: dry run, would commit %s' % LEARNED)
        return 0
    add = run(['git', 'add', '--', LEARNED], timeout=60)
    if add.returncode != 0:
        print('FAIL keys.learn: git add: %s' % last(add))
        return 1
    c = run(['git', '-c', 'user.name=B4L Suite', '-c', 'user.email=suite@b4l.invalid', 'commit', '-q', '-m', MSG,
             '--', LEARNED], timeout=120)
    if c.returncode != 0:
        print('FAIL keys.learn: git commit: %s' % last(c))
        return 1
    p = run(['git', 'push'], timeout=180)
    if p.returncode != 0:
        print('FAIL keys.learn: git push: %s' % last(p))
        return 1
    k = run([sys.executable, '-X', 'utf8', '-B', os.path.join(ROOT, 'tools', 'fleet_ctl.py'), 'run', 'kit.publish'],
            timeout=900)
    if k.returncode != 0:
        print('FAIL keys.learn: %s' % last(k))
        return 1
    print('OK keys.learn: %s committed and pushed, kit published (%s)' % (LEARNED, last(k)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
