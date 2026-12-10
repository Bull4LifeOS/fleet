"""B4L-CATALOG (engine 11-27; the admin 10:3x PM local: "maybe things broke so much during this week you and site lost all
connections with out systems and dont know where our files folders projects are ... what you think should do that will
please master and will help you crate real map and work flow visuals for master and map for you and the agents so you
will stop sarch and break stuff"; 10:4x PM: "Yes Full Go"). ONE catalog of our systems at C:\\B4L\\catalog.json, built
from the code and the laptop's own records, never by hand, so it stays true:

- systems: each system's REAL main line (the repo and branch where its code lands today - for the app and the engine that
  is the laptop's git server ~/B4L/git, not a folder on the Desktop), its newest landing, its owner, and every checkout of
  it on the disk with how far behind the main line it is (a stale checkout is where agents read old code and break things:
  measured 11-27, ~/B4L_apps/b4l-suite sat 43 days old on a side branch while the app landed on s1/slice every day);
- parts: every part the Map knows (tools/system_graph.py: screens, routes, feeds, doors, data files, programs, jobs) with
  the FILE it lives in, what it does, what it reads, who writes it, which job runs it, and its owner;
- places: every place of C:\\B4L\\map.json (site's b4l_map.py) with the system it belongs to; the ones that belong to
  none are listed as loose - the clutter to move under C:\\B4L or clean.

REUSE-CHECKED: C:\\B4L\\tools\\b4l_map.py (site's: the places, owners, git state and sizes - read here as map.json, not
redone), tools/system_graph.py (the parts and links - imported), tools/map_card.py (the session card: tools by topic, no
files of other systems), the where tool (answers from map.json: places only). None holds a system's main line, its stale
checkouts or a part's file; the suggested agent_records/livefan_local/why_stuck share words only.

Read by: agents (--find, one line per hit, before any search of the disk), the session-start map card, and the live
page's Map. Writes C:\\B4L\\catalog.json (atomic); reads git with plain read-only commands (ls-tree, log, rev-parse);
with --refresh it also fast-forwards a system's clean home checkout that sits on its main line (refresh_decision).

    python tools/b4l_catalog.py --write          build and write C:\\B4L\\catalog.json
    python tools/b4l_catalog.py --refresh        fast-forward each clean home checkout on its main line (the job: --refresh --write)
    python tools/b4l_catalog.py --find <word>    what and where: parts, systems and places that match
    python tools/b4l_catalog.py --stale          the checkouts behind their main line, and the loose places
    python tools/b4l_catalog.py --chain <part>   what feeds a part and what reads it (a program adds its CODE line)
    python tools/b4l_catalog.py --code <tool>    what a tools/*.py imports, what imports it, and what breaks within 4 hops;
                                                 a CC repo file too (--code agent_ctl, cc:agent_ctl, opencode_run.ps1),
                                                 its importers and runners across both repos
    python tools/b4l_catalog.py --selftest
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from state_io import replace as _safe_replace

HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.expanduser('~')
B4L = 'C:/B4L' if os.path.isdir('C:/B4L') else os.path.join(HOME, 'B4L')
OUT = os.path.join(B4L, 'catalog.json')
MAP = os.path.join(B4L, 'map.json')
JOBS = os.path.join(HOME, 'B4L', 'jobs', 'jobs.json')
SCHEMA = 'b4l.catalog/1'
STALE_DAYS = 2            # a checkout whose head is this far behind its main line's newest landing is stale

# where each system's code really lives: the repo (a bare repo on the laptop's git server, or a working repo) and the
# branch its work lands on; 'home' is the folder people open; server systems carry no repo on the laptop
SYSTEMS = [
    {'id': 'app', 'label': 'The app (B4L Suite)', 'owner': 'site', 'repo': '~/B4L/git/b4l-suite.git', 'line': 's1/slice',
     'home': '~/B4L_apps/b4l-suite', 'what': 'the desktop app the admin sees and drives everything from: its screens (ui), '
     'its sidecar of feeds (cc), its host commands (host) and its engine doors (b4l_core)'},
    {'id': 'engine', 'label': 'The engine', 'owner': 'engine', 'repo': '~/B4L/git/bull4life-engine.git', 'line': 'master',
     'home': '~/Desktop/bull4life_engine_v9', 'what': "the engine: hunts, studies, the GPU loop, the jobs' programs and this "
     "live page's feed; the home folder is the live checkout the jobs and the lander run from"},
    {'id': 'site', 'label': 'bull4life.com and its API', 'owner': 'site', 'repo': '~/Desktop/Bull4Life platform', 'line': 'site/s14-gate',
     'home': '~/Desktop/Bull4Life platform', 'what': 'the public site (web), its API (api) and the scripts that publish to it'},
    {'id': 'layer', 'label': "The live page's layer", 'owner': 'site', 'repo': '~/B4L_Lanes_shared/live_layer', 'line': 'main',
     'home': '~/B4L_Lanes_shared/live_layer', 'what': "site's half of this live page: its tabs, table and styles (make_v2)"},
    {'id': 'cc', 'label': 'The Command Center tools', 'owner': 'site', 'repo': '~/B4L_CommandCenter', 'line': 'master',
     'home': '~/B4L_CommandCenter', 'what': "the hub's laptop tools: cc.py, the job runner (site_jobs.py), the hooks, the "
     'DM waiters'},
    {'id': 'phone', 'label': 'The phone app', 'owner': 'site', 'repo': '~/B4L_Android/b4l-seat', 'line': 'master',
     'home': '~/B4L_Android/b4l-seat', 'what': 'the Android app on the two phones (S23, Honor): their seats and their screen'},
    {'id': 'engine_app', 'label': 'The old engine app (b4l-engine-app)', 'owner': 'admin', 'repo': '~/B4L_apps/b4l-engine-app',
     'line': 'main', 'home': '~/B4L_apps/b4l-engine-app', 'parked': True,
     'what': 'its own repo, not the Suite: the engine app of October (last change 10-08); kept whole, never compared to the '
     "Suite's main line (11-27 it read as 49 days stale)"},
    {'id': 'dsh', 'label': 'dsh superagent', 'owner': 'site', 'repo': '~/B4L/git/dsh-superagent.git', 'line': None,
     'home': None, 'what': 'the dsh agent runner'},
    {'id': 'jobs', 'label': 'The job runner', 'owner': 'site', 'repo': None, 'line': None, 'home': '~/B4L/jobs',
     'what': 'jobs.json: every program that runs on a clock, its folder, its owner and why'},
    {'id': 'hub', 'label': 'The hub server', 'owner': 'site', 'repo': None, 'line': None, 'home': '~/B4L_work/hub_board',
     'server': True, 'what': 'the server every agent and screen talks to: the board, DMs, artifacts and the data files; '
     'its code runs on the server (the laptop copy in its home folder is 11-15)'},
    {'id': 'bot', 'label': 'The bot', 'owner': 'bot', 'repo': 'server: bull4life-tokyo ~/omnibot_v2 and ~/bot (local git, master)',
     'line': None, 'home': None, 'server': True,
     'what': 'the live trading bot: it lives only on the server and runs by its own process; nothing of it is on the laptop '
     '(bot 86058, 11-27)'},
    {'id': 'pex', 'label': 'PEX (parked)', 'owner': 'admin', 'repo': None, 'line': None, 'home': '~/pex_app', 'parked': True,
     'what': "the exchange we built earlier, PARKED to resume later (the admin 11-27): keep it whole, never clean it; "
     "its folders are ~/pex_app, ~/.pex, ~/pnf and ~/Desktop/pex_lab (not the bot's, bot 86058); it moves to C:/B4L/projects/pex"},
    {'id': 'agents', 'label': "The agents' homes", 'owner': 'site', 'repo': None, 'line': None, 'home': '~/B4L/agents',
     'what': 'one folder per agent: its notes, plans, records, worktrees and tmp'},
    {'id': 'rules', 'label': 'The rules', 'owner': 'site', 'repo': None, 'line': None, 'home': '~/B4L_rules',
     'what': 'B4L_RULES.md, the glossary, the commands and the hooks every agent reads'},
    {'id': 'b4l', 'label': 'C:\\B4L, the one root', 'owner': 'site', 'repo': None, 'line': None, 'home': 'C:/B4L',
     'what': "the laptop's map (map.json), its owners and this catalog; the place every project moves into"},
    # CATALOG-FAMILIES (engine 11-27): the places that were 'loose' were mostly families with an owner and no system
    {'id': 'assets', 'label': 'Art and 3D assets', 'owner': 'site', 'repo': None, 'line': None, 'home': '~/B4L_AssetBank',
     'what': "pictures, 3D, renders and reference packs the site and the app draw from (the paid 3D hero among them); "
     "they move to C:/B4L/projects/assets"},
    {'id': 'work', 'label': 'Work rooms', 'owner': 'site', 'repo': None, 'line': None, 'home': '~/B4L_work',
     'what': "task rooms and old work areas (~/B4L_work, ~/B4L/tasks): each belongs to its row's assignee and goes when its "
     "row closes (Rule 1)"},
    {'id': 'fleet', 'label': "The free fleet's runners", 'owner': 'engine_helper', 'repo': None, 'line': None,
     'home': '~/B4L_OpenCode', 'what': 'the homes of the free seats\' runners (OpenCode, Qwen, DeepSeek): their sessions and '
     'workspaces'},
    {'id': 'backups', 'label': 'Backups', 'owner': 'site', 'repo': None, 'line': None, 'home': '~/b4l_backups',
     'what': "the laptop's backup folders; the nightly Drive backup is the real safety net (Rule 1.4)"},
    {'id': 'admin', 'label': "The admin's own", 'owner': 'admin', 'repo': None, 'line': None, 'home': None, 'parked': True,
     'what': "the admin's own folders (OneDrive, Downloads, the raw library): agents never write here"},
    {'id': 'installed', 'label': 'Installed software (not ours)', 'owner': None, 'repo': None, 'line': None, 'home': None,
     'what': "programs and their data under AppData and the like: not our systems, never cleaned by an agent"},
]
# a place belongs to the system whose folder it sits in (the longest prefix wins); a worktree to its repo's system
PLACE_OF = [('~/B4L_apps/b4l-engine-app', 'engine_app'), ('~/Desktop/bull4life_engine_v9', 'engine'), ('~/B4L/git/bull4life-engine.git', 'engine'), ('~/B4L_apps', 'app'),
            ('~/B4L/git/b4l-suite.git', 'app'), ('~/Desktop/Bull4Life platform', 'site'), ('~/B4L_Lanes_shared', 'layer'),
            ('~/B4L_CommandCenter', 'cc'), ('~/B4L_Android', 'phone'), ('~/B4L/git/dsh-superagent.git', 'dsh'),
            ('~/B4L/jobs', 'jobs'), ('~/B4L_work/hub_board', 'hub'), ('~/B4L/agents', 'agents'), ('~/B4L_rules', 'rules'),
            ('C:/B4L', 'b4l'), ('C:/B4L/projects/pex', 'pex'), ('~/pex_app', 'pex'), ('~/.pex', 'pex'), ('~/pnf', 'pex'), ('~/Desktop/pex_lab', 'pex')]
# a part of the Map, by its group, lives in this system's code
PART_SYSTEM = {'y_app_cc': 'app', 'y_app_engine': 'app', 'y_app_bot': 'app', 'y_feeds': 'app', 'y_doors': 'app', 'y_host': 'app',
               'y_site': 'site', 'y_siteapi': 'site', 'y_live': 'engine', 'y_hub': 'hub', 'y_hubdata': 'hub',
               'y_local': 'engine', 'y_p_engine': 'engine', 'y_p_hub': 'cc', 'y_p_site': 'site', 'y_p_other': 'agents',
               'y_jobs': 'jobs', 'y_outside': None}


def tilde(p):
    """a path in ~ form, forward slashes (never a drive path under the home folder)"""
    s = str(p or '').replace('\\', '/')
    h = HOME.replace('\\', '/')
    s = re.sub(r'^[A-Za-z]:/Users/<u>(?=/|$)', '~', s)       # the laptop map writes the home folder as C:/Users/<u>
    return '~' + s[len(h):] if s.lower().startswith(h.lower()) else s


def full(p):
    return os.path.expanduser(str(p or '')) if str(p or '').startswith('~') else str(p or '')


def git_flag(r):
    """git's flag for a repo at a full path: --git-dir for a bare repo (the laptop's git server keeps them as name.git), -C for
    a working tree; a folder that ends in .git and holds its own .git is a working tree, not a bare repo (reads one path)"""
    bare = r.endswith('.git') and not os.path.exists(os.path.join(r, '.git'))
    return ['--git-dir', r] if bare else ['-C', r]


# VITALS-STALL (engine 12-05 23:4xZ): on the choked laptop (Delivery Optimization + Defender) one git read hung with no CPU and no
# output; the job's watchdog killed 8 of 31 runs at 300 s. A read now has 20 s, the checkouts together have CHECKOUT_BUDGET_S, every
# system prints a progress line (it feeds the watchdog), and what could not be read is named in the output, never silently dropped.
# NO-LAZY-FETCH (row t_2612100933197a499a, the same cause capella measured for ready_void in be16cd4b): a PARTIAL clone's
# `git cat-file`/`git log` LAZY-FETCHES a missing object from the box, and on Windows a killed git leaves that fetch child
# holding the pipe - so `timeout=20` never returns and the job is killed at 300 s with no progress (b4l_catalog: 23 kills,
# while the same argv ran in 52.8 s on a complete checkout). --no-lazy-fetch + GIT_NO_LAZY_FETCH=1 read locally and call a
# missing object "not here", which is what a catalog read wants; stdin is closed so a git that asks can never wait.
GIT_TIMEOUT_S = 20
CHECKOUT_BUDGET_S = 150
UNREAD = []                                  # [(path, what)] the reads that timed out or were skipped on the budget
GIT_ENV = dict(os.environ, GIT_NO_LAZY_FETCH='1')


def say(msg):
    print('b4l_catalog: ' + msg, flush=True)


def git_argv(r, *args):
    """git's argv for one read: the repo's flag, the global --no-lazy-fetch, then the command"""
    return ['git', '--no-lazy-fetch'] + git_flag(r) + list(args)


def git(repo, *args, timeout=GIT_TIMEOUT_S):
    """a read-only git command on a repo (bare or working); '' when it fails or takes over `timeout` (named in UNREAD)"""
    r = full(repo)
    try:
        p = subprocess.run(git_argv(r, *args), capture_output=True, text=True, encoding='utf-8', errors='replace',
                           timeout=timeout, stdin=subprocess.DEVNULL, env=GIT_ENV)
        return p.stdout.rstrip() if p.returncode == 0 else ''
    except subprocess.TimeoutExpired:
        UNREAD.append((tilde(r), 'git %s timed out after %d s' % (args[0] if args else '', timeout)))
        return ''
    except (OSError, subprocess.SubprocessError):
        return ''


def line_info(sysd):
    """the main line's tip: sha, newest landing time, file list"""
    if not sysd.get('repo') or not os.path.isdir(full(sysd['repo'])):
        return {}
    line = sysd.get('line')
    if not line:
        heads = git(sysd['repo'], 'for-each-ref', '--sort=-committerdate', '--count=1', '--format=%(refname:short)', 'refs/heads').strip()
        line = heads or 'HEAD'
    tip = git(sysd['repo'], 'log', '-1', '--format=%H %ct', line).split()
    if len(tip) < 2:
        return {'line': line}
    files = [f for f in git(sysd['repo'], 'ls-tree', '-r', '--name-only', line).splitlines() if f]
    return {'line': line, 'tip': tip[0], 'tip_t': int(tip[1]), 'files': files}


