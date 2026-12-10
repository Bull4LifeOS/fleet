"""fleet_budget - the free fleet's API budget per key and per seat, from the live runners (engine, 2026-11-01).

Each key is held to 80 percent of its cap, so one burst does not stop every seat on it:
  OpenCode     no cap: the 10-30 line of 350 an hour was wrong. The request meter's 8 days (10-25..11-02) hold 53k-71k
               calls a key, at most 0.8 percent of samples limited, clean hours of 3,180-4,318 (engine 11-02); watched
  OpenRouter   1000 a day per account (documented) for its ':free' models; held as 1000/24 an hour. A key whose seats run
               no ':free' model is watched: the stealth crouton-alpha lanes carried 16,404 calls on OR_KEY_A1 by 05:26Z
               11-05 (best hour 7,295) with no 429 (engine 11-05, opencode1's A107 read "3 seats fit of 31")
  Vercel       no cap of ours: the 1,500-a-day 'tripwire' was invented here and wrongly called the admin's (the admin 11-02: "we
               were testing the limits of the keys.. so if 8634 pass why limit it to 1500?"); 8,634 calls passed on 11-02; watched
  other keys   no cap measured: watched, never moved by this tool
The seats' call rates come from key_budget.read_live(). The tool only reports and advises; it never moves a seat or closes
a key (closing a key is the admin's call, and fleet_queue reads closed_keys).
The hourly check's counts come from site's agent_calls.json and the door's sleeps (11-30, REQUEST-METER-REVIVE); the room
runners' request meter and proving day stopped on 11-23 and are history only (--measure).

    python tools/fleet_budget.py            the live budget, one line per key, with the action
    python tools/fleet_budget.py --selftest
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fleet_kept import KEPT  # noqa: E402 (the one list of kept runners: tools/fleet_kept.py)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import proving_day as PD  # noqa: E402 (one reading of a seat's end note: proving_day.cap_hold)
import day_cap as DC  # noqa: E402 (DAY-CAP-RULE: the one day-cap predicate; OpenRouter's day binds only ':free' ids)

SAFE = 0.8
HOUR_CAP = {}                   # 11-02: OpenCode's 350 an hour was 10x under what its keys took cleanly (see above)
DAY_CAP = {'openrouter': 1000.0}     # OpenRouter's own documented free limit, not ours: its ':free' ids only (DAY-CAP-RULE, capped_models)


def limits(provider):
    """(calls an hour the key is held to, label), or (None, label) when no cap is measured"""
    if provider in HOUR_CAP:
        return HOUR_CAP[provider], 'an hour'
    if provider in DAY_CAP:
        return DAY_CAP[provider] / 24.0, 'an hour (%.0f a day spread over 24 hours)' % DAY_CAP[provider]   # 11-02: it read '50 a day' for 50 an hour
    return None, 'not measured'


def capped_models(row, provider):
    """False when OpenRouter's documented cap cannot apply: the key's seats run no model a day cap binds (11-05: crouton-alpha;
    DAY-CAP-RULE, the admin 12-08: the one predicate, tools/day_cap.py - its ':free' ids and the 'openrouter/free' pool alias)"""
    models = row.get('models')
    return not (provider == 'openrouter' and models and not any(DC.day_capped(provider, m) for m in models))


def advise(row, provider):
    """the action for one key, from its live row (key_budget.budget()) and its provider"""
    cap, _ = limits(provider)
    if cap is not None and not capped_models(row, provider):
        return 'watch only: no :free model on this key (the documented OpenRouter cap is for :free models); no 429 measured'
    if cap is None:
        return 'watch only: no cap measured'
    safe = cap * SAFE
    if row['calls_h'] <= safe:
        return 'ok: %.0f of %.0f safe calls an hour' % (row['calls_h'], safe)
    fit = int(safe // row['mean_seat']) if row['mean_seat'] > 0 else row['seats']
    line = 'over: %.0f calls an hour against %.0f safe; seats that fit %d of %d; move %d to a key with room' % (
        row['calls_h'], safe, fit, row['seats'], max(0, row['seats'] - fit))
    return line


def report(rows):
    lines = []
    for k in sorted(rows):
        r = rows[k]
        cap, label = limits(r['provider'])
        head = '%-22s %-10s seats %2d  calls/h %7.1f  per seat %6.1f  held to %s %s' % (
            k, r['provider'], r['seats'], r['calls_h'], r['mean_seat'],
            ('%.0f' % (cap * SAFE)) if cap else '-', label)
        lines.append(head)
        lines.append('    -> ' + advise(r, r['provider']))
    return lines


def day_hour_rates(day=None):
    """{key: calls an hour so far today} from the box's request counts (key_budget --api), the number the caps are in.
    A 45-minute burst reads several times higher than this, so the decision uses this and the burst is shown beside it."""
    import datetime, re, subprocess
    now = datetime.datetime.now(datetime.timezone.utc)
    day = day or now.strftime('%Y-%m-%d')
    elapsed = max(now.hour + now.minute / 60.0, 1.0)
    out = subprocess.run([sys.executable, '-X', 'utf8', '-B', os.path.join(ROOT, 'tools', 'key_budget.py'), '--api', day],
                         capture_output=True, text=True, timeout=240).stdout
    rates = {}
    for line in out.splitlines():
        m = re.match(r'^(\S+)\s+\S+\s+(\d+) requests on ', line)
        if m:
            rates[m.group(1)] = int(m.group(2)) / elapsed
    return rates


def roster_keys(path=None):
    """{key: {'provider', 'seats'}} from the AI fleet's one roster (compute/fleet_kit/room_lane/ai_fleet.json), every runner"""
    import json
    path = path or os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane', 'ai_fleet.json')
    try:
        doc = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    out = {}
    for seats in (doc.get('runners') or {}).values():
        for s in seats or []:
            k = s.get('key') if isinstance(s, dict) else None
            if k:
                row = out.setdefault(k, {'provider': s.get('provider') or '', 'seats': 0})
                row['seats'] += 1
    return out


def live_agents(max_age_min=5.0):
    """the seats of the windows that are running now: a table from a window that has ended, or one older than
    max_age_min, is not live and its seats are left out (their last call times are old, and they count as load).
    A window exactly max_age_min old is still live: `>`, not `>=` (the boundary is pinned by the fold kill test,
    tools/test_kill_fleet_budget_fold.py: test_exact_boundary_is_included_kills_ge_mutant)"""
    import datetime
    import fleet_queue as F
    agents, now = [], datetime.datetime.now(datetime.timezone.utc)
    for r in KEPT:
        d = F.cc_read('room-r%s' % r) or {}
        if d.get('state') != 'running':
            continue
        try:
            at = datetime.datetime.strptime(d.get('at') or '', '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=datetime.timezone.utc)
        except ValueError:
            continue
        if (now - at).total_seconds() / 60.0 > max_age_min:
            continue
        agents += d.get('agents') or []
    return agents


# AMMO (engine 11-29 ~5:4x PM local; the admin: "how much ammo and power we have per provider per account, and when to retry
# the rate-limited ones ... fall back to the unlimited/stealth/preview models when most hit their daily limits"). This file's
# budget read the room runners' request meter (router_home/request_meter.jsonl), and that meter's writer stopped with the
# runners: its last sample is 11-23 19:04Z. The fleet now calls through two places that are both counted: the phones' door
# (site/current/data/door-tries.json `by_key`: per door key label, 24 h, with DOOR-RATE-SLEEP's asleep_until) and the seats
# (agent_calls.json: requests per seat, provider and key NAME). `--ammo` joins them per provider:
#   EMPTY every door key of the provider asleep (retry at the earliest asleep_until) | DEAD tried, no ok answer, no seat calls
#   LOW   a key asleep, or over AMMO_LOW_SHARE of its door tries rate-limited       | OK   otherwise
# A rate-limited key shows its OBSERVED ceiling (the ok answers before its limit in the window: a measured lower bound), and
# DAY_CAP's documented limits stay the only stated caps. The fleet line says FALLBACK when over half the tried providers are
# EMPTY or DEAD, and names what to lead with: the burn list (router_home/census/burn.json), then the OK providers.
AMMO_DOOR_REL = 'site/current/data/door-tries.json'
AMMO_LOW_SHARE = 0.10
# FREE-BASELINE (engine 12-01; the admin 11-30: "it would be super good if you will have a base line so you will know how much
# you should use per provider per day.. after all they are free so if we dont use them every day we wasting what we been
# giving for free"). Each provider's documented FREE capacity a day, in its own unit and scope, read 12-01 ~05Z from the
# provider's own pages (src): ammo_table sets the measured answers of the last 24 h against it. 'scope' is what the cap is
# counted on: a provider's keys may share one account or project, so cap_day_max = per-scope cap x the keys we hold is an
# UPPER bound, never a promise. None = no free cap is published (the paid tiers, the unmetered free models).
FREE_DAY = {
    'openrouter': {'cap': 1000, 'unit': 'requests', 'scope': 'account', 'note': 'one pool for every :free model; 50 if the '
                   'account bought under 10 credits; 20 a minute; resets 00:00 UTC; live: GET /api/v1/key free_model_daily_requests',
                   'src': 'https://openrouter.ai/docs/api-reference/limits'},
    'nvidia': {'cap': 57600, 'unit': 'requests', 'scope': 'account', 'note': '40 a minute per account shared by its keys and '
               'models, no day cap published (40 x 1440)', 'src': 'https://forums.developer.nvidia.com (moderator, 2026-05-30)'},
    'google': {'cap': 15400, 'unit': 'requests', 'scope': 'project', 'note': 'per project PER MODEL: gemma-4-31b-it 14,400 '
               '(30 a minute, 16k input tokens a minute), gemini flash-lite 500, flash 20; resets 00:00 Pacific',
               'src': 'https://ai.google.dev/gemini-api/docs/rate-limits'},
    'orca': {'cap': 4800, 'unit': 'requests', 'scope': 'workspace', 'note': '800 a day for the pool at >= $20 lifetime top-up '
             '(50 under), hy4-preview-free its own 4,000; resets 00:00 UTC; public: api.orcarouter.ai/api/free-package/public',
             'src': 'https://docs.orcarouter.ai/routing/free-models'},
    'ifm': {'cap': 10000000, 'unit': 'tokens', 'scope': 'key', 'note': 'prompt + completion; the live header read 30M on 11-29',
            'src': 'https://docs.ifm.ai/docs/limits'},
    'opencode-go': {'cap': None, 'unit': 'requests', 'scope': 'subscription', 'note': 'the free models (beam-free) publish no '
                    'cap; the paid allowance is 20 %% of the month a 5 h window', 'src': 'https://opencode.ai/docs/go'},
    'vercel': {'cap': None, 'unit': 'requests', 'scope': 'team', 'note': 'the paid tier: no free day cap', 'src':
               'https://vercel.com/docs/ai-gateway'},
}
UNDER_SHARE = 0.25              # a provider with a known cap that answered under a quarter of it in 24 h: free capacity wasted


def free_day(pv, n_keys, used):
    """the baseline of one provider (pure): its documented cap a day, the upper bound over the keys we hold, and the measured
    answers of 24 h against it -> {cap_day, unit, scope, cap_day_max, used_24h, use_share, use, note, src}"""
    d = FREE_DAY.get(pv)
    if not d:
        return {'cap_day': None, 'use': 'unknown'}
    cap = d['cap']
    out = {'cap_day': cap, 'unit': d['unit'], 'scope': d['scope'], 'note': d['note'], 'src': d['src'], 'used_24h': used,
           'cap_day_max': cap * max(1, n_keys) if cap else None, 'use_share': None, 'use': 'no cap published'}
    if cap and d['unit'] == 'requests':
        share = used / float(out['cap_day_max'])
        out['use_share'] = round(share, 3)
        out['use'] = 'UNDER' if share < UNDER_SHARE else ('OVER' if share > 1.0 else 'OK')
    elif cap:
        out['use'] = 'unit not measured (%s)' % d['unit']
    return out
AMMO_BURN = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'router_home', 'census', 'burn.json')


