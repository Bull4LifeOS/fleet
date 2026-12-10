#!/usr/bin/env python3
"""lead_hold.py - LEAD-HOLD, the SuperLeader's part 1: engine's Stop hook holds a turn ONCE while engine owns takeable work.

The admin, 11-21 (four times that evening): "why are you idle ... you have tasks and goals and you waiting for 1 input
from me instead of pushing", "you are not allowed to go idle till you can declare you are SuperLeader". Engine ended
turns with its own rows open and its own fixes unstarted, and only the admin's next message moved it. A rule in memory
did not hold; a hook does.

The hook reads stdin (Claude Code's Stop event) and answers {"decision": "block", "reason": ...} when engine has work it
can take now:
  - its own rows in progress (claimed or todo, assignee engine) whose newest note is not a READY (a READY waits for the
    lander) - blocked rows and rows marked waiting are not work;
  - open rows in the engine lane that nobody holds (not RSI-CARD machine queues).
An ACTIONABLE red in the newest vitals reading (under 75 min old) is ONE information line on a hold, never a hold by itself
(CAP-LOOSEN 12-10 (the admin: stop capping yourself; audit t_261210083304f3b1de)): a red the lead must act on is held through
its own open row, which names it. The burn nudge, PHONE-WORK-PROOF, LOCAL-TIME, the WIP and GRILL-DEBT counts are lines
on a hold too, never a hold. A Stop hook has no channel that informs without holding (its additionalContext keeps the turn
going), so a stop with nothing to hold passes silently; the kit's UserPromptSubmit state hook shows the reds at the next turn.
It NEVER holds twice in a row (stop_hook_active: the turn it held is free to end - the 11-18/19 loop lesson), and an
error, a blind board or a slow hub lets the stop through: a hook must never trap the session. It answers inside its own
HOOK_BUDGET_S (22 s): the harness kills it at 30 s, and a killed hook lets the stop through unheld (HOOK-BUDGET, 11-29);
a read that overruns its own timeout meets a hard watchdog at HOOK_BUDGET_S, which says the answer decided so far and
ends the process (HOOK-WATCHDOG, 11-29).

    python -X utf8 -B tools/lead_hold.py < stop_event.json     the hook (settings: Stop)
    python -X utf8 -B tools/lead_hold.py --show                what it would say now
    python -X utf8 -B tools/lead_hold.py --selftest
"""
import json
import os
import re
import subprocess
import sys
import threading
import time
from state_io import replace as _safe_replace
import burn_fanout as _BF                         # BURN-FANOUT-HOLD: the meter's and the transcript's tail readers
try:  # HOLD-STALE-RED (row t_261202083720c72571): the job's fresh red/amber meter cache answers a meter without a vitals run
    from vitals_reds_live import fresh_state as _fresh_live_reds
except ImportError:  # the job's tool not beside it yet: fall back to a live read every time
    def _fresh_live_reds(now=None):
        return {}

HERE = os.path.dirname(os.path.abspath(__file__))
try:  # KEY-PRINT GUARD (forge's brief, row t_2611291707097010d8): the digest's words are redacted before the hold offers them
    from redact_keys import redact
except ImportError:  # imported as a package (CODEX-VERIFY 11-29): the sibling by its dotted name
    try:
        from .redact_keys import redact
    except ImportError:  # a lone copy of this file (no redact_keys.py beside it): it still runs, unguarded
        def redact(text):
            return str(text if text is not None else '')
CC = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter')
LEAD = 'engine'
# WIP-NOTE (ENGINE-RSI P2, the admin 11-24: the 20-minute door fault reported 5 times, the S7 and the new phone left half
# done while engine opened the next thing). CAP-LOOSEN 12-10 (the admin: stop capping yourself; audit
# t_261210083304f3b1de): the WIP_CAP constant (3) is gone; the open threads (claimed or running, not waiting on the lander
# or another) are named oldest first as an information line on a hold, never a count that changes what the hold offers.


# KIT-HOLD-FOCUS (engine 12-09, the admin froze all work until the SuperLeader kit passes its exam): while plans/release_focus.json
# (forge's RELEASE-FOCUS) names a tag and its 'until' is in the future, the hold offers only rows whose title starts with
# that tag - the routers already keep paid seats there, and this hook kept naming frozen rows at engine (12-09 08:52Z).
# Fail open: an unreadable file or clock means no focus. No focus row open: the hold invents nothing on focus grounds.
FOCUS_FILE = os.path.join(os.path.dirname(HERE), 'plans', 'release_focus.json')


def _focus_until(v):
    """epoch seconds of a focus 'until' (epoch number or ISO text), or None"""
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return float(v)
    s = str(v or '').strip()
    if not s:
        return None
    try:
        return float(s)
    except ValueError:
        pass
    import datetime
    try:
        d = datetime.datetime.fromisoformat(s.replace('Z', '+00:00'))
        if d.tzinfo is None:
            d = d.replace(tzinfo=datetime.timezone.utc)
        return d.timestamp()
    except ValueError:
        return None


def focus_tag(now=None):
    """the active focus tag ('[KIT') or '' - idle_route.release_focus() when importable, else the same file read directly"""
    now = time.time() if now is None else now
    try:
        f = None
        try:
            from idle_route import release_focus as _rf
            f = _rf()
        except Exception:                             # idle_route or the function not there yet: read the file
            f = None
        if not isinstance(f, dict):
            path = os.environ.get('B4L_RELEASE_FOCUS') or FOCUS_FILE
            with open(path, encoding='utf-8') as fh:
                f = json.load(fh)
        tag = str((f or {}).get('tag') or '')
        until = _focus_until((f or {}).get('until'))
        if tag and until is not None and until > now:
            return tag
    except Exception:
        pass
    return ''


def _off_focus(t, tag):
    return bool(tag) and not str(t.get('title') or '').startswith(tag)


def open_threads(rows, lead=None, focus=None):
    """[(id, title, claimed_at)] engine's open rows - its claim, claimed or running, not waiting on another - oldest first"""
    lead = lead or LEAD
    focus = focus_tag() if focus is None else focus
    out = []
    for t in rows or []:
        if str(t.get('status') or '') not in ('claimed', 'running'):
            continue
        if _off_focus(t, focus):
            continue                                  # KIT-HOLD-FOCUS: off the focus tag, skipped silently
        if not (str(t.get('assignee') or '') == lead or str((t.get('claim') or {}).get('by') or '') == lead):
            continue
        if t.get('_unread'):
            continue      # HOLD-UNREAD: notes unread this stop
        if 'RSI-CARD' in str(t.get('title') or ''):
            continue      # WIP-CARDS (11-26): a card engine's jobs claim (screen_runner) is job work, not a lead thread
        if waits(_newest_note(t)) or ((t.get('ready') or {}).get('ok') and (t.get('ready') or {}).get('sha')):
            continue
        out.append((t.get('id'), str(t.get('title') or '')[:70], str(t.get('claimed_at') or (t.get('claim') or {}).get('at') or '')))

    def _thread_key(x):   # AUDIT-FIX (t_261206063700c13d19 #3): numeric epochs sort numerically, not lexicographically
        try:
            v = float(x[2])
            return (0, v) if v == v else (1, str(x[2]))
        except (TypeError, ValueError):
            return (1, str(x[2]))
    return sorted(out, key=_thread_key)
ACTIONABLE = ('gpu_duty', 'card_moves', 'confirm_twin_share', 'phone_seats', 'bridges', 'study_quality', 'retro_age',
              'research_posting', 'broadcast', 'free_output',   # FREE-OUTPUT (12-01): a weak free fleet holds the lead
              'dm_ask_age')   # DM-ASK-AGE (12-04): a lead's ask to engine unanswered over 60 min holds the turn (bot waited 8 h 40 min)
# CAP-LOOSEN 12-10 (the admin: stop capping yourself; audit t_261210083304f3b1de): a red of these meters is an information
# line on a hold, never a hold by itself; VITALS_MAX_S only says which reading is fresh enough to name.
VITALS_MAX_S = 75 * 60
# INSTALL-WAITS (engine 11-28 11:0x PM local, measured): a Command Center change lands through install_ready, which takes
# a row only while its NEWEST note starts 'INSTALL <path> <sha256>' (also SITE-READY and APP-READY for their landers) - so
# a WAITS note after it would cancel the install, and the hold held DESK-LOG-AGE three stops running; those lines wait too
WAIT_WORDS = ('READY', 'WAITING', 'WAITS ', 'LANDED')
LANDER_LINE = re.compile(r'^(INSTALL(?:-NEW)?|SITE-READY|APP-READY)\s+\S*[/\\]\S*\s+\S+')   # a path or branch, then a sha


# the router's and the follow job's lines, and END-OPTIMIZE (rule 5.8's one reflection line, engine 11-23 02:4xZ: it
# followed GPT-KEY-USE's WAITS note and the hold named the waiting row as work): never a row's own state
MACHINE_NOTES = ('ROUTED ', 'ROW-FOLLOW', 'END-OPTIMIZE')


def _newest_note(t):
    """the newest note that states the row's own state. ROUTER-NOTES (engine 11-22 12:4xZ, measured): the router's
    'ROUTED engine: keep' line landed 4 min after a WAITS note on MERGE-PARENTS, became the newest note, and the hold
    named the waiting row as work."""
    notes = [n for n in (t.get('notes') or []) if isinstance(n, dict)
             and not str(n.get('note') or '').lstrip().startswith(MACHINE_NOTES) and not evidence_only(n.get('note'))]
    return str(max(notes, key=lambda n: str(n.get('at') or '')).get('note') or '') if notes else ''


IMAGE_LINE = re.compile(r'^(?:[A-Za-z ]{0,20}:\s*)?(?:"[^"]+\.(?:png|jpe?g|webp|gif)"|\S+\.(?:png|jpe?g|webp|gif))$', re.I)


def evidence_only(note):
    """GATES-V2 (mira's review 11-24): a SEEN note, or a note that is only screenshot paths, is evidence - never the row's
    state. A newer screenshot on a waiting row made the hold count it as an open thread"""
    s = str(note or '').strip()
    if not s:
        return False
    if s.upper().startswith('SEEN:'):
        return True
    lines = [ln.strip() for ln in s.splitlines() if ln.strip()]
    return all(IMAGE_LINE.match(ln) for ln in lines)


# GATES-V2 (mira's review 11-24): 'READY TO TEST on the S23' started with the wait word READY and parked live work as
# waiting; a READY wait is the lander's line - READY (or APP-/SITE-READY) <branch> <sha>
READY_LINE = re.compile(r'^(?:APP-|SITE-)?READY\s+\S+\s+[0-9a-f]{4,40}\b', re.I)


def waits(note):
    """WAIT-LINES (engine 11-22 19:2xZ, measured): a row waits when ANY line of its newest note is a READY line, starts
    with WAITING or LANDED, or the note says 'WAITS on/for'. The hold read only the note's first word, and engine's notes
    carry the evidence first and the READY on their last line (READY-STICKY 1027ea25) or 'WAITS on' mid-note (BROADCAST),
    so it held the turn on waiting rows three stops running."""
    text = str(note or '')
    for ln in text.splitlines():
        s = ln.strip().strip('*`').strip()
        if READY_LINE.match(s) or s.upper().startswith(tuple(w for w in WAIT_WORDS if w != 'READY')) or LANDER_LINE.match(s):
            return True
    # WAITS-PAREN (engine 11-25 1:3x PM local, measured): engine writes 'WAITS (machine events: ...)' and 'WAITS: ...' -
    # the form of every SL_BACKLOG line - and the match took only 'WAITS on/for', so DESKTOP-SEATS was held three stops
    # running while its newest note said why it waits
    return bool(re.search(r'\bWAITS\s*(ON\b|FOR\b|\(|:)', text.upper()))


ROUTED_RE = re.compile(r'^\s*ROUTED\s+([A-Za-z0-9_]+)\s*:')


def routed_to(t):
    """HOLD-ROUTED-NOTES (engine 11-22 17:0xZ, measured): the hub keeps a row's `agent` only on kind=part rows, so a lead
    hands a build row to another seat the router's way, a 'ROUTED <seat>:' note (agent_table route --apply). The hold read
    only `agent`, and named three rows engine had routed to forge and engine_helper as engine's own work. The seat of the
    newest ROUTED note, or ''."""
    best, at, pick, pick_at = '', '', '', ''
    for n in t.get('notes') or []:
        text = str((n or {}).get('note') or '') if isinstance(n, dict) else ''
        m = ROUTED_RE.match(text)
        if m and str(n.get('at') or '') >= at:
            best, at = m.group(1), str(n.get('at') or '')
        if m and re.match(r'^\s*ROUTED\s+\S+\s*:\s*lead pick\b', text, re.I) and str(n.get('at') or '') >= pick_at:
            pick, pick_at = m.group(1), str(n.get('at') or '')       # ROUTE-LEAD-PICK: a lead's pick outranks the router
    return pick or best


def takeable_rows(rows, lead=None, focus=None):
    """[(id, title)] engine can take now: its own rows not waiting on the lander or another, and unheld engine-lane rows"""
    lead = lead or LEAD                                   # AS-LEAD: read at call time, so --as site reaches it
    focus = focus_tag() if focus is None else focus
    out = []
    for t in rows or []:
        st, title = str(t.get('status') or ''), str(t.get('title') or '')
        if st not in ('todo', 'claimed', 'running') or 'RSI-CARD' in title:
            continue
        if _off_focus(t, focus):
            continue                                  # KIT-HOLD-FOCUS: off the focus tag, skipped silently
        if t.get('_unread'):
            continue                                  # HOLD-UNREAD: its notes were not read this stop - unknown, not work
        mine = str(t.get('assignee') or '') == lead or str((t.get('claim') or {}).get('by') or '') == lead
        # HOLD-AGENT-ROWS (11-22 01:2xZ): a row routed to another agent (its `agent` field) is theirs before they claim it;
        # engine routed KILL-FOLD-11 to engine_helper and the hold named it as engine's own work
        named = str(t.get('agent') or '') or routed_to(t)
        unheld = (str(t.get('lane') or '') == lead and not t.get('assignee') and st == 'todo'
                  and (not named or named == lead))
        if not (mine or unheld):
            continue
        # LOOP-ROWS (engine 11-28 5:0x PM local, RSI-REAL): a 'PROBLEM <key>' row is the RSI loop's own queue -
        # fail_signal mints it, the free seats draft its fix (FREE-FIX), PLANT-GATE and judge.py decide it; the lead's Opus
        # takes one only once it claimed it. The hold named all 8 of the first batch as engine's work.
        if title.startswith('PROBLEM ') and not mine:
            continue
        # FIX-FIRST (engine 11-23 05:4xZ, measured): the lander's 'FIX <branch> <sha>: red at ...' on COPIES-SWEEP
        # (04:20Z) sat 1.5 h unseen - the board's `ready` field still held the old READY, so the row read as waiting on the
        # lander. A FIX as the newest note sends the branch back to engine: the row is work again, whatever `ready` says.
        if _newest_note(t).lstrip().startswith('FIX '):
            out.append((t.get('id'), title[:90]))
            continue
        if waits(_newest_note(t)):
            continue
        if (t.get('ready') or {}).get('ok') and (t.get('ready') or {}).get('sha'):
            continue                                  # the board's own READY field: it waits for the lander (the list
            #                                           answer carries no notes, so the note alone missed it, 23:2xZ)
        out.append((t.get('id'), title[:90]))
    return out


def actionable_reds(reading, now=None):
    """[(name, why)] of the newest vitals reading's actionable reds; an old reading gives none (the job will refresh it)"""
    import calendar
    if not reading:
        return []
    now = time.time() if now is None else now
    try:
        age = now - calendar.timegm(time.strptime(str(reading.get('at')), '%Y-%m-%dT%H:%M:%SZ'))
    except ValueError:
        return []
    if age > VITALS_MAX_S:
        return []
    return [(m.get('name'), str(m.get('why') or '')[:110]) for m in reading.get('meters') or []
            if m.get('state') == 'RED' and m.get('name') in ACTIONABLE]
# NO-HELD-SUPPLY (engine 11-22 15:3xZ): PHONE-SUPPLY-HELD (12:4xZ) let engine stop while phone_seats read 0 of 15 because
# engine had held the supply on purpose. The admin 11-22 10:2x AM local found the free fleet idle; an empty phone queue is
# the lead's work like any other red (BRANCHES-15 56e4000b fed it), so every phone_seats red holds the turn again.


# LOCAL-TIME (retro 11-21, candidate 2): the admin, 11-21 1:42 AM local: "you talk in different time zones then mine..
# talk in my time zone". The rule sat in memory (admin-local-time.md) and engine still wrote bare UTC clocks to the
# admin that evening ("at 23:07 there were 57 open"). A mechanical rule gets a check: a clock time in engine's words to
# the admin this turn with no AM/PM is held once, with the local reading ready to paste.
ADMIN_UTC_OFFSET_H = -5
CLOCK = re.compile(r'(?<![\w:.])([01]?\d|2[0-3]):([0-5]\d|[0-5]x)(Z?)(?![\w:])')
AMPM = re.compile(r'^\s*(AM|PM|am|pm|a\.m\.|p\.m\.)')
CODE = re.compile(r'```.*?```|`[^`\n]*`', re.S)


def local_of(hh, mm):
    h = (int(hh) + ADMIN_UTC_OFFSET_H) % 24
    return '%d:%s %s' % (h % 12 or 12, mm, 'AM' if h < 12 else 'PM')


# LOCAL-PAIRS (engine 11-22 15:2xZ, measured on 6 stops in a row): the hold asked for "13:08Z = 8:08 AM", then counted
# that same 13:08Z as bare because its AM/PM was not right after it, so every reply that obeyed it was held again. A UTC
# clock followed at once by ITS OWN local reading ("= 8:08 AM", "(8:08 AM") gives the admin their time and passes; a
# wrong local reading next to it is still held.
PAIRED = re.compile(r'^\s*(?:=|\(|,|is)?\s*(\d{1,2}):(\d\d|\dx)\s*(AM|PM|am|pm)')


def utc_clocks(text):
    """[(token, local reading)] of bare clock times in prose (never in code), each with no AM/PM right after it and
    not followed at once by its own local reading"""
    prose = CODE.sub(' ', text or '')
    out = []
    for m in CLOCK.finditer(prose):
        if AMPM.match(prose[m.end():m.end() + 6]):
            continue
        # CLOCK-RANGE (engine 11-23 03:4xZ, measured): "from 10:20 to 10:28 PM local" was held as a UTC 10:20 - in a
        # range the AM/PM after the second clock covers the first ("10:20 to 10:28 PM", "10:20-10:28 PM")
        # CLOCK-RANGE-X (engine 12-02 ~1 PM local, held on 3 stops): "12:1x–12:3x PM" is a local range too - the second
        # clock may carry the approximate 'x' minute like the first
        rng = re.match(r'\s*(?:to|-|–|until|and)\s*\d{1,2}:(?:\d{2}|\dx)\s*(?:AM|PM|am|pm)\b', prose[m.end():m.end() + 20])
        if rng:
            continue
        loc = local_of(m.group(1), m.group(2))
        p = PAIRED.match(prose[m.end():m.end() + 24])
        if p and '%d:%s %s' % (int(p.group(1)), p.group(2), p.group(3).upper()) == loc:
            continue
        out.append((m.group(0), loc))
    return out


def _unix(stamp):
    import calendar
    try:
        return calendar.timegm(time.strptime(str(stamp)[:19], '%Y-%m-%dT%H:%M:%S'))
    except (ValueError, TypeError):
        return None


def turn_text(transcript_path, max_bytes=3 * 2 ** 20, since_ts=0):
    """engine's prose to the admin this turn: the assistant text blocks after the last human message, and after since_ts
    (the last hold). LOCAL-SINCE-HOLD (engine 11-22 16:1xZ, measured): the admin's messages mid-turn come inside tool
    results, so no human message ended the turn and the hold flagged the same words (12:55, 15:53Z) on every stop for an
    hour; words a hold already named are not named again."""
    try:
        with open(transcript_path, 'rb') as f:
            f.seek(0, 2)
            size = f.tell()
            f.seek(max(0, size - max_bytes))
            lines = f.read().decode('utf-8', 'replace').splitlines()
    except (OSError, TypeError):
        return ''
    texts = []
    for ln in lines:
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        msg = d.get('message') if isinstance(d, dict) else None
        if not isinstance(msg, dict):
            continue
        c = msg.get('content')
        if d.get('type') == 'user':
            if d.get('isMeta'):
                continue                              # a skill body or a harness notice, not the admin's message
            human = isinstance(c, str) or (isinstance(c, list) and any(isinstance(b, dict) and b.get('type') == 'text' for b in c)
                                           and not any(isinstance(b, dict) and b.get('type') == 'tool_result' for b in c))
            if human:
                texts = []
        elif d.get('type') == 'assistant' and isinstance(c, list):
            if since_ts and (_unix(d.get('timestamp')) or 0) <= since_ts:
                continue
            texts += [str(b.get('text') or '') for b in c if isinstance(b, dict) and b.get('type') == 'text']
    return '\n'.join(texts)


