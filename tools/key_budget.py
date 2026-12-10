#!/usr/bin/env python3
"""key_budget.py - size the free fleet's keys by the calls they take an hour, not by seat count (engine, 2026-11-01; goal FLEET-ENDLESS rule 1).

The live room table gives each seat its call times (`calls_45`, unix seconds). A seat's rate is its calls over the span those calls cover (at least 45 minutes,
so a seat with 10 calls in 40 seconds is not read as 900 calls an hour). A key's load is the sum of its seats' rates. The cap is known only for OpenCode
(about 350 calls an hour per key, measured 10-30: 6 seats on a key were fine, 13 seats gave 0 working at 762 calls an hour); other providers are reported
without a cap until their limit is measured.

This tool only reports. It does not move a seat. `fleet_queue.capacities` still uses KEY_SEATS until the report has been checked against a measured run.

    python tools/key_budget.py                 read the live runners 0, 1, 2 and print one line per key
    python tools/key_budget.py --sample        the same, and append one line per key to ~/B4L/agents/engine/key_samples.jsonl (with the seats cooling),
                                               so a cap can be read from the series once the rate limits show in it
    python tools/key_budget.py --api [YYYY-MM-DD]   API requests per key on a UTC day from the box usage files (the unit the caps are in)
    python tools/key_budget.py --selftest
"""
import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fleet_kept import KEPT  # noqa: E402 (the one list of kept runners: tools/fleet_kept.py)
import day_cap as DC  # noqa: E402 (DAY-CAP-RULE: the one day-cap predicate; OpenRouter's day binds only ':free' ids)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
CAP_PER_KEY = {'opencode': 350.0}      # calls an hour one key takes; add a provider here once its limit is measured
MIN_WINDOW_S = 2700.0                  # 45 minutes: the least window a seat's rate is read over


def seat_rate(agent):
    """calls an hour of one seat from its call times (0.0 for a seat with no calls)"""
    calls = agent.get('calls_45') or []
    if not calls:
        return 0.0
    span = max(max(calls) - min(calls), MIN_WINDOW_S)
    return len(calls) * 3600.0 / span


def budget(agents):
    """{key: {'provider', 'seats', 'calls_h', 'mean_seat', 'cap', 'util', 'max_seats', 'models'}} for every key the agents use"""
    by = {}
    for a in agents:
        k = a.get('key') or '?'
        d = by.setdefault(k, {'provider': a.get('provider'), 'seats': 0, 'calls_h': 0.0, 'models': set()})
        if not d['provider']:                     # AUDIT-FIX 19: the bucket's provider is the first one GIVEN, not the first agent's (a row without one hid the key's own)
            d['provider'] = a.get('provider')
        d['seats'] += 1
        d['calls_h'] += seat_rate(a)
        d['models'].add(a.get('model') or '?')
    out = {}
    for k, d in by.items():
        cap = CAP_PER_KEY.get(d['provider'])
        mean = d['calls_h'] / d['seats']
        out[k] = {'provider': d['provider'], 'seats': d['seats'], 'calls_h': round(d['calls_h'], 1), 'mean_seat': round(mean, 1), 'cap': cap,
                  'util': round(d['calls_h'] / cap, 2) if cap else None, 'max_seats': int(cap / mean + 1e-9) if cap and mean > 0 else None,   # not `//`: float floor division drops a seat (1 // 0.1 is 9.0 while 1 / 0.1 is 10.0)
                  'models': sorted(d['models'])}
    return out


def read_live():
    import fleet_queue as F
    agents = []
    for r in KEPT:
        room = F.cc_read('room-r%s' % r)
        if isinstance(room, dict):
            room_agents = room.get('agents')
            if isinstance(room_agents, list):
                agents += room_agents
    return agents


def report(rows):
    lines = []
    for k in sorted(rows):
        d = rows[k]
        cap = ('cap %d/h util %.2f, seats for the cap %s' % (CAP_PER_KEY[d['provider']], d['util'], d['max_seats'])) if d['cap'] is not None else 'no cap measured'
        lines.append('%-14s %-10s seats %2d  calls/h %7.1f  per seat %6.1f  %s  models %d' % (k, d['provider'], d['seats'], d['calls_h'], d['mean_seat'], cap, len(d['models'])))
    return '\n'.join(lines)


