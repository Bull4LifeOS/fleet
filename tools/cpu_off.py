"""cpu_off.py - CPU-OFF for every research program (S0 of plans/GPU_EVERY_SETTING_1120.md, engine 11-20).

Research on the laptop CPU is switched off while ~/B4L/no_cpu_research exists (the same file fleet_offload's worker doors
read: CPU_OFF_FILE). On 11-19 the CPU research lane, built for the GitHub runners and moved onto the laptop as it was, froze
the laptop for hours; research runs on the GPU, and what the card cannot run yet waits for its port. A research program
calls gate() first thing in its __main__: while the switch is on it prints one line and exits 0 (a job run that does
nothing), so a hand start or a job switched back on loads no core. --selftest and --help still run.

    python -X utf8 -B tools/cpu_off.py            # 'off: <why>', 'layer_code: <why>' or 'on'

LAYER-CODE-ON (engine 11-20, plans/GPU_EVERY_SETTING_1120.md section 2, after S1 SCREEN-CUTS and S2 GPU-SCREEN): when the
switch file's first word is `layer_code`, the switch still holds for every research program but the screens'
(LAYER_CODE_PROGS): those run, because what they still do on the CPU is a layer's own values() / events() - arbitrary
Python no card can run - and S2 moved their statistics to the card. They run pinned to ONE core (the quietest) at idle priority (the
dispatchers too, and their children inherit it), one screen at a time on the laptop (layer_screen holds LOCK), with no
phone route. Any other first word (or an empty file) is the full switch.
    python -X utf8 -B tools/cpu_off.py --selftest
"""
import os
import sys

PATH = os.path.join(os.path.expanduser('~'), 'B4L', 'no_cpu_research')
LAYER_CODE = 'layer_code'
LAYER_CODE_PROGS = frozenset(('screen_runner', 'quick_triage', 'layer_screen'))
LOCK = os.path.join(os.path.expanduser('~'), 'B4L', 'tmp', 'layer_code.lock')
PASS_ARGS = ('--selftest', '-h', '--help')
# ALLOW (engine 11-20, the overload watchdog's own protocol, atlas's SCREEN-ALLOW): a claimed row whose acceptance is ONE
# run names that exact command line in this shared file; the gate lets a run whose full command line contains a non-empty
# line through, and nothing else. Lines are APPENDED ('>>'), and a finished row removes only its own line.
ALLOW = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'tmp', 'overload_watchdog.allow')


def allowed(cmd, path=None):
    """True when a non-empty line of the allow file sits inside the full command line"""
    try:
        text = open(path or ALLOW, encoding='utf-8').read()
    except OSError:
        return False
    return any(ln.strip() and ln.strip() in cmd for ln in text.splitlines())


def refusal(path=None):
    """'' while CPU research may run, else the one-line reason"""
    p = path or PATH
    return ('CPU-OFF: research on the laptop CPU is switched off (%s exists); it waits for its GPU port' % p
            if os.path.exists(p) else '')


def mode(path=None):
    """'' (no switch: research may run), LAYER_CODE (the switch file's first word says so) or 'off'"""
    p = path or PATH
    if not os.path.exists(p):
        return ''
    try:
        words = open(p, encoding='utf-8').read().split()
    except (OSError, UnicodeDecodeError):
        words = []
    return LAYER_CODE if words and words[0].strip().lower() == LAYER_CODE else 'off'


def quietest(cores, load):
    """the core of `cores` with the least load (load: per-core percent, all cores), the last one on a tie or a bad read"""
    try:
        return min(reversed(list(cores)), key=lambda c: load[c])
    except (IndexError, TypeError, ValueError):
        return list(cores)[-1]


def one_core(proc=None, load=None):
    """this process on ONE core at idle priority; its children inherit both. -> the core, or None.
    PIN-FREE-CORE (engine 11-20, measured 09:4xZ): the last core was pinned, and cores 12-15 sat at 99-100 % with other
    agents' work, so the first screen got 46 % of its core. The quietest core in 0.3 s is taken instead."""
    try:
        import psutil
        p = proc or psutil.Process()
        p.nice(getattr(psutil, 'IDLE_PRIORITY_CLASS', 19))
        cores = p.cpu_affinity()
        if cores:
            c = quietest(cores, psutil.cpu_percent(interval=0.3, percpu=True) if load is None else load)
            p.cpu_affinity([c])
            return c
    except Exception:  # noqa: BLE001 (no psutil, or a platform without affinity: the idle priority alone)
        pass
    return None


