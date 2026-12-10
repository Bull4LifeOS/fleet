"""provider_check.py - every free provider across every place the fleet needs it, in one table (engine, 11-04).

The admin 11-04 20:3xZ: "your control panel so weak you dont know your own runners and agents and need to find it
everytime". Adding Google took edits in 9 places, each found by searching. This reads them all and prints, per provider,
which place has it and which lacks it, so a new provider or key is a checklist, never a search:

  held      tools/fleet_kept.py HELD (which runner holds which key; the workflow follows it)
  vault     the laptop vault resolves each key name (a boolean, never the value)
  secret    the fleet repo's Actions secrets list the key name
  workflow  the live agentfleet.yml names the key in the rooms step (where the main runners' seats run)
  census    tools/model_census.py PROVIDERS (the model list the router ranks)
  roster    tools/roster_top5.py KEY_PROVIDER (a key prefix seats as that provider)
  check     room_lane/room_check.py FREE (the runner refuses a provider not on it)
  hermes    tools/hermes_room_try.py NAMED (Hermes' endpoint for it; openrouter is Hermes' own)
  pool      room_lane/room_pool.py BASE (the swap pool prices against it)
  guard     the runner's money guard (hermes_room_try.price_of) passes the provider's first seated model on its first key
            (11-04: every Gemini seat sat REFUSED by it while every other column said ok)
  seats     seats in ai_fleet.json on it now
  calls     calls its keys made today (the call file, tools/key_use.py); '?' when the newest sample is older than
            30 min or is not from today (the sampler had a gap), because then 0 cannot be told from a dead key

After the table: the vault-only line, the vault names that no provider row holds (names only; the lead decides which join).

    python tools/provider_check.py [--offline]     --offline: skip the two gh calls (secret, workflow read '?'), about 3 min saved
    python tools/provider_check.py --selftest
"""
import base64
import calendar
import json
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANE = os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
sys.path.insert(0, LANE)
FLEET_REPO = 'xxxxxxxx/xxxxxxxxxxxxxxx'
WORKFLOW = '.github/workflows/agentfleet.yml'
TOKEN_FILE = os.path.expanduser('~/.b4l_partner_xxxxx_github.token')
CALLS_FRESH_S = 30 * 60      # a call count older than this is not shown as a number
COLS = ('held', 'vault', 'secret', 'workflow', 'census', 'roster', 'check', 'hermes', 'pool', 'guard', 'seats', 'calls')


def prefix_of(provider, key_provider):
    return [pre for pre, p in key_provider if p == provider]


def keys_of(provider, held, key_provider):
    pres = prefix_of(provider, key_provider)
    return sorted({k for ks in held.values() for k in ks if any(k.startswith(p) for p in pres)})


def gh(args):
    env = dict(os.environ)
    try:
        env['GH_TOKEN'] = open(TOKEN_FILE, encoding='utf-8').read().strip()
    except OSError:
        return None
    try:
        r = subprocess.run(['gh'] + args, capture_output=True, text=True, env=env, timeout=60)
    except (subprocess.TimeoutExpired, OSError):     # a slow link or no gh: unknown ('?'), never a crash of the whole table
        return None
    return r.stdout if r.returncode == 0 else None


def fleet_reads():
    """(secret names, workflow text); None for one that could not be read"""
    s = gh(['secret', 'list', '-R', FLEET_REPO, '--json', 'name'])
    names = {x['name'] for x in json.loads(s)} if s else None
    w = gh(['api', 'repos/%s/contents/%s' % (FLEET_REPO, WORKFLOW)])
    text = base64.b64decode(json.loads(w)['content']).decode('utf-8', 'replace') if w else None
    return names, text


def fleet_part(offline):
    """(secret names, workflow text): (None, None) offline, without a single gh call"""
    return (None, None) if offline else fleet_reads()


