"""Shared fixtures for the tools' tests.

ARM-BATCH (11-11): research_harvest now measures its batch size and the hunted arms from the box over ssh, and keeps the
arms it has not hunted yet in ~/B4L/agents/engine/research_arms_pending.json. A unit test must do neither: this file turns
the box probe off (B4L_HARVEST_BOX=0, read once by research_harvest) and points the pending store at the test's own temp
dir, so a test that calls step() never reads the real machine's arms or opens a connection."""
import builtins
import os
import re as _re
import shutil
import sys
import tempfile
import time

import pytest

os.environ.setdefault('B4L_HARVEST_BOX', '0')
# UNSEEN GATE (11-13): the autoship tests' rows carry no out-of-time read; the gate's own test turns it on (test_autoship_unseen_gate.py)
os.environ.setdefault('B4L_AUTOSHIP_UNSEEN_GATE', '0')

# HOME-FENCE (site 11-12, engine 70892): a test's home is a temp folder of its own pytest run, never the machine's. The
# tools build their live paths from ~ when they are imported (card_supply's supply/loop.seen, proc_watch.jsonl, the
# leader's OPTIMIZATIONS.jsonl), and the lander runs the tests on the laptop, whose home holds the fleet's live state:
# 534_g6 wrote loop.seen and proc_watch.jsonl from a test. This runs when pytest loads this file, before any test file
# imports a tool, and every child a test starts inherits it. Git commits in a test's temp repo take the identity below
# (the real ~/.gitconfig is not in the test home).
REAL_HOME = os.path.expanduser('~')
TEST_HOME = tempfile.mkdtemp(prefix='b4l_test_home_')
# TEST-HOME-SWEEP (row t_261119024037e257ba, site measured 11-19 02:4xZ, atlas built): pytest_sessionfinish removes
# this run's home, but a killed or os._exit run leaves its folder, and 88 had piled up in TEMP (83 empty, ~16 a day).
# Sweep sibling b4l_test_home_* older than 12 h: the lander's job limit is 1,800 s, so a home that old belongs to a
# run that can never finish, while every live run's home (and every folder made now) is far younger and survives.
_now_s = time.time()
try:
    for _sib in os.scandir(tempfile.gettempdir()):
        if _sib.name.startswith('b4l_test_home_'):
            try:
                if _now_s - _sib.stat().st_mtime > 12 * 3600:
                    shutil.rmtree(_sib.path, ignore_errors=True)
            except OSError:
                pass
except OSError:
    pass                                                # an unreadable temp dir is never a reason to fail a test run
os.environ['HOME'] = os.environ['USERPROFILE'] = TEST_HOME
for _k, _v in (('GIT_AUTHOR_NAME', 'B4L Test'), ('GIT_AUTHOR_EMAIL', 'test@b4l.invalid'),
               ('GIT_COMMITTER_NAME', 'B4L Test'), ('GIT_COMMITTER_EMAIL', 'test@b4l.invalid')):
    os.environ.setdefault(_k, _v)


def pytest_sessionfinish(session, exitstatus):
    shutil.rmtree(TEST_HOME, ignore_errors=True)


# COLLECT-PRUNE (site 11-12): pytest lists the whole tools/ folder (13,500 files) once for EVERY file named on its command
# line, and its own ignore check probes each entry on disk: 300.6 s to collect 30 kill files on the laptop (10 s a file),
# so the lander's 200-file jobs passed their 1,800 s limit while still collecting. When every argument names a .py file
# (or a node in one), an entry that is neither a named file nor on the way to one is ignored before that check: 19.9 s
# for the same 30 files and the same 140 tests.
def named_paths(args, at):
    """(the named files, the folders on the way to them) when every argument names a .py file or a node in one; None
    when any argument is a folder or there are none (pytest then collects as it always did)"""
    files, dirs = set(), set()
    for a in args:
        p = os.path.normcase(os.path.abspath(os.path.join(at, str(a).split('::')[0])))
        if not p.endswith('.py'):
            return None
        files.add(p)
        d = os.path.dirname(p)
        while d not in dirs:
            dirs.add(d)
            up = os.path.dirname(d)
            if up == d:
                break
            d = up
    return (files, dirs) if files else None


@pytest.hookimpl(tryfirst=True)
def pytest_ignore_collect(collection_path, config):
    named = getattr(config, '_b4l_named', False)
    if named is False:
        named = config._b4l_named = named_paths(config.args, str(config.invocation_params.dir))
    if named is None:
        return None
    p = os.path.normcase(str(collection_path))
    if p in named[0] or p in named[1] or collection_path.name in ('conftest.py', '__init__.py'):
        return None
    return True if os.path.dirname(p) in named[1] else None