def _ammo_provider(label):
    """the door's key label -> its provider ('nvidia-a1' -> 'nvidia'; 'opencode-go' stays)"""
    s = str(label or '')
    head, _, tail = s.rpartition('-')
    return head if head and tail[:1] == 'a' and tail[1:].isdigit() else s


def _ammo_ts(iso):
    import datetime
    try:
        s = str(iso or '')
        if s.endswith('Z') or s.endswith('z'):
            s = s[:-1] + '+00:00'
        dt = datetime.datetime.fromisoformat(s)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=datetime.timezone.utc)
        return float(dt.timestamp())
    except (TypeError, ValueError):
        import calendar, time
        try:
            return float(calendar.timegm(time.strptime(str(iso)[:19], '%Y-%m-%dT%H:%M:%S')))
        except (TypeError, ValueError):
            return None


def ammo_table(door, calls, now=None, burn=None):
    """{'providers': [...], 'fleet': {...}} from the door's file and the seats' calls file (pure)"""
    import time
    now = time.time() if now is None else now
    prov = {}

    def slot(pv):
        return prov.setdefault(pv, {'provider': pv, 'keys': [], 'seat_keys': {}, 'seat_calls': 0, 'door_tries': 0,
                                    'door_ok': 0, 'rate_limited': 0, 'day_cap': DAY_CAP.get(pv)})
    for label, v in ((door or {}).get('by_key') or {}).items():
        v = v or {}
        p = slot(_ammo_provider(label))
        ok, rl = int(v.get('ok') or 0), int(v.get('rate_limited') or 0)
        tries = ok + rl + sum(int(v.get(f) or 0) for f in ('timed_out', 'errors', 'key_refused'))
        until = v.get('asleep_until')
        asleep = bool(until) and (_ammo_ts(until) or 0) > now
        p['keys'].append({'key': label, 'ok': ok, 'rate_limited': rl, 'tries': tries, 'key_refused': int(v.get('key_refused') or 0),
                          'asleep_until': until if asleep else None, 'observed_ceiling': None})
        p['door_tries'] += tries
        p['door_ok'] += ok
        p['rate_limited'] += rl
    for r in (calls or {}).get('rows') or []:
        pv = str(r.get('provider') or '')
        if not pv or str(r.get('agent') or '').startswith('phone'):
            # PHONE-ONCE (12-01): a phone's row in agent_calls.json is built FROM the door's own counts (agent_calls.py
            # phone_rows), so it already sits in door_tries; counted again here, openrouter read 4,640 calls for ~2,050
            continue
        p = slot(pv)
        n = int(r.get('requests') or 0)
        p['seat_calls'] += n
        k = str(r.get('key') or '(a Hermes seat: no key name)')
        p['seat_keys'][k] = p['seat_keys'].get(k, 0) + n
    out = []
    for p in prov.values():
        asleep = [k for k in p['keys'] if k['asleep_until']]
        if p['keys'] and len(asleep) == len(p['keys']):
            verdict = 'EMPTY'
        elif p['door_tries'] and not p['door_ok'] and not p['seat_calls']:
            verdict = 'DEAD'
        elif asleep or (p['door_tries'] and p['rate_limited'] / float(p['door_tries']) > AMMO_LOW_SHARE):
            verdict = 'LOW'
        else:
            verdict = 'OK'
        # REVIEW-1201 (orion): the same key shows in BOTH views - the door by its label ('openrouter-a1'), a seat by its
        # vault name ('OR_KEY_A1') - so a sum counted it twice and doubled cap_day_max; the keys we hold are the larger view
        n_keys = max(len(p['keys']), len({k for k in p['seat_keys'] if not k.startswith('(')}))
        out.append(dict(p, verdict=verdict, keys_asleep=len(asleep), calls_24h=p['door_tries'] + p['seat_calls'],
                        next_wake=min((k['asleep_until'] for k in asleep), default=None),
                        baseline=free_day(p['provider'], n_keys, p['door_ok'] + p['seat_calls'])))
    out.sort(key=lambda p: (['EMPTY', 'DEAD', 'LOW', 'OK'].index(p['verdict']), -p['calls_24h']))
    for pv in FREE_DAY:                                          # a free provider nobody called is the biggest waste: listed too
        if pv not in prov:
            out.append(dict(slot(pv), verdict='UNUSED', keys_asleep=0, calls_24h=0, next_wake=None,
                            baseline=free_day(pv, 1, 0)))
    tried = [p for p in out if p['door_tries'] or p['seat_calls']]
    short = [p for p in tried if p['verdict'] in ('EMPTY', 'DEAD')]
    under = [p['provider'] for p in out if (p.get('baseline') or {}).get('use') == 'UNDER']
    # a burn model on a provider asleep or dead leads nothing; untried ones may lead (untried is the free capacity the fleet wastes)
    gone = {p['provider'] for p in out if p['verdict'] in ('EMPTY', 'DEAD')}
    lead = ['%s %s' % (b.get('provider'), b.get('model')) for b in (burn or {}).get('burn') or [] if b.get('provider') not in gone]
    caps = [p['baseline'] for p in out if (p.get('baseline') or {}).get('use_share') is not None]
    return {'providers': out, 'fleet': {'providers_tried': len(tried), 'providers_short': len(short),
                                        'fallback': len(short) * 2 > len(tried),
                                        'lead_with': lead + [p['provider'] for p in out if p['verdict'] == 'OK'],
                                        'under_used': under,
                                        'free_requests_day_max': sum(b['cap_day_max'] for b in caps),
                                        'free_requests_used_24h': sum(b['used_24h'] for b in caps)}}


def ammo_lines(t):
    import time

    def local(iso):
        ts = _ammo_ts(iso)
        return time.strftime('%I:%M %p local', time.localtime(ts)).lstrip('0') if ts is not None else '-'
    out = []
    for p in t['providers']:
        out.append('%-12s %-5s calls 24h %6d (door %d, seats %d)  rate-limited %d  keys asleep %d of %d%s%s' % (
            p['provider'], p['verdict'], p['calls_24h'], p['door_tries'], p['seat_calls'], p['rate_limited'], p['keys_asleep'],
            len(p['keys']), ('  wakes ' + local(p['next_wake'])) if p['next_wake'] else '',
            ('  documented cap %d a day' % p['day_cap']) if p['day_cap'] else ''))
        for k in p['keys']:
            line = '    %-14s %d ok, %d rate-limited, %d tries, %d refused' % (
                k['key'], k['ok'], k['rate_limited'], k['tries'], k['key_refused'])
            if k['asleep_until']:
                line += '  asleep until ' + local(k['asleep_until'])
            out.append(line)
        for sk, cnt in (p.get('seat_keys') or {}).items():
            out.append('    %-14s %d seat requests' % (sk, cnt))
        b = p.get('baseline') or {}
        if b.get('cap_day'):
            out.append('    BASELINE %s: %s %s a day per %s (up to %s over our keys); used %d in 24 h%s - %s' % (
                b['use'], '{:,}'.format(b['cap_day']), b['unit'], b['scope'], '{:,}'.format(b['cap_day_max']), b['used_24h'],
                (' = %.1f %%' % (100 * b['use_share'])) if b.get('use_share') is not None else '', b['note']))
    f = t['fleet']
    out.append('fleet: %d of %d tried providers short (EMPTY or DEAD) - fallback %s; lead with: %s' % (
        f['providers_short'], f['providers_tried'], 'ON' if f['fallback'] else 'off', ', '.join(f['lead_with'][:6])))
    if f.get('free_requests_day_max'):
        out.append('free baseline: %s answered of up to %s free requests a day on the capped providers (%.1f %%); under a '
                   'quarter used: %s' % ('{:,}'.format(f['free_requests_used_24h']), '{:,}'.format(f['free_requests_day_max']),
                                         100.0 * f['free_requests_used_24h'] / f['free_requests_day_max'],
                                         ', '.join(f['under_used']) or 'none'))
    return out


