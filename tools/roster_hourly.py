#!/usr/bin/env python3
"""roster_hourly.py - THE HOURLY ROSTER STEP (ROSTER-HOURLY, engine 2026-11-13 20:5xZ).

Each hour at :05 - and so at 00:05Z, right after the day caps reset at 00:00Z - the fleet's seat plan is rebuilt from the
live router, the tables and the runners' own holds, and a CHANGED roster is put under the fleet without a person:

    1. a landing holds the roster file -> nothing runs (a cherry-pick, merge, rebase or index lock in the lander's
       worktree); the hour is skipped and logged, never forced;
    2. apply in THIS TOOL'S OWN worktree, checked out clean at origin/master - never the live main checkout (one dirty
       file there stops every land) and never a landing's tree;
    3. the plan is the same -> NO COMMIT, NO PUSH, NO PUBLISH (roster_top5 says UNCHANGED and writes nothing);
    4. the plan changed -> roster_top5 --apply --commit commits ONLY compute/fleet_kit/room_lane/ai_fleet.json by path
       and pushes it (roster_reseat.commit: one merge retry when a land moved master);
    5. only after a confirmed push: publish the kit (room-kit + room-roster, the doc the running windows re-read every
       5 minutes and take in place, KIT-LIVE 11-13);
    6. one line, in ~/B4L_work/roster_hourly.jsonl and on stdout: at, plan, seats, commit, kit, why.

    python tools/roster_hourly.py                 # one step now
    python tools/roster_hourly.py --hourly        # the job's tick: a step only if this hour has not had a good one yet
    python tools/roster_hourly.py --dry           # plan in the worktree, no commit, no publish
    python tools/roster_hourly.py --probe         # with roster_top5 --probe first (real provider calls: off by default)
    python tools/roster_hourly.py --selftest      # the plants: same plan -> no commit; a changed plan -> one; a landing -> none

The schedule entry (one line, site's file) ticks every 5 minutes and the tool decides, so the first tick after each hour
boundary is that hour's step - and the 00:00-00:05Z tick is the one after the day caps reset:

    {"name": "roster_hourly", "every": 300, "limit": 1500,
     "argv": [PY, r"C:\\Users\\xxxxx\\Desktop\\bull4life_engine_v9\\tools\\roster_hourly.py", "--hourly"]}

It runs from the fleet's copy (master), never from an agent's worktree, and it makes its own clean worktree below.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_TREE = os.path.join(os.path.expanduser('~'), 'B4L_work', 'roster_hourly')
KITPUB = os.path.join(os.path.expanduser('~'), 'B4L_work', 'engine_kitpub')      # the lander's worktree
LOG = os.path.join(os.path.expanduser('~'), 'B4L_work', 'roster_hourly.jsonl')
GITDIR_MARKERS = ('index.lock', 'CHERRY_PICK_HEAD', 'MERGE_HEAD', 'rebase-merge', 'rebase-apply')
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}


def now():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def run(argv, cwd, timeout=1200):
    """(rc, text) - one command, its own console (no window), never a shell"""
    try:
        r = subprocess.run(argv, cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace',
                           timeout=timeout, **NOWIN)
    except (OSError, subprocess.SubprocessError) as e:
        return 1, '%s could not run: %s' % (' '.join(argv[-2:]), str(e)[:200])
    return r.returncode, ((r.stdout or '') + (r.stderr or '')).strip()


def gitdir(path):
    """the git dir of `path`: a plain '.git' dir, or the 'gitdir: <dir>' a worktree writes into its .git file"""
    p = os.path.join(path, '.git')
    if os.path.isdir(p):
        return p
    try:
        with open(p, encoding='utf-8', errors='replace') as fh:
            first = fh.readline().strip()
    except OSError:
        return ''
    return first.split(':', 1)[1].strip() if first.startswith('gitdir:') else ''


def landing_now(kitpub=KITPUB):
    """'' when nothing holds the roster file, else the marker that does: a landing is in flight in the lander's worktree
    (engine 11-13 20:5xZ: 'no apply while a landing holds the roster file')"""
    d = gitdir(kitpub or KITPUB)
    if not d:
        return ''
    for m in GITDIR_MARKERS:
        if os.path.exists(os.path.join(d, m)):
            return m
    return ''


def ensure_tree(tree, main=None, run=run):
    """(rc, why): `tree` is a worktree at origin/master and nothing of anyone else's is in it. OUR OWN tree is reset to
    origin/master (a --dry leaves a written ai_fleet.json behind and the next step must still start clean); any OTHER tree
    is never forced - a tree that holds local work is refused, so a wrong --tree can destroy nobody's work."""
    main = main or ROOT
    if os.path.normcase(os.path.abspath(tree)) == os.path.normcase(os.path.abspath(main)):
        return 1, 'the run tree is the live main checkout: never (one dirty file there stops every land)'
    if not os.path.isdir(gitdir(tree) or os.path.join(tree, '.none')):
        rc, out = run(['git', 'worktree', 'add', '--detach', tree, 'origin/master'], main, 600)
        if rc:
            return 1, 'no worktree at %s: %s' % (tree, out[-300:])
    rc, out = run(['git', 'fetch', '-q', 'origin'], tree, 600)
    if rc:
        return 1, 'git fetch failed: %s' % out[-300:]
    if os.path.normcase(os.path.abspath(tree)) == os.path.normcase(os.path.abspath(DEFAULT_TREE)):
        rc, out = run(['git', 'reset', '-q', '--hard', 'origin/master'], tree, 300)
        return (0, '') if not rc else (1, 'the tree does not take origin/master: %s' % out[-300:])
    rc, out = run(['git', 'status', '--porcelain'], tree, 300)
    if rc:
        return 1, 'git status failed in %s: %s' % (tree, out[-300:])
    if out.strip():
        return 1, 'the tree holds local work (%s), refusing to move it' % out.strip().splitlines()[0][:160]
    rc, out = run(['git', 'checkout', '-q', '--detach', 'origin/master'], tree, 300)
    return (0, '') if not rc else (1, 'the tree does not take origin/master: %s' % out[-300:])


