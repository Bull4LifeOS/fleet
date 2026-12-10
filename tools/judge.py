#!/usr/bin/env python3
"""judge.py - THE JUDGE: did a landed change move its meter? Read from records, posted as the board's own verdict.

The admin, 11-22: "a judge can be amazing ... but he as well will need to be self evolve and will need to have how to
follow you". Anthropic's harness work: separating the agent doing the work from the agent judging it is a strong lever
(an agent grades its own work kindly). engine names, when it makes a change, the meter the change is for - its value
before, the value wanted, and from when to read it. The judge reads that meter from its record once the meter's window is
complete and posts POST /api/v2/tasks/<row>/verdict (pass|fail, improved|same|degraded, the deciding number). It never
reads engine's prose, and an unreadable meter is never a pass.

    python -X utf8 -B tools/judge.py add <row> <meter> --before X --want '>=45' --after 2026-11-22T00:15Z
                                             queue a change for judging (and put its METER line on the row)
    python -X utf8 -B tools/judge.py run     judge every queued change whose window is complete (the job, hourly)
    python -X utf8 -B tools/judge.py list    the queue and the verdicts
    python -X utf8 -B tools/judge.py --selftest

THE METERS (each reads a record on disk over its own window from `after`):
  gpu_duty_hour       the GPU's mean duty (%) over the hour after `after` (gpu_duty.jsonl, job gpu_duty_log)
  phone_green_share   the share of vitals readings with phone_seats GREEN over the 24 h after `after` (vitals.jsonl)
  null_merges         merge pairs holding a null layer in loop_v2's state (a count, read 6 h after `after`)
  idle_corrections    the admin's 'idle' corrections in the 24 h after `after` (tools/lead_scorecard.py)
  skills_unused       engine skills unused in 14 days (skill_use.json), read 14 days after `after`
  seat_down           desktop seat-not-running readings in the 24 h after `after` (records/desktop_health.jsonl)
  <class>_corrections the admin's corrections of one class (broke, claim, forgot, handoff, waste, other) in the 24 h after
  corrections         every class of the admin's corrections in the 24 h after `after`
"""
import argparse
import calendar
import json
import math
import os
import re
import sys
import time
from datetime import datetime, timezone
try:  # REPLACE-SAFE (engine 11-23): a reader's lock on Windows never kills the pass
    from state_io import replace as _safe_replace
except ImportError:  # copied alone (the box): the bare replace, as before
    _safe_replace = os.replace

HERE = os.path.dirname(os.path.abspath(__file__))
ENG = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine')
QUEUE = os.path.join(ENG, 'judge_queue.json')
LEDGER = os.path.join(ENG, 'judge.jsonl')
VOID_AFTER_S = 3 * 86400            # a meter still unreadable this long after its window: verdict void, said so


def _t(iso):
    """'2026-12-03T00:00:00Z' or with a UTC offset -> epoch seconds.
    A timezone offset is converted to UTC (not discarded): '2026-12-03T00:00:00+02:00'
    is 2026-12-02 22:00:00 UTC, not 2026-12-03 00:00:00 UTC.
    A bare epoch number (int/float) is already seconds and is returned as a float (finding 4: a zero timestamp is valid)."""
    if isinstance(iso, (int, float)) and not isinstance(iso, bool):
        return float(iso)
    s = str(iso).replace('Z', '+00:00')
    dt = datetime.fromisoformat(s)
    if dt.tzinfo is not None:
        dt = dt.astimezone(timezone.utc).replace(tzinfo=None)
    return calendar.timegm(dt.timetuple())


def _jsonl(path):
    try:
        with open(os.path.expanduser(path), encoding='utf-8') as f:
            lines = f.read().splitlines()
    except OSError:
        return []
    out = []
    for x in lines:
        if not x.strip().startswith('{'):
            continue
        try:
            out.append(json.loads(x, parse_constant=_reject_constant))
        except ValueError:                                   # a torn or non-finite (NaN) line is skipped, never fatal
            continue
    return out


def _reject_constant(c):
    """JSON's NaN/Infinity are not valid JSON (finding 13): reject the line, never read it as a number."""
    raise ValueError('non-finite JSON constant %r' % c)


def _finite(x):
    """True when x is a real, finite number (not None, bool, NaN or inf). Findings 14/18/19: a NaN reading is
    missing, never a value - `nan or 0` yields NaN, and a NaN before/reading poisons the verdict."""
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


# ---- the meters: (window seconds, reader(after_unix) -> number or None) ------------------------------------------------
def _mean(r):
    """the row's finite mean duty, or None when it is missing/NaN (finding 14: a NaN mean is missing, never 0)"""
    m = r.get('mean')
    return float(m) if _finite(m) else None


def m_gpu_duty_hour(after, path=os.path.join(ENG, 'gpu_duty.jsonl')):
    # AUDIT-FIX (t_261205045118e344c8 f4): half-open [after, after+3600) like every sibling meter -
    # a record exactly at the next hour belongs to the next window, never counted in both.
    v = [_mean(r) for r in _jsonl(path) if after <= float(r.get('t') or 0) < after + 3600]
    v = [x for x in v if x is not None]
    return round(sum(v) / len(v), 1) if len(v) >= 30 else None


