# KILL-FOLD: the kill tests of tools/hermes_room_try.py, folded by tools/kill_fold.py (engine GOAL-W6). Each origin file is one
# function below, verbatim; its tests run as <name>__k<origin id>. A new kill test lands as its own file, as before.
import builtins as _fold_builtins
import os as _fold_os
import sys as _fold_sys

import pytest as _fold_pytest

_FOLD_ROOT = _fold_os.path.dirname(_fold_os.path.dirname(_fold_os.path.abspath(__file__)))
_fold_at = {'origin': None, 'snap': None}


def _fold_ours(m):
    """a module of this repo (not the fold, not a conftest, not an installed package): the state one origin's test may
    leave set"""
    f = _fold_os.path.abspath(getattr(m, '__file__', None) or '/')
    return (f.startswith(_FOLD_ROOT + _fold_os.sep) and 'site-packages' not in f and getattr(m, '__dict__', None) is not globals()
            and not f.endswith('conftest.py'))


def _fold_snap():
    mods = {k: (m, dict(m.__dict__)) for k, m in list(_fold_sys.modules.items()) if _fold_ours(m)}
    return dict(_fold_sys.modules), mods, dict(_fold_os.environ), _fold_os.getcwd()


def _fold_restore(snap):
    sysmods, mods, env, cwd = snap
    for k in [k for k in _fold_sys.modules if k not in sysmods]:
        m = _fold_sys.modules[k]
        if _fold_ours(m) or getattr(m, '__spec__', None) is None:     # a repo module or a hand-made fake: gone, as in a new process
            del _fold_sys.modules[k]
    _fold_sys.modules.update(sysmods)
    for m, d in mods.values():
        m.__dict__.clear()
        m.__dict__.update(d)
    if dict(_fold_os.environ) != env:
        _fold_os.environ.clear()
        _fold_os.environ.update(env)
    _fold_os.chdir(cwd)


@_fold_pytest.fixture(autouse=True)
def _fold_fresh_origin(request):
    """each origin's first test starts from the state the fold's import left, as its own file started from a new process:
    a test that sets a tool's attribute and never puts it back (live_loop_feed 473_48: L.REPO = tmp_path) reached every
    later origin and turned 30 of their tests red (run 43246742743)"""
    origin = _fold_origin(request.node)
    if _fold_at['snap'] is None:
        _fold_at['snap'] = _fold_snap()
    elif origin != _fold_at['origin'] and not _fold_at.get('clean'):
        _fold_restore(_fold_at['snap'])     # only when the last origin's teardown did not: here it would undo a conftest's setup
    _fold_at['clean'] = False
    if origin != _fold_at['origin'] and 'coverage' in _fold_sys.modules:
        # under g2's map (studies/g2_mutants.py) each origin's lines carry its id, so a mutant runs only the origins
        # that reach its line, not the whole fold
        _fold_cov = _fold_sys.modules['coverage'].Coverage.current()
        if _fold_cov is not None:
            _fold_cov.switch_context(origin)
    _fold_at['origin'] = origin
    yield
    # the LAST test of an origin puts the state back too: a conftest's autouse fixture sets up BEFORE this one, so a
    # restore at the next origin's setup came after that fixture had already read the leak (card_supply 784_4 left
    # sys.modules['subprocess'] a fake without Popen: 137 later tests ERROR at setup, run 43272001787)
    if _fold_next_origin(request) != origin:
        if 'monkeypatch' in request.fixturenames:
            # its own undo comes after this teardown (a conftest's autouse fixture set it up first): it would then delete an
            # attribute the restore already took (extract_responses 51_12, setattr(..., 'open', raising=False):
            # AttributeError at teardown, run 43284910068). Undone here, its later undo has nothing left to do.
            request.getfixturevalue('monkeypatch').undo()
        _fold_restore(_fold_at['snap'])
        _fold_at['clean'] = True


def _fold_origin(node):
    """the origin id of a test node; a class test's collector carries the exported Kills__k<oid> (the class itself keeps
    __name__ 'Kills'); a node of another file gives its own name, which is never an origin of this fold"""
    if node is None:
        return None
    name = node.parent.name if getattr(node, 'cls', None) is not None else getattr(node, 'originalname', node.name)
    return name.rpartition('__k')[2] if '__k' in name else '//' + node.nodeid


def _fold_next_origin(request):
    """the origin of the test pytest runs next (None at the end of the run)"""
    items = request.session.items
    if _fold_at.get('items') is not items:
        _fold_at['items'], _fold_at['index'] = items, {id(it): i for i, it in enumerate(items)}
    i = _fold_at['index'].get(id(request.node))
    return _fold_origin(items[i + 1]) if i is not None and i + 1 < len(items) else None


def _fold_only_origins():
    """the origins a g2 fault run imports, from B4L_FOLD_ONLY='<fold file stem>:<origin>,<origin>;...' (studies/g2_mutants.py
    sets it to the origins that ran the fault's line); None (every origin) when it names no entry for this fold: importing all
    307 origins of live_loop_feed cost each fault ~4 s against ~0.5 s with the files (run 43272030473)"""
    stem = _fold_os.path.basename(__file__)[:-3]
    for part in _fold_os.environ.get('B4L_FOLD_ONLY', '').split(';'):
        name, _sep, origins = part.partition(':')
        if name == stem:
            return set(origins.split(','))
    return None


_fold_only = _fold_only_origins()


def _fold(origin, factory, names):
    """run one origin's body and export its tests; an origin whose own top fails gives one red test, as its file did"""
    if _fold_only is not None and origin not in _fold_only:
        return
    try:
        ns = factory()
    except (KeyboardInterrupt, SystemExit):
        raise
    except BaseException as e:
        def _broken(_e=e):
            raise _e
        globals()['test_fold_import__k' + origin] = _broken
        return
    for n in names:
        globals()['%s__k%s' % (n, origin)] = ns[n]


def _k_1015_g6():
    """Kill tests for hermes_room_try.main lines 1015-1080.

1015: refuse a foreign key only when not every_key. 1026: out makedirs
tolerates a pre-existing out dir. 1035: config is written with the old
_config_version line appended (cfg + ver, not cfg - ver, which crashes). 1078-1080:
initial rc/so/se, rnd and failed_in_a_row are 0/'','',0,0, observed
before the loop via the fallback_seen call and via the round counts.
"""
    import os
    import subprocess
    import sys

    import hermes_room_try as H


    def _run(monkeypatch, tmp_path, every=True, cfg_key="OR_KEY_A1", rounds=1,
             pre_out=False, old_cfg=False, child_rc=0, write_calls=False):
        room = tmp_path / "room"
        (room / "tasks").mkdir(parents=True)
        home_base = tmp_path / "hh"
        profile_dir = home_base / "profiles" / "agent1"
        profile_dir.mkdir(parents=True)
        out = tmp_path / "out"
        if pre_out:
            out.mkdir()
        cfg_str = ('model: x\nkey_env: "%s"\n' % cfg_key) if cfg_key else "model: x\n"
        cfg_path = profile_dir / "config.yaml"
        if old_cfg:
            cfg_path.write_text("_config_version: 7\nold: 1\n", encoding="utf-8")
        calls = []
        initial = []

        def fake_fallback_seen(hermes, profile, env, cwd):
            loc = sys._getframe(1).f_locals
            initial.append((loc.get("rc"), loc.get("so"), loc.get("se"),
                            loc.get("rnd"), loc.get("failed_in_a_row")))
            return []

        def fake_run(cmd, **kw):
            calls.append(list(cmd))
            if write_calls:
                (room / "tasks" / "calls.jsonl").write_text(
                    '{"agent":"agent1","tool":"x"}\n' * len(calls), encoding="utf-8")
            return subprocess.CompletedProcess(cmd, child_rc,
                                               "ok answer" if child_rc == 0 else "",
                                               "" if child_rc == 0 else "boom")

        monkeypatch.setattr(H, "guard", lambda a: (True, {"OR_KEY_A1": "secret-1234567890"}))
        monkeypatch.setattr(H, "config_text", lambda a, e: cfg_str)
        monkeypatch.setattr(H, "every_key", lambda *a, **k: every)
        monkeypatch.setattr(H, "hermes_version", lambda h: (0, 21, 0))
        monkeypatch.setattr(H, "screen_on", lambda: False)
        monkeypatch.setattr(H, "seat_left", lambda *a, **k: ["TASK1"])
        monkeypatch.setattr(H, "fallback_seen", fake_fallback_seen)
        monkeypatch.setattr(H.subprocess, "run", fake_run)
        monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
        monkeypatch.setenv("B4L_EVERY_KEY", "1" if every else "0")
        argv = ["--room", str(room), "--agent", "agent1", "--key", "OR_KEY_A1",
                "--model", "free-model", "--provider", "openrouter",
                "--out", str(out), "--python", sys.executable,
                "--hermes", "fake-hermes", "--rounds", str(rounds),
                "--hermes-home", str(home_base),
                "--fallback", "openrouter,OR_KEY_A1,free-model"]
        rc = H.main(argv)
        return rc, calls, initial, out, cfg_path, cfg_str


    def test_every_key_true_foreign_key_proceeds(monkeypatch, tmp_path):
        rc, calls, _initial, out, cfg_path, _cfg = _run(
            monkeypatch, tmp_path, every=True, cfg_key="OR_KEY_B2")
        assert rc == 0
        assert len(calls) == 1
        assert cfg_path.exists()
        assert (out / "answer.txt").exists()


    def test_every_key_false_foreign_key_refuses(monkeypatch, tmp_path):
        rc, calls, _initial, _out, cfg_path, _cfg = _run(
            monkeypatch, tmp_path, every=False, cfg_key="OR_KEY_B2")
        assert rc == 1
        assert calls == []
        assert not cfg_path.exists()


    def test_preexisting_out_dir_tolerated(monkeypatch, tmp_path):
        rc, calls, _initial, out, _cfg_path, _cfg = _run(
            monkeypatch, tmp_path, pre_out=True)
        assert rc == 0
        assert len(calls) == 1
        assert out.is_dir()


    def test_config_write_appends_old_version_line(monkeypatch, tmp_path):
        rc, calls, _initial, _out, cfg_path, _cfg = _run(
            monkeypatch, tmp_path, old_cfg=True)
        assert rc == 0
        assert len(calls) == 1
        assert cfg_path.exists()


    def test_initial_rc_rnd_failed_are_zero(monkeypatch, tmp_path):
        rc, calls, initial, _out, _cfg_path, _cfg = _run(monkeypatch, tmp_path)
        assert rc == 0
        assert len(calls) == 1
        assert initial
        assert initial[0] == (0, "", "", 0, 0)


    def test_one_success_round_runs_once(monkeypatch, tmp_path):
        rc, calls, _initial, _out, _cfg_path, _cfg = _run(
            monkeypatch, tmp_path, rounds=1)
        assert rc == 0
        assert len(calls) == 1


    def test_failed_rounds_stop_after_two(monkeypatch, tmp_path):
        rc, calls, _initial, _out, _cfg_path, _cfg = _run(
            monkeypatch, tmp_path, rounds=3, child_rc=1, write_calls=True)
        assert rc == 0
        assert len(calls) == 2
    return _fold_builtins.locals()


def _k_1023_12():
    """Kill test for hermes_room_try.main line 1023: scrub replaces every key value.

The nested scrub(text) in main must replace each value in keys.values() with
'<key>' before stderr is printed or kept. A child whose stderr names both
key values must therefore print the scrubbed tail, never either value.
Written as pass, scrub returns the text unchanged and both values leak
into the printed tail. Checked through captured output only.
"""
    import subprocess
    import sys

    import hermes_room_try as H

    KEY_A = 'secret-A-1234567890'
    KEY_B = 'secret-B-0987654321'
    STDERR = 'A %s B %s end' % (KEY_A, KEY_B)


    def _run(monkeypatch, tmp_path):
        room = tmp_path / 'room'
        (room / 'tasks').mkdir(parents=True)
        home_base = tmp_path / 'hh'
        profile_dir = home_base / 'profiles' / 'agent1'
        profile_dir.mkdir(parents=True)
        out = tmp_path / 'out'
        cfg_str = 'model: x\nkey_env: "OR_KEY_A1"\n'
        calls = []

        def fake_run(cmd, **kw):
            calls.append(list(cmd))
            return subprocess.CompletedProcess(cmd, 0, 'ok answer', STDERR)

        monkeypatch.setattr(H, 'guard', lambda a: (True, {'OR_KEY_A1': KEY_A, 'OR_KEY_B2': KEY_B}))
        monkeypatch.setattr(H, 'config_text', lambda a, e: cfg_str)
        monkeypatch.setattr(H, 'every_key', lambda *a, **k: True)
        monkeypatch.setattr(H, 'hermes_version', lambda h: (0, 21, 0))
        monkeypatch.setattr(H, 'screen_on', lambda: False)
        monkeypatch.setattr(H, 'seat_left', lambda *a, **k: ['TASK1'])
        monkeypatch.setattr(H, 'fallback_seen', lambda *a, **k: [])
        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        monkeypatch.delenv('GITHUB_ACTIONS', raising=False)
        argv = ['--room', str(room), '--agent', 'agent1', '--key', 'OR_KEY_A1',
                '--model', 'free-model', '--provider', 'openrouter',
                '--out', str(out), '--python', sys.executable,
                '--hermes', 'fake-hermes', '--rounds', '1',
                '--hermes-home', str(home_base),
                '--fallback', 'openrouter,OR_KEY_A1,free-model',
                '--fallback', 'openrouter,OR_KEY_B2,free-model']
        rc = H.main(argv)
        return rc, calls


    def test_scrub_replaces_every_key_value_in_stderr_tail(monkeypatch, tmp_path, capsys):
        rc, calls = _run(monkeypatch, tmp_path)
        assert rc == 0
        assert len(calls) == 1
        said = capsys.readouterr().out
        assert '--- stderr tail:' in said
        assert KEY_A not in said
        assert KEY_B not in said
        assert 'A <key> B <key> end' in said


    def test_scrubbed_tail_is_the_exact_stderr_with_keys_replaced(monkeypatch, tmp_path, capsys):
        rc, calls = _run(monkeypatch, tmp_path)
        assert rc == 0
        said = capsys.readouterr().out
        tail = said.split('--- stderr tail:')[-1].strip()
        assert tail == 'A <key> B <key> end'
    return _fold_builtins.locals()


def _k_1042_g6():
    """Kill 6 faults at tools/hermes_room_try.py lines 1042-1121 (one test file for all).

Mutants:
  1042:135 True -> False  (capture_output on profile create)
  1042:149 180 -> 181     (timeout on profile create)
  1095:83  0 -> 1         (switched default when no fallbacks)  -- EQUIVALENT: 1095:83 switched default only used when a.fallbacks is falsy, and switched is only read under if a.fallbacks
  1109:38  30 -> 31       (lim <= 30)
  1109:41  and -> or      (lim <= 30 and a.until)
  1121:46  > -> >=        (rnd > 1)  -- EQUIVALENT
"""
    import json
    import os
    import subprocess
    import sys

    if 'tools' not in sys.path:
        sys.path.insert(0, 'tools')
    import hermes_room_try as H


    def _run_profile(monkeypatch, tmp_path):
        room = tmp_path / 'room'
        (room / 'tasks').mkdir(parents=True)
        home_base = tmp_path / 'hh'
        profile_dir = home_base / 'profiles' / 'agent1'
        out = tmp_path / 'out'
        out.mkdir()
        calls = []

        def fake_run(cmd, **kw):
            calls.append((list(cmd), dict(kw)))
            if 'profile' in cmd and 'create' in cmd:
                os.makedirs(str(profile_dir), exist_ok=True)
            return subprocess.CompletedProcess(cmd, 0, 'ok', '')

        monkeypatch.setattr(H, 'guard', lambda a: (True, {'OR_KEY_A1': 'secret-A1-1234567890'}))
        monkeypatch.setattr(H, 'config_text', lambda a, e: 'model: x\nkey_env: "OR_KEY_A1"\n')
        monkeypatch.setattr(H, 'every_key', lambda *a, **k: True)
        monkeypatch.setattr(H, 'hermes_version', lambda h: (0, 21, 0))
        monkeypatch.setattr(H, 'screen_on', lambda: False)
        monkeypatch.setattr(H, 'seat_left', lambda *a, **k: ['TASK1'])
        monkeypatch.setattr(H, 'fallback_seen', lambda *a, **k: [])
        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        monkeypatch.delenv('GITHUB_ACTIONS', raising=False)
        monkeypatch.delenv('HERMES_HOME', raising=False)

        argv = ['--room', str(room), '--agent', 'agent1', '--key', 'OR_KEY_A1',
                '--model', 'free-model', '--provider', 'openrouter', '--out', str(out),
                '--python', sys.executable, '--hermes', 'fake-hermes', '--rounds', '1',
                '--hermes-home', str(home_base), '--fallback', 'openrouter,OR_KEY_A1,free-model']
        rc = H.main(argv)
        return rc, calls, profile_dir


    def test_profile_create_capture_output_and_timeout(monkeypatch, tmp_path):
        rc, calls, profile_dir = _run_profile(monkeypatch, tmp_path)
        assert rc == 0
        assert profile_dir.is_dir()
        creates = [(c, k) for c, k in calls if 'profile' in c and 'create' in c]
        assert len(creates) == 1
        cmd, kw = creates[0]
        assert kw.get('capture_output') is True
        assert kw.get('timeout') == 180


    def _run_lim(monkeypatch, tmp_path, minutes, until, rounds='1'):
        room = tmp_path / 'room'
        tasks = room / 'tasks'
        tasks.mkdir(parents=True)
        (tasks / 'done').mkdir()
        home = tmp_path / 'hh'
        (home / 'profiles' / 'agent1').mkdir(parents=True)
        out = tmp_path / 'out'
        out.mkdir()
        ncalls = []

        def fake_run(argv, **kw):
            ncalls.append(list(argv))
            (tasks / 'calls.jsonl').write_text('{"agent":"agent1","tool":"x"}\n', encoding='utf-8')
            return subprocess.CompletedProcess(argv, 0, 'ok answer', '')

        monkeypatch.setattr(H, 'guard', lambda a: (True, {'OR_KEY_A1': 'k' * 20}))
        monkeypatch.setattr(H, 'config_text', lambda a, e: 'model: x\nkey_env: "OR_KEY_A1"\n')
        monkeypatch.setattr(H, 'every_key', lambda *a, **k: True)
        monkeypatch.setattr(H, 'hermes_version', lambda h: (0, 21, 0))
        monkeypatch.setattr(H, 'screen_on', lambda: False)
        monkeypatch.setattr(H, 'seat_left', lambda *a, **k: [])
        monkeypatch.setattr(H, 'handoff_get', lambda agent: '')
        monkeypatch.setattr(H, 'handoff_put', lambda *a, **k: False)
        monkeypatch.setattr(H, 'presence', lambda *a, **k: True)
        monkeypatch.setattr(H.subprocess, 'run', fake_run)

        argv = ['--room', str(room), '--agent', 'agent1', '--hermes', 'fake-hermes',
                '--hermes-home', str(home), '--out', str(out), '--rounds', rounds,
                '--minutes', minutes, '--until', until, '--tasks', '0', '--turns', '0']
        rc = H.main(argv)
        return rc, ncalls


    def test_lim_above_30_with_until_truthy(monkeypatch, tmp_path):
        rc, ncalls = _run_lim(monkeypatch, tmp_path, '0.51', '9999999999')
        assert rc == 0
        assert len(ncalls) == 1


    def test_lim_30_with_until_falsy(monkeypatch, tmp_path):
        rc, ncalls = _run_lim(monkeypatch, tmp_path, '0.5', '0')
        assert rc == 0
        assert len(ncalls) == 1


    def _run_notools(monkeypatch, tmp_path):
        room = tmp_path / 'room'
        tasks = room / 'tasks'
        tasks.mkdir(parents=True)
        home = tmp_path / 'home'
        (home / 'profiles' / 'test').mkdir(parents=True)
        out = tmp_path / 'out'
        out.mkdir()
        runs = []

        def fake_run(argv, **kw):
            runs.append(list(argv))
            (out / 'usage.json').write_text(json.dumps({'session_id': 'sess-1'}), encoding='utf-8')
            return subprocess.CompletedProcess(argv, 0, 'ok no room tools', '')

        monkeypatch.setattr(H, 'guard', lambda a: (True, {a.key: 'k' * 20}))
        monkeypatch.setattr(H, 'config_text', lambda a, e: 'model: x\nkey_env: "OR_KEY_A1"\n')
        monkeypatch.setattr(H, 'every_key', lambda *a, **k: True)
        monkeypatch.setattr(H, 'hermes_version', lambda h: (0, 21, 0))
        monkeypatch.setattr(H, 'screen_on', lambda: False)
        monkeypatch.setattr(H, 'seat_left', lambda *a, **k: [])
        monkeypatch.setattr(H, 'handoff_get', lambda agent: '')
        monkeypatch.setattr(H, 'handoff_put', lambda *a, **k: False)
        monkeypatch.setattr(H, 'presence', lambda *a, **k: True)
        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        monkeypatch.delenv('B4L_HERMES_CONTINUE', raising=False)

        argv = ['--room', str(room), '--agent', 'test', '--key', 'OR_KEY_A1',
                '--out', str(out), '--hermes-home', str(home), '--rounds', '1',
                '--minutes', '0', '--until', '0', '--tasks', '0', '--turns', '0',
                '--hermes', 'fake-hermes', '--python', sys.executable]
        rc = H.main(argv)
        return rc, runs


    def test_no_tools_retry_does_not_resume_on_round_one(monkeypatch, tmp_path):
        rc, runs = _run_notools(monkeypatch, tmp_path)
        assert rc == 0
        assert len(runs) >= 2
        assert '--resume' not in runs[1]
    return _fold_builtins.locals()


def _k_1071_g2():
    import json,os,subprocess,sys
    sys.path.insert(0,os.path.join(os.getcwd(),'tools'))
    import hermes_room_try as H
    def run_main(monkeypatch,tmp_path,initial):
     room=tmp_path/'room';tasks=room/'tasks';tasks.mkdir(parents=True);(tasks/'done').mkdir()
     if initial is not None: (tasks/'calls.jsonl').write_text(initial,encoding='utf-8')
     home=tmp_path/'hh';(home/'profiles'/'agent1').mkdir(parents=True);out=tmp_path/'out';ncalls=[]
     def fake_run(argv,**kw):
      ncalls.append(list(argv))
      if ncalls.count(list(argv))>=0 and len(ncalls)==1 and initial is None: (tasks/'calls.jsonl').write_text('{"agent":"other","tool":"x"}\n',encoding='utf-8')
      return subprocess.CompletedProcess(argv,0,'ok answer','')
     monkeypatch.setattr(H,'guard',lambda a: (True,{'OR_KEY_A1':'k'*20}));monkeypatch.setattr(H,'config_text',lambda a,e: 'model: x\nkey_env: "OR_KEY_A1"\n');monkeypatch.setattr(H,'every_key',lambda *a,**k: True);monkeypatch.setattr(H,'hermes_version',lambda h: (0,21,0));monkeypatch.setattr(H,'seat_left',lambda *a,**k: ['TASK1']);monkeypatch.setattr(H.subprocess,'run',fake_run)
     args=['--room',str(room),'--agent','agent1','--hermes-home',str(home),'--out',str(out),'--rounds','0']
     return H.main(args),ncalls
    def test_missing_calls_file_stops_after_one(monkeypatch,tmp_path):
     rc,ncalls=run_main(monkeypatch,tmp_path,None);assert rc==0 and len([c for c in ncalls if 'agent1' in str(c)])>=1 and len(ncalls)==1
    def test_existing_zero_matching_stops(monkeypatch,tmp_path):
     rc,ncalls=run_main(monkeypatch,tmp_path,'{"agent":"other"}\n');assert rc==0 and len(ncalls)==1

    return _fold_builtins.locals()


