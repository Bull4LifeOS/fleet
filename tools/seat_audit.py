"""seat_audit.py - IS EVERY SEAT ON ITS PROVIDER'S BEST MODEL? (engine 2026-10-26)

The admin 10-26: "update the table to make sure you really using the best models per provider and update the tool if
necessary". Every seat of the AI fleet's one roster (compute/fleet_kit/room_lane/ai_fleet.json, master_builds/FLEETS.md)
holds one provider, one key name and one model. This reads the model router's file (tools/model_router.py, every 6 hours,
~/B4L/agents/engine/router_home/census/router.json: each model's score per task kind, its live and dead keys) and says,
for each seat, the score of its model for its room's kind and the best model the same provider and key reach for it.

A seat a few points under the best is not a fault: the providers limit each model per key and per day, so the seats of
one provider are spread over its good models on purpose. A seat is flagged only when its model is dead on its key, or
when a model of the same provider and key scores at least GAP points more for the room's kind and no seat of that room
uses it yet. Read only: no roster is changed, no model is called, no key value is read.

    python tools/seat_audit.py                 # the table, flagged seats first
    python tools/seat_audit.py --json OUT      # the same as JSON (the live page's "Best model per provider")
    python tools/seat_audit.py --selftest
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from model_census import norm  # noqa: E402

ROUTER = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'router_home', 'census', 'router.json')
LANE = os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane')
# the AI fleet's one roster (11-01: the other rosters are in room_lane/retired) and the router's task kind its work is closest to
ROOMS = {'ai_fleet.json': ('research', 'research')}
GAP = 5.0
CALLABLE = ('free', 'stealth', 'preview', 'go-free')      # go-quota models spend a plan's windows: seat_keeper's job
# the fleet's ORCA_API_KEY secret holds the same value as the vault's A3 Orca key (engine 10-26)
SAME_KEY = {'ORCA_API_KEY': 'ORCA_KEY_A3'}


def index(router):
    """{(provider, norm model): model row} and {provider: [rows]} of the router's file"""
    by, prov = {}, {}
    for m in router.get('models') or []:
        k = (m.get('provider'), norm(m.get('model')))
        by[k] = m
        prov.setdefault(m.get('provider'), []).append(m)
    return by, prov


def score_of(m, kind):
    return ((m or {}).get('kind_score') or {}).get(kind, {}).get('score')


def measured(m, kind):
    """its score for kind when the router measured it; None for the router's placeholder ('unknown: below every measured
    model (tried last)', 29.6 / 37.4 on 62 of 109 models on 11-19), which is no reading and ranks nothing"""
    ks = ((m or {}).get('kind_score') or {}).get(kind) or {}
    return None if str(ks.get('by') or '').startswith('unknown') else ks.get('score')


def go_plan(m):
    """a model of the OpenCode Go plan's own pool: the census writes go-quota as class 'paid' since MODEL-BOOK P1"""
    return (m or {}).get('provider') == 'opencode-go' and (m or {}).get('class') in ('paid', 'go-quota')


def rank_score(m, kind):
    """measured(); a Go plan model, which the router never routes (no score), ranks by its benchmark"""
    sc = measured(m, kind)
    if sc is None and go_plan(m):
        sc = (((m.get('kind_score') or {}).get(kind)) or {}).get('bench')
    return sc


def seat_provider(seat):
    model = str(seat.get('model') or '')
    return 'opencode-go' if model.startswith('opencode-go/') else seat.get('provider')


BURN_MIN, BURN_RATE = 120, 0.5   # a model our rooms ran 2 hours or more that closed under half a card an hour burns its seat


