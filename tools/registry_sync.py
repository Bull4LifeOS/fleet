"""registry_sync.py - ONE-TRUTH-SYNC: the hub's registry follows the agents' own records every 5 min (forge 11-16).

The admin (2026-11-16): "why you dont know that by your self why master need to tell you what live or isnt or what model
each agent is.. if you can auto update this info as we flow and advance". The cause engine measured: every tool kept its
own copy of an agent's state and model, written once by the agent itself, so the hub registry (which the MCP agents_list,
the app and every seat read) said engine_helper runs Haiku while its open app session runs Sonnet 5.5. Engine made one
truth in the live feed (~/B4L_Lanes_shared/LIVE_LOOP.data.js, world.agents reads each seat's OWN records: its open app
session, its OpenCode/Hermes last turn, its dsh session, its newest model pick) and agent_table.json follows it. This
closes the last copy: the hub registry.

    python -X utf8 tools/registry_sync.py [--as site] [--dry] [--feed PATH]
    python -X utf8 tools/registry_sync.py --selftest        # fixtures + a fake hub: no real hub call

What it does, in one line each:
  - reads world.agents with agent_table's own freshness constant (LIVE_FRESH_S: the file is under 15 min old, else
    nothing at all - a stale feed never overwrites the hub), and the hub's own GET /api/v2/registry;
  - for every seat whose model or aliveness disagrees it posts ONE /api/presence with the feed's model and the feed's
    state word;
  - ONE-TRUTH-SYNC-2 (engine 11-16 16:3xZ): the task is a truth too. The registry's current_task carried old words other
    writers left - capella "waker holds a DM 31 min: no helper route answers", orion "thirty-seven rows this session",
    the bot's plan note from before the plan was approved - so the sync writes the board row the seat holds NOW
    (world.agents[].row_title), or "no board row" when it holds none;
  - writes only the difference, one log line per change, and says how many seats it left alone.

Two decisions, both measured against the hub's own code (hub/server.py, 11-16):
  1. the caller must be a TRUSTED PROXY. "TRUSTED PROXIES (site/master) may set ANY agent's presence; every other agent
     sets only its OWN" (:7380) - so the job runs --as site (site's own job runner, which owns the jobs table) and the
     tool refuses any other identity up front instead of half-succeeding per seat.
  2. a presence post is also a heartbeat (upsert_presence moves last_seen, :1792), so a seat the feed calls stopped is
     written with state "offline", never with a live word: _aged_state gives "offline" its own branch (:2491) and the
     aged 65/120 s rule never turns a stopped seat into "active" behind our back.

States: the feed's five words map onto the hub's own vocabulary - working, waiting->online, paused->idle,
stopped->offline, unreachable->offline. An unknown word is left alone (it is a feed change, not a sync bug).
"""
import argparse
import json
import os
import sys
import time

HOME = os.path.expanduser('~')
HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(HOME, 'B4L_CommandCenter'), HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import agent_table            # noqa: E402  live_states / live_models: the feed and its 15 min freshness rule, one place

LIVE_FRESH_S = agent_table.LIVE_FRESH_S
TRUSTED = ('site', 'master')   # hub/server.py :7385 - the only callers that may set a PEER's presence
REGISTRY = '/api/v2/registry'
PRESENCE = '/api/presence'
ALIVE_STATUS = ('active', 'idle')          # hub/server.py _aged_state's alive buckets
ALIVE_S = 150                              # the fleet's alive window in _aged_state: a heartbeat under it is the seat's own
STATE_WORD = {'working': 'working', 'waiting': 'online', 'paused': 'idle',
              'stopped': 'offline', 'unreachable': 'offline'}
TASK_FRESH_S = 900                         # the seat's OWN words stay while its own presence write is under 15 min old
NO_ROW = 'no board row'                    # what a seat that holds no row is doing, in the hub's own words
# WAKER-WORDS (measured 11-16): the OpenCode waker writes its own state into the AGENT's task
# (~/B4L_CommandCenter/opencode_run.ps1:888 posts `cc.py presence --state <st> --task <words>`, :606 and :612 the words),
# so capella and lyra read "waker holds a DM 31/94 min: no helper route answers" as their work. A waker state is never the
# agent's work, and it is written every minute, so its freshness would protect it forever: it is never kept.
WAKER_WORDS = ('waker holds a dm', 'waker delivers a dm held')


def _clip(s, n=48):
    s = ' '.join(str(s or '').split())
    return s if len(s) <= n else s[:n - 1] + '...'


def base_model(m):
    """the model word without the hub's own trailing qualifiers ("claude-haiku-5-5, effort high" -> "claude-haiku-5-5")"""
    return str(m or '').split(',')[0].strip()


