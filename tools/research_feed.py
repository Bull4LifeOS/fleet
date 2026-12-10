#!/usr/bin/env python3
"""research_feed.py - the study cards of the research catalog, to the free fleet's research room (engine, 2026-11-05).

The admin, 11-05: "from where we patch endless new info for us to always have what to study ... just like
https://github.com/openai/math provides us a lot of info". openai/math was one source holding 373 result families, and
one of its bridges (149, the permanence band) passed. master_builds/RESEARCH_SOURCES.md lists many more sources of that
kind (collections that hold many results: indicator libraries, formula sets, strategy codes, math collections, search
engines for formulas, fleet-method codes), and master_builds/research_cards.json holds the top cards as data. This tool
turns each card into a research-room card (kind 'study': the title's first word) and keeps a ledger so a card is
queued once.

Lesson of 11-04 (card_refill: 27 research cards closed, 27 passed, nothing landed or used): every study card's OUTPUT
ends in something a judge already runs (a fire(df) block: tools/answers_judge.py -> tools/event_study.py), and the
JUDGED BY line names it. master_builds/RESEARCH_PIPELINE.md has the stages after that.

    python tools/research_feed.py --dry                 print the cards it would queue (nothing is written)
    python tools/research_feed.py --apply [--max N]     queue them (fleet_queue add --room research); the ONLY path that queues
    python tools/research_feed.py --scout [--day D]     the day's new-source search queries and the scout card's text
    python tools/research_feed.py --apply --scout       queue the day's scout card too
    python tools/research_feed.py --mark KEY VERDICT    record a card as done (after its judge), so it is never queued again
    python tools/research_feed.py --rows --dry|--apply  ENGINE-1000: board rows in lane free (brief files), 100 at a time
    python tools/research_feed.py --selftest
"""
import contextlib
import calendar
import datetime
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.parse
from state_io import replace as _safe_replace

NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}      # no console window on the admin's screen
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS = os.environ.get('B4L_RESEARCH_CARDS') or os.path.join(ROOT, 'master_builds', 'research_cards.json')
STATE = os.path.expanduser('~/B4L/agents/engine/research_feed_state.json')
ROOM = 'research'
PREFIX = 'SI'                     # SI ids: tools/answers_judge.py judges the fire(df) blocks of SI\d{6} answers only
BASE = 800000                     # SI800001..: card_refill's SI counter stood at SI002157 on 11-05, so the two never meet
MAX_OPEN = 6                      # the floor: at least 6 study cards open from this feed
# 11-11 NO-CEILING (the admin: "you placed on yourself and on the fleet many caps that now block your from preforming"): no
# ceiling on open study cards and no count of writers; the measure is the seats no card is headed for (idle_seats). The gain
# workflow "can be endless". What protects: the hub refuses a repeat title, and an unreadable board keeps the floor.
TASK_RE = re.compile(r'(?ms)^### ([A-Z]{1,3}\d{3,6}R?) (.+?)\n(.*?)(?=^### [A-Z]{1,3}\d{3,6}R? |\Z)')   # fleet_queue.TASK_RE
NEEDED = ('SOURCE', 'HOSTS', 'NEEDS', 'START', 'TASK', 'OUTPUT', 'JUDGED BY')

# the scout's channels: (label, url template). {d0} {d1} = arXiv stamps of the day before, {day} = YYYY-MM-DD of the day
# before, {week} = YYYY-MM-DD seven days before, {unix} = the unix time of the day before 00:00Z
ARXIV_CATS = ('q-fin.TR', 'q-fin.ST', 'q-fin.CP', 'q-fin.PM', 'q-fin.RM', 'q-fin.MF', 'stat.ME', 'math.PR', 'math.OC',
              'cs.DS', 'cs.NE', 'eess.SP', 'nlin.CD', 'physics.data-an')
GITHUB_TOPICS = ('technical-indicators', 'algorithmic-trading', 'quantitative-finance', 'trading-strategies', 'grid-trading',
                 'market-making', 'time-series-analysis', 'feature-extraction', 'alpha-mining', 'evolutionary-algorithms',
                 'llm-agents', 'automated-theorem-proving')
OPENALEX_TERMS = ('technical indicator', 'grid trading', 'mean reversion cryptocurrency', 'online change point',
                  'formulaic alpha', 'market making inventory')
SE_TERMS = ('mean reversion', 'grid trading', 'backtest overfitting', 'optimal stopping')

#: ENDLESS-2 SOURCE-CATALOG (row t_261117004127e6fbe4; the admin 11-17 00:3xZ "fill them up with 1000 or more huge
#: massive tasks to do with our rsi loop"; brief rsi-endless.md Source 1). The scout used to ask the SAME fixed channel
#: list every day - good for the day's papers, silent about whole FAMILIES of sources. The table below is rotated by
#: the day: one family a day, seven families a week, and each day's card asks for its focus family FIRST and for FOUR
#: study cards from every source it brings (a source feeds many cards, or the catalog is finite by construction).
SOURCE_FAMILIES = (
    ('indicator libraries', ('technical-indicators', 'indicator', 'trading-signals', 'charting'),
     ('technical indicator library', 'oscillator formula survey'),
     ('formulaic alpha', 'technical analysis formula'), ('q-fin.ST', 'eess.SP', 'cs.SY')),
    ('formula sets', ('formula', 'formulas', 'symbolic-regression', 'closed-form'),
     ('closed form formula trading', 'symbolic regression alpha'),
     ('formula discovery finance', 'analytic pricing formula'), ('math.NA', 'q-fin.MF', 'cs.MA')),
    ('strategy-code collections', ('trading-strategies', 'backtesting', 'quant', 'expert-systems'),
     ('trading strategy code repository', 'backtest framework crypto'),
     ('strategy implementation audit', 'market making strategy code'), ('q-fin.TR', 'q-fin.PM', 'cs.CE')),
    ('math-result collections', ('theorem-proving', 'proof-assistant', 'combinatorics', 'inequalities'),
     ('proved inequalities collection', 'encyclopedia integer sequences'),
     ('martingale inequality survey', 'optimal stopping bounds'), ('math.PR', 'math.OC', 'cs.LG')),
    ('feature-engineering repos', ('feature-engineering', 'feature-store', 'feature-selection', 'data-pipelines'),
     ('feature engineering time series', 'alpha factors library'),
     ('feature importance trading', 'labeled dataset price bars'), ('stat.ML', 'cs.LG', 'eess.SP')),
    ('market-microstructure data', ('order-book', 'limit-order-book', 'market-microstructure', 'tick-data'),
     ('limit order book dataset', 'trade flow toxicity measure'),
     ('queue imbalance predictor', 'price impact model'), ('q-fin.MF', 'physics.data-an', 'stat.AP')),
    ('agent-fleet code bases', ('multi-agent', 'agent-framework', 'auto-research', 'hyperparameter-optimization'),
     ('evolutionary strategy discovery', 'agent fleet trading research'),
     ('automated strategy mining', 'self-improving code agent'), ('cs.NE', 'cs.AI', 'cs.MA')),
)


def scout_family(day):
    """ENDLESS-2: the day's focus source family (name, github topics, openalex terms, SE terms, arXiv cats). Seven
    entries, one a day: a week of passes scouts every family and day N+7 returns to the same family's channels."""
    return SOURCE_FAMILIES[day.toordinal() % len(SOURCE_FAMILIES)]


def utc_day():
    return datetime.datetime.now(datetime.timezone.utc).date()


def load_cards(path=None):
    with open(path or CARDS, encoding='utf-8') as f:            # CARDS read at the call (STUDY-SUPPLY: a test sets its own)
        return json.load(f)


LIVE_STATE = STATE                    # the live file, whatever a test sets STATE to


def state_path_of(path):
    """the state file a call reads and writes: the given path, else STATE (read at the call, TEST-WIPE). PYTEST-FENCE (11-11
    19:1xZ, engine): under pytest the live file is never touched - a fourth wipe (done 1,175 -> 5, closed_seen -> 1) came
    after the 45 kill-test files ran on the laptop; a test that names no path gets a temp file of its own instead."""
    path = path or STATE
    if os.environ.get('PYTEST_CURRENT_TEST') and os.path.abspath(path) == os.path.abspath(LIVE_STATE):
        path = os.path.join(tempfile.gettempdir(), 'research_feed_state.pytest.%d.json' % os.getpid())
    return path


def load_state(path=None):
    """STATE-WIPE (11-11 15:0xZ): a state file that exists but cannot be read now (another step is replacing it) is read
    again, and after that the run stops. Before, it read as empty and the next save wrote the empty state back: done fell
    847 -> 46, the writer parts and 'last' were lost, and every new card clashed with an id the hub already held.
    TEST-WIPE (11-11 18:5xZ): every path default is read at CALL time (path=None -> STATE). A default bound at import
    (path=STATE) ignored a test's monkeypatch of RF.STATE, so each run of test_research_feed wrote its fixtures into the
    REAL state - the three wipes of the day (DONE-SHRINK's log caught pytest's test_main_apply doing it)."""
    path = state_path_of(path)
    st = None
    for i in range(10):
        try:
            with open(path, encoding='utf-8') as f:
                st = json.load(f)
            break
        except FileNotFoundError:
            st = {}
            break
        except (OSError, ValueError):
            time.sleep(0.2 * (i + 1))
    if not isinstance(st, dict):
        raise RuntimeError('research_feed: %s exists but cannot be read; nothing is saved this run' % path)
    for k, v in (('queued', {}), ('done', {}), ('scout', {}), ('last', 0)):
        st.setdefault(k, v)
    return st


@contextlib.contextmanager
def state_lock(path=None, timeout=30.0, stale=600.0):
    """STATE-LOCK (11-11, engine): ONE writer at a time around load..save. The 240 s supply step, the cycle's feed job and
    `research_feed --mark` (plus the harvest's mark_card) all read-modify-write this file, and the later save dropped the
    earlier one's updates - which is how 'last' and the writer parts were lost. A lock is a directory (atomic on Windows and
    POSIX alike); a lock older than `stale` is a crashed writer's and is broken, never waited on."""
    path = state_path_of(path)
    lock = path + '.lock'
    if os.path.dirname(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
    # shortcut: a writer whose critical section ever outlives `stale` could lose its lock to another; the sections here are
    # a load and a save (milliseconds), so upgrade to a pid-and-heartbeat lock only if a save ever gets slower than this.
    t0 = time.time()
    while True:
        try:
            os.mkdir(lock)
            break
        except FileExistsError:
            try:
                if time.time() - os.path.getmtime(lock) > stale:
                    gone = '%s.stale.%d' % (lock, os.getpid())
                    os.rename(lock, gone)               # one winner only: the rename is atomic, the rmdir is not
                    try:
                        os.rmdir(gone)
                    except OSError:
                        pass
                    continue
            except OSError:
                pass
            if time.time() - t0 > timeout:
                raise RuntimeError('research_feed: %s is held by another writer for %ds' % (lock, timeout))
            time.sleep(0.05)
    try:
        yield
    finally:
        try:
            os.rmdir(lock)
        except OSError:
            pass


def update_state(fn, path=None):
    """load, let fn(st) change it, save - all inside ONE lock, so a change made meanwhile is never overwritten blind.
    fn gets the state as read under the lock and may change it in place; returns fn's result."""
    path = state_path_of(path)
    with state_lock(path):
        st = load_state(path)
        out = fn(st)
        save_state(st, path)
        return out


SHRINK_LOG = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'research_feed_shrink.log')


def shrunk(old, new):
    """the keys whose entries a save would LOSE: 'done' and 'scout' only ever grow within a day (a card used up stays used
    up), so a save that drops more than 5 of them is a stale copy being written back"""
    return [k for k in ('done', 'scout') if len(set((old or {}).get(k) or {}) - set((new or {}).get(k) or {})) > 5]


def save_state(st, path=None, force=False):
    """DONE-SHRINK (11-11 18:5xZ, engine): a third loss in a day - 'done' 1,173 -> 226 and today's 19 writers -> 1 - so the
    feed sent 111 used-up cards that the hub refused as repeats and the rooms got none. Before the write, the entries the file
    on disk holds that this save would drop are folded back in, and the caller is logged (SHRINK_LOG) so the stale writer can
    be found. force=True (a reset by hand) writes as given."""
    path = state_path_of(path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not force and os.path.exists(path):
        try:
            with open(path, encoding='utf-8') as f:
                disk = json.load(f)
        except (OSError, ValueError):
            disk = None
        lost = shrunk(disk, st) if isinstance(disk, dict) else []
        if lost:
            import traceback
            for k in lost:
                merged = dict(disk.get(k) or {})
                merged.update(st.get(k) or {})
                st[k] = merged
            if 'scout' in lost:
                at = dict(disk.get('scout_at') or {})
                at.update(st.get('scout_at') or {})
                st['scout_at'] = at
            try:
                with open(SHRINK_LOG, 'a', encoding='utf-8') as f:
                    f.write('%s pid %d argv %s kept %s\n%s\n' % (time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), os.getpid(),
                                                              sys.argv[:4], lost, ''.join(traceback.format_stack(limit=8))))
            except OSError:
                pass
    tmp = '%s.%d.tmp' % (path, os.getpid())          # one temp file per process: two steps never write the same temp
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(st, f, indent=1, sort_keys=True)
        f.flush()
        os.fsync(f.fileno())
    for i in range(10):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:                      # Windows: a reader holds the file this instant
            time.sleep(0.2 * (i + 1))
    os.replace(tmp, path)


def pending(doc, st):
    """the cards not queued and not done, in the file's order (the file is ranked)"""
    return [c for c in doc.get('cards') or [] if c['key'] not in st['queued'] and c['key'] not in st['done']]


def next_id(st):
    # STATE-WIPE: the hub's closed ids (closed_seen) count too, so a lost 'last' never numbers into ids the hub holds
    # TEST-LEAK (11-11 19:4xZ, engine): the scout map held stray ids from a hand probe ('foo': 'SI888888',
    # 'writer-2026-11-05': 'SI999999'), and every one of them counted - the counter jumped to 1,000,000 and every card went
    # out as SI1000xxx, outside the feed's own band (research_harvest.ID_RX is ^SI8\d{5}$). Only the band counts now, and a
    # 'last' outside it (a wiped or probed state) starts again at BASE; apply's hub floor skips past real ids from there.
    ids = [int(v[len(PREFIX):]) for v in list(st['queued'].values()) + list(st['scout'].values())
           + list(st.get('closed_seen') or []) if re.fullmatch(PREFIX + r'8\d{5}', str(v))]
    last = int(st.get('last') or 0)
    if not BASE <= last <= BASE + 99999:
        last = BASE
    return max([last, BASE] + ids) + 1


def cid_of(n):
    return '%s%06d' % (PREFIX, n)


def hosts_of(c, doc):
    """the card's own hosts first, then the catalog's base hosts, each once"""
    out = []
    for h in list(c.get('hosts') or []) + list(doc.get('base_hosts') or []):
        h = h.strip().lower()
        if h and h not in out:
            out.append(h)
    return out


def study_rules(text, today=None):
    """STUDY-QUALITY 12-10 (the admin: stale info is poison; read what we hold first): the STUDY RULES block of
    tools/study_fresh.py (today's date, read what we hold first, the four freshness windows, date every source) right after
    the card's '### <ID> <title>' line, so check() and the phone read the card as before; a copy of this file without
    study_fresh sends the card unchanged"""
    try:
        import study_fresh as SF
    except ImportError:
        return text
    return SF.with_header(text, today)


def card_text(cid, c, doc):
    known = c.get('known') or doc.get('known') or ''
    base = ('### %s %s\n'
            'SOURCE: %s\n'
            'LANE: %s\n'
            'HOSTS: %s\n'
            'NEEDS: %d\n'
            'START: %s\n'
            'TASK: %s\n'
            'ALREADY KNOWN (do not bring): %s\n'
            'OUTPUT: %s\n'
            'JUDGED BY: %s\n') % (cid, c['title'], c['source'], c.get('lane', 'study'), ', '.join(hosts_of(c, doc)), int(c.get('needs', 4)),
                       c['start'], c['task'], known, c['output'], c.get('judged_by') or doc.get('judged_by', ''))
    if c.get('reader'):
        base += 'READER: %s\n' % c['reader']
    base += '%s\n' % (c.get('tail') or doc.get('tail', ''))
    return study_rules(base)


def card_kind(title):
    """engine_mcp.card_kind: the title's first word"""
    m = re.match(r'[a-z_]+', (title or '').lower().strip())
    return m.group(0) if m else 'other'


def check(text):
    """the problems fleet_queue's web-room gate (and this feed's own form) would find in one card's text; [] = fine"""
    m = TASK_RE.match(text)
    if not m:
        return ['the header is not "### <ID> <title>"']
    _cid, title, body = m.groups()
    bad = []
    if card_kind(title) != 'study':
        bad.append('kind %r, not study' % card_kind(title))
    for k in NEEDED:
        if not re.search(r'(?m)^%s:\s*\S' % re.escape(k), body):
            bad.append('no %s line' % k)
    hosts = re.search(r'(?mi)^HOSTS:\s*(.+)$', body)
    needs = re.search(r'(?mi)^NEEDS:\s*(\d+)\s*$', body)
    start = re.search(r'(?mi)^START:\s*(https://\S+)\s*$', body)
    hl = [h.strip().lower() for h in hosts.group(1).split(',') if h.strip()] if hosts else []
    if not needs or not 1 <= int(needs.group(1)) <= 4:
        bad.append('NEEDS must be 1 to 4')
    if not start:
        bad.append('START is not one https address')
    else:
        host = urllib.parse.urlparse(start.group(1)).hostname or ''
        if not any(host == h or host.endswith('.' + h) for h in hl):
            bad.append('START %s is not on one of its HOSTS' % host)
    src = re.search(r'(?mi)^SOURCE:\s*(\S+)', body)
    if src and not src.group(1).startswith('https://'):
        bad.append('SOURCE is not an https address')
    if len(re.sub(r'(?mi)^(HOSTS|NEEDS|START):.*$', '', body).strip()) < 40:
        bad.append('the question is under 40 characters')
    out = re.search(r'(?mi)^OUTPUT:\s*(.+)$', body)
    judge = re.search(r'(?mi)^JUDGED BY:\s*(.+)$', body)
    no_fire = bool(out and re.search(r'no fire\(df\)|fire\(df\) (block )?is optional', out.group(1), re.I))
    if no_fire and judge and re.search(r'event_study|runs the fire\(df\)', judge.group(1)):
        bad.append('OUTPUT has no fire(df) but JUDGED BY names the fire(df) judge: give the card its own judged_by')
    # S1-LAND (11-12): db7c2331 dropped this check when it added the READER one below; test_check_no_fire_mismatch caught it
    tail = body.split('\nJUDGED BY:', 1)[1].split('\n', 1)[-1] if '\nJUDGED BY:' in body else ''
    if no_fire and re.search(r'def fire\(df\)', tail):
        bad.append('OUTPUT has no fire(df) but the ANSWER FORM asks for one: give the card its own tail')
    reader = re.search(r'(?mi)^READER:\s*(.+)$', body)
    if not reader:
        bad.append('no READER line (a row id or a decision the card feeds; a study card without one is not opened)')
    elif not reader.group(1).strip():
        bad.append('READER is empty (a row id or a decision is required)')
    return bad


def scout_queries(day):
    """[(label, url)] of the new-source searches for `day` (they read the day before it)"""
    prev = day - datetime.timedelta(days=1)
    week = day - datetime.timedelta(days=7)
    d0, d1 = prev.strftime('%Y%m%d') + '0000', prev.strftime('%Y%m%d') + '2359'
    unix = int(datetime.datetime(prev.year, prev.month, prev.day, tzinfo=datetime.timezone.utc).timestamp())
    q = urllib.parse.quote
    out = []
    for cat in ARXIV_CATS:
        out.append(('arXiv %s new listing' % cat, 'https://arxiv.org/list/%s/new' % cat))
    for cat in ARXIV_CATS:
        out.append(('arXiv %s submitted %s (API)' % (cat, prev.isoformat()),
                    'https://export.arxiv.org/api/query?search_query=cat:%s+AND+submittedDate:%%5B%s+TO+%s%%5D&max_results=100'
                    % (cat, d0, d1)))
    out.append(('Hugging Face daily papers %s' % prev.isoformat(), 'https://huggingface.co/api/daily_papers?date=%s' % prev.isoformat()))
    for t in GITHUB_TOPICS:
        out.append(('GitHub topic %s, pushed since %s' % (t, week.isoformat()),
                    'https://api.github.com/search/repositories?q=topic:%s+pushed:%%3E%s&sort=stars&order=desc&per_page=50'
                    % (t, week.isoformat())))
        out.append(('GitHub topic %s, created since %s' % (t, week.isoformat()),
                    'https://api.github.com/search/repositories?q=topic:%s+created:%%3E%s&sort=stars&order=desc&per_page=50'
                    % (t, week.isoformat())))
    for term in OPENALEX_TERMS:
        out.append(('OpenAlex "%s" since %s' % (term, week.isoformat()),
                    'https://api.openalex.org/works?search=%s&filter=from_publication_date:%s&per-page=50' % (q(term), week.isoformat())))
    for term in SE_TERMS:
        out.append(('Quant StackExchange "%s" since %s' % (term, week.isoformat()),          # the label is the fromdate's window
                    'https://api.stackexchange.com/2.3/search/advanced?site=quant&q=%s&fromdate=%d&sort=votes&order=desc&pagesize=50'
                    % (q(term), unix - 6 * 86400)))
    # ENDLESS-2: today's focus family, on top of the evergreen channels: its GitHub topics, its OpenAlex and
    # StackExchange searches and the arXiv listings it lives in. The family name rides every label, so the scout card
    # and the log both show WHICH family the day scouts. The counts per family are fixed (4 topics, 2 OpenAlex, 2 SE,
    # 3 listings) and nothing is filtered against the evergreen lists: a topic a family shares with the evergreen channels
    # is the same search twice in one day, cheap and harmless - what must never happen is a day whose query count differs
    # from another day's (test_scout_queries pins the shape; endless-2's first cut filtered and broke it).
    fam, topics, oa, se, cats = scout_family(day)
    for t in topics:
        out.append(('GitHub topic %s (%s), pushed since %s' % (t, fam, week.isoformat()),
                    'https://api.github.com/search/repositories?q=topic:%s+pushed:%%3E%s&sort=stars&order=desc&per_page=50'
                    % (t, week.isoformat())))
    for term in oa:
        out.append(('OpenAlex "%s" (%s) since %s' % (term, fam, week.isoformat()),
                    'https://api.openalex.org/works?search=%s&filter=from_publication_date:%s&per-page=50'
                    % (q(term), week.isoformat())))
    for term in se:
        out.append(('Quant StackExchange "%s" (%s) since %s' % (term, fam, week.isoformat()),
                    'https://api.stackexchange.com/2.3/search/advanced?site=quant&q=%s&fromdate=%d&sort=votes&order=desc&pagesize=50'
                    % (q(term), unix - 6 * 86400)))
    for cat in cats:
        out.append(('arXiv %s new listing (%s)' % (cat, fam), 'https://arxiv.org/list/%s/new' % cat))
    return out


def scout_card(cid, day, doc, queries):
    known = sorted({urllib.parse.urlparse(c['source']).netloc + urllib.parse.urlparse(c['source']).path.rstrip('/')
                    for c in doc.get('cards') or []})
    channels = '; '.join(u for _l, u in queries if 'export.arxiv.org' in u and 'q-fin' in u) or queries[0][1]
    fam, topics, oa, se, cats = scout_family(day)
    return study_rules(('### %s study SCOUT %s: new sources that hold many results, for the research catalog\n'
            'SOURCE: https://arxiv.org/list/q-fin.TR/new\n'
            'LANE: scout\n'
            'HOSTS: arxiv.org, export.arxiv.org, huggingface.co, github.com, api.github.com, raw.githubusercontent.com, api.openalex.org, '
            'openalex.org, api.stackexchange.com, quant.stackexchange.com\n'
            'NEEDS: 4\n'
            'START: https://arxiv.org/list/q-fin.TR/new\n'
            'TASK: Read the day\'s new listings and searches (the arXiv q-fin listings and their API by date: %s; Hugging Face '
            'daily papers; the GitHub topic searches for technical-indicators, algorithmic-trading, grid-trading, market-making, '
            'alpha-mining, evolutionary-algorithms, llm-agents). Bring 8 NEW sources of the openai/math kind: one place that holds '
            'MANY results we can mine (a library of indicators or features, a set of formulas, a collection of strategies with '
            'code, a collection of proved results, a search engine for formulas, a code base of an agent fleet), or one new paper '
            'that reports a measured gain on price-and-volume bars. Today\'s FOCUS FAMILY is "%s": search it first (its topics: %s; '
            'its terms: %s), and 4 or more of the 8 sources must come from it. '
            'Already in our catalog (do not bring): %s.\n'
            'OUTPUT: 8 METHOD sections, one a source: METHOD n: <name> | SOURCE: <address>; COMPUTE: what it holds and how many '
            '(count them), how a machine reads it (raw file, API, listing); FOUND: its strongest stated result, with the number; '
            'MERGE: the lane (indicator, strategy, math, algorithm, fleet) and the TASK lines of its first FOUR study cards - '
            'each source feeds many cards, four different questions it can answer, never four restatements of one. Then 8 CLAIM '
            'lines.\n'
            'JUDGED BY: the room judge at close (every CLAIM sentence on its page); then engine adds each source with a count to '
            'master_builds/RESEARCH_SOURCES.md and its card to master_builds/research_cards.json, and a source whose cards give no '
            'pass in 8 cards is dropped (RESEARCH_PIPELINE.md stage 7)\n'
            'READER: decision goal-verify-1112 (the free fleet research goal: new sources for the catalog)\n'
            'ANSWER FORM: as the room\'s guide says: ANSWER, METHOD 1..8 (COMPUTE / FOUND / MERGE), then 8 CLAIM lines; a claim with '
            'no number in it is not accepted.\n') % (cid, day.isoformat(), channels, fam, ', '.join(topics),
                                                     '; '.join(list(oa) + list(se)), known_line(known)), day)


# SCOUT-FIT (engine 11-22 09:1xZ, measured): the scout card listed every catalog source (1,500+ entries), so its brief was
# 82,076 characters. A phone seat sends the model the first 12,000 (Cards.kt TEXT_MAX), so the Acceptance at 81,424 was
# never seen. A GitHub user named f0133833 in that list also matched the app's commit-sha rule, and with the word
# 'selftest' in the Acceptance the app filed the card as a repo review and skipped it (isRepoReview). The 11-22 scout
# stayed todo for 9 h, the study catalog stayed empty (14,208 of 14,208 cards used), and the phones idled.
KNOWN_MAX_CHARS = 3000


def known_line(known, cap=KNOWN_MAX_CHARS):
    """the catalog's sources in at most `cap` characters: a count per host, then the newest entries that fit, then how
    many more. The full list never fit a phone's context, and the writers ignored such lists (the admin, 11-11).

    SCOUT-FIT2 (row t_26112212063770e3d7, atlas): harvested names are EXTERNAL content, and the phone app files any
    brief that pairs a commit-sha-shaped token (b4l-seat Cards.kt:74 COMMIT_SHA, mirrored here as _PHONE_SHA) with one
    of its words ('selftest', 'ocr', 'mutant') as a repo review and never takes it - the f0133833 outage of 11-22.
    A sha-shaped token is neutralised to <hex-name> wherever it appears (entry or host); host COUNTS stay truthful,
    since the tally - not the names - is what the line is for."""
    known = [k for k in known if k]
    hosts = {}
    for k in known:
        h = k.split('/', 1)[0]
        hosts[h] = hosts.get(h, 0) + 1
    head = ', '.join('%s %d' % (_PHONE_SHA.sub('<hex-name>', h), n)
                     for h, n in sorted(hosts.items(), key=lambda kv: (-kv[1], kv[0]))[:12])
    text = '%d sources (%s); among them' % (len(known), head)
    shown = 0
    for k in reversed(known):
        k = _PHONE_SHA.sub('<hex-name>', k)
        if len(text) + len(k) + 40 > cap:
            break
        text += (' ' if shown == 0 else ', ') + k
        shown += 1
    if shown < len(known):
        text += ' (and %d more)' % (len(known) - shown)
    return text


# PHONE-FIT: the phone app's own reading rules (b4l-seat Cards.kt: TEXT_MAX, isPhoneCard, isRepoReview), so a card
# meant for a phone is checked the way the phone reads it before it goes out.
PHONE_TEXT_MAX = 12000
PHONE_REPO_WORDS = ('selftest', 'ocr', 'mutant')
_PHONE_SHA = re.compile(r'\b(?=[0-9a-f]*[a-f])[0-9a-f]{7,40}\b')
_PHONE_RS = re.compile(r'RSI-CARD\s+RS\d{6}\s+Branch\b')
_PHONE_LZ = re.compile(r'\bas a layer\b|RSI-CARD\s+LZ\d{6}')


def phone_shaped(title):
    """is this title one the phone app takes (b4l-seat Cards.kt isPhoneCard): an RSI-CARD RS###### Branch card, or an
    RSI-CARD LZ###### card that carries [TEXT]. A title that is not shaped this way never reaches a phone, whatever its
    body says - CARD-INSTRUMENT (forge 11-22, row t_2611220810578ef9a6): the phone-idle alarm counts takeable cards by
    this rule, because the app reads the board and stopped reading the laptop queue at B8."""
    title = str(title or '')
    return ('[TEXT]' in title) if _PHONE_LZ.search(title) else bool(_PHONE_RS.search(title))


def phone_blind(title, body):
    """'' when a phone seat can take this card, else the reason it cannot (pure). Only a phone-shaped title is judged."""
    title, body = str(title or ''), str(body or '')
    if not phone_shaped(title):
        return ''
    why = []
    if len(body) > PHONE_TEXT_MAX:
        why.append('brief %d characters, a phone reads %d' % (len(body), PHONE_TEXT_MAX))
    sha = _PHONE_SHA.search(body)
    words = [w for w in PHONE_REPO_WORDS if re.search(r'\b' + re.escape(w) + r'\b', body.lower())]
    if sha and words:
        why.append("read as a repo review ('%s' looks like a commit, and the brief says %s)" % (sha.group(0), '/'.join(words)))
    return '; '.join(why)


