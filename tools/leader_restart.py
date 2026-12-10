#!/usr/bin/env python3
"""leader_restart.py - put the newest room kit under the fleet's windows (engine, 2026-10-29).

A kit change (a roster, the swap order, the prompt) reaches only windows that START after it was published. This asks every runner's
running window to end, then starts a fresh window with the right roster. A window with at most --quiet agents working is
stopped at once (fleet_queue's stop list: it sends its closed tasks and ends, its open cards stay). A busier one is asked
to drain (11-02, FLEET-DRAIN: it takes no new card, its agents finish the cards they hold, it ends within 20 minutes):
before, a busy window was only waited for, and a busy fleet never got quiet, so a fixed kit waited out the 6-hour window.
A window that ignores the drain (a kit from before it) is stopped after --hard minutes.

    python tools/leader_restart.py [--quiet 1] [--only 0,1,2] [--minutes 35] [--hard 22]
    python tools/leader_restart.py --selftest

Roster: every runner of the AI fleet takes ai_fleet.json (11-01, the admin: one AI fleet).
"""
import json
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fleet_kept import KEPT  # noqa: E402 (the one list of kept runners: tools/fleet_kept.py)
RESEARCH = KEPT      # 10-31: all three windows run the research room (the layer room judges layer files only, and layers measured as timing noise)


def roster_of(r):
    return 'ai_fleet.json'


def decide(table, quiet):
    """'stop' (a running window with at most `quiet` agents working), 'wait' (running, busier), 'start' (not running)"""
    if (table or {}).get('state') != 'running':
        return 'start'
    working = sum(1 for a in (table or {}).get('agents', []) if a.get('state') == 'working')
    return 'stop' if working <= quiet else 'wait'


def escalate(d, drained_at, t, hard_min):
    """a busy window asked to drain that still runs after hard_min minutes ignores the drain (a kit from before it): stop it"""
    return 'stop' if d == 'wait' and drained_at and t - drained_at >= hard_min * 60 else d


def _val(argv, flag, default):
    """the value after flag, or default when there is none (11-01, SI001278: a flag last in argv raised IndexError)"""
    i = argv.index(flag) if flag in argv else -1
    return argv[i + 1] if 0 <= i and i + 1 < len(argv) else default


def run_of_room(jobs_by_run, r):
    """the run that holds runner r's concurrency group: the in-progress run with a job named 'room (r)' (None if none)"""
    for run, names in jobs_by_run.items():
        if 'room (%s)' % r in names:
            return run
    return None


def live_jobs(repo=None):
    """{run id: [job names]} for the in-progress agentfleet runs of the fleet repo (11-01 O314: the table's run id was a finished run)"""
    import subprocess as sp
    if repo is None:
        repo = fleet_repo()                                  # the fleet repo is named in studies/std_eval, not here
    out = {}
    ls = sp.run(['gh', 'run', 'list', '-R', repo, '--status', 'in_progress', '--limit', '30', '--json', 'databaseId,workflowName'],
                capture_output=True, text=True, timeout=120)
    for row in json.loads(ls.stdout or '[]'):
        if row.get('workflowName') != 'agentfleet':
            continue
        vw = sp.run(['gh', 'run', 'view', str(row['databaseId']), '-R', repo, '--json', 'jobs'], capture_output=True, text=True, timeout=120)
        out[str(row['databaseId'])] = [j.get('name') for j in json.loads(vw.stdout or '{}').get('jobs') or []]
    return out


PUBLISH_S = 420          # one kit.publish try (the verb's own box step is 400 s; its fleet read before it is not counted there)
PUBLISH_TRIES = 3        # R5 reads a timed-out git diff as 'uncommitted changes': that refusal is retried, a real dirty tree is not


def _tail(x, n=400):
    if isinstance(x, bytes):
        x = x.decode('utf-8', 'replace')
    return (x or '')[-n:]


def head_short():
    """HEAD as fleet_ctl logs it (8 hex), '' when git does not answer in time"""
    try:
        r = subprocess.run(['git', '-C', ROOT, 'rev-parse', '--short=8', 'HEAD'], capture_output=True, text=True, timeout=30)
        return (r.stdout or '').strip() if r.returncode == 0 else ''
    except (OSError, subprocess.SubprocessError):
        return ''


def published_head(log=None):
    """the HEAD (8 hex) of the last kit.publish that read back MATCH, from fleet_ctl's log; '' when there is none"""
    if log is None:
        import fleet_ctl
        log = fleet_ctl.LOG
    last = ''
    try:
        with open(log, encoding='utf-8', errors='replace') as f:
            for ln in f:
                if '"kit.publish"' in ln and '"ok": true' in ln:
                    try:
                        last = json.loads(ln).get('head') or last
                    except ValueError:
                        pass
    except OSError:
        pass
    return last