def read_feed(path=None, now=None):
    """({agent: state}, {agent: model}, {agent: row_title}, {agent: row_read_failed}) from the live feed's
    world.agents: ONE read of the file, and nothing at all while the file is older than LIVE_FRESH_S (agent_table's
    own constant, so the laptop keeps one freshness rule).

    Parsed here instead of through agent_table.live_states / live_models because each of those repeats the age test
    inside itself, which would leave this tool's own guard untested (a mutant that widens it here stays green there)."""
    path, now = path or agent_table.LIVE_DATA, now or time.time()
    try:
        if not 0 <= now - os.path.getmtime(path) <= LIVE_FRESH_S:      # a stale feed never overwrites a live registry
            return {}, {}, {}, set()
        t = open(path, encoding='utf-8').read()
        d = json.loads(t[t.index('{'):t.rstrip().rstrip(';').rindex('}') + 1])
    except (OSError, ValueError):
        return {}, {}, {}, set()
    states, models, rows, row_failed = {}, {}, {}, set()
    for a in (d.get('world') or {}).get('agents') or []:
        name = a.get('name')
        if not name:
            continue
        if a.get('state'):
            states[name] = a['state']
        if a.get('model'):
            models[name] = a['model']
        if a.get('row_title'):
            rows[name] = str(a['row_title'])
        if a.get('row_since_why'):                      # board read failed for this seat: row_title '' is not truth
            row_failed.add(name)
    return states, models, rows, row_failed


DESKTOP_FRESH_S = 15 * 60          # agent_ctl's own window (DESKTOP-SEATS-TRUE): an older reading is not news


def desktop_states(states, now=None, seat=None):
    """the feed's states, with the desktop's word for a seat it runs (DESKTOP-PRESENCE, 11-28: the laptop's feed cannot
    see the five desktop seats - all five read offline on the hub while desktop_health read them running). A seat the
    feed calls stopped or unreachable, which a desktop_health reading under DESKTOP_FRESH_S names running, reads the
    feed's own alive word (waiting -> online); every other seat keeps the feed's word. Pure: `seat` is injected."""
    now = time.time() if now is None else now
    off = [n for n, st in (states or {}).items() if STATE_WORD.get(str(st or '').lower()) == 'offline']
    if not off:
        return states
    fresh = DESKTOP_FRESH_S
    if seat is None:
        try:
            import agent_ctl                     # the desktop's own reader, imported only when the feed says offline
            seat, fresh = agent_ctl.desktop_seat, agent_ctl.DESKTOP_FRESH_S
        except Exception:                        # noqa: BLE001 - a missing reader never changes the feed's word
            return states
    out = dict(states)
    for n in off:
        try:
            got = seat(n, now)
        except Exception:                        # noqa: BLE001 - the sync never fails on a desktop reading
            continue
        if not got:
            continue
        try:
            at, word = float(got[0]), str(got[1] or '').lower()
        except (TypeError, ValueError, IndexError):
            continue
        if word == 'running' and 0 <= now - at <= fresh:
            out[n] = 'waiting'                   # the feed's alive word: the hub writes it as online
    return out


def task_words(a, rows, name, row_failed=None):
    """the words the hub should hold for this seat's work: its OWN while they are fresh, else the board row it holds now.

    - the seat's own word is kept while its own presence write is under 15 min old (engine: "an agent that just wrote its
      own task keeps it"), and while it is not a waker word and not a value this sync itself writes (NO_ROW): sync-written
      words are never protected by their own freshness;
    - an unknown task age is treated as stale (the hub gives None when its since-record has no timestamp, so keeping it
      would leave a seat uncorrected forever);
    - if the feed's board read failed for this seat, keep the previous words (a read failure is not "no board row");
    - otherwise the board row the feed says it holds now, or "no board row" when it holds words that are no longer true."""
    have = str(a.get('task') or '').strip()
    waker = any(have.lower().startswith(w) for w in WAKER_WORDS)
    try:
        age = float(a.get('task_age_s'))
    except (TypeError, ValueError):
        age = None
    if row_failed and name in row_failed:
        return have
    sync_written = (have == NO_ROW)
    if have and not waker and not sync_written and age is not None and age < TASK_FRESH_S:
        return have
    title = str((rows or {}).get(name) or '').strip()
    if title:
        return title
    # a seat with no words at all is not wrong: an empty task claims nothing, and writing "no board row" over it would be
    # a change with no truth in it (and one post per silent seat on every fresh hub). Only stale words are replaced.
    return NO_ROW if have else ''


# BOT-OWN-BEAT (LIVE-AGES step 3, row t_261119144312ed2ff8; the admin 11-19 06:1xZ "it show bot agent working and i am not sure
# she is"): every post moves the posted agent's heartbeat (upsert_presence moves last_seen), and the 13:56Z log showed 'SYNC bot:
# task ... -> no board row' - this sync kept the bot's beat fresh, so the page could not tell a live bot from a dead one. The bot's
# presence is its own process's alone: this pass never posts for it.
OWN_BEAT = ('bot',)


# BEAT-CADENCE (engine 12-06, row t_261206073345e0cea8; site 98859): the desktop seats this sync keeps alive were posted once a
# pass (every_s of this job: 300) and aged out of 'active' at 120 s, so they read offline 60 % of the time. A beat that says
# beat_s ages out at 2.5 x it on the hub, and each pass beats them again; the cadence is the job's own setting (the runner's
# status file), never a number written here. Only the seats THIS sync beats declare it: a seat posted once for a changed
# word is not on a beat, and a long age-out on it would hide its death.
JOBS_STATUS = os.path.join(HOME, 'B4L_CommandCenter', 'site_jobs_status.json')
JOB = 'registry_sync'


