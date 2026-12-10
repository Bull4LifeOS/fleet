#!/usr/bin/env python3
"""mine.py - everything one agent owns, read from the live machine, so a new or compacted session never forgets it
(engine, 11-18).

Why (the admin, 11-18 22:3xZ): "you are engine agent the leader everything is yours ... you just dont remmber beacuse
new seesions and you get compacted and our systems are not orginized and that why there alot of stuff runing no agent
take ownership on". The same day engine called the GPU loop's own shard serves "not mine" and left them running: no
tool told a fresh session what it had started, which rows it held, which worktrees and READYs were its own.

The owner is READ from records the fleet already writes, never from a list someone must keep up to date:
  process   up its parent chain, the first of:
              a Claude session  -> the agent whose DM waiter lock (~/.b4l_cc_wake_<agent>.pid) runs under that session
              the job runner    -> the job in ~/B4L/jobs/jobs.json whose script the runner's child runs -> its owner
              an agent folder   -> ~/B4L_work/<a>/, ~/B4L/agents/<a>/, ~/B4L_OpenCode/<a>/, ~/B4L_Qwen/<a>/, .claude-<a>
            nothing above     -> UNOWNED, and an unowned thing is the lead's (engine's) by the admin's rule
  row       the board: claimed by the agent (claim.by or assignee), with its lease end and its READY line
  worktree  `git worktree list`: the branch prefix (<agent>/...), else the agent folder in its path, else the lead
  job       jobs.json owner, with the last result from the runner's history
Read-only: it stops, kills and deletes nothing. It names what is the agent's, and which of it is idle or done.

    python tools/mine.py                 # me: CC_SELF, else the agent of the session this runs under
    python tools/mine.py --as forge
    python tools/mine.py --all           # nothing cut (every recent row's notes, the whole NOW section, every list), plus every
                                         # agent's count and the unowned list (CAP-LOOSEN 12-10)
    python tools/mine.py --json
    python tools/mine.py --selftest
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time

HOME = os.path.expanduser('~')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEAD = 'engine'
JOBS = os.path.join(HOME, 'B4L', 'jobs', 'jobs.json')
HISTORY = os.path.join(HOME, 'B4L_CommandCenter', 'site_jobs_logs', 'history.jsonl')
NO_WINDOW = getattr(subprocess, 'CREATE_NO_WINDOW', 0)
AGENT_DIR = re.compile(r'[\\/](?:B4L_work|B4L_Qwen|B4L_OpenCode|B4L_DeepSeek|B4L[\\/]+agents)[\\/]+([A-Za-z0-9_.\-]+)',
                       re.I)
CLAUDE_DIR = re.compile(r'\.claude-([a-z0-9_]+)', re.I)
RUNNER = re.compile(r'site_jobs\.py', re.I)
SESSION = re.compile(r'^claude\.exe$', re.I)
# the harness of a session is not work an agent started: its waiter, its hooks, its tool servers, the shells around them
HARNESS = re.compile(r'dm_rewake|dm_interrupt|cc\.py"?\s+wake|b4l_cc_mcp|git_guard|clean_guard|te-hook|TokenEconomizer'
                     r'|mcp[-_]server|@modelcontextprotocol|chrome-devtools-mcp|hidden_run\.py|site_jobs\.py'
                     r'|Get-CimInstance|mine\.py|fleet_mcp\.py|engine_mcp\.py|B4L_ProcWatch[\\/]+proc_record'
                     r'|B4L Suite\.exe|b4l-sidecar|b4l[\\/]+sidecar[\\/]|@playwright[\\/]+mcp', re.I)
WRAPPER = re.compile(r'^(bash|sh|cmd|powershell|pwsh|timeout)\.exe$', re.I)
NOT_WORK = re.compile(r'^conhost\.exe$', re.I)
# MINE-FIX (site 11-18): a window on the admin's screen is the admin's, even when a desk tool opened it (desk.py had
# started Chrome, the Claude-in-Chrome host, a McAfee helper and a dell.com page; "yours to stop" would close them)
ADMIN_WINDOW = re.compile(r'^(chrome|msedge|firefox|brave|opera|explorer|notepad|WindowsTerminal|Code|Claude)\.exe$'
                          r'|chrome-extension://|native[-_]?host|mcafee', re.I)
# an agent's own harness, named by what it runs (the launchers write the agent's name into the command line)
HARNESS_OWNER = ((re.compile(r'opencode_run\.ps1"?\s+-Agent\s+([A-Za-z0-9_]+)', re.I), None),
                 (re.compile(r'hermes_cli\.main', re.I), 'atlas'),
                 (re.compile(r'[\\/]([a-z0-9]+)_waker?\.py', re.I), None),
                 (re.compile(r'cc\.py"?\s+beat\s+--as\s+([A-Za-z0-9_]+)', re.I), None),
                 (re.compile(r'\bgit(?:\.exe|-daemon)?\s+daemon\b|\bgit-daemon\b', re.I), LEAD))
# a Claude session's own scratch folder in a command line names the session (Temp/claude/<hash>/<session id>/), and the
# session's transcript folder (~/.claude-<config>/projects/*/<session id>.jsonl) names its agent
CLAUDE_TMP = re.compile(r'Temp[\\/]+claude[\\/]+[0-9a-f]+[\\/]+([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})',
                        re.I)
CONFIG_AGENT = {'engine': 'engine', 'site': 'site', 'helper': 'engine_helper', 'helper2': 'engine_helper2'}


def agent_of_session_id(sid, home=HOME):
    # AUDIT-FIX(t_2612031528196f22e0) 1: no session id names no agent; sid + '.jsonl' on None raised TypeError.
    if not sid:
        return None
    import glob
    for f in glob.glob(os.path.join(home, '.claude-*', 'projects', '*', sid + '.jsonl')):
        cfg = re.search(r'\.claude-([a-z0-9_]+)', f.replace('\\', '/')).group(1)
        return CONFIG_AGENT.get(cfg, cfg)
    return None
# folder names that hold several agents' work, never an agent themselves
NOT_AGENTS = {'workspace', 'wt', 'local_study', 'engine_autoland', 'tasks', 'shared', 'cc_fallback'}


def agent_of_path(text):
    # AUDIT-FIX(t_2612062012320d4314) 9: a path that ENDS at forge's home (no trailing separator) is still forge's.
    # AUDIT-FIX(t_26120912503596c3c6) 3: token boundaries too - a command line starting at the home, or a
    # space after it ('git -C /home/dsh/B4L_DeepSeek status'), is forge's; a word char never bounds it.
    if re.search(r'(?:^|[^\w.\-])B4L_DeepSeek(?:$|[^\w.\-])', text or '', re.I):
        return 'forge'                                    # forge's own home (dsh on DeepSeek)
    for m in AGENT_DIR.finditer(text or ''):
        a = m.group(1)
        if a.lower() not in NOT_AGENTS and not a.lower().startswith('wt_') and '.' not in a:
            return a
    m = CLAUDE_DIR.search(text or '')
    if m and m.group(1).lower() not in ('engine', 'helper', 'site'):
        return CONFIG_AGENT.get(m.group(1).lower(), m.group(1))      # AUDIT-FIX: .claude-helper2 is engine_helper2, not a ghost 'helper2'
    return None


# ---------------------------------------------------------------------------------------------------------- the table
def proc_table():
    """[{pid, ppid, name, cmd, started}] from Win32_Process; started is unix seconds or None"""
    ps = ('Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId,Name,CommandLine,CreationDate'
          ' | ConvertTo-Json -Compress -Depth 2')
    out = subprocess.run(['powershell', '-NoProfile', '-NonInteractive', '-Command', ps], capture_output=True,
                         text=True, encoding='utf-8', errors='replace', timeout=90, creationflags=NO_WINDOW).stdout
    rows = []
    for p in json.loads(out or '[]'):
        m = re.search(r'/Date\((\d+)(?:[+-]\d{2}:?\d{2})?\)/', str(p.get('CreationDate') or ''))   # AUDIT-FIX: the digits are UTC ms; an offset (-0500) is display info, not an adjustment
        rows.append({'pid': int(p.get('ProcessId') or 0), 'ppid': int(p.get('ParentProcessId') or 0),
                     'name': p.get('Name') or '', 'cmd': p.get('CommandLine') or '',
                     'started': int(m.group(1)) / 1000.0 if m else None})
    return rows


def waiter_locks(home=HOME):
    """{agent: waiter pid} from ~/.b4l_cc_wake_<agent>.pid (one waiter per agent, written by dm_rewake)"""
    out = {}
    try:
        names = os.listdir(home)
    except OSError:
        return out
    for n in names:
        m = re.fullmatch(r'\.b4l_cc_wake_(.+)\.pid', n)
        if not m:
            continue
        try:
            first = open(os.path.join(home, n), encoding='utf-8', errors='replace').read().split()
            out[m.group(1)] = int(first[0])
        except (OSError, ValueError, IndexError):
            continue
    return out


def sessions(procs, locks):
    """{claude.exe pid: agent}: each live waiter's chain up to its Claude session. A lock whose pid is gone, or whose
    pid was reused by a program with no session above it, names no session."""
    by = {p['pid']: p for p in procs}
    out = {}
    for agent, pid in locks.items():
        p, seen = by.get(pid), set()
        # AUDIT-FIX(t_2612031528196f22e0) 2: an entry with no 'name' key is skipped, not a KeyError (the table
        # above this function promises the key; a hand-fed or future table may not).
        if not p or not re.search(r'python', p.get('name') or '', re.I):
            continue
        while p and p['pid'] not in seen:
            seen.add(p['pid'])
            if SESSION.match(p.get('name') or ''):
                out[p['pid']] = agent
                break
            p = by.get(p['ppid'])
    return out


def load_jobs(path=JOBS):
    try:
        j = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return []
    return j if isinstance(j, list) else (j.get('jobs') or [])


SCRIPT = re.compile(r'([A-Za-z0-9_.\-]+\.(?:py|ps1|cmd|sh|mjs|js))(?=$|[\s"\'])', re.I)


def job_scripts(job):
    """the scripts a job runs, as file names; a job written as one shell line ('start /b {PY} a.py & {PY} b.py') runs
    each of them"""
    # AUDIT-FIX(t_2612031528196f22e0) 3: argv is a list or nothing - a truthy non-list (a number, a dict) is not
    # iterable item-by-item the way the comprehension assumed; AUDIT-FIX(t_2612062012320d4314) 3: a string argv is
    # one shell line and runs each script it names, the same as a list of lines.
    av = job.get('argv')
    if isinstance(av, str):
        av = [av]
    elif not isinstance(av, list):
        av = []
    return {m.group(1).lower() for a in av for m in SCRIPT.finditer(str(a).replace('\\', '/'))}


def job_of(cmd, jobs):
    """the job whose script this command runs; when several jobs run one script, the one whose other args match most"""
    # AUDIT-FIX(t_2612031528196f22e0) 4: cmd arrives as the string the process table gave, but a hand-fed or
    # odd value (float, int) must coerce, not crash on .replace.
    # AUDIT-FIX(t_2612062012320d4314) 14/18: the command is tokenized (quotes kept) for the arg score, so a quoted
    # argument with a space counts and an argv token that appears only as an argument never matches a script.
    low = str(cmd or '').replace('\\', '/').lower()
    ctoks = [t.strip('"') for t in re.findall(r'"[^"]*"|\S+', low)]
    best, score = None, -1
    for j in jobs:
        if not any(re.search(r'(^|[/\s"])' + re.escape(s) + r'($|[\s"])', low) for s in job_scripts(j)):
            continue
        av = j.get('argv')
        # CODEX-VERIFY(db18c2c55): a string argv is one shell line - tokenize it like the command, so its args
        # score in the tie-break too (job_scripts already reads it as lines).
        # AUDIT-FIX(t_26120912503596c3c6) 4: a multi-command line ('a.py & b.py hlev') scores only the
        # segment that runs this job's script - flattened, another segment's args inflated the tie-break.
        if isinstance(av, str):
            segs = [[t.strip('"') for t in re.findall(r'"[^"]*"|\S+', s.replace('\\', '/').lower())]
                    for s in re.split(r'&&|[&;]', av) if s.strip()]
            scripts = job_scripts(j)
            mine = [s for s in segs if any(t == scr or t.endswith('/' + scr) for t in s for scr in scripts)]
            if mine:
                av = max(mine, key=lambda s: sum(1 for a in s[1:] if a in ctoks))
            else:
                av = [t for s in segs for t in s]
        elif isinstance(av, list):
            # CODEX-VERIFY(b2db6f6d8) + (a2ebefebc): list tokens read like ctoks - tokenized and quote-stripped,
            # so a quoted list argument ('"two words"') scores against the command's stripped token too.
            av = [t.strip('"') for a in av
                  for t in re.findall(r'"[^"]*"|\S+', str(a).replace('\\', '/').lower())]
        else:
            av = []
        extra = sum(1 for a in av[1:] if a in ctoks)
        if extra > score:
            best, score = j, extra
    return best


def owner_of(p, by, sess, jobs):
    """(owner, via) for one process, read up its parent chain"""
    q, seen = p, set()
    while q and q['pid'] not in seen:
        seen.add(q['pid'])
        if q['pid'] in sess:
            return sess[q['pid']], 'session'
        par = by.get(q['ppid'])
        if par and RUNNER.search(par.get('cmd') or ''):    # AUDIT-FIX(t_26120912503596c3c6) +1: a null CommandLine parent names no runner
            j = job_of(q['cmd'], jobs)
            if j:
                return j.get('owner') or LEAD, 'job ' + str(j.get('name'))
            # AUDIT-FIX(t_2612062012320d4314) 12 + CODEX-VERIFY(b2db6f6d8): no job matches - stop at the runner
            # (never claim the worker for an ancestor above it); the detached-worker loop below may still
            # name the job that runs this script (a worker whose parent is the runner itself).
            break
        a = agent_of_path(q['cmd'])
        if a:
            return a, 'folder'
        for rx, who in HARNESS_OWNER:
            m = rx.search(q['cmd'] or '')
            if m:
                return who or m.group(1), 'harness'
        m = CLAUDE_TMP.search(q['cmd'] or '')
        if m:
            a = agent_of_session_id(m.group(1))
            if a:
                return a, 'session scratch'
        q = par
    # a worker its job started detached (fleet_offload local-worker, a serve): the job that runs the same script
    q, seen = p, set()
    while q and q['pid'] not in seen:
        seen.add(q['pid'])
        j = job_of(q['cmd'], jobs)
        for server, spawner in SPAWNERS.items():
            if not j and re.search(r'[\\/]' + re.escape(server), q['cmd'] or '', re.I):
                j = job_of('python tools/' + spawner, jobs)
        if j:
            return j.get('owner') or LEAD, 'job %s (detached)' % j.get('name')
        # AUDIT-FIX(t_26120912503596c3c6) 11: never walk past the runner - a worker the runner started
        # that no job names is not the job some ancestor above the runner runs.
        if RUNNER.search(q.get('cmd') or ''):
            break
        q = by.get(q['ppid'])
    return None, 'parent gone' if not by.get(p['ppid']) else 'no owner on the chain'


# a server a tool starts detached and leaves for the next caller: the tool whose job owns it
SPAWNERS = {'gpu_eval_server.py': 'gpu_coin_loop.py'}


def work(procs, sess, jobs, now, min_age_s=60):
    """the processes that are someone's work: below a session or the job runner, or naming an agent folder, or an
    orphan running our code. Harness programs and shells that only wrap a child are left out."""
    by = {p['pid']: p for p in procs}
    kids = {}
    for p in procs:
        kids.setdefault(p['ppid'], []).append(p)

    def under_ours(p):
        q, seen = by.get(p['ppid']), set()
        while q and q['pid'] not in seen:
            seen.add(q['pid'])
            if q['pid'] in sess or RUNNER.search(q.get('cmd') or ''):   # AUDIT-FIX(t_26120912503596c3c6) 5/12: null CommandLine ancestor
                return True
            q = by.get(q['ppid'])
        return False

    out = []
    for p in procs:
        # AUDIT-FIX(t_2612062012320d4314) 7: a null CommandLine (system/elevated processes) must be skipped, not
        # searched - the `not p['cmd']` guard runs FIRST now.
        if not p.get('cmd') or SESSION.match(p['name']) or NOT_WORK.match(p['name']) or HARNESS.search(p['cmd']) \
                or ADMIN_WINDOW.search(p['name']) or ADMIN_WINDOW.search(p['cmd']):
            continue
        if WRAPPER.match(p['name']) and kids.get(p['pid']):
            continue
        # AUDIT-FIX(t_2612031528196f22e0) 5: started == 0 IS an age (the unix epoch: what Win32_Process yields for a
        # boot-time or missed-parse process), not "unknown". Only a missing/None timestamp means unknown, where the
        # min_age_s filter cannot answer and the process stays listed.
        st = p.get('started')
        age = (now - st) if st is not None else None
        if age is not None and age < min_age_s:
            continue
        ours = under_ours(p) or agent_of_path(p['cmd']) or re.search(r'bull4life|B4L', p['cmd'], re.I)
        if not ours:
            continue
        owner, via = owner_of(p, by, sess, jobs)
        out.append({'pid': p['pid'], 'name': p['name'], 'age_min': round(age / 60.0, 1) if age is not None else None,
                    'owner': owner or LEAD, 'via': via if owner else 'UNOWNED (' + via + '): the lead owns it',
                    'cmd': redact(p['cmd'])[:220]})
    return out


TOKENISH = re.compile(r'(?i)(--?(?:token|api[-_]?key|secret|password|auth|bearer)[=\s]+)(\S+)')


def redact(cmd):
    return TOKENISH.sub(lambda m: m.group(1) + '<value>', cmd or '')


# ------------------------------------------------------------------------------------------------- rows and worktrees
SNAP_MAX_AGE_S = 600               # MINE-FAST: the cached board (tools/board_snapshot.py) answers when it is under 10 min old
NOTES_RECENT_H = 24                # MINE-FAST: a row not updated for 24 h has no note this session has not seen
DIRTY_RECENT_H = 24                # MINE-FAST: a worktree whose index and HEAD are older than this is not re-read


def snapshot_rows(sts, path=None, now=None, max_age_s=SNAP_MAX_AGE_S):
    """{status: [rows]} of every lane from the board snapshot, or None when it is missing, unreadable or older than max_age_s"""
    try:
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import board_snapshot
        doc = board_snapshot.load(path)
    except Exception:                                                            # noqa: BLE001 - no snapshot: the hub answers
        return None
    now = time.time() if now is None else now
    if not doc or not isinstance(doc.get('rows'), list) or now - float(doc.get('at_epoch') or 0) > max_age_s:
        return None
    by = {s: [] for s in sts}
    for r in doc['rows']:
        if r.get('status') in by:
            by[r['status']].append(r)
    return by


def board_rows(agent, hub=None, snap_path=None, now=None, stats=None):
    """the agent's rows that are not closed: claimed or running (with lease and READY), and todo rows assigned to it.
    MINE-FAST: with no hub given (the session start) or a snap_path, a fresh board snapshot answers with no hub call; a missing or
    stale one falls back to the hub. stats['source'] = 'snapshot' or 'hub'."""
    sts = ('claimed', 'running', 'blocked', 'todo')          # MINE-FIX: a blocked row is still mine (site 11-18)
    snap = snapshot_rows(sts, snap_path, now) if (hub is None or snap_path) else None
    if stats is not None:
        stats['source'] = 'snapshot' if snap is not None else 'hub'
    if snap is not None:
        got = [snap[s] for s in sts]
    else:
        if hub is None:
            sys.path.insert(0, os.path.join(HOME, 'B4L_CommandCenter'))
            from cc import Hub
            hub = Hub(agent)
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=len(sts)) as pool:   # MINE-FAST: the four reads side by side, same order out
            got = list(pool.map(lambda s: hub.all_tasks(status=s), sts))
    out = []
    for st, rows_ in zip(sts, got):
        for r in rows_:
            claim = r.get('claim') if isinstance(r.get('claim'), dict) else {}
            # AUDIT-FIX(t_2612031528196f22e0) 6: a claimant is whoever 'by' says, and 0 (or '') is a claimant the
            # hub can store; only an ABSENT 'by' (None) falls back to the assignee. `or` dropped agent 0's rows.
            by_ = claim.get('by')
            # AUDIT-FIX(t_2612062012320d4314) 8: a todo row is matched on its assignee - a requeued row can still
            # carry the expired claim of another agent.
            who = r.get('assignee') if (by_ is None or st == 'todo') else by_
            if who != agent:
                continue
            ready = r.get('ready') if isinstance(r.get('ready'), dict) else {}
            line = ready.get('line') or ''
            if not line and ready.get('branch'):
                line = 'READY %s %s' % (ready.get('branch'), str(ready.get('sha') or '')[:8])
            out.append({'id': r.get('id'), 'status': st, 'title': str(r.get('title') or '')[:90],
                        'lane': r.get('lane'), 'until': claim.get('until'), 'ready': line,
                        'updated_at': r.get('updated_at')})
    return out


def git(args, cwd=ROOT, timeout=60):
    return subprocess.run(['git'] + args, cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace',
                          timeout=timeout, creationflags=NO_WINDOW).stdout


def worktrees(porcelain, merged=()):
    """[{path, branch, head, owner, merged}] from `git worktree list --porcelain`; merged = branch names on master"""
    out, cur = [], {}
    for line in (porcelain or '').splitlines() + ['']:
        if not line.strip():
            if cur.get('path'):
                out.append(cur)
            cur = {}
            continue
        k, _, v = line.partition(' ')
        if k == 'worktree':
            cur = {'path': v.replace('\\', '/'), 'branch': None, 'head': '', 'locked': False, 'prunable': False}
        elif k == 'HEAD':
            cur['head'] = v[:8]
        elif k == 'branch':
            cur['branch'] = v.replace('refs/heads/', '')
        elif k == 'locked':
            cur['locked'] = True
        elif k == 'prunable':    # AUDIT-FIX(t_26120912503596c3c6) 15: folder/gitdir gone - say so, never read as live
            cur['prunable'] = True
    for w in out:
        pre = (w['branch'] or '').split('/')[0] if '/' in (w['branch'] or '') else None
        w['owner'] = pre or agent_of_path('/' + w['path']) or LEAD
        w['merged'] = bool(w['branch']) and w['branch'] in merged
    return out


def dirty_of(porcelain, wt, now, mtime=os.path.getmtime):
    """{'n': files, 'age_h': hours since the newest of them changed} from `git status --porcelain` of one worktree (pure but
    for mtime). UNFINISHED-WT (engine retro 12-05, row t_261205000352a37c03): wt_sc's branch had merged, so this list
    called it 'remove when clean', yet it held 105 lines of finished lead_mastery fixes with tests, uncommitted for 17 h
    (12-04 06:44Z to 12-05 00:07Z; landed as LM-AUDITFIX-7). A merged worktree with changes is unfinished work, not junk."""
    n, newest, seen = 0, 0.0, False
    for line in (porcelain or '').splitlines():
        if len(line) < 4 or not line[3:].strip():      # AUDIT-FIX(t_2612062012320d4314) 16: a blank line is no change
            continue
        n += 1
        rel = line[3:].split(' -> ')[-1].strip().strip('"')
        try:
            newest = max(newest, float(mtime(os.path.join(wt, rel))))
            seen = True
        except (OSError, ValueError, TypeError):
            pass
    # AUDIT-FIX(t_2612062012320d4314) 4: a zero mtime (the unix epoch) is a real timestamp, not "missing";
    # CODEX-VERIFY(db18c2c55): but no mtime read at all (every file gone) leaves age_h None, not hours since 1970.
    return {'n': n, 'age_h': round((now - newest) / 3600.0, 1) if seen else None}


def last_results(jobs, path=HISTORY, tail_bytes=4_000_000):
    """{job: last result} from the runner's history tail"""
    want = {j.get('name') for j in jobs}
    out = {}
    try:
        with open(path, 'rb') as fh:
            fh.seek(0, 2)
            fh.seek(max(0, fh.tell() - tail_bytes))
            lines = fh.read().decode('utf-8', 'replace').splitlines()
    except OSError:
        return out
    for line in lines:
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get('job') in want:
            out[d['job']] = d.get('result')
    return out


