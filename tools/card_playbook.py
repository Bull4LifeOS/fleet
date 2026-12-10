#!/usr/bin/env python3
"""card_playbook.py - CARD-PLAYBOOK (RSI round 1, B5; engine 11-18): the free fleet's card faults become rules the next
cards carry, with a count, so the card generator learns from its own refusals (ACE's evolving playbook; the leader's SI
rule 2: an append-only list with counters, never a summary that rewrites it).

Measured 11-18: tools/text_layer_land.py had sent 452 rows back ('TEXT-LAYER refused: <reason>') and kept only a count per
row; each lesson (a whole-array percentile, a last bar left NaN, an import outside numpy/pandas/math...) was written into
loop_v2.layer_card BY HAND once. Here every refusal is recorded against a rule, and layer_card appends the rules that
send answers back most often.

    python tools/card_playbook.py --top 8      the rules, most frequent first
    python tools/card_playbook.py --selftest

State: compute/fleet_kit/rooms/research/CARD_PLAYBOOK.json {rule key: {rule, count, last, example}} (B4L_CARD_PLAYBOOK).
"""
import json
import os
import re
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.environ.get('B4L_CARD_PLAYBOOK') or os.path.join(ROOT, 'compute', 'fleet_kit', 'rooms', 'research', 'CARD_PLAYBOOK.json')
DEFAULT_PATH = PATH

# (key, pattern on the refusal text, the rule a card carries) - first match wins; the order is most specific first
# The patterns are written against the lander's own refusal strings (tools/text_layer_land.py extract_block, static_gate,
# the run-gate child and run_gate); measured on 120 [TEXT] todo rows 11-18 06:0xZ: 90 refusals, 69 'the answer has no
# ```python block', 4 'only N% finite values', 4 'timed out', 3 'NOT CAUSAL', 3 'assignment destination is read-only',
# 7 other raises. Gate-side faults (no candles file, the gate could not start or gave no verdict, an unreadable
# artifact) are the lander's own and never become a rule for the answer.
RULES = (
    # NAME-THE-OTHER (forge's round-51 grill, engine 11-24 05:0xZ, measured on CARD_PLAYBOOK_REFUSALS.jsonl): 8,144 of the
    # 11,193 logged refusals had no rule ('other', 62 % of all), so no card could teach from them; 7,253 of those (89 %)
    # were NEAR_COPY - a layer whose values rank like a landed one (rho 1.000 on xrp 3m: Bollinger width, Wilder RSI, bar
    # range, WaveTrend again under a new name) - and 893 the static gate's file-shape refusals (587 'a value at the top
    # must be a plain constant', 134 '.apply(...) may be handed ...', class / nonlocal / 'open'). Both are rules now.
    ('near-copy', r'NEAR_COPY|a near-copy of',
     'Read something no landed layer reads: a layer whose values rank like an existing one (Bollinger width, Wilder RSI, '
     'bar range, WaveTrend, a close z-score under a new name) is refused as a copy. Take another input (volume, the '
     'high-low path, the time between events) or another statistic of it, not a re-scaled classic.'),
    ('static-shape', r'value at the top must be a plain constant|\.apply\(\.\.\.\) may be handed|is not for a layer|'
                     r'only imports, functions and plain constants',
     'The file holds only imports, def functions and plain constants (numbers, texts, lists of them): no class, no '
     'nonlocal, no value computed at the top, no open(); .apply() takes a lambda or a function of this file.'),
    ('cut-off', r'never closed|was cut off',
     'Write the code block FIRST and keep it short: answers are cut off before the closing ``` - no plan or prose before '
     'the code, no long comments, no unused helpers.'),
    ('no-code', r'no ```python block|no python block|tool.call|HOLLOW',
     'Put the WHOLE layer file inside ONE ```python ... ``` block, with def values(df, ctx=None), NAME = and MEASURE = '
     'in it; no tool calls, no plan or prose instead of the code.'),
    ('look-ahead', r'NOT CAUSAL|prefix values moved|causality probe|look(s|ed)? ahead|\bVOID\b',
     'Every output at bar t uses only bars <= t: no centred windows, no shift(-k), no statistic over the whole series.'),
    ('whole-array', r'percentile|quantile|whole (array|series)',
     'Percentiles, ranks, means and z-scores over a trailing or expanding window only, never over the whole series.'),
    ('finite', r'% finite values|left NaN|last bar',
     'At least half the bars, and the LAST bar, get a finite value: NaN only in the warm-up; guard every division '
     '(np.where(den != 0, num / den, 0.0)).'),
    ('read-only', r'read-only',
     'Copy before writing into an array: x = np.array(df["close"], dtype=float) (df.values and .to_numpy() can be '
     'read-only).'),
    ('too-slow', r'timed out|took \d+ s|too slow',
     'Finish in 120 s on 8,000 bars: no model fit or nested loop per bar; a rolling window or an O(1) recursion per bar.'),
    ('imports', r'import \S+ is not numpy|import is not numpy|is not defined',
     'Import only numpy as np, pandas as pd and math, at the top of the file; write any other formula yourself.'),
    ('forbidden-call', r'calls .*refused|reaches dunder',
     'No file, network, exec/eval/compile, getattr or __dunder__ use: values() only computes.'),
    ('contract', r'NAME/MEASURE missing|values length|never returned|short run length',
     'Keep the contract: def values(df, ctx=None) returns one float per bar of df (same length), as a numpy array.'),
    # RAISED-FIX (engine_helper2 11-19, 422 'ran and raised' refusals of the last 24 h, grouped by message): these four sit
    # BEFORE the generic 'raised' rule; 'read-only' above stays (the lander now copies to_numpy() itself, np.asarray/.values
    # still reach it).
    ('no-return', r'no return statement|tuple index out of range',
     'values() must END with return out (a numpy array of len(df) floats): finish the loop, keep the code short so it is not '
     'cut off, and make the return the last line of the function.'),
    ('shape', r'could not be broadcast|could not broadcast|not aligned|out of bounds|all the input array dim',
     'Every slice or rolling window changes a length: start from out = np.full(len(df), np.nan), fill out[w:] only from '
     'arrays of exactly len(df) - w values, and stop every index loop at len(df) - 1.'),
    ('text-col', r'could not convert string|StringDtype|cannot interpret',
     'df also holds a text column ts: never call to_numpy or astype on df itself; read only df["open"], df["high"], '
     'df["low"], df["close"], df["volume"].'),
    ('no-api', r'has no attribute|math domain error',
     'Use only functions numpy and pandas really have (np.math, np.erf and np.linalg.toeplitz do not exist): math.factorial '
     'and math.erf work on one number, and np.log / np.sqrt need np.where(x > 0, x, np.nan) first.'),
    ('raised', r'ran and raised',
     'values() must run without an error on 8,000 bars of open/high/low/close/volume: check shapes, windows and dtypes '
     '(float arrays, the same length) before you answer.'),
    ('unparsable', r'not valid python',
     'The file must parse as Python 3: check brackets, quotes and indentation.'),
)


