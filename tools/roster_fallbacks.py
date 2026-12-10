"""roster_fallbacks.py - every seat's fallback chain, built from the measured model book (engine's verb `roster.fallbacks`).

The admin 11-11: "automate those fallbacks so you will not need to restart the runners every few minutes". The chains are
written by tools/model_census.py (same key + same provider first, then other providers, ending on an unlimited model on a key
the runner holds); the runners read the file at each start and swap (room_swap.book_fallbacks), so a chain change lands with no
window restart. This tool runs the generator and commits only its file, alone.

    python tools/roster_fallbacks.py [--no-commit]
"""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANE = os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane')
OUT = os.path.join(LANE, 'fallbacks.json')


def sh(cmd, timeout=600):
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout)


def main(argv):
    r = sh([sys.executable, '-X', 'utf8', '-B', os.path.join(ROOT, 'tools', 'model_census.py'), 'fallbacks'])
    sys.stdout.write(r.stdout or '')
    if r.returncode != 0:
        sys.stderr.write(r.stderr or '')
        return r.returncode
    if '--no-commit' in argv:
        return 0
    rel = os.path.relpath(OUT, ROOT).replace(os.sep, '/')
    st = sh(['git', 'status', '--porcelain', '--', rel])
    if not (st.stdout or '').strip():
        print('unchanged %s' % rel)
        return 0
    for cmd in (['git', 'add', rel],
                ['git', 'commit', '-m', 'roster fallbacks: every seat\'s chain rebuilt from the measured model book '
                 '(same key+provider first, ending on an unlimited model on a held key)'],
                ['git', 'push', 'origin', 'HEAD']):
        c = sh(cmd, timeout=300)
        if c.returncode != 0:
            sys.stderr.write((c.stderr or '')[-600:])
            return c.returncode
    print('committed and pushed %s' % rel)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