def hold_one(lock=None, sleep=None, alive=None, out=print, most_s=6 * 3600):
    """LAYER-CODE-ON: wait until no other screen holds the laptop's one screen place, then take it (the lock file names
    this pid; a lock whose pid is gone is taken over). Released at exit. -> True when held"""
    import atexit
    import time
    lock = lock or LOCK
    sleep = sleep or time.sleep
    if alive is None:
        try:
            import psutil
            alive = psutil.pid_exists
        except ImportError:
            alive = lambda pid: True  # noqa: E731
    me, said, waited = os.getpid(), False, 0.0
    os.makedirs(os.path.dirname(lock), exist_ok=True)
    while waited <= most_s:
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, str(me).encode())
            os.close(fd)

            def _drop():
                try:
                    if open(lock, encoding='utf-8').read().strip() == str(me):
                        os.remove(lock)
                except OSError:
                    pass
            atexit.register(_drop)
            return True
        except FileExistsError:
            try:
                pid = int(open(lock, encoding='utf-8').read().strip() or 0)
            except (OSError, ValueError):
                pid = 0
            if not pid or not alive(pid):
                try:
                    os.remove(lock)                      # a holder that is gone: its place is free
                except OSError:
                    pass
                continue
            if not said:
                out('layer_code: another screen (pid %d) holds the one screen place; waiting' % pid)
                said = True
            sleep(5)
            waited += 5
    return False


# CLOSED-LANES (engine 11-21, SuperLeader part 2's canary): on 11-20 the switch closed two lanes that had no GPU port -
# sweep_round's fresh read (91 refusals, no ship for 6 days) and the weekly /strategies replays (lost on 11-21) - and
# nothing said 'this program cannot run anywhere'; the meters only went 'no output' days later. Every refusal now leaves
# one line here, and harness.py's lead section names each program refused in the last 24 h that has no other lane.
LEDGER = os.path.join(os.path.expanduser('~'), 'B4L', 'gate', 'cpu_off_refusals.jsonl')
# multistart's record options the card still refuses. STRATEGIES-REPLAY-ON-CARD (11-21) serves --pf-net / --replay-out
# from the kernel's trace record (gpu_wt.TRACE_RECORDS); before it, those two were the 5 refused runs (refusals.py 11-21)
CARD_REFUSES = ('--trades-out', '--types', '--liq', '--run-stats', '--exposure-days')


def in_a_test(argv=None, modules=None, env=None):
    """True inside a selftest or a pytest run. CLOSED-LANES-TESTS (engine 11-21, measured): the first live read named
    'loop_v2 fdn_clock xrp h240/h748' a CLOSED LANE (2 refusals each), but the live checkout holds both clock files; the
    refusals came from loop_v2's selftests run by the lander and the helpers in worktrees whose compute/ is empty."""
    argv = sys.argv if argv is None else argv
    modules = sys.modules if modules is None else modules
    env = os.environ if env is None else env
    return any(a in PASS_ARGS for a in argv) or 'pytest' in modules or bool(env.get('PYTEST_CURRENT_TEST'))


def note(prog, full, ledger=None, test=None):
    """one ledger line per refusal: the program, its script for a fleet_offload run, and the flags the card refuses.
    Never raises: a refusal is not the place for a new failure. A refusal inside a test is no lane (in_a_test)."""
    if (in_a_test() if test is None else test):
        return
    try:
        import json
        import time
        rec = {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'prog': prog,
               'script': os.path.basename(str(full[0])) if prog == 'fleet_offload_local' and full else '',
               'card_refuses': sorted(a for a in map(str, full) if a in CARD_REFUSES)}
        p = ledger or LEDGER
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'a', encoding='utf-8') as f:
            f.write(json.dumps(rec) + '\n')
    except Exception:  # noqa: BLE001
        pass