def ammo_main(argv):
    import json, time
    sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
    import cc
    import live_loop_feed as F
    # the door is the one artifact this verb cannot proceed without: refuse to print or publish a fabricated
    # all-zero fleet table when it cannot be read (a hub that is down, or an artifact with no readable body)
    try:
        resp = cc.Hub('engine').call('/api/artifacts/read?rel=' + AMMO_DOOR_REL)
    except Exception as e:
        sys.stderr.write('fleet_budget --ammo: door artifact %s unreadable (%s); not publishing a fabricated empty table\n' % (AMMO_DOOR_REL, e))
        return 1
    body = resp.get('body') if isinstance(resp, dict) else None
    if not body:
        sys.stderr.write('fleet_budget --ammo: door artifact %s unreadable (no body); not publishing a fabricated empty table\n' % AMMO_DOOR_REL)
        return 1
    try:
        door = json.loads(body)
    except ValueError:
        sys.stderr.write('fleet_budget --ammo: door artifact %s unreadable (not JSON); refusing to print or publish a fabricated empty table\n' % AMMO_DOOR_REL)
        return 1
    if not isinstance(door, dict) or not door.get('by_key'):     # AUDIT-FIX t_261209011527ece8d6 (19): '{}' passes 'not body' but names no key
        sys.stderr.write('fleet_budget --ammo: door artifact %s unreadable (no by_key); not publishing a fabricated empty table\n' % AMMO_DOOR_REL)
        return 1
    try:
        calls = json.load(open(F.AGENT_CALLS, encoding='utf-8'))
    except (OSError, ValueError):
        calls = {}
    try:
        burn = json.load(open(AMMO_BURN, encoding='utf-8'))
    except (OSError, ValueError):
        burn = {}
    t = ammo_table(door, calls, burn=burn)
    for ln in ammo_lines(t):
        print(ln)
    if '--publish' in argv:
        import model_census as MC
        tok = MC.hub_token()
        if not tok:
            raise RuntimeError('no hub token here')
        body = json.dumps(dict(t, schema='b4l.ammo/1', at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                               sources={'door': AMMO_DOOR_REL, 'seats': "site's agent_calls.json",
                                        'burn': 'router_home/census/burn.json'}), indent=1)
        MC.publish_one('ammo', 'data', 'json', body, tok, "AMMO: every provider key's calls, rate limits and sleep")
        print('published engine/current/data/ammo.json')
    return 0


def main():
    if '--ammo' in sys.argv:
        return ammo_main(sys.argv)
    import key_budget as KB
    live = KB.budget(live_agents())
    day = day_hour_rates()
    rows = {}
    for k, r in live.items():
        r = dict(r)
        r['burst_calls_h'] = r['calls_h']                       # the 45-minute reading: shown, never decided on
        if k in day:
            r['calls_h'] = day[k]                                # the day's average per hour: what the cap is in
            r['mean_seat'] = day[k] / r['seats'] if r['seats'] else 0.0
        rows[k] = r
    for k, r in roster_keys().items():                           # 11-02: every key of the AI fleet's roster, even with no live window (FLEET_OFF):
        if k not in rows:                                        # the panel shows each key's hold at 0 calls instead of an empty table
            calls = day.get(k, 0.0)
            rows[k] = dict(r, calls_h=calls, burst_calls_h=0.0, mean_seat=calls / r['seats'] if r['seats'] else 0.0)
    if '--json' in sys.argv:                                     # for tools/fleet_ctl.py (the B4L Suite fleet panel)
        import json, time
        out = {}
        for k, r in rows.items():
            cap, label = limits(r['provider'])
            out[k] = {'provider': r['provider'], 'seats': r['seats'], 'calls_h': round(r['calls_h'], 1),
                      'burst_calls_h': round(r.get('burst_calls_h', 0.0), 1), 'held_h': round(cap * SAFE, 1) if cap is not None else None,
                      'cap_label': label, 'action': advise(r, r['provider'])}
        print(json.dumps({'schema': 'b4l.fleet_budget/1', 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'keys': out}))
        return 0
    for line in report(rows):
        print(line)
    return 0


def ammo_selftest():
    """AMMO plants (red on origin/master: no ammo_table): the door's keys and the seats' calls joined per provider"""
    import time
    now = 1796000000.0
    later = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now + 3600))
    door = {'by_key': {'google-a1': {'ok': 13, 'rate_limited': 8, 'asleep_until': later},
                       'google-a2': {'ok': 24, 'rate_limited': 6, 'asleep_until': later},
                       'nvidia': {'ok': 2000, 'rate_limited': 5}, 'nvidia-a1': {'ok': 2200, 'rate_limited': 3},
                       'orca': {'ok': 600, 'rate_limited': 25, 'asleep_until': later}, 'orca-a2': {'ok': 576, 'rate_limited': 19},
                       'openrouter-a1': {'ok': 0, 'rate_limited': 3, 'timed_out': 3, 'key_refused': 4}}}
    calls = {'rows': [{'provider': 'nvidia', 'key': 'NVIDIA_KEY_A3', 'requests': 2350},
                      {'provider': 'deepseek', 'key': 'DEEPSEEK_API_KEY', 'requests': 1783},
                      {'provider': 'anthropic', 'key': 'claude-login-1', 'requests': 9}]}
    t = ammo_table(door, calls, now=now, burn={'burn': [{'provider': 'ifm', 'model': 'K2'}]})
    by = {p['provider']: p for p in t['providers']}
    t2 = ammo_table({'by_key': {'google': {'ok': 0, 'rate_limited': 9, 'asleep_until': later}, 'orca': {'ok': 0, 'errors': 3}}},
                    {}, now=now)
    checks = [by['google']['verdict'] == 'EMPTY' and by['google']['next_wake'] == later,
              by['openrouter']['verdict'] == 'DEAD' and by['openrouter']['day_cap'] == 1000.0,
              by['orca']['verdict'] == 'LOW' and by['orca']['keys_asleep'] == 1,
              by['nvidia']['verdict'] == 'OK' and by['nvidia']['seat_calls'] == 2350 and by['nvidia']['calls_24h'] == 2350 + 4208,
              by['deepseek']['verdict'] == 'OK' and 'anthropic' in by,
              [k['observed_ceiling'] for k in by['google']['keys']] == [None, None],
              t['fleet']['providers_short'] == 2 and not t['fleet']['fallback'] and t['fleet']['lead_with'][0] == 'ifm K2',
              t2['fleet']['fallback'] is True,
              'google x' not in ammo_table(door, calls, now=now, burn={'burn': [{'provider': 'google', 'model': 'x'}]})['fleet']['lead_with'],
              _ammo_provider('nvidia-a1') == 'nvidia' and _ammo_provider('opencode-go') == 'opencode-go']
    # FREE-BASELINE + PHONE-ONCE plants (12-01): red on origin/master (no baseline; a phone row counted twice)
    t3 = ammo_table({'by_key': {'openrouter-a1': {'ok': 700, 'rate_limited': 300}, 'openrouter-a2': {'ok': 600},
                                'google-a1': {'ok': 1}}},
                    {'rows': [{'agent': 'phone_s23', 'provider': 'openrouter', 'key': 'OR_KEY_A1', 'requests': 900},
                              {'agent': 'router3', 'provider': 'openrouter', 'requests': 74}]}, now=now)
    by3 = {p['provider']: p for p in t3['providers']}
    b_or, b_g = by3['openrouter']['baseline'], by3['google']['baseline']
    checks += [by3['openrouter']['seat_calls'] == 74,                                   # the phone's 900 sit in the door already
               b_or['cap_day_max'] == 2000 and b_or['used_24h'] == 1374 and b_or['use'] == 'OK',
               b_g['use'] == 'UNDER' and b_g['used_24h'] == 1 and 'google' in t3['fleet']['under_used'],
               by3['ifm']['verdict'] == 'UNUSED' and by3['ifm']['baseline']['use'] == 'unit not measured (tokens)',
               by3['vercel']['baseline']['use'] == 'no cap published',
               t3['fleet']['free_requests_day_max'] >= 2000 + 15400]
    print('fleet_budget AMMO selftest: %d of %d' % (sum(checks), len(checks)))
    return 0 if all(checks) else 1


def selftest():
    if ammo_selftest():
        return 1

    def row(seats, calls_h):
        return {'seats': seats, 'calls_h': calls_h, 'mean_seat': calls_h / seats}
    checks = [
        ('opencode has no hour cap (11-02: measured 3,180-4,318 clean calls an hour a key)', limits('opencode')[0] is None),
        ('openrouter is 1000 a day, 41.7 an hour', abs(limits('openrouter')[0] - 1000 / 24.0) < 1e-9),
        ('vercel has no cap of ours (11-02: 8,634 calls passed)', limits('vercel')[0] is None),
        ('unmeasured provider has no cap', limits('nous')[0] is None),
        ('opencode 767 an hour on 6 seats is watched, not over', advise(row(6, 767.0), 'opencode').startswith('watch')),
        ('openrouter 234 an hour is over the day cap', advise(row(1, 234.0), 'openrouter').startswith('over')),
        ('openrouter :free model seats are held to the day cap', advise(dict(row(1, 234.0), models=['x/y:free']), 'openrouter').startswith('over')),
        ('openrouter stealth crouton seats are watched, not held (11-05: 7,295 calls in an hour, no 429)',
         advise(dict(row(10, 292.0), models=['stealth/crouton-alpha']), 'openrouter').startswith('watch')),
        ('vercel 547 an hour is watched, never held', advise(row(5, 547.3), 'vercel').startswith('watch')),
        ('unmeasured is watch only', advise(row(3, 354.6), 'nous').startswith('watch')),
    ]
    ok = sum(1 for _, good in checks if good)
    for name, good in checks:
        print('%s %s' % ('ok  ' if good else 'FAIL', name))
    print('%d of %d ok' % (ok, len(checks)))
    return 0 if ok == len(checks) else 1


