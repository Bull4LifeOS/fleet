#!/usr/bin/env python3
"""spawn_score.py - SPAWN-SCORE-DOOR (kit exam case C9; engine 12-09, row t_261209160242145010): a hard row never starts on a lower-scored model
than the live census best.

Why (the admin 12-09, via engine and forge G10): a stealth model scoring 41 was used while one scoring 54 existed, and 12-07 07:16 "why only
OpenCode, when OpenRouter offers the stealth model too". The seam was the hand-off: tools/route_row.py route() gave a row to a seat and printed
text only; nothing read the census (router.json, which router_build writes hourly: routes[kind] ordered by score, models[] with their class).

door(row, seat, seat_model, router, now) -> (verdict, words), a pure function:
  ok      nothing to say: an easy row (difficulty under HARD), or the seat's model is within GAP points of the best free route
  warn    said, never stops the hand-off: router.json is older than STALE_S or unreadable, the row's kind has no router kind, the seat's model is
          unknown or the router does not score it (not compared), or the door itself failed
  refuse  a row of difficulty HARD or more whose seat model scores more than GAP below the best FREE route for the row's kind; the words name the
          better model and its provider and carry the Rule 0.4 line
GAP 5.0 and CALLABLE are tools/seat_audit.py's own numbers and names. The row kind maps to the router's kind: build -> bug_hunt (roster_top5's
code kind), research -> research, or the row's own word when it is a router kind. The seat's model is last_model(seat): the model its own store
says it ran last (a seat with no record, or a Claude app seat, is not compared). A model on two providers counts at its better score.

    python -X utf8 -B tools/spawn_score.py --row <difficulty> <kind> <seat> [--model <name>]   the verdict on the real router.json
    python -X utf8 -B tools/spawn_score.py --selftest
"""
import calendar
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.expanduser('~')
ROUTER = os.path.join(HOME, 'B4L', 'agents', 'engine', 'router_home', 'census', 'router.json')
HARD = 3                     # difficulty at and over which the door looks (the board: D3 and up is a hard row)
GAP = 5.0                    # tools/seat_audit.py GAP: points under the best free route that make a model lower-scored
STALE_S = 2 * 3600           # router_build writes hourly: older than 2 h is a warning, never a refusal
CALLABLE = ('free', 'stealth', 'preview', 'go-free')      # tools/seat_audit.py CALLABLE: the classes a seat may be given for free
KIND_OF = {'build': 'bug_hunt', 'research': 'research'}   # a row's kind -> the router's kind
RULE04 = ('Rule 0.4: this is guidance - if it blocks the work, route with --force, or change tools/spawn_score.py the same turn '
          '(keep the check, let the work through) and tell engine in one line.')


def norm(model):
    """model_census.norm (the one name table: maker and ':free' dropped, aliases applied); the same steps when it cannot be imported"""
    try:
        if HERE not in sys.path:
            sys.path.insert(0, HERE)
        from model_census import norm as n
        return n(model)
    except Exception:    # noqa: BLE001 - a door must never die on an import
        s = str(model or '').lower().split('/')[-1].split('#')[0]
        for suf in (':batch', ':free', '-free'):
            if s.endswith(suf):
                s = s[:-len(suf)]
        return s


def load_router(path=None):
    """router.json as a dict, None when it is missing or unreadable"""
    try:
        with open(path or ROUTER, encoding='utf-8') as f:
            d = json.load(f)
        return d if isinstance(d, dict) else None
    except (OSError, ValueError):
        return None


def age_s(router, now):
    """seconds since router.json's 'written' stamp, None when it has none"""
    try:
        return now - calendar.timegm(time.strptime(str(router.get('written'))[:19], '%Y-%m-%dT%H:%M:%S'))
    except ValueError:
        return None


def router_kind(row, router):
    """the router kind a row is scored on, None when its kind names none"""
    k = str(row.get('kind') or '').strip().lower()
    return k if k in (router.get('kinds') or {}) else KIND_OF.get(k)


def best_free(router, kind):
    """the first entry of routes[kind] (best score first) whose model the census class says a seat may use for free"""
    cls = {(m.get('provider'), norm(m.get('model'))): m.get('class') for m in router.get('models') or []}
    for e in (router.get('routes') or {}).get(kind) or []:
        if cls.get((e.get('provider'), norm(e.get('model')))) in CALLABLE and isinstance(e.get('score'), (int, float)):
            return e
    return None


def score_of(router, kind, model):
    """the router's entry for a model on a kind, at its best score when more than one provider carries it; None when it is not scored"""
    n, got = norm(model), None
    for e in (router.get('routes') or {}).get(kind) or []:
        if norm(e.get('model')) == n and isinstance(e.get('score'), (int, float)) and (got is None or e['score'] > got['score']):
            got = e
    return got


def _age_words(age):
    return 'unknown age' if age is None else ('%.1f h old' % (age / 3600.0))


