#!/usr/bin/env python3
"""autopilot.py - keeps the OFFLINE hunter and optimizer working without a person, and writes the results on the scoreboard (engine, 2026-11-01).

The admin 11-01: no more live tests with the bot agent; "keep testing on the optimizer and hunter alone". This is the part of the leader's job that repeats: when a coin's best stack
(scoreboard.json, field `knobs`) has not been hunted yet in a family, and the loop box has room, start the next round; when a round has finished, write what it found.

One `step` does, in order:
  1. HARVEST: for every finished hunt home (`~/engine_loop/ap_*`, no controller left, a `done after` line in its run.log) not yet recorded: read the final holdout line and the
     adopted knobs; if the holdout has more better than worse accounts and a block-bootstrap p under the looks-corrected bar (looks assumed 8 = the strict side), add a scoreboard row
     (bot column: 'offline only'); otherwise record 'no gain' in autopilot_state.json. NOTHING is sent to the bot.
  2. START (at most one round per step): coins in rotation XRP, DOGE, ADA, NEAR, ENA; families in order CS_ (every ladder number x0.85 and x1.15), ALL (the whole arm table, screened),
     MECH (time of day, weekday, re-entry, take-profit variants); a (coin, stack, family) is run once. Start only when no controller of that coin runs, fewer than 2 controllers run in
     all, and fewer than POOL_MAX runs are open in the personal pool. The start is `tools/hunt_start.py start` (11 placeholder rounds, own home, explicit base).

    python tools/autopilot.py step [--dry]     one pass (the orchestrator calls it every cycle)
    python tools/autopilot.py status           what was started and what was recorded
    python tools/autopilot.py --selftest
"""
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOME = os.path.expanduser('~/B4L/agents/engine')
STATE = os.path.join(HOME, 'autopilot_state.json')
TIMES = os.path.join(HOME, 'autopilot_step_times.json')     # ORCH-CYCLE-SLOW: the step's phase seconds, for the next slice


def _marks(path=TIMES):
    """ORCH-CYCLE-SLOW (11-13, site's word): INSTRUMENTATION ONLY - each phase's seconds are written to TIMES as the step
    goes, so the next orchestration cycle names where its autopilot time went (the stage table only knows the total). No
    send, no order, no timing of the work itself changes: a mark is a clock read and a small file write."""
    state = {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 't0': time.time(), 'phases': {}}

    def mark(name):
        now = time.time()
        state['phases'][name] = round(now - state['t0'], 1)
        state['t0'] = now
        try:
            tmp = os.fspath(path) + '.tmp'
            with open(tmp, 'w', encoding='utf-8') as f:
                json.dump(state, f, indent=1)
            os.replace(tmp, path)
        except OSError:
            pass
    return mark
BOARD = os.path.join(HOME, 'scoreboard.json')
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
COINS = ['XRP', 'DOGE', 'ADA', 'NEAR', 'ENA']
# 11-04 (the admin: "run 25 hunters"): every family had run on the five 3m wide tags and the hunter sat at one controller. The fund's
# other live tags join, named by their label (the tag without '_C'); each starts from its own live settings (knobs {}), not from a
# 3m stack, because a 3m pick is not a pick for another timeframe. tag_of / label_of map between the two names.
OWN_TAGS = ['XRP6mW', 'XRP9mT', 'DOGE9mW', 'ADA6mT', 'ADA26mW', 'NEAR26mW']
# 11-05 (engine, "push full power"): DOGE 9m tight and ADA 3m tight, live wt tags never hunted, join the same way
OWN_TAGS += ['DOGE9mT', 'ADA3mT']
COINS += OWN_TAGS
N_ONLY = 'N1_,N2_,N3_,N4_'          # 11-06 N-COVERAGE: the signal-length arms (12 + BASE): a round of 13 jobs
N_STARTS_PER_STEP = 3               # HUNT-THROUGHPUT (11-13): rounds of ANY family, one a coin, up to this many a step while the
                                    # job room holds (13 jobs a round, POOL_MAX 50 -> 3); the old rule was three N rounds but ONE a step
                                    # for every other family, which is how 168 research arms waited at one round's pace
POOL_PER_ROUND = 13                 # HUNT-ROOM: the jobs one more (packed) round adds to the lock while the step decides how many to start


def tag_of(coin):
    return coin + '_C' if coin in OWN_TAGS else coin + '_3mW_C'


def label_of(tag):
    # a tag is '<coin>_3mW_C' or '<coin>3mW_C' (tag_of_key drops the underscore) or '<coin>_C';
    # strip the suffix so 'ENA3mW_C' and 'ENA_3mW_C' both map to coin 'ENA', never 'ENA_' (audit T2)
    if tag.endswith('_3mW_C'):
        return re.sub(r'_3mW_C$', '', tag)
    if tag.endswith('3mW_C'):
        return re.sub(r'3mW_C$', '', tag)
    return re.sub(r'_C$', '', tag)


# 11-06 N-COVERAGE (engine): every live WaveTrend tag of the bot's catalog is a coin of the hunt, not a hand list (47 live, 16 hunted).
# tools/live_tags.py reads the names (the box's catalog copy, or the laptop's hourly cache of them); the hand lists above stay as the floor.
try:
    import live_tags as LT
    _NEW = [label_of(t) for t in LT.tags() if label_of(t) not in COINS]
except Exception:                                  # noqa: BLE001 (no catalog and no cache: the hand lists stand)
    LT, _NEW = None, []
OWN_TAGS += _NEW
COINS += _NEW
# 11-11 FUND-RETIRED (engine): the bot puts no money on the fund-retired 26m tags (config_ingest _FUND_RETIRED_WT, admin GO
# 09-26), yet two of the six hunt controllers ran on them (ADA 26m T, DOGE 26m T): a hunt there can never ship a gain.
try:
    from fund_ranked import FUND_RETIRED
except Exception:                                  # noqa: BLE001
    FUND_RETIRED = {'ADA26mT_C', 'ADA26mW_C', 'DOGE26mT_C', 'DOGE26mW_C', 'ENA26mT_C', 'ENA26mW_C', 'NEAR26mT_C'}
COINS[:] = [c for c in COINS if tag_of(c) not in FUND_RETIRED]


def tf_minutes(coin):
    m = re.match(r'^[A-Z]+(\d+)m', coin)
    return int(m.group(1)) if m else 3


def n_order(coins):
    """the coins an N round tries first: the longest timeframes first (fewest bars: a round is quickest and more tags are covered per day),
    1m last; then by name"""
    return sorted(coins, key=lambda c: (-tf_minutes(c), c))


N_LINE = os.path.join(HOME, 'n_coverage.txt')


def n_coverage_line(done, table=None):
    """one line for the N-COVERAGE row: how many tags the signal-length arms have run on, and how often N moved a coin (family table)"""
    n = sum(1 for c in COINS if n_hunted(c, done))
    try:
        moved = int((json.load(open(table or FAMILY_TABLE, encoding='utf-8')).get('families') or {}).get('N', {}).get('moved', 0))
    except (OSError, ValueError, AttributeError, TypeError, OverflowError):
        moved = 0
    return 'N-COVERAGE %s: %d of %d live tags N-hunted, %d never; N moved coins %d times' % (time.strftime('%m-%d %H:%MZ', time.gmtime()), n, len(COINS), len(COINS) - n, moved)


def n_hunted(coin, done, worlds=None):
    """True when the signal-length arms have run on this coin in the WORLD LIVE TRADES NOW: an N round, or the ALL round.
    WORLD-RERUN (engine 11-11): an N entry from an older world no longer counts, so a world move re-opens the N family too."""
    w = world_key(coin, worlds)
    for t in done:
        parts = str(t).split('|')
        if len(parts) < 3 or parts[0] != coin or parts[2] not in ('N', 'ALL'):
            continue
        if len(parts) >= 4 and w and parts[3] != w:
            continue                                    # that N round measured an older world: not coverage any more
        return True
    return False
FAMILIES = [('CS_', 'CS_'), ('ALL', ''), ('MECH', 'TOD,DOW,RE1,RE2,TPSS,TPSL125'), ('ADG', 'ADG'), ('ADL', 'ADL')]   # 11-03 ADL: the fleet's linear add spacing (invent LADDER_35/40, engine B4L_ADD_LIN)   # 11-02 ADG: the fleet's geometric add spacing (A044, engine B4L_ADD_GEOM)
FAMILY_TABLE = os.path.join(HOME, 'family_table.json')
# THE HOLD (11-04, MATH STUDY v2 S1b: the knob rounds' picks mostly do not carry from the selection period to the next,
# PBO 0.38-0.57 on XRP, DOGE, NEAR; and the forecast lean was off in every round): while this file exists, step starts
# no round. Its text says why. Delete it to start rounds again.
HOLD = os.path.join(HOME, 'AUTOPILOT_HOLD')
# 11-06: one coin held while a study row runs on it (engine-math's XRP 9m tight core transfer: no controller of that tag may
# run meanwhile). One line per coin label ("XRP9mT why"); the other coins start as usual. Delete the line to free the coin.
HOLD_COINS = os.path.join(HOME, 'AUTOPILOT_HOLD_COINS')


