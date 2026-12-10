"""world_fidelity.py - does every live trading setting reach the engine the hunts run? (engine, 2026-11-05)

11-05: three live tags set the WaveTrend core in the catalog (wt_src, wt_sig, wt_cik). The optimizer module's build_cfg
never read those keys and nothing mapped them to the engine's switches, so every hunt of those tags measured a world
live does not run, and nothing said so. This check makes such a gap loud.

For every tag of the hunts' catalog copy (~/bybit_configs_live.json) and every trading key of its settings (all but the
order size), it asks the tag's own optimizer module: does build_cfg's output change when that key is removed or
changed? A key whose removal or change moves the config, or makes build_cfg fail, is read. A key that
multistart_survival maps to an engine switch (WT_CORE_KEYS) is mapped. Any other key is DROPPED: the hunts run without it.

    python3 -X utf8 -B tools/world_fidelity.py check [--catalog PATH]   prints DROPPED lines; exit 1 when any
    python3 -X utf8 -B tools/world_fidelity.py --selftest
Key NAMES and tag names only are printed, never a value.
"""
import copy
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _d in ('tools', 'studies'):
    if os.path.join(ROOT, _d) not in sys.path:
        sys.path.insert(0, os.path.join(ROOT, _d))
CATALOG = os.path.expanduser(os.environ.get('B4L_HUNT_CATALOG', '~/bybit_configs_live.json'))
SIZE_ONLY = ('ind_order_usdt',)


def _params(settings):
    import multistart_survival as MS
    return MS._params(settings)


def _changed(v):
    """a different value of the same kind, for the change probe"""
    if isinstance(v, bool):
        return not v
    if isinstance(v, (int, float)):
        return v * 1.37 + 1
    if isinstance(v, (list, tuple)):
        return [_changed(x) for x in v]
    if isinstance(v, str):
        return v + '_x'
    return None


def _cfg(build, settings):
    try:
        return ('ok', json.dumps(build(_params(settings)), sort_keys=True, default=str))
    except Exception as e:                                  # noqa: BLE001
        return ('err', type(e).__name__)


def key_fate(build, settings, key, mapped=()):
    """'read' | 'mapped' | 'dropped' for one settings key under one build_cfg"""
    if key in mapped:
        return 'mapped'
    base = _cfg(build, settings)
    gone = {k: v for k, v in settings.items() if k != key}
    moved = dict(settings, **{key: _changed(settings[key])})
    for probe in (gone, moved):
        if _cfg(build, probe) != base:
            return 'read'
    return 'dropped'


def check(catalog=CATALOG, module_for=None, mapped=None, with_values=False):
    """{tag: [dropped key names]} for every tag with a dropped trading key; tags whose module cannot load are listed under
    their name with ['<no module: Error>']"""
    import catalog_survival as CS
    if mapped is None:
        import multistart_survival as MS
        mapped = tuple(getattr(MS, 'WT_CORE_KEYS', {}))
    module_for = module_for or CS.module_for
    tags = (json.load(open(catalog, encoding='utf-8')).get('tags') or {})
    out = {}
    for tag, row in sorted(tags.items()):
        settings = {k: v for k, v in ((row or {}).get('settings') or {}).items() if k not in SIZE_ONLY}
        parts = CS.parse_tag(tag)
        if not parts or not settings:
            continue
        try:
            build = module_for(*parts).build_cfg
        except Exception as e:                              # noqa: BLE001
            out[tag] = ['<no module: %s>' % type(e).__name__]
            continue
        bad = [k for k in sorted(settings) if key_fate(build, copy.deepcopy(settings), k, mapped) == 'dropped']
        if bad and not with_values:
            out[tag] = bad
        elif bad:
            cfg = dict(build(_params(settings)), **runtime_values(parts[0]))
            out[tag] = {k: ('inert' if inert(k, settings, tag) else value_fate(settings[k], cfg, k)) for k in bad}
    return out


# keys no engine config holds that cannot move a perp hunt (each read on 11-05; a key leaves this list when its reason
# stops holding, and then reads 'unread' -> AMBER again)
INERT = {
    'indicator_version': 'a label of the catalog row, not a setting',
    'flip_short_pct': 'spot only: the bot slices held spot coins with it (omnibot_v2 state_machine _spot_held_contracts)',
    'clf_t1_pct': 'tier 1 ends at hit 0, so its rate is never used (clf_t1_end must stay 0)',
    'csf_t1_pct': 'tier 1 ends at hit 0, so its rate is never used (csf_t1_end must stay 0)',
}


def inert(key, settings, tag):
    if key not in INERT:
        return False
    if key == 'flip_short_pct':
        return str(tag).endswith('_C')                 # the perp counter tags
    if key in ('clf_t1_pct', 'csf_t1_pct'):
        return not settings.get(key[:7] + 'end')        # clf_t1_end / csf_t1_end
    return True


def runtime_values(asset, root=ROOT):
    """config keys the ENGINE sets at run time, over build_cfg's: under the fleet's sizing (compute/fleet_regime.FLEET_ENV,
    B4L_SIZING_V1) every run takes lot_size from portfolio_sim/roadmap/sizing_v1.json lot_step (engine __B4L_SIZING_V1__),
    whatever the module's FIXED lot is. 11-05: without this the check read lot 1 for NEAR/XRP and called 17 tags RED,
    where the run uses the table's lot, equal to live's on all 47 tags"""
    try:
        steps = json.load(open(os.path.join(root, 'portfolio_sim', 'roadmap', 'sizing_v1.json'), encoding='utf-8'))['lot_step']
        v = steps.get(str(asset).upper())
        return {} if v is None else {'lot_size': float(v)}
    except (OSError, ValueError, KeyError):
        return {}