# RULES-COMPETE (RSI v3 round 3, engine 11-18 21:1xZ): Promptbreeder (arXiv 2309.16797) keeps several wordings of a prompt and
# lets the ones that work survive. Each rule key may hold alternate wordings (ALTS, written by hand in plain words; wording 0
# is the RULES text). A card shows ONE wording per rule, chosen by Thompson sampling on that wording's own held / broken
# counts (Beta(1 + held, 1 + broken)); a wording whose hold rate is clearly worse than the best one's (its Wilson upper
# bound under the best's lower bound, both on at least COMPETE_MIN shows) is retired and never shown again.
ALTS = {
    'near-copy': ('Your layer must not be a classic under a new name: if its values rise and fall with a landed layer '
                  '(RSI, Bollinger width, bar range, a z-score of close), it is refused. Measure a different thing, for '
                  'example how volume, the high-low range or the gaps between events behave.',),
    'static-shape': ('Outside the functions write only imports and plain numbers or texts: compute nothing at the top '
                     'of the file, define no class, use no nonlocal and no open(), and give .apply() only a lambda or '
                     'one of your own functions.',),
    'cut-off':('Answer with the code block and nothing else: it must close with FENCE - keep the file short, with no '
                'prose before it and no long comments.',),
    'no-code': ('Your whole answer is ONE FENCEpython ... FENCE block holding the finished layer file (def values(df, '
                'ctx=None), NAME =, MEASURE =). Do not call tools and do not describe the method instead of coding it.',
                'Reply with the code only: a single FENCEpython fence, then def values(df, ctx=None) and the NAME and '
                'MEASURE lines inside it, then the closing fence.'),
    'look-ahead': ('Bar t may read bars 0..t and nothing later: no shift(-k), no centred window, no value computed once '
                   'over the full series and reused.',
                   'Test it in your head: cutting off the last 300 bars must not change any earlier output. Use trailing '
                   'windows and recursions only.'),
    'whole-array': ('Compute every percentile, rank, mean and z-score on the bars up to t (a rolling or expanding window), '
                    'never on the full array.',),
    'finite': ('Give the last bar and at least half of all bars a real number; leave NaN to the warm-up bars only, and '
               'protect each division with np.where(den != 0, num / den, 0.0).',),
    'read-only': ('Start from a writable copy: x = np.array(df["close"], dtype=float); df.values and .to_numpy() may be '
                  'read-only.',),
    'too-slow': ('values() must finish in under 2 CPU seconds on 8,000 bars (each second costs about 380 in the 5-coin '
                 'screen). A loop over the bars is fine only when its body is O(1): no loop inside it, and no eigh, svd, '
                 'solve, lstsq, polyfit, fit, sort, percentile or quantile per bar. Use pandas rolling, numpy cumsum '
                 'differences or a recursion that updates one number a bar.',),
    'imports': ('Only three imports are allowed, at the top: numpy as np, pandas as pd, math. Write any other formula by '
                'hand.',),
    'forbidden-call': ('values() is pure arithmetic: no files, network, exec/eval/compile, getattr or __dunder__ names.',),
    'contract': ('values(df, ctx=None) must return a numpy array with exactly len(df) floats, and NAME and MEASURE must '
                 'be defined in the file.',),
    'raised': ('Before answering, run the code in your head on 8,000 bars of open/high/low/close/volume: array shapes, '
               'window sizes and float dtypes must work without an error.',),
    'no-return': ('Close values() with return out, where out is a numpy array holding one float per bar; a function that '
                  'falls off its end returns None and is refused. Short code is not cut off.',),
    'shape': ('Before you combine two arrays, make their lengths equal: pad the front with np.nan up to len(df) '
              '(np.concatenate([np.full(w, np.nan), part])) and never index past len(df) - 1.',),
    'text-col': ('The frame has a text column ts: pick df["close"] and the other four price columns by name and convert '
                 'only those; df.to_numpy() or df.astype(float) fails on ts.',),
    'no-api': ('Call only real numpy/pandas/math functions: for a factorial use math.factorial, for a Toeplitz matrix '
               'index r[np.abs(i - j)], for log or sqrt of a maybe-negative value mask it first.',),
    'unparsable': ('Check that the file is valid Python 3: matching brackets and quotes, consistent indentation.',),
}
ALTS = {k: tuple(t.replace('FENCE', '`' * 3) for t in v) for k, v in ALTS.items()}
COMPETE_MIN, WILSON_Z = 20, 1.96


