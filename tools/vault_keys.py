#!/usr/bin/env python
"""vault_keys.py - THE ONE PLACE OUR KEYS LIVE: the vault on the Vultr box (~/.bull4life_agents/providers.env).

The admin, 2026-10-14: "all keys should be on the vulter server on our vault not spread all over the place.. come on be
more orgnaized when you work". A tool asks for a key by its NAME; the value comes over ssh (one call, held in this
process's memory only), never printed, never written to a file. On a runner (no ssh to the box) the key comes from the
job's own environment under the same name (the fleet repository's secrets), and the vault is not asked.

    from vault_keys import key            key('NOUS_KEY_A1') -> the value, or '' when the vault has no such name
    python tools/vault_keys.py --names    the names in the vault, grouped by provider (no value)
    python tools/vault_keys.py --reads    the key reads of the last 24 hours: name, program, machine, time (no value)
    python tools/vault_keys.py --replace NAME  a NEW value for a key already there (stdin); refused when NAME is not there
    python tools/vault_keys.py --add NAME  a NEW key: its value read from stdin, never shown; refused when NAME is already there
    python tools/vault_keys.py --selftest

THE READ LOG (X6.a, opus_boost 10-17 15:59Z; the admin 10-15 "leave the keys as they are"): every key read writes one row
to ~/.b4l_key_reads.jsonl (B4L_KEY_READ_LOG overrides the path): the key's name, the program that read it, the machine,
the time, where it came from (env or vault), whether it was found, and the key's set date. The set date comes from the
vault: a line "# set NAME YYYY-MM-DD", or an "added YYYY-MM-DD" comment on the key's own line or on the line directly above
it (that key only). A key with none of these reads 'unknown', never a guessed date.
A row never holds a value. Nothing here revokes, rotates or renames a key.

Names, by account: OR_KEY_<ACCOUNT> (OpenRouter), OPENCODE_KEY_<ACCOUNT>, ATRIA_API_KEY[_<ACCOUNT>], NOUS_KEY_<ACCOUNT>,
ORCA_API_KEY, VERCEL_AI_GATEWAY_KEY, OPENROUTER_JEV_API_KEY (JEV only). OPENROUTER_API_KEY(_2) are the box tools' aliases.
"""
import calendar
import json
import os
import re
import socket
import subprocess
import sys
import time

HOST = os.environ.get('B4L_VAULT_HOST') or 'bull4life@xxxxxxxxxxxxx'
FILE = '~/.bull4life_agents/providers.env'
# VAULT-GIT-SSH (engine 11-28, DESKTOP-KEYS t_2611282016223c991c, measured on the desktop): Windows' own OpenSSH client
# (OpenSSH_for_Windows 9.5p2) hangs past 100 s on the vault read - the box runs the command, the reply never arrives, and
# a refused command's short stderr line does come back - while Git's OpenSSH (10.6p1) on the same machine reads the same
# file in 8 s. So capella and antares loaded no key since 11-25 and refused every DM. Git's ssh is used wherever it is
# installed; B4L_SSH names another; plain 'ssh' (PATH) otherwise.
GIT_SSH = os.path.join(os.environ.get('ProgramFiles') or r'C:\Program Files', 'Git', 'usr', 'bin', 'ssh.exe')


def ssh_exe(env=None, exists=os.path.exists):
    """the ssh client the vault reads use (pure but for the existence check)"""
    env = os.environ if env is None else env
    if env.get('B4L_SSH'):
        return env['B4L_SSH']
    return GIT_SSH if os.name == 'nt' and exists(GIT_SSH) else 'ssh'
READ_LOG = os.environ.get('B4L_KEY_READ_LOG') or os.path.join(os.path.expanduser('~'), '.b4l_key_reads.jsonl')
NAMES_MAP = os.environ.get('B4L_KEY_NAMES_MAP') or os.path.join(os.path.expanduser('~'), '.b4l_key_names_map.json')
_CACHE = {}
_SETS = {}                              # NAME -> YYYY-MM-DD, from the vault's "# set NAME DATE" lines only
_LOADED_AT = 0.0                        # when the cache was last built from the vault (epoch seconds); 0 = never loaded
_CACHE_TTL_DEFAULT = 60                 # a revoked key stops answering within this many seconds (one minute)
SET_RE = re.compile(r'^\s*#\s*set\s+([A-Z][A-Z0-9_]*)\s+(\d{4}-\d{2}-\d{2})\s*$')
ADDED_RE = re.compile(r'\badded\s+(\d{4}-\d{2}-\d{2})\b')


def _clean(v):
    return v.strip().strip('"').strip("'").strip()


def parse_vault(text):
    """the vault's text -> ({NAME: value}, {NAME: set date}). Pure: no ssh, no file. Values are returned to the caller only.
    A set date is (1) a "# set NAME YYYY-MM-DD" line, or (2) an "added YYYY-MM-DD" comment on the key's own line, or
    (3) an "added YYYY-MM-DD" comment on the line directly above the key's line (that key only, never a block of keys)."""
    values, sets = {}, {}
    lines = text.splitlines()
    for i, line in enumerate(lines):
        m = SET_RE.match(line)
        if m:
            sets[m.group(1)] = m.group(2)
            continue
        m = re.match(r'^\s*(?:export\s+)?([A-Z][A-Z0-9_]*)\s*=\s*(.*)$', line)
        if not m:
            continue
        name = m.group(1)
        values.setdefault(name, _clean(m.group(2)))
        own = ADDED_RE.search(line.split(' #', 1)[1]) if ' #' in line else None
        above = ADDED_RE.search(lines[i - 1]) if i > 0 and lines[i - 1].lstrip().startswith('#') else None
        if name not in sets and (own or above):
            sets[name] = (own or above).group(1)
    return values, sets


