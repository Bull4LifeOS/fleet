#!/usr/bin/env python3
"""state_io.py - REPLACE-SAFE (engine 11-23, row t_261123205346874853): one writer for every tool's JSON state.

Why: on Windows, os.replace(tmp, path) fails with PermissionError [WinError 5] while ANY other process holds `path`
open, and our state files are read by many jobs every minute. Measured 11-23: text_layer_land failed 26 of 1,276 passes
and screen_runner failed the same way; each was fixed by hand, one tool at a time (STATE-WRITE-PENDING). 151 tools call
os.replace and only 26 handle the error. This module is the one tested shape they move to:

    write_json(path, obj)   tmp in the same folder, then replace; a refused replace is tried again for ~5 s, then the
                            write is kept PENDING (never raised, never half-written) and False is returned; the next
                            write of the same path carries it, since each write saves the whole state
    flush_pending()         at the end of a pass: every pending write once more, for up to ~10 s; returns the paths still
                            held (the caller decides whether a lock that long is a fault)
    replace_retry(tmp, p)   the bare retry, for a tool that writes its own tmp file (text, csv)

    python -X utf8 -B tools/state_io.py --selftest
"""
import json
import os
import sys
import time

_PENDING = {}


def replace_retry(tmp, path, tries=50, sleep=time.sleep, replace=None):
    """os.replace with a retry on a reader's lock (~tries x 0.1 s). -> True when replaced, False when still held"""
    try:
        tries = int(tries)
    except (TypeError, ValueError, OverflowError):      # inf (OverflowError), NaN, None, a string: not a count, so one attempt
        tries = 1
    if tries <= 0:
        tries = 1
    for k in range(tries):
        try:
            (replace or os.replace)(tmp, path)
            return True
        except PermissionError:
            if k == tries - 1:
                return False
            sleep(0.1)
    return False


def replace(tmp, path, tries=50, sleep=time.sleep, _replace=None):
    """the drop-in for a bare os.replace(tmp, path) in a scheduled tool (REPLACE-SAFE codemod): a reader's lock is tried
    again for ~5 s; still held, the write is skipped with one STATE-WRITE-PENDING line and False (the tool's next pass
    writes the whole file again). Every other error is raised exactly as os.replace raises it. -> True when replaced"""
    if replace_retry(tmp, path, tries=tries, sleep=sleep, replace=_replace):
        return True
    print('STATE-WRITE-PENDING: %s is held by another reader; the next pass writes it' % os.path.basename(str(path)),
          flush=True)
    return False


def write_json(path, obj, tries=50, sleep=time.sleep, replace=None, indent=1, sort_keys=False, ensure_ascii=False,
               newline=None):
    """the whole state, tmp + replace, never raised on a reader's lock -> True when written, False when kept pending"""
    d = os.path.dirname(os.path.abspath(str(path)))
    os.makedirs(d, exist_ok=True)
    tmp = str(path) + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline=newline) as f:
        json.dump(obj, f, indent=indent, sort_keys=sort_keys, ensure_ascii=ensure_ascii)
    if replace_retry(tmp, path, tries=tries, sleep=sleep, replace=replace):
        _PENDING.pop(path, None)
        return True
    _PENDING[path] = (obj, dict(indent=indent, sort_keys=sort_keys, ensure_ascii=ensure_ascii, newline=newline),
                      sleep, replace)
    print('STATE-WRITE-PENDING: %s is held by another reader; the next write carries it' % os.path.basename(path),
          flush=True)
    return False


def flush_pending(tries=100):
    """every pending write once more (~10 s each); -> the paths still held"""
    held = []
    for path, (obj, kw, sleep, replace) in list(_PENDING.items()):
        if not write_json(path, obj, tries=tries, sleep=sleep, replace=replace, **kw):
            held.append(path)
    return held


def pending():
    return sorted(_PENDING)


