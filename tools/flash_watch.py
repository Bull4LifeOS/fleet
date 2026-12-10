#!/usr/bin/env python3
"""flash_watch.py - catch EVERY console window that flashes on the admin's screen and name the script that opened it.

The admin 12-02 ~8:3x AM local: "build a tool that will help you mark those flashing cmds/powershells that keep spaming
master screen you still didnt solved it from yesterday". Measured that hour: vitals' stray_windows meter (8063be0d) read
GREEN 0 at 8:08 AM local while windows kept flashing - it LOOKS once an hour (EnumWindows), and a window that lives one
second is never on screen when it looks. A snapshot cannot catch a flash; only an event can.

REUSE-CHECKED: vitals.stray_windows (an hourly EnumWindows snapshot: blind to a 1 s window - this tool feeds it a second
meter instead), launch_watch.py (toasts for launch milestones), desktop_reading.py (the desktop PC's RUN-GATE reading),
autostart_watch.py (Startup files, Run keys, scheduled tasks); none hooks window events.

HOW: Windows tells every process that asks when ANY window is shown (SetWinEventHook, EVENT_OBJECT_SHOW, out of context:
no injection, no admin right). The watcher keeps the console kinds - a classic console (ConsoleWindowClass), a Windows
Terminal window (CASCADIA_HOSTING_WINDOW_CLASS: this laptop's default terminal is "let Windows decide", so a console child
started without CREATE_NO_WINDOW opens a Terminal window) - and for each one records the title, the owning process and
its parent chain (psutil), the seconds it stayed (EVENT_OBJECT_DESTROY), and the CULPRIT: the nearest process in the chain
that runs one of OUR scripts (a .py/.ps1/.cmd/.bat), plus the script that started THAT one (the spawner to fix). A
Terminal window belongs to WindowsTerminal.exe, not to the program inside it, so a second eye polls new processes every
0.2 s and a window is matched to the console program that started within 3 s of it whose name its title carries.

    pythonw tools/flash_watch.py watch            the eye (no console of its own: pythonw); the job starts it
    python  tools/flash_watch.py ensure           start the eye hidden if it is not running (job flash_watch, every 300 s)
    python  tools/flash_watch.py report [--hours 1] [--json]   the flashes grouped by culprit, worst first
    python  tools/flash_watch.py probe            open ONE console window for 2 s (proves the eye sees it - it flashes!)
    python  tools/flash_watch.py --selftest       the pure parts on planted chains (no window is opened)

Log: ~/B4L/agents/engine/state/window_flash.jsonl, one line a console window shown. vitals' meter window_flashes reads it
(flash_meter here): RED on any flash in the last hour, naming the worst culprit; AMBER when the eye is not running.
Read-only on everything but its own log and pid file. It starts no process except itself (ensure) and the probe.
"""
import argparse
import collections
import json
import math
import os
import re
import sys
import threading
import time

HOME = os.path.expanduser('~')
STATE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'state')
LOG = os.path.join(STATE, 'window_flash.jsonl')
PIDFILE = os.path.join(STATE, 'flash_watch.pid')
CONSOLE_CLASSES = {'ConsoleWindowClass', 'CASCADIA_HOSTING_WINDOW_CLASS', 'mintty', 'VirtualConsoleClass'}
# the console programs a flash is made of (a GUI program is not a flash; the admin's own apps are not ours to log)
CONSOLE_EXES = {'cmd.exe', 'powershell.exe', 'pwsh.exe', 'python.exe', 'py.exe', 'conhost.exe', 'openconsole.exe',
                'git.exe', 'ssh.exe', 'scp.exe', 'node.exe', 'nvidia-smi.exe', 'bash.exe', 'sh.exe', 'wsl.exe',
                'timeout.exe', 'tasklist.exe', 'taskkill.exe', 'netsh.exe', 'schtasks.exe', 'reg.exe', 'where.exe',
                'wmic.exe', 'curl.exe', 'adb.exe', 'npx.exe', 'npm.exe', 'uv.exe', 'uvx.exe', 'pueue.exe', 'ping.exe',
                'findstr.exe', 'icacls.exe', 'robocopy.exe', 'xcopy.exe', 'hermes.exe', 'opencode.exe', 'ollama.exe'}
