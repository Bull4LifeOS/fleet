#!/usr/bin/env python3
"""work_tree.py - WORK-TREE D: engine's work as one tree the admin, the judge and the agents can follow.

The admin, 11-22: "with our live i see who is alive and how is working.. but i dont see worktrees or work flow or
evolving tree". The live page draws agents at work; nothing drew what the work is FOR and whether it moved anything.
This tool joins the records that already exist into one tree:

  goal       engine's master goal (tools/superleader.py's reading, also milestones SL0..SL9 on the hub goal g_engine)
   criteria  each criterion, met or not, with its deciding line
    changes  each change queued for the judge (tools/judge.py): its row, the meter it is for, before -> wanted, and the
             judge's verdict when its window is complete (pass|fail, improved|same|degraded)
  open       engine's open rows on the board (todo, claimed, blocked) with their READY sha when one waits for the lander
  in flight  every worktree in the fleet's repos, by owner (branch, head, merged or not)

    python -X utf8 -B tools/work_tree.py              the tree as text
    python -X utf8 -B tools/work_tree.py --publish    also publish it as the hub artifact engine/current/data/work-tree.json
    python -X utf8 -B tools/work_tree.py --selftest
"""
import json
import math
import os
import re
import subprocess
import sys
import time
import urllib.parse
try:  # REPLACE-SAFE (engine 11-23): a reader's lock on Windows never kills the pass
    from state_io import replace as _safe_replace
except ImportError:  # copied alone (the box): the bare replace, as before
    _safe_replace = os.replace

HERE = os.path.dirname(os.path.abspath(__file__))
ENG = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine')
REPOS = (os.path.join(os.path.expanduser('~'), 'Desktop', 'bull4life_engine_v9'), 'C:/B4L')
OUT = os.path.join(ENG, 'work_tree.json')
# which criterion a meter serves (tools/judge.py's meters -> tools/superleader.py's criteria)
SERVES = {'gpu_duty_hour': 'card_used', 'stage2_duty': 'card_used', 'hunt_duty': 'card_used', 'stage2_rate': 'indicator_flow', 'phone_green_share': 'phones_busy', 'idle_corrections': 'idle_corrections',
          'skills_unused': 'skills_alive', 'null_merges': 'meters_green'}
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}


def _load(path, default):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


LOOP2 = os.path.join(os.path.expanduser('~'), 'engine_loop', 'loop2')
VERDICT_LINE = re.compile(r'^(\S+Z) (?:MIN GAIN: (\S+) beat the trunk but lifted the fresh median by ([-0-9.]+) % \(< ([0-9.]+) %\)'
                          r'|HOLDOUT GATE: (\S+) beat|THE TRUNK CLIMBED: (\S+) joins it|NEAR-STACK (\S+.*))')


def weekly_verdicts(lines, keep=8):
    """INDICATOR-TREE: the newest weekly verdicts on the trunk from loop2.log lines -> [{at, arm, result, lift, floor}]
    newest first (pure). A near-miss (beat the trunk, below MIN GAIN), a holdout fail, an adoption, a NEAR-STACK step."""
    out = []
    for ln in lines or []:
        m = VERDICT_LINE.match(ln.strip())
        if not m:
            continue
        at = m.group(1)
        if m.group(2):
            try:                                             # AUDIT-FIX 13: a malformed number ("1.2.3") is no verdict line
                lift, floor = float(m.group(3)), float(m.group(4))
            except ValueError:
                continue
            out.append({'at': at, 'arm': m.group(2), 'result': 'near-miss', 'lift': lift, 'floor': floor})
        elif m.group(5):
            out.append({'at': at, 'arm': m.group(5), 'result': 'holdout fail'})
        elif m.group(6):
            out.append({'at': at, 'arm': m.group(6), 'result': 'ADOPTED'})
        else:
            out.append({'at': at, 'arm': '', 'result': 'near-stack', 'what': m.group(7)[:140]})
    return list(reversed(out))[:keep]


def indicator(st, log_lines, stage2=None):
    """INDICATOR-TREE (engine 11-22, the admin: the indicator is the main work): the indicator's own state for the tree -
    the trunk and since when, the newest weekly verdicts against the floor, the stage-2 queue in days, the near-miss
    pool (NEAR-STACK) (pure)."""
    hist = (st or {}).get('history') or []
    near = ((st or {}).get('near') or {}).get('pool') or {}
    return {'trunk': (st or {}).get('trunk') or {}, 'since': (hist[-1].get('at') if hist else None),
            'why': (str(hist[-1].get('why') or '')[:160] if hist else ''),
            'verdicts': weekly_verdicts(log_lines), 'stage2': stage2 or {},
            'near_pool': sorted(near)[:8]}


def read_measures(path=None):
    """the SuperLeader goal's measures: the list sl_measures.py --record wrote; [] when absent or unreadable, never a raise"""
    try:
        with open(path or os.path.join(ENG, 'sl_measures.json'), encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError):
        return []
    if isinstance(d, dict):
        d = d.get('measures')
    return [m for m in d if isinstance(m, dict)] if isinstance(d, list) else []


def read_indicator():
    """the live inputs of indicator(): loop2 state, the tail of loop2.log, vitals' stage2_days"""
    try:
        with open(os.path.join(LOOP2, 'state.json'), encoding='utf-8') as f:
            st = json.load(f)
    except (OSError, ValueError):
        st = {}
    try:
        with open(os.path.join(LOOP2, 'loop2.log'), encoding='utf-8', errors='replace') as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - 400000))
            lines = f.read().splitlines()
    except OSError:
        lines = []
    stage2 = {}
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import vitals as V
        m = (V.m_funnel(time.time()) or [{}])[0]
        stage2 = {'days': m.get('value'), 'why': m.get('why'), 'state': m.get('state')}
    except Exception:                                       # noqa: BLE001 - the tree stands without the meter
        pass
    return indicator(st, lines, stage2)


def in_flight(repos=REPOS, run=None):
    """{owner: [{repo, path, branch, head, merged}]} from `git worktree list` in each repo (mine.py's parser).
    AUDIT-FIX 18/19: a git that fails without raising (non-zero exit, an empty non-git directory) is NO reading - `check=True`
    turns it into the exception below, so the repo is SAID under '?' instead of being silently left out."""
    run = run or (lambda argv, cwd: subprocess.run(argv, cwd=cwd, capture_output=True, text=True, timeout=30, check=True, **NOWIN).stdout)
    sys.path.insert(0, HERE)
    import mine
    out = {}
    for repo in repos:
        try:
            por = run(['git', 'worktree', 'list', '--porcelain'], repo)
            # AUDIT-FIX 9/22: `git branch --merged` marks a branch checked out in another worktree with '+', so stripping
            # only '*' kept "+ feature" and the branch never matched its real name
            merged = set(re.sub(r'^[*+]\s*', '', x.strip()) for x in run(['git', 'branch', '--merged', 'HEAD'], repo).splitlines())
        except Exception:                                   # noqa: BLE001 - a repo that cannot be read is left out, said
            out.setdefault('?', []).append({'repo': repo, 'path': '(not readable)', 'branch': None, 'head': '', 'merged': False})
            continue
        for w in mine.worktrees(por, merged):
            out.setdefault(w['owner'], []).append({'repo': os.path.basename(repo.rstrip('/\\')), 'path': w['path'],
                                                   'branch': w['branch'], 'head': w['head'], 'merged': w['merged']})
    return out


def with_due(e):
    """the change, with the time its verdict is due: the meter's window after `after` (tools/judge.py's METERS)"""
    out = dict(e, verdict=e.get('verdict'))
    try:
        sys.path.insert(0, HERE)
        import judge as J
        win = J.METERS[e['meter']][0]
        out['due'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(J._t(e['after']) + win))
    except Exception:                                       # noqa: BLE001 - an unknown meter has no due time
        pass
    return out


