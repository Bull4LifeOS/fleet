#!/usr/bin/env python3
"""review_diff_cards.py - REVIEW-CARDS: every READY branch's diff becomes ONE phone review card, and a credited answer becomes a note.

Why (engine 11-29 01:0xZ, row t_2611290100312cf70e; the table on PHONES-BUSY-WHY t_26112900321975bccf): the phone seats were
GREEN in 0 of 29 vitals readings on 11-28 and the top cause was 'no phone card is open' (40 of 58 non-green readings since the
freeze). LM-AIM posts few cards by design (judged outside-fact questions only). A READY branch is real gain work that arrives
30-60 times a day, so each one is carded for the phones: one diff, one question, an answer a code judge can check.

    python -X utf8 -B tools/review_diff_cards.py --apply [--dry] [--max N]    one pass: post new cards, then harvest the answers
    python -X utf8 -B tools/review_diff_cards.py --selftest

The card is lead_mastery's own shape (a brief artifact with the source text at its end, title '[D3] RSI-CARD RS6nnnnn Branch
...', one hub row in lane free), so the phone app takes it like an LM-AIM card, and the judge is lead_mastery.aim_judge (the quote
judge's rule: a whole line copied word for word from the card's source). The source here is `git diff master...<sha>` of the
bare origin, read only, cut to DIFF_MAX characters, with the test files last and web/ and bot files out. A credited answer is a
note `PHONE-REVIEW: <defect> QUOTE: <line>` on the READY row; NONE or an uncredited answer writes nothing.

REVIEW-REFUTE (capella 12-01, row t_261201153109f12e18, MEASURED: of the 40 newest credited defect notes, 14 were real, 24
were refuted by reading the code at the reviewed sha and 2 needed a fact this box has not - precision 37 %, and the brief's
own example called valid Python a SyntaxError): a credited answer is no longer noted on its row at once. It goes out as ONE
refute card to a second seat - the diff and the claim, "is it false? quote the line that proves it, or write STANDS" - and
the PHONE-REVIEW note is written only when the refute answer fails to refute it (no credited REFUTED). A refute card the
seats never answer (closed, or older than REFUTE_WAIT_S) is no refutation either: the find is noted, never lost. The note's
shape, the card's shape and the phones' app path are unchanged.

REVIEW-DIFF-CARDS-2 (engine 11-29 02:10Z, row t_26112902133925d79c): the lander lands a READY in about a minute, so a card made only for an
OPEN READY has almost no supply. A row that LANDED within the last 72 h is carded too (its evidence says `landed <branch> <sha12>` and its
ref is the merge commit; the diff is `git diff <merge>^1 <merge>`, since master...sha is empty once it lands). A diff that git could not
give is retried next pass (never marked seen); only a diff with nothing left to review is asked once.

RDC-FLOW-PAGE (t_261203124227133b33, 12-03, MEASURED: the board holds 46,494 rows and turns over ~500 updates an
hour, so the one hub page this job read covered about 60 minutes; the job's posting stream shows gaps of 30-95 min
(36 of them in 72 h) - a landing inside such a gap left page 1 before the next pass and was never carded, so the
72 h window was a promise the fetch did not keep). board_rows now walks the hub's `next` cursor (the fix
signal_rule_cards got for the same board) until a page ends older than the window, bounded by BOARD_PAGES; the
windows themselves (READY 1 h, landed 72 h) are unchanged by design.

RDC-FLOW-PAGE-FIX (t_2612031424376997c0, CODEX-VERIFY of c35436e3): 40 pages of 1000 is 40,000 row-updates, and a
burn day (~700/h) turns the board faster than that inside 72 h - the walk would stop BY CEILING and cut the oldest
waiting landings silently. BOARD_PAGES is now 150 (a safety ceiling, 150,000 updates: no day measured comes near it)
and when the ceiling - not the age - ends the walk, the pass says so out loud.
"""
import ast
import hashlib
import importlib.util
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
from state_io import replace as _safe_replace
import card_source as CS

HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.expanduser('~')
ORIGIN = os.path.join(HOME, 'B4L', 'git', 'bull4life-engine.git')                        # the lander's bare origin (read only here)
STATE = os.path.join(HOME, 'B4L', 'agents', 'engine_helper', 'state', 'review_diff_cards.json')
LOG = os.path.join(HOME, 'B4L', 'agents', 'engine_helper', 'state', 'review_diff_cards_judged.jsonl')
RS_BASE = 600000              # RS6nnnnn: this source's card ids (LM-AIM prints RS99xxxx and RS1xxxxx; no card family uses RS6)
DIFF_MAX = 8000               # the source text a card carries (a card's brief is up to 45,000 characters)
WINDOW_S = 3600               # a READY older than this is not carded: the lander has it or a newer READY replaced it
LANDED_S = 3 * 86400          # 72 h: a row that landed within this is carded from its merge commit
OPEN_MAX = 30                 # at most this many cards wait unjudged: a backlog is not flooded onto the board
LANDED_RX = re.compile(r'^landed[ ]+([^ ]+)[ ]+([0-9a-f]{7,40})', re.I)           # the lander's evidence note: 'landed <branch> <sha12>'
PER_PASS = 6                  # at most this many new cards a pass
BOARD_PAGE = 1000             # the hub's biggest page (limit=5000 answers 1000, measured 12-03)
BOARD_PAGES = 150             # a SAFETY ceiling only: the walk stops by AGE (a page ending older than LANDED_S);
                              # 40 cut a burn day (~700 updates/h passes 40 pages before 72 h - CODEX-VERIFY, FIX t_2612031424376997c0)
SKIP_RX = re.compile(r'^(web/|bot/|omnibot|bot_)|/(bot|omnibot)[_/]', re.I)             # a site file or a bot file: never carded
TEST_RX = re.compile(r'(^|/)(test_[^/]*|[^/]*_test\.py|tests?/[^/]*)$')
CLOSED = ('done', 'void', 'closed', 'cancelled')
NOTHING = 'nothing to review'     # the seen-value of a sha whose diff left nothing to card (web/bot files only, or empty)

# PHONES-SKIP-CARDS (engine 11-29 03:07Z, row t_2611290307240bdd57): the phone app (Cards.kt isRepoReview) leaves a brief to the laptop when it holds
# a commit-like word (COMMIT_SHA below) AND one of REPO_WORDS. A diff of our own tools holds both ('selftest', a merge sha in a comment), so all 12 open
# review cards were refused and 15 seats read 'waiting for a card'. The whole brief goes through lead_mastery.phone_safe (hex words -> <hex>, the way
# LM-AIM's cards do), and a brief the app would still refuse is never posted.
COMMIT_SHA = re.compile(r'\b(?=[0-9a-f]*[a-f])[0-9a-f]{7,40}\b')         # Cards.kt COMMIT_SHA, word for word
REPO_WORDS = ('selftest', 'ocr', 'mutant')                              # Cards.kt REPO_WORDS
REFUTE_Q = ('Is the claim FALSE? Quote the one diff line that proves it; when the claim stands, write STANDS')
REFUTE_WAIT_S = 3 * 3600      # a refute card nobody answers in this long is no refutation: the find is noted, never lost
REFUTED_RX = re.compile(r'^\W*REFUTED\b', re.I)                          # a credited refute answer's own first word
SOURCE_RX = re.compile(r'(?m)^---- SOURCE TEXT (S\d+) \([^\n]*\) ----\n')   # where a card's diff starts, as the judge reads it


def app_skips(brief):
    """True when the phone app would leave this brief for a laptop seat as 'a commit review' (pure; the app's isRepoReview)"""
    return bool(COMMIT_SHA.search(str(brief))) and any(w in str(brief).lower() for w in REPO_WORDS)


QUESTION = ('Name the one most serious real defect this change adds (a wrong condition, a missed case, a crash), quoting the '
            'diff line word for word; or write NONE')


def now_iso(t=None):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() if t is None else t))


def epoch(iso):
    import calendar
    try:
        return calendar.timegm(time.strptime(str(iso)[:19], '%Y-%m-%dT%H:%M:%S'))
    except (ValueError, TypeError):
        return None


def load_state(path=STATE):
    try:
        with open(path, encoding='utf-8') as f:
            st = json.load(f)
    except (OSError, ValueError):
        st = {}
    st.setdefault('n', 0)
    for k in ('seen', 'cards', 'judged'):
        st.setdefault(k, {})
    return st


def save_state(st, path=STATE):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(st, f, indent=1)
    _safe_replace(tmp, path)


# -- what to card ---------------------------------------------------------------------------------------------------------
def ready_rows(rows, now, st, window_s=WINDOW_S):
    """[(row id, branch, sha, title)] of the rows whose READY is ok, newer than the window, still open, and not carded yet (pure)"""
    out = []
    for r in rows or []:
        rd = r.get('ready') or {}
        sha, branch = str(rd.get('sha') or ''), str(rd.get('branch') or '')
        at = epoch(rd.get('at'))
        if not (rd.get('ok') and len(sha) == 40 and branch and at is not None) or not (0 <= now - at <= window_s):
            continue                                   # a stamp in the future (clock skew) or NaN is no fresher than an old one
        if str(r.get('status')) in CLOSED or carded(st, str(r.get('id') or ''), sha):
            continue
        out.append((str(r.get('id')), branch, sha, str(r.get('title') or '')))
    return sorted(out, key=lambda x: x[0])


def carded(st, row, sha=''):
    """True when the row has a CARD under any sha, or this very sha was found to have nothing to review (pure). A web-only first READY
    must not hide a later READY of the same row that changes Python (CODEX-VERIFY ab4dee6e)"""
    return any(k.startswith('%s:' % row) and (v != NOTHING or k == '%s:%s' % (row, sha)) for k, v in st['seen'].items())


def landed_rows(rows, now, st, window_s=LANDED_S):
    """[(row id, branch, merge sha, title)] of the DONE rows whose evidence says `landed <branch> <sha12>` (ref = the merge commit, 40 hex)
    within the window and not carded yet, newest first (pure)"""
    out = []
    for r in rows or []:
        done = epoch(r.get('done_at'))
        age = (now - done) if done is not None else None
        if str(r.get('status')) != 'done' or age is None or not (0.0 <= age <= window_s):
            # not done, unreadable stamp, a stamp in the future (negative age) or NaN: none of those is inside the window
            continue
        for e in r.get('evidence') or []:
            m = LANDED_RX.match(str(e.get('note') or '')) if e.get('type') == 'commit' else None
            if m and re.fullmatch(r'[0-9a-f]{40}', str(e.get('ref') or '')):
                if carded(st, r.get('id'), str(e['ref'])):
                    continue                                          # this landing is carded: look at the next evidence entry (a later landing is a new sha)
                out.append((done, str(r.get('id')), m.group(1), str(e['ref']), str(r.get('title') or '')))
                break
    return [(row, br, sha, t) for _d, row, br, sha, t in sorted(out, reverse=True)]


def split_diff(text):
    """[(path, section text)] of a unified diff (pure); the 'index' and mode lines are dropped"""
    parts, cur, path = [], [], None
    for ln in str('' if text is None else text).split('\n'):             # a real newline only: splitlines() would cut at a form feed or U+2028 inside an added line
        m = re.match(r'^diff --git "?a/(.+?)"? "?b/\1"?$', ln) or re.match(r'^diff --git "?a/(.+?)"? "?b/(.+?)"?$', ln)   # same path, then a rename
        if m:
            if path is not None:
                parts.append((path, '\n'.join(cur)))
            path, cur = m.group(m.lastindex), ['=== FILE %s ===' % m.group(m.lastindex)]
            continue
        rn = re.match(r'^rename to "?(.+?)"?$', ln)
        if path is not None and rn:                               # git names the new path itself: a header cut at ' b/' in the OLD path gave a wrong one
            path, cur[0] = rn.group(1), '=== FILE %s ===' % rn.group(1)
            continue
        if path is None or re.match(r'^(index |old mode|new mode|similarity|rename |--- |\+\+\+ )', ln):
            continue
        cur.append(ln)
    if path is not None:
        parts.append((path, '\n'.join(cur)))
    return parts


def source_of(diff, limit=DIFF_MAX):
    """the diff text a card carries (pure): web/ and bot files out, test files last, cut at a line to `limit`; '' when nothing is
    left to review"""
    kept = [(p, s) for p, s in split_diff(diff) if not SKIP_RX.search(p)]
    kept.sort(key=lambda ps: bool(TEST_RX.search(ps[0])))                          # False (code) first, True (tests) last
    out, size = [], 0
    for _p, s in kept:
        for ln in s.splitlines():
            if size + len(ln) + 1 > limit:
                return '\n'.join(out) + '\n'
            out.append(ln)
            size += len(ln) + 1
    return ('\n'.join(out) + '\n') if out else ''


def diff_of(spec, run=None, origin=ORIGIN):
    """the diff of `spec` in the bare origin, read only: 'master...<sha>' for an open READY, '<merge>^1..<merge>' for a landed row.
    None when git gave none (a failed or timed-out read is retried next pass); '' for a diff that is empty"""
    run = run or (lambda a: subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120))
    try:
        r = run(['git', '-c', 'core.quotePath=false', '--git-dir', origin, 'diff', '--no-color', '-U3', spec])
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout if r.returncode == 0 else None


# -- the card ---------------------------------------------------------------------------------------------------------------
def rs_id(n):
    return 'RS%06d' % (RS_BASE + int(n))


def title_of(n, row):
    return '[D3] RSI-CARD %s Branch REVIEW-CARD: %s' % (rs_id(n), row)


# REVIEW-BRIEF-HEX (forge, t_261207013730bc3c43): a bare <hex> in the CODE read as a non-sha (a test that feeds a 40-hex sha was called broken). The app
# reads the whole brief, so a hex literal cannot stay whole next to a repo word; it keeps its size instead: <hexN> in the diff, <hex> in the prose.
HEX_LEGEND = ('HEX: <hexN> in the diff below stands for a hex string of N characters that is really in the code (hidden so the phone app takes this '
              'card); read it as that hex value, never as empty or as text.\n\n')


def phone_brief(head, src):
    """the brief a phone takes (pure): the prose (head, up to and with the diff marker) goes through phone_safe, the code under review (src)
    through phone_safe_code, and a one-line legend sits above the marker when the code held a hex word"""
    sys.path.insert(0, HERE)
    import lead_mastery as LM
    code = LM.phone_safe_code(src)
    head = LM.phone_safe(head)
    if code != src:
        ms = list(SOURCE_RX.finditer(head))
        if ms:
            head = head[:ms[-1].start()] + HEX_LEGEND + head[ms[-1].start():]
    return head + code


def card_body(row, src, sha=None, extra=''):
    """the brief a seat answers; the source text is last, as lead_mastery.aim_sources_of reads it. Hex words become <hex> in the prose and <hexN> in the
    diff (phone_brief) only when the brief holds one of REPO_WORDS (selftest, ocr, mutant): the app leaves only such a brief to the laptop, and a diff
    that adds a hex literal (REVIEW-DIFF-CARDS-4) must reach the seat as it is otherwise"""
    head = (
        '# REVIEW-CARD (%s)\n\n'
        'WHY: engine leads a fleet of AI agents. A change to our code is waiting to land. You read its diff and look for ONE real '
        'defect. Your answer is used only when it quotes a line of the diff: a code judge checks the QUOTE word for word.\n\n'
        'THE QUESTION: %s.\n\n'
        'HOW TO READ: lines that begin with + are added, lines that begin with - are removed, other lines are context. "=== FILE" '
        'lines name the file. Look only at the + lines for the defect.\n\n'
        'ANSWER IN THIS FORM (plain text, under 200 words):\n'
        'ANSWER: one line naming the defect and when it breaks, or NONE\n'
        'QUOTE: S1 | <one whole + line copied word for word from the DIFF below, without the leading +; at least 8 words or 40 characters>\n'
        'RULE: an answer with no QUOTE line, or with a QUOTE that is not word for word in the DIFF, earns nothing. NONE is a good answer '
        'when you find no defect.\n\n'
        '---- SOURCE TEXT S1 (the diff of %s) ----\n' % (row, QUESTION, row))
    # The src is in scope on purpose: the phone app (Cards.kt isRepoReview) reads the WHOLE brief, so a commit-like word
    # plus a repo word ANYWHERE in it makes the app leave the card for a laptop and the phone never answers it. The whole
    # body is hidden (phone_brief) so the card still reaches a seat; the judge reads the same text both sides, so quotes match.
    head, src = CS.decorate(head), src + (extra or '')
    if not any(w in (head + src).lower() for w in REPO_WORDS):
        return CS.finalize(head + src, sha)
    return CS.finalize(phone_brief(head, src), sha)


def post_card(st, h, row, branch, sha, src, now, dry=False, log=print):
    """one card for one READY -> the task id, or '' (dry or the hub made none)"""
    n = st['n'] + 1
    title = title_of(n, row)
    if dry:
        log('DRY %s <- %s %s (%d chars of diff)' % (title, row, branch, len(src)))
        return ''
    sha_c, extra = CS.for_diff(src, CS.room_for(card_body(row, src), src))
    body = card_body(row, src, sha=sha_c, extra=extra)
    if app_skips(body):                                       # a card the phones would leave for a laptop is a dead card: not posted, not asked again
        st['seen']['%s:%s' % (row, sha)] = 'nothing to review'
        log('review_diff_cards: %s: the phone app would leave this brief for a laptop (a commit-like word and selftest/ocr/mutant): not posted' % row)
        return ''
    slug = 'rvc-%s-%s' % (row[-14:], hashlib.sha1(('%s:%s' % (row, sha)).encode()).hexdigest()[:8])
    rel = (h.call('/api/artifacts', {'slug': slug, 'type': 'brief', 'ext': 'md', 'history': False, 'title': title,
                                     'body': body}) or {}).get('rel')
    tid = ((h.call('/api/v2/tasks', {'title': title, 'fleet': 'engine', 'lane': 'free', 'kind': 'research', 'brief_rel': rel,
                                     'difficulty': 3, 'stale_after_h': 12}, tries=1, timeout=60) or {}).get('task') or {}).get('id') \
        if rel else None
    if not tid:
        log('review_diff_cards: the hub made no card for %s' % row)
        return ''
    st['n'] = n                                              # the counter moves only when a card really went out
    st['seen']['%s:%s' % (row, sha)] = tid
    st['cards'][tid] = {'row': row, 'branch': branch, 'sha': sha, 'at': now_iso(now), 'title': title}
    log('review_diff_cards: posted %s %s' % (tid, title))
    return tid