def wordings(key):
    """every wording of rule `key`: [RULES text, *alternates]; [] for an unknown key"""
    base = next((r for k, _p, r in RULES if k == key or (k != k and key != key)), None)
    return [] if base is None else [base] + list(ALTS.get(key, ()))


def _wilson(held, n):
    """(lower, upper) 95 % Wilson bounds of a hold rate held / n"""
    if n <= 0:
        return 0.0, 1.0
    p = held / n
    if p < 0.0:
        p = 0.0
    elif p > 1.0:
        p = 1.0
    z2 = WILSON_Z ** 2
    c = p + z2 / (2 * n)
    m = WILSON_Z * ((p * (1 - p) / n + z2 / (4 * n * n)) ** 0.5)
    d = 1 + z2 / n
    lo = (c - m) / d
    hi = (c + m) / d
    return max(0.0, min(1.0, lo)), max(0.0, min(1.0, hi))


def _count(v):
    """held / broken / shown / count as a non-negative int: NaN, inf and anything that
    cannot be converted read as 0 (a negative count is treated as missing)."""
    try:
        return max(0, int(v))
    except (TypeError, ValueError, OverflowError):
        return 0


def _bump(e, wid, field):
    st = e.setdefault('w', {}).setdefault(str(wid), {})
    st[field] = int(st.get(field) or 0) + 1


