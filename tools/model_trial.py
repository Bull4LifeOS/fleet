#!/usr/bin/env python3
"""model_trial.py - every new free, stealth or preview model gets a real 20-card trial on the runners (engine, 2026-11-05).

The admin 11-05 18:3xZ: "your scoring is failing; you never set up free agents on other providers because you never scored
them, never reviewed new models in our suppliers; give a few daily tasks to some agents so the providers and our agents stay
current". The census (tools/model_census.py) lists every model our keys reach; a model with fewer than CARDS closed room cards
has no score of ours, so roster_top5 never seated it and it never earned one. This tool closes that loop, with no leader:

  pick    from the census: every free / stealth / preview model (not go-quota, not paid) with fewer than CARDS closed room
          cards (card_rating) and no record of ours, not seated now, not measured weak, its provider's key held by a main
          runner. Order: stealth, preview, free; a model in pool_out 1.5 classes later, an Orca one (a tight key day) half
          a class later; then the bigger context.
  open    at most one trial a provider at a time and MAX_ACTIVE in all, at most MAX_NEW_DAY new ones a UTC day: the model
          gets ONE seat on the main runner that holds its key and has the fewest seats. roster_top5 --apply places it
          (roster 'trials'; counted apart from MAX_SEATS, like a lane), with no fallback; room_swap.lane_hold keeps it on its
          own model (it waits on its own key, KEY_DAY paces an OpenCode key) and it takes every kind of card, kill and
          tests too, so the trial is the fleet's real work (NO-LIMITED-RULE 11-13: every seat does, so the point is the
          measurement, not a permission).
  close   at CARDS closed cards since it opened (card_rating rows: the card, the model that closed it, PASS or SPENT): the
          verdict is 'seat' at PASS_SEAT or more, else 'skip'. Then the census scores it by its cards and roster_top5 seats
          it by that score (a preview model only with a 'seat' verdict). A trial with no call in NO_CALL_HOURS, or short of
          CARDS after MAX_HOURS, ends with what it measured and is picked again after RETRY_DAYS.
  calls   a card's calls: the seat-calls of the trial model in the proving-day samples since it opened, over its cards.

The state is the laptop's (STATE, beside the census); the orchestrator's 6-hour census step runs --tick (fleet_ctl verb
models.trial) before roster.top5, which seats the trials and pushes the roster.

    python tools/model_trial.py --show            the trials open and ended, and the next picks
    python tools/model_trial.py --tick            close finished trials, open new ones (writes STATE and trials.md)
    python tools/model_trial.py --selftest
"""
import json
import os
import re
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
HOME_DIR = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'router_home', 'census')
STATE = os.path.join(HOME_DIR, 'trials.json')
CENSUS = os.path.join(HOME_DIR, 'census.json')
ROSTER = os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane', 'ai_fleet.json')
SAMPLES = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'proving_day.jsonl')

CARDS = 20               # the trial: this many closed cards (model_census.CARD_MIN scores a model from this many)
PASS_SEAT = 0.80         # FLEET_GOAL_1105 section 3: a new model joins at 80 % passed or more
MAX_ACTIVE = 4           # trial seats at once (one a provider), counted apart from roster_top5.MAX_SEATS
MAX_NEW_DAY = 4          # new trials a UTC day
MAX_HOURS = 48           # a trial ends with what it has after this long
NO_CALL_HOURS = 12       # a trial seat with no call this long after it opened: no answer on the runners
RETRY_DAYS = 7           # an unfinished trial's model is picked again after this many days
CLASS_ORDER = {'stealth': 0, 'preview': 1, 'free': 2, 'go-free': 2}
# google: the Gemini keys' day (28-564 calls on 11-05) cannot carry 20 cards; their order is the admin's (GOOGLE_ORDER)
NO_TRIAL_PROVIDERS = ('google',)
# not a coding chat model: pictures, speech, translation, detection, a domain model, a router that picks any model
NOT_CODE = ('vision', 'translate', 'detector', 'clip', 'deplot', 'kosmos', 'fuyu', 'neva', 'vila', 'calibration', 'chatqa',
            'palmyra-med', 'palmyra-fin', 'creative', 'cosmos', 'riva', 'omni', 'guard', 'router/free', 'orcarouter',
            'orcaverify')
