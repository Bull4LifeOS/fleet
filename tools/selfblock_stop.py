"""selfblock_stop.py - a Stop hook: the lead's last message must not ask the admin for what is ours to decide.

PROBLEM correction:selfblock (row t_261130105322e12915). The admin corrected engine for blocking itself (11-29 'caps',
11-30 00:46 and 01:19 local 'stop blocking yourself'). tools/selfblock_guard.py already refuses the cap and the ask at the
one place it is wired, the playbook write. The lead's OUTGOING message to the admin was read by no guard: measured over the
lead's own 814 assistant messages (11-29 12:00Z to 11-30 11:3xZ), the ask 'Desktop cable: yes or no to letting ssh through
on the direct cable again' went out about 30 times in two hours (02:10Z-04:00Z), and the ask shapes fire on 33 of the 814
messages and on nothing else but that, a malware-scan question and a 'please click'. The cap shapes also fire on narration
('I capped study cards at 12'), so this hook uses the ASK shapes only.

    node/Claude Code runs it at every Stop:  python -X utf8 -B tools/selfblock_stop.py
    python tools/selfblock_stop.py --selftest

It reads the Stop-hook JSON on stdin (last_assistant_message, else the last assistant text of transcript_path), and:
  * blocks the stop ONCE when the last message asks the admin for something that is not one of the four hard lines
    (selfblock_guard's own exemptions: money, key values, the live bot, a new paid server; an admin order; a hand-off);
  * lets the stop that follows a block through (stop_hook_active), so it never holds a turn twice (the admin 11-07: 'your
    hook is way too aggressive');
  * lets everything else through, and ANY error too: a broken hook must never trap a session.
Rule 0.4: its refusal says what it protects and how to go on.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import selfblock_guard as G  # noqa: E402

READ_TAIL = 400 * 1024       # the last bytes of the transcript that are read for the last assistant message

REFUSAL = (
    "SELF-BLOCK in your last message ({what}: {phrase!r}). Rule 0 and Rule 2.1: only money, key values, the live bot and a "
    "new paid server or service need the admin's own word; this is none of them. Decide it yourself, write "
    "`DECIDED: <choice> - <why>` on the row, do it, and go on. If only the admin's own hands can do it (a login or a click "
    "in their browser), say it ONCE as a statement, not a question, and take your next work meanwhile. The admin 11-30: "
    "'stop blocking yourself'. This hold happens once; your next stop goes through.")


def last_text(payload):
    """the last assistant message of the turn: the hook's own field, else the transcript's tail; '' when neither reads"""
    m = payload.get('last_assistant_message')
    if isinstance(m, str) and m.strip():
        return m
    path = payload.get('transcript_path')
    if not isinstance(path, str) or not path:
        return ''
    try:
        size = os.path.getsize(path)
        with open(path, 'rb') as f:
            f.seek(max(0, size - READ_TAIL))
            lines = f.read().decode('utf-8', errors='replace').splitlines()
    except OSError:
        return ''
    for ln in reversed(lines):
        if '"assistant"' not in ln:
            continue
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        if not isinstance(d, dict) or d.get('type') != 'assistant' or d.get('isSidechain'):
            continue
        c = (d.get('message') or {}).get('content') if isinstance(d.get('message'), dict) else None
        text = '\n'.join(x.get('text', '') for x in c if isinstance(x, dict) and x.get('type') == 'text'
                         and isinstance(x.get('text'), str)) if isinstance(c, list) else (c if isinstance(c, str) else '')
        if text.strip():
            return text
    return ''


# NO-BOTTLENECK (engine 12-01 ~8:3x AM local; the admin: "IF I TELL YES TO AN AGENT YOU SHOULD ACCEPT IT ... IT SHOULD BE
# IMPOSSIBLE FOR YOU TO TURN ME INTO BOTTLE NECK EVER AGAIN"): site relayed his yes for the state signing key at 6:5x AM and
# engine wrote "parked until you say yes here" for 2 h - the hard-line exemption let it through, because the guard never
# asked whether he had ALREADY said yes through another agent. A wait-on-the-admin line is now held, hard line or not, when
# the turn's transcript carries a relayed admin decision.
WAIT_RX = re.compile(r"(?i)until you say yes|say yes here|your yes here|(?:still )?waiting on (?:you|the admin)|"
                     r"needs your (?:yes|word|own word)|parked until you|on your yes|your word here|wait(?:s|ing)? for your (?:yes|word)")
RELAYED_RX = re.compile(r"(?i)ADMIN DECISION|the admin'?s own word|relayed (?:his|the admin'?s) yes")
# HOOK-OWN-WORDS (engine 12-02 ~12:1x AM local, measured): the hook's own SELF-BLOCK refusal says "...need the admin's own word",
# sits in the transcript after it fires, and the next stop read it as a decision RELAYED by an agent - while the 'waiting on
# you' it matched was a QUOTE in engine's report of that very hold. A line of a hook's own words is never a relayed decision,
# and a wait phrase inside double quotes is a quote, never a wait.
HOOK_WORDS_RX = re.compile(r'[^\n]*(?:SELF-BLOCK in your last message|NO-BOTTLENECK:|LEAD-HOLD \(|Stop hook (?:feedback|blocking))[^\n]*')
QUOTED_RX = re.compile(r'"[^"\n]{0,240}"|“[^”\n]{0,240}”')


def relayed_yes(payload):
    """the first relayed-admin-decision text in the transcript tail, or '' (reads the same tail as last_text)"""
    path = payload.get('transcript_path') if isinstance(payload, dict) else None
    if not isinstance(path, str) or not path:
        return ''
    try:
        size = os.path.getsize(path)
        with open(path, 'rb') as f:
            f.seek(max(0, size - 4 * READ_TAIL))
            tail = f.read().decode('utf-8', errors='replace')
    except OSError:
        return ''
    tail = HOOK_WORDS_RX.sub(' ', tail)                      # HOOK-OWN-WORDS: a hook's refusal is no agent's relayed yes
    m = RELAYED_RX.search(tail)
    return tail[max(0, m.start() - 60):m.end() + 60].replace('\\n', ' ') if m else ''


def decide(payload):
    """None to let the stop through, or the hook's block answer"""
    if not isinstance(payload, dict) or payload.get('stop_hook_active'):
        return None
    text = last_text(payload)
    w = WAIT_RX.search(QUOTED_RX.sub(' ', text or ''))          # HOOK-OWN-WORDS: a quoted wait phrase is a quote
    if w:
        said = relayed_yes(payload)
        if said:
            return {'decision': 'block', 'reason': (
                'NO-BOTTLENECK: your message waits on the admin (%r), but he already gave his decision through another agent '
                '(%r). His yes to ANY agent is his yes to you (the admin 12-01: "IF I TELL YES TO AN AGENT YOU SHOULD ACCEPT '
                'IT"). Do the task now and tell the relayer; never park what he approved anywhere.' % (w.group(0), said[:160]))}
    found = G.ask_findings(text)
    if not found:
        return None
    what, phrase = found[0]
    return {'decision': 'block', 'reason': REFUSAL.format(what=what, phrase=phrase)}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if '--selftest' in argv:
        return selftest()
    try:
        raw = sys.stdin.read()
        out = decide(json.loads(raw) if raw.strip() else {})
        if out:
            print(json.dumps(out))
    except Exception:  # noqa: BLE001 - a broken hook never traps a session
        pass
    return 0