HOSTS = {'conhost.exe', 'openconsole.exe', 'windowsterminal.exe'}
SCRIPT_RX = re.compile(r'([A-Za-z]:[\\/][^"\s]*?|[\w~.\\/-]*?)([\w.-]+\.(?:py|ps1|cmd|bat|js|mjs))\b', re.I)
FLASH_S = 10.0                       # a window gone within 10 s is a flash; one that stays is a window someone uses
MATCH_S = 3.0                        # a Terminal window is matched to a console program started within 3 s of it
# FLASH-LEAN: the new-process poll. A flash stays on screen ~2 s (measured 12-02: 1.73-2.35 s), so its owner lives at
# least that long and a 1 s poll still sees it; 0.2 s cost the eye 34-50 % of a core on this laptop, 0.5 s 13 %.
POLL_S = 1.0


# ---------------------------------------------------------------- pure parts (the selftest plants these)

def script_of(cmd):
    """the script a command line runs (its file name with the folder it was given), or '' when it runs none"""
    m = SCRIPT_RX.search(cmd or '')
    if not m:
        return ''
    folder = (m.group(1) or '').replace('\\', '/').rstrip('/')
    tail = folder.split('/')[-1] if folder else ''
    return ('%s/%s' % (tail, m.group(2))) if tail and ':' not in tail else m.group(2)


def culprit_of(chain):
    """chain = [{'name','cmd'}, ...] from the window's process up to its oldest known parent.
    The culprit is the nearest process that runs a script of ours; the spawner is the next script above it (the file to
    fix when the culprit is a command line a tool started). A chain with no script names the nearest console program."""
    scripts = [(i, script_of(p.get('cmd'))) for i, p in enumerate(chain or [])]
    scripts = [(i, s) for i, s in scripts if s]
    if scripts:
        i, s = scripts[0]
        spawner = scripts[1][1] if len(scripts) > 1 else ''
        own = (chain[0].get('name') or '?') if i > 0 else ''
        return {'culprit': s, 'spawner': spawner, 'program': own}
    for p in chain or []:
        if (p.get('name') or '').lower() in CONSOLE_EXES and (p.get('name') or '').lower() not in HOSTS:
            return {'culprit': (p.get('cmd') or p.get('name') or '?')[:120], 'spawner': '', 'program': p.get('name') or ''}
    return {'culprit': '(unknown: %s)' % ((chain or [{}])[0].get('name') or 'gone'), 'spawner': '', 'program': ''}


def _near(t, recent):
    return [r for r in recent if -1.0 <= t - r[0] <= MATCH_S and (r[2] or '').lower() in CONSOLE_EXES
            and (r[2] or '').lower() not in HOSTS]


def _names_script(base, low):
    """the title carries this script's WHOLE name (AUDIT-FIX 12-09: 'test.py' is not in 'contest.py')"""
    return re.search(r'(^|[\\/\s"\'])%s(?![\w.-])' % re.escape(base), low) is not None


def match_title(title, t, recent):
    """a Terminal window's console program BY ITS TITLE: the newest process in `recent` [(t0, pid, name, cmd, ...)]
    started within MATCH_S before (or 1 s after) the window whose exe path or script the title carries. None when the
    title names none (a custom title like 'FLASH-PROBE' names no program: pick_client decides then)."""
    low = (title or '').lower()
    if not low or low == 'windows terminal':
        return None
    named = [r for r in _near(t, recent)
             if re.search(r'(^|[\\/\s])%s(\.exe)?\b' % re.escape((r[2] or '').lower().replace('.exe', '')), low)
             or (script_of(r[3]) and _names_script(script_of(r[3]).split('/')[-1].lower(), low))]
    # CONSOLE-OWNER (t_26121008103428a1e9, measured 12-10): a program that makes a console gets a conhost.exe child, one
    # that inherits it gets none and owns no window; by image name alone a hidden 'cmd /c net use' under a land step
    # took the blame for another program's window. With no conhost line at all the feed cannot tell: every name stays.
    owners = {r[4] for r in recent if (r[2] or '').lower() == 'conhost.exe' and len(r) > 4}
    if owners:
        named = [r for r in named if r[1] in owners]
    pick = sorted(named, key=lambda r: r[0])
    return pick[-1][1] if pick else None