# Orca: 272-532 calls a key on 11-05 (FLEET_GOAL_1105 section 1), so its trials come after the other providers' of a class
TIGHT_DAY = ('orca',)
MIN_PARAMS_B = 20        # a model whose name says fewer billion parameters is too small for the room's cards


def now_iso(t=None):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t if t is not None else time.time()))


def parse_iso(s):
    try:
        import calendar
        return calendar.timegm(time.strptime(str(s)[:19], '%Y-%m-%dT%H:%M:%S'))
    except (TypeError, ValueError):
        return 0


def load(path, default):
    try:
        return json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return default


def save(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    open(tmp, 'w', encoding='utf-8', newline='\n').write(json.dumps(obj, indent=1, ensure_ascii=False) + '\n')
    os.replace(tmp, path)


def full_name(provider, model):
    """the name a seat runs and card_rating records (roster_top5.full_name)"""
    if provider == 'opencode-go':
        return 'opencode-go/' + model
    if provider == 'opencode':
        return 'opencode/' + model
    return model


def seat_provider(provider):
    return 'opencode' if provider in ('opencode', 'opencode-go') else provider


KEY_PROVIDER = (('OC_KEY_', 'opencode'), ('OR_KEY_', 'openrouter'), ('NOUS_KEY_', 'nous'), ('ORCA_KEY_', 'orca'),
                ('VERCEL_', 'vercel'), ('NVIDIA_KEY_', 'nvidia'), ('GEMINI_KEY_', 'google'))


def key_provider(key):
    return next((p for pre, p in KEY_PROVIDER if str(key).startswith(pre)), None)


def params_b(model):
    """the billions of parameters a model's name says (the first '<n>b'), None when it says none"""
    m = re.search(r'(?<![a-z0-9.])(\d+(?:\.\d+)?)b(?![a-z])', model.lower().split('/')[-1])
    return float(m.group(1)) if m else None


def family(model):
    f = model.split('/')[-1].lower().replace(':free', '')
    return re.sub(r'-free$', '', f)


def main_runners(roster, kept):
    lanes = (roster or {}).get('lanes') or {}
    return [r for r in kept if r not in lanes]


def seated(roster):
    return {s.get('model') for seats in ((roster or {}).get('runners') or {}).values() for s in seats}


def candidates(census, roster, rating, held, kept, trials, now=None):
    """[(order, census row, full name)] best first: the models with no score of ours that a main runner's key reaches"""
    now = now or time.time()
    cards = (rating or {}).get('cards_by_model') or {}
    weak = (rating or {}).get('weak') or {}
    weak_f = {family(n) for n in weak}
    by_norm = {}
    for n, k in cards.items():                               # one model under its names (model_census.norm), summed
        f = family(n)
        by_norm[f] = by_norm.get(f, 0) + int(k or 0)
    pool_out = set((roster or {}).get('pool_out') or [])
    on_seat = seated(roster)
    main = main_runners(roster, kept)
    keys_main = {k for r in main for k in held.get(r, ())}
    active = {t['model'] for t in (trials.get('active') or {}).values()}
    ended = trials.get('results') or {}
    out = []
    for m in (census or {}).get('models') or []:
        cls, prov, mid = m.get('class'), m.get('provider'), str(m.get('model') or '')
        if cls not in CLASS_ORDER or prov in NO_TRIAL_PROVIDERS or m.get('reach') not in ('http', 'opencode-cli'):
            continue
        name = full_name(prov, mid)
        low = mid.lower()
        if any(w in low for w in NOT_CODE):
            continue
        pb = params_b(mid)
        if pb is not None and pb < MIN_PARAMS_B:
            continue
        if (m.get('context') or 0) and int(m['context']) < 32000:
            continue
        if name in on_seat or name in active or mid in on_seat:
            continue
        untried = bool(m.get('untried'))                        # STEALTH-SEAT: a listed stealth model no key measured yet
        if not untried and (by_norm.get(family(mid), 0) >= CARDS or ((m.get('own') or {}).get('cards') or 0) >= 5):
            continue                                         # scored: card_rating or the loop's own record
        if name in weak or family(mid) in weak_f:
            continue                                         # measured weak on our own cards (card_rating)
        r = ended.get(name)
        if r and (r.get('cards', 0) >= CARDS or now - parse_iso(r.get('ended')) < RETRY_DAYS * 86400):
            continue
        keys = [k for k in m.get('keys') or [] if k in keys_main and key_provider(k) == seat_provider(prov)]
        if not keys:
            continue
        # a model the leader took out of the swap pools drops one and a half classes (a stealth one still before the free
        # ones), a provider whose key day is tight half a class
        rank = CLASS_ORDER[cls] + (1.5 if (name in pool_out or mid in pool_out) else 0) + (0.5 if prov in TIGHT_DAY else 0)
        order = (rank, -(int(m.get('context') or 0)), name)
        out.append((order, dict(m, keys=keys), name))
    return sorted(out, key=lambda x: x[0])


def place(row, roster, held, kept, trials):
    """(runner, key) for a trial seat: the main runner holding one of its keys with the fewest seats (trials included)"""
    count = {r: len(((roster or {}).get('runners') or {}).get(r) or []) for r in main_runners(roster, kept)}
    for t in (trials.get('active') or {}).values():
        count[t['runner']] = count.get(t['runner'], 0) + 1
    busy_keys = {t['key'] for t in (trials.get('active') or {}).values()}
    opts = [(k in busy_keys, count.get(r, 0), int(r), r, k) for r in main_runners(roster, kept) for k in row['keys'] if k in held.get(r, ())]
    if not opts:
        return None
    _b, _n, _i, r, k = sorted(opts)[0]
    return r, k


def trial_rows(rows, model, since_t):
    return [x for x in rows if x.get('model') == model and parse_iso(x.get('at')) >= since_t]


def calls_since(model, since_t, path=SAMPLES):
    """the trial model's seat-calls since it opened: (agent, second) pairs in the proving-day samples"""
    seen = set()
    day0 = now_iso(since_t)[:10]
    try:
        f = open(path, encoding='utf-8')
    except OSError:
        return None
    with f:
        for line in f:
            if line[7:17] < day0 or model not in line:       # '{"at":"YYYY-MM-DD...' and a cheap filter first
                continue
            try:
                row = json.loads(line)
            except ValueError:
                continue
            for tab in (row.get('runners') or {}).values():
                for s in (tab or {}).get('seats') or []:
                    if s.get('model') != model:
                        continue
                    for c in s.get('calls') or []:
                        if c >= since_t:
                            seen.add((s.get('agent'), int(c)))
    return len(seen)


def verdict(t, rows, calls, now):
    """(verdict, why) for an open trial, or None while it runs"""
    n = len(rows)
    p = sum(1 for x in rows if x.get('pass'))
    age = now - float(t['since_t'])
    if n >= CARDS:
        rate = p / float(n)
        return ('seat' if rate >= PASS_SEAT else 'skip'), 'passed %d of %d cards (%.0f %%, the bar %.0f %%)' % (p, n, 100 * rate, 100 * PASS_SEAT)
    if not calls and age >= NO_CALL_HOURS * 3600:
        return 'no-answer', 'no call in %.0f h on runner %s (%s): the runners got no answer' % (age / 3600, t['runner'], t['key'])
    if age >= MAX_HOURS * 3600:
        return 'short', '%d of %d cards in %.0f h (%d passed)' % (n, CARDS, age / 3600, p)
    return None


def tick(census, roster, rating_rows, held, kept, trials, now=None, calls_of=None, opened_max=MAX_NEW_DAY):
    """the state after one tick: finished trials closed (results), free provider slots filled. Returns (trials, log lines)"""
    now = now or time.time()
    calls_of = calls_of or calls_since
    trials = {'active': dict(trials.get('active') or {}), 'results': dict(trials.get('results') or {}),
              'opened': dict(trials.get('opened') or {})}
    log = []
    for name, t in list(trials['active'].items()):
        rows = trial_rows(rating_rows, name, float(t['since_t']))
        calls = calls_of(name, float(t['since_t']))
        v = verdict(t, rows, calls, now)
        t.update(cards=len(rows), passed=sum(1 for x in rows if x.get('pass')), calls=calls, checked=now_iso(now))
        if v is None:
            log.append('RUNS %s on r%s %s: %d of %d cards, %s calls' % (name, t['runner'], t['key'], len(rows), CARDS, calls))
            continue
        res = dict(t, verdict=v[0], why=v[1], ended=now_iso(now),
                   calls_a_card=(round(calls / float(len(rows))) if calls and rows else None),
                   kinds=sorted({x.get('kind') for x in rows}))
        trials['results'][name] = res
        del trials['active'][name]
        log.append('ENDED %s: %s, %s' % (name, v[0], v[1]))
    rating = {'cards_by_model': {}, 'weak': {}}
    for x in rating_rows:
        rating['cards_by_model'][x['model']] = rating['cards_by_model'].get(x['model'], 0) + 1
    rating['weak'] = (roster or {}).get('card_rating', {}).get('weak') or {}
    day = now_iso(now)[:10]
    trials['opened'] = {d: n for d, n in trials['opened'].items() if d >= now_iso(now - 7 * 86400)[:10]}
    busy = {seat_provider(t['provider']) for t in trials['active'].values()}
    for _o, row, name in candidates(census, roster, rating, held, kept, trials, now):
        if len(trials['active']) >= MAX_ACTIVE or trials['opened'].get(day, 0) >= opened_max:
            break
        sp = seat_provider(row['provider'])
        if sp in busy:
            continue
        at = place(row, roster, held, kept, trials)
        if not at:
            continue
        r, k = at
        trials['active'][name] = {'model': name, 'census_model': row['model'], 'provider': row['provider'], 'class': row['class'],
                                  'runner': r, 'key': k, 'since': now_iso(now), 'since_t': now, 'cards': 0, 'passed': 0}
        trials['opened'][day] = trials['opened'].get(day, 0) + 1
        busy.add(sp)
        log.append('OPENED %s (%s, %s) on r%s %s' % (name, row['provider'], row['class'], r, k))
    return trials, log


def as_md(trials, nxt=()):
    L = ['# Model trials (engine, tools/model_trial.py, %s)' % now_iso(), '',
         'Each new free / stealth / preview model gets one seat on a main runner until it closes %d real room cards; '
         'card_rating scores it, roster_top5 seats it by that score (verdict seat at %.0f %% passed or more).' % (CARDS, 100 * PASS_SEAT), '',
         '| model | provider | runner, key | opened | cards | pass % | calls a card | verdict |', '|---|---|---|---|---|---|---|---|']
    for name, t in sorted((trials.get('active') or {}).items()):
        n = t.get('cards') or 0
        L.append('| %s | %s | r%s %s | %s | %d | %s | %s | on trial |' % (
            name, t['provider'], t['runner'], t['key'], t['since'][:16], n, ('%.0f' % (100.0 * t.get('passed', 0) / n)) if n else '-',
            (round(t['calls'] / float(n)) if t.get('calls') and n else '-')))
    for name, t in sorted((trials.get('results') or {}).items(), key=lambda kv: kv[1].get('ended') or '', reverse=True):
        n = t.get('cards') or 0
        L.append('| %s | %s | r%s %s | %s | %d | %s | %s | %s: %s |' % (
            name, t['provider'], t['runner'], t['key'], t['since'][:16], n, ('%.0f' % (100.0 * t.get('passed', 0) / n)) if n else '-',
            t.get('calls_a_card') or '-', t['verdict'], t['why']))
    if nxt:
        L += ['', 'Next picks (one a provider, %d at once): %s' % (MAX_ACTIVE, ', '.join(nxt))]
    return '\n'.join(L) + '\n'


def roster_trials(trials):
    """what roster_top5 writes into the roster: the open trials' seats and the models a trial passed"""
    act = {n: {'key': t['key'], 'runner': t['runner'], 'provider': seat_provider(t['provider']), 'since': t['since']}
           for n, t in sorted((trials.get('active') or {}).items())}
    passed = sorted(n for n, t in (trials.get('results') or {}).items() if t.get('verdict') == 'seat')
    return act, passed


def live_inputs():
    import card_rating as CR
    from fleet_kept import KEPT, HELD
    rows = CR.collect()
    return load(CENSUS, {}), load(ROSTER, {}), rows, HELD, KEPT


def selftest():
    ok = 0
    held = {'0': {'OC_KEY_A1', 'VERCEL_AI_GATEWAY_KEY', 'NVIDIA_KEY_A1', 'OR_KEY_A1'}, '1': {'OC_KEY_A2', 'OR_KEY_A2'},
            '2': {'OC_KEY_A3', 'NVIDIA_KEY_A3'}, '3': {'OR_KEY_A1'}}
    kept = ('0', '1', '2', '3')
    roster = {'lanes': {'3': {}}, 'pool_out': ['stealth/glyph-cluster'],
              'runners': {'0': [{'model': 'reflection/beam-free'}] * 6, '1': [{'model': 'stealth/crouton-alpha'}] * 3,
                          '2': [{'model': 'google/diffusiongemma-26b-a4b-it'}] * 4, '3': [{'model': 'stealth/crouton-alpha'}] * 10},
              'card_rating': {'weak': {'stepfun/step-3.7-flash:free': 'measured'}}}
    census = {'models': [
        {'provider': 'vercel', 'model': 'stealth/glyph-cluster', 'class': 'stealth', 'reach': 'http', 'keys': ['VERCEL_AI_GATEWAY_KEY']},
        {'provider': 'opencode', 'model': 'pulse-alpha-free', 'class': 'preview', 'reach': 'opencode-cli', 'keys': ['OC_KEY_A1', 'OC_KEY_A2', 'OC_KEY_A3']},
        {'provider': 'opencode', 'model': 'crouton-alpha-free', 'class': 'preview', 'reach': 'opencode-cli', 'keys': ['OC_KEY_A1']},
        {'provider': 'nvidia', 'model': 'stepfun-ai/step-5-preview', 'class': 'preview', 'reach': 'http', 'keys': ['NVIDIA_KEY_A1', 'NVIDIA_KEY_A3']},
        {'provider': 'nvidia', 'model': 'moonshotai/kimi-k2.6', 'class': 'free', 'reach': 'http', 'keys': ['NVIDIA_KEY_A1', 'NVIDIA_KEY_A3'], 'context': 256000},
        {'provider': 'nvidia', 'model': 'mistralai/mistral-7b-instruct-v0.3', 'class': 'free', 'reach': 'http', 'keys': ['NVIDIA_KEY_A1']},
        {'provider': 'nvidia', 'model': 'nvidia/riva-translate-4b-instruct', 'class': 'free', 'reach': 'http', 'keys': ['NVIDIA_KEY_A1']},
        {'provider': 'nvidia', 'model': 'google/diffusiongemma-26b-a4b-it', 'class': 'free', 'reach': 'http', 'keys': ['NVIDIA_KEY_A1']},
        {'provider': 'nous', 'model': 'stepfun/step-3.7-flash:free', 'class': 'free', 'reach': 'http', 'keys': ['NOUS_KEY_A1']},
        {'provider': 'openrouter', 'model': 'dots-studio/dots-3-note-preview:free', 'class': 'preview', 'reach': 'http', 'keys': ['OR_KEY_A1', 'OR_KEY_A2']},
        {'provider': 'openrouter', 'model': 'recursive/flint-v1.0:free', 'class': 'free', 'reach': 'http', 'keys': ['OR_KEY_A1']},
        {'provider': 'google', 'model': 'gemini-3.7-flash', 'class': 'free', 'reach': 'http', 'keys': ['GEMINI_KEY_A1']},
        {'provider': 'opencode-go', 'model': 'kimi-k3', 'class': 'go-quota', 'reach': 'opencode-cli', 'keys': ['OC_KEY_A1']}]}
    crouton = [{'id': 'C%d' % i, 'model': 'stealth/crouton-alpha', 'kind': 'kill', 'pass': True, 'at': '2026-11-05T10:00:00Z'} for i in range(25)]
    trials = {}
    t0 = parse_iso('2026-11-05T20:00:00Z')
    cands = [c[2] for c in candidates(census, roster, {'cards_by_model': {'stealth/crouton-alpha': 25}, 'weak': roster['card_rating']['weak']},
                                      held, kept, trials, t0)]
    # crouton-alpha-free shares Crouton's 25 cards (one model under two names); the 7b, the translator, the seated
    # diffusiongemma, the measured-weak step-3.7, Gemini and the Go quota model are never picked
    # glyph-cluster is in pool_out: after the previews, still before every free model
    assert cands.index('stealth/glyph-cluster') == 3 and cands.index('moonshotai/kimi-k2.6') == 4 and 'opencode/crouton-alpha-free' not in cands and 'mistralai/mistral-7b-instruct-v0.3' not in cands \
        and 'nvidia/riva-translate-4b-instruct' not in cands and 'google/diffusiongemma-26b-a4b-it' not in cands \
        and 'stepfun/step-3.7-flash:free' not in cands and 'gemini-3.7-flash' not in cands and 'opencode-go/kimi-k3' not in cands, cands; ok += 1
    # STEALTH-SEAT: a model the census marks untried is picked even with the loop's own record (big-pickle had own.cards 30
    # and no room trial); without the mark the scored rule still drops it.
    _bp = {'models': [{'provider': 'opencode', 'model': 'big-pickle', 'class': 'stealth', 'reach': 'opencode-cli',
                       'keys': ['OC_KEY_A1'], 'own': {'cards': 30}}]}
    assert candidates(_bp, roster, {'cards_by_model': {}, 'weak': {}}, held, kept, {}, t0) == []
    _bp['models'][0]['untried'] = ['OC_KEY_A1']
    assert [c[2] for c in candidates(_bp, roster, {'cards_by_model': {}, 'weak': {}}, held, kept, {}, t0)] == \
        ['opencode/big-pickle'], candidates(_bp, roster, {'cards_by_model': {}, 'weak': {}}, held, kept, {}, t0)
    ok += 1
    calls = {}
    tr, log = tick(census, roster, crouton, held, kept, trials, t0, calls_of=lambda n, s: calls.get(n, 0))
    act = tr['active']
    # one trial a provider, MAX_ACTIVE in all; each on a main runner (never the lane r3) that holds its key, fewest seats first
    assert sorted(act) == ['dots-studio/dots-3-note-preview:free', 'opencode/pulse-alpha-free', 'stealth/glyph-cluster', 'stepfun-ai/step-5-preview'], act; ok += 1
    assert act['stealth/glyph-cluster']['runner'] == '0' and act['opencode/pulse-alpha-free']['runner'] == '1' \
        and act['stepfun-ai/step-5-preview']['runner'] == '2' and all(t['runner'] != '3' for t in act.values()), act; ok += 1
    # 20 closed cards: verdict by the pass rate; a seat with no call for NO_CALL_HOURS ends 'no-answer'; slots refill
    rows = crouton + [{'id': 'G%d' % i, 'model': 'stealth/glyph-cluster', 'kind': 'kill', 'pass': i < 17, 'at': '2026-11-05T22:00:00Z'} for i in range(20)] \
        + [{'id': 'P%d' % i, 'model': 'opencode/pulse-alpha-free', 'kind': 'tests', 'pass': i < 10, 'at': '2026-11-05T23:00:00Z'} for i in range(20)] \
        + [{'id': 'D%d' % i, 'model': 'dots-studio/dots-3-note-preview:free', 'kind': 'kill', 'pass': True, 'at': '2026-11-05T19:00:00Z'} for i in range(5)]
    calls = {'stealth/glyph-cluster': 2000, 'opencode/pulse-alpha-free': 1500, 'dots-studio/dots-3-note-preview:free': 50}
    tr2, log2 = tick(census, roster, rows, held, kept, tr, t0 + 13 * 3600, calls_of=lambda n, s: calls.get(n, 0), opened_max=8)
    res = tr2['results']
    assert res['stealth/glyph-cluster']['verdict'] == 'seat' and res['stealth/glyph-cluster']['calls_a_card'] == 100, res; ok += 1
    assert res['opencode/pulse-alpha-free']['verdict'] == 'skip' and res['stepfun-ai/step-5-preview']['verdict'] == 'no-answer', res; ok += 1
    # the dots cards closed before the trial opened do not count; dots made calls, so it runs on
    assert 'dots-studio/dots-3-note-preview:free' in tr2['active'] and tr2['active']['dots-studio/dots-3-note-preview:free']['cards'] == 0, tr2; ok += 1
    # the next free model of a provider whose trial ended takes the slot (NVIDIA kimi); an ended model is not picked again
    assert 'moonshotai/kimi-k2.6' in tr2['active'] and 'stepfun-ai/step-5-preview' not in tr2['active'] \
        and 'stealth/glyph-cluster' not in tr2['active'], tr2['active']; ok += 1
    # MAX_NEW_DAY: no new trial on a day that opened its share
    tr3, _ = tick(census, roster, rows, held, kept, {'active': {}, 'results': {}, 'opened': {'2026-11-05': MAX_NEW_DAY}}, t0,
                  calls_of=lambda n, s: 0)
    assert not tr3['active'], tr3; ok += 1
    a, p = roster_trials(tr2)
    assert p == ['stealth/glyph-cluster'] and set(a) == set(tr2['active']) and a['opencode/pulse-alpha-free' if 'opencode/pulse-alpha-free' in a else sorted(a)[0]]['key'], (a, p); ok += 1
    assert params_b('mistral-7b-instruct-v0.3') == 7 and params_b('nemotron-3-super-120b-a12b') == 120 and params_b('stealth/glyph-cluster') is None \
        and params_b('gemma-4-26b-a4b-it') == 26 and params_b('phi-3.5-moe-instruct') is None; ok += 1
    md = as_md(tr2, ['x'])
    assert '| stealth/glyph-cluster | vercel | r0 VERCEL_AI_GATEWAY_KEY |' in md and 'seat: passed 17 of 20' in md, md; ok += 1
    print('MODEL_TRIAL SELFTEST: %d of 12' % ok)
    return 0 if ok == 12 else 1


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    census, roster, rows, held, kept = live_inputs()
    trials = load(STATE, {})
    if '--tick' in argv:
        trials, log = tick(census, roster, rows, held, kept, trials)
        save(STATE, trials)
        for line in log:
            print(line)
    rating = {'cards_by_model': {}, 'weak': (roster.get('card_rating') or {}).get('weak') or {}}
    for x in rows:
        rating['cards_by_model'][x['model']] = rating['cards_by_model'].get(x['model'], 0) + 1
    nxt = [c[2] for c in candidates(census, roster, rating, held, kept, trials)][:8]
    md = as_md(trials, nxt)
    if '--tick' in argv:
        open(os.path.join(HOME_DIR, 'trials.md'), 'w', encoding='utf-8', newline='\n').write(md)
    print(md)
    print('MODEL TRIAL: %d open, %d ended, census of %s' % (len(trials.get('active') or {}), len(trials.get('results') or {}),
                                                           census.get('written')))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