def handed_rows(rows):
    """TREE-HANDED (engine 11-22): the engine-lane rows another agent holds or is routed to - the work engine handed out,
    which the tree did not show (CARD-MULTI-RUN, SWEEP-HUNT-WORLD, HERO-RENDER were invisible on the page) (pure)"""
    out = []
    for r in rows or []:
        who = r.get('assignee') or r.get('agent')
        if not who or who == 'engine' or 'RSI-CARD' in str(r.get('title') or ''):
            continue
        # AUDIT-FIX 14: a row whose ready is a plain flag (True), not a mapping, must not raise
        rd = r.get('ready')
        out.append({'id': r.get('id'), 'who': who, 'status': r.get('status'), 'title': str(r.get('title') or '')[:120],
                    'ready': ((rd.get('sha') if isinstance(rd, dict) else '') or '')[:8]})
    return sorted(out, key=lambda x: (x['who'], str(x['id'])))


SL_HISTORY = os.path.join(ENG, 'superleader_history.jsonl')


def trends(lines, days=7, every_s=7200):
    """CRITERIA-TREND (engine 11-22): each criterion's value over the last `days`, one point per 2 h slot, from the lines
    superleader --record appends (SL-HISTORY) -> {criterion: [[at, value, met], ...]} oldest first. With the changes and
    their verdicts beside it, the tree shows whether a change that passed moved the criterion it was made for (pure)."""
    out = {}
    for p in history([x for x in lines or [] if x.get('at')], days=days, every_s=every_s):
        for name, v in (p.get('c') or {}).items():
            if isinstance(v, (list, tuple)) and len(v) >= 2:
                out.setdefault(name, []).append([p['at'], v[1], v[0]])
    return out


# SUPERLEADER-GOAL (engine 12-09, row t_26120917074738937d): the admin, on Work > Goals 12-09 ~12:0x PM local, rated this card
# -100/100: its title was a slogan of mine ("SuperLeader: engine sees and controls the whole system") under the engine goal's own
# id, so the page showed one goal twice, and it was the very form he rejected 11-23 (a one-sentence mission and a criteria
# count). The goal is now ONE goal - the hub's g_engine, retitled SUPERLEADER - and it says what the SuperLeader IS, in engine's
# own words with its measures; 17:2xZ he rejected a list of his own dated corrections as the goal (-100/100), so never quote him here.
# These two are only the fallback: goal_words() reads the hub goal.
GOAL_TITLE = "SUPERLEADER: the first AI leader that improves our systems past the point where human input stops"
GOAL_RULE = [
    "Breakthrough: results past the best we know - a strategy, indicator or bot setting that beats live on accounts no test has seen, a method no published work has. Measured: breakthroughs landed per week and their size on fresh accounts.",
    "Improves itself: engine is measurably stronger every week than the week before - its methods, tools, skills and models, each change proven by a test it once failed. Measured: first-try success and the kit exam score, week over week.",
    "Needs the admin less: the work runs longer toward the goal without his input or correction. Measured: hours of useful work between his corrections, rising.",
    "Multiplies the fleet: every agent it leads does better work because of it. Measured: the share of READY work that lands with no FIX, and the gain each agent adds.",
    "Upkeep is not the SuperLeader: meters green, phones busy, the card used, a daily retro are maintenance run by their owners, never this goal's measure.",
]


def tree(reading, queue, open_rows, flight, now=None, handed=None, trend=None):
    now = time.time() if now is None else now
    crit = []
    # SL-CRITERIA-FROM-STUDIES: superleader.py reads maintenance criteria apart (owned by helpers, not counted); the tree
    # keeps both, so a change made for a maintenance meter still meets its judge
    for c in ((reading or {}).get('criteria') or []) + ((reading or {}).get('maintenance') or []):
        ch = [with_due(e) for e in queue or []
              if SERVES.get(e.get('meter')) == c.get('name')]   # AUDIT-FIX 8/21: a missing queue is no changes, not a raise
        crit.append({'name': c.get('name'), 'met': c.get('met'), 'why': c.get('why'), 'changes': ch,
                     'trend': (trend or {}).get(c.get('name')) or []})
    other = [with_due(e) for e in queue or [] if SERVES.get(e.get('meter')) not in {c.get('name') for c in crit}]
    if other:
        crit.append({'name': '(other meters)', 'met': None, 'why': 'changes whose meter serves no criterion yet',
                     'changes': other})
    return {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now)), 'schema': 'b4l.work_tree/1',
            'goal': {'id': 'g_engine', 'title': GOAL_TITLE, 'rule': list(GOAL_RULE),
                     'met': (reading or {}).get('met'), 'of': (reading or {}).get('of'),
                     'declare': bool((reading or {}).get('declare')), 'read_at': (reading or {}).get('at')},
            'criteria': crit,
            'open': [{'id': t.get('id'), 'title': str(t.get('title') or '')[:120], 'status': t.get('status'),
                      'ready': ((t.get('ready') or {}).get('sha') or '')[:8]} for t in open_rows or []],
            'handed': handed_rows(handed),
            'in_flight': flight,
            'sources': ['tools/superleader.py (superleader.json)', 'tools/judge.py (judge_queue.json)',
                        'the board (/api/v2/tasks, assignee engine)', 'git worktree list: ' + ', '.join(REPOS)]}


def text(t):
    g = t['goal']
    L = ['WORK TREE %s - %s' % (t['at'], g['title'])]
    for m in g.get('measures') or []:                        # SL-18-NOT-SUPERLEADER: the goal's own four measures
        L.append('  MEASURE %s: %s' % (m.get('name'), m.get('text')))
    L.append('  upkeep checks (not the SuperLeader): %s of %s held over 7 days' % (g['met'], g['of']))
    ind = t.get('indicator') or {}
    if ind:                                                  # INDICATOR-TREE: the main work first
        L.append('  INDICATOR trunk %s since %s; stage 2: %s' % (
            ind.get('trunk'), ind.get('since'), (ind.get('stage2') or {}).get('why') or '?'))
        for v in ind.get('verdicts') or []:
            arm = v.get('arm')                               # a present null arm is an empty column, not None[:34]
            L.append('      %s %-34s %s%s' % (v['at'][5:16], ('' if arm is None else str(arm))[:34], v['result'],
                                             (' %+.2f %% (floor %.1f %%)' % (v['lift'], v['floor'])) if 'lift' in v else
                                             (' ' + v.get('what', '')) if v.get('what') else ''))
    for c in t['criteria']:
        tr = c.get('trend') or []
        L.append('  %s %s: %s%s' % ('[x]' if c['met'] else '[ ]', c['name'], str(c['why'] or '')[:110],
                                    (' | trend %s -> %s over %d points' % (tr[0][1], tr[-1][1], len(tr))) if len(tr) >= 2 else ''))
        for e in c['changes']:
            v = e.get('verdict') or {}
            L.append('      %s %s before=%s want=%s -> %s' % (e.get('row'), e.get('meter'), e.get('before'), e.get('want'),
                                                           ('%s %s (%s)' % (v['result'], v['effect'], v.get('value'))) if v else 'the judge reads it after ' + str(e.get('after'))))
    L.append('  open rows: %d' % len(t['open']))
    for r in t['open'][:12]:
        L.append('      %-24s %-8s %s%s' % (r['id'], r['status'], r['title'][:80], ('  READY ' + r['ready']) if r['ready'] else ''))
    hd = t.get('handed') or []
    L.append('  handed to the fleet: %d' % len(hd))
    for r in hd[:12]:
        L.append('      %-15s %-24s %-8s %s%s' % (r['who'], r['id'], r['status'], r['title'][:70], ('  READY ' + r['ready']) if r['ready'] else ''))
    n = sum(len(v) for v in t['in_flight'].values())
    L.append('  in flight: %d worktrees - %s' % (n, ', '.join('%s %d' % (k, len(v)) for k, v in sorted(t['in_flight'].items(), key=lambda kv: -len(kv[1])))))
    return '\n'.join(L)