def pick_client(t, conhosts, alive, alive_late=None):
    """a Terminal window's console program BY ITS CONSOLE: every program that gets a NEW console gets a conhost.exe child;
    a hidden one (CREATE_NO_WINDOW) keeps it for life, a VISIBLE one hands it to Windows Terminal and the conhost exits
    within a moment (measured 12-02: both start as 'conhost.exe 0x4'; the args do not tell them apart, the exit does).
    conhosts = [(t0, conhost_pid, ppid)] started near the window; alive(pid) -> bool. Returns (pid, how).
    alive_late(pid), when given, answers pid_exists ~1.5 s after the candidate's birth (FLASH-BLAME 12-03): a program
    whose client AND conhost are both still alive then is HIDDEN - it kept the console it made and handed none to the
    Terminal - so it is never the window's client, and a window left with no candidate answers 'none', not a name."""
    cands = [c for c in (conhosts or []) if -1.5 <= t - c[0] <= 0.5]      # no list is no candidate (AUDIT-FIX 12-09)
    handed = [c for c in cands if alive(c[2]) and not alive(c[1])]
    if handed:
        return sorted(handed, key=lambda c: c[0])[-1][2], 'handoff'
    if alive_late is not None:                 # no late read (AUDIT-FIX): the settle check is missing, so no hidden filter
        cands = [c for c in cands if not (alive_late(c[2]) and alive_late(c[1]))]
    if len(cands) == 1:
        return cands[0][2], 'only-console'
    if cands:
        return sorted(cands, key=lambda c: c[0])[-1][2], 'time-guess'
    return None, 'none'


def _alive_after_settle(hosts, settle=1.5):
    """the settle check pick_client wants (FLASH-BLAME 12-03): wait out the moment a VISIBLE console's conhost needs to
    exit (measured 12-02: it is gone within a moment, a hidden one never is), ask pid_exists ONCE for every pid of the
    candidates, and answer from that snapshot for the rest of the call - so client and conhost are read at the same
    instant and the answer costs one wait, not one per pid. A window is rare, so the 1.5 s in attribute() is cheap."""
    wait = max([c[0] + settle - time.time() for c in hosts] or [0.0])
    if wait > 0 and settle > 0:                # a negative settle is no wait (AUDIT-FIX), never a negative sleep
        time.sleep(min(wait, settle))
    snap = {}
    for _t0, conhost_pid, client_pid in hosts:
        for pid in (conhost_pid, client_pid):
            if pid not in snap:
                try:
                    snap[pid] = bool(psutil.pid_exists(pid))
                except Exception:                    # noqa: BLE001 - a vanishing pid is a dead pid
                    snap[pid] = False
    return lambda pid: snap.get(pid, False)


def is_flash(ev):
    s = ev.get('shown_s')
    return s is not None and s <= FLASH_S


def group(events, since):
    """flashes since `since` grouped by (culprit, spawner): [(n, culprit, spawner, example title, last at)] worst first.
    A non-finite timestamp is no event (AUDIT-FIX): NaN < since is false and it would poison max/sorting."""
    g = collections.OrderedDict()
    for e in events:
        try:
            t = float(e.get('t', 0))
        except (TypeError, ValueError):
            continue
        if not math.isfinite(t) or t < since or not is_flash(e):
            continue
        k = (e.get('culprit') or '?', e.get('spawner') or '')
        n, _c, _s, _title, last = g.get(k, (0, k[0], k[1], e.get('title') or '', 0))
        g[k] = (n + 1, k[0], k[1], e.get('title') or _title, max(last, t))
    return sorted(g.values(), key=lambda r: (-r[0], -r[4]))


def flash_meter(events, now, alive):
    """(value, state, why) for vitals' window_flashes: RED any flash in the last hour (the worst culprit named), AMBER the
    eye is not running (a GREEN from a dead eye would be a lie), GREEN none in an hour with the eye up."""
    rows = group(events, now - 3600)
    n = sum(r[0] for r in rows)
    if not n and not alive:
        return None, 'AMBER', 'the flash eye is not running (python tools/flash_watch.py ensure) - flashes go unseen'
    if not n:
        return 0, 'GREEN', 'no console window flashed on the screen in the last hour (the eye is running)'
    top = rows[0]
    return n, 'RED', ('%d console window(s) flashed in the last hour; worst: %s%s x%d (title %r)%s'
                      % (n, top[1], (' <- ' + top[2]) if top[2] else '', top[0], str(top[3] or '')[:60],
                         ('; then ' + ', '.join('%s x%d' % (r[1], r[0]) for r in rows[1:3])) if len(rows) > 1 else '')
                      + ('' if alive else '; the flash eye is not running now (python tools/flash_watch.py ensure)'))


