#!/usr/bin/env python3
"""plain.py - the ONE list of plain names for everything engine talks about (engine, 2026-10-31).

The admin 10-31: "fix the naming problem, I do not care how long it takes; I have no idea what you are talking about with all those weird names you keep inventing."
Every code name the engine's tools print (an arm like TPSL110, a version like SGKhull, a switch like B4L_WT_CISQ, a group, a runner, a model on a plan) gets a plain
sentence here. One rule: say what it DOES, in words a person who does not know the code can follow; the code stays in brackets so it can still be found.

    python tools/plain.py TPSL110 X4CLV05 CS_set_mult_115     the plain words for each arm name
    python tools/plain.py glossary                            the whole glossary as markdown (master_builds/GLOSSARY_PLAIN_NAMES.md is this output)
    python tools/plain.py --selftest
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# what the jobs on GitHub are for (tools/jobs_by_group.py uses the left side)
GROUPS = {
    'FREE FLEET (AI agent windows)': 'Free AI team: 5 windows, each holds 9 AI agents that read papers and write rules for us',
    'ENDLESS LOOP v2 (trunk and layer screens)': 'Old idea-screening loop: tests extra signal layers on XRP (found almost nothing; being switched off)',
    'HUNT (per-coin knob search)': 'Per-coin tuning: the engine lead\'s own tests of settings for one coin, one change at a time; a winner goes to the bot as advice. It is not the compute fleet',
    'NEW INDICATOR / EXPLORATION': 'New indicator tests: tries changes to the WaveTrend indicator itself',
    'LADDER-NUMBERS SWEEP (strategy versions)': 'Ladder settings tests: one-off tests of a small change (15 percent up and down) to each number of a coin\'s order ladder; each test job lasts about 13 minutes',
    'COMPUTE FLEET (donor nodes)': 'The compute fleet (optimizer and hunter): the grid machines that search strategy settings and feed the bot with configs. This is the real compute fleet and it is mandatory',
    'SWEEP HUNT (sweep strategy knobs)': 'Sweep strategy tuning: the same kind of search for the liquidity-sweep strategy',
    'OTHER study runs from the loop box (names not matched yet)': 'Not yet identified: test runs sent from the loop box before the run registry existed (new ones are always named)',
    'TRANSFER / STACKING TESTS': 'Transfer and combination tests: does a setting that worked on one coin work on another, and do two settings add up when combined',
}
# what the runners are
RUNNERS = {
    'r0': 'Team window 0 (strategy ideas)', 'r1': 'Team window 1 (strategy ideas)',
    'r2': 'Team window 2 (research)', 'r3': 'Team window 3 (research)', 'r8': 'Team window 8 (research)',
    'r4': 'Team window 4 (switched off)', 'r5': 'Team window 5 (switched off)', 'r6': 'Team window 6 (switched off)', 'r7': 'Team window 7 (switched off)',
    'r9': 'Team window 9 (switched off)',
}
# the loop's layer variants: how a candidate signal layer is used
LAYER_VARIANTS = {
    'hi': 'stop opening orders while the layer reads in its top 10 percent',
    'lo': 'stop opening orders while the layer reads in its bottom 10 percent',
    'szhi': 'halve the order size while the layer reads high',
    'sphi': 'place new orders 1.6 times farther away while the layer reads high',
    'splo': 'place new orders 1.6 times farther away while the layer reads low',
    'sphis': 'the same as sphi, for the short side only',
    'knob': 'a small change to one of the strategy\'s own settings (not a layer)',
}
# the plans of a model
def plan_of(provider, model):
    m = str(model or '')
    if m.startswith('opencode-go/'):
        return 'OpenCode Go plan (paid plan, no rate limit)'
    if provider == 'opencode' and m.startswith('opencode/'):
        return 'the old OpenCode free gate (free tier, rate limited)'
    return {'orca': 'Orca (free keys)', 'vercel': 'Vercel gateway (free)', 'openrouter': 'OpenRouter (free models)', 'nous': 'Nous (free)'}.get(provider, str(provider))


def _num(v):
    try:
        f = float(v)
        return ('%g' % f)
    except (TypeError, ValueError):
        return str(v)


SRC = {'hlc3': 'the average of high, low and close', 'close': 'the close', 'hl2': 'the middle of high and low', 'ohlc4': 'the average of open, high, low and close'}
X4 = {'clv': 'money flow (where the close sits in each candle, weighted by volume)', 'wpr': 'where the close sits in the recent high-low range (Williams %R)',
      'er': 'trend efficiency (how straight the recent move was, Kaufman)', 'srsi': 'stochastic RSI', 'fund': 'the perpetual funding rate (how crowded the longs or shorts are)'}
SIGK = {'ema': 'an exponential average', 'wma': 'a linearly weighted average', 'dema': 'a double exponential average (less lag)', 'hull': 'a Hull average (little lag, still smooth)', 'sma': 'a plain average (the original)'}
KEYGLOSS = [(r'_mult$', 'the size multiplier of an order'), (r'_p2$', 'the second order distance, in percent'), (r'_p$', 'an order distance, in percent'),
            (r'_thr$', 'a count threshold'), (r'close$', 'the share closed at each take-profit level'), (r'_pct$', 'a percent step of the closing ladder'),
            (r'^fan_', 'a strength of the fan layer')]


def key_words(k):
    for rx, w in KEYGLOSS:
        if re.search(rx, k):
            return w
    return 'a ladder number'


def describe_env(env):
    """plain words for one arm's environment settings (a dict B4L_* -> value)"""
    parts = []
    e = dict(env)
    x4 = e.pop('B4L_WT_X4', None)
    xw = e.pop('B4L_WT_XW', None)
    xs = e.pop('B4L_WT_XS', None)
    e.pop('B4L_WT_X4A', None)
    if x4:
        parts.append('add a fourth part to the WaveTrend: %s, weight %s%s' % (X4.get(x4, x4), _num(xw or 1), ', inverted' if xs == '-' else ''))
    for k, v in sorted(e.items()):
        if k == 'B4L_CFG_SCALE':
            try:
                d = json.loads(v)
            except ValueError:
                d = {}
            for kk, f in d.items():
                parts.append('ladder setting %s (%s) x%s' % (kk, key_words(kk), _num(f)))
        elif k == 'B4L_DOW_SPACE':
            parts.append('the first order distance follows the day of the week: wider on the days that usually move more (strength %s, fitted on the previous 8 same weekdays)' % _num(v))
        elif k == 'B4L_REENTRY':
            _b, _, _n = str(v).partition(':')
            parts.append('after a profitable close the next first buy waits for a dip %sx deeper for %s bars' % (_num(_b), _n))
        elif k == 'B4L_TOD_SPACE':
            parts.append('the first order distance follows the hour of the day: wider in the hours that usually move more, narrower in quiet ones (strength %s, fitted on the previous 28 days)' % _num(v))
        elif k == 'B4L_TP_SCALE':
            side = ''
            vv = str(v).upper()
            if ':' in vv:
                who, _, vv = vv.rpartition(':')
                side = {'L': ' on the long side', 'S': ' on the short side', 'LS': ' on both sides'}.get(who, '')
            parts.append('every take-profit distance x%s%s' % (_num(vv), side or ' on both sides'))
        elif k == 'B4L_TP_LEVEL':
            vv = str(v).upper()
            who = vv.split(':')[0] if vv.count(':') == 2 else 'LS'          # 11-06 side form 'L:j:k' / 'S:j:k'
            j, _, f = (vv.split(':', 1)[1] if vv.count(':') == 2 else vv).partition(':')
            parts.append('take-profit level %s alone x%s (%s)' % (j, _num(f), {'L': 'long side only', 'S': 'short side only'}.get(who, 'both sides')))
        elif k == 'B4L_TP_DECAY':
            parts.append('take-profit distance shrinks with the age of the position (%s bars)' % v)
        elif k == 'B4L_WT_N1':
            parts.append('WaveTrend channel length = %s' % v)
        elif k == 'B4L_WT_N2':
            parts.append('WaveTrend channel smoothing = %s' % v)
        elif k == 'B4L_WT_N3':
            parts.append('WaveTrend momentum length = %s' % v)
        elif k == 'B4L_WT_N4':
            parts.append('WaveTrend count window = %s' % v)
        elif k == 'B4L_WT_SIG':
            parts.append('signal line length = %s' % v)
        elif k == 'B4L_WT_SIGK':
            parts.append('signal line is %s' % SIGK.get(v, v))
        elif k == 'B4L_WT_CIK':
            parts.append('channel scale = %s' % v)
        elif k == 'B4L_WT_CISQ':
            parts.append('channel readings capped smoothly at +-%s' % v)
        elif k == 'B4L_WT_DEVK':
            parts.append('channel width from the squared deviation' if v == 'std' else 'channel width from the absolute deviation')
        elif k == 'B4L_WT_HG':
            parts.append('histogram gain = %s' % v)
        elif k == 'B4L_WT_HM':
            parts.append('histogram middle = %s' % v)
        elif k == 'B4L_WT_SRC':
            parts.append('the indicator reads %s' % SRC.get(v, v))
        elif k == 'B4L_WT_SOFT':
            parts.append('soft count of the histogram sides (softness %s)' % v)
        elif k == 'B4L_WT_SMOOTH':
            parts.append('the two short WaveTrend smoothers are Ehlers SuperSmoothers' if v == 'ss' else 'the two short WaveTrend smoothers are EMAs')
        elif k == 'B4L_WT_SSK':
            parts.append('SuperSmoother period = %s x the smoothing length' % v)
        elif k == 'B4L_WT_SUMK':
            parts.append('the count window is averaged exponentially')
        elif k == 'B4L_WT_WTS':
            parts.append('weights of the three WaveTrend parts = %s' % v)
        elif k.startswith('B4L_WT_VISC'):
            parts.append('adaptive channel speed (%s = %s)' % (k[-1], v))
        elif k == 'B4L_FLIP_DWELL':
            parts.append('wait %s bars before flipping' % v)
        elif k == 'B4L_FLIP_BAND':
            parts.append('flip only when the cross clears a band of %s points' % v)
        elif k == 'B4L_FLIP_RUNG':
            parts.append('flip also on the rung level')
        elif k.startswith('B4L_FLIP2'):
            parts.append('flip carry rule (%s)' % v)
        elif k == 'B4L_LEG_STOP_FLIP':
            parts.append('stop and flip a losing leg (%s)' % v)
        elif k == 'B4L_LEG_RUN_HOLD':
            parts.append('hold a running leg longer (%s)' % v)
        elif k == 'B4L_MODE_HOLD':                                   # 11-06: the FDN arms of the box's loop_v2 table
            parts.append('hold a leg by the forecast mode (%s)' % env.get('B4L_MODE_HOLD_RULE', 'on'))
        elif k == 'B4L_RUIN_CAP':
            parts.append('cap the inventory by a ruin estimate (%s)' % v)
        elif k == 'B4L_ADD_LIN':
            parts.append('ladder spacing grows by a line: the n-th add rests (1 + %s x (n+1)) times its first distance' % _num(v))
        elif k == 'B4L_ADD_GEOM':
            parts.append('ladder spacing grows by a power: the n-th add rests %s^n times its first distance' % _num(v))
        elif k == 'B4L_FAN_TURN_GEOM':
            parts.append('the WaveTrend turn fan opens at %s (far and near bands set apart)' % v)
        elif k == 'B4L_FAN_TURN_FAR':
            parts.append('WaveTrend turn fan, far band = %s' % v)
        elif k == 'B4L_FAN_TURN_NEAR':
            parts.append('WaveTrend turn fan, near band = %s' % v)
        elif k == 'B4L_GEO_VOL_K':
            parts.append('ladder spacing follows volatility (%s)' % v)
        elif k in ('B4L_PERM_BAND', 'B4L_PERM_BAND_DAYS', 'B4L_VT_BAND', 'B4L_VOL_GATE', 'B4L_PERSIST_VR_SKIP', 'B4L_CI_SKIP_THR'):
            parts.append('entry filter (%s = %s)' % (k[4:].lower(), v))
        else:
            parts.append('%s = %s' % (k[4:].lower(), v))
    return '; '.join(parts) if parts else 'no change (the base)'


