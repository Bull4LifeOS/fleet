"""por_watcher — Era-1 Proof-of-Reserve watcher (Brain #970/#997, engine's token-credibility lane).

READ-ONLY, no signing, no money ops. Every N seconds it: pulls the canonical reserve + on-chain wrapped B4L supply
(coordinator-fresh, never the raw CDN) + Cludia's reserve legs (/cms/reserves/live), computes supply==reserve + drift
in bps per chain, and emits a `reserve_check` event to the OS Events Spine (authed POST /api/events) so the Kingdom
peg-wall shows a live GREEN/DRIFT heartbeat. Complements the always-available b4l_state.token_credibility snapshot +
the independent 15-min peg-drift CI — this is the 5-min live push.

  python tools/por_watcher.py            # one check → prints status line (+ emits event if CC token present)
  python tools/por_watcher.py --loop 300 # every 5 min (deploy via a systemd timer on an always-on box)
  python tools/por_watcher.py --no-emit  # compute + print only, never POST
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
import cc_hub_push as H   # reuse CC auth (_load_env + _post): Bearer CC_AGENT_TOKEN + X-CC-Agent: engine

STATE_URL = os.environ.get('B4L_STATE_URL', 'https://compute.bull4life.com/b4l_state')
LEGS_URL = os.environ.get('B4L_RESERVES_URL', 'https://compute.bull4life.com/cms/reserves/live')
DRIFT_GREEN_BPS = float(os.environ.get('B4L_POR_GREEN_BPS', '50'))     # <0.5% drift = GREEN


def _get(url):
    with urllib.request.urlopen(url, timeout=12) as r:
        return json.loads(r.read(400000).decode('utf-8', 'replace'))


def check() -> dict:
    """Compute the proof-of-reserve status. Returns the reserve_check payload (never raises — errors → status ERROR)."""
    try:
        st = _get(STATE_URL)
    except Exception as e:
        return {'kind': 'reserve_check', 'status': 'ERROR', 'error': f'state unreachable: {type(e).__name__}'}
    rp = st.get('reserve_proof') or {}
    cm = st.get('chain_mm') or {}
    per_chain, worst_bps = [], 0.0
    tot_wrapped = tot_reserve = 0.0
    for ch, m in cm.items():
        m = m or {}
        if not m.get('token_address'):
            continue
        reserve = float(m.get('reserve_b4l') or 0.0)
        wrapped = float(m.get('wrapped_supply') or 0.0)
        bps = round((wrapped - reserve) / reserve * 10000, 2) if reserve else (0.0 if wrapped == 0 else 9999.0)
        worst_bps = max(worst_bps, abs(bps))
        tot_wrapped += wrapped
        tot_reserve += reserve
        per_chain.append({'chain': ch, 'wrapped_supply': wrapped, 'reserve_b4l': reserve,
                          'drift_bps': bps, 'ok': abs(bps) < DRIFT_GREEN_BPS})
    legs = {}
    try:
        legs = _get(LEGS_URL)
    except Exception:
        pass
    status = 'GREEN' if (per_chain and worst_bps < DRIFT_GREEN_BPS) else ('DRIFT' if per_chain else 'PENDING')
    return {
        'kind': 'reserve_check', 'status': status, 'ts': int(time.time()),
        'drift_bps': round(worst_bps, 2), 'backed_1to1': bool(rp.get('backed_1to1')), 'peg_ok': bool(rp.get('peg_ok')),
        'total_wrapped_b4l': round(tot_wrapped, 6), 'total_reserve_b4l': round(tot_reserve, 6),
        'reserve_b4l': rp.get('reserve_b4l'), 'supply_b4l': rp.get('supply_b4l'),
        'reserves_usd': rp.get('reserves_usd') or legs.get('reserves_usd_total'),
        'as_of_height': legs.get('as_of_height') or (st.get('header') or {}).get('height'),
        'per_chain': per_chain, 'verifier': 'engine por_watcher',
    }


def _emit(payload: dict):
    env = H._load_env()
    if not env.get('CC_AGENT_TOKEN'):
        return None, 'no CC_AGENT_TOKEN'
    sev = 'info' if payload.get('status') == 'GREEN' else ('warning' if payload.get('status') == 'DRIFT' else 'error')
    return H._post(env['CC_BASE'], env['CC_AGENT_TOKEN'], '/api/events',
                   {'kind': 'reserve_check', 'severity': sev, 'payload': payload})


def validate_events(limit: int = 25):
    """CONSUME + VALIDATE reserve_check events off the OS Events Spine (Brain #1016) — an INDEPENDENT watchdog on
    whoever emits them (bot's coordinator emitter + engine's own). For each event: verify the supply==reserve claim
    (total_wrapped_b4l == total_reserve_b4l) + drift within bound, and CROSS-CHECK its status against engine's own live
    canonical computation. Read-only; logs peg-drift + flags any event whose numbers disagree with reality. No money ops."""
    env = H._load_env()
    tok = env.get('CC_AGENT_TOKEN')
    if not tok:
        return {'error': 'no CC_AGENT_TOKEN'}
    req = urllib.request.Request(env['CC_BASE'] + f'/api/events?limit={int(limit)}',
                                 headers={'Authorization': f'Bearer {tok}', 'X-CC-Agent': 'engine'})
    try:
        with urllib.request.urlopen(req, timeout=12) as r:
            evs = (json.loads(r.read(400000).decode('utf-8', 'replace')).get('events') or [])
    except Exception as e:
        return {'error': f'events unreachable: {type(e).__name__}'}
    canon = check()                       # engine's independent live PoR — the ground truth to validate against
    canon_green = canon.get('status') == 'GREEN'
    results, invalid = [], 0
    for ev in evs:
        if ev.get('kind') != 'reserve_check':
            continue
        p = ev.get('payload') or {}
        wr, rs = p.get('total_wrapped_b4l'), p.get('total_reserve_b4l')
        supply_eq = (isinstance(wr, (int, float)) and isinstance(rs, (int, float)) and abs(wr - rs) < 1e-6)
        drift = p.get('drift_bps')
        drift_ok = (drift is None) or (abs(float(drift)) < DRIFT_GREEN_BPS)
        claims_green = p.get('status') == 'GREEN'
        agree = (claims_green == canon_green)          # event's GREEN/not must match engine's independent view
        ok = supply_eq and drift_ok and agree
        if not ok:
            invalid += 1
        results.append({'id': ev.get('id'), 'source': ev.get('source_agent'), 'event_status': p.get('status'),
                        'drift_bps': drift, 'supply_eq_reserve': supply_eq, 'agrees_with_canonical': agree,
                        'validated': ok})
    out = {'kind': 'reserve_check_validation', 'checked': len(results), 'invalid': invalid,
           'canonical_status': canon.get('status'), 'canonical_drift_bps': canon.get('drift_bps'),
           'ts': int(time.time()), 'results': results[:10]}
    return out


def _emit_alert(validation: dict):
    """Read-only peg alert: a reserve_check event's numbers disagree with engine's independent canonical PoR."""
    env = H._load_env()
    if not env.get('CC_AGENT_TOKEN'):
        return None, 'no CC_AGENT_TOKEN'
    return H._post(env['CC_BASE'], env['CC_AGENT_TOKEN'], '/api/events',
                   {'kind': 'reserve_alert', 'severity': 'warning',
                    'payload': {'reason': 'reserve_check event(s) disagree with engine canonical PoR',
                                'invalid': validation.get('invalid'), 'canonical_status': validation.get('canonical_status'),
                                'results': validation.get('results'), 'ts': validation.get('ts')}})


def _line(p: dict) -> str:
    return (f"[por] {p.get('status')} · drift {p.get('drift_bps')}bps · wrapped {p.get('total_wrapped_b4l')} == "
            f"reserve {p.get('total_reserve_b4l')} B4L · reserves ${p.get('reserves_usd')} · h{p.get('as_of_height')}")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--loop', type=int, default=0, help='check every N seconds (0 = one check then exit)')
    ap.add_argument('--no-emit', action='store_true', help='compute + print only, never POST the event')
    ap.add_argument('--validate', action='store_true', help='consume + validate reserve_check events off the spine')
    a = ap.parse_args(argv)
    if a.validate:
        v = validate_events()
        if v.get('error'):
            print(f"[por-validate] {v['error']}", flush=True)
            return 1
        bad = v.get('invalid', 0)
        print(f"[por-validate] checked {v['checked']} reserve_check event(s) · invalid {bad} · "
              f"canonical {v['canonical_status']} (drift {v.get('canonical_drift_bps')}bps)", flush=True)
        for r in v['results']:
            if not r['validated']:
                print(f"  ⚠ MISMATCH {r['id']} src={r['source']} status={r['event_status']} "
                      f"supply==reserve={r['supply_eq_reserve']} agrees={r['agrees_with_canonical']}", flush=True)
        if bad and not a.no_emit:                      # read-only alert only — no money ops
            _emit_alert(v)
        return 0 if bad == 0 else 1
    def _once():
        p = check()
        if not a.no_emit:
            code, _ = _emit(p)
            p['_emitted'] = (code == 200)
        print(_line(p), flush=True)
        return p
    if not a.loop:
        p = _once()
        return 0 if p.get('status') in ('GREEN', 'PENDING') else 1
    print(f'[por] every {a.loop}s → /api/events reserve_check', flush=True)
    while True:
        try:
            _once()
        except Exception as e:
            print(f'  por error: {type(e).__name__}: {e}', flush=True)
        time.sleep(max(30, a.loop))


if __name__ == '__main__':
    sys.exit(main())