def newest_sample(path=None):
    """epoch seconds the call file (key_use.CALLS) was written, None if it cannot be read"""
    import key_use
    try:
        return calendar.timegm(time.strptime(key_use._json(path or key_use.CALLS)['at'], '%Y-%m-%dT%H:%M:%SZ'))
    except (ValueError, KeyError, TypeError):
        return None


def calls_fresh(newest, now):
    """the sampled counts of today are a real count only while the newest sample is under 30 min old and from today (UTC)"""
    return (newest is not None and now - newest <= CALLS_FRESH_S
            and time.strftime('%Y-%m-%d', time.gmtime(newest)) == time.strftime('%Y-%m-%d', time.gmtime(now)))


def vault_only(names, rows_keys, key_provider, names_map=None):
    """the vault names that no provider row holds: not a held key, not what a held key maps to, not under a key prefix"""
    covered = set(rows_keys) | {(names_map or {}).get(k) for k in rows_keys}
    pres = tuple(pre for pre, _p in key_provider)
    return sorted(n for n in set(names) if n not in covered and not n.startswith(pres))


def workflow_has(text, key):
    """the rooms step names the key (every main runner's seats run there; a lane takes only its own key)"""
    i = text.find('- name: run the rooms')
    return i >= 0 and (key + ':') in text[i:]


def row(provider, places):
    """{col: 'ok' | 'NO' | '-' | number} for one provider; places: the tables read once (see read_places)"""
    keys = keys_of(provider, places['held'], places['key_provider'])
    out = {'keys': keys}
    out['held'] = len(keys) if keys else 'NO'
    out['vault'] = ('ok' if all(places['vault'](k) for k in keys) else 'NO') if keys else '-'
    sec, wf = places.get('secrets'), places.get('workflow')
    out['secret'] = '?' if sec is None else ('ok' if keys and all(k in sec for k in keys) else 'NO')
    out['workflow'] = '?' if wf is None else ('ok' if keys and all(workflow_has(wf, k) for k in keys) else 'NO')
    out['census'] = 'ok' if provider in places['census'] else 'NO'
    out['roster'] = 'ok' if prefix_of(provider, places['key_provider']) else 'NO'
    out['check'] = 'ok' if provider in places['free'] else 'NO'
    out['hermes'] = '-' if places['free'].get(provider, ('',))[0] != 'hermes' else (
        'ok' if provider in places['named'] or provider == 'openrouter' else 'NO')
    out['pool'] = 'ok' if provider in places['pool'] else 'NO'
    seated = [s for seats in places['roster_runners'].values() for s in seats if s.get('provider') == provider]
    if places['free'].get(provider, ('',))[0] != 'hermes' or not seated:
        out['guard'] = '-'
    else:
        out['guard'] = 'ok' if places['guard'](provider, seated[0]['model'], seated[0]['key']) else 'NO'
    out['seats'] = sum(1 for seats in places['roster_runners'].values() for s in seats if s.get('provider') == provider)
    out['calls'] = '?' if places['calls'] is None else sum(places['calls'].get(k, 0) for k in keys)
    return out


def read_places(offline=False, now=None):
    import fleet_kept
    import model_census
    import roster_top5
    import room_check
    import hermes_room_try
    import room_pool
    import vault_keys
    import key_use
    roster = json.load(open(os.path.join(LANE, 'ai_fleet.json'), encoding='utf-8'))
    now = time.time() if now is None else now
    day = time.strftime('%Y-%m-%d', time.gmtime(now))
    calls = None                                   # '?': the sampler paused (or its file is gone), a 0 would pass for a dead key
    if calls_fresh(newest_sample(), now):
        try:
            calls = key_use.day_calls(day)
        except OSError:
            pass
    try:
        vault_names = vault_keys.names()
    except (subprocess.TimeoutExpired, OSError):
        vault_names = None
    p = {'held': fleet_kept.HELD, 'key_provider': roster_top5.KEY_PROVIDER, 'vault': lambda k: bool(vault_keys.key(k)),
         'census': model_census.PROVIDERS, 'free': room_check.FREE, 'named': hermes_room_try.NAMED, 'pool': room_pool.BASE,
         'roster_runners': roster.get('runners') or {}, 'calls': calls, 'secrets': None, 'workflow': None,
         'vault_names': vault_names, 'names_map': vault_keys.load_names_map(),
         'guard': lambda prov, model, key: hermes_room_try.price_of(prov, model, vault_keys.key(key) or '')[0]}
    p['secrets'], p['workflow'] = fleet_part(offline)
    return p


