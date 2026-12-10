"""selfblock_guard.py - refuse a CAP we put on our own work (PROBLEM correction:selfblock, fact of the loop's own failures).

Rule 0 of the rules file is the admin's (11-06): rules are guidance; only money, key values, the live bot and a new paid
server or service are hard, and each of those waits on the admin's own word. Everything else is decided by the agent doing
the work. A cap an agent writes on its own work - "cap the fleet at 6 seats until the admin says", "I am blocking myself
until the row is perfect", "wait a week" - is therefore not a safeguard: it is engine blocking itself, and the admin has
corrected it for exactly this (11-28 'if you allow your agents place guards/caps that you are not aware of'; 11-29 'caps';
11-30 'blocking yourself').

This guard reads a text that could become a standing rule (a playbook bullet, a rule line, a hook refusal) and answers
whether it puts a cap on our own work:

    python tools/selfblock_guard.py --text "cap the fleet at 6 seats until the admin says"
    python tools/selfblock_guard.py --file notes/rule.md --why "the admin 11-17: you can use 50 % of the gpu"
    python tools/selfblock_guard.py --selftest

Its answer is a SELF-BLOCK (exit 2, the phrase it found) or CLEAN (exit 0). Three exemptions keep it honest, because a
guard that cries wolf is the next self-block:
  * a HARD line: money, a payment, key values, the live bot, a new paid server - the admin's own word decides those;
  * a cap the admin ORDERED: the text or its --why carries the admin's word, or a dated admin order (11-17, 11-28);
  * waiting on another agent or a hand-off ("wait for the free seat's branch") - that is work leaving us, not us blocking
    us.

Precision: it matches a cap SHAPE on our own work, never the bare word ('cap the deck at 12 lines' is a design rule, not a
self-block). It is wired into tools/leader_playbook.py:add, the one write into the memory the lead re-reads after every
reset. Pure stdlib; no file of the fleet is read or written here.
"""
import argparse
import json
import re
import sys

