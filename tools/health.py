#!/usr/bin/env python3
"""health.py - ONE command that says whether the free-fleet loop is healthy, and the one next action per red or amber line (engine, 2026-11-01).

Written so that any agent, including a small model, can start every wake with it. Each line is GREEN, AMBER or RED with the exact next step.

    python tools/health.py            the panel
    python tools/health.py --json     the same as JSON
    python tools/health.py --selftest
"""
import json
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
HOME = os.path.expanduser('~/B4L/agents/engine')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fleet_kept import KEPT  # noqa: E402 (the one list of kept runners: tools/fleet_kept.py)
from oc_urls import OC_GO_URL, OC_OLD_GATE_URL  # noqa: E402 (OpenCode's own addresses, written once)
BOX_CMD = "df -P / | tail -1 | awk '{print $5}'; python3 ~/engine_loop/hunt_stuck.py 150; ps -eo args | grep -c '[c]oin_hunt.py run'; uptime | sed 's/.*load average: //'"


def level(ok, warn=False):
    return 'GREEN' if ok else ('AMBER' if warn else 'RED')


def judge_orch(age_min):
    if age_min is None:
        return 'RED', 'orchestrator state missing: start it hidden: Start-Process -WindowStyle Hidden -FilePath python -ArgumentList "-X","utf8","tools/fleet_orchestrator.py","--every","600" (in the repo folder)'
    if age_min > 30:
        return 'RED', 'orchestrator last cycle %d min ago: find its process (Get-CimInstance Win32_Process, command contains fleet_orchestrator), stop it by PID, start it again' % age_min
    return 'GREEN', 'orchestrator last cycle %d min ago' % age_min


def judge_seats(working, seats, called, cards):
    if seats == 0:
        return 'RED', 'no seat table read: windows 0 to 2 are not live: python tools/leader_restart.py --only 0,1,2'
    if working < seats // 2 and cards <= working:
        # 11-02: every open card already sits in a working seat (17 working, 17 open): the supply is the limit, not the seats
        return 'AMBER', '%d of %d seats work, %d open cards (each one taken): the card supply is the limit: write briefs (tools/card_refill.py MECH_BRIEFS) or code-review cards' % (working, seats, cards)
    if working < seats // 2 and cards > working:
        # cards are queued and the seats still idle: the seats pick up between cycles, so a seat that stays idle is the fault
        return 'AMBER', '%d of %d seats work with %d open cards queued: the seats are not picking up: check the windows (python tools/fleet_queue.py status, a window with 0 working agents)' % (working, seats, cards)
    if called < seats * 0.6:
        return 'AMBER', '%d of %d seats ever called: run python -X utf8 -B ~/B4L/agents/engine_helper/quality/free_bottleneck.py (DEAD SEAT lines), fix tools/roster_top5.py, python tools/roster_top5.py --apply, publish the kit, restart' % (called, seats)
    return 'GREEN', '%d of %d seats work, %d have called, %d open cards' % (working, seats, called, cards)


def judge_weak(tables, roster):
    """RED when a seat of a running window runs a model on the roster's pool_out (the admin 11-03: iceman-contributor, the
    weakest free model, sat on 14 of 14 seats of a window through swaps); the line names model and runners"""
    out_models = set(roster.get('pool_out') or []) | set((roster.get('card_rating') or {}).get('weak') or {})   # + weak on our cards
    hits = {}
    for r, t in (tables or {}).items():
        if (t or {}).get('state') != 'running':
            continue
        for a in (t or {}).get('agents') or []:
            m = str(a.get('model') or '')
            if m in out_models:
                hits.setdefault(m, set()).add(str(r))
    if not hits:
        return 'GREEN', 'no seat runs a model the roster took out (%s)' % ', '.join(sorted(out_models))
    return 'RED', '; '.join('%s on runners %s' % (m, ','.join(sorted(rs, key=int))) for m, rs in sorted(hits.items())) + \
        ': a window started on an older kit still holds it in its pool; restart it (python tools/leader_restart.py --only <runners>)'