def pushed_line(text):
    """the sha of a CONFIRMED push: the commit says 'pushed <sha>' on its own line. A sentence that merely contains the
    word ('nothing was pushed ') is not a push."""
    for ln in (text or '').splitlines():
        s = ln.strip()
        if s.startswith('pushed ') and len(s.split()) == 2:
            return s.split()[1]
    return ''


def plan_line(text):
    """what roster_top5 said about the plan: UNCHANGED / REFUSED / 'written ai_fleet.json: N runners, M seats'"""
    for ln in (text or '').splitlines():
        s = ln.strip()
        if s.startswith(('UNCHANGED', 'REFUSED', 'written ai_fleet.json')):
            return s
    return ''


def last_line(path=LOG):
    """the last line this step logged ({...}), or None"""
    try:
        with open(path, encoding='utf-8', errors='replace') as fh:
            lines = [ln for ln in fh.read().splitlines() if ln.strip()]
    except OSError:
        return None
    try:
        return json.loads(lines[-1]) if lines else None
    except ValueError:
        return None


def due(path=LOG, at=None):
    """True when this hour has not had a good step yet: a last line of this UTC hour whose plan is unchanged or changed
    means the hour is done; a skip (a landing), a refusal or a push that did not go retries on the next tick."""
    at = at or now()
    last = last_line(path)
    if not last:
        return True, None
    done = str(last.get('at') or '')[:13] == at[:13] and last.get('plan') in ('unchanged', 'changed')
    return (not done), last