def retire_worse(e):
    """retire each live wording clearly worse than the best live one (Wilson upper bound of its hold rate under the best
    one's lower bound, both on >= COMPETE_MIN shows); the best never retires. -> the ids retired now"""
    ws, gone = e.get('w') or {}, set(map(str, e.get('retired') or []))
    c = {}
    for wid, st in ws.items():
        n = _count(st.get('held')) + _count(st.get('broken'))
        if wid not in gone and int(st.get('shown') or 0) >= COMPETE_MIN and n:
            c[wid] = (_count(st.get('held')), n)
    if len(c) < 2:
        return []
    best = max(c, key=lambda w: (c[w][0] / c[w][1], c[w][1], w))
    floor = _wilson(*c[best])[0]
    now = [w for w, hn in c.items() if w != best and _wilson(*hn)[1] < floor]
    if now:
        e['retired'] = sorted(gone | set(now), key=int)
    return now


def pick_wording(key, e, rng):
    """the wording id a new card shows for `key`: Thompson sampling over the live wordings' held / broken counts"""
    gone = set(map(str, e.get('retired') or []))
    live = [i for i in range(len(wordings(key))) if str(i) not in gone] or [0]
    ws = e.get('w') or {}

    def draw(i):
        st = ws.get(str(i)) or {}
        return rng.betavariate(1 + _count(st.get('held')), 1 + _count(st.get('broken')))
    return max(live, key=draw)


def _split(s):
    """'key#2' -> ('key', 2); an old key-only entry is wording 0"""
    k, _h, w = str(s).partition('#')
    return k, int(w) if w.isdigit() else 0


def classify(why):
    """the rule key a refusal text matches, or '' (counted as 'other', never put on a card)"""
    t = str(why or '')
    for key, pat, _rule in RULES:
        if re.search(pat, t, re.I):
            return key
    return ''


def _load(path=None):
    try:
        with open(PATH if path is None else path, encoding='utf-8') as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def refusal_path(path=None):
    """where the refusal LINES go: beside the playbook it counts into (CARD_PLAYBOOK.json -> CARD_PLAYBOOK_REFUSALS.jsonl),
    or B4L_CARD_REFUSALS. TOO-SLOW-SOURCE (forge, row t_261120121048dd6ad8, 11-20): the playbook keeps a rule's COUNT, its
    one example and its last stamp - the layer id was lost, so 1048 too-slow refusals could be counted and not worked. The
    line is the pointer the count never was."""
    env = os.environ.get('B4L_CARD_REFUSALS')
    if env:
        return env
    p = path or PATH
    return os.path.splitext(p)[0] + '_REFUSALS.jsonl'


def refusals(path=None, key='', newest=None):
    """the refusal LINES beside the playbook, oldest first: [{stamp, rule, card, why}]. key='' answers every rule; `newest`
    keeps only the newest N. A missing or unreadable log answers [] - a reader never raises, and a line that will not parse
    is skipped line by line (one bad write must not hide the rest)."""
    try:
        with open(refusal_path(path), encoding='utf-8') as f:
            raw = f.read().splitlines()
    except (OSError, ValueError):
        return []
    out = []
    for line in raw:
        line = line.strip()
        if not line:
            continue
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if isinstance(e, dict) and str(e.get('rule') or ''):
            if key is None or key == '' or str(e.get('rule')) == str(key):
                out.append(e)
    out.sort(key=lambda e: str(e.get('stamp') or ''))
    if newest is not None:                             # AUDIT-FIX: newest=0 keeps none (it read as 'no limit' and returned all)
        n = max(0, int(newest))
        out = out[-n:] if n else []
    return out