def judge_disk(pct):
    return level(pct < 80, pct < 90), 'loop box disk %d%%%s' % (pct, '' if pct < 80 else ': python tools/sweep.py report --host box (then apply: only temp/cache past their rule in ~/B4L_rules/write_paths.json; it runs every 6 h as the job engine_sweep_box)')


KEEP_APPS = {'chrome.exe': "the admin's", 'spline.exe': "site's"}     # site 11-05 (DM 66705): never close these two


def judge_machine(free_gb, total_gb, cpu, groups, agents):
    """11-05 PUSH P6 (the admin: the laptop is drained by agents nobody uses): free RAM, CPU, the biggest process groups and
    the laptop agents with the idle ones named. RED under 2 GB free or at 95 % CPU, AMBER under 3 GB or at 85 % (the PUSH
    rule: no new helper below that). groups: [(name, count, MB, CPU % of one core)], agents: agent_ctl list rows.
    A WebView2 process is named by the app that owns it (webview:app.bull4life.suite is the B4L Suite app)."""
    def keep(n):
        return ' (%s, keep)' % KEEP_APPS[n] if n in KEEP_APPS else ''
    top = sorted(groups, key=lambda g: -g[2])[:5]
    tops = ', '.join('%s %dx %.1f GB%s' % (n, g[1], g[2] / 1024.0, keep(n)) for g in top for n in [g[0]])
    hot = [g for g in sorted(groups, key=lambda g: -(g[3] if len(g) > 3 else 0))[:3] if len(g) > 3 and g[3] >= 50]
    tops += ('; CPU: ' + ', '.join('%s %d %%%s' % (g[0], g[3], keep(g[0])) for g in hot)) if hot else ''
    run = [a for a in agents if a.get('running') and a.get('where') == 'laptop']
    idle = []
    for a in run:
        age = a.get('log_age_s')
        if a.get('health') == 'deaf':
            idle.append('%s deaf' % a['name'])
        elif a.get('busy') is not True and isinstance(age, (int, float)) and age > 1800:
            idle.append('%s %d min quiet' % (a['name'], age // 60))
    txt = 'laptop %.1f of %.1f GB RAM free, CPU %d %%; top: %s; %d laptop agents running%s' % (
        free_gb, total_gb, cpu, tops, len(run), ('; idle: ' + ', '.join(idle)) if idle else '')
    lv = level(free_gb >= 3 and cpu < 85, free_gb >= 2 and cpu < 95)
    if lv != 'GREEN':
        txt += ' -> no new helper now; DM the idle agents\' lead to park them (agent_press pause), close your own finished processes by PID'
    return lv, txt


def _group_name(name, cmd):
    """a process's group: its exe name, or for a WebView2 process the app folder of its --user-data-dir"""
    n = (name or '?').lower()
    if n == 'msedgewebview2.exe':
        m = re.search(r'--user-data-dir=(?:"([^"]+)"|(\S+))', cmd or '')
        d = (m.group(1) or m.group(2)) if m else ''
        parts = [x for x in re.split(r'[\\/]', d) if x]
        if parts and parts[-1].lower() == 'ebwebview':
            parts = parts[:-1]
        if parts:
            return 'webview:' + parts[-1]
    return n


def read_machine():
    import collections
    import psutil
    procs = list(psutil.process_iter(['name', 'memory_info', 'cmdline']))
    for p in procs:
        try:
            p.cpu_percent(None)
        except Exception:                                   # noqa: BLE001
            pass
    cpu = psutil.cpu_percent(interval=2.0)
    g = collections.defaultdict(lambda: [0, 0.0, 0.0])
    for p in procs:
        try:
            n = _group_name(p.info['name'], ' '.join(p.info['cmdline'] or []))
            if n == 'system idle process':
                continue
            g[n][0] += 1
            g[n][1] += (p.info['memory_info'].rss if p.info['memory_info'] else 0) / 2 ** 20
            g[n][2] += p.cpu_percent(None)
        except Exception:                                   # noqa: BLE001 - a process that ended mid-read counts as nothing
            continue
    vm = psutil.virtual_memory()
    agents = []
    ctl = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter', 'agent_ctl.py')
    if os.path.isfile(ctl):
        r = subprocess.run([sys.executable, '-X', 'utf8', '-B', ctl, 'list', '--json'], capture_output=True, text=True,
                           encoding='utf-8', errors='replace', timeout=90, stdin=subprocess.DEVNULL, **NOWIN)
        try:
            agents = json.loads((r.stdout or '').strip().splitlines()[-1]).get('agents') or []
        except (ValueError, IndexError, AttributeError):
            agents = []
    return vm.available / 2 ** 30, vm.total / 2 ** 30, cpu, [(n, c, mb, pc) for n, (c, mb, pc) in g.items()], agents


def read_seats():
    import fleet_queue as F
    w = s = c = 0
    for r in KEPT:
        try:
            t = F.cc_read('room-r%s' % r) or {}
        except Exception:                                   # noqa: BLE001
            continue
        ag = t.get('agents') or []
        s += len(ag)
        w += sum(1 for a in ag if a.get('state') == 'working')
        c += sum(1 for a in ag if a.get('last_call'))
    return w, s, c


def read_cards():
    r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'fleet_queue.py'), 'status'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=240, **NOWIN)
    tot = 0
    for ln in (r.stdout or '').splitlines():
        m = re.match(r'\s*r([012])\s+\d+\s+(\d+)\s', ln)
        if m:
            tot += int(m.group(2))
    return tot


