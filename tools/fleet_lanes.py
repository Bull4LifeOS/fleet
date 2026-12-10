"""fleet_lanes.py - FLEET LANES v1 (admin 2026-10-06): the registry of every fleet's 4 lanes + the master lane, its
publish to the Command Center, and its checks. Source of truth: compute/fleet_kit/lanes/LANES.json.

    python tools/fleet_lanes.py --selftest     # the validator refuses known-bad registries, passes the real one
    python tools/fleet_lanes.py --check        # validate the real registry only
    python tools/fleet_lanes.py --publish      # registry artifact + default prompts (only where none exists yet:
                                               # admin's edits in the Goals tab are never overwritten) + lane goals
    python tools/fleet_lanes.py --verify       # read everything back from the hub and compare
    python tools/fleet_lanes.py --status       # one line per lane: orchestrator, workers, presence, tasks
    python tools/fleet_lanes.py --publish-kit  # the runner kit (runner/lane.mjs, lane_run.sh, worker.md) -> engine/current/kit/lanes-kit.md

Design (measured on the hub 10-06): goal fields are fixed and a free agent writes only its own goal, so a lane's task
list is the ORCHESTRATOR's own goal g_<orchestrator> (milestones "T<nnn> @<worker> <text>"); every worker writes only
g_<worker>. The entry prompt is the artifact <orchestrator>/current/reference/lane-prompt.md; master edits it from the
board (master may write any agent's artifacts). Names must pass the hub's FREE_AGENT_RE. Nothing here prints a token.
"""
import calendar, copy, gzip, json, os, re, sys, time, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LD = os.path.join(ROOT, 'compute', 'fleet_kit', 'lanes')
REG = os.path.join(LD, 'LANES.json')
REG_REL = 'engine/current/reference/fleet-lanes.json'
BASE = 'https://bull4life.com/cc'
# the hub's own pattern for free-fleet names (server.py FREE_AGENT_RE, read 10-06): a slot name must match it or the
# hub refuses every call the slot makes
FREE_RE = re.compile(r'^(xxxxx_spacebunny[0-9]{2}|xxxxx|free[0-9]+|site_spacebunny[0-9]+|engine_spacebunny[0-9]+|'
                     r'(site|engine)_(cpu|gpu)[0-9]+|(site|engine)_[a-z]+[0-9]{2,3})$')
OWNERS = {'engine', 'site', 'bot', 'engine_standin'}
KINDS = {'owner', 'fleet', 'to_fill', 'parked', 'external'}   # external = run by its owner on its own rails (bot 10-06)
_ENV = {}


def own_token(who):
    """an agent with its OWN hub token keeps it in ~/.b4l_<name>.token, one line, never printed; '' when it has none (site
    10-17, the admin's yes: after the grace the shared token no longer speaks for engine, site or bot). The same rule as
    cc.py own_token; CC_TOKEN_DIR moves the folder (the selftest)."""
    if not re.fullmatch(r'[A-Za-z0-9_-]{1,64}', who or ''):
        return ''
    p = os.path.join(os.environ.get('CC_TOKEN_DIR') or os.path.expanduser('~'), '.b4l_%s.token' % who)
    try:
        return open(p, encoding='utf-8').read().strip() if os.path.isfile(p) else ''
    except OSError:
        return ''


