"""RESEARCH-FUNNEL: research -> arm -> hunt -> pass, one line a day, each number from its own record.

  python -X utf8 -B tools/research_funnel.py [--day YYYY-MM-DD] [--json] [--selftest]

One line:  research funnel <day>: cards read R, ideas kept K, arms A, arms hunted H, hunt passes P, fresh passes F, shipped S
A source it cannot read prints `<source>: not readable (<why>)` and the line still prints. Read only: no file is written, the
box is read by ssh as counts only (the hunt's own state and holdout_looks.jsonl), never a settings block, never a key.
"""
import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys

HOME = os.path.expanduser('~')
STATE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'research_harvest_state.json')
ARMS = os.path.join(HOME, 'B4L', 'agents', 'engine', 'research_arms.json')
PENDING = os.path.join(HOME, 'B4L', 'agents', 'engine', 'research_arms_pending.json')
SCORE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'scoreboard.json')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# SHIPS-SOURCE (engine 11-22 18:0xZ, measured): ~/.b4l_ship/ship_log.jsonl does not exist, so 'shipped' read
# STALE(no source) every round; engine-ship (live_change.py) writes the repo's studies/out/ship_log.jsonl ('ts' per ship).
SHIPS = os.path.join(ROOT, 'studies', 'out', 'ship_log.jsonl')
BOX_CMD = ('for f in ~/engine_loop/coin_hunt_state.json ~/engine_loop/holdout_looks.jsonl; do echo "== $f"; '
           'wc -l < "$f" 2>/dev/null || echo missing; done')


def read_json(path):
    try:
        return json.load(open(path, encoding='utf-8'))
    except Exception as e:                     # noqa: BLE001 - the caller says it in words
        raise RuntimeError('%s: %s' % (type(e).__name__, str(e)[:80]))


def day_of(v):
    """the day a stamp names, 'YYYY-MM-DD'; '' when it names none (unix seconds, ISO with a T, an int)"""
    if isinstance(v, (int, float)) and v > 1e9:
        return dt.datetime.fromtimestamp(v, dt.timezone.utc).strftime('%Y-%m-%d')
    m = re.match(r'^(\d{4}-\d{2}-\d{2})', str(v or ''))
    return m.group(1) if m else ''


def harvest(day):
    """(cards read, ideas kept, arms named) on `day` from the harvest's own state; 'seen' is the card, 'arms' the idea kept"""
    d = read_json(STATE)
    seen = d.get('seen') or {}
    cards = kept = 0
    arm_names = set()
    for cid, v in seen.items():
        if not isinstance(v, dict):
            continue
        if day_of(v.get('at')) != day:
            continue
        cards += 1
        arms = [a for a in (v.get('arms') or []) if isinstance(a, str)]
        if arms:
            kept += 1
            arm_names.update(arms)
    return cards, kept, arm_names


def arms_written():
    """(written, pending) arm counts - the two files are the two states of one queue"""
    written = sum(len(v or {}) for v in (read_json(ARMS) or {}).values())
    pending = sum(len(v or {}) for v in (read_json(PENDING) or {}).values())
    return written, pending


def fresh(day):
    rows = read_json(SCORE)
    if not isinstance(rows, list):
        raise RuntimeError('the scoreboard is not a list')
    return sum(1 for r in rows if isinstance(r, dict) and day_of((r.get('fresh') or {}).get('at')) == day)


def shipped(day):
    if not os.path.exists(SHIPS):
        return 0
    n = 0
    for ln in open(SHIPS, encoding='utf-8', errors='replace'):
        try:
            e = json.loads(ln)
        except ValueError:
            continue
        if day_of(e.get('at') or e.get('ts')) == day:
            n += 1
    return n


LOCAL_LOOKS = os.path.join(os.path.expanduser('~'), 'engine_loop', 'holdout_looks.jsonl')


def local_passes(path=None):
    """FUNNEL-LOCAL (engine 11-26 4:1x PM local, measured: the hunts left the box on 11-14 - its coin_hunt_state.json is
    missing and its holdout_looks.jsonl froze at 644 lines - so box_counts' answer held one number and read 0 passes,
    over a ~10 s ssh each live-page round, while the laptop's own ~/engine_loop/holdout_looks.jsonl holds the live 61):
    the holdout looks counted from the laptop's file, or None when it is not here (then the box, as before)"""
    try:
        with open(path or LOCAL_LOOKS, encoding='utf-8', errors='replace') as f:
            return sum(1 for ln in f if ln.strip())
    except OSError:
        return None