def _real_module(mod):
    """MODULE-ISOLATION-FAKES (engine 12-02, measured): a module a test IMPORTED is file-backed or built-in; a fake a test
    BUILT is often a real types.ModuleType too (test_fleet_orchestrator's sys.modules['fleet_queue'] = mod), and keeping it
    left a 'fleet_queue' without prefetch for the next test (the A/B/M run: 1 ERROR under the fixture, 0 on master). Only a
    module with a file or a spec origin stays."""
    import types
    if not isinstance(mod, types.ModuleType):
        return False
    spec = getattr(mod, '__spec__', None)
    return bool(getattr(mod, '__file__', None) or (spec is not None and getattr(spec, 'origin', None))
                or getattr(mod, '__path__', None))


# MODULE-ISOLATION-UNDO (engine 12-02 ~4 PM local, measured with a teardown probe): pytest 9.1.1 sets this file's autouse
# fixtures up in NAME order (printed: _a_subprocess_isolation, monkeypatch, _card_supply_offline, ..., _module_isolation),
# not in the order they are written, and tears them down in reverse. _a_subprocess_isolation asks for monkeypatch, so
# monkeypatch's undo ran AFTER this fixture's restore. test_kill_fleet_orchestrator_fold's _run_cycle does
# `sys.modules['fleet_queue'] = fake` and then `monkeypatch.setitem(sys.modules, 'fleet_queue', fake)`: monkeypatch records
# the fake as the value to put back, so its late undo re-installed the fake that this fixture had just dropped. The next
# test then failed at setup in _fleet_queue_kill_offline ("<module 'fleet_queue'> has no attribute 'prefetch'"), 11 kill
# files in the full run. So this fixture undoes monkeypatch FIRST, then restores (the fold files' own pattern: monkeypatch's
# later undo then has nothing left to do), whatever the fixtures are named.
# MODULE-ATTR-ISOLATION (forge 12-05, measured on master 3d760c88): two files patch tools/d5_check.py by PLAIN ASSIGNMENT
# and put nothing back (`d5.app_cmd = lambda args, compiled: ['echo'] + list(args)`, `d5.EXE = 'x'`, `d5.need_exe`,
# `d5.run`, `d5.TREE`, `d5.SHARED` - test_d5_check_p4.py:66,285,302,402 and test_kill_1557_1585.py:15,22-31). In one
# process, test_kill_d5_check_fold.py snapshots the state at its FIRST test as its clean baseline, so it inherits that
# 'echo' app_cmd, and 60 of its compiled-program tests read red on a clean tree: clause_6's
# `cmd[cmd.index('hunter')] = 'gpu-gate'` meets a command without 'hunter' ("ValueError: 'hunter' is not in list").
# sys.modules isolation cannot see this: the module object is real, only its attributes changed. So after EVERY test the
# attributes of the tools a hand-patching test changes go back to the state the module's own import left.
# IMPORT-TIMED (CODEX-VERIFY FAIL 12-05 on 541cb2e2): "the module's own import state" is only true if it is recorded at
# the import. A file may also patch at IMPORT time (`d5_check.app_cmd = ...` at module level), and the collector imports
# every file BEFORE pytest_collection_finish, so a baseline taken there holds that fake - the leak this fixture exists to
# stop, one layer earlier. pytest_configure installs an import wrapper that records the namespace the moment the import
# that loads the tool returns, before any line of the importing file runs; the collection hook stays as the fallback.
_ATTR_MODULES = ('d5_check',)
_ATTR_SEEN = {}
_ATTR_BUSY = []


def _attr_snapshot():
    """the module's own import state, taken once, at the earliest sighting. The import wrapper calls this after every
    import in the session, so the first sighting is the import that loaded the tool - before the importing file can patch
    it, however it patches (`monkeypatch`, a plain assignment in a test, or an assignment at module level). A module that
    comes in any other way (importlib.import_module bypasses builtins.__import__) is caught at collection or at the first
    test that sees it. This never imports anything itself: a module imported here would build its live paths in the real
    home, before the test home exists."""
    for _name in _ATTR_MODULES:
        if _name in _ATTR_SEEN:
            continue
        _m = sys.modules.get(_name)
        if _m is not None and _real_module(_m):
            _spec = getattr(_m, '__spec__', None)
            if _spec is not None and getattr(_spec, '_initializing', False):
                continue        # still executing (the wrapper fires for imports made inside it): not the import state
            _ATTR_SEEN[_name] = dict(vars(_m))