def api(path, data=None, who='engine', raw=False, timeout=30, sha=None):
    """one hub call. sha= names the body the caller already holds (HUB-ART-NOCHANGE): the hub answers 304 with no body
    when that is the file's own sha, and this returns {'not_changed': True, 'sha': sha} instead of raising - a 304 is an
    answer, not an error."""
    if sha:
        path = path + ('&' if '?' in path else '?') + 'sha=' + str(sha)
    tok = own_token(who)                                      # its own key first; the shared token only for a name without one
    if not tok:
        if not _ENV:
            # AUDIT-FIX(t_2612071051054dafe0) 13/16: the cc.env fallback hard-coded
            # ~/Desktop/bull4life_command_center/cc.env, which does not exist on this box (the Command
            # Center is ~/B4L_CommandCenter), and a missing file leaked a raw FileNotFoundError. Try the
            # real Command Center first, then the legacy path; no file anywhere is a clear config error.
            for p in (os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter', 'cc.env'),
                      os.path.join(os.path.expanduser('~'), 'Desktop', 'bull4life_command_center', 'cc.env')):
                if os.path.isfile(p):
                    _ENV.update(l.strip().split('=', 1) for l in open(p, encoding='utf-8') if '=' in l and not l.startswith('#'))
                    break
        tok = _ENV.get('CC_AGENT_TOKEN', '')
        if not tok:
            raise RuntimeError('fleet_lanes api: no hub token configured (no own token for %r and no '
                               'CC_AGENT_TOKEN in ~/B4L_CommandCenter/cc.env)' % who)
    hdr = {'Authorization': 'Bearer ' + tok, 'X-CC-Agent': who, 'Content-Type': 'application/json',
           'Accept-Encoding': 'gzip'}
    # HUB-TAG (engine 12-03, site 94442): this client sent no X-CC-Tool, so the hub's callers table showed only an
    # untagged 'engine' key (18.5 MB in 15-17Z; one goal_id=g_engine page 270 KB in 6.8 s) and no tool to fix. It now
    # names the running script the way cc.Hub.headers does (a file name, never a path), and asks for gzip.
    tool = re.sub(r'[^A-Za-z0-9_.-]', '', os.path.basename(sys.argv[0] if sys.argv and sys.argv[0] else ''))[:40]
    if tool:
        hdr['X-CC-Tool'] = tool
    req = urllib.request.Request(BASE + path, data=json.dumps(data).encode() if data is not None else None,
                                 method='POST' if data is not None else 'GET', headers=hdr)
    try:
        resp = urllib.request.urlopen(req, timeout=timeout)
        code = getattr(resp, 'status', None)
        if code is None and hasattr(resp, 'getcode'):
            code = resp.getcode()
        if sha and code == 304:                               # AUDIT-FIX(t_2612071051054dafe0) 2: a 304 on the success path is an answer too
            return {'not_changed': True, 'sha': sha}
        body = resp.read()
        hdrs = getattr(resp, 'headers', None)                 # a stub response may carry no headers: read it plain
        enc = hdrs.get('Content-Encoding') if hasattr(hdrs, 'get') else None
        if str(enc or '').lower() == 'gzip' or body[:2] == b'\x1f\x8b':
            body = gzip.decompress(body)
    except urllib.error.HTTPError as e:
        if e.code == 304 and sha:
            return {'not_changed': True, 'sha': sha}
        raise
    return body if raw else (json.loads(body) if body.strip() else {})   # AUDIT-FIX(t_2612071051054dafe0) 15: an empty 200 body is {}, not a JSONDecodeError


def load(path=REG):
    return json.load(open(path, encoding='utf-8'))


def slots(reg, managed=True):
    """every agent slot: (fleet, lane, role, entry) incl. the master orchestrator; owner lanes yield their owner.
    managed=True: only the slots FLEET LANES runs (master + kind 'fleet'); an external lane's workers belong to its owner
    (bot_gh01 ...): never published, started or name-checked here"""
    m = reg['master']
    if m.get('orchestrator'):
        yield 'master', m, 'orchestrator', m['orchestrator']
    for f in reg['fleets']:
        for ln in f['lanes']:
            if managed and ln.get('kind') not in ('fleet', 'owner'):
                continue
            if ln.get('orchestrator'):
                yield f['id'], ln, 'orchestrator', ln['orchestrator']
            for w in ln.get('workers') or []:
                yield f['id'], ln, 'worker', w