def _all_rows(h, query):
    """every row the hub holds for `query`, one page at a time (AUDIT-FIX 10/20/23: a bare limit=100 silently truncated the
    board at one page, so a status with more rows lost the rest). `more` is false or no new cursor ends it."""
    rows, q, seen = [], dict(query), set()
    while True:
        d = h.call('/api/v2/tasks?' + urllib.parse.urlencode(q)) or {}
        rows += d.get('tasks') or []
        nxt = d.get('next') or ''
        if not d.get('more') or not nxt or nxt in seen:
            return rows
        seen.add(nxt)
        q['after'] = nxt


def board_open():
    sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
    import cc
    h, rows = cc.Hub('engine'), []
    for st in ('claimed', 'todo', 'blocked'):
        try:
            rows += _all_rows(h, {'assignee': 'engine', 'status': st, 'limit': 100})
        except Exception:                                   # noqa: BLE001 - the tree stands without the board
            pass
    return [r for r in rows if 'RSI-CARD' not in str(r.get('title') or '')], h


def board_handed(h):
    """TREE-HANDED: the open engine-lane rows (todo, claimed, blocked); handed_rows keeps the ones another agent holds"""
    rows = []
    for st in ('claimed', 'todo', 'blocked'):
        try:
            rows += (h.call('/api/v2/tasks?lane=engine&status=%s&limit=300' % st) or {}).get('tasks') or []
        except Exception:                                   # noqa: BLE001 - the tree stands without the board
            pass
    return rows


HISTORY = os.path.join(ENG, 'work_tree_history.jsonl')


def point(t):
    """TREE-HISTORY (engine 11-22, the admin: "evolving tree"): the tree in one line - criteria held, the judge's verdicts so
    far, changes followed, open rows, proposals, worktrees in flight - so the page can draw how the tree grew"""
    ch = [e for c in t.get('criteria') or [] for e in c.get('changes') or []]
    v = [e.get('verdict') or {} for e in ch]
    return {'at': t.get('at'), 'met': (t.get('goal') or {}).get('met'), 'of': (t.get('goal') or {}).get('of'),
            'changes': len(ch), 'pass': sum(1 for x in v if x.get('result') == 'pass'),
            'fail': sum(1 for x in v if x.get('result') == 'fail'), 'open': len(t.get('open') or []),
            'proposals': len(t.get('proposals') or []), 'handed': len(t.get('handed') or []), 'worktrees': sum(len(x) for x in (t.get('in_flight') or {}).values())}


def _jsonl_tail(path, keep=4000):
    try:
        with open(path, encoding='utf-8') as f:
            return [json.loads(x) for x in f.read().splitlines()[-keep:] if x.strip().startswith('{')]
    except (OSError, ValueError):
        return []


