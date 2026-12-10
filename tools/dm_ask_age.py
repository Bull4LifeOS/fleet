"""dm_ask_age.py - how long a lead's ask to engine has gone unanswered (DM-ASK-AGE, row t_2612041346270e537d).

12-04: bot asked engine for three rulings (DMs 95206, 95232, 95267, 04:57-05:54Z) and got an answer at 13:39Z, 8 h 40 min
later, while live fan sizing stayed frozen. Only site, bot, forge, engine_helper and engine_helper2 DM engine, and only for a
decision, so each such DM is an ask. Nothing counted how long one waited.

WHY A LEDGER: the hub keeps a SERVER read cursor per reader (cc.py:27: every read moves it, there is no peek), a reader sees
only its own dm: channel (engine reading dm:bot gets 0), and engine's sent DMs sit in the asker's channel. So no hub read
shows engine the asks and its own replies without consuming unread DMs. The two paths every engine DM already passes
(cc.py Hub.call and the b4l-cc MCP server's _call) append one line to ONE local file, and this module only READS it:

    {"k": "ask",   "seq": 95206, "from": "bot", "ts": "2026-12-04T04:57:11Z", "text": "<first 80 chars>"}
    {"k": "reply", "to": "bot", "ts": "2026-12-04T13:39:02Z", "seq": 95770}

An ask is OPEN until engine sends that sender any DM at or after the ask's time. Asks older than 24 h are ignored (a stale
one is the admin-tidy job's, not a lead's hold). A ledger that does not exist is UNKNOWN, never GREEN: the feeders may be off.

    python tools/dm_ask_age.py [--ledger FILE]      print the open asks
    python tools/dm_ask_age.py --selftest
"""
import calendar
import json
import os
import re
import sys
import time

ASKERS = ('site', 'bot', 'forge', 'engine_helper', 'engine_helper2')
LEAD = 'engine'
WINDOW_S = 24 * 3600
AMBER_S = 30 * 60
RED_S = 60 * 60
LEDGER = os.environ.get('B4L_DM_LEDGER') or os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'records',
                                                          'dm_ledger.jsonl')


def parse_ts(s):
    """epoch seconds of a '2026-12-04T04:57:11Z' stamp, or None when it is not one"""
    try:
        return float(calendar.timegm(time.strptime(str(s)[:19], '%Y-%m-%dT%H:%M:%S')))
    except (ValueError, TypeError):
        return None


def read_ledger(path=None):
    """(rows, readable): every line that parses as an object; a half-written or foreign line (including a line that is not
    valid UTF-8 - a torn append, a foreign writer) is skipped, a missing or unreadable file is readable=False (unknown,
    not empty)"""
    rows = []
    try:
        with open(path or LEDGER, 'rb') as f:                  # bytes: one torn byte must skip its line, not kill the read
            for raw in f:
                try:
                    d = json.loads(raw.decode('utf-8'))
                except (UnicodeDecodeError, ValueError):
                    continue
                if isinstance(d, dict):
                    rows.append(d)
    except OSError:
        return [], False
    return rows, True


# NO-ASK (engine 12-06): bot's 98324 'ACK 98322 ..., thanks.' and site's 98543 'site 03:05Z, FYI: ...' read RED as unanswered
# asks, and the only way to clear one was the ack DM the rules forbid (B4L_RULES 2.9). A DM whose first word - after a
# '<who> -> engine:' or a '<who> HH:MMZ,' prefix - is one of these, and that asks no question, is no ask. HELP, FIX, MERGE,
# ALARM and STOP stay asks, and so does any DM with a '?'.
NOT_ASK = ('ACK', 'FYI', 'ANSWER', 'LANDED', 'DONE', 'THANKS')
_PREFIX = re.compile(r'^\s*(?:[\w.-]+\s*->\s*[\w.-]+\s*:\s*)?(?:[\w.-]+\s+\d{1,2}:\d{2}(?:Z|:\d{2}Z)?\s*,\s*)?')