def open_cards(st):
    """how many cards wait unjudged (pure)"""
    return sum(1 for tid in st['cards'] if tid not in st['judged'])


# -- the BACKTEST-FLAW card kind (t_261203033919431a22) ----------------------------------------------------------------------
# The credited RS120885 answer (engine QUOTE-JUDGE 03:25:50Z 12-03): score a backtest on realized performance, not on
# an LLM judge's word. This is that in one tiny card: ONE equity curve with ONE planted flaw; the seat names the flaw
# and its bps impact, and a code judge credits it. A wrong or missing flaw earns nothing, however good the quote is.
# The planted flaw and its bps live in the STATE, never in the brief, so a seat cannot copy the answer off the card.
FLAW_BASE = 500000             # RS5nnnnn: this kind's card ids (RS6 review, RS7 codex, RS8 signal-rule, RS99/RS1 AIM)
FLAW_FEE = 0.0010              # the house's real fee: 10 bps a fill
FLAW_FEE_WRONG = 0.0005        # the planted 'fee' flaw: the curve was run at 5 bps a fill
FLAW_TOL_FRAC = 0.10           # the judge's tolerance: 10 % of the planted impact ...
FLAW_TOL_MIN = 0.05            # ... and never less than this many bps
FLAW_MIN_BPS = 20.0            # a flaw worth less than this is a coin flip: not carded
FLAW_PER_PASS = 6              # new flaw cards a pass at most
FLAW_LEDGER = os.path.join(HOME, 'B4L', 'agents', 'engine_helper', 'state', 'backtest_flaw_credited.jsonl')
FLAWS = ('fee', 'lookahead', 'leak', 'grossnet', 'repeat42')
FLAW_ORD = ('first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth',
            'eleventh', 'twelfth', 'thirteenth', 'fourteenth')
FLAW_CLOSES = [100.00, 101.00, 100.50, 102.00, 103.50, 102.75, 104.00, 103.00,
               105.00, 106.50, 105.75, 107.00, 108.00, 112.00]      # the worked example, turned by n
FLAW_RX = re.compile(r'(?i)\b(fee|lookahead|leak|grossnet|repeat42)\b')
BPS_RX = re.compile(r'-?\d+(?:\.\d+)?')


def _flaw_n(n):
    """a card number from anything JSON-ish: an int if one is meant, 0 otherwise (never raises)"""
    if isinstance(n, bool):                        # True is an int in Python, but not a card number
        return 0
    if isinstance(n, float) and not n.is_integer():  # 3.5 is no card number; 3.0 is
        return 0
    try:
        return int(n)
    except (TypeError, ValueError, OverflowError):
        return 0


def flaw_rs_id(n):
    return 'RS%06d' % (FLAW_BASE + _flaw_n(n))


def flaw_title(n):
    """the title a seat sees (pure): the card id and a neutral case number - NEVER the planted flaw, or the seat
    reads the answer off the title (CODEX-VERIFY 9c6b8cd3: a fee card was titled 'fee-understated'; the BACKTEST-FLAW
    label itself is a tell, so the title names the curve and nothing else)"""
    return '[D3] RSI-CARD %s Branch curve %d' % (flaw_rs_id(n), _flaw_n(n))


def _bar_return(close, prev_close, fee):
    """one bar's net return; a zero previous close is unpriceable, so it counts as a flat bar, never a crash"""
    if not prev_close:
        return 0.0
    return close / prev_close - 1.0 - fee


def _flaw_total(rs):
    e = 100.0
    for x in rs:
        e *= 1.0 + x
    return e


def flaw_closes(n):
    """the 14 closes of card n (pure): the worked example for n 0, and for every other n a seeded walk, so no two
    cards share a curve (CODEX-VERIFY 9c6b8cd3: the old turn by n % 28 repeated the curve at n 43)"""
    n = _flaw_n(n)
    if n == 0:
        return list(FLAW_CLOSES)
    rnd = random.Random(FLAW_BASE + n)                      # the same n always gives the same curve
    out = [100.0]
    for _ in range(13):
        out.append(round(out[-1] * (1.0 + rnd.uniform(-0.03, 0.03)), 2))
    return out


def flaw_case(n, flaw=None):
    """one tiny backtest with ONE planted flaw (pure): {'n', 'flaw', 'closes', 'reported', 'bps'}.
    The closes are the worked example for n 0 and a seeded walk for every other n, so no two cards carry the same
    curve; the honest total is the product of the honest returns and the impact is what the planted flaw is worth
    against it, in bps."""
    n = _flaw_n(n)
    c = flaw_closes(n)
    flaw = str(flaw or FLAWS[n % len(FLAWS)])
    honest = [_bar_return(c[i], c[i - 1], FLAW_FEE) for i in range(1, 13)]
    if flaw == 'fee':
        rep = [_bar_return(c[i], c[i - 1], FLAW_FEE_WRONG) for i in range(1, 13)]
    elif flaw == 'lookahead':                                # every bar's return uses the NEXT bar's close
        rep = [_bar_return(c[i + 1], c[i], FLAW_FEE) for i in range(1, 13)]
    elif flaw == 'leak':                                     # only the last bar of the window uses the close after it
        rep = honest[:11] + [_bar_return(c[13], c[12], FLAW_FEE)]
    elif flaw == 'grossnet':                                 # odd bars gross (no fee), even bars net (fee)
        rep = [_bar_return(c[i], c[i - 1], 0.0 if i % 2 == 1 else FLAW_FEE) for i in range(1, 13)]
    elif flaw == 'repeat42':                                 # one growth repeated on every bar (fee-free)
        g1 = _bar_return(c[1], c[0], 0.0) if c[0] else 0.0
        rep = [g1] * 12
    else:
        raise ValueError('no such flaw: %s' % flaw)
    eq, e = [], 100.0
    for x in rep:
        e *= 1.0 + x
        eq.append(round(e, 4))
    # the totals are 100-based (106.719 = 106.719 % of the start), so a difference of one point is 100 bps
    return {'n': n, 'flaw': flaw, 'closes': [round(x, 4) for x in c], 'reported': eq,
            'bps': round((_flaw_total(rep) - _flaw_total(honest)) * 100.0, 1)}


def flaw_source(case):
    """the curve as the judge reads it (pure): a close a line, then the reported equity, one a line - each line a
    whole sentence of the page, so a quote of one line is long enough to back an answer"""
    def _ord(i):
        return FLAW_ORD[i] if i < len(FLAW_ORD) else str(i + 1)

    out = ['bar %02d close %.4f the %s close of the backtest window' % (i, x, _ord(i))
           for i, x in enumerate(case.get('closes') or [])]
    out.append('REPORTED EQUITY (12 points, the curve as the backtest printed it):')
    out += ['bar %02d equity %.4f reported point %d of the backtest window' % (i + 1, x, i + 1)
            for i, x in enumerate(case.get('reported') or [])]
    return '\n'.join(out) + '\n'


def flaw_card_body(case):
    """the brief a seat answers (pure): the question, the three flaws, the formula, and the curve last, as
    lead_mastery.aim_sources_of reads it. It carries no commit-like word, so the phone app takes it as it is."""
    return (
        '# BACKTEST-FLAW card (%s)\n\n'
        'WHY: the free fleet\'s phones are the compute. A backtest that flatters a strategy is worse than none: an '
        'understated fee or a lookahead is exactly how a curve lies, and the lie is paid for in fills and exits.\n\n'
        'THE QUESTION: which ONE flaw is planted in the backtest below, and what is it worth in basis points?\n\n'
        'THE FIVE FLAWS (exactly one is planted):\n'
        '- fee: the fee is understated - the curve was run at 5 bps a fill where the house pays 10 bps.\n'
        '- lookahead: a bar\'s return uses the NEXT bar\'s close, a price the trade could not have had.\n'
        '- leak: the last bar of the window uses the close AFTER the window, a bar that had not printed yet.\n'
        '- grossnet: odd bars run gross (no fee) and even bars net (10 bps), mixed in one curve.\n'
        '- repeat42: one growth value repeats on every bar (the curve is stuck on bar 1\'s return).\n\n'
        'THE DATA: 14 closes, oldest first, one a line. The backtest window is bars 1..12: close 00 is the start and '
        'close 13 is after the window. The reported equity is the curve as the backtest printed it (12 points, '
        'starting at 100.0000).\n\n'
        'HOW TO COMPUTE (do it, do not guess): for each bar i of 1..12 the honest return is '
        'close[i]/close[i-1] - 1 - 0.0010. The honest total is 100 times the product of (1 + honest return) over the '
        '12 bars. The reported total is the last reported equity. The impact in bps is '
        '(reported total - honest total) * 100.\n\n'
        'HOW TO TELL THEM APART (do this, never the last bar alone - a lookahead\'s last bar carries the leak\'s signature '
        'too). For each bar i of 1..12 the reported growth is g[i] = equity[i]/equity[i-1], with equity[0] = 100.0000 '
        '(each "equals" below means within 0.0001, one printed unit of a return, never an exact float compare - the '
        'equity is printed to 4 decimals):\n'
        '- fee: g[i] + 0.0005 equals close[i]/close[i-1] at EVERY bar (the curve was run at 5 bps, not 10).\n'
        '- lookahead: g[i] + 0.0010 equals close[i+1]/close[i] at EVERY bar (each return uses the NEXT close; bar 12 uses close[13]).\n'
        '- leak: g[i] + 0.0010 equals close[i]/close[i-1] at bars 1..11, and close[13]/close[12] at bar 12 (only the last bar uses the close after the window).\n'
        '- grossnet: g[i] + 0.0010 equals close[i]/close[i-1] at the even (net) bars only, never at the odd (gross) bars, and the fee rule g[i] + 0.0005 equals close[i]/close[i-1] at no bar.\n'
        '- repeat42: g[i] equals g[1] at EVERY bar (the same growth repeated), while none of fee / lookahead / leak / grossnet holds at every bar.\n\n'
        'ANSWER IN THIS FORM (plain text, under 120 words):\n'
        'ANSWER: <fee|lookahead|leak|grossnet|repeat42> | <impact in bps, one number>\n'
        'QUOTE: S1 | <one whole line copied word for word from the DATA below>\n'
        'RULE: an answer with no QUOTE line, or with a QUOTE that is not word for word in the DATA, earns nothing. A '
        'wrong flaw, a missing flaw, or an impact outside 10 %% of the planted one earns nothing.\n\n'
        '---- SOURCE TEXT S1 (the curve of %s) ----\n' % (flaw_title(case.get('n')), _flaw_n(case.get('n')))
        + flaw_source(case))


def judge_flaw(ans, brief, truth):
    """lead_mastery.aim_judge's quote rule on this card's curve, then the planted flaw and its bps impact (pure):
    a wrong or missing flaw, or an impact outside tolerance, is never credited - the quote alone earns nothing"""
    sys.path.insert(0, HERE)
    import lead_mastery as LM
    m = re.search(r'(?m)^---- SOURCE TEXT (S\d+) \([^\n]*\) ----\n', str(brief or ''))
    if not m:
        return dict(LM.aim_judge('', {}), why=['the curve the card carried cannot be read'], flaw='', bps=None)
    v = LM.aim_judge(str(ans or ''), {m.group(1): brief[m.end():]})
    want, wbps = str((truth or {}).get('flaw') or ''), float((truth or {}).get('bps') or 0.0)
    got = FLAW_RX.search(v.get('answer') or '')
    flaw = got.group(1).lower() if got else ''
    nums = [float(x) for x in BPS_RX.findall(str(v.get('answer') or '').split('|')[-1])]   # the impact after the bar
    bps = nums[0] if nums else None
    tol = max(FLAW_TOL_MIN, abs(wbps) * FLAW_TOL_FRAC)
    extra = []
    if v['credited']:
        if not math.isfinite(wbps):
            extra.append('the planted impact is not finite')
        if bps is not None and not math.isfinite(bps):
            extra.append('the stated impact is not finite')
        if flaw != want:
            extra.append('the flaw is %s, not %s' % (flaw or 'not named', want))
        if bps is None:
            extra.append('no impact in bps')
        elif abs(bps - wbps) > tol:
            extra.append('the impact is %.1f bps, not %.1f (tolerance %.1f)' % (bps, wbps, tol))
    return dict(v, credited=bool(v['credited']) and not extra, why=list(v['why']) + extra,
                flaw=flaw, bps=bps, want=want, want_bps=wbps, tol=tol)


def post_flaw_pass(st, h, now, cap=FLAW_PER_PASS, dry=False, log=print):
    """post new BACKTEST-FLAW cards (at most `cap`, and never more than OPEN_MAX cards unjudged) -> number posted
    (or would-be posted when dry). The supply is generated, so a pass posts NEW curves and never the same one twice."""
    made, n, start = 0, int(st.get('flaw_n') or 0), int(st.get('flaw_n') or 0)
    cap = min(cap, OPEN_MAX - open_cards(st))
    while made < cap and n < start + 60:                     # the 60 is a stop, not a limit: a small flaw is skipped
        n += 1
        case = flaw_case(n)
        try:
            bps = float(case.get('bps'))
        except (TypeError, ValueError, OverflowError):
            continue
        if not math.isfinite(bps) or abs(bps) < FLAW_MIN_BPS:   # a NaN/inf bps, or a flaw worth under 20 bps, is not carded
            continue
        title = flaw_title(n)
        body = flaw_card_body(case)
        if dry:
            if not app_skips(body):                        # the same dead-card filter as the real path: never a would-be post
                log('DRY %s <- %s %.1f bps' % (title, case['flaw'], case['bps']))
                made += 1
            continue
        st['flaw_n'] = n
        if app_skips(body):                                 # a card the phones would leave for a laptop is a dead card
            log('review_diff_cards: %s: the phone app would leave this brief for a laptop: not posted' % title)
            continue
        slug = 'bfl-%s' % hashlib.sha1(('%s:%s' % (title, case['bps'])).encode()).hexdigest()[:8]
        rel = (h.call('/api/artifacts', {'slug': slug, 'type': 'brief', 'ext': 'md', 'history': False, 'title': title,
                                         'body': body}) or {}).get('rel')
        tid = ((h.call('/api/v2/tasks', {'title': title, 'fleet': 'engine', 'lane': 'free', 'kind': 'research',
                                         'brief_rel': rel, 'difficulty': 3, 'stale_after_h': 12},
                        tries=1, timeout=60) or {}).get('task') or {}).get('id') if rel else None
        if not tid:
            log('review_diff_cards: the hub made no flaw card for %s' % title)
            continue
        st['cards'][tid] = {'kind': 'flaw', 'row': '', 'flaw': case['flaw'], 'bps': case['bps'], 'n': n,
                            'closes': case['closes'], 'title': title, 'at': now_iso(now)}
        made += 1
        log('review_diff_cards: posted %s %s' % (tid, title))
    return made


def flaw_ledger_append(j, path=None):
    """the ONE line a credited answer changes: the flaw, its bps and its card. True on append, False on OSError (caller retries)"""
    path = path or FLAW_LEDGER
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'a', encoding='utf-8') as f:
            f.write(json.dumps({'card': j.get('card'), 'flaw': j.get('flaw'), 'bps': j.get('bps'),
                                'want': j.get('want'), 'want_bps': j.get('want_bps'), 'quote': j.get('quote'),
                                'at': j.get('at')}, ensure_ascii=False, default=str) + '\n')   # a datetime 'at' lands as its str, not a crash
    except OSError:
        return False
    return True


# -- the refute step (REVIEW-REFUTE) -----------------------------------------------------------------------------------------
def refute_body(row, src, answer, sha=None, extra=''):
    """the brief a SECOND seat answers about one credited claim; the diff is last, as aim_sources_of reads it. A claim
    that carries a source marker of its own is defanged: the judge must read THIS card's diff, never text a claim pasted in"""
    answer = re.sub(r'(?m)^---- SOURCE TEXT.*$', '[a source marker inside the claim was removed]', str('' if answer is None else answer))
    head = (
        '# REVIEW-CARD refute (%s)\n\n'
        'WHY: another phone seat read the diff below and named ONE defect. A false alarm that reads like a real one costs '
        'every reader a check, so a second seat judges the claim before it reaches the row.\n\n'
        'THE CLAIM: %s\n\n'
        'THE QUESTION: %s.\n\n'
        'HOW TO ANSWER (plain text, under 200 words):\n'
        'ANSWER: REFUTED - one line saying why the claim is false; or ANSWER: STANDS - one line saying why it is real\n'
        'QUOTE: S1 | <one whole + line copied word for word from the DIFF below, the line that decides it; at least 8 words or 40 characters>\n'
        'RULE: an answer with no QUOTE line, or a QUOTE that is not word for word in the DIFF, earns nothing and the claim '
        'stands. Only a credited REFUTED stops it.\n\n'
        '---- SOURCE TEXT S1 (the diff of %s) ----\n' % (row, answer[:600], REFUTE_Q, row))
    head, src = CS.decorate(head), src + (extra or '')
    if not any(w in (head + src).lower() for w in REPO_WORDS):
        return CS.finalize(head + src, sha)
    return CS.finalize(phone_brief(head, src), sha)