# ---------------------------------------------------------------------------------------------------------------------------
# 11-05 (engine-budget, master_builds/FLEET_BUDGET_1105.md): each limited key's 24-hour budget, MEASURED, and the hourly
# FALLBACK check. Read only, local files only (no ssh):
#   the request meter  ~/B4L/agents/engine/router_home/request_meter.jsonl  (each key's room tool calls a 10 minutes)
#   the proving day    ~/B4L/agents/engine/proving_day.jsonl               (each seat's call times and its last end, the RATE line)
#   room_runner.KEY_DAY (the paced day of each limited provider) and ai_fleet.json (which runner holds which key)
# A key's calls are the larger of the two counts (both are lower bounds: the meter misses calls when its gap passes 10
# minutes, the samples miss calls when the orchestrator's cycle passes 45 minutes). A key is CAPPED on a day when a seat of
# its account runs into a RATE hold of an hour or more on one of its models (room_swap.FAMILY_HOLD_S: the shared daily cap,
# not a throttle); the hold's end is the reset (OpenCode and Orca: 00:00Z).
#     python tools/fleet_budget.py --measure [--days 7]   per key and day: calls, best hour, last call, cap seen, reset;
#                                                          then the budget per provider and whether KEY_DAY matches it
#     python tools/fleet_budget.py --hour [--json]        now: each key's spend against its budget, FALLBACK where it
#                                                          should hand its cards to the unlimited models
import calendar as _cal
import math as _math
import collections as _col
import datetime as _dt
import json as _json
import re as _re
import time as _time

HOME = os.path.expanduser('~')
METER = os.path.join(HOME, 'B4L', 'agents', 'engine', 'router_home', 'request_meter.jsonl')
SAMPLES = os.path.join(HOME, 'B4L', 'agents', 'engine', 'proving_day.jsonl')
MARGIN = 0.8                  # a limited key is paced to 80 % of the lowest day it reached before its cap
AHEAD = 1.25                  # spent more than 1.25 x its share of the day so far: the key is ahead of its pace
END_HOUR = 23                 # a limited key whose day runs out before 23:00Z at the last hour's rate hands over
PACE_WINDOW_S = 360           # room_runner.DAY_WINDOW_S: the pace lets a whole number of calls through each 6 minutes
# the key family of a model named in a RATE line; the runner's account (A1, A2, A3) completes the key name
FAMILY = (('opencode', 'OC_KEY_'), ('tencent/', 'ORCA_KEY_'), ('deepseek/deepseek-v4.1-flash-free', 'ORCA_KEY_'),
          ('z-ai/glm-5.3-flash-free', 'ORCA_KEY_'), ('gemini', 'GEMINI_KEY_'))
DAY_PROVIDER = (('OC_KEY_', 'opencode'), ('ORCA_KEY_', 'orca'), ('GEMINI_KEY_', 'google'))   # the KEY_DAY entry of a key
CROUTON_KEYS = ('OR_KEY_A1', 'OR_KEY_A2', 'OR_KEY_A3', 'OR_KEY_A4')
NO_DAY_CAP = 'NOUS_KEY_A1 beam-1.0, NVIDIA diffusiongemma, VERCEL beam-free'   # limited by the minute only (FLEET_BUDGET_1105.md)
DOWN_ORDER = 'VERCEL_AI_GATEWAY_KEY reflection/beam-free, then NOUS_KEY_A1 beam-1.0 (5 seats a key at most), then NVIDIA (2 a key)'


def unlimited():
    """engine_mcp.UNLIMITED, the models every card may go to (B4L_UNLIMITED; default the stealth Crouton)"""
    return tuple(x.strip() for x in (os.environ.get('B4L_UNLIMITED') or 'stealth/crouton-alpha').split(',') if x.strip())


def key_day_table():
    """room_runner.KEY_DAY read from the kit (the one copy the runners run: compute/fleet_kit/room_lane/room_runner.py)"""
    kit = os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane')
    if not os.path.exists(os.path.join(kit, 'room_runner.py')):
        return {}                  # AUDIT-FIX t_261209011527ece8d6 (6): no kit file here = no paced day known, whatever a cached module says
    sys.path.insert(0, kit)
    try:
        import room_runner as RR
        out = dict(RR.KEY_DAY)
        # 11-05 (831e0430): the runners pace by the learned file, per key NAME; a key it does not name runs unpaced, so the
        # hourly check must read the same numbers (it printed KEY_DAY's fixed 3000 while the runners used 37,345)
        learned = getattr(RR, 'KEY_LEARNED', None)
        if learned is not None:
            out['_learned'] = dict(learned)
        return out
    except Exception:  # noqa: BLE001 (no kit here: no paced day known)
        return {}


def day_provider(key):
    return next((p for pre, p in DAY_PROVIDER if str(key).startswith(pre)), None)


def _day0(day):
    return _cal.timegm(_time.strptime(day, '%Y-%m-%d'))


def _prev_day(day):
    # datetime arithmetic, not gmtime(epoch - 86400): Windows' gmtime refuses a pre-1970 epoch (same trap as LAST-DAYS-1969)
    return (_dt.datetime(1970, 1, 1) + _dt.timedelta(seconds=_day0(day) - 86400)).strftime('%Y-%m-%d')


_AT = _re.compile(r'"at": ?"(\d{4}-\d\d-\d\d)(T[0-9:.]+)?(Z|[+-]\d\d:?\d\d)?')


def _iso_epoch(at):
    """epoch seconds of an ISO stamp with or without a zone offset (a bare stamp is UTC); ValueError when it parses to nothing
    (AUDIT-FIX t_261209011527ece8d6 5/7: the offset was dropped and the local clock read as UTC)"""
    s = str(at or '').strip()
    if s[-1:] in ('Z', 'z'):
        s = s[:-1] + '+00:00'
    d = _dt.datetime.fromisoformat(s)
    if d.tzinfo is None:
        d = d.replace(tzinfo=_dt.timezone.utc)
    return _cal.timegm(d.astimezone(_dt.timezone.utc).timetuple()) + d.microsecond / 1e6


def _line_day(line):
    """the UTC day of a sample line, read from its head without parsing the line (the files hold 8+ MB); a zone offset is converted"""
    m = _AT.search(line[:64])
    if not m:
        return None
    if m.group(2) and m.group(3) and m.group(3) not in ('Z', '+00:00', '+0000', '-00:00'):
        try:
            return (_EPOCH + _dt.timedelta(seconds=_math.floor(_iso_epoch(m.group(0).split('"')[-1])))).strftime('%Y-%m-%d')
        except ValueError:
            pass
    return m.group(1)