def pytest_collection_finish(session):
    """COLLECTED-FIRST (forge 12-05, measured): without this hook the baseline came from the first test that happened to
    SEE the module, so a file that imports it inside a test body and patches it in the same body taught the fixture its own
    fake as the truth - the plant pair in test_conftest.py failed GREEN until the baseline moved to collection.
    IMPORT-TIMED (CODEX-VERIFY FAIL 12-05 on 541cb2e2): this hook is still too late for a file that assigns to the tool at
    IMPORT time - the collector has imported every file by now, so that fake is already in the namespace and the baseline
    would be the fake. pytest_configure makes the import wrapper record it first; this stays as the fallback for a module
    that comes in afterwards."""
    _attr_snapshot()


def _attr_watch_imports():
    """record a target module's own import state at the moment the import that loads it returns, before any line of the
    importing file runs. That is the only point holding the module's own state when a test file patches it at import time,
    and it imports nothing itself (the reason _attr_snapshot never does): it only watches imports other code makes."""
    if getattr(builtins, '_b4l_attr_watch', None) is not None:
        return
    _real_import = builtins.__import__

    def _watching_import(name, globals=None, locals=None, fromlist=(), level=0):
        _module = _real_import(name, globals, locals, fromlist, level)
        # _attr_snapshot must not import anything on its own account (it would come back through here); types is at the
        # top of this file and the guard makes a re-entry a no-op if some helper ever does.
        if not _ATTR_BUSY:
            _ATTR_BUSY.append(1)
            try:
                _attr_snapshot()
            finally:
                _ATTR_BUSY.pop()
        return _module

    builtins.__import__ = _watching_import
    builtins._b4l_attr_watch = _watching_import


def pytest_configure(config):
    _attr_watch_imports()


def _attr_restore():
    for _name, _before in _ATTR_SEEN.items():
        _m = sys.modules.get(_name)
        if _m is None or not _real_module(_m):
            continue
        _now = vars(_m)
        for _k in [_k for _k in _now if _k not in _before]:
            del _now[_k]
        for _k, _v in _before.items():
            if _k not in _now or _now[_k] is not _v:
                _now[_k] = _v


@pytest.fixture(autouse=True)
def _module_isolation(request):
    """11-12 (engine 04:06Z): a kill test that swaps sys.modules['opencode_room_try'] for a fake left it in place for every
    later test in the same process, and inside_pace() then read the fake's month_cap (the selftest's plants failed only
    because of file order). Save and restore that one module around EVERY test.
    MODULE-ISOLATION-ALL (engine 12-02 ~1:4x PM local, measured): the same fault, everywhere - 345 test files assign
    sys.modules entries (1,180 lines), and test_fleet_sizing.py's TestBuild leaves a fake 'F' as sys.modules['live_loop_feed']:
    in one pytest process that broke 1,290 tests of test_kill_live_loop_feed_fold.py and 36 of test_live_loop_feed_p3.py
    ("'F' object has no attribute ..."), 1,328 errors in all, and the lander now runs a tool's test users together. After
    EVERY test: an entry that existed before and was replaced is put back; an entry the test added that is not a real
    module (a fake object) is dropped. Real modules a test imported stay (dropping them would re-import mid-session)."""
    before = dict(sys.modules)
    # TEMPDIR-RESTORED (engine 12-03, measured): codex_verify.selftest() sets tempfile.tempdir to its own room and kept it,
    # so after test_codex_verify every later test's gettempdir() was that room: test_conftest's TEST_HOME and fenced_launch
    # checks failed only in a long one-process run. Put the process's temp dir back after EVERY test, as sys.modules is.
    tempdir_before = tempfile.tempdir
    _attr_snapshot()
    try:
        yield
    finally:
        tempfile.tempdir = tempdir_before
        if 'monkeypatch' in request.fixturenames:
            request.getfixturevalue('monkeypatch').undo()
        _attr_restore()
        for name, mod in list(sys.modules.items()):
            if name in before:
                if mod is not before[name]:
                    sys.modules[name] = before[name]
            elif not _real_module(mod):
                sys.modules.pop(name, None)
        for name, mod in before.items():
            if name not in sys.modules:
                sys.modules[name] = mod


@pytest.fixture(autouse=True)
def _app_export_no_live_loop2(tmp_path, monkeypatch):
    """app_export reads the live loop_v2 store (ENGINE-OLD-BACK G3); a test that did not build its own never sees it."""
    for name in ('app_export', 'tools.app_export'):
        mod = sys.modules.get(name)
        if mod is not None and hasattr(mod, 'LOOP2_STATE'):
            monkeypatch.setattr(mod, 'LOOP2_STATE', str(tmp_path / 'no_loop2_state.json'))
            monkeypatch.setattr(mod, 'RUNS_TSV', str(tmp_path / 'no_runs.tsv'))