def read_log(path=LOG, since=0):
    out = []
    try:
        with open(path, encoding='utf-8') as f:
            for line in f:
                try:
                    e = json.loads(line)
                except ValueError:
                    continue
                if not isinstance(e, dict):
                    continue
                try:
                    t = float(e.get('t', 0))
                except (TypeError, ValueError):
                    continue                      # a line with no usable time is no event (AUDIT-FIX 12-09)
                if t >= since:
                    out.append(e)
    except OSError:
        pass
    return out


def _is_eye_cmd(parts):
    """a command line that RUNS flash_watch.py with the verb watch: a process that merely names the file (tail, vim, grep,
    pytest of its test) is not the eye (AUDIT-FIX 12-09: a reused pid made those read 'alive')"""
    args = [str(a) for a in parts or []]
    for i, a in enumerate(args):
        if os.path.basename(a.replace('\\', '/')).lower() == 'flash_watch.py':
            return 'watch' in args[i + 1:]
    return False


def eye_alive(pidfile=PIDFILE):
    try:
        pid = int(open(pidfile).read().strip())
    except (OSError, ValueError):
        return False
    try:
        import psutil
        p = psutil.Process(pid)
        return _is_eye_cmd(p.cmdline())
    except Exception:                                    # noqa: BLE001 - a gone or unreadable pid is not alive
        return False


# ---------------------------------------------------------------- the eye (Windows only)

_PCACHE = {}                         # (pid, create_time) -> (name, cmd, ppid): parents repeat (the job host, launchers)


def _chain(pid, depth=7, born=None):
    """the processes from `pid` up. Each is read LIVE; its birth line (born: {pid: (name, cmd, ppid)}) answers only for a
    gone one. Windows hands a dead process's pid to a new one, so a kept birth line can name a program that is no longer
    there (REUSED-PID, 12-07: 43 of 56 owner-matched windows were blamed on a program other than the owner)."""
    import psutil
    out = []
    seen = set()
    child_t = None
    while pid is not None and pid not in seen and depth > 0:     # pid 0 (the idle/kernel process) is a pid too (AUDIT-FIX)
        seen.add(pid)
        try:
            p = psutil.Process(pid)
            t0 = p.create_time()
            if child_t is not None and t0 > child_t:      # a "parent" younger than its child took a dead parent's pid
                raise LookupError(pid)
            key = (pid, t0)
            hit = _PCACHE.get(key)
            if hit is None:
                with p.oneshot():
                    name = p.name()
                    try:
                        cmd = ' '.join(p.cmdline())[:400]
                    except Exception:                    # noqa: BLE001 - a protected process keeps its name only
                        cmd = ''
                    hit = (name, cmd, p.ppid())
                if len(_PCACHE) > 3000:
                    _PCACHE.clear()
                _PCACHE[key] = hit
            out.append({'pid': pid, 'name': hit[0], 'cmd': hit[1]})
            pid, child_t = hit[2], t0
        except Exception:                                # noqa: BLE001 - gone: its birth line, else the chain ends here
            line = (born or {}).get(pid)
            if line is None:
                out.append({'pid': pid, 'name': '(gone)', 'cmd': ''})
                break
            out.append({'pid': pid, 'name': line[0], 'cmd': line[1]})
            pid = line[2]
        depth -= 1
    return out


def _gone_titles(titles, shown, is_window):
    """the windows whose title is known, that are not shown yet, and are already gone. It walks a COPY of the keys: the show hook
    adds to `titles` without the lock while the scan runs (AUDIT-FIX 12-09: the dict changed size mid-iteration and killed finish())"""
    return [h for h in list(titles) if h not in shown and not is_window(h)]


