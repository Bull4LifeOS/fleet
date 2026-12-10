"""b4l_run.py - RUN-GATE: the one front door for an agent's heavy command (engine 12-01, row t_261201211329b544aa).

The admin 12-01 ~4:1x PM local, with a screenshot of stacked console windows: agents spawn commands on our machines with
nobody making sure the system is healthy; every task should be tracked, and heavy ones should WAIT in a queue rather than
ten agents loading the laptop at once and freezing it. No outside tool does all of it on Windows (researcher 12-01: pueue
queues but never looks at free RAM, Process Governor limits but never queues), so this is the front door, in our Python:

  RECORD   every run is two lines in <root>/runs.jsonl: start (id, agent, class, command, cwd, waited) and end (exit, seconds,
           peak RAM of the whole tree, how it ended). `status` reads them.
  QUEUE    a heavy run (class cpu or gpu) takes one of the class's slots (a lock file the OS releases when its process
           dies, so a crash never leaves a slot held) and starts only when free RAM is over the floor and the CPU is under the
           ceiling; once it saw a busy CPU it waits for cpu_quiet_s of calm. Waiters go in order: leads first, then arrival.
           A run that waited max_wait_s gives up with exit 75 and says why (the slot holders, the RAM, the CPU).
  HIDDEN   a run whose caller has no terminal (every agent) starts with CREATE_NO_WINDOW - never DETACHED_PROCESS, which made
           Windows open a visible console for the child's own children (the 12-01 windows, WARM-HIDDEN bbe15d1f).
  TREE     the run lives in a Job Object that kills every process in it when the job closes: a timeout (exit 124), a cancel or
           this process's own death ends the whole tree - no orphan like the nvidia-smi pollers alive for 4 days.
  STATUS   `status` lists running (slot, agent, command, minutes), waiting, and the last runs.

    python -X utf8 -B tools/b4l_run.py [--agent NAME] [--class light|cpu|gpu] [--timeout S] [--max-wait S] -- <command ...>
    python -X utf8 -B tools/b4l_run.py submit [--agent NAME] [--class cpu|gpu|light] [--timeout S] -- <command ...>
                    (queued: returns at once; the agent gets an ANSWER DM when it ends)
    python -X utf8 -B tools/b4l_run.py log <run id>          (a queued run's output)
    python -X utf8 -B tools/b4l_run.py status [--json]
    python -X utf8 -B tools/b4l_run.py --selftest

The numbers live in <root>/config.json (written with DEFAULTS on first use; the admin's answers set them). The agent is
--agent, else $B4L_AGENT, else the Claude config folder's name (.claude-engine -> engine), else 'unknown'.

REUSE-CHECKED: overload_watchdog, proc_watch and load_shed react AFTER the load (they stop or pause what already runs);
app_hunter._Tree is the Job Object pattern (copied here, kill-on-close); agent_ctl, agy_agents, new_agent and
opencode_agents start agents, and fleet_offload moves compute elsewhere - none queues a command before it starts, gates it on
free RAM and CPU, or records who ran it."""
import json
import math
import os
import re
import shlex
import shutil
import socket
import subprocess
import sys
import threading
import time
import uuid

ROOT = os.environ.get('B4L_RUN_GATE_DIR') or os.path.join(os.path.expanduser('~'), 'B4L', 'run_gate')
DEFAULTS = {
    'slots': {'cpu': 2, 'gpu': 1, 'land': 1},   # heavy runs at once, a class (the admin 12-01 Q2: 1 GPU task at a time); 'land': the landing reserve (12-03)
    'ram_floor_gb': 3.0,                 # a heavy run starts only above this much free RAM (the admin 12-01 Q2: 3 GB)
    'cpu_ceiling_pct': 90.0,             # ... and under this total CPU (the admin 12-01 Q2: 90 %)
    'cpu_quiet_s': 30.0,                 # once a waiter saw the CPU over the ceiling, it waits this long under it
    'max_wait_s': 1800.0,                # then gives up (exit 75) and says why
    'poll_s': 5.0,
    'leads': ['engine', 'site', 'bot'],  # their runs wait in front
}
CLASSES = ('light', 'cpu', 'gpu', 'land')
EXIT_BUSY, EXIT_TIMEOUT = 75, 124
RAM_ESTIMATOR_VERSION = 'ram-demand-v1'
RAM_MIN_SAMPLES = 5          # p90 demand is trusted only after this many completed samples
RAM_SAFETY_BUFFER = 0.25     # 25% headroom on top of the p90 observed peak
NO_WINDOW, NEW_GROUP, BELOW_NORMAL, DETACHED = 0x08000000, 0x00000200, 0x00004000, 0x00000008
CLAUDE_DIRS = {'.claude-engine': 'engine', '.claude-helper': 'engine_helper', '.claude-helper2': 'engine_helper2'}


# CFG-RACE (engine 12-04, row t_261204154635dcab1c; CODEX-VERIFY FAIL on a3cfd02d, b4l_run.py:450): config() records the
# mtime the file had BEFORE it was read, so wait_turn starts its change watch from the caller's own reading. It took its
# first reading on entry, so a slot raise written between the caller's config() and wait_turn's start was never seen.
CFG_SEEN = '_seen_mtime'


def config(root=None):
    root = root or ROOT
    path = os.path.join(root, 'config.json')
    try:
        seen = os.path.getmtime(path)
    except (OSError, ValueError):
        seen = None
    try:
        with open(path, encoding='utf-8') as f:
            got = json.load(f)
    except (OSError, ValueError):
        got = None
    if got is None:
        # ATOMIC (antares on 7c6a5e61, Medium): several gates can find a root cold at once, and a plain 'w' truncates the
        # file a reader is opening - write beside it and replace, so a reader sees the old file or the whole new one.
        os.makedirs(root, exist_ok=True)
        tmp = path + '.new%d' % os.getpid()
        try:
            with open(tmp, 'w', encoding='utf-8') as f:
                json.dump(DEFAULTS, f, indent=1)
            os.replace(tmp, path)
            seen = os.path.getmtime(path)                # CFG-RACE: the watch starts at the file just written
        except OSError:
            try:
                os.unlink(tmp)
            except OSError:
                pass
        got = {}
    out = dict(DEFAULTS, **{k: v for k, v in got.items() if k in DEFAULTS})
    out['slots'] = dict(DEFAULTS['slots'], **(got.get('slots') or {}))
    out[CFG_SEEN] = seen
    return out


def agent_name(arg=None, env=None):
    """who runs this (pure on env): --agent, $B4L_AGENT, the Claude config folder, else 'unknown'"""
    env = os.environ if env is None else env
    if arg:
        return arg
    if env.get('B4L_AGENT'):
        return env['B4L_AGENT']
    base = os.path.basename(str(env.get('CLAUDE_CONFIG_DIR') or '').rstrip('\\/'))
    if base:
        return CLAUDE_DIRS.get(base, base.replace('.claude-', '').replace('.claude', 'claude') or 'claude')
    return 'unknown'


def spawn_flags(cls, tty, nt=None):
    """the creation flags of a run (pure): never DETACHED; hidden unless a person runs it in their own terminal; heavy below
    normal priority; its own process group (a cancel reaches the whole run)"""
    nt = (os.name == 'nt') if nt is None else nt
    if not nt:
        return 0
    f = NEW_GROUP | (0 if tty else NO_WINDOW)
    return f | (BELOW_NORMAL if cls in ('cpu', 'gpu', 'land') else 0)


# ------------------------------------------------------------------------------------------------------ the ledger
# GATE-REDACT (engine 12-06 03:2xZ): a seat's curl passed a bearer token's VALUE on its command line (03:03-03:21Z) and the
# ledger kept it as written (B4L Rule 0.1: a key is handled by its NAME only). A secret in a command line is replaced
# before the ledger or a DM sees it: an auth header, a key or token assignment, a key in a query string, and the
# provider-prefixed shapes of tools/redact_keys.py. Never the 28+ character rule there: a commit sha must stay readable.
_SECRET_RES = (
    re.compile(r'(?i)(authorization\s*:\s*(?:bearer|token|basic)\s+)([^\s"\'\\`]+)'),
    re.compile(r'(?i)((?:x-)?api[-_]?key\s*[:=]\s*)([^\s"\'&\\`]+)'),
    re.compile(r'(?i)([?&](?:api[_-]?key|access_token|token|key|secret)=)([^\s"\'&\\`]+)'),
    re.compile(r'(?i)((?:^|[\s"\'-])(?:[a-z0-9_]*_)?(?:token|secret|password|api_?key)\s*=\s*)([^\s"\'&\\`]+)'),
)


# AUDIT-FIX t_261209134038170d25 #15: mirror of redact_keys._PREFIXED, used ONLY when that module
# cannot be imported - without it a bare prefixed secret failed open into runs.jsonl verbatim.
_PREFIXED_FALLBACK = re.compile(
    r'(?<![A-Za-z0-9_\-])(?:'
    r'sk-[A-Za-z0-9_\-]{16,}'
    r'|gh[pousr]_[A-Za-z0-9_]{16,}'
    r'|xox[baprs]-[A-Za-z0-9\-]{10,}'
    r'|AIza[0-9A-Za-z_\-]{20,}'
    r'|[a-z][a-z0-9]{1,20}-v1_[A-Za-z0-9_\-]{12,}'
    r')(?![A-Za-z0-9_\-])')


def redact_cmd(text):
    """a command line (a string or a list of them) with every secret in it replaced by <REDACTED> (pure)"""
    if isinstance(text, (list, tuple)):
        return [redact_cmd(a) for a in text]
    if not isinstance(text, str) or not text:
        return text
    s = text
    for rx in _SECRET_RES:
        s = rx.sub(lambda m: m.group(1) + '<REDACTED>', s)
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import redact_keys
        s = redact_keys._PREFIXED.sub(lambda m: '<REDACTED>', s)
    except Exception:                                            # noqa: BLE001 - header rules above ran;
        s = _PREFIXED_FALLBACK.sub(lambda m: '<REDACTED>', s)    # fail CLOSED on the prefixed shapes
    return s


def _ledger(root):
    return os.path.join(root, 'runs.jsonl')


def record(root, doc):
    os.makedirs(root, exist_ok=True)
    if isinstance(doc, dict) and 'cmd' in doc:
        doc = dict(doc, cmd=redact_cmd(doc['cmd']))
    line = json.dumps(doc, ensure_ascii=False) + '\n'
    last = None
    for _ in range(20):                                         # a reader holding the file open: try again shortly
        try:
            with open(_ledger(root), 'a', encoding='utf-8') as f:
                f.write(line)
            return
        except OSError as e:
            last = e
            time.sleep(0.05)
    raise last                                                   # a ledger that cannot be written is not a silent lost run


def utc(t=None):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() if t is None else t))


def _join_cmd(argv):
    """the command as the record keeps it (base['cmd']): ONE token quoted only when it holds whitespace, so a program path
    with a space ('C:\\Program Files\\Python312\\python.exe') survives the record and can be split back. A command without
    such a token is byte-identical to the old ' '.join(argv), so historical rows and their keys never move."""
    return ' '.join('"%s"' % t if any(ch.isspace() for ch in t) else t for t in (str(x) for x in argv))


def _split_cmd(cmd):
    """(cmd) -> its tokens, quote-aware: a double- or single-quoted path stays ONE token and its BACKSLASHES survive.

    Not shlex.split: in posix mode it eats the backslashes of a Windows path - `C:\\Program Files\\Python312\\python.exe`
    becomes `C:Program FilesPython312python.exe` - the very fault this splitter exists to fix (antares, DM 91989; the same
    trap sits in the fleet's memory from 11-29). A lone quote is a literal character, never an exception."""
    toks, cur, quote, started = [], [], '', False
    s = str(cmd or '')
    i = 0
    while i < len(s):
        ch = s[i]
        if quote:
            if ch == quote:
                quote = ''
            else:
                cur.append(ch)
        elif ch in '"\'' and not cur:
            quote = ch
            started = True        # AUDIT-FIX (t_261206162004caa4e8, _split_cmd T28): an empty quoted
        elif ch in '"\'' and i + 1 < len(s) and s[i + 1] == ch:
            i += 1                # AUDIT-FIX +1 (CODEX 19:44Z :207): a MID-TOKEN empty pair contributes nothing (shell concatenation: a"" -> a); a lone mid-token quote stays literal (don't)
        elif ch in ('"', "'") and s.find(ch, i + 1) != -1:
            quote = ch            # AUDIT-FIX t_261209134038170d25 #3: a mid-token quote that closes
            started = True        # groups like the shell (--out="a b.txt" is ONE token); with no
                                  # closing quote it stays a literal (don't, above)
        elif ch.isspace():        # token ("" / '') is a token too - started, not cur, gates emission
            if started:
                toks.append(''.join(cur))
                cur, started = [], False
        else:
            cur.append(ch)
            started = True
        i += 1
    if started:
        if quote and not cur:   # AUDIT-FIX (CODEX-VERIFY on e8220d9a65f1): a lone quote char alone is
            cur.append(quote)   # literal (the docstring's promise); with contents it still groups
            # (test_b4l_run_ram round-trip: 'python "x.py -q' -> 'x.py -q', quote consumed)
        toks.append(''.join(cur))
    return toks


def normalise_cmd(cmd):
    """the STABLE ENTRY POINT of a command: which program ran, never the argument that varies with each run.

    QUEUE-DEMAND (antares on 7c6a5e61, row t_261202005831d1c34f): the first four whitespace tokens kept token 4, which for
    'python -m pytest tools/test_x.py' IS the file - so ten one-off pytest runs on ten files each sat alone at n=1,
    ram_estimate answered None and every prediction the Phase 2 shadow record exists to read was null; and
    'python -m pytest -q tools/test_1.py' grouped apart from 'python -m pytest tools/test_1.py -q', so moving a flag split
    one command in two. Two rules, both about the PROGRAM:
      <python> -m <module>   ->  'python -m pytest'                 (one module, whatever its flags or file arguments)
      <python> <script.py>   ->  'python tools/gpu_coin_loop.py'    (the entry script)
    Any other command keeps its program plus its first non-flag word, so 'git status' stays 'git status' and a form this
    function does not name never collapses two different programs into one bucket.

    KEY-CARRIES-NO-ARGUMENT (antares' FREE-REVIEW of 2672b3ab, row t_2612020157461d33fb, 0 High 3 Medium, all this one
    function; forge's fix, row t_261202025457ef26a7): the first version asked `'-m' in toks`, so ANY -m anywhere was read as
    the interpreter's module flag - measured `python tools/gpu_coin_loop.py -m 30` -> 'python -m 30' (the script left the
    key, a module '30' was invented, and two different scripts taking '-m <minutes>' collapsed into one bucket) and
    `git commit -m fix the thing` -> 'git -m fix'. Three rules now, each owned by an assertion:
      - the module flag counts only INSIDE the interpreter's own flags, and only its next token. The interpreter's
        flag walk is not pedantry: measured over the fleet's own proc_watch ledger, 7 of the 11 real recorded commands
        with a -m put a flag before it (`python.exe -X utf8 -B -m pytest ...`), and the review's minimal
        `toks[1:2] == ['-m']` would have keyed all seven as 'python utf8' - re-breaking the grouping this commit fixed.
      - the interpreter itself is normalised to the literal 'python' (it was kept literally, so 'python -m pytest',
        'py -m pytest' and 'C:/Python312/python.exe -m pytest' were three buckets for one family; the fleet passes
        sys.executable, so a seat submitting 'python ...' could never share a bucket with it).
      - a token that starts with '-' is never the entry word of a non-python program ('git status --short' must not
        become 'git --short').
      - a program path with a space is ONE token: the record quotes it (_join_cmd) and this function splits it back
        (_split_cmd), so 'C:\\Program Files\\Python312\\python.exe -X utf8 -B -m pytest a.py' keys 'python -m pytest'
        instead of collapsing every run of that interpreter into 'c:\\program files\\python312\\python.exe' (antares' DM
        91989, measured on the landed 2672b3ab-family fix: four heavy runs, ONE key, so the p90 mixed a GPU loop's peak
        with a pytest's)."""
    raw = [t for t in _split_cmd(cmd) if t]     # the tokens as recorded: the flag walk below needs the real CASE
    toks = [t.lower() for t in raw]
    if not toks:
        return ''
    head = _python_head(toks)                 # 1 normally; 2-4 for an UNQUOTED path with a space (records made before 12-02)
    prog = toks[0]
    # bound for EVERY command, python or not: the flag walk below only runs under `if head:`, so a non-python command
    # always returned before touching any of these - but a reader had to prove that, and one did not (CODEX-VERIFY on
    # d5784d20 read `while i < len(rest)` as reachable with the pair unbound for `git status --short`; measured, it is
    # not: that command keys 'git status' on that same sha). Hoisted so the shape can never become a real crash.
    rest, raw_rest, i = toks[head:], raw[head:], 0
    if head:
        prog = 'python'
        while i < len(rest):
            tok = rest[i]
            if tok == '-m':
                return 'python -m %s' % rest[i + 1] if i + 1 < len(rest) else 'python'
            if tok.endswith('.py'):
                return 'python %s' % tok
            if not tok.startswith('-'):
                return 'python %s' % tok          # an interpreter argument that is no script (e.g. -c's code)
            i += 2 if raw_rest[i] in _PY_VALUE_FLAGS else 1
        return 'python'
    words = [tok for tok in toks[1:] if not tok.startswith('-')]
    return ('%s %s' % (prog, words[0])) if words else prog


# py/python with an optional w (the windowless launchers pythonw, pyw), a version and .exe: CPython's own names.
_PY_PROG_RE = re.compile(r'^(?:python|py)w?[0-9.]*(?:\.exe)?$')
# Only these take a value and swallow the next token. The walk reads them from the RECORDED case on purpose: -X and -W are
# the value flags, while CPython's -x (skip the first source line) and -w (warnings) are boolean - read case-insensitively,
# -X folded into -x and 'python -x script.py' lost its script (CODEX-ANSWER row t_26120203431272f2da, measured on 48b5f900).
_PY_VALUE_FLAGS = ('-X', '-W')


def _is_python(prog):
    """the token names a CPython launcher (python, python3, python3.12, python.exe, py, pyw) - never a script like python_tool.py"""
    base = os.path.basename(str(prog or '').replace('\\', '/')).lower()
    return bool(base) and not base.endswith('.py') and bool(_PY_PROG_RE.match(base))


def _python_head(toks):
    """how many leading tokens name ONE python launcher: 1 normally, 2-4 when an UNQUOTED path holds spaces
    ('C:\\Program Files\\Python312\\python.exe' arrives as ['c:\\program', 'files\\python312\\python.exe']).

    Tried for the interpreter family only, so a non-python program's key is exactly what it was before this change: the
    fleet's 93 recorded `c:/program files/git/usr/bin/bash.exe` rows keep their one bucket. A prefix must look like one
    path (a separator in it), so `env FOO python.exe x.py` is never read as a python program."""
    for k in (1, 2, 3, 4):
        if k > len(toks):
            break
        head = ' '.join(toks[:k])
        if _is_python(head) and (k == 1 or '/' in toks[0] or '\\' in toks[0]):
            return k
    return 0


def ram_estimate(command, cls, completed, min_samples=RAM_MIN_SAMPLES, buffer=RAM_SAFETY_BUFFER):
    """(predicted peak MB or None, sample count) pure estimator over completed runs.
    Groups by (normalised command prefix, class); returns None when there are too few
    samples (caller keeps the fixed RAM floor). p90 of observed peak_mb plus a safety
    buffer, otherwise. Never trains on the run being predicted - the caller passes a
    snapshot of completed runs taken before the prediction."""
    key = (normalise_cmd(command), cls)
    peaks = sorted(float(r.get('peak_mb')) for r in (completed or [])
                   if r.get('peak_mb') is not None and math.isfinite(float(r.get('peak_mb')))
                   and float(r.get('peak_mb')) >= 0
                   and (normalise_cmd(r.get('cmd')), r.get('class')) == key)
    n = len(peaks)
    if n < int(min_samples):
        return None, n
    idx = max(0, min(n - 1, (9 * n + 9) // 10 - 1))   # nearest-rank p90
    return peaks[idx] * (1.0 + float(buffer)), n


# ------------------------------------------------------------------------------------------------------ the slots
class Slot:
    """one of a class's N lock files, held while its run lives (the OS drops the lock when the process ends)"""

    def __init__(self, path, fh):
        self.path, self.fh = path, fh

    def info(self, doc):
        try:
            with open(self.path + '.json', 'w', encoding='utf-8') as f:
                json.dump(doc, f)
        except OSError:
            pass

    def release(self):
        try:
            os.remove(self.path + '.json')
        except OSError:
            pass
        try:
            _unlock(self.fh)
            self.fh.close()
        except (OSError, ValueError):
            pass


def _lock(fh):
    if os.name == 'nt':
        import msvcrt
        fh.seek(0)
        msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
    else:
        import fcntl
        fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)


def _unlock(fh):
    if os.name == 'nt':
        import msvcrt
        fh.seek(0)
        msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)
    else:
        import fcntl
        fcntl.flock(fh.fileno(), fcntl.LOCK_UN)


def slot_paths(root, cls, n):
    d = os.path.join(root, 'slots')
    os.makedirs(d, exist_ok=True)
    cls = os.path.basename(str(cls).replace('\\', '/').rstrip('/')) or 'cls'   # an absolute/relative class never leaves the slots dir
    return [os.path.join(d, '%s_%d.lock' % (cls, i)) for i in range(int(n))]


def take_slot(root, cls, n):
    """a free slot of the class, or None (never waits)"""
    for p in slot_paths(root, cls, n):
        fh = open(p, 'a+')
        try:
            _lock(fh)
        except OSError:
            fh.close()
            continue
        return Slot(p, fh)
    return None


def held(root, cls, n):
    """[the run info of each held slot of the class] (a slot whose lock can be taken is free; its stale info is ignored)"""
    out = []
    for p in slot_paths(root, cls, n):
        fh = open(p, 'a+')
        try:
            _lock(fh)
        except OSError:
            try:
                with open(p + '.json', encoding='utf-8') as f:
                    out.append(json.load(f))
            except (OSError, ValueError):
                out.append({'slot': os.path.basename(p), 'agent': '?'})
            fh.close()
            continue
        _unlock(fh)
        fh.close()
    return out


# ------------------------------------------------------------------------------------------------------ the queue
def _alive(pid):
    # ALIVE-PID (capella row t_2612031955427e471e, engine's finding 9 on cbc85fbb): a missing or empty pid made int(pid)
    # raise inside the broad except, so _alive(None) and _alive('') read True and such a ticket was believed alive.
    # A pid that is no number is no process; only a missing psutil still believes the ticket.
    try:
        pid = int(pid)
    except (TypeError, ValueError):
        return False
    if pid <= 0:
        return False
    try:
        import psutil
    except ImportError:                                         # no psutil: believe the ticket
        return True
    try:
        return psutil.pid_exists(pid)
    except Exception:                                           # noqa: BLE001 - psutil could not read it: believe the ticket
        return True


def ticket_dir(root, cls):
    d = os.path.join(root, 'queue', cls)
    os.makedirs(d, exist_ok=True)
    return d


def ticket_name(lead, t_ns, pid):
    return '%d-%020d-%d.t' % (0 if lead else 1, t_ns, pid)


def head(names, alive=_alive):
    """the first waiting ticket (leads first, then arrival) whose process lives, and the dead ones (pure but for alive)"""
    dead, first = [], None
    for n in sorted(names):
        try:
            pid = int(n.rsplit('-', 1)[1].split('.')[0])
        except (ValueError, IndexError):
            continue
        if not alive(pid):
            dead.append(n)
            continue
        if first is None:
            first = n
    return first, dead


