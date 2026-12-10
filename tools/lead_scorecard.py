#!/usr/bin/env python
"""lead_scorecard.py - the lead's daily numbers (engine 11-16, LEAD-S7: "self-optimization measured, not felt").

The admin, 11-16: "we need you to be able to optimize your self". A change to the lead's own rules is accepted only when
these numbers move the right way (the leader-rsi skill). One line a day, today against yesterday:

  corrections   admin corrections logged in ~/B4L/agents/engine/lead_log.jsonl (MAST-coded), by day and code
  overdue       hand-offs past their check time (tools/lead_clock.py: 15 min unclaimed, 60 min stalled)
  deaf          seats owing a DM over 10 min by the hub's read cursor
  idle          free seats with no row while free todo rows exist

    python -X utf8 tools/lead_scorecard.py            the line
    python -X utf8 tools/lead_scorecard.py --json
    python -X utf8 tools/lead_scorecard.py --log ~/B4L/agents/<lead>/lead_log.jsonl   another lead's log
    python -X utf8 tools/lead_scorecard.py --selftest planted log and board, no hub

Reads only.
"""
import collections
import json
import os
import sys
import threading
from datetime import datetime, timedelta, timezone
try:  # REPLACE-SAFE (engine 11-23): a reader's lock on Windows never kills the pass
    from state_io import replace as _safe_replace
except ImportError:  # copied alone (the box): the bare replace, as before
    _safe_replace = os.replace
try:  # KEY-PRINT GUARD (forge's brief, row t_2611291707097010d8): admin text redacted by shape before it is kept or printed
    from redact_keys import redact
except ImportError:  # imported as a package (`import tools.lead_scorecard`, CODEX-VERIFY 11-29): the sibling by its dotted name
    try:
        from .redact_keys import redact
    except ImportError:  # a lone copy of this file (no redact_keys.py beside it): it still runs, unguarded
        def redact(text):
            return str(text if text is not None else '')

LOG = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'lead_log.jsonl')
FREE_SEATS = ('atlas', 'rigel', 'deneb', 'altair', 'sirius', 'orion', 'lyra', 'vega', 'polaris', 'capella', 'antares',
              'nous1', 'gemini_paid', 'phone_s23', 'phone_honor')


def corrections(path=LOG):
    """{day: Counter(code)} from the lead log; a line that cannot be read is skipped"""
    out = collections.defaultdict(collections.Counter)
    try:
        lines = open(path, encoding='utf-8').read().splitlines()
    except OSError:
        return {}
    for ln in lines:
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        day = str(r.get('at', ''))[:10] if isinstance(r, dict) else ''
        if len(day) == 10:
            out[day][str(r.get('code') or '?')] += 1
    return dict(out)


# SCORECARD-TRANSCRIPTS (engine 11-21, SuperLeader part 5): the hand log above stopped on 11-17 (64 lines) and the card
# read "0 corrections" for four days while the admin corrected engine about 100 times. A meter that waits for a lead to
# remember it rots, so the corrections are now counted from engine's OWN session transcripts: every message the admin
# typed, a correction when it matches CORR, its class the first of CLASSES it matches (the classes of
# plans/SL_A_SELF_AUDIT_1121.md). Only files written since the start of yesterday are read, so the card stays fast.
TRANSCRIPTS = os.path.join(os.path.expanduser('~'), '.claude-engine', 'projects', 'C--Users-xxxxx-Desktop-bull4life-engine-v9')
import re as _re  # noqa: E402
_SKIP = _re.compile(r'^\s*(<system-reminder>|<task-notification>|\[SYSTEM NOTIFICATION|<command-|Caveat:|<local-command|'
                    r'You are engine|This session is being continued|\[Request interrupted|<bash-|Stop hook feedback|'
                    r'Goal check-in|Base directory for this skill|SUPERLEADER-WAKE|'
                    # SCORECARD-CRON-TAGS (engine 12-07 09:4xZ, measured): engine's own session crons open with their tag, and an
                    # eased wake opened 'EASED (site 100586, ...) SUPERLEADER-WAKE ...': 5 of 5 'corrections' on 12-07 were that
                    # cron (CORRECTIONS_TODAY.md 09:38Z), so superleader's corrections part read FIX (5 > 3) on no admin word.
                    r'EASED \(site |JOINT-PLAN-45 \(the admin|REPLAN-3H \(burn mode|'
                    # SCORECARD-WAKE-SKIP (engine 11-23 02:5xZ, measured): 134 of the 461 'corrections' counted since
                    # 11-16 were engine's own scheduled prompt 'ENGINE LEAD WAKE: FIX-FIRST ...' (69 of 11-17's 129,
                    # all classed idle: 'never idle'). A hook's or a cron's words are not the admin's.
                    # SCORECARD-COMPACT (engine 11-24 02:3xZ): a compaction summary may open with this marker, not with
                    # 'This session is being continued' (11-24 00:49Z did, and counted as the admin's 7:49 PM correction)
                    r'ENGINE LEAD WAKE|Stop hook blocking error|LEAD-HOLD|New DM for engine|'
                    # SCORECARD-AGENT-MSG (engine 12-03, row t_261203231020b7e433): a sub-agent's report arrives in a user turn
                    # as <agent-message from="..."> - the digest listed a study builder's interim ("1. ADA26mSWPW: OFF")
                    # as the admin's 4:38 PM correction and LEAD-HOLD offered it at every stop. An agent's words are not
                    # the admin's; the harness's own wrapper for a real mid-turn message ('The user sent a new message')
                    # is not skipped.
                    r'<artifact-content-authored-by-others|<agent-message|'
                    # SCORECARD-EVENTS (engine 12-07, row t_261206125515f11666, measured): in Code Mode every script result
                    # and tool notice reaches the transcript as a queue 'enqueue' line that opens '<event kind="repl-eval"'
                    # (or the nonce header '<system>authentic event nonces'); 3,263 of the 3,267 'admin messages' of the 24 h
                    # to 12-07 05:14Z were those lines, so superleader's quiet guard read 2,749 and never marked a pass
                    # quiet, and a log line holding 'fail' or 'stuck' could count as a correction. The harness's words are
                    # not the admin's.
                    r'<event\s|<system>authentic event)', _re.S)   # engine's own wake
CORR = _re.compile(r'why|wrong|again|broke|break|crazy|useless|lie|lying|fake|\?\?|didnt|did not|never|fail|stuck|idle|'
                   r'waste|bur+n|kill|not work|not true|old info|dead|mess|junk|stop|ignore|forgot|same issue|learn|'
                   r'bottle|wait', _re.I)
