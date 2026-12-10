#!/usr/bin/env python3
"""fleet_inventory.py - every GitHub run our fleet has, per account, with the flags the admin asked for (engine, 2026-10-30).

The admin (10-30): "list them so we will know you are organized ... no old runners running without us aware, no duplicates that run but we do not use",
and "our limit is 80 runners, 40 per pro account; it is better to use 50 to 60". For the two pools the fleet drives (the partner account and the personal
account, std_eval.REPOS; the org pool is never touched) this lists the in-progress and queued runs with their job counts and says:

    DUP     one runner number is in two running room windows (the older one is a seat set nobody reads)
    OLD     a running run older than 5.5 h (a window ends at 6 h), or a QUEUED run older than 24 h (it never started)
    OVER    running jobs above the target (default 60) over both accounts, or one account above 40

    python tools/fleet_inventory.py [--target 60]
    python tools/fleet_inventory.py --selftest
Reads only (gh run list / the jobs of each run); about 2 calls per run.
"""
import collections
import datetime
import json
import re
import subprocess
import sys

sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))), 'studies'))
import std_eval as _SE          # the one place the fleet repos are named (never the org pool)
_R = list(_SE.REPOS.values())          # org, then the two accounts the fleet drives, in std_eval's order
REPOS = (_R[2], _R[1])
CAP_ONE, TARGET = 40, 60


def gh(*a):
    r = subprocess.run(['gh'] + list(a), capture_output=True, text=True, encoding='utf-8', timeout=90)
    return r.stdout if r.returncode == 0 else ''


def flags(runs, target=TARGET):
    """runs: [{repo, id, workflow, title, status, age_h, running, queued}] -> {run id: [flags]} and the account totals"""
    out = collections.defaultdict(list)
    seen = collections.defaultdict(list)
    for r in runs:
        if r['status'] == 'in_progress' and r['workflow'] == 'agentfleet':
            for n in re.findall(r'\d+', r['title'].split('room', 1)[-1]):
                seen[(r['repo'], n)].append(r)
        if (r['status'] == 'in_progress' and r['age_h'] > 5.5) or (r['status'] == 'queued' and r['age_h'] > 24):
            out[r['id']].append('OLD')
    for (repo, n), rs in seen.items():
        if len(rs) > 1:
            for r in sorted(rs, key=lambda x: x['age_h'])[1:]:
                out[r['id']].append('DUP r%s' % n)
    tot = collections.Counter()
    for r in runs:
        tot[r['repo'].split('/')[0]] += r['running']
    if sum(tot.values()) > target or any(v > CAP_ONE for v in tot.values()):
        out['TOTAL'].append('OVER %s' % dict(tot))
    return dict(out), dict(tot)


def collect():
    now = datetime.datetime.now(datetime.timezone.utc)
    runs = []
    for repo in REPOS:
        for st in ('in_progress', 'queued'):
            for r in json.loads(gh('run', 'list', '-R', repo, '--status', st, '-L', '100', '--json', 'databaseId,workflowName,displayTitle,createdAt') or '[]'):
                raw = gh('api', 'repos/%s/actions/runs/%d/jobs?per_page=100' % (repo, r['databaseId']), '-q', '[.jobs[]|.status]|group_by(.)|map({(.[0]):length})|add')
                try:
                    j = json.loads(raw) if raw.strip() not in ('', 'null') else {}
                except ValueError:
                    j = {}
                age = (now - datetime.datetime.fromisoformat(r['createdAt'].replace('Z', '+00:00'))).total_seconds() / 3600
                runs.append({'repo': repo, 'id': r['databaseId'], 'workflow': r['workflowName'], 'title': r['displayTitle'] or '', 'status': st, 'age_h': age,
                             'running': j.get('in_progress', 0), 'queued': j.get('queued', 0)})
    return runs


def selftest():
    mk = lambda i, repo, wf, title, st, age, run=1, q=0: {'repo': repo, 'id': i, 'workflow': wf, 'title': title, 'status': st, 'age_h': age, 'running': run, 'queued': q}
    P, Q = REPOS
    runs = [mk(1, P, 'agentfleet', 'agentfleet room [2, 3]', 'in_progress', 4.2), mk(2, P, 'agentfleet', 'agentfleet room [2]', 'in_progress', 2.2),
            mk(3, P, 'agentfleet', 'agentfleet room [6]', 'in_progress', 5.6), mk(4, P, 'agentfleet', 'agentfleet', 'queued', 598.0, 0, 1),
            mk(5, P, 'study_run', 'study_run', 'in_progress', 0.3, 38), mk(6, Q, 'study_run', 'study_run', 'in_progress', 0.4, 33)]
    f, tot = flags(runs)
    assert f[2] == [] if 2 in f else True
    assert f[1] == ['DUP r2'] and f[3] == ['OLD'] and f[4] == ['OLD'] and 2 not in f and 5 not in f, f
    assert 'TOTAL' in f and tot == {REPOS[0].split('/')[0]: 41, REPOS[1].split('/')[0]: 33}, (f, tot)
    f2, _ = flags(runs[:2] + [mk(9, Q, 'study_run', 'study_run', 'in_progress', 0.1, 10)])
    assert f2 == {'1': ['DUP r2']} or f2 == {1: ['DUP r2']}, f2
    print('FLEET_INVENTORY SELFTEST: 4 of 4')
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    target = int(argv[argv.index('--target') + 1]) if '--target' in argv else TARGET
    runs = collect()
    f, tot = flags(runs, target)
    for repo in REPOS:
        print('== %s' % repo)
        for r in sorted((x for x in runs if x['repo'] == repo), key=lambda x: (x['status'], -x['age_h'])):
            print('%-11s %-12s %-10s %6.1fh run %2d queued %2d  %-24s %s' % (r['status'], r['id'], r['workflow'][:10], r['age_h'], r['running'], r['queued'], r['title'][:24], ' '.join(f.get(r['id'], []))))
    print('running jobs per account %s (target %d, cap %d each) %s' % (tot, target, CAP_ONE, ' '.join(f.get('TOTAL', []))))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