def watch(log=LOG, pidfile=PIDFILE):
    import ctypes
    from ctypes import wintypes
    import psutil
    os.makedirs(os.path.dirname(log), exist_ok=True)
    with open(pidfile, 'w') as f:
        f.write(str(os.getpid()))
    user32 = ctypes.windll.user32
    user32.GetAncestor.restype = wintypes.HWND
    user32.GetAncestor.argtypes = [wintypes.HWND, wintypes.UINT]
    recent = collections.deque(maxlen=4000)          # (t0, pid, name, cmd) of console programs started lately
    known = set(psutil.pids())
    shown = {}                                       # hwnd -> event (waiting for its destroy)
    born_of = {}                                     # pid -> (name, cmd, ppid) read when the poller first saw it
    q = collections.deque()
    lock = threading.Lock()

    def poll():
        nonlocal known
        while True:
            try:
                now_pids = set(psutil.pids())
                for pid in now_pids - known:
                    try:
                        p = psutil.Process(pid)
                        name = p.name()
                        if name.lower() in CONSOLE_EXES:
                            try:
                                cmd = ' '.join(p.cmdline())[:400]
                            except Exception:            # noqa: BLE001
                                cmd = ''
                            try:
                                ppid = p.ppid()
                            except Exception:            # noqa: BLE001
                                ppid = 0
                            # FLASH-LEAN: only this process's own line is read here (a birth chain of 6 ancestors per
                            # new console program cost the eye 12.6 % of a core, measured 12-02); the chain is built
                            # when a window shows, from these lines first (a short-lived spawner is still named)
                            with lock:
                                recent.append((time.time(), pid, name, cmd, ppid))
                                born_of[pid] = (name, cmd, ppid)
                                while len(born_of) > 6000:
                                    born_of.pop(next(iter(born_of)))
                    except Exception:                    # noqa: BLE001 - gone before we looked: too fast to own a window
                        pass
                known = now_pids
            except Exception:                            # noqa: BLE001 - one bad poll never stops the eye
                pass
            time.sleep(POLL_S)

    def write(ev):
        with open(log, 'a', encoding='utf-8') as f:
            f.write(json.dumps(ev) + '\n')

    def finish():
        while True:
            time.sleep(0.25)
            now = time.time()
            with lock:
                for h, e in shown.items():               # FLASH-LEAN: the window's end, read without a DESTROY hook
                    if not e.get('gone_t') and not user32.IsWindow(h):
                        e['gone_t'] = now
                for h in _gone_titles(titles, shown, user32.IsWindow):
                    gone.setdefault(h, now)
                done = [h for h, e in shown.items() if e.get('gone_t') or now - e['t'] > 120]
                evs = [shown.pop(h) for h in done]
            for e in evs:
                e['shown_s'] = round(e['gone_t'] - e['t'], 2) if e.get('gone_t') else None
                e.pop('gone_t', None)
                titles.pop(e['hwnd'], None)
                write(e)

    WinEventProc = ctypes.WINFUNCTYPE(None, wintypes.HANDLE, wintypes.DWORD, wintypes.HWND, wintypes.LONG,
                                      wintypes.LONG, wintypes.DWORD, wintypes.DWORD)

    titles = {}                                      # hwnd -> the newest title seen (a Terminal window renames itself)
    gone = {}                                        # hwnd -> destroy time, for a window gone before it was attributed

    def on_event(_hook, event, hwnd, id_object, id_child, _thread, _ms):
        if id_object != 0 or id_child != 0 or not hwnd:
            return
        try:
            h = int(hwnd)
            if event == 0x8001:                          # EVENT_OBJECT_DESTROY
                with lock:
                    e = shown.get(h)
                    if e and not e.get('gone_t'):
                        e['gone_t'] = time.time()
                    elif h in titles:
                        gone[h] = time.time()
                return
            if event == 0x800C:                          # EVENT_OBJECT_NAMECHANGE: only windows we already follow
                if h in titles:
                    tb = ctypes.create_unicode_buffer(512)
                    user32.GetWindowTextW(hwnd, tb, 512)
                    if tb.value and tb.value != 'Windows Terminal':
                        titles[h] = tb.value
                        with lock:
                            if h in shown:
                                shown[h]['title'] = tb.value[:200]
                return
            # FLASH-LEAN (engine 12-02 ~8:5x AM local, measured: the eye used 50 % of a core): the class is read FIRST and
            # every window that is not a console kind leaves here - no title, no process lookup in the hook
            buf = ctypes.create_unicode_buffer(64)
            user32.GetClassNameW(hwnd, buf, 64)
            cls = buf.value
            if cls not in CONSOLE_CLASSES:
                return
            if user32.GetAncestor(hwnd, 2) != hwnd:      # GA_ROOT: top-level windows only
                return
            tbuf = ctypes.create_unicode_buffer(512)
            user32.GetWindowTextW(hwnd, tbuf, 512)
            pid = wintypes.DWORD()
            user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
            try:
                pname = psutil.Process(pid.value).name()
            except Exception:                            # noqa: BLE001
                pname = '(gone)'
            titles[h] = tbuf.value
            q.append((time.time(), h, cls, tbuf.value, pid.value, pname))
        except Exception:                                # noqa: BLE001 - a hook callback must never raise
            pass

    def attribute():
        while True:
            if not q:
                time.sleep(0.05)
                continue
            t, hwnd, cls, title, pid, pname = q.popleft()
            target, how = pid, 'owner'
            if pname.lower() in ('windowsterminal.exe', 'openconsole.exe') or cls == 'CASCADIA_HOSTING_WINDOW_CLASS':
                # a Terminal window opens titled 'Windows Terminal' and takes its program's title a moment later: wait
                # for the rename (NAMECHANGE fills titles[hwnd]) or read the title again, then match on it
                tb = ctypes.create_unicode_buffer(512)
                for _ in range(8):                       # read the title again until the Terminal renames the window
                    time.sleep(0.1)
                    if user32.GetWindowTextW(hwnd, tb, 512) and tb.value and tb.value != 'Windows Terminal':
                        titles[hwnd] = tb.value
                        break
                title = titles.get(hwnd) or title
                with lock:
                    rec = list(recent)
                named = match_title(title, t, rec)
                if named:
                    target, how = named, 'title'
                else:
                    hosts = [(r[0], r[1], r[4]) for r in rec if (r[2] or '').lower() == 'conhost.exe' and len(r) > 4]
                    got, how = pick_client(t, hosts, psutil.pid_exists, _alive_after_settle(hosts))
                    target = got or pid
            with lock:
                known_lines = dict(born_of)
            if how == 'owner' and pname != '(gone)' and known_lines.get(target, (pname,))[0].lower() != pname.lower():
                del known_lines[target]                  # the owner's name was read when the window showed
            chain = _chain(target, born=known_lines)
            ev = {'t': round(t, 3), 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t)), 'hwnd': hwnd, 'cls': cls,
                  'title': title[:200], 'pid': pid, 'proc': pname, 'match': how, 'chain': chain}
            ev.update(culprit_of(chain))
            with lock:
                if hwnd in gone:
                    ev['gone_t'] = gone.pop(hwnd)
                shown[hwnd] = ev

    for fn in (poll, finish, attribute):
        threading.Thread(target=fn, daemon=True).start()
    cb = WinEventProc(on_event)
    hooks = [user32.SetWinEventHook(0x8002, 0x8002, 0, cb, 0, 0, 0x0002)]   # EVENT_OBJECT_SHOW, SKIPOWNPROCESS
    # no DESTROY hook (FLASH-LEAN): it fires for every object closed on the desktop; finish() asks IsWindow() of the few
    # windows it follows instead, 4 times a second
    # no NAMECHANGE hook (FLASH-LEAN): it fires on every title change of every window (a spinner in a terminal title is
    # many a second); attribute() reads a pending Terminal window's title again itself
    if not all(hooks):
        raise SystemExit('flash_watch: SetWinEventHook failed (no desktop in this session?)')
    msg = wintypes.MSG()
    while user32.GetMessageW(ctypes.byref(msg), 0, 0, 0) != 0:
        user32.TranslateMessage(ctypes.byref(msg))
        user32.DispatchMessageW(ctypes.byref(msg))


