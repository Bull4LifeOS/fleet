#!/usr/bin/env python3
"""plan_usage_feed: every paid plan's use against its allowance, and whether we burn it too fast (PLAN-USAGE, engine 11-23).

The admin 11-23 ~03:1xZ: "you allready build a system to monitor the daily usead on the open code accounts so you will
not burn them to fast .. you should improve that tool and expened it to all plans account we have expecet the cludia
ones". The OpenCode part exists (burn_meter_laptop.opencode_usage: each Go key's 5 h / week / 30-day dollars against
go_models.json's allowances). This feed adds every other paid plan, each from its own provider's free reading, and one
verdict per plan:
  too fast   it runs out before its window resets (a Go window at 80 %+, a balance with under 7 days left at this pace,
             a monthly plan well ahead of its month, a capped key at 80 %+ of today's cap)
  on pace    it lasts its window
  slow       a monthly plan far behind its month: paid quota that will be wasted
  unknown    no reading; `problems` says the one step that gives one

Sources (names only - no key value is read here):
  OpenCode Go keys      burn_meter_laptop.opencode_usage()                         (polaris, capella, antares)
  DeepSeek (forge)      key_rollcall.py --json: api.deepseek.com/user/balance, on the box; the spend per day is the
                        drop between this feed's own readings (records/plan_balances.jsonl)
  OpenRouter credit     key_rollcall.py --json: openrouter.ai/api/v1/key usage and limit (keys with a limit only)
  Alibaba Token Plan    engine/current/data/alibaba-plan.json (alibaba_plan_feed.py, bl usage token-plan) (atlas)
  OpenAI key            the hub's paid meter, GET /api/v2/llm/paid - the one count of that key (site 11-23)
  Google plan           no reading yet (gemini_paid on Antigravity): named in problems
Claude accounts are not here: the admin moves those by hand.

    python -X utf8 -B tools/plan_usage_feed.py            one reading, published as engine/current/data/plans-usage.json
    python -X utf8 -B tools/plan_usage_feed.py --dry      the reading, printed, nothing written
    python -X utf8 -B tools/plan_usage_feed.py --selftest
"""
import calendar
import json
import math
import os
import subprocess
import sys
import time
from datetime import datetime, timezone

HOME = os.path.expanduser('~')
CC = os.path.join(HOME, 'B4L_CommandCenter')
HISTORY = os.path.join(HOME, 'B4L', 'agents', 'engine', 'records', 'plan_balances.jsonl')
SLUG = 'plans-usage'
GO_SEATS = {1: 'polaris', 2: 'capella', 3: 'antares'}
FAST_PCT = 80.0           # a window this full is burning too fast (burn_meter_laptop.OC_STEALTH_AT)
LOW_DAYS = 7.0            # a balance that lasts fewer days than this at today's pace is burning too fast
AHEAD_PTS = 15.0          # a monthly plan this many points ahead of its month is too fast; behind by 2x this, slow


def _iso(t):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t))


def go_plans(oc_rows):
    """one plan per OpenCode Go key: the fullest paid model window decides"""
    out = []
    for r in oc_rows or []:
        if not r.get('go'):
            continue
        worst = {'five_hour': None, 'week': None, 'month': None}   # AUDIT-FIX +1 (T71): a NaN/inf/garbage pct is MISSING (None), never 0 % by default
        usd30 = 0.0
        for m in r.get('models') or []:
            if m.get('free'):
                continue
            for w, p in (m.get('used_pct') or {}).items():
                if w in worst and p is not None:
                    try:
                        fv = float(p)
                    except (TypeError, ValueError, OverflowError):
                        continue
                    if math.isfinite(fv) and fv >= 0 and (worst[w] is None or fv > worst[w]):
                        worst[w] = fv
            usd30 += _balance(((m.get('windows') or {}).get('month') or {}).get('usd'))   # AUDIT-FIX +1 (T71): a NaN usd passed `or 0` and poisoned usd_30d; _balance reads it 0
        # MONTH-FAST (forge 12-03, row t_261203150434fe33f3): the month is a window like the other two - FAST_PCT's own
        # meaning ('a window this full is burning too fast', :41) decides it too; the second 90.0 threshold had no
        # plant and read a Go month at 80-89 % as on pace.
        fast = any(v is not None and v >= FAST_PCT for v in worst.values())
        seat = GO_SEATS.get(r.get('key'), r.get('agent'))

        def _pct(v):
            return '?' if v is None else '%.0f %%' % v

        pace = 'unknown' if all(v is None for v in worst.values()) else 'too fast' if fast else 'on pace'
        out.append({'plan': 'OpenCode Go key %s' % r.get('key'), 'provider': 'OpenCode Go', 'seats': [seat],
                    'used': {'usd_30d': round(usd30, 2), 'pct': worst}, 'pace': pace,
                    'words': '%s: %s of its 30-day allowance, week %s, 5 h %s' % (
                        seat, _pct(worst['month']), _pct(worst['week']), _pct(worst['five_hour'])),
                    'source': 'burn_meter_laptop.opencode_usage (opencode.db + go_models.json)', 'problems': []})
    return out


def balance_plan(provider, key, balance, history, now, seats):
    """a prepaid balance: its spend per day is the drop between our own readings over the last 7 days (a top-up, a
    rise, is left out); days left = balance / spend per day"""
    pts = sorted((h['t'], float(h['balance'])) for h in history
                 if h.get('provider') == provider and h.get('key') == key and h.get('balance') is not None
                 and now - 7 * 86400 <= h['t'] <= now)
    spent, span = 0.0, 0.0
    for (t0, b0), (t1, b1) in zip(pts, pts[1:]):
        if b1 <= b0:                                             # AUDIT-FIX: a top-up (rise) interval is left out of span too, not just of spent - counting its time diluted spend/day
            spent += b0 - b1
            span += t1 - t0
    per_day = spent / (span / 86400.0) if span >= 6 * 3600 else None
    if balance is None:                                          # AUDIT-FIX: no current balance is unknown pace, never a TypeError at $%.2f
        return {'plan': provider, 'provider': provider, 'seats': seats,
                'used': {'balance_usd': None,
                         'spend_per_day_usd': None if per_day is None else round(per_day, 3), 'days_left': None},
                'pace': 'unknown',
                'words': '%s: no balance reading' % provider + ('; spends $%.2f a day' % per_day if per_day else ''),
                'source': 'key_rollcall.py --json (the provider\'s own balance) + records/plan_balances.jsonl',
                'problems': []}
    days = (balance / per_day) if per_day and per_day > 0 else (0.0 if per_day == 0 and balance == 0 else None)
    pace = 'unknown' if per_day is None else ('too fast' if days is not None and days < LOW_DAYS else 'on pace')
    words = '%s: $%.2f left' % (provider, balance) + (
        '; spends $%.2f a day, %.0f days left' % (per_day, days) if days is not None else
        '; no spend measured over %.0f h' % (span / 3600.0) if per_day == 0 else
        '; the spend per day is measured after 6 h of readings')
    return {'plan': provider, 'provider': provider, 'seats': seats, 'used': {'balance_usd': balance,
            'spend_per_day_usd': None if per_day is None else round(per_day, 3),
            'days_left': None if days is None else round(days, 1)}, 'pace': pace, 'words': words,
            'source': 'key_rollcall.py --json (the provider\'s own balance) + records/plan_balances.jsonl', 'problems': []}