def problems(reg):
    """every reason this registry must not be published; [] = good"""
    out, seen = [], {}
    models = set(reg.get('models') or {})
    if not {'engine', 'site', 'bot', 'xxxxx'} <= set(f.get('id') for f in reg.get('fleets') or []):
        out.append('fleets must include engine, site, bot, xxxxx')
    for f in reg.get('fleets') or []:
        ls = f.get('lanes') or []
        if len(ls) != 4:
            out.append('%s: %d lanes, admin asked for 4' % (f.get('id'), len(ls)))
        if [l.get('n') for l in ls] != [1, 2, 3, 4]:
            out.append('%s: lanes must be numbered 1-4 in order' % f.get('id'))
        if ls and ls[0].get('kind') != 'owner':
            out.append('%s: lane 1 must be the owner todo lane' % f.get('id'))
        for l in ls:
            if l.get('kind') not in KINDS:
                out.append('%s/%s: kind %r' % (f.get('id'), l.get('id'), l.get('kind')))
            if l.get('kind') == 'fleet' and not l.get('orchestrator'):
                out.append('%s/%s: a fleet lane needs an orchestrator' % (f.get('id'), l.get('id')))
            if l.get('kind') == 'fleet' and not isinstance(l.get('runner'), int):
                out.append('%s/%s: a fleet lane needs its runner number' % (f.get('id'), l.get('id')))
    runners = {}
    burn = set()          # AUDIT-FIX(t_2612071051054dafe0) 7: paid burn slots are not free engine agents (the 10-cap below)
    for fid, ln, role, e in slots(reg):
        n = e.get('name') or ''
        if n in seen and n not in OWNERS:          # an owner (engine) may keep several owner lanes (engine + xxxxx)
            out.append('%s used twice (%s and %s)' % (n, seen[n], ln.get('id')))
        seen[n] = ln.get('id')
        if n in OWNERS:
            continue
        if e.get('burn_slot'):                      # a burn agent (paid, laptop window) is not a runner slot (10-08):
            burn.add(n)
            if e.get('model') not in models:        # its digits are its owner's naming, not a runner + slot
                out.append('%s: model %r not in models' % (n, e.get('model')))
            continue
        if re.match(r'^engine_spacebunny\d+$', n):
            out.append('%s: the engine_spacebunnyNN family is still targeted by old feeders; use the full model name' % n)
        if not FREE_RE.match(n):
            out.append('%s does not pass the hub name pattern' % n)
        if e.get('model') not in models:
            out.append('%s: model %r not in models' % (n, e.get('model')))
        mm = re.match(r'^[a-z]+_([a-z]+)(\d)(\d)$', n)
        if not mm or mm.group(1) != e.get('model'):
            out.append('%s: the name must be <fleet>_<model><runner><slot> with its own model' % n)
        elif int(mm.group(2)) != ln.get('runner'):
            out.append('%s: runner digit %s but the lane runs on runner %s' % (n, mm.group(2), ln.get('runner')))
        else:
            runners.setdefault(int(mm.group(2)), []).append(int(mm.group(3)))
        fo = e.get('failover') or []
        if 'longcatfree' in fo and fo[-1] != 'longcatfree':
            out.append('%s: longcat is the fallback and goes last' % n)
        if e.get('model') in fo:
            out.append('%s: failover repeats its own model' % n)
        if role == 'orchestrator' and not re.match(r'^[a-z]+_[a-z]+\d1$', n):
            out.append('%s: the orchestrator is slot 1 of its runner' % n)
    for r, ss in runners.items():
        if sorted(ss) != list(range(1, len(ss) + 1)) or len(ss) > 4:
            out.append('runner %d slots %s: must be 1..n, at most 4' % (r, sorted(ss)))
    eng = [n for n in seen if n.startswith('engine_') and n not in OWNERS and n not in burn]
    if len(eng) > 10:
        out.append('engine runs %d free agents; admin: 10 in total' % len(eng))
    return out


def lane_goal_id(e):
    return 'g_' + e['name']


def lane_targets(fid, ln):
    """(task goal id, prompt rel) of a lane; None, None for a lane with no orchestrator"""
    o = ln.get('orchestrator')
    if not o:
        return None, None
    own_prompt = 'engine/current/reference/lane-%s-%s-prompt.md' % (fid, ln['id'])
    if ln.get('kind') == 'owner':
        return 'g_' + o['name'], own_prompt
    if o['name'] not in OWNERS:
        return 'g_' + o['name'], '%s/current/reference/lane-prompt.md' % o['name']
    return ln.get('tasks_goal') or 'g_lane_%s_%s' % (fid, ln['id']), own_prompt