@pytest.fixture(autouse=True)
def _harvest_isolated(tmp_path, monkeypatch):
    import research_harvest as RH
    monkeypatch.setattr(RH, 'PENDING', str(tmp_path / 'research_arms_pending.json'))


@pytest.fixture(autouse=True)
def _shard_ram_off(monkeypatch):
    """SHARD-RAM (engine 11-17): local_worker's shards wait for the laptop's REAL free RAM; a test never reads the machine
    (a busy laptop would hang a worker test). The rule's own tests call shard_ram_refusal / _shard_ram_short directly."""
    monkeypatch.setenv('B4L_SHARD_RAM', '0')


# PRIORITY-FENCE (engine 11-19, IDLE-WORKERS review): fleet_offload.main() sets its own process to IDLE_PRIORITY_CLASS on
# Windows, and test_fleet_offload_local/_p4/_ram and the fold file call main() in the runner's own process. The lander runs
# its tests at NORMAL so a land goes before the research workers (all IDLE); measured, one such test left every later test
# of that pytest run at IDLE beside them. After each test the runner's priority is put back to what it was.
try:
    import psutil as _psutil
except ImportError:                                     # no psutil: nothing to read, nothing to put back
    _psutil = None


@pytest.fixture(autouse=True)
def _priority_fence():
    me, before = None, None
    if _psutil is not None:
        try:
            me = _psutil.Process()
            before = me.nice()
        except Exception:                               # noqa: BLE001 - an unreadable priority is never a test failure
            me = None
    yield
    if me is None:
        return
    try:
        if me.nice() != before:
            me.nice(before)
    except Exception:                                   # noqa: BLE001 - POSIX: a lower nice needs root; never a test failure
        pass


@pytest.fixture(autouse=True)
def _research_feed_no_network_no_waits(request, monkeypatch):
    """S1-LAND (11-12): the research_feed set (test_research_feed + its 76 kill files) timed out at 1800 s in the lander: main,
    apply, closed_ids, idle_seats and hub_high reach the hub through fleet_queue.cc_read (32 reads, each retried with growing
    pauses) and load_state sleeps 11 s on a bad file. For those tests only, fleet_queue answers empty from memory and a sleep is
    capped at 10 ms; a test that sets its own fleet_queue module or sleep (monkeypatch after this) still wins."""
    if 'research_feed' not in request.module.__name__:
        return
    import types
    import research_feed as RF
    fq = types.ModuleType('fleet_queue')
    fq.cc_read = lambda key: {}
    fq.capacities = lambda *a, **k: {}
    fq.live_held = lambda *a, **k: set()
    monkeypatch.setitem(sys.modules, 'fleet_queue', fq)
    real_sleep = RF.time.sleep
    monkeypatch.setattr(RF.time, 'sleep', lambda s: real_sleep(min(s, 0.01)))


# FLEET-FENCE (site 11-12, engine 70744): test_kill_fleet_orchestrator_534_g6.py ran the REAL FO.cycle(): every test
# started tools/card_refill.py --min 60 --batch 12 and an ssh to the box, and a cycle test's bg_job started project_land
# land, invent_screen cycle and sweep apply from the test's worktree (11-12 10:52Z: project_land committed onto that
# worktree's branch and pushed HEAD:master). TREE-FENCE (11-11) covered run_tree, in test_fleet_orchestrator.py only.
# This fence is for every test under tools/: subprocess.Popen (and so run, call, check_output) refuses a script of this
# tools/ folder unless the argv says --selftest, and refuses ssh, scp and git push. A test that fakes subprocess itself is
# not affected (its fake replaces this one); a test that must start a real tool on temp paths takes the real_tools fixture.
# shortcut: Popen only (os.system and os.spawn* pass), upgrade when a test is found using them.
TOOLS_DIR = os.path.normcase(os.path.dirname(os.path.abspath(__file__)))


def _in_temp(path):
    import tempfile
    tmp = os.path.normcase(os.path.realpath(tempfile.gettempdir()))
    return os.path.normcase(os.path.realpath(os.fspath(path))).startswith(tmp)
REMOTE = ('ssh', 'scp')


