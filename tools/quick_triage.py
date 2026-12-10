#!/usr/bin/env python
"""quick_triage.py - QUICK-TRIAGE (round 5's ONE change; engine_helper 11-19, row t_2611191602228d3006).

Why (ROUND4-READ, engine_helper/current/report/round4-read-1119.md, measured 11-19):
- layers land at about 193 an hour, and 12-28 an hour are screened;
- 2,517 layer cards done that day had no screen card at all, and the open screen cards were a median 36.9 h old;
- the quick read (studies/layer_screen.py --quick: one coin, the last fifth of the bars, median 6.6 CPU s) predicts the
  full screen: on 338 calibrated layers, quick p < 0.20 kept 48 of 48 carriers, and p < 0.02 picked 22 % of the layers
  holding 44 of the 48. Of 27 layers the quick read stopped, 22 of 22 checkable read NO INFORMATION in the full screen.

So the screen runs as an evaluation cascade (AlphaEvolve): the cheap stage reads EVERY landed layer as it lands, the
expensive stage (the unchanged 5-coin screen, tools/screen_runner.py) gets only the layers that pass.

One pass (the job `quick_triage`):
1. the landed layers: done 'RSI-CARD LZnnn' build rows whose layer file exists (studies/layers/fleet/<LZ>.py, or the
   path tools/text_layer_land.py recorded for the row) - the same map loop_v2.mint_screen_judge_rows mints from;
   - merged into this job's own landed ledger (st['landed'] = {LZ: layer path} in quick_triage.json), and the queue is
   read from the ledger: BOARD-SMALL's board copy drops a row 7 days after it closed, and a layer that landed before that
   still has its read owed (the review of 8bfbd2a8; the ledger was seeded once from the last whole-board copy);
   - RSI-CARD-SHORT: the copy drops a closed RSI card a day after it closed, and a layer file can land later than that,
   so a done LZ card with no file yet waits in st['owed'] for 7 days and is matched every pass (OWED_KEEP_S);
2. drop the ones already read: a screen json studies/out/layer_screens/<LZ>_3m.json (a full screen or a quick stop),
   or a quick json studies/out/layer_screens/quick/<LZ>.json; and the ones that failed MAX_FAILS (or timed out MAX_SLOW) times here
   (each leaves the ledger then);
3. newest first, at most PAR reads at once at idle priority: `layer_screen.py --quick` into a temp json;
4. NO INFORMATION: the json becomes the layer's screen (<LZ>_3m.json, the same file a --quick-first stop writes, so the
   archive, the bandit and the funnel count it as before), and the layer's open SC card, re-read from the hub and still
   todo, is closed done with the verdict. Any other read goes to quick/<LZ>.json and never to the main path: a quick
   CARRIES is not a screen, the full screen still decides.

    python tools/quick_triage.py           one pass (the job runs it)
    python tools/quick_triage.py --dry     say what it would read, read nothing
    python tools/quick_triage.py status    reads an hour (last 6 h) and the fails
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import time
try:  # REPLACE-SAFE (engine 11-23): a reader's lock on Windows never kills the pass
    from state_io import replace as _safe_replace
except ImportError:  # copied alone (the box): the bare replace, as before
    _safe_replace = os.replace

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOME = os.path.expanduser('~')
STATE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'quick_triage.json')
TEXT_LAND_STATE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'text_layer_land.json')
FLEET = 'studies/layers/fleet'
SCREENS = 'studies/out/layer_screens'
QUICK_DIR = SCREENS + '/quick'
COINS = 'xrp,doge,ena,near,ada'
PAR = 2                  # Rule 2.8: CPU work at idle priority on 1-2 threads
READ_TIMEOUT_S = 150     # a wall cap for one read (median 6.6 CPU s)
OPEN_S = 360             # stop opening reads this far into a pass (the job's limit is 570 s)
MAX_FAILS = 2            # a layer that failed this often here is left to its SC card (the runner's failure ladder)
# QT-SLOW (11-19 19:5xZ): a timeout is the LAPTOP's state, not the layer's. A busy laptop (reads 20 s at 18:16Z, 150 s
# timeouts from 19:2xZ) cost 4 layers their triage for good under MAX_FAILS. So a timeout ends the pass's new reads (back
# off), the layer goes behind the fresh ones, and only MAX_SLOW timeouts leave it to its SC card.
MAX_SLOW = 3
HOURS_KEPT = 48
LZ_RE = re.compile(r'RSI-CARD\s+(LZ\d+)\b')
SC_RE = re.compile(r'RSI-CARD\s+SC\d+\s+Screen\s+(LZ\d+)')
JG_RE = re.compile(r'RSI-CARD\s+JG\d+\s')


def _now_iso(t=None):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() if t is None else t))


def read_state(path=None):
    try:
        st = json.load(open(path or STATE, encoding='utf-8'))
        return st if isinstance(st, dict) else {}
    except (OSError, ValueError):
        return {}


def write_state(st, path=None):
    p = path or STATE
    os.makedirs(os.path.dirname(p), exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix='.quick_triage_', suffix='.tmp', dir=os.path.dirname(p))
    with os.fdopen(fd, 'w', encoding='utf-8') as f:
        json.dump(st, f, indent=1)
    _safe_replace(tmp, p)


def text_landed(path=None):
    """{row id: 'studies/layers/fleet/<file>.py'} from tools/text_layer_land.py's own state (loop_v2._text_landed's rule)"""
    try:
        h = json.load(open(path or TEXT_LAND_STATE, encoding='utf-8')).get('handled') or {}
        return {str(k): str(v) for k, v in h.items() if isinstance(v, str) and v.endswith('.py')}
    except (OSError, ValueError, AttributeError):
        return {}


def _names(folder):
    """the file names in a folder, read once: one scandir lists 12,500 layer files in 0.1 s, where 3 x 4,000 exists()
    calls took 23 s on the busy laptop disk (11-19 16:2xZ)"""
    try:
        return {e.name for e in os.scandir(folder)}
    except OSError:
        return set()


def landed(rows, text_map, root=ROOT):
    """{LZ id: layer path relative to root} for done LZ build rows whose layer file exists"""
    out = {}
    have = _names(os.path.join(root, FLEET))
    for r in rows or []:
        t = str(r.get('title') or '')
        if SC_RE.search(t) or JG_RE.search(t) or str(r.get('status')) != 'done':
            continue
        m = LZ_RE.search(t)
        if not m:
            continue
        lz = m.group(1)
        rec = (text_map.get(str(r.get('id'))) or '').replace('\\', '/')
        if lz + '.py' in have:
            out[lz] = '%s/%s.py' % (FLEET, lz)
        elif rec and os.path.dirname(rec) == FLEET and os.path.basename(rec) in have:
            out[lz] = rec
        elif rec and os.path.dirname(rec) != FLEET and os.path.exists(os.path.join(root, rec)):   # elsewhere: ask the disk
            out[lz] = rec
    return out


def p_index(root=ROOT):
    return os.path.join(root, QUICK_DIR, '_p.json')


def merge_index(new, root=ROOT):
    """quick/_p.json = {LZ: quick p} of the reads that went on (1.0 when nothing was measurable): loop_v2's mint reads
    this one file to card the passers lowest p first"""
    if not new:
        return
    try:
        d = json.load(open(p_index(root), encoding='utf-8'))
        d = d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        d = {}
    d.update(new)
    fd, tmp = tempfile.mkstemp(prefix='.p_', suffix='.tmp', dir=os.path.join(root, QUICK_DIR))
    with os.fdopen(fd, 'w', encoding='utf-8') as f:
        json.dump(d, f, sort_keys=True)
    _safe_replace(tmp, p_index(root))


def main_json(lz, root=ROOT):
    return os.path.join(root, SCREENS, '%s_3m.json' % lz)


def quick_json(lz, root=ROOT):
    return os.path.join(root, QUICK_DIR, '%s.json' % lz)


def prune_ledger(st, root=ROOT):
    """st['landed'] without the layers that need no read any more: a screen or quick json exists, or MAX_FAILS failures
    or MAX_SLOW timeouts here (left to the SC card) -> the ledger"""
    fails, slow = st.get('fails') or {}, st.get('slow') or {}
    led = st.get('landed') if isinstance(st.get('landed'), dict) else {}
    screens, quick = _names(os.path.join(root, SCREENS)), _names(os.path.join(root, QUICK_DIR))
    st['landed'] = {lz: p for lz, p in led.items()
                    if lz + '_3m.json' not in screens and lz + '.json' not in quick and int(fails.get(lz) or 0) < MAX_FAILS
                    and int(slow.get(lz) or 0) < MAX_SLOW}
    return st['landed']


# RSI-CARD-SHORT (engine 11-28): the board copy keeps a closed RSI card a day (BOARD-SMALL kept it 7 days), and a layer
# is queued only by a pass that sees its done LZ build card AND its layer file. A file can land after its card closed -
# measured 11-28 on the live copy, text_layer_land.json and the live tree's file times (read-only): 55 of 11,751 done LZ
# build cards of the 7-day copy got their file over 24 h after the card closed, 200 over 12 h, the latest 42.4 h. So a done
# LZ card with no file yet is kept here (st['owed'] = {row id: {lz, title, at}}) for the copy's old 7 days, and matched
# every pass like a row of the copy; it leaves once its layer joins the ledger.
OWED_KEEP_S = 7 * 86400


def _owed_rows(st, rows, now):
    """(owed, stand-in rows): st['owed'] without the cards closed over OWED_KEEP_S ago, and one row per owed card that
    `rows` does not hold (id, title, status done: what landed() reads)"""
    cut = _now_iso(now - OWED_KEEP_S)
    led = st.get('owed') if isinstance(st.get('owed'), dict) else {}
    owed = {k: v for k, v in led.items() if isinstance(v, dict) and str(v.get('at') or '') >= cut}
    held = {str(r.get('id')) for r in rows or []}
    return owed, [{'id': k, 'title': v.get('title'), 'status': 'done'} for k, v in owed.items() if k not in held]


def merge_landed(st, rows, text_map, root=ROOT, now=None):
    """BOARD-SMALL (the review of 8bfbd2a8): the landed layers of `rows` join the job's own ledger st['landed'], and the
    ledger is pruned. The board copy keeps a closed row 7 days, so a layer whose land row closed earlier is known here only
    from the ledger: its read is still owed until it is done or given up. RSI-CARD-SHORT: the done LZ cards of `rows`
    whose layer file has not come yet wait in st['owed'] (OWED_KEEP_S) and are matched with them. -> the ledger"""
    now = time.time() if now is None else now
    owed, stand = _owed_rows(st, rows, now)
    got = landed(list(rows or []) + stand, text_map, root)
    for r in rows or []:
        t = str(r.get('title') or '')
        m = LZ_RE.search(t)
        if m and str(r.get('status')) == 'done' and not SC_RE.search(t) and not JG_RE.search(t) and m.group(1) not in got:
            owed.setdefault(str(r.get('id')), {'lz': m.group(1), 'title': t[:200],
                                               'at': str(r.get('done_at') or r.get('updated_at') or _now_iso(now))})
    cut = _now_iso(now - OWED_KEEP_S)
    st['owed'] = {k: v for k, v in owed.items() if v.get('lz') not in got and str(v.get('at') or '') >= cut}
    led = st.get('landed') if isinstance(st.get('landed'), dict) else {}
    led.update(got)
    st['landed'] = led
    return prune_ledger(st, root)


def todo_reads(rows, text_map, st, root=ROOT):
    """[(LZ, layer path)] still to read, from the ledger after `rows` joined it (st['landed'] changes: the caller writes
    the state), newest LZ first; a layer that timed out goes behind every fresh one"""
    slow = st.get('slow') or {}
    left = sorted(merge_landed(st, rows, text_map, root).items(), key=lambda x: x[0], reverse=True)
    return sorted(left, key=lambda x: int(slow.get(x[0]) or 0))          # stable: newest first within each count


def open_sc(rows):
    """{LZ: SC row} of the screen cards still todo"""
    return {SC_RE.search(str(r.get('title'))).group(1): r for r in rows or []
            if SC_RE.search(str(r.get('title') or '')) and str(r.get('status')) == 'todo'}


def _idle_flags():
    if os.name != 'nt':
        return 0
    return getattr(subprocess, 'IDLE_PRIORITY_CLASS', 0x40) | getattr(subprocess, 'CREATE_NO_WINDOW', 0x08000000)


# QT-THREADS (engine 11-19 23:5xZ): a screen at full numpy width took cores the laptop does not have (9 screens ~12 of 16),
# so a quick read runs every numeric pool on ONE thread - the fleet's own set (fleet_offload LOCAL_THREAD_ENV).
THREAD_ENV = {'OMP_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1', 'NUMEXPR_NUM_THREADS': '1',
              'NUMBA_NUM_THREADS': '1', 'VECLIB_MAXIMUM_THREADS': '1'}


def start_read(lz, layer, root=ROOT):
    """one `layer_screen.py --quick` at idle priority, one thread per numeric pool, into a temp json -> (process, temp
    path, log path)"""
    os.makedirs(os.path.join(root, QUICK_DIR), exist_ok=True)
    tmp = os.path.join(root, QUICK_DIR, '.reading_%s.json' % lz)
    log = os.path.join(root, QUICK_DIR, '.reading_%s.log' % lz)
    argv = [sys.executable, '-X', 'utf8', '-B', 'studies/layer_screen.py', '--layer', layer, '--tfs', '3m',
            '--coins', COINS, '--quick', '--out', tmp]
    lf = open(log, 'w', encoding='utf-8')
    p = subprocess.Popen(argv, cwd=root, stdout=lf, stderr=subprocess.STDOUT, creationflags=_idle_flags(),
                         env=dict(os.environ, **THREAD_ENV))
    lf.close()
    return p, tmp, log


def _tail(path, n=2):
    try:
        return ' | '.join(open(path, encoding='utf-8', errors='replace').read().strip().splitlines()[-n:])[:300]
    except OSError:
        return ''


def close_card(hub, row, lz, out, root=ROOT):
    """a quick stop closes the layer's open SC card - only if the hub still says todo (a claim decision re-reads the row)"""
    try:
        now = hub.call('/api/v2/tasks/%s' % row['id']) or {}
        now = now.get('task', now) if isinstance(now, dict) else {}
        if str(now.get('status')) != 'todo':
            return 'card %s is %s now: left to its holder' % (row['id'], now.get('status'))
        rel = os.path.relpath(main_json(lz, root), root).replace('\\', '/')
        hub.call('/api/v2/tasks/%s/update' % row['id'], {
            'status': 'done', 'evidence': [{'type': 'run', 'ref': rel, 'note': 'the quick read json on the laptop'}],
            'note': 'SCREEN %s: NO INFORMATION      %s\nlayer %s, %s, read by tools/quick_triage.py (QUICK-TRIAGE: the quick '
                    'read stops it before the 5-coin screen, the same stop a --quick-first screen makes)'
                    % (lz, (out.get('quick_read') or {}).get('why', ''), out.get('layer'), rel)})
        return 'card %s closed' % row['id']
    except Exception as e:                                  # noqa: BLE001 - the screen json stands; the runner's quick-first stops it again
        return 'card %s not closed (%s)' % (row['id'], str(e)[:80])