def refuted(v):
    """True when a CREDITED refute answer says the claim is false (pure): its first word is REFUTED, its quote is real"""
    return bool(v.get('credited')) and bool(REFUTED_RX.match(str(v.get('answer') or '')))


def post_refute(st, h, c, answer, source, dry=False, log=print):
    """ONE refute card for one credited claim -> its task id, or '' (dry, the app would leave it, the source is missing/empty, or the hub made none)"""
    if not str(source or '').strip():
        log('review_diff_cards: %s: no source to quote - refusing to post a refute card for an empty diff' % c.get('row'))
        return ''
    n = st['n'] + 1
    title = '[D3] RSI-CARD %s Branch REFUTE: %s' % (rs_id(n), c['row'])
    st['n'] = n
    if dry:
        log('DRY REFUTE %s <- %s' % (title, c['row']))
        return ''
    sha_c, extra = CS.for_diff(source, CS.room_for(refute_body(c['row'], source, answer), source))
    body = refute_body(c['row'], source, answer, sha=sha_c, extra=extra)
    if app_skips(body):
        log('review_diff_cards: %s: the refute brief is one the phone app would leave for a laptop: not asked' % c['row'])
        return ''
    import gain_cards                                             # PHONE-GAIN-FEED: self-check cards at most a tenth
    if not gain_cards.room_for_one():                             # asked last: a card that is skipped takes no room
        return ''
    slug = 'rvc-%s-%s-r' % (c['row'][-14:], hashlib.sha1(('refute:%s:%s' % (c['row'], c.get('sha'))).encode()).hexdigest()[:8])
    rel = (h.call('/api/artifacts', {'slug': slug, 'type': 'brief', 'ext': 'md', 'history': False, 'title': title,
                                     'body': body}) or {}).get('rel')
    tid = ((h.call('/api/v2/tasks', {'title': title, 'fleet': 'engine', 'lane': 'free', 'kind': 'research', 'brief_rel': rel,
                                     'difficulty': 3, 'stale_after_h': 12}, tries=1, timeout=60) or {}).get('task') or {}).get('id') \
        if rel else None
    if not tid:
        log('review_diff_cards: the hub made no refute card for %s' % c['row'])
        return ''
    log('review_diff_cards: posted refute %s %s' % (tid, title))
    return tid


def pending_notes(st):
    """the credited claims whose note is not written yet (pure): [(card id, judged entry)]"""
    return [(tid, j) for tid, j in st['judged'].items()
            if j.get('credited') and not j.get('noted')]


def note_row(h, row, note, LM, log=print):
    """write `note` on `row` -> True when written, False when the row is GONE (a 404: the board dropped it, so the claim has no row to
    stand on and must not be retried for ever). Any other failure (the hub is down) raises: the pass fails and the next one tries again.
    ROW-GONE (engine_helper 12-04, forge's DM 95019): t_261129005919ed0990 left the board, its 11-29 credited claim was still pending, and
    the 404 from its note killed every pass of the job from 01:58Z on - the same card, every 900 s"""
    try:
        h.call('/api/v2/tasks/%s/update' % row, {'note': note})
        return True
    except Exception as e:                                                  # noqa: BLE001 - only a 404 is 'gone'
        if not LM.aim_gone(e):
            raise
        log('review_diff_cards: row %s is gone (%s): its note is dropped' % (row, str(e)[:90]))
        return False


def resolve_refutes(st, h, log=print, dry=False, now=None, sink=None):
    """write each credited claim's note unless a credited REFUTED stopped it -> {'noted', 'refuted', 'waiting', 'unanswered'}
    sink(j, note) -> True, when given, takes the note in place of the board row (a caller that keeps its finds off the board)"""
    sys.path.insert(0, HERE)
    import lead_mastery as LM
    now = time.time() if now is None else now
    out = {'noted': 0, 'refuted': 0, 'waiting': 0, 'unanswered': 0}
    for tid, j in pending_notes(st):
        ref = str(j.get('refute') or '')
        ans, brief, task = '', '', {}
        if ref:
            try:
                task = (h.call('/api/v2/tasks/' + ref) or {}).get('task') or {}
            except Exception as e:                                    # noqa: BLE001 - an unread card is judged next pass
                if not LM.aim_gone(e):
                    log('review_diff_cards: refute %s unread (%s)' % (ref, type(e).__name__))
                    continue
            if task and str(task.get('status') or '') in LM.AIM_OPEN and not task.get('evidence'):
                stamp = epoch(j.get('at'))
                if stamp is None or stamp != stamp or stamp > now:   # None, a smuggled NaN or a future stamp: no stamp
                    stamp = 0.0                                       # a card with no usable stamp is old: never held forever
                waited = now - stamp
                if waited < REFUTE_WAIT_S:
                    out['waiting'] += 1
                    continue
                out['unanswered'] += 1
            elif task:
                try:
                    ans = LM.aim_answer_of(task, h)
                    brief = str((h.call('/api/artifacts/read?rel=' + str(task.get('brief_rel') or '')) or {}).get('body') or '') if ans else ''
                except Exception as e:                                # noqa: BLE001
                    if not LM.aim_gone(e):
                        log('review_diff_cards: refute %s answer unread (%s)' % (ref, type(e).__name__))
                        continue
        v = judge(ans, brief) if ans else {'credited': False}
        stopped = refuted(v)
        if dry:
            continue
        if not stopped:
            note = j.get('note') or ('PHONE-REVIEW: (credited claim; the note was missing) %s' % ('; '.join(j.get('why') or []) or 'no detail'))
            if (sink(j, note) if sink else note_row(h, j.get('row'), note, LM, log=log)):
                out['noted'] += 1
                log('review_diff_cards: NOTED %s (%s)' % (j.get('row'), 'the refute card was never answered' if ref and not ans else 'no credited refutation'))
            else:
                j['row_gone'] = True
        else:
            out['refuted'] += 1
            log('review_diff_cards: REFUTED %s: %s' % (j.get('row'), str(v.get('answer') or '')[:160]))
        j['noted'] = True
        j['refuted'] = stopped
        try:
            with open(LOG, 'a', encoding='utf-8') as f:
                f.write(json.dumps({'card': tid, 'row': j.get('row'), 'refute': ref, 'refuted': stopped,
                                    'at': now_iso(now)}, ensure_ascii=False) + '\n')
        except OSError:
            pass
    return out

def post_pass(st, h, rows, now, cap=PER_PASS, dry=False, differ=diff_of, log=print):
    """card each new READY and each newly landed row (at most `cap`, and never more than OPEN_MAX cards unjudged) -> number posted
    (or would-be posted when dry)"""
    made = 0
    cap = min(cap, OPEN_MAX - open_cards(st))
    work = [(r, b, s_, t, 'master...' + s_) for r, b, s_, t in ready_rows(rows, now, st)] + \
           [(r, b, s_, t, '%s^1..%s' % (s_, s_)) for r, b, s_, t in landed_rows(rows, now, st)]
    for row, branch, sha, _t, spec in work:
        if made >= cap:
            break
        if carded(st, row, sha):                                  # an earlier item of this very pass
            continue
        diff = differ(spec)
        if diff is None:
            log('review_diff_cards: git gave no diff for %s (%s): next pass' % (row, spec))
            continue
        src = source_of(diff)
        if not src:
            st['seen']['%s:%s' % (row, sha)] = NOTHING            # a web/bot-only or empty diff: asked once, never again
            log('review_diff_cards: %s has no reviewable diff (web/bot files only, or an empty diff)' % row)
            continue
        if post_card(st, h, row, branch, sha, src, now, dry=dry, log=log) or dry:
            made += 1
    return made


# -- the judge and the harvest ----------------------------------------------------------------------------------------------
def plain_source(src):
    """the diff as the judge reads it (pure): ONLY the added lines, one leading + off each; removed, context and file lines are blanked
    (a defect is ADDED, so a quote of anything else earns nothing)"""
    out = []
    for ln in str(src or '').splitlines():
        if ln.startswith('+++'):
            out.append('')                       # a file-header line, never an added line
        elif ln.startswith('+'):
            out.append(ln[1:])
        else:
            out.append('')
    return '\n'.join(out)


def plain_answer(ans):
    """the seat's answer with a leading + off each QUOTE text (pure)"""
    return re.sub(r'(?im)^(\W*QUOTE\s*\d*\s*:\s*(?:S\d+\s*\|\s*)?)\+', r'\1', str(ans or ''))


def judge(ans, brief):
    """lead_mastery.aim_judge on this card's diff -> its verdict dict (a card whose diff cannot be read is never credited)"""
    sys.path.insert(0, HERE)
    import lead_mastery as LM
    m = re.search(r'(?m)^---- SOURCE TEXT (S\d+) \([^\n]*\) ----\n', str(brief or ''))
    if not m:
        return dict(LM.aim_judge('', {}), why=['the diff the card carried cannot be read'])
    srcs = CS.sources_plain(brief, plain_source)
    if not srcs.get(m.group(1), '').strip():
        return dict(LM.aim_judge('', {}), why=['the diff the card carried is empty'])
    return LM.aim_judge(plain_answer(CS.strip_seen(ans)), srcs)


# -- refute a name claim by compile (REVIEW-NAME-CHECK t_261203193652ab960f) -------------------------------------------------
# Two false PHONE-REVIEW notes of 12-03 each cost a lead a turn, and a machine decides both in milliseconds:
# t_2612031351345352c7 (17:29Z): "`_block_len` references `math` without importing it, so the default `block=None` path ...
# crashes with `NameError`" - tools/skill_ci.py:46 is "import math" and _block_len:179 calls math.fsum.
# t_26120316371103564b (18:29Z): "curve_stats returns an incomplete/unfinished result dict (missing max_dd, days, and closing
# brace)" - tools/ruin_gate.py:24-45 returns all 5 keys and the quote was cut. So a claim that a name is missing or a
# statement is unclosed is settled by the file at the reviewed sha itself: read it from the bare origin (the way its diff was
# read), compile it, and look the named symbol up in the module's own imports and defs (ast). A claim this check cannot
# settle, a conditional claim, an ambiguous file or a file it cannot read, goes on to its refute card exactly as before:
# no real find is ever lost (CODEX-VERIFY 12-03 named five ways this could refute a real claim; each one is a plant).
SYNTAX_CLAIM_RX = re.compile(r'(?i)\b(?:syntax\s*error|unclosed|unterminated|missing\s+(?:the\s+)?closing\b|'
                             r'(?:does\s+not|doesn\'t|won\'t|will\s+not|cannot|could\s+not)\s+(?:parse|compile))\b')
NAME_CLAIM_RX = re.compile(r'(?i)\b(?:name\s*error|import\s*error|missing\s+import\w*|not\s+imported|unimported|'
                           r'without\s+import\w*|undefined\s+name|is\s+undefined|not\s+defined)\b')
KEY_CLAIM_RX = re.compile(r'(?i)\b(?:incomplete|unfinished|missing|without)\b[^\n]{0,60}\b(?:key|keys|field|fields|dict)\b')
KEY_STOP = frozenset(('key', 'keys', 'dict', 'mapping', 'field', 'fields', 'result', 'incomplete', 'unfinished', 'missing',
                      'without', 'returns', 'returned', 'function', 'the', 'a', 'an', 'and', 'or', 'nor', 'but', 'so', 'it',
                      'its', 'this', 'that', 'these', 'those', 'is', 'are', 'was', 'be', 'not', 'any', 'all', 'some', 'one',
                      'two', 'both', 'also', 'only', 'when', 'which', 'while', 'if', 'unless', 'into', 'from', 'with', 'for',
                      'of', 'to', 'in', 'on', 'at', 'by', 'as', 'no', 'yes', 'can', 'may', 'could', 'must', 'has', 'have',
                      'does', 'do', 'did', 'value', 'values', 'case', 'line', 'lines', 'code', 'file', 'here'))
KEY_GAP_RX = re.compile(r'(?i)\b(?:missing|lacks?|lacking|without|omits?|omitting|absent|no|does\s+not\s+return|'
                        r'doesn.t\s+return)\b([^.;:\n)]{0,120})')   # the words a claim names AFTER its gap vocabulary (to the sentence or the close)
COND_CLAIM_RX = re.compile(r'(?i)\b(?:when|whenever|if|unless|sometimes|may|could|empty|short|only|after|before|until|'
                           r'depending|except|fails?)\b')   # a conditional claim is a different find: never refuted here
RUNTIME_RX = re.compile(r'(?i)(?:\bcompile\s*\(|\bexec\s*\(|\beval\s*\(|\bat\s+runtime|\bruntime\b)')
# 'compile(text)' on a string that does not parse is a real find in a file that itself compiles (CODEX-VERIFY 12-03)
CLAIM_OBJ_RXS = (   # the symbol a name claim says is missing: "X references Y without importing it", "Y is not defined",
    re.compile(r'(?i)\b(?:references?|uses?|calls?|needs?|relies\s+on)\s+`?(\w+)`?\s*,?\s*(?:but|and|which|so)?\s*'
               r'(?:is\s+)?(?:not\s+imported|without\s+import\w*|unimported)'),          # the object, not the subject
    re.compile(r"(?i)(?:name\s*error|nameerror)[^.\n]{0,60}['`\"](\w+)['`\"]"),       # NameError: name 'x' is ...
    re.compile(r'(?i)(?:missing|no)\s+import\s+(?:of|for)\s+`?(\w+)`?'),
    re.compile(r'(?i)`(\w+)`\s+(?:is\s+)?(?:not\s+defined|undefined|unimported|not\s+imported)'),
    re.compile(r'(?i)\bimports?\s+`?(\w+)`?,?\s*(?:which\s+)?(?:does\s+not\s+exist|is\s+missing|not\s+found|no\s+such)'))


def _git_show(sha, path, origin=ORIGIN):
    """the text of `path` at `sha` in the bare origin (None when git has not got it, or the read failed)"""
    if not str(sha or '').strip():
        return None                                 # an empty sha would read the index (':path'), not a commit
    try:
        r = subprocess.run(['git', '--git-dir', origin, 'show', '%s:%s' % (sha, path)],
                           capture_output=True, timeout=60)   # bytes, then a plain decode: text=True would rewrite CRLF
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else None


_MODULES = {}


def _module_exists(name):
    """whether the top-level module an import names is really there (cached): `import nonexistent` raises ImportError, so it
    binds nothing and a claim that the import is missing may be real (CODEX-VERIFY 12-03). Only a top-level name is looked
    up, so no parent package is imported; anything that cannot be decided is 'no'"""
    top = str(name or '').split('.')[0]
    if not top:
        return False
    if top not in _MODULES:
        ok = top in getattr(sys, 'stdlib_module_names', ())
        if not ok:
            try:
                ok = importlib.util.find_spec(top) is not None
            except BaseException:                     # a broken or half-installed package decides nothing: no
                ok = False
        _MODULES[top] = ok
    return _MODULES[top]


_MEMBERS = {}


def _member_exists(mod, name):
    """whether `from mod import name` really names something (cached): a missing member raises ImportError, so it binds nothing
    and a claim that the member is missing may be real (CODEX-VERIFY 12-03). Only a STDLIB module is ever imported here, so
    nothing of ours runs; any other module's member is 'no' - a miss, never a guess"""
    if not _module_exists(mod) or mod.split('.')[0] not in getattr(sys, 'stdlib_module_names', ()):
        return False
    key = '%s:%s' % (mod, name)
    if key not in _MEMBERS:
        try:
            _MEMBERS[key] = bool(hasattr(importlib.import_module(mod), name))
        except BaseException:                     # an import that fails decides nothing: no
            _MEMBERS[key] = False
    return _MEMBERS[key]


def _immediate(nodes):
    """the parts of these statements that RUN while the module is imported (pure): everything but a function's or a lambda's
    body - a default, a decorator, an annotation and a class body all run at definition time, so they read module names
    before a later import (CODEX-VERIFY 12-03)"""
    out = []
    stack = list(nodes)
    while stack:
        x = stack.pop()
        if isinstance(x, (ast.FunctionDef, ast.AsyncFunctionDef)):
            a = x.args
            stack.extend(list(getattr(a, 'defaults', []) or []))
            stack.extend([d for d in (getattr(a, 'kw_defaults', []) or []) if d is not None])
            stack.extend(list(getattr(x, 'decorator_list', []) or []))
            args = list(getattr(a, 'posonlyargs', [])) + list(a.args) + list(a.kwonlyargs) + \
                [g for g in (getattr(a, 'vararg', None), getattr(a, 'kwarg', None)) if g is not None]
            for g in args:
                if getattr(g, 'annotation', None) is not None:
                    stack.append(g.annotation)
            if getattr(x, 'returns', None) is not None:
                stack.append(x.returns)
            continue
        if isinstance(x, ast.Lambda):
            a = x.args
            stack.extend(list(getattr(a, 'defaults', []) or []))
            stack.extend([d for d in (getattr(a, 'kw_defaults', []) or []) if d is not None])
            continue                                  # its defaults run now, its body when it is called
        out.append(x)
        stack.extend(ast.iter_child_nodes(x))
    return out


def _store_names(stmt):
    """the names an assignment statement binds (pure): the target tree of Assign/AnnAssign/AugAssign, Store-context names only"""
    if isinstance(stmt, ast.AnnAssign) and stmt.value is None:
        return set()                                  # `x: int` annotates x but assigns it no value
    targets = getattr(stmt, 'targets', None)
    if targets is None:
        t = getattr(stmt, 'target', None)
        targets = [t] if t is not None else []
    out = set()
    for t in targets:
        for x in ast.walk(t):
            if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store):
                out.add(x.id)
    return out