def _write_refusal(path, key, cid, why, stamp, rid=''):
    """one JSON line per refusal, beside the playbook. Never fatal: the lander's refusal path must not be stopped by its own
    log, so every failure here is silent (the playbook write above already succeeded)."""
    try:
        # REFUSAL-ROW-ID (forge, row t_261122200633fc0b26): 'card' is the LAYER id (LZ####); 'row' is the board row
        # (t_...). Without it a refusal cannot be joined to the card that was refused - and in PHONE-JUDGE two cards sit
        # on ONE layer, so the ledger could not even say which phone's answer was refused.
        line = json.dumps({'stamp': stamp, 'rule': key, 'card': str(cid if cid is not None else ''),
                           'row': str(rid if rid is not None else ''),
                           'why': str(why or '')[:400]},
                          sort_keys=True)
        p = refusal_path(path)
        os.makedirs(os.path.dirname(p) or '.', exist_ok=True)
        with open(p, 'a', encoding='utf-8', newline='\n') as f:
            f.write(line + '\n')
    except Exception:                                  # noqa: BLE001 - the log never stops a refusal
        pass


def record(why, path=None, now=None, cid='', rid=''):
    """count one refusal against its rule; returns the key ('other' when no rule matches). CARD-COUNTERS: when the card
    `cid` had SHOWN that rule, the rule is also counted 'broken' (shown and still violated). Never raises."""
    try:
        p = path or PATH
        d = _load(p)
        key = classify(why) or 'other'
        rule = next((r for k, _p, r in RULES if k == key), '')
        e = d.setdefault(key, {'rule': rule, 'count': 0})
        e['count'] = int(e.get('count') or 0) + 1
        for k, wid in shown_ids(cid, p) if cid else ():
            if k == key:
                e['broken'] = int(e.get('broken') or 0) + 1
                _bump(e, wid, 'broken')
                retire_worse(e)
        e['last'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now if now is not None else time.time()))
        e['example'] = str(why)[:200]
        os.makedirs(os.path.dirname(p), exist_ok=True)
        tmp = p + '.tmp'
        with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(d, f, indent=1, sort_keys=True)
        os.replace(tmp, p)
        _write_refusal(p, key, cid, why, e['last'], rid=rid)
        return key
    except Exception:                                  # noqa: BLE001 - a playbook write never stops the lander
        return 'other'


# CARD-COUNTERS (RSI v3 round 2, engine 11-18 20:2xZ). ACE (arXiv 2510.04618) keeps helpful/harmful counters per bullet and
# prunes stale ones; ExpeL (2308.10144) drops an insight whose importance reaches 0; Promptbreeder (2309.16797) lets the
# prompts that work survive. Here each card records the rules it SHOWED (CARD_SHOWN.json beside the playbook), the lander
# counts a landed answer as 'held' for each of them and a refusal for a shown rule as 'broken'. A rule shown on at least
# LEARNED_MIN cards and broken on under LEARNED_RATE of them is LEARNED: it leaves the card and frees its line for the next.
LEARNED_MIN, LEARNED_RATE, SHOWN_KEEP = 20, 0.02, 5000


def _shown_path(path=None):
    return os.path.join(os.path.dirname(path or PATH), 'CARD_SHOWN.json')


def _shown_raw(cid, path=None):
    try:
        with open(_shown_path(path), encoding='utf-8') as f:
            return list((json.load(f) or {}).get(str(cid)) or [])
    except (OSError, ValueError, AttributeError):
        return []


def shown_of(cid, path=None):
    """the rule keys card `cid` showed ([] when unknown)"""
    return [_split(s)[0] for s in _shown_raw(cid, path)]


def shown_ids(cid, path=None):
    """[(rule key, wording id)] card `cid` showed; an entry from before RULES-COMPETE is wording 0"""
    return [_split(s) for s in _shown_raw(cid, path)]


def _write(p, d):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = p + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(d, f, indent=1, sort_keys=True)
    os.replace(tmp, p)


def note_shown(cid, keys, path=None):
    """card `cid` carries rules `keys`: remembered for the lander, and each rule's 'shown' counted once per card"""
    try:
        sp = _shown_path(path)
        try:
            with open(sp, encoding='utf-8') as f:
                m = json.load(f) or {}
        except (OSError, ValueError):
            m = {}
        if str(cid) in m:
            return
        m[str(cid)] = list(keys)
        if len(m) > SHOWN_KEEP:
            for k in list(m)[:len(m) - SHOWN_KEEP]:
                m.pop(k, None)
        _write(sp, m)
        p = path or PATH
        d = _load(p)
        for s in keys:
            k, wid = _split(s)
            if k in d:
                d[k]['shown'] = int(d[k].get('shown') or 0) + 1
                _bump(d[k], wid, 'shown')
        _write(p, d)
    except Exception:                                  # noqa: BLE001 - counting never stops a card
        pass