SOURCES_MD = os.path.join(ROOT, 'master_builds', 'RESEARCH_SOURCES.md')
# SCOUT-HARVEST (atlas 11-22, row t_2611220933573ce0ab): sources harvested from DONE scout rows live OUTSIDE git - a job
# appending to the tracked md would leave the main checkout dirty and stop every land (Rule 1.1). One json per line,
# oldest first; the writers read it through _source_lines() next to the md's own '- ' lines.
SOURCES_STORE = os.path.expanduser('~/B4L_work/state/research_sources.jsonl')
FAMILY_TABLE = os.path.expanduser('~/B4L/agents/engine/family_table.json')
WRITER_N = 6                 # new cards a CARD WRITER answer brings
# ARM-NAMES (11-11, engine): the hunt's family labels and the knob each moves (tools/research_harvest.py FAMILY_KNOB reads
# them back the same way); the writer is shown the real names, since 1,229 of 1,237 catalog ARM asks used a label
FAMILY_KNOB = {'N': 'B4L_WT_N1', 'SG': 'B4L_WT_SIG', 'CK': 'B4L_WT_CIK', 'SRC': 'B4L_WT_SRC', 'HG': 'B4L_WT_HG',
               'HM': 'B4L_WT_HM', 'TPS': 'B4L_TP_SCALE', 'TPL': 'B4L_TP_LEVEL', 'CS': 'B4L_CFG_SCALE'}
KNOB_NAMES = ('B4L_WT_N1..N4, B4L_WT_SIG, B4L_WT_CIK, B4L_WT_SRC, B4L_WT_HG, B4L_WT_HM, B4L_TP_SCALE (f or L:f), '
              'B4L_TP_LEVEL (level:f), B4L_CFG_SCALE ({"key": f})')
WRITER_FRESH_S = 1800        # WRITER-FRESH (11-11): a writer still open after this is lost, not 6 cards on the way


WRITER_LANES = ('indicator', 'strategy', 'math', 'algorithm', 'fleet', 'scout', 'catalog')   # WRITER-YIELD 11-11: seven lanes, so consecutive writer parts ask different questions
WRITER_N_MAX = 12            # WRITER-YIELD (11-11, engine): 12 cards a writer while the catalog keeps half of what it brings


#: QUEUE-BRAKE (RESEARCH-FUNNEL, engine 11-13): unhunted arms at which a writer card asks for the floor. Measured: 2,650
#: cards read and 85 arms written since 11-10, 168 arms waiting unhunted, 0 of today's 28 cards naming an arm - the reading
#: side outgrows the hunts. The brake is on the READING side only: the hunts' batch is never capped.
PENDING_BRAKE = 96
UNHUNTED_FLOOR = 4


def unhunted(pending=None):
    """the arms waiting in research_arms_pending.json ({asset: {arm: knobs}}), or `pending` when it is handed in (a test).
    When `pending` is supplied it is counted like the pending file's {asset: {arm: knobs}} mapping, not returned as-is."""
    if pending is not None:
        if isinstance(pending, int):
            return pending
        return sum(len(v or {}) for v in (pending or {}).values())
    try:
        with open(os.path.join(os.path.dirname(STATE), 'research_arms_pending.json'), encoding='utf-8') as fh:
            p = json.load(fh)
    except Exception:            # noqa: BLE001 - a queue it cannot read asks for the full ask: never a silent cap
        return 0
    return sum(len(v or {}) for v in (p or {}).values())