def history(points, days=7, every_s=7200):
    """the last `days` of points, thinned to one per `every_s` (the last point of each slot), oldest first"""
    if not points:
        return []
    import calendar
    newest = calendar.timegm(time.strptime(str(points[-1]['at']), '%Y-%m-%dT%H:%M:%SZ'))
    slots = {}
    for p in points:
        try:
            ts = calendar.timegm(time.strptime(str(p['at']), '%Y-%m-%dT%H:%M:%SZ'))
        except (ValueError, KeyError, TypeError):
            continue
        if newest - ts <= days * 86400:
            slots[int(ts // every_s)] = p
    return [slots[k] for k in sorted(slots)]


def proposals(goal):
    """JUDGE-GAPS on the tree: the judge's proposed criteria (milestones JGAP-<class> on g_engine) with their status, so the
    admin sees the judge evolve and can veto - [{class, text, status}]"""
    out = []
    for m in (goal or {}).get('milestones') or []:
        title = str(m.get('title') or '')
        if title.startswith('JGAP-'):
            # GAP-TEXT (site's review 11-22): the whole sentence, never cut mid-way; the decision as its own field
            st = m.get('status')
            out.append({'class': title.split()[0][5:], 'text': (title.split(None, 1) + [''])[1], 'status': st,
                        'decision': {'done': 'approved', 'dropped': 'vetoed'}.get(st, 'waiting: site approves (done), the admin vetoes (dropped)')})
    return out


def measures_lines(path=None):
    """the four SuperLeader measures as [{name, text}] from sl_measures.json (tools/sl_measures.py); [] when it is missing"""
    try:
        d = _load(path or os.path.join(ENG, 'sl_measures.json'), {})
        out = []
        for m in d.get('measures') or []:
            v, u = m.get('this_week'), m.get('unit')
            if v is None:
                continue
            val = ('%d' % v) if u == 'count' else ('%.0f %%' % (100 * v)) if u == 'share' else ('%.1f h' % v)
            h = m.get('hold') if isinstance(m.get('hold'), dict) else None
            if h and h.get('k') is not None:
                val += ' (holds %s of %s)' % (h['k'], h.get('n'))
            out.append({'name': m.get('name'), 'text': val})
        return out
    except (AttributeError, TypeError, ValueError):
        return []


def hub_goal(h, gid='g_engine'):
    try:
        # AUDIT-FIX 1: the goal id is QUOTED - a gid holding '&', '#' or '+' used to break the query
        r = h.call('/api/goals?' + urllib.parse.urlencode({'id': gid})) or {}
        gs = r.get('goals') if isinstance(r, dict) else r
        return next((g for g in gs or [] if g.get('id') == gid), None)
    except Exception:                                       # noqa: BLE001 - the tree stands without the goal's lines
        return None


def goal_words(g):
    """SUPERLEADER-GOAL (engine 12-09): the card's title and rule lines come from the hub goal itself - one source, so the
    page can never show the goal twice under two names again. The target's numbered lines become the rule; None (the hub
    unreachable, or a goal with no title) leaves the tree's own words (GOAL_TITLE, GOAL_RULE)"""
    if not isinstance(g, dict) or not str(g.get('title') or '').strip():
        return {}
    rule = [re.sub(r'^\s*\d+[.)]\s*', '', ln).strip() for ln in str(g.get('target') or '').splitlines()]
    return {'title': str(g['title']).strip(), 'rule': [ln for ln in rule if ln] or list(GOAL_RULE)}


# ---------------------------------------------------------------------------------------------- WORK-TREE-DASH
# The admin 11-23 ~12:1x PM local: a visual to follow engine's work, after the one-line block on the live page was called
# unreadable. The tree above is drawn on a private claude.ai dashboard (the Data artifact type); --dash writes its rows,
# each file {rows, meta}, from the tree just built and git, never invented numbers. Board titles only (no account id, no
# fund figure, no key value); a title that fails ship_route.forbidden is withheld.
DASH = os.path.join(ENG, 'work_tree_dash')
PLAIN = {
    'idle_corrections': 'Never sits idle while work exists',
    'corrections': 'Few corrections from the admin',
    'retro_daily': 'A retro every day turns faults into checks',
    'ships_weekly': 'A better strategy reaches the bot every week',
    'trunk_weekly': 'The indicator trunk improves every week',
    'phones_busy': 'The phones are always busy',
    'meters_green': 'Every meter reads green',
    'indicator_flow': 'Indicator ideas flow through to the bot',
    'card_used': 'The GPU card is used to its cap',
    'skills_alive': 'Skills are loaded and used',
    'broke_corrections': 'Never breaks working things',
    'claim_corrections': 'Never claims done before it is done',
    'forgot_corrections': 'Never forgets an open ask',
    'handoff_corrections': 'Hand-offs carry everything',
    'model_corrections': 'The right model for each job',
    'overload_corrections': 'Never overloads the laptop',
    'selfblock_corrections': 'Never blocks itself',
    'waste_corrections': 'Never wastes calls or compute',
    'ships_hold_forward': 'What ships keeps winning on new market days',
    'cheap_subagents': 'Sub-agents run on the cheapest fitting model',
    'helper_land_clean': 'Helper work lands without a FIX',
    'study_to_change': 'Every kept study ends in a landed change',
}
DTAG = re.compile(r'^\s*\[D\d\]\s*')
# The admin 11-23 ~12:4x PM local: "not all are superleader - some are maintenance tasks that in the future you will give
# other agents to manage". A maintenance criterion names the agent that runs it; the rest are what engine leads.
MAINTAIN = {'meters_green': 'forge (the meters) and each meter\'s owner', 'phones_busy': 'engine_helper (phones and models)',
            'card_used': 'forge (the GPU card loop)', 'skills_alive': 'engine_helper2 (skills and tools)',
            'retro_daily': 'engine (the retro job) - to automate'}


def safe_title(text, forbidden=None):
    t = DTAG.sub('', str(text or '')).strip()
    if forbidden is None:
        try:
            sys.path.insert(0, HERE)
            import ship_route
            forbidden = ship_route.forbidden
        except Exception:                                    # noqa: BLE001 - no checker: the board title as it is
            forbidden = lambda s: None                       # noqa: E731
    if not forbidden(t):
        return t
    m = re.match(r'([A-Z][A-Z0-9-]+[A-Z0-9])(?![\w-])', t)    # the row tag alone carries no private word (never half a word)
    return '%s (title withheld: it names a private word)' % m.group(1) if m and not forbidden(m.group(1)) else '(title withheld)'


def dash_rows(t, reading, landed=(), forbidden=None):
    """the tree -> {file name: rows} for the dashboard (pure)"""
    vals = {c.get('name'): c for c in (reading or {}).get('criteria') or []}
    crit, changes = [], []
    for c in t.get('criteria') or []:
        n = c.get('name')
        # AUDIT-FIX 5: a NaN/inf sample is no measurement - `isinstance` alone let it through and %g printed 'nan'/'inf'
        tr = [p[1] for p in c.get('trend') or [] if isinstance(p, (list, tuple)) and len(p) > 1
              and isinstance(p[1], (int, float)) and math.isfinite(p[1])]
        if c.get('met') is not None:
            crit.append({'name': n, 'label': PLAIN.get(n, str(n).replace('_', ' ')), 'met': 'met' if c.get('met') else 'not met',
                         'value': (vals.get(n) or {}).get('value'), 'why': c.get('why') or '', 'changes': len(c.get('changes') or []),
                         'trend': ' '.join('%g' % v for v in tr[-20:]),
                         'group': 'maintenance' if n in MAINTAIN else 'lead', 'owner': MAINTAIN.get(n, 'engine')})
        for ch in c.get('changes') or []:
            v = ch.get('verdict') or {}
            changes.append({'criterion': PLAIN.get(n, str(n).replace('_', ' ')), 'row': ch.get('row'), 'before': ch.get('before'),
                            'want': ch.get('want'), 'due': ch.get('due'), 'result': v.get('result') or 'waiting',
                            'effect': v.get('effect') or '', 'value': v.get('value'),
                            'why': v.get('why') or 'the judge reads it when its window ends'})
    work, seen = [], set()
    for kind, rows in (('engine', t.get('open') or []), ('handed', t.get('handed') or [])):
        for r in rows:
            if r.get('id') in seen:
                continue
            seen.add(r.get('id'))
            work.append({'id': r.get('id'), 'who': r.get('who') or 'engine', 'status': r.get('status') or '', 'kind': kind,
                         'title': safe_title(r.get('title'), forbidden),
                         # AUDIT-FIX 17: only a MISSING ready reads empty; a falsy value (0, False) is preserved
                         'ready': '' if r.get('ready') is None else r.get('ready')})
    ind = t.get('indicator') or {}
    st = ind.get('stage2') or {}
    return {
        'criteria.json': crit,
        'history.json': [{'at': h.get('at'), 'met': h.get('met'), 'of': h.get('of'), 'pass': h.get('pass'),
                          'fail': h.get('fail'), 'open': h.get('open')} for h in t.get('history') or [] if h.get('at')],
        'changes.json': changes,
        'work.json': work,
        'landed.json': [dict(r, what=safe_title(r.get('what'), forbidden)) for r in landed],
        'trunk.json': [{'name': str(k).replace('B4L_', ''), 'value': str(v)} for k, v in (ind.get('trunk') or {}).items()],
        'verdicts.json': [{'at': v.get('at'), 'arm': v.get('arm'), 'result': v.get('result'), 'lift': v.get('lift'),
                           'floor': v.get('floor')} for v in ind.get('verdicts') or []],
        'indicator.json': [{'since': ind.get('since'), 'why': ind.get('why') or '', 'queue_days': st.get('days'),
                            'queue_state': st.get('state'), 'queue_why': st.get('why') or ''}],
    }


# ---------------------------------------------------------------------------------------------- ROADMAP
# The admin 11-23 ~4:0x PM local: master cannot follow the work - the goals and tasks are not shown so a person can see
# where things stand, and engine mixes master goal, goals and tasks in its own logic. The roadmap is one tree read from
# the board itself: the road (the steps the admin described, in engine's words, dated 11-23: only step 1 is planned
# now), the active goals under step 1, and each goal's open rows under it. A row names its goal by goal_id; most rows do
# not yet, so a row without one sits under its fleet's goal when the fleet has exactly one, else in its fleet's
# "not tied to a goal" group - shown, never hidden, because that gap is part of what the admin cannot follow.
ROAD = [
    ('now', 'Every system clean, trusted, optimized - and easy for the admin to follow',
     'The engine, the bot, the site and the app with its Command Center. This is the step the work below serves.'),
    ('later', 'The bot opened to users, free to use',
     'Planned once step 1 holds - not planned yet.'),
    ('later', 'The app opened as open source',
     'After step 2 - not planned yet.'),
]
OPEN_STATES = ('todo', 'claimed', 'running', 'blocked')
# a goal whose own title names a private word gets this plain name instead of "(title withheld)"
GOAL_PLAIN = {'g_bot': 'BOT: the live bot and the hosted users run hands-off and honest (the bot lane)'}


def roadmap_rows(goals, rows, forbidden=None, keep=12):
    """(goals from /api/goals, open board rows) -> the roadmap's flat rows, each with its level and parent (pure).
    level 'road' (the steps), 'goal' (an active goal, under step 1), 'task' (an open row, under its goal)."""
    out = [{'level': 'road', 'key': 'road%d' % i, 'parent': '', 'step': i, 'state': st, 'title': t, 'note': n}
           for i, (st, t, n) in enumerate(ROAD, 1)]
    active = [g for g in goals or [] if str(g.get('status') or '') == 'active']
    by_fleet = {}
    for g in active:
        gid = str(g.get('id') or '')
        fleet = 'engine' if gid == 'g_engine' else 'bot' if gid == 'g_bot' else 'site' if gid.startswith('goal_site') else ''
        by_fleet.setdefault(fleet, []).append(gid)
    tasks = {}
    ids = {str(g.get('id')) for g in active}
    for r in rows or []:
        if str(r.get('status') or '') not in OPEN_STATES or 'RSI-CARD' in str(r.get('title') or ''):
            continue
        gid = str(r.get('goal_id') or '')
        fleet = str(r.get('fleet') or '')
        if gid not in ids:
            # only a row that names NO goal falls back to its fleet's one goal: a row of a closed goal is not that goal's work
            one = [] if gid else by_fleet.get(fleet) or []
            gid = one[0] if len(one) == 1 else 'loose_' + (fleet or 'other')
        tasks.setdefault(gid, []).append(r)
    order = {'running': 0, 'claimed': 1, 'blocked': 2, 'todo': 3}

    def task_rows(gid, rs):
        rs = sorted(rs, key=lambda r: (order.get(str(r.get('status')), 9), str(r.get('created') or r.get('id') or '')))
        return [{'level': 'task', 'key': str(r.get('id')), 'parent': gid, 'title': safe_title(r.get('title'), forbidden),
                 'owner': str(r.get('assignee') or 'nobody yet'), 'state': str(r.get('status') or ''),
                 'ready': bool(r.get('ready'))} for r in rs[:keep]], max(0, len(rs) - keep)
    for g in active:
        gid = str(g.get('id'))
        ms = g.get('milestones') or []
        tr, more = task_rows(gid, tasks.get(gid, []))
        gt = safe_title(g.get('title'), forbidden)
        if 'withheld' in gt and gid in GOAL_PLAIN:
            gt = GOAL_PLAIN[gid]
        out.append({'level': 'goal', 'key': gid, 'parent': 'road1', 'title': gt,
                    'owner': str(g.get('owner') or ''), 'state': 'active', 'progress': g.get('progress'),
                    'open_tasks': len(tasks.get(gid, [])), 'more': more,
                    'lines_open': sum(1 for m in ms if m.get('status') in ('todo', 'doing', 'blocked'))})
        out += tr
    for gid in sorted(k for k in tasks if k.startswith('loose_')):
        tr, more = task_rows(gid, tasks[gid])
        out.append({'level': 'goal', 'key': gid, 'parent': 'road1', 'loose': True, 'owner': gid[6:],
                    'title': '%s work not tied to a goal yet' % gid[6:].capitalize(), 'state': 'unlinked',
                    'open_tasks': len(tasks[gid]), 'more': more, 'progress': None, 'lines_open': 0})
        out += tr
    return out


# PROOF-TODAY (engine 11-23 ~7:3x PM local, the admin: "you dont prove master you are imporving"): the page listed what
# landed, never what it changed. Every vitals meter's first reading of the admin's day (local midnight, UTC-5) beside its
# newest, judged by state only (RED < AMBER < GREEN), so the page says what moved - better, worse or the same - from the
# meters' own record, never from engine's words.
VITALS_LOG = os.path.join(ENG, 'vitals.jsonl')
STATE_RANK = {'RED': 0, 'BLIND': 0, 'AMBER': 1, 'GREEN': 2}
METER_PLAIN = {
    'stage2_days': 'Days of GPU tests waiting', 'empty_shards': 'GPU test results that came back empty (%)',
    'one_place': 'Checkouts behind their main line',
    'approved_list': 'Our tested strategies a new user may run',
    'free_output': 'Free fleet output (rows an hour against the day before)',
    'memory_health': 'Memory notes not yet filed (uncurated)', 'memory_use': 'Working seats that never ask the memory (%)', 'expert_skills': 'Seat-areas worked with no expert skill loaded',
    'hlev_swap': 'Hours since the bot was handed new HLEV models', 'gpu_duty': 'GPU busy (% of the 50 % cap)',
    'phone_seats': 'Phone seats at work', 'seat_twice': 'Seats running on two machines at once', 'ram_free': 'Free memory (GB)', 'live_stale': 'Live-page sections gone stale',
    'uptime': 'Public things up (site, broadcast, Wi-Fi, door, phones)', 'dead_links': 'Data-flow links broken or retired',
    'phone_judge': 'Phone judges catching planted faults', 'card_moves': 'Minutes since the card last moved',
    'master_reds': 'Master test files red with no row', 'trunk_moves': 'Hours since the strategy base last improved', 'ships': 'Hours since a better setting reached the bot',
    'closed_lanes': 'Tests no lane can run', 'stray_windows': 'Stray console windows on screen', 'window_flashes': 'Console windows that flashed on screen', 'repo_identity': 'The name the engine repo signs commits with', 'seat_held': 'Seats an agent left paused while rows wait', 'seat_no_act': 'Running seats with no row work in 6 hours', 'run_gate': 'Tasks waiting for the machine', 'model_rows': 'Phone models answering with no row in the scores table', 'desktop_reading': 'The desktop\'s free RAM and strays', 'loop_errors': 'Loops failing every run', 'research_posting': 'Research cards posted', 'stale_candles':
    'GPU tests on months-old price data', 'retro_age': 'Hours since the last retro', 'guides_fresh': 'Hours since the study last changed the leader guides','broadcast': 'Live stream',
    'weekly_yield': 'Ideas that held the weekly test, per 1,000 GPU tests', 'workflow_yield': 'what each kind of row delivers',
    # SYSTEM-TAB (site 11-24 seq 83744): the 11 meters the tab showed by their code word, and the new job_load
    'card_share': 'What the GPU spent its time on (24 h)', 'bridges': 'Watched files gone stale',
    'shortcuts': 'Desktop icons that open nothing or an old app',
    'confirm_oldest': 'Oldest confirm run still going (hours)',
    'confirm_twin_share': 'Waiting confirm runs that are null twins (share)',
    'kernel_cache': 'GPU kernel cache ready', 'idle_ram': 'Idle build daemons holding memory (MB)',
    'round': 'Phone work round state', 'study_quality': 'Study cards that only name a knob (share)',
    'skills_unused': 'Skills nobody loaded in 14 days', 'shard_meter': 'GPU hunt shard lines read',
    'ship_stall': 'Ships the bot loaded but nobody marked live', 'job_load': 'Job processes alive on average',
    'roster': 'Agents not where the roster policy puts them',
    'dm_ask_age': 'Minutes the oldest lead ask to engine has waited unanswered',
    'live_tree': 'Commits the live checkout lacks from master, and for how long',
    'text_lander': 'Phone answers judged by the text lander (last 3 passes)',
    # RELEASE-SHARE (forge 12-09, row t_261209012438c180af): how much of the paid seats' work is on the release
    'release_share': 'The release share of the rows the paid seats hold (%)',
    'blocked_orphans': 'Blocked rows with no owner (and blocked rows with no word in a day)',
    # SUPPLY-GATE (forge 11-25, row t_261125015844e2f109): seats idle while the lane holds cards
    'seat_wait': 'Awake free seats waiting over 5 min while cards are open',
    'area_mix': 'Open rows held by an agent outside the area of the lead who made them',
    # LEAD-SHARE (engine 11-26, row t_261126014438348578): how much of the day's landings the lead landed itself
    'lead_share': 'Branches engine landed itself (share of the admin\'s day)',
    # VULTR-HEALTH (forge 12-01, RUN-GATE D, row t_26120121345703973a): the server the live bot runs on, read only
    'vultr_health': 'The Vultr server the live bot runs on (RAM, disk, foreign hogs)',
    # STAMP-METER (forge 12-02, row t_261202231708303ac6): dated candle files that stopped rebuilding after a rewrite
    'candle_stamps': 'Dated candle files that no longer rebuild from their one file',
    # RUNNER-LANE (capella 12-07, RL6 row t_261207165955bfd382): the study/runner lane's cost and health as one read
    'runner_lane': 'Runner minutes bought in 24 h, and whether dispatch is on'}


# a numeric meter whose state did not change still moved: lower is better for these, higher for those (5 % of the start)
LOWER_BETTER = {'workflow_yield', 'stage2_days', 'empty_shards', 'live_stale', 'dead_links', 'stale_candles', 'hlev_swap', 'card_moves', 'retro_age',
                'memory_health', 'memory_use'}
HIGHER_BETTER = {'gpu_duty', 'ram_free', 'phone_judge', 'research_posting', 'weekly_yield'}


def _local_day_start(now, offset_h=-5):
    import datetime as _dt
    loc = _dt.datetime.fromtimestamp(now + offset_h * 3600, _dt.timezone.utc)
    mid = _dt.datetime(loc.year, loc.month, loc.day, tzinfo=_dt.timezone.utc)
    return mid.timestamp() - offset_h * 3600


def _by_value(name, a, b):
    """'better' / 'worse' / 'same' by the value alone, for a meter with a known direction"""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)) or isinstance(a, bool) or isinstance(b, bool):
        return 'same'
    if not (math.isfinite(a) and math.isfinite(b)):     # a NaN/inf reading is no direction (AUDIT-FIX finding 25)
        return 'same'
    if abs(b - a) <= 0.05 * max(abs(a), 1e-9):
        return 'same'
    up = b > a
    if name in LOWER_BETTER:
        return 'worse' if up else 'better'
    if name in HIGHER_BETTER:
        return 'better' if up else 'worse'
    return 'same'