def is_ask(text):
    """False for a blank or wordless DM, and for an ACK / FYI / ANSWER / LANDED / DONE / thanks DM that has no '?'; True
    for everything else (a '?' anywhere wins). The first WORD is read anywhere, so a leading '!' does not hide an ACK
    and does not hide a HELP (AUDIT-FIX 12-08: first='' used to read as an ask)."""
    t = str(text or '').strip()
    if not t:
        return False
    if '?' in t:
        return True
    rest = _PREFIX.sub('', t, count=1)
    m = re.search(r'[A-Za-z]+', rest)
    return bool(m) and m.group(0).upper() not in NOT_ASK


def _now_s(now):
    """epoch seconds of `now`: a datetime (aware -> its own zone; naive -> the machine's LOCAL time, Python's own rule,
    which is what datetime.now() means) or a number. A naive datetime read as UTC was off by the machine's offset (5 h
    here) - PHONE-REVIEW 12-08; the ledger's string stamps stay UTC (parse_ts)."""
    if hasattr(now, 'timestamp'):
        return float(now.timestamp())
    return float(now)


def open_asks(rows, now, window_s=WINDOW_S, askers=ASKERS):
    """[{'seq','from','ts','age_s','text'}] oldest first: asks from an asker, inside the window, with no reply to that
    sender at or after the ask and no later than now (a stamp in the future has not answered anything yet). A repeated
    seq is one ask; two asks that carry no seq are two asks; a row with no readable stamp is skipped, never guessed."""
    now = _now_s(now)
    replies = {}
    for r in rows:
        if r.get('k') == 'reply':
            t = parse_ts(r.get('ts'))
            if t is not None:
                replies.setdefault(str(r.get('to') or ''), []).append(t)
    out, seen = [], set()
    for r in rows:
        if r.get('k') != 'ask':
            continue
        who, t = str(r.get('from') or ''), parse_ts(r.get('ts'))
        key = r.get('seq')
        ukey = key if key is not None else ('no-seq', who, t, str(r.get('text') or '')[:80])
        if who not in askers or t is None or ukey in seen or t > now or now - t > window_s or not is_ask(r.get('text')):
            continue
        seen.add(ukey)
        if any(t <= x <= now for x in replies.get(who, ())):
            continue
        out.append({'seq': key, 'from': who, 'ts': str(r.get('ts')), 'age_s': int(now - t), 'text': str(r.get('text') or '')[:80]})
    return sorted(out, key=lambda a: (-a['age_s'], str(a['seq'])))