def _local_vault():
    """a vault FILE on this machine, named by B4L_VAULT_LOCAL: the selftest's temp vault. Unset in every real use."""
    return os.environ.get('B4L_VAULT_LOCAL') or ''


def _cache_ttl():
    """seconds a cached vault stays fresh; after this a revoke is noticed. Default 60 (one minute)."""
    try:
        return int(os.environ.get('B4L_VAULT_CACHE_TTL') or _CACHE_TTL_DEFAULT)
    except (TypeError, ValueError):
        return _CACHE_TTL_DEFAULT


def _cache_expired():
    """True when the cached vault is older than its TTL, so a revoke is picked up within the minute."""
    global _LOADED_AT
    if _LOADED_AT <= 0:
        return False                       # never loaded through _load(), or a manually populated cache (tests)
    return (time.time() - _LOADED_AT) >= _cache_ttl()


def _load_local(path):
    global _LOADED_AT
    try:
        values, sets = parse_vault(open(path, encoding='utf-8').read())
    except OSError:
        if '__loaded__' in _CACHE:            # keep serving the cached values; try again one TTL later
            _LOADED_AT = time.time()
        return False
    # rebuild: a key revoked on disk (removed from the vault) leaves the cache within the TTL
    for k in [k for k in list(_CACHE) if k != '__loaded__' and k not in values]:
        del _CACHE[k]
    for k, v in values.items():
        _CACHE[k] = v
    for k in [k for k in list(_SETS) if k not in sets]:
        del _SETS[k]
    _SETS.update(sets)
    _CACHE['__loaded__'] = '1'
    _LOADED_AT = time.time()
    return True


def _load():
    """the whole vault in ONE ssh connection, into this process's memory (10-14: the box resets rapid back-to-back
    connections, and a key read one connection at a time came back empty); one retry after a pause"""
    global _LOADED_AT
    if _local_vault():
        return _load_local(_local_vault())
    for attempt in range(3):
        try:
            r = subprocess.run([ssh_exe(), '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=20', HOST, 'cat %s' % FILE],
                               stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=60)
            if r.returncode == 0 and r.stdout:
                values, sets = parse_vault(r.stdout)
                for k in [k for k in list(_CACHE) if k != '__loaded__' and k not in values]:
                    del _CACHE[k]
                for k, v in values.items():
                    _CACHE[k] = v
                for k in [k for k in list(_SETS) if k not in sets]:
                    del _SETS[k]
                _SETS.update(sets)
                _CACHE['__loaded__'] = '1'
                _LOADED_AT = time.time()
                return True
        except (OSError, subprocess.SubprocessError):
            pass
        if attempt < 2:
            time.sleep(10 * (attempt + 1))                  # 10 s, then 20 s: the box refuses bursts of connections
    if '__loaded__' in _CACHE:            # keep serving the cached values; try again one TTL later
        _LOADED_AT = time.time()
    return False


def load_names_map(path=None):
    """engine's key-names map (opus_boost 10-17 16:37Z), the one file at ~/.b4l_key_names_map.json:
    {"names": [{"account", "vault", "old", "new"}, ...], ...}. Only "vault" and "new" are read of each
    row; every other key is ignored. Returns {public name: vault name}. A missing file is an empty
    map. A file in another shape reads as no map, with one line that says so. Nothing from the map is ever printed."""
    target = path or NAMES_MAP
    if not os.path.exists(target):
        return {}
    try:
        raw = json.load(open(target, encoding='utf-8'))
    except (OSError, ValueError):
        print('key names map: not readable as JSON, read as no map', flush=True)
        return {}
    rows = raw.get('names') if isinstance(raw, dict) else None
    if not isinstance(rows, list):
        print('key names map: not in the expected shape (a "names" list), read as no map', flush=True)
        return {}
    out = {}
    for row in rows:
        if not isinstance(row, dict):
            continue
        vault, public = str(row.get('vault') or ''), str(row.get('new') or '')
        if re.fullmatch(r'[A-Z][A-Z0-9_]{1,63}', vault) and re.fullmatch(r'[A-Z][A-Z0-9_]{1,63}', public):
            out[public] = vault
    return out


def public_of(vault):
    """the public name the map gives a vault name, or '' (never a guess)"""
    for public, v in load_names_map().items():
        if v == vault:
            return public
    return ''


def note_read(name, found, source, path=None, target=None):
    """ONE ROW for one key read (X6.a). The row holds the name asked for, the public name the map gives the key, and the
    facts about the read, never the value and never the vault name of a key read by its public name."""
    target = target or name
    row = {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'name': name,
           'public_name': public_of(target) if source == 'vault' else '',
           'program': os.path.basename(sys.argv[0] or '') or 'interactive', 'machine': socket.gethostname(),
           'source': source, 'found': bool(found),
           'set': _SETS.get(target, 'unknown') if source == 'vault' else 'unknown'}
    path = path or READ_LOG
    with open(path, 'a', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(row, ensure_ascii=False) + '\n')
    return row


def reads_since(hours=24, path=None, now=None):
    """the key reads of the last hours (names and facts only), oldest first"""
    path = path or READ_LOG
    now = now or time.time()
    out = []
    if not os.path.exists(path):
        return out
    for line in open(path, encoding='utf-8', errors='replace'):
        try:
            row = json.loads(line)
            t = calendar.timegm(time.strptime(row['at'], '%Y-%m-%dT%H:%M:%SZ'))
        except (ValueError, KeyError, TypeError):
            continue
        if now - hours * 3600 <= t <= now + 60:
            out.append(row)
    return out


def key(name):
    """the value of one key by its NAME: the environment first (a runner), else the vault (read once per process)"""
    if not re.fullmatch(r'[A-Z][A-Z0-9_]{1,63}', name or ''):
        raise ValueError('a key name is upper-case letters, digits and _')
    if os.environ.get(name):
        note_read(name, True, 'env')
        return os.environ[name]
    if '__loaded__' not in _CACHE or _cache_expired():
        _load()
    target = name if name in _CACHE else load_names_map().get(name, name)   # a public name goes to its vault name
    value = _CACHE.get(target, '')
    note_read(name, bool(value), 'vault', target=target)
    return value