# LEAD-HOLD-GOAL (engine 11-22 00:3xZ, the admin: "Crunched for 1h 28m ... it means you stoped ... super leader dont
# sleep till goal isnt done"): at 7:16 PM local the hook let engine stop - no row was takeable and only outcome reds were
# left, while the master goal read 2 of 9. The goal itself is work: while tools/superleader.py reads 'not yet', the next
# unchecked line of SL_BACKLOG.md is the hold's work. CAP-LOOSEN 12-10 (the admin: stop capping yourself; audit
# t_261210083304f3b1de): PROGRESS_CALLS (a continuation with 3+ tool calls since the last hold was held again) is gone -
# the hook holds once per stop and the stop after a hold (stop_hook_active) is always free, which is what keeps it out of
# the 11-18 loop of empty turns.
BACKLOG = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'plans', 'SL_BACKLOG.md')
SUPERLEADER = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'superleader.json')
STATE = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'lead_hold_state.json')
NEXT_MAX, NEXT_MAX_GEN = 160, 900     # the hold's 'next' text: a backlog line is cut at 160; a GENERATE step keeps its list


IMPROVE = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'plans', 'IMPROVE_QUEUE.md')


CORRECTIONS = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'plans', 'CORRECTIONS_TODAY.md')
# CORRECTION-ACTED (engine 11-24 01:4xZ, measured on the hold): the generator offered the same three corrections of the
# day on every GENERATE hold although each was acted on hours before (the roster review answered and built at 6:4x PM),
# so the list carried no new work. A correction engine acted on is recorded with its evidence (--acted-correction) and
# is not offered again; one not acted on stays first in the list.
CORR_ACTED = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'records', 'corrections_acted.json')


CLASS_TAG = re.compile(r'^(\d{1,2}:\d{2} [AP]M )\[[a-z_-]+\]\s*')
CORR_KEY_LEN = 100
# PHRASE-OF-ACTED (engine 11-29 5:1x PM local, measured): the digest's repeated-phrase lines ('- 4x "beacuse you" - e.g. you keep
# failing ...') quote ONE correction as their example; with that correction recorded as acted, the phrase lines still came back at
# every hold. A phrase line whose example is an acted correction's words is acted too.
PHRASE_LINE = re.compile(r'^-?\s*\d+x "[^"]*" - e\.g\. (.+)$')
CORR_CLOCK_HEAD = re.compile(r'^\d{1,2}:[\dx]{2} [AP]M ')


def phrase_of_acted(line, acted):
    """True when a repeated-phrase line's example is the words of a correction already acted on (pure)"""
    m = PHRASE_LINE.match(' '.join(str(line or '').split()))
    if not m:
        return False
    # PHRASE-FULL (CODEX-VERIFY :329): a 40-character prefix matched a different correction that only began alike; the two
    # texts must agree over ALL their shared length (the example is the correction's words, cut; the key is cut at 100)
    ex = m.group(1).rstrip('. ').rstrip()
    for k in (acted or {}):
        words = CORR_CLOCK_HEAD.sub('', str(k)).strip()
        n = min(len(words), len(ex))
        if n >= 40 and words[:n] == ex[:n]:
            return True
    return False


def corr_key(line):
    """a correction's key: its words as the scorecard writes them (clock and the first letters); the hourly rewrite writes
    the same line, so the key holds across rewrites. ACTED-KEY (engine 11-28 10:3x PM local, measured): the class tag is
    left out - CORRECTIONS-TRUE re-classed 1:20 PM from [claim] to [waste], the key changed, and an acted correction was
    offered again at every hold"""
    words = ' '.join(str(line or '').strip().lstrip('- ').split())
    # ACTED-KEY-STRIP (engine 11-29 3:5x PM local, measured): a cut that ends on a space kept it ('...beacuse '), while the
    # key saved on disk had none, so the acted 1:58 PM correction was offered at every hold. The key never ends in a space.
    return CLASS_TAG.sub(r'\1', words)[:CORR_KEY_LEN].rstrip()


def _load_corr_acted(path=None):
    """the acted file as saved (its keys as each corr_key wrote them)"""
    try:
        with open(path or CORR_ACTED, encoding='utf-8') as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def read_corr_acted(path=None):
    """the acted corrections by today's corr_key. ACTED-KEY-LEGACY (CODEX-VERIFY FAIL on ae2caea9, measured on the live
    file 11-28: 125 of its 130 keys are '<clock> [<class>] <words>' cut at 100 characters by the old corr_key): every
    saved key is normalized with corr_key, so an old tagged key and a new one both match their line. An old key that was
    CUT keeps 100 characters with its tag, fewer without it; it is marked 'prefix' and matches the line whose key starts
    with it (corr_acted_hit). A whole old key matches only its own whole line."""
    out = {}
    for raw, v in _load_corr_acted(path).items():
        k = corr_key(raw)
        if not k:
            continue
        if CLASS_TAG.match(str(raw)) and len(str(raw)) >= CORR_KEY_LEN and len(k) < CORR_KEY_LEN:
            v = dict(v, prefix=True) if isinstance(v, dict) else {'prefix': True}
        # AUDIT-FIX (t_261206063700c13d19 #4): a whole key is authoritative - it always displaces a stored cut, and a
        # cut only fills an unseen key (the old test on the STORED value let a later cut overwrite a whole key)
        if k not in out or not (isinstance(v, dict) and v.get('prefix')):
            out[k] = v
    return out


def corr_acted_hit(line, done):
    """True when the correction `line` is acted on in `done` (read_corr_acted): its key, or an old cut key it starts with"""
    k = corr_key(line)
    if isinstance(done, dict) and k in done:   # AUDIT-FIX (t_261206063700c13d19, corr_acted_hit T33): non-dict done
        return True                             # (None/list/str) is empty by the guard below - never a raise
    items = done.items() if isinstance(done, dict) else ()
    return any(isinstance(v, dict) and v.get('prefix') and k.startswith(s) for s, v in items)


def mark_corr_acted(clock, evidence, corrections=CORRECTIONS, path=None):
    """record every correction of today's file at `clock` (e.g. '6:31 PM') as acted on, with its evidence -> keys marked.
    The saved keys stay as they were written (ACTED-KEY-LEGACY: read_corr_acted normalizes them on every read)"""
    p = path or CORR_ACTED
    d = _load_corr_acted(p)
    try:
        with open(corrections, encoding='utf-8') as f:
            lines = [ln.strip() for ln in f if ln.startswith('- ')]
    except OSError:
        lines = []
    # ACTED-KEY: a repeated-phrase line ('6x "open me" - e.g. ...') has no clock; it is marked by its own head
    got = [corr_key(ln) for ln in lines if ln[2:].startswith(clock + ' ')
           or (not CLASS_TAG.match(ln[2:]) and len(clock) >= 6 and ln[2:].startswith(clock))]
    for k in got:
        d[k] = {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'evidence': str(evidence)[:300]}
    if got:
        os.makedirs(os.path.dirname(p) or '.', exist_ok=True)   # a bare filename has no directory to make
        with open(p + '.tmp', 'w', encoding='utf-8') as f:
            json.dump(d, f, indent=1)
        _safe_replace(p + '.tmp', p)
    return got


def owned_meters(paths=None, rows=None):
    """GENERATE-OWNED (engine 11-23 7:5x PM local): the meter names an open backlog or improve line names (a line that
    waits on its own clock owns its red) plus the reds a helper's open row holds (handed_reds)"""
    names = set(handed_reds(rows or []))
    for p in paths or ():
        try:
            with open(p, encoding='utf-8') as f:
                keep, parts = False, []
                for ln in f:                                  # an open entry with its wrapped continuation lines
                    if ln.startswith('- ['):
                        # DATE-NOT-OWNER (the admin 11-26 11:2x AM local: "you placed stupid cap on your self that date
                        # block you from advancing"): a line that only waits on a DATE owns no red - a date is a proof
                        # window, never a reason to stop fixing what fails today
                        keep = ln.startswith('- [ ]') and 'WAITS (date' not in ln
                    elif not ln.startswith((' ', '\t')):
                        keep = False
                    if keep:
                        parts.append(ln)
                text = ' '.join(parts)
        except OSError:
            continue
        # AUDIT-FIX (t_261206063700c13d19 #1): snake_case names are lowercased like one-word names (FOO_BAR -> foo_bar)
        names |= {n.lower() for n in re.findall(r'\b[A-Za-z][A-Za-z0-9]*(?:_[A-Za-z0-9]+)+\b', text)}
        # GENERATE-LOOP (engine 11-25 05:3xZ: the hold offered 'uptime' four stops running though engine_helper2's
        # UPTIME-OWNER-2 row holds it): a one-word meter name is owned too when an open line names it as a word
        names |= {w for w in re.findall(r'\b[a-z]{4,}\b', text.lower())}
    for r in rows or []:                               # another seat's open row that names the meter in its title owns it
        if str(r.get('status') or '') in ('todo', 'claimed', 'running', 'blocked') and \
                str(r.get('assignee') or (r.get('claim') or {}).get('by') or '') not in ('', LEAD):
            names |= {w for w in re.findall(r'\b[a-z]{4,}\b', str(r.get('title') or '').lower())}
    return names


def candidates(reading=None, corrections=CORRECTIONS, keep=3, owned=None, acted=None):
    """HOLD-NEVER-EMPTY (engine 11-23 ~7 PM local, the admin: "dont you think you sin that you stop? your work is endless"):
    when the backlog and the improve queue both wait, the hold said only 'write the next line' and engine stopped. The
    generator's raw material instead: the newest reading's non-green meters that NO open line or row owns yet
    (GENERATE-OWNED) and the admin's newest corrections (pure but for the file read). -> [text]"""
    out = []
    owned = set(owned or ())
    lines = []
    try:
        with open(corrections, encoding='utf-8') as f:
            done = read_corr_acted() if acted is None else acted        # CORRECTION-ACTED: acted ones are not offered
            # NO-PLACEHOLDER (engine 11-24 05:3xZ): the digest's own '- none yet today' line was offered as the admin's
            # correction ('(1) the admin none yet today'); it is the scorecard's placeholder, not a correction
            lines = [ln.strip() for ln in f if ln.startswith('- ') and not corr_acted_hit(ln, done)
                     and not ln[2:].strip().lower().startswith('none yet') and not phrase_of_acted(ln, done)]
    except OSError:
        pass
    # AUDIT-FIX (t_261206063700c13d19 #5): the slot reserved for the admin's corrections is reserved only when an
    # eligible correction line exists - otherwise the meters fill all of keep (the hold never comes up one short)
    meter_cap = keep - 1 if lines else keep
    for m in (reading or {}).get('meters') or []:
        if m.get('paused') or str(m.get('why') or '').startswith('PAUSED'):
            continue                                   # GENERATE-LOOP: the owner's pause is a decision, not a line to write
        if m.get('state') in ('RED', 'AMBER') and len(out) < meter_cap and m.get('name') not in owned:
            out.append('vitals %s %s: %s' % (m.get('state'), m.get('name'), str(m.get('why') or '')[:110]))
    for ln in lines[:max(1, keep - len(out))]:
        out.append('the admin %s' % redact(ln[2:])[:168])
    return out[:keep]


# GENERATE-FALLBACK (engine 11-24 02:1xZ, measured on the hold): with no candidate left the hold named 'run the retro'
# at every stop, also 15 minutes after a retro was run and logged (retro.jsonl 01:5xZ), so the ask carried no work. A
# retro younger than RETRO_FRESH_H is done; the fallback then names the unmet SuperLeader criteria that have a lever now
# (a '*corrections' criterion is a 7-day window of the admin's corrections: no lever this minute).
RETRO_FRESH_H = 12


QUIET = 'QUIET'                 # generator_step: nothing uncovered is left; the stop passes
FOCUS_NEXT = ('FOCUS %s: no %s row is takeable and the focus is not passed - make its next piece now: the newest '
              'failure of any agent as an exam case (tools/kit_exam_cases.json, red first), the next OWED item '
              '(hooks/owed.py list), a finding of the last audit or review fixed at source, or a row of the focus for an '
              'idle seat')


def criteria_levers(path=SUPERLEADER, keep=3, owned=None):
    """the unmet criteria other than the correction windows -> ['criterion <name>: <why>']. CRITERIA-OWNED (engine 11-25
    06:3xZ: the hold offered indicator_flow, ships_hold_forward and cheap_subagents twice running though an open improve
    line named all three and why each waits): a criterion an open line or another seat's row names is owned, like a meter"""
    owned = set(owned or ())
    try:
        with open(path, encoding='utf-8') as f:
            d = json.load(f)
        # TODAY-READING (the admin 11-26): the lever is what fails TODAY; a criterion whose today reading passes is only
        # proving its week and has no fault to fix, so the hold names the ones failing today
        return ['criterion %s: %s' % (c.get('name'), str(c.get('why') or '')[:120]) for c in d.get('criteria') or []
                if not c.get('today', c.get('met')) and not str(c.get('name') or '').endswith('corrections')
                and c.get('name') not in owned][:keep]
    except (OSError, ValueError, TypeError, AttributeError):
        return []


def retro_age():
    """hours since the newest retro (tools/skill_use.retro_age_h), None unread"""
    try:
        import skill_use
        return skill_use.retro_age_h()
    except Exception:                                   # noqa: BLE001 - an unread age never holds a stop
        return None


def retro_today(path=None, now=None):
    """RETRO-DAY-FRESH: True when the newest retro falls on today's UTC day - the day rule of the SuperLeader's retro_daily part
    (superleader.c_retro); an unread log answers True, so an unreadable file never holds a stop"""
    now = time.time() if now is None else now
    try:
        if path is None:
            import skill_use
            path = skill_use.RETRO_LOG
        last = None
        with open(path, encoding='utf-8') as f:
            for ln in f.read().splitlines()[-50:]:
                try:
                    d = json.loads(ln)
                except ValueError:
                    continue
                if isinstance(d, dict) and d.get('t'):
                    last = max(last or 0, float(d['t']))
    except Exception:                                   # noqa: BLE001
        return True
    if last is None:
        return True        # AUDIT-FIX (t_261206063700c13d19 #6): an empty log is an unread log (the docstring rule above)
    return time.strftime('%Y-%m-%d', time.gmtime(last)) == time.strftime('%Y-%m-%d', time.gmtime(now))


# the GENERATE step's own words before its candidates; QUALITY-FIRST says them as one step of its method (HOLD-QUALITY)
GEN_TAKE, GEN_TAKE_Q = 'and take it now: ', 'and take one honest QUALITY-FIRST step now: '


def generator_step(reading=None, corrections=CORRECTIONS, owned=None, age=None, levers=None, today=None):
    """the hold's last fallback: never 'nothing to do' - one IMPROVE_QUEUE line made from the candidates, then taken"""
    cs = candidates(reading, corrections, owned=owned)
    if not cs:
        a = retro_age() if age is None else age
        on_day = retro_today() if today is None else today   # RETRO-DAY-FRESH: young AND on today's UTC day (retro_daily)
        if a is not None and a < RETRO_FRESH_H and on_day:   # GENERATE-FALLBACK: a fresh retro is done; name a lever instead
            cs = criteria_levers(owned=owned) if levers is None else levers
            if not cs:
                # CRITERIA-OWNED: every meter, criterion and line is owned or waits with its reason, and the retro is
                # fresh - a hold now could only re-offer covered work (a paid turn each); the stop passes, and the
                # half-hourly SUPERLEADER-WAKE and any new red, row or DM bring engine back
                return QUIET
    return (('GENERATE: every backlog and improve line waits%s, so add ONE line to plans/IMPROVE_QUEUE.md from these (what '
             'is still wrong, how to measure it, what done means) ' + GEN_TAKE + '%s')
            % (' and every red has an owner' if owned and not any(c.startswith('vitals') for c in cs) else '',
               ' | '.join('(%d) %s' % (i, c) for i, c in enumerate(cs, 1)) if cs else
               '(1) run the retro skill\'s candidate scan over today\'s work'))


def next_work(path=BACKLOG, improve=IMPROVE, reading=None, corrections=CORRECTIONS, rows=None, burn=None):
    """IMPROVE-QUEUE (engine 11-23 01:3xZ, the admin: "did you resarch and study everything possible ... or you lieing to
    the systems and hook to allow you to sleep?"): when every backlog line waits, the hold named only 'write the next
    line' and engine answered "nothing takeable" and stopped, with studies, harness features and audits untouched. The
    first unchecked line of the standing improvement queue is the next work then. HOLD-NEVER-EMPTY: when both wait, the
    generator step (concrete candidates), never None."""
    got = backlog_next(path)
    if got:
        return quality_first(got)
    imp = backlog_next(improve)
    if imp:
        return quality_first('IMPROVE: ' + imp)
    # BURN-FAST-QUIET (engine 12-04 01:48Z, row t_2612040148207d5f64): with the burn meter at FAST (the shared Claude account would
    # run out before its reset; 12-04 01:35Z: 88-90 % used, cap ~02:20Z, site asked every lead for no new launches) the
    # GENERATE ask made a new turn at every stop - each one spending the account it warned about. Under FAST the stop passes;
    # rows that wait still hold. burn: the meter's reading (read_burn()), given only by the live callers, so tests stay pure.
    if burn and str(burn.get('verdict') or '').startswith('FAST'):
        return QUIET
    return quality_first(generator_step(reading if reading is not None else vitals_reading(), corrections,
                                        owned=owned_meters((path, improve), rows)))


# QUALITY-FIRST (the admin 11-27 ~7:1x AM local: "quality IS THE MOST IMPORTENT!! time isnt importent!! ... no one rush
# you, no one block you"). The night before, this hold said 'next: MAP-REDESIGN ... Take it now' at every stop, and engine
# built and landed a Map and a fleet within the hour that the admin rated -10/10 ("why you broke the amazing beautiful
# live for this ugly thing"). A visual item is never 'take it now, land it': the hold names the quality method with it.
# One honest step of that method satisfies a stop - a reference study, a variant, a side-by-side still - never a landing.
# WORDS (engine 11-27 7:3x AM local, measured on the hold's first live text): 'still' and 'concept' are everyday words -
# the admin's 2:22 AM "your master goal still far" got the visual method. Only words that name a look stay.
# LOOK-CASE (engine 12-03 15:3xZ): 'look' is a study word too ('one look per read', 'an unseen look'): the FAMILY-HUNT line got
# the visual method at a stop. Only the upper-case tag LOOK (a row's LOOK-... name) names a look; the rest stay any case.
VISUAL_RX = re.compile(r'\b(MAP-REDESIGN|MAP-C|FLEET-WOW|HERO|(?-i:LOOK)|VISUAL|three\.js|beauty|beautiful|ugly)\b', re.I)
QUALITY_STEP = (' || QUALITY-FIRST (the admin: "quality is the most important, time is not, no one rushes you"): this is '
                'visual work, so it is never rushed and never landed this stop. Study real references first; build several '
                'variants that EXTEND the live behind a switch (the live stays the default); put each beside the live as it '
                'stands at 1707x960; send the pair to site to fail hard; land only on the admin\'s yes. One honest step of '
                'that method is this stop\'s work')
# HOLD-QUALITY (engine 11-28, measured on master 70515836): the method never reached the hold's words. decide() cut the
# joined next text at NEXT_MAX, so 'MAP-REDESIGN - concept C ...' was held as '... this is visua. Take it now' - the
# method gone and the 11-27 words back (the verifier's 67c22cb6 finding, 'MAP-REDESIGN: Take it now', was still true).
# Now only the body is cut and the method is kept whole; the hold's OWN words for visual work (the GENERATE step's and
# the close line's) name one step of the method, never 'take it now'. A quoted line (a backlog line, a row title, the
# admin's correction) is quoted as written.