def held_coins(path=None):
    try:
        return {ln.split()[0] for ln in open(HOLD_COINS if path is None else path, encoding='utf-8') if ln.strip() and not ln.lstrip().startswith('#')}
    except OSError:
        return set()


def top_family(path=None):
    """('TOP', prefixes): the arm families that already moved a coin somewhere (tools/family_table.py), most wins first, so a new
    stack tries the kinds of change that won before the whole arm table (11-02, the admin: the loop must evolve, not burn).
    None without a table or a winner."""
    try:
        fam = json.load(open(FAMILY_TABLE if path is None else path, encoding='utf-8')).get('families') or {}
    except (OSError, ValueError, TypeError):
        return None
    won = [f for f, d in sorted(fam.items(), key=lambda kv: (-kv[1].get('moved', 0), -kv[1].get('held', 0), kv[0])) if d.get('moved', 0) > 0]
    return ('TOP', ','.join(won)) if won else None


RESEARCH_ARMS = os.path.join(HOME, 'research_arms.json')      # tools/research_harvest.py: {asset: {RS_<card>_<n>: {env knob: value}}}
WORLD_STAMPS = os.environ.get('B4L_WORLD_STAMPS') or '~/engine_loop/world_stamps.json'   # world_sync.sync writes it on the box


def research_family(coin, path=None):
    """('RS<digest of its arm ids>', 'RS_') when passed study answers gave this coin arms, else None. The digest is in the label, so a new
    arm set is a new round for the coin (done is keyed by the label), and an old set is not run twice."""
    import hashlib
    try:
        # 11-11 RS-COIN (engine): the arms file is keyed by the coin (xrp, ada...), the label by the tag (XRP6mT): look up the
        # coin's letters, so every tag of a coin gets its study arms (before, only the five plain 3m wide labels matched)
        arms = json.load(open(RESEARCH_ARMS if path is None else path, encoding='utf-8')).get(re.match(r'[A-Za-z]+', str(coin)).group(0).lower()) or {}
    except (OSError, ValueError, AttributeError, TypeError):
        return None
    ids = sorted(a for a in arms if str(a).startswith('RS_'))
    return ('RS' + hashlib.sha1(','.join(ids).encode()).hexdigest()[:8], 'RS_') if ids else None   # AUDIT-FIX: 4 hex (16 bits) collided two real arm sets


def families():
    # 11-11 RS-FIRST (engine, the admin: "you allready have one to improve the indicator"): the fleet's study answers (RS arms,
    # research_harvest) ran 0 rounds in five days because TOP went first on all 40 tags. An RS set is one small round per
    # coin and arm set (about 7 jobs), so it goes first and fits beside a big round under coin_hunt's JOB_CAP.
    top = top_family()
    return [('RS', 'RS_')] + ([top] if top else []) + FAMILIES


try:                                            # RSI-H4's reader (tools/hunt_yield.py): the fleet's one yield table
    import hunt_yield as HY
except ImportError:                             # when tools/ is not the script dir (a package import), take it as a package
    try:
        from tools import hunt_yield as HY
    except ImportError:                         # no reader here: the deal keeps its old order until one exists
        HY = None


def _num(v, default):
    """a finite float from a meter cell, else `default` (AUDIT-FIX t_261203183614a22cd9: a NaN, an infinity or a non-number is
    not a measurement - int()/float() of one raised instead of falling back, and a NaN silently poisoned a sort key)"""
    try:
        f = float(v)
    except (TypeError, ValueError, OverflowError):
        return default
    return f if math.isfinite(f) else default


def yield_table(st, rows, now=None, days=7):
    """({family: {'gain','rounds','yield','prior'}}, prior, {tag: {'gain','rounds'}} - the RS cells rs_order ranks by) from tools/hunt_yield.meter over a sliding `days`
    (HUNT-YIELD-DEAL, row t_2611131410249368da). The meter's `passes` are the rounds that reached a holdout line (a scoreboard
    row) - the brief's 'gain'. A family with fewer than five rounds in the window counts at the prior mean (all rounds pooled);
    with no rounds at all the prior is 0.5, so the deal keeps its old order until the fleet has measured something."""
    import datetime as dt
    now = time.time() if now is None else now
    if HY is None:
        return {}, 0.5, {}
    m = HY.meter(st, rows, dt.datetime.fromtimestamp(now, dt.timezone.utc), days=days)
    tab, gains, rounds = {}, 0, 0
    for fam, d in (m.get('families') or {}).items():
        t = d.get('total') or {}
        n, k = int(_num(t.get('rounds'), 0)), int(_num(t.get('passes'), 0))
        tab[fam + '_' if fam == 'CS' else fam] = {'gain': k, 'rounds': n}   # the meter says CS; the autopilot's family is CS_
        gains += k
        rounds += n
    prior = (gains / float(rounds)) if rounds else 0.5
    for t in tab.values():
        t['yield'] = (t['gain'] / float(t['rounds'])) if t['rounds'] >= 5 else prior
        t['prior'] = t['rounds'] < 5
    rs = {}
    for tag, c in (((m.get('families') or {}).get('RS') or {}).get('cells') or {}).items():
        rs[tag] = {'gain': int(_num(c.get('passes'), 0)), 'rounds': int(_num(c.get('rounds'), 0))}
    return tab, prior, rs


def deal_families(fams, yld=None, prior=0.5):
    """the deal order: every family but RS by its measured yield, highest first; a family with no window entry counts at the
    prior; RS LAST, it fills the job room the higher-yield rounds leave (row t_2611131410249368da). With no data at all the
    given order stands (RS still last), so the unmeasured fleet behaves as before this change."""
    yld = yld or {}
    p0 = _num(prior, 0.5)

    def key(i_f):
        i, (fam, _only) = i_f
        v = (yld.get(fam) or {}).get('yield')
        v = p0 if v is None else _num(v, p0)
        return (1 if fam == 'RS' else 0, -v, i)
    return [f for _i, f in sorted(enumerate(fams), key=key)]


def rs_order(coins, hits=None, prior=0.05):
    """RS coins by their own prior hits in the window (a coin with no RS round counts at the RS prior): the card's study PASS is
    not exposed as a number anywhere the autopilot can read, so prior hits are the ranking the brief allows ('... or prior
    hits'). A coin with the same smoothed rate keeps its fund order."""
    hits = hits or {}
    p0 = _num(prior, 0.05)

    def key(i_c):
        i, c = i_c
        h = hits.get(c) or {}
        g, n = _num(h.get('gain'), 0.0), _num(h.get('rounds'), 0.0)
        den = n + 5
        if den <= 0:                                     # AUDIT-FIX: a prior round count of -5 divided by zero
            return (float('inf'), i)
        return (-((g + p0 * 5) / den), i)
    return [c for _i, c in sorted(enumerate(coins), key=key)]



# HUNT-ROOM (11-11, the admin: "you placed on yourself and on the fleet many caps that now block your from preforming"): the
# start gate is the box's round lock, not a count of open runs (12 runs were 3 hunts, far under JOB_CAP 50) nor of controllers.
# pool_open() reads the jobs the lock holds and has in line; a new hunt starts while they leave room under coin_hunt's JOB_CAP
# (the admin's 10-30 number). An unreadable lock reads as full (no start).
POOL_MAX = 50              # = coin_hunt.JOB_CAP
MAX_CONTROLLERS = 40       # the box's process guard only (one controller a coin and tag); the lock's room gates the starts
LOOKS_ASSUMED = 8


def stack_key(knobs):
    return hashlib.sha1(json.dumps(knobs, sort_keys=True).encode()).hexdigest()[:10]


def best_stacks(rows):
    """{coin: knobs} the newest scoreboard row per coin that passes its numbers and carries `knobs` (a candidate that failed its bar is not hunted from)"""
    out = {}
    for r in rows:
        if r.get('knobs') is not None and not r.get('failed') and (r.get('boot_p') is not None and r['boot_p'] < 0.05 / max(1, int(r.get('looks') or 1)) and (r.get('better') or 0) > (r.get('worse') or 0)):
            out[r['coin']] = r['knobs']
    return out


SHIPPED = os.path.join(HOME, 'shipped.json')


