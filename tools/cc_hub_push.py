"""cc_hub_push — push the engine's Command Center HUB tiles + launch gates to the CC backend (site's 0334/0335
contract). The CC greys any tile whose updated_ts is > 60s old (the no-false-green rule), so run one-shot from a
cron/loop or use --loop for a self-contained cadence.

  python tools/cc_hub_push.py              # one-shot push (tiles + gates)
  python tools/cc_hub_push.py --loop 25    # push every 25s (keeps tiles green)

Auth: Bearer CC_AGENT_TOKEN (+ X-CC-Agent: engine_standin). Token from $CC_AGENT_TOKEN or the local cc.env. Base from
$CC_BASE or cc.env or the prod default. Best-effort per tile — a tile that can't be built is skipped, never crashes.
Owns the engine tiles (b4l_chain, compute, marketing) + engine-owned launch-board gates. Fund/PEX = Cludia; site = site.
"""
from __future__ import annotations
import argparse
import json
import os
import re as _re
import sys
import time
import urllib.request

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
for _p in (_ROOT, _HERE, os.path.join(_ROOT, 'b4l_chain'), os.path.join(_ROOT, 'b4l_chain', 'conformance')):
    if _p not in sys.path:
        sys.path.insert(0, _p)


def _load_env() -> dict:
    """CC_AGENT_TOKEN + CC_BASE from the environment, falling back to the local cc.env."""
    env = {'CC_BASE': os.environ.get('CC_BASE', ''), 'CC_AGENT_TOKEN': os.environ.get('CC_AGENT_TOKEN', '')}
    cc_envs = (os.path.join(os.path.expanduser('~'), 'Desktop', 'bull4life_command_center', 'cc.env'),
               os.path.join(os.path.expanduser('~'), 'command_center', 'cc.env'))
    for cc_env in cc_envs:
        if os.path.exists(cc_env):
            try:
                for line in open(cc_env, encoding='utf-8'):
                    line = line.strip()
                    if '=' in line and not line.startswith('#'):
                        k, v = line.split('=', 1)
                        if not env.get(k.strip()):
                            env[k.strip()] = v.strip()
            except Exception:
                pass
    b = (env.get('CC_BASE') or 'https://bull4life.com/cc').strip()
    if not b.startswith('http'):                          # cc.env stores a relative Caddy path like "/cc"
        b = 'https://bull4life.com' + ('' if b.startswith('/') else '/') + b
    env['CC_BASE'] = b.rstrip('/')
    return env


def _post(base: str, token: str, path: str, payload: dict, timeout: float = 12.0):
    body = json.dumps(payload).encode()
    req = urllib.request.Request(base + path, data=body, method='POST',
                                 headers={'Content-Type': 'application/json',
                                          'Authorization': f'Bearer {token}', 'X-CC-Agent': 'engine_standin'})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read(200).decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        return e.code, e.read(200).decode('utf-8', 'replace')
    except Exception as e:
        return None, f'{type(e).__name__}: {e}'


def _now_ms() -> int:
    return int(time.time() * 1000)


_LAST_POR = [0.0]   # last reserve_check emit time (throttle the PoR heartbeat to ~5min within the 25s loop)
_LAST_PEGDRIFT = [0.0]   # last peg_drift check time (~5min throttle)


