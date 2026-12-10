#!/usr/bin/env python3
"""card_pool.py - a reserve of fleet cards on the hub, for the GitHub loop job to post when the laptop is off (engine, 2026-11-05).

The admin, 11-05: "run the loop in the future from the runners and not from the machine". The loop job
(compute/fleet_kit/xxxxx/repo/tools/fleet_loop.py) starts the windows; the cards are still made on the laptop (one writer).
This keeps a pool of ready cards at engine/current/data/card-pool.json {version, cards, at}: the laptop tops it up, the job
pops at most 24 a pass and writes it back only when the version still matches. Each card's PJ id is fixed and recorded as
taken when it enters the pool (engine_cards.POOL), so a card the job posts later never clashes with one queued meanwhile.
Card sources, in order: G2 kill cards, then G1 goal cards (the fleet's goals; no filler).

    python tools/card_pool.py [--target 72] [--dry]     top the pool up to --target cards
    python tools/card_pool.py --selftest
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
REL = 'engine/current/data/card-pool.json'
SLUG = 'card-pool'
TARGET = 72                     # three passes of the job (24 a pass): 30 minutes with the laptop off


def read_pool(read=None):
    """{version, cards, at}; an empty pool when there is none yet"""
    try:
        if read is None:
            import fleet_lanes
            read = fleet_lanes.read_art
        body = read(REL)
        d = json.loads(body) if isinstance(body, str) else (body or {})
    except Exception:                                       # noqa: BLE001 (no pool yet reads as empty)
        d = {}
    return {'version': int(d.get('version') or 0), 'cards': list(d.get('cards') or []), 'at': d.get('at')}


def merged(current, new, now):
    """the pool after adding new cards to what is there NOW (re-read just before the write): never drops a card"""
    return {'version': current['version'] + 1, 'cards': current['cards'] + list(new),
            'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now))}


def make(n):
    """n cards' texts from the goal sources, ids fixed and recorded"""
    import engine_cards as EC
    EC.POOL = []
    try:
        got = EC.add_kills(n=n)
        if got < n:
            EC.add_goal(n=n - got)
        return list(EC.POOL)
    finally:
        EC.POOL = None


def publish(doc):
    import fleet_lanes as F
    r = F.api('/api/artifacts', {'type': 'data', 'slug': SLUG, 'ext': 'json', 'history': False,
                                 'title': 'The fleet card pool (the GitHub loop job posts from it)',
                                 'body': json.dumps(doc, ensure_ascii=False)}, who='engine', timeout=120) or {}
    return r.get('rel')


def top_up(target=TARGET, dry=False):
    have = read_pool()
    need = target - len(have['cards'])
    if need <= 0:
        print('card_pool: %d cards, version %d: full' % (len(have['cards']), have['version']))
        return 0
    if dry:
        print('card_pool: %d cards, version %d: would add %d' % (len(have['cards']), have['version'], need))
        return 0
    new = make(need)
    if not new:
        print('card_pool: %d cards; no goal card left to add' % len(have['cards']))
        if not have['version']:
            # FEED-POOL (12-08): with no pool on the hub and no card to add, nothing was ever published and the hub answered
            # 404 to every reader; publish the empty pool once so a reader sees "empty", not "gone"
            print('card_pool: no pool on the hub yet: published empty, %s' % publish(merged(have, [], time.time())))
        return 0
    doc = merged(read_pool(), new, time.time())
    print('card_pool: +%d, now %d cards, version %d, %s' % (len(new), len(doc['cards']), doc['version'], publish(doc)))
    return len(new)


def selftest():
    n = [0, 0]

    def t(ok, what):
        n[0] += 1
        n[1] += bool(ok)
        print('%s %s' % ('ok  ' if ok else 'FAIL', what))
    t(read_pool(lambda rel: '') == {'version': 0, 'cards': [], 'at': None}, 'no pool reads as empty')
    t(read_pool(lambda rel: json.dumps({'version': 4, 'cards': ['a'], 'at': 'x'}))['version'] == 4, 'a pool reads back')
    now = {'version': 7, 'cards': ['b'], 'at': 'y'}      # the job popped 'a' and wrote version 7 meanwhile
    m = merged(now, ['c', 'd'], 0)
    t(m['version'] == 8 and m['cards'] == ['b', 'c', 'd'], 'new cards go on top of the pool as it is now; nothing popped returns')
    import engine_cards as EC
    t(EC.POOL is None, 'engine_cards queues to the rooms unless the pool is set')
    print('CARD_POOL SELFTEST: %d of %d' % (n[1], n[0]))
    return 0 if n[0] == n[1] else 1


def main(argv):
    if '--selftest' in argv:
        return selftest()
    target = int(argv[argv.index('--target') + 1]) if '--target' in argv else TARGET
    top_up(target, '--dry' in argv)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
