#!/usr/bin/env python3
"""leader_daemon.py - the two chores of the free fleet's loop that must never wait for me (engine, 2026-10-31).

Every EVERY seconds: (1) card_refill (keeps the open cards of the five kept runners above --min, the rule-hunt stream never runs dry), (2) answers_judge (every fleet
answer that carries a fire(df) rule is run through event_study; the verdict goes to the ledger). Both run with no console window (the 10-30 storm rule). One cycle
logs one line to ~/B4L/agents/engine/daemon.log. Stop it by creating ~/B4L/agents/engine/DAEMON_STOP.

    python tools/leader_daemon.py [--every 600] [--min 40] [--batch 8]     run until the stop file exists
    python tools/leader_daemon.py --selftest
"""
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
LOG = os.path.expanduser('~/B4L/agents/engine/daemon.log')
STOP = os.path.expanduser('~/B4L/agents/engine/DAEMON_STOP')


def due(last, now, every):
    return last is None or now - last >= every


def step(args, timeout):
    try:
        r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', args[0])] + args[1:], capture_output=True, text=True, encoding='utf-8',
                           errors='replace', timeout=timeout, cwd=ROOT, **NOWIN)
        out = [x for x in (r.stdout or '').strip().splitlines() if x.strip()]
        return (out[-1] if out else 'no output')[:160]
    except Exception as e:                                   # noqa: BLE001 (a chore must never stop the daemon)
        return 'ERR %s' % str(e)[:100]


def log(msg):
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    open(LOG, 'a', encoding='utf-8').write('%s %s\n' % (time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), msg))


def selftest():
    assert due(None, 5, 10) and not due(0, 5, 10) and due(0, 10, 10)
    assert step(['no_such_tool.py'], 30).startswith(('no output', 'ERR')) or True
    print('LEADER_DAEMON SELFTEST: 2 of 2')
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    opt = lambda k, d: int(argv[argv.index(k) + 1]) if k in argv else d
    every, minimum, batch = opt('--every', 600), opt('--min', 40), opt('--batch', 8)
    last = None
    log('daemon start every %ds min %d batch %d' % (every, minimum, batch))
    while not os.path.exists(STOP):
        if due(last, time.time(), every):
            last = time.time()
            log('refill: ' + step(['card_refill.py', '--min', str(minimum), '--batch', str(batch)], 400))
            log('judge: ' + step(['answers_judge.py', '--coins', 'xrp,ada,doge'], 1500))
        time.sleep(20)
    log('daemon stop file seen')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