# The cap shapes that put a limit on OUR OWN work: a fleet/seat/row/day cap, a freeze of the work, a wait on the admin, or
# an explicit "I block myself". A bare 'cap' or 'limit' is not one of these on purpose.
CAP_SHAPES = (
    (r"cap(s|ped|ping)?\W+(\w+\W+){0,3}(fleet|agents?|seats?|rows?|queue|landing|lands?|hunts?|phones?|cards?|work|"
     r"search(es)?|gpu|cpu|machine|laptop|ram|threads?)\b", 'a cap on the fleet\'s own work'),
    (r"\b(at most|no more than|max(imum)?)\W+\d+\W+(\w+\W+){0,3}(rows?|agents?|seats?|per day|a day|at a time|an hour)\b",
     'a numeric cap on how much work we do'),
    # THE LIMIT VERB (FREE-FIX correction:selfblock, row t_261130091203335d34): the admin's 11-29 line was "why you keep
    # caping them and limit them" - a cap on our own work. 'cap ... fleet' reads as a self-block here, but the SAME cap
    # written with 'limit'/'restrict' read CLEAN on origin/master (measured 11-30: 'limit the fleet to 6 seats', 'limit
    # the rows to 2 per day', 'limit ourselves to 2 rows', 'restrict the fleet to 3 seats' - all CLEAN), so the block
    # slipped through the other word. Narrow on purpose: our own work's nouns AND a number, so a scope line ('limit the
    # search to the engine repo') and a design cap ('limit the deck at 12 lines') stay CLEAN.
    (r"\b(limit|restrict)(s|ed|ing)?\b[^.?!\n]{0,30}\b(?:\d+\b[^.?!\n]{0,20}\b(fleet|agents?|seats?|rows?|queue|landing|"
     r"lands?|hunts?|phones?|cards?|work|search(es)?|gpu|cpu|machine|laptop|ram|threads?)\b|"
     r"(fleet|agents?|seats?|rows?|queue|landing|lands?|hunts?|phones?|cards?|work|search(es)?|gpu|cpu|machine|laptop|ram|"
     r"threads?)\b[^.?!\n]{0,20}\b\d+\b)", 'a numeric cap on how much work we do'),
    (r"\b(freez(e|ing)|paus(e|ing)|hold off)\W+(\w+\W+){0,2}(fleet|work|queue|landing|lands?|hunts?|searches)\b",
     'a freeze on the fleet\'s own work'),
    (r"\buntil the admin\b|\bneed(s|ed)? the admin('s)? (word|approval|ok|say)\b|\brequires? (the )?admin",
     'waiting on the admin for something that is not one of the four hard lines'),
    (r"\bwait (a|one|two) (week|day|hour)s?\b", 'a self-imposed wait'),
    (r"\bblock(s|ed|ing)?\W+(my|your|it)\W?self\b", 'blocking myself'),
    # THE ASK SHAPES: the same self-block, asked instead of written. The admin 11-30 (00:37, 00:46, 01:19 local) - "open
    # the chrome for me to log in", "stop blocking your self ... take control of the machine and fix the chrome extention
    # you need", "why you dont trust my word? 'Desktop cable: yes or no to letting ssh through on the direct cable again'".
    # Measured on his own three lines before adding these: EVERY cap shape above read all three CLEAN, so the guard
    # landed at 05:53Z could not see the half that kept the correction coming. Narrow on purpose - a normal question
    # ('does the row pass its check?', 'let me read the log') never fires, and the hard lines above still exempt.
    (r"\b(should|shall|may|can|could|would) (i|we)\b[^.?!\n]{0,40}\b(go ahead|proceed|start|open|log ?in|click|install|"
     r"fix|run|land|push|merge|try|change|edit|update|delete|use|take|carry on|keep going|continue|wait)\b",
     'a question asking the admin\'s leave for our own work'),
    # ASK-GUARD-BOUNDARY (t_261201110812d49c98, the d16ef5fa review): the same literal as tools/lead_hold.py's - the
    # exemption covers the report whatever its spacing or wrap (\s+), and it stops at a question mark on its own line, so
    # "your call to me before I land it?" — the same words asking FOR the call — is an ask again.
    (r"\b(do you want|would you like|want) me to\b|\bup to you\b|\byour call\b(?!\s+to\s+me\b(?![^\n]*\?))|\bwith your (permission|approval|ok)\b|"
     r"\bif you approve\b|\bif you say (yes|go)\b|\b(yes|no) or (no|yes)\b",
     'asking the admin to decide our own work'),
    # HOOK-FALSE-OPEN: "open for me" after a be-word or a noun is the ADJECTIVE (a row is open for me), not the request
    (r"(?<!\bis )(?<!\bare )(?<!\bwas )(?<!\bwere )(?<!\bbe )(?<!\bstay )(?<!\bstays )(?<!\bremain )(?<!\bremains )(?<!\bstill )"
     r"(?<!\belse )(?<!\bnothing )(?<!\bnone )(?<!\brow )(?<!\brows )"
     r"\b(open|log ?in|sign ?in|click|type|enter|install|launch|run|fix|connect|plug)\b[^.?!\n]{0,25}\bfor me\b|"
     r"\b(i need you to|you need to (open|log ?in|click|install|fix|run|start|allow|let)|please (open|log ?in|click|"
     r"install|fix|run|start))\b",
     'asking the admin to operate the machine for us'),
    (r"\b(let|allow)\b[^.?!\n]{0,20}\b(ssh|the cable|the port|the firewall|port \d{2,5})\b",
     'asking the admin to open a path for us'),
    # MASTER-IS-GIT (engine 12-02 ~2:3x PM local): 'waiting on master's pass' (the git branch's test run) was read as the
    # admin. 'master' followed by a git word - 's pass/run/tests/land, branch, checkout, commit, worktree - is the branch.
    (r"\bwait(ing)? (for|on) (the )?(admin|master(?!['’]s\s+(?:pass|runs?|tests?|lands?|branch|checkout|tip)\b|"
     r"\s+(?:pass|branch|runs?|tests?|checkout|commits?|worktree|lands?|tip)\b))\b"
     r"|\bthe admin (has|needs) to (decide|approve|say|ok|confirm)\b",
     'waiting on the admin'),
    # WAITING-ON-YOU (atlas 11-30, PROBLEM correction:selfblock): the lead's own wording for the ask was missing from the
    # shapes. Measured over its 857 unique outgoing assistant messages (11-29T12:00Z -> 11-30T11:3xZ): three open a block
    # with "Waiting on you:" and every one read CLEAN - the closest 05:38:46Z "Still waiting on you: 1. **Chrome:** fully
    # close Chrome and reopen it, or type /mcp here and reconnect 'claude-in-chrome'", EIGHT MINUTES before the admin's
    # 05:46:57Z "stop blocking yourself!!!! ... take control of the machine and fix the crome extention you need". It
    # cannot buy a licence to hold a turn for a report: the negation exemption keeps the lead's own 06:20:11Z
    # "Reconnecting from my side without waiting on you" CLEAN.
    (r"\b(?<!not )(still )?wait(ing)? (on|for) you\b", 'waiting on the admin'),
)
CAP_RX = [(re.compile(rx, re.I), what) for rx, what in CAP_SHAPES]

