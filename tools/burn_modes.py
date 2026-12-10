"""burn_modes.py - SAFE BURN MODE, engine's part (admin APPROVED the card 2026-10-09 ~00:4xZ): the trigger and the window
budget per account, from the account's own usage (the endpoint Claude Code's /usage reads, with that account's login).

The rule (card): a mode is ARMED only when the account's WEEKLY reset is less than 30 h away AND a real share of the week
is unused (>= 10 %); it then splits the unused share over the 5-hour windows left, so the week ends near fully used,
never burned out early and never wasted. It stops at 97 % weekly used or at the reset.
  paid agents  : efficient burn (critical-path agents only, fact-filled tickets, WAIT gates, kept sessions, handoffs)
  free/preview : uncapped sub-agents and more runners on proven-free models (limits are the model's own)

Privacy: account labels are MASKED (`dman••••gb`, `d•••••a@g••••.com`); the full value is never written to the
artifact, a log or stdout. The reveal toggle is the viewer's own (site's panel reads the full value locally only).
Tokens are read from the local credentials file to call the endpoint and never printed, stored or sent elsewhere.

    python tools/burn_modes.py             # print the table (masked) and publish engine/current/reference/burn-modes.json
    python tools/burn_modes.py --dry       # print only
    python tools/burn_modes.py --escalate  # BURN-ESCALATE: one ALARM line when a week is SLOW near its reset (job, 900 s)
    python tools/burn_modes.py --selftest
"""
import json, math, os, re, sys, time, urllib.request
from datetime import datetime, timezone
try:  # REPLACE-SAFE (engine 11-23): a reader's lock on Windows never kills the pass
    from state_io import replace as _safe_replace
except ImportError:  # copied alone (the box): the bare replace, as before
    _safe_replace = os.replace

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
HOME = os.path.expanduser('~')
# config dir -> who runs on it (the account itself is identified only by its masked label)
# The admin 11-03 (site 65100): account 1 = engine_helper's desktop app, account 2 = this desktop app (site + engine).
# ~/.claude-site is signed in to account 1 and nobody runs on it now: it adds no words to the row it merges into.
# BURN-HELPER-ACCT (engine 11-19 08:0xZ, the admin: "burn should show you weekly of both of our accounts"): the helpers
# moved to the CLI on ~/.claude-helper (11-18) and that is the gb account's only live sign-in on this laptop; ~/.claude and
# ~/.claude-site expired, so the Burn tab showed the gb account UNKNOWN while it stood at 20 % with a reset 19 h away.
# BURN-WHO (engine 11-25 12:3x PM local; the admin: "do you know what agents on what accounts? that somthing our burn meter
# should know as well"): the words above were hand-written per account and had gone stale - on 11-25 they said site and
# engine share ~/.claude-engine and nobody runs on ~/.claude-site, while site ran on ~/.claude-site's account and
# engine_helper2's ~/.claude-helper2 was missing. Each config dir now names the ONE agent whose launcher sets it
# (CLAUDE_CONFIG_DIR + CC_SELF), and the account a dir is on is read live from its own sign-in (account_label), so a /login
# that moves an agent regroups the Burn tab by itself.
AGENT_CONFIGS = [('~/.claude-helper', 'engine_helper'), ('~/.claude-helper2', 'engine_helper2'), ('~/.claude', 'engine_standin'),
                 ('~/.claude-engine', 'engine'), ('~/.claude-site', 'site')]
ACCOUNTS = AGENT_CONFIGS
ARM_HOURS, ARM_UNUSED, STOP_USED, WINDOW_H = 30.0, 10.0, 97.0, 5.0
WEEK_H, BEHIND_PTS = 168.0, 10.0          # BURN-BEHIND: a week more than 10 points behind its clock arms before the last 30 h
USAGE_URL = 'https://api.anthropic.com/api/oauth/usage'


def mask(value):
    """'xxxxxxxxxgb' -> 'dman••••gb'; 'name@gmail.com' -> 'n••••e@g••••.com'; short values keep only the first char"""
    if not value:
        return '?'
    if '@' in value:
        local, dom = value.split('@', 1)
        host, dot, tld = dom.rpartition('.')
        if not dot and len(dom) > 1:      # AUDIT-FIX (T48): a no-dot domain is a host, masked whole - never shown as a tld
            return '%s@%s' % (_mask_local(local), dom[:1] + '••••')
        return '%s@%s.%s' % (_mask_local(local), (host[:1] + '••••') if host else '?', tld or '?')
    if len(value) <= 4:
        return value[:1] + '•••'
    if len(value) <= 6:  # AUDIT-FIX (T71): the 4+2 rule would reveal every character at this length
        return value[:1] + '••••' + value[-1:]
    return value[:4] + '••••' + value[-2:]


def _mask_local(local):
    """an email's local part, per this file's own example ('name@gmail.com' -> 'n••••e@g••••.com'): its first AND last
    character stay. A one-character local keeps the first only ('a@b' -> 'a•••@?.b') and a long one keeps the generic 4+2 rule
    ('someone.name' stays 'some••••me'), which is what the live account renders ('dman••••gb@g••••.com')."""
    if len(local) <= 1:
        return local[:1] + '•••'
    if len(local) <= 4:
        return local[:1] + '••••' + local[-1]
    return mask(local)


def _email(cfg_dir):
    """the account's email from the config (never returned past account_label / account_key)"""
    for p in (os.path.join(cfg_dir, '.claude.json'), os.path.join(HOME, '.claude.json') if cfg_dir.endswith('.claude') else ''):
        if p and os.path.exists(p):
            try:
                email = (json.load(open(p, encoding='utf-8')).get('oauthAccount') or {}).get('emailAddress')
            except (OSError, ValueError):
                email = None
            if email:
                return email
    return None


def account_label(cfg_dir):
    """the account's email from the config, masked at once (the full value never leaves this function)"""
    email = _email(cfg_dir)
    return mask(email) if email else '?'


# ACCOUNT-KEY (CODEX-ANSWER t_26112923073330ed59: two distinct accounts can mask to one label, e.g. a••gb): which rows are
# ONE account is decided by a key of the full email, salted, so it is safe in a published row.
# BURN-KEY-STABLE (engine 12-05 ~3:4x PM local, site 97887): the salt was os.urandom per PROCESS, so every job-host restart gave
# each account a new key. pace_history matches readings by key, so the ~20:05Z restart (burn mode, aiming at 99 % by 05:00Z)
# reset every pace to 'NO PACE YET', and a reader on the old key saw 85.0 flat while the account read 86-87. The salt now lives
# on THIS laptop (KEY_SALT, 16 random bytes made once, B4L_BURN_KEY_SALT overrides the path): the key is the same across runs,
# and still unlinkable to the email anywhere that file is not (rows carry only the hash). A salt file that cannot be read or
# made falls back to the run salt, the old behaviour.
_RUN_SALT = os.urandom(16)
KEY_SALT = os.path.join(HOME, 'B4L', 'agents', 'engine', 'state', 'burn_key_salt')
_SALT = []


def key_salt(path=None):
    """the persistent salt (made once, kept), else this run's random salt"""
    p = path or os.environ.get('B4L_BURN_KEY_SALT') or KEY_SALT
    for _try in (0, 1):
        try:
            with open(p, 'rb') as f:
                s = f.read()
            if len(s) >= 16:
                return s
        except OSError:
            pass
        if _try:
            break
        try:
            os.makedirs(os.path.dirname(p) or '.', exist_ok=True)
            fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)   # O_EXCL: two first runs never write two salts
            with os.fdopen(fd, 'wb') as f:
                f.write(os.urandom(16))
        except OSError:
            pass                                          # another run made it first, or the folder is not writable
    return _RUN_SALT


def account_key(cfg_dir):
    import hashlib
    email = _email(cfg_dir)
    if not email:
        return ''
    if not _SALT:
        _SALT.append(key_salt())
    return hashlib.sha256(_SALT[0] + email.strip().lower().encode('utf-8')).hexdigest()[:16]


_REAL_LABEL = account_label


def row_account_key(cfg_dir, label):
    """the row's account key: the salted email key; when account_label has been replaced (a test or a plant models its
    accounts by label), the key follows that label, so a plant's 'same' label is one account and a different label is
    another - production always takes the email key"""
    if account_label is not _REAL_LABEL:
        return ('label:' + label) if label and label != '?' else ''
    return account_key(cfg_dir)


def one_account(a, b):
    """two rows are one account only when both carry the run key and it matches; a label alone never decides it"""
    return bool(a.get('account_key')) and a.get('account_key') == b.get('account_key')


class NeedsSignIn(Exception):
    """the config's sign-in has expired and the CLI could not refresh it: a person must sign in again"""


def _oauth(cfg_dir):
    try:    # AUDIT-FIX (T58/T67): a missing or unreadable credentials file is no sign-in, never a crash
        with open(os.path.join(cfg_dir, '.credentials.json'), encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError):
        return {}
    return d.get('claudeAiOauth') or {} if isinstance(d, dict) else {}


def refresh_if_expired(cfg_dir, now=None, run=None):
    """BURN-ACCT1 (site 65095, 11-03): a config whose app keeps its own sign-in never refreshes this file, so its access token
    expires (~/.claude: 115 h past expiry on 11-03) and the usage call answers 401. When the token is expired and a refresh
    token is there, one `claude auth status` under that CLAUDE_CONFIG_DIR refreshes it the CLI's own way (measured 11-03 23:0xZ:
    expiry 10-30 -> 11-04, no model call). Its output is dropped unread (it holds the account's address). -> 'fresh',
    'refreshed'; raises NeedsSignIn when there is no refresh token or the refresh did not take."""
    now = now or time.time()
    o = _oauth(cfg_dir)
    exp = (o.get('expiresAt') or 0) / 1000.0
    if exp > now + 60:
        return 'fresh'
    if not o.get('refreshToken'):
        raise NeedsSignIn(cfg_dir)
    import shutil
    exe = shutil.which('claude')
    if not exe:
        raise NeedsSignIn(cfg_dir)
    env = dict(os.environ, CLAUDE_CONFIG_DIR=cfg_dir)
    if run is None:      # claude is npm's claude.CMD: only a tree kill holds the limit (bounded_run), not run()'s timeout
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import bounded_run
        run = bounded_run.run
    try:
        run([exe, 'auth', 'status'], env=env, timeout=120)
    except Exception:  # noqa: BLE001 - a refresh that cannot run is a sign-in to do
        raise NeedsSignIn(cfg_dir)
    if (_oauth(cfg_dir).get('expiresAt') or 0) / 1000.0 > now + 60:
        return 'refreshed'
    raise NeedsSignIn(cfg_dir)


def usage(cfg_dir):
    refresh_if_expired(cfg_dir)
    tok =json.load(open(os.path.join(cfg_dir, '.credentials.json'), encoding='utf-8'))['claudeAiOauth']['accessToken']
    req = urllib.request.Request(USAGE_URL, headers={'Authorization': 'Bearer ' + tok, 'anthropic-beta': 'oauth-2025-04-20',
                                                    'User-Agent': 'b4l-burn-modes/1'})
    return json.load(urllib.request.urlopen(req, timeout=20))