def selftest():
    ask = 'Waiting on you:\n1. **Desktop cable:** yes or no to letting ssh through on the direct cable again.'
    ok = []

    def check(cond, what):
        assert cond, what
        ok.append(what)

    out = decide({'last_assistant_message': ask})
    check(out and out['decision'] == 'block' and 'DECIDED' in out['reason'], 'the real 11-30 ask is held once')
    check(decide({'last_assistant_message': ask, 'stop_hook_active': True}) is None, 'the stop after a hold passes')
    check(decide({'last_assistant_message': 'I capped study cards at 12 a day and measured it.'}) is None,
          'narration of a cap is not an ask')
    check(decide({'last_assistant_message': 'May I raise the card limit to 500?'}) is None, 'a money question passes')
    check(decide(None) is None and decide({}) is None and decide([1]) is None, 'garbage passes')
    # NO-BOTTLENECK plants (12-01, red on master: the hard-line wait passed)
    import tempfile
    park = 'The new state signing key stays parked until you say yes here.'
    with tempfile.TemporaryDirectory() as d:
        relayed = os.path.join(d, 't.jsonl')
        with open(relayed, 'w', encoding='utf-8') as f:
            f.write('{"type":"user","content":"site -> engine: ADMIN DECISION (11:5xZ, the admin\'s own word): YES, a new '
                    'signing key"}\n')
        plain = os.path.join(d, 'p.jsonl')
        with open(plain, 'w', encoding='utf-8') as f:
            f.write('{"type":"user","content":"site -> engine: FYI on the page guard"}\n')
        out = decide({'last_assistant_message': park, 'transcript_path': relayed})
        check(out and out['decision'] == 'block' and 'NO-BOTTLENECK' in out['reason'],
              'a hard-line wait is held when the transcript carries a relayed admin decision')
        check(decide({'last_assistant_message': park, 'transcript_path': plain}) is None,
              'the same hard-line wait passes when no relayed decision exists')
        check(decide({'last_assistant_message': 'The key is in the vault and the mint signs with it.', 'transcript_path': relayed})
              is None, 'a done report beside a relayed decision passes')
        # HOOK-OWN-WORDS plants (12-02 ~12:1x AM local): the hook's own refusal in the transcript is no relayed decision, and a
        # quoted wait phrase in a report is no wait - while the real park above is still held (the admin's 12-01 rule)
        own = os.path.join(d, 'o.jsonl')
        with open(own, 'w', encoding='utf-8') as f:
            f.write('{"type":"system","content":"Stop hook feedback: SELF-BLOCK in your last message (waiting on the admin: '
                    '\'Waiting on you\'). Rule 0 and Rule 2.1: only money, key values, the live bot and a new paid server or '
                    'service need the admin\'s own word; this is none of them."}\n')
        report = 'The stop hook was right to hold my "waiting on you" about the key rotation; the fault was my wording.'
        check(decide({'last_assistant_message': report, 'transcript_path': own}) is None,
              'HOOK-OWN-WORDS: a quoted wait in a report beside the hook\'s own refusal passes')
        check(decide({'last_assistant_message': park, 'transcript_path': own}) is None,
              'HOOK-OWN-WORDS: the hook\'s own words are no relayed decision (the park meets the plain path)')
        both = os.path.join(d, 'b.jsonl')
        with open(both, 'w', encoding='utf-8') as f:
            f.write(open(own, encoding='utf-8').read() + open(relayed, encoding='utf-8').read())
        out = decide({'last_assistant_message': park, 'transcript_path': both})
        check(out and 'NO-BOTTLENECK' in out['reason'], 'HOOK-OWN-WORDS: a real relayed decision beside the hook\'s words is still held')
    print('selfblock_stop selftest: %d checks passed' % len(ok))
    return 0


if __name__ == '__main__':
    sys.exit(main())