def job_every_s(job=None, path=None):
    """how often the runner runs this job, in seconds (the 'every_s' of its entry in site_jobs_status.json), else None -
    an unreadable file or an entry with no whole positive number declares no cadence, and the seat ages as before"""
    try:
        with open(path or JOBS_STATUS, encoding='utf-8') as f:
            every = ((json.load(f).get('jobs') or {}).get(job or os.environ.get('B4L_JOB') or JOB) or {}).get('every_s')
    except (OSError, ValueError, AttributeError):
        return None
    return every if isinstance(every, int) and not isinstance(every, bool) and every > 0 else None


def plan(agents, states, models, rows=None, row_failed=None, beaters=None, beat_s=None):
    """[(name, body, why)] - one post per seat whose registry row disagrees with the feed, in registry order (never an agent
    in OWN_BEAT: its presence is its own process's beat). `beaters` (BEAT-CADENCE): the seats this sync keeps alive from the
    desktop's own reading; with a known `beat_s` each is posted EVERY pass, carrying beat_s."""
    out = []
    beaters = (beaters or ()) if beat_s else ()
    rows = rows or {}
    row_failed = row_failed or set()
    for a in agents or []:
        name = a.get('id')
        if not name or name not in states or name in OWN_BEAT:
            continue
        word = STATE_WORD.get(str(states[name] or '').lower())
        if not word:
            continue                      # a feed word we do not know: leave the seat as the hub has it
        status = str(a.get('status') or '')
        if status in ALIVE_STATUS and word == 'offline':
            # measured on the live hub (16:25Z): groq and groq2 read active with a 7 s heartbeat while their daemon is
            # deaf - a seat that stamps its own presence every few seconds is nearer the truth than a feed that cannot
            # see it, and writing "offline" every 300 s would be a tug-of-war, not a sync. Its heartbeat ages out by
            # itself the moment the daemon stops, and then this pass writes the seat offline.
            try:
                fresh = float(a.get('heartbeat_age_s')) < ALIVE_S
            except (TypeError, ValueError):
                fresh = False
            if fresh:
                continue
        have, want = str(a.get('model') or ''), str(models.get(name) or '')
        body, why = {'agent': name, 'state': word}, []
        have_task, want_task = str(a.get('task') or '').strip(), task_words(a, rows, name, row_failed)
        if want_task:
            body['current_task'] = want_task    # the hub writes current_task wholesale: a post always carries the truth
        if want_task != have_task:
            why.append('task %r -> %r' % (_clip(have_task), _clip(want_task)))
        if want and base_model(want) != base_model(have):
            body['model'] = want
            why.append('model %s -> %s' % (have or '-', want))
        if (word == 'offline') != (status not in ALIVE_STATUS):
            why.append('state %s -> %s' % (status or '-', word))
        if name in beaters and word != 'offline':
            body['beat_s'] = beat_s
            if not why:
                why.append('beat (every %d s)' % beat_s)
        if why:
            out.append((name, body, '; '.join(why)))
    return out


def sync(agents, states, models, post, dry=False, log=print, rows=None, row_failed=None, beaters=None, beat_s=None):
    """post the differences through `post(path, body)`; returns (changed, refused) counts."""
    changes = plan(agents, states, models, rows, row_failed, beaters, beat_s)
    changed = refused = 0
    for name, body, why in changes:
        if dry:
            log('WOULD SYNC %s: %s' % (name, why))
            continue
        try:
            got = post(PRESENCE, body)
        except Exception as e:                          # a refused seat must not stop the others
            refused += 1
            log('REFUSED %s: %s' % (name, str(e)[:160]))
            continue
        if isinstance(got, dict) and got.get('error'):
            refused += 1
            log('REFUSED %s: %s' % (name, str(got.get('error'))[:160]))
            continue
        changed += 1
        log('SYNC %s: %s' % (name, why))
    return changed, refused


def poster(proxy):
    """the hub's own door: cc.Hub(proxy).call(path, body) - the same call cc.py presence makes. Any other identity is
    refused here, before a single seat is written (hub/server.py :7385 trusts only site and master with a peer)."""
    if proxy not in TRUSTED:
        sys.exit('registry_sync: --as %r cannot set another seat: the hub takes only %s (hub/server.py, /api/presence)'
                 % (proxy, ' or '.join(TRUSTED)))
    import cc
    hub = cc.Hub(proxy)

    def post(path, body):
        # REGISTRY-RETRY (engine 11-27, forge 86067): 27 of 730 runs failed, each on one dropped hub connection
        # (ConnectionResetError on the weak Wi-Fi) while the runner's probe passed a moment later, so it read as this job's
        # own fault. A presence write sets a state - sending it twice is the same as once - so one retry after 1.5 s.
        return hub.call(path, body, tries=2)
    return post