def quality_first(text):
    """QUALITY-FIRST: the hold's next text, with the quality method added when it names visual work, and a GENERATE
    step's own 'and take it now:' said as one step of the method (pure)"""
    if not text or not VISUAL_RX.search(text) or QUALITY_STEP in text:
        return text
    if text.startswith('GENERATE:'):
        text = text.replace(GEN_TAKE, GEN_TAKE_Q, 1)  # the step's own words, before its candidates - never a quoted line
    return text + QUALITY_STEP


def hold_next(nx):
    """the next text as the hold shows it (pure): the body cut to NEXT_MAX (a GENERATE step to NEXT_MAX_GEN), and the
    QUALITY-FIRST method kept whole after it - never cut with the body (HOLD-QUALITY)"""
    q = quality_first(nx)
    body = q.replace(QUALITY_STEP, '')
    body = body[:NEXT_MAX_GEN if body.startswith('GENERATE:') else NEXT_MAX]
    return body + QUALITY_STEP if QUALITY_STEP in q else body


LANDING_RX = re.compile(r'\blanding\s+(?:[A-Z][A-Z0-9-]*\s+)?([0-9a-f]{7,40})\b')


def _sha_on_master(sha, repo=os.path.join(os.path.expanduser('~'), 'Desktop', 'bull4life_engine_v9')):
    """True when origin/master holds `sha` (git merge-base --is-ancestor); False on any doubt"""
    try:
        r = subprocess.run(['git', '-C', repo, 'merge-base', '--is-ancestor', sha, 'origin/master'],
                           capture_output=True, timeout=15)
        return r.returncode == 0
    except (OSError, TypeError, subprocess.SubprocessError):   # AUDIT-FIX (t_261206063700c13d19 #7): a missing sha (None) is False, never a raise
        return False


ROW_ID_RX = re.compile(r'\bt_[0-9a-f]{18}\b')
# ADMIN-WAIT: a wait on the admin's yes, answer, decision or approval; and the hard lines that stay his (Rule 0.1 / section 3:
# money, a key or an account, a sign-in, a public post, the live bot, and what only his hands can do)
ADMIN_ASK_RX = re.compile(r"\bWAITS\b[^:]{0,40}?\b(?:the\s+)?admin(?:'s)?\s+(?:yes|answer|reply|decision|approval|ok|go-ahead)\b", re.I)
ADMIN_HARD_RX = re.compile(r'\b(?:money|pay|paid|purchase|credit|key|keys|account|sign-in|sign in|login|log in|public|'
                           r'live bot|hand|hands|plug|charger|drive)\b', re.I)


def _rows_done(ids):
    """True when every row id is done (or void) on the board snapshot; False when one is open or unread (pure read of
    the 60 s snapshot, never a hub call from a stop hook)"""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import board_snapshot as BS
        st = {str(r.get('id')): str(r.get('status') or '') for r in BS.rows(statuses=None, lane=None, max_age_s=900,
                                                                            fallback=lambda: [])}
    except Exception:                                   # noqa: BLE001 - an unread board keeps the line waiting
        return False
    return bool(ids) and all(st.get(i) in ('done', 'void') for i in ids)


WAITS_PAREN_RX = re.compile(r'\bWAITS\s*\(')


def _waits_head(body):
    """WAITS-HEAD-PAREN (row t_261203073124801e8f, engine 12-03 2:3x AM local, measured): the head is the text before
    the first colon that is not between two digits (HEAD-CLOCK), EXCEPT when that colon falls inside a `WAITS (...)`
    clause - engine writes most waits as 'WAITS (machine: ...)' or 'WAITS (clock: ...)', so the old cut at
    'machine:'/'clock:' dropped every row inside and PROC-MERGE sat a day after both its rows were done. Then the head
    runs to the clause's matching ')' (nested parentheses counted), or to the end of the line when it never closes: a
    plan line must never raise the hold."""
    cut = re.split(r'(?<!\d):|:(?!\d)', body, maxsplit=1)[0]
    if len(cut) == len(body):
        return cut                                   # no colon ended it: the whole line is the head already
    m = None
    for g in WAITS_PAREN_RX.finditer(body[:len(cut)]):
        m = g                                        # the last 'WAITS (' before the cut is the clause the cut is in
    if m is None:
        return cut
    depth = 0
    for ch in body[m.end() - 1:len(cut)]:
        depth += 1 if ch == '(' else (-1 if ch == ')' else 0)
    if depth <= 0:
        return cut                                   # the clause closed before the cut: today's head is right
    depth = 0
    for i in range(m.end() - 1, len(body)):
        depth += 1 if body[i] == '(' else (-1 if body[i] == ')' else 0)
        if depth == 0:
            return body[:i + 1]
    return body                                      # never closes: the whole line is the head, never an exception


def waits_arrived(paths=None, landed=None, rows_done=None):
    """WAITS-ARRIVED (engine 12-01 ~1:5x PM local, measured): [(plan file name, line head)] of EVERY unchecked WAITS line
    whose head's waits have all arrived (each row it names closed, each landing on master) - the same rule as
    backlog_next, which hands out one a stop. 9 such lines sat at once at 1:4x PM (7 closed, 2 moved on to their next
    event), surfaced one hold at a time over the day; lead_queue now lists them all each wake"""
    landed = landed or _sha_on_master
    rows_done = rows_done or _rows_done
    out = []
    for path in paths or (BACKLOG, IMPROVE):
        try:
            with open(path, encoding='utf-8') as f:
                lines = f.read().splitlines()
        except OSError:
            continue
        for ln in lines:
            if not ln.startswith('- [ ] '):
                continue
            body = ln[6:].strip()
            head = _waits_head(body)
            if 'WAITS' not in head:
                continue
            shas = [g.group(1) for g in LANDING_RX.finditer(head)]
            ids = ROW_ID_RX.findall(head)
            if not (shas or ids):
                continue
            if (not shas or all(landed(s) for s in shas)) and (not ids or rows_done(ids)):
                out.append((os.path.basename(path), head[:140]))
    return out


def backlog_next(path=BACKLOG, landed=None, rows_done=None):
    """the first unchecked '- [ ]' line of the SuperLeader backlog that is not marked waiting, or None. BACKLOG-WAITS
    (engine 11-22 12:5xZ): a line whose head (its name, before the first ':') says 'WAITS' waits on a trigger, a date
    or another's build, as a row's WAITS note does; the hold named WINNER-VARIANTS 'WAITS (machine event...)' as work.
    LANDED-WAITS (engine 11-23 02:0xZ, measured): a WAITS line whose head waits on 'landing <sha>' is work again once
    master holds that sha - 5 such lines sat as waits hours after their commits landed (closed by hand 11-23)."""
    # ROW-WAITS (engine 11-28 8:0x PM local, retro): 'AWCC-MONITOR - WAITS ON altair AWCC-RESEARCH t_261128215459d0a64b'
    # stayed a wait 3 h 4 min after that row landed (22:01Z -> acted 01:05Z) - the admin's yes sat unacted. A WAITS line
    # whose head names rows is work again once every row it names is done.
    landed = landed or _sha_on_master
    rows_done = rows_done or _rows_done
    try:
        with open(path, encoding='utf-8') as f:
            for ln in f:
                if ln.startswith('- [ ] '):
                    body = ln[6:].strip()
                    # HEAD-CLOCK (engine 11-26 12:4x PM local, measured): 'FORWARD-DAILY-RELEASE - LANDED 11:43 AM ...; WAITS
                    # (machine ...):' was offered as work every stop - the head ended at the clock's colon, before WAITS.
                    # A colon between two digits (a clock) never ends the head.
                    head = _waits_head(body)
                    if 'WAITS' in head and ADMIN_ASK_RX.search(head) and not ADMIN_HARD_RX.search(head):
                        # ADMIN-WAIT (retro 12-02 ~4:4x AM local: ~13 of the admin's 124 corrections since 11-25 were engine
                        # parking a decision on him, e.g. 12-01 08:01 AM "PARKED UNTIL YOU SAY YES HERE ... BOTTLE NECK";
                        # that night engine wrote 'THE-FIBER - WAITS ON the admin's yes for step (1)' and the ASK-GUARD
                        # caught only the prose): a plan line that waits on his yes / answer / decision for anything
                        # outside the hard lines is engine's own work
                        return 'ADMIN-WAIT (a decision that is engine\'s, not the admin\'s: decide it, write DECIDED): ' + body
                    if 'WAITS' in head:
                        # ROW-WAITS-2 (CODEX-VERIFY 01:08Z on d2ffdc0a): a line that waits on a landing AND rows is work only
                        # when both are met - 'WAITS ON landing 603c91ed and t_x' was released by the landing alone.
                        # (The other finding, row ids after the head's colon, is decided by name: the head names the waits,
                        # the body's ids are description; ignoring them errs on the safe side, the line keeps waiting.)
                        # ROW-WAITS-3 (CODEX-VERIFY 02:01Z on ec77f41e): EVERY landing the head names must be on master -
                        # 'WAITS ON landing 603c91ed and landing 12345678' was released by the first alone.
                        shas = [g.group(1) for g in LANDING_RX.finditer(head)]
                        ids = ROW_ID_RX.findall(head)
                        land_ok = bool(shas) and all(landed(s) for s in shas)
                        rows_ok = bool(ids) and rows_done(ids)
                        if (shas or ids) and (land_ok or not shas) and (rows_ok or not ids):
                            if shas and not ids:
                                return 'LANDED-WAIT (its landing %s is on master): %s' % (
                                    ', '.join(s[:8] for s in shas), body)
                            return 'ROW-WAIT DONE (%s%s %s done): %s' % (
                                ''.join('landing %s and ' % s[:8] for s in shas), ', '.join(ids),
                                'is' if len(ids) == 1 and not shas else 'are', body)
                        continue
                    return body
    except OSError:
        pass
    return None


def goal_state(path=SUPERLEADER):
    """(met, of, declared) from the superleader job's record; None when unreadable"""
    try:
        with open(path, encoding='utf-8') as f:
            d = json.load(f)
        return int(d['met']), int(d['of']), bool(d.get('declare'))
    except (OSError, ValueError, KeyError, TypeError):
        return None


# BURN-IDLE-HOLD (engine 12-03, row t_26120308455862e61e; the admin ~3:4x AM local: "you failing the super leader goal because you
# sitting in idle"). Measured then (tools/burn_modes.py): the shared Claude account (engine, engine_helper, engine_helper2,
# engine_standin, site) had used 45 % of the week with 18.3 h to its reset, and engine answered four 10-minute wakes with "waits
# on the nightly reds / the judge" while three seats sat IDLE in lead_queue. IDLE-WORDS passed those turns: it only checks that
# the closing words name what runs, what waits and the next item. A rule in the playbook ("FULL NO-IDLE") did not hold under
# pressure, so this is the check: when the week is UNDER PACE and the turn being stopped started no work, hold ONCE.
# The reading is the burn meter's own last line (burn_pace.jsonl, written every 600 s by the job host's burn_modes step): its
# verdict is burn_modes' decision (SLOW = the burn is under 0.7 of the target), never a second pace formula here, and a call to
# burn_modes itself (minutes under load) is never made from a hook with a 30 s kill. A missing, unparseable or stale reading
# never holds (a missing meter never blocks).
# CAP-LOOSEN 12-10 (the admin: stop capping yourself; audit t_261210083304f3b1de): BURN-IDLE is a NUDGE line on a hold,
# never a hold by itself; the BURN_* numbers below only decide when the line is written.
BURN_LOG = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'burn_pace.jsonl')
BURN_FRESH_S = 30 * 60          # the meter writes every 600 s; a reading older than three writes is not read
BURN_MIN_UNUSED = 20.0          # the floor: under 20 % of the week unused there is nothing to push
BURN_MAX_H = 36.0               # ... and the reset is over 36 h away: the week has time
BURN_TAIL_BYTES = 256 * 1024    # the log is 700 KB and grows; its newest lines are the tail
WORK_TOOLS = ('Agent', 'Workflow', 'Task')
# a tool call that STARTS work: a row filed or routed, a commit, a READY post or a land, a study through the run gate
WORK_RX = re.compile(r"create_task|route_row|\bgit(?:\.exe)?\b[^\n\"]{0,60}\bcommit\b|ready_post|\bland\.py|b4l_run")


def read_burn(path=None, now=None, lead=None):
    """the engine account's newest fresh reading from the burn meter's log: {used, unused, hours, need, now, verdict, age_s},
    or None when there is none, it is stale, or it does not parse (a missing meter never blocks). BURN-FANOUT-HOLD (12-10):
    the reader lives in burn_fanout.py (the door's nudge reads it too, without compiling this file); BURN_LOG and LEAD stay
    here so --as moves them"""
    return _BF.read_burn(path or BURN_LOG, now=now, lead=lead or LEAD, fresh_s=BURN_FRESH_S, tail_bytes=BURN_TAIL_BYTES)


def turn_started_work(transcript_path, max_bytes=3 * 2 ** 20, serial=True):
    """True when a tool call this turn (after the last human message) started work: an Agent/Workflow/Task call, or (serial,
    the default) a call that filed or routed a row, committed, posted a READY or landed, or ran a study through the run gate.
    serial=False counts only the Agent/Workflow/Task calls (BURN-FANOUT-HOLD: a fan-out, the virtual Agent lines a REPL
    launch writes included). A transcript that cannot be read answers True: an unreadable turn is never held on a guess"""
    try:
        with open(transcript_path, 'rb') as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - max_bytes))
            lines = f.read().decode('utf-8', 'replace').splitlines()
    except (OSError, TypeError):
        return True
    worked = False
    for ln in lines:
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        msg = d.get('message') if isinstance(d, dict) else None
        if not isinstance(msg, dict):
            continue
        c = msg.get('content')
        if d.get('type') == 'user':
            if d.get('isMeta'):
                continue
            if isinstance(c, str) or (isinstance(c, list) and any(isinstance(b, dict) and b.get('type') == 'text' for b in c)
                                      and not any(isinstance(b, dict) and b.get('type') == 'tool_result' for b in c)):
                worked = False                         # a human message (a wake included) starts a new turn
        elif d.get('type') == 'assistant' and isinstance(c, list):
            for b in c:
                if isinstance(b, dict) and b.get('type') == 'tool_use':
                    if str(b.get('name') or '') in WORK_TOOLS or (serial and WORK_RX.search(json.dumps(b.get('input') or {}))):
                        worked = True
    return worked


# BURN-FANOUT-HOLD (engine 12-10, row t_261210054915028353; the admin 12-10 05:43Z: "you ignore the burn meter and make
# yourself weak and slow ... you are the bottle neck", the second correction of this fault after 12-03). Measured that night:
# engine worked serially ~5 h (commits, lands, one row at a time) with ZERO sub-agents while the meter read SLOW (the engine
# account 0.47 %/h of 2.77 needed at 05:44Z), and this hold passed every turn: a commit or a create_task counted as work
# (WORK_RX). One seat's serial work cannot spend the week; more hands can. So under SLOW a turn passes only when it launched
# an Agent or Workflow call, or a sub-agent launched earlier still runs (burn_fanout.subagents_running reads the transcript).
def burn_idle(event, now=None, reading=None, worked=None):
    """the BURN-IDLE hold text, or None: the account is under pace (the meter's SLOW), at least BURN_MIN_UNUSED % of the week is
    unused, the reset is under BURN_MAX_H away, and this turn started no work. Never on a stop that was already held this turn
    (stop_hook_active: one hold, as every hold of this hook)."""
    if (event or {}).get('stop_hook_active'):
        return None
    r = reading if reading is not None else read_burn(now=now)
    if not r or not r['verdict'].startswith('SLOW') or r['unused'] < BURN_MIN_UNUSED or r['hours'] >= BURN_MAX_H:
        return None
    if worked is None:
        # BURN-FANOUT-HOLD: under SLOW only a fan-out passes - an Agent/Workflow launch this turn, or a sub-agent still running
        path = (event or {}).get('transcript_path')
        worked = turn_started_work(path, serial=False) or bool(_BF.subagents_running(path))
    if worked:
        return None
    return ('BURN-IDLE (the admin 12-03: "you failing the super leader goal because you sitting in idle"; 12-10: "you ignore the '
            'burn meter and make yourself weak and slow"): %.0f %% of the week unused, %.1f h to reset (needs %.2f %%/h%s). No '
            'sub-agent was launched this turn and none is running: under SLOW, serial work (a commit, a land, a row) does not '
            'spend the week. Fan out now: Agent or Workflow calls on gain rows (a PROBLEM row, a red meter, a strategy '
            'candidate), and rows for the idle seats beside them (python -X utf8 -B tools/lead_queue.py names them); waiting on '
            'a job is not work while the week has room. A nudge, never a hold (CAP-LOOSEN 12-10)'
            % (r['unused'], r['hours'], r['need'], '' if r.get('now') is None else ', now %.2f' % r['now']))


ROUND_FILE = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'round.json')
# CAP-LOOSEN 12-10 (the admin: stop capping yourself; audit t_261210083304f3b1de): GRILL_DEBT_MAX (2) is gone - the debt
# is an information line on a hold (its count and the command that clears it), never a hold by itself.


def grill_debt(path=ROUND_FILE):
    """GRILL-DEBT (forge 11-22 13:4xZ, measured: round 35's start line carried 'auto after a 30-min grill' FIVE deep): how
    many rounds in a row opened without a written --why, counted from the open round's own why (each auto round wraps
    the last). The grill is the loop's only improvement channel; a round never refuses to open (no lock holds work), and
    since CAP-LOOSEN 12-10 the debt is a line on the lead's hold, never a hold. 0 when round.json does not read."""
    try:
        why = str(json.load(open(path, encoding='utf-8')).get('why') or '')
    except (OSError, ValueError, AttributeError):   # a non-dict round file does not read either
        return 0
    return why.count('auto after a')


def round_grill(path=ROUND_FILE):
    """ROUND-IN-GRILL (engine 11-23 7:2x PM local, measured: round 49 sat in GRILL until engine ran `round.py next` at
    00:11Z, and the phones read 0 of 15 at 00:02Z): the round number and since-when when the round is in its grill now, else
    None. The grill waits on the lead's --why; GRILL-DEBT only counts rounds that already auto-opened."""
    try:
        d = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return None
    if str(d.get('state')) != 'grill':
        return None
    return int(d.get('round') or 0), str(d.get('grill_at') or d.get('started') or '')


# OWN-WAITS-RED (engine 12-01 ~7:3x PM local, measured): the hold's own text says "take it now, or write on its row why it
# waits", but only a row held by ANOTHER agent handed a red off. engine's VITALS-RED gpu_duty row t_261202001621df5554
# waited on the hour mean rolling off a fix that had landed (b71a6af3; 23.3 % measured live), and the hold named the red at
# every stop. A lead's own open row titled 'VITALS-RED <meter>' whose newest note is a WAITS note hands the red for
# OWN_WAIT_RED_S after that note: a longer wait needs a fresh WAITS note with a new reading, so a stale wait never hides it.
OWN_WAIT_RED_S = 2 * 3600


def _note_t(at):
    # AUDIT-FIX (t_261206063700c13d19, _note_t): hub stamps are UTC ('Z'); read the wall as UTC (calendar.timegm,
    # like actionable_reds/still_red), never as local time - mktime is off by an hour under DST on such hosts
    import calendar
    try:
        return float(calendar.timegm(time.strptime(str(at)[:19], '%Y-%m-%dT%H:%M:%S')))
    except (TypeError, ValueError):
        return 0.0


def own_wait_red(t, now=None):
    """OWN-WAITS-RED: the meter a lead's own open 'VITALS-RED <meter>' row waits on, from a WAITS note under
    OWN_WAIT_RED_S old -> the meter name, else None"""
    if str(t.get('status') or '') not in ('todo', 'claimed', 'running', 'blocked'):
        return None
    if str(t.get('assignee') or LEAD) != LEAD:
        return None
    m = re.search(r'\bVITALS-RED\s+(\w+)', str(t.get('title') or ''))
    if not m or m.group(1) not in ACTIONABLE:
        return None
    notes = [n for n in (t.get('notes') or []) if isinstance(n, dict)
             and not str(n.get('note') or '').lstrip().startswith(MACHINE_NOTES) and not evidence_only(n.get('note'))]
    if not notes:
        return None
    newest = max(notes, key=lambda n: str(n.get('at') or ''))
    now = time.time() if now is None else now
    if not waits(newest.get('note')) or now - _note_t(newest.get('at')) > OWN_WAIT_RED_S:
        return None
    return m.group(1)


