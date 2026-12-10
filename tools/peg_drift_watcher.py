"""peg_drift_watcher — Era-1 market peg-drift watcher (Brain #1035, engine's token-credibility lane).

READ-ONLY, no signing, no money ops. Watches the Raydium DEX price of B4L vs its NAV; when |drift| exceeds a threshold
(default 2%) it emits a `peg_drift` event to the OS Events Spine (POST /api/events) so the Kingdom peg-wall shows the
market-vs-NAV gap. This is DISTINCT from the reserve peg (por_watcher / token_credibility, which checks backed-1:1
supply==reserve — that stays GREEN). A DEX PREMIUM (price > NAV) is healthy demand → info; a DISCOUNT (price < NAV,
token trading below its backing) is the real concern → warning.

Contract (Qwen DATA_CONTRACTS.md peg_drift): {mint, pool_price, nav, drift_pct, threshold, ts}.

  python tools/peg_drift_watcher.py            # one check → prints + emits if |drift|>threshold
  python tools/peg_drift_watcher.py --loop 300 # every 5 min
  python tools/peg_drift_watcher.py --no-emit  # compute + print only
"""
from __future__ import annotations
import argparse
import json
import os
import sys
import time
import urllib.request

_HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (_HERE, os.path.dirname(_HERE)):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import cc_hub_push as H

STATE_URL = os.environ.get('B4L_STATE_URL', 'https://compute.bull4life.com/b4l_state')
SOLANA_MINT = 'E12u4QcyhAnmrREHUUsgdySGjtTXeL4W26QdiLB6DUND'
POOL_ID = 'D3gmPCJztXPHjQij6WL4hM9p14turRKcxGe8g9wyjURS'
THRESHOLD = float(os.environ.get('B4L_PEG_DRIFT_THRESHOLD', '0.02'))   # 2%
NAV_OVERRIDE = os.environ.get('B4L_PEG_NAV', '')                        # blank = use live NAV from state
# Live-pool cross-check (additive, 2026-08-22): the published b4l_state carries a SNAPSHOT of the Raydium
# pool (refresh cadence is the publisher's) that can lag the real market (observed -18% false DRIFT on a
# stale snapshot vs dexscreener-live ≈ NAV). Before trusting the snapshot for a DRIFT verdict, prefer the
# LIVE pool price (Cludia's /cms/mm money-wall source first, dexscreener API fallback). The snapshot is
# only used when every live source is unreachable — so a real discount can never be masked by this guard.
LIVE_POOL_URLS = (os.environ.get('B4L_LIVE_POOL_URL', 'https://compute.bull4life.com/cms/mm'),
                  'https://api.dexscreener.com/latest/dex/pairs/solana/' + POOL_ID)
STALE_TOL = float(os.environ.get('B4L_PEG_STALE_TOL', '0.05'))         # snapshot-vs-live divergence ⇒ stale


def _live_price() -> tuple:
    """Best-effort live DEX price: (price, source) or (None, 'live-unreachable'). Never raises."""
    for url in LIVE_POOL_URLS:
        try:
            with urllib.request.urlopen(url, timeout=10) as r:
                d = json.loads(r.read(300000).decode('utf-8', 'replace'))
            if isinstance(d, dict) and (d.get('pool') or {}).get('price_usdt'):
                return float(d['pool']['price_usdt']), 'cms-mm-live'
            for pr in (d.get('pairs') or []):
                if str(pr.get('pairAddress', '')).upper() == POOL_ID and pr.get('priceUsd'):
                    return float(pr['priceUsd']), 'dexscreener-live'
        except Exception:
            continue
    return None, 'live-unreachable'