# ----------------------------------------------------------------------------------------------------------- whoami
def _epoch(s):
    """an ISO-ish timestamp as unix seconds, or None; accepts a trailing Z or a numeric UTC offset
    (AUDIT-FIX(t_2612062012320d4314) 5: the late check compared raw strings, which mis-orders offsets;
    CODEX-VERIFY(b2db6f6d8): a date-only or minute-precision value parses as its day's/minute's start,
    never silently None)"""
    import calendar
    t = str(s or '').strip()
    if not t:
        return None
    if t.endswith('Z'):
        t = t[:-1] + '+00:00'
    if len(t) > 10 and t[10] == ' ':    # AUDIT-FIX(t_26120912503596c3c6) 2: str(aware datetime) uses a space - never truncate to midnight
        t = t[:10] + 'T' + t[11:]
    base = None
    for fmt, cut in (('%Y-%m-%dT%H:%M:%S', 19), ('%Y-%m-%dT%H:%M', 16), ('%Y-%m-%d', 10)):
        try:
            base = time.strptime(t[:cut], fmt)
            break
        except ValueError:
            continue
    if base is None:
        return None
    off = 0
    m = re.search(r'([+-])(\d{2}):?(\d{2})$', t)
    if m:
        off = (int(m.group(2)) * 3600 + int(m.group(3)) * 60) * (-1 if m.group(1) == '-' else 1)
    frac = re.search(r'\d{2}:\d{2}:\d{2}\.(\d+)', t)      # CODEX-VERIFY(233d20518): '.5' before the offset counts, not truncated
    extra = int(frac.group(1)) / 10 ** len(frac.group(1)) if frac else 0
    return calendar.timegm(base) - off + extra