def fenced_launch(args, cwd=None):
    """what a test may not start: the tools/ script, 'ssh'/'scp', or 'git push' that argv would run; None when it may"""
    if isinstance(args, (str, bytes, os.PathLike)):                              # one program or one command string
        words = [w.strip(chr(34) + chr(39)) for w in os.fsdecode(args).split()]
    else:
        words = [os.fsdecode(a) if isinstance(a, (bytes, os.PathLike)) else str(a) for a in (args or [])]
    if not words:
        return None
    prog = words[0].replace(chr(92), '/').rsplit('/', 1)[-1].lower()      # either slash: a Windows path on a Linux runner too
    prog = prog[:-4] if prog.endswith('.exe') else prog
    if prog in REMOTE:
        return prog
    if prog == 'git' and 'push' in words[1:]:
        at = words[words.index('-C') + 1] if '-C' in words[:-1] else (os.fspath(cwd) if cwd else os.getcwd())
        if not _in_temp(at):                          # a temp repo's push (a lander selftest's bare origin) is the test's own
            return 'git push'
        return None
    if '--selftest' in words:
        return None
    base = os.fspath(cwd) if cwd else os.getcwd()
    for w in words:
        if w.endswith('.py') and os.path.normcase(os.path.dirname(os.path.abspath(os.path.join(base, w)))) == TOOLS_DIR:
            return w
    return None


def fence_log(hit, what):
    """an audit run (FLEET_FENCE_LOG=<file>) lists every test a fence stopped, with what it tried"""
    if os.environ.get('FLEET_FENCE_LOG'):
        with open(os.environ['FLEET_FENCE_LOG'], 'a', encoding='utf-8') as f:
            f.write('%s\t%s\t%s\n' % (os.environ.get('PYTEST_CURRENT_TEST', ''), hit, str(what)[:300]))


@pytest.fixture
def real_tools():
    """a test that must start a real tools/ script (on temp paths only) asks for this: FLEET-FENCE lets it through"""
    return True


@pytest.fixture(autouse=True)
def _fleet_fence(request, monkeypatch):
    if 'real_tools' in request.fixturenames:
        yield
        return
    import subprocess
    real = subprocess.Popen

    class FencedPopen(real):
        def __init__(self, args, *a, **kw):
            hit = fenced_launch(args, kw.get('cwd'))
            if hit:
                fence_log(hit, args)
                raise PermissionError('FLEET-FENCE: a test never starts a real fleet tool, the box or a push: %s '
                                      '(fake subprocess, or take the real_tools fixture for a temp-path run)'
                                      % os.path.basename(str(hit)))
            super().__init__(args, *a, **kw)

    monkeypatch.setattr(subprocess, 'Popen', FencedPopen)
    yield


# NET-FENCE (site 11-12, engine 70764): a test never reaches the box or any other host off this machine, in-process too.
# The 534_g6 cycle tests reached the box (xxxxxxxxxxxxx:443) 293 times through the tools they started; the launch fence
# stops those, and this one stops the same call made in the test's own process (a hub read, an https fetch). Every
# socket.socket.connect / connect_ex to an address that is not this machine (127.x, ::1, localhost, a unix socket path)
# raises a PermissionError, an OSError, so code that handles a dead network sees it at once instead of a timeout. It is on
# for every test, real_tools included: no test may reach the box.
# shortcut: in-process only (a child process the launch fence lets start is not fenced), upgrade when one is found.
LOCAL_HOSTS = ('localhost', '::1', '0.0.0.0', '::', '')


def off_machine(address):
    """the host a connect to `address` would leave this machine for; None for this machine or a unix socket path"""
    if not isinstance(address, tuple) or not address:
        return None
    host = str(address[0]).lower().strip('[]')
    if host in LOCAL_HOSTS or host.startswith('127.') or host.startswith('::ffff:127.'):
        return None
    return host


@pytest.fixture(autouse=True)
def _net_fence(monkeypatch):
    import socket
    real_connect, real_connect_ex = socket.socket.connect, socket.socket.connect_ex

    def check(address):
        host = off_machine(address)
        if host:
            fence_log('net ' + host, address)
            raise PermissionError('NET-FENCE: a test never connects off this machine: %s (fake the call)' % host)

    def connect(self, address):
        check(address)
        return real_connect(self, address)

    def connect_ex(self, address):
        check(address)
        return real_connect_ex(self, address)

    monkeypatch.setattr(socket.socket, 'connect', connect)
    monkeypatch.setattr(socket.socket, 'connect_ex', connect_ex)
    yield


def _offline_idle_seats(*a, **k):
    """the card_supply tests' fixed reading: no hub, no 16 room reads"""
    return 0


def _offline_live_seats(*a, **k):
    """the card_supply tests' fixed SEAT reading: None, "the board cannot be read", so supply_low keeps the SUPPLY_LOW
    floor - the same answer seats_read gives a hub it cannot read, and a number no live fleet can move."""
    return None


