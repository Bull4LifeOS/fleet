#!/usr/bin/env python3
"""gain_chain_read.py - one read of the gain chain (W12, engine 11-15): where the gain stands, in one screen.

Five stages, in chain order, each read from the file the chain already writes:
  1 hall     the best finds per tag (gpu_coin_loop_hall.json): tags kept, newest find age in hours
  2 pending  the gate queue: research_arms_pending.json entries + autoship_state.json stages not yet shipped or read
  3 fresh    the fresh verdicts on the scoreboard (scoreboard.json): CONFIRMED / other, rows with a fresh read
  4 ship     the autoship stages that are shipped (autoship_state.json)
  5 version  the last V row of master_builds/VERSIONS.md
The first break is the first stage that is missing, empty, or stale (hall older than 24 h; no fresh verdicts; no V row).
  6 loop     loop2's road to the bot: adoptions, ship reads, loop2 scoreboard rows; a break is a trunk adopted over 12 h
             ago with no whole-trunk read, no row and no judged read (GAIN-CHAIN-LOOP, 11-22)

  python -X utf8 -B tools/gain_chain_read.py            print the one-screen read
  python -X utf8 -B tools/gain_chain_read.py --json     the same as JSON
  python -X utf8 -B tools/gain_chain_read.py --selftest planted files; red when a stage is wrong; writes nothing but its temp folder
Read-only: it never writes to the chain files.
"""
import argparse
import datetime
import json
import os
import re
import shutil
import sys
import tempfile
import time

HOME = os.path.expanduser('~')
ENGINE = os.path.join(HOME, 'B4L', 'agents', 'engine')
VERSIONS = os.path.join(HOME, 'Desktop', 'bull4life_engine_v9', 'master_builds', 'VERSIONS.md')
# HALL-LIMIT (engine 11-15 08:3xZ): a GPU turn is a hunt of at most 1800 s (GPU-ROTATE's timebox) plus the duty gap
# (about 15 min at 67 % duty), and the hall is written at the turn's end, so a working loop refreshes it within ~50 min.
# 25 min named a running hunt as the first break (08:33Z: hall 55 min old while the 08:21Z turn hunted). 60 min still
# shows a dead loop within the hour.
HALL_MAX_AGE_MIN = 60.0
FILE_MAX_AGE_H = 6.0         # gate, ship and fresh files: the chain writes them within a few hours
VERSIONS_MAX_AGE_H = 24.0    # the V rows change at most daily
SHIPPED = {'shipped', 'read'}
# PENDING-FAILED (engine 11-16 19:3xZ, row t_2611161911337a982e): a 'failed' entry is final, not waiting - the 12 'waiting'
# read 19:03Z were 11 failed + 1 unseen_sent. They are counted apart, so 'waiting' is only work that can still move.
FINAL = SHIPPED | {'failed'}


def _load(path, default):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def _age_h(path, now):
    try:
        return (now - os.path.getmtime(path)) / 3600.0
    except OSError:
        return None


HUNTS_DIR = os.path.join(os.environ.get('TEMP') or os.path.join(HOME, 'AppData', 'Local', 'Temp'), 'gpu_coin_loop')
HUNT_FRESH_S = 900   # HALL-WHILE-HUNTING: a running hunt whose status moved inside 15 min is the loop working


def running_hunt(now, hunts_dir=None):
    """HALL-WHILE-HUNTING (engine 11-16 03:4xZ, measured): the night box (gpu_coin_loop LONG-TAGS, up to 4 h) let ENA1mT hunt
    20 generations x ~210 s, so the hall is written ~75 min after the turn began and the 60-min limit called a working
    hunt the first break. -> 'TAG gen n of m' for a hunt whose app_hunter_status.json says running and moved inside
    HUNT_FRESH_S, else ''"""
    try:
        dirs = [os.path.join(hunts_dir or HUNTS_DIR, d) for d in os.listdir(hunts_dir or HUNTS_DIR)]
    except OSError:
        return ''
    for d in dirs:
        f = os.path.join(d, 'app_hunter_status.json')
        try:
            age = now - os.path.getmtime(f)
            if age < 0 or age >= HUNT_FRESH_S:      # a future mtime (clock skew) is not a running hunt (AUDIT-FIX)
                continue
            st = json.load(open(f, encoding='utf-8'))
        except (OSError, ValueError):
            continue
        if st.get('state') == 'running':
            g = st.get('settings') or {}
            name = os.path.basename(d)              # <TAG>-<epoch>: strip the epoch suffix only (AUDIT-FIX)
            head, sep, tail = name.rpartition('-')
            tag = head if (sep and tail.isdigit()) else name
            return '%s gen %s of %s' % (tag, st.get('step'), g.get('generations'))
    return ''


