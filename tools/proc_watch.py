#!/usr/bin/env python3
"""proc_watch.py - find the laptop processes that burn the machine for every agent, and stop them (engine, 11-07).

Why (11-07): nous1 left `python -c "while True: ... open('.../scratch/io.txt','w').write(...)"` running for 764 minutes,
and Hermes git-tool searches (`grep -rln ... C:/Users/xxxxx`, `find C:/Users/xxxxx -name *.json`, about 40 MB/s each) ran
78-85 minutes with their parents gone. Every Python import on the laptop stalled 20-90 s, card_supply's steps timed out, and
the fleet stood at 0 of 72 seats working from 11:09Z to 16:30Z. No panel, no doctor and no lead saw it: nothing looked at the
laptop's own processes. The admin: "you let an agent burn for no reason and slow down the machine ... without even be able to
fix it or to be awere it is sick agent".

Rules (each match names its owner agent, read from its own or its parents' command lines):
  SEARCH  a recursive grep/find/rg/fd whose root is a whole tree (the home folder, AppData, ~/B4L, a drive) and that ran
          SEARCH_MIN minutes or more; or any recursive search that ran SEARCH_MAX minutes (no search needs that long)  -> stop
  LOOP    inline code (python -c, node -e, powershell -Command) with an endless loop that ran LOOP_MIN minutes or more    -> stop
  IO      a process that read or wrote IO_MB MB/s or more over the sample and is not a known heavy reader                    -> report
  CPU     a process that used CPU_CORES cores or more over the sample and is not a known heavy reader                       -> report
A stop is by PID (never by name), only with --apply, and writes one line to ~/B4L/agents/engine/proc_watch.jsonl. With --dm
each stopped process's owner gets one DM saying what was stopped and why.

    python tools/proc_watch.py              # the report; stops nothing
    python tools/proc_watch.py --apply [--dm]
    python tools/proc_watch.py --json
    python tools/proc_watch.py --selftest
"""
import json
import os
import re
import subprocess
import sys
import time

HOME_DIR = os.path.expanduser('~')
LOG = os.path.join(HOME_DIR, 'B4L', 'agents', 'engine', 'proc_watch.jsonl')
CC = os.path.join(HOME_DIR, 'B4L_CommandCenter', 'cc.py')
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}

SEARCH_MIN = 3        # a whole-tree search this old is stopped (site's and engine's own searches end in seconds). 11-07 18:1xZ:
                      # 10 let `find / -name python.exe` run 40 min (the cycle came late); a whole-tree walk never needs 3
SEARCH_MAX = 30       # any recursive search this old is stopped
LOOP_MIN = 60         # an endless inline loop this old is stopped (a load test gets `timeout`, never forever)
IO_MB = 20.0          # MB/s over the sample that is reported
CPU_CORES = 2.0       # cores over the sample that is reported
SAMPLE_S = 3.0

SEARCHERS = {'grep.exe', 'grep', 'egrep', 'find.exe', 'find', 'rg.exe', 'rg', 'fd.exe', 'fd', 'findstr.exe'}
# known heavy readers: the OS, the virus scanner, the indexer, the browsers and editors; reported never, stopped never
HEAVY_OK = {'system', 'registry', 'msmpeng.exe', 'mpdefendercoreservice.exe', 'searchindexer.exe', 'searchprotocolhost.exe',
            'svchost.exe', 'wmiprvse.exe', 'msedge.exe', 'chrome.exe', 'code.exe', 'claude.exe', 'explorer.exe', 'dwm.exe',
            'memory compression', 'memcompression', 'onedrive.exe', 'tiworker.exe', 'trustedinstaller.exe', 'msiexec.exe',
            'idle', 'system idle process',
            # 11-08 (burn review): OS/vendor services no agent starts (cowork-svc = the Claude desktop app's VM service)
            'cowork-svc.exe', 'crossdeviceservice.exe', 'backgroundtaskhost.exe', 'dell.techhub.datamanager.subagent.exe'}