# ------------------------------------------------------------------------------------------------------ the gate
def machine(cpu_sample_s=1.0):
    """(free RAM GB, total CPU %) now"""
    import psutil
    return psutil.virtual_memory().available / 1e9, psutil.cpu_percent(interval=cpu_sample_s)


def gate_ok(free_gb, cpu_pct, cfg, calm_since, now):
    """(may start, calm_since, why not) (pure): RAM over the floor and CPU under the ceiling; after a busy reading
    (calm_since 'busy') the CPU must stay under it for cpu_quiet_s"""
    if free_gb < cfg['ram_floor_gb']:
        # AUDIT-FIX t_261209134038170d25 #18: RAM-low must not preserve a stale calm_since over a
        # simultaneous over-ceiling CPU reading - that reading is 'busy' wherever it is seen.
        return False, ('busy' if cpu_pct >= cfg['cpu_ceiling_pct'] else calm_since), \
            'free RAM %.1f GB under the %.1f GB floor' % (free_gb, cfg['ram_floor_gb'])
    if cpu_pct >= cfg['cpu_ceiling_pct']:
        return False, 'busy', 'CPU %.0f %% over the %.0f %% ceiling' % (cpu_pct, cfg['cpu_ceiling_pct'])
    if calm_since is None:
        return True, None, ''
    if calm_since == 'busy':
        return False, now, 'CPU calm for 0 of %.0f s' % cfg['cpu_quiet_s']
    if now - calm_since < cfg['cpu_quiet_s']:
        return False, calm_since, 'CPU calm for %.0f of %.0f s' % (now - calm_since, cfg['cpu_quiet_s'])
    return True, calm_since, ''


# LAND-SLOT-CAP (engine 12-10, row t_2612101523410cd451): landing speed is the fleet's bottleneck and on 12-10 one helper's
# three ready_post runs held ALL 3 land slots twice (12:33Z and 15:22Z, each waiting 305 s against "all 3 land slot(s)
# held"), so every other READY - engine's and the seats' - waited 30-50 min. A land run of an agent that already holds this
# many land slots never takes another, even when one is free, and yields its turn in the land line so the next agent's run
# takes the free slot. Every other class keeps its own rule.
LAND_PER_AGENT = 2


def wait_turn(root, cls, cfg, agent, max_wait, log=None, read=machine, clock=time.time, sleep=time.sleep, lead=None):
    """(slot, waited seconds, '') once this run may start, or (None, waited, why) after max_wait.
    QUEUED-IS-LEAD (engine 12-03 4:3x PM local, row t_261203211827de0cd8): lead=True puts the ticket in the leads' line. A run
    pueue started has already waited its turn in the queue, and while it waits here it HOLDS one of pueue's group slots: two
    engine_helper2 ready_posts (queue tasks 312/313) sat in the '1-' line 60+ min while the builders' direct runs ('0-', leads)
    kept arriving, and every queued sim behind them (the live-tag stop re-runs) waited too."""
    log = log or (lambda s: None)
    tdir = ticket_dir(root, cls)
    # LIVE-CFG (engine 12-04, row t_261204012747110505): a waiter re-reads config.json when its mtime changes, so a slot or
    # threshold change reaches the runs already in line. 12-04 01:22Z: cpu slots 2 -> 4 started none of the 14 waiters (each
    # held the cfg it read on arrival, saw 'all 2 cpu slot(s) held' and gave up at max_wait). Only an existing file that
    # changed is read: a pure caller passing its own cfg with no file keeps it.
    # CFG-RACE: a cfg from config() carries the mtime it read (CFG_SEEN), and the watch starts there; a caller's own cfg
    # (no CFG_SEEN) starts from the file as it is now, so an unchanged file never replaces it.
    cfg_path = os.path.join(root, 'config.json')
    if CFG_SEEN in cfg:
        cfg_mtime = cfg[CFG_SEEN]
    else:
        try:
            cfg_mtime = os.path.getmtime(cfg_path)
        except (OSError, ValueError):
            cfg_mtime = None
    me = ticket_name((agent in cfg['leads']) if lead is None else lead, time.time_ns(), os.getpid())
    open(os.path.join(tdir, me), 'w').close()
    t0, calm, why, said = clock(), None, '', 0.0
    last_free, last_cpu = None, None
    try:
        while True:
            try:
                m = os.path.getmtime(cfg_path)
            except (OSError, ValueError):
                m = None
            if m is not None and m != cfg_mtime:
                cfg_mtime, cfg = m, config(root)
            first, dead = head(os.listdir(tdir))
            for d in dead:
                try:
                    os.remove(os.path.join(tdir, d))
                except OSError:
                    pass
            if first == me:
                free, cpu = read()
                last_free, last_cpu = free, cpu
                ok, calm, why = gate_ok(free, cpu, cfg, calm, clock())
                if ok:
                    n = cfg['slots'].get(cls, 1)
                    mine = ([h for h in held(root, cls, n) if h.get('agent') == agent]
                            if cls == 'land' and agent and agent != 'unknown' else [])   # LAND-SLOT-CAP: land only
                    if mine and len(mine) >= LAND_PER_AGENT:
                        why = ('%s already holds %d of the %d land slot(s) (LAND-PER-AGENT %d): waiting for one of its '
                               'own to end - the free slot(s) go to the next agent'
                               % (agent, len(mine), n, LAND_PER_AGENT))
                        # YIELD (LAND-SLOT-CAP): the land line starts its HEAD only, so a capped head that simply did not
                        # take the slot would block the very run this cap protects. This run goes to the back of its own
                        # line and the next agent's ticket becomes the head and takes the free slot. It is re-done on
                        # every pass on purpose: the head is re-read each poll, and a single move could be undone by a
                        # ticket that arrived behind us meanwhile.
                        try:
                            os.remove(os.path.join(tdir, me))
                        except OSError:
                            pass
                        # NON-LEAD on purpose: a lead that yields must fall behind the seats' tickets too, or its
                        # same-flag name keeps it head of the single land line and the free slot idles until it times
                        # out (engine's PHONE-REVIEW, 12-10; the RED test is test_a_capped_lead_yields_behind_a_seats_ticket).
                        me = ticket_name(False, time.time_ns(), os.getpid())
                        open(os.path.join(tdir, me), 'w').close()
                    else:
                        slot = take_slot(root, cls, n)
                        if slot:
                            return slot, clock() - t0, '', last_free, last_cpu
                        why = 'all %d %s slot(s) held: %s' % (n, cls, ', '.join(
                            '%s (%s)' % (h.get('agent'), str(h.get('cmd'))[:40]) for h in held(root, cls, n)))
            else:
                why = 'in line behind %s' % (first or '?')
            waited = clock() - t0
            if waited >= max_wait:
                return None, waited, why, last_free, last_cpu
            if waited - said >= 60:
                log('RUN-GATE: waiting %.0f s (%s)' % (waited, why))
                said = waited
            sleep(cfg['poll_s'])
    finally:
        try:
            os.remove(os.path.join(tdir, me))
        except OSError:
            pass


# LIGHT-DEMOTE (row t_26120323461502f847, engine 12-03 23:45Z): a --class light run skips the cpu queue BY DESIGN and
# starts at NORMAL, which was right while light meant "a test, a land, minutes". Then 4 study sims ran an hour under light
# at NORMAL beside BELOW_NORMAL sims, took the CPU and starved the live-page feeds (load_shed paused loop_v2_tick,
# live_stale 11 of 41). So a light run STILL GOING after LIGHT_DEMOTE_S drops its whole tree to BELOW_NORMAL - the child
# now, and any new descendant on each DEMOTE_EVERY_S pass while it lives. A light run under the delay is never touched.
LIGHT_DEMOTE_S = 120.0
DEMOTE_EVERY_S = 30.0


# ------------------------------------------------------------------------------------------------------ the tree
class Tree:
    """a child and everything it starts, in a Job Object that kills them all when it closes (Windows); its own process group
    elsewhere"""

    def __init__(self, argv, flags, **kw):
        self.job = None
        self.k32 = None
        if os.name == 'nt':
            import ctypes
            self.k32 = ctypes.windll.kernel32
            job = self.k32.CreateJobObjectW(None, None)
            if job and self._kill_on_close(job):
                self.job = job
        self.p = subprocess.Popen(argv, creationflags=flags, **({} if os.name == 'nt' else {'start_new_session': True}), **kw)
        if self.job:
            handle = getattr(self.p, '_handle', None)
            if not (handle and self.k32.AssignProcessToJobObject(self.job, int(handle))):
                self.k32.CloseHandle(self.job)
                self.job = None

    def _kill_on_close(self, job):
        import ctypes
        from ctypes import wintypes

        class BASIC(ctypes.Structure):
            _fields_ = [('PerProcessUserTimeLimit', ctypes.c_int64), ('PerJobUserTimeLimit', ctypes.c_int64),
                        ('LimitFlags', wintypes.DWORD), ('MinimumWorkingSetSize', ctypes.c_size_t),
                        ('MaximumWorkingSetSize', ctypes.c_size_t), ('ActiveProcessLimit', wintypes.DWORD),
                        ('Affinity', ctypes.c_size_t), ('PriorityClass', wintypes.DWORD), ('SchedulingClass', wintypes.DWORD)]

        class IO(ctypes.Structure):
            _fields_ = [(n, ctypes.c_uint64) for n in ('r', 'w', 'o', 'rb', 'wb', 'ob')]

        class EXTENDED(ctypes.Structure):
            _fields_ = [('BasicLimitInformation', BASIC), ('IoInfo', IO), ('ProcessMemoryLimit', ctypes.c_size_t),
                        ('JobMemoryLimit', ctypes.c_size_t), ('PeakProcessMemoryUsed', ctypes.c_size_t),
                        ('PeakJobMemoryUsed', ctypes.c_size_t)]
        info = EXTENDED()
        info.BasicLimitInformation.LimitFlags = 0x2000                             # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
        return bool(self.k32.SetInformationJobObject(job, 9, ctypes.byref(info), ctypes.sizeof(info)))

    def kill(self):
        if self.job:
            self.k32.TerminateJobObject(self.job, 1)
        elif self.p.poll() is None:
            if os.name == 'nt':
                subprocess.run(['taskkill', '/T', '/F', '/PID', str(self.p.pid)], capture_output=True, creationflags=NO_WINDOW)
            else:
                import signal
                try:
                    os.killpg(self.p.pid, signal.SIGKILL)
                except OSError:
                    pass

    def close(self):
        if self.job:
            self.k32.CloseHandle(self.job)
            self.job = None


def std_handles():
    """stdin/stdout/stderr for the child: this process's own streams, or DEVNULL where one is missing (pythonw)"""
    out = {}
    for name, stream in (('stdin', sys.stdin), ('stdout', sys.stdout), ('stderr', sys.stderr)):
        try:
            stream.flush() if name != 'stdin' else None
        except (AttributeError, ValueError, OSError):
            pass                                   # a flush that fails (a dead pipe) does not lose a valid fd
        try:
            out[name] = stream.fileno()
        except (AttributeError, ValueError, OSError):
            out[name] = subprocess.DEVNULL
    return out


def peak_watch(pid, out, stop, every=2.0):
    """out['peak_mb']: the most RAM the whole tree held at once, read every `every` s until stop is set"""
    try:
        import psutil
        root = psutil.Process(pid)
    except Exception:                                           # noqa: BLE001
        return
    while not stop.is_set():
        try:
            procs = [root] + root.children(recursive=True)
            mb = sum(p.memory_info().rss for p in procs if p.is_running()) / 1e6
            out['peak_mb'] = max(out.get('peak_mb', 0.0), round(mb, 1))
            out['procs'] = max(out.get('procs', 0), len(procs))
        except Exception:                                       # noqa: BLE001 - the tree ended between two reads
            pass
        stop.wait(every)


def _demote(pid):
    """put one process at BELOW_NORMAL - psutil first, else the Win32 call; True when it was set, never raises"""
    if pid is None:      # AUDIT-FIX (_demote T37): psutil.Process(None) is the CURRENT process - a missing pid demotes nothing
        return False
    try:
        import psutil
        psutil.Process(pid).nice(psutil.BELOW_NORMAL_PRIORITY_CLASS if os.name == 'nt' else 10)
        return True
    except Exception:                                           # noqa: BLE001 - a process that ended is not an error
        pass
    if os.name != 'nt':
        return False
    try:
        import ctypes
        k32 = ctypes.windll.kernel32
        handle = k32.OpenProcess(0x0200, False, int(pid))       # PROCESS_SET_INFORMATION
        if not handle:
            return False
        try:
            return bool(k32.SetPriorityClass(handle, BELOW_NORMAL))
        finally:
            k32.CloseHandle(handle)
    except Exception:                                           # noqa: BLE001
        return False


def demote_watch(pid, stop, delay=None, every=None):
    """LIGHT-DEMOTE: after `delay` s put the light run's tree at BELOW_NORMAL, then keep new descendants there.

    psutil names the child and every descendant now; without psutil only the child is set, and Windows passes a parent's
    priority class to children born after it (the descendants it already had keep theirs - the accepted limit).
    """
    delay = LIGHT_DEMOTE_S if delay is None else delay
    every = DEMOTE_EVERY_S if every is None else every
    if stop.wait(delay):
        return
    try:
        import psutil
    except ImportError:
        psutil = None
    while not stop.is_set():
        pids = [pid]
        if psutil is not None:
            try:
                root = psutil.Process(pid)
                pids = [root.pid] + [p.pid for p in root.children(recursive=True)]
            except Exception:                                   # noqa: BLE001 - the run ended between two passes
                return
        for one in pids:
            _demote(one)
        stop.wait(every)


def _cwd_or_empty():
    """telemetry cwd: '' when the cwd was deleted under us (T68) - informational only, never crash a run for it"""
    try:
        return os.getcwd()
    except OSError:
        return ''


# ------------------------------------------------------------------------------------------------------ one run
def run(argv, agent=None, cls='light', timeout=None, max_wait=None, root=None, log=None, read=machine, or_queue=False,
        queued=False):
    """run argv through the gate -> its exit code (75 busy, 124 timeout); or_queue: busy past max_wait queues it instead;
    queued: pueue started this run (inner), so it waits in the leads' line (QUEUED-IS-LEAD)"""
    root = root or ROOT
    log = log or (lambda s: print(s, file=sys.stderr, flush=True))
    cfg = config(root)
    agent = agent_name(agent)
    cls = cls if cls in CLASSES else 'cpu'
    cls = route_class(cls, argv)                     # LAND-RESERVE: a landing step takes the reserve slot, not a batch's cpu slot
    rid = uuid.uuid4().hex[:12]
    base = {'id': rid, 'agent': agent, 'class': cls, 'cmd': _join_cmd(argv)[:400], 'cwd': _cwd_or_empty(), 'pid': os.getpid(),
            'session': os.environ.get('CLAUDE_CODE_SESSION_ID', '')[:12]}
    slot, waited = None, 0.0
    free_gb = cpu_pct = predicted_mb = sample_count = None
    # RUN-NESTED (site 92666, measured on her 12-02 14:48-14:51Z): the Bash hook wraps a command holding pytest/--selftest in
    # a class-cpu run; when that command itself calls `b4l_run.py --class cpu`, the outer run sat on one slot doing nothing
    # while the inner one waited for the other - with a long job on it the whole laptop stood still (5 waiting). A run that
    # finds an outer run OF ITS OWN CLASS in its env is part of that run (as any child process of it is): no slot, no wait;
    # its start line says `in: <outer id>`. Another class still takes its own slot (a gpu run inside a cpu run waits for
    # the card), so the GPU limit of 1 holds.
    outer, outer_cls = os.environ.get('B4L_RUN_ID', ''), os.environ.get('B4L_RUN_CLASS', '')
    # LAND-RESERVE: a cpu run inside a landing run (the lander's own test plan) is part of that landing: it takes no cpu slot
    nested = bool(outer) and (outer_cls == cls or (outer_cls == 'land' and cls == 'cpu')) and cls != 'light'
    if nested:
        base['in'] = outer
        log('RUN-GATE: inside run %s (class %s) - no second slot, it runs now' % (outer, cls))
    if cls != 'light' and not nested:
        mw = cfg['max_wait_s'] if max_wait is None else float(max_wait)
        slot, waited, why, free_gb, cpu_pct = wait_turn(root, cls, cfg, agent, mw, log=log, read=read, lead=True if queued else None)
        completed = [r for r in runs(root) if r.get('ev') == 'end' and r.get('peak_mb') is not None]
        try:
            predicted_mb, sample_count = ram_estimate(base['cmd'], cls, completed)
        except Exception:
            if slot:
                slot.release()                                    # RUN-SLOT-LEASE: release before the main try/finally owns it
            raise
        if slot is None:
            record(root, dict(base, ev='busy', at=utc(), waited=round(waited, 1), why=why,
                              free_gb=free_gb, cpu_pct=cpu_pct, predicted_mb=predicted_mb,
                              estimator=RAM_ESTIMATOR_VERSION, samples=sample_count))
            if or_queue:
                log('RUN-GATE: machine busy for %.0f s (%s) - the command is QUEUED, not run now.' % (waited, why))
                submit(argv, agent=agent, cls=cls, timeout=timeout, root=root, out=log)
                return EXIT_BUSY
            log('RUN-GATE: machine busy - waited %.0f s and did not start (%s). Do other work and try again later.' % (waited, why))
            return EXIT_BUSY
    t0 = time.time()
    start = dict(base, ev='start', at=utc(t0), waited=round(waited, 1))
    if free_gb is not None:
        start.update(free_gb=free_gb, cpu_pct=cpu_pct, predicted_mb=predicted_mb,
                     estimator=RAM_ESTIMATOR_VERSION, samples=sample_count)
    record(root, start)
    try:
        if slot:
            slot.info(dict(start, slot=os.path.basename(slot.path)))
    except Exception:
        if slot:
            slot.release()                                    # RUN-SLOT-LEASE: release before the main try/finally owns it
        raise
    tty = False
    try:
        tty = sys.stdout.isatty()
    except (AttributeError, ValueError):
        pass
    meas, stop, how, code = {}, threading.Event(), 'exit', None
    tree = None
    try:
        # the caller's own handles, passed on by name: a child started CREATE_NO_WINDOW gets a hidden console of its own, and
        # without them its output went there instead of to the agent that asked (the first selftest: 4 of 11 lost their output)
        child_env = dict(os.environ, B4L_RUN_ID=rid if not nested else outer, B4L_RUN_CLASS=cls)   # RUN-NESTED
        tree = Tree(argv, spawn_flags(cls, tty), env=child_env, **std_handles())
        threading.Thread(target=peak_watch, args=(tree.p.pid, meas, stop), daemon=True).start()
        if cls == 'light':                                  # LIGHT-DEMOTE: only a light run loses its NORMAL priority
            threading.Thread(target=demote_watch, args=(tree.p.pid, stop), daemon=True).start()
        try:
            code = tree.p.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            how = 'timeout'
            tree.kill()
            try:
                tree.p.wait(10)
            except subprocess.TimeoutExpired:
                pass
            code = EXIT_TIMEOUT
            log('RUN-GATE: timeout after %.0f s - the whole tree was ended' % float(timeout))
        except KeyboardInterrupt:
            how = 'cancel'
            tree.kill()
            code = 130
    except OSError as e:
        how, code = 'no start: %s' % str(e)[:120], 127
        log('RUN-GATE: could not start: %s' % e)
    finally:
        stop.set()
        if tree:
            tree.close()                                        # kill-on-close: any process the run left behind ends here
        record(root, dict(base, ev='end', at=utc(), secs=round(time.time() - t0, 1), exit=code, how=how,
                          peak_mb=meas.get('peak_mb'), procs=meas.get('procs')))
        if slot:
            slot.release()
    return code


# ------------------------------------------------------------------------------------------------------ submit
# RUN-GATE-SUBMIT (the admin 12-01 ~4:4x PM local, Q5: "the agent get alert when the task is done and he dont wait and take
# the next task insted of waitting 30minutes just to been told the machine is busy"): `submit` hands the run to pueue (the
# queue daemon, pueue 4.0.5 in ~/B4L/tools_ext/pueue; tried 12-01 on this laptop: a hidden daemon opens no window for its
# tasks and `pueue kill` ends a task's whole tree) and returns at once. pueue keeps a group a class (cpu 2, gpu 1, light 6)
# and starts the run when its group has room; the run inside still passes this gate (RAM, CPU, record, Job Object), and
# when it ends the agent gets an ANSWER DM with the exit and the command that prints its output.
PUEUE_DIR = os.environ.get('B4L_PUEUE_DIR') or os.path.join(os.path.expanduser('~'), 'B4L', 'tools_ext', 'pueue')
PUEUE_PORT = os.environ.get('B4L_PUEUE_PORT') or '6924'
LIGHT_PARALLEL = 6
# RUN-GATE-WATCHDOG (engine 12-10, row t_2612101210304dc172): 12-10 11:57Z the daemon answered nothing for 8 min at 0 % CPU
# and every land, READY and test of the fleet waited; ensure_daemon then tried a SECOND daemon on every call, which died on
# the stale pid file. ensure_daemon is the watchdog now: two silent probes restart the daemon by the pid it recorded (only
# this root's), the stale pid files are dropped first, the groups are resumed and a run pueue ended Killed whose process is
# gone is queued again - one line per action in <root>/watchdog.log. The state stays small: a finished task's log is copied
# to <root>/archive/<id>.log and the task leaves the list every half hour once it is older than 4 h.
PROBE_TIMEOUT_S = 20.0                    # one status probe; the same bound the 11:57Z hang needed
PROBE_GAP_S = 1.0                         # between the two probes that make a hang
WATCHDOG_LOG = 'watchdog.log'
# STATE-SIZE (measured on the live gate 13:2xZ: 75 finished tasks = 950 KB, 12.7 KB a task - pueue stores the whole
# client environment with every task): at ~40 tasks an hour a 24 h keep is ~12 MB, so the keep is 4 h (~2 MB) and the
# pass runs every 30 min; a finished run's log still answers `b4l_run.py log <id>` from archive/. B4L_RUN_GATE_KEEP_H
# and B4L_RUN_GATE_ARCHIVE_MIN tune them without an edit.
ARCHIVE_KEEP_S = float(os.environ.get('B4L_RUN_GATE_KEEP_H') or 4) * 3600.0
ARCHIVE_EVERY_S = float(os.environ.get('B4L_RUN_GATE_ARCHIVE_MIN') or 30) * 60.0
INNER_MAX_WAIT_S = 6 * 3600.0             # a submitted run waits for the gate inside pueue; nobody is blocked meanwhile
BREAKAWAY = 0x01000000                    # CREATE_BREAKAWAY_FROM_JOB: the daemon outlives the tool call that started it


def free_port():
    """a port the OS calls free right now (bound, then released; the daemon binds it a moment later)"""
    s = socket.socket()
    try:
        s.bind(('127.0.0.1', 0))
        return str(s.getsockname()[1])
    finally:
        s.close()


