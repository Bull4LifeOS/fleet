#!/usr/bin/env python3
"""research_harvest.py - a passed study answer becomes a hunt arm by itself (engine's brief RESEARCH-TO-HUNT, 11-06).

The research room answers study cards (SI800001...). Stage 4-5 of master_builds/RESEARCH_PIPELINE.md judge the reading and any
fire(df) rule; few answers became anything. This is the bridge, run once a cycle by the orchestrator beside AUTOSHIP:

  1. read every PASS answer of the research feed's ids (SI8nnnnn) once (answers_judge.split_answers on `fleet_queue answers --full`);
  2. sort it:
       arm     states a level or scale on a knob our tags read (an `ARM:` line, or `B4L_<KNOB>=value` on a CLAIM line) with a value the
               engine takes -> a hunt arm RS_<id>_<n> on the coins it names (default: all five), tried by the next hunt round of each
               coin through the autopilot's family RS (coin_hunt.round_arms reads ~/engine_loop/research_arms.json on the box);
       method  METHOD / MERGE / SOURCE sections, no arm -> a line in master_builds/RESEARCH_SOURCES.md, committed and pushed;
       none    an empty or failed answer, or nothing testable -> skipped, with the reason;
  3. mark the card done in research_feed's state (`harvested -> <arm ids>`), remember the answer, log the counts;
  4. refill the round batch from the waiting arms when a round has hunted it (refill, ARM-REFILL), new arm or not.
An arm never ships on its own: the hunt's holdout and fresh gates, then AUTOSHIP (tools/autoship.py) decide.
The arms reach a round only when the box's coin_hunt can read them (checked before the push); a failure of one answer never stops the next.

    python tools/research_harvest.py step --dry      the sort of every unread answer and the arms it would add; acts on nothing
    python tools/research_harvest.py step            one pass (the orchestrator runs this once a cycle, at most every 30 minutes)
    python tools/research_harvest.py --selftest
"""
import json
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if os.path.join(ROOT, 'tools') not in sys.path:      # once: the conftest's first import of this module added a second copy that test_kill_cc_engine_feed_26_g2 counted
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
ENGINE = os.path.expanduser('~/B4L/agents/engine')
STATE = os.path.join(ENGINE, 'research_harvest_state.json')
ARMS_LOCAL = os.path.join(ENGINE, 'research_arms.json')          # {asset: {arm id: {env knob: value}}}: what the autopilot reads
ARMS_BOX = '~/engine_loop/research_arms.json'                    # the same file on the loop box: what coin_hunt.round_arms reads
BOX_CODE = '~/engine_loop/repo/tools/coin_hunt.py'               # must hold research_arms before the arms are pushed
# ORCH-CYCLE-SLOW (11-13 10:5xZ): the 09:36Z cycle spent 353 s in this file and its own line named why - 'FAILED refill:
# TimeoutExpired: ssh ... grep -q research_arms'. A hung box ssh must cost seconds: the readiness probe gets 20 s and the
# generic box command 60 s (both keep the 20 s ConnectTimeout); a call that needs longer names it at the call site.
BOX_READY_S = 20
BOX_CMD_S = 60
SOURCES = 'master_builds/RESEARCH_SOURCES.md'
HOLD = os.path.join(ENGINE, 'RESEARCH_HARVEST_HOLD')
LAND_CACHE = os.path.join(ENGINE, 'land_cache')                  # project_land's downloaded run artifacts: room_r*/answers/<agent>/<id>.<n>.md
GAP_S = 540                                                      # 11-11: every orchestrator cycle (was 30 min: 14 writers' 84 cards waited); a pass reads the hub about a minute
ASSETS = ('xrp', 'ada', 'doge', 'near', 'ena')
ID_RX = re.compile(r'^SI8\d{5}$')                                # the research feed's range (research_feed.BASE 800000)
# ARM-BATCH (engine 11-11, the admin: "remove the caps that block the fleet"): no arm is dropped before it is hunted.
# The arms file is the NEXT BATCH a round will try; every other unhunted arm waits in PENDING. A round's batch is sized by
# the minutes one arm actually takes (measured on the box's own RS rounds), never by a fixed count: ROUND_BUDGET_MIN of a
# round's wall clock, and never more than BATCH_MAX arms (JOB_CAP 50 comfortably holds two such rounds).
PENDING = os.path.join(ENGINE, 'research_arms_pending.json')       # {asset: {arm id: {env knob: value}}}: the unhunted rest
ROUND_BUDGET_MIN = 30                                             # one round's wall-clock budget, in minutes
BATCH_MAX = 24                                                    # arms a round may carry whatever the measurement says
PER_ARM_DEFAULT = 2.0                                             # minutes per arm until the box measures it
BOX_HOMES = '~/engine_loop/ap_*_RS*'                              # the round homes the measurement reads
BOX_PROBE = os.environ.get('B4L_HARVEST_BOX', '1') not in ('0', 'false', 'no')  # tools/conftest.py turns it off for the tests
FACTOR = (0.5, 2.0)                                              # a scale factor outside this is not a neighbour of the live knob
CFG_KEYS = ('set_mult', 'bbsf_p', 'lf_set_p', 'flip_max_equity_frac', 'tp_long_close', 'tp_short_close')
SRC_OK = ('hlc3', 'close', 'hl2', 'ohlc4', 'kalman')            # engines/bull4life_backtest_alt_v1.py B4L_WT_SRC
KNOB_RX = re.compile(r'\b(B4L_(?:TP_LEVEL|TP_SCALE|WT_N[1-4]|WT_SIG|WT_CIK|WT_HG|WT_HM|WT_SRC|CFG_SCALE))\s*[=:]\s*'
                     r'("(?:[^"\\]|\\.)*"|\'[^\']*\'|\{[^}]*\}|[^\s,;|)\]]+)')
ARM_RX = re.compile(r'(?im)^[ \t]{0,8}ARM:[ \t]*([^\r\n]{1,300})$')
CLAIM_RX = re.compile(r'(?im)^[ \t]{0,8}CLAIM[^\r\n:]{0,12}:[ \t]*([^\r\n]{1,400})$')
COINS_RX = re.compile(r'(?i)\bcoins?\s*=\s*([a-z, ]{1,60})')
INT_RX = re.compile(r'[0-9]{1,5}')


# ------------------------------------------------------------------------------------------------------- the knob values
def _num(v, lo, hi):
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    return x if lo <= x <= hi else None


def _factor(v):
    """a scale factor inside FACTOR and not 1 (x1 is the live knob: an arm equal to BASE tests nothing)"""
    x = _num(v, *FACTOR)
    return x if x is not None and abs(x - 1.0) > 1e-9 else None


def valid_value(knob, v):
    """the knob's value as the engine reads it (a string), or None when it is not a value that knob takes, or is the live setting
    itself, or is out of the range of a neighbour of it"""
    v = str(v).strip().strip('"\'`*. ')
    if knob == 'B4L_TP_SCALE':                                    # k | L:k | S:k | LS:k
        who, _, k = v.upper().rpartition(':')
        return v if _factor(k) is not None and who in ('', 'L', 'S', 'LS') else None
    if knob == 'B4L_TP_LEVEL':                                    # j:k | L:j:k | S:j:k | LS:j:k, j = 1..5
        p = v.upper().split(':')
        if len(p) not in (2, 3) or (len(p) == 3 and p[0] not in ('L', 'S', 'LS')):
            return None
        return v if INT_RX.fullmatch(p[-2]) and 1 <= int(p[-2]) <= 5 and _factor(p[-1]) is not None else None
    if knob in ('B4L_WT_N1', 'B4L_WT_N2', 'B4L_WT_N3', 'B4L_WT_N4'):
        return str(int(v)) if INT_RX.fullmatch(v) and 2 <= int(v) <= 2000 else None
    if knob == 'B4L_WT_SIG':                                      # the engine raises under 2 (backtest_alt_v1.py)
        return str(int(v)) if INT_RX.fullmatch(v) and 2 <= int(v) <= 50 else None
    if knob == 'B4L_WT_CIK':
        return v if _num(v, 0.0005, 0.5) is not None else None
    if knob in ('B4L_WT_HG', 'B4L_WT_HM'):
        return v if _num(v, 0.0, 1000.0) is not None else None
    if knob == 'B4L_WT_SRC':
        return v.lower() if v.lower() in SRC_OK else None
    if knob == 'B4L_CFG_SCALE':
        try:
            d = json.loads(v)
        except ValueError:
            return None
        ok = (isinstance(d, dict) and d and all(k in CFG_KEYS and not isinstance(f, bool) and _factor(f) is not None for k, f in d.items()))
        return json.dumps(d, sort_keys=True) if ok else None
    return None


# ARM-NAMES (11-11 17:3xZ, engine): the card writer listed the knob FAMILIES by their hunt labels (N, TPL, TPS, SRC, SG, CK), so
# 1,229 of the catalog's 1,237 ARM asks named a knob that does not exist (ARM: B4L_CK=0.02) and KNOB_RX refused every arm: 0 of
# 1,107 answers of the day made one (forge's RS-FLOW funnel). A label is read as the knob its family moves; a value that knob does
# not take is still refused by valid_value (a TP_LEVEL needs level:factor).
FAMILY_KNOB = {'N': 'B4L_WT_N1', 'N1': 'B4L_WT_N1', 'N2': 'B4L_WT_N2', 'N3': 'B4L_WT_N3', 'N4': 'B4L_WT_N4', 'SG': 'B4L_WT_SIG',
               'SIG': 'B4L_WT_SIG', 'CK': 'B4L_WT_CIK', 'CIK': 'B4L_WT_CIK', 'SRC': 'B4L_WT_SRC', 'HG': 'B4L_WT_HG', 'HM': 'B4L_WT_HM',
               'TPS': 'B4L_TP_SCALE', 'TPL': 'B4L_TP_LEVEL', 'CS': 'B4L_CFG_SCALE'}
_LABEL_RX = re.compile(r'\bB4L_(%s)(?=\s*[=:])' % '|'.join(sorted(FAMILY_KNOB, key=len, reverse=True)))


KNOB_NAMES = ('B4L_WT_N1..N4, B4L_WT_SIG, B4L_WT_CIK, B4L_WT_SRC, B4L_WT_HG, B4L_WT_HM, B4L_TP_SCALE (f or L:f), '
              'B4L_TP_LEVEL (level:f), B4L_CFG_SCALE ({"key": f})')


def real_knobs(text):
    """the text with each family label written as its real knob (B4L_CK=0.02 -> B4L_WT_CIK=0.02); real names stay as they are"""
    return _LABEL_RX.sub(lambda m: FAMILY_KNOB[m.group(1)], text or '')


