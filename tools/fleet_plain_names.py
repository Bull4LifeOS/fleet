#!/usr/bin/env python3
"""fleet_plain_names.py - plain names and one-line words for every fleet id (engine, 2026-10-30; site DM 64555, the admin: "fix his naming of stuff").

Every id stays as it is (it is the key). This ADDS `name` (a few words) and `words` (one line: what it is, what it does) for:
  nodes      the Grid's optimizer nodes the coordinator's /stats lists (bull4life-gh2-N, bull4life-gh3-N, app-<hash>), with `status`: live or ended
  rooms      layers, research, review_diff, fetch
  runners    r0 to r9 of the free fleet (kept or off) and the window states
  agents     the free-fleet agent ids (engine_<word><nn>): job, model in words, runner and seat as fields
  targets    the optimizer targets (ada_wide_low_lev_9m_counter, sweep_near_3m_tight)
No account id, no fund figure, no key. Published as engine/current/data/fleet-names.json (and a short .md) by `--publish`.

    python tools/fleet_plain_names.py [--publish]
    python tools/fleet_plain_names.py --selftest
"""
import json
import os
import re
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
COORD = (os.environ.get('B4L_COORDINATOR') or 'https://compute.bull4life.com').rstrip('/')

POOLS = {  # the prefix of a node id -> (pool name, what the pool is)
    'bull4life-gh2-': ('optimizer pool B', 'a pool of GitHub Actions runners (the second Bull4Life GitHub account) that run the strategy optimizer'),
    'bull4life-gh3-': ('optimizer pool C', 'a pool of GitHub Actions runners (the third Bull4Life GitHub account) that run the strategy optimizer'),
    'bull4life-gh-': ('optimizer pool A', 'a pool of GitHub Actions runners (the Bull4Life organisation account) that run the strategy optimizer'),
}
ROOMS = {
    'layers': ('Strategy ideas', 'agents that try new indicator layers and settings against the strategy and report if one helps'),
    'research': ('Research', 'agents that read papers and the web and answer study questions for the engine'),
    'review_diff': ('Code review', 'agents that read a code change and report one real bug in it'),
    'fetch': ('Web reading', 'agents that fetch and summarise web pages for the other rooms'),
}
STATES = {
    'running': 'the runner window is live and reports every minute',
    'done': 'the window finished normally (its time was up or it was asked to stop); open cards wait for the next window',
    'ended': 'the window is gone without finishing: its job died or was cancelled; the leader closed its table',
    'none': 'no window has been started on this runner',
}
AGENT_STATES = {'working': 'has a card and is answering it', 'waiting': 'no card to take right now', 'cooling': 'its model hit a rate limit and waits before the next call',
                'ended': 'its window is over'}
MODELS = [  # substring of the model string -> words
    ('deepseek-v4.1-flash', 'DeepSeek Flash'), ('deepseek-v4-flash', 'DeepSeek Flash (v4)'), ('mimo', 'MiMo Flash'), ('glm', 'GLM Flash'), ('big-pickle', 'Big Pickle'),
    ('laguna', 'Laguna'), ('beam', 'Beam'), ('nemotron-3.5-lightning', 'Nemotron Lightning'), ('super-vl', 'Nemotron Super VL'), ('nemotron', 'Nemotron'), ('north-mini', 'North Mini Code'), ('lfm', 'LFM'), ('ornith', 'Ornith'), ('dots', 'Dots'),
    ('hy4', 'Hunyuan 4 preview'), ('hy3', 'Hunyuan 3'), ('gemma', 'Gemma'), ('step', 'Step'),
    ('flint', 'Flint 40B'), ('laya', 'Laya'), ('xing', 'Xingchen 4'), ('orcarouter/free', 'Orca free router'), ('openrouter/free', 'OpenRouter free router'),
]
JOBS = {'fetcher': 'web reader', 'cases': 'case builder', 'reviewer': 'code reviewer'}
COINS = {'ada': 'ADA', 'doge': 'DOGE', 'ena': 'ENA', 'near': 'NEAR', 'xrp': 'XRP', 'bnb': 'BNB', 'xag': 'silver (XAG)', 'btc': 'BTC', 'eth': 'ETH', 'xmr': 'XMR'}


def model_words(model):
    m = (model or '').lower()
    for sub, w in MODELS:
        if sub in m:
            if m.startswith('opencode-go/'):
                return w + ' (Go plan)'
            if m.startswith('opencode/') and w in ('Beam', 'DeepSeek Flash', 'Big Pickle', 'MiMo Flash', 'GLM Flash'):
                return w + ' (old gate)'
            return w
    return (model or 'unknown model').split('/')[-1]