RECURSE_RE = re.compile(r'(?:^|\s)-(?:[a-zA-Z]*[rR][a-zA-Z]*|-recursive)\b')
LOOP_RE = re.compile(r'while\s*\(?\s*(?:True|1|true)\s*\)?\s*[:{]|for\s*\(\s*;\s*;\s*\)|while\s*\$true', re.I)
INLINE_RE = re.compile(r'(?:python[0-9.]*(?:\.exe)?|pythonw(?:\.exe)?)"?\s+(?:-\S+\s+)*-c\s|node(?:\.exe)?"?\s+-e\s|'
                       r'powershell(?:\.exe)?"?\s+.*-(?:Command|c)\s', re.I)
OWNER_RES = [re.compile(r'hermes[\\/]+profiles[\\/]+([A-Za-z0-9_]+)', re.I),
             re.compile(r'B4L[\\/]+agents[\\/]+([A-Za-z0-9_]+)', re.I),
             re.compile(r'--as\s+([A-Za-z0-9_]+)'),
             re.compile(r'--profile\s+([A-Za-z0-9_]+)')]


def norm(p):
    return p.replace('\\', '/').rstrip('/').lower()


def whole_roots():
    """the roots a search must never walk whole: the home folder, AppData and its Local/Roaming, ~/B4L, every drive"""
    h = norm(HOME_DIR)
    roots = {h, h + '/appdata', h + '/appdata/local', h + '/appdata/roaming', h + '/b4l', '~', '$home', '/', 'c:', 'c:/',
             '/c', '/c/users', 'c:/users', h.replace('c:/', '/c/'), h.replace('c:/', '/c/') + '/appdata',
             h.replace('c:/', '/c/') + '/appdata/local', h.replace('c:/', '/c/') + '/b4l'}
    return roots


def search_roots(cmd):
    """the path arguments of a search command line (quoted or not)"""
    args = re.findall(r'"([^"]+)"|\'([^\']+)\'|(\S+)', cmd)
    out = []
    for a in args[1:]:
        s = next(x for x in a if x)
        if re.match(r'^(?:[A-Za-z]:[\\/]|/|~|\$HOME)', s) or re.match(r'^[A-Za-z]:$', s):
            out.append(norm(s) or '/')
    return out


# 11-08: a work folder names its agent too (engine's checkout, a worktree ~/B4L_work/<agent>_..., atlas's ~/B4L_Qwen/atlas):
# a process started from there named no agent in its command line, so a heavy node in engine's worktree read owner '?'
FOLDER_RES = [(re.compile(r'bull4life_engine_v9', re.I), 'engine'),
              (re.compile(r'B4L_Qwen[\\/]+([A-Za-z0-9_]+)', re.I), None),
              (re.compile(r'B4L_work[\\/]+([A-Za-z]+[0-9]*)', re.I), None)]
FOLDER_ALIAS = {'land': 'site2', 'siteb': 'site'}     # land_suite is site2's lander; siteb is site's web tree
JOBS = os.path.join(HOME_DIR, 'B4L', 'jobs', 'jobs.json')


def job_owners(path=JOBS):
    """{script file name: owner} of the jobs runner's jobs (a job's process names only its script, run from
    ~/B4L_CommandCenter); {} when the file cannot be read"""
    try:
        d = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    out = {}
    for j in d.get('jobs') or [] if isinstance(d, dict) else d:
        if not isinstance(j, dict) or not j.get('owner'):
            continue
        for a in j.get('argv') or []:
            if re.search(r'\.(py|mjs|js|sh|ps1)$', str(a)):
                out.setdefault(os.path.basename(str(a)).lower(), j['owner'])
    return out


