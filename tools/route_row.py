#!/usr/bin/env python3
"""route_row: hand a row to a seat in one command - the ROUTED note AND the FIX DM (ROUTE-NOTIFY, engine 11-23).

Measured 11-23 02:06Z (lead_clock): 6 rows engine had routed with only a 'ROUTED <seat>:' note sat unclaimed 23-97 min;
the hub keeps no assignee for a build row, so a note alone never reaches the seat's pull list or inbox. The seats took
them only after a DM written by hand. This writes both, the same words in each, so a hand-off cannot stop at the note:

    python -X utf8 -B tools/route_row.py <row id> <seat> "<why this seat, one line>" [--dry]
    python -X utf8 -B tools/route_row.py --lint <brief file> [--row <row id>]    the hand-off door alone (exit 5: refused)
    python -X utf8 -B tools/route_row.py --selftest

The DM's first word is FIX (B4L_RULES: a DM asks someone to act), its first line names the row and its title, and it
points at the row for the brief - the brief itself stays on the row (rule 5.7), never pasted into the DM.

BRIEF-LINT-DOOR (KIT-FREEZE 12-09, cases C8 + H04; row t_261209160238f6cb57): a hand-off is refused at the command line
when the brief carries no INTENT (what is wanted now and why), no FILES (where the work is and how to see it) or no
CHECK/DONE WHEN (how it is judged), and when its INTENT is the owner's message pasted in (a quoted block, or a long run
copied from the row's own note). A thin but written brief still routes with its BRIEF-WARN from route() itself (the admin
11-25: warn, never refuse a written brief) - this door is the hand route's own seam, and --force routes anyway.
"""
import os
import re
import sys

HOME = os.path.expanduser('~')

# EXISTING-FIRST (engine 11-24 10:1x AM local; the admin: "why you created new tab on the phones called dash? it is
# duplicate... you creating junk and dont even think what is already there"). Measured that morning, four builds started
# without naming what already existed: a new Dash tab beside the app's own main screen (PHONE-DASH's brief), a new map
# beside the app's map (LINK-MAP's first brief), a Wi-Fi re-join that cut the link it was meant to keep, a night order that
# reversed the admin's own. A promise to look first did not hold; this check does: a BUILD row is routed only when its
# brief (the brief file, else its notes) has an 'EXISTING:' line - what is already there and what this changes, or
# 'EXISTING: none (searched: <how>)'. RSI-CARD rows and studies are not builds of this kind.
EXISTING_RE = re.compile(r'^\s*(?:[-*]\s*)?\**EXISTING\**\s*:|^#+\s*existing\b', re.I | re.M)   # BRIEF-HEADING: '## EXISTING' too
# BRIEF-GATE (ENGINE-RSI P2, the admin 11-24 1:36 PM: "you deleted the old seat page and replaced it with the dash page and
# just renamed it"; 1:41 PM: "you choose not to improve and optimize"). PHONE-DASH's brief named what existed but never what
# must STAY, and the builder replaced the screen. A build brief now also carries KEEP (what stays exactly as it is) and
# DONE WHEN (what the admin will see), each as a line ('KEEP: ...') or a heading ('## Keep').
KEEP_RE = re.compile(r'^\s*(?:[-*]\s*)?\**KEEP\**\s*:|^#+\s*keep\b', re.I | re.M)
DONE_RE = re.compile(r'^\s*(?:[-*]\s*)?\**DONE[ -]WHEN\**\s*:|^#+\s*done when\b', re.I | re.M)


CHANGE_RE = re.compile(r'^\s*(?:[-*]\s*)?\**CHANGE[ -]ONLY\**\s*:|^#+\s*change only\b', re.I | re.M)
BEFORE_RE = re.compile(r'^\s*(?:[-*]\s*)?\**BEFORE\**\s*:|^#+\s*before\b', re.I | re.M)
STYLE_RE = re.compile(r'^\s*(?:[-*]\s*)?\**STYLE\**\s*:|^#+\s*style\b', re.I | re.M)
SIZE_RE = re.compile(r'^\s*(?:[-*]\s*)?\**SIZE\**\s*:|^#+\s*size\b', re.I | re.M)
FILL_MIN = 8
ROUTE_LEASE_S = 10800     # the claim made for the seat: 3 h, the seat renews it; an unused one expires and frees the row


def _inline_rest(line):
    """the body a label OR a '## Heading: body' line carries after its colon - a heading's inline text is the part's own
    body (BRIEF-LINT-HEADING, CODEX-VERIFY 12-09, verify-fix row t_26120918091383e3be: it was dropped, so
    '## Check: python -m pytest -q' read as no CHECK and '## Intent: "..."' as no INTENT at all)"""
    return line.split(':', 1)[1].strip() if ':' in line else ''


def _filled(text, rx):
    """GATES-V2 (mira): an empty label ('KEEP:' and nothing, or a heading with no body) is not the line - its own text or the
    next non-empty, non-heading line must carry FILL_MIN+ characters"""
    lines = (text or '').splitlines()
    for i, line in enumerate(lines):
        if not rx.match(line):
            continue
        rest = _inline_rest(line)
        if len(rest.strip('*_ ')) >= FILL_MIN:
            return True
        for nxt in lines[i + 1:i + 4]:
            if not nxt.strip():
                continue
            if nxt.lstrip().startswith('#'):
                break                            # a heading ends this label: the next section's body is not its fill
            if nxt.lstrip().startswith('```'):
                continue
            if re.match(r'^\s*(?:[-*]\s*)?\**[A-Z][A-Z -]{2,}\**\s*:', nxt):
                break                            # the next label (empty or filled) is not this label's body;
            return len(nxt.strip('*_- ')) >= FILL_MIN   # a LATER occurrence of this label may carry its body
    return False


# ROUTE-BRIEF-WHY (engine 11-27, measured: 3 false BRIEF-WARNs that night): the brief passed in on the command line - the
# 'why', which becomes the row's note - was never read, only the row's older notes and brief file, and its headings sat
# mid-line ('... EXISTING: x KEEP: y'), which the line-start patterns never see. The seat was told its full brief lacked
# every part. The why is now part of the text, each heading put on its own line first.
INLINE_HEAD = re.compile(r'\s+(?=(?:EXISTING|KEEP|CHANGE[ -]ONLY|DONE[ -]WHEN|BEFORE|INTENT|FILES|CHECK)\s*:)')


def split_heads(text):
    """each capital heading inside a line starts a line of its own (pure; capitals only, so a 'keep:' in prose stays)"""
    return INLINE_HEAD.sub(chr(10), text or '')


