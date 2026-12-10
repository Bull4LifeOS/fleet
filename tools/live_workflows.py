"""live_workflows.py - the LIVE page's Workflows and Agents tabs: each loop stage by stage, and who leads whom (engine, 11-11).

The admin, 11-11: "the live info should be expended to show me your work flows beacuse i belive they are broken" and "add to
the live a tab that will show the agent hierarchy in flow chart so i could verife the work flows are currect". That night the
indicator loop had been frozen 62 h (six hunts behind one dead round) and its study ideas had never reached a hunt, while the
page showed only seat counts and a whole-repo meter stuck at 99.4 %. Here every stage says its count, its newest move and a
colour from that move's age, so a frozen stage is red on the page, not found by the admin.

    build(D, now=None)    {'at', 'headline', 'loops': [...], 'tree': {...}} from the feed's own data D plus the engine's state
                          files and one box read (cached BOX_EVERY_S)
    python tools/live_workflows.py [--json] | --selftest
"""
import calendar
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ENG = os.path.expanduser('~/B4L/agents/engine')
AGENTS = os.path.expanduser('~/B4L/agents')
CC = os.path.expanduser('~/B4L_CommandCenter')
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
BOX_CACHE = os.path.join(ENG, 'live_workflows_box.json')
AG_CACHE = os.path.join(ENG, 'live_workflows_agents.json')
BOX_EVERY_S = 600
AG_EVERY_S = 300
JOBS = os.path.expanduser('~/B4L/jobs/jobs.json')     # the laptop's job table, READ ONLY: which job runs each loop now
ORCH_STATE = None     # fleet_orchestrator.py's own STATE (written every cycle); None: <ENG>/orchestrator_state.json when read
ORCH_STOP = None      # its STOP file; None: <ENG>/ORCH_STOP when read (so a test that moves ENG moves both)

# the box in one ssh: the hunt controllers (hunt_stall.READ), the round lock, the study arms per coin, the newest hunt line,
# and each offload study the box sent to GitHub (one fleet_offload.py study process per study, 11-13)
BOX_CMD = r'''%s
echo "LOCK $(cat ~/engine_loop/round.lock 2>/dev/null | tr -d '\n')"
echo "ARMS $(python3 -c "import json,os;d=json.load(open(os.path.expanduser('~/engine_loop/research_arms.json')));print(json.dumps({k:len(v) for k,v in d.items()}))" 2>/dev/null)"
echo "NEWEST $(ls -t ~/engine_loop/ap_*/run.log 2>/dev/null | head -1 | xargs -r tail -1 | cut -c1-200)"
ps -eo pid=,etimes=,args= | grep "[f]leet_offload.py study" | cut -c1-3000 | sed "s/^ */OFF /"'''


def load(path, default=None):
    try:
        return json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return default


def iso(t):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t)) if t else None


def epoch(s):
    """an ISO time to a timestamp, seconds kept (epoch_s; the minute-cut put 15:16:00 on a line stamped 15:16:17)"""
    return epoch_s(s)


def epoch_s(s):
    """an ISO time to the second ('2026-11-14T15:16:17Z', git's %cI '...-05:00', or minutes only '...T15:16Z'); None when
    it is no time (LIVE-TRUE: epoch() cuts to the minute, which put 15:16:00 on a line stamped 15:16:17)"""
    import datetime as _dt
    s = str(s or '').strip()
    if re.match(r'^\d{4}-\d\d-\d\dT\d\d:\d\dZ$', s):
        s = s[:-1] + ':00Z'
    try:
        t = _dt.datetime.fromisoformat(s.replace('Z', '+00:00'))
    except ValueError:
        return None
    if t.tzinfo is None:
        t = t.replace(tzinfo=_dt.timezone.utc)
    return t.timestamp()


def age_words(s):
    return '%d min' % (s // 60) if s < 3600 else '%.1f h' % (s / 3600.0)


def colour(last, now, green_s, amber_s):
    """GREEN when the stage moved within green_s, AMBER within amber_s, else RED; GREY when it never moved"""
    if not last:
        return 'GREY'
    age = now - last
    if age < 0:            # a stamp from the future (clock skew): not evidence of freshness
        return 'GREY'
    return 'GREEN' if age <= green_s else 'AMBER' if age <= amber_s else 'RED'


def _why(path, now, error):
    """WHY-STALE (MAP-RED t_261207050225a9bd66): a cache that is not rewritten says why in <cache>.why - never in the cache
    file itself, whose age is what the Map reads. error None: the read started and the round ended before it answered"""
    try:
        with open('%s.why' % path, 'w', encoding='utf-8') as f:
            json.dump({'tried': now if isinstance(now, (int, float)) and not isinstance(now, bool) else str(now), 'error': error}, f)
    except OSError:
        pass


def cached(path, every, make, now):
    c = load(path, {}) or {}
    if c.get('t') and now - c['t'] < every:
        return c.get('v')
    _why(path, now, None)
    try:
        v = make()
    except Exception as e:                                  # noqa: BLE001 (the page never dies on one read)
        v = {'error': str(e)[:120]}
    if 'error' not in (v or {}):                            # an exception result is not cached: retry next time
        try:
            json.dump({'t': now, 'v': v}, open(path, 'w', encoding='utf-8'))
            os.remove('%s.why' % path)
        except OSError:
            pass
    else:
        _why(path, now, v['error'])
    return v


def box_read():
    sys.path.insert(0, HERE)
    import hunt_stall as HS
    r = subprocess.run(['ssh', '-o', 'ConnectTimeout=20', 'vultr', BOX_CMD % HS.READ], capture_output=True, text=True,
                       encoding='utf-8', errors='replace', timeout=90, **NOWIN)
    if r.returncode != 0:
        raise RuntimeError('box read failed (ssh exit %s): %s' % (r.returncode, (r.stderr or '').strip()[:200]))
    return parse_box(r.stdout)


def _jobs_by_seat(src):
    """{seat: jobs} from a lock's holders/waiting map; anything that is not a dict of dicts is no reading, not a crash"""
    if not isinstance(src, dict):
        return {}
    return {str(k).split('@')[0]: (h.get('jobs') if isinstance(h, dict) else None) for k, h in src.items()}


def parse_box(out):
    sys.path.insert(0, HERE)
    import hunt_stall as HS
    v = {'ctls': HS.parse(out), 'lock': {}, 'arms': {}, 'newest': '', 'offload': []}
    for ln in out.splitlines():
        if ln.startswith('OFF '):
            v['offload'].append(parse_offload(ln[4:]))
        elif ln.startswith('LOCK '):
            try:
                d = json.loads(ln[5:])
                v['lock'] = {'holders': _jobs_by_seat(d.get('holders')), 'waiting': _jobs_by_seat(d.get('waiting'))} if isinstance(d, dict) else {}
            except ValueError:
                pass
        elif ln.startswith('ARMS '):
            try:
                v['arms'] = json.loads(ln[5:])
            except ValueError:
                pass
        elif ln.startswith('NEWEST '):
            v['newest'] = ln[7:]
    return v


def parse_offload(ln):
    """'<pid> <seconds up> python3 ... fleet_offload.py study --script S --shards N --files a,b,..' -> one offload study"""
    p = ln.split(None, 2)
    a = (p[2] if len(p) > 2 else '').split()

    def arg(k):
        if k not in a[:-1]:
            return None
        i = a.index(k)
        nxt = a[i + 1]
        return nxt if not nxt.startswith('--') else None
    fl = arg('--files')
    return {'pid': p[0] if p else '?', 'up_s': int(p[1]) if len(p) > 1 and p[1].isascii() and p[1].isdigit() else None,
            'script': os.path.basename(arg('--script') or '?'), 'shards': arg('--shards'),
            'files': len(fl.split(',')) if fl else 0}


def agents_read():
    """the agents list from agent_health.py --json; [] when the script is missing, its output is empty or not JSON,
    or the body is anything but a list/dict - never raises"""
    try:
        r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(CC, 'agent_health.py'), '--json'], capture_output=True,
                           text=True, encoding='utf-8', errors='replace', timeout=120, **NOWIN)
        d = json.loads(r.stdout)
    except Exception:
        return []
    if isinstance(d, list):
        return d
    if isinstance(d, dict):
        agents = d.get('agents')
        return agents if isinstance(agents, list) else []
    return []


def last_line(path):
    try:
        with open(path, 'rb') as fh:
            fh.seek(0, 2)
            fh.seek(max(0, fh.tell() - 4000))
            lines = fh.read().decode('utf-8', 'replace').strip().splitlines()
        return json.loads(lines[-1]) if lines else None
    except (OSError, ValueError, IndexError, TypeError):
        return None