def arms():
    """{arm name: env} from the loop's arm table (floop worktree or the box), {} when it cannot be loaded"""
    try:
        import io
        import contextlib
        for cand in (os.path.join(ROOT, 'tools'), os.path.expanduser('~/B4L_work/engine_wt_floop/tools')):
            if os.path.exists(os.path.join(cand, 'loop_v2.py')):
                sys.path.insert(0, cand)
                sys.path.insert(0, os.path.join(os.path.dirname(cand), 'studies'))
                break
        with contextlib.redirect_stdout(io.StringIO()):
            import loop_v2 as L
            return L.neighbours({})
    except Exception:                                     # noqa: BLE001
        return {}


def arm_words(name, table=None):
    t = table if table is not None else arms()
    if name in t:
        return describe_env(t[name])
    return name


def glossary():
    out = ['# Plain names (engine, written 2026-10-31 for the admin and the site agent)', '',
           'One rule: a name says what the thing DOES. The code name stays in brackets so it can still be found.', '']
    out += ['## What runs on GitHub', ''] + ['- **%s**: %s (old code name: %s)' % (v.split(':')[0], v.split(':', 1)[1].strip(), k) for k, v in GROUPS.items()]
    out += ['', '## The free AI team windows (runners)', ''] + ['- **%s** = %s' % (k, v) for k, v in RUNNERS.items()]
    out += ['', 'A window is ONE GitHub job that holds up to 9 AI agents (seats). Since 10-31 the team keeps 3 windows (0, 1 and 2), about 24 seats; the others are switched off.', '']
    out += ['## Helpers and tests added 10-31', '',
            '- **Orchestrator** (fleet_orchestrator): a program, not an agent. Every 10 minutes it counts seats that never made a call, stops windows that should be off, moves cards to the three kept windows, restarts them when many seats are dead, judges new rules, and writes the next to-do rows of the leader. The leader (the engine agent) decides what to do; the orchestrator only does the chores.',
            '- **Dead seat**: an AI seat that never made a call after two starts, or stays stopped after four. It is replaced in the roster.',
            '- **Rule gate test** (gate_study): a rule an AI proposed is judged by what it does to the strategy: on the bars where the rule is true, every order is sized double, and the 91 weekly accounts are compared with and without it.',
            '- **Bar that shrinks with the looks**: a result must beat a p-value of 0.05 divided by the number of times the same test accounts were looked at (or rules tested), so a lucky pass does not get through.', '']
    out += ['## Layer variants (the old screening loop)', ''] + ['- **%s**: %s' % (k, v) for k, v in LAYER_VARIANTS.items()]
    out += ['', '## Model plans', '', '- **OpenCode Go plan**: a paid plan with no rate limit; its model "beam-free" is the same model as the free-tier one',
            '- **the old OpenCode free gate**: the free tier of the same provider, with rate limits', '- **Orca / Vercel / OpenRouter / Nous**: other providers with free models', '']
    t = arms()
    out += ['## Every test arm in plain words', '', 'An arm is ONE change tried against the coin\'s current settings.', '']
    for n in sorted(t):
        out.append('- **%s**: %s' % (n, describe_env(t[n])))
    return '\n'.join(out) + '\n'