def brief_missing(text, visual=False):
    """the brief parts a build row still lacks: EXISTING, KEEP, CHANGE ONLY, DONE WHEN - each with real text - and, for a
    visual row, BEFORE (a screenshot of the screens it changes and the ones beside them), STYLE and SIZE (pure)"""
    need = [('EXISTING', EXISTING_RE), ('KEEP', KEEP_RE), ('CHANGE ONLY', CHANGE_RE), ('DONE WHEN', DONE_RE)]
    if visual:
        need.append(('BEFORE', BEFORE_RE))
        # VISUAL-BRIEF-STYLE (retro 11-29, the admin's 6:53 AM correction): Fable's live-page views broke the house style
        # (solid 3D rockets, not the flat wireframe) and its boxes covered ~70 % of the screen with no way to close them -
        # engine's briefs named neither. A look brief now names the style it keeps and the room it may take
        need.append(('STYLE', STYLE_RE))
        need.append(('SIZE', SIZE_RE))
    return [n for n, rx in need if not _filled(text, rx)]


# BRIEF-LINT-DOOR (KIT-FREEZE 12-09, cases C8 + H04; row t_261209160238f6cb57). C8: a hand-off lost a fact twice (12-08
# 02:24 a helper used ssh to the desktop instead of the cable; 12-07 07:40 a DM carried no plan fact). H04: a brief whose
# INTENT is the owner's message pasted in. The seam is the hand route: it refused a thin brief's LINES once and was cut
# back to a warning (the admin 11-25: warn, never refuse a written brief), so this door refuses only the hand-off parts
# rule 5.7 names - INTENT, FILES, CHECK or DONE WHEN - and only when a part is truly absent (inline headings count, through
# split_heads and _filled), and it says so before anything is written. --force routes anyway, and the refusal says so.
INTENT_RE = re.compile(r'^\s*(?:[-*]\s*)?\**INTENT\**\s*:|^#+\s*(?:intent|what and why|goal)\b', re.I | re.M)
FILES_RE = re.compile(r'^\s*(?:[-*]\s*)?\**FILES\**\s*:|^#+\s*(?:files|the files|where it lives|files and check)\b', re.I | re.M)
CHECK_RE = re.compile(r'^\s*(?:[-*]\s*)?\**CHECK\**\s*:|^#+\s*(?:check|checks|verify|verification)\b', re.I | re.M)
# a brief that names three of its own files (or carries a command line) has its FILES and CHECK parts without a label:
# real briefs are written that way (measured 12-09: engine's DOOR-PRICE brief names tools/model_census.py,
# tools/test_model_census_free_by.py and free_route_publish.py under ## Pieces, and no brief of the last 20 carried a
# FILES heading). One path is not enough - a hand-off whose only path is inside its CHECK line names no file it changes.
FILE_PATH_RE = re.compile(r'[\w./-]+\.(?:py|json|jsonl|md|ps1|sh|html|js|ts|tsx|css|yml|yaml)\b')
# BRIEF-LINT-CHECK (CODEX-VERIFY 12-09, verify-fix row t_26120918091383e3be): a line that only STARTS with a tool name is
# no command - 'python is the language it is written in.' filled the CHECK part of a brief that carries no check. A
# command line is the tool and then a word that reads as an argument: a flag (-q, --selftest), a path (tools/x.py,
# ./x.sh, /tmp/x, ~/x, an extension), or the tool's own subcommand (git status, npm install, make test). The tool alone
# on its line ('ruff', 'pytest') is a command too. Prose after a tool name opens with an English word ('is', 'and'), which
# is neither.
CMD_TOOLS = r'python3?|pytest|pyright|ruff|git|curl|node|npm|pwsh|bash|make'
CMD_LINE_RE = re.compile(r'^[ \t]*(?:\$ )?(?:' + CMD_TOOLS + r')\b(?P<rest>[^\n]*)', re.M)
CMD_ARG_RE = re.compile(r'^(?:-{1,2}\S*|[./~\\*$"\'<]\S*|\S*[/\\]\S*|\S+\.(?:py|ps1|sh|js|mjs|ts|tsx|json|jsonl|ya?ml|html|'
                        r'css|toml|ini|cfg|md))')
CMD_SUB = frozenset(('add', 'apply', 'branch', 'build', 'checkout', 'ci', 'clean', 'commit', 'config', 'diff', 'fetch',
                     'init', 'install', 'log', 'ls-files', 'merge', 'pull', 'push', 'rebase', 'remote', 'run', 'show',
                     'stash', 'status', 'test', 'worktree'))
# BRIEF-LINT-SUB (CODEX-VERIFY 12-09 finding on row t_261209203235bf2721): CMD_SUB holds the tools' own words, so prose
# that uses one as a VERB filled the CHECK part - 'npm install is slow.' and 'git diff shows the change.' are sentences,
# not commands. After a subcommand a command carries arguments (a flag or a path, read before this) or bare technical
# words ('git push origin master', 'git stash list'); prose carries English function words and a full stop.
CMD_PROSE = frozenset(('is', 'are', 'was', 'were', 'be', 'been', 'am', 'and', 'or', 'but', 'the', 'a', 'an', 'of', 'to',
                       'in', 'on', 'for', 'from', 'with', 'without', 'that', 'this', 'these', 'those', 'it', 'its', 'as',
                       'so', 'if', 'then', 'than', 'will', 'would', 'can', 'could', 'must', 'should', 'may', 'has',
                       'have', 'had', 'does', 'do', 'did', 'not', 'no', 'never', 'because', 'while', 'when', 'where',
                       'how', 'why', 'very', 'really', 'just', 'still', 'also', 'always', 'often', 'sometimes'))
FILES_MIN_PATHS = 3


SHELL_OP_RE = re.compile(r'^(?:\d?[<>]{1,2}\S*|\|{1,2}|&&|;|&)$')


def _reads_as_args(tokens):
    """pure: do these words after a tool or its subcommand read as arguments, not as the rest of a sentence"""
    for t in tokens:
        if t.startswith('<<'):
            break                         # a heredoc opens a body of code, not this line's arguments: stop judging here
        if SHELL_OP_RE.match(t):
            continue                      # > file, 2>/dev/null, | wc -l: a pipe or a redirect is no English word
        w = t.strip('.,;:!?')
        if not w or w.lower() in CMD_PROSE:
            return False
        if t[-1] in '.,;:!?' and not CMD_ARG_RE.match(t):
            return False                  # a sentence's full stop, unless the word is a file's name
    return True


