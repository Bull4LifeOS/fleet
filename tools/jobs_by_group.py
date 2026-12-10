#!/usr/bin/env python3
"""jobs_by_group.py - every running GitHub job of both accounts, named by what it is for (engine, 2026-10-31; the admin: "give clear names to those groups").

GitHub only says 'study_run' or 'agentfleet room [1]'. This names each run by its purpose and counts its jobs running / queued / done:

    FREE FLEET     the five runner windows (agentfleet room [n]): ONE job each, hosting 9 AI agent seats; 'seats working' beside it says how busy
    HUNT           the real per-coin knob search of tools/coin_hunt.py (rounds, replicates, holdouts) on the loop box
    NEW INDICATOR  the exploration of new indicator versions (X4 parts, signal line kinds, channel scale, funding part)
    SWEEP HUNT     the sweep strategy's knob hunts (tools/sweep_knob_hunt.py)
    COMPUTE FLEET  Donate compute: the donor nodes of the product's compute fleet
    OTHER          anything the box's send files do not name

The map run -> group comes from the send files under ~/engine_loop/*/ on the loop box (the folder name says the group). Output: a table, and --json for the feeds.

    python tools/jobs_by_group.py [--json]
    python tools/jobs_by_group.py --selftest
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}


def group_of(workflow, home):
    """the group name from the GitHub workflow name and the box folder that sent the run (None = unknown)"""
    if workflow.startswith('agentfleet'):
        return 'FREE FLEET (AI agent windows)'
    if workflow.startswith('Donate'):
        return 'COMPUTE FLEET (donor nodes)'
    if home is None:
        return 'OTHER study runs from the loop box (names not matched yet)'
    h = home.lower()
    if h.startswith('loop_v2'):
        return 'ENDLESS LOOP v2 (trunk and layer screens)'
    if h.startswith('sweep_hunt'):
        return 'SWEEP HUNT (sweep strategy knobs)'
    if h.startswith('recipe_xfer') or h.startswith('stack_study'):
        return 'TRANSFER / STACKING TESTS'
    if h == 'coin_hunt':
        return 'HUNT (per-coin knob search)'
    if h in ('loop2', 'loop'):
        return 'ENDLESS LOOP v2 (trunk and layer screens)'
    if h == 'sweep_hunt':
        return 'SWEEP HUNT (sweep strategy knobs)'
    if re.match(r'(coin_hunt_x4|coin_hunt_sgk|coin_hunt_fund|ind_|cisq_|coin_hunt_explore)', h):
        return 'NEW INDICATOR / EXPLORATION'
    if h.startswith('cfg_'):
        return 'LADDER-NUMBERS SWEEP (strategy versions)'
    if re.match(r'(coin_hunt_x4|coin_hunt_sgk|coin_hunt_fund|ind_|cisq_|coin_hunt_explore)', h):
        return 'NEW INDICATOR / EXPLORATION'
    return 'OTHER (%s)' % home


def runs_of_homes(text):
    """{run id: home folder} from lines 'home<TAB>path<TAB>run id ...' printed by the box script"""
    out, reg = {}, set()
    for ln in text.splitlines():
        p = [x.strip() for x in ln.split('\t')]                 # 11-01 (SI001001): stray spaces or CR never break the fields
        if len(p) == 3 and p[2].isdigit() and len(p[2]) >= 8:
            if p[0].startswith('REG:'):
                out[p[2]] = p[0][4:]                       # the run registry names the sender exactly: it wins
                reg.add(p[2])
            elif p[2] not in reg:
                out[p[2]] = p[0]
    return out


BOX_SCRIPT = r"""cd ~/engine_loop; tail -n 4000 RUNS.tsv 2>/dev/null | awk -F'\t' '{printf "REG:%s\tRUNS\t%s\n", $3, $2}'; for d in coin_hunt sweep_hunt coin_hunt_x4_* coin_hunt_sgk_* coin_hunt_fund_* coin_hunt_explore ind_* cisq_* cfg_* loop2 loop; do [ -d $d ] || continue; for f in $(find $d -maxdepth 3 -type f \( -name 'send_*.out' -o -name '*.log' -o -name '*.tsv' -o -name '*.json' -o -name '*.out' \) -mmin -1500 2>/dev/null | head -400); do grep -ao '@[0-9]\{8,\}' $f 2>/dev/null | tr -d '@' | sort -u | while read r; do printf '%s\t%s\t%s\n' "$d" "$f" "$r"; done; done; done"""


def gh(args, timeout=90):
    r = subprocess.run(['gh'] + args, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout, **NOWIN)
    return r.stdout or ''


def collect():
    import std_eval as _  # noqa: F401  (repo names by position, never typed here)
    return None


def selftest():
    assert group_of('agentfleet', None).startswith('FREE FLEET') and group_of('Donate compute', None).startswith('COMPUTE FLEET')
    assert group_of('study_run', 'coin_hunt').startswith('HUNT') and group_of('study_run', 'cisq_XRP').startswith('NEW INDICATOR')
    assert group_of('study_run', 'loop2').startswith('ENDLESS LOOP') and group_of('study_run', None).startswith('OTHER') and group_of('study_run', 'sweep_hunt').startswith('SWEEP')
    assert runs_of_homes('coin_hunt\tx\t123456789012\nbad line\nind_XRP\ty\t222') == {'123456789012': 'coin_hunt'}
    print('JOBS_BY_GROUP SELFTEST: 3 of 3')
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    sys.path.insert(0, os.path.join(ROOT, 'studies'))
    _env = dict(os.environ)
    import std_eval as E                              # it may set a token in the environment: put the caller's environment back
    os.environ.clear()
    os.environ.update(_env)
    repos = list(E.REPOS.values())[1:3]               # the personal account's repo, then the partner's (by position in the dict); the org pool [0] is down and never used
    box = subprocess.run(['ssh', '-o', 'ConnectTimeout=20', 'vultr', BOX_SCRIPT], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120, **NOWIN)
    homes = runs_of_homes(box.stdout or '')
    groups = {}
    for repo in repos:
        try:
            recent = json.loads(gh(['run', 'list', '-R', repo, '--limit', '120', '--json', 'databaseId,status']) or '[]')
        except ValueError:
            recent = []
        ids = [str(r['databaseId']) for r in recent if r.get('status') in ('in_progress', 'queued', 'pending')]     # a run with jobs running can still read 'queued' at run level
        for rid in dict.fromkeys(ids):
            j = gh(['run', 'view', rid, '-R', repo, '--json', 'workflowName,jobs'])
            try:
                d = json.loads(j)
            except ValueError:
                continue
            g = group_of(d.get('workflowName') or '', homes.get(rid))
            c = groups.setdefault(g, {'runs': 0, 'running': 0, 'queued': 0, 'done': 0})
            c['runs'] += 1
            for job in d.get('jobs') or []:
                st = job.get('status')
                if st == 'in_progress':
                    c['running'] += 1
                elif st == 'queued':
                    c['queued'] += 1
                elif st == 'completed':
                    c['done'] += 1
    if '--json' in argv:
        print(json.dumps(groups, indent=1))
        return 0
    try:
        import plain as _P
        shown = {k: (_P.GROUPS.get(k, k).split(':')[0], _P.GROUPS.get(k, k)) for k in groups}
    except ImportError:
        shown = {k: (k, k) for k in groups}
    if '--words' in argv:
        for k, (short, long_) in shown.items():
            print('%-30s %s' % (short, long_))
        return 0
    groups = {shown[k][0]: v for k, v in groups.items()}
    tot = sum(c['running'] for c in groups.values())
    print('%-46s %5s %8s %7s %6s' % ('WHAT IT IS', 'runs', 'running', 'queued', 'done'))
    for g, c in sorted(groups.items(), key=lambda x: -x[1]['running']):
        print('%-46s %5d %8d %7d %6d' % (g, c['runs'], c['running'], c['queued'], c['done']))
    print('%-46s %5s %8d' % ('TOTAL running jobs', '', tot))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