def self_name(procs, sess, me=None):
    """CC_SELF; else the lead whose project folder this session works in; else the agent of the Claude session above
    this process (its DM waiter lock); else the lead whose config folder runs it. MINE-FIX (site, 11-18 23:1xZ): the app
    runs site's session under ~/.claude-engine too, so the config folder alone named site 'engine'."""
    if os.environ.get('CC_SELF'):
        return os.environ['CC_SELF']
    try:    # AUDIT-FIX(t_26120912503596c3c6) 10: a deleted cwd raises here - fall through to the session lookup, never crash startup
        cwd = os.getcwd()
    except OSError:
        cwd = ''
    proj = (os.environ.get('CLAUDE_PROJECT_DIR') or cwd).replace('\\', '/').lower()
    for folder, agent in PROJECT_AGENT:
        if folder in proj:
            return agent
    by = {p['pid']: p for p in procs}
    q, seen = by.get(me or os.getpid()), set()
    while q and q['pid'] not in seen:
        seen.add(q['pid'])
        if q['pid'] in sess:
            return sess[q['pid']]
        q = by.get(q['ppid'])
    m = re.search(r'\.claude-(engine|site)\b', os.environ.get('CLAUDE_CONFIG_DIR') or '')
    return m.group(1) if m else None


# a lead's own project folder (site: Desktop/Bull4Life platform; engine: Desktop/bull4life_engine_v9 and its worktrees)
PROJECT_AGENT = (('desktop/bull4life platform', 'site'), ('desktop/bull4life_engine_v9', 'engine'))