def decide(weekly_used, weekly_reset_ts, now):
    """-> (state, hours_left, windows_left, budget_per_window_pct, why)"""
    hrs = (weekly_reset_ts - now) / 3600.0
    unused = max(0.0, 100.0 - weekly_used)
    windows = max(1, math.ceil(hrs / WINDOW_H)) if hrs > 0 else 0
    if hrs <= 0:
        return 'OFF', hrs, 0, 0.0, 'the week has reset'
    if weekly_used >= STOP_USED:
        return 'DONE', hrs, windows, 0.0, 'weekly used %.0f %% >= %.0f %%: finish turns, write handoffs, idle' % (weekly_used, STOP_USED)
    # BURN-BEHIND (the admin 11-30 11:3x AM local: "find the burn meter of this account and start pushing i think we have 2-3
    # days and we have alot work to push"): the 30 h trigger alone left engine's account OFF at 9 % used with 82 h to the
    # reset - two more days at the same pace, then a cram. A week that runs more than BEHIND_PTS behind its clock (the share
    # of the week gone minus the share used) arms now, and its unused share is split over the windows left, as before.
    behind = (100.0 * (1.0 - hrs / WEEK_H)) - weekly_used
    if hrs > ARM_HOURS and behind < BEHIND_PTS:
        return 'OFF', hrs, windows, 0.0, 'weekly reset in %.0f h (> %.0f h) and on pace (%.0f points behind, < %.0f)' % (
            hrs, ARM_HOURS, behind, BEHIND_PTS)
    if unused < ARM_UNUSED:
        return 'OFF', hrs, windows, 0.0, 'only %.0f %% of the week unused (< %.0f %%)' % (unused, ARM_UNUSED)
    per = (min(unused, STOP_USED - weekly_used)) / windows
    return 'BURNING', hrs, windows, per, '%.0f %% unused, %d window(s) of 5 h left: about %.0f %% of the week per window' % (unused, windows, per)


def why_not(e):
    """why an account's usage could not be read, as ONE sentence a person reads on the Safe burn page (site, 10-13:
    the page showed "usage not readable (HTTPError)", a program's word). Only the kind of fault and, for an answer of
    the service, its number: never a token, an address or a body."""
    if isinstance(e, NeedsSignIn):
        cfg = str(e.args[0]) if e.args else ''
        short = '~/' + os.path.basename(cfg.rstrip('/\\')) if cfg else 'its config'
        return ('This account needs a sign-in on this laptop: its sign-in has expired and could not be renewed. Run claude '
                'with CLAUDE_CONFIG_DIR=%s and /login.' % short)
    code = getattr(e, 'code', None)
    if isinstance(code, int):
        if code == 401:
            return 'Its usage could not be read: this account is signed out on this computer (the service answered 401). Signing in again there brings it back.'
        if code == 403:
            return 'Its usage could not be read: the service refused this account\'s sign-in (403).'
        if code == 429:
            return 'Its usage could not be read: the service was asked too often (429). It is read again at the next run.'
        if code >= 500:
            return 'Its usage could not be read: the service did not answer well (%d). It is read again at the next run.' % code
        return 'Its usage could not be read: the service answered %d.' % code
    if isinstance(e, FileNotFoundError):
        return 'Its usage could not be read: no sign-in is kept for this account on this computer.'
    if isinstance(e, (TimeoutError, OSError)):
        return 'Its usage could not be read: no answer from the service (the network, or a time-out). It is read again at the next run.'
    if isinstance(e, (KeyError, ValueError, TypeError)):
        return 'Its usage could not be read: the service\'s answer was not in the form this tool reads.'
    return 'Its usage could not be read this time.'


# THE ADMIN 10-27 ~02:0xZ (site 62862): site and engine run on two accounts - "fill what is missing yourselves".
# ~/.claude is the SAME account as ~/.claude-site: when its own sign-in is dead, it takes the site config's reading.
SAME_ACCOUNT = {'~/.claude': '~/.claude-helper', '~/.claude-site': '~/.claude-helper', '~/.claude-helper2': '~/.claude-helper'}
# ~/.claude-engine's own file holds an old sign-in (the desktop app keeps engine's live login itself): engine's session
# writes the app's own usage reading of its account here (ccd get_usage), and a reading under LIVE_MAX_H old is used.
LIVE_FILES = {'~/.claude-engine': os.path.join(HOME, 'B4L', 'agents', 'engine', 'live_usage.json')}
LIVE_MAX_H = 6.0


def _live_read(cfg):
    """(the live file's reading, its read time as an epoch) or None when there is none or it does not parse"""
    p = LIVE_FILES.get(cfg)
    try:
        d = json.load(open(p, encoding='utf-8'))
        return d, datetime.fromisoformat(d['read_at'].replace('Z', '+00:00')).timestamp()
    except (TypeError, OSError, ValueError, KeyError):
        return None


def live_usage(cfg, now):
    """the usage a live session read for this config's account, in the endpoint's shape, with its read time; None when
    there is none or it is older than LIVE_MAX_H"""
    got = _live_read(cfg)
    if got is None:
        return None
    d, at = got
    if now - at > LIVE_MAX_H * 3600:
        return None
    if d.get('weekly_used_pct') is None and d.get('five_hour_used_pct') is None:
        return None                     # AUDIT-FIX (T30): a fresh but empty payload is no live result
    return ({'seven_day': {'utilization': d.get('weekly_used_pct'), 'resets_at': d.get('weekly_resets_utc')},
             'five_hour': {'utilization': d.get('five_hour_used_pct'), 'resets_at': d.get('five_hour_resets_utc')}},
            time.strftime('%H:%MZ', time.gmtime(at)))


def same_account_fill(out):
    """a dead sign-in takes the reading of a LIVE row on the SAME account (its live label), whichever config dir it is:
    the rows are updated in place and returned (test_burn_account_key and rows() read the same list). SAME-ACCOUNT-LIVE
    (engine 11-29 5:3x PM local, measured): the fixed SAME_ACCOUNT pairs assumed ~/.claude shares
    ~/.claude-helper's account; after the admin's sign-in switch ~/.claude sits on engine's account, so its expired row
    never took engine's good reading and the meter showed that account as 'needs a sign-in' beside its live 0 % row"""
    live = [t for t in out if t.get('mode') not in (None, 'UNKNOWN')]   # AUDIT-FIX 2: a row with no mode is not a known live row
    for r in out:
        if r.get('mode') != 'UNKNOWN':
            continue
        twin = next((t for t in live if one_account(t, r)), None)
        if twin:
            r.update({k: v for k, v in twin.items() if k not in ('config', 'who', 'account', 'account_key')})
            r['why'] = twin['why'] + ' (%s read through %s, the same account)' % (r['config'], twin['config'])
    return out


def rows(now=None):
    now = now or time.time()
    out = []
    for cfg, who in ACCOUNTS:
        d = os.path.expanduser(cfg)
        label = account_label(d)
        row = {'config': cfg, 'who': who, 'account': label, 'account_key': row_account_key(d, label)}
        try:
            try:
                u, via, read_t = usage(d), '', now
            except Exception:  # noqa: BLE001 - the live session's reading of the same account, when there is one
                live = live_usage(cfg, now)
                if not live:
                    raise
                u, via = live[0], " (read through engine's live session, the desktop app's own login, at %s)" % live[1]
                read_t = (_live_read(cfg) or (None, now))[1]        # AUDIT-M33: the reading's own time, for the pace log
            wk, fh = u.get('seven_day') or {}, u.get('five_hour') or {}
            reset = datetime.fromisoformat(wk['resets_at']).timestamp()
            state, hrs, wins, per, why = decide(float(wk.get('utilization') or 0), reset, now)
            row.update(read_t=read_t,                   # AUDIT-M33: when this reading was taken (the endpoint: now)
                       weekly_used_pct=wk.get('utilization'), weekly_resets_utc=wk.get('resets_at', '')[:16] + 'Z',
                       five_hour_used_pct=fh.get('utilization'), five_hour_resets_utc=((fh.get('resets_at') or '')[:16] + 'Z') if fh.get('resets_at') else '',   # AUDIT-FIX (T41/T72): no reset stamp, no bogus 'Z'
                       mode=state, hours_to_weekly_reset=round(hrs, 1), windows_left=wins,
                       budget_per_window_pct=round(per, 1), why=why + via)
        except Exception as e:  # noqa: BLE001 - one plain sentence, never a token, a body or a program's word
            row.update(mode='UNKNOWN', why=why_not(e))
        out.append(row)
    same_account_fill(out)
    seen, uniq = set(), []
    for r in out:                                   # two config dirs on the SAME account show once, both names kept
        # ACCOUNT-KEY: the merge is by the run key (a masked label can be two accounts); a row with no key stays its own
        k = (r.get('account_key') or ('cfg:' + r['config']), round(r.get('hours_to_weekly_reset') or 0))   # 04:59:59 and 05:00:00 are one reset
        if k in seen:
            if r['who']:
                next(x for x in uniq if (x.get('account_key') or ('cfg:' + x['config']), round(x.get('hours_to_weekly_reset') or 0)) == k)['who'] += ' + ' + r['who']
            continue
        seen.add(k)
        uniq.append(r)
    return uniq


# BURN-METER-ALL (t_261204141917ea363a): one entry per paid provider (CODEX, NOUS, OPENCODE GO,
# ALIBABA, DEEPSEEK) beside the Claude account rows. Each entry: {provider, agents, used_pct or
# balance, resets_at or null, source, read_at}. The Claude entry is untouched.

def _provider_source(name):
    # BURN-METER-ALL FIX: a directory goes on sys.path so plan_usage_feed imports;
    # a file path here made `import plan_usage_feed` fail and CODEX / OPENCODE GO silently vanish.
    return os.path.join(ROOT, 'tools')


def codex_row(now):
    """CODEX (mira): newest ~/.codex/sessions rollout-*.jsonl rate_limits credits + limit message."""
    try:
        sys.path.insert(0, _provider_source('plan_usage_feed.py'))
        import plan_usage_feed as P  # noqa: PLC0415
    except Exception as e:
        return {'provider': 'CODEX', 'agents': ['mira'], 'used_pct': None,   # AUDIT-FIX (T76): a dead reader is a problems row, never a vanished provider
                'balance': None, 'resets_at': None,
                'source': '~/.codex/sessions/<y>/<m>/<d>/rollout-*.jsonl rate_limits credits',
                'read_at': _iso(now), 'problems': ['the Codex usage reader could not be loaded (%s)' % type(e).__name__]}
    try:
        newest, limits = P.codex_last_limits()
    except Exception as e:
        return {'provider': 'CODEX', 'agents': ['mira'], 'used_pct': None,
                'balance': None, 'resets_at': None,
                'source': '~/.codex/sessions/<y>/<m>/<d>/rollout-*.jsonl rate_limits credits',
                'read_at': _iso(now), 'problems': ['the Codex usage reading failed (%s)' % type(e).__name__]}
    if limits is None:
        return {'provider': 'CODEX', 'agents': ['mira'], 'used_pct': None,
                'balance': None, 'resets_at': None,
                'source': '~/.codex/sessions/<y>/<m>/<d>/rollout-*.jsonl rate_limits credits',
                'read_at': _iso(now),
                'problems': ['no Codex session recorded']}
    credits = (limits or {}).get('credits') or {}
    balance = credits.get('balance')
    # REAL used_pct from the rate_limits windows (CODEX-PLUS: separate from the API key credits),
    # never fabricated from credits. primary = 5 h window, secondary = the week.
    windows = {}
    for w in ('primary', 'secondary'):
        win = (limits or {}).get(w)
        if isinstance(win, dict):
            try:
                v = float(win.get('used_percent'))
            except (TypeError, ValueError):
                continue
            if not math.isfinite(v):      # AUDIT-FIX (T24): a NaN window is no usage, never the max
                continue
            try:
                ahead = win.get('resets_at') is None or float(win.get('resets_at')) > now
            except (TypeError, ValueError):
                ahead = False                           # AUDIT-FIX 6: a non-numeric reset is no window, never a crashed job
            if ahead:
                windows[w] = v
    used_pct = max(windows.values()) if windows else None
    # newest reset still ahead (ISO); the week window's reset leads. AUDIT-FIX (T54/T76): a reset in the
    # past (or unreadable) is no reset ahead - never returned, and never shadows a future primary reset
    resets_at = None
    for w in ('secondary', 'primary'):
        win = (limits or {}).get(w)
        if isinstance(win, dict) and win.get('resets_at'):
            try:
                rv = float(win.get('resets_at'))
            except (TypeError, ValueError):
                continue
            if rv > now:
                resets_at = _iso(rv)
                break
    return {'provider': 'CODEX', 'agents': ['mira'], 'used_pct': used_pct,
            'balance': balance, 'resets_at': resets_at,
            'source': '~/.codex/sessions/<y>/<m>/<d>/rollout-*.jsonl rate_limits credits',
            'read_at': _iso(now), 'problems': []}