def is_cmd_line(line):
    """pure: is this line a command (a tool, then an argument that reads as one) - never prose that opens with a tool name"""
    m = CMD_LINE_RE.match(line or '')
    if not m:
        return False
    rest = (m.group('rest') or '').strip()
    if not rest:
        return True
    toks = rest.split()
    first = toks[0]
    if CMD_ARG_RE.match(first):
        return True
    if first.strip('.,;:').lower() not in CMD_SUB:
        return False
    return _reads_as_args(toks[1:])


def _has_cmd_line(text):
    return any(is_cmd_line(ln) for ln in (text or '').splitlines())


def _paths(text):
    """the distinct files a brief names (a path with a folder, or a script/code file at the root)"""
    out = set()
    for p in FILE_PATH_RE.findall(text or ''):
        if '/' in p or '\\' in p or p.endswith(('.py', '.ps1', '.sh', '.js', '.ts', '.html')):
            out.add(p)
    return out


def _has_files(text):
    return _filled(text, FILES_RE) or len(_paths(text)) >= FILES_MIN_PATHS


def _has_check(text):
    return _filled(text, CHECK_RE) or _filled(text, DONE_RE) or _has_cmd_line(text)


HAND_NEED = (('INTENT', lambda t: _filled(t, INTENT_RE), 'what the owner wants achieved now and why, in plain current terms'),
             ('FILES', _has_files, 'the files it touches and how to see it live: a FILES line, or the paths it changes'),
             ('CHECK', _has_check, 'the command that judges it, or a DONE WHEN line'))
QUOTE_START = ('"', "'", '>', '\u201c', '\u2018', '\u300c', '\u300e')
HAND_MIN_RUN = 300          # a run this long that is verbatim in the row's own note is the owner's message, copied
REFUSE_FIX = ('This is a lint, not a lock (B4L_RULES 0.4): write the part above on the brief and route again, or route with '
              '--force - nothing and nobody waits on it.')


def _label_bodies(text, rx):
    """every body under a label or heading of that name, up to the next label or heading (the pasted-INTENT tell reads
    them all: the brief's own INTENT and one carried in the route's why line)"""
    bodies, cur = [], None
    for line in (text or '').splitlines():
        if rx.match(line):
            if cur is not None:
                bodies.append('\n'.join(cur).strip())
            cur = []
            rest = _inline_rest(line)
            if rest:
                cur.append(rest)
            continue
        if cur is None:
            continue
        if line.lstrip().startswith('#') or re.match(r'^\s*(?:[-*]\s*)?\**[A-Z][A-Z -]{2,}\**\s*:', line):
            bodies.append('\n'.join(cur).strip())
            cur = None
            continue
        cur.append(line)
    if cur is not None:
        bodies.append('\n'.join(cur).strip())
    return [b for b in bodies if b]


def pasted_intent(text, notes=None, min_run=HAND_MIN_RUN):
    """why the INTENT is the owner's words pasted in, else '' (pure): it opens as a quoted block, or it holds a run of
    min_run+ characters that is verbatim in one of the row's own notes (the lead's copy of the message)"""
    for body in _label_bodies(text, INTENT_RE):
        first = next((ln.strip() for ln in body.splitlines() if ln.strip()), '')
        if first[:1] in QUOTE_START:
            return 'it opens as a quote (%r), which is a pasted block, not what the owner wants and why' % first[:60]
        for note in notes or []:
            note = (note or '').strip()
            if len(note) < min_run:
                continue
            for i in range(0, max(1, len(body) - min_run + 1), 40):
                run = body[i:i + min_run]
                if run.strip() and run in note:
                    return ('it holds a %d-character run copied verbatim from the row\'s own note (the message itself)'
                            % len(run))
    return ''


def hand_lint(text, notes=None, min_run=HAND_MIN_RUN):
    """the hand-off door: what the brief is refused for, each part named with its fix (pure, never raises)"""
    bad = []
    for name, ok, fix in HAND_NEED:
        try:
            filled = ok(text)
        except Exception:                                  # noqa: BLE001 - a lint never crashes a route
            filled = False
        if not filled:
            bad.append('%s (%s)' % (name, fix))
    why = pasted_intent(text, notes, min_run)
    if why:
        bad.append('INTENT pasted (%s)' % why)
    return bad


def hand_door(rid, hub, why='', log=print):
    """the door as the hand route sees it: (refusals, the text it read). An unreadable row is no refusal (fails open)"""
    try:
        task = (hub.call('/api/v2/tasks/' + rid) or {}).get('task') or {}
    except Exception:                                      # noqa: BLE001 - a routing door never stops routing on a read
        return [], ''
    if not isinstance(task, dict) or not task:
        return [], ''
    text = brief_text(task, hub) + chr(10) + split_heads(why or '')
    notes = [str(n.get('note') or '') for n in task.get('notes') or [] if isinstance(n, dict)]
    task_notes = [str(e.get('data', {}).get('note') or '') for e in task.get('events') or []
                  if isinstance(e, dict) and isinstance(e.get('data'), dict)]
    return hand_lint(text, notes + task_notes), text


def needs_existing(task):
    """pure: does this row need an EXISTING: line before a hand-off?"""
    title = str(task.get('title') or '')
    return (str(task.get('kind') or 'build') == 'build' and 'RSI-CARD' not in title
            and not title.startswith(('[LOOP]', 'VITALS-RED')) and '] VITALS-RED' not in title)


def is_visual(task):
    """pure: is this a look row (it then needs BEFORE screenshots)? area 'visual' or a look word in its title"""
    # BRIEF-HEADING (engine 11-25 01:3xZ): 'the phone, door and live-page checks' read as a look ('page' after a hyphen)
    # and was refused for want of BEFORE screenshots. A look word counts only as its own word, never inside live-page,
    # web-page or a file name
    task = task or {}                                  # AUDIT-FIX 1: a missing task is False, not AttributeError
    title = re.sub(r'\blive[ -]page\b', ' ', str(task.get('title') or ''), flags=re.I)  # 'live page' spaced = 'live-page'
    return str(task.get('area') or '') == 'visual' or bool(re.search(
        r'(?<![-\w./])(look|screen|page|tab|visual|dashboard)(?![-\w]|\.\w)', title, re.I))
    # CODEX-VERIFY 11-25 (4b0e63dd): 'Update screen.py' read as a look - a word followed by a file extension is a file