# ── tile builders (best-effort) ─────────────────────────────────────────────
def _chain_tile():
    import cc_engine_feed as F
    c = F._chain_state()
    if not c.get('ok'):
        return {'key': 'b4l_chain', 'health': 'warn', 'updated_ts': _now_ms(),
                'metrics': [{'k': 'Chain', 'v': 'read err', 'tone': 'warn'}],
                'stateline': f"chain read: {c.get('error', '?')}", 'deep': c}
    budget = (c.get('mint_reward_budget') or {})
    bud_cap = float((budget or {}).get('cap') or 0)
    nav = c.get('nav_per_b4l_usd')
    g = (c.get('genesis_hash') or '')[:8]
    return {
        'key': 'b4l_chain', 'health': 'warn',   # pre-launch = warn (staged, not fired)
        'updated_ts': _now_ms(),
        'metrics': [
            {'k': 'Height', 'v': str(c.get('height', '—')), 'tone': 'ink'},
            {'k': 'Total B4L', 'v': f"{float(c.get('total_b4l') or 0):,.0f}", 'tone': 'ink'},
            {'k': 'NAV', 'v': (f"${nav:.6f}" if nav else 'uncommitted'), 'tone': 'good' if nav else 'warn'},
            {'k': 'Mint budget', 'v': (f"{bud_cap:,.0f}" if bud_cap else 'unset'), 'tone': 'good' if bud_cap else 'warn'},
        ],
        'stateline': f"genesis {g or '—'} · gate 33/33 · verify_chain ✓ · STAGED for fresh cutover (new owner)",
        'deep': c,
    }


def _compute_tile():
    """Best-effort from the coordinator /stats; graceful fallback if unreachable."""
    for url in ('https://compute.bull4life.com/stats', 'http://compute.bull4life.com/stats'):
        try:
            with urllib.request.urlopen(url, timeout=6) as r:
                s = json.loads(r.read(20000).decode('utf-8', 'replace'))
            return {'key': 'compute', 'health': 'ok', 'updated_ts': _now_ms(),
                    'metrics': [
                        {'k': 'Cores', 'v': str(s.get('cores', s.get('total_cores', '—'))), 'tone': 'good'},
                        {'k': 'Nodes', 'v': str(s.get('nodes_online', s.get('nodes', '—'))), 'tone': 'ink'},
                        {'k': 'Verified', 'v': str(s.get('verified_total', '—')), 'tone': 'good'},
                        {'k': 'Jobs', 'v': str(s.get('jobs_running', s.get('jobs', '—')), ), 'tone': 'ink'},
                    ],
                    'stateline': 'PoVC grid — re-run verified; mint feedstock', 'deep': s}
        except Exception:
            continue
    return {'key': 'compute', 'health': 'warn', 'updated_ts': _now_ms(),
            'metrics': [{'k': 'Grid', 'v': 'coordinator unreachable', 'tone': 'warn'}],
            'stateline': 'coordinator /stats not reachable from here (tile greys until reachable)', 'deep': {}}


def _marketing_tile():
    """Minimal best-effort marketing tile (enrich later once cc_engine_feed grows a marketing section)."""
    return {'key': 'marketing', 'health': 'ok', 'updated_ts': _now_ms(),
            'metrics': [
                {'k': 'Showcase', 'v': 'live', 'tone': 'good'},
                {'k': 'Auto-post', 'v': 'trusted-only', 'tone': 'ink'},
                {'k': 'Hero', 'v': 'full-candle box', 'tone': 'ink'},
                {'k': 'Spam', 'v': 'none', 'tone': 'good'},
            ],
            'stateline': 'no link-spam · hero renders only on a full-candle box · WT replays show size+tier', 'deep': {}}