def nous_row(now):
    """NOUS (nous1): x-ratelimit headers from calls. Balance not in the API - never guessed."""
    return {'provider': 'NOUS', 'agents': ['nous1'], 'used_pct': None,
            'balance': None, 'resets_at': None,
            'source': 'x-ratelimit-{limit,remaining,reset}-{requests,tokens}[-1h] response headers',
            'read_at': _iso(now),
            'problems': ['credit balance not in the API (portal only), never guessed']}


def opencode_go_row(now):
    """OPENCODE GO: fold in plan_usage_feed's output (engine/current/data/plans-usage.json)."""
    try:
        sys.path.insert(0, _provider_source('plan_usage_feed.py'))
        import plan_usage_feed as P  # noqa: PLC0415
    except Exception as e:
        return {'provider': 'OPENCODE GO', 'agents': [], 'used_pct': None,   # AUDIT-FIX (T76): a dead reader is a problems row, never a vanished provider
                'balance': None, 'resets_at': None,
                'source': 'burn_meter_laptop.opencode_usage (opencode.db + go_models.json)',
                'read_at': _iso(now), 'problems': ['the OpenCode Go usage reader could not be loaded (%s)' % type(e).__name__]}
    try:
        import burn_meter_laptop as B  # noqa: PLC0415
        oc_rows = B.opencode_usage()
    except Exception:
        oc_rows = []
    plans = P.go_plans(oc_rows)
    if not plans:
        return {'provider': 'OPENCODE GO', 'agents': [], 'used_pct': None,
                'balance': None, 'resets_at': None,
                'source': 'burn_meter_laptop.opencode_usage (opencode.db + go_models.json)',
                'read_at': _iso(now), 'problems': ['no OpenCode Go usage recorded']}
    worst = None     # AUDIT-FIX (T72/T73): unknown usage stays None - a 0.0 sentinel read as a measured zero
    seats = []
    for p in plans:
        seats.extend(p.get('seats') or [])
        pct = (p.get('used') or {}).get('pct') or {}
        for w in ('five_hour', 'week', 'month'):
            v = pct.get(w)
            if v is not None and (worst is None or v > worst):
                worst = v
    return {'provider': 'OPENCODE GO', 'agents': sorted(set(seats)), 'used_pct': worst,
            'balance': None, 'resets_at': None,
            'source': 'burn_meter_laptop.opencode_usage (opencode.db + go_models.json)',
            'read_at': _iso(now), 'problems': [] if worst is not None else ['no OpenCode Go usage recorded']}


def alibaba_row(now):
    """ALIBABA (atlas): fold in alibaba-plan.json."""
    path = os.path.join(ROOT, 'engine', 'current', 'data', 'alibaba-plan.json')
    try:
        d = json.load(open(path, encoding='utf-8'))
        if not isinstance(d, dict):      # AUDIT-FIX (T67): a list/null plan is unreadable, never an AttributeError
            raise ValueError('alibaba-plan.json is not an object')
    except (OSError, ValueError):
        return {'provider': 'ALIBABA', 'agents': ['atlas'], 'used_pct': None,
                'balance': None, 'resets_at': None,
                'source': 'engine/current/data/alibaba-plan.json',
                'read_at': _iso(now),
                'problems': ['no Alibaba plan reading published yet']}
    used = d.get('used_pct')
    reset = d.get('reset_at')
    return {'provider': 'ALIBABA', 'agents': ['atlas'], 'used_pct': used,
            'balance': None, 'resets_at': reset,
            'source': 'engine/current/data/alibaba-plan.json',
            'read_at': _iso(now), 'problems': list(d.get('problems') or [])}


def deepseek_row(now):
    """DEEPSEEK (forge): key_rollcall's deepseek() balance from the box's vault keys.

    Never passes an empty key: an empty DEEPSEEK_API_KEY makes the roll call
    authenticate with no key (401) and DeepSeek permanently reports no balance.
    Reads the real keys from ~/.bull4life_agents/providers.env instead.
    """
    try:
        sys.path.insert(0, os.path.join(HOME, 'B4L_CommandCenter'))
        import key_rollcall as KR  # noqa: PLC0415
    except Exception as e:
        return {'provider': 'DEEPSEEK', 'agents': ['forge'], 'used_pct': None,   # AUDIT-FIX (T76): a dead reader is a problems row, never a vanished provider
                'balance': None, 'resets_at': None,
                'source': 'key_rollcall.py --json (api.deepseek.com/user/balance)',
                'read_at': _iso(now),
                'problems': ['the DeepSeek roll-call reader could not be loaded (%s)' % type(e).__name__]}
    try:
        env = KR.read_vault(KR.VAULT)
    except Exception:  # no vault file, or a stub module in tests: no real keys
        # AUDIT-FIX 5: the docstring's promise - an empty key authenticates with no key (401) and DeepSeek then
        # reports no balance forever; with no vault there is nothing to roll
        return {'provider': 'DEEPSEEK', 'agents': ['forge'], 'used_pct': None,
                'balance': None, 'resets_at': None,
                'source': 'key_rollcall.py --json (api.deepseek.com/user/balance)',
                'read_at': _iso(now),
                'problems': ['the provider vault could not be read: no DeepSeek balance']}
    try:
        text = KR.roll(env, as_json=True) or '[]'
        roll = json.loads(text) if isinstance(text, str) else (text or [])
    except Exception:
        roll = []
    ds = None
    for r in roll:
        if not isinstance(r, dict):
            continue
        if r.get('provider') == 'DeepSeek' and str(r.get('status')) == '200':
            ds = r
            break
    if ds is None:
        return {'provider': 'DEEPSEEK', 'agents': ['forge'], 'used_pct': None,
                'balance': None, 'resets_at': None,
                'source': 'key_rollcall.py --json (api.deepseek.com/user/balance)',
                'read_at': _iso(now),
                'problems': ['the box roll call gave no DeepSeek balance']}
    detail = ds.get('detail')
    if isinstance(detail, str):
        try:
            detail = json.loads(detail)
        except ValueError:
            detail = {}
    # key_rollcall.deepseek() normalizes to detail['balance']; raw API has balance_infos[0].total_balance
    balance = None
    if isinstance(detail, dict):
        b = detail.get('balance')
        if b is None:
            infos = detail.get('balance_infos') or [{}]
            b = infos[0].get('total_balance') if infos else None
        try:
            b = float(b)
            if math.isfinite(b) and b >= 0:
                balance = b
        except (TypeError, ValueError):
            balance = None
    return {'provider': 'DEEPSEEK', 'agents': ['forge'], 'used_pct': None,
            'balance': balance, 'resets_at': None,
            'source': 'key_rollcall.py --json (api.deepseek.com/user/balance)',
            'read_at': _iso(now), 'problems': []}


def provider_rows(now):
    """one entry per paid provider (CODEX, NOUS, OPENCODE GO, ALIBABA, DEEPSEEK)."""
    return [r for r in (
        codex_row(now), nous_row(now), opencode_go_row(now), alibaba_row(now), deepseek_row(now)
    ) if r is not None]