def finish(lz, layer, rc, tmp, log, st, cards, hub, root=ROOT, cpu_note=''):
    """route one ended read -> one line"""
    out = None
    try:
        out = json.load(open(tmp, encoding='utf-8')) if rc == 0 else None
    except (OSError, ValueError):
        out = None
    if isinstance(rc, str) and rc.startswith('timeout'):                  # QT-SLOW: the laptop's state, not a layer fault
        st.setdefault('slow', {})[lz] = int((st.get('slow') or {}).get(lz) or 0) + 1
        for f in (tmp, log):
            try:
                os.remove(f)
            except OSError:
                pass
        return 'quick_triage: %s SLOW (%s): the laptop is busy; read again behind the fresh layers' % (lz, rc)
    if not out or not out.get('verdict'):
        st.setdefault('fails', {})[lz] = int((st.get('fails') or {}).get(lz) or 0) + 1
        why = _tail(log)
        for f in (tmp, log):
            try:
                os.remove(f)
            except OSError:
                pass
        return 'quick_triage: %s FAILED (exit %s): %s' % (lz, rc, why)
    hour = time.strftime('%Y-%m-%dT%H', time.gmtime())
    st.setdefault('reads', {})[hour] = int((st.get('reads') or {}).get(hour) or 0) + 1
    v = out['verdict']
    if v == 'NO INFORMATION':
        _safe_replace(tmp, main_json(lz, root))
        st.setdefault('stops', {})[hour] = int((st.get('stops') or {}).get(hour) or 0) + 1
        said = close_card(hub, cards[lz], lz, out, root) if (hub is not None and lz in cards) else 'no open card'
        line = 'quick_triage: %s stops (NO INFORMATION) -> %s; %s' % (lz, os.path.basename(main_json(lz, root)), said)
    else:
        _safe_replace(tmp, quick_json(lz, root))
        p = ((out.get('quick_read') or {}).get('best') or {}).get('p')
        st.setdefault('_new_p', {})[lz] = float(p) if isinstance(p, (int, float)) else 1.0
        line = 'quick_triage: %s goes on (%s%s) -> quick/%s.json' % (lz, v, ', p %.3f' % p if isinstance(p, (int, float)) else '', lz)
    try:
        os.remove(log)
    except OSError:
        pass
    return line + cpu_note