def augmented(reg):
    """the registry as published: every lane carries its task goal and prompt location"""
    r = copy.deepcopy(reg)
    m = r['master']
    if m.get('orchestrator'):
        m['goal'], m['prompt_rel'] = 'g_' + m['orchestrator']['name'], '%s/current/reference/lane-prompt.md' % m['orchestrator']['name']
    for f in r['fleets']:
        for ln in f['lanes']:
            g, p = lane_targets(f['id'], ln)
            if g:
                ln['goal'], ln['prompt_rel'] = g, p
    return r


def fill(tpl, fid, ln, e, reg, role='orchestrator'):
    acct = next((f.get('account') for f in reg['fleets'] if f['id'] == fid), None) or ln.get('account') or reg['master'].get('account')
    ws = ', '.join('%s (%s, %s)' % (w['name'], w['model'], w.get('role', 'worker')) for w in ln.get('workers') or []) or 'none'
    rep = {'{NAME}': e['name'], '{FLEET}': fid.upper(), '{LANE_LABEL}': ln.get('label', ''), '{N}': str(ln.get('n', 0)),
           '{MODEL}': reg['models'][e['model']]['id'], '{ACCOUNT}': acct or '?', '{WORKERS}': ws,
           '{MISSION}': ln.get('mission', ''), '{ROLE}': e.get('role', role),   # AUDIT-FIX(t_2612071051054dafe0) 4/17/19: an entry with no role key takes fill's role argument
           '{ORCH}': (ln.get('orchestrator') or {}).get('name', '?')}
    for k, v in rep.items():
        tpl = tpl.replace(k, v)
    return tpl


def read_art(rel, who='engine'):
    try:
        return api('/api/artifacts/read?rel=' + urllib.parse.quote(rel), who=who).get('body', '')
    except Exception:
        return None


def _epoch(s):
    """an ISO-ish timestamp as unix seconds, or None; a trailing Z or numeric UTC offset is honoured
    (AUDIT-FIX(t_2612071051054dafe0) 9: slicing [:19] read an offset timestamp as naive UTC)"""
    t = str(s or '').strip()
    if not t:
        return None
    if t.endswith('Z'):
        t = t[:-1] + '+00:00'
    base = None
    cut = 0
    for fmt, c in (('%Y-%m-%dT%H:%M:%S', 19), ('%Y-%m-%dT%H:%M', 16), ('%Y-%m-%d', 10)):
        try:
            base = time.strptime(t[:c], fmt)
            cut = c
            break
        except ValueError:
            continue
    if base is None:
        return None
    off = 0
    # CODEX-VERIFY(t_2612071051054dafe0) on baf9471ea: honour a bare hours offset (+02) too, and search
    # only past the parsed base so a date-only string's '-' is never read as an offset sign
    m = re.search(r'([+-])(\d{2})(?::?(\d{2}))?$', t[cut:])
    if m:
        off = (int(m.group(2)) * 3600 + int(m.group(3) or 0) * 60) * (-1 if m.group(1) == '-' else 1)
    return calendar.timegm(base) - off