# checkouts a live program works in at the commit it was set to: never stale, never removed by a sweep (site 86100: the
# app's update watcher, auto_update.py watch, PID 16660 since 11-24, was removed with the worktree and restored)
LIVE_CHECKOUTS = {'~/B4L_work/sonnet1/autoupd_run': "the app's update watcher (auto_update.py watch; its dry_builds and "
                                                    "update_mirror.git beside it)"}


def checkout_state(path, tip, tip_t):
    """a checkout on the disk against its main line: its branch, its head's time and how many days it lags"""
    head = git(path, 'log', '-1', '--format=%H %ct').split()
    br = git(path, 'rev-parse', '--abbrev-ref', 'HEAD').strip()
    if len(head) < 2:
        return None
    out = {'path': tilde(path), 'branch': br, 'head': head[0][:9], 'head_at': time.strftime('%Y-%m-%d', time.gmtime(int(head[1])))}
    # a lander's own checkout (site_land's land_site, engine_autoland's land/land2/master) jumps to the newest landing at
    # every landing, detached: it waits for the next landing, it is never stale (site 86061)
    if br == 'HEAD' and re.search(r'(^|/)(land[^/]*|engine_autoland)(/|$)', tilde(path)):
        out['lander'] = True
    if tilde(path) in LIVE_CHECKOUTS:                       # a live program works in it at a pinned commit (site 86100)
        out['lander'], out['live'] = True, LIVE_CHECKOUTS[tilde(path)]
    if tip and tip_t is not None and not out.get('lander'):   # AUDIT-FIX (t_2612100919407dc281 F14): no tip time, no lags_days (never crash)
        out['lags_days'] = round(max(0, tip_t - int(head[1])) / 86400.0, 1)
        out['on_line'] = head[0] == tip
        out['stale'] = (not out['on_line']) and out['lags_days'] >= STALE_DAYS
    return out


PLACE_OF += [('C:/B4L/projects/' + s['id'], s['id']) for s in SYSTEMS if ('C:/B4L/projects/' + s['id']) not in dict(PLACE_OF)]   # a moved project's new home


PLACE_OF += [('~/B4L_AssetBank', 'assets'), ('~/B4L/projects/asset_bank', 'assets'), ('~/B4L/planet_assets', 'assets'),
             ('~/B4L/projects/planet_assets', 'assets'), ('~/Desktop/ASSETS', 'assets'), ('~/Desktop/B4L_VISUAL_ASSET_LIBRARY', 'assets'),
             ('~/Desktop/SITE_ASSETS_2026-10-24', 'assets'), ('~/Desktop/BULL_HERO_3D_ALL_FILES_2026_10_17', 'assets'),
             ('~/Desktop/BULL HERO - FOR APPROVAL', 'assets'), ('~/Desktop/Bull-Hero tower Movie', 'assets'),
             ('~/Desktop/engine_visuals', 'assets'), ('~/Desktop/B4L_RENDER2_USER_FRIENDLY', 'assets'),
             ('~/Desktop/TowerOfBabel_Render_Agent_Handoff', 'assets'), ('~/Desktop/Casa_Pedasi_3D_Agent_Reference_Pack', 'assets'),
             ('~/B4L_work', 'work'), ('~/B4L/tasks', 'work'), ('~/Desktop/B4L_work', 'work'),
             ('~/B4L_OpenCode', 'fleet'), ('~/B4L_Qwen', 'fleet'), ('~/B4L_DeepSeek', 'fleet'), ('~/B4L/DeepSeek', 'fleet'),
             ('~/b4l_backups', 'backups'), ('~/B4L/backup', 'backups'), ('~/B4L/backups', 'backups'),
             ('~/Desktop/Bull4Life_Backups', 'backups'), ('~/Desktop/b4l_launch_backups', 'backups'),
             ('~/OneDrive', 'admin'), ('~/Downloads', 'admin'), ('~/Desktop/new assets', 'admin'),
             ('~/engine_loop', 'engine'), ('~/.b4l_candle_keep', 'engine'),    # loop v2's home; the candle store's second names (NEVER delete)
             ('~/opencode2', 'fleet'), ('~/.b4l_fleet_store', 'fleet'), ('~/B4L_update_feed', 'app'),
             # LOOSE-OWNED (engine 11-27 2:5x AM local): the last loose places, each owned by the code that writes it (git grep over
             # engine, cc, platform, the app and C:/B4L): the app's updater signing keys (auto_update.py KEY_DIR) and the laptop's key
             # folder (cc nous_key.py, qwen_key.py) - keys: never moved, never read; Claude Code's update staging (cc claude_update.py);
             # the fleet kit's web cache when no room is set (room_web.py). ~/lanes (one 10-21 registry.json, named by no code) went.
             ('~/.b4l_updater', 'app'), ('~/.b4l_keys', 'cc'), ('~/b4l_cache', 'cc'), ('~/web_cache', 'fleet'),
             ('~/backups', 'backups'), ('~/B4L_archive', 'backups'), ('~/B4L_agents', 'agents'), ('~/agents', 'agents'),
             ('~/B4L_Atlas', 'agents'), ('~/Desktop/DISK_REVIEW_1106', 'admin'), ('~/Desktop/KEY_COPIES_TO_REVIEW_1106', 'admin'),
             ('~/AppData', 'installed'), ('~/.claude', 'agents'), ('~/.claude-engine', 'agents'), ('~/.claude-site', 'agents'),
             ('~/.claude-helper', 'agents'), ('~/.claude-helper2', 'agents')]
# a place with a known owner and no folder rule belongs to its owner's system (engine's data folders, site's tools' data)
OWNER_SYSTEM = {'engine': 'engine', 'site': 'cc', 'admin': 'admin', 'bot': 'bot'}


def place_system(e):
    """which system a place of map.json belongs to (None: loose - no folder rule and no owner); a worktree by its repo
    first; then the longest folder prefix; then its owner (an agent's own place sits with the agents' homes)"""
    best, sid = 0, None
    for p in (str(e.get('repo') or ''), str(e.get('path') or '').replace('worktree:', '')):
        for pre, s in PLACE_OF:
            if p and (p == pre or p.startswith(pre + '/')) and len(pre) > best:
                best, sid = len(pre), s
        if sid:
            return sid
    owner = str(e.get('owner') or '').strip()
    if not owner or owner.startswith(('retired', 'system', 'unknown')) or owner == 'None':
        return None                                        # a retired or unknown owner's place is loose: the lead's to sort
    return OWNER_SYSTEM.get(owner.split(' ')[0], 'agents')


def index(files):
    """file stem -> paths, for finding a screen's own file on a main line"""
    out = {}
    for f in files or []:
        stem = os.path.splitext(os.path.basename(f))[0]
        out.setdefault(stem, []).append(f)
    return out


def part_file(n, idx, feeds_paths):
    """the file a part lives in: 'system:path' on its main line, or where it is on the laptop or the server"""
    g, inf, lab = n.get('group'), n.get('info') or {}, str(n.get('label') or '')
    if g in ('y_app_cc', 'y_app_engine', 'y_app_bot'):
        # a screen's file on s1/slice is apps/ui/src/routes/<Name>Screen.svelte (BoardScreen, LocalAiScreen), or the name
        # itself, its View, Place or Page; the routes folder first, never a test
        hits = [f for stem in (lab + 'Screen', lab, lab + 'View', lab + 'Place', lab + 'Page')
                for f in (idx.get('app') or {}).get(stem, []) if '/test' not in f and '.test.' not in f and '/qa/' not in f]
        ui = [f for f in hits if f.startswith('apps/ui/src/routes/')] or [f for f in hits if f.endswith('.svelte')]
        return 'app:' + (ui or hits or ['apps/ui/src (no file named %s)' % lab])[0]
    if g == 'y_feeds':
        return 'app:apps/cc/src/b4l_cc/feeds.py'
    if g == 'y_doors':
        return 'app:packages/b4l_core/b4l_core/engine_door.py'
    if g == 'y_host':
        return 'app:apps/host/src'
    if g == 'y_hub':
        return 'hub server:' + lab
    if g == 'y_hubdata':
        return 'hub server:' + str(inf.get('where') or lab)
    if g == 'y_site':
        return 'site:' + str(inf.get('where') or lab).split(':')[0]
    if g == 'y_siteapi':
        sb = str(inf.get('served_by') or '')
        return ('site:' + sb.split(':')[0]) if sb.startswith(('api/', 'web/', 'scripts/')) else 'site:' + (sb or lab)
    if g == 'y_live':
        return 'engine:tools/live_page/LIVE.html'
    if g == 'y_local':
        m = re.match(r'y:l:(\d+)$', str(n.get('id')))
        p = feeds_paths[int(m.group(1))] if m and int(m.group(1)) < len(feeds_paths) else ''
        return 'laptop:' + tilde(p) if p else 'laptop:(written by %s)' % inf.get('writer')
    if g in ('y_p_engine', 'y_p_hub', 'y_p_site', 'y_p_other'):
        sid = {'y_p_engine': 'engine', 'y_p_hub': 'cc', 'y_p_site': 'site', 'y_p_other': 'laptop'}[g]
        w = str(inf.get('where') or lab)
        return ('%s:%s' % (sid, w)) if sid != 'laptop' else 'laptop:~/B4L/' + w
    if g == 'y_jobs':
        return 'jobs:~/B4L/jobs/jobs.json#' + lab
    return 'outside:' + lab


MOVES = os.path.join(B4L, 'moves.jsonl')


def moved_systems(systems=None, path=None):
    """MOVED-HOMES (engine 11-27): the systems with each home and repo that a move took under C:/B4L/projects rewritten to
    where it now really is (C:/B4L/moves.jsonl, written by tools/one_place_move.py), the old path kept as old_home - it
    still works, through the junction the move left. Copies; SYSTEMS itself never changes."""
    moved = {}
    try:
        for line in open(path or MOVES, encoding='utf-8'):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r.get('link') and r.get('from') and r.get('to'):
                moved[os.path.normcase(os.path.abspath(r['from']))] = tilde(r['to']).replace('c:/b4l', 'C:/B4L')
    except OSError:
        pass
    out = []
    for s in systems or SYSTEMS:
        s = dict(s)
        for k in ('home', 'repo'):
            v = s.get(k)
            if v and not str(v).startswith('server') and os.path.normcase(os.path.abspath(full(v))) in moved:
                if k == 'home':
                    s['old_home'] = v
                s[k] = moved[os.path.normcase(os.path.abspath(full(v)))]
        out.append(s)
    return out


# CATALOG-CODE-LINKS (engine 11-28; the admin wants a system map the agents read before they change anything, so they stop
# breaking things): the Map knows only the ~23 programs that feed the live page, nothing of how the engine's tools/*.py
# depend on each other, so "what breaks if I change tools/state_io.py" had no answer. Built from the code itself with
# Python's own ast (no model, no download): every import of another tool (import x, from x import y, inside a function
# too, importlib.import_module('x')) and every tool it names by path (a subprocess call, os.path.join(HERE, 'x.py'), a
# 'tools/x.py' command line), plus the jobs in jobs.json that run a tool from the engine checkout.
CODE_DIR = HERE                       # the tools folder this file sits in: on the job, the live engine checkout on master
CODE_CACHE = os.path.join(B4L, 'catalog_code_cache.json')   # each file's refs by its content hash: a rebuild parses only what changed
TOOL_PATH = re.compile(r'tools[/\\]+(\w+)\.py\b')
WORD = re.compile(r'\w+$')
ENGINE_DIRS = ('bull4life_engine_v9', 'engine')     # the folder names a tools/ of the engine sits in (C:/B4L/projects/engine)
CODE_HOPS = 4
STDLIB = frozenset(getattr(sys, 'stdlib_module_names', ()))


