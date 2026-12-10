"""bounded_run.py - run a program with a time limit that holds on Windows.

subprocess.run(..., capture_output=True, timeout=N) does not hold there when the program is a launcher whose own child
keeps the output pipes: npm's claude.CMD (cmd.exe -> node) and Git for Windows' git.exe (cmd\\git.exe -> mingw64 git.exe
-> git-remote-https -> sh -> gh credential helper). On the timeout, run() kills only the launcher, then waits with no
limit for the pipes to close, which happens only when the grandchild ends by itself. Measured 2026-11-06 00:5xZ: a .cmd
whose child sleeps 20 s, run with timeout=3, raised TimeoutExpired after 19.9 s. In burn_modes (site_jobs, 300 s limit)
that is how one git ls-remote ran on until the runner killed the whole job.

run() here kills the whole tree (taskkill /T /F) at the limit, so the limit is the limit.

    rc, out, err = run(['git', 'ls-remote', 'origin'], timeout=60)     rc None = killed at the limit
    python tools/bounded_run.py --selftest
"""
import os
import subprocess
import sys
import time

NO_WINDOW = 0x08000000 if os.name == 'nt' else 0


def kill_tree(p):
    if os.name == 'nt':
        subprocess.run(['taskkill', '/T', '/F', '/PID', str(p.pid)], capture_output=True, creationflags=NO_WINDOW)
    else:
        p.kill()


def run(argv, timeout, **kw):
    """-> (returncode, stdout, stderr); returncode None when the tree was killed at `timeout` seconds"""
    p = subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.DEVNULL, text=True,
                         encoding='utf-8', errors='replace', creationflags=NO_WINDOW, **kw)
    try:
        out, err = p.communicate(timeout=timeout)
        return p.returncode, out, err
    except subprocess.TimeoutExpired:
        kill_tree(p)
        try:
            out, err = p.communicate(timeout=10)
        except subprocess.TimeoutExpired:
            out, err = '', ''
        err = (err or '').rstrip()                      # keep what the killed process said, then the killed line
        return None, out or '', ((err + '\n') if err else '') + 'killed at its limit of %s s' % timeout


def selftest():
    import tempfile
    fails = []
    with tempfile.TemporaryDirectory() as td:
        # a launcher whose child holds the pipes for 20 s, like claude.CMD or Git's git.exe
        if os.name == 'nt':
            shim = os.path.join(td, 'slow.cmd')
            open(shim, 'w').write('@echo off\r\necho started\r\nping -n 21 127.0.0.1 >nul\r\n')
            argv = [shim]
        else:
            argv = ['sh', '-c', 'echo started; sleep 20 & wait']
        t = time.time()
        rc, out, err = run(argv, timeout=3)
        took = time.time() - t
        if rc is not None or 'limit of 3 s' not in err:
            fails.append('a launcher past its limit is said as killed (rc %r, err %r)' % (rc, err))
        if took >= 8:                    # 11-06 skeptic: a launcher-only p.kill() returns at ~13 s (3 s + the 10 s pipe wait)
            fails.append('the limit holds through a launcher: returned after %.1f s for a 3 s limit (the child runs 20 s)' % took)
        rc, out, err = run([sys.executable, '-c', 'print("hi")'], timeout=30)
        if rc != 0 or out.strip() != 'hi':
            fails.append('a quick program: its exit and output (%r %r)' % (rc, out))
        rc, _, _ = run([sys.executable, '-c', 'import sys; sys.exit(3)'], timeout=30)
        if rc != 3:
            fails.append('an exit code is kept (%r)' % rc)
    for f in fails:
        print('FAIL', f)
    print('bounded_run selftest: %s' % ('PASS' if not fails else 'FAIL (%d)' % len(fails)))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(selftest() if '--selftest' in sys.argv else 2)