def publish():
    reg = load()
    bad = problems(reg)
    if bad:
        print('REFUSED:', *bad, sep='\n  '); return 1
    api('/api/artifacts', {'type': 'reference', 'slug': 'fleet-lanes', 'ext': 'json', 'title': 'fleet lanes registry v%d' % reg['version'],
                           'body': json.dumps(augmented(reg), indent=1)})
    # every lane run by an OWNER agent (site / bot / engine_standin / engine) gets its own task goal + an entry prompt
    otpl = open(os.path.join(LD, 'prompts', 'owner_lane.md'), encoding='utf-8').read()
    for f in reg['fleets']:
        for ln in f['lanes']:
            o = ln.get('orchestrator')
            if not o or o['name'] not in OWNERS:
                continue
            gid, prel = lane_targets(f['id'], ln)
            if not read_art(prel):
                body = (otpl.replace('{FLEET}', f['id'].upper()).replace('{LANE_LABEL}', ln.get('label', '')).replace('{N}', str(ln.get('n')))
                        .replace('{OWNER}', o['name']).replace('{MISSION}', ln.get('mission', '')).replace('{GOAL}', gid)
                        .replace('{WORKERS}', ', '.join(w['name'] for w in ln.get('workers') or []) or 'none yet'))
                api('/api/artifacts', {'type': 'reference', 'slug': prel.rsplit('/', 1)[1][:-3], 'title': 'lane prompt %s/%s' % (f['id'], ln['id']), 'body': body})
                print('prompt %s -> created' % prel)
            if not ln.get('tasks_goal') and not goal(gid):   # incl. an owner lane whose owner keeps no single todo goal (site, 10-06)
                api('/api/goal', {'id': gid, 'owner': o['name'], 'status': 'active', 'progress': 0, 'milestones': [], 'tasks': [],
                                  'title': ('%s · %s (owner lane)' if ln.get('kind') == 'owner' else '%s · %s lane (run by %s)') % ((f['id'].upper(), ln.get('label', '')) + (() if ln.get('kind') == 'owner' else (o['name'],))),
                                  'target': ln.get('mission', '')[:300]})
                print('goal %s -> created (owner %s)' % (gid, o['name']))
    print('registry ->', REG_REL)
    if not read_art(reg['master']['orders_rel']):
        api('/api/artifacts', {'type': 'reference', 'slug': 'master-orders', 'title': 'MASTER ORDERS',
                               'body': open(os.path.join(LD, 'prompts', 'master-orders.md'), encoding='utf-8').read()})
        print('master orders -> created')
    else:
        print('master orders -> kept (already on the hub)')
    tpl = open(os.path.join(LD, 'prompts', 'orchestrator.md'), encoding='utf-8').read()
    for fid, ln, role, e in slots(reg):
        n = e['name']
        if n in OWNERS:
            continue
        if role == 'orchestrator':
            rel = '%s/current/reference/lane-prompt.md' % n
            if read_art(rel, who=n) is None:
                api('/api/artifacts', {'type': 'reference', 'slug': 'lane-prompt', 'title': 'lane prompt %s' % n,
                                       'body': fill(tpl, fid, ln, e, reg)}, who=n)
                print('prompt %s -> created' % n)
            else:
                print('prompt %s -> kept (admin edits are never overwritten)' % n)
        # the slot's goal: for an orchestrator the lane's task list, for a worker its own work; a fresh slot starts
        # empty (an old goal of the same name from an earlier fleet is reset, not inherited)
        gid = lane_goal_id(e)
        cur = goal(gid)
        title = ('%s · %s lane · orchestrator' % (fid.upper(), ln.get('label', ''))) if role == 'orchestrator' else \
                ('%s · %s lane · %s' % (fid.upper(), ln.get('label', ''), e.get('role', 'worker')))
        target = '%s @ %s · %s' % (reg['models'][e['model']]['id'], next((f.get('account') for f in reg['fleets'] if f['id'] == fid), reg['master'].get('account')), ln.get('mission', '')[:300])
        body = {'id': gid, 'owner': n, 'title': title, 'target': target, 'status': 'active'}
        if not cur or not str(cur.get('title', '')).startswith(fid.upper() + ' · '):
            body.update(milestones=[], progress=0, tasks=[])
        api('/api/goal', body)
        print('goal %s -> %s' % (gid, 'reset + set' if 'milestones' in body else 'updated'))
        # presence: these names were worn by older fleets (engine_spacebunny21 read "seen 2d ago, working L2186"), so a
        # slot that has not started yet says so, with its own model and account, until its runner's first ping
        ag = presence().get(n) or {}
        try:
            ep = _epoch(ag.get('last_seen'))
            fresh = ep is not None and (time.time() - ep) < 600
        except Exception:
            fresh = False                            # never seen = not started
        if not fresh and not str(ag.get('current_task') or '').startswith('lanes:'):
            api('/api/presence', {'state': 'offline', 'current_task': 'lanes: not started yet (starts when the funded key answers)',
                                  'model': '%s @ %s' % (reg['models'][e['model']]['id'].split('/')[-1], acct_of(reg, fid))}, who=n)
            print('presence %s -> reset' % n)
    return 0