def planner_ready(tree):
    """(rc, why): the roster planner in this tree never cuts a seat (NEVER-CUT, engine 11-13 21:30Z). A tree without it plans
    51 of 96 seats and leaves runners 4, 7, 9 and 10 with none (that is what 36bea62c did; engine reverted it at 442f337f).
    The hour is skipped until the planner with never_cut is on the tree's base, so a schedule can never repeat that apply."""
    p = os.path.join(tree, 'tools', 'roster_top5.py')
    try:
        with open(p, encoding='utf-8', errors='replace') as fh:
            src = fh.read()
    except OSError as e:
        return 1, 'no planner in the tree (%s): nothing to run' % str(e)[:120]
    if 'def never_cut(' not in src:
        return 1, ('the planner in this tree has no NEVER-CUT (engine 442f337f): an apply would cut seats, so the hour waits '
                   'for the land')
    return 0, ''


def step(tree, run=run, publish=None, log=print, landing=landing_now, tree_check=ensure_tree, kitpub=None, dry=False,
         probe=False, planner=planner_ready):
    """one hourly step -> (rc, line). Every dependency is a parameter, so the selftest plants each rule without git or the
    hub: `run(argv, cwd)` gives (rc, text); `publish(tree)` gives (rc, text); `landing(kitpub)` gives the marker that
    holds the roster file ('' when none); `tree_check(tree)` gives (rc, why) for the worktree; `planner(tree)` gives
    (rc, why) for the planner's own guard; `log` takes the line."""
    at = now()
    why = landing(kitpub)
    if why:
        line = {'at': at, 'plan': 'skipped', 'why': 'a landing holds the roster file (%s)' % why}
        log(json.dumps(line, ensure_ascii=False))
        return 0, line
    rc, msg = tree_check(tree)
    if rc:
        line = {'at': at, 'plan': 'skipped', 'why': msg}
        log(json.dumps(line, ensure_ascii=False))
        return 1, line
    rc, msg = planner(tree)
    if rc:
        line = {'at': at, 'plan': 'skipped', 'why': msg}
        log(json.dumps(line, ensure_ascii=False))
        return 1, line
    argv = [sys.executable, '-X', 'utf8', '-B', os.path.join(tree, 'tools', 'roster_top5.py'), '--apply']
    if probe:
        argv.insert(-1, '--probe')
    if not dry:
        argv.append('--commit')
    rc, text = run(argv, tree)
    said = plan_line(text)
    if 'UNCHANGED' in said:
        line = {'at': at, 'plan': 'unchanged', 'why': said[:300]}
        log(json.dumps(line, ensure_ascii=False))
        return 0, line
    if said.startswith('REFUSED') or rc:
        line = {'at': at, 'plan': 'refused', 'rc': rc, 'why': (said or text[-300:])[:300]}
        log(json.dumps(line, ensure_ascii=False))
        return 1, line
    if not said.startswith('written ai_fleet.json'):
        line = {'at': at, 'plan': 'no plan line', 'rc': rc, 'why': text[-300:]}
        log(json.dumps(line, ensure_ascii=False))
        return 1, line
    if dry:
        line = {'at': at, 'plan': 'dry', 'why': said}
        log(json.dumps(line, ensure_ascii=False))
        return 0, line
    if 'pushed ' not in text:
        nc = [s.strip() for s in text.splitlines() if 'COMMITTED' in s]
        line = {'at': at, 'plan': 'changed, NOT pushed', 'why': (nc[0] if nc else text[-300:])[:300]}
        log(json.dumps(line, ensure_ascii=False))
        return 1, line
    sha = pushed_line(text)
    if not sha:
        nc = [s.strip() for s in text.splitlines() if 'COMMITTED' in s]
        line = {'at': at, 'plan': 'changed, NOT pushed', 'why': (nc[0] if nc else text[-300:])[:300]}
        log(json.dumps(line, ensure_ascii=False))
        return 1, line
    rc, ktext = (publish or kit_publish)(tree)
    kit = ''
    for ln in ktext.splitlines():
        if 'room-roster.md (at ' in ln:
            kit = ln.split('(at ', 1)[1].rstrip(')').strip()
        elif 'room kit:' in ln and 'sha ' in ln and not kit:
            kit = 'kit ' + ln.split('sha ', 1)[1].split()[0]
    bad = (rc != 0) or 'DIFFERS' in ktext or 'publish failed' in ktext or 'REFUSED' in ktext
    line = {'at': at, 'plan': 'changed', 'seats': said.replace('written ai_fleet.json: ', ''), 'commit': sha,
            'kit': kit, 'published': 'no: %s' % ktext[-200:] if bad else 'yes'}
    log(json.dumps(line, ensure_ascii=False))
    return (1 if bad else 0), line