def gate_turns(root, now):
    """HALL-WHILE-GATES (engine 11-17 19:4xZ, measured): GATE-DRAIN (forge 2ce4c075) gives the card up to 4 gate turns before
    a hunt, so the hall was 74 min old while the card served 36 gate sends in one turn, and the chain named 'hall' its first
    break over the real one. -> 'gate turns n' when the loop's state (written inside the hall limit) is on a run of gate
    turns, else ''."""
    path = os.path.join(root, 'gpu_coin_loop_state.json')
    st = _load(path, None)
    age = _age_h(path, now)
    if not isinstance(st, dict) or age is None or age * 60.0 > HALL_MAX_AGE_MIN:
        return ''
    n = int(st.get('gate_turns') or 0)
    return 'gate turns %d (the card serves holdout/fresh reads before the next hunt)' % n if n > 0 else ''


STAGE2_MAX_AGE_MIN = 90.0      # an RSI card turn at least every 90 min (RSI_TURN_S 2700 + a 30-min hunt box)


def stage2_turns(root, now):
    """LIVE-DEAD-SECTIONS (engine_helper 11-23, row t_26112318454859f3d4): the card serves stage 2 most of its busy time (76 %, 11-23),
    so a hall older than HALL_MAX_AGE_MIN is no break while the RSI log and the loop's state (written on every card turn) are
    both inside STAGE2_MAX_AGE_MIN -> 'the card serves stage 2 (...)', else ''. Never a claim without both files fresh."""
    ages = [_age_h(os.path.join(root, f), now) for f in ('gpu_coin_loop_rsi.log', 'gpu_coin_loop_state.json')]
    if any(a is None or a < 0 or a * 60.0 > STAGE2_MAX_AGE_MIN for a in ages):
        return ''
    return 'the card serves stage 2 (RSI turn %.0f min ago)' % (ages[0] * 60.0)


def read_hall(root, now, hunts_dir=None):
    path = os.path.join(root, 'gpu_coin_loop_hall.json')
    hall = _load(path, None)
    if not isinstance(hall, dict):
        return {'stage': 'hall', 'ok': False, 'tags': 0, 'age_min': None, 'why': 'hall file missing or unreadable'}
    age_h = _age_h(path, now)
    age_min = (age_h * 60.0) if age_h is not None and age_h >= 0 else None
    newest = None
    for rows in hall.values():
        for r in rows if isinstance(rows, list) else []:
            t = r.get('at') or r.get('time') if isinstance(r, dict) else None
            if t:
                try:
                    ts = datetime.datetime.fromisoformat(str(t).replace('Z', '+00:00')).timestamp()
                    newest = ts if newest is None else max(newest, ts)
                except ValueError:
                    pass
    ok = bool(hall) and age_min is not None and age_min <= HALL_MAX_AGE_MIN
    hunting = '' if ok or not hall else (running_hunt(now, hunts_dir) or gate_turns(root, now) or stage2_turns(root, now))
    if hunting:
        return {'stage': 'hall', 'ok': True, 'tags': len(hall), 'age_min': None if age_min is None else round(age_min, 1),
                'why': '', 'hunting': hunting}
    if ok:
        why = ''
    elif not hall:
        why = 'hall empty (no tags written yet)'
    elif age_min is None:
        why = 'hall age unknown (unreadable or future timestamp)'
    else:
        why = f'hall not refreshed in {HALL_MAX_AGE_MIN:.0f} min (last {round(age_min)} min ago)'
    return {'stage': 'hall', 'ok': ok, 'tags': len(hall), 'age_min': None if age_min is None else round(age_min, 1),
            'why': why}