def selftest():
    quiet = {'provider': 'opencode', 'key': 'OC_A', 'model': 'm1', 'calls_45': []}
    busy = {'provider': 'opencode', 'key': 'OC_A', 'model': 'm2', 'calls_45': [0, 1800]}        # 2 calls over the 45-minute floor: 2 * 3600 / 2700
    assert abs(seat_rate(busy) - 2 * 3600 / 2700) < 1e-9 and seat_rate(quiet) == 0.0
    fast = {'calls_45': list(range(0, 40, 4))}                                                    # 10 calls in 36 s: read over the floor, not 1000 an hour
    assert seat_rate(fast) == 10 * 3600 / 2700
    rows = budget([quiet, busy, dict(busy, key='OR_B', provider='openrouter')])
    assert rows['OC_A']['seats'] == 2 and rows['OC_A']['models'] == ['m1', 'm2'] and rows['OC_A']['cap'] == 350.0
    assert rows['OR_B']['cap'] is None and rows['OR_B']['util'] is None and rows['OR_B']['max_seats'] is None
    hot = [{'provider': 'opencode', 'key': 'OC_H', 'model': 'x', 'calls_45': list(range(0, 2700, 6))}] * 13     # 13 seats at 600 an hour each
    h = budget(hot)['OC_H']
    assert h['seats'] == 13 and h['max_seats'] == int(350 / 600 + 1e-9) == 0 and h['util'] > 1
    sr = sample_rows([quiet, dict(busy, cooling_until='00:10Z'), dict(busy, key='OR_B', provider='openrouter', state='stopped')])
    assert [r['cooling'] for r in sr] == [1, 1] and sr[0]['key'] == 'OC_A' and sr[0]['seats'] == 2, sr     # OC_A: one cooling seat; OR_B: one stopped seat
    pa = {'a1': {'2026-10-31': 300, '2026-10-30': 900}, 'a2': {'2026-10-31': 50}, 'ghost': {'2026-10-31': 999}}
    ak = {'a1': 'OR_X', 'a2': 'OR_X'}
    assert api_by_key(pa, ak, '2026-10-31') == {'OR_X': 350} and api_by_key(pa, ak, '2026-10-30') == {'OR_X': 900} and api_by_key(pa, ak, '2026-10-29') == {}
    rm = {'engine_free03': ('VERCEL_AI_GATEWAY_KEY', {'nvidia/x': 'VERCEL_AI_GATEWAY_KEY', 'openrouter/free': 'OR_KEY_A1'})}
    pm = {('engine_free03', 'openrouter/free', '2026-10-31'): 900, ('engine_free03', 'nvidia/x', '2026-10-31'): 40, ('engine_free03', 'unlisted/m', '2026-10-31'): 5}
    assert api_by_key_roster(pm, rm, '2026-10-31') == {'OR_KEY_A1': 900, 'VERCEL_AI_GATEWAY_KEY': 40, 'unmatched': 5} and api_by_key_roster(pm, {}, '2026-10-31') == {}
    assert provider_of('OR_KEY_A1') == 'openrouter' and provider_of('VERCEL_AI_GATEWAY_KEY') == 'vercel' and provider_of('X') == '?'
    assert with_zero_keys({'OR_KEY_A1': 5}, ['OR_KEY_A1', 'OR_KEY_A3', None]) == {'OR_KEY_A1': 5, 'OR_KEY_A3': 0}
    assert close_mark(950, 1000).startswith('  CLOSE') and close_mark(500, 1000) == '' and close_mark(899, 1000) == ''
    print('KEY_BUDGET SELFTEST: 7 of 7')
    return 0


SAMPLES = os.path.expanduser('~/B4L/agents/engine/key_samples.jsonl')


def sample_rows(agents):
    """one dict per key for the series: calls an hour, seats, and seats cooling or stopped now (the rate-limit signal in the live table)"""
    import time
    now = time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime())
    cool = {}
    for a in agents:
        cooling_until = a.get('cooling_until')
        is_cooling_until = False
        if cooling_until:
            try:
                cu = float(cooling_until)
                is_cooling_until = cu > time.time()   # AUDIT-FIX 4/20: a POSITIVE epoch alone is not cooling - an expired one is not
            except (TypeError, ValueError):
                # a clock-time string like "00:10Z" is a valid cooling marker
                is_cooling_until = True
        if is_cooling_until or a.get('state') in ('cooling', 'stopped'):
            k = a.get('key') or '?'
            cool[k] = cool.get(k, 0) + 1
    return [{'ts': now, 'key': k, 'provider': d['provider'], 'seats': d['seats'], 'calls_h': d['calls_h'], 'cooling': cool.get(k, 0)}
            for k, d in sorted(budget(agents).items())]