BOX_COMPUTE_CMD = ("for p in $(pgrep -u \"$USER\" -f python); do c=$(readlink /proc/$p/cwd 2>/dev/null); "
                   "case \"$c\" in */engine_loop*) ps -o pid=,etimes=,pcpu=,args= -p $p;; esac; done")


def box_compute(cmd=None, rows=None):
    """11-04 (the admin: tests run on the runners, the box only waits): an engine_loop process holding over half a core
    for over 5 minutes is long compute on the live bot's box -> RED, with its pid and command to stop it"""
    if rows is None:
        r = subprocess.run(['ssh', '-o', 'ConnectTimeout=20', 'vultr', cmd or BOX_COMPUTE_CMD], capture_output=True, text=True,
                           encoding='utf-8', errors='replace', timeout=60, **NOWIN)
        rows = [ln.split(None, 3) for ln in (r.stdout or '').splitlines() if ln.strip()]
    heavy = ['%s (%ss, %s%% cpu) %s' % (x[0], x[1], x[2], x[3][:80]) for x in rows if len(x) == 4
             and float(x[2]) > 50 and int(x[1]) > 300]
    if heavy:
        return ('RED', 'long compute on the box (send it to the runners, or the laptop GPU): ' + ' | '.join(heavy[:3]) +
                ' -> stop it by pid after ps -o args -p <pid>')
    return ('GREEN', 'no engine_loop process over half a core for 5 min')


def hunt_world(line=None):
    """11-05 (the admin: the panel must know what needs an update): tools/world_fidelity.py on the box, where the hunts read
    the catalog. RED when a live setting reaches the hunts' engine with another value (the WaveTrend core and lengths of
    DOGE/XRP/ENA/NEAR 3m measured a world live does not run for days, and no line said so)"""
    if line is None:
        r = subprocess.run(['ssh', '-o', 'ConnectTimeout=20', 'vultr', 'cd ~/engine_loop/repo && timeout 240 nice -n 19 python3 -X utf8 -B '
                            'tools/world_fidelity.py check 2>&1 | tail -1'], capture_output=True, text=True, encoding='utf-8',
                           errors='replace', timeout=280, **NOWIN)
        line = (r.stdout or '').strip()
    import re
    m = re.match(r'world_fidelity (RED|AMBER|GREEN): (.*)', line or '')
    if not m:
        return ('AMBER', 'world_fidelity gave no verdict (not on the box branch yet?): %s' % (line or '')[:100])
    return (m.group(1), m.group(2)[:300] + ('' if m.group(1) == 'GREEN' else ' -> map the key in multistart_survival.WT_CORE_KEYS '
                                            'or the optimizer build_cfg, then restart those hunts'))