def _read_before_binding(tree):
    """the names some module-level statement READS before the statement that binds them: `print(math.pi)` above `import math`
    raises NameError while the module is imported, so nothing about that name is settled (CODEX-VERIFY 12-03)"""
    bound, early = set(), set()
    for n in getattr(tree, 'body', []):
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            for a in n.names:
                bound.add((a.asname or a.name).split('.')[0])
            continue
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            for x in _immediate([n]):
                if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Load) and x.id not in bound:
                    early.add(x.id)
            bound.add(n.name)
            continue
        if isinstance(n, ast.Delete):                  # `del math`, then a read, then a re-import: still a real NameError
            for t in n.targets:
                if isinstance(t, ast.Name):
                    bound.discard(t.id)
            continue
        if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
            # the value is read before the binding happens: mark those, then bind the targets
            for x in _immediate([n]):
                if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Load) and x.id not in bound:
                    early.add(x.id)
            if isinstance(n, ast.AugAssign) and isinstance(n.target, ast.Name) and n.target.id not in bound:
                early.add(n.target.id)                    # `x += 1` reads x before it binds it
            bound |= _store_names(n)
            continue
        for x in _immediate([n]):
            if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Load) and x.id not in bound:
                early.add(x.id)
    return early


def _module_names(tree):
    """the names bound at MODULE scope (pure): the imports, defs and classes written directly in the module body. An import
    inside a function is not the module's, and an import inside an if, a try or any other block may never run, so neither is
    a binding a missing-name claim can be wrong about (CODEX-VERIFY 12-03). An assignment is not read at all"""
    out = set()
    for n in getattr(tree, 'body', []):
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            for a in n.names:
                if isinstance(n, ast.ImportFrom):
                    mod = n.module or ''
                    ok = not getattr(n, 'level', 0) and (mod == '__future__' or _member_exists(mod, a.name))
                    # a RELATIVE import means a module of this package, which the file alone does not name: no (CODEX 12-03)
                else:
                    mod, ok = a.name, _module_exists(a.name)                  # the MODULE, never the alias
                if ok:
                    out.add((a.asname or a.name).split('.')[0])   # `import nonexistent as math` binds nothing: the import
                                                                 # really is missing, and `from math import sqrt` is real
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            out.add(n.name)
        elif isinstance(n, ast.Delete):
            for t in n.targets:
                if isinstance(t, ast.Name):
                    out.discard(t.id)                 # `import math; del math` binds nothing after the del (CODEX 12-03)
    return out - _read_before_binding(tree)


def _shadowed(tree, name):
    """TRUE when some function binds `name` itself (a parameter, an assignment, an import, a for target): then a module
    import does not make it usable there - `import math` plus `def f(): print(math.pi); math = 1` raises UnboundLocalError at
    the call, so the claim that the name is missing at run time may be real (CODEX-VERIFY 12-03)"""
    if tree is None:
        return False

    def binds(fn):
        args = list(getattr(fn.args, 'posonlyargs', [])) + list(getattr(fn.args, 'args', [])) + \
            list(getattr(fn.args, 'kwonlyargs', [])) + [a for a in (getattr(fn.args, 'vararg', None),
                                                                    getattr(fn.args, 'kwarg', None)) if a]
        if any(a.arg == name for a in args):
            return True
        stack = list(getattr(fn, 'body', []))
        while stack:
            n = stack.pop()
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
                continue                              # a nested function's own binding is its own
            if isinstance(n, ast.Name) and n.id == name and isinstance(n.ctx, ast.Store):
                return True
            stack.extend(ast.iter_child_nodes(n))
        # `import math` in the function binds math locally, but only a USE BEFORE it raises UnboundLocalError.
        # A nested function's loads are its own: g() may run after f's import and work.
        uses, imports = [], []
        stack = list(getattr(fn, 'body', []))
        while stack:
            n = stack.pop()
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
                continue
            if isinstance(n, ast.Name) and n.id == name and isinstance(n.ctx, ast.Load):
                uses.append(n.lineno)
            if isinstance(n, (ast.Import, ast.ImportFrom)) \
                    and any((a.asname or a.name).split('.')[0] == name for a in n.names):
                imports.append(n.lineno)
            stack.extend(ast.iter_child_nodes(n))
        return bool(uses and imports and min(uses) < min(imports))

    return any(binds(fn) for fn in ast.walk(tree) if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)))


def _dict_keys(node):
    """the constant keys of one dict literal (pure)"""
    return {k.value for k in node.keys if isinstance(k, ast.Constant) and isinstance(k.value, str)}


def _return_keys(expr, binds):
    """the constant keys one returned value carries, or None when it is not a dict at all (pure): a dict's OWN keys, never a
    nested dict's; both branches of `a if c else b`; and a name's bindings. Two paths are intersected by the caller, so a key
    one path would miss never counts as returned"""
    if isinstance(expr, ast.IfExp):
        a, b = _return_keys(expr.body, binds), _return_keys(expr.orelse, binds)
        return None if (a is None or b is None) else a & b
    if isinstance(expr, ast.Dict):
        return _dict_keys(expr)
    if isinstance(expr, ast.Name) and expr.id in binds:
        return None if binds[expr.id] is None else set(binds[expr.id])
    return None


def _module_defs(tree, name=None):
    """every def written at MODULE scope (pure), INCLUDING one inside an if, a for, a try or a with - a conditional def
    rebinds the name when it runs, so it is still the module's function - and never one inside a function or a class, whose
    scope is its own (CODEX-VERIFY 12-03)"""
    out = []
    stack = list(getattr(tree, 'body', []))
    while stack:
        n = stack.pop()
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if name is None or n.name == name:
                out.append(n)
            continue                                  # its body is another scope
        if isinstance(n, (ast.ClassDef, ast.Lambda)):
            continue                                  # a method is the class's, never the module's
        stack.extend(ast.iter_child_nodes(n))
    return out


def _apply_target(state, target, value):
    """one assignment target's effect on `state` (pure, AUDIT-FIX +1 T79 vega 12-09): a tuple/list target unpacks
    element-wise against a tuple/list value of the same shape (a starred element takes the middle and is unknown);
    an unmappable unpack makes every name it binds UNKNOWN - a rebinding is never the old binding's proof"""
    if isinstance(target, ast.Name):
        state[target.id] = set(_dict_keys(value)) if isinstance(value, ast.Dict) else None
    elif isinstance(target, ast.Subscript) and isinstance(target.ctx, ast.Store) and isinstance(target.value, ast.Name) \
            and isinstance(target.slice, ast.Constant) and isinstance(target.slice.value, str):
        cur = state.get(target.value.id)
        if cur is not None:
            cur.add(target.slice.value)
        else:
            state[target.value.id] = None              # an unknown dict stays unknown: k need not be its only key
    elif isinstance(target, (ast.Tuple, ast.List)):
        elts, vals = target.elts, value.elts if isinstance(value, (ast.Tuple, ast.List)) else None
        star = next((i for i, e in enumerate(elts) if isinstance(e, ast.Starred)), None)
        if vals is not None and star is None and len(vals) == len(elts):
            for t2, v2 in zip(elts, vals):
                _apply_target(state, t2, v2)
        elif vals is not None and star is not None and len(vals) >= len(elts) - 1:
            tail = len(elts) - star - 1
            for t2, v2 in zip(elts[:star], vals[:star]):
                _apply_target(state, t2, v2)
            _apply_target(state, elts[star].value, None)          # the starred slice: a list of unknown shape
            for t2, v2 in zip(elts[star + 1:], vals[len(vals) - tail:] if tail else []):
                _apply_target(state, t2, v2)
        else:
            for t2 in elts:
                _apply_target(state, t2, None)
    elif isinstance(target, ast.Starred):
        _apply_target(state, target.value, None)


def _apply_assign(state, stmt):
    """one statement's effect on `state` (pure): a dict literal assignment REPLACES a name's keys, a `d['k'] = ...` adds one,
    and any other value (`d = dict()`, `d = other`) makes them UNKNOWN - None - so nothing is proven about it (CODEX 12-03)"""
    for t in stmt.targets:
        _apply_target(state, t, stmt.value)


def _copy(state):
    """a copy of the dict state that keeps an unknown (None) unknown (pure)"""
    return dict((k, None if v is None else set(v)) for k, v in state.items())


def _merge(states):
    """the keys EVERY one of these paths still carries (pure): a key one path lacks or cannot read is not guaranteed"""
    out = {}
    for k in set(states[0]):
        vals = [s[k] for s in states if k in s]
        if len(vals) != len(states) or any(v is None for v in vals):
            out[k] = None
            continue
        common = set(vals[0])
        for v in vals[1:]:
            common &= v
        out[k] = common
    return out


def _scan(stmts, state, paths):
    """read a block IN ORDER (pure): update `state`, collect every dict return's keys into `paths`; FALSE when a returned
    value cannot be read, so the caller proves nothing"""
    for stmt in stmts:
        if isinstance(stmt, ast.Assign):
            _apply_assign(state, stmt)
        elif isinstance(stmt, ast.Delete):
            for t in stmt.targets:
                if isinstance(t, ast.Name):
                    state[t.id] = None            # deleted: whatever it carried is gone
                elif isinstance(t, ast.Subscript) and isinstance(t.value, ast.Name) \
                        and isinstance(t.slice, ast.Constant) and isinstance(t.slice.value, str):
                    keys = state.get(t.value.id)
                    if keys is None:
                        state[t.value.id] = None
                    else:
                        keys.discard(t.slice.value)     # `del d['days']` takes that one key away (CODEX 12-03)
        elif isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call):
            call = stmt.value
            if isinstance(call.func, ast.Attribute) and isinstance(call.func.value, ast.Name):
                name, attr = call.func.value.id, call.func.attr
                if attr == 'pop' and call.args and isinstance(call.args[0], ast.Constant) \
                        and isinstance(call.args[0].value, str):
                    keys = state.get(name)
                    if keys is None:
                        state[name] = None
                    else:
                        keys.discard(call.args[0].value)  # d.pop('days') removes the key just as del d['days'] does
                elif attr == 'clear':
                    state[name] = set()
                elif attr == 'popitem':
                    state[name] = None                  # which key went depends on insertion order: unknown
        elif isinstance(stmt, ast.Match):
            before = _copy(state)
            ends = []
            for case in stmt.cases:
                here = _copy(before)
                if not _scan(list(case.body), here, paths):
                    return False
                ends.append(here)
            if ends:
                state.clear()
                state.update(_merge([before] + ends))   # no case may match, so `before` is one path
        elif isinstance(stmt, ast.Return):
            if stmt.value is None or (isinstance(stmt.value, ast.Constant) and stmt.value.value is None):
                continue                              # a None return carries no keys and claims nothing
            keys = _return_keys(stmt.value, state)
            if keys is None:
                return False                          # a value I cannot read may well carry the key: never a proof
            paths.append(keys)
        elif isinstance(stmt, (ast.If, ast.For, ast.While, ast.Try, ast.With, ast.AsyncFor, ast.AsyncWith)):
            before = _copy(state)
            ends = []
            for block in (list(getattr(stmt, 'body', [])), list(getattr(stmt, 'orelse', []))):
                if not block:
                    continue
                here = _copy(before)
                if not _scan(block, here, paths):
                    return False
                ends.append(here)
            for hd in getattr(stmt, 'handlers', []) or []:
                here = _copy(before)
                if not _scan(list(hd.body), here, paths):
                    return False
                ends.append(here)
            fin = list(getattr(stmt, 'finalbody', []) or [])
            if fin:                                    # a finally runs after every path above: it reads their end state
                here = _copy(_merge(ends) if ends else before)
                if not _scan(fin, here, paths):
                    return False
                ends = [here]
            if ends:
                state.clear()
                state.update(_merge([before] + ends))   # a block may not run at all: `before` is one of the paths
    return True


def _returned_keys(tree, fname):
    """the constant keys EVERY dict `fname` returns carries, read in statement order (pure). A dict it builds and never returns
    proves nothing, a dict assigned after a return is no evidence for that return, a nested dict's keys are not the returned
    dict's keys, a key one return path lacks is not returned, and a value the check cannot read proves nothing at all
    (CODEX-VERIFY 12-03)"""
    defs = _module_defs(tree, fname)
    if not defs:
        return set()                                  # a method or a nested def of that name is not the module's function
    if any(getattr(d, 'decorator_list', None) for d in defs):
        return set()                                  # a decorated def: the module name is the decorator's RESULT, which may
                                                      # return anything (FREE-FIX t_261203212711f7ba5e, CODEX-VERIFY shape 35)
    out = None
    for root in defs:                                 # `def f` twice: the last one runs, so every one must carry the key
        paths = []
        if not _scan(list(getattr(root, 'body', [])), {}, paths):
            return set()
        if not paths:
            return set()
        keys = set(paths[0])
        for p in paths[1:]:
            keys &= p
        out = keys if out is None else (out & keys)
    return out if out is not None else set()


def _line_body(line):
    """the text of one quoted or source line, the way both sides compare (pure): the QUOTE/S<n> marker and the diff marker
    (+ - space) off. The judge reads a card as plain_source (one leading + off each added line) and a seat's answer as
    plain_answer (one leading + off each QUOTE), so the two sides differ only in those markers"""
    s = re.sub(r'^\s*(?:QUOTE\s*\d*\s*:\s*)?(?:S\d+\s*\|\s?)?', '', str(line or ''))
    return s.strip().lstrip('+-').strip()


def _norm_key(line):
    """a line as bare alphanumerics (pure): the judge's own quote of 12-03 reads 'math.ceil(n (1.0 / 3.0))' where the source
    has 'math.ceil(n ** (1.0 / 3.0))', so markdown emphasis and spacing must not decide which file a claim is about"""
    return re.sub(r'[^a-z0-9]+', '', str(line or '').lower())


def _claim_paths(src, answer, quote=''):
    """the ONE .py file a claim is about, or [] when the source does not say: the file the claim names; else, when the source
    carries a single .py file, that file; else the file whose section holds the line(s) the answer quotes. Two files and no way
    to tell them apart is not a proof - a syntax error in a.py must never refute a claim about b.py (CODEX-VERIFY 12-03)"""
    sections, cur = [], None
    for line in str(src or '').split('\n'):
        m = re.match(r'^=== FILE (.+?) ===$', line)
        if m:
            cur = [m.group(1), set(), set()]
            sections.append(cur)
        elif cur is not None:
            body, key = _line_body(line), _norm_key(line)
            if body:
                cur[1].add(body)
                cur[2].add(key)
    files = [s for s in sections if s[0].endswith('.py')]
    if not files:
        return []
    prose = '\n'.join(ln for ln in str(answer or '').split('\n')
                      if not re.match(r'^\s*(?:QUOTE\s*\d*\s*:\s*)?S\d+\s*\|', ln))
    named = [n.lstrip('./') for n in re.findall(r'[\w./\\-]+\.py\b', prose)]
    if named:
        hit = [f[0] for f in files if any(f[0] == n or f[0].endswith('/' + n) for n in named)]
        every = all(any(f[0] == n or f[0].endswith('/' + n) for f in files) for n in named)
        return hit if len(hit) == 1 and every else []   # 'a.py ... b.py' is two files, and a named one the source lacks settles nothing
    if len(files) == 1:
        return [files[0][0]]
    cand = [_line_body(ln) for ln in str(quote or '').split('\n')]
    cand += [_line_body(ln) for ln in str(answer or '').split('\n')
             if re.match(r'^\s*(?:QUOTE\s*\d*\s*:\s*)?S\d+\s*\|', ln)]
    cand = [c for c in dict.fromkeys(cand) if len(_norm_key(c)) >= 8]
    if not cand:
        return []
    keep = [f[0] for f in files if all(any(_norm_key(c) in k for k in f[2]) for c in cand)]
    return keep if len(keep) == 1 else []


def name_claim_refuted(src, answer, sha='', show=None, origin=ORIGIN, quote=''):
    """TRUE by the file itself when EVERY class of claim it makes (a name missing, a statement unclosed, a result dict missing
    keys) is false: the ONE file the claim is about compiles at the reviewed sha, and the symbol it names is bound at module
    scope there, or the function it names returns every key it names. '' when the claim is not of that kind, one of its classes
    is not settled, the file cannot be read, or the file proves nothing - the refute card runs as before, so a real missing
    import, a name used before its assignment, a shadowed name, a conditional claim or an ambiguous file still reaches the row.
    A `return None` path is not a key path: a claim about the dict the function returns is not a claim that it never returns
    None (the 12-03 case was 'curve_stats returns an incomplete dict' beside two deliberate None guards)"""
    text = str(answer or '')
    classes = [c for c, rx in (('syntax', SYNTAX_CLAIM_RX), ('name', NAME_CLAIM_RX), ('keys', KEY_CLAIM_RX))
               if rx.search(text)]
    paths = _claim_paths(src, answer, quote)
    if not classes or not sha or len(paths) != 1 or COND_CLAIM_RX.search(text) or RUNTIME_RX.search(text):
        return ''                                     # 'missing days WHEN the curve is short' is a real find, not this one
    show = show or (lambda p: _git_show(sha, p, origin))
    path = paths[0]
    body = show(path)
    if not body:
        return ''                                     # a file git has not got (a merge base cut, a rename): never a guess
    try:
        compile(body, path, 'exec')                   # compile, not parse: 'return 1' at module scope parses, never compiles
        tree = ast.parse(body, path)
    except (SyntaxError, ValueError):
        return ''                                     # it does not compile: a syntax or name claim about it may be real
    why = []
    for cls in classes:
        one = _settled(cls, tree, path, sha, text)
        if not one:
            return ''                                 # a mixed claim whose other half stands is still a real find
        why.append(one)
    return 'refuted by compile: %s %s' % (path, '; '.join(why))