_GOALS = {}
_AG = {}


def presence():
    if not _AG:
        r = api('/api/agents')
        # AUDIT-FIX(t_2612071051054dafe0) 12/18: nameless entries collapsed onto the None key, and a
        # dict response without 'agents' iterated its string keys and lost every agent. A named
        # single-agent dict reads as a one-agent list; entries without a name cannot be looked up.
        # CODEX-VERIFY on baf9471ea: an explicit 'agents' key wins even when empty - the falsy-or
        # fallback invented a 'ghost' agent from {"agents": [], "name": "ghost"}.
        if isinstance(r, dict):
            agents = r.get('agents')
            if agents is None:
                agents = [r] if r.get('name') else []
            elif not isinstance(agents, list):
                agents = []
        elif isinstance(r, list):
            agents = r
        else:
            agents = []
        _AG.update({a['name']: a for a in agents if isinstance(a, dict) and a.get('name')})
    return _AG


def acct_of(reg, fid):
    f = next((f for f in reg['fleets'] if f['id'] == fid), None)
    return ((f or {}).get('account') or reg['master'].get('account') or '?').replace('OPENCODE_KEY_', '')


def goal(gid):
    if not _GOALS:
        r = api('/api/goals')
        for g in (r.get('goals', r) if isinstance(r, dict) else r):
            _GOALS[g.get('id')] = g
    return _GOALS.get(gid)


def verify():
    reg = load()
    _GOALS.clear()
    errs = []
    pub = read_art(REG_REL)
    if not pub or json.loads(pub) != augmented(reg):
        errs.append('registry on the hub differs from LANES.json')
    if not read_art(reg['master']['orders_rel']):
        errs.append('master orders missing')
    for f in reg['fleets']:
        for ln in f['lanes']:
            gid, prel = lane_targets(f['id'], ln)
            if gid and not goal(gid):
                errs.append('lane %s/%s: task goal %s missing' % (f['id'], ln['id'], gid))
            if prel and not read_art(prel):
                errs.append('lane %s/%s: prompt %s missing' % (f['id'], ln['id'], prel))
    for fid, ln, role, e in slots(reg):
        n = e['name']
        if n in OWNERS:
            continue
        g = goal(lane_goal_id(e))
        if not g:
            errs.append('goal %s missing' % lane_goal_id(e))
        elif g.get('owner') != n or g.get('status') != 'active':
            errs.append('goal %s owner %s status %s' % (lane_goal_id(e), g.get('owner'), g.get('status')))
        if role == 'orchestrator' and not read_art('%s/current/reference/lane-prompt.md' % n, who=n):
            errs.append('prompt of %s missing' % n)
    print('verify PASS' if not errs else 'verify FAIL:\n  ' + '\n  '.join(errs))
    return 0 if not errs else 1


def status():
    reg = load()
    ags = api('/api/agents')
    ags = {a.get('name'): a for a in (ags.get('agents', ags) if isinstance(ags, dict) else ags) if isinstance(a, dict)}
    for fid, ln, role, e in slots(reg):
        a = ags.get(e['name'], {})
        g = goal(lane_goal_id(e)) or {}
        ms = g.get('milestones') or []
        print('%-7s %-12s %-12s %-22s %-8s seen %-20s tasks open %d / %d  %s' % (
            fid, ln.get('id'), role, e['name'], a.get('state', '-'), a.get('last_seen', '-'),
            sum(1 for m in ms if m.get('status') in ('todo', 'doing')), len(ms), str(a.get('model') or '')[:50]))
    return 0


KIT_REL = 'engine/current/kit/lanes-kit.md'
KIT_FILES = ('lane.mjs', 'lane_run.sh', 'worker.md')


