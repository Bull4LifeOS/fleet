#!/usr/bin/env python3
"""route_gate.py - gate the router's pick by the seat's measured P(pass) for that row kind (SEAT-CONFIDENCE-ROUTE,
row t_2612030342276229ff, site's piece b; the head is tools/seat_confidence.py (a), the bands are
tools/confidence_gate.py).

What it does to a route: the router ranked a FREE seat for a row. Before the row ships, this gate asks the seat's
own board history for that row kind:

    score >= act_at       act        the free seat keeps the row (today's behaviour, unchanged)
    lead_below <= score   review     a paid helper takes it instead
    score < lead_below    escalate   the lane's LEAD takes it
    n < MIN_N             as-is      UNMEASURED is not low-confidence: no enough verdicts, no gate.
    (seat already paid or a lead, or a row kind never labelled) -> as-is, always.

The history is the board itself: every done row that carries a verdict (record_verdict landed on the row) plus
agent_scorecard's verdicts file. A row fitted and scored only by verdicts DELIVERED BEFORE its own time
(time-consistent: the replay cannot peek at the future it is pretending to predict).

The numbers (the row's DONE part): `report` replays the last --days of labelled rows and prints paid-vs-free tokens
per task and the pass share before/after on the SAME task mix, from token_split's own 24 h reading. The gate stays
live only if paid tokens per task fall at an equal or better pass share (site's bar).

    python -X utf8 -B tools/route_gate.py report --days 30
    python -X utf8 -B tools/route_gate.py check --seat lyra --kind build
    python -X utf8 -B tools/route_gate.py --selftest

The live hook in agent_table.py route --apply runs behind B4L_ROUTE_GATE (unset = the router is byte-identical to
today). stdlib only; reads nothing it is not told.
"""
import argparse
import datetime as dt
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import confidence_gate as G          # noqa: E402
import seat_confidence as S          # noqa: E402

MIN_N = 3                 # a (seat, kind) cell under this many verdicts is UNMEASURED: the route stands as-is
ACT_AT = G.DEFAULTS['act_at']
LEAD_BELOW = G.DEFAULTS['lead_below']
# paid helpers (B4L_RULES 4): the review band's takers; a leader is escalate's taker, never this list
PAID_HELPERS = ('atlas', 'forge', 'polaris', 'capella', 'antares', 'gemini_paid', 'nous1')
LEADERS = ('site', 'engine', 'bot', 'engine_helper', 'engine_helper2', 'site2')
FREE_FAMILIES = ('free-oc', 'router', 'phone')
SCORED = os.path.join(ROOT, 'studies', 'out', 'agent_verdicts.jsonl')
HIST_CACHE = os.environ.get('B4L_ROUTE_GATE_STATE') or os.path.join(
    os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'route_gate_history.json')
TOKEN_SPLIT_CACHE_HINT = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'token_split_state.json')


def _ts(v):
    """a comparable UTC epoch for a row time: an epoch number as it is, an ISO string parsed ('Z' as UTC, a
    naive time read as UTC); an unreadable or empty value sorts LAST, never equal to a real time."""
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return float(v)
    s = str(v or '').strip()
    if not s:
        return float('inf')
    try:
        d = dt.datetime.fromisoformat(s.replace('Z', '+00:00'))
    except ValueError:
        return float('inf')
    if d.tzinfo is None:
        d = d.replace(tzinfo=dt.timezone.utc)
    return d.timestamp()


def load_history(days=30, max_age=6 * 3600, force=False, now=None):
    """the labelled rows for the live router: a small cached file (same folder as route_state.json), rebuilt from
    one board read at most every `max_age` s - a route run never pays the 30-day board read itself."""
    import time
    now = now or time.time()
    try:
        days = min(float(days), 3660.0)              # a huge window stays a real epoch range, never negative done_since
    except (TypeError, ValueError):
        days = 30.0
    try:
        if not force:
            doc = json.load(open(HIST_CACHE, encoding='utf-8'))
            # age AND window: a 7-day call must never answer from a 30-day cache (capella review 12-03, finding 2).
            # A stored 0 is a real window: None checks, never `or` (a falsy default would rebuild every call).
            built, stored = doc.get('built'), doc.get('days')
            if (built is not None and 0 <= now - float(built) < max_age
                    and stored is not None and float(stored) == float(days)):
                return list(doc.get('rows') or [])
    except (OSError, ValueError, TypeError):
        pass
    try:
        import agent_table as A
        board = A.src_board(fresh=True, done_since=now - days * 86400)
        rows = labelled_rows(board, days=days)
        tmp = HIST_CACHE + '.tmp'
        json.dump({'built': now, 'days': days, 'rows': rows}, open(tmp, 'w', encoding='utf-8'))
        os.replace(tmp, HIST_CACHE)
        return rows
    except ImportError:                                  # a lone copy: no history is a no-gate run
        return []
    except Exception as e:                               # noqa: BLE001 - named on stderr, never a silent no-gate
        print('route_gate: no history (%s: %s)' % (type(e).__name__, e), file=sys.stderr)
        return []