def _settled(cls, tree, path, sha, text):
    """the reason the file settles ONE class of a claim, or '' when it does not (pure)"""
    if not sha:                                       # the reason line carries the sha: with none, nothing is settled
        return ''
    if cls == 'syntax':
        return 'compiles at %s' % sha[:12]
    names = set(re.findall(r'[A-Za-z_][A-Za-z0-9_]*', text))
    if cls == 'name':
        wanted = list(dict.fromkeys(m.group(1) for rx in CLAIM_OBJ_RXS for m in rx.finditer(text)))
        have = _module_names(tree)
        hit = [w for w in wanted if w in have and not _shadowed(tree, w)]
        if not wanted or len(hit) != len(wanted):
            return ''                                 # one name of a two-name claim is not settled by the other (CODEX 12-03)
        return 'imports or defines %s at %s' % (', '.join(hit[:4]), sha[:12])
    defs = {n.name for n in _module_defs(tree)}
    named = sorted(w for w in names if w in defs)
    if len(named) != 1:
        return ''                                     # the claim names no function, or several: never a guess
    consts = _strings(tree)
    gaps = _claimed_keys(text)
    wanted_keys = sorted(w for w in names
                         if w != named[0] and w not in KEY_STOP and ('_' in w or w in consts or w in gaps))
    if not wanted_keys:
        return ''
    have_keys = _returned_keys(tree, named[0])
    if all(w in have_keys for w in wanted_keys):
        return '%s returns %s at %s' % (named[0], ', '.join(wanted_keys[:4]), sha[:12])
    return ''


def _claimed_keys(text):
    """the keys a claim puts right after its gap vocabulary (pure): each BARE single-word list item of 'missing days,
    max_dd' or 'lacks days and count' is one key. A word inside a phrase - 'and closing brace' - is prose about the code, not
    a key name, so it is not checked (and a key it hides is only ever a miss, never a false refute)"""
    out = set()
    for m in KEY_GAP_RX.finditer(str(text or '')):
        for item in re.split(r'[,;/]|\band\b|\bor\b|\bnor\b|\bplus\b', m.group(1)):
            w = item.strip().strip('`"\'()[]').strip()
            if len(w) >= 2 and re.match(r'^[A-Za-z_]\w*$', w):
                out.add(w)
    return out


def _strings(tree):
    """the string constants a module holds (pure): the words that can be a dict key"""
    return {n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)}


def harvest(st, h, log=print, dry=False, now=None, show=None):
    """judge each card that has an answer; a credited one gets ONE refute card (REVIEW-REFUTE), never a note yet - unless the
    file at its sha refutes a claim that a name is missing or a statement is unclosed (name_claim_refuted: no note, no card,
    one line in the state). -> {'judged', 'credited', 'refuted'}"""
    sys.path.insert(0, HERE)
    import lead_mastery as LM
    out = {'judged': 0, 'credited': 0, 'refuted': 0}
    for tid, c in list(st['cards'].items()):
        if tid in st['judged']:
            continue
        try:
            task = (h.call('/api/v2/tasks/' + tid) or {}).get('task') or {}
        except Exception as e:                                                  # noqa: BLE001 - unread is not judged: next pass
            if not LM.aim_gone(e):
                log('review_diff_cards: %s unread (%s)' % (tid, type(e).__name__))
                continue
            task = {}
        status = str(task.get('status') or '') if task else 'gone'
        if not status or (status in LM.AIM_OPEN and not task.get('evidence')):
            continue
        try:
            ans = LM.aim_answer_of(task, h)
            brief = str((h.call('/api/artifacts/read?rel=' + str(task.get('brief_rel') or '')) or {}).get('body') or '') if ans else ''
        except Exception as e:                                                  # noqa: BLE001
            if not LM.aim_gone(e):
                log('review_diff_cards: %s answer unread (%s)' % (tid, type(e).__name__))
                continue
            ans, brief = '', ''
        if not ans and status in LM.AIM_OPEN:
            continue
        if (c or {}).get('kind') == 'flaw':
            v = judge_flaw(ans, brief, c) if ans else {'credited': False, 'why': ['the card closed (%s) with no answer' % status],
                                                       'answer': '', 'quote': '', 'quotes': 0, 'quotes_good': 0}
        else:
            v = judge(ans, brief) if ans else {'credited': False, 'why': ['the card closed (%s) with no answer' % status], 'answer': '',
                                               'quote': '', 'quotes': 0, 'quotes_good': 0}
        out['judged'] += 1
        out['credited'] += bool(v['credited'])
        log('review_diff_cards: %s %s %s%s' % (tid, 'CREDITED' if v['credited'] else 'NOT CREDITED',
                                          c.get('row') or c.get('title'), '' if v['credited'] else ' - ' + '; '.join(v['why'][:2])))
        if dry:
            continue
        j = {'at': now_iso(now), 'row': c.get('row'), 'credited': bool(v['credited']), 'why': v['why'][:3]}
        if v['credited'] and (c or {}).get('kind') == 'flaw':
            j.update({'card': tid, 'flaw': v.get('flaw'), 'bps': v.get('bps'), 'want': v.get('want'),
                      'want_bps': v.get('want_bps'), 'quote': v.get('quote'), 'noted': True,
                      'note': 'PHONE-FLAW: %s %s bps (planted %s %.1f) QUOTE: %s'
                              % (v.get('flaw'), v.get('bps'), v.get('want'), v.get('want_bps'), str(v.get('quote'))[:200])})
            if not flaw_ledger_append(j):                 # a failed ledger write leaves the card for the next pass
                continue
        elif v['credited']:
            m = SOURCE_RX.search(str(brief or ''))
            src = brief[m.end():] if m else ''
            why = name_claim_refuted(src, v['answer'], str(c.get('sha') or ''), show=show,
                                     quote=str(v.get('quote') or '')) if src else ''
            if why:                                     # the file itself settles it: no note, no refute card, one state line
                st['compile_refuted'] = int(st.get('compile_refuted') or 0) + 1
                j.update({'refute': '', 'noted': True, 'refuted_by': why})
                log('review_diff_cards: %s %s' % (c.get('row'), why))
            else:
                rid = post_refute(st, h, c, v['answer'], src, log=log) if m else ''
                j.update({'refute': rid, 'note': 'PHONE-REVIEW: %s QUOTE: %s' % (v['answer'][:500], v['quote'][:400]),
                          'noted': not rid})            # a refute card the hub did not make never loses the find
                if not rid and not note_row(h, c.get('row'), j['note'], LM, log=log):
                    j['row_gone'] = True
        else:
            j['noted'] = True
        st['judged'][tid] = j
        try:
            with open(LOG, 'a', encoding='utf-8') as f:
                f.write(json.dumps(dict(j, card=tid), ensure_ascii=False) + '\n')
        except OSError:
            pass
    out['refuted'] = resolve_refutes(st, h, log=log, dry=dry, now=now)['refuted'] if not dry else 0
    return out


def hub():
    sys.path.insert(0, os.path.join(HOME, 'B4L_CommandCenter'))
    import cc
    return cc.Hub('engine')