def read_pending(root, now):
    arms = _load(os.path.join(root, 'research_arms_pending.json'), None)
    n_arms = len(arms) if isinstance(arms, (dict, list)) else 0
    state = _load(os.path.join(root, 'autoship_state.json'), {})
    waiting = failed = 0
    for v in state.values() if isinstance(state, dict) else []:
        stage = (v or {}).get('stage') if isinstance(v, dict) else None
        if stage == 'failed':
            failed += 1
        elif stage and stage not in FINAL:
            waiting += 1
    age_h = _age_h(os.path.join(root, 'autoship_state.json'), now)
    ok = age_h is not None and age_h >= 0 and age_h <= FILE_MAX_AGE_H
    if ok:
        why = ''
    elif age_h is None:
        why = f'autoship_state missing or unreadable (not written in {FILE_MAX_AGE_H:.0f} h)'
    elif age_h < 0:
        why = 'autoship_state timestamp is in the future'
    else:
        why = f'autoship_state not written in {FILE_MAX_AGE_H:.0f} h (last {round(age_h, 1)} h ago)'
    return {'stage': 'pending', 'ok': ok, 'arms_pending': n_arms,
            'autoship_waiting': waiting, 'autoship_failed': failed,
            'why': why}


HUNT_DIR = os.path.join(os.path.expanduser('~'), 'engine_loop', 'coin_hunt')


def read_fresh(root, now, hunt_dir=None):
    rows = _load(os.path.join(root, 'scoreboard.json'), [])
    confirmed = other = 0
    for r in rows if isinstance(rows, list) else []:
        fresh = r.get('fresh') if isinstance(r, dict) else None
        if isinstance(fresh, dict) and fresh.get('verdict'):
            if str(fresh['verdict']).upper().startswith('CONFIRMED'):
                confirmed += 1
            else:
                other += 1
    age_h = _age_h(os.path.join(root, 'scoreboard.json'), now)
    # CHAIN-FRESH-READS (engine 11-16 07:3xZ, measured): the scoreboard is written only on a PASS, so 6 h with no pass read
    # as a broken chain while the fresh stage worked (ADA6mSWPW 07:03Z, ADA1mSWP 07:09Z: NOT CONFIRMED). The newest fresh
    # READ (a <TAG>.fresh.json the gate writes, pass or not) counts as the stage flowing.
    reads = [os.path.join(root, n) for n in os.listdir(root) if n.endswith('.fresh.json')] if os.path.isdir(root) else []
    # CHAIN-HUNT-FRESH (engine 11-18 02:5xZ, measured): the GPU loop's WaveTrend gates write their fresh READING into
    # ~/engine_loop/coin_hunt/<TAG>.fresh.json (key 'fresh'), not into root; DOGE9mT_C and ENA26mT_C were read 02:04Z
    # while this stage said last_read_h 25.9. A coin_hunt file counts only when it holds a reading (not a bare 'sent').
    hd = HUNT_DIR if hunt_dir is None else hunt_dir
    if hd and os.path.isdir(hd):
        for n in os.listdir(hd):
            if n.endswith('.fresh.json'):
                p = os.path.join(hd, n)
                loaded = _load(p, {})
                if isinstance(loaded, dict) and isinstance(loaded.get('fresh'), dict):
                    reads.append(p)
    read_ages = [a for a in (_age_h(p, now) for p in reads) if a is not None and a >= 0]
    read_h = min(read_ages) if read_ages else None
    score_h = age_h if (age_h is not None and age_h >= 0) else None
    newest = min([a for a in (score_h, read_h) if a is not None], default=None)
    ok = (newest is not None and newest <= FILE_MAX_AGE_H
          and ((confirmed + other) > 0 or (read_h is not None and read_h <= FILE_MAX_AGE_H)))
    return {'stage': 'fresh', 'ok': ok, 'confirmed': confirmed, 'other': other,
            'last_read_h': None if read_h is None else round(read_h, 1),
            'why': '' if ok else 'no fresh verdicts, or no fresh read and no scoreboard row in %.0f h' % FILE_MAX_AGE_H}