def arms_of(text):
    """([(env dict, coins)], why): the arms an answer states. An `ARM:` line is one arm (knobs joined by ' + ', optional `coins=a,b`);
    with no ARM line, every B4L_<KNOB>=value on a CLAIM line is one arm of its own. Two statements of one env join their coins. A value out
    of range, or the live setting itself, makes no arm (it says why)."""
    why, order, byenv = [], [], {}

    def add(env, coins):
        if not env:
            return
        key = json.dumps(env, sort_keys=True)
        if key not in byenv:
            byenv[key] = (env, [])
            order.append(key)
        for c in coins:
            if c not in byenv[key][1]:
                byenv[key][1].append(c)
    text = real_knobs(text)
    lines = ARM_RX.findall(text or '')
    for ln in lines:
        m = COINS_RX.search(ln)
        if m:
            coins = tuple(c for c in re.split(r'[ ,]+', m.group(1).strip().lower()) if c in ASSETS)
            if not coins:
                why.append('coins=%s names none of %s' % (m.group(1).strip()[:30], ','.join(ASSETS)))
                continue
        else:
            coins = ASSETS
        env = {}
        for k, v in KNOB_RX.findall(ln):
            good = valid_value(k, v)
            if good is None:
                why.append('%s=%s is not a value that knob takes (range check, or the live setting)' % (k, str(v)[:30]))
                env = {}
                break
            env[k] = good
        add(env, coins)
    if not lines:
        for claim in CLAIM_RX.findall(text or ''):
            for k, v in KNOB_RX.findall(claim):
                good = valid_value(k, v)
                if good is None:
                    why.append('%s=%s is not a value that knob takes (range check, or the live setting)' % (k, str(v)[:30]))
                else:
                    add({k: good}, ASSETS)
    return [(byenv[k][0], tuple(byenv[k][1])) for k in order], why


# ------------------------------------------------------------------------------------------------------- the sort
def sort_answer(text, verdict='PASS'):
    """(sort, why, detail) for one answer: 'arm' (detail: [(env, coins)]), 'method' (detail: the lines for the sources file), 'slim'
    (the hub keeps no text) or 'none'. The reason is always written."""
    t = text or ''
    if verdict != 'PASS':
        return 'none', 'the judge said %s, not PASS' % verdict, None
    body = re.sub(r'^.*?: ANSWER:', 'ANSWER:', t.strip(), count=1, flags=re.S) if t.lstrip().startswith('SI') else t
    if not body.strip():
        return 'slim', 'the hub keeps no answer text for this card (a slim row; the answer is in the run artifact, 100+ MB a run)', None
    if len(body.strip()) < 80:
        return 'none', 'empty or cut-short answer (%d characters)' % len(body.strip()), None
    arms, why = arms_of(body)
    if arms:
        return 'arm', '%d arm(s) from a stated knob level' % len(arms), arms
    meth = [x.strip() for x in re.findall(r'(?m)^\s*(?:METHOD \d+:.*|MERGE:.*|SOURCE:.*)$', body)]
    if meth:
        return 'method', 'a method or source list, no testable knob%s' % ((' (' + '; '.join(why[:2]) + ')') if why else ''), meth
    return 'none', ('nothing testable' + ((': ' + '; '.join(why[:2])) if why else '')), None


CARDS_REL = 'master_builds/research_cards.json'
CARD_KEYS = ('key', 'lane', 'title', 'source', 'start', 'hosts', 'needs', 'task', 'output', 'reader')
CARD_LANES = ('indicator', 'strategy', 'math', 'algorithm', 'fleet', 'scout', 'catalog')
JSON_BLOCK = re.compile(r'```(?:json)?\s*(\[.*?\])\s*```', re.S)


FEED_STATE = os.path.join(ENGINE, 'research_feed_state.json')


def writer_ids(path=None):
    """the card ids research_feed queued as CARD WRITERs (its state's scout 'writer-<day>' entries). 11-11: the five writer
    answers 11-07..11 all passed, but an answer's head line is the model's own first line ('ANSWER: Six study cards ...'),
    so 'CARD WRITER' in head missed them and the catalog stayed at 19 cards while 108 seats sat idle"""
    try:
        sc = json.load(open(path or FEED_STATE, encoding='utf-8')).get('scout') or {}
    except (OSError, ValueError):
        return set()
    return {v for k, v in sc.items() if str(k).startswith('writer-')}


# STUDY-METHODS (engine 11-21): what a study card's answer must bring - the source's method as causal code - and the card
# shape that is refused: a task that maps a number from the source onto one of our knobs ('return that value as B4L_WT_N1').
METHOD_ASK = re.compile(r'\b(?:values|fire)\(df\)')
METHOD_FORM = ('Bring the source\'s method as causal code: def values(df) returning one number per bar, or def fire(df) '
               'returning a boolean per bar, using only bars up to t; each CLAIM quotes the source, never this card.')
NUMEROLOGY = re.compile(r'(?i)\b(?:return|use|report|map|take)\b[^.]{0,60}\b(?:value|number|period|count|length|window|setting)s?\b'
                        r'[^.]{0,40}\bas (?:the |our )?B4L_\w+')


def writer_cards(body):
    """([card dict], why): the cards a CARD WRITER answer brings, from its one json block"""
    m = JSON_BLOCK.search(body or '')
    if not m:
        return [], 'no ```json block with a list in the answer'
    try:
        cards = json.loads(m.group(1))
    except ValueError as e:
        return [], 'the json block does not parse (%s)' % str(e)[:80]
    if not isinstance(cards, list):
        return [], 'the json block is not a list'
    out = [c for c in cards if isinstance(c, dict)]
    for c in out:
        # 11-11: SI800024's six cards each asked for "an ARM line" but not in our form, so all six were refused; a card that
        # asks for an ARM line gets the form spelled out (the answer still needs a real B4L_ knob to become a hunt arm)
        # 11-11 06Z: and a card whose output named no ARM at all (SI800033, SI800037: 12 cards lost); every study card's answer
        # is asked for our ARM form by research_feed anyway, so the form is added whenever B4L_ is missing
        # STUDY-METHODS (engine 11-21 22:4xZ, measured): the ARM form added here asked every study answer for a knob NUMBER,
        # and nothing has read those numbers since 11-13 (the box's research_arms.json was last written then; this harvest
        # has no job). What pays is the method as code: layers built from answered studies screen CARRIES/WEAK on 18-27 %
        # per branch. A card whose output does not ask for the method as causal code gets that ask spelled out instead.
        # HARVEST-REDS (atlas 11-13) still holds: the guard reads c.get('output'), never c['output'].
        out_v = c.get('output')
        if (out_v is None or isinstance(out_v, str)) and not METHOD_ASK.search(out_v or ''):
            c['output'] = (out_v or '').rstrip() + ' ' + METHOD_FORM      # a non-str output is left as it came (k241_44)
        for f in ('task', 'output'):                                    # ARM-NAMES: a family label becomes its real knob
            if isinstance(c.get(f), str):
                c[f] = real_knobs(c[f])
    return out, ''


def card_problem(c, have_keys, have_titles, base_hosts):
    """'' for a card the catalog may take, else the reason (STUDY-SUPPLY's checks: the schema, a new key and title, its hosts,
    START on one of them, an ARM line asked for in its output)"""
    import urllib.parse
    miss = [k for k in CARD_KEYS if not c.get(k)]
    if miss:
        return 'missing %s' % ', '.join(miss)
    if not re.fullmatch(r'[a-z][a-z0-9_]{2,63}', str(c['key'])):         # 11-11: 41-char keys with digits were refused
        return 'key %r is not lower_snake' % str(c['key'])[:40]
    if c['key'] in have_keys:
        if str(c['title']).strip().lower() in have_titles:
            return 'repeat of %s' % c['key']                   # WRITER-PAGE (11-11, engine): same key AND title = the same card
        return 'key %s is in the catalog already' % c['key']
    if not re.match(r'study [A-Z0-9][A-Z0-9_ \-/&+.,()]{2,}:', str(c['title'])) or len(str(c['title'])) > 200:
        return 'title must start "study NAME:" (got %r)' % str(c['title'])[:60]
    if str(c['title']).strip().lower() in have_titles:
        return 'the same title is in the catalog'
    if c['lane'] not in CARD_LANES:
        return 'lane %r is not one of %s' % (c['lane'], ', '.join(CARD_LANES))
    hosts = c['hosts'] if isinstance(c['hosts'], list) else []
    if not hosts or not all(isinstance(h, str) and re.fullmatch(r'[a-z0-9.-]+\.[a-z]{2,}', h) for h in hosts):
        return 'hosts must be a list of host names'
    for f in ('source', 'start'):
        if not str(c[f]).startswith('https://'):
            return '%s is not https' % f
    sh = urllib.parse.urlparse(c['start']).hostname or ''
    if not any(sh == h or sh.endswith('.' + h) for h in hosts + list(base_hosts)):
        return 'start %s is not on one of its hosts' % sh
    try:
        if not 1 <= int(c['needs']) <= 4:
            return 'needs must be 1-4'
    except (TypeError, ValueError):
        return 'needs must be 1-4'
    if not METHOD_ASK.search(str(c['output'])):                          # STUDY-METHODS: the method, as code
        return 'its output asks for no method as causal code (values(df) or fire(df))'
    if NUMEROLOGY.search(str(c['task'])):
        return 'its task maps a number from the source onto one of our knobs (numerology): ask for the method instead'
    if not str(c.get('reader') or '').strip():
        return 'no reader named (a row id or a decision the card feeds)'
    if len(str(c['task']).split()) < 20:                # 11-11 (admin: the limits block the fleet): no upper cap, 20 words at least
        return 'task must be 20 words or more'
    return ''


def add_cards(raw, cards):
    """(new catalog text, [kept keys], [(key, why)]): the cards appended to the catalog as it stands NOW (raw), each checked
    against it, so two passes never append one card twice"""
    doc = json.loads(raw)
    have = doc.get('cards') or []
    keys, titles = {x.get('key') for x in have}, {str(x.get('title', '')).strip().lower() for x in have}
    kept, bad = [], []
    for c in cards:
        # KEY-RENAME (11-11, engine; the admin: rules that block the fleet go): a writer's card whose KEY is taken but whose
        # TITLE is new is a new study, so it gets the next free key instead of a refusal (429 of 11-11's refusals were that).
        # Only the same title is a repeat.
        if c.get('key') in keys and str(c.get('title', '')).strip().lower() not in titles:
            base, i = re.sub(r'_\d+$', '', str(c['key']))[:58], 2
            while '%s_%d' % (base, i) in keys:
                i += 1
            c = dict(c, key='%s_%d' % (base, i))
        why = card_problem(c, keys, titles, doc.get('base_hosts') or [])
        if why:
            bad.append((str(c.get('key'))[:40], why))
            continue
        card = {k: c[k] for k in CARD_KEYS}
        card['needs'] = int(card['needs'])
        have.append(card)
        keys.add(card['key'])
        titles.add(str(card['title']).strip().lower())
        kept.append(card['key'])
    doc['cards'] = have
    return json.dumps(doc, indent=1, ensure_ascii=False) + '\n', kept, bad