def gate(prog, argv=None, path=None, out=print, allow=None, pin=None):
    """the research program's first line: exits 0 with one line while the switch is on, unless the run is allowed;
    LAYER_CODE when the switch is the layer-code one and `prog` is a screen (then pinned to one core: `pin`)"""
    full = list(sys.argv) if argv is None else list(argv)     # the whole command line the allow file names
    if any(a in PASS_ARGS for a in full):
        return
    why = refusal(path)
    if why and allowed(' '.join(full), allow):
        out('%s: CPU-OFF holds, but this run is named in %s' % (prog, allow or ALLOW))
        return
    if why and prog in LAYER_CODE_PROGS and mode(path) == LAYER_CODE:
        core = (pin or one_core)()
        out('%s: CPU-OFF holds, layer code only (%s says %s): one screen at a time, core %s, idle priority, no phone'
            % (prog, path or PATH, LAYER_CODE, core))
        return LAYER_CODE
    if why:
        out('%s: %s' % (prog, why))
        if path is None:                                          # CLOSED-LANES: the real switch only, never a test's
            note(prog, full)
        sys.exit(0)


def held(prog, argv=None, path=None, allow=None):
    """SHIP-PATH (engine 11-20, row CPU-LANE-TO-GPU): the switch for ONE research step inside a job that otherwise runs.
    autoship_step and loop_v2_tick are orchestration (they read results, post rows and queue card work), but a few of
    their steps are research compute on the CPU (a sweep's UNSEEN study, a layer's values over all bars, the flip-down
    clock). Such a step asks here first: '' while it may run (no switch, or the job's command line is named in the allow
    file), else the one-line refusal; the step is then skipped and its work waits, and the job goes on. Unlike gate() it
    never exits, and the layer-code switch does not let it through: only the screens' own programs run layer code."""
    why = refusal(path)
    full = list(sys.argv) if argv is None else list(argv)
    if not why or allowed(' '.join(full), allow):
        return ''
    if path is None:                                              # CLOSED-LANES: the real switch only, never a test's
        note(prog, full)
    return '%s: %s' % (prog, why)