def burners(rooms):
    """{(kind, model): (hours, cards)} of the models that burn seats, from the rooms' own record (own_rooms.json, written by
    tools/live_loop_feed.py from tools/loop2_live.py model_record): BURN_MIN minutes or more, under BURN_RATE cards an hour"""
    out = {}
    for kind, ms in (rooms or {}).items():
        for m, r in (ms or {}).items():
            mins = float(r.get('minutes') or 0)
            if mins >= BURN_MIN and 60.0 * (r.get('cards') or 0) / mins < BURN_RATE:
                out[(kind, m)] = (round(mins / 60, 1), r.get('cards') or 0)
    return out


def load_rooms():
    try:
        return json.load(open(os.path.join(os.path.dirname(os.path.dirname(ROUTER)), 'own_rooms.json'), encoding='utf-8'))
    except (OSError, ValueError):
        return {}


def audit(router, rosters, gap=GAP, rooms=None, room_of=None):
    """[row] one a seat: room, runner, slot, provider, key, model, score, best, best_score, gap, flag. rooms: the rooms' own
    record; a seat on a model that burns seats there is flagged even when the benchmarks rate it well. room_of: {file: (room,
    kind)} in place of ROOMS (the selftest's two rooms)"""
    burn = burners(rooms)
    by, prov = index(router)
    used = {}                                                # (room, provider, norm model) -> seats
    seats = []
    for fname, d in rosters.items():
        room, kind = (room_of or ROOMS)[fname]
        for rn, ss in sorted((d.get('runners') or {}).items(), key=lambda x: int(x[0]) if str(x[0]).isdigit() else 99):
            for i, s in enumerate(ss or []):
                p = seat_provider(s)
                n = norm(s.get('model'))
                used[(room, p, n)] = used.get((room, p, n), 0) + 1
                seats.append((room, kind, rn, s.get('slot', i), p, s.get('key'), s.get('model'), n))
    rows = []
    for room, kind, rn, slot, p, key, model, n in seats:
        kn = SAME_KEY.get(key, key)
        m = by.get((p, n))
        sc = score_of(m, kind)
        dead = bool(m and kn in (m.get('dead_keys') or []))
        best, bsc = None, None
        for c in prov.get(p) or []:
            if c.get('class') not in CALLABLE or kn not in (c.get('live_keys') or []):
                continue
            cs = score_of(c, kind)
            if cs is not None and (bsc is None or cs > bsc):
                best, bsc = c, cs
        g = round(bsc - sc, 1) if (bsc is not None and sc is not None) else None
        flag = ''
        if dead:
            flag = 'dead on its key'
        elif m is None:
            flag = 'not in the router'
        elif (kind, model) in burn:
            flag = 'burns its seat: %s h in our rooms, %d cards' % burn[(kind, model)]
        elif g is not None and g >= gap and best is not None and not used.get((room, p, norm(best.get('model')))):
            flag = 'a better model of %s is free on its key, unused in this room' % p
        rows.append({'room': room, 'kind': kind, 'runner': rn, 'slot': slot, 'provider': p, 'key': key, 'model': model,
                     'score': sc, 'best': best.get('model') if best else None, 'best_score': bsc, 'gap': g, 'flag': flag})
    rows.sort(key=lambda r: (not r['flag'], r['room'], -(r['gap'] or 0)))
    return rows


def best_per_provider(router, kinds=('research', 'strategy'), top=3):
    """{provider: {kind: [(model, score)]}}: each provider's top callable models for the rooms' kinds; the Go plan's row
    also ranks the plan's own models (live on its keys) by benchmark (the admin 11-19: "use the strongest models per
    provider ... not the weakest")"""
    _, prov = index(router)
    out = {}
    for p, ms in prov.items():
        for kind in kinds:
            ranked = sorted(((m.get('model'), rank_score(m, kind)) for m in ms
                             if (m.get('class') in CALLABLE or go_plan(m)) and m.get('live_keys') and rank_score(m, kind) is not None),
                            key=lambda x: -x[1])
            out.setdefault(p, {})[kind] = ranked[:top]
    return out


def load_rosters():
    return {f: json.load(open(os.path.join(LANE, f), encoding='utf-8')) for f in ROOMS}