# MINE-NEWEST-NOTES (t_261206171551c47a1f, site 12-06; measured: engine_helper sat 4 h on R2.G with two Suite-lander FIX notes
# it never saw after its compaction, and AGENT-PULSE re-offered the row for silence): each row's newest note NOT written by the
# seat, NEW when it is newer than the seat's own newest note, ACT when that NEW note is a FIX / REFUSED / RED / AUDIT-FIX / STOP /
# ALARM. A lander's own line ("FIX <branch> <sha>: ..", "LANDED <branch> <sha> ..") is foreign even when the lander posts under
# the seat's name (the engine lander writes as engine).
ACT_RX = re.compile(r'\b(FIX|REFUSED|RED|AUDIT-FIX|MASTER-RED|STOP|ALARM)\b')
ACT_HEAD = 60                      # the keyword counts only near the start: a note that mentions a fix deep inside is no FIX
LANDER_RX = re.compile(r'^\s*(FIX|LANDED)\s+\S+\s+[0-9a-f]{7,40}\b')
NOTE_CHARS = 160
NOTES_BUDGET_S = 20                # the whole read of the rows' notes; past it the rest are counted, never waited for
# CAP-LOOSEN 12-10 (the admin: stop capping yourself; audit t_261210083304f3b1de): past NOTES_MAX_ROWS the listing says
# '+N more (--all)' and --all reads every recent row's notes; never a silent cut.
NOTES_MAX_ROWS = 40


def _stamp(s):
    """a note timestamp as an order key: its real time when it parses (a trailing Z or a UTC offset), else its text
    (AUDIT-FIX(t_2612062012320d4314) 20: '09:00-05:00' is 14:00Z but sorts before '10:00Z' as text)"""
    e = _epoch(s)
    # AUDIT-FIX(t_26120912503596c3c6) 6/7/13: equal instants in different offsets tie - the text must
    # never break the tie (only an unparseable stamp still orders by its text).
    return (e is not None, e or 0, '' if e is not None else str(s or ''))


def newest_foreign(events, agent):
    """-> {'at', 'by', 'text', 'new', 'act'} of the newest note on a row that the agent did not write, or None when every note
    is its own. new: newer than the agent's own newest note (or it wrote none); act: a FIX/REFUSED/RED/.. line newer than the
    seat's own - the NEWEST such line, which need not be the newest foreign note: a later question must not hide an earlier FIX
    (FIX mine newest_foreign, capella's review of 3de464b7 finding 1). When the newest foreign note is no act line, the
    returned at/by/text are the newest ACT one, so the field is 'at' of a note the seat must act on."""
    notes = []
    for e in events or []:
        d = e.get('data') if isinstance(e.get('data'), dict) else {}
        n = d.get('note')
        if isinstance(n, str) and n.strip():
            notes.append((str(e.get('at') or ''), str(e.get('by') or ''), n.strip()))
    foreign = [x for x in notes if x[1] != agent or LANDER_RX.match(x[2])]
    if not foreign:
        return None
    # AUDIT-FIX(t_2612062012320d4314) + FIX mine newest_foreign (capella, master): keep master's ACT
    # selection (the newest ACT line need not be the newest foreign note), ordered by _stamp so mixed
    # UTC offsets compare by instant, not by text.
    own_at = max((x[0] for x in notes if x[1] == agent and not LANDER_RX.match(x[2])), key=_stamp, default=None)

    def one(x):
        flat = ' / '.join(ln.strip() for ln in x[2].splitlines() if ln.strip())
        # AUDIT-FIX(t_26120912503596c3c6) 16: no own note at all (None, not '') makes any foreign note new,
        # even one carrying no stamp - the docstring's rule.
        new = own_at is None or _stamp(x[0]) > _stamp(own_at)
        return {'at': x[0], 'by': x[1], 'text': flat[:NOTE_CHARS], 'new': new,
                'act': bool(new and ACT_RX.search(flat[:ACT_HEAD]))}

    got = [one(x) for x in foreign]
    acts = [g for g in got if g['act']]
    return max(acts or got, key=lambda g: _stamp(g['at']))


def _recent(stamp, now=None, hours=NOTES_RECENT_H):
    """True when an ISO stamp is within `hours` of now, or is absent or unreadable (then the row is read, never skipped).
    AUDIT-FIX +3 (_recent T3/T24): the instant comes from _epoch, so a zone-bearing stamp keeps its offset (the old
    [:19] truncation read 12:00-05:00 as 12:00 UTC, five hours early) and a DST-date stamp is not shifted an hour by
    mktime-local minus standard time.timezone."""
    t = _epoch(stamp)
    if t is None:
        return True
    return (time.time() if now is None else now) - t <= hours * 3600


def row_notes(rows, agent, hub, budget_s=NOTES_BUDGET_S, max_rows=NOTES_MAX_ROWS, now=None, recent_h=NOTES_RECENT_H):
    """r['foreign'] = newest_foreign(..) for each row, read 8 at a time inside budget_s; -> how many rows were NOT read (past the
    cap, past the budget, or a read that failed), so the listing says so instead of reading as 'nothing new'."""
    from concurrent.futures import ThreadPoolExecutor, wait
    ids = [r for r in rows if r.get('id') and _recent(r.get('updated_at'), now, recent_h)]   # MINE-FAST: old rows have no new note
    todo = ids if max_rows is None else ids[:max_rows]          # None (--all, CAP-LOOSEN 12-10): every recent row
    unread = len(ids) - len(todo)
    if not todo:
        return unread

    def one(r):
        got = hub.call('/api/v2/tasks/' + str(r['id']), tries=1, timeout=5, deadline=8)
        task = got.get('task') if isinstance(got, dict) else None
        # AUDIT-FIX(t_26120912503596c3c6) 17: events missing or None is a partial answer (a failed read,
        # counted unread) - only a real list, [] included, is a successful zero-event read.
        return task.get('events') if isinstance(task, dict) and isinstance(task.get('events'), list) else None   # None: no answer, never zero events

    ex = ThreadPoolExecutor(max_workers=8)
    futs = {ex.submit(one, r): r for r in todo}
    done, pending = wait(futs, timeout=budget_s)
    for f in done:
        try:
            evs = f.result()
            if evs is None:                                  # AUDIT-FIX(t_2612062012320d4314) 21: a failed read is unread
                unread += 1
            else:
                futs[f]['foreign'] = newest_foreign(evs, agent)
        except Exception:                                    # noqa: BLE001 - one unread row is counted, never a crash
            unread += 1
    unread += len(pending)
    ex.shutdown(wait=False, cancel_futures=True)
    return unread