def node_info(node_id, w=None):
    """name, words and status of one Grid node; w = its /stats entry"""
    w = w or {}
    for pre, (pool, what) in POOLS.items():
        if node_id.startswith(pre):
            n = node_id[len(pre):]
            name, words = 'Grid runner %s, %s' % (n, pool), 'Runner %s of %s: %s.' % (n, pool, what)
            break
    else:
        if node_id.startswith('app-'):
            sp = w.get('specs') or {}
            osn = 'Windows' if 'indows' in str(sp.get('os')) else ('Mac' if 'arwin' in str(sp.get('os')) else 'Linux' if sp.get('os') else 'unknown OS')
            cores = sp.get('cores_donated') or sp.get('cpu_cores')
            name = 'A B4L Suite app, %s%s' % (osn, ', %s cores' % cores if cores else '')
            words = 'A copy of the B4L Suite app on someone\'s computer, lending %s cores to the optimizer.' % (cores or 'some')
        else:
            name, words = node_id, 'A compute node of the optimizer grid.'
    idle = w.get('idle_sec')
    live = bool(w.get('online')) and (idle is None or idle < 900)
    status = 'live' if live else ('ended' if (idle is not None and idle > 86400) else 'quiet')
    if status == 'ended' and node_id.startswith('bull4life-gh'):
        words += ' This GitHub runner finished its job and is gone.'
    return {'name': name, 'words': words, 'status': status}


def target_words(code):
    """'ada_wide_low_lev_9m_counter' / 'sweep_near_3m_tight' -> plain words"""
    t = code.lower().split('_')
    pi = next((i for i, x in enumerate(t[:2]) if len(x) > 1 and x[0] == 'p' and x[1:] in COINS), None)       # pbtc_, pxmr_, sweep_pbtc_: parked (retired) variants, kept out of the public showcase
    parked = pi is not None
    if parked:
        t[pi] = t[pi][1:]
    wtlen = t[0] == 'wtlen1'                                                            # wtlen1_<coin>_...: the WaveTrend length-1 test variant
    if wtlen:
        t = t[1:]
    coin = next((COINS[x] for x in t if x in COINS), None)
    tf = next((re.match(r'(\d+)m$', x).group(1) for x in t if re.match(r'\d+m$', x)), None) or ('1' if t[0] != 'sweep' else None)       # a code with no minutes is the 1-minute chart
    bits = []
    if t[0] == 'sweep':
        bits.append('%s sweep strategy' % (coin or 'a coin'))
    else:
        bits.append('%s WaveTrend strategy' % (coin or 'a coin'))
    for k, w in (('wide', 'wide stops'), ('tight', 'tight stops')):
        if k in t:
            bits.append(w)
    if 'low' in t and 'lev' in t:
        bits.append('low leverage')
    if tf:
        bits.append('%s-minute bars' % tf)
    if 'counter' in t:
        bits.append('counter-trend')
    name = ('%s %sm %s' % (coin or code, tf or '', 'sweep' if t[0] == 'sweep' else 'WaveTrend')).replace('  ', ' ')
    if wtlen:
        name, bits = name.replace('WaveTrend', 'WaveTrend length-1 test'), bits + ['length-1 test variant']
    if parked:
        name, bits = name + ' (parked)', bits + ['parked: retired, not shown publicly (liquidated or platform-unstable in tests)']
    return {'name': name, 'words': ', '.join(bits) + '.'}


def _plain_runner(r):
    """'Team window 3 (research)' from tools/plain.py, the one list of plain names (the admin 10-31)"""
    try:
        import plain as _p
        return _p.RUNNERS.get('r%s' % r)
    except ImportError:
        return None


def agent_info(agent_id, runner=None, seat=None, model=None, room=None):
    m = re.match(r'engine_([a-z0-9]+?)(\d+)$', agent_id)
    word = m.group(1) if m else agent_id
    job = JOBS.get(word) or (('%s agent' % ROOMS[room][0].lower()) if room in ROOMS else 'agent')
    mw = model_words(model) if model else (next((w for sub, w in MODELS if sub.split('-')[0] in word), None) or 'free model')
    if runner is not None and seat is not None:
        nm = 'Team window %s, seat %s: %s' % (runner, seat, mw)           # unique: a window lists each seat once (the admin 10-31 could not tell three equal names apart)
    else:
        nm = '%s, %s' % (job.capitalize(), mw)
    return {'name': nm, 'words': 'An AI agent (%s on %s) that works %s cards.' % (job, mw, (ROOMS.get(room or '', ('', ''))[0] or 'room').lower()),
            'runner': runner, 'seat': seat, 'room': room}