def selftest():
    import tempfile
    ok = []
    d = tempfile.mkdtemp(prefix='cpu_off_')
    sw = os.path.join(d, 'no_cpu_research')
    ok.append(refusal(sw) == '')
    open(sw, 'w').write('off\n')
    ok.append(refusal(sw).startswith('CPU-OFF'))
    said = []
    try:
        gate('x', [], path=sw, out=said.append)
        ok.append(False)
    except SystemExit as e:
        ok.append(e.code == 0 and said and said[0].startswith('x: CPU-OFF'))
    gate('x', ['--selftest'], path=sw, out=said.append)       # a selftest still runs
    ok.append(len(said) == 1)
    al = os.path.join(d, 'allow')
    open(al, 'w').write('layer_screen.py --layer studies/layers/fleet/x_named.py' + chr(10))
    try:                                                       # a named run passes ...
        gate('layer_screen.py', ['layer_screen.py', '--layer', 'studies/layers/fleet/x_named.py'], path=sw, out=said.append, allow=al)
        ok.append('named in' in said[-1])
    except SystemExit:
        ok.append(False)
    try:                                                       # ... an unnamed one does not
        gate('layer_screen.py', ['layer_screen.py', '--layer', 'studies/layers/fleet/other.py'], path=sw, out=said.append, allow=al)
        ok.append(False)
    except SystemExit:
        ok.append(True)
    ok.append(held('job step', ['job.py', 'tick'], path=sw, allow=al).startswith('job step: CPU-OFF'))   # a step: refused
    open(sw, 'w').write(LAYER_CODE + chr(10))
    ok.append(held('job step', ['job.py', 'tick'], path=sw, allow=al) != '')     # layer_code lets only the screens through
    open(al, 'a').write('job.py tick' + chr(10))
    ok.append(held('job step', ['job.py', 'tick'], path=sw, allow=al) == '')     # a job run named in the allow file runs
    os.remove(sw)
    ok.append(held('job step', ['job.py', 'tick'], path=sw, allow=al) == '')     # no switch: the step runs
    n = len(said)
    gate('x', [], path=sw, out=said.append)                    # switch gone: the program runs
    ok.append(len(said) == n)
    # CLOSED-LANES: the ledger line names the program, a fleet_offload run's script and the flags the card refuses
    led = os.path.join(d, 'gate', 'refusals.jsonl')
    note('fleet_offload_local', ['multistart_survival.py', '--pf-net', '--trades-out', '--replay-out', '--no-join'], ledger=led, test=False)
    note('sweep_round', ['sweep_round.py', 'fresh'], ledger=led, test=False)
    import json as _j
    recs = [_j.loads(ln) for ln in open(led, encoding='utf-8')]
    ok.append(recs[0]['script'] == 'multistart_survival.py' and recs[0]['card_refuses'] == ['--trades-out']
              and recs[1] == dict(recs[1], prog='sweep_round', script='', card_refuses=[]))
    note('x', [], ledger=os.path.join(d, 'nul\0bad'), test=False)         # a ledger that cannot be written never raises
    ok.append(True)
    # CLOSED-LANES-TESTS: a refusal inside a selftest or pytest never writes the ledger (the 11-21 false lane)
    led2 = os.path.join(d, 'gate', 'tests.jsonl')
    note('loop_v2 fdn_clock xrp h240', ['loop_v2.py', '--selftest'], ledger=led2)
    ok.append(not os.path.exists(led2))
    ok.append(in_a_test(['loop_v2.py', '--selftest'], {}, {}) and in_a_test(['x'], {'pytest': 1}, {})
              and in_a_test(['x'], {}, {'PYTEST_CURRENT_TEST': 't'}) and not in_a_test(['loop_v2.py', 'tick'], {}, {}))
    # PLANTS (forge 11-24, row t_261123065945011c35): the four survivors of atlas's cpu_off mutate set
    # (atlas/current/report/mutate-tools-cpu-off.md). Hand-written inputs and expectations, never the code's own
    # arithmetic, and each was proven to go red the moment its mutant is applied.
    open(sw, 'w').write('off' + chr(10))                        # the switch again: the plants below need it on
    said3 = []
    open(al, 'a').write('named2.py --one' + chr(10))
    try:                                                        # a named line INSIDE a longer command line, not equal to
        gate('named2', ['py', 'named2.py', '--one', '--extra'], path=sw, out=said3.append, allow=al)   # it: allowed
        ok.append(bool(said3) and 'named in' in said3[-1])
    except SystemExit:
        ok.append(False)
    z = os.path.join(d, 'zero.lock')                            # a lock with no pid in it: nobody holds the place
    open(z, 'w').write('')
    ok.append(hold_one(lock=z, sleep=lambda s: None, alive=lambda pid: True, out=lambda s: None, most_s=10) is True)
    n6 = len(said3)                                             # the header's word: --help still runs
    try:
        gate('x', ['-h'], path=sw, out=said3.append)
        ok.append(len(said3) == n6)
    except SystemExit:
        ok.append(False)
    _led, _test, _path = LEDGER, in_a_test, PATH                 # the REAL switch leaves its ledger line, a test's never
    try:
        globals().update(LEDGER=os.path.join(d, 'real', 'refusals.jsonl'), in_a_test=lambda *a, **k: False, PATH=sw)
        try:
            gate('sweep_round', ['sweep_round.py', 'fresh'], path=None, out=lambda s: None, allow=al)
        except SystemExit:
            pass
        ok.append(os.path.exists(globals()['LEDGER']) and 'sweep_round' in open(globals()['LEDGER'], encoding='utf-8').read())
    finally:
        globals().update(LEDGER=_led, in_a_test=_test, PATH=_path)
    print('cpu_off selftest: %d of %d' % (sum(ok), len(ok)))
    return 0 if all(ok) else 1


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(selftest())
    w = refusal()
    print(('%s: %s' % (mode(), w)) if w else 'on')
