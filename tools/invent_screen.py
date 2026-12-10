#!/usr/bin/env python3
"""invent_screen.py - the invent cards' engine knobs, from a PASS to a measured result (engine, 2026-11-03).

The admin, 11-03: "you made 20k api calls in 1 hours but i see no improvment? you burning them for no gain?". Since 00Z
253 of 278 PASS were invent cards (tools/engine_cards.py: the fleet designs and builds one new ladder mechanism as an engine
knob, OFF by default); project_land keeps only their test files, so not one knob ever ran on real candles. This is the
missing step, on the existing study path (studies/stage2_ab.py on the compute fleet; the laptop only dispatches):

  collect   the PASS rows of invent cards (done-r<runner> on the hub, a slimmed answer filled from its run's artifact) ->
            ~/B4L/agents/engine/invent/<cid>.diff and index.json, each with a static gate: the diff edits the engine
            file itself, carries the card's mark # __<ENV>__, has its test file and writes no other file
  solo      one engine a knob: the pure engine (the hunter's branch) plus the candidate's diff alone, a probe on seeded
            synthetic candles (OFF must give the pure engine's equity and trades to the last digit, ON must change the trades;
            else 'off-changes', 'inert', 'on-error'), then its own stage2_ab run (one arm, the live rules + its knob, the
            monthly starts) with no LIVE; one LIVE run from the pure engine serves every candidate (batch.json).
            The knobs do not stack: 33 of 37 edit the same lines of run_backtest.
  read      stage2_ab collect on the batch: per candidate 'beats' (stage2's rule: train and fresh medians up, no more
            deaths, more starts better than worse, p < 0.10, bad starts no deeper) or 'no gain'. Winners are the hunter's
            next family (loop_v2 arms) and a [master] port card; losers' themes lose weight in tools/family_table.py.
  status    counts per state; the winners

    python tools/invent_screen.py collect | regate | solo [--max N] [--no-send] | read | status | --selftest
"""
import collections
import json
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOME = os.path.expanduser('~/B4L/agents/engine')
DIR = os.path.join(HOME, 'invent')
INDEX = os.path.join(DIR, 'index.json')
WT = os.path.join(HOME, 'wt_invent')
BRANCH = 'invent/stack'
BASE_REF = 'engine/fleet-loop'          # the hunter's branch: its engine is master's (checked by `stack`), plus stage2_ab
ENGINE = 'engines/bull4life_backtest_alt_v1.py'
TEST_PATH = re.compile(r'(^|/)test_[\w.-]*\.py$')
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
sys.path.insert(0, os.path.join(ROOT, 'tools'))

# the probe: seeded synthetic candles (the engine tests' style), OFF and ON; prints one JSON line
PROBE = r'''
import hashlib, json, os, sys
import numpy as np, pandas as pd
sys.path[:0] = ['engines', '.']
env, val = sys.argv[1], sys.argv[2]
import bull4life_backtest_alt_v1 as E
def frame(seed, drift, n=6000):
    # a coin-like price (0.5) and range, so the 2,500 account lives through all three sets (at 100 it died in two of them
    # and 21 knobs read "inert" only because nothing traded after the death)
    rng = np.random.default_rng(seed)
    c = 0.5 * np.exp(np.cumsum(rng.normal(drift, 0.004, n)))
    o = np.r_[c[0], c[:-1]]
    return pd.DataFrame({'open': o, 'high': np.maximum(o, c) * 1.001, 'low': np.minimum(o, c) * 0.999, 'close': c,
                         'volume': np.full(n, 1000.0)}, index=pd.date_range('2025-01-01', periods=n, freq='3min'))
def cfg():
    c = dict(E.CFG); c.update(n1=20, n2=1, n3=1, n4=20, start_usdt=2500.0, lot_size=1); return c
def one(df):
    eq, tr = E.run_backtest(df, cfg())
    h = hashlib.sha1(pd.util.hash_pandas_object(eq['equity'].round(8), index=False).values.tobytes()).hexdigest()[:12]
    return [round(float(eq['equity'].iloc[-1]), 6), int(len(tr)), h]
out = {}
for k, (s, d) in enumerate(((7, 0.0), (11, 0.0003), (13, -0.0003))):
    df = frame(s, d)
    os.environ.pop(env, None)
    off = one(df)
    if val:
        os.environ[env] = val
        try:
            on = one(df)
        except Exception as e:
            on = 'error: %s: %s' % (type(e).__name__, str(e)[:120])
        os.environ.pop(env, None)
    else:
        on = None
    out[str(k)] = {'off': off, 'on': on}
print('PROBE ' + json.dumps(out))
'''