def brief_text(task, hub):
    """the row's brief: its brief FILE alone when it names one (AUDIT-FIX 5) - '' when that file is empty,
    whitespace-only, missing or unreadable, never the notes (history is not the brief). With no named file, its
    notes/events (best effort). A falsy note value (0/False) is kept, never read as missing (AUDIT-FIX 2)."""
    if not isinstance(task, dict):
        return ''
    rel = str(task.get('brief_rel') or '')
    if rel:
        try:
            import urllib.parse
            body = (hub.call('/api/artifacts/read?rel=' + urllib.parse.quote(rel)) or {}).get('body')
        except Exception:                                  # noqa: BLE001 - a named-but-unreadable file is '', not history
            return ''
        return str(body) if body is not None and str(body).strip() else ''
    parts = []
    for n in task.get('notes') or []:
        if isinstance(n, dict) and n.get('note') is not None:
            parts.append(str(n.get('note')))            # 0/False are values, not missing notes
    # GATES-V2 (mira's review 11-24): the live task detail carries its notes as events[].data.note, not notes[] - a complete
    # notes-only brief was refused; both shapes are read
    for e in task.get('events') or []:
        if isinstance(e, dict):
            data = e.get('data') if isinstance(e.get('data'), dict) else {}
            if data.get('note') is not None:
                parts.append(str(data.get('note')))
    return '\n'.join(parts)


def texts(rid, seat, why, title):
    """(row note, DM body) for one hand-off (pure)"""
    t = str(title or '').strip()
    why = '' if why is None else str(why)               # AUDIT-FIX 10: why=None is an empty why, never AttributeError
    why = why.strip()
    # ROUTE-LEAD-PICK-FORM (engine 11-23 02:4xZ, measured): 'ROUTED engine_helper: free-seat start-up is your lane' on
    # ALTAIR-START was overwritten 13 min later by the router's 'ROUTED engine: keep: lane engine', because agent_table
    # keeps a lead's hand-off only in its 'lead pick' form (LEAD_PICK_RE); the row came back to engine's hold.
    note = 'ROUTED %s: lead pick - %s' % (seat, why)
    # ROUTE-NO-REPLY (engine 11-30 ~3:2x AM local, measured: gemini_paid answered two routed FIX DMs with 'ANSWER FIX: ...
    # closed done' DMs to engine, 08:02Z and 08:20Z (3:02 and 3:20 AM local) - the rules send done/READY to the row only, and a
    # helper never DMs engine): the DM now says where the answer goes
    # READY-OWN-NOTE (engine 11-30 1:5x PM local, measured: orion's GUARD-WATCH-DUMP READY sat 40 min unlanded - its
    # 'READY <branch> <sha>' was the LAST line of a long evidence note, and the lander reads a READY only as a note's FIRST
    # line): the DM names the tool that posts it the way the lander reads it
    dm = ('FIX %s (%s): routed to you - %s. The brief, the measure-first step and the done-when are on the row. '
          'Report progress, READY and done ON THE ROW only; never DM engine back. Post READY with tools/ready_post.py '
          '(the lander reads READY only as the FIRST line of its own note).') % (
        rid, t[:110] if t else 'no title', why)
    return note, dm


RELEASED_RX = re.compile(r'^\s*(RELEASE|BLOCKED)\b', re.I)


def released_by(row, seat, hours=24, now=None):
    """the 'at' of the last status note `seat` wrote starting RELEASE or BLOCKED on this row within `hours`, else '' (pure).

    ROUTE-NOT-RELEASER (engine 12-02, measured): deneb released t_261202144654cbf53c at 17:14:13Z and idle_route routed
    it straight back through route() 63 s later; deneb then blocked it with nothing missing and held the lease - about
    3 h 46 min of a row nobody worked. A seat that gave a row up (or blocked it) is not offered it again by a router.
    """
    import time as _time
    from datetime import datetime as _dt
    now = _time.time() if now is None else now
    best, best_when = '', None
    for n in (row or {}).get('notes') or []:
        if str(n.get('kind') or '') != 'status' or str(n.get('by') or '') != seat:
            continue
        if not RELEASED_RX.match(str(n.get('note') or '')):
            continue
        at = str(n.get('at') or '')
        try:
            when = _dt.fromisoformat(at.replace('Z', '+00:00')).timestamp()
        except ValueError:
            continue
        # latest by PARSED time, never the string: '10:00+02:00' sorts after '09:00Z' but is earlier (08:00Z)
        if when > now - hours * 3600.0 and (best_when is None or when > best_when):  # AUDIT-FIX 7: exact hours-old is out
            best, best_when = at, when
    return best


def lease_over(claim, now=None):
    """ROUTE-HELD-UNTIL (CODEX-VERIFY on 99093d8c, :150): a lease is over when the hub marks it expired OR its 'until' has
    passed - a claim without the flag but with an old until is not a live holder (pure)"""
    import time
    from datetime import datetime
    if claim.get('expired'):
        return True
    until = str(claim.get('until') or '')
    try:
        t = datetime.fromisoformat(until.replace('Z', '+00:00')).timestamp()
    except ValueError:
        return False
    return t < (now if now is not None else time.time())   # AUDIT-FIX 9: exact 'until' is still held; over after it