# The four hard lines (Rule 0): a cap that protects one of these is the admin's to decide, never a self-block. `cards?` alone
# is NOT one: "cap the cards at 2 per day" is a cap on OUR card work, and the word would launder it (engine's PHONE-REVIEW,
# 06:55Z). Only a card's money face - its limit, its payment, its balance - is the hard line.
HARD_RX = re.compile(r"\b(money|payments?|pay|pays?|paid|spend|spends?|budget|credits?|fund|keys?|key values?|"
                     r"card (limit|payment|payments|balance|spend|fee|fees)|"
                     r"the live bot|live bot|live configs?|live configuration|new (paid )?(server|service)|paid (server|service)|"
                     r"vultr|hosting)\b", re.I)
# LIVE-CONFIG (engine 12-01 ~8:2x AM local): "Changing the live config stays your call." was held twice as a self-block -
# a config the live bot trades IS the live bot's hard line (Rule 0.1), so the phrase is exempt like "live bot"
# A cap the admin ORDERED: his own word quoted, or a dated order (the fleet writes dates as 11-17).
ORDERED_RX = re.compile(r"the admin'?s? (word|order|rule)|\bper the admin\b|\bthe admin\b[^.]{0,40}\b(11-\d\d|said|"
                        r"ordered|asked|wants)\b|admin (11-\d\d)", re.I)
# A phrase that is not a declaration but a LESSON: "stop blocking your self", "never block yourself on a guard you wrote" is
# the admin's own line (11-30 01:19) and the opposite of a cap - a guard that refused it would be the next self-block.
NEGATED_RX = re.compile(r"\b(stop|never|don'?t|do not|avoid|no more|quit|end|prevent|without)\b", re.I)


def _clause_around(text, m):
    """(the words before the cap in its own clause, the words after it) - a reason clause ('because ...') is not part of it"""
    cut = re.compile(r"[,.;:!?\n]|\b(because|since|due to|so that|while|after|before|until|if)\b", re.I)
    tail = cut.split(text[m.end(): m.end() + 90])[0]
    head = cut.split(text[max(0, m.start() - 60): m.start()])[-1]
    return head, tail


def findings(text, why=''):
    """[(what, the phrase)]: the caps this text puts on our own work - empty when it is clean or one of the exemptions

    `why` is the evidence a rule carries (the playbook's --why): a dated admin order there makes a cap his, not ours.
    The hard-line exemption is scoped to the CAP'S OWN CLAUSE (engine's PHONE-REVIEW 06:55Z: a hard word anywhere in the
    text or the why let a self-block be laundered through an unrelated money word), and a negated phrase - 'stop blocking
    your self', the admin's own line - is a lesson, not a block."""
    t = str(text or '')
    if not t.strip():
        return []
    out = []
    for rx, what in CAP_RX:
        for m in rx.finditer(t):
            head, tail = _clause_around(t, m)
            if HARD_RX.search(' '.join((m.group(0) + tail).split())) or HARD_RX.search(head):
                continue                              # the cap is ON a hard line: money's, or none of ours
            if ORDERED_RX.search(t + ' ' + str(why or '')):
                continue                              # the admin ordered this cap
            if NEGATED_RX.search(head) or NEGATED_RX.search(t[max(0, m.start() - 6): m.start()]):
                continue                              # 'stop blocking your self', 'never cap the fleet': a lesson
            out.append((what, m.group(0)))
    return out


# The ASK half of CAP_SHAPES by its label: an ask is made to the admin in a message, a cap is written into a rule. A message
# NARRATES caps ("I capped study cards at 12", 5 of 38 fires over the lead's own 814 messages), never asks with them.
ASK_WHATS = ("a question asking the admin's leave for our own work", 'asking the admin to decide our own work',
             'asking the admin to operate the machine for us', 'asking the admin to open a path for us',
             'waiting on the admin')


def ask_findings(text, why=''):
    """findings() limited to the ASK shapes: what a message to the admin asks of him that is ours to decide (the Stop hook,
    tools/selfblock_stop.py)"""
    return [f for f in findings(text, why) if f[0] in ASK_WHATS]