def load():
    try:
        return json.load(open(INDEX, encoding='utf-8'))
    except (OSError, ValueError):
        return {}


def save(ix):
    os.makedirs(DIR, exist_ok=True)
    json.dump(ix, open(INDEX + '.tmp', 'w', encoding='utf-8'), indent=1, sort_keys=True)
    os.replace(INDEX + '.tmp', INDEX)


def split_diff(text):
    out = collections.OrderedDict()
    for part in re.split(r'(?m)^(?=diff --git )', text or ''):
        m = re.match(r'diff --git a/(\S+) b/(\S+)', part)
        if m:
            out[m.group(2)] = part
    return out


def env_of(title):
    m = re.search(r'\((B4L_[A-Z0-9_]+)\)', title or '') or re.search(r'\b(B4L_NEW_[A-Z]+_\d+)\b', title or '')
    return m.group(1) if m else ''


def gate(text, env):
    """(ok, why): the diff edits the engine itself with the card's mark, adds its test, and writes nothing else"""
    parts = split_diff(text)
    if not parts:
        return False, 'no diff'
    if ENGINE not in parts:
        return False, 'the engine file is not edited (a helper or wrapper module instead)'
    other = [p for p in parts if p != ENGINE and not TEST_PATH.search(p)]
    # scratch files beside a real engine edit (add_trail.py, _tmp_*.py, notes) are dropped when the engine and the tests
    # never name them; a file they import is part of the mechanism, and then it is a wrapper, not an engine knob
    kept = ''.join(sec for p, sec in parts.items() if p not in other)
    used = [p for p in other if re.search(r'\b%s\b' % re.escape(os.path.splitext(os.path.basename(p))[0]), kept)]
    if used:
        return False, 'it also writes %s, which the engine or its test uses' % ', '.join(used[:3])
    if not any(TEST_PATH.search(p) for p in parts):
        return False, 'no test file'
    mark = '__%s__' % env
    if not any(ln.startswith('+') and not ln.startswith('+++') and mark in ln for ln in parts[ENGINE].split('\n')):
        return False, 'no added engine line carries %s' % mark
    return True, ''


def clean(text):
    """the diff's engine and test parts only (gate() has checked that nothing kept names the rest)"""
    return ''.join(sec for p, sec in split_diff(text).items() if p == ENGINE or TEST_PATH.search(p))


def regate():
    """the gate again over every saved diff not yet stacked or sent (11-03: the first gate refused real engine edits that
    came with scratch files, and ON values set through a name)"""
    ix = load()
    n = 0
    for k, e in sorted(ix.items()):
        if e.get('state') not in ('refused', 'near-copy', 'gated') or not os.path.exists(os.path.join(DIR, k + '.diff')):
            continue
        text = open(os.path.join(DIR, k + '.diff'), encoding='utf-8').read()
        ok, why = gate(text, e.get('env') or '')
        e.update(state='gated' if ok else 'refused', why=why, value=value_of(text, e.get('env') or '') if ok else '')
        if ok and not e['value']:
            e.update(state='refused', why='its test sets no numeric ON value for %s' % e.get('env'))
        n += e['state'] == 'gated'
    seen = {}
    for k, e in sorted(ix.items()):
        if e.get('state') == 'gated':
            sh = shape(open(os.path.join(DIR, k + '.diff'), encoding='utf-8').read(), e.get('env') or '')
            j = next((j for j, s2 in seen.items() if near(sh, s2) >= NEAR), None)
            if j:
                e.update(state='near-copy', why='%.0f %% the same added code as %s' % (100 * near(sh, seen[j]), j))
            else:
                seen[k] = sh
    save(ix)
    print(status_line(ix))
    return 0