def selftest():
    import tempfile
    ok = []

    def t(c, m):
        ok.append(bool(c))
        print('%s %s' % ('ok  ' if c else 'FAIL', m))
    td = tempfile.mkdtemp()
    p = os.path.join(td, 's.json')
    n = {'k': 0}

    def flaky(src, dst):
        n['k'] += 1
        if n['k'] < 3:
            raise PermissionError(5, 'Access is denied')
        os.replace(src, dst)
    t(write_json(p, {'a': 1}, sleep=lambda s: None, replace=flaky) and json.load(open(p, encoding='utf-8')) == {'a': 1}
      and n['k'] == 3, 'a replace refused twice by a reader goes on the third try')

    def locked(src, dst):
        raise PermissionError(5, 'Access is denied')
    t(write_json(p, {'a': 2}, tries=3, sleep=lambda s: None, replace=locked) is False and pending() == [p]
      and json.load(open(p, encoding='utf-8')) == {'a': 1}, 'a lock that outlasts the retry keeps the write pending, '
      'the old state stands, nothing half written, no raise')
    _PENDING[p] = (_PENDING[p][0], _PENDING[p][1], lambda s: None, None)   # the reader let go
    t(flush_pending(tries=3) == [] and json.load(open(p, encoding='utf-8')) == {'a': 2} and pending() == [],
      'flush_pending writes what was held once the reader lets go')
    write_json(p, {'a': 3}, tries=2, sleep=lambda s: None, replace=locked)
    t(write_json(p, {'a': 4}, sleep=lambda s: None) and pending() == [] and json.load(open(p, encoding='utf-8')) == {'a': 4},
      'the next successful write of the same path clears its pending entry (it saved the whole state)')
    r = os.path.join(td, 'r.txt')
    open(r + '.tmp', 'w').write('new')
    t(replace(r + '.tmp', r, tries=2, sleep=lambda s: None, _replace=locked) is False and not os.path.exists(r),
      'replace() on a held file returns False, never raises')
    t(replace(r + '.tmp', r, sleep=lambda s: None) is True and open(r).read() == 'new', 'replace() replaces')
    try:
        replace(os.path.join(td, 'missing.tmp'), r)
        t(False, 'replace() raises a missing source like os.replace')
    except FileNotFoundError:
        t(True, 'replace() raises a missing source like os.replace (only the lock is softened)')
    q = os.path.join(td, 'deep', 'dir', 'x.json')
    t(write_json(q, [1, 2]) and json.load(open(q, encoding='utf-8')) == [1, 2], 'the folder is made when missing')
    _PENDING.clear()
    z = os.path.join(td, 'z.txt')
    open(z, 'w').write('ready')
    c02 = [0]

    def blocked_once(src, dst):
        c02[0] += 1
        if c02[0] == 1:
            raise PermissionError(5, 'Access is denied')
        os.replace(src, dst)
    t(replace_retry(z, p, tries=2, sleep=lambda s: None, replace=blocked_once) is True and c02[0] == 2,
      'a replace refused once with tries=2 is still retried on the last try')
    sleeps = []
    t(replace_retry(z, p, tries=3, sleep=sleeps.append, replace=locked) is False and 0.1 in sleeps,
      'a still-held replace sleeps 0.1 s between tries')
    cr = os.path.join(td, 'cr.json')
    t(write_json(cr, {'a': 1}, newline='\r\n') and open(cr, 'rb').read() == b'{\r\n \"a\": 1\r\n}',
      'a requested CRLF newline is written literally')
    sk = os.path.join(td, 'sk.json')
    t(write_json(sk, {'b': 1, 'a': 2}, indent=None, sort_keys=True) and open(sk, 'rb').read() == b'{"a": 2, "b": 1}',
      'sort_keys=True orders the keys in the written bytes')
    _PENDING.clear()
    fq = os.path.join(td, 'fq.json')
    sleeps = []
    write_json(fq, {'p': 1}, tries=1, sleep=sleeps.append, replace=locked)
    t(flush_pending(tries=1) == [fq] and sleeps == [],
      'flush_pending passes its tries on to the retry (one try, no sleeping)')
    _PENDING.clear()
    fq2 = os.path.join(td, 'fq2.json')
    write_json(fq2, {'q': 1}, tries=1, sleep=lambda s: None, replace=locked)
    t(flush_pending(tries=1) == [fq2], 'flush_pending reports the path still held after a refused retry')
    _PENDING.clear()
    zq = os.path.join(td, 'zq.json')
    write_json(zq, 1, tries=1, sleep=lambda s: None, replace=locked)
    write_json(p, 2, tries=1, sleep=lambda s: None, replace=locked)
    t(pending() == [p, zq], 'pending() lists the held writes in sorted path order')
    _PENDING.clear()
    inf_calls = []
    t(replace_retry(z, p, tries=float('inf'), sleep=lambda s: None, replace=lambda a, b: inf_calls.append(a)) is True
      and len(inf_calls) == 1, 'a non-finite tries (inf) is one attempt, like NaN, not an OverflowError before any attempt')
    inf_calls.clear()

    def inf_locked(src, dst):
        inf_calls.append(src)
        raise PermissionError(5, 'Access is denied')
    t(replace_retry(z, p, tries=float('-inf'), sleep=lambda s: None, replace=inf_locked) is False and len(inf_calls) == 1,
      'a held lock with tries=-inf: one attempt, then False')
    print('STATE_IO SELFTEST: %d of %d' % (sum(ok), len(ok)))
    return 0 if all(ok) else 1


if __name__ == '__main__':
    sys.exit(selftest() if '--selftest' in sys.argv else 0)