def publish_kit():
    """the runner kit (lane.mjs, lane_run.sh, worker.md) as a base64 tar.gz artifact; read back and compared"""
    import base64, hashlib, io, shutil, tarfile
    rd = os.path.join(LD, 'runner')
    src = os.path.join(LD, 'prompts', 'worker.md')
    if not os.path.isfile(src):
        print('kit %s: MISSING prompts/worker.md' % KIT_REL); return 1   # AUDIT-FIX(t_2612071051054dafe0) 8: a missing kit file is a clean failure, said
    if not os.path.isdir(rd):
        print('kit %s: MISSING runner/ directory' % KIT_REL); return 1   # CODEX-VERIFY on baf9471ea: copyfile raised a raw FileNotFoundError here
    shutil.copyfile(src, os.path.join(rd, 'worker.md'))   # one source for the template
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w:gz') as t:
        for f in KIT_FILES:
            p = os.path.join(rd, f)
            if not os.path.isfile(p):
                print('kit %s: MISSING %s' % (KIT_REL, f)); return 1
            data = open(p, 'rb').read().replace(b'\r\n', b'\n')         # LF on the runner
            ti = tarfile.TarInfo(f); ti.size = len(data); ti.mode = 0o755 if f.endswith('.sh') else 0o644; ti.mtime = 0
            t.addfile(ti, io.BytesIO(data))
    b64 = base64.b64encode(buf.getvalue()).decode()
    api('/api/artifacts', {'type': 'kit', 'slug': 'lanes-kit', 'title': 'fleet lanes runner kit', 'body': b64})
    back = read_art(KIT_REL)
    same = back is not None and back.strip() == b64
    print('kit %s: %d files, %d bytes, sha %s, read back %s' % (KIT_REL, len(KIT_FILES), len(buf.getvalue()),
          hashlib.sha256(buf.getvalue()).hexdigest()[:16], 'MATCH' if same else 'DIFFERS'))
    return 0 if same else 1


FIXTURE = os.path.join(LD, 'selftest_fixture.json')   # the 10-07 registry with MANAGED engine lanes (e5a7c8e)