def selftest():
    from unittest.mock import patch

    # SAME-ACCOUNT-LIVE (11-29): ~/.claude dead on engine's account takes ~/.claude-engine's reading, whatever the fixed map
    _o = [{'config': '~/.claude', 'who': 'engine_standin', 'account': 'a••gb', 'account_key': 'k1', 'mode': 'UNKNOWN', 'why': 'expired'},
          {'config': '~/.claude-engine', 'who': 'engine', 'account': 'a••gb', 'account_key': 'k1', 'mode': 'OFF',
           'why': 'weekly reset in 101 h', 'weekly_used_pct': 0.0, 'hours_to_weekly_reset': 100.6},
          {'config': '~/.claude-helper', 'who': 'site', 'account': 'b••la', 'account_key': 'k2', 'mode': 'OFF', 'why': 'x',
           'weekly_used_pct': 26.0, 'hours_to_weekly_reset': 150.6}]
    same_account_fill(_o)
    assert _o[0]['mode'] == 'OFF' and _o[0]['weekly_used_pct'] == 0.0 and 'read through ~/.claude-engine' in _o[0]['why'], _o[0]
    assert _o[2]['weekly_used_pct'] == 26.0                     # another account's row is never borrowed
    # ACCOUNT-KEY (CODEX-ANSWER t_26112923073330ed59): one masked label, two accounts - the expired one borrows nothing
    _c = [{'config': '~/.x', 'who': 'x', 'account': 'a••gb', 'account_key': 'k1', 'mode': 'UNKNOWN', 'why': 'expired'},
          {'config': '~/.y', 'who': 'y', 'account': 'a••gb', 'account_key': 'k9', 'mode': 'OFF', 'why': 'live',
           'weekly_used_pct': 5.0}]
    same_account_fill(_c)
    assert _c[0]['mode'] == 'UNKNOWN' and 'weekly_used_pct' not in _c[0], _c[0]
    assert one_account({'account_key': ''}, {'account_key': ''}) is False   # no key on either side is never one account

    # 11-07: a side job that overruns is left in its daemon thread and the job goes on (a stalled read killed 82 of 142 runs)
    _t = time.time()
    assert side_run('slow', lambda: time.sleep(30), 0.5).endswith('left for the next run') and time.time() - _t < 3
    with patch('threading.Thread') as thread:
        worker = thread.return_value
        worker.is_alive.return_value = True
        result = side_run('slow', lambda: None, 6)
        assert worker.join.call_args == ((6,), {}) and result == 'slow: still running after 6 s, left for the next run', (
            'side job joins with the exact timeout')
    assert side_run('ok', lambda: 1, 5) == 'ok: done' and side_run('bad', lambda: 1 / 0, 5).startswith('bad failed: ZeroDivisionError')
    names = [n for n, _c in SIDE_JOBS]          # the slow split is its own job (11-08)
    assert names[0] == 'broadcast_state' and 'token_split' not in names and SIDE_BUDGET_S + 60 <= 300 and SIDE_CAP_S <= SIDE_BUDGET_S
    # BURN-ACCT1: an expired sign-in is refreshed by the CLI when it can be, and says "sign in" in plain words when not
    import tempfile as _tf
    cdir = _tf.mkdtemp()
    cred = os.path.join(cdir, '.credentials.json')
    put = lambda o: json.dump({'claudeAiOauth': o}, open(cred, 'w', encoding='utf-8'))
    t0 = time.time()
    put({'accessToken': 'A', 'expiresAt': (t0 + 3600) * 1000})
    assert refresh_if_expired(cdir, t0, run=lambda *a, **k: 1 / 0) == 'fresh'          # a live token: the CLI is not run
    put({'accessToken': 'A', 'expiresAt': (t0 - 3600) * 1000})                         # expired, no refresh token
    try:
        refresh_if_expired(cdir, t0)
        raise AssertionError('no refresh token must ask for a sign-in')
    except NeedsSignIn as e:
        w = why_not(e)
        assert 'needs a sign-in on this laptop' in w and '/login' in w and 'CLAUDE_CONFIG_DIR=~/' in w and 'A' not in w.split(':')[0], w
    put({'accessToken': 'A', 'refreshToken': 'R', 'expiresAt': (t0 - 3600) * 1000})
    said_env = []

    def cli_ok(argv, env=None, **k):                                                 # what `claude auth status` does
        said_env.append((argv[1:], env.get('CLAUDE_CONFIG_DIR')))
        put({'accessToken': 'B', 'refreshToken': 'R2', 'expiresAt': (t0 + 8 * 3600) * 1000})
    import shutil as _sh
    real_which = _sh.which
    _sh.which = lambda name: 'claude'
    try:
        assert refresh_if_expired(cdir, t0, run=cli_ok) == 'refreshed' and said_env == [(['auth', 'status'], cdir)], said_env
        put({'accessToken': 'A', 'refreshToken': 'R', 'expiresAt': (t0 - 3600) * 1000})
        try:
            refresh_if_expired(cdir, t0, run=lambda *a, **k: None)                    # the CLI ran but the file did not renew
            raise AssertionError('a refresh that did not take must ask for a sign-in')
        except NeedsSignIn:
            pass
    finally:
        _sh.which = real_which
    os.remove(cred)
    os.rmdir(cdir)
    # an account that cannot be read says why in a sentence, never a program's word, a token or an address
    import urllib.error
    said = [why_not(urllib.error.HTTPError('https://x/y?tok=SECRET', c, 'm', None, None)) for c in (401, 403, 429, 503, 418)]
    said += [why_not(FileNotFoundError('C:/secret/.credentials.json')), why_not(TimeoutError()), why_not(urllib.error.URLError('down')), why_not(KeyError('claudeAiOauth')), why_not(RuntimeError('x'))]
    assert all(s.startswith('Its usage could not be read') and s.endswith('.') for s in said), said
    assert not any(w in ' '.join(said) for w in ('Error', 'SECRET', 'https://', 'credentials', 'claudeAiOauth')), said
    assert 'signed out' in said[0] and 'refused' in said[1] and 'too often' in said[2] and '(503)' in said[3] and 'answered 418' in said[4]
    assert 'no sign-in is kept' in said[5] and 'no answer from the service' in said[6] and 'no answer from the service' in said[7] and 'not in the form' in said[8]
    assert mask('xxxxxxxxxgb') == 'dman••••gb' and mask('ab') == 'a•••'
    assert mask('abcd') == 'a•••', 'four-character labels mask all but the first character'
    m = mask('someone.name@gmail.com')
    assert m.startswith('some••••me@g••••.com') and 'gmail' not in m, m
    assert mask('name@gmail.com') == 'n••••e@g••••.com', \
        'MASK-LOCAL (forge 12-03): a short email local keeps its last character too, as this file\'s own example says'
    now = 1_000_000.0
    assert decide(68, now + 2.3 * 3600, now)[0] == 'BURNING'
    assert decide(91, now + 52 * 3600, now)[0] == 'OFF'            # > 30 h
    assert decide(95, now + 10 * 3600, now)[0] == 'OFF'             # 5 % unused
    assert decide(98, now + 10 * 3600, now)[0] == 'DONE'
    s, h, w, per, _ = decide(40, now + 29 * 3600, now)
    assert s == 'BURNING' and w == 6 and abs(per - 57 / 6) < 0.01, (s, w, per)
    # BURN-BEHIND: 11-30's real reading - 9 % used, 82.3 h to the reset (51 % of the week gone, 42 points behind) arms now;
    # 34 % used with 132.3 h left (21 % gone: ahead of its clock) stays OFF; 9 points behind stays OFF
    s, h, w, per, _ = decide(9, now + 82.3 * 3600, now)
    assert s == 'BURNING' and w == 17 and abs(per - 88 / 17) < 0.01, (s, w, per)
    assert decide(34, now + 132.3 * 3600, now)[0] == 'OFF'
    assert decide(61, now + 50.4 * 3600, now)[0] == 'OFF'           # 70 % gone, 61 used: 9 points behind stays OFF
    # a row never carries a token or a full label: build one through rows() with the network faked
    global usage
    real = usage
    usage = lambda d: {'seven_day': {'utilization': 50, 'resets_at': '2099-01-01T00:00:00+00:00'}, 'five_hour': {}}
    try:
        with patch(__name__ + '.account_label', return_value='account-fixture'):
            blob = json.dumps(rows())
    finally:
        usage = real
    assert 'sk-ant' not in blob and 'accessToken' not in blob and '@gmail.com' not in blob, blob[:200]
    # a dead sign-in: ~/.claude and ~/.claude-site take ~/.claude-helper's reading (the gb account's one live CLI login,
    # BURN-HELPER-ACCT 11-19); ~/.claude-engine its live session's file
    import tempfile
    global account_label
    real_label, real_files = account_label, dict(LIVE_FILES)
    tmp = os.path.join(tempfile.mkdtemp(), 'live_usage.json')
    json.dump({'read_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'weekly_used_pct': 7,
               'weekly_resets_utc': '2099-01-01T00:00:00+00:00', 'five_hour_used_pct': 6,
               'five_hour_resets_utc': '2099-01-01T00:00:00+00:00'}, open(tmp, 'w'))

    def fake(d):
        if d.endswith('.claude-helper'):
            return {'seven_day': {'utilization': 68, 'resets_at': '2099-01-02T00:00:00+00:00'}, 'five_hour': {}}
        raise urllib.error.HTTPError('https://x', 401, 'm', None, None)
    usage, LIVE_FILES['~/.claude-engine'] = fake, tmp
    account_label = lambda d: 'eng••••la' if d.endswith('engine') else 'dman••••gb'
    try:
        got = {r['config']: r for r in rows()}
        account_label = lambda d: 'other••••x' if d.endswith('.claude') else 'twin••••y'
        separate = next(r for r in rows() if r['config'] == '~/.claude')
        assert separate['mode'] == 'UNKNOWN' and 'signed out' in separate['why'] and 'weekly_used_pct' not in separate, (
            'a signed-out config cannot borrow usage from a different account')
    finally:
        usage, account_label = real, real_label
        LIVE_FILES.clear()
        LIVE_FILES.update(real_files)
    assert set(got) == {'~/.claude-helper', '~/.claude-engine'}, got.keys()      # the gb account shows ONCE, read live
    assert got['~/.claude-helper']['weekly_used_pct'] == 68, got
    # BURN-WHO: each config dir adds its own agent's name to its account's row (here ~/.claude-site's fixture sign-in is the
    # gb account, so site joins that row; on the laptop it is the other account and gets its own row)
    assert got['~/.claude-helper']['who'] == 'engine_helper + engine_helper2 + engine_standin + site', got['~/.claude-helper']['who']
    assert got['~/.claude-engine']['who'] == 'engine', got['~/.claude-engine']['who']
    assert got['~/.claude-engine']['weekly_used_pct'] == 7 and 'live session' in got['~/.claude-engine']['why'], got
    json.dump({'read_at': '2020-01-01T00:00:00Z', 'weekly_used_pct': 7}, open(tmp, 'w'))
    LIVE_FILES['~/.claude-engine'] = tmp
    try:
        assert live_usage('~/.claude-engine', time.time()) is None, 'an old live reading is not used'
        boundary = datetime(2020, 1, 1, 6, tzinfo=timezone.utc).timestamp()
        reading = live_usage('~/.claude-engine', boundary)
        assert reading and reading[0]['seven_day']['utilization'] == 7, 'a live reading exactly six hours old is usable'
    finally:
        LIVE_FILES.clear()
        LIVE_FILES.update(real_files)
    # the alert (11-08): one DM per flip; a blind account alarms from its projected reset; a failed DM retries
    import tempfile
    now = datetime(2026, 11, 7, 12, 0, tzinfo=timezone.utc).timestamp()
    burn = {'config': '~/.a', 'who': 'x', 'account': 'a••', 'mode': 'BURNING', 'weekly_resets_utc': '2026-11-08T05:00Z',
            'hours_to_weekly_reset': 17.0, 'weekly_used_pct': 40, 'budget_per_window_pct': 15.0}
    blind = {'config': '~/.b', 'who': 'y', 'account': 'b••', 'mode': 'UNKNOWN', 'why': 'needs a sign-in'}
    st = {'~/.b': {'reset': '2026-11-01T05:00Z'}}
    got = alerts([dict(burn), dict(blind)], st, now)
    assert [k for k, _, _ in got] == ['BURNING 2026-11-08T05:00Z', 'BLIND 2026-11-08T05:00Z'], got
    assert 'BURN MODE ON' in got[0][2] and 'BURN MODE BLIND' in got[1][2]
    far = datetime(2026, 11, 3, 12, 0, tzinfo=timezone.utc).timestamp()     # 113 h out: no blind alarm yet
    assert alerts([dict(blind)], {'~/.b': {'reset': '2026-11-01T05:00Z'}}, far) == []
    # BLIND-JITTER (site 85412, 11-26): the projected reset jitters by a minute (02:59Z / 03:00Z) and the BLIND key took it
    # whole, so one blind account reached site 6 times in a night; the key rounds to the hour as BURNING's does (11-14)
    jb = alerts([dict(blind)], {'~/.b': {'reset': '2026-11-01T04:59Z'}}, now)
    assert [k for k, _, _ in jb] == ['BLIND 2026-11-08T05:00Z'], jb
    boundary = datetime(2026, 11, 6, 23, tzinfo=timezone.utc).timestamp()
    assert alerts([dict(blind)], {'~/.b': {'reset': '2026-11-01T05:00Z'}}, boundary) == [], (
        'no blind alert at exactly thirty hours')
    with tempfile.TemporaryDirectory() as d:
        p, calls = os.path.join(d, 's.json'), []
        json.dump(st, open(p, 'w', encoding='utf-8'))
        assert all('NOT sent' in x for x in send_alerts([dict(burn)], now, p, say=lambda to, t: False))
        assert len(send_alerts([dict(burn)], now, p, say=lambda to, t: calls.append(to) or True)) == 1
        assert calls == list(ALERT_TO)
        assert send_alerts([dict(burn)], now, p, say=lambda to, t: True) == []      # said once: no repeat
        jit = dict(burn, weekly_resets_utc=_iso(_ts(burn['weekly_resets_utc']) - 60))
        assert send_alerts([jit], now, p, say=lambda to, t: True) == []      # a 1-minute jitter of the reset: no repeat
        assert json.load(open(p, encoding='utf-8'))['~/.a']['said'] == 'BURNING 2026-11-08T05:00Z'
        # BURN-MARKS (site 86739): a blind read in between does not make the next BURNING 'new' (5 DMs in 50 min, 11-27)
        st2 = json.load(open(p, encoding='utf-8')); st2.setdefault('~/.a', {})['reset'] = '2026-11-08T05:00Z'; json.dump(st2, open(p, 'w', encoding='utf-8'))
        flip = dict(burn, mode='UNKNOWN', why='a failed read')
        assert len(send_alerts([flip], now, p, say=lambda to, t: True)) == 1, 'the blind read is said once'
        assert send_alerts([dict(burn)], now, p, say=lambda to, t: True) == [], 'BURNING again after a blind read: no repeat'
        assert send_alerts([flip], now, p, say=lambda to, t: True) == [], 'blind again: no repeat'
    # BURN-MARKS: three configs of ONE account burning -> one DM naming all three seats, not three DMs
    three = [dict(burn, config=c, who=w) for c, w in (('~/.e', 'engine'), ('~/.s', 'site'), ('~/.h', 'helper'))]
    got3 = alerts(three, {}, now)
    assert len(got3) == 1 and 'engine, helper, site' in got3[0][2], got3
    # BURN-LOW (11-25): 98 % used, 34 h to the reset -> one DM naming the agents and the account with room; once per reset
    low = {'config': '~/.g', 'who': 'engine + engine_helper', 'account': 'g••', 'mode': 'DONE', 'weekly_used_pct': 98.0,
           'weekly_resets_utc': '2026-11-09T03:00Z', 'hours_to_weekly_reset': 34.0}
    roomy = {'config': '~/.s', 'who': 'site', 'account': 's••', 'mode': 'OFF', 'weekly_used_pct': 13.0,
             'weekly_resets_utc': '2026-11-11T05:00Z', 'hours_to_weekly_reset': 84.0}
    got = alerts([dict(low), dict(roomy)], {}, now)
    assert [k for k, _, _ in got] == ['LOW 2026-11-09T03:00Z'] and 'engine + engine_helper' in got[0][2] \
        and 'site (s••) has 87% of its week left' in got[0][2], got
    assert alerts([dict(low, hours_to_weekly_reset=5.0), dict(roomy)], {}, now) == [], 'under 6 h to the reset: no LOW'
    assert alerts([dict(low, weekly_used_pct=89.0), dict(roomy)], {}, now) == [], 'under 90 % used: no LOW'
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 's.json')
        assert len(send_alerts([dict(low), dict(roomy)], now, p, say=lambda to, t: True)) == 1
        assert send_alerts([dict(low), dict(roomy)], now, p, say=lambda to, t: True) == [], 'LOW is said once per reset'
        saved = json.load(open(p, encoding='utf-8'))
        assert saved['~/.g'] == {'reset': '2026-11-09T03:00Z', 'low': 'LOW 2026-11-09T03:00Z'}, saved
    paced = pace({'weekly_used_pct': 67.5, 'hours_to_weekly_reset': 10}, [(now - 3600, 65.25), (now, 67.5)], now)
    assert paced['verdict'] == 'ON PACE', 'seventy-five percent of target is on pace'
    slow = pace({'weekly_used_pct': 21.0, 'hours_to_weekly_reset': 15.2}, [(now - 7200, 20.0), (now, 21.0)], now)
    assert slow['verdict'] == SLOW_GAIN and 'push' not in slow['verdict'], slow      # GAIN-TRACE: SLOW aims at gain, not volume
    assert opus_trace([os.path.join(tempfile.gettempdir(), 'b4l-no-projects-%d' % os.getpid())], now) is None, (
        'an absent projects folder is not 0 workflows')
    plog = os.path.join(tempfile.mkdtemp(), 'pace.jsonl')                 # BURN-FREE: the reading keeps its verdict and agents
    pace_record([{'account': 'a••', 'account_key': 'k_selftest', 'who': 'engine + site', 'weekly_used_pct': 53.0,
                  'weekly_resets_utc': '2026-11-08T05:00Z', 'pace': paced}], now, plog)
    got = json.loads(open(plog, encoding='utf-8').read())
    assert got['who'] == 'engine + site' and got['verdict'] == 'ON PACE' and got['account_key'] == 'k_selftest', got
    assert pace_history('a••', '2026-11-08T05:00Z', plog, key='k_selftest') == [(now, 53.0)]
    assert pace_history('a••', '2026-11-08T05:00Z', plog, key='different_key') == []
    # BURN-ESCALATE plants: SLOW + 3 h + 20 % unused -> one line; the same again 10 min later -> none; on pace -> none
    esc = {'config': '~/.e', 'who': 'engine', 'account': 'e••', 'weekly_used_pct': 80.0, 'hours_to_weekly_reset': 3.0}
    slow_esc = dict(esc, pace=pace(esc, [(now - 3600, 79.5), (now, 80.0)], now))
    even_esc = dict(esc, pace=pace(esc, [(now - 3600, 74.5), (now, 80.0)], now))
    assert slow_esc['pace']['verdict'].startswith('SLOW') and even_esc['pace']['verdict'] == 'ON PACE'
    with tempfile.TemporaryDirectory() as d:
        p, raised = os.path.join(d, 'esc.json'), []
        put_line = lambda text: raised.append(text) or True                                 # noqa: E731
        assert escalate([slow_esc], now, p, say=put_line) == raised == [
            'ALARM BURN-SLOW: 20 % of the week unused, 3.0 h to the reset, now 0.50 %/h against 5.67 %/h (engine) - '
            'start the next gain wave'], raised
        assert escalate([slow_esc], now + 600, p, say=put_line)[0].startswith('burn escalate: quiet') and len(raised) == 1
        assert escalate([even_esc], now + 3600, p, say=put_line)[0].startswith('burn escalate: quiet') and len(raised) == 1
    print('burn_modes selftest PASS: masking (no full value), trigger 30 h + 10 % unused, stop 97 %, 6 windows split, alert once per flip, '
          'rows carry no token or full label, BURN-SLOW raised once per 30 min and never on pace')
    return 0


