#!/usr/bin/env python3
"""model_scout - new free / stealth / preview models seen the hour they appear, scored within 2 h, junk denied (MODEL-SCOUT,
row t_261119181207e0b968, engine 11-19 18:3xZ; design engine_helper2/current/plan/engine_helper2-current-plan-model-scout-design-1119.md).

The admin, 11-19 18:2xZ: "sometimes stleath model or preview models are extremly strong and they are unlimited/ with high limit
rating as long they on that steath/preview model ... you allready add a tool i hope you use him that should update our list so
we will always know what models we should use". 18:0xZ: "never-dry fallback IS THE RIGHT WAY.. BUT NO PLACE SHITY MODELS".

It runs INSIDE the hourly router_build (tools/model_router.py main), no job of its own and no model call:
  every_key(census, key_of)   every held key's /models list, not only the first per provider: a model only one account serves
                              (an Orca cyber model, an NVIDIA account's preview) joins the census with the keys that list it
  new_models(census, seen)    the models not seen before (router_home/census/scout_seen.json): first seen, class, keys, limits
  sm_lookup(sm, name)         StealthMark by the exact name, else by FAMILY (no -preview / -exp / -latest / -beta, no vendor) when
                              exactly one StealthMark model has that family; the join says which
  add_model_rank(own, rank)   our own PASS (site's model-rank.json: the phones' judged [TEXT] layer answers) as the router's own
                              record of the code kinds, so a model with OWN_TAKEOVER answers is placed by its own record
  deny(...)                   the admin's deny list + a model our own answers prove weak (>= DENY_MIN answers, Wilson low under
                              DENY_LOW) or a benchmark under the best denied one: class 'denied', no route, a line that says why
Money (a hard line): a model is routed only when its provider's own data proves it free (model_census.classify); one that is
listed but not proven free is shown in 'new models' as not called.
"""
import json
import os
import re
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SEEN = 'scout_seen.json'
DENY_FILE = 'scout_deny.json'
NEW_DAYS = 7                     # "new models this week"
DENY_MIN, DENY_LOW = 20, 0.60    # iceman-contributor 34 of 48 = Wilson low 0.568: the admin's weakest named model sits under it
# the admin's deny list (11-19 18:0xZ "NO PLACE SHITY MODELS", engine's brief): name parts, matched on the normalized name
DENY_NAMES = ('flash-lite', 'solar-mini', 'hy4-flash', 'step-3.7-flash', 'iceman', 'pollinations')
AUTO_ALIASES = ('openrouter/free', 'orcarouter/free', 'openrouter/auto', 'auto')        # the provider picks: never ours to rank
FAMILY_TAIL = re.compile(r'(-preview|-exp|-experimental|-latest|-beta)+$')


def _norm(m):
    import model_census as C
    return C.norm(m)


def every_key(census, key_of, http=None, classify=None, providers=None):
    """read every held key's list (the census read only the first per provider) -> the census, changed in place: a model another
    key lists gets that key; a model only another key lists joins the census. -> [(key, listed or error)]"""
    import model_census as C
    http = http or C.http_json
    classify = classify or C.classify
    providers = providers or C.PROVIDERS
    by = {(m['provider'], m['model']): m for m in census.get('models') or []}
    said = []
    known = census.get('keys') or {}
    for prov, cfg in providers.items():
        # only the keys the census itself found held: the vault is asked for nothing it did not already read this run
        held = [kn for kn in cfg['keys'] if (known.get(kn) or {}).get('state') == 'held' and key_of(kn)]
        for kn in held[1:]:                              # the first key's list is the census's own read
            try:
                d = http(cfg['list'], key_of(kn))
                rows = [x for x in (d.get('data') if isinstance(d, dict) else d) or [] if isinstance(x, dict) and x.get('id')]
            except Exception as e:                       # noqa: BLE001 (one key's list never stops the rest)
                said.append((kn, 'list failed: %s' % type(e).__name__))
                continue
            said.append((kn, len(rows)))
            for row in rows:
                if prov == 'google' and str(row['id']).startswith('models/'):
                    row = dict(row, id=row['id'][len('models/'):])
                cls, reach = classify(prov, row)
                if not cls:
                    continue
                m = by.get((prov, row['id']))
                if m is None:
                    m = {'provider': prov, 'model': row['id'], 'name': _norm(row['id']),
                         'class': 'paid' if cls == 'go-quota' else cls, 'reach': reach, 'keys': [], 'created': row.get('created'),
                         'listed_by': 'only %s lists it (model_scout every_key)' % kn}
                    by[(prov, row['id'])] = m
                    census.setdefault('models', []).append(m)
                if kn not in m['keys']:
                    m['keys'].append(kn)
    return said


