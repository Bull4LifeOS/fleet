#!/usr/bin/env python3
"""proof_null.py - DO THE TRUNK'S LAYERS CARRY INFORMATION? The shifted-layer null (engine 2026-10-29, from the free fleet's study
SI000017: promote only what beats look-alikes built from scrambled data).

The XRP 3m wide trunk beats LIVE on 91 of 91 weekly starts, but most of that may come from its knobs (N3 and the like) and not from
its layers. Each NULL arm is the SAME trunk with every layer's rank series rolled in time by a different large offset (circular shift:
the layer keeps its distribution, its autocorrelation and its rule shares, and loses its alignment with price). If NULL arms do as
well as the trunk, the layers add nothing the knobs did not. If they fall back toward LIVE, the layers carry the difference.

    python tools/proof_null.py send [--seeds 4]     NULL1..NULLn arms on XRP3mW_C (stage 2, 91 weekly starts, no LIVE) -> proof/send_null.out
    python tools/proof_null.py read                 each NULL arm against LIVE and against the TRUNK (the proof's own runs)
    python tools/proof_null.py --selftest

Needs the proof folder on the box (loop2/proof): frozen_trunk.json, send_wide.out (the LIVE and TRUNK runs).
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOME = os.path.expanduser(os.environ.get('B4L_LOOP2_HOME', '~/engine_loop/loop2'))
PROOF = os.path.join(HOME, 'proof')
TAG, ASSET = 'XRP3mW_C', 'xrp'
LAYER_RE = re.compile(r'^(data/loop_layers/.+?)_(hi|lo|rank)\.csv$')


def null_env(trunk, seed):
    """the trunk env with every loop-layer file renamed <name>__n<seed>_<hi|lo>.csv (built shifted on the runner); other keys stay"""
    out = {}
    for k, v in trunk.items():
        m = LAYER_RE.match(str(v))
        out[k] = '%s__n%d_%s.csv' % (m.group(1), seed, m.group(2)) if m else v
    return out


def knobs_only(trunk):
    """the trunk without any layer: every B4L_LOOP_LAYER* key (and its rule) and the indicator layer (B4L_WT_XL / XS) removed, the knobs kept"""
    return {k: v for k, v in trunk.items() if not k.startswith('B4L_LOOP_LAYER') and k not in ('B4L_WT_XL', 'B4L_WT_XS', 'B4L_WT_XW')}


def send(seeds=4, extra_only=False):
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import proof_xrp3m as P
    frozen = json.load(open(os.path.join(PROOF, 'frozen_trunk.json'), encoding='utf-8'))
    tr = P.coin_trunk(frozen['trunk'], ASSET)
    arms = {} if extra_only else {'NULL%d' % s: null_env(tr, s) for s in range(1, seeds + 1)}
    arms['KNOBS_ONLY'] = knobs_only(tr)
    if extra_only:
        arms.update({'NULL%d' % s: null_env(tr, s) for s in range(5, 5 + seeds)})
    r = subprocess.run([sys.executable, 'studies/stage2_ab.py', 'send', '--tag', TAG, '--asset', ASSET, '--trunk', '{}', '--arms',
                        json.dumps(arms), '--weekly', '--split', '4', '--no-live'], cwd=ROOT, capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    text = (r.stdout or '') + ('' if r.returncode == 0 else '\nFAILED rc %d: %s\n' % (r.returncode, (r.stderr or '')[-300:]))
    with open(os.path.join(PROOF, 'send_null2.out' if extra_only else 'send_null.out'), 'w', encoding='utf-8') as f:
        f.write(text)
    print('NULL SENT: %d arms, rc %d' % (len(arms), r.returncode))
    return r.returncode


HOLD_FIRST, HOLD_LAST = '2025-05-05', '2025-10-27'      # 26 weekly accounts opened AFTER every start the loop selected on (it stopped at 2025-04-28)


def send_holdout(seeds=2, tag=None):
    """THE HOLDOUT (engine 10-29): accounts opened 2025-05-05..2025-10-27, each with at least 12 months of data. No selection ever used a
    start in this window. Arms: LIVE, the TRUNK, KNOBS_ONLY (no layers) and shifted-layer nulls -> proof/send_holdout.out"""
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import proof_xrp3m as P
    frozen = json.load(open(os.path.join(PROOF, 'frozen_trunk.json'), encoding='utf-8'))
    tr = P.coin_trunk(frozen['trunk'], ASSET)
    tg, asset = (tag, COINS[tag]) if tag else (TAG, ASSET)         # another coin: its own trunk and knobs, no nulls (their layer files are XRP's)
    tr = P.coin_trunk(frozen['trunk'], asset)
    arms = {'TRUNK': tr, 'KNOBS_ONLY': knobs_only(tr)}
    if not tag:
        arms.update({'NULL%d' % s: null_env(tr, s) for s in range(1, seeds + 1)})
    r = subprocess.run([sys.executable, 'studies/stage2_ab.py', 'send', '--tag', tg, '--asset', asset, '--trunk', '{}', '--arms',
                        json.dumps(arms), '--weekly', '--first', HOLD_FIRST, '--last', HOLD_LAST, '--split', '2'], cwd=ROOT,
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    text = (r.stdout or '') + ('' if r.returncode == 0 else '\nFAILED rc %d: %s\n' % (r.returncode, (r.stderr or '')[-300:]))
    with open(os.path.join(PROOF, 'send_holdout%s.out' % ('_' + tag if tag else '')), 'w', encoding='utf-8') as f:
        f.write(text)
    print('HOLDOUT SENT: %d arms + LIVE, rc %d' % (len(arms), r.returncode))
    return r.returncode


def read_holdout(fetched=None, quiet=False, tag=None):
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    sys.path.insert(0, os.path.join(ROOT, 'studies'))
    import proof_xrp3m as P
    import stage2_ab as S
    fetched = set() if fetched is None else fetched
    path = os.path.join(PROOF, 'send_holdout%s.out' % ('_' + tag if tag else ''))
    if not os.path.exists(path):
        return {}
    got = {}
    for key, ref in P.runs_of(path).items():
        if str(ref).startswith('FAILED'):
            continue
        rid = P.masked({'x': ref})['x']
        P.run_dir(ref, fetched)
        for r in S.rows_of(rid, key.split('#')[0]):
            got.setdefault(key.split('#')[0], []).append(r)
    live = got.get('LIVE', [])
    out = {'starts': len({r.get('start') for r in live}), 'arms': {}}
    for arm, rs in sorted(got.items()):
        if arm == 'LIVE':
            continue
        n = len({r.get('start') for r in rs})
        if n < len({r.get('start') for r in live}) or not live:
            out['arms'][arm] = {'state': 'running', 'starts': n}
            continue
        c = S.compare(live, rs)
        out['arms'][arm] = {'state': 'done', 'median': c['all']['median'], 'better': c['all']['better'], 'worse': c['all']['worse'],
                            'deaths': c['all'].get('deaths'), 'low_p10': c['all'].get('low_p10')}
    if not quiet:
        print(json.dumps(out))
    return out


COINS = {'ADA3mW_C': 'ada', 'NEAR3mW_C': 'near', 'DOGE3mW_C': 'doge'}
HUNT_COINS = dict(COINS, **{'XRP3mW_C': 'xrp', 'ENA3mW_C': 'ena'})      # the per-coin hunts (coin_hunt.py): XRP and ENA joined on 10-31, XRP from the live test tag's n3 5
# 11-04 (the admin: "run 25 hunters"; every family had run on the five 3m wide tags, so the hunter had no work): the fund's
# other live tags (pinned in compute/live_picks_pinned.json, all in the live catalog) hunt the same way, on their own timeframe
HUNT_COINS.update({'XRP6mW_C': 'xrp', 'XRP9mT_C': 'xrp', 'DOGE9mW_C': 'doge', 'ADA6mT_C': 'ada', 'ADA26mW_C': 'ada', 'NEAR26mW_C': 'near'})
# 11-05 (MATH_NEXT_1106): three tight tags get one-arm hunts carried from their wide sibling (run by hand, not by the autopilot)
HUNT_COINS.update({'NEAR3mT_C': 'near', 'DOGE3mT_C': 'doge', 'XRP6mT_C': 'xrp'})
HUNT_COINS.update({'DOGE9mT_C': 'doge', 'ADA3mT_C': 'ada', 'XRP3mT_C': 'xrp', 'ENA3mT_C': 'ena'})                     # 11-05: autopilot OWN_TAGS, never hunted before
# 11-06 N-COVERAGE: every live WaveTrend tag of the bot's catalog is huntable, not only the hand list above (47 live, 18 listed)
try:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import live_tags as _LT
    for _tag, _asset in _LT.hunt_tags().items():
        HUNT_COINS.setdefault(_tag, _asset)
except Exception:                                             # noqa: BLE001 (no catalog and no cache: the hand list stands)
    pass


def send_coin_knobs(tag):
    """THE KNOBS WITHOUT THE LAYERS ON ANOTHER COIN (10-29): the XRP trunk's layers were fitted to XRP; the full trunk beat live on DOGE, lost on
    ADA and died on NEAR. Does the trunk WITHOUT its layers (the knobs: N3, N2, VK, flip levers...) do better there? -> proof/send_knobs_<tag>.out"""
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import proof_xrp3m as P
    asset = COINS[tag]
    frozen = json.load(open(os.path.join(PROOF, 'frozen_trunk.json'), encoding='utf-8'))
    tr = P.coin_trunk(frozen['trunk'], asset)
    r = subprocess.run([sys.executable, 'studies/stage2_ab.py', 'send', '--tag', tag, '--asset', asset, '--trunk', '{}', '--arms',
                        json.dumps({'KNOBS_ONLY': knobs_only(tr)}), '--weekly', '--split', '4', '--no-live'], cwd=ROOT, capture_output=True,
                       text=True, encoding='utf-8', errors='replace')
    text = (r.stdout or '') + ('' if r.returncode == 0 else '\nFAILED rc %d: %s\n' % (r.returncode, (r.stderr or '')[-300:]))
    with open(os.path.join(PROOF, 'send_knobs_%s.out' % tag), 'w', encoding='utf-8') as f:
        f.write(text)
    print('COIN KNOBS SENT %s rc %d' % (tag, r.returncode))
    return r.returncode


SPACE_LAYER = 'data/loop_layers/abdi_spread_596c74_hi.csv'     # any bank layer whose code is in the repo: the rule (quantile 0.0) applies on every bar
SPACE_MULTS = ('0.7', '0.85', '1.15', '1.3', '1.5')


def send_coin_space(tag, mults=SPACE_MULTS):
    """A COIN'S OWN SPACING (10-30; SI000034 method 1, scale-free distances): ADA and NEAR lose their knobs-only trunk (628 and 232 against live
    1,123 and 729), and the ladder spacing is in price percent, tuned on XRP. The knobs-only trunk with the ladder spacing multiplied on every
    bar by m. -> proof/send_space_<tag>.out"""
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import proof_xrp3m as P
    asset = COINS[tag]
    frozen = json.load(open(os.path.join(PROOF, 'frozen_trunk.json'), encoding='utf-8'))
    ko = knobs_only(P.coin_trunk(frozen['trunk'], asset))
    arms = {'SP_%s' % m: dict(ko, B4L_LOOP_LAYER=SPACE_LAYER, B4L_LOOP_LAYER_RULE='space:hi:0.0:%s' % m) for m in mults}
    r = subprocess.run([sys.executable, 'studies/stage2_ab.py', 'send', '--tag', tag, '--asset', asset, '--trunk', '{}', '--arms',
                        json.dumps(arms), '--weekly', '--split', '4', '--no-live'], cwd=ROOT, capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    text = (r.stdout or '') + ('' if r.returncode == 0 else '\nFAILED rc %d: %s' % (r.returncode, (r.stderr or '')[-300:]))
    with open(os.path.join(PROOF, 'send_space_%s.out' % tag), 'w', encoding='utf-8') as f:
        f.write(text)
    print('COIN SPACE SENT %s: %d arms rc %d' % (tag, len(arms), r.returncode))
    return r.returncode


def read_coin_space(tag, fetched=None):
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    sys.path.insert(0, os.path.join(ROOT, 'studies'))
    import proof_xrp3m as P
    import stage2_ab as S
    fetched = set() if fetched is None else fetched

    def rows(path, pre):
        got = {}
        for key, ref in P.runs_of(path).items():
            if key.startswith(pre) and not str(ref).startswith('FAILED'):
                rid = P.masked({'x': ref})['x']
                P.run_dir(ref, fetched)
                for r in S.rows_of(rid, key.split('#')[0]):
                    got.setdefault(key.split('#')[0], []).append(r)
        return got
    live = rows(os.path.join(PROOF, 'send_%s.out' % tag), 'LIVE').get('LIVE', [])
    out = {'tag': tag, 'arms': {}}
    for arm, rs in sorted(rows(os.path.join(PROOF, 'send_space_%s.out' % tag), 'SP_').items()):
        n = len({r.get('start') for r in rs})
        if n < 91:
            out['arms'][arm] = {'state': 'running', 'starts': n}
            continue
        c = S.compare(live, rs)
        out['arms'][arm] = {'state': 'done', 'better': c['all']['better'], 'worse': c['all']['worse'], 'fresh_median': c['fresh']['median'],
                            'deaths': c['all'].get('deaths')}
    return out


def send_coin_null(tag, seeds=3):
    """THE TRUNK'S LAYERS ROLLED IN TIME ON ANOTHER COIN (10-30): on DOGE the XRP trunk beat live (1,006 against 823) and the knobs alone did not
    (421), the opposite of XRP, where the layers added nothing over their shifted copies. Do the DOGE layers carry timing, or only a rule? -> proof/send_null_<tag>.out"""
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import proof_xrp3m as P
    asset = COINS[tag]
    frozen = json.load(open(os.path.join(PROOF, 'frozen_trunk.json'), encoding='utf-8'))
    tr = P.coin_trunk(frozen['trunk'], asset)
    arms = {'NULL%d' % n: null_env(tr, n) for n in range(1, seeds + 1)}
    r = subprocess.run([sys.executable, 'studies/stage2_ab.py', 'send', '--tag', tag, '--asset', asset, '--trunk', '{}', '--arms',
                        json.dumps(arms), '--weekly', '--split', '4', '--no-live'], cwd=ROOT, capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    text = (r.stdout or '') + ('' if r.returncode == 0 else '\nFAILED rc %d: %s\n' % (r.returncode, (r.stderr or '')[-300:]))
    with open(os.path.join(PROOF, 'send_null_%s.out' % tag), 'w', encoding='utf-8') as f:
        f.write(text)
    print('COIN NULL SENT %s: %d arms rc %d' % (tag, len(arms), r.returncode))
    return r.returncode


def read_coin_null(tag, fetched=None):
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    sys.path.insert(0, os.path.join(ROOT, 'studies'))
    import proof_xrp3m as P
    import stage2_ab as S
    fetched = set() if fetched is None else fetched

    def rows(path, pre):
        got = {}
        for key, ref in P.runs_of(path).items():
            if key.startswith(pre) and not str(ref).startswith('FAILED'):
                rid = P.masked({'x': ref})['x']
                P.run_dir(ref, fetched)
                for r in S.rows_of(rid, key.split('#')[0]):
                    got.setdefault(key.split('#')[0], []).append(r)
        return got
    base = os.path.join(PROOF, 'send_%s.out' % tag)
    live = rows(base, 'LIVE').get('LIVE', [])
    full = rows(base, 'TRUNK').get('TRUNK', [])
    nulls = rows(os.path.join(PROOF, 'send_null_%s.out' % tag), 'NULL')
    out = {'tag': tag, 'arms': {}}
    for arm, rs in sorted(nulls.items()):
        if len({r.get('start') for r in rs}) < 91:
            out['arms'][arm] = {'state': 'running', 'starts': len({r.get('start') for r in rs})}
            continue
        vl = S.compare(live, rs)
        out['arms'][arm] = {'state': 'done', 'vs_live': {k: vl['all'].get(k) for k in ('better', 'worse')}, 'fresh_median': vl['fresh']['median']}
    if full:
        vt = S.compare(live, full)
        out['trunk_fresh_median'] = vt['fresh']['median']
    return out


def read_coin_knobs(tag, fetched=None):
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    sys.path.insert(0, os.path.join(ROOT, 'studies'))
    import proof_xrp3m as P
    import stage2_ab as S
    fetched = set() if fetched is None else fetched

    def rows(path, pre):
        got = []
        for key, ref in P.runs_of(path).items():
            if key.startswith(pre) and not str(ref).startswith('FAILED'):
                rid = P.masked({'x': ref})['x']
                P.run_dir(ref, fetched)
                got += S.rows_of(rid, key.split('#')[0])
        return got
    live = rows(os.path.join(PROOF, 'send_%s.out' % tag), 'LIVE')
    full = rows(os.path.join(PROOF, 'send_%s.out' % tag), 'TRUNK')
    ko = rows(os.path.join(PROOF, 'send_knobs_%s.out' % tag), 'KNOBS')
    if len({r.get('start') for r in ko}) < 91:
        return {'tag': tag, 'state': 'running', 'starts': len({r.get('start') for r in ko})}
    a, b = S.compare(live, ko), S.compare(live, full)
    pick = lambda c: {'better': c['all']['better'], 'worse': c['all']['worse'], 'fresh': c['fresh']['median'], 'deaths': c['all'].get('deaths')}
    return {'tag': tag, 'state': 'done', 'knobs_only_vs_live': pick(a), 'full_trunk_vs_live': pick(b)}


def read(fetched=None, quiet=False):
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    sys.path.insert(0, os.path.join(ROOT, 'studies'))
    import proof_xrp3m as P
    import stage2_ab as S
    fetched = set() if fetched is None else fetched

    def rows(path, arm_prefix):
        got = {}
        for key, ref in P.runs_of(path).items():
            if not key.startswith(arm_prefix) or str(ref).startswith('FAILED'):
                continue
            rid = P.masked({'x': ref})['x']
            P.run_dir(ref, fetched)
            for r in S.rows_of(rid, key.split('#')[0]):
                got.setdefault(key.split('#')[0], []).append(r)
        return got
    live = rows(os.path.join(PROOF, 'send_wide.out'), 'LIVE').get('LIVE', [])
    trunk = rows(os.path.join(PROOF, 'send_wide.out'), 'TRUNK').get('TRUNK', [])
    nulls = rows(os.path.join(PROOF, 'send_null.out'), 'NULL')
    for extra in ('send_null2.out',):
        if os.path.exists(os.path.join(PROOF, extra)):
            nulls.update(rows(os.path.join(PROOF, extra), 'NULL'))
            nulls.update(rows(os.path.join(PROOF, extra), 'KNOBS'))
    out = {'live_starts': len(live), 'trunk_starts': len(trunk), 'arms': {}}
    for arm, rs in sorted(nulls.items()):
        if len({r.get('start') for r in rs}) < 91:
            out['arms'][arm] = {'state': 'running', 'starts': len({r.get('start') for r in rs})}
            continue
        vl, vt = S.compare(live, rs), S.compare(trunk, rs)
        out['arms'][arm] = {'state': 'done', 'vs_live': {k: vl['all'].get(k) for k in ('better', 'worse', 'p')},
                            'fresh_median': vl['fresh']['median'], 'vs_trunk': {k: vt['all'].get(k) for k in ('better', 'worse', 'p')},
                            'beats_live': vl['beats']}
    if not quiet:
        print(json.dumps(out))
    return out


def selftest():
    tr = {'B4L_WT_N3': '5', 'B4L_LOOP_LAYER': 'data/loop_layers/volcorr2_d6eb31_lo.csv', 'B4L_LOOP_LAYER2': 'data/loop_layers/a_b_cb127b_hi.csv',
          'B4L_LOOP_LAYER2_RULE': 'hi:0.9', 'B4L_MODE_HOLD_FILE': 'compute/x.npz'}
    n = null_env(tr, 3)
    assert n['B4L_LOOP_LAYER'] == 'data/loop_layers/volcorr2_d6eb31__n3_lo.csv' and n['B4L_LOOP_LAYER2'] == 'data/loop_layers/a_b_cb127b__n3_hi.csv', n
    assert n['B4L_WT_N3'] == '5' and n['B4L_LOOP_LAYER2_RULE'] == 'hi:0.9' and n['B4L_MODE_HOLD_FILE'] == 'compute/x.npz'
    assert null_env(tr, 1) != null_env(tr, 2)
    assert set(COINS.values()) == {'ada', 'near', 'doge'}
    assert HOLD_FIRST > '2025-04-28' and HOLD_FIRST < HOLD_LAST
    assert knobs_only(tr) == {'B4L_WT_N3': '5', 'B4L_MODE_HOLD_FILE': 'compute/x.npz'}, knobs_only(tr)
    print('PROOF NULL SELFTEST: 3 of 3')
    return 0


if __name__ == '__main__':
    if sys.argv[1:] == ['--selftest']:
        sys.exit(selftest())
    cmd = (sys.argv[1:] or ['read'])[0]
    if cmd == 'send-coin-knobs':
        sys.exit(max(send_coin_knobs(tg) for tg in COINS))
    if cmd == 'read-coin-knobs':
        print(json.dumps([read_coin_knobs(tg) for tg in COINS]))
        sys.exit(0)
    if cmd == 'send-coin-space':
        sys.exit(send_coin_space(sys.argv[2]))
    if cmd == 'read-coin-space':
        print(json.dumps(read_coin_space(sys.argv[2])))
        sys.exit(0)
    if cmd == 'send-coin-null':
        sys.exit(send_coin_null(sys.argv[2]))
    if cmd == 'read-coin-null':
        print(json.dumps(read_coin_null(sys.argv[2])))
        sys.exit(0)
    if cmd == 'send-holdout':
        sys.exit(send_holdout(tag=sys.argv[2] if len(sys.argv) > 2 else None))
    if cmd == 'read-holdout':
        read_holdout(tag=sys.argv[2] if len(sys.argv) > 2 else None)
        sys.exit(0)
    if cmd == 'send':
        sys.exit(send(int(sys.argv[sys.argv.index('--seeds') + 1]) if '--seeds' in sys.argv else 4, '--more' in sys.argv))
    read()