# CORRECTIONS-TRUE (engine_helper2 11-29, row t_261129003214e4cd9e). Measured on the admin's 225 counted messages of 11-22..11-28,
# each labeled by hand (the table is on the row): the old first-word-wins classes named the right fault for 81 of 217 (37 %),
# and 82 of the 217 (38 %) were no correction at all - a request, an answer to engine's question, a status ('the wifi is slow',
# 'i added the RAM stick') or praise with a tip. 'wait' read as idle for 'agents in waiting mode' and 'dont wait for me', 'blind'
# and 'assum' as claim for 'i assume', 'remember' as forgot for 'remember you never idle'. So a message is read in this order:
#   1. REQUEST: no word addressed to engine (you / superleader / master / fail / fix it) -> not a correction;
#   2. the fault words an instruction or praise only NAMES ('never idle', 'dont block yourself', 'dont forget') are blanked;
#   3. the first of CLASSES whose words say engine did it ('you broke', 'you forgot', 'you sit idle', 'blocking yourself');
#   4. a rebuke with no class of ours (ugly, 3/10, lazy, 'again you ...') is 'other'; anything else is a REQUEST.
REQUEST = 'request'          # not a correction; corrections_from_transcripts counts it nowhere (and it is never a class below)
ADDRESSED = _re.compile(r"\byou(r|rs|rself|self)?\b|\bsuper ?leader\b|\bmaster\b|\bfail|\bfix (it|them|this)\b", _re.I)
NAMED_ONLY = _re.compile(r"\b(never|no|not|without|dont|don't|didnt|didn't|do not|nothing|no one|will not)\s+(\w+\s+){0,2}"
                         r"(idle|block(s|ing|ed)?|caps?|forg[eo]t(ting)?|wait|waste)\b|"
                         r"\b(need\s+to\s+|need\s+)?(waste\s+less|less\s+waste)\b|"
                         r"\bnothing\W+(\w+\W+){0,2}block\w*\W+you\b|\bidle\s+(mode|agents?)\b|\bno idle\b|\bwaiting mode\b|"
                         r"\b(can|may|(reason|reson|resaon|reasn) to|need to)\s+go idle\b|"
                         r"\b(dont|do not|never|not)\s+(be|being)\s+(\w+\s+)?lazy\b|"
                         # CLASSIFIER-IDLE (engine 11-28): the admin asks to be TOLD when the fleet is free ('let me know when
                         # you and the rest of the agent are idle so i could finish the setup') - a request, not a rebuke. The
                         # clause joins its words only by spaces and apostrophes (any other mark ends it), may start with
                         # 'you' or 'i', and ends at a second you/your/i or at why, but, because, cause, though, although,
                         # while, instead, stop, still, keep; it is lazy so it ends at the FIRST 'idle' (up to 10 words, so
                         # 'you and all the rest of the agent are idle' still fits). Round 2 (verifier FAIL on c38ef89b): the
                         # admin's run-on rebukes with no comma ('tell me if i am wrong but you are idle again', 'let me know
                         # when you are done you sit idle too much') stay idle - a rebuke after the request's clause is one
                         r"\b(let me know|tell me|ping me|notify me|inform me|update me|dm me|message me)\W+(\w+\W+){0,2}"
                         r"(when|once|if|after)[\s'’]+((you|i)[\s'’]+)?((?!(why|but|because|cause|though|although|while|"
                         r"instead|stop|still|keep|you|your|i)\b)\w+[\s'’]+){0,10}?idle\b", _re.I)
# OWN-FORGOT (engine 11-29, row t_26112901435227e0ca, measured): the admin's OWN forgetting is not engine's. 'orgnize your self
# and your agents and if i forgot somthing so you could always push healty' (11-28 1:20 PM local) was a forgot correction - the
# class skipped 'we forgot' but not 'i forgot' - so 'correction:forgot' reached 2 in 24 h on one true correction and minted a
# PROBLEM row. 'i' with up to two words before forgot is blanked; a 'you' (or 'engine') between them keeps it engine's.
# CORR-FORGOT-2 (CODEX-VERIFY FAIL on aaa578c4): the fleet's forgetting is the lead's too - 'I think agents forgot the task'
# names the agents, so an agent word between the 'i' and 'forgot' keeps the correction, like 'you' does
# OWN-FORGOT-WINDOW (CODEX-VERIFY FAIL on ea0f3299f5c, FREE-FIX row t_26112916592626e315): the intervening words between the
# admin's 'i' and his 'forgot' are his OWN forgetting words, so the window takes an ADVERB of forgetting ('probably', 'REALLY'
# shouting, "f'ing", math-italic '𝘱𝘳𝘰𝘣𝘢𝘣𝘭𝘺') - never a NAME ('Alice', 'Agent42') or another person's word ('he', 'agree').
_FORGOT_WIN = (r"(probbly|probably|probabl|probaly|probly|allready|allways|always|already|choos|choose|chose|only|keep|just|"
               r"also|allways|busy|too|in|are|were|been|enjoy|so|real|realy|really|love|again|to|gonna|going|will|wanna|want"
               r"|forget|forgetting|forget|f'?[a-z]+|naiv(?:ly)?|na\u00efv(?:ly)?|na\u00efvely)"
               r"|(?-i:[\U0001D400-\U0001D7FF])[\w'’]*|(?-i:[A-Z]+)")
ADMIN_FORGOT = _re.compile(r"\bi\b[\s,;:\-–—]*((?!(you|u|ur|your|engine|agents?|seats?|helpers?|they|them|the\s+fleet|fleet|team)\b)"
                           r"(?:" + _FORGOT_WIN + r")[\s,;:\-–—]*){0,2}forg[eo]t(ting)?\b", _re.I)
# COND-FORGOT (forge 11-29, FREE-FIX row t_261129165926fac3e2 for PROBLEM correction:forgot t_26112916515455bd53, measured on
# the row's three events): a STANDING INSTRUCTION is not engine's forgetting. 11-29 16:12 and 16:14Z are the same message sent
# twice whose only forgot-word sits in 'if you forgot i will remind you we should enter full burn mode on the free fleet' - the
# admin promises to remind, then states the policy. Both copies read 'forgot', the class reached CORR_MIN inside 24 h on ONE true
# correction (11-28 17:57Z: 'thats somthing you forgot to so in our live in the tab') and fail_signal minted a PROBLEM row.
# The discriminator is the TAIL, never the 'if': a standing instruction promises a reminder ('i will remind you', 'you tell me'),
# while a rebuke that opens with 'if' still demands an answer ('if you forgot the live tab we discussed, why is it not there' stays
# forgot) and a named fault keeps its own class ('... you broke it twice' is broke).
# CODEX-VERIFY FAIL on 4e7440fb (:119, 17:16Z): the first version consumed the gap to the reminder, so the blanked span ran across a
# sentence and took a NAMED fault with it - 'If you forgot, you broke it. I will remind you' lost 'you broke it' and became no
# correction at all.
# Round 2 (CODEX-VERIFY FAIL on 10384417 at 17:32Z, four findings, all one cause): blanking the CLAUSE is the wrong shape. It erased a
# fault between the words (#1 above), and it made the guard's own triggers carry the risk: a QUESTION ('why do I have to remind you
# again?') and a bare 'remind you' ('if you forgot to remind your team') both counted as the promise, while a comma after 'if' ('If,
# for any reason, you forgot') and a LINE BREAK ('if you forgot,\ni will remind you') broke the shape the admin really types. So the
# Round 3 (CODEX-VERIFY FAIL on d5ebadfa, three findings at :136, and they are why the promise test is CODE, not regex): an
# alternation inside a lookahead without its own prefix could never match past the intervening words ('if i forget something in
# this plan you tell me' stayed forgot - the 'you tell me' branch needed to sit right after the word); a question holding a
# first-person future ('If you forgot the live tab, I will remind you?') counted as a promise; and a promise to remind SOMEONE ELSE
# ('I will remind your team') blanked a real forgot. So the clause is matched here and the PROMISE is judged in _blank_forgot, where
# all three are one line each.
COND_FORGOT = _re.compile(r"\b(?:if|when)\b[^.!?]*?(?P<f>\bforg[eo]t(?:ting)?\b)(?P<rest>[^.!?]*)", _re.I)
# the promise, as the admin writes it: a first-person future that reminds or tells YOU or ME, or 'you tell me'. Reminding anyone
# else is not a promise to keep engine right, and 'remind your' is not 'remind you'.
COND_PROMISE = _re.compile(r"(?:\bi'll\b|\bi\s+will\b|\bi\s+would\b)\s+(?:remind|tell)\s+(?:you|me)\b|"
                           r"\byou\s+tell\s+me\b", _re.I)


def _blank_forgot(m):
    """COND-FORGOT: blank the forgot word of a standing instruction and NOTHING else - the words around it are the admin's, and one
    of them may name a real fault ('if you forgot, you broke it')"""
    rest = m.group('rest')                     # the clause's tail, up to its own sentence end
    pm = COND_PROMISE.search(rest)
    if not pm:
        return m.group(0)                      # no promise: this 'if' names a fault and keeps its class
    # A QUESTION is not a promise - but only when the promise IS the question. The row's own message ends its sentence with a '?'
    # ('... spin as many agents as we can?') and is still a standing instruction; 'I will remind you?' with nothing after it asks.
    if not rest[pm.end():].strip(' \t,;:-') and m.string[m.end():m.end() + 1] == '?':
        return m.group(0)
    return m.string[m.start():m.start('f')] + '  ' + rest