def shape(text, env):
    """the set of code tokens the engine part adds, with the knob's own name and numbers taken out (two builds of one idea
    under different env names compare equal)"""
    sec = split_diff(text).get(ENGINE, '')
    added = [ln[1:] for ln in sec.split('\n') if ln.startswith('+') and not ln.startswith('+++')]
    # 11-03: a diff also carries other knobs from its snapshot (LADDER_40's held LADDER_35, INDICATOR_89, TAKEPROFIT_124),
    # so 35 and 40 compared as different ideas; only the knob's own lines count: a line naming another knob, or using a
    # variable prefix such a line uses (_ni89_...), is left out
    foreign = [ln for ln in added if set(re.findall(r'B4L_NEW_[A-Z]+_\d+', ln)) - {env}]
    pre = {m for ln in foreign for m in re.findall(r'\b(_[a-z]+\d+)_', ln)}
    own = [ln for ln in added if ln not in foreign and not any(x + '_' in ln for x in pre)]
    body = '\n'.join(own).replace(env, 'KNOB').replace(env.lower(), 'knob')   # one line each: a comment ends at its own line
    toks = re.findall(r'[A-Za-z_][A-Za-z0-9_]*', re.sub(r'#.*', ' ', body))
    return {re.sub(r'\d+', '', t) for t in toks}                  # _nl35_raw and _nl40_raw are one name


def near(a, b):
    return len(a & b) / float(len(a | b) or 1)


NEAR = 0.85          # ShinkaEvolve's novelty rejection: a proposal this close to an earlier one is not evaluated again


def value_of(text, env):
    return (values_of(text, env) or [''])[0]


def values_of(text, env):
    """the ON value the candidate's own test sets most often (a number other than 0), '' when none"""
    vals = collections.Counter()
    pat = re.compile(r'''(?:setenv\(|environ\[)\s*['"]%s['"]\s*[\],]\s*=?\s*['"]([^'"]+)['"]''' % re.escape(env))
    for p, sec in split_diff(text).items():
        if not TEST_PATH.search(p):
            continue
        for ln in sec.split('\n'):
            if ln.startswith('+'):
                for v in pat.findall(ln):
                    try:
                        if float(v) != 0 and abs(float(v)) < 1e6:
                            vals[v.strip()] += 1
                    except ValueError:
                        pass
    if not vals:
        # the value through a name (setenv(ENV, value), parametrize, ON = '0.5'): the quoted positive numbers of the
        # test's added lines, away from the bad-value tests
        for p, sec in split_diff(text).items():
            if TEST_PATH.search(p):
                for ln in sec.split('\n'):
                    if ln.startswith('+') and not re.search(r'raises|bad|invalid|wrong|neg', ln, re.I):
                        for v in re.findall(r'''['"](\d+(?:\.\d+)?)['"]''', ln):
                            if 0 < float(v) < 1e6:
                                vals[v] += 1
    return [v for v, _n in vals.most_common()]


# ------------------------------------------------------------------------------------------------------------ collect

NO_DIFF = 'no whole diff (slimmed, its run artifact gone)'
RETRIES = 12                       # hourly collects; a run still going, a dropped wifi or a missing artifact ends in a few


def lost_rows(ix, known=()):
    """11-06: a row refused only because its answer could not be read back (the done file had slimmed it and its run's artifact
    was not there YET: the window still running, the download failed, or the cache held another runner's rooms) is not judged.
    It was refused for good, and 448 of 1522 stayed so (307 of them have their artifact: 112 already on disk, 195 to fetch).
    Rebuilt from the index entry itself (run, runner), so it still reads when the done file has dropped the row."""
    return {k: dict(e) for k, e in ix.items()
            if e.get('state') == 'refused' and str(e.get('why') or '').startswith('no whole diff') and e.get('run')
            and k not in known and int(e.get('tries') or 0) < RETRIES}