def shipped(path=None):
    """{coin label: {knobs, mark}}: stacks sent to the bot whose values the box's catalog copy is seen to hold (engine writes it
    after the bot applies a ship and the copy is refreshed); a harvest row with those knobs is born `live`"""
    try:
        with open(SHIPPED if path is None else path, encoding='utf-8') as f:
            doc = json.load(f)
    except (OSError, ValueError):
        return {}
    return doc if isinstance(doc, dict) else {}   # AUDIT-FIX: a readable non-object (array/scalar/null) is no {label: {knobs, mark}}


def seeds(rows):
    """{coin: knobs} a round may start from: the coin's best_stacks row, else live's plain catalog ({}). 11-05: until now only the
    OWN_TAGS were seeded with {}, so a 3m wide coin whose only row failed (ADA) was never started from live's own settings."""
    return dict({c: {} for c in COINS}, **best_stacks(rows))


def live_marks(rows):
    """{coin: ship id} when the row best_stacks picks for the coin is already in live's catalog (field `live`, set by engine after
    the ship and after the box's catalog copy was seen to hold it). 11-04: the box copy holds XRP's, NEAR's and DOGE's sent stacks,
    so hunting from those knobs again would scale take-profits and ladder numbers twice; such a coin hunts from the plain catalog."""
    out = {}
    for r in rows:
        if r.get('knobs') is not None and not r.get('failed') and (r.get('boot_p') is not None and r['boot_p'] < 0.05 / max(1, int(r.get('looks') or 1)) and (r.get('better') or 0) > (r.get('worse') or 0)):
            if r.get('live'):
                out[r['coin']] = str(r['live'])
            else:
                out.pop(r['coin'], None)
    return out


FUND_RANKED = os.path.expanduser('~/B4L/agents/engine/fund_ranked.json')


def fund_rank(path=None):
    """{bot tag: place} of the fund's ranked WT list (tools/fund_ranked.py; the fund runs its top N), {} when unreadable"""
    try:
        with open(FUND_RANKED if path is None else path, encoding='utf-8') as f:
            doc = json.load(f)
        ranked = ((doc.get('families') or {}).get('wt') or {}).get('ranked')
        if not isinstance(ranked, list):
            return {}                                        # AUDIT-FIX: a truthy non-list (NaN, a number) is no ranking
        return {str(t): i + 1 for i, t in enumerate(ranked)}     # 1-based places (AUDIT-FIX t_261203183614a22cd9)
    except (OSError, ValueError, AttributeError, TypeError, OverflowError):
        return {}


def fund_first(coins, rank=None):
    """FUND-FIRST (11-11 11:3xZ, engine): the coins in the fund's ranked order, unranked ones after (their own order kept).
    V52 (ENA 3m W) and V53 (XRP 3m W) shipped today onto tags the fund does not run (STOPPED, bot 70006/70008): a gain
    there waits in the catalog. The fund runs exactly the top of this list (9 WT tags), so its tags are hunted first."""
    rank = fund_rank() if rank is None else rank
    unranked = max(rank.values(), default=0) + 1          # after every ranked place (1-based, AUDIT-FIX t_261203183614a22cd9)
    return sorted(coins, key=lambda c: rank.get(tag_of(c), unranked))   # stable: the old order inside each group


def world_stamps(run=None):
    """{tag: 8-hex world stamp} from the box, where world_sync.sync writes it (a tag's live trading settings), {} when it
    cannot be read. WORLD-RERUN (11-11): a round is keyed by the world it ran in, so a tag whose live settings moved -
    a ship, a mode change, the bot's own-N list - is hunted again instead of waiting for its stack to change."""
    try:
        txt = (run or ssh)('cat %s 2>/dev/null' % WORLD_STAMPS)
        d = json.loads(txt)
        # AUDIT-FIX: only a real 8-hex settings stamp is a world (a 0, a NaN, or an empty value is no stamp, not a world)
        return {str(k): str(v) for k, v in (d.get('tags') or {}).items() if re.fullmatch(r'[0-9a-fA-F]{8}', str(v))}
    except (OSError, ValueError, AttributeError, TypeError):
        return {}


def world_key(coin, worlds):
    """the tag's world stamp for the done key, '' when unknown (an unstamped key keeps the pre-11-11 behaviour).
    AUDIT-FIX t_261203183614a22cd9: a stamp that IS there is returned as its text, even 0 (an `or ''` read it as unknown)."""
    w = (worlds or {}).get(tag_of(coin))
    return '' if w is None else str(w)


def done_keys(started, worlds):
    """the entries to treat as done. Every entry also counts as its world-less form, so a state written with worlds still
    reads as done when the stamps are unreadable (no flood of re-runs from a missing file). An entry with no world is
    grandfathered into whatever world is current, so switching the rule on starts nothing by itself - world_sync
    reseed-states stamps the OLD world on the tags whose world moved, and only those start again. A stamped entry counts
    in the world it ran in plus its world-less form, which the world-keyed pick never equals once a stamp is known."""
    out = set()
    for e in started:
        out.add(e)
        parts = str(e).split('|')
        if len(parts) >= 3:
            base = '|'.join(parts[:3])
            out.add(base)
            w = (worlds or {}).get(tag_of(parts[0]))
            if w is not None and w != '' and len(parts) == 3:   # AUDIT-FIX: world 0 is a world, not "absent"
                out.add('%s|%s' % (base, w))
    return out


def reopen_families(started, worlds):
    """{coin: set(family)} the families that ran in an OLDER world than the one live trades now (their done entry carries
    another world's stamp). These are the world re-opens: their base moved under them, so the live setting is the stale one
    and they are the likelier gain. A family whose entry has no world is the reseed's grandfather case and is NOT here."""
    out = {}
    for e in started or []:
        parts = str(e).split('|')
        if len(parts) != 4:
            continue
        w = (worlds or {}).get(tag_of(parts[0]))
        if not w or parts[3] == w:
            continue
        out.setdefault(parts[0], set()).add(parts[2])
    return out


def more_this_step(picks, pick, n=N_STARTS_PER_STEP):
    """may this step start one more round? HUNT-THROUGHPUT (11-13): up to n rounds, ANY family, each a different coin (choose_next
    never returns a coin already picked or running); the job room is choose_next's own check. The old rule allowed three N rounds
    but only ONE of any other family a step, and that is what left 168 research arms waiting at a round's pace."""
    return bool(pick) and len(picks) < n


def choose_next(stacks, done, running_coins, n_controllers, pool_open, live=None, worlds=None, reopen=None, started=None,
                yld=None, prior=0.5, rs_hits=None):
    """(coin, knobs, family label, only) for the next round, or None. done = set of 'COIN|key|family' already started
    ('COIN|key|family|world' when the world is known). live = live_marks(rows): such a coin starts from the plain catalog
    ({}), keyed by its ship so its families run again. worlds = world_stamps(): the tag's world joins the key.
    reopen = reopen_families(): a world re-open goes AHEAD of a round that only has a new digest (engine 11-11), because the
    re-open's base moved while a digest round tests arms against a base that is still current. started = the RAW started
    list: the N-coverage question is asked of it, because done's grandfather form would hide an N round from an older world."""
    live = live or {}
    reopen = reopen or {}
    raw = done if started is None else started
    if n_controllers >= MAX_CONTROLLERS or pool_open >= POOL_MAX:
        return None
    rank = fund_rank()
    for want in (True, False):                 # first the world re-opens, then everything else (digest rounds included)
        for coin in fund_first(n_order(COINS), rank):  # 11-06 N-COVERAGE: the strongest family (x7.26) first, on every tag it never ran on; FUND-FIRST
            knobs = stacks.get(coin)
            if knobs is None or coin in running_coins or n_hunted(coin, raw, worlds):
                continue
            if ('N' in reopen.get(coin, ())) != want:
                continue
            key = 'LIVE' + live[coin] if coin in live else stack_key(knobs)
            w = world_key(coin, worlds)
            tag = '%s|%s|N%s' % (coin, key, '|' + w if w else '')
            if tag not in done:                                   # AUDIT-FIX: the N re-open path had no done guard (a duplicate start)
                return coin, ({} if coin in live else knobs), 'N', N_ONLY, tag
        for fam, only in deal_families(families(), yld, prior):   # HUNT-YIELD-DEAL: the measured yield decides the family order, RS last
            coins = fund_first(COINS, rank)            # FUND-FIRST: the fund's tags before the stopped ones
            if fam == 'RS':
                _ry = (yld or {}).get('RS', {}).get('yield')
                # AUDIT-FIX t_261203183614a22cd9: a MEASURED 0 yield is a measurement, not "no value" (only None is the prior)
                coins = rs_order(coins, rs_hits, prior if _ry is None else _ry)   # RS coins by prior hits
            for coin in coins:
                knobs = stacks.get(coin)
                if knobs is None or coin in running_coins:
                    continue
                fam_c, only_c = fam, only
                if fam == 'RS':                            # 11-06: study-answer arms, only for a coin that has some (its label carries the arm set)
                    rs = research_family(coin)
                    if not rs:
                        continue
                    fam_c, only_c = rs
                if (fam_c in reopen.get(coin, ())) != want:
                    continue
                key = 'LIVE' + live[coin] if coin in live else stack_key(knobs)
                knobs = {} if coin in live else knobs
                tag = '%s|%s|%s' % (coin, key, fam_c)
                w = world_key(coin, worlds)
                if w:
                    tag = '%s|%s' % (tag, w)
                if tag not in done:
                    return coin, knobs, fam_c, only_c, tag
    # 11-02: every family ran on every coin's stack and the hunter sat idle; a coin with no passing stack (XRP lost its fresh
    # reading, ADA misses the p bar) starts from another coin's stack. It still has to pass every holdout line and the fresh gate.
    for coin in COINS:
        if coin in stacks or coin in running_coins:
            continue
        for src in sorted(stacks):
            tag = '%s|%s|SEED%s' % (coin, stack_key(stacks[src]), src)
            w = world_key(coin, worlds)
            if w:
                tag = '%s|%s' % (tag, w)
            if tag not in done:
                return coin, stacks[src], 'SEED' + src, '', tag
    return None