def value_fate(v, cfg, key):
    """for a dropped key: 'same' (the engine runs live's value anyway, from the module's own FIXED), 'differs' (it runs
    another value: the hunts measure a world live does not run) or 'unread' (no config key of that name)"""
    name = key[3:] if key.startswith('wt_') and key[3:] in cfg else key
    if name not in cfg:
        return 'unread'
    c = cfg[name]
    if c == v or (isinstance(c, (int, float)) and isinstance(v, (int, float)) and not isinstance(v, bool) and abs(c - v) < 1e-9):
        return 'same'
    return 'differs'


def summary(catalog=CATALOG):
    """(RED|AMBER|GREEN, line) for tools/health.py: RED when a live value the engine does not run differs from what it runs"""
    res = check(catalog, with_values=True)
    differs = sorted('%s.%s' % (t, k) for t, ks in res.items() for k, f in ks.items() if f == 'differs')
    unread = sorted({k for ks in res.values() for k, f in ks.items() if f == 'unread'})
    if differs:
        return ('RED', '%d live setting(s) the hunts run with another value: %s' % (len(differs), ', '.join(differs[:6])))
    if unread:
        return ('AMBER', 'live keys no engine config holds (check they are not trading settings): ' + ', '.join(unread[:8]))
    return ('GREEN', 'every live trading setting reaches the engine the hunts run')


def selftest():
    ok = 0

    def build(p):
        return {'n1': p['n1'], 'tp': [p.get('tp_1', 1), p.get('tp_2', 2)], 'flag': bool(p.get('flag', False))}
    s = {'n1': 10, 'tp': [1, 2], 'flag': False, 'wt_src': 'ohlc4'}
    assert key_fate(build, s, 'n1') == 'read'; ok += 1                       # removal raises: read
    assert key_fate(build, s, 'tp') == 'read'; ok += 1                       # default-equal list: the change probe sees it
    assert key_fate(build, s, 'flag') == 'read'; ok += 1                     # default-equal bool: the change probe sees it
    assert key_fate(build, s, 'wt_src') == 'dropped'; ok += 1               # the 11-05 hole: nothing reads it
    assert key_fate(build, s, 'wt_src', mapped=('wt_src',)) == 'mapped'; ok += 1
    import tempfile

    class Mod:
        build_cfg = staticmethod(build)
    d = tempfile.mkdtemp()
    cat = os.path.join(d, 'c.json')
    json.dump({'tags': {'DOGE3mW_C': {'settings': s}, 'NEAR3mT_C': {'settings': {'n1': 3, 'ind_order_usdt': 5}}, 'junk': {}}}, open(cat, 'w'))
    assert check(cat, module_for=lambda *a: Mod, mapped=()) == {'DOGE3mW_C': ['wt_src']}; ok += 1     # order size is never checked
    assert check(cat, module_for=lambda *a: Mod, mapped=('wt_src',)) == {}; ok += 1
    assert value_fate(748, {'n1': 748}, 'wt_n1') == 'same' and value_fate(800, {'n1': 748}, 'wt_n1') == 'differs'; ok += 1
    assert value_fate(1, {}, 'indicator_version') == 'unread' and value_fate(True, {'fan_layer': 0}, 'fan_layer') == 'differs'; ok += 1
    json.dump({'tags': {'DOGE3mW_C': {'settings': dict(s, mystery_key=3)}}}, open(cat, 'w'))
    import catalog_survival as CS
    keep = CS.module_for
    CS.module_for = lambda *a: Mod
    try:
        assert summary(cat)[0] == 'AMBER'; ok += 1                                                     # mystery_key: no config key of that name (wt_src is mapped)
    finally:
        CS.module_for = keep
    d2 = tempfile.mkdtemp()
    os.makedirs(os.path.join(d2, 'portfolio_sim', 'roadmap'))
    json.dump({'lot_step': {'NEAR': 0.1}}, open(os.path.join(d2, 'portfolio_sim', 'roadmap', 'sizing_v1.json'), 'w'))
    assert runtime_values('near', d2) == {'lot_size': 0.1} and runtime_values('ada', d2) == {} and runtime_values('x', d) == {}; ok += 1
    assert value_fate(0.1, dict({'lot_size': 1}, **runtime_values('near', d2)), 'lot_size') == 'same'; ok += 1   # the run's lot, not FIXED's
    assert inert('clf_t1_pct', {'clf_t1_end': 0}, 'A3mW_C') and not inert('clf_t1_pct', {'clf_t1_end': 5}, 'A3mW_C'); ok += 1
    assert inert('flip_short_pct', {}, 'XRP3mW_C') and not inert('flip_short_pct', {}, 'XRP180SWP') and not inert('lot_size', {}, 'X'); ok += 1
    print('WORLD_FIDELITY SELFTEST: %d of %d' % (ok, ok))
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['check']:
        cat = argv[argv.index('--catalog') + 1] if '--catalog' in argv else CATALOG
        bad = check(cat, with_values=True)
        for tag, keys in bad.items():
            print('DROPPED %s: %s' % (tag, ', '.join('%s (%s)' % kv for kv in sorted(keys.items()))))
        lvl, line = summary(cat)
        print('world_fidelity %s: %s' % (lvl, line))
        return 1 if lvl == 'RED' else 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