def ensure(pidfile=PIDFILE):
    """start the eye hidden when it is not running: pythonw (no console at all), its own group, CREATE_NO_WINDOW -
    never DETACHED_PROCESS (Windows ignores NO_WINDOW beside it, PLAYBOOK)"""
    if eye_alive(pidfile):
        print('flash_watch: the eye is running')
        return 0
    import subprocess
    exe = sys.executable
    w = os.path.join(os.path.dirname(exe), 'pythonw.exe')
    exe = w if os.path.isfile(w) else exe
    flags = getattr(subprocess, 'CREATE_NO_WINDOW', 0) | getattr(subprocess, 'CREATE_NEW_PROCESS_GROUP', 0)
    p = subprocess.Popen([exe, '-X', 'utf8', '-B', os.path.abspath(__file__), 'watch', '--pidfile', pidfile],
                         creationflags=flags, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, close_fds=True)
    time.sleep(2)
    print('flash_watch: started the eye, pid %d (%s)' % (p.pid, 'up' if eye_alive(pidfile) else 'NOT UP - check it'))
    return 0 if eye_alive(pidfile) else 1


def _hms(t):
    try:
        return time.strftime('%H:%M:%SZ', time.gmtime(t))
    except (OverflowError, OSError, ValueError):
        return '??:??:??Z'                       # a log time no clock can show (AUDIT-FIX 12-09) is named, not a crash