def credit_plans(rows):
    """OpenRouter keys with a credit limit: usage against the limit"""
    out = []
    for r in rows or []:
        d = r.get('detail')
        d = json.loads(d) if isinstance(d, str) and d.startswith('{') else (d if isinstance(d, dict) else {})
        limit = _balance(d.get('limit'))                 # AUDIT-FIX +1 (T71): a NaN/inf limit is no limit (skipped), like missing/0
        if r.get('provider') != 'OpenRouter' or not limit:
            continue
        usage = _balance(d.get('usage'))                 # AUDIT-FIX 14 + T71: the pct's normalized value, never raw None or NaN
        pct = 100.0 * usage / limit
        out.append({'plan': 'OpenRouter credit %s' % r.get('key'), 'provider': 'OpenRouter', 'seats': [],
                    'used': {'usd': usage, 'limit_usd': d.get('limit'), 'pct': round(pct, 1)},
                    'pace': 'too fast' if pct >= FAST_PCT else 'on pace',
                    'words': '%s: $%.2f of its $%s limit (%.0f %%)' % (r.get('key'), usage, d.get('limit'), pct),
                    'source': 'key_rollcall.py --json (openrouter.ai/api/v1/key)', 'problems': []})
    return out


def monthly_plan(doc, now, name, seats):
    """a plan with a month window (Alibaba Token Plan): used % against the share of its month gone"""
    doc = doc or {}
    used, reset = doc.get('used_pct'), doc.get('reset_at')
    base = {'plan': name, 'provider': name, 'seats': seats, 'source': 'engine/current/data/alibaba-plan.json',
            'problems': list(doc.get('problems') or ([] if doc else ['no reading published yet']))}
    try:
        used = float(used)
    except (TypeError, ValueError, OverflowError):
        used = None
    if used is None or not math.isfinite(used) or not reset:   # AUDIT-FIX: a NaN used_pct is missing, never 'on pace' by fall-through
        return dict(base, used={}, pace='unknown', words='%s: no reading (%s)' % (name, (base['problems'] or ['-'])[0][:90]))
    try:
        dt = datetime.fromisoformat(str(reset).replace('Z', '+00:00'))
        r = dt.timestamp()
    except ValueError:
        return dict(base, used={'pct': used}, pace='unknown', words='%s: %.0f %% used, reset time unreadable' % (name, used))
    # AUDIT-FIX 13: the actual length of the reset's month, not a fixed 30-day month (a 31-day December read 10 % at
    # 2026-12-04 instead of 12.9 %); a reset at the next month's first instant uses the month that is ending.
    month_len = calendar.monthrange(dt.year, dt.month)[1]
    if dt.day == 1 and dt.hour == 0 and dt.minute == 0 and dt.second == 0:
        py, pm = (dt.year - 1, 12) if dt.month == 1 else (dt.year, dt.month - 1)
        month_len = calendar.monthrange(py, pm)[1]
    gone = max(0.0, min(100.0, 100.0 * (1 - (r - now) / (month_len * 86400.0))))
    pace = 'too fast' if used > gone + AHEAD_PTS else 'slow' if used < gone - 2 * AHEAD_PTS else 'on pace'
    return dict(base, used={'pct': used, 'month_gone_pct': round(gone, 1), 'reset_at': reset}, pace=pace,
                words='%s: %.0f %% used with %.0f %% of its month gone' % (name, used, gone))


def openai_plan(paid):
    """the paid GPT key from the hub's paid meter (its one count): today against its cap"""
    k = next((x for x in (paid or {}).get('keys') or [] if x.get('key_name') == 'OPENAI_API_KEY'), None)
    if not k:
        answered = isinstance(paid, dict) and isinstance(paid.get('keys'), list)   # AUDIT-FIX +1 (T48): an answered meter with no OpenAI row is not a silent meter
        return {'plan': 'OpenAI key', 'provider': 'OpenAI', 'seats': [], 'used': {}, 'pace': 'unknown',
                'words': 'OpenAI key: the paid meter has no row for it' if answered else 'OpenAI key: the paid meter did not answer',
                'source': 'GET /api/v2/llm/paid',
                'problems': ['the paid meter has no row for the OpenAI key'] if answered else ['the paid meter did not answer']}
    today = _balance(((k.get('today') or {}).get('usd')))   # AUDIT-FIX: NaN/garbage today spend is 0, never $nan paced 'on pace'
    cap = k.get('cap_usd') or (paid or {}).get('cap_usd')
    pct = 100.0 * today / float(cap) if cap else None
    return {'plan': 'OpenAI key', 'provider': 'OpenAI', 'seats': [], 'used': {
            'today_usd': today, 'week_usd': _balance((k.get('week') or {}).get('usd')), 'cap_usd': cap,
            'calls_today': (k.get('today') or {}).get('calls') or 0},
            'pace': 'unknown' if pct is None else 'too fast' if pct >= FAST_PCT else 'on pace',
            'words': 'OpenAI key: $%.2f today%s, %s calls' % (today, (' of its $%s cap' % cap) if cap else ' (no cap set)',
                                                              (k.get('today') or {}).get('calls') or 0),   # AUDIT-FIX: the same 0 default calls_today uses, never 'None calls'
            'source': 'GET /api/v2/llm/paid (b4l.paid_usage/1)', 'problems': [] if cap else ['no daily cap set yet']}