def sources_entry(cid, title, detail, day):
    srcs = re.findall(r'https?://[^\s,;)\]|]+', ' '.join(detail))[:4]
    lanes = sorted(set(re.findall(r'lane=(\w+)', ' '.join(detail))))
    methods = sum(1 for x in detail if x.startswith('METHOD'))
    return '- %s (%s, harvested): %s - %d method(s)%s%s' % (
        cid, day, title[:110], methods, ('; lanes ' + ', '.join(lanes)) if lanes else '', ('; ' + ', '.join(srcs)) if srcs else '')


def in_sources(cid, root=None):
    """True when the sources file already holds a line of this answer (a crash after the commit must not append it twice)"""
    try:
        return ('- %s (' % cid) in open(os.path.join(root or ROOT, *SOURCES.split('/')), encoding='utf-8', errors='replace').read()
    except OSError:
        return False


# ------------------------------------------------------------------------------------------------------- state, io
def load_json(path, default):
    try:
        return json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return default


def atomic_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(obj, f, indent=1, sort_keys=True)
        f.write('\n')
    os.replace(tmp, path)


def slim_rows(n_runners=16):
    """{id: (verdict, head, '')}: the research cards the hub holds only as slim rows (the answer text is in the run artifact, 100+ MB a run: not fetched)"""
    try:
        import fleet_queue as Q
        got = Q.prefetch(['done-r%d' % r for r in range(n_runners)])
    except Exception:                                           # noqa: BLE001 (an unreadable hub: nothing is harvested this pass)
        return {}
    out = {}
    for d in got.values():
        for t in ((d or {}).get('tasks') or []) + ((d or {}).get('older') or []):
            cid = str(t.get('id') or '')
            if ID_RX.match(cid) and not t.get('answer'):
                out[cid] = (t.get('verdict') or '?', '%s [-] %s %s %s: %s' % (cid, t.get('room') or '-', t.get('verdict') or '?',
                                                                              t.get('model') or '-', t.get('title') or ''), cached_answer(cid))
    return out


def cached_answer(cid, cache=None):
    """the answer text of a slim card from a run artifact project_land already downloaded (land_cache), '' when none is there.
    11-06 22:5xZ (engine): all 9 study answers SI800001-9 were slim rows by the time the harvest ran (a done file keeps about
    2 h of whole rows beside the kill cards), so it read 0 answers; SI800007's text sat in the cache all the while. Only an
    attempt its own judge file calls PASS is read; the newest such attempt wins."""
    import glob
    best = None
    for f in glob.glob(os.path.join(cache or LAND_CACHE, '*', 'room_r*', 'answers', '*', '%s.*.md' % cid)):
        try:
            if json.load(open(f + '.judge.json', encoding='utf-8')).get('verdict') != 'PASS':
                continue
            m = os.path.getmtime(f)
        except (OSError, ValueError, AttributeError):
            continue
        if best is None or m > best[0]:
            best = (m, f)
    if not best:
        return ''
    try:
        return open(best[1], encoding='utf-8', errors='replace').read()
    except OSError:
        return ''


def hub_answers_text(n_runners=16, got=None):
    """the `fleet_queue answers --full` text, from ONE parallel read of the done files. HARVEST-BLIND (11-11 16:4xZ, engine):
    the subprocess read the 16 done files one after another and passed its 240 s timeout, so every pass read 0 answers while
    19 CARD WRITERs of the day sat PASSed with their text in the hub; the catalog stayed empty and the rooms ran dry (7 cards
    for 111 seats). Same lines as cmd_answers: '<id> [<line>] r<N> <verdict> <model>: <answer>'."""
    if got is None:
        import fleet_queue as Q
        got = Q.prefetch(['done-r%d' % r for r in range(n_runners)])
    out = []
    for slug, d in got.items():
        r = slug.rsplit('-r', 1)[-1]
        for t in (d or {}).get('tasks') or []:
            if t.get('answer'):
                out.append('%s [%s] r%s %s %s: %s' % (t.get('id'), t.get('line') or '-', r, t.get('verdict'),
                                                      t.get('model') or t.get('agent'), t.get('answer')))
    return '\n'.join(out)


def fetch_answers(run=None, slim=None):
    """({id: (verdict, head, text)}): the answers of the research feed's ids the hub's done files still hold, and the slim
    rows (no text) of the others"""
    import answers_judge as AJ
    text = run() if run else hub_answers_text()
    out = {}
    for cid, row in (slim_rows() if slim is None else slim).items():
        out[cid] = row
    for cid, body in AJ.split_answers(text).items():
        if not ID_RX.match(cid):
            continue
        head = body.splitlines()[0]
        m = re.match(r'SI\d+ \[[^\]]*\] \S+ (\w+) ', head)
        out[cid] = (m.group(1) if m else '?', head, body)
    return out


READY_CACHE = os.path.join(ENGINE, 'research_box_ready.json')   # the last measured answer: a slow ssh never aborts a refill
READY_TTL_S = 12 * 3600
READY_SAY = ['']                                                  # the word refill's line carries ('' when it measured)


def box_ready(run=None, tries=2, cache=None, now=None):
    """True when the loop box's coin_hunt can read the arms file (the box repo is synced by hand: until it holds research_arms an RS round
    would be BASE only, and its label would be spent). A slow ssh is tried once more (each try capped at BOX_READY_S, ORCH-CYCLE-SLOW);
    when every try times out the LAST measured answer stands (READY_CACHE, at most READY_TTL_S old) - 11-13: six cycles 08:00-10:42Z died
    on an ssh timeout right here and the arms queue stood still at 168 with its file untouched since 03:17Z (HUNT-THROUGHPUT)."""
    cache = cache or READY_CACHE
    now = time.time() if now is None else now
    said = ''
    for _ in range(max(1, tries)):
        try:
            cmd = ['ssh', '-o', 'ConnectTimeout=20', '-o', 'BatchMode=yes', 'vultr',
                   'grep -q research_arms %s && echo READY || echo OLD' % BOX_CODE]
            if run:
                rc, out = run(cmd, None)
            else:
                r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', timeout=BOX_READY_S, **NOWIN)
                rc, out = r.returncode, (r.stdout or '') + (r.stderr or '')
            ok = rc == 0 and 'READY' in out
            atomic_json(cache, {'ok': ok, 'at': now})
            READY_SAY[0] = ''
            return ok
        except subprocess.TimeoutExpired:
            said = 'ssh timed out'
    got = load_json(cache, {}) or {}
    at = float(got.get('at') or 0)
    if got and now - at < READY_TTL_S:
        READY_SAY[0] = '%s; the last measured answer stands (%.0f min old)' % (said, (now - at) / 60.0)
        return bool(got.get('ok'))
    READY_SAY[0] = '%s and no measured answer to fall back on' % said
    return False


def push_box(arms, run=None):
    """the arms file on the box, written whole and moved into place (coin_hunt reads it at the start of each round)"""
    cmd = ['ssh', '-o', 'ConnectTimeout=20', '-o', 'BatchMode=yes', 'vultr',
           'cat > %s.tmp && mv %s.tmp %s' % (ARMS_BOX, ARMS_BOX, ARMS_BOX)]
    data = json.dumps(arms, indent=1, sort_keys=True)
    if run:
        return run(cmd, data)
    r = subprocess.run(cmd, input=data, capture_output=True, text=True, encoding='utf-8', timeout=120, **NOWIN)
    return r.returncode, (r.stdout or '') + (r.stderr or '')


