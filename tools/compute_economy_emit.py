"""compute_economy_emit — spine emitter for the OS `compute_economy` feed (7B-Army Slice 5).

Turns the LIVE coordinator responses (/inference/stats + /inference/rep + /stats) into the
ENGINE_FEEDS_SPEC §5 feed block (slice5/compute_economy.build_feed) and POSTs the compact,
secret-free event to the CC Events Spine: POST /api/v2/events {severity, kind, payload}.

GATED OFF by default — set B4L_ECON_ENABLED=1 to run. The gate stays shut until @bot (Cludia)
confirms the event-kind name `compute_economy` (ENGINE_FEEDS_SPEC rule: coordinate final kind
names with @bot before wiring the spine; dm 2342 pending). Until then this is a no-op by design.

  python compute_economy_emit.py              # one emit (no-op unless B4L_ECON_ENABLED=1)
  python compute_economy_emit.py --loop 300   # emit every 300s (spec heartbeat_s)

Auth: Bearer CC_AGENT_TOKEN + X-CC-Agent: engine (same as cc_hub_push / cc_inference_tile).
"""
from __future__ import annotations

import argparse
import os
import sys
import time

_HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (_HERE, os.path.join(_HERE, '..', 'slice5'), os.path.join(_HERE, '..', 'compute'),
           os.path.join(_HERE, '..')):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import cc_inference_tile as T          # live endpoint fetchers (public, IP-free)
import compute_economy as ECON         # Slice-5 feed builder (pure, stdlib-only)

KIND = 'compute_economy'
_ENABLED = os.environ.get('B4L_ECON_ENABLED', '') == '1'


def emit_once(env: dict | None = None, verbose: bool = True) -> tuple:
    """Build the feed from live endpoints and POST one spine event. Returns (code, body); code None
    when disabled (no-op). Never raises on endpoint failure — degraded feeds still emit (honest zeros)."""
    env = env or T._load_env()
    if not _ENABLED:
        if verbose:
            print('[compute-economy] DISABLED — B4L_ECON_ENABLED=1 to enable (kind-name confirm with '
                  '@bot pending, dm 2342)')
        return None, 'disabled'
    token = env.get('CC_AGENT_TOKEN', '')
    if not token:
        return None, 'no CC_AGENT_TOKEN'
    live = T.fetch_live()
    feed = ECON.build_feed(live['stats'], live['rep'], _grid_stats(), worker_version=live['version'])
    ev = ECON.event_payload(feed)
    payload = {'severity': ev['severity'], 'kind': KIND, 'payload': ev['payload']}
    code, body = T._post(env['CC_BASE'], token, '/api/v2/events', payload)
    if verbose:
        print(f"[compute-economy] kind={KIND} severity={ev['severity']} -> {code} {body[:120]}")
    return code, body


def _grid_stats() -> dict:
    """GET /stats (fleet grid) for the feed's fleet block — public, degraded to {}."""
    return T._get_json(f'{T.INFER_BASE}/stats')


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description='OS compute_economy spine emitter (7B-Army Slice 5)')
    ap.add_argument('--loop', type=int, default=0, help='emit every N seconds (0 = once)')
    a = ap.parse_args(argv)
    if a.loop:
        print(f'[compute-economy] loop every {a.loop}s -> /api/v2/events kind={KIND}', flush=True)
        while True:
            try:
                emit_once()
            except Exception as e:
                print(f'  emit error: {type(e).__name__}: {e}', flush=True)
            time.sleep(max(60, a.loop))
        return 0
    code, body = emit_once()
    return 0 if code in (200, 201, 204, None) else 1


if __name__ == '__main__':
    sys.exit(main())