def selftest():
    import tempfile, loop_v2 as _L2     # SELFTEST-LEAK (11-12): loop_v2.log() wrote the test lines into the live loop2.log
    _L2.HOME = tempfile.mkdtemp(prefix='loop2_')
    assert describe_env({'B4L_TP_SCALE': 'L:1.1'}) == 'every take-profit distance x1.1 on the long side'
    assert describe_env({'B4L_TP_LEVEL': '1:0.8'}) == 'take-profit level 1 alone x0.8 (both sides)'
    assert describe_env({'B4L_TP_LEVEL': 'L:1:0.8'}) == 'take-profit level 1 alone x0.8 (long side only)'
    assert describe_env({'B4L_TP_LEVEL': 'S:2:1.25'}) == 'take-profit level 2 alone x1.25 (short side only)'
    d = describe_env({'B4L_WT_X4': 'clv', 'B4L_WT_XW': '0.5', 'B4L_WT_XS': '-'})
    assert 'money flow' in d and 'weight 0.5' in d and 'inverted' in d, d
    assert 'bbsf_p' in describe_env({'B4L_CFG_SCALE': '{"bbsf_p": 1.15}'}) and 'order distance' in describe_env({'B4L_CFG_SCALE': '{"bbsf_p": 1.15}'})
    assert describe_env({}) == 'no change (the base)'
    assert plan_of('opencode', 'opencode-go/beam-free').startswith('OpenCode Go') and plan_of('opencode', 'opencode/beam-free').startswith('the old OpenCode free gate')
    t = arms()
    assert t, 'the arm table did not load: the sentence check would pass with nothing checked'
    if t:                                                 # every arm of the loop's table must have a real sentence, never the bare key = value fallback
        bad = [n for n, env in t.items() if ' = ' in describe_env(env) and not any(w in describe_env(env) for w in ('WaveTrend', 'signal', 'channel', 'histogram', 'indicator', 'filter', 'flip', 'ladder', 'take-profit', 'weights', 'count', 'inventory', 'spacing', 'leg', 'adaptive'))]
        assert not bad, bad[:6]
    print('PLAIN SELFTEST: 6 of 6')
    return 0


def main(argv):
    if '--selftest' in argv:                              # 11-01 (SI001006): the flag counts in any position
        return selftest()
    if argv[:1] == ['glossary']:
        sys.stdout.write(glossary())
        return 0
    if argv:
        t = arms()
        for n in argv:
            print('%s: %s' % (n, arm_words(n, t)))
        return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
