#!/usr/bin/env python3
"""proving_day.py - the proving phase's own meter (engine, 2026-11-03).

The admin, 11-03 18:0xZ: "first prove you can manage it in healty way with less runners then grow only after you prove
it". master_builds/LEADER_GOAL.md 'NOW: the proving phase' names four gates for a full UTC day on runners 0, 1, 2; this
tool measures them, so the verdict is read, never claimed:

  G1 ALIVE   each hour, the seats that made a call / the seats the runner's cards could use (min(seats, the cards its room
             holds open; `held` is inside `open`, so it is never added));
             the hour passes at 90 % or more
  G2 KEY DAY no OpenCode account's free models (one day budget a key) are capped before 23:00Z (a seat's end says "cooling until" two hours or more
             ahead, or to 00:00Z: the kit's start probe and silent-429 probe write that)
  G3 PASS    PASS / closed cards since the day began, 50 % or more (and what landed: 'Land PJ' commits)
  G4 SPEND   every account's spend meter reads 0 (health.judge_spend on the census)
  IDLE (read only, no gate) the unparked seats (not stopped, not cooling) that had no card open in their room / the
             unparked seats. 11-11 the admin, of its old 20 % bar: "remove that rules i see it keep blocking you". The admin, 11-11: "why did G1-G4 say almost healthy while 85 % of the seats sat
             idle" - G1 counts only the seats a card could use, so a fleet with 1 card a seat reads healthy while it idles.

and the fallback rule (the admin's item 3: when to fall back to stealth / preview / unlimited models): every closed card
whose model is not its seat's roster model is FALLBACK work, counted by model with its PASS share, so the rule "beam
capped -> these models carry the day" is measured.

    python tools/proving_day.py sample            one sample of the kept runners' live tables (the orchestrator, each cycle)
    python tools/proving_day.py report [--day 2026-11-04] [--json]
    python tools/proving_day.py --selftest
"""
import datetime
import json
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
HOME = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine')
SAMPLES = os.path.join(HOME, 'proving_day.jsonl')
DAYS_DIR = os.path.join(HOME, 'proving_day')
OUT = os.path.join(HOME, 'proving_day.json')
ROSTER = os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane', 'ai_fleet.json')
LEARNED = os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane', 'key_day_learned.json')
ALIVE_MIN, PASS_MIN, CAP_HOUR = 0.9, 0.5, 23
KEEP_DAYS = 14
BEAM = 'opencode-go/beam-free'
# 11-11: a seat's end note carries its own clock and, for a hold on another day, that day too ('11-12 00:00Z', room_swap.hhmm);
# a note without its own clock is not dated by the sample it was read in (that is how a 23:5x hold became a 00:0x cap).
HOLD_RE = re.compile(r'(\d\d):(\d\d) RATE (\S+?): .*?cooling until (?:(\d\d)-(\d\d) )?(\d\d):(\d\d)Z')
OC_FREE_RE = re.compile(r'RATE opencode[^:]*free')                         # 11-11: any OpenCode free model (the lanes run longcat), not beam-free alone
COOL_RE = re.compile(r'cooling until (?:(\d\d)-(\d\d) )?(\d\d):(\d\d)Z')    # G5: any end note that parks a seat until a time
DAY_HOLD_S = 7200                                                          # a hold this long is the key's day; a throttle is minutes
POST_MIDNIGHT_S = 7200                                                     # G2-PACE: a day cap this soon after 00:00Z with no call on the key yet is yesterday's counter
KEY_NAME_RE = re.compile(r'^[A-Z][A-Z0-9_]{2,60}$')                          # a key's NAME (OC_KEY_A2); a value never has this shape
DAY_RE = re.compile(r'^\d{4}-\d{2}-\d{2}$')                                # a sample line's sliced day must be a real ISO date


def iso(t):
    return datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def epoch(s):
    try:
        return datetime.datetime.strptime(str(s)[:19], '%Y-%m-%dT%H:%M:%S').replace(tzinfo=datetime.timezone.utc).timestamp()
    except (TypeError, ValueError):
        return None


def _key_name(k):
    """the seat's key NAME or None (pure): only a name-shaped string is kept, so a key VALUE that ever reached the table is
    never written to the samples file (the names-only contract)"""
    return k if isinstance(k, str) and KEY_NAME_RE.fullmatch(k) else None