def kind_duty(after, kind, path=os.path.join(ENG, 'gpu_duty.jsonl'), span=3 * 3600, need=20):
    """JUDGE-KIND-DUTY (engine 11-22): the card's mean duty over the minutes the given kind of work held it (vitals CARD-KINDS
    'kinds'), in the `span` after `after`; None until `need` such minutes exist. A change to one kind of card work (the
    stage-2 serves, a hunt's scorer) is read on that work's own minutes: on 11-22 CARD-MULTI-RUN's hour was a WaveTrend
    hunt's night box, so the plain hour duty would have judged the hunt's pacing, not the change (pure but for the read).
    The window is half-open [after, after+span) (finding 23): a minute exactly at the end belongs to the next window."""
    v = [_mean(r) for r in _jsonl(path)
         if after <= float(r.get('t') or 0) < after + span and kind in (r.get('kinds') or [])]
    v = [x for x in v if x is not None]
    return round(sum(v) / len(v), 1) if len(v) >= need else None


def m_stage2_duty(after, path=os.path.join(ENG, 'gpu_duty.jsonl')):
    return kind_duty(after, 'stage2', path)


def m_hunt_duty(after, path=os.path.join(ENG, 'gpu_duty.jsonl')):
    return kind_duty(after, 'hunt', path)


def stage2_rate(rows, after, span=86400):
    """STAGE2-RATE (engine 11-22): stage-2 arms judged per day in the `span` after `after`, from loop2's ledger rows
    (monthly and weekly, null controls and twins left out) - the indicator path's throughput (pure). A row whose `at`
    is missing or unparseable is skipped, never coerced to 0 (the +1 finding: `or 0` counted a dateless row when
    `after <= 0`)."""
    n = 0
    for r in rows or []:
        if not (r.get('stage') in ('monthly', 'weekly')
                and not str(r.get('arm') or '').startswith(('GSP', 'NT~'))
                and not str(r.get('layer') or '').lower().startswith(('nullz', 'nz0'))):
            continue
        try:
            at = _t(str(r.get('at') or '')[:16])
        except ValueError:
            continue
        if after <= at <= after + span:
            n += 1
    if span <= 0:
        return 0.0
    return round(n * 86400.0 / span, 1)


def m_stage2_rate(after, path=os.path.join(os.path.expanduser('~'), 'engine_loop', 'loop2', 'ledger.tsv')):
    if time.time() <= after + 86400:
        return None                                          # a day's rate is read only strictly after the whole day (finding 15)
    try:
        import csv
        with open(path, encoding='utf-8') as f:
            return stage2_rate(list(csv.DictReader(f, delimiter='\t')), after)
    except OSError:
        return None


def m_phone_green_share(after, path=os.path.join(ENG, 'vitals.jsonl')):
    # half-open day window [after, after+86400) (finding 16): a reading exactly 24 h later belongs to the next day
    st = [m.get('state') for r in _jsonl(path) if r.get('at') and after <= _t(r['at']) < after + 86400
          for m in r.get('meters') or [] if m.get('name') == 'phone_seats']
    return round(sum(1 for s in st if s == 'GREEN') / float(len(st)), 2) if len(st) >= 12 else None


def m_null_merges(after, path=os.path.join(os.path.expanduser('~'), 'engine_loop', 'loop2', 'state.json')):
    try:
        with open(path, encoding='utf-8') as f:
            merged = json.load(f).get('merged') or []
    except (OSError, ValueError, AttributeError):
        return None
    # finding 2: a scalar merged entry (0, -1, NaN, a big int) is not iterable - skip it, never raise TypeError.
    # finding 21 is REFUTED: real merged entries are [layername, layername] pairs (loop_v2.py:7643), with no timestamp,
    # so there is nothing to filter on `after` - a pair is counted or not by its null layer alone.
    return sum(1 for p in merged if isinstance(p, (list, tuple))
               and any(str(x).lower().startswith(('nullz', 'nz0')) for x in p))


def corrections_of(cls, after, keep):
    """the admin's corrections of class `cls` ('' = every class) in the 24 h after `after` (pure; `keep`: lead_scorecard's
    (ts, class, text) list). Half-open (after, after+86400) (finding 22 + AUDIT-FIX t_261205045118e344c8 f10): a
    correction exactly at `after` or exactly at the end is not counted - it belongs to one window only."""
    return sum(1 for ts, c, _t2 in keep if (not cls or c == cls) and after < _t(ts) < after + 86400)


def _corrections(after, cls):
    try:
        sys.path.insert(0, HERE)
        import lead_scorecard as LS
        keep = []
        LS.corrections_from_transcripts(since_day=time.strftime('%Y-%m-%d', time.gmtime(after)), keep=keep)
    except Exception:                                       # noqa: BLE001 - unreadable is pending, never a pass
        return None
    return corrections_of(cls, after, keep)


def m_idle_corrections(after):
    return _corrections(after, 'idle')


SEAT_DOWN_NEED = 200             # readings in the window (the desktop node writes ~12 an hour: 288 a day) before it is read


def seat_down(rows, after, span=86400, need=SEAT_DOWN_NEED):
    """JUDGE-SEAT-DOWN (engine 11-28, the RSI study): seat-not-running readings on the desktop over the window - one per seat
    per reading not 'running' - or None while the window holds fewer than `need` readings (pure). 11-28 held 102 of them,
    all after DESKTOP-WAKERS 13:19Z and none after WAKER-ONLY 17:49Z. The window is half-open (after, after+span]
    (finding 5): a reading exactly at `after` is the boundary, not inside the window."""
    win = [r for r in rows if r.get('at') and after < _t(r['at']) <= after + span]
    if len(win) < need:
        return None
    return sum(1 for r in win for s in (r.get('seats') or []) if len(s) > 1 and s[1] != 'running')


