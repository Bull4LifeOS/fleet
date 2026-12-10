#!/usr/bin/env python3
"""t.py - run named test files at idle priority, one pytest, never a whole suite (LEAD-CARD v2 rule 7, engine 11-20).

Why: on 11-19 a fan-out ran 121 python test processes at normal priority at once, and one mutation loop ran the whole
suite per mutant; the laptop nearly froze twice. A test run is CPU work, and CPU work on this laptop runs at idle priority
on few threads. This is the one way a builder, a seat or a workflow agent runs a test:

    python -X utf8 -B tools/t.py tools/test_a.py tools/test_b.py [-- <pytest args>]
    python -X utf8 -B tools/t.py --selftest

What it does:
  - refuses with no test file named, a name that is not a file, or a folder (no suite-wide runs);
  - refuses when T_MAX pytest processes already run on the laptop (B4L_T_MAX, default 3): it says how many and exits 3,
    so the caller waits or takes other work - it never queues behind a lock;
  - runs ONE `python -X utf8 -B -m pytest -q -p no:cacheprovider <files>` at idle priority (the child inherits it), and
    exits with pytest's own exit code.
"""
import os
import subprocess
import sys

T_MAX = int(os.environ.get('B4L_T_MAX', '3') or 3)


def idle():
    """this process (and every child it starts) to idle priority"""
    try:
        import psutil
        p = psutil.Process()
        p.nice(psutil.IDLE_PRIORITY_CLASS if os.name == 'nt' else 19)
        return True
    except Exception:                                       # noqa: BLE001 - no psutil: still lower it where the OS lets us
        try:
            os.nice(19)
            return True
        except Exception:                                   # noqa: BLE001
            return False


def running_pytests(procs=None):
    """how many pytest processes run now (a `-m pytest` or a pytest.exe), this one's own children excluded"""
    if procs is None:
        import psutil
        me = os.getpid()
        procs = []
        for p in psutil.process_iter(['pid', 'ppid', 'cmdline', 'name']):
            if p.info['pid'] == me or p.info['ppid'] == me:
                continue
            procs.append(p.info)
    n = 0
    for info in procs:
        cmd = [str(x) for x in (info.get('cmdline') or [])]
        name = str(info.get('name') or '').lower()
        if name.startswith('pytest') or any(c == 'pytest' for c in cmd[1:3]) or \
                any(cmd[k] == '-m' and k + 1 < len(cmd) and cmd[k + 1] == 'pytest' for k in range(len(cmd))):
            n += 1
    return n


def plan(argv, isfile=os.path.isfile, busy=None):
    """-> (exit code or None, message, the command to run). None = run it."""
    files, extra = argv, []
    if '--' in argv:
        k = argv.index('--')
        files, extra = argv[:k], argv[k + 1:]
    if not files:
        return 2, 't.py: name the test files to run (no whole-suite runs)', None
    bad = [f for f in files if not isfile(f)]
    if bad:
        return 2, 't.py: not a test file: %s (a folder or a missing name runs nothing)' % ', '.join(bad), None
    n = running_pytests() if busy is None else busy
    if n >= T_MAX:
        return 3, 't.py: %d pytest runs already on the laptop (limit %d, B4L_T_MAX): wait, or take other work' % (n, T_MAX), None
    return None, '', [sys.executable, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider'] + files + extra


def selftest():
    ok = []

    def t(cond, what):
        ok.append(bool(cond))
        print('%s %s' % ('PASS' if cond else 'FAIL', what))

    yes = lambda f: f.endswith('.py')                       # noqa: E731
    t(plan([], yes, 0)[0] == 2, 'no file named: refused (exit 2)')
    t(plan(['tools'], yes, 0)[0] == 2, 'a folder: refused (exit 2)')
    t(plan(['tools/test_a.py', 'nope'], yes, 0)[0] == 2, 'one name not a file: refused')
    code, msg, cmd = plan(['tools/test_a.py'], yes, T_MAX)
    t(code == 3 and str(T_MAX) in msg, 'at the limit: refused (exit 3) and says the limit')
    code, msg, cmd = plan(['tools/test_a.py', 'tools/test_b.py', '--', '-x'], yes, 0)
    t(code is None and cmd[-3:] == ['tools/test_a.py', 'tools/test_b.py', '-x'] and '-q' in cmd and 'no:cacheprovider' in cmd,
      'files + pytest args: one pytest, quiet, no cache')
    fake = [{'pid': 1, 'name': 'python.exe', 'cmdline': ['python', '-m', 'pytest', 'x.py']},
            {'pid': 2, 'name': 'pytest.exe', 'cmdline': ['pytest', 'y.py']},
            {'pid': 3, 'name': 'python.exe', 'cmdline': ['python', '-X', 'utf8', '-B', '-m', 'pytest', '-q']},
            {'pid': 4, 'name': 'python.exe', 'cmdline': ['python', 'tools/test_pytest_names.py']},
            {'pid': 5, 'name': 'python.exe', 'cmdline': ['python', 'tools/live_loop_feed.py']}]
    t(running_pytests(fake) == 3, 'counts the 3 pytest runs, not a file named like one (got %d)' % running_pytests(fake))
    print('t.py selftest: %d of %d' % (sum(ok), len(ok)))
    return 0 if all(ok) else 1


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    code, msg, cmd = plan(argv)
    if code is not None:
        print(msg, file=sys.stderr)
        return code
    if not idle():
        print('t.py: could not lower the priority; running anyway', file=sys.stderr)
    sys.stdout.flush()
    sys.stderr.flush()
    # the std handles are passed EXPLICITLY: on Windows a child started with none writes to no console when this
    # process's output is a pipe (measured 11-20: pytest ran, passed, and printed nothing under an agent's shell)
    return subprocess.call(cmd, stdin=subprocess.DEVNULL, stdout=sys.stdout, stderr=sys.stderr)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