def owner_why(chain, cwds=(), jobs=None):
    """(the agent a process belongs to, how it was found): the first owner pattern in its own or its parents' command
    lines, else the owner of the jobs-runner job whose script it runs (jobs: {script: owner}, job_owners()), else the
    first work folder named in them or in the process's (or its parent's) working folder; ('?', '') when none.
    `how` names the rule and the line it read (11-08: site was named for a hermes find.exe and the log could not say why)"""
    def said(kind, i, text):
        return '%s in %s: %s' % (kind, 'cwd' if i >= len(chain) else ('cmd' if i == 0 else 'parent %d' % i), (text or '')[:160])
    for i, cmd in enumerate(chain):
        for rx in OWNER_RES:
            m = rx.search(cmd or '')
            if m and m.group(1).lower() not in ('default', 'engine_tmp'):
                return m.group(1), said('pattern', i, cmd)
    for i, cmd in enumerate(chain):
        for w in re.findall(r'[^\s"\'\\/]+\.(?:py|mjs|js|sh|ps1)\b', cmd or ''):
            if (jobs or {}).get(w.lower()):
                return jobs[w.lower()], said('job %s' % w, i, cmd)
    for i, text in enumerate(list(chain) + list(cwds)):
        for rx in OWNER_RES[:2]:
            m = rx.search(text or '')
            if m and m.group(1).lower() not in ('default', 'engine_tmp'):
                return m.group(1), said('pattern', i, text)
        for rx, name in FOLDER_RES:
            m = rx.search(text or '')
            if m:
                got = name or m.group(1)
                return FOLDER_ALIAS.get(got.lower(), got), said('folder', i, text)
    return '?', ''


def owner_of(chain, cwds=(), jobs=None):
    return owner_why(chain, cwds, jobs)[0]


def cwds_of(pid, ppid=None):
    """the working folders of a process and its parent ([] when not readable)"""
    import psutil
    out = []
    for p in (pid, ppid):
        try:
            if p:
                out.append(psutil.Process(p).cwd())
        except Exception:                                   # noqa: BLE001 (gone, or not ours to read)
            pass
    return out


def judge(p, roots=None):
    """one process record -> (verdict, rule, why). p: name, cmd, age_min, io_mb, cores, chain (its parents' cmd lines).
    verdict 'stop', 'report' or ''."""
    roots = whole_roots() if roots is None else roots
    name = (p.get('name') or '').lower()
    cmd = p.get('cmd') or ''
    age = float(p.get('age_min') or 0)
    base = os.path.basename(name)
    if base in SEARCHERS and base not in ('findstr.exe',) or (base == 'findstr.exe' and '/s' in cmd.lower()):
        recursive = bool(RECURSE_RE.search(cmd)) or base.startswith(('find', 'fd', 'rg'))
        if recursive:
            whole = [r for r in search_roots(cmd) if r in roots]
            if whole and age >= SEARCH_MIN:
                return 'stop', 'SEARCH', 'a search over %s for %d min' % (whole[0], age)
            if age >= SEARCH_MAX:
                return 'stop', 'SEARCH', 'a recursive search running %d min' % age
    if INLINE_RE.search(cmd) and LOOP_RE.search(cmd) and age >= LOOP_MIN:
        return 'stop', 'LOOP', 'an endless inline loop running %d min' % age
    if base in HEAVY_OK:
        return '', '', ''
    if float(p.get('io_mb') or 0) >= IO_MB:
        return 'report', 'IO', '%.0f MB/s of disk' % p['io_mb']
    if float(p.get('cores') or 0) >= CPU_CORES:
        return 'report', 'CPU', '%.1f cores' % p['cores']
    return '', '', ''


def gather(sample_s=SAMPLE_S):
    """every process as a record, with its disk MB/s and cores over sample_s"""
    import psutil
    procs, first = {}, {}
    for p in psutil.process_iter(['pid', 'ppid', 'name', 'create_time']):
        try:
            io = p.io_counters()
            first[p.pid] = (io.read_bytes + io.write_bytes, sum(p.cpu_times()[:2]))
        except Exception:                                   # noqa: BLE001 (gone, or not ours to read)
            first[p.pid] = None
        procs[p.pid] = p
    time.sleep(sample_s)
    now = time.time()
    cmds = {}

    def cmd_of(pid):
        if pid not in cmds:
            try:
                cmds[pid] = ' '.join(psutil.Process(pid).cmdline())
            except Exception:                               # noqa: BLE001
                cmds[pid] = ''
        return cmds[pid]
    out = []
    for pid, p in procs.items():
        try:
            rec = {'pid': pid, 'ppid': p.info['ppid'], 'name': p.info['name'] or '',
                   'age_min': (now - (p.info['create_time'] or now)) / 60}
            f = first.get(pid)
            if f:
                io = p.io_counters()
                rec['io_mb'] = (io.read_bytes + io.write_bytes - f[0]) / 1e6 / sample_s
                rec['cores'] = (sum(p.cpu_times()[:2]) - f[1]) / sample_s
        except Exception:                                   # noqa: BLE001
            continue
        out.append(rec)
    for rec in out:                     # the command line is read only for the processes a rule can match (it is slow)
        base = rec['name'].lower()
        if base in SEARCHERS or base.startswith(('python', 'node', 'powershell', 'pwsh')) or \
                rec.get('io_mb', 0) >= IO_MB or rec.get('cores', 0) >= CPU_CORES:
            rec['cmd'] = cmd_of(rec['pid'])
            chain, pp = [rec['cmd']], rec['ppid']
            for _ in range(6):
                if not pp or pp not in procs:
                    break
                chain.append(cmd_of(pp))
                pp = procs[pp].info['ppid']
            rec['chain'] = chain
    return out