_ADV = r"(probbly|probably|always|keep|just|also|allready|already|choose|chose|only|busy|too|in|are|were|been|enjoy|so|really|love|again|to|gonna|going|will|wanna|want)"
_BOTTLE = (r"(\bme\b|\bmaster\b)\W+(\w+\W+){0,4}bottle ?neck|bottle ?neck\W+(\w+\W+){0,4}(\bme\b|\bmaster\b)|bottle ?neck position|"
           r"stop asking me|dont wait for me|why (are )?you wait|put(ting)? master")
CLASSES = (('claim', r"\bliar\b|\blies?\b|\blying\b|\blieing\b|not true|dreaming|calling\W+(\w+\W+){0,3}live|mixed it|"
                     r"(meter|number|reading|info)\W+(\w+\W+){0,2}(is|are)\W+(worng|wrong)"),
           ('idle', r"\byou\b\W+(\w+\W+){0,3}idle\b|\bidle\b\W+(\w+\W+){0,1}\byou\b|\bwhy (are )?you idle|sit(ting)? idle|"
                    r"(go|going|goes|choose|chose) idle|(idle|wait(ing)?|sleep|stop(ping)?) is a sin|\byou stopped\b|"
                    r"\byou (just )?stop(ped)? (pushing|working)|stop hook|\bwhy you (wait|stop)|\byou (are )?refus\w+|"
                    r"sit there|wai?t+ing\W+wai?t+ing|idle\W+idle|\byou sin\b|\b(phones?|seats?|agents?|fleet|runners?)\b\W+(\w+\W+){0,3}idle\b|\blazy\b|" + _BOTTLE),
           ('selfblock', r"block(s|ing|ed)?\W+(you ?self|yourself|your ?self|you\b)|blcok\w*\W+(you ?self|yourself|your ?self)|\bcaps?\b|"
                         r"week to be able|wait a week|(let|allow)\W+(\w+\W+){0,3}block"),
           ('broke', r"\byou\b\W+(" + _ADV + r"\W+){0,3}(brok(e|en)|break(ing)?|kill(ed|ing)|destroy\w*)\b|"
                     r"(keep|always|stop|enjoy|busy in|instead of|insted of)\W+(\w+\W+){0,2}(breaking|break|failing|fail)\b|everything you touch|"                     r"\b(instead|insted) of fix(ing)?|leave it broken|left (it|them) broken|\bbreaking (stuff|things|work)|"
                     r"\b(fix|fixing) what (they|agents?|you) (broke|break)"),
           ('overload', r"\byou\b\W+(\w+\W+){0,4}(freez\w*|overload\w*|crash\w*|cook\w*)|(freez\w*|overload\w*)\W+(\w+\W+){0,3}(machine|laptop|cpu|ram)|\bstorm\b"),
           ('forgot', r"(?<!dont )(?<!don't )(?<!not )(?<!we )\bforg[eo]t(ting)?\b(?! about it)|what happened to the|"
                      r"\byou\b\W+(\w+\W+){0,3}lost (the|our|your) (plan|agent)|never (used|use) (them|it)"),
           ('waste', r"\bwast(e|ed|ing)\b|\bjunk\b|burr?n(ed|ing)?\W+(\w+\W+){0,3}(agents?|opus|calls|tokens)|"
                     r"burr?ning\W+(\w+\W+){0,3}no reason|for (0|zero|nothing)"),
           ('handoff', r"hand ?off|(with ?out|without) (the )?(info|context)|my words without context|lack (of )?info|no context"),
           ('model', r"\b(old|worst|weak)\b\W+(\w+\W+){0,2}models?|providers? like it is the only|use the entire keys|what models? you"),
           # LOGIN (row t_2611301402211a731d, PROBLEM correction:other 3 in 24 h; measured on engine's transcripts 11-23..11-30: 8 of
           # the 41 'other' corrections of the week were one fault no class named - the lead using the wrong Chrome profile or
           # account, or asking the admin to log in or open something for it ('you keep using the worng crhome', 'why you tell me
           # insted of opening it to me', 'i am loged into chrome ... you just didnt opened the xxxxxxxxx chrome'). LAST in the
           # tuple on purpose: it can only take a message that is 'other' today, so no class above changes.
           ('login', r"\b(worng|wrong)\W+(chrome|crhome|account|page|browser)|"
                     r"\bwhy (you|u)\W+(\w+\W+){0,8}(open(ing)?\W+(it|me|them|for|to)\b|log ?in\b|login\b|loged\b|tell me insted of)|"
                     r"\byou\W+(\w+\W+){0,3}(didnt|dont|never|cant|keep|not)\W+(\w+\W+){0,3}(open(ed|s|ing)?|log ?in|chrome|crhome)\b"),
           # DESKTOP (row t_261130180349f123b2, PROBLEM correction:other 4 in 24 h; measured on engine's transcripts 11-23..11-30, 249 admin
           # messages: 4 of the week's 36 'other' were one fault no class named - the lead not using the DESKTOP it can reach: 'why you
           # offload the youtube broadcast to the honor? you have desktop with gpu' (11-26), 'why you dont trust my word? Desktop cable: yes or
           # no to letting ssh through ... i dont understand what you want from me' and 'why you cant reach the desktop throw the cable?' and
           # 'why you using the server for it? why not do everything from the desktop?' (11-30). Last in the tuple, like login: it can only
           # take a message that is 'other' today. A 'why you ...' rebuke that names the desktop or its cable within 12 words.
           ('desktop', r"\bwhy (you|u)\W+(\w+\W+){0,12}(desktop|cable)\b"))
# a rebuke that none of the classes above names (the admin's 'ugly', 'x/10' below 7, 'lazy', 'again you ...' complaints)
REBUKE = _re.compile(r"\bfail(s|ed|ing|ure)?\b|\bugly\b|\bsin\b|ashamed|\blazy\b|(-\d+|\b[0-6])\s*/\s*10\b|junk|useless|horrible|trash|"
                     r"shity|bullshit|\bworst\b|\bagain\W+you\b|\bagain\b\W+(\w+\W+){0,1}(fail|brok|ignor|wast|choos)|\bwhy you\b|"
                     r"everything you touch|\bkeep (failing|breaking)|you\W+(\w+\W+){0,3}(ignor|didnt|did not|never)", _re.I)
CLASS_RX = [(k, _re.compile(rx, _re.I)) for k, rx in CLASSES]
# SCORECARD-PRAISE (engine 11-23 02:5xZ, measured): "Amazing!!! ... you resumed agents alone ... you didnt wait for me!!"
# was counted as an idle correction ('didnt', 'wait'). Two or more praise words make a message praise, not a correction.
PRAISE = _re.compile(r'amazing|well done|great job|proud of you|perfect|excellent|you are improving|bravo', _re.I)


# QUOTE-NOT-CORRECTION (engine 11-26 16:4xZ, measured): the admin's 11:37 AM local answer opened with engine's own question
# pasted back in quotes ("... Windows kills any GPU task ...") and then said "yes you can restart ... one more 16gb ram
# stick": 'kill' (engine's words) made it a correction and 'ram' made it 'overload'. A quote of engine's text is not the
# admin's: a leading quoted block (40+ characters) and '> ' lines are dropped before the message is read.
QUOTE_LEAD = _re.compile(r'^\s*["“](.{40,}?)["”]\s*', _re.S)


def own_words(text):
    """the admin's own words: a leading quote of engine's text and '> ' quoted lines removed"""
    t = text or ''
    m = QUOTE_LEAD.match(t)
    if m:
        t = t[m.end():]
    return '\n'.join(ln for ln in t.splitlines() if not ln.lstrip().startswith('>')).strip()