def parse_holdouts(log):
    """every HOLDOUT line of a run.log as (base, hunted, better, worse, boot_p, n_eff), in order, or None without a 'done after' line.
    A hunt started from a stack writes two: the marginal one against that stack first, then the one against the plain default."""
    if 'done after' not in log:
        return None
    # 11-05: since 11-04 a hunt also logs the holdout of every arm it TRIED in a round (ap_DOGE_TOP_11041252: a rejected arm
    # read 14 / 10 at 18:33Z), and "every line must pass" dropped its passing final result (25 / 0, fresh 24 / 0) as no new
    # gain. Only the final lines count: the HOLDOUT lines after the hunt's last "round N:" line (a log with no round line
    # keeps every line, the old form).
    lines = log.splitlines()
    last_round = max([i for i, ln in enumerate(lines) if re.search(r' round \d+: ', ln)] or [-1])
    out = []
    for ln in lines[last_round + 1:]:
        m = re.search(r'HOLDOUT .*?default median ([-+]?[\d.]+), hunted knobs median ([-+]?[\d.]+), better (\d+) / worse (\d+).*?block-bootstrap p (\+?[\d.]+) \(n_eff ([\d.]+)', ln)
        if m:
            out.append((float(m.group(1)), float(m.group(2)), int(m.group(3)), int(m.group(4)), float(m.group(5)), float(m.group(6))))
    return out


def parse_final(log):
    """the LAST HOLDOUT line (against the plain default), else None"""
    h = parse_holdouts(log)
    return h[-1] if h else None


def passes(line, looks=LOOKS_ASSUMED):
    looks = max(1, int(_num(looks, LOOKS_ASSUMED)))     # AUDIT-FIX: looks=0 made 0.05 / looks a ZeroDivisionError
    return line[2] > line[3] and line[4] < 0.05 / looks


FRESH_LOOKS = 8          # every new candidate reads the same 24 fresh accounts again: the strict side, as LOOKS_ASSUMED
FRESH_STALE_S = 24 * 3600
# 11-02: XRP's knobs passed the holdout 25/0 and then lost on the 24 fresh accounts (10/14, p 0.79), so a holdout pass is not a candidate yet.
# The fresh reading runs in the hunt's own home (coin_hunt.py fresh, studies/FRESH_HOLDOUT_1102_PREREG.md), once against the plain default and,
# when the hunt started from a stack, once against that stack (what the hunt ADDED, file <tag>.fresh_m).
FRESH_REMOTE = r'''
cd ~/engine_loop/repo || exit 1
D="${1/#\~/$HOME}"; TAG="$2"; KEY="$3"; BASE="$4"
if [ -f "$D/$KEY.pid" ] && kill -0 "$(cat "$D/$KEY.pid")" 2>/dev/null; then echo "fresh running"; exit 0; fi
if [ -n "$BASE" ]; then set -- --base "$BASE"; else set --; fi
B4L_COIN_HUNT_HOME="$D" B4L_PURPOSE="autopilot fresh $D" nohup python3 -X utf8 tools/coin_hunt.py fresh "$TAG" "$@" > "$D/$KEY.log" 2>&1 &
echo $! > "$D/$KEY.pid"
echo "started pid $!"
'''


def _s2():
    """studies/stage2_ab (the fresh gate's statistics), imported from beside this repo"""
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'studies')
    if p not in sys.path:
        sys.path.insert(0, p)
    import stage2_ab
    return stage2_ab


def fresh_label(fr, looks=None):
    """'CONFIRMED' | 'NOT CONFIRMED' | 'NOT MEASURED' of a fresh reading under GATE-FIX (engine 12-03, row t_26120309432852f62e):
    stage2_ab.fresh_rule - hunted median above the default's, better > worse, no more deaths, and the CALENDAR p (fr['calendar'],
    stage2_ab.calendar_p: candidate minus live in calendar time) under 0.05 / looks, looks = the read's own count of distinct
    fresh reads in 14 days (fr['looks'], stage2_ab.fresh_looks) unless given. The old block-bootstrap p (fr['overlap']) no
    longer decides: 24 accounts that all run to one end share one market path, and it passed a zero-edge candidate ~40 % of
    the time (ledger l_2612030941354bdb38). A reading with no per-day curves is NOT MEASURED, never CONFIRMED."""
    try:
        return _s2().fresh_rule(fr if isinstance(fr, dict) else {}, looks=looks)[0]
    except Exception:                                    # noqa: BLE001 (a reading that cannot be judged is never a pass)
        return 'NOT CONFIRMED'


def fresh_verdict(fr, looks=None):
    """True only when fresh_label is CONFIRMED (the prereg's rule, GATE-FIX: the calendar p decides, looks counted)"""
    return fresh_label(fr, looks) == 'CONFIRMED'


def fresh_brief(fr):
    ov = fr.get('overlap') if isinstance(fr.get('overlap'), dict) else {}   # AUDIT-FIX: a truthy non-dict overlap (a list of records) is no {boot_p, n_eff}
    cal = fr.get('calendar') if isinstance(fr.get('calendar'), dict) else {}
    return {'at': time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), 'n': fr.get('n'), 'median': fr.get('median'), 'better': fr.get('better'), 'worse': fr.get('worse'),
            'deaths': fr.get('deaths'), 'boot_p': ov.get('boot_p'), 'n_eff': ov.get('n_eff'),
            'looks': FRESH_LOOKS if fr.get('looks') is None else fr.get('looks'),   # AUDIT-FIX: 0 looks is 0, not the default
            'verdict': fresh_label(fr), 'prereg': 'studies/FRESH_HOLDOUT_1102_PREREG.md',
            'calendar_p': cal.get('p'), 'mean_pp_day': cal.get('mean_pp_day'), 'ci_pp_day': cal.get('ci_pp_day'),
            'old_rule': (fr.get('old_rule') or {}).get('verdict')}


def fresh_state(st_json, now):
    """('done', reading) | ('wait', None) | ('start', None) from the text of <tag>.fresh(_m).json"""
    try:
        fs = json.loads(st_json)
    except ValueError:
        return 'start', None
    if fs.get('fresh'):
        return 'done', fs['fresh']
    sent = fs.get('holdout_sent') or {}
    if sent and now - float(sent.get('at') or 0) < FRESH_STALE_S:
        return 'wait', None
    return 'start', None


def fresh_gate(h, coin, base, may_start, dry=False):
    """('pass'|'fail'|'wait', {key: brief}, started) for one finished hunt home: every needed fresh reading must be CONFIRMED"""
    tag = tag_of(coin)
    keys = [('fresh', {})] + ([('fresh_m', base)] if base else [])
    out, started, waiting = {}, False, False
    for key, b in keys:
        kind, fr = fresh_state(ssh('cat %s/%s.%s.json 2>/dev/null' % (h, tag, key), timeout=60), time.time())
        if kind == 'done':
            out[key] = fresh_brief(fr)
            continue
        waiting = True
        if kind == 'start' and may_start and not started and not dry:
            q = lambda x: "'%s'" % str(x).replace("'", "'\\''")
            said = subprocess.run(['ssh', '-o', 'ConnectTimeout=20', 'vultr', 'bash -s -- %s %s %s %s' % (q(h), q(tag), q(key), q(json.dumps(b) if b else ''))],
                                  input=FRESH_REMOTE.replace('\r\n', '\n').encode(), capture_output=True, timeout=120, **NOWIN)
            started = b'started pid' in (said.stdout or b'')
    if waiting:
        return 'wait', out, started
    return ('pass' if all(v['verdict'] == 'CONFIRMED' for v in out.values()) else 'fail'), out, started


def load(path, default):
    try:
        return json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return default