def all_keys():
    """every key of the vault as {NAME: value}, one connection (the same door as key(); for tools that list all names)"""
    if '__loaded__' not in _CACHE or _cache_expired():
        _load()
    out = {k: v for k, v in _CACHE.items() if k != '__loaded__' and v}
    for k in out:
        note_read(k, True, 'vault')
    return out


def names():
    r = subprocess.run([ssh_exe(), '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=20', HOST, "grep -oE '^(export )?[A-Z0-9_]+=' %s" % FILE],
                       stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=60)
    return [l.replace('export ', '').rstrip('=') for l in (r.stdout or '').split()]


# ---- the write door (ENGINE-USERRUNNERS, 10-20): a user's GitHub token goes in by NAME and comes out by NAME ----
WRITE_PREFIXES = ('GH_RUNNER_',)        # the only names put/delete touch: a user's runner token, never a fleet key
WRITE_LOG = os.environ.get('B4L_KEY_WRITE_LOG') or os.path.join(os.path.expanduser('~'), '.b4l_key_writes.jsonl')
VALUE_RE = re.compile(r'[A-Za-z0-9_.=+/-]{8,300}')      # a token: no space, quote, newline or '#' (a vault line stays one line)


def _writable(name):
    if not re.fullmatch(r'[A-Z][A-Z0-9_]{1,63}', name or ''):
        raise ValueError('a key name is upper-case letters, digits and _')
    if not name.startswith(WRITE_PREFIXES):
        raise ValueError('only a user token name (%s<id>) may be put or deleted here' % WRITE_PREFIXES[0])


# THE EDIT (engine's rework, the lead 20:59Z): ONE program does a put or a delete where the vault lives, in one process,
# under an exclusive lock on <vault>.lock, the value on stdin only. It refuses an edit that would change any other key
# name, keeps <vault>.prev (every other key, never this name's line, so a revoked or rotated token leaves no copy) and
# moves the new file into place. The same text runs on the box (ssh python3) and here on the selftest's temp vault, so
# what is tested is what runs. The laptop never reads the vault's other values to write one.
EDIT_SRC = r'''
import os
import re
import sys

SET_RE = re.compile(r'^\s*#\s*set\s+([A-Z][A-Z0-9_]*)\s+(\d{4}-\d{2}-\d{2})\s*$')
KEY_RE = re.compile(r'^\s*(?:export\s+)?([A-Z][A-Z0-9_]*)\s*=')


def put_text(text, name, value, today):
    """the vault's text with NAME set to value, a "# set NAME DATE" line just above it. Pure. An old line of that name is
    replaced where it stood (and its old set line dropped); a new name goes at the end; every other line is kept as it was."""
    out, done = [], False
    pair = ['# set %s %s' % (name, today), '%s=%s' % (name, value)]
    for line in text.splitlines():
        m = SET_RE.match(line)
        if m and m.group(1) == name:
            continue
        m = KEY_RE.match(line)
        if m and m.group(1) == name:
            if not done:
                out.extend(pair)
                done = True
            continue
        out.append(line)
    if not done:
        out.extend(pair)
    return '\n'.join(out) + '\n'


def delete_text(text, name):
    """(the vault's text without NAME and its set line, whether NAME was there). Pure."""
    out, found = [], False
    for line in text.splitlines():
        m = SET_RE.match(line)
        if m and m.group(1) == name:
            continue
        m = KEY_RE.match(line)
        if m and m.group(1) == name:
            found = True
            continue
        out.append(line)
    return ('\n'.join(out) + '\n' if out else ''), found


def key_names(text):
    return sorted({m.group(1) for m in (KEY_RE.match(l) for l in text.splitlines()) if m})


def kept_others(old, new, name, action):
    """the edit keeps every other key name and nothing else changes in the list: NAME is there after a put, gone after a delete"""
    others = set(key_names(old)) - {name}
    return (set(key_names(new)) - {name}) == others and ((name in key_names(new)) == (action in ('put', 'add', 'replace')))


def _write(path, text):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    try:
        os.chmod(path, 0o600)
    except OSError:
        pass


def edit(path, action, name, today, value):
    """(what happened, exit code): 'ok' 0, 'absent' 0 (a delete of a name that is not there), 'refused ...' 3, 'unreadable' 4"""
    lock = open(path + '.lock', 'a')
    unlock = None
    try:
        try:
            import fcntl
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        except ImportError:                                             # Windows: the selftest's temp vault
            import msvcrt
            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK, 1)
            unlock = msvcrt
        try:
            with open(path, encoding='utf-8') as f:
                old = f.read()
        except OSError:
            return 'unreadable', 4
        if action == 'add' and name in key_names(old):
            return 'refused: the name is already in the vault', 3
        if action == 'replace' and name not in key_names(old):
            return 'refused: the name is not in the vault', 3
        if action in ('put', 'add', 'replace'):
            new = put_text(old, name, value, today)
        else:
            new, found = delete_text(old, name)
            if not found:
                return 'absent', 0
        if not kept_others(old, new, name, action):
            return 'refused: the edit would change another key', 3
        _write(path + '.prev', delete_text(old, name)[0])
        _write(path + '.new', new)
        os.replace(path + '.new', path)
        return 'ok', 0
    finally:
        if unlock is not None:
            lock.seek(0)
            unlock.locking(lock.fileno(), unlock.LK_UNLCK, 1)
        lock.close()


if __name__ == '__main__':
    action, name, today, path = sys.argv[1:5]
    value = sys.stdin.read().strip() if action in ('put', 'add', 'replace') else None
    said, code = edit(os.path.expanduser(path), action, name, today, value)
    print('%s %s: %s' % (action, name, said))
    sys.exit(code)
'''
_EDIT = {'__name__': 'vault_edit'}
exec(EDIT_SRC, _EDIT)                                                   # the same code: here (the temp vault) and on the box
put_text, delete_text = _EDIT['put_text'], _EDIT['delete_text']
EDIT_B64 = __import__('base64').b64encode(EDIT_SRC.encode('utf-8')).decode('ascii')