# FREE-PROVIDERS (the admin 11-23 03:2xZ: "you talked only on 3-4 provider ... or we just never reach to full usage
# beacuse we dont run enogth agents on the free fleet?"). Every free call walks the door's chain, and the door logs each
# step as provider|model|result. Measured 24 h to 03:2xZ: 8,952 calls; google-a1..a3 rate-limited ~350 each against ~45
# answers, openrouter-a1..a4 rate-limited more than they answered: FULL from the phones alone. opencode-go, vercel and
# orca answered 89 % with almost no limit; nvidia timed out 1,522 times against 448 answers: SLOW, not full.
WALK_BOX = r'''
import collections, json, re, sys, time
since = time.strftime("%Y-%m-%dT%H:%M", time.gmtime(time.time() - 86400))
prov = collections.defaultdict(collections.Counter)
mod = collections.defaultdict(collections.Counter)
for ln in open("llm_door.log", encoding="utf-8", errors="replace"):
    if ln[:16] < since or " walk=" not in ln:
        continue
    for p in re.split(r"\s*;\s*", ln.split(" walk=", 1)[1].strip()):
        a = p.split("|")
        if len(a) >= 3:
            prov[a[0]][a[-1][:24]] += 1
            mod[a[0] + "|" + a[1]][a[-1][:24]] += 1
out = dict(prov)
out["@models"] = mod
print(json.dumps(out))
'''


def read_walks():
    """the door's 24 h of walk steps per provider, read on the box (the door's own log); {} when it cannot be read"""
    try:
        p = subprocess.run(['ssh', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=15', 'b4l-vultr',
                            'cd ~/command_center && python3 -I -'], input=WALK_BOX.encode(), capture_output=True,
                           timeout=180)
        return json.loads(p.stdout.decode('utf-8', 'replace').strip().splitlines()[-1])
    except Exception:                                                      # noqa: BLE001
        return {}


def _count(v):
    """a non-negative integer count, or 0 when the reading is missing/NaN/not a number (AUDIT-FIX 9)"""
    try:
        n = int(v) if isinstance(v, int) else int(float(v))   # AUDIT-FIX: a huge int keeps its exact value (float() lost it past 2**53 / 0 at 10**400)
    except (TypeError, ValueError, OverflowError):
        return 0
    return n if n >= 0 else 0


def free_providers(walks):
    """one row per free provider: its answers, its refusals by limit and its timeouts over 24 h, and whether we already
    use it to its limit (full), it times out more than it answers (slow), or it has room"""
    out = []
    walks = dict(walks or {})
    models = walks.pop('@models', None) or {}                # 'provider|model' -> its results (older walks have none)
    for prov, c in sorted(walks.items(), key=lambda kv: -sum(_count(x) for x in kv[1].values())):
        okn, lim = _count(c.get('ok')), _count(c.get('rate-limited')) + _count(c.get('key_refused'))
        slow = _count(c.get('no_answer_in_time'))
        state = ('unknown' if okn == 0 and lim == 0 and slow == 0
                 else 'full' if lim >= max(okn, 1) else 'slow' if slow > okn else 'room')
        # MODEL-ROOM (engine_helper 11-27, row t_261127141337f10c5f): a provider is full only when EVERY model the door tried on
        # it is refused. 11-27: openrouter-a1..a4 read 'full' (2 answers, 70 refusals) because the door asks gemma-4-31b-it:free
        # first and Google AI Studio rate-limits it upstream, while ernie-5.5-flash-preview:free and nemotron-3-ultra:free
        # answered a direct call on the same keys; router_agents.primary_route then moved all four seats' primary off
        # OpenRouter onto the chain's first Google route, and no seat called OpenRouter for 24 h.
        room = sorted(m.split('|', 1)[1] for m, mc in models.items() if m.split('|', 1)[0] == prov
                      and _count(mc.get('ok')) > _count(mc.get('rate-limited')) + _count(mc.get('key_refused')))
        tried = {m.split('|', 1)[1] for m, mc in models.items() if m.split('|', 1)[0] == prov
                 and sum(_count(x) for x in mc.values())}
        # FULL-NEEDS-MODELS (11-27, same row family): the door asks a2..a4 only gemma (and ling) - both refused upstream - so a
        # key refused on one or two models is not proven full (a quota is per model upstream); full needs FULL_MIN_MODELS tried
        if state == 'full' and room:
            state = 'room'
        elif state == 'full' and tried and len(tried) < FULL_MIN_MODELS:
            # PROVIDER-TABLES-2-A (atlas's review of 12485fdb): "refused on fewer than 3 models" is NOT proof of room - nothing answered
            # there. 'unknown' = not proven full, not proven free: router_agents keeps the router's own key first (it is not
            # 'full') while no consumer counts it as a provider with room (primary_route's room list, the page's room tally)
            state = 'unknown'
        row = {'provider': prov, 'ok': okn, 'refused_by_limit': lim, 'timed_out': slow,
               'other': sum(_count(x) for x in c.values()) - okn - lim - slow, 'state': state}
        if room:
            row['answering_models'] = room
        # REFUSED-MODELS: the models the door tried here and was refused more than answered (3+ refusals): a seat must not OPEN on
        # one (router_agents.primary_model) - gemma-4-31b-it:free is rate-limited upstream while particle-1:free answers
        ref = sorted(m.split('|', 1)[1] for m, mc in models.items() if m.split('|', 1)[0] == prov
                     and _count(mc.get('rate-limited')) + _count(mc.get('key_refused')) >= 3
                     and _count(mc.get('rate-limited')) + _count(mc.get('key_refused')) > _count(mc.get('ok')))
        if ref:
            row['refused_models'] = ref
        out.append(row)
    return out


NOUS_MODELS = 'https://inference-api.nousresearch.com/v1/models'
FULL_MIN_MODELS = 3       # a provider is 'full' only after this many of its models were tried and refused (when per-model walks exist)
PRICE_MAX_USD = 1e6       # a price per token above this is not a price


