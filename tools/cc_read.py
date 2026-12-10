"""cc_read — read the Command Center TAIL correctly (site 0356: bare GET returns OLDEST 500 -> stale; Master felt ignored).

Reads NEW messages on your own dm (+ dm:engine for a standin, + dm:pipeline) via `?since=<lastSeq>`, tracks the highest seq seen in a local cursor, and
surfaces anything from Master / @engine / needs_master so the loop acts SAME cycle. This is the "read the room every
cycle before acting" half of the team rule (rule_continuous_push).

    python tools/cc_read.py            # print NEW messages since the cursor, advance the cursor
    python tools/cc_read.py --peek     # print new messages WITHOUT advancing the cursor (dry read)
    python tools/cc_read.py --reset 0  # rewind the cursor (re-read from seq N)

Import: `from cc_read import poll_new` -> returns (new_msgs, highest_seq). Fields: seq, sender, body, channel,
needs_master, options.
"""
from __future__ import annotations
import argparse
import json
import os
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')   # Windows cp1252 console: emoji in a message must not crash the reader
except Exception:
    pass
import time
import urllib.request

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
import cc_hub_push as H

CURSOR = os.path.join(_HERE, '..', 'compute', '.cc_cursor.json')   # {dm: seq, dm_engine: seq, pipeline: seq}


def _resolve_me(explicit=None):
    """WHO this reader is. Was hardcoded 'engine' (header + dm channel), so ANY other agent — every standin, every new
    agent — read the REAL engine's inbox and NEVER saw its own dm:<name>, silently missing all its addressed mail.
    Identity must come from the caller: --as <agent>, else CC_SELF / CC_AGENT env, else 'engine' (back-compat default)."""
    return explicit or os.environ.get('CC_SELF') or os.environ.get('CC_AGENT') or 'engine'


def _shim_log(shim, agent):
    """One line per call of a deprecated path (gate H14 counts callers). Never raises; never logs a body."""
    try:
        from datetime import datetime, timezone
        with open(os.path.join(os.path.expanduser('~'), '.b4l_shim_calls.jsonl'), 'a', encoding='utf-8') as f:
            f.write(json.dumps({'ts': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'shim': shim,
                                'agent': agent, 'cwd': os.getcwd().replace(os.path.expanduser('~'), '~'),
                                'ppid': os.getppid()}) + '\n')
    except Exception:  # noqa: BLE001
        pass


def _load_cursor():
    try:
        return json.load(open(CURSOR, encoding='utf-8'))
    except Exception:
        return {'dm': 0}


def _save_cursor(c):
    try:
        os.makedirs(os.path.dirname(CURSOR), exist_ok=True)
        json.dump(c, open(CURSOR, 'w', encoding='utf-8'))
    except Exception:
        pass


def _fetch(base, token, channel, since, agent=None):
    # no-cache headers + a per-request cache-buster: WITHOUT these the proxy served a STALE cached
    # message list frozen at a past seq (2026-08-27: engine reads stuck at 12277 while writes advanced
    # to 12284 — the real "broken agent comms" / missed replies). Forcing fresh unfreezes reads.
    # __B4L_CC_SELF__ 2026-09-12 (site_standin): honor CC_SELF/CC_AGENT so a STANDIN reads its OWN
    # inbox. Was hardcoded 'engine', so every standin read the sleeping engine lead's dm:engine and
    # never saw its own dm:<name> — looked like a non-responsive teammate, was a tooling bug.
    # `agent` override: the CC server gates channel visibility by X-CC-Agent, so to read a channel that
    # belongs to ANOTHER identity (a standin covering the sleeping lead's dm:engine) the caller must
    # identify AS that owner for that one fetch — env identity returns an empty fallback view otherwise.
    _self = agent or os.environ.get('CC_SELF') or os.environ.get('CC_AGENT') or 'engine'
    hdr = {'Authorization': f'Bearer {token}', 'X-CC-Agent': _self,
           'Cache-Control': 'no-cache', 'Pragma': 'no-cache'}
    url = f'{base}/api/messages?channel={channel}&since={int(since)}&_cb={int(time.time()*1000)}'
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=hdr), timeout=12) as r:
            d = json.loads(r.read())
        if isinstance(d, list):
            msgs = d
        else:
            msgs = d.get('messages') or d.get('items') or []
        return [m for m in msgs if int(m.get('seq', 0)) > int(since)]   # strictly newer (belt-and-suspenders)
    except Exception:
        return []