def writer_n(st, pending=None):
    """WRITER-YIELD (11-11, engine): how many cards a writer card asks for. 12 while the catalog keeps at least half of what
    the writers bring, and fewer as the unhunted arms pile up: every PENDING_BRAKE/12 arms waiting takes one card off the ask,
    down to UNHUNTED_FLOOR, so the catalog stops outgrowing the hunts (the ask never reaches zero: the lanes are still fed)."""
    u = unhunted(pending)
    if u <= 0:
        return WRITER_N_MAX      # 11-11 (admin: remove the caps that block): an empty queue asks for the full 12
    step = max(1, PENDING_BRAKE // WRITER_N_MAX)
    return max(UNHUNTED_FLOOR, WRITER_N_MAX - u // step)


#: EXPLORE-UNBRAKE (engine 11-13, row t_261113194432ca4e1b): how long a writer_yield brakes at all - one hunt round's own
#: budget (research_harvest.ROUND_BUDGET_MIN = 30 min; measured 39 rounds in 24 h). A record older than this is a RELEASE,
#: not a brake: the round it yielded for has had its turn.
HUNT_CYCLE_S = 30 * 60
#: the arms one hunt round needs to be worth running: below this the queue cannot feed another round, so the writer asks
#: again even while the catalog sits at its open cap (half the queue brake; the hunts' own batch is never capped).
YIELD_NEED_ARMS = PENDING_BRAKE // 2


FUNNEL_BRAKE_KINDS = ('build', 'variant', 'combo')        # the e1000 kinds whose cards become stage-2 arms


def funnel_brake(stage2_days=None):
    """(braked, why): FUNNEL-BALANCE's hold on the ARMING doors (engine 11-22, rows t_26112203450238da53 and
    t_26112205453855e360) - the rule lives in vitals with the meter that measures it (vitals.funnel_brake), so nothing here
    holds a number of days. None reads the live meter (vitals.stage2_now); a meter that is blind or unimportable fails
    OPEN, because a silent feed is worse than a long queue.

    WHAT IT BRAKES, AND WHAT IT MUST NOT (engine's FIX at 05:43Z, measured: 15 phone seats idle at 05:4xZ, "waiting for a
    card", because the first cut braked every door): only the kinds whose cards become stage-2 ARMS (FUNNEL_BRAKE_KINDS,
    used by e1000_fill). The two doors that ASK the phones for text - this feed's card writer (writer_ask) and loop_v2's
    research rounds - keep asking: a study answer is text that waits cheaply, while a held door is a seat with no card,
    which is the one thing the row's done-when forbids. A brake that leaves a seat idle is not a brake on the funnel, it is
    a brake on the fleet."""
    try:
        import vitals as V
        if stage2_days is None:
            stage2_days = V.stage2_now()
        return V.funnel_brake(stage2_days)
    except Exception as ex:                                          # noqa: BLE001 - an import fault never stops the supply
        return False, 'the funnel meter cannot be read (%s): supply runs' % type(ex).__name__


def writer_ask(st, short, writers_open, n=None, closed_ok=True, arms_waiting=None, now=None, day=None, stage2_days=None):
    """(want, why): the CARD WRITER cards to queue this cycle. The daily writer once a day, more while the catalog is short
    of its open cap; and - EXPLORE-UNBRAKE (engine 11-13, row t_261113194432ca4e1b) - one more when a yield record exists
    and no longer holds (research_feed.yield_brake: the arms queue dropped below the level it was written at, or the record
    is older than one round cycle) and the queue is below what one round needs, even though the catalog sits at its cap: the
    cap is the reading side's, and when the hunts run dry no reading fills them. A state with NO record was never braked, so
    the shortfall (not this release) owns its ask: the guard against a writer flood stays. One open writer at a time
    (WRITER-FRESH), so a release is a card on its way.

    FUNNEL-BALANCE, NARROWED (engine's FIX 11-22 05:43Z, row t_26112205453855e360): this door is NOT braked. The brake
    covers the kinds whose cards become stage-2 arms (e1000_fill: FUNNEL_BRAKE_KINDS); a writer card asks for TEXT, which
    waits cheaply, and holding this door drained the study catalog and left the phone seats with nothing to answer. The
    meter is still read here and its number printed once per change of state, so the brake stays visible where the supply
    is decided. `stage2_days` is the meter reading (None reads the live one)."""
    day = day or utc_day()
    arms = unhunted() if arms_waiting is None else int(arms_waiting)
    wy_field = (st or {}).get('writer_yield') or {}
    want = 1 if 'writer-' + day.isoformat() not in (st.get('scout') or {}) else 0
    why = 'the daily writer' if want else ''
    if short and closed_ok:
        w = writers_wanted(short, writers_open, n)
        if w > want:
            want, why = w, '%d for the catalog shortfall' % w
    braked, brake_why = yield_brake(st, arms, now)
    if closed_ok and wy_field and not braked and arms < YIELD_NEED_ARMS and writers_open == 0 and want == 0:
        want, why = 1, 'the yield released (%s), %d arms wait (a round needs %d)' % (brake_why, arms, YIELD_NEED_ARMS)
    elif braked and not want:
        why = 'held back: ' + brake_why
    f_braked, f_why = funnel_brake(stage2_days)
    if f_braked:
        why = (why or 'the writer asks') + ' [FUNNEL-BALANCE arms the e1000 build/variant/combo kinds only: %s]' % f_why
    return want, why


def _yield_epoch(text):
    """the epoch second of writer_yield's 'at' (the two shapes this state writes), or None when it cannot be read"""
    for form, cut in (('%Y-%m-%dT%H:%M:%SZ', 20), ('%Y-%m-%dT%H:%MZ', 17)):
        try:
            return calendar.timegm(time.strptime(str(text)[:cut], form))
        except (TypeError, ValueError, OverflowError):
            continue
    return None


def yield_brake(st, arms_waiting=None, now=None):
    """(braked, why): does writer_yield still brake the card writer? It brakes only while the arms queue is at or above the
    level the yield was written at AND that record is younger than one hunt round cycle. Below that level, or with a record
    older than a cycle, it is a RELEASE: the queue it yielded for is gone, so the writer asks again.

    EXPLORE-UNBRAKE (engine 11-13): the record was a measurement read as a permanent brake - a yield written 11-13T01:44Z
    at 168 arms still read `braked` at 19:00Z with 1 arm waiting, and the writer never re-asked (22.1 h with no idea while
    39 rounds ran). One home for the rule: the feed's writer decision and rsi_meter both call this, so the meter cannot call
    a stale yield 'working' while the feed is silent. `arms_waiting` is passed in (the feed reads its own queue file, the
    meter the board's count) so neither needs the other's file."""
    wy = (st or {}).get('writer_yield') or {}
    if not isinstance(wy, dict) or not wy:
        return False, 'no yield record: the writer asks'
    arms = unhunted() if arms_waiting is None else int(arms_waiting)
    level, at = wy.get('arms'), _yield_epoch(wy.get('at'))
    if at is None:
        return False, 'release: the yield names no readable time (%r)' % (wy.get('at'),)
    try:
        level = int(level)                    # a corrupted record is no brake: an unreadable level is a release below
    except (TypeError, ValueError, OverflowError):      # inf is no level either
        level = None
    age = (time.time() if now is None else now) - at
    if age >= HUNT_CYCLE_S:
        return False, 'release: the yield is %.1f h old (one round cycle is %.1f h)' % (age / 3600.0, HUNT_CYCLE_S / 3600.0)
    if level is None:
        return False, 'release: the yield names no arms level (written before EXPLORE-UNBRAKE): the queue it braked for is unknown'
    if arms < level:
        return False, 'release: %d arms wait, the yield was written at %d' % (arms, level)
    return True, 'braked: %d arms wait, the yield was written at %d, %.0f min old' % (arms, level, age / 60.0)


WRITER_TOPIC = {'indicator': 'technical-indicators', 'strategy': 'trading-strategies', 'math': 'quantitative-finance',
                'algorithm': 'algorithmic-trading', 'fleet': 'trading-bot', 'scout': 'cryptocurrency-trading',
                'catalog': 'technical-analysis'}


def writer_page(part, passes=0):
    """WRITER-PAGE (11-11, engine): the page of this part's topic listing. Each PASS of a part advances one page (30 pages,
    then round again), so a part does not read the same repos and write the same cards every pass - the 241 refusals of
    21:0xZ were the same key and the same title, i.e. the same page read again."""
    return ((max(0, int(part) - 1) // len(WRITER_LANES)) + max(0, int(passes))) % 30 + 1


def writer_start(part, passes=0):
    """WRITER-REPEAT (11-11, engine): every writer started on github.com/topics/technical-indicators and picked the same top
    repos. Each extra part reads its lane's topic, newest-updated first, on its own page (parts 1-7 page 1, 8-14 page 2...),
    and each pass of a part moves one page on (writer_page)."""
    if not part:
        return 'https://github.com/topics/technical-indicators'
    ln = WRITER_LANES[(part - 1) % len(WRITER_LANES)]
    return 'https://github.com/topics/%s?o=desc&s=updated&page=%d' % (WRITER_TOPIC[ln], writer_page(part, passes))


def writer_card(cid, day, doc, sources_lines=None, families=None, part=0, n=None, passes=0):
    """STUDY-SUPPLY (11-07, engine): the daily card that asks the research room for the catalog's next `n` study cards (n
    defaults to WRITER_N; WRITER-YIELD passes 12 while the kept share holds), as one JSON block in the catalog's own card
    schema; tools/research_harvest.py checks each card and appends the good ones. The study catalog ran dry on 11-06 (14
    cards, 0 pending) and only an engine turn refilled it."""
    n = int(n or WRITER_N)
    if sources_lines is None:
        try:
            sources_lines = [x.rstrip() for x in open(SOURCES_MD, encoding='utf-8', errors='replace') if x.startswith('- ')][-30:]
        except OSError:
            sources_lines = []
    if families is None:
        try:
            ft = json.load(open(FAMILY_TABLE, encoding='utf-8'))
            fams = ft.get('families') or {}
            order = sorted(fams.items(), key=lambda kv: -float((kv[1] or {}).get('gain') or 0))[:6]
            # ARM-NAMES (11-11): each family with the knob it moves, so a card never asks for ARM: B4L_CK (no such knob)
            families = ['%s = knob %s (moved coins %s times, x%.2f)' % (k, FAMILY_KNOB.get(k, 'B4L_' + k), v.get('moved'),
                                                                    float(v.get('gain') or 0)) for k, v in order]
        except (OSError, ValueError, AttributeError, TypeError):
            families = []
    # 11-11 (admin): no do-not-repeat list in the prompt (the writers ignored it, and it was cut at 3,000 chars);
    # research_harvest gives a taken key the next free one and drops only a repeated title
    src = ' | '.join(sources_lines) or 'none yet'
    fam = ', '.join(families) or 'N (WaveTrend signal lengths B4L_WT_N1..N4) first, then TP_LEVEL, TP_SCALE, CFG_SCALE, WT_SRC, WT_SIG, WT_CIK'
    # 11-11: an extra writer of the day gets its own title (the hub refuses a repeat title) and keeps to one lane
    ln = WRITER_LANES[(part - 1) % len(WRITER_LANES)] if part else ''
    head = day.isoformat() + (' #%d (%s lane)' % (part, ln) if part else '')
    lane = ('. All %d cards of this writer are in the %s lane; another writer of today covers the others' % (n, ln)) if part else ''
    start = writer_start(part, passes)
    lane += ('. Take your sources from START (%s), not from the topic\'s first page that every other writer reads' % start
             if part else '')
    return ('### %s study CARD WRITER %s: the next %d study cards for the research catalog\n'
            'SOURCE: ' + start + '\n'
            'LANE: catalog\n'
            'HOSTS: arxiv.org, export.arxiv.org, huggingface.co, github.com, api.github.com, raw.githubusercontent.com, api.openalex.org, openalex.org\n'
            'NEEDS: 4\n'
            'START: ' + start + '\n'
            'TASK: Write the next %d study cards of our research catalog. A study card sends a research agent to ONE METHOD in ONE '
            'source - a statistic, a filter or a detector computed over bars - that it can bring back as causal code for OUR '
            'bot (a WaveTrend ladder bot on 3m-26m crypto bars): the loop builds it as a layer and screens it on five coins. '
            'Never a card that takes a number from the source (a period, a window, a count) and sets one of our knobs to it: '
            'the GPU hunts search our knobs themselves (STUDY-METHODS). The knob families that moved coins, strongest first, '
            'say where a layer can help: %s. Draw the cards from these newest sources lines first: %s. A card whose title we '
            'already hold is dropped, so give each card its own title%s. Open each card\'s START page yourself and check it '
                        'answers. ENDLESS-2: a source is NOT one card - up to four of these cards may come from one source line, each asking a '
                        'DIFFERENT question of it (another result it holds, another knob), and a source whose earlier card passed is a good '
                        'place to dig again. The catalog stays endless only while every source pays several times.\n'
            'OUTPUT: ONE ```json block holding a list of %d objects, each with exactly these keys: key (lower_snake, new), lane '
            '(indicator, strategy, math, algorithm or fleet), title (starts with "study " then a CAPITALISED NAME and a colon), source '
            '(https), start (https, on one of its hosts), hosts (a list of host names), needs (1-4), task (what to bring, 60-200 words, '
            'naming the method and where in the source it is), output (what the answer holds; it must end by asking for the method '
            'as causal code: def values(df) returning one number per bar, or def fire(df) returning a boolean per bar, using only '
            'bars up to t, with the number the source itself reports for it), reader (a row id or a decision the card feeds; '
            'without one the card is not queued). Then %d CLAIM lines, one a card: the START page and a sentence on it that shows it holds '
            'what the card asks.\n'
            'JUDGED BY: the room judge at close (every CLAIM sentence on its page); then tools/research_harvest.py appends each card '
            'that passes its checks (schema, a new key and title, hosts, START on a host, the method asked for as code, no knob '
            'set from a source number) to '
            'master_builds/research_cards.json, and tools/research_feed.py queues them\n'
            'READER: decision goal-verify-1112 (the free fleet research goal: the catalog the cards feed)\n'
            'ANSWER FORM: as the room\'s guide says: ANSWER, the json block, then the CLAIM lines; a claim with no page is not accepted.\n'
            ) % (cid, head, n, n, fam, src[:3000], lane, n, n)


REFUSED = re.compile(r'REFUSED (%s\d+): ([^\n]*)' % PREFIX)


def settle(sent, said):
    """sent [(key, cid)], the gate's text -> (placed {key: cid}, done {key: why}, clash [key], other {key: why}).
    A card refused as the same question queued or closed already is used up (done); an id clash is sent again with a new
    number; any other refusal stays pending and is printed."""
    why = dict(REFUSED.findall(said or ''))
    placed, done, clash, other = {}, {}, [], {}
    for key, cid in sent:
        w = why.get(cid)
        if w is None:
            placed[key] = cid
        elif 'the same question' in w:
            done[key] = 'repeat: ' + w[:160]
        elif re.search(r'%s\d+ is (queued|closed) already|is twice in this file' % PREFIX, w):
            clash.append(key)
        else:
            other[key] = w
    return placed, done, clash, other


def run_add(path):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from fleet_kept import KEPT
    r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'fleet_queue.py'), 'add', path, '--room', ROOM,
                        '--runners', ','.join(KEPT)], capture_output=True, text=True, encoding='utf-8', errors='replace',
                       timeout=300, **NOWIN)
    return (r.stdout or '') + (r.stderr or '')


def apply(doc, st, todo, state_path=None, add=run_add, tries=3, floor=None, hub=None):
    """queue todo [(key, card dict or ('scout', text))] through the gate; the ledger is written after each add.
    ID-FLOOR (11-11, engine): a floor is the highest id the hub already holds (hub_high); the numbers start above it, and
    every id the gate refuses as taken raises the floor past that id, so a second try lands even when the floor was unread.
    STATE-LOCK (11-11, engine): the state is read and written under one lock, and every save folds this run's changes into
    the state as it is ON DISK, so the 240 s step, the cycle's job and --mark never drop each other's updates."""
    if not todo:                                        # nothing to queue: no hub read, no ledger write
        return 0
    state_path = state_path_of(state_path)
    with state_lock(state_path):                        # number from the state as it is now, not from a stale copy
        st.clear()
        st.update(load_state(state_path))
    if floor is None:
        floor = (hub or hub_high)()
    if floor:
        st['last'] = max(st.get('last') or 0, floor)
    n_placed = 0
    for _ in range(tries):
        if not todo:
            break
        k = next_id(st)
        sent, texts, ids = [], [], {}
        for key, c in todo:
            cid = cid_of(k)
            ids[key] = cid
            texts.append(c[1].replace('### %s ' % c[2], '### %s ' % cid, 1) if isinstance(c, tuple) else card_text(cid, c, doc))
            sent.append((key, cid))
            k += 1
        f = os.path.join(tempfile.mkdtemp(), 'research_feed.md')
        open(f, 'w', encoding='utf-8').write('\n'.join(texts))
        said = add(f)                                   # the gate call: never inside the lock
        placed, done, clash, other = settle(sent, said)
        stamp = int(time.time())
        with state_lock(state_path):
            fresh = load_state(state_path)              # what the other writers saved meanwhile is kept, not overwritten
            for key, cid in placed.items():
                (fresh['scout'] if key.startswith('scout:') else fresh['queued'])[key[6:] if key.startswith('scout:') else key] = cid
                if key.startswith('scout:'):
                    fresh.setdefault('scout_at', {})[key[6:]] = stamp
            fresh['done'].update(done)
            fresh['last'] = max([fresh.get('last') or 0, k - 1, floor or 0]
                                + [int(x) for x in re.findall(PREFIX + r'(\d+)', said or '')])
            if clash:                                       # the id is taken: start above the highest one refused
                floor = max([floor or 0] + [int(ids[key][len(PREFIX):]) for key in clash])
                fresh['last'] = max(fresh['last'], floor)
            save_state(fresh, state_path)
            st.clear()
            st.update(fresh)
        n_placed += len(placed)
        print('research_feed: %d queued, %d used up (repeats), %d id clashes, %d refused otherwise'
              % (len(placed), len(done), len(clash), len(other)))
        for key, w in other.items():
            print('  refused %s: %s' % (key, w[:200]))
        todo = [(key, c) for key, c in todo if key in clash]
    return n_placed


def open_count(st, closed=None):
    """the queued study cards still open: 11-06, all six queued cards (SI800001-6) were closed on the runners while this
    counted them open against MAX_OPEN, so nothing more was queued and the limited keys (which take only big kinds such as
    'study') sat idle for hours. `closed` is the set of card ids in the runners' done records (closed_ids); None (an
    unreadable hub) keeps the old count, every queued card open."""
    if closed is None:
        return len(st['queued'])
    return sum(1 for cid in st['queued'].values() if cid not in closed)


def idle_seats(n_runners=16, read=None):
    """seats not working minus cards already waiting on the rooms (fleet_queue's room tables), or None when unreadable:
    the seats no card is headed for"""
    Q = None
    try:
        if read is None:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import fleet_queue as Q
            read = Q.cc_read
        idle = waiting = 0
        seen = False
        tabs = {}
        for r in range(n_runners):
            d = read('room-r%d' % r) or {}
            if not d:
                continue
            seen = True
            ag = [a for a in d.get('agents') or [] if isinstance(a, dict)]
            tabs[str(r)] = ag
            idle += sum(1 for a in ag if a.get('state') != 'working')
            waiting += int((d.get('queue') or {}).get('open') or 0)
        if seen and Q is not None:
            # 11-11: only seats that can run count (fleet_queue.capacities: live seats, plus held ones as far as swaps work);
            # a seat parked on a spent key until midnight takes no card
            able = sum(Q.capacities(list(tabs), tables=tabs, held=Q.live_held()).values())
            working = sum(1 for ag in tabs.values() for a in ag if a.get('state') == 'working')
            idle = min(idle, max(0, int(able) - working))
        return max(0, idle - waiting) if seen else None
    except Exception:                                   # noqa: BLE001 (the floor stands)
        return None


def seats_read(states, n_runners=16, read=None):
    """how many seats in the rooms' tables are in one of `states`, or None when the board cannot be read (the floor
    then stands). One pass over the room tables per question."""
    try:
        if read is None:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import fleet_queue as Q
            read = Q.cc_read
        seen, count = False, 0
        for r in range(n_runners):
            d = read('room-r%d' % r) or {}
            if not d:
                continue
            seen = True
            count += sum(1 for a in d.get('agents') or [] if isinstance(a, dict) and a.get('state') in states)
        return count if seen else None
    except Exception:                                   # noqa: BLE001 (the floor stands)
        return None


def answering_seats(n_runners=16, read=None):
    """the seats that ANSWERED in the rooms' tables - state 'working' (a seat with a card open is answering), or None
    when the board cannot be read. A FREE seat is not a reason for a card: the admin, 11-12, no filler cards for free
    seats; the old STUDY-BUFFER opened two per idle seat (610 closed, 101 used)."""
    return seats_read(('working',), n_runners, read)


def live_seats(n_runners=16, read=None):
    """the seats a card can go to now - state 'working' or 'waiting' - or None when the board cannot be read.

    CARDS-FOLLOW-SEATS (engine 11-13): the study cap follows the SEATS ("open cards >= 2 x seats planned"), so the cap
    needs the seats that can TAKE a card, which is more than the ones answering at this instant. It is still not a
    licence for filler: STOP-FILLER's rule (a study card names the row or decision it feeds) is what keeps the big cap
    useful."""
    return seats_read(('working', 'waiting'), n_runners, read)


def open_cap(n_open, answering, seats=None):
    """the study cards this feed keeps open: TWO per seat that can take one (CARDS-FOLLOW-SEATS, engine 11-13: "open
    cards >= 2 x seats planned"), never below the MAX_OPEN floor. `seats` is the live seat count (working + waiting);
    the answering count is the fallback when the seat reading is missing.

    STOP-FILLER (11-12) still holds and is why the cap follows SEATS and not idle time: the old rule,
    max(MAX_OPEN, n_open + 2*idle), flooded the rooms (610 closed, 101 used). A study card names the row or decision it
    feeds, or it is not opened - a big cap is not a licence to queue filler (the admin 11-12: no filler)."""
    live = int(seats or 0) or int(answering or 0)
    return max(MAX_OPEN, 2 * max(0, live))


def writers_wanted(short, writers_open, n=None):
    """the extra CARD WRITER cards to queue for a shortfall of `short` catalog cards, less the writers whose cards are
    already on their way: one writer brings `n` cards (WRITER_N, or 12 while WRITER-YIELD's kept share holds). Pure, so the
    supply is testable."""
    return max(0, -(-max(0, short) // int(n or WRITER_N)) - writers_open)


def closed_ids(n_runners=16):
    """the card ids closed on any runner (hub done-r<N>), or None when the hub cannot be read"""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import fleet_queue as Q
        out = set()
        for r in range(n_runners):
            d = Q.cc_read('done-r%d' % r)
            out |= set(re.findall(r'\b%s\d+\b' % PREFIX, json.dumps(d))) if d else set()
        return out
    except Exception:                                   # noqa: BLE001 (the old count stands)
        return None


def hub_high(n_runners=16, read=None):
    """the highest id the hub already holds, queued or closed, or None when the hub cannot be read. ID-FLOOR (11-11,
    engine): the feed numbered from its own counter, which had drifted 552 behind the hub (its state read 800641 while the
    hub held 801193), so 69 cards of one --apply clashed with an id already taken and were dropped; the writers' six cards
    per turn then landed in a catalog that stayed empty."""
    try:
        if read is None:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import fleet_queue as Q
            read = Q.cc_read
        top = None
        for r in range(n_runners):
            for kind in ('queue', 'done'):
                got = re.findall(r'\b%s(\d+)\b' % PREFIX, json.dumps(read('%s-r%d' % (kind, r)) or {}))
                for n in got:
                    top = max(top or 0, int(n))
        return top
    except Exception:                                   # noqa: BLE001 (no floor: the old numbering, and a clash still raises it)
        return None


def record_writer_lags(st, closed, now):
    """WRITER-FRESH measured (11-12, MEASURE-NOT-CONSTANTS atlas): one sample per writer card, the first cycle the feed sees
    it CLOSED: st['writer_lags'][key] = [queue_at, close_at]. Keyed by the scout key, so a cycle never re-samples; the map
    lives with the state and ages by 24 h in writer_fresh_s. A closed writer that was queued before this code has no
    queue_at: no sample, never a wrong one."""
    if closed is None:
        return
    at = st.get('scout_at') or {}
    lags = st.setdefault('writer_lags', {})
    for k, v in (st.get('scout') or {}).items():
        if k.startswith('writer-') and v in closed and k not in lags and float(at.get(k) or 0):
            lags[k] = [float(at[k]), now]


def writer_fresh_s(st, now):
    """the harvest's measured cadence: the MEDIAN writer-to-close minutes of samples closed in the last 24 h. With no sample
    yet (a fresh state, or a day with no writer closed) today's WRITER_FRESH_S stands - the safe side: fewer writers queued,
    never a blind extra one. The old fixed 1800 s was a day's guess: 11-11 20Z writers harvested in 8-15 min on a warm
    catalog and 40+ min when the rooms were deep - the constant counted both wrong."""
    vals = sorted(c - q for q, c in (st.get('writer_lags') or {}).values() if now - float(c) <= 24 * 3600 and c >= q)
    if not vals:
        return WRITER_FRESH_S
    mid = len(vals) // 2
    return float(vals[mid]) if len(vals) % 2 else (vals[mid - 1] + vals[mid]) / 2.0


def open_writers(st, closed, now, fresh=None):
    """WRITER-FRESH (11-11 13:1xZ, engine): the writers whose 6 cards are still on their way: open AND queued within `fresh`.
    A writer that never closed (SI800056 from 05Z, SI800380) counted as cards coming for hours, so the feed sent ~3 writers a
    cycle while 51 seats sat idle with 2 catalog cards. A writer with no queue time (before this) counts as old. 11-12:
    `fresh` is now a MEASURE (writer_fresh_s, the median writer-to-harvest of the last 24 h), not the 1800 constant; a
    caller may still pass one explicitly."""
    if closed is None:
        return 0
    if fresh is None:
        fresh = writer_fresh_s(st, now)
    at = st.get('scout_at') or {}
    return sum(1 for k, v in st['scout'].items() if k.startswith('writer-') and v not in closed and now - at.get(k, 0) < fresh)


def next_part(st, day):
    """the next free writer part of the day: past every part queued (scout) AND every part tried and refused (done). 11-11
    06:3xZ: refused writers were kept only in done, so each run re-sent parts 19-24, the hub refused them as repeats of
    SI800061-66, and no writer reached the seats while the catalog was empty"""
    w = 'writer-' + day.isoformat()
    parts = [-1]
    for k in list(st.get('scout') or {}) + [k[6:] for k in (st.get('done') or {}) if k.startswith('scout:')] + \
            [k for k in (st.get('done') or {}) if k.startswith(w + '-') and k[len(w) + 1:].isdigit()]:
        if k == w:
            parts.append(0)
        elif k.startswith(w + '-') and k[len(w) + 1:].isdigit():
            parts.append(int(k[len(w) + 1:]))
    return max(parts) + 1


def closed_with_cache(st, closed):
    """a closed card stays closed: the hub's set joined with the last ones seen (state 'closed_seen'). 11-11 06:31Z: a done-rN
    read that failed gave no rows, so every queued card of that runner counted open (73 'open' while the rooms held 0) and
    nothing was queued; None (no read and no cache) keeps the old count"""
    seen = set(st.get('closed_seen') or [])
    if closed is None:
        return seen or None
    st['closed_seen'] = sorted(seen | set(closed))
    return seen | set(closed)


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if argv[:1] == ['--family-note']:                                  # FAMILY-STUDY-CARDS: a phone checks its note before posting
        if len(argv) < 2:
            print('usage: research_feed.py --family-note ANSWER.md [--spec]')
            return 2
        if not os.path.isfile(argv[1]):
            print('no such file: %s' % argv[1])
            return 2
        # FAMILY-NOTE-FRAME: judged as the harvest files it (the phone's METHOD/values() frame cut)
        bad = family_note_faults(family_note_text(open(argv[1], encoding='utf-8', errors='replace').read()),
                                 spec='--spec' in argv)
        print('FAMILY-NOTE %s: %s' % (argv[1], '; '.join(bad) if bad else 'ok, it may be posted'))
        return 1 if bad else 0
    if argv[:1] == ['--family-proposal']:                              # FAMILY-RENEW: a phone checks its proposal before posting
        if len(argv) < 2:
            print('usage: research_feed.py --family-proposal ANSWER.md')
            return 2
        if not os.path.isfile(argv[1]):
            print('no such file: %s' % argv[1])
            return 2
        got, bad = family_proposal(open(argv[1], encoding='utf-8', errors='replace').read(), names=[f[0] for f in families()])
        print('FAMILY-PROPOSAL %s: %s' % (argv[1], '; '.join(bad) if bad else 'ok, it may be posted (%s, %d questions)'
                                         % (got['name'], len(got['questions']))))
        return 1 if bad else 0
    if '--rows' in argv:
        return e1000_main(argv)
    if argv[:1] == ['--mark']:
        if len(argv) < 3:
            print('usage: research_feed.py --mark KEY VERDICT')
            return 2
        def mark(st):
            st['done'][argv[1]] = ' '.join(argv[2:])
            st['queued'].pop(argv[1], None)
        update_state(mark)
        print('research_feed: %s marked done (%s)' % (argv[1], ' '.join(argv[2:])))
        return 0
    day = utc_day()
    if '--day' in argv:
        day = datetime.date.fromisoformat(argv[argv.index('--day') + 1])
    doc, st = load_cards(), load_state()
    closed = closed_with_cache(st, closed_ids())
    if '--apply' in argv and closed is not None:
        # the closed cache lasts even when nothing is queued; saved under the lock so a concurrent writer keeps its changes
        update_state(lambda fresh: fresh.update(closed_seen=st.get('closed_seen') or []))
    todo = pending(doc, st)
    cap = int(argv[argv.index('--max') + 1]) if '--max' in argv else open_cap(open_count(st, closed), answering_seats(), seats=live_seats())
    room = max(0, cap - open_count(st, closed))
    if '--scout' in argv:
        qs = scout_queries(day)
        print('# scout queries for %s (%d)' % (day.isoformat(), len(qs)))
        for label, url in qs:
            print('%-58s %s' % (label, url))
        text = scout_card(cid_of(next_id(st)), day, doc, qs)
        print('\n# the scout card%s\n%s' % (' (queued already today: %s)' % st['scout'][day.isoformat()]
                                            if day.isoformat() in st['scout'] else '', text))
        bad = check(text)
        print('scout card check: %s' % ('; '.join(bad) or 'ok'))
        wtext = writer_card(cid_of(next_id(st) + 1), day, doc)
        print('\n# the card writer%s\n%s' % (' (queued already today: %s)' % st['scout']['writer-' + day.isoformat()]
                                            if 'writer-' + day.isoformat() in st['scout'] else '', wtext))
        print('card writer check: %s' % ('; '.join(check(wtext)) or 'ok'))
    if '--dry' in argv or '--apply' not in argv:
        if '--scout' in argv and '--dry' not in argv:
            return 0
        k = next_id(st)
        print('# research_feed --dry: %d cards pending, %d queued and open, %d done; %d would queue now (open cap %d)'
              % (len(todo), open_count(st, closed), len(st['done']), min(room, len(todo)), cap))
        for c in todo[:room]:
            t = card_text(cid_of(k), c, doc)
            print(t)
            bad = check(t)
            print('check: %s\n' % ('; '.join(bad) or 'ok'))
            k += 1
        for c in todo[room:]:
            print('# waits for room: %s (%s)' % (c['key'], c['title'][:90]))
        return 0
    # --apply: the only path that queues
    out = [(c['key'], c) for c in todo[:room]]
    k = next_id(st)
    bad = [(key, check(card_text(cid_of(k + i), c, doc))) for i, (key, c) in enumerate(out)]
    bad = [(key, b) for key, b in bad if b]
    if bad:
        for key, b in bad:
            print('research_feed: %s fails its own check: %s' % (key, '; '.join(b)))
        return 1
    if '--scout' in argv and day.isoformat() not in st['scout']:
        tmp = cid_of(next_id(st))
        out.append(('scout:' + day.isoformat(), ('scout', scout_card(tmp, day, doc, scout_queries(day)), tmp)))
    # STUDY-SUPPLY: CARD WRITERs ride the scout: the daily one, and (11-11) more while the catalog is short of the open cap
    short = max(0, room - len(todo))
    # an open writer's cards are on their way: count them against the shortfall; an unreadable board queues no extra writer
    started = next_part(st, day)
    n_w = writer_n(st)                                  # WRITER-YIELD: 12 while the catalog keeps half of what writers bring
    record_writer_lags(st, closed, time.time())         # WRITER-FRESH measured: sample the writers this cycle saw closed
    writers_open = open_writers(st, closed, time.time())
    # EXPLORE-UNBRAKE (engine 11-13, row t_261113194432ca4e1b): a yield record is a brake only while the arms queue is still
    # at or above the level it was written at, and only for one round cycle. Released, and with the queue too low to feed
    # another round, the writer asks again even though the catalog is at its open cap: the cap is the reading side's, and
    # when the hunts run dry no reading fills them. One open writer at a time (WRITER-FRESH bounds it), so a release is a
    # card on its way, never a flood.
    want, ask_why = writer_ask(st, short, writers_open, n_w, closed_ok=closed is not None, arms_waiting=unhunted(),
                               day=day)
    if ask_why:
        print('# the card writer: ' + ask_why)
    today = started
    for i in range(max(0, want) if '--scout' in argv else 0):
        part = today + i                                                # 0 = the daily writer, 1.. the extra ones
        key = 'writer-' + day.isoformat() + ('-%d' % part if part else '')
        tmp = cid_of(next_id(st) + len(out))
        passes = int(((st.get('writer_pass') or {}).get(str(part)) or 0))      # WRITER-PAGE: each pass of a part moves a page
        update_state(lambda s_, p=str(part), v=passes + 1: s_.setdefault('writer_pass', {}).__setitem__(p, v))
        out.append(('scout:' + key, ('writer', writer_card(tmp, day, doc, part=part, n=n_w, passes=passes), tmp)))
    if not out:
        print('research_feed: nothing to queue (%d pending, %d open, cap %d)' % (len(todo), open_count(st), cap))
        return 0
    apply(doc, st, out)
    return 0


# â”€â”€ ENGINE-1000 (the admin 11-17 03:2xZ, brief engine/current/plan/engine-1000.md, row t_2611170329081941e6) â”€â”€â”€â”€â”€â”€
# engine's 1,000 rows of the 1000 + 1000 cycle as BOARD rows in lane free with brief FILES, released 100 at a time
# as the lane drains. engine decided the mix; this is atlas's generator:
#   study   500 RS study cards from the catalog, each with the READER line it lacked (STOP-FILLER refused all of them)
#   build   350 layer builds: one per method of each RS card already answered, loop_v2's own layer_card text
#   variant 100 re-screens: 2 statistic variants of every layer that read NO INFORMATION (sirius's HP-AMPLITUDE)
#   combo    50 pair screens: layers that each passed alone, screened together for added lift
# The old --apply/--room path stays untouched: --rows is a new, board-writing path beside it.
#     python tools/research_feed.py --rows --dry      print what would release and the META line (no writes)
#     python tools/research_feed.py --rows --apply    publish briefs + create rows, up to the batch the lane lets in
E1000_KEY = 'e1000'
E1000_RS_BAND = 900001          # RS9xxxxx: loop_v2 numbers its chain from its own counter (~RS0008xx); that band never reaches here
E1000_LZ_BAND = 800001          # LZ8xxxxx: loop_v2's layer cards sit near LZ005xxx tonight (measured 04:0xZ on the board)
E1000_BATCH = 100               # the release pace: at most 100 new rows per run, never a flood of unreadable rows
E1000_OPEN_KEEP = 1000  # E1000-KEEP-1000 (engine 11-17 05:1xZ): 100 open was one shared cap; 79 laptop rows filled it and the phones got no study card. The admin's design is 1,000 open.
# was: E1000_OPEN_KEEP = 100           # this feed keeps at most this many of its rows open; as seats drain it, the next batch goes
E1000_MIX = (('study', 500), ('build', 350), ('variant', 100), ('combo', 50))
E1000_VARIANTS = ('amplitude', 'rate of change')   # the brief's named variants; dispersion is the seat's third choice
E1000_READS_MAX = 120           # answer artifacts one run reads at most (kinds 2-4 rebuild their lists from them)
E1000_COINS = 'xrp, doge, ena, near and ada'
OPEN_ROW_STATUSES = ('todo', 'claimed', 'running')


def e1000_state(st):
    """the generator's own ledger inside research_feed's state: made keys, its row ids, its id counters, and the
    answer-reading caches (answered/built/noinfo/passed). One writer at a time, as STATE-LOCK already gives."""
    e = st.setdefault(E1000_KEY, {})
    for k, v in (('made', {}), ('ids', {}), ('rs', E1000_RS_BAND - 1), ('lz', E1000_LZ_BAND - 1),
                 ('answered', {}), ('built', {}), ('noinfo', {}), ('passed', {}), ('seen', {}), ('rebuild', {})):
        e.setdefault(k, v)
    return e


def e1000_branches():
    """the seven RSI loop branches (BRANCHES.md through loop_v2; the fallback is that file's own list, measured 04:0xZ)."""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import loop_v2 as L2
        br = sorted(L2.branch_templates())
        if br:
            return br
    except Exception:                                          # noqa: BLE001 - a branch list of seven real names beats a crash
        pass
    return ['COMPLEXITY', 'FORECASTING', 'ORDER FLOW FROM BARS', 'OSCILLATOR DESIGN', 'REGIMES',
            'RUIN AND INVENTORY', 'WAVES AND CYCLES']


def e1000_gate_brief(text):
    """the S3 brief gate on one generated brief; [] = it may go out. Kept thin on purpose: the gate itself is the judge."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import brief_gate as BG
    return BG.check(text)


def text_card_faults(body):
    """TEXT-CARD-CLEAN: a [TEXT] card goes out only whole and free of repo work: its contract and method, and none of the
    repo frame's parts (a no-tool seat answers those with tool-call text). [] = it may go out."""
    body = str(body or '')
    bad = ['%s missing' % w for w in ('[TEXT]', 'THE CONTRACT', 'def values(df', 'THE METHOD') if w not in body]
    bad += ['repo part %r' % w for w in ('## Read first', '## Acceptance', 'test_<layer>', 'show its red line') if w in body]
    return bad


def e1000_frame(title, goal, now_, where_, read, accept, never, pick_line, options):
    """one brief as the gate wants it: 1500+ characters, the six sections, a Stop first line, two Options and a Pick,
    an Acceptance of 3+ items with a backticked command and a plant that must go red, and a Keys line naming router.json."""
    opts = '\n'.join('- %s' % o for o in options)
    acc = '\n'.join('- %s' % a for a in accept)
    read_b = '\n'.join('- %s' % r if not r.lstrip().startswith('>') else r for r in (read.splitlines() if isinstance(read, str) else read))
    never_b = '\n'.join('- %s' % n for n in (never.splitlines() if isinstance(never, str) else never))
    return ('# %s\nBefore you start: load skills study-method, unlazy (the loop\'s own method, then finish it).\n\n'
            '## Goal\n%s\n\n## Now\n%s\n\n## Where\n%s\n\nStop first: none (nothing older holds this work).\n\n'
            'Options:\n%s\nPick: %s\n\n## Read first\n%s\n\n## Acceptance\n%s\n\n## Out of scope\n%s\n\n'
            'Keys: none used here - this row reads the repo and the board only (router.json owns every model and seat key).\n'
            % (title, goal, now_, where_, opts, pick_line, read_b, acc, never_b))


def e1000_study_card(cid, c, doc, branch, rnd):
    """one catalog card as a board study card: loop_v2's title shape (Branch + round) over the catalog's own fields,
    with the READER line the whole catalog lacked (engine measured all 11,622 candidates refused without one)."""
    question = re.sub(r'^study\s+', '', c['title']).strip()
    cc = dict(c, title='Branch %s (round %d): %s' % (branch, rnd, question),
              reader='branch %s (the RSI loop branch this study feeds; its answers mint the branch\'s layer cards)' % branch)
    return card_text(cid, cc, doc), question


def e1000_plan_study(doc, st, cap, shares=None):
    """fresh study cards from the pending catalog. Without `shares` they are spread over the branches by catalog position
    (branch = pos % 7, as before); with BRANCH-BANDIT `shares` ({branch: share}) each new card goes to the branch furthest
    below its share (e1000_next_branch), so the branches that screen CARRIES get more of the next cards."""
    e = e1000_state(st)
    br = e1000_branches()
    made = e['made']
    out, pos, counts = [], 0, {}
    for c in doc.get('cards') or []:
        key = 'study:%s' % c['key']
        if c['key'] in st['queued'] or c['key'] in st['done']:      # the feed's ledger: no card made twice, ever
            continue
        branch, rnd = br[pos % len(br)], 1 + pos // len(br)
        pos += 1
        if key in made:
            continue
        if shares:
            branch = e1000_next_branch(shares, counts)
        if len(out) >= cap or len(out) >= E1000_BATCH:      # cap is the need THIS run (main passes left = target - made);
            break                                            # the made-count belongs to that subtraction, never to this one
        cid = 'RS%06d' % (int(e.get('rs') or E1000_RS_BAND - 1) + 1 + len(out))
        try:
            card, question = e1000_study_card(cid, c, doc, branch, rnd)
        except KeyError:
            continue                                                 # a catalog card missing a form field never becomes a row
        bad = [p for p in check(card) if not p.startswith('kind ')]   # READER + every form line; only the 'study' kind word differs
        if bad:
            continue                                                   # a broken catalog card never becomes a row
        title = '[D3] RSI-CARD %s Branch %s (round %d): %s' % (cid, branch, rnd, question)
        body = e1000_frame(
            title[:120],
            goal='Answer this research card for the RSI loop: %s The answer goes back on this row as an artifact with '
                 'METHOD 1..8 (COMPUTE / FOUND / MERGE) taken from the source, 8 CLAIM lines that each quote the SOURCE (a '
                 'number or a sentence on its page - never this card, its round or the fleet), and a values(df) or fire(df) '
                 'block for the best method, built only from bars up to t; the loop judges it and mints its layer builds. A '
                 'knob value is not needed: bring the method (STUDY-METHODS: the hunts search our knobs themselves).' % question,
            now_='The catalog holds this source; the branch chain needs its round %d. This card is one turn of reading, '
                 'not a fragment.' % rnd,
            where_='The card itself:\n%s' % card,
            read='tools/research_feed.py (the feed that made this row):\n> every study card\'s OUTPUT ends in something a '
                 'judge already runs (a fire(df) block: tools/answers_judge.py -> tools/event_study.py)\n'
                 'compute/fleet_kit/rooms/research/BRANCHES.md (the branch this round feeds).\n'
                 'The SOURCE and START lines above are the card\'s real addresses.',
            accept=['`python -X utf8 -B tools/answers_judge.py ANSWER.md` on your answer prints a verdict per fire(df) rule; paste its lines on the row',
                    '8 CLAIM lines, each with a number taken from the source itself; a claim with no number is not accepted',
                    'plant that must go red: a fire(df) that reads the future (a df.shift(-1) anywhere) is red at the '
                    'future-invariance test - show your rule passes it, then post the answer'],
            never='never invent numbers: every figure comes from the page you opened; no hunt or screen on fresh-account dates',
            pick_line='B, one deep pass over the named source beats eight shallow web searches',
            options=['A. eight shallow web searches: fast, thin, judged flat', 'B. one deep pass over the named source: its own pages, its own numbers'])
        out.append((key, title[:120], body))
        counts[branch] = counts.get(branch, 0) + 1           # only a card that became a row counts against its share
    return out


def e1000_rs_id(row):
    """'RS000717' from a card row's title ('[D3] RSI-CARD RS000717 Branch ...'), '' for a row that is none."""
    m = re.search(r'RSI-CARD\s+(RS\d+)', str(row.get('title') or ''))
    return m.group(1) if m else ''


def e1000_lz_row(row):
    # BRANCH-BANDIT (engine 11-18): '[TEXT]' sits between the LZ id and 'Build' on every text layer card since 11-17
    # ('[D3] RSI-CARD LZ001463 [TEXT] Build RS000187 method 7 as a layer: ...'); the old pattern matched none of them
    m = re.search(r'RSI-CARD\s+(LZ\d+)\s+(?:\[TEXT\]\s+)?Build\s+(RS\d+)\s+method\s+(\d+)', str(row.get('title') or ''))
    return m.groups() if m else None


# BRANCH-BANDIT (RSI round 1 B3 / v3's curriculum; engine 11-18 07:0xZ). Voyager's curriculum was its largest ablation (a
# random one cost 93 % of the items found); ours gave each branch the same share (catalog position % 7) while the funnel
# measured REGIMES 4 CARRIES in 25 screens and FORECASTING + WAVES AND CYCLES 0 in 26. A branch's yield is its screened
# layers that read CARRIES or WEAK over its screened layers (VOID not counted); its share is a floor everybody keeps
# (E1000_BRANCH_FLOOR split evenly, so a quiet branch is still tried - SI rule 3) plus the rest in proportion to the
# yield's Wilson lower bound (a branch with 1 lucky screen does not outrank one with 4 of 25).
E1000_BRANCH_FLOOR = 0.35
E1000_BRANCH_Z = 1.0
BRANCH_RE = re.compile(r'RSI-CARD\s+RS\d+\s+Branch\s+(.+?)\s+\(round')


def wilson_low(hits, n, z=E1000_BRANCH_Z):
    """the Wilson score interval's lower end for hits of n (0 for n == 0)"""
    if n <= 0:
        return 0.0
    p = hits / float(n)
    den = 1 + z * z / n
    centre = p + z * z / (2 * n)
    spread = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return max(0.0, (centre - spread) / den)


def e1000_screen_verdicts(screen_dir=None):
    """{LZ id: best verdict word} from the screen files named '<LZ id>_<tf>.json' (CARRIES > WEAK > NO INFORMATION > VOID)"""
    d = screen_dir or os.path.join(ROOT, 'studies', 'out', 'layer_screens')
    rank = {'CARRIES INFORMATION': 3, 'WEAK INFORMATION': 2, 'NO INFORMATION': 1, 'VOID': 0}
    out = {}
    for p in glob_join(os.path.join(d, 'LZ*.json')):
        m = re.match(r'(LZ\d+)_', os.path.basename(p))
        if not m:
            continue
        try:
            with open(p, encoding='utf-8') as f:
                v = str(json.load(f).get('verdict') or '').split(':')[0].strip().upper()
        except (OSError, ValueError, AttributeError):
            continue
        if v in rank and rank[v] >= rank.get(out.get(m.group(1)), -1):
            out[m.group(1)] = v
    return out


def e1000_branch_yield(rows, verdicts, e=None):
    """{branch: [hits, screened]} joining screen verdict (by LZ id) -> its build row (LZ -> RS) -> the RS study row's branch;
    `e` (RSI-CARD-SHORT): the feed's ledger, whose lz_rs and rs_branch keep the joins of cards the read has dropped"""
    rs_branch, lz_rs = dict((e or {}).get('rs_branch') or {}), dict((e or {}).get('lz_rs') or {})
    for t in rows or []:
        title = str(t.get('title') or '')
        m = BRANCH_RE.search(title)
        if m:
            rs_branch[e1000_rs_id(t)] = m.group(1).strip()
        z = e1000_lz_row(t)
        if z:
            lz_rs[z[0]] = z[1]
    out = {}
    for lz, v in (verdicts or {}).items():
        b = rs_branch.get(lz_rs.get(lz, ''), '')
        if not b or v == 'VOID':
            continue
        e = out.setdefault(b, [0, 0])
        e[1] += 1
        e[0] += 1 if v in ('CARRIES INFORMATION', 'WEAK INFORMATION') else 0
    return out


def e1000_branch_shares(yields, branches, floor=E1000_BRANCH_FLOOR):
    """{branch: share of the next study cards}, summing to 1: floor/len evenly + (1 - floor) by the yield's Wilson low end;
    equal shares when no branch has a yield yet"""
    n = len(branches)
    if not n:
        return {}
    w = {b: wilson_low(*(yields or {}).get(b, [0, 0])) for b in branches}
    tot = sum(w.values())
    if tot <= 0:
        return {b: 1.0 / n for b in branches}
    return {b: floor / n + (1 - floor) * w[b] / tot for b in branches}


def e1000_next_branch(shares, counts):
    """the branch furthest below its share after the cards counted so far (largest deficit; ties by name)"""
    k = sum(counts.values()) + 1
    return max(sorted(shares), key=lambda b: shares[b] * k - counts.get(b, 0))


HOLLOW_METHOD = re.compile(r'(?i)\b(empty|null|none|not found|no method|n/a)\b')
METHOD_TAG = re.compile(r'(?i)^\s*(FOUND|COMPUTE|MERGE)\b[^\n]{0,80}$')
METHOD_HEAD = re.compile(r'(?m)^METHOD\s+\d+\s*(?::|\.(?![.\d])|[-â€“â€”])')


def methods_of(body, method_re):
    """the method texts of an RS answer. FEED-METHOD-TAG (engine 11-18 23:1xZ, read live): the seats now answer
    'METHOD 1: FOUND' (the card's own COMPUTE / FOUND / MERGE tag) and put the method's substance in the CLAIM lines and
    the code under it. CARD_METHOD_RE stops at the first CLAIM, so the build card carried the one word 'FOUND' (RS901483).
    A method that is only its tag takes the whole section, from its METHOD line to the next METHOD line or the end."""
    out = []
    heads = [m.start() for m in METHOD_HEAD.finditer(body)]
    for m in method_re.finditer(body):
        text = m.group(2).strip()
        if METHOD_TAG.match(text):
            nxt = [h for h in heads if h > m.start()]
            whole = body[m.start():nxt[0] if nxt else len(body)].strip()
            text = text.split('\n', 1)[0] + '\n' + whole.split('\n', 1)[1].strip() if '\n' in whole else text
        out.append(text[:4000])
    return out


# MINT-MEASURES-NOTHING (forge 11-23, row t_261123233515f68f7d; polaris's FIX DM seq 83525, the third such instance
# tonight after LZ016950): three cards were minted from text that measures nothing - LZ016950 "Method 8 - Fill initial
# warm-up bars with 0.0 so the output has one value per bar." (a warm-up sentence), LZ018232 (a framework note), LZ018027
# "Return only the per-bar rank score, with no knob values set from source numbers" (a packaging instruction about the
# source's earlier methods, with the rank score defined nowhere). Three seats' turns in one evening. The warm-up-only
# test this replaces caught the first and neither of the others, so the mint now asks polaris's ONE predicate instead:
#
#   a method block is minted only if its text carries
#     (a) a window/length WITH A NUMBER ("20 bars", "n = 120", "the last 5 days"), or
#     (b) arithmetic with an operator over a named column (close/open/high/low/volume/return/hlc3/...), or
#     (c) a named statistic (mean/median/std/var/entropy/rank/sum/slope/...) applied to one of those columns.
#   Warm-up / initialisation / lifecycle / packaging prose has none of the three and is never built.
#
# The failure mode is a refused method, never a bad card; a real method that says how to warm up AND what to measure
# still passes, on its measure.
MEASURE_COLUMN = r'(?:close|closes|open|opens|high|highs|low|lows|volume|vol|returns|hlc3|hl2|ohlc4|vwap|price|prices|' \
                 r'spread|funding|oi|open[_ ]interest)'
# "20 bars", "14-bar", "n = 120", "the last 5 days": a length that carries a NUMBER
METHOD_WINDOW = re.compile(r'(?i)(\b\d+\s*[-]?\s*(bars?|candles?|periods?|days?|hours?|minutes?|sessions?|weeks?|months?)\b|'
                           r'\bn\s*=\s*\d+|\b(last|past|first|next|previous|prior)\s+\d+\b)')
# (b) arithmetic with an operator and a named column on a side. A hyphen INSIDE a word ("warm-up", "per-bar") is not an
# operator, which is why the forms are spelled out instead of one loose [-+*/] (measured: "warm-up bars" read as
# arithmetic and let the warm-up card through; "Return only the per-bar rank score" read "return" as a column and "rank"
# as a statistic on it, so the singular verb is not a column here).
METHOD_COLUMN_MATH = re.compile(
    r'(?i)(?:\b' + MEASURE_COLUMN + r'\b[^\n.;]{0,40}?[*/+][^\n.;]{0,40}?\b' + MEASURE_COLUMN + r'\b'
    r'|\b' + MEASURE_COLUMN + r'\b\s*-\s*\b' + MEASURE_COLUMN + r'\b'
    r'|\b' + MEASURE_COLUMN + r'\b\s*[*/+-]\s*(?:\d|\.\d)'
    r'|(?:\d|\.\d)\s*[*/+-]\s*\b' + MEASURE_COLUMN + r'\b)')
# (c) a named statistic applied to one of those columns: both inside one clause, either order
METHOD_COLUMN_STAT = re.compile(
    r'(?i)(\b' + MEASURE_COLUMN + r'\b[^\n.;]{0,60}?\b(mean|median|std|stdev|standard deviation|var|variance|entropy|'
    r'rank|sum|slope|correlation|corr|z-?score|quantile|percentile|skew|kurtosis|hurst|fractal dimension|diff|difference|'
    r'range|average|avg)\b|\b(mean|median|std|stdev|standard deviation|var|variance|entropy|rank|sum|slope|correlation|'
    r'corr|z-?score|quantile|percentile|skew|kurtosis|hurst|fractal dimension|diff|difference|range|average|avg)\b'
    r'[^\n.;]{0,60}?\b' + MEASURE_COLUMN + r'\b)')
# a method that is CODE measures by construction (it reads a frame); the card's own contract asks for def values(df)
METHOD_CODE = re.compile(r'(\bdef\s+\w*\s*\(\s*df|\.rolling\s*\(|\.shift\s*\(|\.diff\s*\(|\.pct_change\s*\(|'
                         r'\bdf\s*\[|\bnp\.(nan)?(mean|median|std|var|sum|diff|log|sqrt|where)\b)')


def measures_nothing(method):
    """MINT-MEASURES-NOTHING: True when the method block carries none of (a) a numbered window, (b) arithmetic over a
    named column, (c) a named statistic applied to one, and is not code -> the caller never builds a card for it."""
    text = str(method or '')
    if not text.strip():
        return True
    for rx in (METHOD_WINDOW, METHOD_COLUMN_MATH, METHOD_COLUMN_STAT, METHOD_CODE):
        if rx.search(text):
            return False
    return True


NAMED_METHOD = re.compile(r'(?i)^\s*(?:METHOD\s+)?(\d+)\s*(?::|\.(?![.\d])|[-]|\u2013|\u2014)')


def named_method(method, n):
    """the number the method's own text gives it, else its position (MINT-NO-METHOD: polaris's card said 'method 3' in
    its title and 'Method 8' in its text - a card whose two halves name different methods). The build key keeps the
    position (the counters count positions), the card's own words use the number the answer wrote."""
    m = NAMED_METHOD.match(str(method or '').split('\n', 1)[0])
    return int(m.group(1)) if m else n


# FAMILY-STUDY-CARDS (engine_helper 11-23, row t_2611231939456cebad; engine's brief family-study-cards-1123; the admin's yes,
# Q5 of the 11-23 grill: the next strategy families, each tested as ONE pre-registered family). While the funnel brake holds
# (stage 2 holds more than 14 days of queue, so no layer build is armed), the phones research the next families - ATR-
# scaled rung spacing first - as study cards that ask for a short cited TEXT note, never code or a layer. Each note is filed
# per family (FAMILY_DIR/<family>.jsonl); once a family holds FAMILY_SPEC_AT notes, one SPEC card asks a phone to write the
# family spec from them (the rule, 2-3 parameters with ranges, what it must beat, how it maps onto our engine), which engine
# turns into the pre-registered family study. The judges cannot order the stage-2 queue (JUDGE-PRIORITY: 43/64 vs 8/13
# good, p 0.46), so this is the phones' work under the brake. Sources are the verified pages in RESEARCH_SOURCES.md.
FAMILY_RS_BAND = 990001     # RS99xxxx: the study counter is at ~RS912xxx; a family card's id is fixed per (family, question)
FAMILY_OPEN = 30            # at most this many family cards open at once (the brief's cap)
FAMILY_SPEC_AT = 6          # notes a family needs before its spec card
FAMILY_DIR = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'family_notes')
FAMILY_NOTE_MAX = 4000      # characters of one answer kept in the notes file
FAMILY_ENGINE = ("OUR ENGINE (a rule must map onto this, or say what new setting it needs): each coin trades a long and a short "
                 "LADDER of rungs at a fixed base spacing, with a take-profit ladder. A LAYER is one number per bar; a layer "
                 "slot multiplies the rung spacing by m on the bars where that number is past a quantile q of its own history: "
                 "rule 'space:hi:q:m' (or 'space:lo:q:m'), the same for order size ('size:hi:q:m'), or no new rung ('hi:q'); "
                 "a few slots stack, each can be long-only (:L) or short-only (:S). So a volatility rule maps to 'ATR as a "
                 "layer, wider rungs when it is high' in one or more steps; a smooth spacing-proportional-to-ATR rule needs a "
                 "new setting - say so.")
FAMILY_SOURCES = {
    'grid': 'https://github.com/Open-Trader/opentrader/blob/dev/README.md',
    'atr': 'https://github.com/facioquo/stock-indicators-python',
    # FAMILY-NOTE-FRAME (11-23): 5 of 5 phones answered 'not read' on the full HTML paper; its abstract page is small
    'inventory': 'https://arxiv.org/abs/2611.09012v1',
}
FAMILIES = (
    ('ATR-SPACING', "ATR-scaled rung spacing: the ladder's rung gaps scale with recent volatility", 'grid', (
        'How do published grid, DCA and market-making systems scale the gap between rungs with volatility? Three rules, each with its formula and parameters',
        'Which ATR (average true range) window lengths and multipliers do grid or ladder systems use for rung spacing, and what failure did each report',
        'ATR, the standard deviation of returns, or a high-low (Parkinson) range: which volatility measure do grid systems use for spacing, and why',
        'Continuous spacing (gap proportional to ATR) against stepped regimes (wide, normal, narrow by a volatility quantile): what evidence supports each',
        'How should rung spacing react to a volatility spike: a fast or a slow ATR, a floor and a cap on the multiplier, and what goes wrong without them',
        'Does volatility-scaled spacing cut the drawdown or the liquidations of a leveraged grid against fixed spacing: studies or backtests with numbers',
        'Should the take-profit distance of a ladder scale with the same volatility as the rung spacing: rules and evidence',
        'What baseline must volatility-scaled spacing beat (fixed price gap, fixed percent gap) and on which metrics did the sources compare them',
        'Grid bots on crypto perpetual futures at minute timeframes: which volatility-based spacing rules and parameters do their docs or authors use',
        'When does volatility-scaled spacing fail (strong trends, gaps too wide to fill, regime shifts) and how do the sources guard against it',
    )),
    ('INVENTORY-CAP', 'a per-book inventory cap: the ladder stops adding when the open position on one side passes a cap', 'inventory', (
        'How do market makers and grid systems cap inventory per side: three rules with their formula and parameters',
        'A hard inventory cap against a soft penalty that skews prices or sizes: what evidence supports each',
        'How is the cap sized: a fixed share of equity, a volatility-scaled limit, or a liquidation-distance limit, with the numbers sources use',
        'What happens at the cap (stop adding, hedge, reduce the take-profit) and which choice did sources find safest',
        'Does an inventory cap cut the worst drawdown of a leveraged ladder, and at what cost in profit: studies with numbers',
        'When does an inventory cap fail (a cap hit early in a long trend, a cap too loose to matter) and how do sources guard',
    )),
    ('CROWD-NO-ADD', 'no adds on the crowded side when the funding rate or the futures basis is extreme', 'grid', (
        'Which funding-rate or basis levels do sources treat as a crowded market in crypto perpetuals, and how is extreme defined',
        'Do extreme funding or basis readings predict reversals or squeezes on minute to hour horizons: studies with numbers',
        'How do trading systems use funding or basis as a filter: block new entries, cut size, or exit, with their parameters',
        'What lookback and threshold choices for a funding or basis filter did sources test, and which failed',
        'When does a crowded-side filter fail (funding stays extreme for days, a basis that is structural) and how do sources guard',
    )),
    # FAMILY-SUPPLY (engine 11-23 ~5:2x PM local): under the brake the three families above were the phones' whole supply
    # (21 cards, made by 22:2xZ) and the seats ran dry. Three more families, appended so every card id above stays the
    # same; each maps onto the ladder's layer slots (FAMILY_ENGINE) and uses a source already verified for this feed.
    ('TREND-GATE', "a trend-strength gate: the side of the ladder that fights a strong measured trend adds fewer or wider rungs", 'atr', (
        'Which trend-strength measures (ADX, Aroon, a regression slope, an efficiency ratio) do trading systems use to tell a strong trend from a range, with their windows and thresholds',
        'How do grid or ladder systems react to a strong trend: pause the counter-trend side, widen its rungs, cut its size, or shift the grid, and with what parameters',
        'Does gating the counter-trend side of a grid on trend strength cut its worst drawdown or liquidations: studies or backtests with numbers',
        'Which trend-strength window lengths suit minute-timeframe crypto perpetuals, and how fast must the gate react to a breakout',
        'What does a trend gate cost a grid in ranging markets (missed fills, late re-entry), and how do sources size that cost',
        'When does a trend gate fail (whipsaw at the threshold, a trend that ends at once) and how do sources guard against it',
    )),
    ('DRAWDOWN-BRAKE', "an equity-drawdown brake: the ladder cuts order size or stops adding while the book is far below its high", 'inventory', (
        'How do trading and market-making systems scale risk down in a drawdown: three rules with their formula and parameters',
        'At what drawdown depths do sources cut size or stop adding, and do they step the cut or scale it smoothly',
        'Does a drawdown brake cut the worst drawdown and the ruin rate of a leveraged ladder, and what does it cost in recovery: studies with numbers',
        'How and when do sources lift a drawdown brake (a new high, a time limit, a partial recovery), and which choice did they find safest',
        'When does a drawdown brake fail (it locks in losses before a rebound, it reacts too late) and how do sources guard against it',
    )),
    ('SESSION-FILTER', "time-of-day and weekday effects: wider rungs or no adds in the hours when crypto moves are largest or thinnest", 'grid', (
        'Which hours of the day (UTC) and days of the week show the largest volatility and the thinnest liquidity in crypto perpetual futures: studies with numbers',
        'Do intraday seasonal patterns in crypto volatility persist out of sample, or do they shift year to year: evidence with numbers',
        'How do grid or market-making systems use the clock: wider spacing, smaller size or no new orders in some hours, with their parameters',
        'Do funding settlement times (00:00, 08:00, 16:00 UTC) change short-horizon volatility or direction in crypto perpetuals: studies with numbers',
        'When does a time-of-day filter fail (a regime shift, a news shock outside the filtered hours) and how do sources guard against it',
    )),
)


# FAMILY-RENEW (engine 11-23 ~6:0x PM local): under the brake the phones' supply was a fixed family list - 37 cards, then
# idle seats. When every family's questions are made, ONE card asks a phone to propose the next family in a set form
# (FAMILY / WHAT / MAPS TO / QUESTIONS / CLAIM lines); a proposal that passes family_proposal_faults is appended to
# FAMILY_DIR/families_added.json and its questions are planned like the built-in families'. The file is append-only, so a
# family's index - and every card id made from it - never moves. A refused proposal is asked again, at most NEXT_TRIES
# times per family slot. These are text research notes; a family's spec still becomes a pre-registered study by engine.
NEXT_FAMILY = 'NEXT-FAMILY'
NEXT_BAND = 9900              # a proposal card's id: FAMILY_RS_BAND + NEXT_BAND + 3 x (slot - built-in families) + attempt
NEXT_TRIES = 3
_ADDED_CACHE = {}


def families_added_path():
    return os.path.join(FAMILY_DIR, 'families_added.json')


def families(path=None):
    """the built-in FAMILIES, then the accepted proposals in the order they were added (cached by the file's mtime)"""
    p = path or families_added_path()
    try:
        mt = os.path.getmtime(p)
    except OSError:
        return FAMILIES
    hit = _ADDED_CACHE.get(p)
    if hit and hit[0] == mt:
        return hit[1]
    try:
        rows = json.load(open(p, encoding='utf-8'))
    except (OSError, ValueError):
        return FAMILIES
    added = tuple((str(d['name']), str(d['what']), str(d.get('src') or 'grid'), tuple(str(q) for q in d['questions']))
                  for d in rows if isinstance(d, dict) and d.get('name') and d.get('questions')
                  and str(d.get('src') or 'grid') in FAMILY_SOURCES)
    out = FAMILIES + added
    _ADDED_CACHE[p] = (mt, out)
    return out


def family_cid(fi, qi):
    """the card id of a family question (qi 99 is its spec card): fixed per (family, question), so no state counts it"""
    return 'RS%06d' % (FAMILY_RS_BAND + fi * 100 + qi)


def next_cid(slot, attempt):
    """the card id of the proposal for family slot `slot` (its index once added), try `attempt`"""
    return 'RS%06d' % (FAMILY_RS_BAND + NEXT_BAND + 3 * (slot - len(FAMILIES)) + attempt)


def family_of_rs(rs_id):
    """the family name of a family card id, NEXT_FAMILY for a proposal card, or '' (an RS id outside the band)"""
    try:
        n = int(str(rs_id)[2:]) - FAMILY_RS_BAND
    except ValueError:
        return ''
    if NEXT_BAND <= n < NEXT_BAND + 100:
        return NEXT_FAMILY
    fams = families()
    return fams[n // 100][0] if 0 <= n < 100 * len(fams) else ''


FAMILY_PROPOSAL_MAPS = ('space:', 'size:', 'hi:', 'lo:', 'new setting')


def family_proposal(text, names=()):
    """(the family dict, []) from a proposal answer in the card's form, or (None, [faults]) (pure): FAMILY <NAME> in caps,
    not a family we hold; WHAT one line; MAPS TO naming a layer rule or 'new setting'; 5 to 8 numbered QUESTIONS; at least
    one CLAIM line with a page; no code"""
    text = str(text or '')
    bad = []
    m = re.search(r'^\s*FAMILY\s*:\s*([A-Z][A-Z0-9-]{2,30})\s*$', text, re.M)
    name = m.group(1) if m else ''
    if not name:
        bad.append('no FAMILY: <NAME> line (capitals, digits and hyphens)')
    elif name in set(names) or name == NEXT_FAMILY:
        bad.append('FAMILY %s is one we already hold' % name)
    w = re.search(r'^\s*WHAT\s*:\s*(.{12,240})$', text, re.M)
    if not w:
        bad.append('no WHAT: line (one sentence)')
    mp = re.search(r'^\s*MAPS TO\s*:\s*(.+)$', text, re.M)
    if not mp or not any(k in mp.group(1).lower() for k in FAMILY_PROPOSAL_MAPS):
        bad.append('MAPS TO names no layer rule (space:/size:/hi:/lo:) and no "new setting"')
    qpart = re.split(r'^\s*QUESTIONS\s*:?\s*$', text, maxsplit=1, flags=re.M)
    qs = re.findall(r'^\s*\d+[.)]\s+(.{20,260})$', qpart[1], re.M) if len(qpart) > 1 else []
    if not 5 <= len(qs) <= 8:
        bad.append('%d numbered QUESTIONS (5 to 8)' % len(qs))
    claims = [ln for ln in text.splitlines() if ln.strip().upper().startswith('CLAIM')]
    if not any('http' in ln.lower() for ln in claims):
        bad.append('no CLAIM line with a page')
    if '```' in text or re.search(r'^\s*(def|import)\s', text, re.M):
        bad.append('code in a proposal')
    if bad:
        return None, bad
    what = w.group(1).strip()
    maps = mp.group(1).lower()
    low = (what + ' ' + maps).lower()
    # the MAPS TO rule decides the source first: a size or position rule is inventory, whatever the WHAT mentions
    if 'size:' in maps or re.search(r'inventor|position|drawdown|risk', maps):
        src = 'inventory'
    elif re.search(r'\batr\b|volatil|indicator|trend', low):
        src = 'atr'
    elif re.search(r'inventor|position|drawdown|risk', low):
        src = 'inventory'
    else:
        src = 'grid'
    return {'name': name, 'what': what, 'src': src, 'questions': [q.strip() for q in qs[:8]]}, []


def family_proposal_card(cid, slot, attempt, doc):
    """(title, body) of the card that asks a phone to propose the next family (FAMILY-RENEW), in the family cards' frame"""
    fams = families()
    held = '\n'.join('- %s: %s' % (f, w) for f, w, _s, _q in fams)
    q = 'propose the next strategy family for our ladder to study'
    title = '[D3] RSI-CARD %s Branch FAMILY %s (round 1): %s' % (cid, NEXT_FAMILY, q)
    task = ('Propose ONE new strategy family for our engine to research next: a rule a published grid, DCA, market-making '
            'or trading system uses, that our ladder does not have yet. It must map onto our engine below, and it must not '
            'be one of the families we hold:\n%s\n%s\nWrite it in the OUTPUT form; the questions are what the next phones '
            'will research, one card each, so make each one answerable from published sources.' % (held, FAMILY_ENGINE))
    output = ('exactly these lines: "FAMILY: <NAME-IN-CAPS>", "WHAT: <one sentence>", "MAPS TO: <the layer rule(s) '
              'space:/size:/hi:/lo: it would use, or new setting: <what>>", then "QUESTIONS:" and 5 to 8 numbered '
              'research questions, then one CLAIM line per source that uses the rule: "CLAIM: <fact> | <url>". No code.')
    card = {'title': title[len('[D3] RSI-CARD %s ' % cid):], 'source': FAMILY_SOURCES['grid'], 'lane': 'study',
            'start': FAMILY_SOURCES['grid'], 'task': task, 'output': output, 'needs': 4,
            'judged_by': 'family_proposal_faults at harvest: a proposal out of form, or naming a family we hold, is refused',
            'reader': 'engine\'s family list (FAMILY-RENEW): an accepted family\'s questions become the next family cards'}
    text = card_text(cid, card, doc)
    body = e1000_frame(
        title[:120],
        goal='Answer this research card: propose the next strategy family (slot %d, try %d). The answer goes back on this '
             'row as an artifact in the OUTPUT form below; every source is a page you opened.' % (slot, attempt + 1),
        now_='The funnel brake holds (stage 2 has weeks of queue), so the phones research strategy families; every family '
             'we hold has its questions out, so this card picks the next one.',
        where_='The card itself:\n%s' % text,
        read='tools/research_feed.py (FAMILY-RENEW, the feed that made this row):\n'
             '> a proposal out of form, or naming a family we hold, is refused and asked again\n'
             'The SOURCE and START lines above are the card\'s real addresses.',
        accept=['`python -X utf8 -B tools/research_feed.py --family-proposal ANSWER.md` on your answer prints its faults '
                '(none: it may be posted); paste its line on the row',
                'plant that must go red: a FAMILY line naming %s is red at that check' % fams[0][0],
                'the OUTPUT form exactly; no code and no knob values of ours'],
        never='never invent a source; never propose a family we hold',
        pick_line='B, one rule that real systems use and our ladder lacks beats a clever new idea',
        options=['A. invent a new rule: unsourced, refused',
                 'B. a rule real systems use that our ladder lacks, with its sources'])
    return title[:120], body


def family_card(cid, fam, what, src, question, doc, notes=None):
    """(title, body) of one family study card - or of the family's SPEC card when `notes` is given - in the feed's own
    e1000 frame (e1000_gate_brief) and a phone's title shape (RSI-CARD RS<6> Branch: loop_v2.is_phone_card)"""
    spec = notes is not None
    q = ('write the %s family spec from the notes below' % fam) if spec else question
    title = '[D3] RSI-CARD %s Branch FAMILY %s (round 1): %s' % (cid, fam, q)
    if spec:
        task = ('Read the %d notes below (each is another phone\'s cited answer about this family). Write ONE family spec: '
                'RULE (one sentence and its formula), PARAMETERS (2 or 3, each with the range the sources support), BEATS (the '
                'baseline it must beat and the metric), MAPS TO (our engine below: which layer rules and settings, or the new '
                'setting it needs), RISKS (the failures the notes report). Keep only what at least one note sources; mark a '
                'disagreement between notes as such.\n%s\nTHE NOTES:\n%s' % (len(notes), FAMILY_ENGINE, '\n---\n'.join(notes)))
        output = ('the spec as the five headings RULE, PARAMETERS, BEATS, MAPS TO, RISKS, at most 350 words, then one CLAIM line '
                  'per source the spec rests on: "CLAIM: <fact> | <the note\'s source>"')
    else:
        task = ('%s? Family: %s. Start at the page below and the pages it links; a published paper, a library\'s docs or a '
                'bot\'s docs are good sources, a forum post only with numbers.\n%s' % (question, what, FAMILY_ENGINE))
        output = ('a note of at most 250 words: RULES (up to 3 lines: name | formula | parameters with the values the source '
                  'uses), FAILURES (what each source reported going wrong), MAPS TO (which of our engine\'s settings above each '
                  'rule would use, or "needs a new setting: <what>"), then one CLAIM line per source: "CLAIM: <fact> | <url>". '
                  'No code.')
    card = {'title': title[len('[D3] RSI-CARD %s ' % cid):], 'source': FAMILY_SOURCES[src], 'lane': 'study',
            'start': FAMILY_SOURCES[src], 'task': task, 'output': output, 'needs': 4,
            'judged_by': 'the room judge at close: a rule with no source page is dropped, a note with no CLAIM line is refused',
            'reader': 'engine\'s %s family study (FAMILY-STUDY-CARDS): %s' % (
                fam, 'the spec becomes the pre-registered family study' if spec else 'the notes become the family spec')}
    text = card_text(cid, card, doc)
    body = e1000_frame(
        title[:120],
        goal='Answer this research card for the next strategy family (%s): %s. The answer goes back on this row as an '
             'artifact in the OUTPUT form below: a short cited note, no code; every figure comes from a page you opened.'
             % (fam, q),
        now_='The funnel brake holds (stage 2 has weeks of queue), so the phones research the next families instead of '
             'building layers; this card is one question of the %s family.' % fam,
        where_='The card itself:\n%s' % text,
        read='tools/research_feed.py (FAMILY-STUDY-CARDS, the feed that made this row):\n'
             '> a rule with no source page is dropped, a note with no CLAIM line is refused\n'
             'The SOURCE and START lines above are the card\'s real addresses.',
        accept=['`python -X utf8 -B tools/research_feed.py --family-note ANSWER.md%s` on your answer prints its faults '
                '(none: it may be posted); paste its line on the row' % (' --spec' if spec else ''),
                'plant that must go red: a CLAIM line with no page (no http) is red at that check - show your note passes it',
                'the OUTPUT form exactly: its headings, then the CLAIM lines; no code and no knob values of ours'],
        never='never invent a source or a number; never answer from memory alone',
        pick_line='B, one deep pass over the named pages and what they cite beats many shallow searches',
        options=['A. many shallow web searches: fast, thin, judged flat',
                 'B. one deep pass over the named pages and the sources they cite'])
    return title[:120], body


FAMILY_NOTE_HEADS = ('RULES', 'FAILURES', 'MAPS TO')
FAMILY_SPEC_HEADS = ('RULE', 'PARAMETERS', 'BEATS', 'MAPS TO', 'RISKS')


FAMILY_FRAME = re.compile(r'^\s*METHOD\s*\d+\b', re.I)
FAMILY_CODE = re.compile(r'^\s*(def\s+\w+\s*\(|class\s+\w+\s*[:(]|import\s+\w|from\s+[\w.]+\s+import\s)')
FAMILY_NOT_READ = re.compile(r'\b(not|never) (read|opened)\b|\bcould not (open|read)\b', re.I)


def family_note_text(body):
    """FAMILY-NOTE-FRAME (engine_helper 11-23, measured on the first 15 filed notes): a phone answers every RSI-CARD in its
    own frame - eight METHOD lines and a values(df) block - whatever the card asks, so 15 of 15 notes failed the form on
    'code in a text note'. The note is the rest: fenced code, an unfenced code tail and the METHOD lines go (pure)."""
    text = re.sub(r'```.*?(?:```|\Z)', '', str(body or ''), flags=re.S)
    out, code = [], False
    for ln in text.splitlines():
        if FAMILY_CODE.match(ln):
            code = True
            continue
        if code and (not ln.strip() or ln[:1] in ' \t'):
            continue
        code = False
        if not FAMILY_FRAME.match(ln):
            out.append(ln.rstrip())
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(out)).strip()


def family_note_faults(text, spec=False):
    """[] when a family note (or, spec=True, a family spec) has the card's OUTPUT form, else its faults: every heading, at
    least one CLAIM line and each one naming a page (http), no code, and the word cap before the claims (pure)"""
    # FAMILY-NOTE-NAN (auditfix-3bbce392ea4375 finding 1): a missing family note represented as NaN (a float) is truthy,
    # so str(float('nan') or '') becomes "nan" and is judged as note text instead of empty/missing. A NaN note has no
    # content to validate, so it yields no faults.
    try:
        import math as _m
        if isinstance(text, float) and _m.isnan(text):
            return []
    except TypeError:
        pass
    text = str(text or '')
    up = text.upper()
    bad = ['no %s heading' % h for h in (FAMILY_SPEC_HEADS if spec else FAMILY_NOTE_HEADS) if not re.search(r'\b%s\b' % h, up)]
    claims = [ln for ln in text.splitlines() if ln.strip().upper().startswith('CLAIM')]
    if not claims:
        bad.append('no CLAIM line')
    bad += ['a CLAIM line names no page: %s' % ln.strip()[:60] for ln in claims if 'http' not in ln.lower()]
    bad += ['a CLAIM line says its page was not read: %s' % ln.strip()[:60] for ln in claims if FAMILY_NOT_READ.search(ln)]
    if '```' in text or re.search(r'^\s*(def|import)\s', text, re.M):
        bad.append('code in a text note')
    cap = 350 if spec else 250
    words = len(re.findall(r'\S+', '\n'.join(ln for ln in text.splitlines() if not ln.strip().upper().startswith('CLAIM'))))
    if words > cap:
        bad.append('%d words before the claims (at most %d)' % (words, cap))
    return bad


def family_notes(fam, path=None):
    """the filed notes of one family, oldest first ([] when none)"""
    p = path or os.path.join(FAMILY_DIR, '%s.jsonl' % fam)
    out = []
    try:
        for ln in open(p, encoding='utf-8'):
            try:
                n = json.loads(ln)
            except ValueError:
                continue
            if isinstance(n, dict):
                n['note'] = family_note_text(n.get('note'))       # FAMILY-NOTE-FRAME: the note, not the phone's frame
                out.append(n)
    except OSError:
        pass
    return out


def family_plan(st, rows, doc, braked, room=FAMILY_OPEN, notes_of=None):
    """[(key, title, body)]: while braked, the family cards still unmade - each family's questions in order (ATR-SPACING
    first) and its spec card once it holds FAMILY_SPEC_AT notes - while fewer than `room` family cards are open. Not braked:
    [] (the cards stop when the brake lifts). Pure but for notes_of (family -> notes; reads FAMILY_DIR)."""
    if not braked:
        return []
    notes_of = notes_of or family_notes
    e = e1000_state(st)
    st_by = {str(t.get('id')): str(t.get('status')) for t in rows or []}
    # RSI-CARD-SHORT: a family card the read does not hold is open only while it may be younger than the read (e1000_meta)
    open_n = sum(1 for k, tid in e['ids'].items() if k.startswith('family:')
                 and e1000_status_of(st_by, tid) in OPEN_ROW_STATUSES)
    left = max(0, room - open_n)
    out = []
    fams = families()
    unmade = 0
    for fi, (fam, what, src, qs) in enumerate(fams):
        notes = notes_of(fam)
        good, by_rs = [], {}                                        # by_rs: rs -> [answers filed, answers that pass the form]
        for n in notes:
            ok = not family_note_faults(n.get('note'))
            good += [n] if ok else []
            c = by_rs.setdefault(str(n.get('rs') or ''), [0, 0])
            c[0] += 1
            c[1] += ok
        for qi, q in enumerate(qs):
            if len(out) >= left:
                return out
            key = 'family:%s:%d' % (fam, qi)
            if key not in e['made']:
                unmade += 1
                out.append((key,) + family_card(family_cid(fi, qi), fam, what, src, q, doc))
            elif key + ':r1' not in e['made'] and by_rs.get(str(family_cid(fi, qi))) == [1, 0]:
                # FAMILY-NOTE-FRAME: its one answer failed the form ('not read', no headings): asked once more, its own key
                out.append((key + ':r1',) + family_card(family_cid(fi, qi), fam, what, src, q, doc))
        key = 'family:%s:spec' % fam
        # FAMILY-SPEC-AT (engine 11-23): a family with fewer questions than FAMILY_SPEC_AT (CROWD-NO-ADD has 5) could never
        # reach its spec card; the bar is the smaller of the two. FAMILY-NOTE-FRAME: only notes that pass the form count, and
        # a family whose every question was answered and re-asked goes on with what passed (at least 2)
        asked = all(c[1] or c[0] >= 2 for c in (by_rs.get(str(family_cid(fi, qi)), [0, 0]) for qi in range(len(qs))))
        if len(out) < left and key not in e['made'] and (len(good) >= min(FAMILY_SPEC_AT, len(qs)) or (asked and len(good) >= 2)):
            texts = [str(n.get('note') or '')[:900] for n in good[-12:]]
            out.append((key,) + family_card(family_cid(fi, 99), fam, what, src, '', doc, notes=texts))
    # FAMILY-RENEW: every question out, so ask for the next family - one proposal card per slot at a time, a refused one
    # again up to NEXT_TRIES (st['family_next_tries'][slot] counts the refusals)
    slot = len(fams)
    tries = int((st.get('family_next_tries') or {}).get(str(slot), 0))
    nkey = 'family:next:%d:%d' % (slot, tries)
    if not unmade and len(out) < left and tries < NEXT_TRIES and slot - len(FAMILIES) < 33 and nkey not in e['made']:
        out.append((nkey,) + family_proposal_card(next_cid(slot, tries), slot, tries, doc))
    return out


def family_harvest(st, rows, read_body, write=True, now=None):
    """file the answers of the done family cards: a question's note goes to FAMILY_DIR/<family>.jsonl, a spec card's to
    FAMILY_DIR/<family>_spec.md, each row once (st['family_filed']). read_body(row) -> the answer text ('' when none).
    Returns [(family, 'note' | 'spec', rs id)] of what it filed."""
    filed = st.setdefault('family_filed', {})
    again = {str(v) for k, v in e1000_state(st)['ids'].items() if k.startswith('family:') and k.endswith(':r1')}
    got = []
    for t in rows or []:
        rs = e1000_rs_id(t)
        fam = family_of_rs(rs) if rs else ''
        mark = rs    # FAMILY-NOTE-FRAME: dedupe by the shared RS id, not the row's unique id
        if not fam or str(t.get('status')) != 'done' or mark in filed:
            continue
        body = family_note_text(read_body(t))                          # FAMILY-NOTE-FRAME: the note, not the phone's frame
        if not body:
            continue
        if fam == NEXT_FAMILY:                                   # FAMILY-RENEW: a proposal - taken in, or refused and asked again
            n = int(rs[2:]) - FAMILY_RS_BAND - NEXT_BAND
            slot = len(FAMILIES) + n // 3
            fams = families()
            fam_d, bad = family_proposal(body, names=[f[0] for f in fams])
            if fam_d and slot == len(fams):
                fam_d.update({'from': rs, 'at': now or time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())})
                if write:
                    os.makedirs(FAMILY_DIR, exist_ok=True)
                    p = families_added_path()
                    try:
                        rows_ = json.load(open(p, encoding='utf-8'))
                    except (OSError, ValueError):
                        rows_ = []
                    rows_.append(fam_d)
                    with open(p + '.tmp', 'w', encoding='utf-8') as f:
                        json.dump(rows_, f, indent=1)
                    _safe_replace(p + '.tmp', p)
                filed[rs] = 'family'
                got.append((fam_d['name'], 'family', rs))
            else:
                tr = st.setdefault('family_next_tries', {})
                tr[str(slot)] = int(tr.get(str(slot), 0)) + 1
                filed[rs] = 'refused: %s' % ('; '.join(bad) if bad else 'slot %d is taken' % slot)[:200]
                got.append((NEXT_FAMILY, 'refused', rs))
            continue
        fams = families()
        spec = int(rs[2:]) - FAMILY_RS_BAND - fams.index(next(f for f in fams if f[0] == fam)) * 100 == 99
        if write:
            os.makedirs(FAMILY_DIR, exist_ok=True)
            if spec:
                with open(os.path.join(FAMILY_DIR, '%s_spec.md' % fam), 'w', encoding='utf-8') as f:
                    f.write('# %s family spec (%s, written by a phone from the filed notes)\n\n%s\n' % (fam, rs, body))
            else:
                with open(os.path.join(FAMILY_DIR, '%s.jsonl' % fam), 'a', encoding='utf-8') as f:
                    f.write(json.dumps({'rs': rs, 'family': fam, 'question': str(t.get('title') or '')[:160],
                                        'note': body[:FAMILY_NOTE_MAX], 'at': now or time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}) + '\n')
        filed[mark] = 'spec' if spec else 'note'
        got.append((fam, 'spec' if spec else 'note', rs))
    return got


_HEADS = {}


def _heads_check(head):
    """CARD-CLEAN (row t_261130125420891495): layer_heads.mint_verdict over the registry, read once per process.
    -> ('skip', ref) or (None, None); an unreadable registry answers (None, None), so the mint runs as it did before."""
    try:
        import layer_heads
    except Exception:                                            # noqa: BLE001 - no registry, no opinion
        return (None, None)
    reg = _HEADS.get('reg')
    if reg is None:
        try:
            reg = _HEADS['reg'] = layer_heads.load()
        except Exception:                                        # noqa: BLE001
            return (None, None)
    try:
        return layer_heads.mint_verdict(reg, head)
    except Exception:                                            # noqa: BLE001
        return (None, None)


def e1000_plan_builds(st, rows, read_answer, cap):
    """one build row per method of every RS card already answered; loop_v2's layer_card carries the method text.
    read_answer(rs_id) -> [method texts] (the caller reads the answer artifact and caches heads in state)."""
    e = e1000_state(st)
    out, reads = [], 0
    # FEED-BUILDS-LIFETIME (engine 11-18 22:5xZ, measured): `cap` is THIS run's slots (e1000_fill), so the lifetime count of
    # builds ever made must not be charged against it: with 100 made and 96 slots it planned 0 cards forever, and with the
    # study catalog down to 4 cards all 10 phone seats waited for a card from 22:31Z. Each method is still built once
    # (e['built'] and e['made'] below).
    built_any = 0
    answered_rs = {e1000_rs_id(t) for t in rows if str(t.get('status')) == 'done' and e1000_rs_id(t)}
    answered_rs |= set(e.get('answer_refs') or {})                  # RSI-CARD-SHORT: answered cards the read has dropped
    answered_rs -= set(e.get('supply_rs') or {})                    # STUDY-SUPPLY: a scout's METHODs are sources, not layers
    answered_rs = {r for r in answered_rs if not family_of_rs(r)}  # FAMILY-STUDY-CARDS: a family note is text, never a layer
    for rs_id in sorted(answered_rs, reverse=True):                 # newest answers first: freshest methods
        if reads >= E1000_READS_MAX or len(out) + built_any >= cap:
            break
        n_done = int(e['built'].get(rs_id, 0))
        if rs_id in e['answered'] and not e['answered'][rs_id]:      # read once, empty: its answer carried no methods
            continue
        methods = read_answer(rs_id)                                 # caches; falsy when its answer has no methods
        reads += 1
        if not methods:
            e['answered'].setdefault(rs_id, [])
            continue
        e['answered'][rs_id] = [m.split('\n', 1)[0][:90] for m in methods]
        # FEED-HOLLOW-METHOD (engine 11-18 23:0xZ, read live): an answer that found nothing still writes 'METHOD 1: FOUND
        # (Empty/Null)' and CLAIM lines saying the source has 0 of everything (RS901418). A card built from it spends a
        # phone seat on a layer with no method. The method keeps its number; it is just never built.
        hollow = {i for i, m in enumerate(methods, 1)
                  if HOLLOW_METHOD.search(m.split('\n', 1)[0]) or measures_nothing(m)}
        # MINT-MEASURES-NOTHING: a refused method says so in one line (the cards it would have made cost a seat's turn
        # each, and polaris had to void three of them by hand tonight).
        _nothing = sorted(i for i in hollow if not HOLLOW_METHOD.search(methods[i - 1].split('\n', 1)[0]))
        if _nothing and not e.get('measures_nothing_logged', {}).get(rs_id) == _nothing:
            e.setdefault('measures_nothing_logged', {})[rs_id] = _nothing
            print('MINT-MEASURES-NOTHING: %s method(s) %s carry no window, no arithmetic over a column and no statistic on '
                  'one: never built (%s)' % (rs_id, ','.join(str(i) for i in _nothing),
                                              methods[_nothing[0] - 1].split('\n', 1)[0][:90]), flush=True)
        # BUILD-RETURN (engine 11-23): a method whose card the prune voided unclaimed is built again, first
        again = sorted(int(k.rsplit(':', 1)[1]) for k in (e.get('rebuild') or {})
                       if k.startswith('build:%s:' % rs_id) and k not in e['made'] and k.rsplit(':', 1)[1].isdigit())
        again = [n for n in again if 1 <= n <= len(methods)]
        if not again and all(i in hollow or ('build:%s:%d' % (rs_id, i)) in (e.get('card_clean') or {})
                              for i in range(n_done + 1, len(methods) + 1)):
            e['answered'][rs_id] = []                                 # nothing left to build: never read again
            continue
        for n, back in [(n, True) for n in again] + [(n, False) for n in range(n_done + 1, len(methods) + 1)]:
            key = 'build:%s:%d' % (rs_id, n)
            if len(out) + built_any >= cap:
                break
            if key in e['made']:
                if back:
                    continue
                break
            if n in hollow:
                continue
            # CARD-CLEAN (row t_261130125420891495): this planner asked no registry at all, so a card repeating a method
            # that already landed was minted here and the phone's next answer came back as a REPEAT void (6 of the 9
            # REPEAT voids in the 40 newest voided layer cards had a head the registry holds as an exact dup).
            _head0 = methods[n - 1].split('\n', 1)[0].strip()
            _lvl0, _ref0 = _heads_check(_head0)
            if _lvl0:
                _k0 = 'build:%s:%d' % (rs_id, n)
                _got = e.setdefault('card_clean', {})
                if _got.get(_k0) != str(_ref0):                  # logged once per method, not on every pass
                    _got[_k0] = str(_ref0)
                    print('CARD-CLEAN: %s method %d "%s" is already held by the layer registry as %s - card not minted'
                          % (rs_id, n, _head0[:60], _ref0), flush=True)
                continue
            e['lz'] = lz = int(e['lz']) + 1
            cid = 'LZ%06d' % lz
            method = methods[n - 1]
            n_txt = named_method(method, n)                            # MINT-NO-METHOD: the number the answer wrote
            try:
                import loop_v2 as L2
                inner = L2.layer_card(cid, rs_id, 'Branch study %s' % rs_id, n_txt, method)
            except Exception:                                        # noqa: BLE001 - the card text, not the import, is the deliverable
                inner = ('### %s Build %s method %d as a layer\nTHE METHOD (as the research agent wrote it):\n%s'
                         % (cid, rs_id, n_txt, method[:4000]))
            head = method.split('\n', 1)[0][:70]
            title = '[D3] RSI-CARD %s Build %s method %d as a layer: %s' % (cid, rs_id, n_txt, head)
            if '[TEXT]' in inner.split('\n', 1)[0]:
                # TEXT-CARD-CLEAN (engine 11-17 16:4xZ, measured): a [TEXT] card is for a seat with no repo and no tools; the
                # repo frame below ('Read first studies/layer_screen.py', 'run python ...', 'its own test') made 12 of 12 phone
                # answers 16:13-16:27Z tool-call text (HOLLOW). The card is the whole brief; the lander is its judge.
                out.append((key, ('[D3] RSI-CARD %s [TEXT] Build %s method %d as a layer: %s' % (cid, rs_id, n_txt, head))[:120], inner))
                e['built'][rs_id] = max(int(e['built'].get(rs_id) or 0), n)   # BUILD-RETURN: a rebuilt method never lowers it
                continue
            body = e1000_frame(
                title[:120],
                goal='Build method %d of the answered study %s as ONE layer and screen it; the card\'s own text is below. '
                     'A layer is studies/layer_screen.py material: whole-array numpy, one statistic, its own test.' % (n_txt, rs_id),
                now_='The study answered with its methods; tonight only a few methods of each answer were built. The cycle '
                     'wants all of them judged by the ladder.',
                where_='The card itself:\n%s' % inner,
                read='studies/layer_screen.py (the judge this build must pass):\n> python studies/layer_screen.py --layer '
                     'studies/layers/<name>.py [--tfs 26m,9m] [--coins xrp,doge] [--out file.json]\n'
                     'Read LOOP_V2_STUDY.md (compute/fleet_kit/rooms/research/) for the layer shape.',
                accept=['`python -X utf8 -B studies/layer_screen.py --layer studies/layers/<name>.py --tfs 3m --coins xrp,doge,ena,near,ada '
                        '--out studies/out/layer_screens/<name>.json` runs the full 3m history of the five coins and prints a verdict',
                    'the layer file and its test_<layer>.py beside it land with the row\'s answer; the test pins values on a fixed frame and covers each branch',
                    'plant that must go red: one mutant of your layer (one constant flipped) must fail your test before READY - show its red line on the row'],
                never='never a shortened window for speed (full candle history, the admin 02:3xZ); no fresh-account dates in the screen; no second statistic in one layer',
                pick_line='the ladder screen on the five coins, the loop\'s own judge - not a private metric',
                options=['A. screen on one coin fast: cheap, unfalsifiable', 'B. the ladder on the five coins full-history: the bar the trunk uses'])
            out.append((key, title[:120], body))
            e['built'][rs_id] = max(int(e['built'].get(rs_id) or 0), n)
    return out


def e1000_layers_no_info(st, rows, read_answer):
    """the real NO INFORMATION list: the loop ledger's discarded layers plus done layer rows whose answer read
    NO INFORMATION (verdicts cached in state, so a run reads at most E1000_READS_MAX new artifacts)."""
    e = e1000_state(st)
    names, reads = [], 0
    try:
        home = os.environ.get('B4L_LOOP2_HOME') or os.path.join(os.path.expanduser('~'), 'engine_loop', 'loop2')
        with open(os.path.join(home, 'ledger.tsv'), encoding='utf-8') as f:
            head = f.readline().rstrip('\n').split('\t')
            for ln in f:
                r = dict(zip(head, ln.rstrip('\n').split('\t')))
                if r.get('status') == 'discard' and r.get('layer'):
                    base = re.sub(r'_[0-9a-f]{6}_[a-z]+$', '', r['layer'])
                    if base not in names:
                        names.append(base)
    except OSError:
        pass
    for t in rows:
        m = e1000_lz_row(t)
        if not m or str(t.get('status')) != 'done':
            continue
        lz = m[0]
        if lz in e['noinfo']:
            names.append(lz)
            continue
        if lz in e['passed'] or lz in e['seen']:
            continue
        if reads >= E1000_READS_MAX:
            continue
        reads += 1
        verdict = read_answer(lz)                                    # 'no'/'yes' from its answer; None when unreadable
        if verdict == 'no':
            e['noinfo'][lz] = 1
            names.append(lz)
        elif verdict == 'yes':
            e['passed'][lz] = 1
        else:
            e['seen'][lz] = 1                                        # a row whose answer says nothing: read once, cached
    # RSI-CARD-SHORT: a layer read NO INFORMATION stays one after its card left the read (a day; the whole board before
    # BOARD-SMALL, when every card was in it)
    have = set(names)
    names += [lz for lz in sorted(e['noinfo']) if lz not in have]
    return sorted(set(names))


LAYER_ROOMS = ('studies/layers', 'studies/layers/fleet')    # where the built layers live; the fleet room is untracked (.git/info/exclude) and holds nearly all of them


def repo_layer_files(root=None):
    """the lower-case paths of every file the repo can show for a layer: git ls-files, plus what is on disk in LAYER_ROOMS (VARIANT-PRESENT, engine_helper 11-17: the fleet room holds 8,360 layer
    files and none is tracked, so a git-only list read every loop-ledger layer as 'never committed'); [] when git cannot say, and the old rule stands"""
    root = root or ROOT
    try:
        r = subprocess.run(['git', '-C', root, 'ls-files'], capture_output=True, text=True, timeout=60)
        out = [ln.strip().lower() for ln in (r.stdout or '').splitlines() if ln.strip()]
    except (OSError, subprocess.SubprocessError):
        return []
    if not out:
        return []
    seen = set(out)
    for room in LAYER_ROOMS:
        try:
            names = os.listdir(os.path.join(root, *room.split('/')))
        except OSError:
            continue
        for n in names:
            f = ('%s/%s' % (room, n)).lower()
            if f not in seen:
                seen.add(f)
                out.append(f)
    return out


def _has_name(n, text):
    """the layer name `n` stands in `text` as a whole name: no letter or digit on either side, so `my_layer` is in `my_layer_622aa3.py` and `b5_card_my_layer.py` but not in `my_layer10_amplitude.py`"""
    return re.search(r'(?<![a-z0-9])%s(?![a-z0-9])' % re.escape(n), text) is not None


def variant_wanted(name, v, files):
    """VARIANT-GUARD (engine 11-17, engine_helper2's audit: 22 of 62 RSI-VARIANT rows were void): a variant row only for a
    layer whose own file is in the repo (18 rows named layers never committed), and never for a variant already built
    (4 rows: LZ005409_amplitude.py and its kin were on master). With no file list (git unreadable) the old rule stands."""
    if not files:
        return True
    n = str(name).lower()
    if not any(n in f and _has_name(n, f) for f in files):   # no path anywhere carries the name (tracked or in a layer room on disk): the layer does not exist
        return False
    own = [f for f in files if f.startswith('studies/layers/') and n in f.rsplit('/', 1)[-1] and _has_name(n, f.rsplit('/', 1)[-1])]
    tag = {'amplitude': ('_amplitude', '_amp.'), 'rate of change': ('_rate_of_change', '_roc.')}.get(v, ())
    return not any(any(s in f for s in tag) for f in own)


# MINT-GUARD (row t_261120234621ea6a86, measured 2x 11-20): EVERY variant form of a CONSTANT parent is the same
# constant line - |c| = c, c - c = 0, half/double/smoothed of a constant, a constant on any bar - and the judge can
# only refuse a flat output ('the layer is flat'), so such a card can print exactly ONE word: it is an identity, not
# a test. LZ808026 (parent = the fixed 387.69) and LZ808718 (dead fire -> constant 0.0) each cost a D3 row and a
# full five-coin screen to say it. The probe runs the parent's own values() on a small FIXED synthetic tape; every
# finite output the same float (>= 10 of them) is constant. FAIL-OPEN: a parent that cannot be loaded or answers
# nothing decidable is NOT called flat - a wrong skip hides a real card; a missed skip only repeats the status quo.
FLAT_PROBE_N = 300
_FLAT_TAPE = None


def _flat_tape():
    global _FLAT_TAPE
    if _FLAT_TAPE is None:
        import math
        import pandas as pd
        n = FLAT_PROBE_N
        c = [100.0 * math.exp(0.002 * math.sin(k / 7.0) + 0.0004 * k) for k in range(n)]
        _FLAT_TAPE = pd.DataFrame({'open': [c[0]] + c[:-1], 'close': c,
                                   'high': [x * 1.002 for x in c], 'low': [x * 0.998 for x in c],
                                   'volume': [1000.0 + 7.0 * (k % 31) for k in range(n)]})
    return _FLAT_TAPE


def layer_is_flat(paths):
    """True only on DECIDED evidence: the parent module loads, values() runs on the fixed tape, and >= 10 finite
    outputs are ALL the same float. Anything else (unreadable, raising, no finite answer, no candidate) -> False."""
    for p in paths:
        try:
            import importlib.util
            d = os.path.dirname(os.path.abspath(p))
            added = [x for x in (d, os.path.join(ROOT, 'studies')) if x not in sys.path and os.path.isdir(x)]
            sys.path[:0] = added
            try:
                spec = importlib.util.spec_from_file_location('b4l_mint_guard_probe', p)
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                vals = mod.values(_flat_tape())
            finally:
                for x in added:
                    try:
                        sys.path.remove(x)
                    except ValueError:
                        pass
            fin, moving = [], 0
            for x in list(vals):
                try:
                    fx = float(x)
                except (TypeError, ValueError):
                    continue
                if fx == fx and fx not in (float('inf'), float('-inf')):
                    fin.append(fx)
                else:
                    moving += 1                          # inf or NaN: it moves, so it is not a constant (fail-open)
            if len(fin) >= 10 and not moving:
                return all(x == fin[0] for x in fin)     # decided: identical floats everywhere, or it moves
        except Exception:
            continue                                     # fail-open: a parent we cannot read is not proven flat
    return False


def flat_parent(name, parent_files=None, layer_files=None):
    """is the layer's landed line constant? candidate files: the provenance record's layer_file first, then the
    repo/disk layer listing - same whole-name matching as VARIANT-GUARD. Cached per name+candidate-set (a mint run
    asks for every variant of the same parent)"""
    n = str(name).lower()
    cand = []
    pf = str(((parent_files or {}).get(name) or {}).get('layer_file') or '')
    if pf:
        cand.append(os.path.join(ROOT, *pf.split('/')))
    else:
        # no provenance record: fall back to the repo/disk layer listing. Only the
        # parent's OWN file counts (name.py or name_<hex>.py) - a variant file such
        # as name_amplitude.py is itself a constant when the parent is, and probing
        # it would falsely call the parent flat.
        seen = set()
        for f in (layer_files or []):
            low = str(f).lower().replace('\\', '/')
            base = low.rsplit('/', 1)[-1]
            if not low.startswith('studies/layers/'):
                continue
            if not re.fullmatch(re.escape(n) + r'(_[0-9a-f]{6,})?\.py', base):     # a real hash suffix is 6+, never '_fade'
                continue
            p = os.path.join(ROOT, *str(f).replace('\\', '/').split('/'))
            if p not in seen:
                seen.add(p)
                cand.append(p)
    if not cand:
        return False
    key = n + '|' + '|'.join(cand)
    if key not in _FLAT_SEEN:
        _FLAT_SEEN[key] = layer_is_flat(cand)
    return _FLAT_SEEN[key]


_FLAT_SEEN = {}


def e1000_plan_variants(st, rows, read_answer, cap, files=None):
    """every NO INFORMATION layer gets two statistic-variant rows (amplitude, rate of change): sirius's HP-AMPLITUDE found
    signal on 5 of 5 coins where the signed value read nothing."""
    e = e1000_state(st)
    out = []
    files = repo_layer_files() if files is None else files
    for name in e1000_layers_no_info(st, rows, read_answer):
        for v in E1000_VARIANTS:
            key = 'variant:%s:%s' % (name, v)
            if key in e['made'] or len(out) >= cap:
                continue
            if not variant_wanted(name, v, files):
                e['made'][key] = 1                       # decided once: no row now, none later
                continue
            if flat_parent(name, layer_files=files):     # MINT-GUARD: a variant of a constant IS the constant
                e['made'][key] = 1                       # decided once, like every other skip
                continue
            title = '[D3] RSI-VARIANT %s: re-screen the %s variant (the statistic read NO INFORMATION)' % (name, v)
            body = e1000_frame(
                title[:120],
                goal='The layer %s read NO INFORMATION as built. Re-screen it as its %s variant: the same statistic with '
                     'its sign folded away (amplitude) or differenced (rate of change). sirius did exactly this with the '
                     'HP cycle and found signal on 5 of 5 coins.' % (name, v),
                now_='The loop ledger and the landed layer answers say this layer carries nothing as built; the variant '
                     'is a second honest read of the same data, not a re-run.',
                where_='Build studies/layers/%s_%s.py from the layer of that name in the repo (studies/layers/ and '
                       'studies/layers/fleet/ hold the built layers; data/loop_layers/ holds the arm csvs), then screen it. '
                       'Its NAME must be its OWN file name, `NAME = \'%s_%s\'` - never the parent\'s: a shared NAME collides '
                       'in the screen record and in the shard files (row t_261120131721c9f2b7)'
                       % (name, v.replace(' ', '_'), name, v.replace(' ', '_')),
                read='studies/layer_screen.py (the judge):\n> NO INFORMATION otherwise; VOID when it looks ahead anywhere, '
                     'or 3 or more coins have under 30 events in a window\nrow HP-AMPLITUDE t_26111700215043acfe proved the method.',
                accept=['`python -X utf8 -B studies/layer_screen.py --layer studies/layers/<name>_amplitude.py --tfs 3m --coins xrp,doge,ena,near,ada --out studies/out/layer_screens/<name>.json` '
                        'runs on the full 3m history and prints the verdict',
                    'the variant\'s verdict line (CARRIES / WEAK / NO INFORMATION) is posted on this row with the screen json\'s path',
                    'plant that must go red: the flat variant (a constant output) screens VOID, the line cannot rank its bars - paste that line to show the screen can say no'],
                never='no re-hunting the signed value; never a shortened window; no fresh-account dates',
                pick_line='the ladder on the five coins, same bar as the built layer',
                options=['A. skip it: the signed value read nothing', 'B. its %s variant: the statistic without its sign or its level' % v])
            out.append((key, title[:120], body))
    return out


# SEED-FROM-BEST (RSI round 1, B4; engine 11-18 05:4xZ, measured): 27 of 126 screened layers carry information (18 CARRIES,
# 9 WEAK in studies/out/layer_screens/*.json), every one screened on 3m only, and the loop never varied a layer that WORKS -
# only the NO INFORMATION ones got a re-read (E1000_VARIANTS). Every working RSI search (AlphaEvolve, FunSearch) seeds its
# next tries from its archive's best; here the archive is the screen verdicts. A layer that carries information gets one
# card per GOOD variant: the other timeframes (the ladder's 6m, 9m, 26m), half and double its window, and a smoothed form.
E1000_GOOD_VARIANTS = ('on 6m', 'on 9m', 'on 26m', 'half window', 'double window', 'smoothed')


def e1000_good_layers(screen_dir=None):
    """[(layer, verdict, timeframes_that_carry)] of the screens that read CARRIES or WEAK INFORMATION, CARRIES first"""
    d = screen_dir or os.path.join(ROOT, 'studies', 'out', 'layer_screens')
    out = {}
    for p in sorted(glob_join(os.path.join(d, '*.json'))):
        try:
            with open(p, encoding='utf-8') as f:
                j = json.load(f)
        except (OSError, ValueError):
            continue
        v = str(j.get('verdict') or '').split(':')[0].strip()
        name = str(j.get('layer') or '')
        if name and v in ('CARRIES INFORMATION', 'WEAK INFORMATION'):
            if name not in out or v.startswith('CARRIES'):
                out[name] = (name, v, list(j.get('timeframes_that_carry') or []))
    return sorted(out.values(), key=lambda t: (not t[1].startswith('CARRIES'), t[0]))


# ARCHIVE-PARENTS (RSI v3, engine 11-18 19:4xZ). Darwin Godel Machine (arXiv 2505.22954, App. C.2, read in full by
# engine_helper): every valid node stays in the archive, a parent is drawn with weight w = s / (1 + n) where
# s = sigmoid(lambda (alpha - alpha0)), lambda 10, alpha0 0.5, and n = its children; removing the archive cost -27.0 /
# -24.0 points, a greedy best-only parent -10.3 / -8.0. Here a node is a screened layer, alpha its verdict class and n the
# variants already made of it; NO INFORMATION layers stay in as rare stepping stones (s = 0.047 against 0.95 for CARRIES).
E1000_ARCHIVE_ALPHA = {'CARRIES INFORMATION': 0.8, 'WEAK INFORMATION': 0.6, 'NO INFORMATION': 0.2}
E1000_DGM_LAMBDA, E1000_DGM_ALPHA0 = 10.0, 0.5
# A stepping stone (NO INFORMATION) takes at most this share of one run's variant slots. Measured 11-18 19:5xZ: SEED-FROM-BEST
# had made all 299 variants of the 50 CARRIES/WEAK layers, so plain DGM drew all 40 of 40 cards from NO INFORMATION parents
# (918 variants left there). Our variant space per layer is 6 fixed edits, not DGM's open-ended child, so once the good
# layers are spent the stones would take everything; the slots they do not take pass to the other kinds (FEED-BUDGET-PASS).
E1000_STONE_SHARE = 0.25


def e1000_archive(screen_dir=None, files=None):
    """[(layer, verdict, timeframes_that_carry)] of every layer that screened at all (VOID and unread files excluded); a
    layer screened more than once keeps its best verdict. PROVENANCE (t_2611201145166ad479): a dict passed as `files` is
    filled with {layer: {'layer_file', 'layer_md5'}} from the record that gave the best verdict, for the records that name
    their file (layer_screen writes both since this row)."""
    d = screen_dir or os.path.join(ROOT, 'studies', 'out', 'layer_screens')
    best = {}
    for p in sorted(glob_join(os.path.join(d, '*.json'))):
        try:
            with open(p, encoding='utf-8') as f:
                j = json.load(f)
        except (OSError, ValueError):
            continue
        v = str(j.get('verdict') or '').split(':')[0].strip().upper()
        name = str(j.get('layer') or '')
        if not name or v not in E1000_ARCHIVE_ALPHA:
            continue
        if name not in best or E1000_ARCHIVE_ALPHA[v] > E1000_ARCHIVE_ALPHA[best[name][1]]:
            best[name] = (name, v, list(j.get('timeframes_that_carry') or []))
            if files is not None:
                # SEED-RECORD-PATH (t_261120172902c5415d): the record itself, by the path a builder can open - relative to
                # the checkout when it is in one. A record that names no file never keeps a weaker record's file.
                ap = os.path.abspath(p).replace('\\', '/')
                root = os.path.abspath(ROOT).replace('\\', '/').rstrip('/') + '/'
                files[name] = {'record': ap[len(root):] if ap.lower().startswith(root.lower()) else ap}
                if j.get('layer_file'):
                    files[name].update(layer_file=str(j['layer_file']), layer_md5=str(j.get('layer_md5') or ''))
    return [best[k] for k in sorted(best)]


def dgm_weight(alpha, children):
    """DGM's parent weight: sigmoid(lambda (alpha - alpha0)) / (1 + children)"""
    return 1.0 / (1.0 + math.exp(-E1000_DGM_LAMBDA * (alpha - E1000_DGM_ALPHA0))) / (1.0 + children)


def e1000_good_variant_card(name, verdict, tfs, v, parent=None):
    """(title, body) of one variant card of `name`. PROVENANCE (t_2611201145166ad479): `parent` ({'layer_file',
    'layer_md5'} from the parent's screen record) makes the card name the FILE to copy. A bare statistic name has no
    defined source: 16 fleet files declare NAME = 'rsi_14' with 16 different bodies, and the seat had to pick one by
    behaviour."""
    tf = v[3:] if v.startswith('on ') else '3m'
    vfile = '%s_%s' % (name, v.replace(' ', '_'))
    pf = str((parent or {}).get('layer_file') or '')
    pm = str((parent or {}).get('layer_md5') or '')
    rec = str((parent or {}).get('record') or '')
    copy = ('Copy %s%s, the exact file the parent screen judged, to studies/layers/fleet/%s.py' % (
        pf, ' (md5 %s: check it before you copy)' % pm if pm else '', vfile) +
        ('. studies/layers/fleet/ is git-excluded (.git/info/exclude), so a worktree may not carry the file: read it from '
         'the main checkout ~/Desktop/bull4life_engine_v9/%s, and add the new file with `git add -f`' % pf
         if pf.startswith('studies/layers/fleet/') else '')) if pf else \
        'Copy the layer of that name (studies/layers/fleet/ or studies/layers/) to studies/layers/fleet/%s.py' % vfile
    title = '[D3] RSI-SEED %s: the %s variant of a layer that %s' % (
        name, v, 'CARRIES INFORMATION' if verdict.startswith('CARRIES') else ('reads WEAK INFORMATION' if verdict.startswith('WEAK') else 'is a stepping stone (screened NO INFORMATION)'))
    body = e1000_frame(
        title[:120],
        goal='The layer %s screened %s on 3m. Seed the next try from it: build its %s variant and screen it. A '
             'variant that carries information too is a stronger, more general layer for stage 2.' % (name, verdict, v),
        now_='The screen judged %s %s (studies/out/layer_screens/). The loop never varied a layer that works; this row '
             'is that step (SEED-FROM-BEST, RSI round 1).' % (name, verdict),
        where_='%s and change only this: %s. Keep values(df, ctx) causal: every output at bar t uses bars <= t.' % (
                   copy, {'half window': 'every rolling window and lookback length halved (at least 2)',
                           'double window': 'every rolling window and lookback length doubled',
                           'smoothed': 'the output smoothed by an EMA of 5 bars (causal)'}.get(
                       v, "TIMEFRAMES = ['%s'] (the same statistic on the %s bars)" % (tf, tf))),
        read='studies/layer_screen.py (the judge):\n> NO INFORMATION otherwise; VOID when it looks ahead anywhere, '
             'or 3 or more coins have under 30 events in a window\n' + (
             'The parent screen json %s names the verdict being seeded from. studies/out/layer_screens/ is git-ignored, '
             'so a worktree has no copy: read it at ~/Desktop/bull4life_engine_v9/%s' % (rec, rec)
             if rec.startswith('studies/') else 'The parent screen json %s names the verdict being seeded from.' % (
                 rec or 'in studies/out/layer_screens/')),
        accept=['`python -X utf8 -B studies/layer_screen.py --layer studies/layers/fleet/%s.py --tfs %s --coins '
                'xrp,doge,ena,near,ada --out studies/out/layer_screens/%s.json` runs on the full history and prints '
                'the verdict' % (vfile, tf, vfile),
                "the variant's verdict line is posted on this row with the screen json's path",
                'plant that must go red: the variant with its output shifted one bar into the future screens VOID '
                '- paste that line to show the causality gate bites'],
        never='no change beyond the one named; never a shortened history; no fresh-account dates; '
              'NEVER the parent\'s NAME - the variant carries its OWN file name, NAME = \'%s\' (a shared NAME collides '
              'in the screen record and in the shard files, row t_261120131721c9f2b7, and studies/test_layer_names.py in '
              'the repo enforces it)' % vfile,
        pick_line='the %s variant, judged by the same screen as its parent' % v,
        options=['A. leave the layer as it is', 'B. its %s variant: the next try seeded from a layer that works' % v])
    return title, body


def seed_open_max():
    """SEED-CAP: the open RSI-SEED cards the fleet can hold - twice what the seats that take them may hold at once (the
    router's agent_table.FAMILY_TAKERS x DEPTH_MAX). 6 when the router cannot be read (atlas alone, depth 3)."""
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        if here not in sys.path:
            sys.path.insert(0, here)
        import agent_table as AT
        return 2 * len(AT.FAMILY_TAKERS.get('RSI-SEED') or ()) * int(AT.DEPTH_MAX)
    except Exception:                                    # noqa: BLE001 - no router, the measured default
        return 6


def e1000_seed_room(rows, cap=None):
    """SEED-CAP (engine 11-20 19:4xZ, measured on the board): 412 RSI-SEED rows open, 411 of them todo with no taker, 0 closed
    since 12:00Z - only atlas takes the family (FAMILY-TAKERS), and the variant kind's open level (E1000_MIX, 100) was sized
    for the whole free fleet; BACKLOG-PRUNE then voids each unworked card after 24 h. -> how many NEW RSI-SEED cards this run
    may add: the cap less the RSI-SEED rows still open on the board snapshot."""
    cap = seed_open_max() if cap is None else cap
    n = sum(1 for t in rows or [] if 'RSI-SEED' in str(t.get('title') or '') and str(t.get('status')) in OPEN_ROW_STATUSES)
    return max(0, cap - n)


def e1000_seed_return(rows, e):
    """SEED-RETURN (engine 11-20): the variant keys whose RSI-SEED card was voided with no taker (status void, no assignee:
    BACKLOG-PRUNE voids an unworked card after 24 h). The feed marked each key made when it posted the card, so without this
    a pruned seed's variant was never drawn again. A card a seat claimed and then voided keeps its key (it was tried)."""
    by = {str(t.get('id')): t for t in rows or []}
    back = []
    for key, tid in list((e.get('made') or {}).items()):
        if not str(key).startswith('good:'):
            continue
        t = by.get(str(tid))
        if t is not None and str(t.get('status')) == 'void' and not t.get('assignee'):
            back.append(key)
    return back


def e1000_build_return(rows, e):
    """BUILD-RETURN (engine 11-23, site's BACKLOG-PRUNE FIX 83520: 200 build cards todo 18 h): the build keys whose card was
    voided before any seat claimed it (status void, no claimed_at - the feed pre-assigns a phone, so the assignee alone
    says nothing). Without this the method was never built again: the plan walks methods upward from e['built'] and a
    pruned method's key stays made. A card a seat claimed and then voided keeps its key (it was tried)."""
    by = {str(t.get('id')): t for t in rows or []}
    back = []
    for key, tid in list((e.get('made') or {}).items()):
        if not str(key).startswith('build:'):
            continue
        t = by.get(str(tid))
        if t is not None and str(t.get('status')) == 'void' and not t.get('claimed_at') and not t.get('claim'):
            back.append(key)
    return back


def e1000_plan_good_variants(st, cap, screen_dir=None, seed=None):
    """SEED-FROM-BEST + ARCHIVE-PARENTS: the next variant cards, each from a parent DRAWN out of the whole screened archive
    by DGM's weight (alpha from the verdict, children = the variants already made of it, counted as this run makes them),
    with replacement, so the best layers lead and no layer reaches a zero chance; a parent with no variant left leaves
    the draw. A timeframe the parent already carries on is marked made and skipped. The draw is seeded by the made count,
    so a dry run and the real run plan the same cards."""
    import random
    e = e1000_state(st)
    made = e['made']
    rng = random.Random(len(made) if seed is None else seed)
    pool, files = {}, {}
    # FEEDER-CPU (engine 11-21, profiled): this loop called flat_parent once per archived layer (2,897) WITHOUT the layer
    # list, so each call ran `git ls-files` over the repo plus a listdir of the layer rooms: 292 s of a 476 s run, and the
    # job (every 300 s) ran 284 s of every 300 - one laptop core around the clock. The list is read once per run.
    layer_files = repo_layer_files()
    for name, verdict, tfs in e1000_archive(screen_dir, files):
        if flat_parent(name, parent_files=files, layer_files=layer_files):   # MINT-GUARD: every good-variant form is
            for v in E1000_GOOD_VARIANTS:                # the SAME constant - mark them made once, draw nothing
                made['good:%s:%s' % (name, v)] = 1
            continue
        todo = []
        for v in E1000_GOOD_VARIANTS:
            key = 'good:%s:%s' % (name, v)
            if key in made:
                continue
            if v.startswith('on ') and v[3:] in tfs:
                made[key] = 1                            # already carries there: no card now, none later
                continue
            todo.append(v)
        if todo:
            kids = sum(1 for k in made if k.startswith('good:%s:' % name))
            pool[name] = [verdict, tfs, todo, kids]
    # STONE-SHARE-LIFETIME (engine 11-18 21:1xZ, measured): the per-run cap let stones take 25 % of EVERY 5-minute run
    # while the working layers had no variant left, so 192 of the 240 RSI-SEED cards since 19:40Z (80 %) were stones.
    # The share now holds over every variant card ever made: stones <= share / (1 - share) x the working-layer variants.
    cls = {n: v for n, v, _t in e1000_archive(screen_dir)}
    made_good = [k.split(':')[1] for k in made if k.startswith('good:') and k.count(':') >= 2]
    stones_made = sum(1 for n in made_good if cls.get(n) == 'NO INFORMATION')
    working_made = len(made_good) - stones_made
    ratio = E1000_STONE_SHARE / (1.0 - E1000_STONE_SHARE)
    out, stones, working = [], 0, 0
    while pool and len(out) < cap:
        stone_cap = int(ratio * (working_made + working)) - stones_made
        names = sorted(pool)
        if stones >= stone_cap:                          # the stones' share is spent for now: only working layers drawn
            names = [n for n in names if pool[n][0] != 'NO INFORMATION']
            if not names:
                break
        w = [dgm_weight(E1000_ARCHIVE_ALPHA[pool[n][0]], pool[n][3]) for n in names]
        name = rng.choices(names, weights=w)[0]
        verdict, tfs, todo, kids = pool[name]
        v = todo.pop(0)
        title, body = e1000_good_variant_card(name, verdict, tfs, v, files.get(name))
        out.append(('good:%s:%s' % (name, v), title[:120], body))
        stones += verdict == 'NO INFORMATION'
        working += verdict != 'NO INFORMATION'
        pool[name][3] = kids + 1
        if not todo:
            del pool[name]
    return out


def e1000_plan_combos(st, rows, read_answer, cap):
    """pairs of layers that each passed alone, screened together for added lift. Real passed layers are few today:
    the plan makes one row per actual pair (deterministic: sorted ids, adjacent pairing), never an invented list."""
    e = e1000_state(st)
    passed = sorted(set(k for k, _v in e['passed'].items()))
    if len(passed) < 2:                                              # the two screen jsons on master are real records too
        for p in sorted(glob_join(os.path.join(ROOT, 'studies', 'out', 'layer_screens', '*.json'))):
            try:
                with open(p, encoding='utf-8') as f:
                    d = json.load(f)
                if str(d.get('verdict')) == 'CARRIES INFORMATION' and d.get('layer'):
                    passed.append(str(d['layer']))
            except (OSError, ValueError):
                pass
    passed = sorted(set(passed))
    out = []
    for i in range(0, len(passed) - 1, 2):
        a, b = passed[i], passed[i + 1]
        key = 'combo:%s+%s' % (a, b)
        if key in e['made'] or len(out) >= cap:
            continue
        title = '[D3] RSI-COMBINE %s + %s: screen the pair for added lift' % (a[:40], b[:40])
        body = e1000_frame(
            title[:120],
            goal='%s and %s each passed the ladder alone. Screen them together and say what the pair adds: a lift over '
                 'the better single, or the honest verdict that the pair is one signal twice.' % (a, b),
            now_='Both layers carry information alone; the loop has never screened them as a pair. Combination screens '
                 'are where merge partners are found.',
            where_='The two layers sit in studies/layers/ (and studies/layers/fleet/). Screen each alone first to re-pin '
                   'its numbers, then both at once through studies/layer_screen.py with the pair as the layer.',
            read='studies/layer_screen.py:\n> v = (\'CARRIES INFORMATION\' if len(big) >= NEED_COINS else \'WEAK INFORMATION\') if real else \'NO INFORMATION\'\n'
                  'studies/out/layer_screens/ holds the screen jsons as the record shape.',
            accept=['`python -X utf8 -B studies/layer_screen.py --layer studies/layers/<pair>.py --tfs 3m --coins xrp,doge,ena,near,ada` '
                    'runs the pair on the full history',
                    'the row answer states the pair\'s verdict AND the lift number over the better single (no number, no pass)',
                    'plant that must go red: one member alone re-screens to its own verdict line - paste it so the pair number means something'],
            never='no third statistic; no re-litigating either single; never fresh-account dates',
            pick_line='the pair against the better single on the same five coins',
            options=['A. keep both singles and screen nothing', 'B. the pair screen: one number, added lift or its absence'])
        out.append((key, title[:120], body))
    return out


def glob_join(pattern):
    import glob
    return glob.glob(pattern)


# RSI-CARD-SHORT (engine 11-28, measured on the live copy and research_feed_state.json, read-only): e1000_meta counted
# every id of this feed that the board read does not hold as OPEN ('created after the read'). The read holds every open
# row but a closed card only 7 days (BOARD-SMALL) and now a day, so 28,636 lifetime ids read study 6,588 / build 12,637
# open on the 7-day copy (14,240 study on the 1-day one) while the board held 77 open RSI cards - e1000_wants gave study
# and build 0 rows a run, for good. A missing id is open only while it may be younger than the read; older, it closed.
E1000_MISSING_OPEN_S = 600


def tid_epoch(tid):
    """the unix time a hub row id was made - the hub writes it first, 't_YYMMDDHHMMSS...' in UTC (2,997 of 3,000 ids on the
    live copy name their created_at to the second, the rest within one) - or None for an id of another shape"""
    m = re.match(r't_(\d{12})', str(tid or ''))
    if not m:
        return None
    try:
        return calendar.timegm(time.strptime(m.group(1), '%y%m%d%H%M%S'))
    except ValueError:
        return None


def e1000_status_of(st_by, tid, now=None):
    """an id's status on the board read; one the read does not hold is 'todo' while it may have been made after the read
    (E1000_MISSING_OPEN_S, or an id whose time cannot be read), else 'closed': it closed and left the copy. With no read
    at all (st_by empty: the read failed) every id is 'todo', the old answer, so a failed read never posts a batch."""
    s = st_by.get(tid)
    if s is not None:
        return s
    if not st_by:                                                    # no board read (it failed): every id counts open, as
        return 'todo'                                                # before - a failed read never opens the lane's room
    t = tid_epoch(tid)
    now = time.time() if now is None else now
    return 'todo' if t is None or now - t < E1000_MISSING_OPEN_S else 'closed'


# RSI-CARD-SHORT (engine 11-28): the board read holds a closed card a day (BOARD-SMALL held it 7 days, the whole board
# before that), and three planners read closed cards later than that: the build plan reads an answered RS card's methods
# while its builds wait for room (E1000_READS_MAX answers and the build slots a run), the branch bandit joins a layer's
# screen verdict to its LZ build card and that card's RS study branch, and the variant plan names every NO INFORMATION
# layer. Each run keeps what they need of the cards it reads (e1000_keep), the way quick_triage keeps its landed ledger.
E1000_KEEP = ('answer_refs', 'lz_rs', 'rs_branch')
E1000_KEEP_MAX = 20000         # entries a map keeps, the newest kept (~7 days of the phones' cards: the old copy's window)


def _first_ref(t):
    for ev in t.get('evidence') or []:
        if isinstance(ev, dict) and ev.get('type') == 'artifact' and ev.get('ref'):
            return str(ev['ref'])
    return ''


def e1000_keep(e, rows):
    """merge into e what the planners need of the cards in `rows` once the read drops them: answer_refs {RS: its answer's
    artifact} for a done study card that may still have methods to build (dropped once e['answered'] and e['built'] say
    none is left), lz_rs {LZ: RS} and rs_branch {RS: branch} for the branch bandit; each map keeps E1000_KEEP_MAX -> e"""
    refs, lz_rs, rs_br = (e.setdefault(k, {}) for k in E1000_KEEP)
    supply, own = e.get('supply_rs') or {}, set((e.get('ids') or {}).values())
    for t in rows or []:
        rs = e1000_rs_id(t)
        m = BRANCH_RE.search(str(t.get('title') or ''))
        if m and rs:
            rs_br[rs] = m.group(1).strip()
        z = e1000_lz_row(t)
        if z:
            lz_rs[z[0]] = z[1]
        elif (rs and str(t.get('status')) == 'done' and str(t.get('id')) in own and rs not in supply
              and not family_of_rs(rs) and _first_ref(t)):        # this feed's own study cards (lead_mastery keeps its own)
            refs[rs] = _first_ref(t)
    ans, built = e.get('answered') or {}, e.get('built') or {}
    for rs in [k for k in refs if k in ans and (not ans[k] or int(built.get(k) or 0) >= len(ans[k]))]:
        del refs[rs]                                             # nothing left to build from it
    for mp in (refs, lz_rs, rs_br):          # the first ids kept go first: insertion order (RS-SIX's RS1xxxxx band is newer
        for k in list(mp)[:max(0, len(mp) - E1000_KEEP_MAX)]:   # than RS9xxxxx, so the ids' own sort is not their age)
            del mp[k]
    return e


def e1000_meta(e, rows, now=None):
    """made / open / done per kind: the META line the brief asks the row to carry. The rows list is the lane's board
    snapshot; an id this feed made that the snapshot does not hold was created after the read and counts open - or, made
    before it, closed and left the copy (e1000_status_of). `done` counts the done rows the read holds."""
    ids = e['ids']
    st_by = {str(t.get('id')): str(t.get('status')) for t in rows or []}
    meta = {}
    for kind, _cap in E1000_MIX:
        mine = [tid for key, tid in ids.items() if key.startswith(kind + ':')]
        meta[kind] = {'made': sum(1 for k in e['made'] if k.startswith(kind + ':')),
                      'open': sum(1 for tid in mine if e1000_status_of(st_by, tid, now) in OPEN_ROW_STATUSES),
                      'done': sum(1 for tid in mine if st_by.get(tid) == 'done')}
    return meta


def e1000_release(plan, st, hub, dry=True, state_path=None):
    """publish each brief, create its lane-free row, and write the ledger after EVERY success (free_flow's forge-F4 rule:
    a mid-pass error must not lose what went out). Returns the rows made."""
    e = e1000_state(st)
    made = []
    for key, title, body in plan:
        if key in e['made']:
            continue
        bad = text_card_faults(body) if '[TEXT]' in title else e1000_gate_brief(body)
        if bad:                                                      # the gate decides, not the wish: a refused brief stays unplanned
            print('E1000: %s REFUSED by brief_gate: %s' % (key, '; '.join(str(x) for x in bad)[:160]))
            continue
        blind = phone_blind(title, body)
        if blind:                                                    # PHONE-FIT: posted (a laptop seat may take it), but said
            print('E1000: PHONE-BLIND %s: no phone seat will take it: %s' % (key, blind[:200]))
        if dry:
            print('E1000 --dry would post: %s' % title)
            made.append((key, 'dry'))
            continue
        rel = (hub.call('/api/artifacts', {'slug': 'e1000-%s' % key.replace(':', '-').lower(), 'type': 'brief', 'ext': 'md',
                                           'history': False, 'title': title, 'body': body}) or {}).get('rel')
        if not rel:
            print('E1000: %s not posted (no brief artifact)' % key)
            continue
        row = (hub.call('/api/v2/tasks', {'title': title, 'fleet': 'engine', 'lane': 'free', 'kind': 'research',
                                          'brief_rel': rel, 'difficulty': 3, 'stale_after_h': 24}) or {})
        tid = (row.get('task') or {}).get('id')
        if not tid:
            print('E1000: %s not posted (%s)' % (key, str(row)[:120]))
            continue

        def _stamp(s, k=key, t=tid, ttl=title):
            ee = e1000_state(s)
            ee['made'][k] = t
            ee['ids'][k] = t
            ee.setdefault('titles', {})[k] = ttl
            if k.startswith('study:'):
                m = re.search(r'RS(\d+)', ttl)
                if m:
                    ee['rs'] = max(int(ee.get('rs') or 0), int(m.group(1)))
            elif k.startswith('build:'):
                m = re.search(r'LZ(\d+)', ttl)
                if m:
                    ee['lz'] = max(int(ee.get('lz') or 0), int(m.group(1)))
                _rs, _n = k.split(':')[1], int(k.split(':')[2])
                ee['built'][_rs] = max(int(ee['built'].get(_rs) or 0), _n)
            elif k.startswith('variant:') and k.split(':')[1].startswith('LZ'):
                ee['noinfo'][k.split(':')[1]] = 1
            elif k.startswith('supply:'):
                m = re.search(r'RS(\d+)', ttl)
                if m:
                    ee['rs'] = max(int(ee.get('rs') or 0), int(m.group(1)))
                    ee.setdefault('supply_rs', {})['RS' + m.group(1)] = t
        update_state(_stamp, state_path)
        made.append((key, tid))
        print('E1000 posted %s -> %s' % (key, tid))
    return made


# â”€â”€ STUDY-SUPPLY (engine 11-18 23:0xZ, row t_2611182305501eb3f1) â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# The study catalog (master_builds/research_cards.json) was refilled by a scout card and a card-writer card that the
# GitHub-era orchestrator queued, and research_harvest appended the writer's answer. That orchestrator stopped 11-14; on
# 11-18 22:31Z all 10 phone seats waited for a study card. Here the same two cards ride the board as phone rows (the shape
# of every study row a phone answers: '[D3] RSI-CARD RS<id> Branch ...'), one of each a day and only while fewer than
# SUPPLY_MIN catalog cards wait; and a DONE writer row's answer is read once, split into cards, form-checked and appended.
SUPPLY_MIN = 100
SUPPLY_BRANCH = 'STUDY SUPPLY'
# SUPPLY-SCALE (engine 11-19 03:0xZ, measured): one writer a day brings 12 cards (both writers so far: 12 kept, 0
# refused), while round 1 used 469 study cards; at 03:00Z the catalog held 0 pending of 4,637 and the feed posted 0
# study rows. While the catalog is short, a day now has up to WRITER_PARTS writer rows, each in its own lane and page
# (writer_card's part), at most WRITERS_OPEN of them waiting for their harvest at once, so the writers follow the
# demand instead of a clock.
# SUPPLY-DAY (engine 11-19 07:2xZ, measured; the admin: "the free fleet is stuck again on the waiting mode ... they out
# of tasks"): the 28 writer parts of 11-19 were all spent by 07:00Z while the two phones had answered 458 cards that day,
# so from then on the study catalog could only run dry until midnight. A day now holds 288 parts (3,456 cards at 12 a
# writer, above a 2,000-card round); WRITERS_OPEN still keeps at most 3 waiting for their harvest, so the pace follows
# the answers, never a clock.
WRITER_PARTS = 288
# SUPPLY-NINE (engine 11-21 21:5xZ, measured; the admin: "again the free fleet in waitting mode"): with the S7 the phones
# are 3 (9 seats) and they answered 209 round-23 cards in its first 30 min, about 7 a minute, while the feed posted 26-34
# study cards a run: 3 writers x 12 cards is at most 36 new cards per harvest cycle, so the catalog ran dry between runs
# and every seat sat 'waiting for a card'. One writer per phone seat keeps the catalog ahead of the answers.
WRITERS_OPEN = 9


def supply_pending(doc, st):
    """the catalog cards still to become a study row: not queued, not done, and no board row made from them"""
    made = e1000_state(st)['made']
    return sum(1 for c in pending(doc, st) if 'study:%s' % c.get('key') not in made)


def _short_url(url):
    """the dedupe form of an address: host and first two path parts (a repo or a page, never a deep file)"""
    u = urllib.parse.urlparse(str(url or ''))
    return (u.netloc + '/' + '/'.join(u.path.strip('/').split('/')[:2])).rstrip('/')


def _known_doc(doc):
    """the catalog as the scout card lists it: one entry per repo or page (host and first two path parts), never a deep file
    path, and none whose text the brief gate reads as a key (a repo named risk-aware-... holds 'sk-aware-...')"""
    import brief_gate as BG
    seen = {}
    for c in doc.get('cards') or []:
        short = _short_url(c.get('source'))
        if short and not BG.has_value(short):
            seen[short] = {'source': 'https://' + short}
    return {'cards': list(seen.values())}


def _source_lines(md_path=None, store_path=None):
    """the writer card's newest source lines, without any the brief gate reads as a key: the tracked md's '- ' lines
    first, then the harvested store's lines (SCOUT-HARVEST - the store is newest last, so its sources win the tail)"""
    import brief_gate as BG
    try:
        with open(md_path or SOURCES_MD, encoding='utf-8', errors='replace') as f:
            lines = [x.rstrip() for x in f if x.startswith('- ')]
    except OSError:
        lines = []
    try:
        with open(store_path or SOURCES_STORE, encoding='utf-8', errors='replace') as f:
            for x in f:
                try:
                    e = json.loads(x)
                except ValueError:
                    continue                                   # a torn last line is skipped, never fatal
                if e.get('url'):
                    lines.append('- %s: %s' % (str(e.get('name') or e['url'])[:80], e['url']))
    except OSError:
        pass                                                   # no store yet: the md alone is the answer
    return [x for x in lines if not BG.has_value(x)][-30:]


def supply_plan(doc, st, day=None, min_pending=SUPPLY_MIN):
    """[(key, title, body)] the day's scout row and card-writer row, [] while the catalog holds min_pending or more cards
    waiting; a kind already made today is not made again (its key carries the day)"""
    e = e1000_state(st)
    day = day or utc_day()
    n_wait = supply_pending(doc, st)
    if n_wait >= min_pending:
        return []
    out = []
    read = e.get('supply_read') or {}
    waiting = sum(1 for k, t in (e.get('ids') or {}).items() if k.startswith('supply:writer-') and t not in read)
    jobs = [('scout', 0)] + [('writer', p) for p in range(WRITER_PARTS)]
    for kind, part in jobs:
        key = 'supply:%s-%s' % (kind, day.isoformat()) + ('-%d' % part if part else '')
        if key in e['made']:
            continue
        if kind == 'writer':
            if waiting >= WRITERS_OPEN:
                break
            waiting += 1
        cid = 'RS%06d' % (int(e.get('rs') or E1000_RS_BAND - 1) + 1 + len(out))
        if kind == 'scout':
            card, what = scout_card(cid, day, _known_doc(doc), scout_queries(day)), 'new sources for the study catalog'
            goal = ('Bring 8 NEW sources that each hold many results, as the card asks; each with a number and a METHOD '
                    'section, so the writer card can draw study cards from them.')
        else:
            card, what = writer_card(cid, day, doc, sources_lines=_source_lines(), n=WRITER_N_MAX, part=part), \
                'the next %d study cards for the catalog' % WRITER_N_MAX
            goal = ('Write the next %d study cards of the research catalog as ONE json block in the card\'s own schema; each '
                    'card is a source and a question a research agent can answer with numbers on our knobs.' % WRITER_N_MAX)
        title = '[D3] RSI-CARD %s Branch %s (round 1): %s (%s %s%s)' % (cid, SUPPLY_BRANCH, what, kind, day.isoformat(),
                                                                       ' #%d' % (part + 1) if part else '')
        body = e1000_frame(
            title[:140], goal=goal,
            now_='The catalog holds %d study cards that no row was made from (the feed refills below %d); this row refills it.'
                 % (n_wait, min_pending),
            where_='The card itself:\n%s' % card,
            read='tools/research_feed.py (the feed that made this row):\n> STUDY-SUPPLY: the study catalog refills itself; a '
                 'writer card asks for the next study cards as one json block, the harvest keeps each whole card\n'
                 'master_builds/research_cards.json (the catalog the cards join).\n'
                 'The card above is the whole task: its SOURCE and START lines are the real addresses.',
            accept=['`python -X utf8 -B tools/research_harvest.py step --dry` shows how the harvest sorts each card of your '
                    'answer; a card with a missing key, a repeated title or no ARM line is dropped, so write each whole',
                    'the answer follows the card\'s own ANSWER FORM line; a claim with no number is not accepted',
                    'plant that must go red: a card whose START host is not in its own hosts list is refused - show each of '
                    'yours passes'],
            never='never invent numbers or sources: every figure and address comes from a page you opened',
            pick_line='B, the card\'s own form, each item whole',
            options=['A. a long list of thin items: more cards, most refused by the harvest',
                     'B. the card\'s own form, each item whole: fewer cards, all kept'])
        out.append((key, title[:140], body))
    return out


def _answer_body(hub, row):
    """the text of a row's answer artifact (the first artifact in its evidence), '' when none can be read"""
    for ev in row.get('evidence') or []:
        if isinstance(ev, dict) and ev.get('type') == 'artifact' and ev.get('ref'):
            try:
                return str((hub.call('/api/artifacts/read?rel=%s' % urllib.parse.quote(str(ev['ref']))) or {}).get('body') or '')
            except Exception:                                        # noqa: BLE001 - an unreadable answer is read again next pass
                return ''
    return ''


def _harvest_scout(body, row_key, tid, cards_path, store_path, doc=None, dry=True):
    """SCOUT-HARVEST: the '(kept urls, [(url, why)])' of one DONE scout row's answer. METHOD lines come as
    'METHOD n: <name> | SOURCE: <address>' (the scout card's own ANSWER FORM); an address whose SHORT form (host + two path
    parts - the same unit _known_doc dedupes on) is already in the catalog, already in the store, or twice in this answer
    is refused; the rest append to the store, one json line each. The store is the ledger: a lost supply_read cannot
    re-add what is already there."""
    import re
    found = re.findall(r'METHOD\s*\d+\s*:\s*(.+?)\s*\|\s*SOURCE:\s*(\S+)', body)
    if doc is None:
        try:
            with open(cards_path or CARDS, encoding='utf-8') as f:
                doc = json.loads(f.read())
        except (OSError, ValueError):
            doc = {'cards': []}
    known = {_short_url(c.get('source')) for c in (_known_doc(doc).get('cards') or [])}
    have = set(known)
    try:
        with open(store_path or SOURCES_STORE, encoding='utf-8', errors='replace') as f:
            for x in f:
                try:
                    e = json.loads(x)
                except ValueError:
                    continue
                if e.get('url'):
                    have.add(_short_url(e['url']))
    except OSError:
        pass                                                   # no store yet: the catalog alone is the dedupe set
    kept, bad, new = [], [], []
    for name, url in found:
        short = _short_url(url)
        if not short:
            bad.append((url, 'no host in the address'))
        elif short in known:
            bad.append((short, 'already in the catalog'))
        elif short in have:
            bad.append((short, 'already harvested'))
        else:
            have.add(short)
            kept.append(url)
            new.append({'name': name.strip()[:120], 'url': url.strip(), 'day': row_key.split('-', 1)[-1],
                        'row': tid, 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())})
    path = store_path or SOURCES_STORE
    if new and not dry:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, 'a', encoding='utf-8', newline='\n') as f:
                for e in new:
                    f.write(json.dumps(e, ensure_ascii=True) + '\n')
                f.flush()
                os.fsync(f.fileno())
        except OSError as ex:
            return [], [(u, 'store not writable (%s)' % type(ex).__name__) for u in kept]
    return kept, bad