def _usd_per_token(v):
    """one price per token: finite and above zero, else skipped - NaN, negative and garbage never become a USD price"""
    try:
        f = float(v)
    except (TypeError, ValueError, OverflowError):     # AUDIT-FIX 7: 10**400 must be skipped, not raised
        return None
    if not math.isfinite(f) or f <= 0.0 or f > PRICE_MAX_USD:
        return None
    return f


def nous_prices():
    """{model id: {prompt, completion, input_cache_read} USD per token} from Nous's PUBLIC model list (no key: key_rollcall
    notes the list answers without one); {} when it cannot be read - then no dollar figure, never a guess"""
    try:
        import urllib.request
        with urllib.request.urlopen(urllib.request.Request(NOUS_MODELS, headers={'User-Agent': 'curl/8.4.0'}),
                                    timeout=30) as r:
            d = json.loads(r.read())
        out = {}
        for m in (d.get('data') or []):
            if not isinstance(m, dict):           # a non-object model never discards the valid ones
                continue
            mid = m.get('id')
            pricing = m.get('pricing') or {}
            if not isinstance(mid, str) or not mid or not isinstance(pricing, dict):
                continue
            prices = {}
            for k in ('prompt', 'completion', 'input_cache_read'):
                p = _usd_per_token(pricing.get(k))
                if p is not None:
                    prices[k] = p
            if prices:
                out[mid] = prices
        return out
    except Exception:                                                      # noqa: BLE001
        return {}


def nous_paid_plan(oc_rows, prices=None):
    """NOUS-PAID (engine 11-23 03:4xZ, measured): the paid Nous key is the OpenCode seats' night step after the Go limit
    (agent_ctl's 'nouspaid' route, engine's 11-13 design), and nothing metered it: 1,063 + 1,987 + 1,996 replies this week,
    ~19.6 M tokens in. Nous gives no read-only balance endpoint (key_rollcall skips NOUS), so the count is our own calls
    from each seat's opencode.db; the price per token is not read yet, so no dollar figure is made up."""
    tot, usd = {}, {}
    unpriced, week_unpriced = set(), set()
    seats = []
    for r in oc_rows or []:
        for m in r.get('models') or []:
            name = str(m.get('model') or '')
            if not name.startswith('nouspaid/'):
                continue
            seats.append(GO_SEATS.get(r.get('key'), r.get('agent')))
            p = (prices or {}).get(name.split('/', 1)[1])          # 'nouspaid/deepseek/x' -> 'deepseek/x'
            if not p:
                unpriced.add(name)
                if 'week' in (m.get('windows') or {}):
                    week_unpriced.add(name)
            for w, v in (m.get('windows') or {}).items():
                v = v or {}
                t = tot.setdefault(w, {'replies': 0, 'input': 0, 'output': 0, 'reasoning': 0, 'cache_read': 0})
                for k in t:
                    t[k] += int(v.get(k) or 0)
                if p:                                              # reasoning is billed as completion tokens
                    usd[w] = usd.get(w, 0.0) + (int(v.get('input') or 0) * p.get('prompt', 0)
                                                + (int(v.get('output') or 0) + int(v.get('reasoning') or 0)) * p.get('completion', 0)
                                                + int(v.get('cache_read') or 0) * p.get('input_cache_read', 0))
    if not tot:
        return None
    wk = tot.get('week') or {}
    priced_week = 'week' in usd and not week_unpriced
    if priced_week:
        cost = ', $%.2f this week at Nous\'s list price' % usd['week']
    elif 'week' in usd:
        cost = ', $%.2f this week priced (partial: %s unpriced)' % (usd['week'], ', '.join(sorted(week_unpriced)))
    else:
        cost = ''
    problems = ['no balance endpoint: spend from our own calls, no budget to pace against']
    if unpriced:
        problems.append('no list price for %s: dollar figures are partial' % ', '.join(sorted(unpriced)))
    elif not usd:
        problems.append('the price list did not answer: tokens only')
    return {'plan': 'Nous paid key', 'provider': 'Nous', 'seats': sorted(set(seats)),
            'used': {'tokens': tot, 'usd': {w: round(x, 2) for w, x in usd.items()} if usd else None},
            'pace': 'unknown',
            'words': 'Nous paid key: %d replies this week, %.1f M tokens in, %.2f M out%s (the night step after the Go limit)'
                     % (wk.get('replies', 0), wk.get('input', 0) / 1e6, wk.get('output', 0) / 1e6, cost),
            'source': 'each OpenCode seat\'s opencode.db (burn_meter_laptop.opencode_usage), models nouspaid/*; prices: '
                      + NOUS_MODELS + ' (public)',
            'problems': problems}


# CODEX-PLUS (engine 11-24 08:3xZ, the admin 3:2x AM local with a screenshot of Codex's usage: "you gpt burn meter is
# wrong.. because we have 100%"): the ChatGPT Plus plan Codex is logged in with (~/.codex/auth.json auth_mode chatgpt)
# is its own allowance - a 5-hour and a weekly window - apart from the API key's credit balance (0 credits). The feed
# showed only the key, and engine's notes read "no credits" as "no GPT". Codex writes each session's rate limits into
# ~/.codex/sessions/YYYY/MM/DD/rollout-*.jsonl(.zst): primary = the 5 h window, secondary = the week, used_percent and
# resets_at. A window whose resets_at passed is 0 % used. No session in the last day with room left is quota bought and
# unused: 'slow'.
CODEX_DIR = os.path.join(HOME, '.codex')
CODEX_IDLE_S = 86400


