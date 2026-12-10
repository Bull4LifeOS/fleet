#!/usr/bin/env python3
"""judge_audit_cards.py - JUDGE-AUDIT-CARDS: ONE phone card per function of the engine's JUDGE code, asking the four faults that break a judge.

Why (engine 12-03, row t_261203100339d02756): the fresh gate passed zero-edge finds about 40 % of the time for weeks because 24 accounts
share one market path and its bootstrap treated them as independent (ledger l_2612030941354bdb38); no review caught it, because review
cards only read NEW diffs. And the phone seats had no card open in 85 of 147 non-GREEN readings of 7 days. So every function of the
judges becomes a phone card with ONE fixed checklist, and a find goes through the existing REVIEW-REFUTE flow before it is noted.

    python -X utf8 -B tools/judge_audit_cards.py --apply [--dry] [--max N]    one pass: post new cards, then harvest the answers
    python -X utf8 -B tools/judge_audit_cards.py --selftest

DECIDED (engine_helper2 12-03): a SIBLING of review_diff_cards.py, built like codex_confirm_cards.py - it imports review_diff_cards'
state, judge, refute-body and refute-resolution helpers (never a second copy), keeps its own state file and its own card ids
(RS4nnnnn: RS5 flaw, RS6 review, RS7 codex, RS8 signal-rule, RS99/RS1 study cards), and review_diff_cards.main calls this pass after
its own, so the ONE job that already runs review_diff_cards --apply (every 900 s) carries it: no new job, no jobs.json edit.
THE SOURCE: each top-level function (ast; decorators included; methods and nested defs stay in their parent) of SOURCES, read from the
bare origin's master (git show, read only). The card renders the function as an all-ADDED diff (every line begins with +), which is the
shape review_diff_cards.judge, refute_body and resolve_refutes already read, so a QUOTE is judged word for word with no new judge.
A function over PART_MAX characters is cut at a line into parts; each part is a card. A card is keyed by file + function + part +
the function's source hash: an unchanged function is never carded twice, a changed one is carded again.
THE QUESTION is fixed (QUESTION below). A credited answer names a letter a-d; it goes to ONE refute card (a second seat), and only a
find the refute card does not refute (or never answers within REFUTE_WAIT_S) becomes ONE note on the standing row 'JUDGE-AUDIT finds'
(lane engine, assignee engine, created once): 'JUDGE-AUDIT: <file>:<function> (<letter>) <defect> QUOTE: <line>'.
HELD: studies/stage2_ab.py while GATE-FIX (t_26120309432852f62e) is open or unreadable (engine is rewriting its fresh test), and
stage2_ab.overlap_p always. A part whose text looks like a key, an account id or a fund figure (LEAK_RX) is never posted.

PHONE-FILL (engine 12-03, row t_2612031345525a339a): the 17 judge files gave ~30 min of phone time and the phones idled until
engine refilled them by hand (4 times on 12-03). `--fill N` keeps N phone cards open (counted as vitals counts them) from EVERY
tracked tools/*.py on master (no test_ files, none under MIN_FILE_LINES lines, functions of MIN_FUNC_LINES lines or more; SOURCES
keep their own rules), LOAD-BEARING FIRST: SOURCES, the files the enabled jobs of jobs.json run, and the tools those import. It
LEARNS every pass (engine's addendum after the admin 8:52 AM local, "self improve as they go"): a bucket is tier x file x question
template; the next cards come from the buckets by Thompson sampling on their wins (credited and not refuted; a new bucket starts
at its template's pooled yield), each live template keeps a FLOOR share, and a bucket or a template with no win in its last
RECENT_N judged cards is retired - a bucket is drawn last (never dropped), a template is replaced by a ONE-line variant of the
best one. A find that survives its refute card goes to ONE fix row per file (AUDIT-FIX, lane free), deduped against the finds
already noted on the standing row. Each pass logs its 24 h numbers and the yields, and writes STATUS (vitals' phone meter shows
the last hour).

    python -X utf8 -B tools/judge_audit_cards.py --apply --fill 30 [--max N]   the phone_fill job: post up to 30 - open cards
    python -X utf8 -B tools/judge_audit_cards.py --fill 30                      dry: the count, the first keys, the tier sizes
"""
import ast
import hashlib
import itertools
import json
import math
import os
import random
import re
import subprocess
import sys
import threading
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)                     # the checkout the reviewed shas are read from (QUALITY-FIXES)
sys.path.insert(0, HERE)
import review_diff_cards as R  # noqa: E402
import card_source as CS  # noqa: E402
import none_check as NC  # noqa: E402

HOME = os.path.expanduser('~')
STATE = os.path.join(HOME, 'B4L', 'agents', 'engine_helper', 'state', 'judge_audit_cards.json')
LOG = os.path.join(HOME, 'B4L', 'agents', 'engine_helper', 'state', 'judge_audit_cards_judged.jsonl')
RS_BASE = 400000              # RS4nnnnn: this source's card ids
PER_PASS = 90                 # new cards a pass at most (PHONE-SUPPLY-DURABLE 12-03: 15 a pass let the 15 seats drain the
                              # buffer in ~15 s and idle ~105 s of each 120 s cycle; 90 lets one pass refill the buffer back
                              # up to OPEN_MAX so seats keep drawing cards between the 120 s refills instead of idling)
OPEN_MAX = 90                 # cards waiting unjudged at most (PHONE-SUPPLY-DURABLE 12-03: 30 let the 15 seats drain it in ~30 s and idle ~90 s between the 120 s refills; 90 ~ 6 min of the measured 15 cards/min keeps open cards above zero)
HUB_WORKERS = 4               # JOB-LOAD-TRUTH (engine_helper 12-04, row t_2612040101076d4d00): hub calls of one pass run on this many threads (below)
PART_MAX = R.DIFF_MAX         # the source a card carries (a card's brief is up to CS.BRIEF_MAX characters)
CLOSED = R.CLOSED
REF = 'master'
GATE_FIX_ROW = 't_26120309432852f62e'
STANDING_TITLE = 'JUDGE-AUDIT finds'
GATE_RX = re.compile(r'(?i)\b(gate|holdout|fresh)')            # tools/gpu_coin_loop.py: the gate functions
ACCOUNT_RX = re.compile(r'(?i)\b(starts?|accounts?)\b')        # studies/multistart_survival.py: the account layout functions
SOURCES = (('tools/coin_hunt.py', None), ('tools/autopilot.py', None), ('tools/bnh_gate.py', None), ('tools/skill_ci.py', None),
           ('studies/eb_hunt_pick.py', None), ('tools/dip_detectors.py', None),
           ('studies/multistart_survival.py', ACCOUNT_RX), ('tools/gpu_coin_loop.py', GATE_RX), ('studies/stage2_ab.py', None),
           # PHONE-SUPPLY (engine 12-03, row t_2612031140447c6a28): the phones sat 0/15 with every card source held by LAYERS_OFF;
           # the rest of the decision path (ship, regime watch, hunt windows, sweep reads, forward signals) is audited too
           ('tools/autoship.py', None), ('tools/sweep_round.py', None), ('tools/hunt_window.py', None),
           ('tools/regime_alarm.py', None), ('tools/signal_forward.py', None), ('tools/bnh_live.py', None),
           ('tools/recent_hunt.py', None), ('tools/low_pass_routing.py', None))
# TRADE-CARDS (engine 12-05, row t_2612050138161288f8; the admin ~7:40 PM local: the fleet burned all day and produced nothing
# for want of a lead): in 7 days 1,116 RSI-CARD rows were judged and none led to a READY or a land, and the fill read our TOOLING
# (tools/fe_watch.py of the closed free_engine among them) while the money path was read by no card. The 12-03 errors that cost real
# results were all in it: a TP booked off a bar high printed before the low (8 of 92 surviving runs actually die, E1 9fa2f389), a sim
# sizing that is not live's (1-30x apart), a stop the sim read from a file live ignores. So the code that decides which configs go
# live is carded FIRST (draw: a live trade bucket before any other), at tier 0, with its own letter question (TRADE_QUESTION).
TRADE_SOURCES = ('liquidity_sweep_test/sweep_core.py', 'engines/bull4life_backtest_alt_v1.py',
                 'liquidity_sweep_test/wavetrend_sp3_reference.py', 'tools/sizing_v1.py', 'tools/sweep_forward_live.py',
                 'studies/sweep_replace2.py')
TRADE_SET = frozenset(TRADE_SOURCES)
TRADE_HINT = ('This is the trading simulator: look first at a price used before it could be known (a bar\'s high or low or close, the '
              'next bar), a fill the venue would not give (a limit with no trade through it, a size off the venue lot, no fee), a '
              'step the live bot does differently (sizing, stop, take-profit, the order of exits), and money booked wrong (fee, '
              'funding, sign, units, leverage).')
TRADE_QUESTION = ('Does this trading-simulation code (a) use a price or value the bot could not know at that moment (a bar\'s high '
                  'or low or close used before it happened, the next bar, an order of events inside a bar it cannot know), (b) '
                  'fill an order at a price or size the venue would not give (a limit filled without the price trading through '
                  'it, a size not rounded to the venue lot, no fee or slippage), (c) do a step differently from the live bot '
                  '(sizing, stop, take-profit, the order of exits, a setting read from a file live does not read), or (d) book '
                  'money wrong (a fee, funding, a sign, a unit, leverage)? Name the letter and quote the exact line that shows '
                  'it, or write NONE')
EXCLUDE = {('studies/stage2_ab.py', 'overlap_p')}              # engine is fixing it (GATE-FIX)
HELD_UNTIL_CLOSED = {'studies/stage2_ab.py': GATE_FIX_ROW}
SKIP_NAME = re.compile(r'(?i)^_*(self_?test|test_)')
LETTER_RX = re.compile(r'^\W*\(?([a-d])\)?(?![A-Za-z0-9])', re.I)
LEAK_RX = re.compile(
    r'''(?ix)(
      \bsk-[A-Za-z0-9]{16,} | \bAKIA[0-9A-Z]{16} | \bgh[pousr]_[A-Za-z0-9]{20,} | \bxox[baprs]-[A-Za-z0-9-]{10,}
    | -----BEGIN\ [A-Z\ ]*PRIVATE\ KEY-----
    | (?:api[_-]?key|secret|token|passw(?:or)?d)\w*\s*[:=]\s*['"][^'"\s]{12,}['"]
    | ['"][A-Za-z0-9+/_=-]{48,}['"]
    | (?:account|acct|uid|subaccount)\w*\s*[:=]\s*['"]?\d{5,}
    | (?:balance|equity|fund)\w*\s*=\s*\d{5,}
    )''')
QUESTION = ('Does this code (a) treat dependent samples as independent (accounts or windows that share one market path, '
            'overlapping periods), (b) compare many candidates against one fixed bar without counting the looks, (c) use data '
            'from after the decision time, or (d) drop failed runs, accounts or days before scoring? Name the letter and quote '
            'the exact line that shows it, or write NONE')


def rs_id(n):
    return 'RS%06d' % (RS_BASE + int(n))


def load_state(path=None):
    st = R.load_state(path or STATE)
    st.setdefault('audited', {})
    st.setdefault('standing', '')
    return st


def leaks(text):
    """the first thing in `text` that looks like a key, an account id or a fund figure, or '' (pure)"""
    m = LEAK_RX.search(str(text or ''))
    return m.group(0)[:40] if m else ''


def _as_text(value):
    """str(value) without collapsing a falsey scalar such as 0 to ''; None -> '' (pure)"""
    return '' if value is None else str(value)


# -- what to card -----------------------------------------------------------------------------------------------------------
def functions_of(text):
    """[(name, first line, last line, source)] of the top-level functions of `text` (pure): decorators included, methods and
    nested defs stay in their parent; a file that does not parse gives []"""
    try:
        tree = ast.parse(_as_text(text))
    except (SyntaxError, ValueError):
        return []
    lines = re.split(r'\r\n|\n|\r', _as_text(text))
    out = []
    for n in tree.body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            a = min([n.lineno] + [d.lineno for d in n.decorator_list])
            out.append((n.name, a, n.end_lineno, '\n'.join(lines[a - 1:n.end_lineno])))
    return out


def update_state(mutator):
    """one writer for the state file: read, mutate, save under one lock (nothing a second writer saved is lost)"""
    return CS.update_state(STATE, mutator, load_state, R.save_state)


def select(path, text):
    """the functions of one file that get a card (pure): no selftest/test names, nothing in EXCLUDE, and the file's own pick rule"""
    sources = dict(SOURCES)
    if path not in sources:                       # a path missing from SOURCES is excluded, not given a None rule
        return []
    rule = sources[path]
    return [f for f in functions_of(text)
            if not SKIP_NAME.search(f[0]) and (path, f[0]) not in EXCLUDE and f[2] - f[1] + 1 >= MIN_FUNC_LINES and (rule is None or rule.search(f[3]))]


def parts_of(source, limit=PART_MAX):
    """the function's source cut at a line into parts of at most `limit` characters (pure) -> [(first line offset, [lines])];
    a single line over the limit is cut to it; a None/missing source is no source"""
    if source is None:
        return []
    parts, cur, size, start = [], [], 0, 0
    for i, ln in enumerate(str(source).split('\n')):
        ln = ln[:limit - 2]
        if cur and size + len(ln) + 2 > limit:
            parts.append((start, cur))
            cur, size, start = [], 0, i
        cur.append(ln)
        size += len(ln) + 2
    if cur:
        parts.append((start, cur))
    return parts


def render(path, name, i, n, first, lines):
    """the part as an all-added diff (pure): the shape review_diff_cards.judge reads"""
    head = '=== FILE %s function %s%s lines %d-%d ===' % (path, name, (' part %d of %d' % (i, n)) if n > 1 else '', first,
                                                       first + max(len(lines) - 1, 0))
    return head + '\n' + '\n'.join('+' + ln for ln in lines) + '\n'


def key_of(path, name, i, h):
    return '%s::%s::%d::%s' % (path, name, i, h)


def candidates(st, texts, held=()):
    """the parts to card, oldest-unaudited function first (pure): [{path, name, part, n, hash, key, src, row}]; a part already
    carded at this source hash is not here, and a held file gives none"""
    out = []
    for fi, (path, _rule) in enumerate(SOURCES):
        if path in held or not texts.get(path):
            continue
        for name, first, _last, src in select(path, texts[path]):
            h = hashlib.sha1(src.encode('utf-8')).hexdigest()[:12]
            ps = parts_of(src)
            for i, (off, lines) in enumerate(ps, 1):
                k = key_of(path, name, i, h)
                if k in st['seen']:
                    continue
                out.append({'path': path, 'name': name, 'part': i, 'n': len(ps), 'hash': h, 'key': k, 'row': '%s:%s' % (path, name),
                            'src': render(path, name, i, len(ps), first + off, lines),
                            '_sort': (st['audited'].get('%s::%s' % (path, name), ''), fi, first, i)})
    out.sort(key=lambda c: c['_sort'])
    return out


# -- the card -----------------------------------------------------------------------------------------------------------------
def title_of(n, c):
    """the card's title: ONE shape for every question template (site's DM 94061 via engine 14:09Z: a phone seat takes only a
    'RSI-CARD RS###### Branch' title); the template lives in the state and the brief, never in the title"""
    if c.get('goal'):                                     # GOAL-CARDS: the file and the part
        return '[D%d] RSI-CARD %s Branch JUDGE-AUDIT GOAL: %s part %d/%d' % (GOAL_D, rs_id(n), c['path'], c['part'], c['n'])
    return '[D3] RSI-CARD %s Branch JUDGE-AUDIT: %s%s' % (rs_id(n), c['row'], (' part %d/%d' % (c['part'], c['n'])) if c['n'] > 1 else '')


def _tpl(tpl, key, default):
    """a template field, with None / empty / NaN treated as missing -> default (pure)"""
    v = tpl.get(key)
    if v is None or v == '':
        return default
    if isinstance(v, float) and math.isnan(v):
        return default
    return v


REAL_ONLY = ('REAL CASES ONLY: the value must be one this repo or its data files can really produce. An id, a name, an epoch, a count or '
             'a hand-set constant that is 0, negative or NaN, and a file the program itself writes, are not real cases: answer NONE.')
# JUDGE-REACH (engine_helper 12-04, row t_26120401582354c7eb): 308 of the 484 finds of 00:02-01:47Z were T3's, and four standing reads in a row
# refused about 4 in 5 as 'a 0 / NaN / empty value nothing writes' (0 NaN in 16145 + 3919 duty-log lines). A letter card (a-d, the
# statistical faults) has no such input question, so it does not carry the line.


def card_body(c, tpl=None, sha=None, extra=''):
    """the brief a seat answers (`tpl`: the question template, T0 when None); the source text is last, as
    lead_mastery.aim_sources_of reads it. A template's hint rides on the question line, so a variant changes ONE line."""
    tpl = tpl or SEED_TEMPLATES[0]
    form = _tpl(tpl, 'form', 'letter')
    if not isinstance(form, str) or form not in FORMS:
        form = 'letter'
    trade = c.get('path') in TRADE_SET                   # TRADE-CARDS: the money path asks the trading letters
    ask = TRADE_QUESTION if (trade and form == 'letter') else _tpl(tpl, 'ask', QUESTION)
    hint = _tpl(tpl, 'hint', '')
    if trade and form != 'letter':                       # T0 (the letter form) is retired on the live state (37 wins of 296,
        hint = TRADE_HINT                                # 12-05), so the case and test cards carry the money-path focus
    why = ('WHY: this function is part of the simulator that decides which trading configs go live. A fault here sends a config '
           'that loses money live, or keeps one that would win. You read ONE function and look for the fault below. Your answer '
           'is used only when it quotes a line of the function: a code judge checks the QUOTE word for word.\n\n') if trade else (
        'WHY: engine leads a fleet of AI agents whose code judges finds and decides what runs. Code that is wrong passes bad '
        'finds, and nobody re-reads old code. You read ONE function and look for the fault below. Your answer is used only '
        'when it quotes a line of the function: a code judge checks the QUOTE word for word.\n\n')
    text = (
        '# JUDGE-AUDIT-CARD (%s)\n\n'
        '%s'
        'THE QUESTION: %s.%s\n\n'
        'HOW TO READ: every line of the function begins with +; the "=== FILE" line names the file and the lines. Quote the line '
        'WITHOUT the leading +.\n\n'
        '%s'
        'ANSWER IN THIS FORM (plain text, under %d words):\n'
        '%s\n'
        'QUOTE: S1 | <one whole + line copied word for word from the FUNCTION below, without the leading +; at least 8 words or 40 characters>\n'
        'RULE: an answer with no QUOTE line, or with a QUOTE that is not word for word in the FUNCTION, earns nothing. NONE is a good '
        'answer when the function has %s.\n\n'
        '---- SOURCE TEXT S1 (the diff of %s) ----\n' % (
            c['row'], why, ask, (' ' + hint) if hint else '',
            '' if form == 'letter' else REAL_ONLY + '\n\n', 300 if form == 'test' else 200,
            FORMS[form], 'none of the four faults' if form == 'letter' else 'no such fault', c['row']) + c['src'])
    text = CS.assemble(text, extra)                      # COMMIT line, the real quote rule, the FULL ask, S2/S3 after S1
    if not any(w in text.lower() for w in R.REPO_WORDS):
        return CS.finalize(text, sha)
    import lead_mastery as LM
    return CS.finalize(LM.phone_safe(text), sha)


