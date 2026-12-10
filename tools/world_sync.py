#!/usr/bin/env python3
"""world_sync.py - keep the hunts' world equal to live's, and say which world every gate ran in (engine, 11-04).

OFF SINCE 11-14 (WORLD-SYNC-RETIRE, engine 11-21): the box cron that ran `sync` every 10 min was turned off 11-14 02:01Z
(the admin: no engine load on the bot server; the old crontab is ~/engine_loop/crontab.before-1114b). Its copy
~/bybit_configs_live.json and world_sync.jsonl are frozen on 11-13 and prove nothing. Readers use the bot's own catalog
(~/omnibot_v2/bybit_configs.json; ship_route mark reads it once, read-only) or the hourly laptop copy with an age stop.
Do not restart the cron. The text below is how it worked while it ran.

The admin, 11-04 17:1xZ: "you dont keep the systems updated to the newset version as you go". Two faults of 11-04 were
the same fault: the hunts measured a world live no longer ran, and nothing said so.
  - the box copy of live's catalog (~/bybit_configs_live.json, the base of every hunt) was refreshed by hand after a
    ship; on 11-04 it was 10 days old (47 of 94 tags differed) before anyone looked;
  - the fan-world fix (stage2_ab 3e8deacb, 16:21Z) changed the world while gates were waiting on their rows, and a
    verdict did not record which world it came from.
This tool fixes both:
    python3 tools/world_sync.py sync        copy the bot's catalog over the hunts' copy when they differ (cron, every 10 min)
    python3 tools/world_sync.py report      the WaveTrend lengths each tag CAN set and the ones live TRADES, tag by tag (read only)
    python3 tools/world_sync.py stamp TAG   the world stamp of a tag: its live settings (all but the bot's order size),
                                            live's fan switches, and the code that builds every send's live arm
    python3 tools/world_sync.py check TAG STATE_JSON   CURRENT or STALE for each verdict in a hunt state file
    python3 tools/world_sync.py --selftest
coin_hunt's gates stamp each send and send again when the stamp moved while they waited, so a verdict is always read in
the world that is live when it is read. The bot's catalog is only read, never written.

__B4L_WT_OWN_N__ (row WORLD-OWN-N, engine 11-11): the second fault of the same family. The bot's live WaveTrend is ONE
state per (symbol, tf) at the config lengths (WT_N1..N4 = 748, 1, 1, 748 in omnibot_v2/config.py); a tag's own
wt_n1..wt_n4 settings are read only when the tag is named in the bot's B4L_WT_OWN_N_TAGS, and every other tag trades the
shared lengths whatever its settings say (omnibot_v2/candle_store.py:90-118, signal_engine.py:196-218). So a catalog copy
that carries a tag's own lengths made the hunts measure a world live does not run: NEAR9mW_C's catalog says wt_n3 3 while
live trades 1. `sync` now writes the catalog with that rule applied and logs which tags it neutralised. The list itself is
the bot's, read FIRST from the bot's own systemd drop-in (wt-own-n.conf, the very file its service loads - OWN-N-SOURCE
11-12: the hand-pinned copy lagged V58 and the 11:50Z sync kept ENA3mT_C at wt_n1 748 while the bot ran 30; read-only,
this tool never writes a bot file), then from B4L_WT_OWN_N_TAGS in this process's environment, else from
~/engine_loop/wt_own_n_tags.txt (one tag a line or comma separated); `sync` and `report` print which source answered.
With none of the three, the list is UNKNOWN and sync leaves the lengths exactly as the bot's catalog has
them - it never guesses a world; `report` still shows what the rule would do.
"""
import calendar
import copy
import hashlib
import inspect
import json
import os
import re
import sys
import time