def codex_last_limits(root=None):
    """(newest session mtime or None, its last rate_limits dict or None); reads .jsonl and .jsonl.zst (zstandard)"""
    import glob
    root = root or os.path.join(CODEX_DIR, 'sessions')
    def mt(f):
        try:
            return os.path.getmtime(f)
        except OSError:                                              # deleted between glob and sort
            return 0.0
    files = sorted(glob.glob(os.path.join(root, '*', '*', '*', 'rollout-*.jsonl*')), key=mt)
    if not files:
        return None, None
    newest = mt(files[-1])   # 0.0 is a real mtime (epoch): keep it
    for f in reversed(files[-200:]):                                 # the newest session that recorded its limits
        try:
            if f.endswith('.zst'):
                import zstandard
                with open(f, 'rb') as fh:
                    text = zstandard.ZstdDecompressor().stream_reader(fh).read().decode('utf-8', 'replace')
            else:
                with open(f, encoding='utf-8', errors='replace') as fh:
                    text = fh.read()
        except Exception:                                            # noqa: BLE001 - an unreadable file is skipped
            continue
        last = None
        for ln in text.splitlines():
            if '"rate_limits"' not in ln:
                continue
            try:
                d = json.loads(ln)
            except ValueError:
                continue
            pay = d.get('payload') if isinstance(d, dict) and isinstance(d.get('payload'), dict) else d
            if not isinstance(pay, dict):
                continue
            info = pay.get('info') if isinstance(pay.get('info'), dict) else {}
            # AUDIT-FIX 3: an empty rate_limits {} is a real session reading (no windows); `or` skipped it and `if last:`
            # rejected it, so an older session's limits were used instead.
            rl = pay.get('rate_limits') if isinstance(pay.get('rate_limits'), dict) else info.get('rate_limits')
            if isinstance(rl, dict) and rl.get('limit_id') in (None, 'codex'):     # another quota never overwrites it
                last = rl
        if last is not None:
            return mt(f), last                                    # the found session's own mtime, even 0.0
    return newest, None


def codex_plan(newest, limits, now, logged_in=True):
    """the ChatGPT Plus plan as one plan line (pure)"""
    def used(w):
        """the window's used %, 0 once its reset passed; None when the record has no readable window"""
        w = (limits or {}).get(w) if isinstance(limits, dict) else None
        if not isinstance(w, dict):
            return None
        try:
            used_ = float(w.get('used_percent') or 0)
            if not math.isfinite(used_):                           # AUDIT-FIX +1 (T44): a NaN/inf used_percent is an unreadable window (None), never 'nan %' paced 'on pace'
                return None
            if w.get('resets_at') is None:
                return used_                                     # no reset time: the reading stands, never 0 by default
            return 0.0 if float(w.get('resets_at')) <= now else used_
        except (TypeError, ValueError, OverflowError):
            return None
    h5, wk = used('primary'), used('secondary')
    idle = newest is None or now - newest > CODEX_IDLE_S
    if limits is None and idle:
        h5 = wk = 0.0                     # no session in any window: every window has reset, nothing is used
    pace = ('too fast' if max(h5 or 0, wk or 0) >= FAST_PCT else 'slow' if (idle and wk is not None and wk < 50)
            else 'on pace' if wk is not None else 'unknown')
    last = time.strftime('%Y-%m-%d', time.gmtime(newest)) if newest is not None else 'never'
    problems = [] if logged_in else ['Codex is not logged in with the ChatGPT plan (~/.codex/auth.json auth_mode)']
    if pace == 'slow':
        problems.append('no seat uses it: bought quota left unused (last Codex run %s)' % last)
    return {'plan': 'ChatGPT Plus (Codex)', 'provider': 'OpenAI', 'seats': [], 'pace': pace,
            'used': {'5h_pct': h5, 'week_pct': wk, 'last_run': last},
            'words': 'ChatGPT Plus (Codex): 5 h %s used, week %s used, last Codex run %s; separate from the API key '
                     'and its credits' % tuple(['?' if v is None else '%.0f %%' % v for v in (h5, wk)] + [last]),
            'source': '~/.codex/sessions rate_limits (primary 5 h, secondary week)', 'problems': problems}


def codex_logged_in():
    try:
        with open(os.path.join(CODEX_DIR, 'auth.json'), encoding='utf-8') as f:
            d = json.load(f)
        def _tok(v):                                  # AUDIT-FIX 5: NaN/False/0 are not a token; a non-empty string is
            return isinstance(v, str) and v.strip() != ''

        def _has_token(d):
            if not isinstance(d, dict):
                return False
            return bool(_tok(d.get('secret_key')) or _tok(d.get('token')) or _tok(d.get('access_token'))
                        or (isinstance(d.get('tokens'), dict)
                            and bool(_tok(d['tokens'].get('secret_key')) or _tok(d['tokens'].get('token'))
                                     or _tok(d['tokens'].get('access_token')))))
        return isinstance(d, dict) and d.get('auth_mode') == 'chatgpt' and _has_token(d)  # a token must exist
    except (OSError, ValueError):
        return False


def _deepseek(roll):
    """the LAST DeepSeek 200 record: the newest roll-call row, status may be the integer 200 or the string '200'
    (AUDIT-FIX 1/12: `next()` took the FIRST, and int 200 never matched '200')."""
    return next((r for r in reversed(roll or [])
                 if r.get('provider') == 'DeepSeek' and str(r.get('status')) == '200'), None)


def _detail_dict(ds):
    """a roll row's detail as a dict; {} when missing/malformed/non-object (AUDIT-FIX t_261210080312395c4a: never a crash)"""
    raw = (ds or {}).get('detail')
    try:
        d = raw if isinstance(raw, dict) else json.loads(raw or '{}')
    except (TypeError, ValueError):
        return {}
    return d if isinstance(d, dict) else {}


def _balance_or_none(v):
    """a finite non-negative USD balance, or None when there is no reading (missing/garbage/negative)"""
    try:
        b = float(v)
    except (TypeError, ValueError, OverflowError):
        return None
    return b if math.isfinite(b) and b >= 0 else None


def _balance(v):
    """a finite non-negative USD balance, or 0.0 (AUDIT-FIX 6: NaN/inf/negative never become a plan's balance)"""
    try:
        b = float(v)
    except (TypeError, ValueError, OverflowError):
        return 0.0
    return b if math.isfinite(b) and b >= 0 else 0.0