def handed_reds(rows, now=None):
    """HANDED-REDS (engine 11-22 21:1xZ, measured): the vitals reds another agent holds a row for. engine handed gpu_duty
    to forge as CARD-IDLE-PHASE (t_2611222108313e5fe3, forge claimed it 21:08Z) and the hold still named the red at every
    stop, since a meter stays red until the fix lands AND the next hour reads healthy. A red is handed when an open row
    held or routed to another agent names the meter (title or any note); it comes back by itself when that row closes."""
    out = set()
    for t in rows or []:
        own = own_wait_red(t, now)
        if own:
            out.add(own)
            continue
        if str(t.get('status') or '') not in ('todo', 'claimed', 'running'):
            continue
        who = str(t.get('assignee') or '') or str(routed_to(t) or '')
        if not who or who == LEAD:
            continue
        text = str(t.get('title') or '') + ' ' + ' '.join(str((n or {}).get('note') or '') for n in t.get('notes') or []
                                                         if isinstance(n, dict))
        # 'vitals <meter>' only: a bare word is too loose (a helper's row about the stream named 'broadcast' in prose)
        # 'VITALS-RED <meter>' too: the rows the reds file themselves carry that title (11-23: forge's gpu_duty row
        # t_2611231703254fa7b5 held the red, briefed and routed, and the hold still named it at every stop)
        out |= {name for name in ACTIONABLE if re.search(r'\bvitals(?:-red)?\s+%s\b' % re.escape(name), text, re.I)}
    return out


# LIVE-RECHECK (engine 11-23 22:4xZ): the vitals job writes once an hour, so a red that cleared held every stop until the
# next reading - phone_seats read 1 of 10 at 22:02Z and held three stops while live reads said 15/15 (22:23Z) and 14/15
# (22:46Z). A red in a reading older than RECHECK_AFTER_S is read again live, that meter alone; it holds only if the live
# reading is RED too, or cannot be read (an unreadable meter never lets a red through).
RECHECK_AFTER_S = 15 * 60
LIVE_LINE = r'^\s*(GREEN|AMBER|RED|BLIND)\s+%s\b'


def live_state(name, run=None):
    """one meter read live (tools/vitals.py --only <name>) -> 'GREEN' / 'AMBER' / 'RED' / 'BLIND', or None unread"""
    run = run or (lambda argv: subprocess.run(argv, capture_output=True, text=True, encoding='utf-8', errors='replace',
                                              timeout=90).stdout)
    try:
        out = run([sys.executable, '-X', 'utf8', '-B', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vitals.py'),
                   '--only', name])
    except (OSError, subprocess.SubprocessError):
        return None
    m = re.search(LIVE_LINE % re.escape(name), str(out or ''), re.M)
    return m.group(1) if m else None


def still_red(reds, reading, now, live):
    """the reds that still hold: all of them when the reading is fresh or no live reader is given; else each read again.
    A live state file under STATE_FRESH_S (10 min) old that names the meter answers it with no vitals run
    (HOLD-STALE-RED: a stale red no longer holds while the live file already reads GREEN). A stale or absent file
    falls back to live_state(). A meter the live read could not read (BLIND, or None when the run failed) still holds."""
    import calendar
    if not live or not reds:
        return reds
    try:
        age = now - calendar.timegm(time.strptime(str((reading or {}).get('at')), '%Y-%m-%dT%H:%M:%SZ'))
    except ValueError:
        return reds
    if age <= RECHECK_AFTER_S:
        return reds
    meters = _fresh_live_reds(now)          # {name: state} or {} when the file is stale or absent
    out = []
    for n, w in reds:
        st = meters.get(n)
        if st is None:                      # the file does not name this meter: a vitals run is needed
            st = live(n)
        # HOLD-STALE-RED-BLIND (PHONE-REVIEW t_261202083720c72571 14:52Z, quoted `st in (None, 'RED')`): BLIND is the
        # live read's "could not read this meter", the same let-go BLIND would be on the unfixed code - an unreadable
        # meter never lets a red through (the module's own LIVE-RECHECK doctrine), and the reader can return it.
        if st in (None, 'RED', 'BLIND'):    # RED or unreadable (None, BLIND) still holds; GREEN or AMBER lets go
            out.append((n, w))
    return out


# HOOK-BUDGET (engine 11-29, PROBLEM correction:idle t_2611290143514051b6, measured on engine's own transcripts): this
# hook runs under the harness's 30 s Stop timeout (~/.claude-engine/settings.json), and 147 of 870 stops since 11-22 ran
# past it ("timedOut": true, ~30 200 ms). A cancelled hook lets the stop through UNHELD: on 11-28 the hold held engine at
# 17:57:29Z, engine did that work, its next stop was cancelled at 18:00:39Z after 30 241 ms, and the admin asked "why are
# you idle?" at 18:02:10Z. The slow reads are the hub's (board_rows: 5 lists and up to 12 full reads, read_reviews: one
# read per review, each cc.Hub.call up to 3 tries x 15 s) and the live recheck of an old red (vitals.py takes no --only:
# every run reads all 39 meters, ~10.5 s). Now the local files are read first and each slow read gets only what is left
# of HOOK_BUDGET_S, so the hook always answers before the kill; a read the budget cut is named in the hold.
HOOK_BUDGET_S = 22.0          # under the 30 s kill: Python's start, decide() and the answer fit in the rest
HUB_MIN_S = 1.0               # a hub call starts only with this much left (one try, its timeout what is left)
LIVE_MIN_S = 12.0             # a vitals run takes ~10.5 s: started with less, it could only time out
CUT = object()                # what a bounded read answers when the budget ran out before it (no call made)


class Budget:
    """HOOK-BUDGET: the hook's own clock; `cut` names every read it skipped for lack of time"""

    def __init__(self, total=None, clock=time.monotonic):
        self.clock = clock
        self.end = clock() + (HOOK_BUDGET_S if total is None else total)
        self.cut = []

    def left(self):
        return self.end - self.clock()

    def room(self, need, what):
        """True when `need` seconds are left; else `what` is recorded as cut"""
        if self.left() >= need:
            return True
        if what not in self.cut:
            self.cut.append(what)
        return False


def _bounded_get(h, budget, what):
    """h.call, or with a budget: one try whose timeout is what is left, and CUT (no call) once under HUB_MIN_S is left"""
    if budget is None:
        return h.call

    def get(path):
        if not budget.room(HUB_MIN_S, what):
            return CUT
        return h.call(path, tries=1, timeout=max(0.5, min(15.0, budget.left())))
    return get


def bounded_live(budget, runner=None):
    """live_state within the budget. vitals.py ignores --only (each run prints every meter), so ONE run answers every
    red; with under LIVE_MIN_S left no run starts and the meter is unread (None: its red still holds, LIVE-RECHECK)"""
    memo = {}
    runner = runner or subprocess.run

    def run(argv):
        if 'out' not in memo:
            memo['out'] = runner(argv, capture_output=True, text=True, encoding='utf-8', errors='replace',
                                 timeout=max(1.0, budget.left())).stdout
        return memo['out']

    def live(name):
        if 'out' not in memo and not budget.room(LIVE_MIN_S, 'the live vitals'):
            return None
        return live_state(name, run=run)
    return live


# HOOK-WATCHDOG (engine 11-29, after HOOK-BUDGET): the budget bounds each read by the timeout it hands the call, but a call
# can overrun its own timeout - name resolution is not under the socket timeout, a server that drips bytes restarts it at
# every read, and on Windows a vitals child whose pipe stays open holds subprocess.run past its timeout - and then the
# harness's 30 s kill still lets the stop through unheld. A hard watchdog fires at HOOK_BUDGET_S: it says the best answer
# decided so far (from the local reads, then with the board, then with the reviews too) or nothing (the stop goes
# through), and ends the process with os._exit(0), whatever thread is stuck. The reads get WATCHDOG_MARGIN less of the
# budget, so on a slow hub that keeps its timeouts the main path still answers first, with all it read.
WATCHDOG_MARGIN = 0.1         # the share of HOOK_BUDGET_S the reads leave to decide() and the answer, before the dog
HARD_EXIT = os._exit          # the dog's exit; a test that runs main() inside its own runner patches it


def answer(why, out=None, state=None):
    """the Stop hook's answer: a hold is recorded (STATE: the next stop's progress check) and printed; None prints
    nothing, which lets the stop through"""
    if not why:
        return
    try:
        with open(state or STATE, 'w', encoding='utf-8') as f:
            json.dump({'last_hold': time.time()}, f)
    except OSError:
        pass
    print(json.dumps({'decision': 'block', 'reason': why}), file=out or sys.stdout, flush=True)


class Watchdog:
    """HOOK-WATCHDOG: the hook's one answer, said once - by main() when it finishes, or at `seconds` by the timer, which
    then ends the process hard (a stuck read cannot hold an os._exit). `why`: the best answer decided so far"""

    def __init__(self, seconds, out=None, state=None, hard_exit=None):
        self.why = None
        self.said = False
        self.lock = threading.Lock()
        self.out, self.state, self.hard_exit = out, state, hard_exit
        self.timer = threading.Timer(seconds, self.fire)
        self.timer.daemon = True                      # never keeps a finished hook alive

    def start(self):
        self.timer.start()
        return self

    def cancel(self):
        self.timer.cancel()

    def say(self, why):
        """answer once: True when this call answered, False when the other side already had"""
        with self.lock:
            if self.said:
                return False
            self.said = True
            answer(why, out=self.out, state=self.state)
            return True

    def fire(self):
        if self.say(self.why):
            (self.hard_exit or HARD_EXIT)(0)


def snapshot_rows():
    """every row of the 60 s board snapshot (a local file, never a hub call); [] when unread or older than 15 min"""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import board_snapshot as BS
        return BS.rows(statuses=None, lane=None, max_age_s=900, fallback=lambda: []) or []
    except Exception:                                   # noqa: BLE001 - an unread snapshot hands nothing
        return []


def handed_reds_all(rows, snapshot=None):
    """HANDED-ANY-LANE (engine 12-01, measured: phone_seats handed to free_engine as t_261201034049d98d70 in lane free_engine
    held every stop - the hook's board read lists only engine's rows and the engine lane's): the reds handed in the hook's
    rows OR in the snapshot's rows. `snapshot`: a reader of rows (None: the hook's rows only); a failed read hands nothing."""
    out = handed_reds(rows)
    if snapshot is not None:
        try:
            out |= handed_reds(snapshot())
        except Exception:                               # noqa: BLE001
            pass
    return out


def decide(event, rows, reading, now=None, text=None, goal=None, nxt=None, progress=None, debt=0, live=None, answers=None,
           grill=None, cut=None, snapshot=None, burn=None):
    """the hook's answer: None (let the stop through) or the block reason.
    `live` (main passes live_state): re-reads a red from an old reading before it is named (LIVE-RECHECK).
    `answers`: review_answers() - the admin's answers on engine's reviews not yet acted on (REVIEW-ANSWERS).
    `cut`: the reads the hook's budget skipped (HOOK-BUDGET), named after a hold so engine knows it is partial.
    `progress` is accepted and unused since CAP-LOOSEN 12-10 (PROGRESS_CALLS is gone: the stop after a hold is free).
    CAP-LOOSEN 12-10 (the admin: stop capping yourself; audit t_261210083304f3b1de): what HOLDS is work (a row, a review answer,
    the round's grill, the goal's next line), ASK-GUARD, SELF-BLOCK, IDLE-WORDS while a row is takeable, and a cut read; the
    meters (vitals reds), the WIP and grill-debt counts, the burn nudge, PHONE-WORK-PROOF and LOCAL-TIME are lines on that
    hold, never a hold by themselves."""
    if (event or {}).get('stop_hook_active'):
        return None                                   # held once: this stop is free (never a loop) - CAP-LOOSEN 12-10
    work = ['REVIEW-ANSWER %s %s: %s at %s - act on it (a row or a change), then python -X utf8 -B tools/lead_hold.py '
            '--acted %s' % (rid, card, verdict or 'answered', at, rid) for rid, card, verdict, at in (answers or [])]
    fz = focus_tag(now)                          # FOCUS-NOW (PHONE-REVIEW 12-09): the rows and the generate gate read one clock
    takeable = takeable_rows(rows, focus=fz)
    work += ['row %s %s' % (i, t) for i, t in takeable]
    held = open_threads(rows, focus=fz)
    info = []
    if held:
        # WIP-NOTE (engine 11-25 04:0xZ, was WIP-CAP's refusal; the admin: "you blocking your self"): the open threads, oldest
        # first - information on the hold; since CAP-LOOSEN 12-10 no count changes what the hold offers
        info.append('WIP-NOTE: %d thread(s) open - the oldest first: %s %s%s'
                    % (len(held), held[0][0], held[0][1],
                       (' (open: %s)' % ', '.join(h[0] for h in held[1:])) if len(held) > 1 else ''))
    now_ = time.time() if now is None else now
    if debt:
        info.append('GRILL-DEBT %d: %d round(s) opened without a --why; read the round (tools/round.py status) and write the '
                    'one change: python -X utf8 -B tools/round.py next --why "<the change>"' % (debt, debt))
    if grill:
        work.insert(0, 'ROUND-GRILL: round %d is in its grill since %s - its loop waits on you: write the one change it made '
                       'and open the next round: python -X utf8 -B tools/round.py next --why "<the change>"' % grill)
    if not work and goal and not goal[2] and nxt != QUIET and fz:
        # FOCUS-NEVER-DRY (the admin 12-09 ~4:5x AM local: "what good reason a superleader have to stop or sleep? ... stop or
        # sleep only if master told him to stop"): KIT-HOLD-FOCUS let the stop through when no row of the focus was takeable,
        # and engine stopped with the kit exam still red. A focus with no takeable row is not an empty day: its next piece
        # is made, never waited for. Off-focus work stays unnamed (KIT-HOLD-FOCUS keeps that part).
        work = [FOCUS_NEXT % (fz, fz)]
    if not work and goal and not goal[2] and nxt != QUIET and not fz:   # KIT-HOLD-FOCUS: no invented work
        # GENERATE-CUT (engine 11-24 01:3xZ, measured on the hold itself): the next text was cut at 160 characters, and a
        # GENERATE step's candidates start after its 170-character preamble, so the hold read '... from these (...) a.' and
        # named nothing to take. A GENERATE step is the whole instruction: it keeps up to NEXT_MAX_GEN characters.
        nx = nxt or 'write the next SL_BACKLOG.md line from the criteria not met'
        work = ['Upkeep checks read %d of %d - next: %s' % (goal[0], goal[1], hold_next(nx))]
    prose = text if text is not None else turn_text((event or {}).get('transcript_path'))
    clocks = utc_clocks(prose)
    asks = admin_asks(prose)
    walls = self_blocks(prose)
    idles = idle_claims(prose)
    parts, notes = [], []
    if burn:                                      # BURN-IDLE: a nudge line on a hold, never a hold (CAP-LOOSEN 12-10)
        notes.append(burn)
    if phone_work_needs_proof(prose, reading, now_):
        notes.append('PHONE-WORK-PROOF: report the number of cards posted and whether phones picked them up. '
                     'Use a fresh phone_seats reading before reporting the fleet back at work')
    if work:
        top = quality_first(work[0])                  # HOLD-QUALITY: a visual top item (a row too) is never 'Take it now'
        parts.append('LEAD-HOLD (SuperLeader part 1; the admin: never idle while work exists): %s%s. %s, or write '
                     'on its row why it waits (a READY, a machine event, another\'s answer)'
                     % (top, (' (+%d more: %s)' % (len(work) - 1, '; '.join(w[:60] for w in work[1:3]))) if len(work) > 1 else '',
                        'Take that step now' if QUALITY_STEP in top else 'Take it now'))
    if clocks:
        notes.append('LOCAL-TIME (the admin: talk in my time zone, UTC-5 with AM/PM): your words this turn give %s - say '
                     'them in local time (%s), or keep each UTC clock with its own local reading right after it'
                     % (', '.join(c for c, _l in clocks[:4]), ', '.join(l for _c, l in clocks[:4])))
    if asks:
        parts.append('ASK-GUARD (the admin 11-22: "you are not allowed to get blocked ... asking master such non important '
                     'things"): your words ask the admin %s - decide it yourself, write DECIDED on the row and do it; only '
                     'money, a key, the live bot, a console sign-in and a public post wait for the admin'
                     % '; '.join('"%s"' % a for a in asks[:3]))
    if idles:
        # IDLE-WORDS holds only while a row is takeable (the main hold's own test, takeable_rows); else it is a line
        (parts if takeable else notes).append(
            'IDLE-WORDS (the admin 11-24 4:30 AM: "i wish it was true \'and nothing is needed from you\' but you are '
            'idle"): your words close the turn as if nothing were left: %s - name what runs, what waits on whom, '
            'and the next item you take' % '; '.join('"%s"' % w for w in idles[:2]))
    if walls:
        parts.append('SELF-BLOCK (the admin 11-23: "nothing block you ... you are not allowed to break the visuals but edit '
                     'info or code you are always allowed"): your words treat an owner as a wall: %s - edit it yourself, '
                     'run its tests, tell its owner in one line; only a file another agent has open right now waits'
                     % '; '.join('"%s"' % w for w in walls[:2]))
    if cut:                                                # AUDIT-FIX +1 (T73): before the empty check - a cut board read makes rows=[] unread, not empty, so a cut alone still holds and says so
        parts.append('HOOK-BUDGET: the hook\'s %g s ran out before it read %s (a slow hub or vitals), so this hold may not '
                     'name all your work - python -X utf8 -B tools/lead_queue.py reads it whole'
                     % (HOOK_BUDGET_S, ' and '.join(cut)))
    if not parts:
        return None                                   # nothing holds: the lines alone never keep the turn (CAP-LOOSEN 12-10)
    # VITALS-LINE (CAP-LOOSEN 12-10): the actionable reds, read only now that a hold is made (a red alone never holds, so a
    # stop with nothing to hold never pays the live recheck); a red handed to another agent's row is left out; a red the
    # lead's own open row names already holds through that row
    gone = handed_reds_all(rows, snapshot=snapshot)       # HANDED-ANY-LANE: the snapshot's rows too, on the live path
    reds = [(n, w) for n, w in still_red(actionable_reds(reading, now), reading, now_, live) if n not in gone]
    if reds:
        info.insert(0, 'VITALS (information, not a hold): %s' % '; '.join('RED %s: %s' % (n, w) for n, w in reds))
    return '; '.join(parts + info + notes) + '. This hold fires once per stop.'


# ASK-GUARD (retro 11-22 17:3xZ, the admin corrected it twice that day): engine asked the admin "may I install Alibaba's
# CLI" and "may I start steps 1, 2 and 4" - decisions that were engine's - and waited on the answers. A sentence of engine's
# prose that asks permission is held once, unless it is about what only the admin may do.
# ASK-I-WORD (engine 12-01 ~9:5x PM local, measured): the pattern is case-blind, so 'may I' matched "`search_pages` may
# inspect the searcher's signature" (may + the i of inspect) and the hold read a sentence about code as an ask of the admin;
# 'should include' and 'shall install' the same. The I is now a whole word.
ASK_RE = re.compile(r"\b(?:may I\b|shall I\b|should I\b|do you want me to|want me to|go-ahead\??|go ahead\?|decisions? for you|"
                    r"(?:need|awaiting|waiting for|with) your (?:ok|okay|yes|go|go-ahead|permission|approval|word)|"
                    r"is that ok\??|ok to proceed\??|"
                    # ASK-DEFER (retro 11-23 19:0xZ): "I'll leave it alone unless you say to delete it" (10:5x AM local, the
                    # stray broadcast) handed the admin a choice inside a task they gave - "a clear sin". A deferral is an ask.
                    r"unless you (?:say|tell me|want|ask)|if you (?:want|prefer|say so|'?d like|would like)|"
                    # ASK-GUARD-BOUNDARY (t_261201110812d49c98, the d16ef5fa review): the hand-over report is "your
                    # call(s) to me" whatever its suffix, its spacing or wherever a paste wraps it, and the same words
                    # asking FOR the call ("your call to me before I land it?") are the ask again, so the exemption stops
                    # at a question mark on its own line. The trailing \b is selfblock's own literal: without it "All
                    # your calls to me ..." and "your callback to me ..." were held HERE and read CLEAN there. Measured:
                    # both the plural and the ask forms were wrong before this line; tools/test_lead_hold_boundary.py.
                    r"let me know (?:if|whether|which)|(?:it'?s |that'?s )?\byour call\b(?!\s+to\s+me\b(?![^\n]*\?))|up to you|"
                    r"(?:tell|ask) me (?:if|whether|to)|(?:I'?ll|I will) (?:leave|keep) it [\w ]{0,20}unless)", re.I)