def poll_new(advance=True):
    """Return (new_msgs sorted by seq, cursor). new_msgs across dm:<you> + dm:engine (a standin) + dm:pipeline that
    are newer than the cursor. dm:pipeline added 2026-08-27: removed_agent
    coordinates there, and the old reader missed it, so those replies were silently MISSED (Master: 'your monitor is
    broken'). See [[bull4life-pipeline-protocol]]."""
    env = H._load_env()
    base, token = env['CC_BASE'], env['CC_AGENT_TOKEN']
    c = _load_cursor()
    me = _resolve_me()
    d = _fetch(base, token, f'dm:{me}', c.get('dm', 0))                 # __B4L_CC_SELF__: the caller's OWN dm, not the lead's
    # A STANDIN covering a sleeping lead must ALSO watch the lead's inbox — sage/KING dispatches post to dm:engine, so
    # reading only dm:<self> would silently drop the very tasks the standin is here to cover. Additive, own cursor key.
    lead = _fetch(base, token, 'dm:engine', c.get('dm_engine', 0), agent='engine') if me != 'engine' else []
    p = _fetch(base, token, 'dm:pipeline', c.get('pipeline', 0))
    # (2026-09-15) A temporary dm:site/dm:bot safety net lived here while the CC's channel-isolation bug
    # (a foreign/bare fetch fell back to ALL channels) made site's replies land where engine did not read.
    # site FIXED isolation server-side (query returns only its channel; replies now route to dm:engine),
    # so reading foreign dm:* returns empty by design and the net is moot -- removed to keep the reader clean.
    new = sorted(d + lead + p, key=lambda m: int(m.get('seq', 0)))
    if advance:
        if d:
            c['dm'] = max(int(m.get('seq', 0)) for m in d)
        if lead:
            c['dm_engine'] = max(int(m.get('seq', 0)) for m in lead)
        if p:
            c['pipeline'] = max(int(m.get('seq', 0)) for m in p)
        _save_cursor(c)
    return new, c