def _offline_seats_read(*a, **k):
    """the same fixpoint one level down: seats_read is what live_seats/answering_seats call"""
    return None


CARD_SUPPLY_HUB_TOUCHES = []   # every hub read a card_supply test made in the test just finished (the plant's log)


def _hub_touch(slug='', *a, **k):
    """CARD-SUPPLY-TESTS-OFFLINE's plant: the REAL fleet_queue.cc_read from a card_supply test module records the slug it
    asked for and answers None. A test that patches cc_read itself patches it after this fixture, so its patch wins and
    nothing is recorded; a module that reads the hub for real is failed at teardown by _offline_teardown_assert below."""
    CARD_SUPPLY_HUB_TOUCHES.append(slug)
    return None


def _offline_teardown_assert():
    """the plant's verdict, its own function so the plant is tested and not only installed: a card_supply test that reached
    the real cc_read fails here with the slugs it asked for, and one that did not clears the log."""
    touched = list(CARD_SUPPLY_HUB_TOUCHES)
    del CARD_SUPPLY_HUB_TOUCHES[:]
    assert not touched, ('CARD-SUPPLY-TESTS-OFFLINE: this card_supply test read the hub (%r) instead of a fixed '
                         'reading. Stub it in the test; if the hub read IS its subject, name the module in the '
                         'exemptions next to the fixture.' % (touched[:4],))


_STUB_MISSING = object()   # (forge, row t_26120306013776b511): "this module never had the attribute", not None


def _restore_stubs(before):
    """Put every stubbed attribute back the way it was, INCLUDING deleting the ones that were never there.

    STUB-RESTORE (forge, row t_26120306013776b511, from the phone review of e96452fb): the capture read
    `getattr(mod, attr, None)`, which makes "missing" and "None" one value, so the restore wrote a None onto a module
    that never had the attribute - `hasattr` then answers yes and the call is a TypeError instead of an AttributeError,
    and a leaked stub can be re-installed that way. All four stubbed attributes exist today, so this could not bite yet;
    the trap is the fifth stub or a rename of one."""
    for mod, attr, orig in before:
        if orig is _STUB_MISSING:
            if hasattr(mod, attr):                       # a test (or a leaked snapshot) may have planted it back
                delattr(mod, attr)
        else:
            setattr(mod, attr, orig)


@pytest.fixture(autouse=True)
def _card_supply_offline(request, monkeypatch):
    """CARD-SUPPLY-OFFLINE (engine 71244; extended by row t_261203033523cdcc64): card_supply reads the hub on two paths -
    queue_starved() -> research_feed.idle_seats(), and step(low=None) -> live_low() -> live_seats_now() ->
    research_feed.live_seats() -> seats_read() -> fleet_queue.cc_read() (16 room tables, ~12 s a call, and a reading that
    moves with the live fleet). Measured on this box 12-03: test_card_supply_p2.py 206-219 s alone, the 39-file family
    857 s. The autouse stub gives every card_supply test module a fixed reading (idle 0, live seats None -> the SUPPLY_LOW
    floor), and the plant fails the test at teardown if it reached the real cc_read anyway. A test that needs its own
    patches it after this fixture and wins."""
    name = request.module.__name__
    if not (name == 'test_card_supply' or name.startswith(('test_card_supply_', 'test_kill_card_supply_'))):
        yield
        return
    try:
        import research_feed
    except Exception:                                        # noqa: BLE001 (not on this test's path: nothing to stub)
        yield
        return
    stubs = [(research_feed, 'idle_seats', _offline_idle_seats),
             (research_feed, 'live_seats', _offline_live_seats),
             (research_feed, 'seats_read', _offline_seats_read)]
    try:
        import fleet_queue
        stubs.append((fleet_queue, 'cc_read', _hub_touch))
    except Exception:                                        # noqa: BLE001 (nothing to plant on: the stub still holds)
        pass
    before = [(mod, attr, getattr(mod, attr, _STUB_MISSING)) for mod, attr, _fake in stubs]
    for mod, attr, fake in stubs:
        monkeypatch.setattr(mod, attr, fake)
    del CARD_SUPPLY_HUB_TOUCHES[:]
    yield
    try:
        _offline_teardown_assert()
    finally:                                                  # a test that fails the plant still never leaks the stub
        # STUB-SCOPE (forge, row t_261203045027c07372): the stub never outlives its module. A fold file's own snapshot
        # (tools/test_kill_card_supply_fold.py _fold_snap/_fold_restore) is taken at its first test, when this fixture's
        # patch is already live, and its restore puts the snapshot back after monkeypatch.undo - so the patch outlived the
        # module and turned 17 research_feed tests red in one process. The originals are written back here, after
        # _module_isolation's and the fold's own teardown, so no snapshot can re-install the stub.
        _restore_stubs(before)