def run(proxy='site', feed=None, now=None, dry=False, log=print, hub_factory=None):
    """one whole pass: feed -> registry -> the differences written back. 0 ok; 1 the hub answered no registry, or every
    write was refused."""
    now = now or time.time()
    states, models, rows, row_failed = read_feed(feed, now)
    if not states:
        log('registry_sync: the live feed names no agent (or the file is older than %d min): nothing synced'
            % (LIVE_FRESH_S // 60))
        return 0
    before = states
    states = desktop_states(states, now)
    beaters = {n for n, st in states.items() if st != before.get(n)}      # the seats the desktop's own reading keeps alive
    beat_s = job_every_s() if beaters else None
    if row_failed:
        names = ','.join(sorted(row_failed))
        log('registry_sync: board row read failed for %d seat(s), keeping their words: %s'
            % (len(row_failed), names))
    hub = (hub_factory or poster)(proxy)
    got = hub(REGISTRY, None)
    agents = (got or {}).get('agents') if isinstance(got, dict) else None
    if agents is None:
        log('registry_sync: the hub answered no registry: nothing synced')
        return 1
    changed, refused = sync(agents, states, models, post=hub, dry=dry, log=log, rows=rows, row_failed=row_failed,
                            beaters=beaters, beat_s=beat_s)
    left = len(agents) - changed - refused
    log('registry_sync: %d changed, %d refused, %d already agreed (feed at %s)'
        % (changed, refused, max(left, 0), time.strftime('%H:%M:%SZ', time.gmtime(now))))
    return 1 if refused and not changed else 0


# ----------------------------------------------------------------------------------------------------------------
# selftest: fixtures shaped like the real registry rows and the real feed, and a fake hub that records every post
# ----------------------------------------------------------------------------------------------------------------
def _row(name, model, status, task='', age=None, task_age=None):
    return {'id': name, 'model': model, 'status': status, 'task': task, 'heartbeat_age_s': age,
            'task_age_s': task_age}


def selftest(feed_path=None):
    ok, fails = 0, []

    def t(label, cond):
        nonlocal ok
        if cond:
            ok += 1
        else:
            fails.append(label)

    calls = []

    def fake_post(path, body):
        calls.append((path, dict(body)))
        return {'ok': True}

    # 1) the row's own case: the registry says haiku, the feed says sonnet -> exactly one write, and the task survives
    agents = [_row('engine_helper', 'claude-haiku-5-5, effort high', 'active', 'idle: no claim held', task_age=30),
              _row('engine_helper2', 'claude-haiku-5-5', 'active', '')]
    states = {'engine_helper': 'waiting', 'engine_helper2': 'waiting'}
    models = {'engine_helper': 'claude-sonnet-5-5', 'engine_helper2': 'claude-haiku-5-5'}
    ch, rf = sync(agents, states, models, fake_post, log=lambda *_: None)
    t('SYNC-ONE: the differing seat is written once', ch == 1 and rf == 0 and len(calls) == 1)
    t('SYNC-ONE: the post is /api/presence for engine_helper, model sonnet, state online, task kept',
      calls and calls[0] == (PRESENCE, {'agent': 'engine_helper', 'state': 'online', 'model': 'claude-sonnet-5-5',
                                        'current_task': 'idle: no claim held'}))
    t('SYNC-ONE: the equal seat is left alone (no call for engine_helper2)',
      all(c[1].get('agent') != 'engine_helper2' for c in calls))

    # 2) equal values -> no write at all, even though the hub adds "effort high" to its own copy
    calls[:] = []
    ch, rf = sync([_row('a', 'claude-sonnet-5-5, effort high', 'active')], {'a': 'working'},
                  {'a': 'claude-sonnet-5-5'}, fake_post, log=lambda *_: None)
    t('AGREE: equal model and an alive seat post nothing', ch == 0 and rf == 0 and calls == [])

    # 3) a feed older than 15 min -> no write (the real freshness rule, on a real file with an old mtime)
    import tempfile
    d = tempfile.mkdtemp(prefix='rs_')
    p = os.path.join(d, 'LIVE_LOOP.data.js')
    doc = {'world': {'at': '2020-01-01T00:00:00Z', 'agents': [{'name': 'a', 'state': 'working', 'model': 'm2'}]}}
    open(p, 'w', encoding='utf-8').write('window.LIVE_LOOP = ' + json.dumps(doc) + ';')
    now = time.time()
    old = now - 20 * 60
    os.utime(p, (old, old))
    st, md, rw, rfails = read_feed(p, now)
    t('STALE-FEED: a 20 min old feed reads as nothing', st == {} and md == {} and rw == {} and rfails == set())
    calls[:] = []
    log = []
    rc = run(proxy='site', feed=p, now=now, log=log.append,
             hub_factory=lambda _proxy: (lambda path, body: calls.append((path, body))))
    t('STALE-FEED: the pass writes nothing and says why', rc == 0 and calls == []
      and 'older than 15 min' in ' '.join(log))

    # 4) a fresh feed: a seat the hub calls offline but the feed calls working -> one state write
    os.utime(p, (now, now))
    doc['world']['agents'] = [{'name': 'a', 'state': 'working', 'model': 'm2'}]
    open(p, 'w', encoding='utf-8').write('window.LIVE_LOOP = ' + json.dumps(doc) + ';')
    os.utime(p, (now, now))
    calls[:] = []
    seen = []

    def hub_factory(proxy):
        def call(path, body=None):
            seen.append((proxy, path))
            if path == REGISTRY:
                return {'agents': [_row('a', 'm2', 'offline')]}
            calls.append((path, dict(body or {})))
            return {'ok': True}
        return call
    rc = run(proxy='site', feed=p, now=now, log=lambda *_: None, hub_factory=hub_factory)
    t('STATE-ALIVE: a seat the hub calls offline and the feed calls working is written once, as working',
      rc == 0 and calls == [(PRESENCE, {'agent': 'a', 'state': 'working'})])
    t('STATE-ALIVE: the proxy reads the registry first and then posts', seen[:2] == [('site', REGISTRY), ('site', PRESENCE)])

    # 5) a stopped seat whose model moved: the write carries state offline, so the heartbeat cannot make it "active"
    calls[:] = []
    ch, rf = sync([_row('b', 'old-model', 'offline')], {'b': 'stopped'}, {'b': 'm2'}, fake_post, log=lambda *_: None)
    t('STATE-STOPPED: a stopped seat with a moved model is written offline, never with a live word',
      ch == 1 and calls and calls[0][1]['state'] == 'offline' and calls[0][1]['model'] == 'm2')
    calls[:] = []
    ch, rf = sync([_row('b', 'm2', 'offline')], {'b': 'stopped'}, {'b': 'm2'}, fake_post, log=lambda *_: None)
    t('STATE-STOPPED: a stopped seat the hub already calls offline is left alone', ch == 0 and calls == [])

    # 5b) the tug-of-war the live hub showed at 16:25Z: groq/groq2 read active with a 7 s heartbeat while their daemon is
    # deaf. A seat that stamps its own presence is left alone; the same seat with a 200 s heartbeat is written offline.
    calls[:] = []
    ch, rf = sync([_row('groq', 'openai/gpt-oss-120b', 'idle', 'Groq - idle', age=7.3)],
                  {'groq': 'stopped'}, {}, fake_post, log=lambda *_: None)
    t('FRESH-HEARTBEAT: a seat that stamps its own presence while the feed calls it stopped is left alone',
      ch == 0 and rf == 0 and calls == [])
    calls[:] = []
    ch, rf = sync([_row('groq', 'openai/gpt-oss-120b', 'idle', 'Groq - idle', age=200.0, task_age=30)],
                  {'groq': 'stopped'}, {}, fake_post, log=lambda *_: None)
    t('FRESH-HEARTBEAT: the same seat with a 200 s heartbeat is written offline',
      ch == 1 and rf == 0 and calls and calls[0][1] == {'agent': 'groq', 'state': 'offline',
                                                        'current_task': 'Groq - idle'})

    # 6) an unknown feed word, a retired/absent name and an empty model are all left alone
    calls[:] = []
    ch, rf = sync([_row('c', 'm', 'offline'), _row('d', 'm', 'active')],
                  {'c': 'thinking', 'd': 'working'}, {'c': 'm2'}, fake_post, log=lambda *_: None)
    t('SKIPS: an unknown feed word posts nothing and a name the feed lacks is never touched', ch == 0 and rf == 0 and calls == [])

    # 7) the identity guard: any caller but site/master is refused before a single seat is written
    try:
        poster('forge')
        t('PROXY: a non-proxy identity is refused', False)
    except SystemExit as e:
        t('PROXY: a non-proxy identity is refused (exit %s)' % e.code, True)

    # 8) a refused post is counted and does not stop the next seat
    calls[:] = []

    def harsh(path, body):
        if body.get('agent') == 'x':
            return {'error': 'bad agent'}
        calls.append((path, body))
        return {'ok': True}
    ch, rf = sync([_row('x', 'm1', 'active'), _row('y', 'm1', 'active')],
                  {'x': 'working', 'y': 'working'}, {'x': 'm2', 'y': 'm2'}, harsh, log=lambda *_: None)
    t('REFUSE: a refused seat is counted and the next one is still written', rf == 1 and ch == 1 and len(calls) == 1)

    # 9) --dry posts nothing but says every change it would make
    calls[:] = []
    said = []
    ch, rf = sync([_row('z', 'm1', 'active')], {'z': 'working'}, {'z': 'm2'}, fake_post, dry=True, log=said.append)
    t('DRY: no post, one WOULD SYNC line', calls == [] and ch == 0 and len(said) == 1 and said[0].startswith('WOULD SYNC z:'))

    # 9b) ONE-TRUTH-SYNC-2 (engine 11-16 16:3xZ): the task the hub holds is a truth too - the board row the seat holds
    # now, never the words another writer left. The three plants engine named, plus the waker phrase that must never be
    # protected by its own freshness, and the case where the task alone is the whole difference.
    held = {'capella': 'FREE-REVIEW layer-tkeo-energy-share: an independent review of 5150b6d8'}
    calls[:] = []
    ch, rf = sync([_row('capella', 'm', 'idle', 'waker holds a DM 31 min: no helper route answers',
                        age=7.0, task_age=11 * 3600)],
                  {'capella': 'waiting'}, {'capella': 'm'}, fake_post, log=lambda *_: None, rows=held)
    t('TASK-STALE: a stale word and a held row is written as the row title',
      ch == 1 and rf == 0 and calls == [(PRESENCE, {'agent': 'capella', 'state': 'online',
                                                    'current_task': held['capella']})])
    calls[:] = []
    ch, rf = sync([_row('forge', 'm', 'idle', 'FREE-REVIEW plant-livefan-local-main', age=7.0, task_age=42)],
                  {'forge': 'waiting'}, {'forge': 'm'}, fake_post, log=lambda *_: None,
                  rows={'forge': 'some other row'})
    t('TASK-FRESH: a seat that wrote its own task 42 s ago keeps it (and nothing else differs: no post)',
      ch == 0 and rf == 0 and calls == [])
    calls[:] = []
    ch, rf = sync([_row('orion', 'm', 'idle', 'thirty-seven rows this session', age=7.0, task_age=5 * 3600)],
                  {'orion': 'waiting'}, {'orion': 'm'}, fake_post, log=lambda *_: None, rows={})
    t('TASK-NOROW: a stale word and no held row is written as "no board row"',
      ch == 1 and rf == 0 and calls and calls[0][1]['current_task'] == NO_ROW)
    calls[:] = []
    ch, rf = sync([_row('lyra', 'm', 'idle', 'waker delivers a DM held 4 min, on x', age=7.0, task_age=5)],
                  {'lyra': 'waiting'}, {'lyra': 'm'}, fake_post, log=lambda *_: None,
                  rows={'lyra': 'FREE-REVIEW rsi-meter-laptop-the: an independent review of e7a37fec'})
    t('TASK-WAKER: a waker phrase is never kept, even at 5 s old: the held row replaces it',
      ch == 1 and calls and calls[0][1]['current_task'].startswith('FREE-REVIEW rsi-meter'))
    calls[:] = []
    ch, rf = sync([_row('vega', 'm', 'idle', 'waker holds a DM 94 min: no helper route answers', age=7.0, task_age=5)],
                  {'vega': 'waiting'}, {'vega': 'm'}, fake_post, log=lambda *_: None, rows={})
    t('TASK-WAKER: a waker phrase and no row is written as "no board row"',
      ch == 1 and calls and calls[0][1].get('current_task') == NO_ROW)
    calls[:] = []
    ch, rf = sync([_row('orion', 'm', 'idle', 'the plan waits for approval', age=7.0, task_age=9 * 3600)],
                  {'orion': 'working'}, {'orion': 'm'}, fake_post, log=lambda *_: None,
                  rows={'orion': 'BOT-UPGRADE phase 1 done: 85 running, first hour clean'})
    t('TASK-ONLY: the task alone is a reason to post, and the line says what moved',
      ch == 1 and calls and 'task' in plan([_row('orion', 'm', 'idle', 'the plan waits for approval',
                                                 task_age=9 * 3600)], {'orion': 'working'}, {'orion': 'm'},
                                           rows={'orion': 'BOT-UPGRADE phase 1 done'})[0][2])
    calls[:] = []
    ch, rf = sync([_row('bot', 'm', 'idle', 'the plan waits for approval', age=7.0, task_age=9 * 3600)],
                  {'bot': 'waiting'}, {'bot': 'other'}, fake_post, log=lambda *_: None,
                  rows={'bot': 'BOT-UPGRADE phase 1 done: 85 running, first hour clean'})
    t('BOT-OWN-BEAT: the bot is never posted, whatever differs (a post would move its heartbeat)',
      ch == 0 and not calls and plan([_row('bot', 'm', 'idle', 'x')], {'bot': 'waiting'}, {'bot': 'other'}) == [])

    # 13) FREE-MUTATE (row t_2611161827489b4101, antares 11-16): 10 mutants of this file, one exact change each; 7 of them
    # stayed GREEN through the selftest and the pytest file as it was, so each plant below is the line that kills one. The
    # mutant is named in the label with the change and the damage it caused.
    # M1: base_model without .strip() sees the hub's own ' claude-sonnet-5-5' as a different model and posts a no-op every pass
    calls[:] = []
    ch, rf = sync([_row('a', 'claude-sonnet-5-5 ', 'active')], {'a': 'working'}, {'a': 'claude-sonnet-5-5'},
                  fake_post, log=lambda *_: None)
    t('BASE-MODEL-SPACE: a trailing space in the hub word is not a change (M1)',
      ch == 0 and rf == 0 and calls == [] and base_model('  claude-x , effort high') == 'claude-x')
    # M2: TASK_FRESH_S at 90 s overwrites an agent's own words 2 to 15 minutes old ('an agent that just wrote its own task
    # keeps it', engine 11-16)
    calls[:] = []
    ch, rf = sync([_row('forge', 'm', 'idle', 'FREE-REVIEW its own words', task_age=600)],
                  {'forge': 'waiting'}, {'forge': 'm'}, fake_post, log=lambda *_: None, rows={'forge': 'another row'})
    t('TASK-FRESH-600: words ten minutes old are still the seat\'s own (M2)', ch == 0 and rf == 0 and calls == [])
    # M3: the alive-seat skip without its 'word == offline' guard also swallowed a MODEL change on a stamping seat
    calls[:] = []
    ch, rf = sync([_row('groq', 'openai/gpt-oss-120b', 'active', 'Groq - idle', age=7.3)],
                  {'groq': 'waiting'}, {'groq': 'other/model'}, fake_post, log=lambda *_: None)
    t('ALIVE-MODEL: a fresh heartbeat skips only the offline write, never the model (M3)',
      ch == 1 and calls and calls[0][1].get('model') == 'other/model')
    # M4: '<' -> '<=' at the window's edge: a heartbeat of exactly ALIVE_S would read as the seat's own and a deaf seat
    # would stay active in the hub
    calls[:] = []
    ch, rf = sync([_row('groq', 'm', 'idle', 'Groq - idle', age=float(ALIVE_S))], {'groq': 'stopped'}, {},
                  fake_post, log=lambda *_: None)
    t('HEARTBEAT-EDGE: a heartbeat of exactly ALIVE_S is not the seat\'s own (M4)',
      ch == 1 and calls and calls[0][1]['state'] == 'offline')
    # M5/M6/M7: the summary count, the exit code and a feed with states but no models, on the temp feed of visit 3 and a
    # hub that refuses one seat. The damage each mutant did: 'already agreed' counted the refused seat (M5); any refusal
    # exited 1 even when the pass wrote seats (M6); the guard tested `models`, so a model-less feed read as 'no agent' (M7).
    def feed_write(agents):
        open(p, 'w', encoding='utf-8').write('window.LIVE_LOOP = ' + json.dumps({'world': {'agents': agents}}) + ';')
        os.utime(p, (now, now))

    def mixed_hub(_proxy):
        def call(path, body=None):
            if path == REGISTRY:
                return {'agents': [_row('a', 'm1', 'active'), _row('b', 'm1', 'active')]}
            return {'error': 'bad agent'} if body.get('agent') == 'a' else {'ok': True}
        return call
    feed_write([{'name': 'a', 'state': 'working', 'model': 'm2'}, {'name': 'b', 'state': 'working', 'model': 'm2'}])
    said = []
    rc = run(proxy='site', feed=p, now=now, log=said.append, hub_factory=mixed_hub)
    t('SUMMARY-COUNT: a refused seat is not counted as already agreed (M5)', '1 changed, 1 refused, 0 already agreed' in said[-1])
    t('EXIT-CHANGED: a pass that wrote a seat exits 0 even with one refusal (M6)', rc == 0)
    rc = run(proxy='site', feed=p, now=now, log=lambda *_: None, hub_factory=lambda _p: (
        lambda path, body=None: {'agents': [_row('a', 'm1', 'active'), _row('b', 'm1', 'active')]}
        if path == REGISTRY else {'error': 'bad agent'}))
    t('EXIT-NOTHING: a pass where every post was refused exits 1 (M6)', rc == 1)
    feed_write([{'name': 'a', 'state': 'working'}])
    nomod = []
    rc = run(proxy='site', feed=p, now=now, log=lambda *_: None,
             hub_factory=lambda _p: (lambda path, body=None: {'agents': [_row('a', 'm1', 'offline')]}
                                     if path == REGISTRY else (nomod.append((path, dict(body))) or {'ok': True})))
    t('FEED-NO-MODEL: a feed with states and no model words still syncs the state (M7)',
      rc == 0 and nomod == [(PRESENCE, {'agent': 'a', 'state': 'working'})])
    # M8: _clip's 48 char budget cut to 8 leaves the log line unreadable
    _cw = _clip('row ' * 40)
    t('CLIP-48: the log line keeps 47 chars of a long word and marks the cut with ... (M8)',
      _cw.endswith('...') and len(_cw) == 50 and _cw[:47] == ('row ' * 40)[:47])

    # 10) the real feed on this laptop, when it is fresh: the plan is a list and every body names a seat and a state
    agents = [_row('engine_helper', 'claude-haiku-5-5', 'offline')]
    st, md, rw, rfails = read_feed(feed_path)
    if st:
        t('REAL-FEED: the live file parses and a plan over one real row is a list of (name, body, why)',
          all(isinstance(x, tuple) and len(x) == 3 and x[1].get('agent') for x in plan(agents, st, md, rw, rfails)))

    # 14) REGISTRY-SYNC-JUDGES (row t_261116203907d0c572, lyra): close capella's H1+M1+M2 on cd102386.
    # H1: unknown task_age_s is stale (not kept forever), so a stale word with no date is corrected by the feed's row.
    calls[:] = []
    ch, rf = sync([_row('engine_standin', 'm', 'idle', 'Tower Wars (Unreal): idle until ... (11-14)',
                        age=7.0, task_age=None)],
                  {'engine_standin': 'waiting'}, {'engine_standin': 'm'}, fake_post, log=lambda *_: None,
                  rows={'engine_standin': 'Tower Wars (Unreal): phase 2 world pass'})
    t('TASK-AGE-NONE: an unknown task age is stale, so the held row replaces the un-dated word (H1)',
      ch == 1 and rf == 0 and calls and calls[0][1]['current_task'] == 'Tower Wars (Unreal): phase 2 world pass')
    # M1: NO_ROW is written by this sync, so its freshness must not block the feed's row for 15 min after a claim.
    calls[:] = []
    ch, rf = sync([_row('capella', 'm', 'idle', NO_ROW, age=7.0, task_age=120)],
                  {'capella': 'waiting'}, {'capella': 'm'}, fake_post, log=lambda *_: None,
                  rows={'capella': 'FREE-REVIEW one-truth-sync-2: an independent review of cd102386'})
    t('TASK-SYNCWORD: a fresh NO_ROW the sync wrote does not hide the feed row (M1)',
      ch == 1 and rf == 0 and calls and 'FREE-REVIEW one-truth-sync-2' in calls[0][1]['current_task'])
    # M2: a board read that failed is not "no board row" - keep the previous words and log the read failure.
    calls[:] = []
    ch, rf = sync([_row('atlas', 'm', 'idle', 'old but real words', age=7.0, task_age=3600)],
                  {'atlas': 'waiting'}, {'atlas': 'm'}, fake_post, log=lambda *_: None,
                  rows={}, row_failed={'atlas'})
    t('TASK-READFAIL: a failed board read keeps the previous words (M2)', ch == 0 and rf == 0 and calls == [])
    # run() logs the read failure
    doc_fail = {'world': {'agents': [{'name': 'a', 'state': 'working', 'model': 'm2', 'row_since_why': 'board err'}]}}
    open(p, 'w', encoding='utf-8').write('window.LIVE_LOOP = ' + json.dumps(doc_fail) + ';')
    os.utime(p, (now, now))
    calls[:] = []
    log = []
    rc = run(proxy='site', feed=p, now=now, log=log.append,
             hub_factory=lambda _proxy: (lambda path, body: {'agents': [_row('a', 'm2', 'active', 'old', task_age=3600)]}
                                         if path == REGISTRY else (calls.append((path, body)) or {'ok': True})))
    t('TASK-READFAIL: run logs the board read failure (M2)', rc == 0 and calls == []
      and any('board row read failed' in x for x in log))

    # DESKTOP-PRESENCE (11-28, t_26112808094937e579): the laptop's feed cannot see the five desktop seats; a reading
    # under 15 min that names a stopped seat running must keep it online, never write it offline (the hub showed
    # orion..antares offline at 08:09Z while desktop_health read them running).
    dnow = time.time()
    seen = {}

    def fake_seat(n, at=None):
        return seen.get(n)

    seen['orion'] = (dnow - 60, 'running', None)
    seen['lyra'] = (dnow - 16 * 60, 'running', None)          # older than the 15 min window
    seen['vega'] = (dnow - 60, 'stopped', None)               # the desktop itself says stopped
    ov = desktop_states({'orion': 'stopped', 'lyra': 'stopped', 'vega': 'unreachable', 'capella': 'working'},
                        now=dnow, seat=fake_seat)
    t('DESKTOP-PRESENCE: a fresh running reading makes a stopped seat online; an old reading, a stopped reading and an alive seat keep the feed word',
      ov == {'orion': 'waiting', 'lyra': 'stopped', 'vega': 'unreachable', 'capella': 'working'})
    calls[:] = []
    sync([_row('orion', 'm', 'offline', age=400)], desktop_states({'orion': 'stopped'}, now=dnow, seat=fake_seat),
         {'orion': 'm'}, fake_post, log=lambda *_: None)
    t('DESKTOP-PRESENCE: the registry write for that seat says online, not offline',
      calls and calls[0][1].get('state') == 'online')
    print('REGISTRY_SYNC SELFTEST: %d of %d' % (ok, ok + len(fails)))
    for f in fails:
        print('FAIL %s' % f)
    return 0 if not fails else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description='the hub registry follows the agents own records (world.agents) every run')
    ap.add_argument('--as', dest='proxy', default='site', help='the trusted proxy that writes (site or master)')
    ap.add_argument('--feed', default=None, help='the live feed file (default ~/B4L_Lanes_shared/LIVE_LOOP.data.js)')
    ap.add_argument('--dry', action='store_true', help='print every change and write none')
    ap.add_argument('--selftest', action='store_true', help='fixtures + a fake hub: no real hub call')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest(a.feed)
    return run(proxy=a.proxy, feed=a.feed, dry=a.dry)


if __name__ == '__main__':
    sys.exit(main())