def route(rid, seat, why, hub, dry=False, log=print, force=False, spill=False):
    """write the note and send the DM; the DM only after the note is on the row. -> (note, dm) sent"""
    seat = str(seat or '').strip()                     # AUDIT-FIX 6: an empty seat would send dm: and claim by=""
    if not seat:
        raise SystemExit('route_row: no seat - a routed row needs a seat name')
    task = (hub.call('/api/v2/tasks/' + rid) or {}).get('task') or {}
    if not task:
        raise SystemExit('route_row: no row %s on the board' % rid)
    # ROUTE-CLOSED (engine 11-29 ~9:3x PM local, measured): engine routed 8 rows that were already done; each got a ROUTED
    # note and its seat a FIX DM, then the claim was refused (HTTP 409 task is done) - 8 needless DMs and a STOP to
    # retract them. A done or void row is never routed: the work it needs goes on a NEW row (it says so, nothing is sent)
    status = str(task.get('status') or '').lower()     # AUDIT-FIX 11: a 'Done' row is closed too
    if status in ('done', 'void'):
        log('route_row: %s is %s - nothing routed, no note, no DM (a finding on a closed row goes on a new row)' % (rid, status))
        return None, None
    # ROUTE-HELD (engine 11-29 ~10:0x PM local, measured: engine routed BUBBLE-FLAG-AB to capella 1 min after the router gave
    # it to mira; capella got a FIX DM for a row it could not claim, then a STOP): a live lease held by ANOTHER seat is never
    # routed over - the holder is working it. An expired lease, or the seat's own, routes as before.
    claim = task.get('claim') if isinstance(task.get('claim'), dict) else {}
    holder = str(claim.get('by') or '')
    if holder and holder != seat and not lease_over(claim) and not force:
        log('route_row: %s is held by %s (a live lease) - nothing routed, no note, no DM (--force routes over it)' % (rid, holder))
        return None, None
    # AREA-ROUTE (engine 12-08): a seat outside the row owner's area is never routed it (each leader has its own seats);
    # --force routes anyway. Fails open on any error. AREA-SPILL (engine 12-10): spill=True (idle_route, a seat with no row in its own
    # area) skips only this check.
    if not force and not spill:
        try:
            _d = os.path.dirname(os.path.abspath(__file__))
            if _d not in sys.path:
                sys.path.insert(0, _d)
            import areas as _areas
            _ok, _why = _areas.allowed(task, seat, _areas.load())
        except Exception as e:                             # fail open (areas.py: a routing helper must never stop
            _ok, _why = True, ''                           # routing) - but said, never silent
            log('route_row: areas check unavailable (%s) - routing anyway (fail open)' % str(e)[:100])
        if not _ok:
            log('route_row: %s is %s for %s - nothing routed (--force routes anyway)' % (rid, _why, seat))
            return None, None
    # ROUTE-NOT-RELEASER (engine 12-02, measured on t_261202144654cbf53c: released by deneb at 17:14:13Z, routed back to
    # deneb 63 s later, then blocked with nothing missing - ~3 h 46 min lost): the seat that gave the row up is not
    # offered it again. --force still routes.
    _released_at = released_by(task, seat)
    if _released_at and not force:
        log('skip: %s - %s released it at %s (route another seat, or --force)' % (rid, seat, _released_at))
        return None, None
    # SPAWN-SCORE-DOOR (engine 12-09, kit exam case C9: a stealth model scoring 41 was used while one scoring 54 existed): a hard row (D3 and up) is
    # not handed to a seat whose last model scores more than 5 points under the census best free route for the row's kind (router.json, hourly); a
    # stale or unreadable router, or a model the router does not score, only warns; --force routes anyway. Fails open on any error, said.
    if not force:
        try:
            _d = os.path.dirname(os.path.abspath(__file__))
            if _d not in sys.path:
                sys.path.insert(0, _d)
            import spawn_score as _ss
            _v, _w = _ss.door_for(task, seat)
        except Exception as e:                             # fail open: a routing helper must never stop routing - but said, never silent
            _v, _w = 'warn', 'spawn door unavailable (%s) - routing anyway (fail open)' % str(e)[:100]
        if _w:
            log('route_row: %s' % _w)
        if _v == 'refuse':
            log('route_row: %s routed to nobody - nothing written, no DM (--force routes anyway)' % rid)
            return None, None
    missing = (brief_missing(brief_text(task, hub) + chr(10) + split_heads(why), is_visual(task))
               if needs_existing(task) else [])
    # BRIEF-WARN (engine 11-25 04:0xZ, the admin: self-blocking; the gate refused 3 of engine's own complete briefs that
    # night; research: briefs get a template that warns, never a refusal - Anthropic's multi-agent briefs, Ralph/AGENTS.md):
    # the row is routed, and the seat is told which lines the brief lacks, so it asks for them or reads the code first
    note, dm = texts(rid, seat, why, task.get('title'))
    if missing:
        warn = ('BRIEF-WARN: this brief lacks %s - before you change anything, find them yourself (what exists, what must '
                'stay, the one change, done-when%s) and write them on the row as your first note.'
                % (', '.join(missing), ', before screenshots' if 'BEFORE' in missing else ''))
        note, dm = note + '\n' + warn, dm + ' ' + warn
        log('route_row: %s brief lacks %s - routed with a BRIEF-WARN' % (rid, ', '.join(missing)))
    if dry:
        log('DRY note: ' + note)
        log('DRY dm to %s: %s' % (seat, dm))
        return note, dm
    hub.call('/api/v2/tasks/%s/update' % rid, {'note': note})
    hub.call('/api/message', {'channel': 'dm:' + seat, 'body': dm})
    # ROUTE-CLAIMS (engine 11-29 6:0x AM local, measured): a routed row kept assignee None - polaris was re-offered its own
    # commit's review for an hour after engine routed it to lyra, and the 3 rows routed to forge read 'nobody holds it'
    # until engine claimed them for forge by hand. The row is now claimed FOR the seat (an orchestrator's claim with by=),
    # which sets its assignee; a refusal (another seat's live lease, a row past todo, a caller that is not an
    # orchestrator) is said and never undoes the hand-off
    try:
        hub.call('/api/v2/tasks/%s/claim' % rid, {'by': seat, 'lease_s': ROUTE_LEASE_S})
        log('routed %s to %s: note written, DM sent, claimed for %s' % (rid, seat, seat))
    except (Exception, SystemExit) as e:                 # noqa: BLE001 - the note and the DM already went
        log('routed %s to %s: note written, DM sent; the claim for %s was refused (%s)' % (rid, seat, seat, str(e)[:100]))
    return note, dm


