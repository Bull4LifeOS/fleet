#!/usr/bin/env python3
"""card_rating.py - each model's measured power on each kind of card, and the rules that send it the cards it can do
(engine, 2026-11-03).

The admin 11-03 15:3xZ: "if you would build rating system for the tasks you send the agents of the free fleet and what
you give the 4.1 flash (go plan) to do + the most difficult tasks you take your self ... with good rating system and fall
backs ... sending the right agents to the right tasks by there powers". The benchmarks could not tell: inkling-small
(OpenRouter, "weak" on paper) passed 23 of 29 take-profit cards, iceman 22 of 140.

The record: every closed card of the room lane (the hub's done-r<N> files: the card, the model that closed it, PASS or
SPENT), kept in ROWS so the record outlives the hub's short lists. A card's kind is its title's first word (invent,
build, tests, branch, system, merge, review; a [master] card is 'master').

The rules (written into ai_fleet.json 'card_rating'; engine_mcp.my_tasks reads them for the seat's model):
  rate     a model's pass rate on a kind, (passes + 1) / (cards + 2), and over all its cards
  skip     a kind a model has MIN_CARDS or more cards of and passes at under SKIP_BELOW of the fleet's rate on that kind:
           its seat never takes that kind (iceman on invent: 17 % against the fleet's 41 %)
  prefer   a kind a model passes at PREFER_FROM of the fleet's rate or more: its seat takes that kind first
  weak     a model with MIN_CARDS or more cards whose rate over all of them is under SKIP_BELOW of the fleet's: no seat at
           all (roster_top5 reads it; the measured record outranks the benchmarks)
The [master] cards stay the Go builder's (B4L_TIER=big); the hardest work stays the leader's.

    python tools/card_rating.py --show       the table and the rules
    python tools/card_rating.py --apply      collect, then write the rules into ai_fleet.json
    python tools/card_rating.py --selftest
"""
import json
import os
import re
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROSTER = os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane', 'ai_fleet.json')
ROWS = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'card_rating_rows.jsonl')
RUNNERS = list(__import__('fleet_kept').ALL_RUNNERS)    # 11-05: was range(10)
MIN_CARDS = 6               # a rule needs this many closed cards of the model (on that kind, or in all)
SKIP_BELOW = 0.5            # under half the fleet's rate: skip the kind (or, over all its cards, the model is weak)
PREFER_FROM = 1.25          # a quarter above the fleet's rate: the kind goes first


def kind(title):
    t = (title or '').lower().strip()
    if '[master]' in t:
        return 'master'
    m = re.match(r'[a-z_]+', t)
    return m.group(0) if m else 'other'


def collect(read=None, path=ROWS):
    """the hub's closed cards added to ROWS (one row per card, run and model); returns every row"""
    if read is None:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import fleet_queue as Q
        read = Q.cc_read
    rows = load(path)
    seen = {(r['id'], r.get('run'), r['model']) for r in rows}
    new = []
    for r in RUNNERS:
        d = read('done-r%s' % r) or {}
        for x in (d.get('tasks') or []) + (d.get('older') or []):
            if not x.get('model') or x.get('verdict') not in ('PASS', 'SPENT'):
                continue
            k = (x.get('id'), x.get('run'), x['model'])
            if k in seen:
                continue
            seen.add(k)
            new.append({'id': x.get('id'), 'run': x.get('run'), 'model': x['model'], 'kind': kind(x.get('title')),
                        'pass': x.get('verdict') == 'PASS', 'at': x.get('at'), 'runner': r})
    if new:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'a', encoding='utf-8', newline='\n') as f:
            for n in new:
                f.write(json.dumps(n) + '\n')
    return rows + new


def load(path=ROWS):
    out = []
    try:
        for line in open(path, encoding='utf-8'):
            try:
                out.append(json.loads(line))
            except ValueError:
                pass
    except OSError:
        pass
    return out


def table(rows):
    fleet, models = {}, {}
    for r in rows:
        for d in (fleet.setdefault(r['kind'], [0, 0]), models.setdefault(r['model'], {}).setdefault(r['kind'], [0, 0])):
            d[0] += 1
            d[1] += 1 if r['pass'] else 0
    return fleet, models


def rate(n, p):
    return (p + 1.0) / (n + 2.0)