def seat_class(name):
    """'leader' | 'paid' | 'free' | 'other' - the gate only ever moves a row OUT of a free seat."""
    try:
        import agent_table as A
        fam = A.seat_family(str(name or ''))
    except Exception:                                    # noqa: BLE001 - a lone copy of this file still answers
        fam = None
    if fam == 'leaders':
        return 'leader'
    if str(name) in PAID_HELPERS:
        return 'paid'
    nm = str(name or '')
    if fam in FREE_FAMILIES or fam in ('opencode-go', 'nous') or nm in ('opencode-go', 'nous'):
        return 'free'
    if fam is None and (nm in ('opencode1', 'opencode2', 'opencode3', 'router1') or nm.startswith('phone')):
        return 'free'          # a lone copy (no agent_table): the known free seats by name, never a borrowed family
    return 'other'


def labelled_rows(board=None, scored_path=None, days=30.0, now=None):
    """[{seat, kind, pass, at, row, fleet}] sorted by at: the board's own verdicts (record_verdict on a done row)
    plus agent_scorecard's file. A void is skipped (never the seat's fault); a done row without a verdict is NOT a
    pass - it is unlabelled and stays out."""
    now = now or dt.datetime.now(dt.timezone.utc)
    cut = (now - dt.timedelta(days=float(days))).strftime('%Y-%m-%dT%H:%M:%SZ')
    out = {}
    for r in board or []:
        if str(r.get('status')) != 'done' or not r.get('assignee'):
            continue
        v = r.get('verdict') if isinstance(r.get('verdict'), dict) else None
        res = str((v or {}).get('result') or '').lower()
        at = str(r.get('done_at') or r.get('updated_at') or '')
        if res == 'void' or res not in ('pass', 'fail', 'error') or at < cut:
            continue
        out[str(r.get('id'))] = {'seat': str(r['assignee']), 'kind': str(r.get('kind') or 'build'),
                                 'pass': 1 if res == 'pass' else 0, 'at': at,
                                 'row': str(r.get('id')), 'fleet': str(r.get('fleet') or '')}
    try:
        rows, _sk = S.load_verdicts(scored_path or SCORED)
        for r in rows:
            if str(r.get('at') or '2000') >= cut:                      # the scorecard file stamps its own ISO times
                out['sc:' + r['seat'] + ':' + r['kind'] + ':' + r['at']] = {
                    'seat': r['seat'], 'kind': r['kind'], 'pass': r['pass'], 'at': r['at'], 'row': '', 'fleet': ''}
    except OSError:
        pass
    return sorted(out.values(), key=lambda r: (r['at'], r['seat']))


def _fittable(r):
    """a labelled row carries a usable signal for the gate fit: a numeric 'pass' or a verdict dict. A malformed
    row could only judge a seat with garbage, so it never fits (the self-leak guard's other half)."""
    p = r.get('pass')
    if isinstance(p, (int, float)) and not isinstance(p, bool) and math.isfinite(float(p)):
        return True
    return isinstance(r.get('verdict'), dict)