# IDLE-ATTR (engine 12-01): 'idle' as the NAME of seats to use ('using the idle helpers', 'give the idle seats ...') is an
# order about those seats, never a rebuke of idling: the admin's 11-30 11:55 PM message on Opus sub-agents read 'idle' by
# 'agents ... the idle' and hid its own fault (you breaking your own rules). 'the agents are idle again' keeps its meaning.
# REVIEW-1201 (orion): a bare 'the' lead-in also dropped a rebuke whose SUBJECT is the idle seats ('the idle helpers did
# nothing, you failed' lost its class); only a verb that hands work to them marks the order
IDLE_ATTR = _re.compile(r"\b(?:us(?:e|ing)|give|giving|spin|route\s+to|assign\s+to|hand\s+to)\s+(?:the\s+)?idle\s+"
                        r"(?:helpers?|seats?|agents?|providers?|keys?|cards?|gpus?)\b", _re.I)


def classify(text):
    """the fault the admin names (a class of CLASSES), 'other' (a rebuke with no class of ours), or REQUEST (no correction)"""
    if not isinstance(text, str):                       # AUDIT-FIX 8 (t_261204124543ce925d): no text is no correction
        return REQUEST
    if not ADDRESSED.search(text):
        return REQUEST
    t = COND_FORGOT.sub(_blank_forgot, ADMIN_FORGOT.sub(' ', NAMED_ONLY.sub(' ', IDLE_ATTR.sub(' ', text))))
    hit = next((k for k, rx in CLASS_RX if rx.search(t)), None)
    if hit:
        return hit
    return 'other' if REBUKE.search(t) else REQUEST


DUP_WINDOW_S = 600              # ONE-MESSAGE-ONCE: two copies of one message are at most this far apart


def _epoch(ts):
    """an ISO timestamp ('2026-11-23T04:37:12.345Z') -> unix seconds; 0.0 when unreadable"""
    try:
        return datetime.strptime(str(ts)[:19], '%Y-%m-%dT%H:%M:%S').replace(tzinfo=timezone.utc).timestamp()
    except ValueError:
        return 0.0


# TRANSCRIPT-CACHE (engine 12-09 19:5xZ, measured): seven tools (superleader.py, called every 10 min by system_map_feed and
# every 30 min by its own job, fail_signal, judge, harness, rsi_score and this scorecard) each re-read ALL of engine's
# transcripts - 3.5 GB in 109 files over 8 days - at up to 126 MB/s; the disk sat 944 % busy and the first stage-2 runner
# send stalled 28 min opening its kit files. A transcript only grows, so the candidate texts of each file (the admin's text
# parts and mid-turn enqueues, BEFORE any classing) are kept with the byte offset read so far: a run reads only the new
# whole lines, and the classing below runs fresh on every call, so a changed rule still applies to every old message.
TEXT_CACHE = os.environ.get('B4L_SCORECARD_CACHE') or os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'state',
                                                                     'scorecard_texts.json')


def _line_texts(ln):
    """[(timestamp, text)] of one transcript line: the admin's text parts of a user line, or a mid-turn enqueue (pure)"""
    try:
        d = json.loads(ln)
    except ValueError:
        return []
    if not isinstance(d, dict):
        return []
    # MIDTURN-CORRECTIONS (engine 11-22 21:2xZ, measured): a message the admin sends while engine works is stored as
    # {"type": "queue-operation", "operation": "enqueue", "content": <text>} - never as a user line - so the digest read ONE
    # correction on a day of about a dozen ('fix it instead of explaining', 'improve, never drop', 'what happened to the
    # 1000 tasks'). Those lines are read too.
    if d.get('type') == 'queue-operation' and d.get('operation') == 'enqueue':
        texts = [str(d.get('content') or '')]
    elif d.get('type') != 'user' or d.get('isMeta') or d.get('isSidechain') or d.get('isCompactSummary'):
        return []                                    # SCORECARD-COMPACT: a compaction summary is not the admin's
    else:
        c = (d.get('message') or {}).get('content')
        texts = [c] if isinstance(c, str) else [x.get('text', '') for x in (c or []) if isinstance(x, dict)
                                                 and x.get('type') == 'text']
    ts = str(d.get('timestamp') or '')
    return [[ts, t] for t in texts if t and len(t.strip()) >= 3]


def _file_texts(p, store):
    """[(timestamp, text)] of transcript p. With `store` (the cache's files dict) only the whole lines past the cached byte
    offset are read; a file shorter than its offset was rewritten and is read again from the start."""
    try:
        size = os.path.getsize(p)
    except OSError:
        return []
    key = os.path.normcase(os.path.abspath(p))
    ent = (store or {}).get(key)
    if not isinstance(ent, dict) or not isinstance(ent.get('offset'), int) or ent['offset'] > size:
        ent = {'offset': 0, 'items': []}
    off, items = ent['offset'], list(ent.get('items') or [])
    if off < size:
        try:
            with open(p, 'rb') as f:
                f.seek(off)
                for raw in f:
                    if not raw.endswith(b'\n'):
                        break                        # a line still being written is read whole next time
                    off += len(raw)
                    if b'"user"' not in raw and b'"enqueue"' not in raw:   # the cheap pre-filter, with or without spaces
                        continue
                    items.extend(_line_texts(raw.decode('utf-8', 'replace')))
        except OSError:
            pass
    if store is not None:
        store[key] = {'offset': off, 'items': items}
    return items


def _cache_load(path):
    try:
        with open(path, encoding='utf-8') as f:
            d = json.load(f)
        if isinstance(d, dict) and d.get('v') == 1 and isinstance(d.get('files'), dict):
            return d
    except (OSError, ValueError):
        pass
    return {'v': 1, 'files': {}}


def _cache_save(path, d, names):
    """write the cache whole (temp + replace; two writers lose at most one run's reading), keeping only files that exist"""
    keep = {os.path.normcase(os.path.abspath(n)) for n in names}
    d['files'] = {k: v for k, v in d['files'].items()
                  if os.path.normcase(os.path.abspath(k)) in keep}   # bare names normalise too (funnel_live)
    try:
        os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
        tmp = '%s.%d.tmp' % (path, os.getpid())
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(d, f)
        _safe_replace(tmp, path)
    except OSError:
        pass