HOME = os.path.expanduser('~')
BOT = os.environ.get('B4L_BOT_CATALOG') or os.path.join(HOME, 'omnibot_v2', 'bybit_configs.json')
COPY = os.environ.get('B4L_APP_CATALOG') or os.path.join(HOME, 'bybit_configs_live.json')
LOG = os.path.join(HOME, 'engine_loop', 'world_sync.jsonl')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIZE_ONLY = ('ind_order_usdt',)              # the bot's per-tag order size: no hunt reads it, so it never makes a world stale
KEEP_BAKS = 3
OWN_N_ENV = 'B4L_WT_OWN_N_TAGS'              # the bot's own switch (omnibot_v2/candle_store.py:_own_n_tags)
OWN_N_FILE = os.path.join(HOME, 'engine_loop', 'wt_own_n_tags.txt')   # where engine pins the same list for the hunts
# T72 (12-08): "path not given" and "read this pin" are different instructions, and a default argument cannot say which
# one a caller meant. own_n/stamp/report take this sentinel as their default and only probe the machine's live drop-in
# when it survives.
_PATH_UNSET = object()
STAMPS = os.path.join(HOME, 'engine_loop', 'world_stamps.json')       # {tag: 8 hex of its live settings}, written by sync
SHARED = {'wt_n1': 748, 'wt_n2': 1, 'wt_n3': 1, 'wt_n4': 748}          # = omnibot_v2/config.py WT_N1..WT_N4
OWN_N_STALE_S = 24 * 3600         # a pinned copy older than this is named STALE
OWN_N_SOURCE = 'none'             # which source the last own_n() read: dropin:<path> | env | pin:<path> | none
# the bot's systemd drop-ins naming wt-own-n.conf, user units then system; B4L_OWN_N_DROPIN pins one file exactly
OWN_N_DROPIN_GLOBS = (
    os.environ.get('B4L_OWN_N_DROPIN', ''),
    os.path.join(HOME, '.config', 'systemd', 'user', '*.d', 'wt-own-n.conf'),
    '/etc/systemd/system/*.d/wt-own-n.conf',
)


def _dropin_tags(path):
    """read the bot's OWN-N tags out of its systemd drop-in (Environment= lines, quoted or bare, comma or space
    separated). path None = try the known drop-in places and UNION what they name (one file per unit; the bot has one).
    READ ONLY - this tool never writes a bot file. -> (tags or None, source label). None when NO drop-in file could be
    read; a file that was read and names no tag answers an EMPTY set (T71: the last own tag removed still leaves the
    bot's own source of truth saying that nobody owns their lengths)."""
    import glob as _glob
    cands = [path] if path else [p for pat in OWN_N_DROPIN_GLOBS for p in (sorted(_glob.glob(pat)) if '*' in pat else ([pat] if pat else []))]
    tags = set()
    hit = []
    for p in cands:
        if not p or not os.path.exists(p):
            continue
        try:
            txt = open(p, encoding='utf-8').read()
        except OSError:
            continue
        found = _text_tags(txt)
        if found:
            tags |= found
        if p not in hit:
            hit.append(p)                # a file that WAS read answered, even when it names no tag
    if not hit:
        return None, 'none'
    return tags, 'dropin:' + '+'.join(os.path.basename(h) for h in hit)


def _text_tags(txt):
    """the tags a drop-in's text names in its Environment= lines (comments skipped); empty set when it names none"""
    tags = set()
    for line in txt.splitlines():
        line = line.strip()
        if line.startswith('#'):
            continue
        if line.startswith('Environment='):
            line = line[len('Environment='):].strip()
        # the value may be quoted: Environment="VAR=a,b". A line may hold several quoted assignments
        # (Environment="VAR=a,b" "OTHER=1"), so a quoted value ends at its closing quote; the bare form keeps the
        # rest of the line, comma or space separated (AUDIT-FIX 12-08 row t_261208125801333533 finding 5).
        m = re.search(r'B4L_WT_OWN_N_TAGS=(?:"([^"]*)"|\'([^\']*)\'|([^"\']+))', line)
        if m:
            v = next(g for g in m.groups() if g is not None).strip()
            tags |= {t for t in re.split(r'[,\s]+', v) if t}
    return tags


def pin_own_n(text, source, path=OWN_N_FILE, now=None):
    """a machine with no drop-in of its own (the laptop) keeps the bot's list as a dated copy at `path`, from the drop-in
    text read off the box. A text that names no tag writes nothing (UNKNOWN is never guessed). -> the tags, or None."""
    tags = _text_tags(text)
    if not tags:
        return None
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now))
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with open(path + '.new', 'w', encoding='utf-8', newline='\n') as f:
        f.write('# %s read from %s (a copy; the bot\'s drop-in is the truth)\n%s\n' % (stamp, source, '\n'.join(sorted(tags))))
    os.replace(path + '.new', path)
    return tags