def slim(tab):
    """one runner's live table as the meter keeps it (no task text, no keys' values: names only - a seat's `key` is the key's
    NAME, e.g. OC_KEY_A2, and gate_keyday groups the day's caps by it)"""
    q = tab.get('queue') or {}
    seats = []
    for a in tab.get('agents') or []:
        calls = []
        for x in a.get('calls_45') or []:
            try:
                v = int(x)
            except (TypeError, ValueError, OverflowError):
                continue    # NaN or a huge float is not a call count: skip it, never crash
            if 0 < v < 10 ** 10:
                calls.append(v)     # a call's time is an epoch second; 1e18 passes int() but is not a time
        seats.append({'agent': a.get('agent'), 'model': a.get('model'), 'key': _key_name(a.get('key')), 'state': a.get('state'),
                      'last_call': a.get('last_call'), 'calls': sorted(set(calls)),
                      'swaps': int((a.get('column') or {}).get('swaps') or 0), 'last_end': (a.get('last_end') or '')[:160],
                      'passed': int(a.get('passed') or 0)})
    return {'run': tab.get('run'), 'state': tab.get('state'), 'account': tab.get('account'), 'at': tab.get('at'),
            'open': int(q.get('open') or 0), 'held': int(q.get('held') or 0), 'seats': seats}


def _rollout_days(days_dir=None, keep_days=KEEP_DAYS, now=None):
    """delete per-day files older than keep_days (measured from now)"""
    d = days_dir or DAYS_DIR
    if not os.path.isdir(d):
        return
    now_t = time.time() if now is None else now
    cutoff_ts = now_t - keep_days * 86400
    if cutoff_ts < 0:
        return                                        # nothing is older than keep_days before the epoch
    cutoff_day = time.strftime('%Y-%m-%d', time.gmtime(cutoff_ts))
    try:
        for fname in os.listdir(d):
            if fname.endswith('.jsonl') and len(fname) == 16:
                if fname[:10] < cutoff_day:
                    try:
                        os.remove(os.path.join(d, fname))
                    except OSError:
                        pass
    except OSError:
        pass


def _sync_days_from_samples(samples_path=None, days_dir=None):
    """read the old samples file once to populate proving_day/<day>.jsonl for days before the switch"""
    sp = samples_path or SAMPLES
    dd = days_dir or DAYS_DIR
    if not os.path.isfile(sp):
        return
    os.makedirs(dd, exist_ok=True)
    open_files = {}
    try:
        with open(sp, 'r', encoding='utf-8') as f:
            for ln in f:
                if ln.startswith('{"at":"'):
                    day = ln[7:17]
                    if not DAY_RE.match(day):
                        continue                      # a garbled timestamp must not create a wrongly named day file
                    try:
                        datetime.date(int(day[:4]), int(day[5:7]), int(day[8:10]))
                    except ValueError:
                        continue                      # an impossible date (2026-99-99) must not create a day file
                    df = open_files.get(day)
                    if df is None:
                        df = open(os.path.join(dd, '%s.jsonl' % day), 'a', encoding='utf-8', newline='\n')
                        open_files[day] = df
                    df.write(ln)
    except (OSError, UnicodeDecodeError):
        pass                                            # a truncated multibyte line is bad data, not a reason to crash the migration
    finally:
        for df in open_files.values():
            try:
                df.close()
            except OSError:
                pass


def sample(now=None):
    import fleet_seats as FS
    tabs = FS.read_tables()
    t = time.time() if now is None else now
    row = {'at': iso(t), 'runners': {r: slim(t) for r, t in tabs.items() if t and t.get('state') == 'running'}}
    payload = json.dumps(row, separators=(',', ':')) + '\n'
    with open(SAMPLES, 'a', encoding='utf-8', newline='\n') as f:
        f.write(payload)
    # per-day file in proving_day/<day>.jsonl
    day = row['at'][:10]
    days_dir = os.path.join(os.path.dirname(os.path.abspath(SAMPLES)), 'proving_day') if SAMPLES != os.path.join(HOME, 'proving_day.jsonl') else DAYS_DIR
    # Only write to per-day file if days_dir exists or we are using real HOME proving_day
    if os.path.isdir(days_dir) or SAMPLES == os.path.join(HOME, 'proving_day.jsonl'):
        try:
            os.makedirs(days_dir, exist_ok=True)
            with open(os.path.join(days_dir, '%s.jsonl' % day), 'a', encoding='utf-8', newline='\n') as df:
                df.write(payload)
            _rollout_days(days_dir, now=t)
        except OSError:
            pass
    return row


def _load_full(day, path=None):
    p = path or SAMPLES
    out = []
    try:
        for ln in open(p, encoding='utf-8'):
            if ln.startswith('{"at":"%s' % day):
                try:
                    out.append(json.loads(ln))
                except ValueError:
                    pass
    except OSError:
        pass
    return out