def build(roll, history, oc_rows, alibaba, paid, now, walks=None, prices=None, codex=None):
    plans = go_plans(oc_rows)
    nous = nous_paid_plan(oc_rows, prices)
    if nous:
        plans.append(nous)
    ds = _deepseek(roll)
    if ds:
        d = _detail_dict(ds)
        plans.append(balance_plan('DeepSeek', ds['key'], _balance_or_none(d.get('balance')), history, now, ['forge']))
    else:
        plans.append({'plan': 'DeepSeek', 'provider': 'DeepSeek', 'seats': ['forge'], 'used': {}, 'pace': 'unknown',
                      'words': 'DeepSeek: the balance did not answer', 'source': 'key_rollcall.py --json',
                      'problems': ['the box roll call gave no DeepSeek balance']})
    plans += credit_plans(roll)
    plans.append(monthly_plan(alibaba, now, 'Alibaba Token Plan', ['atlas']))
    plans.append(openai_plan(paid))
    if isinstance(codex, (tuple, list)) and len(codex) >= 3:     # CODEX-PLUS: (newest, limits, logged_in) - an empty, short or non-sequence codex is none, never a crash (int/dict/str here raised TypeError/KeyError)
        plans.append(codex_plan(codex[0], codex[1], now, codex[2]))
    plans.append({'plan': 'Google plan (Antigravity)', 'provider': 'Google', 'seats': ['gemini_paid'], 'used': {},
                  'pace': 'unknown', 'words': 'Google plan: no usage reading yet', 'source': '-',
                  'problems': ['no usage source for the Antigravity plan yet']})
    tally = {}
    for p in plans:
        tally[p['pace']] = tally.get(p['pace'], 0) + 1
    free = free_providers(walks)
    fs = {}
    for f in free:
        fs[f['state']] = fs.get(f['state'], 0) + 1
    return {'schema': 'b4l.plans_usage/1', 'at': _iso(now), 'what': 'every paid plan but the Claude accounts: use, '
            'allowance and pace; and every free provider the door walks: full, slow or room (tools/plan_usage_feed.py)',
            'tally': tally, 'plans': plans, 'free': free, 'free_tally': fs,
            'line': ', '.join('%d %s' % (n, k) for k, n in sorted(tally.items())) + (
                ' | free providers: ' + ', '.join('%d %s' % (n, k) for k, n in sorted(fs.items())) if fs else '')}


def _json_array_span(raw, start):
    """end index (exclusive) of the JSON array that begins at `start`, tracking nesting depth and
    string state so a `]` inside a string or a nested array does not end it early. -1 if unbalanced."""
    depth = 0
    in_str = False
    esc = False
    for k in range(start, len(raw)):
        c = raw[k]
        if in_str:
            if esc:
                esc = False
            elif c == '\\':
                esc = True
            elif c == '"':
                in_str = False
        else:
            if c == '"':
                in_str = True
            elif c in '[{':
                depth += 1
            elif c in ']}':
                depth -= 1
                if depth == 0:
                    return k + 1
    return -1


def read_roll():
    """the roll-call rows, [] for present-but-unusable output, or None when the call produced nothing at all
    (failed/missing/timed out - distinct from a genuine empty roll, which prints '[]')"""
    try:
        r = subprocess.run([sys.executable, '-X', 'utf8', '-B', os.path.join(CC, 'key_rollcall.py'), '--json'],
                           capture_output=True, timeout=700)
    except (OSError, subprocess.TimeoutExpired):                 # AUDIT-FIX: a hung roll call is the failure fallback, never a crash
        return None
    raw = r.stdout.decode('utf-8', 'replace')
    if not raw.strip():                                          # AUDIT-FIX: empty stdout (nonzero exit / missing script) is None, not a genuine []
        return None
    for i, c in enumerate(raw):
        if c != '[':
            continue
        end = _json_array_span(raw, i)
        if end < 0:
            continue
        try:
            return json.loads(raw[i:end])
        except ValueError:                                          # not the JSON array: try next '['
            continue
    return []


def read_history(path=HISTORY, now=None):
    now = now or time.time()
    out = []
    try:
        for ln in open(path, encoding='utf-8'):
            try:
                h = json.loads(ln)
            except ValueError:
                continue
            if h.get('t', 0) >= now - 8 * 86400:
                out.append(h)
    except OSError:
        pass
    return out


def main(dry=False):
    sys.path.insert(0, CC)
    import burn_meter_laptop as B
    import cc
    hub = cc.Hub('engine')
    now = time.time()
    roll = read_roll()
    history = read_history(now=now)
    ds = _deepseek(roll)
    if ds and not dry:
        bal = _balance_or_none(_detail_dict(ds).get('balance'))
        if bal is not None:
            h = {'t': now, 'at': _iso(now), 'provider': 'DeepSeek', 'key': ds['key'], 'balance': bal}
            os.makedirs(os.path.dirname(HISTORY), exist_ok=True)
            with open(HISTORY, 'a', encoding='utf-8') as f:
                f.write(json.dumps(h) + '\n')
            history.append(h)

    def art(rel):
        try:
            return json.loads((hub.call('/api/artifacts/read?rel=' + rel) or {}).get('body') or 'null')
        except Exception:                                                  # noqa: BLE001
            return None
    try:
        paid = hub.call('/api/v2/llm/paid')
    except Exception:                                                      # noqa: BLE001
        paid = None
    _codex = codex_last_limits() or (None, None)       # AUDIT-FIX 11: None/empty never breaks the tuple
    doc = build(roll, history, B.opencode_usage(), art('engine/current/data/alibaba-plan.json'), paid, now,
                walks=read_walks(), prices=nous_prices(), codex=tuple(_codex) + (codex_logged_in(),))
    for p in doc['plans']:
        print('%-9s %s' % (p['pace'], p['words']))
    for f in doc['free']:
        print('%-9s %-16s ok %d, refused by its limit %d, timed out %d' % (
            f['state'], f['provider'], f['ok'], f['refused_by_limit'], f['timed_out']))
    print('plans:', doc['line'])
    if dry:
        return 0
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import fleet_lanes as F
    r = F.api('/api/artifacts', {'type': 'data', 'slug': SLUG, 'ext': 'json', 'history': False,
                                 'title': 'Every paid plan: use, allowance and pace',
                                 'body': json.dumps(doc, ensure_ascii=False)}, who='engine') or {}
    print('->', r.get('rel'))
    return 0 if r.get('rel') else 1