def calendar_ts(iso):
    """'YYYY-MM-DDTHH:MM:SSZ' -> unix seconds (UTC)"""
    import calendar
    return calendar.timegm(time.strptime(iso, '%Y-%m-%dT%H:%M:%SZ'))


def proof_rows(lines, now=None):
    """[{meter, label, first_at, first, first_state, now, now_state, moved}] from vitals.jsonl lines: each meter's first
    reading since the admin's local midnight beside the newest reading (pure)"""
    import calendar
    now = time.time() if now is None else now
    start = _local_day_start(now)
    reads = []
    for ln in lines or []:
        try:
            d = json.loads(ln)
            t = calendar.timegm(time.strptime(str(d.get('at')), '%Y-%m-%dT%H:%M:%SZ'))
        except (ValueError, TypeError):
            continue
        if t >= start:
            reads.append((t, d))
    if not reads:
        return []
    reads.sort(key=lambda x: x[0])
    first = {}
    for t, d in reads:
        for m in d.get('meters') or []:
            first.setdefault(m.get('name'), (t, m))
    t_now, newest = reads[-1]
    out = []
    for m in newest.get('meters') or []:
        name = m.get('name')
        t0, m0 = first.get(name, (t_now, m))
        a, b = STATE_RANK.get(m0.get('state'), 1), STATE_RANK.get(m.get('state'), 1)
        val = lambda v: v if isinstance(v, (int, float, str)) or v is None else json.dumps(v)[:60]   # noqa: E731
        moved = 'better' if b > a else 'worse' if b < a else _by_value(name, m0.get('value'), m.get('value'))
        out.append({'meter': name, 'label': METER_PLAIN.get(name, str(name).replace('_', ' ')),
                    'first_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t0)), 'first': val(m0.get('value')),
                    'first_state': m0.get('state'), 'now': val(m.get('value')), 'now_state': m.get('state'),
                    'moved': moved, 'note': 'still red' if m.get('state') in ('RED', 'BLIND') and moved == 'better' else ''})
    order = {'better': 0, 'worse': 1, 'same': 2}
    return sorted(out, key=lambda r: (order[r['moved']], r['now_state'] != 'RED', r['label']))