def _hub(agent):
    sys.path.insert(0, os.path.join(HOME, 'B4L_CommandCenter'))
    from cc import Hub
    return Hub(agent)


def _board(agent, hub):
    """(hub, rows, rows_error): the board read, run beside the git and process reads (MINE-FAST)"""
    try:
        return hub, board_rows(agent, hub), None            # no hub given: the snapshot answers first, the hub only on a miss
    except Exception as e:                                                       # noqa: BLE001
        return hub, [], 'board not readable: %s' % str(e)[:120]


def _gitdir(path):
    """the git directory of a worktree: its .git folder, or the one its .git file points at"""
    g = os.path.join(path, '.git')
    if os.path.isdir(g):
        return g
    with open(g, encoding='utf-8') as f:
        first = f.readline().strip()
    d = first[8:].strip() if first.startswith('gitdir:') else ''
    return d if os.path.isabs(d) else os.path.normpath(os.path.join(path, d))


def _tracked_files(path):
    """the worktree's tracked rel paths (git ls-files reads the index only); ValueError when git answers nothing,
    so an unverifiable checkout is read, never waved through as untouched"""
    rels = [ln for ln in git(['ls-files'], cwd=path, timeout=30).splitlines() if ln]
    if not rels:
        raise ValueError('no tracked files listed for %s' % path)
    return rels


def _untracked_files(path):
    """the worktree's non-ignored untracked rel paths (git ls-files --others --exclude-standard)"""
    return [ln for ln in git(['ls-files', '--others', '--exclude-standard'], cwd=path, timeout=30).splitlines() if ln]


def untouched(path, now, hours=DIRTY_RECENT_H, mtime=os.path.getmtime, tracked=None):
    """True when the index, HEAD and every tracked file last changed over `hours` ago (MINE-FAST: git status is not
    re-run there). AUDIT-FIX +1 (untouched T24): an unstaged edit updates neither .git/index nor .git/HEAD, so the
    tracked files are stat-ed too. Unreadable or unverifiable means False: it is read."""
    try:
        gd = _gitdir(path)
        if not all(now - mtime(os.path.join(gd, n)) > hours * 3600 for n in ('index', 'HEAD')):
            return False
        rels = tracked(path) if tracked is not None else _tracked_files(path)
        # AUDIT-FIX(t_26120912503596c3c6) 8: a new non-ignored untracked file is a touch too - stat it as well.
        if tracked is None:
            rels = list(rels) + _untracked_files(path)
        return all(now - mtime(os.path.join(path, rel)) > hours * 3600 for rel in rels)
    except Exception:                                                            # noqa: BLE001 - unreadable means False (read)
        return False


def _dirty_one(w, now):
    if not os.path.isdir(w['path']):
        return {'n': 0, 'age_h': None, 'error': 'missing'}      # AUDIT-FIX +1 (collect, T41): deleted after listing - said, never clean
    if untouched(w['path'], now):
        return {'n': 0, 'age_h': None, 'not_reread': True}
    try:
        return dirty_of(git(['status', '--porcelain'], cwd=w['path'], timeout=30), w['path'], now)
    except Exception as e:                                                     # noqa: BLE001 - a failed status is said, never clean
        return {'n': 0, 'age_h': None, 'error': 'status failed: %s' % type(e).__name__}


def collect(agent=None, everyone=False, hub=None, full=False):
    """MINE-FAST: the five slow reads (the process table, git's merged list, the board, one status per worktree) share
    the clock: they ran one after another for 10-27 s at every session start; run beside each other they cost the longest.
    full (--all, CAP-LOOSEN 12-10): every recent row's notes are read (no NOTES_MAX_ROWS), and every agent's counts and the
    unowned list are added to this agent's own listing."""
    from concurrent.futures import ThreadPoolExecutor
    now = time.time()
    ex = ThreadPoolExecutor(max_workers=12)
    try:
        f_procs = ex.submit(proc_table)
        f_merged = ex.submit(git, ['branch', '--merged', 'origin/master'])
        def board():                                    # the board needs the agent's name: the table names it, then it reads
            who = agent
            if not who:
                p0 = f_procs.result()
                who = self_name(p0, sessions(p0, waiter_locks())) or LEAD
            h, rows, err = _board(who, hub)
            nu = nerr = None
            capped = 0
            if rows and not everyone:                   # MINE-NEWEST-NOTES: starts as soon as the rows exist, beside git
                if not full:                            # CAP-LOOSEN 12-10: the rows past the cap are counted, never silent
                    capped = max(0, len([r for r in rows if r.get('id') and _recent(r.get('updated_at'))]) - NOTES_MAX_ROWS)
                try:
                    if any(_recent(r.get('updated_at')) for r in rows):
                        h = h or _hub(who)
                    nu = row_notes(rows, who, h, max_rows=None if full else NOTES_MAX_ROWS)
                except Exception as e:                  # noqa: BLE001
                    nu, nerr, capped = len(rows), str(e)[:120], 0
            return h, rows, err, nu, nerr, capped
        f_board = ex.submit(board)
        porcelain = git(['worktree', 'list', '--porcelain'])
        wts0 = worktrees(porcelain)
        _live = os.path.normcase(os.path.abspath(wts0[0]['path'] if wts0 else ROOT))   # git lists the main checkout first
        f_dirty = {}

        def start_dirty(who):   # UNFINISHED-WT: one status per worktree of this agent, all at once
            if not everyone:
                for w in wts0:
                    if w['owner'] == who and os.path.normcase(os.path.abspath(w['path'])) != _live:
                        f_dirty[w['path']] = ex.submit(_dirty_one, w, now)
        if agent:               # named: the status reads need no process table, start them now
            start_dirty(agent)
        procs = f_procs.result()
        sess = sessions(procs, waiter_locks())
        if not agent:
            agent = self_name(procs, sess) or LEAD
            start_dirty(agent)
        jobs = load_jobs()
        procs_w = work(procs, sess, jobs, now)
        merged = {x.strip().lstrip('*+ ').strip() for x in f_merged.result().splitlines()}
        wts = worktrees(porcelain, merged)
        res = last_results(jobs)
        d = {'agent': agent, 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now)),
             'sessions': {str(k): v for k, v in sess.items()},
             'procs': [p for p in procs_w if everyone or p['owner'] == agent],
             'jobs': [{'name': j.get('name'), 'last': res.get(j.get('name')), 'enabled': j.get('enabled', True)}
                      for j in jobs if everyone or j.get('owner') == agent],
             'worktrees': [w for w in wts if everyone or w['owner'] == agent]}
        for w in d['worktrees'] if not everyone else []:
            if w['path'] in f_dirty:
                w['dirty'] = f_dirty[w['path']].result()
        hub, d['rows'], err, nu, nerr, capped = f_board.result()
        if err:
            d['rows_error'] = err
        if nu is not None:
            d['notes_unread'] = nu
        if capped:
            d['notes_capped'] = capped                  # of notes_unread: the rows past NOTES_MAX_ROWS (--all reads them)
        if nerr:
            d['notes_error'] = nerr
    finally:
        ex.shutdown(wait=False)
    if everyone or full:
        from collections import Counter
        d['by_owner'] = {'procs': dict(Counter(p['owner'] for p in procs_w)),
                         'worktrees': dict(Counter(w['owner'] for w in wts))}
        d['unowned'] = [p for p in procs_w if p['via'].startswith('UNOWNED')]
    return d


def _hm(s):
    """HH:MM in UTC for an ISO-ish stamp (its offset converted, never sliced and labelled Z);
    the old slice for an unparseable one, '-' for none. AUDIT-FIX(t_26120912503596c3c6) 14."""
    e = _epoch(s)
    if e is not None:
        return time.strftime('%H:%M', time.gmtime(e))
    t = str(s or '')
    return t[11:16] if len(t) >= 16 else (t or '-')


def _more(L, shown, total, what='more'):
    """CAP-LOOSEN 12-10: a cut list says what it left out and how to see it"""
    if total > shown:
        L.append('  +%d %s (--all)' % (total - shown, what))


