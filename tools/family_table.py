#!/usr/bin/env python3
"""family_table.py - which kinds of change improve the strategy, from every hunt the loop box ran (engine, 2026-11-02).

The admin 11-02: "what is your vision ... burn for nothing? or it self improve and evolve?" The loop evolves only if the
next work goes where the gains were. This reads every hunt state on the loop box (~/engine_loop/*/<COIN>3mW_C.json: per
round the arms screened, the ones that passed the screen, each tried arm's holdout, the arm that moved the coin) and
writes one row per FAMILY of arm (take-profit levels, WaveTrend lengths, one ladder number, ...) and per THEME (take-profit,
indicator, ladder, flip, timing, ...):

    passed   arms of the family that passed the screen (a near miss counts here)
    tried    arms that reached the 25 holdout accounts
    held     tried arms whose holdout had more better than worse accounts
    moved    rounds the family won (the coin's knobs took it)
    gain     the product of the holdout medians' ratios of its wins (1.10 = +10 %)
    coins    the coins it won on

The theme weights (wins first, then held, a small floor so a theme that never ran still gets a try) are what the card
makers read to choose the next mechanism and research cards: tools/engine_cards.py mechs, tools/card_refill.py.

    python tools/family_table.py            fetch from the box, write ~/B4L/agents/engine/family_table.json, print it
    python tools/family_table.py --local F  the same from a saved dump (F = JSON of {home/file: state})
    python tools/family_table.py --selftest
"""
import json
import math
import os
import re
import subprocess
import sys
import time

OUT = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'family_table.json')
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
DUMP = r'''
import json, glob, os
out = {}
for f in glob.glob(os.path.expanduser('~/engine_loop/*/*3mW_C.json')):
    try:
        d = json.load(open(f))
    except Exception:
        continue
    out[f.split('engine_loop/', 1)[1]] = {'rounds': d.get('rounds') or [], 'knobs': d.get('knobs') or {}}
print(json.dumps(out))
'''
# arm name -> theme (the arm tables: tools/loop_v2.py neighbours, tools/coin_hunt.py)
THEMES = [
    ('takeprofit', r'^(TPL|TPS|TPSS|TPSL|TPD|TPLV)|^CS_(tp_|TP)'),
    ('indicator', r'^(N\d|SG|SGK|CK|HG|HM|SRC|SIG|CIK|X4|CISQ|DEV|WT)'),
    ('flip', r'^(F2|FDN|FLIP)|^CS_(FMEF|flip)'),
    ('timing', r'^(TOD|DOW|RE\d)'),
    ('risk', r'^(RC|VTB|CIS|RUIN)'),
    ('ladder', r'^CS_'),
]


def family_of(arm):
    """the arm's family: a ladder number's name (CS_tp_long_close_085 -> CS_tp_long_close), else its letters
    (TPL3_80 -> TPL, N4_935 -> N, X4ER05 -> X4ER, TPSS50 -> TPSS, CK_0.0175 -> CK)"""
    if arm.startswith('CS_'):
        m = re.match(r'^(CS_[A-Za-z_]+?)_?\d[\d.]*$', arm)
        return m.group(1) if m else arm
    m = re.match(r'^(X4[A-Z]+|[A-Z]+)', arm)
    return m.group(1) if m else arm


def theme_of(arm):
    for name, rx in THEMES:
        if re.search(rx, arm):
            return name
    return 'other'


def coin_of(path):
    m = re.search(r'([A-Z]+)3mW_C\.json$', path)
    return m.group(1) if m else '?'


def table(states):
    """{family: row} and {theme: row} from {path: {'rounds': [...]}}"""
    fam, seen = {}, set()
    for path, st in states.items():
        coin = coin_of(path)
        for r in st.get('rounds') or []:
            key = (coin, r.get('at'), r.get('moved'), json.dumps(r.get('knobs'), sort_keys=True))
            if key in seen:                          # a hunt home copied into another (a seed run) repeats its rounds
                continue
            seen.add(key)
            for a in r.get('passed') or []:
                fam.setdefault(family_of(a), _row(a))['passed'] += 1
            for t in r.get('tried') or []:
                row = fam.setdefault(family_of(t['arm']), _row(t['arm']))
                row['tried'] += 1
                h = t.get('holdout') or {}
                if (h.get('better') or 0) > (h.get('worse') or 0):
                    row['held'] += 1
                if t['arm'] == r.get('moved'):
                    med = h.get('median') or [0, 0]
                    if med[0] and med[1]:
                        row['log_gain'] += math.log(med[1] / med[0])
                    row['moved'] += 1
                    row['coins'] = sorted(set(row['coins']) | {coin})
                    row['wins'].append('%s %s %s' % (coin, t['arm'], r.get('at')))
    themes = {}
    for f, row in fam.items():
        t = themes.setdefault(row['theme'], {'families': 0, 'passed': 0, 'tried': 0, 'held': 0, 'moved': 0, 'log_gain': 0.0, 'coins': []})
        t['families'] += 1
        for k in ('passed', 'tried', 'held', 'moved', 'log_gain'):
            t[k] += row[k]
        t['coins'] = sorted(set(t['coins']) | set(row['coins']))
    for d in list(fam.values()) + list(themes.values()):
        d['gain'] = round(math.exp(d.pop('log_gain')), 4)
    return fam, themes