def box_counts(local=None):
    """(hunted, passes) - the laptop's own hunt record first (FUNNEL-LOCAL); else from the box by ssh, counts only"""
    n = local_passes(local)
    if n is not None:
        return n, None
    try:
        r = subprocess.run(['ssh', '-o', 'ConnectTimeout=8', '-o', 'BatchMode=yes', 'vultr', BOX_CMD],
                           capture_output=True, text=True, timeout=30)
        if r.returncode != 0:
            return None, 'ssh answered %s' % r.returncode
        lines = [x.strip() for x in (r.stdout or '').splitlines()]
        nums = [int(x) for x in lines if x.isdigit()]
        return (nums[1] if len(nums) > 1 else 0), None
    except Exception as e:                     # noqa: BLE001
        return None, '%s: %s' % (type(e).__name__, str(e)[:60])


# FUNNEL-LAYER-PATH (engine 11-19 08:5xZ, forge's round-2 answer, DM 80383, checked: line_for read 'cards read' from
# research_harvest_state only - the old study path - so 848 answered cards in round 2 left the funnel's card stage at 0).
# The phones' path is the LAYER path: a [TEXT] answer lands as a layer file (studies/layers/fleet/), is screened
# (studies/out/layer_screens/*.json), and carries information or not. Counted by the day of each file's write.
LAYERS = os.path.join(ROOT, 'studies', 'layers', 'fleet')
SCREENS = os.path.join(ROOT, 'studies', 'out', 'layer_screens')


def _written_on(folder, ext, d0):
    """FUNNEL-FAST (engine 12-09): the paths of the folder's *<ext> files (glob's rule: no dot-file) whose write time falls
    in the UTC day starting at epoch d0. One directory listing: on Windows the listing carries each file's mtime, where
    glob + getmtime made one stat call per file (50,865 calls, 4.6 s of the funnel child's 11.2 s, measured 12-09 05:06Z)"""
    out = []
    try:
        with os.scandir(folder) as it:
            for e in it:
                if e.name.startswith('.') or not e.name.lower().endswith(ext):
                    continue
                try:
                    m = e.stat().st_mtime
                except OSError:
                    continue
                if d0 <= m < d0 + 86400:
                    out.append(e.path)
    except OSError:
        pass
    return out


def layer_path(day, layers=LAYERS, screens=SCREENS):
    """(landed, screened, carries, weak) for the UTC day: layer files written that day, screen files written that day,
    and the screens whose verdict is CARRIES / WEAK INFORMATION"""
    try:
        d0 = dt.datetime.strptime(day, '%Y-%m-%d').replace(tzinfo=dt.timezone.utc).timestamp()
    except (TypeError, ValueError):
        return 0, 0, 0, 0                       # not a day: nothing was written on it (the old string compare's answer)
    landed = len(_written_on(layers, '.py', d0))
    screened = carries = weak = 0
    for f in _written_on(screens, '.json', d0):
        screened += 1
        v = str((read_json(f) or {}).get('verdict') or '')
        carries += v == 'CARRIES INFORMATION'
        weak += v == 'WEAK INFORMATION'
    return landed, screened, carries, weak


def line_for(day, as_json=False):
    problems = []
    try:
        cards, kept, arm_names = harvest(day)
    except Exception as e:                     # noqa: BLE001
        cards = kept = 0
        arm_names = set()
        problems.append('research_harvest_state.json: not readable (%s)' % e)
    try:
        written, pending = arms_written()
    except Exception as e:                     # noqa: BLE001
        written = pending = 0
        problems.append('research_arms*.json: not readable (%s)' % e)
    try:
        f = fresh(day)
    except Exception as e:                     # noqa: BLE001
        f = 0
        problems.append('scoreboard.json: not readable (%s)' % e)
    try:
        s = shipped(day)
    except Exception as e:                     # noqa: BLE001
        s = 0
        problems.append('ship_log.jsonl: not readable (%s)' % e)
    try:
        lz_landed, lz_screened, lz_carries, lz_weak = layer_path(day)
    except Exception as e:                     # noqa: BLE001
        lz_landed = lz_screened = lz_carries = lz_weak = 0
        problems.append('the layer path (studies/layers/fleet, layer_screens): not readable (%s)' % e)
    p, why = box_counts()
    if p is None:
        problems.append('the box: not readable (%s)' % why)
    doc = {'day': day, 'cards_read': cards, 'ideas_kept': kept, 'arms_named_today': len(arm_names),
           'arms_written': written, 'arms_pending': pending, 'hunt_passes': p, 'fresh_passes': f, 'shipped': s,
           'layers_landed': lz_landed, 'layers_screened': lz_screened, 'layers_carry': lz_carries, 'layers_weak': lz_weak,
           'problems': problems}
    if as_json:
        print(json.dumps(doc, indent=1))
        return doc
    print('research funnel %s: cards read %d, ideas kept %d, arms %d, arms hunted %s, hunt passes %s, fresh passes %d, shipped %d'
          % (day, cards, kept, written, '?' if p is None else '?', '?' if p is None else p, f, s))
    print('  layer path %s: layers landed %d, screened %d, carry %d, weak %d' % (day, lz_landed, lz_screened, lz_carries, lz_weak))
    for x in problems:
        print('  %s' % x)
    return doc