def publish_kit(deadline, run=None, sleep=None, now=None, log=None):
    """(ok, why). 11-06: kit.publish timed out 3 times at 600 s with no traceback-free reason and no output (21:33Z-01:22Z, 5 failed
    restarts in a row): the kit already published from this HEAD is not packed again; a try is bounded by the time left and a
    timeout says what the verb last printed; R5's git-diff timeout (read as 'uncommitted changes') is tried again."""
    run = run or subprocess.run
    sleep = sleep or time.sleep
    now = now or time.time
    head = head_short()
    if head and head == published_head(log):
        return True, 'kit already published from HEAD %s: not packed again' % head
    why = ''
    for attempt in range(1, PUBLISH_TRIES + 1):
        left = deadline - now()
        if left < 60:
            return False, '%s (no time left for another try: %d s)' % (why or 'kit.publish not started', max(0, int(left)))
        cmd = [sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'fleet_ctl.py'), 'run', 'kit.publish']
        try:
            pub = run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=min(PUBLISH_S, left))
        except subprocess.TimeoutExpired as e:
            if head and head == published_head(log):               # it published, then hung on the read back or the exit
                return True, 'kit.publish hung after it published HEAD %s' % head
            return False, 'kit.publish timed out after %d s; its last output: %s' % (e.timeout, (_tail(e.stdout) + _tail(e.stderr))[-400:] or 'none')
        out = (pub.stdout or '') + (pub.stderr or '')
        if '"ok": true' in (pub.stdout or ''):
            return True, 'kit published from HEAD before the restart'
        why = 'kit.publish failed: %s' % _tail(out)
        if 'TimeoutExpired' not in out:
            return False, why
        sleep(20)                                                   # a git read timed out on a loaded disk: not a verdict on the tree
    return False, why


def fleet_repo():
    """the fleet repo studies/std_eval names; its import prints a note about the dead org repo (since 10-04) that is not this tool's fault"""
    import contextlib
    import io
    sys.path.insert(0, os.path.join(ROOT, 'studies'))
    with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
        import std_eval as E
    return E.REPOS['xxxxx']


def main(argv):
    if argv[:1] in (['--help'], ['-h']):                          # 11-01: --help printed nothing and started a restart pass; help never restarts
        print(__doc__)
        return 0
    quiet = int(_val(argv, '--quiet', '1'))
    only_s = _val(argv, '--only', '')
    only = set(only_s.split(',')) if only_s else None
    minutes = float(_val(argv, '--minutes', '35'))
    hard = float(_val(argv, '--hard', '22'))
    import fleet_queue as Q
    # 11-03 18:3xZ: the proving-phase restart ran on kit a335ab29, packed before the 20-seat roster was committed, so runners
    # 1 and 2 came up with 14 and 19 seats. A restart exists to put HEAD under the windows: the kit is published from HEAD
    # first, and a publish that fails (HEAD not pushed, a dirty roster) stops the restart.
    # 11-03 18:4xZ: a restart run by hand next to the doctor's (fleet_ctl window.restart, the same tool) started a second
    # window on runner 0; one restart at a time, whoever starts it
    import fleet_ctl
    others = fleet_ctl.running_tools(['leader_restart.py']).get('leader_restart.py') or []
    if others:
        print('another leader_restart is running (pid %s): no second restart' % ', '.join(others), flush=True)
        return 1
    t0 = time.time()                                              # 11-06: the budget counts the publish (it did not: 600 s + 35 min passed the verb's 2400 s kill)
    if '--no-publish' not in argv:
        ok, why = publish_kit(t0 + minutes * 60 * 0.5)
        print(why, flush=True)
        if not ok:
            print('no restart', flush=True)
            return 1
    # 11-03: a LEFT list (runners 3-9, from the three-window days) stayed here, so every restart of 3-9 since they opened at
    # 00:00Z said 'restarted []' while the doctor logged FIXED; the kept list is the one list now
    todo = [r for r in KEPT if only is None or r in only]
    stopped, drained, done, stop_at, cancelled = {}, {}, [], {}, {}
    jobs_seen = []                                                # live_jobs once a pass, not once a runner (12 runners x 13 gh calls)

    def ask(r, t, how):
        if not jobs_seen:
            jobs_seen.append(live_jobs())
        run = run_of_room(jobs_seen[0], r) or t.get('run')                    # the run that holds the group, not the table's id
        extra = ['--drain'] if how == 'drain' else []
        subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'fleet_queue.py'), 'stop', '--runner', r, '--run', str(run)] + extra,
                       capture_output=True, text=True)
        return run
    while todo and time.time() - t0 < minutes * 60:
        del jobs_seen[:]
        for r in list(todo):
            t = Q.cc_read('room-r%s' % r) or {}
            try:
                t = Q.ended_table(t) or t                    # 11-04: a run killed before its last table still said 'running'
            except Exception:                                # noqa: BLE001 (GitHub unread: the table as it is)
                pass
            d = escalate(decide(t, quiet), drained.get(r), time.time(), hard)
            if d == 'stop' and r not in stopped:
                stopped[r] = ask(r, t, 'stop')
                stop_at[r] = time.time()
                print('r%s: asked to end (%s)' % (r, stopped[r]), flush=True)
            elif d == 'stop' and r not in cancelled and time.time() - stop_at.get(r, time.time()) >= CANCEL_AFTER_S:
                # 11-09: a runner that cannot read the hub (a call that never returns) never hears the stop: GitHub cancels it
                cancelled[r] = cancel_run(stopped[r])
                print('r%s: no end %d s after the stop: GitHub cancel of run %s: %s' % (r, CANCEL_AFTER_S, stopped[r], cancelled[r]), flush=True)
            elif d == 'wait' and r not in drained:
                ask(r, t, 'drain')
                drained[r] = time.time()
                print('r%s: asked to drain (no new card, the held ones finish)' % r, flush=True)
            elif d == 'start':
                Q.dispatch([r], roster_of(r))
                todo.remove(r)
                done.append(r)
                print('r%s: fresh window started' % r, flush=True)
        time.sleep(30)
    for r in [x for x in todo if x in stopped or x in drained]:   # one last read: the window may have ended in the last 30 s
        t = Q.cc_read('room-r%s' % r) or {}
        if decide(t, quiet) == 'start':
            Q.dispatch([r], roster_of(r))
            todo.remove(r)
            done.append(r)
            print('r%s: fresh window started' % r, flush=True)
    # 11-06: the 02:13Z restart asked 12 windows to end and was killed with none started and no word in its log: say it
    gone = [r for r in todo if r in stopped or r in drained]
    print('restarted %s; still on the old kit: %s%s' % (done, todo, ('; ASKED TO END, NOT RESTARTED: %s (window.start runners=%s)' % (gone, ','.join(gone))) if gone else ''))
    return 3 if gone else 0