def board_roadmap(h):
    """the active goals and every open row of the board (all fleets) for roadmap_rows"""
    goals, rows = [], []
    try:
        r = h.call('/api/goals') or {}
        goals = r.get('goals') if isinstance(r, dict) else r
    except Exception:                                       # noqa: BLE001 - the roadmap stands with what it read
        pass
    for st in OPEN_STATES:
        try:
            rows += (h.call('/api/v2/tasks?status=%s&limit=500' % st) or {}).get('tasks') or []
        except Exception:                                   # noqa: BLE001
            pass
    return goals or [], rows


def landed_today(repo=REPOS[0], run=None):
    """what reached origin/master since local midnight: sha, time, the row tag, the first line.
    AUDIT-FIX 12: a git that could not read the log RAISES - it used to return [] and report a failed read as
    "nothing landed"."""
    import datetime as _dt
    since = _dt.datetime.now().astimezone().replace(hour=0, minute=0, second=0, microsecond=0).isoformat()
    run = run or (lambda argv: subprocess.run(argv, capture_output=True, text=True, timeout=60, check=True, **NOWIN).stdout)
    try:
        out = run(['git', '-C', repo, 'log', 'origin/master', '--no-merges', '--since', since, '--format=%h%x09%cI%x09%s'])
    except (OSError, subprocess.SubprocessError) as e:
        raise RuntimeError('could not read %s: %s' % (repo, str(e)[:160])) from e
    rows = []
    for ln in str(out or '').splitlines():
        p = ln.split('\t', 2)
        if len(p) == 3:
            m = re.match(r'([A-Z][A-Z0-9-]{2,})\b', p[2])
            rows.append({'sha': p[0], 'at': p[1], 'tag': m.group(1) if m else '', 'what': p[2][:220]})
    return rows


def write_dash(files, out_dir=DASH, now=None):
    os.makedirs(out_dir, exist_ok=True)
    at = time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime(now or time.time()))
    for name, rows in files.items():
        p = os.path.join(out_dir, name)
        with open(p + '.tmp', 'w', encoding='utf-8') as f:
            json.dump({'rows': rows, 'meta': [{'label': 'Made by', 'value': 'tools/work_tree.py --dash'},
                                              {'label': 'At', 'value': at}]}, f, ensure_ascii=False)
        _safe_replace(p + '.tmp', p)
    return out_dir


