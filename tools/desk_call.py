"""desk_call.py - one door for a call to the desktop over the cable alias: through desk_pipe (one persistent ssh session,
~85 ms a call) instead of a fresh ssh (~800 ms: ~350 ms handshake + ~436 ms for the desktop's PowerShell to start). engine 12-08.

  ssh_call(argv, timeout) -> (code, text) | None     argv is an 'ssh [-o k=v ...] <host> <command...>' list. None means "not for the pipe"
                                                     (another host, the Wi-Fi alias, a flag like -N, scp, or no desk_pipe): the caller
                                                     runs its plain ssh as before, so nothing breaks when the pipe is absent.
  python_src(host, src, timeout) -> (code, stdout) | None     'python -X utf8 -B -c <src>' on the desktop (replaces src-on-stdin).

A command that is plain 'python ...' or 'powershell ...' (no shell syntax) goes as run(argv): NO PowerShell start on the desktop,
'$HOME' / '$env:USERPROFILE' / a leading '~' resolved with the desktop's own home (read once per process). Anything else goes as
desk_pipe.ps(snippet): saves the handshake only. The text is stdout when the code is 0, else stdout + stderr (desktop_node.run's shape).
REUSE-CHECKED: desk_pipe.py (the transport, wrapped here), desktop_node.run (an ssh runner per tool; none maps ssh argv onto the pipe), desktop_gate/hunter (no ssh door).
Left on plain ssh: the Wi-Fi alias, long-lived tunnels (-N), scp, streaming/stdin-held calls. B4L_DESK_CALL_PLAIN=1 forces plain ssh.
"""
import os
import re
import sys

CABLE = 'b4l-desktop'
_HOME = {}
_META = re.compile(r'[;|&<>`()%{}]')
_RUNNABLE = ('python', 'python.exe', 'powershell', 'powershell.exe')


def _pipe():
    if os.environ.get('B4L_DESK_CALL_PLAIN'):
        return None
    try:
        cc = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter')
        if cc not in sys.path:
            sys.path.append(cc)
        import desk_pipe
        return desk_pipe
    except Exception:  # noqa: BLE001 - no pipe module: plain ssh
        return None


def _split(cmd):
    """whitespace split honouring double quotes, no escapes (a backslash is a Windows path); None when it has shell syntax"""
    toks, cur, inq, had = [], '', False, False
    for ch in cmd:
        if ch == '"':
            inq, had = not inq, True
        elif ch.isspace() and not inq:
            if cur or had:
                toks.append(cur)
            cur, had = '', False
        else:
            if not inq and _META.match(ch):
                return None
            cur += ch
    if inq:
        return None
    if cur or had:
        toks.append(cur)
    return toks


def _home(pipe):
    if 'h' not in _HOME:
        c, out, _e = pipe.run(['python', '-c', 'import os;print(os.path.expanduser("~"))'], timeout=30)
        _HOME['h'] = (out.strip().splitlines() or [''])[-1].strip() if c == 0 else ''
    return _HOME['h']


def _expand(tok, pipe):
    if '$' not in tok and not tok.startswith('~'):
        return tok
    h = _home(pipe)
    if not h:
        return None
    tok = re.sub(r'\$(?:HOME|env:USERPROFILE)', lambda m: h, tok)
    if tok.startswith('~'):
        tok = h + tok[1:]
    return None if '$' in tok else tok


def _argv(cmd, pipe):
    toks = _split(cmd)
    if not toks or toks[0].lower() not in _RUNNABLE:
        return None
    out = [_expand(t, pipe) for t in toks]
    return None if any(t is None for t in out) else out


def _lf(s):
    """the pipe's output has CRLF where plain ssh (text mode) gave LF: callers see the same text either way"""
    return (s or '').replace('\r\n', '\n')


def _shape(r):
    c, out, err = r
    return (-1 if c is None else c), (_lf(out) if c == 0 else _lf(out) + _lf(err))


def _list_argv(rest, pipe):
    """an argv list of 2+ items after the host: the remote program gets it item by item, intact (a space inside an item
    keeps its quoting). Only a leading $HOME / $env:USERPROFILE / ~ of an item is resolved. None = the pipe cannot carry
    it exactly (not python/powershell and an item has a space or a quote): plain ssh."""
    if str(rest[0]).lower() not in _RUNNABLE:
        return None
    out = []
    for t in (str(a) for a in rest):
        if t.startswith(('$HOME', '$env:USERPROFILE', '~')):
            t = _expand(t, pipe)
            if t is None:
                return None
        out.append(t)
    return out


def ps_call(host, snippet, timeout=30):
    """a PowerShell snippet on the desktop over the pipe -> (code, text) | None (not the cable alias, or no pipe: plain ssh)"""
    if host != CABLE:
        return None
    pipe = _pipe()
    if pipe is None:
        return None
    try:
        return _shape(pipe.ps(snippet, timeout=timeout))
    except Exception:  # noqa: BLE001
        return None


def ssh_call(argv, timeout=30, host=CABLE):
    if not argv or os.path.basename(str(argv[0])).lower() not in ('ssh', 'ssh.exe'):
        return None
    i = 1
    while i < len(argv) and argv[i] == '-o':
        i += 2
    if i >= len(argv) - 1 or str(argv[i]).startswith('-') or argv[i] != host:
        return None
    rest = [str(a) for a in argv[i + 1:]]
    pipe = _pipe()
    if pipe is None:
        return None
    try:
        if len(rest) > 1:
            a = _list_argv(rest, pipe)
            if a is not None:
                return _shape(pipe.run(a, timeout=timeout))
            if any(re.search(r'[\s"\']', t) for t in rest[1:]):
                return None          # a quoted item the snippet join would lose: plain ssh
        cmd = ' '.join(rest)
        a = _argv(cmd, pipe)
        return _shape(pipe.run(a, timeout=timeout) if a else pipe.ps(cmd, timeout=timeout))
    except Exception:  # noqa: BLE001 - a pipe fault never breaks a caller: plain ssh
        return None


def python_src(host, src, timeout=30):
    if host != CABLE:
        return None
    pipe = _pipe()
    if pipe is None:
        return None
    try:
        return _shape(pipe.run(['python', '-X', 'utf8', '-B', '-c', src], timeout=timeout))
    except Exception:  # noqa: BLE001
        return None
