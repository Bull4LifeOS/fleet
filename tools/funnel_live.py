"""FUNNEL-LIVE (row t_261121033809cec7ec, forge 11-21): the funnel's real path, one row per stage, each counted off a
source on disk and carrying that source's age. Builds ON FUNNEL-AGE (row t_261121021722c5f826, tools/rsi_meter.py
`funnel_stages`/`funnel_line`, merged into this branch), which made every stage of research_funnel's one line carry the
age of the file it was read from.

Why the day line is not enough, measured 11-21 03:39Z: research_funnel's line says "cards 0" from a GitHub pipeline that
died on 11-14 and "arms 48 (1 waiting)" from research_arms.json untouched since 11-13, while the path the fleet actually
walks is the board, the screen records, loop2's queue and its judged-arms ledger. Those stages had no line anywhere in
the meter or in round_<n>_end.md. So this module counts them, with the rule FUNNEL-AGE set: a stage whose source is older
than its limit prints STALE(<age>) and contributes NO number, and any red stage makes the tool exit 1.

Counting rules, written down so anyone can reproduce a number by hand (measured 11-21 04:32Z on the live tree):
    board    the open rows of board_snapshot.json (SCHEMA 2, the whole board), split by the card family in the title:
             4198 open (AUDIT 23, CARD 520, VARIANT 73)
    quick    quick_triage.json's four maps: 27 read, 27 stop, 75 slow, 29 fail
    screens  studies/out/layer_screens/*.json records whose per-coin results hold FIVE coins; carries = CARRIES
             INFORMATION: 164 screens, 54 carry
    stage2   loop2/state.json: len(arm_queue) arms queued and len(batches) stage-2 batches: 2064 arms, 11 batches
    judged   loop2/ledger.tsv: its data rows, the judged arms: 53
    reads    scoreboard.json's rows (the hunt and fresh reads). At 04:32Z its file was 1 h 52 min old and the stage read
             RED - the first thing this row's tool found on the live tree.

`stages(src, now)` is pure: it reads the paths `src` names and never touches the hub, so a plant is a file with an mtime.
"""
import datetime as dt
import json
import os
try:  # STATE-IO-RATCHET (engine 12-09): one write through state_io, so a reader's lock on Windows never kills the pass
    from state_io import replace as _safe_replace
except ImportError:  # copied alone: the bare replace, as before
    _safe_replace = os.replace

# how old each source may be before its stage is red. The board snapshot refreshes every 15 min and the stage-2 clock with
# it, so 15 min; the screen records, the judgement ledger and the reads are served by jobs that run on the hour.
# READS-BEAT (row t_26112104523134afaf): the reads stage is aged by the HUNT LOOP's log, not by scoreboard.json - see _reads.
LIMITS = {'board': 900, 'quick': 3600, 'screens': 3600, 'stage2': 900, 'judged': 3600, 'reads': 3600}
SOURCE = {'board': 'board snapshot', 'quick': 'quick triage', 'screens': 'screens', 'stage2': 'loop2 state',
          'judged': 'loop2 ledger', 'reads': 'scoreboard, beat coin loop'}


def dur(seconds):
    """an age in words: 41 s, 12 min, 3.0 h, 4.2 d - the same words the meter's FUNNEL-AGE uses"""
    if seconds is None:
        return 'no source'
    if seconds < 120:
        return '%d s' % round(seconds)
    if seconds < 7200:
        return '%d min' % round(seconds / 60.0)
    if seconds < 172800:
        return '%.1f h' % (seconds / 3600.0)
    return '%.1f d' % (seconds / 86400.0)


def _age(path, now):
    try:
        return max(0.0, (now - dt.datetime.fromtimestamp(os.stat(path).st_mtime, dt.timezone.utc)).total_seconds())
    except (OSError, TypeError, ValueError):
        return None


def _row(stage, value, age, limit=None, why=None):
    """one stage in FUNNEL-AGE's shape: a red stage carries no value at all"""
    limit = LIMITS.get(stage, 3600) if limit is None else limit
    red = age is None or age > limit
    return {'stage': stage, 'value': None if red else value, 'age_s': age, 'limit_s': limit, 'red': red,
            'source': SOURCE.get(stage, ''), 'why': why or ('the source is missing' if age is None else '')}


def _board(path, now):
    age = _age(path, now)
    if age is None:
        return _row('board', None, None)
    try:
        with open(path, encoding='utf-8') as f:
            doc = json.load(f)
        rows = doc if isinstance(doc, list) else (doc.get('tasks') or doc.get('rows') or [])
        openrows = [r for r in rows if isinstance(r, dict) and str(r.get('status')) in ('todo', 'claimed', 'running', 'blocked')]
        fam = {}
        for r in openrows:
            t = str(r.get('title') or '').upper()
            for k in ('RSI-CARD', 'RSI-VARIANT', 'RSI-JUDGE', 'AUDIT'):
                if k in t:
                    fam[k] = fam.get(k, 0) + 1
        value = '%d open (%s)' % (len(openrows), ', '.join('%s %d' % (k.replace('RSI-', ''), v)
                                                          for k, v in sorted(fam.items())))
        return _row('board', value, age)
    except (OSError, ValueError):
        return _row('board', None, None)