def pueue_conf(root):
    """the daemon's config file under <root>/pueue (written when missing or different).

    HERMETIC (antares on 9ea83efa, row t_261201234236cac916): every root used to get port 6924, the LIVE gate's, so a temp
    root's `pueue status` was answered by the live daemon: the selftest then queued its plants behind the fleet's real
    runs (13 of 14 cold, 14 of 14 warm) and wrote their env into the live state file. A root other than ROOT keeps its own
    free port in <root>/pueue/port, so only its own daemon can answer it."""
    d = os.path.join(root, 'pueue')
    os.makedirs(os.path.join(d, 'state'), exist_ok=True)
    path = os.path.join(d, 'pueue.yml')
    port = os.environ.get('B4L_PUEUE_PORT') or ''
    if not port:
        if os.path.abspath(root) == os.path.abspath(ROOT):
            port = PUEUE_PORT
        else:
            pf = os.path.join(d, 'port')
            try:
                port = open(pf, encoding='utf-8').read().strip()
            except OSError:
                port = ''
            if not port.isdigit():
                port = free_port()
                with open(pf, 'w', encoding='utf-8') as f:
                    f.write(port)
    body = ('shared:\n  pueue_directory: "%s"\n  use_unix_socket: false\n  host: "127.0.0.1"\n  port: "%s"\n'
            % (os.path.join(d, 'state').replace('\\', '/'), port))
    try:
        same = open(path, encoding='utf-8').read() == body
    except OSError:
        same = False
    if not same:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(body)
    return path


def pueue(root, *args, timeout=60, env=None):
    """(rc, output) of one pueue client call against this root's daemon (hidden, never raises); env: the caller's
    environment for this call (a submitted task's env is what the daemon stores, see task_env)"""
    try:
        r = subprocess.run([os.path.join(PUEUE_DIR, 'pueue.exe' if os.name == 'nt' else 'pueue'), '-c', pueue_conf(root)]
                           + [str(a) for a in args], capture_output=True, text=True, timeout=timeout,
                           creationflags=NO_WINDOW if os.name == 'nt' else 0, env=env)
        if r.returncode == 0:
            return r.returncode, (r.stdout or '')          # a success's output is stdout alone (queued_now parses it)
        return r.returncode, (r.stdout or '') + (r.stderr or '')   # a failure's output carries the diagnostics
    except (OSError, subprocess.TimeoutExpired) as e:
        return 1, str(e)


def _watchdog_lock(root, wait_s=10.0):
    """the restart is one caller's at a time: two gate calls that both find a silent daemon must not start two of them.
    -> an open, locked handle (unlock+close it), or None when another caller held it for `wait_s`"""
    path = os.path.join(root, 'pueue', 'watchdog.lock')
    t0 = time.time()
    while True:
        try:
            fh = open(path, 'a+')
        except OSError:
            return None
        try:
            _lock(fh)
            return fh
        except OSError:
            fh.close()
            if time.time() - t0 >= wait_s:
                return None
            time.sleep(0.25)


def ensure_daemon(root, cfg, wait_s=15.0):
    """the queue daemon answers, its groups exist with the config's room -> '' or why not.

    RUN-GATE-WATCHDOG: this is the gate's health check too - one silent probe is a slow machine, two in a row are a hang:
    the daemon is killed by the pid this root recorded (only this root's), the stale pid files are dropped, it is started
    again, the groups are resumed and a run pueue ended Killed whose process is gone is queued again. No second job."""
    rc, out = pueue(root, 'status', '--json', timeout=PROBE_TIMEOUT_S)
    if rc != 0:                                     # one slow answer is not a hang
        time.sleep(PROBE_GAP_S)
        rc, out = pueue(root, 'status', '--json', timeout=PROBE_TIMEOUT_S)
    if rc != 0:
        lock = _watchdog_lock(root)                  # one restarter at a time: never a second daemon
        if lock is None:
            return 'the queue daemon is being restarted by another gate call'
        try:
            rc, out = pueue(root, 'status', '--json', timeout=PROBE_TIMEOUT_S)   # it may be up already
            if rc != 0:
                pid = daemon_pid(root) or running_daemon(root)
                if pid:
                    watch_line(root, 'the daemon (pid %d) answered nothing twice; restarting it' % pid)
                    stop_daemon(root, timeout=5.0, pid=pid)      # kills only this root's pueued, never by image name
                else:
                    watch_line(root, "no daemon answered and none of this root's is alive; starting one")
                drop_stale_pids(root)                    # a stale pid file is what made the 12:05Z restart die
                exe = os.path.join(PUEUE_DIR, 'pueued.exe' if os.name == 'nt' else 'pueued')
                if not os.path.isfile(exe):
                    return 'no queue daemon at %s' % exe
                flags = (NO_WINDOW | NEW_GROUP) if os.name == 'nt' else 0
                log = open(os.path.join(root, 'pueue', 'pueued.log'), 'ab')
                for extra in ((BREAKAWAY,) if os.name == 'nt' else ()) + (0,):
                    try:
                        p = subprocess.Popen([exe, '-c', pueue_conf(root)], creationflags=flags | extra, stdin=subprocess.DEVNULL,
                                             stdout=log, stderr=log, close_fds=True)
                        try:                                # SHUTDOWN-NOHANG: stop_daemon ends a client that hangs
                            with open(os.path.join(root, 'pueue', 'pueued.pid'), 'w', encoding='utf-8') as f:
                                f.write(str(p.pid))
                        except OSError:
                            pass
                        break
                    except OSError:
                        continue                                # a job that forbids breakaway: start it inside
                t0 = time.time()
                while time.time() - t0 < wait_s:
                    rc, out = pueue(root, 'status', '--json', timeout=PROBE_TIMEOUT_S)
                    if rc == 0:
                        break
                    time.sleep(0.5)
                if rc != 0:
                    why = 'the queue daemon did not answer after the watchdog restarted it: %s' % out[-200:]
                    raise_incident(root, why)
                    return why
                st = gate_status(root)               # a restarted daemon may leave them paused, and its dead runs Killed
                resume_groups(root, cfg, st)
                requeue_killed(root, st)
        finally:
            if lock is not None:
                try:
                    _unlock(lock)
                except OSError:
                    pass
                lock.close()
    maybe_archive(root)
    try:
        have = set((json.loads(out).get('groups') or {}).keys())
    except ValueError:
        have = set()
    room = dict(cfg['slots'], light=LIGHT_PARALLEL)
    for g, n in room.items():
        if g not in have:
            pueue(root, 'group', 'add', g, '--parallel', n)
        else:
            pueue(root, 'parallel', n, '--group', g)
    return ''


def stop_daemon(root, timeout=30.0, pid=None):
    """Stop this root's queue daemon; a shutdown client that does not answer in `timeout` is killed by the pid this
    module recorded when it started that daemon. Returns a line for the caller's output ('' when the client answered).

    SHUTDOWN-NOHANG (site 12-04, row t_261204001405faf11a; measured on engine's lander 03:59:37Z): under a 100 % CPU
    lander `pueue.exe -c <TEMP>\\run_gate_*\\pueue\\pueue.yml shutdown` ran past its 30 s, its TimeoutExpired escaped
    the selftest and the check went RED with every plant green - cleanup must never fail the check. It must also never
    kill a daemon by image name (the LIVE gate's pueued answers to the same name): only the pid written at this root's
    own start, and only while that pid is still a pueued serving THIS root's config - a stale pid may be reused."""
    exe = os.path.join(PUEUE_DIR, 'pueue.exe' if os.name == 'nt' else 'pueue')
    pidfile = os.path.join(root, 'pueue', 'pueued.pid')

    def kill_ours(why):
        want = pid
        if want is None:
            try:
                with open(pidfile, encoding='utf-8') as f:
                    want = int(f.read().strip())
            except (OSError, ValueError):
                return 'shutdown %s: no daemon pid was recorded' % why
        if not is_our_daemon(want, root):
            _drop_file(pidfile)
            return 'shutdown %s: daemon pid %d was not this root\'s pueued (left alone)' % (why, want)
        if os.name == 'nt':                     # the daemon's own tasks are its children: end the tree
            try:                                # AUDIT-FIX t_261209134038170d25 #6: bounded and never
                subprocess.run(['taskkill', '/T', '/F', '/PID', str(want)], capture_output=True,
                               creationflags=NO_WINDOW, timeout=10)   # raises out of stop_daemon
            except (OSError, subprocess.TimeoutExpired):
                pass
        else:
            try:
                os.kill(want, 9)
            except OSError:
                pass
        _drop_file(pidfile)
        return 'shutdown %s: daemon pid %d killed' % (why, want)

    try:
        r = subprocess.run([exe, '-c', pueue_conf(root), 'shutdown'], capture_output=True, timeout=timeout,
                           creationflags=NO_WINDOW if os.name == 'nt' else 0)
    except (OSError, subprocess.TimeoutExpired) as e:
        return kill_ours('did not answer in %ds (%s)' % (timeout, str(e)[:80]))
    if r.returncode == 0:
        try:
            os.remove(pidfile)
        except OSError:
            pass
        return ''
    return kill_ours('was refused (rc %d)' % r.returncode)


def is_our_daemon(pid, root):
    """True when `pid` is a live pueued started with THIS root's config (a stale pid file may be reused by any process)"""
    try:
        import psutil
        proc = psutil.Process(int(pid))
        cfg = os.path.normcase(os.path.abspath(pueue_conf(root)))
        return (proc.name() or '').lower().startswith('pueued') and cfg in [
            os.path.normcase(os.path.abspath(str(a))) for a in (proc.cmdline() or [])]
    except Exception:                       # noqa: BLE001 - a gone pid is the answer, not an error
        return False


def _drop_file(path):
    try:
        os.remove(path)
    except OSError:
        pass


def daemon_pid(root):
    """the pid our start recorded for this root's daemon, while that process really is this root's pueued; a file whose
    pid is gone or was reused is removed here (a second daemon must never stand on a stale pid)"""
    pidfile = os.path.join(root, 'pueue', 'pueued.pid')
    try:
        with open(pidfile, encoding='utf-8') as f:
            pid = int(f.read().strip())
    except (OSError, ValueError):
        return None
    if is_our_daemon(pid, root):
        return pid
    _drop_file(pidfile)
    return None


def running_daemon(root):
    """the pid of a live pueued serving this root's config even when our pid file is missing (one started by hand)"""
    try:
        import psutil
    except ImportError:
        return None
    cfg = os.path.normcase(os.path.abspath(pueue_conf(root)))
    for p in psutil.process_iter(['name', 'cmdline']):
        try:
            if (p.info.get('name') or '').lower().startswith('pueued') and cfg in [
                    os.path.normcase(os.path.abspath(str(a))) for a in (p.info.get('cmdline') or [])]:
                return p.pid
        except (psutil.Error, OSError):
            continue
    return None


def drop_stale_pids(root):
    """the two pid files a restart leaves behind: ours (<root>/pueue/pueued.pid) and pueue's own
    (<root>/pueue/state/pueue.pid - 'Failed to create pid file' in pueued.log while it is stale). A live pid is kept."""
    if daemon_pid(root) is None:
        _drop_file(os.path.join(root, 'pueue', 'pueued.pid'))
    theirs = os.path.join(root, 'pueue', 'state', 'pueue.pid')
    try:
        with open(theirs, encoding='utf-8') as f:
            pid = int(f.read().strip())
    except (OSError, ValueError):
        return
    if not _alive(pid):
        _drop_file(theirs)


def watch_line(root, msg):
    """RUN-GATE-WATCHDOG: one line per action, on stdout and in <root>/watchdog.log (the fleet's next reader finds WHY)"""
    line = '%s %s' % (utc(), msg)
    print(line, flush=True)
    try:
        with open(os.path.join(root, WATCHDOG_LOG), 'a', encoding='utf-8') as f:
            f.write(line + '\n')
    except OSError:
        pass


def gate_status(root):
    """the daemon's own status document, {} when it cannot be read"""
    rc, out = pueue(root, 'status', '--json', timeout=PROBE_TIMEOUT_S)
    if rc != 0:
        return {}
    try:
        return json.loads(out) or {}
    except ValueError:
        return {}


def task_result(task):
    """(kind, result) of a pueue task: ('Done', 'Killed') for {'Done': {'result': 'Killed'}}, ('Running', '') ..."""
    st = task.get('status') or {}
    if isinstance(st, dict) and st:
        kind = next(iter(st))
        body = st.get(kind)
        return kind, ((body or {}).get('result', '') if isinstance(body, dict) else '')
    return str(st), ''


def task_spec(task):
    """the spec id a task's command carries (`--inner <root>/specs/<id>.json`): the one fact a live process still shows"""
    m = _re.search(r'specs[\\/]([^"\\/]+)\.json', str(task.get('command') or ''))
    return m.group(1) if m else ''


def live_specs():
    """every spec id a live process carries; empty without psutil (then nothing is ever re-queued: no double run)"""
    try:
        import psutil
    except ImportError:
        return set()
    out = set()
    for p in psutil.process_iter(['cmdline']):
        try:
            for a in p.info.get('cmdline') or ():
                m = _re.search(r'specs[\\/]([^"\\/]+)\.json', str(a))
                if m:
                    out.add(m.group(1))
        except (psutil.Error, OSError):
            continue
    return out


def cancelled_ids(root):
    try:
        with open(os.path.join(root, 'cancelled.json'), encoding='utf-8') as f:
            return set(str(x) for x in (json.load(f) or []))
    except (OSError, ValueError):
        return set()


def mark_cancelled(root, ids):
    cur = cancelled_ids(root) | set(str(i) for i in ids)
    tmp = os.path.join(root, 'cancelled.json.tmp')
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(sorted(cur), f)
    os.replace(tmp, os.path.join(root, 'cancelled.json'))


def resume_groups(root, cfg, st=None):
    """a restart leaves a group Paused: start every group of ours that is not Running (one line per group it moved)"""
    st = st if st is not None else gate_status(root)
    ours = set(dict(cfg.get('slots') or {})) | {'light'}
    moved = []
    for g, gs in (st.get('groups') or {}).items():
        if g in ours and str((gs or {}).get('status')) != 'Running':
            rc, out = pueue(root, 'start', '--group', g, timeout=20)
            watch_line(root, 'group %s was %s; started: %s' % (g, (gs or {}).get('status'), 'ok' if rc == 0 else out[-120:]))
            moved.append(g)
    return moved


def requeue_killed(root, st=None, live=None, cancelled=None):
    """RUN-GATE-WATCHDOG: a run pueue ended Killed whose spec no live process carries is queued again (a land killed with
    its daemon is not lost); one an agent cancelled is never resurrected. -> the ids re-queued"""
    st = st if st is not None else gate_status(root)
    dropped = cancelled if cancelled is not None else cancelled_ids(root)
    live = live_specs() if live is None else live
    again = []
    for tid, t in sorted((st.get('tasks') or {}).items(),
                         key=lambda kv: int(kv[0]) if str(kv[0]).isdigit() else 0):
        kind, result = task_result(t)
        if kind != 'Done' or result != 'Killed' or str(tid) in dropped:
            continue
        spec = task_spec(t)
        if spec and spec in live:
            watch_line(root, 'killed run %s: its process is still alive (spec %s), not re-queued' % (tid, spec))
            continue
        rc, out = pueue(root, 'restart', tid, '--not-in-place', timeout=30)
        if rc == 0:
            again.append(str(tid))
            watch_line(root, 'killed run %s re-queued' % tid)
        else:
            watch_line(root, 'killed run %s could not be re-queued: %s' % (tid, out.strip()[-140:]))
    return again


def archive_log(root, tid, dest_dir):
    """copy one task's log into the gate's own store before the task leaves pueue -> its path, '' when there is none"""
    src = os.path.join(root, 'pueue', 'state', 'task_logs', '%s.log' % tid)
    dest = os.path.join(dest_dir, '%s.log' % tid)
    if os.path.exists(dest):
        return dest
    if not os.path.isfile(src):
        return ''
    os.makedirs(dest_dir, exist_ok=True)
    shutil.copyfile(src, dest)
    return dest


def archive_and_clean(root, keep_s=ARCHIVE_KEEP_S, now=None, st=None):
    """RUN-GATE-WATCHDOG: state.json is rewritten whole on every change (12.5 MB / 1,710 tasks at 11:57Z). Each finished
    task older than `keep_s` gets its log copied to <root>/archive/<id>.log, then the task leaves the list (b4l_run.py log
    still reads it). -> how many tasks left the state"""
    root = root or ROOT
    st = st if st is not None else gate_status(root)
    now = time.time() if now is None else now
    dest = os.path.join(root, 'archive')
    old = []
    for tid, t in (st.get('tasks') or {}).items():
        kind, _result = task_result(t)
        if kind in ('Queued', 'Running', 'Stashed', 'Paused', 'Locked'):
            continue
        body = (t.get('status') or {}).get(kind) if isinstance(t.get('status'), dict) else None
        end_ts = _iso_ts((body or {}).get('end')) if isinstance(body, dict) else None
        if end_ts is not None and now - end_ts < keep_s:
            continue
        if archive_log(root, tid, dest) or not os.path.isfile(os.path.join(root, 'pueue', 'state', 'task_logs', '%s.log' % tid)):
            old.append(str(tid))
    if not old:
        return 0
    rc, out = pueue(root, 'remove', *old, timeout=60)
    if rc != 0:
        watch_line(root, 'archive: %d finished run(s) could not leave the state: %s' % (len(old), out.strip()[-140:]))
        return 0
    watch_line(root, 'archive: %d finished run(s) older than %.0f h archived to %s and removed from the state'
               % (len(old), keep_s / 3600.0, dest))
    return len(old)


def maybe_archive(root, now=None):
    """the daily clean, in the gate's own call path (no second job to keep alive): at most once a day"""
    root = root or ROOT
    now = time.time() if now is None else now
    stamp = os.path.join(root, 'archive_at.json')
    try:
        with open(stamp, encoding='utf-8') as f:
            last = float((json.load(f) or {}).get('at') or 0.0)
    except (OSError, ValueError):
        last = 0.0
    if now - last < ARCHIVE_EVERY_S:
        return 0
    n = archive_and_clean(root, now=now)
    try:
        with open(stamp, 'w', encoding='utf-8') as f:
            json.dump({'at': now, 'removed': n}, f)
    except OSError:
        pass
    return n


def cancel(ids, root=None):
    """CANCEL-DOOR (the brief's item 4): an agent cancels a queued or running run HERE, never with a raw pueue remove (the
    11:57Z first stuck client was `pueue remove 1758 1759`). A cancelled run is marked so the watchdog never re-queues it."""
    root = root or ROOT
    ok_all = True
    for rid in ids:
        if not str(rid).isdigit():                       # a pueue OPTION (-g, -a) would kill a whole group: ids only
            watch_line(root, 'cancel %r: not a queue task id (only digits)' % (rid,))
            ok_all = False
            continue
        rc, said = pueue(root, 'kill', str(rid), timeout=20)         # a running run: killed now
        rc2, said2 = pueue(root, 'remove', str(rid), timeout=20)     # a queued run: out of the list
        if rc == 0 or rc2 == 0:
            mark_cancelled(root, [rid])
            watch_line(root, 'cancel %s: %s' % (rid, 'killed' if rc == 0 else 'removed from the queue'))
        else:
            ok_all = False
            watch_line(root, 'cancel %s: the queue refused: %s' % (rid, (said + ' ' + said2).strip()[-160:]))
    return 0 if ok_all else 1


def raise_incident(root, text):
    """a restart that FAILED is an incident the leads see: the brief asks for an ALARM DM to engine, but a helper never
    DMs engine (rule 5.9) - an incident on the hub reaches site, bot, engine and forge alike. Never raises."""
    watch_line(root, 'ALARM: %s' % text[:300])
    if os.environ.get('B4L_RUN_GATE_NOTIFY') or 'pytest' in sys.modules:   # a plant's root never dials the real hub
        return False
    try:
        sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
        import cc
        cc.Hub('engine').call('/api/incident', {'title': 'RUN-GATE: the queue daemon did not restart',
                                                'status': 'open', 'note': text[:400]})
        return True
    except (Exception, SystemExit):                             # noqa: BLE001 - no hub: the log line is the record
        return False


def notify(agent, text, root=None):
    """the done alert: a hub DM to the agent (B4L_RUN_GATE_NOTIFY=file:<path> writes it to a file instead, for the selftest)"""
    if not agent or agent == 'unknown':
        return False
    target = os.environ.get('B4L_RUN_GATE_NOTIFY', '')
    text = redact_cmd(text)
    if target.startswith('file:'):
        with open(target[5:], 'a', encoding='utf-8') as f:
            f.write(json.dumps({'to': agent, 'body': text}) + '\n')
        return True
    try:
        sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
        import cc
        cc.Hub('engine').call('/api/message', {'channel': 'dm:' + agent, 'body': text})
        return True
    except (Exception, SystemExit):                             # noqa: BLE001 - no hub: the ledger still has the end line
        return False


def pueue_command(argv):
    """the run's command as ONE string: pueue executes a task's command as the system shell's script text and rejoins
    separate arguments with no quoting of their own. Measured 12-01 on the desktop (RUN-GATE C): its python is under
    "C:\\Program Files\\", so PowerShell read the bare path as `C:\\Program : the term is not recognized` and every
    submitted run there failed (exit 1); pueue's own help says to surround the command with quotes, and PowerShell also
    needs its & call operator before a quoted path. sh keeps just the quoting."""
    if os.name != 'nt':
        return ' '.join(shlex.quote(str(a)) for a in argv)
    for a in argv:
        if '"' in str(a) or "'" in str(a):
            raise ValueError("an argument holding a quote cannot travel on the queue's command line: measured 12-02, "
                             'the double-quoted, escaped and PowerShell-single-quoted forms all reach the task broken. '
                             'Put the argv in the spec file and submit that instead (submit() already does): %r'
                             % (str(a)[:80],))
    return '& ' + ' '.join('"%s"' % str(a) for a in argv)


SECRET_ENV = re.compile(r'(KEY|TOKEN|SECRET|PASSWORD|PASSWD|CREDENTIAL)', re.I)


def task_env(env=None):
    """the environment a QUEUED task gets: this process's, minus every variable whose NAME looks like a secret (pure).

    RG-GATE-LEAK (polaris 12-01, row t_26120123541966063c): pueue 4.0.5 stores the CLIENT's whole environment with the
    task and returns it in `pueue status --json`; measured on the desktop: a test submit's state.json held a fake
    KEY's name AND value, and the live state held the agents' real key names. The task still needs PATH, SYSTEMROOT,
    TEMP and every B4L_* var, so only secret-looking NAMES are dropped - never print the values, never log them."""
    src = os.environ if env is None else env
    return {k: v for k, v in src.items() if not SECRET_ENV.search(str(k))}


def submit(argv, agent=None, cls='cpu', timeout=None, root=None, out=print):
    """hand the run to the queue and return at once -> 0, or 1 when the queue could not take it"""
    root = root or ROOT
    cfg = config(root)
    agent = agent_name(agent)
    cls = cls if cls in CLASSES else 'cpu'
    cls = route_class(cls, argv) or cls              # route_class may return None: keep the asked class instead of None
    why = ensure_daemon(root, cfg)
    if why:
        out('RUN-GATE: not queued - %s' % why)
        return 1
    rid = uuid.uuid4().hex[:12]
    os.makedirs(os.path.join(root, 'specs'), exist_ok=True)
    spec = os.path.join(root, 'specs', rid + '.json')
    with open(spec, 'w', encoding='utf-8') as f:
        json.dump({'id': rid, 'argv': list(argv), 'agent': agent, 'class': cls, 'timeout': timeout, 'cwd': _cwd_or_empty()}, f)
    rc, said = pueue(root, 'add', '--group', cls, '--label', '%s %s' % (agent, rid), '--working-directory', _cwd_or_empty(), '--',
                     pueue_command([sys.executable, '-X', 'utf8', '-B', os.path.abspath(__file__), '--inner', spec]),
                     env=task_env())
    import re as _re
    m = _re.search(r'id (\d+)', said)
    if rc != 0 or not m:
        out('RUN-GATE: not queued - %s' % said.strip()[-200:])
        return 1
    record(root, {'id': rid, 'ev': 'submit', 'at': utc(), 'agent': agent, 'class': cls, 'cmd': _join_cmd(argv)[:400],
                  'cwd': _cwd_or_empty(), 'queue_id': int(m.group(1))})
    out('RUN-GATE: queued run %s (class %s, queue task %s). Take your next work: you get an ANSWER DM when it ends; its '
        'output: python -X utf8 -B tools/b4l_run.py log %s' % (rid, cls, m.group(1), rid))
    return 0