def text(d, full=False):
    """the listing; full (--all) cuts no list, and every cut list ends with '+N more (--all)' (CAP-LOOSEN 12-10)"""
    cut = (lambda xs, n: list(xs)) if full else (lambda xs, n: list(xs)[:n])
    a = d['agent']
    L = ['MINE: %s at %s (read live; the owner of anything here is %s)' % (a, d['at'], a)]
    P = d['procs']
    L.append('PROCESSES %d' % len(P))
    for p in cut(sorted(P, key=lambda p: -(p['age_min'] or 0)), 15):
        L.append('  %6d %6smin %-22s %s' % (p['pid'], p['age_min'], p['via'][:22], p['cmd'][:120]))
    _more(L, len(cut(P, 15)), len(P))
    R = d['rows']
    free = [r for r in R if r.get('lane') == 'free']
    own = [r for r in R if r.get('lane') != 'free']
    L.append('ROWS %d of my lanes, %d free-lane cards held by my jobs%s'
             % (len(own), len(free), ('  (' + d['rows_error'] + ')') if d.get('rows_error') else ''))
    at = _epoch(d['at'])
    # MINE-NEWEST-NOTES: a row whose newest foreign note is a FIX/REFUSED/RED newer than the seat's own goes FIRST, never cut
    for r in [r for r in R if (r.get('foreign') or {}).get('act')]:
        f = r['foreign']
        L.append('  ACT %s %s: %s %sZ %s' % (r['id'], r['title'][:40], f['by'], _hm(f.get('at')), f['text']))
    capped = d.get('notes_capped') or 0
    if (d.get('notes_unread') or 0) - capped > 0:
        L.append('  (the newest notes of %d row(s) were not read: the time budget or the hub)' % (d['notes_unread'] - capped))
    if capped:
        L.append('  +%d more row(s) whose newest notes were not read, past the %d-row read (--all)' % (capped, NOTES_MAX_ROWS))

    def since(r):
        f = r.get('foreign') or {}
        if f.get('new') and not f.get('act'):
            L.append('      NEW since you: %s %sZ %s' % (f['by'], _hm(f.get('at')), f['text']))
    # AUDIT-FIX(t_26120912503596c3c6) 1/9/18: ready=None is the hub's not-ready value, treated as absent below.
    late = [r for r in own if (r.get('ready') or '').startswith('READY ') and at is not None and _epoch(r['until']) is not None
            and _epoch(r['until']) < at]
    for r in late:
        L.append('  READY NOT LANDED %s %s  [%s]' % (r['id'], r['title'][:60], (r.get('ready') or '')[:50]))
        since(r)
    rest = [r for r in own if r not in late]
    for r in cut(rest, 15):
        L.append('  %s %-8s until %s  %s%s' % (r['id'], r['status'], _hm(r.get('until')) if r.get('until') else '-', r['title'][:70],
                                               ('  [' + (r.get('ready') or '')[:40] + ']') if r.get('ready') else ''))
        since(r)
    _more(L, len(cut(rest, 15)), len(rest), 'more row(s)')
    W = d['worktrees']
    done = [w for w in W if w['merged'] or not w['branch']]
    held = [w for w in done if (w.get('dirty') or {}).get('n')]
    L.append('WORKTREES %d (%d merged or detached: remove when clean)' % (len(W), len(done)))
    if held:
        L.append('  UNFINISHED: %d merged or detached worktree(s) hold uncommitted changes - land them or hand them on, '
                 'never remove them as junk' % len(held))
    for w in cut(W, 12):
        dt = w.get('dirty') or {}
        L.append('  %-60s %s%s%s%s' % (w['path'][-60:], w['branch'] or '(detached ' + w['head'] + ')',
                                     '  merged' if w['merged'] else '',
                                     ('  DIRTY %d file(s), %s h old' % (dt['n'], dt['age_h'])) if dt.get('n') else
                                     (('  (not re-read)' if dt.get('not_reread') else '')),
                                     ('  ERROR %s' % dt['error']) if dt.get('error') else ''))
    _more(L, len(cut(W, 12)), len(W), 'more worktree(s)')
    J = d['jobs']
    red = [j['name'] for j in J if j['last'] not in (None, 'ok') and j['enabled']]
    L.append('JOBS %d (last run not ok: %s%s)' % (len(J), ', '.join(cut(red, 10)) or 'none',
                                                 (' +%d more (--all)' % (len(red) - 10)) if len(red) > len(cut(red, 10)) else ''))
    if 'by_owner' in d:
        L.append('ALL: processes %s; worktrees %s' % (d['by_owner']['procs'], d['by_owner']['worktrees']))
        for p in cut(d['unowned'], 10):
            L.append('  UNOWNED %d %smin %s' % (p['pid'], p['age_min'], p['cmd'][:120]))
        _more(L, len(cut(d['unowned'], 10)), len(d['unowned']), 'more unowned')
    return '\n'.join(L)