def _prune(st, now=None):
    cut = time.strftime('%Y-%m-%dT%H', time.gmtime((time.time() if now is None else now) - HOURS_KEPT * 3600))
    for k in ('reads', 'stops'):
        st[k] = {h: n for h, n in (st.get(k) or {}).items() if h >= cut}


def run_pass(rows, hub=None, root=ROOT, state_path=None, text_map=None, starter=None, par=PAR, open_s=OPEN_S,
             timeout_s=READ_TIMEOUT_S, clock=time.time, sleep=time.sleep, say=print):
    """one pass -> (reads ended, lines). `starter(lz, layer, root)` -> (process-like with poll()/kill(), tmp, log);
    the tests hand a fake one, and a fake clock."""
    st = read_state(state_path)
    text_map = text_landed() if text_map is None else text_map
    queue = todo_reads(rows, text_map, st, root)
    cards = open_sc(rows)
    starter = starter or start_read
    t0, running, lines, busy = clock(), [], [], False
    say('quick_triage: %d landed layers to read (newest first), %d open SC cards' % (len(queue), len(cards)))
    while queue or running:
        while queue and not busy and len(running) < par and clock() - t0 < open_s:
            lz, layer = queue.pop(0)
            p, tmp, log = starter(lz, layer, root)
            running.append((p, lz, layer, tmp, log, clock()))
        if not running:
            break
        for item in list(running):
            p, lz, layer, tmp, log, t1 = item
            rc = p.poll()
            if rc is None and clock() - t1 > timeout_s:
                try:
                    p.kill()
                except Exception:                           # noqa: BLE001
                    pass
                rc = 'timeout %d s' % timeout_s
                busy = True                                                # QT-SLOW: no new read this pass
            if rc is None:
                continue
            running.remove(item)
            line = finish(lz, layer, rc, tmp, log, st, cards, hub, root, ' (%.0f s)' % (clock() - t1))
            lines.append(line)
            say(line)
        if running:
            sleep(0.5)
    merge_index(st.pop('_new_p', {}), root)
    _prune(st)
    prune_ledger(st, root)                                                # the layers read this pass leave the ledger
    write_state(st, state_path)
    return len(lines), lines