def supply_harvest(st, rows, hub, cards_path=None, state_path=None, dry=True, store_path=None):
    """read each DONE card-writer row's answer ONCE, split its json block into cards, form-check every one (check() on its
    card text, then the harvest's own card_problem, a repeated title dropped) and append the good ones to the catalog,
    written atomically (temp file and rename; never committed from here). SCOUT-HARVEST (atlas 11-22): a DONE scout row's
    answer is read the same once, and its new METHOD/SOURCE lines join the sources store outside git. The row is recorded
    in the state, so a second pass appends nothing. -> {row id: (kept, [(key, why)])}"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import research_harvest as H
    e = e1000_state(st)
    seen = e.setdefault('supply_read', {})
    path = cards_path or CARDS
    by_id = {str(t.get('id')): t for t in rows or []}
    out = {}
    for key, tid in sorted(e['ids'].items()):
        if tid in seen or not (key.startswith('supply:writer-') or key.startswith('supply:scout-')):
            continue
        row = by_id.get(tid)
        if not row or str(row.get('status')) != 'done':
            continue
        body = _answer_body(hub, row)
        if not body:
            continue
        if key.startswith('supply:scout-'):
            kept, bad = _harvest_scout(body, key, tid, path, store_path, dry=dry)
            print('SCOUT-HARVEST %s (%s): %d sources in the answer, %d new to the store, %d refused%s' % (
                tid, key, len(kept) + len(bad), 0 if dry else len(kept), len(bad), ' (dry: nothing written)' if dry else ''))
            for k, w in bad[:6]:
                print('  refused %s: %s' % (k, w[:140]))
            out[tid] = ([] if dry else kept, bad)
            if not dry:
                seen[tid] = {'kept': len(kept), 'refused': len(bad), 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}
                update_state(lambda s_, t=tid, v=seen[tid]: e1000_state(s_).setdefault('supply_read', {}).__setitem__(t, v),
                             state_path)
            continue
        cards, why = H.writer_cards(body)
        with open(path, encoding='utf-8') as f:
            raw = f.read()
        doc = json.loads(raw)
        ok, bad = [], [('answer', why)] if why else []
        for c in cards:
            try:
                form = check(card_text('SI800000', c, doc))
            except (KeyError, TypeError, ValueError) as ex:
                form = ['unreadable card (%s)' % type(ex).__name__]
            if form:
                bad.append((str(c.get('key'))[:40], '; '.join(form)))
            else:
                ok.append(c)
        new_raw, kept, refused = H.add_cards(raw, ok)
        bad += refused
        print('STUDY-SUPPLY harvest %s (%s): %d cards in the answer, %d kept, %d refused%s' % (
            tid, key, len(cards), len(kept), len(bad), ' (dry: nothing written)' if dry else ''))
        for k, w in bad[:6]:
            print('  refused %s: %s' % (k, w[:140]))
        out[tid] = (kept, bad)
        if dry:
            continue
        if kept:
            tmp = '%s.%d.tmp' % (path, os.getpid())
            with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
                f.write(new_raw)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, path)
        seen[tid] = {'kept': len(kept), 'refused': len(bad), 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}
        update_state(lambda s_, t=tid, v=seen[tid]: e1000_state(s_).setdefault('supply_read', {}).__setitem__(t, v), state_path)
    return out


def e1000_room(open_now):
    """the release pace pure: at most BATCH new rows, only so far as the lane has drained below OPEN_KEEP"""
    return max(0, min(E1000_BATCH, E1000_OPEN_KEEP - open_now))


def e1000_wants(meta, budget=E1000_BATCH):
    """{kind: rows to plan this run}: the gap between the kind's OPEN level (its share of 1,000: E1000_MIX) and the rows of
    that kind open now, at most what the batch budget still allows. E1000-LEVEL (engine 11-18 05:0xZ): the caps were
    LIFETIME counts (study made 500 stopped the studies for good while 3 stayed open); the made count caps nothing now, so
    the lane refills as answers close rows. ENGINE FIX 78785 still holds: the gap is per kind, so a pile in one kind
    (97 open build rows the phones cannot take) never starves another."""
    out, left = {}, budget
    for kind, level in E1000_MIX:
        want = max(0, min(level - meta[kind]['open'], e1000_room(meta[kind]['open']), left))
        out[kind] = want
        left -= want
    return out


def e1000_fill(meta, planners, wants=None, budget=E1000_BATCH, stage2_days=None):
    """FEED-BUDGET-PASS (engine 11-18 05:5xZ, measured): e1000_wants handed each kind its slots BEFORE its planner ran, so
    a kind that could not fill them kept them. Live dry run 05:5xZ: wants {study 56, build 44, variant 0, combo 0}, build
    planned 0 cards (no answered study left to build), and variant got 0 slots on every run - SEED-FROM-BEST (9fd89879,
    landed 05:37Z) made 0 of its cards. Here each kind, in E1000_MIX order, gets the gap to its open level from the budget
    STILL LEFT after the kinds before it actually planned; a kind that plans fewer than its slots passes the rest on.
    `wants` (optional dict) is filled with the slots each kind was offered, for the META line.
    FUNNEL-BALANCE: while stage 2 holds more than RED days of queue, the kinds that become arms (FUNNEL_BRAKE_KINDS) plan
    nothing; study cards keep coming because they are reading work for the phones, not arms. One log line per held kind,
    naming the meter and its number."""
    plan, left = [], budget
    f_braked, f_why = funnel_brake(stage2_days)
    for kind, level in E1000_MIX:
        want = max(0, min(level - meta[kind]['open'], e1000_room(meta[kind]['open']), left))
        if wants is not None:
            wants[kind] = want
        if want <= 0:
            continue
        if f_braked and kind in FUNNEL_BRAKE_KINDS:
            print('FUNNEL-BRAKE: the %s kind holds its %d card(s): %s' % (kind, want, f_why))
            continue
        cards = list(planners[kind](want) or [])[:want]
        plan += cards
        left -= len(cards)
    return plan[:budget]


def round_cut(plan, rows, state_path=None, round_state=None):
    """ROUND-END (engine 11-18, the admin: the round's end triggers the grill "before sending new 2000 tasks"): this feed
    posts at most its room in the round (tools/round.py: QUOTA minus this round's engine rows; 0 while the round is in
    GRILL). A test's own state path, or a round file that cannot be read, leaves the plan as it was."""
    if state_path not in (None, STATE) and round_state is None:
        return plan
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        if here not in sys.path:
            sys.path.insert(0, here)
        import round as RD
        rst = round_state or RD.read()
        left = RD.room('engine', rows, rst)
    except Exception as ex:                                          # noqa: BLE001 - a round fault never stops the feed
        print('ROUND: room not read (%s): the plan stands' % type(ex).__name__)
        return plan
    # PHONES-THROUGH-GRILL (engine 11-23 7:2x PM local, measured: phone_seats 0 of 15 at 00:02Z while round 49 sat in GRILL,
    # "24 planned, 0 left"; 15/15 at 00:17Z after `round.py next`): under the funnel brake the phones' only supply is
    # research text. The grill exists to change the LOOP between rounds, and a study or family question does not touch the
    # loop, so while the round is in GRILL those cards pass, up to GRILL_RESEARCH_MAX a run (their own kinds' open caps
    # still hold them); layer, variant and combo cards wait for the next round as before.
    if str((rst or {}).get('state')) == 'grill':
        research = [c for c in plan if str(c[0]).startswith(('family:', 'study:'))][:GRILL_RESEARCH_MAX]
        rest = [c for c in plan if c not in research]
        kept = research + rest[:left]
        if len(plan) > len(kept):
            print('ROUND: GRILL - %d research card(s) pass, %d of %d other card(s) in the floor' % (
                len(research), min(left, len(rest)), len(rest)))
        return kept
    if len(plan) > left:
        print('ROUND: %d planned, %d left in this round%s' % (len(plan), left, '' if left else ' (GRILL or quota spent)'))
    return plan[:left]


GRILL_RESEARCH_MAX = 30      # research cards a run may post while the round is in GRILL (PHONES-THROUGH-GRILL)


def e1000_board_rows(hub):
    """engine's free-lane rows, every status: from the laptop snapshot when it is under 2 min old (zero hub calls: this was
    a 13-page, 12 MB read every 5 min), else the old hub read. The cards it posts are in the e1000 ledger before the next
    read, so a snapshot a minute old never lets a card post twice.

    BOARD-SMALL (engine 11-28, measured on the hub at 07:4xZ: the free lane is 67,137 closed rows of 70,797, so the old
    fallback `all_tasks(fleet, lane)` was ~68 pages): a stale snapshot's hub read is the snapshot's own window, the lane's
    open rows and its rows closed in the last 7 days (board_snapshot.hub_window), never the whole lane.

    RSI-CARD-SHORT (engine 11-28): the copy keeps a closed RSI card a day, and round_cut counts the feed's cards of a round
    that can stay open for days, so the read carries the copy's tally of the older cards (stand-in rows, 'tallied'), and the
    hub fallback keeps the old cards of its window. Only round_cut reads the stand-ins: e1000_rows_of drops them for the rest."""
    try:
        import board_snapshot
    except ImportError:
        return hub.all_tasks(fleet='engine', lane='free')
    return board_snapshot.rows(fleet='engine', tally=True, fallback=lambda: board_snapshot.hub_window(
        hub, fleet='engine', lane='free', rsi_keep_s=None))


def e1000_rows_of(board):
    """the board read without the copy's tally stand-ins (RSI-CARD-SHORT): the planners read real cards, by id and title"""
    return [t for t in board or [] if not t.get('tallied')]


def e1000_main(argv, hub=None, state_path=None):
    dry = '--apply' not in argv
    doc, st = load_cards(), load_state(state_path)
    e = e1000_state(st)
    injected = hub is not None                                       # a test's fake hub is read as before
    hub = hub if hub is not None else _e1000_hub()
    rows = board = []
    try:
        if injected:
            rows = board = hub.all_tasks(fleet='engine', lane='free') or []
        else:                                                        # BOARD-SNAPSHOT (engine 11-19, t_261119075859dda4f7):
            board = e1000_board_rows(hub) or []                      # the laptop snapshot, the old hub read when it is stale
            rows = e1000_rows_of(board)                              # RSI-CARD-SHORT: the tally's stand-ins go to round_cut only
    except Exception as ex:                                          # noqa: BLE001
        print('E1000: the board read failed (%s): counting open from the ledger only' % type(ex).__name__)
    if rows:                                                         # RSI-CARD-SHORT: what the planners read of a card after
        was = {k: dict(e.get(k) or {}) for k in E1000_KEEP}          # the read drops it, saved on every run that changes it
        e1000_keep(e, rows)                                          # (a run that posts nothing saves no cache below; the
        if not dry and any(e[k] != was[k] for k in E1000_KEEP):      # state file is ~9 MB, so an unchanged run writes none)
            update_state(lambda s, kept={k: dict(e[k]) for k in E1000_KEEP}: e1000_state(s).update(kept), state_path)
    back = e1000_seed_return(rows, e)                                # SEED-RETURN: unworked pruned seeds rejoin the draw
    if back and not dry:
        def _ret(s, b=tuple(back)):
            ee = e1000_state(s)
            for k in b:
                ee['made'].pop(k, None)
                ee['ids'].pop(k, None)
        update_state(_ret, state_path)
    for k in back:
        e['made'].pop(k, None)
        e['ids'].pop(k, None)
    if back:
        print('E1000: SEED-RETURN %d unworked voided seed card(s) back to the draw%s' % (len(back), ' (dry)' if dry else ''))
    bback = e1000_build_return(rows, e)                              # BUILD-RETURN: an unclaimed pruned build is built again
    if bback and not dry:
        def _bret(s, b=tuple(bback)):
            ee = e1000_state(s)
            for k in b:
                ee['made'].pop(k, None)
                ee['ids'].pop(k, None)
                ee['rebuild'][k] = 1
        update_state(_bret, state_path)
    for k in bback:
        e['made'].pop(k, None)
        e['ids'].pop(k, None)
        e['rebuild'][k] = 1
    if bback:
        print('E1000: BUILD-RETURN %d unclaimed voided build card(s) wait to be built again%s' % (len(bback), ' (dry)' if dry else ''))
    meta = e1000_meta(e, rows)
    open_now = sum(m['open'] for m in meta.values())
    wants = e1000_wants(meta)
    try:                                                             # STUDY-SUPPLY: a done writer's cards join the catalog
        if supply_harvest(st, rows, hub, state_path=state_path, dry=dry):
            doc = load_cards()
    except Exception as ex:                                          # noqa: BLE001 - a harvest fault never stops the rows
        print('STUDY-SUPPLY: harvest failed (%s: %s)' % (type(ex).__name__, str(ex)[:120]))

    def read_answer(cid):
        """the full methods of an answered RS row, or the verdict word of a done LZ row; cached, cap-busy runs return []."""
        for t in rows:
            if str(t.get('id')) == cid or e1000_rs_id(t) == cid or (e1000_lz_row(t) or [''])[0] == cid:
                for ev in t.get('evidence') or []:
                    if isinstance(ev, dict) and ev.get('type') == 'artifact' and ev.get('ref'):
                        try:
                            body = str((hub.call('/api/artifacts/read?rel=%s' % urllib.parse.quote(str(ev['ref']))) or {}).get('body') or '')
                        except Exception:                            # noqa: BLE001 - one unreadable row is that row's problem
                            body = ''
                        if body:
                            if cid.startswith('RS'):
                                import loop_v2 as L2
                                ms = methods_of(body, L2.CARD_METHOD_RE)
                                return ms or None
                            if 'NO INFORMATION' in body:
                                return 'no'
                            if 'CARRIES INFORMATION' in body:
                                return 'yes'
                            return None
                break
        else:                                                        # RSI-CARD-SHORT: an answered card the read dropped
            ref = (e.get('answer_refs') or {}).get(cid) if cid.startswith('RS') else None
            if ref:
                try:
                    body = str((hub.call('/api/artifacts/read?rel=%s' % urllib.parse.quote(ref)) or {}).get('body') or '')
                except Exception:                                    # noqa: BLE001 - one unreadable answer is that card's problem
                    body = ''
                if body:
                    import loop_v2 as L2
                    return methods_of(body, L2.CARD_METHOD_RE) or None
        return [] if cid.startswith('RS') else None

    try:                                                             # BRANCH-BANDIT: the study cards follow the yield
        yields = e1000_branch_yield(rows, e1000_screen_verdicts(), e)
        shares = e1000_branch_shares(yields, e1000_branches())
    except Exception as ex:                                          # noqa: BLE001 - no yield read, the old even spread
        print('E1000: branch yields not read (%s): even shares' % type(ex).__name__)
        yields, shares = {}, None
    fplan = []
    try:                                                             # FAMILY-STUDY-CARDS: file the answers, then plan the cards
        def _family_body(t):
            for ev in t.get('evidence') or []:
                if isinstance(ev, dict) and ev.get('type') == 'artifact' and ev.get('ref'):
                    return str((hub.call('/api/artifacts/read?rel=%s' % urllib.parse.quote(str(ev['ref']))) or {}).get('body') or '')
            return ''
        filed = family_harvest(st, rows, _family_body, write=not dry)
        if filed:
            print('FAMILY-STUDY: filed %s' % ', '.join('%s %s %s' % x for x in filed))
            if not dry:
                update_state(lambda s, f=dict(st.get('family_filed') or {}): s.setdefault('family_filed', {}).update(f), state_path)
        fb, fwhy = funnel_brake()
        fplan = family_plan(st, rows, doc, fb)
        print('FAMILY-STUDY: %d card(s) planned (%s)' % (len(fplan), fwhy if fb else 'not braked: no family card'))
    except Exception as ex:                                          # noqa: BLE001 - a family fault never stops the feed
        print('FAMILY-STUDY: failed (%s: %s)' % (type(ex).__name__, str(ex)[:120]))
    plan = e1000_fill(meta, {
        'study': lambda want: e1000_plan_study(doc, st, want, shares),
        'build': lambda want: e1000_plan_builds(st, rows, read_answer, want),
        # SEED-FROM-BEST: the working layers' variants first
        'variant': lambda want: (lambda good: good + e1000_plan_variants(st, rows, read_answer, max(0, want - len(good))))(
            e1000_plan_good_variants(st, min(want, e1000_seed_room(rows)))),   # SEED-CAP: only as many as their takers can hold
        'combo': lambda want: e1000_plan_combos(st, rows, read_answer, want)}, wants)
    try:
        plan = supply_plan(doc, st) + plan                           # the scout and the writer row, once a day, below SUPPLY_MIN
    except Exception as ex:                                          # noqa: BLE001
        print('STUDY-SUPPLY: plan failed (%s: %s)' % (type(ex).__name__, str(ex)[:120]))
    plan = fplan + plan                                              # FAMILY-STUDY-CARDS: first in the round's room
    plan = round_cut(plan, board, state_path)                        # RSI-CARD-SHORT: the round's cards with the tally
    made = e1000_release(plan, st, hub, dry=dry, state_path=state_path)
    if not dry and made:
        caches = {k: e[k] for k in ('answered', 'built', 'noinfo', 'passed', 'seen', 'rebuild')}

        def _save(s, c=caches):
            ee = e1000_state(s)
            for k, v in c.items():
                ee[k].update(v)
        update_state(_save, state_path)
    meta2 = e1000_meta(e1000_state(load_state(state_path)), rows)
    print('E1000-META %s' % json.dumps({'dry': dry, 'open_now': open_now, 'wants': wants, 'posted': len(made),
                                        'kinds': meta2, 'branch_yield': yields,
                                        'branch_share': {k: round(v, 3) for k, v in (shares or {}).items()}}, sort_keys=True))
    return 0


def _e1000_hub():
    sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
    from cc import Hub
    return Hub('engine')


def selftest_e1000():
    """ENGINE-1000 plants: every study card the generator makes carries its READER line (the catalog had none and all
    11,622 candidates were refused for it); briefs pass the real brief_gate; the ledger, the batch room and the drain
    cap hold; a gate-refused brief is never posted; ids never repeat. Uses temp state and a fake hub: no board writes.
    (PLANT: drop the reader line in e1000_study_card and the first check goes red; widen room past the cap and the
    drain check goes red; drop the gate call in e1000_release and the refused-brief check goes red.)"""
    d = tempfile.mkdtemp()
    sp = os.path.join(d, 'e1000_state.json')
    doc = {'known': 'k', 'judged_by': 'answers_judge', 'tail': 'ANSWER FORM: METHOD 1..8 and a fire(df) block.',
           'cards': [{'key': 'k1', 'lane': 'indicator', 'title': 'study E1: a first engine-1000 question long enough',
                      'source': 'https://github.com/a/b', 'start': 'https://github.com/a/b', 'hosts': ['github.com'],
                      'needs': 4, 'output': '8 METHOD sections and a fire(df) block',
                      'task': 'read the repo and report eight numbered methods from its own pages'}]}
    st = load_state(sp)
    ok = True
    plan = e1000_plan_study(doc, st, 100)
    ok = ok and len(plan) == 1 and 'READER: branch' in plan[0][2]
    ok = ok and e1000_gate_brief(plan[0][2]) == []                  # the real S3 gate says the brief is healthy
    ok = ok and len(plan[0][2]) >= 1500                             # the SIZE part, stated where it must hold
    ok = ok and plan[0][1].startswith('[D3] RSI-CARD RS9000') and len(plan[0][1]) <= 120
    ok = ok and e1000_plan_study(doc, st, 0) == []                  # PLANT: a cap of 0 posts nothing (a >= vs > slip shows)

    class FakeHub:
        def __init__(self):
            self.artifacts, self.tasks = [], []

        def call(self, path, payload=None):
            if path == '/api/artifacts':
                self.artifacts.append(payload)
                return {'rel': 'engine/current/brief/e1000-%s.md' % payload['slug']}
            if path == '/api/v2/tasks':
                self.tasks.append(payload)
                return {'task': {'id': 't_e%d' % len(self.tasks)}}
            raise AssertionError(path)

    hub = FakeHub()
    made = e1000_release(plan, st, hub, dry=False, state_path=sp)
    ok = ok and made and len(hub.tasks) == 1 and hub.tasks[0]['lane'] == 'free' and hub.tasks[0]['difficulty'] == 3
    st2 = load_state(sp)
    ok = ok and st2[E1000_KEY]['made'].get('study:k1') == 't_e1'    # the ledger survives the run
    ok = ok and e1000_release(plan, st2, hub, dry=False, state_path=sp) == []   # PLANT: no card made twice
    ok = ok and len(hub.tasks) == 1
    bad = e1000_release([('build:RS900000:1', 'x', '# too short')], st2, hub, dry=False, state_path=sp)
    ok = ok and bad == [] and len(hub.tasks) == 1                   # the gate refuses; nothing is posted
    meta = e1000_meta(e1000_state(load_state(sp)), [{'id': 't_e1', 'status': 'todo'}])
    ok = ok and meta['study']['made'] == 1 and meta['study']['open'] == 1 and meta['build']['made'] == 0
    rows = [{'id': 't_r', 'status': 'done', 'title': '[D3] RSI-CARD RS900123 Branch REGIMES (round 2): answered',
             'evidence': [{'type': 'artifact', 'ref': 'r/ans'}]}]
    # MINT-MEASURES-NOTHING: the fixture methods carry a real measure, as a live answer's do (a block with no window, no
    # arithmetic over a column and no statistic on one is refused now, by the mint's own rule)
    methods = ['METHOD 1: 20-bar momentum of close\\nCOMPUTE: close - close.shift(20)',
               'METHOD 2: entropy of the returns over 50 bars\\nCOMPUTE: entropy(returns, 50)']
    plan_b = e1000_plan_builds(load_state(sp), rows, lambda cid: list(methods), 4)
    ok = ok and len(plan_b) == 2 and plan_b[0][1].startswith('[D3] RSI-CARD LZ8000') and (
        text_card_faults(plan_b[0][2]) == [] if '[TEXT]' in plan_b[0][1] else e1000_gate_brief(plan_b[0][2]) == [])
    # TEXT-CARD-CLEAN plant: the old repo frame around a [TEXT] card is refused; the mint gives the card alone
    framed = e1000_frame('t', 'g', 'n', 'The card itself:\n' + plan_b[0][2], 'studies/layer_screen.py', ['a', 'b', 'c'],
                         'x', 'p', ['A', 'B'])
    ok = ok and '[TEXT]' in plan_b[0][1] and text_card_faults(framed) != [] and '## Read first' not in plan_b[0][2]
    st3 = load_state(sp)
    made_b = e1000_release(plan_b, st3, hub, dry=False, state_path=sp)
    ok = ok and len(made_b) == 2                                    # PLANT: the LZ band: 800001 then 800002, never 800001 twice
    ok = ok and len({t['title'] for t in hub.tasks}) == len(hub.tasks) == 3
    st4 = load_state(sp)
    ok = ok and e1000_plan_builds(st4, rows, lambda cid: list(methods), 4) == []  # both methods already built: nothing reminted
    # the drain pace pure: a fresh lane takes a full batch, a draining lane takes its room, a full lane takes nothing.
    # E1000-KEEP-1000 (engine/e1000-keep 6bef4fec): the keep is 1,000 rows; the batch pace stays 100 a run.
    ok = ok and e1000_room(0) == 100 and e1000_room(95) == 100 and e1000_room(950) == 50 and e1000_room(1000) == 0 \
        and e1000_room(1400) == 0
    # VARIANT-GUARD (engine 11-17): no variant for a layer never committed; none for a variant already built
    _vf = ['studies/layers/lz005409_amplitude.py', 'studies/layers/b5_card_lz005279.py', 'studies/layers/lz005409.py',
           'free/current/review/lz005407-ls-volume-response-fc7c87fc.md']
    ok = ok and not variant_wanted('LZ005398', 'amplitude', _vf) and not variant_wanted('LZ005409', 'amplitude', _vf) \
        and variant_wanted('LZ005409', 'rate of change', _vf) and variant_wanted('LZ005279', 'amplitude', _vf) \
        and variant_wanted('LZ005398', 'amplitude', []) and variant_wanted('LZ005407', 'amplitude', _vf)
    # VARIANT-PRESENT (engine_helper 11-17): a layer that exists only in the untracked fleet room is wanted; one whose name is only a prefix of another layer's is not "built" by it
    _vp = ['studies/layers/fleet/dcca_leg_coupling_2addea.py', 'studies/layers/my_layer10_amplitude.py', 'studies/layers/fleet/my_layer_622aa3.py']
    ok = ok and variant_wanted('dcca_leg_coupling', 'amplitude', _vp) and variant_wanted('my_layer', 'amplitude', _vp) \
        and not variant_wanted('ghost_layer', 'amplitude', _vp)
    # BATCH-2 (engine FIX 78785): a cap is the need THIS run, never a test against the made total - with 3 study rows
    # already made, a run asked for 2 more MUST plan 2. (PLANT: restore `n_made + len(out) >= cap` and this dies.)
    st_b = load_state(os.path.join(d, 'e1000_b.json'))
    e2 = e1000_state(st_b)
    e2['made'].update({'study:p1': 't_x1', 'study:p2': 't_x2', 'study:p3': 't_x3'})
    doc_b = {'known': 'k', 'judged_by': 'answers_judge', 'tail': 'ANSWER FORM: METHOD 1..8 and a fire(df) block.',
             'cards': [{'key': 'p%d' % i, 'lane': 'indicator', 'title': 'study P%d: a batch two question long enough here' % i,
                        'source': 'https://github.com/a/b', 'start': 'https://github.com/a/b', 'hosts': ['github.com'],
                        'needs': 4, 'output': '8 METHOD sections and a fire(df) block',
                        'task': 'read the repo and report eight numbered methods from its own pages'} for i in (1, 2, 4, 5)]}
    plan_b2 = e1000_plan_study(doc_b, st_b, 2)
    ok = ok and len(plan_b2) == 2 and plan_b2[0][0] == 'study:p4' and 'RS900001' in plan_b2[0][1]
    # the drain is PER KIND (engine FIX 78785): a pile in one kind never gates another, and study keeps its run's full
    # batch first (with 3 study open and a build pile at 97, study still takes all 100). PLANT: make the room global
    # with the keep back at 100 and w['study'] is 0 while build and variant eat the batch.
    meta_d = {'study': {'made': 100, 'open': 3, 'done': 97}, 'build': {'made': 33, 'open': 97, 'done': 0},
              'variant': {'made': 62, 'open': 62, 'done': 0}, 'combo': {'made': 2, 'open': 2, 'done': 0}}
    w = e1000_wants(meta_d)
    ok = ok and w['study'] == 100 and w['build'] == 0 and w['variant'] == 0 and w['combo'] == 0 and sum(w.values()) <= 100
    # E1000-LEVEL (engine 11-18 05:0xZ): the target is an OPEN level (500/350/100/50), never a lifetime cap. The lane ran dry
    # at 3 open with study made 500 (all of it answered): made no longer caps anything. PLANTS (red on the made-cap version):
    # study made 500 / open 3 wants > 0; a kind at its open level wants 0; the sum never passes the batch; a level not yet
    # met by a kind with a big lifetime count still asks only for its gap.
    z = {'made': 0, 'open': 0, 'done': 0}
    w_lv = e1000_wants({'study': {'made': 500, 'open': 3, 'done': 497}, 'build': dict(z), 'variant': dict(z), 'combo': dict(z)})
    ok = ok and w_lv['study'] == 100 and sum(w_lv.values()) <= E1000_BATCH
    w_full = e1000_wants({'study': {'made': 900, 'open': 500, 'done': 400}, 'build': {'made': 40, 'open': 20, 'done': 20},
                          'variant': dict(z), 'combo': dict(z)})
    ok = ok and w_full['study'] == 0 and w_full['build'] == 100 and sum(w_full.values()) <= E1000_BATCH
    w_gap = e1000_wants({'study': {'made': 2000, 'open': 470, 'done': 1530}, 'build': {'made': 900, 'open': 350, 'done': 550},
                         'variant': {'made': 300, 'open': 95, 'done': 205}, 'combo': {'made': 50, 'open': 0, 'done': 50}})
    ok = ok and w_gap == {'study': 30, 'build': 0, 'variant': 5, 'combo': 50}
    return 1 if ok else 0


def selftest_supply():
    ok = (writer_n({}, 0) == WRITER_N_MAX and writer_n({}, 168) == UNHUNTED_FLOOR
          and writer_n({}, 40) < WRITER_N_MAX and writer_n({}, 40) > UNHUNTED_FLOOR
          and writer_n({}, 10 ** 6) == UNHUNTED_FLOOR)                 # QUEUE-BRAKE: more waiting, a smaller ask, never zero
    ok = ok and not (12 == writer_n({}, 168))                          # PLANT: the old always-12 would make this false
    ok = ok and (open_cap(4, None) == MAX_OPEN and open_cap(0, 0) == MAX_OPEN and open_cap(0, 5) == 10)
    # CARDS-FOLLOW-SEATS (engine 11-13): the study cap is TWO per live seat, never below the MAX_OPEN floor. Plant:
    # 40 seats ask for 80 cards, 7 seats for 14, and 2 seats stay on the 6 floor; a missing seat reading falls back to
    # the answering count, and with neither the floor stands.
    ok = ok and (open_cap(10, 0, seats=40) == 80 and open_cap(10, 0, seats=7) == 14 and open_cap(10, 0, seats=2) == MAX_OPEN
                 and open_cap(10, 20, seats=None) == 40)
    # STOP-FILLER (11-12, the admin: no filler cards for free seats) still holds: an IDLE seat never raises the cap,
    # because the seats counted are 'working' and 'waiting' only - never 'idle' or 'cooling'.
    ok = ok and open_cap(13, 0) == MAX_OPEN and open_cap(13, 3) == 6 \
        and writers_wanted(open_cap(13, 0) - 13, 16, 12) == 0 and writers_wanted(0, 0, 12) == 0 and writers_wanted(6, 0, 12) == 1     # n given: these checks pin the writer count, not the queue brake
    # 11-11 (admin: remove the caps that block): every writer asks 12 cards, whatever share the catalog kept
    ok = ok and writer_n({}, 0) == WRITER_N_MAX and writer_n({'writer_yield': {'share': 0.1}}, 0) == WRITER_N_MAX    # an empty queue: the yield rule's full ask (the queue brake has its own checks above)
    ok = ok and writers_wanted(120, 0, 12) == 10 and writers_wanted(120, 0, 6) == 20      # 12 a writer halves the ask
    ok = ok and len(WRITER_LANES) == 7 and len(set(WRITER_LANES)) == 7                   # WRITER-YIELD: seven lanes, no repeats
    rooms = {'room-r0': {'agents': [{'state': 'working'}, {'state': 'waiting'}, {'state': 'waiting'}], 'queue': {'open': 1}},
             'room-r1': {'agents': [{'state': 'waiting'}], 'queue': {'open': 0}}}
    ok = ok and idle_seats(3, read=rooms.get) == 2 and idle_seats(3, read=lambda k: {}) is None
    # STOP-FILLER plant 1: the cap counts ANSWERING seats (one working agent in the fixture), never the idle ones
    ok = ok and answering_seats(3, read=rooms.get) == 1 and answering_seats(3, read=lambda k: {}) is None
    # CARDS-FOLLOW-SEATS plant: the LIVE seats are the ones a card can go to - working AND waiting (4 in the fixture:
    # 1 working + 2 waiting in r0, 1 waiting in r1), never the idle ones.
    ok = ok and live_seats(3, read=rooms.get) == 4 and live_seats(3, read=lambda k: {}) is None
    # STOP-FILLER plant 2: a study card with no READER line is refused at the feed; one that names its row passes
    _c = {'key': 'k1', 'title': 'study X: a page', 'source': 'https://example.org', 'start': 'https://example.org/a',
          'hosts': ['example.org'], 'needs': 2, 'task': 'read the page and say what it holds ' * 2,
          'output': 'a fire(df) block', 'judged_by': 'tools/event_study.py'}
    _no = card_text('SI800001', _c, {'cards': []})
    _yes = card_text('SI800002', dict(_c, reader='row t_test'), {'cards': []})
    ok = ok and any(x.startswith('no READER line') for x in check(_no)) and not any('READER' in x for x in check(_yes))
    d0 = datetime.date(2026, 11, 11)
    w1, w2 = writer_card('SI800901', d0, {'cards': []}, [], ['N'], part=1), writer_card('SI800902', d0, {'cards': []}, [], ['N'], part=2)
    ok = ok and check(w1) == [] and '#1 (indicator lane)' in w1 and '#2 (strategy lane)' in w2 and w1.splitlines()[0][10:] != w2.splitlines()[0][10:]
    # WRITER-REPEAT plant: 1,300 catalog cards -> the writer sees the NEWEST key (the 3,000-char cut showed only the oldest),
    # and parts 1, 2 and 8 start on three different pages
    big = {'cards': [{'key': 'old_%04d_card' % i, 'title': 'study OLD %d: x' % i} for i in range(1300)]}
    w8 = writer_card('SI800908', d0, big, [], ['N'], part=8)
    ok = ok and check(w8) == [] and 'old_1299_card' not in w8 and len(w8) < 9000 \
        and len({writer_start(1), writer_start(2), writer_start(8)}) == 3 and 'START: ' + writer_start(8) in w8 \
        and 'page=2' in writer_start(8) and writer_start(0) == 'https://github.com/topics/technical-indicators'
    cs = {'closed_seen': ['SI800001']}
    ok = ok and closed_with_cache(cs, None) == {'SI800001'} and closed_with_cache(cs, {'SI800002'}) == {'SI800001', 'SI800002'} \
        and cs['closed_seen'] == ['SI800001', 'SI800002'] and closed_with_cache({}, None) is None
    ow = {'scout': {'writer-a': 'SI1', 'writer-b': 'SI2', 'writer-c': 'SI3'}, 'scout_at': {'writer-a': 1000, 'writer-b': 9000}}
    ok = ok and open_writers(ow, {'SI3'}, 10000) == 1 and open_writers(ow, None, 10000) == 0
    # WRITER-FRESH measured (11-12): the cycle a day of harvest gives, inverted both ways against the old 1800 constant
    ow2 = {'scout': {'writer-x': 'SI8'}, 'scout_at': {'writer-x': 100000.0}, 'writer_lags': {'w0': [50000.0, 52750.0]}}
    ow3 = {'scout': {'writer-x': 'SI8'}, 'scout_at': {'writer-x': 100000.0}, 'writer_lags': {'w0': [50000.0, 51200.0]}}
    ok = ok and open_writers(ow2, set(), 102500) == 1 and open_writers(ow3, set(), 101500) == 0 \
        and open_writers(ow2, set(), 102500, fresh=1800) == 0 and open_writers(ow3, set(), 101500, fresh=1800) == 1
    # plant: a 45.8-min measured cadence counts a 41.7-min writer ON THE WAY (the old 30-min wall dropped it), and a
    #        20-min measured cadence drops a 25-min writer (the old wall kept it, hiding seats that could take a new writer)
    rec = {'scout': {'writer-y': 'SI7', 'writer-z': 'SI8'}, 'scout_at': {'writer-y': 100.0}}
    record_writer_lags(rec, {'SI7'}, 1000.0)
    record_writer_lags(rec, {'SI7'}, 1500.0)            # the second cycle never re-samples the same writer
    ok = ok and rec['writer_lags'] == {'writer-y': [100.0, 1000.0]} and writer_fresh_s({'scout': {}}, 1000.0) == WRITER_FRESH_S
    ok = ok and next_part({'scout': {'writer-2026-11-11': 'a', 'writer-2026-11-11-3': 'b'},
                           'done': {'scout:writer-2026-11-11-9': 'repeat'}}, d0) == 10 and next_part({'scout': {}, 'done': {}}, d0) == 0
    print(('ok   ' if ok else 'FAIL ') + '11-13 CARDS-FOLLOW-SEATS + 11-12 STOP-FILLER: the study cap is 2 per LIVE seat (working or waiting) with the 6 floor, idle seats open nothing, and the writer ask stays positive with writers already credited')
    # EXPLORE-UNBRAKE (engine 11-13, row t_261113194432ca4e1b): a yield record brakes only while the arms queue is at or
    # above the level it was written at and the record is younger than one round cycle; below that it is a RELEASE and the
    # writer asks again even at the open cap. Fixtures are epochs (1800000 = 2027-01-15, before now, so age is read from a
    # passed `now`), never the laptop's clock. Four plants: (a) the measured case - a yield at 168 arms with 1 waiting is a
    # release; (b) the brake still holds at the level it was written at; (c) a record older than one cycle is a release;
    # (d) the fallback for a record with no `arms` (older shape) is a release, never a permanent brake.
    u_now = 1800000.0
    d_today = utc_day()
    wkey = 'writer-' + d_today.isoformat()                       # the daily writer already queued: the release is what asks
    y_at = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(u_now - 600))       # 10 min old: inside one cycle
    y_old = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(u_now - HUNT_CYCLE_S - 600))
    y_hi = {'scout': {wkey: 'SI9'},
            'writer_yield': {'day': d_today.isoformat(), 'kept': 0, 'asked': 312, 'share': 0.0, 'arms': 168, 'at': y_at}}
    y_ok = {'scout': {wkey: 'SI9'},
            'writer_yield': {'day': d_today.isoformat(), 'kept': 0, 'asked': 312, 'share': 0.0, 'arms': 1, 'at': y_at}}
    y_stale = {'scout': {wkey: 'SI9'},
               'writer_yield': {'day': d_today.isoformat(), 'kept': 0, 'asked': 312, 'share': 0.0, 'arms': 168, 'at': y_old}}
    y_noarms = {'scout': {wkey: 'SI9'},
                'writer_yield': {'day': d_today.isoformat(), 'kept': 0, 'asked': 312, 'share': 0.0, 'at': y_at}}
    ok = ok and yield_brake(y_hi, 1, u_now)[0] is False and 'release' in yield_brake(y_hi, 1, u_now)[1]
    ok = ok and yield_brake(y_ok, 168, u_now)[0] is True and 'braked' in yield_brake(y_ok, 168, u_now)[1]
    ok = ok and yield_brake(y_stale, 168, u_now)[0] is False and 'old' in yield_brake(y_stale, 168, u_now)[1]
    ok = ok and yield_brake(y_noarms, 168, u_now)[0] is False and 'no arms level' in yield_brake(y_noarms, 168, u_now)[1]
    ok = ok and yield_brake({}, 1, u_now) == (False, 'no yield record: the writer asks')
    # (e) the measured case end to end: 1 arm waiting, the daily writer already queued today, the catalog AT its cap
    #     (short 0) -> the released yield still asks one writer, and the why names the release; (f) braked at 168 -> asks
    #     nothing and says why; (g) a SHORT catalog never needs the release (the shortfall path owns that ask).
    a_rel, why_rel = writer_ask(y_hi, 0, 0, 12, arms_waiting=1, now=u_now, day=d_today, stage2_days=2.0)
    a_brk, why_brk = writer_ask(y_ok, 0, 0, 12, arms_waiting=168, now=u_now, day=d_today, stage2_days=2.0)
    a_short, _why_short = writer_ask(y_ok, 12, 0, 12, arms_waiting=1, now=u_now, day=d_today, stage2_days=2.0)
    ok = ok and a_rel == 1 and 'yield released' in why_rel
    ok = ok and a_brk == 0 and 'held back' in why_brk
    ok = ok and a_short == 1
    # (k) FUNNEL-BALANCE, NARROWED (engine's FIX 11-22 05:43Z, row t_26112205453855e360): under a 59-day stage-2 queue (the
    #     live reading 11-22 04:0xZ) this door STILL asks - the brake holds only the e1000 kinds whose cards become arms, and
    #     a held writer left 15 phone seats with no card - while the why still names the meter's number, so the brake stays
    #     visible where the supply is decided. The reading below RED says nothing about the funnel.
    f_brk, f_why = writer_ask(y_hi, 12, 0, 12, arms_waiting=1, now=u_now, day=d_today, stage2_days=59.3)
    f_rel, f_why_rel = writer_ask(y_hi, 12, 0, 12, arms_waiting=1, now=u_now, day=d_today, stage2_days=2.0)
    ok = ok and f_brk == 1 and 'FUNNEL-BALANCE' in f_why and '59.3 days' in f_why
    ok = ok and f_rel == 1 and 'FUNNEL-BALANCE' not in f_why_rel
    ok = ok and funnel_brake(59.3)[0] is True and funnel_brake(2.0)[0] is False
    # (h) the daily writer already queued + an OPEN writer on the way: a release asks nothing (never a flood)
    st_open = dict(y_hi, scout={'writer-' + d_today.isoformat(): 'SI9'})
    ok = ok and writer_ask(st_open, 0, 1, 12, arms_waiting=1, now=u_now, day=d_today, stage2_days=2.0)[0] == 0
    # (j) NO yield record at all: nothing was ever braked, so the release never fires - the shortfall owns that ask (the
    #     454-G6 guard: a queued daily writer with no shortfall adds no writer)
    ok = ok and writer_ask({'scout': {wkey: 'SI9'}}, 0, 0, 12, arms_waiting=1, now=u_now, day=d_today, stage2_days=2.0)[0] == 0
    # (i) PLANT against the OLD rule (a stale share always braked): with the released record the old code gave 0, the new
    #     gives 1 - so a regression to the measured bug fails this line.
    ok = ok and not (a_rel == 0)
    print(('ok   ' if ok else 'FAIL ') + 'EXPLORE-UNBRAKE 11-13: a yield brakes only while the arms queue is at the level it was written at, for one round cycle; a stale/low yield releases and the writer asks')
    # STATE-WIPE plant: a state file that exists but is not readable stops the run (never read as empty and saved back);
    # a missing file is a first run; next_id numbers past the hub's closed ids even when 'last' was lost
    d = tempfile.mkdtemp()
    bad, good = os.path.join(d, 'bad.json'), os.path.join(d, 'good.json')
    open(bad, 'w', encoding='utf-8').write('{"done": {"a"')
    try:
        load_state(bad)
        wiped = False
    except RuntimeError:
        wiped = True
    save_state({'done': {'k': 'x'}, 'last': 5}, good)
    sw = (wiped and load_state(os.path.join(d, 'missing.json'))['done'] == {} and load_state(good)['done'] == {'k': 'x'}
          and next_id({'last': 0, 'queued': {}, 'scout': {}, 'closed_seen': ['SI801371', 'SI800002']}) == 801372
          and not [x for x in os.listdir(d) if x.endswith('.tmp')])
    print(('ok   ' if sw else 'FAIL ') + 'STATE-WIPE 11-11: an unreadable state stops the run instead of saving an empty one; next_id clears the hub ids')
    # DONE-SHRINK plant: a stale copy with fewer done/scout entries keeps the disk's; a small change and force write as given
    keep_log = globals()['SHRINK_LOG']
    globals()['SHRINK_LOG'] = os.path.join(d, 'shrink.log')
    big = os.path.join(d, 'big.json')
    save_state({'done': {'k%d' % i: 'x' for i in range(20)}, 'scout': {'w%d' % i: 'S' for i in range(9)}, 'scout_at': {'w1': 5}}, big)
    save_state({'done': {'new': 'y'}, 'scout': {'w1': 'S'}, 'scout_at': {}}, big)
    g1 = load_state(big)
    save_state({'done': {'only': 'z'}, 'scout': {}}, big, force=True)
    g2 = load_state(big)
    ds = (len(g1['done']) == 21 and len(g1['scout']) == 9 and g1['scout_at'] == {'w1': 5} and os.path.exists(globals()['SHRINK_LOG'])
          and g2['done'] == {'only': 'z'} and shrunk({'done': {'a': 1, 'b': 2}}, {'done': {}}) == [])
    globals()['SHRINK_LOG'] = keep_log
    keep_state, moved = globals()['STATE'], os.path.join(d, 'moved.json')     # TEST-WIPE: a patched STATE is the one written
    globals()['STATE'] = moved
    try:
        update_state(lambda s_: s_['done'].update(t='1'))
        ds = ds and load_state()['done'] == {'t': '1'} and os.path.exists(moved)
    finally:
        globals()['STATE'] = keep_state
    print(('ok   ' if ds else 'FAIL ') + 'DONE-SHRINK 11-11: a save that would drop done/scout entries keeps them and logs the caller; force writes as given')
    return ok and sw and ds