DEAD_S = 1800      # a round home with no controller, no finish line and a run.log quiet this long died (killed, or lost)


def freed(started, coin, fam):
    """started without the rounds of this coin and family: 11-04 the NEAR26mW TOP round was killed (its sends lost in the
    09:49Z GitHub outage), stayed 'started', and choose_next never ran that family on NEAR26mW again"""
    return [t for t in started if not (t.split('|')[0] == coin and len(t.split('|')) > 2 and t.split('|')[2] == fam)]


def ssh(cmd, timeout=90):
    r = subprocess.run(['ssh', '-n', '-o', 'ConnectTimeout=20', 'vultr', cmd], capture_output=True, text=True, encoding='utf-8', errors='replace',
                       timeout=timeout, stdin=subprocess.DEVNULL, **NOWIN)       # -n: a box start never holds the ssh open (hunt_stall heal)
    out = r.stdout or ''
    return out if r.returncode == 0 else out + (r.stderr or '')   # a client warning must not corrupt a good read (AUDIT t_2612050521328ac700); a failed run keeps its error text


LOCK_JOBS = r'''python3 -c "import json,os;d=json.load(open(os.path.expanduser('~/engine_loop/round.lock')));print(sum(int(h.get('jobs') or 0) for k in ('holders','waiting') for h in (d.get(k) or {}).values()))"'''


def pool_open(run=None):
    """HUNT-ROOM: the jobs the box's round lock holds plus the jobs waiting in its line; 99 when it cannot be read"""
    try:
        return int((run or ssh)(LOCK_JOBS).strip().splitlines()[-1])
    except (ValueError, IndexError, OSError, subprocess.SubprocessError):
        return 99


def pool_runs():
    """the open runs on the personal pool (the gate before 11-11 HUNT-ROOM; kept for a reader that wants it)"""
    sys.path.insert(0, os.path.join(ROOT, 'studies'))
    env = dict(os.environ)
    import std_eval as E
    os.environ.clear()
    os.environ.update(env)
    repo = list(E.REPOS.values())[1]
    r = subprocess.run(['gh', 'run', 'list', '-R', repo, '--limit', '40', '--json', 'status'], capture_output=True, text=True, encoding='utf-8', errors='replace', **NOWIN)
    try:
        return sum(1 for x in json.loads(r.stdout or '[]') if x.get('status') != 'completed')
    except ValueError:
        return 99



LOG_MISSING = '@@B4L_NO_RUN_LOG@@'      # cat's failure prints this, so a home with no run.log is ABSENT, never an empty log
LOG_END = '@@B4L_LOG_END@@'             # a successful cat prints this, so a present log whose only line IS the sentinel is not read as missing


def read_logs(run, homes, timeout=90):
    """ORCH-CYCLE-SLOW (11-13 13:4xZ): every finished home's run.log in ONE ssh. The step's own phase marks measured the
    per-home round-trip at 69.4 s of a 95 s step ('harvest_homes'), one `ssh cat run.log` per home; this reads them all
    with a printed separator and splits them back, so N round-trips become 1. run= is the step's ssh, faked in tests.
    AUDIT-FIX t_261203183614a22cd9: a home whose run.log is missing is left OUT (cat prints LOG_MISSING, the home is
    skipped), because an empty string used to mean both 'no log' and 'an empty log'. AUDIT-FIX: a PRESENT log whose
    only line is the LOG_MISSING text is kept (the success marker LOG_END tells a real read from a failed cat)."""
    if not homes:
        return {}
    cmd = '; '.join('echo "== %s"; cat %s/run.log 2>/dev/null && echo "%s" || echo "%s"' % (h, h, LOG_END, LOG_MISSING) for h in homes)
    out = run(cmd, timeout=timeout) or ''
    got, cur = {}, None
    for ln in out.splitlines():
        if ln.startswith('== '):
            cur = ln[3:].strip()
            got[cur] = []
        elif cur is not None:
            got[cur].append(ln)
    res = {}
    for h, v in got.items():
        if v == [LOG_MISSING]:                             # cat failed: the home has no run.log
            continue
        if v and v[-1] == LOG_END:                         # a present log: drop the success marker
            v = v[:-1]
        res[h] = '\n'.join(v)
    return res