def corrections_from_transcripts(folder=TRANSCRIPTS, since_day=None, keep=None, cache=None):
    """{day: Counter(class)} of the admin's corrections in engine's own transcripts; files older than since_day skipped.
    A line repeated across a resumed or forked session counts once (its text and minute). With `keep` (a list), each
    counted correction is also appended to it as (timestamp, class, text) - the digest's source (CORRECTIONS-DIGEST).
    `cache`: the TRANSCRIPT-CACHE file; by default TEXT_CACHE for engine's own folder and none for any other folder."""
    out = collections.defaultdict(collections.Counter)
    seen_at = {}                                  # ONE-MESSAGE-ONCE: text -> the times it was counted
    if isinstance(folder, (list, tuple)):         # an explicit file/folder list (harness passes [] for none)
        names = []
        for f in folder:
            if os.path.isdir(f):
                names += [os.path.join(f, n) for n in os.listdir(f) if n.endswith('.jsonl')]
            elif str(f).endswith('.jsonl'):
                names.append(str(f))
    else:                                         # a missing/unreadable folder RAISES: judge._corrections reads
        names = [os.path.join(folder, n) for n in os.listdir(folder) if n.endswith('.jsonl')]   # pending, never 0
    cut = None
    if since_day:
        cut = datetime.strptime(since_day, '%Y-%m-%d').replace(tzinfo=timezone.utc).timestamp()
    if cache is None and isinstance(folder, str) and os.path.normcase(os.path.abspath(folder)) == os.path.normcase(os.path.abspath(TRANSCRIPTS)):
        cache = TEXT_CACHE
    doc = _cache_load(cache) if cache else None
    for p in names:
        try:
            if cut is not None and os.path.getmtime(p) < cut:
                continue
        except OSError:
            continue
        for ts, t in _file_texts(p, doc['files'] if doc else None):
            ts = str(ts or '')
            t = (t or '').strip()
            if len(t) < 3 or _SKIP.match(t):
                continue
            t = own_words(t)                     # QUOTE-NOT-CORRECTION: engine's quoted words are not the admin's
            if len(t) < 3 or not CORR.search(t) or len(PRAISE.findall(t)) >= 2:
                continue
            # ONE-MESSAGE-ONCE (engine 11-23 06:5xZ, measured): a message typed mid-turn is stored twice - its 'enqueue'
            # line when typed and its user line when delivered - a minute or more apart, so the minute key counted
            # 11:36 PM and 11:37 PM as two idle corrections (the daily limit is one). The same text within DUP_WINDOW_S
            # of an earlier copy is the same message.
            if len(ts) < 10 or (since_day and ts[:10] < since_day):
                continue
            at = _epoch(ts)
            if any(abs(at - x) <= DUP_WINDOW_S for x in seen_at.get(t, ())):
                continue
            seen_at.setdefault(t, []).append(at)
            cls = classify(t)
            if cls == REQUEST:                  # CORRECTIONS-TRUE: a request or an answer is no correction
                continue
            out[ts[:10]][cls] += 1
            if keep is not None:
                keep.append((ts, cls, redact(t)))
    if doc is not None:
        _cache_save(cache, doc, names)
    return dict(out)


DIGEST = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'plans', 'CORRECTIONS_TODAY.md')

# OTHER-INDEX (PROBLEM t_261129014350986464, 7 corrections in 24 h all classed 'other'): a rebuke that fits none of the nine
# classes was counted and then lost - no grouping, no recurring phrase, nothing a lead could act on. The words are the only
# material the next class (or the next PLAYBOOK bullet) can be written from, so they are indexed here. This changes no
# classification: 'other' stays the honest catch-all and no correction moves to make a meter look better.
OTHER_SKIP = {'the', 'a', 'an', 'and', 'or', 'but', 'if', 'then', 'than', 'that', 'this', 'these', 'those', 'is', 'are',
              'was', 'were', 'be', 'been', 'being', 'to', 'of', 'in', 'on', 'at', 'for', 'with', 'by', 'from', 'as', 'it',
              'its', 'you', 'your', 'yours', 'i', 'me', 'my', 'we', 'our', 'he', 'she', 'they', 'them', 'their', 'not',
              'no', 'do', 'does', 'did', 'dont', "don't", 'so', 'just', 'all', 'any', 'can', 'will', 'would', 'should',
              'have', 'has', 'had', 'what', 'why', 'how', 'when', 'who', 'there', 'here', 'again', 'still', 'now', 'ever'}


def other_index(items, top=6):
    """[(phrase, count, one example)] for the corrections no class names: recurring 2- and 3-word phrases of the admin's
    own words, most frequent first, a phrase named only when it comes at least twice (one mention is not a pattern)"""
    phrases = {}
    for _ts, cls, text in items or []:
        if cls != 'other':
            continue
        text = redact(text)                 # KEY-PRINT GUARD: the phrase keys and the example both come from this text
        words = _re.findall(r"[a-z0-9']+", text.lower())
        here = {}
        for n in (2, 3):
            for i in range(len(words) - n + 1):
                gram = words[i:i + n]
                if all(w in OTHER_SKIP for w in gram):
                    continue
                key = ' '.join(gram)
                here[key] = ' '.join(str(text).split())
        for key, ex in here.items():        # one mention counts once, however often its words repeat inside it
            got = phrases.setdefault(key, [0, ex])
            got[0] += 1
    out = [(k, v[0], v[1]) for k, v in phrases.items() if v[0] >= 2]
    out.sort(key=lambda x: (-x[1], -len(x[0].split()), x[0]))   # the longer phrase first when counts tie
    return out[:top]


def _utc(now):
    """AUDIT-FIX 7: `now` in UTC - an aware time in another zone is converted, a naive one is read as UTC (what main passes)"""
    return now.astimezone(timezone.utc) if now.tzinfo else now


def write_digest(kept, day, path, now):
    """CORRECTIONS-DIGEST (engine 11-21, SuperLeader part 4, the dream pass's first step): today's corrections in the
    admin's own words, newest first, with their class and the admin's local time (UTC-5), in ONE file overwritten each
    run, so engine reads them first after a reset and does not repeat the day's mistakes. No model call: the scorecard's
    own extraction. -> the number of lines written"""
    # DIGEST-LOCAL-DAY (engine 11-23 7:5x PM local): `day` is the ADMIN's day (UTC-5). The digest filtered on the UTC date,
    # so from 7 PM local it read "none yet today" and dropped the admin's whole evening - the 6:5x PM correction ("dont you
    # think you sin that you stop?") among them - while engine and the hold's generator read it first.
    def local_day(ts):
        try:
            t = datetime.strptime(str(ts)[:16].replace(' ', 'T'), '%Y-%m-%dT%H:%M').replace(tzinfo=timezone.utc)
            return t.astimezone().strftime('%Y-%m-%d')      # the machine's local day (DST-aware, never a fixed -5h)
        except ValueError:
            return str(ts)[:10]
    rows = sorted((k for k in kept if local_day(k[0]) == day), key=lambda k: str(k[0]), reverse=True)
    L = ['# The admin\'s corrections today (%s), newest first' % day, '',
         'Written %s by tools/lead_scorecard.py (job lead_scorecard, hourly). The class is the scorecard\'s fixed rule; '
         'read the words, not the class.' % _utc(now).strftime('%Y-%m-%dT%H:%MZ'), '']
    for ts, cls, text in rows:
        try:
            t = datetime.strptime(str(ts)[:16].replace(' ', 'T'), '%Y-%m-%dT%H:%M').replace(tzinfo=timezone.utc).astimezone()
            when = t.strftime('%I:%M %p').lstrip('0')
        except ValueError:
            when = str(ts)[11:16] + 'Z'
        words = redact(' '.join(str(text).split()))
        L.append('- %s [%s] %s' % (when, cls, words[:400] + (' ...' if len(words) > 400 else '')))
    if not rows:
        L.append('- none yet today')
    others = other_index(rows)
    if others:                                          # OTHER-INDEX: the words no class names, so the next one is written from them
        L += ['', '## "other": the phrases that fit no class (the next class is written from these)', '']
        for phrase, n, ex in others:
            L.append('- %dx "%s" - e.g. %s' % (n, phrase, ex[:160]))
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline=chr(10)) as f:
        f.write(chr(10).join(L) + chr(10))
    _safe_replace(tmp, path)
    return len(rows)


def merged(*parts):
    """the per-day counters of several sources added together"""
    out = collections.defaultdict(collections.Counter)
    for part in parts:
        for day, c in (part or {}).items():
            out[day].update(c)
    return dict(out)


# PAUSED-NOT-IDLE (engine 11-21): the card read "idle free seats 14 while 2120 free rows wait" with 12 of those seats
# PAUSED on the admin's standing rule (free seats paused; work goes to the phones). A paused seat is not idle: it is off
# by a decision. agent_modes.json keys the seats by id, the card by star name, so both are read.
MODES = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter', 'agent_modes.json')
STAR_OF = {'router1': 'rigel', 'router2': 'deneb', 'router3': 'altair', 'router4': 'sirius', 'orion': 'orion',
           'lyra': 'lyra', 'vega': 'vega', 'opencode1': 'polaris', 'opencode2': 'capella', 'opencode3': 'antares'}


def paused_seats(path=MODES):
    """the seats (id and star name) whose mode is 'paused'; an unreadable file pauses nobody"""
    try:
        m = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return set()
    out = set()
    for k, v in (m.items() if isinstance(m, dict) else []):
        if isinstance(v, dict) and v.get('mode') == 'paused':
            out.update((k, STAR_OF.get(k, k)))
    return out