def _load_indexed(day, path=None):
    p = path or SAMPLES
    idx_p = p + '.idx.json'
    try:
        size = os.path.getsize(p)
    except OSError:
        return None                                   # no size, no index: the caller falls back to the full read, never a wrong empty day
    span = None
    try:
        with open(idx_p, 'r', encoding='utf-8') as f:
            meta = json.load(f)
            if meta.get('size') == size:
                days = meta.get('days') or {}
                if day in days:
                    span = days[day]
                else:
                    return []
    except Exception:
        span = None
    if span is None:
        return None
    out = []
    try:
        with open(p, 'rb') as f:
            f.seek(span[0])
            chunk = f.read(span[1] - span[0])
            for raw_line in chunk.splitlines():
                if raw_line.startswith(b'{"at":"' + day.encode('ascii')):
                    try:
                        out.append(json.loads(raw_line.decode('utf-8')))
                    except ValueError:
                        pass
    except Exception:
        return None
    return out


def load(day):
    if not day:                                       # an empty day matches nothing, never every row
        return []
    # 1. Try per-day file proving_day/<day>.jsonl if present
    days_dir = os.path.join(os.path.dirname(os.path.abspath(SAMPLES)), 'proving_day') if SAMPLES != os.path.join(HOME, 'proving_day.jsonl') else DAYS_DIR
    day_file = os.path.join(days_dir, '%s.jsonl' % day)
    if os.path.isfile(day_file):
        out = []
        try:
            for ln in open(day_file, encoding='utf-8'):
                if ln.startswith('{"at":"%s' % day):
                    try:
                        out.append(json.loads(ln))
                    except ValueError:
                        pass
            return out
        except OSError:
            pass

    # 2. Try byte-offset index on SAMPLES
    indexed = _load_indexed(day)
    if indexed is not None:
        return indexed

    # 3. Fallback to full sequential read: never a wrong number
    return _load_full(day)


def gate_alive(samples):
    """{hour: (alive, owed)} over all runners: a seat is alive in an hour when it made a call in it; owed seats per runner
    are min(its seats, the most cards it had open in that hour). G1-FIX (11-11): the room table's `open` counts every card
    not yet done and `held` is a SUBSET of it (room_runner.table: open = len(room_state's open ids), held = its claims), so
    `open + held` counted every working card twice: 11-11 hour 11 read 29/50 while r5's room held 3 cards for 3 calling
    seats (3/3), and the day's 803 owed seats were really 574 cards."""
    seen, called, owed = {}, {}, {}
    for s in samples:
        h = s['at'][11:13]
        t0 = epoch(s['at'][:13] + ':00:00')
        for r, tab in (s.get('runners') or {}).items():
            names = {x['agent'] for x in tab['seats']}
            seen.setdefault((h, r), set()).update(names)
            owed[(h, r)] = max(owed.get((h, r), 0), min(len(names), tab['open']))   # `open` already includes `held` (G1-FIX 11-11)
            for x in tab['seats']:
                lc = epoch(x.get('last_call'))
                if any(t0 <= c < t0 + 3600 for c in x.get('calls') or []) or (lc and t0 <= lc < t0 + 3600):
                    called.setdefault((h, r), set()).add(x['agent'])
    out = {}
    for (h, r), names in seen.items():
        a, o = out.get(h, (0, 0))
        out[h] = (a + min(len(called.get((h, r), ())), owed[(h, r)]), o + owed[(h, r)])
    return dict(sorted(out.items()))


def cooled_until(note, t):
    """when the seat's cooling ends (epoch), or None when its end note carries no cooling. G5 reads a seat as PARKED while
    it cools: a capped model may not take a call, so its seat is not idle for lack of a card."""
    m = COOL_RE.search(str(note or ''))
    if not m or t is None:
        return None
    mo, dd, hh, mm = m.group(1), m.group(2), m.group(3), m.group(4)
    base = datetime.datetime.fromtimestamp(t, datetime.timezone.utc)
    if mo:                                               # a dated hold ('11-12 00:00Z'): the next year once that day has passed
        try:
            year = base.year + (1 if (int(mo), int(dd)) < (base.month, base.day) else 0)
            v = epoch('%04d-%s-%sT%s:%s:00' % (year, mo, dd, hh, mm))
        except ValueError:
            return None
        if v is not None and v < t - 60:                 # a dated hold on TODAY with an earlier time is tonight's hold
            v += 86400
        return v
    v = epoch(base.strftime('%Y-%m-%d') + 'T' + hh + ':' + mm + ':00')
    if v is not None and v < t - 60:                      # a hold on the next day ('23:5x' read at 00:0x)
        v += 86400
    return v


def gate_idle(samples):
    """{hour: (idle, live)}: UNPARKED seats (not stopped, not cooling) that had no card open in their room, over unparked
    seats. G5 is the meter the admin's 11-11 question asked for: G1-G4 read nearly healthy while 85 % of the seats sat idle,
    because G1 only counts the seats a card could use and says nothing about the seats no card was headed for."""
    out = {}
    for s in samples:
        h, t = s['at'][11:13], epoch(s['at'])
        idle = live = 0
        for r, tab in (s.get('runners') or {}).items():
            n = 0
            for x in tab['seats']:
                if x.get('state') == 'stopped':
                    continue
                u = cooled_until(x.get('last_end'), t)
                if u is None or u <= t:
                    n += 1
            live += n
            idle += max(0, n - int(tab.get('open') or 0))     # a card waits in ITS room: it feeds no seat of another room
        a, b = out.get(h, (0, 0))
        out[h] = (a + idle, b + live)
    return dict(sorted(out.items()))