def providers(places):
    return sorted(set(places['free']) | {p for _pre, p in places['key_provider']})


def table(places):
    out = ['| provider | keys | ' + ' | '.join(COLS) + ' |', '|---|---|' + '---|' * len(COLS)]
    gaps = []
    held_keys = set()
    for prov in providers(places):
        r = row(prov, places)
        out.append('| %s | %s | %s |' % (prov, ', '.join(r['keys']) or '-', ' | '.join(str(r[c]) for c in COLS)))
        gaps += ['%s: %s' % (prov, c) for c in COLS if r[c] == 'NO']
        held_keys |= set(r['keys'])
    if 'vault_names' in places:
        vn = places['vault_names']
        lone = None if vn is None else vault_only(vn, held_keys, places['key_provider'], places.get('names_map'))
        out += ['', 'vault-only (vault names in no provider row, names only): ' +
                ('? (vault names not readable)' if lone is None else ', '.join(lone) or 'none')]
    return '\n'.join(out), gaps


def _selftest_calls_and_vault(places):
    """the 11-06 audit: calls '?' on a stale sampler, the vault-only section, --offline without gh, a gh timeout"""
    import tempfile
    ok = 0
    d = tempfile.mkdtemp(prefix='provider_check_')
    f = os.path.join(d, 'calls.json')
    now = calendar.timegm((2026, 11, 6, 2, 30, 0))
    with open(f, 'w', encoding='utf-8') as fh:
        json.dump({'at': '2026-11-06T02:20:00Z', 'rows': []}, fh, indent=1)
    assert newest_sample(f) == now - 600, newest_sample(f); ok += 1                   # when the call file was written
    assert calls_fresh(newest_sample(f), now) and calls_fresh(now - 1800, now); ok += 1   # 10 min and exactly 30 min: a number
    assert not calls_fresh(now - 1801, now) and not calls_fresh(None, now); ok += 1  # older than 30 min, or no sample: '?'
    midnight = calendar.timegm((2026, 11, 7, 0, 5, 0))
    assert not calls_fresh(midnight - 600, midnight); ok += 1                         # fresh, but from yesterday: no row for today
    assert newest_sample(os.path.join(d, 'missing.json')) is None; ok += 1
    only = vault_only(['OC_KEY_X', 'NOUS_KEY_VAULTNAME', 'GROQ_API_KEY', 'CEREBRAS_API_KEY', 'GEMINI_KEY_A1'],
                      {'NOUS_KEY_A1', 'GEMINI_KEY_A1'}, places['key_provider'], {'NOUS_KEY_A1': 'NOUS_KEY_VAULTNAME'})
    assert only == ['CEREBRAS_API_KEY', 'GROQ_API_KEY'], only; ok += 1                 # a prefix, a held key and its mapped vault name are covered
    t, gaps = table(dict(places, vault_names=['GROQ_API_KEY', 'OC_KEY_A1', 'XAI_API_KEY'], names_map={}))
    assert t.endswith('vault-only (vault names in no provider row, names only): GROQ_API_KEY, XAI_API_KEY'), t; ok += 1
    assert not any('GROQ' in g for g in gaps); ok += 1                                # lead's decision, not a gap
    assert '? (vault names not readable)' in table(dict(places, vault_names=None))[0]; ok += 1
    assert 'vault-only' not in table(places)[0]; ok += 1
    global fleet_reads
    real = fleet_reads
    def boom():
        raise AssertionError('gh was called with --offline')
    fleet_reads = boom
    try:
        assert fleet_part(True) == (None, None); ok += 1                              # --offline: no gh call at all
    finally:
        fleet_reads = real
    real_run, real_tok = subprocess.run, globals()['TOKEN_FILE']
    tok = os.path.join(d, 'tok')
    open(tok, 'w').write('x')
    def slow(*a, **k):
        raise subprocess.TimeoutExpired(a[0], 60)
    subprocess.run, globals()['TOKEN_FILE'] = slow, tok
    try:
        assert gh(['secret', 'list']) is None; ok += 1                                # a gh timeout reads '?', it does not crash the table
    finally:
        subprocess.run, globals()['TOKEN_FILE'] = real_run, real_tok
    import shutil
    shutil.rmtree(d, ignore_errors=True)
    return ok