# THE ALERT (admin 11-08 ~04:3xZ: "it didnt alert us on burn mode"). Until 11-08 burn mode only coloured a panel, and an
# account that cannot be read stayed UNKNOWN in silence: ~/.claude-engine (the Sunday 05:00Z account) was UNKNOWN all week,
# so the 11-08 reset passed with no warning. Now one DM per flip, never per run: BURNING once per reset, and BLIND once per
# reset when an unreadable account's projected reset (its last known reset + whole weeks) is under ARM_HOURS away.
ALERT_STATE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'burn_alert_state.json')
ALERT_TO = ('site', 'engine')
LOW_USED, LOW_HOURS = 90.0, 6.0     # BURN-LOW: an account this spent, this far from its reset, warns once per reset
CC = os.path.join(HOME, 'B4L_CommandCenter', 'cc.py')
WEEK_S = 7 * 24 * 3600


def _ts(iso):
    try:
        return datetime.fromisoformat(str(iso).replace('Z', '+00:00')).timestamp()
    except (TypeError, ValueError):
        return None


def _iso(ts):
    return time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime(ts))


def last_known_reset(cfg, st):
    """the account's last weekly reset we ever saw: the alert state first, else the live file even when stale"""
    t = _ts((st.get(cfg) or {}).get('reset'))
    if t:
        return t
    try:
        return _ts(json.load(open(LIVE_FILES.get(cfg) or '', encoding='utf-8')).get('weekly_resets_utc'))
    except (OSError, ValueError, AttributeError):
        return None


def _hour_key(reset):
    """the reset rounded to the hour for an alert's key; an unreadable reset keeps its own text (the kill test k386_g6 caught
    it 11-25: since the 11-14 rounding, one BURNING row with a bad reset raised TypeError and no account's alert went out)"""
    t = _ts(reset)
    return _iso(round(t / 3600.0) * 3600) if t else str(reset)


MARK_FIELD = {'LOW': 'low', 'BURNING': 'said', 'BLIND': 'blind'}


def same_account(rs, cfg):
    """BURN-MARKS (site 86739, 11-27): every config that shares cfg's account - ~/.claude-engine, ~/.claude-site and
    ~/.claude-helper are one account, so one flip went out once per config (3 DMs); they are said together now"""
    acct = next((r.get('account') for r in rs if r['config'] == cfg), None)
    return [r['config'] for r in rs if acct and r.get('account') == acct] or [cfg]


def alerts(rs, st, now):
    """-> [(key, cfg, text)] to send, one per account and kind (cfg: the first config of that account). Pure. Records every readable reset in st (so a later
    blind week still projects) and adds projected_reset_utc to an UNKNOWN row. BURN-MARKS (site 86739): BURNING, BLIND and
    LOW each keep their own mark (MARK_FIELD) on the account (mark_of) - on the flaky link of 11-27 a failed read flipped a
    config to BLIND and the next good read was a 'new' BURNING (helper 23:07, BLIND 23:38, BURNING 23:57, 5 DMs in 50 min)."""
    out, sent = [], set()
    def said(r, key):
        f = MARK_FIELD[key.split(' ')[0]]
        # a state file written before BURN-MARKS holds a BLIND key under 'said': still read as said (no extra DM after the switch)
        return (r.get('account'), key) in sent or any((st.get(c) or {}).get(f) == key or (f == 'blind' and (st.get(c) or {}).get('said') == key)
                                                      for c in same_account(rs, r['config']))
    def seats(r):
        return ', '.join(sorted({str(x.get('who') or x['config']) for x in rs if x.get('account') == r.get('account')})) or r.get('who') or r['config']
    for r in rs:
        cfg = same_account(rs, r['config'])[0]        # AUDIT-FIX 1: the FIRST config of the account, as the docstring says (BURN-MARKS groups them)
        s = st.setdefault(cfg, {})
        if r.get('mode') != 'UNKNOWN' and _ts(r.get('weekly_resets_utc')):
            s['reset'] = r['weekly_resets_utc']
        used, hrs_left = float(r.get('weekly_used_pct') or 0), float(r.get('hours_to_weekly_reset') or 0)
        if r.get('mode') != 'UNKNOWN' and used >= LOW_USED and hrs_left > LOW_HOURS:
            # BURN-LOW (engine 11-25): the gb account reached 98 % with 34 h to its reset and nothing said so - the admin saw
            # it on the usage page. Its agents stop at 100 % until the reset; the DM names them and the account with room.
            key = 'LOW ' + _hour_key(r.get('weekly_resets_utc'))
            if not said(r, key):
                others = sorted((x for x in rs if x.get('account') != r.get('account') and x.get('mode') != 'UNKNOWN'),
                                key=lambda x: float(x.get('weekly_used_pct') or 0))
                room = ('%s (%s) has %.0f%% of its week left: move by /login in the agent\'s own window.'
                        % (others[0].get('who') or others[0]['config'], others[0]['account'],
                           100 - float(others[0].get('weekly_used_pct') or 0)) if others else 'No other account can be read.')
                sent.add((r.get('account'), key))
                out.append((key, cfg, 'ACCOUNT NEARLY SPENT: %s (%s) is at %.0f%% of its week, %.0f h before the reset (%s); at '
                            '100%% they stop until then. %s' % (seats(r), r['account'], used, hrs_left,
                                                                r['weekly_resets_utc'], room)))
        if r.get('mode') == 'BURNING':
            # 11-14 (site 72938): the reset read jitters by a minute (04:59Z / 05:00Z), and each new string was a new
            # key, so site got the same notice every 10 min; the key is the reset rounded to the nearest hour
            key = 'BURNING ' + _hour_key(r.get('weekly_resets_utc'))
            if not said(r, key):
                sent.add((r.get('account'), key))
                out.append((key, cfg, 'BURN MODE ON: %s (%s). The week resets %s, %.0f h from now; %s%% used. Spend about %s%% of '
                            'the week per 5 h window: more agents, subagents and runs now, or the rest is lost at the reset.'
                            % (seats(r), r['account'], r['weekly_resets_utc'], r.get('hours_to_weekly_reset') or 0,
                               r.get('weekly_used_pct'), r.get('budget_per_window_pct'))))
        elif r.get('mode') == 'UNKNOWN':
            t = last_known_reset(cfg, st)
            if not t:
                continue
            while t <= now:
                t += WEEK_S
            r['projected_reset_utc'] = _iso(t)
            hrs = (t - now) / 3600.0
            key = 'BLIND ' + _hour_key(_iso(t))   # BLIND-JITTER (site 85412): the same hour rounding as BURNING (11-14)
            if hrs < ARM_HOURS and not said(r, key):
                sent.add((r.get('account'), key))
                out.append((key, cfg, 'BURN MODE BLIND: %s (%s) cannot be read, and its week should reset %s, %.0f h from now. '
                            'Nobody can tell whether there is unused week to burn. %s' % (seats(r), r['account'], _iso(t),
                                                                                           hrs, r.get('why') or '')))
    return out