# ASK-GUARD-MONEY (engine 11-23 02:2xZ, measured): "How much may it spend per day?" - the daily cap of a paid key, money by
# the rules - was flagged as an ask engine should decide; the list knew 'money' and 'pay' but not the words a spending
# question uses. spend, budget, cap per day, credits and a dollar figure count as money too.
# ASK-GUARD-MACHINE (engine 11-24 06:5xZ): "The remaining 17 Dell processes still need your yes" was held as an ask engine
# should decide, while disabling the admin's vendor services is a change to the admin's machine settings, which waits for
# the admin's own word (the admin had approved AWPerformance alone). The machine's own settings count as the admin's.
ADMIN_ONLY_RE = re.compile(r"\b(?:money|payment|pay|credit card|fund|key value|api key|password|sign[- ]?in|log ?in|"
                           r"console|live bot|live configs?|live configuration|the bot's|public post|publish(?:ed)? (?:to|on) (?:the )?public|"
                           r"spend(?:s|ing)?|budget|credits?|daily cap|per day on|"
                           r"vendor|Dell|Alienware|machine(?:'s)? settings?|windows (?:services?|settings?)|startup items?|"
                           r"admin rights|UAC)|\$\d", re.I)


# SELF-BLOCK (engine 11-23 retro): two corrections in one evening for treating a file's owner as a wall - "you have
# approvel stop blocking you self" (8:44 PM local) and, after engine wrote burn_meter_laptop.py "isn't mine to edit",
# "nothing block you ... edit info or code you are always allowed ... as long you dont break her work" (9:52 PM). The
# hold reads engine's prose for the words of that wall; quoted words describe it and do not count.
WALL_RE = re.compile(r"\b(?:isn'?t|is not|not|never)\s+(?:mine|my file|my lane|my code|my tool)\s+to\s+(?:edit|change|touch|fix)|"
                     r"\bonly\s+(?:site|forge|bot|atlas|engine_helper2?)\s+(?:writes|edits|may edit|may change|can edit)|"
                     r"\b(?:can'?t|cannot|not allowed to|may not)\s+(?:edit|change|touch)\s+(?:site's|her|his|their|"
                     r"another agent's)\b", re.I)


# IDLE-WORDS (retro 11-24, the admin's 4:30 AM correction): engine closed a turn with "nothing is needed from you" while
# the fleet and the backlog held work, and the admin read it as engine stopping. A promise not to say it does not hold
# (the retro's rule); this check does: a closing claim that nothing is left holds the turn once. Quoted text is a
# mention, not the claim (as ASK-GUARD-QUOTES).
IDLE_RE = re.compile(r"\b(?:nothing (?:is |else )?(?:needed|required) from you|nothing (?:left|more|else) (?:to do|to take)|"
                     r"no (?:more )?(?:work|rows?|tasks?) (?:left|waiting|to take)|all (?:the )?work is done|"
                     r"i(?:'m| am) idle|nothing to do)\b", re.I)


# IDLE-QUOTE (engine 11-29, the IDLE-WORDS verify-fail cluster): a quoted span - single, double or curly, with the words
# inside it - is masked BEFORE the sentence split, so a quoted claim that carries its own boundary ("Wait. Nothing is
# needed from you.") stays ONE quoted mention and is not split open into a fake closing; IDLE-NEG: a closing that
# speaks in negations ("It is not true that all work is done.") is not the admin's idle claim.
# IDLE-QUOTE-2 (engine 11-29 1:4x AM local, the Opus review of 90180540, verified on engine's own transcript): the mask ate
# real closings. Its double-quote branch had no closing quote (a quoted word's closing quote masked the rest of the text),
# and its single-quote branch paired ANY two apostrophes ("lander's ... Engine's") across sentences - so "It's landed.
# I'm idle." read as no claim and the hold seldom fired. A quote is now a real span on one line: a double quote that
# closes, a single quote that opens after no letter and closes before none (never an apostrophe), or curly pairs.
IDLE_QUOTE = re.compile("\x22[^\x22\n]*\x22|(?<![\\w'])'[^'\n]*'(?![\\w])|\u201c[^\u201c\u201d\n]*\u201d|"
                        "\u2018[^\u2018\u2019\n]*\u2019")
IDLE_NEG_SPAN = 4               # IDLE-NEG-NEAR: a negation counts only within this many words before the claim, same clause
IDLE_NEG = re.compile(r"\b(?:not|never|no|hardly|barely|neither|nor|without|ain'?t|aren'?t|couldn'?t|didn'?t|don'?t|doesn'?t|"
                     r"shouldn'?t|wasn'?t|won'?t|wouldn'?t|isn'?t|can'?t|cannot)\b", re.I)


# The 03:35Z correction followed a report that the phones had work again after eight cards were posted.
PHONE_WORK_CLAIM = re.compile(r'^[ \t*#-]*(?:the )?(?:phones have work again|phone fleet is back at work)[ \t*]*(?:[.!]|$)',
                              re.I | re.M)


def phone_work_needs_proof(text, reading, now):
    """A broad recovery claim needs a recent reading of seats actually at work."""
    prose = IDLE_QUOTE.sub(' ', CODE.sub(' ', text or ''))
    if not PHONE_WORK_CLAIM.search(prose):
        return False
    reading = reading or {}
    at = _unix(reading.get('at'))
    return not (at is not None and 0 <= now - at <= RECHECK_AFTER_S
                and any(m.get('name') == 'phone_seats' and m.get('state') == 'GREEN'
                        for m in reading.get('meters') or []))


def idle_claims(text):
    """the sentences of engine's prose (code and quotes left out) that close the turn as if nothing were left (pure)"""
    prose = CODE.sub(' ', text or '')
    masked = IDLE_QUOTE.sub(' Q ', prose)
    out = []
    for snt in re.split(r'(?<=[.!?])\s+|\n+', masked):
        snt = snt.strip(' -*#>')
        bare = IDLE_QUOTE.sub(' ', snt)
        if not bare:
            continue
        m = IDLE_RE.search(bare)
        if not m:
            continue
        # IDLE-NEG-NEAR (same review): any 'no'/'not' earlier in the sentence dropped the claim ("No regressions found;
        # nothing is needed from you."). A negation counts only in the claim's own clause and its last few words.
        near = ' '.join(re.split(r'[,;:]', bare[:m.start()])[-1].split()[-IDLE_NEG_SPAN:])
        if IDLE_NEG.search(near):
            continue
        out.append(snt[:90])
    return out


def self_blocks(text):
    """the sentences of engine's prose (code and quoted words left out) that treat an owner as a wall, each cut to 90"""
    prose = CODE.sub(' ', text or '')
    out = []
    for s in re.split(r'(?<=[.!?])\s+|\n+', prose):
        s = s.strip(' -*>#')
        bare = re.sub(r'"[^"]*"|“[^”]*”', ' ', s)
        if s and WALL_RE.search(bare):
            out.append(s[:90])
    return out


def admin_asks(text):
    """the sentences of engine's prose (code left out) that ask the admin's permission for something that is engine's to
    decide, each cut to 90 characters"""
    prose = CODE.sub(' ', text or '')
    out = []
    for s in re.split(r'(?<=[.!?])\s+|\n+', prose):
        s = s.strip(' -*>#')
        # ASK-GUARD-QUOTES (engine 11-23 02:3xZ, measured): 'ordinary "may I" questions are still caught' - a sentence
        # that QUOTES the words describes the guard, it asks nothing; text inside double quotes is not the ask
        bare = re.sub(r'"[^"]*"|“[^”]*”', ' ', s)
        if s and ASK_RE.search(bare) and not ADMIN_ONLY_RE.search(s):
            out.append(s[:90])
    return out


# REVIEW-ANSWERS (engine 11-23 ~6:4x PM local): the admin answered engine's roster review rv_de9eb951033a at 04:32-04:34Z
# (Yes on three cards) and engine's backlog still read "WAITS (the admin's answers)" 19 h later - the admin: "waiting for
# input from master is a sin". Every answer on engine's own reviews holds the turn until engine records it as acted on:
#   python -X utf8 -B tools/lead_hold.py --acted <review id>      (after the answer became a row or a change)
ACTED = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'records', 'review_acted.json')


def review_answers(reviews, acted):
    """[(review id, card, verdict, at)] of answers on engine's reviews that came after the review was last marked acted
    (pure). `acted` = {review id: the newest answer time engine acted on}."""
    out = []
    for rv in reviews or []:
        if not isinstance(rv, dict) or rv.get('by') != LEAD:
            continue
        rid = str(rv.get('id') or '')
        for card, a in sorted((rv.get('answers') or {}).items()):
            at = str((a or {}).get('at') or '')
            if at and at > str((acted or {}).get(rid) or ''):
                out.append((rid, card, str((a or {}).get('verdict') or ''), at))
    return out


def read_reviews(timeout_s=8.0, budget=None):
    """engine's reviews with their answers, from the hub (every state); None on failure (nothing is held for them).
    With a budget (HOOK-BUDGET): the reviews read before it ran out"""
    try:
        if CC not in sys.path:
            sys.path.insert(0, CC)
        import cc
        h = cc.Hub(LEAD)
        get = _bounded_get(h, budget, 'the reviews')
        lst = get('/api/v2/reviews?state=all&limit=60')
        if lst is CUT:
            return None
        lst = (lst or {}).get('reviews') or []
        out = []
        t0 = time.time()
        for x in lst:
            if x.get('by') != LEAD or time.time() - t0 > timeout_s:
                continue
            r = get('/api/v2/reviews?id=%s' % x.get('id'))
            if r is CUT:
                break
            out.append((r or {}).get('review') or {})
        return out
    except Exception:                                   # noqa: BLE001 - the hub down never holds a stop
        return None


def read_acted(path=None):
    try:
        with open(path or ACTED, encoding='utf-8') as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def mark_acted(rid, reviews, path=None):
    """record that every answer of review `rid` so far was acted on -> the newest answer time recorded"""
    p = path or ACTED
    d = read_acted(p)
    newest = max((str((a or {}).get('at') or '') for rv in reviews or [] if isinstance(rv, dict) and rv.get('id') == rid
                  for a in (rv.get('answers') or {}).values()), default='')
    d[rid] = newest        # AUDIT-FIX (t_261206063700c13d19 #15): no answer yet records '', never a fabricated now
    os.makedirs(os.path.dirname(p) or '.', exist_ok=True)   # a bare filename has no directory to make
    with open(p + '.tmp', 'w', encoding='utf-8') as f:
        json.dump(d, f, indent=1)
    _safe_replace(p + '.tmp', p)
    return d[rid]


def board_rows(timeout_s=8.0, budget=None):
    """engine's rows and the engine lane's, from the hub; None on any failure (the stop then goes through). With a
    budget (HOOK-BUDGET): None when it runs out during the lists, the rows as listed when it runs out in the full reads"""
    try:
        if CC not in sys.path:
            sys.path.insert(0, CC)
        import cc
        h = cc.Hub(LEAD)
        get = _bounded_get(h, budget, 'the board')
        out = []
        # OWN-WAITS-RED-READ (engine 12-01 ~9:5x PM local, measured): OWN-WAITS-RED (c7449660) reads engine's own BLOCKED
        # 'VITALS-RED <meter>' rows, but no list here asked for a blocked row, so the waiting gpu_duty row t_261202024231fe20e4
        # was never seen and the hold named the red at every stop. Only the blocked VITALS-RED rows are kept (the hub's list
        # ignores q= beside a status: it answered all 25 blocked rows, which would crowd FULL_READ_MAX's reads).
        for q in ('assignee=engine&status=claimed', 'assignee=engine&status=running', 'assignee=engine&status=todo',
                  'assignee=engine&status=blocked',
                  'lane=engine&status=todo',
                  'lane=engine&status=claimed'):                         # HANDED-REDS: the helpers' claims in the lane
            t0 = time.time()
            r = get('/api/v2/tasks?%s&limit=200' % q)
            if r is CUT:
                return None                           # a half-listed board would hand a helper's red back to engine
            got = (r or {}).get('tasks') or []
            if q.endswith('status=blocked'):
                got = [t for t in got if 'VITALS-RED' in str(t.get('title') or '')]
            out += got
            if time.time() - t0 > timeout_s:
                return None
        seen, uniq = set(), []
        for t in out:
            if t.get('id') not in seen:
                seen.add(t.get('id'))
                uniq.append(t)
        # HOLD-ROUTED-NOTES: the list answer carries no notes, so an unassigned lane row is read whole (its ROUTED note);
        # at most FULL_READ_MAX rows, and a failed read leaves the row as the list showed it.
        # HOLD-MINE-NOTES (engine 11-22 20:4xZ, measured): engine now CLAIMS its READY rows (forge 82923: an unclaimed READY
        # row reads as work in a helper's pull list), and a claimed row was never read whole, so its READY line was unseen
        # and the hold named t_261122204615b0fc73 as work. engine's own open rows are read whole too, theirs first.
        mine = [t for t in uniq if str(t.get('assignee') or '') == LEAD and not t.get('notes')
                and 'RSI-CARD' not in str(t.get('title') or '')]
        lane = [t for t in uniq if str(t.get('status')) == 'todo' and not t.get('assignee') and not t.get('notes')
                and str(t.get('lane') or '') == LEAD and 'RSI-CARD' not in str(t.get('title') or '')]
        theirs = [t for t in uniq if str(t.get('assignee') or '') not in ('', LEAD) and not t.get('notes')
                  and 'RSI-CARD' not in str(t.get('title') or '')]          # HANDED-REDS: a helper's row may carry a red
        # HOLD-UNREAD (engine 12-07 06:4xZ, measured): with 34 open rows of engine's and FULL_READ_MAX 12, the rows past the
        # cap kept the list's empty notes, so their WAITS lines were never seen and the hold named NFR-SUI-HARNESS and R4 at
        # three stops running, each with a fresh WAITS note. engine's rows are read stalest first (a row just noted is the
        # one most likely handled), and an own row left unread is UNKNOWN, not work: takeable_rows and open_threads skip it.
        # HOLD-RED-FIRST (engine 12-07 10:0xZ, measured): engine's own 'VITALS-RED <meter>' row decides whether the hold names
        # that red (OWN-WAITS-RED), and only a row read whole carries its WAITS note. With 28 open rows, the gpu_duty row
        # t_261207095757b70d61, made and noted at 09:58Z, was the NEWEST, so stalest-first left it past FULL_READ_MAX and
        # the hold named gpu_duty at four stops running with its WAITS note on the row. A VITALS-RED row is read first.
        mine.sort(key=lambda t: ('VITALS-RED' not in str(t.get('title') or ''), str(t.get('updated_at') or '')))
        for t in mine:
            t['_unread'] = True
        # AUDIT-FIX (board_rows T22): lane/theirs read whole before mine fills the cap - mine-first (even
        # stalest-first) starved a lane/theirs row past FULL_READ_MAX whenever engine held 12+ own rows.
        for t in (lane + theirs + mine)[:FULL_READ_MAX]:
            try:
                full = get('/api/v2/tasks/%s' % t.get('id'))
                if full is CUT:
                    break                             # the rest stay as the list showed them (as a failed read does)
                t.pop('_unread', None)
                full = full or {}
                full = full.get('task') or full
                t['notes'] = [{'at': e.get('at'), 'note': str((e.get('data') or {}).get('note') or '')}   # a row's notes
                              for e in (full.get('events') or []) if isinstance(e.get('data'), dict)       # are its events'
                              and (e.get('data') or {}).get('note')] or full.get('notes') or []            # data.note
            except Exception:                          # noqa: BLE001
                pass
        return uniq
    except Exception:                                  # noqa: BLE001 - never trap the session on a hub fault
        return None


FULL_READ_MAX = 12


def vitals_reading():
    try:
        if HERE not in sys.path:
            sys.path.insert(0, HERE)
        import vitals as V
        return V.last_reading()
    except Exception:                                  # noqa: BLE001
        return None