def _pin_note(text, now=None):
    """' (STALE: read N h ago)' for a dated copy older than OWN_N_STALE_S, else ''"""
    m = re.match(r'# (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ) ', text)
    if not m:
        return ''
    age = (time.time() if now is None else now) - calendar.timegm(time.strptime(m.group(1), '%Y-%m-%dT%H:%M:%SZ'))
    return ' (STALE: read %d h ago)' % (age // 3600) if age > OWN_N_STALE_S else ''


def _now():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def _trade(t):
    return {k: v for k, v in ((t or {}).get('settings') or {}).items() if k not in SIZE_ONLY}


def shared_n(env=None):
    """the shared WaveTrend lengths live falls back to: config.py's WT_N1..N4, overridable by B4L_WT_N1..N4"""
    env = os.environ if env is None else env
    out = {}
    for k, dv in SHARED.items():
        names = ('B4L_' + k.upper(), k.upper())    # the documented B4L_ form first, the bare one as the fallback
        for name in names:
            if name in env:
                try:
                    out[k] = int(env[name])
                except (TypeError, ValueError):
                    out[k] = dv
                break
        else:
            out[k] = dv
    return out


def own_n(env=None, path=_PATH_UNSET, dropin='auto', now=None):
    """the tags the bot reads their own wt_n1..n4 for, or None when the list is unknown.
    OWN-N-SOURCE (11-12, engine brief): the bot's systemd drop-in (its SOURCE OF TRUTH - the file the bot's service
    itself loads) is read FIRST, then the env, then the hand-pinned file, and OWN_N_SOURCE says which answered; a
    hand copy can no longer make the hunts trade a world the bot retired (ENA3mT_C lagged 11-12: V58 moved it to
    wt_n1 30 and added it to the drop-in at 11:34Z, the cron's pinned file still lacked it at 11:55Z). The drop-in is
    READ ONLY - world_sync never writes a bot file. An explicit env (even {}) or path, as tests and stamp()/report()
    callers pass, is an instruction to read THOSE sources and skip the live drop-in probe unless a dropin path is given.
    T72 (12-08): that promise held only for env - env=None normalised to os.environ, so a caller naming just a pin got
    the machine's live list. "Given" is now read before the normalisation, and the default path is the sentinel above.
    None when none of them answers: the list stays UNKNOWN and sync touches nothing - it never guesses a world."""
    global OWN_N_SOURCE
    env_given, path_given = env is not None, path is not _PATH_UNSET
    env = os.environ if env is None else env
    if not path_given:
        path = OWN_N_FILE
    if dropin == 'auto':
        if not env_given and not path_given:      # the default production call: the bot's truth first
            tags, src = _dropin_tags(None)
            if tags is not None:                  # T71: an existing drop-in naming no tag IS the answer (an empty set)
                OWN_N_SOURCE = src
                return tags
        dropin = None
    raw = env.get(OWN_N_ENV)
    if raw is None:
        if dropin:
            tags, src = _dropin_tags(dropin)
            if tags is not None:
                OWN_N_SOURCE = src
                return tags
        if path and os.path.exists(path):
            try:
                text = open(path, encoding='utf-8').read()
                body = '\n'.join(line for line in text.splitlines() if not line.lstrip().startswith('#'))
                if body.strip():        # a copy that names no tag answers nothing (pin_own_n never writes one)
                    raw = body
                    OWN_N_SOURCE = 'pin:%s%s' % (path, _pin_note(text, now))
            except OSError:
                raw = None
    else:
        OWN_N_SOURCE = 'env'
    if raw is None:
        OWN_N_SOURCE = 'none'
        return None
    return {t.strip() for t in re.split(r'[,\s]+', raw) if t.strip()}


def effective(cat, own, shared=None):
    """the world live trades, from the bot's catalog, and the tags whose own lengths it ignores.
    A tag that is not in `own` trades the shared lengths whatever its settings say; `own` None = the list is unknown, so
    nothing is touched. The bot's catalog is copied, never modified. FIX 70965 (11-12, atlas): the copy is a deepcopy -
    the loads(dumps(...)) round-trip went through the module-level json the kill-tests stub (RecordingJson exposes
    load/dumps/dump only, since the file must be serialized EXACTLY once per sync, which those tests pin); a copy is
    not a serialization, so it belongs to copy.deepcopy, byte-equal for the JSON-native catalog either way."""
    shared = shared or shared_n()
    world = copy.deepcopy(cat)
    touched = []
    if own is None:
        return world, touched
    for tag, entry in sorted((world.get('tags') or {}).items()):
        s = (entry or {}).get('settings')
        if not s or tag in own or not any(k in s for k in SHARED):
            continue
        if any(s.get(k) != shared[k] for k in SHARED):
            for k in SHARED:
                s[k] = shared[k]
            touched.append(tag)
    return world, touched


def settings_stamp(settings):
    """8 hex over one tag's trading settings: a world NUMBER a round can be keyed by (cheap: no code, no fan switches)"""
    s = {k: v for k, v in (settings or {}).items() if k not in SIZE_ONLY}
    return hashlib.sha256(json.dumps(s, sort_keys=True, default=str).encode()).hexdigest()[:8]


def stamps(world):
    """{tag: settings stamp} of a world that already has the own-N rule applied"""
    return {t: settings_stamp((e or {}).get('settings')) for t, e in sorted((world.get('tags') or {}).items())}


def write_stamps(world, path=None):
    """write the tags' world stamps beside the sync log (the autopilot keys a round by its world); -> tags written"""
    st = stamps(world)
    path = path or STAMPS
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump({'at': _now(), 'tags': st}, f, indent=1, sort_keys=True)
    os.replace(tmp, path)
    return len(st)


def reseed_states(state_path, bot=BOT, own='default', shared=None, tags=None, reset=False):
    """one-off after a world change (WORLD-RERUN): every autopilot entry with no world gets the stamp of the world it
    actually ran in - the world BEFORE the own-N rule - so a tag whose world moved starts a new round and no other tag is
    disturbed. tags = only these tag labels are stamped (the rest stay grandfathered, so a world change can be scoped to
    the fund's tags instead of re-running every moved tag's whole family list). reset = strip the world back off, so a
    reseed can be redone with another scope. -> (tags whose world moved, entries stamped)"""
    own = own_n() if own == 'default' else own
    if reset:
        st = json.load(open(state_path, encoding='utf-8'))
        started = ['|'.join(str(e).split('|')[:3]) for e in (st.get('started') or [])]
        st['started'] = started
        tmp = state_path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(st, f, indent=1)
        os.replace(tmp, state_path)
        return [], 0
    cat = json.load(open(bot, encoding='utf-8'))
    old, _ = effective(cat, own=None, shared=shared)        # what the hunts ran in until the rule was applied
    new, touched = effective(cat, own, shared)
    so, sn = stamps(old), stamps(new)
    want = None if tags is None else {t if t.endswith('_C') else t + '_C' for t in tags}
    st = json.load(open(state_path, encoding='utf-8'))
    started = st.get('started') or []
    added = 0
    for i, e in enumerate(started):
        parts = str(e).split('|')
        if len(parts) != 3:
            continue
        label = parts[0]
        tag = label if label.endswith('_C') else label + '_C'
        if want is not None and tag not in want:
            continue
        w = so.get(tag) or so.get(label)
        if not w:
            continue
        started[i] = '%s|%s' % (e, w)
        added += 1
    st['started'] = started
    tmp = state_path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(st, f, indent=1)
    os.replace(tmp, state_path)
    moved = [t for t in touched if sn.get(t) != so.get(t)]
    if want is not None:
        moved = [t for t in moved if t in want]
    return moved, added


def diff(bot, copy):
    """(tags whose entry differs, tags whose trading settings differ), names only"""
    a, b = bot.get('tags') or {}, copy.get('tags') or {}
    names = sorted(set(a) | set(b))
    return [n for n in names if a.get(n) != b.get(n)], [n for n in names if _trade(a.get(n)) != _trade(b.get(n))]


def report(bot=BOT, copy=COPY, env=None, path=_PATH_UNSET, now=None):
    """the table: per tag, the lengths its catalog sets and the lengths live trades; read only, prints text"""
    own = own_n(env, path, now=now)     # T72: `path` goes through as given (the sentinel keeps the production probe)
    shared = shared_n(env)
    cat = json.load(open(bot, encoding='utf-8'))
    world, touched = effective(cat, own, shared)
    tags = (cat.get('tags') or {})
    rows = []
    for tag in sorted(tags):
        entry = tags[tag] or {}            # a null tag entry has no settings (AUDIT-FIX 12-08 finding 23)
        sets = {k: (entry.get('settings') or {}).get(k) for k in SHARED if k in ((entry.get('settings') or {}))}
        live = {k: ((world['tags'][tag] or {}).get('settings') or {}).get(k) for k in SHARED}
        if sets or any(v is not None for v in live.values()):
            rows.append((tag, sets, live, tag in (own or set()), tag in touched))
    lines = ['%s: %d tags, %d set a WaveTrend length of their own, %d would trade the shared %s under the rule (%s)' % (
        os.path.basename(bot), len(tags), sum(1 for r in rows if any(v is not None for v in r[1].values())), len(touched),
        '-'.join(str(shared[k]) for k in ('wt_n1', 'wt_n2', 'wt_n3', 'wt_n4')),
        'own list known: %d tags' % len(own) if own is not None else 'OWN LIST UNKNOWN - nothing is neutralised')]
    lines.append('own list from %s' % OWN_N_SOURCE)
    lines.append('%-14s %-34s %-20s %-5s %s' % ('tag', 'catalog sets', 'live trades', 'owned', 'ignored by live'))
    for tag, sets, live, owned, ign in rows:
        lines.append('%-14s %-34s %-20s %-5s %s' % (
            tag, ('-'.join('%s%s' % (k[3:], v) for k, v in sorted(sets.items())) or '-'),
            '-'.join(str(live[k]) for k in ('wt_n1', 'wt_n2', 'wt_n3', 'wt_n4')), 'yes' if owned else 'no',
            'yes' if ign else ''))
    if touched:
        lines.append('')
        lines.append('ignored by live (%d): %s' % (len(touched), ', '.join(touched)))
    return '\n'.join(lines)


def sync(bot=BOT, copy=COPY, log=LOG, now=None, own='default', shared=None, stamps_path=None):
    """copy the bot's catalog over the hunts' copy when they differ: atomic, the old copy kept (the last KEEP_BAKS).
    The copy carries the world live TRADES: a tag not in the bot's own-N list gets the shared WaveTrend lengths.
    The tags' world stamps are written beside it (world_stamps.json) for the autopilot's done key."""
    if own == 'default':
        own = own_n()
        src = OWN_N_SOURCE                      # which source answered (OWN-N-SOURCE: printed so a lag is seen at once)
    else:
        src = 'given'
    a = json.load(open(bot, encoding='utf-8'))
    want, touched = effective(a, own, shared)
    try:
        b = json.load(open(copy, encoding='utf-8'))
    except (OSError, ValueError):
        b = {}
    if want == b:
        write_stamps(want, stamps_path)
        return {'changed': False, 'own_n_known': own is not None, 'ignored_by_live': sorted(touched), 'own_n_source': src}
    whole, trade = diff(want, b)
    stamp = time.strftime('%Y%m%dT%H%M%SZ', time.gmtime(now))
    if os.path.exists(copy):
        os.replace(copy, '%s.bak-sync-%s' % (copy, stamp))
        d, base = os.path.dirname(copy) or '.', os.path.basename(copy) + '.bak-sync-'
        for old in sorted(f for f in os.listdir(d) if f.startswith(base))[:-KEEP_BAKS]:
            os.remove(os.path.join(d, old))
    tmp = copy + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(want, f, indent=1, ensure_ascii=False)
    os.replace(tmp, copy)
    write_stamps(want, stamps_path)      # WORLD-RERUN: the autopilot keys a round by this world
    rec = {'at': _now(), 'changed': True, 'tags': len(whole), 'trading': trade,
           'own_n_known': own is not None, 'ignored_by_live': sorted(touched), 'own_n_source': src}
    os.makedirs(os.path.dirname(log) or '.', exist_ok=True)
    with open(log, 'a', encoding='utf-8') as f:
        f.write(json.dumps(rec) + '\n')
    return rec


def stamp(tag, copy=COPY, root=ROOT, env=None, path=_PATH_UNSET):
    """16 hex: the tag's live trading settings + live's fan switches + the source of stage2_ab.live_arm (and live_fan_env)
    + the switches that pick the old worlds + the WaveTrend lengths live trades for it (own-N membership and the shared
    lengths, so a tag entering or leaving the bot's list moves its stamp). Any of them moving makes a verdict stale."""
    env_given = env is not None
    env = os.environ if env is None else env      # an explicit env is the world the caller names (finding 12)
    sys.path.insert(0, os.path.join(root, 'studies'))
    import stage2_ab as S
    try:
        t = (json.load(open(copy, encoding='utf-8')).get('tags') or {}).get(tag)
    except (OSError, ValueError):
        t = None
    own = own_n(env if env_given else None, path)   # T72: an explicit path is forwarded as given, not flattened to None
    try:
        fan = S.live_fan_env(env) if hasattr(S, 'live_fan_env') else {}
    except TypeError:      # a zero-arg live_fan_env (an older stage2_ab copy): its ambient read, as before
        fan = S.live_fan_env()
    parts = {'tag': _trade(t), 'fan': fan,
             'code': inspect.getsource(S.live_arm) + (inspect.getsource(S.live_fan_env) if hasattr(S, 'live_fan_env') else ''),
             'env': {k: env.get(k, '') for k in ('B4L_STAGE2_ENGINE_FAN', 'B4L_STAGE2_ALL_TP')},
             'own_n': None if own is None else (tag in own), 'shared': shared_n(env)}
    # 11-05: a tag whose catalog sets the WaveTrend core (wt_src, wt_sig, ...) is measured with it only since
    # multistart_survival.live_wt_core; its verdicts from before measured the engine's default core. Tags without
    # those keys keep their stamp.
    import multistart_survival as MS
    if hasattr(MS, 'live_wt_core'):
        wt = MS.live_wt_core((t or {}).get('settings') or {}, {}, dict(os.environ))
        if wt:
            parts['wt_core'] = wt
    return hashlib.sha256(json.dumps(parts, sort_keys=True, default=str).encode()).hexdigest()[:16]


def check(tag, state):
    """{field: CURRENT | STALE | UNSTAMPED} for each verdict in a hunt state file"""
    now = stamp(tag)
    out = {}
    for k, v in state.items():
        if isinstance(v, dict) and 'better' in v and 'worse' in v:
            w = v.get('world')
            out[k] = 'UNSTAMPED' if not w else ('CURRENT' if w == now else 'STALE')
    return out


def selftest():
    import tempfile
    d = tempfile.mkdtemp(prefix='world_sync_')
    global STAMPS                       # SELFTEST-LEAK (11-12): sync() wrote the test tags OTHER/OWN/PLAIN into the live
    STAMPS = os.path.join(d, 'world_stamps.json')    # world_stamps.json (the autopilot keys its rounds by it on the box)
    bot, copy, log = (os.path.join(d, n) for n in ('bot.json', 'copy.json', 'log.jsonl'))
    ownf = os.path.join(d, 'own.txt')
    cat = {'tags': {'A': {'settings': {'x': 1, 'ind_order_usdt': 5}}, 'B': {'settings': {'y': 2}}}}
    json.dump(cat, open(bot, 'w'))
    ok = 0
    r = sync(bot, copy, log, own=None)
    assert r['changed'] and r['trading'] == ['A', 'B'] and json.load(open(copy)) == cat, r; ok += 1       # no copy yet: made
    assert sync(bot, copy, log, own=None) == {'changed': False, 'own_n_known': False, 'ignored_by_live': [],
                                              'own_n_source': 'given'}; ok += 1   # equal: untouched
    cat['tags']['A']['settings']['ind_order_usdt'] = 9
    json.dump(cat, open(bot, 'w'))
    r = sync(bot, copy, log, own=None)
    assert r['changed'] and r['tags'] == 1 and r['trading'] == [] and json.load(open(copy)) == cat, r; ok += 1   # size only: copied, no trading change
    for i in range(4):
        cat['tags']['B']['settings']['y'] = 10 + i
        json.dump(cat, open(bot, 'w'))
        r = sync(bot, copy, log, now=1793800000 + i, own=None)
    baks = [f for f in os.listdir(d) if '.bak-sync-' in f]
    assert r['trading'] == ['B'] and json.load(open(copy))['tags']['B']['settings']['y'] == 13 and len(baks) == KEEP_BAKS, (r, baks); ok += 1
    assert len(open(log).read().splitlines()) == 6; ok += 1                                            # one line per change
    a, b = {'tags': {'T': {'settings': {'x': 1, 'ind_order_usdt': 1}}}}, {'tags': {'T': {'settings': {'x': 1, 'ind_order_usdt': 2}}}}
    assert diff(a, b) == (['T'], []); ok += 1
    s1 = stamp('A', copy, env={})
    assert len(s1) == 16 and stamp('A', copy, env={}) == s1; ok += 1
    cat['tags']['A']['settings']['x'] = 2
    json.dump(cat, open(copy, 'w'))
    assert stamp('A', copy, env={}) != s1; ok += 1                                                     # a trading setting moves the stamp
    cat['tags']['A']['settings']['x'] = 1
    cat['tags']['A']['settings']['ind_order_usdt'] = 77
    json.dump(cat, open(copy, 'w'))
    assert stamp('A', copy, env={}) == s1; ok += 1                                                     # the order size does not
    os.environ['B4L_STAGE2_ENGINE_FAN'] = '1'
    try:
        assert stamp('A', copy) != s1; ok += 1                                                         # the old fan world is another world
    finally:
        os.environ.pop('B4L_STAGE2_ENGINE_FAN', None)
    cat['tags']['A']['settings']['wt_sig'] = 8
    json.dump(cat, open(copy, 'w'))
    s2 = stamp('A', copy)
    assert s2 != s1; ok += 1                                                                           # a live WaveTrend core is its own world
    os.environ['B4L_CATALOG_WT_CORE'] = '0'
    try:
        assert stamp('A', copy) != s2; ok += 1                                                         # the off switch drops the core
    finally:
        os.environ.pop('B4L_CATALOG_WT_CORE', None)
    # __B4L_WT_OWN_N__: the bot reads a tag's own lengths only when the tag is in its list; the copy carries what live trades
    cat2 = {'tags': {'OWN': {'settings': {'wt_n1': 700, 'wt_n3': 5}}, 'OTHER': {'settings': {'wt_n1': 700, 'wt_n3': 5}},
                     'PLAIN': {'settings': {'y': 1}}}}
    w, touched = effective(cat2, own=None)
    assert touched == [] and w == cat2, 'unknown list: nothing is touched'; ok += 1
    w, touched = effective(cat2, own=set(), shared=SHARED)
    assert touched == ['OTHER', 'OWN'] and w['tags']['OWN']['settings']['wt_n1'] == 748 and w['tags']['OWN']['settings']['wt_n3'] == 1, (w, touched); ok += 1
    w, touched = effective(cat2, own={'OWN'}, shared=SHARED)
    assert touched == ['OTHER'] and w['tags']['OWN']['settings']['wt_n3'] == 5 and w['tags']['PLAIN']['settings'] == {'y': 1}, (w, touched); ok += 1
    w, touched = effective({'tags': {'SAME': {'settings': {'wt_n1': 748, 'wt_n2': 1, 'wt_n3': 1, 'wt_n4': 748}}}}, own=set(), shared=SHARED)
    assert touched == [], 'a tag already at the shared lengths is not "ignored"'; ok += 1
    json.dump(cat2, open(bot, 'w'))
    open(ownf, 'w').write('OWN\n')
    r = sync(bot, copy, log, own=own_n({}, ownf))
    got = json.load(open(copy))
    assert r['changed'] and r['own_n_known'] and r['ignored_by_live'] == ['OTHER'], r
    assert got['tags']['OWN']['settings']['wt_n1'] == 700 and got['tags']['OTHER']['settings']['wt_n1'] == 748, got; ok += 1
    assert sync(bot, copy, log, own=own_n({}, ownf))['changed'] is False, 'the effective world is stable, so sync does not rewrite every 10 min'; ok += 1
    assert 'OTHER' in report(bot, copy, env={}, path=ownf) and 'OWN LIST UNKNOWN' in report(bot, copy, env={}, path=os.path.join(d, 'nope.txt')); ok += 1
    base = stamp('OTHER', copy, env={})
    os.environ['B4L_WT_OWN_N_TAGS'] = 'OWN,OTHER'
    try:
        assert stamp('OTHER', copy, env={'B4L_WT_OWN_N_TAGS': 'OWN,OTHER'}) != base, 'a tag entering the own list is a new world'; ok += 1
    finally:
        os.environ.pop('B4L_WT_OWN_N_TAGS', None)
    assert stamp('OTHER', copy, env={}) == base; ok += 1
    # WORLD-RERUN: the world stamps and the one-off state reseed
    stf = os.path.join(d, 'stamps.json')
    sync(bot, copy, log, own=own_n({}, ownf), stamps_path=stf)
    sj = json.load(open(stf))
    assert sj['tags']['OWN'] == settings_stamp({'wt_n1': 700, 'wt_n3': 5}), sj
    assert sj['tags']['OTHER'] == settings_stamp({'wt_n1': 748, 'wt_n2': 1, 'wt_n3': 1, 'wt_n4': 748}), sj; ok += 1
    state = os.path.join(d, 'state.json')
    json.dump({'started': ['OTHER|k|TOP', 'OWN|k|TOP', 'PLAIN|k|N'], 'recorded': {}}, open(state, 'w'))
    moved, added = reseed_states(state, bot, own=own_n({}, ownf))
    got = json.load(open(state))['started']
    assert added == 3 and all(len(x.split('|')) == 4 for x in got), got
    assert moved == ['OTHER'], 'only the tag whose world moved may start again: %r' % (moved,); ok += 1
    assert reseed_states(state, bot, own=own_n({}, ownf))[1] == 0, 'a reseed is a one-off'; ok += 1
    assert open(stf).read().find('"tags"') > 0; ok += 1
    assert os.path.exists(os.path.join(d, 'world_stamps.json')); ok += 1     # the test stamps went to the selftest's own dir
    # OWN-N-SOURCE (11-12, engine brief): the bot's drop-in is the FIRST source, so a hand-pinned copy can never lag.
    # PLANT, the brief's own: a drop-in naming A,B,C and a pinned file naming only A,B -> C's wt_n1 stays LIVE
    # (changed true, C not in ignored_by_live). Here: tags OWN,OTHER,NEW in the drop-in; OWN,OTHER in the pin.
    dro = os.path.join(d, 'wt-own-n.conf')
    open(dro, 'w', encoding='utf-8').write('[Service]\nEnvironment="B4L_WT_OWN_N_TAGS=OWN,OTHER,NEW"\n')
    open(ownf, 'w', encoding='utf-8').write('OWN,OTHER\n')
    cat3 = {'tags': {'OWN': {'settings': {'wt_n1': 700}}, 'OTHER': {'settings': {'wt_n1': 700}},
                     'NEW': {'settings': {'wt_n1': 30}}, 'PLAIN': {'settings': {'wt_n1': 999}}}}
    json.dump(cat3, open(bot, 'w'))
    tags = own_n(env={}, path=ownf, dropin=dro)
    assert tags == {'OWN', 'OTHER', 'NEW'} and OWN_N_SOURCE.startswith('dropin:'), (tags, OWN_N_SOURCE); ok += 1
    r = sync(bot, copy, log, own=tags)
    assert r['changed'] and r['ignored_by_live'] == ['PLAIN'] and r['own_n_source'] == 'given', r
    assert json.load(open(copy))['tags']['NEW']['settings']['wt_n1'] == 30, 'NEW lagged the hand copy'
    assert json.load(open(copy))['tags']['PLAIN']['settings']['wt_n1'] == 748; ok += 1
    # fallbacks, in the brief's order: unreadable drop-in -> env first, then the pin, then UNKNOWN
    gone = os.path.join(d, 'no-such-dropin.conf')
    assert own_n({}, ownf, dropin=gone) == {'OWN', 'OTHER'} and OWN_N_SOURCE.startswith('pin:'); ok += 1
    assert own_n({'B4L_WT_OWN_N_TAGS': 'Z'}, ownf, dropin=gone) == {'Z'} and OWN_N_SOURCE == 'env'; ok += 1
    assert own_n({}, os.path.join(d, 'nothere.txt'), dropin=gone) is None and OWN_N_SOURCE == 'none'; ok += 1
    # systemd bare form (no quotes, space separated) parses too
    open(dro, 'w', encoding='utf-8').write('[Service]\nEnvironment=B4L_WT_OWN_N_TAGS=OWN OTHER\n')
    assert own_n({}, ownf, dropin=dro) == {'OWN', 'OTHER'} and OWN_N_SOURCE.startswith('dropin:'); ok += 1
    print('WORLD_SYNC SELFTEST: %d of %d' % (ok, ok))
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['sync']:
        print(json.dumps(sync()))
        return 0
    if argv[:1] == ['report']:
        print(report())
        return 0
    if argv[:1] == ['reseed-states'] and len(argv) > 1 and not argv[1].startswith('--'):
        opts = dict(bot=BOT, own='default')
        if '--bot' in argv and argv.index('--bot') + 1 < len(argv):
            opts['bot'] = argv[argv.index('--bot') + 1]
        if '--own' in argv and argv.index('--own') + 1 < len(argv):
            opts['own'] = own_n({}, argv[argv.index('--own') + 1])
        if '--tags' in argv and argv.index('--tags') + 1 < len(argv):
            opts['tags'] = [t.strip() for t in argv[argv.index('--tags') + 1].split(',') if t.strip()]
        if '--reset' in argv:
            opts['reset'] = True
        moved, added = reseed_states(argv[1], **opts)
        print(json.dumps({'world_moved': moved, 'entries_stamped': added}))
        return 0
    if argv[:1] == ['stamp'] and len(argv) > 1:
        print(stamp(argv[1]))
        return 0
    if argv[:1] == ['check'] and len(argv) > 2:
        print(json.dumps(check(argv[1], json.load(open(argv[2], encoding='utf-8')))))
        return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
