"""app_sessions.py - which agents are ALIVE in the Claude desktop app, read from the app's own session records.

Why (the admin, 11-15 ~02:00Z, the 3rd-4th time): "site agent ... is alive and live in the same app as you and you keep
calling her idle". agent_ctl and the hub heartbeat watch processes and logs; an agent that lives as a session in the
desktop app has neither, so both called site "stopped" while her session had 410 turns and was answering. The app keeps
one JSON record per session under each profile:
    %LOCALAPPDATA%/Claude-Data/<profile>/claude-code-sessions/<org>/<account>/local_<id>.json
    %LOCALAPPDATA%/B4L_claude_profiles/<profile>/claude-code-sessions/<org>/<account>/local_<id>.json
A record that is not archived is a session the app holds open: a message to it starts its turn, so the agent is alive.
Its lastActivityAt says working (a turn within WORKING_S) or waiting (open, between turns).

Read only. No message text is read: only sessionId, cwd, title, model, isArchived and the activity times.

usage: app_sessions.py [--json] | --selftest
"""
import glob
import json
import os
import sys
import time

WORKING_S = 300          # a turn edge in the last 5 minutes: working; older but open: waiting
ROOTS = ('Claude-Data', 'B4L_claude_profiles')
OVERRIDE = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'app_agents.json')   # {"<sessionId>": "<agent>"}


def _local():
    return os.environ.get('LOCALAPPDATA') or os.path.join(os.path.expanduser('~'), 'AppData', 'Local')


def records(base=None):
    """every session record of every app profile: [(profile root, path)]"""
    base = base or _local()
    out = []
    for root in ROOTS:
        for p in glob.glob(os.path.join(base, root, '*', 'claude-code-sessions', '*', '*', 'local_*.json')):
            out.append((root, p))
    return out


def agent_of(root, cwd, override=None):
    """the fleet agent a session works as, from the folder it runs in (and the profile, for the two site seats)"""
    c = (cwd or '').replace('/', '\\').rstrip('\\').lower()
    leaf = c.rsplit('\\', 1)[-1]
    if leaf == 'bull4life_engine_v9':
        return 'engine'
    if leaf == 'bull4life platform':
        return 'site' if root == 'B4L_claude_profiles' else 'site2'
    if leaf == 'b4l_lanes_shared':
        return 'engine_helper'
    if '\\b4l\\agents\\' in c:
        return c.split('\\b4l\\agents\\', 1)[1].split('\\', 1)[0]
    return ''


TRANSCRIPTS = os.path.join(os.path.expanduser('~'), '.claude*', 'projects', '*', '%s.jsonl')


def transcript_mtime(cli_id, pattern=None):
    """TRANSCRIPT-AGE (engine 11-16 13:3xZ): the newest write of the session's CLI transcript, or None. The app's own
    lastActivityAt lagged 14 min while engine worked mid-turn (the page drew it waiting); the transcript is written on
    every message and tool result, so its age is the agent's true last act."""
    if not cli_id or not all(c.isalnum() or c == '-' for c in str(cli_id)):
        return None
    got = []
    for q in (glob.glob(pattern % cli_id) if pattern else real_transcripts(cli_id)):
        try:
            got.append(os.path.getmtime(q))
        except OSError:
            pass
    return max(got) if got else None


def real_transcripts(cli_id, home=None):
    """AGENT-TABLE-TRUTH (12-07): the paths a session's transcript can have. Test sessions had left 3,906 project folders
    under the temp dir, and globbing all 3,929 once per open session took 551 s of the agent table's 675 s build, so its
    job was stopped as stuck. A session's own folder is never one of those, so they are not looked in."""
    return [os.path.join(f, '%s.jsonl' % cli_id) for f in project_folders(home or os.path.expanduser('~'))]


def project_folders(home):
    """every ~/.claude*/projects/<folder> that is not a temp-dir scaffold"""
    out = []
    for projects in glob.glob(os.path.join(glob.escape(home), '.claude*', 'projects')):
        try:
            out += [e.path for e in os.scandir(projects) if '-AppData-Local-Temp' not in e.name and e.is_dir()]
        except OSError:
            continue
    return out


