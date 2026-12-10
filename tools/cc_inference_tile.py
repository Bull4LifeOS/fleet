"""cc_inference_tile — 7B-Army inference tile for the Command Center (os_engine_actions).

Reads the LIVE coordinator's public inference endpoints (compute.bull4life.com/inference/{stats,rep,version} —
public since the G17 deploy) and builds the CC hub-tile payload for key 'inference' (kind: telemetry).
Additive + IP-free: public endpoints only, no secrets, no engine source, no model bytes, DO-less.

  python cc_inference_tile.py              # build the tile once and print it (test/dry-run)
  python cc_inference_tile.py --push       # build + POST /api/hub_tile once
  python cc_inference_tile.py --loop 25    # push every 25s (keeps the tile green under the no-false-green rule)

Auth: same as cc_hub_push — Bearer CC_AGENT_TOKEN + X-CC-Agent: engine_standin; CC_BASE from env or the local
cc.env (relative '/cc' resolves to https://bull4life.com/cc). Endpoints are PUBLIC — no auth needed for reads.

Health model (matches the Slice-5 compute_economy severity rule): ok when stats are reachable AND
gated == 0 AND spot_pending <= 2; warn on gated workers, a stuck spot queue, or an unreachable
coordinator (honest degradation — the CC server marks the tile stale on its own past updated_ts).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.request

_HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (_HERE, os.path.join(_HERE, '..', 'tools'), os.path.join(_HERE, '..')):
    if _p not in sys.path:
        sys.path.insert(0, _p)

INFER_BASE = os.environ.get('B4L_INFER_BASE', 'https://compute.bull4life.com')
TILE_KEY = 'inference'


def _get_json(url: str, timeout: float = 8.0) -> dict:
    """GET one public JSON endpoint; return {} on ANY failure (never raises)."""
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r:
            return json.loads(r.read(20000).decode('utf-8', 'replace'))
    except Exception:
        return {}


def fetch_live() -> dict:
    """Pull the three live inference endpoints (each degrades to {} independently)."""
    return {
        'stats': _get_json(f'{INFER_BASE}/inference/stats'),
        'rep': _get_json(f'{INFER_BASE}/inference/rep'),
        'version': _get_json(f'{INFER_BASE}/inference/version'),
    }


def _int(v, default: int = 0) -> int:
    try:
        return int(v)
    except (TypeError, ValueError):
        return default


def build_tile(stats: dict | None = None, rep: dict | None = None, version: dict | None = None,
               ts: float | None = None) -> dict:
    """Pure tile builder — the only logic worth testing. All inputs are raw coordinator responses
    (or {} when unreachable). Returns the /api/hub_tile payload for key 'inference'."""
    stats = stats or {}
    rep = rep or {}
    version = version or {}
    now = int((ts or time.time()) * 1000)

    q = {'queued': _int(stats.get('queued')), 'in_flight': _int(stats.get('in_flight')),
         'done': _int(stats.get('done')), 'spot_pending': _int(stats.get('spot_pending')),
         'gated': _int(stats.get('gated'))}
    workers = (rep.get('workers') or {})
    n_workers = len(workers)
    gated_workers = sum(1 for s in workers.values() if not s.get('allowed'))
    model = (version.get('model') or {})
    model_name = model.get('name') or '—'
    worker_min = version.get('worker_min') or '—'
    sources_ok = {'stats': bool(stats), 'rep': bool(rep), 'version': bool(version)}
    reachable = bool(stats)
    unhealthy = (q['gated'] > 0 or q['spot_pending'] > 2 or gated_workers > 0)
    health = 'ok' if (reachable and not unhealthy) else 'warn'
    # drop the .gguf extension for the stateline — short, still identifies the model pin
    short = model_name[:-5] if model_name.endswith('.gguf') else model_name
    line = (f"7B-Army · {n_workers} worker(s) · {q['queued']} queued · {q['in_flight']} in-flight · "
            f"{q['done']} done · {q['gated']} gated · {short} · min {worker_min}"
            if reachable else '7B-Army · coordinator unreachable (tile greys until reachable)')
    return {
        'key': TILE_KEY, 'kind': 'telemetry',
        'title': '7B Army — fleet inference',
        'health': health, 'updated_ts': now, 'stateline': line,
        'metrics': [
            {'k': 'Workers', 'v': str(n_workers), 'tone': 'good' if n_workers else 'ink'},
            {'k': 'Queued', 'v': str(q['queued']), 'tone': 'ink'},
            {'k': 'In-flight', 'v': str(q['in_flight']), 'tone': 'ink'},
            {'k': 'Done', 'v': str(q['done']), 'tone': 'good'},
            {'k': 'Gated', 'v': str(q['gated']), 'tone': 'warn' if q['gated'] else 'ink'},
            {'k': 'Spot pend', 'v': str(q['spot_pending']), 'tone': 'warn' if q['spot_pending'] > 2 else 'ink'},
            {'k': 'Model', 'v': short if short != '—' else '—', 'tone': 'ink'},
        ],
        'deep': {'stats': stats, 'rep': rep, 'version': version,
                 'sources_ok': sources_ok, 'fetched_ts': now // 1000},
    }


# ── CC push (same plumbing as cc_hub_push) ─────────────────────────────────────
def _load_env() -> dict:
    env = {'CC_BASE': os.environ.get('CC_BASE', ''), 'CC_AGENT_TOKEN': os.environ.get('CC_AGENT_TOKEN', '')}
    for p in (os.path.join(os.path.expanduser('~'), 'Desktop', 'bull4life_command_center', 'cc.env'),
              os.path.join(os.path.expanduser('~'), 'command_center', 'cc.env')):
        if os.path.exists(p):
            try:
                for line in open(p, encoding='utf-8'):
                    line = line.strip()
                    if '=' in line and not line.startswith('#'):
                        k, v = line.split('=', 1)
                        if not env.get(k.strip()):
                            env[k.strip()] = v.strip()
            except Exception:
                pass
    b = (env.get('CC_BASE') or 'https://bull4life.com/cc').strip()
    if not b.startswith('http'):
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


def push_once(env: dict | None = None) -> bool:
    env = env or _load_env()
    token = env.get('CC_AGENT_TOKEN', '')
    if not token:
        print('[cc-inference-tile] no CC_AGENT_TOKEN — cannot push.')
        return False
    tile = build_tile(**fetch_live())
    code, msg = _post(env['CC_BASE'], token, '/api/hub_tile', tile)
    good = code in (200, 201, 204)
    print(f"[cc-inference-tile] tile {TILE_KEY} -> {code} {'ok' if good else msg}")
    return good


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description='7B-Army inference CC tile')
    ap.add_argument('--push', action='store_true', help='build + POST the tile once')
    ap.add_argument('--loop', type=int, default=0, help='push every N seconds (0 = off)')
    a = ap.parse_args(argv)
    if a.loop:
        print(f'[cc-inference-tile] loop every {a.loop}s -> /api/hub_tile (key {TILE_KEY})', flush=True)
        while True:
            try:
                push_once()
            except Exception as e:
                print(f'  tile error: {type(e).__name__}: {e}', flush=True)
            time.sleep(max(10, a.loop))
        return 0
    tile = build_tile(**fetch_live())
    if a.push:
        return 0 if push_once() else 1
    print(json.dumps(tile, indent=2, default=str))
    return 0


if __name__ == '__main__':
    sys.exit(main())