def read_ship(root, now):
    state = _load(os.path.join(root, 'autoship_state.json'), {})
    shipped = asked = 0
    for v in state.values() if isinstance(state, dict) else []:
        if isinstance(v, dict) and v.get('stage') == 'shipped':
            shipped += 1
        elif isinstance(v, dict) and v.get('stage') == 'asked':
            asked += 1        # AUTOSHIP-DM: an open ask with the bot counts as flowing - the chain is at the bot, not broken
    age_h = _age_h(os.path.join(root, 'autoship_state.json'), now)
    ok = (shipped + asked) > 0 and age_h is not None and 0 <= age_h <= FILE_MAX_AGE_H
    if ok:
        why = ''
    elif age_h is not None and age_h < 0:
        why = 'autoship_state timestamp is in the future'
    elif (shipped + asked) == 0:
        why = 'no shipped or asked rows'
    else:
        why = 'autoship_state is older than %.0f h' % FILE_MAX_AGE_H
    return {'stage': 'ship', 'ok': ok, 'shipped': shipped, 'asked': asked, 'why': why}


def read_version(versions_path, now):
    last = None
    try:
        with open(versions_path, encoding='utf-8', errors='replace') as f:
            for line in f:
                m = re.match(r'^\|\s*V(\d+)\s*\|', line)
                if m and (last is None or int(m.group(1)) > last[0]):
                    # AUDIT-FIX: the NOTE is the row's final content column (AUDIT-FIX): cells[2] named the coin, not the note
                    note = next((c.strip() for c in reversed(line.split('|')) if c.strip()), '')
                    last = (int(m.group(1)), note[:80])
    except OSError:
        return {'stage': 'version', 'ok': False, 'last_v': None, 'why': 'VERSIONS.md missing'}
    if last is None:
        return {'stage': 'version', 'ok': False, 'last_v': None, 'why': 'no V row'}
    age_h = _age_h(versions_path, now)
    ok = age_h is not None and 0 <= age_h <= VERSIONS_MAX_AGE_H      # a future mtime is not fresh (AUDIT-FIX)
    if ok:
        why = ''
    elif age_h is not None and age_h < 0:
        why = 'VERSIONS.md timestamp is in the future'
    elif age_h is None:
        why = 'VERSIONS.md age unknown'
    else:
        why = 'VERSIONS.md older than %.0f h' % VERSIONS_MAX_AGE_H
    return {'stage': 'version', 'ok': ok, 'last_v': last[0], 'what': last[1],
            'why': why}


# GAIN-CHAIN-LOOP (engine 11-22 10:1xZ, measured): the chain above is the GPU hunt's; the loop's own road to the bot (a
# trunk climb -> ONE whole-trunk ship read -> a loop2 scoreboard row -> autoship) had no link here, and it wrote 0 rows from
# 3 adoptions for 4 days unseen (SHIP-READ-FRESH, SHIP-TRUNK-LIVE). The loop link reads loop2's own state: a break is a
# trunk adopted more than LOOP_SHIP_MAX_H ago with no row, no read running and no judged read for that trunk.
LOOP_STATE = os.path.join(HOME, 'engine_loop', 'loop2', 'state.json')
LOOP_SHIP_MAX_H = 12.0


def _trunk_key(trunk):
    return json.dumps({k: v for k, v in (trunk or {}).items() if not str(k).startswith('_')}, sort_keys=True)