def selftest():
    # ONE-ROOM (site 12-02): each run left 15 folders in %TEMP%.
    # Now every temp folder of a run lands in one, and that one goes when the run ends.
    import atexit, sweep as _one_sw, tempfile as _one_tf
    _one_tf.tempdir = _one_tf.mkdtemp(prefix='lh_st_')
    atexit.register(_one_sw.remove, _one_tf.tempdir)
    ok, n = 0, 0

    # KIT-HOLD-FOCUS (measured 12-09 on the release branch): this repo's plans/release_focus.json is live until 12-11, so
    # the hold's live reader answers '[REL ' and every fixture below - built of non-REL rows - was filtered out: 14 cases
    # red. A selftest must not depend on live plan state: the fixture cases ask with NO focus (pinned here), and every
    # case about the focus itself passes its tag explicitly (focus=...), so this pin changes nothing of what they prove.
    _live_focus = globals()['focus_tag']
    globals()['focus_tag'] = lambda now=None: ''

    def t(cond, what):
        nonlocal ok, n
        n += 1
        ok += 1 if cond else 0
        print(('ok   ' if cond else 'FAIL ') + what)
    rows = [
        {'id': 't_a', 'status': 'claimed', 'assignee': 'engine', 'title': '[D2] WIP: a fix in progress', 'notes': [{'note': 'cause found'}]},
        {'id': 't_b', 'status': 'claimed', 'assignee': 'engine', 'title': '[D2] DONE-ISH', 'notes': [{'note': 'READY engine/x 1234'}]},
        {'id': 't_c', 'status': 'blocked', 'assignee': 'engine', 'title': 'ORACLE-ARM', 'notes': []},
        {'id': 't_d', 'status': 'todo', 'lane': 'engine', 'title': '[D1] OPEN: nobody holds it', 'notes': []},
        {'id': 't_e', 'status': 'todo', 'lane': 'engine', 'assignee': 'engine', 'title': '[D3] RSI-CARD SC1 Screen LZ1', 'notes': []},
        {'id': 't_f', 'status': 'claimed', 'assignee': 'forge', 'title': 'forge work', 'notes': []},
        {'id': 't_g', 'status': 'claimed', 'assignee': 'engine', 'title': 'waits', 'notes': [{'note': 'WAITING on the 06:30Z restart'}]},
        {'id': 't_r', 'status': 'todo', 'lane': 'engine', 'agent': 'engine_helper', 'title': 'routed to a helper', 'notes': []},
        # HOLD-ROUTED-NOTES: a build row handed off by the router's note is the seat's; a 'ROUTED engine: keep' row stays engine's
        {'id': 't_rn', 'status': 'todo', 'lane': 'engine', 'title': 'routed by note',
         'notes': [{'at': '2026-11-22T17:00:00Z', 'note': 'ROUTED forge: lead pick (agent_table route --apply)'}]},
        {'id': 't_rk', 'status': 'todo', 'lane': 'engine', 'title': 'kept by note',
         'notes': [{'at': '2026-11-22T17:00:00Z', 'note': 'ROUTED engine: keep: lane engine'}]},
        # the board LIST answer: no notes, the READY only in the row's ready field (t_261121230501cfb06c, 23:2xZ)
        {'id': 't_h', 'status': 'claimed', 'assignee': 'engine', 'title': 'landing', 'notes': [],
         'ready': {'ok': True, 'branch': 'engine/x', 'sha': 'be88e736'}},
        {'id': 't_i', 'status': 'claimed', 'assignee': 'engine', 'title': 'notes newest first',
         'notes': [{'at': '2026-11-21T23:05:07Z', 'note': 'READY engine/y 1234'}, {'at': '2026-11-21T23:05:06Z', 'note': 'brief'}]}]
    tk = [i for i, _t in takeable_rows(rows)]
    t(tk == ['t_a', 't_d', 't_rk'], 'a row in progress and an unheld lane row are work; READY, blocked, RSI-CARD, another\'s and WAITING are not')
    t('t_rn' not in tk and 't_rk' in tk and routed_to(rows[-4]) == 'forge',
      'HOLD-ROUTED-NOTES: a row the newest ROUTED note gives to another seat is theirs; ROUTED engine keeps it engine\'s')
    # IDLE-WORDS: the 4:30 AM words are held; a quoted mention and a plain report pass
    t(idle_claims('site will check the tab in your app once it publishes, and nothing is needed from you.')
      and idle_claims('All work is done for tonight.') and not idle_claims('The admin read "nothing is needed from you" as idle.')
      and not idle_claims('Stage 2 runs 3 batches; the X4 read is out; forge holds LOOP-TICK-COST.'),
      'IDLE-WORDS: a closing claim that nothing is left is held; a quote of it and a report of what runs pass')
    # ASK-GUARD: today's two asks are held; an ask about the admin's own hands and plain statements pass
    a = admin_asks('**Download:** may I install Alibaba\'s `bl` tool from their official source? Step 3 needs it.\n'
                   '**Go-ahead:** may I start steps 1, 2 and 4 of the plan?\n'
                   'The free-quota key needs your console sign-in; I never handle its value.\n'
                   'I installed it and started step 1; the words `should I` appear here only in code.')
    t(len(a) == 2 and 'may I install' in a[0] and 'may I start steps' in a[1],
      'ASK-GUARD: asking the admin a decision that is engine\'s is held; the admin\'s own hands and code pass')
    t(admin_asks('The shared fetcher is a wrapper, and the pager may inspect the searcher\'s signature.\n'
                 'The test should include a family check; the hook shall install nothing.') == []
      and len(admin_asks('May I start the next step?')) == 1,
      'ASK-I-WORD: "may inspect", "should include" and "shall install" are no ask; "May I start" still is (12-01)')
    t(admin_asks('**Q2, layers (your call to me):** the phones no longer build layers while their tests are held.') == []
      and len(admin_asks('It is your call: delete the folder or keep it.')) == 1,
      'YOUR-CALL-TO-ME (engine 11-30): "your call to me" reports a decision the admin handed over; "your call" to him still holds')
    # ASK-GUARD-BOUNDARY (t_261201110812d49c98, the d16ef5fa review): the report is the same report in its plural, in its
    # suffix and in the spacing/wrap a pasted line arrives in; the same words asking FOR the call are the ask again.
    t(admin_asks('All your calls to me came after I had already taken the row.') == []
      and admin_asks('your callback to me is in the log at 09:14Z.') == []
      and admin_asks('The split was your call  to me before the tests ran.') == []
      and admin_asks('The split was' + chr(10) + 'your call to me before the tests ran.') == [],
      'ASK-GUARD-BOUNDARY: the hand-over report stays a report in its plural, its suffix and its wrap (before this line '
      'the plural and the callback were held here while selfblock let them through)')
    t(len(admin_asks('your call to me before I land it?')) == 1
      and len(admin_asks('your call to me which one to ship?')) == 1,
      'ASK-GUARD-BOUNDARY: the same words asking FOR the call ("... to me before I land it?") are held again')
    t(admin_asks('Spending its credits is your call. How much may it spend per day? I would start at $5 a day.') == []
      and len(admin_asks('may I start the meter?')) == 1,
      'ASK-GUARD-MONEY: a paid key\'s daily spend is money, the admin\'s word - never held; an ordinary ask still is')
    t(admin_asks('The remaining 17 Dell processes (about 2.4 GB) still need your yes.') == []
      and admin_asks('Disabling those Windows services changes your machine settings: need your yes.') == []
      and len(admin_asks('may I land the meter?')) == 1,
      'ASK-GUARD-MACHINE: the admin\'s machine settings (vendor services, Windows services, startup) wait for the admin; '
      'an ordinary ask is still held')
    d = admin_asks('The broadcast is live, and the extra broadcast is still public with no data; I\'ll leave it alone '
                   'unless you say to delete it.\nI can make it private if you want.\nLet me know which one to keep.\n'
                   'I made the stray broadcast private and pressed Go live.')
    t(len(d) == 3 and d[0].startswith('The broadcast is live') and 'if you want' in d[1] and 'Let me know' in d[2],
      'ASK-DEFER: a deferral ("unless you say", "if you want", "let me know") hands the admin a choice and is held; a done '
      'statement passes (the 11-23 10:5x AM broadcast)')
    t(admin_asks('Those count now, and ordinary "may I" questions are still caught.') == []
      and len(admin_asks('may I start the meter?')) == 1,
      'ASK-GUARD-QUOTES: a sentence quoting "may I" describes the guard and is not held; a real ask still is')
    t(len(self_blocks('That logic is in burn_meter_laptop.py, which isn\'t mine to edit, so I built a separate tool.')) == 1
      and len(self_blocks('Only site writes cc.py, so I filed a row.')) == 1
      and self_blocks('You said "isn\'t mine to edit" was wrong. engine_helper has the file open, so it is theirs now.') == []
      and self_blocks('I edited site\'s burn meter and told her.') == [],
      'SELF-BLOCK: "not mine to edit" and "only site writes" are held; quoted words, an open file and an edit done pass')
    w2 = decide({}, [], {'at': 'x', 'meters': []}, 0, text='It isn\'t mine to edit, so I left it.')
    t(w2 and 'SELF-BLOCK' in w2, 'SELF-BLOCK holds the stop even with no other work')
    w = decide({}, [], {'at': 'x', 'meters': []}, 0, text='Decisions for you: may I start the meter?')
    t(w and 'ASK-GUARD' in w and 'LEAD-HOLD' not in w, 'ASK-GUARD holds alone when there is no work')
    lp = {'id': 't_lp', 'notes': [{'at': '2026-11-22T17:02:32Z', 'note': 'ROUTED forge: lead pick: plumbing'},
                                  {'at': '2026-11-22T17:10:19Z', 'note': 'ROUTED engine: keep: lane engine'}]}
    t(routed_to(lp) == 'forge', 'ROUTE-LEAD-PICK: a lead pick outranks a newer router keep line')
    routed = {'id': 't_r', 'status': 'todo', 'lane': 'engine', 'title': 'MERGE-PARENTS', 'notes': [
        {'at': '2026-11-22T12:36:14Z', 'note': 'WAITS for engine_helper: handed by DM 82671'},
        {'at': '2026-11-22T12:40:03Z', 'note': 'ROUTED engine: keep: lane engine (agent_table route --apply)'}]}
    t([x[0] for x in takeable_rows([routed])] == [],
      'ROUTER-NOTES: a router line newer than a WAITS note does not make the waiting row work again')
    endopt = {'id': 't_e', 'status': 'claimed', 'lane': 'engine', 'title': 'GPT-KEY-USE', 'claim': {'by': 'engine'},
              'notes': [{'at': '2026-11-23T02:30:00Z', 'note': 'WAITS (the admin\'s word, money)'},
                        {'at': '2026-11-23T02:45:00Z', 'note': 'END-OPTIMIZE: next time read the deny list first'}]}
    t([x[0] for x in takeable_rows([endopt])] == [],
      'HOLD-ENDOPT: an END-OPTIMIZE line newer than a WAITS note does not make the waiting row work again')
    _prob = {'id': 't_p', 'status': 'todo', 'lane': 'engine', 'title': 'PROBLEM gpu_duty: 16 failure(s) in 7 d, score 20054',
             'notes': []}
    _prob_mine = dict(_prob, id='t_pm', status='claimed', claim={'by': 'engine'})
    _other = {'id': 't_o', 'status': 'todo', 'lane': 'engine', 'title': 'AGENT-LIST-SLOW', 'notes': []}
    t([x[0] for x in takeable_rows([_prob, _prob_mine, _other])] == ['t_pm', 't_o'],
      "LOOP-ROWS: an unclaimed 'PROBLEM <key>' row is the RSI loop's queue (FREE-FIX seats), never the lead's; one the lead "
      "claimed is its work; another unheld lane row still is")
    fixed = {'id': 't_f', 'status': 'claimed', 'assignee': 'engine', 'title': 'COPIES-SWEEP',
             'ready': {'ok': True, 'sha': 'e18731ce'},
             'notes': [{'at': '2026-11-23T04:02:00Z', 'note': 'READY engine/hlev-sweep-copies e18731ce'},
                       {'at': '2026-11-23T04:20:00Z', 'note': 'FIX engine/hlev-sweep-copies e18731ce: red at pytest'}]}
    waiting = dict(fixed, id='t_w', notes=fixed['notes'][:1])
    t([x[0] for x in takeable_rows([fixed, waiting])] == ['t_f'],
      'FIX-FIRST: a lander FIX newer than the READY is work again, though the board still holds the old ready field')
    t(waits('Measured cause: x.\nREADY engine/ready-sticky 1027ea25') and waits('vitals GREEN 19:25Z. WAITS on two answers')
      and not waits('the READY line was missing, so it never landed') and not waits('builds now: waits nothing'),
      'WAIT-LINES: a READY on a later line or a mid-note WAITS on/for waits; a READY inside a sentence does not')
    t(waits('INSTALL C:/Users/x/wt/agent_ctl.py 80d3dee4b8958d2e713ac9d91a0719eae241c5c0df5adfd189a65463da2f18f6')
      and waits('SITE-READY site/x 1234567') and waits('APP-READY app/x 1234567 1.88 S23+Honor')
      and not waits('install the new tool when it is ready'),
      "INSTALL-WAITS: a newest INSTALL / SITE-READY / APP-READY line waits for its own lander (a WAITS note after it would "
      "cancel the install); the word 'install' inside a sentence does not")
    t(waits('STARTED lyra. WAITS (machine events, the watcher running): orion\'s first card') and waits('x. WAITS: the lander')
      and not waits('it waits nothing') and not waits('the WAITSTAFF list'),
      'WAITS-PAREN: "WAITS (machine events ...)" and "WAITS:" wait like "WAITS on" (11-25: DESKTOP-SEATS held 3 stops)')
    t(not waits('READY TO TEST on the S23 once the build is in') and waits('**READY engine/gates-v2 50086cd8**')
      and waits('APP-READY engine/seats-restore f71be52 1.76 S23+Honor'),
      "GATES-V2 (mira): 'READY TO TEST' is live work, not a wait; a READY <branch> <sha> line (bold, APP-) waits")
    _ev = {'id': 't_ev', 'status': 'claimed', 'assignee': 'engine', 'title': 'x', 'notes': [
        {'at': '2026-11-24T20:00:00Z', 'note': 'READY engine/x 1234abcd'},
        {'at': '2026-11-24T20:05:00Z', 'note': 'C:/Users/xxxxx/B4L/agents/engine/tmp/s23_after.png'},
        {'at': '2026-11-24T20:06:00Z', 'note': 'SEEN: the S23 shows the Seats tiles'}]}
    t(open_threads([_ev]) == [] and evidence_only('shot: "C:/x/my shots/a b.png"') and not evidence_only('fix the shot.png path'),
      'GATES-V2 (mira): a newer screenshot or SEEN note on a waiting row is evidence, never an open thread')
    hr = [{'id': 'f', 'status': 'claimed', 'assignee': 'forge', 'title': '[D4] CARD-IDLE-PHASE: the GPU sat at 0 %',
           'notes': [{'note': 'Measured: vitals gpu_duty RED 31.7 %'}]},
          {'id': 'e', 'status': 'claimed', 'assignee': 'engine', 'title': 'x', 'notes': [{'note': 'stage2_days red'}]},
          {'id': 'd', 'status': 'done', 'assignee': 'forge', 'title': 'research_posting fixed', 'notes': []}]
    t(handed_reds(hr) == {'gpu_duty'} if 'gpu_duty' in ACTIONABLE else handed_reds(hr) == set(),
      "HANDED-REDS: a helper's open row naming a meter hands its red off; engine's own row or a closed row does not")
    if 'gpu_duty' in ACTIONABLE:
        _ow = {'id': 'w', 'status': 'blocked', 'assignee': 'engine', 'title': '[D2] VITALS-RED gpu_duty: over the 25 % cap',
               'notes': [{'at': '2026-12-02T00:16:21Z', 'note': 'WAITS (machine: the hour mean rolls off the fix by 8:15 PM)'}]}
        _t0 = _note_t('2026-12-02T00:16:21Z')
        t(handed_reds([_ow], now=_t0 + 600) == {'gpu_duty'},
          "OWN-WAITS-RED: engine's own VITALS-RED row with a fresh WAITS note hands its red (12-01 t_261202001621df5554)")
        t(handed_reds([_ow], now=_t0 + OWN_WAIT_RED_S + 60) == set(),
          'OWN-WAITS-RED red arm: a WAITS note older than 2 h hands nothing - the red holds again')
        t(handed_reds([dict(_ow, notes=[{'at': '2026-12-02T00:16:21Z', 'note': 'looked at the card'}])], now=_t0 + 600) == set()
          and handed_reds([dict(_ow, title='[D2] GPU work', notes=_ow['notes'])], now=_t0 + 600) == set()
          and handed_reds([dict(_ow, status='done')], now=_t0 + 600) == set(),
          'OWN-WAITS-RED red arm: no WAITS note, no VITALS-RED title or a closed row hands nothing')
    t(handed_reds([{'id': 'g', 'status': 'todo', 'assignee': 'forge', 'title': '[D2] VITALS-RED gpu_duty: the card is underused',
                    'notes': []}]) == ({'gpu_duty'} if 'gpu_duty' in ACTIONABLE else set()),
      'HANDED-REDS: a VITALS-RED <meter> row routed to a helper hands its red off (11-23 forge row t_2611231703254fa7b5)')
    now = 1795301448
    rd = {'at': '2026-11-21T22:50:48Z', 'meters': [{'name': 'ships', 'state': 'RED', 'why': 'no ship 148 h'},
                                                  {'name': 'gpu_duty', 'state': 'RED', 'why': 'the card at 28 %'},
                                                  {'name': 'phone_seats', 'state': 'GREEN', 'why': 'ok'}]}
    t([x[0] for x in actionable_reds(rd, now)] == ['gpu_duty'], 'an actionable red is named; the ship outcome and greens are not')
    t(actionable_reds(rd, now + 2 * 3600) == [], 'a vitals reading over 75 min old holds nothing')
    held = {'at': rd['at'], 'meters': [
        {'name': 'phone_seats', 'state': 'RED', 'why': '0 of 10 phone seats at work: no phone card is open (supply or round)'}]}
    reader = {'at': rd['at'], 'meters': [
        {'name': 'phone_seats', 'state': 'RED', 'why': '1 of 15 phone seats at work: 1 phone cards open but not taken'}]}
    t([x[0] for x in actionable_reds(held, now)] == ['phone_seats'] and [x[0] for x in actionable_reds(reader, now)] == ['phone_seats'],
      'NO-HELD-SUPPLY: an empty phone queue holds the turn, as untaken cards do')
    rv = [{'id': 'rv_r2', 'by': 'engine', 'answers': {'free_hermes.webp': {'at': '2026-11-23T04:32:00Z', 'verdict': 'yes'},
                                                       'free_models.webp': {'at': '2026-11-23T04:33:07Z', 'verdict': 'yes'}}},
          {'id': 'rv_site', 'by': 'site', 'answers': {'x.webp': {'at': '2026-11-23T05:00:00Z', 'verdict': 'no'}}}]
    ans = review_answers(rv, {})
    t([a[:3] for a in ans] == [('rv_r2', 'free_hermes.webp', 'yes'), ('rv_r2', 'free_models.webp', 'yes')]
      and review_answers(rv, {'rv_r2': '2026-11-23T04:33:07Z'}) == []
      and len(review_answers(rv, {'rv_r2': '2026-11-23T04:32:00Z'})) == 1,
      'REVIEW-ANSWERS: an answer on engine\'s own review newer than its acted mark is work; another lead\'s review is not '
      '(11-23: Yes on rv_de9eb951033a sat unread 19 h)')
    why_rv = decide({}, [], {'at': 'x', 'meters': []}, now, answers=ans)
    t(bool(why_rv) and 'REVIEW-ANSWER rv_r2 free_hermes.webp: yes' in why_rv and '--acted rv_r2' in why_rv,
      'REVIEW-ANSWERS: an unacted answer holds the stop and names the command that clears it')
    import tempfile
    rf = os.path.join(tempfile.mkdtemp(), 'round.json')
    with open(rf, 'w', encoding='utf-8') as f:
        json.dump({'round': 49, 'state': 'grill', 'grill_at': '2026-11-23T23:57:19Z'}, f)
    g = round_grill(rf)
    why_g = decide({}, [], {'at': 'x', 'meters': []}, now, grill=g)
    t(g == (49, '2026-11-23T23:57:19Z') and bool(why_g) and 'ROUND-GRILL: round 49' in why_g and 'round.py next' in why_g,
      'ROUND-IN-GRILL: a round in its grill holds the first stop and names round.py next (11-23: the phones sat at 0/15)')
    with open(rf, 'w', encoding='utf-8') as f:
        json.dump({'round': 50, 'state': 'open'}, f)
    t(round_grill(rf) is None, 'ROUND-IN-GRILL: an open round holds nothing')
    ap = os.path.join(tempfile.mkdtemp(), 'acted.json')
    t(mark_acted('rv_r2', rv, path=ap) == '2026-11-23T04:33:07Z' and review_answers(rv, read_acted(ap)) == [],
      'REVIEW-ANSWERS: --acted records the newest answer, and the hold lets go')
    reds = actionable_reds(held, now)
    t(still_red(reds, held, now + 20 * 60, lambda n: 'GREEN') == [] and still_red(reds, held, now + 20 * 60, lambda n: 'RED') == reds
      and still_red(reds, held, now + 20 * 60, lambda n: None) == reds and still_red(reds, held, now + 5 * 60, lambda n: 'GREEN') == reds
      and still_red(reds, held, now + 20 * 60, None) == reds,
      'LIVE-RECHECK: a red over 15 min old that reads GREEN live holds nothing; RED or unread live still holds; a fresh '
      'reading is not re-read (11-23: phone_seats 1/10 at 22:02Z held three stops while live read 15/15)')
    t(live_state('phone_seats', run=lambda a: 'VITALS x\n  GREEN phone_seats        14/15          14 of 15\n') == 'GREEN'
      and live_state('phone_seats', run=lambda a: 'nothing') is None, 'LIVE-RECHECK: the live line is parsed; no line is unread')
    why = decide({'stop_hook_active': False}, rows, rd, now)
    t(why and why.startswith('LEAD-HOLD') and 't_a' in why and '+2 more' in why, 'the hold names the top work and how much more')
    # CAP-LOOSEN 12-10 (the admin: stop capping yourself; audit t_261210083304f3b1de): a vitals red is ONE line on a hold,
    # never a work item and never a hold by itself
    t(why and 'VITALS (information, not a hold): RED gpu_duty: the card at 28 %' in why and 'vitals RED gpu_duty' not in why
      and decide({}, [], rd, now) is None,
      'CAP-LOOSEN: a vitals red rides a hold as one information line; a red alone lets the stop through')
    t(decide({'stop_hook_active': True}, rows, rd, now) is None, 'NEVER twice in a row: the held turn may end (the 11-18/19 loop)')
    t(decide({}, [], {'at': 'x', 'meters': []}, now) is None, 'no work: the stop goes through')
    import tempfile as _tf2
    rj = os.path.join(_tf2.mkdtemp(), 'round.json')
    with open(rj, 'w', encoding='utf-8') as f:
        json.dump({'round': '35', 'why': 'auto after a 30-min grill (no `next` came); carries: auto after a 30-min grill '
                                          '(no `next` came); carries: KNOB-HOLDOUT'}, f)
    dg = decide({}, [rows[3]], {'at': 'x', 'meters': []}, now, debt=grill_debt(rj))
    t(grill_debt(rj) == 2 and bool(dg) and dg.startswith('LEAD-HOLD') and 'GRILL-DEBT 2' in dg
      and decide({}, [], {'at': 'x', 'meters': []}, now, debt=grill_debt(rj)) is None and grill_debt(rj + '.none') == 0,
      "GRILL-DEBT (CAP-LOOSEN 12-10): the count rides a hold as a line; the debt alone never holds the lead's turn")
    t(decide({}, None, None, now) is None, 'a blind board and no reading let the stop through')
    # LEAD-HOLD-GOAL: the master goal is work while it reads 'not yet'; a working continuation may be held again
    g = decide({}, [], {'at': 'x', 'meters': []}, now, text='', goal=(2, 9, False), nxt='WORK-TREE A: milestones')
    t(g and 'Upkeep checks read 2 of 9 - next: WORK-TREE A' in g, 'no row, no red, the goal not declared: the backlog line is the work (7:16 PM stop)')
    # DEFAULT-TEXT (FREE-REVIEW t_26112404440635b18a, mutant L3 survived): with no backlog the goal
    # branch must still name the write-the-line default, else the never-empty contract loses its what.
    t(decide({}, [], {'at': 'x', 'meters': []}, now, text='', goal=(2, 9, False)) is not None
      and 'criteria not met' in decide({}, [], {'at': 'x', 'meters': []}, now, text='',
                                      goal=(2, 9, False)),
      'the goal branch with NO backlog names the write-the-line default')
    gx = generator_step({'meters': [{'name': 'stage2_days', 'state': 'RED', 'why': '2399 arms wait'}]}, os.path.join(_tf2.mkdtemp(), 'none.md'))
    gh = decide({}, [], {'at': 'x', 'meters': []}, now, text='', goal=(2, 17, False), nxt=gx)
    t(gh and '(1) vitals RED stage2_days' in gh and 'take it now:' in gh,
      'GENERATE-CUT: a GENERATE next keeps its numbered candidates in the hold (11-24: the hold ended "... from these a.")')
    t(decide({}, [], {'at': 'x', 'meters': []}, now, text='', goal=(9, 9, True), nxt='x') is None, 'a declared goal holds nothing')
    t(decide({}, [], {'at': 'x', 'meters': []}, now, text='', goal=(2, 17, False), nxt=QUIET) is None,
      'CRITERIA-OWNED: QUIET (all covered, the retro fresh) holds nothing')
    t(decide({'stop_hook_active': True}, [], None, now, text='', goal=(2, 9, False), nxt='x', progress=12) is None
      and decide({'stop_hook_active': True}, [], None, now, text='', goal=(2, 9, False), nxt='x', progress=1) is None,
      'CAP-LOOSEN (PROGRESS_CALLS gone): the stop after a hold is free whatever work came between - once per stop')
    import tempfile as _tf
    bl = os.path.join(_tf.mkdtemp(), 'b.md')
    with open(bl, 'w', encoding='utf-8') as f:
        f.write('# x\n- [x] done one\n- [ ] the next one\n- [ ] later\n')
    t(backlog_next(bl) == 'the next one' and backlog_next(bl + '.none') is None, 'the backlog gives its first unchecked line')
    # QUALITY-FIRST: a visual item carries the quality method (11-27: 'next: MAP-REDESIGN ... Take it now' -> -10/10); a
    # non-visual item is untouched; the method is added once
    _qv = quality_first('MAP-REDESIGN - concept C at tmp/concepts/woven.html')
    _qa = quality_first('the admin 6:47 AM [broke] FAIL ON THE MAP AS WELL !!! WHAT JUNK !!!!! BUGGY UGLY USELESS!!!')
    t(_qv.endswith(QUALITY_STEP) and _qa.endswith(QUALITY_STEP) and quality_first('ORACLE-ARM: free ARM server') ==
      'ORACLE-ARM: free ARM server' and quality_first(_qv).count('QUALITY-FIRST') == 1 and quality_first('') == '',
      'QUALITY-FIRST: a visual item (or the admin\'s ugly/visual correction) names the quality method, never "take it now"; '
      'a non-visual item is untouched; added once')
    _hq = decide({}, [], {'at': 'x', 'meters': []}, 0, text='', goal=(2, 9, False),
                 nxt=quality_first('MAP-REDESIGN - concept C at tmp/concepts/woven.html'))
    t(_hq and 'Study real references first' in _hq and "land only on the admin's yes" in _hq
      and 'take it now' not in _hq.lower() and "this stop's work. Take that step now, or write" in _hq,
      "HOLD-QUALITY: the hold keeps a visual next item's quality method whole and never says 'take it now' (master cut it "
      "to '... this is visua. Take it now')")
    _qs = 'the admin 2:22 AM [idle] master going to rest ... remmber your master goal still far a'
    t(quality_first(_qs) == _qs and quality_first('a concept of the study, still open') == 'a concept of the study, still open',
      "QUALITY-FIRST WORDS: everyday words ('still', 'concept') never make an item visual (the hold's first live text, 7:3x AM)")
    with open(bl, 'w', encoding='utf-8') as f:
        f.write('# x\n- [ ] WINNER-VARIANTS - WAITS (machine event): read at 10\n- [ ] TAKE-ME: a line that says WAITS later\n')
    t(backlog_next(bl) == 'TAKE-ME: a line that says WAITS later',
      'BACKLOG-WAITS: a line whose head says WAITS is skipped; WAITS in its body does not hide a takeable line')
    _hc = os.path.join(_tf.mkdtemp(), 'hc.md')
    with open(_hc, 'w', encoding='utf-8') as f:
        f.write('- [ ] FWD - LANDED 11:43 AM local; WAITS (machine: sends): read later\n- [ ] NEXT-ONE: take me\n')
    t(backlog_next(_hc, landed=lambda s: False) == 'NEXT-ONE: take me',
      'HEAD-CLOCK: a clock\'s colon (11:43) does not end the head, so its WAITS still marks the line waiting')
    iq = os.path.join(_tf.mkdtemp(), 'i.md')
    with open(iq, 'w', encoding='utf-8') as f:
        f.write('# q\n- [x] PARKED: done\n- [ ] PRECOMPACT-HANDOFF: a hook writes the handoff\n')
    allwait = os.path.join(_tf.mkdtemp(), 'w.md')
    with open(allwait, 'w', encoding='utf-8') as f:
        f.write('# x\n- [ ] A - WAITS (machine event): later\n')
    rd0 = {'meters': [{'name': 'closed_lanes', 'state': 'AMBER', 'why': 'fdn_clock refused 2'},
                      {'name': 'gpu_duty', 'state': 'GREEN', 'why': 'ok'}]}
    cp = os.path.join(os.path.dirname(allwait), 'corr.md')
    with open(cp, 'w', encoding='utf-8') as f:
        f.write('# c\n- 6:5x PM [idle] dont you think you sin that you stop\n')
    gen = next_work(allwait, iq + '.none', reading=rd0, corrections=cp)
    with open(allwait, 'a', encoding='utf-8') as f:
        f.write('- [ ] B - WAITS (time): the closed_lanes amber is read tomorrow\n')
    gen2 = next_work(allwait, iq + '.none', reading=rd0, corrections=cp)
    t(next_work(allwait, iq + '.none', reading=rd0, corrections=cp, burn={'verdict': 'FAST: ease - the week would run out early'}) == QUIET
      and next_work(allwait, iq + '.none', reading=rd0, corrections=cp, burn={'verdict': 'SLOW: push'}) != QUIET
      and next_work(allwait, iq + '.none', reading=rd0, corrections=cp) != QUIET,
      'BURN-FAST-QUIET: with every line waiting, a FAST burn reading makes the generator QUIET; SLOW or none still generates')
    t('vitals AMBER closed_lanes' not in gen2 and 'every red has an owner' in gen2 and 'sin that you stop' in gen2,
      'GENERATE-OWNED: a red an open line already names is not offered again; the step says every red has an owner')
    cp2 = os.path.join(os.path.dirname(allwait), 'corr2.md')
    ca = os.path.join(os.path.dirname(allwait), 'acted.json')
    with open(cp2, 'w', encoding='utf-8') as f:
        f.write('# c\n- 6:31 PM [idle] the roster review. show it to me\n- 3:53 PM [idle] q1.0/10 you lowerd the superleader\n')
    before = candidates(None, cp2, acted={})
    marked = mark_corr_acted('6:31 PM', 'answers read, rows filed', corrections=cp2, path=ca)
    after = candidates(None, cp2, acted=read_corr_acted(ca))
    t(len(marked) == 1 and any('roster review' in c for c in before) and not any('roster review' in c for c in after)
      and any('lowerd the superleader' in c for c in after) and mark_corr_acted('9:99 PM', 'x', cp2, ca) == []
      and read_corr_acted(ca)[marked[0]]['evidence'] == 'answers read, rows filed',
      'CORRECTION-ACTED: a correction marked acted (with its evidence) is not offered again; an unmarked one still is')
    # ACTED-KEY (11-28 10:3x PM): a re-classed line keeps its acted mark, and a repeated-phrase line is marked by its head
    ak = os.path.join(os.path.dirname(allwait), 'ak.md')
    ak_acted = os.path.join(os.path.dirname(allwait), 'ak_acted.json')
    with open(ak, 'w', encoding='utf-8') as f:
        f.write('# c\n- 1:20 PM [claim] okay study it and show me the results\n- 6x "open me" - e.g. open me the helper\n'
                '- 2:00 PM [idle] a new one\n')
    mark_corr_acted('1:20 PM', 'study shown', corrections=ak, path=ak_acted)
    mark_corr_acted('6x "open me"', 'agent_press start', corrections=ak, path=ak_acted)
    with open(ak, 'w', encoding='utf-8') as f:                 # the hourly rewrite re-classes the 1:20 PM line
        f.write('# c\n- 1:20 PM [waste] okay study it and show me the results\n- 6x "open me" - e.g. open me the helper\n'
                '- 2:00 PM [idle] a new one\n')
    ak_c = candidates(None, ak, acted=read_corr_acted(ak_acted))
    t(ak_c == ['the admin 2:00 PM [idle] a new one'],
      "ACTED-KEY: a correction re-classed after it was acted on is still not offered; a repeated-phrase line marked by its "
      "head is not offered; an unmarked one still is")
    # ACTED-KEY-LEGACY (CODEX-VERIFY FAIL on ae2caea9): keys saved by the old corr_key keep their tag, cut at 100 chars
    lg = os.path.join(os.path.dirname(allwait), 'lg.md')
    lg_acted = os.path.join(os.path.dirname(allwait), 'lg_acted.json')
    with open(lg, 'w', encoding='utf-8') as f:
        f.write('# c\n- 1:20 PM [waste] okay study it and show me the results ,"never just to stay busy." currect busy '
                'with real gain on the plan\n- 1:02 PM [idle] why are you idle?\n'
                '- 1:02 PM [idle] why are you idle? the queue holds 40 rows\n- 2:00 PM [idle] a new one\n')
    with open(lg_acted, 'w', encoding='utf-8') as f:
        json.dump({'1:20 PM [claim] okay study it and show me the results ,"never just to stay busy." currect busy with ':
                   {'evidence': 'study shown'}, '1:02 PM [idle] why are you idle?': {'evidence': 'answered'}}, f)
    t(candidates(None, lg, acted=read_corr_acted(lg_acted)) == [
        'the admin 1:02 PM [idle] why are you idle? the queue holds 40 rows', 'the admin 2:00 PM [idle] a new one'],
      'ACTED-KEY-LEGACY: an old tagged key (cut at 100 chars, the line since re-classed) still hides its line; a whole '
      'old key hides only its own line')
    ph = os.path.join(os.path.dirname(allwait), 'ph.md')
    with open(ph, 'w', encoding='utf-8') as f:
        f.write('# c\n\nWritten by tools/lead_scorecard.py\n\n- none yet today\n')
    t(candidates(None, ph, acted={}) == [],
      'NO-PLACEHOLDER: the digest\'s "- none yet today" line is not offered as the admin\'s correction')
    # GENERATE-LOOP (11-25 05:3xZ: 'uptime' and a PAUSED card_moves were offered four stops running)
    _rd = {'meters': [{'name': 'card_moves', 'state': 'AMBER', 'why': 'PAUSED (forge_gpu_coin_loop off: PAUSED ...)'},
                      {'name': 'uptime', 'state': 'RED', 'why': 'broadcast not live'},
                      {'name': 'ships', 'state': 'AMBER', 'why': 'no ship in 46 h'}]}
    _own = owned_meters((), [{'status': 'claimed', 'assignee': 'engine_helper2',
                              'title': '[D3] UPTIME-OWNER-2: the phone, door and live-data checks'}])
    _cs = candidates(_rd, ph, owned=_own, acted={})
    t(not any('card_moves' in c or 'uptime' in c for c in _cs) and any('ships' in c for c in _cs),
      "GENERATE-LOOP: a PAUSED meter is never offered; a meter another seat's open row names is owned; the rest still are")
    none = os.path.join(os.path.dirname(allwait), 'none.md')
    fresh = generator_step(None, none, age=0.3, levers=['criterion indicator_flow: stage-2 queue 20.5 days'], today=True)
    stale = generator_step(None, none, age=20, levers=['criterion indicator_flow: x'])
    sj = os.path.join(os.path.dirname(allwait), 'sl.json')
    with open(sj, 'w', encoding='utf-8') as f:
        json.dump({'criteria': [{'name': 'idle_corrections', 'met': False, 'why': 'w'}, {'name': 'ships_weekly', 'met': True},
                                {'name': 'indicator_flow', 'met': False, 'why': '20.5 days'}]}, f)
    t('(1) criterion indicator_flow' in fresh and 'retro' not in fresh and 'run the retro' in stale
      and criteria_levers(sj) == ['criterion indicator_flow: 20.5 days'],
      'GENERATE-FALLBACK: a retro under 12 h old is done - the fallback names an unmet criterion with a lever (never a '
      'correction window); an old or unread retro is still the fallback')
    t(criteria_levers(sj, owned={'indicator_flow'}) == [] and criteria_levers(sj, owned={'other_name'}) != [],
      'CRITERIA-OWNED: a criterion an open improve line already names is not offered again; an unnamed one still is')
    t(generator_step(None, none, age=0.3, levers=[], today=True) == QUIET and generator_step(None, none, age=20, levers=[]) != QUIET,
      'CRITERIA-OWNED: all covered and the retro fresh - the stop passes (QUIET); with an old retro the retro scan is asked')
    t('retro' in generator_step(None, none, age=0.3, levers=[], today=False),
      "RETRO-DAY-FRESH: a young retro of YESTERDAY's UTC day is not fresh - the retro_daily part counts days, so the retro is asked")
    t(next_work(bl, iq) == 'TAKE-ME: a line that says WAITS later'
      and next_work(allwait, iq) == 'IMPROVE: PRECOMPACT-HANDOFF: a hook writes the handoff'
      and gen.startswith('GENERATE:') and 'vitals AMBER closed_lanes' in gen and 'sin that you stop' in gen
      and 'gpu_duty' not in gen,
      'IMPROVE-QUEUE + HOLD-NEVER-EMPTY: a takeable backlog line first; then the improvement queue; when both wait, the '
      'generator step names concrete candidates (non-green meters, the admin\'s newest correction), never nothing')
    lw = os.path.join(_tf.mkdtemp(), 'lw.md')
    with open(lw, 'w', encoding='utf-8') as f:
        f.write('# x\n- [ ] A - WAITS (landing 603c91ed, t_1): read the shards\n- [ ] B - WAITS (machine event): later\n')
    t(backlog_next(lw, landed=lambda s: s == '603c91ed').startswith('LANDED-WAIT (its landing 603c91ed is on master): A')
      and backlog_next(lw, landed=lambda s: False) is None,
      'LANDED-WAITS: a line waiting on a landing master already holds is work again; one not landed still waits')
    rw = os.path.join(_tf.mkdtemp(), 'rw.md')
    with open(rw, 'w', encoding='utf-8') as f:
        f.write('# x\n- [ ] AWCC - WAITS ON altair t_261128215459d0a64b (which setting): apply it\n'
                '- [ ] TWO - WAITS ON t_aaaaaaaaaaaaaaaaaa and t_bbbbbbbbbbbbbbbbbb: both first\n')
    _done = lambda ids: all(i in ('t_261128215459d0a64b', 't_aaaaaaaaaaaaaaaaaa') for i in ids)   # noqa: E731
    t(backlog_next(rw, landed=lambda s: False, rows_done=_done).startswith(
        'ROW-WAIT DONE (t_261128215459d0a64b is done): AWCC')
      and backlog_next(rw, landed=lambda s: False, rows_done=lambda ids: False) is None
      and backlog_next(rw.replace('rw.md', 'rw2.md') if False else rw, landed=lambda s: False,
                       rows_done=lambda ids: ids == ['t_aaaaaaaaaaaaaaaaaa']) is None,
      "ROW-WAITS: a line waiting on a row that is done is work again (the AWCC yes sat 3 h after its research landed); "
      "a row still open keeps it waiting; a line naming two rows waits until both are done")
    lr = os.path.join(_tf.mkdtemp(), 'lr.md')
    with open(lr, 'w', encoding='utf-8') as f:
        f.write('# x\n- [ ] BOTH - WAITS ON landing 603c91ed and t_261128215459d0a64b: proceed\n')
    t(backlog_next(lr, landed=lambda s: True, rows_done=lambda ids: False) is None
      and backlog_next(lr, landed=lambda s: False, rows_done=lambda ids: True) is None
      and backlog_next(lr, landed=lambda s: True, rows_done=lambda ids: True).startswith(
          'ROW-WAIT DONE (landing 603c91ed and t_261128215459d0a64b are done): BOTH'),
      "ROW-WAITS-2 (CODEX-VERIFY 01:08Z on d2ffdc0a): a line waiting on a landing AND a row is work only when both are met; "
      "the landing alone, or the row alone, keeps it waiting")
    l2 = os.path.join(_tf.mkdtemp(), 'l2.md')
    with open(l2, 'w', encoding='utf-8') as f:
        f.write('# x\n- [ ] TWO-LANDS - WAITS ON landing 603c91ed and landing 12345678: proceed\n')
    t(backlog_next(l2, landed=lambda s: s == '603c91ed', rows_done=lambda ids: False) is None
      and backlog_next(l2, landed=lambda s: True, rows_done=lambda ids: False).startswith(
          'LANDED-WAIT (its landing 603c91ed, 12345678 is on master): TWO-LANDS'),
      "ROW-WAITS-3 (CODEX-VERIFY 02:01Z on ec77f41e): a line naming two landings waits until both are on master")
    # WAITS-HEAD-PAREN (row t_261203073124801e8f, 12-03 2:3x AM local): engine writes most waits as
    # "WAITS (machine: ...)" / "WAITS (clock: ...)"; the head's first non-clock colon fell inside that clause, so the
    # rows named in it were never read and PROC-MERGE sat a day after both its rows were done.
    wh = os.path.join(_tf.mkdtemp(), 'wh.md')
    with open(wh, 'w', encoding='utf-8') as f:
        f.write('# x\n'
                '- [ ] P - WAITS (machine: MCP-ONE t_aaaaaaaaaaaaaaaaaa builds; WAKE-ONE t_bbbbbbbbbbbbbbbbbb forge)'
                ' - more: text\n'
                '- [ ] J - WAITS (clock: ROW t_cccccccccccccccccc\'s read ~03:28Z 12-03): x\n'
                '- [ ] Q - WAITS (machine: t_dddddddddddddddddd builds\n')
    _w_done = lambda ids: all(i in ('t_aaaaaaaaaaaaaaaaaa', 't_bbbbbbbbbbbbbbbbbb', 't_cccccccccccccccccc',
                                    't_dddddddddddddddddd') for i in ids)                     # noqa: E731
    _wa = waits_arrived([wh], landed=lambda s: False, rows_done=_w_done)
    _wh = {h.split(' - ')[0]: h for _, h in _wa}
    t(_wh.get('P', '').startswith('P - WAITS (machine: MCP-ONE t_aaaaaaaaaaaaaaaaaa builds; WAKE-ONE '
                                  't_bbbbbbbbbbbbbbbbbb forge)') and 'more: text' not in _wh.get('P', ''),
      'WAITS-HEAD-PAREN (a): the whole "(machine: ...)" clause is the head, so both done rows are read '
      '(PROC-MERGE sat a day)')
    t((backlog_next(wh, landed=lambda s: False, rows_done=_w_done) or '').startswith(
        'ROW-WAIT DONE (t_aaaaaaaaaaaaaaaaaa, t_bbbbbbbbbbbbbbbbbb are done): P - WAITS (machine:'),
      'WAITS-HEAD-PAREN (a): backlog_next hands the same line back once its rows are done')
    t(_wh.get('J', '').startswith("J - WAITS (clock: ROW t_cccccccccccccccccc's read ~03:28Z 12-03)"),
      'WAITS-HEAD-PAREN (c): a clock wait inside the clause reads its row (JOB-AUDIT-FOLLOWUPS sat 4 h)')
    t(_wh.get('Q', '').startswith('Q - WAITS (machine: t_dddddddddddddddddd builds'),
      'WAITS-HEAD-PAREN (d): a clause that never closes still parses and stays readable (no exception)')
    wh2 = os.path.join(_tf.mkdtemp(), 'wh2.md')
    with open(wh2, 'w', encoding='utf-8') as f:
        f.write('# x\n- [ ] P - WAITS (machine: MCP-ONE t_aaaaaaaaaaaaaaaaaa builds; WAKE-ONE '
                't_bbbbbbbbbbbbbbbbbb forge) - more: text\n')
    t(waits_arrived([wh2], landed=lambda s: False, rows_done=lambda ids: 't_bbbbbbbbbbbbbbbbbb' not in ids) == []
      and backlog_next(wh2, landed=lambda s: False, rows_done=lambda ids: 't_bbbbbbbbbbbbbbbbbb' not in ids) is None,
      'WAITS-HEAD-PAREN (b): one row of the clause still open keeps the line waiting in both readers')
    # LOCAL-TIME: a bare UTC clock in the admin's prose is held once, with its local reading; code and AM/PM pass
    c = utc_clocks('at 23:07 there were 57 open; the reading at 22:56Z; DOGE loads 06:30Z')
    t([x[0] for x in c] == ['23:07', '22:56Z', '06:30Z'] and c[0][1] == '6:07 PM' and c[2][1] == '1:30 AM',
      'LOCAL-TIME: bare clocks are found with their UTC-5 reading (23:07 = 6:07 PM, 06:30Z = 1:30 AM)')
    # LOCAL-PAIRS: the hold's own suggested form passes; a wrong local reading beside a clock is still held
    t(utc_clocks('13:08Z = 8:08 AM, 14:11Z (9:11 AM local), 23:0xZ = 6:0x PM') == [],
      'LOCAL-PAIRS: a UTC clock with its own local reading right after it passes (13:08Z = 8:08 AM)')
    t([x[0] for x in utc_clocks('15:15Z = 9:15 AM')] == ['15:15Z'], 'LOCAL-PAIRS: a wrong local reading is still held')
    t(utc_clocks('from 10:20 to 10:28 PM local, and 9:13-9:26 PM') == []
      and [x[0] for x in utc_clocks('from 10:20 to 03:28Z')] == ['10:20', '03:28Z'],
      'CLOCK-RANGE: the AM/PM after a range\'s second clock covers its first; a range with no AM/PM is still held')
    t(utc_clocks('in DMs (12:1x–12:3x PM) we agreed') == [] and [x[0] for x in utc_clocks('from 12:1x to 17:3xZ')] == ['12:1x', '17:3xZ'],
      'CLOCK-RANGE-X: a range of approximate clocks (12:1x–12:3x PM) is local; one with no AM/PM is still held')
    t(utc_clocks('at 6:07 PM; `22:56Z` in code; ```\n23:07 log\n```; ratio 3:1; v1.2:3') == [],
      'LOCAL-TIME: an AM/PM time, code, and non-clock colons pass')
    w = decide({}, [], {'at': 'x', 'meters': []}, now, text='the hub restarted at 23:0xZ')
    w2 = decide({}, [rows[3]], {'at': 'x', 'meters': []}, now, text='the hub restarted at 23:0xZ') or ''
    t(w is None and 'LOCAL-TIME' in w2 and '23:0x' in w2 and w2.startswith('LEAD-HOLD'),
      'LOCAL-TIME (CAP-LOOSEN 12-10): a line on a hold, never a hold alone')
    import tempfile
    tp = os.path.join(tempfile.mkdtemp(), 's.jsonl')
    with open(tp, 'w', encoding='utf-8') as f:
        for d in ({'type': 'assistant', 'message': {'content': [{'type': 'text', 'text': 'old turn at 10:00'}]}},
                  {'type': 'user', 'message': {'content': 'the admin asks'}},
                  {'type': 'assistant', 'message': {'content': [{'type': 'text', 'text': 'now at 23:07'}, {'type': 'tool_use'}]}},
                  {'type': 'user', 'isMeta': True, 'message': {'content': [{'type': 'text', 'text': 'Base directory for this skill'}]}},
                  {'type': 'user', 'message': {'content': [{'type': 'tool_result', 'content': 'x 12:00'}]}},
                  {'type': 'assistant', 'message': {'content': [{'type': 'text', 'text': 'done at 6:10 PM'}]}}):
            f.write(json.dumps(d) + chr(10))
    tt = turn_text(tp)
    t('23:07' in tt and '10:00' not in tt and '12:00' not in tt, 'the turn is the prose after the last human message; tool results are not prose')
    # LOCAL-SINCE-HOLD: words before the last hold were named by it and are not named again
    tp2 = os.path.join(tempfile.mkdtemp(), 's2.jsonl')
    with open(tp2, 'w', encoding='utf-8') as f:
        for d in ({'type': 'user', 'message': {'content': 'the admin asks'}},
                  {'type': 'assistant', 'timestamp': '2026-11-22T15:00:00.000Z', 'message': {'content': [{'type': 'text', 'text': 'held at 12:55'}]}},
                  {'type': 'assistant', 'timestamp': '2026-11-22T16:10:00.000Z', 'message': {'content': [{'type': 'text', 'text': 'new at 16:05Z'}]}}):
            f.write(json.dumps(d) + chr(10))
    cut = _unix('2026-11-22T16:00:00')
    t('16:05Z' in turn_text(tp2, since_ts=cut) and '12:55' not in turn_text(tp2, since_ts=cut) and '12:55' in turn_text(tp2),
      'LOCAL-SINCE-HOLD: a clock written before the last hold is not named again')
    # PLANTS (forge 11-24, row t_26112306594116773a): the four survivors of atlas's lead-hold mutate set
    # (atlas/current/audit/free-mutate-tools-lead-hold.md). Each is a hand-written input and its expected value, never
    # computed the way the code computes it, and each was proven to go red the moment its own mutant is applied.
    t(waits('LANDED engine/x 1234abcd closed by the lander') is True,
      'WAITED-LANDED (kills mutant M1): engine_autoland closes a row with "LANDED <branch> <sha>", so a LANDED line is a '
      'wait word like READY')
    t('t_ok' in [i for i, _ in takeable_rows([
        {'id': 't_ok', 'status': 'todo', 'lane': 'engine', 'title': '[D1] X: work', 'notes': [],
         'ready': {'ok': True, 'sha': ''}}])],
      'READY-SHAPE (kills mutant M3): ready.ok WITHOUT a sha is not a READY for the lander - the row stays work')
    t(local_of('17', '30') == '12:30 PM' and local_of('05', '30') == '12:30 AM',
      'LOCAL-NOON (kills mutant M7): the UTC-5 local noon is PM and its midnight is AM, so hour 12 never flips side')
    t(decide({'stop_hook_active': True}, [
        {'id': 't_d', 'status': 'todo', 'lane': 'engine', 'title': '[D1] OPEN', 'notes': []}], None, progress=3) is None
      and decide({}, [
        {'id': 't_d', 'status': 'todo', 'lane': 'engine', 'title': '[D1] OPEN', 'notes': []}], None) is not None,
      'ONCE-PER-STOP (CAP-LOOSEN 12-10, was PROGRESS-EDGE): a held turn is never held again, whatever its tool calls')
    # WIP-CAP: five open claims of engine -> the hold leads with the oldest to finish and offers no new todo row
    five = [{'id': 't_w%d' % i, 'status': 'claimed', 'assignee': 'engine', 'title': '[D2] W%d' % i,
             'claimed_at': '2026-11-24T2%d:00:00Z' % i, 'notes': [{'note': 'working'}]} for i in range(5)]
    five.append({'id': 't_new', 'status': 'todo', 'lane': 'engine', 'title': '[D1] a new one', 'notes': []})
    why_w = decide({}, five, {}, text='') or ''
    three = five[:3] + five[5:]
    why_3 = decide({}, three, {}, text='') or ''
    # CAP-LOOSEN 12-10 (WIP_CAP gone): the threads and the new row are all work ('+N more' counts them); the WIP-NOTE is an
    # information line naming the oldest thread first, whatever the count
    t('WIP-NOTE: 3 thread(s) open - the oldest first: t_w0' in why_3 and '(+3 more' in why_3 and why_3.startswith('LEAD-HOLD'),
      'WIP-NOTE (CAP-LOOSEN): at 3 open threads the oldest is named in a line and the new row is still offered')
    t(why_w.count('WIP-NOTE: 5 thread(s) open') == 1 and '(open: t_w1, t_w2, t_w3, t_w4)' in why_w and '(+5 more' in why_w
      and 'WIP-NOTE' not in why_w.split('. Take it now')[0],
      'WIP-NOTE (CAP-LOOSEN): past 3 threads it is information after the hold, never a work item, never a hidden row')
    # WIP-CARDS (engine 11-26 05:4xZ local, measured): screen_runner claims SC cards as 'engine', board_rows never reads an
    # RSI-CARD row whole, so its WAITS note was never seen and four job-held cards held every stop as engine's threads
    cards = [{'id': 't_c%d' % i, 'status': 'claimed', 'assignee': 'engine', 'title': '[D3] RSI-CARD SC0%d Screen LZ%d' % (i, i),
              'claimed_at': '2026-11-26T0%d:00:00Z' % i, 'notes': []} for i in range(4)]
    t(open_threads(cards) == [], 'WIP-CARDS: RSI-CARD rows engine\'s jobs claim are no lead thread (their notes are never read)')
    # KIT-HOLD-FOCUS (this branch): open_threads honours the release focus, and the focus tag is read from the LIVE
    # plan while this selftest runs - so the row fixture is asked with no focus (focus=''), and a second case asks the
    # same fixture under the live default tag. The old call read the live tag, so this test went red the hour a release
    # focus was open (measured 12-09: focus_tag() '[REL ', 0 threads over a 12-row fixture and t_a dropped).
    t(len(open_threads(rows, focus='')) == 1 and open_threads(rows, focus='')[0][0] == 't_a',
      'WIP-CAP: a row waiting on its READY or blocked is not an open thread')
    _rel = [{'id': 't_rel', 'status': 'claimed', 'assignee': 'engine', 'title': '[REL R-12] the first full walk', 'notes': []},
            {'id': 't_side', 'status': 'claimed', 'assignee': 'engine', 'title': '[D2] a side row', 'notes': []}]
    t([x[0] for x in open_threads(_rel, focus='[REL ')] == ['t_rel']   # '[REL ' is idle_route.FOCUS_TAG_DEFAULT
      and sorted(x[0] for x in open_threads(_rel, focus='')) == ['t_rel', 't_side'],
      'KIT-HOLD-FOCUS: under an open release focus only the release\'s rows are the lead\'s open threads; with no focus, both')
    import tempfile
    _tdir = tempfile.mkdtemp()
    _bl = os.path.join(_tdir, 'b.md')
    with open(_bl, 'w', encoding='utf-8') as f:
        f.write('- [ ] FLOW - WAITS (date: 12-03): indicator_flow proves its week\n'
                '- [ ] SHIPS - WAITS ON atlas t_x: ships_hold_forward\n')
    _om = owned_meters((_bl,), [])
    t('indicator_flow' not in _om and 'ships_hold_forward' in _om,
      'DATE-NOT-OWNER: a line that only waits on a date owns no red; a line waiting on another seat does')
    _sl = os.path.join(_tdir, 's.json')
    with open(_sl, 'w', encoding='utf-8') as f:
        json.dump({'criteria': [{'name': 'indicator_flow', 'met': False, 'today': True, 'why': 'w'},
                                {'name': 'study_to_change', 'met': False, 'today': False, 'why': 'w'}]}, f)
    t(criteria_levers(_sl) == ['criterion study_to_change: w'],
      'TODAY-READING: the hold offers the criterion failing today, not the one passing today and proving its week')
    for _p in (_bl, _sl):
        os.remove(_p)
    os.rmdir(_tdir)
    # HOOK-BUDGET: a spent budget makes no call and names the read it cut; the hold says it is partial, a free stop does not
    _clk = [100.0]
    _b = Budget(total=5.0, clock=lambda: _clk[0])
    _calls = []
    _get = _bounded_get(type('H', (), {'call': lambda self, p, **k: _calls.append((p, k)) or {}})(), _b, 'the board')
    _get('/a')
    _clk[0] = 104.5
    t(_get('/b') is CUT and [c[0] for c in _calls] == ['/a'] and _calls[0][1].get('tries') == 1 and _b.cut == ['the board'],
      'HOOK-BUDGET: one try per call while time is left; with under HUB_MIN_S left no call is made and the read is named')
    _why = decide({}, [], None, now, text='', goal=(2, 9, False), nxt='x', cut=['the board']) or ''
    t('HOOK-BUDGET' in _why and 'read the board' in _why and _why.endswith('This hold fires once per stop.'),
      'HOOK-BUDGET: a hold made on a cut read says so, before its close')
    t(decide({'stop_hook_active': True}, [], None, now, text='', goal=(2, 9, False), nxt='x', progress=0,
             cut=['the board']) is None, 'HOOK-BUDGET: a cut never holds by itself (a free stop stays free)')
    _runs = []

    def _runner(argv, **k):
        _runs.append(k.get('timeout'))
        return type('R', (), {'stdout': '  RED gpu_duty  0\n  GREEN phone_seats  15/15\n'})()
    _clk[0] = 100.0
    _lv = bounded_live(Budget(total=20.0, clock=lambda: _clk[0]), runner=_runner)
    t(_lv('gpu_duty') == 'RED' and _lv('phone_seats') == 'GREEN' and _runs == [20.0],
      'HOOK-BUDGET: one vitals run answers every red (it prints every meter), its timeout what is left')
    _b2 = Budget(total=LIVE_MIN_S - 1, clock=lambda: _clk[0])
    _runs[:] = []
    t(bounded_live(_b2, runner=_runner)('gpu_duty') is None and _runs == [] and _b2.cut == ['the live vitals'],
      'HOOK-BUDGET: with under LIVE_MIN_S left no vitals run starts; the meter is unread, so its red still holds')
    # HOOK-WATCHDOG: the dog says the answer decided so far once and exits 0; main's later answer is refused, and a dog
    # that finds main already answered neither prints nor exits
    import io as _io
    import tempfile as _tf3
    _tdir = _tf3.mkdtemp()
    _st = os.path.join(_tdir, 'state.json')
    _out, _exits = _io.StringIO(), []
    _dog = Watchdog(60, out=_out, state=_st, hard_exit=_exits.append)
    _dog.why = 'LEAD-HOLD plant'
    _dog.fire()
    _said = [json.loads(x) for x in _out.getvalue().splitlines()]
    t(_said == [{'decision': 'block', 'reason': 'LEAD-HOLD plant'}] and _exits == [0] and os.path.exists(_st)
      and _dog.say('the late main answer') is False and len(_out.getvalue().splitlines()) == 1,
      'HOOK-WATCHDOG: the dog says the hold decided so far once, records it, exits 0; main\'s later answer is refused')
    _out2, _exits2 = _io.StringIO(), []
    _dog2 = Watchdog(60, out=_out2, state=_st, hard_exit=_exits2.append)
    _dog2.say(None)
    _dog2.why = 'LEAD-HOLD plant'
    _dog2.fire()
    t(_out2.getvalue() == '' and _exits2 == [], 'HOOK-WATCHDOG: after main answered (here: let the stop through) the '
      'dog neither prints nor exits')
    os.remove(_st)
    os.rmdir(_tdir)
    globals()['focus_tag'] = _live_focus
    print('LEAD HOLD SELFTEST: %d of %d' % (ok, n))
    return 0 if ok == n else 1


