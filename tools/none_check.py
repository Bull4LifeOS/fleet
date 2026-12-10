#!/usr/bin/env python3
"""none_check.py - NONE-CHECK: is a free model's NONE right? (engine 12-07, row t_261207185421fffa3d)

A NONE answer was never checked, so a model that mostly says NONE looked free of faults (FLEET-TRUTH 12-07: 72 % of the
phones' judged answers). A seeded 5 % of each model's NONE answers on JUDGE-AUDIT cards is asked again, same brief, of a
SECOND free model. A quoted find from it is only a claim: it goes to the same refute card as every find, and the NONE counts
as wrong only when the find survives that card. judge_audit_cards.harvest calls see() per judged answer and run() once a pass.
The numbers per model: hub artifact none-check (type data).
"""
import hashlib
import json
import re
import time
import urllib.request

SHARE = 0.05                  # of each model's NONE answers
SECOND = ('nvidia/nemotron-3.5-super-vl:free', 'google/gemma-4-31b-it:free')     # both on the burst's free_models.txt
PROXY = 'http://127.0.0.1:18084/v1/chat/completions'     # tools/phone_proxy.py: it refuses any model OpenRouter prices
DAY_CAP = 200                 # calls a day: the key behind the proxy also feeds the phones
PER_PASS = 2                  # the fill pass runs every 120 s: it never waits on more
QUEUE_MAX = 40
FLAG_SHARE, FLAG_MIN = 0.30, 50
PUBLISH_S = 900
NONE_RX = re.compile(r'\W*NONE\b', re.I)
MODEL_RX = re.compile(r'(?m)^MODEL:[ \t]*(\S+)')
COUNTS = ('judged', 'credited', 'none', 'checked', 'found', 'wrong')


def state(st):
    n = st.setdefault('none', {})
    for k, v in (('models', {}), ('queue', []), ('day', ''), ('asked', 0), ('published', 0)):
        n.setdefault(k, v)
    return n


def _model(n, name):
    return n['models'].setdefault(name, dict.fromkeys(COUNTS, 0))


def sampled(model, card, share=SHARE):
    """seeded: the same card of the same model is always in or always out (pure)"""
    return int(hashlib.sha1(('none-check:%s:%s' % (model, card)).encode()).hexdigest()[:8], 16) < share * 0x100000000


def see(st, card, c, reply, answer, brief, credited, share=SHARE):
    """count one judged answer under the model its MODEL: line names (none named: not counted); queue a sampled NONE"""
    m = MODEL_RX.search(str(reply or ''))
    if not m:
        return
    n, name = state(st), m.group(1)
    d = _model(n, name)
    d['judged'] += 1
    d['credited'] += bool(credited)
    if credited or not NONE_RX.match(str(answer or '')):
        return
    d['none'] += 1
    if brief and len(n['queue']) < QUEUE_MAX and sampled(name, card, share):
        n['queue'].append({'card': card, 'c': dict(c), 'brief': brief, 'model': name})


def ask(model, brief, timeout=60):
    # reasoning off: measured 12-07, nemotron spent all 4000 tokens thinking and returned no text; off, it answers in 1 s
    body = json.dumps({'model': model, 'messages': [{'role': 'user', 'content': brief}], 'max_tokens': 4000,
                       'reasoning': {'enabled': False}}).encode()
    req = urllib.request.Request(PROXY, data=body, headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)['choices'][0]['message'].get('content') or ''


ASK_MIN_S = 10                # NC-BUDGET: a second model is asked only with this many seconds of the pass left


def _second(first, brief, call, log, left=None):
    """the reply of the first SECOND model that is not the first answerer and answers, or None (also when the pass's time is
    out: left() -> the seconds left, None for no deadline)"""
    for model in SECOND:
        if model.split(':')[0].split('/')[-1] in first:
            continue
        if left is not None and left() < ASK_MIN_S:
            return None
        try:
            return call(model, brief)
        except Exception as e:                                          # noqa: BLE001 - rate limit, proxy down: next model
            log('none_check: %s did not answer (%s)' % (model, type(e).__name__))
    return None