def record_held(cid, path=None):
    """the answer to card `cid` landed: each rule it showed is counted 'held'. -> the keys counted"""
    try:
        ids = shown_ids(cid, path)
        if not ids:
            return []
        p = path or PATH
        d = _load(p)
        for k, wid in ids:
            if k in d:
                d[k]['held'] = int(d[k].get('held') or 0) + 1
                _bump(d[k], wid, 'held')
                retire_worse(d[k])
        _write(p, d)
        return [k for k, _w in ids]
    except Exception:                                  # noqa: BLE001
        return []


def learned(entry):
    """a rule the seats have learned: shown on LEARNED_MIN+ cards, broken on under LEARNED_RATE of them"""
    shown = int(entry.get('shown') or 0)
    return shown >= LEARNED_MIN and int(entry.get('broken') or 0) < LEARNED_RATE * shown


def top(n=6, path=None):
    """[(key, rule, count)] most frequent first; 'other' and LEARNED rules never listed"""
    d = _load(path)
    rows = [(k, v.get('rule') or '', _count(v.get('count'))) for k, v in d.items()
            if k != 'other' and v.get('rule') and not learned(v)]
    return sorted(rows, key=lambda r: (-r[2], r[0]))[:n]


def lessons_text(n=6, path=None, cid=''):
    """the block a card carries: '' when nothing has been recorded yet; with `cid` the rules shown are noted for the
    lander's held / broken counters (never from a test's run on the default playbook). RULES-COMPETE: each rule is shown in
    one of its live wordings, chosen by Thompson sampling; a card shown before (a retry) keeps its wordings."""
    rows = top(n, path)
    if not rows:
        return ''
    import hashlib
    import random
    d = _load(path)
    before = dict(shown_ids(cid, path)) if cid else {}
    ids, lines = [], ['LESSONS FROM EARLIER ANSWERS (the gate sent these back most; each count is real):']
    for k, rule, cnt in rows:
        w = before.get(k)
        if w is None:
            seed = int(hashlib.sha256(('%s|%s' % (cid, k)).encode('utf-8')).hexdigest(), 16) if cid else None
            w = pick_wording(k, d.get(k) or {}, random.Random(seed))
        ws = wordings(k)
        ids.append('%s#%d' % (k, w) if w else k)
        lines.append('  - %s (sent back %d times)' % (ws[w] if 0 <= w < len(ws) else rule, cnt))
    if cid and not ('pytest' in sys.modules and (path or PATH) == DEFAULT_PATH):
        note_shown(cid, ids, path)
    return '\n'.join(lines) + '\n'


# CARD-EXAMPLES (RSI v3, engine 11-18 07:3xZ): ExpeL's retrieval arm - the seat sees a worked example of a layer that
# PASSED the lander and screened CARRIES INFORMATION. ExpeL (arXiv 2308.10144, Table 3): ALFWorld 40.0 -> 55 with retrieved
# successes alone, 59.0 with insights too; learned material beat hand-written insights (HotpotQA 39.0 vs 32.0). Only a
# verified layer is shown (Voyager adds a skill only after verification). The example is INDENTED, never fenced: the
# lander takes the first ```python block of an answer, so a seat that quotes the card can never land the example.
EXAMPLE_MAX_CHARS = 2600
FLEET_DIR = os.path.join(ROOT, 'studies', 'layers', 'fleet')
SCREEN_DIR = os.path.join(ROOT, 'studies', 'out', 'layer_screens')
_EXAMPLES = None