def main(argv):
    if '--selftest' in argv:
        return selftest()
    router = json.load(open(ROUTER, encoding='utf-8'))
    rows = audit(router, load_rosters(), rooms=load_rooms())
    res = {'schema': 'b4l.seat_audit/1', 'router_written': router.get('written'), 'gap': GAP, 'seats': rows,
           'flagged': sum(1 for r in rows if r['flag']), 'best': best_per_provider(router)}
    if '--json' in argv:
        out = argv[argv.index('--json') + 1]
        tmp = out + '.tmp'
        open(tmp, 'w', encoding='utf-8', newline='\n').write(json.dumps(res, indent=1))
        os.replace(tmp, out)
        print('SEAT AUDIT: %d seats, %d flagged (router %s)' % (len(rows), res['flagged'], router.get('written')))
        return 0
    print('SEAT AUDIT: %d seats, %d flagged; router %s; kinds: fetch/research = research, layers/loop = strategy' % (
        len(rows), res['flagged'], router.get('written')))
    for r in rows:
        print('%-8s r%-2s s%-2s %-11s %-38s %5s | best %-38s %5s  %s' % (
            r['room'], r['runner'], r['slot'], r['provider'], str(r['model'])[:38], r['score'], str(r['best'])[:38],
            r['best_score'], r['flag']))
    return 0


def selftest():
    def m(prov, model, cls, research, strategy, live=('K1',), dead=()):
        return {'provider': prov, 'model': model, 'class': cls, 'live_keys': list(live), 'dead_keys': list(dead),
                'kind_score': {'research': {'score': research}, 'strategy': {'score': strategy}}}
    router = {'models': [m('orca', 'a/good-free', 'free', 60.0, 70.0), m('orca', 'a/weak-free', 'free', 50.0, 52.0),
                         m('orca', 'a/paid', None, 99.0, 99.0), m('orca', 'a/dead-free', 'free', 55.0, 55.0, dead=('K1',)),
                         m('orca', 'a/other-key-free', 'free', 90.0, 90.0, live=('K2',))]}
    seat = lambda model: {'provider': 'orca', 'key': 'K1', 'model': model}
    rosters = {'roster_layers.json': {'runners': {'0': [seat('a/weak-free')], '1': [seat('a/dead-free')]}},
               'roster_research.json': {'runners': {'0': [seat('a/weak-free'), seat('a/good-free')]}}}
    two = {'roster_layers.json': ('layers', 'strategy'), 'roster_research.json': ('research', 'research')}   # fixture rooms
    rows = {(r['room'], r['model']): r for r in audit(router, rosters, room_of=two)}
    # layers (strategy): weak 52 against good 70, good unused in that room: flagged; the paid and the K2-only model never count
    assert rows[('layers', 'a/weak-free')]['best'] == 'a/good-free' and rows[('layers', 'a/weak-free')]['gap'] == 18.0
    assert rows[('layers', 'a/weak-free')]['flag'].startswith('a better model')
    assert burners({'strategy': {'x/slow': {'minutes': 300, 'cards': 2}, 'x/fast': {'minutes': 300, 'cards': 9},
                                 'x/new': {'minutes': 60, 'cards': 0}}}) == {('strategy', 'x/slow'): (5.0, 2)}
    assert rows[('layers', 'a/dead-free')]['flag'] == 'dead on its key'
    # research: weak 50 against good 60, but the room already has a seat on good: spread on purpose, not flagged
    assert rows[('research', 'a/weak-free')]['flag'] == '' and rows[('research', 'a/good-free')]['gap'] == 0.0
    # the provider's best over all its keys: the K2-only model leads, the paid and the dead-only never
    assert [x[0] for x in best_per_provider(router)['orca']['research']] == ['a/other-key-free', 'a/good-free', 'a/dead-free']
    print('SEAT AUDIT SELFTEST: 1 of 1')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