def step(dry=False):
    mark = _marks()                                      # ORCH-CYCLE-SLOW: phase seconds only
    st = load(STATE, {'started': [], 'recorded': {}})
    st.setdefault('bases', {})
    rows = load(BOARD, [])
    msgs = []
    if not dry and (not os.path.exists(FAMILY_TABLE) or time.time() - os.path.getmtime(FAMILY_TABLE) > 3600):
        r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'family_table.py')], capture_output=True, text=True,
                           encoding='utf-8', errors='replace', timeout=300, **NOWIN)       # the TOP family follows the newest wins (hourly)
        msgs.append('family table %s' % ('refreshed' if r.returncode == 0 else 'not refreshed: ' + (r.stderr or r.stdout or '')[-160:]))
    if not dry and LT is not None:
        try:
            _tags, _why = LT.refresh()                  # the live tag names from the box, at most hourly (the laptop's cache of them)
            if _why not in ('fresh',):
                msgs.append('live tags: %s (%d)' % (_why, len(_tags)))
        except Exception as e:                          # noqa: BLE001
            msgs.append('live tags not refreshed: %s' % str(e)[:80])
    mark('family+live_tags')
    po = pool_open()
    may_start = [po < POOL_MAX]                         # at most one fresh controller starts per step (they share the personal pool)
    ps = ssh("ps -eo args | grep '[c]oin_hunt.py run' | awk '{print $NF}'").split()
    running = {label_of(x) for x in ps}
    mark('ps')
    # 0. HUNT-STALL (11-11): alive is not working. When no running controller wrote for hunt_stall.STALL_S, restart them all
    # from their saved state (11-08: six sat 62 h behind one dead round and this step read them as busy)
    cs = []
    try:
        import hunt_stall as HS
        cs = HS.read(run=ssh) or []
        if HS.stalled(cs):
            msgs.append('HUNT_STALL: %s' % ('; '.join(HS.heal(HS.stalled(cs), run=ssh)) if not dry else '%d would restart' % len(cs)))
        elif HS.stale_code(cs):
            # HUNT-CODE (11-11): a hunt fix reaches a running controller only on its restart; the lock holder goes after its round
            sc = HS.stale_code(cs)
            msgs.append('HUNT_CODE: %s' % ('; '.join(HS.heal(sc, run=ssh)) if not dry else '%d would restart on new code' % len(sc)))
    except Exception as e:                              # noqa: BLE001 (the step goes on)
        msgs.append('hunt stall check failed: %s' % str(e)[:80])
    mark('hunt_stall')
    homes_running = {os.path.basename(str(c.get('home') or '')) for c in cs}
    # ROW-NOW (engine 11-11): a finished round's result is its own. Until 21:0xZ ANY running round of the same coin held a
    # finished home back, and NEAR26mW's confirmed pass sat 25 minutes behind a later round of the same tag. Only a home whose
    # OWN controller still runs is skipped; every other finished home is read on this step.
    # 1. harvest
    homes = ssh("ls -d ~/engine_loop/ap_* ~/engine_loop/cs_* 2>/dev/null").split()
    # ORCH-CYCLE-SLOW: the homes this step will read, fetched in ONE ssh (the per-home cat cost 69.4 s of a 95 s step)
    todo = [h for h in homes if os.path.basename(h) not in st['recorded'] and os.path.basename(h) not in homes_running]
    logs = read_logs(ssh, todo)
    # HUNT-YIELD-DEAL (row t_2611131410249368da): RSI-H4's missing-reader list - a finished round no reader had recorded yet.
    # They are exactly this step's todo, and this step reads and records them below: count them, fix them in the same pass.
    if todo:
        msgs.append('missing readers: %d finished round(s) no reader had recorded; this step reads them' % len(todo))
    for h in todo:
        name = os.path.basename(h)
        coin = name.split('_')[1] if '_' in name else ''
        log = logs.get(h, '')
        hold = parse_holdouts(log) or []
        fin = hold[-1] if hold else None
        if fin is None and 'done after' not in log:
            try:
                quiet = int(ssh('echo $(( $(date +%%s) - $(stat -c %%Y %s/run.log) ))' % h, timeout=60).strip().splitlines()[-1])
            except (ValueError, IndexError):
                quiet = 0
            parts = name.split('_')
            if quiet > DEAD_S and len(parts) >= 4 and parts[0] == 'ap':
                fam = '_'.join(parts[2:-1]) or parts[2]
                st['started'] = freed(st['started'], coin, fam)
                if not dry:
                    st['recorded'][name] = 'died ' + time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime())
                msgs.append('%s died (no controller, no finish, run.log quiet %d min): %s on %s may start again' % (name, quiet // 60, fam, coin))
            continue
        knobs = None
        try:
            knobs = json.loads(ssh('cat %s/%s.json' % (h, tag_of(coin))))['knobs']
        except ValueError:
            pass
        if fin and knobs is not None:
            d, s, b, w, p, ne = fin
            # 11-02: ap_NEAR_CS__11020158 beat the plain default (25/0) but lost its marginal holdout against the V5 stack it started from (16/9, p 0.007 over the bar);
            # the harvest read only the last line and recorded it. Every holdout line must pass.
            known = knobs == best_stacks(rows).get(coin)     # 11-02: DOGE's recorded stack read again said "no new gain"; it is the row already there
            # 11-05: ap_XRP9mT_CS__11040812 ended with knobs {} (its one holdout pass failed fresh 16/8 inside the hunt), yet its
            # run.log keeps that round's passing HOLDOUT line; the fresh step then asked coin_hunt to confirm nothing, and every
            # cycle logged "fresh reading started" for 5 hours. A hunt that moved no knob has no gain to read.
            ok = all(passes(x) for x in hold) and not known and bool(knobs)
            marg = hold[0] if len(hold) > 1 else None
            fresh = {}
            if ok:
                gate, fresh, began = fresh_gate(h, coin, st['bases'].get(name), may_start[0], dry)
                if began:
                    may_start[0] = False
                if gate == 'wait':
                    msgs.append('%s passed its holdout; %s' % (name, 'fresh reading started' if began else 'waiting for its fresh reading'))
                    continue
                ok = gate == 'pass'
            msgs.append('%s finished: %s to %s, %d/%d, p %s%s%s -> %s' % (name, d, s, b, w, p, '; marginal %s to %s, %d/%d, p %s' % (marg[0], marg[1], marg[2], marg[3], marg[4]) if marg else '',
                                                                       ''.join('; %s %s/%s p %s %s' % (k, v['better'], v['worse'], v['boot_p'], v['verdict']) for k, v in fresh.items()),
                                                                       'SCOREBOARD ROW' if ok else 'already the scoreboard row' if known else 'no new gain'))
            if ok and not dry:
                rows.append({'coin': coin, 'candidate': 'auto: ' + name, 'default': d, 'stack': s, 'better': b, 'worse': w, 'boot_p': p, 'n_eff': ne, 'looks': LOOKS_ASSUMED,
                             'sent': 'never (offline only)', 'bot': 'found by the offline autopilot, not sent yet (no ship ban: the admin 11-01 stopped LIVE A/B tests only)', 'knobs': knobs, 'note': 'autopilot harvest',
                             'fresh': fresh.get('fresh'), 'fresh_marginal': fresh.get('fresh_m')})
                if shipped().get(coin, {}).get('knobs') == knobs:    # 11-04: a stack already sent and in the box's catalog copy
                    rows[-1]['live'] = shipped()[coin]['mark']
                json.dump(rows, open(BOARD, 'w', encoding='utf-8'), indent=1)
        else:
            msgs.append('%s finished with no holdout line' % name)
        st['recorded'][name] = time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime())
    mark('harvest_homes')
    # 1b. rows the harvest wrote before the fresh step (11-02) get their fresh reading too; a loss marks the row failed, so no hunt starts from it
    for r in rows:
        name = (r.get('candidate') or '')[6:] if (r.get('candidate') or '').startswith('auto: ') else ''
        if not name or r.get('fresh') or r.get('failed') or r['coin'] in running:
            continue
        gate, fresh, began = fresh_gate('~/engine_loop/' + name, r['coin'], None, may_start[0], dry)
        if began:
            may_start[0] = False
        if gate == 'wait':
            msgs.append('scoreboard row %s: %s' % (name, 'fresh reading started' if began else 'waiting for its fresh reading'))
            continue
        r['fresh'] = fresh.get('fresh')
        r['failed'] = gate != 'pass' or None
        msgs.append('scoreboard row %s: fresh %s/%s p %s %s' % (name, r['fresh']['better'], r['fresh']['worse'], r['fresh']['boot_p'], r['fresh']['verdict']))
        if not dry:
            json.dump(rows, open(BOARD, 'w', encoding='utf-8'), indent=1)
    mark('fresh_rows')
    # 2. start
    worlds = world_stamps()                             # WORLD-RERUN: a round is keyed by the world it runs in
    # (an unreadable stamps file is not a message: without it every round is keyed exactly as before, which is safe)
    # HUNT-YIELD-DEAL (row t_2611131410249368da): the yield this step deals by is hunt_yield's table over the last 7 days (the
    # rounds' own recorded results + the scoreboard), and the RS coins are ranked by their own prior hits in that window -
    # never a fixed table.
    yld, prior, rs_hits = yield_table(st, rows)
    picks = []
    for _ in range(N_STARTS_PER_STEP):                  # HUNT-THROUGHPUT (11-13): up to N_STARTS_PER_STEP rounds of ANY family start
        pick = choose_next(seeds(rows), done_keys(st['started'], worlds) | {p[4] for p in picks}, running | held_coins() | {p[0] for p in picks},
                           len(ps) + len(picks), po + POOL_PER_ROUND * len(picks), live_marks(rows), worlds,
                           reopen_families(st['started'], worlds), st['started'],    # a world re-open goes ahead of a digest round
                           yld, prior, rs_hits)                                      # HUNT-YIELD-DEAL: deal by measured yield, RS last
        if not more_this_step(picks, pick, N_STARTS_PER_STEP):
            break
        picks.append(pick)
    if picks and os.path.exists(HOLD):                 # 11-04: no new round while the hold file is there; harvest and the fresh gate go on
        msgs.append('hold: %s on %s not started (%s)' % (picks[0][2], picks[0][0], open(HOLD, encoding='utf-8').read().strip()[:120]))
        picks = []
    mark('picks')                                  # the sends happen in the loop above and here
    for pick in picks:
        coin, knobs, fam, only, tag = pick
        home = 'ap_%s_%s_%s' % (coin, fam, time.strftime('%m%d%H%M', time.gmtime()))
        t = (yld or {}).get(fam) or {}
        yv = t.get('yield')
        rsy = ((yld or {}).get('RS') or {}).get('yield')
        msgs.append('dealt %s on %s (yield %s%s)%s -> %s' % (
            fam, coin, '%.0f%%' % (100 * yv) if yv is not None else 'prior %.0f%%' % (100 * prior),
            ' prior' if t.get('prior') else '', '' if fam == 'RS' or rsy is None else ' before RS (%.0f%%)' % (100 * rsy), home))
        if not dry:
            try:
                out = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'hunt_start.py'), 'start', coin, '--knobs', json.dumps(knobs), '--only', only, '--home', home],
                                     capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=200, **NOWIN)
                said = (out.stdout or '') + (out.stderr or '')
            except subprocess.SubprocessError as e:              # AUDIT-FIX: a start past 200 s is a failed start, never a crash (the state write below must run)
                msgs.append('START FAILED: %s (%s); the next step tries again' % (tag, type(e).__name__))
                continue
            msgs.append(said.strip().splitlines()[-1][:120] if said.strip() else 'no output')
            if 'started pid' in said:                       # 11-01: a failed start was marked started, and 15 rounds that never ran blocked every next one
                st['started'].append(tag)
                st['bases'][home] = knobs                   # the stack it starts from: its fresh reading also judges what it adds
            else:
                msgs.append('START FAILED: %s is not marked started; the next step tries again' % tag)
    json.dump(st, open(STATE, 'w', encoding='utf-8'), indent=1)
    try:
        open(N_LINE, 'w', encoding='utf-8').write(n_coverage_line(set(st['started'])) + '\n')       # the row's daily line, read from here
    except OSError:
        pass
    mark('rest')
    return msgs