def inner(spec_path, root=None):
    """the queued run itself (pueue starts it): the gate, the run, then the agent's done alert -> the run's exit code"""
    root = root or ROOT
    with open(spec_path, encoding='utf-8') as f:
        s = json.load(f)
    t0 = time.time()
    code = run(s['argv'], agent=s['agent'], cls=s['class'], timeout=s.get('timeout'), max_wait=INNER_MAX_WAIT_S, root=root,
               queued=True)
    end = next((r for r in reversed(runs(root)) if r.get('id') and r.get('ev') in ('end', 'busy')
                and r.get('agent') == s['agent'] and r.get('cmd') == _join_cmd(s['argv'])[:400]), {})   # AUDIT-FIX t_261209134038170d25 #5: recorded via _join_cmd, looked up plain - a spaced/empty arg never matched
    notify(s['agent'], 'ANSWER run %s: `%s` ended with exit %s after %.0f s (%s). Output: python -X utf8 -B tools/b4l_run.py '
           'log %s' % (s['id'], ' '.join(s['argv'])[:90], code, time.time() - t0, end.get('how') or end.get('ev') or '?', s['id']),
           root)
    try:
        os.remove(spec_path)
    except OSError:
        pass
    return code


def show_log(rid, root=None, out=print):
    root = root or ROOT
    sub = next((r for r in reversed(runs(root)) if r.get('ev') == 'submit' and r.get('id') == rid), None)
    if not sub:
        out('RUN-GATE: no queued run %s' % rid)
        return 1
    rc, said = pueue(root, 'log', sub['queue_id'], '--full')
    if rc != 0:                                     # RUN-GATE-WATCHDOG: a cleaned task still has its archived log
        archived = os.path.join(root, 'archive', '%s.log' % sub['queue_id'])
        if os.path.isfile(archived):
            with open(archived, encoding='utf-8', errors='replace') as f:
                out(f.read())
            out('RUN-GATE: queue task %s is archived at %s' % (sub['queue_id'], archived))
            return 0
    out(said)
    return 0 if rc == 0 else 1


# ------------------------------------------------------------------------------------------------------ the hook
# RUN-GATE-HOOK (the admin 12-01 Q4: "everything we own" goes through the gate; Q3: engine rates what is heavy): a Claude Code
# PreToolUse hook on Bash. A heavy command (a test suite, a build, a hunt or screen, GPU work, a land with its gate) is
# rewritten to run through this gate: it runs as before when the machine has room; when it is busy past HOOK_WAIT_S the run is
# queued instead (--or-queue) and the agent gets the ANSWER DM - nobody waits 30 minutes. Everything else is left as it is.
# Any fault in the hook leaves the command untouched (a hook never blocks an agent's work).
import re as _re

HOOK_WAIT_S = 120.0
HEAVY = [
    # CLASSIFY-RUNS-2 (12-01): gpu only for a RUN of a GPU program - python on a GPU tool's script, the GPU venv's python, or
    # app_hunter start --gpu - never a list or an argument that names one (a `for f in ... gpu_coin_loop` was queued as gpu)
    # GATE-IS-A-READ (engine 12-09 05:3xZ): gpu_gate.py left every GPU list here - it only ANSWERS whether the card may
    # hunt ("Nothing here starts or stops a hunt", its own header), so `gpu_gate.py --json` waited 2 min for forge's card
    # slot and was then queued as a gpu run (queue task 1632) while the RAM floor held.
    ('gpu', _re.compile(r'(python\S*\s+(?:\S+\s+)*?\S*(?:gpu_coin_loop|gpu_eval_server|gpu_score_arm)\.py|'
                        r'b4l_gpu_venv\S*python|app_hunter\.py\s+start\b[^|;&]*--gpu\b)', _re.I)),
    ('cpu', _re.compile(r'(\bpytest\b|-m\s+pytest|tools[\\/]land\.py|ready_post\.py|\bnpm\s+(run\s+)?(build|test)\b|\bvite\s+build|'
                        r'\btsc\b|\bcargo\s+(build|test)|coin_hunt|layer_screen|sweep_runner|quick_triage|fleet_offload|'
                        r'vitals\.py\s+--selftest|agent_ctl\.py\s+selftest|site_jobs\.py\s+--selftest|'
                        # GATE-BROWSER-QA 12-10 (engine: a screens-qa run took free RAM to 0.7 GB, 08:33-08:38Z): a browser
                        # run is heavy - playwright as a PROGRAM (npx/pnpm/yarn/bunx/exec playwright, playwright test) and
                        # a node run of a qa/ screens script; the bare word in an argument is not a run (CLASSIFY-RUNS-4)
                        r'(?:\b(?:npx|pnpx|bunx|pnpm|yarn|npm\s+exec)\s+(?:-\S+\s+)*|^\s*)playwright(?:\.cmd)?\b|'
                        r'\bqa[\\/][\w.-]*screens[\w.-]*\.mjs\b)')),
]


# CLASSIFY-RUNS-4 (free_engine 12-02, row t_2612012341099512e2, review of 14bdf21e by atlas): a command is heavy for
# what it RUNS, never for a name it mentions. The 14bdf21e rule set quoted text aside by DELETING it, dropped a whole
# segment whose first word only read, and searched ARGUMENTS for a heavy name - three ways a GPU or pytest run escaped
# the slot (atlas review 14bdf21e, 3 High). This reads the command instead: quotes are SPLICED (their text kept, so a
# wrapper's payload is still read), every program position is judged (bash -c, sh -c, cmd //c, python -c, xargs, find
# -exec, env, nohup, time, sudo, watch), and a heavy name that is only an ARGUMENT (a --target value, a cp source, a
# VAR= value) is not a run. The HEAVY policy table is untouched - this is about READING the command, not the classes.
GPU_SCRIPT = _re.compile(r'(gpu_coin_loop|gpu_eval_server|gpu_score_arm)\.py', _re.I)
GPU_READ_FLAGS = ('--status', '--dry', '--help', '-h')   # a gpu tool's main() returns at once on these (12-03: --status was queued as a gpu run)
GPU_INLINE = _re.compile(r'[\\/](gpu_coin_loop|gpu_eval_server|gpu_score_arm)\.py', _re.I)  # a path run via -c
# SMALL-TESTS-LIGHT (row t_261204001405faf11a, engine's ADD of 00:56Z on it): the tools whose own selftest tests real
# work - a selftest of one of these keeps the cpu queue; every other tool's selftest is a small test and stays light.
HEAVY_TOOL_NAMES = {'gpu_coin_loop.py', 'gpu_eval_server.py', 'gpu_score_arm.py',
                    'coin_hunt.py', 'layer_screen.py', 'sweep_runner.py', 'quick_triage.py',
                    'fleet_offload.py', 'land.py', 'ready_post.py'}
# a python -c one-liner that names one of these is a run, not a read (the same tools, plus a studies/ path below). A
# BARE name in a fixture is data (set_smoke.py pins `P(1,'gpu_coin_loop.py')` as light): a path or an import is the run.
HEAVY_PATH = _re.compile(r'[\\/](gpu_coin_loop|gpu_eval_server|gpu_score_arm|coin_hunt|layer_screen|'
                         r'sweep_runner|quick_triage|fleet_offload|ready_post|land)\.py', _re.I)
# ... and an IMPORT of one is the same run, without a .py in the -c text (`import tools.ready_post`)
HEAVY_IMPORT = _re.compile(r'\b(?:from|import)\s+(?:[A-Za-z_]\w*\.)*(gpu_coin_loop|gpu_eval_server|'
                           r'gpu_score_arm|coin_hunt|layer_screen|sweep_runner|quick_triage|fleet_offload|'
                           r'ready_post|land)\b', _re.I)
LEADERS = {'do', 'then', 'else', 'if', 'while', 'until', '!', 'time', 'exec', 'nohup', 'env', 'timeout', 'nice', '{', '('}
LISTS = {'for', 'case', 'select', 'done', 'fi', 'esac', '}', ')'}   # a loop's word list names things; it runs nothing
PYTHONS = {'python', 'python.exe', 'py', 'py.exe', 'python3', 'python3.10', 'python3.11', 'python3.12'}
WRAPPERS = {'sh', 'bash', 'zsh', 'dash', 'ksh', 'cmd', 'cmd.exe', 'node', 'env', 'nohup', 'time', 'sudo', 'watch',
            'nice', 'exec', 'start'}
# READERS only READ: xargs and find are gone (they EXECUTE what follows - atlas High-2a). git/sed/awk stay readers only
# when nothing in the segment runs (an -exec, a bisect run, a system( - see _classify_segment).
READERS = {'grep', 'rg', 'cat', 'head', 'tail', 'less', 'more', 'sed', 'awk', 'git', 'ls', 'echo', 'printf', 'wc',
           'diff', 'sort', 'uniq', 'cut', 'tr', 'cd', 'pwd', 'test', 'stat', 'file', 'du', 'df', 'which', 'type', 'tee'}
# FILE-OPS (GATE-QUOTED-PIPE, engine 12-03): these move files and run nothing, so a hunt script they NAME is a path, not a run
# (12-03: `cp .../tools/coin_hunt.py .../mut/tools/coin_hunt.py` waited in the cpu queue 30+ min; Medium-1 covered gpu names only)
FILE_OPS = {'cp', 'mv', 'mkdir', 'rm', 'rmdir', 'touch', 'ln', 'chmod', 'basename', 'dirname', 'realpath', 'readlink'}


def _segments(s):
    """[(token, was_quoted)] per segment, split at UNQUOTED && || ; | and newlines (real, and the literal \\n \\t a
    one-line job records). A quote opens a span only at an argument boundary; a single-quoted span may not cross a
    control operator (so two apostrophes in prose never pair - atlas Medium-2); a double-quoted span keeps its text
    (it may hold ; and |)."""
    segs, cur, i, n = [], [], 0, len(s)

    def is_ctrl(j):                       # a control operator starts at j (never inside a span - the caller splices)
        c = s[j]
        if c in ';\n':
            return 1
        if c == '|':
            return 2 if j + 1 < n and s[j + 1] == '|' else 1
        if c == '&':
            return 2 if j + 1 < n and s[j + 1] == '&' else 0
        if c == '\\' and j + 1 < n and s[j + 1] in 'nt':
            return 2
        return 0

    while i < n:
        k = is_ctrl(i)
        if k:
            if cur:
                segs.append(cur)
                cur = []
            i += k
            continue
        if s[i] in ' \t':
            i += 1
            continue
        buf, was_quoted = [], False
        while i < n and not is_ctrl(i) and s[i] not in ' \t':
            c = s[i]
            if c in '"\'':
                prev = buf[-1][-1:] if buf else (s[i - 1] if i > 0 else ' ')
                if (not buf) or prev in '=([{':
                    q, j, closed = c, i + 1, False
                    while j < n:
                        cj = s[j]
                        if q == '"' and cj == '\\' and j + 1 < n:
                            j += 2
                            continue
                        if cj == q:
                            closed = True
                            break
                        # GATE-QUOTED-PIPE (engine 12-03 4:1x PM local, row t_261203211827de0cd8): a lone | inside a
                        # single-quoted span is a regex alternation ('def load_df|glob|CANDLE'), the way bash reads it;
                        # splitting there queued builders' greps as cpu batches for 30+ min. ; && || and newlines still
                        # end the span (atlas Medium-2: two apostrophes in prose never pair across a command). A backslash
                        # is literal inside '...', so a literal \t or \n there is text, never the one-line job-record break
                        # an UNQUOTED \t is (AUDIT-FIX t_261206162004caa4e8, _segments T71: grep '\t' file split in two).
                        if q == "'" and (cj == '\n' or (cj != '\\' and is_ctrl(j) and not (cj == '|' and is_ctrl(j) == 1))):
                            break               # a single quote may not cross a control operator
                        j += 1
                    if closed:
                        buf.append(s[i + 1:j])   # splice the inner text, never delete it
                        was_quoted = True
                        i = j + 1
                        continue
                buf.append(c)                    # a lone apostrophe is a literal character
                i += 1
                continue
            buf.append(c)
            i += 1
        if buf:
            cur.append((''.join(buf), was_quoted))
    if cur:
        segs.append(cur)
    return segs


_DURATION = _re.compile(r'^\d+(?:\.\d+)?[smhd]?$')


def _leader_args(toks, i, base):
    """index of the first token after the options and operand a leader word takes: timeout [-k D] [-s SIG] [-fpv] DURATION and
    nice [-n N | -N | --adjustment=N] (pure). AUDIT-FIX 12-04: only a bare-digit duration was skipped, so `timeout 900s`, `timeout 15m`,
    `timeout -k 5 900` and `nice -n 10` left a flag or a duration where the program belongs and the run went ungated (None, where
    `timeout 900` is cpu)."""
    n = len(toks)
    if base == 'timeout':
        while i < n and toks[i][0].startswith('-'):
            t = toks[i][0]
            if t == '--':
                i += 1                                     # options end; the duration still follows
                break
            if t.split('=', 1)[0] in ('--kill-after', '--signal'):
                i += 1 if '=' in t else 2                  # --kill-after=5 carries its value
                continue
            if t.startswith('--'):
                i += 1                                     # a boolean long flag (-v/-f/--preserve-status)
                continue
            i += 1                                         # a short cluster: booleans (-v/-f/-p) pass,
            for j, c in enumerate(t[1:]):                  # an arg-taking k/s ends it: attached rest is
                if c in 'ks':                              # its value (-vk5), bare end takes the next
                    if j == len(t) - 2:                    # word (-vk 5 - AUDIT-FIX t_261209134038170d25 #4)
                        i += 1
                    break
        if i < n and _DURATION.match(toks[i][0]):
            i += 1
    elif base == 'nice':
        if i < n and toks[i][0] in ('-n', '--adjustment'):
            i += 2
        elif i < n and _re.match(r'^(?:-n)?[-+]?\d+$|^--adjustment=', toks[i][0]):   # -n+5 too (+1 finding)
            i += 1
    return min(i, n)


def _strip_prefix(toks):
    """drop VAR=value assignments and leader words (do, then, timeout 900, nohup ...) -> the program's tokens"""
    i = 0
    while i < len(toks):
        text = toks[i][0]
        base = os.path.basename(text).lower()
        vn = text.split('=', 1)[0]
        if '=' in text and vn and not text.startswith('-') and '/' not in vn:
            i += 1
            continue
        if base in LEADERS:
            i += 1
            if base in ('timeout', 'nice'):
                i = _leader_args(toks, i, base)
            continue
        break
    return toks[i:]


def _drop_flags(toks, slashes=False):
    """drop leading flag tokens (-x, and /x when slashes) -> the remaining tokens (a wrapper's payload)"""
    i = 0
    while i < len(toks):
        t = toks[i][0]
        if t.startswith('-') or (slashes and t.startswith('/')):
            i += 1
            continue
        break
    return toks[i:]


def _classify_text(seg):
    """the HEAVY class of a plain command string (a python -m module, a wrapper payload): gpu/cpu/None (pure).
    gpu only for app_hunter start --gpu - a gpu tool that is only a NAME in a non-python command (a cp source, a
    VAR= value, a b4l_gpu_venv path copied) is not a run; the venv/python-script cases are judged at the program
    position by _classify_python."""
    for cls, rx in HEAVY:
        m = rx.search(seg)
        if not m:
            continue
        if cls == 'gpu':
            if _re.search(r'app_hunter\.py\s+start\b[^|;&]*--gpu\b', seg, _re.I):
                return 'gpu'
            continue
        return 'cpu'
    return None


def _classify_script(seg):
    """the HEAVY class of a python SCRIPT line (the script was already judged): cpu patterns, or app_hunter --gpu -
    never a gpu tool name that is only an argument (a --target value, a path passed on) - pure"""
    for cls, rx in HEAVY:
        if cls == 'cpu' and rx.search(seg):
            return 'cpu'
    if GPU_SCRIPT.search(seg) and '--selftest' in seg.split():   # a gpu tool's selftest tests code, uses no card
        return 'cpu'
    if _re.search(r'app_hunter\.py\s+start\b[^|;&]*--gpu\b', seg, _re.I):
        return 'gpu'
    return None


# GATE-ARG-TEXT (engine 12-03, row t_261203223155debf70): a python script's TEXT argument is data, not a program - `cc.py say
# --body "...ready_post.py..."` was queued as cpu (task 330) because the whole line went to the HEAVY table. The value of a
# text flag is dropped before the script line is judged; the script name and every other argument still count.
TEXT_FLAGS = {'--body', '--text', '--note', '--msg', '--message', '--seen', '--why', '--title', '--desc', '--description',
              '--reason', '--summary', '--subject', '--comment', '--prompt', '--question', '--answer'}


def _script_words(toks, after):
    """toks without the values of TEXT_FLAGS after index `after` (the script's own position) (pure)"""
    out, skip = [t for t, _q in toks[:after]], False
    for t, _q in toks[after:]:
        if skip:
            skip = False
            if _q or not t.startswith('-') or t == '-':
                continue                      # the TEXT_FLAG's value (a quoted dash-led word is data)
            # AUDIT-FIX t_261209134038170d25 #7: the flag had NO value - this token is the next
            # flag, not its value; fall through and judge it as a flag below
        if t in TEXT_FLAGS:
            skip = True
            continue
        if t.split('=', 1)[0] in TEXT_FLAGS and '=' in t:
            continue
        out.append(t)
    return out


# LIGHT-AS-CPU (row t_261204001940d2bbed, engine's ADD of 00:11:54Z on t_26120323461502f847): a python script under a
# studies/ folder is a sim or a sweep - real compute that belongs in the cpu queue - unless it is asked for a read (its
# own help/status/dry), which classifies light as before. This is what makes the explicit --class light upgrade below
# fire for the four study sims that held the CPU at NORMAL for an hour.
STUDY_READ_FLAGS = ('--help', '-h', '--status', '--dry', '--dry-run')


def _is_studies_run(path, words):
    """a python script under a studies/ folder with no read flag: a sim/sweep, so cpu (pure)"""
    parts = str(path).replace('\\', '/').lower().split('/')
    return 'studies' in parts[:-1] and not any(w in STUDY_READ_FLAGS for w in words)


# SMALL-TESTS-LIGHT (row t_261204001405faf11a, engine's ADD of 00:56Z): a small test is not a batch. Measured: the 2 cpu
# slots filled with small tests behind long sims and run_gate went RED - a version print waited 70+ min (site task 352),
# and so did a pytest of 1-5 named test files and a tool's selftest. So a pytest that names only 1..PYTEST_FILE_MAX
# explicit .py test files (no -n/xdist, no bare directory, no variable or glob) is light. A bare pytest, a directory,
# more files, xdist, a sim and any HEAVY_TOOL_NAMES stay cpu - LIGHT-DEMOTE still drops a light run that passes 120 s.
PYTEST_PROGS = ('pytest', 'pytest.exe', 'py.test', 'py.test.exe')
PYTEST_FILE_MAX = 5
PYTEST_XDIST = ('-n', '--numprocesses', '--dist')
# the flags whose NEXT word is a value, never a test file (pytest's own value-taking options and the common plugins')
PYTEST_VAL_FLAGS = {'-k', '-m', '-c', '-o', '-p', '-r', '-W', '--numprocesses', '--dist', '--deselect', '--ignore',
                    '--ignore-glob', '--junitxml', '--junit-prefix', '--log-file', '--log-level', '--tb', '--maxfail',
                    '--timeout', '--rootdir', '--config-file', '--basetemp', '--cov', '--cov-report', '--cov-config',
                    '--html', '--color', '--durations', '--capture', '--import-mode', '--override-ini', '--benchmark-json',
                    '--benchmark-sort', '--benchmark-columns'}


def _is_pytest_prog(word):
    """the pytest program itself (pytest, py.test, with .exe) (pure)"""
    return os.path.basename(str(word)).lower() in PYTEST_PROGS


def _pytest_files_light(args):
    """True when a pytest run names only 1..PYTEST_FILE_MAX explicit .py test files - no directory, variable, glob,
    xdist or broken flag (pure). Its flag values are never counted as files."""
    words = [str(a) for a in args]
    files, i = [], 0
    while i < len(words):
        w = words[i]
        if w.split('=', 1)[0] in PYTEST_XDIST or (w.startswith('-n') and not w.startswith('--')):
            return False                                     # -n 4, -n4, --numprocesses=4, --dist loadfile: xdist
        if _re.match(r'^\d*[<>]|\d*&>\d*', w):                       # a shell redirection (2>&1, >out.txt): never a file
            i += 2 if _re.fullmatch(r'\d*[<>]+|\d*&>>?', w) else 1   # a bare operator (>, >>) takes its target with it
            continue
        if w in PYTEST_VAL_FLAGS:
            i += 2                                           # the flag and its value (never a file)
            continue
        if w.startswith('-'):
            i += 1
            continue
        files.append(w)
        i += 1
    if not 1 <= len(files) <= PYTEST_FILE_MAX:
        return False
    for f in files:
        path = f.split('::', 1)[0]
        if not path.lower().endswith('.py') or any(c in path for c in '*?[$%{},'):
            return False                                     # a directory, a variable, a glob: unknown scope, cpu
    return True


def _classify_pytest(args):
    """the class of a pytest run: light for 1..5 explicit test files, cpu otherwise (pure)"""
    return None if _pytest_files_light(args) else 'cpu'


def _classify_python(toks, depth, memo):
    """a python/py invocation: -m module, -c code, or a script (the first non-flag argument) - never a later arg"""
    text0 = toks[0][0]
    if 'b4l_gpu_venv' in text0.lower():      # the GPU venv's interpreter runs on the card whatever the script
        return 'gpu'
    args = toks[1:]
    i = 0
    while i < len(args):
        a = args[i][0]
        if a == '-m' and i + 1 < len(args):
            if _is_pytest_prog(args[i + 1][0]):          # SMALL-TESTS-LIGHT: 1-5 named test files are light
                return _classify_pytest([t for t, _q in args[i + 2:]])
            return _classify_text('python -m ' + args[i + 1][0])
        if a == '-c' and i + 1 < len(args):
            code = args[i + 1][0]
            if GPU_INLINE.search(code):      # a gpu tool PATH loaded via runpy/exec is a real run (atlas High-1)
                return 'gpu'
            # SMALL-TESTS-LIGHT: a one-liner that names no heavy tool and no studies/ path is a read (a version print
            # waited 70+ min behind sims, site task 352). One that does, or a multi-line program, is read as before.
            if '\n' not in code:
                if HEAVY_PATH.search(code):
                    return 'cpu'
                if HEAVY_IMPORT.search(code) or _re.search(r'(?<![A-Za-z0-9_])studies[\\/]', code, _re.I):
                    return 'cpu'
                return None
            return _classify_text(code)
        if a in ('-X', '-W', '--check-hash-based-pycs') and i + 1 < len(args):
            i += 2
            continue
        if a.startswith('-'):
            i += 1
            continue
        sbase = os.path.basename(a).lower()  # the script is the first non-flag argument
        if sbase == 'b4l_run.py':            # the gate itself: already goes through the gate (anchored, not a substring)
            return None
        if sbase.startswith('test_') or sbase == 'conftest.py':
            return 'cpu'
        if GPU_SCRIPT.search(sbase) and not any(t in ('--selftest', 'selftest') for t, _q in args):
            if any(t in GPU_READ_FLAGS for t, _q in args):   # LAND-RESERVE: a READ of a gpu tool (--status ...) uses no card: light
                return None
            return 'gpu'
        words = [t for t, _q in args]
        if ('--selftest' in words or 'selftest' in words) and sbase not in HEAVY_TOOL_NAMES:
            return None                                  # SMALL-TESTS-LIGHT: a tool's own selftest is a small test
        if _is_studies_run(a, [t for t, _q in args[i + 1:]]):
            return 'cpu'
        return _classify_script(' '.join(_script_words(toks, i + 1)))
    return None