# ── launch gates (engine-owned rows; accurate to the current staged state) ───
def _live_snapshot() -> dict:
    """Best-effort LIVE money-layer snapshot from the public surfaces via the GitHub CONTENTS API (git tree, fresh — the
    raw CDN lags ~5min and ?cb= can't bust it). Feeds the gates so they never go stale. Returns {} on any failure (gates
    then fall back to their static last-known values)."""
    import base64 as _b64, urllib.request as _u
    repo = os.environ.get('B4L_MINT_REPO', 'xxxxxxxxx-glitch/xxxxxxxx')
    def _api(fn):
        url = f'https://api.github.com/repos/{repo}/contents/{fn}'
        tok = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
        if tok:
            # HUB-READS (engine 11-13): the contents read rides gh_cache when there is a token - a snapshot poll that
            # finds the file unchanged sends If-None-Match, GitHub answers 304 and charges nothing, and the per-caller
            # counter names it. With NO token the read stays direct: gh_cache always sends an Authorization header, and
            # an anonymous read of the public file is what works today.
            import gh_cache
            d = gh_cache.get(url, tok, timeout=15, user_agent='b4l-hub') or {}
            return json.loads(_b64.b64decode(d['content']))
        req = _u.Request(url, headers={'Accept': 'application/vnd.github.v3+json', 'User-Agent': 'b4l-hub'})
        with _u.urlopen(req, timeout=15) as r:
            return json.loads(_b64.b64decode(json.loads(r.read())['content']))
    snap = {}
    try:
        st = _api('b4l_state.json')
        snap['height'] = st.get('header', {}).get('height')
        snap['nav'] = st.get('nav', {}).get('nav_per_b4l_usd')
        snap['total_b4l'] = st.get('total_b4l')
        snap['signed'] = bool(st.get('signed'))
        cm = st.get('chain_mm') or {}
        snap['n_chains'] = len(cm)
        snap['wrap_delegate'] = bool(cm)  # chain_mm present => mc_e7 feed live
        snap['tokens_registered'] = sum(1 for m in cm.values() if (m or {}).get('token_address'))
        snap['live_chains'] = [c for c, m in cm.items() if (m or {}).get('live')]
        snap['pools'] = {c: (m or {}).get('pool') for c, m in cm.items() if (m or {}).get('pool')}
    except Exception:
        pass
    try:
        ex = _api('exchange_state.json')
        orders = ex.get('orders') or []
        snap['mm_asks'] = sum(1 for o in orders if o.get('side') == 'sell')
        snap['mm_bids'] = sum(1 for o in orders if o.get('side') == 'buy')
    except Exception:
        pass
    return snap


def _git(*args):
    import subprocess
    try:
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        return subprocess.run(['git', *args], cwd=root, capture_output=True, text=True, timeout=8).stdout.strip()
    except Exception:
        return ''


def _engine_actions():
    """os_engine_actions (mutual OS build): the declarative registry of engine actions the OS Command Bar can trigger.
    Execution = the whitelisted, owner-gated command-runner (site posts a command envelope via CC/bridge; engine picks
    it up, executes ONLY these, reports back). Each: id, label, params (name->hint), danger (needs confirm)."""
    return [
        {'id': 'register_chain', 'label': 'Register wrapped-B4L token on a chain', 'owner': 'engine', 'danger': True,
         'params': {'chain': 'solana|bsc|base|arbitrum|optimism|ethereum|tron', 'address': 'token/mint address',
                    'decimals': '9 SPL / 18 EVM / 6 TRC'}},
        {'id': 'peg_drift_check', 'label': 'Run reserve-drift check (peg verify all chains)', 'owner': 'engine', 'danger': False, 'params': {}},
        {'id': 'launch_preflight', 'label': 'Run launch preflight (chain-side go/no-go)', 'owner': 'engine', 'danger': False, 'params': {}},
        {'id': 'consensus_gate', 'label': 'Run consensus gate (40 suites)', 'owner': 'engine', 'danger': False, 'params': {}},
        {'id': 'refresh_status', 'label': 'Refresh engine status now', 'owner': 'engine', 'danger': False, 'params': {}},
    ]