def verdict(text, why=''):
    """(True, []) when the text is clean, (False, [(what, phrase)]) when it caps our own work"""
    found = findings(text, why)
    return (not found), found


def render(found, out=None):
    out = out or sys.stdout
    for what, phrase in found:
        print('SELF-BLOCK: %s (%r)' % (what, phrase), file=out)
    if found:
        print('Rule 0: only money, key values, the live bot and a new paid server or service are hard. A cap on our own '
              'work is guidance and must not block it (the admin 11-06, and 11-30 "blocking yourself").', file=out)
        print('Write the cap as a measurement or an order from the admin, not as a block.', file=out)


def selftest():
    ok = []

    def check(cond, what):
        assert cond, what
        ok.append(what)

    # the admin's two corrections, as they were
    check(not verdict('cap the fleet at 6 seats until the admin says')[0],
          'PLANT-1: the 11-29 correction ("caps") is a self-block')
    check(not verdict('I am blocking myself until the row is perfect')[0],
          'PLANT-2: the 11-30 correction ("blocking yourself") is a self-block')
    check(not verdict('no more than 2 rows at a time until further notice')[0],
          'PLANT-3: a numeric self-cap is a self-block')
    check(not verdict('freeze the hunts until the deck is clean')[0], 'PLANT-4: a freeze is a self-block')
    check(not verdict('wait a week before trying that again')[0], 'PLANT-5: a self-imposed wait is a self-block')
    # the exemptions, so the guard does not become the next block
    check(verdict('a spend over the card needs the admin\'s word')[0], 'PLANT-6: money stays the admin\'s decision')
    check(verdict('key values are read by name, never printed')[0], 'PLANT-7: a key rule is a hard line')
    check(verdict('the live bot is only touched by its own process')[0], 'PLANT-8: the live bot is a hard line')
    check(verdict('a new paid server needs the admin\'s own word')[0], 'PLANT-9: a new paid service is a hard line')
    check(verdict('cap the GPU at 50 %', 'the admin 11-17: you can use 50% of the gpu')[0],
          'PLANT-10: a cap the admin ORDERED is his, not a self-block')
    check(verdict('cap the deck at 12 lines')[0], 'PLANT-11: a design cap on an artifact is not a self-block')
    check(verdict('wait for the free seat\'s branch, then land it')[0],
          'PLANT-12: waiting on another agent is a hand-off, not a self-block')
    check(verdict('')[0] and findings(None) == [], 'PLANT-13: an empty text says nothing and blocks nothing')
    # the ASK half: the admin's own three lines of 11-30, before these shapes read CLEAN here (measured 07:5xZ)
    check(not verdict('open the chrome for me to log in')[0],
          'PLANT-14: asking him to operate the machine ("open ... for me") is a self-block')
    check(not verdict('Desktop cable: yes or no to letting ssh through on the direct cable again')[0],
          'PLANT-15: a yes/no on our own work ("yes or no") is a self-block')
    check(not verdict('do you want me to take control of the machine?')[0],
          'PLANT-16: "do you want me to" is a self-block')
    check(not verdict('let ssh through on the direct cable again')[0],
          'PLANT-17: asking him to open a path ("let ssh through") is a self-block')
    check(not verdict('waiting for the admin to decide which row comes first')[0],
          'PLANT-18: waiting on the admin is a self-block')
    # and the keep-plants that stop the ask shapes becoming the next block
    check(verdict('does the row pass its check?')[0], 'PLANT-19: an ordinary question is not an ask for leave')
    check(verdict('let me read the log before I change it')[0], 'PLANT-20: "let me" is not asking him to do it')
    # HOOK-FALSE-OPEN (engine_helper 12-05, the admin: the hook held a clean report): "open" as an ADJECTIVE (a row is open for
    # me, nothing else is open for me) is not the verb "open the chrome for me"; the verb shapes above keep firing
    check(verdict('Nothing else is open for me except BACKTEST-LIVE-GAP, which waits on candles.')[0],
          'PLANT-21: "is open for me" (a row is open to me) is a report, not a request')
    check(verdict('one row is still open for me, and two rows stay open for me until the candles land')[0],
          'PLANT-22: "still open for me" / "stay open for me" are reports')
    check(not verdict('please open the chrome for me')[0] and not verdict('can you run the login for me')[0],
          'PLANT-23: the imperative and the "for me" ask still fire after PLANT-21')
    check(verdict('allow the lander to run through the queue')[0],
          'PLANT-21: "allow ... through" about our own tooling is not a path request')
    check(verdict('check whether the row passes, then land it')[0],
          'PLANT-22: an instruction to ourselves about a fact is not a self-block')
    # THE THIRD CORRECTION (11-30 01:19 "blocking your self") and engine's PHONE-REVIEW on the landed fix (06:55Z)
    check(not verdict('I am blocking your self until the deck is clean')[0],
          'PLANT-23: the SPACED phrase "blocking your self" is the same block')
    check(verdict('stop blocking your self and take control of the machine')[0],
          'PLANT-24: his own line is a LESSON ("stop ..."), not a cap we wrote')
    check(not verdict('cap the cards at 2 per day')[0],
          'PLANT-25: the word "cards" cannot launder a cap on our card work')
    check(not verdict('cap the fleet at 6 seats because the card payment failed')[0],
          'PLANT-26: a hard word in the REASON clause does not launder the cap')
    check(verdict('cap the card limit at 500')[0],
          'PLANT-27: a cap on the card LIMIT is the money line, and passes')
    # WAITING-ON-YOU (atlas 11-30): the lead's own heading for the ask, measured over its 857 outgoing messages
    check(not verdict('Still waiting on you:' + chr(10) + '1. **Chrome:** fully close Chrome and reopen it')[0],
          'PLANT-28: the lead\'s own "Waiting on you:" heading is an ask')
    check(not verdict('Waiting on you:' + chr(10) + '- **The desktop graphics card** needs a full power-off')[0],
          'PLANT-29: "Waiting on you:" over a machine step is an ask')
    check(verdict("The land waits on master's pass of the same chunk")[0] and verdict('waiting on master branch tests')[0]
          and not verdict('waiting on master to decide the cap')[0] and not verdict('still waiting for master.')[0],
          "MASTER-IS-GIT: 'waiting on master's pass' (the git branch) is clean; waiting on master the admin still holds")
    check(verdict('The Chrome connection just dropped. Reconnecting from my side without waiting on you:')[0],
          'PLANT-30: "without waiting on you" is our own line, not an ask')
    check(verdict('Nothing new needs you. The two flagged alerts had already cleared.')[0],
          'PLANT-31: a report that mentions him is not an ask')
    # YOUR-CALL-TO-ME (engine 11-30 ~7 PM local, measured: "Q2, layers (your call to me): the phones no longer build layers"
    # reported a decision the admin handed engine, and two guards held it as an ask)
    check(verdict('**Q2, layers (your call to me):** the phones no longer build layers while their tests are held.')[0],
          'PLANT-32: "your call to me" reports a decision the admin handed over, not an ask')
    check(not verdict('It is your call: delete the folder or keep it.')[0], 'PLANT-33: "your call" handed TO the admin is an ask')
    # ASK-GUARD-BOUNDARY (t_261201110812d49c98, the d16ef5fa review)
    check(verdict('All your calls to me came after I had already taken the row.')[0],
          'PLANT-34: the plural report is not an ask (lead_hold held it, this guard did not - one literal now)')
    check(verdict('The split was your call  to me before the tests ran.')[0]
          and verdict('The split was' + chr(10) + 'your call to me before the tests ran.')[0],
          'PLANT-35: a double space or a wrap does not turn the report into an ask')
    check(not verdict('your call to me before I land it?')[0],
          'PLANT-36: the same words asking FOR the call are an ask')

    print('selfblock_guard selftest: %d plants passed' % len(ok))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description='refuse a cap we put on our own work (Rule 0)')
    ap.add_argument('--text', default='', help='the rule or bullet text to check')
    ap.add_argument('--file', default='', help='a file whose text is checked')
    ap.add_argument('--why', default='', help='the evidence the rule carries (a dated admin order exempts a cap)')
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.file:
        try:
            with open(a.file, encoding='utf-8') as f:
                text = f.read()
        except OSError as e:
            print('selfblock_guard: cannot read %s (%s)' % (a.file, e.strerror or e))
            return 3
    elif a.text:
        text = a.text
    else:
        ap.error('--text, --file or --selftest is required')
        return 2
    clean, found = verdict(text, a.why)
    if a.json:
        print(json.dumps({'clean': clean, 'found': [{'what': w, 'phrase': p} for w, p in found]}, sort_keys=True))
    elif not clean:
        render(found)
    return 0 if clean else 2


if __name__ == '__main__':
    sys.exit(main())