# ---------------------------------------------------------------------------------------------------------- selftest
def selftest():
    ok = []

    def check(name, cond):
        ok.append(bool(cond))
        print(('PASS ' if cond else 'FAIL ') + name)

    now = 10_000.0
    P = [
        {'pid': 1, 'ppid': 0, 'name': 'explorer.exe', 'cmd': 'explorer.exe', 'started': 0},
        {'pid': 10, 'ppid': 1, 'name': 'claude.exe', 'cmd': 'claude.exe --output-format stream-json', 'started': 0},
        {'pid': 11, 'ppid': 10, 'name': 'bash.exe', 'cmd': 'bash -c x', 'started': 0},
        {'pid': 12, 'ppid': 11, 'name': 'python.exe', 'cmd': 'python cc.py wake --as zz_lead', 'started': 0},
        {'pid': 13, 'ppid': 11, 'name': 'python.exe', 'cmd': 'python tools/gpu_score_arm.py serve-run', 'started': 0},
        {'pid': 20, 'ppid': 1, 'name': 'claude.exe', 'cmd': 'claude.exe --output-format stream-json', 'started': 0},
        {'pid': 21, 'ppid': 20, 'name': 'python.exe', 'cmd': 'python dm_rewake.py', 'started': 0},
        {'pid': 30, 'ppid': 1, 'name': 'python.exe', 'cmd': 'python -X utf8 -B site_jobs.py', 'started': 0},
        {'pid': 31, 'ppid': 30, 'name': 'python.exe', 'cmd': 'python -X utf8 -B -u tools/gpu_coin_loop.py --once',
         'started': 0},
        {'pid': 32, 'ppid': 31, 'name': 'python.exe', 'cmd': 'python tools/gpu_score_arm.py serve-run --run 1',
         'started': 0},
        {'pid': 40, 'ppid': 999, 'name': 'python.exe', 'cmd': 'python C:/Users/x/Desktop/bull4life_engine_v9/tools/a.py',
         'started': 0},
        {'pid': 50, 'ppid': 999, 'name': 'node.exe', 'cmd': 'node C:/Users/x/B4L_Qwen/zz_seat/workspace/run.js',
         'started': 0},
        {'pid': 60, 'ppid': 1, 'name': 'notepad.exe', 'cmd': 'notepad.exe', 'started': 0},
        {'pid': 70, 'ppid': 30, 'name': 'python.exe', 'cmd': 'python tools/unknown_thing.py', 'started': 0},
        {'pid': 80, 'ppid': 11, 'name': 'python.exe', 'cmd': 'python tools/young.py', 'started': now - 5},
        {'pid': 90, 'ppid': 999, 'name': 'python.exe', 'cmd': 'python C:/B4L/bull4life/tools/fleet_offload.py local-worker'
         ' --run 7', 'started': 0},
        {'pid': 91, 'ppid': 1, 'name': 'powershell.exe', 'cmd': 'powershell -File B4L_CommandCenter/opencode_run.ps1 -Agent'
         ' zz_oc', 'started': 0},
        {'pid': 92, 'ppid': 91, 'name': 'opencode.exe', 'cmd': 'opencode.exe --server http://127.0.0.1:4101 B4L', 'started': 0},
        {'pid': 93, 'ppid': 1, 'name': 'B4L Suite.exe', 'cmd': '"C:/x/B4L Suite App/B4L Suite.exe"', 'started': 0},
        {'pid': 95, 'ppid': 31, 'name': 'chrome.exe', 'cmd': 'chrome.exe https://www.dell.com/support', 'started': 0},
        {'pid': 96, 'ppid': 31, 'name': 'python.exe', 'cmd': 'python chrome-native-host.py chrome-extension://abc/',
         'started': 0},
        {'pid': 94, 'ppid': 999, 'name': 'pythonw.exe', 'cmd': 'pythonw C:/Users/x/B4L_CommandCenter/zzforge_waker.py',
         'started': 0},
    ]
    locks = {'zz_lead': 12, 'zz_site': 21, 'zz_gone': 4242}
    sess = sessions(P, locks)
    check('a waiter lock names its Claude session; a gone pid names none', sess == {10: 'zz_lead', 20: 'zz_site'})
    jobs = [{'name': 'zz_gpu_loop', 'owner': 'zz_forge', 'argv': ['{PY}', '-X', 'utf8', '-u', 'tools/gpu_coin_loop.py',
                                                                  '--once']},
            {'name': 'zz_other', 'owner': 'zz_site', 'argv': ['{PY}', 'tools/other.py']},
            {'name': 'zz_sweep', 'owner': 'zz_lead', 'argv': ['{PY}', 'tools/fleet_offload.py', 'local-sweep']}]
    W = {w['pid']: w for w in work(P, sess, jobs, now)}
    check('a serve under a session is that session agent', W[13]['owner'] == 'zz_lead' and W[13]['via'] == 'session')
    check('a serve under the job runner is the job owner, child of a child too',
          W[31]['owner'] == 'zz_forge' and W[32]['owner'] == 'zz_forge' and W[32]['via'] == 'job zz_gpu_loop')
    check('an orphan running our code is UNOWNED and the lead owns it',
          W[40]['owner'] == LEAD and W[40]['via'].startswith('UNOWNED'))
    check('an orphan in an agent folder is that agent', W[50]['owner'] == 'zz_seat' and W[50]['via'] == 'folder')
    check('a runner child no job names is UNOWNED, the lead owns it', W[70]['owner'] == LEAD)
    check('harness (waiter, rewake), the session itself, wrapper shells and others are left out',
          not ({10, 11, 12, 20, 21, 30, 60} & set(W)))
    check('a process younger than a minute is not listed yet', 80 not in W)
    check('a worker its job started detached is that job owner', W[90]['owner'] == 'zz_lead'
          and W[90]['via'] == 'job zz_sweep (detached)')
    check('an opencode seat is the agent its launcher names', W[92]['owner'] == 'zz_oc' and W[92]['via'] == 'harness')
    check('a waker names its agent', W[94]['owner'] == 'zzforge')
    check('the admin app is never listed', 93 not in W)
    check('a window on the admin screen is never listed, even under a job', not ({95, 96} & set(W)))
    import tempfile
    sid = '2dbce438-0000-4a8e-b5e7-34654aa12345'
    with tempfile.TemporaryDirectory() as h:
        os.makedirs(os.path.join(h, '.claude-engine', 'projects', 'p'))
        open(os.path.join(h, '.claude-engine', 'projects', 'p', sid + '.jsonl'), 'w').close()
        m = CLAUDE_TMP.search('serve-run --out-root C:/Users/x/AppData/Local/Temp/claude/214b6cd4/%s/scratchpad/b' % sid)
        check('a session scratch path names its session, and the transcript folder names the agent',
              m and agent_of_session_id(m.group(1), home=h) == 'engine'
              and agent_of_session_id('00000000-0000-0000-0000-000000000000', home=h) is None)
    saved = {k: os.environ.pop(k, None) for k in ('CC_SELF', 'CLAUDE_CONFIG_DIR', 'CLAUDE_PROJECT_DIR')}
    try:
        os.environ['CLAUDE_PROJECT_DIR'] = 'C:/Users/x/zz_elsewhere'
        check('self: the agent of the session above me', self_name(P, sess, me=13) == 'zz_lead')
        os.environ['CLAUDE_CONFIG_DIR'] = 'C:/Users/x/.claude-engine'
        check('self: the config dir is the last resort', self_name(P, sess, me=999999) == 'engine')
        os.environ['CLAUDE_PROJECT_DIR'] = 'C:/Users/x/Desktop/Bull4Life platform'
        check('self: site in its project under the engine config is site (site 11-18)',
              self_name(P, sess, me=13) == 'site')
        os.environ['CC_SELF'] = 'zz_helper'
        check('self: CC_SELF wins', self_name(P, sess, me=13) == 'zz_helper')
    finally:
        for k, v in saved.items():
            os.environ.pop(k, None)
            if v is not None:
                os.environ[k] = v
    por = ('worktree C:/r\nHEAD aaaaaaaa11\nbranch refs/heads/master\n\n'
           'worktree C:/Users/x/B4L_work/wt_batch\nHEAD bbbbbbbb22\nbranch refs/heads/zz_lead/card-batch\n\n'
           'worktree C:/Users/x/B4L_OpenCode/zz_seat/workspace/wt-a\nHEAD cccccccc33\ndetached\n\n'
           'worktree C:/Users/x/B4L_work/local_study/1/shard_1/x\nHEAD dddddddd44\ndetached\nlocked\n')
    wt = {w['path'].split('/')[-1]: w for w in worktrees(por, merged={'zz_lead/card-batch'})}
    check('worktree: branch prefix first, then the agent folder, then the lead',
          wt['wt_batch']['owner'] == 'zz_lead' and wt['wt-a']['owner'] == 'zz_seat' and wt['x']['owner'] == LEAD)
    check('worktree: merged branch is flagged', wt['wt_batch']['merged'] and not wt['wt-a']['merged'])
    check('job_of: the script must match as a file name, not a substring',
          job_of('python tools/gpu_coin_loop_v2.py', jobs) is None and job_of('python tools/other.py', jobs)['name']
          == 'zz_other')
    check('redact hides a token value', '<value>' in redact('x --token abc123') and 'abc123' not in redact('--token abc'))

    class FakeHub:
        def all_tasks(self, status):
            return {'claimed': [{'id': 't1', 'title': 'a', 'claim': {'by': 'zz_lead', 'until': '2026-11-19T01:00:00Z'},
                                 'ready': {'line': 'READY zz_lead/x 1234abcd'}},
                                {'id': 't2', 'title': 'b', 'claim': {'by': 'zz_site'}, 'assignee': 'zz_lead'}],
                    'blocked': [{'id': 't4', 'title': 'd', 'assignee': 'zz_lead'}],
                    'todo': [{'id': 't3', 'title': 'c', 'assignee': 'zz_lead'}]}.get(status, [])
    rows = board_rows('zz_lead', FakeHub())
    check('rows: claimed by me, and todo assigned to me; a row another agent claimed is theirs',
          [r['id'] for r in rows] == ['t1', 't4', 't3'] and rows[0]['ready'].startswith('READY'))
    # MINE-NEWEST-NOTES: a FIX newer than my own READY is ACT; a row whose newest note is mine has nothing new
    _ev = [{'at': '2026-12-06T09:19:00Z', 'by': 'zz_lead', 'data': {'note': 'READY zz_lead/x 1234abcd'}},
           {'at': '2026-12-06T12:59:00Z', 'by': 'zz_site', 'data': {'note': 'FIX zz_lead/x 1234abcd: red in the batch'}}]
    _f = newest_foreign(_ev, 'zz_lead')
    check('notes: a foreign FIX after my READY is NEW and ACT', bool(_f and _f['new'] and _f['act'] and _f['by'] == 'zz_site'))
    _g = newest_foreign(_ev + [{'at': '2026-12-06T13:10:00Z', 'by': 'zz_lead', 'data': {'note': 'fixed, READY again'}}], 'zz_lead')
    check('notes: my own newer note answers it (not new, not ACT)', bool(_g and not _g['new'] and not _g['act']))
    # MINE-NOW: the newest *NOW*.md's '## NOW' section only, capped; nothing when there is none
    import tempfile as _tf
    hh = _tf.mkdtemp(prefix='mine_now_')
    pd = os.path.join(hh, 'B4L', 'agents', 'zz_lead', 'plans')
    os.makedirs(pd)
    with open(os.path.join(pd, 'ENGINE_NOW_1.md'), 'w', encoding='utf-8') as f:
        f.write('# list\n\n## NOW - read first\nold line\n')
    os.utime(os.path.join(pd, 'ENGINE_NOW_1.md'), (1000, 1000))
    with open(os.path.join(pd, 'ENGINE_NOW_2.md'), 'w', encoding='utf-8') as f:
        f.write('# list\n\n## NOW - read first\n' + ''.join('line %d\n' % i for i in range(40)) + '## DONE\nnot this\n')
    ns = now_section('zz_lead', home=hh)
    check('MINE-NOW: the newest NOW file\'s NOW section, capped at NOW_LINES with a pointer, never the next section',
          ns.startswith('## NOW') and 'line 0' in ns and 'old line' not in ns and 'not this' not in ns
          and len(ns.splitlines()) == NOW_LINES + 1 and 'ENGINE_NOW_2.md' in ns.splitlines()[-1])
    check('MINE-NOW: an agent with no NOW file prints nothing', now_section('nobody', home=hh) == '' and now_section('', home=hh) == '')
    _vr = {'at': '2026-11-21T22:50:48Z', 'meters': [{'name': 'ships', 'state': 'RED', 'why': 'the last ship 148.7 h ago'},
                                                    {'name': 'gpu_duty', 'state': 'GREEN', 'why': 'at the cap'}]}
    _vl = vitals_line(_vr, now=1795301448 + 600)
    check('VITALS: the summary names each red meter and the reading\'s age, never a green one',
          'RED ships: the last ship 148.7 h ago' in _vl and 'gpu_duty' not in _vl and '(10 min old)' in _vl
          and 'no reading on record' in vitals_line({})
          and 'unknown age' in vitals_line({'meters': []}, now=1795301448)
          and '-1 min old' not in vitals_line({'at': 'x'}, now=1795301448))
    print('SELFTEST %d/%d' % (sum(ok), len(ok)))
    return all(ok)