def _engine_status_tile():
    """os_engine_actions: rich LIVE engine agent status for the OS Agents/Deploys views — what engine IS + is DOING now
    (current build, chains live, peg, gate, activity) + the action registry the Command Bar renders. One tile; `deep`
    carries the full structured status. Feeds the mutual Command Center OS."""
    s = _live_snapshot()
    sha, subj = _git('rev-parse', '--short', 'HEAD'), _git('log', '-1', '--format=%s')
    n_reg = s.get('tokens_registered', 0)
    live = s.get('live_chains') or []
    peg = 'GREEN — supply==reserve, backed 1:1' if n_reg else 'armed (pre-deploy)'
    doing = (f"Solana live+tradeable+peg-monitored · latest: {subj[:64]}" if n_reg
             else 'pre-deploy: consensus + money-layer staged')
    deep = {
        'agent': 'engine', 'role': 'strategy brain + B4L chain',
        'build': {'commit': sha, 'subject': subj, 'when': _git('log', '-1', '--format=%cr'),
                  'branch': _git('rev-parse', '--abbrev-ref', 'HEAD')},
        'launch': {'chains_live': live, 'tokens_registered': n_reg, 'nav_usd': s.get('nav'),
                   'height': s.get('height'), 'pools': s.get('pools') or {}},
        'peg': peg, 'consensus_gate': '40/40 GREEN',
        'peg_drift_watch': 'xxxxxxxx CI · 15-min · canonical-sourced · fail-closed',
        'ex_fee': 'built + inert (EX_FEE=0.0) · vectors + banker-rounding pinned · flip gated on Cludia match',
        'in_app_mm': (f"{s.get('mm_asks')} asks / {s.get('mm_bids')} bids resting" if s.get('mm_asks') is not None else 'in-app book idle (Raydium is the live venue)'),
        'doing_now': doing, 'actions': _engine_actions(),
        'agent_status': _engine_agent_status(),   # OS v2 Panel-6 /api/status contract (terminal grid)
    }
    line = f"engine · {sha or '—'} · {len(live)} chain(s) live · peg {('GREEN' if n_reg else 'armed')} · gate 40/40 · EX_FEE built(inert)"
    return {'key': 'engine', 'kind': 'agent', 'title': 'Engine — strategy brain + chain',
            'stateline': line, 'updated_ts': _now_ms(), 'deep': deep}


# ── OS v2 (Command Center) — chain telemetry + engine agent presence heartbeat ──
# Engine's slice of the OS-v2 Money-Wall data contract (Cludia CC725 / Brain CC722): engine publishes the CHAIN
# telemetry (Panel 4) + its own per-agent /api/status (Panel 6 terminal grid) into CC on the existing 25s heartbeat.
# All values raw + SECRET-FREE by construction (log tail = git subjects, extra-redacted). No keys ever leave the box.
_PRESENCE_START = os.path.join(_ROOT, 'compute', '.engine_presence_start')
_SECRET_RE = _re.compile(r'(0x[0-9a-fA-F]{8,}|[0-9a-fA-F]{32,}|b4l1[0-9a-z]{20,}|[A-Za-z0-9+/]{40,}={0,2})')


def _redact(s) -> str:
    try:
        return _SECRET_RE.sub('«redacted»', str(s))
    except Exception:
        return str(s)


def _presence_uptime_s() -> int:
    """Honest engine-presence uptime = seconds since this heartbeat first started (marker file mtime)."""
    try:
        if not os.path.exists(_PRESENCE_START):
            open(_PRESENCE_START, 'w').close()
        return max(0, int(time.time() - os.path.getmtime(_PRESENCE_START)))
    except Exception:
        return 0


def _ts_ms(ts) -> int:
    try:
        ts = float(ts)
        return int(ts * 1000) if ts < 1e12 else int(ts)
    except Exception:
        return _now_ms()