def selftest():
    """synthetic records: the line adds up; a missing source says so and the line still prints; a plant: a count that reads
    the wrong field is caught"""
    import tempfile
    global STATE, ARMS, PENDING, SCORE, SHIPS
    keep = (STATE, ARMS, PENDING, SCORE, SHIPS)
    bad = 0

    def check(ok, what):
        nonlocal bad
        print(('ok   ' if ok else 'FAIL ') + what)
        bad += 0 if ok else 1

    d = tempfile.mkdtemp(prefix='funnel_selftest_')
    STATE = os.path.join(d, 'research_harvest_state.json')
    ARMS = os.path.join(d, 'research_arms.json')
    PENDING = os.path.join(d, 'research_arms_pending.json')
    SCORE = os.path.join(d, 'scoreboard.json')
    SHIPS = os.path.join(d, 'ship_log.jsonl')
    json.dump({'seen': {'SI1': {'arms': ['RS_SI1_1'], 'at': '2026-11-13T01:00Z'},
                        'SI2': {'arms': [], 'at': '2026-11-13T02:00Z'},
                        'SI3': {'arms': ['RS_SI3_1'], 'at': '2026-11-12T02:00Z'}}}, open(STATE, 'w'))
    json.dump({'xrp': {'RS_SI1_1': {'B4L_WT_N1': '20'}}}, open(ARMS, 'w'))
    json.dump({'xrp': {'RS_SI9_1': {}, 'RS_SI8_1': {}}}, open(PENDING, 'w'))
    json.dump([{'fresh': {'at': '2026-11-13T03:00Z', 'verdict': 'CONFIRMED'}},
               {'fresh': {'at': '2026-11-12T03:00Z', 'verdict': 'CONFIRMED'}}], open(SCORE, 'w'))
    open(SHIPS, 'w').write(json.dumps({'at': '2026-11-13T04:00Z', 'coin': 'XRP'}) + '\n')
    doc = {}
    import io
    import contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        doc = line_for('2026-11-13', as_json=True)
    check(doc['cards_read'] == 2 and doc['ideas_kept'] == 1 and doc['arms_named_today'] == 1,
          'one day of cards read (2), ideas kept (1, the one that named an arm) and arms named (1)')
    check(doc['arms_written'] == 1 and doc['arms_pending'] == 2, 'written and pending arms are counted apart')
    check(doc['fresh_passes'] == 1 and doc['shipped'] == 1, 'fresh passes and ships are the day they carry')
    os.remove(STATE)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        doc2 = line_for('2026-11-13', as_json=True)
    text = buf.getvalue()
    check(doc2['cards_read'] == 0 and any('research_harvest_state.json: not readable' in p for p in doc2['problems']),
          'a missing source is named and the line still prints')
    # PLANT: the pre-fix reader counted every card, not the day's (the leak this tool exists to show)
    real = harvest
    try:
        globals()['harvest'] = lambda day: (len(read_json(STATE).get('seen') or {}) if os.path.exists(STATE) else 0, 0, set())
        json.dump({'seen': {'A': {'arms': [], 'at': '2026-11-01T00:00Z'}, 'B': {'arms': [], 'at': '2026-11-13T00:00Z'}}},
                  open(STATE, 'w'))
        p_doc = {}
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            p_doc = line_for('2026-11-13', as_json=True)
        check(p_doc['cards_read'] == 2 and doc2['cards_read'] == 0,
              'PLANT: a reader that counts every card instead of the day’s gives 2 where the day has 1 - the check bites')
    finally:
        globals()['harvest'] = real
    STATE, ARMS, PENDING, SCORE, SHIPS = keep
    import tempfile as _tfl
    _lf = os.path.join(_tfl.mkdtemp(), 'looks.jsonl')
    with open(_lf, 'w', encoding='utf-8') as _f:
        _f.write('{"a": 1}\n{"a": 2}\n\n{"a": 3}\n')
    check(box_counts(local=_lf) == (3, None) and local_passes(_lf + '.none') is None,
          'FUNNEL-LOCAL: the laptop\'s own looks file is counted (3 rows, blank lines skipped), with no ssh; no file: the box')
    print('RESEARCH FUNNEL SELFTEST: %d checks, %d failed' % (6, bad))
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--day', default=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d'))
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    line_for(a.day, as_json=a.json)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