def rules(rows):
    fleet, models = table(rows)
    all_n = sum(v[0] for v in fleet.values())
    all_p = sum(v[1] for v in fleet.values())
    out = {'built': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'cards': all_n, 'fleet_rate': round(rate(all_n, all_p), 3),
           'by': 'tools/card_rating.py: min %d cards, skip under %.2f of the fleet, prefer from %.2f' % (MIN_CARDS, SKIP_BELOW, PREFER_FROM),
           'fleet': {k: [n, p, round(rate(n, p), 3)] for k, (n, p) in sorted(fleet.items())},
           'models': {}, 'skip': {}, 'prefer': {}, 'weak': {}}
    for m, kinds in sorted(models.items()):
        n = sum(v[0] for v in kinds.values())
        p = sum(v[1] for v in kinds.values())
        out['models'][m] = {'cards': n, 'passed': p, 'rate': round(rate(n, p), 3),
                            'kinds': {k: [kn, kp, round(rate(kn, kp), 3)] for k, (kn, kp) in sorted(kinds.items())}}
        for k, (kn, kp) in kinds.items():
            if kn < MIN_CARDS or k == 'master':
                continue
            fr = rate(*fleet[k])
            if rate(kn, kp) < SKIP_BELOW * fr:
                out['skip'].setdefault(m, []).append(k)
            elif rate(kn, kp) >= PREFER_FROM * fr:
                out['prefer'].setdefault(m, []).append(k)
        if n >= MIN_CARDS and rate(n, p) < SKIP_BELOW * out['fleet_rate']:
            out['weak'][m] = 'passed %d of %d closed cards (%.0f %%; the fleet %.0f %%)' % (p, n, 100 * rate(n, p), 100 * out['fleet_rate'])
    return out


def selftest():
    ok = 0
    rows = [{'id': 'a%d' % i, 'model': 'ice', 'kind': 'invent', 'pass': i < 2} for i in range(12)] + \
           [{'id': 'b%d' % i, 'model': 'beam', 'kind': 'invent', 'pass': i < 9} for i in range(12)] + \
           [{'id': 'c%d' % i, 'model': 'ink', 'kind': 'invent', 'pass': i < 7} for i in range(8)] + \
           [{'id': 'd%d' % i, 'model': 'ink', 'kind': 'build', 'pass': False} for i in range(6)] + \
           [{'id': 'e%d' % i, 'model': 'beam', 'kind': 'build', 'pass': i < 4} for i in range(6)] + \
           [{'id': 'f%d' % i, 'model': 'new', 'kind': 'build', 'pass': False} for i in range(3)]
    r = rules(rows)
    assert r['skip'].get('ice') == ['invent'] and 'ice' in r['weak'], r; ok += 1             # 2 of 12 against the fleet's half: out
    assert r['skip'].get('ink') == ['build'] and 'invent' in r['prefer'].get('ink', []) and 'ink' not in r['weak'], r; ok += 1   # good at one kind, kept off the other
    assert 'new' not in r['skip'] and 'new' not in r['weak'], r; ok += 1                    # 3 cards decide nothing
    assert kind('invent ladder: x') == 'invent' and kind('build [master] y') == 'master' and kind('tests: z') == 'tests'; ok += 1
    import tempfile
    p = os.path.join(tempfile.mkdtemp(), 'rows.jsonl')
    done = {'done-r0': {'tasks': [{'id': 'PJ1', 'run': '9', 'model': 'm', 'title': 'invent x: y', 'verdict': 'PASS'},
                                  {'id': 'PJ2', 'run': '9', 'model': 'm', 'title': 'tests: y', 'verdict': 'VOID'}]}}
    a = collect(lambda s: done.get(s), p)
    b = collect(lambda s: done.get(s), p)
    assert len(a) == 1 and len(b) == 1 and len(load(p)) == 1; ok += 1                     # a card counts once; only PASS / SPENT
    print('CARD_RATING SELFTEST: %d of 5' % ok)
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    rows = collect()
    r = rules(rows)
    print('%d closed cards; the fleet passes %.0f %%' % (r['cards'], 100 * r['fleet_rate']))
    for k, (n, p, x) in r['fleet'].items():
        print('  kind %-8s %4d cards %4d passed (%.0f %%)' % (k, n, p, 100 * x))
    for m, v in sorted(r['models'].items(), key=lambda kv: -kv[1]['rate']):
        print('  %-46s %4d cards %3.0f %%  skip %-16s prefer %-16s %s' % (m, v['cards'], 100 * v['rate'], ','.join(r['skip'].get(m, [])) or '-',
                                                                    ','.join(r['prefer'].get(m, [])) or '-', 'WEAK' if m in r['weak'] else ''))
    if '--apply' in argv:
        ro = json.load(open(ROSTER, encoding='utf-8'))
        ro['card_rating'] = {k: r[k] for k in ('built', 'by', 'cards', 'fleet_rate', 'fleet', 'skip', 'prefer', 'weak')}
        ro['card_rating']['rates'] = {m: v['rate'] for m, v in r['models'].items()}
        ro['card_rating']['cards_by_model'] = {m: v['cards'] for m, v in r['models'].items()}
        ro['card_rating']['min_cards'] = MIN_CARDS
        open(ROSTER + '.tmp', 'w', encoding='utf-8', newline='\n').write(json.dumps(ro, indent=1, ensure_ascii=False) + '\n')
        os.replace(ROSTER + '.tmp', ROSTER)
        print('written ai_fleet.json card_rating: %d skip rules, %d prefer rules, %d weak' % (
            sum(map(len, r['skip'].values())), sum(map(len, r['prefer'].values())), len(r['weak'])))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