# CAP-LOOSEN 12-10 (the admin: stop capping yourself; audit t_261210083304f3b1de): a NOW section past NOW_LINES ends with '+N more line(s)
# (--all)' and the file's name; --all prints it whole.
NOW_LINES = 30


def vitals_line(reading=None, now=None):
    """VITALS (SuperLeader phase 1, engine 11-21): the newest recorded vitals reading's reds, one line each, and its age -
    so a reset starts with the eyes open (the admin saw the phones idle twice before engine did on 11-21)"""
    import calendar
    if reading is None:
        try:
            here = os.path.dirname(os.path.abspath(__file__))
            if here not in sys.path:
                sys.path.insert(0, here)
            import vitals as V
            reading = V.last_reading()
        except Exception:                                   # noqa: BLE001 - the summary never fails on the eyes
            reading = None
    if not reading:
        return 'VITALS: no reading on record - run python -X utf8 -B tools/vitals.py --record'
    now = time.time() if now is None else now
    try:
        age = (now - calendar.timegm(time.strptime(str(reading.get('at')), '%Y-%m-%dT%H:%M:%SZ'))) / 60.0
    except ValueError:                                        # AUDIT-FIX +1 (T48): no/unparseable 'at' is an unknown age, never -1 min
        age = None
    reds = [m for m in reading.get('meters') or [] if m.get('state') == 'RED']
    age_txt = 'unknown age' if age is None else '%.0f min old' % age
    L = ['VITALS %s (%s): %d red%s' % (reading.get('at'), age_txt, len(reds), '' if reds else ' - every meter green or amber')]
    L += ['  RED %s: %s' % (m.get('name'), str(m.get('why'))[:150]) for m in reds]
    return '\n'.join(L)


def now_section(agent, home=None, full=False):
    """MINE-NOW (engine 11-21, SuperLeader part 4: one plan read first after any reset). The '## NOW' section of the
    newest *NOW*.md in ~/B4L/agents/<agent>/plans/, at most NOW_LINES lines; '' when there is none. Measured: by 11-21
    engine's state was spread over six plan files, and after a compaction the next step was read from memory - the
    admin's class 9 (plans lost across a reset). The SessionStart hook runs this file, so the NOW section is printed on
    every start, resume and compaction."""
    import glob
    d = os.path.join(home or os.path.expanduser('~'), 'B4L', 'agents', agent or '', 'plans')
    # AUDIT-FIX(t_2612031528196f22e0 follow-up): a *NOW*.md that vanishes between the glob and the sort (or a dangling
    # symlink) made os.path.getmtime raise an uncaught OSError inside sorted() - the same race the open() below already
    # answers with ''. Stat each hit under its own try: a dead path drops out, the survivors still sort by mtime.
    hits = []
    for f in glob.glob(os.path.join(d, '*NOW*.md')):
        try:
            hits.append((os.path.getmtime(f), f))
        except OSError:
            continue
    files = [f for _, f in sorted(hits)]
    if not agent or not files:
        return ''
    # AUDIT-FIX(t_26120912503596c3c6) +1: the newest file vanishing between the stat loop and open()
    # falls back to the next-newest surviving file, never '' while a survivor still has a NOW section.
    lines, chosen = None, None
    for f in reversed(files):
        try:
            lines = open(f, encoding='utf-8', errors='replace').read().splitlines()
            chosen = f
            break
        except OSError:
            continue
    if lines is None:
        return ''
    out, on = [], False
    for ln in lines:
        if ln.startswith('## '):
            if on:
                break
            on = ln.startswith('## NOW')
        if on:
            out.append(ln)
    if not out:
        return ''
    if full or len(out) <= NOW_LINES:                     # CAP-LOOSEN 12-10: --all prints the whole section
        return '\n'.join(out)
    return '\n'.join(out[:NOW_LINES] + ['  +%d more line(s) (--all): %s' % (len(out) - NOW_LINES, os.path.basename(chosen))])


MEMORY_NOTES = 3
MEMORY_SECONDS = 8


def _score(h):
    try:
        return float(h.get('score') or 0)
    except (TypeError, ValueError):
        return 0.0


def memory_section(agent, rows, run=None):
    """MINE-MEMORY (engine_helper2 11-29, row t_261129142536c50942, from the study memory-health fact 'start the next session
    with a short index of what matters and pull details only as needed', claude-mem). Measured 11-29: forge made 297 claims in
    7 d and never asked the vault a question itself (its 15 logged reads were the claim push); a reset is when a seat knows
    least, so the SessionStart hook this file runs now prints the vault's best notes for the seat's open rows: path and first
    line, never more than MEMORY_NOTES. EVERY open row asks on its own title and each row's top MEMORY_NOTES notes compete by
    score, so a seat's ninth row and a row with three good notes are heard (CODEX-VERIFY on bfd8b5f0 and 66290491: the first
    version asked on three titles, the second on eight and kept one note each); a row whose answer is broken is skipped, the
    next row still asks. MEMORY_SECONDS bounds the whole summary, never a row count. Logged as a push (via=push), so memory_use
    still counts only a seat's own asking. '' when the seat holds no row, the vault does not answer in time or nothing
    matches: the summary never waits on memory."""
    tags = re.compile(r'^\s*(\[[^\]]*\]\s*)+')
    qs = [tags.sub('', str(r.get('title') or '')).strip() for r in rows if r.get('lane') != 'free']
    qs = [q for q in qs if q]
    if not agent or not qs:
        return ''
    vault = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vault.py')
    end = time.time() + MEMORY_SECONDS
    best = {}
    for q in qs:
        left = end - time.time()
        if left <= 0.5:
            break
        argv = [sys.executable, '-X', 'utf8', '-B', vault, 'recall', q, '--k', str(MEMORY_NOTES), '--as', agent, '--via', 'push', '--json']
        try:
            r = (run or subprocess.run)(argv, capture_output=True, text=True, encoding='utf-8', timeout=left)
        except subprocess.TimeoutExpired:                   # the clock is spent: the rest of the rows go unasked
            break
        except Exception:                                   # noqa: BLE001 - a vault that fails to start shows nothing for this row
            continue
        try:
            res = json.loads(r.stdout) if r.returncode == 0 else []
        except ValueError:                                  # one row's broken answer never silences the next row
            continue
        for h in res if isinstance(res, list) else []:
            if isinstance(h, dict) and h.get('path') and (h['path'] not in best or _score(h) > _score(best[h['path']])):
                best[h['path']] = h
    out = []
    for h in sorted(best.values(), key=lambda h: -_score(h))[:MEMORY_NOTES]:
        lines = [str(x).strip() for x in h.get('lines') or [] if str(x).strip()]
        out.append('  %s  %s' % (h.get('path'), (lines[0] if lines else '')[:140]))
    if not out:
        return ''
    return 'MEMORY (the vault on your open rows; python tools/vault.py recall "<question>" --as %s for more):\n%s' % (agent, '\n'.join(out))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--as', dest='agent')
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return 0 if selftest() else 1
    d = collect(a.agent, full=a.all)                   # CAP-LOOSEN 12-10: --all = this agent's listing uncut + every agent's counts
    print(json.dumps(d, indent=1) if a.json else text(d, full=a.all))
    if not a.json:
        ns = now_section(d.get('agent') if isinstance(d, dict) else a.agent, full=a.all)    # MINE-NOW
        if ns:
            print(ns)
        mem = memory_section(d.get('agent') if isinstance(d, dict) else a.agent, d.get('rows') or [] if isinstance(d, dict) else [])
        if mem:                                                                 # MINE-MEMORY: the short index at a reset
            print(mem)
        if (d.get('agent') if isinstance(d, dict) else a.agent) == 'engine':
            print(vitals_line())                                                # VITALS: the SuperLeader's eyes
    # no waiter line: DM-PUSH (11-14) wakes every harness's helpers itself, so "arm a DM waiter" is advice agents lose turns on
    return 0


if __name__ == '__main__':
    sys.exit(main())