def _task_id(h, title, rel, difficulty=3, lane='free', extra=None):
    if not rel:
        return None
    # only create a task when the brief artifact actually exists
    try:
        body = (h.call('/api/artifacts/read?rel=' + rel) or {}).get('body') or ''
    except Exception:                                            # noqa: BLE001
        return None
    if not body:
        return None
    payload = {'title': title, 'fleet': 'engine', 'lane': lane, 'kind': 'research', 'brief_rel': rel, 'difficulty': difficulty,
               'stale_after_h': 12}
    payload.update(extra or {})
    return ((h.call('/api/v2/tasks', payload, tries=1, timeout=60) or {}).get('task') or {}).get('id')


def _tier(tier):
    """a card's tier, with NaN / infinity / non-numeric / negative falling back to 0 (pure)"""
    try:
        return max(0, int(tier))
    except (TypeError, ValueError, OverflowError):
        return 0


class Skipped(Exception):
    """par(stop_on_error): this item was never started, an earlier one had failed"""


def par(fn, items, workers=None, stop_on_error=False):
    """fn over items on a few threads, in the input order -> [its result, or the exception it raised, in the same place].
    stop_on_error: after the first failure no new item starts (its place holds Skipped), so a hub that is down costs the posts one
    timeout, as the one-by-one loop did, never a batch of them. (The harvest reads do not stop: each card's read fails on its own
    and is judged next pass, as before; its dead-hub cost is the old one divided by the threads.)
    JOB-LOAD-TRUTH (engine_helper 12-04, MEASURED): a pass is ~250 hub round trips of 0.3-0.9 s run one after the other (99.4 % of a
    dry harvest is the wait, 0 CPU), so it ran 242 s of every 120 s. cc.py keeps one connection per thread (Hub._pool is a
    threading.local), so the calls are safe on threads; the caller keeps every write to the state in ITS thread, in order."""
    items = list(items)
    halt = threading.Event()

    def one(x):
        if halt.is_set():
            return Skipped('not started: an earlier call failed')
        try:
            return fn(x)
        except Exception as e:                                   # noqa: BLE001 - handed back in its place; the caller decides
            if stop_on_error:
                halt.set()
            return e
    n = min(len(items), HUB_WORKERS if workers is None else workers)
    if n <= 1:
        return [one(x) for x in items]
    if workers is None:                   # ONE pool for the pass: its threads keep their hub connection (0.27 s a call, not a fresh 0.8-5 s handshake)
        return list(_hub_pool().map(one, items))
    with ThreadPoolExecutor(max_workers=n) as ex:
        return list(ex.map(one, items))


_POOL = []


def _hub_pool():
    if not _POOL:
        _POOL.append(ThreadPoolExecutor(max_workers=HUB_WORKERS, thread_name_prefix='hub'))
    return _POOL[0]


def phase_line(marks):
    """the pass's one timing line (pure): [(phase, seconds)] -> 'judge_audit_cards: pass 59 s (read 7, post 14, ...)';
    the total sums the already-rounded phases, so it always agrees with the displayed ones"""
    return 'judge_audit_cards: pass %d s (%s)' % (sum(round(s) for _n, s in marks),
                                                   ', '.join('%s %d' % (n, round(s)) for n, s in marks))


def card_extra(c, tpl=None):
    """(sha, extra): the engine HEAD the code was read from, and S2 (call sites) + S3 (callee bodies) for the card; fail-soft"""
    try:
        m = re.search(r'lines (\d+)-(\d+) ===', c['src'])
        a, b = (int(m.group(1)), int(m.group(2))) if m else (1, 1)
        code = '\n'.join(l[1:] if l.startswith('+') else l for l in c['src'].split('\n')[1:])
        return CS.for_function(c['path'], c['name'], a, b, code, CS.room_for(card_body(c, tpl), ''))
    except Exception:
        return None, ''


def post_prepare(st, c, dry=False, log=print):
    """the half of post_card that touches the state BEFORE the hub: the card number and title, the secret and phone-app checks and
    the body -> a job {'c', 'title', 'body'} to send, True (dry: nothing is stored) or '' (held or unpostable); the card
    number is only consumed (st['n']) when the card really goes - a held or dry card never burns one"""
    n = st['n'] + 1
    title = title_of(n, c)
    bad = leaks(c['src'])
    if bad:                                                   # a key, an account id or a fund figure never reaches a card
        if not dry:
            st['seen'][c['key']] = 'held: the text looks like a secret (%s)' % bad[:20]
            log('judge_audit_cards: %s: held, the text looks like a key, an account id or a fund figure: not posted' % c['row'])
        return ''
    tpl = tpl_of(st, c.get('tpl'))
    if c.get('goal'):                                         # GOAL-CARDS: the file part, its callers after it
        sha, extra = goal_extra(c, CS.room_for(goal_body(c), ''))
        body = goal_body(c, sha=sha, extra=extra)
    else:
        sha, extra = card_extra(c, tpl)
        body = card_body(c, tpl, sha=sha, extra=extra)
    if R.app_skips(body):                                     # a card the phones would leave for a laptop is a dead card
        if not dry:
            st['seen'][c['key']] = 'the phone app would leave this brief for a laptop'
            log('judge_audit_cards: %s: the phone app would leave this brief for a laptop: not posted' % c['row'])
        return ''
    if dry:
        log('DRY %s <- %s (%d chars of source) key %s' % (title, c['row'], len(c['src']), c['key']))
        return True   # would post, but dry: nothing is stored
    st['n'] = n
    return {'c': c, 'title': title, 'body': body}


def post_send(h, job):
    """the hub half of post_card (reads and writes no state, so it runs on a thread) -> the task id, or None"""
    c = job['c']
    slug = 'jac-%s' % hashlib.sha1(c['key'].encode()).hexdigest()[:16]
    rel = (h.call('/api/artifacts', {'slug': slug, 'type': 'brief', 'ext': 'md', 'history': False, 'title': job['title'],
                                     'body': job['body']}) or {}).get('rel')
    return _task_id(h, job['title'], rel)


def post_record(st, job, tid, now, log=print):
    """the half of post_card that touches the state AFTER the hub -> the task id, or ''"""
    c, title = job['c'], job['title']
    if not tid:
        log('judge_audit_cards: the hub made no card for %s' % c['row'])
        return ''
    st['seen'][c['key']] = tid
    st['audited']['%s::%s' % (c['path'], c['name'])] = R.now_iso(now)
    st['cards'][tid] = {'row': c['row'], 'path': c['path'], 'name': c['name'], 'part': c['part'], 'sha': c['hash'],
                        'at': R.now_iso(now), 'title': title, 'tier': _tier(c.get('tier')), 'tpl': c.get('tpl') or 'T0'}
    if c.get('goal'):
        st['cards'][tid].update(goal=1, first=c.get('first'), last=c.get('last'))
    record_post(st, st['cards'][tid])
    log('judge_audit_cards: posted %s %s' % (tid, title))
    return tid


def post_card(st, h, c, now, dry=False, log=print):
    """one card for one part -> the task id, or '' (dry, held, unpostable or the hub made none)"""
    job = post_prepare(st, c, dry=dry, log=log)
    if not isinstance(job, dict):
        return job
    return post_record(st, job, post_send(h, job), now, log=log)


def post_pass(st, h, texts, now, held=(), cap=PER_PASS, dry=False, log=print):
    """card the oldest-unaudited parts (at most `cap`, and never more than OPEN_MAX unjudged cards, the open refute
    cards included - they wait on the board too) -> the number posted (or would-be when dry)"""
    made = 0
    open_refutes = sum(1 for j in st['judged'].values() if j.get('refute') and not j.get('noted'))
    cap = min(cap, OPEN_MAX - R.open_cards(st) - open_refutes)
    for c in candidates(st, texts, held):
        if made >= cap:
            break
        if post_card(st, h, c, now, dry=dry, log=log):
            made += 1
    return made


FINDS = os.path.join(os.path.dirname(LOG), 'judge_audit_finds.jsonl')       # every credited, unrefuted find, one JSON line (append-only)
FINDS_MD = os.path.join(os.path.dirname(LOG), 'judge_audit_finds.md')       # the newest FINDS_SHOWN of them, for agents (one write per pass)
FINDS_SHOWN = 200


def write_find(j, path=None):
    """append one credited find to FINDS (no board note: the standing row grew a note a minute, site 12-06) -> True when written"""
    rec = {'at': j.get('at'), 'row': j.get('audit'), 'tag': j.get('tag'), 'defect': j.get('defect'), 'quote': j.get('quote'),
           'test': j.get('test'), 'tpl': j.get('tpl'), 'refute': j.get('refute') or ''}
    try:
        with open(path or FINDS, 'a', encoding='utf-8') as f:
            f.write(json.dumps(rec, ensure_ascii=False) + '\n')
        return True
    except OSError:
        return False


def write_finds_md(path=None, src=None, n=FINDS_SHOWN):
    """the newest n finds as a small markdown file next to FINDS (once per pass; no hub call) -> the count shown"""
    try:
        with open(src or FINDS, encoding='utf-8') as f:
            lines = f.readlines()[-n:]
    except OSError:
        return 0
    out = ['# JUDGE-AUDIT finds: the newest %d (full ledger: %s)\n' % (len(lines), os.path.basename(src or FINDS))]
    for ln in reversed(lines):
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        out.append('- %s %s (%s) %s QUOTE: %s' % (r.get('at'), r.get('row'), r.get('tag'), str(r.get('defect') or '').replace('\n', ' '),
                                                 str(r.get('quote') or '').replace('\n', ' ')))
    try:
        with open(path or FINDS_MD, 'w', encoding='utf-8') as f:
            f.write('\n'.join(out) + '\n')
    except OSError:
        return 0
    return len(out) - 1


# -- the refute card and the standing row ---------------------------------------------------------------------------------------
_REFUTE_N = threading.Lock()


def post_refute(st, h, c, answer, source, log=print):
    """ONE refute card for one credited find, the existing REVIEW-REFUTE brief -> its task id, or ''.
    REFUTE-PAR: safe on the harvest's threads - the room and the card number are taken one at a time, the hub calls run beside"""
    import gain_cards                                             # PHONE-GAIN-FEED: self-check cards at most a tenth
    with _REFUTE_N:
        if not gain_cards.room_for_one():
            return ''
        n = st['n'] + 1
        st['n'] = n
    title = '[D3] RSI-CARD %s Branch REFUTE: %s' % (rs_id(n), c['row'])
    body = R.refute_body(c['row'], source, answer)
    if R.app_skips(body):
        log('judge_audit_cards: %s: the refute brief is one the phone app would leave for a laptop: not asked' % c['row'])
        return ''
    slug = 'jac-%s-r' % hashlib.sha1(('refute:%s:%s:%s' % (c['row'], c.get('sha'), c.get('part'))).encode()).hexdigest()[:14]
    rel = (h.call('/api/artifacts', {'slug': slug, 'type': 'brief', 'ext': 'md', 'history': False, 'title': title,
                                     'body': body}) or {}).get('rel')
    tid = _task_id(h, title, rel)
    log('judge_audit_cards: %s' % (('posted refute %s %s' % (tid, title)) if tid else 'the hub made no refute card for %s' % c['row']))
    return tid or ''


def standing_row(st, h, log=print):
    """the ONE standing row the finds are noted on -> its id, or '' (created once; an unreadable row is kept, never duplicated)"""
    rid = st.get('standing') or ''
    if rid:
        gone = False
        raw = {}
        try:
            raw = h.call('/api/v2/tasks/' + rid) or {}
        except Exception as e:                                          # noqa: BLE001
            import lead_mastery as LM
            if not LM.aim_gone(e):
                return rid
            gone = True                                                 # the row left the board: make the next one
        t = raw.get('task') if isinstance(raw, dict) else None
        if not gone and t is None:                                      # the row exists but the hub shows no task: keep it, never duplicate
            return rid
        if t and str(t.get('status') or '') not in CLOSED:
            return rid
    body = ('# JUDGE-AUDIT finds (standing row)\n\nEvery note on this row is a defect in the code of one of the engine\'s judges that a '
            'phone seat found by reading ONE function and that a second seat did not refute: "JUDGE-AUDIT: <file>:<function> '
            '(<letter>) <defect> QUOTE: <line>". The letters: (a) dependent samples treated as independent, (b) many candidates '
            'against one bar without counting the looks, (c) data from after the decision time, (d) failed runs, accounts or days '
            'dropped before scoring. Engine reads the notes; a real one becomes a fix row. Source of the cards: tools/judge_audit_cards.py.\n')
    rel = (h.call('/api/artifacts', {'slug': 'judge-audit-finds', 'type': 'brief', 'ext': 'md', 'history': False,
                                     'title': STANDING_TITLE, 'body': body}) or {}).get('rel')
    tid = _task_id(h, STANDING_TITLE, rel, difficulty=1, lane='engine', extra={'assignee': 'engine', 'stale_after_h': 168})
    if tid:
        st['standing'] = tid
        log('judge_audit_cards: standing row %s created' % tid)
    return tid or ''


# -- the harvest --------------------------------------------------------------------------------------------------------------
def read_card(h, tid):
    """what harvest reads of ONE open card (reads only, so it runs on a thread) -> ('wait',) for a card with no answer yet,
    ('unread', e) / ('answer unread', e) for a read that failed (judged next pass), or ('ok', status, answer, brief)"""
    import lead_mastery as LM
    try:
        task = (h.call('/api/v2/tasks/' + tid) or {}).get('task') or {}
    except Exception as e:                                                  # noqa: BLE001 - unread is not judged: next pass
        if not LM.aim_gone(e):
            return ('unread', e)
        task = {}
    status = str(task.get('status') or '') if task else 'gone'
    if not status or (status in LM.AIM_OPEN and not task.get('evidence')):
        return ('wait',)
    try:
        ans = LM.aim_answer_of(task, h)
    except Exception as e:                                                  # noqa: BLE001
        if not LM.aim_gone(e):
            return ('answer unread', e)
        ans = ''
    brief = ''
    if ans:
        try:
            brief = str((h.call('/api/artifacts/read?rel=' + str(task.get('brief_rel') or '')) or {}).get('body') or '')
        except Exception as e:                                              # noqa: BLE001 - a gone brief never discards the answer
            if not LM.aim_gone(e):
                return ('answer unread', e)
            brief = ''
    if not ans and status in LM.AIM_OPEN:
        return ('wait',)
    return ('ok', status, ans, brief, card_secs(task))     # GOAL-CARDS: the card's model time, for the yield per card-hour


class Prefetched:
    """PHONE-DRY (engine 12-10, measured 10:3xZ: the refute reads were one after another, ~1 s a NOTED line, 6.5 s of a 23 s
    harvest): a hub whose GET of a prefetched path answers once from the reads made on the pass's hub threads; every other
    call (and a read that failed: it is asked again, as before) goes to the real hub"""

    def __init__(self, h, got):
        self.h, self.got = h, dict(got)

    def call(self, path, payload=None, *a, **k):
        if payload is None and path in self.got:
            return self.got.pop(path)
        return self.h.call(path, payload, *a, **k)

    def __getattr__(self, name):
        return getattr(self.h, name)


def prefetched(h, pending):
    """h with the refute cards of the pending notes read ahead in parallel (pure of the state)"""
    paths = ['/api/v2/tasks/' + r for r in dict.fromkeys(str(j.get('refute') or '') for _t, j in pending) if r]
    if not paths or h is None:
        return h
    return Prefetched(h, {p: v for p, v in zip(paths, par(h.call, paths)) if not isinstance(v, Exception)})