def stop(pid):
    import psutil
    try:
        psutil.Process(pid).kill()
        return 'stopped'
    except Exception as e:                                  # noqa: BLE001
        return 'not stopped: %s' % str(e)[:80]


def dm(owner, text):
    if owner == '?' or not os.path.exists(CC):
        return 'no dm (owner %s)' % owner
    f = os.path.join(HOME_DIR, 'B4L', 'agents', 'engine', 'tmp', 'dm_proc_watch_%s.txt' % owner)
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, 'w', encoding='utf-8').write(text)
    try:
        r = subprocess.run([sys.executable, '-X', 'utf8', CC, 'say', '--as', 'engine', '--file', f, '--to', owner],
                           capture_output=True, text=True, timeout=90, **NOWIN)
        return ((r.stdout or '') + (r.stderr or '')).strip().splitlines()[-1:] or ['dm sent']
    except Exception as e:                                  # noqa: BLE001
        return 'dm failed: %s' % str(e)[:80]
    finally:
        try:
            os.remove(f)
        except OSError:
            pass


def run(apply=False, send_dm=False, records=None):
    t0 = time.time()
    recs = gather() if records is None else records
    found, jobs = [], None
    for r in recs:
        verdict, rule, why = judge(r)
        if not verdict:
            continue
        cwds = r.get('cwds') if records is not None else cwds_of(r.get('pid'), r.get('ppid'))
        jobs = job_owners() if jobs is None else jobs
        r = dict(r, verdict=verdict, rule=rule, why=why, owner=owner_of(r.get('chain') or [r.get('cmd') or ''], cwds or (), jobs),
                 owner_by=owner_why(r.get('chain') or [r.get('cmd') or ''], cwds or (), jobs)[1])
        if verdict == 'stop' and apply:
            r['done'] = stop(r['pid'])
            line = {'t': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'pid': r['pid'], 'rule': rule, 'why': why,
                    'owner': r['owner'], 'cmd': (r.get('cmd') or '')[:300], 'done': r['done'], 'owner_by': r.get('owner_by', '')}
            os.makedirs(os.path.dirname(LOG), exist_ok=True)
            with open(LOG, 'a', encoding='utf-8') as f:
                f.write(json.dumps(line) + '\n')
            if send_dm:
                r['dm'] = dm(r['owner'], 'engine -> %s (proc_watch): I stopped your process pid %d: %s.\nIts command: %s\n'
                                         'It slows every process on the laptop. Search one named folder with `timeout 60` '
                                         'in front, and give any load test a time limit.' %
                             (r['owner'], r['pid'], why, (r.get('cmd') or '')[:300]))
        elif verdict == 'report' and apply:     # atlas 11-07 (DM 67807): the Doctor names heavy users from these lines (15-min window)
            line = {'t': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'verdict': 'report', 'pid': r['pid'],
                    'name': r.get('name') or '', 'cores': round(float(r.get('cores') or 0), 2),
                    'io_mb': round(float(r.get('io_mb') or 0), 1), 'owner': r['owner'], 'rule': rule, 'owner_by': r.get('owner_by', '')}
            if r['owner'] == '?':           # 11-08: no owner rule matched: keep what ran and its parent, so a rule can be written
                chain = r.get('chain') or []
                line['cmd'] = (r.get('cmd') or '')[:200]
                line['parent_cmd'] = (chain[1] if len(chain) > 1 else '')[:200]
            os.makedirs(os.path.dirname(LOG), exist_ok=True)
            with open(LOG, 'a', encoding='utf-8') as f:
                f.write(json.dumps(line) + '\n')
        found.append(r)
    return found, time.time() - t0