def kit_publish(tree):
    """the kit as the runners read it: room-kit + room-roster, packed from the tree's clean HEAD"""
    return run([sys.executable, '-X', 'utf8', '-B', os.path.join(tree, 'tools', 'room_kit_publish.py')], tree, 1500)


def append_log(line):
    print(line, flush=True)
    try:
        os.makedirs(os.path.dirname(LOG), exist_ok=True)
        with open(LOG, 'a', encoding='utf-8') as fh:
            fh.write(line + '\n')
    except OSError as e:  # noqa: BLE001 (a log that cannot be written never stops the step)
        print('log not written: %s' % str(e)[:120], flush=True)


def selftest():
    ok = 0
    calls = []
    tmp = tempfile.mkdtemp(prefix='roster_hourly_')

    def fake_run(argv, cwd):
        calls.append(list(argv))
        if any('roster_top5.py' in a for a in argv):
            return 0, (fake_run.plan or '')
        return 0, ''

    def fake_tree(tree):
        return 0, ''

    def fake_planner(tree):
        return 0, ''

    def fake_publish(tree):
        calls.append(['publish'])
        return 0, 'room kit: 40 files, 1 bytes, sha 0707d057cc98e6a8\npublished engine/current/fleet/room-roster.md (at fd1555db339b149e)'

    lines = []
    # a. the same plan: no commit, no push, no publish
    fake_run.plan = 'FILL: 95 seats\nUNCHANGED: the seats are the router\'s (nothing written)'
    calls[:] = []
    rc, line = step(tmp, run=fake_run, publish=fake_publish, log=lines.append, landing=lambda *a: '',
         tree_check=fake_tree,
         planner=fake_planner)
    assert rc == 0 and line['plan'] == 'unchanged' and ['publish'] not in calls, (rc, line, calls)
    assert len(calls) == 1 and '--commit' in calls[0], calls          # applied, never committed by us
    ok += 1
    # b. a changed plan: exactly one commit-and-push run, then ONE publish, in that order
    fake_run.plan = 'written ai_fleet.json: 12 runners, 95 seats\npushed 3e279ce1'
    calls[:] = []
    rc, line = step(tmp, run=fake_run, publish=fake_publish, log=lines.append, landing=lambda *a: '',
         tree_check=fake_tree,
         planner=fake_planner)
    assert rc == 0 and line['plan'] == 'changed' and line['commit'] == '3e279ce1', (rc, line)
    assert [c for c in calls if c == ['publish']] and calls.index(['publish']) == len(calls) - 1, calls
    assert line['kit'] == 'fd1555db339b149e' and line['published'] == 'yes', line
    ok += 1
    # c. a landing holds the roster file: nothing runs at all
    calls[:] = []
    rc, line = step(tmp, run=fake_run, publish=fake_publish, log=lines.append, landing=lambda *a: 'index.lock')
    assert rc == 0 and line['plan'] == 'skipped' and 'index.lock' in line['why'] and not calls, (rc, line, calls)
    ok += 1
    # d. the roster check refused the plan: no publish
    fake_run.plan = 'REFUSED (roster check): R4 r2: a seat on a key its runner does not hold'
    calls[:] = []
    rc, line = step(tmp, run=fake_run, publish=fake_publish, log=lines.append, landing=lambda *a: '',
         tree_check=fake_tree,
         planner=fake_planner)
    assert rc == 1 and line['plan'] == 'refused' and ['publish'] not in calls, (rc, line, calls)
    ok += 1
    # e. the commit did not push: no publish (the kit must match master)
    fake_run.plan = 'written ai_fleet.json: 12 runners, 96 seats\nCOMMITTED, NOT PUSHED: the merge with origin/master stopped'
    calls[:] = []
    rc, line = step(tmp, run=fake_run, publish=fake_publish, log=lines.append, landing=lambda *a: '',
         tree_check=fake_tree,
         planner=fake_planner)
    assert rc == 1 and line['plan'] == 'changed, NOT pushed' and ['publish'] not in calls, (rc, line, calls)
    ok += 1
    # f. a dry run never commits and never publishes
    fake_run.plan = 'written ai_fleet.json: 12 runners, 95 seats'
    calls[:] = []
    rc, line = step(tmp, run=fake_run, publish=fake_publish, log=lines.append, landing=lambda *a: '',
         tree_check=fake_tree, dry=True, planner=fake_planner)
    assert rc == 0 and line['plan'] == 'dry' and not [c for c in calls if c == ['publish']], (rc, line, calls)
    assert '--commit' not in calls[0], calls
    ok += 1
    # g. landing_now reads the marker in the lander's worktree, plain and through a worktree's 'gitdir:' file
    d = os.path.join(tmp, 'a', '.git')
    os.makedirs(d)
    assert landing_now(os.path.join(tmp, 'a')) == ''
    open(os.path.join(d, 'index.lock'), 'w').close()
    assert landing_now(os.path.join(tmp, 'a')) == 'index.lock'
    w = os.path.join(tmp, 'b')
    os.makedirs(w)
    with open(os.path.join(w, '.git'), 'w', encoding='utf-8') as fh:
        fh.write('gitdir: %s\n' % d)
    assert landing_now(w) == 'index.lock'
    os.remove(os.path.join(d, 'index.lock'))
    open(os.path.join(d, 'CHERRY_PICK_HEAD'), 'w').close()
    assert landing_now(w) == 'CHERRY_PICK_HEAD'
    ok += 1
    # h. the live main checkout is refused as a run tree
    rc, why = ensure_tree(ROOT, main=ROOT)
    assert rc == 1 and 'live main checkout' in why, (rc, why)
    ok += 1
    # i. --hourly: one good step an hour; a skip or a failure retries on the next tick
    lp = os.path.join(tmp, 'log.jsonl')

    def put(obj):
        with open(lp, 'w', encoding='utf-8') as fh:
            fh.write(json.dumps(obj) + '\n')
    if os.path.exists(lp):
        os.remove(lp)
    assert due(lp, '2026-11-13T21:19:00Z')[0] is True                        # nothing logged yet: due
    put({'at': '2026-11-13T21:19:00Z', 'plan': 'unchanged'})
    assert due(lp, '2026-11-13T21:24:00Z')[0] is False                       # this hour is done
    assert due(lp, '2026-11-13T22:01:00Z')[0] is True                        # a new hour: due
    put({'at': '2026-11-13T21:19:00Z', 'plan': 'skipped', 'why': 'a landing holds the roster file (index.lock)'})
    assert due(lp, '2026-11-13T21:24:00Z')[0] is True                        # a landing skip retries the same hour
    put({'at': '2026-11-13T21:19:00Z', 'plan': 'changed, NOT pushed'})
    assert due(lp, '2026-11-13T21:24:00Z')[0] is True                        # a push that did not go retries too
    ok += 1
    # j. only a line that IS 'pushed <sha>' counts as a push; a sentence with the word in it does not
    assert pushed_line('pushed 3e279ce1') == '3e279ce1'
    assert pushed_line('nothing was pushed today') == '' and pushed_line('COMMITTED, NOT PUSHED: x') == ''
    fake_run.plan = 'written ai_fleet.json: 12 runners, 95 seats\nnothing was pushed today'
    calls[:] = []
    rc, line = step(tmp, run=fake_run, publish=fake_publish, log=lines.append, landing=lambda *a: '',
         tree_check=fake_tree,
         planner=fake_planner)
    assert rc == 1 and line['plan'] == 'changed, NOT pushed' and ['publish'] not in calls, (rc, line, calls)
    ok += 1
    # k. a publish that did not match on read-back is not 'published'
    def fake_diff(tree):
        calls.append(['publish'])
        return 0, 'published engine/current/kit/room-kit.md, read back DIFFERS'
    fake_run.plan = 'written ai_fleet.json: 12 runners, 95 seats\npushed 3e279ce1'
    calls[:] = []
    rc, line = step(tmp, run=fake_run, publish=fake_diff, log=lines.append, landing=lambda *a: '',
         tree_check=fake_tree,
         planner=fake_planner)
    assert rc == 1 and line['published'].startswith('no:'), (rc, line)
    ok += 1
    # l. a tree that is not ours is never forced: local work in it is refused, a clean one is taken
    other = os.path.join(tmp, 'c')
    os.makedirs(other)
    os.makedirs(os.path.join(other, '.git'))

    def dirty(argv, cwd, timeout=1200):
        if 'status' in argv:
            return 0, ' M tools/someone_elses.py'
        return 0, ''
    rc, why = ensure_tree(other, main=tmp, run=dirty)
    assert rc == 1 and 'holds local work' in why, (rc, why)

    def clean(argv, cwd, timeout=1200):
        return 0, ''
    assert ensure_tree(other, main=tmp, run=clean) == (0, ''), ensure_tree(other, main=tmp, run=clean)
    ok += 1
    # m. the planner's own guard: a tree whose roster_top5 has no NEVER-CUT skips the hour (an apply there cut runners 4, 7,
    #    9 and 10 at 21:26Z); a tree that has it runs
    pdir = os.path.join(other, 'tools')
    os.makedirs(pdir)
    with open(os.path.join(pdir, 'roster_top5.py'), 'w', encoding='utf-8') as fh:
        fh.write('def plan(...):\n    pass\n')
    rc, why = planner_ready(other)
    assert rc == 1 and 'NEVER-CUT' in why, (rc, why)
    calls[:] = []
    fake_run.plan = 'written ai_fleet.json: 12 runners, 95 seats\npushed 3e279ce1'
    rc, line = step(other, run=fake_run, publish=fake_publish, log=lines.append, landing=lambda *a: '',
         tree_check=fake_tree)
    assert rc == 1 and line['plan'] == 'skipped' and 'NEVER-CUT' in line['why'] and not calls, (rc, line, calls)
    with open(os.path.join(pdir, 'roster_top5.py'), 'a', encoding='utf-8') as fh:
        fh.write('\n\ndef never_cut(plan, current, ok=None):\n    return plan, 0\n')
    assert planner_ready(other) == (0, ''), planner_ready(other)
    rc, line = step(other, run=fake_run, publish=fake_publish, log=lines.append, landing=lambda *a: '',
         tree_check=fake_tree)
    assert rc == 0 and line['plan'] == 'changed', (rc, line)
    ok += 1
    shutil.rmtree(tmp, ignore_errors=True)
    print('ROSTER_HOURLY SELFTEST: %d of %d' % (ok, 13))
    return 0 if ok == 13 else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--tree', default=DEFAULT_TREE, help='the clean master worktree the step runs in (created on first run)')
    ap.add_argument('--hourly', action='store_true', help='the job tick: run only when this UTC hour has no good step yet')
    ap.add_argument('--dry', action='store_true', help='plan in the worktree; no commit, no publish')
    ap.add_argument('--probe', action='store_true', help='run roster_top5 --probe first (real provider calls)')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.hourly:
        ok, last = due()
        if not ok:
            return 0                                                     # quiet: this hour is done, one line is the log
    rc, _ = step(a.tree, publish=kit_publish, log=append_log, kitpub=KITPUB, dry=a.dry, probe=a.probe)
    return rc


if __name__ == '__main__':
    sys.exit(main())