def read_box():
    r = subprocess.run(['ssh', '-o', 'ConnectTimeout=20', 'vultr', BOX_CMD], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=90, **NOWIN)
    lines = (r.stdout or '').strip().splitlines()
    disk = int(lines[0].strip('%')) if lines and lines[0].strip('%').isdigit() else 0
    stuck = [x for x in lines[1:] if x.startswith('STUCK')]
    nctl = int(lines[-2]) if len(lines) >= 2 and lines[-2].isdigit() else 0
    load = lines[-1] if lines else '?'
    return disk, stuck, nctl, load


LISTS = {'openrouter': 'https://openrouter.ai/api/v1/models', 'orca': 'https://api.orcarouter.ai/v1/models',
         'opencode': OC_OLD_GATE_URL + '/models', 'vercel': 'https://ai-gateway.vercel.sh/v1/models',
         'opencode-go': OC_GO_URL + '/models'}


def fetch_ids(url):
    import urllib.request
    req = urllib.request.Request(url, headers={'User-Agent': 'curl/8.5.0'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return {m.get('id') for m in json.loads(r.read().decode('utf-8')).get('data') or []}


def judge_models(roster, fetch=fetch_ids):
    """every model of the roster (primaries and fallbacks) is on its provider's public list NOW. 11-02: Orca took a fallback
    off its list and the money guard refused every hy3 seat for 90 minutes before anyone saw it."""
    want = {}
    for slots in (roster.get('runners') or {}).values():
        for s in slots:
            for e in [s] + list(s.get('fallback') or []):
                prov = 'opencode-go' if str(e['model']).startswith('opencode-go/') else e['provider']   # a Go model is on Go's list
                want.setdefault(prov, set()).add(e['model'])
    gone, unread = [], []
    for prov, models in sorted(want.items()):
        if prov not in LISTS:
            continue                                        # Nous and NVIDIA lists need a key: the launcher's guard reads them
        try:
            ids = fetch(LISTS[prov])
        except Exception:                                   # noqa: BLE001
            unread.append(prov)
            continue
        gone += ['%s %s' % (prov, m) for m in sorted(models) if m not in ids and m.split('/', 1)[-1] not in ids]
    if gone:
        return 'AMBER', 'not on its provider\'s list now: %s -> take it out of compute/fleet_kit/room_lane/ai_fleet.json, room_check --selftest, kit.publish' % ', '.join(gone)
    n = sum(len(v) for k, v in want.items() if k in LISTS)
    return ('AMBER' if unread else 'GREEN'), '%d roster models on their providers\' lists%s' % (n, '; list not read: ' + ', '.join(unread) if unread else '')


# the admin 11-03 20:5xZ ("Known, mark as baseline"): Vercel's 1.6884798 was spent before 14:50Z and has not moved since (an
# hour of 4 seats on Vercel beam-free cost 0). A meter is RED only when it is ABOVE its baseline.
SPEND_BASELINE = {('VERCEL_AI_GATEWAY_KEY', 'total_used'): 1.6884798}


def judge_spend(keys):
    """money: a free seat never spends. Each account's own spend meter in the census (Vercel total_used, Orca total_usage,
    OpenRouter usage_daily) must read 0; the admin 11-03 showed Vercel prices its free models at 0, so the price list
    decides and this meter is the proof."""
    spent = []
    for k, v in sorted((keys or {}).items()):
        u = (v or {}).get('usage') or {}
        if not isinstance(u, dict):
            continue
        for f in ('total_used', 'total_usage', 'usage_daily'):
            try:
                if float(u.get(f) or 0) > SPEND_BASELINE.get((k, f), 0.0) + 1e-9:
                    spent.append('%s %s %s%s' % (k, f, u.get(f), ' (baseline %s)' % SPEND_BASELINE[(k, f)] if (k, f) in SPEND_BASELINE else ''))
            except (TypeError, ValueError):
                pass
    if spent:
        return 'RED', 'an account spent money: %s -> take its paid seats out (roster_top5 --apply, kit.publish) and tell the admin' % ', '.join(spent)
    return 'GREEN', 'no account spent money (%d keys read)' % len(keys or {})


GO_MONTH = {'deepseek-v4.1-flash': 216670}   # requests a month on the Go plan's own page (opencode.ai/docs/go, read 11-03)


def builder_budget(keys, meter_rows, now=None):
    """the master builder's day (the admin 11-03: "calculate how much you could use it per day per account"): per OpenCode
    key, today's Go deepseek calls (request meter, since 00:00 UTC) against what is left of its month spread over the days
    left: (100 - monthly %) x 216,670 / days left. Over the day's share is AMBER (it burns tomorrow's)."""
    import calendar
    now = time.time() if now is None else now
    day0 = calendar.timegm(time.gmtime(now)[:3] + (0, 0, 0))
    used, prev = {}, None
    for r in meter_rows:                     # a meter row counts its last 10 minutes; rows come about every 12: scale by the gap
        t = float(r.get('t') or 0)
        w = 1.0 if prev is None else min(3.0, max(1.0, (t - prev) / 600.0))
        prev = t
        if t >= day0:
            for k, v in (r.get('keys') or {}).items():
                used[k] = used.get(k, 0) + w * int(((v or {}).get('models') or {}).get('deepseek-v4.1-flash') or 0)
    used = {k: int(round(n)) for k, n in used.items()}
    parts, over = [], []
    for k, v in sorted((keys or {}).items()):
        u = ((v or {}).get('usage') or {}) if isinstance(v, dict) else {}
        u = u.get('usage') if isinstance(u, dict) else None
        mo = (u.get('monthly') if isinstance(u, dict) else None) or {}
        if not k.startswith('OC_KEY') or not isinstance(mo, dict) or not mo.get('resetsAt'):
            continue
        end = calendar.timegm(time.strptime(str(mo['resetsAt'])[:19], '%Y-%m-%dT%H:%M:%S'))
        days = max(0.5, (end - now) / 86400.0)
        day = (100 - float(mo.get('percent') or 0)) / 100.0 * GO_MONTH['deepseek-v4.1-flash'] / days
        parts.append('%s %d of %d today' % (k, used.get(k, 0), day))
        if used.get(k, 0) > day * min(1.0, (now - day0) / 86400.0 + 0.1):
            over.append(k)
    if not parts:
        return 'AMBER', 'no Go monthly window in the census'
    return ('AMBER' if over else 'GREEN'), 'Go deepseek (master builder) calls: %s%s' % (
        '; '.join(parts), (' -> OVER the day\'s share so far on %s: only [master] cards may reach it (engine_mcp B4L_TIER=big)' % ', '.join(over)) if over else '')


def panel():
    out = []
    try:
        out.append(('laptop',) + judge_machine(*read_machine()))
    except Exception as e:                                  # noqa: BLE001
        out.append(('laptop', 'AMBER', 'the machine could not be read: %s' % str(e)[:80]))
    try:
        cen = json.load(open(os.path.join(HOME, 'router_home', 'census', 'census.json'), encoding='utf-8'))
        meter = [json.loads(ln) for ln in open(os.path.join(HOME, 'router_home', 'request_meter.jsonl'), encoding='utf-8') if ln.strip()][-200:]
        out.append(('builder',) + builder_budget(cen.get('keys'), meter))
    except (OSError, ValueError) as e:
        out.append(('builder', 'AMBER', 'the census or the meter could not be read: %s' % str(e)[:80]))
    try:
        cen = json.load(open(os.path.join(HOME, 'router_home', 'census', 'census.json'), encoding='utf-8'))
        out.append(('spend',) + judge_spend(cen.get('keys')))
    except (OSError, ValueError) as e:
        out.append(('spend', 'AMBER', 'the census could not be read: %s' % str(e)[:80]))
    try:
        out.append(('models',) + judge_models(json.load(open(os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane', 'ai_fleet.json'), encoding='utf-8'))))
    except (OSError, ValueError) as e:
        out.append(('models', 'RED', 'the roster could not be read: %s' % str(e)[:80]))
    try:
        o = json.load(open(os.path.join(HOME, 'orchestrator_state.json'), encoding='utf-8'))
        import calendar                                     # UTC as UTC: mktime - timezone was an hour off under DST
        at = calendar.timegm(time.strptime(o['at'], '%Y-%m-%dT%H:%M:%SZ'))
        age = int((time.time() - at) / 60)
    except (OSError, ValueError, KeyError):
        age = None
    off = os.path.join(HOME, 'FLEET_OFF')
    if os.path.exists(off):                                 # the admin's stop (11-01): an idle fleet is the order, not a fault
        why = open(off, encoding='utf-8-sig').read().strip()[:160]
        out.append(('orchestrator', 'GREEN', 'last cycle %s min ago; the fleet is OFF (%s)' % (age, why)))
        out.append(('seats', 'GREEN', 'the free fleet is OFF: no window may start (FLEET_OFF); restart only when master_builds/FLEET_GOAL.md cards exist'))
    else:
        out.append(('orchestrator',) + judge_orch(age))
        try:
            w, s, c = read_seats()
            out.append(('seats',) + judge_seats(w, s, c, read_cards()))
        except Exception as e:                              # noqa: BLE001
            out.append(('seats', 'RED', 'could not read the seat tables: %s' % str(e)[:80]))
        try:                                                # 11-03: a seat on a model the leader took out (iceman) is RED
            import fleet_seats as FS
            tabs = FS.read_tables()
            roster = json.load(open(os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane', 'ai_fleet.json'), encoding='utf-8'))
            out.append(('weak seats',) + judge_weak(tabs, roster))
        except Exception as e:                              # noqa: BLE001
            out.append(('weak seats', 'AMBER', 'could not read: %s' % str(e)[:80]))
        try:                                                # 11-02: WHY a seat is silent, one probe per silent model and key
            import fleet_seats as FS
            for ln in FS.report(FS.read_tables(), FS.probe_with_vault)['silent']:
                out.append(('silent', 'AMBER', ln + ': a 429 swaps by itself on kit 0382cca0+; else read python tools/fleet_seats.py'))
        except Exception as e:                              # noqa: BLE001
            out.append(('silent', 'AMBER', 'fleet_seats could not run: %s' % str(e)[:80]))
    try:
        disk, stuck, nctl, load = read_box()
        out.append(('box disk',) + judge_disk(disk))
        # 11-01: 0 controllers read GREEN for 21 hours while every autopilot start failed; an idle hunter is AMBER now
        idle = '' if (nctl or stuck) else '; the hunter is idle: python tools/autopilot.py step (and read its START FAILED line if any)'
        hold = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'AUTOPILOT_HOLD')   # 11-04: a hold on purpose is not idle
        if idle and os.path.exists(hold):
            idle = '; no round by choice, AUTOPILOT_HOLD: ' + open(hold, encoding='utf-8').read().strip()[:160]
            out.append(('hunts', 'GREEN', '%d controller(s) running%s' % (nctl, idle)))
        else:
            out.append(('hunts', 'AMBER' if idle else level(not stuck), '%d controller(s) running%s%s' % (nctl, idle, '' if not stuck else '; STUCK: ' + ' | '.join(stuck) + ' -> read its run.log, kill that PID only (ps -eo pid,lstart,args first, never pkill -f), restart the round with tools/hunt_start.py')))
        try:                                                # 11-11 HUNT-STALL: alive controllers that wrote nothing for 6 h are RED
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import hunt_stall as HS
            colour, words = HS.line(HS.read())
            if colour == 'RED':
                out.append(('hunt progress', colour, words))
        except Exception as e:                              # noqa: BLE001
            out.append(('hunt progress', 'AMBER', 'hunt_stall could not read: %s' % str(e)[:80]))
        out.append(('box load', 'GREEN', load))
        out.append(('box compute',) + box_compute())
        out.append(('hunt world',) + hunt_world())
    except Exception as e:                                  # noqa: BLE001
        out.append(('box', 'RED', 'ssh to the loop box failed: %s' % str(e)[:80]))
    out.append(('bot', 'GREEN', 'no live tests with the bot agent (admin 11-01): results stay in scoreboard.json for the admin; send the bot nothing about candidates'))
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'next_piece.py'), '--can-stop'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=300, **NOWIN)
    txt = (r.stdout or '').strip()
    out.append(('work list', 'GREEN' if txt == 'CAN STOP' else 'AMBER', txt + ('' if txt == 'CAN STOP' else ': python tools/next_piece.py and do the first NEXT row')))
    return out


def selftest():
    assert hunt_world('world_fidelity RED: 2 live setting(s)')[0] == 'RED' and hunt_world('world_fidelity GREEN: ok') == ('GREEN', 'ok') and hunt_world('')[0] == 'AMBER'
    assert judge_orch(None)[0] == 'RED' and judge_orch(45)[0] == 'RED' and judge_orch(5)[0] == 'GREEN'
    ro = {'pool_out': ['opencode-go/iceman-contributor-free']}
    tb = {'1': {'state': 'running', 'agents': [{'model': 'opencode-go/iceman-contributor-free'}]},
          '2': {'state': 'done', 'agents': [{'model': 'opencode-go/iceman-contributor-free'}]}}
    assert judge_weak(tb, ro)[0] == 'RED' and 'runners 1:' in judge_weak(tb, ro)[1] and judge_weak({'2': tb['2']}, ro)[0] == 'GREEN'
    assert judge_seats(0, 0, 0, 0)[0] == 'RED' and judge_seats(2, 23, 20, 3)[0] == 'AMBER' and judge_seats(15, 23, 20, 40)[0] == 'GREEN' and judge_seats(8, 23, 5, 40)[0] == 'AMBER'
    assert 'card supply' in judge_seats(17, 36, 30, 17)[1] and 'not picking up' in judge_seats(5, 36, 30, 20)[1]
    assert judge_disk(50)[0] == 'GREEN' and judge_disk(85)[0] == 'AMBER' and judge_disk(95)[0] == 'RED'
    gr = [('claude.exe', 30, 5500.0, 40.0), ('chrome.exe', 17, 2300.0, 5.0), ('python.exe', 63, 2200.0, 90.0),
          ('webview:app.bull4life.suite', 6, 1100.0, 257.0)]
    assert _group_name('msedgewebview2.exe', r'--type=renderer --user-data-dir=C:\Users\d\AppData\Local\app.bull4life.suite\EBWebView --x') == 'webview:app.bull4life.suite'
    assert _group_name('Claude.exe', '') == 'claude.exe' and _group_name('msedgewebview2.exe', '') == 'msedgewebview2.exe'
    ag = [{'name': 'nous1', 'where': 'laptop', 'running': True, 'busy': False, 'log_age_s': 3785, 'health': 'awake'},
          {'name': 'forge', 'where': 'laptop', 'running': True, 'busy': None, 'log_age_s': 60, 'health': 'deaf'},
          {'name': 'opencode1', 'where': 'laptop', 'running': True, 'busy': None, 'log_age_s': 200, 'health': 'awake'},
          {'name': 'site', 'where': 'laptop', 'running': False, 'log_age_s': 9e4, 'health': 'stopped'},
          {'name': 'bot', 'where': 'server', 'running': None}]
    m = judge_machine(5.3, 31.7, 87, gr, ag)
    assert m[0] == 'AMBER' and 'nous1 63 min quiet' in m[1] and 'forge deaf' in m[1] and 'opencode1' not in m[1].split('idle:')[1], m
    assert 'CPU: webview:app.bull4life.suite 257 %, python.exe 90 %;' in m[1], m
    assert '3 laptop agents running' in m[1] and "chrome.exe 17x 2.2 GB (the admin's, keep)" in m[1] and 'no new helper' in m[1], m
    assert judge_machine(8.0, 31.7, 40, gr, [])[0] == 'GREEN' and judge_machine(1.5, 31.7, 40, gr, [])[0] == 'RED'
    assert judge_machine(8.0, 31.7, 96, gr, [])[0] == 'RED' and 'idle' not in judge_machine(8.0, 31.7, 40, gr, [])[1]
    ros ={'runners': {'0': [{'provider': 'orca', 'model': 'a-free', 'fallback': [{'provider': 'orca', 'model': 'gone-free'}, {'provider': 'opencode', 'model': 'opencode/b-free'}]},
                             {'provider': 'nous', 'model': 'x'}]}}
    lists = {LISTS['orca']: {'a-free'}, LISTS['opencode']: {'b-free'}}
    j = judge_models(ros, lambda u: lists[u])
    assert j[0] == 'AMBER' and 'orca gone-free' in j[1] and 'b-free' not in j[1]
    lists[LISTS['orca']].add('gone-free')
    assert judge_models(ros, lambda u: lists[u])[0] == 'GREEN'
    ros['runners']['0'].append({'provider': 'opencode', 'model': 'opencode-go/ice-free'})
    lists[LISTS['opencode-go']] = {'ice-free'}
    assert judge_models(ros, lambda u: lists[u])[0] == 'GREEN'                     # a Go model is read on Go's list
    assert judge_spend({'V': {'usage': {'balance': '15', 'total_used': '0'}}, 'N': {'usage': None}})[0] == 'GREEN'
    assert judge_spend({'V': {'usage': {'total_used': '0.4'}}})[0] == 'RED'
    assert judge_spend({'VERCEL_AI_GATEWAY_KEY': {'usage': {'total_used': '1.6884798'}}})[0] == 'GREEN'             # at its baseline
    assert judge_spend({'VERCEL_AI_GATEWAY_KEY': {'usage': {'total_used': '1.70'}}})[0] == 'RED'                    # above it
    import calendar
    t = calendar.timegm((2026, 11, 3, 12, 0, 0))
    ks = {'OC_KEY_A1': {'usage': {'usage': {'monthly': {'percent': 35, 'resetsAt': '2026-11-23T12:00:00.000Z'}}}}}
    lo = [{'t': t - 3600, 'keys': {'OC_KEY_A1': {'models': {'deepseek-v4.1-flash': 100}}}}]
    hi = [{'t': t - 3600, 'keys': {'OC_KEY_A1': {'models': {'deepseek-v4.1-flash': 9000}}}}]
    b = builder_budget(ks, lo, t)
    assert b[0] == 'GREEN' and 'OC_KEY_A1 100 of 7041 today' in b[1], b                 # 65 % x 216,670 / 20 days
    assert builder_budget(ks, hi, t)[0] == 'AMBER'
    print('HEALTH SELFTEST: 8 of 8')
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    p = panel()
    if '--json' in argv:
        print(json.dumps([{'what': a, 'level': b, 'text': c} for a, b, c in p], indent=1))
        return 0
    for a, b, c in p:
        print('%-6s %-14s %s' % (b, a, c))
    bad = sum(1 for _a, b, _c in p if b == 'RED')
    print('OVERALL: %s' % ('RED (%d red lines: fix them first)' % bad if bad else ('AMBER' if any(b == 'AMBER' for _a, b, _c in p) else 'GREEN')))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