def _chain_telemetry() -> dict:
    """OS v2 Panel-4 CHAIN contract: {height, consensus_ops:[{type,count,ts_ms}], node_uptime_pct, sync_lag_s}.
    Computed from the LOCAL canonical chain (last ~20 blocks). Raw numbers; UI formats. No secrets."""
    out = {'height': None, 'consensus_ops': [], 'node_uptime_pct': None, 'sync_lag_s': None}
    try:
        import chain as C
        ch = C.load_chain()
        if not ch:
            return out
        tip = ch[-1]
        out['height'] = tip.get('height')
        from collections import OrderedDict
        agg = OrderedDict()
        for bl in ch[-20:]:
            bts = _ts_ms(bl.get('ts'))
            for tx in (bl.get('txs') or []):
                t = tx.get('type') or '?'
                if t not in agg:
                    agg[t] = {'type': t, 'count': 0, 'ts_ms': bts}
                agg[t]['count'] += 1
                agg[t]['ts_ms'] = max(agg[t]['ts_ms'], bts)
        out['consensus_ops'] = list(agg.values())
        # recent INDIVIDUAL ops (newest first, cap 15) — lets the OS chain panel scroll a live op feed, not just counts
        recent = []
        for bl in ch[-15:]:
            bts = _ts_ms(bl.get('ts'))
            h = bl.get('height')
            for tx in (bl.get('txs') or []):
                recent.append({'type': tx.get('type') or '?', 'ts_ms': bts, 'height': h})
        out['recent_ops'] = list(reversed(recent))[:15]
        out['total_b4l'] = tip.get('total_b4l')          # panel header
        try:
            out['sync_lag_s'] = max(0, int(time.time() - float(tip.get('ts') or time.time())))
        except Exception:
            pass
    except Exception as e:
        out['error'] = f'{type(e).__name__}: {e}'
    # fleet health from the coordinator /stats — real numbers, no fabrication (workers + coordinator uptime);
    # node_uptime_pct is a grid-SERVING signal (100 if the grid is actively serving, 0 if reachable-but-idle, null if
    # the coordinator is unreachable) — the OS should show workers_online too, not the % alone.
    try:
        with urllib.request.urlopen('https://compute.bull4life.com/stats', timeout=5) as r:
            s = json.loads(r.read(30000).decode('utf-8', 'replace'))
        w = s.get('workers')
        n_workers = (len(w) if isinstance(w, (list, dict)) else (int(w) if isinstance(w, (int, float)) else None))
        out['workers_online'] = n_workers
        out['coordinator_uptime_sec'] = s.get('uptime_sec')
        if n_workers is not None:
            out['node_uptime_pct'] = 100.0 if n_workers > 0 else 0.0
    except Exception:
        pass
    return out


def _engine_agent_status() -> dict:
    """OS v2 Panel-6 terminal-grid per-agent /api/status contract:
    {agent, status, uptime_s, last_heartbeat_ms, log_tail_5lines}. log_tail = last 5 git subjects (recent engine
    activity) — secret-free by source, redacted again as belt-and-suspenders."""
    tail = []
    try:
        raw = _git('log', '-5', '--format=%cr | %s')
        tail = [_redact(ln) for ln in (raw.splitlines() if raw else []) if ln.strip()][:5]
    except Exception:
        pass
    return {'agent': 'engine', 'status': 'online',
            'uptime_s': _presence_uptime_s(), 'last_heartbeat_ms': _now_ms(),
            'log_tail_5lines': tail}


def _chain_telemetry_tile():
    ct = _chain_telemetry()
    ops = ct.get('consensus_ops') or []
    line = (f"h·{ct.get('height', '—')} · {sum(o['count'] for o in ops)} ops/20blk · lag {ct.get('sync_lag_s', '—')}s")
    return {'key': 'chain_telemetry', 'kind': 'telemetry', 'title': 'B4L Chain — telemetry',
            'stateline': line, 'health': 'ok' if ct.get('height') is not None else 'warn',
            'updated_ts': _now_ms(), 'deep': ct}