def status_line(st, now=None):
    now = time.time() if now is None else now
    hours = [time.strftime('%Y-%m-%dT%H', time.gmtime(now - k * 3600)) for k in range(6)]
    reads = [int((st.get('reads') or {}).get(h) or 0) for h in hours]
    stops = [int((st.get('stops') or {}).get(h) or 0) for h in hours]
    return 'quick_triage: reads an hour (newest first) %s, stops %s; %d layers failed %d+ times' % (
        reads, stops, sum(1 for n in (st.get('fails') or {}).values() if int(n) >= MAX_FAILS), MAX_FAILS)


def _board_rows():
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import board_snapshot                                   # one laptop copy of the board; the hub when it is old
    return board_snapshot.rows(statuses=('done', 'todo'), fleet='engine', lane='free')


def _hub():
    sys.path.insert(0, os.path.join(HOME, 'B4L_CommandCenter'))
    from cc import Hub
    return Hub('engine')


def main(argv, layer_code=False):
    if argv[:1] == ['status']:
        print(status_line(read_state()))
        return 0
    rows = _board_rows()
    if '--dry' in argv:
        q = todo_reads(rows, text_landed(), read_state())
        print('quick_triage: would read %d layers, first %s' % (len(q), ', '.join(lz for lz, _ in q[:5])))
        return 0
    n, _lines = run_pass(rows, hub=_hub(), par=1 if layer_code else PAR)
    print('quick_triage: %d reads this pass' % n)
    return 0


if __name__ == '__main__':
    import os as _o, sys as _s                         # CPU-OFF (S0, engine 11-20): research waits for the card
    _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
    import cpu_off
    sys.exit(main(sys.argv[1:], layer_code=cpu_off.gate('quick_triage') == cpu_off.LAYER_CODE))