# GATE-XARGS-SH (engine 12-08, test tools/test_b4l_run_xargs_sh.py): 02:11Z an engine workflow builder ran 128 test files
# as 'cat list | xargs -P 5 -I{} bash tmp/daycap/run_pt2.sh {}' with the pytest INSIDE run_pt2.sh. The hook read None
# (no heavy word in the command text) and 5 parallel pytest processes ran ungated beside every agent's hooks on an
# overloaded laptop. Two reads close it: xargs -P N (N != 1) is a fan-out, so at least cpu; and 'bash FILE.sh' reads the
# file (64 KB at most) and classifies its text like a -c payload. A missing file is never guessed (None, as before).
SHELL_SCRIPT_MAX = 64 * 1024


def _xargs_parallel(toks):
    """True when xargs runs more than one command at a time: -P N / -PN / --max-procs N / --max-procs=N, N != 1 (pure).
    AUDIT-FIX t_261209134038170d25 #16: only xargs' OWN options count - the scan stops at the utility
    (the first word that is not an xargs option or its value), so a payload's own -P (grep -P pattern)
    is never read as xargs parallelism."""
    words = [t for t, _q in toks]
    i = 0
    while i < len(words):
        w = words[i]
        if w == '--':
            return False                       # the utility follows; its flags are its own
        if w in ('-P', '--max-procs'):
            return i + 1 < len(words) and words[i + 1].strip().strip('"\'') != '1'
        if w.startswith('--max-procs='):
            return w.split('=', 1)[1].strip().strip('"\'') != '1'
        if w.startswith('-') and not w.startswith('--') and w != '-':
            # a short cluster: booleans (-0/-r/-t/-x/-p) pass; a value-taking letter ends it -
            # attached rest is its value (-P4), a bare end takes the next word (-n 1)
            adv = 1
            for j, c in enumerate(w[1:]):
                if c in 'P':
                    n = w[j + 2:] or (words[i + 1] if i + 1 < len(words) else '')
                    return n.strip().strip('"\'') != '1'
                if c in 'nLsEd a'.replace(' ', ''):
                    adv = 2 if j == len(w) - 2 else 1
                    break
            i += adv
            continue
        if w.split('=', 1)[0] in ('--max-args', '--max-lines', '--max-chars', '--delimiter', '--arg-file',
                                  '--initial-size', '--process-slot-var') or w in ('-a', '--arg-file'):
            i += 1 if '=' in w else 2          # a value-taking long option and its value
            continue
        if w.startswith('-'):
            i += 1                             # a boolean long flag
            continue
        return False                           # the utility word: xargs' options are over
    return False


XARGS_VALUE_FLAGS = ('-P', '--max-procs', '-n', '--max-args', '-L', '--max-lines', '-s', '--max-chars', '-d',
                     '--delimiter', '-E', '-a', '--arg-file')


def _xargs_drop_values(toks):
    """xargs' value-taking flags with their value as the next word (-P 3, -n 1): drop both, so the value is never read
    as the program (pure)"""
    out, skip = [], False
    for tok in toks:
        if skip:
            skip = False
            continue
        if tok[0] in XARGS_VALUE_FLAGS:
            skip = True
            continue
        out.append(tok)
    return out


def _shell_script_text(rest):
    """the text of the script file a shell runs ('bash FILE.sh args'), or None: the first non-flag word, when it names a
    .sh/.bash file that exists (read at most SHELL_SCRIPT_MAX bytes)"""
    for t, _q in rest:
        if t.startswith('-'):
            continue
        if not t.lower().endswith(('.sh', '.bash')):
            return None
        try:
            if not os.path.isfile(t):
                return None
            with open(t, 'rb') as fh:
                return fh.read(SHELL_SCRIPT_MAX).decode('utf-8', 'replace')
        except OSError:
            return None
    return None


def _shell_script_oversize(rest):
    """True when the script file a shell runs is past SHELL_SCRIPT_MAX: its tail past the cap is
    unseen by _shell_script_text, so the run is judged cpu, never light from a truncated prefix
    (AUDIT-FIX t_261209134038170d25 #19)"""
    for t, _q in rest:
        if t.startswith('-'):
            continue
        if not t.lower().endswith(('.sh', '.bash')):
            return False
        try:
            return os.path.isfile(t) and os.path.getsize(t) > SHELL_SCRIPT_MAX
        except OSError:
            return False
    return False


def _classify_find(toks, depth, memo):
    """find ... -exec CMD ... ; -> judge CMD (find without -exec only lists, so it is light)"""
    for idx, (t, _q) in enumerate(toks):
        if t in ('-exec', '-execdir', '-ok'):
            rest = [x for x in toks[idx + 1:] if x[0] not in ('{', '}', ';', '\\', '')]
            return _classify_segment(rest, depth, memo) if rest else None
    return None


def _classify_wrapper(toks, depth, memo):
    """sh/bash/zsh -c, cmd //c, node -e, env/nohup/time/sudo/watch/start: judge what they run. A quoted payload is
    ONE token holding spaces, so the payload is re-classified as a STRING (never read as a single program name)."""
    base0 = os.path.basename(toks[0][0]).lower()
    rest = toks[1:]

    def payload(s):
        return classify(s, _depth=depth + 1, _memo=memo) if depth < 2 else None

    if base0 in ('cmd', 'cmd.exe', 'start'):
        rest = _drop_flags(rest, slashes=True)
        if base0 == 'start' and rest and rest[0][1]:
            rest = rest[1:]          # start's first QUOTED argument is the window TITLE, not the program (alone: no program runs)
        return payload(' '.join(x for x, _q in _strip_prefix(rest)))
    if base0 in ('sh', 'bash', 'zsh', 'dash', 'ksh', 'node'):
        flag = '-c' if base0 != 'node' else '-e'
        for idx, (t, _q) in enumerate(rest):
            if t == flag and idx + 1 < len(rest):
                return payload(rest[idx + 1][0])      # only the first token after -c/-e is the payload
        script = _shell_script_text(rest) if base0 != 'node' else None
        if base0 != 'node' and _shell_script_oversize(rest):
            return 'cpu'                     # AUDIT-FIX t_261209134038170d25 #19: unseen tail, never light
        if script is not None:                    # GATE-XARGS-SH: 'bash FILE.sh' runs the file's text
            return payload(script) or _classify_text(script)
        return payload(' '.join(x for x, _q in _strip_prefix(_drop_flags(rest))))
    return payload(' '.join(x for x, _q in _strip_prefix(_drop_flags(rest, slashes=(base0 in ('env', 'nohup', 'watch'))))))


def _classify_segment(toks, depth, memo):
    """the class of one segment's program (and any program xargs/find -exec runs) - gpu/cpu/None (pure)"""
    toks = _strip_prefix(toks)
    if not toks:
        return None
    base0 = os.path.basename(toks[0][0]).lower()
    if base0 in LISTS or base0 in FILE_OPS:
        return None
    if base0 in PYTHONS:
        return _classify_python(toks, depth, memo)
    if base0 in PYTEST_PROGS:                            # SMALL-TESTS-LIGHT: the pytest program itself
        return _classify_pytest([t for t, _q in toks[1:]])
    if base0 in WRAPPERS:
        return _classify_wrapper(toks, depth, memo)
    if base0 == 'xargs':                     # xargs executes what follows (atlas High-2a)
        rest = _strip_prefix(_drop_flags(_xargs_drop_values(toks[1:])))
        inner = _classify_segment(rest, depth, memo) if rest else None
        if _xargs_parallel(toks[1:]) and inner != 'gpu':
            return 'cpu'                     # GATE-XARGS-SH: -P N fans the payload out N at a time
        return inner
    if base0 in ('find', 'find.exe'):
        return _classify_find(toks, depth, memo)
    if base0 in READERS:
        joined = ' '.join(t for t, _q in toks)
        if any(t in ('-exec', '-execdir') for t, _q in toks) or 'bisect run' in joined or 'system(' in joined:
            return _classify_find(toks, depth, memo) or _classify_text(joined)
        return None
    return _classify_text(' '.join(t for t, _q in toks))


def _gate_call(c):
    """True when the command's own program IS the gate (b4l_run.py, or python's script is b4l_run.py): it already goes
    through the gate, so the whole command is left alone - anchored to the program/script position, never a name in a
    later clause or a comment (atlas High-3)"""
    segs = _segments(c)
    # GATE-CALL-AFTER-CD (engine 12-02 ~6:2x PM local): leading segments that only move or set the shell (cd, pushd, export)
    # do no work, so 'cd <worktree> && b4l_run.py --class light -- ...' is a gate call as if it came first. Without this the
    # hook wrapped it as cpu again (its quoted bash -c body splits into segments) and queued a 2-minute lead fix behind two
    # long runs. Real work before the gate call still anchors the class (atlas High-3).
    while segs and _strip_prefix(segs[0]) and os.path.basename(_strip_prefix(segs[0])[0][0]).lower() in ('cd', 'pushd', 'export', 'popd'):
        segs = segs[1:]
    if not segs:
        return False
    toks = _strip_prefix(segs[0])
    if not toks:
        return False
    b0 = os.path.basename(toks[0][0]).lower()
    if b0 == 'b4l_run.py':
        return True
    if b0 in PYTHONS:
        args, i = toks[1:], 0
        while i < len(args):
            a = args[i][0]
            if a in ('-X', '-W', '--check-hash-based-pycs') and i + 1 < len(args):
                i += 2
                continue
            if a.startswith('-'):
                i += 1
                continue
            return os.path.basename(a).lower() == 'b4l_run.py'   # the script is the first non-flag argument
    return False


_HEREDOC = re.compile(r"<<-?\s*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\1")


def _heredoc_words(prefix):
    """SITE-HOOKS 12-07: the words of the LAST command in the text before a heredoc marker, quote-aware across lines, so a
    heredoc after a multi-line `python -c "...\n..."` reads python (not the closing quote's line) as its program (pure)"""
    start, q, i, n = 0, None, 0, len(prefix)
    while i < n:
        ch = prefix[i]
        if q:
            if ch == '\\' and q == '"':
                i += 1
            elif ch == q:
                q = None
        elif ch == '\\':
            i += 1
        elif ch == '#' and (i == 0 or prefix[i - 1] in ' \t;|&()\n'):
            j = prefix.find('\n', i)       # AUDIT-FIX t_261209134038170d25 #9: a comment runs to
            if j < 0:                      # end of line - its apostrophe opens no quote over the
                break                      # real command after it (i=j-1, then i+=1 lands on the
            i = j - 1                      # newline, which resets the segment as usual)
        elif ch in ('"', "'"):
            q = ch
        elif ch in ';|&\n':
            start = i + 1
        i += 1
    seg = prefix[start:]
    try:
        import shlex
        words = shlex.split(seg, posix=True)
    except ValueError:
        words = seg.split()
    out = []   # AUDIT-FIX +1 (T24): only LEADING NAME= words are env assignments; a NAME= argument later (a -c program's x=1) stays
    for w in words:
        if not out and re.match(r'^[A-Za-z_]\w*=', w):
            continue
        out.append(w)
    return out


def _stdin_is_code(words, prog):
    """True when the heredoc body is CODE the program reads from stdin, not data for it: `python -` / bare
    `python` / `bash -s` / bare `bash` read their program off stdin; `python runner.py`, `python -m mod`,
    `python -c ...` and `bash script.sh` read a FILE (or the -c text), so the body is their stdin data
    (AUDIT-FIX t_261209134038170d25 #11). No program read at all keeps the body, as before."""
    if not words or not prog:
        return True
    args = words[1:]
    if prog in PYTHONS:
        if '-c' in args:
            return False
        j = 0
        while j < len(args):
            a = args[j]
            if a in ('-X', '-W'):
                j += 2
                continue
            if a == '-m':
                return False                 # the module's stdin is data
            if a == '-':
                return True                  # python - : the program IS the heredoc
            if a.startswith('-'):
                j += 1
                continue
            return False                     # a script file operand: stdin is its data
        return True                          # bare python <<EOF reads the program off stdin
    if prog in WRAPPERS:
        if '-c' in args or '-e' in args:
            return False                     # the code is the -c/-e text, the body is data
        if '-s' in args:
            return True                      # bash -s: commands from stdin
        for a in args:
            if not a.startswith('-'):
                return False                 # a script file operand
        return True                          # bare bash <<EOF reads commands off stdin
    return False


def _strip_heredocs(c):
    """HEREDOC-DATA (GATE-QUOTED-PIPE, engine 12-03 4:2x PM local): a heredoc's body is DATA for its program (a commit message,
    a file cat writes), so its lines are no commands - `git commit -F - <<'EOF'` whose message named coin_hunt.py was queued as a
    cpu batch (queue task 328). The body stays when the program reads it as CODE (python -, bash -s: PYTHONS and WRAPPERS) (pure)"""
    if '\n' not in c or '<<' not in c:
        return c
    lines, out, i = c.split('\n'), [], 0
    while i < len(lines):
        ln = lines[i]
        out.append(ln)
        i += 1
        for m in _HEREDOC.finditer(ln):              # AUDIT-FIX t_261209134038170d25 #12: EVERY heredoc
            words = _heredoc_words('\n'.join(lines[:i - 1] + [ln[:m.start()]]))   # marker on the line
            prog = os.path.basename(words[0].strip('\'"')).lower() if words else ''
            if _stdin_is_code(words, prog):
                continue                             # code the interpreter reads off stdin: keep the body
            while i < len(lines) and lines[i].strip() != m.group(2):
                i += 1
            i += 1                                   # the terminator line goes with its body
    return '\n'.join(out)


_COMMENT_START = set(' \t;|&()\n')


def _strip_comments(c):
    """GATE-ARG-TEXT (engine 12-03 ~5:3x PM local, row t_261203223155debf70): a shell COMMENT is data. A `# GUARD: why=my own
    pytest probe` line above a `pueue remove` made the whole command a cpu batch (queue task 335), and a comment's `;` split it
    into segments the HEAVY table then read. An unquoted `#` that starts a word runs to the end of its line and is dropped;
    `$#`, `${#x}` and a `#` inside a word or inside quotes stay. A quote left open at a newline is closed there, as
    _segments does (pure)"""
    if '#' not in c:
        return c
    out, q, i, n = [], None, 0, len(c)
    while i < n:
        ch = c[i]
        if ch == '\n':
            q = None
            out.append(ch)
        elif q:
            if ch == q:
                q = None
            elif ch == '\\' and q == '"' and i + 1 < n:
                out.append(ch)
                i += 1
                ch = c[i]
            out.append(ch)
        elif ch in ('"', "'"):
            q = ch
            out.append(ch)
        elif ch == '\\' and i + 1 < n:
            out.append(ch + c[i + 1])
            i += 2
            continue
        elif ch == '#' and (i == 0 or c[i - 1] in _COMMENT_START):
            j = c.find('\n', i)
            i = n if j < 0 else j
            continue
        else:
            out.append(ch)
        i += 1
    return ''.join(out)


def classify(cmd, _depth=0, _memo=None):
    """'gpu', 'cpu' or None (pure): the class of a shell command, None when it is light or already goes through the gate"""
    c = _strip_comments(_strip_heredocs(str(cmd or '')))
    if not c.strip():
        return None
    memo = {} if _memo is None else _memo
    if c in memo:
        return memo[c]
    if _depth > 2:
        return None
    if _gate_call(c):
        memo[c] = None
        return None
    found = None
    for seg in _segments(c):
        r = _classify_segment(seg, _depth, memo)
        if r == 'gpu':
            memo[c] = 'gpu'
            return 'gpu'
        found = found or r
    memo[c] = found
    return found


# LIGHT-UPGRADE (row t_261204001940d2bbed): light exists for a test or a read - short work that must not wait behind the
# cpu queue. A seat that writes `--class light -- python studies/x.py run` is skipping that queue for an hour of sims at
# NORMAL, which is how the page feeds starved at 23:45Z (running 0, waiting cpu 2 gpu 2 land 1). So an explicit light
# class on a command classify() reads as cpu becomes a cpu run - queued, BELOW_NORMAL - with one line saying why. A
# test (pytest, a test_*.py, a --selftest) and every read stay light; they are what the class is for.
def _is_test_run(argv):
    """True for the commands light exists for: pytest, a test_*.py / conftest.py script, a tool's --selftest (pure).

    A TEXT_FLAG's value is data, never a program (GATE-ARG-TEXT): `--note test_a.py` must not exempt a cpu command from
    the upgrade, or a note naming a test file would keep an hour of sims light.
    """
    words, skip = [], False
    for w in [str(x) for x in argv]:
        if skip:
            skip = False
            continue
        if w in TEXT_FLAGS:
            skip = True
            continue
        if w.split('=', 1)[0] in TEXT_FLAGS and '=' in w:
            continue
        if _re.fullmatch(r'\d*[<>]+|\d*&>>?', w):   # AUDIT-FIX +1 (CODEX 19:44Z :1380, conceded in effect): a bare redirect operator and its target are not program words
            skip = True
            continue
        if _re.match(r'\d*(?:&>>?|>>?|<<<?)\S', w):   # AUDIT-FIX t_261209134038170d25 #8/#10: an ATTACHED
            continue                                  # redirect+target (2>./test_a.py) is not a program either
        words.append(w)
    for i, w in enumerate(words):
        base = os.path.basename(w).lower()
        if base in ('pytest', 'pytest.exe') or base == 'conftest.py' or (base.startswith('test_') and base.endswith('.py')):
            return True
        if w == '-m' and i + 1 < len(words) and words[i + 1].lower() in ('pytest', 'pytest.exe'):
            return True
        if w == '--selftest':
            return True
    return False


def light_upgrade(cls, argv):
    """(class, one line why) for an explicit light class - ('light', '') when it stays light (pure)"""
    if cls != 'light':
        return cls, ''
    text = _join_cmd(argv)
    if classify(text) != 'cpu' or _is_test_run(argv):
        return cls, ''
    return 'cpu', 'RUN-GATE: --class light names cpu work (%s) - run as cpu, it will queue' % text[:120]


# LAND-RESERVE (engine 12-03, row t_2612030917504d5772): a landing step (ready_post.py, tools/land.py) never waits behind a batch.
# DECIDED: a reserve CLASS 'land' (one slot of its own, its own ticket line and queue group, BELOW_NORMAL), reached by ROUTING at
# run time and never by classification - classify() still says 'cpu' for every command it said it for, so the hook, the HEAVY table
# and every pinned classification stay byte-identical, and the bound becomes 2 cpu + 1 land + 1 gpu. The measured fault
# (12-03 08:53Z-09:22Z): ready_post of two branches waited 23-30 min behind master_reds_nightly (2 h 20 min) and a site test run;
# a ready_post gives up at max_wait with exit 75, so a READY could be lost. The RAM floor and the CPU ceiling still apply to it.
LAND_SCRIPTS = ('ready_post.py', 'land.py')
# LAND-READERS (engine 12-03, row t_261203124342fa2f75): a READY piped through `| tail -6 | cut -c1-300` was queued as a cpu batch (run
# a199b3e00800, cpu task 131, behind 9 tickets) because cut was no reader; the pure text filters below do no work either.
LAND_READERS = {'cd', 'pushd', 'export', 'echo', 'tail', 'head', 'cat', 'tee', 'set', 'true', 'git', 'ls', 'pwd', 'test',
                'cut', 'grep', 'wc', 'sort', 'uniq', 'tr'}


def _shell_segments(cmd):
    """[[(token, False)]] per simple command of a POSIX shell line, read the way a shell reads quotes (shlex), split at ; && || | &
    (pure). None when it cannot be read for sure: a newline, an unbalanced quote, a subshell, a backtick or $( - the caller then
    keeps the splitter's reading. LAND-RESERVE-QUOTES (12-03): the hook escapes a quote inside a READY's --seen text as '\\'' and
    _segments then read a ; in that text as a control operator, so the ready_post was queued as a batch (run 00ea147791dc)."""
    import shlex
    s = str(cmd or '')
    if '\n' in s or '\r' in s or '`' in s or '$(' in s:
        return None
    try:
        lex = shlex.shlex(s, posix=True, punctuation_chars=True)
        lex.commenters = ''             # LAND-RESERVE-HASH: shlex's default '#' comment dropped the rest of 'foo#bar; python -m pytest' while bash ran it
        lex.whitespace_split = True
        toks = list(lex)
    except ValueError:
        return None
    segs, cur = [], []
    skip_next = False
    for t in toks:
        if skip_next:
            skip_next = False
            continue
        if t and set(t) <= set(';&|<>()'):                  # an operator token (a word that merely holds a parenthesis is no operator)
            if '(' in t or ')' in t:
                return None
            if t in (';', ';;', '&&', '||', '|', '&', '|&'):
                if cur:
                    segs.append(cur)
                    cur = []
            if '>' in t or '<' in t:
                skip_next = True                             # redirection operator: skip its operand token
            continue                                         # a redirection (>, >>, 2>&1 pieces) is no argument
        cur.append((t, False))
    if cur:
        segs.append(cur)
    return segs


def _shell_c_index(args):
    """index of the shell -c in an argv tail: '-c' itself, or any short cluster containing c ('-lc', '-cl',
    '-cex' - probed against Git bash 2026-12-07: the next argv is the command wherever c sits in the cluster,
    unless the cluster also holds an 'o' ('-echo', '-co': bash takes the next argv as -o's option name and
    errors, probed real bash)); a '--' ends option parsing (a later '-lc' is a script filename, never a -c)"""
    for i, a in enumerate(args):
        if a == '--':
            break
        if not a.startswith('-') or a == '-':
            return None                                          # AUDIT-FIX t_261209134038170d25 #1/#2/#23:
        if not a.startswith('--') and 'c' in a[1:] and 'o' not in a[1:]:   # the first operand ends option
            return i                                             # parsing: a script's own -c is its argument
    return None