def named_tools(s, stems=None, rel_ok=True):
    """the tools a string names by path (pure): the whole string 'x.py' (os.path.join(HERE, 'x.py')), or tools/x.py
    relative (rel_ok) or under the engine checkout; never another folder's tools/ (C:/B4L/tools, an agent's tools).
    stems None: any name (the cache keeps refs that do not depend on which tools exist today)"""
    ok = (lambda n: True) if stems is None else (lambda n: n in stems)
    out = set()
    st = s.strip()
    if rel_ok and st.endswith('.py') and WORD.match(st[:-3]) and ok(st[:-3]):
        out.add(st[:-3])
    for m in TOOL_PATH.finditer(s):
        if not ok(m.group(1)):
            continue
        i = m.start()
        if i == 0 or s[i - 1] not in '/\\':
            if i == 0 or not (s[i - 1].isalnum() or s[i - 1] in '_-.'):     # 'mytools/x.py', 'my-tools/x.py', 'my.tools/x.py' are not tools/
                if rel_ok:
                    out.add(m.group(1))
            continue
        j = i - 1
        while j >= 0 and s[j] in '/\\':
            j -= 1
        k = j
        while k >= 0 and s[k] not in '/\\ \'"=,(\n\r\t':   # AUDIT-FIX (t_2612100919407dc281 F10): a newline/tab before ./tools/ stops the component scan
            k -= 1
        comp = s[k + 1:j + 1]                                  # the folder tools/ sits in
        # AUDIT-FIX (t_2612100919407dc281 F3): a templated '{x}' folder is another folder's tools/, not the engine's
        if comp and (comp in ENGINE_DIRS or comp in ('%s', '.')):
            out.add(m.group(1))
    return out


# CATALOG-CC-CODE (engine 11-28; two faults that night came from the Command Center repo - agent_ctl's resume started
# laptop copies of desktop seats, and seat runners on the desktop have no waker - and no agent could ask "what calls
# agent_ctl" or "what runs opencode_run.ps1"): the CC repo is a second code root of the same map. Its files are keyed
# 'cc:<path>' ('cc:agent_ctl' for agent_ctl.py, 'cc:opencode_run.ps1', 'cc:tests/test_fleet'), so the two repos never
# collide; an import or a path that crosses links the two (cc:agent_ctl -> skill_kit, an engine tool -> cc:cc).
CC_CACHE = os.path.join(B4L, 'catalog_code_cache_cc.json')
CODE_EXT = ('.py', '.ps1', '.psm1', '.cmd', '.bat', '.vbs', '.sh')
NAMED = re.compile(r'(?<![\w.-])([\w-][\w.-]*\.(?:py|ps1|psm1|cmd|bat|vbs|sh))(?!\w)(?!\.\w)', re.I)
HAS_EXT = re.compile(r'\.(?:py|ps1|psm1|cmd|bat|vbs|sh)\b', re.I)
VAR_DIR = re.compile(r'^(\$[\w:{}]+|\{\w*\}|%\w*%|%s|\.)$')    # $PSScriptRoot, $env:X, {CC}, %ROOT%, %s, '.': the file's own repo
# a file named like a key or token store is never opened (CC holds cc_token.py, nous_key.py, vault_put.py...): it stays a
# node, so what runs or imports it is still answered, but its own text is never read
SECRET_NAME = re.compile(r'key|token|secret|vault|cred|passw', re.I)
# the marks a Python file carries when it names the other repo's folder: an import crosses repos only from a file that
# puts that folder on its path (a CC file that never names the engine importing 'config' is no link to tools/config.py)
REPO_MARKS = (('@engine', ('bull4life_engine_v9', 'B4L/projects/engine', 'B4L\\projects\\engine')),
              ('@cc', ('B4L_CommandCenter', 'b4l_commandcenter', 'B4L/projects/cc', 'B4L\\projects\\cc')))


def named_paths(s):
    """CATALOG-CC-CODE: the code files (.py .ps1 .cmd .bat .vbs .sh) a string names (pure), each as 'where|path':
    'cc|<path in the CC repo>' through a B4L_CommandCenter folder, 'eng|<name>' through an engine checkout's tools/,
    '|<path>' relative - a bare name, or a path after a variable ($PSScriptRoot, {CC}, %~dp0): the naming file's own
    repo first. A path into any other folder (C:/B4L/tools, ~/B4L_rules/hooks, B4L_Atlas) is no ref."""
    s = re.sub(r'\\\.(?=(?:py|ps1|psm1|cmd|bat|vbs|sh)\b)', '.', str(s), flags=re.I)   # a pattern 'agent_ctl\.py' names it too
    out = set()
    for m in NAMED.finditer(s):
        name, i = m.group(1), m.start(1)
        if s[max(0, i - 2):i] == '%~' and name[:3].lower() == 'dp0':
            out.add('|' + name[3:])                            # %~dp0x.ps1: the .cmd's own folder
            continue
        if i == 0 or s[i - 1] not in '/\\':
            out.add('|' + name)
            continue
        k = i - 1
        while k >= 0 and s[k] not in ' \t\r\n\'"=,(<>|&;`':
            k -= 1
        head = s[k + 1:i]
        comps = [c for c in re.split(r'[/\\]+', head) if c]
        low = [c.lower() for c in comps]
        if 'b4l_commandcenter' in low:
            j = len(low) - 1 - low[::-1].index('b4l_commandcenter')
            out.add('cc|' + '/'.join(comps[j + 1:] + [name]))
            continue
        if len(low) >= 2 and low[-1] == 'tools' and low[-2] in ENGINE_DIRS:
            out.add('eng|' + name)
            continue
        if comps and comps[0].lower().startswith('%~dp0'):   # AUDIT-FIX (t_2612100919407dc281 F8): %~dp0's folder is the .cmd's own - strip the prefix, keep the subpath
            comps[0] = comps[0][5:]
            comps = [c for c in comps if c]
        elif comps and VAR_DIR.match(comps[0]):
            comps = comps[1:]
        elif head[:1] in '/\\~' or (comps and ':' in comps[0]):
            continue                                           # an absolute path into another folder
        if '..' in comps:
            continue
        out.add('|' + '/'.join(comps + [name]))
    return out


def inline_comment_at(line, ext):
    """the index of a trailing comment's '#' on a .ps1 / .psm1 / .sh line, or -1 (pure): a '#' that starts a word (the line's
    start, or after whitespace) outside quotes - 'echo hi # drop.sh' has one; 'echo "a #b.sh"', 'a#b.sh' and '${#v}' have none"""
    q, i = '', 0
    while i < len(line):
        ch = line[i]
        if q:
            if ch == '\\' and q == '"' and ext == '.sh':
                i += 1                                         # \" inside double quotes is a literal quote, not the end
            elif ch == '`' and q == '"' and ext in ('.ps1', '.psm1'):
                i += 1                                         # AUDIT-FIX (t_2612100919407dc281 F2/F4/F15): `" inside a PowerShell double-quoted string is a literal quote, not the end
            elif ch == q:
                q = ''
        elif ch in '"\'':
            q = ch
        elif ch == '\\' and ext == '.sh':
            i += 1                                             # \# is a hash, not a comment (in .ps1 a backslash is a path)
        elif ch == '#' and (i == 0 or line[i - 1].isspace()):
            return i
        i += 1
    return -1


def vbs_comment_at(line):
    """the index of a trailing VBScript comment's ' on a line, or -1 (pure): a ' inside a "..." string is no comment
    ("" is an escaped quote), so 'x = "a '" keeps its text and 'x = 1 ' run x.py' drops it"""
    q, i = False, 0
    while i < len(line):
        ch = line[i]
        if ch == '"':
            if q and line[i + 1:i + 2] == '"':
                i += 2
                continue
            q = not q
        elif ch == "'" and not q:
            return i
        i += 1
    return -1


def text_refs(src, ext):
    """the code files a script that is no Python names (pure on its bytes): every line but its comments (# in .ps1 and
    .sh and after a word-start # on a command line, <# #> blocks, ' and REM in .vbs, REM and :: in .cmd/.bat) - a usage line
    in a header names, it does not run"""
    txt = src.decode('utf-16', 'replace') if src[:2] in (b'\xff\xfe', b'\xfe\xff') else src.decode('utf-8-sig', 'replace')
    if ext in ('.ps1', '.psm1'):
        txt = re.sub(r'(?s)<#.*?#>', '', txt)
    out = set()
    for ln in txt.splitlines():
        t = ln.strip().lower()
        if ext in ('.ps1', '.psm1', '.sh'):
            if t.startswith('#'):
                continue
            at = inline_comment_at(ln, ext)
            if at >= 0:
                ln = ln[:at]                                   # a usage note after the command names, it does not run
        if ext == '.vbs':
            at = vbs_comment_at(ln)
            if at >= 0:
                ln = ln[:at]                                   # a ' comment after the command names, it does not run
            t = ln.strip().lower()
            if t == 'rem' or t.startswith('rem '):
                continue
        if ext in ('.cmd', '.bat') and (t.startswith(('::', '@rem ', 'rem ')) or t in ('rem', '@rem')):
            continue
        if HAS_EXT.search(ln):
            out |= named_paths(ln)
    return out