def meter_hours(days, path=METER):
    """{(day, key): [24 hourly room tool calls]} from the request meter (each sample's 10-minute count, in its UTC hour;
    a line whose 'at' is missing or unparsable is skipped, never a crash)"""
    out = _col.defaultdict(lambda: [0] * 24)
    days = set(days)
    try:
        f = open(path, encoding='utf-8', errors='replace')
    except OSError:
        return {}
    with f:
        for line in f:
            if _line_day(line) not in days:
                continue
            try:
                r = _json.loads(line)
            except ValueError:
                continue
            # the 'at' is an instant, not a fixed-width prefix: parse it (offsets included) and bucket by its UTC day/ hour.
            # a missing, malformed or pre-1970 'at' has no UTC hour to bucket into: drop the line, never crash the run.
            ts = _ammo_ts(r.get('at') if isinstance(r, dict) else None)
            if ts is None or ts < 0:
                continue
            d = _time.strftime('%Y-%m-%d', _time.gmtime(ts))
            if d not in days:
                continue
            h = int((ts // 3600) % 24)
            for k, v in (r.get('keys') or {}).items():
                out[(d, k)][h] += int((v or {}).get('calls_10m') or 0)
    return dict(out)


def _rate_day(sample_at, hm):
    """the UTC day a RATE line's HH:MM belongs to: the sample's day, or the day before when the time is later than the sample"""
    d = sample_at[:10]
    return _prev_day(d) if hm > sample_at[11:16] else d


def rate_key(model, account):
    fam = next((pre for m, pre in FAMILY if str(model).startswith(m)), None)
    return (fam + account) if fam and _re.match(r'^A\d$', str(account or '')) else None


def read_samples(days, path=SAMPLES):
    """({(day, key): [24 hourly calls]}, {(day, key): {'cap', 'until', 'model'}}, the last sample) from the proving day: a call
    is (seat, second), counted once however many samples show it; a cap is the first hold of the day that is the key's day
    (2 h or more, or the provider's reset, proving_day.cap_hold) AND after which the key made no call: a cap ends the key's
    day, while 11-11 a start probe's 24-hour guess at 00:00Z was read as the cap and OC_KEY_A1 answered 1,650 calls after it."""
    days = set(days)
    read = days | {_time.strftime('%Y-%m-%d', _time.gmtime(_day0(d) + 86400)) for d in days}   # a day's calls show in the next day's first samples
    calls = _col.defaultdict(set)
    caps, cands = {}, _col.defaultdict(dict)
    last = None
    t0s = {d: _day0(d) for d in days}
    try:
        f = open(path, encoding='utf-8', errors='replace')
    except OSError:
        return {}, {}, None
    with f:
        for line in f:
            if _line_day(line) not in read:
                continue
            try:
                r = _json.loads(line)
            except ValueError:
                continue
            last = r
            for tab in (r.get('runners') or {}).values():
                acct = (tab or {}).get('account')
                for s in (tab or {}).get('seats') or []:
                    k = s.get('key') or PD.oc_key(acct, '?')     # a seat with no key: its account's OC key
                    for c in s.get('calls') or []:
                        d = _time.strftime('%Y-%m-%d', _time.gmtime(int(c)))
                        if d in t0s:
                            calls[(d, k)].add((s.get('agent'), int(c)))
                    h = PD.cap_hold(s.get('last_end'), r.get('at') or '')
                    m = PD.HOLD_RE.search(str(s.get('last_end') or ''))
                    if not h or not m:
                        continue
                    rk = rate_key(m.group(3), acct)
                    d = _time.strftime('%Y-%m-%d', _time.gmtime(h[0]))
                    if rk and d in days:
                        cands[(d, rk)].setdefault(h[0], {'cap': '%s:%s' % (m.group(1), m.group(2)),
                                                          'until': '%s:%s' % (m.group(6), m.group(7)), 'model': m.group(3)})
    for (d, k), got in cands.items():
        last = max((t for _a, t in calls.get((d, k), ())), default=-1)
        quiet = sorted(e for e in got if e > last)   # the key answered after a hold: a throttle the kit named a cap, not the key's day
        if quiet:
            caps[(d, k)] = got[quiet[0]]
    hours = {}
    for (d, k), pairs in calls.items():
        h = [0] * 24
        for _a, t in pairs:
            h[int((t - t0s[d]) // 3600)] += 1
        hours[(d, k)] = h
    return hours, caps, last


def measure(days, meter=None, samples=None):
    """[{day, key, calls, meter, samples, best, hours, last, cap, until}] per (day, key): the larger count of the two sources,
    its best (the peak calls in one hour), the hour of its last call, and the first day cap seen with its reset.
    `best` is the peak count, not the hour index; `last` is the hour index"""
    m = meter if meter is not None else meter_hours(days)
    sh, caps, _last = samples if samples is not None else read_samples(days)
    rows = []
    for d, k in sorted(set(m) | set(sh) | set(caps)):
        a, b = m.get((d, k)) or [0] * 24, sh.get((d, k)) or [0] * 24
        h = a if sum(a) >= sum(b) else b
        if not sum(h) and (d, k) not in caps:
            continue
        lastc = max((i for i in range(24) if h[i]), default=None)
        cp = caps.get((d, k)) or {}
        rows.append({'day': d, 'key': k, 'calls': sum(h), 'meter': sum(a), 'samples': sum(b), 'best': max(h), 'hours': h,
                     'last': lastc, 'cap': cp.get('cap'), 'until': cp.get('until')})
    return rows


def recommend(rows, key_day, last_days=2, margin=MARGIN):
    """{provider: {...}} for each paced provider: the lowest day its keys reached before a cap over its last `last_days`
    days with a cap, the budget (margin x that, rounded down to whole calls a pace window, at least one), and whether KEY_DAY
    matches it: WRONG when KEY_DAY is above the lowest capped day (the pace cannot spread the key: it caps first) or under
    half of it (it wastes half the key)"""
    capped = _col.defaultdict(list)
    for r in rows:
        p = day_provider(r['key'])
        if p and r.get('cap'):
            capped[p].append(r)
    out = {}
    for p in sorted(set(capped) | set(key_day)):
        rs = capped.get(p) or []
        cd = sorted({r['day'] for r in rs})[-last_days:] if last_days > 0 else []
        rs = [r for r in rs if r['day'] in cd]
        have = key_day.get(p)
        if not rs:
            out[p] = {'lowest': None, 'budget': None, 'key_day': have, 'verdict': 'NO CAP SEEN', 'days': []}
            continue
        low = min(rs, key=lambda r: r['calls'])
        per = max(1, int(margin * low['calls'] * PACE_WINDOW_S / 86400.0))
        budget = per * int(86400 / PACE_WINDOW_S)
        verdict = 'MATCH' if have and 0.5 * low['calls'] <= have <= low['calls'] else 'WRONG'
        out[p] = {'lowest': low['calls'], 'lowest_at': '%s %s' % (low['day'], low['key']), 'budget': budget,
                  'per_hour': budget / 24.0, 'key_day': have, 'verdict': verdict, 'days': cd}
    return out


LEARNED = os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane', 'key_day_learned.json')


def learn(rows, days):
    """{KEY: {'day', 'from', 'capped'}} - THE PACE FOLLOWS WHAT EACH KEY GIVES (the admin 11-05 20:3xZ: "caps isnt solution ..
    few days ago beam gave you more then 50k calls ... your cap plan should be much more expended to cover all kind of
    situations"). For each key NAME, over the given full days: when it hit a day cap on any of them, its pace is the MOST it
    gave on its best capped day (never the least), so a key whose allowance grows is never held under it; a key with no cap
    on those days is left out and runs with no pace at all. Re-learned each day, so a key whose allowance falls (OpenCode
    11-03 23-37k, 11-04 2-4k, 11-05 1.6-1.9k) lasts the day, and one whose allowance rises is let up the next day."""
    out = {}
    for r in rows:
        if r['day'] not in days or not r.get('cap'):
            continue
        k = out.setdefault(r['key'], {'day': 0, 'from': None, 'capped': []})
        k['capped'].append(r['day'])
        # 'from' names the day of the peak capped day; the None sentinel is only for "no capped day named yet", so a
        # capped row with calls=0 (a tie with the initial 0) still names its day instead of staying None forever
        c = int(r['calls'])           # AUDIT-FIX t_261209011527ece8d6 (1): a string-valued count must compare as a number
        if k['from'] is None or c > k['day']:
            k['day'], k['from'] = c, r['day']
    return out


def key_seat_hours(days, path=SAMPLES):
    """{(day, key): seat-hours} from the proving day: each seat of a key holds its place for the gap to the next sample of the
    day (a gap over 10 min counts as 10, so a missed cycle is not 40 seats for an hour). 11-11 (engine's call): a key's free day
    is a fixed number of calls, so the seats it may hold = learned day / (24 h x the calls a seat-hour gives)."""
    days = set(days)
    out = _col.defaultdict(float)
    prev = {}
    try:
        f = open(path, encoding='utf-8', errors='replace')
    except OSError:
        return {}
    with f:
        for line in f:
            d = _line_day(line)
            if d not in days:
                continue
            try:
                r = _json.loads(line)
                t = _iso_epoch(r.get('at'))
            except ValueError:
                continue
            n = _col.Counter()
            for tab in (r.get('runners') or {}).values():
                acct = (tab or {}).get('account')
                for s in (tab or {}).get('seats') or []:
                    k = s.get('key') or PD.oc_key(acct, '?')
                    if k == '?':
                        continue
                    cs = [int(c) for c in s.get('calls') or []]
                    p0 = prev.get(d)
                    # a seat-hour is an hour a seat is ON the key AND calling: calls_45 spans 45 min, so it only counts when one
                    # of those calls fell inside the gap to the previous sample (else every idle seat would be an hour of work).
                    # The first sample of a day has no previous sample: count a seat only when it is working or shows calls,
                    # never merely because it is on the key.
                    if (any(c > p0[0] for c in cs) if p0 is not None else bool(cs)) or s.get('state') == 'working':
                        n[k] += 1
            p = prev.get(d)
            if p:
                dt = min(max(t - p[0], 0.0), 600.0)
                for k, c in p[1].items():
                    out[(d, k)] += c * dt / 3600.0
            prev[d] = (t, n)
    return dict(out)


def learn_main(argv):
    rows = measure(last_days(3))
    # 11-11: the two most recent days that CARRY A CAP, today included: a key that spent its day at 03:06 is paced by today's
    # measure the same day (before, the file was a day behind: OC_KEY_A2 ran on 11-09's 5,550 while 11-11 gave it 2,598).
    days = sorted({r['day'] for r in rows if r.get('cap')})[-2:] or last_days(3)[:-1]
    keys = learn(rows, days)
    seat_hours = key_seat_hours(days)
    seats = {}
    for k, v in keys.items():
        hrs = seat_hours.get((v['from'], k)) or 0.0
        if hrs > 0 and v.get('day'):
            per_hour = v['day'] / hrs                    # the calls a seat-hour gave on that day
            seats[k] = max(1, int(round(v['day'] / (24.0 * per_hour))))
    doc = {'at': _time.strftime('%Y-%m-%dT%H:%M:%SZ', _time.gmtime()), 'days': days,
           'rule': 'a key capped on one of these days is paced to the most it gave on its best capped day, and may hold '
                   'day / (24 h x calls a seat-hour) seats; any other key has no pace and no seat count',
           'keys': keys, 'seats': seats}
    print(_json.dumps(doc, indent=1))
    if '--write' in argv:
        # 11-06: 'at' is the only field that changes between two runs of one day, so a file that already holds these days and
        # keys is left as it is. Rewriting it made every retry of keys.learn a new commit, push and kit.publish (the orchestrator
        # retries a failed run each cycle), and kit.publish is the slow step that ran the verb into its 900 s limit.
        try:
            with open(LEARNED, encoding='utf-8') as f:
                have = _json.load(f)
        except (OSError, ValueError):
            have = None
        if isinstance(have, dict) and have.get('days') == doc['days'] and have.get('keys') == doc['keys'] and have.get('seats') == doc['seats']:
            print('unchanged %s (same days and keys, written %s)' % (LEARNED, have.get('at')))
            return 0
        with open(LEARNED, 'w', encoding='utf-8', newline='\n') as f:
            _json.dump(doc, f, indent=1)
            f.write('\n')
        print('written %s' % LEARNED)
    return 0


def hour_check(now, rows_today, caps_today, key_day, last_sample=None, roster_runner=None, unl=None, by_key=None,
               last60=None, door_sleep=None):
    """one line per key for the current hour: spent today, the last 60 minutes, its budget (KEY_DAY) and its share by now, and
    the verdict: FALLBACK (capped, ahead of its pace, or its day ends before 23:00Z at the last hour's rate), OK, or WATCH (a
    key with no day cap measured). A CROUTON line (FALLBACK) when every Crouton key made no call this hour and the previous
    one while cards are open. `last60` is the last 60 minutes as the live file measured them ({key: calls}, better than the
    hour buckets' estimate); `door_sleep` is the door's {key: {'until'}} for a key it has asleep now (no 'since' hour)."""
    unl = unl or unlimited()
    elapsed = (now % 86400) / 86400.0
    hour = int((now % 86400) // 3600)
    hhmm = _time.strftime('%H:%MZ', _time.gmtime(now))
    open_by_runner = {}
    for rn, tab in ((last_sample or {}).get('runners') or {}).items():
        open_by_runner[str(rn)] = int((tab or {}).get('open') or 0)
    out = []
    for r in sorted(rows_today, key=lambda r: r['key']):
        k = r['key']
        to = ', '.join((by_key or {}).get(k) or unl)           # 11-06: the same key's unlimited models when the roster table has them
        p = day_provider(k)
        learned = key_day.get('_learned')
        budget = (learned.get(k) if (learned is not None and p != 'google') else key_day.get(p)) if p else None
        spent = r['calls']
        lh = r['hours'][hour] + (r['hours'][hour - 1] if hour else 0) * (1 - (now % 3600) / 3600.0)   # about the last 60 minutes
        if (last60 or {}).get(k) is not None:
            lh = float(last60[k])                                # the live file's own 60-minute window: measured, not estimated
        line = {'key': k, 'provider': p or '-', 'spent': spent, 'last_hour': int(lh), 'budget': budget}
        if not budget:
            line.update(verdict='WATCH', why='no day cap measured (minute holds only): not paced, never handed over')
            out.append(line)
            continue
        share = budget * elapsed
        cap = caps_today.get(k)
        dsl = (door_sleep or {}).get(k)
        runner = (roster_runner or {}).get(k)
        lost = (' ; r%s has %d cards open' % (runner, open_by_runner.get(str(runner), 0))) if runner is not None else ''
        line['share'] = int(share)
        end_at = now + max(0, budget - spent) / lh * 3600.0 if lh > 0 else None
        if dsl and not cap:
            line.update(verdict='FALLBACK', why='the door has it asleep until %sZ (no answer from it this window): small cards go to '
                        '%s; heavy cards to a seat on a key with no day cap (%s), else they wait for the reset%s' % (
                            dsl['until'], to, NO_DAY_CAP, lost))
        elif cap:
            line.update(verdict='FALLBACK', why='CAPPED since %sZ (reset %sZ): small cards go to %s; heavy cards to a seat on a key with '
                        'no day cap (%s), else they wait for the reset%s' % (cap['cap'], cap['until'], to, NO_DAY_CAP, lost))
        elif spent > AHEAD * share and spent > budget * PACE_WINDOW_S / 86400.0:
            line.update(verdict='FALLBACK', why='AHEAD: %d spent against a share of %d by %s: small cards to %s until its pace catches up%s' % (
                spent, share, hhmm, to, lost))
        elif end_at is not None and end_at < (now - now % 86400) + END_HOUR * 3600:
            line.update(verdict='FALLBACK', why="its day ends %s at the last hour's %d: small cards to %s%s" % (
                _time.strftime('%H:%MZ', _time.gmtime(end_at)), lh, to, lost))
        else:
            line.update(verdict='OK', why='within its pace (%d of a %d share by %s)' % (spent, share, hhmm))
        out.append(line)
    cr = [r for r in rows_today if r['key'] in CROUTON_KEYS]
    quiet = [r['key'] for r in cr if not any(r['hours'][max(0, hour - 1):hour + 1]) and not (last60 or {}).get(r['key'])]
    # AUDIT-FIX t_261209011527ece8d6 (4/16): at 00:xx the previous hour is yesterday's 23:xx, which today's buckets do not carry; "no
    # call this hour and the last" is then only provable by the live file's own 60-minute window (last60), never by the buckets alone
    seen_prev_hour = hour >= 1 or last60 is not None
    if cr and seen_prev_hour and len(quiet) == len(CROUTON_KEYS) and sum(open_by_runner.values()) > 0:
        out.append({'key': 'CROUTON', 'provider': 'openrouter', 'spent': sum(r['calls'] for r in cr), 'last_hour': 0, 'budget': None,
                    'verdict': 'FALLBACK', 'why': 'CROUTON DOWN: no Crouton call on any OpenRouter key this hour or the last with %d '
                    'cards open: move the lanes to %s, and re-measure with --measure' % (sum(open_by_runner.values()), DOWN_ORDER)})
    return out


def roster_unlimited(path=None):
    """{key: [model, ...]} the roster's unlimited_by_key table (tools/roster_top5.py, 11-06): what a key falls back to when it caps;
    {} when the roster cannot be read"""
    path = path or os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane', 'ai_fleet.json')
    try:
        doc = _json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    # a valid JSON document that is not a dict (a list, a number) has no .get: return {} instead of raising AttributeError
    if not isinstance(doc, dict):
        return {}
    return {k: [u['model'] for u in v if isinstance(u, dict) and u.get('model')] for k, v in (doc.get('unlimited_by_key') or {}).items()}


def roster_runners(path=None):
    """{key: runner} for each key that one runner holds (the paced keys sit on r0-r2, one account each)"""
    path = path or os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane', 'ai_fleet.json')
    try:
        doc = _json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    by = _col.defaultdict(set)
    for rn, seats in (doc.get('runners') or {}).items():
        for s in seats or []:
            # key presence, not truthiness: a seat {"key": ""} still names its key
            if isinstance(s, dict) and 'key' in s:
                by[s['key']].add(str(rn))
    return {k: sorted(v)[0] for k, v in by.items() if len(v) == 1}


_EPOCH = _dt.datetime(1970, 1, 1)


def last_days(n, now=None):
    now = _time.time() if now is None else now
    # LAST-DAYS-1969: a date before 1970 is a real answer (the kill tests ask for 1969 with now=-1) and Windows' gmtime
    # refuses it ([Errno 22]), so the day is counted from the epoch on a datetime - the same UTC date gmtime gives
    # wherever it does answer, for the whole second it takes
    return [(_EPOCH + _dt.timedelta(seconds=_math.floor(now - 86400 * i))).strftime('%Y-%m-%d') for i in range(n - 1, -1, -1)]


# REQUEST-METER-REVIVE (engine 11-30, row t_2611301444545f38a1): the hour check read METER and SAMPLES, and both writers
# stopped with the room runners (their last sample is 11-23 19:04Z) - so rows_today was empty every hour and the KEY_DAY pace
# ran blind. The counts live in site's agent_calls.json (~20 min cadence): `rows` [agent, harness, key, provider, hour
# 'YYYY-MM-DDTHH', requests] for the last 24 hours, the phones' calls on the key each call used, and `last_60m` {from, to,
# rows} - a real 60-minute window, better than an hour bucket's estimate. The one thing only the door's artifact says is
# which key is asleep now and until when (by_key's asleep_until); its counts are a 24 h window (window_h 24) and are NOT
# added to today's: that would count the phones twice and call a 24 h total today's.
AGENT_CALLS = os.path.join(HOME, 'B4L', 'agents', 'engine', 'agent_calls.json')
NO_KEY = '(no key name)'
_KEY_PROVIDER = (('OC_KEY_', 'opencode'), ('ORCA_KEY_', 'orca'), ('GEMINI_KEY_', 'google'), ('OR_KEY_', 'openrouter'),
                 ('VERCEL', 'vercel'), ('NVIDIA_KEY_', 'nvidia'), ('NOUS_KEY_', 'nous'), ('QWEN', 'alibaba'),
                 ('DEEPSEEK_KEY_', 'deepseek'), ('DEEPSEEK_API_KEY', 'deepseek'))


def _live_key(r):
    """a live row's label: its key name, or the provider that could not name its key (never merged into one bucket: an unnamed
    call is still a provider's call, and one 'no key' line for every provider hid which one burned)"""
    k = str((r or {}).get('key') or '')
    return k or (NO_KEY + ': ' + str((r or {}).get('provider') or '-'))


def live_calls(now=None, path=None):
    """({key: [24 hourly calls]}, {key: calls in the last 60 minutes}) from site's agent_calls.json: today's hour buckets, and
    the file's own last-60-minute rows. A row with no key name counts on its provider (NO_KEY)."""
    now = _time.time() if now is None else now
    today = _time.strftime('%Y-%m-%d', _time.gmtime(now))
    path = path or os.environ.get('B4L_AGENT_CALLS') or AGENT_CALLS
    try:
        with open(path, encoding='utf-8', errors='replace') as f:
            doc = _json.load(f)
    except (OSError, ValueError):
        return {}, {}
    hours, last60 = _col.defaultdict(lambda: [0] * 24), {}
    for r in (doc or {}).get('rows') or []:
        if not isinstance(r, dict):
            continue                                   # AUDIT-FIX t_261209011527ece8d6 (17): a null row is no row
        h = str(r.get('hour') or '')
        if h[:10] != today or len(h) < 13:
            continue
        try:
            i = int(h[11:13])
        except ValueError:
            continue
        if 0 <= i < 24:
            hours[_live_key(r)][i] += int(r.get('requests') or 0)
    for r in ((doc or {}).get('last_60m') or {}).get('rows') or []:
        if not isinstance(r, dict):
            continue
        k = _live_key(r)
        last60[k] = last60.get(k, 0) + int(r.get('requests') or 0)
    return dict(hours), last60


def live_rows(hours, last60=None):
    """hour_check's rows_today from the live counts (calls today is the sum of its hour buckets). A key only the last-60-minute
    window names (its calls were yesterday's last hour: no bucket today) is a row of 0 today, so its line prints (AUDIT-FIX
    t_261209011527ece8d6 18)"""
    rows = [{'key': k, 'calls': sum(v), 'hours': list(v)} for k, v in sorted((hours or {}).items())]
    rows += [{'key': k, 'calls': 0, 'hours': [0] * 24} for k in sorted(last60 or {}) if k not in (hours or {})]
    return sorted(rows, key=lambda r: r['key'])


def _key_provider(k):
    """a seat's key name -> its provider (the door labels a provider or a provider's account; a seat's key names the account)"""
    s = str(k or '')
    for pre, p in _KEY_PROVIDER:
        if s.startswith(pre):
            return p
    return None


def _account(s, sep):
    """the trailing account of a name ('OC_KEY_A1' -> '1', 'google-a1' -> '1'; None when it names no account)"""
    head, _, tail = str(s or '').rpartition(sep)
    t = tail[1:] if tail[:1] in ('a', 'A') else ''
    return t if head and t.isdigit() else None


def door_sleep(now=None, keys=None, door=None, path=None):
    """{key: {'until': 'HH:MM'}} for each of `keys` the door has asleep now (by_key's asleep_until), joined by provider and
    account: the door's labels name a provider ('orca', 'opencode-go') or a provider's account ('google-a1'), a seat's key
    names the account. B4L_DOOR_TRIES points at a file, or says 'none' to read no door (a test); otherwise the door's artifact
    is read through the hub, the same copy --ammo reads. {} when it cannot be read: the calls still print, only the sleep is lost."""
    now = _time.time() if now is None else now
    env = os.environ.get('B4L_DOOR_TRIES')
    if env == 'none':
        return {}
    if door is None:
        if path or env:
            try:
                with open(path or env, encoding='utf-8', errors='replace') as f:
                    door = _json.load(f)
            except (OSError, ValueError):
                return {}
        else:
            try:
                sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
                import cc
                door = _json.loads((cc.Hub('engine').call('/api/artifacts/read?rel=' + AMMO_DOOR_REL) or {}).get('body') or '{}')
            except Exception:
                return {}
    asleep = []
    for label, v in ((door or {}).get('by_key') or {}).items():
        until = (v or {}).get('asleep_until')
        ts = _ammo_ts(until) if until else None
        if not ts or ts <= now:
            continue
        asleep.append((_ammo_provider(label), _account(label, '-'), _time.strftime('%H:%M', _time.gmtime(ts))))
    out = {}
    for k in keys or []:
        p, a = _key_provider(k), _account(k, '_')
        for lp, la, at in asleep:
            if p and lp and (p.startswith(lp) or lp.startswith(p)) and (la is None or la == a):
                out[k] = {'until': at}
                break
    return out


def _n(v):
    """a count with thousands commas, '-' when the row has none (AUDIT-FIX t_261209011527ece8d6 9: format(None, ',') raised)"""
    return format(v, ',') if v is not None else '-'


def measure_main(argv):
    n = int(argv[argv.index('--days') + 1]) if '--days' in argv else 7
    days = last_days(n)
    rows = measure(days)
    kd = key_day_table()
    print('| Day | Key | Calls (meter / samples) | Best hour | Last call | Cap seen | Reset |')
    print('|---|---|---|---|---|---|---|')
    for r in rows:
        print('| %s | %s | %s (%s / %s) | %s | %s | %s | %s |' % (
            r['day'], r['key'], _n(r['calls']), _n(r['meter']), _n(r['samples']), _n(r['best']),
            '%02dZ hour' % r['last'] if r['last'] is not None else '-', (r['cap'] + 'Z') if r['cap'] else '-',
            (r['until'] + 'Z') if r['until'] else '-'))
    print()
    for p, v in recommend(rows, kd).items():
        if v['lowest'] is None:
            print('budget %-9s KEY_DAY %s: no day cap seen in %d days (%s)' % (p, v['key_day'], n, v['verdict']))
        else:
            print('budget %-9s lowest capped day %d (%s; capped days %s) -> %d a day (%.0f an hour); KEY_DAY %s: %s' % (
                p, v['lowest'], v['lowest_at'], ','.join(v['days']), v['budget'], v['per_hour'], v['key_day'], v['verdict']))
    return 0


def hour_main(argv):
    now = _time.time()
    hours, last60 = live_calls(now)                       # REQUEST-METER-REVIVE: the live counts, not the dead meter/samples
    rows = live_rows(hours, last60)
    keys = [r['key'] for r in rows]
    lines = hour_check(now, rows, {}, key_day_table(), None, roster_runners(), by_key=roster_unlimited(), last60=last60,
                       door_sleep=door_sleep(now, keys))
    if '--json' in argv:
        doc = {'schema': 'b4l.fleet_budget_hour/1', 'at': _time.strftime('%Y-%m-%dT%H:%M:%SZ', _time.gmtime(now)),
               'sources': {'calls': 'agent_calls.json (site)', 'sleep': AMMO_DOOR_REL}, 'keys': lines}
        if not rows:                 # AUDIT-FIX t_261209011527ece8d6 (13/14): a missing or stale calls file is not a silent success
            doc['warning'] = 'no live call rows today - agent_calls.json (%s) is missing, stale or names no key' % (
                os.environ.get('B4L_AGENT_CALLS') or AGENT_CALLS)
            sys.stderr.write('fleet_budget --hour: ' + doc['warning'] + '\n')
        print(_json.dumps(doc))
        return 0
    print('FLEET BUDGET %s (unlimited: %s)' % (_time.strftime('%Y-%m-%dT%H:%MZ', _time.gmtime(now)), ', '.join(unlimited())))
    if not rows:
        sys.stderr.write('fleet_budget --hour: no live call rows today - agent_calls.json (%s) is missing, stale or names no key\n'
                         % (os.environ.get('B4L_AGENT_CALLS') or AGENT_CALLS))
    for x in lines:
        b = ('budget %5d, share %5d' % (x['budget'], x.get('share', 0))) if x.get('budget') else '%-26s' % 'budget -'
        print('  %-8s %-22s spent %6d  last hour %5d  %s  %s' % (x['verdict'], x['key'], x['spent'], x['last_hour'], b, x['why']))
    return 0


def budget_selftest():
    import shutil
    import tempfile
    ok = []

    def t(cond, what):
        ok.append(bool(cond))
        print('%s %s' % ('ok  ' if cond else 'FAIL', what))
    d = tempfile.mkdtemp(prefix='fleet_budget_')
    day = '2026-11-05'
    t0 = _day0(day)
    meter = os.path.join(d, 'm.jsonl')
    with open(meter, 'w', encoding='utf-8') as f:
        for i, n in enumerate([100, 200, 0]):
            f.write(_json.dumps({'at': '%sT0%d:05:00Z' % (day, i), 'keys': {'OC_KEY_A1': {'calls_10m': n}}}) + '\n')
        f.write(_json.dumps({'at': '2026-11-04T23:55:00Z', 'keys': {'OC_KEY_A1': {'calls_10m': 999}}}) + '\n')
    m = meter_hours([day], meter)
    t(m[(day, 'OC_KEY_A1')][:3] == [100, 200, 0] and sum(m[(day, 'OC_KEY_A1')]) == 300,
      'the meter: each 10-minute count in its hour, another day left out')
    sp = os.path.join(d, 's.jsonl')

    def seat(a, k, calls, le=''):
        return {'agent': a, 'key': k, 'calls': calls, 'last_end': le}
    rows = [{'at': '%sT02:00:00Z' % day, 'runners': {'0': {'account': 'A1', 'open': 4, 'seats': [
                seat('a', 'OC_KEY_A1', [t0 + 10, t0 + 20, t0 + 3700])]}}},
            {'at': '%sT03:00:00Z' % day, 'runners': {'0': {'account': 'A1', 'open': 6, 'seats': [
                seat('a', 'OC_KEY_A1', [t0 + 20, t0 + 3700, t0 + 7300]),
                seat('b', 'OR_KEY_A1', [t0 + 10], '02:59 RATE opencode-go/beam-free: capped before the start, cooling until 00:00Z'),
                seat('c', 'GEMINI_KEY_A1', [], '02:50 RATE gemini-3.6-flash: silent 429 on a probe, cooling until 03:00Z')]}}}]
    with open(sp, 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(_json.dumps(r) + '\n')
    sh, caps, last = read_samples([day], sp)
    t(sum(sh[(day, 'OC_KEY_A1')]) == 4 and sh[(day, 'OC_KEY_A1')][:3] == [2, 1, 1], 'the samples: a (seat, second) counts once across samples')
    t(caps.get((day, 'OC_KEY_A1')) == {'cap': '02:59', 'until': '00:00', 'model': 'opencode-go/beam-free'},
      'a RATE hold to 00:00Z on an OpenCode model of account A1 is OC_KEY_A1 capped at 02:59, whatever key the seat moved to')
    t((day, 'GEMINI_KEY_A1') not in caps, 'a 10-minute Gemini hold is a throttle, not a day cap')
    t(_rate_day('2026-11-05T00:20:00Z', '23:50') == '2026-11-04', "a RATE line written before midnight is the day before's")
    sp2 = os.path.join(d, 's2.jsonl')
    with open(sp2, 'w', encoding='utf-8') as f:
        f.write(_json.dumps({'at': '%sT00:06:00Z' % day, 'runners': {
            '0': {'account': 'A2', 'open': 2, 'seats': [
                seat('d', 'OC_KEY_A2', [t0 + 1800], '00:00 RATE opencode/minimax-m3.1-flash-free: capped before the start, cooling until 11-06 00:00Z')]},
            '1': {'account': 'A3', 'open': 2, 'seats': [
                seat('e', 'OC_KEY_A3', [], '00:03 RATE opencode-go/longcat-2.5-free: capped before the start, cooling until 11-06 00:00Z')]}}}) + '\n')
    _sh2, caps2, _l2 = read_samples([day], sp2)
    t((day, 'OC_KEY_A2') not in caps2 and caps2.get((day, 'OC_KEY_A3'), {}).get('cap') == '00:03',
      'a hold the key answered after (a 00:30 call) is not its cap; the key that never answered after is (11-11)')
    r = measure([day], m, (sh, caps, last))
    oc = [x for x in r if x['key'] == 'OC_KEY_A1'][0]
    t(oc['calls'] == 300 and oc['meter'] == 300 and oc['samples'] == 4 and oc['cap'] == '02:59' and oc['last'] == 1,
      'measure takes the larger count, its last call hour and the cap')
    hist = [{'day': '2026-11-03', 'key': 'OC_KEY_A1', 'calls': 30000, 'cap': '01:00'},
            {'day': '2026-11-04', 'key': 'OC_KEY_A2', 'calls': 1956, 'cap': '03:53'},
            {'day': '2026-11-05', 'key': 'OC_KEY_A2', 'calls': 1583, 'cap': '06:37'},
            {'day': '2026-11-05', 'key': 'OC_KEY_A3', 'calls': 1865, 'cap': '05:36'},
            {'day': '2026-11-05', 'key': 'NOUS_KEY_A1', 'calls': 6000, 'cap': None}]
    rc = recommend(hist, {'opencode': 3000, 'google': 1000})
    t(rc['opencode']['lowest'] == 1583 and rc['opencode']['budget'] == 1200 and rc['opencode']['verdict'] == 'WRONG',
      'opencode: the lowest capped day of the last 2 is 1,583 -> 1,200 a day (5 a 6-minute window); KEY_DAY 3000 is WRONG (it caps first)')
    t(recommend(hist, {'opencode': 1200})['opencode']['verdict'] == 'MATCH' and rc['google']['verdict'] == 'NO CAP SEEN',
      'KEY_DAY 1200 matches; a provider with no cap seen says so')
    t(recommend([{'day': day, 'key': 'ORCA_KEY_A1', 'calls': 100, 'cap': '10:00'}], {})['orca']['budget'] == 240,
      'the budget never falls under one call a pace window (240 a day)')
    now = t0 + 3 * 3600 + 1800                          # 03:30Z
    kd = {'opencode': 1200, 'orca': 240}
    today = [{'key': 'OC_KEY_A1', 'calls': 900, 'hours': [300] * 3 + [0] * 21},
             {'key': 'ORCA_KEY_A2', 'calls': 30, 'hours': [10, 10, 5, 5] + [0] * 20},
             {'key': 'ORCA_KEY_A3', 'calls': 35, 'hours': [0, 0, 5, 30] + [0] * 20},
             {'key': 'OC_KEY_A2', 'calls': 150, 'hours': [0, 0, 60, 90] + [0] * 20},
             {'key': 'NOUS_KEY_A1', 'calls': 900, 'hours': [300] * 3 + [0] * 21}]
    hc = {x['key']: x for x in hour_check(now, today, {'OC_KEY_A1': {'cap': '02:40', 'until': '00:00'}}, kd, rows[1],
                                          {'OC_KEY_A1': '0'}, ('stealth/crouton-alpha',))}
    t(hc['OC_KEY_A1']['verdict'] == 'FALLBACK' and 'CAPPED since 02:40Z' in hc['OC_KEY_A1']['why']
      and 'r0 has 6 cards open' in hc['OC_KEY_A1']['why'], 'a capped key: FALLBACK, its reset, and the cards open on its runner (the loss)')
    t(hc['ORCA_KEY_A2']['verdict'] == 'OK', 'an Orca key at 30 of a 35 share by 03:30Z, 7 in the last hour: OK')
    t(hc['ORCA_KEY_A3']['verdict'] == 'FALLBACK' and 'ends' in hc['ORCA_KEY_A3']['why'],
      'an Orca key at 35 by 03:30Z, 32 in the last hour: its day ends before 23:00Z, FALLBACK')
    t(hc['OC_KEY_A2']['verdict'] == 'FALLBACK' and 'ends' in hc['OC_KEY_A2']['why'],
      'an OpenCode key at 150 of a 175 share, but 120 an hour on a 1,200 day ends before 23:00Z: FALLBACK')
    t(hc['NOUS_KEY_A1']['verdict'] == 'WATCH', 'a key with no day cap (Nous) is watched, never handed over')
    # 11-06 (engine DM 67039): the advice names the SAME key's unlimited model when the roster table has one
    by_key = {'OC_KEY_A1': ['opencode-go/crouton-alpha-free', 'opencode/pulse-alpha-free']}
    hu = {x['key']: x for x in hour_check(now, today, {'OC_KEY_A1': {'cap': '02:40', 'until': '00:00'}}, kd, rows[1], {'OC_KEY_A1': '0'},
                                          ('stealth/crouton-alpha',), by_key)}
    t('small cards go to opencode-go/crouton-alpha-free, opencode/pulse-alpha-free;' in hu['OC_KEY_A1']['why']
      and 'stealth/crouton-alpha' not in hu['OC_KEY_A1']['why'] and 'stealth/crouton-alpha' in hu['OC_KEY_A2']['why'],
      '11-06: a capped OpenCode key\'s advice names its own unlimited models; a key with none keeps the fleet-wide one')
    tmp_r = os.path.join(d, 'ai_fleet.json')
    with open(tmp_r, 'w', encoding='utf-8') as f:
        _json.dump({'unlimited_by_key': {'OC_KEY_A1': [{'provider': 'opencode', 'model': 'm1'}, {'provider': 'opencode', 'model': 'm2'}]}}, f)
    t(roster_unlimited(tmp_r) == {'OC_KEY_A1': ['m1', 'm2']} and roster_unlimited(os.path.join(d, 'none.json')) == {},
      '11-06: roster_unlimited reads the roster table as {key: [models]}; an unreadable roster gives {}')
    ah = hour_check(now, [{'key': 'OC_KEY_A3', 'calls': 300, 'hours': [300] + [0] * 23}], {}, kd, rows[1], {})
    t(ah[0]['verdict'] == 'FALLBACK' and ah[0]['why'].startswith('AHEAD'),
      'an OpenCode key at 300 by 03:30Z against a 175 share (silent since 01Z): AHEAD of its pace, FALLBACK')
    down = [{'key': k, 'calls': 500, 'hours': [100, 100, 100, 0] + [0] * 20} for k in CROUTON_KEYS]
    quiet = [{'key': k, 'calls': 500, 'hours': [100, 100, 0, 0] + [0] * 20} for k in CROUTON_KEYS]
    hd = [x for x in hour_check(now, quiet, {}, kd, rows[1], {}, ('stealth/crouton-alpha',)) if x['key'] == 'CROUTON']
    t(hd and 'CROUTON DOWN' in hd[0]['why'] and 'VERCEL' in hd[0]['why'],
      'every Crouton key silent this hour and the last with cards open: CROUTON DOWN and the fallback order')
    t(not [x for x in hour_check(now, down, {}, kd, rows[1], {}) if x['key'] == 'CROUTON'],
      'a Crouton key that called in the last hour: no CROUTON DOWN line')
    shutil.rmtree(d, ignore_errors=True)
    print('FLEET_BUDGET HOUR SELFTEST: %d of %d' % (sum(ok), len(ok)))
    lr = [{'day': 'D1', 'key': 'OC_KEY_A1', 'calls': 36581, 'cap': '18:51'}, {'day': 'D2', 'key': 'OC_KEY_A1', 'calls': 4226, 'cap': '02:32'},
          {'day': 'D2', 'key': 'OR_KEY_A1', 'calls': 53965, 'cap': None}, {'day': 'D0', 'key': 'ORCA_KEY_A1', 'calls': 8002, 'cap': '18:51'}]
    L = learn(lr, ['D1', 'D2'])
    t(L.get('OC_KEY_A1', {}).get('day') == 36581, 'learn: a capped key is paced to the MOST it gave on a capped day (36,581, not 4,226)')
    t('OR_KEY_A1' not in L, 'learn: a key with no cap runs with no pace, however many calls it made')
    t('ORCA_KEY_A1' not in L, 'learn: a cap outside the learned days does not pace the key')
    kdl = {'opencode': 3000, 'google': 1000, '_learned': {'OC_KEY_A2': 37345}}
    rows_l = [{'key': 'OC_KEY_A2', 'calls': 100, 'hours': [100] + [0] * 23}, {'key': 'OC_KEY_A1', 'calls': 100, 'hours': [100] + [0] * 23}]
    hl = {x['key']: x for x in hour_check(1793836800 + 1800, rows_l, {}, kdl)}
    t(hl['OC_KEY_A2']['budget'] == 37345 and hl['OC_KEY_A1']['budget'] is None and hl['OC_KEY_A1']['verdict'] == 'WATCH',
      'hour: a learned key is checked against its learned day (37,345), a key the file does not name is unpaced (WATCH), never 3000')
    return 0 if all(ok) else 1


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(selftest() or budget_selftest())
    if '--measure' in sys.argv:
        sys.exit(measure_main(sys.argv[1:]))
    if '--hour' in sys.argv:
        sys.exit(hour_main(sys.argv[1:]))
    if '--learn' in sys.argv:
        sys.exit(learn_main(sys.argv[1:]))
    sys.exit(main())