def _lint_cli(argv):
    """--lint <file> [--row <id>]: the hand-off door alone on one brief file; 0 clean, 5 refused (the exam's replay)"""
    def after(flag):
        for i, a in enumerate(argv):
            if a == flag:
                return argv[i + 1] if i + 1 < len(argv) else ''
        return ''
    path = after('--lint')
    if not path:
        print('route_row --lint: no file - route_row.py --lint <brief file> [--row <row id>]')
        return 2
    try:
        with open(os.path.expanduser(path), encoding='utf-8') as f:
            text = f.read()
    except OSError as e:
        print('route_row --lint: %s is unreadable (%s) - the door judges a written file' % (path, e))
        return 2
    notes = []
    rid = after('--row')
    if rid:
        sys.path.insert(0, os.path.join(HOME, 'B4L_CommandCenter'))
        try:
            import cc
            task = (cc.Hub('engine').call('/api/v2/tasks/' + rid) or {}).get('task') or {}
            notes = [str(n.get('note') or '') for n in task.get('notes') or [] if isinstance(n, dict)]
        except Exception as e:                             # noqa: BLE001 - the row's notes only widen the check
            print('route_row --lint: the row %s was not read (%s) - the pasted-run check ran on the file alone'
                  % (rid, str(e)[:80]))
    bad = hand_lint(text, notes)
    if not bad:
        print('route_row: the brief passes the hand-off door (INTENT, FILES, CHECK or DONE WHEN, no pasted INTENT)')
        return 0
    print('route_row: REFUSED - the brief is refused for: %s' % '; '.join(bad))
    print(REFUSE_FIX)
    return 5


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if '--lint' in argv:
        return _lint_cli(argv)
    args = [a for a in argv if not a.startswith('--')]
    if len(args) < 3 or any(not a.strip() for a in args[:3]):   # a blank positional is no row/seat/why
        print(__doc__)
        return 2
    sys.path.insert(0, os.path.join(HOME, 'B4L_CommandCenter'))
    import cc
    hub = cc.Hub('engine')
    if '--force' not in argv and no_brief(args[0], hub):
        print('route_row: %s REFUSED - the row has no brief at all (no brief_rel, and its notes hold under %d characters). '
              'ORDER: publish the brief file, set brief_rel, THEN route (a thin brief still routes with a BRIEF-WARN; '
              '--force routes anyway)' % (args[0], NO_BRIEF_MIN))
        return 3
    # BRIEF-LINT-DOOR: the hand route refuses a brief with no INTENT, FILES or CHECK/DONE WHEN, or with a pasted INTENT,
    # before a note or a DM exists (route() itself still only warns; --force routes anyway)
    if '--force' not in argv:
        bad, _text = hand_door(args[0], hub, args[2])
        if bad:
            print('route_row: %s REFUSED - the hand-off is refused for: %s' % (args[0], '; '.join(bad)))
            print(REFUSE_FIX)
            return 5
    sent = route(args[0], args[1], args[2], hub, dry='--dry' in argv, force='--force' in argv)
    return 0 if sent and sent[0] is not None else 4        # AUDIT-FIX 8: a route that sent nothing is not success


# NO-BRIEF-CLI (engine 12-01 ~9:2x AM local, measured: the third 'routed before its brief' that day - NO-BOTTLENECK-ALL was
# routed, then its 885-character brief note was refused by the hub, so the seat got a title only). The command line - engine
# routing by hand - refuses a row with NO brief at all; a thin brief still routes with its BRIEF-WARN (the admin's 11-25
# order: warn, never refuse a written brief), and route() itself, which other tools call, is unchanged.
NO_BRIEF_MIN = 200


def no_brief(rid, hub):
    """True when the row names no brief file and its notes hold under NO_BRIEF_MIN characters (an unreadable row: False)"""
    try:                                                   # AUDIT-FIX 3: brief_text is inside the guard too
        task = (hub.call('/api/v2/tasks/%s' % rid) or {}).get('task') or {}
        if not task or task.get('brief_rel'):
            return False
        return len(brief_text(task, hub).strip()) < NO_BRIEF_MIN
    except Exception:                                      # noqa: BLE001 - an unreadable row is routed as before
        return False