def idle_free(tasks, free=FREE_SEATS, paused=()):
    """(idle seats, free todo rows): a free seat holding no claimed/running row while free todo rows wait; a seat paused
    by a decision is not idle"""
    held = {(t.get('claim') or {}).get('by') or t.get('assignee') for t in tasks or []
            if t.get('status') in ('claimed', 'running')}
    todo = [t for t in tasks or [] if t.get('status') == 'todo' and t.get('lane') == 'free']
    idle = sorted(s for s in free if s not in held and s not in paused) if todo else []
    return idle, len(todo)


def card(corr, overdue, deaf, idle, todo_n, today):
    y = (datetime.strptime(today, '%Y-%m-%d') - timedelta(days=1)).strftime('%Y-%m-%d')
    ct, cy = corr.get(today, collections.Counter()), corr.get(y, collections.Counter())
    codes = ', '.join('%s %d' % (k, v) for k, v in ct.most_common(3)) or 'none'
    return {'day': today, 'corrections': sum(ct.values()), 'corrections_yesterday': sum(cy.values()), 'top_codes': codes,
            'overdue': overdue, 'deaf': deaf, 'idle_free': len(idle), 'free_todo': todo_n, 'idle_names': idle[:8]}


def line(c):
    trend = 'better' if c['corrections'] < c['corrections_yesterday'] else (
        'same' if c['corrections'] == c['corrections_yesterday'] else 'worse')
    return ('LEAD SCORE %s: admin corrections %d (yesterday %d, %s; %s) | overdue hand-offs %d | deaf seats %d | '
            'idle free seats %d while %d free rows wait' % (c['day'], c['corrections'], c['corrections_yesterday'], trend,
                                                           c['top_codes'], c['overdue'], c['deaf'], c['idle_free'],
                                                           c['free_todo']))


# SCORECARD-HUB-BUDGET (engine 11-24 07:5xZ, measured): the job was KILLED at 07:19Z, "no progress for 300 s (no output,
# no CPU)", while the hub choked (site's fix 8bc064d, 07:37Z): LC.read_hub pages the whole board, each page waiting on a
# 15 s x 3 call, and the transcript count - the admin's corrections, the card's main number - was lost with it. The hub
# is read within HUB_BUDGET_S; past it, or on an error, the hub-based counts carry from the last card and say so.
HUB_BUDGET_S = 150
HUB_KEYS = {'overdue': 0, 'deaf': 0, 'idle_free': 0, 'free_todo': 0, 'idle_names': []}


def hub_within(read, budget=HUB_BUDGET_S):
    """(value, '') when read() returns within `budget` s, else (None, why); read runs in a daemon thread"""
    box = {}

    def run():
        try:
            box['v'] = read()
        except Exception as e:                                       # noqa: BLE001 - the hub's fault is a carried card
            box['e'] = '%s: %s' % (type(e).__name__, str(e)[:120])
    th = threading.Thread(target=run, daemon=True)
    th.start()
    th.join(budget)
    if 'v' in box:
        return box['v'], ''
    return None, box.get('e') or 'the hub did not answer in %g s' % budget


def carry_hub(c, prev, why):
    """the card with its hub-based counts taken from the previous card (pure), and a `hub` note saying so"""
    out = dict(c)
    for k, d in HUB_KEYS.items():
        out[k] = (prev or {}).get(k, d)
    out['hub'] = 'unread (%s); hand-off, deaf and idle counts carried from %s' % (str(why or 'unknown')[:120], (prev or {}).get('at') or 'none')   # AUDIT-FIX 5: no `why` is not a crash
    return out


def log_path(argv, default=LOG):
    """The lead log to read: --log PATH, else this lead's own (SCORECARD-FLAGS).
    An empty --log falls back to the default rather than reading the cwd."""
    if '--log' in argv:
        i = argv.index('--log')
        if i + 1 < len(argv) and str(argv[i + 1]).strip():
            return os.path.expanduser(str(argv[i + 1]).strip())
    return default


def _raises_os(folder):
    try:
        corrections_from_transcripts(folder)
    except OSError:
        return True
    return False