def _quick(path, now):
    age = _age(path, now)
    if age is None:
        return _row('quick', None, None)
    try:
        with open(path, encoding='utf-8') as f:
            st = json.load(f)
        return _row('quick', '%d read, %d stop, %d slow, %d fail' % (
            len(st.get('reads') or {}), len(st.get('stops') or {}), len(st.get('slow') or {}),
            len(st.get('fails') or {})), age)
    except (OSError, ValueError):
        return _row('quick', None, None)


def _screen_facts(path):
    """[five coins, carries] of one screen record, or None when it cannot be read as a record"""
    try:
        with open(path, encoding='utf-8') as f:
            j = json.load(f)
    except (OSError, ValueError):
        return None
    if not isinstance(j, dict):
        return None
    res = j.get('results') or []
    coins = {r.get('coin') for r in (res if isinstance(res, list) else []) if isinstance(r, dict)}
    return [len(coins) == 5, j.get('verdict') == 'CARRIES INFORMATION']


def _cache_load(cache, folder):
    """the cached facts of the folder's records {name: [mtime_ns, size, five, carries]}; {} when absent or for another folder"""
    try:
        with open(cache, encoding='utf-8') as f:
            c = json.load(f)
        if isinstance(c, dict) and c.get('folder') == os.path.abspath(folder) and isinstance(c.get('files'), dict):
            return c['files']
    except (OSError, ValueError, TypeError):
        pass
    return {}


def _cache_save(cache, folder, files):
    try:
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        tmp = '%s.%d.tmp' % (cache, os.getpid())
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump({'folder': os.path.abspath(folder), 'files': files}, f, separators=(',', ':'))
        _safe_replace(tmp, cache)
    except OSError:
        pass                                       # the cache only saves time: a failed write costs the next round a re-read


def _screens(folder, now, cache=None):
    """the 5-coin screens the judge reads: counted off the record files, never off a job's last-five log window.

    FUNNEL-FAST (engine 12-09 05:0xZ, measured): this read opened every record, 11,933 of them, each feed round - 6.2 s
    of the funnel child's 11.2 s alone and about 22 s under load, so the world read's rsi source missed its 25 s slot
    and the live page's agents / fleet / world sections read not alive (vitals live_stale RED 05:00Z). A record is
    written once by its screen, so with `cache` (a file path) a record whose mtime and size are unchanged reuses its two
    facts; a new or rewritten record is read, a removed one drops out. The listing carries each mtime (no stat call)."""
    if not folder or not os.path.isdir(folder):
        return _row('screens', None, None)
    old = _cache_load(cache, folder) if cache else {}
    files = {}
    n = carries = 0
    newest = None
    try:
        with os.scandir(folder) as it:
            entries = [e for e in it if e.name.endswith('.json')]
    except OSError:
        return _row('screens', None, None)
    for e in entries:
        try:
            st = e.stat()
        except OSError:
            continue
        key = [st.st_mtime_ns, st.st_size]
        hit = old.get(e.name)
        facts = hit[2:] if isinstance(hit, list) and len(hit) == 4 and hit[:2] == key else _screen_facts(e.path)
        if facts is None:
            continue
        files[e.name] = key + list(facts)
        if not facts[0]:
            continue
        n += 1
        if facts[1]:
            carries += 1
        m = max(0.0, now.timestamp() - st.st_mtime)
        if newest is None or m < newest:
            newest = m
    if cache and files != old:
        _cache_save(cache, folder, files)
    return _row('screens', '%d screens, %d carry' % (n, carries), newest)


def _stage2(path, now):
    age = _age(path, now)
    if age is None:
        return _row('stage2', None, None)
    try:
        with open(path, encoding='utf-8') as f:
            st = json.load(f)
        return _row('stage2', '%d arms queued, %d batches' % (len(st.get('arm_queue') or {}),
                                                             len(st.get('batches') or {})), age)
    except (OSError, ValueError):
        return _row('stage2', None, None)


def _judged(path, now):
    age = _age(path, now)
    if age is None:
        return _row('judged', None, None)
    try:
        with open(path, encoding='utf-8', errors='replace') as f:
            n = sum(1 for l in f if l.strip())
        return _row('judged', '%d judged arms' % n, age)
    except OSError:
        return _row('judged', None, None)