CANCEL_AFTER_S = 300      # a window asked to end that still runs this long is cancelled on GitHub (the fleet repo's own token)
PARTNER_TOKEN = os.path.expanduser('~/.b4l_partner_xxxxx_github.token')


def cancel_run(run, sh=None):
    """'cancelled' or the reason it was not. The laptop's own gh login has no admin on the fleet repo (HTTP 403, 11-09); the
    fleet repo's token file (fleet_ctl.PARTNER_TOKEN) is sent as GH_TOKEN and never printed"""
    if not run:
        return 'no run id'
    try:
        tok = open(PARTNER_TOKEN, encoding='utf-8').read().strip()
    except OSError:
        return 'no fleet token file'
    sh = sh or (lambda cmd, env: subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=60).returncode)
    try:
        import fleet_queue as Q
        rc = sh(['gh', 'run', 'cancel', str(run), '-R', Q.dispatch_repo()], dict(os.environ, GH_TOKEN=tok))
    except Exception as e:                                       # noqa: BLE001
        return 'failed: %s' % type(e).__name__
    return 'cancelled' if rc == 0 else 'gh exit %s' % rc


def selftest():
    seen = []
    assert cancel_run('') == 'no run id'
    if os.path.exists(PARTNER_TOKEN):
        assert cancel_run(123, sh=lambda cmd, env: seen.append((cmd, 'GH_TOKEN' in env)) or 0) == 'cancelled' and seen[0][0][:3] == ['gh', 'run', 'cancel'] and seen[0][1]
    run = {'state': 'running', 'agents': [{'state': 'working'}, {'state': 'waiting'}]}
    assert decide(run, 1) == 'stop' and decide(run, 0) == 'wait' and decide({'state': 'done'}, 1) == 'start' and decide({}, 1) == 'start'
    assert roster_of('2') == roster_of('0') == roster_of('1') == roster_of('5') == 'ai_fleet.json'
    jobs = {'41263229878': ['room (0)', 'talker (site_talk_r5)'], '41261766576': ['room (1)'], '41240415752': ['room (2)']}
    assert run_of_room(jobs, '0') == '41263229878' and run_of_room(jobs, '2') == '41240415752' and run_of_room(jobs, '7') is None
    assert _val(['--quiet'], '--quiet', '1') == '1' and _val(['--quiet', '0'], '--quiet', '1') == '0' and _val(['--only'], '--only', '') == ''
    assert escalate('wait', None, 1e9, 22) == 'wait' and escalate('wait', 1e9, 1e9 + 60, 22) == 'wait'
    assert escalate('wait', 1e9, 1e9 + 22 * 60, 22) == 'stop' and escalate('start', 1e9, 2e9, 22) == 'start'
    print('LEADER_RESTART SELFTEST: 7 of 7')
    return 0


if __name__ == '__main__':
    sys.exit(selftest() if sys.argv[1:] == ['--selftest'] else main(sys.argv[1:]))