def harvest(st, h, log=print, dry=False, now=None, deadline=None):
    """judge each card that has an answer; a credited answer that names a letter gets ONE refute card, never a note yet, and the
    resolution writes the note unless a credited REFUTED stopped it -> {'judged', 'credited', 'refuted'}"""
    import lead_mastery as LM
    out = {'judged': 0, 'credited': 0, 'refuted': 0}
    pend = [t for t in st['cards'] if t not in st['judged']]
    got = [0]
    later, logged = [], []

    beat = Beat(log)

    def read_one(t):                       # FILL-KILL-SAFE: a line every 10 reads (and every 45 s), so a slow hub reads as progress
        r = read_card(h, t)
        got[0] += 1
        if got[0] % 10 == 0:
            log('judge_audit_cards: harvest read %d of %d' % (got[0], len(pend)))
            beat.last = beat.clock()
        else:
            beat('judge_audit_cards: harvest read %d of %d' % (got[0], len(pend)))
        return r
    reads = dict(zip(pend, par(read_one, pend)))        # JOB-LOAD-TRUTH: the hub waits, on a few threads
    for tid, c in list(st['cards'].items()):
        if tid in st['judged']:
            continue
        r = reads.get(tid)
        if isinstance(r, Exception):
            r = ('unread', r)
        if r[0] in ('unread', 'answer unread'):
            log('judge_audit_cards: %s %s (%s)' % (tid, r[0], type(r[1]).__name__))
            continue
        if r[0] == 'wait':
            continue
        _k, status, ans, brief = r[:4]
        secs = r[4] if len(r) > 4 else None
        v = R.judge(ans, brief) if ans else {'credited': False, 'why': ['the card closed (%s) with no answer' % status], 'answer': '',
                                             'quote': '', 'quotes': 0, 'quotes_good': 0}
        tpl = tpl_of(st, c.get('tpl'))
        names = goal_names(brief) if c.get('goal') else None
        v, tag, test = credit(v, tpl, ans, names=names)                          # the template's own rule on the quote judge
        out['judged'] += 1
        out['credited'] += bool(v['credited'])
        log('judge_audit_cards: %s %s %s%s' % (tid, 'CREDITED' if v['credited'] else 'NOT CREDITED', c.get('row'),
                                           '' if v['credited'] else ' - ' + '; '.join(v['why'][:2])))
        if dry:
            continue
        j = {'at': R.now_iso(now), 'row': c.get('row'), 'credited': bool(v['credited']), 'why': v['why'][:3]}
        if secs is not None:
            j['secs'] = int(round(secs))
        if v['credited']:
            fn = goal_call(test, names) if names is not None else ''
            mine = []
            j.update(credited_find(st, h, dict(c, row='%s:%s' % (c['path'], fn), name=fn) if fn else c, v, tpl, tag, test, brief,
                                   log=log, later=mine))
            if mine:
                later.append((j, mine[0][1]))                                   # REFUTE-PAR: its refute card goes out below, with the others
            elif not j['refute']:                                               # a refute card the hub did not make never loses the find
                j['noted'] = write_find(j)                              # off the board (12-06): the finds file, retried while unwritten
        else:
            j['noted'] = True
        st['judged'][tid] = j
        record_judged(st, tid, c, bool(v['credited']), R.epoch(j['at']), secs=secs)
        NC.see(st, tid, c, ans, v.get('answer'), brief, bool(v['credited']))
        logged.append((tid, j))
    # REFUTE-PAR (engine 12-10, measured 12:0x-12:1xZ): goal cards are credited 16 of 18 a pass, and their refute cards went out
    # one after the other (an artifact and a row each, 2 hub round trips): harvest 179 s of a 210 s pass. They go on the pass's
    # hub threads now; a card the hub did not make (or an error) never loses its find: it is written to the finds file at once.
    for (j, send), rid in zip(later, par(lambda x: x[1](), later)):
        if isinstance(rid, Exception):
            log('judge_audit_cards: the hub made no refute card for %s (%s)' % (j.get('audit'), type(rid).__name__))
        j['refute'] = rid if isinstance(rid, str) else ''
        if not j['refute']:
            j['noted'] = write_find(j)
    for tid, j in logged:
        try:
            with open(LOG, 'a', encoding='utf-8') as f:
                f.write(json.dumps(dict(j, card=tid), ensure_ascii=False) + '\n')
        except OSError:
            pass
    out['refuted'] = R.resolve_refutes(st, prefetched(h, R.pending_notes(st)), log=log, dry=dry, now=now,
                                       sink=lambda jj, _note: write_find(jj))['refuted'] if not dry else 0
    if not dry:
        count_resolved(st)
        NC.run(st, h, lambda q, reply: judge_second(st, h, q, reply, now=now, log=log), log=log, now=now,
               deadline=None if deadline is None else max(deadline, time.monotonic() + NC_FLOOR_S))
    return out


def credited_find(st, h, c, v, tpl, tag, test, brief, log=print, later=None):
    """the judged fields of a credited find, with its ONE refute card ('' when the hub made none). later (a list): the refute
    card is not sent here - (fields, send) is added to it, and the caller sends it with the others (REFUTE-PAR)"""
    defect = (re.sub(r'^\W*\(?[a-d](?![A-Za-z0-9])\)?\W*', '', str(v['answer']), count=1, flags=re.I)
              if (tpl.get('form') or 'letter') == 'letter' else str(v['answer']))[:400]
    m = re.search(r'(?m)^---- SOURCE TEXT (S\d+) \([^\n]*\) ----\n', str(brief or ''))
    claim = str(v['answer']) + (('\nTEST:\n' + test) if test else '')
    f = {'audit': c.get('row'), 'refute': '',
         'note': 'JUDGE-AUDIT: %s (%s) %s QUOTE: %s' % (c.get('row'), tag, defect, str(v['quote'])[:300]),
         'noted': False,
         'tpl': tpl['id'], 'tag': tag, 'defect': defect, 'quote': str(v['quote'])[:300], 'test': test}
    if m:
        def send():
            return post_refute(st, h, c, claim, brief[m.end():], log=log)
        if later is None:
            f['refute'] = send()
        else:
            later.append((f, send))
    return f


def judge_second(st, h, q, reply, now=None, log=print):
    """NONE-CHECK: a second model's reply to a card another model answered NONE -> 'agrees' (no credited find), 'found' (the
    find now waits on its refute card like any other) or 'unusable' (no ANSWER line, or no refute card to test the find)"""
    if not re.search(r'(?im)^\W*ANSWER\b', reply or ''):
        return 'unusable'
    tpl = tpl_of(st, q['c'].get('tpl'))
    names = goal_names(q['brief']) if q['c'].get('goal') else None
    v, tag, test = credit(R.judge(reply, q['brief']), tpl, reply, names=names)
    if not v['credited']:
        return 'agrees'
    fn = goal_call(test, names) if names is not None else ''
    f = credited_find(st, h, dict(q['c'], row='%s:%s' % (q['c'].get('path'), fn), name=fn) if fn else q['c'], v, tpl, tag, test,
                      q['brief'], log=log)
    if not f['refute']:
        return 'unusable'
    # counted=True: this find is not one of the fill's cards, so it never enters the templates' yields
    st['judged'][q['card'] + '#nc'] = dict(f, at=R.now_iso(now), row=q['c'].get('row'), credited=True, why=[], counted=True,
                                           none_of=q['model'])
    return 'found'


# -- PHONE-FILL: the source, the learning draw, the fix rows (engine 12-03, row t_2612031345525a339a) ------------------------------
JOBS = os.path.join(HOME, 'B4L', 'jobs', 'jobs.json')
INDEX = os.path.join(HOME, 'B4L', 'agents', 'engine_helper', 'state', 'judge_audit_index.json')     # blob id -> its functions
STATUS = os.path.join(HOME, 'B4L', 'agents', 'engine_helper', 'state', 'judge_audit_status.json')   # vitals reads the last hour
FILL_CAP = 200                # most open cards the fill ever asks for: 10 min of the ~20 judged answers a minute the status hour reads (12-08: 1219 judged an hour); more open cards than that sit unanswered and a stale card is a worse card
BEAT_S = 45.0                 # a progress line at least this often: site_jobs stops a job silent for ~90 s (128 kills 12-08)
FILL_LEVEL = 90               # open phone cards the fill keeps: 6 min of the 15 seats' measured ~15 cards a minute (12-03); 30 let seats drain it in ~30 s and idle ~90 s between the 120 s refills (phone_supply-durable)
PHONE_RATE = 15.0             # cards a minute the phone seats answer (measured 12-03): the dry run's hours of phone time
MIN_FILE_LINES = 20           # a smaller file is a stub or a shim: never read
MIN_FUNC_LINES = 10           # a function under 10 lines has no room for the faults the templates ask about
RECENT_N = 20                 # a bucket or a template with no win in its last RECENT_N judged cards is retired (engine 12-03)
TEMPLATES_MIN, TEMPLATES_MAX = 3, 5
FLOOR = 0.1                   # each live template gets at least this share of a fill, so a new one is always tried
PRIOR_K = 4.0                 # how strongly a new bucket starts at its template's pooled yield (pseudo-cards)
KEEP_S = 6 * 3600             # a resolved card older than this leaves the state (15 cards a minute would keep ~43,000 for 2 days
                              # and a 20 MB state saved every 120 s); its counts stay in the aggregates and the LEDGER
SLOT_S = 600                  # the ledger's slot: the 24 h line and the meter's last hour are summed from 10-minute slots
LEDGER_KEEP_S = 2 * 86400
FIX_TITLE = '[D2] AUDIT-FIX %s: %d findings'
FIX_ROWS_TTL_S = 7 * 86400    # a fix row older than this is no longer polled for its status
FIX_OPEN_MAX = 25             # open AUDIT-FIX rows at most (FIX-CAP engine 12-03 15:2xZ: 41 rows in 25 min against ~3 closed an
                              # hour flooded the board; a find over the cap stays a survivor and is filed when a row closes)
# QUALITY-FIXES (engine 12-07, row t_261207100750dc1c6d): a QUALITY-REVIEW answer's High/Medium item that names a file:line
# which exists at the reviewed sha is a find without a refute card; the same file_fixes path files it, one row per file.
QR_RX = re.compile(r'\bQUALITY-REVIEW\b')
QR_MAX = 60                   # done QUALITY-REVIEW rows harvested in one pass, newest first (211 done exist; each row once)
QR_REF = re.compile(r'([\w./-]+\.(?:py|md|json)):(\d+)|:(\d+)|\b(?:lines?|ll?\.)\s*(\d+)', re.I)
QR_VERDICT = re.compile(r'\b\d+\s+High\b[^\n]{0,20}\d+\s+Medium\b|\b\d+\s+Medium\b[^\n]{0,20}\d+\s+High\b'
                        r'|\bHigh\s*[:=]?\s*\d+\s*[, ]\s*Medium\s*[:=]?\s*\d+'
                        r'|\bMedium\s*[:=]?\s*\d+\s*[, ]\s*High\s*[:=]?\s*\d+', re.I)
QR_COUNT = re.compile(r'^\s*(?:High|Medium)\s*[:=]?\s*\d+\s*$', re.I)      # one verdict count on its own line
QR_SEV = re.compile(r'\b(?:High|Medium)(?![\w-])', re.I)                   # a severity word, not 'High-level'
QR_HEADER = re.compile(r'^\s*(?:[-*\u2022|]|\d+[.)])?\s*(?:[*_]{1,2})?(?:High|Medium)(?![\w-])'
                       r'\s*(?:[*_]{1,2})?\s*[:.\-\u2013\u2014]*\s*$', re.I)   # a bare 'High:' header may hold its ref below
QR_FIND_HEAD = re.compile(r'^\s*#|\b(?:finding|defect|issue|problem|bug)\b|[(\[]\s*(?:High|Medium)\s*[)\]]', re.I)
QR_RETRY_MAX = 5                                                          # a named artifact that will not read: tries, then lost
TOOLS_RX = re.compile(r'tools[\\/]+([A-Za-z0-9_]+)\.py')
NOTE_RX = re.compile(r'JUDGE-AUDIT: ([^\s:]+):(\S+) \((\w+)\) (.*?) QUOTE: (.*)$')
FORMS = {
    'letter': 'ANSWER: one letter a, b, c or d, then one line naming the defect and when it breaks; or NONE',
    'case': 'ANSWER: one line naming the defect and the input or the case that shows it; or NONE',
    'test': ('ANSWER: one line naming the defect; or NONE\n'
             'TEST: a pytest function (def test_...) inside a ``` block: it calls this function with plain values and asserts what '
             'a correct function returns, so it fails on the function today'),
}
# the templates the loop starts with (engine 12-03: 150 of 203 answers said "the source has nothing on the question" - the one
# fixed question fits most functions badly, so the question itself is now learned)
SEED_TEMPLATES = (
    {'id': 'T0', 'form': 'letter', 'ask': QUESTION, 'hint': '',
     'slots': {'role': 'judge-letter', 'task-strategy': 'fault-classify',
               'tool-format-rules': 'one-letter a-d', 'reflection-control': 'allow-none'}},
    {'id': 'T1', 'form': 'case', 'hint': '',
     'ask': ('Give one concrete input (the argument values) that makes this function return a wrong value, or raise where it '
             'should not, and name the line where it goes wrong'),
     'slots': {'role': 'case-analyst', 'task-strategy': 'fault-find',
               'tool-format-rules': 'name the line', 'reflection-control': 'open'}},
    {'id': 'T2', 'form': 'test', 'hint': '',
     'ask': 'Write a pytest that fails on this function today: it calls the function with plain values and asserts what a correct function returns',
     'slots': {'role': 'test-author', 'task-strategy': 'test-write',
               'tool-format-rules': 'pytest block', 'reflection-control': 'open'}},
    {'id': 'T3', 'form': 'case', 'hint': '',
     'ask': ('Name one case this function handles wrongly: an empty, missing, zero, negative, NaN or very large value, a time '
             'zone, or a file that is not there'),
     'slots': {'role': 'case-analyst', 'task-strategy': 'case-name',
               'tool-format-rules': 'name the line', 'reflection-control': 'open'}},
)
HINTS = (                     # a variant of the best template changes ONE line: its hint, taken from here in order
    'Look first at the comparisons and the edges: < against <=, the first and the last item, an off-by-one.',
    'Look first at empty input: an empty list, dict, string or file, and a missing key.',
    'Look first at the numbers: a division by zero, NaN, int against float, rounding, a sign.',
    'Look first at the errors: a bare except that hides a fault, a wrong default, a None the caller does not expect.',
    'Look first at the earliest return line and at what the caller does with it.',
)


# the templates
def load_templates(st):
    if not st.get('templates'):
        st['templates'] = [dict(t, parent='', born='', retired='') for t in SEED_TEMPLATES]
    return st['templates']


def live_templates(st):
    return [t for t in load_templates(st) if not t.get('retired')]


def tpl_of(st, tid):
    """the template `tid` of the state, or the seed T0 (a card from before the templates); G1 is the goal card's own"""
    if tid == GOAL_ID:
        return dict(GOAL_TEMPLATE)
    return next((t for t in st.get('templates') or [] if t['id'] == (tid or 'T0')), None) or dict(SEED_TEMPLATES[0])


# the four slots of a harness template (feed-agents-1203 FIX: slot-level credit assignment across role, task-strategy,
# tool/format-rules and reflection/control, instead of flat harness-string evolution)
SLOTS = ('role', 'task-strategy', 'tool-format-rules', 'reflection-control')

# the values each slot can take; evolving one slot means moving it to another of its values
SLOT_VALUES = {
    'role': ('judge-letter', 'case-analyst', 'test-author'),
    'task-strategy': ('fault-find', 'test-write', 'case-name', 'fault-classify'),
    'tool-format-rules': ('one-letter a-d', 'name the line', 'pytest block'),
    'reflection-control': ('allow-none', 'look-first-comparisons', 'look-first-empty', 'look-first-numbers',
                           'look-first-errors', 'look-first-return', 'open'),
}

_ROLE_FORM = {'judge-letter': 'letter', 'case-analyst': 'case', 'test-author': 'test'}
_FORM_ROLE = {v: k for k, v in _ROLE_FORM.items()}


def _slot_role(tpl):
    return _FORM_ROLE.get((tpl.get('form') or '').lower(), 'judge-letter')


def _slot_task(tpl):
    ask = (tpl.get('ask') or '').lower()
    if 'pytest' in ask or 'fails on' in ask or 'test_' in ask:
        return 'test-write'
    if 'wrong value' in ask or 'raise where' in ask:
        return 'fault-find'
    if 'case' in ask or 'handles wrongly' in ask:
        return 'case-name'
    if 'letter' in ask:
        return 'fault-classify'
    return 'fault-find'


def _slot_format(tpl):
    # the declared slots metadata (feed-agents-1203) is the source of truth;
    # deriving from the hint yielded 'compare-edges' etc., which are not in
    # SLOT_VALUES['tool-format-rules'] and broke slot evolution / credit assignment
    slots = tpl.get('slots')
    declared = slots.get('tool-format-rules') if isinstance(slots, dict) else None
    if declared in SLOT_VALUES['tool-format-rules']:
        return declared
    f = (tpl.get('form') or '').lower()
    by_form = {'letter': 'one-letter a-d', 'case': 'name the line', 'test': 'pytest block'}.get(f)
    if by_form:
        return by_form
    # no declared format and no usable form: read the ask, do not default a case-asking template to pytest
    ask = (tpl.get('ask') or '').lower()
    if 'pytest' in ask or 'test' in ask:
        return 'pytest block'
    if 'letter' in ask:
        return 'one-letter a-d'
    if 'case' in ask or 'name' in ask or 'input' in ask or 'wrong' in ask:
        return 'name the line'
    return 'pytest block'


def _slot_control(tpl):
    ask = (tpl.get('ask') or '').lower()
    hint = (tpl.get('hint') or '').lower()
    if 'none' in ask:
        return 'allow-none'
    if 'look first at' in hint:
        if 'comparison' in hint:
            return 'look-first-comparisons'
        if 'empty' in hint:
            return 'look-first-empty'
        if 'number' in hint or 'zero' in hint or 'nan' in hint:
            return 'look-first-numbers'
        if 'except' in hint or 'error' in hint:
            return 'look-first-errors'
        if 'return' in hint:
            return 'look-first-return'
    return 'open'


_SLOT_OF = {'role': _slot_role, 'task-strategy': _slot_task,
            'tool-format-rules': _slot_format, 'reflection-control': _slot_control}


def decompose(tpl):
    """the 4 slots (role / task-strategy / tool-format-rules / reflection-control) of one harness template"""
    return {s: _SLOT_OF[s](tpl) for s in SLOTS}


def _ask_of(task):
    return {
        'fault-find': ('Give one concrete input (the argument values) that makes this function return a wrong value, or raise '
                       'where it should not, and name the line where it goes wrong'),
        'test-write': ('Write a pytest that fails on this function today: it calls the function with plain values and asserts '
                       'what a correct function returns'),
        'case-name': ('Name one case this function handles wrongly: an empty, missing, zero, negative, NaN or very large value, '
                      'a time zone, or a file that is not there'),
        'fault-classify': QUESTION,
    }.get(task, QUESTION)


def _hint_of(fmt, control):
    hint = {'one-letter a-d': 'Look first at the choices: one letter a-d names the fault.',
            'name the line': 'Look first at the line where the value goes wrong.',
            'pytest block': 'Look first at the comparisons and the edges: < against <=, the first and the last item.',
            'compare-edges': 'Look first at the comparisons and the edges: < against <=, the first and the last item.',
            'empty-input': 'Look first at empty input: an empty list, dict, string or file, and a missing key.',
            'numbers': 'Look first at the numbers: a division by zero, NaN, int against float, rounding, a sign.',
            'errors': 'Look first at the errors: a bare except that hides a fault, a wrong default, a None the caller does '
                      'not expect.',
            'return-line': 'Look first at the earliest return line and at what the caller does with it.'}.get(fmt, '')
    suffix = {'allow-none': ' or write NONE',
              'look-first-comparisons': ' Look first at the comparisons.',
              'look-first-empty': ' Look first at empty input.',
              'look-first-numbers': ' Look first at the numbers.',
              'look-first-errors': ' Look first at the errors.',
              'look-first-return': ' Look first at the earliest return.'}.get(control, '')
    return (hint + suffix).strip()