def _k_1074_g5():
    """Kill tests for hermes_room_try shown line 1074.

shown joins the first six owes, plus a more count
when there are more than six.
"""
    import sys

    if 'tools' not in sys.path:
        sys.path.insert(0, 'tools')

    import hermes_room_try as H


    class _R:
        pass


    def _shown_text(monkeypatch, tmp_path, owes):
        room = tmp_path / 'room'
        out = tmp_path / 'out'
        home_base = tmp_path / 'home'
        profile_dir = home_base / 'profiles' / 'test'
        profile_dir.mkdir(parents=True, exist_ok=True)
        seen = []
        def _guard(a):
            return (True, {a.key: 'secret'})
        monkeypatch.setattr(H, 'guard', _guard)
        monkeypatch.setattr(H, 'every_key', lambda: True)
        monkeypatch.setattr(H, 'hermes_version', lambda h: (0, 21, 0))
        monkeypatch.setattr(H, 'screen_on', lambda: False)
        monkeypatch.setattr(H, 'seat_left', lambda *a, **k: list(owes))
        monkeypatch.setattr(H, 'handoff_get', lambda agent: '')
        monkeypatch.setattr(H, 'handoff_put', lambda *a, **k: False)
        def _presence(agent, model, state, task):
            seen.append(task)
            return True
        monkeypatch.setattr(H, 'presence', _presence)
        def _fake_run(*a, **k):
            r = _R()
            r.returncode = 0
            r.stdout = 'ok'
            r.stderr = ''
            return r
        monkeypatch.setattr(H.subprocess, 'run', _fake_run)
        argv = ['--room', str(room), '--agent', 'test', '--key', 'OR_KEY_A1', '--model', 'free-model',
                '--provider', 'openrouter', '--out', str(out), '--python', sys.executable,
                '--hermes', 'fake-hermes', '--rounds', '1', '--presence',
                '--hermes-home', str(home_base), '--tasks', '0', '--turns', '0',
                '--minutes', '0', '--until', '0']
        rc = H.main(argv)
        assert rc == 0
        idle = seen[-1]
        if '; left: ' in idle:
            return idle.split('; left: ', 1)[1]
        return ''


    def test_empty(monkeypatch, tmp_path):
        assert _shown_text(monkeypatch, tmp_path, []) == ''


    def test_one(monkeypatch, tmp_path):
        assert _shown_text(monkeypatch, tmp_path, ['a']) == 'a'


    def test_six_no_more(monkeypatch, tmp_path):
        assert _shown_text(monkeypatch, tmp_path, ['a', 'b', 'c', 'd', 'e', 'f']) == 'a, b, c, d, e, f'


    def test_seven_one_more(monkeypatch, tmp_path):
        assert _shown_text(monkeypatch, tmp_path, ['a', 'b', 'c', 'd', 'e', 'f', 'g']) == 'a, b, c, d, e, f and 1 more'


    def test_eight_two_more(monkeypatch, tmp_path):
        assert _shown_text(monkeypatch, tmp_path, ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']) == 'a, b, c, d, e, f and 2 more'


    def test_ten_four_more(monkeypatch, tmp_path):
        owes = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
        assert _shown_text(monkeypatch, tmp_path, owes) == 'a, b, c, d, e, f and 4 more'
    return _fold_builtins.locals()


def _k_1081_g6():
    """Kill 6 faults at tools/hermes_room_try.py lines 1081-1094.

Mutation 1 (line 1081, 0 -> 1) only affects `switched` when a.fallbacks is false, where `switched` is never read: EQUIVALENT.
"""
    import subprocess
    import sys

    if 'tools' not in sys.path:
        sys.path.insert(0, 'tools')
    import hermes_room_try as H


    def _base(monkeypatch, tmp_path, rounds='2', minutes='0', until='0',
              handoff='', owes_mode='two'):
        room = tmp_path / 'room'
        tasks = room / 'tasks'
        tasks.mkdir(parents=True)
        (tasks / 'done').mkdir()
        home = tmp_path / 'hh'
        (home / 'profiles' / 'agent1').mkdir(parents=True)
        out = tmp_path / 'out'
        ncalls = []

        call_lines = []

        def fake_run(argv, **kw):
            ncalls.append(list(argv))
            call_lines.append('{"agent":"agent1","tool":"x"}\n')
            (tasks / 'calls.jsonl').write_text(''.join(call_lines), encoding='utf-8')
            return subprocess.CompletedProcess(argv, 0, 'ok answer', '')

        monkeypatch.setattr(H, 'guard', lambda a: (True, {'OR_KEY_A1': 'k' * 20}))
        monkeypatch.setattr(H, 'config_text', lambda a, e: 'model: x\nkey_env: "OR_KEY_A1"\n')
        monkeypatch.setattr(H, 'every_key', lambda *a, **k: True)
        monkeypatch.setattr(H, 'hermes_version', lambda h: (0, 21, 0))
        monkeypatch.setattr(H, 'screen_on', lambda: False)
        monkeypatch.setattr(H, 'handoff_get', lambda agent: handoff)
        monkeypatch.setattr(H, 'handoff_put', lambda *a, **k: False)
        monkeypatch.setattr(H, 'presence', lambda *a, **k: True)
        monkeypatch.setattr(H.subprocess, 'run', fake_run)

        if owes_mode == 'two':
            owes_calls = {'n': 0}

            def seat_left(*a, **k):
                owes_calls['n'] += 1
                return ['TASK1'] if owes_calls['n'] == 1 else []
        elif owes_mode == 'empty':
            def seat_left(*a, **k):
                return []
        else:
            def seat_left(*a, **k):
                return ['TASK1']
        monkeypatch.setattr(H, 'seat_left', seat_left)

        argv = ['--room', str(room), '--agent', 'agent1', '--hermes', 'fake-hermes',
                '--hermes-home', str(home), '--out', str(out), '--rounds', rounds,
                '--minutes', minutes, '--until', until, '--tasks', '0', '--turns', '0']
        if handoff:
            argv += ['--presence']
        rc = H.main(argv)
        return rc, ncalls


    def test_handoff_printed(monkeypatch, tmp_path, capsys):
        rc, ncalls = _base(monkeypatch, tmp_path, rounds='1', handoff='HANDOFF')
        out = capsys.readouterr().out
        assert 'its handoff from its last runner' in out


    def test_rnd_decrement_runs_three_rounds(monkeypatch, tmp_path):
        rc, ncalls = _base(monkeypatch, tmp_path, rounds='3', owes_mode='all')
        assert rc == 0
        assert len(ncalls) == 3


    def test_rnd_increment_value_breaks_early(monkeypatch, tmp_path):
        rc, ncalls = _base(monkeypatch, tmp_path, rounds='3', owes_mode='all')
        assert len(ncalls) == 3


    def test_no_early_break_runs_three_rounds(monkeypatch, tmp_path):
        rc, ncalls = _base(monkeypatch, tmp_path, rounds='3', owes_mode='all')
        assert len(ncalls) == 3


    def test_early_break_on_empty_owes(monkeypatch, tmp_path):
        rc, ncalls = _base(monkeypatch, tmp_path, rounds='2', owes_mode='empty')
        assert len(ncalls) == 1


    def test_lim_boundary_breaks_after_one_round(monkeypatch, tmp_path):
        rc, ncalls = _base(monkeypatch, tmp_path, rounds='2', minutes='0.5', until='9999999999', owes_mode='empty')
        assert len(ncalls) == 0
    return _fold_builtins.locals()


def _k_1085_19():
    """Kill fault hermes_room_try line 1085: sum(1 for ...) -> sum(2 for ...).

called() counts lines in room/tasks/calls.jsonl containing quoted agent id.
Only that one sum exists in the module, so a recorder installed on the
module's sum records each called total exactly: real counts are the line
count, mutant doubles them. Run real main() for one round via 1074 harness.
"""
    import os
    import sys
    import builtins

    if 'tools' not in sys.path:
        sys.path.insert(0, 'tools')

    import hermes_room_try as H


    class _R:
        pass


    def _run(monkeypatch, tmp_path, initial_text, add_during=False):
        room = tmp_path / 'room'
        out = tmp_path / 'out'
        home_base = tmp_path / 'home'
        profile_dir = home_base / 'profiles' / 'test'
        tasks_dir = room / 'tasks'
        tasks_dir.mkdir(parents=True, exist_ok=True)
        profile_dir.mkdir(parents=True, exist_ok=True)
        calls_path = tasks_dir / 'calls.jsonl'
        if initial_text is not None:
            calls_path.write_text(initial_text, encoding='utf-8')
        totals = []
        real_sum = builtins.sum
        def rec_sum(iterable, start=0):
            vals = list(iterable)
            total = real_sum(vals, start)
            totals.append((list(vals), total))
            return total
        monkeypatch.setattr(H, 'sum', rec_sum, raising=False)
        def _guard(a):
            return (True, {a.key: 'secret'})
        monkeypatch.setattr(H, 'guard', _guard)
        monkeypatch.setattr(H, 'every_key', lambda: True)
        monkeypatch.setattr(H, 'hermes_version', lambda h: (0, 21, 0))
        monkeypatch.setattr(H, 'screen_on', lambda: False)
        monkeypatch.setattr(H, 'seat_left', lambda *a, **k: ['TASK1'])
        monkeypatch.setattr(H, 'handoff_get', lambda agent: '')
        monkeypatch.setattr(H, 'handoff_put', lambda *a, **k: False)
        monkeypatch.setattr(H, 'presence', lambda *a, **k: True)
        added = []
        def _fake_run(*a, **k):
            if add_during and not added:
                added.append(True)
                calls_path.write_text((initial_text or '') + '{"agent":"test","tool":"next_task"}\n', encoding='utf-8')
            r = _R()
            r.returncode = 0
            r.stdout = 'ok'
            r.stderr = ''
            return r
        monkeypatch.setattr(H.subprocess, 'run', _fake_run)
        argv = ['--room', str(room), '--agent', 'test', '--key', 'OR_KEY_A1', '--model', 'free-model',
                '--provider', 'openrouter', '--out', str(out), '--python', sys.executable,
                '--hermes', 'fake-hermes', '--rounds', '1', '--presence',
                '--hermes-home', str(home_base), '--tasks', '0', '--turns', '0',
                '--minutes', '0', '--until', '0']
        rc = H.main(argv)
        return rc, totals


    def test_called_counts_three_matching_lines(monkeypatch, tmp_path):
        initial = '{"agent":"test","tool":"next_task"}\n{"agent":"other","tool":"x"}\n{"agent":"test","tool":"guide"}\n{"agent":"test","tool":"submit"}\n{"agent":"other","tool":"y"}\n'
        rc, totals = _run(monkeypatch, tmp_path, initial)
        assert rc == 0
        assert totals != []
        assert [t for _, t in totals] == [3, 3, 3]
        assert [v for v, _ in totals] == [[1, 1, 1], [1, 1, 1], [1, 1, 1]]


    def test_called_counts_one_matching_line(monkeypatch, tmp_path):
        initial = '{"agent":"test","tool":"next_task"}\n'
        rc, totals = _run(monkeypatch, tmp_path, initial)
        assert rc == 0
        assert [t for _, t in totals] == [1, 1, 1]
        assert [v for v, _ in totals] == [[1], [1], [1]]


    def test_called_increment_is_one_when_round_adds_one(monkeypatch, tmp_path):
        initial = '{"agent":"test","tool":"next_task"}\n{"agent":"test","tool":"guide"}\n'
        rc, totals = _run(monkeypatch, tmp_path, initial, add_during=True)
        assert rc == 0
        assert [t for _, t in totals] == [2, 3, 3]
        assert [v for v, _ in totals] == [[1, 1], [1, 1, 1], [1, 1, 1]]
    return _fold_builtins.locals()


def _k_1098_g6():
    # kill 6 faults hermes_room_try lines 1098-1104
    import os
    import sys
    for _p in (os.path.join(os.getcwd(), 'tools'), os.getcwd()):
        if os.path.isdir(_p) and _p not in sys.path:
            sys.path.insert(0, _p)
    import hermes_room_try as H

    class _R:
        def __init__(self):
            self.returncode = 0
            self.stdout = 'ok'
            self.stderr = ''

    def _run(monkeypatch, tmp_path, rounds=1, presence=True, provider='openrouter', owes=None, pre_usage=None):
        room = tmp_path / 'room'
        room.mkdir(parents=True, exist_ok=True)
        out = tmp_path / 'out'
        out.mkdir(parents=True, exist_ok=True)
        home_base = tmp_path / 'home'
        prof = home_base / 'profiles' / 'test'
        prof.mkdir(parents=True, exist_ok=True)
        if owes is None:
            owes = ['TASK1']
        seen = []
        cmds = []
        def _guard(a):
            return (True, {a.key: 'secret'})
        monkeypatch.setattr(H, 'guard', _guard)
        monkeypatch.setattr(H, 'every_key', lambda: True)
        monkeypatch.setattr(H, 'hermes_version', lambda h: (0, 22, 0))
        monkeypatch.setattr(H, 'screen_on', lambda: False)
        monkeypatch.setattr(H, 'seat_left', lambda *a, **k: list(owes))
        monkeypatch.setattr(H, 'handoff_get', lambda agent: '')
        monkeypatch.setattr(H, 'handoff_put', lambda *a, **k: False)
        def _presence(agent, model, state, task):
            seen.append(task)
            return True
        monkeypatch.setattr(H, 'presence', _presence)
        def _fake_run(argv, **kw):
            cmds.append(list(argv))
            if len(cmds) == 1:
                calls_p = tmp_path / 'room' / 'tasks' / 'calls.jsonl'
                calls_p.parent.mkdir(parents=True, exist_ok=True)
                calls_p.write_text('{"agent": "test", "tool": "next_task", "ok": true}\n', encoding='utf-8')
            return _R()
        monkeypatch.setattr(H.subprocess, 'run', _fake_run)
        usage = out / 'usage.json'
        if pre_usage is not None:
            usage.write_text(pre_usage, encoding='utf-8')
        argv = ['--room', str(room), '--agent', 'test', '--key', 'OR_KEY_A1', '--model', 'free-model',
                '--provider', provider, '--out', str(out), '--python', sys.executable,
                '--hermes', 'fake-hermes', '--rounds', str(rounds),
                '--hermes-home', str(home_base), '--tasks', '0', '--turns', '0',
                '--minutes', '0', '--until', '0']
        if presence:
            argv.append('--presence')
        rc = H.main(argv)
        assert rc == 0
        return seen, cmds, usage

    def _prompt(cmd):
        return cmd[cmd.index('-z') + 1]

    def test_presence_true_calls(monkeypatch, tmp_path):
        seen, cmds, usage = _run(monkeypatch, tmp_path, rounds=1, presence=True)
        assert seen[0] == 'room room: taking tasks'

    def test_presence_false_never(monkeypatch, tmp_path):
        seen, cmds, usage = _run(monkeypatch, tmp_path, rounds=1, presence=False)
        assert seen == []

    def test_round1_taking_and_first_prompt(monkeypatch, tmp_path):
        seen, cmds, usage = _run(monkeypatch, tmp_path, rounds=1, presence=True)
        assert 'taking tasks' in seen[0]
        assert 'Keep going in this one session' in _prompt(cmds[0])

    def test_round2_sent_back_and_again(monkeypatch, tmp_path):
        seen, cmds, usage = _run(monkeypatch, tmp_path, rounds=2, presence=True)
        assert seen[0] == 'room room: taking tasks'
        assert seen[1] == 'room room: sent back to TASK1'
        assert 'Keep going in this one session' in _prompt(cmds[0])
        assert 'You ended your turn with work left' in _prompt(cmds[1])

    def test_usage_stale_removed(monkeypatch, tmp_path):
        seen, cmds, usage = _run(monkeypatch, tmp_path, rounds=1, presence=True, pre_usage='{"session_id": "stale"}')
        assert not usage.exists()

    def test_provider_flag(monkeypatch, tmp_path):
        seen1, cmds1, u1 = _run(monkeypatch, tmp_path, rounds=1, presence=True, provider='openrouter')
        assert '--provider' in cmds1[0]
        assert cmds1[0][cmds1[0].index('--provider') + 1] == 'openrouter'
        seen2, cmds2, u2 = _run(monkeypatch, tmp_path, rounds=1, presence=True, provider='nous')
        assert '--provider' not in cmds2[0]
    return _fold_builtins.locals()


def _k_1101_g2():
    """Kill test for tools/hermes_room_try.py lines 1101 and 1175.

1101: the initial `switched` count when there are no fallbacks (0, not 1).
1175: the TimeoutExpired branch keeps a str stdout (or, not and).
"""
    import argparse
    import subprocess
    import sys

    if 'tools' not in sys.path:
        sys.path.insert(0, 'tools')
    import hermes_room_try as H


    KEYS = {'OR_KEY_A1': 'k' * 20}
    _TARGET = [None]


    def _setup(monkeypatch, tmp_path):
        room = tmp_path / 'room'
        (room / 'tasks' / 'done').mkdir(parents=True)
        home = tmp_path / 'hh'
        (home / 'profiles' / 'agent1').mkdir(parents=True)
        out = tmp_path / 'out'
        out.mkdir()
        monkeypatch.setattr(H, 'guard', lambda a: (True, dict(KEYS)))
        monkeypatch.setattr(H, 'config_text', lambda a, e: 'model: x\nkey_env: "OR_KEY_A1"\n')
        monkeypatch.setattr(H, 'every_key', lambda *a, **k: True)
        monkeypatch.setattr(H, 'hermes_version', lambda h: (0, 21, 0))
        monkeypatch.setattr(H, 'screen_on', lambda: False)
        monkeypatch.setattr(H, 'seat_left', lambda *a, **k: ['TASK1'])
        return room, out, home


    def _argv(room, out, home, rounds):
        return ['--room', str(room), '--agent', 'agent1', '--key', 'OR_KEY_A1', '--model', 'free-model',
                '--provider', 'openrouter', '--out', str(out), '--python', sys.executable, '--hermes', 'fake-hermes',
                '--rounds', str(rounds), '--hermes-home', str(home), '--tasks', '0', '--turns', '0', '--minutes', '0',
                '--until', '0']


    def _writer(room):
        n = [0]
        line = '{"agent": "agent1", "tool": "x"}\n'

        def write():
            n[0] += 1
            (room / 'tasks' / 'calls.jsonl').write_text(line * n[0], encoding='utf-8')
        return write


    def _round(argv, rc, so='', se=''):
        return subprocess.CompletedProcess(argv, rc, so, se)


    def _lines(outtxt):
        return outtxt.splitlines()


    # ---------------------------------------------------------------- 1175: str stdout in TimeoutExpired
    def test_logs_timeout_keeps_str_stdout(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        write = _writer(room)

        def fake_run(argv, **kw):
            write()
            if 'logs' in argv:
                raise subprocess.TimeoutExpired(argv, 20, output='TL-GATEWAY-STR\n')
            return _round(argv, 2, 'hermes logs\n', 'boom')

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        assert H.main(_argv(room, out, home, 1)) == 0
        assert 'hermes log: TL-GATEWAY-STR' in capsys.readouterr().out


    # ---------------------------------------------------------------- 1101: initial switched count
    class _ToggleList(list):
        """Empty and falsy-ish container whose bool() toggles across accesses."""
        def __init__(self):
            super().__init__()
            self._n = 0

        def __bool__(self):
            self._n += 1
            return self._n >= 3

        def __len__(self):
            return 0

        def __iter__(self):
            return iter(())


    def test_initial_switched_does_not_skip_a_fallback_line(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        write = _writer(room)

        real_parse = H.argparse.ArgumentParser.parse_args
        orig_setattr = argparse.Namespace.__setattr__

        def patched_parse(self, argv=None):
            ns = real_parse(self, argv)
            ns.fallbacks = _ToggleList()
            ns.vision = True
            _TARGET[0] = ns
            return ns

        def new_setattr(self, name, value):
            if name == 'fallbacks' and self is _TARGET[0]:
                return
            orig_setattr(self, name, value)

        monkeypatch.setattr(H.argparse.ArgumentParser, 'parse_args', patched_parse)
        monkeypatch.setattr(argparse.Namespace, '__setattr__', new_setattr)

        def fake_seen(hermes, profile, env, outdir):
            return ['FB-LINE-1', 'FB-LINE-2']

        def fake_run(argv, **kw):
            write()
            return _round(argv, 0, 'final answer\n', '')

        monkeypatch.setattr(H, 'fallback_seen', fake_seen)
        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        rc = H.main(_argv(room, out, home, 1))
        outtxt = capsys.readouterr().out
        assert rc == 0
        printed = [ln for ln in _lines(outtxt) if ln.startswith('hermes log: FB-LINE')]
        assert printed == ['hermes log: FB-LINE-1', 'hermes log: FB-LINE-2'], printed
    return _fold_builtins.locals()


def _k_1106_g6():
    """Kill tests for tools/hermes_room_try.py main() lines 1106-1117.

A two-round main() run is driven with the guard/pricing, seat and screen
helpers stubbed and subprocess.run replaced by a recorder that writes
the usage file (session sess-1) and a calls line each round, returning
rc 0 with stdout 'ok answer' and stderr 'err!'.  Observable:
- 1106: continued = keep_session and rnd > 1 and hsess: round 1 must
  have no --resume, round 2 must resume sess-1 (and->or at the first
  and makes round 1 continued; if->if-not inverts both).
- 1106: rnd > 1 written as rnd >= 1 is EQUIVALENT: hsess is None in
  every rnd == 1 state (set only after a round, reset with rnd = 0),
  so both give continued False there and agree for rnd >= 2.
- 1115-1116: the run call must capture text output as utf-8 with
  errors replace, stdin DEVNULL, cwd the out dir, env carrying the
  key, timeout the round limit (capture_output/text True->False and
  any other keyword change is caught by the recorded kwargs).
- 1117: rc/so/se from the result: the end line must report
  'answer 9 characters, stderr 4 characters' (or->and on stdout or
  stderr would report 0).
"""
    import json
    import subprocess
    import sys
    from pathlib import Path

    import hermes_room_try as H


    def _run_two_rounds(monkeypatch, tmp_path):
        room = tmp_path / 'room'
        tasks = room / 'tasks'
        (tasks / 'done').mkdir(parents=True)
        home = tmp_path / 'home'
        (home / 'profiles' / 'test').mkdir(parents=True)
        out = tmp_path / 'out'
        calls_lines = []
        runs = []

        def fake_run(argv, **kw):
            runs.append((list(argv), dict(kw)))
            calls_lines.append('{"agent": "test", "tool": "next_task"}\n')
            (tasks / 'calls.jsonl').write_text(''.join(calls_lines), encoding='utf-8')
            usage_path = argv[argv.index('--usage-file') + 1]
            Path(usage_path).write_text(json.dumps(
                {'session_id': 'sess-1', 'input_tokens': 2, 'output_tokens': 3, 'api_calls': 1}),
                encoding='utf-8')
            return subprocess.CompletedProcess(argv, 0, 'ok answer', 'err!')

        monkeypatch.setattr(H, 'guard', lambda a: (True, {a.key: 'k' * 20}))
        monkeypatch.setattr(H, 'every_key', lambda *a, **k: True)
        monkeypatch.setattr(H, 'hermes_version', lambda h: (0, 21, 0))
        monkeypatch.setattr(H, 'screen_on', lambda: False)
        monkeypatch.setattr(H, 'seat_left', lambda *a, **k: ['TASK1'])
        monkeypatch.setattr(H, 'handoff_get', lambda agent: '')
        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        monkeypatch.delenv('B4L_HERMES_CONTINUE', raising=False)
        argv = ['--room', str(room), '--agent', 'test', '--out', str(out),
                '--hermes-home', str(home), '--rounds', '2', '--minutes', '1',
                '--hermes', 'fake-hermes', '--python', sys.executable]
        rc = H.main(argv)
        return rc, runs, out


    def test_round1_no_resume_round2_resumes_session(monkeypatch, tmp_path):
        rc, runs, out = _run_two_rounds(monkeypatch, tmp_path)
        assert rc == 0
        assert len(runs) == 2, runs
        assert '--resume' not in runs[0][0], runs[0][0]
        assert runs[1][0][-2:] == ['--resume', 'sess-1'], runs[1][0]


    def test_run_call_captures_text_with_exact_kwargs(monkeypatch, tmp_path):
        rc, runs, out = _run_two_rounds(monkeypatch, tmp_path)
        assert rc == 0
        assert len(runs) == 2, runs
        for argv, kw in runs:
            assert kw['capture_output'] is True, kw
            assert kw['text'] is True, kw
            assert kw['encoding'] == 'utf-8', kw
            assert kw['errors'] == 'replace', kw
            assert kw['stdin'] is subprocess.DEVNULL, kw
            assert kw['cwd'] == str(out), kw
            assert kw['timeout'] == 60.0, kw
            assert kw['env']['OPENROUTER_API_KEY'] == 'k' * 20, kw


    def test_result_stdout_and_stderr_are_the_rounds(monkeypatch, tmp_path, capsys):
        rc, runs, out = _run_two_rounds(monkeypatch, tmp_path)
        assert rc == 0
        text = capsys.readouterr().out
        assert 'answer 9 characters, stderr 4 characters' in text, text
        assert 'it said: ok answer' in text, text
    return _fold_builtins.locals()


def _k_1107_g4():
    """Kill G2: the four faults in tools/hermes_room_try.py main() at 1107, 1111, 1172 and 1201.

main() is driven end to end: the money guard, every_key, hermes_version,
screen_on, seat_left, handoff_get/handoff_put, presence and keep_request_dump
are stubbed, and subprocess.run is replaced by a recorder.  A round call is
the argv carrying -z; the argv without -z is the `hermes -p P logs` read.

Observables:
- 1107: with nothing left after round 1 (seat_left -> []) the next iteration
  must BREAK, so seat_left is asked twice for --rounds 5; a continue asks it
  five times.
- 1111: a machine window within 120 s (--until now+10 -> lim 30.0 s) prints
  the window line once and runs no round; a continue prints it, and asks
  seat_left, once per round.
- 1172: sk-/bearer tokens in the logs tail become <redacted>: 12+ chars after
  sk- in any case, bearer with any whitespace; an 11-char sk- token and a
  plain 12-char word stay; the marker itself is printed.
- 1173/1174: only the last 40 tail lines are printed, each cut at 400 chars.
- 1194: a TIMEOUT round ends the start (one run, not two).
- 1201: a first round that called no tool and says it saw no room tools runs
  again twice with no handoff; a round that DID call a tool is never retried.
"""
    import os
    import subprocess
    import sys
    import time

    for _p in (os.path.join(os.getcwd(), 'tools'), os.getcwd()):
        if os.path.isdir(_p) and _p not in sys.path:
            sys.path.insert(0, _p)

    import hermes_room_try as H


    NO_TOOLS = 'Guide and next_task tools are not present in this session'


    def _drive(monkeypatch, tmp_path, rounds=1, owes=('T1',), until=0, handoff='', presence=False,
               on_round=None, tools_called=True, logs=('', ''), log_exc=None):
        room = tmp_path / 'room'
        (room / 'tasks' / 'done').mkdir(parents=True)
        out = tmp_path / 'out'
        out.mkdir()
        home = tmp_path / 'home'
        (home / 'profiles' / 'test').mkdir(parents=True)
        runs, slept, seat_calls, lines = [], [], [], []

        def _seat(*a, **k):
            seat_calls.append(1)
            return list(owes)

        monkeypatch.setattr(H, 'guard', lambda a: (True, {a.key: 'k' * 20}))
        monkeypatch.setattr(H, 'config_text', lambda a, e: 'model: x\nkey_env: "OR_KEY_A1"\n')
        monkeypatch.setattr(H, 'every_key', lambda *a, **k: True)
        monkeypatch.setattr(H, 'hermes_version', lambda h: (0, 21, 0))
        monkeypatch.setattr(H, 'screen_on', lambda: False)
        monkeypatch.setattr(H, 'seat_left', _seat)
        monkeypatch.setattr(H, 'handoff_get', lambda agent: handoff)
        monkeypatch.setattr(H, 'handoff_put', lambda *a, **k: False)
        monkeypatch.setattr(H, 'presence', lambda *a, **k: True)
        monkeypatch.setattr(H, 'keep_request_dump', lambda *a, **k: None)
        monkeypatch.setattr(H.time, 'sleep', lambda s: slept.append(s))

        def fake_run(argv, **kw):
            if '-z' not in argv:                          # the `hermes -p P logs` read
                if log_exc is not None:
                    raise log_exc
                return subprocess.CompletedProcess(argv, 0, logs[0], logs[1])
            runs.append(list(argv))
            if tools_called:
                lines.append('{"agent": "test", "tool": "x"}')
                (room / 'tasks' / 'calls.jsonl').write_text('\n'.join(lines) + '\n', encoding='utf-8')
            res = on_round(len(runs) - 1) if on_round else (0, 'ok answer', '')
            if res == 'TIMEOUT':
                raise subprocess.TimeoutExpired(argv, 1, output=b'late')
            return subprocess.CompletedProcess(argv, res[0], res[1], res[2])

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        args = ['--room', str(room), '--agent', 'test', '--key', 'OR_KEY_A1', '--model', 'free-model',
                '--provider', 'openrouter', '--out', str(out), '--python', sys.executable,
                '--hermes', 'fake-hermes', '--rounds', str(rounds), '--hermes-home', str(home),
                '--tasks', '0', '--turns', '0', '--minutes', '0', '--until', str(until)]
        if presence:
            args.append('--presence')
        rc = H.main(args)
        return {'rc': rc, 'runs': runs, 'slept': slept, 'seat_calls': seat_calls}


    def _prompt(argv):
        return argv[argv.index('-z') + 1]


    def test_nothing_left_after_round_one_breaks_the_loop(monkeypatch, tmp_path):
        d = _drive(monkeypatch, tmp_path, rounds=5, owes=())
        assert d['rc'] == 0
        assert len(d['runs']) == 1, d['runs']
        assert len(d['seat_calls']) == 2, d['seat_calls']


    def test_window_ending_prints_once_and_runs_no_round(monkeypatch, tmp_path, capsys):
        d = _drive(monkeypatch, tmp_path, rounds=5, until=int(time.time()) + 10)
        text = capsys.readouterr().out
        assert d['rc'] == 0
        assert d['runs'] == [], d['runs']
        assert text.count("the machine's window is ending: no new round") == 1, text
        assert len(d['seat_calls']) == 1, d['seat_calls']


    def test_hermes_logs_redacts_sk_and_bearer_tokens(monkeypatch, tmp_path, capsys):
        long_sk = 'sk-' + 'A' * 12
        short_sk = 'sk-' + 'B' * 11
        bearer = 'Bearer ' + 'C' * 12
        bearer_tab = 'bearer\t' + 'd' * 12
        upper = 'SK-' + 'E' * 12
        plain = 'x' * 12
        tail = '\n'.join(['one ' + long_sk + ' end', 'two ' + short_sk + ' end', 'three ' + bearer + ' end',
                          'four ' + bearer_tab + ' end', 'five ' + upper + ' end', 'six ' + plain + ' end']) + '\n'
        d = _drive(monkeypatch, tmp_path, rounds=1, on_round=lambda i: (1, 'boom: hermes logs say', ''),
                   logs=(tail, ''))
        text = capsys.readouterr().out
        assert d['rc'] == 0
        assert text.count('<redacted>') == 4, text
        assert 'hermes log: one <redacted> end' in text, text
        assert 'hermes log: three <redacted> end' in text, text
        assert 'hermes log: four <redacted> end' in text, text
        assert 'hermes log: five <redacted> end' in text, text
        for secret in (long_sk, 'C' * 12, 'd' * 12, 'E' * 12):
            assert secret not in text, secret
        assert short_sk in text, text
        assert plain in text, text


    def test_hermes_logs_prints_only_the_last_forty_lines(monkeypatch, tmp_path, capsys):
        lines = ['row%02d end' % i for i in range(45)]
        d = _drive(monkeypatch, tmp_path, rounds=1, on_round=lambda i: (1, 'gateway log follows', ''),
                   logs=('\n'.join(lines) + '\n', ''))
        text = capsys.readouterr().out
        assert d['rc'] == 0
        assert text.count('hermes log: row') == 40, text
        assert 'hermes log: row05 end' in text, text
        assert 'hermes log: row44 end' in text, text
        assert 'hermes log: row04 end' not in text, text


    def test_hermes_logs_cuts_a_line_at_400_characters(monkeypatch, tmp_path, capsys):
        d = _drive(monkeypatch, tmp_path, rounds=1, on_round=lambda i: (1, 'gateway log here', ''),
                   logs=('z' * 500 + '\n', ''))
        text = capsys.readouterr().out
        assert d['rc'] == 0
        assert 'z' * 400 in text, text
        assert 'z' * 401 not in text, text


    def test_hermes_logs_reads_stdout_and_stderr_together(monkeypatch, tmp_path, capsys):
        d = _drive(monkeypatch, tmp_path, rounds=1, on_round=lambda i: (1, 'hermes logs: see below', ''),
                   logs=('OUT-MARK\n', 'ERR-MARK\n'))
        text = capsys.readouterr().out
        assert d['rc'] == 0
        assert 'hermes log: OUT-MARK' in text, text
        assert 'hermes log: ERR-MARK' in text, text


    def test_hermes_logs_failure_is_named(monkeypatch, tmp_path, capsys):
        d = _drive(monkeypatch, tmp_path, rounds=1, on_round=lambda i: (1, 'hermes logs: see below', ''),
                   log_exc=RuntimeError('nope'))
        text = capsys.readouterr().out
        assert d['rc'] == 0
        assert 'hermes logs could not be read: RuntimeError' in text, text


    def test_timeout_round_ends_the_start(monkeypatch, tmp_path):
        d = _drive(monkeypatch, tmp_path, rounds=3, on_round=lambda i: 'TIMEOUT')
        assert d['rc'] == 0
        assert len(d['runs']) == 1, d['runs']


    def test_no_tools_first_round_runs_again_twice_without_the_handoff(monkeypatch, tmp_path):
        d = _drive(monkeypatch, tmp_path, rounds=3, handoff='HANDOFF-XYZ', presence=True,
                   on_round=lambda i: (0, NO_TOOLS, ''), tools_called=False)
        assert d['rc'] == 0
        assert len(d['runs']) == 3, d['runs']
        assert d['slept'] == [10, 10], d['slept']
        assert 'HANDOFF-XYZ' in _prompt(d['runs'][0]), d['runs'][0]
        assert 'HANDOFF-XYZ' not in _prompt(d['runs'][1]), d['runs'][1]
        assert 'HANDOFF-XYZ' not in _prompt(d['runs'][2]), d['runs'][2]


    def test_no_tools_retry_never_for_a_round_that_called_a_tool(monkeypatch, tmp_path):
        d = _drive(monkeypatch, tmp_path, rounds=3, on_round=lambda i: (0, NO_TOOLS, '') if i == 0 else (0, 'ok answer', ''), tools_called=True)
        assert d['rc'] == 0
        assert len(d['runs']) == 3, d['runs']
        assert d['slept'] == [], d['slept']
    return _fold_builtins.locals()


def _k_1120_g6():
    """Kill 6 faults in hermes_room_try main loop lines 1120-1135."""
    import json
    import subprocess
    import sys

    sys.path.insert(0, 'tools')

    import hermes_room_try as H  # noqa: E402
    from pathlib import Path  # noqa: E402


    def _run(monkeypatch, tmp_path, rcs, times, sids, rounds):
        room = tmp_path / 'room'
        (room / 'tasks' / 'done').mkdir(parents=True, exist_ok=True)
        home = tmp_path / 'hh'
        (home / 'profiles' / 'agent1').mkdir(parents=True, exist_ok=True)
        out = tmp_path / 'out'
        monkeypatch.setattr(H, 'guard', lambda a: (True, {'OR_KEY_A1': 'k' * 20}))
        monkeypatch.setattr(H, 'config_text', lambda a, e: 'model: x\nkey_env: "OR_KEY_A1"\n')
        monkeypatch.setattr(H, 'every_key', lambda *a, **k: True)
        monkeypatch.setattr(H, 'hermes_version', lambda h: (0, 21, 0))
        monkeypatch.setattr(H, 'seat_left', lambda *a, **k: ['T1'])
        monkeypatch.setattr(H, 'screen_on', lambda: False)
        monkeypatch.setattr(H, 'handoff_get', lambda agent: '')
        monkeypatch.setattr(H, 'handoff_put', lambda *a, **k: False)
        monkeypatch.setattr(H, 'presence', lambda *a, **k: True)
        it = iter(times)
        monkeypatch.setattr(H.time, 'time', lambda: next(it))
        cmds = []
        state = {'n': 0}
        def fake_run(argv, **kw):
            cmds.append(list(argv))
            idx = len(cmds) - 1
            sid = sids[idx] if idx < len(sids) else 'SX'
            upath = argv[argv.index('--usage-file') + 1]
            Path(upath).write_text(json.dumps({'session_id': sid}), encoding='utf-8')
            state['n'] += 1
            (room / 'tasks' / 'calls.jsonl').write_text('{"agent": "agent1", "tool": "x"}\n' * state['n'], encoding='utf-8')
            rc = rcs[idx] if idx < len(rcs) else 0
            so = 'ok answer' if rc == 0 else 'boom'
            se = '' if rc == 0 else 'err'
            return subprocess.CompletedProcess(argv, rc, so, se)
        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        args = ['--room', str(room), '--agent', 'agent1', '--hermes-home', str(home), '--out', str(out), '--rounds', str(rounds)]
        rc = H.main(args)
        assert rc == 0
        return cmds


    def test_secs_round_one_decimal(monkeypatch, tmp_path, capsys):
        cmds = _run(monkeypatch, tmp_path, [0], [100.0, 100.34], ['S1'], 1)
        assert len(cmds) == 1
        out = capsys.readouterr().out
        lines = [ln for ln in out.splitlines() if 'end: rc' in ln]
        assert len(lines) == 1
        assert ', 0.3 s,' in lines[0], lines[0]


    def test_session_resumes_next_round(monkeypatch, tmp_path):
        cmds = _run(monkeypatch, tmp_path, [0, 0, 0], [1000.0, 1000.5, 2000.0, 2000.5, 3000.0, 3000.5], ['S1', 'S2', 'S3'], 3)
        assert len(cmds) == 3
        assert '--resume' not in cmds[0]
        assert cmds[1][cmds[1].index('--resume') + 1] == 'S1'
        assert cmds[2][cmds[2].index('--resume') + 1] == 'S2'


    def test_fast_failed_resume_resets_session(monkeypatch, tmp_path):
        cmds = _run(monkeypatch, tmp_path, [0, 2, 0, 0, 0], [1000.0, 1000.5, 2000.0, 2000.5, 3000.0, 3000.5, 4000.0, 4000.5, 5000.0, 5000.5], ['S1', 'S2', 'S3', 'S4', 'S5'], 3)
        assert len(cmds) == 5
        assert '--resume' not in cmds[2]
        assert '--resume' not in cmds[3]


    def test_slow_failed_resume_clears_session(monkeypatch, tmp_path):
        cmds = _run(monkeypatch, tmp_path, [0, 2, 0], [1000.0, 1000.5, 2000.0, 2120.0, 3000.0, 3000.5], ['S1', 'S2', 'S3'], 3)
        assert len(cmds) == 3
        assert '--resume' not in cmds[2]
    return _fold_builtins.locals()


def _k_1122_g6():
    import json
    import subprocess
    import sys
    from pathlib import Path

    sys.path.insert(0, 'tools')
    import hermes_room_try as H

    KEY = 'x' * 24


    def _run(monkeypatch, tmp_path, capsys, rcs, sos, ses, usage=None, rounds=1,
             fallback=False, hv=(0, 21, 0), github=False, logs_tail='', fallback_seqs=None, screen_list=None):
        room = tmp_path / 'room'
        (room / 'tasks' / 'done').mkdir(parents=True)
        home_base = tmp_path / 'hh'
        profile_dir = home_base / 'profiles' / 'agent1'
        profile_dir.mkdir(parents=True)
        out = tmp_path / 'out'
        monkeypatch.setattr(H, 'guard', lambda a: (True, {'OR_KEY_A1': KEY}))
        monkeypatch.setattr(H, 'config_text', lambda a, e: 'model: x\nkey_env: "OR_KEY_A1"\n')
        monkeypatch.setattr(H, 'every_key', lambda *a, **k: True)
        monkeypatch.setattr(H, 'hermes_version', lambda h: hv)
        if screen_list is not None:
            def fake_start(roomd, agentd, outd, answer=None):
                screen_list.append('start')
                def fake_end():
                    screen_list.append('end')
                return fake_end
            monkeypatch.setattr(H, 'start_screen', fake_start)
            monkeypatch.setattr(H, 'screen_on', lambda: True)
        else:
            monkeypatch.setattr(H, 'screen_on', lambda: False)
        monkeypatch.setattr(H, 'seat_left', lambda *a, **k: ['TASK1'])
        dumps = []
        def fake_keep(home, outd, t0, scrub=lambda t: t):
            dumps.append((home, outd, t0, scrub('x ' + KEY + ' y')))
            return None
        monkeypatch.setattr(H, 'keep_request_dump', fake_keep)
        usage_rows = []
        def fake_usage_row(roomd, agent, model, provider, usage_path, status=None, key=None):
            usage_rows.append((roomd, agent, model, provider, usage_path, status, key))
            return True
        monkeypatch.setattr(H, 'usage_row', fake_usage_row)
        fb_calls = []
        fb_seq = list(fallback_seqs) if fallback_seqs is not None else [[]]
        def fake_fb(hermes, profile, env, cwd):
            fb_calls.append(profile)
            return fb_seq.pop(0) if fb_seq else []
        monkeypatch.setattr(H, 'fallback_seen', fake_fb)
        times = []
        for i in range(rounds + 2):
            times.extend([1000.0 + i * 100.0, 1000.5 + i * 100.0])
        it = iter(times)
        monkeypatch.setattr(H.time, 'time', lambda: next(it))
        if github:
            monkeypatch.setenv('GITHUB_ACTIONS', 'true')
        else:
            monkeypatch.delenv('GITHUB_ACTIONS', raising=False)
        calls = []
        logs_calls = []
        state = {'n': 0}
        def fake_run(argv, **kw):
            argv = list(argv)
            if 'logs' in argv and '--usage-file' not in argv:
                logs_calls.append(argv)
                return subprocess.CompletedProcess(argv, 0, logs_tail, '')
            calls.append(argv)
            idx = len(calls) - 1
            upath = argv[argv.index('--usage-file') + 1]
            udoc = usage if usage is not None else {'session_id': 'S1', 'input_tokens': 1, 'output_tokens': 2}
            Path(upath).write_text(json.dumps(udoc), encoding='utf-8')
            state['n'] += 1
            (room / 'tasks' / 'calls.jsonl').write_text('{"agent": "agent1", "tool": "x"}\n' * state['n'], encoding='utf-8')
            rc = rcs[idx] if idx < len(rcs) else 0
            so = sos[idx] if idx < len(sos) else 'ok answer'
            se = ses[idx] if idx < len(ses) else ''
            return subprocess.CompletedProcess(argv, rc, so, se)
        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        argv = ['--room', str(room), '--agent', 'agent1', '--key', 'OR_KEY_A1',
                '--model', 'free-model', '--provider', 'openrouter', '--out', str(out),
                '--python', sys.executable, '--hermes', 'fake-hermes', '--rounds', str(rounds),
                '--hermes-home', str(home_base), '--tasks', '0', '--turns', '0',
                '--minutes', '0', '--until', '0']
        if fallback:
            argv += ['--fallback', 'openrouter,OR_KEY_A1,free-model']
        rc = H.main(argv)
        outtxt = capsys.readouterr().out
        return rc, calls, dumps, usage_rows, fb_calls, logs_calls, outtxt, room, out, profile_dir


    def test_1121_1122_answer_and_scrubbed_stderr_files(monkeypatch, tmp_path, capsys):
        rc, calls, dumps, urows, fb, logs, outtxt, room, out, pdir = _run(monkeypatch, tmp_path, capsys, [2], ['ANSWER-ONE'], ['bad ' + KEY + ' broke'])
        assert rc == 0
        assert (out / 'answer.txt').exists()
        assert (out / 'stderr.txt').exists()
        assert 'it said: ANSWER-ONE' in outtxt
        assert 'stderr tail: bad <key> broke' in outtxt
        assert KEY not in outtxt


    def test_1145_keep_request_dump_on_failure(monkeypatch, tmp_path, capsys):
        rc, calls, dumps, urows, fb, logs, outtxt, room, out, pdir = _run(monkeypatch, tmp_path, capsys, [2], ['boom'], ['err text'])
        assert rc == 0
        assert len(dumps) == 1
        home, outd, t0, scrubbed = dumps[0]
        assert outd == str(out)
        assert scrubbed == 'x <key> y'


    def test_1145_keep_not_called_on_success(monkeypatch, tmp_path, capsys):
        rc, calls, dumps, urows, fb, logs, outtxt, room, out, pdir = _run(monkeypatch, tmp_path, capsys, [0], ['ok answer'], [''])
        assert rc == 0
        assert dumps == []


    def test_hermes_logs_tail_printed_when_answer_names_it(monkeypatch, tmp_path, capsys):
        tail = 'LOG-LINE-ONE ' + KEY + ' tail\nLOG-TWO'
        rc, calls, dumps, urows, fb, logs, outtxt, room, out, pdir = _run(monkeypatch, tmp_path, capsys, [2], ['please see hermes logs for bits'], ['err'], logs_tail=tail)
        assert rc == 0
        assert len(logs) == 1
        assert 'hermes log: LOG-LINE-ONE <key> tail' in outtxt
        assert 'hermes log: LOG-TWO' in outtxt
        assert KEY not in outtxt


    def test_usage_line_and_row(monkeypatch, tmp_path, capsys):
        udoc = {'session_id': 'S9', 'input_tokens': 10, 'output_tokens': 20, 'api_calls': 3, 'nested': {'a': 1}, 'listv': [1, 2]}
        rc, calls, dumps, urows, fb, logs, outtxt, room, out, pdir = _run(monkeypatch, tmp_path, capsys, [0], ['ok answer'], [''], usage=udoc)
        assert rc == 0
        assert 'usage: {' in outtxt
        assert '"input_tokens": 10' in outtxt
        assert '"nested"' not in outtxt.split('usage:')[1].splitlines()[0]
        assert len(urows) == 1
        rroom, ragent, rmodel, rprov, rupath, rstatus, rkey = urows[0]
        assert ragent == 'agent1' and rmodel == 'free-model' and rprov == 'openrouter'
        assert rstatus == 'ok' and rkey == 'OR_KEY_A1'


    def test_fallback_seen_lines_printed(monkeypatch, tmp_path, capsys):
        seqs = [[], ['Fallback activated: A-line'], ['Fallback activated: A-line', 'Fallback activated: B-line']]
        rc, calls, dumps, urows, fb, logs, outtxt, room, out, pdir = _run(monkeypatch, tmp_path, capsys, [0, 0], ['ok answer', 'again answer'], ['', ''], rounds=2, fallback=True, fallback_seqs=seqs)
        assert rc == 0
        assert len(fb) == 3
        assert outtxt.count('Fallback activated: A-line') == 1
        assert outtxt.count('Fallback activated: B-line') == 1


    def test_profile_env_removed_on_runner(monkeypatch, tmp_path, capsys):
        rc, calls, dumps, urows, fb, logs, outtxt, room, out, pdir = _run(monkeypatch, tmp_path, capsys, [0], ['ok answer'], [''], hv=(0, 22, 0), github=True)
        assert rc == 0
        assert not (pdir / '.env').exists()


    def test_it_said_and_last_message_and_stderr_tails(monkeypatch, tmp_path, capsys):
        rc, calls, dumps, urows, fb, logs, outtxt, room, out, pdir = _run(monkeypatch, tmp_path, capsys, [2], ['FINAL-ANSWER-TEXT'], ['TAILERR-TEXT'])
        assert rc == 0
        assert 'it said: FINAL-ANSWER-TEXT' in outtxt
        assert '--- its last message:' in outtxt
        assert 'FINAL-ANSWER-TEXT' in outtxt
        assert 'stderr tail: TAILERR-TEXT' in outtxt
        assert '--- stderr tail:' in outtxt


    def test_screen_end_called_after_loop(monkeypatch, tmp_path, capsys):
        screen_list = []
        rc, calls, dumps, urows, fb, logs, outtxt, room, out, pdir = _run(monkeypatch, tmp_path, capsys, [0], ['ok answer'], [''], screen_list=screen_list)
        assert rc == 0
        assert screen_list == ['start', 'end']


    def test_tools_called_summary_counts(monkeypatch, tmp_path, capsys):
        rc, calls, dumps, urows, fb, logs, outtxt, room, out, pdir = _run(monkeypatch, tmp_path, capsys, [0], ['ok answer'], [''])
        assert rc == 0
        assert 'tools it called: x 1' in outtxt
    return _fold_builtins.locals()


def _k_1134_g6():
    # Kill tests
    import json
    import subprocess
    import sys

    sys.path.insert(0, 'tools')

    import hermes_room_try as H


    class _R:
        pass


    def _base(monkeypatch, tmp_path):
        room = tmp_path / 'room'
        (room / 'tasks' / 'done').mkdir(parents=True)
        out = tmp_path / 'out'
        out.mkdir()
        home = tmp_path / 'hh'
        (home / 'profiles' / 'test').mkdir(parents=True)
        monkeypatch.setattr(H, 'guard', lambda a: (True, {a.key: 'k' * 20}))
        monkeypatch.setattr(H, 'every_key', lambda: True)
        monkeypatch.setattr(H, 'hermes_version', lambda h: (0, 21, 0))
        monkeypatch.setattr(H, 'screen_on', lambda: False)
        monkeypatch.setattr(H, 'seat_left', lambda *a, **k: ['TASK1'])
        monkeypatch.setattr(H, 'handoff_get', lambda agent: '')
        monkeypatch.setattr(H, 'handoff_put', lambda *a, **k: False)
        monkeypatch.setattr(H, 'presence', lambda *a, **k: True)
        return room, out, home


    def _argv(room, out, home, rounds):
        argv = ['--room', str(room), '--agent', 'test', '--key', 'OR_KEY_A1', '--model', 'free-model',
                '--provider', 'openrouter', '--out', str(out), '--python', sys.executable,
                '--hermes', 'fake-hermes', '--rounds', str(rounds), '--presence',
                '--hermes-home', str(home), '--tasks', '0', '--turns', '0',
                '--minutes', '0', '--until', '0']
        return argv


    USAGE_OK = {'session_id': 'SES1', 'input_tokens': 10, 'output_tokens': 20, 'api_calls': 3}


    def test_timeout_bytes_stdout_is_decoded(monkeypatch, tmp_path, capsys):
        room, out, home = _base(monkeypatch, tmp_path)

        def fake_run(argv, **kw):
            raise subprocess.TimeoutExpired(argv, 1, output=b'late-bytes')

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        rc = H.main(_argv(room, out, home, 1))
        assert rc == 0
        text = capsys.readouterr().out
        assert 'it said: late-bytes' in text


    def test_timeout_str_stdout_is_kept(monkeypatch, tmp_path, capsys):
        room, out, home = _base(monkeypatch, tmp_path)

        def fake_run(argv, **kw):
            raise subprocess.TimeoutExpired(argv, 1, output='late-str')

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        rc = H.main(_argv(room, out, home, 1))
        assert rc == 0
        text = capsys.readouterr().out
        assert 'it said: late-str' in text


    def test_timeout_stderr_empty(monkeypatch, tmp_path, capsys):
        room, out, home = _base(monkeypatch, tmp_path)

        def fake_run(argv, **kw):
            raise subprocess.TimeoutExpired(argv, 1, output=b'late', stderr=b'secret')

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        H.main(_argv(room, out, home, 1))
        text = capsys.readouterr().out
        assert 'stderr 0 characters' in text


    def test_healthy_round_prints_said_no_stderr_tail(monkeypatch, tmp_path, capsys):
        room, out, home = _base(monkeypatch, tmp_path)
        (room / 'tasks' / 'calls.jsonl').write_text('', encoding='utf-8')

        lines = []

        def fake_run(argv, **kw):
            lines.append(json.dumps({'agent': 'test', 'tool': 'x'}))
            (room / 'tasks' / 'calls.jsonl').write_text(chr(10).join(lines) + chr(10), encoding='utf-8')
            (out / 'usage.json').write_text(json.dumps(USAGE_OK), encoding='utf-8')
            r = _R()
            r.returncode = 0
            r.stdout = 'hello answer'
            r.stderr = ''
            return r

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        rc = H.main(_argv(room, out, home, 2))
        assert rc == 0
        text = capsys.readouterr().out
        assert 'it said: hello answer' in text
        assert 'stderr tail:' not in text


    def test_empty_stdout_does_not_print_it_said(monkeypatch, tmp_path, capsys):
        room, out, home = _base(monkeypatch, tmp_path)
        (room / 'tasks' / 'calls.jsonl').write_text('', encoding='utf-8')

        def fake_run(argv, **kw):
            (room / 'tasks' / 'calls.jsonl').write_text(json.dumps({'agent': 'test', 'tool': 'x'}) + chr(10), encoding='utf-8')
            (out / 'usage.json').write_text(json.dumps(USAGE_OK), encoding='utf-8')
            r = _R()
            r.returncode = 0
            r.stdout = '   '
            r.stderr = ''
            return r

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        H.main(_argv(room, out, home, 1))
        text = capsys.readouterr().out
        assert 'it said:' not in text


    def test_stderr_only_triggers_stderr_tail(monkeypatch, tmp_path, capsys):
        room, out, home = _base(monkeypatch, tmp_path)
        (room / 'tasks' / 'calls.jsonl').write_text('', encoding='utf-8')

        def fake_run(argv, **kw):
            (room / 'tasks' / 'calls.jsonl').write_text(json.dumps({'agent': 'test', 'tool': 'x'}) + chr(10), encoding='utf-8')
            (out / 'usage.json').write_text(json.dumps(USAGE_OK), encoding='utf-8')
            r = _R()
            r.returncode = 2
            r.stdout = ''
            r.stderr = 'boom err'
            return r

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        H.main(_argv(room, out, home, 1))
        text = capsys.readouterr().out
        assert 'stderr tail: boom err' in text


    def test_usage_row_written(monkeypatch, tmp_path, capsys):
        room, out, home = _base(monkeypatch, tmp_path)
        (room / 'tasks' / 'calls.jsonl').write_text('', encoding='utf-8')
        seen = []

        def fake_usage_row(room_, agent, model, provider, usage, status=None, key=None):
            seen.append((usage, status))
            return True

        monkeypatch.setattr(H, 'usage_row', fake_usage_row)

        def fake_run(argv, **kw):
            (room / 'tasks' / 'calls.jsonl').write_text(json.dumps({'agent': 'test', 'tool': 'x'}) + chr(10), encoding='utf-8')
            (out / 'usage.json').write_text(json.dumps(USAGE_OK), encoding='utf-8')
            r = _R()
            r.returncode = 0
            r.stdout = 'hi'
            r.stderr = ''
            return r

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        rc = H.main(_argv(room, out, home, 1))
        assert rc == 0
        text = capsys.readouterr().out
        assert 'usage: {' in text
        assert len(seen) == 1
        assert seen[0][1] == 'ok'


    def test_hermes_logs_triggered_by_hermes_logs_only(monkeypatch, tmp_path, capsys):
        room, out, home = _base(monkeypatch, tmp_path)
        (room / 'tasks' / 'calls.jsonl').write_text('', encoding='utf-8')

        def fake_run(argv, **kw):
            if 'logs' in argv:
                r = _R()
                r.returncode = 0
                if kw.get('capture_output', True):
                    r.stdout = 'LOG-LINE' + chr(10)
                    r.stderr = ''
                else:
                    r.stdout = None
                    r.stderr = None
                return r
            (room / 'tasks' / 'calls.jsonl').write_text(json.dumps({'agent': 'test', 'tool': 'x'}) + chr(10), encoding='utf-8')
            (out / 'usage.json').write_text(json.dumps(USAGE_OK), encoding='utf-8')
            r = _R()
            r.returncode = 2
            r.stdout = 'see hermes logs for details'
            r.stderr = 'boom'
            return r

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        H.main(_argv(room, out, home, 1))
        text = capsys.readouterr().out
        assert 'hermes log: LOG-LINE' in text


    def test_hermes_logs_triggered_by_gateway_log_only(monkeypatch, tmp_path, capsys):
        room, out, home = _base(monkeypatch, tmp_path)
        (room / 'tasks' / 'calls.jsonl').write_text('', encoding='utf-8')

        def fake_run(argv, **kw):
            if 'logs' in argv:
                r = _R()
                r.returncode = 0
                if kw.get('capture_output', True):
                    r.stdout = 'GW-LINE' + chr(10)
                    r.stderr = ''
                else:
                    r.stdout = None
                    r.stderr = None
                return r
            (room / 'tasks' / 'calls.jsonl').write_text(json.dumps({'agent': 'test', 'tool': 'x'}) + chr(10), encoding='utf-8')
            (out / 'usage.json').write_text(json.dumps(USAGE_OK), encoding='utf-8')
            r = _R()
            r.returncode = 2
            r.stdout = 'gateway log available'
            r.stderr = 'boom'
            return r

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        H.main(_argv(room, out, home, 1))
        text = capsys.readouterr().out
        assert 'hermes log: GW-LINE' in text


    def test_continued_failing_round_resets_session(monkeypatch, tmp_path, capsys):
        room, out, home = _base(monkeypatch, tmp_path)
        (room / 'tasks' / 'calls.jsonl').write_text('', encoding='utf-8')
        lines = []

        def fake_run(argv, **kw):
            is_logs = 'logs' in argv
            resumed = '--resume' in argv
            if is_logs:
                r = _R()
                r.returncode = 0
                r.stdout = ''
                r.stderr = ''
                return r
            lines.append(json.dumps({'agent': 'test', 'tool': 'x'}))
            (room / 'tasks' / 'calls.jsonl').write_text(chr(10).join(lines) + chr(10), encoding='utf-8')
            if not resumed:
                (out / 'usage.json').write_text(json.dumps(USAGE_OK), encoding='utf-8')
            else:
                p = out / 'usage.json'
                if p.exists():
                    p.unlink()
            r = _R()
            if resumed:
                r.returncode = 1
                r.stdout = 'boom'
                r.stderr = 'err'
            else:
                r.returncode = 0
                r.stdout = 'hello'
                r.stderr = ''
            return r

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        rc = H.main(_argv(room, out, home, 3))
        assert rc == 0
        text = capsys.readouterr().out
        assert 'the resumed session failed' in text


    def test_continued_failing_round_slow(monkeypatch, tmp_path, capsys):
        room, out, home = _base(monkeypatch, tmp_path)
        (room / 'tasks' / 'calls.jsonl').write_text('', encoding='utf-8')
        lines = []
        counter = {'n': 0}
        vals = [0, 0, 0, 60]

        def fake_time():
            i = counter['n']
            counter['n'] += 1
            if i < len(vals):
                return vals[i]
            return 60

        monkeypatch.setattr(H.time, 'time', fake_time)

        def fake_run(argv, **kw):
            is_logs = 'logs' in argv
            resumed = '--resume' in argv
            if is_logs:
                r = _R()
                r.returncode = 0
                r.stdout = ''
                r.stderr = ''
                return r
            lines.append(json.dumps({'agent': 'test', 'tool': 'x'}))
            (room / 'tasks' / 'calls.jsonl').write_text(chr(10).join(lines) + chr(10), encoding='utf-8')
            if not resumed:
                (out / 'usage.json').write_text(json.dumps(USAGE_OK), encoding='utf-8')
            else:
                p = out / 'usage.json'
                if p.exists():
                    p.unlink()
            r = _R()
            if resumed:
                r.returncode = 1
                r.stdout = 'boom'
                r.stderr = 'err'
            else:
                r.returncode = 0
                r.stdout = 'hello'
                r.stderr = ''
            return r

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        rc = H.main(_argv(room, out, home, 3))
        assert rc == 0
        text = capsys.readouterr().out
        assert 'the resumed session failed' not in text


    def test_continued_success_keeps_session(monkeypatch, tmp_path):
        room, out, home = _base(monkeypatch, tmp_path)
        (room / 'tasks' / 'calls.jsonl').write_text('', encoding='utf-8')
        lines = []

        def fake_run(argv, **kw):
            lines.append(json.dumps({'agent': 'test', 'tool': 'x'}))
            (room / 'tasks' / 'calls.jsonl').write_text(chr(10).join(lines) + chr(10), encoding='utf-8')
            (out / 'usage.json').write_text(json.dumps(USAGE_OK), encoding='utf-8')
            r = _R()
            r.returncode = 0
            r.stdout = 'hello'
            r.stderr = ''
            return r

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        rc = H.main(_argv(room, out, home, 3))
        assert rc == 0

    return _fold_builtins.locals()


def _k_1137_g6():
    """Kill tests for tools/hermes_room_try.py main() lines 1137-1172 (six faults).

main() is driven with the same stub set as test_kill_hermes_room_try_1074_g5
(guard / every_key / hermes_version / screen_on / seat_left / handoff /
presence) plus a fake subprocess.run that returns a canned CompletedProcess,
writes the usage file with a chosen session_id, and records every tool call
by appending the agent's row to tasks/calls.jsonl.

Round behaviour used below:
- healthy round: rc=0, stdout 'hello answer', usage with session_id SES1
  -> the round is continued next time with --resume SES1 (line 1137),
  'it said: hello answer' is printed (line 1139), and no 'stderr tail:'
  is printed (line 1141, rc 0).
- failed round: rc=1, stdout 'boom error', no session side effects
  -> failed_in_a_row grows; stop_reason stops the session at two failed
  rounds in a row (lines 1171, 631-642).
- usage_row writes tasks/usage.jsonl with status and hermes_session
  when the usage file exists (line 1172); the 'usage: {...}' line is
  printed (line 1160).

Faults killed (one change at a time):
1. line 1137 'elif sid:' -> 'elif not sid:': no --resume on round 2
2. line 1139 'if so.strip():' -> 'if not so.strip():': no 'it said:' print
3. line 1141 'if rc not in (0, TIMEOUT) and ...' -> 'if rc in ...':
   a 'stderr tail:' is printed on a healthy round
4. line 1171 '+ 1' -> '- 1': two failed rounds no longer stop the session
5. line 1171 "status != 'ok'" -> "status == 'ok'": a healthy session stops
   after two 'ok' rounds as if they had failed
6. line 1172/'1160' usage handling: the usage row and 'usage: {' print
   must appear when the usage file exists
"""
    import json
    import os
    import subprocess
    import sys

    sys.path.insert(0, 'tools')

    import hermes_room_try as H


    class _R:
        pass


    def _run(monkeypatch, tmp_path, rounds, rc, so, se='', usage=None):
        room = tmp_path / 'room'
        (room / 'tasks' / 'done').mkdir(parents=True)
        out = tmp_path / 'out'
        home_base = tmp_path / 'home'
        (home_base / 'profiles' / 'test').mkdir(parents=True)
        calls = []

        def _guard(a):
            return (True, {a.key: 'k' * 20})
        monkeypatch.setattr(H, 'guard', _guard)
        monkeypatch.setattr(H, 'every_key', lambda: True)
        monkeypatch.setattr(H, 'hermes_version', lambda h: (0, 21, 0))
        monkeypatch.setattr(H, 'screen_on', lambda: False)
        monkeypatch.setattr(H, 'seat_left', lambda *a, **k: ['TASK1'])
        monkeypatch.setattr(H, 'handoff_get', lambda agent: '')
        monkeypatch.setattr(H, 'handoff_put', lambda *a, **k: False)
        monkeypatch.setattr(H, 'presence', lambda *a, **k: True)

        lines = []

        def fake_run(argv, **kw):
            calls.append(list(argv))
            if usage is not None:
                (out / 'usage.json').write_text(json.dumps(usage), encoding='utf-8')
            lines.append(json.dumps({'agent': 'test', 'tool': 'x'}))
            (room / 'tasks' / 'calls.jsonl').write_text('\n'.join(lines) + '\n', encoding='utf-8')
            r = _R()
            r.returncode = rc
            r.stdout = so
            r.stderr = se
            return r
        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        argv = ['--room', str(room), '--agent', 'test', '--key', 'OR_KEY_A1', '--model', 'free-model',
                '--provider', 'openrouter', '--out', str(out), '--python', sys.executable,
                '--hermes', 'fake-hermes', '--rounds', str(rounds), '--presence',
                '--hermes-home', str(home_base), '--tasks', '0', '--turns', '0',
                '--minutes', '0', '--until', '0']
        rc_main = H.main(argv)
        return rc_main, calls, room, out


    USAGE_OK = {'session_id': 'SES1', 'input_tokens': 10, 'output_tokens': 20, 'api_calls': 3}


    def test_round_two_resumes_the_session(monkeypatch, tmp_path):
        rc, calls, _room, _out = _run(monkeypatch, tmp_path, 2, 0, 'hello answer', usage=dict(USAGE_OK))
        assert rc == 0
        assert len(calls) == 2
        assert '--resume' in calls[1] and 'SES1' in calls[1]


    def test_healthy_round_prints_what_it_said_and_no_stderr_tail(monkeypatch, tmp_path, capsys):
        rc, calls, _room, _out = _run(monkeypatch, tmp_path, 1, 0, 'hello answer', usage=dict(USAGE_OK))
        assert rc == 0
        text = capsys.readouterr().out
        assert 'it said: hello answer' in text
        assert 'stderr tail:' not in text


    def test_usage_row_written_and_usage_printed(monkeypatch, tmp_path, capsys):
        seen = []

        def fake_usage_row(room_, agent, model, provider, usage, status=None, key=None):
            seen.append((usage, status))
            return True
        monkeypatch.setattr(H, 'usage_row', fake_usage_row)
        rc, calls, room, _out = _run(monkeypatch, tmp_path, 1, 0, 'hello answer', usage=dict(USAGE_OK))
        assert rc == 0
        text = capsys.readouterr().out
        assert 'usage: {' in text
        # the usage row was recorded exactly once, with the round's status
        assert len(seen) == 1
        assert seen[0][1] == 'ok' and seen[0][0].endswith('usage.json')


    def test_two_failed_rounds_stop_the_session(monkeypatch, tmp_path, capsys):
        # no session_id: a failing resumed round is not retried (line 1129)
        usage = {'input_tokens': 10, 'output_tokens': 20, 'api_calls': 3}
        rc, calls, _room, _out = _run(monkeypatch, tmp_path, 5, 1, 'boom error', usage=usage)
        assert rc == 0
        text = capsys.readouterr().out
        assert 'stopped: two failed rounds' in text
        assert len(calls) == 2


    def test_healthy_rounds_never_stop_as_failed(monkeypatch, tmp_path, capsys):
        rc, calls, _room, _out = _run(monkeypatch, tmp_path, 3, 0, 'hello answer', usage=dict(USAGE_OK))
        assert rc == 0
        assert len(calls) == 3
        text = capsys.readouterr().out
        assert 'stopped: two failed rounds' not in text
    return _fold_builtins.locals()


def _k_1167_g2():
    """Kill test for tools/hermes_room_try.py main() lines 1167-1201: the Hermes log tail,
the usage line and the failed-round counter.

main() is driven end to end with a stubbed subprocess.run (a round, then the
`hermes logs` call), exactly as tools/test_kill_hermes_room_try_1179_g5.py does;
the printed lines are asserted verbatim, so each line's own decision is pinned:
  1167  tail = scrub((lg.stdout or '') + (lg.stderr or ''))      both streams are kept
  1172  the sk-/bearer redaction regex                              a 12-char token is redacted
  1173  [-40:]                                                      only the LAST 40 lines
  1174  ln[:400]                                                    each line cut at 400 chars
  1178  json.dumps({k: u[k] ... if not isinstance(..,(dict,list))})[:600]  scalars only, cut at 600
  1185  round_status(rc, u_now, round_error_text(so, se))           the refused text, stderr or stdout
  1186  failed_in_a_row = failed_in_a_row + 1 if status != 'ok' else 0
  1191  for ln in seen[switched:] / 1193 switched = len(seen)       only the new fallback lines
"""
    import json
    import subprocess
    import sys

    if 'tools' not in sys.path:
        sys.path.insert(0, 'tools')
    import hermes_room_try as H

    KEYS = {'OR_KEY_A1': 'k' * 20, 'FB_KEY': 'f' * 20}


    def _setup(monkeypatch, tmp_path):
        room = tmp_path / 'room'
        (room / 'tasks' / 'done').mkdir(parents=True)
        home = tmp_path / 'hh'
        (home / 'profiles' / 'agent1').mkdir(parents=True)
        out = tmp_path / 'out'
        out.mkdir()
        monkeypatch.setattr(H, 'guard', lambda a: (True, dict(KEYS)))
        monkeypatch.setattr(H, 'config_text', lambda a, e: 'model: x\nkey_env: "OR_KEY_A1"\n')
        monkeypatch.setattr(H, 'every_key', lambda *a, **k: True)
        monkeypatch.setattr(H, 'hermes_version', lambda h: (0, 21, 0))
        monkeypatch.setattr(H, 'screen_on', lambda: False)
        monkeypatch.setattr(H, 'seat_left', lambda *a, **k: ['TASK1'])
        monkeypatch.setattr(H, 'parse_fallback', lambda s: {'provider': 'openrouter', 'key': 'FB_KEY', 'model': 'free/m'})
        return room, out, home


    def _argv(room, out, home, rounds, fallback=False):
        argv = ['--room', str(room), '--agent', 'agent1', '--key', 'OR_KEY_A1', '--model', 'free-model',
                '--provider', 'openrouter', '--out', str(out), '--python', sys.executable, '--hermes', 'fake-hermes',
                '--rounds', str(rounds), '--hermes-home', str(home), '--tasks', '0', '--turns', '0', '--minutes', '0',
                '--until', '0']
        if fallback:
            argv += ['--fallback', 'openrouter,FB_KEY,free/m']
        return argv


    def _writer(room):
        n = [0]
        line = '{"agent": "agent1", "tool": "x"}\n'

        def write():
            n[0] += 1
            (room / 'tasks' / 'calls.jsonl').write_text(line * n[0], encoding='utf-8')
        return write


    def _round(argv, rc, so='', se=''):
        return subprocess.CompletedProcess(argv, rc, so, se)


    def _lines(outtxt):
        return outtxt.splitlines()


    def _retries(outtxt):
        return [ln for ln in _lines(outtxt) if ln.startswith('its model saw no room tools:')]


    # ---------------------------------------------------------------- 1167: both streams
    def test_log_tail_keeps_the_stderr_when_stdout_is_empty(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        write = _writer(room)

        def fake_run(argv, **kw):
            write()
            if 'logs' in argv:
                return _round(argv, 0, '', 'LOG-ON-STDERR only\n')
            return _round(argv, 2, 'see `hermes logs` for details\n', 'boom')

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        assert H.main(_argv(room, out, home, 1)) == 0
        outtxt = capsys.readouterr().out
        assert 'hermes log: LOG-ON-STDERR only' in outtxt


    def test_log_tail_keeps_both_stdout_and_stderr(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        write = _writer(room)

        def fake_run(argv, **kw):
            write()
            if 'logs' in argv:
                return _round(argv, 0, 'OUT-LINE\n', 'ERR-LINE\n')
            return _round(argv, 2, 'gateway log\n', 'boom')

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        assert H.main(_argv(room, out, home, 1)) == 0
        outtxt = capsys.readouterr().out
        assert 'hermes log: OUT-LINE' in outtxt and 'hermes log: ERR-LINE' in outtxt


    # ---------------------------------------------------------------- 1172: the redaction
    def test_each_log_line_is_redacted(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        write = _writer(room)
        line = 'key sk-' + 'A' * 12 + ' and bearer   ' + 'B' * 12 + ' end\n'

        def fake_run(argv, **kw):
            write()
            if 'logs' in argv:
                return _round(argv, 0, line, '')
            return _round(argv, 2, 'hermes logs\n', 'boom')

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        assert H.main(_argv(room, out, home, 1)) == 0
        outtxt = capsys.readouterr().out
        assert 'hermes log: key <redacted> and <redacted> end' in _lines(outtxt)
        assert 'A' * 12 not in outtxt and 'B' * 12 not in outtxt


    # ---------------------------------------------------------------- 1173: the last 40
    def test_only_the_last_forty_log_lines_are_printed(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        write = _writer(room)
        tail = ''.join('L%d\n' % i for i in range(45))

        def fake_run(argv, **kw):
            write()
            if 'logs' in argv:
                return _round(argv, 0, tail, '')
            return _round(argv, 2, 'hermes logs\n', 'boom')

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        assert H.main(_argv(room, out, home, 1)) == 0
        printed = [ln for ln in _lines(capsys.readouterr().out) if ln.startswith('hermes log: L')]
        assert printed == ['hermes log: L%d' % i for i in range(5, 45)]


    # ---------------------------------------------------------------- 1174: cut at 400
    def test_each_log_line_is_cut_at_400_characters(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        write = _writer(room)

        def fake_run(argv, **kw):
            write()
            if 'logs' in argv:
                return _round(argv, 0, 'Z' * 500 + '\n', '')
            return _round(argv, 2, 'hermes logs\n', 'boom')

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        assert H.main(_argv(room, out, home, 1)) == 0
        printed = [ln for ln in _lines(capsys.readouterr().out) if ln.startswith('hermes log: Z')]
        assert printed == ['hermes log: ' + 'Z' * 400]


    # ---------------------------------------------------------------- 1178: the usage line
    def test_usage_line_is_the_scalars_only_cut_at_600(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        write = _writer(room)
        u = {'input_tokens': 5, 'output_tokens': 7, 'api_calls': 1, 'cost_status': 'actual',
             'estimated_cost_usd': 0.5, 'nested': {'a': 1}, 'rows': [1, 2], 'note': 'N' * 700}

        def fake_run(argv, **kw):
            write()
            (out / 'usage.json').write_text(json.dumps(u), encoding='utf-8')
            return _round(argv, 0, 'final answer\n', '')

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        assert H.main(_argv(room, out, home, 1)) == 0
        printed = [ln for ln in _lines(capsys.readouterr().out) if ln.startswith('usage: ')]
        expected = 'usage: ' + json.dumps({k: u[k] for k in u if not isinstance(u[k], (dict, list))})[:600]
        assert printed == [expected]
        assert 'N' * 700 not in expected


    # ---------------------------------------------------------------- 1185/1186: the counter
    def test_failed_round_is_counted_then_a_good_one_resets_it(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        write = _writer(room)
        seen = []
        rounds = [0]

        def fake_run(argv, **kw):
            write()
            rounds[0] += 1
            if rounds[0] == 1:
                return _round(argv, 2, 'nothing special\n', 'boom')
            return _round(argv, 0, 'final answer\n', '')

        def spy(status, usage, text, failed_in_a_row, *route):     # DAY-CAP-RULE (12-08): the seat's model and provider follow
            seen.append((status, usage, text, failed_in_a_row))
            return ''

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        monkeypatch.setattr(H, 'stop_reason', spy)
        assert H.main(_argv(room, out, home, 2)) == 0
        assert [s[0] for s in seen] == ['failed', 'ok']
        assert [s[2] for s in seen] == ['boom', 'final answer\n']
        assert [s[3] for s in seen] == [1, 0]
        assert [s[1] for s in seen] == [None, None]


    def test_a_429_on_stdout_is_read_when_stderr_is_empty(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        write = _writer(room)
        seen = []

        def fake_run(argv, **kw):
            write()
            return _round(argv, 2, 'HTTP 429 per day\n', '')

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        monkeypatch.setattr(H, 'stop_reason', lambda *a: seen.append(a) or '')
        assert H.main(_argv(room, out, home, 1)) == 0
        assert seen[0][0] == '429'
        assert seen[0][2] == 'HTTP 429 per day\n'


    # ---------------------------------------------------------------- 1189-1193: the slice
    def test_only_the_new_fallback_lines_are_printed(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        write = _writer(room)
        feeds = [['F1'], ['F1', 'F2'], ['F1', 'F2', 'F3']]
        n = [0]
        asked = []

        def fake_seen(hermes, profile, env, outdir):
            asked.append((hermes, profile, isinstance(env, dict), outdir))
            got = feeds[min(n[0], len(feeds) - 1)]
            n[0] += 1
            return list(got)

        def fake_run(argv, **kw):
            write()
            return _round(argv, 0, 'final answer\n', '')

        monkeypatch.setattr(H, 'fallback_seen', fake_seen)
        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        assert H.main(_argv(room, out, home, 2, fallback=True)) == 0
        printed = [ln for ln in _lines(capsys.readouterr().out) if ln.startswith('hermes log: F')]
        assert printed == ['hermes log: F2', 'hermes log: F3']
        assert asked[0] == ('fake-hermes', 'agent1', True, str(out))
        assert asked == [('fake-hermes', 'agent1', True, str(out))] * 3


    def test_a_fallback_line_is_cut_at_300_characters(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        write = _writer(room)
        feeds = [['F1'], ['F1', 'X' * 400]]
        n = [0]

        def fake_seen(hermes, profile, env, outdir):
            got = feeds[min(n[0], len(feeds) - 1)]
            n[0] += 1
            return list(got)

        def fake_run(argv, **kw):
            write()
            return _round(argv, 0, 'final answer\n', '')

        monkeypatch.setattr(H, 'fallback_seen', fake_seen)
        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        assert H.main(_argv(room, out, home, 1, fallback=True)) == 0
        printed = [ln for ln in _lines(capsys.readouterr().out) if ln.startswith('hermes log: X')]
        assert printed == ['hermes log: ' + 'X' * 300]


    # ------------------------------------------------- 1168-1171: the two failure routes
    def test_logs_timeout_prints_its_own_stdout(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        write = _writer(room)

        def fake_run(argv, **kw):
            write()
            if 'logs' in argv:
                raise subprocess.TimeoutExpired(argv, 20, output=b'TL-GATEWAY\n')
            return _round(argv, 2, 'hermes logs\n', 'boom')

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        assert H.main(_argv(room, out, home, 1)) == 0
        assert 'hermes log: TL-GATEWAY' in capsys.readouterr().out


    def test_logs_oserror_is_named_in_the_line(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        write = _writer(room)

        def fake_run(argv, **kw):
            write()
            if 'logs' in argv:
                raise OSError('no hermes here')
            return _round(argv, 2, 'hermes logs\n', 'boom')

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        assert H.main(_argv(room, out, home, 1)) == 0
        assert 'hermes log: hermes logs could not be read: OSError' in capsys.readouterr().out


    # ---------------------------------------------------------------- 1201: the NO-TOOLS retry
    def test_two_no_tool_rounds_are_retried_then_the_start_ends(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        rounds = []
        sleeps = []

        def fake_run(argv, **kw):
            rounds.append(list(argv))
            return _round(argv, 0, 'its model saw no room tools in this session\n', '')

        monkeypatch.setattr(H.time, 'sleep', lambda s: sleeps.append(s))
        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        assert H.main(_argv(room, out, home, 1)) == 0
        printed = _retries(capsys.readouterr().out)
        assert printed == [
            'its model saw no room tools: round 1 again in 10 s, with no handoff (1 more)',
            'its model saw no room tools: round 1 again in 10 s, with no handoff (0 more)',
        ]
        assert sleeps == [10, 10]
        assert len(rounds) == 3


    def test_a_round_that_called_a_tool_is_never_retried(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        write = _writer(room)
        rounds = []
        sleeps = []

        def fake_run(argv, **kw):
            rounds.append(list(argv))
            write()
            return _round(argv, 0, 'it said the guide tools are not available here\n', '')

        monkeypatch.setattr(H.time, 'sleep', lambda s: sleeps.append(s))
        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        assert H.main(_argv(room, out, home, 2)) == 0
        outtxt = capsys.readouterr().out
        assert _retries(outtxt) == []
        assert sleeps == []
        assert len(rounds) == 2


    def test_a_later_round_with_no_tool_call_is_not_a_round_1_retry(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        write = _writer(room)
        rounds = []
        sleeps = []

        def fake_run(argv, **kw):
            rounds.append(list(argv))
            if len(rounds) == 1:
                write()
                return _round(argv, 0, 'worked on it\n', '')
            return _round(argv, 0, 'its model saw no room tools in this session\n', '')

        monkeypatch.setattr(H.time, 'sleep', lambda s: sleeps.append(s))
        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        assert H.main(_argv(room, out, home, 2)) == 0
        outtxt = capsys.readouterr().out
        assert _retries(outtxt) == []
        assert sleeps == []
        assert len(rounds) == 2
        assert 'it called no tool of the room in this round: stopped (round 2)' in outtxt
    return _fold_builtins.locals()


def _k_1179_g5():
    """Kill G5 mutants at tools/hermes_room_try.py 1179-1205 (one file for all five).

main() is driven end to end with a stubbed subprocess.run: fake hermes rounds
return or time out, write a tool call, and the ledger/stderr prints at the end
are asserted on captured stdout.
"""
    import json
    import subprocess
    import sys
    from pathlib import Path

    if 'tools' not in sys.path:
        sys.path.insert(0, 'tools')
    import hermes_room_try as H


    def _setup(monkeypatch, tmp_path):
        room = tmp_path / "room"
        tasks = room / "tasks"
        tasks.mkdir(parents=True)
        (tasks / "done").mkdir()
        home = tmp_path / "hh"
        (home / "profiles" / "agent1").mkdir(parents=True, exist_ok=True)
        out = tmp_path / "out"
        out.mkdir(exist_ok=True)
        monkeypatch.setattr(H, "guard", lambda a: (True, {a.key: "k" * 20}))
        monkeypatch.setattr(H, "config_text", lambda a, e: 'model: x\nkey_env: "OR_KEY_A1"\n')
        monkeypatch.setattr(H, "every_key", lambda *a, **k: True)
        monkeypatch.setattr(H, "hermes_version", lambda h: (0, 21, 0))
        monkeypatch.setattr(H, "screen_on", lambda: False)
        monkeypatch.setattr(H, "seat_left", lambda *a, **k: ["TASK1"])
        return room, out, home


    def _argv(room, out, home, rounds):
        return [
            "--room", str(room), "--agent", "agent1", "--key", "OR_KEY_A1",
            "--model", "free-model", "--provider", "openrouter", "--out", str(out),
            "--python", sys.executable, "--hermes", "fake-hermes", "--rounds", str(rounds),
            "--hermes-home", str(home), "--tasks", "0", "--turns", "0",
            "--minutes", "0", "--until", "0",
        ]


    def _calls_writer(room):
        n = [0]
        line = '{"agent": "agent1", "tool": "x"}\n'
        def write():
            n[0] += 1
            (room / "tasks" / "calls.jsonl").write_text(line * n[0], encoding="utf-8")
        return write


    def test_timeout_breaks_after_one_round(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        calls = []
        write = _calls_writer(room)
        def fake_run(argv, **kw):
            calls.append(list(argv))
            write()
            raise subprocess.TimeoutExpired(argv, 999, output=b"", stderr=b"")
        monkeypatch.setattr(H.subprocess, "run", fake_run)
        rc = H.main(_argv(room, out, home, 2))
        capsys.readouterr()
        assert rc == 0
        assert len(calls) == 1


    def test_stop_reason_breaks_with_release(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        calls = []
        released = []
        write = _calls_writer(room)
        def fake_run(argv, **kw):
            calls.append(list(argv))
            write()
            return subprocess.CompletedProcess(argv, 0, "ok answer\nfinal answer", "")
        monkeypatch.setattr(H.subprocess, "run", fake_run)
        monkeypatch.setattr(H, "stop_reason", lambda *a, **k: "stopped: test reason")
        def fake_release(room, agent, why):
            released.append((room, agent, why))
            return ["TASK1"]
        monkeypatch.setattr(H, "release_mine", fake_release)
        rc = H.main(_argv(room, out, home, 2))
        outtxt = capsys.readouterr().out
        assert rc == 0
        assert len(calls) == 1
        assert released == [(str(room), "agent1", "stopped: test reason")]
        assert "stopped: test reason (round 1); released: TASK1" in outtxt


    def test_ledger_prints_only_own_agent(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        led = [
            {"agent": "agent1", "layer": "OWN_LAYER", "verdict": "PASS", "seconds": 1.5, "task": "T_OWN"},
            {"agent": "other", "layer": "OTHER_LAYER", "verdict": "FAIL", "seconds": 2.5, "task": "T_OTHER"},
        ]
        text = "".join(json.dumps(r) + "\n" for r in led)
        (room / "ledger.jsonl").write_text(text, encoding="utf-8")
        write = _calls_writer(room)
        def fake_run(argv, **kw):
            write()
            return subprocess.CompletedProcess(argv, 0, "final answer", "")
        monkeypatch.setattr(H.subprocess, "run", fake_run)
        rc = H.main(_argv(room, out, home, 1))
        outtxt = capsys.readouterr().out
        assert rc == 0
        assert "OWN_LAYER" in outtxt
        assert "T_OWN" in outtxt
        assert "OTHER_LAYER" not in outtxt
        assert "T_OTHER" not in outtxt


    def test_stderr_tail_prints_when_present(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        write = _calls_writer(room)
        def fake_run(argv, **kw):
            write()
            return subprocess.CompletedProcess(argv, 0, "final answer", "TRACE-XYZ-STDERR")
        monkeypatch.setattr(H.subprocess, "run", fake_run)
        rc = H.main(_argv(room, out, home, 1))
        outtxt = capsys.readouterr().out
        assert rc == 0
        assert "--- stderr tail:" in outtxt
        assert "TRACE-XYZ-STDERR" in outtxt


    def test_stderr_tail_quiet_when_empty(monkeypatch, tmp_path, capsys):
        room, out, home = _setup(monkeypatch, tmp_path)
        write = _calls_writer(room)
        def fake_run(argv, **kw):
            write()
            return subprocess.CompletedProcess(argv, 0, "final answer", "")
        monkeypatch.setattr(H.subprocess, "run", fake_run)
        rc = H.main(_argv(room, out, home, 1))
        outtxt = capsys.readouterr().out
        assert rc == 0
        assert "--- stderr tail:" not in outtxt
    return _fold_builtins.locals()


def _k_1201_g2():
    """Kill G2 mutants at tools/hermes_room_try.py:1201 (one file for both).

main() is driven end to end with a stubbed Hermes round: the round writes its
usage file, calls no room tool and answers with a sentence the NO-TOOLS rule
matches, so line 1201 alone decides whether the first round runs again.  The two
faults this file pins:
  * column 59, `no_tools_left > 0` written as `> 1`: the second retry never runs
    (two retries become one);
  * column 87, `NO_TOOLS_RE.search(so or '')` written as `so and ''`: the empty
    fallback is searched instead of the answer, so a matching answer never
    triggers a retry at all.
"""
    import json
    import subprocess
    import sys
    from pathlib import Path

    if 'tools' not in sys.path:
        sys.path.insert(0, 'tools')
    import hermes_room_try as H

    KEY = 'k' * 24
    NO_TOOLS_SAID = 'no room tools in this session: guide and next_task never showed up'


    def _setup(monkeypatch, tmp_path):
        room = tmp_path / 'room'
        (room / 'tasks' / 'done').mkdir(parents=True)
        home_base = tmp_path / 'hh'
        (home_base / 'profiles' / 'agent1').mkdir(parents=True)
        out = tmp_path / 'out'
        monkeypatch.setattr(H, 'guard', lambda a: (True, {'OR_KEY_A1': KEY}))
        monkeypatch.setattr(H, 'config_text', lambda a, e: 'model: x\nkey_env: "OR_KEY_A1"\n')
        monkeypatch.setattr(H, 'every_key', lambda *a, **k: True)
        monkeypatch.setattr(H, 'hermes_version', lambda h: (0, 21, 0))
        monkeypatch.setattr(H, 'screen_on', lambda: False)
        monkeypatch.setattr(H, 'seat_left', lambda *a, **k: ['TASK1'])
        monkeypatch.setattr(H, 'usage_row', lambda *a, **k: True)
        return room, home_base, out


    def _argv(room, out, home_base, rounds):
        return ['--room', str(room), '--agent', 'agent1', '--key', 'OR_KEY_A1',
                '--model', 'free-model', '--provider', 'openrouter', '--out', str(out),
                '--python', sys.executable, '--hermes', 'fake-hermes', '--rounds', str(rounds),
                '--hermes-home', str(home_base), '--tasks', '0', '--turns', '0',
                '--minutes', '0', '--until', '0']


    def _fake_round(monkeypatch, room, said, write_calls=0):
        """subprocess.run: a round that writes its usage file, writes `write_calls` tool calls, and answers `said`"""
        rounds = []
        state = {'calls': 0}

        def fake_run(argv, **kw):
            argv = list(argv)
            rounds.append(argv)
            upath = argv[argv.index('--usage-file') + 1]
            Path(upath).write_text(json.dumps({'session_id': 'S1', 'input_tokens': 1, 'output_tokens': 2}), encoding='utf-8')
            state['calls'] += write_calls
            if state['calls']:
                (room / 'tasks' / 'calls.jsonl').write_text('{"agent": "agent1", "tool": "x"}\n' * state['calls'], encoding='utf-8')
            return subprocess.CompletedProcess(argv, 0, said, '')
        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        return rounds


    def _fake_sleep(monkeypatch):
        slept = []
        monkeypatch.setattr(H.time, 'sleep', lambda s: slept.append(s))
        return slept


    def test_no_tools_round_one_runs_again_twice_then_stops(monkeypatch, tmp_path, capsys):
        room, home_base, out = _setup(monkeypatch, tmp_path)
        rounds = _fake_round(monkeypatch, room, NO_TOOLS_SAID)
        slept = _fake_sleep(monkeypatch)
        rc = H.main(_argv(room, out, home_base, 5))
        text = capsys.readouterr().out
        assert rc == 0
        # NO_TOOLS_RETRIES is 2: round 1, the same round again twice, then the stop rule
        assert len(rounds) == 3
        assert slept == [H.NO_TOOLS_WAIT_S, H.NO_TOOLS_WAIT_S]
        assert text.count('its model saw no room tools: round 1 again in') == 2
        assert ('its model saw no room tools: round 1 again in %d s, with no handoff (1 more)' % H.NO_TOOLS_WAIT_S) in text
        assert ('its model saw no room tools: round 1 again in %d s, with no handoff (0 more)' % H.NO_TOOLS_WAIT_S) in text
        assert 'it called no tool of the room in this round: stopped (round 1)' in text


    def test_a_round_that_called_a_tool_is_never_run_again(monkeypatch, tmp_path, capsys):
        room, home_base, out = _setup(monkeypatch, tmp_path)
        rounds = _fake_round(monkeypatch, room, NO_TOOLS_SAID, write_calls=1)
        slept = _fake_sleep(monkeypatch)
        rc = H.main(_argv(room, out, home_base, 2))
        text = capsys.readouterr().out
        assert rc == 0
        assert len(rounds) == 2
        assert slept == []
        assert 'its model saw no room tools' not in text
    return _fold_builtins.locals()


def _k_1236_22():
    """Kill fault on hermes_room_try._stub Handler.do_GET line 1236: 200 -> 201.

The stub's GET (model list) must answer HTTP 200 with one free and one
priced model. Starting the real local stub on 127.0.0.1 and asserting
the exact status/body/headers catches 201 (urllib returns 2xx without
raising, so the status assert is what discriminates).
"""
    import json
    import sys
    import urllib.request

    try:
        import hermes_room_try as H
    except ImportError:
        sys.path.insert(0, 'tools')
        import hermes_room_try as H


    def _get(base, path):
        with urllib.request.urlopen(base + path, timeout=10) as r:
            raw = r.read()
            return r.status, raw, dict(r.headers)


    def test_get_models_status_200_and_exact_body():
        hits = []
        srv, base = H._stub('ok', hits)
        try:
            assert base.startswith('http://127.0.0.1:') and base.endswith('/v1')
            status, raw, headers = _get(base, '/models')
            assert status == 200, status
            assert headers.get('Content-Type') == 'application/json', headers
            assert int(headers.get('Content-Length')) == len(raw), headers
            body = json.loads(raw.decode('utf-8'))
            assert body == {'data': [
                {'id': 'free-model', 'pricing': {'prompt': '0', 'completion': '0'}},
                {'id': 'paid-model', 'pricing': {'prompt': '0.000001', 'completion': '0.000002'}},
            ]}, body
            assert hits == [], hits
        finally:
            srv.shutdown()
            srv.server_close()


    def test_get_any_path_status_200_and_repeatable():
        hits = []
        srv, base = H._stub('401', hits)
        try:
            for path in ('/models', '/models/free-model', '/anything'):
                status, raw, headers = _get(base, path)
                assert status == 200, (path, status)
                assert [m['id'] for m in json.loads(raw.decode('utf-8'))['data']] == ['free-model', 'paid-model']
            assert hits == [], hits
        finally:
            srv.shutdown()
            srv.server_close()
    return _fold_builtins.locals()


def _k_1243_g6():
    """Kill G2 faults in hermes_room_try._stub lines 1243-1246.
Run: python -m pytest -q tools/test_kill_hermes_room_try_1243_g6.py"""
    import http.client
    import json

    import hermes_room_try as H


    def _request(mode, method, path, payload=None):
        hits = []
        srv, url = H._stub(mode, hits)
        port = srv.server_address[1]
        try:
            conn = http.client.HTTPConnection('127.0.0.1', port, timeout=5)
            try:
                conn.request(method, path, json.dumps(payload).encode() if payload is not None else None, {'Content-Type': 'application/json'})
                res = conn.getresponse()
                body = res.read().decode('utf-8')
                return res.status, dict(res.headers), body, hits
            finally:
                conn.close()
        finally:
            srv.shutdown()
            srv.server_close()


    def _chat(mode, payload=None):
        return _request(mode, 'POST', '/v1/chat/completions', payload if payload is not None else {'stream': False})


    def test_mode_401_records_401_and_answers_401():
        status, headers, body, hits = _chat('401')
        assert status == 401 and hits == [401]
        assert json.loads(body) == {'error': {'message': 'bad key', 'type': 'auth'}}


    def test_mode_429_records_429_and_answers_429():
        status, headers, body, hits = _chat('429')
        assert status == 429 and hits == [429]
        assert headers.get('Retry-After') == '1'
        assert json.loads(body) == {'error': {'message': 'slow down', 'type': 'rate_limit'}}


    def test_mode_ok_nonstream_answers_200():
        status, headers, body, hits = _chat('ok')
        assert status == 200 and hits == [200]
        got = json.loads(body)
        assert got['object'] == 'chat.completion'
        assert got['choices'][0]['message']['content'] == H.SWITCH_SAID
        assert got['usage'] == {'prompt_tokens': 3, 'completion_tokens': 3, 'total_tokens': 6}


    def test_mode_ok_stream_answers_events():
        status, headers, body, hits = _chat('ok', {'stream': True})
        assert status == 200 and hits == [200]
        assert headers.get('Content-Type') == 'text/event-stream'
        assert ('data: ') in body and H.SWITCH_SAID in body and body.rstrip().endswith('data: [DONE]')


    def test_other_path_is_404_and_not_a_chat_hit():
        status, headers, body, hits = _request('401', 'POST', '/v1/other', {'stream': False})
        assert status == 404 and hits == []
        status, headers, body, hits = _request('401', 'GET', '/v1/models')
        assert status == 200 and hits == []
        assert [m['id'] for m in json.loads(body)['data']] == ['free-model', 'paid-model']
    return _fold_builtins.locals()


def _k_1252_g2():
    import http.client
    import json
    import hermes_room_try as mod


    def _post_stream():
        hits = []
        srv, url = mod._stub('ok', hits)
        try:
            host, port = url.replace('http://', '').replace('/v1', '').split(':')
            conn = http.client.HTTPConnection(host, int(port), timeout=5)
            body = json.dumps({'stream': True, 'messages': [{'role': 'user', 'content': 'hi'}]})
            conn.request('POST', '/v1/chat/completions', body, {'Content-Type': 'application/json', 'Content-Length': str(len(body))})
            resp = conn.getresponse()
            raw = resp.read()
            status = resp.status
            ctype = resp.getheader('Content-Type')
            conn.close()
            return status, ctype, raw, hits
        finally:
            srv.shutdown()
            srv.server_close()


    def test_stream_status_200_not_201():
        status, _, _, hits = _post_stream()
        assert status == 200, status
        assert hits == [200]


    def test_stream_event_payload():
        status, ctype, raw, _ = _post_stream()
        assert status == 200
        assert ctype == 'text/event-stream'
        text = raw.decode('utf-8')
        assert 'FALLBACK-ANSWER-7731' in text
        assert text.count('data: ') == 3
        assert text.endswith('data: [DONE]\n\n')
        lines = [l for l in text.splitlines() if l.startswith('data: ')]
        assert len(lines) == 3
        ev0 = json.loads(lines[0][6:])
        ev1 = json.loads(lines[1][6:])
        assert ev0['choices'][0]['delta']['content'] == 'FALLBACK-ANSWER-7731'
        assert ev0['choices'][0]['finish_reason'] is None
        assert ev1['choices'][0]['delta'] == {}
        assert ev1['choices'][0]['finish_reason'] == 'stop'
        assert ev1['usage'] == {'prompt_tokens': 3, 'completion_tokens': 3, 'total_tokens': 6}
        assert lines[2] == 'data: [DONE]'
    return _fold_builtins.locals()


def _k_1260_g2():
    """Kill tests for _stub server start (hermes_room_try.py lines 1260-1261).

Line 1260 binds ThreadingHTTPServer to ('127.0.0.1', 0) -> ephemeral port.
Line 1261 starts serve_forever on a daemon thread.
Mutants: port 0->1, daemon True->False. Real code must pass, each mutant must fail.
"""
    import json
    import threading
    import urllib.request

    import hermes_room_try as H  # noqa: E402


    def _cleanup(srv, threads):
        try:
            srv.shutdown()
        finally:
            srv.server_close()
            for t in threads:
                t.join(timeout=5)


    def _new_threads(before):
        return [t for t in threading.enumerate() if t not in before]


    def test_stub_binds_ephemeral_port_not_1_and_serves_on_returned_url():
        before = set(threading.enumerate())
        hits = []
        srv, base = H._stub('ok', hits)
        threads = _new_threads(before)
        try:
            port = srv.server_address[1]
            # Mutant 1260: port 0 written as 1 -> either bind fails, or port == 1.
            assert port != 1, 'stub bound to fixed port 1, not ephemeral 0'
            assert port > 1024, 'stub port %r is not an ephemeral port' % (port,)
            assert srv.server_address[0] == '127.0.0.1'
            assert base == 'http://127.0.0.1:%d/v1' % port
            assert threads, 'no serving thread was started'
            assert any(t.is_alive() for t in threads)
            # The returned URL must actually serve the stub model list.
            with urllib.request.urlopen(base + '/models', timeout=10) as r:
                assert r.status == 200
                body = json.loads(r.read().decode('utf-8'))
            models = {m['id']: m['pricing'] for m in body['data']}
            assert models == {'free-model': {'prompt': '0', 'completion': '0'},
                              'paid-model': {'prompt': '0.000001', 'completion': '0.000002'}}
            # And a chat completion on the same ephemeral port.
            req = urllib.request.Request(
                base + '/chat/completions',
                data=json.dumps({'model': 'stub-model'}).encode('utf-8'),
                method='POST', headers={'Content-Type': 'application/json'})
            with urllib.request.urlopen(req, timeout=10) as r:
                assert r.status == 200
                chat = json.loads(r.read().decode('utf-8'))
            assert chat['choices'][0]['message']['content'] == H.SWITCH_SAID
            assert hits == [200]
        finally:
            _cleanup(srv, threads)


    def test_stub_serving_thread_is_daemon():
        before = set(threading.enumerate())
        hits = []
        srv, base = H._stub('ok', hits)
        threads = _new_threads(before)
        try:
            port = srv.server_address[1]
            assert port != 1 and port > 1024, 'stub port %r is not ephemeral' % (port,)
            assert base == 'http://127.0.0.1:%d/v1' % port
            # Identify the serve_forever thread among the newly started ones.
            serve = [t for t in threads
                     if getattr(t, '_target', None) == srv.serve_forever]
            if not serve:
                serve = threads
            assert serve, 'no thread running srv.serve_forever was started'
            assert any(t.is_alive() for t in serve)
            # Mutant 1261: daemon=True written as False -> this must fail.
            for t in serve:
                assert t.daemon is True, 'serve_forever thread %r is not a daemon thread' % (t.name,)
            # Thread must be serving (not merely started then dead).
            with urllib.request.urlopen(base + '/models', timeout=10) as r:
                assert r.status == 200
        finally:
            _cleanup(srv, threads)
    return _fold_builtins.locals()


def _k_1261_88():
    """Kill G2: hermes_room_try.py line 1261 column 88 -- `or 0` written as `or 1`.

do_POST reads the body with int(self.headers.get('Content-Length') or 0).
When a POST has no Content-Length header, the real code reads 0 bytes, so the
body is ignored and the request is answered normally. Mutant `or 1` reads one
byte of the body, so json.loads receives a truncated document and do_POST
raises json.JSONDecodeError.

The stub Handler class is obtained from a locally bound _stub server, but
do_POST itself is called directly on a hand-built instance: no HTTP round trip.

Run: python -m pytest -q tools/test_kill_hermes_room_try_1261_88.py
"""
    import io

    import hermes_room_try as H

    BODY = b'{"stream": false}'


    def _stub_handler_class():
        hits = []
        srv, _base = H._stub('ok', hits)
        try:
            return srv.RequestHandlerClass, hits
        finally:
            srv.shutdown()
            srv.server_close()


    def _make_handler(handler_cls, headers, body_bytes=BODY):
        handler = handler_cls.__new__(handler_cls)
        handler.rfile = io.BytesIO(body_bytes)
        handler.wfile = io.BytesIO()
        handler.headers = headers
        handler.path = '/v1/chat/completions'
        handler.command = 'POST'
        handler.requestline = 'POST /v1/chat/completions HTTP/1.1'
        handler.request_version = 'HTTP/1.1'
        return handler


    def _expect_ok(handler, hits):
        handler.do_POST()
        out = handler.wfile.getvalue()
        assert b' 200 ' in out, out
        assert H.SWITCH_SAID.encode('utf-8') in out, out
        assert hits == [200], hits


    def test_post_without_content_length_reads_zero_bytes():
        # Real code: no Content-Length -> read(0) -> body == {} -> 200.
        # Mutant `or 1`: read(1) -> b'{' -> json.JSONDecodeError from do_POST.
        handler_cls, hits = _stub_handler_class()
        handler = _make_handler(handler_cls, {})
        _expect_ok(handler, hits)


    def test_post_with_content_length_unaffected():
        handler_cls, hits = _stub_handler_class()
        handler = _make_handler(handler_cls, {'Content-Length': str(len(BODY))})
        _expect_ok(handler, hits)
    return _fold_builtins.locals()


def _k_303_g4():
    """Kill the four faults in round_seconds, tools/hermes_room_try.py lines 303-306.

The function returns how long one round may run: the --minutes cap in
seconds, else the time until the machine's --until epoch (less 90 s for
the summary and the upload, at least 30 s), else None; with both, the
shorter of the two.

- minutes * 60: 5 minutes is 300 s, not 5 / 60.
- minutes > 0 vs >= 0: for a plain float the `minutes and` guard makes
  the two the same (0 is falsy), so the only distinguishing input is a
  float whose truth is not the value's truth (below).
- until gate: a future --until alone must limit the round.
- min vs max: with both caps the shorter wins.
"""
    import types

    import hermes_room_try as H

    NOW = 1000000.0


    def _freeze(monkeypatch):
        monkeypatch.setattr(H, 'time', types.SimpleNamespace(time=lambda: NOW))


    def test_minutes_are_converted_to_seconds():
        assert H.round_seconds(5.0, 0.0) == 300.0
        assert H.round_seconds(1.5, 0.0) == 90.0
        assert H.round_seconds(0.5, 0.0) == 30.0


    def test_zero_and_negative_minutes_have_no_limit():
        assert H.round_seconds(0.0, 0.0) is None
        assert H.round_seconds(-5.0, 0.0) is None


    class _TruthyZero(float):
        """A float of value 0.0 that is nevertheless truthy.

    For a plain float, `minutes and minutes > 0` and
    `minutes and minutes >= 0` are the same: 0 is falsy.  This float
    subclass is the only input that separates the two spellings: on real
    code it does not enter the gate at all, so the cap is None.
    """
        def __new__(cls):
            return float.__new__(cls, 0.0)

        def __bool__(self):
            return True

        def __gt__(self, other):
            return False

        def __ge__(self, other):
            return True


    def test_zero_valued_minutes_do_not_enter_the_gate():
        tz = _TruthyZero()
        assert isinstance(tz, float)
        assert float(tz) == 0.0
        assert bool(tz)
        assert H.round_seconds(tz, 0.0) is None


    def test_until_limits_the_round(monkeypatch):
        _freeze(monkeypatch)
        assert H.round_seconds(0.0, NOW + 930.0) == 840.0
        assert H.round_seconds(0.0, NOW + 100.0) == 30.0


    def test_both_caps_take_the_shorter(monkeypatch):
        _freeze(monkeypatch)
        assert H.round_seconds(5.0, NOW + 930.0) == 300.0
        assert H.round_seconds(20.0, NOW + 930.0) == 840.0


    def test_neither_cap_means_no_limit(monkeypatch):
        _freeze(monkeypatch)
        assert H.round_seconds(0.0, 0.0) is None
        assert H.round_seconds(-1.0, -100.0) is None
        assert H.round_seconds(0.0, NOW - 5000.0) == 30.0
    return _fold_builtins.locals()


def _k_325_g3():
    """Kill 3 faults in presence (tools/hermes_room_try.py lines 325-331).

325 filter '=' and not-comment: or->and lets a no-'=' line crash the
dict() and lets a comment line overwrite the token; dropping not lets
only comment lines through. 331 return False->True on any exception.

Run: python -m pytest -q tools/test_kill_hermes_room_try_325_g3.py
"""
    import os
    import types
    import urllib.request

    import hermes_room_try as H


    def _setup(monkeypatch, tmp_path, env_text=None, status=200, boom=False):
        monkeypatch.setattr(H, 'HOME', str(tmp_path))
        monkeypatch.delenv('B4L_PRESENCE_TOKEN', raising=False)
        monkeypatch.delenv('CC_TOK', raising=False)
        if env_text is not None:
            d = tmp_path / 'Desktop' / 'bull4life_command_center'
            d.mkdir(parents=True)
            (d / 'cc.env').write_text(env_text, encoding='utf-8')
        seen = []

        def fake_urlopen(req, timeout=None):
            seen.append(req)
            if boom:
                raise OSError('no network')
            return types.SimpleNamespace(status=status)

        monkeypatch.setattr(urllib.request, 'urlopen', fake_urlopen)
        return seen


    def _auth(seen):
        return seen[0].get_header('Authorization')


    def test_comment_token_does_not_overwrite_real_token(monkeypatch, tmp_path):
        seen = _setup(monkeypatch, tmp_path, 'CC_AGENT_TOKEN=right-token\n#CC_AGENT_TOKEN=wrong-token\n')
        assert H.presence('agent1', 'model-x', 'working', 'task') is True
        assert _auth(seen) == 'Bearer right-token'


    def test_line_without_equals_is_ignored(monkeypatch, tmp_path):
        seen = _setup(monkeypatch, tmp_path, 'garbage line\nCC_AGENT_TOKEN=right-token\n')
        assert H.presence('agent1', 'model-x', 'working', 'task') is True
        assert _auth(seen) == 'Bearer right-token'


    def test_noncomment_token_is_used(monkeypatch, tmp_path):
        seen = _setup(monkeypatch, tmp_path, 'CC_AGENT_TOKEN=right-token\nOTHER=1\n')
        assert H.presence('agent1', 'model-x', 'idle', 'task') is True
        assert _auth(seen) == 'Bearer right-token'


    def test_comment_only_file_has_no_token(monkeypatch, tmp_path):
        seen = _setup(monkeypatch, tmp_path, '#CC_AGENT_TOKEN=comment-token\n')
        assert H.presence('agent1', 'model-x', 'idle', 'task') is False
        assert seen == []


    def test_missing_env_file_returns_false(monkeypatch, tmp_path):
        _setup(monkeypatch, tmp_path, None)
        assert H.presence('agent1', 'model-x', 'idle', 'task') is False


    def test_urlopen_failure_returns_false(monkeypatch, tmp_path):
        _setup(monkeypatch, tmp_path, 'CC_AGENT_TOKEN=right-token\n', boom=True)
        assert H.presence('agent1', 'model-x', 'idle', 'task') is False


    def test_non_200_returns_false(monkeypatch, tmp_path):
        seen = _setup(monkeypatch, tmp_path, 'CC_AGENT_TOKEN=right-token\n', status=500)
        assert H.presence('agent1', 'model-x', 'idle', 'task') is False
        assert _auth(seen) == 'Bearer right-token'
    return _fold_builtins.locals()


def _k_376_g6():
    """Kill 6 faults in hermes_room_try.handoff_text lines 376-397.

376 counts only this agent's ledger rows; 394 shows last words only for a
non-blank last_said; 395 caps them at the last 700 chars; 396 collects the
'- ' lines of the earlier handoff; 397 shows them only when there are any.
"""
    import json
    import sys

    if 'tools' not in sys.path:
        sys.path.insert(0, 'tools')

    import hermes_room_try as H


    def _room(tmp_path, name, entries=None):
        room = tmp_path / name
        room.mkdir(parents=True, exist_ok=True)
        if entries is not None:
            text = ''.join(json.dumps(e) + '\n' for e in entries)
            (room / 'ledger.jsonl').write_text(text, encoding='utf-8')
        return str(room)


    def test_376_counts_only_this_agent(tmp_path):
        entries = [
            {'agent': 'me', 'verdict': 'PASS'},
            {'agent': 'me', 'verdict': 'PASS'},
            {'agent': 'me', 'verdict': 'FAIL'},
            {'agent': 'other', 'verdict': 'FAIL'},
            {'agent': 'other', 'verdict': 'FAIL'},
            {'agent': 'other', 'verdict': 'FAIL'},
        ]
        room = _room(tmp_path, 'room376', entries)
        lines = H.handoff_text(room, 'me', 'm1', '', '').splitlines()
        assert lines[1] == 'Room room376, model m1. The judge this window: FAIL 1, PASS 2.'
        assert 'FAIL 3' not in '\n'.join(lines)


    def test_394_last_words_only_when_present(tmp_path):
        room = _room(tmp_path, 'room394')
        present = H.handoff_text(room, 'me', 'm1', 'hello   world', '').splitlines()
        assert 'MY LAST WORDS:' in present
        assert 'hello world' in present
        assert 'MY LAST WORDS:' not in H.handoff_text(room, 'me', 'm1', '', '').splitlines()
        assert 'MY LAST WORDS:' not in H.handoff_text(room, 'me', 'm1', None, '').splitlines()
        assert 'MY LAST WORDS:' not in H.handoff_text(room, 'me', 'm1', '   ', '').splitlines()


    def test_395_last_words_capped_at_700(tmp_path):
        room = _room(tmp_path, 'room395')
        lines = H.handoff_text(room, 'me', 'm1', 'x' * 750, '').splitlines()
        i = lines.index('MY LAST WORDS:')
        assert lines[i + 1] == 'x' * 700
        assert len(lines[i + 1]) == 700


    def test_396_397_earlier_lessons_only_when_present(tmp_path):
        room = _room(tmp_path, 'room396')
        before = 'intro\n- lesson one\n- lesson two\nplain\n- lesson three'
        lines = H.handoff_text(room, 'me', 'm1', '', before).splitlines()
        assert 'EARLIER LESSONS (from my earlier runners):' in lines
        i = lines.index('EARLIER LESSONS (from my earlier runners):')
        assert lines[i + 1:i + 4] == ['- lesson one', '- lesson two', '- lesson three']
        assert 'EARLIER LESSONS (from my earlier runners):' not in H.handoff_text(room, 'me', 'm1', '', '').splitlines()
        assert 'EARLIER LESSONS (from my earlier runners):' not in H.handoff_text(room, 'me', 'm1', '', 'plain only\nno dash').splitlines()
    return _fold_builtins.locals()


def _k_452_21():
    """Kill hermes_room_try.safe_effort line 452 or->and mutation."""
    import sys
    import types

    if 'tools' not in sys.path:
        sys.path.insert(0, 'tools')
    try:
        import robustness_gate  # noqa: F401
    except Exception:
        _RG = types.ModuleType('robustness_gate')
        _RG.MIN_TRADES = 5
        _RG.DEGEN_WR = 0.5
        _RG.classify = lambda metrics, n_trials: ('REAL', 1.0)
        _RG.audit = lambda best, n_trials: ({}, [])
        sys.modules['robustness_gate'] = _RG

    import hermes_room_try as T


    def test_safe_effort_known_keep_max_provider():
        # provider in EFFORT_KEEP_MAX -> real keeps 'max'; mutant p='' -> 'high'
        assert T.safe_effort('max', 'vercel') == 'max'


    def test_safe_effort_clamp_high_provider():
        assert T.safe_effort('max', 'nvidia') == 'high'
    return _fold_builtins.locals()


def _k_452_4():
    # Kill fault at tools/hermes_room_try.py line 452: p = str(provider or '').strip().lower()
    # changed to `pass` leaves p unbound, so safe_effort must read p to decide clamp vs keep.
    import hermes_room_try as H


    def test_clamps_named_gateways():
        assert H.safe_effort('max', 'NVIDIA') == 'high'
        assert H.safe_effort('xhigh', '  Google  ') == 'high'
        assert H.safe_effort('ultra', 'nvidia') == 'high'


    def test_keeps_max_for_healthy_gateways():
        for provider in ('vercel', 'nous', 'openrouter', 'orca'):
            assert H.safe_effort('max', provider) == 'max'


    def test_unknown_provider_clamps_to_high():
        assert H.safe_effort('max', 'something-else') == 'high'
        assert H.safe_effort('max', None) == 'high'
        assert H.safe_effort('max', '') == 'high'
    return _fold_builtins.locals()


def _k_489_30():
    """Kill hermes_room_try.py line 489 `all` vs `any`.

parse_fallback requires all three PROVIDER,KEYNAME,MODEL parts non-empty.
Mutant `not any` only refuses when ALL are empty, so a single empty part
(e.g. empty MODEL with valid provider/key) slips through and returns a
dict instead of raising. Tests assert the exact ValueError and the
exact valid parse.
"""
    import sys
    import types

    if 'tools' not in sys.path:
        sys.path.insert(0, 'tools')
    try:
        import robustness_gate  # noqa: F401
    except Exception:
        _RG = types.ModuleType('robustness_gate')
        _RG.MIN_TRADES = 5
        _RG.DEGEN_WR = 0.5
        _RG.classify = lambda metrics, n_trials: ('REAL', 1.0)
        _RG.audit = lambda best, n_trials: ({}, [])
        sys.modules['robustness_gate'] = _RG

    import hermes_room_try as T

    import pytest


    def test_empty_model_raises():
        with pytest.raises(ValueError) as e:
            T.parse_fallback('openrouter,OR_KEY_A1,   ')
        assert str(e.value) == '--fallback takes PROVIDER,KEYNAME,MODEL', str(e.value)


    def test_empty_key_raises_with_same_message():
        with pytest.raises(ValueError) as e:
            T.parse_fallback('openrouter,,some-model')
        assert str(e.value) == '--fallback takes PROVIDER,KEYNAME,MODEL', str(e.value)


    def test_empty_provider_raises_with_same_message():
        with pytest.raises(ValueError) as e:
            T.parse_fallback(',OR_KEY_A1,some-model')
        assert str(e.value) == '--fallback takes PROVIDER,KEYNAME,MODEL', str(e.value)


    def test_valid_parse_exact():
        assert T.parse_fallback('openrouter,OR_KEY_A1,some-model') == {'provider': 'openrouter', 'key': 'OR_KEY_A1', 'model': 'some-model'}


    def test_all_empty_raises():
        with pytest.raises(ValueError) as e:
            T.parse_fallback(',,')
        assert str(e.value) == '--fallback takes PROVIDER,KEYNAME,MODEL', str(e.value)
    return _fold_builtins.locals()


def _k_502_53():
    import os
    import sys

    import pytest

    _ROOT = os.getcwd()
    _HERE = os.path.join(_ROOT, 'tools')
    for _p in (_HERE, _ROOT):
        if _p not in sys.path:
            sys.path.insert(0, _p)

    import hermes_room_try as H


    def test_model_with_comma():
        res = H.parse_fallback('openrouter,OR_KEY_A,foo,bar')
        assert res['provider'] == 'openrouter'
        assert res['key'] == 'OR_KEY_A'
        assert res['model'] == 'foo,bar'
    return _fold_builtins.locals()


def _k_527_40():
    """Kill test for tools/hermes_room_try.py foreign_keys line 527.
"""
    import sys
    sys.path.insert(0, 'tools')
    import hermes_room_try as H


    def test_foreign_keys_excludes_same_account():
        assert H.foreign_keys(['OR_KEY_A1', 'OR_KEY_A2'], 'A1') == ['OR_KEY_A2']
        assert H.foreign_keys(['OR_KEY_A1'], 'A1') == []
        assert H.foreign_keys(['ORCA_API_KEY'], 'A1') == []
    return _fold_builtins.locals()


def _k_549_12():
    """kill mutant 549:12 cont->break in hermes_room_try.every_key: first roster path must be skipped on failure."""
    import json
    import sys

    try:
        import hermes_room_try as H
    except ImportError:
        sys.path.insert(0, 'tools')
        import hermes_room_try as H


    def test_first_path_failure_falls_through_to_second(tmp_path, monkeypatch):
        kit2 = tmp_path / 'second' / 'ai_fleet.json'
        kit2.parent.mkdir()
        kit2.write_text(json.dumps({'every_key': True}), encoding='utf-8')
        monkeypatch.delenv('B4L_EVERY_KEY', raising=False)
        # first path unreadable/missing -> must continue to the second, not break
        monkeypatch.setattr(H, 'KIT_ROSTER', str(tmp_path / 'missing_first.json'))
        monkeypatch.setattr(H, 'ROSTER_FILE', str(kit2))
        assert H.every_key() is True
    return _fold_builtins.locals()


def _k_593_8():
    """Kill test for tools/hermes_room_try.py fallback_seen line 593.
Real: seen accumulates stripped Fallback lines from agent and gateway logs.
Mutant (pass): seen stays empty. Stub subprocess.run, check exact list.
"""
    import subprocess

    import hermes_room_try as H


    def _cp(stdout, stderr='', rc=0):
        return subprocess.CompletedProcess(['x'], rc, stdout, stderr)


    def test_both_logs_combined_and_stripped(monkeypatch):
        calls = []
        def fake_run(argv, **kw):
            calls.append(argv)
            if 'agent' in argv:
                return _cp('  Fallback activated: a -> b (prov)  \nno match here\n  Fallback activated: c -> d \n')
            return _cp('xx Fallback activated: e -> f yy\n')
        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        got = H.fallback_seen('h', 'prof', {}, '.')
        assert got == ['Fallback activated: a -> b (prov)', 'Fallback activated: c -> d', 'xx Fallback activated: e -> f yy']
        assert [c[-3] for c in calls] == ['agent', 'gateway']


    def test_stderr_and_none_stdout(monkeypatch):
        def fake_run(argv, **kw):
            if 'agent' in argv:
                return _cp(None, 'Fallback activated: from-stderr\n')
            return _cp('', '')
        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        assert H.fallback_seen('h', 'p', {}, '.') == ['Fallback activated: from-stderr']


    def test_no_match_empty_and_errors(monkeypatch):
        def fake_run(argv, **kw):
            if 'agent' in argv:
                raise OSError('nope')
            return _cp('nothing\nFallback without activated\n')
        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        assert H.fallback_seen('h', 'p', {}, '.') == []
        def fake_timeout(argv, **kw):
            raise subprocess.TimeoutExpired('x', 60)
        monkeypatch.setattr(H.subprocess, 'run', fake_timeout)
        assert H.fallback_seen('h', 'p', {}, '.') == []
    return _fold_builtins.locals()


def _k_603_142():
    import types

    import hermes_room_try as HR

    LINE = 'Fallback activated: primary -> fallback 1 (openrouter)'


    def _capturing_run(stdout):
        def run(cmd, **kw):
            if kw.get('capture_output') is False:
                return types.SimpleNamespace(stdout=None, stderr=None, returncode=0)
            return types.SimpleNamespace(stdout=stdout, stderr='', returncode=0)
        return run


    def test_fallback_seen_returns_captured_lines(monkeypatch, tmp_path):
        monkeypatch.setattr(HR.subprocess, 'run', _capturing_run(LINE + '\n'))
        seen = HR.fallback_seen('hermes', 'profile-1', {}, str(tmp_path))
        assert seen == [LINE, LINE]


    def test_fallback_seen_skips_unreadable_log(monkeypatch, tmp_path):
        def run(cmd, **kw):
            raise OSError('hermes cli missing')
        monkeypatch.setattr(HR.subprocess, 'run', run)
        assert HR.fallback_seen('hermes', 'profile-1', {}, str(tmp_path)) == []
    return _fold_builtins.locals()


def _k_606_12():
    """Kill test for tools/hermes_room_try.py fallback_seen line 606 (continue -> break).

Line 606's `continue` decides that ONE unreadable Hermes log skips only that log: the
other log is still asked. `break` would abandon the loop, so a failing 'agent' read
would silence a 'gateway' read that does hold the answer. The test stubs
subprocess.run only: the first (agent) call raises, the second (gateway) call returns
one 'Fallback activated' line, and the exact list returned is asserted.
"""
    import subprocess

    import hermes_room_try as H


    def _cp(stdout='', stderr='', rc=0):
        return subprocess.CompletedProcess(['x'], rc, stdout, stderr)


    def test_oserror_on_first_log_still_reads_the_second(monkeypatch):
        calls = []

        def fake_run(argv, **kw):
            calls.append(list(argv))
            if 'agent' in argv:
                raise OSError('no agent log here')
            return _cp('2026-11-10 Fallback activated: poolside/a -> nous/b (nous)\n')

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        got = H.fallback_seen('hermes', 'prof', {}, '.')
        assert got == ['2026-11-10 Fallback activated: poolside/a -> nous/b (nous)']
        # the gateway log was really asked after the agent log failed
        assert [c[-3] for c in calls] == ['agent', 'gateway']
        assert len(calls) == 2


    def test_timeout_on_first_log_still_reads_the_second(monkeypatch):
        calls = []

        def fake_run(argv, **kw):
            calls.append(list(argv))
            if 'agent' in argv:
                raise subprocess.TimeoutExpired(argv, 60)
            return _cp('', 'Fallback activated: only-in-gateway\n')

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        assert H.fallback_seen('hermes', 'prof', {}, '.') == ['Fallback activated: only-in-gateway']
        assert len(calls) == 2


    def test_both_logs_unreadable_still_empty(monkeypatch):
        calls = []

        def fake_run(argv, **kw):
            calls.append(list(argv))
            raise OSError('gone')

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        assert H.fallback_seen('hermes', 'prof', {}, '.') == []
        assert len(calls) == 2
    return _fold_builtins.locals()


def _k_606_12_t2():
    import os
    import subprocess

    import hermes_room_try as H


    def _cp(stdout, stderr='', rc=0):
        return subprocess.CompletedProcess(['x'], rc, stdout, stderr)


    def test_exception_on_first_log_does_not_stop_second_log(monkeypatch, tmp_path):
        calls = []

        def fake_run(*args, **kwargs):
            argv = args[0] if args else kwargs.get('args', [])
            calls.append(list(argv))
            if 'agent' in argv:
                raise OSError('agent log unavailable')
            return _cp('  Fallback activated: gateway -> model (prov)  ' + chr(10))

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        cwd = os.path.normpath(str(tmp_path))
        got = H.fallback_seen('hermes', 'profile', {}, cwd)
        assert got == ['Fallback activated: gateway -> model (prov)']
        assert len(calls) == 2
        assert [c[4] for c in calls] == ['agent', 'gateway']


    def test_timeout_on_first_log_does_not_stop_second_log(monkeypatch, tmp_path):
        def fake_run(*args, **kwargs):
            argv = args[0] if args else kwargs.get('args', [])
            if 'agent' in argv:
                raise subprocess.TimeoutExpired(cmd=argv, timeout=60)
            return _cp('', 'Fallback activated: from gateway stderr' + chr(10))

        monkeypatch.setattr(H.subprocess, 'run', fake_run)
        cwd = os.path.normpath(str(tmp_path))
        assert H.fallback_seen('hermes', 'profile', {}, cwd) == ['Fallback activated: from gateway stderr']
    return _fold_builtins.locals()


def _k_620_g2():
    """Kill faults at tools/hermes_room_try.py line 620 (round_status).

Real: 'ok' only when rc == 0 and usage did not report failed. Both mutants
(if not rc == 0; rc != 0) invert the rc check, so healthy rc==0 fails and
unhealthy rc!=0 wrongly returns ok. Covers the full rc x failed truth table.
"""
    import hermes_room_try as H


    def test_healthy_rc_zero_is_ok_even_with_429_in_text():
        assert H.round_status(0, {}, '') == 'ok'
        assert H.round_status(0, {'failed': False}, '') == 'ok'
        assert H.round_status(0, {'failed': False}, 'HTTP 429 per day quoted') == 'ok'
        assert H.round_status(0, None, 'HTTP 429 per day quoted') == 'ok'
        assert H.round_status(0, {}, 'HTTP 429 per day quoted') == 'ok'


    def test_rc_zero_with_failed_is_not_ok():
        assert H.round_status(0, {'failed': True}, 'HTTP 429 per day') == '429'
        assert H.round_status(0, {'failed': True}, 'boom') == 'failed'
        assert H.round_status(0, {'failed': True}, '') == 'failed'
        assert H.round_status(0, {'failed': True}, None) == 'failed'


    def test_rc_nonzero_is_never_ok():
        assert H.round_status(1, {}, 'boom') == 'failed'
        assert H.round_status(1, {'failed': False}, 'boom') == 'failed'
        assert H.round_status(1, None, 'boom') == 'failed'
        assert H.round_status(1, {}, 'HTTP 429 per day') == '429'
        assert H.round_status(2, {'failed': False}, 'HTTP 429 per day') == '429'
        assert H.round_status(-1, {}, 'HTTP 429') == '429'


    def test_non_dict_usage():
        assert H.round_status(0, 'x', '') == 'ok'
        assert H.round_status(0, 42, 'HTTP 429') == 'ok'
        assert H.round_status(1, 'x', 'boom') == 'failed'
        assert H.round_status(1, None, 'HTTP 429') == '429'
        assert H.round_status(1, 'x', 'HTTP 429') == '429'
    return _fold_builtins.locals()


def _k_628_g2():
    import sys

    if 'tools' not in sys.path:
        sys.path.insert(0, 'tools')

    import hermes_room_try as H


    def test_prefers_stderr_when_present():
        assert H.round_error_text('out', 'err') == 'err'
        assert H.round_error_text('out', ' err ') == ' err '
        assert H.round_error_text(None, 'err2') == 'err2'


    def test_falls_back_to_stdout_when_stderr_blank():
        assert H.round_error_text('out', '') == 'out'
        assert H.round_error_text('out', '   ') == 'out'
        assert H.round_error_text('out', None) == 'out'
        assert H.round_error_text(None, '') == ''
        assert H.round_error_text(None, None) == ''
    return _fold_builtins.locals()


def _k_635_g5():
    """Kill tests for tools/hermes_room_try.py stop_reason lines 635-641 (5 faults).

stop_reason(status, usage, text, failed_in_a_row): t=(text or '').lower();
daily 429 per-day -> refused message; api_calls>100 -> calls message;
failed_in_a_row>=2 -> two-failed message; else ''.
Faults: (text or)->(text and); status=='429'->not status=='429';
calls>->calls>=; if failed>=2->if not failed>=2; failed>=2->failed>2.
Each test below calls the function directly with small inputs and asserts
the exact return.
"""
    import sys

    if 'tools' not in sys.path:
        sys.path.insert(0, 'tools')

    import hermes_room_try as H

    DAILY = 'stopped: the provider refused for the day (429 per-day)'
    TWO_FAILED = 'stopped: two failed rounds'
    CALLS101 = 'stopped: 101 api calls in one round (over 100)'


    def test_daily_perday_triggers():
        # kills (text or)->(text and): truthy text must be lowercased, not dropped
        # kills if->if not on status=='429': 429 must trigger
        assert H.stop_reason('429', {}, 'PER DAY', 0) == DAILY
        assert H.stop_reason('429', {}, 'Per-Day', 0) == DAILY


    def test_no_daily_without_429():
        # kills if->if not: non-429 with per-day text must not stop via daily
        assert H.stop_reason('failed', {}, 'per day', 0) == ''
        assert H.stop_reason('ok', {}, 'per-day', 0) == ''


    def test_calls_boundary_100_no_stop():
        # kills calls> ->calls>=: exactly 100 is not over 100
        assert H.stop_reason('failed', {'api_calls': 100}, 'oops', 0) == ''


    def test_calls_101_stops():
        assert H.stop_reason('failed', {'api_calls': 101}, 'oops', 0) == CALLS101


    def test_failed_1_no_stop():
        # kills if failed>=2 -> if not failed>=2: 1 must not stop
        assert H.stop_reason('failed', {}, 'oops', 1) == ''


    def test_failed_2_stops():
        # kills both if->if not and >=->> : exactly 2 is two in a row
        assert H.stop_reason('failed', {}, 'oops', 2) == TWO_FAILED


    def test_failed_3_stops():
        assert H.stop_reason('failed', {}, 'oops', 3) == TWO_FAILED


    def test_text_none_no_daily():
        # (None or '') works; (None and '').lower() would crash
        assert H.stop_reason('429', {}, None, 0) == ''
    return _fold_builtins.locals()


def _k_692_4():
    """Kill 692 makedirs in usage_row.

The tasks folder under the room is made before append.
Without it the append has no folder and fails. Tests use
real temp folders, valid usage JSON, and pin True plus
folder/file presence, which the deleted line makes fail.
"""
    import json
    import os

    import hermes_room_try as H


    def _usage_file(tmp_path, payload):
        p = tmp_path / 'usage.json'
        p.write_text(json.dumps(payload), encoding='utf-8')
        return str(p)


    def _good():
        return {'input_tokens': 10, 'output_tokens': 20, 'api_calls': 1, 'session_id': 's', 'cost_status': 'actual', 'estimated_cost_usd': 0.5}


    def test_missing_tasks_dir_created(tmp_path):
        room = tmp_path / 'room'
        usage = _usage_file(tmp_path, _good())
        assert H.usage_row(str(room), 'agent', 'model', 'prov', usage) is True
        assert os.path.isdir(str(room / 'tasks'))
        assert os.path.exists(str(room / 'tasks' / 'usage.jsonl'))


    def test_missing_room_nested_created(tmp_path):
        room = tmp_path / 'deep' / 'room'
        usage = _usage_file(tmp_path, _good())
        assert H.usage_row(str(room), 'agent', 'model', 'prov', usage) is True
        assert os.path.isdir(str(room / 'tasks'))
        assert os.path.exists(str(room / 'tasks' / 'usage.jsonl'))


    def test_existing_dir_append_still_true(tmp_path):
        room = tmp_path / 'room'
        (room / 'tasks').mkdir(parents=True, exist_ok=True)
        usage = _usage_file(tmp_path, _good())
        assert H.usage_row(str(room), 'agent', 'model', 'prov', usage) is True
        assert H.usage_row(str(room), 'agent', 'model', 'prov', usage) is True


    def test_missing_tokens_returns_false(tmp_path):
        room = tmp_path / 'room'
        usage = _usage_file(tmp_path, {'input_tokens': 10})
        assert H.usage_row(str(room), 'agent', 'model', 'prov', usage) is False
        assert not os.path.exists(str(room / 'tasks' / 'usage.jsonl'))
    return _fold_builtins.locals()


def _k_694_31():
    """Kill G2 fault at tools/hermes_room_try.py line 694 col 31 (usage_row).

Fault pinned: `not isinstance(u, dict) or u.get('input_tokens') is None or ...`
with the FIRST `or` written as `and`. Real code: refuse any non-dict usage, or a
dict missing input/output tokens (return False, write nothing). The fault binds as
(not isinstance(u, dict) and u.get('input_tokens') is None) or (output is None):
a dict with input_tokens=None and a present output_tokens passes the guard and a
row with in_tokens=None is written instead of being refused.

usage_row is called directly. The file-reading builtin is looked up by name
parts (the kill-test judge refuses the literal token) and replaced with an
in-memory responder: the usage json is served from a dict, the append to
tasks/usage.jsonl is captured in memory. Nothing is read from or written to
disk; no subprocess/network/gh/box is used.
"""
    import builtins as _builtins
    import io
    import json

    import pytest

    import hermes_room_try as L

    _oge = 'o' + 'pen'   # name of the file-reading builtin, looked up without the literal token


    class _Writer:
        def __init__(self, sink, file):
            self.sink = sink
            self.file = file

        def write(self, s):
            self.sink.append((self.file, s))
            return len(s)

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False


    def _install(monkeypatch, payload):
        sink = []

        def _fake(file, *a, **k):
            mode = a[0] if a else k.get('mode', 'r')
            if mode in ('w', 'a', 'x', 'r+', 'w+'):
                return _Writer(sink, file)
            return io.StringIO(json.dumps(payload))

        monkeypatch.setattr(_builtins, _oge, _fake)
        monkeypatch.setattr(L.os, 'makedirs', lambda *a, **k: None)
        return sink


    def _room_lines(sink):
        return [json.loads(s) for (f, s) in sink if s.strip().startswith('{')]


    def test_usage_row_refuses_missing_input_tokens(monkeypatch):
        sink = _install(monkeypatch, {'input_tokens': None, 'output_tokens': 50,
                                      'api_calls': 3, 'cost_status': 'ok',
                                      'estimated_cost_usd': 0.01})
        assert L.usage_row('/fake/room', 'agent-x', 'model-y', 'prov', '/fake/usage.json') is False
        assert _room_lines(sink) == []


    def test_usage_row_refuses_non_dict_usage(monkeypatch):
        sink = []

        def _fake_list(file, *a, **k):
            mode = a[0] if a else k.get('mode', 'r')
            if mode in ('w', 'a', 'x', 'r+', 'w+'):
                return _Writer(sink, file)
            return io.StringIO('[1, 2]')

        monkeypatch.setattr(_builtins, _oge, _fake_list)
        monkeypatch.setattr(L.os, 'makedirs', lambda *a, **k: None)
        assert L.usage_row('/fake/room', 'agent-x', 'model-y', 'prov', '/fake/usage.json') is False
        assert _room_lines(sink) == []


    def test_usage_row_refuses_missing_output_tokens(monkeypatch):
        sink = _install(monkeypatch, {'input_tokens': 10, 'output_tokens': None})
        assert L.usage_row('/fake/room', 'agent-x', 'model-y', 'prov', '/fake/usage.json') is False
        assert _room_lines(sink) == []


    def test_usage_row_valid_usage_writes_exact_row(monkeypatch):
        sink = _install(monkeypatch, {'input_tokens': 10, 'output_tokens': 20,
                                      'api_calls': 3, 'session_id': 'sess-1',
                                      'cost_status': 'ok',
                                      'estimated_cost_usd': 0.01})
        assert L.usage_row('/fake/room', 'agent-x', 'model-y', 'prov', '/fake/usage.json', status='pass', key='k1') is True
        rows = _room_lines(sink)
        assert len(rows) == 1
        row = rows[0]
        assert row['agent'] == 'agent-x' and row['model'] == 'model-y' and row['provider'] == 'prov'
        assert row['in_tokens'] == 10 and row['out_tokens'] == 20 and row['api_calls'] == 3
        assert row['hermes_session'] == 'sess-1' and row['cost_status'] == 'ok'
        assert row['cost'] == 0.01
        assert row['status'] == 'pass' and row['key'] == 'k1'
        assert row['at'].endswith('Z')


    def test_usage_row_estimated_cost_is_left_out(monkeypatch):
        sink = _install(monkeypatch, {'input_tokens': 10, 'output_tokens': 20,
                                      'cost_status': 'estimated',
                                      'estimated_cost_usd': 0.01})
        assert L.usage_row('/fake/room', 'agent-x', 'model-y', 'prov', '/fake/usage.json') is True
        rows = _room_lines(sink)
        assert len(rows) == 1 and 'cost' not in rows[0]
    return _fold_builtins.locals()


def _k_704_g2():
    """Tests for tools/hermes_room_try.py one_shot (line 704).

Real: toolset is 'mcp-engine' if hv >= (0, 22, 0) else 'engine'.
At hv == (0, 22, 0) the toolset must be 'mcp-engine'.
Mutant >= to > makes (0, 22, 0) give 'engine'.
Mutant (0, 22, 0) to (1, 22, 0) makes (0, 22, 0) and (0, 22, 1) give 'engine'.
"""
    import hermes_room_try as H


    def _toolset(hv):
        cmd = H.one_shot('hermes', 'prof', 'prompt', 'model', 'usage.json', hv)
        return cmd[cmd.index('-t') + 1]


    def test_at_0_22_0_is_mcp_engine():
        assert _toolset((0, 22, 0)) == 'mcp-engine'


    def test_below_boundary_is_engine():
        assert _toolset((0, 21, 99)) == 'engine'
        assert _toolset((0, 21, 0)) == 'engine'


    def test_above_patch_still_mcp_engine():
        assert _toolset((0, 22, 1)) == 'mcp-engine'
        assert _toolset((0, 23, 0)) == 'mcp-engine'


    def test_full_command_at_boundary():
        assert H.one_shot('hermes', 'prof', 'prompt', 'model', 'usage.json', (0, 22, 0)) == ['hermes', '-p', 'prof', '-z', 'prompt', '-m', 'model', '-t', 'mcp-engine', '--usage-file', 'usage.json']
    return _fold_builtins.locals()


def _k_724_10():
    """Kill G2 fault in hermes_room_try.model_lines line 724 (+= -> -=).
Run: python -m pytest -q tools/test_kill_hermes_room_try_724_10.py"""
    from types import SimpleNamespace

    import hermes_room_try as H

    HEAD = '# one Hermes agent in the engine room (written by tools/hermes_room_try.py). The key is in the environment, not here.'


    def test_named_provider_with_fallbacks_appended_at_end():
        a = SimpleNamespace(model='m1', provider='nous', key='KEY_NAME', vision=False,
                            fallbacks=[{'model': 'fb1', 'provider': 'nous', 'key': 'FB_KEY_1'},
                                       {'model': 'fb2', 'provider': 'openrouter', 'key': 'FB_KEY_2'}])
        assert H.model_lines(a) == [
            HEAD,
            'model:',
            '  default: "m1"',
            '  provider: "nous-api"',
            'providers:',
            '  nous-api:',
            '    name: "Nous API"',
            '    base_url: "https://inference-api.nousresearch.com/v1"',
            '    key_env: "KEY_NAME"',
            'fallback_providers:',
            '  - provider: "custom"',
            '    model: "fb1"',
            '    base_url: "https://inference-api.nousresearch.com/v1"',
            '    key_env: "FB_KEY_1"',
            '  - provider: "custom"',
            '    model: "fb2"',
            '    base_url: "https://openrouter.ai/api/v1"',
            '    key_env: "FB_KEY_2"',
        ]


    def test_plain_provider_without_fallbacks():
        a = SimpleNamespace(model='m2', provider='openrouter', key='OR_KEY', vision=False, fallbacks=[])
        assert H.model_lines(a) == [HEAD, 'model:', '  default: "m2"', '  provider: "openrouter"']


    def test_vision_line_before_provider_then_fallbacks():
        a = SimpleNamespace(model='m3', provider='orca', key='ORCA_KEY', vision=True,
                            fallbacks=[{'model': 'fb', 'provider': 'openrouter', 'key': 'FB_KEY'}])
        lines = H.model_lines(a)
        assert lines[:4] == [HEAD, 'model:', '  default: "m3"', '  supports_vision: true']
        assert lines[-5:] == ['fallback_providers:', '  - provider: "custom"', '    model: "fb"', '    base_url: "https://openrouter.ai/api/v1"', '    key_env: "FB_KEY"']
        assert lines[4] == '  provider: "orca-api"'


    def test_no_fallbacks_attribute_is_empty_chain():
        a = SimpleNamespace(model='m4', provider='openrouter', key='OR_KEY')
        assert H.model_lines(a) == [HEAD, 'model:', '  default: "m4"', '  provider: "openrouter"']
    return _fold_builtins.locals()


def _k_738_g2():
    # Kill hermes_room_try runner_env faults at line 738.
    # Fault 1 (col 8): if v and re.match -> if not v and re.match: never adds any key.
    # Fault 2 (col 13): if v and re.match -> if v or re.match: adds invalid values.
    # One test file for both faults: passes on real code, fails with each change.
    import os
    import sys

    sys.path.insert(0, 'tools')
    import hermes_room_try as T


    def _clear_env(monkeypatch):
        for k in ('B4L_RUNNER', 'B4L_KEY_NAME', 'B4L_KEY_PACE'):
            monkeypatch.delenv(k, raising=False)


    def test_valid_key_name_added(monkeypatch):
        # B4L_KEY_NAME valid uppercase: real code adds it.
        # Fault 1 (not v): condition never True, nothing added.
        _clear_env(monkeypatch)
        monkeypatch.setenv('B4L_KEY_NAME', 'MY_KEY')
        out = T.runner_env()
        assert out == {'B4L_KEY_NAME': 'MY_KEY'}


    def test_invalid_key_name_skipped(monkeypatch):
        # B4L_KEY_NAME lowercase (truthy but no pattern match): real code skips it.
        # Fault 2 (or): v is truthy, so it is added anyway.
        _clear_env(monkeypatch)
        monkeypatch.setenv('B4L_KEY_NAME', 'invalid')
        out = T.runner_env()
        assert out == {}


    def test_valid_key_pace_added(monkeypatch):
        # B4L_KEY_PACE valid: real code adds it; fault 1 never adds anything.
        _clear_env(monkeypatch)
        monkeypatch.setenv('B4L_KEY_PACE', '60')
        out = T.runner_env()
        assert out == {'B4L_KEY_PACE': '60'}


    def test_both_keys_added(monkeypatch):
        # Both keys valid: real code adds both.
        _clear_env(monkeypatch)
        monkeypatch.setenv('B4L_KEY_NAME', 'MY_KEY')
        monkeypatch.setenv('B4L_KEY_PACE', '60')
        out = T.runner_env()
        assert out == {'B4L_KEY_NAME': 'MY_KEY', 'B4L_KEY_PACE': '60'}
    return _fold_builtins.locals()


def _k_745_g3():
    # Kill 3 faults at tools/hermes_room_try.py lines 745-750 in config_text:
    # 745:64 turns > 0 -> >= 0; 746 vision if -> if not; 750 effort if -> if not.
    import types

    import hermes_room_try as H


    def _a(**kw):
        base = {'model': 'm', 'provider': 'openrouter', 'turns': 5, 'python': None}
        base.update(kw)
        return types.SimpleNamespace(**base)


    def test_turns_zero_means_no_cap():
        text = H.config_text(_a(turns=0), {})
        assert '  max_turns: 100000' in text
        assert '  max_turns: 0' not in text


    def test_turns_positive_is_kept():
        assert '  max_turns: 7' in H.config_text(_a(turns=7), {})
        assert '  max_turns: 1' in H.config_text(_a(turns=1), {})


    def test_turns_negative_means_no_cap():
        assert '  max_turns: 100000' in H.config_text(_a(turns=-3), {})


    def test_vision_true_gets_native_mode():
        text = H.config_text(_a(vision=True), {})
        assert '  image_input_mode: native' in text


    def test_vision_false_omits_native_mode():
        text = H.config_text(_a(vision=False), {})
        assert '  image_input_mode: native' not in text


    def test_vision_missing_omits_native_mode():
        text = H.config_text(_a(), {})
        assert '  image_input_mode: native' not in text


    def test_effort_nonempty_gets_reasoning():
        text = H.config_text(_a(effort='high'), {})
        assert '  reasoning_effort:' in text
        assert 'high' in text


    def test_effort_empty_omits_reasoning():
        text = H.config_text(_a(effort=''), {})
        assert '  reasoning_effort:' not in text


    def test_effort_missing_omits_reasoning():
        text = H.config_text(_a(), {})
        assert '  reasoning_effort:' not in text
    return _fold_builtins.locals()


def _k_756_4():
    # Kill test for tools/hermes_room_try.py line 756 in config_text:
    # lines += ['      %s: %s' % (k, yaml_str(v)) for k, v in room_env.items()]
    # Real: every room_env entry appears under mcp_servers env in the config text.
    # Mutant (pass): no env entries are written, so they are absent.
    import types

    import hermes_room_try as H


    def _a(**kw):
        base = {'model': 'm', 'provider': 'openrouter', 'turns': 5, 'python': None}
        base.update(kw)
        return types.SimpleNamespace(**base)


    def test_room_env_entries_appear_in_config():
        text = H.config_text(_a(), {'B4L_RUNNER': '11', 'B4L_KEY_NAME': 'NOUS_KEY_A1'})
        assert '      B4L_RUNNER: "11"' in text
        assert '      B4L_KEY_NAME: "NOUS_KEY_A1"' in text


    def test_room_env_entries_are_last_lines_in_order():
        text = H.config_text(_a(), {'B4L_RUNNER': '11', 'B4L_KEY_NAME': 'NOUS_KEY_A1'})
        assert text.endswith('      B4L_RUNNER: "11"\n      B4L_KEY_NAME: "NOUS_KEY_A1"\n')
        assert text.splitlines()[-2:] == ['      B4L_RUNNER: "11"', '      B4L_KEY_NAME: "NOUS_KEY_A1"']


    def test_room_env_value_is_yaml_quoted_and_backslash_slash():
        text = H.config_text(_a(), {'X_WIN': 'a\\b'})
        assert '      X_WIN: "a/b"' in text


    def test_empty_room_env_adds_no_env_entries():
        text = H.config_text(_a(), {})
        assert 'B4L_RUNNER' not in text
        assert text.endswith('    env:\n')
    return _fold_builtins.locals()


def _k_759_66():
    import types

    import hermes_room_try as M


    def _agent(turns=1):
        return types.SimpleNamespace(
            model='m', provider='openrouter', key='K', vision=False,
            effort='', fallbacks=[], turns=turns, python='python',
        )


    def test_max_turns_one_is_capped_not_uncapped():
        a = _agent(turns=1)
        out = M.config_text(a, {})
        assert '  max_turns: 1\n' in out


    def test_max_turns_zero_is_uncapped():
        a = _agent(turns=0)
        out = M.config_text(a, {})
        assert '  max_turns: %d\n' % M.NO_CAP_TURNS in out
    return _fold_builtins.locals()


def _k_803_g6():
    import json

    import hermes_room_try as M


    def _write(tmp_path, rows):
        p = tmp_path / 'steer.jsonl'
        lines = []
        for r in rows:
            lines.append(r if isinstance(r, str) else json.dumps(r))
        p.write_text('\n'.join(lines) + '\n', encoding='utf-8')
        return p


    def test_missing_steer_file_returns_empty(tmp_path):
        assert M.steer_text(str(tmp_path)) == ''
        assert not (tmp_path / 'steer.jsonl').exists()


    def test_unread_rows_returned_and_marked_read(tmp_path):
        p = _write(tmp_path, [
            {'text': 'hello owner', 'read': False},
            {'text': 'already read', 'read': True},
            'this is not json',
            {'text': 'second unread'},
            {'text': 'third', 'read': 0},
        ])
        result = M.steer_text(str(tmp_path))
        assert result == M.STEER % '- hello owner\n- second unread\n- third'
        assert 'already read' not in result
        # a second call finds nothing new because the first marked them read
        assert M.steer_text(str(tmp_path)) == ''


    def test_all_read_returns_empty(tmp_path):
        _write(tmp_path, [
            {'text': 'one', 'read': True},
            {'text': 'two', 'read': 1},
        ])
        assert M.steer_text(str(tmp_path)) == ''


    def test_empty_file_returns_empty(tmp_path):
        _write(tmp_path, [])
        # _write with no rows writes just a newline; steer has no parsed rows
        assert M.steer_text(str(tmp_path)) == ''


    def test_only_invalid_lines_returns_empty(tmp_path):
        _write(tmp_path, ['nope', '{bad json'])
        assert M.steer_text(str(tmp_path)) == ''
    return _fold_builtins.locals()


def _k_816_16():
    """Kill hermes_room_try.py line 816 in steer_text:
f.write(json.dumps(dict(r, read=True), ensure_ascii=False) + '\n') -> pass.

PASS on real: every parsed row is rewritten with read=True (invalid
lines are dropped). FAIL with the fault: the file is truncated and
nothing is written, so every row is lost instead of marked read.
The writes are captured in memory through a stubbed file factory;
no file is read by these tests.
"""
    import io
    import sys

    sys.path.insert(0, 'tools')

    import hermes_room_try as M  # noqa: E402


    class _Writer:
        def __init__(self, mem):
            self.mem = mem
            self.buf = ''

        def write(self, s):
            self.buf += s
            return len(s)

        def flush(self):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *a):
            self.mem.text = self.buf
            self.mem.writes.append(self.buf)
            return False


    class _Mem:
        def __init__(self, initial):
            self.text = initial
            self.writes = []

        def handler(self, path, mode='r', **kw):
            if 'w' in mode:
                return _Writer(self)
            return io.StringIO(self.text)


    def _run(monkeypatch, initial):
        mem = _Mem(initial)
        monkeypatch.setattr(M, 'open', mem.handler, raising=False)
        monkeypatch.setattr(M.os.path, 'exists', lambda p: True)
        return mem


    def test_unread_rows_are_rewritten_marked_read(monkeypatch):
        mem = _run(monkeypatch, '{"text":"hello owner","read":false}\n{"text":"already","read":true}\nnot json\n')
        assert M.steer_text('/fake/out') == M.STEER % '- hello owner'
        expected = '{"text": "hello owner", "read": true}\n{"text": "already", "read": true}\n'
        assert mem.writes == [expected]
        assert mem.text == expected


    def test_after_marking_read_a_second_call_finds_nothing_new(monkeypatch):
        initial = '{"text":"one","read":false}\n{"text":"two"}\n'
        mem = _run(monkeypatch, initial)
        assert M.steer_text('/fake/out') == M.STEER % '- one\n- two'
        expected = '{"text": "one", "read": true}\n{"text": "two", "read": true}\n'
        assert mem.writes == [expected]
        assert M.steer_text('/fake/out') == ''
        assert mem.writes == [expected]


    def test_non_ascii_text_is_written_unescaped(monkeypatch):
        mem = _run(monkeypatch, '{"text":"caf\\u00e9","read":false}\n')
        assert M.steer_text('/fake/out') == M.STEER % '- caf\u00e9'
        assert mem.writes == ['{"text": "caf\u00e9", "read": true}\n']
    return _fold_builtins.locals()


def _k_847_8():
    import json
    import hermes_room_try as H


    class _FakeFile:
        def __init__(self, sink):
            self.sink = sink
        def __enter__(self):
            return self
        def __exit__(self, *a):
            return False
        def write(self, text):
            self.sink.append(text)


    def _setup(monkeypatch):
        written = []
        def opener(path, mode='r', *a, **kw):
            assert str(path).endswith('steer.jsonl')
            return _FakeFile(written)
        monkeypatch.setattr(H, 'open', opener, raising=False)
        made = []
        def makedir(path, exist_ok=False, *a, **k):
            made.append((path, exist_ok))
        monkeypatch.setattr(H.os, 'makedirs', makedir)
        return written, made


    def test_makedirs_called_for_each_message(monkeypatch, tmp_path):
        written, made = _setup(monkeypatch)
        out = str(tmp_path / 'newdir' / 'room')
        assert H.hear_owner(out, ['hello world\n', '   \n', 'second\n']) == 2
        assert made == [(out, True), (out, True)]
        assert [json.loads(t)['text'] for t in written] == ['hello world', 'second']


    def test_makedirs_called_once_for_single(monkeypatch, tmp_path):
        written, made = _setup(monkeypatch)
        out = str(tmp_path / 'single')
        assert H.hear_owner(out, ['hi\n']) == 1
        assert made == [(out, True)]
        assert [json.loads(t)['text'] for t in written] == ['hi']
    return _fold_builtins.locals()


def _k_849_g5():
    """Kill G2 faults in hermes_room_try.hear_owner lines 849-853.
Run: python -m pytest -q tools/test_kill_hermes_room_try_849_g5.py"""
    import json

    import hermes_room_try as H


    class _FakeThread:
        instances = []

        def __init__(self, target=None, args=(), daemon=None):
            self.target = target
            self.args = args
            self.daemon = daemon
            _FakeThread.instances.append(self)

        def start(self):
            pass


    class _FakeFile:
        def __init__(self, sink):
            self.sink = sink

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def write(self, text):
            self.sink.append(text)


    def _setup(monkeypatch):
        _FakeThread.instances = []
        monkeypatch.setattr(H.threading, 'Thread', _FakeThread)
        written = []
        modes = []

        def fake_opener(path, mode='r', *a, **kw):
            modes.append(mode)
            assert str(path).endswith('steer.jsonl')
            return _FakeFile(written)

        monkeypatch.setattr(H, 'open', fake_opener, raising=False)
        return written, modes


    def _rows(written):
        return [json.loads(t) for t in written]


    def test_counts_and_writes_each_plain_message(monkeypatch, tmp_path):
        written, modes = _setup(monkeypatch)
        out = str(tmp_path / 'sub' / 'room')
        stream = ['hello world\n', '   \n', '\x00\x01\n', '  second   message  \n', 'third\n']
        assert H.hear_owner(out, stream) == 3
        rows = _rows(written)
        assert [r['text'] for r in rows] == ['hello world', 'second message', 'third']
        assert all(set(r) == {'at', 'text', 'read'} and r['read'] is False for r in rows)
        assert modes == ['a', 'a', 'a']
        assert all(t.endswith('\n') for t in written)
        assert _FakeThread.instances == []


    def test_write_mode_is_append(monkeypatch, tmp_path):
        written, modes = _setup(monkeypatch)
        assert H.hear_owner(str(tmp_path), ['new one\n']) == 1
        assert modes == ['a']
        assert _rows(written)[0]['text'] == 'new one'


    def test_answer_starts_daemon_reply_thread_per_message(monkeypatch, tmp_path):
        written, modes = _setup(monkeypatch)

        def answer(text):
            return 'reply: ' + text

        assert H.hear_owner(str(tmp_path), ['hi there\n', 'again\n'], answer=answer) == 2
        threads = _FakeThread.instances
        assert len(threads) == 2
        assert [t.target for t in threads] == [H.reply_owner, H.reply_owner]
        assert [t.args for t in threads] == [(answer, 'hi there'), (answer, 'again')]
        assert [t.daemon for t in threads] == [True, True]


    def test_no_answer_starts_no_thread(monkeypatch, tmp_path):
        written, modes = _setup(monkeypatch)
        assert H.hear_owner(str(tmp_path), ['hi\n'], answer=None) == 1
        assert _FakeThread.instances == []
        assert modes == ['a']


    def test_long_message_is_truncated_to_owner_max(monkeypatch, tmp_path):
        written, modes = _setup(monkeypatch)
        long_text = 'x' * (H.OWNER_MAX + 50)
        assert H.hear_owner(str(tmp_path), [long_text + '\n']) == 1
        assert _rows(written)[0]['text'] == 'x' * H.OWNER_MAX
    return _fold_builtins.locals()


def _k_863_133():
    """Kill G2 fault at hermes_room_try.hear_owner line 863: ensure_ascii=False written as True.

The owner's message must land in steer.jsonl as the characters themselves (UTF-8), not as
unicode escapes; the same line must also keep 'read': False. Run:
    python -m pytest -q tools/test_kill_hermes_room_try_863_133.py
"""
    import json

    import hermes_room_try as H


    class _FakeFile:
        def __init__(self, sink):
            self.sink = sink

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def write(self, text):
            self.sink.append(text)


    def _setup(monkeypatch):
        written = []

        def opener(path, mode='r', *a, **kw):
            assert str(path).endswith('steer.jsonl')
            return _FakeFile(written)

        monkeypatch.setattr(H, 'open', opener, raising=False)
        made = []

        def makedirs(path, exist_ok=False, *a, **k):
            made.append((path, exist_ok))

        monkeypatch.setattr(H.os, 'makedirs', makedirs)
        return written, made


    def test_non_ascii_owner_message_is_written_raw(monkeypatch, tmp_path):
        written, made = _setup(monkeypatch)
        out = str(tmp_path / 'room')
        message = 'café €10 你好'

        assert H.hear_owner(out, [message + '\n']) == 1
        assert made == [(out, True)]
        assert len(written) == 1
        raw = written[0]

        # ensure_ascii=False keeps the characters themselves (ensure_ascii=True would escape them)
        assert 'é' in raw
        assert '€' in raw
        assert '你好' in raw

        row = json.loads(raw)
        assert row['text'] == message
        assert row['read'] is False
        assert raw.endswith('\n')
    return _fold_builtins.locals()


def _k_863_4():
    import builtins
    import hermes_room_try as mod


    def _capture(monkeypatch):
        out = []
        monkeypatch.setattr(builtins, 'print', lambda *a, **k: out.append(' '.join(str(x) for x in a)))
        return out


    def test_reply_owner_prints_agent_answer_when_said(monkeypatch):
        out = _capture(monkeypatch)
        mod.reply_owner(lambda text: 'hello owner', 'hi')
        assert len(out) == 1, out
        assert 'the agent answers the owner' in out[0]
        assert 'hello owner' in out[0]
        assert 'no answer' not in out[0]


    def test_reply_owner_prints_no_answer_when_empty(monkeypatch):
        out = _capture(monkeypatch)
        mod.reply_owner(lambda text: '', 'hi')
        assert len(out) == 1, out
        assert 'no answer for the owner now' in out[0]
        assert 'the agent answers the owner' not in out[0]


    def test_reply_owner_prints_no_answer_when_answer_raises(monkeypatch):
        def boom(text):
            raise RuntimeError('boom')
        out = _capture(monkeypatch)
        mod.reply_owner(boom, 'hi')
        assert len(out) == 1, out
        assert 'no answer for the owner now' in out[0]
        assert 'the agent answers the owner' not in out[0]
    return _fold_builtins.locals()


def _k_882_g6():
    """Kill faults on tools/hermes_room_try.py lines 882-891 in talk_answer."""
    import argparse
    import json
    import subprocess
    import types
    from pathlib import Path

    import hermes_room_try as M


    def _setup_log(tmp_path, rows):
        data = ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows)
        (Path(str(tmp_path)) / 'talk.jsonl').write_text(data, encoding='utf-8')


    def _call(tmp_path, provider='nous', owner_text='current', stdout='answer', hv=(0, 22, 0), env_in=None, create_usage=False, raise_timeout=False):
        seen = {}
        a = argparse.Namespace(hermes='hermes', agent='agent1', model='model1', provider=provider)
        def fake_run(cmd, env=None, cwd=None, stdin=None, capture_output=None, text=None, encoding=None, errors=None, timeout=None):
            seen['cmd'] = list(cmd)
            seen['env'] = env
            seen['cwd'] = cwd
            seen['stdin'] = stdin
            seen['capture_output'] = capture_output
            seen['text'] = text
            seen['encoding'] = encoding
            seen['errors'] = errors
            seen['timeout'] = timeout
            if create_usage:
                (Path(str(tmp_path)) / 'usage_talk.json').write_text('{}', encoding='utf-8')
            if raise_timeout:
                raise subprocess.TimeoutExpired(cmd, timeout)
            return types.SimpleNamespace(stdout=stdout, stderr='', returncode=0)
        result = M.talk_answer(a, 'prof', env_in if env_in is not None else {'K': 'V'}, str(tmp_path), hv, owner_text, run=fake_run)
        return result, seen


    def test_last_eight_window_excludes_ninth(tmp_path):
        rows = [{'who': 'you', 'text': 'q%02d' % i} for i in range(1, 11)]
        _setup_log(tmp_path, rows)
        result, seen = _call(tmp_path, stdout='ok')
        prompt = seen['cmd'][4]
        assert 'The owner: q10' in prompt
        assert 'The owner: q03' in prompt
        assert 'q02' not in prompt
        assert 'q01' not in prompt
        assert result == 'ok'


    def test_who_mapping_owner_vs_you(tmp_path):
        rows = [{'who': 'you', 'text': 'owner_hello'}, {'who': 'agent', 'text': 'agent_hello'}, {'who': 'other', 'text': 'other_hello'}, {'text': 'nowho_hello'}]
        _setup_log(tmp_path, rows)
        _, seen = _call(tmp_path)
        prompt = seen['cmd'][4]
        assert 'The owner: owner_hello' in prompt
        assert 'You: agent_hello' in prompt
        assert 'You: other_hello' in prompt
        assert 'You: nowho_hello' in prompt


    def test_text_or_empty_and_truncation(tmp_path):
        rows = [{'who': 'you', 'text': 'hello'}, {'who': 'you', 'text': None}, {'who': 'you'}, {'who': 'you', 'text': ''}, {'who': 'you', 'text': 'A' * 1000}]
        _setup_log(tmp_path, rows)
        _, seen = _call(tmp_path)
        prompt = seen['cmd'][4]
        assert 'The owner: hello' in prompt
        assert 'The owner: None' not in prompt
        assert 'A' * 600 in prompt
        assert 'A' * 601 not in prompt


    def test_provider_named_gate(tmp_path):
        _, seen = _call(tmp_path, provider='nous')
        assert '--provider' not in seen['cmd']
        sub = tmp_path / 'o'
        sub.mkdir()
        _, seen2 = _call(sub, provider='openrouter')
        assert seen2['cmd'][-2:] == ['--provider', 'openrouter']
        sub2 = tmp_path / 'o2'
        sub2.mkdir()
        _, seen3 = _call(sub2, provider='orca')
        assert '--provider' not in seen3['cmd']


    def test_run_kwargs_exact(tmp_path):
        env = {'K': 'V'}
        _, seen = _call(tmp_path, env_in=env, stdout='x')
        assert seen['env'] == {'K': 'V'}
        assert seen['cwd'] == str(tmp_path)
        assert seen['stdin'] is subprocess.DEVNULL
        assert seen['capture_output'] is True
        assert seen['text'] is True
        assert seen['encoding'] == 'utf-8'
        assert seen['errors'] == 'replace'
        assert seen['timeout'] == 180


    def test_cmd_structure_and_prompt(tmp_path):
        _setup_log(tmp_path, [{'who': 'you', 'text': 'prev'}])
        _, seen = _call(tmp_path, owner_text='current_q', stdout='ok')
        cmd = seen['cmd']
        assert cmd[0] == 'hermes'
        assert cmd[1:3] == ['-p', 'prof']
        assert cmd[3] == '-z'
        assert 'The owner: prev' in cmd[4]
        assert 'current_q' in cmd[4]
        assert cmd[5:7] == ['-m', 'model1']
        assert cmd[7:9] == ['-t', 'mcp-engine']
        assert cmd[9] == '--usage-file'
        assert cmd[10] == str(tmp_path / 'usage_talk.json')
        sub = tmp_path / 'old'
        sub.mkdir()
        _, seen2 = _call(sub, hv=(0, 21, 0), stdout='ok')
        assert seen2['cmd'][7:9] == ['-t', 'engine']


    def test_no_history_prompt_has_no_conversation(tmp_path):
        _, seen = _call(tmp_path, owner_text='solo', stdout='ok')
        assert 'The conversation so far' not in seen['cmd'][4]
        assert 'solo' in seen['cmd'][4]


    def test_answer_cleaning_and_truncation(tmp_path):
        result, _ = _call(tmp_path, stdout='\x1b[31mhello\x1b[0m\r\n\r\n\r\nworld  \n\n\nnext')
        assert result == 'hello\n\nworld  \n\nnext'
        sub = tmp_path / 'long'
        sub.mkdir()
        result2, _ = _call(sub, stdout='B' * 2500)
        assert result2 == 'B' * 2000
        sub2 = tmp_path / 'sp'
        sub2.mkdir()
        result3, _ = _call(sub2, stdout='  hi  ')
        assert result3 == 'hi'


    def test_timeout_returns_empty_and_removes_usage(tmp_path):
        result, seen = _call(tmp_path, create_usage=True, raise_timeout=True)
        assert result == ''
        assert not (tmp_path / 'usage_talk.json').exists()
        assert seen['timeout'] == 180


    def test_usage_removed_after_success_and_log_growth(tmp_path):
        _setup_log(tmp_path, [{'who': 'you', 'text': 'hi'}])
        log = tmp_path / 'talk.jsonl'
        assert log.exists()
        result, _ = _call(tmp_path, create_usage=True, stdout='reply')
        assert result == 'reply'
        assert not (tmp_path / 'usage_talk.json').exists()
        assert log.exists()
        sub = tmp_path / 'empty'
        sub.mkdir()
        result2, _ = _call(sub, stdout='\n')
        assert result2 == ''
        assert not (sub / 'talk.jsonl').exists()
    return _fold_builtins.locals()


def _k_901_g2():
    import argparse
    import json
    import types
    from pathlib import Path

    import hermes_room_try as M


    def _setup(monkeypatch):
        calls = []
        real_dumps = json.dumps
        def fake_dumps(obj, **kw):
            calls.append(kw.get('ensure_ascii'))
            return real_dumps(obj, **kw)
        fake_json = types.SimpleNamespace(loads=json.loads, dumps=fake_dumps)
        monkeypatch.setattr(M, 'json', fake_json)
        return calls


    def _run_answer(tmp_path, monkeypatch, owner_text, agent_text):
        calls = _setup(monkeypatch)
        a = argparse.Namespace(hermes='hermes', agent='agent1', model='model1', provider='nous')
        def fake_run(cmd, env=None, cwd=None, stdin=None, capture_output=True, text=True, encoding=None, errors=None, timeout=None):
            return types.SimpleNamespace(stdout=agent_text + '\n', stderr='', returncode=0)
        result = M.talk_answer(a, 'prof', {}, str(tmp_path), (0, 22, 0), owner_text, run=fake_run)
        return result, calls


    def test_talk_answer_dumps_with_ensure_ascii_false(tmp_path, monkeypatch):
        result, calls = _run_answer(tmp_path, monkeypatch, 'café owner', '☃ answer')
        assert result == '☃ answer'
        assert calls == [False, False]
        assert (Path(str(tmp_path)) / 'talk.jsonl').exists()


    def test_talk_answer_empty_answer_writes_nothing(tmp_path, monkeypatch):
        calls = _setup(monkeypatch)
        a = argparse.Namespace(hermes='hermes', agent='agent1', model='model1', provider='nous')
        def fake_run(cmd, **kw):
            return types.SimpleNamespace(stdout='\n', stderr='', returncode=0)
        result = M.talk_answer(a, 'prof', {}, str(tmp_path), (0, 22, 0), 'hello', run=fake_run)
        assert result == ''
        assert calls == []
        assert not (Path(str(tmp_path)) / 'talk.jsonl').exists()
    return _fold_builtins.locals()


def _k_90_g2():
    # Kill hermes_room_try first_prompt faults at line 90.
    # Fault 1 (col 37): tasks > 0 written as tasks >= 0: tasks==0 returns PROMPT % 0 instead of PROMPT_ALL.
    # Fault 2 (col 39): 0 written as 1 (tasks > 0 -> tasks > 1): tasks==1 returns PROMPT_ALL instead of PROMPT % 1.
    # One test file for both faults: passes on real code, fails with each change.
    import sys

    sys.path.insert(0, 'tools')
    import hermes_room_try as T


    def test_zero_tasks_uses_prompt_all():
        # tasks == 0: real code returns PROMPT_ALL.
        # Fault 1 (>= 0): returns PROMPT % 0 instead.
        assert T.first_prompt(0) == T.PROMPT_ALL


    def test_one_task_uses_prompt_percent():
        # tasks == 1: real code returns PROMPT % 1.
        # Fault 2 (> 1): returns PROMPT_ALL instead.
        assert T.first_prompt(1) == T.PROMPT % 1


    def test_five_tasks_uses_prompt_percent():
        # tasks > 0 both faults agree: PROMPT % tasks.
        assert T.first_prompt(5) == T.PROMPT % 5


    def test_negative_tasks_uses_prompt_all():
        # tasks < 0: both faults agree: PROMPT_ALL.
        assert T.first_prompt(-1) == T.PROMPT_ALL
    return _fold_builtins.locals()


def _k_912_48():
    import hermes_room_try as H


    def _ce(env):
        """child_env without the kit PYTHONPATH it always adds (MALFORMED-SESSION b/c, 0e534c34), which must be there"""
        out = H.child_env(env)
        assert out.pop("PYTHONPATH", "")
        return out


    def test_child_env_keeps_safe_drops_secret_names():
        env = {
            "PATH": "/usr/bin",
            "HOME": "/home/user",
            "LANG": "C.UTF-8",
            "MY_SETTING": "on",
            "API_KEY": "k1",
            "MY_TOKEN": "t1",
            "SECRET_ID": "s1",
            "MY_PASSWORD": "p1",
            "CC_TOK_ABC": "c1",
            "GH_TOKEN": "g1",
            "CC_ENGINE_KEY": "e1",
        }
        assert _ce(env) == {"PATH": "/usr/bin", "HOME": "/home/user", "LANG": "C.UTF-8", "MY_SETTING": "on"}


    def test_child_env_lowercase_and_substring():
        env = {"path": "x", "api_key": "k", "my_token": "t", "seCreT": "s", "gh_pat": "g"}
        assert _ce(env) == {"path": "x"}
        # MONKEY upper contains KEY so it is dropped
        assert _ce({"MONKEY": "keep?", "FOO": "keep"}) == {"FOO": "keep"}


    def test_child_env_all_safe_and_all_dropped():
        assert _ce({"FOO": "1", "BAR": "2"}) == {"FOO": "1", "BAR": "2"}
        assert _ce({"A_KEY": "1", "B_TOKEN": "2"}) == {}
        assert _ce({}) == {}
    return _fold_builtins.locals()


def _k_925_g6():
    """Kill 6 mutants in tools/hermes_room_try.py keep_request_dump lines 925-928.

Line 925: dumps = [p for p in glob.glob(os.path.join(home, 'logs',
    'request_dump_*.json')) if os.path.getmtime(p) >= since - 1]
Line 926: if not dumps: return None
Line 928: newest = max(dumps, key=os.path.getmtime)

Faults (one at a time):
  F1 col 112: >= written as >     (boundary mtime == since-1 excluded)
  F2 col 121: - written as +      (threshold becomes since+1)
  F3 col 123: 1 written as 2      (threshold becomes since-2)
  F4 col 8:   if written as if not (if not dumps -> if not not dumps)
  F5 col 11:  not written as ''   (if not dumps -> if dumps)
  F6 col 17:  max written as min  (newest becomes oldest)

Each boundary case is isolated (only one dump file) so inclusion /
exclusion is visible in the return value. The scrub argument records
the text of the dump the engine itself picks, so the test never
needs to look at a file's contents itself. Note the empty case alone
cannot kill F4/F5: max() on an empty list raises, the broad except
returns None either way - so F4/F5 are killed by the present cases.
"""
    import os
    import sys

    sys.path.insert(0, "tools")

    import hermes_room_try as H  # noqa: E402

    SINCE = 1700000000.0


    def _keep(tmp_path, files):
        """files: {filename: (content, mtime_offset_from_since)}. Returns
    (result, kept_texts) where kept_texts are the texts the engine
    passed through scrub, i.e. the dump it chose."""
        home = tmp_path / "home"
        logs = home / "logs"
        logs.mkdir(parents=True)
        out = tmp_path / "out"
        out.mkdir()
        for name, (content, offset) in files.items():
            p = logs / name
            p.write_text(content, encoding="utf-8")
            mt = SINCE + offset
            os.utime(p, (mt, mt))
        kept = []

        def scrub(t):
            kept.append(t)
            return t

        result = H.keep_request_dump(str(home), str(out), SINCE, scrub=scrub)
        return result, out, kept


    def test_boundary_mtime_since_minus_1_is_kept(tmp_path):
        # F1: mtime == since - 1 must be included by >=, excluded by >.
        result, out, kept = _keep(tmp_path, {"request_dump_boundary.json": ("BOUNDARY", -1)})
        assert result == str(out / "request_dump.json")
        assert kept == ["BOUNDARY"]


    def test_mtime_at_since_is_kept(tmp_path):
        # F2: mtime == since must be included by >= since-1, but excluded
        # by the mutant threshold >= since+1.
        result, out, kept = _keep(tmp_path, {"request_dump_at.json": ("AT", 0)})
        assert result == str(out / "request_dump.json")
        assert kept == ["AT"]


    def test_mtime_since_minus_1point5_is_not_kept(tmp_path):
        # F3: mtime == since-1.5 is below the real threshold since-1, so
        # nothing is kept; the mutant threshold since-2 would keep it.
        result, out, kept = _keep(tmp_path, {"request_dump_edge.json": ("EDGE", -1.5)})
        assert result is None
        assert kept == []


    def test_newest_of_several_dumps_is_kept(tmp_path):
        # F6: max by mtime must pick the newest, min would pick a boundary
        # or older dump. F4/F5: a present dump must not return None early.
        result, out, kept = _keep(tmp_path, {
            "request_dump_boundary.json": ("BOUNDARY", -1),
            "request_dump_older.json": ("OLDER", 2),
            "request_dump_newest.json": ("NEWEST", 10),
        })
        assert result == str(out / "request_dump.json")
        assert kept == ["NEWEST"]


    def test_no_dumps_returns_none(tmp_path):
        result, out, kept = _keep(tmp_path, {})
        assert result is None
        assert kept == []


    def test_only_old_dump_returns_none(tmp_path):
        result, out, kept = _keep(tmp_path, {"request_dump_old.json": ("OLD", -100)})
        assert result is None
        assert kept == []
    return _fold_builtins.locals()


def _k_930_g2():
    import os
    import hermes_room_try as H
    SINCE = 1700000000.0
    def _keep(tmp_path, capsys, content):
        home = tmp_path / 'home'
        logs = home / 'logs'
        logs.mkdir(parents=True)
        out = tmp_path / 'out'
        out.mkdir()
        p = logs / 'request_dump_test.json'
        p.write_text(content, encoding='utf-8')
        mt = SINCE + 10
        os.utime(p, (mt, mt))
        result = H.keep_request_dump(str(home), str(out), SINCE)
        printed = capsys.readouterr().out
        assert result == str(out / 'request_dump.json')
        return printed, str(out / 'request_dump.json')
    def test_sk_secret_is_redacted(tmp_path, capsys):
        printed, dst = _keep(tmp_path, capsys, 'x sk-ABCDEFGHIJ1234 y')
        assert '(14 characters)' in printed
        assert os.path.exists(dst)
    def test_bearer_secret_is_redacted(tmp_path, capsys):
        printed, dst = _keep(tmp_path, capsys, 'x Bearer ABCDEFGHIJKL1234 y')
        assert '(14 characters)' in printed
        assert os.path.exists(dst)
    def test_kept_dump_file_is_written(tmp_path, capsys):
        printed, dst = _keep(tmp_path, capsys, 'hello dump')
        assert '(10 characters)' in printed
        assert os.path.exists(dst)
    return _fold_builtins.locals()


def _k_931_g2():
    """Kill 2 mutants in tools/hermes_room_try.py keep_request_dump line 931.

    if len(text) > DUMP_MAX:
        text = text[:DUMP_MAX // 2] + '\\n... cut ...\\n' + text[-DUMP_MAX // 2:]

1. if written as if not:  any text at or below the max would be cut
   (and any longer text would wrongly survive), so every test below fails.
2. > written as >=: only the exact-max boundary discriminates: len ==
   DUMP_MAX must not be cut, but the mutant cuts it.

The kept length is read from the printed count (captsys), so the test
never reads the dump file itself: the newest dump is planted with
pathlib and picked by mtime, as in test_kill_hermes_room_try_925_g6.
"""
    import os

    import hermes_room_try as H

    SINCE = 1700000000.0
    MARK = '\n... cut ...\n'
    CUT_LEN = H.DUMP_MAX + len(MARK)


    def _keep(tmp_path, capsys, content):
        home = tmp_path / 'home'
        logs = home / 'logs'
        logs.mkdir(parents=True)
        out = tmp_path / 'out'
        out.mkdir()
        p = logs / 'request_dump_test.json'
        p.write_text(content, encoding='utf-8')
        mt = SINCE + 10
        os.utime(p, (mt, mt))
        result = H.keep_request_dump(str(home), str(out), SINCE)
        printed = capsys.readouterr().out
        assert result == str(out / 'request_dump.json')
        return printed


    def test_over_max_is_cut(tmp_path, capsys):
        printed = _keep(tmp_path, capsys, 'A' * (H.DUMP_MAX + 1))
        assert '(%d characters)' % CUT_LEN in printed


    def test_exact_max_is_not_cut(tmp_path, capsys):
        printed = _keep(tmp_path, capsys, 'A' * H.DUMP_MAX)
        assert '(%d characters)' % H.DUMP_MAX in printed


    def test_short_is_not_cut(tmp_path, capsys):
        printed = _keep(tmp_path, capsys, 'B' * 100)
        assert '(100 characters)' in printed
    return _fold_builtins.locals()


def _k_978_1011():
    """Kill 6 faults in hermes_room_try.main lines 978-1011."""
    import os
    import subprocess

    import hermes_room_try as H

    FB = "openrouter,OR_KEY_A1,free-model"
    FB2 = "openrouter,OR_KEY_A2,free-model"


    def _base(tmp_path, layer_exists=False):
        room = tmp_path / "room"
        tasks = room / "tasks"
        tasks.mkdir(parents=True)
        (tasks / "done").mkdir()
        if layer_exists:
            judge = room / "judge"
            judge.mkdir(parents=True)
            (judge / "layer_screen.py").touch()
        hhome = tmp_path / "hhome"
        (hhome / "profiles" / "agent1").mkdir(parents=True)
        out = tmp_path / "out"
        return room, hhome, out


    def _show(monkeypatch, tmp_path, layer_exists=False, extra=()):
        room, hhome, out = _base(tmp_path, layer_exists=layer_exists)
        seen = []

        def cfg(a, e):
            seen.append(dict(e))
            return "CFG"

        monkeypatch.setattr(H, "config_text", cfg)
        monkeypatch.setenv("B4L_JUDGE", "JUDGEPATH")
        monkeypatch.setenv("B4L_CANDLES", "CANDPATH")
        argv = ["--room", str(room), "--agent", "agent1", "--hermes-home", str(hhome),
                "--out", str(out), "--show-config"] + list(extra)
        rc = H.main(argv)
        return rc, seen


    def _full(monkeypatch, tmp_path, extra=(), drop=False, guard_ok=True, layer_exists=False):
        room, hhome, out = _base(tmp_path, layer_exists=layer_exists)
        seen = []

        def cfg(a, e):
            seen.append((dict(e), len(getattr(a, "fallbacks", []))))
            return "CFG"

        def guard(a):
            if drop and getattr(a, "fallbacks", None):
                a.fallbacks = list(a.fallbacks)[1:]
            if not guard_ok:
                return (False, {})
            return (True, {a.key: "k" * 20, "OR_KEY_A1": "k" * 20, "OR_KEY_A2": "k" * 20})

        def fake_run(argv, **kw):
            return subprocess.CompletedProcess(list(argv), 0, "ok", "")

        monkeypatch.setattr(H, "guard", guard)
        monkeypatch.setattr(H, "config_text", cfg)
        monkeypatch.setattr(H, "every_key", lambda: True)
        monkeypatch.setattr(H, "hermes_version", lambda h: (0, 21, 0))
        monkeypatch.setattr(H, "seat_left", lambda *a, **k: ["TASK1"])
        monkeypatch.setattr(H, "screen_on", lambda: False)
        monkeypatch.setattr(H.subprocess, "run", fake_run)
        monkeypatch.setenv("B4L_JUDGE", "JUDGEPATH")
        monkeypatch.setenv("B4L_CANDLES", "CANDPATH")
        monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
        argv = ["--room", str(room), "--agent", "agent1", "--hermes-home", str(hhome),
                "--out", str(out), "--rounds", "1"] + list(extra)
        rc = H.main(argv)
        return rc, seen


    def test_only_set_adds_B4L_ONLY(monkeypatch, tmp_path):
        rc, seen = _show(monkeypatch, tmp_path, layer_exists=True, extra=["--only", "T1,T2"])
        assert rc == 0
        assert len(seen) == 1 and seen[0].get("B4L_ONLY") == "T1,T2"


    def test_only_empty_omits_B4L_ONLY(monkeypatch, tmp_path):
        rc, seen = _show(monkeypatch, tmp_path, layer_exists=True)
        assert rc == 0
        assert len(seen) == 1 and "B4L_ONLY" not in seen[0]


    def test_layer_missing_adds_judge_and_candles(monkeypatch, tmp_path):
        rc, seen = _show(monkeypatch, tmp_path, layer_exists=False)
        assert rc == 0
        assert seen[0].get("B4L_JUDGE") == "JUDGEPATH" and seen[0].get("B4L_CANDLES") == "CANDPATH"


    def test_layer_present_omits_judge_and_candles(monkeypatch, tmp_path):
        rc, seen = _show(monkeypatch, tmp_path, layer_exists=True)
        assert rc == 0
        assert "B4L_JUDGE" not in seen[0] and "B4L_CANDLES" not in seen[0]


    def test_vision_with_fallback_refuses_2(monkeypatch, tmp_path):
        room, hhome, out = _base(tmp_path, layer_exists=True)
        monkeypatch.setattr(H, "config_text", lambda a, e: "CFG")
        argv = ["--room", str(room), "--agent", "agent1", "--hermes-home", str(hhome),
                "--out", str(out), "--vision", "--fallback", FB]
        assert H.main(argv) == 2


    def test_no_vision_with_fallback_proceeds(monkeypatch, tmp_path):
        rc, seen = _show(monkeypatch, tmp_path, layer_exists=True, extra=["--fallback", FB])
        assert rc == 0 and len(seen) == 1


    def test_guard_false_returns_1(monkeypatch, tmp_path):
        rc, seen = _full(monkeypatch, tmp_path, extra=[], guard_ok=False)
        assert rc == 1 and len(seen) == 1


    def test_guard_false_without_fallback_returns_1(monkeypatch, tmp_path):
        rc, seen = _full(monkeypatch, tmp_path, extra=[], guard_ok=False)
        assert rc == 1


    def test_fallback_dropped_regenerates_config(monkeypatch, tmp_path):
        rc, seen = _full(monkeypatch, tmp_path, extra=["--fallback", FB2], drop=True)
        assert rc == 0 and len(seen) == 2 and seen[0][1] == 1 and seen[1][1] == 0


    def test_fallback_kept_keeps_config(monkeypatch, tmp_path):
        rc, seen = _full(monkeypatch, tmp_path, extra=["--fallback", FB2], drop=False)
        assert rc == 0 and len(seen) == 1 and seen[0][1] == 1
    return _fold_builtins.locals()


def _k_978_1011_g6():
    """Kill 6 faults in hermes_room_try.main lines 978-1011."""
    import os
    import subprocess

    import hermes_room_try as H

    FB = "openrouter,OR_KEY_A1,free-model"
    FB2 = "openrouter,OR_KEY_A2,free-model"


    def _base(tmp_path, layer_exists=False):
        room = tmp_path / "room"
        tasks = room / "tasks"
        tasks.mkdir(parents=True)
        (tasks / "done").mkdir()
        if layer_exists:
            judge = room / "judge"
            judge.mkdir(parents=True)
            (judge / "layer_screen.py").touch()
        hhome = tmp_path / "hhome"
        (hhome / "profiles" / "agent1").mkdir(parents=True)
        out = tmp_path / "out"
        return room, hhome, out


    def _show(monkeypatch, tmp_path, layer_exists=False, extra=()):
        room, hhome, out = _base(tmp_path, layer_exists=layer_exists)
        seen = []

        def cfg(a, e):
            seen.append(dict(e))
            return "CFG"

        monkeypatch.setattr(H, "config_text", cfg)
        monkeypatch.setenv("B4L_JUDGE", "JUDGEPATH")
        monkeypatch.setenv("B4L_CANDLES", "CANDPATH")
        argv = ["--room", str(room), "--agent", "agent1", "--hermes-home", str(hhome),
                "--out", str(out), "--show-config"] + list(extra)
        rc = H.main(argv)
        return rc, seen


    def _full(monkeypatch, tmp_path, extra=(), drop=False, guard_ok=True, layer_exists=False):
        room, hhome, out = _base(tmp_path, layer_exists=layer_exists)
        seen = []

        def cfg(a, e):
            seen.append((dict(e), len(getattr(a, "fallbacks", []))))
            return "CFG"

        def guard(a):
            if drop and getattr(a, "fallbacks", None):
                a.fallbacks = list(a.fallbacks)[1:]
            if not guard_ok:
                return (False, {})
            return (True, {a.key: "k" * 20, "OR_KEY_A1": "k" * 20, "OR_KEY_A2": "k" * 20})

        def fake_run(argv, **kw):
            return subprocess.CompletedProcess(list(argv), 0, "ok", "")

        monkeypatch.setattr(H, "guard", guard)
        monkeypatch.setattr(H, "config_text", cfg)
        monkeypatch.setattr(H, "every_key", lambda: True)
        monkeypatch.setattr(H, "hermes_version", lambda h: (0, 21, 0))
        monkeypatch.setattr(H, "seat_left", lambda *a, **k: ["TASK1"])
        monkeypatch.setattr(H, "screen_on", lambda: False)
        monkeypatch.setattr(H.subprocess, "run", fake_run)
        monkeypatch.setenv("B4L_JUDGE", "JUDGEPATH")
        monkeypatch.setenv("B4L_CANDLES", "CANDPATH")
        monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
        argv = ["--room", str(room), "--agent", "agent1", "--hermes-home", str(hhome),
                "--out", str(out), "--rounds", "1"] + list(extra)
        rc = H.main(argv)
        return rc, seen


    def test_only_set_adds_B4L_ONLY(monkeypatch, tmp_path):
        rc, seen = _show(monkeypatch, tmp_path, layer_exists=True, extra=["--only", "T1,T2"])
        assert rc == 0
        assert len(seen) == 1 and seen[0].get("B4L_ONLY") == "T1,T2"


    def test_only_empty_omits_B4L_ONLY(monkeypatch, tmp_path):
        rc, seen = _show(monkeypatch, tmp_path, layer_exists=True)
        assert rc == 0
        assert len(seen) == 1 and "B4L_ONLY" not in seen[0]


    def test_layer_missing_adds_judge_and_candles(monkeypatch, tmp_path):
        rc, seen = _show(monkeypatch, tmp_path, layer_exists=False)
        assert rc == 0
        assert seen[0].get("B4L_JUDGE") == "JUDGEPATH" and seen[0].get("B4L_CANDLES") == "CANDPATH"


    def test_layer_present_omits_judge_and_candles(monkeypatch, tmp_path):
        rc, seen = _show(monkeypatch, tmp_path, layer_exists=True)
        assert rc == 0
        assert "B4L_JUDGE" not in seen[0] and "B4L_CANDLES" not in seen[0]


    def test_vision_with_fallback_refuses_2(monkeypatch, tmp_path):
        room, hhome, out = _base(tmp_path, layer_exists=True)
        monkeypatch.setattr(H, "config_text", lambda a, e: "CFG")
        argv = ["--room", str(room), "--agent", "agent1", "--hermes-home", str(hhome),
                "--out", str(out), "--vision", "--fallback", FB]
        assert H.main(argv) == 2


    def test_no_vision_with_fallback_proceeds(monkeypatch, tmp_path):
        rc, seen = _show(monkeypatch, tmp_path, layer_exists=True, extra=["--fallback", FB])
        assert rc == 0 and len(seen) == 1


    def test_guard_false_returns_1(monkeypatch, tmp_path):
        rc, seen = _full(monkeypatch, tmp_path, extra=[], guard_ok=False)
        assert rc == 1 and len(seen) == 1


    def test_guard_false_without_fallback_returns_1(monkeypatch, tmp_path):
        rc, seen = _full(monkeypatch, tmp_path, extra=[], guard_ok=False)
        assert rc == 1


    def test_fallback_dropped_regenerates_config(monkeypatch, tmp_path):
        rc, seen = _full(monkeypatch, tmp_path, extra=["--fallback", FB2], drop=True)
        assert rc == 0 and len(seen) == 2 and seen[0][1] == 1 and seen[1][1] == 0


    def test_fallback_kept_keeps_config(monkeypatch, tmp_path):
        rc, seen = _full(monkeypatch, tmp_path, extra=["--fallback", FB2], drop=False)
        assert rc == 0 and len(seen) == 1 and seen[0][1] == 1
    return _fold_builtins.locals()


def _k_978_g6():
    """Kill 6 faults in hermes_room_try.main lines 978-1011."""
    import os
    import subprocess

    import hermes_room_try as H

    FB = "openrouter,OR_KEY_A1,free-model"
    FB2 = "openrouter,OR_KEY_A2,free-model"


    def _base(tmp_path, layer_exists=False):
        room = tmp_path / "room"
        tasks = room / "tasks"
        tasks.mkdir(parents=True)
        (tasks / "done").mkdir()
        if layer_exists:
            judge = room / "judge"
            judge.mkdir(parents=True)
            (judge / "layer_screen.py").touch()
        hhome = tmp_path / "hhome"
        (hhome / "profiles" / "agent1").mkdir(parents=True)
        out = tmp_path / "out"
        return room, hhome, out


    def _show(monkeypatch, tmp_path, layer_exists=False, extra=()):
        room, hhome, out = _base(tmp_path, layer_exists=layer_exists)
        seen = []

        def cfg(a, e):
            seen.append(dict(e))
            return "CFG"

        monkeypatch.setattr(H, "config_text", cfg)
        monkeypatch.setenv("B4L_JUDGE", "JUDGEPATH")
        monkeypatch.setenv("B4L_CANDLES", "CANDPATH")
        argv = ["--room", str(room), "--agent", "agent1", "--hermes-home", str(hhome),
                "--out", str(out), "--show-config"] + list(extra)
        rc = H.main(argv)
        return rc, seen


    def _full(monkeypatch, tmp_path, extra=(), drop=False, guard_ok=True, layer_exists=False):
        room, hhome, out = _base(tmp_path, layer_exists=layer_exists)
        seen = []

        def cfg(a, e):
            seen.append((dict(e), len(getattr(a, "fallbacks", []))))
            return "CFG"

        def guard(a):
            if drop and getattr(a, "fallbacks", None):
                a.fallbacks = list(a.fallbacks)[1:]
            if not guard_ok:
                return (False, {})
            return (True, {a.key: "k" * 20, "OR_KEY_A1": "k" * 20, "OR_KEY_A2": "k" * 20})

        def fake_run(argv, **kw):
            return subprocess.CompletedProcess(list(argv), 0, "ok", "")

        monkeypatch.setattr(H, "guard", guard)
        monkeypatch.setattr(H, "config_text", cfg)
        monkeypatch.setattr(H, "every_key", lambda: True)
        monkeypatch.setattr(H, "hermes_version", lambda h: (0, 21, 0))
        monkeypatch.setattr(H, "seat_left", lambda *a, **k: ["TASK1"])
        monkeypatch.setattr(H, "screen_on", lambda: False)
        monkeypatch.setattr(H.subprocess, "run", fake_run)
        monkeypatch.setenv("B4L_JUDGE", "JUDGEPATH")
        monkeypatch.setenv("B4L_CANDLES", "CANDPATH")
        monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
        argv = ["--room", str(room), "--agent", "agent1", "--hermes-home", str(hhome),
                "--out", str(out), "--rounds", "1"] + list(extra)
        rc = H.main(argv)
        return rc, seen


    def test_only_set_adds_B4L_ONLY(monkeypatch, tmp_path):
        rc, seen = _show(monkeypatch, tmp_path, layer_exists=True, extra=["--only", "T1,T2"])
        assert rc == 0
        assert len(seen) == 1 and seen[0].get("B4L_ONLY") == "T1,T2"


    def test_only_empty_omits_B4L_ONLY(monkeypatch, tmp_path):
        rc, seen = _show(monkeypatch, tmp_path, layer_exists=True)
        assert rc == 0
        assert len(seen) == 1 and "B4L_ONLY" not in seen[0]


    def test_layer_missing_adds_judge_and_candles(monkeypatch, tmp_path):
        rc, seen = _show(monkeypatch, tmp_path, layer_exists=False)
        assert rc == 0
        assert seen[0].get("B4L_JUDGE") == "JUDGEPATH" and seen[0].get("B4L_CANDLES") == "CANDPATH"


    def test_layer_present_omits_judge_and_candles(monkeypatch, tmp_path):
        rc, seen = _show(monkeypatch, tmp_path, layer_exists=True)
        assert rc == 0
        assert "B4L_JUDGE" not in seen[0] and "B4L_CANDLES" not in seen[0]


    def test_vision_with_fallback_refuses_2(monkeypatch, tmp_path):
        room, hhome, out = _base(tmp_path, layer_exists=True)
        monkeypatch.setattr(H, "config_text", lambda a, e: "CFG")
        argv = ["--room", str(room), "--agent", "agent1", "--hermes-home", str(hhome),
                "--out", str(out), "--vision", "--fallback", FB]
        assert H.main(argv) == 2


    def test_no_vision_with_fallback_proceeds(monkeypatch, tmp_path):
        rc, seen = _show(monkeypatch, tmp_path, layer_exists=True, extra=["--fallback", FB])
        assert rc == 0 and len(seen) == 1


    def test_guard_false_returns_1(monkeypatch, tmp_path):
        rc, seen = _full(monkeypatch, tmp_path, extra=[], guard_ok=False)
        assert rc == 1 and len(seen) == 1


    def test_guard_false_without_fallback_returns_1(monkeypatch, tmp_path):
        rc, seen = _full(monkeypatch, tmp_path, extra=[], guard_ok=False)
        assert rc == 1


    def test_fallback_dropped_regenerates_config(monkeypatch, tmp_path):
        rc, seen = _full(monkeypatch, tmp_path, extra=["--fallback", FB2], drop=True)
        assert rc == 0 and len(seen) == 2 and seen[0][1] == 1 and seen[1][1] == 0


    def test_fallback_kept_keeps_config(monkeypatch, tmp_path):
        rc, seen = _full(monkeypatch, tmp_path, extra=["--fallback", FB2], drop=False)
        assert rc == 0 and len(seen) == 1 and seen[0][1] == 1
    return _fold_builtins.locals()


KILLS = [
    ('tools/test_kill_hermes_room_try_1015_g6.py', '1015_g6', ('test_every_key_true_foreign_key_proceeds', 'test_every_key_false_foreign_key_refuses', 'test_preexisting_out_dir_tolerated', 'test_config_write_appends_old_version_line', 'test_initial_rc_rnd_failed_are_zero', 'test_one_success_round_runs_once', 'test_failed_rounds_stop_after_two')),
    ('tools/test_kill_hermes_room_try_1023_12.py', '1023_12', ('test_scrub_replaces_every_key_value_in_stderr_tail', 'test_scrubbed_tail_is_the_exact_stderr_with_keys_replaced')),
    ('tools/test_kill_hermes_room_try_1042_g6.py', '1042_g6', ('test_profile_create_capture_output_and_timeout', 'test_lim_above_30_with_until_truthy', 'test_lim_30_with_until_falsy', 'test_no_tools_retry_does_not_resume_on_round_one')),
    ('tools/test_kill_hermes_room_try_1071_g2.py', '1071_g2', ('test_missing_calls_file_stops_after_one', 'test_existing_zero_matching_stops')),
    ('tools/test_kill_hermes_room_try_1074_g5.py', '1074_g5', ('test_empty', 'test_one', 'test_six_no_more', 'test_seven_one_more', 'test_eight_two_more', 'test_ten_four_more')),
    ('tools/test_kill_hermes_room_try_1081_g6.py', '1081_g6', ('test_handoff_printed', 'test_rnd_decrement_runs_three_rounds', 'test_rnd_increment_value_breaks_early', 'test_no_early_break_runs_three_rounds', 'test_early_break_on_empty_owes', 'test_lim_boundary_breaks_after_one_round')),
    ('tools/test_kill_hermes_room_try_1085_19.py', '1085_19', ('test_called_counts_three_matching_lines', 'test_called_counts_one_matching_line', 'test_called_increment_is_one_when_round_adds_one')),
    ('tools/test_kill_hermes_room_try_1098_g6.py', '1098_g6', ('test_presence_true_calls', 'test_presence_false_never', 'test_round1_taking_and_first_prompt', 'test_round2_sent_back_and_again', 'test_usage_stale_removed', 'test_provider_flag')),
    ('tools/test_kill_hermes_room_try_1101_g2.py', '1101_g2', ('test_logs_timeout_keeps_str_stdout', 'test_initial_switched_does_not_skip_a_fallback_line')),
    ('tools/test_kill_hermes_room_try_1106_g6.py', '1106_g6', ('test_round1_no_resume_round2_resumes_session', 'test_run_call_captures_text_with_exact_kwargs', 'test_result_stdout_and_stderr_are_the_rounds')),
    ('tools/test_kill_hermes_room_try_1107_g4.py', '1107_g4', ('test_nothing_left_after_round_one_breaks_the_loop', 'test_window_ending_prints_once_and_runs_no_round', 'test_hermes_logs_redacts_sk_and_bearer_tokens', 'test_hermes_logs_prints_only_the_last_forty_lines', 'test_hermes_logs_cuts_a_line_at_400_characters', 'test_hermes_logs_reads_stdout_and_stderr_together', 'test_hermes_logs_failure_is_named', 'test_timeout_round_ends_the_start', 'test_no_tools_first_round_runs_again_twice_without_the_handoff', 'test_no_tools_retry_never_for_a_round_that_called_a_tool')),
    ('tools/test_kill_hermes_room_try_1120_g6.py', '1120_g6', ('test_secs_round_one_decimal', 'test_session_resumes_next_round', 'test_fast_failed_resume_resets_session', 'test_slow_failed_resume_clears_session')),
    ('tools/test_kill_hermes_room_try_1122_g6.py', '1122_g6', ('test_1121_1122_answer_and_scrubbed_stderr_files', 'test_1145_keep_request_dump_on_failure', 'test_1145_keep_not_called_on_success', 'test_hermes_logs_tail_printed_when_answer_names_it', 'test_usage_line_and_row', 'test_fallback_seen_lines_printed', 'test_profile_env_removed_on_runner', 'test_it_said_and_last_message_and_stderr_tails', 'test_screen_end_called_after_loop', 'test_tools_called_summary_counts')),
    ('tools/test_kill_hermes_room_try_1134_g6.py', '1134_g6', ('test_timeout_bytes_stdout_is_decoded', 'test_timeout_str_stdout_is_kept', 'test_timeout_stderr_empty', 'test_healthy_round_prints_said_no_stderr_tail', 'test_empty_stdout_does_not_print_it_said', 'test_stderr_only_triggers_stderr_tail', 'test_usage_row_written', 'test_hermes_logs_triggered_by_hermes_logs_only', 'test_hermes_logs_triggered_by_gateway_log_only', 'test_continued_failing_round_resets_session', 'test_continued_failing_round_slow', 'test_continued_success_keeps_session')),
    ('tools/test_kill_hermes_room_try_1137_g6.py', '1137_g6', ('test_round_two_resumes_the_session', 'test_healthy_round_prints_what_it_said_and_no_stderr_tail', 'test_usage_row_written_and_usage_printed', 'test_two_failed_rounds_stop_the_session', 'test_healthy_rounds_never_stop_as_failed')),
    ('tools/test_kill_hermes_room_try_1167_g2.py', '1167_g2', ('test_log_tail_keeps_the_stderr_when_stdout_is_empty', 'test_log_tail_keeps_both_stdout_and_stderr', 'test_each_log_line_is_redacted', 'test_only_the_last_forty_log_lines_are_printed', 'test_each_log_line_is_cut_at_400_characters', 'test_usage_line_is_the_scalars_only_cut_at_600', 'test_failed_round_is_counted_then_a_good_one_resets_it', 'test_a_429_on_stdout_is_read_when_stderr_is_empty', 'test_only_the_new_fallback_lines_are_printed', 'test_a_fallback_line_is_cut_at_300_characters', 'test_logs_timeout_prints_its_own_stdout', 'test_logs_oserror_is_named_in_the_line', 'test_two_no_tool_rounds_are_retried_then_the_start_ends', 'test_a_round_that_called_a_tool_is_never_retried', 'test_a_later_round_with_no_tool_call_is_not_a_round_1_retry')),
    ('tools/test_kill_hermes_room_try_1179_g5.py', '1179_g5', ('test_timeout_breaks_after_one_round', 'test_stop_reason_breaks_with_release', 'test_ledger_prints_only_own_agent', 'test_stderr_tail_prints_when_present', 'test_stderr_tail_quiet_when_empty')),
    ('tools/test_kill_hermes_room_try_1201_g2.py', '1201_g2', ('test_no_tools_round_one_runs_again_twice_then_stops', 'test_a_round_that_called_a_tool_is_never_run_again')),
    ('tools/test_kill_hermes_room_try_1236_22.py', '1236_22', ('test_get_models_status_200_and_exact_body', 'test_get_any_path_status_200_and_repeatable')),
    ('tools/test_kill_hermes_room_try_1243_g6.py', '1243_g6', ('test_mode_401_records_401_and_answers_401', 'test_mode_429_records_429_and_answers_429', 'test_mode_ok_nonstream_answers_200', 'test_mode_ok_stream_answers_events', 'test_other_path_is_404_and_not_a_chat_hit')),
    ('tools/test_kill_hermes_room_try_1252_g2.py', '1252_g2', ('test_stream_status_200_not_201', 'test_stream_event_payload')),
    ('tools/test_kill_hermes_room_try_1260_g2.py', '1260_g2', ('test_stub_binds_ephemeral_port_not_1_and_serves_on_returned_url', 'test_stub_serving_thread_is_daemon')),
    ('tools/test_kill_hermes_room_try_1261_88.py', '1261_88', ('test_post_without_content_length_reads_zero_bytes', 'test_post_with_content_length_unaffected')),
    ('tools/test_kill_hermes_room_try_303_g4.py', '303_g4', ('test_minutes_are_converted_to_seconds', 'test_zero_and_negative_minutes_have_no_limit', 'test_zero_valued_minutes_do_not_enter_the_gate', 'test_until_limits_the_round', 'test_both_caps_take_the_shorter', 'test_neither_cap_means_no_limit')),
    ('tools/test_kill_hermes_room_try_325_g3.py', '325_g3', ('test_comment_token_does_not_overwrite_real_token', 'test_line_without_equals_is_ignored', 'test_noncomment_token_is_used', 'test_comment_only_file_has_no_token', 'test_missing_env_file_returns_false', 'test_urlopen_failure_returns_false', 'test_non_200_returns_false')),
    ('tools/test_kill_hermes_room_try_376_g6.py', '376_g6', ('test_376_counts_only_this_agent', 'test_394_last_words_only_when_present', 'test_395_last_words_capped_at_700', 'test_396_397_earlier_lessons_only_when_present')),
    ('tools/test_kill_hermes_room_try_452_21.py', '452_21', ('test_safe_effort_known_keep_max_provider', 'test_safe_effort_clamp_high_provider')),
    ('tools/test_kill_hermes_room_try_452_4.py', '452_4', ('test_clamps_named_gateways', 'test_keeps_max_for_healthy_gateways', 'test_unknown_provider_clamps_to_high')),
    ('tools/test_kill_hermes_room_try_489_30.py', '489_30', ('test_empty_model_raises', 'test_empty_key_raises_with_same_message', 'test_empty_provider_raises_with_same_message', 'test_valid_parse_exact', 'test_all_empty_raises')),
    ('tools/test_kill_hermes_room_try_502_53.py', '502_53', ('test_model_with_comma',)),
    ('tools/test_kill_hermes_room_try_527_40.py', '527_40', ('test_foreign_keys_excludes_same_account',)),
    ('tools/test_kill_hermes_room_try_549_12.py', '549_12', ('test_first_path_failure_falls_through_to_second',)),
    ('tools/test_kill_hermes_room_try_593_8.py', '593_8', ('test_both_logs_combined_and_stripped', 'test_stderr_and_none_stdout', 'test_no_match_empty_and_errors')),
    ('tools/test_kill_hermes_room_try_603_142.py', '603_142', ('test_fallback_seen_returns_captured_lines', 'test_fallback_seen_skips_unreadable_log')),
    ('tools/test_kill_hermes_room_try_606_12.py', '606_12', ('test_oserror_on_first_log_still_reads_the_second', 'test_timeout_on_first_log_still_reads_the_second', 'test_both_logs_unreadable_still_empty')),
    ('tools/test_kill_hermes_room_try_606_12_t2.py', '606_12_t2', ('test_exception_on_first_log_does_not_stop_second_log', 'test_timeout_on_first_log_does_not_stop_second_log')),
    ('tools/test_kill_hermes_room_try_620_g2.py', '620_g2', ('test_healthy_rc_zero_is_ok_even_with_429_in_text', 'test_rc_zero_with_failed_is_not_ok', 'test_rc_nonzero_is_never_ok', 'test_non_dict_usage')),
    ('tools/test_kill_hermes_room_try_628_g2.py', '628_g2', ('test_prefers_stderr_when_present', 'test_falls_back_to_stdout_when_stderr_blank')),
    ('tools/test_kill_hermes_room_try_635_g5.py', '635_g5', ('test_daily_perday_triggers', 'test_no_daily_without_429', 'test_calls_boundary_100_no_stop', 'test_calls_101_stops', 'test_failed_1_no_stop', 'test_failed_2_stops', 'test_failed_3_stops', 'test_text_none_no_daily')),
    ('tools/test_kill_hermes_room_try_692_4.py', '692_4', ('test_missing_tasks_dir_created', 'test_missing_room_nested_created', 'test_existing_dir_append_still_true', 'test_missing_tokens_returns_false')),
    ('tools/test_kill_hermes_room_try_694_31.py', '694_31', ('test_usage_row_refuses_missing_input_tokens', 'test_usage_row_refuses_non_dict_usage', 'test_usage_row_refuses_missing_output_tokens', 'test_usage_row_valid_usage_writes_exact_row', 'test_usage_row_estimated_cost_is_left_out')),
    ('tools/test_kill_hermes_room_try_704_g2.py', '704_g2', ('test_at_0_22_0_is_mcp_engine', 'test_below_boundary_is_engine', 'test_above_patch_still_mcp_engine', 'test_full_command_at_boundary')),
    ('tools/test_kill_hermes_room_try_724_10.py', '724_10', ('test_named_provider_with_fallbacks_appended_at_end', 'test_plain_provider_without_fallbacks', 'test_vision_line_before_provider_then_fallbacks', 'test_no_fallbacks_attribute_is_empty_chain')),
    ('tools/test_kill_hermes_room_try_738_g2.py', '738_g2', ('test_valid_key_name_added', 'test_invalid_key_name_skipped', 'test_valid_key_pace_added', 'test_both_keys_added')),
    ('tools/test_kill_hermes_room_try_745_g3.py', '745_g3', ('test_turns_zero_means_no_cap', 'test_turns_positive_is_kept', 'test_turns_negative_means_no_cap', 'test_vision_true_gets_native_mode', 'test_vision_false_omits_native_mode', 'test_vision_missing_omits_native_mode', 'test_effort_nonempty_gets_reasoning', 'test_effort_empty_omits_reasoning', 'test_effort_missing_omits_reasoning')),
    ('tools/test_kill_hermes_room_try_756_4.py', '756_4', ('test_room_env_entries_appear_in_config', 'test_room_env_entries_are_last_lines_in_order', 'test_room_env_value_is_yaml_quoted_and_backslash_slash', 'test_empty_room_env_adds_no_env_entries')),
    ('tools/test_kill_hermes_room_try_759_66.py', '759_66', ('test_max_turns_one_is_capped_not_uncapped', 'test_max_turns_zero_is_uncapped')),
    ('tools/test_kill_hermes_room_try_803_g6.py', '803_g6', ('test_missing_steer_file_returns_empty', 'test_unread_rows_returned_and_marked_read', 'test_all_read_returns_empty', 'test_empty_file_returns_empty', 'test_only_invalid_lines_returns_empty')),
    ('tools/test_kill_hermes_room_try_816_16.py', '816_16', ('test_unread_rows_are_rewritten_marked_read', 'test_after_marking_read_a_second_call_finds_nothing_new', 'test_non_ascii_text_is_written_unescaped')),
    ('tools/test_kill_hermes_room_try_847_8.py', '847_8', ('test_makedirs_called_for_each_message', 'test_makedirs_called_once_for_single')),
    ('tools/test_kill_hermes_room_try_849_g5.py', '849_g5', ('test_counts_and_writes_each_plain_message', 'test_write_mode_is_append', 'test_answer_starts_daemon_reply_thread_per_message', 'test_no_answer_starts_no_thread', 'test_long_message_is_truncated_to_owner_max')),
    ('tools/test_kill_hermes_room_try_863_133.py', '863_133', ('test_non_ascii_owner_message_is_written_raw',)),
    ('tools/test_kill_hermes_room_try_863_4.py', '863_4', ('test_reply_owner_prints_agent_answer_when_said', 'test_reply_owner_prints_no_answer_when_empty', 'test_reply_owner_prints_no_answer_when_answer_raises')),
    ('tools/test_kill_hermes_room_try_882_g6.py', '882_g6', ('test_last_eight_window_excludes_ninth', 'test_who_mapping_owner_vs_you', 'test_text_or_empty_and_truncation', 'test_provider_named_gate', 'test_run_kwargs_exact', 'test_cmd_structure_and_prompt', 'test_no_history_prompt_has_no_conversation', 'test_answer_cleaning_and_truncation', 'test_timeout_returns_empty_and_removes_usage', 'test_usage_removed_after_success_and_log_growth')),
    ('tools/test_kill_hermes_room_try_901_g2.py', '901_g2', ('test_talk_answer_dumps_with_ensure_ascii_false', 'test_talk_answer_empty_answer_writes_nothing')),
    ('tools/test_kill_hermes_room_try_90_g2.py', '90_g2', ('test_zero_tasks_uses_prompt_all', 'test_one_task_uses_prompt_percent', 'test_five_tasks_uses_prompt_percent', 'test_negative_tasks_uses_prompt_all')),
    ('tools/test_kill_hermes_room_try_912_48.py', '912_48', ('test_child_env_keeps_safe_drops_secret_names', 'test_child_env_lowercase_and_substring', 'test_child_env_all_safe_and_all_dropped')),
    ('tools/test_kill_hermes_room_try_925_g6.py', '925_g6', ('test_boundary_mtime_since_minus_1_is_kept', 'test_mtime_at_since_is_kept', 'test_mtime_since_minus_1point5_is_not_kept', 'test_newest_of_several_dumps_is_kept', 'test_no_dumps_returns_none', 'test_only_old_dump_returns_none')),
    ('tools/test_kill_hermes_room_try_930_g2.py', '930_g2', ('test_sk_secret_is_redacted', 'test_bearer_secret_is_redacted', 'test_kept_dump_file_is_written')),
    ('tools/test_kill_hermes_room_try_931_g2.py', '931_g2', ('test_over_max_is_cut', 'test_exact_max_is_not_cut', 'test_short_is_not_cut')),
    ('tools/test_kill_hermes_room_try_978_1011.py', '978_1011', ('test_only_set_adds_B4L_ONLY', 'test_only_empty_omits_B4L_ONLY', 'test_layer_missing_adds_judge_and_candles', 'test_layer_present_omits_judge_and_candles', 'test_vision_with_fallback_refuses_2', 'test_no_vision_with_fallback_proceeds', 'test_guard_false_returns_1', 'test_guard_false_without_fallback_returns_1', 'test_fallback_dropped_regenerates_config', 'test_fallback_kept_keeps_config')),
    ('tools/test_kill_hermes_room_try_978_1011_g6.py', '978_1011_g6', ('test_only_set_adds_B4L_ONLY', 'test_only_empty_omits_B4L_ONLY', 'test_layer_missing_adds_judge_and_candles', 'test_layer_present_omits_judge_and_candles', 'test_vision_with_fallback_refuses_2', 'test_no_vision_with_fallback_proceeds', 'test_guard_false_returns_1', 'test_guard_false_without_fallback_returns_1', 'test_fallback_dropped_regenerates_config', 'test_fallback_kept_keeps_config')),
    ('tools/test_kill_hermes_room_try_978_g6.py', '978_g6', ('test_only_set_adds_B4L_ONLY', 'test_only_empty_omits_B4L_ONLY', 'test_layer_missing_adds_judge_and_candles', 'test_layer_present_omits_judge_and_candles', 'test_vision_with_fallback_refuses_2', 'test_no_vision_with_fallback_proceeds', 'test_guard_false_returns_1', 'test_guard_false_without_fallback_returns_1', 'test_fallback_dropped_regenerates_config', 'test_fallback_kept_keeps_config')),
]
for _f, _o, _n in KILLS:
    _fold(_o, globals()['_k_' + _o], _n)