def send_alerts(rs, now=None, state_path=None, say=None):
    """send each new alert to ALERT_TO through the hub; a flip is marked said only when one DM got through, so a dead hub
    retries in 10 min. -> printed lines"""
    path = state_path or ALERT_STATE
    try:
        st = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        st = {}
    lines = []
    for key, cfg, text in alerts(rs, st, now or time.time()):
        sent = [to for to in ALERT_TO if (say or _say)(to, text)]
        if sent:
            for c in same_account(rs, cfg):                  # BURN-MARKS: every config of the account, one field per kind
                st.setdefault(c, {})[MARK_FIELD[key.split(' ')[0]]] = key
        lines.append('alert %s %s: %s' % (cfg, key, ('sent to ' + ', '.join(sent)) if sent else 'NOT sent (hub), retried next run'))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(st, f, indent=1)
    _safe_replace(tmp, path)
    return lines


def _say(to, text):
    import subprocess
    try:
        r = subprocess.run([sys.executable, '-X', 'utf8', CC, 'say', '--as', 'engine', '--to', to, '--body', text],
                           capture_output=True, text=True, timeout=90,
                           **({'creationflags': 0x08000000} if os.name == 'nt' else {}))
        return r.returncode == 0
    except Exception:  # noqa: BLE001 - a failed DM is retried next run
        return False


SIDE_BUDGET_S = 200     # the side jobs' share of the job's 300 s limit (the core burn modes take under 10 s)
SIDE_CAP_S = 60         # 11-08: one side job's own cap; token_split never ended in 4 logged runs (128-190 s), and its wait
                        # used the shared 200 s, so the 5 jobs behind it were skipped on every run


def _side_import(mod, fn, args):
    def call():
        m = __import__(mod)
        return getattr(m, fn)(*args)
    return call


SIDE_JOBS = (
             # G3-A3: agent_cards_data left (its feed, agent-cards.json, had no reader).
             # SIDE-FEED-AGES-DUP (engine 12-07 10:2xZ, site 100734 measured the box): feed_age_check left this list - the
             # feed_ages job (jobs.json, every 900 s, since MAP-TRUTH 11-27) already runs it with --publish. Run here too,
             # every 600 s inside job_host_engine, it listed all 11 owners' artifact trees again (engine/: 110,500 entries,
             # 13.7 MB, ~6 s of hub time): 236 of the hub's heaviest calls a day on the box the live bot shares.
             ('broadcast_state', _side_import('broadcast_state', 'run', (['--if-due', '--publish'],))),
             ('backup_night_check', _side_import('backup_night_check', 'run', (['--publish'],))),
             # MAP-RED-ENGINE (engine 11-27): loop_verdicts_copy left with RETIRE-TEST-ONLY f58897ae (11-22: the box loop it copied
             # left 11-15) but this call stayed and failed every run (ModuleNotFoundError in job_host_engine.log)
             ('loop_move_check', _side_import('loop_move_check', 'tick', ('free',))))
# 11-08 (site 68122): token_split is its own job in jobs.json (every 600 s, limit 400 s): it takes 128-190 s, so the 60 s
# side cap here killed it on every pass and its feed went stale


def side_run(name, call, seconds):
    """one side job in a daemon thread: its own line, never the end of the job. A job still running after `seconds` is left
    to die with the process (a daemon thread), so the job ends under its limit."""
    import threading
    box = {}

    def go():
        try:
            call()
            box['ok'] = True
        except (Exception, SystemExit) as e:  # noqa: BLE001 - a side job never stops the burn modes
            box['err'] = '%s: %s' % (type(e).__name__, str(e)[:160])
    th = threading.Thread(target=go, daemon=True)
    th.start()
    th.join(seconds)
    if th.is_alive():
        return '%s: still running after %.0f s, left for the next run' % (name, seconds)
    return '%s failed: %s' % (name, box['err']) if 'err' in box else '%s: done' % name


# BURN-PACE (engine 11-19 11:5xZ, the admin: "you need to see how much weekly session got left and timer with how much time
# left ... and how much you should burn per hours to not burn to fast or not born enogth till the weekly ends"): each
# readable account gets its pace. TARGET = the unused share up to STOP_USED spread over the hours to the reset; ACTUAL = the
# weekly percent's rise per hour over the last PACE_WINDOW_H, from this job's own readings (pace log, one line a run);
# the verdict SLOW (under 70 % of target), ON PACE, or FAST (over 130 %), so the seats on that account push or ease.
PACE_LOG = os.path.join(HOME, 'B4L', 'agents', 'engine', 'burn_pace.jsonl')
PACE_WINDOW_H = 2.0
# GIFT-RESET (engine 12-06, row t_2612061922264ef48d; the admin via site 99589): each Claude account holds a one-time weekly-
# reset gift, to press before GIFT_EXPIRES; pressing zeroes the week's used percent and keeps the reset date. Until it is pressed
# the week has GIFT_PCT more to spend, so the pace target counts it (12-06 18:47Z the engine account read 'FAST: ease' at 82 %
# with 104 h left, the gift unpressed). Pressed = the used percent falls GIFT_PRESS_DROP points under its earlier high on the same
# reset; the pace then reads only the readings after the fall. Past GIFT_EXPIRES an unpressed gift counts nothing.
# B4L_GIFT_EXPIRES='' turns it off; a new gift is a new date here.
GIFT_EXPIRES = os.environ.get('B4L_GIFT_EXPIRES', '2026-12-10T22:00Z')
GIFT_PCT, GIFT_PRESS_DROP = 100.0, 10.0


def gift_read(history, now, expires):
    """-> ({'expires', 'pressed', 'extra_pct'}, the readings after the press) for one account's same-reset history, oldest
    first; (None, history) when no gift is set"""
    if not expires:
        return None, history
    import calendar
    pts, high, cut = sorted(history, key=lambda p: p[0]), None, None   # AUDIT-FIX (T22): same-timestamp readings keep file order
    for i, (_, u) in enumerate(pts):
        if high is not None and u <= high - GIFT_PRESS_DROP:
            cut = i                                       # the last fall wins; the reset date stays, so one history holds both
        high = u if high is None or u > high or cut == i else high
    try:
        exp_t = calendar.timegm(time.strptime(str(expires)[:16], '%Y-%m-%dT%H:%M'))
    except ValueError:
        return None, history
    pressed = cut is not None
    extra = 0.0 if pressed or now >= exp_t else GIFT_PCT
    return {'expires': expires, 'pressed': pressed, 'extra_pct': extra}, (pts[cut:] if pressed else history)


# GAIN-TRACE (engine 11-29, PROBLEM correction:waste t_26112901435294207e; the admin 11-28 1:07 PM local: '"burn-wave11-rsi-
# card-short" ... maybe is a waste? and you burning opus?', and 1:20 PM: "busy with no gain is useless ... keeping the agents
# busy to find a gain, that's healthy"). Measured 11-28: the 20 Opus workflows engine ran from 07:39Z to 18:08Z all carried
# 'OPUS-OK: BURN-1128 (this account's unused week expires ...)' as their only reason and not one named a PROBLEM row or a
# METER line; wave 11 alone was 501 Opus calls on a symptom of the phone-card machine, whose output had no gain. The only
# number steering that spend was this verdict, 'SLOW: push - add seats or heavier rows': an order for VOLUME. An unused
# week is waste too (the admin), so SLOW still says spend it - on gain - and the reading carries the GAIN TRACE of the Opus
# already spent: of the account's Claude workflows with Opus calls in the last TRACE_H, which named a gain target in the
# fleet's checkable forms (a PROBLEM row, or 'METER <m> before=<x>': ready_post's READY-EXTRA-LINES c26a26fa, read by the
# lander and the RSI judge), and the biggest ones that named none, with their OPUS-OK reason.
TRACE_H = 24.0
# GAIN-TRACE-2 (CODEX-VERIFY FAIL on 1ec9e1d8): a PROBLEM row is named by its id, by its title shape ('PROBLEM <key>:
# 3 correction(s)'), or by an interpolation right after the word ('PROBLEM ${it.row}'); an unrelated '${...}' later on the
# line ('No PROBLEM row exists; ${message}') names nothing
# GAIN-TRACE-ROWS (engine 11-29): tonight's targeted workflows named their rows as 'row t_<id>' (correction-fixes'
# "{ row: 't_2611290143514051b6', ... }"; the codex triage wf_5000305a-9e9 only as '- row ${r.row}', the ids reaching its
# agents through its args) and their meters as 'METER fail:...', so the trace read 34 of 36 Opus workflows as naming no
# gain target. A board row id (t_ + 18 hex, nothing more) within 40 characters of a gain word on one line names one, either
# order; so does a METER line in every form ready_post takes ('METER:? <m> before=') or a fail meter ('METER fail:<key>').
ROW_ID = r'\bt_[0-9a-f]{18}(?![0-9A-Za-z_])'
GAIN_WORD = r'(?:\b(?i:rows?|findings?)\b|\b(?:PROBLEM|FIX(?:ES)?|CODEX-VERIFY|READY)\b)'
GAIN_NEGATION = re.compile(r'\b(?:no|not|none|without|unrelated)\b', re.IGNORECASE)
_GAIN_TARGET_RAW = re.compile(r'\bPROBLEM\s+(?:t_\d{6}[0-9a-f]{4,}|\$\{|[\w./:-]+:\s*\d+\s+(?:failure|correction)\(s\))'
                              r'|\bPROBLEM\b[^\n]{0,120}?\bt_\d{6}[0-9a-f]{4,}'
                              r'|' + GAIN_WORD + r'[^\n]{0,40}?' + ROW_ID + r'|' + ROW_ID + r'[^\n]{0,40}?' + GAIN_WORD +
                              r'|\bMETER:?\s+(?:\S+\s+before=|fail:\S)')


class _GainTargetMatcher:
    def search(self, text):
        if not text:
            return None
        for m in _GAIN_TARGET_RAW.finditer(text):
            start = m.start()
            line_start = text.rfind('\n', 0, start)
            line_start = 0 if line_start == -1 else line_start + 1
            prefix = text[line_start:start]
            if GAIN_NEGATION.search(prefix) or GAIN_NEGATION.search(m.group(0)):
                continue
            return m
        return None


GAIN_TARGET = _GainTargetMatcher()
RELAYED_REQUEST = '[Workflow harness — user request]'    # the person's own words, relayed: no target the workflow named
WF_SCRIPT = re.compile(r'^(?P<name>.+)-(?P<wid>wf_[0-9a-f]{8}-[0-9a-f]{3})\.js$')
OPUS_OK_WHY = re.compile(r'OPUS-OK:\s*([^\n`]{1,70})')
SLOW_GAIN = 'SLOW: the week runs out unused - spend it on gain work (a PROBLEM row, a red meter, a strategy candidate), never on volume'