def tool_refs(src, stems=None, me=None, paths=False):
    """(imports, runs) of one tool's source (pure, one ast walk): the modules it imports anywhere in it (not the standard
    library's), and the tools it names by path in a string that is not a docstring; with stems, only those tools and
    never itself; None when it does not parse. paths: a third set, CATALOG-CC-CODE's named_paths of those strings and
    the REPO_MARKS of the folders they name"""
    import ast
    import warnings
    try:
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')                    # SyntaxWarning: an old '\d' in a plain string
            tree = ast.parse(src)
    except (SyntaxError, ValueError):
        return None
    imps, runs, docs, strs, marks = set(), set(), set(), [], []
    def top(name):                                            # a.b.c -> a; tools.x.y -> x
        p = str(name or '').split('.')
        if p[0] == 'tools':
            return p[1] if len(p) > 1 else ''   # AUDIT-FIX (t_2612100919407dc281 F18): bare `import tools` names no tool (discarded below)
        return p[0]
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            v = node.value
            if isinstance(v, str):
                if '.py' in v or (paths and '.' in v and HAS_EXT.search(v)):
                    strs.append(node)
                if paths and ('engine' in v or 'ommand' in v or 'projects' in v):
                    marks.append(node)
        elif isinstance(node, ast.Import):
            imps.update(top(a.name) for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                continue                                       # tools/ is no package: a relative import is not ours
            if node.module == 'tools':
                imps.update(a.name for a in node.names)        # from tools import state_io
            else:
                imps.add(top(node.module))
        elif isinstance(node, ast.Call):
            f = node.func
            name = f.attr if isinstance(f, ast.Attribute) else f.id if isinstance(f, ast.Name) else ''
            if name in ('import_module', '__import__') and node.args and isinstance(node.args[0], ast.Constant) \
                    and isinstance(node.args[0].value, str):
                imps.add(top(node.args[0].value))
        elif isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node.body:
            b = node.body[0]
            if isinstance(b, ast.Expr) and isinstance(b.value, ast.Constant):
                docs.add(id(b.value))
    named = set()
    for node in strs:
        if id(node) not in docs:
            if '.py' in node.value:
                runs |= named_tools(node.value, stems)
            if paths:
                named |= named_paths(node.value)
    for node in marks:
        if id(node) not in docs:
            named.update(mk for mk, words in REPO_MARKS if any(w in node.value for w in words))
    imps -= STDLIB
    imps.discard('')
    imps.discard('*')                                         # 'from tools import *' names no tool
    if stems is not None:
        imps &= stems
        runs &= stems
    imps.discard(me)
    runs.discard(me)
    return (imps, runs, named) if paths else (imps, runs)


def job_runs(jl, stems):
    """{job name: the tools it runs} for the jobs that run a tool of the engine (pure on jobs.json): tools/x.py relative
    to an engine checkout, or a full path into one"""
    out = {}
    for j in jl or []:
        cwd = str(j.get('cwd') or '').replace('\\', '/').rstrip('/')
        rel = cwd.split('/')[-1] in ENGINE_DIRS
        argv = j.get('argv') if isinstance(j.get('argv'), list) and j.get('argv') else [j.get('argv') or j.get('cmd') or '']   # AUDIT-FIX (t_2612100919407dc281 F9): argv=[] falls back to cmd like argv=''
        got = set()
        for a in argv:
            got |= named_tools(str(a), stems, rel_ok=rel)      # a relative path runs from the engine checkout only
        if got:
            out[str(j.get('name'))] = sorted(got)
    return out


CACHE_V = 2          # CATALOG-CC-CODE: an entry is [hash, imports, runs, paths]; a v1 cache (no paths) is parsed again once


def file_refs(src, rel):
    """[imports, runs, paths] of one code file by its kind (pure): a .py by tool_refs ([None, None, None] when it does
    not parse), any other script by text_refs"""
    ext = os.path.splitext(rel)[1].lower()
    if ext == '.py':
        got = tool_refs(src, paths=True)                       # bytes: ast reads the BOM and a coding line itself
        return [sorted(got[0]), sorted(got[1]), sorted(got[2])] if got else [None, None, None]
    return [[], [], sorted(text_refs(src, ext))]


def cached_refs(folder, rels, cache=None):
    """({rel: [hash, imports, runs, paths]}, parsed) for files of a folder (rel: a path in it): a file whose content hash
    is in the cache is not parsed again, and the cache is rewritten only when something changed; a file that cannot be
    read is left out of the answer (its cached entry, if any, stays in the cache)"""
    import hashlib
    old = {}
    if cache:
        try:
            with open(cache, encoding='utf-8') as fh:
                c = json.load(fh)
            old = (c.get('files') or {}) if c.get('v') == CACHE_V else {}
        except (OSError, ValueError, AttributeError):
            old = {}
    new, parsed, unread = {}, 0, []
    for rel in rels:
        try:
            with open(os.path.join(folder, rel), 'rb') as fh:
                src = fh.read()
        except OSError:
            unread.append(rel)
            continue
        h = hashlib.blake2b(src, digest_size=16).hexdigest()
        hit = old.get(rel)
        if isinstance(hit, list) and len(hit) == 4 and hit[0] == h:
            new[rel] = hit
        else:
            new[rel] = [h] + file_refs(src, rel)
            parsed += 1
    keep = dict(new)
    for rel in unread:                  # unreadable for a moment (mid-rewrite, a flaky mount): its cached entry stays valid
        if isinstance(old.get(rel), list) and len(old[rel]) == 4:
            keep[rel] = old[rel]
    if cache and (parsed or set(keep) != set(old)):
        try:
            tmp = cache + '.tmp'
            with open(tmp, 'w', encoding='utf-8') as fh:
                json.dump({'v': CACHE_V, 'folder': tilde(folder), 'files': keep}, fh, separators=(',', ':'))
            _safe_replace(tmp, cache)
        except OSError:
            pass
    return new, parsed


def cc_files(folder):
    """the CC repo's code files as paths in it ('agent_ctl.py', 'tests/test_fleet.py', 'opencode_run.ps1'): what git
    tracks there (its build output, backups and copies stay out by its own .gitignore), else - no git: a plant - the
    files of the folder and one folder below, never a hidden, a _-prefixed or a build folder"""
    out = [f for f in git(folder, 'ls-files', '-z').split('\0')
           if f.lower().endswith(CODE_EXT) and os.path.isfile(os.path.join(folder, f))]
    if out:
        return sorted(out)
    for root, dirs, files in os.walk(folder):
        rel = os.path.relpath(root, folder).replace(os.sep, '/')
        dirs[:] = [] if rel != '.' else [d for d in dirs if not d.startswith(('.', '_')) and d not in ('node_modules', 'dist', 'build')]
        out += [(f if rel == '.' else rel + '/' + f) for f in files
                if not f.startswith(('.', '_')) and f.lower().endswith(CODE_EXT)]
    return sorted(out)


def cc_key(rel):
    """the node of a CC file (pure): 'cc:agent_ctl' for agent_ctl.py, 'cc:tests/test_fleet', 'cc:opencode_run.ps1'"""
    rel = str(rel).replace('\\', '/')
    return 'cc:' + (rel[:-3] if rel.lower().endswith('.py') else rel)


def cc_rel(key):
    """the file a CC node is, its path in the CC repo (pure; the other side of cc_key)"""
    r = str(key)[3:]
    return r if r.lower().endswith(CODE_EXT) else r + '.py'


def cc_links(code, stems, erefs, cc_dir, jl=None, cache=None):
    """CATALOG-CC-CODE: adds the CC repo's code files to the code map (in place) as 'cc:<path>' nodes, with what they
    import and the files they name by path - in the CC repo, and across into the engine's tools - and the engine side's
    imports of CC modules and paths into the CC repo (erefs: the engine tools' cached refs), and the jobs that run a CC
    file; -> its part of how"""
    import posixpath
    t0 = time.time()
    rels = cc_files(cc_dir)
    skipped = [r for r in rels if SECRET_NAME.search(r.split('/')[-1])]
    key = {r: cc_key(r) for r in rels}
    for r in rels:
        code.setdefault(key[r], {})
    low = {r.lower(): r for r in rels}
    base = {}
    for r in rels:
        base.setdefault(r.split('/')[-1].lower(), []).append(r)

    def add(a, k, b):
        if a != b:
            code[a].setdefault(k, []).append(b)

    def in_cc(p):
        r = low.get(posixpath.normpath(p).lower()) if p else None
        return key[r] if r else None

    def path_to(ref, src_dir, from_cc):
        """the node a named path is, or None"""
        where, _, p = ref.partition('|')
        name = p.split('/')[-1]
        eng = name[:-3] if name.endswith('.py') and name[:-3] in stems else None
        if where == 'cc':
            return in_cc(p)
        if where == 'eng':
            return eng if from_cc else None                    # an engine tool's own tools/ paths are named_tools'
        if not from_cc:                                        # an engine tool: a bare name no tool has is a CC file
            return None if eng or '/' in p else in_cc(p)
        hit = (in_cc(src_dir + '/' + p) if src_dir else None) or in_cc(p)
        if hit:
            return hit
        if eng and p in (name, 'tools/' + name):
            return eng
        b = base.get(p.lower()) if '/' not in p else None
        return key[b[0]] if b and len(b) == 1 else None

    crefs, parsed = cached_refs(cc_dir, [r for r in rels if r not in skipped], cache)
    unparsed = []
    for r in rels:
        if r in skipped:
            continue
        got = crefs.get(r)
        if not got or got[1] is None:
            unparsed.append(r)
            continue
        me, d = key[r], posixpath.dirname(r)
        for m in got[1]:
            t = (in_cc(d + '/' + m + '.py') if d else None) or in_cc(m + '.py')
            t = t or (m if m in stems and '@engine' in got[3] else None)    # an engine tool, from a file that names the engine
            if t:
                add(me, 'imports', t)
                add(t, 'imported_by', me)
        for ref in got[3]:
            t = path_to(ref, d, True) if not ref.startswith('@') else None
            if t:
                add(me, 'runs', t)
                add(t, 'run_by', me)
    for f, got in (erefs or {}).items():                       # the engine side, across into the CC repo
        if got[1] is None:
            continue
        me = f[:-3]
        for m in got[1]:
            t = in_cc(m + '.py') if m not in stems and '@cc' in got[3] else None
            if t:
                add(me, 'imports', t)
                add(t, 'imported_by', me)
        for ref in got[3]:
            t = path_to(ref, '', False) if not ref.startswith('@') else None
            if t:
                add(me, 'runs', t)
                add(t, 'run_by', me)
    home_cc = os.path.normcase(os.path.abspath(cc_dir))
    for j in jl or []:                                         # a job that runs a CC file (site_jobs, from the CC folder)
        cwd = str(j.get('cwd') or '').replace('{HOME}', HOME).replace('\\', '/').rstrip('/')
        at_cc = bool(cwd) and os.path.normcase(os.path.abspath(cwd)) == home_cc
        argv = j.get('argv') if isinstance(j.get('argv'), list) and j.get('argv') else [j.get('argv') or j.get('cmd') or '']   # AUDIT-FIX (t_2612100919407dc281 F9 mirror): argv=[] falls back to cmd
        got = set()
        for a in argv:
            for ref in named_paths(str(a)):
                where, _, p = ref.partition('|')
                t = in_cc(p) if where == 'cc' or (where == '' and at_cc) else None
                if t:
                    got.add(t)
        for t in got:
            code[t].setdefault('run_by', []).append('job:' + str(j.get('name')))
    return {'cc_folder': tilde(cc_dir), 'cc_files': len(rels), 'cc_tests': sum(1 for r in rels if is_test(key[r])),
            'cc_skipped': skipped, 'cc_unparsed': unparsed, 'cc_parsed': parsed, 'cc_seconds': round(time.time() - t0, 2)}


def is_test(k):
    """a test: an engine test_*.py, a CC test_* file, or anything in the CC repo's tests/ folder (pure)"""
    b = k[3:] if k.startswith('cc:') else k
    return b.split('/')[-1].startswith('test_') or (k.startswith('cc:') and b.startswith('tests/'))


def code_links(folder=None, jl=None, cache=None, cc_dir=None, cc_cache=None):
    """CATALOG-CODE-LINKS: ({tool: {imports, imported_by, runs, run_by}}, how) for every tools/*.py of the folder
    (default the one this file sits in); a key with nothing in it is left out, run_by names a job as 'job:<name>'.
    cache: a json file of each file's refs by its content hash, so a rebuild parses only the files that changed (a cold
    parse of the 57 MB of tools/*.py took 27 s at low priority, 11-28). cc_dir: CATALOG-CC-CODE's second root, the CC
    repo, its files as 'cc:<path>' nodes (cc_cache: its own parse cache)"""
    t0 = time.time()
    folder = folder or CODE_DIR
    try:
        names = sorted(f for f in os.listdir(folder) if f.endswith('.py'))
    except OSError:
        names = []
    stems = {f[:-3] for f in names}
    code = {s: {} for s in stems}

    def add(a, key, b):
        code[a].setdefault(key, []).append(b)
    refs, parsed = cached_refs(folder, names, cache)
    bad = [f for f in names if f not in refs or refs[f][1] is None]
    for f in names:
        if f in refs and refs[f][1] is not None:
            me = f[:-3]
            for t in refs[f][1]:
                if t in stems and t != me:
                    add(me, 'imports', t)
                    add(t, 'imported_by', me)
            for t in refs[f][2]:
                if t in stems and t != me:
                    add(me, 'runs', t)
                    add(t, 'run_by', me)
    for job, ts in sorted(job_runs(jl, stems).items()):
        for t in ts:
            add(t, 'run_by', 'job:' + job)
    cc_how = cc_links(code, stems, refs, cc_dir, jl, cc_cache) if cc_dir else {}
    for d in code.values():
        for k in d:
            d[k] = sorted(set(d[k]))
    ni = sum(len(d.get('imports') or []) for d in code.values())
    nr = sum(len(d.get('run_by') or []) for d in code.values())     # tool -> tool by path, and job -> tool
    how = {'folder': tilde(folder), 'tools': len(stems), 'tests': sum(1 for s in stems if s.startswith('test_')),
           'unparsed': bad, 'links': ni + nr, 'import_links': ni, 'run_links': nr, 'parsed': parsed}
    if cc_dir:
        how.update(cc_how)
        how['cc_links'] = sum(1 for a, d in code.items() for k in ('imports', 'run_by') for b in d.get(k) or []
                              if a.startswith('cc:') or b.startswith('cc:'))
        how['cross_links'] = sum(1 for a, d in code.items() for k in ('imports', 'run_by') for b in d.get(k) or []
                                 if not b.startswith('job:') and a.startswith('cc:') != b.startswith('cc:'))
    how['seconds'] = round(time.time() - t0, 2)
    return {k: code[k] for k in sorted(code)}, how


def importers(code, tool, hops=CODE_HOPS):
    """[(hop, tool)]: what imports the tool, then what imports those, up to hops away (pure): what breaks if it changes"""
    seen, out, front = {tool}, [], [tool]
    for hop in range(1, hops + 1):
        nxt = []
        for cur in front:
            for b in (code.get(cur) or {}).get('imported_by') or []:
                if b not in seen:
                    seen.add(b); nxt.append(b); out.append((hop, b))
        front = nxt
        if not front:
            break
    return out


def pick_tool(code, word):
    """(tool, others): the tool a word names - 'state_io', 'state_io.py', 'tools/state_io.py', a full path - else the one
    tool that holds the word (a tool before a test); others are the near names when it is not one. CATALOG-CC-CODE: a
    CC file too - 'cc:agent_ctl', 'agent_ctl', 'opencode_run.ps1', 'tests/test_fleet', '~/B4L_CommandCenter/cc.py'; an
    engine tool wins a name both repos hold (code_lines then names the CC one)"""
    raw = str(word).strip().replace('\\', '/')
    lw = raw.lower()
    ccs = {k[3:].lower(): k for k in code if k.startswith('cc:')}       # 'agent_ctl', 'tests/test_fleet', 'x.ps1'
    j = lw.rfind('b4l_commandcenter/')
    if lw.startswith('cc:') or j >= 0:                                  # a CC name: only the CC files
        r = lw[3:] if lw.startswith('cc:') else lw[j + len('b4l_commandcenter/'):]
        r = r[:-3] if r.endswith('.py') else r
        if r in ccs:
            return ccs[r], []
        pool = {v for k, v in ccs.items() if r and r in k}
    else:
        w = lw.split('/')[-1]
        w = w[:-3] if w.endswith('.py') else w
        if w in code:
            return w, []
        r = lw[:-3] if lw.endswith('.py') else lw
        if r in ccs:
            return ccs[r], []
        by_base = [v for k, v in ccs.items() if k.split('/')[-1] == w]
        if len(by_base) == 1:
            return by_base[0], []
        pool = {k for k in code if not k.startswith('cc:') and w and w in k.lower()}    # node keys: a shared name stays twice
        pool |= {v for k, v in ccs.items() if w and w in k.split('/')[-1]}
    hits = sorted(pool)
    tools = [k for k in hits if not is_test(k)]
    if len(tools) == 1:
        return tools[0], []
    if not tools and len(hits) == 1:
        return hits[0], []
    return None, tools or hits


def code_file(k, cc_folder=None):
    """the file a code node is (pure): tools/x.py for an engine tool, <the CC folder>/<path> for a CC one"""
    if str(k).startswith('cc:'):
        return '%s/%s' % (str(cc_folder or '~/B4L_CommandCenter').rstrip('/'), cc_rel(k))
    return 'tools/%s.py' % k


def code_line(cat, tool):
    """the one CODE line --chain adds for a program that is a tools/*.py or a CC file"""
    code = cat.get('code') or {}
    d = code.get(tool)
    if d is None:
        return None
    up = importers(code, tool)
    tests = sum(1 for _, t in up if is_test(t))
    return ('CODE %s: imports %d, imported by %d directly, %d tools + %d tests within %d hops; runs %d, run by %d'
            ' - python tools/b4l_catalog.py --code %s' % (code_file(tool, (cat.get('code_how') or {}).get('cc_folder')),
                                                         len(d.get('imports') or []), len(d.get('imported_by') or []),
                                                         len(up) - tests, tests, CODE_HOPS, len(d.get('runs') or []),
                                                         len(d.get('run_by') or []), tool))


def code_lines(cat, word, hops=CODE_HOPS):
    """the --code answer as lines: what the tool imports, what imports it directly, and what imports it within hops (what
    breaks if it changes), tools and tests apart, with counts; then what it runs and what runs it by path"""
    code = cat.get('code') or {}
    has_cc = any(k.startswith('cc:') for k in code)
    tool, near = pick_tool(code, word)
    if not tool:
        return ['no tool in the catalog matches %r (built %s)%s%s' % (word, cat.get('built'),
                ('; near: ' + ', '.join(near[:20])) if near else '',
                '' if has_cc else '; this catalog holds no CC repo files yet: python tools/b4l_catalog.py --write')]
    d = code[tool]
    ccf = (cat.get('code_how') or {}).get('cc_folder')
    split = lambda xs: ([x for x in xs if not is_test(x)], [x for x in xs if is_test(x)])
    imps, by = d.get('imports') or [], d.get('imported_by') or []
    by_t, by_s = split(by)
    up = importers(code, tool, hops)
    up_t, up_s = split([t for _, t in up])
    out = ['TOOL %s%s | imports %d | imported by %d (%d tools, %d tests) | within %d hops %d (%d tools, %d tests) | '
           'runs %d | run by %d' % (code_file(tool, ccf), (' (%s)' % tool) if tool.startswith('cc:') else '', len(imps),
                                    len(by), len(by_t), len(by_s), hops, len(up), len(up_t), len(up_s),
                                    len(d.get('runs') or []), len(d.get('run_by') or []))]
    if has_cc:                     # CATALOG-CC-CODE: each list split by repo, so a cross-repo caller is never missed
        rb = d.get('run_by') or []
        two = lambda xs: '%d | %d' % (sum(1 for x in xs if not x.startswith(('cc:', 'job:'))), sum(1 for x in xs if x.startswith('cc:')))
        out.append('BY REPO (engine | CC): imports %s; imported by %s; within %d hops %s; runs %s; run by %s, jobs %d' % (
            two(imps), two(by), hops, two([t for _, t in up]), two(d.get('runs') or []), two(rb),
            sum(1 for x in rb if x.startswith('job:'))))
        is_cc = tool.startswith('cc:')
        twin = tool[3:] if is_cc else 'cc:' + tool                 # each repo's file names the other's of the same name
        if twin in code:
            out.append('ALSO %s of this name: %s - python tools/b4l_catalog.py --code %s' % (
                'an engine tool' if is_cc else 'a CC file', code_file(twin, ccf), twin))
    out += ['IMPORTS (%d): %s' % (len(imps), ', '.join(imps) or 'no other tool'),
           'IMPORTED BY directly (%d tools): %s' % (len(by_t), ', '.join(by_t) or 'no tool'),
           '  tests (%d): %s' % (len(by_s), ', '.join(by_s) or 'none'),
           'WHAT BREAKS IF IT CHANGES (imports it within %d hops): %d tools, %d tests' % (hops, len(up_t), len(up_s))]
    for h in range(1, hops + 1):
        at_t, at_s = split(sorted(t for hh, t in up if hh == h))
        if at_t or at_s:
            out.append('  hop %d: %d tools%s; %d tests' % (h, len(at_t), (': ' + ', '.join(at_t)) if at_t else '', len(at_s)))
    if up_s:
        out.append('TESTS TO RUN (%d): %s' % (len(up_s), ' '.join(code_file(t, ccf) for t in up_s)))
    # a path in a string is a run (a subprocess, a job) or a mention (a message, a file list, a test's plant): both break
    # when the file is renamed or moved, not every one when it changes (a sample of 8 on 11-28: 2 runs, 6 mentions)
    out.append('RUNS or names by path (%d): %s' % (len(d.get('runs') or []), ', '.join(d.get('runs') or []) or 'none'))
    out.append('RUN BY or named by path (%d; job: = a job in jobs.json runs it): %s' % (
        len(d.get('run_by') or []), ', '.join(d.get('run_by') or []) or 'nothing names it by path'))
    return out


def build(now=None, graph=None, mapd=None, jl=None, code_dir=None, cc_dir=None):
    """the catalog (pure given graph, map and jobs; it reads git for the main lines and the checkouts, and the tools
    folder's code for the code links). cc_dir: the CC repo's folder for the code links (a real build takes the cc
    system's home; a build on a planted code_dir only the cc_dir it is given)"""
    now = now or time.time()
    if graph is None:
        sys.path.insert(0, HERE)
        import system_graph as SG
        graph = SG.build()
    if mapd is None:
        try:
            mapd = json.load(open(MAP, encoding='utf-8'))
        except (OSError, ValueError):
            mapd = {'entries': []}
    if jl is None:
        try:
            jl = json.load(open(JOBS, encoding='utf-8')).get('jobs') or []
        except (OSError, ValueError):
            jl = []
    ents = mapd.get('entries') or []
    idx, systems = {}, []
    t_start = time.time()
    del UNREAD[:]
    say('graph and map read, %d systems to read' % len(moved_systems()))
    for s in moved_systems():                              # MOVED-HOMES: where each one now really is
        say('system %s' % s['id'])
        li = line_info(s)
        idx[s['id']] = index(li.get('files'))
        cks, seen = [], set()
        paths = [full(str(e.get('path') or '').replace('worktree:', '')) for e in ents
                 if e.get('kind') in ('project', 'worktree') and place_system(e) == s['id']]
        if s.get('home') and os.path.isdir(os.path.join(full(s['home']), '.git')):
            paths.insert(0, full(s['home']))
        for path in paths:
            real = os.path.normcase(os.path.realpath(path))       # MOVED-HOMES: the old path is a junction to the new one
            if real in seen or not os.path.isdir(path) or (s.get('repo') and full(s['repo']).endswith('.git') is False
                                                           and tilde(path) == s['repo']):
                continue
            seen.add(real)
            if time.time() - t_start > CHECKOUT_BUDGET_S:
                UNREAD.append((tilde(path), 'skipped: the checkouts passed their %d s budget' % CHECKOUT_BUDGET_S))
                continue
            c = checkout_state(path, li.get('tip'), li.get('tip_t'))
            if c:
                c['owner'] = next((e.get('owner') for e in ents if full(str(e.get('path') or '').replace('worktree:', '')) == path), None)
                cks.append(c)
        d = {k: s[k] for k in ('id', 'label', 'owner', 'what', 'repo', 'home', 'old_home') if s.get(k)}
        d['server'] = bool(s.get('server'))
        if s.get('parked'):
            d['parked'] = True          # a project kept whole to resume later: never cleaned, never a loose place
        if li.get('tip'):
            d['line'] = li['line']
            if li.get('tip_t') is not None:   # AUDIT-FIX (t_2612100919407dc281 F5): a tip with no tip_t omits newest_landing, never crashes (gmtime(None) is also wrong)
                d['newest_landing'] = time.strftime('%Y-%m-%d %H:%MZ', time.gmtime(li['tip_t']))
            d['files'] = len(li.get('files') or [])
        d['checkouts'] = sorted(cks, key=lambda c: (not c.get('stale'), c['path']))
        systems.append(d)
    say('checkouts read in %.0f s, %d unread' % (time.time() - t_start, len(UNREAD)))
    sy = (graph or {}).get('systems') or {}
    feeds_paths = []
    for e in ents:
        if e.get('kind') == 'feeds':
            feeds_paths = [x.get('path') or '' for x in e.get('edges') or []]
    nodes = sy.get('nodes') or []
    by = {n['id']: n for n in nodes}
    reads, read_by, writes, run_by = {}, {}, {}, {}
    for e in sy.get('edges') or []:
        lab = e.get('label') or ''
        if lab in ('writes', 'wrote'):
            writes.setdefault(e['t'], []).append(e['s'])
        elif lab == 'runs':
            run_by.setdefault(e['t'], []).append(e['s'])
        else:
            reads.setdefault(e['s'], []).append(e['t'])
            read_by.setdefault(e['t'], []).append(e['s'])
    jobs = {str(j.get('name')): j for j in jl}
    owner_of = {s['id']: s['owner'] for s in SYSTEMS}
    parts = []
    for n in nodes:
        sid = PART_SYSTEM.get(n.get('group'))
        p = {'id': n['id'], 'name': n.get('label'), 'kind': n.get('kind'), 'system': sid, 'state': n.get('state'),
             'what': n.get('what') or n.get('sub') or '', 'file': part_file(n, idx, feeds_paths)}
        for key, src in (('reads', reads), ('read_by', read_by), ('written_by', writes), ('run_by', run_by)):
            if src.get(n['id']):
                p[key] = [str((by.get(i) or {}).get('label') or i) for i in src[n['id']]]
        if n.get('kind') == 'job':
            j = jobs.get(str(n.get('label'))) or {}
            p['owner'] = j.get('owner')
            p['folder'] = tilde(str(j.get('cwd') or '').replace('{HOME}', HOME)) or '~'
            p['on'] = j.get('enabled', True) is not False
        else:
            p['owner'] = owner_of.get(sid)
        parts.append(p)
    places, loose = [], []
    for e in ents:
        if e.get('kind') in ('port', 'job', 'feeds', 'session'):
            continue
        sid = place_system(e)
        pl = {'path': str(e.get('path') or '').replace('worktree:', ''), 'kind': e.get('kind'), 'owner': e.get('owner'),
              'system': sid, 'note': str(e.get('note') or '')[:120], 'gb': round(float(e.get('own_gb') or 0), 2)}
        # GONE-NOT-LOOSE (engine 11-27): map.json is a pass of site's mapper, hours old; a place deleted since (~/lanes, a 10-21
        # leftover removed at 2:5x AM local) is not clutter to move - it is listed only while it is still on disk
        if pl['path'].startswith(('~', 'C:', '/')) and not os.path.exists(full(pl['path'])):
            continue
        places.append(pl)
        if sid is None and not str(e.get('owner') or '').startswith(('system', 'retired')):
            loose.append(pl)
    stale = [dict(c, system=s['id']) for s in systems for c in s['checkouts'] if c.get('stale')]
    # CATALOG-CHAIN (engine 11-28 2:xx AM local; the admin: "the map is for you ... could you use this map?"): every link
    # between two parts is kept as [from id, to id, how], so an agent walks the whole chain before it changes a part
    links = [flow_link(e) for e in sy.get('edges') or [] if e.get('s') in by and e.get('t') in by]
    # CATALOG-CODE-LINKS: how the tools depend on each other (the real folder keeps its parse cache beside the catalog);
    # CATALOG-CC-CODE: and the CC repo's files, from the cc system's home (where MOVED-HOMES says it now is)
    if code_dir is None and cc_dir is None:
        cc_dir = full(next((s.get('home') for s in moved_systems() if s['id'] == 'cc'), '') or '')
        cc_dir = cc_dir if cc_dir and os.path.isdir(cc_dir) else None
    say('parts and places done; code links next')
    code, code_how = code_links(code_dir, jl, cache=None if code_dir else CODE_CACHE, cc_dir=cc_dir,
                                cc_cache=None if code_dir else CC_CACHE)
    return {'schema': SCHEMA, 'built': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now)),
            'how': 'tools/b4l_catalog.py from the main lines (git), C:/B4L/map.json, ~/B4L/jobs/jobs.json, the Map '
                   '(tools/system_graph.py) and the code of the engine tools and the CC repo (ast); never edited by hand',
            'counts': {'systems': len(systems), 'parts': len(parts), 'links': len(links), 'places': len(places), 'loose': len(loose),
                       'stale_checkouts': len(stale), 'code_tools': code_how['tools'], 'code_links': code_how['links'],
                       'code_cc_files': code_how.get('cc_files', 0)},
            'systems': systems, 'stale_checkouts': stale, 'parts': parts, 'links': links, 'places': places, 'loose': loose,
            'code_how': code_how, 'code': code, 'unread': [{'path': p, 'why': w} for p, w in UNREAD]}