def job_words(scripts):
    """['engine_1000_feed every 5 min', ...]: each ENABLED row (the runner's rule: not `enabled: false`) of the job table whose argv runs one of `scripts`, in the
    table's order; None when the table is unread. LIVE-TRUE (wf-indicator-driver-stopped, 11-19): the loop's 'Runs by' was
    a literal naming fleet_orchestrator.py, stopped since 11-14"""
    d = load(JOBS)
    if not isinstance(d, dict):
        return None
    out = []
    for j in d.get('jobs') or []:
        argv = [str(x) for x in j.get('argv') or []] if isinstance(j, dict) else []
        argv_set = set(argv)
        if argv and j.get('enabled', True) is not False and any(sc in argv_set for sc in scripts):   # the runner's own rule (site_jobs.py:259): off is False only, a row with no key runs
            e = int(j.get('every') or 0)
            out.append('%s every %s' % (j.get('name'), '%d min' % (e // 60) if e >= 60 and not e % 60 else '%d s' % e))
    return out


def driver(scripts, tail=''):
    w = job_words(scripts)
    unread = 'the job table (~/B4L/jobs/jobs.json) is unread'
    return (unread + tail if w is None else
            '%s (laptop jobs)%s' % (', '.join(w), tail) if w else 'no enabled job drives this loop%s' % tail)


def newest_test_commit():
    """the time the newest test_*.py change REACHED master, or None: the newest commit of the first-parent chain whose diff
    against its first parent adds or edits a test_*.py (a deletion is no test landed), as live_loop_feed.land_hours counts a
    landing (the lander's merge with the files its branch brought, or a direct commit). LIVE-TRUE (wf-tests-landed-not-money,
    11-19): the stage was dated hour + ':59', 37 min after the real commit and in the future while the hour ran.
    engine/live-true review: '--no-merges' dated the branch's own commit, not its landing (the live repo 11-20: 02:09:16Z
    for the merge that landed it at 02:13:04Z), so a test committed hours before its branch landed read hours ago, AMBER
    or RED beside 'N landed in the last hour'. 0.1 s on the live repo."""
    try:
        r = subprocess.run(['git', '-C', ROOT, 'log', '-1', '-m', '--first-parent', '--diff-filter=d', '--format=%cI', '--',
                            ':(glob)**/test_*.py'],
                           capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=20, **NOWIN)
    except (OSError, subprocess.SubprocessError):
        return None
    return epoch_s((r.stdout or '').strip())


def board_rows():
    """the board's document from its one laptop copy (tools/board_snapshot.py, the board_snapshot job refreshes it every
    60 s; B4L_BOARD_SNAPSHOT=off or a path, as there), or None when it is unread"""
    sys.path.insert(0, HERE)
    try:
        import board_snapshot as BS
        return BS.load()
    except Exception:                                       # noqa: BLE001 (the page never dies on one read)
        return None


OPEN_ST = ('todo', 'claimed', 'running', 'blocked')        # board_snapshot.OPEN_STATUSES


def tally(doc, rx, now):
    """the free lane's rows whose title matches rx (its group 1 names the kind): open (by kind), taken now, made and done
    in 24 h and the newest made, claimed and done times; None when the board is unread"""
    if not doc:
        return None
    out = {'open': 0, 'taken': 0, 'by': {}, 'made_24h': 0, 'done_24h': 0, 'last_made': None, 'last_claim': None, 'last_done': None}
    # RSI-CARD-SHORT (engine 11-28): the copy keeps a closed RSI card a day, and this stage is RED when the newest done card
    # is older than that - with the cards gone it read GREY ('never moved'). The copy's tally of the older done cards
    # (their close hour) keeps last_done; a stand-in was made and closed over a day ago, so the 24-h counts are the copy's.
    stand = []
    try:
        if HERE not in sys.path:
            sys.path.insert(0, HERE)
        import board_snapshot as BS
        if rx.search(BS.TALLY_TITLE):
            stand = BS.tally_rows(doc, statuses=('done',), lane='free')
    except Exception:                                       # noqa: BLE001 (the page never dies on one read)
        stand = []
    for r in (doc.get('rows') or []) + stand:
        m = rx.search(str(r.get('title') or '')) if isinstance(r, dict) and str(r.get('lane')) == 'free' else None
        if not m:
            continue
        s = str(r.get('status'))
        out['taken'] += s in ('claimed', 'running')
        if s in OPEN_ST:
            out['open'] += 1
            out['by'][m.group(1)] = out['by'].get(m.group(1), 0) + 1
        for f, k in (('created_at', 'made'), ('claimed_at', 'claim'), ('done_at', 'done')):
            t = epoch_s(r.get(f))
            if not t or (k == 'done' and s != 'done'):
                continue
            out['last_' + k] = max(out['last_' + k] or 0, t)
            if k in ('made', 'done') and t >= now - 86400:
                out[k + '_24h'] += 1
    return out


IN_CHECK = ('prereg', 'fan_started', 'read', 'unseen_sent', 'mark', 'asked')   # autoship.IN_FLIGHT: the read is out
KILL_ROWS = re.compile(r'\b(QUALITY-MUTATE|FREE-MUTATE|FREE-PLANTS)\b')   # free_flow.py's mutation and plant rows
STUDY_ROWS = re.compile(r'\b(RSI-CARD|RSI-SEED|RSI-VARIANT)\b')   # research_feed.py's (and loop_v2's) study rows


def stage(name, tool, n, words, last, now, green_s=3600, amber_s=6 * 3600, state=None):
    return {'name': name, 'tool': tool, 'n': n, 'words': words, 'last': iso(last), 'state': state or colour(last, now, green_s, amber_s)}


def indicator_loop(now, box, D=None, board=None):
    rf = load(os.path.join(ENG, 'research_feed_state.json'), {}) or {}
    rh = load(os.path.join(ENG, 'research_harvest_state.json'), {}) or {}
    ap = load(os.path.join(ENG, 'autopilot_state.json'), {}) or {}
    ash = load(os.path.join(ENG, 'autoship_state.json'), {}) or {}
    n = lambda v: len(v) if isinstance(v, (list, dict)) else int(v or 0)   # noqa: E731
    # LIVE-TRUE (wf-loops-hardcoded-retired, 11-19): the orchestrator, the box autopilot and research_harvest stopped on
    # 11-14 (ORCH_STOP 09:03:35Z); the loop runs as laptop jobs, and the feed's RSI meter (D.rsi) already reads them
    D = D or {}
    rsi = D.get('rsi') or {}
    r_at = epoch_s(rsi.get('at')) or now

    def r_last(k):
        """the RSI meter's newest move of stage k (its last_h, read at rsi.at) as a time; None when it has none"""
        v = (rsi.get('last_h') or {}).get(k)
        return r_at - float(v) * 3600 if isinstance(v, (int, float)) else None
    ctls = box.get('ctls') or []
    quiet = min([int(c.get('quiet') or 0) for c in ctls]) if ctls else None
    # LIVE-TRUE (wf-hunts-box-newest-line, 11-19): with no controller `quiet` was min([] or [0]) = 0, so the stage said
    # 'newest line 0 min ago' over a box line written 11-14T15:16:17Z; that line is dated by its own stamp now
    nt = epoch_s(str(box.get('newest') or '')[:20])
    newest = ('newest line %d min ago' % (quiet // 60) if ctls else
              'newest line %s (%s ago): %s' % (iso(nt), age_words(now - nt), str(box.get('newest'))[21:121]) if nt
              else 'newest line: none')
    lock = box.get('lock') or {}
    rec = [epoch(v) for v in (ap.get('recorded') or {}).values() if isinstance(v, str) and v[:2] == '20']
    flying = {k: v.get('stage') for k, v in ash.items() if isinstance(v, dict) and v.get('stage') not in (None, 'shipped', 'failed')}
    shipped = [k for k, v in ash.items() if isinstance(v, dict) and v.get('stage') == 'shipped']
    by_hand = [k for k in shipped if ash[k].get('by') in ('hand', 'elsewhere', 'live-equal')]
    ships = []
    try:
        for ln in open(os.path.join(ROOT, 'studies', 'out', 'ship_log.jsonl'), encoding='utf-8'):
            try:
                ships.append(json.loads(ln))
            except ValueError:
                pass
    except OSError:
        pass
    last_ship = max([epoch(s.get('at') or s.get('ts')) or 0 for s in ships] or [0]) or None
    arms = box.get('arms') or {}
    # LIVE-TRUE (wf-study-cards-old-ledger, 11-19): stage 1 counted research_feed_state 'queued', the runner rooms' old
    # ledger (1079, 973 of them closed), timed by research_harvest's last_run (11-14). The study cards are board rows now.
    sc = tally(board_rows() if board is None else board, STUDY_ROWS, now)
    if sc:
        study1 = stage('1 Study cards', 'tools/research_feed.py + loop_v2.py (the board\'s RSI-CARD, RSI-SEED, RSI-VARIANT rows)',
                       sc['open'], '%d open (%s; %d taken now), %d done in 24 h; the free seats read indicator sources and '
                       'answer on the row' % (sc['open'], ', '.join('%s %d' % kv for kv in sorted(sc['by'].items())) or 'none',
                                              sc['taken'], sc['done_24h']), sc['last_done'], now, 6 * 3600, 24 * 3600)
    else:
        closed = set(rf.get('closed_seen') or [])
        left = sum(1 for k in (rf.get('queued') or {}) if k not in closed)    # research_feed.open_count
        try:
            rf_t = os.path.getmtime(os.path.join(ENG, 'research_feed_state.json'))
        except OSError:
            rf_t = None
        study1 = stage('1 Study cards', 'tools/research_feed.py', left,
                       'the board snapshot is unread; research_feed\'s own ledger: %d open, %d done' % (left, n(rf.get('done'))),
                       rf_t, now, 6 * 3600, 24 * 3600)
    # LIVE-TRUE (wf-arms-frozen, 11-19): 'arms on the box: DOGE 24, XRP 24' is research_arms.json of 11-13, read by
    # nothing since the box autopilot stopped; the ideas come from the stage-2 loop (tools/loop_v2.py), which the RSI
    # meter reads (explore.harvest + harvest_source). The old box read stays only while the meter says 'harvest'.
    ex = rsi.get('explore') or {}
    hs = ex.get('harvest_source') or {}
    if ex and hs.get('from') != 'harvest':
        hv = ex.get('harvest') or {}
        ideas2 = stage('2 Ideas to hunt arms', 'tools/loop_v2.py (the stage-2 loop)', hv.get('IDEAS'),
                       'IDEAS %s, CARDS %s written by the stage-2 loop in %s h' % (hv.get('IDEAS'), hv.get('CARDS'), rsi.get('hours') or 24),
                       epoch_s(hs.get('at')), now, 3600, 6 * 3600)
    else:
        ideas2 = stage('2 Ideas to hunt arms', 'tools/research_harvest.py', sum(arms.values()) if arms else None,
                       '%d answers read; arms on the box: %s' % (n(rh.get('seen')), ', '.join('%s %d' % (k.upper(), v) for k, v in sorted(arms.items())) or 'none'),
                       rh.get('last_run'), now, 3600, 6 * 3600)
    # LIVE-TRUE (wf-fresh-stale-source, 11-19): stage 4 counted autopilot_state 'recorded' (last written 11-14T09:15Z,
    # 376, RED) while the GPU loop's gate wrote its holdout and fresh readings every few hours; the RSI meter counts them
    gt = rsi.get('gate') or {}
    if gt:
        gate4 = stage('4 Holdout + fresh accounts', 'tools/gpu_coin_loop.py gate (coin_hunt *.hold.json, *.fresh.json)',
                      gt.get('gpu_gate_reads'),
                      '%s gate reads in %s h (holdout and fresh); %s fresh-account reads, %s confirmed better; a win needs '
                      'better > worse on accounts never selected on' % (gt.get('gpu_gate_reads'), rsi.get('hours') or 24,
                                                                         gt.get('fresh_reads'), gt.get('fresh_confirmed')),
                      r_last('gate'), now, 12 * 3600, 48 * 3600)
    else:
        gate4 = stage('4 Holdout + fresh accounts', 'coin_hunt.py fresh', len(ap.get('recorded') or {}),
                      '%d hunts finished and read; a win needs better > worse on accounts never selected on' % len(ap.get('recorded') or {}),
                      max((e for e in rec if e is not None), default=None), now, 12 * 3600, 48 * 3600)
    # LIVE-TRUE (wf-autoship-forced-green, 11-19): every stage but shipped/failed counted as 'in the checks', dated now
    # and forced GREEN; autoship's own words: queued_restart is the bot's (final for now), leader is HELD. Only
    # autoship.IN_FLIGHT is a check, aged by the RSI meter's waiting rows (hours since the fresh read).
    checks = {k: v for k, v in flying.items() if v in IN_CHECK}
    wait_h = {w.get('row'): w.get('hours') for w in rsi.get('waiting') or [] if isinstance(w, dict)}
    hs5 = [wait_h[k] for k in checks if isinstance(wait_h.get(k), (int, float))]
    held = [k.split('|')[0] for k, v in flying.items() if v == 'leader']
    queued = sorted(str(ash[k].get('queued') or '?') for k, v in flying.items() if v == 'queued_restart')
    other = ['%s (%s)' % (k.split('|')[0], v) for k, v in flying.items() if v not in IN_CHECK and v not in ('leader', 'queued_restart')]
    words5 = ('in the checks now: ' + '; '.join('%s (%s%s)' % (k.split('|')[0], v, ', waiting %.1f h' % wait_h[k] if isinstance(
        wait_h.get(k), (int, float)) else '') for k, v in checks.items())) if checks else 'nothing in the checks'
    words5 += ('; held for the leader: %d (%s)' % (len(held), ', '.join(held))) if held else ''
    words5 += ("; queued for the bot's restart: %d (oldest since %s)" % (len(queued), queued[0])) if queued else ''
    words5 += ('; other: ' + ', '.join(other)) if other else ''
    hunt3 = stage('3 Hunts on the box', 'tools/autopilot.py + coin_hunt.py', len(ctls),
                  '%d running; holds the 50-job lock: %s; waiting: %s; %s' % (
                      len(ctls), ', '.join('%s (%s jobs)' % kv for kv in (lock.get('holders') or {}).items()) or 'none',
                      ', '.join(sorted(lock.get('waiting') or {})) or 'none', newest),
                  now - quiet if ctls else nt, now, 3600, 6 * 3600)
    if not ctls and rsi.get('hunt'):
        # the hunts run on the laptop GPU (forge_gpu_coin_loop, gpu_coin_loop.py --once): the meter's hunt clock, coloured
        # by its own stall limit (limit_h.hunt); gpu_loop.alive is only a note (it reads the hall file, not every turn)
        gl, hl = D.get('gpu_loop') or {}, float((rsi.get('limit_h') or {}).get('hunt') or 6) * 3600
        hunt3 = stage('3 Hunts on the laptop GPU', 'tools/gpu_coin_loop.py', (rsi.get('hunt') or {}).get('gpu_hunts'),
                      '%s GPU hunts in %s h; the GPU loop: %s turns, state written %s%s; the box: no hunt controller, %s' % (
                          (rsi.get('hunt') or {}).get('gpu_hunts'), rsi.get('hours') or 24, gl.get('turns'), gl.get('at') or 'never',
                          '' if gl.get('alive') is not False else ' (%s)' % (gl.get('why') or 'its feed section reads not live'),
                          newest), r_last('hunt'), now, hl / 2, hl)
    st = [
        study1,
        ideas2,
        hunt3,
        gate4,
        stage('5 Auto-ship checks', 'tools/autoship.py', len(checks), words5,
              (r_at - min(hs5) * 3600 if hs5 else None) if checks else last_ship, now, 6 * 3600, 48 * 3600,
              state='AMBER' if checks and not hs5 else None),
        # LIVE-TRUE (wf-live-by-the-loop, 11-19): 6 of the 39 shipped rows carry by 'hand' (autoship.py LEADER-LIVE; it also
        # writes 'elsewhere' and 'live-equal'): the loop's count is the rest, the others are named apart
        stage('6 Live on the bot', 'tools/ship_route.py', len(shipped) - len(by_hand),
              '%d shipped by the loop, %d by hand or elsewhere; newest ship (any route) %s' % (
                  len(shipped) - len(by_hand), len(by_hand), iso(last_ship) or 'none'), last_ship, now, 48 * 3600, 96 * 3600),
    ]
    frozen = ctls and quiet >= 6 * 3600
    return {'id': 'indicator', 'name': 'Indicator loop: the gain', 'why': 'better strategy settings, proven on unseen accounts, shipped to the bot',
            'state': 'RED' if frozen else worst(st[2:4] + [st[0]]), 'stages': st,
            'driver': driver(('tools/research_feed.py', 'tools/loop_v2.py', 'tools/gpu_coin_loop.py', 'tools/screen_runner.py',
                              'tools/autoship.py', 'tools/ship_route.py', 'fleet_orchestrator.py', 'tools/autopilot.py',
                              'tools/research_harvest.py'))}


def worst(stages):
    order = ['RED', 'AMBER', 'GREY', 'GREEN']
    return min((s['state'] for s in stages), key=order.index) if stages else 'GREY'


def fault_loop(now, D, board=None):
    # LIVE-TRUE (wf-money-loop-retired, 11-19): stage 1 read card_supply's supply/state.json, frozen since 11-14 (it ran only
    # inside the stopped orchestrator), and 'Runs by' named card_supply and project_land. The kill work is board rows now:
    # free_flow.py makes QUALITY-MUTATE, FREE-MUTATE and FREE-PLANTS rows, the free seats take them, the autoland jobs land.
    kt = tally(board_rows() if board is None else board, KILL_ROWS, now)
    fl = D.get('flow') or {}
    fg = D.get('fleet_goal') or {}
    mp = fg.get('money_path') or {}
    en = fg.get('engine_now') or {}
    gh = D.get('gain_hours') or {}
    landed = gh.get('landed') or []
    hours = en.get('by_hour')
    hours = hours if isinstance(hours, list) else []        # a NaN or other non-list reading is no readings, never NaN
    retired = not mp and not en
    last_land = None
    for i in range(len(landed) - 1, -1, -1):
        if landed[i]:
            # the newest test commit's own time; without it the start of its hour, never a time in the future
            last_land = newest_test_commit() or (epoch((gh.get('hours') or [None] * len(landed))[i] + ':00') if gh.get('hours') else None)
            break
    st = [
        stage('1 Kill rows made', 'tools/free_flow.py (the board\'s QUALITY-MUTATE, FREE-MUTATE, FREE-PLANTS rows)',
              kt['made_24h'] if kt else None,
              ('%d made in 24 h; %d open now (%s)' % (kt['made_24h'], kt['open'], ', '.join('%s %d' % kv for kv in sorted(kt['by'].items())) or 'none'))
              if kt else 'the board snapshot is unread', kt['last_made'] if kt else None, now, 12 * 3600, 48 * 3600),
        # LIVE-TRUE (wf-kill-cards-runner-queues, 11-19): cards_now.open_total sums the 12 GitHub runner queues, empty since
        # 11-14, so this read 0 and a forced AMBER (0 < 0.25 x seats) while 163 kill rows stood open on the board
        stage('2 Kill rows to seats', 'tools/free_flow.py (the board, free lane)', kt['open'] if kt else None,
              ('%d open (%d taken now), %d done in 24 h; %s free seats awake' % (
                  kt['open'], kt['taken'], kt['done_24h'], '?' if fl.get('awake_free') is None else fl.get('awake_free')))
              if kt else 'the board snapshot is unread',
              (max(kt['last_claim'] or 0, kt['last_done'] or 0) or None) if kt else None, now, 3 * 3600, 12 * 3600),
        # the count is every test_*.py in the repo (live_loop_feed.land_hours), landed by the autoland jobs; project_land
        # stopped with the orchestrator on 11-14
        stage('3 Test files landed (whole repo)', 'git log (tools/live_loop_feed.py land_hours)', sum(landed[-24:]) if landed else None,
              ('%d test-file changes landed in 24 h, %d in the last hour; any test_*.py, not only money code' % (
                  sum(landed[-24:]), landed[-1] if landed else 0) if landed
               else 'unread: no gain_hours reading in this snapshot (not 0 landed)'), last_land, now, 2 * 3600, 6 * 3600),
        stage('4 Money code caught', 'tools/fleet_goal_feed.py', mp.get('done'),
              '%s of %s money files done; engine %s %% (%s faults left)%s' % (
                  mp.get('done'), mp.get('files'), en.get('score'), en.get('alive'),
                  '; %+d in %d h' % change(hours) if len(hours) > 1 else ''),
              epoch(fg.get('at')), now, 1800, 3 * 3600,
              state='GREEN' if (change(hours)[0] or 0) <= 0 else 'AMBER') if not retired else
        # LIVE-TRUE (wf-money-caught-none, 11-19): with G2 retired the fleet goal is the GATES doc (no money_path, no
        # engine_now), and this stage printed 'None of None money files done' dated by GATES.md's time
        stage('4 Money code caught', 'tools/fleet_goal_feed.py', None,
              'no reading: the money meter (G2) was retired 11-16 (live_loop_feed G2_RETIRED), so nothing counts the money '
              'files now', None, now, state='GREY'),
    ]
    return {'id': 'faults', 'name': 'Kill tests: mutants caught',
            'why': 'every fault a mutant plants in our code has a test that kills it (the money path first)',
            'state': worst(st[:3] if retired else st), 'stages': st,
            'driver': 'the free seats take the rows tools/free_flow.py makes (its newest pass %s); %s' % (
                fl.get('at') or 'unread', driver(('engine_autoland', 'tools/text_layer_land.py'), ' land the tests'))}


# THE TEAM (the admin 11-13 14:3xZ, after LIVE drew forge/opencode1/opencode2 as "sub-leads" of runner rooms: "you mixing
# names of agents and keys ?"). Leaders lead; forge is the super agent beside them (the admin: "as mother ship but small
# then your mother ship"), serving every leader in the background; the helpers serve any leader's rows; the free fleet's
# runners belong to the free fleet (engine leads it through the orchestrator). Keys are named go1-go3, never opencode.
LEADERS = ('site', 'engine', 'bot')
HELPERS = ('engine_helper', 'opencode1', 'opencode2', 'opencode3', 'atlas', 'gemini_paid', 'nous1')
ROLE = {'site': 'lead: plan, board, lands the Suite', 'engine': 'leader of the engine and the free fleet: goals, cards, panel',
        'bot': 'the live bot on the server',
        'forge': 'super agent (DeepSeek harness) for every leader: plumbing rows, fleet upkeep, lander and merge, app builds',
        # 11-19 LIVE-TRUE: job words only; the model is the world's (harness and model per agent), never a constant here
        'engine_helper': 'helper: takes what forge cannot fix', 'engine_helper2': 'helper: takes what forge cannot fix',
        'opencode1': 'helper (go1 plan first)', 'opencode2': 'helper (go2 plan first)', 'opencode3': 'helper (go3 plan first)',
        'atlas': 'helper', 'gemini_paid': 'helper', 'nous1': 'helper', 'site2': 'the second site agent',
        'engine_standin': 'the Unreal game builder'}
WSTATE = {'working': 'GREEN', 'waiting': 'GREEN', 'paused': 'AMBER', 'stopped': 'RED'}   # world.agents state -> colour


def route_words(route):
    """agent_ctl's route id -> plain words: the key is go1-go3 (the opencode Go plans), never an agent's name"""
    m = re.match(r'oc-(go|free)-a(\d)$', str(route or ''))
    if m:
        return ('DeepSeek 4.1 Flash on the go%s plan' if m.group(1) == 'go' else 'a Go free model on the go%s key') % m.group(2)
    m = re.match(r'(orca|nvidia)-a(\d)$', str(route or ''))
    if m:
        return 'free DeepSeek 4.1 Flash on %s key %s' % (m.group(1).upper(), m.group(2))
    return str(route or '?')


def room_id(f):
    """a fleet room's key: its GitHub runner number, else its machine (the laptop's free seats have no runner since GitHub
    went off 11-14; str(None) made the chip 'rNone')"""
    return 'r' + str(f.get('runner')) if f.get('runner') is not None else str(f.get('machine') or 'laptop')


def _room_num(key):
    """the runner number of a room key ('r42' or '42'), None for a machine room ('laptop')"""
    s = str(key or '')
    if s.isdigit():
        return int(s)
    return int(s[1:]) if s[:1] == 'r' and s[1:].isdigit() else None


def tree(now, D, agents, box=None):
    """the org tree. 11-19 LIVE-TRUE: the roster is the world's agents (the page's own reading: names, machine, harness, model,
    state); LEADERS/HELPERS are only the fallback when the world lists none (the tree drew opencode1-3, Sonnet and Fable
    while the world said polaris, opus and listed engine_helper2, site2 and the phones)"""
    by = {a.get('name'): a for a in agents or [] if isinstance(a, dict)}
    world = [a for a in (D.get('world') or {}).get('agents') or [] if isinstance(a, dict) and a.get('name') and not a.get('retired')]
    wby = {a['name']: a for a in world}
    seats = {}
    for f in D.get('fleet') or []:
        ag = f.get('agents') or []
        seats[room_id(f)] = {'seats': len(ag), 'working': sum(1 for a in ag if a.get('state') == 'working'),
                                       'state': f.get('state')}

    def node(name, parent, kind):
        a, w = by.get(name) or {}, wby.get(name) or {}
        h = w.get('state') or a.get('health') or ('far' if name == 'bot' else 'unknown')
        # 11-19: 'far' is agent_health's "this laptop does not read it": no reading, so GREY, never GREEN
        st = 'GREEN' if h in ('awake', 'healthy') else 'AMBER' if h == 'dormant' else 'GREY' if h == 'far' else 'RED'
        st = WSTATE.get(h, 'GREY') if w.get('state') else st      # the world's state, when it has one, is the reading
        h = 'far: not read from this laptop' if h == 'far' else h
        words = ROLE.get(name, '' if w else a.get('what') or '')
        if w and name != 'forge':
            words = '; '.join(x for x in (words, ' on '.join(x for x in (w.get('harness'), w.get('model')) if x)) if x)
        if name == 'forge':
            # agent_ctl's chain: paid DeepSeek in the China night, then go1-3 4.1 Flash (after the helpers' share), Go free, others
            fm = (load(os.path.join(CC, 'agent_modes.json'), {}) or {}).get('forge') or {}
            words += '; now on %s' % (route_words(fm.get('route')) if fm.get('mode') == 'day' else 'paid DeepSeek (China night)'
                                      if fm.get('mode') == 'night' else 'nothing: %s' % (fm.get('why') or fm.get('mode') or '?'))
        return {'id': name, 'parent': parent, 'kind': kind, 'health': h, 'state': st, 'words': words}
    nodes = [{'id': 'admin', 'parent': None, 'kind': 'admin', 'health': 'awake', 'state': 'GREEN', 'words': 'the admin: GO on money, keys, public, the live bot'}]
    if world:
        lead = sorted((a['name'] for a in world if a.get('role') == 'lead'), key=lambda n: LEADERS.index(n) if n in LEADERS else 9)
        sup = [a['name'] for a in world if a.get('role') == 'ship']
        rest = [a for a in world if a.get('role') not in ('lead', 'ship')]
    else:
        lead, sup, rest = LEADERS, ('forge',), [{'name': n} for n in HELPERS]
    for n in lead:
        nodes.append(node(n, 'admin', 'leader'))
    for n in sup:
        nodes.append(node(n, 'admin', 'super'))
    groups = {}
    for a in rest:                                       # the laptop's seats are the helpers; each other machine its own group
        m = a.get('machine') or 'laptop'
        groups.setdefault('helpers' if m == 'laptop' else '%s seats' % m, []).append(a['name'])
    for g, names in groups.items():
        kids = [node(n, g, 'helper') for n in names]
        best = max((k['state'] for k in kids), key=['GREEN', 'AMBER', 'GREY', 'RED'].index)   # the worst child is the group's state
        nodes.append({'id': g, 'parent': 'admin', 'kind': 'group', 'state': best,
                      'health': '%d of %d working' % (sum(k['health'] == 'working' for k in kids), len(kids)) if world else "any leader's rows",
                      'words': 'serve every leader; a red goes to forge, which takes to a leader only what needs one' if g == 'helpers'
                      else 'the seats on the %s; serve every leader' % g.rsplit(' ', 1)[0]})
        nodes.extend(kids)
    # 11-13: the chips are the rooms at work (a running room job, or the room says running); an ended room is only counted
    live = {'r' + m.group(1) for j in (D.get('compute') or {}).get('jobs') or [] if isinstance(j, dict) and j.get('state') == 'running'
            for m in [re.match(r'agentfleet room \[(\d+)\]', j.get('workflow') or '')] if m}
    rs = sorted((r for r in seats if r in live or seats[r].get('state') == 'running'),
                key=lambda r: _room_num(r) if _room_num(r) is not None else 10 ** 9)
    work = sum(seats[r]['working'] for r in rs)
    nodes.append({'id': 'free fleet', 'parent': 'engine', 'kind': 'machine',
                  'health': 'GitHub runners' if any(_room_num(r) is not None for r in rs) else 'laptop: the free seats',
                  'state': 'GREEN' if work else 'AMBER' if rs else 'RED',
                  'words': '%d room%s at work%s, %d of %d seats working: the endless RSI loop + team mode for any leader; go1-3 free '
                           'and stealth models and the other free keys' % (len(rs), '' if len(rs) == 1 else 's',
                                                                          ' (%d ended)' % (len(seats) - len(rs)) if len(seats) > len(rs) else '',
                                                                          work, sum(seats[r]['seats'] for r in rs))})
    for r in rs:
        s = seats[r]
        st = 'GREEN' if s.get('working') else 'AMBER' if s.get('state') == 'running' else 'RED'
        nodes.append({'id': 'r' + r if r.isdigit() else r, 'parent': 'free fleet', 'kind': 'runner', 'health': s.get('state') or 'unknown', 'state': st,
                      'words': '%s of %s seats working' % (s.get('working', 0), s.get('seats', 0)),
                      'working': s.get('working', 0), 'seats': s.get('seats', 0)})
    # LIVE-TRUE (wf-loops-hardcoded-retired and tree-orchestrator-hard-green / tree-box-hunts-hard-green, 11-19): both machines
    # were a GREEN literal; the orchestrator has been stopped since 11-14 (ORCH_STOP) and the box runs no hunt controller, so
    # each is read from its own record (orch_node, hunt_nodes)
    machines = [
        orch_node(now),
        *hunt_nodes(now, D, box or {}),
    ]
    return {'nodes': nodes + machines}


def orch_node(now):
    """the orchestrator from its own files, never a fixed GREEN (11-19: the page read GREEN 'every 10 min' five days after
    ORCH_STOP stopped it): GREY while ORCH_STOP exists, else the age of its state file (one write a cycle, every 10 min):
    GREEN within 20 min, AMBER within 1 h, RED after; GREY when it never wrote one"""
    n = {'id': 'orchestrator', 'parent': 'engine', 'kind': 'machine',
         'words': 'fleet_orchestrator.py: autopilot, research_harvest, autoship, project_land, card refill'}
    try:
        stop_t = os.path.getmtime(ORCH_STOP or os.path.join(ENG, 'ORCH_STOP'))
        return dict(n, state='GREY', health='stopped %s (ORCH_STOP)' % iso(stop_t),
                    words='fleet_orchestrator.py stopped since %s (ORCH_STOP); its steps run as laptop jobs' % iso(stop_t))
    except OSError:
        pass
    try:
        last = os.path.getmtime(ORCH_STATE or os.path.join(ENG, 'orchestrator_state.json'))
    except OSError:
        return dict(n, state='GREY', health='never ran (no orchestrator_state.json)')
    c = colour(last, now, 1200, 3600)
    return dict(n, state=c, health='cycle %d min ago' % ((now - last) // 60) if c == 'GREEN' else 'last cycle %s' % iso(last))


def hunt_nodes(now, D, box):
    """where the hunts run, each from its own read, never a fixed GREEN 'vultr' (11-19: GREEN 'coin_hunt controllers send
    rounds to GitHub study runners' with hunts_running [] and the GitHub runners retired since 11-14): the box's hunt
    controllers (the box read's ctls, else the feed's hunts_running) and the laptop's GPU coin loop (the feed's gpu_loop)"""
    ctls = [c for c in box.get('ctls') or [] if isinstance(c, dict)]
    tags = sorted({str(c.get('tag')) for c in ctls if c.get('tag')}) or sorted(str(t) for t in D.get('hunts_running') or [])
    if tags:
        quiet = min(int(c.get('quiet') or 0) for c in ctls) if ctls else 0
        bs, bh = colour(now - quiet, now, 3 * 3600, 6 * 3600), '%d running' % len(tags)
        bw = 'coin_hunt.py on the box: %s' % ', '.join(tags)
    elif box.get('error'):
        bs, bh, bw = 'GREY', 'not read', 'the box read failed: %s' % box['error']
    else:
        bs, bh, bw = 'GREY', 'none running', 'no coin_hunt controller on the box'
    # the GPU loop by the age of its state file (gpu_loop.at; the feed's limit for that file is 60 min), AMBER at most when
    # the page's own mark says it is not alive (a stamped copy carries alive/why; the feed's build-time data does not)
    gl = D.get('gpu_loop') or {}
    gat = epoch(gl.get('at'))
    gs = colour(gat, now, 3600, 3 * 3600)
    gh = 'state written %s' % gl['at'] if gat else 'not read'
    if gs == 'GREEN' and gl.get('alive') is False:
        gs, gh = 'AMBER', 'not alive: %s' % (gl.get('why') or '?')
    if gl.get('error'):
        gh += ' (read failed: %s)' % str(gl['error'])[:80]
    gw = ('tools/gpu_coin_loop.py on the laptop GPU: %s turns, last %s, warm %s' % (gl.get('turns'), gl.get('last_kind'), gl.get('warm_tag'))
          if gat else 'tools/gpu_coin_loop.py on the laptop GPU: no gpu_loop read')
    return [{'id': 'box hunts', 'parent': 'engine', 'kind': 'machine', 'state': bs, 'health': bh, 'words': bw},
            {'id': 'GPU hunts', 'parent': 'engine', 'kind': 'machine', 'state': gs, 'health': gh, 'words': gw}]


def _short_model(m):
    m = str(m or '').split('/')[-1]
    return m.replace('-free', ' free').replace('deepseek-', 'ds ').replace('nemotron-', 'nemo ')[:22]


def _model_counts(xs):
    """'model (provider) ×n, ...' over seats, every model listed (most seats first)"""
    c = {}
    for a in xs:
        if not isinstance(a, dict):                        # a hole in the feed is skipped, never a crash
            continue
        k = _short_model(a.get('model')) + (' (%s)' % a['provider'] if a.get('provider') else '')
        c[k] = c.get(k, 0) + 1
    return ', '.join('%s ×%d' % kv for kv in sorted(c.items(), key=lambda kv: (-kv[1], kv[0])))


def _utc(s):
    try:
        return calendar.timegm(time.strptime(str(s)[:19], '%Y-%m-%dT%H:%M:%S'))
    except (ValueError, TypeError):
        return 0


GPU_SCRIPTS = ('gpu_coin_loop.py', 'gpu_eval_server.py', 'app_hunter.py', 'gpu_score_arm.py')   # the GPU loop's processes
HUNT_SCRIPTS = GPU_SCRIPTS + ('screen_runner.py', 'layer_screen.py', 'coin_hunt.py')               # a hunt or screen card each


def runners(now, D, box):
    """EVERY RUNNER, LIVE (the admin 11-11: "you show only 6 runners while you use 50 or more some for ai and some
    optimizer/hunters.. and non are live or shown"): each GitHub job of our pools (compute.json jobs, built every 5 min),
    each AI-fleet room with its seats, each grid machine with what it optimizes, and the hunt controllers on the box
    that send the hunt rounds. One item per runner, coloured by whether it works now."""
    comp = D.get('compute') or {}
    W = D.get('world') or {}        # LIVE-TRUE-MACHINES (11-19): the machines' own reading, every feed round
    lap = next((m for m in W.get('machines') or [] if isinstance(m, dict) and m.get('id') == 'laptop'), {})
    lj = lap.get('jobs') if isinstance(lap.get('jobs'), dict) else None     # LAPTOP-JOBS: compute processes by script
    jobs = [j for j in comp.get('jobs') or [] if isinstance(j, dict)]
    running = [j for j in jobs if j.get('state') == 'running']
    room_job = {}
    for j in running:
        m = re.match(r'agentfleet room \[(\d+)\]', j.get('workflow') or '')
        if m:
            room_job[m.group(1)] = j
    ai, ended = [], []
    for f in sorted(D.get('fleet') or [], key=lambda f: int(f.get('runner')) if str(f.get('runner')).isdigit() else 99):
        runner_raw = str(f.get('runner')) if f.get('runner') is not None else ''
        rn = room_id(f)
        rid = 'r' + rn if rn.isdigit() else rn
        lookup_key = runner_raw if runner_raw.isdigit() else rn
        if lookup_key not in room_job and f.get('state') != 'running':
            # 11-13: a room whose GitHub job ended is not a runner at work; its card said "up 36 h" from the time it ended
            ended.append({'id': rid, 'at': f.get('at')})
            continue
        ag = [a for a in f.get('agents') or [] if isinstance(a, dict)]
        work = sum(1 for a in ag if a.get('state') == 'working')
        # ROOM-CALLS (11-19): nothing fed calls_min since the GitHub rooms stopped 11-14, so the card always said "0 calls/min".
        # The calls are agent_calls' (site's writer: the clock hour before and the one in progress), by the seat's store id or
        # its star name; an agent_calls that was not read says so, never 0
        acr = D.get('agent_calls') if isinstance(D.get('agent_calls'), dict) else {}
        acs = {x.get('agent'): x for x in acr.get('agents') or [] if isinstance(x, dict)}
        hit = [acs.get(a.get('id')) or acs.get(a.get('agent')) or acs.get(a.get('name')) or {} for a in ag]
        calls = ('%d calls last hour, %d this hour so far' % (sum(int(h.get('last_hour') or 0) for h in hit),
                                                             sum(int(h.get('this_hour') or 0) for h in hit))
                 if isinstance(acr.get('agents'), list) else 'calls not read')
        # ROOM-MODELS (11-19): the line kept the top 2 of 5 models over all 10 seats, 9 of them a seat paused since 11-17. Now the
        # models answering now (working, or an answer in the last 15 min: a seat's state reads 'unknown' when the agents read
        # times out) and, apart, the paused seats' last models with the day of their newest answer; every model, with its provider
        on = [a for a in ag if a.get('state') == 'working' or _utc(a.get('last_call')) >= now - 900]
        rest = [a for a in ag if not any(a is b for b in on)]
        last = max([str(a.get('last_call') or '') for a in rest] or [''])
        mlines = ['now: ' + _model_counts(on) if on else 'nobody answering now'] + (
            ['paused%s: %s' % (', newest answer %s' % last[5:10] if last else '', _model_counts(rest))] if rest else [])
        j = room_job.get(lookup_key) or {}
        st = 'GREEN' if work else 'AMBER' if f.get('state') == 'running' else 'RED'
        # ROOM-SINCE (11-19): only a GitHub room has a runner number and an uptime; the laptop room (runner None) read "rNone up
        # 13m", the age of its newest answer, while its seat server had run since 04:53Z. It is named for its machine, has no
        # "up", and says when it last answered as a clock time (the page prints lines as they are, so an age would go stale).
        gh_room = _room_num(rn) is not None
        ai.append({'id': rid, 'state': st, 'title': '%s room · free fleet' % (f.get('room') or '?'),
                   'big': '%d/%d' % (work, len(ag)), 'unit': 'seats working',
                   'lines': [calls] + mlines
                   + (['newest answer %sZ' % str(f['at'])[11:16]] if not gh_room and f.get('at') else []),
                   'seats': [str(a.get('state') or '?') for a in ag], 'since': j.get('started') or (f.get('at') if gh_room else None)})
    loop = [{'id': 'fleet loop', 'state': 'GREEN', 'title': j.get('repo'), 'big': '1', 'unit': 'pass / 10 min',
             'lines': [str(j.get('title') or j.get('workflow'))[:70]], 'since': j.get('started')}
            for j in running if j.get('workflow') == 'fleet_loop']
    lock = (box or {}).get('lock') or {}
    holder = ', '.join('%s (%s jobs)' % kv for kv in (lock.get('holders') or {}).items()) or 'nobody'
    hunt = [{'id': str(j.get('job') or '?'), 'state': 'GREEN', 'title': 'study round · %s' % (j.get('repo') or '').replace('b4l-', ''),
             'big': '', 'unit': '', 'lines': ['run %s' % j.get('run')], 'since': j.get('started')}
            for j in running if j.get('workflow') == 'study_run']
    # GPU-LOOP (11-19): the tile counted the retired grid's 16 nodes (15 GitHub runners + the old gpu-laptop node, world.retired
    # 'grid') under "GPU loop optimizers". The GPU loop is online while its own state says alive OR its processes run now: one
    # gpu_coin_loop --once pass outlives the hall's 60-min cadence, so alive alone read false in the middle of a working pass.
    gl = D.get('gpu_loop') or {}
    gpu_by = [k for k in GPU_SCRIPTS if (lj or {}).get(k)]
    gpu_on = 1 if gl.get('alive') or gpu_by or lap.get('gpu_holder') in ('hunt', 'warm') else 0
    # LAPTOP-HUNTS (11-19): the hunts and screens run on the laptop since 11-14 (the box runs the bot only): one card per script
    hunt = [{'id': k.replace('.py', ''), 'state': 'GREEN', 'title': 'on the laptop', 'big': str(n), 'unit': 'process' + ('es' if n > 1 else ''),
             'lines': ['%s turns, last %s, warm %s; state written %sZ' % (gl.get('turns'), gl.get('last_kind'), gl.get('warm_tag'),
                                                                          str(gl.get('at') or '')[11:16])] if k == 'gpu_coin_loop.py' and gl else [],
             'since': None} for k, n in sorted((lj or {}).items()) if k in HUNT_SCRIPTS and n] + hunt
    ctl = []
    for c in (box or {}).get('ctls') or []:
        tag = c.get('tag')
        q = c.get('quiet')
        q = q if isinstance(q, (int, float)) and not isinstance(q, bool) and q == q else None   # NaN/garbage is no reading
        role = ('holds the round lock (%s jobs)' % lock['holders'][tag]) if tag in (lock.get('holders') or {}) else \
               ('waits for the lock (%s jobs)' % lock['waiting'][tag]) if tag in (lock.get('waiting') or {}) else 'between rounds'
        live = 'GREEN' if q is not None and 0 <= q < 3 * 3600 else 'AMBER' if q is not None and 3 * 3600 <= q < 6 * 3600 else 'RED'
        # 11-11 site: green pulses "working"; a live controller that only waits for the lock is amber, not green
        ctl.append({'id': tag, 'state': 'AMBER' if live == 'GREEN' and tag in (lock.get('waiting') or {}) else live,
                    'title': role, 'big': '', 'unit': '',                   'lines': [('last wrote %d min ago' % (q // 60) if q >= 0 else 'clock skew: its last write is in the future')
                             if q is not None else 'never wrote'],
                    'since': None})
    other = [{'id': '%s %s' % (j.get('repo'), j.get('job')), 'state': 'GREEN', 'title': j.get('workflow'), 'big': '', 'unit': '',
              'lines': [j.get('pool')], 'since': j.get('started')}
             for j in running if not re.match(r'agentfleet room|fleet_loop|study_run|Donate compute', j.get('workflow') or '')]
    queued = sum(1 for j in jobs if j.get('state') == 'queued')
    # 11-13 (the admin: "every runner we use"): each offload study the box sent to GitHub, from its own process on the box
    off_items = [{'id': o.get('script', '?').replace('.py', ''), 'state': 'GREEN', 'title': 'pid %s on the box' % o.get('pid'),
                  'big': str(o.get('shards') or '?'), 'unit': 'shards on GitHub',
                  'lines': [('%d files under test' % o['files']) if isinstance(o.get('files'), (int, float)) and not isinstance(o.get('files'), bool)
                            else '? files under test'],
                  'since': iso(now - o['up_s']) if o.get('up_s') is not None else None}
                 for o in (box or {}).get('offload') or []]
    box_off = len(off_items)
    # MACHINES (11-19): the section "every machine working right now" drew no laptop, phone or box; each is a card from its
    # own reading (world.machines). A phone seat with a row is working; the box seat keeps its own state.
    mach = []
    for m in [m for m in W.get('machines') or [] if isinstance(m, dict)]:
        seats = [str(s.get('state') or ('working' if s.get('row_id') or s.get('row') else 'waiting'))
                 for s in m.get('seats') or [] if isinstance(s, dict)]
        if m.get('id') == 'laptop':
            st = 'GREEN' if m.get('cpu_pct') is not None else 'AMBER'
            lines = ['cpu %s %%, ram free %s of %s GB' % (m.get('cpu_pct'), m.get('ram_free_gb'), m.get('ram_total_gb')),
                     'GPU %s %% (%s)' % (m.get('gpu_pct_now', m.get('gpu_pct')), m.get('gpu_holder') or 'idle')]
        elif m.get('id') == 'box':
            st, lines = ('GREEN' if m.get('up') else 'RED'), []
        else:
            st = 'GREEN' if m.get('state') == 'working' else 'AMBER'
            lines = [', '.join(x for x in ('battery %s %%' % m['battery_pct'] if m.get('battery_pct') is not None else '',
                                           '%s °C' % m['temp_c'] if m.get('temp_c') is not None else '',
                                           'link %s' % m['link'] if m.get('link') else '') if x)]
        if m.get('error'):
            st, lines = 'RED', [str(m['error'])[:120]]
        mach.append({'id': str(m.get('id')), 'state': st, 'big': '%d/%d' % (seats.count('working'), len(seats)) if seats else '',
                     'title': str((m.get('label') if m.get('label') not in (None, m.get('id')) else m.get('what'))
                                  or ('the laptop' if m.get('id') == 'laptop' else m.get('id'))),
                     'unit': 'seats working' if seats else '', 'lines': lines, 'seats': seats, 'since': None})
    # LAPTOP-OFFLOAD (11-19): the offload studies run on the laptop (fleet_offload.py local-worker; the GPU card serves some
    # shards): one card per run a process serves now, with its shards done; two workers on one run, or workers on a run whose
    # shards are all done, is amber (run 96794885725 on 11-19: 6 workers, 12/12 done)
    lap_off = []
    for o in [o for o in lap.get('offload') or [] if isinstance(o, dict)]:
        pr, done, of = o.get('procs') or {}, int(o.get('done') or 0), int(o.get('of') or 0)
        w = int(pr.get('fleet_offload.py local-worker') or 0)
        lap_off.append({'id': 'run %s' % o.get('rid'), 'state': 'AMBER' if w > 1 or (of and done >= of) else 'GREEN',
                        'title': o.get('script') or '?', 'big': '%d/%d' % (done, of), 'unit': 'shards done',
                        'lines': [', '.join('%d %s' % (n, k.replace('.py', '')) for k, n in sorted(pr.items()))
                                  + ('; more than one worker on this run' if w > 1 else '')
                                  + ('; every shard is done and its processes still run' if of and done >= of else '')],
                        'since': None})
    off_items = lap_off + off_items
    groups = [
        {'id': 'machines', 'name': 'Machines', 'words': 'every machine of the fleet from its own reading (world.machines): the laptop, '
         'each phone and the fund box; a dot is a seat (green = on a row now)', 'items': mach},
        {'id': 'ai', 'name': 'AI fleet runners', 'words': 'the free seats on the laptop, one card per room; each seat is one free AI agent on a model key (green dot = working now)', 'items': ai,
         'ended': ended},
        {'id': 'loop', 'name': 'Fleet loop', 'words': 'the GitHub job that runs the AI fleet: hands out cards, swaps spent keys', 'items': loop},
        {'id': 'hunt', 'name': 'Hunts and screens (the laptop)', 'words': 'GPU hunts, screens and their eval servers running on the laptop now, one card per script'
         + ('; the box round lock is held by %s' % holder if lock.get('holders') else ''), 'items': hunt},
        {'id': 'ctl', 'name': 'Hunt controllers (the box)', 'words': 'programs on the server that run each coin hunt and send its rounds', 'items': ctl},
        {'id': 'offload', 'name': 'Offload studies (the laptop)', 'words': 'studies split into shards and run on the laptop (fleet_offload.py local-worker; the GPU card serves some shards): one card per run, its shards done of all', 'items': off_items},
    ]
    groups = [g for g in groups if g['items'] or g['id'] not in ('ctl', 'loop')]    # the box hunts and the GitHub loop left 11-14
    if other:
        groups.append({'id': 'other', 'name': 'Other jobs', 'words': 'mint runners and anything else running', 'items': other})
    gh = len(running)
    # 11-13: an account whose GitHub read failed (the API limit spent) is named with its reason, never counted as 0 running
    names = {'ours': 'our GitHub account', 'partner': "the partner's GitHub account", 'mint': 'the mint account'}
    unread = []
    for p, e in sorted((comp.get('errors') or {}).items(), key=lambda kv: kv[0] != 'ours'):
        if not isinstance(e, dict):
            continue
        same = [u for u in unread if (u.get('why'), u.get('reset')) == (e.get('why'), e.get('reset'))]
        if same:        # the mint repos sit on our account: one limit, one line
            same[0]['name'] += ' and ' + names.get(p, p)
            same[0]['pool'] += ',' + p
        else:
            unread.append(dict(e, pool=p, name=names.get(p, p)))
    if comp.get('github_off'):      # GH-OFF-NO-POLL (11-19): suspended since 11-14 is one line, never 3 "Not read ... 403" banners
        unread = []
    # AI-SEATS (11-19): the tile counted only the 10 free laptop seats (D.fleet) while forge, engine, the helpers and the phones'
    # 10 seats worked. It counts every AI agent (world.agents, not retired; a phone's own runner row left out) plus each phone
    # seat (working when it holds a row), so a phone counts once; with no world it stays the free laptop seats, named so.
    fs = sum(len(f.get('agents') or []) for f in D.get('fleet') or [])
    fw = sum(1 for f in D.get('fleet') or [] for a in f.get('agents') or [] if a.get('state') == 'working')
    wa = [a for a in W.get('agents') or [] if isinstance(a, dict) and not a.get('retired') and 'phone' not in (a.get('harness'), a.get('machine'))]
    ps = [s for m in W.get('machines') or [] if isinstance(m, dict) and str(m.get('id') or '').startswith('phone')
          for s in m.get('seats') or [] if isinstance(s, dict)]
    if wa or ps:
        seats, seats_w, seats_what = len(wa) + len(ps), (sum(1 for a in wa if a.get('state') == 'working')
                                                        + sum(1 for s in ps if s.get('row_id') or s.get('row'))), 'AI agents and phone seats working'
    else:
        seats, seats_w, seats_what = fs, fw, 'free laptop seats working'
    # ALIVE-COMPUTE (11-19): the tile's time is the reading the machines come from, named for what it is
    return {'at': W.get('at') or comp.get('at'),
            'at_what': 'the machines read (each feed round)' if W.get('at') else 'GitHub runs and grid read (every 5 min)',
            'github_off': comp.get('github_off'), 'github_running': gh,
            'laptop_jobs': sum(int(v or 0) for v in lj.values()) if lj is not None else None, 'laptop_by_script': lj, 'github_queued': queued,
            'gpu_online': gpu_on, 'gpu_by': gpu_by,
            'gpu_why': '' if gpu_on else (gl.get('why') or 'no GPU loop process on the laptop and its state is not alive'),
            'unread': unread, 'box_controllers': len(ctl), 'box_offload': box_off,
            'laptop_hunts': len(hunt), 'laptop_offload': len(lap_off), 'rooms_ended': len(ended),
            'seats': seats, 'seats_working': seats_w, 'seats_what': seats_what, 'fleet_seats': fs, 'fleet_seats_working': fw,
            'groups': groups}


def change(hours, back=3):
    """(alive now minus alive `back` hours ago, hours spanned) from by_hour, newest last; (None, 0) with fewer than 2
    usable points (a NaN/missing alive reading is no point, never a NaN result)"""
    pts = [(i, p['alive']) for i, p in enumerate(hours) if isinstance(p, dict) and isinstance(p.get('alive'), (int, float))
           and not isinstance(p.get('alive'), bool) and p['alive'] == p['alive'] and abs(p['alive']) != float('inf')] if isinstance(hours, list) else []
    if len(pts) < 2:
        return None, 0
    try:
        back = int(back)
    except (TypeError, ValueError, OverflowError):          # NaN / non-finite / garbage clamps to 0
        back = 0
    back = max(0, back)                                     # a negative or fractional window clamps, never indexes off the list
    oi = max(0, len(pts) - 1 - back)
    return pts[-1][1] - pts[oi][1], pts[-1][0] - pts[oi][0]


def headline(D):
    fg = D.get('fleet_goal') or {}
    mp = fg.get('money_path') or {}
    en = fg.get('engine_now') or {}
    hours = en.get('by_hour')
    hours = hours if isinstance(hours, list) else []        # a NaN or other non-list reading is no readings, never NaN
    left = mp.get('left')
    left = left if isinstance(left, list) else []           # a NaN or other non-list reading is no list, never NaN
    ch, ch_h = change(hours)
    return {'money_done': mp.get('done'), 'money_files': mp.get('files'), 'engine_score': en.get('score'),
            'engine_alive': en.get('alive'), 'engine_change': ch, 'engine_change_h': ch_h,
            'whole_repo': (fg.get('wide') or {}).get('score_with_landed'), 'left': left,
            'why': mp.get('why')}      # MONEY-WALL (11-12): why the money files left stay left, fleet_goal_feed.money_path


def flows(D):
    """ONE HEADLINE PER WORKFLOW (the admin 11-13, through engine: each workflow's gain per hour on top of LIVE): the RSI
    loop's settings shipped (the RSI meter, D.rsi), the money-code tests landed (gain_hours, git's Land commits), and team
    mode. Each: what it gained in its window, the window in hours, the last hour, a colour, and where the number comes
    from with the time it was read (engine 72080: every number names its source and age)."""
    rsi = D.get('rsi') or {}
    imp, hunt = rsi.get('implant') or {}, rsi.get('hunt') or {}
    rh = rsi.get('hours') or 24
    out = [{'id': 'rsi', 'name': 'RSI loop', 'n': imp.get('ships'), 'hours': rh, 'last_h': None, 'unit': 'settings shipped to the bot',
            'line': '%s hunts finished, %s of %s fresh reads confirmed' % (hunt.get('finished', 0), (rsi.get('gate') or {}).get('fresh_confirmed', 0),
                                                                           (rsi.get('gate') or {}).get('fresh_reads', 0)),
            'state': 'GREY' if not rsi else 'AMBER' if rsi.get('stalls') else 'GREEN', 'src': 'the RSI meter', 'at': rsi.get('at')}]
    gh = D.get('gain_hours') or {}
    landed = [x for x in gh.get('landed') or []
              if isinstance(x, (int, float)) and not isinstance(x, bool) and x == x and abs(x) != float('inf') and x >= 0]
    hl = headline(D)
    # wf-money-card-label (11-19: 137 test files landed in 24 h, 0 under the money paths): the count is every test file
    # landed, so the card is named for that; the money meter (G2) is retired since 11-16 and is never 'no reading yet'
    fg = D.get('fleet_goal') or {}
    if hl['money_files']:
        mline = '%s of %s money files fully tested, %s faults left' % (hl['money_done'], hl['money_files'], hl['engine_alive'])
    elif fg:
        mline = 'the money meter is retired (G2, 11-16)'
        if fg.get('n') is not None and fg.get('of') is not None:
            mline += '; the goal is the engine gates: %s of %s met' % (fg['n'], fg['of'])
    else:
        mline = 'the money meter has no reading yet'
    out.append({'id': 'money', 'name': 'Tests landed', 'n': sum(landed) if landed else None, 'hours': len(landed),
                'last_h': landed[-1] if landed else None, 'unit': 'test files landed, all code', 'line': mline,
                'state': 'GREY' if not landed else 'GREEN' if landed[-1] else 'AMBER' if sum(landed) else 'RED',
                'src': "git's Land commits", 'at': gh.get('at')})
    tm = D.get('team_mode') or {}
    out.append({'id': 'team', 'name': 'Team mode', 'n': tm.get('done'), 'hours': tm.get('hours'), 'last_h': tm.get('last_h'),
                'unit': 'leader tasks done by the free fleet' + (' (at least: the board list was cut)' if tm.get('capped') else ''),
                'line': tm.get('line') or "no task in the last 24 h: the leaders' small tasks (fetch, search, checks) to the free fleet",
                'state': tm.get('state') or 'GREY', 'src': 'the board', 'at': tm.get('at')})
    return out


def build(D, now=None, box=None, agents=None):
    now = now or time.time()
    box = cached(BOX_CACHE, BOX_EVERY_S, box_read, now) if box is None else box
    agents = cached(AG_CACHE, AG_EVERY_S, agents_read, now) if agents is None else agents
    bd = board_rows() or {}                     # one read of the board for both loops ({} = unread)
    return {'at': iso(now), 'headline': headline(D), 'flows': flows(D), 'loops': [indicator_loop(now, box or {}, D, bd), fault_loop(now, D, bd)],
            'tree': tree(now, D, agents if agents is not None else [], box or {}), 'runners': runners(now, D, box or {})}


def selftest():
    ok = [0, 0]

    def t(c, what):
        ok[0] += 1
        ok[1] += bool(c)
        print('%s %s' % ('ok  ' if c else 'FAIL', what))
    now = 1794370000.0
    t(colour(now - 60, now, 3600, 7200) == 'GREEN' and colour(now - 5000, now, 3600, 7200) == 'AMBER'
      and colour(now - 9000, now, 3600, 7200) == 'RED' and colour(None, now, 1, 2) == 'GREY', 'a stage is coloured by the age of its newest move')
    out = ('{"pid": 1, "tag": "DOGE6mT_C", "home": "/home/u/engine_loop/ap_DOGE6mT_TOP_1", "quiet": 223000}\n'
           'LOCK {"holders": {"DOGE6mT_C@ap": {"jobs": 25}}, "waiting": {"ENA1mT_C@ap2": {"jobs": 60}}}\nARMS {"xrp": 6}\nNEWEST x')
    b = parse_box(out)
    t(b['lock']['holders'] == {'DOGE6mT_C': 25} and b['arms'] == {'xrp': 6} and len(b['ctls']) == 1, 'one box read gives controllers, lock, arms')
    lp = indicator_loop(now, b)
    t(lp['state'] == 'RED' and lp['stages'][2]['state'] == 'RED', '11-08: six alive hunts, none wrote for 62 h -> the indicator loop is RED')
    b2 = dict(b, ctls=[dict(b['ctls'][0], quiet=300)])
    t(indicator_loop(now, b2)['stages'][2]['state'] == 'GREEN', 'a hunt that wrote 5 min ago is GREEN')
    D = {'fleet_goal': {'money_path': {'done': 17, 'files': 24}, 'engine_now': {'score': 89.7, 'alive': 813,
                        'by_hour': [{'at': 'a', 'alive': 938}, {'at': 'b', 'alive': 813}]}, 'wide': {'score_with_landed': 99.4}},
         'cards_now': {'open_total': 19, 'working': 14, 'seats': 109}, 'fleet': [{'runner': '3', 'state': 'running',
                       'agents': [{'state': 'waiting'}] * 10}]}
    h = headline(D)
    t(change([{'alive': 784}, {'alive': 938}, {'alive': 835}, {'alive': 821}, {'alive': 813}]) == (-125, 3),
      'the change is over the last 3 hourly points, not the oldest (784 came before the fresh-batch spike)')
    t(h['money_done'] == 17 and h['engine_change'] == -125 and h['whole_repo'] == 99.4, 'the headline is the money meter, the whole repo second')
    D['fleet_goal']['money_path']['why'] = '7 files left: 5 faults alive; 0 cards open on them'
    t(headline(D)['why'] == '7 files left: 5 faults alive; 0 cards open on them' and h['why'] is None,
      'MONEY-WALL: the headline carries money_path.why as it is, and None when the meter has none')
    fl = fault_loop(now, D, {'rows': [{'lane': 'free', 'title': '[D3] FREE-MUTATE x: 10 mutants of tools/x.py', 'status': 'claimed',
                                       'claimed_at': iso(now - 600)}]})
    t(fl['stages'][1]['n'] == 1 and fl['stages'][1]['state'] == 'GREEN' and fl['stages'][3]['state'] == 'GREEN',
      "LIVE-TRUE: the kill rows to seats are the board's open rows (one taken 10 min ago is GREEN); a falling count is GREEN")
    tr = tree(now, D, [{'name': 'forge', 'health': 'dormant'}, {'name': 'engine', 'health': 'awake'}])
    ids = {x['id']: x for x in tr['nodes']}
    t(ids['r3']['parent'] == 'free fleet' and ids['r3']['state'] == 'AMBER' and ids['forge']['parent'] == 'admin'
      and ids['forge']['kind'] == 'super' and ids['engine']['parent'] == 'admin' and ids['opencode1']['parent'] == 'helpers'
      and ids['free fleet']['parent'] == 'engine' and (ids['r3']['working'], ids['r3']['seats']) == (0, 10)
      and not any(n['kind'] == 'sublead' for n in tr['nodes']),
      'the tree (admin 11-13): leaders + forge the super agent + helpers under admin; runners only under the free fleet')
    t(route_words('oc-free-a2') == 'a Go free model on the go2 key' and route_words('oc-go-a1') == 'DeepSeek 4.1 Flash on the go1 plan'
      and 'opencode' not in route_words('oc-go-a3') and route_words('nvidia-a3') == 'free DeepSeek 4.1 Flash on NVIDIA key 3',
      'a route reads as a key (go1-go3), never as an agent name')
    DR = {'fleet': [{'runner': '0', 'state': 'running', 'room': 'research', 'agents': [{'state': 'working', 'model': 'x/beam-free', 'calls_min': 3},
                                                                                     {'state': 'waiting', 'model': 'x/beam-free'}]}],
          'compute': {'at': 'a', 'nodes': [{'label': 'bull4life-gh2-1', 'online': True, 'working': 'xrp_tight_low_lev_6m_counter', 'status': 's'},
                                           {'label': 'bull4life-gh-4', 'online': False}],
                      'jobs': [{'state': 'running', 'workflow': 'agentfleet room [0]', 'started': '2026-11-11T01:00:00Z'},
                               {'state': 'running', 'workflow': 'fleet_loop', 'repo': 'xxxxxxxxxxxxxxx'},
                               {'state': 'running', 'workflow': 'study_run', 'repo': 'xxxxxxxxxxxxxxxxx', 'job': 'run (0)'},
                               {'state': 'running', 'workflow': 'Donate compute', 'job': 'donate (1)'},
                               {'state': 'running', 'workflow': 'mint daily', 'repo': 'xxxxxxxx', 'job': 'm', 'pool': 'mint'},
                               {'state': 'queued', 'workflow': 'study_run'}]}}
    rr = runners(now, DR, {'ctls': [{'tag': 'DOGE1mW_C', 'quiet': 60}, {'tag': 'ADA1mT_C', 'quiet': 30000}, {'tag': 'ENA1mT_C', 'quiet': 60}],
                           'lock': {'holders': {'DOGE1mW_C': 25}, 'waiting': {'ADA1mT_C': 79, 'ENA1mT_C': 60}}})
    g = {x['id']: x for x in rr['groups']}
    t(rr['github_running'] == 5 and rr['github_queued'] == 1 and rr['gpu_online'] == 0 and 'grid' not in [x['id'] for x in rr['groups']]
      and rr['seats'] == 2 and rr['seats_working'] == 1 and len(g['ai']['items']) == 1 and g['ai']['items'][0]['big'] == '1/2'
      and g['ai']['items'][0]['since'] == '2026-11-11T01:00:00Z' and len(g['hunt']['items']) == 1 and len(g['loop']['items']) == 1
      and len(g['other']['items']) == 1 and g['ctl']['items'][0]['title'].startswith('holds')
      and g['ctl']['items'][1]['state'] == 'RED' and 'DOGE1mW_C (25 jobs)' in g['hunt']['words']
      and g['ctl']['items'][0]['state'] == 'GREEN' and g['ctl']['items'][2]['state'] == 'AMBER',
      '11-11 runners: every running GitHub job sorted by job (AI room, fleet loop, hunt round, grid, other), seats and the lock named')
    # 11-13 (the admin: "it show only 6 working"): ended rooms leave the cards, offload studies show, an unread account says why
    bo = parse_box('OFF 3809674  2327 python3 -X utf8 -B tools/fleet_offload.py study --script studies/g2_mutants.py --shards 4 '
                   '--files studies/g2_mutants.json,b4l_paths.py,layer_fan_reversal.py\nOFF 77 9 python3 fleet_offload.py study --script x.py')
    t(bo['offload'] == [{'pid': '3809674', 'up_s': 2327, 'script': 'g2_mutants.py', 'shards': '4', 'files': 3},
                        {'pid': '77', 'up_s': 9, 'script': 'x.py', 'shards': None, 'files': 0}], 'the box read names each offload study')
    DR['fleet'].append({'runner': '7', 'state': 'done', 'at': '2026-11-12T05:03:06Z', 'agents': [{'state': 'waiting'}]})
    DR['compute']['errors'] = {'ours': {'why': "the account's GitHub API limit is spent (5,000 calls an hour)", 'reset': '2026-11-13T16:35:50Z'},
                               'mint': {'why': "the account's GitHub API limit is spent (5,000 calls an hour)", 'reset': '2026-11-13T16:35:50Z'}}
    r2 = runners(now, DR, dict(bo, ctls=[]))
    g2 = {x['id']: x for x in r2['groups']}
    t([i['id'] for i in g2['ai']['items']] == ['r0'] and g2['ai']['ended'] == [{'id': 'r7', 'at': '2026-11-12T05:03:06Z'}]
      and r2['rooms_ended'] == 1, 'a room whose job ended is listed as ended, not as a runner up 36 h')
    t3 = {x['id']: x for x in tree(now, DR, [])['nodes']}
    t('r0' in t3 and 'r7' not in t3 and t3['free fleet']['words'].startswith('1 room at work (1 ended), 1 of 2 seats working'),
      "the free fleet's chips are its rooms at work; an ended room is only counted")
    t([i['id'] for i in g2['offload']['items']] == ['g2_mutants', 'x'] and g2['offload']['items'][0]['big'] == '4'
      and g2['offload']['items'][0]['since'] == iso(now - 2327) and r2['box_offload'] == 2, 'each offload study is a runner item')
    t(r2['unread'] == [{'why': "the account's GitHub API limit is spent (5,000 calls an hour)", 'reset': '2026-11-13T16:35:50Z',
                        'pool': 'ours,mint', 'name': 'our GitHub account and the mint account'}],
      'an unread account is named with why, never a silent 0; one spent limit is one line')
    fw = {f['id']: f for f in flows(dict(D, rsi={'hours': 24, 'implant': {'ships': 8}, 'hunt': {'finished': 39},
                                                   'gate': {'fresh_reads': 9, 'fresh_confirmed': 9}, 'stalls': []},
                                         gain_hours={'landed': [0] * 22 + [2, 0]}))}
    t(list(fw) == ['rsi', 'money', 'team'] and (fw['rsi']['n'], fw['rsi']['hours'], fw['rsi']['state']) == (8, 24, 'GREEN')
      and (fw['money']['n'], fw['money']['hours'], fw['money']['last_h'], fw['money']['state']) == (2, 24, 0, 'AMBER')
      and fw['money']['line'] == '17 of 24 money files fully tested, 813 faults left' and fw['team']['state'] == 'GREY'
      and fw['team']['n'] is None, 'one headline per workflow: what it gained, in how many hours, the last hour, a colour')
    fs = flows(dict(D, rsi={'at': '2026-11-13T16:47Z', 'implant': {'ships': 1}}, gain_hours={'at': '2026-11-13T16:50:28Z', 'landed': [1]}))
    t([(f['src'], f['at']) for f in fs] == [('the RSI meter', '2026-11-13T16:47Z'), ("git's Land commits", '2026-11-13T16:50:28Z'),
                                            ("the board", None)],
      'each headline names its source and the time it was read (none for a source not read yet)')
    t({f['id']: f for f in flows({})}['money']['line'] == 'the money meter has no reading yet' and flows({})[0]['state'] == 'GREY',
      'with no feed data a headline says so, never "None of None"')
    # FREE-KILL (row t_261116035456b869ee, capella): the 8 survivors of my own mutation row on this tool's READ layer -
    # the cache, the OFF parser and the offload argument reader had no check at all. Each plant below is the mutant's
    # counter-example, and each was proved to go red under that mutant before this landed.
    t(colour(1000, 1000 + 3600, 3600, 21600) == 'GREEN',
      'M1: a stage exactly green_s old is still GREEN (the boundary belongs to the nearer colour)')
    t(colour(0, 100, 3600, 21600) == 'GREY' and colour('', 100, 3600, 21600) == 'GREY',
      'M3: a stage whose last move is 0 or empty never moved -> GREY, never a GREEN of "now - 0" seconds')

    import tempfile
    tmpd = tempfile.mkdtemp(prefix='lw_selftest_')
    try:
        pc = os.path.join(tmpd, 'cache.json')
        with open(pc, 'w', encoding='utf-8') as fh:
            json.dump({'t': 100, 'v': {'a': 1}}, fh)
        t(cached(pc, 600, lambda: {'a': 2}, 200) == {'a': 1},
          'M4: a cache entry younger than `every` is a HIT and is served without calling make()')
        with open(pc, 'w', encoding='utf-8') as fh:
            json.dump({'t': 0, 'v': {'a': 1}}, fh)
        t(cached(pc, 600, lambda: {'a': 2}, 100) == {'a': 2},
          'M10: a cached timestamp of 0 is NO timestamp, so the entry MISSES instead of being served stale')

        def _boom():
            raise ValueError('boom')
        t(cached(os.path.join(tmpd, 'err.json'), 600, _boom, 100).get('error') == 'boom',
          'M5: a read that raises keeps its reason on the page ({"error": ...}), never an empty {}')
    finally:
        for _f in os.listdir(tmpd):
            try:
                os.remove(os.path.join(tmpd, _f))
            except OSError:
                pass
        try:
            os.rmdir(tmpd)
        except OSError:
            pass

    t(parse_box('OFFX 1 2 3\n')['offload'] == [] and parse_box('OFF 5 6 python3 x --files a,b\n')['offload'][0]['files'] == 2,
      'M6: only a line starting "OFF " is an offload row ("OFFX ..." is not one and must not be indexed)')

    def _try(fn, *a):
        """a raise is a RED plant, never a dead selftest that hides every plant after it"""
        try:
            return fn(*a)
        except Exception as e:                              # noqa: BLE001
            return {'error': type(e).__name__}

    r7 = _try(parse_offload, '12345 60 python3 x --files')
    t('error' not in r7 and r7.get('files') == 0,
      'M7: a flag as the LAST word has no value -> files 0, never an IndexError')
    r8 = _try(parse_offload, '12345 abc python3 x')
    t('error' not in r8 and r8.get('up_s') is None,
      'M8: a non-numeric uptime is None (returned, not raised), never a ValueError')

    print('live_workflows selftest %d/%d' % (ok[1], ok[0]))
    return 0 if ok[0] == ok[1] else 1


if __name__ == '__main__':
    if sys.argv[1:2] == ['--selftest']:
        sys.exit(selftest())
    s = open(os.path.expanduser('~/B4L_Lanes_shared/LIVE_LOOP.data.js'), encoding='utf-8').read()
    D = json.loads(s[s.index('{'):s.rindex('}') + 1])
    v = build(D)
    if '--json' in sys.argv[1:]:
        print(json.dumps(v, indent=1))
    else:
        for lp in v['loops']:
            print('%s  %s' % (lp['state'], lp['name']))
            for st in lp['stages']:
                print('   %-6s %-28s %s' % (st['state'], st['name'], st['words'][:120]))
        print('tree: %d nodes' % len(v['tree']['nodes']))