API_CAP_PER_DAY = {'openrouter': 1000.0}     # documented: 1000 free requests a day per account (or_keys_alive.py header);
#                                              DAY-CAP-RULE (12-08): on its ':free' ids only - api_report counts those apart
API_CAP_PER_HOUR = {'opencode': 350.0}       # measured 10-30 (per key, per hour)


def roster_map(path):
    """{agent: (primary key, {model: key})} from a room roster: agent = engine_<word><runner><slot>; the models of its primary and fallbacks"""
    d = json.load(open(path, encoding='utf-8'))
    out = {}
    for r, slots in (d.get('runners') or {}).items():
        for i, sl in enumerate(slots, start=1):
            pairs = {}
            for e in [sl] + list(sl.get('fallback') or []):
                pairs.setdefault(e.get('model'), e.get('key'))
            out['engine_%s%02d' % (sl.get('word'), int(r) * 10 + i)] = (sl.get('key'), pairs)
    return out


ROSTERS = [os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane', n) for n in ('ai_fleet.json',)]


def api_by_key_roster(per_agent_model_day, roster, day, only=None):
    """{key: API requests on day}: each request goes to the key its agent's roster slot lists for its model; an unlisted model goes to 'unmatched'.
    only(key, model): count a request only when it says True (DAY-CAP-RULE: api_report counts the calls a daily cap binds apart)"""
    out = {}
    for (agent, model, d), n in per_agent_model_day.items():
        if d != day or agent not in roster:
            continue
        primary, pairs = roster[agent]
        k = pairs.get(model) or 'unmatched'          # a model the slot never lists is not guessed onto its primary key
        if only is not None and not only(k, model):
            continue
        out[k] = out.get(k, 0) + int(n)
    return out


def api_by_key(per_agent_day, agent_key, day):
    """{key: API requests on `day`} from {agent: {day: requests}} (the usage files, per start's api_calls) and {agent: key} (the live table)"""
    out = {}
    for agent, days in per_agent_day.items():
        k = agent_key.get(agent)
        if not k or day not in days:              # AUDIT-FIX 9: '' is no key either (it counted under a phantom '')
            continue
        out[k] = out.get(k, 0) + int(days[day])
    return out


def read_box_usage():
    """{agent: {UTC day: API requests}} summed over the box's room usage files (one ssh call; numbers only, no keys)"""
    import subprocess
    code = ("import json,glob,os,collections\n"
            "t=collections.defaultdict(lambda: collections.Counter())\n"
            "for f in glob.glob(os.path.expanduser('~/engine_loop/loop2/rooms/*/rooms-r*/usage/*.jsonl')):\n"
            "    for ln in open(f,encoding='utf-8',errors='replace'):\n"
            "        try: r=json.loads(ln)\n"
            "        except ValueError: continue\n"
            "        t[r.get('agent') or '?'][str(r.get('at',''))[:10]]+=int(r.get('api_calls') or 0)\n"
            "print(json.dumps({a:dict(d) for a,d in t.items()}))\n")
    r = subprocess.run(['ssh', '-o', 'ConnectTimeout=20', 'vultr', 'python3', '-'], input=code, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=240,
                       **({'creationflags': 0x08000000} if os.name == 'nt' else {}))
    return json.loads(r.stdout) if r.stdout.strip().startswith('{') else {}


def read_box_usage_models():
    """{(agent, model, UTC day): API requests} over the box's room usage files (one ssh call; numbers only)"""
    import subprocess
    code = "import json,glob,os,collections\nt=collections.Counter()\nfor f in glob.glob(os.path.expanduser('~/engine_loop/loop2/rooms/*/rooms-r*/usage/*.jsonl')):\n    for ln in open(f,encoding='utf-8',errors='replace'):\n        try: r=json.loads(ln)\n        except ValueError: continue\n        t[(r.get('agent') or '?', r.get('model') or '?', str(r.get('at',''))[:10])]+=int(r.get('api_calls') or 0)\nprint(json.dumps([[a,m,d,n] for (a,m,d),n in t.items()]))\n"
    r = subprocess.run(['ssh', '-o', 'ConnectTimeout=20', 'vultr', 'python3', '-'], input=code, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=300,
                       **({'creationflags': 0x08000000} if os.name == 'nt' else {}))
    rows = json.loads(r.stdout) if r.stdout.strip().startswith('[') else []
    return {(a, m, d): n for a, m, d, n in rows}


KEY_PROVIDER = (('OR_', 'openrouter'), ('VERCEL_', 'vercel'), ('OC_', 'opencode'), ('NOUS_', 'nous'), ('ORCA_', 'orca'), ('NVIDIA_', 'nvidia'))


def provider_of(key):
    return next((p for pre, p in KEY_PROVIDER if str(key).startswith(pre)), '?')


def close_mark(requests, cap):
    """'' below 90 percent of a daily cap, else the line that tells the leader to close the key in the roster (closed_keys)"""
    return '  CLOSE: at 90 percent, add it to closed_keys in the roster' if requests >= 0.9 * cap else ''


def with_zero_keys(per, keys):
    """per plus every key in `keys` with no request on the day (0): a key with no traffic reads 0, not as missing"""
    out = dict(per)
    for k in keys:
        if k:
            out.setdefault(k, 0)
    return out


def api_report(day):
    """one line per key: API requests on `day` against its cap (per day for OpenRouter, per hour for OpenCode)"""
    agents = read_live()
    roster = {}
    for path in ROSTERS:
        try:
            roster.update(roster_map(path))
        except (OSError, ValueError):
            continue
    capped = None                                                      # DAY-CAP-RULE: {key: requests a day cap binds}, None = no split known
    if roster:
        usage = read_box_usage_models()
        per = api_by_key_roster(usage, roster, day)     # 11-01 (X60): by the roster slot and model of each request
        # DAY-CAP-RULE (the admin 12-08): OpenRouter's 1,000 a day counts only its ':free' ids (tools/day_cap.py); a stealth
        # route's calls (stealth/tinsel-alpha: price 0, no ':free') are counted on their own line, with no cap and no CLOSE
        capped = api_by_key_roster(usage, roster, day, only=lambda k, m: DC.day_capped(provider_of(k), m))
    else:
        agent_key = {a.get('agent'): a.get('key') for a in agents}
        per = api_by_key(read_box_usage(), agent_key, day)
    if roster:
        per = with_zero_keys(per, [v[0] for v in roster.values()] + [k for v in roster.values() for k in v[1].values()])   # 11-01: A3 read as missing
    prov = {a.get('key'): a.get('provider') for a in agents}
    prov.update({k: provider_of(k) for k in per if k not in prov})
    lines = []
    for k in sorted(per):
        p = prov.get(k)
        if p in API_CAP_PER_DAY:
            n = per[k] if capped is None else int(capped.get(k, 0))     # DAY-CAP-RULE: only what the day cap binds counts
            mark = close_mark(n, API_CAP_PER_DAY[p])                                                                                # 11-01 (X71)
            split = '' if capped is None else '  (%d on :free ids against the cap; %d stealth / priced 0: no daily cap)' % (n, per[k] - n)
            lines.append('%-22s %-10s %6d requests on %s  cap %d a day  util %.2f%s%s' % (k, p, per[k], day, API_CAP_PER_DAY[p], n / API_CAP_PER_DAY[p], split, mark))
        elif p in API_CAP_PER_HOUR:
            lines.append('%-22s %-10s %6d requests on %s  %.0f an hour  cap %d an hour  util %.2f' % (k, p, per[k], day, per[k] / 24.0, API_CAP_PER_HOUR[p], per[k] / 24.0 / API_CAP_PER_HOUR[p]))
        else:
            lines.append('%-22s %-10s %6d requests on %s  no cap measured' % (k, p, per[k], day))
    return '\n'.join(lines) if lines else 'no requests on %s (the live table and the usage files share no agent)' % day


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['--api']:
        day = argv[1] if len(argv) > 1 else __import__('time').strftime('%Y-%m-%d', __import__('time').gmtime())
        print(api_report(day))
        return 0
    if argv[:1] == ['--sample']:
        agents = read_live()
        rows = sample_rows(agents)
        with open(SAMPLES, 'a', encoding='utf-8') as f:
            for r in rows:
                f.write(json.dumps(r) + '\n')
        print(report(budget(agents)))
        return 0
    if argv[:1]:
        print(__doc__)
        return 2
    print(report(budget(read_live())))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