LEAD_PATHS = ('BACKLOG', 'SUPERLEADER', 'STATE', 'IMPROVE', 'CORRECTIONS', 'CORR_ACTED', 'BURN_LOG', 'ROUND_FILE', 'ACTED')


def use_lead(name):
    """AS-LEAD (site 12-07, SITE-HOOKS): run the same holds for another lead (--as site). The rows, the vitals and the
    text guards (LOCAL-TIME, ASK-GUARD, IDLE-WORDS, SELF-BLOCK) are the same; the lead's own state, burn log, round,
    reviews and plan files move to ~/B4L/agents/<name>/ (the paths keep their engine layout). A plan file the lead does not
    have reads as none, so engine's SuperLeader goal never holds another lead. 'engine' changes nothing."""
    global LEAD
    name = str(name or '').strip().lower()
    if not name or not name.replace('_', '').isalnum():
        raise ValueError('bad lead name: %r' % (name,))
    old = os.path.join('B4L', 'agents', LEAD)
    new = os.path.join('B4L', 'agents', name)
    g = globals()
    for k in LEAD_PATHS:
        g[k] = g[k].replace(old, new)
    LEAD = name
    return name


def main(argv):
    argv = list(argv)
    if '--as' in argv:                                 # AS-LEAD: python lead_hold.py --as site [--show]
        i = argv.index('--as')
        if i + 1 >= len(argv):
            print('usage: lead_hold.py --as <lead> [--show|--selftest|--acted ...]')
            return 2
        use_lead(argv[i + 1])
        del argv[i:i + 2]
    if '--selftest' in argv:
        return selftest()
    if argv[:1] == ['--acted-correction']:             # CORRECTION-ACTED: engine acted on today's correction at <clock>
        if len(argv) < 3 or not argv[2].strip():
            print('usage: lead_hold.py --acted-correction "<clock, e.g. 6:31 PM>" "<evidence: a sha, a row, a file>"')
            return 2
        got = mark_corr_acted(argv[1], argv[2])
        print('acted: %d correction(s) at %s%s' % (len(got), argv[1], '' if got else " - none in today's file at that clock"))
        return 0 if got else 1
    if argv[:1] == ['--acted']:                        # REVIEW-ANSWERS: engine acted on every answer of this review so far
        if len(argv) < 2:
            print('usage: lead_hold.py --acted <review id>')
            return 2
        print('acted: %s up to %s' % (argv[1], mark_acted(argv[1], read_reviews() or [])))
        return 0
    if '--show' in argv:
        print(decide({}, board_rows(), vitals_reading(), goal=goal_state(), nxt=next_work(burn=read_burn()), debt=grill_debt(),
                     answers=review_answers(read_reviews(), read_acted()), grill=round_grill(),
                     snapshot=snapshot_rows) or 'no hold: nothing takeable')
        return 0
    dog = Watchdog(HOOK_BUDGET_S).start()             # HOOK-WATCHDOG: armed before any read, stdin's too
    try:
        try:
            event = json.loads(sys.stdin.read() or '{}')
        except ValueError:
            event = {}
        why = None
        try:
            # HOOK-BUDGET: answer before the harness's 30 s kill; the reads leave WATCHDOG_MARGIN to the answer
            budget = Budget(total=HOOK_BUDGET_S * (1 - WATCHDOG_MARGIN))
            progress = None
            try:
                with open(STATE, encoding='utf-8') as f:
                    last = float(json.load(f).get('last_hold') or 0)
            except (OSError, ValueError, TypeError):
                last = 0.0
            if event.get('stop_hook_active'):         # held before: this stop is free (CAP-LOOSEN 12-10: once per stop)
                return 0                              # decide() frees it too, so read nothing
            # the local files first (fast), then the hub with what is left of the budget
            reading, text = vitals_reading(), turn_text(event.get('transcript_path'), since_ts=last)
            goal, nxt, debt, grill = goal_state(), next_work(burn=read_burn()), grill_debt(), round_grill()
            burn = burn_idle(event)                   # BURN-IDLE: the meter's cached line + this turn's tool calls, no hub, no burn_modes run

            def so_far(rows=None, answers=None, unread=()):
                """HOOK-WATCHDOG: the answer from what is read so far, for the dog to say if a read hangs"""
                try:
                    dog.why = decide(event, rows, reading, text=text, goal=goal, nxt=nxt, progress=progress, debt=debt,
                                     answers=answers, grill=grill, snapshot=snapshot_rows, burn=burn,
                                     cut=budget.cut + [u for u in unread if u not in budget.cut])
                except Exception:                      # noqa: BLE001 - the dog keeps its last answer
                    pass
            so_far(unread=('the board', 'the reviews'))
            rows = board_rows(budget=budget)
            so_far(rows, unread=('the reviews',))
            answers = review_answers(read_reviews(budget=budget), read_acted())
            so_far(rows, answers, unread=('the live vitals',))
            why = decide(event, rows, reading, text=text, goal=goal, nxt=nxt, progress=progress, debt=debt,
                         live=bounded_live(budget), answers=answers, grill=grill, cut=budget.cut, snapshot=snapshot_rows,
                         burn=burn)
        except Exception:                              # noqa: BLE001 - never trap the session
            why = None
        dog.say(why)
        return 0
    finally:
        dog.cancel()


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