def build(stats, tables, kept):
    nodes = {k: node_info(k, v) for k, v in (stats.get('workers') or {}).items()}
    codes = set()
    try:
        tj = json.load(open(os.path.join(ROOT, 'compute', 'targets.json'), encoding='utf-8')).get('targets')
        codes |= set(tj if isinstance(tj, dict) else [x.get('id') or x.get('target') if isinstance(x, dict) else x for x in tj])
    except (OSError, ValueError, AttributeError, TypeError):
        pass
    codes |= {((w.get('current') or {}).get('target')) for w in (stats.get('workers') or {}).values()} | {x[0] for x in stats.get('least_served') or []}
    tg = {k: target_words(k) for k in sorted(c for c in codes if c)}
    runners, agents = {}, {}
    for r in sorted(set(__import__('fleet_kept').ALL_RUNNERS), key=int):
        t = tables.get(r) or {}
        room = ((t.get('room') or '') or '').strip()
        rn = ROOMS.get(room, ('', ''))[0]
        runners[r] = {'name': (_plain_runner(r) or 'Team window %s%s' % (r, ' (%s)' % rn.lower() if rn else '')), 'words': 'Free AI team window %s: one GitHub job holding nine AI agents%s. %s' % (r, ' working on %s' % rn.lower() if rn else '',
                      'Kept.' if r in kept else 'Off since 10-30 (the admin: five runners, not ten).'), 'kept': r in kept, 'state': t.get('state') or 'none', 'room': room or None}
        for a in t.get('agents', []):
            if a.get('agent'):
                agents[a['agent']] = agent_info(a['agent'], r, a.get('slot'), a.get('model'), room)
    return {'written': time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), 'nodes': nodes, 'rooms': {k: {'name': v[0], 'words': v[1]} for k, v in ROOMS.items()},
            'runner_states': STATES, 'agent_states': AGENT_STATES, 'runners': runners, 'agents': agents, 'targets': tg,
            'fields': {'name': 'a few words', 'words': 'one line: what it is and what it does', 'status': 'node: live, quiet (idle under a day) or ended (a finished GitHub runner is gone)'}}


def selftest():
    n = node_info('bull4life-gh3-17', {'online': False, 'idle_sec': 500000})
    assert n['name'] == 'Grid runner 17, optimizer pool C' and n['status'] == 'ended' and 'gone' in n['words']
    assert node_info('bull4life-gh2-3', {'online': True, 'idle_sec': 34})['status'] == 'live'
    a = node_info('app-05a8102478', {'online': True, 'idle_sec': 5, 'specs': {'os': 'Windows 11', 'cores_donated': 4}})
    assert a['name'] == 'A B4L Suite app, Windows, 4 cores' and '05a8' not in a['name'] + a['words']
    t = target_words('ada_wide_low_lev_9m_counter')
    assert t['words'] == 'ADA WaveTrend strategy, wide stops, low leverage, 9-minute bars, counter-trend.', t
    assert target_words('sweep_near_3m_tight')['words'] == 'NEAR sweep strategy, tight stops, 3-minute bars.'
    pb = target_words('pbtc_tight_low_lev_9m_counter')
    assert pb['name'] == 'BTC 9m WaveTrend (parked)' and 'parked' in pb['words'] and target_words('xmr_wide_low_lev_3m_counter')['name'] == 'XMR 3m WaveTrend'
    assert target_words('wtlen1_doge_wide_low_lev_26m_counter')['name'].startswith('DOGE 26m WaveTrend length-1')
    g = agent_info('engine_fetcher203', '9', 3, 'opencode/deepseek-v4.1-flash-free', 'fetch')
    assert g['name'] == 'Team window 9, seat 3: DeepSeek Flash (old gate)' and g['runner'] == '9' and g['seat'] == 3
    b = agent_info('engine_bigpickl15', '9', 4, 'opencode/big-pickle', 'research')
    assert b['name'].endswith('Big Pickle (old gate)') and b['name'] != g['name']
    m = build({'workers': {'bull4life-gh2-3': {'online': True, 'idle_sec': 1}}, 'targets': {'sweep_ena_26m_wide': {}}},
              {'0': {'state': 'running', 'room': 'layers', 'agents': [{'agent': 'engine_dsflash93', 'slot': 1, 'model': 'opencode/deepseek-v4.1-flash-free'}]}}, {'0'})
    assert m['runners']['0']['kept'] and m['runners']['5']['state'] == 'none' and m['agents']['engine_dsflash93']['name'] == 'Team window 0, seat 1: DeepSeek Flash (old gate)' and m['runners']['0']['name'] == 'Team window 0 (strategy ideas)' and m['rooms']['review_diff']['name'] == 'Code review' and m['rooms']['fetch']['name'] == 'Web reading'
    assert m['targets']['sweep_ena_26m_wide']['words'] == 'ENA sweep strategy, wide stops, 26-minute bars.'
    print('FLEET_PLAIN_NAMES SELFTEST: 8 of 8')
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    import fleet_queue as FQ
    stats = json.loads(urllib.request.urlopen(COORD + '/stats', timeout=30).read())
    tables = {str(r): FQ.cc_read('room-r%s' % r) or {} for r in __import__('fleet_kept').ALL_RUNNERS}
    lane = os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane')
    kept = set()
    for f in (FQ.AI_FLEET_FILE,):                  # the one AI fleet roster (master_builds/FLEETS.md)
        kept |= set((json.load(open(os.path.join(lane, f), encoding='utf-8')).get('runners') or {}))
    m = build(stats, tables, kept)
    print('nodes %d (live %d, quiet %d, ended %d), runners %d, agents %d, targets %d' % (
        len(m['nodes']), *(sum(1 for v in m['nodes'].values() if v['status'] == s) for s in ('live', 'quiet', 'ended')), len(m['runners']), len(m['agents']), len(m['targets'])))
    if '--publish' in argv:
        import model_census as MC
        tok = MC.hub_token()
        MC.publish_one('fleet-names', 'data', 'json', json.dumps(m, indent=1), tok, 'Fleet names')
        print('published engine/current/data/fleet-names.json')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