def collect():
    import project_land as PL
    ix = load()
    rows = {k: v for k, v in PL.pass_rows().items() if 'invent' in str(v.get('title') or '').lower() and k not in ix}
    redo = lost_rows(ix, rows)
    print('invent_screen: %d new PASS rows of invent cards, %d lost ones to read again; filling slimmed answers from their runs ...'
          % (len(rows), len(redo)), flush=True)
    need = lambda v: not v.get('answer') or PL.judge(v)[0] == 'cut'
    PL.fill_slim(rows, need=need)
    PL.fill_slim(redo, need=need)
    for k, v in redo.items():
        if v.get('answer'):
            rows[k] = v
        else:
            ix[k]['tries'] = int(ix[k].get('tries') or 0) + 1
    os.makedirs(DIR, exist_ok=True)
    seen = {}
    for j, e in sorted(ix.items()):                      # the earlier candidates' shapes, for novelty
        if e.get('state') not in ('refused', 'near-copy') and os.path.exists(os.path.join(DIR, j + '.diff')):
            seen[j] = shape(open(os.path.join(DIR, j + '.diff'), encoding='utf-8').read(), e.get('env') or '')
    for k, v in sorted(rows.items()):
        text = v.get('answer') or ''
        prev_tries = int((ix.get(k) or {}).get('tries') or 0)      # a re-read answer without a diff counts as one more try
        env = env_of(v.get('title'))
        ok, why = gate(text, env) if 'diff --git' in text else (False, NO_DIFF)
        if text:
            open(os.path.join(DIR, k + '.diff'), 'w', encoding='utf-8', newline='\n').write(text)
        ix[k] = {'title': v.get('title'), 'env': env, 'model': v.get('model'), 'agent': v.get('agent'), 'at': v.get('at'),
                 'runner': v.get('runner'), 'run': v.get('run'), 'summary': str(v.get('summary') or '')[:400],
                 'state': 'gated' if ok else 'refused', 'why': why, 'value': value_of(text, env) if ok else ''}
        if not ok and why == NO_DIFF and k in redo:
            ix[k]['tries'] = prev_tries + 1
        if ok and not ix[k]['value']:
            ix[k].update(state='refused', why='its test sets no numeric ON value for %s' % env)
        if ix[k]['state'] == 'gated':
            sh = shape(text, env)
            for j, s2 in seen.items():
                if near(sh, s2) >= NEAR:
                    ix[k].update(state='near-copy', why='%.0f %% the same added code as %s' % (100 * near(sh, s2), j))
                    break
            else:
                seen[k] = sh
    save(ix)
    print(status_line(ix))
    return 0


# ------------------------------------------------------------------------------------------------------------ stack

def git(*a, cwd=None, inp=None, timeout=300):
    r = subprocess.run(['git'] + list(a), cwd=cwd or WT, input=inp, capture_output=True, text=True, encoding='utf-8',
                       errors='replace', timeout=timeout, **NOWIN)
    return r.returncode, (r.stdout or '') + (r.stderr or '')


def worktree():
    """WT made once, then put back on BASE_REF: tracked edits discarded, the untracked files the last candidate added
    (its tests, under engines/) removed by name. WT is this tool's own scratch tree; nothing else writes there."""
    if not os.path.isdir(os.path.join(WT, '.git')) and not os.path.isfile(os.path.join(WT, '.git')):
        rc, o = git('worktree', 'add', '-B', BRANCH, WT, BASE_REF, cwd=ROOT)
        if rc:
            raise SystemExit('invent_screen: worktree add failed: %s' % o[-300:])
    rc, o = git('switch', '-q', '--discard-changes', '-C', BRANCH, BASE_REF)
    if rc:
        raise SystemExit('invent_screen: switch failed: %s' % o[-300:])
    rc, o = git('clean', '-n', 'engines')
    for ln in o.splitlines():
        if ln.startswith('Would remove '):
            f = os.path.join(WT, ln[len('Would remove '):].strip())
            if os.path.isfile(f):
                os.remove(f)


def probe(env='B4L_NONE', val=''):
    r = subprocess.run([sys.executable, '-X', 'utf8', '-B', '-c', PROBE, env, val], cwd=WT, capture_output=True, text=True,
                       encoding='utf-8', errors='replace', timeout=600, **NOWIN)
    m = re.search(r'(?m)^PROBE (.+)$', r.stdout or '')
    if not m:
        return None, ((r.stderr or r.stdout or '')[-300:]).replace('\n', ' | ')
    return json.loads(m.group(1)), ''


def judge_probe(base, got):
    """'' when OFF equals the pure engine and ON changes the trades somewhere, else the state"""
    if any(got[k]['off'] != base[k]['off'] for k in base):
        return 'off-changes'
    if any(isinstance(got[k]['on'], str) for k in got):
        return 'on-error'
    if all(got[k]['on'] == got[k]['off'] for k in got):
        return 'inert'
    return ''


# ------------------------------------------------------------------------------------------------------------ solo / send

META = os.path.join(DIR, 'batch.json')