def _run_edit(action, name, today, value=None):
    """(it worked, the one line the edit said: never a value). The real vault: one ssh session to the box, the program as
    base64 text in the command, the value by stdin. The selftest's temp vault (B4L_VAULT_LOCAL): the same program here."""
    if _local_vault():
        cmd = [sys.executable, '-c', EDIT_SRC, action, name, today, _local_vault()]
    else:
        cmd = [ssh_exe(), '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=20', HOST,
               'python3 -c "$(echo %s | base64 -d)" %s %s %s %s' % (EDIT_B64, action, name, today, FILE)]
    try:
        r = subprocess.run(cmd, input=value or '', capture_output=True, text=True, timeout=90)
    except (OSError, subprocess.SubprocessError):
        return False, 'no answer'
    said = ((r.stdout or '').strip().splitlines() or [''])[-1][:200]
    return r.returncode == 0, said


def note_write(name, action, ok, path=None):
    """ONE ROW for one put or delete: the name, the action, the program, the machine, the time, whether it worked. Never a value."""
    row = {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'name': name, 'action': action, 'ok': bool(ok),
           'program': os.path.basename(sys.argv[0] or '') or 'interactive', 'machine': socket.gethostname()}
    with open(path or WRITE_LOG, 'a', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(row, ensure_ascii=False) + '\n')
    return row


def put(name, value, today=None):
    """put a user's token into the vault under NAME (GH_RUNNER_<id> only): True when it is written. The value is held in memory
    and goes by stdin to the edit; it is never printed, never in a file but the vault, never in a log row."""
    _writable(name)
    if not isinstance(value, str) or not VALUE_RE.fullmatch(value):
        raise ValueError('not a token (8 to 300 letters, digits and _.=+/- only)')
    today = today or time.strftime('%Y-%m-%d', time.gmtime())
    ok, said = _run_edit('put', name, today, value)
    ok = ok and said.endswith(': ok')
    if ok:
        _CACHE[name] = value
        _SETS[name] = today
    note_write(name, 'put', ok)
    return ok


def replace(name, value, today=None):
    """(the admin, 10-21: "add the replace bottom as well") a new value for a key ALREADY in the vault, any provider: True when
    written. Refused when the name is not there (a new name goes through add). The old value leaves no copy: <vault>.prev
    never holds the edited name's line. The value goes by stdin only; never printed, never in a log row."""
    return _write_door('replace', name, value, today)


def add(name, value, today=None):
    """(the admin, 10-21: "save the keys into our vault") a NEW key of any provider: True when it is written. Refused when the
    name is already in the vault: the check runs inside the edit, under the lock, so a fleet key is never overwritten here (a
    change of an existing key stays the admin's own). The value goes by stdin only; never printed, never in a log row."""
    return _write_door('add', name, value, today)


def _write_door(action, name, value, today=None):
    """add or replace: the name and value checks, one locked edit where the vault lives, one log row (never a value)"""
    if not re.fullmatch(r'[A-Z][A-Z0-9_]{1,63}', name or ''):
        raise ValueError('a key name is upper-case letters, digits and _')
    if not isinstance(value, str) or not VALUE_RE.fullmatch(value):
        raise ValueError('not a token (8 to 300 letters, digits and _.=+/- only)')
    today = today or time.strftime('%Y-%m-%d', time.gmtime())
    ok, said = _run_edit(action, name, today, value)
    ok = ok and said.endswith(': ok')
    if ok:
        _CACHE[name] = value
        _SETS[name] = today
    note_write(name, action, ok)
    return ok


def delete(name):
    """take NAME out of the vault (GH_RUNNER_<id> only): True when it is gone (also when it was not there), False when the vault
    could not be read or written. The cache forgets it first, so nothing in this process can use it again."""
    _writable(name)
    _CACHE.pop(name, None)
    _SETS.pop(name, None)
    ok, said = _run_edit('delete', name, time.strftime('%Y-%m-%d', time.gmtime()))
    ok = ok and (said.endswith(': ok') or said.endswith(': absent'))
    note_write(name, 'delete', ok)
    return ok