STALE_S = 2 * 3600       # no app process reading: a record silent longer than this is no open seat (a waiter re-arms in 115 min)


def app_running():
    """True when the Claude DESKTOP app runs (its exe under WindowsApps/Claude_* or AnthropicClaude), False when it does not,
    None when the processes cannot be read. The npm CLI is also claude.exe, so a name alone proves nothing."""
    try:
        import psutil
        for p in psutil.process_iter(['name']):
            if str(p.info.get('name') or '').lower() != 'claude.exe':
                continue
            try:
                exe = (p.exe() or '').lower()
            except Exception:                            # noqa: BLE001 (a process that left)
                continue
            exe = exe.replace('\\', '/')
            if ('/windowsapps/claude_' in exe or '/anthropicclaude/' in exe) and '/node_modules/' not in exe:
                return True
        return False
    except Exception:                                    # noqa: BLE001
        return None


def alive(base=None, now=None, override_path=OVERRIDE, transcripts=None, app_on=Ellipsis):
    """{agent: {state, session, title, model, age_s, profile}} for every agent with an open (not archived) app session;
    when one agent has several, the newest wins.
    LIVE-TRUE-HEADLINE (engine 11-19 13:43Z: site2 read 'waiting' and counted up 33 h after the desktop app was closed at
    12:05Z; only the 4 npm CLIs ran): a record is an open seat only while the desktop app runs. With the app down it reads
    'stopped' (a transcript written in the last WORKING_S still reads 'working'); when the processes cannot be read
    (app_on None) a record silent over STALE_S is 'stopped'. app_on: the app_running() answer, injected by tests."""
    now = time.time() if now is None else now
    app_on = app_running() if app_on is Ellipsis else app_on
    try:
        over = json.load(open(override_path, encoding='utf-8')) if override_path and os.path.isfile(override_path) else {}
    except (OSError, ValueError):
        over = {}
    best = {}
    for root, p in records(base):
        try:
            d = json.load(open(p, encoding='utf-8'))
        except (OSError, ValueError):
            continue
        if d.get('isArchived'):
            continue
        if d.get('scheduledTaskId'):
            # TASK-RUN-NO-SEAT (site2 11-17, row t_2611170405356751d7): a run of the app's scheduled task (claude-data-wake runs
            # in the site folder) is no seat: as the newest session there it would stand in for site2 and take its wakes
            continue
        sid = str(d.get('sessionId') or '')
        name = over.get(sid) or agent_of(root, d.get('cwd'))
        if not name:
            continue
        last = max(float(d.get('lastActivityAt') or 0), float(d.get('lastTurnEdgeAt') or 0)) / 1000.0
        last = max(last, transcript_mtime(d.get('cliSessionId'), transcripts) or 0)
        age = max(0, int(now - last)) if last else None
        state = 'working' if age is not None and age <= WORKING_S else 'waiting'
        if state == 'waiting' and (app_on is False or (app_on is None and (age is None or age > STALE_S))):
            state = 'stopped'
        row = {'state': state, 'session': sid,
               'title': str(d.get('title') or '')[:80], 'model': str(d.get('model') or ''), 'age_s': age, 'profile': root}
        old = best.get(name)
        if old is None or (age if age is not None else 10 ** 12) < (old['age_s'] if old['age_s'] is not None else 10 ** 12):
            best[name] = row
    return best


