#!/usr/bin/env python3
"""scoreboard.py - what the leader's work gained, in one table (engine, 2026-11-01; the admin: "are you even improving something or just burning?").

One row per candidate that passed every gate (selection weeks, replicate, a marginal holdout on accounts no hunt selected on, the looks-corrected bar) and went to the bot.
The row keeps the honest numbers: the holdout median against the plain default, better / worse accounts, the bootstrap p, n_eff, the looks and the bar, when it was sent and what the
bot said. Nothing here says a candidate earns money: the bot's answer and the fund test account do. The file is ~/B4L/agents/engine/scoreboard.json (a list of rows).

    python tools/scoreboard.py              the table as markdown, with the totals
    python tools/scoreboard.py add '<json>' append a row (fields below)
    python tools/scoreboard.py --selftest
"""
import json
import os
import sys

PATH = os.path.expanduser('~/B4L/agents/engine/scoreboard.json')
FIELDS = ('coin', 'candidate', 'default', 'stack', 'better', 'worse', 'boot_p', 'n_eff', 'looks', 'sent', 'bot', 'note')


def load(path=PATH):
    try:
        return json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return []


def gain(r):
    d, s = r.get('default'), r.get('stack')
    return (s / d - 1) * 100.0 if d and s else None


def bar(r):
    return 0.05 / max(1, int(r.get('looks') or 1))


def passes(r):
    bp = r.get('boot_p')
    return bp is not None and bp < bar(r) and (r.get('better') or 0) > (r.get('worse') or 0)


def table(rows):
    out = ['| coin | candidate | holdout median (default to stack) | gain | better/worse | boot p | n_eff | looks (bar) | sent | bot |', '|---|---|---|---|---|---|---|---|---|---|']
    for r in rows:
        g = gain(r)
        out.append('| %s | %s | %s to %s | %s | %s/%s | %s | %s | %s (%.4f) | %s | %s |' % (
            r.get('coin'), r.get('candidate'), r.get('default'), r.get('stack'), ('%+.1f%%' % g) if g is not None else '-', r.get('better'), r.get('worse'),
            r.get('boot_p'), r.get('n_eff'), r.get('looks'), bar(r), r.get('sent', '-'), r.get('bot', 'pending')))
    ok = [r for r in rows if passes(r)]
    taken = [r for r in rows if str(r.get('bot', '')).lower().startswith(('taken', 'test tag', 'loaded'))]
    out += ['', 'rows %d; pass every number gate %d; taken by the bot %d; declined %d; pending %d' % (
        len(rows), len(ok), len(taken), sum(1 for r in rows if str(r.get('bot', '')).lower().startswith('declined')),
        sum(1 for r in rows if str(r.get('bot', 'pending')).lower().startswith('pending'))),
        'Not proven live: only the bot and the fund test account can prove a gain.']
    return '\n'.join(out)


def selftest():
    r = {'coin': 'X', 'candidate': 'c', 'default': 100.0, 'stack': 110.0, 'better': 20, 'worse': 4, 'boot_p': 0.001, 'looks': 4, 'bot': 'pending'}
    assert abs(gain(r) - 10.0) < 1e-9 and abs(bar(r) - 0.0125) < 1e-12 and passes(r)
    assert not passes(dict(r, boot_p=0.02)) and not passes(dict(r, better=3)) and not passes({})
    t = table([r, dict(r, bot='declined (reason)')])
    assert 'rows 2; pass every number gate 2' in t and 'declined 1' in t and 'pending 1' in t
    print('SCOREBOARD SELFTEST: 3 of 3')
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['add'] and len(argv) == 2:
        rows = load()
        rows.append({k: v for k, v in json.loads(argv[1]).items() if k in FIELDS})
        json.dump(rows, open(PATH, 'w', encoding='utf-8'), indent=1)
        print('rows', len(rows))
        return 0
    print(table(load()))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