def _offline_prefetch(slugs, workers=None):
    """the fleet_queue kill tests' fixed reading: no hub, and no 2 s + 4 s retry pauses"""
    return {}


CC_READ_LAST_LINE = 200   # the top of fleet_queue.py: prefetch (:95), cc_read (:123), cc_post (:187). A kill file named for
#                           a line at or below this tests the hub read itself, so the fence leaves it alone.
FENCE_OFF = ('test_kill_fleet_queue_862_g6', 'test_kill_fleet_queue_866_g2', 'test_kill_fleet_queue_784_g6')
#                           measured 11-23: these three assert a rule that READS the live room tables (ended conclusions, the
#                           queue's own state), so the empty prefetch turned 5 of their tests red. They keep the real read
#                           rather than weaken the rule they test.


@pytest.fixture(autouse=True)
def _fleet_queue_kill_offline(request, monkeypatch):
    """KILL-SUITE-COST (forge 11-23, row t_261123014153c411d8): fleet_queue.run_states() reads the HUB - a prefetch of one
    room table a runner, each cc_read retried 3 times with 2 s and 4 s pauses - and about 65 of the tool's 236 kill files
    call cmd_add without faking it. Measured on the base: 7 s a test, and test_kill_fleet_queue_545_g6.py + _516_g6 +
    _540_g6 took 219 s for 27 tests, and the whole set could not finish in 15 minutes. A kill test measures the tool's own
    logic, never the hub, so the kill modules get an empty `prefetch` - the same answer run_states gets from a hub it
    cannot read, which it already handles. A test that patches prefetch or run_states after this fixture wins;
    test_fleet_queue itself keeps the real read.

    The fence is on `prefetch`, never on `cc_read`: the three origins that KILL the read path (99_g6, 99_g6_t2, 107_g6)
    replace `fleet_queue._api` themselves and read through the real `cc_read`, so fencing that would remove their subject -
    measured, 23 tests turned red. They keep the real read (one line at or below CC_READ_LAST_LINE), and every other kill
    module is fenced."""
    name = request.module.__name__
    if not name.startswith('test_kill_fleet_queue') or name in FENCE_OFF:
        return
    target = name
    if name.endswith('_fold'):                               # a fold exports <test>__k<origin>, the origin's own line
        target = request.node.name.rsplit('__k', 1)[-1]
    try:
        line = int(_re.search(r'(\d+)_', target).group(1))
    except (AttributeError, ValueError, IndexError):
        line = 0                                             # a named fence/kill file: not a line target, fence it
    if line and line <= CC_READ_LAST_LINE:
        return
    try:
        import fleet_queue as _fq
    except Exception:                                        # noqa: BLE001 (not on this test's path: nothing to stub)
        return
    monkeypatch.setattr(_fq, 'prefetch', _offline_prefetch)


# SUBPROCESS-ISOLATION (site 11-13, engine 71245): a test file that swaps subprocess.run (or Popen, call ...) when it is
# imported, or a test that swaps it with no monkeypatch, left the swap for every later test of the same pytest:
# test_d26_money_proof's fake answers every git call itself, so after it a `git push` never reached FLEET-FENCE
# (test_conftest's push plant "DID NOT RAISE"), and test_d13_check's clause tests left a fake run that broke the next
# file's children. A swap a file makes at import is taken back once the file is collected and is in place for that
# file's own tests only; a swap a test makes is undone when the test ends.
import subprocess as _sp  # noqa: E402

SP_NAMES = ('run', 'call', 'check_call', 'check_output', 'getoutput', 'getstatusoutput', 'Popen')
_SP_AT_IMPORT = {}                    # a test file's path -> {name: what the file set when it was imported}
# STUB-MODULES (master red, 12-02): a kill-test installs fake modules into sys.modules at IMPORT time
# (`sys.modules['sweep_core'] = _sc`, then `import sweep_replay_data as M` to bind M against the fakes). The fake then
# outlives the file: the next kill-test pops in its own fakes but `import sweep_replay_data` hands back the module the
# PREVIOUS file already imported, bound to the previous file's fakes, so its 9 plants fail while each file passes alone.
# Measured on the family (tools/test_kill_sweep_replay_data_*.py, 9 files): 16 failed / 20 passed in one run, 0 failed
# file by file. Same rule as the subprocess swap above: a file's import-time swap lives for that file's own tests only.
STUB_NAMES = ('sweep_core', 'sweep_runner', 'sweep_export', 'roadmap_tier', 'sweep_replay_data')