def _landing_kind(toks, depth=0):
    """What ONE segment is for the land reserve: 'landing' (runs a landing step), 'idle' (does no real work: a reader/cd,
    or a landing script's own --selftest) or 'other' (runs any other program) (pure)"""
    toks = _strip_prefix(toks)
    if not toks:
        return 'idle'
    base = os.path.basename(toks[0][0]).lower()
    if base.endswith('.exe'):
        base = base[:-4]
    if base in LAND_READERS:
        return 'idle'
    if base in ('bash', 'sh', 'zsh', 'dash') and depth < 2:
        rel = _shell_c_index([t for t, _q in toks[1:]])
        flag = rel + 1 if rel is not None else None
        if flag is None:
            # GATE-LAND-WRAPPER 12-10 (engine_helper's rs_ready.sh, vitals run_gate RED 09:02Z): 'sh FILE.sh' whose every line is
            # a landing step or a reader is a landing - routed land, so the ready_post inside self-gates NESTED (b4l_run.py
            # nested) instead of the wrapper holding a cpu slot 40+ min for a land slot. A script that also runs a batch,
            # an unreadable or oversize one stays 'other' (cpu).
            body = _shell_script_text(toks[1:]) if depth < 2 else None
            if body is None or len(body) >= SHELL_SCRIPT_MAX:
                return 'other'
            segs = []
            for line in body.splitlines():
                if not line.strip() or line.lstrip().startswith('#'):
                    continue
                ls = _shell_segments(line)
                if ls is None:
                    return 'other'
                segs.extend(ls)
            return _landing_kind_segs(segs, depth + 1)
        if flag + 1 >= len(toks):
            return 'other'
        return _landing_kind_segs(_shell_segments(' '.join(t for t, _q in toks[flag + 1:])), depth + 1)
    if base in PYTHONS or base.startswith('python'):
        args, i, script = toks[1:], 0, None
        while i < len(args):
            a = args[i][0]
            if a in ('-X', '-W', '--check-hash-based-pycs') and i + 1 < len(args):
                i += 2
                continue
            if a.startswith('-'):
                i += 1
                continue
            script = os.path.basename(a).lower()
            break
        if script in LAND_SCRIPTS:
            # LAND-QUEUE-SELFTEST (engine 12-04 12:1xZ): a tool's own --selftest is no landing step. 9 of the 19 runs queued
            # behind the one land slot at 12:09Z were 'ready_post.py --selftest' of a worktree, the oldest 4 h; they go cpu.
            # SELFTEST-CHAIN (CODEX-ANSWER t_26120416471625b30c): the selftest segment is SKIPPED, never a veto - a
            # 'ready_post.py --selftest && ready_post.py t_x --wt w' is a real landing and takes the land reserve; a
            # command of only selftests finds no landing and stays cpu.
            if any(t == '--selftest' for t, _q in args[i + 1:]):
                return 'idle'
            return 'landing'
    return 'other'


def _landing_kind_segs(segs, depth=0):
    """_landing_kind over a whole command (pure): 'landing' when no segment does real work and one lands, 'idle' when
    every segment is a reader or a selftest, 'other' when any segment runs another program"""
    if segs is None:                                         # not readable for sure (a newline, $( or a backtick)
        return 'other'
    found, idle = False, False
    for toks in segs:
        kind = _landing_kind(toks, depth)
        if kind == 'landing':
            found = True
        elif kind == 'idle':
            idle = True
        else:
            return 'other'
    return 'landing' if found else ('idle' if idle or not segs else 'other')


def _landing_text(cmd, depth=0):
    """True when EVERY program of the shell command is a landing step (python <ready_post.py|land.py> ...) or a reader/cd that
    does no work, and at least one is a landing step - read at the program position, never from a name in an argument (a READY's
    --seen text that says 'pytest' is no pytest) (pure)"""
    return _landing_kind_segs(_shell_segments(cmd), depth) == 'landing'


def _landing_segs(segs, depth=0):
    """_landing_text on commands already split into [(token, quoted)] lists (an argv is ONE such list: never re-parsed as shell,
    which would eat the backslashes of a Windows program path)"""
    return _landing_kind_segs(segs, depth) == 'landing'


def is_landing(argv):
    """True when the argv is a landing step (pure): python ready_post.py / land.py, or bash -c on a command made only of those"""
    argv = [str(a) for a in (argv or [])]
    if not argv:
        return False
    base = os.path.basename(argv[0]).lower()
    if base in ('bash', 'bash.exe', 'sh', 'sh.exe'):
        rel = _shell_c_index(argv[1:])
        ci = rel + 1 if rel is not None else None
        if ci is not None:
            return _landing_text(argv[ci + 1] if ci + 1 < len(argv) else '')
    return _landing_segs([[(a, False) for a in argv]])


def route_class(cls, argv):
    """the class a run takes its slot in: a landing step asked as cpu takes the reserve ('land'); everything else as asked (pure)"""
    return 'land' if cls == 'cpu' and is_landing(argv) else cls


def hook_rewrite(cmd, agent, me=None, py=None):
    """the gated form of a heavy bash command (pure): its own bash runs it, so pipes, && and redirects keep working"""
    me = (me or os.path.abspath(__file__)).replace('\\', '/')
    py = (py or sys.executable).replace('\\', '/')
    quoted = "'" + str(cmd).replace("'", "'\\''") + "'"
    agent_q = '"%s"' % str(agent).replace('"', '\\"')   # an agent name with a space must stay ONE --agent value
    return '"%s" -X utf8 -B "%s" --agent %s --class %s --max-wait %d --or-queue -- bash -c %s' % (
        py, me, agent_q, classify(cmd), HOOK_WAIT_S, quoted)


# HOME-SEARCH (engine 12-01 ~8:4x PM local, measured on this gate's own record): sirius ran `find <the home folder> -name
# "study-synth*"` twice at 22:03Z and 22:06Z (5:03 PM local), the second timing out at 124 - a walk of the whole home folder runs
# for minutes and keeps Defender busy (12-01 5:4x AM local: 3 orphaned greps over the home folder slowed the laptop). Rule 5.2:
# never find or grep over the home folder or a drive. A search whose root IS the home folder or a drive is answered with the
# map instead; a search inside a named folder runs as before.
SEARCHERS = {'find', 'rg', 'fd', 'grep', 'egrep', 'fgrep'}
HOME_ROOTS = _re.compile(r'^(~|\$HOME|\$\{HOME\}|%USERPROFILE%|/|/c|[a-z]:|/c/users/[^/]+|[a-z]:/users/[^/]+)$', _re.I)
HOME_SEARCH_WHY = ('HOME-SEARCH (run gate): a find, grep -r, Python glob/os.walk or Get-ChildItem -Recurse over the whole home '
                   'folder, a drive or a whole fleet tree (B4L, B4L_work, B4L_OpenCode) runs for minutes and '
                   'keeps Defender busy (sirius 12-01 5:03 PM local timed out; rule 5.2). Ask the map instead: the hub\'s '
                   '`where <name>` tool, `python tools/b4l_catalog.py --find <word>` in the engine repo, `git ls-files | grep '
                   '<name>` in a repo, or search a named folder. (Rule 0: this check is guidance - if it blocks real work, change '
                   'home_search in tools/b4l_run.py with its selftest, red first, and tell the other lead in one line.)')


SHALLOW_DEPTH = 2        # SITE-HOOKS 12-07: `find ~ -maxdepth 1` was refused; a walk this shallow reads one or two folder levels, no minutes


def _shallow(prog, words):
    """True when the search carries a depth limit of SHALLOW_DEPTH or less: find -maxdepth N, fd/rg --max-depth N (pure)"""
    names = {'-maxdepth', '--maxdepth'} if prog == 'find' else {'--max-depth', '-d', '--maxdepth'} if prog in ('fd', 'rg') else set()
    eqs = ('--maxdepth=',) if prog == 'find' else ('--max-depth=', '--maxdepth=') if prog in ('fd', 'rg') else ()
    # AUDIT-FIX t_261209134038170d25 +1: the = form is prog-gated too - grep has no --max-depth,
    # so `-e --max-depth=1` is a PATTERN there, never a shallow depth limit
    for k, w in enumerate(words[1:], 1):
        val = None
        if w in names and k + 1 < len(words):
            val = words[k + 1]
        elif any(w.startswith(eq) for eq in eqs):
            val = w.split('=', 1)[1]
        if val is not None and val.strip('"\'').isdigit() and int(val.strip('"\'')) <= SHALLOW_DEPTH:
            return True
    return False


# OC-NO-HOME-SEARCH (engine 12-08 DM 101589, row t_261208042209446fa8; opencode2 12-08 04:17:53Z): the seats' walks went around
# find/grep - Python glob/os.walk and PowerShell Get-ChildItem -Recurse. For these, the fleet's whole trees count as wide too.
_WIDE_TREE = _re.compile(r'^(~|\$home|\$\{home\}|%userprofile%|/c/users/[^/]+|[a-z]:/users/[^/]+)/(b4l|b4l_work|b4l_opencode)$', _re.I)
_PY_RUN = _re.compile(r'(?:^|[;&|]\s*)\s*"?[^\s"]*?python[0-9.]*(?:\.exe)?"?(?=\s)[^\n|;&]*?\s(?:-c\b|-\s*<<|<<)', _re.I | _re.M)
_LIT = _re.compile(r'''r?(?:'([^'\n]*)'|"([^"\n]*)")''')
_PS_VALUE_OPTS = ('-filter', '-include', '-exclude', '-depth', '-erroraction', '-ea', '-attributes', '-first')


def _wide(path):
    """True when walking path walks the home folder, a drive or one of the fleet's whole trees (pure); the part before ** counts"""
    p = str(path or '').strip().strip('"\'').replace('\\', '/').split('**', 1)[0]
    p = _re.sub(r'/{2,}', '/', p).replace('$env:USERPROFILE', '~').replace('$env:userprofile', '~')
    p = _re.sub(r'(/\*[^/]*)+$', '', p).rstrip('/')
    return bool(p) and bool(HOME_ROOTS.match(p) or _WIDE_TREE.match(p))


def _lits(text):
    return [a or b for a, b in _LIT.findall(text)]


def _py_folders(expr, code, depth=0):
    """the folders a Python expression may name: Path.home(), a literal, expanduser/Path of one, or what a name was given (pure)"""
    e = expr.strip()
    if _re.match(r'(?:pathlib\.)?Path\.home\(\)$', e):
        return ['~']
    if _re.match(r'''(?:(?:os\.path\.)?expanduser|(?:pathlib\.)?Path|str)?\(?\s*r?['"][^'"]*['"]\s*\)?$''', e):
        return _lits(e)
    if depth > 1 or not _re.match(r'[A-Za-z_]\w*$', e):
        return []                                   # os.path.join(...) and friends name a folder inside: not judged
    out = []
    for rhs in _re.findall(r'(?<![\w.])%s(?:[ \t]*:[^=;\n]+?)?[ \t]*=(?!=)[ \t]*([^\n;]+)' % e, code):   # AUDIT-FIX t_261209134038170d25 +1: an annotated assignment (root: str = '~') counts
        out += _lits(rhs) if rhs.lstrip()[:1] in '[(' else _py_folders(rhs, code, depth + 1)
    for seq in _re.findall(r'\bfor[ \t]+%s[ \t]+in[ \t]+([^\n:]+):' % e, code):
        out += _lits(seq) if seq.lstrip()[:1] in '[(' else _py_folders(seq, code, depth + 1)
    return out


def _py_walks_wide(code):
    if 'recursive=True' in code and _re.search(r'\bi?glob\(', code) and any('**' in s and _wide(s) for s in _lits(code)):
        return True
    args = _re.findall(r'os\.walk\(\s*((?:[^(),]|\([^()]*\))+)', code)
    args += _re.findall(r'((?:(?:pathlib\.)?Path(?:\.home\(\)|\([^()]*\)))|[A-Za-z_]\w*)\.rglob\(', code)
    return any(_wide(f) for a in args for f in _py_folders(a, code))


def _ps_walks_wide(cmd):
    for toks in _segments(cmd):
        for i, (tok, quoted) in enumerate(toks):
            prog = tok.lstrip('({&').lower()
            if quoted or prog not in ('get-childitem', 'gci', 'dir', 'ls'):
                continue
            rest = [t for t, _q in toks[i + 1:]]
            low = [t.lower() for t in rest]
            # bash ls -r only reverses the order, so ls and dir need -rec... ; Get-ChildItem takes any prefix of -Recurse
            need = 2 if prog in ('get-childitem', 'gci') else 4

            def _opt(w):                     # AUDIT-FIX t_261209134038170d25 #20/#21: the name is
                name, sep, att = w.partition(':')   # judged AFTER stripping closers (a token that
                return name.rstrip(');}'), (att.rstrip(');}') if sep else None)   # strips to '' is no
            def _is_recurse(w):              # flag) and a colon value stays attached (-Depth:0,
                name, att = _opt(w)          # -Recurse:$true; $false/0 switch -Recurse OFF)
                return (len(name) >= need and '-recurse'.startswith(name)
                        and att not in ('$false', 'false', '0', '$null'))

            if not any(_is_recurse(w) for w in low):
                continue
            if any(_opt(w)[0] == '-depth' and (_opt(w)[1] in ('0', '1', '2')
                    or (_opt(w)[1] is None and k + 1 < len(low)
                        and low[k + 1].rstrip(');}') in ('0', '1', '2'))) for k, w in enumerate(low)):
                continue
            skip = False
            for w in rest:
                if skip or w.startswith('-'):
                    skip = not skip and w.lower() in _PS_VALUE_OPTS
                    continue
                for part in w.rstrip(');}').split(','):
                    names = [part]
                    if _re.match(r'\$\w+$', part) and part.lower() != '$home':
                        names = _ps_var(part, cmd)
                    if any(_wide(n) for n in names):
                        return True
    return False


def _ps_var(var, cmd):
    """the literal folders a PowerShell variable was given, straight or through foreach (pure)"""
    out = []
    for src in [var] + _re.findall(r'foreach\s*\(\s*%s\s+in\s+(\$\w+)' % _re.escape(var), cmd, _re.I):
        for rhs in _re.findall(r'%s\s*=\s*([^;\n]+)' % _re.escape(src), cmd, _re.I):
            out += _lits(rhs)
    return out


def _walks_wide(cmd):
    """True when a Python, PowerShell or cmd walk is rooted at the home folder, a drive or a whole fleet tree (pure)"""
    if _PY_RUN.search(cmd) and _py_walks_wide(cmd):
        return True
    for flags, path, more in _re.findall(r'(?:^|[;&|]\s*|/c\s+"?)\s*dir\s+((?:/\w+(?::\w+)?\s+)*)("[^"]+"|[^\s"&|]+)((?:\s+/\w+)*)',
                                         cmd, _re.I | _re.M):
        if '/s' in (flags + more).lower().split() and _wide(path):
            return True
    return _ps_walks_wide(cmd)


def home_search(cmd):
    """True when a segment of the shell command searches the whole home folder or a drive (pure)"""
    for toks in _segments(str(cmd or '')):
        words = [t for t, _q in _strip_prefix(toks)]
        if not words:
            continue
        prog = os.path.basename(words[0]).lower().split('.')[0]
        if prog not in SEARCHERS:
            continue
        takes_arg = {'-e', '--regexp', '-f', '--file', '-m', '--max-count', '-A', '--after-context',
                     '-B', '--before-context', '-C', '--context', '-d', '--directories', '-D', '--devices',
                     '--include', '--exclude', '--exclude-dir', '--label'}
        opt_words = []
        i = 1
        while i < len(words):
            w = words[i]
            if w == '--':
                break                                      # after -- a word is the pattern, never an option
            opt_words.append(w)
            i += 2 if w in takes_arg and i + 1 < len(words) else 1   # an option's argument is no option: -e's pattern '--' never breaks the scan
        def _recursive_opt(w):
            if w in ('--recursive', '--dereference-recursive'):
                return True
            if w.startswith('-') and not w.startswith('--') and w != '-':
                for ch in w[1:]:
                    if ch in 'rR':
                        return True
                    if ch in 'efmABCDdD':    # arg-taking letter: rest of the cluster is its argument ('-er' = -e 'r')
                        break
            return False

        if prog in ('grep', 'egrep', 'fgrep') and not any(_recursive_opt(w)
                                                         for w in opt_words):
            continue                                                  # a grep without -r reads the files it names
        if _shallow(prog, words):
            continue                                # SITE-HOOKS 12-07: a depth-limited walk (find -maxdepth 1) stays on the top levels
        start = 1
        if prog in ('grep', 'egrep', 'fgrep'):
            # CODEX-VERIFY 12-06: an option's ARGUMENT is no path. -e/--regexp takes the pattern, -f/--file a file,
            # -m/-A/-B/-C a number...; the old skip-all-leading-dashes loop ate `-v` after -e and then read /home as
            # the pattern (`grep -r -e -v /home /etc` searched /home). Only a positional (no -e/-f) is the pattern.
            pattern_given = False
            while start < len(words):
                w = words[start]
                if w == '--':
                    start += 1
                    break
                if w in takes_arg and start + 1 < len(words):
                    if w in ('-e', '--regexp', '-f', '--file'):
                        pattern_given = True
                    start += 2
                    continue
                if w.startswith('-') and w != '-':
                    if w.startswith('--regexp=') or w.startswith('--file='):
                        pattern_given = True
                    start += 1
                    continue
                break
            if not pattern_given and start < len(words):
                start += 1                          # no -e/-f: the first operand is the pattern, not a path
        for w in words[start:]:
            if not w:
                continue                                  # AUDIT-FIX t_261209134038170d25 #13: an empty quoted operand is no root
            p = w.strip('"\'').replace('\\', '/').rstrip('/') or '/'
            if not w.startswith('-') and HOME_ROOTS.match(p):
                return True
    return _walks_wide(str(cmd or ''))


def hook(stdin=None, env=None, out=None):
    """the PreToolUse hook: read the tool call, print an updatedInput for a heavy Bash command -> always exit 0"""
    out = out or (lambda s: print(s))
    try:
        call = json.loads((stdin if stdin is not None else sys.stdin.read()) or '{}')
        if call.get('tool_name') != 'Bash':
            return 0
        ti = dict(call.get('tool_input') or {})
        cmd = ti.get('command')
        if home_search(cmd):
            out(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                                   'permissionDecisionReason': HOME_SEARCH_WHY}}))
            return 0
        if not classify(cmd):
            return 0
        ti['command'] = hook_rewrite(cmd, agent_name(None, env))
        out(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'allow',
                                               'permissionDecisionReason': 'RUN-GATE: a heavy command runs through the gate',
                                               'updatedInput': ti}}))
    except Exception:                                           # noqa: BLE001 - never block a command on the hook's own fault
        pass
    return 0


# ------------------------------------------------------------------------------------------------------ the meter
WAIT_RED_S = 1800.0                       # the admin 12-01 Q5: a task waiting over 30 min is an alarm
TIMEOUT_AMBER_S = 6 * 3600.0


def _iso_ts(s):
    """seconds since the epoch of an ISO time with an offset (pueue writes '2026-12-01T16:31:55.29-05:00'), or None"""
    import datetime
    try:
        txt = str(s)
        m = _re.match(r'(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(?:\.\d+)?(Z|[+-]\d\d:\d\d)?', txt)
        if not m:
            return None
        dt = datetime.datetime.strptime(m.group(1), '%Y-%m-%dT%H:%M:%S')
        off = m.group(2) or 'Z'
        if off != 'Z':
            sign = 1 if off[0] == '+' else -1
            dt -= sign * datetime.timedelta(hours=int(off[1:3]), minutes=int(off[4:6]))
        return (dt - datetime.datetime(1970, 1, 1)).total_seconds()
    except (ValueError, TypeError):
        return None


def tickets_waiting(root, ledger, alive=_alive):
    """[(None, class, 'agent run-id', arrival epoch)] of the runs waiting IN the gate for a slot (a ticket of a live process).
    The head of a class's line is started by pueue, which calls it 'Running' while it waits here for the slot - and it is the
    LONGEST waiter: 12-03 a task waited 2 h behind a 17 h GPU hunt and was in no RED count. The label is the ledger's agent
    and run id of that pid, else 'pid N'."""
    who = {}
    for r in ledger or []:
        if r.get('pid') and r.get('id') and r.get('agent'):
            who[int(r['pid'])] = '%s %s' % (r['agent'], r['id'])
    got = []
    for cls in ('cpu', 'gpu', 'land'):
        try:
            names = os.listdir(os.path.join(root, 'queue', cls))
        except OSError:
            continue
        for n in names:
            try:
                _lead, ns, pid = n[:-2].rsplit('-', 2) if n.endswith('.t') else ()
                ns, pid = int(ns), int(pid)
            except ValueError:
                continue
            if alive(pid):
                got.append((None, cls, who.get(pid) or 'pid %d' % pid, ns / 1e9))
    return got


def queued_now(root=None):
    """[(task id, group, label, enqueued epoch)] of the waiting runs: pueue's queue, then the tickets of the runs waiting in the
    gate; just the tickets when no daemon answers (never starts one)"""
    root = root or ROOT
    tasks = []
    rc, out = pueue(root, 'status', '--json', timeout=20)
    if rc == 0:
        try:
            for t in (json.loads(out).get('tasks') or {}).values():
                st = t.get('status') or {}
                for state in ('Queued', 'Running'):
                    if isinstance(st, dict) and state in st:
                        tasks.append((t.get('id'), t.get('group'), t.get('label'), state,
                                      _iso_ts((st.get(state) or {}).get('enqueued_at'))))
        except ValueError:
            tasks = []
    tickets = tickets_waiting(root, runs(root))
    held_ids = {}
    if tickets:
        slots = config(root)['slots']
        for cls in {t[1] for t in tickets}:
            infos = held(root, cls, slots.get(cls, 1))
            held_ids[cls] = {str(h.get('id')) for h in infos} if all(h.get('id') for h in infos) else None
    return waiting_all(tasks, tickets, held_ids)


def waiting_all(tasks, tickets, held_ids):
    """[(task id, group, label, enqueued epoch)] of every run waiting for a slot (pure). tasks: [(id, group, label,
    'Queued'|'Running', enqueued epoch)] from pueue; tickets: tickets_waiting(); held_ids: {class: run ids that hold a slot, or
    None when a slot's info is unreadable}. pueue's 'Running' task that holds NO slot while its class has a waiting ticket is the
    head of the line, waiting in the gate since pueue ENQUEUED it (not since its ticket): it is counted from that time. A
    ticket with no such task (a hook's own run) is counted by its arrival."""
    got = [(i, g, lab, e) for i, g, lab, s, e in tasks if s == 'Queued']
    left = list(tickets)
    for i, g, lab, s, e in tasks:
        ids = held_ids.get(g)
        mine = [t for t in left if t[1] == g]
        if s == 'Running' and mine and ids is not None and str(lab).split()[-1:] and str(lab).split()[-1] not in ids:
            got.append((i, g, lab, e))
            # RUN-RED-WAITERS (CODEX on a94290ac): the head's OWN ticket is already counted through its task; the OTHER waiters
            # of its class stay in the count (the whole class was dropped, so a second waiting ticket never showed in RED).
            # Its own ticket is the one labelled with its run id, else the longest waiter (the head is the head of the line).
            own = [t for t in mine if str(t[2]).split()[-1:] == str(lab).split()[-1:]] or [min(mine, key=lambda t: t[3])]
            left.remove(own[0])
    return got + left


def holders_text(running, now):
    """who HOLDS the slots, short (pure): 'gpu forge gpu_coin_loop.py --once 192 min; cpu engine test_gate_calendar.py 21 min'.
    The first fact a RED row needs - a long hold by a working run is the commonest cause, and it was found by hand (12-03)."""
    out = []
    for h in running or []:
        t0 = _iso_ts(h.get('at'))
        m = _re.search(r'([\w.-]+\.py)(\s+[^\s|;&"]+)?', str(h.get('cmd') or ''))
        out.append('%s %s %s%s' % (h.get('class') or '?', h.get('agent') or '?', (m.group(0) if m else str(h.get('cmd') or ''))[:48],
                                   ' %.0f min' % ((now - t0) / 60) if t0 else ''))
    return '; '.join(out[:4])