def report(hours=1.0, as_json=False, log=LOG):
    now = time.time()
    ev = read_log(log, since=now - hours * 3600)
    rows = group(ev, now - hours * 3600)
    if as_json:
        print(json.dumps({'hours': hours, 'windows': len(ev), 'flashes': sum(r[0] for r in rows),
                          'by_culprit': [{'n': r[0], 'culprit': r[1], 'spawner': r[2], 'title': r[3],
                                          'last': _hms(r[4])} for r in rows]}, indent=1))
        return 0
    print('FLASHES in the last %.1f h: %d of %d console windows shown (eye %s)' % (
        hours, sum(r[0] for r in rows), len(ev), 'running' if eye_alive() else 'NOT RUNNING'))
    for n, c, s, title, last in rows:
        print('  %4d  %-48s %s  last %s  title %r' % (n, c[:48], ('<- ' + s) if s else '', _hms(last), title[:50]))
    return 0


def probe():
    """open one console window for 2 s, the way a careless spawn does, so the eye's log must show it"""
    import subprocess
    subprocess.Popen(['cmd.exe', '/c', 'title FLASH-PROBE && timeout /t 2 >nul'],
                     creationflags=getattr(subprocess, 'CREATE_NEW_CONSOLE', 0x10))
    print('probe: one console window opened for 2 s; read `flash_watch.py report --hours 0.1` in 5 s')
    return 0