def m_seat_down(after, path=os.path.join(ENG, 'records', 'desktop_health.jsonl')):
    return seat_down(_jsonl(path), after)


def m_skills_unused(after, path=os.path.join(ENG, 'skill_use.json')):
    try:
        with open(path, encoding='utf-8') as f:
            un = json.load(f).get('unused')
        return len(un) if isinstance(un, list) else None
    except (OSError, ValueError, AttributeError):           # finding 3: a non-dict JSON (42) has no .get - pending, not a crash
        return None


METERS = {'gpu_duty_hour': (3600, m_gpu_duty_hour), 'phone_green_share': (86400, m_phone_green_share),
          'null_merges': (6 * 3600, m_null_merges), 'idle_corrections': (86400, m_idle_corrections),
          'skills_unused': (14 * 86400, m_skills_unused),
          'stage2_duty': (3 * 3600, m_stage2_duty), 'hunt_duty': (3 * 3600, m_hunt_duty),   # JUDGE-KIND-DUTY
          'stage2_rate': (86400, m_stage2_rate),                                             # STAGE2-RATE
          'seat_down': (86400, m_seat_down)}                                                 # JUDGE-SEAT-DOWN
# JUDGE-CLASSES (engine 11-28, the RSI study): every correction class the SuperLeader score counts is a meter, so a change
# made for one class is judged on it (before, only 'idle' was); 'corrections' counts every class
for _c in ('broke', 'claim', 'forgot', 'handoff', 'waste', 'login', 'desktop', 'other'):
    METERS['%s_corrections' % _c] = (86400, (lambda c: lambda after: _corrections(after, c))(_c))
METERS['corrections'] = (86400, lambda after: _corrections(after, ''))

# JUDGE-FAIL-KEY (engine 11-28 5:2x PM local, RSI-REAL): a PROBLEM row's fix is judged on the failures of its OWN key -
# 'fail:<key>' counts fail_signal's events for that key (~/B4L/agents/engine/fail_events.jsonl: {at, key, ...}) over the 7
# days after the landing. PLANT-GATE asks `meter in judge.METERS`, so the table answers for any fail:<key> by itself.
FAIL_EVENTS = os.path.join(ENG, 'fail_events.jsonl')
FAIL_WINDOW_S = 7 * 86400


def fail_count(key, after, path=None, span=FAIL_WINDOW_S):
    """fail_signal events for `key` in [after, after+span], or None when the events file is missing (never a pass).
    A zero timestamp is valid (finding 4): the guard is `is not None`, not a truthy test."""
    p = path or FAIL_EVENTS
    if not os.path.exists(p):
        return None
    return sum(1 for r in _jsonl(p) if str(r.get('key') or '') == key and r.get('at') is not None
               and after <= _t(r['at']) <= after + span)


class _Meters(dict):
    """the fixed meters, plus 'fail:<key>' for any key (JUDGE-FAIL-KEY)"""

    @staticmethod
    def _fail_key(k):
        k = str(k)
        return k[5:] if k.startswith('fail:') and len(k) > 5 else ''

    def __contains__(self, k):
        return dict.__contains__(self, k) or bool(self._fail_key(k))

    def __getitem__(self, k):
        if dict.__contains__(self, k):
            return dict.__getitem__(self, k)
        key = self._fail_key(k)
        if key:
            return (FAIL_WINDOW_S, lambda after, key=key: fail_count(key, after))
        raise KeyError(k)

    def get(self, k, default=None):
        try:
            return self[k]
        except KeyError:
            return default


METERS = _Meters(METERS)
WANT = re.compile(r'^(>=|<=|>|<|==)\s*(-?[0-9.]+)$')


def verdict(before, value, want):
    """(result, effect) from the meter's value: pass when the wanted value holds; the effect is the move from `before`
    in the wanted direction (improved), none (same) or against it (degraded). pass + degraded never comes out."""
    op, y = WANT.match(want).groups()
    y = float(y)
    ok = {'>=': value >= y, '<=': value <= y, '>': value > y, '<': value < y, '==': value == y}[op]
    up = op in ('>=', '>')
    if before is None or value == before:
        eff = 'same'
    else:
        eff = 'improved' if (value > before) == up else 'degraded'
    if op == '==':
        # finding 6 + AUDIT-FIX (t_261205045118e344c8 f5): a missing baseline or NO MOVE is 'same' - a failed
        # '==' bar on a value that never moved never claims a degradation that did not happen. Moved: hit = improved,
        # missed = degraded.
        eff = 'same' if before is None or before == value else ('improved' if ok else 'degraded')
    if ok and eff == 'degraded':
        eff = 'same'
    return ('pass' if ok else 'fail'), eff


def load_queue(path=QUEUE):
    try:
        with open(path, encoding='utf-8') as f:
            q = json.load(f)
        return q if isinstance(q, list) else []
    except (OSError, ValueError):
        return []