def selftest():
    ok, n = 0, 0

    def t(cond, what):
        nonlocal ok, n
        n += 1
        ok += 1 if cond else 0
        print(('ok   ' if cond else 'FAIL ') + what)
    reading = {'at': 'x', 'met': 1, 'of': 2, 'declare': False, 'criteria': [
        {'name': 'card_used', 'met': False, 'why': 'GPU 37.8 %'}, {'name': 'ships_weekly', 'met': True, 'why': '30 h'}]}
    q = [{'row': 't_duty', 'meter': 'gpu_duty_hour', 'before': 37.8, 'want': '>=45', 'after': '2026-11-22T00:15Z',
          'verdict': {'result': 'pass', 'effect': 'improved', 'value': 48.0}},
         {'row': 't_x', 'meter': 'brand_new_meter', 'before': 1, 'want': '<=0', 'after': 'y'}]
    tr = tree(reading, q, [{'id': 't_o', 'title': 'open', 'status': 'claimed', 'ready': {'sha': 'abcdef1234'}}],
              {'engine': [{'branch': 'engine/x'}]}, now=1795306500)
    names = [c['name'] for c in tr['criteria']]
    t(names == ['card_used', 'ships_weekly', '(other meters)'], 'criteria in the reading order, then the changes no criterion owns')
    t(tr['criteria'][0]['changes'][0].get('due') == '2026-11-22T01:15:00Z' and 'due' not in tr['criteria'][2]['changes'][0],
      'a change carries when its verdict is due (the window of its meter); an unknown meter has none')
    t(tr['criteria'][0]['changes'][0]['row'] == 't_duty' and tr['criteria'][1]['changes'] == [],
      'a change hangs under the criterion its meter serves')
    t(tr['open'][0]['ready'] == 'abcdef12' and tr['goal']['met'] == 1 and not tr['goal']['declare'], 'open rows carry their READY sha')
    hd = tree(reading, q, [], {}, now=1795306500, handed=[
        {'id': 't_b', 'title': 'CARD-MULTI-RUN', 'status': 'claimed', 'assignee': 'forge'},
        {'id': 't_a', 'title': 'SWEEP-HUNT-WORLD', 'status': 'todo', 'agent': 'engine_helper', 'assignee': None},
        {'id': 't_e', 'title': 'mine', 'status': 'claimed', 'assignee': 'engine'},
        {'id': 't_r', 'title': '[RSI-CARD] x', 'status': 'todo', 'assignee': 'phone_s23'}])['handed']
    t([(x['who'], x['id']) for x in hd] == [('engine_helper', 't_a'), ('forge', 't_b')] and 'handed to the fleet: 2' in text(
        dict(tr, handed=hd)), 'rows engine handed out show with their holder; engine\'s own and the RSI cards do not')
    sl = [{'at': '2026-11-22T02:09:30Z', 'c': {'card_used': [0, 34.9], 'ships_weekly': [1, 152.0]}},
          {'at': '2026-11-22T03:09:30Z', 'c': {'card_used': [0, 36.5]}},
          {'at': '2026-11-22T05:09:30Z', 'c': {'card_used': [1, 41.0], 'ships_weekly': [1, 3.0]}}]
    tg = trends(sl)
    t(tg['card_used'] == [['2026-11-22T03:09:30Z', 36.5, 0], ['2026-11-22T05:09:30Z', 41.0, 1]]
      and tg['ships_weekly'] == [['2026-11-22T05:09:30Z', 3.0, 1]],
      'a criterion\'s trend: one point per 2 h slot (its last), oldest first, with its met mark')
    tt = tree(reading, q, [], {}, now=1795306500, trend=tg)
    t(tt['criteria'][0]['trend'][-1][1] == 41.0 and 'trend 36.5 -> 41.0 over 2 points' in text(tt),
      'the trend hangs on its criterion and the text says where it went')
    lines = ['2026-11-21T23:24:09Z MIN GAIN: online_hmm_violent_prob_e563fb_lo beat the trunk but lifted the fresh median by 0.97 % (< 2.0 %): not adopted',
             '2026-11-21T23:30:00Z research branch X: round 2 card RS1',
             '2026-11-22T09:00:00Z THE TRUNK CLIMBED: ns_20261122T0512 joins it (why)']
    ind = indicator({'trunk': {'B4L_WT_N3': '4'}, 'history': [{'at': '2026-11-17T03:19:44Z', 'why': 'n3 = 4'}],
                     'near': {'pool': {'lix_0f587b_lo': {}}}}, lines, {'days': 59.5, 'why': '59 days of queue'})
    t([v['result'] for v in ind['verdicts']] == ['ADOPTED', 'near-miss'] and ind['verdicts'][1]['lift'] == 0.97
      and ind['since'] == '2026-11-17T03:19:44Z' and ind['near_pool'] == ['lix_0f587b_lo'],
      'INDICATOR-TREE: the trunk, its date, the weekly verdicts newest first (a near-miss with its lift), the near pool')
    t('INDICATOR trunk' in text(dict(tr, indicator=ind)) and '+0.97 % (floor 2.0 %)' in text(dict(tr, indicator=ind)),
      'INDICATOR-TREE: the text leads with the indicator')
    txt = text(tr)
    t('pass improved (48.0)' in txt and '[ ] card_used' in txt and 'in flight: 1 worktrees' in txt, 'the text shows verdicts, marks and flight')
    por = 'worktree C:/r\nHEAD 1111111111\nbranch refs/heads/master\n\nworktree C:/w/wt\nHEAD 2222222222\nbranch refs/heads/forge/fix\n'
    fl = in_flight(repos=('C:/r',), run=lambda argv, cwd: por if 'worktree' in argv else '  master\n')
    t(sorted(fl) == ['engine', 'forge'] and fl['forge'][0]['branch'] == 'forge/fix' and fl['engine'][0]['merged'],
      'worktrees by owner from the branch prefix (mine.py\'s rule); master reads merged')
    fl2 = in_flight(repos=('C:/no-such-repo',), run=lambda argv, cwd: (_ for _ in ()).throw(RuntimeError('unreadable')))
    t(fl2.get('?') and fl2['?'][0]['path'] == '(not readable)' and 'engine' not in fl2,
      'a repo that cannot be read is left out and SAID under ?, never folded into an owner')
    g = {'id': 'g_engine', 'milestones': [{'title': 'SL0 SuperLeader: 3 of 9', 'status': 'doing'},
                                          {'title': 'JGAP-waste the judge proposes waste_corrections: ...', 'status': 'todo'}]}
    pr = proposals(g)
    t(pr[0]['class'] == 'waste' and pr[0]['text'] == 'the judge proposes waste_corrections: ...' and pr[0]['status'] == 'todo'
      and pr[0]['decision'].startswith('waiting') and proposals(None) == [],
      'the judge\'s JGAP proposals come off the hub goal; criteria lines and a missing goal give none')
    pt = point(dict(tr, proposals=pr))
    t(pt['met'] == 1 and pt['changes'] == 2 and pt['pass'] == 1 and pt['fail'] == 0 and pt['open'] == 1 and pt['proposals'] == 1
      and pt['worktrees'] == 1, 'a history point counts criteria held, verdicts, changes, open rows, proposals, worktrees')
    pts = [{'at': '2026-11-%02dT%02d:%02d:00Z' % (d, h, m), 'met': d} for d in (10, 20, 21) for h in (0, 1, 3) for m in (0, 30)]
    hs = history(pts)
    t(all(p['at'] >= '2026-11-14' for p in hs) and [p['at'] for p in hs][-1] == '2026-11-21T03:30:00Z'
      and len([p for p in hs if p['at'].startswith('2026-11-21T00') or p['at'].startswith('2026-11-21T01')]) == 1,
      'history keeps 7 days, one point per 2 h slot (its last), oldest first')
    # FREE-PLANTS round 2 (row t_2611231608071fd81d): the five PROVEN plants of atlas/current/audit/
    # atlas-current-audit-free-mutate-tools-work-tree-round2.md - each kills its own named mutant.
    t(indicator({'trunk': {}, 'history': [{'at': '2026-11-01T00:00:00Z', 'why': 'old'}, {'at': '2026-11-17T03:19:44Z', 'why': 'new'}]}, [])['since'] == '2026-11-17T03:19:44Z',
      'INDICATOR-TREE: since reads the LAST history entry, not the first')
    t(indicator({'near': {'pool': {'zz_1': {}, 'aa_2': {}, 'mm_3': {}}}}, [])['near_pool'] == ['aa_2', 'mm_3', 'zz_1'],
      'INDICATOR-TREE: the near pool reads SORTED, not in dict order')
    t(handed_rows([{'id': 't_p', 'title': 'X', 'status': 'claimed', 'assignee': 'forge', 'agent': 'engine_helper'}])[0]['who'] == 'forge',
      'a handed row names its ASSIGNEE when it has one, else the routed agent')
    t(handed_rows([{'id': 't_q', 'title': 'Y', 'status': 'claimed', 'assignee': 'forge', 'ready': {'sha': 'abcdef1234'}}])[0]['ready'] == 'abcdef12',
      'a handed row carries its READY sha cut to exactly 8')
    t(proposals({'milestones': [{'title': 'JGAP-waste x: y', 'status': 'done'}]})[0]['decision'] == 'approved'
      and proposals({'milestones': [{'title': 'JGAP-waste x: y', 'status': 'dropped'}]})[0]['decision'] == 'vetoed',
      'a JGAP done reads approved and a dropped reads vetoed')
    dt_ = {'criteria': [{'name': 'idle_corrections', 'met': False, 'why': 'w', 'trend': [['a', 13, 0], ['b', 11, 0]],
                         'changes': [{'row': 't_1', 'before': 13.0, 'want': '<=1', 'verdict': {'result': 'fail', 'effect': 'improved'}}]},
                        {'name': '(other meters)', 'met': None, 'changes': []}],
           'open': [{'id': 't_a', 'title': '[D2] GPT-KEY-USE: x', 'status': 'claimed'}],
           'handed': [{'id': 't_b', 'who': 'atlas', 'status': 'blocked', 'title': 'Y'}, {'id': 't_a', 'title': 'dup'}],
           'indicator': {'trunk': {'B4L_REENTRY': '1.5:60'}}}
    dr = dash_rows(dt_, {'criteria': [{'name': 'idle_corrections', 'value': 24}]}, forbidden=lambda s: 'key' if 'SECRET' in s else None)
    t([c['label'] for c in dr['criteria.json']] == ['Never sits idle while work exists'] and dr['criteria.json'][0]['trend'] == '13 11'
      and dr['criteria.json'][0]['value'] == 24, 'DASH: a criterion row has its plain name, value and trend; "(other meters)" is no criterion')
    t(dr['changes.json'][0]['result'] == 'fail' and [w['id'] for w in dr['work.json']] == ['t_a', 't_b']
      and dr['work.json'][0]['title'] == 'GPT-KEY-USE: x', 'DASH: a change keeps its verdict; work rows once each, the [Dn] tag off')
    t(safe_title('GPT-USE: a SECRET thing', lambda s: 'key' if 'SECRET' in s else None) == 'GPT-USE (title withheld: it names a private word)', 'DASH: a private title is withheld, its row tag kept')
    t(landed_today(run=lambda argv: 'abc1234\t2026-11-23T11:47:02-05:00\tLIVE-NO-WORKTREE: the block leaves\n') ==
      [{'sha': 'abc1234', 'at': '2026-11-23T11:47:02-05:00', 'tag': 'LIVE-NO-WORKTREE', 'what': 'LIVE-NO-WORKTREE: the block leaves'}],
      'DASH: a landing row carries its row tag')
    # ROADMAP: road -> active goals -> open rows; a row finds its goal by goal_id, else its fleet's single goal, else the
    # fleet's "not tied to a goal" group (shown, never hidden); done rows, RSI cards and done goals stay out
    gl = [{'id': 'g_engine', 'title': 'ENGINE: x', 'owner': 'engine', 'status': 'active', 'progress': 80,
           'milestones': [{'status': 'doing'}, {'status': 'done'}]},
          {'id': 'goal_site_light_1117', 'title': 'SITE-LIGHT: y', 'owner': 'site', 'status': 'active'},
          {'id': 'goal_site_seen', 'title': 'SITE-SEEN: z', 'owner': 'site', 'status': 'active'},
          {'id': 'goal_old', 'title': 'OLD', 'status': 'done'}]
    rw = [{'id': 't_1', 'fleet': 'engine', 'status': 'todo', 'title': '[D2] A: one', 'assignee': None},
          {'id': 't_2', 'fleet': 'engine', 'status': 'running', 'title': 'B: two', 'assignee': 'forge', 'ready': {'ok': True}},
          {'id': 't_3', 'fleet': 'site', 'status': 'claimed', 'title': 'C: three', 'assignee': 'site'},
          {'id': 't_4', 'fleet': 'site', 'status': 'todo', 'title': 'D: four', 'goal_id': 'goal_site_seen'},
          {'id': 't_5', 'fleet': 'engine', 'status': 'done', 'title': 'E: done'},
          {'id': 't_6', 'fleet': 'engine', 'status': 'todo', 'title': '[D3] RSI-CARD LZ1 [TEXT] x'}]
    rm = roadmap_rows(gl, rw, forbidden=lambda s: None)
    lv = [(r['level'], r['key'], r['parent']) for r in rm]
    t([x for x in lv if x[0] == 'road'] == [('road', 'road1', ''), ('road', 'road2', ''), ('road', 'road3', '')]
      and rm[1]['state'] == 'later', 'ROADMAP: three road steps, only the first is now')
    t([x[1] for x in lv if x[0] == 'goal'] == ['g_engine', 'goal_site_light_1117', 'goal_site_seen', 'loose_site']
      and all(x[2] == 'road1' for x in lv if x[0] == 'goal'), 'ROADMAP: the active goals under step 1, done goals out, '
      'and a loose group for a fleet with two goals')
    t([x[1] for x in lv if x[2] == 'g_engine'] == ['t_2', 't_1'] and [x[1] for x in lv if x[2] == 'goal_site_seen'] == ['t_4']
      and [x[1] for x in lv if x[2] == 'loose_site'] == ['t_3'],
      'ROADMAP: a row goes to its goal_id, else its fleet\'s one goal (running first), else the loose group; done rows and RSI cards stay out')
    eg = next(r for r in rm if r['key'] == 'g_engine')
    t(eg['open_tasks'] == 2 and eg['lines_open'] == 1 and next(r for r in rm if r['key'] == 't_1')['title'] == 'A: one'
      and next(r for r in rm if r['key'] == 't_1')['owner'] == 'nobody yet' and next(r for r in rm if r['key'] == 't_2')['ready'],
      'ROADMAP: a goal counts its open rows and open lines; a row keeps its plain title, its owner and its READY')
    # PROOF-TODAY: first reading of the admin's day beside the newest; RED -> GREEN is better, GREEN -> RED worse; a reading
    # before local midnight (UTC-5) is yesterday's and never counts
    pv = [json.dumps({'at': '2026-11-23T04:30:00Z', 'meters': [{'name': 'gpu_duty', 'value': 20.0, 'state': 'GREEN'}]}),
          json.dumps({'at': '2026-11-23T06:02:00Z', 'meters': [{'name': 'gpu_duty', 'value': 28.4, 'state': 'RED'},
                                                               {'name': 'phone_seats', 'value': '15/15', 'state': 'GREEN'}]}),
          json.dumps({'at': '2026-11-23T23:02:00Z', 'meters': [{'name': 'gpu_duty', 'value': 42.9, 'state': 'GREEN'},
                                                               {'name': 'phone_seats', 'value': '1/10', 'state': 'RED'},
                                                               {'name': 'ram_free', 'value': 11.1, 'state': 'GREEN'}]})]
    pr = {r['meter']: r for r in proof_rows(pv, now=calendar_ts('2026-11-23T23:30:00Z'))}
    t(pr['gpu_duty']['moved'] == 'better' and pr['gpu_duty']['first'] == 28.4 and pr['phone_seats']['moved'] == 'worse'
      and pr['ram_free']['moved'] == 'same' and pr['gpu_duty']['label'].startswith('GPU busy')
      and _by_value('stage2_days', 111.8, 20.1) == 'better' and _by_value('gpu_duty', 40.0, 41.0) == 'same',
      'PROOF-TODAY: each meter\'s first reading of the admin\'s day beside the newest: RED->GREEN better, GREEN->RED worse, '
      'a reading before local midnight never counts')
    print('WORK TREE SELFTEST: %d of %d' % (ok, n))
    return 0 if ok == n else 1