def show(found, secs, apply):
    stops = [r for r in found if r['verdict'] == 'stop']
    rep = [r for r in found if r['verdict'] == 'report']
    head = 'PROC WATCH: %d to stop, %d heavy (%.0f s)' % (len(stops), len(rep), secs)
    if stops or rep:                    # the last line is the one the orchestrator keeps (sh): it names each item briefly
        head += ': ' + '; '.join('%s %s %s pid %d owner %s' % ('STOP' if r['verdict'] == 'stop' else 'HEAVY', r['rule'],
                                                             r['name'], r['pid'], r['owner']) for r in stops + rep)
    lines = []
    for r in stops + rep:
        lines.append('  %s %s pid %d %s (owner %s)%s: %s' % (
            'STOP' if r['verdict'] == 'stop' else 'HEAVY', r['rule'], r['pid'], r['name'], r['owner'],
            (' ' + r['done']) if r.get('done') else ('' if r['verdict'] != 'stop' or apply else ' (report only)'),
            (r.get('cmd') or '')[:140] + ' - ' + r['why']))
    return '\n'.join(lines + [head])


def selftest():
    ok = [0, 0]

    def t(c, what):
        ok[0 if c else 1] += 1
        print(('ok   ' if c else 'FAIL ') + what)
    h = HOME_DIR.replace('\\', '/')
    nous_loop = {'pid': 86544, 'name': 'python.exe', 'age_min': 764,
                 'cmd': 'C:\\Users\\x\\AppData\\Local\\hermes\\installs\\a\\venv\\Scripts\\python.exe -c "\nimport os\nwhile True:\n'
                        '    for i in range(1000):\n        open(\'C:/Users/x/AppData/Local/hermes/profiles/nous1/cache/scratch/io.txt\',\'w\').write(\'x\'*10000)\n"'}
    v = judge(nous_loop)
    t(v[0] == 'stop' and v[1] == 'LOOP', 'the 11-07 nous1 io.txt loop (764 min) is stopped as LOOP (red before this tool: no rule saw it)')
    t(owner_of([nous_loop['cmd']]) == 'nous1', 'its owner is read from hermes/profiles/nous1: nous1')
    t(judge(dict(nous_loop, age_min=20))[0] == '', 'the same loop at 20 min is left alone (a short test may run)')
    g1 = {'pid': 1, 'name': 'grep.exe', 'age_min': 85, 'cmd': 'C:\\hermes\\usr\\bin\\grep.exe -rl 0.1.5331 C:\\Users\\x\\AppData\\Local'}
    roots = whole_roots() | {'c:/users/x/appdata/local', 'c:/users/x'}
    t(judge(g1, roots)[:2] == ('stop', 'SEARCH'), 'grep -rl over AppData/Local for 85 min is stopped')
    g2 = {'pid': 2, 'name': 'find.exe', 'age_min': 11, 'cmd': 'find.exe C:/Users/x -type d -name local_feed'}
    t(judge(g2, roots)[:2] == ('stop', 'SEARCH'), 'find over the whole home folder for 11 min is stopped')
    t(judge(dict(g2, age_min=2), roots)[0] == '', 'the same find at 2 min is left alone')
    g3 = {'pid': 3, 'name': 'grep.exe', 'age_min': 15, 'cmd': 'grep -rn foo C:/Users/x/Desktop/bull4life_engine_v9/tools'}
    t(judge(g3, roots)[0] == '', 'a grep -rn over one repo folder for 15 min is left alone')
    t(judge(dict(g3, age_min=31), roots)[:2] == ('stop', 'SEARCH'), 'any recursive search past 30 min is stopped')
    g4 = {'pid': 4, 'name': 'grep.exe', 'age_min': 90, 'cmd': 'grep -v Lib/site-packages'}
    t(judge(g4, roots)[0] == '', 'a pipe filter (grep -v, no recursion) is never stopped')
    t(judge({'pid': 5, 'name': 'MsMpEng.exe', 'age_min': 900, 'io_mb': 80, 'cmd': ''})[0] == '', 'the virus scanner at 80 MB/s is never reported')
    t(judge({'pid': 6, 'name': 'python.exe', 'age_min': 5, 'io_mb': 45, 'cmd': 'python x.py'})[:2] == ('report', 'IO'),
      'an unknown process at 45 MB/s is reported HEAVY IO, not stopped')
    t(judge({'pid': 7, 'name': 'python.exe', 'age_min': 600, 'cmd': 'python -c "import time; time.sleep(5)"'})[0] == '',
      'inline code with no endless loop is never stopped')
    t(judge({'pid': 8, 'name': 'node.exe', 'age_min': 70, 'cmd': 'node -e "for(;;){}"'})[:2] == ('stop', 'LOOP'), 'node -e for(;;) at 70 min is stopped')
    t(owner_of(['grep -r x C:/', 'C:/Users/x/B4L/agents/opencode2/run.sh']) == 'opencode2', 'the owner is read from a parent: opencode2')
    t(owner_of(['python -m hermes_cli.main --profile default gateway run']) == '?', "the gateway's 'default' profile is no owner")
    t(owner_of(['node tools/app-m1-tab-cost.mjs --build suite'], [r'C:\Users\x\B4L_work\engine_review']) == 'engine',
      "a node started in an engine worktree is engine's (its working folder)")
    t(owner_of(['bash -c cd ~/B4L_work/site_uicc_1105 && node qa/live.mjs']) == 'site', 'a worktree in a parent command line names its agent')
    t(owner_of(['python run.py'], ['C:/Users/x/Desktop/bull4life_engine_v9/tools']) == 'engine', "engine's checkout is engine's")
    t(owner_of(['python run.py'], ['C:/Users/x/B4L_Qwen/atlas/workspace']) == 'atlas', "atlas's folder is atlas's")
    t(owner_of(['node x.js'], ['C:/Windows/System32']) == '?', 'an unknown folder stays ?')
    t(owner_of([r'C:\py\python.exe burn_meter_laptop.py'], [r'C:\Users\x\B4L_CommandCenter'],
               {'burn_meter_laptop.py': 'site'}) == 'site', "a jobs-runner child is its job's owner's")
    import tempfile as tmp_mod
    with tmp_mod.TemporaryDirectory() as jd:
        jp = os.path.join(jd, 'jobs.json')
        json.dump({'schema': 1, 'jobs': [{'name': 'bm', 'owner': 'site', 'argv': ['{PY}', 'burn_meter_laptop.py']},
                                         {'name': 'x', 'argv': ['{PY}', 'tools/x.py']}]}, open(jp, 'w'))
        t(job_owners(jp) == {'burn_meter_laptop.py': 'site'}, 'job_owners reads each owned job by its script name')
    t(owner_of(['git merge'], ['C:/Users/x/B4L_work/land_suite']) == 'site2', "the lander's tree is site2's")
    # apply on planted records: a stop writes its log line and calls stop() by PID only; nothing real is touched
    global LOG, stop
    old_log, old_stop = LOG, stop
    import tempfile
    LOG = os.path.join(tempfile.mkdtemp(), 'pw.jsonl')
    calls = []
    stop = lambda pid: calls.append(pid) or 'stopped'                      # noqa: E731
    try:
        found, _ = run(apply=True, records=[nous_loop, dict(g3), {'pid': 9, 'name': 'notepad.exe', 'age_min': 1, 'cmd': ''}])
        t(calls == [86544], 'apply stops only the matched PID (86544), never by name')
        t(len(open(LOG, encoding='utf-8').read().splitlines()) == 1, 'apply writes one log line a stop')
        run(apply=True, records=[{'pid': 11, 'name': 'python.exe', 'age_min': 5, 'io_mb': 0, 'cores': 3.2, 'cmd': 'python x.py'}])
        last = json.loads(open(LOG, encoding='utf-8').read().splitlines()[-1])
        t(calls == [86544] and last.get('verdict') == 'report' and last.get('pid') == 11 and last.get('cores') == 3.2
          and {'t', 'name', 'io_mb', 'owner'} <= set(last), 'apply writes a heavy process as one report line for the Doctor (%s)' % last)
        found, _ = run(apply=False, records=[nous_loop])
        t(calls == [86544] and 'report only' in show(found, 0, False), 'without --apply nothing is stopped')
    finally:
        LOG, stop = old_log, old_stop
    print('PROC WATCH SELFTEST: %d of %d' % (ok[0], sum(ok)))
    return 0 if not ok[1] else 1


