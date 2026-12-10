"""areas.py - AREA-ROUTE: each leader (engine, site, bot) has his own helpers and seats, so no router hands a site row to an
engine seat or the reverse (the admin 12-08 ~12:3x AM local: "every leader gets his own helpers and stealth agents so there
is no mixing up"). The map is ~/B4L/agents/engine/state/areas.json (schema b4l-areas-1): areas.<name>.agents[].

REUSE-CHECKED: agent_table.py (the table and rank: it asks this module at its pick point, holds no area data), model_router.py
and route_calibration.py (model choice and scoring, not who may take a row), router_agents.py and free_route_publish.py (CC,
outside tools/, left), forge_waker.py and free_paid_guard.py (wake and cost guards). None answers "may this agent take this
row by area", so this small shared module is the one place.

A row's OWNER area is the area of its created_by (when that agent is in the map); else its fleet or lane when that equals an
area name; else it has no owner and every seat is allowed. A seat in no area is allowed too (a burst seat gitN counts to
engine, per the map's groups). The hub row's own 'area' field is a WORK TYPE ("code"), never the lead area.
The file missing or broken: the hub artifact engine/current/data/areas.json is fetched and cached
at that path; only when the hub is unreachable too is everything allowed, one warning (fail open -
a routing helper must never stop routing).

    from areas import allowed, row_area, agent_area
    ok, why = allowed(row, 'site2')          # (True, 'ok') or (False, 'outside area engine')
    python -X utf8 -B tools/areas.py --selftest
"""
import json
import os
import re
import sys
import time

PATH = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'state', 'areas.json')
_BURST = re.compile(r'^git\d+$')      # the map's group github_seats: git1..git50, the engine area's
_warned = set()


def _warn(msg):
    if msg not in _warned:
        _warned.add(msg)
        print('areas: %s - everything allowed (fail open)' % msg, file=sys.stderr)


HUB_ARTIFACT = 'engine/current/data/areas.json'   # the canonical map (engine keeps it, 12-08)


def _fetch_hub_areas():
    """The full hub-artifact areas document, or None (any failure: hub down, no token, bad chunk)."""
    try:
        sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
        import cc as _cc
        body = (_cc.Hub('engine').call('/api/artifacts/read?rel=' + HUB_ARTIFACT) or {}).get('body')
        d = json.loads(body) if isinstance(body, str) else body
        a = (d or {}).get('areas') if isinstance(d, dict) else None
        return d if isinstance(a, dict) and any(isinstance(v, dict) for v in a.values()) else None
    except (Exception, SystemExit):                    # noqa: BLE001 - fail open on anything (cc.die exits)
        return None


def _areas_of(d):
    a = (d or {}).get('areas') if isinstance(d, dict) else None
    if not isinstance(a, dict) or not a:
        raise ValueError('no areas')
    out = {str(k): v for k, v in a.items() if isinstance(v, dict)}
    if not out:                                   # every value non-dict: wrong schema, not an empty map
        raise ValueError('no areas')
    return out


def load(path=None):
    """{area: {'lead':..., 'agents': [...]}} or None (missing, broken, wrong schema: one warning).

    Default path only (row t_2612090537190d938d, measured: the local file had no writer, so every
    door failed open): a missing/broken local map falls back to the hub artifact and caches it
    at the default path. An explicit path or B4L_AREAS never calls the hub."""
    explicit = bool(path) or bool(os.environ.get('B4L_AREAS'))   # '' is unset, like None: default path + hub fallback
    p = path or os.environ.get('B4L_AREAS') or PATH
    try:
        with open(p, encoding='utf-8') as f:
            return _areas_of(json.load(f))
    except Exception as e:      # noqa: BLE001 - fail open on anything
        if not explicit:
            doc = _fetch_hub_areas()
            if doc is not None:
                try:
                    os.makedirs(os.path.dirname(p), exist_ok=True)
                    with open(p, 'w', encoding='utf-8') as f:
                        json.dump(doc, f)
                except Exception:                      # noqa: BLE001 - cache is best-effort
                    pass
                return _areas_of(doc)
        _warn('%s unreadable (%s: %s)' % (p, type(e).__name__, e))
        return None


def updated(path=None):
    """The map's 'updated' stamp (ISO UTC) or '' - AREA-GRANDFATHER: a row begun before it finishes where it is."""
    p = path or os.environ.get('B4L_AREAS') or PATH
    try:
        with open(p, encoding='utf-8') as f:
            return str(json.load(f).get('updated') or '')
    except Exception:      # noqa: BLE001 - fail open
        return ''


def agent_area(name, areas=None):
    """The area an agent belongs to, or None."""
    areas = load() if areas is None else areas
    name = str(name or '')
    for k, v in (areas or {}).items():
        ag = v.get('agents')
        if isinstance(ag, (list, tuple, set)) and name in ag:      # a corrupt entry (a string) never substring-matches
            return k
    if _BURST.match(name) and areas and 'engine' in areas:
        return 'engine'
    return None