def selftest():
    real = load()
    assert problems(real) == [], problems(real)
    # the refusal cases mutate a fixed registry whose engine lanes are managed fleet lanes: the live engine lanes are
    # 'external' burn lanes since 10-08 (their workers are never name-checked), which made these cases vacuous
    good = load(FIXTURE)
    assert problems(good) == [], problems(good)
    cases = ['the real registry passes']

    def bad(why, mut, expect):
        r = copy.deepcopy(good); mut(r); p = problems(r)
        assert any(expect in x for x in p), 'not caught for the right reason: %s -> %s' % (why, p)
        cases.append(why)
    lane = lambda r, f, n: next(l for l in next(x for x in r['fleets'] if x['id'] == f)['lanes'] if l['id'] == n)
    bad('name the hub refuses', lambda r: lane(r, 'engine', 'visual')['workers'].append(
        {'name': 'engine-visual-15', 'model': 'spacebunnyfree', 'failover': []}), 'hub name pattern')
    bad('duplicate name', lambda r: lane(r, 'engine', 'lab')['workers'].append(dict(lane(r, 'engine', 'visual')['workers'][0])), 'used twice')
    bad('model not in the name', lambda r: lane(r, 'engine', 'lab')['workers'][0].update(model='spacebunnyfree'), 'own model')
    bad('longcat not last', lambda r: lane(r, 'engine', 'lab')['workers'][0].update(failover=['longcatfree', 'spacebunnyfree']), 'goes last')
    bad('3 lanes in a fleet', lambda r: next(x for x in r['fleets'] if x['id'] == 'site')['lanes'].pop(), 'admin asked for 4')
    bad('lane 1 not the owner lane', lambda r: next(x for x in r['fleets'] if x['id'] == 'bot')['lanes'][0].update(kind='fleet'), 'owner todo lane')
    bad('fleet lane without orchestrator', lambda r: lane(r, 'engine', 'research').update(orchestrator=None), 'needs an orchestrator')
    bad('runner digit wrong', lambda r: lane(r, 'engine', 'research').update(runner=4), 'runner digit')
    bad('more than 10 engine agents', lambda r: lane(r, 'engine', 'research')['workers'].extend(
        [{'name': 'engine_spacebunnyfree3%d' % k, 'model': 'spacebunnyfree', 'failover': ['fledgefree']} for k in (3, 4)] +
        [{'name': 'engine_fledgefree3%d' % k, 'model': 'fledgefree', 'failover': []} for k in (5,)]), 'admin: 10 in total')
    bad('old engine_spacebunnyNN family', lambda r: lane(r, 'engine', 'visual')['orchestrator'].update(name='engine_spacebunny11',
        model='spacebunny'), 'old feeders')
    bad('an external lane slot reaching the runners', lambda r: lane(r, 'bot', 'botapp').update(kind='fleet', runner=5), 'hub name pattern')
    ext = [e['name'] for _, l, _, e in slots(good) if l.get('kind') == 'external']
    assert not ext and 'bot_gh01' in [e['name'] for _, _, _, e in slots(good, managed=False)], ext
    cases.append('external workers kept out of the managed slots')
    bad('xxxxx fleet missing', lambda r: r.update(fleets=[f for f in r['fleets'] if f['id'] != 'xxxxx']), 'must include')
    s = fill(open(os.path.join(LD, 'prompts', 'orchestrator.md'), encoding='utf-8').read(), 'engine',
             lane(good, 'engine', 'visual'), lane(good, 'engine', 'visual')['orchestrator'], good)
    assert '{' not in s and 'engine_fledgefree12' in s and 'xxxxxBLEAGB' in s, s[:300]
    n = sum(1 for _ in slots(good)); e10 = [e['name'] for _, _, _, e in slots(good) if e['name'].startswith('engine_')]
    A = augmented(good)
    for f in A['fleets']:
        for ln in f['lanes']:
            assert bool(ln.get('orchestrator')) == bool(ln.get('goal')) == bool(ln.get('prompt_rel')), (f['id'], ln['id'])
    for f in augmented(real)['fleets']:
        for ln in f['lanes']:
            assert bool(ln.get('orchestrator')) == bool(ln.get('goal')) == bool(ln.get('prompt_rel')), ('real', f['id'], ln['id'])
    tw = next(l for f in A['fleets'] if f['id'] == 'standin' for l in f['lanes'] if l['id'] == 'towerwars')
    assert tw['goal'] == 'g_tw_fleet' and tw['prompt_rel'].startswith('engine/current/reference/lane-standin-towerwars')
    cases.append('every lane with an orchestrator has a task goal + prompt (owner lanes in engine\'s namespace)')
    # site 10-17 (own hub keys): api() sends an agent's own key when ~/.b4l_<name>.token holds one, else the shared token
    import tempfile
    d = tempfile.mkdtemp(prefix='own_key_')
    was = os.environ.get('CC_TOKEN_DIR')
    try:
        os.environ['CC_TOKEN_DIR'] = d
        with open(os.path.join(d, '.b4l_engine.token'), 'w', encoding='utf-8') as f:
            f.write('plant-own-0123456789\n')
        assert own_token('engine') == 'plant-own-0123456789', 'the own key file is not read'
        assert own_token('site') == '', 'a name without a file must fall back to the shared token'
        assert own_token('../engine') == '' and own_token('') == '', 'plant: a name that is not a name reads no file'
    finally:
        if was is None:
            os.environ.pop('CC_TOKEN_DIR', None)
        else:
            os.environ['CC_TOKEN_DIR'] = was
        import shutil
        shutil.rmtree(d, ignore_errors=True)
    cases.append('an own key file is read for its name; a name without one falls back; a path is no name (plant)')
    print('selftest PASS: %d bad registries refused (%s); real registry %d slots, engine free agents %d; prompt fills' % (
        len(cases), '; '.join(cases), n, len(e10)))
    return 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--selftest' in a:
        sys.exit(selftest())
    if '--check' in a:
        p = problems(load()); print('check PASS' if not p else 'check FAIL:\n  ' + '\n  '.join(p)); sys.exit(1 if p else 0)
    if '--publish' in a:
        sys.exit(publish())
    if '--verify' in a:
        sys.exit(verify())
    if '--status' in a:
        sys.exit(status())
    if '--publish-kit' in a:
        sys.exit(publish_kit())
    print(__doc__)