def selftest():
    _rf = globals()['research_family']                          # 11-11: no study answers here (RS reads the real arms file)
    globals()['research_family'] = lambda coin: None
    rows = [{'coin': 'XRP', 'knobs': {'B4L_WT_N3': '5'}, 'boot_p': 0.0002, 'looks': 3, 'better': 25, 'worse': 0},
            {'coin': 'ADA', 'knobs': {'a': '1'}, 'boot_p': 0.0227, 'looks': 6, 'better': 18, 'worse': 6},
            {'coin': 'ENA', 'boot_p': 0.0002, 'looks': 3, 'better': 20, 'worse': 1}]
    assert best_stacks(rows + [{'coin': 'XRP', 'knobs': {'b': '2'}, 'boot_p': 0.0002, 'looks': 3, 'better': 25, 'worse': 0, 'failed': True}])['XRP'] == {'B4L_WT_N3': '5'}
    bs = best_stacks(rows)
    assert set(bs) == {'XRP'}                                  # ADA fails its bar, ENA has no knobs
    sd0 = seeds(rows)                                          # 10. a coin with no passing row starts from live's catalog
    assert sd0['ADA'] == {} and sd0['ENA'] == {} and sd0['XRP'] == bs['XRP'] and sd0['DOGE9mT'] == {} and set(sd0) == set(COINS)
    ND = {'%s|x|N' % c for c in COINS}                           # every coin already N-hunted: the fixed order of the other families below
    nf = choose_next({'XRP': {}, 'NEAR26mW': {}}, set(), set(), 0, 0)                      # 11-06 N-COVERAGE: N first on a tag it never ran on, the longest timeframe first
    assert nf[2] == 'N' and nf[0] == 'NEAR26mW' and nf[3] == N_ONLY, nf
    assert n_hunted('XRP', {'XRP|k|ALL'}) and n_hunted('XRP', {'XRP|k|N'}) and not n_hunted('XRP', {'XRP|k|TOP', 'DOGE|k|N'})
    assert choose_next({'XRP': {}}, set(), set(), MAX_CONTROLLERS, 0) is None and choose_next({'XRP': {}}, set(), set(), 0, POOL_MAX) is None   # the job room is kept
    assert choose_next({'XRP': {}}, {'XRP|x|N'}, set(), 0, 0)[2] != 'N' and N_STARTS_PER_STEP == 3
    # HUNT-THROUGHPUT plant: a step starts a round of ANY family while it has room - the old N-only rule made this False for an
    # RS round and that is exactly what held the research arms at one a step
    rs, n_round = ('XRP', {}, 'RS_SI1', ['RS_SI1_1'], 'XRP3mT_C|RS'), ('DOGE', {}, 'N', ['N1'], 'DOGE3mT_C|N')
    assert more_this_step([], rs) and more_this_step([], n_round), 'one round of either family may start a step'
    assert more_this_step([rs, n_round], ('ADA', {}, 'RS_SI2', ['RS_SI2_1'], 'ADA3mT_C|RS')) is True, 'the third of three starts'
    assert more_this_step([rs, n_round, ('ADA', {}, 'RS_SI2', [], 'ADA3mT_C|RS')], ('NEAR', {}, 'RS_SI3', [], 'NEAR3mT_C|RS')) is False
    assert more_this_step([], None) is False, 'no pick, no start'
    global FAMILY_TABLE
    real_table = FAMILY_TABLE
    import tempfile
    tf = os.path.join(tempfile.mkdtemp(), 'family_table.json')
    with open(tf, 'w', encoding='utf-8') as f:
        json.dump({'families': {'TPL': {'moved': 4, 'held': 4}, 'N': {'moved': 2, 'held': 3}, 'HG': {'moved': 0, 'held': 0}}}, f)
    FAMILY_TABLE = tf
    assert top_family(tf) == ('TOP', 'TPL,N') and top_family(tf + '.none') is None
    t = choose_next(bs, ND, set(), 0, 0)
    assert t[2] == 'TOP' and t[3] == 'TPL,N', t
    hc = tf + '.hold'                                           # 11-06 the per-coin hold: that coin is skipped, the next coin starts
    open(hc, 'w', encoding='utf-8').write('# held\n%s study row runs\n' % t[0])
    assert held_coins(hc) == {t[0]} and held_coins(hc + '.none') == set()
    t2 = choose_next(bs, ND, held_coins(hc), 0, 0)
    assert t2 is None or t2[0] != t[0], (t, t2)               # the families that won before go first
    FAMILY_TABLE = tf + '.none'                                 # no table: the fixed families, as before
    p = choose_next(bs, ND, set(), 0, 0)
    assert p and p[0] == 'XRP' and p[2] == 'CS_' and p[3] == 'CS_'
    assert choose_next(bs, ND | {p[4]}, set(), 0, 0)[2] == 'ALL'
    # HUNT-YIELD-DEAL (row t_2611131410249368da): the measured yield decides the deal, read through tools/hunt_yield.meter.
    # THE PLANT: the old fixed order dealt RS first (families() = [RS, ...]); with measured data that order goes RED here.
    now = 1794614400.0                      # 2026-11-14T00:00Z: the fixture's rounds are dated 11-13, so the 7-day window must sit there, not on today's clock (the clock made this red from 11-21 on)
    mst = {'recorded': {'ap_ADA9mT_CS__11131000': '2026-11-13T10:00Z', 'ap_ADA9mT_CS__11131100': '2026-11-13T10:01Z',
                        'ap_ADA9mT_CS__11131200': '2026-11-13T10:02Z', 'ap_ADA9mT_CS__11131300': '2026-11-13T10:03Z',
                        'ap_ADA9mT_CS__11131400': '2026-11-13T10:04Z',
                        'ap_ADA9mT_TOP_11131000': '2026-11-13T10:10Z',
                        'ap_ADA9mT_RS03f3_11131000': '2026-11-13T10:11Z'}}
    mrows = [{'candidate': 'auto: ap_ADA9mT_CS__%d' % x} for x in (11131000, 11131100, 11131200, 11131300, 11131400)]
    mrows += [{'candidate': 'auto: ap_ADA9mT_TOP_11131000'}, {'candidate': 'auto: ap_ADA9mT_RS03f3_11131000'}]
    yld, prior, rsh = yield_table(mst, mrows, now)
    assert yld['CS_']['gain'] == 5 and yld['CS_']['yield'] == 1.0 and not yld['CS_']['prior'], yld
    assert yld['TOP']['prior'] and yld['RS']['prior'], yld          # under five rounds each: they count at the prior mean
    assert abs(prior - 7 / 7.0) < 1e-12, prior                      # pooled: 7 passes of 7 rounds in the window
    assert rsh.get('ADA9mT', {}).get('rounds') == 1 and rsh['ADA9mT']['gain'] == 1, rsh
    order = [f[0] for f in deal_families(families(), yld, prior)]
    assert order[0] == 'CS_' and order[-1] == 'RS', order           # RS first (the old fixed order) would be red here
    assert [f[0] for f in deal_families(families(), {}, 0.5)][-1] == 'RS'   # no data: RS still fills the room last
    assert [f[0] for f in deal_families(families(), {}, 0.5)][0] == 'CS_'   # ... and the rest keep today's order (no table here)
    ro = rs_order(['XRP', 'ENA1mT', 'ADA'], {'ENA1mT': {'gain': 2, 'rounds': 2}, 'XRP': {'gain': 0, 'rounds': 4}}, 0.05)
    assert ro[0] == 'ENA1mT' and ro[-1] == 'XRP', ro                 # RS coins by prior hits; no history keeps fund order
    sd = choose_next(bs, ND, {'XRP'}, 0, 0)               # XRP busy: a coin with no stack starts from XRP's
    assert sd[0] == 'DOGE' and sd[2] == 'SEEDXRP' and sd[3] == '' and sd[1] == bs['XRP']
    worlds = {'XRP_3mW_C': 'abc12345', 'DOGE_3mW_C': 'ffff0000'}          # WORLD-RERUN: a round is keyed by its world
    wk = choose_next(bs, ND, set(), 0, 0, None, worlds)
    assert wk[4].endswith('|abc12345') and wk[4].split('|')[2] == wk[2], wk       # the world joins the key, the family stays field 3
    assert choose_next(bs, ND | {wk[4]}, set(), 0, 0, None, worlds)[4] != wk[4]   # done in this world
    assert done_keys(['XRP|k|TOP'], worlds) == {'XRP|k|TOP', 'XRP|k|TOP|abc12345'}   # an unstamped entry is grandfathered
    assert done_keys(['XRP|k|TOP|old'], worlds) == {'XRP|k|TOP', 'XRP|k|TOP|old'}     # a stamped one also counts world-less
    assert done_keys(['XRP|k|TOP|old'], {}) == {'XRP|k|TOP', 'XRP|k|TOP|old'}         # unreadable stamps: no flood of re-runs
    assert choose_next(bs, {'XRP|k|CS_|old'}, set(), 0, 0, None, worlds)[0] == 'XRP'  # another world is not done
    assert n_hunted('XRP', {'XRP|k|N|abc12345'}) and freed(['NEAR26mW|a|TOP|old'], 'NEAR26mW', 'TOP') == []
    assert world_key('XRP', worlds) == 'abc12345' and world_key('XRP', {}) == '' and done_keys(['XRP|k|TOP'], {}) == {'XRP|k|TOP'}
    # WORLD-REOPEN FIRST (engine 11-11): one world re-run and one digest round waiting -> the re-run starts first
    w2 = {'XRP_3mW_C': 'newworld'}
    started2 = ['XRP|aaa|CS_|oldworld']
    done2 = done_keys(started2, w2)
    ro = reopen_families(started2, w2)
    assert ro == {'XRP': {'CS_'}}, ro
    pick2 = choose_next(bs, done2, set(), 0, 0, None, w2, ro)
    assert pick2[2] == 'CS_' and pick2[4].endswith('|newworld'), pick2              # the world re-open wins
    assert choose_next(bs, done2, set(), 0, 0, None, w2, {})[2] != 'CS_'            # unranked, the digest round goes first
    assert reopen_families(['XRP|aaa|CS_'], w2) == {}, 'a family with no world is the reseed grandfather case, not a re-open'
    assert reopen_families(['XRP|aaa|CS_|newworld'], w2) == {}, 'a family that ran in the world live trades now is not a re-open'
    # the grandfather form in done must not hide an N re-open: the N coverage question is asked of the RAW started list
    raw3 = ['XRP|k|N|oldworld']
    d3 = done_keys(raw3, w2)
    assert 'XRP|k|N' in d3, d3
    assert n_hunted('XRP', d3, w2) is True, 'the expanded done set alone still reads as coverage'
    assert n_hunted('XRP', raw3, w2) is False, 'the raw state is what says that N round measured an older world'
    pick4 = choose_next(bs, d3, set(), 0, 0, None, w2, {'XRP': {'N'}}, raw3)
    assert pick4[2] == 'N' and pick4[4].endswith('|newworld'), pick4
    lv = live_marks(rows + [dict(rows[0], live='S1')])       # 9. a stack already in live's catalog: hunt from the plain catalog, keyed by the ship
    assert lv == {'XRP': 'S1'} and live_marks(rows + [dict(rows[0], live='S1'), dict(rows[0], knobs={'c': '3'})]) == {}
    lp = choose_next(bs, ND | {p[4]}, set(), 0, 0, lv)
    assert lp[0] == 'XRP' and lp[1] == {} and lp[2] == 'CS_' and lp[4] == 'XRP|LIVES1|CS_'
    assert choose_next(bs, ND, {'XRP'}, 0, 0, lv)[1] == bs['XRP']                    # a seed still carries the stack itself
    st0 = ['NEAR26mW|bf21a9e8fb|TOP', 'NEAR26mW|aa|CS_', 'NEAR|bf21a9e8fb|TOP', 'XRP|LIVES1|TOP']
    assert freed(st0, 'NEAR26mW', 'TOP') == st0[1:] and freed(st0, 'DOGE', 'TOP') == st0     # only that coin's family is freed
    assert choose_next(bs, set(), set(COINS), 0, 0) is None and choose_next(bs, set(), set(), MAX_CONTROLLERS, 0) is None and choose_next(bs, set(), set(), 0, POOL_MAX) is None
    log = ('x HOLDOUT 25 accounts opened a..b: default median 683.22, hunted knobs median 787.31, better 24 / worse 1, deaths [0, 0], p 0.0, block-bootstrap p 0.0002 (n_eff 6.2 of 25)\n'
           'y done after 4 rounds: knobs {}')
    assert parse_final(log) == (683.22, 787.31, 24, 1, 0.0002, 6.2) and parse_final('no done line') is None
    two = ('x HOLDOUT 25 accounts opened a..b: default median 827.16, hunted knobs median 843.8, better 16 / worse 9, deaths [0, 0], p 0.2295, block-bootstrap p 0.007 (n_eff 25.0 of 25)\n'
           'x HOLDOUT 25 accounts opened a..b: default median 357.59, hunted knobs median 843.8, better 25 / worse 0, deaths [0, 0], p 0.0, block-bootstrap p 0.0002 (n_eff 5.0 of 25)\n'
           'y done after 12 rounds')
    h = parse_holdouts(two)
    assert len(h) == 2 and passes(h[1]) and not passes(h[0]) and not all(passes(x) for x in h)   # the marginal loss blocks the row
    tried = ('t DOGE3mW_C HOLDOUT 25 accounts opened a..b: default median 563.64, hunted knobs median 666.15, better 14 / worse 10, deaths [0, 0], p 0.5413, block-bootstrap p 0.1347 (n_eff 3.1 of 25)\n'
             't DOGE3mW_C round 12: SRC_ohlc4 [x] moves the coin (fresh median [876.38, 930.36], better 87 / worse 4); replicate, holdout and fresh accounts held\n'
             't DOGE3mW_C HOLDOUT 25 accounts opened a..b: default median 563.64, hunted knobs median 691.03, better 25 / worse 0, deaths [0, 0], p 0.0, block-bootstrap p 0.0002 (n_eff 12.5 of 25)\n'
             't DOGE3mW_C done after 12 rounds: knobs {"B4L_WT_SRC": "ohlc4"}')
    h = parse_holdouts(tried)                                   # 11-05: a tried arm's holdout before the last round line no longer blocks
    assert len(h) == 1 and h[0][1] == 691.03 and all(passes(x) for x in h)
    # 6. the fresh rule: the real XRP reading of 11-02 fails, NEAR's passes; a death more, a missing p or a wide p fails
    xrp = {'n': 24, 'median': [500.14, 484.48], 'better': 10, 'worse': 14, 'deaths': [0, 0], 'overlap': {'boot_p': 0.7923}, 'looks': 8,
           'calendar': {'p': 0.61}}
    near = {'n': 24, 'median': [384.78, 768.52], 'better': 24, 'worse': 0, 'deaths': [0, 0], 'overlap': {'boot_p': 0.0002, 'n_eff': 3.4}, 'looks': 8,
            'calendar': {'p': 0.001, 'mean_pp_day': 0.2}}
    assert not fresh_verdict(xrp) and fresh_verdict(near)
    assert not fresh_verdict(dict(near, deaths=[0, 1])) and not fresh_verdict(dict(near, calendar={'p': 0.01}))
    # GATE-FIX: the old block-bootstrap p no longer decides either way; a read without per-day curves is NOT MEASURED
    assert fresh_verdict(dict(near, overlap={})) and fresh_label(dict(near, calendar=None)) == 'NOT MEASURED'
    assert not fresh_verdict(dict(near, calendar={'p': 0.006}), looks=9) and fresh_verdict(dict(near, calendar={'p': 0.006}), looks=1)
    assert not fresh_verdict({}) and fresh_brief(near)['verdict'] == 'CONFIRMED' and fresh_brief(xrp)['verdict'] == 'NOT CONFIRMED'
    assert fresh_brief(near)['calendar_p'] == 0.001 and fresh_brief(near)['looks'] == 8
    # 7. fresh_state: a reading is done; a send under a day old waits; an old send, no file or a bad file starts one
    assert fresh_state(json.dumps({'fresh': near}), 1e9)[0] == 'done'
    assert fresh_state(json.dumps({'holdout_sent': {'at': 1e9 - 600}}), 1e9) == ('wait', None)
    assert fresh_state(json.dumps({'holdout_sent': {'at': 1e9 - FRESH_STALE_S - 1}}), 1e9) == ('start', None)
    assert fresh_state('', 1e9) == ('start', None) and fresh_state(json.dumps({'knobs': {}}), 1e9) == ('start', None)
    assert '"$D/$KEY.pid"' in FRESH_REMOTE and '--base "$BASE"' in FRESH_REMOTE and '${1/#\\~/$HOME}' in FRESH_REMOTE
    FAMILY_TABLE = real_table
    globals()["research_family"] = _rf
    print('AUTOPILOT SELFTEST: 10 of 10')
    return 0