def load(path, default):
    try:
        return json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return default


def save(path, obj):
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(obj, f, indent=1)
    os.replace(tmp, path)


def new_models(census, seen, now=None):
    """(the new models of the last NEW_DAYS, the updated seen store). The first run marks every model seen without calling it new
    (an empty store is not 'everything is new'); after it, a (provider, model) not in the store is new from that hour."""
    now = time.time() if now is None else now
    first_run = not seen
    seen = dict(seen or {})
    if first_run:
        seen['_initialized'] = True       # an empty first census must not baseline the next run's first model
    for m in census.get('models') or []:
        k = '%s|%s' % (m['provider'], m['model'])
        if k not in seen:
            seen[k] = {'first_seen': now, 'class': m.get('class'), 'baseline': first_run}
    out = []
    for m in census.get('models') or []:
        s = seen['%s|%s' % (m['provider'], m['model'])]
        if not s.get('baseline') and 0 <= now - s['first_seen'] <= NEW_DAYS * 86400:
            out.append({'provider': m['provider'], 'model': m['model'], 'name': m.get('name') or _norm(m['model']),
                         'class': m.get('class'), 'keys': list(m.get('keys') or []),
                         'first_seen': time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime(s['first_seen'])),
                         'free_proven': m.get('class') in ('free', 'unlimited', 'go-free', 'stealth', 'preview')})
    return out, seen


def family(name):
    """the family of a model name: no vendor part, no -preview / -exp / -latest / -beta tail"""
    return FAMILY_TAIL.sub('', str(name or '').lower().split('/')[-1])


def sm_lookup(sm, name):
    """(StealthMark record or {}, how it joined): 'exact', 'family: <its name>' when exactly one StealthMark name has the same
    family, else '' (no record; never a guess between two)"""
    if not isinstance(name, str) or not name.strip():
        return {}, ''
    if name in sm:
        return sm[name], 'exact'
    fam = family(name)
    hits = sorted(k for k in sm if family(k) == fam)
    if len(hits) == 1:
        return sm[hits[0]], 'family: %s' % hits[0]
    return {}, ''


CODE_KINDS = ('strategy', 'bug_hunt', 'review_diff')   # the phones' [TEXT] cards are code: a layer written from a method card


def add_model_rank(own, rank):
    """our own PASS (site/current/data/model-rank.json models: {answers, pass, wilson_low}) added to the router's own record of
    the code kinds: an answer is a card, a PASS (the lander landed it) a proposal through the gate. -> own (changed in place)"""
    own = {} if own is None else own
    for m, r in ((rank or {}).get('models') or {}).items():
        n = _norm(m)
        a, p = int((r or {}).get('answers') or 0), int((r or {}).get('pass') or 0)
        if a <= 0:
            continue
        for kind in CODE_KINDS:
            x = own.setdefault(n, {}).setdefault(kind, {'cards': 0, 'through_gate': 0, 'wins': 0})
            x['cards'] += a
            x['through_gate'] += p
    return own