def selftest():
    ok = True

    def check(name, cond, got=''):
        nonlocal ok
        ok = ok and bool(cond)
        print('%s  %s%s' % ('PASS' if cond else 'FAIL', name, ('   [%s]' % (got,)) if not cond else ''))

    chain = [{'name': 'git.exe', 'cmd': 'git -C D:/repo status'},
             {'name': 'python.exe', 'cmd': 'D:/py/python.exe -X utf8 -B tools/land.py engine/x'},
             {'name': 'python.exe', 'cmd': 'python -X utf8 -B D:\\hub\\site_jobs.py run'},
             {'name': 'explorer.exe', 'cmd': ''}]
    c = culprit_of(chain)
    check('the culprit is the nearest script (land.py), the spawner the script above it, the program the flashing exe',
          c == {'culprit': 'tools/land.py', 'spawner': 'hub/site_jobs.py', 'program': 'git.exe'}, c)
    c2 = culprit_of([{'name': 'powershell.exe', 'cmd': 'powershell -NoProfile -Command Get-Process'},
                     {'name': '(gone)', 'cmd': ''}])
    check('no script anywhere: the console command itself is named', c2['culprit'].startswith('powershell -NoProfile'), c2)
    rec = [(100.0, 11, 'python.exe', 'python tools/gpu_gate.py'), (100.5, 12, 'nvidia-smi.exe', 'nvidia-smi -q'),
           (90.0, 13, 'cmd.exe', 'cmd /c old')]
    check('a Terminal window is matched to the program its title names, started within 3 s',
          match_title('C:\\Windows\\System32\\nvidia-smi.exe', 101.0, rec) == 12)
    check('a program started 11 s before the window is never matched',
          match_title('cmd', 101.0, [r for r in rec if r[1] == 13]) is None)
    check('a title that names no program matches none (never "the newest nearby" - 12-02 it blamed git for a probe)',
          match_title('FLASH-PROBE', 101.0, rec) is None and match_title('Windows Terminal', 101.0, rec) is None)
    check('"flash" in a title does not match sh.exe (a name inside a word is no match)',
          match_title('FLASH-PROBE', 101.0, [(100.5, 21, 'sh.exe', 'sh -c x')]) is None)
    live = {31, 41, 42}                              # clients 31, 41 alive; conhost 42 alive (hidden), conhost 32 gone
    pc = pick_client(101.0, [(100.6, 32, 31), (100.7, 42, 41)], lambda p: p in live)
    check('the program whose conhost exited while it lives is the one that handed a console to the Terminal',
          pc == (31, 'handoff'), pc)
    check('a conhost 5 s before the window is no candidate', pick_client(101.0, [(96.0, 52, 51)], lambda p: True) == (None, 'none'))
    # FLASH-BLAME (12-03): a HIDDEN console (node windowsHide + pipes = CREATE_NO_WINDOW) keeps its conhost for life, so
    # client and conhost are BOTH alive. That program never handed a console to a Terminal window: it is never the blame.
    hidden = lambda p: p in {41, 42}                  # 41 = client alive, 42 = its conhost alive: the hidden signature
    check('a hidden console (client and conhost both alive) is never named only-console: none, not a name',
          pick_client(101.0, [(100.7, 42, 41)], lambda p: True, hidden) == (None, 'none'),
          pick_client(101.0, [(100.7, 42, 41)], lambda p: True, hidden))
    two = [(100.7, 42, 41), (100.9, 45, 44)]          # hidden 41/42 and a visible 44 whose conhost 45 already exited
    check('a hidden console does not hide the real handoff next to it (and is never the time-guess answer)',
          pick_client(101.0, two, lambda p: p in {41, 42, 44}) == (44, 'handoff'),
          pick_client(101.0, two, lambda p: p in {41, 42, 44}))
    check('a VISIBLE client whose conhost is still up now but gone 1.5 s later is still named (settle check, not a wait)',
          pick_client(101.0, [(100.7, 42, 41)], lambda p: True, lambda p: p == 41) == (41, 'only-console'),
          pick_client(101.0, [(100.7, 42, 41)], lambda p: True, lambda p: p == 41))
    ev = [{'t': 1000, 'culprit': 'tools/land.py', 'spawner': 'x.py', 'title': 'git', 'shown_s': 0.8},
          {'t': 1001, 'culprit': 'tools/land.py', 'spawner': 'x.py', 'title': 'git', 'shown_s': 1.1},
          {'t': 1002, 'culprit': 'tools/gpu_gate.py', 'spawner': '', 'title': 'nvidia-smi', 'shown_s': 0.3},
          {'t': 1003, 'culprit': 'B engine (CLI)', 'spawner': '', 'title': 'B4L engine (CLI)', 'shown_s': None},
          {'t': 1004, 'culprit': 'pane', 'spawner': '', 'title': 'pane', 'shown_s': 400.0}]
    g = group(ev, 0)
    check('flashes group by culprit, worst first; a window that stayed (or is still open) is not a flash',
          [(r[0], r[1]) for r in g] == [(2, 'tools/land.py'), (1, 'tools/gpu_gate.py')], g)
    v, st, why = flash_meter(ev, 1010, True)
    check('the meter is RED on flashes and names the worst culprit', st == 'RED' and v == 3 and 'tools/land.py' in why, why)
    check('the meter is AMBER when the eye is down, never GREEN', flash_meter([], 1010, False)[1] == 'AMBER')
    check('the meter is GREEN with the eye up and no flash', flash_meter(ev[3:], 1010, True)[1] == 'GREEN')
    print('selftest', 'OK' if ok else 'FAILED')
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('cmd', nargs='?', default='report', choices=['watch', 'ensure', 'report', 'probe'])
    ap.add_argument('--hours', type=float, default=1.0)
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--pidfile', default=PIDFILE, help='pid file the eye writes and ensure checks')
    argv = argv() if callable(argv) else argv                            # a callable argv is invoked to obtain the list
    a = ap.parse_args(sys.argv[1:] if argv is None else list(argv))      # a plain argv is used as-is (AUDIT-FIX)
    if a.selftest:
        return selftest()
    if a.cmd == 'watch':
        return watch(pidfile=a.pidfile)
    if a.cmd == 'ensure':
        return ensure(a.pidfile)
    if a.cmd == 'probe':
        return probe()
    return report(a.hours, a.json)


if __name__ == '__main__':
    sys.exit(main())