def note_writer_yield(kept, refused, day=None, dry=False, state_path=None):
    """WRITER-YIELD (11-11, engine): fold one card answer's kept/refused into the day's share in the feed's state, so the feed
    asks for 12 cards a writer while at least half of what the writers bring is kept, and 6 when the catalog refuses most of
    it. The refusals are the catalog's own words ('key ... is in the catalog already', 'the same title is in the catalog').

    EXPLORE-UNBRAKE (engine 11-13, row t_261113194432ca4e1b): the record also carries `arms`, the arms queue at the moment of
    the yield. A share alone cannot say whether the yield still holds - the queue it braked for is what has to be compared,
    and research_feed.yield_brake() is the one rule that does it (a record written at 168 arms braked nothing at 1)."""
    import research_feed as RF
    d = str(day) if day else RF.utc_day().isoformat()
    arms = RF.unhunted()

    def upd(st):
        y = st.get('writer_yield') or {}
        if y.get('day') != d:
            y = {'day': d, 'kept': 0, 'asked': 0}
        y['kept'] += int(kept)
        y['asked'] += int(kept) + int(refused)
        y['share'] = round(y['kept'] / y['asked'], 3) if y['asked'] else None
        y['arms'] = arms                                  # the queue this yield brakes for; yield_brake compares it
        y['at'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
        st['writer_yield'] = y
        return y
    return None if dry else RF.update_state(upd, state_path or RF.STATE)


def mark_card(cid, verdict, state_path=None):
    """research_feed --mark for the card of this answer (its key is the one queued under this id); False when no key holds the id.
    STATE-LOCK (11-11): the load..save runs inside research_feed.update_state's one lock, so the feed's 240 s step and this
    mark never drop each other's updates."""
    import research_feed as RF

    def mark(st):
        keys = [k for k, v in st['queued'].items() if v == cid]
        for k in keys:
            st['done'][k] = verdict
            st['queued'].pop(k, None)
        return bool(keys)
    return RF.update_state(mark, state_path or RF.STATE)


def known_for(asset, shipped_path=None, board_path=None):
    """(knob, value) pairs already live or already hunted into a scoreboard row of THIS asset: such an arm tests nothing new for it"""
    pairs = set()
    for coin, ent in load_json(shipped_path or os.path.join(ENGINE, 'shipped.json'), {}).items():
        m = re.match(r'[A-Za-z]+', str(coin))
        if m and m.group(0).lower() == asset:
            pairs |= {(k, str(v)) for k, v in (ent.get('knobs') or {}).items()}
    for r in load_json(board_path or os.path.join(ENGINE, 'scoreboard.json'), []):
        m = re.match(r'[A-Za-z]+', str(r.get('coin') or ''))
        if m and m.group(0).lower() == asset:
            pairs |= {(k, str(v)) for k, v in (r.get('knobs') or {}).items()}
    return pairs


def passing(rows):
    """scoreboard rows a research arm made it to: the hunt's own name carries the family (ap_<COIN>_RS<digest>_<time>)"""
    return [r for r in rows if re.search(r'ap_\w+?_RS[0-9a-f]*_', str(r.get('candidate') or '')) and not r.get('failed')]


def box_cmd(cmd, data=None, run=None, timeout=BOX_CMD_S):
    """one command on the loop box -> (ok, out). run= lets a test plant the box."""
    if run:
        return run(cmd, data)
    r = subprocess.run(['ssh', '-o', 'ConnectTimeout=20', '-o', 'BatchMode=yes', 'vultr', cmd],
                       input=data, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout, **NOWIN)
    return r.returncode == 0, (r.stdout or '') + (r.stderr or '')


PROBE_PY = r'''
import glob, json, os, re, sys
out = []
for d in sorted(glob.glob(os.path.expanduser("~/engine_loop/ap_*_RS*"))):
    log = os.path.join(d, "run.log")
    if not os.path.exists(log):
        continue
    txt = open(log, errors="replace").read()
    sent = [int(x) for x in re.findall(r"sent: (\d+) arms", txt)]
    ts = re.findall(r"(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})Z", txt)
    mins = None
    if len(ts) > 1:
        import datetime as dt
        a, b = dt.datetime.fromisoformat(ts[0]), dt.datetime.fromisoformat(ts[-1])
        mins = round((b - a).total_seconds() / 60.0, 1)
    tried = set()
    for j in glob.glob(os.path.join(d, "*.json")):
        if j.endswith((".fresh.json", ".fresh_m.json")):
            continue
        try:
            o = json.load(open(j))
        except Exception:
            continue
        for t in (o.get("tried") or []):
            if isinstance(t, dict) and t.get("arm"):
                tried.add(str(t["arm"]))
        for a in (o.get("passed") or []):
            tried.add(str(a))
    for s in glob.glob(os.path.join(d, "send_*.out")):   # the arms a round sent: its last line {"BASE": run, "<arm>": run}
        for ln in open(s, errors="replace").read().splitlines():
            try:
                got = json.loads(ln) if ln.strip().startswith("{") else None
            except ValueError:
                continue
            if isinstance(got, dict):
                tried.update(str(k) for k in got if k != "BASE")
    out.append({"home": os.path.basename(d), "arms": sent[-1] if sent else 0,
                "minutes": mins, "finished": "done after" in txt, "tried": sorted(tried)})
print(json.dumps(out))
'''


def rounds(run=None):
    """the box's RS round homes: [{home, arms, minutes, finished, tried}]. A box that cannot be read gives [] (the batch is
    then sized by PER_ARM_DEFAULT and nothing is treated as hunted - it retries, never drops)."""
    if not BOX_PROBE:                      # the selftest: a unit test never opens an ssh
        return []
    ok, out = box_cmd('python3 -', data=PROBE_PY, run=run)
    try:
        got = json.loads(out.strip().splitlines()[-1])
        return got if isinstance(got, list) else []
    except (ValueError, IndexError, AttributeError):
        return []


STAMP_RX = re.compile(r'_(\d{8})$')                               # a round home's name ends in its start, MMDDHHMM
SLOPE_ROUNDS = 60                                                 # how many of the newest finished rounds arm_slope reads


def by_time(homes):
    """the round homes oldest first by the stamp that ends each name (the probe lists them by name: tag, then family); a
    home with no stamp keeps its place, first. shortcut: the stamp has no year, so homes across a new year sort wrong
    until the old ones age out; add the year if the box keeps them longer"""
    return sorted(homes, key=lambda h: (STAMP_RX.search(str(h.get('home') or '')) or [None, ''])[1])


def per_arm_minutes(homes=None, run=None):
    """minutes one arm takes in a round, the median over the rounds that state both their arms and their span; the last 12
    rounds only, so a changed round shape shows up. PER_ARM_DEFAULT until one round has measured it.
    ARM-WIDTH (11-12): 'the last 12' were the 12 LARGEST readings (sorted before the cut): 53.4 min an arm on the box's 92
    rounds, against 12.7 for its newest 12. They are the newest 12 by time now."""
    hs = rounds(run) if homes is None else homes
    xs = [h['minutes'] / h['arms'] for h in by_time(hs) if h.get('minutes') and h.get('arms')][-12:]
    if not xs:
        return PER_ARM_DEFAULT, 0
    xs = sorted(xs)
    mid = xs[len(xs) // 2] if len(xs) % 2 else (xs[len(xs) // 2 - 1] + xs[len(xs) // 2]) / 2.0
    return max(0.1, round(mid, 2)), len(xs)


def arm_slope(homes):
    """(the minutes ONE MORE arm adds to a round, finished rounds read), or (None, n): the median of the pairwise slopes
    (Theil-Sen) of round minutes over arms, the newest SLOPE_ROUNDS finished rounds. None until they carried two sizes at
    least 2x apart: one size cannot tell a round's fixed stages from its arms' own minutes."""
    pts = [(h['arms'], h['minutes']) for h in by_time(homes) if h.get('finished') and h.get('minutes') and h.get('arms')]
    pts = pts[-SLOPE_ROUNDS:]
    ns = [a for a, _ in pts]
    if not ns or max(ns) < 2 * min(ns):
        return None, len(pts)
    s = sorted((m2 - m1) / (a2 - a1) for i, (a1, m1) in enumerate(pts) for a2, m2 in pts[i + 1:] if a2 != a1)
    mid = s[len(s) // 2] if len(s) % 2 else (s[len(s) // 2 - 1] + s[len(s) // 2]) / 2.0
    return max(0.1, round(mid, 2)), len(pts)


def batch_size(homes=None, run=None, budget=None):
    """(arms the next round takes, minutes an arm, rounds measured), never more than BATCH_MAX.
    ARM-WIDTH (11-12, site; forge's RS-FLOW row): a round's minutes are its fixed stages (holdout, fresh read, the
    controller's 10-minute polls) plus a little per arm: 52.9 + 0.35 x arms over the box's 92 finished RS rounds, a 9-arm
    round as quick as a 2-arm one. Minutes / arms charged those stages to the arms, so a smaller batch read dearer and
    the batch shrank: 9 -> 2 -> 1 arm a round while 1,598 arms waited. The budget now pays what an arm adds (arm_slope).
    Until two sizes are measured the old reading sizes it, and the batch is at least twice the newest round's, so the next
    reading holds two sizes."""
    hs = rounds(run) if homes is None else homes
    b = ROUND_BUDGET_MIN if budget is None else budget
    slope, n = arm_slope(hs)
    if slope is not None:
        return max(1, min(BATCH_MAX, int(b / slope))), slope, n
    per, n = per_arm_minutes(hs)
    newest = [h['arms'] for h in by_time(hs) if h.get('arms')][-1:]
    return max(1, min(BATCH_MAX, max(int(b / per), 2 * newest[0] if newest else 1))), per, n


def hunted_arms(homes=None, run=None):
    """{asset: set(arm ids)} the FINISHED rounds already tried, read from each round home's send files (PROBE_PY). A round
    still running is not counted, so its arms stay in the batch and are tried again rather than lost.
    ARM-REFILL (11-12): it read the round json's 'tried', which the box never writes: 0 arms hunted in 94 homes."""
    hs = rounds(run) if homes is None else homes
    out = {}
    for h in hs:
        if not h.get('finished'):
            continue
        asset = re.match(r'ap_([A-Za-z]+)', str(h.get('home') or ''))
        if not asset:
            continue
        out.setdefault(asset.group(1).lower(), set()).update(h.get('tried') or [])
    return out


def plan_arms(arms_all, pending=None, hunted=None, size=None):
    """(batch, pending): every unhunted arm lives in exactly one of the two. `hunted` arms (finished rounds' own arm lists)
    leave both; the batch takes the OLDEST ids of each coin up to `size` (arm ids sort by card id, then index); the rest wait
    in pending. Nothing is dropped for being old: an arm leaves only once a round has tried it."""
    hunted = hunted or {}
    size = size or BATCH_MAX
    allids = {}
    for src in (arms_all or {}, pending or {}):
        for c, d in (src or {}).items():
            allids.setdefault(c, {}).update(d or {})
    batch, left = {}, {}
    for c, d in sorted(allids.items()):
        ids = sorted(set(d) - set(hunted.get(c) or ()))
        if not ids:
            continue
        for i in ids[:size]:
            batch.setdefault(c, {})[i] = d[i]
        for i in ids[size:]:
            left.setdefault(c, {})[i] = d[i]
    return batch, left


def refill(dry=False, push=push_box, ready=box_ready, homes=None, run=None, arms_path=None, pending_path=None):
    """ARM-REFILL (11-12, site; ARM-WIDTH's second fault): step plans the next batch only inside a pass that made a NEW
    arm, so a batch the box had hunted was never refilled from PENDING. The arms file held 1 arm a coin while 1,598
    waited, and a wider batch size could not reach a round. main runs this after every step: the next batch from what
    waits, pushed when it differs from the file the box has. A box that cannot be read retries the same arms (none
    dropped); a failed push writes nothing. dry: says the plan, pushes and writes nothing. -> the lines it says"""
    arms_path, pending_path = arms_path or ARMS_LOCAL, pending_path or PENDING
    arms_all, pend = load_json(arms_path, {}), load_json(pending_path, {})
    hs = rounds(run) if homes is None else homes
    n_batch, per, n_m = batch_size(hs)
    batch, rest = plan_arms(arms_all, pend, hunted_arms(hs), n_batch)
    if batch == arms_all:
        return []
    said = '%d arms a round (%s min an arm, %d round(s) measured): %d in the batch (was %d), %d waiting' % (
        n_batch, per, n_m, sum(len(d) for d in batch.values()), sum(len(d) for d in arms_all.values()),
        sum(len(d) for d in rest.values()))
    if dry:
        return ['REFILL (dry) ' + said]
    READY_SAY[0] = ''
    if not ready():
        return ['WAIT-BOX refill: the box repo has no research_arms in coin_hunt.py yet (sync %s)%s' % (
            BOX_CODE, ('; ' + READY_SAY[0]) if READY_SAY[0] else '')]
    try:
        rc, out = push(batch)
    except subprocess.TimeoutExpired:
        return ['PUSH-FAILED refill: the push ssh timed out; nothing written (the box may hold a .tmp, never the file)']
    if rc:
        return ['PUSH-FAILED refill: the next batch did not reach the box (%s); nothing written' % out.strip()[-100:]]
    atomic_json(arms_path, batch)
    atomic_json(pending_path, rest)
    return ['REFILL ' + said]


# ------------------------------------------------------------------------------------------------------- the pass
def step(dry=True, answers=None, state=None, arms_all=None, known=None, day=None, git=None, push=push_box, mark=mark_card, board=None,
         ready=box_ready, sources_has=in_sources, root_dir=None, cards_raw=None, writers=None, pending=None, hunted=None, size=None,
         homes=None, box=None):
    """(state, arms file, lines): the unread answers sorted. dry: nothing is written, pushed, committed or marked. known: a set of
    (knob, value) pairs for every coin (tests), else known_for(asset) per coin. One answer's failure is a line, never the end of the pass.
    ARM-BATCH: pending = the unhunted rest (default PENDING), hunted = {asset: ids} a finished round tried (default: read from
    the box's round homes), size = arms a round takes (default: measured per-arm minutes against the round budget), homes/box
    = the measurement's inputs, for the tests."""
    answers = fetch_answers() if answers is None else answers
    state = load_json(STATE, {'seen': {}}) if state is None else state
    arms_all = load_json(ARMS_LOCAL, {}) if arms_all is None else arms_all
    day = day or time.strftime('%m-%d', time.gmtime())
    lines = []
    n_in = n_arms = n_slim = n_cards = 0
    batch_cards = []                        # BATCH-COMMIT (item 64): the pass's cards go out in ONE commit
    box_ok = None
    writers = writer_ids() if writers is None else writers
    for cid in sorted(answers):
        if cid in state['seen']:
            continue                                            # harvested once: never read twice
        if cid in (state.get('slim') or {}):
            continue                                            # SLIM-ONCE: read once, reported once, never retried
        verdict, head, body = answers[cid]
        try:
            title = (re.search(r'PASS \S+: (?:ANSWER: )?(.*)$', head) or re.search(r'(?:PASS|FAIL)\S* \S+: (.*)$', head) or [None, head])[1][:110]
            sort, why, detail = sort_answer(body, verdict)
            if ('CARD WRITER' in head or cid in writers) and sort in ('method', 'none', 'arm') and verdict == 'PASS':     # STUDY-SUPPLY (11-07)
                detail, why = writer_cards(body)
                sort, why = ('cards', '%d card(s) written' % len(detail)) if detail else ('none', why)
            if sort == 'slim':                                  # SLIM-ONCE (11-11, engine's item 60): the hub keeps no text for
                state.setdefault('slim', {})[cid] = why          # these cards, so read and report one once - SI800020/22 were
                n_slim += 1                                     # retried every cycle and filled the log with the same line
                lines.append('SLIM %s: %s' % (cid, why))
                continue
            n_in += 1
            rec = {'sort': sort, 'why': why, 'at': time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime())}
            new_arms = {}
            if sort == 'arm':
                made = []
                for i, (env, coins) in enumerate(detail, 1):
                    aid = 'RS_%s_%d' % (cid, i)
                    fresh = [c for c in coins if not all((k, v) in (known if known is not None else known_for(c)) for k, v in env.items())]
                    if not fresh:
                        lines.append('SKIP-ARM %s: %s is live or already hunted on %s' % (cid, json.dumps(env), ','.join(coins)))
                        continue
                    for c in fresh:
                        new_arms.setdefault(c, {})[aid] = env
                    made.append(aid)
                    lines.append('ARM %s -> %s %s on %s' % (cid, aid, json.dumps(env), ','.join(fresh)))
                if not made:
                    rec.update(sort='none', why='every arm it states is live or already hunted')
                    lines.append('SKIP %s: %s' % (cid, rec['why']))
                else:
                    rec['arms'] = made
                    n_arms += len(made)
            elif sort == 'cards':
                raw0 = open(os.path.join(root_dir or ROOT, *CARDS_REL.split('/')), encoding='utf-8').read() if cards_raw is None else cards_raw
                _t, kept, bad = add_cards(raw0, detail)
                rec.update(kept=kept, refused=bad)
                y = note_writer_yield(len(kept), len(bad), dry=dry)     # WRITER-YIELD: the ask follows what the catalog keeps
                lines.append('CARDS %s -> %s: %d kept (%s)%s' % (cid, CARDS_REL, len(kept), ', '.join(kept) or '-',
                                                                '; refused ' + '; '.join('%s: %s' % kb for kb in bad) if bad else ''))
                if y:
                    lines.append('YIELD %s: %d kept of %d brought (share %s), today %d of %d = %s'
                                 % (cid, len(kept), len(kept) + len(bad), round(len(kept) / (len(kept) + len(bad)), 3) if (len(kept) + len(bad)) else None,
                                    y['kept'], y['asked'], y['share']))
            elif sort == 'method':
                rec['entry'] = sources_entry(cid, title, detail, day)
                lines.append('METHOD %s -> %s: %s' % (cid, SOURCES, rec['entry'][:150]))
            else:
                lines.append('SKIP %s: %s' % (cid, why))
            if dry:
                continue
            if rec['sort'] == 'cards' and rec.get('kept'):
                batch_cards.append((cid, rec['kept'], detail))     # BATCH-COMMIT: one commit for the whole pass
                n_cards += len(rec['kept'])
            if rec['sort'] == 'method' and not sources_has(cid):
                git.append_commit(SOURCES, rec['entry'], 'RESEARCH_SOURCES: %s harvested from its study answer (research_harvest)' % cid)
            if new_arms:
                if box_ok is None:
                    box_ok = ready()
                if not box_ok:
                    lines.append('WAIT-BOX %s: the box repo has no research_arms in coin_hunt.py yet; the answer stays unread (sync %s)' % (cid, BOX_CODE))
                    n_in -= 1
                    n_arms -= len(rec['arms'])
                    continue
                merged = {c: dict(d) for c, d in arms_all.items()}
                for c, d in new_arms.items():
                    merged.setdefault(c, {}).update(d)
                # ARM-BATCH: a round carries the next batch of unhunted arms, sized by the minutes an arm measures on the
                # box's own rounds; every other arm waits in PENDING; an arm leaves only after a finished round tried it.
                pend = load_json(PENDING, {}) if pending is None else pending
                hs = homes if homes is not None else (rounds(box) if (hunted is None or size is None) else [])
                hz = hunted_arms(hs) if hunted is None else hunted
                if size is None:
                    n_batch, per, n_m = batch_size(hs)
                else:
                    n_batch, per, n_m = size, PER_ARM_DEFAULT, 0
                batch, rest = plan_arms(merged, pend, hz, n_batch)
                lines.append('BATCH %d arms a round (%s min an arm, %d round(s) measured), %d waiting, %d already hunted'
                             % (n_batch, per, n_m, sum(len(d) for d in rest.values()), sum(len(v) for v in hz.values())))
                rc, out = push(batch)                           # the box first: the laptop file is what the autopilot starts rounds from
                if rc:
                    lines.append('PUSH-FAILED %s: the arms did not reach the box (%s); the answer stays unread' % (cid, out.strip()[-100:]))
                    n_in -= 1
                    n_arms -= len(rec['arms'])
                    continue
                arms_all = batch
                atomic_json(ARMS_LOCAL, arms_all)
                atomic_json(PENDING, rest)
            mark(cid, 'harvested -> %s' % (', '.join(rec.get('arms') or []) or rec['sort'] + ': ' + rec['why'][:80]))
            state['seen'][cid] = rec
            atomic_json(STATE, state)
        except Exception as e:                                  # noqa: BLE001 (this answer only: the next one still runs)
            lines.append('FAILED %s: %s: %s' % (cid, type(e).__name__, str(e)[:160]))
    # BATCH-COMMIT (11-11, engine's item 64): every writer answer used to commit and push on its own (10-20 a pass) and
    # those pushes raced engine's merges ('cannot lock ref HEAD' twice in one landing). One commit a pass now; add_cards
    # checks each card as it appends, so a batch is as safe as a single card.
    if not dry and batch_cards:
        all_cards = [c for _cid, _kept, cards in batch_cards for c in cards]
        kept_now = [k for _cid, kept, _cards in batch_cards for k in kept]
        who = ', '.join(cid for cid, _k, _c in batch_cards)[:160]
        git.write_commit(CARDS_REL, lambda raw: add_cards(raw, all_cards)[0],
                         'research_cards: %d study card(s) written by the research room (%s, research_harvest): %s'
                         % (len(kept_now), who, ', '.join(kept_now)[:800]))
    rows = load_json(os.path.join(ENGINE, 'scoreboard.json'), []) if board is None else board
    seen = state['seen'].values()
    if n_in or n_slim or any(x.startswith(('FAILED', 'WAIT-BOX', 'PUSH-FAILED')) for x in lines):
        lines.append('research_harvest: answers read %d now (%d total), slim %d, arms made %d (%d in all), sources %d, none %d, arms passing %d'
                     % (n_in, len(state['seen']), n_slim, n_arms, sum(len(r.get('arms') or []) for r in seen),
                        sum(1 for r in seen if r['sort'] == 'method'), sum(1 for r in seen if r['sort'] == 'none'), len(passing(rows))))
    return state, arms_all, lines


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] != ['step']:
        print('usage: research_harvest.py step [--dry] | --selftest')
        return 2
    if os.path.exists(HOLD):
        print('HOLD: %s exists, research_harvest does nothing' % HOLD)
        return 0
    dry = '--dry' in argv
    st0 = load_json(STATE, {'seen': {}})
    if not dry and time.time() - float(st0.get('last_run') or 0) < GAP_S:
        return 0                                                # a pass every 30 minutes is plenty: the hub reads take about a minute
    git = None
    if not dry:
        import autoship_adapters as X
        git = X.Git()
        st0['last_run'] = time.time()
        atomic_json(STATE, st0)
    _st, _arms, lines = step(dry=dry, git=git, state=st0)
    try:
        lines += refill(dry=dry)                                # ARM-REFILL: the next batch, whether or not this pass made an arm
    except Exception as e:                                      # noqa: BLE001 (a refill failure is a line; the pass is done)
        lines.append('FAILED refill: %s: %s' % (type(e).__name__, str(e)[:160]))
    for ln in lines:
        print(ln)
    return 0


def selftest():
    import tempfile
    d = tempfile.mkdtemp()
    ok = []

    def t(cond, what):
        ok.append(bool(cond))
        print('%s %s' % ('ok  ' if cond else 'FAIL', what))
    global STATE, ARMS_LOCAL, PENDING, BOX_PROBE
    keep = (STATE, ARMS_LOCAL, PENDING, BOX_PROBE)
    STATE, ARMS_LOCAL, PENDING, BOX_PROBE = (os.path.join(d, 'st.json'), os.path.join(d, 'arms.json'),
                                             os.path.join(d, 'pending.json'), False)
    import research_feed as RF
    keep_feed, RF.STATE = RF.STATE, os.path.join(d, 'feed_state.json')    # FEED-LEAK (11-12): the yield plants wrote it too
    try:
        pad = ' The claim is checked against the page and holds.' * 3
        rule = 'ANSWER: Scale the take-profit ladder.\nARM: B4L_TP_SCALE=L:1.15 coins=xrp,doge\nCLAIM: wider long targets help.' + pad
        method = ('ANSWER: Catalog of sources.\nMETHOD 1: GitHub topic quant | SOURCE: https://github.com/topics/quantitative-finance\n'
                  '  MERGE: lane=algorithm; first study card TASK: enumerate repos.' + pad)
        bad = 'ANSWER: try it.\nARM: B4L_TP_SCALE=L:9\nCLAIM: bigger.' + pad
        loose = 'ANSWER: wider.\nCLAIM 1: with B4L_WT_N1=640 the lag falls.' + pad
        quoted = 'ANSWER: context.\nMETHOD 1: x | SOURCE: https://a.b/c\nThe live B4L_WT_N1: 748 is slow.\nMERGE: lane=math;' + pad
        live = 'ANSWER: again.\nARM: B4L_WT_N1=598\nCLAIM: x' + pad
        noop = 'ANSWER: same.\nARM: B4L_TP_SCALE=L:1.0\nCLAIM: x' + pad
        ans = {'SI800001': ('PASS', 'SI800001 [-] r1 PASS m: ANSWER: Scale', rule), 'SI800002': ('PASS', 'SI800002 [-] r1 PASS m: ANSWER: Catalog', method),
               'SI800003': ('PASS', 'SI800003 [-] r1 PASS m: ANSWER: x', 'ANSWER: x'), 'SI800004': ('PASS', 'SI800004 [-] r1 PASS m: ANSWER: try', bad),
               'SI800005': ('FAIL', 'SI800005 [-] r1 FAIL m: ANSWER: x', rule), 'SI800006': ('PASS', 'SI800006 [-] r1 PASS m: ANSWER: wider', loose),
               'SI800007': ('PASS', 'SI800007 [-] r1 PASS m: ANSWER: again', live), 'SI800008': ('PASS', 'SI800008 [-] r1 PASS m: ANSWER: s', ''),
               'SI800010': ('PASS', 'SI800010 [-] r1 PASS m: ANSWER: context', quoted), 'SI800011': ('PASS', 'SI800011 [-] r1 PASS m: ANSWER: same', noop)}
        known = {('B4L_WT_N1', '598')}
        st, arms, lines = step(True, ans, {'seen': {}}, {}, known, '11-06')
        sorts = {ln.split()[1].rstrip(':'): ln.split()[0] for ln in lines if ln.split()[0] in ('ARM', 'METHOD', 'SKIP', 'SKIP-ARM', 'SLIM')}
        t(sorts.get('SI800001') == 'ARM' and any('RS_SI800001_1' in x and 'xrp,doge' in x for x in lines), 'a rule with a stated knob level becomes an arm on the coins it names')
        t(sorts.get('SI800002') == 'METHOD', 'a method with no knob goes to the sources file, not to the hunt')
        t(sorts.get('SI800003') == 'SKIP', 'an empty answer is skipped')
        t(sorts.get('SI800004') == 'SKIP' and 'range' in [x for x in lines if 'SI800004' in x][0], 'plant: a knob value out of range (L:9) makes no arm and says why')
        t(sorts.get('SI800005') == 'SKIP' and 'judge said FAIL' in [x for x in lines if 'SI800005' in x][0], 'plant: a FAIL answer is never harvested whatever it states')
        t(sorts.get('SI800006') == 'ARM', 'a knob value on a CLAIM line is an arm too')
        t(sorts.get('SI800007') in ('SKIP', 'SKIP-ARM'), 'plant: an arm that is live already tests nothing new (skipped)')
        t(sorts.get('SI800008') == 'SLIM', 'a card the hub holds as a slim row is neither sorted nor marked (engine still holds it open)')
        cdir = os.path.join(d, 'cache', '42', 'room_r0', 'answers', 'engine_x01')
        os.makedirs(cdir)
        for n, v, txt in ((1, 'FAIL', 'ANSWER: wrong one'), (2, 'PASS', method)):
            open(os.path.join(cdir, 'SI800012.%d.md' % n), 'w', encoding='utf-8').write(txt)
            json.dump({'verdict': v}, open(os.path.join(cdir, 'SI800012.%d.md.judge.json' % n), 'w', encoding='utf-8'))
        t(cached_answer('SI800012', os.path.join(d, 'cache')) == method and cached_answer('SI800013', os.path.join(d, 'cache')) == ''
          and sort_answer(cached_answer('SI800012', os.path.join(d, 'cache')))[0] == 'method' and sort_answer('')[0] == 'slim',
          'a slim card whose answer sits in the land cache is read from its PASS attempt (a FAIL attempt and a missing card give no text)')
        an, _w = arms_of('ANSWER: x\nARM: B4L_CK=0.02 coins=xrp\nARM: B4L_SG=8 + B4L_SRC=hl2 coins=doge\nARM: B4L_TPL=1.2\n')
        wc, _e = writer_cards('```json\n[{"key": "k", "task": "calibrate our CK knob", "output": "an ARM line B4L_CK=<value>"}]\n```')
        t(({'B4L_WT_CIK': '0.02'}, ('xrp',)) in an and ({'B4L_WT_SIG': '8', 'B4L_WT_SRC': 'hl2'}, ('doge',)) in an
          and not any('B4L_TP_LEVEL' in e for e, _c in an) and real_knobs('B4L_WT_CIK=1 B4L_CKX=2') == 'B4L_WT_CIK=1 B4L_CKX=2'
          and 'B4L_WT_CIK=<value>' in wc[0]['output'],
          'plant ARM-NAMES (11-11): a family label in an ARM line is read as its real knob (CK -> WT_CIK, SG -> WT_SIG, SRC -> '
          'WT_SRC); TPL 1.2 is no TP_LEVEL value and makes no arm; a real name and a longer word stay; a writer card is rewritten')
        import answers_judge as AJ
        hub = {'done-r2': {'tasks': [{'id': 'SI803312', 'verdict': 'PASS', 'model': 'm/beam', 'answer': 'ANSWER: six cards\nCARD 1'},
                                     {'id': 'SI803313', 'verdict': 'PASS', 'model': 'm/x'}]}, 'done-r3': {}}
        txt = hub_answers_text(got=hub)
        sp = AJ.split_answers(txt)
        t(list(sp) == ['SI803312'] and sp['SI803312'].splitlines()[0].startswith('SI803312 [-] r2 PASS m/beam: ANSWER')
          and 'CARD 1' in sp['SI803312'] and hub_answers_text(got={}) == '',
          'plant HARVEST-BLIND (11-11): the answers come from one parallel read of the done files, in the cmd_answers line form; '
          'a row with no answer and an empty runner give no text')
        t(sorts.get('SI800010') == 'METHOD', 'plant: a number quoted outside a CLAIM or ARM line (the live N1 748) is no arm')
        t(sorts.get('SI800011') in ('SKIP', 'SKIP-ARM'), 'plant: a scale of 1 is the live knob and makes no arm')
        t(valid_value('B4L_WT_SIG', '1') is None and valid_value('B4L_WT_SIG', '8') == '8' and valid_value('B4L_WT_N1', 'Â²') is None
          and valid_value('B4L_WT_N1', '0598') == '598' and valid_value('B4L_CFG_SCALE', '{"set_mult": true}') is None,
          'plant: SIG under 2, a superscript digit, a boolean factor are refused; 0598 is read as 598')
        t(sort_answer(method)[0] == 'method' and sort_answer(rule)[0] == 'arm' and sort_answer(rule)[0] != 'method', 'plant: sort_answer separates arm from method')
        pushed, marked, committed = [], [], []

        class G:
            def append_commit(self, rel, text, subject):
                committed.append((rel, text))
        real = {k: v for k, v in ans.items() if k != 'SI800008'}
        st2, arms2, lines2 = step(False, real, {'seen': {}}, {}, known, '11-06', G(), lambda a: (pushed.append(a) or (0, '')),
                                  lambda cid, v: marked.append((cid, v)) or True, [], lambda: True, lambda c: False)
        t(len(st2['seen']) == 9 and len(pushed) >= 1 and len(committed) == 2 and committed[0][0] == SOURCES and len(marked) == 9,
          'a real pass records every readable answer, pushes the arms, commits the sources lines and marks each card')
        pushed.clear(), marked.clear(), committed.clear()
        st3, arms3, lines3 = step(False, real, st2, arms2, known, '11-06', G(), lambda a: pushed.append(a) or (0, ''),
                                  lambda cid, v: marked.append((cid, v)) or True, [], lambda: True, lambda c: False)
        t(pushed == [] and marked == [] and committed == [] and not [x for x in lines3 if x.split()[0] in ('ARM', 'METHOD', 'SKIP')],
          'an answer already harvested is never read twice')
        committed.clear()
        s4, a4, l4 = step(False, {'SI800001': ans['SI800001'], 'SI800002': ans['SI800002']}, {'seen': {}}, {}, known, '11-06', G(), lambda a: (1, 'ssh down'),
                          lambda cid, v: True, [], lambda: True, lambda c: False)
        t('SI800001' not in s4['seen'] and 'SI800002' in s4['seen'] and any(x.startswith('PUSH-FAILED') for x in l4) and a4 == {},
          'plant: a failed push leaves the arm answer unread and the laptop file unwritten; the next answer still runs')
        s5, a5, l5 = step(False, {'SI800001': ans['SI800001']}, {'seen': {}}, {}, known, '11-06', G(), lambda a: (0, ''), lambda cid, v: True, [], lambda: False)
        t('SI800001' not in s5['seen'] and any(x.startswith('WAIT-BOX') for x in l5) and a5 == {},
          'plant: a box whose coin_hunt cannot read the arms file gets none (the answer stays unread)')
        committed.clear()
        s6, a6, l6 = step(False, {'SI800002': ans['SI800002'], 'SI800001': ans['SI800001']}, {'seen': {}}, {}, known, '11-06', G(), lambda a: (0, ''),
                          lambda cid, v: True, [], lambda: True, lambda c: c == 'SI800002')
        t(committed == [] and 'SI800002' in s6['seen'], 'a sources line already in the file is not appended twice')

        class Boom(G):
            def append_commit(self, rel, text, subject):
                raise RuntimeError('not master')
        s7, a7, l7 = step(False, {'SI800002': ans['SI800002'], 'SI800001': ans['SI800001']}, {'seen': {}}, {}, known, '11-06', Boom(), lambda a: (0, ''),
                          lambda cid, v: True, [], lambda: True, lambda c: False)
        t('SI800001' in s7['seen'] and 'SI800002' not in s7['seen'] and any(x.startswith('FAILED SI800002') for x in l7),
          'plant: a failing sources commit is a FAILED line for that answer, and the next answer still runs')
        many = {'xrp': {'RS_SI8000%02d_1' % i: {'B4L_WT_N1': '600'} for i in range(12)}}
        # ARM-BATCH plant: 30 arms on one coin are hunted across rounds by a measured batch, none lost
        arms30 = {'xrp': {'RS_SI8000%02d_1' % i: {'B4L_WT_N1': str(600 + i)} for i in range(30)}}
        homes30 = [{'home': 'ap_XRP_RSabcd_1', 'arms': 10, 'minutes': 20.0, 'finished': True, 'tried': []},
                   {'home': 'ap_XRP_RSabcd_2', 'arms': 10, 'minutes': 30.0, 'finished': True, 'tried': []}]
        t(batch_size(homes30) == (20, 2.5, 2), 'one size measured (10 arms twice): the old reading says 12 (2.5 min an arm), and '
          'the batch is twice the newest round\'s, 20, so the next reading holds two sizes (%s)' % (batch_size(homes30),))
        size30 = 12                                            # the plants below: a round of 12
        # ARM-WIDTH (11-12): the box's shape, a fixed 20 min a round plus 1 min an arm, measured at 2 and 9 arms
        box = [{'home': 'ap_ADA_RS1_1112%04d' % i, 'arms': a, 'minutes': 20.0 + a, 'finished': True, 'tried': []}
               for i, a in enumerate([2, 9, 2, 9, 2, 9])]
        t(arm_slope(box) == (1.0, 6) and batch_size(box) == (24, 1.0, 6),
          'ARM-WIDTH: 20 min a round + 1 min an arm -> 1 min an arm, 24 arms (BATCH_MAX) (%s)' % (batch_size(box),))
        t(per_arm_minutes(box) == (7.11, 6), 'ARM-WIDTH: the old reading on the same rounds charges the 20 fixed minutes to the '
          'arms: 7.11 min an arm, 4 arms a round (%s)' % (per_arm_minutes(box),))
        stuck = [{'home': 'ap_XRP_RS1_1112%04d' % i, 'arms': 2, 'minutes': 20.0, 'finished': True, 'tried': []} for i in range(8)]
        t(arm_slope(stuck)[0] is None and batch_size(stuck)[0] == 4,
          'ARM-WIDTH: 2-arm rounds only -> no slope; 10 min an arm would say 3, the batch is 4 so the next round measures a new size')
        two = [dict(h, arms=8) for h in stuck[:4]] + stuck[4:]
        t(arm_slope(two)[0] is not None and arm_slope([dict(h, arms=3) for h in stuck[:4]] + stuck[4:])[0] is None,
          'ARM-WIDTH: rounds of 2 and 8 arms give a slope; 2 and 3 are too close to tell the stages from the arms')
        late = [{'home': 'ap_ADA_RS1_11121000', 'arms': 2, 'minutes': 200.0, 'finished': True},
                {'home': 'ap_ADA_RS1_11120900', 'arms': 9, 'minutes': 29.0, 'finished': True},
                {'home': 'ap_ADA_RS1_11120800', 'arms': 2, 'minutes': 22.0, 'finished': True},
                {'home': 'ap_ADA_RS1_11121100', 'arms': 9, 'minutes': 0.0, 'finished': False}]
        t([h['home'][-4:] for h in by_time(late)] == ['0800', '0900', '1000', '1100'] and arm_slope(late) == (0.1, 3),
          'ARM-WIDTH: rounds read oldest first by their stamp, a running round is not read, a falling slope is 0.1 at least')
        t(per_arm_minutes([{'home': 'ap_X_RS_1112%04d' % i, 'minutes': m, 'arms': 1} for i, m in enumerate([90] * 8 + [5] * 12)]) == (5.0, 12),
          'ARM-WIDTH: the old reading takes the newest 12 rounds (5 min), not the 12 slowest (90 min: the 8 oldest rounds)')
        # ARM-REFILL (11-12): a pass with no new arm still refills a hunted batch from what waits
        ap, pp = os.path.join(d, 'refill_arms.json'), os.path.join(d, 'refill_pending.json')
        atomic_json(ap, {'xrp': {'RS_SI800001_1': {'B4L_WT_N1': '600'}}})
        atomic_json(pp, {'xrp': {'RS_SI8001%02d_1' % i: {'B4L_WT_N1': str(601 + i)} for i in range(30)}})
        rh = box + [{'home': 'ap_XRP_RS1_11120099', 'arms': 2, 'minutes': 22.0, 'finished': True, 'tried': ['RS_SI800001_1']}]
        pushed = []
        say = refill(push=lambda b: pushed.append(b) or (0, ''), ready=lambda: True, homes=rh, arms_path=ap, pending_path=pp)
        now_b, now_p = load_json(ap, {}), load_json(pp, {})
        t(len(pushed) == 1 and len(now_b['xrp']) == 24 and len(now_p['xrp']) == 6 and 'RS_SI800001_1' not in now_b['xrp']
          and pushed[0] == now_b and say == ['REFILL 24 arms a round (1.0 min an arm, 7 round(s) measured): 24 in the batch '
                                             '(was 1), 6 waiting'], 'ARM-REFILL: the hunted arm leaves; the 24 oldest of the '
          '30 waiting go to the box and the file, 6 wait (%s)' % say)
        t(refill(push=lambda b: pushed.append(b) or (0, ''), ready=lambda: True, homes=rh, arms_path=ap, pending_path=pp) == []
          and len(pushed) == 1, 'ARM-REFILL: a batch already on the box is not pushed again')
        atomic_json(ap, {'xrp': {'RS_SI800001_1': {'B4L_WT_N1': '600'}}})
        atomic_json(pp, {'xrp': {'RS_SI800101_1': {'B4L_WT_N1': '601'}}})
        dry_say = refill(dry=True, push=lambda b: pushed.append(b) or (0, ''), ready=lambda: True, homes=rh, arms_path=ap, pending_path=pp)
        fail_say = refill(push=lambda b: (1, 'ssh: connect to host vultr port 22: timed out'), ready=lambda: True, homes=rh,
                          arms_path=ap, pending_path=pp)
        wait_say = refill(push=lambda b: pushed.append(b) or (0, ''), ready=lambda: False, homes=rh, arms_path=ap, pending_path=pp)
        t(dry_say[0].startswith('REFILL (dry) ') and fail_say[0].startswith('PUSH-FAILED refill') and wait_say[0].startswith('WAIT-BOX')
          and len(pushed) == 1 and list(load_json(ap, {})['xrp']) == ['RS_SI800001_1'],
          'ARM-REFILL: dry, a failed push and a box not ready change nothing and push nothing')
        # HUNT-THROUGHPUT (11-13): five cycles 08:00-10:20Z died on a 60 s ssh timeout inside refill's readiness check and the
        # arms queue stood still at 168 (its file untouched since 03:17Z). A slow ssh is retried once; when the box stays slow
        # the LAST measured answer stands, so a refill is never aborted by one slow ssh.
        rc_path = os.path.join(d, 'box_ready.json')
        atomic_json(rc_path, {'ok': True, 'at': 1000.0})
        tries = []

        def _slow(cmd, data=None):
            tries.append(1)
            raise subprocess.TimeoutExpired(cmd=cmd, timeout=60)

        t(box_ready(run=_slow, cache=rc_path, now=2000.0) is True and len(tries) == 2 and 'last measured' in READY_SAY[0],
          'HUNT-THROUGHPUT: a slow ssh is tried twice, then the last measured READY stands - a refill is never aborted')
        t(box_ready(run=_slow, cache=rc_path, now=1000.0 + READY_TTL_S + 1) is False and 'no measured answer' in READY_SAY[0],
          'HUNT-THROUGHPUT: past the 12 h window a slow ssh is a NO, never a stale yes')
        seen = []

        def _ready(cmd, data=None):
            seen.append(1)
            return 0, 'READY\n'

        t(box_ready(run=_ready, cache=rc_path, now=3000.0) is True and (load_json(rc_path, {}) or {}).get('ok') is True
          and READY_SAY[0] == '' and len(seen) == 1,
          'HUNT-THROUGHPUT: a measured READY is kept, wordless, for the next slow ssh')
        # ARM-REFILL (11-12): the box's round json names no arm ('rounds': [{'arms': 1, 'passed': []}]); its send_*.out does
        hd = os.path.join(d, 'home', 'engine_loop', 'ap_ENA_RS429d_11120810')
        os.makedirs(hd)
        open(os.path.join(hd, 'run.log'), 'w').write('2026-11-12T08:11:04Z ENA3mW_C round 12 sent: 2 arms against the base {}\n'
                                                     '2026-11-12T08:21:18Z ENA3mW_C done after 12 rounds: knobs {}\n')
        open(os.path.join(hd, 'ENA3mW_C.json'), 'w').write('{"knobs": {}, "rounds": [{"arms": 1, "passed": []}], "sent": null}')
        open(os.path.join(hd, 'send_ENA3mW_C_1794471064.out'), 'w').write(
            'RS_SI804186_1\nRS_SI804186_1 -> 43180855842\nBASE -> fleet@43180856657\n'
            '{"BASE": "fleet@43180856657", "RS_SI804186_1": "43180855842"}\n')
        env = dict(os.environ, HOME=os.path.join(d, 'home'), USERPROFILE=os.path.join(d, 'home'))
        pr = subprocess.run([sys.executable, '-I', '-'], input=PROBE_PY, capture_output=True, text=True, env=env, timeout=60, **NOWIN)
        got = json.loads(pr.stdout.strip().splitlines()[-1]) if pr.stdout.strip() else []
        t(got and got[0]['tried'] == ['RS_SI804186_1'] and got[0]['finished'] and got[0]['minutes'] == 10.2
          and hunted_arms(got) == {'ena': {'RS_SI804186_1'}},
          'ARM-REFILL: the box probe reads a finished round\'s arms from its send file (%s)' % (got or pr.stderr[-200:]))
        first, rest = plan_arms(arms30, {}, {}, size30)
        t(len(first['xrp']) + len(rest['xrp']) == 30 and not (set(first['xrp']) & set(rest['xrp'])),
          'plant: no arm is dropped for being old; the batch and the pending hold all 30 between them')
        tried, rounds_run, batch = [], 0, first
        while batch:
            rounds_run += 1
            ids = sorted(i for d in batch.values() for i in d)
            tried += ids
            batch, rest = plan_arms({}, rest, {'xrp': set(ids)}, size30)      # the round finished and tried exactly its batch
        t(len(tried) == 30 and len(set(tried)) == 30 and sorted(tried) == sorted(arms30['xrp']),
          'plant: 30 arms on one coin are hunted over %d rounds, each arm exactly once, none lost' % rounds_run)
        t(rounds_run == 3, 'plant: 30 arms at 12 a round take 3 rounds')
        gone = plan_arms({}, {'xrp': dict(arms30['xrp'])}, {'xrp': set(list(sorted(arms30['xrp']))[:5])}, size30)
        t(len(gone[0]['xrp']) == 12 and len(gone[1]['xrp']) == 13, 'a hunted arm leaves the file; the rest keep waiting')
        t(len(passing([{'candidate': 'auto: ap_DOGE_RS3f2a_11061200'}, {'candidate': 'auto: ap_DOGE_CS__1', }, {'candidate': 'auto: ap_XRP_RS1_2', 'failed': True}])) == 1,
          'the arms passing are the scoreboard rows of the RS family that did not fail')
        t(arms_of('ARM: `B4L_WT_N1=640`.\nARM: B4L_WT_N1=640 coins=xrp')[0] == [({'B4L_WT_N1': '640'}, ASSETS)]
          and 'names none' in arms_of('ARM: B4L_TP_SCALE=L:1.2 coins=btc')[1][0], 'backticks and a final period are read; an unknown coin makes no arm; one env joins its coins')
        t0 = time.time()
        arms_of('ARM:' + ' ' * 100000 + 'x')
        t(time.time() - t0 < 2, 'plant: a 100,000-space line does not stall the parser')
        # STUDY-SUPPLY (11-07): a CARD WRITER answer's json block -> checked cards appended to the catalog once
        def mk(key, host='github.com', title=None, out='... the method as causal code: def values(df)'):   # STUDY-METHODS
            return {'key': key, 'lane': 'indicator', 'title': title or 'study %s: a test card' % key.upper(), 'source': 'https://%s/x' % host,
                    'start': 'https://%s/y' % host, 'hosts': [host], 'needs': 4, 'task': ' '.join(['word'] * 50), 'output': out, 'reader': 'row t_test'}
        six = [mk('card_one'), mk('card_two'), mk('card_three'), mk('card_four'), mk('quant_se', title='study QUANT SE: old'),
               mk('card_six', host='evil.example')]
        six[5]['start'] = 'https://other.example/z'
        cat = json.dumps({'base_hosts': ['arxiv.org'], 'cards': [{'key': 'quant_se', 'title': 'study QUANT SE: old'}]})
        # KEY-RENAME plant (11-11): a taken key with a NEW title is kept under the next free key; the same title stays a repeat
        _rt, rk, rb = add_cards(cat, [mk('quant_se'), mk('quant_se', title='study QUANT SE: old')])
        t(rk == ['quant_se_2'] and [k for k, _w in rb] == ['quant_se'], 'a taken key with a new title is kept as quant_se_2')
        # WRITER-PAGE (11-11, engine): the same key AND the same title is the SAME card - it reads 'repeat of <key>', not
        # 'key ... is in the catalog already', so the refusal count means what it says
        t(card_problem(mk('quant_se', title='study QUANT SE: old'), {'quant_se'}, {'study quant se: old'}, []) == 'repeat of quant_se',
          'WRITER-PAGE: a same-key same-title card says repeat of <key>')
        new_text, kept, bad = add_cards(cat, six)
        t(kept == ['card_one', 'card_two', 'card_three', 'card_four'] and [k for k, _w in bad] == ['quant_se', 'card_six']
          and len(json.loads(new_text)['cards']) == 5, 'a CARD WRITER answer of 6 cards with a repeat key and a START off its hosts appends exactly 4')
        t(add_cards(new_text, six)[1] == [], 'the same cards read against the new catalog append nothing (never twice)')
        t(writer_cards('ANSWER: here\nno block')[0] == [] and 'no ```json' in writer_cards('x')[1]
          and card_problem(mk('no_code', out='bring numbers'), set(), set(), []).startswith('its output asks for no method as causal code')
          and 'numerology' in card_problem(dict(mk('num_card'), task='Find its RSI period and return that value as B4L_WT_N1 ' * 4), set(), set(), []),
          'plant: an answer with no json block gives no card; a card that asks for no method code, or sets a knob from a source number, is refused')
        body = 'ANSWER: six cards\n```json\n%s\n```\nCLAIM: x' % json.dumps(six)
        wrote = []

        class GW:
            def write_commit(self, rel, body_of, subject):
                wrote.append((rel, body_of(cat)))
                return 'abcd1234'
        ans9 = {'SI800020': ('PASS', 'SI800020 [-] r1 PASS m: study CARD WRITER 2026-11-07: the next 6 study cards', body)}
        st9, _a9, l9 = step(False, ans9, {'seen': {}}, {}, set(), '11-07', GW(), lambda a: (0, ''), lambda cid, v: True, [], lambda: True,
                            lambda c: False, cards_raw=cat)
        t(st9['seen']['SI800020']['sort'] == 'cards' and len(wrote) == 1 and wrote[0][0] == CARDS_REL
          and len(json.loads(wrote[0][1])['cards']) == 5 and any(x.startswith('CARDS SI800020') and '4 kept' in x for x in l9),
          'a real pass sorts a CARD WRITER answer as cards and commits the catalog once with the 4 good cards')
        st10, _a10, l10 = step(False, ans9, st9, {}, set(), '11-07', GW(), lambda a: (0, ''), lambda cid, v: True, [], lambda: True,
                               lambda c: False, cards_raw=cat)
        t(len(wrote) == 1, 'a CARD WRITER answer harvested once is never read again')
        ans11 = {'SI800030': ('PASS', 'SI800030 [-] r2 PASS m: ANSWER: Six study cards send research agents to recent sources', body)}
        st11, _a11, _l11 = step(False, ans11, {'seen': {}}, {}, set(), '11-11', GW(), lambda a: (0, ''), lambda cid, v: True, [],
                                lambda: True, lambda c: False, cards_raw=cat, writers={'SI800030'})
        t(st11['seen']['SI800030']['sort'] == 'cards' and len(wrote) == 2,
          '11-11: a writer answer whose head is the model own ANSWER line is known by its card id and gives its cards')
        # SLIM-ONCE (11-11, engine's item 60): a card the hub keeps only as a slim row is read and reported ONCE, not every cycle
        slim_ans = {'SI800020': ('PASS', 'SI800020 [-] r1 PASS m: ANSWER: x', '')}
        st_s, _a_s, l_s = step(False, slim_ans, {'seen': {}}, {}, set(), '11-11', GW(), lambda a: (0, ''), lambda cid, v: True, [],
                               lambda: True, lambda c: False)
        st_s2, _a_s2, l_s2 = step(False, slim_ans, st_s, {}, set(), '11-11', GW(), lambda a: (0, ''), lambda cid, v: True, [],
                                  lambda: True, lambda c: False)
        t(any('SLIM SI800020' in x for x in l_s) and not any('SLIM' in x for x in l_s2)
          and 'SI800020' in (st_s.get('slim') or {}),
          'SLIM-ONCE: a slim answer is read and reported once, not every pass')
        # WRITER-YIELD (11-11, engine): one answer's kept/refused folds into the day's share; a new day starts it over
        ysp = os.path.join(d, 'yield.json')
        y1 = note_writer_yield(6, 2, day='2026-11-11', state_path=ysp)
        y2 = note_writer_yield(3, 3, day='2026-11-11', state_path=ysp)
        y3 = note_writer_yield(1, 0, day='2026-11-12', state_path=ysp)
        t((y1['kept'], y1['asked'], y1['share']) == (6, 8, 0.75) and y2['share'] == 0.643
          and (y3['kept'], y3['asked'], y3['share']) == (1, 1, 1.0),
          'WRITER-YIELD: 6 of 8 then 9 of 14 = 0.643 kept, and a new day starts at 1 of 1')
        # EXPLORE-UNBRAKE (engine 11-13, row t_261113194432ca4e1b): the record carries the arms queue it braked for, so a
        # later pass can tell a live brake from a stale one. Plant: a yield written with 7 arms waiting stamps arms=7; the
        # next answer at a drained queue stamps the NEW level, so yield_brake compares the queue as it is, never an old one.
        # research_feed.unhunted() reads research_arms_pending.json beside ITS state, so the temp dir is that module's own.
        import research_feed as RFX
        keep_feed_state = RFX.STATE
        try:
            fs = os.path.join(d, 'feedstate')
            os.makedirs(fs, exist_ok=True)
            RFX.STATE = os.path.join(fs, 'research_feed_state.json')
            open(os.path.join(fs, 'research_arms_pending.json'), 'w', encoding='utf-8').write(
                json.dumps({'xrp': {'a': {}, 'b': {}}, 'doge': {str(i): {} for i in range(5)}}))
            y4 = note_writer_yield(1, 1, day='2026-11-13', state_path=ysp)
            open(os.path.join(fs, 'research_arms_pending.json'), 'w', encoding='utf-8').write(json.dumps({'xrp': {'a': {}}}))
            y5 = note_writer_yield(0, 2, day='2026-11-13', state_path=ysp)
            t(y4['arms'] == 7 and y5['arms'] == 1,
              'EXPLORE-UNBRAKE: writer_yield records the arms queue it braked for (7, then 1 after the queue drained)')
        finally:
            RFX.STATE = keep_feed_state
        # BATCH-COMMIT (11-11, engine's item 64): two card answers in ONE pass make ONE catalog commit, not two
        six2 = [dict(c, key=str(c.get('key')) + '_b', title=str(c.get('title')) + ' B') for c in six]
        body2 = 'ANSWER: six more\n```json\n%s\n```\nCLAIM: x' % json.dumps(six2)
        wrote.clear()
        two = {'SI800040': ('PASS', 'SI800040 [-] r1 PASS m: ANSWER: CARD WRITER two', body),
               'SI800041': ('PASS', 'SI800041 [-] r2 PASS m: ANSWER: CARD WRITER two', body2)}
        st_b, _a_b, _l_b = step(False, two, {'seen': {}}, {}, set(), '11-11', GW(), lambda a: (0, ''), lambda cid, v: True, [],
                                lambda: True, lambda c: False, cards_raw=cat)
        t(len(wrote) == 1 and len(json.loads(wrote[0][1])['cards']) >= 9,
          'BATCH-COMMIT: two card answers in one pass make ONE catalog commit (was one each), %d card(s) in it'
          % (len(json.loads(wrote[0][1])['cards']) if wrote else 0))
    finally:
        STATE, ARMS_LOCAL, PENDING, BOX_PROBE = keep
        RF.STATE = keep_feed
    t(os.path.exists(os.path.join(d, 'feed_state.json')), "FEED-LEAK: the writer-yield plants wrote the selftest's own feed state")
    t(os.path.exists(os.path.join(d, 'pending.json')), "PENDING-LEAK: step's plants wrote the selftest's own pending file "
      '(it wrote the live one on every run)')
    print('RESEARCH_HARVEST SELFTEST: %d of %d' % (sum(ok), len(ok)))
    return 0 if all(ok) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