def deny(models, rank=None, auto=None, now=None):
    """{norm name: why} - the admin's names and the auto-providers always; a model our own answers prove weak; a model whose
    benchmark sits under the best benchmark of a denied name. `auto` is the deny file's earlier entries (kept: a model once
    proven weak stays out until it is taken off by hand)."""
    out = dict(auto or {})
    names = {m.get('name') or _norm(m['model']) for m in models}
    for m in models:
        n = m.get('name') or _norm(m['model'])
        if any(d in n for d in DENY_NAMES):
            out.setdefault(n, "the admin's deny list (%s)" % next(d for d in DENY_NAMES if d in n))
        if str(m['model']).lower() in AUTO_ALIASES or n in ('free', 'auto'):
            out.setdefault(n, 'an auto alias: the provider picks the model')
    for m, r in ((rank or {}).get('models') or {}).items():
        n = _norm(m)
        a, low = int((r or {}).get('answers') or 0), (r or {}).get('wilson_low')
        if n in names and a >= DENY_MIN and isinstance(low, (int, float)) and low < DENY_LOW:
            out.setdefault(n, 'our own answers: %d of %d passed, Wilson low %.2f under %.2f' % (int(r.get('pass') or 0), a, low, DENY_LOW))
    rank_n = {_norm(k): v for k, v in ((rank or {}).get('models') or {}).items()}   # model-rank keys are raw ids
    bar = [m.get('stealthmark') for m in models if (m.get('name') or _norm(m['model'])) in out
           and isinstance(m.get('stealthmark'), (int, float)) and any(d in (m.get('name') or _norm(m['model'])) for d in DENY_NAMES)]
    if bar:
        top = max(bar)
        for m in models:
            n = m.get('name') or _norm(m['model'])
            s = m.get('stealthmark')
            own_ok = rank_n.get(_norm(m['model'])) or {}  # our own answers outrank a benchmark: never denied by one
            if isinstance(s, (int, float)) and s < top and n not in out and int(own_ok.get('answers') or 0) < DENY_MIN:
                out[n] = 'StealthMark %.1f under the best denied model (%.1f)' % (s, top)
    return out


def md_new(new, models):
    """router.md's 'New models this week' table"""
    by = {(m['provider'], m['model']): m for m in models}
    L = ['', '## New models this week (model_scout: every key\'s list, read hourly)', '']
    if not new:
        return L + ['No model appeared in the last %d days.' % NEW_DAYS]
    L += ['| first seen | provider | model | class | keys | score (by) | called |', '|---|---|---|---|---|---|---|']
    for x in sorted(new, key=lambda x: x['first_seen'], reverse=True):
        m = by.get((x['provider'], x['model'])) or {}
        ks = (m.get('kind_score') or {}).get('bug_hunt') or {}
        sc = '%s (%s)' % (ks.get('score'), ks.get('by')) if ks.get('score') is not None else 'no score yet'
        called = ('no: %s' % m['denied']) if m.get('denied') else ('no: not proven free' if not x.get('free_proven') else 'yes (its trial share until scored)')
        L.append('| %s | %s | %s | %s | %s | %s | %s |' % (x['first_seen'], x['provider'], x['model'], x['class'], len(x['keys']), sc, called))
    return L


# STEALTH-OLDGATE (the admin 12-03 ~4:5x PM local, via site 94670: "there is new stealth model on open code.. and our tool that
# should find new stealth models missed him?"): seaglass-alpha-free ("Stealth reasoning model, free for a limited time", 1M
# context) appeared on OpenCode's free door 11-26 and nothing saw it - OLD-GATE-PURGE took that door out of the census, so its
# list was never read, and stealth models show up there first. Its /models list is public (no key, no model call): read it for
# DISCOVERY only. A model seen there is never a census model, a class or a route (OLD-GATE-PURGE stands: routing is the Go door).
def old_gate_free(http=None):
    """the free chat models on OpenCode's old free door -> [{'model', 'name', 'desc', 'release'}], or an error string"""
    import model_census as C
    from oc_urls import OC_OLD_GATE_URL
    http = http or (lambda url: C.http_json(url, None, timeout=30))
    try:
        d = http(OC_OLD_GATE_URL + '/models')
    except Exception as e:                           # noqa: BLE001 (no discovery this hour; the router builds on)
        return 'the old free door list is unreadable: %s' % str(e)[:120]
    out = []
    for m in (d or {}).get('data') or [] if isinstance(d, dict) else []:
        if not isinstance(m, dict) or not m.get('id') or m.get('type') not in (None, 'chat'):
            continue
        t = (m.get('cost') or {}).get('text') or {}
        prices = [(t.get('input') or {}).get('price'), (t.get('output') or {}).get('price')]
        if prices != [0, 0] and not str(m['id']).endswith('-free'):
            continue                                 # a priced model is not a free find
        out.append({'model': str(m['id']), 'name': m.get('name') or '', 'desc': str(m.get('description') or '')[:160],
                    'release': m.get('release_date') or ''})
    return out