def selftest():
    import tempfile
    ok = []

    def check(c, what):
        ok.append(bool(c))
        print('%s %s' % ('ok  ' if c else 'FAIL', what))
    try:
        key('bad name; rm -rf')
        check(False, 'a name that is not a plain NAME is refused')
    except ValueError:
        check(True, 'a name that is not a plain NAME is refused (nothing reaches the shell)')
    tmp = tempfile.mkdtemp(prefix='vault_keys_selftest_')
    log = os.path.join(tmp, 'reads.jsonl')
    planted = 'PLANTED-VALUE-7731'
    text = ('# set PLANT_KEY_A 2026-10-01\n'
            'PLANT_KEY_A=%s\n'
            'PLANT_KEY_B="PLANTED-VALUE-9920"\n'
            '# a note with no set line\n'
            'PLANT_OWN=PLANTED-VALUE-5511  # added 2026-08-28\n'
            '# added 2026-09-18 (planted, the line above)\n'
            'PLANT_ABOVE=PLANTED-VALUE-6612\n'
            '# added 2026-07-07 (a group comment)\n'
            'PLANT_FIRST=PLANTED-VALUE-7713\n'
            'PLANT_SECOND=PLANTED-VALUE-8814\n'
            '# added 2026-06-06 (two lines above, not the key\'s own line)\n'
            '\n'
            'PLANT_FAR=PLANTED-VALUE-9915\n') % planted
    values, sets = parse_vault(text)
    check(values.get('PLANT_KEY_A') == planted and values.get('PLANT_KEY_B') == 'PLANTED-VALUE-9920',
          'the planted vault text gives the values (in memory only)')
    check(sets.get('PLANT_KEY_A') == '2026-10-01', 'a "# set NAME DATE" line gives that key its date')
    check(sets.get('PLANT_OWN') == '2026-08-28', 'an "added DATE" comment on the key\'s own line is its set date')
    check(sets.get('PLANT_ABOVE') == '2026-09-18', 'an "added DATE" comment on the line directly above is the set date of that key')
    check(sets.get('PLANT_FIRST') == '2026-07-07' and 'PLANT_SECOND' not in sets,
          'a group comment dates only the key on the line directly under it, never the next key')
    check('PLANT_FAR' not in sets and 'PLANT_B' not in sets and 'PLANT_KEY_B' not in sets,
          'an "added" comment two lines above, and a key with no comment, get no date')
    _SETS.clear()
    _SETS.update(sets)
    row = note_read('PLANT_KEY_A', True, 'vault', path=log)
    check(row['set'] == '2026-10-01' and row['name'] == 'PLANT_KEY_A' and row['found'] is True and row['source'] == 'vault',
          'one read makes one row: the name, the set date, found, the source')
    row_b = note_read('PLANT_KEY_B', True, 'vault', path=log)
    check(row_b['set'] == 'unknown', 'a key with no set line reads "unknown", never a guessed date')
    check(all(k in row for k in ('at', 'program', 'machine', 'source', 'found', 'set')) and row['machine'] and row['program'],
          'the row carries the time, the program and the machine')
    text_log = open(log, encoding='utf-8').read()
    check(planted not in text_log and 'PLANTED-VALUE-9920' not in text_log,
          'the planted values are found in no row')
    os.environ['B4L_TEST_KEY_X'] = 'value-from-env'
    os.environ['B4L_KEY_READ_LOG'] = log
    global READ_LOG
    READ_LOG = log
    before = len(reads_since(24, path=log))
    got = key('B4L_TEST_KEY_X')
    after = reads_since(24, path=log)
    check(got == 'value-from-env', 'a runner: the environment answers first, the vault is not asked')
    check(len(after) == before + 1 and after[-1]['source'] == 'env' and after[-1]['set'] == 'unknown',
          'an environment read makes one row with source env and no set date')
    check('value-from-env' not in open(log, encoding='utf-8').read(), 'the env value is found in no row')
    check(all('value' not in r for r in after), 'the 24 hour list holds names and facts only')
    old = os.path.join(tmp, 'old.jsonl')
    with open(old, 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps({'at': '2026-10-10T00:00:00Z', 'name': 'OLD', 'source': 'vault', 'found': True, 'set': 'unknown'}) + '\n')
    check(reads_since(24, path=old, now=calendar.timegm(time.strptime('2026-10-17T12:00:00Z', '%Y-%m-%dT%H:%M:%SZ'))) == [],
          'a read older than 24 hours is not listed')
    check(_clean(' "abc" ') == 'abc', 'quotes and spaces around a value are dropped')
    # the door map (opus_boost 10-17 16:35Z): a public name reads its vault name's value; an old vault name works as before;
    # a name in neither reads ''; the value and the old vault name appear in no row of a public-name read
    global NAMES_MAP
    NAMES_MAP = os.path.join(tmp, 'names_map.json')
    with open(NAMES_MAP, 'w', encoding='utf-8', newline='\n') as f:
        json.dump({'schema': 'planted', 'repo': 'planted/repo', 'names': [{'account': 'PLANT-ACCOUNT', 'vault': 'PLANT_OLD_VAULT_NAME',
                                                                         'old': 'PLANT_OLD_PUBLIC', 'new': 'PLANT_NEW_PUBLIC_NAME'},
                                                                        {'account': 'PLANT-ACCOUNT-2', 'vault': 'PLANT_OTHER_VAULT',
                                                                         'old': 'PLANT_OTHER_OLD', 'new': 'PLANT_OTHER_PUBLIC'}]}, f)
    _CACHE.clear()
    _CACHE['__loaded__'] = '1'
    _CACHE['PLANT_OLD_VAULT_NAME'] = 'PLANTED-VALUE-4412'
    mlog = os.path.join(tmp, 'map_reads.jsonl')
    READ_LOG = mlog
    check(key('PLANT_NEW_PUBLIC_NAME') == 'PLANTED-VALUE-4412', 'a public name gives its vault name\'s value')
    rows_m = reads_since(24, path=mlog)
    check(len(rows_m) == 1 and rows_m[0]['name'] == 'PLANT_NEW_PUBLIC_NAME' and rows_m[0]['public_name'] == 'PLANT_NEW_PUBLIC_NAME'
          and rows_m[0]['found'] is True, 'the row names the public name and the map\'s public name, and says found')
    mtext = open(mlog, encoding='utf-8').read()
    check('PLANT_OLD_VAULT_NAME' not in mtext and 'PLANTED-VALUE-4412' not in mtext,
          'the old vault name and the value appear in no row of a public-name read')
    check(key('PLANT_NOWHERE_NAME') == '', 'a name in neither the vault nor the map reads empty')
    check(key('PLANT_OLD_PUBLIC') == '' and load_names_map().get('PLANT_OLD_PUBLIC') is None,
          'the old public name is never a key of the map: it is ignored, so it reads empty')
    other = os.path.join(tmp, 'other_shape.json')
    with open(other, 'w', encoding='utf-8', newline='\n') as f:
        json.dump({'PLANT_OLD_VAULT_NAME': 'PLANT_NEW_PUBLIC_NAME'}, f)
    NAMES_MAP_SAVE = NAMES_MAP
    NAMES_MAP = other
    check(load_names_map() == {} and key('PLANT_NEW_PUBLIC_NAME') == '',
          'a file in another shape reads as no map: the new name reads empty')
    NAMES_MAP = NAMES_MAP_SAVE
    olog = os.path.join(tmp, 'old_reads.jsonl')
    READ_LOG = olog
    check(key('PLANT_OLD_VAULT_NAME') == 'PLANTED-VALUE-4412', 'an old vault name still works as before')
    check('PLANTED-VALUE-4412' not in open(olog, encoding='utf-8').read(), 'the value is in no row of an old-name read')
    # the write door (ENGINE-USERRUNNERS): a user's token goes into a TEMP vault and out of it again; nothing real is touched
    import contextlib
    import io
    global WRITE_LOG
    vtmp, wlog = os.path.join(tmp, 'temp_vault.env'), os.path.join(tmp, 'writes.jsonl')
    WRITE_LOG = wlog
    os.environ['B4L_VAULT_LOCAL'] = vtmp
    secret, secret2 = 'PLANTEDTOKEN0123456789abcdef', 'ROTATEDTOKEN9876543210fedcba'
    base = '# a fleet key\nFLEET_KEY_A=PLANTED-FLEET-1\n# set FLEET_KEY_B 2026-09-01\nFLEET_KEY_B="PLANTED-FLEET-2"\n'
    with open(vtmp, 'w', encoding='utf-8', newline='\n') as f:
        f.write(base)
    said = io.StringIO()
    with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
        put_ok = put('GH_RUNNER_U1', secret, today='2026-10-20')
    after = open(vtmp, encoding='utf-8').read()
    check(put_ok and after == base + '# set GH_RUNNER_U1 2026-10-20\nGH_RUNNER_U1=%s\n' % secret,
          'put adds the name with its set date at the end and keeps every other line as it was')
    _CACHE.clear()
    _SETS.clear()
    check(key('GH_RUNNER_U1') == secret and _SETS.get('GH_RUNNER_U1') == '2026-10-20', 'the put name reads back by name, with its set date')
    with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
        put('GH_RUNNER_U1', secret2, today='2026-10-21')
    after = open(vtmp, encoding='utf-8').read()
    check(after == base + '# set GH_RUNNER_U1 2026-10-21\nGH_RUNNER_U1=%s\n' % secret2 and secret not in after,
          'a second put replaces the value and the date in place: one line, the old value gone')
    for bad_name, bad_value in (('FLEET_KEY_A', secret), ('OR_KEY_X', secret), ('GH_RUNNER_u1', secret), ('GH_RUNNER_U2', 'has a space 12345'),
                                ('GH_RUNNER_U2', 'line\nbreak12345'), ('GH_RUNNER_U2', 'short')):
        try:
            put(bad_name, bad_value)
            check(False, 'put refuses %r' % bad_name)
        except ValueError:
            check(open(vtmp, encoding='utf-8').read() == after, 'put refuses %r / %r and writes nothing' % (bad_name, bad_value[:8]))
    for bad_name in ('FLEET_KEY_A', 'GH_RUNNER_u1'):
        try:
            delete(bad_name)
            check(False, 'delete refuses %r' % bad_name)
        except ValueError:
            check(open(vtmp, encoding='utf-8').read() == after, 'delete refuses %r and writes nothing' % bad_name)
    with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
        gone = delete('GH_RUNNER_U1')
        again = delete('GH_RUNNER_U1')
    check(gone and again and open(vtmp, encoding='utf-8').read() == base, 'delete takes the name and its set line out: the vault is byte for byte what it was; deleting twice is the same')
    _CACHE.clear()
    check(key('GH_RUNNER_U1') == '' and 'GH_RUNNER_U1' not in _CACHE and key('FLEET_KEY_A') == 'PLANTED-FLEET-1',
          'a deleted name reads empty at once; the fleet keys are still there')
    leaks = []
    for root, _d, files in os.walk(tmp):
        for fn in files:
            body = open(os.path.join(root, fn), encoding='utf-8', errors='replace').read()
            leaks += [fn for s in (secret, secret2) if s in body]
    rows_w = [json.loads(ln) for ln in open(wlog, encoding='utf-8')]
    check(not leaks and secret not in said.getvalue() and secret2 not in said.getvalue(),
          'a token is found in no file (the temp vault included, once deleted), no log row and no printed line (%s)' % ', '.join(leaks))
    check(len(rows_w) == 4 and [r['action'] for r in rows_w] == ['put', 'put', 'delete', 'delete'] and all(r['ok'] and 'value' not in r for r in rows_w)
          and all(set(r) == {'at', 'name', 'action', 'ok', 'program', 'machine'} for r in rows_w), 'every put and delete makes one row of name, action, program, machine, time and result: no value')
    # the edit's own guards (engine's rework): the backup, the refusal, the lock, the command line
    prev = vtmp + '.prev'
    with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
        put('GH_RUNNER_P1', secret, today='2026-10-20')
        p1 = open(prev, encoding='utf-8').read()
        put('GH_RUNNER_P1', secret2, today='2026-10-21')
        p2 = open(prev, encoding='utf-8').read()
        delete('GH_RUNNER_P1')
        p3 = open(prev, encoding='utf-8').read()
    check(p1 == base and p2 == base and p3 == base and secret not in p1 + p2 + p3 and secret2 not in p1 + p2 + p3,
          'each edit keeps <vault>.prev with every other key as it was and never the edited name\'s line: a rotated or revoked '
          'token leaves no copy')
    good = _EDIT['put_text'](base, 'GH_RUNNER_P2', secret, '2026-10-20')
    bad = good.replace('FLEET_KEY_A=PLANTED-FLEET-1\n', '')
    check(_EDIT['kept_others'](base, good, 'GH_RUNNER_P2', 'put') and not _EDIT['kept_others'](base, bad, 'GH_RUNNER_P2', 'put')
          and not _EDIT['kept_others'](good, good, 'GH_RUNNER_P2', 'delete'),
          'the guard: an edit that keeps every other key passes; one that drops a fleet key, or a delete that leaves the name, fails')
    real_put_text = _EDIT['put_text']
    _EDIT['put_text'] = lambda text, name, value, today: real_put_text(text, name, value, today).replace('FLEET_KEY_A=PLANTED-FLEET-1\n', '')
    try:
        refused = _EDIT['edit'](vtmp, 'put', 'GH_RUNNER_P2', '2026-10-20', secret)
    finally:
        _EDIT['put_text'] = real_put_text
    check(refused[1] == 3 and refused[0].startswith('refused') and open(vtmp, encoding='utf-8').read() == base,
          'a faulty edit that would drop a fleet key is REFUSED and the vault stays byte for byte (%s)' % refused[0])
    import threading
    t_ok = {}

    def put_one(nm):
        t_ok[nm] = put(nm, secret, today='2026-10-20')
    with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
        ths = [threading.Thread(target=put_one, args=('GH_RUNNER_C%d' % i,)) for i in range(1, 5)]
        for th in ths:
            th.start()
        for th in ths:
            th.join()
        both = open(vtmp, encoding='utf-8').read()
        for i in range(1, 5):
            delete('GH_RUNNER_C%d' % i)
    check(all(t_ok.values()) and len(t_ok) == 4 and all(('GH_RUNNER_C%d=' % i) in both for i in range(1, 5))
          and 'FLEET_KEY_A=PLANTED-FLEET-1' in both and open(vtmp, encoding='utf-8').read() == base,
          'four puts at the same moment all land, one after another under the lock (no lost write), and the fleet keys stay')
    seen_cmd = []

    class _R:
        returncode, stdout, stderr = 0, 'put GH_RUNNER_P9: ok\n', ''
    real_run = subprocess.run
    subprocess.run = lambda cmd, **kw: (seen_cmd.append((cmd, kw.get('input'))), _R())[1]
    os.environ.pop('B4L_VAULT_LOCAL', None)
    try:
        ok_remote = _run_edit('put', 'GH_RUNNER_P9', '2026-10-20', secret)
    finally:
        subprocess.run = real_run
        os.environ['B4L_VAULT_LOCAL'] = vtmp
    line = ' '.join(seen_cmd[0][0]) if seen_cmd else ''
    check(ok_remote == (True, 'put GH_RUNNER_P9: ok') and secret not in line and seen_cmd[0][1] == secret
          and 'base64 -d' in line and 'put GH_RUNNER_P9 2026-10-20' in line and seen_cmd[0][0][0] == ssh_exe(),
          'the real vault: ONE ssh session runs the edit on the box; the token goes by stdin only, never on the command line')
    # the add door (the admin 10-21): a NEW name goes in with its set date; a name already there is refused, nothing written
    with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
        add_ok = add('PLANT_NEW_PROVIDER_KEY', secret, today='2026-10-21')
        mid = open(vtmp, encoding='utf-8').read()
        add_again = add('PLANT_NEW_PROVIDER_KEY', secret2, today='2026-10-22')
        add_fleet = add('FLEET_KEY_A', secret2, today='2026-10-22')
    check(add_ok and mid == base + '# set PLANT_NEW_PROVIDER_KEY 2026-10-21\nPLANT_NEW_PROVIDER_KEY=%s\n' % secret,
          'add puts a new name with its set date at the end and keeps every other line')
    check(not add_again and not add_fleet and open(vtmp, encoding='utf-8').read() == mid and secret2 not in mid,
          'add refuses a name already in the vault (its own, or a fleet key): the vault stays byte for byte')
    for bad_name, bad_value in (('bad name', secret), ('PLANT_X', 'has a space 12345'), ('PLANT_X', 'short')):
        try:
            add(bad_name, bad_value)
            check(False, 'add refuses %r' % bad_name)
        except ValueError:
            check(open(vtmp, encoding='utf-8').read() == mid, 'add refuses %r / %r and writes nothing' % (bad_name, bad_value[:8]))
    check(secret not in said.getvalue() and secret2 not in said.getvalue(), 'add prints no value')
    # the replace door (the admin 10-21): a name already there gets a new value in place; a missing name is refused
    with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
        rep_ok = replace('PLANT_NEW_PROVIDER_KEY', secret2, today='2026-10-22')
        after_rep = open(vtmp, encoding='utf-8').read()
        prev_rep = open(vtmp + '.prev', encoding='utf-8').read()
        rep_missing = replace('PLANT_NOT_THERE_KEY', secret, today='2026-10-22')
    check(rep_ok and after_rep == base + '# set PLANT_NEW_PROVIDER_KEY 2026-10-22\nPLANT_NEW_PROVIDER_KEY=%s\n' % secret2
          and secret not in after_rep and secret not in prev_rep,
          'replace sets the new value and date in place; the old value is in neither the vault nor .prev')
    check(not rep_missing and open(vtmp, encoding='utf-8').read() == after_rep, 'replace refuses a name not in the vault and writes nothing')
    check(secret not in said.getvalue() and secret2 not in said.getvalue(), 'replace prints no value')
    # revoked key stops answering within the minute (ENG-56, T30d/T32c): a key removed from the vault on disk is no longer
    # served once the cache's TTL (default 60s, one minute) elapses; a planted live key stays live. No real key is touched.
    global _LOADED_AT
    os.environ['B4L_VAULT_CACHE_TTL'] = '0'          # every read reloads, so the revoke is seen at once (<= 60s in production)
    rtmp = os.path.join(tmp, 'revoked_vault.env')
    live_value = 'PLANTED-LIVE-VALUE-1234'
    revoked_value = 'PLANTED-REVOKED-VALUE-5678'
    with open(rtmp, 'w', encoding='utf-8', newline='\n') as f:
        f.write('REVOKED_TEST_KEY=%s\nLIVE_TEST_KEY=%s\n' % (revoked_value, live_value))
    os.environ['B4L_VAULT_LOCAL'] = rtmp
    _CACHE.clear()
    _SETS.clear()
    _LOADED_AT = 0.0
    check(key('REVOKED_TEST_KEY') == revoked_value, 'before revoke: the planted key answers (live)')
    check(key('LIVE_TEST_KEY') == live_value, 'before revoke: the planted live key answers')
    with open(rtmp, 'w', encoding='utf-8', newline='\n') as f:
        f.write('LIVE_TEST_KEY=%s\n' % live_value)
    t0 = time.time()
    gone = key('REVOKED_TEST_KEY')
    elapsed = time.time() - t0
    check(gone == '', 'after revoke: the revoked key is refused (read as empty)')
    check(elapsed < 60, 'after revoke: refused within the minute (%.3fs)' % elapsed)
    check(key('LIVE_TEST_KEY') == live_value, 'after revoke: the planted live key is still live')
    rlog = os.path.join(tmp, 'revoked_reads.jsonl')
    READ_LOG = rlog
    _CACHE.clear()
    _SETS.clear()
    _LOADED_AT = 0.0
    key('REVOKED_TEST_KEY')
    key('LIVE_TEST_KEY')
    rtext = open(rlog, encoding='utf-8').read() if os.path.exists(rlog) else ''
    check(revoked_value not in rtext and live_value not in rtext, 'no key value appears in the read log')
    os.environ.pop('B4L_VAULT_CACHE_TTL', None)
    check(_cache_ttl() == 60, 'the production cache TTL is 60 seconds (one minute)')

    # back off after a failed reload (engine FIX): a box outage must not stall every key() call
    os.environ.pop('B4L_VAULT_LOCAL', None)
    _CACHE.clear()
    _SETS.clear()
    _CACHE['CACHED_KEY'] = 'CACHED-VALUE-9999'
    _CACHE['__loaded__'] = '1'
    _LOADED_AT = time.time() - 100           # expired, so the next key() tries to reload
    real_run = subprocess.run
    real_sleep = time.sleep
    slept = []
    time.sleep = lambda s: slept.append(s)
    calls = {'n': 0}
    def raising_run(*a, **kw):
        calls['n'] += 1
        raise subprocess.TimeoutExpired(cmd='ssh', timeout=60)
    subprocess.run = raising_run
    try:
        v1 = key('CACHED_KEY')
        attempts1 = calls['n']
        v2 = key('CACHED_KEY')
        attempts2 = calls['n']
        v3 = key('CACHED_KEY')
        attempts3 = calls['n']
    finally:
        subprocess.run = real_run
        time.sleep = real_sleep
    check(v1 == 'CACHED-VALUE-9999' and v2 == 'CACHED-VALUE-9999' and v3 == 'CACHED-VALUE-9999',
          'a failed reload keeps serving the cached value')
    check(attempts1 == 3, 'a failed reload tries 3 times (%d)' % attempts1)
    check(attempts2 == attempts1 and attempts3 == attempts1,
          'within the TTL the 2nd and 3rd calls make 0 ssh attempts (back off)')
    check(slept == [10, 20], 'a failed reload sleeps 10s then 20s (%s)' % slept)

    os.environ.pop('B4L_VAULT_LOCAL', None)
    import shutil
    shutil.rmtree(tmp, ignore_errors=True)                              # the temp vault and its planted values go with the test
    # VAULT-GIT-SSH: Git's ssh where it is installed (the desktop's Windows ssh hung on the read), B4L_SSH first, else 'ssh'
    check(ssh_exe({}, exists=lambda p: True) == (GIT_SSH if os.name == 'nt' else 'ssh')
      and ssh_exe({}, exists=lambda p: False) == 'ssh' and ssh_exe({'B4L_SSH': 'x.exe'}, exists=lambda p: True) == 'x.exe',
      "VAULT-GIT-SSH: the vault reads use Git's ssh when it exists, B4L_SSH when set, plain ssh otherwise")
    print('VAULT KEYS SELFTEST: %d of %d' % (sum(ok), len(ok)))
    return all(ok)


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(0 if selftest() else 1)
    if '--names' in sys.argv:
        groups = {}
        for n in names():
            p = n.split('_')[0]
            groups.setdefault(p, []).append(n)
        for p in sorted(groups):
            print('%-12s %s' % (p, ' '.join(groups[p])))
        sys.exit(0)
    if '--replace' in sys.argv:
        nm = sys.argv[sys.argv.index('--replace') + 1] if len(sys.argv) > sys.argv.index('--replace') + 1 else ''
        done = replace(nm, sys.stdin.readline().strip())
        print('replace %s: %s' % (nm, 'ok' if done else 'refused or failed (the name may not be in the vault)'))
        sys.exit(0 if done else 3)
    if '--add' in sys.argv:
        nm = sys.argv[sys.argv.index('--add') + 1] if len(sys.argv) > sys.argv.index('--add') + 1 else ''
        done = add(nm, sys.stdin.readline().strip())
        print('add %s: %s' % (nm, 'ok' if done else 'refused or failed (the name may already be in the vault)'))
        sys.exit(0 if done else 3)
    if '--reads' in sys.argv:
        for r in reads_since(24):
            print('%s  %-40s %-28s %-20s %-6s found=%s set=%s' % (r['at'], r['name'], r['program'], r['machine'],
                                                                 r['source'], r['found'], r['set']))
        sys.exit(0)
    print(__doc__)