def carried_examples(screen_dir=None, fleet_dir=None):
    """[(layer name, code)] of the layers whose screen read CARRIES INFORMATION, one short file each (the shortest of that
    name that parses and holds def values(), at most EXAMPLE_MAX_CHARS), sorted by name"""
    import ast
    sd, fd = screen_dir or SCREEN_DIR, fleet_dir or FLEET_DIR
    names = set()
    try:
        for f in os.listdir(sd):
            if not f.endswith('.json'):
                continue
            try:
                with open(os.path.join(sd, f), encoding='utf-8') as fh:
                    j = json.load(fh)
            except (OSError, ValueError):
                continue
            if str(j.get('verdict') or '').upper().startswith('CARRIES INFORMATION') and j.get('layer'):
                names.add(str(j['layer']))
        files = os.listdir(fd)
    except OSError:
        return []
    out = []
    for name in sorted(names):
        pat = re.compile(r'^%s_[0-9a-f]{6}\.py$' % re.escape(name))
        best = None
        for f in files:
            if not pat.match(f):
                continue
            try:
                with open(os.path.join(fd, f), encoding='utf-8') as fh:
                    code = fh.read()
                ast.parse(code)
            except (OSError, ValueError, SyntaxError):
                continue
            if 'def values(' in code and len(code) <= EXAMPLE_MAX_CHARS and (best is None or len(code) < len(best)):
                best = code
        if best:
            out.append((name, best))
    return out


def example_text(seed, examples=None):
    """the card's worked-example block, chosen by the card id so cards differ; '' when no verified example exists"""
    global _EXAMPLES
    if examples is None:
        if _EXAMPLES is None and 'pytest' in sys.modules:
            return ''                                      # a test's card never depends on the disk's screens
        if _EXAMPLES is None:
            _EXAMPLES = carried_examples()
        examples = _EXAMPLES
    if not examples:
        return ''
    import hashlib
    name, code = examples[int(hashlib.sha256(str(seed).encode('utf-8')).hexdigest(), 16) % len(examples)]
    body = '\n'.join('    ' + line for line in code.rstrip().splitlines())
    return ('A WORKED EXAMPLE (layer %s: it passed this gate and its screen read CARRIES INFORMATION). It shows the shape, '
            'the causal rolling windows and the contract. It is a DIFFERENT method: build the method below, give it your own '
            'NAME, never copy this one:\n%s\n' % (name, body))


def seed_from_rows(rows_json, path=None):
    """count every 'TEXT-LAYER refused: <reason>' in the given row texts (the board's notes before this file existed);
    refuses on a playbook that already holds counts, so history is counted once. -> refusals counted, or -1."""
    p = path or PATH
    if any(_count(v.get('count')) for v in _load(p).values() if isinstance(v, dict)):    # AUDIT-FIX: a NaN count reads 0, as in top()
        return -1
    n = 0
    for blob in rows_json:
        for m in re.findall(r'TEXT-LAYER refused: ([^"(\\]{0,200})', str(blob)):
            record('TEXT-LAYER refused: ' + m, p)
            n += 1
    return n