def git_ok(repo, *args, timeout=GIT_TIMEOUT_S):
    """True when a git command on a repo exits 0 (a read like merge-base --is-ancestor)"""
    r = full(repo)
    try:
        return subprocess.run(git_argv(r, *args), capture_output=True, timeout=timeout,
                              stdin=subprocess.DEVNULL, env=GIT_ENV).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def refresh_decision(branch, line, dirty, inside):
    """FRESH-CHECKOUTS: 'ff' when a home checkout can move to its main line's tip losing nothing - it is on the line's own
    branch, has no uncommitted file, and its head is inside the tip; else the reason it stays as it is"""
    if not line:
        return 'no main line'
    if branch != line:
        return "on %s, not %s: switching a branch is its owner's call" % (branch, line)
    if dirty:
        return '%d uncommitted file(s)' % dirty
    if not inside:
        return 'it holds commits the main line lacks'
    return 'ff'


def refresh(log=print, systems=None):
    """FRESH-CHECKOUTS (engine 11-27; research: no tool keeps a main checkout current after a merge - build it): each
    system's home checkout that is a separate checkout of its repo moves to its main line's tip when refresh_decision says
    'ff' (a fast-forward: no merge, no switch, nothing lost). The engine's home is the live tree the lander keeps: never
    touched here. -> [(system, what happened)]"""
    out = []
    for s in systems or moved_systems():
        repo, home, line = s.get('repo'), s.get('home'), s.get('line')
        if not (repo and home and line) or s['id'] == 'engine':
            continue
        h, r = full(home), full(repo)
        if not os.path.exists(os.path.join(h, '.git')) or os.path.normcase(os.path.abspath(h)) == os.path.normcase(os.path.abspath(r)):
            continue                                          # the home is the repo itself: nothing to bring in (a .git file: a linked worktree or a submodule, still a checkout)
        tip = git(repo, 'rev-parse', line).strip()
        if not tip:
            continue
        branch = git(home, 'rev-parse', '--abbrev-ref', 'HEAD').strip()
        if not git_ok(home, 'status', '--porcelain'):   # AUDIT-FIX (t_2612100919407dc281 F11/F16): git() reads '' on error/timeout exactly like a clean tree - never fast-forward on an unread status
            out.append((s['id'], 'stays: git status could not be read (error or timeout)'))
            continue
        dirty = len([x for x in git(home, 'status', '--porcelain').splitlines() if x.strip()])
        git(home, 'fetch', '-q', r, line)                     # the tip's objects only; the working tree is untouched
        inside = git_ok(home, 'merge-base', '--is-ancestor', 'HEAD', 'FETCH_HEAD')
        d = refresh_decision(branch, line, dirty, inside)
        head = git(home, 'rev-parse', 'HEAD').strip()
        if d != 'ff':
            out.append((s['id'], 'stays: ' + d))
        elif head == tip:
            out.append((s['id'], 'current at %s' % tip[:9]))
        else:
            git(home, 'merge', '-q', '--ff-only', 'FETCH_HEAD')
            new = git(home, 'rev-parse', 'HEAD').strip()
            out.append((s['id'], ('moved %s -> %s' % (head[:9], new[:9])) if new == tip else 'the fast-forward did not take'))
    for sid, what in out:
        log('REFRESH %s: %s' % (sid, what))
    return out