def _opus_calls(path, since, seen, until=None):
    """[(epoch, input tokens, output tokens)] of the Opus calls at or after `since` (and, GAIN-TRACE-ROWS, not after `until`:
    a stamp in the future is no spend yet) in one workflow agent transcript, one per request id (`seen` is shared by the
    workflow's transcripts); an unreadable file or line is skipped, never a crash"""
    out = []
    try:
        with open(path, 'rb') as f:
            for ln in f:
                if b'"usage"' not in ln or b'opus' not in ln.lower():      # GAIN-TRACE-2: 'Claude-Opus-...' counts too
                    continue
                try:
                    d = json.loads(ln)
                except (ValueError, RecursionError):
                    continue
                if not isinstance(d, dict) or d.get('type') != 'assistant':
                    continue
                m = d.get('message') if isinstance(d.get('message'), dict) else {}
                rid, t = d.get('requestId') or m.get('id'), _ts(d.get('timestamp'))
                if 'opus' not in str(m.get('model') or '').lower() or not rid or rid in seen or t is None or t < since:
                    continue
                if until is not None and t > until:
                    continue
                seen.add(rid)
                use = m.get('usage') if isinstance(m.get('usage'), dict) else {}
                try:
                    tin = sum(int(use.get(k) or 0) for k in ('input_tokens', 'cache_creation_input_tokens', 'cache_read_input_tokens'))
                    tout = int(use.get('output_tokens') or 0)
                except (TypeError, ValueError, OverflowError):
                    tin = tout = 0
                out.append((t, tin, tout))
    except OSError:
        pass
    return out


def _agent_task(path, lines=12, cap=200_000):
    """GAIN-TRACE-ROWS: the task text one workflow agent was given - the user messages among the first `lines` of its
    transcript (the script's template strings filled in with the run's args), without the harness's relay of the person's
    request; '' when unreadable, never a crash"""
    out = []
    try:
        with open(path, 'rb') as f:
            for i, ln in enumerate(f):
                if i >= lines:
                    break
                if b'"user"' not in ln:
                    continue
                try:
                    d = json.loads(ln)
                except (ValueError, RecursionError):
                    continue
                if not isinstance(d, dict) or d.get('type') != 'user':
                    continue
                m = d.get('message') if isinstance(d.get('message'), dict) else {}
                c = m.get('content')
                if isinstance(c, list):
                    c = '\n'.join(str(b.get('text') or '') for b in c if isinstance(b, dict) and b.get('type') == 'text')
                if isinstance(c, str) and c and not c.lstrip().startswith(RELAYED_REQUEST):
                    out.append(c[:cap])
    except OSError:
        pass
    return '\n'.join(out)


def _listdir(path):
    try:
        return os.listdir(path)
    except OSError:
        return None


def opus_trace(roots, now, hours=TRACE_H):
    """GAIN-TRACE: {'hours', 'n', 'traced', 'calls', 'untraced_calls', 'untraced': the 5 biggest by calls} of the Claude
    workflows under the config folders' projects roots (<root>/<project>/<session>/subagents/workflows/wf_*) that made Opus
    calls in the last `hours` and not after `now`; a workflow is traced when its script (<session>/workflows/scripts/<name>-
    <wf id>.js) or the task one of its agents was given (GAIN-TRACE-ROWS: the script filled in with its args) names a gain
    target (GAIN_TARGET). None when no root could be listed (absent or denied is not 0)."""
    since, runs, listed = now - hours * 3600, [], False
    # TRACE-DUP (engine 12-03 17:2xZ, measured): site's review-free-engine-watch (wf_818cafc4-eba) sits under both
    # ~/.claude-engine/projects and ~/.claude-site/projects (one session, two config roots on one account), and the trace
    # read it as two workflows: '0 of 2 named a gain target; 328 Opus calls' for one run of 164. A workflow id is one run.
    counted = set()
    for root in roots:
        projs = _listdir(root)
        if projs is None:
            continue
        listed = True
        for proj in projs:
            for sess in _listdir(os.path.join(root, proj)) or []:
                sdir = os.path.join(root, proj, sess)
                wids = _listdir(os.path.join(sdir, 'subagents', 'workflows'))
                if not wids:
                    continue
                scripts = {}
                for f in _listdir(os.path.join(sdir, 'workflows', 'scripts')) or []:
                    m = WF_SCRIPT.match(f)
                    if m:
                        scripts[m.group('wid')] = (m.group('name'), os.path.join(sdir, 'workflows', 'scripts', f))
                for wid in wids:
                    if wid in counted:
                        continue
                    d = os.path.join(sdir, 'subagents', 'workflows', wid)
                    calls, seen, agents = [], set(), []
                    for f in (_listdir(d) or []) if wid.startswith('wf_') else []:
                        p = os.path.join(d, f)
                        try:
                            fresh = f.startswith('agent-') and f.endswith('.jsonl') and os.path.getmtime(p) >= since
                        except OSError:
                            fresh = False
                        if fresh:
                            agents.append(p)
                            calls += _opus_calls(p, since, seen, now)
                    if not calls:
                        continue
                    counted.add(wid)
                    name, sp = scripts.get(wid, ('?', None))
                    text = ''
                    if sp:
                        try:
                            with open(sp, encoding='utf-8', errors='replace') as fh:
                                text = fh.read()
                        except OSError:
                            pass                # an unreadable script names no gain target: the workflow reads untraced
                    why = OPUS_OK_WHY.search(text)
                    gain = bool(GAIN_TARGET.search(text)) or any(GAIN_TARGET.search(_agent_task(p)) for p in agents)
                    runs.append({'wid': wid, 'name': name, 'calls': len(calls), 'in': sum(c[1] for c in calls),
                                 'out': sum(c[2] for c in calls), 'gain': gain,
                                 'why': why.group(1).strip() if why else ''})
    if not listed:
        return None
    runs.sort(key=lambda w: (-w['calls'], w['name']))
    un = [w for w in runs if not w['gain']]
    return {'hours': hours, 'n': len(runs), 'traced': len(runs) - len(un), 'calls': sum(w['calls'] for w in runs),
            'untraced_calls': sum(w['calls'] for w in un), 'untraced': un[:5]}


def trace_roots(row):
    """the projects folders of every config folder whose agent is on this account row (rows() merges one account's
    configs into one row and keeps every agent in 'who')"""
    names = [w.strip() for w in str(row.get('who') or '').split('+')]
    return [os.path.join(os.path.expanduser(c), 'projects') for c, w in AGENT_CONFIGS if w in names]


def slow_verdict(trace):
    """GAIN-TRACE: the SLOW advice. It never says push or heavier rows; when this account's Opus workflows of the last
    TRACE_H named no gain target, it says how many and the biggest, so the next one is aimed at a PROBLEM row or a meter"""
    if not trace or not trace.get('untraced'):
        return SLOW_GAIN
    w = trace['untraced'][0]
    return ('SLOW: spend on gain only - %d of %d Opus workflows in %d h named no gain target (PROBLEM t_<row> or METER <m> '
            'before=<x>), %d of %d Opus calls; biggest %s, %d calls%s' % (
                trace['n'] - trace['traced'], trace['n'], round(trace['hours']), trace['untraced_calls'], trace['calls'],
                w['name'], w['calls'], (', OPUS-OK: ' + w['why'][:50]) if w.get('why') else ''))


def trace_line(trace):
    """GAIN-TRACE: one plain line for the table, '' when there is no trace"""
    if not trace:
        return ''
    s = 'gain: %d of %d Opus workflows in %d h named a gain target; %d of %d Opus calls named none' % (
        trace['traced'], trace['n'], round(trace['hours']), trace['untraced_calls'], trace['calls'])
    if trace.get('untraced'):
        s += ': ' + '; '.join('%s %d%s' % (w['name'], w['calls'], (' (OPUS-OK: %s)' % w['why'][:40]) if w.get('why') else '')
                              for w in trace['untraced'][:3])
    return s


def print_trace(trace):
    s = trace_line(trace)
    if s:
        print('    ' + s)


def pace(row, history, now, trace=None, gift_expires=None):
    """{'left_pct', 'hours_left', 'target_pct_h', 'actual_pct_h', 'verdict'} for one account row, or None when unread.
    history: [(epoch, weekly_used_pct)] of the same account and the same reset, oldest first. trace: opus_trace() of the
    account's configs (GAIN-TRACE), read only by the SLOW verdict. gift_expires: GIFT-RESET, the unpressed gift's expiry (the
    job passes GIFT_EXPIRES); the result then carries 'gift'."""
    used, hrs = row.get('weekly_used_pct'), row.get('hours_to_weekly_reset')
    try:
        used_f, hrs_f = float(used), float(hrs)
    except (TypeError, ValueError):
        return None
    if used is None or not math.isfinite(used_f) or not math.isfinite(hrs_f) or hrs_f <= 0:
        return None                      # AUDIT-FIX (T67): a NaN reading is unread, never NaN figures downstream
    used, hrs = used_f, hrs_f
    gift, history = gift_read(history, now, gift_expires)
    left = max(0.0, STOP_USED - float(used)) + (gift['extra_pct'] if gift else 0.0)
    target = left / hrs
    pts = sorted((t, u) for t, u in history if now - t <= PACE_WINDOW_H * 3600 + 600)   # the log holds reading times
    actual = None
    if len(pts) >= 2 and pts[-1][0] - pts[0][0] >= 1200:
        actual = (pts[-1][1] - pts[0][1]) / ((pts[-1][0] - pts[0][0]) / 3600.0)
    if target <= 0:
        verdict = 'DONE (at the stop line)'          # AUDIT-FIX 10: at the stop line the verdict is DONE, readings or not
    elif actual is None:
        verdict = 'NO PACE YET (needs 20 min of readings)'
    elif actual < 0.7 * target:
        verdict = slow_verdict(trace)              # GAIN-TRACE: was 'SLOW: push - add seats or heavier rows' (volume)
    elif actual > 1.3 * target:
        verdict = 'FAST: ease - the week would run out early'
    else:
        verdict = 'ON PACE'
    out = {'left_pct': round(left, 1), 'hours_left': round(hrs, 1), 'target_pct_h': round(target, 2),
           'actual_pct_h': None if actual is None else round(actual, 2), 'verdict': verdict}
    if gift:
        out['gift'] = gift
        if gift['extra_pct']:
            out['verdict'] += ' (the reset gift is unpressed: +%.0f %% counted until %s)' % (gift['extra_pct'], gift['expires'])
    return out


def same_reset(a, b, tol_s=300):
    """two reset stamps name one reset when they are within tol_s (BURN-KEY-STABLE 12-05: the engine account's reset read
    2026-12-11T03:00Z at 20:11Z and 02:59Z at 20:30Z, and an exact match split its pace history at every flip).
    AUDIT-FIX (T58): identical EMPTY/missing stamps are not one reset; identical non-empty stamps are one
    reset even when unparseable (legacy pace lines carry shorthand reset labels)"""
    if a == b:
        return bool(a)
    try:
        import calendar
        ta, tb = (calendar.timegm(time.strptime(str(x)[:16], '%Y-%m-%dT%H:%M')) for x in (a, b))
    except (TypeError, ValueError):
        return False
    return abs(ta - tb) <= tol_s


def pace_history(account, reset, path=None, key=None):
    out = []
    try:
        with open(path or PACE_LOG, encoding='utf-8') as f:
            for line in f:
                try:
                    d = json.loads(line)
                except ValueError:
                    continue
                if not same_reset(d.get('reset'), reset) or d.get('used') is None:
                    continue
                # BURN-PACE-KEY: if the logged line carries account_key, match against key (when given);
                # otherwise fall back to matching account label for legacy lines or callers without key.
                if key and d.get('account_key'):
                    if d.get('account_key') == key:
                        out.append((float(d['t']), float(d['used'])))
                elif d.get('account') == account:
                    out.append((float(d['t']), float(d['used'])))
    except OSError:
        pass
    return out