def read_loop(loop_path, root, now):
    st = _load(loop_path, None)
    if not isinstance(st, dict):
        return {'stage': 'loop', 'ok': True, 'adoptions': 0, 'why': ''}
    import hashlib
    hist = st.get('history') or []
    # TRUNK-REBASE (row t_261123205108a03c7b): a rebase sets a new base, which no ship read follows; only the adoptions
    # made on top of it need one
    last = max([i for i, h in enumerate(hist) if h.get('arm') == 'FIX_rebase'], default=-1)
    adopted = [h for h in hist[last + 1:] if h.get('arm') and not str(h['arm']).startswith('FIX_')]
    key = _trunk_key(st.get('trunk'))
    key8 = hashlib.sha1(key.encode('utf-8')).hexdigest()[:8]
    ships = [b for b in (st.get('batches') or {}).values() if isinstance(b, dict) and b.get('ship_for')]
    mine = [b for b in ships if b['ship_for'].get('whole') and b['ship_for'].get('key') == key]
    board = _load(os.path.join(root, 'scoreboard.json'), [])
    rows = [r for r in board if isinstance(r, dict) and str(r.get('candidate') or '').startswith('auto: loop2-')] if isinstance(board, list) else []
    if any(str(r.get('candidate')).endswith('-' + key8) for r in rows):
        trunk_read = 'row'
    elif any(b.get('state') == 'running' for b in mine):
        trunk_read = 'running'
    elif any(b.get('state') == 'read' for b in mine):
        trunk_read = 'judged, no row (it lost)'
    else:
        trunk_read = 'none'
    age_h = None
    raw_h = None
    if adopted:
        try:
            t = datetime.datetime.strptime(str(adopted[-1]['at'])[:19], '%Y-%m-%dT%H:%M:%S').replace(tzinfo=datetime.timezone.utc)
            raw_h = (now - t.timestamp()) / 3600.0
            age_h = round(raw_h, 1)
        except ValueError:
            age_h = None
    ok = not adopted or trunk_read != 'none' or (raw_h is not None and 0 <= raw_h <= LOOP_SHIP_MAX_H)   # raw age: rounding a small negative to -0.0 would pass (AUDIT-FIX)
    if ok:
        why = ''
    elif raw_h is not None and raw_h < 0:
        why = 'the trunk adoption is stamped in the future (no ship read, no row, no judged read)'
    elif raw_h is None:
        why = 'the trunk adoption time is unreadable (no ship read, no row, no judged read)'
    else:
        why = 'the trunk adopted %.1f h ago has no ship read, no row and no judged read' % (age_h or 0)
    return {'stage': 'loop', 'ok': ok, 'adoptions': len(adopted), 'ship_reads': len(ships), 'loop2_rows': len(rows),
            'trunk_read': trunk_read, 'last_adopted_h': age_h,
            'why': why}