def door(row, seat, seat_model, router, now=None, hard=HARD, gap=GAP):
    """-> (verdict, words); see the module doc. Never raises on a planted or real row."""
    now = time.time() if now is None else now
    try:
        d = int(row.get('difficulty') or 0)
    except (TypeError, ValueError):
        d = 0
    if d < hard:
        return 'ok', ''
    if not isinstance(router, dict):
        return 'warn', 'SPAWN-SCORE-DOOR: router.json is missing or unreadable - %s\'s model was not compared (a warning, never a stop)' % seat
    kind = router_kind(row, router)
    if not kind:
        return 'warn', 'SPAWN-SCORE-DOOR: the row kind %r has no router kind - %s\'s model was not compared' % (row.get('kind'), seat)
    if not seat_model:
        return 'warn', 'SPAWN-SCORE-DOOR: %s has no model on record (no turn in its store) - not compared' % seat
    mine, best = score_of(router, kind, seat_model), best_free(router, kind)
    if not mine or not best:
        return 'warn', 'SPAWN-SCORE-DOOR: %s runs %s, which the router does not score for %s - not compared' % (seat, seat_model, kind)
    behind = round(best['score'] - mine['score'], 3)       # 68.4 - 63.4 is 5.000000000000007: the gap is read to 3 decimals, never at a float's edge
    if behind <= gap:
        return 'ok', ''
    age = age_s(router, now)
    stale = age is None or age > STALE_S
    words = ('SPAWN-SCORE-DOOR: this row is D%d (%s) and %s runs %s, scoring %.1f for %s; the census best free route is %s on %s, scoring %.1f '
             '(%.1f points more; router.json %s). Hand it to a seat on %s (or a model that scores within %.0f points), or route with --force. %s'
             % (d, kind, seat, seat_model, mine['score'], kind, best['model'], best['provider'], best['score'], behind, _age_words(age),
                best['model'], gap, RULE04))
    if stale:
        return 'warn', 'WARNING only, router.json is older than %d h: %s' % (STALE_S // 3600, words)
    return 'refuse', words


def seat_model(seat):
    """the model the seat ran last (tools/last_model.py), '' when its store has none or cannot be read"""
    try:
        if HERE not in sys.path:
            sys.path.insert(0, HERE)
        import last_model
        return str((last_model.last_model(seat) or {}).get('model') or '')
    except Exception:    # noqa: BLE001
        return ''


def door_for(row, seat, router_path=None, now=None):
    """the door on the real files: router.json and the seat's last model (route_row.route calls this)"""
    row = row if isinstance(row, dict) else {}
    try:
        if int(row.get('difficulty') or 0) < HARD:
            return 'ok', ''                      # an easy row reads no file at all
    except (TypeError, ValueError):
        return 'ok', ''
    return door(row, seat, seat_model(seat), load_router(router_path), now)


def selftest():
    bad = []

    def t(c, m):
        print(('ok   ' if c else 'FAIL ') + m)
        if not c:
            bad.append(m)
    r = {'written': '2026-12-09T10:00:00Z', 'kinds': {'bug_hunt': {}, 'research': {}},
         'models': [{'provider': 'p', 'model': 'big', 'class': 'paid'}, {'provider': 'g', 'model': 'a:free', 'class': 'free'},
                    {'provider': 'o', 'model': 'b-free', 'class': 'go-free'}, {'provider': 'o', 'model': 'c', 'class': 'free'}],
         'routes': {'bug_hunt': [{'provider': 'p', 'model': 'big', 'score': 80.0}, {'provider': 'g', 'model': 'a:free', 'score': 60.0},
                                 {'provider': 'o', 'model': 'b-free', 'score': 54.9}, {'provider': 'o', 'model': 'c', 'score': 41.0}], 'research': []}}
    now = calendar.timegm(time.strptime('2026-12-09T10:30:00', '%Y-%m-%dT%H:%M:%S'))
    row = {'difficulty': 3, 'kind': 'build'}
    v, w = door(row, 'orion', 'c', r, now)
    t(v == 'refuse' and 'a:free on g' in w and 'Rule 0.4' in w and '--force' in w, 'C9: a D3 build row on a model scoring 41 while 60 exists is refused, the better model and provider named')
    t(door(row, 'orion', 'b', r, now)[0] == 'refuse', 'the paid 80 on top is no free route (the best free is 60): 54.9 is 5.1 under it, refused')
    r['routes']['bug_hunt'][2]['score'] = 55.0
    t(door(row, 'orion', 'b', r, now)[0] == 'ok', 'exactly 5.0 under the best free route is within the gap')
    t(door(dict(row, difficulty=2), 'orion', 'c', r, now)[0] == 'ok', 'an easy row passes')
    t(door(row, 'orion', 'c', r, now + 9 * 3600)[0] == 'warn', 'a stale router warns, never refuses')
    t(door(row, 'orion', 'c', None, now)[0] == 'warn' and door(row, 'orion', '', r, now)[0] == 'warn', 'no router, or no seat model: a warning')
    print('SPAWN-SCORE SELFTEST: ' + ('ok' if not bad else 'FAILED %d' % len(bad)))
    return 1 if bad else 0


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if '--row' in argv and len(argv) >= argv.index('--row') + 4:
        i = argv.index('--row')
        d, kind, seat = argv[i + 1], argv[i + 2], argv[i + 3]
        model = argv[argv.index('--model') + 1] if '--model' in argv and argv.index('--model') + 1 < len(argv) else seat_model(seat)
        v, w = door({'difficulty': d, 'kind': kind}, seat, model, load_router())
        print('%s (%s runs %s): %s' % (v, seat, model or '-', w or 'nothing to say'))
        return 1 if v == 'refuse' else 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