LOOP_PID = os.path.join(HOME_DIR, 'B4L', 'agents', 'engine', 'proc_watch.pid')
LOOP_EVERY = 120


def loop_alive(pid_file=LOOP_PID):
    try:
        import psutil
        pid = int(open(pid_file, encoding='utf-8').read().split()[0])
        cmd = ' '.join(psutil.Process(pid).cmdline())
        return pid if 'proc_watch' in cmd and ' loop' in cmd else 0
    except Exception:                                   # noqa: BLE001 (no file, no process)
        return 0


def loop(minutes=360, every=LOOP_EVERY):
    """a watch every `every` s for `minutes`, one at a time (11-07: the orchestrator's cycle came every 10-40 min, so a
    whole-disk find ran 40 min before it was seen). The orchestrator starts it when none runs."""
    other = loop_alive()
    if other and other != os.getpid() and other != os.getppid():
        print('proc_watch loop: another loop runs (pid %d)' % other)
        return 0
    os.makedirs(os.path.dirname(LOOP_PID), exist_ok=True)
    open(LOOP_PID, 'w', encoding='utf-8').write('%d\n' % os.getpid())
    end, born = time.time() + minutes * 60, os.path.getmtime(os.path.abspath(__file__))
    while time.time() < end:
        if os.path.getmtime(os.path.abspath(__file__)) != born:     # a new code: the rest of its time on it, not the old one
            try:
                os.remove(LOOP_PID)
            except OSError:
                pass
            print('proc_watch loop: its code changed; %s' % kick(), flush=True)
            return 0
        t0 = time.time()
        try:
            found, _ = run(apply=True, send_dm=True)
            stops = [r for r in found if r['verdict'] == 'stop']
            if stops:
                print(show(stops, time.time() - t0, True), flush=True)
        except Exception as e:                          # noqa: BLE001 (one failed pass never ends the loop)
            print('proc_watch loop: ERR %s' % str(e)[:200], flush=True)
        time.sleep(max(5, every - (time.time() - t0)))
    return 0