def gate_decision(seat, kind, history, act_at=ACT_AT, lead_below=LEAD_BELOW, before_at=None):
    """(action, detail) for ONE route: action in as-is|act|review|escalate. history is the labelled rows; only rows
    STRICTLY before `before_at` may fit - a row never judges itself (the row's own verdict is not evidence the router
    had when it routed it; capella review 12-03, the self-leak), and times are compared as UTC instants, never as
    text (a mixed offset or an epoch number would otherwise order wrongly). A paid seat or a lead is never gated, and
    neither is a seat outside the free fleet: the bar guards free picks only. An unmeasured cell (n < MIN_N) is as-is."""
    cls = seat_class(seat)
    if cls in ('paid', 'leader'):
        return 'as-is', {'why': 'a paid helper or a lead already holds it: the gate guards free picks', 'score': None}
    if cls != 'free':
        return 'as-is', {'why': 'not a free pick: the gate moves only measured free seats', 'score': None}
    fit_rows = [r for r in history if _fittable(r) and (before_at is None or _ts(r.get('at')) < _ts(before_at))]
    got = S.score(str(seat), str(kind), fit_rows, act_at=act_at, lead_below=lead_below)
    if got['n'] < MIN_N:
        return 'as-is', {'why': 'unmeasured (%d verdict(s) for this seat+kind < %d): the router stands'
                                % (got['n'], MIN_N), 'score': got['score'], 'n': got['n']}
    d = got['route']
    if d['route'] == 'act':
        return 'act', {'why': d['why'], 'score': got['score'], 'n': got['n']}
    if d['route'] == 'review':
        return 'review', {'why': d['why'], 'score': got['score'], 'n': got['n']}
    return 'escalate', {'why': d['why'], 'score': got['score'], 'n': got['n']}


def pick_for(action, row, table=None, rng=None):
    """the seat an action names: review -> a live paid helper (least loaded); escalate -> the lane's lead;
    None when no such seat is live (then the route stands)."""
    if action == 'review':
        if table is None:                               # offline replay: assume the helper bench is live
            return PAID_HELPERS[0]
        agents = {a.get('name'): a for a in (table or {}).get('agents') or []}
        dm = (table or {}).get('depth_max')           # present-but-None is unset: the default cap, never a TypeError
        dm = 4 if dm is None else dm
        live = [n for n in PAID_HELPERS if n in agents and agents[n].get('up', False)
                and (agents[n].get('depth') or 0) <= dm]
        if not live:
            return None
        live.sort(key=lambda n: ((agents[n].get('depth') or 0), n))
        return live[0]
    if action == 'escalate':
        fleet = str((row or {}).get('fleet') or '')
        return 'site' if fleet == 'site' else ('bot' if fleet == 'bot' else 'engine')
    return None


def apply_hook(out, rows_by_id, history, table=None, act_at=ACT_AT, lead_below=LEAD_BELOW, say=None):
    """the route --apply hook: [(row,(name,why))] -> the same list with a below-bar free pick replaced by the gate's
    seat. Never raises what it cannot fix: any seat it cannot name stands. Returns (out, moved) with moved
    [(row id, from, to, action, score, why)] for the printed line and the A/B log."""
    moved = []
    hist = list(history or [])
    new = []
    for r, pick in out:
        name, why = pick
        rid = str((r or {}).get('id') or '')
        act, d = gate_decision(name, str((r or {}).get('kind') or 'build'), hist, act_at, lead_below)
        to = pick_for(act, r, table) if act in ('review', 'escalate') and table is not None else None
        if to and to != name:
            new.append((r, (to, 'ROUTE-GATE %s: %s (was %s, P(pass)=%.3f n=%d)'
                                 % (act, d['why'], name, d['score'] or 0.0, d['n'] or 0))))
            moved.append((rid, name, to, act, d.get('score'), d['why']))
            if say:
                say('route-gate: %s moves %s -> %s (%s)' % (act, rid, to, d['why']))
        else:
            new.append((r, pick))
    return new, moved


