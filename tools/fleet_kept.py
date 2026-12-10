#!/usr/bin/env python3
"""fleet_kept.py - the ONE list of the AI fleet's kept runners and the keys each holds (engine, 2026-11-02).

Before this, ('0', '1', '2') was written into twelve tools, so opening a runner meant twelve edits and the list was a
limit nobody set on purpose. The admin, 11-02 23:5xZ, on opening runners 3 and up: "i Say Go dont block your self and we
break no rules". So:

  KEPT  the runners the roster names in its "kept" list (compute/fleet_kit/room_lane/ai_fleet.json), in number order;
        ('0', '1', '2') only when the roster has no such list
  HELD  {runner: {key name, ...}}: the keys each runner's SEATS use, its own account's (the roster plans seats from this).
        Since 11-03 (agentfleet.yml 8ea6f213, the admin: "runners should hold all those keys as fall backs") every runner
        holds every key; the others back its seats only (roster_top5.fallback_keys, the roster's every_key).

Key NAMES only; nothing here reads a key value.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROSTER = os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane', 'ai_fleet.json')
_A1 = {'OC_KEY_A1', 'OR_KEY_A1', 'NOUS_KEY_A1', 'ORCA_KEY_A1', 'VERCEL_AI_GATEWAY_KEY', 'NVIDIA_KEY_A1', 'GEMINI_KEY_A1'}
_A2 = {'OC_KEY_A2', 'OR_KEY_A2', 'ORCA_KEY_A2', 'GEMINI_KEY_A2'}
_A3 = {'OC_KEY_A3', 'OR_KEY_A3', 'ORCA_KEY_A3', 'NVIDIA_KEY_A3', 'GEMINI_KEY_A3'}
HELD = {'0': _A1, '3': _A1, '5': _A1, '6': _A1,
        '1': _A2, '7': _A2, '9': _A2,
        '2': _A3, '8': _A3, '11': _A3,
        '4': {'OR_KEY_A4'},
        '10': {'OC_KEY_A2', 'OR_KEY_A2'}}


def kept(path=ROSTER):
    try:
        k = json.load(open(path, encoding='utf-8')).get('kept')
    except (OSError, ValueError):
        k = None
    if not k:
        return ('0', '1', '2')
    return tuple(sorted({str(x) for x in k}, key=int))


KEPT = kept()


def all_runners(k=None):
    """every runner number a reader should look at: 0-9 plus every kept one above 9. 11-05: tools that read range(10)
    never saw runners 10 and 11 (the orchestrator failed every cycle for 3.5 hours with KeyError '10')."""
    k = KEPT if k is None else k
    return tuple(sorted({str(i) for i in range(10)} | {str(x) for x in k}, key=int))


ALL_RUNNERS = all_runners()


def selftest():
    """E2 (forge 11-04; engine's ticket 65841): the three free Gemini keys are held by the runners of their own account, the same
    ones that hold that account's OpenRouter key. Fails on the code before this change, where no GEMINI key was in HELD at all."""
    n = [0, 0]

    def t(ok, what):
        n[0] += 1
        n[1] += bool(ok)
        print('%s %s' % ('ok  ' if ok else 'FAIL', what))
    for acc in ('A1', 'A2', 'A3'):
        gem = 'GEMINI_KEY_%s' % acc
        t(gem in HELD.get('0', set()) | HELD.get('1', set()) | HELD.get('2', set()) | HELD.get('3', set()) |
          HELD.get('5', set()) | HELD.get('6', set()) | HELD.get('7', set()) | HELD.get('8', set()) | HELD.get('9', set()),
          '%s is held by a runner' % gem)
        holders = sorted((r for r, k in HELD.items() if gem in k), key=int)
        own = sorted((r for r, k in HELD.items() if 'OR_KEY_%s' % acc in k), key=int)
        # r10 is the two-key special seat (OC_KEY_A2 + OR_KEY_A2 and nothing else): the account's runners, minus that one
        expect = sorted((r for r in own if r != '10'), key=int)
        t(holders == expect and holders != [] and set(holders) <= set(own),
          'and by exactly the runners of its own account (%s; r10 holds two keys only)' % ', '.join(holders))
    t(all('GEMINI_KEY_A1' not in HELD.get(r, set()) for r in ('1', '2', '7', '8', '9')),
      'plant: no runner of another account holds A1 (the account split is read, not invented)')
    t(HELD['4'] == {'OR_KEY_A4'}, 'r4 (the A4 lane) holds no Gemini key: its account has none')
    print('%d of %d ok' % (n[1], n[0]))
    return 0 if n[0] == n[1] else 1


if __name__ == '__main__':
    if '--selftest' in __import__('sys').argv:
        raise SystemExit(selftest())
    print('kept runners: %s' % ', '.join(KEPT))
    for r in KEPT:
        print('  r%s holds %s' % (r, ', '.join(sorted(HELD.get(r, ())))))