def cap_hold(note, at):
    """(ended, until) for an end note whose hold is the key's day (2 h or more, or the provider's own reset), else None.
    `at` is the sample's time: the note is dated by its OWN clock, so a hold written at 23:5x and read at 00:05 is yesterday's."""
    m = HOLD_RE.search(str(note or ''))
    t = epoch(at)
    if not m or t is None:
        return None
    ended = epoch(at[:10] + 'T%s:%s:00' % (m.group(1), m.group(2)))
    if ended is None:
        return None
    if ended > t:
        ended -= 86400                                   # the note is from before midnight
    if ended < epoch(at[:10] + 'T00:00:00'):
        return None                                      # a note of an earlier day is not today's cap
    hh, mm = int(m.group(6)), int(m.group(7))
    day = datetime.date(*time.gmtime(ended)[:3])
    if m.group(4):                                       # the note prints the hold's date: '11-12 00:00Z'
        try:
            day = datetime.date(day.year, int(m.group(4)), int(m.group(5)))
        except ValueError:
            day = datetime.date(*time.gmtime(ended)[:3])   # this year has no such day (e.g. Feb 29 in a non-leap year): keep the note's own day
        else:
            if day < datetime.date(*time.gmtime(ended)[:3]):
                try:
                    day = day.replace(year=day.year + 1)     # a hold that ends next year
                except ValueError:
                    return None                            # next year has no such day either (Feb 29 -> non-leap): no valid deadline
    until = epoch(day.strftime('%Y-%m-%d') + 'T%02d:%02d:00' % (hh, mm)) if day else None
    if until is not None and until < ended:
        until += 86400           # hold's time already passed today: it is tonight's (or the dated hold's next occurrence)
    reset = (hh, mm) == (0, 0) or (hh == 23 and mm >= 55)     # the provider's own reset: the day's cap at any hour
    if until is None or not (reset or until - ended >= DAY_HOLD_S):
        return None
    return ended, until


def oc_key(account, key):
    """the OpenCode key an end note belongs to: OC_KEY_A<n> for account A<n> (the note names the model, and a swapped seat
    carries its new key, so the account's OpenCode key is the one the free day belongs to), else the seat's own key"""
    a = str(account or '')
    return 'OC_KEY_' + a if re.match(r'^A\d+$', a) else key


def gate_keyday(samples):
    """{KEY: the first HH:MMZ its free models were held for the day AND the key made no call after it}, {}. A cap ends the
    key's day, so a hold the key answered after is a throttle the kit named a cap, never the key's day. The cap's name is
    the KEY, not the runner's account: 11-11 the report said 'A1 capped 00:04Z' while A1 carried OC_KEY_A1, ORCA_KEY_A3,
    GEMINI_KEY_A1, NOUS_KEY_A1 and VERCEL_AI_GATEWAY_KEY, and OC_KEY_A1 answered 1,650 calls after its 00:02Z hold."""
    holds, calls = {}, {}
    for s in samples:
        for r, tab in (s.get('runners') or {}).items():
            for x in tab['seats']:
                k = x.get('key') or oc_key(tab.get('account'), 'r' + r)   # a seat with no key: its account's OC key
                for c in x.get('calls') or []:
                    calls.setdefault(k, set()).add(int(c))
                lc = epoch(x.get('last_call'))
                if lc is not None:
                    calls.setdefault(k, set()).add(int(lc))
                e = x.get('last_end') or ''
                if not ('beam-free' in e or OC_FREE_RE.search(e)):
                    continue
                h = cap_hold(e, s['at'])
                if h:
                    holds.setdefault(oc_key(tab.get('account'), k), []).append(h)
    out = {}
    for k, ends in holds.items():
        key_calls = calls.get(k) or set()
        last = max(key_calls or [-1])
        real = []
        for e, until in ends:
            if e <= last:
                continue                              # a cap ends the key's day: nothing on it called after
            midnight = int(e) - int(e) % 86400
            if (int(until) - int(e) >= 20 * 3600 and int(until) % 86400 == 0
                    and e - midnight < POST_MIDNIGHT_S and not any(midnight <= c <= e for c in key_calls)):
                continue                              # G2-PACE: yesterday's counter read again after the reset (11-12: A2 "capped 00:00Z", a next-midnight hold, 0 calls today)
            real.append(e)
        if real:
            out[k] = time.strftime('%H:%MZ', time.gmtime(min(real)))
    return dict(sorted(out.items()))