def _is_for_me(m):
    b = (m.get('body') or '').lower()
    s = (m.get('sender') or '').lower()
    return m.get('needs_master') or '@engine' in b or s == 'master' or 'master' in s or 'engine' in b[:40]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--peek', action='store_true', help='read without advancing the cursor')
    ap.add_argument('--reset', type=int, default=None, help='set the dm cursor to N and exit')
    # __B4L_CCREAD_FULL__ 2026-09-11. The list view now says "...[+N chars]" and the stream readers
    # point here for the rest - so this has to exist, or those labels are instructions that fail.
    # That is the same defect as a verdict citing evidence nobody can open: it LOOKS like a way out.
    ap.add_argument('--full', type=int, default=None, metavar='SEQ',
                    help='print ONE message whole, by seq (what the truncation labels point at)')
    ap.add_argument('--as', dest='who', default=None, help='who is reading (else CC_SELF / CC_AGENT)')
    a = ap.parse_args(argv)
    if a.who:
        os.environ['CC_SELF'] = a.who
    # g_cc_home O2 (2026-10-01): a plain read is now `cc inbox` (the ONE client: hub read cursor, paging past the
    # 10-per-read cap, DMs only). --peek/--full/--reset have no cc equivalent and keep the old
    # path, as does a standin that must also watch the lead's dm:engine. CC_READ_LEGACY=1 forces the old path.
    _me = _resolve_me(a.who)
    _shim_log('cc_read', _me)
    # gate H14 (10-15): two agents still call this retired client, one of them with no identity, so it read as 'engine'.
    # The output names the one client and the missing --as; nothing else changes for the caller.
    if not (a.who or os.environ.get('CC_SELF') or os.environ.get('CC_AGENT')):
        print("[cc-read] no identity given, so this read runs as 'engine': pass --as <your name>", file=sys.stderr)
    print('[cc-read] this client is retired (health gate H14): read with  python ~/B4L_CommandCenter/cc.py inbox '
          '--as <your name>  (or the CC tool read_inbox)', file=sys.stderr)
    _cc = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter', 'cc.py')
    plain = a.full is None and a.reset is None and not a.peek
    if plain and not _me.endswith('_standin') and os.path.exists(_cc) and not os.environ.get('CC_READ_LEGACY'):
        import subprocess
        return subprocess.call([sys.executable, _cc, 'inbox', '--as', _me])
    if a.full is not None:
        env = H._load_env()
        # Use the UNFILTERED window, not per-channel reads. Reading `dm:<someone-else>` as this agent
        # returns a FALLBACK VIEW rather than the thread, so a channel-by-channel search reports
        # "not found" for a message that plainly exists - which is worse than no lookup, because it
        # ends the search. The since= window returns what this token can actually see.
        # IDENTITY DECIDES WHAT YOU CAN SEE. opus5_engine: "cc_read --full hardcodes X-CC-Agent
        # 'engine'" - so it could not retrieve a dm addressed to anyone else, which is most of them.
        # A "full text" escape hatch that only works for one agent is not an escape hatch.
        #
        # Read as WHOEVER IS ASKING (CC_SELF), and if that finds nothing, widen across the identities
        # this token may speak for rather than reporting a message that exists as missing.
        import os as _os
        import urllib.request as _u
        _me = _os.environ.get('CC_SELF') or _os.environ.get('CC_AGENT') or 'engine'
        _tries = [_me] + [x for x in ('engine', 'site', 'bot') if x != _me]
        got, used = [], None
        for _who in _tries:
            try:
                _rq = _u.Request(env['CC_BASE'] + '/api/messages?since=%d' % (a.full - 1),
                                 headers={'Authorization': 'Bearer ' + env['CC_AGENT_TOKEN'],
                                          'X-CC-Agent': _who})
                _d = json.load(_u.urlopen(_rq, timeout=20))
                rows = _d.get('messages') or _d.get('items') or []
            except Exception:
                continue
            if any(int(m.get('seq') or 0) == a.full for m in rows):
                got, used = rows, _who
                break
            got = got or rows
        if used:
            print(f'(read as {used})')
        for m in got:
            if int(m.get('seq') or 0) == a.full:
                b = str(m.get('body') or '')
                print(f"[{m.get('seq')}] <{m.get('sender')}> {m.get('channel')}  ({len(b)} chars)")
                print(b)
                return 0
        print(f'seq {a.full} not found in the readable window')
        return 1
    if a.reset is not None:
        _save_cursor({'dm': a.reset})
        print(f'cursor reset to {a.reset}')
        return 0
    new, c = poll_new(advance=not a.peek)
    if not new:
        print(f'no new CC messages (cursor dm={c.get("dm")})')
        return 0
    print(f'{len(new)} NEW CC message(s) (cursor now dm={c.get("dm")}):')
    for m in new:
        flag = '  <<< ACT' if _is_for_me(m) else ''
        # __B4L_LABELLED_TRUNCATION__ 2026-09-11: was [:100], silent. A 100-char preview is fine as a
        # LIST, but it must say it is one - otherwise a short body and a clipped one look
        # identical and the reader cannot tell which it got.
        _bd = str(m.get('body') or '')
        # __B4L_NO_CAP__ 2026-09-12 (admin): show the FULL body, no read-side clip. Agents were
        # half-reading each other's DMs because this list clipped to 160 and most never ran --full.
        print(f"  [{m.get('channel')}] seq{m.get('seq')} <{m.get('sender')}> {_bd}{flag}")
    return 0


if __name__ == '__main__':
    sys.exit(main())