def selftest():
    import tempfile
    ok = []

    def t(name, cond):
        ok.append(bool(cond))
        print(('ok   ' if cond else 'FAIL ') + name)
    d = tempfile.mkdtemp()
    p = os.path.join(d, 'pb.json')
    t('a missing python block is the no-code rule', classify('TEXT-LAYER refused: the answer has no ```python block') == 'no-code')
    t('a moved prefix is look-ahead', classify('TEXT-LAYER refused: run gate: NOT CAUSAL: 7397 of 7500 prefix values '
                                               'moved without the last 300 bars (first at bar 12)') == 'look-ahead')
    t('a scipy import is the imports rule', classify('TEXT-LAYER refused: static gate: from scipy.spatial import is not '
                                                     'numpy/pandas/math') == 'imports')
    t('a read-only write is its own rule, not a bare raise', classify('TEXT-LAYER refused: run gate: ran and raised '
                                                                      'ValueError: assignment destination is read-only') == 'read-only')
    t('a gate-side fault is never the answer\'s rule', classify('TEXT-LAYER refused: run gate: the run gate produced no '
                                                               'verdict (killed or crashed hard)') == ''
      and classify('TEXT-LAYER refused: run gate: no candles file for the run gate (none found)') == '')
    t('an unknown text is other', classify('the moon is round') == '')
    t('NAME-THE-OTHER: a near-copy and the static gate\'s file-shape refusals have their own rules', classify(
        'TEXT-LAYER refused: reason=NEAR_COPY: a near-copy of rs913267_m3_b5a7bd (rho 1.000 on xrp 3m, the 20000 bars '
        'before 2026-11-22): its values rank like that landed layer\'s') == 'near-copy'
      and classify('TEXT-LAYER refused: reason=STATIC_GATE: static gate: the layer screen (studies/layer_screen.py) '
                   'refuses it: line 12: a value at the top must be a plain constant (a number, a text, a list of them)')
      == 'static-shape'
      and classify('TEXT-LAYER refused: static gate: the layer screen refuses it: line 3: ClassDef is not for a layer')
      == 'static-shape'
      and classify('TEXT-LAYER refused: static gate: from scipy.spatial import is not numpy') == 'imports')
    for w in ('np.percentile over the whole array', 'quantile of all bars', 'static gate: import scipy is not numpy/pandas/math'):
        record('TEXT-LAYER refused: ' + w, p, now=0)
    record('the moon is round', p, now=0)
    tp = top(5, p)
    t('the most frequent rule comes first and other is never listed', tp[0][0] == 'whole-array' and tp[0][2] == 2
      and all(k != 'other' for k, _r, _c in tp))
    txt = lessons_text(5, p)
    t('the lessons block names the rule and its real count', any(w in txt for w in wordings('whole-array')) and '(sent back 2 times)' in txt)
    t('an empty playbook gives no block', lessons_text(5, os.path.join(d, 'none.json')) == '')
    t('a write to an unwritable path never raises', record('x', os.path.join(d, 'pb.json', 'deeper', 'no.json')) in ('other', ''))
    p2 = os.path.join(d, 'seed.json')
    rows = ['{"note": "TEXT-LAYER refused: the answer has no ```python block (try 1 of 2)"}',
            '{"n": "TEXT-LAYER refused: the answer has no ```python block (try 2 of 2)", "m": "TEXT-LAYER refused: run '
            'gate: ran and raised ValueError: assignment destination is read-only"}']
    t('history seeds once: 3 refusals counted, a second seed refused', seed_from_rows(rows, p2) == 3
      and top(1, p2)[0][:1] == ('no-code',) and top(1, p2)[0][2] == 2 and seed_from_rows(rows, p2) == -1)
    t('every rule has 2+ wordings', all(len(wordings(k)) >= 2 for k, _p, _r in RULES))
    bad = {'w': {'0': {'shown': 40, 'held': 38, 'broken': 2}, '1': {'shown': 40, 'held': 20, 'broken': 20}}}
    t('a wording that breaks 10x more after 40 shows is retired, the better one stays',
      retire_worse(bad) == ['1'] and pick_wording('read-only', bad, __import__('random').Random(3)) == 0)
    print('CARD_PLAYBOOK SELFTEST: %d of %d' % (sum(ok), len(ok)))
    return 0 if all(ok) else 1


def seed_from_hub(hub=None, path=None):
    """BOARD-PAGES-SWEEP seam (atlas 11-18, row t_261118211514f8c956): every [TEXT] free row's blobs from the board,
    walking EVERY page of every status - the hub caps a page at 1,000 rows whatever the limit, and the old one-page
    'limit=4000' seed saw only the newest page and missed every old refusal (engine's todo_rows way, f03656c9).
    Returns [refusals seeded, rows seen]."""
    if hub is None:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import text_layer_land as _T
        hub = _T.hub_client()
    blobs = []
    for status in ('todo', 'done', 'claimed', 'void'):
        q = 'status=%s&limit=4000' % status
        base = q                            # the hub reads only the FIRST after=: rebuild from the base, never pile
        seen = set()
        while True:
            d = hub.call('/api/v2/tasks?' + q) or {}
            nxt = d.get('next') or ''
            for r in d.get('tasks') or []:
                if '[TEXT]' in str(r.get('title')) and str(r.get('lane')) == 'free':
                    blobs.append(json.dumps(hub.call('/api/v2/tasks/%s' % r['id']) or {}))
            if not d.get('more') or not nxt or nxt in seen:
                break
            seen.add(nxt)
            q = base + '&after=%s' % nxt
    return [seed_from_rows(blobs, path) if path else seed_from_rows(blobs), len(blobs)]


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(selftest())
    if '--seed-from-hub' in sys.argv:                  # once: the board's [TEXT] rows' notes from before this file
        n, rows = seed_from_hub()
        print('seeded %d refusals from %d rows' % (n, rows))
        sys.exit(0)
    n = int(sys.argv[sys.argv.index('--top') + 1]) if '--top' in sys.argv else 8
    for k, rule, cnt in top(n):
        print('%4d  %-14s %s' % (cnt, k, rule))