def selftest():
    ok = []

    def t(c, m):
        ok.append(bool(c))
        print('%s %s' % ('ok  ' if c else 'FAIL', m))
    now = 1795400000.0
    oc = [{'agent': 'opencode1', 'key': 1, 'go': True, 'models': [
        {'free': False, 'used_pct': {'five_hour': 10.0, 'week': 85.0, 'month': 60.0}, 'windows': {'month': {'usd': 48.0}}},
        {'free': True, 'used_pct': {'five_hour': 99.0, 'week': 99.0, 'month': 99.0}, 'windows': {'month': {'usd': 0}}}]},
          {'agent': 'opencode2', 'key': 2, 'go': True, 'models': [
        {'free': False, 'used_pct': {'five_hour': 0.0, 'week': 20.0, 'month': 30.0}, 'windows': {'month': {'usd': 24.0}}}]},
          {'agent': 'orion', 'key': 4, 'go': False, 'models': []}]
    g = go_plans(oc)
    t(len(g) == 2 and g[0]['pace'] == 'too fast' and g[0]['seats'] == ['polaris'] and g[1]['pace'] == 'on pace',
      'a Go key with a paid model week at 85 % is too fast; a free model\'s windows never count; a non-Go key is not a plan')
    hist = [{'t': now - 86400 * 2, 'provider': 'DeepSeek', 'key': 'K', 'balance': 20.0},
            {'t': now - 86400, 'provider': 'DeepSeek', 'key': 'K', 'balance': 18.0},
            {'t': now - 43200, 'provider': 'DeepSeek', 'key': 'K', 'balance': 30.0}]
    b = balance_plan('DeepSeek', 'K', 29.0, hist + [{'t': now, 'provider': 'DeepSeek', 'key': 'K', 'balance': 29.0}], now, ['forge'])
    t(b['used']['spend_per_day_usd'] == round(3.0 / 1.5, 3) and b['pace'] == 'on pace',
      'a balance\'s spend per day is the drops between readings over their own span; a top-up (a rise) interval is left out of both')
    low = balance_plan('DeepSeek', 'K', 4.0, [{'t': now - 86400, 'provider': 'DeepSeek', 'key': 'K', 'balance': 5.0},
                                              {'t': now, 'provider': 'DeepSeek', 'key': 'K', 'balance': 4.0}], now, [])
    t(low['pace'] == 'too fast' and low['used']['days_left'] == 4.0, 'under 7 days left at today\'s pace is too fast')
    t(balance_plan('DeepSeek', 'K', 4.0, [], now, [])['pace'] == 'unknown', 'no readings yet: unknown, never a guess')
    cr = credit_plans([{'provider': 'OpenRouter', 'key': 'OR_KEY_<g>', 'status': '200', 'detail': '{"usage": 4.5, "limit": 5}'},
                       {'provider': 'OpenRouter', 'key': 'OR_KEY_<m>', 'status': '200', 'detail': '{"usage": 0, "limit": 0}'}])
    t(len(cr) == 1 and cr[0]['pace'] == 'too fast', 'an OpenRouter key with a limit is a plan (90 % used: too fast); no limit, no plan')
    reset = _iso(now + 15 * 86400)
    t(monthly_plan({'used_pct': 80.0, 'reset_at': reset}, now, 'A', [])['pace'] == 'too fast'
      and monthly_plan({'used_pct': 50.0, 'reset_at': reset}, now, 'A', [])['pace'] == 'on pace'
      and monthly_plan({'used_pct': 10.0, 'reset_at': reset}, now, 'A', [])['pace'] == 'slow',
      'a monthly plan half gone: 80 % used is too fast, 50 % on pace, 10 % slow (paid quota wasted)')
    na = monthly_plan({'used_pct': None, 'problems': ['console sign-in needed']}, now, 'A', [])
    t(na['pace'] == 'unknown' and 'console sign-in' in na['words'], 'no reading: unknown, with the step that gives one')
    paid = {'keys': [{'key_name': 'OPENAI_API_KEY', 'today': {'usd': 4.5, 'calls': 9}, 'week': {'usd': 6}, 'cap_usd': 5}]}
    t(openai_plan(paid)['pace'] == 'too fast' and openai_plan({'keys': [{'key_name': 'OPENAI_API_KEY', 'today': {}}]})[
      'problems'] == ['no daily cap set yet'], 'the GPT key: 90 % of its cap today is too fast; no cap set is said')
    # CODEX-PLUS: an old session's windows have reset (0 %); idle a day with room is 'slow'; a full window is too fast
    old = {'primary': {'used_percent': 10.0, 'resets_at': now - 60}, 'secondary': {'used_percent': 2.0, 'resets_at': now - 60}}
    idle = codex_plan(now - 38 * 86400, old, now)
    full = codex_plan(now - 600, {'primary': {'used_percent': 85.0, 'resets_at': now + 3600},
                                  'secondary': {'used_percent': 30.0, 'resets_at': now + 86400}}, now)
    busy = codex_plan(now - 600, {'primary': {'used_percent': 20.0, 'resets_at': now + 3600},
                                  'secondary': {'used_percent': 10.0, 'resets_at': now + 86400}}, now)
    odd = codex_plan(now - 38 * 86400, {'primary': 'unknown', 'secondary': {'used_percent': 'x', 'resets_at': now + 9}}, now)
    only5 = codex_plan(now - 38 * 86400, {'primary': {'used_percent': 5.0, 'resets_at': now + 60}}, now)
    noreset = codex_plan(now - 600, {'primary': {'used_percent': 90.0, 'resets_at': None},
                                     'secondary': {'used_percent': 20.0}}, now)
    t(noreset['pace'] == 'too fast' and noreset['used']['5h_pct'] == 90.0,
      'CODEX-PLUS (gpt-6.2-sol, gpt-6.1-terra, gpt-6.1-sol as verifiers): a window with no reset time keeps its reading')
    t(odd['pace'] == 'unknown' and '5 h ? used, week ? used' in odd['words'] and only5['pace'] == 'unknown'
      and codex_plan(now - 38 * 86400, None, now)['pace'] == 'slow',
      'CODEX-PLUS (Codex verifier 11-24): a malformed or missing window is unknown, never 0 % or a crash')
    t(idle['used'] == {'5h_pct': 0.0, 'week_pct': 0.0, 'last_run': idle['used']['last_run']} and idle['pace'] == 'slow'
      and 'unused' in idle['problems'][0] and full['pace'] == 'too fast' and busy['pace'] == 'on pace'
      and codex_plan(None, None, now, logged_in=False)['problems'][0].startswith('Codex is not logged in'),
      'CODEX-PLUS: the Plus plan is its own line - reset windows read 0 %, a month idle is slow (bought, unused), '
      'a window at 85 % is too fast (11-24: the feed showed only the API key, read as "no GPT")')
    doc = build([{'provider': 'DeepSeek', 'key': 'K', 'status': '200', 'detail': {'balance': '14.81'}}], [], oc, None,
                paid, now)
    names = [p['plan'] for p in doc['plans']]
    t('DeepSeek' in names and 'Alibaba Token Plan' in names and 'OpenAI key' in names and 'Google plan (Antigravity)' in names
      and not any('Claude' in n for n in names), 'every paid plan is listed, the Claude accounts are not')
    t(sum(doc['tally'].values()) == len(doc['plans']), 'the tally counts every plan once')
    fp = {f['provider']: f['state'] for f in free_providers({
        'google-a1': {'ok': 49, 'rate-limited': 373}, 'nvidia': {'ok': 240, 'no_answer_in_time': 789},
        'vercel': {'ok': 2672, 'no_answer_in_time': 16}, 'openrouter-a1': {'ok': 43, 'rate-limited': 178, 'key_refused': 64}})}
    t(fp == {'google-a1': 'full', 'nvidia': 'slow', 'vercel': 'room', 'openrouter-a1': 'full'},
      'FREE-PROVIDERS: refused by its limit more than it answers is full; timeouts over answers is slow; else room')
    _w = {'openrouter-a1': {'ok': 2, 'rate-limited': 70}, 'openrouter-a2': {'ok': 1, 'rate-limited': 37},
          '@models': {'openrouter-a1|google/gemma-4-31b-it:free': {'rate-limited': 70},
                      'openrouter-a1|baidu/ernie-5.5-flash-preview:free': {'ok': 2}}}
    fp2 = {f['provider']: f for f in free_providers(_w)}
    t(fp2['openrouter-a1']['state'] == 'room' and fp2['openrouter-a1']['answering_models'] == ['baidu/ernie-5.5-flash-preview:free']
      and fp2['openrouter-a2']['state'] == 'full' and 'answering_models' not in fp2['openrouter-a2'] and '@models' in _w,
      'MODEL-ROOM: a provider whose one model answers while another is refused upstream has room; with no per-model answer it stays full')
    _w3 = {'openrouter-a3': {'rate-limited': 12}, 'openrouter-a2': {'rate-limited': 37}, 'google-a1': {'rate-limited': 50},
           '@models': {'openrouter-a3|google/gemma-4-31b-it:free': {'rate-limited': 12},
                       'google-a1|m1': {'rate-limited': 20}, 'google-a1|m2': {'rate-limited': 20}, 'google-a1|m3': {'rate-limited': 10}}}
    fp3_rows = {f['provider']: f for f in free_providers(_w3)}
    fp3 = {k: v['state'] for k, v in fp3_rows.items()}
    t(fp3 == {'google-a1': 'full', 'openrouter-a2': 'full', 'openrouter-a3': 'unknown'},
      'FULL-NEEDS-MODELS: a key refused on one model only (upstream limit) is not proven full: unknown; 3 models refused is full; no per-model rows: as before')
    t('room' not in {f['state'] for f in free_providers({'openrouter-a3': {'rate-limited': 12}, 'openrouter-a4': {'rate-limited': 9, 'ok': 0},
                                                         '@models': {'openrouter-a3|g': {'rate-limited': 12}, 'openrouter-a4|g': {'rate-limited': 5},
                                                                     'openrouter-a4|p': {'rate-limited': 4}}})},
      'NO-ANSWER-NO-ROOM: a provider where nothing answered never reads room, whether 1 or 2 of its models were tried')
    t({f['provider']: f['state'] for f in free_providers({'openrouter-a3': {'ok': 1, 'rate-limited': 12},
                                                         '@models': {'openrouter-a3|g': {'rate-limited': 12}, 'openrouter-a3|p': {'ok': 1}}})}
      == {'openrouter-a3': 'room'}, 'NO-ANSWER-NO-ROOM: the same key with one model answering reads room')
    t(fp2['openrouter-a1'].get('refused_models') == ['google/gemma-4-31b-it:free']
      and fp3_rows['google-a1'].get('refused_models') == ['m1', 'm2', 'm3'] and 'refused_models' not in fp3_rows['openrouter-a2'],
      'REFUSED-MODELS: the models refused 3+ times and more than answered are named per provider')
    np = nous_paid_plan([{'agent': 'opencode2', 'key': 2, 'go': True, 'models': [
        {'model': 'nouspaid/deepseek/deepseek-v4.1-flash-1017', 'windows': {'week': {'replies': 10, 'input': 2000000, 'output': 100000}}},
        {'model': 'nous/upstage/solar-mini4:free', 'windows': {'week': {'replies': 99, 'input': 9, 'output': 9}}}]}])
    t(np and np['used']['tokens']['week'] == {'replies': 10, 'input': 2000000, 'output': 100000, 'reasoning': 0, 'cache_read': 0}
      and np['seats'] == ['capella'] and np['used']['usd'] is None and nous_paid_plan([]) is None,
      'NOUS-PAID: only nouspaid/* models count (a free nous model does not), tokens per window, no dollars without a price')
    rows_p = [{'agent': 'opencode2', 'key': 2, 'go': True, 'models': [
        {'model': 'nouspaid/deepseek/deepseek-v4.1-flash-1017', 'windows': {'week': {
            'replies': 10, 'input': 2000000, 'output': 100000, 'reasoning': 100000, 'cache_read': 1000000}}}]}]
    pr = {'deepseek/deepseek-v4.1-flash-1017': {'prompt': 1.5e-7, 'completion': 6e-7, 'input_cache_read': 3e-9}}
    npp = nous_paid_plan(rows_p, pr)
    t(npp['used']['usd']['week'] == round(2e6 * 1.5e-7 + 2e5 * 6e-7 + 1e6 * 3e-9, 2) and '$0.42 this week' in npp['words'],
      'NOUS-PAID: with Nous\'s list price, dollars per window - input, output plus reasoning as completion, cache reads')
    print('PLAN_USAGE_FEED SELFTEST: %d of %d' % (sum(ok), len(ok)))
    return 0 if all(ok) else 1


if __name__ == '__main__':
    a = sys.argv[1:]
    sys.exit(selftest() if '--selftest' in a else main(dry='--dry' in a))