def roster_models():
    """{(runner, slot): roster model}: a seat id is engine_<word><runner><slot>"""
    try:
        r = json.load(open(ROSTER, encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    out = {}
    for run, seats in (r.get('runners') or {}).items():
        if not isinstance(seats, list):
            continue
        for s in seats:
            if not isinstance(s, dict):
                continue
            slot = s.get('slot')
            if not slot:                                              # no slot stored (None or ''): parse it from the seat id (engine_<word><runner><slot>)
                seat = str(s.get('seat') or '')
                m = SEAT_RE.match(seat)
                if m:
                    slot = m.group(3)                                  # group(3) is the slot; group(2) is the runner
                else:
                    m = re.search(r'(\d+)$', seat)
                    slot = m.group(1) if m else 0
            try:
                slot_n = int(slot or 0)
            except (TypeError, ValueError):
                continue                                              # a stored slot that is not a number: skip that seat, never crash the roster
            out[(str(run), slot_n)] = s.get('model')
    return out


SEAT_RE = re.compile(r'^engine_([a-z]+?)(\d)(\d+)$')


def closed_rows(day, runners=('0', '1', '2')):
    import fleet_queue as F
    _q, done, _a, _b = F.read_all(list(runners))
    rows = []
    for r in runners:
        d = done.get(r) or {}
        for x in (d.get('tasks') or []) + (d.get('older') or []):
            if day and str(x.get('at') or '').startswith(day):
                rows.append(dict(x, runner=r))
    return rows


def fallback_table(rows, roster):
    """{model: [closed, passed, fallback_closed, fallback_passed]}"""
    out = {}
    for x in rows:
        m = SEAT_RE.match(str(x.get('agent') or ''))
        home = roster.get((m.group(2), int(m.group(3)))) if m else None
        k = out.setdefault(x.get('model') or '?', [0, 0, 0, 0])
        ok = x.get('verdict') == 'PASS'
        k[0] += 1
        k[1] += ok
        if home is not None and x.get('model') is not None and x['model'] != home:
            k[2] += 1
            k[3] += ok
    return dict(sorted(out.items(), key=lambda kv: -kv[1][0]))


def spend():
    import health
    try:
        cen = json.load(open(os.path.join(HOME, 'router_home', 'census', 'census.json'), encoding='utf-8'))
        return health.judge_spend(cen.get('keys'))
    except (OSError, ValueError) as e:
        return ('AMBER', 'the census could not be read: %s' % str(e)[:80])


def landed(day):
    day = str(day)[:10]                                  # a date object or a full ISO timestamp: the day is its first 10 chars
    r = subprocess.run(['git', '-C', ROOT, 'log', '--since', day + 'T00:00:00Z', '--until', day + 'T23:59:59Z', '--format=%s'],
                       capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=60)
    if r.returncode:
        return None                                      # git could not read (no repo here): unknown, never 0 cards
    def is_land(ln):
        w = ln.split()
        return bool(w) and w[0] in ('Land', 'Landed')
    return len(set(re.findall(r'\bPJ\d{4}\b', ' '.join(ln for ln in (r.stdout or '').splitlines() if is_land(ln)))))


def measured_resets(path=None):
    """{KEY: 'HH:MMZ'}: the reset hour a runner measured with one probe after a day hold (key_day_learned reset_utc), {}
    when there is none. The G2 line names it, so a cap reads with its measured reset instead of a guessed midnight."""
    try:
        d = json.load(open(path or LEARNED, encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    if not isinstance(d, dict):
        return {}
    return {k: v['reset_utc'] for k, v in (d.get('keys') or {}).items()
            if isinstance(v, dict) and v.get('reset_utc')}


def report(day, as_json=False):
    samples = load(day)
    alive = gate_alive(samples)
    keyday = gate_keyday(samples)
    idle = gate_idle(samples)
    rows = closed_rows(day)
    fb = fallback_table(rows, roster_models())
    closed = len(rows)
    passed = sum(1 for x in rows if x.get('verdict') == 'PASS')
    sp = spend()
    bad_hours = [h for h, (a, o) in alive.items() if o and a / o < ALIVE_MIN]
    early = {k: v for k, v in keyday.items() if str(v)[:2].isdigit() and int(v[:2]) < CAP_HOUR}
    resets = measured_resets()
    g = {'G1 alive': 'PASS' if alive and not bad_hours else ('FAIL hours %s' % ', '.join(bad_hours) if bad_hours else 'no samples'),
         'G2 key day': ('no samples' if not samples else 'PASS' if not early else 'FAIL %s' % ', '.join('%s capped %s' % kv for kv in sorted(early.items()))),
         'G3 pass': ('PASS' if closed and passed / closed >= PASS_MIN else 'FAIL') + ' %d of %d (%d %%)' % (passed, closed, 100 * passed / closed if closed else 0),
         'G4 spend': ('PASS ' if sp[0] == 'GREEN' else 'FAIL ') + sp[1]}
    if resets and g['G2 key day'].startswith('FAIL'):
        g['G2 key day'] += ' (measured reset: %s)' % ', '.join('%s %s' % kv for kv in sorted(resets.items()))
    # 11-11 the admin: "remove that rules i see it keep blocking you" (of the 20 % idle bar): idle is read, never a gate
    last_idle = max(idle) if idle else None
    res = {'day': day, 'at': iso(time.time()), 'samples': len(samples), 'gates': g, 'healthy': all(v.startswith('PASS') for v in g.values()),
           'idle_read': ('%d %% of unparked seats had no card at %sh' % (100 * idle[last_idle][0] / idle[last_idle][1], last_idle)
                         if last_idle is not None and idle[last_idle][1] else 'no samples'),
           'alive_by_hour': {h: {'alive': a, 'owed': o} for h, (a, o) in alive.items()}, 'beam_capped_at': keyday,
           'measured_resets': resets,
           'idle_by_hour': {h: {'idle': i, 'live': l, 'share': round(i / l, 3) if l else None} for h, (i, l) in idle.items()},
           'landed_cards': landed(day), 'by_model': {m: dict(zip(('closed', 'passed', 'fallback_closed', 'fallback_passed'), v)) for m, v in fb.items()}}
    json.dump(res, open(OUT, 'w', encoding='utf-8'), indent=1)
    if as_json:
        print(json.dumps(res, indent=1))
        return res
    print('PROVING DAY %s: %s (%d samples)' % (day, 'HEALTHY' if res['healthy'] else 'not healthy yet', len(samples)))
    for k, v in g.items():
        print('  %-11s %s' % (k, v))
    print('  alive by hour: ' + ' '.join('%sh %d/%d' % (h, a, o) for h, (a, o) in alive.items()))
    print('  idle share by hour: ' + ' '.join('%sh %d%%' % (h, round(100 * i / l) if l else 0) for h, (i, l) in idle.items()))
    print('  beam-free capped: %s' % (', '.join('%s %s' % kv for kv in sorted(keyday.items())) or 'not yet'))
    print('  landed today: %s' % ('unknown (git could not read)' if res['landed_cards'] is None else '%d cards' % res['landed_cards']))
    print('  by model (closed, PASS, of them as a FALLBACK: closed, PASS):')
    for m, v in fb.items():
        print('    %-42s %4d %4d   fallback %4d %4d' % (m[:42], v[0], v[1], v[2], v[3]))
    print('PROVING %s %s: %s' % (day, 'HEALTHY' if res['healthy'] else 'not yet', '; '.join('%s %s' % (k.split()[0], v[:40]) for k, v in g.items())))
    return res


def selftest():
    n = [0, 0]

    def t(ok, what):
        n[0] += 1
        n[1] += bool(ok)
        print('%s %s' % ('ok  ' if ok else 'FAIL', what))
    t0 = epoch('2026-11-04T05:00:00')
    seat = lambda a, calls=(), end='', lc=None, key='OC_KEY_A1': {'agent': a, 'model': BEAM, 'key': key, 'state': 'working', 'last_call': lc,
                                                                 'calls': list(calls), 'swaps': 0, 'last_end': end, 'passed': 0}
    s1 = {'at': '2026-11-04T05:10:00Z', 'runners': {'0': {'account': 'A1', 'open': 5, 'held': 1, 'seats': [
        seat('engine_beamgo01', [t0 + 60]), seat('engine_beamgo02'), seat('engine_dsgo03', lc='2026-11-04T05:30:00Z')]}}}
    a = gate_alive([s1])
    t(a == {'05': (2, 3)}, 'G1: two of three owed seats called in the hour (one by calls_45, one by last_call) %s' % a)
    s2 = {'at': '2026-11-04T05:10:00Z', 'runners': {'0': {'account': 'A1', 'open': 1, 'held': 1, 'seats': [seat('engine_beamgo01'), seat('engine_beamgo02')]}}}
    t(gate_alive([s2]) == {'05': (0, 1)}, 'G1: owed is capped by the cards the runner had (1 card, 2 seats)')
    s3 = {'at': '2026-11-04T05:10:00Z', 'runners': {'0': {'account': 'A1', 'open': 3, 'held': 3, 'seats': [
        seat('engine_beamgo%02d' % i) for i in range(10)]}}}
    t(gate_alive([s3]) == {'05': (0, 3)}, 'G1-FIX 11-11: a room whose 3 cards are all held owes 3 of its 10 seats, not 6 (held is inside open)')
    parked = lambda a, st, end='': dict(seat(a), state=st, last_end=end)                       # noqa: E731
    s4 = {'at': '2026-11-04T05:10:00Z', 'runners': {'0': {'account': 'A1', 'open': 1, 'held': 1, 'seats': [
        parked('engine_beamgo01', 'waiting'), parked('engine_beamgo02', 'working'),
        parked('engine_beamgo03', 'stopped'), parked('engine_beamgo04', 'waiting', '05:00 RATE x: cooling until 06:00Z')]}}}
    t(gate_idle([s4]) == {'05': (1, 2)}, 'G5 11-11: one card, two unparked seats -> one idle; a stopped and a cooling seat are parked %s' % gate_idle([s4]))
    cap = seat('engine_beamgo01', end='17:02 RATE opencode-go/beam-free: capped before the start, cooling until 23:59Z')
    thr = seat('engine_beamgo02', end='17:02 RATE opencode-go/beam-free: its error: provider.free-limit (429), cooling until 17:05Z')
    k = gate_keyday([{'at': '2026-11-04T17:02:00Z', 'runners': {'0': {'account': 'A1', 'open': 1, 'held': 0, 'seats': [thr]},
                                                                  '1': {'account': 'A2', 'open': 1, 'held': 0, 'seats': [cap]}}}])
    t(k == {'OC_KEY_A2': '17:02Z'}, 'G2: a hold to 23:59Z is the key day, a 3-minute throttle is not, and the cap is named by its key %s' % k)
    mid = seat('x', end='22:30 RATE opencode-go/beam-free: silent 429 on a probe, cooling until 00:00Z', key='OC_KEY_A3')
    k2 = gate_keyday([{'at': '2026-11-04T22:30:00Z', 'runners': {'2': {'account': 'A3', 'open': 1, 'held': 0, 'seats': [mid]}}}])
    t(k2 == {'OC_KEY_A3': '22:30Z'}, 'G2: a hold to the 00:00Z reset is the day\'s cap even 90 minutes before it %s' % k2)
    nxt = seat('x', end='22:30 RATE opencode-go/beam-free: silent 429 on a probe, cooling until 11-06 00:00Z', key='OC_KEY_A3')
    k2b = gate_keyday([{'at': '2026-11-05T22:30:00Z', 'runners': {'2': {'account': 'A3', 'open': 1, 'held': 0, 'seats': [nxt]}}}])
    t(k2b == {'OC_KEY_A3': '22:30Z'}, 'G2: a hold printed with the next day ("11-06 00:00Z") is that midnight, not 0 minutes %s' % k2b)
    old = seat('engine_beamgo01', end='23:43 RATE opencode-go/beam-free: capped before the start, cooling until 23:59Z')
    k3 = gate_keyday([{'at': '2026-11-04T00:05:00Z', 'runners': {'0': {'account': 'A1', 'open': 1, 'held': 0, 'seats': [old]}}}])
    t(k3 == {}, 'G2: yesterday\'s 23:43Z hold read at 00:05Z is not today\'s cap %s' % k3)
    late = seat('engine_beamgo01', end='16:40 RATE opencode-go/beam-free: capped before the start, cooling until 23:59Z')
    k4 = gate_keyday([{'at': '2026-11-04T17:10:00Z', 'runners': {'0': {'account': 'A1', 'open': 1, 'held': 0, 'seats': [late]}}}])
    t(k4 == {'OC_KEY_A1': '16:40Z'}, 'G2: the cap is dated by the note, not the sample %s' % k4)
    # 11-11: the 00:0xZ holds the report read as caps, while the key answered thousands of calls after them. A cap ends the
    # key's day; a hold the key answered after is a throttle the kit named a cap.
    answered = seat('engine_beamgo01', calls=[epoch('2026-11-11T00:30:00'), epoch('2026-11-11T06:00:00')],
                    end='00:00 RATE opencode/minimax-m3.1-flash-free: capped before the start, cooling until 11-12 00:00Z')
    later = seat('engine_beamgo02', end='03:06 RATE opencode/minimax-m3.1-flash-free: capped before the start, cooling until 11-12 00:00Z',
                 key='OC_KEY_A2')
    k5 = gate_keyday([{'at': '2026-11-11T00:06:00Z', 'runners': {'0': {'account': 'A1', 'open': 1, 'held': 0, 'seats': [answered]}}},
                      {'at': '2026-11-11T03:16:00Z', 'runners': {'1': {'account': 'A2', 'open': 1, 'held': 0, 'seats': [later]}}}])
    t(k5 == {'OC_KEY_A2': '03:06Z'}, 'G2: a hold the key answered after is not its cap; the hold it never answered after is %s' % k5)
    # G2-PACE (11-12): a day-cap hold in the first 2 h after 00:00Z with NO call on the key that day is yesterday's counter
    # read again, not today's cap (today: OC_KEY_A2 "capped 00:00Z" with 0 calls that day, while it answered 2,599 on 11-11);
    # one call on the key before the hold keeps it a real cap.
    stale = seat('engine_mimo01', calls=[epoch('2026-11-11T23:50:00')], key='OC_KEY_A2',
                 end='00:27 RATE opencode/mimo-v2.6-flash-free: capped before the start, cooling until 11-13 00:00Z')
    loud = seat('engine_mimo01', calls=[epoch('2026-11-12T00:10:00')], key='OC_KEY_A2',
                end='00:27 RATE opencode/mimo-v2.6-flash-free: capped before the start, cooling until 11-13 00:00Z')
    ks = gate_keyday([{'at': '2026-11-12T00:30:00Z', 'runners': {'1': {'account': 'A2', 'open': 1, 'held': 0, 'seats': [stale]}}}])
    kl = gate_keyday([{'at': '2026-11-12T00:30:00Z', 'runners': {'1': {'account': 'A2', 'open': 1, 'held': 0, 'seats': [loud]}}}])
    t(ks == {} and kl == {'OC_KEY_A2': '00:27Z'},
      'G2-PACE: a 00:27Z day hold with no call on the key that day is the stale post-midnight read; one call before it keeps it %s %s'
      % (ks, kl))
    # RESET-PROBE (11-12): the reset hour a runner measured is read from key_day_learned and named by G2, never guessed
    import tempfile
    _lp = os.path.join(tempfile.mkdtemp(prefix='resets_'), 'key_day_learned.json')
    json.dump({'keys': {'OC_KEY_A2': {'day': 2599, 'reset_utc': '16:05Z'}}}, open(_lp, 'w', encoding='utf-8'))
    t(measured_resets(_lp) == {'OC_KEY_A2': '16:05Z'} and measured_resets(_lp + '.none') == {},
      'G2-PACE: the measured reset hour (key_day_learned reset_utc) is read for the G2 line; a missing file is empty')
    rows = [{'agent': 'engine_beamgo01', 'model': 'reflection/beam-free', 'verdict': 'PASS'},
            {'agent': 'engine_beamgo01', 'model': BEAM, 'verdict': 'FAIL'},
            {'agent': 'engine_beamgo01', 'model': BEAM, 'verdict': 'PASS'}]
    fb = fallback_table(rows, {('0', 1): BEAM})
    t(fb == {BEAM: [2, 1, 0, 0], 'reflection/beam-free': [1, 1, 1, 1]}, 'fallback: work on a model that is not the seat\'s own counts as fallback %s' % fb)
    # PROVING-FAST: load reads only the requested day when per-day files exist
    import tempfile, shutil
    td = tempfile.mkdtemp(prefix='load_test_')
    try:
        sample_path = os.path.join(td, 'proving_day.jsonl')
        day_dir = os.path.join(td, 'proving_day')
        os.makedirs(day_dir, exist_ok=True)
        with open(os.path.join(day_dir, '2026-11-10.jsonl'), 'w', encoding='utf-8') as df:
            df.write('{"at":"2026-11-10T01:00:00Z","runners":{}}\n')
        with open(sample_path, 'w', encoding='utf-8') as sf:
            sf.write('{"at":"2026-11-10T01:00:00Z","runners":{}}\n{"at":"2026-11-11T01:00:00Z","runners":{}}\n')
        orig_s, orig_d = SAMPLES, DAYS_DIR
        globals()['SAMPLES'] = sample_path
        globals()['DAYS_DIR'] = day_dir
        try:
            r10 = load('2026-11-10')
            r11 = load('2026-11-11')
            t(len(r10) == 1 and r10[0]['at'] == '2026-11-10T01:00:00Z', 'load: reads per-day file when present')
            t(len(r11) == 1 and r11[0]['at'] == '2026-11-11T01:00:00Z', 'load: falls back when per-day file missing')
        finally:
            globals()['SAMPLES'] = orig_s
            globals()['DAYS_DIR'] = orig_d
    finally:
        shutil.rmtree(td, ignore_errors=True)
    print('PROVING_DAY SELFTEST: %d of %d' % (n[1], n[0]))
    return 0 if n[0] == n[1] else 1


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['sample']:
        row = sample()
        print('sampled %d runners at %s' % (len(row['runners']), row['at']))
        return 0
    if argv[:1] == ['report']:
        if '--day' in argv:
            i = argv.index('--day')
            if i + 1 >= len(argv) or argv[i + 1].startswith('--') or not argv[i + 1].strip():
                print(__doc__)
                return 2
            day = argv[i + 1]
        else:
            day = time.strftime('%Y-%m-%d', time.gmtime())
        report(day, '--json' in argv)
        return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