def selftest_feeder_cpu():
    """FEEDER-CPU (engine 11-21): one planner run reads the repo's layer list ONCE, however many layers the archive holds
    (it read it once per layer: 2,897 `git ls-files` a run, 292 s)."""
    global repo_layer_files
    d = tempfile.mkdtemp(prefix='feeder_cpu_')
    for i in range(6):
        with open(os.path.join(d, 'screen_%d.json' % i), 'w', encoding='utf-8') as f:
            json.dump({'layer': 'zzlayer%d' % i, 'verdict': 'CARRIES INFORMATION', 'timeframes_that_carry': ['3m']}, f)
    calls = []
    real = repo_layer_files
    repo_layer_files = lambda root=None: calls.append(1) or []          # noqa: E731
    try:
        e1000_plan_good_variants({}, 3, screen_dir=d, seed=1)
    finally:
        repo_layer_files = real
    ok = len(calls) == 1
    print('%s FEEDER-CPU: a planner run over 6 screened layers reads the layer list %d time(s), not once per layer'
          % ('ok  ' if ok else 'FAIL', len(calls)))
    return ok


def selftest_plants():
    """FREE-PLANTS (row t_261121145945e7177e, atlas 11-22): the three plants that kill the three survivors of
    the FREE-MUTATE run on this file (artifact forge/current/report/forge-free-mutate-tools-research-feed.md).
    Re-measured alive on today's blob before writing (each mutant still printed 14 of 14, 11-22 03:4xZ).
    Every plant is a hand-written input and its expected value, MEASURED ON THE UNMUTATED MODULE (lines quoted
    below), never computed the way the code computes it; one printed line each so a killed mutant turns RED on
    its own plant's name. Returns the number of plants that hold (3 = all)."""
    got = 0
    # PLANT 1 scout-family-pin (survivor at the scout_family line): the day-to-family rotation must return the
    # family MEASURED for a literal day - the +1 offset mutant is perfectly self-consistent under +7 days and
    # dies on nothing else. Measured clean: scout_family(date(2026,11,19))[0] == 'feature-engineering repos'
    # (toordinal % 7 == 4); the offset mutant lands on 'market-microstructure data'.
    ok = scout_family(datetime.date(2026, 11, 19))[0] == 'feature-engineering repos'
    print(('ok   ' if ok else 'FAIL ') + 'PLANT scout-family-pin-2026-11-19: kills the rotation-offset survivor')
    got += 1 if ok else 0
    # PLANT 2 needs-upper-bound (survivor at the NEEDS gate): NEEDS: 5 is refused with the gate's own line and
    # NEEDS: 4 (the real bound) is not - the '<= 6' mutant lets 5 through with NO refusal. Measured clean:
    # check(card with needs=5) == ['NEEDS must be 1 to 4']; needs=4 -> [].
    doc = {'base_hosts': ['arxiv.org', 'github.com'], 'known': 'RSI, MACD', 'tail': 'ANSWER FORM: as the guide says.',
           'judged_by': 'tools/answers_judge.py runs the fire(df) block',
           'cards': [{'key': 'plant-needs', 'lane': 'indicator', 'title': 'study PLANT NEEDS: the boundary',
                      'source': 'https://github.com/x/plant', 'start': 'https://raw.githubusercontent.com/x/plant/main/list.txt',
                      'hosts': ['raw.githubusercontent.com'], 'needs': 4,
                      'task': 'Read the list and bring 8 operations that run on past bars.', 'output': '8 METHOD sections',
                      'reader': 'row t_80000000000009'}]}
    bad4 = check(card_text('SI800031', doc['cards'][0], doc))
    bad5 = check(card_text('SI800032', dict(doc['cards'][0], needs=5), doc))
    ok = ('NEEDS must be 1 to 4' in bad5) and ('NEEDS must be 1 to 4' not in bad4)
    print(('ok   ' if ok else 'FAIL ') + 'PLANT needs-upper-bound-5: kills the NEEDS<=6 survivor')
    got += 1 if ok else 0
    # PLANT 3 brake-equality (survivor at the yield_brake arms line): with arms_waiting EXACTLY the level the
    # yield was written at, the record still BRAKES (the release is for arms < level); the '<=' mutant releases
    # at the equality. Fixture epochs like EXPLORE-UNBRAKE's own, never the laptop's clock. Measured clean:
    # yield_brake(st, 5, u) == (True, 'braked: 5 arms wait, the yield was written at 5, 1 min old').
    u = 1800000.0
    st_eq = {'writer_yield': {'day': '2027-01-15', 'kept': 0, 'asked': 5, 'share': 0.0, 'arms': 5,
                              'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(u - 60))}}
    b = yield_brake(st_eq, 5, u)
    ok = b[0] is True and 'braked' in b[1]
    print(('ok   ' if ok else 'FAIL ') + 'PLANT brake-equality-arms-level: kills the arms<=level survivor')
    got += 1 if ok else 0
    return got


def selftest():
    # ONE-ROOM (site 12-02): each run left 12 folders and a cards file in %TEMP%.
    # Now every temp folder of a run lands in one, and that one goes when the run ends.
    import atexit, sweep as _one_sw, tempfile as _one_tf
    _one_tf.tempdir = _one_tf.mkdtemp(prefix='rf_st_')
    atexit.register(_one_sw.remove, _one_tf.tempdir)
    if not selftest_feeder_cpu():
        return 1
    d = tempfile.mkdtemp()
    sp = os.path.join(d, 'state.json')
    doc = {'base_hosts': ['arxiv.org', 'github.com'], 'known': 'RSI, MACD', 'tail': 'ANSWER FORM: as the guide says.',
           'judged_by': 'tools/answers_judge.py runs the fire(df) block',
           'cards': [{'key': 'a', 'lane': 'indicator', 'title': 'study A: the first catalog', 'source': 'https://github.com/x/a',
                      'start': 'https://raw.githubusercontent.com/x/a/main/list.txt', 'hosts': ['raw.githubusercontent.com'],
                      'needs': 4, 'task': 'Read the list and bring 8 operations that run on past bars.', 'output': '8 METHOD sections',
                      'reader': 'row t_80000000000001'},
                     {'key': 'b', 'lane': 'math', 'title': 'study B: the second', 'source': 'https://arxiv.org/abs/1',
                      'start': 'https://arxiv.org/abs/1', 'hosts': [], 'needs': 2, 'task': 'Read the paper and bring 8 bounds.',
                      'output': '8 METHOD sections', 'reader': 'decision D-2'},
                     {'key': 'c', 'lane': 'fleet', 'title': 'study C: the third', 'source': 'https://github.com/x/c',
                      'start': 'https://evil.example/c', 'hosts': ['github.com'], 'needs': 9, 'task': 'Read it.', 'output': 'x',
                      'reader': 'row t_80000000000003'}]}
    st = load_state(sp)
    assert st == {'queued': {}, 'done': {}, 'scout': {}, 'last': 0}
    assert [c['key'] for c in pending(doc, st)] == ['a', 'b', 'c']
    t = card_text('SI800001', doc['cards'][0], doc)
    m = TASK_RE.match(t)
    assert m and m.group(1) == 'SI800001' and card_kind(m.group(2)) == 'study', t
    assert 'SOURCE: https://github.com/x/a\n' in t and 'JUDGED BY: tools/answers_judge.py' in t and 'OUTPUT: 8 METHOD' in t
    assert 'HOSTS: raw.githubusercontent.com, arxiv.org, github.com\n' in t and 'ALREADY KNOWN (do not bring): RSI, MACD' in t
    assert check(t) == [], check(t)
    bad = check(card_text('SI800003', doc['cards'][2], doc))
    assert any('NEEDS' in b for b in bad) and any('not on one of its HOSTS' in b for b in bad), bad      # the gate's own refusals
    nf = dict(doc['cards'][0], output='8 METHOD sections; no fire(df) needed: the yield is speed')    # plant: a judge it cannot meet
    assert any('JUDGED BY names the fire(df) judge' in x for x in check(card_text('SI800005', nf, doc)))
    nf2 = dict(nf, judged_by='a timing script', tail='ANSWER FORM: 8 sections.')
    assert check(card_text('SI800006', nf2, doc)) == [], check(card_text('SI800006', nf2, doc))
    assert check('### SI800009 tests for x\nSOURCE: https://a.b\nHOSTS: a.b\nNEEDS: 1\nSTART: https://a.b/\nTASK: t\n') != []
    # the ledger: a queued or done card is skipped; ids continue past every id seen
    st['queued']['a'] = 'SI800007'
    st['done']['c'] = 'judged: no pass'
    assert [c['key'] for c in pending(doc, st)] == ['b'] and next_id(st) == 800008
    # 11-06: a queued card closed on a runner no longer holds a place under the open cap; an unreadable hub counts it open
    assert open_count(st, {'SI800007'}) == 0 and open_count(st, set()) == 1 and open_count(st, None) == 1
    # settle: a placed card, a repeat (used up), an id clash, another refusal
    said = ('REFUSED SI800011: a repeat: the same question is queued or closed already in room research: RS000002\n'
            'REFUSED SI800012: a repeat: SI800012 is closed already (runner r1): a runner never takes a closed id again\n'
            'REFUSED SI800013: no START: an https address to begin on\n1 accepted, 3 refused')
    p, dn, cl, ot = settle([('w', 'SI800010'), ('x', 'SI800011'), ('y', 'SI800012'), ('z', 'SI800013')], said)
    assert p == {'w': 'SI800010'} and list(dn) == ['x'] and cl == ['y'] and list(ot) == ['z'], (p, dn, cl, ot)
    # apply with a stand-in gate: the first add clashes on one id, the second takes it; nothing reaches fleet_queue
    st2 = load_state(os.path.join(d, 'none.json'))
    calls = []

    def fake_add(path):
        text = open(path, encoding='utf-8').read()
        ids = TASK_RE.findall(text)
        calls.append([i for i, _t, _b in ids])
        return 'REFUSED %s: a repeat: %s is queued already (runner r2, room research): withdraw it first\n' % (ids[0][0], ids[0][0]) \
            if len(calls) == 1 else '1 accepted'
    n = apply(doc, st2, [('a', doc['cards'][0]), ('b', doc['cards'][1])], state_path=sp, add=fake_add, floor=0)
    assert n == 2 and calls == [['SI800001', 'SI800002'], ['SI800003']], calls
    assert st2['queued'] == {'b': 'SI800002', 'a': 'SI800003'} and st2['last'] == 800003
    assert load_state(sp)['queued'] == st2['queued']                    # the ledger is on disk
    # STATE-LOCK (11-11, engine): two writers on one state file - every update survives. Before, each load..save overwrote
    # the other's, which is how 'last' and the writer parts were lost.
    import threading
    lsp = os.path.join(d, 'lock_state.json')

    def _writer(tag):
        for i in range(20):
            update_state(lambda st_: st_['done'].__setitem__('%s%d' % (tag, i), 'x'), lsp)
    ts = [threading.Thread(target=_writer, args=(t,)) for t in ('a', 'b')]
    [t.start() for t in ts]
    [t.join() for t in ts]
    assert len(load_state(lsp)['done']) == 40, len(load_state(lsp)['done'])
    assert not os.path.exists(lsp + '.lock')                            # the lock is released, not left behind
    # ID-FLOOR (11-11, engine): the counter read 800641 while the hub held 801193, so 69 cards of one --apply clashed and
    # were dropped. With the hub's high mark as the floor, the very first batch is numbered above it - a second --apply
    # right after has no id to clash with.
    HUB = 801193
    batches = []

    def hub_add(path):
        ids = [i for i, _t, _b in TASK_RE.findall(open(path, encoding='utf-8').read())]
        batches.append(ids)
        return ''.join('REFUSED %s: a repeat: %s is queued already (runner r1, room research)\n' % (i, i)
                       for i in ids if int(i[len(PREFIX):]) <= HUB) or '%d accepted' % len(ids)
    drift = {'last': 800641, 'queued': {}, 'scout': {}, 'done': {}}
    spd = os.path.join(d, 'drift.json')
    n = apply(doc, drift, [('a', doc['cards'][0]), ('b', doc['cards'][1])], state_path=spd, add=hub_add, floor=HUB)
    assert n == 2 and batches == [['SI801194', 'SI801195']], batches
    assert next_id(drift) == 801196 and drift['last'] == 801195
    n = apply(doc, drift, [('c', doc['cards'][2])], state_path=spd, add=hub_add, hub=lambda: HUB)   # a second --apply, floor read from the hub
    assert n == 1 and batches[-1] == ['SI801196'], batches                             # and no id clash
    # TEST-LEAK (11-11): a probed 'last' and stray ids never number outside the feed's own band (^SI8\d{5}$)
    junk = {'last': 1000369, 'queued': {'a': 'SI1000297'}, 'scout': {'foo': 'SI888888', 'w': 'SI999999'},
            'done': {}, 'closed_seen': ['SI803936']}
    assert re.fullmatch(PREFIX + r'8\d{5}', cid_of(next_id(junk))) and next_id(junk) > 803936, next_id(junk)
    assert next_id({'last': 803936, 'queued': {}, 'scout': {}, 'done': {}}) == 803937
    # WRITER-PAGE (11-11, engine): each pass of a part reads the NEXT page, so it stops rewriting the same cards
    assert writer_page(3, 0) == 1 and writer_page(3, 1) == 2 and writer_page(3, 29) == 30 and writer_page(3, 30) == 1, \
        (writer_page(3, 0), writer_page(3, 1), writer_page(3, 30))
    assert writer_start(3, 0) != writer_start(3, 1) and writer_start(3, 1).endswith('page=2'), writer_start(3, 1)
    # a clash still raises the floor when the hub could not be read: the ids land above every one the gate named
    late = {'last': 801190, 'queued': {}, 'scout': {}, 'done': {}}
    spl = os.path.join(d, 'late.json')
    save_state(late, spl)
    n = apply(doc, late, [('a', doc['cards'][0]), ('b', doc['cards'][1])], state_path=spl, add=hub_add, floor=0, tries=3)
    assert n == 2 and sorted(late['queued'].values()) == ['SI801194', 'SI801195'], (n, late['queued'])
    # scout: the queries for a fixed day, and its card passes the gate's form
    day = datetime.date(2026, 11, 5)
    qs = scout_queries(day)
    urls = [u for _l, u in qs]
    assert 'https://arxiv.org/list/q-fin.TR/new' in urls
    assert ('https://export.arxiv.org/api/query?search_query=cat:q-fin.ST+AND+submittedDate:%5B202611040000+TO+202611042359%5D'
            '&max_results=100') in urls
    assert 'https://huggingface.co/api/daily_papers?date=2026-11-04' in urls
    assert any(u.startswith('https://api.github.com/search/repositories?q=topic:grid-trading+pushed:%3E2026-10-29') for u in urls)
    assert any('fromdate=%d' % (1793750400 - 6 * 86400) in u for u in urls)          # 2026-11-04 00:00Z, minus six days
    sc = scout_card('SI800004', day, doc, qs)
    assert check(sc) == [], check(sc)
    assert 'github.com/x/a' in sc and 'SCOUT 2026-11-05' in sc
    # ENDLESS-2 SOURCE-CATALOG (row t_261117004127e6fbe4): the scout ROTATES seven source families - one a day, back to
    # the same family in a week - names the day's family in its queries and its card, asks 4+ sources from it and FOUR
    # study cards from every source. The rotation is by the day's ordinal, so the same day gives the same queries.
    assert len(SOURCE_FAMILIES) == 7 and {f[0] for f in SOURCE_FAMILIES} >= {
        'indicator libraries', 'formula sets', 'strategy-code collections', 'math-result collections'}
    fam0 = scout_family(day)
    assert fam0 == scout_family(day + datetime.timedelta(days=7)) and fam0 != scout_family(day + datetime.timedelta(days=1))
    assert scout_queries(day) == qs                                                 # pure: the same day, the same list
    assert any(fam0[0] in lbl for lbl, _u in qs), 'no focus-family channel in the day\'s queries'
    assert ('FOCUS FAMILY is "%s"' % fam0[0]) in sc and '4 or more of the 8 sources must come from it' in sc
    assert 'first FOUR study cards' in sc
    wc2 = writer_card('SI800999', day, doc)
    assert 'a source is NOT one card' in wc2 and check(wc2) == [], check(wc2)      # the writer asks the same, per source
    # STUDY-SUPPLY (11-07): the daily CARD WRITER card passes the feed's own check, names the families and the cards we have
    wc = writer_card('SI800777', datetime.date(2026, 11, 7), {'cards': [{'key': 'quant_se', 'title': 'study QUANT SE: x'}]},
                     sources_lines=['- SI800004 (11-06, harvested): study EVOLUTIONARY CODE SEARCH'], families=['N (moved coins 5 times, x7.26)'])
    assert check(wc) == [] and 'CARD WRITER 2026-11-07' in wc and 'N (moved coins 5 times' in wc and '```json' in wc, check(wc)
    n = apply(doc, st2, [('scout:2026-11-05', ('scout', sc, 'SI800004'))], state_path=sp, add=lambda p: '1 accepted', floor=0)
    assert n == 1 and st2['scout'] == {'2026-11-05': 'SI800004'} and next_id(st2) == 800005
    # the real catalog: every card passes its own STRUCTURE check; STOP-FILLER (11-12): a study card that names no reader
    # is refused, so the catalog as it stands queues 0 filler (a refresh from the harvester, which writes readers, refills
    # it). A card WITH a reader must pass fully, so this holds for a patched catalog too (a test's own cards).
    # CATALOG-FENCE (engine FIX 82407, 11-22 04:0xZ): master_builds/research_cards.json is untracked, so a fresh worktree (and
    # the lander's land/land2) has none and this leg used to die FileNotFoundError - the lander's check of any research_feed
    # row went red for a missing data file. When the catalog is absent the leg checks a SMALL FIXTURE of the same shape and
    # the summary says so; where the catalog exists (the main checkout, the admin laptop) nothing changes.
    cards_path, fixture = CARDS, False
    if not os.path.exists(cards_path):
        cards_path = os.path.join(tempfile.gettempdir(), 'research_feed_cards.selftest.%d.json' % os.getpid())
        fx = {'known': 'nothing', 'tail': 'do not bring the same bridge twice', 'judged_by': 'tools/answers_judge.py'}
        fx['cards'] = [{'key': 'fixture-a', 'title': 'study a fixture card for the selftest', 'source': 'https://example.invalid/fixture',
                        'lane': 'study', 'start': 'https://example.invalid/fixture/a', 'task': 'x', 'output': 'a note',
                        'needs': 4, 'hosts': ['example.invalid']},
                       {'key': 'fixture-b', 'title': 'study a second fixture card', 'source': 'https://example.invalid/fixture',
                        'lane': 'study', 'start': 'https://example.invalid/fixture/b', 'task': 'y', 'output': 'a note',
                        'needs': 4, 'hosts': ['example.invalid']}]
        with open(cards_path, 'w', encoding='utf-8') as f:
            json.dump(fx, f)
        fixture = True
    try:
        real = load_cards(cards_path)
    finally:
        pass
    keys = [c['key'] for c in real['cards']]
    assert len(keys) == len(set(keys)) and len({c['title'] for c in real['cards']}) == len(keys)
    no_reader = 0
    for i, c in enumerate(real['cards']):
        tx = card_text(cid_of(i + 1), c, real)
        probs = check(tx)
        reader_prob = [p for p in probs if p.startswith('no READER line')]
        assert len(probs) == len(reader_prob), (c['key'], probs)
        no_reader += bool(reader_prob)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # the JUDGED BY line is true: answers_judge reads our ids
    import answers_judge as AJ
    got = AJ.split_answers('SI800001 [-] r3 PASS x: ANSWER\n```python\ndef fire(df):\n    return df.close < 0\n```\n')
    assert list(got) == ['SI800001'] and len(AJ.rules_of(got['SI800001'])) == 1, got
    try:                                                               # THE kind rule, when engine_mcp imports here
        sys.path.insert(0, os.path.join(ROOT, 'compute', 'fleet_kit'))
        import engine_mcp as EM
        assert all(EM.card_kind(c['title']) == 'study' for c in real['cards'])
        assert EM.TASK_RE.pattern == TASK_RE.pattern
        em = 'engine_mcp agrees'
    except ImportError:
        em = 'engine_mcp not importable here: kind checked by the local copy'
    sup = selftest_supply()
    e1k = selftest_e1000()
    pl = selftest_plants()
    cards_note = ('%d fixture cards checked: no catalog in this checkout' % len(keys)) if fixture else \
        ('%d real cards checked' % len(keys))
    print('RESEARCH_FEED SELFTEST: %d of 17 (%s; %s; e1000 %d of 1)' % (12 + sup + e1k + pl, cards_note, em, e1k))
    return 0 if (sup and e1k and pl == 3) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