def check() -> dict:
    """Compute market peg-drift (DEX price vs NAV). Never raises → status ERROR on failure."""
    try:
        with urllib.request.urlopen(STATE_URL, timeout=12) as r:
            st = json.loads(r.read(400000).decode('utf-8', 'replace'))
    except Exception as e:
        return {'kind': 'peg_drift', 'status': 'ERROR', 'error': f'state unreachable: {type(e).__name__}'}
    nav = float(NAV_OVERRIDE) if NAV_OVERRIDE else (st.get('nav') or {}).get('nav_per_b4l_usd')
    pool = ((st.get('chain_mm') or {}).get('solana') or {}).get('pool') or {}
    snap_price = pool.get('price_usdt')
    live_price, live_src = _live_price()
    # prefer the LIVE pool price whenever reachable (market truth); snapshot is the fallback only
    if live_price is not None and nav is not None:
        price, source = live_price, live_src
    else:
        price, source = snap_price, 'state-snapshot'
    if not price or not nav:
        return {'kind': 'peg_drift', 'status': 'PENDING', 'mint': SOLANA_MINT, 'pool_price': price, 'nav': nav}
    price = float(price); nav = float(nav)
    stale = bool(live_price is not None and snap_price is not None
                 and abs(float(snap_price) - live_price) / live_price > STALE_TOL)
    drift_pct = round((price - nav) / nav, 4)
    breached = abs(drift_pct) > THRESHOLD
    # premium (price>NAV) = healthy demand; discount (price<NAV, below backing) = the real risk
    status = 'DRIFT' if breached else 'GREEN'
    kind_note = 'premium' if drift_pct > 0 else ('discount' if drift_pct < 0 else 'flat')
    return {'kind': 'peg_drift', 'status': status, 'ts': int(time.time()), 'mint': SOLANA_MINT,
            'pool_price': price, 'nav': nav, 'drift_pct': drift_pct, 'threshold': THRESHOLD,
            'direction': kind_note, 'dex': 'Raydium', 'pair': 'B4L/USDT', 'source': source,
            'state_snapshot_stale': stale, 'state_snapshot_price': snap_price,
            'note': 'market price vs NAV; reserve peg (backed 1:1) is tracked separately by por_watcher/token_credibility'}


def emit(p: dict):
    env = H._load_env()
    if not env.get('CC_AGENT_TOKEN'):
        return None, 'no CC_AGENT_TOKEN'
    # a below-NAV discount beyond threshold is a warning; a premium (or in-band) is info
    sev = 'warning' if (p.get('status') == 'DRIFT' and (p.get('drift_pct') or 0) < 0) else 'info'
    return H._post(env['CC_BASE'], env['CC_AGENT_TOKEN'], '/api/events',
                   {'kind': 'peg_drift', 'severity': sev, 'payload': p})


def _line(p: dict) -> str:
    src = p.get('source') or 'state-snapshot'
    stale = ' · STALE-SNAP' if p.get('state_snapshot_stale') else ''
    return (f"[peg-drift] {p.get('status')} · price {p.get('pool_price')} vs NAV {p.get('nav')} · "
            f"drift {round((p.get('drift_pct') or 0) * 100, 2)}% ({p.get('direction')}) · "
            f"thr {int(THRESHOLD*100)}% · src {src}{stale}")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--loop', type=int, default=0)
    ap.add_argument('--no-emit', action='store_true')
    a = ap.parse_args(argv)

    def _once():
        p = check()
        if not a.no_emit and p.get('status') == 'DRIFT':   # only emit an event when the threshold is breached
            code, _ = emit(p)
            p['_emitted'] = (code == 200)
        print(_line(p) if p.get('pool_price') else f"[peg-drift] {p.get('status')} {p.get('error', '')}", flush=True)
        return p
    if not a.loop:
        p = _once()
        return 0 if p.get('status') in ('GREEN', 'PENDING') else 1
    print(f'[peg-drift] every {a.loop}s → /api/events peg_drift (on breach)', flush=True)
    while True:
        try:
            _once()
        except Exception as e:
            print(f'  peg-drift error: {type(e).__name__}: {e}', flush=True)
        time.sleep(max(30, a.loop))


if __name__ == '__main__':
    sys.exit(main())