STEP_LOCK = os.path.join(HOME, 'autopilot_step.lock')
STEP_STALE_S = 900          # a step times out at 600 s (orchestrator and fleet_ctl hunter.step): an older lock is a dead one


def step_lock(path=None, now=None):
    """ONE-STEP (11-11, engine): the orchestrator and fleet_ctl hunter.step ran a step at once; one started ADA 1m tight CS_
    and the other wrote the state over it, so the start was never recorded. True when this step holds the lock."""
    path = path or STEP_LOCK
    now = time.time() if now is None else now
    try:
        if now - os.path.getmtime(path) > STEP_STALE_S:
            os.remove(path)
    except OSError:
        pass
    try:                                                     # AUTOPILOT-LOCK-RED (11-13): the folder was assumed (production
        os.makedirs(os.path.dirname(path), exist_ok=True)    # has it); a HOME without it - the kill tests' temp home - raised
    except OSError:                                          # FileNotFoundError from os.open and main() never returned 0
        pass
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        return False
    os.write(fd, ('%d %d' % (os.getpid(), now)).encode())
    os.close(fd)
    return True


def step_unlock(path=None):
    try:
        os.remove(path or STEP_LOCK)
    except OSError:
        pass


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['step']:
        dry = '--dry' in argv
        if not dry and not step_lock():
            print('another autopilot step runs (%s): this one skips' % STEP_LOCK)
            return 0
        try:
            for m in step(dry):
                print(m)
        finally:
            if not dry:
                step_unlock()
        return 0
    if argv[:1] == ['status']:
        print(json.dumps(load(STATE, {}), indent=1))
        return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