def _row(arm):
    return {'theme': theme_of(arm), 'passed': 0, 'tried': 0, 'held': 0, 'moved': 0, 'log_gain': 0.0, 'coins': [], 'wins': []}


def weights(themes, floor=0.05):
    """the share of the next mechanism and research cards per theme: wins weigh most, a held holdout a third, every theme a floor"""
    raw = {t: floor + d['moved'] + d['held'] / 3.0 + 2.0 * math.log(max(d['gain'], 1.0)) for t, d in themes.items()}
    for t, _rx in THEMES:
        raw.setdefault(t, floor)
    tot = sum(raw.values())
    return {t: round(v / tot, 3) for t, v in sorted(raw.items(), key=lambda kv: -kv[1])}


def fetch():
    r = subprocess.run(['ssh', '-o', 'ConnectTimeout=20', 'vultr', 'python3 -'], input=DUMP, capture_output=True, text=True,
                       encoding='utf-8', errors='replace', timeout=180, **NOWIN)
    if r.returncode != 0:
        raise RuntimeError('the loop box did not answer: %s' % (r.stderr or '')[-300:])
    return json.loads(r.stdout)


def report(fam, themes, w):
    lines = ['THEME        moved held tried passed  gain   coins            next-card share']
    for t, d in sorted(themes.items(), key=lambda kv: (-kv[1]['moved'], -kv[1]['held'])):
        lines.append('%-12s %5d %4d %5d %6d  %5.3f  %-16s %4.0f %%' % (t, d['moved'], d['held'], d['tried'], d['passed'], d['gain'],
                                                                   ','.join(d['coins']), 100 * w.get(t, 0)))
    lines.append('')
    lines.append('FAMILY                     theme       moved held tried passed  gain   coins')
    for f, d in sorted(fam.items(), key=lambda kv: (-kv[1]['moved'], -kv[1]['held'], -kv[1]['passed']))[:30]:
        lines.append('%-26s %-11s %5d %4d %5d %6d  %5.3f  %s' % (f, d['theme'], d['moved'], d['held'], d['tried'], d['passed'], d['gain'], ','.join(d['coins'])))
    return '\n'.join(lines)


def selftest():
    ok = 0
    assert [family_of(a) for a in ('CS_tp_long_close_085', 'TPL3_80', 'N4_935', 'X4ER05', 'TPSS50', 'CK_0.0175', 'CS_FMEF115')] == \
        ['CS_tp_long_close', 'TPL', 'N', 'X4ER', 'TPSS', 'CK', 'CS_FMEF']
    ok += 1
    assert [theme_of(a) for a in ('TPL3_80', 'CS_tp_short_close_115', 'N4_935', 'CS_FMEF115', 'TOD1', 'CS_lf_set_p_115', 'RC50')] == \
        ['takeprofit', 'takeprofit', 'indicator', 'flip', 'timing', 'ladder', 'risk']
    ok += 1
    st = {'a/ADA3mW_C.json': {'rounds': [
        {'at': 't1', 'passed': ['N1_800', 'CK_0.0175'], 'tried': [
            {'arm': 'N1_800', 'holdout': {'median': [900, 800], 'better': 4, 'worse': 21}},
            {'arm': 'CK_0.0175', 'holdout': {'median': [900, 990], 'better': 16, 'worse': 8}}], 'moved': 'CK_0.0175', 'knobs': {}},
        {'at': 't2', 'passed': ['TOD1'], 'tried': [], 'moved': None, 'knobs': {'B4L_WT_CIK': '0.0175'}}]},
        'b/ADA3mW_C.json': {'rounds': [{'at': 't1', 'passed': ['N1_800', 'CK_0.0175'], 'tried': [
            {'arm': 'CK_0.0175', 'holdout': {'median': [900, 990], 'better': 16, 'worse': 8}}], 'moved': 'CK_0.0175', 'knobs': {}}]}}
    fam, th = table(st)
    assert fam['CK']['moved'] == 1 and fam['CK']['gain'] == 1.1 and fam['N']['held'] == 0 and fam['N']['tried'] == 1, fam   # the copy counts once
    assert th['indicator']['moved'] == 1 and th['timing']['passed'] == 1 and th['timing']['moved'] == 0, th
    ok += 1
    w = weights(th)
    assert abs(sum(w.values()) - 1) < 0.01 and w['indicator'] > w['timing'] > 0 and w['ladder'] > 0, w
    ok += 1
    print('family_table selftest: %d/4' % ok)
    return 0


def main():
    if '--selftest' in sys.argv:
        return selftest()
    states = json.load(open(sys.argv[sys.argv.index('--local') + 1], encoding='utf-8')) if '--local' in sys.argv else fetch()
    fam, th = table(states)
    w = weights(th)
    out = {'at': time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), 'homes': len(states), 'themes': th, 'weights': w, 'families': fam}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT + '.tmp', 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=1)
    os.replace(OUT + '.tmp', OUT)
    print(report(fam, th, w))
    print('\n%d hunt homes; written %s' % (len(states), OUT))
    return 0


if __name__ == '__main__':
    sys.exit(main())