def write(cat, path=OUT):
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(cat, f, ensure_ascii=False, indent=1)
    _safe_replace(tmp, path)
    return path


GUIDES = os.path.join(B4L, 'guides')


def guide(cat, sid, top=12):
    """AGENTS-GUIDE (engine 11-27, ONE-PLACE-NEXT (c)): one system's guide for any agent, generated from the catalog -
    where its code really is, the checkouts never to read, its most-linked parts with their files, and every other
    system in one line. Written to C:/B4L/guides/<system>.md (never into a repo: a regenerated tracked file would leave
    the live checkout dirty, and one uncommitted file stops every landing); each repo's AGENTS.md points here."""
    s = next((x for x in cat.get('systems') or [] if x['id'] == sid), None)
    if not s:
        return ''
    L = ['# %s - guide for agents (generated %s from C:/B4L/catalog.json by tools/b4l_catalog.py; never edit by hand)' % (
        s['label'], cat.get('built')), '', (s.get('what') or ''), '', '## Where its code is']   # AUDIT-FIX (t_2612100919407dc281 F7): what=None (null in catalog.json) is an empty description, not a join crash
    if s.get('line'):
        L.append('- Main line: %s, branch %s (newest landing %s). Build on a branch from it, in your own worktree.'
                 % (s.get('repo'), s['line'], s.get('newest_landing') or '-'))
    elif s.get('repo'):
        L.append('- Code: %s' % s['repo'])
    elif s.get('server'):
        L.append('- Code: the server (nothing of it is on the laptop)')
    if s.get('home'):
        L.append('- Home folder: %s%s' % (s['home'], ' (the LIVE checkout the jobs and the lander run from: never build in it)'
                                          if sid == 'engine' else ''))
    stale = [c for c in s.get('checkouts') or [] if c.get('stale')]
    L.append('- Checkouts behind the main line - never read code from them: ' + (
        '; '.join('%s (%s d)' % (c['path'], c.get('lags_days')) for c in stale) if stale else 'none'))
    L += ['', '## Find anything first',
          '- `python ~/Desktop/bull4life_engine_v9/tools/b4l_catalog.py --find <word>`: any part of any system, its file, its '
          'writer, its job and its owner, in 0.1 s. The hub tool `where` answers the same. Never search the disk first.']
    parts = [p for p in cat.get('parts') or [] if p.get('system') == sid]
    if parts:
        deg = lambda p: sum(len(p.get(k) or []) for k in ('reads', 'read_by', 'written_by', 'run_by'))
        L += ['', '## Its most-linked parts (%d in all)' % len(parts)]
        for p in sorted(parts, key=lambda p: -deg(p))[:top]:
            L.append('- %s %s - %s - %s' % (p['kind'], p['name'], p['file'], str(p.get('what') or '')[:110]))
    L += ['', '## The other systems']
    for o in cat.get('systems') or []:
        if o['id'] != sid:
            L.append('- %s: %s - code %s%s - owner %s' % (o['id'], o['label'], o.get('repo') or ('the server' if o.get('server') else '-'),
                                                         (' ' + o['line']) if o.get('line') else '', o.get('owner') or '-'))
    L += ['', '## Rules', '- ~/B4L_rules/B4L_RULES.md, read at every session start. Your own folder: ~/B4L/agents/<you>.']
    return '\n'.join(L) + '\n'


def write_guides(cat, folder=GUIDES):
    """a guide per system that has code or a home, written whole or not at all; -> the systems written"""
    os.makedirs(folder, exist_ok=True)
    done = []
    for s in cat.get('systems') or []:
        if not (s.get('repo') or s.get('home')) or s['id'] in ('admin', 'installed'):
            continue
        text = guide(cat, s['id'])
        p = os.path.join(folder, s['id'] + '.md')
        tmp = p + '.tmp'
        with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
        _safe_replace(tmp, p)
        done.append(s['id'])
    return done


def load(path=OUT):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def find(cat, word, limit=25):
    """lines for every system, part and place that matches (name, what, file, path), systems first"""
    w = str(word).strip().lower()
    if not w:
        return []                                          # no word: no match (every string holds '')
    out = []
    for s in cat.get('systems') or []:
        if w in (s['id'] + ' ' + s['label'] + ' ' + (s.get('what') or '') + ' ' + str(s.get('home') or '')).lower():
            ck = '; '.join('%s %s%s' % (c['path'], c.get('branch'), ' STALE %s d behind' % c['lags_days'] if c.get('stale') else '')
                           for c in s.get('checkouts') or [])
            out.append('SYSTEM %s | %s | code: %s %s (newest %s) | home %s | owner %s%s' % (
                s['id'], s['label'], s.get('repo') or 'the server', s.get('line') or '', s.get('newest_landing') or '-',
                s.get('home') or '-', s.get('owner'), (' | checkouts: ' + ck) if ck else ''))
    for p in cat.get('parts') or []:
        if w in (str(p['name']) + ' ' + str(p.get('what') or '') + ' ' + str(p.get('file') or '')).lower():
            extra = ''.join(' | %s %s' % (k.replace('_', ' '), p[k] if isinstance(p[k], str) else ', '.join(p[k][:4]))
                            for k in ('written_by', 'run_by', 'reads', 'read_by') if p.get(k))
            out.append('%s %s | %s | %s | %s%s' % (p['kind'], p['name'], p.get('state'), p.get('file') or '-',
                                                  (p.get('what') or '')[:90], extra))
    for pl in cat.get('places') or []:
        # AUDIT-FIX (t_2612100919407dc281 F1/F6/F12/F13/F17): a missing/None note is an empty note, in search and in output alike
        if w in (pl['path'] + ' ' + (pl.get('note') or '')).lower():
            out.append('PLACE %s | %s | system %s | owner %s | %s' % (pl['path'], pl['kind'], pl['system'] or 'none (loose)',
                                                                      pl['owner'], (pl.get('note') or '')[:70]))
    return out[:limit]


# the Map draws a reader's edge from the reader to what it reads (a screen 'asks' a route, a screen 'calls' a feed, a feed
# 'reads' a file); a chain walks the way the DATA goes, so those three are turned round and named for the giver
FLOW_WORD = {'runs': 'runs', 'writes': 'writes', 'wrote': 'wrote', 'reads': 'is read by', 'asks': 'answers', 'calls': 'feeds'}


def flow_link(e):
    """[from id, to id, how] in the direction the data flows (pure)"""
    lab = e.get('label') or 'reads'
    if lab in ('reads', 'asks', 'calls'):
        return [e['t'], e['s'], FLOW_WORD[lab]]
    return [e['s'], e['t'], FLOW_WORD.get(lab, lab)]


def pick_part(cat, word):
    """the part a word names: an exact name or id first, then a name, then a file path that holds the word"""
    w = str(word).strip().lower()
    if not w:                                                   # an empty word names no part ('' in x is always True)
        return None
    P = cat.get('parts') or []
    for test in (lambda p: w in (str(p['name']).lower(), str(p['id']).lower()),
                 lambda p: w in str(p['name']).lower(),
                 lambda p: w in str(p.get('file') or '').lower()):
        hit = next((p for p in P if test(p)), None)
        if hit:
            return hit
    return None


def chain(cat, word, depth=6):
    """CATALOG-CHAIN: the part a word names and its whole chain, as (part, up, down). up: [(hops, part, how)] - what
    feeds it (its writer, the job that runs the writer, what that reads...); down: what reads or shows it, hop by hop,
    i.e. what breaks if it changes. Pure on the catalog; None when no part matches."""
    p = pick_part(cat, word)
    if not p:
        return None
    by = {x['id']: x for x in cat.get('parts') or []}
    L = cat.get('links') or []
    def walk(start, forward):
        seen, out, front = {start}, [], [start]
        for hop in range(1, depth + 1):
            nxt = []
            for cur in front:
                for s_, t_, how in L:
                    a, b = (s_, t_) if forward else (t_, s_)
                    if a == cur and b not in seen and b in by:
                        seen.add(b); nxt.append(b); out.append((hop, by[b], how))
            front = nxt
            if not front:
                break
        return out
    return p, walk(p['id'], False), walk(p['id'], True)


def chain_lines(cat, word, depth=6):
    """the --chain answer as lines"""
    got = chain(cat, word, depth)
    if not got:
        return ['no part in the catalog matches %r (built %s); try --find %s' % (word, cat.get('built'), word)]
    p, up, down = got
    def one(x):
        on = '' if x.get('on', True) else ', OFF'
        return '%s %s (%s%s, %s) %s' % (x['kind'], x['name'], x.get('system') or '-', on, x.get('state'), x.get('file'))
    out = ['PART ' + one(p) + ' | owner ' + str(p.get('owner')), 'WHAT ' + str(p.get('what') or '')[:160],
           'UPSTREAM (what feeds it, nearest first): %d' % len(up)]
    out += ['  %d  %s  [%s]' % (h, one(x), how) for h, x, how in up] or ['  nothing feeds it on the map']
    out.append('DOWNSTREAM (what reads or shows it: what breaks if it changes): %d' % len(down))
    out += ['  %d  %s  [%s]' % (h, one(x), how) for h, x, how in down] or ['  nothing reads it on the map']
    bad = [x for x in [p] + [y for _, y, _ in up + down] if x.get('state') in ('fail', 'stale')]     # the part itself too
    if bad:
        out.append('RED ON THE CHAIN: ' + '; '.join('%s %s (%s)' % (x['kind'], x['name'], x['state']) for x in bad))
    m = re.match(r'engine:tools/(\w+)\.py$', str(p.get('file') or ''))
    mc = re.match(r'cc:(.+)$', str(p.get('file') or ''))     # CATALOG-CC-CODE: a CC program ('cc:cc_health.py') too
    cl = code_line(cat, m.group(1) if m else cc_key(mc.group(1))) if (m or mc) else None   # CATALOG-CODE-LINKS: a program is code too
    if cl:
        out.append(cl)
    return out