def pace_record(rs, now, path=None):
    p = path or PACE_LOG
    try:
        with open(p, 'a', encoding='utf-8') as f:
            for r in rs:
                if r.get('weekly_used_pct') is not None:
                    # AUDIT-M33: the READING's time. A live file kept up to LIVE_MAX_H was logged at every run's time,
                    # so one old reading read as a flat week: 0 %/h, 'SLOW: push', from no new reading at all.
                    # BURN-FREE (engine 11-28): the reading's verdict and its agents, so superleader's cheap_subagents can
                    # tell a BURN call made while engine's week would expire unused (SLOW) from one that spends the week
                    # BURN-PACE-KEY: account_key isolates pace history between distinct accounts sharing a masked label
                    line = {'t': r.get('read_t', now), 'account': r['account'], 'account_key': r.get('account_key'),
                            'reset': r.get('weekly_resets_utc'), 'used': r.get('weekly_used_pct'),
                            'who': r.get('who'), 'verdict': (r.get('pace') or {}).get('verdict')}
                    tr = r.get('opus_trace')
                    if tr:                  # GAIN-TRACE: the record of how much of the burn named a gain, one line a run
                        line['gain'] = {k: tr.get(k) for k in ('hours', 'n', 'traced', 'calls', 'untraced_calls')}   # AUDIT-FIX E2: a partial trace is no crash
                    f.write(json.dumps(line) + '\n')
    except OSError:
        pass


# BURN-ESCALATE (engine 11-28; the admin ~10:4x PM local: "keep eye on the burn meter every 15 minute and escalate the burn
# if necessary"): a mechanism, not a habit. `--escalate` (its own job, every 900 s) reads the same pace --dry reads and,
# when an account's verdict is SLOW with under ESCALATE_HOURS to its reset and over ESCALATE_UNUSED % of its week unused,
# raises ONE line, at most once per ESCALATE_EVERY_S, never on pace. The line goes on one open engine-lane ALARM row
# (phone_idle_alarm's ALARM-ROW path), never a DM: a DM from engine to engine never shows as unread (cc.py concerns(): 'own
# DM is not news'; measured 11-22 in phone_idle_alarm.send), and the jobs speak with engine's token.
ESCALATE_STATE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'burn_escalate_state.json')
ESCALATE_HOURS, ESCALATE_UNUSED, ESCALATE_EVERY_S = 6.0, 10.0, 1800
ESCALATE_TITLE = '[D1] BURN-SLOW ALARM: a paid week runs out unused'


def escalation(rs, st, now):
    """-> (the ALARM line or None, why it is quiet) (pure). One clause per account whose pace is SLOW with under
    ESCALATE_HOURS to its reset and over ESCALATE_UNUSED % of the week unused; quiet within ESCALATE_EVERY_S of the last
    line raised (a stamp in the future is ignored, not obeyed)."""
    parts = []
    for r in rs:
        pc, used = r.get('pace') or {}, r.get('weekly_used_pct')
        if used is None or not str(pc.get('verdict') or '').startswith('SLOW'):
            continue
        unused, hrs = 100.0 - float(used), float(pc.get('hours_left') or 0)
        if 0 < hrs < ESCALATE_HOURS and unused > ESCALATE_UNUSED:
            parts.append('%.0f %% of the week unused, %.1f h to the reset, now %.2f %%/h against %.2f %%/h (%s)' % (
                unused, hrs, float(pc.get('actual_pct_h') or 0), float(pc.get('target_pct_h') or 0),
                r.get('who') or r.get('config')))
    if not parts:
        return None, 'no week is SLOW with under %.0f h to its reset and over %.0f %% unused' % (ESCALATE_HOURS, ESCALATE_UNUSED)
    try:
        last = float(st.get('last') or 0)
    except (TypeError, ValueError):
        last = 0.0
    if last and 0 <= now - last < ESCALATE_EVERY_S:
        return None, 'raised %d min ago (at most once per %d min)' % ((now - last) // 60, ESCALATE_EVERY_S // 60)
    return 'ALARM BURN-SLOW: ' + '; '.join(parts) + ' - start the next gain wave', ''


def alarm_row(text, hub=None):
    """the BURN-SLOW line as a note on its one open engine-lane row (filed when there is none) -> the row id"""
    import phone_idle_alarm
    return phone_idle_alarm.send(text, hub=hub, title=ESCALATE_TITLE)


def escalate(rs, now=None, state_path=None, say=None):
    """BURN-ESCALATE: raise escalation()'s line through `say` (default: alarm_row). It is marked raised only when `say`
    answers truthy, so a dead hub is tried again at the next run; a quiet run writes nothing. -> printed lines"""
    now = time.time() if now is None else now
    path = state_path or ESCALATE_STATE
    try:
        with open(path, encoding='utf-8') as f:
            st = json.load(f)
    except (OSError, ValueError):
        st = {}
    text, why = escalation(rs, st if isinstance(st, dict) else {}, now)
    if not text:
        return ['burn escalate: quiet - ' + why]
    try:
        ok = (say or alarm_row)(text)
    except (Exception, SystemExit) as e:  # noqa: BLE001 - cc.Hub() exits with no token; an unsent alarm is tried next run
        return ['burn escalate: NOT sent (%s), tried again next run: %s' % (type(e).__name__, text)]
    if not ok:
        return ['burn escalate: NOT sent, tried again next run: ' + text]
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        tmp = path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump({'last': now, 'at': _iso(now), 'text': text}, f)
        _safe_replace(tmp, path)
    except OSError as e:            # the line went out; only its 30-min mark is lost, and the job says so
        return [text, 'burn escalate: the mark was not kept (%s): the next run may raise it again' % type(e).__name__]
    return [text]


def gift_arm(row):
    """GIFT-ARMS (the admin 12-06 ~6:3x PM local via site 100171: "you are on burn mode because we have weekly session reset to
    use"): an account whose reset gift is unpressed (before its expiry), or pressed with its refill not yet spent (used under
    STOP_USED), is BURNING whatever the 30 h trigger says, so the paid agents' own rules (sub-agents, waves) read burn mode on."""
    g = (row.get('pace') or {}).get('gift')
    if not g or row.get('mode') in ('BURNING', 'DONE'):
        return row
    used = row.get('weekly_used_pct')
    if g.get('extra_pct') or (g.get('pressed') and used is not None and float(used) < STOP_USED):
        left = (row.get('pace') or {}).get('left_pct') or 0.0
        wins = max(1, math.ceil(float(row.get('hours_to_weekly_reset') or WINDOW_H) / WINDOW_H))
        row['mode'] = 'BURNING'
        row['budget_per_window_pct'] = round(left / wins, 1)   # BURN-GIFT-BUDGET: the number the why text quotes, not the OFF 0.0
        row['why'] = ('the reset gift is unpressed (until %s): %.0f %% of a week to use, about %.0f %% per 5 h window'
                      % (g.get('expires'), left, left / wins) if g.get('extra_pct') else
                      'the reset gift was pressed and its refill is unspent (%.0f %% used): burn until the reset' % float(used))
    return row


def paced_rows(trace=True):
    """rows() with each readable account's pace (and with `trace`, its GAIN-TRACE): the one reading the table, the publish
    and --escalate share. -> (rows, now)"""
    rs = rows()
    now = time.time()
    for r in rs:
        if trace and r.get('weekly_used_pct') is not None:     # GAIN-TRACE: only a readable account gets a pace to aim
            r['opus_trace'] = opus_trace(trace_roots(r), now)
        r['pace'] = pace(r, pace_history(r['account'], r.get('weekly_resets_utc'), key=r.get('account_key')) + (
            [(r.get('read_t', now), float(r['weekly_used_pct']))] if r.get('weekly_used_pct') is not None else []), now,
            r.get('opus_trace'), gift_expires=GIFT_EXPIRES)
        gift_arm(r)
    return rs, now


def main():
    if '--selftest' in sys.argv:
        return selftest()
    if '--escalate' in sys.argv:
        # BURN-ESCALATE: no gain trace (it only words a SLOW verdict, never makes one), no pace line, no alert, no publish
        rs, now = paced_rows(trace=False)
        for line in escalate(rs, now):
            print(line)
        return 0
    rs, now = paced_rows()
    prs = provider_rows(now)
    all_rows = rs + prs
    if '--dry' not in sys.argv:
        pace_record(rs, now)
    for r in all_rows:
        if r.get('provider'):
            # BURN-METER-ALL provider entry: provider, agents, used_pct or balance, source
            print('%-30s %-14s %-17s %-9s %s | %s | %s' % (
                r['provider'], '+'.join(r.get('agents') or []), r.get('config') or '',
                'PROVIDER', ('weekly %.0f%%' % r['used_pct']) if r.get('used_pct') is not None
                else ('balance $%s' % r['balance']) if r.get('balance') is not None
                else 'not metered',
                r.get('resets_at') or 'null', r.get('source', '')))
        else:
            # PLAIN-NAMES (retro 11-28; the admin 2:41 AM local: "what accounts? ... and what agents?"): the agents and the config
            # folder lead the line - they used to come last, after a long why, and were cut off, so 'two accounts' went out unnamed
            print('%-30s %-14s %-17s %-9s weekly %5s%% reset %s (%sh, %s windows) | 5h %s%% | %s' % (
                r['who'], r['account'], r.get('config'), r.get('mode'), r.get('weekly_used_pct'), r.get('weekly_resets_utc'),
                r.get('hours_to_weekly_reset'), r.get('windows_left'), r.get('five_hour_used_pct'), r.get('why')))
        pc = r.get('pace')
        if pc:
            print('    pace: %s %% of the week left, %s h to the reset -> burn %s %%/h; now %s %%/h -> %s' % (
                pc['left_pct'], pc['hours_left'], pc['target_pct_h'],
                '?' if pc['actual_pct_h'] is None else pc['actual_pct_h'], pc['verdict']))
        print_trace(r.get('opus_trace'))
    if '--dry' not in sys.argv:
        import fleet_lanes as FL
        doc = {'schema': 'b4l.burn_modes/1', 'generated_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
               'rule': 'ARMED when the weekly reset is < %.0f h away and >= %.0f %% of the week is unused; split over the '
                       '5 h windows left; stop at %.0f %% or the reset. Paid = efficient; free/preview = uncapped sub-agents.'
                       % (ARM_HOURS, ARM_UNUSED, STOP_USED),
               'accounts': all_rows}
        for line in send_alerts(rs):            # before the publish: it also adds projected_reset_utc to a blind row
            print(line)
        try:                                    # a slow hub costs this one artifact, never the side jobs' feeds
            FL.api('/api/artifacts', {'type': 'reference', 'slug': 'burn-modes', 'ext': 'json', 'title': 'safe burn modes',
                                      'body': json.dumps(doc, indent=1, ensure_ascii=False)})
            print('published engine/current/reference/burn-modes.json (masked)')
        except Exception as e:  # noqa: BLE001
            print('publish failed (%s), next run in 10 min' % type(e).__name__)
        # the side jobs that ride this job's 10 minutes, each in a daemon thread under one deadline (SIDE_BUDGET_S): 11-07 01:0xZ
        # (engine) the job was KILLED at its 300 s limit on 82 of 142 runs on 11-06 (site's doctor), while a run takes 40-150 s;
        # one stalled hub or VM read held the whole job. A side job past the deadline is named and left; it runs again in 10 min.
        t0 = time.time()
        for name, call in SIDE_JOBS:
            left = SIDE_BUDGET_S - (time.time() - t0)
            if left <= 5:
                print('%s skipped: the side jobs used their %d s' % (name, SIDE_BUDGET_S))
                continue
            print(side_run(name, call, min(left, SIDE_CAP_S)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