def main(argv):
    if '--selftest' in argv:
        return selftest()
    rows, h = board_open()
    t = tree(_load(os.path.join(ENG, 'superleader.json'), {}), _load(os.path.join(ENG, 'judge_queue.json'), []), rows, in_flight(),
             handed=board_handed(h), trend=trends(_jsonl_tail(SL_HISTORY)))
    hg = hub_goal(h)
    t['goal']['measures'] = measures_lines()                # SL-18-NOT-SUPERLEADER: sl_measures.json, never the 18
    t['goal'].update(goal_words(hg))                        # SUPERLEADER-GOAL: the hub goal is the one source of its words
    t['proposals'] = proposals(hg)                          # the judge's proposed criteria: the judge evolving, visible
    t['indicator'] = read_indicator()                       # INDICATOR-TREE: the main work's own state, first on the page
    try:
        t['goal']['measures'] = read_measures()             # SL-MEASURES: the goal's 4 measures from real records
    except Exception:  # noqa: BLE001
        t['goal']['measures'] = []
    if '--publish' in argv:                                 # TREE-HISTORY: one point a publish (the job, every 30 min)
        with open(HISTORY, 'a', encoding='utf-8') as f:
            f.write(json.dumps(point(t)) + '\n')
    t['history'] = history(_jsonl_tail(HISTORY))
    tmp = OUT + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(t, f, indent=1)
    _safe_replace(tmp, OUT)
    if '--publish' in argv:
        h.call('/api/artifacts', {'slug': 'work-tree', 'type': 'data', 'ext': 'json', 'history': False,
                                  'title': 'engine work tree: goal -> criteria -> changes -> verdicts, + work in flight',
                                  'body': json.dumps(t, indent=1)})
        print('published engine/current/data/work-tree.json')
    if '--dash' in argv:                                    # WORK-TREE-DASH: the rows of the admin's dashboard
        try:
            landed = landed_today()
        except RuntimeError as e:                           # AUDIT-FIX 12: an unreadable log is said, never "nothing landed"
            landed = [{'sha': '', 'at': '', 'tag': 'UNREADABLE', 'what': str(e)}]
        files = dash_rows(t, _load(os.path.join(ENG, 'superleader.json'), {}), landed)
        files['roadmap.json'] = roadmap_rows(*board_roadmap(h))     # ROADMAP: road -> goals -> tasks, from the board
        try:
            with open(VITALS_LOG, encoding='utf-8') as f:
                vlines = f.read().splitlines()[-200:]
        except OSError:
            vlines = []
        files['proof.json'] = proof_rows(vlines)                    # PROOF-TODAY: what the meters say moved today
        print('dashboard rows written to', write_dash(files))
        return 0
    print(json.dumps(t, indent=1) if '--json' in argv else text(t))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