def template_from_slots(slots):
    """a harness template (form / ask / hint) built from its 4 slot values - the inverse of decompose, used to evolve one
    slot at a time instead of rewriting the whole hint string"""
    role = slots.get('role', 'judge-letter')
    task = slots.get('task-strategy', 'fault-find')
    fmt = slots.get('tool-format-rules', 'one-letter a-d')
    control = slots.get('reflection-control', 'open')
    return {'form': _ROLE_FORM.get(role, 'letter'),
            'ask': _ask_of(task),
            'hint': _hint_of(fmt, control)}


def test_of(ans):
    """the pytest a TEST answer carries (pure) -> its code, or '': a def test_ with an assert, in a fenced block or after TEST:"""
    s = str(ans or '')
    found = [m.group(1) for m in re.finditer(r'```[A-Za-z0-9]*[ \t]*\n(.*?)```', s, re.S)]
    m = re.search(r'(?ms)^\W*TEST\s*:\s*(.*?)(?=^\W*QUOTE\b|\Z)', s)
    found += [m.group(1)] if m else []
    for code in found:
        if re.search(r'(?m)^\s*def test_\w*\s*\(', code) and re.search(r'\bassert\b', code):
            return code.strip().strip('`').strip()[:3000]
    return ''


def credit(v, tpl, ans, names=None):
    """the template's own rule on top of the quote judge (pure) -> (verdict, tag, test): a letter template needs a letter a-d,
    a test template needs a pytest; a GOAL card (form goal) needs a pytest that calls a function of its S1 (`names`) with an
    input; the tag is the letter, or the template's id"""
    form = tpl.get('form') or 'letter'
    letter = LETTER_RX.match(str(v.get('answer') or '')) if form == 'letter' else None
    test = test_of(ans) if form in ('test', 'goal') else ''
    why = []
    if v.get('credited') and form == 'letter' and not letter:
        why = ['the answer names none of the letters a-d']
    if v.get('credited') and form in ('test', 'goal') and not test:
        why = ['the answer carries no pytest (a def test_ with an assert, in a ``` block)']
    elif v.get('credited') and form == 'goal' and names is not None and not goal_call(test, names):
        why = ['the TEST calls no function of S1 with an input (a real function and a real input)']
    if why:
        v = dict(v, credited=False, why=why + list(v.get('why') or []))
    return v, (letter.group(1).lower() if letter else tpl.get('id') or 'T0'), test


# the yields: one aggregate per bucket (tier|file|template) and per template, kept as the cards come and go
def _agg():
    return {'cards': 0, 'judged': 0, 'credited': 0, 'win': 0, 'refuted': 0, 'fixed': 0, 'landed': 0, 'tail': []}


def bucket_key(tier, path, tpl):
    return '%d|%s|%s' % (int(tier or 0), path or '', tpl or 'T0')


def bucket_of(c):
    return bucket_key(c.get('tier') or 0, c.get('path'), c.get('tpl'))


def bump_keys(st, bkey, tpl, field, n=1, tail=None, untail=None):
    """add `n` to `field` of the bucket and of its template; `tail` appends a [card, win] to the recent list, `untail` turns a
    card's win into a loss (its refute card stopped it)"""
    for table, key in (('agg', bkey), ('agg_t', tpl or 'T0')):
        a = st.setdefault(table, {}).setdefault(key, _agg())
        a[field] = int(a.get(field) or 0) + n
        if tail is not None:
            a['tail'] = (list(a.get('tail') or []) + [tail])[-RECENT_N:]
        if untail is not None:
            a['tail'] = [[t, 0] if t == untail else [t, w] for t, w in a.get('tail') or []]