def replay(history, act_at=ACT_AT, lead_below=LEAD_BELOW, paid_per_task=None, free_per_task=None):
    """the row's A/B numbers, time-consistent: walk the labelled rows oldest first; for each FREE-seat row ask the
    gate what it would have done using ONLY the verdicts delivered before that row closed; count the moves and the
    modelled pass share after (movers carry the receiver's own posterior on that kind; stayers keep the actual
    result, which is what really happened). -> the before/after dict."""
    rows = [r for r in (history or [])       # VERIFY-FIX t_261210092333eadac3 (codex_verify finding 1): only a
            if isinstance(r.get('pass'), (int, float)) and not isinstance(r.get('pass'), bool)
            and math.isfinite(float(r['pass']))]   # finite numeric pass is labelled evidence - a NaN/inf/str
    # pass used to poison the sums below and crash them; the mover fit got _fittable but this accounting (and
    # the gate call at the walk) still saw the raw rows
    before_paid = sum(1 for r in rows if seat_class(r['seat']) in ('paid', 'leader'))
    flips = []
    exp_pass_after, act_pass = 0.0, sum(r['pass'] for r in rows)
    key = lambda r, i: '%s#%d' % (r['row'] or ('%s@%s' % (r['seat'], r['at'])), i)   # indexed: distinct rows never collapse
    for _i, r in enumerate(rows):
        act, d = gate_decision(r['seat'], r['kind'], rows, act_at, lead_below, before_at=r['at'])
        to = pick_for(act, {'fleet': r.get('fleet') or ''}) if act in ('review', 'escalate') else None
        if to:
            # the mover's expected pass = the receiver's own posterior on this kind (fit on verdicts before the row;
            # seat_confidence shrinks an empty cell to the seat's rate, an empty seat to the 0.5 prior - honest)
            got = S.score(to, r['kind'], [x for x in rows if _fittable(x) and _ts(x.get('at')) < _ts(r.get('at'))])
            flips.append({'row': r['row'], 'key': key(r, _i), 'seat': r['seat'], 'to': to, 'action': act,
                          'score': round(d['score'], 4) if d.get('score') is not None else None,
                          'model_pass': round(got['score'], 4)})
            exp_pass_after += got['score']
        else:
            exp_pass_after += r['pass']
    n = len(rows) or 1
    # AUDIT-FIX finding 23 (T44): an empty label set has no pass rate to report - return None (unknown/N/A) instead of a
    # made-up 0.0% that prints as a real number (a real run on 0 labelled rows is not a 0% pass run).
    if not rows:
        return {'labelled': 0, 'actual_pass_pct': None, 'model_pass_after_pct': None,
                'paid_share_before': None, 'paid_share_after': None,
                'tokens_per_task_before': None, 'tokens_per_task_after': None, 'moves': []}
    # a None cost basis stays None: tokens/task is UNKNOWN, never a 0.0 that prints as a made-up number (finding 3)
    known = all(isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(float(x))
                for x in (paid_per_task, free_per_task))
    ppt, fpt = (paid_per_task or 0.0), (free_per_task or 0.0)
    share_before = before_paid / n
    final_seat = {key(r, i): r['seat'] for i, r in enumerate(rows)}
    for f in flips:
        final_seat[f['key']] = f['to']
    share_after = sum(1 for s in final_seat.values() if seat_class(s) in ('paid', 'leader')) / n
    return {'labelled': len(rows), 'actual_pass_pct': round(100.0 * act_pass / n, 1),
            'model_pass_after_pct': round(100.0 * exp_pass_after / n, 1),
            'paid_share_before': round(share_before, 3), 'paid_share_after': round(share_after, 3),
            'tokens_per_task_before': round(ppt * share_before + fpt * (1 - share_before), 1) if known else None,
            'tokens_per_task_after': round(ppt * share_after + fpt * (1 - share_after), 1) if known else None,
            'moves': flips}


def tokens_per_task(days=30):
    """(paid, free) tokens per task from the fleet's own 24 h readings: token_split's published agents (read+written
    per agent over the last 24 h) over the done rows each class closed in `days` (per-day task rate). A class with
    no burn or no tasks reads None, never a guessed number. Unreadable artifacts return None, never a guess."""
    board_tasks = {}
    try:                                        # VERIFY-FIX t_261210092333eadac3 (codex_verify finding 2): the
        _d = float(days)                        # window is clamped ONCE here - finite, >= 0, <= 3660 exactly as
    except (TypeError, ValueError):             # load_history (:80) - and that clamped value is what
        _d = 0.0                                # done_since and both window_days returns report (the raw
    if not math.isfinite(_d) or _d < 0:         # argument used to echo back as inf/1e9 while bases were None)
        _d = 0.0
    _d = min(_d, 3660.0)
    try:
        import time
        import agent_table as A
        board = A.src_board(done_since=time.time() - _d * 86400)
        for r in board:
            if str(r.get('status')) == 'done' and r.get('assignee'):
                board_tasks[str(r['assignee'])] = board_tasks.get(str(r['assignee']), 0) + 1
    except Exception:                                    # noqa: BLE001
        pass
    paid_tok, free_tok = 0, 0
    try:
        import subprocess
        # read as OURSELVES (the seat running this; the token-split artifact is engine's lane): a hard-coded
        # foreign seat name is a borrowed identity (capella review 12-03, finding 4)
        as_seat = os.environ.get('B4L_SEAT') or 'engine'
        out = subprocess.run([sys.executable, '-X', 'utf8', '-B',
                              os.path.expanduser('~/B4L_CommandCenter/cc.py'), 'read', '--as', as_seat,
                              'engine/current/data/token-split.json'],
                             capture_output=True, text=True, timeout=90).stdout
        doc = json.loads(out[out.index('{'):])
        per_agent = {str(a.get('id')): (int(a.get('read') or 0) + int(a.get('written') or 0), bool(a.get('paid')))
                     for a in doc.get('agents') or []}
        for name, (tok, paid) in per_agent.items():
            if paid:
                paid_tok += tok
            else:
                free_tok += tok
        paid_tasks = sum(c for name, c in board_tasks.items() if seat_class(name) in ('paid', 'leader'))
        free_tasks = sum(c for name, c in board_tasks.items() if seat_class(name) == 'free')
        ppt = round(paid_tok / max(paid_tasks / _d, 1e-9), 1) if paid_tasks and paid_tok and _d > 0 else None
        fpt = round(free_tok / max(free_tasks / _d, 1e-9), 1) if free_tasks and free_tok and _d > 0 else None
        return {'paid_per_task_24h_basis': ppt, 'free_per_task_24h_basis': fpt, 'window_days': _d,
                'paid_tasks_window': paid_tasks, 'free_tasks_window': free_tasks,
                'paid_tokens_24h': paid_tok, 'free_tokens_24h': free_tok}
    except Exception:                                    # noqa: BLE001 - a missing artifact is named, not guessed
        return {'paid_per_task_24h_basis': None, 'free_per_task_24h_basis': None, 'window_days': _d,
                'error': 'token-split.json unread'}