# MODEL-SCORES (c) (engine_helper 12-04, row t_261204135628b5fb92): seaglass-alpha-free sat only in stealth_old_gate, so it was never scored
# and the Models look showed nothing for it. A model of the old free door that holds a score of ours from the OpenCode CLIENT
# (model_score.CLIENT: the door answers a raw call 429, the client reaches it) becomes a router.json models[] entry WITH that score.
# It has no key and its door is the client's, so no route and no seat can use it (OLD-GATE-PURGE stands: the admin 11-16 and 11-24).
def client_scored(og, rates=None):
    """[models[] entry] for each model of the old free door's listing that has a client score of ours; [] when there is none"""
    if isinstance(og, str) or not og:
        return []
    import model_score as S
    rates = S.pass_rates() if rates is None else rates
    out = []
    for m in og:
        nk = rates.get((S.CLIENT, m.get('model')))
        if not nk or not nk[0]:
            continue
        n, k = nk
        out.append({'provider': S.CLIENT, 'model': m['model'], 'name': m.get('name') or m['model'], 'class': 'preview',
                    'reach': 'opencode-cli', 'keys': [], 'routable': False, 'tags': ['stealth', 'client-only'],
                    'desc': m.get('desc') or '', 'release': m.get('release') or '',
                    'model_score': {'tasks': n, 'passed': k, 'rate': round(float(k) / n, 3)},
                    'door': 'the OpenCode client only: the old free door answers a raw call 429 FreeUsageLimitError; scored, never a seat route'})
    return out


def old_gate_new(listing, seen, now=None):
    """(the old door's free models first seen in the last NEW_DAYS, the updated seen store). The key is 'opencode|<id>', the
    form the census used before the purge, so a model seen then stays seen; a store with no 'opencode|' key yet is a baseline
    (every model marked seen, none called new)."""
    now = time.time() if now is None else now
    seen = dict(seen or {})
    first = not any(str(k).startswith('opencode|') for k in seen)
    out = []
    for m in listing or []:
        k = 'opencode|%s' % m['model']
        if k not in seen:
            seen[k] = {'first_seen': now, 'class': 'old-gate', 'baseline': first}
        s = seen[k]
        if not s.get('baseline') and 0 <= now - float(s.get('first_seen') or 0) <= NEW_DAYS * 86400:
            out.append(dict(m, provider='opencode (old free door)',
                            first_seen=time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime(float(s['first_seen'])))))
    return out, seen


def md_old_gate(new):
    L = ['', "## New on OpenCode's free door (seen only: never routed, OLD-GATE-PURGE; benched by key_bench through the CLI)", '']
    if not new:
        return L + ['No new free model there in the last %d days.' % NEW_DAYS]
    L += ['| first seen | model | name | released | says |', '|---|---|---|---|---|']
    for x in sorted(new, key=lambda x: x['first_seen'], reverse=True):
        L.append('| %s | %s | %s | %s | %s |' % (x['first_seen'], x['model'], x['name'], x.get('released') or x.get('release') or '', x['desc'].replace('|', '/')))
    return L


def apply_deny(r, rank=None, auto=None):
    """mark the denied models in a built router document and take them out of every route (the order of the rest unchanged);
    -> {norm name: why}. The document gets a 'denied' key only when something is denied."""
    models = r.get('models') or []
    denied = deny([m for m in models if isinstance(m, dict) and m.get('model')], rank, auto)
    if not denied:
        return denied
    gone = set()
    for m in models:
        n = m.get('name') or _norm(m.get('model'))
        if n in denied:
            m['class'], m['denied'] = 'denied', denied[n]
            gone.add((m.get('provider'), m.get('model')))
    for kind, rows in (r.get('routes') or {}).items():
        r['routes'][kind] = [x for x in rows if not (isinstance(x, dict) and (x.get('provider'), x.get('model')) in gone)]
    r['denied'] = denied
    return denied


def md_denied(denied):
    L = ['', "## Denied: never routed (the admin's list, and what our own answers or a benchmark prove weak)", '']
    return L + (['- %s: %s' % (n, why) for n, why in sorted(denied.items())] or ['none'])


def save_md(path, lines):
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# Model scout (tools/model_scout.py, in the hourly router_build)\n' + (('\n'.join(lines) + '\n') if lines else ''))
    os.replace(tmp, path)