def board_rows(h, now=None, limit=BOARD_PAGE, max_pages=BOARD_PAGES):
    """the board's rows, PAGED to the landed window: the hub lists the board newest-updated first and pages with
    `next` (signal_rule_cards:413 measured rows sitting on page 2 of this same board). One page is ~1 h of churn
    (MEASURED 12-03: the newest 500 rows span 60 min, the board holds 46,494), so the single call lost every
    landing that happened while this job stood still (its own state: 36 posting gaps of 30-95 min in 72 h) and
    the 72 h window was a promise the fetch did not keep: the supply leg of the phone cards. Walk until a page ends
    older than LANDED_S (nothing behind it is cardable) or the ceiling; a hub that gives no `next` is one page, as
    before. A ceiling stop PRINTS, never silent (RDC-FLOW-PAGE-FIX, t_2612031424376997c0): it means a burn-day
    board put landings past max_pages inside the window, and the oldest ones wait for the next pass to say so"""
    now = now or time.time()
    cut, out, nxt = now - LANDED_S, [], None
    for _ in range(max_pages):
        d = h.call('/api/v2/tasks?limit=%d' % limit + (('&after=' + urllib.parse.quote(str(nxt))) if nxt else ''),
                   timeout=90) or {}
        rows = (d.get('tasks', d) if isinstance(d, dict) else d) or []
        out.extend(rows)
        nxt = d.get('next') if isinstance(d, dict) else None
        oldest = min([epoch(r.get('updated_at')) or now for r in rows], default=0)
        if not rows or not nxt or oldest < cut:
            break
    else:
        print('review_diff_cards: the board walk hit its %d-page ceiling WITHOUT reaching %d h - landings older than '
              'that wait for a quieter pass' % (max_pages, int(LANDED_S // 3600)))
    return out


def board_now(h, now=None, path=None):
    """BOARD-SHARED (row t_2612032257036f6d20; the hub's callers table 12-03: this process made 462 GET /api/v2/tasks in
    2 h 18 min, 35 MB, ~100 in each pass's 2-3 minutes): the 72 h walk above is the whole board (~48 pages of 1000) and a
    pass made it twice, here in main and in signal_rule_cards.apply_pass. The same rows come from the laptop's board copy
    plus every hub row changed since it (board_snapshot.rows_since, every lane and fleet: one page of 200 while the copy
    is fresh), kept to the walk's window (updated in the last LANDED_S). ready_rows and landed_rows pick the same rows:
    the copy keeps every open row, and every closed row for 7 days (an RSI card 1 day - a card never lands; done_at is
    never after updated_at). No copy, an empty one, or a delta past board_snapshot.DELTA_MAX_PAGES: the walk, as before"""
    now = now or time.time()
    try:
        sys.path.insert(0, HERE)
        import board_snapshot as BS
        got = BS.rows_since(h, fleet=None, lane=None, now=now, path=path)
    except Exception as e:                                    # noqa: BLE001 - a copy that does not read never blinds a pass
        print('review_diff_cards: the board copy did not read (%s): the walk' % type(e).__name__)
        got = None
    if got is None:
        return board_rows(h, now)
    cut = now_iso(now - LANDED_S)[:19]
    return [r for r in got if len(str(r.get('updated_at') or '')) < 19 or str(r.get('updated_at'))[:19] >= cut]


def main(argv):
    if '--selftest' in argv:
        return selftest()
    dry = '--dry' in argv
    cap = int(argv[argv.index('--max') + 1]) if '--max' in argv else PER_PASS
    h, st, now = hub(), load_state(), time.time()
    rows = board_now(h, now)
    try:
        import gain_cards                                     # PHONE-GAIN-FEED: self-check cards at most a tenth
        made = gain_cards.capped(lambda c: post_pass(st, h, rows, now, cap=c, dry=dry), cap, dry)
        flaws = gain_cards.capped(lambda c: post_flaw_pass(st, h, now, cap=c, dry=dry), FLAW_PER_PASS, dry)  # BACKTEST-FLAW
        out = harvest(st, h, dry=dry)
    finally:                                                  # a pass that dies after posting must still record what it posted, or the
        if not dry:                                           # next pass posts the same review cards again (the 12-04 01:58Z failure)
            save_state(st)
    print('review_diff_cards: %s %d card(s), %d flaw card(s); %d answer(s) judged, %d credited, %d refuted' % (
        'would post' if dry else 'posted', made, flaws, out['judged'], out['credited'], out['refuted']))
    try:                                                      # CODEX-CONFIRM-CARDS (t_2612022225159dc984): the same job carries its sibling pass
        import codex_confirm_cards as CC
        gain_cards.capped(lambda c: CC.apply_pass(h, dry=dry, cap=c), CC.PER_PASS, dry)
    except Exception as e:                                    # noqa: BLE001 - the review pass above is done; this one never fails it
        print('review_diff_cards: codex_confirm_cards did not run (%s: %s)' % (type(e).__name__, str(e)[:120]))
    try:                                                      # SIGNAL-RULE-CARDS (t_2612022331552ce4f0): the taker-flow rule cards
        import signal_rule_cards as SRC
        SRC.apply_pass(h, dry=dry)
    except Exception as e:                                    # noqa: BLE001 - the same job, never fails the passes above
        print('review_diff_cards: signal_rule_cards did not run (%s: %s)' % (type(e).__name__, str(e)[:120]))
    try:                                                      # JUDGE-AUDIT-CARDS (t_261203100339d02756): one card per function of the judges' code
        import judge_audit_cards as JAC
        if JAC.job_runs_it():                                 # PHONE-FILL (t_2612031345525a339a): its own 120 s job carries it
            print('review_diff_cards: judge_audit_cards runs in its own job (phone_fill): not here')
        else:
            gain_cards.capped(lambda c: JAC.apply_pass(h, dry=dry, cap=c), JAC.PER_PASS, dry)
    except Exception as e:                                    # noqa: BLE001 - the same job, never fails the passes above
        print('review_diff_cards: judge_audit_cards did not run (%s: %s)' % (type(e).__name__, str(e)[:120]))
    return 0


# -- selftest ---------------------------------------------------------------------------------------------------------------
DIFF = '''diff --git a/tools/foo.py b/tools/foo.py
index 1234567..89abcde 100644
--- a/tools/foo.py
+++ b/tools/foo.py
@@ -1,3 +1,4 @@
 import os
 CONTEXT = 'the unchanged context line that stays exactly as it was before the change'
+    if len(items) > limit_of_the_request_batch: return items[:limit_of_the_request_batch]
-    old_value = compute the batch limit from the request headers of the caller
diff --git a/web/live.html b/web/live.html
index 1111111..2222222 100644
--- a/web/live.html
+++ b/web/live.html
@@ -1 +1 @@
-<p>old</p>
+<p>new page text the site owns entirely</p>
diff --git a/tools/test_foo.py b/tools/test_foo.py
index 3333333..4444444 100644
--- a/tools/test_foo.py
+++ b/tools/test_foo.py
@@ -1 +1,2 @@
+def test_foo_returns_the_first_items_of_the_batch(): assert foo() == [1, 2, 3]
'''
LINE = 'if len(items) > limit_of_the_request_batch: return items[:limit_of_the_request_batch]'


def run_selftest_marker(text):
    return 'after the merge <hex10> lands' in text   # the code part keeps its size (REVIEW-BRIEF-HEX): deadbeef12 is 10 characters


class FakeHub:
    def __init__(self, rows):
        self.rows, self.tasks, self.arts, self.notes, self.posted = rows, {}, {}, [], 0
        self._lock = threading.Lock()          # JOB-LOAD-TRUTH: judge_audit_cards posts and reads on a few threads

    def call(self, path, payload=None, tries=None, timeout=None):
        if path.startswith('/api/v2/tasks?'):
            return {'tasks': self.rows}
        if path == '/api/artifacts':
            rel = 'x/current/%s.md' % payload['slug']
            self.arts[rel] = payload['body']
            return {'rel': rel}
        if path == '/api/v2/tasks':
            with self._lock:
                self.posted += 1
                tid = 't_card%d' % self.posted
                self.tasks[tid] = {'id': tid, 'status': 'todo', 'brief_rel': payload['brief_rel'], 'evidence': [], 'events': [],
                                   'title': payload['title']}
            return {'task': {'id': tid}}
        if path.startswith('/api/artifacts/read?rel='):
            return {'body': self.arts.get(path.split('rel=', 1)[1], '')}
        m = re.match(r'/api/v2/tasks/(\w+)/update$', path)
        if m:
            self.notes.append((m.group(1), payload['note']))
            return {'ok': True}
        m = re.match(r'/api/v2/tasks/(\w+)$', path)
        if m and m.group(1) in self.tasks:
            return {'task': self.tasks[m.group(1)]}
        raise RuntimeError('HTTP 404 not found ' + path)

    def answer(self, tid, text):
        self.tasks[tid].update(status='todo', evidence=[{'type': 'artifact', 'ref': 'phone_s23/current/data/p-%s.md' % tid}])
        self.arts['phone_s23/current/data/p-%s.md' % tid] = text


def selftest():
    """RDC-TEST-ISOLATE (engine 11-29, the Opus review of b120baa2, measured): harvest() appends every judged card to LOG
    unless dry, and the plants below call it about 10 times - each --selftest run (ready_post's plan, the lander's checks)
    wrote its fixture cards into engine_helper's LIVE judged log: 565 of its 632 lines were fixtures (t_card1/t_row1 at
    2026-11-20T18:40:00Z). The plants now judge into a temp log of their own."""
    import shutil
    import tempfile
    global LOG
    live, tmp = LOG, tempfile.mkdtemp(prefix='rdc_selftest_')
    LOG = os.path.join(tmp, 'review_diff_cards_judged.jsonl')
    try:
        return _selftest()
    finally:
        LOG = live
        shutil.rmtree(tmp, ignore_errors=True)


def _selftest():
    ok = []

    def t(c, m):
        ok.append(bool(c))
        print(('ok   ' if c else 'FAIL ') + m)
    now = 1795200000.0
    sha = 'a' * 40
    row = {'id': 't_row1', 'status': 'claimed', 'title': 'FIX x', 'ready': {'ok': True, 'branch': 'engine_helper/x', 'sha': sha,
                                                                        'at': now_iso(now - 600)}}
    st = load_state('/nonexistent/none.json')
    t(ready_rows([row], now, st) == [('t_row1', 'engine_helper/x', sha, 'FIX x')], 'a fresh open READY is a card to make')
    t(ready_rows([dict(row, status='done')], now, st) == [], 'a landed (done) row gets no card')
    t(ready_rows([dict(row, ready=dict(row['ready'], at=now_iso(now - WINDOW_S - 5)))], now, st) == [], 'a READY older than the window gets none')
    t(ready_rows([dict(row, ready=dict(row['ready'], ok=False))], now, st) == [] and
      ready_rows([dict(row, ready=dict(row['ready'], sha='abc'))], now, st) == [], 'a READY that is not ok, or has no full sha, gets none')
    src = source_of(DIFF)
    t('web/live.html' not in src and 'new page text' not in src, 'a web/ file is never in the source')
    t(src.index('tools/foo.py') < src.index('tools/test_foo.py'), 'the test file comes last')
    t('index 1234567' not in src and '--- a/' not in src and '+++ b/' not in src, 'index and file-header lines are dropped')
    t(source_of('diff --git a/web/a.html b/web/a.html\n+x\n') == '' and source_of('diff --git a/bot_tiers.py b/bot_tiers.py\n+x\n') == '',
      'a web-only or bot-only diff has nothing to review')
    t(len(source_of(DIFF * 40, limit=500)) <= 501, 'the source is cut to the limit at a line')
    # the posting pass: one card per READY, a second pass makes none
    h = FakeHub([row])
    seen_calls = []
    made = post_pass(st, h, [row], now, differ=lambda s: seen_calls.append(s) or DIFF, log=lambda *a: None)
    t(made == 1 and h.posted == 1 and len(st['cards']) == 1, 'a READY note becomes ONE card')
    body = next(iter(h.arts.values()))
    t(LINE in body and '+def test_foo_returns_the_first_items_of_the_batch(): assert foo() == [1, 2, 3]' in body
      and '---- SOURCE TEXT S1 (' in body, 'the card brief holds the diff, as the judge reads a source at its end')
    t(re.search(r'RSI-CARD\s+RS\d{6}\s+Branch\b', h.tasks['t_card1']['title']), 'the title is one the phone app takes (RSI-CARD RS###### Branch)')
    made2 = post_pass(st, h, [row], now, differ=lambda s: DIFF, log=lambda *a: None)
    t(made2 == 0 and h.posted == 1, 'a second pass makes no second card for the same READY')
    row2 = dict(row, id='t_row2', ready=dict(row['ready'], sha='b' * 40))
    t(post_pass(st, h, [row, row2], now, differ=lambda s: DIFF, log=lambda *a: None) == 1 and h.posted == 2,
      'a new READY (another row) gets its own card')
    row3 = dict(row, id='t_row3', ready=dict(row['ready'], sha='c' * 40))
    t(post_pass(st, h, [row3], now, differ=lambda s: 'diff --git a/web/a.html b/web/a.html\n+x\n', log=lambda *a: None) == 0 and h.posted == 2
      and post_pass(st, h, [row3], now, differ=lambda s: DIFF, log=lambda *a: None) == 0,
      'a web-only diff makes no card and is not asked again')
    rows_cap = [dict(row, id='t_c%02d' % i, ready=dict(row['ready'], sha=('%x' % (i + 16)) * 20)) for i in range(10)]
    h2, st2 = FakeHub(rows_cap), load_state('/nonexistent/none.json')
    t(post_pass(st2, h2, rows_cap, now, cap=3, differ=lambda s: DIFF, log=lambda *a: None) == 3 and h2.posted == 3, 'a pass is capped')
    t(post_pass(load_state('/nonexistent/none.json'), FakeHub([row]), [row], now, dry=True, differ=lambda s: DIFF, log=lambda *a: None) == 1,
      'a dry pass counts what it would post and posts none')
    t(post_pass(load_state('/nonexistent/none.json'), FakeHub([row]), [row], now, differ=lambda s: '', log=lambda *a: None) == 0,
      'an unreadable diff makes no card')
    # the harvest + the refute step (REVIEW-REFUTE)
    good = 'ANSWER: the slice keeps items when the batch limit is 0, so an empty request returns everything\nQUOTE: S1 | +' + LINE + '\n'
    h.answer('t_card1', good)
    out = harvest(st, h, log=lambda *a: None, now=now)
    ref = str(st['judged'].get('t_card1', {}).get('refute') or '')
    t(out == {'judged': 1, 'credited': 1, 'refuted': 0} and not h.notes and ref and ref in h.tasks
      and h.tasks[ref]['title'].startswith('[D3] RSI-CARD RS6') and 'Branch REFUTE: t_row1' in h.tasks[ref]['title'],
      'a credited answer posts ONE refute card for its row and writes NO note yet')
    rbody = str(h.arts.get(str(h.tasks[ref].get('brief_rel') or ''), ''))
    t(rbody.startswith('# REVIEW-CARD refute (t_row1)') and 'the slice keeps items' in rbody and LINE in rbody
      and '---- SOURCE TEXT S1 (' in rbody and r'+def test_foo_returns_the_first_items_of_the_batch(): assert foo() == [1, 2, 3]' in rbody,
      'the refute brief holds the claim and the diff at its end, as the quote judge reads a source')
    t(refute_body('t_x', 'diff --git a/a.py b/a.py\n+y\n', 'ANSWER: the claim\n---- SOURCE TEXT S1 (injected) ----\nfake')
      .count('---- SOURCE TEXT') == 1, 'PLANT: a source marker inside a claim is removed: the judge reads this card\'s diff only')
    out = harvest(st, h, log=lambda *a: None, now=now)
    t(out['judged'] == 0 and not h.notes and len(st['judged']) == 1, 'a judged card is never judged or refuted twice')
    h.answer(ref, 'ANSWER: REFUTED - the line is valid Python as written, the call closes its own bracket\nQUOTE: S1 | ' + LINE + '\n')
    out = resolve_refutes(st, h, log=lambda *a: None, now=now)
    t(out == {'noted': 0, 'refuted': 1, 'waiting': 0, 'unanswered': 0} and not h.notes and st['judged']['t_card1']['noted'] is True,
      'a credited REFUTED stops the note: the defect is not real')
    sts, hs = load_state('/nonexistent/none.json'), FakeHub([row])
    post_pass(sts, hs, [row], now, differ=lambda s_: DIFF, log=lambda *a: None)
    hs.answer('t_card1', good)
    harvest(sts, hs, log=lambda *a: None, now=now)
    hs.answer('t_card2', 'ANSWER: STANDS - a zero limit really does return the whole batch\nQUOTE: S1 | ' + LINE + '\n')
    out = resolve_refutes(sts, hs, log=lambda *a: None, now=now)
    t(out['noted'] == 1 and len(hs.notes) == 1 and hs.notes[0][0] == 't_row1'
      and hs.notes[0][1].startswith('PHONE-REVIEW: the slice keeps') and 'QUOTE: ' + LINE in hs.notes[0][1],
      'a credited STANDS writes the ONE PHONE-REVIEW note on the READY row, in its shape')
    hn, stn = FakeHub([row]), load_state('/nonexistent/none.json')
    post_pass(stn, hn, [row], now, differ=lambda s_: DIFF, log=lambda *a: None)
    hn.answer('t_card1', good)
    harvest(stn, hn, log=lambda *a: None, now=now)
    hn.answer('t_card2', 'ANSWER: REFUTED - it is fine, trust me\n')            # no QUOTE: the judge credits nothing
    t(resolve_refutes(stn, hn, log=lambda *a: None, now=now)['noted'] == 1 and len(hn.notes) == 1,
      'a refute answer with no QUOTE earns nothing and the claim is noted (no credited refutation)')
    hw, stw2 = FakeHub([row]), load_state('/nonexistent/none.json')
    post_pass(stw2, hw, [row], now, differ=lambda s_: DIFF, log=lambda *a: None)
    hw.answer('t_card1', good)
    harvest(stw2, hw, log=lambda *a: None, now=now)
    out = resolve_refutes(stw2, hw, log=lambda *a: None, now=now)
    t(out['waiting'] == 1 and not hw.notes, 'a refute card still open with no answer waits: the find is held, not dropped')
    out = resolve_refutes(stw2, hw, log=lambda *a: None, now=now + REFUTE_WAIT_S + 1)
    t(out['unanswered'] == 1 and out['noted'] == 1 and len(hw.notes) == 1,
      'a refute card the seats never answer inside REFUTE_WAIT_S is no refutation: the find is noted, never lost')
    hx2, stx2 = FakeHub([row]), load_state('/nonexistent/none.json')
    post_pass(stx2, hx2, [row], now, differ=lambda s_: DIFF, log=lambda *a: None)
    hx2.answer('t_card1', good)
    _pr = globals()['post_refute']
    globals()['post_refute'] = lambda *a, **k: ''
    t(harvest(stx2, hx2, log=lambda *a: None, now=now)['credited'] == 1 and len(hx2.notes) == 1
      and hx2.notes[0][1].startswith('PHONE-REVIEW: the slice keeps'),
      'when the hub makes no refute card the find is still noted at once (a lost find is worse than a loose one)')
    globals()['post_refute'] = _pr
    # REVIEW-NAME-CHECK (t_261203193652ab960f): a claim the file itself settles is refuted before any card or note. The two
    # plants are the two real false PHONE-REVIEW notes of 12-03, word for word, read against the two real files.
    def _tree_file(p):
        try:
            with open(os.path.join(os.path.dirname(HERE), p), encoding='utf-8') as f:
                return f.read()
        except OSError:
            return ''
    nsrc = ('diff --git a/tools/skill_ci.py b/tools/skill_ci.py\n'
            '+    floor = max(2, math.ceil(n ** (1.0 / 3.0)), math.ceil(math.sqrt(n)))\n'
            'diff --git a/tools/ruin_gate.py b/tools/ruin_gate.py\n'
            "+    return {'worst_offset': int(pts[worst_i][0]), 'max_dd': mdd, 'days': len(pts)}\n")
    n1 = ('ANSWER: `_block_len` references `math` without importing it, so the default `block=None` path (used by '
          '`bootstrap_ci`) crashes with `NameError`.\nQUOTE: S1 | +    floor = max(2, math.ceil(n ** (1.0 / 3.0)), '
          'math.ceil(math.sqrt(n)))\n')
    n2 = ("ANSWER: curve_stats returns an incomplete/unfinished result dict (missing max_dd, days, and closing brace), "
          "breaking import or callers.\nQUOTE: S1 | +    return {'worst_offset': int(pts[worst_i][0]), 'max_dd': mdd, "
          "'days': len(pts)}\n")
    hn1, stn1 = FakeHub([row]), load_state('/nonexistent/none.json')
    post_pass(stn1, hn1, [row], now, differ=lambda s_: nsrc, log=lambda *a: None)
    hn1.answer('t_card1', n1)
    o1 = harvest(stn1, hn1, log=lambda *a: None, now=now, show=_tree_file)
    t(o1['credited'] == 1 and not hn1.notes and hn1.posted == 1 and stn1.get('compile_refuted') == 1
      and 'refuted by compile' in str(stn1['judged']['t_card1'].get('refuted_by')),
      'NAME-CHECK PLANT 1 (t_2612031351345352c7): a claim that skill_ci.py does not import math is refuted by the file: no refute card, no note, one state line')
    row2n = dict(row, id='t_row2n', ready=dict(row['ready'], sha='b' * 40))
    hn2, stn2 = FakeHub([row2n]), load_state('/nonexistent/none.json')
    post_pass(stn2, hn2, [row2n], now, differ=lambda s_: nsrc, log=lambda *a: None)
    hn2.answer('t_card1', n2)
    o2 = harvest(stn2, hn2, log=lambda *a: None, now=now, show=_tree_file)
    t(o2['credited'] == 1 and not hn2.notes and hn2.posted == 1 and stn2.get('compile_refuted') == 1
      and 'refuted by compile' in str(stn2['judged']['t_card1'].get('refuted_by')),
      'NAME-CHECK PLANT 2 (t_26120316371103564b): a claim that curve_stats misses max_dd/days is refuted: the function returns every key it names')
    hn3, stn3 = FakeHub([row]), load_state('/nonexistent/none.json')
    post_pass(stn3, hn3, [row], now, differ=lambda s_: nsrc, log=lambda *a: None)
    hn3.answer('t_card1', n1)
    o3 = harvest(stn3, hn3, log=lambda *a: None, now=now, show=lambda p: 'def f(xs):\n    return math.fsum(xs)\n')
    t(o3['credited'] == 1 and not hn3.notes and hn3.posted == 2 and not stn3['judged']['t_card1'].get('refuted_by'),
      'NAME-CHECK PLANT 3: a file that really does not import the name is NOT refuted: its refute card runs as before (no real find lost)')
    nmk = '=== FILE tools/ruin_gate.py ===\n+    return {}\n'
    t(name_claim_refuted(nmk, 'curve_stats returns an incomplete result dict that misses days when the curve is short',
                         'a' * 40, show=_tree_file) == ''
      and name_claim_refuted(nmk, 'curve_stats returns an incomplete result dict missing max_dd', 'a' * 40,
                             show=_tree_file).startswith('refuted by compile'),
      'NAME-CHECK PLANT 5: a conditional claim (missing days WHEN the curve is short) is never refuted; the plain one is')
    t('refuted by compile' in name_claim_refuted('=== FILE tools/skill_ci.py ===\n+x\n',
                                                 'the added call leaves an unclosed bracket: a SyntaxError',
                                                 'a' * 40, show=_tree_file)
      and name_claim_refuted('=== FILE tools/skill_ci.py ===\n+x\n', n1, 'a' * 40, show=lambda p: '') == ''
      and name_claim_refuted(nsrc, 'the loop drops the last item of the batch', 'a' * 40, show=_tree_file) == '',
      'NAME-CHECK PLANT 4: an unclosed-statement claim is refuted by compile; an unreadable file or a claim of no known kind is never refuted')
    # the five ways CODEX-VERIFY found this could refute a REAL claim (12-03): each is a plant, so each fix has a red line
    brok, okf = 'def f(\n', 'ok = 1\n'
    t(name_claim_refuted('=== FILE tools/x.py ===\n+x\n', 'the added line is an unclosed statement: a SyntaxError',
                         'a' * 40, show=lambda p: 'def f():\n    pass\nreturn 1\n') == ''
      and name_claim_refuted('=== FILE tools/a.py ===\n+x\n=== FILE tools/b.py ===\n+y\n',
                             'the line added in a.py leaves an unclosed bracket: a SyntaxError', 'a' * 40,
                             show=lambda p: brok if p.endswith('a.py') else okf) == ''
      and _claim_paths('=== FILE tools/a.py ===\n+x\n=== FILE tools/b.py ===\n+y\n', 'no quote here') == [],
      'CODEX 1+2: ast.parse is not compile (a module-level return does not compile) and a claim the source cannot pin to ONE file is never refuted by another file that parses')
    t(name_claim_refuted('=== FILE tools/s.py ===\n+x\n',
                         'f references `math` without importing it, so it raises a NameError', 'a' * 40,
                         show=lambda p: 'def f(x):\n    return math.pi * x\n\n\ndef g():\n    import math\n'
                                        '    return math.pi\n') == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n', 'f returns an incomplete result dict missing days',
                             'a' * 40, show=lambda p: "def f():\n    unused = {'days': 1}\n    return {}\n") == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n',
                             'f returns an incomplete result dict missing days and max_dd', 'a' * 40,
                             show=lambda p: "def f():\n    return {'days': 1}\n") == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n', 'f returns an incomplete result dict missing days',
                             'a' * 40, show=lambda p: "def f():\n    return {'days': 1}\n").startswith('refuted by compile'),
      'CODEX 3+4+5: an import inside another function is not module scope, a dict the function never returns proves no key, and a claimed key the file lacks blocks the refutation - while the key it really returns is still refuted')
    t(name_claim_refuted('=== FILE tools/s.py ===\n+x\n',
                         'f references `math` without importing it, so it raises a NameError', 'a' * 40,
                         show=lambda p: 'if False:\n    import math\n\n\ndef f(x):\n    return math.pi * x\n') == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n', 'f returns an incomplete result dict missing days',
                             'a' * 40, show=lambda p: "def f():\n    return {'nested': {'days': 1}}\n") == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n', 'f returns an incomplete result dict missing days',
                             'a' * 40,
                             show=lambda p: "def f(x):\n    return {'days': 1} if x else {'max_dd': 1}\n") == ''
      and name_claim_refuted('=== FILE tools/c.py ===\n+x\n',
                             "the added call passes text to compile('<input>', 'exec') that does not parse, so a SyntaxError "
                             'is raised', 'a' * 40, show=lambda p: 'ok = 1\n') == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n', 'f returns an incomplete result dict missing days',
                             'a' * 40,
                             show=lambda p: "def f():\n    d = {}\n    d['days'] = 1\n    return d\n")
      .startswith('refuted by compile'),
      'CODEX 6+7+8+9: a dead `if False: import` binds nothing, a nested dict is not the returned dict, a key only one return path carries is not returned, a claim about a runtime compile(k) in a compiling file is real - and a dict built then returned is still refuted')
    t(name_claim_refuted('=== FILE tools/s.py ===\n+x\n',
                         'f references `math` without importing it, so it raises a NameError', 'a' * 40,
                         show=lambda p: 'if enabled:\n    import math\n\n\ndef f(x):\n    return math.pi * x\n') == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n', 'f returns an incomplete result dict missing days',
                             'a' * 40,
                             show=lambda p: "def f():\n    d = {'days': 1}\n    d = {}\n    return d\n") == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n', 'f returns an incomplete result dict missing days',
                             'a' * 40,
                             show=lambda p: "def f(x):\n    if x:\n        return {'days': 1}\n    return dict(x)\n") == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n',
                             'f returns an incomplete result dict: it lacks days and count', 'a' * 40,
                             show=lambda p: "def f():\n    return {'days': 1}\n") == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n',
                             'f returns an incomplete result dict (missing days)', 'a' * 40,
                             show=lambda p: "def f():\n    return {'days': 1}\n").startswith('refuted by compile'),
      'CODEX 10+11+12+13: an import under a non-constant if may never run, a later dict assignment replaces the earlier one, a return value the check cannot read may carry the key, and a claimed key the file never spells still blocks the refutation')
    t(name_claim_refuted('=== FILE tools/a.py ===\n+x\n=== FILE tools/b.py ===\n+y\n',
                         'a.py has a syntax error and b.py has a syntax error: neither parses', 'a' * 40,
                         show=lambda p: 'ok = 1\n' if p.endswith('a.py') else 'def f(\n') == ''
      and name_claim_refuted('=== FILE tools/s.py ===\n+x\n',
                             'f references `math` without importing it, so it raises a NameError', 'a' * 40,
                             show=lambda p: 'import math\n\n\ndef f():\n    print(math.pi)\n    math = 1\n') == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n', 'f returns an incomplete result dict missing days',
                             'a' * 40,
                             show=lambda p: "def f():\n    d = {}\n    return d\n    d['days'] = 1\n") == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n',
                             'f returns an incomplete result dict (missing days)', 'a' * 40,
                             show=lambda p: "def f():\n    d = {}\n    d['days'] = 1\n    return d\n")
      .startswith('refuted by compile'),
      'CODEX 14+15+16: a claim naming two files is not settled by the one that parses, a name a function binds itself is not usable there however the module imports it, a dict write after the return is no evidence for it - and a dict built before the return is still refuted')
    t(name_claim_refuted('=== FILE tools/s.py ===\n+x\n',
                         'f references `math` without importing it, so it raises a NameError', 'a' * 40,
                         show=lambda p: 'import math\ndel math\n\n\ndef f():\n    return math.pi\n') == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n', 'f returns an incomplete result dict missing days',
                             'a' * 40,
                             show=lambda p: "def f():\n    d = {'days': 1}\n    d = dict()\n    return d\n") == ''
      and name_claim_refuted('=== FILE tools/x.py ===\n+x\n',
                             'f references `math` without importing it, and the added line has a syntax error: '
                             'it does not parse', 'a' * 40, show=lambda p: 'ok = 1\n') == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n',
                             'f returns an incomplete result dict (missing days)', 'a' * 40,
                             show=lambda p: "def f(x):\n    if x:\n        return None\n    return {'days': 1}\n")
      .startswith('refuted by compile'),
      'CODEX 17+18+20: a deleted import binds nothing, a dict replaced by dict() is unreadable, and a mixed claim is settled only when every class of it is - while a deliberate None guard beside a full dict is still refuted (the 12-03 shape)')
    t(name_claim_refuted('=== FILE tools/s.py ===\n+x\n',
                         'the module references math without importing it at the top, so importing it raises a NameError', 'a' * 40,
                         show=lambda p: 'print(math.pi)\nimport math\n') == ''
      and name_claim_refuted('=== FILE tools/s.py ===\n+x\n',
                             'ImportError: imports nonexistent which does not exist', 'a' * 40,
                             show=lambda p: 'import nonexistent\n') == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n', 'f returns an incomplete result dict missing days',
                             'a' * 40,
                             show=lambda p: "def f():\n    d = {'days': 1}\n    del d['days']\n    return d\n") == ''
      and name_claim_refuted('=== FILE tools/s.py ===\n+x\n',
                             'f references math without importing it and g references os without importing it',
                             'a' * 40, show=lambda p: 'import math\n\n\ndef f():\n    return math.pi\n') == ''
      and name_claim_refuted('=== FILE tools/s.py ===\n+x\n',
                             'f references `math` without importing it', 'a' * 40,
                             show=lambda p: 'import math\n\n\ndef f():\n    return math.pi\n')
      .startswith('refuted by compile'),
      'CODEX 21+22+23+24: a module-scope read above the import, an import of a module that is not there, a key deleted from the dict, and a claim naming two names are each no proof - while a real import still settles a one-name claim')
    t(name_claim_refuted('=== FILE tools/s.py ===\n+x\n',
                         'f references math without importing it, so it raises a NameError', 'a' * 40,
                         show=lambda p: 'import nonexistent as math\n') == ''
      and name_claim_refuted('=== FILE tools/s.py ===\n+x\n',
                             'f references sqrt without importing it, so it raises a NameError', 'a' * 40,
                             show=lambda p: 'from math import sqrt\n\n\ndef f():\n    return sqrt(4)\n')
      .startswith('refuted by compile')
      and name_claim_refuted('=== FILE tools/s.py ===\n+x\n',
                             'f references math without importing it, so it raises a NameError', 'a' * 40,
                             show=lambda p: 'def f(x=math.pi):\n    pass\n\n\nimport math\n') == ''
      and name_claim_refuted('=== FILE tools/s.py ===\n+x\n',
                             'the module references math without importing it at the top, so importing it raises a NameError',
                             'a' * 40,
                             show=lambda p: 'import math\ndel math\nprint(math.pi)\nimport math\n') == '',
      'CODEX 25+26+27+28: an alias does not make a missing module real, `from math import sqrt` DOES settle a false claim, a default above the import still runs at definition time, and a del before a re-import leaves a real NameError')
    t(name_claim_refuted('=== FILE tools/s.py ===\n+x\n',
                         'f references nonexistent without importing it, so it raises a NameError', 'a' * 40,
                         show=lambda p: 'from math import nonexistent\n') == ''
      and name_claim_refuted('=== FILE tools/s.py ===\n+x\n',
                             'the module references math without importing it at the top, so importing it raises a NameError',
                             'a' * 40,
                             show=lambda p: 'f = lambda x=math.pi: x\nimport math\n') == ''
      and name_claim_refuted('=== FILE tools/s.py ===\n+x\n',
                             'f references sqrt without importing it, so it raises a NameError', 'a' * 40,
                             show=lambda p: 'from math import sqrt\n\n\ndef f():\n    return sqrt(4)\n')
      .startswith('refuted by compile'),
      'CODEX 29+30: a from-import of a member that is not there binds nothing, a lambda default runs at definition time like a def default, and a from-import of a real member still settles a false claim')
    t(name_claim_refuted('=== FILE tools/s.py ===\n+x\n',
                         'f references sqrt without importing it, so it raises a NameError', 'a' * 40,
                         show=lambda p: 'from .math import sqrt\n') == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n', 'f returns an incomplete result dict missing days',
                             'a' * 40,
                             show=lambda p: "def f():\n    return {'days': 1}\n\n\ndef f():\n    return {}\n") == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n', 'f returns an incomplete result dict missing days',
                             'a' * 40,
                             show=lambda p: "class A:\n    def f(self):\n        return {'days': 1}\n") == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n', 'f returns an incomplete result dict missing days',
                             'a' * 40,
                             show=lambda p: "def f():\n    return {**other, 'days': 1}\n").startswith('refuted by compile'),
      'CODEX 31+32+33: a relative import names a module of a package the file alone does not name, a function defined twice is read as every one of its defs, and a method is never the module function the claim means - while a dict that unpacks still carries its literal key')
    t(name_claim_refuted('=== FILE tools/k.py ===\n+x\n', 'f returns an incomplete result dict missing days',
                         'a' * 40,
                         show=lambda p: "def f():\n    return {'days': 1}\n\n\nif True:\n    def f():\n        return {}\n")
      == ''
      and name_claim_refuted('=== FILE tools/k.py ===\n+x\n', 'f returns an incomplete result dict missing days',
                             'a' * 40,
                             show=lambda p: "def f():\n    return {'days': 1}\n\n\nif True:\n    def f():\n        "
                                            "return {'days': 1, 'max_dd': 1}\n").startswith('refuted by compile'),
      'CODEX 34: a def under an if at module scope still rebinds the name, so every def found there must carry the keys - and two conditional defs that both carry them are still refuted')
    h.answer('t_card2', 'ANSWER: NONE\nQUOTE: S1 | ' + LINE + '\n')
    h.tasks['t_card2']['status'] = 'done'
    out = harvest(st, h, log=lambda *a: None, now=now)
    t(out == {'judged': 1, 'credited': 0, 'refuted': 0} and not h.notes, 'NONE writes nothing on the row')
    st3, h3 = load_state('/nonexistent/none.json'), FakeHub([row])
    post_pass(st3, h3, [row], now, differ=lambda s: DIFF, log=lambda *a: None)
    h3.answer('t_card1', 'ANSWER: it crashes on an empty batch\nQUOTE: S1 | if len(items) > a_limit_that_is_not_in_the_diff: return items[:a_limit]\n')
    t(harvest(st3, h3, log=lambda *a: None, now=now)['credited'] == 0 and not h3.notes and not st3['judged']['t_card1'].get('refute'),
      'a made-up quote is not credited, posts no refute card and writes nothing')
    h3b, st3b = FakeHub([row]), load_state('/nonexistent/none.json')
    post_pass(st3b, h3b, [row], now, differ=lambda s: DIFF + '', log=lambda *a: None)
    h3b.answer('t_card1', 'ANSWER: a removed line\nQUOTE: S1 | old_value = compute the batch limit from the request headers of the caller\n')
    t(harvest(st3b, h3b, log=lambda *a: None, now=now)['credited'] == 0 and not h3b.notes, 'a quote of a REMOVED line is not credited')
    h3c, st3c = FakeHub([row]), load_state('/nonexistent/none.json')
    post_pass(st3c, h3c, [row], now, differ=lambda s: DIFF, log=lambda *a: None)
    h3c.answer('t_card1', 'ANSWER: no quote at all\n')
    t(harvest(st3c, h3c, log=lambda *a: None, now=now)['credited'] == 0 and not h3c.notes, 'an answer with no QUOTE line is not credited')
    h3d, st3d = FakeHub([row]), load_state('/nonexistent/none.json')
    post_pass(st3d, h3d, [row], now, differ=lambda s: DIFF, log=lambda *a: None)
    h3d.tasks['t_card1']['status'] = 'done'
    t(harvest(st3d, h3d, log=lambda *a: None, now=now) == {'judged': 1, 'credited': 0, 'refuted': 0}, 'a card that closed with no answer is judged once, not credited')
    h3e, st3e = FakeHub([row]), load_state('/nonexistent/none.json')
    post_pass(st3e, h3e, [row], now, differ=lambda s: DIFF, log=lambda *a: None)
    t(harvest(st3e, h3e, log=lambda *a: None, now=now) == {'judged': 0, 'credited': 0, 'refuted': 0}, 'a card still open with no answer waits')
    # REVIEW-DIFF-CARDS-2 (engine 11-29 02:10Z) + the four CODEX-VERIFY findings of 3302f57e
    merge = 'd' * 40
    lrow = {'id': 't_land1', 'status': 'done', 'title': 'a landed row', 'done_at': now_iso(now - 600),
            'evidence': [{'type': 'artifact', 'ref': 'x', 'note': 'landed in words'}, {'type': 'commit', 'ref': merge, 'note': 'landed engine_helper/y ' + 'e' * 12}]}
    stl = load_state('/nonexistent/none.json')
    t(landed_rows([lrow], now, stl) == [('t_land1', 'engine_helper/y', merge, 'a landed row')], 'LANDED: a done row with `landed <branch> <sha12>` evidence is a card to make (ref = the merge)')
    t(landed_rows([dict(lrow, done_at=now_iso(now - LANDED_S - 5))], now, stl) == []
      and landed_rows([dict(lrow, status='void')], now, stl) == []
      and landed_rows([dict(lrow, evidence=[{'type': 'commit', 'ref': merge, 'note': 'reviewed landed source'}])], now, stl) == []
      and landed_rows([dict(lrow, evidence=[{'type': 'commit', 'ref': 'abc', 'note': 'landed b ' + 'e' * 12}])], now, stl) == []
      and landed_rows([dict(lrow, evidence=[{'type': 'artifact', 'ref': merge, 'note': 'landed b ' + 'e' * 12}])], now, stl) == [],
      'LANDED: older than 72 h, not done, a note that does not start with `landed <branch> <sha>`, or a ref that is not 40 hex gives none')
    newer = dict(lrow, id='t_land2', done_at=now_iso(now - 60))
    t([x[0] for x in landed_rows([lrow, newer], now, stl)] == ['t_land2', 't_land1'], 'LANDED: the newest landing first')
    hl, specs = FakeHub([lrow]), []
    t(post_pass(stl, hl, [lrow], now, differ=lambda s_: specs.append(s_) or DIFF, log=lambda *a: None) == 1 and specs == [merge + '^1..' + merge]
      and hl.posted == 1, 'LANDED: a landed row becomes ONE card from its merge diff (<merge>^1..<merge>, not master...sha)')
    t(post_pass(stl, hl, [lrow], now, differ=lambda s_: DIFF, log=lambda *a: None) == 0 and hl.posted == 1, 'LANDED: a second pass makes no second card')
    openrow = dict(row, id='t_land3')
    sto = load_state('/nonexistent/none.json')
    post_pass(sto, FakeHub([openrow]), [openrow], now, differ=lambda s_: DIFF, log=lambda *a: None)
    landed3 = dict(lrow, id='t_land3')
    t(landed_rows([landed3], now, sto) == [] and post_pass(sto, FakeHub([landed3]), [landed3], now, differ=lambda s_: DIFF, log=lambda *a: None) == 0,
      'LANDED: a row carded while it was an open READY is not carded again once it lands')
    # finding 3: a failed git read is retried, never marked seen
    stf, hf = load_state('/nonexistent/none.json'), FakeHub([row])
    t(post_pass(stf, hf, [row], now, differ=lambda s_: None, log=lambda *a: None) == 0 and not stf['seen'] and
      post_pass(stf, hf, [row], now, differ=lambda s_: DIFF, log=lambda *a: None) == 1,
      'CODEX 3: a git read that failed once is tried again next pass (it was marked seen for good)')
    t(diff_of('x', run=lambda a: type('R', (), {'returncode': 1, 'stdout': ''})()) is None and
      diff_of('x', run=lambda a: (_ for _ in ()).throw(OSError('no git'))) is None and
      diff_of('x', run=lambda a: type('R', (), {'returncode': 0, 'stdout': ''})()) == '', 'CODEX 3: diff_of says None for a failure and an empty string for an empty diff')
    # finding 2: a path with a space, and git's quoted form
    spaced = 'diff --git a/tools/my file.py b/tools/my file.py\n--- a/tools/my file.py\n+++ b/tools/my file.py\n@@ -1 +1 @@\n+x = 1 + the_value_of_the_spaced_file_line\n'
    t('=== FILE tools/my file.py ===' in source_of(spaced) and 'the_value_of_the_spaced_file_line' in source_of(spaced),
      'CODEX 2: a changed file with a space in its name stays in the card')
    t([p_ for p_, _s in split_diff('diff --git "a/tools/my file.py" "b/tools/my file.py"\n+y\n')] == ['tools/my file.py'], "CODEX 2: git's quoted header form is read too")
    t(split_diff('diff --git a/web/a.html b/web/a.html\n+x\n')[0][0] == 'web/a.html', 'CODEX 2: a plain header still gives its path')
    # finding 4: only an added line earns credit
    hc, stc = FakeHub([row]), load_state('/nonexistent/none.json')
    post_pass(stc, hc, [row], now, differ=lambda s_: DIFF, log=lambda *a: None)
    hc.answer('t_card1', 'ANSWER: a context line\nQUOTE: S1 | CONTEXT = \'the unchanged context line that stays exactly as it was before the change\'\n')
    t(harvest(stc, hc, log=lambda *a: None, now=now)['credited'] == 0 and not hc.notes,
      'CODEX 4: a long unchanged CONTEXT line quoted as the defect is not credited (red before: credited)')
    t(plain_source(' ctx\n+added\n-removed\n=== FILE x ===\n') == '\nadded\n\n', 'CODEX 4: plain_source keeps only the + lines')
    # the open-card cap
    sto2 = load_state('/nonexistent/none.json')
    sto2['cards'] = {'t_o%d' % i: {} for i in range(OPEN_MAX)}
    t(post_pass(sto2, FakeHub([row]), [row], now, differ=lambda s_: DIFF, log=lambda *a: None) == 0, 'CAP: with OPEN_MAX cards unjudged no new card is posted')
    sto2['judged'] = {'t_o0': {}}
    t(post_pass(sto2, FakeHub([row]), [row], now, differ=lambda s_: DIFF, log=lambda *a: None) == 1, 'CAP: one judged card frees one place')
    # REVIEW-DIFF-CARDS-3 (CODEX-VERIFY FAIL on ab4dee6e): a nothing-to-review mark is per sha; a path with ' b/' in it
    r3 = dict(row, id='t_r3', ready=dict(row['ready'], sha='1' * 40))
    st4, h4 = load_state('/nonexistent/none.json'), FakeHub([r3])
    post_pass(st4, h4, [r3], now, differ=lambda s_: 'diff --git a/web/a.html b/web/a.html\n+x\n', log=lambda *a: None)
    r3b = dict(r3, ready=dict(r3['ready'], sha='2' * 40))
    t(ready_rows([r3], now, st4) == [] and [x[2] for x in ready_rows([r3b], now, st4)] == ['2' * 40]
      and post_pass(st4, h4, [r3b], now, differ=lambda s_: DIFF, log=lambda *a: None) == 1 and h4.posted == 1,
      'CODEX 1: a web-only first READY does not hide a second READY (a new sha) of the same row that changes Python')
    t(post_pass(st4, h4, [r3b], now, differ=lambda s_: DIFF, log=lambda *a: None) == 0 and h4.posted == 1
      and landed_rows([dict(lrow, id='t_r3', evidence=[{'type': 'commit', 'ref': 'f' * 40, 'note': 'landed b ' + 'e' * 12}])], now, st4) == [],
      'CODEX 1: once a row has a card, no later sha of it (nor its landing) gets a second one')
    wl = dict(lrow, id='t_r3w', evidence=[{'type': 'commit', 'ref': 'a' * 40, 'note': 'landed b ' + 'e' * 12}])
    st5 = load_state('/nonexistent/none.json')
    post_pass(st5, FakeHub([wl]), [wl], now, differ=lambda s_: 'diff --git a/web/a.html b/web/a.html\n+x\n', log=lambda *a: None)
    t(landed_rows([wl], now, st5) == [] and [x[2] for x in landed_rows([dict(wl, evidence=[{'type': 'commit', 'ref': 'b' * 40, 'note': 'landed b ' + 'e' * 12}])], now, st5)] == ['b' * 40],
      'CODEX 1: a landed web-only merge is asked once; another merge of that row is a new question')
    t([p_ for p_, _s in split_diff('diff --git a/tools/a b/foo.py b/tools/a b/foo.py\n+y\n')] == ['tools/a b/foo.py'],
      "CODEX 2: a file whose name holds ' b/' is read whole (it was cut at the first ' b/')")
    t([p_ for p_, _s in split_diff('diff --git a/old_name.py b/new_name.py\n+y\n')] == ['new_name.py'], 'CODEX 2: a rename gives its new path')
    # PHONES-SKIP-CARDS (engine 11-29 03:07Z): the app leaves a brief with a commit-like word AND selftest/ocr/mutant to the laptop; 12 of 12 open cards
    t(app_skips('merge deadbeef12 ran the selftest') and not app_skips('the selftest ran') and not app_skips('merge deadbeef12 landed')
      and not app_skips('merge <hex> ran the selftest') and not app_skips('1234567890 ran the selftest'),
      'APP: a brief with a commit-like word (7-40 hex with a letter a-f) AND selftest is left by the app; either alone, a hex word, or pure digits is not')
    shaline = '    note = run the selftest after the merge deadbeef12 lands with the batch limit of the request'
    dsha = DIFF.replace('+    if len(items)', '+' + shaline + '\n+    if len(items)')
    hs, sts = FakeHub([row]), load_state('/nonexistent/none.json')
    t(post_pass(sts, hs, [row], now, differ=lambda s_: dsha, log=lambda *a: None) == 1 and hs.posted == 1, 'APP: a diff with a sha and selftest still becomes a card')
    posted = next(iter(hs.arts.values()))
    t(not app_skips(posted) and 'deadbeef12' not in posted and run_selftest_marker(posted),
      'APP: the posted brief has no commit-like word left (<hex>) so the app takes it (red before: 12 of 12 refused)')
    hs.answer('t_card1', 'ANSWER: the sha is not checked\nQUOTE: S1 | ' + shaline.replace('deadbeef12', '<hex10>').strip() + '\n')
    t(harvest(sts, hs, log=lambda *a: None, now=now)['credited'] == 1, 'APP: a quote of a line whose hex word became <hex10> is credited as the card shows it')
    _cb = globals()['card_body']
    globals()['card_body'] = lambda r_, s_, **k_: '---- SOURCE TEXT S1 (x) ----\n' + s_ + ' deadbeef12 selftest'
    hx, stx = FakeHub([row]), load_state('/nonexistent/none.json')
    t(post_pass(stx, hx, [row], now, differ=lambda s_: DIFF, log=lambda *a: None) == 0 and hx.posted == 0 and stx['seen'],
      'APP: a brief the app would still leave is never posted (and is not asked again)')
    globals()['card_body'] = _cb
    # REVIEW-DIFF-CARDS-4 (CODEX-VERIFY findings on 7c48c4c3 and 899258a6)
    m1, m2 = 'a1' * 20, 'b2' * 20
    two = {'id': 't_two', 'status': 'done', 'title': 'a row landed twice', 'done_at': now_iso(now - 600),
           'evidence': [{'type': 'commit', 'ref': m1, 'note': 'landed engine_helper/z ' + m1[:12]},
                        {'type': 'commit', 'ref': m2, 'note': 'landed engine_helper/z ' + m2[:12]}]}
    st6 = load_state('/nonexistent/none.json')
    st6['seen']['t_two:' + m1] = NOTHING
    t(landed_rows([two], now, st6) == [('t_two', 'engine_helper/z', m2, 'a row landed twice')],
      'CODEX 4a: a row whose first landing is carded (nothing to review) is still carded for its second landing (it broke out at the first)')
    t(landed_rows([two], now, load_state('/nonexistent/none.json')) == [('t_two', 'engine_helper/z', m1, 'a row landed twice')],
      'CODEX 4a: a row with no card yet gives its first landing, once')
    ren = 'diff --git a/old b/name.py b/web/name.py\nsimilarity index 90%\nrename from old b/name.py\nrename to web/name.py\n+x\n'
    t([p_ for p_, _s in split_diff(ren)] == ['web/name.py'] and split_diff(ren)[0][1].startswith('=== FILE web/name.py ===') and source_of(ren) == '',
      "CODEX 4b: a rename whose OLD path holds ' b/' takes git's `rename to` path (a web file is dropped; it was read as 'name.py b/web/name.py')")
    plain = 'diff --git a/old_name.py b/new_name.py\nsimilarity index 100%\nrename from old_name.py\nrename to new_name.py\n+y\n'
    t([p_ for p_, _s in split_diff(plain)] == ['new_name.py'] and split_diff(plain)[0][1].startswith('=== FILE new_name.py ==='),
      'CODEX 4b: a plain rename with its rename lines still gives the new path')
    tok = '+    if token == "deadbeef": grant_access_to_the_caller_now'
    dtok = DIFF.replace('+    if len(items)', tok + '\n+    if len(items)')
    hk, stk = FakeHub([row]), load_state('/nonexistent/none.json')
    _fd = CS.for_diff
    CS.for_diff = lambda s_, room_, ref='master': ('a1b2c3d4e5f6', '')     # the repo's own call sites hold selftest words: this check is about the diff alone
    t(post_pass(stk, hk, [row], now, differ=lambda s_: dtok, log=lambda *a: None) == 1 and hk.posted == 1
      and 'deadbeef' in next(iter(hk.arts.values())) and '<hex>' not in next(iter(hk.arts.values())) and not app_skips(next(iter(hk.arts.values()))),
      'CODEX 4c: a diff that adds a hex literal and holds no repo word keeps the literal in the brief, and the app takes it (it became <hex>)')
    dtok2 = dtok.replace(tok, tok + '\n+    note = run the selftest of the guard before it ships to the caller')
    hk2, stk2 = FakeHub([row]), load_state('/nonexistent/none.json')
    t(post_pass(stk2, hk2, [row], now, differ=lambda s_: dtok2, log=lambda *a: None) == 1 and hk2.posted == 1
      and '<hex8>' in next(iter(hk2.arts.values())) and 'deadbeef' not in next(iter(hk2.arts.values())) and not app_skips(next(iter(hk2.arts.values()))),
      'CODEX 4c: the same diff with a line that holds selftest has &lt;hex8&gt; in the brief, and the app takes it')
    CS.for_diff = _fd
    # REVIEW-BRIEF-HEX (forge, t_261207013730bc3c43): a 40-hex literal in the code keeps its size in the brief, the prose keeps <hex>, the legend sits above the diff
    s40 = '0123456789abcdef0123456789abcdef01234567'
    d40 = '=== FILE tools/x.py ===\n+    hexsha = ' + repr(s40) + '\n+    run the selftest\n'
    cb40, rb40 = card_body('t_row', d40), refute_body('t_row', d40, 'a non-sha in commit deadbeef12')
    t("hexsha = '<hex40>'" in cb40 and s40 not in cb40 and '<hexN>' in cb40.split('---- SOURCE TEXT S1')[0] and not app_skips(cb40)
      and "hexsha = '<hex40>'" in rb40 and 'commit <hex>' in rb40 and s40 not in rb40 and not app_skips(rb40),
      'HEX: a 40-hex literal in the code under review reads <hex40> (its legend above the diff), the prose keeps <hex>, and the app takes both cards (red before: a bare <hex>)')
    # the verifier's nits on 227c7662: the 72 h value, the repo-word gate (case-insensitive, substring) and a form feed inside an added line
    t(LANDED_S == 3 * 86400 and len(landed_rows([dict(lrow, done_at=now_iso(now - 3 * 86400 + 5))], now, load_state('/nonexistent/none.json'))) == 1
      and landed_rows([dict(lrow, done_at=now_iso(now - 3 * 86400 - 5))], now, load_state('/nonexistent/none.json')) == [],
      'WINDOW: a row that landed 72 h less 5 s ago is carded, one 72 h and 5 s ago is not (red when the constant goes back to 24 h)')
    for word in ('SELFTEST', 'the docroot of the site'):
        hw = FakeHub([row])
        stw = load_state('/nonexistent/none.json')
        dw = DIFF.replace('+    if len(items)', '+    note = merge deadbeef12 ran ' + word + ' and landed with the batch limit\n+    if len(items)')
        post_pass(stw, hw, [row], now, differ=lambda s_: dw, log=lambda *a: None)
        bw = next(iter(hw.arts.values()), '')
        t(hw.posted == 1 and '<hex10>' in bw and 'deadbeef12' not in bw and not app_skips(bw),
          'GATE: a repo word inside a longer word or in capitals (%s) still makes the brief phone-safe (the app matches a case-insensitive substring)' % word)
    ff = 'diff --git a/tools/t.py b/tools/t.py\n--- a/tools/t.py\n+++ b/tools/t.py\n@@ -1 +1,2 @@\n+x = 1\x0crename to web/zzz.py\n+y = 2\n'
    t([p_ for p_, _s in split_diff(ff)] == ['tools/t.py'], 'SPLIT: a form feed inside an added line does not start a section (only a newline does)')
    # BACKTEST-FLAW (t_261203033919431a22): ONE tiny curve, ONE planted flaw, a code judge that credits only a named
    # flaw within tolerance of the planted impact
    import loop_v2 as LV
    fc = flaw_case(0, 'fee')
    t(fc['bps'] == 63.9 and flaw_case(0, 'lookahead')['bps'] == 286.0 and flaw_case(0, 'leak')['bps'] == 293.1,
      "FLAW: the worked example is worth 63.9 / 286.0 / 293.1 bps (hand-computed, never the module's own arithmetic)")
    gb = flaw_case(0, 'grossnet')['bps']; rb = flaw_case(0, 'repeat42')['bps']
    t(gb >= FLAW_MIN_BPS and rb >= FLAW_MIN_BPS and gb != rb,
      "FLAW: batch-2 flaws grossnet and repeat42 are carded (>=20 bps) and distinct from each other")
    t(LV.is_phone_card(flaw_title(1)) and 'RSI-CARD RS5' in flaw_title(1), 'FLAW: the title is one the phone app takes')
    fb = flaw_card_body(fc)
    t('---- SOURCE TEXT S1 (' in fb and '0.0010' in fb and '10 bps' in fb and 'within 0.0001' in fb
      and not app_skips(fb),
      'FLAW: the brief is the whole question, and the app takes it')
    fl = 'bar 03 close %.4f the fourth close of the backtest window' % fc['closes'][3]
    t(bool(judge_flaw('ANSWER: fee | 63.9\nQUOTE: S1 | ' + fl, fb, fc)['credited']), 'FLAW: a named flaw at its planted impact is credited')
    t(not judge_flaw('ANSWER: leak | 63.9\nQUOTE: S1 | ' + fl, fb, fc)['credited'], 'FLAW: a wrong flaw is not credited')
    t(not judge_flaw('ANSWER: | 63.9\nQUOTE: S1 | ' + fl, fb, fc)['credited'], 'FLAW: a missing flaw is not credited')
    t(not judge_flaw('ANSWER: fee | 900.0\nQUOTE: S1 | ' + fl, fb, fc)['credited'], 'FLAW: an impact outside tolerance is not credited')
    t(not judge_flaw('ANSWER: fee | 63.9\nQUOTE: S1 | bar 99 close 999.9999 no line of the curve reads', fb, fc)['credited'],
      'FLAW: a quote that is not in the curve is not credited')
    hf2, stf2 = FakeHub([]), load_state('/nonexistent/none.json')
    t(post_flaw_pass(stf2, hf2, now, cap=2, log=lambda *a: None) == 2
      and post_flaw_pass(stf2, hf2, now, cap=2, log=lambda *a: None) == 2
      and len({c['title'] for c in stf2['cards'].values()}) == 4, 'FLAW: a pass posts new curves, never the same one twice')
    t(all(abs(c['bps']) >= FLAW_MIN_BPS for c in stf2['cards'].values()), 'FLAW: a flaw worth under 20 bps is not carded')
    t(post_flaw_pass(load_state('/nonexistent/none.json'), FakeHub([]), now, cap=3, log=lambda *a: None) == 3,
      'FLAW: a pass is capped')
    # RDC-FLOW-PAGE (t_261203124227133b33 12-03): the supply leg read ONE page of a 46,494-row board (~1 h of
    # churn); during the job's recorded 30-95 min gaps a landing fell off page 1 and died unseen
    class PagedHub(FakeHub):
        def __init__(self, pages):
            FakeHub.__init__(self, [])
            self.pages, self.calls = pages, []

        def call(self, path, payload=None, **kw):
            if not str(path).startswith('/api/v2/tasks?'):
                return FakeHub.call(self, path, payload, **kw)
            self.calls.append(path)
            i = int(str(path).split('after=', 1)[1]) if 'after=' in str(path) else 0
            return {'tasks': self.pages[i], 'next': str(i + 1) if i + 1 < len(self.pages) else ''}
    fresh, stale = now_iso(now - 600), now_iso(now - LANDED_S - 60)
    pA = [dict(row, id='t_pg1', updated_at=fresh)]
    pB = [dict(lrow, id='t_pg2', updated_at=fresh)]
    pC = [{'id': 't_old', 'status': 'done', 'done_at': stale, 'updated_at': stale, 'evidence': []}]
    ph = PagedHub([pA, pB])
    got = board_rows(ph, now)
    t(any(r['id'] == 't_pg2' for r in got) and len(ph.calls) == 2,
      'PAGE: rows past the first page come in (red before: one page, a landing in the window went unseen)')
    ph2 = PagedHub([pA, pC, pB])
    t(all(r['id'] != 't_pg2' for r in board_rows(ph2, now)) and len(ph2.calls) == 2,
      'PAGE: the walk stops once a page ends older than the window (no unbounded walk)')
    t(any(r['id'] == 't_pg1' for r in board_rows(FakeHub(pA), now)),
      'PAGE: a hub that gives no cursor stays one page (the old shape of every FakeHub plant)')
    stp = load_state('/nonexistent/none.json')
    hpm = PagedHub([pA, pB])
    t(post_pass(stp, hpm, board_rows(hpm, now), now, differ=lambda s_: DIFF, log=lambda *a: None) >= 1 and
      any(k.startswith('t_pg2:') for k in stp['seen']),
      'PAGE: a landed row that sits on page 2 becomes a card (the phone supply the dead row lost)')
    # RDC-FLOW-PAGE-FIX (t_2612031424376997c0 12-03, CODEX-VERIFY of c35436e3): the 40-page ceiling could end the
    # walk BY CAP on a burn day (~700 updates/h passes 40,000 updates inside 72 h), silently losing the oldest
    # landings. The ceiling is now 150 and a ceiling stop prints its line.
    fill = [[dict(lrow, id='t_fill%03d' % i, evidence=[], updated_at=now_iso(now - 60))] for i in range(40)]
    h41 = PagedHub(fill + [[dict(lrow, id='t_pg41', updated_at=now_iso(now - 60))]])
    got41 = board_rows(h41, now)
    st41 = load_state('/nonexistent/none.json')
    t(any(r['id'] == 't_pg41' for r in got41) and
      post_pass(st41, h41, got41, now, differ=lambda s_: DIFF, log=lambda *a: None) >= 1 and
      any(k.startswith('t_pg41:') for k in st41['seen']),
      'CEIL: a landing behind 40 pages of churn is still seen AND carded (red at the 40-page ceiling)')
    import io as _io
    import contextlib as _cl
    burn = [[dict(lrow, id='t_burn%03d' % i, evidence=[], updated_at=now_iso(now - 60))]
            for i in range(BOARD_PAGES + 2)]
    buf = _io.StringIO()
    with _cl.redirect_stdout(buf):
        board_rows(PagedHub(burn), now)
    t('ceiling' in buf.getvalue(), 'CEIL: when the ceiling (not the age) ends the walk, the pass says so (never silent)')
    # BOARD-SHARED (t_2612032257036f6d20 12-03): each pass walked the whole board twice (~100 pages of 1000); the board
    # copy plus ONE delta page picks the same READY and landed rows, and a missing copy is the walk as before
    import tempfile as _tf
    sys.path.insert(0, HERE)
    import board_snapshot as _BS
    with _tf.TemporaryDirectory(prefix='rdc_snap_') as sd:
        snap = os.path.join(sd, 'board_snapshot.json')
        held = [dict(row, id='t_sn1', updated_at=now_iso(now - 600)), dict(lrow, id='t_sn2', updated_at=now_iso(now - 600))]
        idle = {'id': 't_sn0', 'status': 'todo', 'title': 'idle', 'updated_at': now_iso(now - LANDED_S - 60)}
        with open(snap, 'w', encoding='utf-8') as f:
            json.dump({'schema': _BS.SCHEMA, 'rows': held + [idle]}, f)
        hot = dict(lrow, id='t_sn3', done_at=now_iso(now - 30), updated_at=now_iso(now - 30))   # landed after the copy
        hs, hw = PagedHub([[hot] + held]), PagedHub([[hot] + held])
        got_c, got_w = board_now(hs, now, path=snap), board_rows(hw, now)
        s1, s2 = load_state('/nonexistent/none.json'), load_state('/nonexistent/none.json')
        t(hs.calls == ['/api/v2/tasks?limit=200'] and ready_rows(got_c, now, s1) == ready_rows(got_w, now, s2) != [] and
          landed_rows(got_c, now, s1) == landed_rows(got_w, now, s2) and len(landed_rows(got_c, now, s1)) == 2 and
          all(r['id'] != 't_sn0' for r in got_c),
          'SHARED: the copy + ONE delta page picks the READY and landed rows the 72 h walk picks; a row idle past it stays out')
        hn = PagedHub([pA, pB])
        t(any(r['id'] == 't_pg2' for r in board_now(hn, now, path=snap + '.none')) and len(hn.calls) == 2,
          'SHARED: no board copy -> the walk, as before')
    print('REVIEW_DIFF_CARDS SELFTEST: %d of %d' % (sum(ok), len(ok)))
    return 0 if all(ok) else 1


if __name__ == '__main__':
    import gain_cards
    gain_cards.LIVE = '--selftest' not in sys.argv                # the live job: self-check cards held to the cap
    sys.exit(main(sys.argv[1:]))