def selftest():
    checks = []

    def chk(name, ok):
        checks.append((name, bool(ok)))

    mk = lambda seat, kind, p, at: {'seat': seat, 'kind': kind, 'pass': p, 'at': at, 'row': seat + at, 'fleet': 'engine'}
    hist = ([mk('lyra', 'build', 1, '2026-11-%02dT00:00:00Z' % (i + 1)) for i in range(2)]
            + [mk('lyra', 'build', 0, '2026-11-%02dT00:00:00Z' % (i + 3)) for i in range(2)]
            + [mk('orion', 'build', 0, '2026-11-%02dT00:00:00Z' % (i + 1)) for i in range(3)]
            + [mk('orion', 'build', 1, '2026-11-04T00:00:00Z')]
            + [mk('vega', 'build', 1, '2026-11-%02dT00:00:00Z' % (i + 1)) for i in range(6)])
    act, d = gate_decision('orion', 'build', hist)
    chk('a 1/4 free seat escalates (score %s < 0.5)' % round(d['score'], 3), act == 'escalate' and d['n'] == 4)
    act, d = gate_decision('lyra', 'build', hist)
    chk('a 2/4 free seat reviews (0.5 <= score < 0.8)', act == 'review')
    act, d = gate_decision('vega', 'build', hist)
    chk('a 6/6 free seat acts unchanged', act == 'act')
    act, d = gate_decision('vega', 'build', hist[:4])
    chk('unmeasured FREE cell (0 verdicts) is AS-IS, never a gate', act == 'as-is' and 'unmeasured' in d['why'])
    act, d = gate_decision('mira', 'build', hist)
    chk('a non-free (other) seat is never gated, even all-failed', act == 'as-is' and 'free' in d['why'].lower())
    act, d = gate_decision('atlas', 'build', hist)
    chk('a paid helper is never gated', act == 'as-is' and 'paid helper' in d['why'])
    act, d = gate_decision('lyra', 'build', hist[:2])
    chk('a 2-row cell is below MIN_N: as-is', act == 'as-is')
    # time consistency: a row at 2026-11-01 sees no verdict from 2026-11-03
    act, d = gate_decision('lyra', 'build', hist, before_at='2026-11-01T12:00:00Z')
    chk('a gate at T uses only verdicts before T', act == 'as-is')
    table = {'agents': [{'name': 'atlas', 'up': True, 'depth': 2}, {'name': 'forge', 'up': True, 'depth': 1},
                        {'name': 'polaris', 'up': False, 'depth': 0}], 'depth_max': 4}
    chk('review names the least-loaded live paid helper', pick_for('review', {}, table) == 'forge')
    chk('escalate names the lane lead', pick_for('escalate', {'fleet': 'site'}) == 'site'
        and pick_for('escalate', {'fleet': 'engine'}) == 'engine')
    dead = {'agents': [{'name': 'polaris', 'up': False}], 'depth_max': 4}
    chk('no live paid helper: the route stands (None)', pick_for('review', {}, dead) is None)
    row = {'id': 't_x', 'kind': 'build', 'fleet': 'engine'}
    out, moved = apply_hook([(row, ('lyra', 'ranked first'))], {'t_x': row}, hist, table)
    chk('apply_hook moves a below-bar free pick to a paid helper', out[0][1][0] == 'forge'
        and moved and moved[0][0] == 't_x' and moved[0][3] in ('review', 'escalate'))
    out, moved = apply_hook([(row, ('vega', 'ranked first'))], {'t_x': row}, hist, table)
    chk('apply_hook leaves an above-bar free pick alone', out[0][1][0] == 'vega' and not moved)
    rep = replay(hist + [mk('atlas', 'build', 1, '2026-11-10T00:00:00Z')], paid_per_task=100.0, free_per_task=1.0)
    chk('replay is time-consistent and moves only measured free seats',
        all(m['seat'] not in ('atlas', 'mira') for m in rep['moves']) and rep['labelled'] == 15
        and rep['paid_share_after'] >= rep['paid_share_before'])
    names = [n for n, ok in checks if not ok]
    print('ROUTE-GATE SELFTEST: %d of %d' % (len(checks) - len(names), len(checks)))
    for nm in names:
        print('  FAILED: %s' % nm)
    return 1 if names else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description='gate the router by seat_confidence (SEAT-CONFIDENCE-ROUTE)')
    ap.add_argument('cmd', nargs='?', default='report', choices=['report', 'check', 'board'])
    ap.add_argument('--days', type=float, default=30.0)
    ap.add_argument('--seat')
    ap.add_argument('--kind')
    ap.add_argument('--act-at', type=float, default=ACT_AT)
    ap.add_argument('--lead-below', type=float, default=LEAD_BELOW)
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not math.isfinite(a.days) or a.days <= 0:
        ap.error('--days must be a positive finite number')
    if not math.isfinite(a.act_at) or not math.isfinite(a.lead_below):
        ap.error('--act-at and --lead-below must be finite numbers')
    hist = load_history(days=a.days, force=(a.cmd == 'board'))
    if a.cmd == 'board':
        print(json.dumps(hist if a.json else {'labelled': len(hist),
                                              'by_seat': sorted({h['seat'] for h in hist})}, indent=1))
        return 0
    if a.cmd == 'check':
        if not a.seat or not a.kind:
            ap.error('check needs --seat and --kind')
        act, d = gate_decision(a.seat, a.kind, hist, a.act_at, a.lead_below)
        to = pick_for(act, {'fleet': 'engine'}) if act in ('review', 'escalate') else None
        if a.json:
            print(json.dumps({'seat': a.seat, 'kind': a.kind, 'action': act, 'to': to, 'why': d['why'],
                              'score': d.get('score'), 'n': d.get('n')}))
            return 0
        print('%s: %s%s | %s' % (a.seat, act.upper(), (' -> ' + to) if to else '',
                                 d['why'] + ('' if d.get('score') is None else ' | P(pass)=%.3f n=%d'
                                             % (d['score'], d.get('n') or 0))))
        return 0
    cost = tokens_per_task(a.days)
    rep = replay(hist, a.act_at, a.lead_below,
                 paid_per_task=cost.get('paid_per_task_24h_basis'),
                 free_per_task=cost.get('free_per_task_24h_basis'))
    if a.json:
        print(json.dumps({'replay': rep, 'cost': cost}, indent=1))
        return 0
    print('labelled rows (%.0f d): %d | actual pass %s%% -> model pass after %s%%'
          % (a.days, rep['labelled'], rep['actual_pass_pct'], rep['model_pass_after_pct']))
    tt = ('unknown' if rep['tokens_per_task_before'] is None or rep['tokens_per_task_after'] is None
          else '%.1f -> %.1f' % (rep['tokens_per_task_before'], rep['tokens_per_task_after']))
    print('paid share %.3f -> %.3f | tokens/task %s (paid basis %s, free basis %s)'
          % (rep['paid_share_before'], rep['paid_share_after'], tt,
             cost.get('paid_per_task_24h_basis'), cost.get('free_per_task_24h_basis')))
    print('moves: %d' % len(rep['moves']))
    for m in rep['moves'][:12]:
        print('  %-6s %s -> %-8s (%s P(pass)=%s)' % (m['seat'], m['row'], m['to'], m['action'], m['score']))
    if len(rep['moves']) > 12:
        print('  ... %d more' % (len(rep['moves']) - 12))
    return 0


if __name__ == '__main__':
    sys.exit(main())