def save_queue(q, path=QUEUE):
    tmp = path + '.tmp'
    d = os.path.dirname(path)
    if d:
        os.makedirs(d, exist_ok=True)                       # finding 17: create the parent dir, never FileNotFoundError
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(q, f, indent=1)
    _safe_replace(tmp, path)


def judge_one(e, now, meters=METERS):
    """-> None (its window is not complete yet), or (result, effect, value, why)"""
    win, read = meters[e['meter']]
    after = _t(e['after'])
    if now < after + win:
        return None
    value = read(after)
    if not _finite(value):                                  # finding 18: a NaN reading is missing, never a value
        if now < after + win + VOID_AFTER_S:
            return None
        return 'void', 'same', None, '%s could not be read %d days after its window' % (e['meter'], VOID_AFTER_S // 86400)
    res, eff = verdict(e.get('before'), value, e['want'])
    return res, eff, value, '%s %s -> %s (wanted %s, read over the %s from %s)' % (
        e['meter'], e.get('before'), value, e['want'], '%d h' % (win // 3600) if win < 86400 * 2 else '%d days' % (win // 86400), e['after'])


def run(post, now=None, path=QUEUE, ledger=LEDGER, meters=METERS):
    """judge the queue; post(row, result, effect, why) sends the verdict; -> [line]"""
    now = time.time() if now is None else now
    q, out = load_queue(path), []
    for e in q:
        if e.get('verdict'):
            continue
        row = e.get('row')                                  # AUDIT-FIX (t_261205045118e344c8 f3): a queue entry
        #  missing 'row' must not kill the whole run - the except blocks used to re-raise on e['row'] themselves.
        try:
            j = judge_one(e, now, meters)
        except Exception as ex:                             # noqa: BLE001 - one bad entry never stops the rest
            out.append('JUDGE %s: not read (%s)' % (row, str(ex)[:80]))
            continue
        if j is None:
            continue
        res, eff, value, why = j
        try:
            post(row, res, eff, why)
        except Exception as ex:                             # noqa: BLE001 - not posted: it is judged again next run
            out.append('JUDGE %s: %s %s not posted (%s)' % (row, res, eff, str(ex)[:80]))
            continue
        e['verdict'] = {'result': res, 'effect': eff, 'value': value, 'why': why,
                        'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now))}
        try:                                                # finding 7: a ledger write failure is contained per entry
            with open(ledger, 'a', encoding='utf-8') as f:
                f.write(json.dumps(dict(e, judged_at=e['verdict']['at'])) + '\n')
        except OSError as ex:
            out.append('JUDGE %s: %s %s not written to ledger (%s)' % (row, res, eff, str(ex)[:80]))
        out.append('JUDGE %s: %s %s - %s' % (row, res.upper(), eff, why))
    save_queue(q, path)
    return out


def add(row, meter, before, want, after, path=QUEUE, note=None, sha=None):
    if meter not in METERS:
        raise SystemExit('unknown meter %r (meters: %s)' % (meter, ', '.join(sorted(METERS))))
    if not WANT.match(want):
        raise SystemExit('want must be like >=45 or <=1, got %r' % want)
    _t(after)
    if before is not None and not _finite(before):          # finding 19: reject a NaN/inf before - it would mislead the judge
        raise SystemExit('before must be a finite number or None, got %r' % (before,))
    q = [e for e in load_queue(path) if not (e.get('row') == row and e.get('meter') == meter)]
    e = {'row': row, 'meter': meter, 'before': before, 'want': want, 'after': after,
         'sha': str(sha)[:12] if sha is not None else ''}   # REVERT-SHA: the LANDED commit; '' never becomes a revert target (rsi_keep_revert). finding 8: keep a falsy sha (0)
    q.append(e)
    save_queue(q, path)
    if note:
        note(row, 'METER %s before=%s want=%s after=%s (queued for tools/judge.py; the judge posts the verdict)'
             % (meter, before, want, after))
    return e


# ---- JUDGE-GAPS: how the judge evolves (engine 11-22, the admin: the judge "will need to be self evolve") ---------------
# Each class of the admin's corrections (tools/lead_scorecard.py's CLASSES) either has a criterion that watches it or it is
# a blind spot of the judge. A class seen on GAP_DAYS or more days of the last 7 with no criterion is a GAP, proposed as a
# new criterion ('no <class> correction for 7 days'). The judge proposes; site approves it into tools/superleader.py; the
# admin can veto it on the page. 'other' is watched by the 'corrections' criterion (all classes, <= 3 a day).
COVERED = {'idle': 'idle_corrections', 'other': 'corrections'}
GAP_DAYS = 2


def gaps(by_day, examples, now=None):
    """by_day {day: {class: n}}, examples [(ts, class, text)] -> [{class, days, count, proposal, examples}] - the
    recurring classes no criterion watches, the most days first. The window is the previous 7 COMPLETE days
    [now-7d, now-1d) (finding 9: range(1, 8), not range(7) - today is a partial day and 7 days ago was omitted).
    Each entry carries the `examples` (ts, class, text) that name it (finding 20: the docstring's shape, never dropped)."""
    now = time.time() if now is None else now
    days = [time.strftime('%Y-%m-%d', time.gmtime(now - 86400 * k)) for k in range(1, 8)]
    seen = {}
    for d in days:
        for cls, n in (by_day.get(d) or {}).items():
            if cls in COVERED or not n:
                continue
            s = seen.setdefault(cls, {'class': cls, 'days': 0, 'count': 0})
            s['days'] += 1
            s['count'] += int(n)
    out = []
    for cls, s in seen.items():
        if s['days'] < GAP_DAYS:
            continue
        s['proposal'] = '%s_corrections: no %r correction from the admin for 7 days' % (cls, cls)
        s['what'] = CLASS_WHAT.get(cls, cls)               # GAP-TEXT: the pattern named, never the admin's raw words
        s['examples'] = [(ts, c, txt) for ts, c, txt in (examples or [])
                         if c == cls and time.strftime('%Y-%m-%d', time.gmtime(_t(ts))) in days]
        out.append(s)
    return sorted(out, key=lambda s: (-s['days'], -s['count']))


# GAP-TEXT (11-22, site's review of the first lines): a proposal names the PATTERN and its count, never quotes the admin's
# raw words (rule 5.7a), and says how it is decided. The line's own status is the decision: todo = waiting, done = site
# approved it (engine then adds the criterion to tools/superleader.py), dropped = vetoed or rejected.
CLASS_WHAT = {'waste': 'wasted work (calls or turns burned on work with no gain)',
              'broke': 'something broken or an agent killed', 'overload': 'the machine overloaded (CPU, RAM, a freeze)',
              'claim': 'a claim that was not true or was assumed', 'handoff': 'a hand-off without the facts it needed',
              'selfblock': 'engine blocked by its own rule, cap or guard', 'forgot': 'earlier work or a plan forgotten',
              'model': 'a wrong model or provider choice', 'idle': 'idle or waiting with work open',
              'login': 'the wrong browser profile or account used, or the admin asked to log in or open something for engine',
              'desktop': 'the desktop (its cable, its GPU) not used or not reached: work run on the server or a phone, or the admin asked about the cable'}


def gap_milestones(gs):
    """hub milestone lines on g_engine, one per gap, keyed JGAP-<class> (todo: a proposal waiting for its decision).
    An empty/missing `what` falls back to the class (finding 10: `g.get('what') or g['class']` is right for a
    falsy what - the class name is the honest pattern when no text is given)."""
    return [('JGAP-%s the judge proposes the criterion %s_corrections - no correction of this kind for 7 days. The admin '
             'corrected %s on %d of the last 7 days, %d times. Decide by this line: done = approved (site), dropped = vetoed.'
             % (g['class'], g['class'], g.get('what') or g['class'], g['days'], g['count']), 'todo') for g in gs]


def undecided(lines, have):
    """KEEP-DECISIONS (engine 11-23 01:2xZ, measured): the nightly 'gaps --hub' posted every JGAP line as todo, and the
    hub's milestone upsert put 6 lines site had APPROVED (done) back to todo at 00:57:53Z - superleader then read 10
    criteria, not 16, and the SuperLeader count looked closer to its goal than it was. A class whose line is already
    decided (done = approved, dropped = vetoed) is never posted again; only new or still-waiting classes are (pure).
    An empty/missing title is undecided, never a crash (finding 11: `(t or '').split()`)."""
    decided = {str(m.get('title') or '').split()[0] for m in have or []
               if str(m.get('title') or '').startswith('JGAP-') and m.get('status') in ('done', 'dropped')}
    return [(t, st) for t, st in lines if (str(t or '').split() or [''])[0] not in decided]


def selftest():
    import tempfile
    ok, n = 0, 0

    def t(cond, what):
        nonlocal ok, n
        n += 1
        ok += 1 if cond else 0
        print(('ok   ' if cond else 'FAIL ') + what)
    t(verdict(37.8, 48.0, '>=45') == ('pass', 'improved'), 'duty 37.8 -> 48 wanting >=45: pass, improved')
    t(verdict(37.8, 40.0, '>=45') == ('fail', 'improved'), 'moved the right way but short of the bar: fail, improved')
    t(verdict(37.8, 30.0, '>=45') == ('fail', 'degraded'), 'moved the wrong way: fail, degraded')
    t(verdict(67, 67, '<=67') == ('pass', 'same'), 'no new null merge: pass, same')
    t(verdict(13, 0, '<=1') == ('pass', 'improved'), '13 idle corrections -> 0 wanting <=1: pass, improved')
    t(verdict(1, 2, '<=5') == ('pass', 'same'), 'within the bar though worse: pass, never pass+degraded')
    # JUDGE-SEAT-DOWN: a day of 288 readings with 3 down seats in one reading counts 3; a thin window is pending; a reading
    # before `after` is never counted
    _a = _t('2026-11-28T00:00Z')
    _rows = [{'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(_a + 300 * i)),
              'seats': [['orion', 'running'], ['lyra', 'running']]} for i in range(288)]
    _rows[5]['seats'] = [['orion', 'not running'], ['lyra', 'gone'], ['vega', 'not running']]
    _rows.insert(0, {'at': '2026-11-27T23:00:00Z', 'seats': [['orion', 'not running']]})
    t(seat_down(_rows, _a) == 3 and seat_down(_rows[:150], _a) is None and seat_down(_rows, _a, need=1) == 3,
      'JUDGE-SEAT-DOWN: 3 down seats in one of 288 readings count 3; 149 readings are pending; a reading before the window is not counted')
    # JUDGE-CLASSES: one class counts only itself inside the 24 h window; '' counts every class; each class is a meter
    _k = [('2026-11-28T01:00:00Z', 'broke', 'a'), ('2026-11-28T02:00:00Z', 'idle', 'b'), ('2026-11-28T03:00:00Z', 'broke', 'c'),
          ('2026-11-29T05:00:00Z', 'broke', 'late')]
    t(corrections_of('broke', _a, _k) == 2 and corrections_of('', _a, _k) == 3 and corrections_of('claim', _a, _k) == 0
      and all(m in METERS for m in ('broke_corrections', 'claim_corrections', 'forgot_corrections', 'handoff_corrections',
                                     'waste_corrections', 'other_corrections', 'corrections', 'seat_down', 'idle_corrections')),
      'JUDGE-CLASSES: broke counts 2 of 3 in the window (the next day is out); every class is a meter, and corrections counts all')
    d = tempfile.mkdtemp()
    qp, lp = os.path.join(d, 'q.json'), os.path.join(d, 'l.jsonl')
    now = _t('2026-11-22T02:00')
    fake = {'gpu_duty_hour': (3600, lambda a: 48.0), 'null_merges': (6 * 3600, lambda a: 67),
            'skills_unused': (14 * 86400, lambda a: None)}
    noted = []
    add('t_a', 'gpu_duty_hour', 37.8, '>=45', '2026-11-22T00:15Z', path=qp, note=lambda r, s: noted.append((r, s)))
    t(noted and noted[0][1].startswith('METER gpu_duty_hour before=37.8 want=>=45'), 'add puts the METER line on the row')
    q = load_queue(qp)
    q.append({'row': 't_b', 'meter': 'null_merges', 'before': 67, 'want': '<=67', 'after': '2026-11-21T23:50Z'})
    q.append({'row': 't_c', 'meter': 'skills_unused', 'before': 10, 'want': '<=5', 'after': '2026-11-06T00:00Z'})
    save_queue(q, qp)
    posted = []
    lines = run(lambda r, a, b, w: posted.append((r, a, b)), now=now, path=qp, ledger=lp, meters=fake)
    t(posted == [('t_a', 'pass', 'improved')], 'only the complete window is judged (the 6 h null window is not complete at 02:00Z)')
    t(any('t_c' in x for x in lines) is False and not load_queue(qp)[2].get('verdict'),
      'an unreadable meter is never judged a pass: it waits')
    lines2 = run(lambda r, a, b, w: posted.append((r, a, b)), now=now + 86400 * 30, path=qp, ledger=lp, meters=fake)
    t(('t_b', 'pass', 'same') in posted and ('t_c', 'void', 'same') in posted and len(posted) == 3,
      'later: the null window is judged, the unreadable meter is voided with its reason (a terminal effect - AUDIT-FIX '
      't_261205045118e344c8 f1), t_a is not judged twice')
    t(len(_jsonl(lp)) == 3, 'every verdict is in the judge\'s own ledger')
    bad = []
    run(lambda r, a, b, w: (_ for _ in ()).throw(RuntimeError('hub down')), now=now + 86400 * 40, path=qp, ledger=lp,
        meters=dict(fake, gpu_duty_hour=(3600, lambda a: 1.0)))
    t(all(e.get('verdict') for e in load_queue(qp)), 'a verdict once posted stays; a hub refusal leaves the entry to retry')
    # JUDGE-GAPS: a recurring class with no criterion is proposed; a covered or one-day class is not.
    # The window is the previous 7 COMPLETE days [now-7d, now) (finding 9): today (11-22) is a partial day and is out.
    gnow = _t('2026-11-22T12:00')
    gd = {'2026-11-22': {'idle': 5, 'claim': 1, 'waste': 1}, '2026-11-21': {'claim': 2, 'other': 6, 'model': 1},
          '2026-11-20': {'claim': 1}, '2026-11-10': {'waste': 4}}
    ex = [('2026-11-21T20:00:00Z', 'claim', '9 seat? 9 agents? are you sure?')]
    gs = gaps(gd, ex, now=gnow)
    t([g['class'] for g in gs] == ['claim'] and gs[0]['days'] == 2 and gs[0]['count'] == 3,
      'gaps: claim (2 of the previous 7 days) is a gap; idle and other are covered; waste and model are one day in the window')
    t(gs[0]['examples'] == [('2026-11-21T20:00:00Z', 'claim', '9 seat? 9 agents? are you sure?')],
      'gaps: each entry carries its examples (finding 20), never dropped')
    ms = gap_milestones(gs)
    _have = [{'title': 'JGAP-claim old words', 'status': 'done'}, {'title': 'JGAP-waste x', 'status': 'dropped'},
             {'title': 'JGAP-model y', 'status': 'todo'}]
    _lines = [('JGAP-claim new words', 'todo'), ('JGAP-waste z', 'todo'), ('JGAP-model y2', 'todo'), ('JGAP-idle w', 'todo')]
    t([l[0].split()[0] for l in undecided(_lines, _have)] == ['JGAP-model', 'JGAP-idle'],
      'KEEP-DECISIONS: an approved (done) or vetoed (dropped) JGAP line is never posted back to todo; waiting and new ones are')
    t(ms and ms[0][0].startswith('JGAP-claim the judge proposes the criterion claim_corrections') and ms[0][1] == 'todo'
      and 'not true or was assumed on 2 of the last 7 days, 3 times' in ms[0][0] and 'done = approved' in ms[0][0],
      'a gap becomes one hub milestone keyed JGAP-<class>: the pattern and its count, and how it is decided')
    t('are you sure' not in ms[0][0]
      and all('are you sure' not in str(v) for g in gs for k, v in g.items() if k != 'examples'),
      'GAP-TEXT: the admin\'s raw words never reach a proposal (rule 5.7a); examples carry them by design (finding 20)')
    # JUDGE-KIND-DUTY: a change to stage-2 serves is read on the stage-2 minutes only, never on a hunt's
    kp = os.path.join(tempfile.mkdtemp(), 'duty.jsonl')
    with open(kp, 'w', encoding='utf-8') as f:
        for i in range(40):
            f.write(json.dumps({'t': 1000 + 60 * i, 'mean': 100.0 if i % 2 else 0.0, 'kinds': ['hunt']}) + '\n')
        for i in range(25):
            f.write(json.dumps({'t': 4000 + 60 * i, 'mean': 46.0, 'kinds': ['stage2', 'gate']}) + '\n')
        f.write(json.dumps({'t': 9000, 'mean': 5.0}) + '\n')              # a line from before CARD-KINDS: no kinds
    t(kind_duty(1000, 'stage2', kp) == 46.0 and kind_duty(1000, 'hunt', kp) == 50.0,
      'JUDGE-KIND-DUTY: each kind\'s duty is read on its own minutes; a minute without kinds counts for none')
    t(kind_duty(1000, 'stage2', kp, need=30) is None, 'JUDGE-KIND-DUTY: too few minutes of that kind: no verdict yet')
    a0 = _t('2026-11-22T06:00')
    lr = [{'at': '2026-11-22T07:00:00Z', 'stage': 'monthly', 'arm': 'x_lo', 'layer': 'x_lo'},
          {'at': '2026-11-22T08:00:00Z', 'stage': 'weekly', 'arm': 'y_hi', 'layer': 'y_hi'},
          {'at': '2026-11-22T08:00:00Z', 'stage': 'monthly', 'arm': 'NT~y_hi~1', 'layer': 'y_hi'},
          {'at': '2026-11-22T09:00:00Z', 'stage': 'monthly', 'arm': 'nullz1_lo', 'layer': 'nullz1_lo'},
          {'at': '2026-11-24T09:00:00Z', 'stage': 'monthly', 'arm': 'z_lo', 'layer': 'z_lo'}]
    t(stage2_rate(lr, a0) == 2.0, 'STAGE2-RATE: arms judged in the day after the change; twins, nulls and later days do not count')
    t(m_stage2_rate(time.time() - 3600) is None, 'STAGE2-RATE: a day not yet over gives no verdict')
    # JUDGE-PLANTS (row t_261123063956721804): the seven boundary plants the FREE-MUTATE sweep proved, each killing
    # its own survivor mutant (M1, M2, M5, M6, M7, M8, M9) on its own FAIL line and no other (brief atlas/current/audit/free-mutate-tools-judge.md).
    jd = tempfile.mkdtemp()
    gp = os.path.join(jd, 'duty30.jsonl')
    with open(gp, 'w', encoding='utf-8') as f:
        for i in range(30):
            f.write(json.dumps({'t': 60 * i, 'mean': 50.0}) + '\n')
    g29 = os.path.join(jd, 'duty29.jsonl')
    with open(g29, 'w', encoding='utf-8') as f:
        for i in range(29):
            f.write(json.dumps({'t': 60 * i, 'mean': 50.0}) + '\n')
    t(m_gpu_duty_hour(0, gp) == 50.0 and m_gpu_duty_hour(0, g29) is None,
      'M1 plant: gpu_duty_hour reads its mean at exactly 30 samples; 29 gives no verdict')
    k20 = os.path.join(jd, 'k20.jsonl')
    with open(k20, 'w', encoding='utf-8') as f:
        for i in range(20):
            f.write(json.dumps({'t': 4000 + 60 * i, 'mean': 40.0, 'kinds': ['stage2']}) + '\n')
    t(kind_duty(4000, 'stage2', k20) == 40.0, 'M2 plant: the default need is 20 minutes of the kind exactly, not 21')
    vp = os.path.join(jd, 'vitals.jsonl')
    a1 = _t('2026-11-01T00:00')
    with open(vp, 'w', encoding='utf-8') as f:
        for i in range(12):
            f.write(json.dumps({'at': '2026-11-01T%02d:00:00Z' % i,
                                'meters': [{'name': 'phone_seats', 'state': 'GREEN'}]}) + '\n')
    t(m_phone_green_share(a1, vp) == 1.0, 'M5 plant: 12 vitals readings is the minimum the share is computed on')
    sp = os.path.join(jd, 'state.json')
    with open(sp, 'w', encoding='utf-8') as f:
        json.dump({'merged': [['nullz1_a', 'x'], ['nz0short_b', 'y'], ['real_a', 'real_b']]}, f)
    t(m_null_merges(a1, sp) == 2, 'M6 plant: both null names (nullz and nz0) count, a real pair does not')
    t(verdict(44.0, 45.0, '>=45') == ('pass', 'improved'), 'M7 plant: the >= bar is met AT the bar, not only past it')
    jv = judge_one({'row': 't_v', 'meter': 'gpu_duty_hour', 'before': 1.0, 'want': '>=45', 'after': '2026-11-01T00:00Z'},
                   _t('2026-11-01T00:00') + 3600 + VOID_AFTER_S, {'gpu_duty_hour': (3600, lambda a: None)})
    t(jv is not None and jv[0] == 'void', 'M8 plant: at the exact 3-days-after-window moment an unreadable meter is void')
    g2 = gaps({'2026-11-21': {'handoff': 1}, '2026-11-20': {'handoff': 1}}, [], now=gnow)
    t([g['class'] for g in g2] == ['handoff'], 'M9 plant: GAP_DAYS is 2 - two of the previous 7 days is already a gap')
    # JUDGE-FAIL-KEY: 'fail:<key>' is a meter for any key; it counts only that key's events inside the 7 days after the
    # landing; a missing events file is pending (None), never a pass; a bare 'fail:' or an unknown name is no meter
    _fd = tempfile.mkdtemp()
    _fp = os.path.join(_fd, 'fail_events.jsonl')
    _a = _t('2026-11-28T00:00Z')
    with open(_fp, 'w', encoding='utf-8') as f:
        for at, key in (('2026-11-28T05:00:00Z', 'tools/lead_queue.py'), ('2026-11-30T05:00:00Z', 'tools/lead_queue.py'),
                        ('2026-11-29T05:00:00Z', 'tools/other.py'), ('2026-12-09T05:00:00Z', 'tools/lead_queue.py'),
                        ('2026-11-27T05:00:00Z', 'tools/lead_queue.py')):
            f.write(json.dumps({'at': at, 'key': key}) + '\n')
    win, _rd = METERS['fail:tools/lead_queue.py']
    t('fail:tools/lead_queue.py' in METERS and 'fail:' not in METERS and 'nope' not in METERS and win == 7 * 86400
      and fail_count('tools/lead_queue.py', _a, path=_fp) == 2 and fail_count('x', _a, path=os.path.join(_fd, 'none')) is None
      and METERS.get('nope') is None,
      'JUDGE-FAIL-KEY: fail:<key> counts that key\'s events in the 7 days after the landing (2 of 5 planted), a missing file '
      'is pending, and a bare fail: or an unknown name is no meter')
    print('JUDGE SELFTEST: %d of %d' % (ok, n))
    return 0 if ok == n else 1


def main(argv):
    if '--selftest' in argv:
        return selftest()
    ap = argparse.ArgumentParser(prog='judge.py')
    sub = ap.add_subparsers(dest='cmd')
    a = sub.add_parser('add')
    a.add_argument('row')
    a.add_argument('meter')
    a.add_argument('--before', type=float)
    a.add_argument('--want', required=True)
    a.add_argument('--after', required=True)
    a.add_argument('--sha', help='the LANDED commit of the fix this meter judges (required for a revert)')
    sub.add_parser('run')
    sub.add_parser('list')
    gp = sub.add_parser('gaps')
    gp.add_argument('--hub', action='store_true')
    o = ap.parse_args(argv)
    sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
    if o.cmd == 'add':
        import cc
        h = cc.Hub('engine')
        e = add(o.row, o.meter, o.before, o.want, o.after,
                note=lambda r, s: h.call('/api/v2/tasks/%s/update' % r, {'note': s}), sha=o.sha)
        print('queued', json.dumps(e))
    elif o.cmd == 'run':
        import cc
        h = cc.Hub('engine')
        for line in run(lambda r, res, eff, why: h.call('/api/v2/tasks/%s/verdict' % r,
                                                        {'result': res, 'effect': eff, 'why': why})) or ['JUDGE: nothing due']:
            print(line)
    elif o.cmd == 'gaps':
        sys.path.insert(0, HERE)
        import lead_scorecard as LS
        keep, now = [], time.time()
        by_day = {d: dict(c) for d, c in LS.corrections_from_transcripts(
            since_day=time.strftime('%Y-%m-%d', time.gmtime(now - 8 * 86400)), keep=keep).items()}
        gs = gaps(by_day, keep, now=now)
        for g in gs:
            print('JGAP %-10s %d of 7 days, %d corrections -> %s' % (g['class'], g['days'], g['count'], g['proposal']))
        if not gs:
            print('JGAP: no recurring correction class without a criterion')
        if o.hub:
            import cc
            h = cc.Hub('engine')
            g = h.call('/api/goals?id=g_engine') or {}
            have = (next((x for x in (g.get('goals') or []) if x.get('id') == 'g_engine'), {}) or {}).get('milestones') or []
            post = undecided(gap_milestones(gs), have)
            for title, status in post:
                h.call('/api/goal/milestone', {'goal_id': 'g_engine', 'title': title, 'status': status})
            print('HUB: %d JGAP line(s) posted on g_engine, %d already decided and left as they are'
                  % (len(post), len(gs) - len(post)))
    else:
        for e in load_queue():
            v = e.get('verdict') or {}
            # finding 12 + AUDIT-FIX (t_261205045118e344c8 f6): a partial verdict dict lists, never a KeyError
            print('%-24s %-18s before=%s want=%s after=%s  %s' % (e.get('row'), e.get('meter'), e.get('before'), e.get('want'),
                                                                 e.get('after'),
                                                                 ('%s %s %s' % (v.get('result'), v.get('effect'), v.get('value'))) if v else 'waiting'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