def _selftest():
    import tempfile
    now = 1_800_000_000.0
    with tempfile.TemporaryDirectory() as t:
        def put(root, sid, cwd, age_s, archived=False, title='x', **extra):
            d = os.path.join(t, root, 'prof', 'claude-code-sessions', 'org', 'acct')
            os.makedirs(d, exist_ok=True)
            json.dump(dict({'sessionId': sid, 'cwd': cwd, 'title': title, 'model': 'claude-opus-5-5', 'isArchived': archived,
                            'lastActivityAt': (now - age_s) * 1000, 'lastTurnEdgeAt': (now - age_s) * 1000}, **extra),
                      open(os.path.join(d, sid + '.json'), 'w', encoding='utf-8'))
        put('B4L_claude_profiles', 'local_s1', r'C:\Users\x\Desktop\Bull4Life platform', 109, title='Site agent handoff QA')
        put('Claude-Data', 'local_s2', r'C:\Users\x\Desktop\Bull4Life platform', 1062)
        put('Claude-Data', 'local_h2', r'C:\Users\x\B4L\agents\engine_helper2', 30)
        put('Claude-Data', 'local_e_old', r'C:\Users\x\Desktop\bull4life_engine_v9', 600000, archived=True)
        put('B4L_claude_profiles', 'local_e', r'C:\Users\x\Desktop\bull4life_engine_v9', 4000)
        put('Claude-Data', 'local_e2', r'C:\Users\x\Desktop\bull4life_engine_v9', 20)
        put('Claude-Data', 'local_f', r'C:\Users\x\B4L_work\fable', 20)
        a = alive(base=t, now=now, override_path='', app_on=True)
        # the plant the admin named: site's open app session is alive and working, never "stopped"
        assert a['site']['state'] == 'working' and a['site']['session'] == 'local_s1', a
        assert a['site2']['state'] == 'waiting', a                          # open, between turns
        assert a['engine_helper2']['state'] == 'working', a
        assert a['engine']['session'] == 'local_e2', a                      # the newest of several wins
        assert 'fable' not in a and len(a) == 4, sorted(a)                  # a folder that is no agent is not guessed
        # TASK-RUN-NO-SEAT plant: a scheduled task's run in the site folder, newer than site2's own session, never stands in
        # for site2 (red before: the newest session there won, local_run)
        put('Claude-Data', 'local_run', r'C:\Users\x\Desktop\Bull4Life platform', 5, scheduledTaskId='claude-data-wake')
        a = alive(base=t, now=now, override_path='', app_on=True)
        assert a['site2']['session'] == 'local_s2', a
        put('B4L_claude_profiles', 'local_s1', r'C:\Users\x\Desktop\Bull4Life platform', 109, archived=True)
        a = alive(base=t, now=now, override_path='', app_on=True)
        assert 'site' not in a and 'site2' in a, sorted(a)                  # an archived session is not alive
        # TRANSCRIPT-AGE plant: site2's app stamp is 1062 s old, but its transcript was written 20 s ago - it is at work
        # (red before: the app stamp alone read waiting)
        d2 = os.path.join(t, 'Claude-Data', 'prof', 'claude-code-sessions', 'org', 'acct', 'local_s2.json')
        j = json.load(open(d2, encoding='utf-8'))
        j['cliSessionId'] = 'abc-123'
        json.dump(j, open(d2, 'w', encoding='utf-8'))
        tp = os.path.join(t, 'tr')
        os.makedirs(tp, exist_ok=True)
        tf = os.path.join(tp, 'abc-123.jsonl')
        open(tf, 'w').write('{}')
        os.utime(tf, (now - 20, now - 20))
        a = alive(base=t, now=now, override_path='', transcripts=os.path.join(tp, '%s.jsonl'), app_on=True)
        assert a['site2']['state'] == 'working' and a['site2']['age_s'] == 20, a['site2']
        assert transcript_mtime('../x', os.path.join(tp, '%s.jsonl')) is None, 'a path in the id is refused'
    print('app_sessions selftest OK: 9 checks')


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        _selftest()
    else:
        a = alive()
        if '--json' in sys.argv:
            print(json.dumps(a, indent=1))
        else:
            for n, r in sorted(a.items(), key=lambda x: x[1]['age_s'] if x[1]['age_s'] is not None else 10 ** 12):
                print('%-16s %-8s %6ss  %s  (%s)' % (n, r['state'], r['age_s'], r['title'], r['profile']))