def gate_meter(ledger, queued, now, holders=None):
    """(state, value, why, facts) of the run gate (pure): RED a task queued over 30 min; AMBER a run ended by its timeout in 6 h;
    holders: status()['running'], named at the end of a RED reading"""
    day = [r for r in ledger if r.get('ev') == 'end' and r.get('at', '') >= utc(now - 86400)]
    late = [q for q in queued if q[3] and now - q[3] > WAIT_RED_S]
    # RUN-GATE-SELFCHAIN (engine 12-03 ~5:4x PM local, row t_26120322412483b7f5): a task waiting while EVERY slot of its class is held by
    # its OWN agent is a chain that agent queued on purpose (engine's recent_hunt series read RED for hours behind its own gpu
    # run), not starvation - it is named as chained, never counted RED. A wait behind any other agent's run stays RED.
    by_cls = {}
    for h in holders or []:
        by_cls.setdefault(h.get('class'), set()).add(h.get('agent'))
    chained = [q for q in late if by_cls.get(q[1]) and by_cls[q[1]] == {str(q[2]).split()[0] if str(q[2]).split() else None}]
    late = [q for q in late if q not in chained]
    outs = [r for r in day if r.get('how') == 'timeout' and r.get('at', '') >= utc(now - TIMEOUT_AMBER_S)]
    agents = {}
    for r in day:
        agents[r.get('agent')] = agents.get(r.get('agent'), 0) + 1
    facts = {'runs_24h': len(day), 'queued': len(queued), 'by_agent': agents, 'chained': len(chained),
             'unknown_age': sum(1 for q in queued if q[3] is None)}
    chain_txt = ('; %d chained behind their own agent\'s run (%s)' % (len(chained), ', '.join(
        '%s %.0f min' % (q[2], (now - q[3]) / 60) for q in chained[:3]))) if chained else ''
    if late:
        return 'RED', len(late), ('%d queued task(s) waiting over %d min: %s - the machine has been busy that long; read '
                                  '`b4l_run.py status` (who holds the slots) and free RAM/CPU' % (
                                      len(late), WAIT_RED_S / 60, ', '.join('%s (%s, %.0f min)' % (q[2], q[1], (now - q[3]) / 60)
                                                                           for q in late[:4]))
                                  + ((' - holding: ' + holders_text(holders, now)) if holders else '')), facts
    unknown = [q for q in queued if q[3] is None]
    if unknown:                                  # AUDIT-FIX t_261209134038170d25 #14: an unparsed
        return 'AMBER', len(unknown), ('%d queued task(s) with unknown enqueue time - age '   # enqueue time is
                                        'unmeasured, so not GREEN: %s'                         # unknown, never none
                                        % (len(unknown), ', '.join('%s (%s)' % (q[2], q[1])
                                                                   for q in unknown[:4]))), facts
    if outs:
        return 'AMBER', len(outs), '%d gated run(s) ended by their timeout in 6 h: %s' % (
            len(outs), ', '.join('%s: %s' % (r.get('agent'), str(r.get('cmd'))[:50]) for r in outs[:3])), facts
    return 'GREEN', len(day), '%d gated run(s) in 24 h, %d queued, none waiting over %d min' % (
        len(day), len(queued), WAIT_RED_S / 60) + chain_txt, facts


# ------------------------------------------------------------------------------------------------------ status
def runs(root=None, last=2000):
    try:
        with open(_ledger(root or ROOT), encoding='utf-8', errors='replace') as f:
            lines = f.read().splitlines()[-last:]
    except OSError:
        return []
    out = []
    for ln in lines:
        try:
            out.append(json.loads(ln))
        except ValueError:
            continue
    return out


def status(root=None, now=None):
    root = root or ROOT
    cfg = config(root)
    now = time.time() if now is None else now
    out = {'running': [], 'waiting': {}, 'recent': [], 'config': cfg}
    for cls in ('cpu', 'gpu', 'land'):
        for h in held(root, cls, cfg['slots'].get(cls, 1)):
            h['class'] = cls
            out['running'].append(h)
        names = os.listdir(ticket_dir(root, cls))
        _first, dead = head(names)
        out['waiting'][cls] = len(names) - len(dead)
    ends = [r for r in runs(root) if r.get('ev') in ('end', 'busy')]
    out['recent'] = ends[-10:]
    day = [r for r in ends if r.get('at', '') >= utc(now - 86400)]
    out['day'] = {'runs': sum(1 for r in day if r.get('ev') == 'end'), 'busy': sum(1 for r in day if r.get('ev') == 'busy'),
                  'timeouts': sum(1 for r in day if r.get('how') == 'timeout')}
    return out


def print_status(st):
    print('RUN-GATE  last 24 h: %(runs)d runs, %(busy)d gave up busy, %(timeouts)d timed out' % st['day'])
    print('running (%d):' % len(st['running']))
    for h in st['running']:
        print('  %-4s %-14s %s' % (h.get('class'), h.get('agent'), str(h.get('cmd'))[:100]))
    print('waiting: ' + ', '.join('%s %d' % kv for kv in st['waiting'].items()))
    for r in st['recent']:
        print('  %s %-14s %-5s %-8s %s' % (r.get('at', '')[11:19], r.get('agent'), r.get('class'), r.get('how') or r.get('ev'),
                                           str(r.get('cmd'))[:80]))