def selftest():
    import tempfile
    p = os.path.join(tempfile.mkdtemp(prefix='lsc_'), 'log.jsonl')
    with open(p, 'w', encoding='utf-8') as f:
        for at, code in (('2026-11-15T01Z', 'FM-1.1'), ('2026-11-15T02Z', 'FM-2.5'), ('2026-11-16T03Z', 'FM-1.1')):
            f.write(json.dumps({'at': at, 'code': code}) + '\n')
        f.write('not json\n')
        f.write(json.dumps({'at': '2026-11-14T05Z'}) + '\n')
    corr = corrections(p)
    tasks = [{'status': 'claimed', 'claim': {'by': 'lyra'}}, {'status': 'todo', 'lane': 'free'},
             {'status': 'todo', 'lane': 'site'}]
    idle, n = idle_free(tasks, free=('lyra', 'orion', 'vega'))
    c = card(corr, 3, 1, idle, n, '2026-11-16')
    import time as _t
    ok_v, ok_e = hub_within(lambda: ([1], {}), budget=2)
    slow_t = _t.time()
    slow_v, slow_e = hub_within(lambda: _t.sleep(5), budget=0.3)
    slow_s = _t.time() - slow_t
    bad_v, bad_e = hub_within(lambda: 1 / 0, budget=2)
    carried = carry_hub({'corrections': 7, 'overdue': 0, 'deaf': 0}, {'overdue': 11, 'deaf': 2, 'at': 'T0'}, slow_e)
    checks = [
        ('SCORECARD-HUB-BUDGET: a hub read past its budget returns in time and says so; an error says its name; a carried '
         'card keeps its own corrections and takes the hub counts from the last card (the 11-24 07:19Z kill lost all)',
         ok_v == ([1], {}) and ok_e == '' and slow_v is None and 'did not answer' in slow_e and slow_s < 2
         and bad_v is None and 'ZeroDivisionError' in bad_e and carried['corrections'] == 7 and carried['overdue'] == 11
         and carried['deaf'] == 2 and carried['idle_names'] == [] and 'carried from T0' in carried['hub']),
        ('corrections are counted per day and code, a bad line skipped', corr['2026-11-15']['FM-1.1'] == 1
         and sum(corr['2026-11-15'].values()) == 2),
        ('a free seat with no held row is idle only while free todo rows exist', idle == ['orion', 'vega'] and n == 1),
        ('no free todo rows -> nobody counts as idle', idle_free([{'status': 'todo', 'lane': 'site'}], free=('a',)) == ([], 0)),
        ('the card compares today with yesterday', c['corrections'] == 1 and c['corrections_yesterday'] == 2
         and 'better' in line(c)),
        ('the line names overdue, deaf and idle', 'overdue hand-offs 3' in line(c) and 'deaf seats 1' in line(c)
         and 'idle free seats 2 while 1 free rows wait' in line(c)),
        # the five FREE-MUTATE survivors (atlas audit 2026-11-17T01:0xZ): running status, the third top
        # code, an equal day, a code-less log line, an assignee-held row
        ('a log line with no code files under ?', corr['2026-11-14'].get('?') == 1),
        ('a running row holds its seat', idle_free([{'status': 'running', 'lane': 'free',
                                                    'claim': {'by': 'vega'}},
                                                   {'status': 'todo', 'lane': 'free'}],
                                                  free=('vega', 'orion'))[0] == ['orion']),
        ('the card names the third top code', all(k in line(card({'2026-11-16':
                                                   collections.Counter({'FM-a': 1, 'FM-b': 1, 'FM-c': 1})},
                                                   0, 0, [], 0, '2026-11-16'))
                                                   for k in ('FM-a', 'FM-b', 'FM-c'))),
        ('a day equal to yesterday is same, not better', 'same' in line(card({'2026-11-16':
                                                   collections.Counter({'FM-1.1': 2}), '2026-11-15':
                                                   collections.Counter({'FM-2.5': 2})}, 0, 0, [], 0,
                                                   '2026-11-16'))),
        ('an assignee-held claimed row is not idle', idle_free([{'status': 'claimed',
                                                              'assignee': 'lyra', 'lane': 'free'},
                                                             {'status': 'todo', 'lane': 'free'}],
                                                            free=('lyra', 'orion'))[0] == ['orion']),
        # SCORECARD-FLAGS (polaris 11-18): another lead's log, and an empty --log never reads the cwd
        ('--log PATH reads another lead log', log_path(['--log', p]) == os.path.expanduser(p)
         and log_path([]) == LOG),
        ('an empty --log falls back to this lead log', log_path(['--log', '   ']) == LOG
         and log_path(['--log']) == LOG),
    ]
    # SCORECARD-TRANSCRIPTS: planted session files in the real shape (type user, message.content str or [{type text}])
    td = tempfile.mkdtemp(prefix='lsc_tr_')

    def u(ts, content, **k):
        return json.dumps(dict({'type': 'user', 'timestamp': ts, 'message': {'role': 'user', 'content': content}}, **k))
    with open(os.path.join(td, 'a.jsonl'), 'w', encoding='utf-8') as f:
        for ln in (u('2026-11-20T10:00:00Z', 'why you sit idle again?? waiting is a sin'),
                   u('2026-11-20T10:05:00Z', [{'type': 'text', 'text': 'you are burrning yourself for nothing'}]),
                   u('2026-11-20T10:06:00Z', [{'type': 'tool_result', 'content': 'why wrong idle'}]),
                   u('2026-11-20T10:07:00Z', '<system-reminder>why idle</system-reminder>'),
                   u('2026-11-20T10:08:00Z', 'why you let the machine freeze? cpu 100'),     # CORRECTIONS-TRUE: a rebuke names engine
                   u('2026-11-20T10:09:00Z', 'thanks love, well done'),
                   u('2026-11-20T10:10:00Z', 'why idle', isSidechain=True),
                   # SCORECARD-COMPACT: a compaction summary quotes the admin; flagged, or opening with the marker
                   u('2026-11-20T10:10:20Z', 'Summary: the admin said why idle, never stop', isCompactSummary=True),
                   u('2026-11-20T10:10:40Z', '<artifact-content-authored-by-others/>\nThe summarized conversation: why idle'),
                   u('2026-11-20T10:11:00Z', 'ENGINE LEAD WAKE: FIX-FIRST (the admin 11-15 ...): never idle, why wait'),
                   u('2026-11-20T10:12:00Z', 'Stop hook blocking error from command: LEAD-HOLD never idle'),
                   u('2026-11-20T10:13:00Z', 'Amazing!!! you resumed agents alone, you didnt wait for me!! amazing'),
                   # SCORECARD-AGENT-MSG: a sub-agent's report in a user turn is not the admin's correction
                   u('2026-11-20T10:14:00Z', '<agent-message from="a8d8ad2dbce65b21f">\nSWEEP interim: stops fail, why idle\n</agent-message>'),
                   u('2026-11-21T09:00:00Z', 'you broke the fleet again'),
                   json.dumps({'type': 'queue-operation', 'operation': 'enqueue', 'timestamp': '2026-11-21T09:30:00Z',
                               'content': 'why the phones idle again? fix it'}),          # MIDTURN-CORRECTIONS
                   json.dumps({'type': 'queue-operation', 'operation': 'remove', 'timestamp': '2026-11-21T09:30:05Z',
                               'content': 'why the phones idle again? fix it'}),          # its remove is not a second one
                   u('2026-11-21T09:31:10Z', 'why the phones idle again? fix it'),        # ONE-MESSAGE-ONCE: delivered later
                   json.dumps({'type': 'queue-operation', 'operation': 'enqueue', 'timestamp': '2026-11-21T09:40:00Z',
                               'content': '<agent-message from="ac2fdc8e">you broke nothing, the run failed again</agent-message>'}),
                   json.dumps({'type': 'assistant', 'timestamp': '2026-11-21T09:01:00Z', 'message': {'content': 'why idle'}}),
                   'not json'):
            f.write(ln + '\n')
    with open(os.path.join(td, 'b.jsonl'), 'w', encoding='utf-8') as f:       # a resumed session repeats a line
        f.write(u('2026-11-20T10:00:30Z', 'why you sit idle again?? waiting is a sin') + '\n')
    old = os.path.join(td, 'old.jsonl')
    with open(old, 'w', encoding='utf-8') as f:
        f.write(u('2026-11-01T10:00:00Z', 'why idle') + '\n')
    os.utime(old, (1761991200, 1761991200))                                   # 2025-11-01: before since_day
    tr = corrections_from_transcripts(td, since_day='2026-11-20')
    checks += [
        ('transcripts: the admin typed corrections are counted by day and class; tool results, system notes, sidechains, '
         'assistant lines and thanks are not', tr.get('2026-11-20') == collections.Counter({'idle': 1, 'waste': 1,
                                                                                            'overload': 1})),
        ('transcripts: a line repeated by a resumed session counts once', sum(tr.get('2026-11-20', {}).values()) == 3),
        ('transcripts: the next day is its own count, and a mid-turn message (queue-operation enqueue) counts once',
         tr.get('2026-11-21', {}).get('broke') == 1 and sum(tr.get('2026-11-21', {}).values()) == 2),
        ('transcripts: files older than since_day are not read', '2026-11-01' not in tr),
        ('transcripts: no folder raises, so judge reads it pending, never a pass (was: swallowed as {})',
         _raises_os(os.path.join(td, 'gone'))),
        ('the card adds the transcript count to the log count', card(merged(corr, tr), 0, 0, [], 0, '2026-11-16')
         ['corrections'] == 1 and sum(merged(corr, tr).get('2026-11-20', {}).values()) == 3),
    ]
    # CORRECTIONS-DIGEST: the counted corrections come back with their words, and the day's digest holds them newest
    # first in the admin's local time, one line each, and only that day's
    kept = []
    corrections_from_transcripts(td, since_day='2026-11-20', keep=kept)
    dg = os.path.join(td, 'plans', 'CORRECTIONS_TODAY.md')
    n_dg = write_digest(kept, '2026-11-20', dg, datetime(2026, 11, 20, 12, 0, tzinfo=timezone.utc))
    dg_lines = [x for x in open(dg, encoding='utf-8').read().splitlines() if x.startswith('- ')]
    checks += [('the digest holds the day\'s 3 corrections, newest first, in the admin\'s local time',
                len(kept) == 5 and n_dg == 3 and len(dg_lines) == 3 and dg_lines[0] > '' and
                all(' AM [' in x or ' PM [' in x for x in dg_lines) and not os.path.exists(dg + '.tmp'))]
    # DIGEST-LOCAL-DAY: a correction at 23:50Z on 11-23 is 6:50 PM on the admin's 11-23 and belongs to that day's digest,
    # never to the UTC 11-23-only filter's next day nor lost at 7 PM local
    dg2 = os.path.join(td, 'plans', 'CORRECTIONS_LOCAL.md')
    n_l = write_digest([('2026-11-23T23:50:00Z', 'idle', 'dont you think you sin that you stop'),
                        ('2026-11-24T04:30:00Z', 'other', 'still the admin\'s 11-23 at 11:30 PM'),
                        ('2026-11-24T05:30:00Z', 'other', 'the admin\'s 11-24 at 12:30 AM')], '2026-11-23', dg2,
                       datetime(2026, 11, 24, 5, 0, tzinfo=timezone.utc))
    dl = open(dg2, encoding='utf-8').read()
    checks += [('DIGEST-LOCAL-DAY: the admin\'s day (UTC-5) holds the 6:50 PM and 11:30 PM corrections, not the next morning\'s',
                n_l == 2 and 'sin that you stop' in dl and '11:30 PM' in dl and '12:30 AM' not in dl)]
    # OTHER-INDEX (PROBLEM t_261129014350986464): the corrections no class names must give the next class its words instead
    # of vanishing into a count. Three planted 'other' rebukes share a phrase: it is indexed with its count and named in the
    # digest's other section; a phrase seen once is not a pattern.
    _oth = [('2026-11-28T05:18:00Z', 'other', 'you fail again at the deploy'),
            ('2026-11-28T05:20:00Z', 'other', 'you fail again and again'),
            ('2026-11-28T05:31:00Z', 'other', 'ugly output, you fail again'),
            ('2026-11-28T09:35:00Z', 'other', 'once only phrase here'),
            ('2026-11-28T05:19:00Z', 'idle', 'you fail again but this one is not other')]
    _oi = other_index(_oth)
    _dg3 = os.path.join(td, 'plans', 'CORRECTIONS_OTHER.md')
    write_digest(_oth, '2026-11-28', _dg3, datetime(2026, 11, 28, 23, 0, tzinfo=timezone.utc))
    _d3 = open(_dg3, encoding='utf-8').read()
    checks += [('OTHER-INDEX: the phrases of the corrections no class names are counted and named in the digest',
                any(p == 'fail again' and n == 3 for p, n, _ in _oi) and '3x "fail again"' in _d3
                and 'once only' not in _d3.split('## "other"', 1)[-1])]
    checks += [('OTHER-INDEX: only \'other\' counts - a classed correction with the same words adds nothing',
                len([x for x in _oi if x[0] == 'fail again']) == 1
                and [n for p, n, _ in _oi if p == 'fail again'] == [3])]
    # PAUSED-NOT-IDLE: a seat paused by a decision (modes keyed by id) is not idle; night mode is not a pause
    mp = os.path.join(td, 'modes.json')
    with open(mp, 'w', encoding='utf-8') as f:
        json.dump({'router1': {'mode': 'paused', 'by': 'engine'}, 'lyra': {'mode': 'paused'}, 'atlas': {'mode': 'night'}}, f)
    ps = paused_seats(mp)
    checks += [
        ('paused seats are read by id and by star name', {'router1', 'rigel', 'lyra', 'lyra'} <= ps and 'atlas' not in ps),
        ('a paused free seat is not counted idle', idle_free([{'status': 'todo', 'lane': 'free'}],
                                                            free=('rigel', 'lyra', 'atlas', 'vega'), paused=ps)[0]
         == ['atlas', 'vega']),
        ('an unreadable modes file pauses nobody', paused_seats(os.path.join(td, 'none.json')) == set()),
    ]
    # SCORECARD-JOB: the job's file holds the card, its line and its time, read back whole
    _op = os.path.join(td, 'score', 'lead_score.json')
    _c = card(corr, 3, 0, [], 0, '2026-11-16')
    write_out(_c, _op, datetime(2026, 11, 16, 5, 0, tzinfo=timezone.utc))
    _back = json.load(open(_op, encoding='utf-8'))
    checks += [('the job file holds the card, its line and its time',
                _back.get('line') == line(_c) and _back.get('at') == '2026-11-16T05:00:00Z'
                and _back.get('overdue') == _c.get('overdue') and not os.path.exists(_op + '.tmp'))]
    # QUOTE-NOT-CORRECTION: the real 11-26 message - engine's question pasted back, then the admin's yes
    _q = ('"One yes or no from you: may engine_helper restart the desktop once? Windows kills any GPU task over 2 seconds." '
          '\n\nyes you can restart or shut him down and i will try plug him one more 16gb ram stick')
    _qw = own_words(_q)
    checks += [('QUOTE-NOT-CORRECTION: engine\'s quoted question is dropped; the admin\'s yes holds no correction word',
                _qw.startswith('yes you can restart') and not CORR.search(_qw) and bool(CORR.search(_q))),
               ('QUOTE-NOT-CORRECTION: a message with no leading quote is read whole, and > lines are dropped',
                own_words('why you wait 7days') == 'why you wait 7days'
                and own_words('> you said x\nwhy again') == 'why again')]
    # OWN-FORGOT: the admin's own 'if i forgot something' is not engine's forgot; 'i think you forgot' still is
    checks += [('OWN-FORGOT: the admin\'s own forgetting is no forgot correction; engine\'s, next to an i, still is',
                classify('organize your agents, keys unused are also a waste, and if i forgot something tell me') == 'waste'
                and classify('i think you forgot the gpu on the desktop') == 'forgot')]
    # COND-FORGOT: 'if you forgot i will remind you' is a standing instruction; a fault the admin NAMED still counts
    checks += [('COND-FORGOT: a promise to remind is no forgot correction, an if-shaped rebuke still is',
                classify('if you forgot i will remind you, keep the agents busy') == REQUEST
                and classify('if you forgot the live tab we discussed, why is it not there') == 'forgot')]
    for w, ok in checks:
        print(('ok   ' if ok else 'FAIL ') + w)
    bad = [w for w, ok in checks if not ok]
    print('LEAD SCORECARD SELFTEST: %d of %d' % (len(checks) - len(bad), len(checks)))
    return 1 if bad else 0