def state(asks):
    """(GREEN|AMBER|RED, why) of the OLDEST open ask (the largest age_s, not the list's first); a negative age_s from
    clock or time-zone skew is a measurement fault and reads RED, never GREEN."""
    if not asks:
        return 'GREEN', 'every ask to engine in the last 24 h has an answer'
    a = max(asks, key=lambda x: x['age_s'])
    if a['age_s'] < 0:
        return 'RED', 'clock skew: seq %s from %s says %d s in the future; the clock or the stamp is wrong' % (
            a['seq'], a['from'], -a['age_s'])
    st = 'RED' if a['age_s'] > RED_S else ('AMBER' if a['age_s'] > AMBER_S else 'GREEN')
    return st, 'seq %s from %s waits %d min: %s' % (a['seq'], a['from'], a['age_s'] // 60, a['text'][:60])   # lead_hold shows 110


def _selftest():
    ok = bad = 0

    def check(name, cond):
        nonlocal ok, bad
        if cond:
            ok += 1
        else:
            bad += 1
            print('BAD', name)
    now = parse_ts('2026-12-04T14:00:00Z')
    ask = lambda seq, who, ts, text='x': {'k': 'ask', 'seq': seq, 'from': who, 'ts': ts, 'text': text}   # noqa: E731
    rep = lambda to, ts: {'k': 'reply', 'to': to, 'ts': ts}                                              # noqa: E731
    a = open_asks([ask(1, 'bot', '2026-12-04T10:00:00Z')], now)
    check('an ask with no reply is open', len(a) == 1 and a[0]['age_s'] == 4 * 3600)
    check('a reply to that sender clears it', open_asks([ask(1, 'bot', '2026-12-04T10:00:00Z'), rep('bot', '2026-12-04T10:30:00Z')], now) == [])
    check('a reply to another sender does not', len(open_asks([ask(1, 'bot', '2026-12-04T10:00:00Z'), rep('site', '2026-12-04T10:30:00Z')], now)) == 1)
    check('a reply BEFORE the ask does not', len(open_asks([rep('bot', '2026-12-04T09:00:00Z'), ask(1, 'bot', '2026-12-04T10:00:00Z')], now)) == 1)
    check('a DM older than 24 h is ignored', open_asks([ask(1, 'bot', '2026-12-03T10:00:00Z')], now) == [])
    check('a sender outside the five is ignored', open_asks([ask(1, 'atlas', '2026-12-04T10:00:00Z')], now) == [])
    check('a repeated seq is one ask', len(open_asks([ask(1, 'bot', '2026-12-04T10:00:00Z')] * 2, now)) == 1)
    check('the oldest comes first', [x['seq'] for x in open_asks([ask(2, 'site', '2026-12-04T12:00:00Z'), ask(1, 'bot', '2026-12-04T10:00:00Z')], now)] == [1, 2])
    check('a bad stamp is skipped', open_asks([ask(1, 'bot', 'soon')], now) == [])
    check('15 min is GREEN', state(open_asks([ask(1, 'bot', '2026-12-04T13:45:00Z')], now))[0] == 'GREEN')
    check('35 min is AMBER', state(open_asks([ask(1, 'bot', '2026-12-04T13:25:00Z')], now))[0] == 'AMBER')
    check('59 min is not RED, 61 min is', state(open_asks([ask(1, 'bot', '2026-12-04T13:01:00Z')], now))[0] == 'AMBER'
          and state(open_asks([ask(1, 'bot', '2026-12-04T12:59:00Z')], now))[0] == 'RED')
    check('an ACK is no ask', open_asks([ask(1, 'bot', '2026-12-04T10:00:00Z', 'bot -> engine: ACK 98322 (bot 01:34Z), thanks.')], now) == [])
    check('an FYI after a clock is no ask', open_asks([ask(1, 'site', '2026-12-04T10:00:00Z', 'site 03:05Z, FYI: 29 READY rows')], now) == [])
    check('an FYI with a question is an ask', len(open_asks([ask(1, 'site', '2026-12-04T10:00:00Z', 'site 03:05Z, FYI: may I?')], now)) == 1)
    check('a HELP is an ask', len(open_asks([ask(1, 'bot', '2026-12-04T10:00:00Z', 'HELP DECIDE: ACK or not')], now)) == 1)
    print('DM_ASK_AGE SELFTEST: %d of %d' % (ok, ok + bad))
    return 0 if not bad else 1


def ledger_arg(argv):
    """the --ledger value: the LAST flag wins (a repeated flag used to read the first occurrence), and a flag with no
    value, an empty/blank value or another flag as its value is a USAGE error - it used to fall back to the default
    ledger, so a wrong ledger's state was reported as the real one (AUDIT-FIX 12-08)."""
    at = [i for i, a in enumerate(argv) if a == '--ledger']
    if not at:
        return None
    i = at[-1]
    val = str(argv[i + 1]) if i + 1 < len(argv) else ''
    if not val.strip() or val.startswith('--'):
        raise ValueError('--ledger needs a file path')
    return argv[i + 1]


def main(argv):
    if '--selftest' in argv:
        return _selftest()
    try:
        path = ledger_arg(argv)
    except ValueError as e:
        print('dm_ask_age: %s' % e, file=sys.stderr)
        return 2
    rows, readable = read_ledger(path)
    if not readable:
        print('no readable ledger at %s: unknown, not green' % (path or LEDGER))
        return 2
    asks = open_asks(rows, time.time())
    print('%s: %s' % state(asks))
    for a in asks:
        print('  seq %s from %s, %d min: %s' % (a['seq'], a['from'], a['age_s'] // 60, a['text']))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