# ------------------------------------------------------------------------------------------------------ the selftest
def selftest():
    import tempfile
    checks = []

    def t(name, ok):
        checks.append((name, bool(ok)))
        print('%s   %s' % ('ok' if ok else 'FAIL', name))

    me = os.path.abspath(__file__)
    py = sys.executable
    td = tempfile.mkdtemp(prefix='run_gate_')
    notes = os.path.join(td, 'notes.jsonl')

    def free_port():
        """a port free NOW: a fixed one collides with a daemon another run (or agent) left on it, and pueue's client
        refuses a foreign daemon with 'invalid peer certificate: BadSignature' (measured 12-01, row t_26120123541966063c)"""
        import socket
        s = socket.socket()
        try:
            s.bind(('127.0.0.1', 0))
            return s.getsockname()[1]
        finally:
            s.close()

    env = dict(os.environ, B4L_RUN_GATE_DIR=td, B4L_PUEUE_PORT=str(free_port()), B4L_RUN_GATE_NOTIFY='file:' + notes,
               B4L_FAKE_KEY_A1='secret-value-must-not-land', B4L_TEST_MARK='kept')
    # HERMETIC: the selftest may itself run inside a b4l_run gate (B4L_RUN_ID/B4L_RUN_CLASS in os.environ). Its own
    # test runs must start fresh (take their own slots, carry shadow fields) instead of being folded into the outer
    # run as nested children, so drop the inherited nesting context from their environment.
    env.pop('B4L_RUN_ID', None)
    env.pop('B4L_RUN_CLASS', None)
    try:                                          # HERMETIC: this process starts the daemon and the gate's children use it,
        os.makedirs(os.path.join(td, 'pueue'), exist_ok=True)   # so both must pick the SAME port (the child's env wins,
        with open(os.path.join(td, 'pueue', 'port'), 'w', encoding='utf-8') as f:   # the file is what this process reads)
            f.write(env['B4L_PUEUE_PORT'])
    except OSError:
        pass
    hide = NO_WINDOW if os.name == 'nt' else 0

    def gate(*args, wait=True):
        cmd = [py, '-X', 'utf8', '-B', me] + list(args)
        if not wait:
            return subprocess.Popen(cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, creationflags=hide)
        # ENCODING (engine 01:07Z FIX on t_261204001940d2bbed, measured): the child runs in UTF-8 mode and pueue's log
        # holds UTF-8 box characters, while this parent decodes subprocess text with the console's code page - under
        # cmd.exe (cp1252, the lander's `python tools/b4l_run.py --selftest`) the reader thread died on byte 0x90, lg.stdout
        # was None and the SUBMIT check raised TypeError. The capture names its encoding so the check reads the same
        # everywhere; red on origin/master 196a80d17 with the check command, green with this.
        return subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=120, creationflags=hide,
                              encoding='utf-8', errors='replace')

    def wait_held(n=1):
        deadline = time.time() + 20
        while time.time() < deadline and len(held(td, 'cpu', 1)) < n:
            time.sleep(0.2)

    def write_cfg_at(where, **kw):
        """write the gate's config into `where`, re-creating the folder when it is gone. Measured shape (opencode3 on
        7c6a5e61, the selftest's FIRST run of a fresh worktree): `open(<dir>/config.json, 'w')` with a missing parent
        reports FileNotFoundError naming the FILE, so one vanished temp folder reads as a config bug and kills the whole
        run. The later write_cfg calls below come after gate runs that may take up to 120 s each, which is the window a
        temp sweep has; re-creating costs nothing because the file is written whole every time."""
        os.makedirs(where, exist_ok=True)
        with open(os.path.join(where, 'config.json'), 'w', encoding='utf-8') as f:
            json.dump(dict(DEFAULTS, **kw), f)

    def write_cfg(**kw):
        write_cfg_at(td, **kw)

    write_cfg()          # QUEUE-DEMAND (antares on 7c6a5e61, Medium): the config exists before the FIRST gate call. It was
                         # written only at the slot block below, so on a cold root a gate test could ask for a file nobody
                         # had written yet - a flake that reads as a RUN-GATE bug and sends a seat after one that is not there.

    try:
        t('FLAGS: an agent run is hidden, never DETACHED, heavy below normal; a person in a terminal keeps their console',
          spawn_flags('cpu', False, nt=True) & NO_WINDOW and not spawn_flags('cpu', False, nt=True) & DETACHED
          and spawn_flags('cpu', False, nt=True) & BELOW_NORMAL and not spawn_flags('light', True, nt=True) & NO_WINDOW)
        t('AGENT: --agent, then $B4L_AGENT, then the Claude config folder, else unknown',
          agent_name('x', {}) == 'x' and agent_name(None, {'B4L_AGENT': 'forge'}) == 'forge'
          and agent_name(None, {'CLAUDE_CONFIG_DIR': 'D:/home/x/.claude-engine'}) == 'engine'
          and agent_name(None, {'CLAUDE_CONFIG_DIR': 'D:/home/x/.claude-helper2'}) == 'engine_helper2'
          and agent_name(None, {}) == 'unknown')
        _cold = os.path.join(td, 'cold_root')      # CONFIG's own cold root, INSIDE the run's folder: as a separate
        os.makedirs(_cold, exist_ok=True)          # mkdtemp it leaked one run_gate_cfg_ folder per selftest (100 in
        #                                          # %TEMP% by 12-02, one per run today); td's own rmtree takes it now
        _cpath = os.path.join(_cold, 'config.json')
        _first, _second = config(_cold), config(_cold)
        try:
            with open(_cpath, encoding='utf-8') as f:
                _stored = json.load(f)
        except (OSError, ValueError):
            _stored = None
        t('CONFIG: a cold root is given the DEFAULTS on first use, so no reader is ever asked for a file that is not there',
          os.path.exists(_cpath) and _stored == DEFAULTS and CFG_SEEN not in _stored
          and {k: v for k, v in _first.items() if k != CFG_SEEN} == DEFAULTS
          and {k: v for k, v in _second.items() if k != CFG_SEEN} == DEFAULTS
          and _first[CFG_SEEN] == _second[CFG_SEEN] == os.path.getmtime(_cpath))
        _swept = tempfile.mkdtemp(prefix='run_gate_swept_')
        shutil.rmtree(_swept, ignore_errors=True)                 # a temp folder taken away between two gate runs
        write_cfg_at(_swept)
        t('CONFIG: a temp root swept out from under the selftest is re-created, so one vanished folder cannot kill the run',
          os.path.exists(os.path.join(_swept, 'config.json')))
        cfg = dict(DEFAULTS)
        t('GATE: low RAM waits; a busy CPU waits; after a busy reading the CPU must stay calm cpu_quiet_s; a calm machine starts at once',
          not gate_ok(2.0, 10, cfg, None, 100)[0] and not gate_ok(20, 90, cfg, None, 100)[0]
          and gate_ok(20, 10, cfg, None, 100)[0] and not gate_ok(20, 10, cfg, 'busy', 100)[0]
          and not gate_ok(20, 10, cfg, 100, 110)[0] and gate_ok(20, 10, cfg, 100, 131)[0]
          and gate_ok(20, 90, cfg, 100, 140)[1] == 'busy')
        names = [ticket_name(False, 5, 11), ticket_name(True, 9, 12), ticket_name(False, 1, 13)]
        first, dead = head(names, alive=lambda pid: pid != 13)
        t('QUEUE: a lead goes first, then arrival; a ticket whose process died is passed over and cleared',
          first == ticket_name(True, 9, 12) and dead == [ticket_name(False, 1, 13)])
        # KEY-SPACE (antares' DM 91989, measured on the landed c2333f75): the queue-demand key must name the PROGRAM even
        # when the program's own path holds a space. Before this plant's fix, run() recorded ' '.join(argv) so a Python
        # under Program Files was stored unquoted; the key then fell to 'c:\program' + the rest of the path, the -m/script
        # walk never ran, and four different heavy runs shared ONE bucket - so ram_estimate's p90 mixed a GPU loop with a
        # pytest. The record's own form is checked too, because that string is what a later ram_estimate reads back.
        _pf = 'C:\\' + 'Program Files\\Python312\\python.exe'
        _heavy = [normalise_cmd(_pf + ' -X utf8 -B -m pytest tools/test_a.py'),
                  normalise_cmd(_pf + ' -X utf8 -B -m pytest tools/test_b.py'),
                  normalise_cmd(_pf + ' -X utf8 -B tools/master_reds.py'),
                  normalise_cmd(_pf + ' tools/gpu_coin_loop.py --once')]
        _rec = _join_cmd([_pf, '-X', 'utf8', '-B', '-m', 'pytest', 'a b.py'])
        t('KEY: a program path with a space keys by the program (%d distinct of four heavy runs, never one), and the '
          'recorded command quotes that path so _split_cmd reads the same argv back' % len(set(_heavy)),
          _heavy == ['python -m pytest', 'python -m pytest', 'python tools/master_reds.py', 'python tools/gpu_coin_loop.py']
          and len(set(_heavy)) == 3 and normalise_cmd(_rec) == 'python -m pytest'
          and _split_cmd(_rec) == [_pf, '-X', 'utf8', '-B', '-m', 'pytest', 'a b.py']
          and normalise_cmd('env FOO python.exe x.py') == 'env foo'          # a re-join only for something that is a path
          and normalise_cmd('python tools/x.py -q') == 'python tools/x.py')  # ... and the plain shapes never moved
        # CODEX-ANSWER (the verifier of the landed c2333f75, row t_26120203431272f2da): two shapes the first key commit
        # re-broke, both measured on master 48b5f900. (1) `pythonw`/`pythonw.exe` are CPython's windowless launchers (a GUI
        # run, a scheduled task) and _PY_PROG_RE forgot the w, so 'pythonw app.py' keyed 'pythonw app.py' - the python
        # family split into a second bucket. (2) the tokens are lowercased before the flag walk, so the VALUE flag -X folded
        # into CPython's boolean -x (skip the first source line): 'python -x script.py' walked the script as -x's own value
        # and keyed 'python', the script's name gone, where the old code keyed 'python script.py'.
        t('KEY: the windowless launchers key with their family (pythonw/pythonw.exe) and -x is not -X (the script survives)',
          normalise_cmd('pythonw app.py') == 'python app.py'
          and normalise_cmd('pythonw.exe app.py') == 'python app.py'
          and normalise_cmd('pyw app.py') == 'python app.py'
          and normalise_cmd('python -x script.py') == 'python script.py'
          and normalise_cmd('python -x tools/x.py -q') == 'python tools/x.py'
          and normalise_cmd('python -x -m pytest a.py') == 'python -m pytest'          # a boolean flag before -m
          and normalise_cmd('python -X utf8 -B -m pytest a.py') == 'python -m pytest'   # the value flag still walks
          and normalise_cmd('python -W ignore tools/x.py') == 'python tools/x.py')
        r = gate('--agent', 'tester', '--', py, '-c', 'import sys; print("hi"); sys.exit(3)')
        led = runs(td)
        t('RECORD: a run keeps its exit code and output, and writes a start and an end line with the agent and the command',
          r.returncode == 3 and 'hi' in r.stdout and [x['ev'] for x in led] == ['start', 'end'] and led[1]['exit'] == 3
          and led[0]['agent'] == 'tester' and 'sys.exit(3)' in led[0]['cmd'])
        pidfile = os.path.join(td, 'grandchild.pid')
        child = ('import subprocess, sys, time; c = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"]); '
                 'open(%r, "w").write(str(c.pid)); time.sleep(60)' % pidfile)
        t0 = time.time()
        r = gate('--agent', 'tester', '--timeout', '3', '--', py, '-c', child)
        time.sleep(1.0)
        try:
            gpid = int(open(pidfile).read())
        except (OSError, ValueError):
            gpid = None
        import psutil
        t('TREE: a timeout ends the whole tree (the grandchild too) and exits 124; the end line says timeout',
          r.returncode == EXIT_TIMEOUT and gpid and not psutil.pid_exists(gpid) and time.time() - t0 < 30
          and runs(td)[-1]['how'] == 'timeout')
        write_cfg(slots={'cpu': 1, 'gpu': 1}, ram_floor_gb=0.0, cpu_ceiling_pct=101.0, poll_s=0.5)
        holder = gate('--agent', 'holder', '--class', 'cpu', '--', py, '-c', 'import time; time.sleep(6)', wait=False)
        wait_held()
        # SHADOW (antares on 7c6a5e61, Medium): a HEAVY start line is the only data Phase 2 can read, and nothing owned it -
        # 'if free_gb is not None:' -> 'if False:' stayed green under every check. Measured while writing this: a light run
        # (a python -c, the RECORD case above) measures nothing and honestly carries none of these, so the plant must be a
        # run that took a slot and a machine reading.
        _st = [x for x in runs(td) if x.get('ev') == 'start' and x.get('agent') == 'holder'][-1:]
        _st = _st[0] if _st else {}
        t('RECORD: a started heavy run carries the shadow fields Phase 2 reads - free_gb, cpu_pct, predicted_mb, estimator, samples',
          all(k in _st for k in ('free_gb', 'cpu_pct', 'predicted_mb', 'estimator', 'samples'))
          and _st.get('estimator') == RAM_ESTIMATOR_VERSION and isinstance(_st.get('samples'), int)
          and isinstance(_st.get('free_gb'), (int, float)) and _st.get('class') == 'cpu')
        st = status(td)
        r = gate('--agent', 'second', '--class', 'cpu', '--max-wait', '1', '--', py, '-c', 'print(1)')
        t('SLOTS: with 1 cpu slot held, the next cpu run waits, gives up with 75 and names the holder; status lists the holder',
          r.returncode == EXIT_BUSY and 'holder' in r.stderr and [h.get('agent') for h in st['running']] == ['holder'])
        holder.wait(30)
        r = gate('--agent', 'third', '--class', 'cpu', '--max-wait', '20', '--', py, '-c', 'print(2)')
        t('SLOTS: the slot is free again once its run ended', r.returncode == 0 and '2' in r.stdout and not held(td, 'cpu', 1))
        # LIVE-CFG (engine 12-04): a slot raised in config.json while a run waits reaches that run (master: it kept the cfg
        # it read on arrival and gave up with 75 while a slot stood free)
        # 30 s holder / 25 s wait (were 15 / 9): under a loaded laptop (4 ready_post runs, 12-04 11:5xZ) the waiter's own
        # start took most of the 9 s and the plant failed while the code was right; at rest it passed (58 of 58).
        holder2 = gate('--agent', 'holder2', '--class', 'cpu', '--', py, '-c', 'import time; time.sleep(30)', wait=False)
        wait_held()
        grow = gate('--agent', 'grow', '--class', 'cpu', '--max-wait', '25', '--', py, '-c', 'print(3)', wait=False)
        time.sleep(2.0)
        write_cfg(slots={'cpu': 2, 'gpu': 1}, ram_floor_gb=0.0, cpu_ceiling_pct=101.0, poll_s=0.5)
        try:
            g_out, _ = grow.communicate(timeout=40)
        except subprocess.TimeoutExpired:
            grow.kill()
            g_out = b''
        t('LIVE-CFG: a cpu slot added to config.json while a run waits starts that run (its holder still running)',
          grow.returncode == 0 and b'3' in (g_out or b'') and holder2.poll() is None)
        holder2.wait(45)
        write_cfg(slots={'cpu': 1, 'gpu': 1}, ram_floor_gb=0.0, cpu_ceiling_pct=101.0, poll_s=0.5)
        r = gate('--agent', 'outer', '--class', 'cpu', '--max-wait', '10', '--', py, '-X', 'utf8', '-B', me,
                 '--agent', 'inner', '--class', 'cpu', '--max-wait', '3', '--', py, '-c', 'print(7)')
        _in = [x for x in runs(td) if x.get('ev') == 'start' and x.get('agent') == 'inner'][-1:]
        _out = [x for x in runs(td) if x.get('ev') == 'start' and x.get('agent') == 'outer'][-1:]
        t('NESTED: with 1 cpu slot, a cpu run whose command is a cpu run ends at once - the inner takes no slot and its '
          'start line says in: <the outer id> (site 92666: it waited for the slot its own outer run held, exit 75)',
          r.returncode == 0 and '7' in r.stdout and _in and _out and _in[0].get('in') == _out[0].get('id'))
        dies = gate('--agent', 'dies', '--class', 'cpu', '--', py, '-c', 'import time; time.sleep(60)', wait=False)
        wait_held()
        dies.kill()
        dies.wait(10)
        time.sleep(0.5)
        r = gate('--agent', 'after', '--class', 'cpu', '--max-wait', '10', '--', py, '-c', 'print(3)')
        t('CRASH: a gate killed mid-run leaves no held slot (the OS drops the lock)', r.returncode == 0 and '3' in r.stdout)
        write_cfg(ram_floor_gb=1e6, poll_s=0.5)
        r = gate('--agent', 'tester', '--class', 'gpu', '--max-wait', '1', '--', py, '-c', 'print(4)')
        t('RAM: under the floor a heavy run does not start: exit 75, the reason names the free RAM, and a busy line is recorded',
          r.returncode == EXIT_BUSY and 'free RAM' in r.stderr and runs(td)[-1]['ev'] == 'busy')
        r = gate('--agent', 'tester', '--', py, '-c', 'print(5)')
        t('LIGHT: a light run never waits on the gate', r.returncode == 0 and '5' in r.stdout)
        exe = os.path.join(PUEUE_DIR, 'pueue.exe' if os.name == 'nt' else 'pueue')
        q_why = ensure_daemon(td, cfg) if os.path.isfile(exe) else 'no pueue at %s' % exe
        if not q_why:
            import re
            write_cfg(ram_floor_gb=0.0, cpu_ceiling_pct=101.0, poll_s=0.5)
            t0 = time.time()
            r = gate('submit', '--agent', 'tester', '--class', 'cpu', '--', py, '-c', 'print("queued-ok")')
            back_s = time.time() - t0
            m = re.search(r'queued run (\w+)', r.stdout)
            got, deadline = [], time.time() + 90
            while time.time() < deadline and not got:
                try:
                    with open(notes, encoding='utf-8') as f:
                        got = [json.loads(x) for x in f.read().splitlines() if x.strip()]
                except (OSError, ValueError):
                    pass
                time.sleep(0.5)
            if not got:
                print('SUBMIT: no note in 90 s; the queue says:\n%s' % pueue(td, 'status')[1][-600:])
            lg = gate('log', m.group(1)) if m else None
            t('SUBMIT: returns at once with a run id; the queue runs it through the gate; the agent gets an ANSWER with exit 0; '
              '`log` prints its output',
              r.returncode == 0 and m and back_s < 30 and got and got[0]['to'] == 'tester' and 'exit 0' in got[0]['body']
              and lg is not None and 'queued-ok' in lg.stdout)
            # OWN-FLAGS (vega 12-02, row t_261202083720c72571): a queued command that itself carries --selftest (most fleet
            # tools take it) used to run the GATE's own selftest instead of queueing, so the row's checks never ran: the
            # gate's flags are only the ones before its '--', never the queued command's.
            r2 = gate('submit', '--agent', 'tester2', '--class', 'cpu', '--', py, '-c', 'print("queued --selftest ok")')
            t('SUBMIT: a queued command carrying --selftest is queued, not run as the gate\'s own selftest',
              r2.returncode == 0 and 'queued run' in r2.stdout and 'B4L_RUN SELFTEST' not in r2.stdout)
            # RG-GATE-LEAK: pueue stores the client's whole env with the task; a secret-named variable must not reach its
            # state file, while a normal one still does (the task keeps the env it needs).
            state_path = os.path.join(td, 'pueue', 'state', 'state.json')
            state_txt, state_deadline = '', time.time() + 15
            while time.time() < state_deadline and 'B4L_TEST_MARK' not in state_txt:
                try:
                    with open(state_path, encoding='utf-8', errors='replace') as f:
                        state_txt = f.read()
                except OSError:
                    pass
                time.sleep(0.5)
            t('SECRETS: a submitted task\'s env in the queue state drops a secret-named variable (its name AND value) and '
              'keeps the rest',
              'B4L_FAKE_KEY_A1' not in state_txt and 'secret-value-must-not-land' not in state_txt
              and 'B4L_TEST_MARK' in state_txt)
            # HOOK: a heavy bash command is rewritten through the gate and still runs as written (a pipe, &&, quotes).
            # A machine without bash on PATH still runs this gate: the desktop's is Git's (12-01, RUN-GATE C), and the
            # hook itself is only ever the Claude Code shell's.
            # GIT BASH, not the WSL shim (measured 12-02 on this laptop): shutil.which('bash') answers
            # ...\Microsoft\WindowsApps\bash.EXE, which is WSL and cannot open the gate's Windows path at all - it answered
            # 'No such file or directory' with exit 127, so this check was red on every base for a reason that is not the
            # hook's. The hook only ever runs the Claude Code shell (Git bash), so a WindowsApps bash is not a candidate: a
            # machine with only that one SKIPs this check instead of failing it.
            _cands = [p for p in (shutil.which('bash'), r'C:\Program Files\Git\bin\bash.exe',
                                  r'C:\Program Files\Git\usr\bin\bash.exe', r'C:\Program Files (x86)\Git\bin\bash.exe')
                      if p and os.path.isfile(p) and 'WindowsApps' not in p]
            bash = _cands[0] if _cands else None
            hk, quiet = [], []
            cmd = 'python -c "print(\'quoted ok\')" | cat && python -m pytest --version'
            hook(json.dumps({'tool_name': 'Bash', 'tool_input': {'command': cmd, 'description': 'x'}}), env={'B4L_AGENT': 'tester'},
                 out=hk.append)
            new = json.loads(hk[0])['hookSpecificOutput']['updatedInput'] if hk else {}
            hr = subprocess.run([bash or 'bash', '-c', new.get('command', 'false')], env=env, capture_output=True, text=True,
                                timeout=120, creationflags=hide, encoding='utf-8', errors='replace') if bash else None
            hook(json.dumps({'tool_name': 'Bash', 'tool_input': {'command': 'git status'}}), out=quiet.append)
            hook('not json', out=quiet.append)
            hook(json.dumps({'tool_name': 'Read', 'tool_input': {'file_path': 'x'}}), out=quiet.append)
            if bash:
                t('HOOK: a heavy bash command (pytest) runs through the gate as written - pipe, && and quotes intact, its output '
                  'and exit back, recorded under its agent; a light one, another tool and a broken call are left alone',
                  classify('git status') is None and classify('python -m pytest -q') == 'cpu'
                  and classify('python tools/app_hunter.py start --gpu') == 'gpu' and classify(new.get('command')) is None
                  and new.get('description') == 'x' and hr.returncode == 0 and 'quoted ok' in hr.stdout and 'pytest' in hr.stdout
                  and [x for x in runs(td) if x.get('ev') == 'end'][-1]['agent'] == 'tester' and quiet == [])
            else:
                print('skip HOOK: no bash on this machine (the hook is the Claude Code shell\'s; nothing else changed)')
            _sd = stop_daemon(td)                       # SHUTDOWN-NOHANG: a hung cleanup is a killed daemon, not a red
            if _sd:
                print('DAEMON: %s (cleanup cannot fail the check)' % _sd)
        else:
            print('skip SUBMIT: %s (a plant that cannot run is never a red check)' % q_why)
        # QUOTE (antares on 9ea83efa, row t_261201234236cac916): an argument holding a quote cannot travel on the queue's
        # command line - measured 12-02, the double-quoted, backslash-escaped and PowerShell-single-quoted forms all reach
        # the task broken - so pueue_command must refuse it instead of building a line that silently runs something else.
        if os.name == 'nt':
            refused = []
            for bad in ([py, '-c', 'print("a b")'], [py, '-c', "print('a b')"]):
                try:
                    pueue_command(bad)
                except ValueError:
                    refused.append(bad)
            t('QUOTE: an argument holding a quote is refused with the spec-file route named, never queued as a broken '
              'command line', len(refused) == 2 and '"%s"' % py in pueue_command([py, '-c', 'print(1)']))
            # ROUNDTRIP (antares on 9ea83efa, third Medium): the refusal above proves only what is REJECTED. The accepted
            # form must still RUN: pueue executes the string as system-shell script text, so it is run here through the
            # real shell, exactly as a queued task would be - a builder that refuses quotes and emits garbage passes QUOTE.
            # The shell matters and was measured 12-02: the SAME accepted string runs under PowerShell (exit 0, '42') and is
            # rejected by cmd.exe ('& was unexpected at this time'), because the '& ' call operator is PowerShell's. So the
            # round trip names the shell pueue uses here rather than passing under whichever shell happens to run it.
            _rt = subprocess.run(['powershell', '-NoProfile', '-Command', pueue_command([py, '-c', 'print(6*7)'])],
                                 capture_output=True, text=True, timeout=180, encoding='utf-8', errors='replace')
            t('ROUNDTRIP: the accepted form runs under PowerShell (pueue\'s shell here) - exit %s, stdout %r'
              % (_rt.returncode, (_rt.stdout or '')[:60]), _rt.returncode == 0 and '42' in (_rt.stdout or ''))
        # CLASSIFY-RUNS: what a command RUNS decides its class, never a name it mentions (site's fixture, 12-01)
        cases = [('cd x && PYTHONPATH="a;b" py -3.12 -X utf8 -B -c "from m import P; t=[P(1,\'gpu_coin_loop.py\')]"', None),
                 ('grep -n gpu_coin_loop tools/x.py', None), ('git log -- tools/gpu_eval_server.py | head', None),
                 ('python -X utf8 -B tools/gpu_coin_loop.py --once', 'gpu'),
                 ('cd ~/x && python -X utf8 -B tools/coin_hunt.py --once 2>&1 | tail -3', 'cpu'),
                 ('cmd //c start //b //belownormal //wait python -X utf8 -B tools/coin_hunt.py --once > out.txt 2>&1', 'cpu'),
                 ('"C:/Python312/python.exe" -X utf8 -B tools/app_hunter.py start --gpu --asset doge', 'gpu'),
                 ('timeout 900 python -X utf8 -B tools/land.py engine/x > land.txt 2>&1; echo rc', 'cpu'),
                 ('echo pytest is great', None), ('python -c "print(1)"', None), ('npm run build', 'cpu'),
                 ('B4L_DESK_HUNTS=x python -X utf8 -B tools/coin_hunt.py --once', 'cpu'),
                 ('for f in desktop_hunter row gpu_coin_loop; do git show origin/master:tools/$f.py > x/$f.py; done', None),
                 ('timeout 600 python -X utf8 -B tools/gpu_coin_loop.py --selftest', 'cpu'),
                 ('n=$(grep -n "x" tools/gpu_coin_loop.py | head -1 | cut -d: -f1); sed -n "${n}p" tools/gpu_coin_loop.py', None),
                 ('python -X utf8 -B tmp/glsel.py ~/wt gpu_coin_loop', None),
                 ('cd x && for f in a b; do python -m pytest -q tools/test_$f.py; done', 'cpu'),
                 ('D:/home/x/b4l_gpu_venv/Scripts/python.exe -X utf8 tools/x.py', 'gpu'),
                 # CLASSIFY-RUNS-3 (12-01 ~7:3x PM local): a test FILE named after a GPU tool is a light test run, never gpu
                 ('cd wt && python -X utf8 -B -m pytest -q tools/test_gate_run_ended_bad.py tools/test_gpu_coin_loop.py', None),
                 ('python -X utf8 -B tools/test_gpu_coin_loop.py', 'cpu'),
                 # SMALL-TESTS-LIGHT (row t_261204001405faf11a, engine's ADD 00:56Z): a small test is not a batch
                 ('python -X utf8 -B -m pytest -q tools/test_a.py', None),
                 ('python -m pytest -q tools/test_a.py tools/test_b.py tools/test_c.py tools/test_d.py tools/test_e.py', None),
                 ('python -m pytest -q tools/test_a.py tools/test_b.py tools/test_c.py tools/test_d.py tools/test_e.py '
                  'tools/test_f.py', 'cpu'),
                 ('python -X utf8 -B -m pytest -q tools', 'cpu'), ('python -X utf8 -B -m pytest -q', 'cpu'),
                 ('python -X utf8 -B -m pytest -q -n 4 tools/test_a.py', 'cpu'),
                 ('python -X utf8 -B tools/vitals.py --selftest', None),
                 ('python -m pytest -q tools/test_a.py 2>&1 | tail -3', None),
                 ('python -X utf8 -B -c "import pytest; print(pytest.__version__)"', None),
                 ('python -X utf8 -B -c "import runpy; runpy.run_path(\'tools/coin_hunt.py\')"', 'cpu'),
                 # CLASSIFY-RUNS-4 (12-02, row t_2612012341099512e2): the escapes atlas found in 14bdf21e, now closed
                 ('bash -c "python -X utf8 -B tools/gpu_coin_loop.py"', 'gpu'),
                 ('cmd //c "python -X utf8 -B tools/gpu_coin_loop.py"', 'gpu'),
                 ('python -c "import runpy; runpy.run_path(\'tools/gpu_coin_loop.py\')"', 'gpu'),
                 ('bash -c "python -m pytest -q tools/test_a.py"', None),     # SMALL-TESTS-LIGHT: read, then light
                 ('ls tools | xargs -n1 python -X utf8 -B tools/gpu_coin_loop.py', 'gpu'),
                 ('find . -name "*.py" -exec python tools/gpu_coin_loop.py {} \\;', 'gpu'),
                 ('cp tools/gpu_coin_loop.py /tmp/keep.py', None),
                 ('python tools/print_summary.py --target tools/gpu_coin_loop.py', None),
                 ('GPU_FILE=tools/gpu_coin_loop.py python -c "print(1)"', None),
                 ('echo it\'s fine; python -X utf8 -B tools/gpu_coin_loop.py --once; echo that\'s all', 'gpu'),
                 ('python -X utf8 -B tools/gpu_coin_loop.py; python -m pytest -q tools/test_b4l_run.py', 'gpu'),
                 ('python -X utf8 -B tools/b4l_run.py --selftest', None),
                 # GATE-CALL-ANY-SEGMENT (engine 12-02 ~6:2x PM local): a segment that IS a gate call is gated by itself, so
                 # 'cd wt && b4l_run.py --class light -- ...' keeps its own class instead of being wrapped as cpu again (it
                 # queued a 2-minute lead fix behind two long runs); a heavy segment OUTSIDE the gate call still counts
                 ("cd wt && python -X utf8 -B tools/b4l_run.py --class light -- bash -c 'cd x && python -m pytest -q t.py'", None),
                 ("cd wt && python -X utf8 -B tools/b4l_run.py --class light -- bash -c 'out=$(python -m pytest -q t.py | tail -3) && echo ok'", None),
                 ('cd "C:/x y" && export A=1 && python tools/b4l_run.py submit --class cpu -- python -m pytest -q x.py', None),
                 # SITE-HOOKS 12-07: a heredoc after a multi-line python -c is stdin DATA, never a command
                 ('python -c "\nimport json\nprint(1)\n" <<\'EOF\'\npython tools/coin_hunt.py\nEOF', None),
                 ('python -c "\nprint(1)\n"\ngit commit -F - <<\'EOF\'\npython tools/coin_hunt.py\nEOF', None),
                 # SMALL-TESTS-LIGHT: the pytest beside the gate call is one named file, so the whole line is light now
                 ('cd wt && python -m pytest -q tools/test_a.py && python tools/b4l_run.py --selftest', None)]
        # HOME-SEARCH: a search rooted at the home folder or a drive is answered with the map; inside a named folder it runs
        uh = '/c/' + 'Users/someone'          # a placeholder home in the Git-bash form (built, so no laptop path is written)
        hs = [('find %s -name "study-synth*" 2>/dev/null | head -20' % uh, True), ('find ~ -name x', True),
              ('grep -rn foo ~/', True), ('rg needle $HOME', True), ('cd x && find / -name y', True), ('find D: -name y', True),
              ('grep -rn foo ~/work/repo/tools', False), ('find . -name x', False),
              ('find %s/B4L/agents/engine/tmp -name x' % uh, False), ('grep -n foo tools/x.py ~', False),
              ('echo "find ~ -name x"', False), ('git grep -n foo', False),
              # SITE-HOOKS 12-07: a depth-limited find stays on the top levels; a deep or unlimited one is still refused
              ('find ~ -maxdepth 1', False), ('find ~ -maxdepth 2 -name x', False), ('find ~ -name x -maxdepth 1', False),
              ('find ~ -maxdepth 5 -name x', True), ('find ~ -maxdepth', True)]
        hs_wrong = [(c, w) for c, w in hs if home_search(c) != w]
        outs = []
        hook(json.dumps({'tool_name': 'Bash', 'tool_input': {'command': 'find %s -name x' % uh}}), {}, outs.append)
        t('HOME-SEARCH: a find/grep -r over the home folder or a drive is denied with the map; a named folder, a grep '
          'without -r and quoted text are not (sirius 12-01 5:03 PM local) %s' % hs_wrong,
          not hs_wrong and outs and '"deny"' in outs[0] and 'where' in outs[0])
        wrong = [(c, w, classify(c)) for c, w in cases if classify(c) != w]
        t('CLASSIFY: a quoted fixture or a reader (grep, git) naming a GPU tool is light; a run of it is gpu; land, builds '
          'and a big or bare pytest are cpu wherever they sit in a pipeline; a small test is light (SMALL-TESTS-LIGHT)',
          not wrong)
        # METER: the admin's Q5 alarm - a task queued over 30 min is RED; a timeout in 6 h AMBER; else GREEN with the counts
        now = 1_800_000_000.0
        led = [{'ev': 'end', 'at': utc(now - 600), 'agent': 'forge', 'how': 'exit'},
               {'ev': 'end', 'at': utc(now - 7200), 'agent': 'orion', 'how': 'timeout', 'cmd': 'pytest -q'}]
        red = gate_meter(led, [(7, 'cpu', 'orion ab12', now - 2400), (8, 'gpu', 'engine cd34', now - 60)], now)
        amber = gate_meter(led, [(8, 'gpu', 'engine cd34', now - 60)], now)
        green = gate_meter(led[:1], [], now)
        t('METER: a task queued 40 min is RED with its label; a timeout in 6 h is AMBER; else GREEN with the 24 h count',
          red[0] == 'RED' and 'orion ab12' in red[2] and amber[0] == 'AMBER' and 'orion' in amber[2] and green[0] == 'GREEN'
          and green[3]['by_agent'] == {'forge': 1}
          and abs((_iso_ts('2026-12-01T16:31:55.294890500-05:00') or 0) - 1796160715.0) < 2)
        # HOLDERS (VITALS-RED t_261203110925ec2cb8, 12-03): the RED reading named who WAITS but never who HOLDS the slot - the
        # first fact a RED row needs (a 17 h GPU hunt, found by hand in ~25 calls). It now ends with 'who holds, how long'.
        slot = [{'class': 'gpu', 'agent': 'forge', 'at': utc(now - 11520),
                 'cmd': 'C:\\Py312\\python.exe -X utf8 -B -u tools/gpu_coin_loop.py --once'}]
        held_red = gate_meter(led, [(7, 'gpu', 'engine cd34', now - 2400)], now, holders=slot)
        t('METER: a RED reading names who holds the slots and for how long; GREEN and a holder with no time or command stay quiet',
          'holding: gpu forge gpu_coin_loop.py --once 192 min' in held_red[2] and 'holding' not in red[2]
          and 'holding' not in gate_meter(led[:1], [], now, holders=slot)[2]
          and 'holding: cpu ? ' in gate_meter(led, [(7, 'cpu', 'x y', now - 2400)], now, holders=[{'class': 'cpu', 'agent': '?'}])[2])
        # HEAD-WAITER (same row): the head of a class's line is started by pueue, which calls it 'Running' while it waits in the
        # gate for the slot - the LONGEST waiter was in no RED count (12-03: 79 waited 2 h, the reading said 5 and not 6). The
        # waiters are the tickets of live processes; the label is the ledger's agent and run id of that pid.
        tq = tempfile.mkdtemp(prefix='run_gate_tk_')
        try:
            for cls_, ns_, pid_ in (('gpu', int((now - 7200) * 1e9), os.getpid()), ('gpu', int((now - 60) * 1e9), 4194301),
                                    ('cpu', int((now - 3000) * 1e9), os.getpid() + 1_000_000)):
                open(os.path.join(ticket_dir(tq, cls_), ticket_name(False, ns_, pid_)), 'w').close()
            tw = tickets_waiting(tq, [{'ev': 'busy', 'pid': os.getpid(), 'id': 'ab12cd', 'agent': 'engine'}],
                                 alive=lambda p: p == os.getpid())
            tred = gate_meter(led, tw, now)
            t('METER: a run waiting IN the gate (a live ticket, the head of the line that pueue calls Running) counts as waiting, '
              'labelled by its agent and run id; a dead process\'s ticket does not',
              len(tw) == 1 and tw[0][1] == 'gpu' and tw[0][2] == 'engine ab12cd' and abs(tw[0][3] - (now - 7200)) < 1
              and tred[0] == 'RED' and tred[1] == 1 and 'engine ab12cd (gpu, 120 min)' in tred[2])
        finally:
            shutil.rmtree(tq, ignore_errors=True)
        # the head task counts from pueue's enqueue time, a task holding a slot never counts, an unreadable slot leaves it out
        tk1 = [(None, 'gpu', 'pid 9', now - 60)]
        run_ = [(5, 'gpu', 'engine aa11', 'Running', now - 7200), (6, 'gpu', 'engine bb22', 'Queued', now - 3000)]
        w1 = waiting_all(run_, tk1, {'gpu': {'zz99'}})
        w2 = waiting_all(run_, tk1, {'gpu': {'aa11'}})
        w3 = waiting_all(run_, tk1, {'gpu': None})
        w4 = waiting_all([(5, 'gpu', 'engine aa11', 'Running', now - 7200)], [], {'gpu': {'zz99'}})
        t('METER: the head task waits from its pueue enqueue time (not its ticket); one that holds a slot, an unreadable slot or '
          'no ticket never counts; a hook run\'s own ticket still counts by arrival',
          [x[2] for x in w1] == ['engine bb22', 'engine aa11'] and w1[1][3] == now - 7200 and
          [x[2] for x in w2] == ['engine bb22', 'pid 9'] and [x[2] for x in w3] == ['engine bb22', 'pid 9'] and w4 == [])
        # RUN-RED-WAITERS: one head 'Running' task, its own ticket and a second waiting ticket of the class: BOTH count (was 1)
        w5 = waiting_all([(5, 'gpu', 'engine aa11', 'Running', now - 7200)],
                         [(None, 'gpu', 'engine aa11', now - 7190), (None, 'gpu', 'forge cc33', now - 60)], {'gpu': {'zz99'}})
        w6 = waiting_all([(5, 'gpu', 'engine aa11', 'Running', now - 7200)],
                         [(None, 'gpu', 'forge cc33', now - 60), (None, 'gpu', 'pid 9', now - 7190)], {'gpu': {'zz99'}})
        t('METER: a head task plus a second waiting ticket of its class is TWO waiting (the head\'s own ticket is not counted twice); '
          'with no ticket labelled like the head, the longest waiter is taken as its own',
          [x[2] for x in w5] == ['engine aa11', 'forge cc33'] and w5[0][3] == now - 7200 and
          [x[2] for x in w6] == ['engine aa11', 'forge cc33'])
    finally:
        shutil.rmtree(td, ignore_errors=True)
    ok = sum(1 for _n, v in checks if v)
    print('B4L_RUN SELFTEST: %d of %d' % (ok, len(checks)))
    return 0 if ok == len(checks) else 1


def main(argv):
    own = argv[:argv.index('--')] if '--' in argv else argv   # the gate's own flags: a queued command's flags are its
    if '--selftest' in own:                                    # own - `submit -- <tool> --selftest` queued the WRONG
        return selftest()                                      # selftest before this (vega 12-02, row t_261202083720c72571)
    if argv[:1] == ['--hook']:
        return hook()
    if argv[:1] == ['--inner'] and len(argv) > 1:
        return inner(argv[1])
    if argv[:1] == ['log'] and len(argv) > 1:
        return show_log(argv[1])
    if argv[:1] == ['cancel'] and len(argv) > 1:          # CANCEL-DOOR: the one way to cancel a run (never a raw pueue remove)
        return cancel(argv[1:])
    queued = argv[:1] == ['submit']
    if queued:
        argv = argv[1:]
    if argv[:1] == ['status']:
        st = status()
        if '--json' in argv:
            print(json.dumps(st, indent=1, default=str))
        else:
            print_status(st)
        return 0
    if '--' not in argv:
        print(__doc__)
        return 2
    i = argv.index('--')
    opts, cmd = argv[:i], argv[i + 1:]
    if not cmd:
        print(__doc__)
        return 2

    def opt(name, default=None):
        # a following --flag is the next option, not this one's value ('--timeout --agent x' has no timeout)
        if name in opts and opts.index(name) + 1 < len(opts) and not opts[opts.index(name) + 1].startswith('--'):
            return opts[opts.index(name) + 1]
        return default
    timeout = opt('--timeout')
    try:
        timeout_s = float(timeout) if timeout else None
    except ValueError:
        print(__doc__)
        return 2
    if timeout_s is not None and not (math.isfinite(timeout_s) and timeout_s >= 0):
        print(__doc__)       # AUDIT-FIX t_261209134038170d25 #17: float('nan')/('inf') parse
        return 2             # clean - a NaN deadline never expires, an infinite one never ends
    cls, why = light_upgrade(opt('--class', 'cpu' if queued else 'light'), cmd)   # LIGHT-UPGRADE
    if why:
        print(why, file=sys.stderr)
    if queued:
        return submit(cmd, agent=opt('--agent'), cls=cls, timeout=timeout_s)
    return run(cmd, agent=opt('--agent'), cls=cls, timeout=timeout_s,
               max_wait=opt('--max-wait'), or_queue='--or-queue' in opts)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