def main(argv):
    if '--selftest' in argv:
        return selftest()
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import lead_clock as LC
    got, hub_err = hub_within(LC.read_hub)
    tasks, regs = got if got else ([], {})
    now = datetime.now(timezone.utc)
    ps = paused_seats()
    idle, n = idle_free(tasks, paused=ps)                              # PAUSED-NOT-IDLE
    since = (now - timedelta(days=1)).strftime('%Y-%m-%d')
    kept = []
    try:
        corr = merged(corrections(log_path(argv)), corrections_from_transcripts(since_day=since, keep=kept))   # SCORECARD-TRANSCRIPTS
    except OSError as e:                     # unreadable transcripts: the log still counts; judge reads this as pending
        print('lead_scorecard: transcripts unreadable (%s)' % e, file=sys.stderr)
        corr = merged(corrections(log_path(argv)))
    c = card(corr, len(LC.overdue(tasks, now.timestamp())), len(LC.deaf(regs, now.timestamp(), paused=ps)), idle, n,
             now.strftime('%Y-%m-%d'))
    out_path = os.path.expanduser(str(argv[argv.index('--out') + 1]).strip()) if '--out' in argv and argv.index('--out') + 1 < len(argv) and not str(argv[argv.index('--out') + 1]).strip().startswith('-') else ''
    if hub_err:
        try:
            with open(out_path, encoding='utf-8') as f:
                prev = json.load(f)
        except (OSError, ValueError):
            prev = {}
        c = carry_hub(c, prev, hub_err)
    print(json.dumps(c) if '--json' in argv else line(c) + ('  [hub %s]' % c['hub'] if c.get('hub') else ''))
    if '--out' in argv:                                                # SCORECARD-JOB
        i = argv.index('--out')
        nxt = str(argv[i + 1]).strip() if i + 1 < len(argv) else ''
        if nxt and not nxt.startswith('-'):                            # '--out --json' names no file
            write_out(c, os.path.expanduser(nxt), now)
            write_digest(kept, now.astimezone().strftime('%Y-%m-%d'), DIGEST, now)   # the admin's local day
    return 0


def write_out(c, path, now):
    """SCORECARD-JOB (engine 11-21, SuperLeader part 5): the job writes the card where the live feed reads it - the
    card, its line and its time, atomically, so a reader never sees half a file"""
    doc = dict(c, line=line(c), at=_utc(now).strftime('%Y-%m-%dT%H:%M:%SZ'))
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline=chr(10)) as f:
        json.dump(doc, f, indent=1, sort_keys=True)
        f.write(chr(10))
    _safe_replace(tmp, path)
    return doc


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