def selftest():
    ok = []

    def t(c, m):
        ok.append(bool(c))
        print('%s %s' % ('ok  ' if c else 'FAIL', m))

    class Hub:
        def __init__(self, task):
            self.task, self.calls = task, []

        def call(self, path, payload=None):
            self.calls.append((path, payload))
            return {'task': self.task} if payload is None else {'ok': True}
    h = Hub({'id': 't_1', 'title': '[D3] CONFIRM-RACE: stop a weekly confirm early',
             'notes': [{'note': 'EXISTING: the weekly confirm in tools/loop_v2.py - changed to stop early\nKEEP: its pass rule\nCHANGE ONLY: the early stop of a hopeless confirm\nDONE WHEN: a hopeless confirm stops early'}]})
    note, dm = route('t_1', 'engine_helper', 'its BEAT-FUTILITY code', h, log=lambda m: None)
    t(note == 'ROUTED engine_helper: lead pick - its BEAT-FUTILITY code',
      'the note is the router form the hold reads (ROUTED <seat>:)')
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import agent_table
    t(agent_table.lead_pick({'notes': [{'at': '2026-11-23T02:13:00Z', 'note': note}]}) == 'engine_helper',
      'ROUTE-LEAD-PICK-FORM: the router reads the note as a lead pick, so its next run keeps the seat')
    t(dm.startswith('FIX t_1 ([D3] CONFIRM-RACE') and 'on the row' in dm, 'the DM starts FIX, names the row and points at it')
    t('never DM engine back' in dm and 'ON THE ROW only' in dm,
      'ROUTE-NO-REPLY: the DM says progress, READY and done go on the row, never a DM back to engine')
    t('tools/ready_post.py' in dm and 'FIRST line of its own note' in dm,
      'READY-OWN-NOTE: the DM names ready_post.py and says a READY is the first line of its own note')
    t([c[0] for c in h.calls] == ['/api/v2/tasks/t_1', '/api/v2/tasks/t_1/update', '/api/message', '/api/v2/tasks/t_1/claim']
      and h.calls[2][1]['channel'] == 'dm:engine_helper', 'the note is written before the DM, the DM goes to the seat')
    t(h.calls[3][1] == {'by': 'engine_helper', 'lease_s': ROUTE_LEASE_S},
      'ROUTE-CLAIMS: the row is claimed FOR the seat after the note and the DM, so its assignee is the seat')

    class Refusing(Hub):
        def call(self, path, payload=None):
            if path.endswith('/claim'):
                self.calls.append((path, payload))
                raise RuntimeError('HTTP 409 held_by deneb')
            return Hub.call(self, path, payload)
    hr, said = Refusing(h.task), []
    route('t_1', 'lyra', 'why', hr, log=said.append)
    t([c[0] for c in hr.calls][-2:] == ['/api/message', '/api/v2/tasks/t_1/claim'] and 'claim for lyra was refused' in said[-1],
      'ROUTE-CLAIMS: a refused claim (another live lease) is said and never undoes the note and the DM')
    h2 = Hub({'id': 't_2', 'title': 'x', 'notes': [{'note': 'EXISTING: none (searched: git ls-files)\nKEEP: everything else as it is\nCHANGE ONLY: one new tool file\nDONE WHEN: the tool answers'}]})
    route('t_2', 's', 'why', h2, dry=True, log=lambda m: None)
    t(len(h2.calls) == 1, '--dry reads the row and writes nothing')
    # BRIEF-WARN (11-25, was EXISTING-FIRST's refusal): a thin brief is ROUTED, and the note and DM tell the seat which
    # lines are missing and to find them before changing anything
    h3 = Hub({'id': 't_3', 'title': '[D3] PHONE-DASH: a new tab', 'notes': [{'note': 'BRIEF: build a dashboard'}]})
    _n3, _d3 = route('t_3', 's', 'why', h3, log=lambda m: None)
    t(len(h3.calls) == 4 and 'BRIEF-WARN' in _n3 and 'EXISTING' in _n3 and 'BEFORE' in _d3,
      'BRIEF-WARN: a build brief with no EXISTING/KEEP is routed with a warning naming the lines, never refused')
    h4 = Hub({'id': 't_4', 'title': '[D3] RSI-CARD LZ1 Build a layer'})
    route('t_4', 's', 'why', h4, log=lambda m: None)
    t(len(h4.calls) == 4, 'EXISTING-FIRST: an RSI-CARD row is routed without the line (read, note, DM, claim)')
    t(EXISTING_RE.search('WHY: x\n- **EXISTING:** the main screen (MainActivity.kt) -> replaced') is not None
      and EXISTING_RE.search('nothing existing here') is None, 'EXISTING-FIRST: the line is found in a brief, not a mention')
    # BRIEF-GATE: the 11-24 PHONE-DASH brief (EXISTING but no KEEP) is refused; a full brief passes; headings count
    t(brief_missing('EXISTING: the main screen\n## Done when\nthe dashboard shows') == ['KEEP', 'CHANGE ONLY'],
      'BRIEF-GATE: a brief that names what exists but not what stays is refused (the 11-24 Dash case)')
    t(brief_missing('- **EXISTING:** Seats (MainActivity.kt)\nKEEP: the tiles, meters and seat cards\nCHANGE ONLY: the totals line\nDONE WHEN: the S23 shows it') == []
      and brief_missing('EXISTING: the router file\n## Keep\nall of it as it stands\n## Change only\nthe one key list\n## Done when\nthe chain reads it') == [],
      'BRIEF-GATE: KEEP and DONE WHEN count as lines or as headings')
    # GATES-V2 (mira's review): an empty label is no line; a visual row needs BEFORE; the live events[] note shape is read
    t(brief_missing('EXISTING:\nKEEP:\nCHANGE ONLY:\nDONE WHEN:') == ['EXISTING', 'KEEP', 'CHANGE ONLY', 'DONE WHEN'],
      'GATES-V2: empty labels (a blank template) are not the lines')
    full = 'EXISTING: the Seats screen\nKEEP: tiles, meters, cards\nCHANGE ONLY: the totals line\nDONE WHEN: the S23 shows tiles'
    look = '\nSTYLE: the flat wireframe of the live page, its :root tokens\nSIZE: each box at most a quarter of the screen'
    t(brief_missing(full + look, visual=True) == ['BEFORE']
      and brief_missing(full + look + '\nBEFORE: s23_169.png, honor_169.png', True) == [],
      'GATES-V2: a visual row needs BEFORE screenshots')
    # VISUAL-BRIEF-STYLE (retro 11-29): a look brief names its STYLE and its SIZE too; a build row that is no look does not
    t(brief_missing(full + '\nBEFORE: s23_169.png, honor_169.png', True) == ['STYLE', 'SIZE']
      and brief_missing(full + '\nBEFORE: s23_169.png, honor_169.png' + look, True) == [] and brief_missing(full) == [],
      'VISUAL-BRIEF-STYLE: a look brief without STYLE and SIZE lines is warned for both; a plain build is not')
    t(brief_text({'events': [{'data': {'note': full}}]}, None).count('KEEP: tiles') == 1,
      'GATES-V2: a brief in the live events[].data.note shape is read (it was refused)')
    # BRIEF-HEADING (11-25 01:3xZ: three of engine's own briefs refused): '## EXISTING' is the line; 'live-page' is no look
    hb = ('## EXISTING\n- tools/uptime.py (landed 2090b22e): OWNERS, one checker per thing\n## KEEP\nEvery other checker as '
          'landed\n## CHANGE ONLY\n1. phones: read agent_ctl.enrolled_phones\n## DONE WHEN\nthe selftest has a plant for each')
    t(brief_missing(hb) == [], 'BRIEF-HEADING: a brief written with ## headings (EXISTING too) passes')
    # ROUTE-BRIEF-WHY: the 11-27 shape - a full brief on one line, headings mid-line - passes once split; as it was, it lacked all four
    one = ('INTENT: the Map lacks the hub. EXISTING: hub_app.py and the app inventory KEEP: site row t_x and system_graph.py '
           'CHANGE ONLY: write records/system_inventory_hub.json DONE WHEN: every live route is in it with status')
    t(brief_missing(one) == ['EXISTING', 'KEEP', 'CHANGE ONLY', 'DONE WHEN'] and brief_missing(split_heads(one)) == []
      and split_heads('we keep: the tiles') == 'we keep: the tiles',
      'ROUTE-BRIEF-WHY: a one-line brief with inline headings passes once split; a lower-case keep: in prose is not split')

    class _Hub:
        def call(self, path, body=None):
            return {'task': {'id': 't_x', 'kind': 'build', 'title': '[D2] X: build a thing', 'notes': []}} if '/tasks/t_x' == path[-10:] else {}
    _n, _d = route('t_x', 'mira', one, _Hub(), dry=True, log=lambda *_a: None)
    t('BRIEF-WARN' not in _n, 'ROUTE-BRIEF-WHY: route() reads the brief it is given (its why), so a full inline brief draws no false BRIEF-WARN')
    t(not is_visual({'title': '[D3] UPTIME-OWNER-2: the phone, door and live-page checks read the real thing'})
      and is_visual({'title': '[D3] PHONE-DASH: make the main screen a dashboard'}) and is_visual({'title': 'x', 'area': 'visual'}),
      "BRIEF-HEADING: 'live-page' in a title is no look; 'main screen' and area visual are")
    t(not is_visual({'title': 'Update screen.py and page.kt'}) and is_visual({'title': 'fix the main screen.'}),
      'BRIEF-HEADING (CODEX-VERIFY): a look word with a file extension is a file; one ending a sentence is still a look')
    # ROUTE-NOT-RELEASER (row t_261202203046578d79): the seat that gave the row up is refused for 24 h, another seat
    # still routes, --force overrides - the plant goes red without released_by() and route()'s skip.
    import time as _t
    _now = _t.time()
    _released = _t.strftime('%Y-%m-%dT%H:%M:%SZ', _t.gmtime(_now - 60))
    _blocked = _t.strftime('%Y-%m-%dT%H:%M:%SZ', _t.gmtime(_now - 25 * 3600))
    _rel = {'id': 't_2', 'title': '[D3] STUDY x: a row', 'notes': [
        {'at': _blocked, 'by': 'deneb', 'kind': 'status', 'note': 'BLOCKED - waiting on the phones (25 h ago)'},
        {'at': _released, 'by': 'deneb', 'kind': 'status', 'note': 'RELEASE - blocked on the phones reading sources'},
        {'at': _released, 'by': 'mira', 'kind': 'note', 'note': 'RELEASE is only a status kind'}]}
    t(released_by(_rel, 'deneb') == _released,
      'ROUTE-NOT-RELEASER: the helper returns the last RELEASE/BLOCKED status note of that seat within 24 h')
    t(released_by(_rel, 'mira') == '' and released_by(_rel, 'altair') == '',
      'ROUTE-NOT-RELEASER: only the seat that wrote it, and only kind status - prose mentioning RELEASE is not one')
    t(released_by({'notes': [{'at': _blocked, 'by': 'deneb', 'kind': 'status', 'note': 'BLOCKED - x'}]}, 'deneb') == '',
      'ROUTE-NOT-RELEASER: a note older than 24 h does not bind the seat')
    _h = Hub(dict(_rel))
    _n, _d = route('t_2', 'deneb', 'the same row back', _h, log=lambda m: None)
    t(_n is None and _d is None and [c[0] for c in _h.calls] == ['/api/v2/tasks/t_2'],
      'ROUTE-NOT-RELEASER: route() refuses the releaser - only the task read, no note, no DM, no claim')
    _logs = []
    route('t_2', 'deneb', 'the same row back', Hub(dict(_rel)), log=_logs.append)
    t(_logs and _logs[0] == 'skip: t_2 - deneb released it at %s (route another seat, or --force)' % _released,
      'ROUTE-NOT-RELEASER: the skip line names the row, the seat and the time')
    _n3, _ = route('t_2', 'altair', 'another seat', Hub(dict(_rel)), log=lambda m: None)
    t(bool(_n3) and _n3.startswith('ROUTED altair:'), 'ROUTE-NOT-RELEASER: another seat still routes the row')
    _n4, _ = route('t_2', 'deneb', 'forced', Hub(dict(_rel)), log=lambda m: None, force=True)
    t(bool(_n4) and _n4.startswith('ROUTED deneb:'), 'ROUTE-NOT-RELEASER: --force still routes the releaser')
    # BRIEF-LINT-DOOR (KIT-FREEZE 12-09, cases C8 + H04): the hand route refuses the hand-off parts a brief lacks, and an
    # INTENT that is the owner's message pasted in. Each plant goes red without hand_lint and the door in main().
    import tempfile as _tf
    good = ('INTENT: the owner wants a waiting READY to show its place in line, so it is never assumed lost.\n'
            'FILES: tools/land_queue.py and the live page panel that reads it\n'
            'CHECK: python -X utf8 -B tools/land_queue.py --selftest\n')
    t(hand_lint(good) == [], 'BRIEF-LINT-DOOR: a brief with INTENT, FILES and CHECK passes the door')
    no_files = good.replace('FILES: tools/land_queue.py and the live page panel that reads it\n', '')
    t([b.split(' (')[0] for b in hand_lint(no_files)] == ['FILES'],
      'BRIEF-LINT-DOOR (C8): a brief with no FILES is refused, and the refusal names FILES')
    t([b.split(' (')[0] for b in hand_lint(good.split(chr(10), 1)[1])] == ['INTENT'],
      'BRIEF-LINT-DOOR: a brief with no INTENT is refused, named')
    t(hand_lint(good.replace('CHECK: python -X utf8 -B tools/land_queue.py --selftest',
                             'DONE WHEN: the live page shows each waiting READY with its place')) == [],
      'BRIEF-LINT-DOOR: a DONE WHEN line is the CHECK part (rule 5.7 names either)')
    t(hand_lint('## Intent\nshow the place in line to the owner on the live page, so a wait is visible\n## Files\ntools/x.py\n'
                '## Check\npython x.py --selftest') == [],
      'BRIEF-LINT-DOOR: headings (## Intent, ## Files, ## Check) are the parts too')
    one_line = ('INTENT: the owner wants the place in line shown. FILES: tools/x.py CHECK: python x.py --selftest')
    t(hand_lint(one_line) != [] and hand_lint(split_heads(one_line)) == [],
      'BRIEF-LINT-DOOR: a one-line brief with inline parts passes once split_heads puts each on its own line')
    _quoted = hand_lint(good.replace(good.splitlines()[0], 'INTENT: "i have no idea whats happening with my rows"'))
    t([b.split(' (')[0] for b in _quoted] == ['INTENT pasted'] and 'opens as a quote' in _quoted[0],
      'BRIEF-LINT-DOOR (H04): an INTENT that opens as a quote is refused as a pasted block')
    _msg = 'the owner said: ' + ('i want the queue to show where my row sits, it has been sitting there for hours ' * 6)
    _pasted = hand_lint(good.replace(good.splitlines()[0], 'INTENT: ' + _msg), [_msg])
    t([b.split(' (')[0] for b in _pasted] == ['INTENT pasted'] and 'copied verbatim' in _pasted[0],
      'BRIEF-LINT-DOOR (H04): an INTENT holding a long run copied from the row note is a pasted block')
    t(pasted_intent('INTENT: the owner wants the place in line shown, a fact we state in our own words\n'
                    'FILES: tools/x.py\nCHECK: python x.py', [_msg]) == '',
      'BRIEF-LINT-DOOR: an INTENT in our own words is no pasted block even when the row note holds the message')
    with _tf.TemporaryDirectory() as _d:
        _p = os.path.join(_d, 'brief.md')
        with open(_p, 'w', encoding='utf-8') as _f:
            _f.write(no_files)
        t(_lint_cli(['--lint', _p]) == 5, 'BRIEF-LINT-DOOR: --lint refuses a brief with no FILES (exit 5)')
        with open(_p, 'w', encoding='utf-8') as _f:
            _f.write(good)
        t(_lint_cli(['--lint', _p]) == 0, 'BRIEF-LINT-DOOR: --lint passes a full brief (exit 0)')
        t(_lint_cli(['--lint']) == 2, 'BRIEF-LINT-DOOR: --lint with no file says how to call it (exit 2)')
    t('B4L_RULES 0.4' in REFUSE_FIX, 'BRIEF-LINT-DOOR: the refusal says it is a lint, not a lock (rule 0.4)')
    print('ROUTE_ROW SELFTEST: %d of %d' % (sum(ok), len(ok)))
    return 0 if all(ok) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