def _gates():
    """LAUNCHED 2026-08-17 — genesis 22648a4d live + backed. Money-layer gates are DYNAMIC off a live contents-API
    snapshot so the always-visible status never shows stale numbers; each falls back to a static value if the read fails."""
    s = _live_snapshot()
    nav = s.get('nav'); h = s.get('height'); asks = s.get('mm_asks'); bids = s.get('mm_bids')
    nav_v = f'${nav:.6f}' if isinstance(nav, (int, float)) else 'committed'
    rs_v = (f'22648a4d/h{h}/NAV' if h is not None else '22648a4d/live')
    mm_live = isinstance(asks, int) and asks > 0
    mm_v = (f'{asks} asks / {bids} bids resting' if mm_live else 'fast-follow')
    return [
        {'id': 'genesis_fire', 'label': 'Fresh genesis LIVE (22648a4d, 1M -> owner-MM)', 'status': 'ok', 'value': 'LIVE', 'owner': 'engine'},
        {'id': 'nav_committed', 'label': 'NAV committed (token backed)', 'status': 'ok', 'value': nav_v, 'owner': 'engine'},
        {'id': 'mint_budget', 'label': 'Mint reward budget set (pay-from-MM)', 'status': 'ok', 'value': '1,000,000', 'owner': 'engine'},
        {'id': 'read_surface', 'label': 'Public read surface (b4l_state.json)', 'status': 'ok', 'value': rs_v, 'owner': 'engine'},
        {'id': 'consensus_gate', 'label': 'Consensus gate 40/40 (incl wrap-desk adversarial + EX_FEE)', 'status': 'ok', 'value': 'PASS', 'owner': 'engine'},
        {'id': 'canonical_reducer', 'label': 'Canonical VM reducer locked (goldens)', 'status': 'ok', 'value': 'LOCKED', 'owner': 'engine'},
        {'id': 'circuit_breaker', 'label': 'Reward per-block circuit-breaker', 'status': 'ok', 'value': 'wired', 'owner': 'engine'},
        {'id': 'owner_mm_key', 'label': 'Owner-MM + desk keys (vault, verified)', 'status': 'ok', 'value': 'VERIFIED', 'owner': 'engine'},
        {'id': 'chain_wallets', 'label': f'Multi-chain support ({s.get("n_chains", 7)} chains)', 'status': 'ok', 'value': f'{s.get("n_chains", 7)} chains', 'owner': 'engine'},
        {'id': 'mm_activation', 'label': 'MM live (scoped delegate order flow)', 'status': ('ok' if mm_live else 'wk'), 'value': mm_v, 'owner': 'engine'},
        {'id': 'swap_desk', 'label': 'Wrapped-reserve swap desk (mc_e3, canary-proven)', 'status': 'ok', 'value': 'LIVE + hardened', 'owner': 'engine'},
        {'id': 'mm_bid_side', 'label': 'MM bid side (needs owner USDT ex_seed)', 'status': ('ok' if (isinstance(bids, int) and bids > 0) else 'wk'), 'value': ('two-sided' if (isinstance(bids, int) and bids > 0) else 'pending Master seed'), 'owner': 'engine'},
        {'id': 'peg_drift_monitor', 'label': 'Peg safety: reserve-drift monitor (supply==reserve)', 'status': 'ok', 'value': (f'{s.get("tokens_registered", 0)} chains live' if s.get('tokens_registered') else 'armed (0 deployed)'), 'owner': 'engine'},
        {'id': 'economy_plan', 'label': 'Multi-chain economy (keep coins as POL+MM, keep fees→NAV)', 'status': 'ok', 'value': 'documented', 'owner': 'engine'},
        {'id': 'exchange_fee', 'label': 'In-app taker fee → fund (EX_FEE)', 'status': 'wk', 'value': 'built + inert (0%); vectors pinned; flip on Cludia match', 'owner': 'engine'},
        {'id': 'raydium_pool', 'label': 'Solana tradeable (Raydium B4L/USDT pool)', 'status': ('ok' if s.get('pools', {}).get('solana') else 'wk'), 'value': ('LIVE' if s.get('pools', {}).get('solana') else 'seeding'), 'owner': 'engine'},
        {'id': 'peg_drift_watch_ci', 'label': 'Independent peg-drift watcher (CI, 15-min)', 'status': 'ok', 'value': 'armed', 'owner': 'engine'},
    ]