def stage2_send(arms, no_live):
    cmd = [sys.executable, '-X', 'utf8', '-B', 'studies/stage2_ab.py', 'send', '--arms', json.dumps(arms, separators=(',', ':'))]
    if no_live:
        cmd.append('--no-live')
    r = subprocess.run(cmd, cwd=WT, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=3600, **NOWIN)
    m = re.search(r'(?m)^(\{.*\})\s*$', r.stdout or '')
    if r.returncode or not m:
        return None, 'send failed (exit %d): %s' % (r.returncode, ((r.stderr or '') + (r.stdout or ''))[-400:])
    return json.loads(m.group(1)), ''


def solo(limit=None, do_send=True):
    """ONE ENGINE A KNOB (11-03): the knobs were all cut from the same engine and 33 of 37 edit the same few lines of
    run_backtest, so they do not stack (a union merge duplicated whole blocks: a 22,000-line engine). A study run ships the
    working tree's engine, so each candidate gets its own: the pure engine plus its diff alone, the probe (OFF byte-identical,
    ON acts), then its own stage2_ab run with one arm and no LIVE. One LIVE run from the pure engine serves them all."""
    ix = load()
    try:
        meta = json.load(open(META, encoding='utf-8'))
    except (OSError, ValueError):
        meta = {}
    worktree()
    base, err = probe()
    if base is None:
        raise SystemExit('invent_screen: the probe fails on the pure engine: %s' % err)
    sha = git('rev-parse', 'HEAD')[1].strip()
    if do_send and (not meta.get('live') or meta.get('base_sha', sha) != sha):   # the base engine moved: its own LIVE
        runs, err = stage2_send({}, False)
        if not runs or not runs.get('LIVE'):
            raise SystemExit('invent_screen: the LIVE run was not sent: %s' % err)
        meta.update(live=runs['LIVE'], live_at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), base=BASE_REF, base_sha=sha)
        json.dump(meta, open(META, 'w', encoding='utf-8'), indent=1)
        print('invent_screen: LIVE sent (%s)' % runs['LIVE'], flush=True)
    todo = [k for k in sorted(ix) if ix[k]['state'] == 'gated' or (do_send and ix[k]['state'] == 'probed')][:limit]
    print('invent_screen: %d candidates, one engine each' % len(todo), flush=True)
    for k in todo:
        e = ix[k]
        worktree()
        text = clean(open(os.path.join(DIR, k + '.diff'), encoding='utf-8').read())
        rc, o = git('apply', '--whitespace=nowarn', '-', inp=text)
        if rc:
            e.update(state='conflict', why=o.strip().split('\n')[0][:200])
            continue
        got, err = probe(e['env'], e['value'])
        verdict = 'on-error' if got is None else judge_probe(base, got)
        e.update(probe=got, why=err[:200] if got is None else '')
        if verdict == 'inert':
            # the value picked may be the knob's neutral one (1 for a multiplier): try the test's other values
            for v in values_of(text, e['env'])[1:6]:
                g2, _err = probe(e['env'], v)
                if g2 is not None and not judge_probe(base, g2):
                    got, verdict = g2, ''
                    e.update(value=v, probe=g2)
                    break
        if verdict:
            e['state'] = verdict
            save(ix)
            print('  %s %s=%s: %s' % (k, e['env'], e['value'], verdict), flush=True)
            continue
        e['state'] = 'probed'
        if do_send:
            runs, err = stage2_send({k: {e['env']: e['value']}}, True)
            if runs and runs.get(k):
                e.update(state='sent', run_ref=runs[k], live_ref=meta['live'], sent_at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
            else:
                e['why'] = err[:300]
        save(ix)
        print('  %s %s=%s: %s' % (k, e['env'], e['value'], e['state']), flush=True)
    worktree()
    save(ix)
    print(status_line(ix))
    return 0


def read():
    """judge every sent candidate whose run has finished (rows fetched), against the LIVE run; a run still going (no rows)
    waits. stage2_ab.compare decides 'beats'; the PBO (CSCV) over every judged candidate decides whether a win is portable."""
    ix = load()
    sent = {k: e for k, e in ix.items() if e['state'] == 'sent'}
    judged = {k: e for k, e in ix.items() if e.get('rows_n') and e['state'] in ('beats', 'beats?', 'no gain')}
    if not sent:
        print('invent_screen: nothing sent')
        return 0
    sys.path[:0] = [os.path.join(WT, 'studies'), os.path.join(WT, 'tools')]
    import stage2_ab as S2
    S2.ROOT = WT
    import glob
    for e in list(sent.values()) + list(judged.values()) + [{'run_ref': x} for x in {e['live_ref'] for e in sent.values()}]:
        rid = S2.run_ref(e['run_ref'])[1]                  # a run already on disk is read from there (study-fetch has no cache)
        if glob.glob(os.path.join(WT, 'studies', 'out', 'fleet', str(rid), '**', 'multistart_*.json'), recursive=True):
            S2._FETCHED.add(rid)
    n = 0
    for live_ref in sorted({e['live_ref'] for e in sent.values()}):
        live = S2.rows_of(live_ref, 'LIVE')
        if not live:
            print('invent_screen: the LIVE run %s has no rows yet' % live_ref)
            continue
        rows = {}
        for k, e in list(sent.items()) + list(judged.items()):
            if e.get('live_ref') == live_ref:
                r = S2.rows_of(e['run_ref'], k)
                if r:
                    rows[k] = r
        p = pbo(score_matrix(live, rows)) if len(rows) >= 2 else None
        for k, r in rows.items():
            v = S2.compare(live, r)
            st = ('beats' if (p is None or p < 0.5) else 'beats?') if v.get('beats') else 'no gain'
            x = suspect(v)
            ix[k].update(state='suspect' if (st != 'no gain' and x) else st, why=x if st != 'no gain' else '', result=v,
                         batch_pbo=p, rows_n=len(r))
            n += k in sent
        print('invent_screen: LIVE %s: PBO over %d judged: %s (0 = the best is real, 0.5 = luck)' % (live_ref, len(rows), p))
    save(ix)
    print('invent_screen: %d runs judged now, %d still running' % (n, len(sent) - n))
    print(status_line(ix))
    return 0


SUSPECT_X = 3.0


def suspect(v):
    """'' or why a win cannot be taken as it reads: 11-03, two ladder knobs read 981 -> 750,617 and 323,586 median (x765,
    x330) over 21 accounts: the n-th add sized r^n, a martingale. The engine run shows no death, but a size that grows
    geometrically is a ruin bet the A/B does not price (margin, liquidation, the exchange's position limit), so a gain of
    more than SUSPECT_X times the live median goes to a person, never to a port card."""
    med = ((v or {}).get('all') or {}).get('median') or [0, 0]
    if med[0] and med[1] / med[0] > SUSPECT_X:
        return 'median x%.0f over the live rules: a gain this size is a sizing or accounting effect until a person checks it' % (med[1] / med[0])
    return ''


def pbo(M, blocks=8):
    """the probability of backtest overfitting by CSCV (Bailey, Borwein, Lopez de Prado, Zhu, J. Comp. Finance 2017).
    M: {arm: [score per start, in start order]} (the log of the arm's final over LIVE's on the same start). The starts are cut
    into `blocks` contiguous blocks; for every half of the blocks as in-sample, the arm best in-sample is ranked out of
    sample; PBO = the share of halves where that arm is in the bottom half out of sample. ~0 = the batch's best is real,
    0.5 = picking the best is luck. None with under 2 arms or too few starts."""
    import itertools
    import math
    arms = sorted(a for a in M if M[a])
    n = min(len(M[a]) for a in arms) if arms else 0
    if len(arms) < 2 or n < blocks:
        return None
    cut = [list(range(i * n // blocks, (i + 1) * n // blocks)) for i in range(blocks)]
    mean = lambda a, idx: sum(M[a][i] for i in idx) / float(len(idx))   # noqa: E731
    bad = tot = 0
    for ins in itertools.combinations(range(blocks), blocks // 2):
        i_idx = [i for b in ins for i in cut[b]]
        o_idx = [i for b in range(blocks) if b not in ins for i in cut[b]]
        best = max(arms, key=lambda a: mean(a, i_idx))
        oos = sorted(arms, key=lambda a: mean(a, o_idx))
        w = (oos.index(best) + 1) / float(len(arms) + 1)         # relative rank out of sample, in (0, 1)
        bad += math.log(w / (1 - w)) <= 0
        tot += 1
    return round(bad / float(tot), 3)


def score_matrix(live_rows, arm_rows):
    """{arm: [log(final / LIVE final) per common start]} from stage2_ab's multistart rows"""
    import math
    lv = {r['start']: float(r.get('final') or 0) for r in live_rows if r.get('final')}
    out = {}
    for a, rows in arm_rows.items():
        by = {r['start']: float(r.get('final') or 0) for r in rows if r.get('final')}
        out[a] = [(s, math.log(max(by[s], 1e-9) / max(lv[s], 1e-9))) for s in sorted(set(by) & set(lv))]
    common = sorted(set.intersection(*[set(s for s, _ in v) for v in out.values()])) if out else []
    return {a: [x for s, x in v if s in common] for a, v in out.items()}


def status_line(ix):
    c = collections.Counter(e['state'] for e in ix.values())
    return 'invent_screen: %d candidates: %s' % (len(ix), ', '.join('%s %d' % kv for kv in sorted(c.items(), key=lambda kv: -kv[1])))


def status():
    ix = load()
    print(status_line(ix))
    why = collections.Counter(e['why'].split(':')[0][:70] for e in ix.values() if e['state'] == 'refused')
    for w, n in why.most_common(6):
        print('  refused %3d  %s' % (n, w))
    for k, e in sorted(ix.items()):
        if e['state'] == 'beats':
            print('  BEATS %s %s=%s (%s)' % (k, e['env'], e['value'], e.get('model')))
    return 0


# ------------------------------------------------------------------------------------------------------------ selftest

def selftest():
    ok = 0
    eng = ('diff --git a/%s b/%s\n--- a/%s\n+++ b/%s\n@@ -1 +1,2 @@\n x = 1\n+y = 2  # __B4L_NEW_FLIP_3__\n' % ((ENGINE,) * 4))
    tst = ('diff --git a/engines/test_new_flip_3.py b/engines/test_new_flip_3.py\nnew file mode 100644\n--- /dev/null\n'
           '+++ b/engines/test_new_flip_3.py\n@@ -0,0 +1,3 @@\n+monkeypatch.setenv("B4L_NEW_FLIP_3", "0.5")\n'
           '+monkeypatch.setenv(\'B4L_NEW_FLIP_3\', \'0.5\')\n+monkeypatch.setenv("B4L_NEW_FLIP_3", "abc")\n')
    helper = ('diff --git a/engines/_flip_3_patch.py b/engines/_flip_3_patch.py\nnew file mode 100644\n--- /dev/null\n'
              '+++ b/engines/_flip_3_patch.py\n@@ -0,0 +1 @@\n+import x  # __B4L_NEW_FLIP_3__\n')
    assert env_of('invent flip: a NEW flip mechanism for the ladder (B4L_NEW_FLIP_3), designed and built by you') == 'B4L_NEW_FLIP_3'; ok += 1
    assert gate(eng + tst, 'B4L_NEW_FLIP_3') == (True, ''); ok += 1
    assert not gate(helper + tst, 'B4L_NEW_FLIP_3')[0] and 'not edited' in gate(helper + tst, 'B4L_NEW_FLIP_3')[1]; ok += 1   # PJ3082
    assert gate(eng + helper + tst, 'B4L_NEW_FLIP_3')[0] and '_flip_3_patch' not in clean(eng + helper + tst); ok += 1   # scratch dropped
    assert 'uses' in gate(eng + helper + tst + '+import _flip_3_patch\n', 'B4L_NEW_FLIP_3')[1]; ok += 1
    assert 'no added engine line' in gate(eng.replace('__B4L_NEW_FLIP_3__', 'x') + tst, 'B4L_NEW_FLIP_3')[1]; ok += 1
    assert 'no test' in gate(eng, 'B4L_NEW_FLIP_3')[1]; ok += 1
    assert value_of(eng + tst, 'B4L_NEW_FLIP_3') == '0.5' and value_of(eng, 'B4L_NEW_FLIP_3') == ''; ok += 1
    base = {'0': {'off': [1.0, 3, 'a'], 'on': None}}
    assert judge_probe(base, {'0': {'off': [1.0, 3, 'a'], 'on': [1.1, 4, 'b']}}) == ''; ok += 1
    assert judge_probe(base, {'0': {'off': [1.0, 4, 'c'], 'on': [1.1, 4, 'b']}}) == 'off-changes'; ok += 1
    assert judge_probe(base, {'0': {'off': [1.0, 3, 'a'], 'on': [1.0, 3, 'a']}}) == 'inert'; ok += 1
    assert judge_probe(base, {'0': {'off': [1.0, 3, 'a'], 'on': 'error: ValueError: x'}}) == 'on-error'; ok += 1
    other = eng.replace('B4L_NEW_FLIP_3', 'B4L_NEW_FLIP_9')
    assert near(shape(eng, 'B4L_NEW_FLIP_3'), shape(other, 'B4L_NEW_FLIP_9')) == 1.0; ok += 1      # the same idea, another name
    diff2 = eng.replace('y = 2', 'z = book_size * atr_window / spread')
    assert near(shape(eng, 'B4L_NEW_FLIP_3'), shape(diff2, 'B4L_NEW_FLIP_3')) < NEAR; ok += 1
    import random
    rnd = random.Random(3)
    noise = {'a%d' % i: [rnd.gauss(0, 1) for _ in range(32)] for i in range(12)}
    real = dict(noise, star=[1.5 + rnd.gauss(0, 0.3) for _ in range(32)])
    p_noise, p_real = pbo(noise), pbo(real)
    assert p_real is not None and p_real < 0.1 and p_noise > 0.25, (p_noise, p_real); ok += 1
    assert pbo({'a': [1, 2]}) is None; ok += 1
    m = score_matrix([{'start': 's1', 'final': 100}, {'start': 's2', 'final': 100}],
                     {'x': [{'start': 's1', 'final': 110}, {'start': 's2', 'final': 90}], 'y': [{'start': 's2', 'final': 100}]})
    assert m['y'] == [0.0] and len(m['x']) == 1; ok += 1
    k35 = eng.replace('y = 2  # __B4L_NEW_FLIP_3__', '_nf3_k = 1  # __B4L_NEW_FLIP_3__')
    k40 = eng.replace('B4L_NEW_FLIP_3', 'B4L_NEW_FLIP_4').replace('y = 2  # __B4L_NEW_FLIP_4__', '_nf4_k = 1  # __B4L_NEW_FLIP_4__\n+_nf3_k = 1  # __B4L_NEW_FLIP_3__\n+_nf3_on = _nf3_k > 0')
    assert near(shape(k35, 'B4L_NEW_FLIP_3'), shape(k40, 'B4L_NEW_FLIP_4')) == 1.0; ok += 1      # the other knob's lines are left out
    assert 'x765' in suspect({'all': {'median': [981.0, 750617.65]}}) and suspect({'all': {'median': [981.0, 1046.9]}}) == ''; ok += 1
    print('INVENT_SCREEN SELFTEST: %d of 19' % ok)
    return 0


def busy():
    """another invent_screen solo or cycle already holds the worktree"""
    try:
        import psutil
    except ImportError:
        return False
    me = os.getpid()
    for pr in psutil.process_iter(['pid', 'cmdline']):
        try:
            c = ' '.join(pr.info['cmdline'] or [])
        except Exception:                                   # noqa: BLE001
            continue
        if pr.info['pid'] != me and 'invent_screen.py' in c and (' solo' in c or ' cycle' in c or ' read' in c) and pr.info['pid'] != os.getppid():
            return True
    return False


def cycle():
    """the screen end to end (the orchestrator runs it as a background job, at most hourly): new PASS rows, the gate, one
    engine a knob sent, finished runs judged, a port card for each winner"""
    if busy():
        print('invent_screen: another screen is running')
        return 0
    collect()
    regate()
    solo()
    read()
    r = subprocess.run([sys.executable, '-X', 'utf8', '-B', os.path.join(ROOT, 'tools', 'engine_cards.py'), 'ports'], cwd=ROOT,
                       capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=600, **NOWIN)
    print(((r.stdout or '') + (r.stderr or '')).strip()[-400:])
    return 0


def main(argv):
    if not argv or argv[0] == '--selftest':
        return selftest()
    verb = argv[0]
    if verb == 'collect':
        return collect()
    if verb == 'solo':
        lim = int(argv[argv.index('--max') + 1]) if '--max' in argv else None
        return solo(lim, '--no-send' not in argv)
    if verb == 'regate':
        return regate()
    if verb == 'read':
        return read()
    if verb == 'cycle':
        return cycle()
    if verb == 'status':
        return status()
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