def ledger(st, at, field, n=1):
    """the time-sliced counts the windows are summed from (a card leaves the state after KEEP_S; its counts stay here)"""
    if at is None:
        return
    d = st.setdefault('ledger', {}).setdefault(str(int(float(at) // SLOT_S) * SLOT_S), {})
    d[field] = int(d.get(field) or 0) + n


def record_post(st, c):
    bump_keys(st, bucket_of(c), c.get('tpl'), 'cards')
    ledger(st, R.epoch(c.get('at')), 'cards')


def record_judged(st, tid, c, credited, at=None, secs=None):
    """a judged card: a credited one is a WIN until its refute card stops it (so the loop learns the same pass); `secs`, the
    card's claimed -> done seconds on the hub, is summed per bucket (GOAL-CARDS: the draw learns wins per card-hour)"""
    bk, tpl = bucket_of(c), c.get('tpl')
    bump_keys(st, bk, tpl, 'judged', tail=[tid, int(bool(credited))])
    ledger(st, at, 'judged')
    if secs is not None and secs >= 0:
        bump_keys(st, bk, tpl, 'secs', int(round(secs)))
        ledger(st, at, 'secs', int(round(secs)))
        ledger(st, at, 'timed')
    if credited:
        bump_keys(st, bk, tpl, 'credited')
        bump_keys(st, bk, tpl, 'win')
        ledger(st, at, 'credited')


def count_resolved(st):
    """each credited find whose refute card resolved since the last pass: a REFUTED one is a loss, a survivor stays a win"""
    for tid, j in st['judged'].items():
        if j.get('credited') and j.get('noted') and not j.get('counted'):
            if j.get('refute') and 'refuted' not in j:
                continue      # the refute card has not resolved yet: neither a survivor nor a loss
            c = st['cards'].get(tid)
            if c and j.get('refuted'):
                bump_keys(st, bucket_of(c), c.get('tpl'), 'win', -1, untail=tid)
                bump_keys(st, bucket_of(c), c.get('tpl'), 'refuted')
            elif not j.get('refuted'):
                ledger(st, R.epoch(j.get('at')), 'survived')
            j['counted'] = True


def migrate(st, tier_of):
    """the aggregates of the cards posted before them, built once from the cards and the judged entries"""
    if st.get('agg_v'):
        return
    st['agg'], st['agg_t'], st['agg_v'] = {}, {}, 1
    for tid, c in sorted(st['cards'].items(), key=lambda kv: str(kv[1].get('at') or '')):
        c.setdefault('tpl', 'T0')
        c.setdefault('tier', tier_of(c.get('path')))
        record_post(st, c)
        j = st['judged'].get(tid)
        if j:
            record_judged(st, tid, c, bool(j.get('credited')), R.epoch(j.get('at')))
    count_resolved(st)


def dead(a):
    """no win in the last RECENT_N judged cards (pure)"""
    tail = (a or {}).get('tail') or []
    return len(tail) >= RECENT_N and not any(w for _t, w in tail[-RECENT_N:])


def _mean(a):
    a = a or {}
    return (int(a.get('win') or 0) + 1.0) / (int(a.get('judged') or 0) + 2.0)


def _draw(rng, a, a0=1.0, b0=1.0):
    a = a or {}
    w, n = max(0, int(a.get('win') or 0)), max(0, int(a.get('judged') or 0))
    return rng.betavariate(a0 + w, b0 + max(0, n - w))


def slot_credit(st):
    """per (slot, value): {wins, judged}, attributed from the judged credit log: every judged card's win is credited to each
    slot of the template it answered (slot-level credit assignment)"""
    out = {s: {} for s in SLOTS}
    cards = st.get('cards') or {}
    for tid, j in (st.get('judged') or {}).items():
        c = cards.get(tid)
        if not c or c.get('tpl') == GOAL_ID:              # GOAL-CARDS: the goal card has no slots of the function templates
            continue
        tpl = tpl_of(st, c.get('tpl'))
        win = 1 if j.get('credited') else 0
        for s, v in decompose(tpl).items():
            cell = out[s].setdefault(v, {'wins': 0, 'judged': 0})
            cell['judged'] += 1
            cell['wins'] += win
    return out


def _rate(cell):
    n = int(cell.get('judged') or 0)
    return (int(cell.get('wins') or 0) / n) if n else None


def slot_attribution(st):
    """leave-one-out attribution across the four slots.

    leave-S-out error: sum over judged cards of |win - overall_rate| (predicting every card with the overall rate, as if S did
    not exist). with-S error: sum of |win - rate(card's S-value)|. The drop (leave-one-out minus with-S) is how much knowing
    S improves the win expectation - the slot's load. Returns per slot {load, loo_error, with_error, best_value, best_rate}
    plus the overall rate and total judged.
    """
    sc = slot_credit(st)
    cards = st.get('cards') or {}
    per_card = []
    total = 0
    wins = 0
    for tid, j in (st.get('judged') or {}).items():
        c = cards.get(tid)
        if not c:
            continue
        win = 1 if j.get('credited') else 0
        per_card.append((win, decompose(tpl_of(st, c.get('tpl')))))
        total += 1
        wins += win
    overall = (wins / total) if total else 0.0
    loo_error = sum(abs(w - overall) for w, _slots in per_card)
    out = {'overall': overall, 'total': total}
    for s in SLOTS:
        best_value, best_rate = None, -1.0
        for v, cell in sc.get(s, {}).items():
            r = _rate(cell)
            if r is not None and r > best_rate:
                best_rate, best_value = r, v
        with_error = 0.0
        for win, slots in per_card:
            cell = sc.get(s, {}).get(slots.get(s))
            r = _rate(cell) if cell else overall
            if r is None:
                r = overall
            with_error += abs(win - r)
        out[s] = {'load': max(0.0, loo_error - with_error) / max(1, total),
                  'loo_error': loo_error,
                  'with_error': with_error,
                  'best_value': best_value,
                  'best_rate': best_rate if best_rate >= 0 else None}
    return out


def load_bearing_slot(st):
    """the slot whose value most improves the win expectation (leave-one-out attribution); '' when there is no judged data"""
    att = slot_attribution(st)
    best, best_load = '', -1.0
    for s in SLOTS:
        load = att.get(s, {}).get('load', 0.0)
        if load > best_load:
            best_load, best = load, s
    return best if best_load > 0 else ''


def evolve(st, now, log=print):
    """retire each live template with no win in its last RECENT_N judged cards and put a variant of the best template in its
    place; the variant moves the load-bearing slot (slot-level evolution, feed-agents-1203) so the round's evolution budget
    is spent on the slot that carries the win stream. The live set never falls under TEMPLATES_MIN nor passes TEMPLATES_MAX."""
    tpls, agg_t = load_templates(st), st.setdefault('agg_t', {})
    lb = load_bearing_slot(st)
    if lb:
        log('judge_audit_cards: load-bearing slot %s - spending evolution budget on it' % lb)
    gone = [t for t in tpls if not t.get('retired') and dead(agg_t.get(t['id']))]
    for t in gone:
        t['retired'] = R.now_iso(now)
    live = [t for t in tpls if not t.get('retired')]
    want = min(TEMPLATES_MAX, max(TEMPLATES_MIN, len(live) + len(gone)))
    while len(live) < want:
        live.append(variant(st, now, log=log))
    for t in gone:
        log('judge_audit_cards: template %s retired: no win in its last %d judged cards' % (t['id'], RECENT_N))
        forget(st, t['id'])
    return [t['id'] for t in gone]


def forget(st, tid):
    """a retired template's seen keys are dead weight (it is never drawn again); T0's keys carry no suffix and stay"""
    if tid != 'T0':
        suffix = '::' + tid
        for k in [k for k in st['seen'] if k.endswith(suffix)]:
            del st['seen'][k]


def variant(st, now, log=print):
    """a new live template: the best one moved one slot - the load-bearing one - to another of its values (slot-level
    evolution, feed-agents-1203); when there is no judged credit yet it changes the ONE hint line as before"""
    tpls, agg_t = load_templates(st), st.setdefault('agg_t', {})
    live = [t for t in tpls if not t.get('retired')]
    proven = [t for t in (live or tpls) if int((agg_t.get(t['id']) or {}).get('judged') or 0) >= RECENT_N]
    best = max(proven or live or tpls, key=lambda t: _mean(agg_t.get(t['id'])))
    slot = load_bearing_slot(st)
    new = None
    if slot:
        cur = decompose(best)
        vals = [v for v in SLOT_VALUES[slot] if v != cur.get(slot)]
        if vals:
            nxt = dict(cur)
            nxt[slot] = vals[len(tpls) % len(vals)]
            rendered = template_from_slots(nxt)
            n = 1 + max(int(re.sub(r'\D', '', t['id']) or 0) for t in tpls)
            new = {'id': 'T%d' % n, 'form': rendered['form'], 'ask': rendered['ask'], 'hint': rendered['hint'],
                   'parent': best['id'], 'born': R.now_iso(now), 'retired': '', 'slots': nxt, 'slot': slot}
    if new is None:
        used = {t.get('hint') for t in tpls if t.get('ask') == best.get('ask')}
        hint = next((x for x in HINTS if x not in used), HINTS[len(tpls) % len(HINTS)])
        n = 1 + max(int(re.sub(r'\D', '', t['id']) or 0) for t in tpls)
        new = {'id': 'T%d' % n, 'form': best.get('form') or 'letter', 'ask': best.get('ask') or QUESTION, 'hint': hint,
               'parent': best['id'], 'born': R.now_iso(now), 'retired': ''}
    tpls.append(new)
    log('judge_audit_cards: template %s born, a variant of %s (yield %.2f)%s' % (new['id'], best['id'],
                                                                                 _mean(agg_t.get(best['id'])),
                                                                                 ' slot=%s' % new.get('slot') if new.get('slot') else ''))
    return new


def renew(st, now, log=print):
    """the pool ran dry (every function carded with every live template): when the live set is full the worst template is
    retired, and the best one gets a new variant - whose keys are all unseen, so the fill never runs dry -> the new template"""
    live, agg_t = live_templates(st), st.setdefault('agg_t', {})
    if len(live) >= TEMPLATES_MAX:
        worst = min(live, key=lambda t: _mean(agg_t.get(t['id'])))
        worst['retired'] = R.now_iso(now)
        forget(st, worst['id'])
        log('judge_audit_cards: template %s retired: the pool ran dry and the set is full' % worst['id'])
    return variant(st, now, log=log)


# the source: the whole tools/ tree of master, read in one batch, parsed once per blob
def read_tree(origin=None, ref=REF):
    """the bare origin's tracked top-level tools/*.py at `ref` (no test_ files) and the SOURCES -> {path: (blob id, text)};
    read only: one ls-tree and one cat-file --batch (726 files, 22 MB, 0.5 s on 12-03)"""
    git = ['git', '--git-dir', origin or R.ORIGIN]
    extra = [p for p, _r in SOURCES if not p.startswith('tools/')] + [p for p in TRADE_SOURCES if not p.startswith('tools/')]
    r = subprocess.run(git + ['ls-tree', '-r', ref, '--', 'tools/'] + extra, capture_output=True, text=True, encoding='utf-8',
                       errors='replace', timeout=120)
    if r.returncode:
        return {}
    want = []
    for ln in r.stdout.splitlines():
        meta, _tab, path = ln.partition('\t')
        bits = meta.split()
        if len(bits) != 3 or bits[1] != 'blob':
            continue
        if path in extra or (path.startswith('tools/') and path.count('/') == 1 and path.endswith('.py')
                             and not os.path.basename(path).startswith('test_')):
            want.append((path, bits[2]))
    if not want:
        return {}
    p = subprocess.run(git + ['cat-file', '--batch'], input=''.join(o + '\n' for _p, o in want).encode(), capture_output=True,
                       timeout=300)
    out, i, texts = p.stdout, 0, {}
    for path, _oid in want:
        j = out.find(b'\n', i)
        if j < 0:
            break
        head = out[i:j].split()
        if len(head) < 3:                                    # '<oid> missing'
            i = j + 1
            continue
        n = int(head[2])
        texts[path] = (head[0].decode(), out[j + 1:j + 1 + n].decode('utf-8', 'replace'))
        i = j + 1 + n + 1
    return texts


def tree_of(store):
    """PHONE-DRY (engine 12-10): read_tree's files - the tracked top-level tools/*.py (no test_ files) and the SOURCES - taken
    from the pass's one read of the commit (card_source.open_store), so the pass starts no second ls-tree and cat-file"""
    extra = set(p for p, _r in SOURCES if not p.startswith('tools/')) | set(p for p in TRADE_SOURCES if not p.startswith('tools/'))
    return {p: (store.oids.get(p, ''), store.text(p)) for p in sorted(store.paths)
            if p in extra or (p.startswith('tools/') and p.count('/') == 1 and p.endswith('.py')
                              and not os.path.basename(p).startswith('test_'))}


def parse_blob(text):
    """one file's top-level functions [name, first line, last line, source hash, parts], its imports and its line count (pure);
    the hash and the parts are the ones candidates() keys a card by"""
    lines = re.split(r'\r\n|\n|\r', str(text or ''))
    nlines = len(lines) - (1 if lines and lines[-1] == '' else 0)
    try:
        tree = ast.parse(str(text or ''))
    except (SyntaxError, ValueError):
        return {'fns': [], 'imports': [], 'lines': nlines}
    fns, imps = [], set()
    for n in tree.body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            a = min([n.lineno] + [d.lineno for d in n.decorator_list])
            src = '\n'.join(lines[a - 1:n.end_lineno])
            fns.append([n.name, a, n.end_lineno, hashlib.sha1(src.encode('utf-8')).hexdigest()[:12], len(parts_of(src))])
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            imps.update(x.name.split('.')[1] if x.name.startswith('tools.') else x.name.split('.')[0] for x in n.names)
        elif isinstance(n, ast.ImportFrom) and n.module and not n.level:
            if n.module == 'tools':
                imps.update(x.name for x in n.names)
            else:
                imps.add(n.module.split('.')[1] if n.module.startswith('tools.') else n.module.split('.')[0])
    return {'fns': fns, 'imports': sorted(imps), 'lines': nlines}


def index_of(texts, path=None, save=True):
    """{blob id: parse_blob} for every text; a blob never changes, so INDEX keeps each one parsed (a pass parses only the blobs
    landed since the last one), and blobs no longer read leave the file"""
    path = path or INDEX
    try:
        with open(path, encoding='utf-8') as f:
            old = json.load(f)
        old = old if isinstance(old, dict) else {}
    except (OSError, ValueError):
        old = {}
    out = {}
    for _p, (oid, text) in texts.items():
        out[oid] = old.get(oid) or parse_blob(text)
    if save and out and set(out) != set(old):                # an empty read (git failed) never wipes the cache
        R.save_state(out, path)
    return out


def job_files(path=None):
    """the tools/ module names the ENABLED jobs of jobs.json run (their argv, b4l_run and bash -c lines included)"""
    try:
        with open(path or JOBS, encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError):
        return set()
    out = set()
    for j in (d.get('jobs') if isinstance(d, dict) else d) or []:
        if isinstance(j, dict) and j.get('enabled'):
            out.update(TOOLS_RX.findall(' '.join(str(a) for a in j.get('argv') or []) + ' ' + str(j.get('b4l_run') or '')))
    return out


def job_runs_it(path=None):
    """True when an ENABLED job other than review_diff_cards runs this file (the phone_fill job): review_diff_cards then leaves
    the pass to it, so two jobs never card the same functions"""
    try:
        with open(path or JOBS, encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError):
        return False
    return any(isinstance(j, dict) and j.get('enabled') and j.get('name') != 'review_diff_cards'
               and 'judge_audit_cards.py' in ' '.join(str(a) for a in j.get('argv') or [])
               for j in (d.get('jobs') if isinstance(d, dict) else d) or [])


def tiers_of(texts, index, jobs=None):
    """{path: 0 load-bearing, 1 the rest}: tier 0 is SOURCES, the files the enabled jobs run and the tools/ files they import"""
    mods = {os.path.basename(p)[:-3]: p for p in texts if p.startswith('tools/')}
    run = {mods[m] for m in (job_files() if jobs is None else jobs) if m in mods}
    zero = set(run) | {p for p, _r in SOURCES if p in texts} | {p for p in TRADE_SOURCES if p in texts}
    for p in run:
        zero.update(mods[m] for m in (index.get(texts[p][0]) or {}).get('imports') or [] if m in mods)
    return {p: (0 if p in zero else 1) for p in texts}


def fn_records(texts, index, tiers, held=()):
    """every function the fill may card: [{path, name, first, last, hash, parts, tier}]; a held file (its path) or a held
    function (a (path, name) pair) gives none; a SOURCES file keeps its own rule (select), any other skips a file under
    MIN_FILE_LINES and a function under MIN_FUNC_LINES"""
    rules = dict(SOURCES)
    out = []
    for path in [p for p, _r in SOURCES if p in texts] + sorted(p for p in texts if p not in rules):
        if path in held:
            continue
        oid, text = texts[path]
        tier = tiers.get(path, 1)
        if path in rules:
            for name, a, end, src in select(path, text):
                if (path, name) in held:
                    continue
                out.append({'path': path, 'name': name, 'first': a, 'last': end, 'tier': tier,
                            'hash': hashlib.sha1(src.encode('utf-8')).hexdigest()[:12], 'parts': len(parts_of(src))})
            continue
        ent = index.get(oid) or {}
        if int(ent.get('lines') or 0) < MIN_FILE_LINES:
            continue
        for name, a, end, h, nparts in ent.get('fns') or []:
            if end - a + 1 < MIN_FUNC_LINES or SKIP_NAME.search(name) or (path, name) in EXCLUDE or (path, name) in held:
                continue
            out.append({'path': path, 'name': name, 'first': a, 'last': end, 'tier': tier, 'hash': h, 'parts': nparts})
    return out


def pools(st, fns, tpls):
    """{template: {path: [(audited, first line, part, key, fn index)]}} of the parts not carded yet with that template (pure),
    each file's list oldest-unaudited function first"""
    out = {}
    for t in tpls:
        if 'look first at time' in str(t.get('hint') or '').lower():      # the time family is dropped (73 % NONE)
            continue
        suffix = '' if t['id'] == 'T0' else '::' + t['id']
        by = {}
        for fi, f in enumerate(fns):
            for i in range(1, int(f['parts']) + 1):
                k = key_of(f['path'], f['name'], i, f['hash']) + suffix
                if k not in st['seen']:
                    by.setdefault(f['path'], []).append((st['audited'].get('%s::%s' % (f['path'], f['name']), ''), f['first'], i, k, fi))
        for xs in by.values():
            xs.sort()
        if by:
            out[t['id']] = by
    return out


def draw(st, pool, cap, rng, tiers, fns=None):
    """the next `cap` cards (pure but for rng and `pool`, which it empties as it picks): the best class first - a live bucket
    before a retired one, load-bearing before the rest - then a template by Thompson sampling on its wins (each live template
    keeps a FLOOR share) and its bucket by Thompson sampling (a new bucket starts at its template's pooled yield)
    -> [{tpl, path, name, part, key, tier, fi}]"""
    agg, agg_t = st.get('agg') or {}, st.get('agg_t') or {}
    live = [t['id'] for t in live_templates(st) if pool.get(t['id'])]
    picks = []
    if not live or cap <= 0:
        return picks
    floor = max(1, int(round(FLOOR * cap))) if cap >= len(live) else 0
    quota = dict((t, floor) for t in live)

    def klass(t, p):                                     # TRADE-CARDS: a live trade bucket comes before any other
        return (dead(agg.get(bucket_key(tiers.get(p, 1), p, t))), 0 if p in TRADE_SET else 1, tiers.get(p, 1))
    while len(picks) < cap:
        cand = [t for t in live if pool.get(t)]
        if not cand:
            break
        best = {t: min(klass(t, p) for p in pool[t]) for t in cand}
        top = min(best.values())
        cand = [t for t in cand if best[t] == top]
        owed = [t for t in cand if quota.get(t, 0) > 0]
        tid = max(owed or cand, key=lambda t: _draw(rng, agg_t.get(t)))
        quota[tid] = quota.get(tid, 0) - 1
        rate = _mean(agg_t.get(tid))
        a0, b0 = 1.0 + PRIOR_K * rate, 1.0 + PRIOR_K * (1.0 - rate)
        by = pool[tid]
        path = max((p for p in by if klass(tid, p) == top),
                   key=lambda p: _draw(rng, agg.get(bucket_key(tiers.get(p, 1), p, tid)), a0, b0))
        _aud, _first, part, key, fi = by[path].pop(0)
        if not by[path]:
            del by[path]
        if not by:
            del pool[tid]
        picks.append({'tpl': tid, 'path': path, 'part': part, 'key': key, 'tier': tiers.get(path, 1), 'fi': fi,
                      'name': fns[fi]['name'] if fns is not None else key.split('::')[1]})
    return picks


def card_of(texts, f, part, tpl, key):
    """the card dict post_card takes, for one part of one function (pure)"""
    lines = re.split(r'\r\n|\n|\r', texts[f['path']][1])
    src = '\n'.join(lines[f['first'] - 1:f['last']])
    ps = parts_of(src)
    off, plines = ps[min(part, len(ps)) - 1]
    return {'path': f['path'], 'name': f['name'], 'part': part, 'n': len(ps), 'hash': f['hash'], 'key': key, 'tpl': tpl,
            'tier': f['tier'], 'row': '%s:%s' % (f['path'], f['name']),
            'src': render(f['path'], f['name'], part, len(ps), f['first'] + off, plines)}


def fill_level(floor, rate_per_min, pass_s, cap=FILL_CAP):
    """PHONE-FILL-SPEED: the open cards the fill keeps (pure) = max(floor, rate x (pass seconds + the 120 s refill) x 1.2), capped.
    No measured rate or pass time (None or 0): the floor. A floor above the cap stays the floor (the caller asked for it)."""
    try:
        rate, secs = float(rate_per_min), float(pass_s)
    except (TypeError, ValueError):
        return int(floor)
    if not (math.isfinite(rate) and math.isfinite(secs)) or rate <= 0 or secs <= 0:       # None, 0, NaN, inf, a bad state value: the floor
        return int(floor)
    want = int(math.ceil(rate * (secs + 120.0) / 60.0 * 1.2))
    return int(max(floor, min(want, cap)))


class Beat:
    """a progress line at least every `every` seconds from a loop (pure of the hub; the clock is a seam)"""
    def __init__(self, log, every=BEAT_S, clock=None):
        self.log, self.every, self.clock = log, every, clock or (lambda: time.monotonic())
        self.last = self.clock()

    def __call__(self, msg):
        t = self.clock()
        if t - self.last >= self.every:
            self.last = t
            self.log(msg)


GOAL_OPEN = re.compile(r'JUDGE-AUDIT GOAL:')     # PHONE-FILL-DRY: a goal card's title (goal_title), what the goal fill counts


def open_level(st, now=None, rows=None, stats=None, goal=False):
    """the open phone cards exactly as vitals counts them (loop_v2.open_phone_cards on the board snapshot) plus this source's
    unjudged cards posted after the snapshot was taken (a 120 s fill on a 60 s snapshot would post twice) -> a count, or None"""
    now = time.time() if now is None else now
    stats = {} if stats is None else stats
    try:
        import loop_v2
        if rows is None:
            import board_snapshot
            rows = board_snapshot.rows(statuses=('todo',), max_age_s=loop_v2.PHONE_COUNT_AGE_S, stats=stats)
        if goal:          # PHONE-FILL-DRY (12-10 17:2xZ): the goal level counts goal cards; 76 open layer cards held it at 0 posts
            rows = [r for r in rows if GOAL_OPEN.search(str(r.get('title') or ''))]
        n = loop_v2.open_phone_cards(rows)
    except Exception:                                                   # noqa: BLE001 - an unread board posts nothing
        return None
    if n is None:
        return None
    since = float(stats.get('at_epoch') or 0) if stats.get('source') == 'snapshot' else now
    return n + sum(1 for tid, c in st['cards'].items()
                   if tid not in st['judged'] and (R.epoch(c.get('at')) or 0) >= since - 1.0 and (c.get('goal') or not goal))


FILL_WARM_S = 15.0     # PHONE-FILL-WARM: the window the fill keeps preparing cards AFTER its first card (see fill_cut); PHONE-DRY
                       # 12-10: 60 -> 15, the one-off read is now in the read phase (card_source.open_store), a card takes ~0.1 s
POST_BATCH = 30        # PHONE-DRY: cards prepared, then posted on the hub threads, per round of fill_pass


def fill_cut(deadline, first_at, warm_s=0.0, hard=None):
    """PHONE-FILL-WARM (engine_helper 12-09, row t_2612091257489bd8e9, MEASURED): the monotonic time the fill stops preparing cards (pure).
    The first card of a fresh process builds card_source's one-off word index (35 s unloaded, 85-90 s loaded), so a deadline counted
    from the pass start ended the window right after that card and the last four passes posted 1, 9, 2 and 1 cards (~2.5 a minute)
    against the 17-23 phones' 17+ a minute. The window is therefore the deadline OR warm_s after the first card, whichever is later,
    and never past `hard` (the pass still has its harvest to run inside the job's limit). No deadline: no cut (None)."""
    if not deadline:
        return None
    cut = deadline
    if first_at is not None and warm_s:
        cut = max(cut, first_at + warm_s)
    if hard:
        cut = min(cut, max(hard, deadline))
    return cut


# -- GOAL-CARDS (engine 12-10, row t_2612031345525a339a) --------------------------------------------------------------------------
# The admin 12-10 11:1xZ: "why are the free agents' tasks so short and useless ... a task an agent finishes in under 1 minute".
# MEASURED 11:15Z on the hub: 6,556 judge-audit cards done in 24 h by the three phones, claimed -> done median 51 s (p90 105 s),
# 34 of the last 40 answered NONE, and 329 cards of the last hour made 2 fix rows. One card asked ONE function a fixed checklist.
# A GOAL card is a whole FILE part (whole functions, at most GOAL_S1_MAX characters; a file over that is cut where a top-level
# def or class starts, so the parts cover the whole file), with ONE caller of each of its functions from the pass's blob store
# (S2). The ask is a goal in four steps - every function, the strongest REAL defect, the caller's real input, the failing pytest
# as code - and the judge credits only an answer whose QUOTE is word for word AND whose TEST calls a function defined in that
# part with an argument. The draw learns on wins per CARD-HOUR (the hub's claimed -> done seconds of each judged card), by
# Thompson sampling from Gamma(0.5 + PRIOR_H x the pooled rate + wins, PRIOR_H + hours). The fill keeps GOAL_PER_SEAT open goal
# cards per awake phone seat (the seat count phone_idle_alarm reads each tick) plus GOAL_SPARE, never more than --fill.
GOAL_MODE = True               # the phone_fill pass posts GOAL cards; --functions (or GOAL_MODE False) keeps the old function cards
GOAL_ID = 'G1'
GOAL_S1_MAX = 28000            # a part's source: CS.BRIEF_MAX 45,000 leaves ~15,000 for the head and the callers (S2)
GOAL_S2_FNS = 40               # the functions of a part whose caller S2 shows (one caller each, while the room lasts)
GOAL_WORDS = 1500
GOAL_PER_SEAT = 1
NC_FLOOR_S = 25.0     # NC-BUDGET: the NONE-CHECK asks get at least this many seconds of a pass (none_check.run deadline)
GOAL_D = 6            # a goal card's true difficulty (the phone seats are rated 7 since 12-10 11:50Z; the app takes a card by its
                      # RSI-CARD title, never by the [D] prefix)
GOAL_SPARE = 2
GOAL_SEATS_DEFAULT = 23        # the phone seats at work 12-10 10:40-11:13Z (phone_idle_alarm), when no fresh count is on disk
GOAL_SEATS_AGE_S = 1800
PRIOR_H = 1.0                  # a new goal bucket starts with this many pseudo-hours at the pooled wins-per-hour
SEATS_FROM = os.path.join(HOME, 'B4L', 'agents', 'engine', 'phone_idle_alarm.json')   # {"seats": [total, epoch]}
GOAL_ASK = ('find the most serious REAL defect in this file part and prove it with a pytest that fails on the code today')
GOAL_TEMPLATE = {'id': GOAL_ID, 'form': 'goal', 'ask': GOAL_ASK, 'hint': '', 'parent': '', 'born': '', 'retired': ''}
FORMS['goal'] = ('FUNCTION: <the name of the function with the defect>\n'
                 'ANSWER: one line: the defect and the real input that breaks it; or NONE (only after STEP 1 covers every function)\n'
                 'INPUT: <the argument values> FROM: <the caller line in S2 that passes them, or the data the file reads>\n'
                 'TEST: a pytest function (def test_...) inside a ``` block: it imports the function, calls it with that input and '
                 'asserts what a correct function returns, so it FAILS on the code today')
_TOP_RX = re.compile(r'(?:@|def |async def |class )')
_GOAL_PARTS = {}               # blob id -> its parts (a blob never changes)


def goal_parts(text, size=None):
    """[(first, last)]: 1-based line ranges that cover the whole file (pure), cut only where a top-level def or class (or its first
    decorator) starts, each at most `size` characters (a line counts its length + 2: the + and the newline); a block alone over
    `size` (one huge function) is cut at a line"""
    size = size or GOAL_S1_MAX
    lines = re.split(r'\r\n|\n|\r', str(text or ''))
    if lines and lines[-1] == '':
        lines = lines[:-1]
    n = len(lines)
    if not n:
        return []
    starts, prev_dec = [], False
    for i, ln in enumerate(lines, 1):
        if _TOP_RX.match(ln):
            if not prev_dec and i > 1:
                starts.append(i)
            prev_dec = ln.startswith('@')
        elif ln.strip() and not ln[:1].isspace() and not ln.startswith('#'):
            prev_dec = False
    cum = [0]
    for ln in lines:
        cum.append(cum[-1] + len(ln) + 2)
    cuts, out, a, k = starts + [n + 1], [], 1, 0
    while a <= n:
        while k < len(cuts) and cuts[k] <= a:
            k += 1
        best = None
        j = k
        while j < len(cuts) and cum[cuts[j] - 1] - cum[a - 1] <= size:
            best = cuts[j]
            j += 1
        if best is None:                                   # one block over size: cut it at a line
            b = a + 1
            while b <= n and cum[b] - cum[a - 1] <= size:
                b += 1
            best = b
        out.append((a, best - 1))
        a = best
    return out


def goal_key(path, part, oid):
    return 'GOAL::%s::%d::%s' % (path, part, str(oid)[:12])


def goal_records(texts, index, tiers, held=()):
    """every file the goal fill may card (pure): [{path, name, tier, hash, oid, parts, ranges}]; a held file, a file under
    MIN_FILE_LINES lines and a file with no function or class give none"""
    out = []
    for path in sorted(texts):
        if path in held:
            continue
        oid, text = texts[path]
        ent = index.get(oid) or {}
        if int(ent.get('lines') or 0) < MIN_FILE_LINES:
            continue
        if not ent.get('fns') and not re.search(r'(?m)^class ', str(text or '')):
            continue
        ranges = _GOAL_PARTS.get(oid)
        if ranges is None:
            ranges = _GOAL_PARTS[oid] = goal_parts(text)
        if ranges:
            out.append({'path': path, 'name': 'GOAL', 'tier': tiers.get(path, 1), 'hash': str(oid)[:12], 'oid': oid,
                        'parts': len(ranges), 'ranges': ranges})
    return out


def goal_pool(st, recs):
    """{path: [(audited, part, key, rec index)]} of the goal parts not carded yet (pure), oldest-audited file first"""
    by = {}
    for ri, r in enumerate(recs):
        aud = st['audited'].get('%s::GOAL' % r['path'], '')
        for i in range(1, int(r['parts']) + 1):
            k = goal_key(r['path'], i, r['oid'])
            if k not in st['seen']:
                by.setdefault(r['path'], []).append((aud, i, k, ri))
    for xs in by.values():
        xs.sort()
    return by


def goal_renew(st):
    """every goal part was carded: the parts whose card is judged (or gone) may be carded again -> how many keys were freed"""
    free = [k for k, v in st['seen'].items() if k.startswith('GOAL::') and str(v).startswith('t_')
            and (v in st['judged'] or v not in st['cards'])]
    for k in free:
        del st['seen'][k]
    return len(free)


def _hours(a):
    return max(0.0, float((a or {}).get('secs') or 0)) / 3600.0


def _draw_rate(rng, a, r0):
    """one Thompson draw of a bucket's wins per card-hour: Gamma(0.5 + PRIOR_H x r0 + wins, rate PRIOR_H + hours)"""
    w = max(0, int((a or {}).get('win') or 0))
    return rng.gammavariate(0.5 + PRIOR_H * r0 + w, 1.0 / (PRIOR_H + _hours(a)))


def draw_goals(st, pool, cap, rng, tiers):
    """the next `cap` goal cards (pure but for rng and `pool`, which it empties): the best class first - a live bucket before a
    retired one, the money path first, load-bearing before the rest - then the file by Thompson sampling on its wins per
    card-hour -> [{tpl, path, part, key, tier, fi, name}]"""
    agg = st.get('agg') or {}
    pooled = (st.get('agg_t') or {}).get(GOAL_ID) or {}
    r0 = (int(pooled.get('win') or 0) + 1.0) / (_hours(pooled) + 1.0)

    def klass(p):
        return (dead(agg.get(bucket_key(tiers.get(p, 1), p, GOAL_ID))), 0 if p in TRADE_SET else 1, tiers.get(p, 1))
    picks = []
    while len(picks) < cap and pool:
        ks = {p: klass(p) for p in pool}
        top = min(ks.values())
        path = max((p for p in pool if ks[p] == top),
                   key=lambda p: _draw_rate(rng, agg.get(bucket_key(tiers.get(p, 1), p, GOAL_ID)), r0))
        _aud, part, key, ri = pool[path].pop(0)
        if not pool[path]:
            del pool[path]
        picks.append({'tpl': GOAL_ID, 'path': path, 'part': part, 'key': key, 'tier': tiers.get(path, 1), 'fi': ri, 'name': 'GOAL'})
    return picks


_DEF_NAME_RX = re.compile(r'(?m)^[ \t]*(?:async[ \t]+)?def[ \t]+([A-Za-z_]\w*)')
_ANY_NAME_RX = re.compile(r'(?m)^\+?[ \t]*(?:(?:async[ \t]+)?def|class)[ \t]+([A-Za-z_]\w*)')


def goal_card_of(texts, r, part, key):
    """the card dict post_card takes, for one goal part of one file (pure)"""
    lines = re.split(r'\r\n|\n|\r', texts[r['path']][1])
    a, b = r['ranges'][min(part, len(r['ranges'])) - 1]
    plines = lines[a - 1:b]
    body = '\n'.join(plines)
    top = [m.group(1) for m in re.finditer(r'(?m)^(?:async[ \t]+)?def[ \t]+([A-Za-z_]\w*)', body)]
    return {'path': r['path'], 'name': 'GOAL', 'part': part, 'n': r['parts'], 'hash': r['hash'], 'key': key, 'tpl': GOAL_ID,
            'tier': r['tier'], 'row': '%s:GOAL%d' % (r['path'], part), 'goal': True, 'first': a, 'last': b, 'fns': top,
            'names': sorted(set(_DEF_NAME_RX.findall(body)) | set(re.findall(r'(?m)^[ \t]*class[ \t]+([A-Za-z_]\w*)', body))),
            'src': '=== FILE %s part %d of %d lines %d-%d ===\n' % (r['path'], part, r['parts'], a, b)
                   + '\n'.join('+' + ln for ln in plines) + '\n'}


def goal_body(c, sha=None, extra=''):
    """the GOAL brief a seat answers: the steps, the answer form and the file part (S1) last, S2 (callers) after it"""
    trade = c.get('path') in TRADE_SET
    mod = os.path.splitext(os.path.basename(c['path']))[0]
    where = os.path.dirname(c['path']) or '.'
    fns = c.get('fns') or c.get('names') or []
    why = ('WHY: this file is part of the simulator that decides which trading configs go live: a defect here sends a losing '
           'config live or keeps a winning one out.\n\n' if trade else
           'WHY: engine leads a fleet of AI agents, and this file is code they run every day. Nobody re-reads old code, so a real '
           'defect here is fixed only if you find it.\n\n')
    text = (
        '# JUDGE-AUDIT-GOAL (%s part %d of %d)\n\n'
        '%s'
        'THIS CARD IS A GOAL, not a quick check: take the time it needs (15 to 60 minutes of careful work is expected).\n\n'
        'THE GOAL: %s.\n\n'
        'WORK IN THESE STEPS:\n'
        'STEP 1 - for EVERY function in S1 (%s), one line: what it promises, and the inputs its callers really pass (S2 shows one '
        'caller of each function that has one).\n'
        'STEP 2 - choose the ONE defect you can prove: a wrong result, a crash, a lost or wrong value, for an input this repo '
        'really produces (a caller line in S2, or data the file itself reads).%s\n'
        'STEP 3 - write the pytest: import the function the way the repo tests do (sys.path.insert(0, "%s"); from %s import '
        '<function>), call it with that input, and assert what a correct function returns, so the test FAILS on the code today.\n'
        'STEP 4 - re-read your test against S1 line by line (the names, the arguments, the import, the expected value) and fix it '
        'before you answer.\n\n'
        'HOW TO READ: every line of S1 begins with +; the "=== FILE" line names the file and the lines. Quote a line WITHOUT the '
        'leading +.\n\n'
        '%s\n\n'
        'ANSWER IN THIS FORM (plain text, under %d words):\n'
        'STEP 1: <one line per function>\n'
        '%s\n'
        'QUOTE: S1 | <the line where it goes wrong, copied word for word from S1 without the leading +; at least 8 words or 40 '
        'characters>\n'
        'RULE: an answer earns nothing without a QUOTE that is word for word in S1 AND a TEST that calls a function of S1 with an '
        'input. NONE is a good answer only after STEP 1 covers every function.\n\n'
        '---- SOURCE TEXT S1 (%s part %d of %d) ----\n' % (
            c['path'], c['part'], c['n'], why, GOAL_ASK, ', '.join(fns[:60]) or 'the code below',
            (' ' + TRADE_HINT) if trade else '', where, mod, REAL_ONLY, GOAL_WORDS, FORMS['goal'],
            c['path'], c['part'], c['n']) + c['src'])
    text = CS.assemble(text, extra, full=False)
    if not any(w in text.lower() for w in R.REPO_WORDS):
        return CS.finalize(text, sha)
    import lead_mastery as LM
    return CS.finalize(LM.phone_safe(text), sha)


def goal_extra(c, room):
    """(sha, S2): one caller of each function of the part, from other places than the part itself, inside `room` characters;
    fail-soft ('' on any read that fails)"""
    try:
        gd = CS.gitdir()
        sha = CS.head_sha(gd, REF)
        if sha == 'unknown':
            return sha, ''
        head = '---- SOURCE TEXT S2 (callers of the functions in S1) ----\n'
        blocks, used = [], len(head)
        for name in (c.get('fns') or [])[:GOAL_S2_FNS]:
            for it in CS.call_sites(gd, REF, name, c['path'], (c['first'], c['last']), n=1):
                if CS.KEY_RX.search('\n'.join(it[3])):
                    continue                              # a key-shaped line never reaches a free model
                blk = CS._block('call site of', name, [it], True)
                if used + len(blk) <= room:
                    blocks.append(blk)
                    used += len(blk)
        return sha, (head + ''.join(blocks)) if blocks else ''
    except Exception:                                     # noqa: BLE001 - a card without its callers still goes out
        return None, ''


def goal_names(brief):
    """the def and class names of a goal card's S1, read from its brief (pure)"""
    return set(_ANY_NAME_RX.findall(CS.sources_plain(brief).get('S1', '') or ''))


def goal_call(test, names):
    """the first function of `names` the test calls with at least one argument (a real input), or '' (pure)"""
    try:
        tree = ast.parse(str(test or ''))
    except (SyntaxError, ValueError):
        return ''
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and (n.args or n.keywords):
            f = n.func
            nm = f.id if isinstance(f, ast.Name) else (f.attr if isinstance(f, ast.Attribute) else '')
            if nm and nm in names:
                return nm
    return ''


def read_seats(path=None, now=None):
    """the phone seats phone_idle_alarm counted at its last tick, or GOAL_SEATS_DEFAULT when that count is missing or old"""
    now = time.time() if now is None else now
    try:
        with open(path or SEATS_FROM, encoding='utf-8') as f:
            total, at = (json.load(f).get('seats') or [0, 0])[:2]
        if int(total) > 0 and 0 <= now - float(at) <= GOAL_SEATS_AGE_S:
            return int(total)
    except (OSError, ValueError, TypeError, AttributeError):
        pass
    return GOAL_SEATS_DEFAULT


def goal_level(fill, seats):
    """the open goal cards the fill keeps (pure): GOAL_PER_SEAT per awake seat + GOAL_SPARE, never over `fill`"""
    want = max(1, int(seats or 0)) * GOAL_PER_SEAT + GOAL_SPARE
    return min(int(fill), want) if fill else want


def card_secs(task):
    """a judged card's model time on the hub (pure): claimed -> done (else its last update) in seconds, or None"""
    a = R.epoch((task or {}).get('claimed_at'))
    b = R.epoch((task or {}).get('done_at') or (task or {}).get('updated_at'))
    return (b - a) if (a is not None and b is not None and b >= a) else None



def fill_pass(st, h, texts, fns, now, level=FILL_LEVEL, cap=None, dry=False, log=print, count=None, rng=None, tiers=None,
              deadline=None, warm_s=0.0, hard=None, goal=False, floor=0):
    """PHONE-FILL: post up to `level` - open cards (never more than `cap`), drawn by draw() -> (cards posted or would-be, the
    open count, the keys); nothing when the level is met or the open count cannot be read.
    SEATS-FIRST (engine 12-10): the gain feed's share (cap) never holds the open cards under floor (one a seat): a GAIN goal
    posted in the last 15 min made the share 0 while every seat sat idle"""
    open_n = open_level(st, now, goal=goal) if count is None else count()
    if open_n is None:
        log('judge_audit_cards: the open phone cards cannot be counted: nothing posts')
        return 0, None
    want = max(0, min(level if cap is None else max(cap, floor - open_n), level - open_n))
    if not want:
        return 0, open_n
    tiers = tiers if tiers is not None else {f['path']: f['tier'] for f in fns}
    if goal:                                                          # GOAL-CARDS: a whole file part a card
        pool = goal_pool(st, fns)
        if not pool and fns:
            log('judge_audit_cards: every goal part was carded: %d part(s) may be carded again' % goal_renew(st))
            pool = goal_pool(st, fns)
        drawn = iter(draw_goals(st, pool, want + 10, rng or random.Random(), tiers))

        def make(p):
            return goal_card_of(texts, fns[p['fi']], p['part'], p['key'])
    else:
        pool = pools(st, fns, live_templates(st))
        if not pool and fns:                                          # every function carded with every live template
            renew(st, now, log=log)
            pool = pools(st, fns, live_templates(st))
        drawn = iter(draw(st, pool, want + 10, rng or random.Random(), tiers, fns))     # a few spare: a held part is skipped

        def make(p):
            return card_of(texts, fns[p['fi']], p['part'], p['tpl'], p['key'])
    made = 0
    if dry:
        for p in drawn:
            if made >= want or (deadline and made and time.monotonic() > deadline):
                break
            if post_card(st, h, make(p), now, dry=True, log=log):
                made += 1
        return made, open_n
    beat = Beat(log)
    first_at = None
    # PHONE-FILL-DRY (row t_26121016545033fade, 12-10): the seats' floor - one goal card per awake seat, minus the open ones -
    # posts whatever the pass clock says; a read of 82-109 s on the loaded laptop spent the 50 s budget before the first card
    # and every pass posted 0 while the board held no free phone card and the phones sat idle
    must = max(0, min(want, int(floor or 0) - int(open_n or 0)))

    def over(pending=0):                     # PASS-FAST: out of time -> post what is ready (PHONE-FILL-WARM: counted from the first card)
        if made + pending < must:
            return False
        cut = fill_cut(deadline, first_at, warm_s, hard)
        return bool(cut and time.monotonic() > cut)
    while made < want and not over():
        # JOB-LOAD-TRUTH: a batch is numbered in order, sent on a few threads, recorded in order
        batch = list(itertools.islice(drawn, min(want - made, POST_BATCH)))     # PHONE-DRY: a batch reaches the phones while the next is made
        if not batch:
            break
        jobs = []
        for p in batch:                      # one card at a time: a line every 45 s however slow a card's source is
            if jobs and over(len(jobs)):
                break                        # PASS-FAST: the cards prepared so far go out; the rest are drawn next pass
            j = post_prepare(st, make(p), log=log)
            if first_at is None:
                first_at = time.monotonic()  # PHONE-FILL-WARM: the one-off index of this process is in; the window counts from here
            if isinstance(j, dict):
                jobs.append(j)
            beat('judge_audit_cards: preparing card %d of %d' % (made + len(jobs), want))
        err = None
        for job, tid in zip(jobs, par(lambda j: post_send(h, j), jobs, stop_on_error=True)):
            if isinstance(tid, Exception):
                err = err or (None if isinstance(tid, Skipped) else tid)
                continue                     # a post the hub refused ends the pass AFTER the ones that went through are in the state
            made += bool(post_record(st, job, tid, now, log=log))
            beat('judge_audit_cards: posted %d of %d' % (made, want))
        if err:
            raise err
    return made, open_n


# the fix rows (engine's addendum 13:47Z: 42 credited, 0 landed fixes - every find must end in a landed fix or a refuted note)
def find_keys(path, name, tag, quote):
    """the keys a find is deduped by (pure): the same function with the same letter or template, or the same line
    (the quote keeps its case: lowercasing it collapsed case-distinct source lines into one key)"""
    q = ' '.join(str(quote or '').split())
    return ['fn|%s|%s|%s' % (path, name, tag)] + (['q|%s|%s' % (path, q)] if q else [])


def seed_known(st, h, log=print):
    """the finds known before AUDIT-FIX (seeded ONCE): every JUDGE-AUDIT note on the standing row and every find already noted;
    none becomes a fix row (engine 13:47Z: several restate issues fixed before) -> True once seeded"""
    if isinstance(st.get('known'), dict):
        return True
    known, rid = {}, st.get('standing') or ''
    if rid:
        try:
            t = (h.call('/api/v2/tasks/' + rid) or {}).get('task') or {}
        except Exception as e:                                          # noqa: BLE001 - unread: seeded next pass, nothing filed
            log('judge_audit_cards: the standing row %s is unread (%s): no fix row this pass' % (rid, type(e).__name__))
            return False
        for ev in t.get('events') or []:
            for ln in str(((ev or {}).get('data') or {}).get('note') or '').splitlines():
                m = NOTE_RX.search(ln)
                if m:
                    for k in find_keys(m.group(1), m.group(2), m.group(3), m.group(5)):
                        known[k] = rid
    for _tid, j in st['judged'].items():
        if j.get('credited') and j.get('audit') and j.get('noted') and not j.get('refuted'):
            j.setdefault('filed', 'known: noted on the standing row before AUDIT-FIX')
    st['known'] = known
    return True


def survivors(st):
    """the finds that survived their refute card and are not filed yet (pure) -> [(card id, judged entry)]"""
    import lead_mastery as LM
    return [(tid, j) for tid, j in st['judged'].items()
            if j.get('credited') and j.get('audit') and j.get('noted') and not j.get('refuted') and not j.get('filed')
            and not LM.AIM_NOTHING.match(str(j.get('defect') or ''))]       # JUDGE-NONE: judged before the fix, never filed


def find_of(st, tid, j):
    """a survived find from its judged entry (pure; an entry from before the fields is read off its note)"""
    m = NOTE_RX.search(str(j.get('note') or ''))
    path, _c, name = str(j.get('audit') or '').partition(':')
    c = st['cards'].get(tid) or {'path': path, 'tpl': j.get('tpl')}
    return {'tid': tid, 'path': path, 'name': name, 'tag': j.get('tag') or (m.group(3) if m else '?'),
            'defect': str(j.get('defect') or (m.group(4) if m else '')), 'quote': str(j.get('quote') or (m.group(5) if m else '')),
            'test': str(j.get('test') or ''), 'bucket': bucket_of(c), 'tpl': c.get('tpl') or 'T0'}


def fix_brief(path, finds):
    test = ('tools/test_%s' % os.path.basename(path)) if path.startswith('tools/') else 'the test file of %s' % path
    trade = path in TRADE_SET
    items = []
    for i, f in enumerate(finds, 1):
        s = '%d. %s (%s): %s\n   QUOTE: %s' % (i, f['name'], f['tag'], f['defect'], f['quote'])
        if f['test']:
            s += "\n   THE SEAT'S FAILING TEST (run it red first; correct it if it is wrong):\n```python\n%s\n```" % f['test']
        if f.get('qr'):                               # QUALITY-FIXES: the review row and its artifact, so the fix seat can read the whole answer
            s += '\n   FROM: %s (%s, reviewed at %s)' % (f.get('row') or '?', f.get('ref') or '?', str(f.get('sha') or '')[:12])
        items.append(s)
    return ('# AUDIT-FIX %s: %d findings\n\n'
            'WHY: phone seats read each function of the engine\'s code against a question; each finding below was credited by the '
            'code judge (its QUOTE is word for word in the function on master) and a second seat did not refute it. Every '
            'finding ends in a landed fix or a refuted note, never in a pile of notes.\n\n'
            '%s'
            'THE FINDINGS:\n%s\n\n'
            'DONE WHEN: each finding is FIXED (a test that fails before the fix and passes after it, in %s; the branch READY for '
            'the lander) or REFUTED on this row with one note "REFUTED <n>: <why it is not a defect>, <file:line>". Read the whole '
            'function on master first: a finding may already be fixed.\n\n%s'
            'FILES: %s, %s.\n'
            'CHECK: python -X utf8 -B -m pytest -q %s\n' % (
                path, len(finds), TRADE_TAGS if trade else JUDGE_TAGS, '\n'.join(items), test, TRADE_DONE if trade else '',
                path, test, test))


JUDGE_TAGS = ('TAGS: (a) dependent samples treated as independent, (b) many candidates against one bar without counting the looks, '
              '(c) data from after the decision time, (d) failed runs, accounts or days dropped before scoring; T<n> is a question '
              'template of tools/judge_audit_cards.py (the defect line says what is wrong).\n\n')
TRADE_TAGS = ('TAGS (TRADE-CARDS, the money path): (a) a price or value the bot could not know at that moment, (b) a fill the venue '
              'would not give, (c) a step that differs from the live bot, (d) money booked wrong; T<n> is a question template of '
              'tools/judge_audit_cards.py (the defect line says what is wrong).\n\n')
TRADE_DONE = ('MONEY PATH: this file decides which configs go live. A fix moves backtest results, so its READY note names the '
              'cells it moves: one sweep or backtest cell run before and after the fix on real candles (B4L_CANDLE_DIR), with the '
              'two numbers. A finding about live behaviour (c) is checked against the live code\'s own line, never assumed.\n\n')


# -- QUALITY-FIXES: a done QUALITY-REVIEW answer feeds the same fix rows ---------------------------------------------------------

def qr_ref(item, row_path):
    """(path, line) a finding block names: an explicit path:line, else the line in the reviewed file (pure)"""
    m = QR_REF.search(str(item or ''))
    if not m:
        return '', 0
    if m.group(1):
        return m.group(1), int(m.group(2))
    return row_path, int(m.group(3) or m.group(4))


def qr_items(text):
    """the High/Medium item lines of a review answer (a list line, a table row, or a bare 'High:' header) that carry a line
    reference (pure); a bare header whose ref sits on the next line takes that line. A verdict-only line ('0 High, 2
    Medium' in either word order, or 'High: 1' / 'Medium: 2' split over lines) is not an item, and a prose word
    ('High-level summary') is not a severity."""
    items, lines = [], str(text or '').splitlines()
    for i, ln in enumerate(lines):
        s = ln.strip()
        if not s or not QR_SEV.search(s):
            continue
        if QR_COUNT.match(s) or QR_VERDICT.search(s):  # a verdict count (same line or split over lines), not a finding
            continue
        item = s
        if not QR_REF.search(item) and (QR_HEADER.match(s) or QR_FIND_HEAD.search(s)):
            # a finding header ('High:' alone, '## Finding 1 (Medium)') may hold its file:line on the next line;
            # a prose assessment ('High risk overall') adopts nothing
            nxt = next((x.strip() for x in lines[i + 1:i + 4] if x.strip()), '')
            if nxt and QR_REF.search(nxt):
                item = s + ' ' + nxt
        if QR_REF.search(item):
            items.append(item)
    return items


def qr_source(sha, path, line):
    """the source line at (sha, path, line), or None when that sha/file/line does not exist in this checkout (fail closed)"""
    try:
        r = subprocess.run(['git', '-C', REPO, 'show', '%s:%s' % (sha, path)], capture_output=True, text=True,
                           encoding='utf-8', errors='replace', timeout=60)
    except (OSError, subprocess.SubprocessError):
        return None
    if r.returncode:
        return None
    rows = r.stdout.splitlines()
    return (rows[line - 1].strip() or None) if 0 < line <= len(rows) else None


def qr_sha(text):
    """the reviewed sha an answer names ('' when none): 'at origin/master <sha>', '@ <sha>', 'origin/master <sha>', a full sha"""
    for rx in (r'@\s+(?:(?:origin/)?master\s+)?([0-9a-f]{7,40})\b', r'\b(?:at|@)\s+(?:origin/)?master\s+([0-9a-f]{7,40})\b', r'\borigin/master\s+([0-9a-f]{7,40})\b',
               r'\bsha\s*[:=]\s*([0-9a-f]{7,40})\b', r'\b([0-9a-f]{40})\b'):
        m = re.search(rx, str(text or ''), re.I)
        if m:
            return m.group(1)
    return ''


def quality_finds(st, h, log=print, dry=False, cap=QR_MAX):
    """a done QUALITY-REVIEW answer's High/Medium items that name a file:line existing at the reviewed sha -> finds for
    file_fixes, one row per file, without a refute card (engine 12-07, t_261207100750dc1c6d). Each parsed answer is kept in
    st['qrows'] (once); its finds wait in st['qfinds'] until a fix row takes them, so a failed filing never loses one."""
    try:
        raw = h.call('/api/v2/tasks?status=done&q=QUALITY-REVIEW&limit=1000') or {}
    except Exception as e:                                              # noqa: BLE001 - an unread board files nothing
        log('judge_audit_cards: QUALITY-REVIEW rows unread (%s): no quality find this pass' % type(e).__name__)
        return []
    rows = [r for r in (raw.get('tasks') or [])
            if isinstance(r, dict) and r.get('id') and str(r.get('status') or 'done') == 'done'
            and QR_RX.search(str(r.get('title') or ''))]
    rows.sort(key=lambda r: str(r.get('done_at') or r.get('updated_at') or ''), reverse=True)
    qrows = st.setdefault('qrows', {})
    queue = st.setdefault('qfinds', [])
    qretry = st.setdefault('qretry', {})
    got, n = [], 0
    for r in rows:
        if n >= cap:
            break
        rid = str(r['id'])
        if rid in qrows and not dry:
            continue
        try:
            t = (h.call('/api/v2/tasks/' + rid) or {}).get('task') or {}
        except Exception as e:                                          # noqa: BLE001 - read next pass
            log('judge_audit_cards: QUALITY-REVIEW %s unread (%s)' % (rid, type(e).__name__))
            continue
        n += 1
        title = str(r.get('title') or t.get('title') or '')
        fm = re.search(r'review of\s+(\S+)', title)
        row_path = fm.group(1).rstrip('.,;') if fm else ''
        if not row_path:                  # a review card may name its file in the slug itself ('QUALITY-REVIEW tools/x.py:')
            cm = re.search(r'\bQUALITY-REVIEW\s+([^\s:]+):', title)
            cand = cm.group(1) if cm else ''
            row_path = cand if ('/' in cand or '.' in cand) else ''
        if not row_path:                  # QR-REVIEW-ONLY: a meta row that only names QUALITY-REVIEW is not a review answer
            qrows[rid] = {'at': R.now_iso(), 'file': '', 'sha': '', 'n': 0, 'skipped': 0, 'why': 'not a review card'}
            log('judge_audit_cards: QUALITY-REVIEW %s skipped: its title names no `review of <file>` (not a review answer)'
                % rid)
            continue
        notes = [str(((ev or {}).get('data') or {}).get('note') or '') for ev in (t.get('events') or [])]
        ans = '\n'.join(x for x in notes if x)
        if not ans:
            log('judge_audit_cards: QUALITY-REVIEW %s has no answer note yet: retried next pass, not parsed' % rid)
            continue
        rel = ''
        for ln in ans.splitlines():                    # the answer's own line; '<artifact rel>' and 'READY-TEXT note' in the brief are skipped
            rm = re.search(r'READY-TEXT\s+(\S+)', ln)
            if rm:
                cand = rm.group(1).strip('`')
                if (cand and '<' not in cand and '>' not in cand and '/' in cand
                        and '.' in cand.rsplit('/', 1)[-1]):
                    rel = cand                    # the LAST rel-shaped token: the brief comes before the answer
        if rel:
            try:
                body = str((h.call('/api/artifacts/read?rel=' + rel) or {}).get('body') or '')
            except Exception as e:                                      # noqa: BLE001 - do not mark it parsed: retry
                ntry = int(qretry.get(rid) or 0) + 1
                qretry[rid] = ntry
                if ntry < QR_RETRY_MAX:
                    log('judge_audit_cards: QUALITY-REVIEW %s artifact %s unread (%s): retried next pass (%d of %d)'
                        % (rid, rel, type(e).__name__, ntry, QR_RETRY_MAX))
                    continue
                log('judge_audit_cards: QUALITY-REVIEW %s artifact %s unread after %d tries (%s): the note alone is parsed, '
                    'the artifact is LOST' % (rid, rel, ntry, type(e).__name__))
            else:
                ans += '\n' + body
        sha = qr_sha(ans)
        finds, skipped = [], 0
        if sha:
            for item in qr_items(ans):
                path, line = qr_ref(item, row_path)
                src = qr_source(sha, path, line) if path and line else None
                if src is None:
                    skipped += 1
                    continue
                finds.append({'tid': rid, 'row': rid, 'ref': rel, 'sha': sha, 'path': path, 'line': line,
                              'name': 'L%d' % line, 'tag': 'QR', 'defect': ' '.join(item.split())[:400],
                              'quote': src[:300], 'test': '', 'bucket': ('qr', path, 'Q0'), 'tpl': 'Q0', 'qr': True})
        qrows[rid] = {'at': R.now_iso(), 'file': row_path, 'sha': sha, 'n': len(finds), 'skipped': skipped}
        qretry.pop(rid, None)                      # read now: a later failure on the same row starts at 1 again
        queue.extend(finds)
        got += finds
        log('judge_audit_cards: QUALITY-REVIEW %s %s: %d find(s), %d skipped%s'
            % (rid, row_path or '?', len(finds), skipped, '' if sha else ' (no reviewed sha)'))
    if dry and got:
        seen, by = set(), {}
        for f in got:                                  # the same line parsed from the note and its artifact is ONE finding
            ks = find_keys(f['path'], f['name'], f['tag'], f['quote'])
            if any(k in seen for k in ks):
                continue
            seen.update(ks)
            by.setdefault(f['path'], []).append(f)
        log('judge_audit_cards: QUALITY-FIXES would file %d row(s) for %d unique finding(s) in %d file(s):'
            % (len(by), sum(len(v) for v in by.values()), len(by)))
        for path, fs in sorted(by.items()):
            log('  %s: %d finding(s) -> %s' % (path, len(fs), FIX_TITLE % (path, len(fs))))
    return got


OPEN_STATUSES = ('todo', 'claimed', 'running', 'blocked')


def hub_open_row(h, rel, q=None):
    """the id of an OPEN hub row that already holds this brief_rel, or '' (AUDIT-DUP: the local state alone let a pass that died before
    its save, or two passes at once, file one brief twice; the hub's list has no brief_rel filter, so it is read and filtered here).
    An unreadable hub gives '' - filing goes on as before.
    q (PHONE-DRY, engine 12-10, measured): the words every such row's title carries (the fix row's file path). The hub's own search
    answers each open status in ~0.3 s; without q the whole board is paged (up to 50 pages of 300 rows: 34 s of one 77 s pass)."""
    if not rel:
        return ''
    if q:
        try:
            for s in OPEN_STATUSES:
                after, pages = '', 0
                while pages < 10:
                    raw = h.call('/api/v2/tasks?status=%s&q=%s&limit=300%s' % (s, urllib.parse.quote(str(q)),
                                                                             ('&after=' + after) if after else '')) or {}
                    rows = (raw.get('tasks') if isinstance(raw, dict) else raw) or []
                    for t in rows:
                        if isinstance(t, dict) and t.get('brief_rel') == rel and str(t.get('status') or 'todo') not in CLOSED and t.get('id') is not None:
                            return str(t['id'])
                    after = str(raw.get('next') or '') if isinstance(raw, dict) else ''
                    pages += 1
                    if not after or not rows:
                        break
        except Exception:                                        # noqa: BLE001
            return ''
        return ''
    try:
        after, pages = '', 0
        while pages < 50:                   # PAGE-CAP: bounded, but past the old 5 pages - a match deeper in the board is found, not double-filed
            raw = h.call('/api/v2/tasks?limit=300' + ('&after=' + after if after else '')) or {}
            rows = (raw.get('tasks') if isinstance(raw, dict) else raw) or []
            for t in rows:
                if isinstance(t, dict) and t.get('brief_rel') == rel and str(t.get('status') or 'todo') not in CLOSED and t.get('id') is not None:
                    return str(t['id'])
            after = str(raw.get('next') or '') if isinstance(raw, dict) else ''
            pages += 1
            if not after or not rows:
                break
    except Exception:                                            # noqa: BLE001
        return ''
    return ''


def open_fix_row(st, path):
    rows = [(str(r.get('at') or ''), rid) for rid, r in (st.get('fixrows') or {}).items()
            if r.get('file') == path and str(r.get('status') or 'todo') not in CLOSED]
    return max(rows)[1] if rows else ''


def _squeeze(s):
    """the text with every whitespace run folded to one space (pure)"""
    return ' '.join(str(s or '').split())


def ready_ref(task):
    """the ref a task's READY names (its sha, else its branch), or '' when it has no usable READY (pure):
    a READY marked not ok never suppresses a finding"""
    r = task.get('ready') if isinstance(task, dict) else None
    if not isinstance(r, dict) or r.get('ok') is False:
        return ''
    return str(r.get('sha') or r.get('branch') or '')


def branch_quote_line(text, quote):
    """the line of `text` carrying `quote` (compared whitespace-squeezed), stripped, or '' when the quote is not
    on the branch at all (pure); a None text (the branch could not be read) gives None"""
    if text is None:
        return None
    q = _squeeze(quote)
    if not q:
        return ''
    for ln in str(text).splitlines():
        if q in _squeeze(ln):
            return ln.strip()
    return ''


def ready_branch_text(h, rid, path, log=print):
    """(ref, text) of `path` at row `rid`'s READY in the bare origin: ('', None) when the row has no READY (the
    findings file as before), (ref, None) or (None, None) when the READY exists but cannot be read (the findings
    are held, never posted blind - posting them is the repeat this guards against)"""
    try:
        resp = h.call('/api/v2/tasks/' + rid)
    except Exception as e:                                              # noqa: BLE001 - unread: held, read next pass
        log('judge_audit_cards: the fix row %s is unread (%s): its findings held this pass' % (rid, type(e).__name__))
        return None, None
    t = resp.get('task') if isinstance(resp, dict) else None
    if t is None:                                                       # empty/missing response: held, never posted blind as no-READY
        log('judge_audit_cards: the fix row %s is unread (empty response): its findings held this pass' % rid)
        return None, None
    ref = ready_ref(t)
    if not ref:
        return '', None
    text = fetch_text(path, ref=ref)
    if text is None:
        log('judge_audit_cards: the ready branch %s of %s has no readable %s: its findings held this pass' % (ref[:12], rid, path))
    return ref, text


def file_fixes(st, h, now, log=print, dry=False):
    """AUDIT-FIX: each find that survived its refute card, and each QUALITY-REVIEW finding, goes to ONE fix row per file - a new
    row, or a note on the file's open one; a known find (on the standing row before, or filed) is never filed again, and
    neither is a find whose quoted line the open row's READY branch has already fixed (AUDIT-REPEAT: the quote is read
    on master, checked on the branch - gone there -> silent, still there -> posted with the branch line)
    -> {'filed', 'known', 'rows'}"""
    out = {'filed': 0, 'known': 0, 'rows': 0}
    if dry or not seed_known(st, h, log=log):
        return out
    quality_finds(st, h, log=log)                       # QUALITY-FIXES: parse the new review answers into st['qfinds']
    known, by = st['known'], {}
    for tid, j in survivors(st):
        f = find_of(st, tid, j)
        ks = find_keys(f['path'], f['name'], f['tag'], f['quote'])
        hit = next((known[k] for k in ks if known.get(k) and (known[k] != 'pending' or k.startswith('q|'))), '')
        if hit:     # a pending QUOTE key is the identical find filed this pass; a pending fn key alone is not (distinct quotes both file)
            j['filed'] = 'known: %s' % hit
            out['known'] += 1
            continue
        for k in ks:
            known[k] = 'pending'
        by.setdefault(f['path'], []).append((j, f))
    for f in list(st.get('qfinds') or []):               # QUALITY-FIXES: the same per-file row, no refute card
        ks = find_keys(f['path'], f['name'], f['tag'], f['quote'])
        hit = next((known[k] for k in ks if known.get(k) and known[k] != 'pending'), '')
        if hit:
            f['filed'] = hit
            st['qfinds'] = [x for x in (st.get('qfinds') or []) if x is not f]
            out['known'] += 1
            continue
        if any(known.get(k) == 'pending' for k in ks):    # already queued by a phone find this pass
            st['qfinds'] = [x for x in (st.get('qfinds') or []) if x is not f]
            out['known'] += 1
            continue
        for k in ks:
            known[k] = 'pending'
        by.setdefault(f['path'], []).append((None, f))
    rows = st.setdefault('fixrows', {})
    n_open = sum(1 for r in rows.values() if str(r.get('status') or 'todo') not in CLOSED)
    held = 0
    for path, items in sorted(by.items(), key=lambda kv: (-len(kv[1]), kv[0])):     # most finds first under the cap
        rid = open_fix_row(st, path)
        finds = [f for _owner, f in items]
        if rid:                                     # AUDIT-REPEAT: ask the row's own READY branch before posting -
            ref, text = ready_branch_text(h, rid, path, log=log)   # a quote fixed there is not posted again
            if ref is None or (ref and text is None):
                for f in finds:
                    for k in find_keys(f['path'], f['name'], f['tag'], f['quote']):
                        if known.get(k) == 'pending':
                            del known[k]
                continue                            # held unread: filed next pass, not posted blind
            if ref:
                kept, shown = [], []
                for owner, f in items:
                    line = branch_quote_line(text, f['quote'])
                    if line:
                        kept.append((owner, f))
                        shown.append(dict(f, quote=line))       # posted with the BRANCH line, not master's
                    elif _squeeze(f['quote']):                  # the quoted line is gone on the branch: fixed
                        if owner is not None:
                            owner['filed'] = 'known: fixed on the ready branch %s (%s)' % (rid, ref[:12])
                        else:
                            f['filed'] = rid
                            st['qfinds'] = [x for x in (st.get('qfinds') or []) if x is not f]
                        for k in find_keys(f['path'], f['name'], f['tag'], f['quote']):
                            known[k] = rid
                        out['known'] += 1
                        log('judge_audit_cards: AUDIT-FIX %s %s: %s (%s) is already fixed on the ready branch %s (%s): not posted'
                            % (rid, path, f['name'], f['tag'], ref[:12], f['quote'][:80]))
                    else:
                        kept.append((owner, f))
                        shown.append(f)
                items, finds = kept, shown
                if not items:
                    continue
        said = '; '.join('%s (%s) %s QUOTE: %s%s' % (f['name'], f['tag'], f['defect'][:240], f['quote'][:240],
                                                     ((' FROM ' + f['row']) if f.get('qr') else ''))
                         for f in finds)
        if not rid and n_open >= FIX_OPEN_MAX:              # FIX-CAP: no new row; the finds wait as survivors
            for f in finds:
                for k in find_keys(f['path'], f['name'], f['tag'], f['quote']):
                    if known.get(k) == 'pending':
                        del known[k]
            held += len(finds)
            continue
        if rid:
            h.call('/api/v2/tasks/%s/update' % rid, {'note': 'AUDIT-FIX +%d finding(s): %s' % (len(finds), said)})
            rows[rid]['n'] = int(rows[rid].get('n') or 0) + len(finds)
        else:
            title = FIX_TITLE % (path, len(finds))
            slug = 'auditfix-%s' % hashlib.sha1(('%s:%s' % (path, ','.join(f['tid'] for f in finds))).encode()).hexdigest()[:14]
            rel = (h.call('/api/artifacts', {'slug': slug, 'type': 'brief', 'ext': 'md', 'history': False, 'title': title,
                                             'body': fix_brief(path, finds)}) or {}).get('rel')
            rid = hub_open_row(h, rel, q=path) or _task_id(h, title, rel, difficulty=2, lane='free', extra={'kind': 'build', 'stale_after_h': 72}) or ''
            if rid:
                n_open += 1
                rows[rid] = {'file': path, 'at': R.now_iso(now), 'n': len(finds), 'status': 'todo', 'finds': []}
                h.call('/api/v2/tasks/%s/update' % rid, {'note': 'AUDIT-FIX %d finding(s): %s' % (len(finds), said)})
        if not rid:
            for f in finds:
                for k in find_keys(f['path'], f['name'], f['tag'], f['quote']):
                    if known.get(k) == 'pending':
                        del known[k]
            log('judge_audit_cards: the hub made no fix row for %s: filed next pass' % path)
            continue
        for owner, f in items:
            if owner is not None:
                owner['filed'] = rid
            for k in find_keys(f['path'], f['name'], f['tag'], f['quote']):
                known[k] = rid
            rows[rid]['finds'].append([f['tid'], f['bucket'], f['tpl']])
            if f.get('qr'):                              # QUALITY-FIXES: it leaves the queue only once a row holds it
                st['qfinds'] = [x for x in (st.get('qfinds') or []) if x is not f]
            else:
                bump_keys(st, f['bucket'], f['tpl'], 'fixed')
        out['filed'] += len(items)
        out['rows'] += 1
        log('judge_audit_cards: AUDIT-FIX %s %s: %d finding(s)' % (rid, path, len(items)))
    if held:
        log('judge_audit_cards: AUDIT-FIX held %d finding(s): %d open fix rows at the cap %d (filed as rows close)'
            % (held, n_open, FIX_OPEN_MAX))
    return out


def refresh_fixrows(st, h, now, log=print):
    """each recent open fix row's status; a row newly done is LANDED for each of its finds' buckets -> the rows landed now"""
    n = 0
    due = [(rid, r) for rid, r in (st.get('fixrows') or {}).items()
           if not (str(r.get('status') or '') in CLOSED or now - (R.epoch(r.get('at')) or now) > FIX_ROWS_TTL_S)]
    # PHONE-DRY: the reads on the pass's hub threads (they were one after another, ~0.3 s each); the state is written here, in order
    for (rid, r), t in zip(due, par(lambda x: (h.call('/api/v2/tasks/' + x[0]) or {}).get('task') or {}, due)):
        if isinstance(t, Exception):                                    # unread: read next pass
            continue
        s = str(t.get('status') or '')
        if not s:
            continue
        r['status'] = s
        if s == 'done':
            r['done_at'] = R.now_iso(now)
            n += 1
            for _tid, bk, tpl in r.get('finds') or []:
                if str(_tid) in (st.get('qrows') or {}):      # QUALITY-FIXES: the review row is credited by audit_fed, no phone bucket
                    continue
                bump_keys(st, bk, tpl, 'landed')
            log('judge_audit_cards: AUDIT-FIX %s %s LANDED (%d finding(s))' % (rid, r.get('file'), len(r.get('finds') or [])))
    return n


def prune(st, now):
    """a resolved card older than KEEP_S leaves the state (its counts stay in the aggregates); a find still waiting on its
    refute card or its fix row stays"""
    cut = now - KEEP_S
    for tid, j in list(st['judged'].items()):
        if j.get('credited') and (not j.get('noted') or (j.get('audit') and (not j.get('refuted') or not j.get('filed')))):
            continue
        if (R.epoch(j.get('at')) or now) < cut:
            del st['judged'][tid]
            st['cards'].pop(tid, None)
    old = now - LEDGER_KEEP_S
    for slot in [s for s in st.get('ledger') or {} if float(s) < old]:
        del st['ledger'][slot]


# the numbers: the 24 h line, the yields line and STATUS
def window(st, now, span):
    """the loop over the last `span` seconds, from the ledger's 10-minute slots (pure): cards posted, judged, credited,
    survived (credited and its refute card resolved without a refutation), fix rows made, fix rows landed"""
    cut = now - span
    out = {'cards': 0, 'judged': 0, 'credited': 0, 'survived': 0}
    for slot, d in (st.get('ledger') or {}).items():
        if float(slot) + SLOT_S > cut:
            for k in out:
                out[k] += int(d.get(k) or 0)
    fr = (st.get('fixrows') or {}).values()
    out['fix_rows'] = sum(1 for r in fr if (R.epoch(r.get('at')) or 0) >= cut)
    out['landed'] = sum(1 for r in fr if (R.epoch(r.get('done_at')) or 0) >= cut)
    return out


def day_line(w):
    return ('judge_audit_cards 24h: %(cards)d cards, %(judged)d judged, %(credited)d credited, %(survived)d survived, '
            '%(fix_rows)d fix row(s), %(landed)d landed' % w)


def yield_line(st):
    """the learning curve in one line: each template's wins/judged, each tier's, the buckets live and retired, the best three"""
    agg, agg_t = st.get('agg') or {}, st.get('agg_t') or {}
    ts = ', '.join('%s %d/%d%s' % (t['id'], int((agg_t.get(t['id']) or {}).get('win') or 0),
                                  int((agg_t.get(t['id']) or {}).get('judged') or 0), ' retired' if t.get('retired') else '')
                   for t in load_templates(st))
    tiers = {}
    for k, a in agg.items():
        x = tiers.setdefault(k.split('|', 1)[0], [0, 0])
        x[0] += int(a.get('win') or 0)
        x[1] += int(a.get('judged') or 0)
    top = sorted(((_mean(a), int(a.get('win') or 0), int(a.get('judged') or 0), k) for k, a in agg.items() if a.get('win')),
                 key=lambda t: (-t[0], -t[1], -t[2], t[3]))[:3]      # best mean first, ties by the ascending key (reverse=True ordered tied buckets by DESCENDING key)
    return ('judge_audit_cards yield (wins/judged): templates %s; tiers %s; buckets %d (%d retired); best %s'
            % (ts, ', '.join('%s %d/%d' % (k, v[0], v[1]) for k, v in sorted(tiers.items())) or 'none',
               len(agg), sum(1 for a in agg.values() if dead(a)),
               ', '.join('%s %d/%d' % (k, w, n) for _m, w, n, k in top) or 'none'))


def write_status(st, now, path=None):
    """STATUS for vitals' phone meter: the last hour, the last day and each template's yield"""
    agg_t = st.get('agg_t') or {}
    doc = {'at': R.now_iso(now), 'at_epoch': now, 'hour': window(st, now, 3600), 'day': window(st, now, 86400),
           'templates': {t['id']: {'win': int((agg_t.get(t['id']) or {}).get('win') or 0),
                                   'judged': int((agg_t.get(t['id']) or {}).get('judged') or 0),
                                   'retired': t.get('retired') or '', 'parent': t.get('parent') or ''}
                         for t in load_templates(st)},
           'line': yield_line(st)}
    try:
        R.save_state(doc, path or STATUS)
    except OSError:
        pass
    return doc


def dry_summary(st, texts, fns, made, open_n, level, keys):
    """the dry fill's one line: the count, the tier sizes, the functions, the unseen parts and their phone hours, the first keys"""
    files, nf = {0: set(), 1: set()}, {0: 0, 1: 0}
    for f in fns:
        files[f['tier']].add(f['path'])
        nf[f['tier']] += 1
    unseen = {t: sum(len(xs) for xs in by.values()) for t, by in pools(st, fns, live_templates(st)).items()}
    return ('judge_audit_cards FILL dry: open %s, level %d, would post %d; tier 0: %d file(s), %d function(s); tier 1: %d file(s), '
            '%d function(s); %d function(s) in all (%d files read); unseen parts %s = %.1f h of phone time at %.0f cards/min; '
            'first keys: %s' % (open_n, level, made, len(files[0]), nf[0], len(files[1]), nf[1], len(fns), len(texts),
                                 ', '.join('%s %d' % kv for kv in sorted(unseen.items())), sum(unseen.values()) / PHONE_RATE / 60.0,
                                 PHONE_RATE, ', '.join(keys[:5]) or 'none'))


# -- the pass -----------------------------------------------------------------------------------------------------------------
def fetch_text(path, origin=None, ref=REF):
    """a file of the bare origin at master, read only -> its text, or None"""
    try:
        r = subprocess.run(['git', '--git-dir', origin or R.ORIGIN, 'show', '%s:%s' % (ref, path)], capture_output=True, text=True,
                           encoding='utf-8', errors='replace', timeout=120)
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout if r.returncode == 0 else None


def held_files(h):
    """the files held back while their fix row is open or unreadable (conservative: a row the hub will not show keeps the hold)"""
    held = set()
    for path, rid in HELD_UNTIL_CLOSED.items():
        try:
            t = (h.call('/api/v2/tasks/' + rid) or {}).get('task') or {}
        except Exception:                                               # noqa: BLE001
            t = {}
        if not t or str(t.get('status') or '') not in CLOSED:
            held.add(path)
    return held


# PASS-FAST (engine 12-09, measured 12-09 12:4xZ): the phone_fill pass ran 4m31s dry and 5m50s real against the job's 300 s limit, so it never
# finished and the fleet went dry. 118 s of the profile was one wait for the state lock (another pass alive), 64 s the first
# cards' source index, so: a dry run reads only and never takes the lock; a real pass that cannot get the lock in LOCK_WAIT_S
# skips (the other pass is posting: running beside it would post twice); and the fill stops preparing cards at FILL_SHARE of
# PASS_BUDGET_S and posts what is ready (the next pass draws the rest).
# PHONE-DRY (engine 12-10, measured): one card took 131 s (a whole-repo word index built twice, a git process per read at 1.2-2.5 s
# each); card_source now reads the commit once a pass and a card takes ~0.1 s, so the pass fits the job's 120 s cadence with room:
# 150 s -> 50 s (cards prepared until ~25-30 s, the harvest and the rest after), FILL_SHARE 0.4 -> 0.5.
PASS_BUDGET_S = 50.0
FILL_SHARE = 0.5
LOCK_WAIT_S = 10.0


def apply_pass(h, dry=False, *a, **k):
    """the pass under the state file's one lock (see _apply_pass); a dry run never writes the state, so it takes no lock"""
    if dry:
        return _apply_pass(h, dry, *a, **k)
    with CS.file_lock(STATE, wait=LOCK_WAIT_S) as got:
        if not got:
            (k.get('log') or print)('judge_audit_cards: the state lock is held by another pass for %d s: this pass skips' % LOCK_WAIT_S)
            return 0, {}
        return _apply_pass(h, dry, *a, **k)


def _apply_pass(h, dry=False, cap=PER_PASS, log=print, fetch=None, fill=None, tree=None, count=None, rng=None, jobs=None,
                budget=None, goal=None, seats=None):
    """one pass on the live board -> (cards posted, harvest dict); never raises (the caller's own pass goes on).
    fill=None: the review job's pass (SOURCES only, the T0 question, at most `cap`). fill=N: PHONE-FILL - the whole tools/ tree,
    load-bearing first, N phone cards open, the learning draw (`tree`, `count`, `rng` and `jobs` are the tests' seams).
    Both then harvest, file the survived finds (AUDIT-FIX), evolve the templates and log the 24 h numbers and the yields."""
    st = None
    try:
        st, now = load_state(), time.time()
        marks, t_prev = [], time.monotonic()
        t_start, budget = t_prev, PASS_BUDGET_S if budget is None else budget

        def lap(name):                                              # JOB-LOAD-TRUTH: where the seconds of a pass go
            nonlocal t_prev
            t = time.monotonic()
            marks.append((name, t - t_prev))
            t_prev = t
        load_templates(st)
        held = held_files(h)
        if fill is None:
            fetch = fetch or fetch_text
            texts = {p: fetch(p) for p, _r in SOURCES}
            migrate(st, lambda p: 0)
            lap('read')
            made = post_pass(st, h, texts, now, held=held, cap=cap, dry=dry, log=log)
        else:
            # PHONE-DRY (engine 12-10): ONE commit for the whole pass, read ONCE - no git process per card (card_source)
            store = CS.open_store() if tree is None else None
            texts = tree() if tree is not None else (tree_of(store) if store is not None else read_tree())
            index = index_of(texts, save=not dry)
            tiers = tiers_of(texts, index, jobs)
            migrate(st, lambda p: tiers.get(p, 1))
            goal = GOAL_MODE if goal is None else goal
            fns = goal_records(texts, index, tiers, held) if goal else fn_records(texts, index, tiers, held)
            lap('read')
            # PHONE-FILL-DRY: the post and harvest windows count from the end of the read (82-109 s loaded), not the pass start
            t_start = time.monotonic()
            keys = []
            n_seats = (read_seats() if seats is None else seats) if goal else 0
            level = (goal_level(fill, n_seats) if goal
                     else fill_level(fill, window(st, now, 3600)['judged'] / 60.0, st.get('pass_s')))
            made, open_n = fill_pass(st, h, texts, fns, now, level=level, cap=cap, dry=dry, rng=rng, count=count, tiers=tiers, goal=goal,
                                     floor=min(level, max(1, int(n_seats or 0)) * GOAL_PER_SEAT) if goal else 0,
                                     deadline=t_start + FILL_SHARE * budget, warm_s=FILL_WARM_S, hard=t_start + budget,
                                     log=lambda s: (keys.append(s.rsplit(' key ', 1)[1]) if s.startswith('DRY ') and ' key ' in s
                                                    else None) or log(s))
            if dry and not goal:
                log(dry_summary(st, texts, fns, made, open_n, fill, keys))
            elif dry:
                log('judge_audit_cards GOAL FILL dry: open %s, level %d, would post %d; %d file(s), %d part(s); first keys: %s'
                    % (open_n, level, made, len(fns), sum(r['parts'] for r in fns), ', '.join(keys[:5]) or 'none'))
        lap('post')
        if not dry:
            # FILL-KILL-SAFE (engine 12-08, measured): site_jobs stops a job that shows no output and no CPU for its 90 s, and the
            # harvest's parallel hub reads are exactly that on a loaded laptop (107 s at 01:0xZ); the pass then died before its
            # one save, so the cards it had just posted left the state and their answers were never judged. Save them first.
            R.save_state(st, STATE)
        out = harvest(st, h, log=log, dry=dry, deadline=t_start + budget)
        lap('harvest')
        if dry:
            if time.monotonic() - t_start < budget:
                quality_finds(st, h, log=log, dry=True)  # QUALITY-FIXES: the dry run names the rows the reviewed files would get
        else:
            refresh_fixrows(st, h, now, log=log)
            if time.monotonic() - t_start < budget:      # PASS-FAST: past the budget the fix rows wait for the next pass
                file_fixes(st, h, now, log=log)
            evolve(st, now, log=log)
            prune(st, now)
            st['pass_s'] = round(sum(s for _n, s in marks) + (time.monotonic() - t_prev), 1)    # the next pass sizes its fill by this
            R.save_state(st, STATE)
            write_status(st, now)
            write_finds_md()
        log('judge_audit_cards: %s %d card(s); %d answer(s) judged, %d credited, %d refuted%s'
            % ('would post' if dry else 'posted', made, out['judged'], out['credited'], out['refuted'],
               ('; held %s' % ', '.join(sorted(held))) if held else ''))
        log(day_line(window(st, now, 86400)))
        log(yield_line(st))
        lap('rest')
        log(phase_line(marks))
        return made, out
    except Exception as e:                                              # noqa: BLE001 - this pass never stops review_diff_cards
        log('judge_audit_cards: pass failed (%s: %s)' % (type(e).__name__, str(e)[:160]))
        if st is not None and not dry:
            try:                      # the cards the hub made before it failed are in the state: never orphans the next pass posts twice
                R.save_state(st, STATE)
            except Exception:         # noqa: BLE001 - a state that cannot be saved is the old behaviour, the pass still never raises
                pass
        return 0, {}
    finally:
        CS.close_store()              # PHONE-DRY: the pass's pin and its read end with it


def selftest():
    r = subprocess.run([sys.executable, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider',
                        os.path.join(HERE, 'test_judge_audit_cards.py')], capture_output=True, text=True)
    print(r.stdout[-600:])
    return r.returncode


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if '--slot-attr' in argv:
        st, now = load_state(), time.time()
        load_templates(st)
        att = slot_attribution(st)
        print('judge_audit_cards slot attribution (overall win %.2f over %d judged)' % (att['overall'], att['total']))
        for s in SLOTS:
            a = att.get(s, {})
            print('  %s: load %.3f best=%s rate=%s' % (s, a.get('load', 0.0), a.get('best_value'),
                                                       (None if a.get('best_rate') is None else '%.2f' % a.get('best_rate'))))
        print('load-bearing slot: %s' % (load_bearing_slot(st) or 'none'))
        return 0
    fill = None
    if '--fill' in argv:
        i = argv.index('--fill')
        fill = int(argv[i + 1]) if i + 1 < len(argv) and argv[i + 1].isdigit() else FILL_LEVEL
    if '--apply' not in argv and '--dry' not in argv and fill is None:
        print(__doc__)
        return 0
    dry = '--dry' in argv or '--apply' not in argv              # --fill without --apply is a dry run
    if '--functions' in argv:                                   # GOAL-CARDS: the old one-function cards, on request
        global GOAL_MODE
        GOAL_MODE = False
    i = argv.index('--max') if '--max' in argv else -1
    cap = int(argv[i + 1]) if i >= 0 and i + 1 < len(argv) and argv[i + 1].isdigit() else (max(fill, FILL_CAP) if fill is not None else PER_PASS)
    import gain_cards                                                  # PHONE-GAIN-FEED: self-check cards at most a tenth
    gain_cards.capped(lambda c: apply_pass(R.hub(), dry=dry, cap=c, fill=fill), cap, dry)
    return 0


if __name__ == '__main__':
    import gain_cards
    gain_cards.LIVE = '--selftest' not in sys.argv                # the live job: self-check cards held to the cap
    sys.exit(main(sys.argv[1:]))