def kick():
    """start the loop detached when none runs; one line"""
    pid = loop_alive()
    if pid:
        return 'proc_watch loop runs (pid %d)' % pid
    out = open(os.path.join(HOME_DIR, 'B4L', 'agents', 'engine', 'proc_watch_loop.out'), 'a', encoding='utf-8')
    flags = (0x00000200 | 0x08000000) if os.name == 'nt' else 0      # new group, no window (NO-DETACHED 12-01)
    p = subprocess.Popen([sys.executable, '-X', 'utf8', '-B', os.path.abspath(__file__), 'loop'], stdout=out, stderr=out,
                         stdin=subprocess.DEVNULL, creationflags=flags, close_fds=True)
    open(LOOP_PID, 'w', encoding='utf-8').write('%d\n' % p.pid)     # at once: a second kick sees it (11-07: two loops)
    return 'proc_watch loop started (pid %d)' % p.pid


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if argv[:1] == ['loop']:
        return loop()
    if argv[:1] == ['kick']:
        print(kick())
        return 0
    apply = '--apply' in argv
    found, secs = run(apply=apply, send_dm='--dm' in argv)
    if '--json' in argv:
        print(json.dumps([{k: v for k, v in r.items() if k != 'chain'} for r in found], indent=1))
    else:
        print(show(found, secs, apply))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