def _reads(path, beat, now):
    """the scoreboard's rows, aged by the HUNT's OWN BEAT rather than by the scoreboard's mtime.
    READS-BEAT (row t_26112104523134afaf, engine's review of FUNNEL-LIVE at 04:49:48Z): scoreboard.json is written only
    when a hunt or fresh read FINISHES, so its mtime is the age of the last RESULT, not of the loop - a quiet hour printed
    `reads STALE(114 min)` in RED while the coin loop was printing `GATE-POLL ... fresh queued` every pass. A stage whose
    red fires on a quiet hour is a stage an agent learns to ignore, and the next real stall hides inside it.
    So: the beat (`beat`, the loop's own log) decides freshness, exactly as tools/engine_tab_feed.py:459-464 reads that
    same log ('the log's mtime is the loop's beat'), and the scoreboard's age rides in the VALUE ('2 rows, read 1.0 h ago')
    where a result's age belongs. No beat at all is RED with its reason, never a fall back to the mtime: a silent fallback
    would restore the false red this row removes."""
    age = _age(path, now)
    if age is None:
        return _row('reads', None, None)
    try:
        with open(path, encoding='utf-8') as f:
            rows = json.load(f)
    except (OSError, ValueError):
        return _row('reads', None, None)
    n = len(rows) if isinstance(rows, (list, dict)) else 0
    beat_age = _age(beat, now)
    if beat_age is None:
        return _row('reads', '%d rows, read %s ago' % (n, dur(age)), None,
                    why='no beat: the hunt loop\'s log %s is missing or unreadable, so nothing says the hunt is alive'
                        % (beat or '-'))
    return _row('reads', '%d rows, read %s ago' % (n, dur(age)), beat_age)


def stages(src, now=None):
    """the path as one row per stage, in FUNNEL-AGE's shape: {'stage','value','age_s','limit_s','red','source','why'}"""
    now = now or dt.datetime.now(dt.timezone.utc)
    return [_board(src.get('snapshot'), now), _quick(src.get('quick_state'), now),
            _screens(src.get('screens_dir'), now, src.get('screens_cache')), _stage2(src.get('loop2_state'), now),
            _judged(src.get('loop2_ledger'), now), _reads(src.get('scoreboard'), src.get('loop_log'), now)]


def path_line(rows, age_words=None):
    """the path as one cell string: 'board 4198 open (...) (board snapshot, 34 s) · …', a red stage as STALE(<age>)"""
    age_words = age_words or dur
    cells = []
    for s in rows:
        if s['red']:
            cells.append('%s STALE(%s)' % (s['stage'], age_words(s['age_s'])))
        else:
            cells.append('%s %s (%s, %s)' % (s['stage'], s['value'], s['source'], age_words(s['age_s'])))
    return ' · '.join(cells)


def default_src(root=None):
    """the live paths: the engine checkout the tool lives in, plus the engine's own state folder"""
    root = root or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    eng = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine')
    loop2 = os.path.join(os.path.expanduser('~'), 'engine_loop', 'loop2')
    return {'snapshot': os.path.join(eng, 'board_snapshot.json'),
            'quick_state': os.path.join(eng, 'quick_triage.json'),
            'screens_dir': os.path.join(root, 'studies', 'out', 'layer_screens'),
            'screens_cache': os.path.join(eng, 'state', 'funnel_screens_cache.json'),     # FUNNEL-FAST
            'loop2_state': os.path.join(loop2, 'state.json'),
            'loop2_ledger': os.path.join(loop2, 'ledger.tsv'),
            'scoreboard': os.path.join(eng, 'scoreboard.json'),
            # the hunt loop's own log: tools/engine_tab_feed.py:58 reads it from the Command Center's job logs
            'loop_log': os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter', 'site_jobs_logs',
                                     'forge_gpu_coin_loop.log')}


def main(argv, src=None, now=None):
    """print the path and exit 1 when any stage is red. `src` lets a caller (and a pin) drive the shipped reader over its
    own tree instead of the live one; `now` is the clock the ages are read against.
    WALL-CLOCK (engine FIX 04:49:26Z on t_261121033809cec7ec): before `now` was a parameter the pins planted a tree at a
    frozen NOW and read it at the wall clock, so every pin reddened itself as the clock moved past the plant (a 20 min old
    fixture against a 15 min board limit) - green when written, red an hour later, and a red the lander could not tell from
    a real one. The clock a plant is read at is the clock it was planted at."""
    src = src or default_src(argv[argv.index('--root') + 1] if '--root' in argv else None)
    rows = stages(src, now)
    print('path     %s' % path_line(rows))
    red = [s for s in rows if s['red']]
    for s in red:
        print('  RED %s: %s' % (s['stage'], s['why'] or 'the source is %s old, limit %s'
                                % (dur(s['age_s']), dur(s['limit_s']))))
    return 1 if red else 0


if __name__ == '__main__':
    import sys
    sys.exit(main(sys.argv[1:]))