def run(st, h, judge, log=print, call=None, now=None, deadline=None):
    """count the finds whose refute card resolved, ask up to PER_PASS queued NONEs again, publish.
    judge(queued, reply) -> 'agrees' | 'found' (the find waits on its refute card) | 'unusable'.
    NC-BUDGET (engine 12-10, measured on phone_fill 12:48Z: harvest 135 s of a 186 s pass, the two second models answering
    HTTPError after their wait): deadline (time.monotonic()) ends the asks - none starts with under ASK_MIN_S left, and each
    waits at most the time left (60 s at most); the queued NONE waits for the next pass"""
    now = time.time() if now is None else now
    n = state(st)
    for j in st['judged'].values():
        if j.get('none_of') and j.get('noted') and not j.get('none_counted'):
            d = _model(n, j['none_of'])
            d['checked'] += 1
            d['wrong'] += not j.get('refuted')
            j['none_counted'] = True
    day = time.strftime('%Y-%m-%d', time.gmtime(now))
    if n['day'] != day:
        n['day'], n['asked'] = day, 0
    left = None if deadline is None else (lambda: deadline - time.monotonic())
    use = call or (ask if left is None else (lambda m, b: ask(m, b, timeout=max(1.0, min(60.0, left())))))
    for _i in range(PER_PASS):
        if not n['queue'] or n['asked'] >= DAY_CAP:
            break
        if left is not None and left() < ASK_MIN_S:
            log('none_check: the pass is out of time: %d NONE(s) wait for the next pass' % len(n['queue']))
            break
        q = n['queue'][0]
        n['asked'] += 1
        reply = _second(q['model'], q['brief'], use, log, left)
        if reply is None:
            break                                                      # stays queued for the next pass
        n['queue'].pop(0)
        what = judge(q, reply)
        if what == 'agrees':
            _model(n, q['model'])['checked'] += 1
        elif what == 'found':
            _model(n, q['model'])['found'] += 1
        log('none_check: %s NONE of %s on %s: %s' % (q['card'], q['model'], q['c'].get('row'), what))
    if n['models'] and now - n['published'] >= PUBLISH_S:
        try:
            h.call('/api/artifacts', {'slug': 'none-check', 'type': 'data', 'ext': 'json', 'history': False,
                                      'title': 'NONE-CHECK: wrong-NONE rate per free model',
                                      'body': json.dumps(report(st, now), indent=1)})
            n['published'] = now
        except Exception as e:                                          # noqa: BLE001 - the next pass publishes
            log('none_check: not published (%s)' % type(e).__name__)


def report(st, now=None):
    """wrong_none_rate = wrong / checked; a find still waiting on its refute card is in found, not yet in checked (pure).
    credited_pct leaves NONE out (engine 12-08: neither a win nor a loss), except a NONE found wrong, which is a failure."""
    models = {}
    for name, d in sorted(state(st)['models'].items()):
        rate = round(d['wrong'] / d['checked'], 3) if d['checked'] else None
        counted = d['judged'] - d['none'] + d['wrong']
        models[name] = {'judged': d['judged'], 'credited_pct': round(100.0 * d['credited'] / counted, 1) if counted else None,
                        'none_pct': round(100.0 * d['none'] / max(1, d['judged']), 1), 'checked': d['checked'],
                        'found': d['found'], 'wrong': d['wrong'], 'wrong_none_rate': rate,
                        'flagged': d['checked'] >= FLAG_MIN and rate > FLAG_SHARE}
    return {'schema': 'b4l.none_check/1', 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now)),
            'share_checked': SHARE, 'second_models': list(SECOND), 'flag': 'over %d %% on %d or more checks' % (
                FLAG_SHARE * 100, FLAG_MIN), 'cards': 'JUDGE-AUDIT', 'models': models}