def selftest():
    ok = 0
    kp = (('OC_KEY_', 'opencode'), ('GEMINI_KEY_', 'google'), ('NVIDIA_KEY_', 'nvidia'))
    places = {'held': {'0': {'OC_KEY_A1', 'GEMINI_KEY_A1'}, '1': {'GEMINI_KEY_A2'}}, 'key_provider': kp,
              'vault': lambda k: k != 'GEMINI_KEY_A2', 'census': {'google': {}, 'opencode': {}},
              'free': {'opencode': ('opencode', 'OC_KEY_'), 'google': ('hermes', 'GEMINI_KEY_'), 'nvidia': ('hermes', 'NVIDIA_KEY_')},
              'named': {'google': ()}, 'pool': {'google': '', 'opencode': ''},
              'roster_runners': {'0': [{'provider': 'google', 'model': 'g', 'key': 'GEMINI_KEY_A1'}, {'provider': 'opencode'}]},
              'calls': {'GEMINI_KEY_A1': 7}, 'guard': lambda prov, model, key: False,
              'secrets': {'GEMINI_KEY_A1', 'GEMINI_KEY_A2', 'OC_KEY_A1'},
              'workflow': 'OC_KEY_A1: z\n- name: run the rooms\nGEMINI_KEY_A1: y\nGEMINI_KEY_A2: y\n'}
    g = row('google', places)
    assert g['keys'] == ['GEMINI_KEY_A1', 'GEMINI_KEY_A2'] and g['held'] == 2 and g['vault'] == 'NO', g; ok += 1   # A2 not in the vault
    assert g['secret'] == 'ok' and g['workflow'] == 'ok' and g['hermes'] == 'ok' and g['seats'] == 1 and g['calls'] == 7, g; ok += 1
    o = row('opencode', places)
    assert o['workflow'] == 'NO' and o['hermes'] == '-', o; ok += 1     # only in the lanes step; opencode is not a Hermes provider
    n = row('nvidia', places)
    assert n['held'] == 'NO' and n['census'] == 'NO' and n['pool'] == 'NO' and n['hermes'] == 'NO', n; ok += 1
    assert g['guard'] == 'NO' and o['guard'] == '-', (g, o); ok += 1   # a seated Hermes model the guard refuses is a gap
    t, gaps = table(places)
    assert '| google | GEMINI_KEY_A1, GEMINI_KEY_A2 | 2 | NO |' in t and 'google: vault' in gaps and 'opencode: workflow' in gaps, (t, gaps); ok += 1
    places['secrets'] = None
    assert row('google', places)['secret'] == '?'; ok += 1             # an unread repo is unknown, never a pass
    places['calls'] = None
    assert row('google', places)['calls'] == '?'; ok += 1              # unknown calls print '?', never 0
    ok += _selftest_calls_and_vault(places)
    print('PROVIDER_CHECK SELFTEST: %d of %d' % (ok, ok))
    return 0


def main(argv):
    if '--selftest' in argv:
        return selftest()
    t, gaps = table(read_places('--offline' in argv))
    print(t)
    print('GAPS: %s' % ('; '.join(gaps) if gaps else 'none'))
    return 1 if gaps else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