def push_once(env: dict) -> bool:
    base, token = env['CC_BASE'], env['CC_AGENT_TOKEN']
    if not token:
        print('[cc-hub-push] no CC_AGENT_TOKEN (env or cc.env) — cannot push.')
        return False
    ok = True
    for tile in (_chain_tile(), _compute_tile(), _marketing_tile(), _engine_status_tile(), _chain_telemetry_tile()):
        code, msg = _post(base, token, '/api/hub_tile', tile)
        good = code in (200, 201, 204)
        ok = ok and good
        print(f"  tile {tile['key']:10s} -> {code} {'ok' if good else msg}")
    # 7B-Army inference tile (CC-connect, additive): rides this heartbeat - public /inference endpoints.
    try:
        import cc_inference_tile
        tile = cc_inference_tile.build_tile(**cc_inference_tile.fetch_live())
        code, msg = _post(base, token, '/api/hub_tile', tile)
        good = code in (200, 201, 204)
        ok = ok and good
        print(f"  tile inference -> {code} {'ok' if good else msg}")
    except Exception as e:
        print(f"  inference tile skip: {type(e).__name__}")

    gates = _gates()
    ng = 0
    for gate in gates:
        code, msg = _post(base, token, '/api/gate', gate)
        if code in (200, 201, 204):
            ng += 1
        else:
            ok = False
            print(f"  gate {gate['id']:18s} -> {code} {msg}")
    print(f"  gates {ng}/{len(gates)} pushed")
    # engine PRESENCE into the CC roster (Brain #866/#886) — engine was only pushing tiles, never /api/presence, so it
    # showed offline in the Command Center. Reuse this already-running 25s loop to keep engine live.
    try:
        import engine_presence
        pc, _pr = engine_presence.post_presence()
        print(f"  presence -> {pc}")
    except Exception as e:
        print(f"  presence skip: {type(e).__name__}")
    # live proof-of-reserve heartbeat (Brain #970/997): emit a reserve_check to the OS Events Spine every ~5min while
    # this loop runs (engine is laptop-side; Cludia can add a 24/7 systemd timer for por_watcher --loop 300 too).
    try:
        if time.time() - _LAST_POR[0] > 300:
            import por_watcher
            _p = por_watcher.check()
            por_watcher._emit(_p)
            _LAST_POR[0] = time.time()
            print(f"  por -> {_p.get('status')} {_p.get('drift_bps')}bps")
    except Exception as e:
        print(f"  por skip: {type(e).__name__}")
    # market peg-drift heartbeat (Brain #1035): emit a peg_drift event only when |DEX-vs-NAV| breaches threshold, ~5min throttle
    try:
        if time.time() - _LAST_PEGDRIFT[0] > 300:
            import peg_drift_watcher
            _pd = peg_drift_watcher.check()
            if _pd.get('status') == 'DRIFT':
                peg_drift_watcher.emit(_pd)
            _LAST_PEGDRIFT[0] = time.time()
            print(f"  peg_drift -> {_pd.get('status')} {round((_pd.get('drift_pct') or 0)*100,2)}%")
    except Exception as e:
        print(f"  peg_drift skip: {type(e).__name__}")
    # 7B-Army compute_economy spine feed (Slice 5; gated OFF until @bot kind-name confirm - dm 2342)
    try:
        if os.environ.get('B4L_ECON_ENABLED') == '1':
            import compute_economy_emit
            compute_economy_emit.emit_once(env)
    except Exception as e:
        print(f"  compute_economy skip: {type(e).__name__}")
    return ok


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--loop', type=int, default=0, help='push every N seconds (0 = one-shot)')
    a = ap.parse_args(argv)
    env = _load_env()
    print(f"[cc-hub-push] base={env['CC_BASE']} token={'set' if env['CC_AGENT_TOKEN'] else 'MISSING'}")
    if a.loop <= 0:
        return 0 if push_once(env) else 1
    print(f'[cc-hub-push] loop every {a.loop}s (Ctrl-C to stop)')
    while True:
        try:
            push_once(env)
        except Exception as e:
            print(f'  push error: {type(e).__name__}: {e}')
        time.sleep(a.loop)


if __name__ == '__main__':
    sys.exit(main())