@pytest.hookimpl(hookwrapper=True)
def pytest_make_collect_report(collector):
    before = {n: getattr(_sp, n) for n in SP_NAMES}
    yield
    if isinstance(collector, pytest.Module):
        swapped = {n: getattr(_sp, n) for n in SP_NAMES if getattr(_sp, n) is not before[n]}
        if swapped:
            _SP_AT_IMPORT[os.path.normcase(str(collector.path))] = swapped
            for n in swapped:
                setattr(_sp, n, before[n])
        for n in STUB_NAMES:                          # STUB-MODULES: never let one file's fakes reach the next
            sys.modules.pop(n, None)


@pytest.fixture(autouse=True)
def _a_subprocess_isolation(request, monkeypatch):
    """first of the autouse fixtures (they run in name order), so FLEET-FENCE wraps the Popen this test's file set"""
    for n in SP_NAMES:
        monkeypatch.setattr(_sp, n, getattr(_sp, n))          # its undo puts back this value, whatever the test assigned
    for n, v in _SP_AT_IMPORT.get(os.path.normcase(str(request.node.path)), {}).items():
        monkeypatch.setattr(_sp, n, v)


@pytest.fixture(autouse=True)
def _land_local_runner_lane_on_for_its_own_tests(request, monkeypatch):
    """LAND-LOCAL (engine 11-14): the GitHub runner lane is OFF by default (tools/project_land.runners_on, since both accounts are suspended). The tests of
    project_land's lane code (test_kill_project_land_*) drive that lane with fakes, so they switch it on for themselves - and only they."""
    if 'project_land' in os.path.basename(str(request.node.fspath)):
        monkeypatch.setenv('B4L_LAND_RUNNERS', '1')
    yield


# TEST-ISOLATE (engine 11-15, D26-RED-ON-MASTER): d26_money_proof.child() puts a fake engine's root on sys.path and
# imports its modules, which then stay in sys.modules for every later test file in the same pytest run. Run one by one
# the 37 d26 tests pass; run together (as the lander runs them) 18 failed, each later test loading the fake engine of an
# earlier test's temp dir. After each test this puts sys.path back and drops the modules loaded from a temp folder.
@pytest.fixture(autouse=True)
def _restore_import_state():
    path0 = list(sys.path)
    mods0 = dict(sys.modules)          # by object: a test may pop a real module and load a temp copy under its name
    yield
    sys.path[:] = path0
    tmp = os.path.normcase(os.path.realpath(tempfile.gettempdir()))
    for name, m in list(sys.modules.items()):
        if m is mods0.get(name):
            continue
        try:
            where = [getattr(m, '__file__', None) or ''] + [str(x) for x in (getattr(m, '__path__', None) or [])]
        except TypeError:      # torch.classes' __path__ is a _ClassNamespace, not a list (S2 GPU-SCREEN imports torch)
            where = [getattr(m, '__file__', None) or '']
        if not any(w and os.path.normcase(os.path.realpath(w)).startswith(tmp) for w in where):  # a namespace package has no __file__
            continue
        old = mods0.get(name)
        if old is None:
            sys.modules.pop(name, None)
        else:
            sys.modules[name] = old
        parent, _, leaf = name.rpartition('.')  # `import a.b as E` reads b off package a, so the attribute goes back too
        pm = sys.modules.get(parent) if parent else None
        if pm is not None and getattr(pm, leaf, None) is m:
            if old is None:
                delattr(pm, leaf)
            else:
                setattr(pm, leaf, old)

# RL-FOCUS (forge 12-09, row t_261209012438c180af): tools/idle_route.py reads plans/release_focus.json to keep the PAID seats on
# the release's own rows while the release runs. That file is the LIVE calendar, and a test's board is not the live board: while
# the release is active every suite that runs the router from a worktree would turn red on its own fixtures (measured: the
# idle_route selftest's own PROBLEM-row plant came back empty). The fixture points the reader at a path that does not exist, so
# what a test measures is what it built; a test that IS the focus sets its own path with monkeypatch.setenv after this one.
@pytest.fixture(autouse=True)
def _release_focus_offline(tmp_path, monkeypatch):
    monkeypatch.setenv('B4L_RELEASE_FOCUS', str(tmp_path / 'no_release_focus.json'))
    # LEAD-HOLD (same row, part 4): the power gate reads goal.json through one hub artifact call; a test's board must never be
    # decided by the live accounts' weekly burn, so the reader is off unless the test itself names a file.
    monkeypatch.setenv('B4L_POWER_GOAL', 'off')
    yield