def chain(root=ENGINE, versions=VERSIONS, now=None, loop=None):
    now = time.time() if now is None else now
    if loop is None:                                    # an explicit '' is a path the caller chose (AUDIT-FIX)
        loop = LOOP_STATE if root == ENGINE else os.path.join(root, 'loop2_state.json')
    stages = [read_hall(root, now), read_pending(root, now), read_fresh(root, now), read_ship(root, now), read_version(versions, now),
              read_loop(loop, root, now)]
    first = next((s for s in stages if not s['ok']), None)
    return {'generated': datetime.datetime.fromtimestamp(now, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
            'stages': stages, 'first_break': None if first is None else first['stage'],
            'first_break_why': '' if first is None else first['why']}


def stage_line(s):
    """one stage as the screen shows it ('ok  hall  tags 42, age_min 12'): the ONE formatter, shared by render() here and
    by the Engine tab's feed (W27), so the screen and the page can never disagree."""
    detail = ', '.join(f'{k} {v}' for k, v in s.items() if k not in ('stage', 'ok', 'why'))
    stage = s.get('stage')
    return f"{'ok ' if s.get('ok') else 'BRK'} {str(stage if stage is not None else '?'):8s} {detail}" + (f"  ({s.get('why')})" if s.get('why') else '')


def stage_lines(c):
    """the six stage lines of a chain read (the GPU chain, then the loop link)"""
    return [stage_line(s) for s in c['stages']]


def render(c):
    lines = [f"gain chain {c['generated']}"]
    lines += ['  ' + x for x in stage_lines(c)]
    fb = c.get('first_break')                                    # 0 is a stage value, not 'none' (AUDIT-FIX)
    lines.append(f"first break: {fb if fb is not None else 'none'}"
                 + (f" - {c.get('first_break_why')}" if fb is not None else ''))
    return '\n'.join(lines)


def selftest():
    tmp = tempfile.mkdtemp(prefix='chain_read_selftest_')
    was_hunts = globals()['HUNTS_DIR']
    globals()['HUNTS_DIR'] = os.path.join(tmp, 'hunts')            # the real temp folder may hold a live hunt: never read it here
    try:
        root = os.path.join(tmp, 'engine')
        os.makedirs(root)
        now = time.time()
        fresh_t = datetime.datetime.fromtimestamp(now - 3600, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        with open(os.path.join(root, 'gpu_coin_loop_hall.json'), 'w', encoding='utf-8') as f:
            json.dump({'XRP6mSWP': [{'score': 80, 'at': fresh_t}]}, f)
        with open(os.path.join(root, 'research_arms_pending.json'), 'w', encoding='utf-8') as f:
            json.dump({'arm1': {}}, f)
        with open(os.path.join(root, 'autoship_state.json'), 'w', encoding='utf-8') as f:
            json.dump({'A|x': {'stage': 'shipped'}, 'B|y': {'stage': 'leader'}, 'C|z': {'stage': 'asked', 'dm': 750},
                       'D|w': {'stage': 'failed'}, 'E|v': {}}, f)
        with open(os.path.join(root, 'scoreboard.json'), 'w', encoding='utf-8') as f:
            json.dump([{'coin': 'X', 'fresh': {'verdict': 'CONFIRMED'}}, {'coin': 'Y', 'fresh': {'verdict': 'NOT CONFIRMED'}}], f)
        versions = os.path.join(tmp, 'VERSIONS.md')
        with open(versions, 'w', encoding='utf-8') as f:
            f.write('| V1 | a | b |\n| V7 | ADA 9m | fresh 24/0 |\n| V3 | x | y |\n')
        for fn in ('gpu_coin_loop_hall.json', 'research_arms_pending.json', 'autoship_state.json', 'scoreboard.json'):
            p = os.path.join(root, fn)
            os.utime(p, (now, now))    # written after `now` was taken: pin the mtime so a fresh file reads as age 0, not a future mtime (a negative age)
        os.utime(versions, (now, now))   # the same for VERSIONS.md: its future mtime would be a negative age (AUDIT-FIX)
        green = chain(root, versions, now)
        checks = {
            'hall fresh reads ok': green['stages'][0]['ok'] is True,
            'pending counts the unshipped stages (leader and asked)': green['stages'][1]['autoship_waiting'] == 2,
            'PENDING-FAILED: a failed entry is final, counted apart, never waiting': green['stages'][1].get('autoship_failed') == 1,
            'fresh verdicts counted (1 confirmed, 1 other)': (green['stages'][2]['confirmed'], green['stages'][2]['other']) == (1, 1),
            'AUTOSHIP-DM: the ship link counts an open asked row as flowing': green['stages'][3]['ok'] is True
            and green['stages'][3]['shipped'] == 1 and green['stages'][3]['asked'] == 1,
            'last V row is V7 (max, not last line)': green['stages'][4]['last_v'] == 7,
            'all green: no first break': green['first_break'] is None,
        }
        asked_root = os.path.join(tmp, 'asked_only')
        os.makedirs(asked_root)
        with open(os.path.join(asked_root, 'gpu_coin_loop_hall.json'), 'w', encoding='utf-8') as f:
            json.dump({'XRP6mSWP': [{'score': 80, 'at': fresh_t}]}, f)
        with open(os.path.join(asked_root, 'autoship_state.json'), 'w', encoding='utf-8') as f:
            json.dump({'D|w': {'stage': 'asked', 'dm': 900}}, f)
        for fn in ('gpu_coin_loop_hall.json', 'autoship_state.json'):
            os.utime(os.path.join(asked_root, fn), (now, now))   # pin mtimes: written after `now`, else negative ages (AUDIT-FIX)
        a_only = chain(asked_root, versions, now)['stages'][3]
        checks['AUTOSHIP-DM: asked-only state still flows the ship link (the chain is at the bot, not broken)'] = \
            a_only['ok'] is True and a_only['shipped'] == 0 and a_only['asked'] == 1
        # red plant: a stale hall and no V row must name the hall as the first break
        stale_root = os.path.join(tmp, 'stale')
        os.makedirs(stale_root)
        with open(os.path.join(stale_root, 'gpu_coin_loop_hall.json'), 'w', encoding='utf-8') as f:
            json.dump({'XRP6mSWP': [{'score': 80, 'at': '2020-01-01T00:00:00Z'}]}, f)
        os.utime(os.path.join(stale_root, 'gpu_coin_loop_hall.json'), (now - 2 * 3600, now - 2 * 3600))   # written 2 h ago
        red = chain(stale_root, os.path.join(tmp, 'missing.md'), now)
        checks['stale hall with no V row names the hall as first break'] = red['first_break'] == 'hall'
        # HALL-WHILE-GATES: a stale hall while the loop's state (written now) is on a run of gate turns is not the break
        sp = os.path.join(stale_root, 'gpu_coin_loop_state.json')
        with open(sp, 'w', encoding='utf-8') as f:
            json.dump({'gate_turns': 2, 'last_kind': 'rsi'}, f)
        os.utime(sp, (now - 60, now - 60))
        gt = chain(stale_root, os.path.join(tmp, 'missing.md'), now)['stages'][0]
        checks['HALL-WHILE-GATES: a stale hall during gate turns is ok and says so'] = \
            gt['ok'] is True and 'gate turns 2' in str(gt.get('hunting'))
        with open(sp, 'w', encoding='utf-8') as f:
            json.dump({'gate_turns': 0, 'last_kind': 'bot'}, f)
        os.utime(sp, (now - 60, now - 60))
        checks['HALL-WHILE-GATES: no gate turn running = the stale hall is still the break'] = \
            chain(stale_root, os.path.join(tmp, 'missing.md'), now)['first_break'] == 'hall'
        os.remove(sp)
        # a hall written 10 minutes ago is inside the 60-minute limit
        os.utime(os.path.join(root, 'gpu_coin_loop_hall.json'), (now - 600, now - 600))
        checks['hall 10 min old is ok (inside the 60 min limit)'] = chain(root, versions, now)['stages'][0]['ok'] is True
        checks['hall 55 min old is ok (one turn plus its duty gap)'] = (os.utime(os.path.join(root, 'gpu_coin_loop_hall.json'), (now - 3300, now - 3300)) or True) and chain(root, versions, now)['stages'][0]['ok'] is True
        checks['hall 70 min old is a break'] = (os.utime(os.path.join(root, 'gpu_coin_loop_hall.json'), (now - 4200, now - 4200)) or True) and chain(root, versions, now)['stages'][0]['ok'] is False
        # HALL-WHILE-HUNTING: the same 70-min hall with a running hunt whose status moved 2 min ago is the loop working
        hd = os.path.join(globals()['HUNTS_DIR'], 'ENA1mT-1794798396')
        os.makedirs(hd)
        sf = os.path.join(hd, 'app_hunter_status.json')
        with open(sf, 'w', encoding='utf-8') as f:
            json.dump({'state': 'running', 'step': 9, 'settings': {'generations': 20}}, f)
        os.utime(sf, (now - 120, now - 120))
        hh = chain(root, versions, now)['stages'][0]
        checks['HALL-WHILE-HUNTING: a 70-min hall with a hunt running 2 min ago is ok, named'] = hh['ok'] is True and hh.get('hunting') == 'ENA1mT gen 9 of 20'
        os.utime(sf, (now - 1800, now - 1800))
        checks['HALL-WHILE-HUNTING plant: a hunt status 30 min old does not hide a stale hall'] = chain(root, versions, now)['stages'][0]['ok'] is False
        # CHAIN-FRESH-READS: a scoreboard 7 h old with a fresh read 30 min ago is flowing; with the read 7 h old too, a break
        sb = os.path.join(root, 'scoreboard.json')
        os.utime(sb, (now - 7 * 3600, now - 7 * 3600))
        fr = os.path.join(root, 'ADA1mSWP.fresh.json')
        with open(fr, 'w', encoding='utf-8') as f:
            json.dump({'verdict': 'NOT CONFIRMED'}, f)
        os.utime(fr, (now - 1800, now - 1800))
        checks['CHAIN-FRESH-READS: a fresh read 30 min ago keeps the stage flowing with a 7 h old scoreboard'] = \
            read_fresh(root, now, hunt_dir="")['ok'] is True
        os.utime(fr, (now - 7 * 3600, now - 7 * 3600))
        checks['CHAIN-FRESH-READS plant: no read and no row in 6 h is still a break'] = read_fresh(root, now, hunt_dir='')['ok'] is False
        hd = os.path.join(root, 'hunt')
        os.makedirs(hd, exist_ok=True)
        hf = os.path.join(hd, 'DOGE9mT_C.fresh.json')
        with open(hf, 'w', encoding='utf-8') as f:
            json.dump({'sent': 1}, f)
        os.utime(hf, (now - 1800, now - 1800))
        checks['CHAIN-HUNT-FRESH: a coin_hunt file with only a send is not a read'] = read_fresh(root, now, hunt_dir=hd)['ok'] is False
        with open(hf, 'w', encoding='utf-8') as f:
            json.dump({'fresh': {'better': 24, 'worse': 0}}, f)
        os.utime(hf, (now - 1800, now - 1800))
        checks['CHAIN-HUNT-FRESH: a coin_hunt fresh READING 30 min old keeps the stage flowing'] =             read_fresh(root, now, hunt_dir=hd)['ok'] is True and read_fresh(root, now, hunt_dir=hd)['last_read_h'] == 0.5
        with open(sf, 'w', encoding='utf-8') as f:
            json.dump({'state': 'done', 'step': 20, 'settings': {'generations': 20}}, f)
        checks['HALL-WHILE-HUNTING plant: a finished hunt does not hide a stale hall'] = chain(root, versions, now)['stages'][0]['ok'] is False
        # write trap: the read writes nothing
        before = sorted(os.path.join(d, f) for d, _, fs in os.walk(root) for f in fs)
        chain(root, versions, now)
        after = sorted(os.path.join(d, f) for d, _, fs in os.walk(root) for f in fs)
        checks['reads only, writes nothing'] = before == after
        # GAIN-CHAIN-LOOP: the loop link, on planted loop2 states
        lp = os.path.join(tmp, 'loop2_state.json')
        old_t = datetime.datetime.fromtimestamp(now - 13 * 3600, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        trunk = {'B4L_WT_N3': '4', 'B4L_FLIP_DWELL': '2'}
        with open(lp, 'w', encoding='utf-8') as f:
            json.dump({'trunk': trunk, 'history': [{'at': old_t, 'arm': 'FDW2'}], 'batches': {}}, f)
        lo = chain(root, versions, now, loop=lp)['stages'][5]
        checks['GAIN-CHAIN-LOOP: a trunk adopted 13 h ago with no ship read is a break'] = lo['ok'] is False and lo['trunk_read'] == 'none'
        with open(lp, 'w', encoding='utf-8') as f:
            json.dump({'trunk': trunk, 'history': [{'at': old_t, 'arm': 'FDW2'}], 'batches': {'b1': {'state': 'running', 'ship_for': {
                'whole': True, 'key': _trunk_key(trunk)}}}}, f)
        checks['GAIN-CHAIN-LOOP: a whole-trunk read running is flowing'] = chain(root, versions, now, loop=lp)['stages'][5]['ok'] is True
        with open(lp, 'w', encoding='utf-8') as f:
            json.dump({'trunk': trunk, 'history': [{'at': old_t, 'arm': 'FDW2'}], 'batches': {'b1': {'state': 'running', 'ship_for': {
                'key': _trunk_key(trunk)}}}}, f)
        checks['GAIN-CHAIN-LOOP: an adoption-only read does not count for the whole trunk'] =             chain(root, versions, now, loop=lp)['stages'][5]['ok'] is False
        with open(lp, 'w', encoding='utf-8') as f:                  # TRUNK-REBASE: the rebase that followed the adoption
            json.dump({'trunk': {'B4L_FLIP_DWELL': '2'}, 'history': [{'at': old_t, 'arm': 'FDW2'}, {'at': old_t, 'arm': 'FIX_rebase'}],
                       'batches': {}}, f)
        lo = chain(root, versions, now, loop=lp)['stages'][5]
        checks['GAIN-CHAIN-LOOP: a rebase base needs no ship read; adoptions count from it'] = lo['ok'] is True and lo['adoptions'] == 0
        checks['GAIN-CHAIN-LOOP: no loop state on this machine is no break'] =             chain(root, versions, now, loop=os.path.join(tmp, 'none.json'))['stages'][5]['ok'] is True
        ok = all(checks.values())
        for k, v in checks.items():
            print(('ok  ' if v else 'FAIL') + ' ' + k)
        print('selftest', 'GREEN' if ok else 'RED', f'{sum(checks.values())}/{len(checks)}')
        return 0 if ok else 1
    finally:
        globals()['HUNTS_DIR'] = was_hunts
        shutil.rmtree(tmp, ignore_errors=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    c = chain()
    print(json.dumps(c, indent=1) if a.json else render(c))
    return 0


if __name__ == '__main__':
    sys.exit(main())