def selftest():
    fails = []

    def ok(c, what):
        print(('ok   ' if c else 'FAIL ') + what)
        if not c:
            fails.append(what)
    _mv = os.path.join(tempfile.mkdtemp(), 'moves.jsonl')
    with open(_mv, 'w', encoding='utf-8') as _f:
        _f.write(json.dumps({'from': full('~/B4L_Android/b4l-seat'), 'to': 'C:/B4L/projects/phone/b4l-seat', 'link': True}) + chr(10))
    _ms = {s['id']: s for s in moved_systems(path=_mv)}
    ok(_ms['phone']['home'] == 'C:/B4L/projects/phone/b4l-seat' and _ms['phone']['repo'] == 'C:/B4L/projects/phone/b4l-seat'
       and _ms['phone']['old_home'] == '~/B4L_Android/b4l-seat' and _ms['engine']['home'] == '~/Desktop/bull4life_engine_v9'
       and SYSTEMS[[s['id'] for s in SYSTEMS].index('phone')]['home'] == '~/B4L_Android/b4l-seat',
       'MOVED-HOMES: a moved system reads its new home and repo, keeps the old path as old_home; others and SYSTEMS stay')
    ok(place_system({'path': '~/Desktop/new assets/x', 'owner': 'admin'}) == 'admin' and place_system({'path': '~/B4L_Qwen/router4'}) == 'fleet'
       and place_system({'path': '~/.b4l_pair_verdict', 'owner': 'engine'}) == 'engine' and place_system({'path': '~/.x', 'owner': 'nous1'}) == 'agents'
       and place_system({'path': '~/.y', 'owner': 'retired: a user'}) is None and place_system({'path': '~/.z', 'owner': None}) is None,
       'CATALOG-FAMILIES: a folder family has its system; a known owner places the rest; only no owner (or a retired one) is loose')
    ok(place_system({'path': '~/B4L_apps/b4l-engine-app'}) == 'engine_app' and place_system({'path': '~/B4L_apps/b4l-suite'}) == 'app',
       'a separate repo under the app folder is its own system, never a stale copy of the app')
    ok(place_system({'path': 'C:/B4L/projects/pex/pex_app'}) == 'pex' and place_system({'path': 'C:/B4L/projects/engine'}) == 'engine',
       'a project moved under C:/B4L/projects belongs to its system there')
    ok(tilde(os.path.join(HOME, 'B4L', 'x')) == '~/B4L/x' and os.path.normpath(full('~/B4L')) == os.path.normpath(os.path.join(HOME, 'B4L')),
       'paths go to ~ form and back')
    ok(place_system({'path': '~/Desktop/bull4life_engine_v9/tools'}) == 'engine' and place_system({'path': '~/B4L_apps/b4l-build'}) == 'app'
       and place_system({'path': 'worktree:~/B4L/agents/nous1/workspace/x', 'repo': '~/B4L_apps/b4l-suite'}) == 'app'
       and place_system({'path': '~/Desktop/xxxxx_FLEET'}) is None and place_system({'path': '~/B4L/agents/mira'}) == 'agents',
       'a place belongs to the folder it sits in, a worktree to its repo, a Desktop leftover to none (loose)')
    idx = index(['apps/ui/src/routes/cc/BoardScreen.svelte', 'apps/ui/src/lib/cc/board.ts', 'apps/ui/src/lib/Board.test.ts',
                 'apps/ui/src/routes/LocalAiScreen.svelte', 'apps/cc/src/b4l_cc/feeds.py'])
    n = {'group': 'y_app_cc', 'label': 'Board', 'kind': 'screen', 'info': {}}
    ok(part_file(n, {'app': idx}, []) == 'app:apps/ui/src/routes/cc/BoardScreen.svelte'
       and part_file(dict(n, label='LocalAi'), {'app': idx}, []) == 'app:apps/ui/src/routes/LocalAiScreen.svelte',
       "a screen is found by its own <Name>Screen.svelte on the app's main line, never its test")
    ok(part_file({'group': 'y_local', 'id': 'y:l:1', 'label': 'x', 'info': {}}, {}, ['', os.path.join(HOME, 'B4L', 'f.json')])
       == 'laptop:~/B4L/f.json', "a file this page reads is found by the laptop map's own path for it")
    ok(part_file({'group': 'y_p_engine', 'label': 'x.py', 'info': {'where': 'tools/x.py'}}, {}, []) == 'engine:tools/x.py'
       and part_file({'group': 'y_jobs', 'label': 'keep', 'info': {}}, {}, []) == 'jobs:~/B4L/jobs/jobs.json#keep',
       'a program is named by its repo and path, a job by jobs.json')
    g = {'systems': {'nodes': [{'id': 'y:j:a', 'label': 'a', 'group': 'y_jobs', 'kind': 'job', 'state': 'ok', 'info': {}},
                               {'id': 'y:p:tools/x.py', 'label': 'x.py', 'group': 'y_p_engine', 'kind': 'program', 'state': 'ok',
                                'info': {'where': 'tools/x.py'}, 'what': 'makes x'},
                               {'id': 'y:d:engine/current/data/x.json', 'label': 'x.json', 'group': 'y_hubdata', 'kind': 'file',
                                'state': 'ok', 'info': {'where': 'engine/current/data/x.json'}}],
                     'edges': [{'s': 'y:j:a', 't': 'y:p:tools/x.py', 'label': 'runs'},
                               {'s': 'y:p:tools/x.py', 't': 'y:d:engine/current/data/x.json', 'label': 'writes'}]}}
    # CATALOG-CODE-LINKS plants: five fake tools and a test in a temp folder (an import, a from-import inside a function,
    # importlib, a subprocess path, an os.path.join path, a docstring and another folder's tools/ that are no link)
    cd = tempfile.mkdtemp(prefix='b4l_code_')
    plants = {'alpha.py': 'import os\nimport beta\n',
              'beta.py': '"""names tools/delta.py only in its docstring"""\ndef f():\n    from gamma import thing\n    return thing\n',
              'gamma.py': 'import subprocess, sys\nthing = 1\ndef go():\n    subprocess.run([sys.executable, "tools/delta.py", "--write"])\n',
              'delta.py': 'import os\nHERE = "."\nA = os.path.join(HERE, "alpha.py")\nB = "C:/B4L/agents/site/tools/beta.py"\n',
              'x.py': 'from tools import alpha\n',
              'test_alpha.py': 'import importlib\nalpha = importlib.import_module("alpha")\n',
              'broken.py': 'def (:\n'}
    for fn, src in plants.items():
        with open(os.path.join(cd, fn), 'w', encoding='utf-8') as fh:
            fh.write(src)
    jl = [{'name': 'a', 'owner': 'engine', 'cwd': '{HOME}/Desktop/bull4life_engine_v9'},
          {'name': 'j_gamma', 'argv': ['{PY}', '-X', 'utf8', 'tools/gamma.py'], 'cwd': '{HOME}\\Desktop\\bull4life_engine_v9'},
          {'name': 'j_other', 'argv': "['{PY}', 'tools/gamma.py']", 'cwd': 'C:\\B4L\\tools'},
          {'name': 'j_abs', 'argv': ['{PY}', 'C:/Users/x/Desktop/bull4life_engine_v9/tools/delta.py'], 'cwd': None}]
    here = tempfile.mkdtemp(prefix='b4l_loose_').replace(os.sep, '/')     # a real folder no system holds (sealed: never the real Desktop)
    c = build(now=1, graph=g, mapd={'entries': [{'path': here, 'kind': 'folder', 'owner': None},
                                                {'path': here + '_gone', 'kind': 'folder', 'owner': None}]},
              jl=jl, code_dir=cd)
    K = c['code']
    ok(K['alpha'].get('imports') == ['beta'] and K['beta'].get('imports') == ['gamma'] and K['x'].get('imports') == ['alpha']
       and K['test_alpha'].get('imports') == ['alpha'] and 'imports' not in K['gamma'] and 'imports' not in K['delta'],
       'CATALOG-CODE-LINKS: import x, from x import y inside a function, from tools import x and importlib each make an import;'
       ' the standard library never does')
    ok(K['gamma'].get('imported_by') == ['beta'] and K['beta'].get('imported_by') == ['alpha']
       and K['alpha'].get('imported_by') == ['test_alpha', 'x'] and 'imported_by' not in K['x'],
       'CATALOG-CODE-LINKS: imported_by is the other side of every import')
    ok(K['gamma'].get('runs') == ['delta'] and K['delta'].get('runs') == ['alpha'] and 'runs' not in K['beta']
       and K['delta'].get('run_by') == ['gamma', 'job:j_abs'] and K['gamma'].get('run_by') == ['job:j_gamma']
       and K['alpha'].get('run_by') == ['delta'] and 'run_by' not in K['beta'],
       'CATALOG-CODE-LINKS: a subprocess path, an os.path.join name and an engine job run a tool; a docstring, another '
       "folder's tools/ and a relative path from another folder's job do not")
    ok(c['code_how']['unparsed'] == ['broken.py'] and c['code_how']['tools'] == 7 and c['code_how']['tests'] == 1
       and c['counts']['code_links'] == 8 and c['counts']['code_tools'] == 7,
       'CATALOG-CODE-LINKS: counts.code_links counts 4 imports and 4 runs; a file that does not parse is named, not guessed')
    ok(importers(K, 'gamma') == [(1, 'beta'), (2, 'alpha'), (3, 'test_alpha'), (3, 'x')] and importers(K, 'gamma', 1) == [(1, 'beta')]
       and importers(K, 'x') == [],
       'CATALOG-CODE-LINKS: what breaks walks the importers hop by hop (gamma <- beta <- alpha <- x, test_alpha)')
    cl = code_lines(c, 'tools/gamma.py')
    ok(cl[0].startswith('TOOL tools/gamma.py | imports 0 | imported by 1 (1 tools, 0 tests) | within 4 hops 4 (3 tools, 1 tests)')
       and 'IMPORTED BY directly (1 tools): beta' in cl and '  hop 2: 1 tools: alpha; 0 tests' in cl
       and '  hop 3: 1 tools: x; 1 tests' in cl and 'TESTS TO RUN (1): tools/test_alpha.py' in cl
       and any(x.startswith('RUN BY or named by path (1; ') and x.endswith(': job:j_gamma') for x in cl)
       and code_lines(c, 'alph')[0].startswith('TOOL tools/alpha.py')
       and code_lines(c, 'zzz')[0].startswith('no tool in the catalog matches'),
       '--code walks two hops and more: direct importers, each hop, the tests to run, what runs it')
    ok(any(x.startswith('CODE tools/x.py: imports 1, imported by 0 directly') for x in chain_lines(c, 'x.py'))
       and not any(x.startswith('CODE ') for x in chain_lines(c, 'x.json')),
       '--chain adds a CODE line for a program that is a tools/*.py, never for a file')
    ok(named_tools('python -X utf8 tools/beta.py --x', {'beta'}) == {'beta'} and named_tools('%s/tools/beta.py', {'beta'}) == {'beta'}
       and named_tools('C:\\B4L\\tools\\beta.py', {'beta'}) == set() and named_tools('mytools/beta.py', {'beta'}) == set()
       and named_tools('beta.py', {'beta'}, rel_ok=False) == set() and named_tools('beta.py', None) == {'beta'},
       'named_tools: a relative or engine tools/ path and a bare x.py; never another tools/ folder')
    cache = os.path.join(cd, 'cache.json')
    k1, h1 = code_links(cd, jl, cache=cache)
    k2, h2 = code_links(cd, jl, cache=cache)
    with open(os.path.join(cd, 'beta.py'), 'w', encoding='utf-8') as fh:
        fh.write('X = 1\n')
    k3, h3 = code_links(cd, jl, cache=cache)
    ok(h1['parsed'] == 7 and h2['parsed'] == 0 and k2 == k1 == K and h3['parsed'] == 1 and 'imported_by' not in k3['gamma'],
       'CATALOG-CODE-LINKS cache: a second build parses nothing and answers the same; a changed file is parsed again')
    import shutil
    shutil.rmtree(cd, ignore_errors=True)
    # CATALOG-CC-CODE plants: a temp pair of roots - engine tools (one imported by a CC module, one that imports a CC module
    # back after putting the CC folder on its path) and a CC repo (a module importing an engine tool, a .ps1, a .cmd, a
    # UTF-16 .ps1, a test, a key-named file that is never read, a _bak copy that is no file of the repo)
    ecd, ccd = tempfile.mkdtemp(prefix='b4l_eng_'), tempfile.mkdtemp(prefix='b4l_cc_')
    eplants = {'eng_tool.py': 'X = 1\n', 'twin.py': 'X = 1\n',
               'eng_back.py': 'import subprocess, sys\nsys.path.insert(0, r"C:\\Users\\x\\B4L_CommandCenter")\nimport cc_helper\n'
                              'subprocess.run(["powershell", "-File", r"C:\\Users\\x\\B4L_CommandCenter\\run_it.ps1"])\n',
               'eng_plain.py': 'import cc_helper\nW = "wake.cmd"\n'}
    cplants = {'cc_mod.py': 'import os, sys\nsys.path.insert(0, os.path.join(os.path.expanduser("~"), "Desktop", '
                            '"bull4life_engine_v9", "tools"))\nimport eng_tool\nimport cc_helper\n',
               'cc_helper.py': 'X = 1\n', 'cc_noeng.py': 'import eng_tool\n', 'twin.py': 'Y = 2\n',
               'run_it.ps1': '# run_it.ps1 -Agent x   (a usage line names cc_noeng.py: no run)\n<#\n  cc_noeng.py in a block\n#>\n'
                             '$py = Join-Path $PSScriptRoot "cc_mod.py"\n'
                             '& python "$env:USERPROFILE\\B4L_CommandCenter\\cc_helper.py" --x\n'
                             '& python "$HOME\\Desktop\\bull4life_engine_v9\\tools\\eng_tool.py"\n'
                             '& python "C:\\B4L\\tools\\cc_noeng.py"\n$m = $p.CommandLine -match "run_it\\.ps1"\n',
               'wake.cmd': '@echo off\r\nREM cc_noeng.py only in a remark\r\npython "%~dp0cc_helper.py" %*\r\n',
               'tests/test_cc_mod.py': 'import cc_mod\n', 'vault_put.py': 'import cc_helper\n', '_bak/old.py': 'import cc_helper\n'}
    for root, pl in ((ecd, eplants), (ccd, cplants)):
        for fn, src in pl.items():
            os.makedirs(os.path.dirname(os.path.join(root, fn)), exist_ok=True)
            with open(os.path.join(root, fn), 'w', encoding='utf-8', newline='') as fh:
                fh.write(src)
    with open(os.path.join(ccd, 'u16.ps1'), 'wb') as fh:
        fh.write('\ufeff& python "$PSScriptRoot\\cc_helper.py"\r\n'.encode('utf-16-le'))
    cjl = [{'name': 'j_cc', 'argv': ['{PY}', '-X', 'utf8', 'cc_mod.py', 'keep'], 'cwd': ccd},
           {'name': 'j_ps', 'argv': ['powershell', '-File', '{HOME}\\B4L_CommandCenter\\run_it.ps1'], 'cwd': None},
           {'name': 'j_else', 'argv': ['{PY}', 'cc_mod.py'], 'cwd': 'C:\\B4L\\tools'}]
    ccache = os.path.join(ecd, 'cc_cache.json')
    CK, ch = code_links(ecd, cjl, cc_dir=ccd, cc_cache=ccache)
    ok(CK.get('cc:cc_mod', {}).get('imports') == ['cc:cc_helper', 'eng_tool'] and CK['eng_tool'].get('imported_by') == ['cc:cc_mod']
       and 'imports' not in CK.get('cc:cc_noeng', {'imports': 1}) and CK.get('cc:tests/test_cc_mod', {}).get('imports') == ['cc:cc_mod'],
       'CATALOG-CC-CODE: a CC module links to the CC module and the engine tool it imports (the engine one only from a file'
       ' that names the engine folder); a CC test to the module it imports')
    ok(CK.get('cc:cc_helper', {}).get('imported_by') == ['cc:cc_mod', 'eng_back'] and CK.get('eng_back', {}).get('imports') == ['cc:cc_helper']
       and 'imports' not in CK['eng_plain'] and CK.get('cc:vault_put') == {} and 'cc:_bak/old' not in CK,
       'CATALOG-CC-CODE: an engine tool that puts the CC folder on its path imports a CC module back; one that does not, a'
       ' key-named file (never read) and a _bak copy import nothing')
    ok(CK.get('cc:run_it.ps1', {}).get('runs') == ['cc:cc_helper', 'cc:cc_mod', 'eng_tool']
       and CK['cc:run_it.ps1'].get('run_by') == ['eng_back', 'job:j_ps'] and CK['eng_tool'].get('run_by') == ['cc:run_it.ps1']
       and CK.get('cc:wake.cmd', {}).get('runs') == ['cc:cc_helper'] and CK['cc:wake.cmd'].get('run_by') == ['eng_plain']
       and CK.get('cc:u16.ps1', {}).get('runs') == ['cc:cc_helper'] and CK['cc:cc_mod'].get('run_by') == ['cc:run_it.ps1', 'job:j_cc']
       and CK['cc:cc_helper'].get('run_by') == ['cc:run_it.ps1', 'cc:u16.ps1', 'cc:wake.cmd'] and 'run_by' not in CK.get('cc:cc_noeng', {}),
       'CATALOG-CC-CODE: a .ps1 and a .cmd run what they name ($PSScriptRoot, %~dp0, a B4L_CommandCenter path, an engine'
       ' tools/ path; UTF-16 too); a comment, a <# #> block, REM, another folder and itself are no run; a job runs a CC file')
    ok(ch.get('cc_files') == 9 and ch.get('cc_tests') == 1 and ch.get('cc_skipped') == ['vault_put.py'] and ch.get('cc_unparsed') == []
       and ch.get('cross_links') == 5 and ch.get('cc_parsed') == 8 and ch['tools'] == 4,
       'CATALOG-CC-CODE: how counts the CC files, its tests, the key-named file skipped, 5 links across the two repos')
    ok(named_paths('python "C:\\Users\\x\\B4L_CommandCenter\\agent_ctl.py" press') == {'cc|agent_ctl.py'}
       and named_paths('~/Desktop/bull4life_engine_v9/tools/x.py --w') == {'eng|x.py'} and named_paths('C:/B4L/tools/b4l_map.py') == set()
       and named_paths("'agy_agents\\.py\"?\\s+run'") == {'|agy_agents.py'} and named_paths('$Home4L\\B4L_Atlas\\run_atlas.ps1') == {'|B4L_Atlas/run_atlas.ps1'}
       and named_paths('{HOME}/B4L_CommandCenter/tests/test_x.py') == {'cc|tests/test_x.py'} and named_paths('x.pyc y.py.bak') == set(),
       'named_paths: a CC path, an engine tools/ path, a pattern, a variable; never another folder, a .pyc or a .bak')
    CK2, ch2 = code_links(ecd, cjl, cc_dir=ccd, cc_cache=ccache)
    ok(ch2.get('cc_parsed') == 0 and CK2 == CK, 'CATALOG-CC-CODE cache: a second build parses no CC file and answers the same')
    cc_cat = {'code': CK, 'code_how': ch, 'built': 'plant'}
    ok(importers(CK, 'eng_tool') == [(1, 'cc:cc_mod'), (2, 'cc:tests/test_cc_mod')]
       and 'IMPORTED BY directly (1 tools): cc:cc_mod' in code_lines(cc_cat, 'eng_tool')
       and 'TESTS TO RUN (1): %s/tests/test_cc_mod.py' % tilde(ccd) in code_lines(cc_cat, 'eng_tool')
       and 'BY REPO (engine | CC): imports 0 | 0; imported by 0 | 1; within 4 hops 0 | 2; runs 0 | 0; run by 0 | 1, jobs 0'
       in code_lines(cc_cat, 'eng_tool'),
       'CATALOG-CC-CODE: what breaks if an engine tool changes walks into the CC repo (its module, then its test)')
    ok(all(code_lines(cc_cat, w)[0].startswith('TOOL %s/run_it.ps1 (cc:run_it.ps1) | ' % tilde(ccd))
           for w in ('cc:run_it.ps1', 'run_it.ps1', ccd + '\\run_it.ps1'))
       and code_lines(cc_cat, 'cc_mod')[0].startswith('TOOL %s/cc_mod.py (cc:cc_mod) | imports 2 |' % tilde(ccd))
       and code_lines(cc_cat, 'test_cc_mod')[0].startswith('TOOL %s/tests/test_cc_mod.py' % tilde(ccd))
       and any(x.endswith('): eng_back, job:j_ps') for x in code_lines(cc_cat, 'cc:run_it.ps1'))
       and code_lines(cc_cat, 'twin')[0].startswith('TOOL tools/twin.py')
       and any(x.startswith('ALSO a CC file of this name: ') and x.endswith('--code cc:twin') for x in code_lines(cc_cat, 'twin'))
       and code_lines(cc_cat, 'cc:twin')[0].startswith('TOOL %s/twin.py (cc:twin)' % tilde(ccd))
       and pick_tool(CK, 'twi') == (None, ['cc:twin', 'twin']),
       '--code takes a CC name (cc:x, x, x.ps1, a full path); an engine tool wins a shared name and names its CC twin;'
       ' a part of a shared name lists both, never one for the other')
    P = {p['id']: p for p in c['parts']}
    ok(P['y:d:engine/current/data/x.json']['written_by'] == ['x.py'] and P['y:p:tools/x.py']['run_by'] == ['a']
       and P['y:j:a']['folder'] == '~/Desktop/bull4life_engine_v9' and P['y:j:a']['owner'] == 'engine',
       'a part names its writer and its job; a job its folder and owner')
    ok([pl['path'] for pl in c['loose']] == [here], 'a place no system holds is loose')
    ok(all(not pl['path'].endswith('_gone') for pl in c['places']), 'GONE-NOT-LOOSE: a place the map lists but the disk no longer has is not listed')
    os.rmdir(here)
    ok(any('x.json' in x and 'written by x.py' in x for x in find(c, 'x.json')), '--find answers with the writer in the line')
    cp, up, down = chain(c, 'x.json')
    ok(cp['name'] == 'x.json' and [(h, x['name']) for h, x, _ in up] == [(1, 'x.py'), (2, 'a')] and down == []
       and [(h, x['name']) for h, x, _ in chain(c, 'a')[2]] == [(1, 'x.py'), (2, 'x.json')] and chain(c, 'nothing-like-this') is None
       and c['counts']['links'] == 2
       and flow_link({'s': 'scr', 't': 'route', 'label': 'asks'}) == ['route', 'scr', 'answers']
       and flow_link({'s': 'job', 't': 'prog', 'label': 'runs'}) == ['job', 'prog', 'runs'],
       'CATALOG-CHAIN: a file walks up to its writer and the job that runs it; a job walks down to what it writes; no match is None')
    gt = guide(c, 'engine')
    ok(gt.startswith('# The engine - guide for agents') and 'x.py' in gt and 'b4l_catalog.py --find' in gt and '- app: The app' in gt
       and 'never build in it' in gt and guide(c, 'nope') == '',
       'AGENTS-GUIDE: a system guide names its main line, its parts with their files, the other systems and the find command')
    ok([refresh_decision('s1/slice', 's1/slice', 0, True), refresh_decision('x', 's1/slice', 0, True)[:5],
        refresh_decision('s1/slice', 's1/slice', 2, True)[:2], refresh_decision('s1/slice', 's1/slice', 0, False)[:5]]
       == ['ff', 'on x,', '2 ', 'it ho'],
       'FRESH-CHECKOUTS: only a clean home on its own main line, with nothing the line lacks, is fast-forwarded')
    # PLANTS (FREE-MUTATE survivors of this file, killed one by one; every input and every expected value below is
    # written by hand, never computed the way the code computes it)
    pd = tempfile.mkdtemp(prefix='b4l_plants_')
    _real_git = globals()['git']
    _reply = {'log': '', 'branch': ''}

    def _plant_git(repo, *args, **kw):
        a = ' '.join(str(x) for x in args)
        if 'for-each-ref' in a:
            return ''
        if '--format=%H %ct' in a:
            return _reply['log']
        if 'rev-parse' in a:
            return _reply['branch'] + chr(10)
        return ''
    globals()['git'] = _plant_git
    try:
        ok(line_info({'repo': pd}) == {'line': 'HEAD'},
           'PLANT: a repo with no main line and no heads keeps HEAD as its line')
        _land = os.path.join(pd, 'land')
        os.mkdir(_land)
        _reply['log'], _reply['branch'] = 'aabbcc 86400', 'HEAD'
        ok((checkout_state(_land, 'tip', 86400) or {}).get('lander') is True,
           'PLANT: a detached lander checkout is a lander, never stale')
        _reply['branch'] = 'feature'
        ok((checkout_state(os.path.join(pd, 'wt'), 'aabbcc', 86400) or {}).get('on_line') is True,
           'PLANT: a checkout whose head is the tip is on the line')
    finally:
        globals()['git'] = _real_git
    _mv = os.path.join(pd, 'moves.jsonl')
    with open(_mv, 'w', encoding='utf-8') as _f:
        _f.write(json.dumps({'from': full('~/B4L_Android/b4l-seat'), 'to': 'C:/B4L/projects/phone/b4l-seat',
                             'link': False}) + chr(10))
    ok(moved_systems([{'id': 'phone', 'home': '~/B4L_Android/b4l-seat'}], path=_mv)[0]['home'] == '~/B4L_Android/b4l-seat',
       'PLANT: a move record with link false moves no home')
    ok(refresh_decision('master', 'master', 1, True) == '1 uncommitted file(s)',
       'PLANT: one uncommitted file is a reason not to fast-forward')
    _loose = os.path.join(pd, 'loose').replace(os.sep, '/')
    os.mkdir(_loose)
    _ret = _loose + '_retired'
    os.mkdir(_ret)
    c2 = build(now=1, graph={'systems': {'nodes': [{'id': 'y:j:off', 'label': 'joff', 'group': 'y_jobs', 'kind': 'job',
                                                    'state': 'ok', 'info': {}}], 'edges': []}},
               mapd={'entries': [{'path': _loose, 'kind': 'folder', 'owner': None},
                                 {'path': _ret, 'kind': 'folder', 'owner': 'retired: probe'}]},
               jl=[{'name': 'joff', 'enabled': False, 'cwd': '{HOME}/B4L/jobs'}], code_dir=pd, cc_dir=ccd)
    ok(c2['counts']['code_cc_files'] == 9 and c2['code'].get('cc:cc_mod', {}).get('imports') == ['cc:cc_helper']
       and c2['code_how']['cc_folder'] == tilde(ccd) and c['counts']['code_cc_files'] == 0,
       'CATALOG-CC-CODE: build passes its cc_dir to the code links and counts the CC files; a plant build without one has none')
    _P = {p['id']: p for p in c2['parts']}
    ok(_P['y:j:off']['on'] is False,
       'PLANT: a job switched off in jobs.json is off')
    ok(_ret in [pl['path'] for pl in c2['places']] and _ret not in [pl['path'] for pl in c2['loose']],
       'PLANT: a place whose owner is retired is listed, never loose')
    ok(len(find({'parts': [{'name': 'probe one', 'kind': 'file', 'state': 'ok', 'file': 'a', 'what': ''},
                           {'name': 'probe two', 'kind': 'file', 'state': 'ok', 'file': 'b', 'what': ''}]},
               'probe', limit=1)) == 1,
       'PLANT: --find answers at most its limit')
    shutil.rmtree(pd, ignore_errors=True)
    shutil.rmtree(ecd, ignore_errors=True)
    shutil.rmtree(ccd, ignore_errors=True)
    print('selftest: %s' % ('PASS' if not fails else 'FAIL (%d)' % len(fails)))
    return 1 if fails else 0


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if '--refresh' in argv:
        refresh()                                             # FRESH-CHECKOUTS before the read
        if '--write' not in argv:
            return 0
    if '--write' in argv:
        t0 = time.time()
        cat = build()
        write(cat)
        write_guides(cat)                                    # AGENTS-GUIDE: C:/B4L/guides/<system>.md
        print('b4l_catalog: %s - %s in %.1f s' % (tilde(OUT), json.dumps(cat['counts']), time.time() - t0))
        for u in cat.get('unread') or []:
            print('b4l_catalog: UNREAD %s: %s' % (u['path'], u['why']))
        return 0
    if '--find' in argv:
        word = ' '.join(argv[argv.index('--find') + 1:]).strip()
        try:
            cat = load()
        except (OSError, ValueError):
            print('no catalog yet: python tools/b4l_catalog.py --write')
            return 1
        hits = find(cat, word)
        print('\n'.join(hits) if hits else 'nothing in the catalog matches %r (built %s)' % (word, cat.get('built')))
        return 0
    if '--chain' in argv:
        word = ' '.join(a for a in argv[argv.index('--chain') + 1:] if not a.startswith('--')).strip()
        try:
            cat = load()
        except (OSError, ValueError):
            print('no catalog yet: python tools/b4l_catalog.py --write')
            return 1
        if not cat.get('links'):
            print('this catalog (built %s) keeps no links yet: python tools/b4l_catalog.py --write' % cat.get('built'))
            return 1
        print('\n'.join(chain_lines(cat, word)))
        return 0
    if '--code' in argv:
        word = ' '.join(a for a in argv[argv.index('--code') + 1:] if not a.startswith('--')).strip()
        try:
            cat = load()
        except (OSError, ValueError):
            print('no catalog yet: python tools/b4l_catalog.py --write')
            return 1
        if not cat.get('code'):
            print('this catalog (built %s) keeps no code links yet: python tools/b4l_catalog.py --write' % cat.get('built'))
            return 1
        print('\n'.join(code_lines(cat, word)))
        return 0
    if '--stale' in argv:
        try:
            cat = load()
        except (OSError, ValueError):
            print('no catalog yet: python tools/b4l_catalog.py --write')
            return 1
        for c in cat.get('stale_checkouts') or []:
            print('STALE %s | %s | branch %s | head %s | %s days behind its main line' % (c['system'], c['path'], c.get('branch'),
                                                                                          c.get('head_at'), c.get('lags_days')))
        print('%d loose places (in no system): %s' % (len(cat.get('loose') or []), ', '.join(p['path'] for p in (cat.get('loose') or [])[:40])))
        return 0
    print(__doc__)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