# GH-LOOK-ONLY (site + engine 12-08): a lane-site GH row that changes no look has no site area, so the fleet's builders may take it.
# Same rule as agent_table.is_visual (a test keeps the two equal); this module cannot import agent_table (it imports this one).
_GH_ID = re.compile(r'\bGH-\d+\b')
_LOOK_WORDS = re.compile(r'(?<![-\w./])(?:page|look|chart|3d)s?(?![-\w]|\.\w)')
_LOOK_PATH = re.compile(r'\.svelte\b|\.css\b|apps/ui/src/routes/|(?<![\w-])web/', re.I)


def gh_no_look(row):
    """True for a lane-site row titled GH-nnn that names no look word and no look path (title or brief_rel)."""
    title = str(row.get('title') or '')
    if str(row.get('lane') or '') != 'site' or not _GH_ID.search(title):
        return False
    return not (_LOOK_WORDS.search(title.lower()) or _LOOK_PATH.search(title + ' ' + str(row.get('brief_rel') or '')))


def row_area(row, areas=None):
    """The owner area of a row: its lane when the lane names an area (the creator's explicit word: a site seat's row on
    engine code says lane 'engine'), else its created_by's area, else its fleet when that names an area, else None.
    LANE-FIRST (engine 12-08): creator-first sent capella's lane-engine audit rows to site seats and engine's lane-site
    HEALTH rows to engine seats; fleet is 'engine' on almost every row by default, so it comes last."""
    areas = load() if areas is None else areas
    if not areas or not isinstance(row, dict):
        return None
    if gh_no_look(row):
        return None
    v = str(row.get('lane') or '')
    if v in areas:
        return v
    a = agent_area(row.get('created_by'), areas)
    if a:
        return a
    v = str(row.get('fleet') or '')
    if v in areas:
        return v
    return None


def cover_of(area, areas, now=None):
    """AREA-COVER (engine 12-09): the active cover of an area, or None. An area whose lead is out (bot's one seat, out of its
    weekly quota until 12-11 03:00Z) may be covered by a lead: areas.<name>.cover = {by, until (ISO UTC), why} in the map.
    It keeps the AREA-ROUTE protection - mixing only by a lead's written, dated word - and ends by itself at 'until'."""
    c = (areas or {}).get(area, {}).get('cover') if isinstance((areas or {}).get(area), dict) else None
    if not isinstance(c, dict) or not c.get('by') or not c.get('until'):
        return None
    t = time.time() if now is None else now
    return c if str(c['until'])[:16] > time.strftime('%Y-%m-%dT%H:%M', time.gmtime(t)) else None


def allowed(row, agent, areas=None, now=None):
    """(True, reason) when the row may go to the agent, else (False, 'outside area <owner>')."""
    areas = load() if areas is None else areas
    if not areas:
        return True, 'no area map'
    own = row_area(row, areas)
    if not own:
        return True, 'row has no owner area'
    mine = agent_area(agent, areas)
    if not mine:
        return True, 'agent is in no area'
    if mine == own:
        return True, 'ok'
    c = cover_of(own, areas, now)
    if c:
        return True, 'area %s covered by %s until %s' % (own, c['by'], str(c['until'])[:16])
    return False, 'outside area %s' % own


def refused(row, names, areas=None):
    """[(name, reason)] of the names allowed() refuses."""
    areas = load() if areas is None else areas
    return [(n, w) for n in names for ok, w in [allowed(row, n, areas)] if not ok]


def _selftest():
    A = {'engine': {'agents': ['engine', 'forge']}, 'site': {'agents': ['site', 'atlas']}, 'bot': {'agents': ['bot']}}
    bad = []

    def t(c, m):
        if not c:
            bad.append(m)
    r = {'id': 'r1', 'created_by': 'site', 'area': 'code'}
    t(allowed(r, 'atlas', A) == (True, 'ok'), 'same area allowed')
    t(allowed(r, 'forge', A) == (False, 'outside area site'), 'other area refused')
    t(allowed(r, 'git7', A)[0] is False, 'burst seat is engine')
    t(allowed(r, 'opencode1', A)[0], 'agent in no area allowed')
    t(allowed({'created_by': 'human', 'fleet': 'bot'}, 'site', A)[0] is False, 'fleet names the area')
    t(allowed({'created_by': 'human', 'lane': 'site'}, 'forge', A)[0] is False, 'lane names the area')
    t(allowed({'created_by': 'human', 'lane': 'free'}, 'forge', A)[0], 'no owner: allowed')
    t(row_area({'created_by': 'forge', 'area': 'site'}, A) == 'engine', "the row's 'area' work type is ignored")
    t(refused(r, ['atlas', 'forge', 'bot'], A) == [('forge', 'outside area site'), ('bot', 'outside area site')], 'refused list')
    t(load('/nonexistent/areas.json') is None, 'missing file loads None')
    for b in bad:
        print('FAIL', b)
    print('areas selftest: %s' % ('FAIL %d' % len(bad) if bad else 'ok'))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(_selftest() if '--selftest' in sys.argv else 0)
