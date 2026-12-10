#!/usr/bin/env python3
"""codex_answer_rows.py - CODEX-ANSWER: a landed row's unanswered CODEX-VERIFY FAIL becomes ONE routed board row.

Measured 11-28/11-29 (engine): 22, then 27, landed rows carried a CODEX-VERIFY FAIL that nobody answered, and engine turned
them into work by hand (the 'CODEX-ANSWER cv-<tool>' rows of 11-29 03:1xZ). lead_queue's CODEX-ON-LAND (from_landed,
polaris fa12a8d2) already FINDS them - one MINE line each in engine's queue. This tool is the hand that ends that step, so
the RSI loop feeds itself from code review.

REUSE-CHECKED: lead_queue.py finds the rows (from_landed is called here as it is, never edited); codex_verify.py files a
VERIFY-FIX row only when its FAIL arrives AFTER the land (the 35 rows of 11-29 had their FAIL first, so it filed none);
route_row.py is the hand-off (called as it is); agent_table, fleet_waste, mira_seat and verify_frozen route, meter or
review other things. None makes a row of an unanswered landed FAIL, so this is a new tool that only joins those three.

    python -X utf8 -B tools/codex_answer_rows.py            the pass (the job, every 15 min): files and routes the rows
    python -X utf8 -B tools/codex_answer_rows.py --dry      the same reading; writes nothing (no row, note, DM or state)
    python -X utf8 -B tools/codex_answer_rows.py --job-row  the jobs.json row for this pass (the lead adds it)
    python -X utf8 -B tools/codex_answer_rows.py --selftest plants on a fake hub (never the live hub)

WHICH FAIL. lead_queue.from_landed's own rows (landed in the last 24 h, newest verifier record FAIL, no FIX round, DECIDED
or later PASS after it), then on the row's own notes:
  - its NEWEST CODEX-VERIFY verdict note is FAIL (a later PASS, SKIPPED or ERROR note leaves it be);
  - nothing answers it after its time: lead_queue's rule, plus the answers that rule misses, each measured on the 35
    landed FAIL rows of 11-29 03:4xZ - an 'ANSWER ...' note (ROW-WAITS: 'ANSWER to CODEX-VERIFY 02:01:55Z ... fixed by
    ROW-WAITS-3'), a seat's reply that names the verdict ('THE TWO CODEX-VERIFY FINDINGS ON YOUR REOPEN-FRESH ARE
    FIXED'), a new READY of another sha (a FIX round), codex_verify's 'VERIFY-FIX filed' marker, this tool's own marker,
    and a board row made after the FAIL whose title names the row or its sha with CODEX-ANSWER, VERIFY-FIX or
    CODEX-VERIFY (engine's hand-made 'CODEX-ANSWER cv-stream-switch: ... FAIL on t_2611282125282d822e');
  - it is older than AGE_S (30 min: the sender's own window to answer it first).
HELD (read again next pass, never marked): a row whose PROBLEM key is a DECLARED PAUSE (fail_signal.declared_pauses(),
the reading idle_route uses), a READY sender the admin paused (lead_scorecard.paused_seats), a chain past CHAIN_MAX (an
answer row of an answer row: lead_queue still lists it, so the lead decides), and every row past MAX_PER_PASS (logged).
ONE ROW PER FAIL. The state file (STATE) keys each FAIL by row, sha and its verifier record's time, and is written the
moment the row is created, before any note or DM. The landed row gets a marker note too ('CODEX-ANSWER filed <row> ...
DECIDED: ...'), which lead_queue reads as the answer, so the MINE line leaves engine's queue.
THE ROW. 'CODEX-ANSWER <row id>: <the first finding, short>' in the landed row's lane and fleet. Its first note is the
brief: every finding, the judged and the landed sha, the file:line, EXISTING / KEEP / CHANGE ONLY / DONE WHEN, and any open
PROBLEM row on the same file. Then route_row.route() writes the ROUTED note and the FIX DM to the READY's sender - the
branch's seat ('READY polaris/t_x <sha>' is polaris, though the hub records that note as engine's). When the sender is the
lead itself the row gets the ROUTED note and no DM (a DM to oneself costs the lead a turn).
Exit 0 on a good pass; 1 when the board could not be read - named, never read as 'no rows'.
"""
import hashlib
import json
import os
import re
import sys
import time
from state_io import replace as _safe_replace

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
HOME = os.path.expanduser('~')
CC_DIR = os.path.join(HOME, 'B4L_CommandCenter')
ENG = os.path.join(HOME, 'B4L', 'agents', 'engine')
STATE = os.path.join(ENG, 'state', 'codex_answer_rows.json')
LEAD = 'engine'
AGE_S = 1800                    # a FAIL younger than this is the sender's to answer first
MAX_PER_PASS = 10               # rows filed in one pass at most; the rest are logged and wait for the next pass
CHAIN_MAX = 2                   # answer rows deep: the FAIL of an answer row of an answer row goes to the lead
KEEP_S = 7 * 86400              # state entries are kept a week (the window they guard is a day)
READ_BUDGET_S = 240             # the row reads of one pass, all together (a 15-min job with a 600 s limit)
READ_TIMEOUT_S = 20
SNAP_MAX_S = 1800               # the board copy this old at most; else board_snapshot's own bounded hub read
BOARD_BUDGET_S = 180
TITLE_MAX = 120                 # the hub keeps 120 characters of a title
PREFIX = 'CODEX-ANSWER '
MARK = 'CODEX-ANSWER filed'
JOB_ROW = {'name': 'codex_answer_rows', 'owner': 'engine', 'every': 900, 'limit': 600,
           'argv': ['{PY}', '-X', 'utf8', '-B', 'tools/codex_answer_rows.py'],
           'cwd': '{HOME}/Desktop/bull4life_engine_v9', 'enabled': True, 'net': True,
           'why': ("CODEX-ANSWER (engine 11-29): every landed row whose newest CODEX-VERIFY note is FAIL with no answer "
                   "after it for 30 min gets ONE row 'CODEX-ANSWER <row>: <first finding>' routed to its READY's sender "
                   "through route_row (note + FIX DM); one row per FAIL (state/codex_answer_rows.json), at most 10 a pass, "
                   "never a row on a declared pause. lead_queue's CODEX-ON-LAND finds them; this files them.")}

VERDICT_RX = re.compile(r'^CODEX-VERIFY\s+(\S+)\s+(PASS|FAIL|SKIPPED|ERROR|TIMEOUT|UNCLEAR)\s+in\s+\d+\s*s'
                        r'(?:\s+\S+\s+sha\s+([0-9a-f]{7,40}))?')
READY_RX = re.compile(r'^READY\s+(\S+)\s+([0-9a-f]{7,40})\b')
LANDED_RX = re.compile(r'^LANDED\s+(\S+)\s+([0-9a-f]{7,40})(?:\s+as\s+([0-9a-f]{7,40}))?')
FILE_LINE_RX = re.compile(r'([A-Za-z0-9_][A-Za-z0-9_./\\-]*\.[A-Za-z0-9]+):(\d+)')
HEX_RX = re.compile(r'\b[0-9a-f]{7,40}\b')
SEAT_RX = re.compile(r'^[a-z][a-z0-9_]{1,40}$')
TAG_RX = re.compile(r'^\s*\[D\d\]\s*')
ANSWER_ROW_RX = re.compile(r'CODEX-ANSWER|VERIFY-FIX|CODEX-VERIFY', re.I)
# the notes jobs write on their own (the lander, the router, the follow job, the phones' reviews, the meters, fail_signal):
# none of them is a seat answering a verdict, even when its text names one
AUTO_NOTES = ('LANDED ', 'HEAL-LANDED', 'ROUTED ', 'ROW-FOLLOW', 'PHONE-REVIEW', 'METER ', 'reopened', 'REOPENED',
              'the cluster came back', 'BRIEF SET')


def _iso(t):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t))


_EPOCH_RX = re.compile(r'^(\d{4})-(\d{2})-(\d{2})[T ](\d{2}):(\d{2}):(\d{2})(?:\.(\d+))?\s*(Z|[+-]\d{2}:?\d{2})?$')


def _epoch(txt):
    """the epoch of a stamp, honouring its offset in every spelling (+05:00, +0500, a space before the
    offset, any fraction width, Z) on every Python version - fromisoformat's spellings vary by version
    and the old [:19] slice silently read an offset stamp as UTC; None when the stamp does not parse"""
    import calendar
    m = _EPOCH_RX.match(str(txt or '').strip())
    if not m:
        return None
    y, mo, d, h, mi, s = (int(m.group(i)) for i in range(1, 7))
    frac = float('0.' + m.group(7)[:6]) if m.group(7) else 0.0
    off = m.group(8)
    shift = 0
    if off and off != 'Z':
        sign = 1 if off[0] == '+' else -1
        digits = off[1:].replace(':', '')
        shift = sign * (int(digits[:2]) * 3600 + int(digits[2:]) * 60)
    try:
        return calendar.timegm((y, mo, d, h, mi, s, 0, 0, 0)) - shift + frac
    except (ValueError, OverflowError):
        return None


def _at_key(txt):
    """a comparable sort key for a stamp: its epoch (offsets honoured), else -inf. Equal instants spelled
    differently ('12:00+05:00' vs '07:00Z') TIE - the old (epoch, raw-string) tuple ordered them by notation,
    so a simultaneous note read as later than the FAIL it accompanied and an equal-instant READY was excluded""" 
    e = _epoch(txt)
    return e if e is not None else float('-inf')


def same_sha(a, b):
    """two sha spellings of one commit (either a prefix of the other, 7+ hex characters) (pure)"""
    a, b = str(a or '').lower(), str(b or '').lower()
    hexd = '0123456789abcdef'
    return (len(a) >= 7 and len(b) >= 7 and all(c in hexd for c in a) and all(c in hexd for c in b)
            and (a.startswith(b) or b.startswith(a)))


def notes_of(task):
    """[{at, by, note}] oldest first: the row's events' data.note (the live shape), else its notes list (pure)"""
    out = []
    for e in (task or {}).get('events') or []:
        d = e.get('data') if isinstance(e, dict) and isinstance(e.get('data'), dict) else {}
        n = str(d.get('note') or '').strip()
        if n:
            out.append({'at': str(e.get('at') or ''), 'by': str(e.get('by') or ''), 'note': n})
    if not out:
        for n in (task or {}).get('notes') or []:
            if isinstance(n, dict) and str(n.get('note') or '').strip():
                out.append({'at': str(n.get('at') or ''), 'by': str(n.get('by') or ''), 'note': str(n['note']).strip()})
    return sorted(out, key=lambda n: _at_key(n['at']))


def verdict_of(text):
    """(model, verdict, sha, [finding lines]) of a verifier note (codex_verify.note_text's form), None otherwise (pure)"""
    lines = str(text or '').strip().splitlines()
    m = VERDICT_RX.match(lines[0].strip()) if lines else None
    if not m:
        return None
    return m.group(1), m.group(2), m.group(3) or '', [ln.strip() for ln in lines[1:] if ln.strip()]


def newest_verdict(notes):
    """(note, verdict tuple) of the newest verifier note, (None, None) when the row has none (pure)"""
    got = [(n, verdict_of(n['note'])) for n in notes or []]
    got = [(n, v) for n, v in got if v]
    return got[-1] if got else (None, None)


def _retracted(notes, fail_at):
    """True when the newest resolution word after the FAIL is a denial: an affirmation ('fixed in <sha>') followed
    by a later 'are not fixed' is retracted, and a denial followed by a fresh affirmation is not (pure)"""
    import lead_queue as LQ
    if _epoch(fail_at) is None:
        return False                       # an unparseable FAIL stamp proves no note is after it
    post = [n for n in notes or [] if _at_key(n.get('at')) > _at_key(fail_at)]
    post.sort(key=lambda n: _at_key(n.get('at')))
    verdict = None
    for n in post:
        up = str(n.get('note') or '').upper()
        if LQ._resolution_denied(up):
            verdict = True
        elif re.search(r'\b(FIXED|APPLIED|RESOLVED|DISMISSED|ANSWERED|LANDED|MERGED|CLOSED)\b', up):
            verdict = False
    return verdict is True


def answer_after(notes, fail_at, sha, rid='', rows=None):
    """why the FAIL of `fail_at` is answered, '' when nothing answers it (pure; `rows` the board copy)"""
    import lead_queue as LQ
    if _epoch(fail_at) is None:
        return ''                          # an unknown FAIL time answers nothing: the -inf key used to let any
    retracted = _retracted(notes, fail_at)  # pre-FAIL answer row count as answering this FAIL
    if LQ._answer_after(notes, fail_at) and not retracted:
        return 'a FIX round, a DECIDED or a later PASS after it (lead_queue CODEX-ON-LAND)'
    for n in notes or []:
        if _at_key(n['at']) <= _at_key(fail_at):
            continue
        text = n['note'].lstrip()
        up = text.upper()
        if verdict_of(text):
            continue                                    # a later verdict: a PASS is lead_queue's answer above
        m = READY_RX.match(text)
        if m:
            if sha and not same_sha(m.group(2), sha):
                return 'a new READY %s after it (a FIX round)' % m.group(2)[:12]
            continue                                    # the same sha posted again answers nothing
        # ANSWER-JOB-PROSE (engine 11-29 5:3x AM local, measured): 'an ANSWER note' and 'a reply that names the verdict'
        # called 3 FAILs answered that were not - a LATER saying 'are not fixed', polaris's ANSWER naming which sha to land.
        # A prose reply now answers only when lead_queue's prose rule passes it (its first sentence affirms a resolution
        # its negation rules accept), so the job and the queue read one answer the same way
        prose = LQ.prose_answer([n], fail_at, sha) if (up.startswith('ANSWER') or 'CODEX-VERIFY' in up) else ''
        if prose and not retracted:
            return prose
        if MARK.upper() in up or 'VERIFY-FIX FILED' in up:
            return 'a fix row was filed for it (%s)' % text[:70]
        if text.startswith(AUTO_NOTES):
            continue
    for t in rows or []:
        tid, title = str(t.get('id') or ''), str(t.get('title') or '')
        if not tid or tid == rid or not ANSWER_ROW_RX.search(title) or _at_key(t.get('created_at')) <= _at_key(fail_at):
            continue
        if (rid and rid in title) or (sha and any(same_sha(h, sha) for h in HEX_RX.findall(title))):
            return 'answered by the row %s (%s)' % (tid, title[:70])
    return ''


def ready_sender(notes, sha, fail_at, task, roster=None, lead=LEAD):
    """(seat, how): who sent the READY the verifier judged - its branch's seat (the hub records ready_post's note as
    engine's, so the note's author is not the sender), else the row's assignee, else the note's author, else the lead"""
    readys = [(n, m.group(1), m.group(2)) for n in notes or [] for m in [READY_RX.match(n['note'].lstrip())] if m]
    before = [r for r in readys if _at_key(r[0]['at']) <= _at_key(fail_at)]   # a READY after the FAIL judged an earlier sha: never the sender
    pick = next((r for r in reversed(before) if sha and same_sha(r[2], sha)), None) or (before[-1] if before else None)
    known = (lambda s: bool(s) and SEAT_RX.match(s) is not None and (roster is None or s in roster))   # noqa: E731
    if pick and '/' in pick[1] and known(pick[1].split('/', 1)[0]):
        return pick[1].split('/', 1)[0], 'the branch of its READY (%s)' % pick[1]
    a = str((task or {}).get('assignee') or '').strip()
    if known(a):
        return a, "the row's assignee"
    if pick and known(pick[0]['by']):
        return pick[0]['by'], "the READY note's author"
    return lead, 'no READY sender found: the lead'


def landed_of(notes):
    """(branch, sha, master sha) of the newest LANDED note, ('', '', '') when none: the pick is the LANDED note
    with the greatest stamp, however the notes are ordered (pure)"""
    best, hit = None, None
    for n in notes or []:
        m = LANDED_RX.match(n['note'].lstrip())
        if m and (best is None or _at_key(n.get('at')) > _at_key(best.get('at'))):
            best, hit = n, m
    return (hit.group(1), hit.group(2), hit.group(3) or '') if hit else ('', '', '')


def first_finding(findings, cut=200):
    """(short text, file, line) of the verifier's first finding (pure)"""
    f = next((x for x in findings or [] if str(x).strip()), '')
    m = FILE_LINE_RX.search(f)
    short = re.sub(r'\s+', ' ', f).strip() or '(the verifier gave no finding line)'
    if len(short) > cut:
        short = short[:cut - 3].rstrip() + '...'
    return short, (m.group(1) if m else ''), (m.group(2) if m else '')


def title_for(rid, findings):
    head = '%s%s: ' % (PREFIX, rid)
    short, _f, _l = first_finding(findings, cut=max(20, TITLE_MAX - len(head)))
    return (head + short)[:TITLE_MAX]


def problem_key(title):
    """the key of a 'PROBLEM <key>: ...' title (fail_signal's own pattern), '' for any other row (pure)"""
    import fail_signal as FS
    m = FS.PROBLEM_RX.match(TAG_RX.sub('', str(title or '')))
    return m.group(1) if m else ''


def open_problem_rows(rows, path):
    """['<id> (PROBLEM <path>)'] for each open PROBLEM row on the file a finding names (pure)"""
    if not path:
        return []
    out = []
    for t in rows or []:
        if str(t.get('status') or '') in ('todo', 'claimed', 'running', 'blocked') and problem_key(t.get('title')) == path:
            out.append('%s (PROBLEM %s)' % (t.get('id'), path))
    return out


def depth_of(rid, title, state):
    """how many answer rows deep this row already is: this tool's own record, else 1 for a hand-made answer row"""
    for e in (state.get('filed') or {}).values():
        if e.get('row') == rid:
            return int(e.get('depth') or 1)
    t = TAG_RX.sub('', str(title or ''))
    return 1 if (re.match(r'(CODEX-ANSWER|VERIFY-FIX)\b', t) or 'CODEX-VERIFY' in t.upper()) else 0


def brief(rid, task, model, fail_at, vsha, findings, landed, seat, how, age_s, problems):
    """the new row's first note: everything the seat needs, and the four lines route_row's BRIEF-GATE reads (pure)"""
    branch, lsha, msha = landed
    findings = findings or []
    _s, path, line = first_finding(findings)
    where = '%s:%s' % (path, line) if path else 'no file:line named'
    out = ['CODEX-ANSWER (filed by tools/codex_answer_rows.py): the independent verifier failed the LANDED row %s and '
           'nobody answered it in %d min.' % (rid, age_s // 60),
           'ROW: %s - %s' % (rid, str(task.get('title') or '')[:120]),
           'VERDICT: CODEX-VERIFY %s FAIL at %s on sha %s, %d finding(s); the first at %s'
           % (model, fail_at, (vsha or '?')[:12], len(findings), where),
           'LANDED: %s %s as %s on master; the READY was sent by %s (%s)'
           % (branch or '?', (lsha or '?')[:12], (msha or '?')[:12], seat, how)]
    if vsha and lsha and not same_sha(vsha, lsha):
        out.append('NOTE: the verifier judged %s but the row landed %s - first check each finding still holds on master'
                   % (vsha[:12], lsha[:12]))
    out.append("FINDINGS (the verifier's own words):")
    out += ['%d. %s' % (i, f) for i, f in enumerate(findings, 1)] or ['(the verifier gave no finding line)']
    out += ['EXISTING: the code %s landed on master (%s); %s is where the first finding points'
            % (rid, (msha or lsha or '?')[:12], where),
            'KEEP: everything %s landed that no finding names, and its own tests green' % rid,
            "CHANGE ONLY: the code each finding names - one fix per real finding, each with a test that fails on master "
            "for the finding's input and passes after",
            'DONE WHEN: every finding is fixed and landed (READY on this row), or answered on this row as '
            "'DECIDED: not a bug - <the input that shows it>'"]
    if problems:
        out.append('ALSO OPEN: %s counts this FAIL on %s too; one fix can close both' % (', '.join(problems), where))
    return '\n'.join(out)


def before_line(title):
    """route_row reads a title with a look word ('page', 'screen', ...) as a look row that needs BEFORE pictures; a
    verifier's finding is code, so such a brief says so in the line route_row reads ('' for any other title)"""
    import route_row as RR
    if not RR.is_visual({'title': title}):
        return ''
    return ('BEFORE: no screen picture - the findings are code a verifier named; a fix that changes a screen takes its '
            'before pictures itself')


# -- the state: one row per FAIL ----------------------------------------------------------------------------------------
def fail_key(rid, r):
    return '%s|%s|%s' % (rid, str((r or {}).get('sha') or '')[:12], str((r or {}).get('at') or ''))


def _state_keep(part, v, now):
    """whether a state entry survives the load: a pending filed entry always (the retry loop needs it, stamp or
    not - a corrupt stamp must not lose a row whose notes never went through); any other entry only while recent
    and stamped (an unstamped seen/done entry would age zero forever) (pure)"""
    if part == 'filed' and not v.get('done'):
        return True
    at = _epoch(v.get('at'))
    if at is None:
        return False
    return 0 <= now - at <= KEEP_S


def load_state(path, now):
    try:
        with open(path, encoding='utf-8') as f:
            st = json.load(f)
    except (OSError, ValueError):
        st = {}
    st = st if isinstance(st, dict) else {}
    out = {}
    for part in ('filed', 'seen'):
        d = st.get(part) if isinstance(st.get(part), dict) else {}
        out[part] = {k: v for k, v in d.items() if isinstance(v, dict) and _state_keep(part, v, now)}
    return out


def save_state(st, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(st, f, indent=1, sort_keys=True)
    _safe_replace(tmp, path)


# -- the hub ------------------------------------------------------------------------------------------------------------
def read_task(hub, rid):
    r = hub.call('/api/v2/tasks/%s' % rid, tries=2, timeout=READ_TIMEOUT_S) or {}
    t = r.get('task', r) if isinstance(r, dict) else {}
    return t if isinstance(t, dict) else {}


def created_id(r):
    r = r or {}
    return str(r.get('id') or (r.get('task') or {}).get('id') or '')


def deliver(hub, e, log=print):
    """the steps after the create, each once: the brief note, the route (route_row: the ROUTED note + the FIX DM; the
    lead gets the note alone), the marker on the landed row. A step that fails is retried next pass (3 tries)"""
    import route_row as RR
    nid, seat = e['row'], e['seat']
    if not e.get('briefed'):
        hub.call('/api/v2/tasks/%s/update' % nid, {'note': e['brief']})
        e['briefed'] = True
    if not e.get('routed'):
        if seat == LEAD:
            note, _dm = RR.texts(nid, seat, e['why'], e['title'])
            hub.call('/api/v2/tasks/%s/update' % nid, {'note': note})
        else:
            RR.route(nid, seat, e['why'], hub, log=log)
        e['routed'] = True
    if not e.get('marked'):
        hub.call('/api/v2/tasks/%s/update' % e['source'], {'note': '%s %s for the CODEX-VERIFY FAIL of %s on sha %s, '
                                                                    'routed to %s. DECIDED: the findings are that row\'s '
                                                                    'work (tools/codex_answer_rows.py)'
                                                                    % (MARK, nid, e['fail_at'], e['sha'][:12], seat)})
        e['marked'] = True
    e['done'] = True
    e.pop('brief', None)


def run(hub, tasks, records, now=None, dry=False, state_path=None, paused_keys=None, paused_seats=None, roster=None,
        log=print, cap=MAX_PER_PASS, get=None, budget_s=READ_BUDGET_S):
    """one pass -> {'filed': [(row, new row, seat)], 'held': [(row, why)], 'over_cap': [row], 'answered': [(row, why)],
    'unread': [row], 'errors': [(row, why)]}. `tasks` is the board copy (no notes), `records` the verifier's records."""
    import lead_queue as LQ
    now = time.time() if now is None else now
    state_path = state_path or STATE
    paused_keys = {} if paused_keys is None else paused_keys
    paused_seats = set(paused_seats or ())
    st = load_state(state_path, now)
    out = {'filed': [], 'held': [], 'over_cap': [], 'answered': [], 'unread': [], 'errors': []}
    dirty = [False]

    def save():
        if not dry:
            save_state(st, state_path)
            dirty[0] = False

    for key, e in sorted(st['filed'].items()):           # a row made last pass whose note or route did not go through
        if e.get('done') or dry:
            continue
        dirty[0] = True
        if int(e.get('tries') or 0) >= 3:                # said once, then closed: the row exists, its notes did not go
            e.update(done=True, gave_up=True)
            out['errors'].append((e.get('source'), 'gave up delivering %s after 3 tries' % e.get('row')))
            log('CODEX-ANSWER %s: gave up delivering %s after 3 tries - the row exists without its %s'
                % (e.get('source'), e.get('row'), ', '.join(k for k in ('briefed', 'routed', 'marked') if not e.get(k))))
            continue
        e['tries'] = int(e.get('tries') or 0) + 1
        try:
            deliver(hub, e, log=log)
            log('CODEX-ANSWER %s: delivered %s on a later pass' % (e.get('source'), e.get('row')))
        except (Exception, SystemExit) as x:             # noqa: BLE001 - route_row exits on an unread row; retried
            out['errors'].append((e.get('source'), 'deliver %s: %s' % (e.get('row'), str(x)[:120])))
    newest = {}
    for r in records or []:
        rid = str((r or {}).get('row') or '') if isinstance(r, dict) else ''
        if rid and (rid not in newest or _at_key(r.get('at')) > _at_key(newest[rid].get('at'))):
            newest[rid] = r
    keys = {rid: fail_key(rid, r) for rid, r in newest.items()}
    known = set(st['filed']) | set(st['seen'])
    todo = {rid for rid, k in keys.items() if k not in known}
    cache = {}

    def cget(rid):                                       # from_landed's row read; the answer is kept for the checks below
        cache[rid] = (get or (lambda i: read_task(hub, i)))(rid) or {}
        return cache[rid]
    lines = LQ.from_landed([dict(t, notes=None) for t in tasks or [] if isinstance(t, dict) and str(t.get('id')) in todo],
                           records=[r for r in records or [] if isinstance(r, dict) and str(r.get('row') or '') in todo],
                           lead=LEAD, now=now, get=cget, budget_s=budget_s)
    cand = [x[1] for x in lines]

    def seen(rid, why):                                  # a FAIL that needs no row: said once, never read again
        out['answered'].append((rid, why))
        st['seen'][keys[rid]] = {'at': _iso(now), 'why': why[:160]}
        dirty[0] = True
        log('CODEX-ANSWER %s: no row - %s' % (rid, why[:160]))
    for rid in sorted(cache):                            # read and left out by from_landed: answered by its own rule
        if rid not in cand and cache[rid]:
            seen(rid, 'answered (lead_queue: a FIX round, a DECIDED or a later PASS)')
    answer_rows = [t for t in tasks or [] if isinstance(t, dict) and ANSWER_ROW_RX.search(str(t.get('title') or ''))]
    n_filed = 0
    for rid in sorted(cand, key=lambda i: _at_key(newest[i].get('at'))):     # the oldest FAIL first: none ages out
        full, key = cache.get(rid), keys[rid]
        if not full:
            out['unread'].append(rid)
            log('CODEX-ANSWER %s: the row did not read this pass - nothing filed, read again next pass' % rid)
            continue
        notes = notes_of(full)
        n, v = newest_verdict(notes)
        if not v:
            out['unread'].append(rid)
            log('CODEX-ANSWER %s: the verdict note is missing this pass (only the record says FAIL) - nothing filed, read again next pass' % rid)
            continue
        if v[1] != 'FAIL':
            seen(rid, 'the newest CODEX-VERIFY note is %s' % v[1])
            continue
        model, _verdict, vsha, findings = v
        sha = vsha or str(newest[rid].get('sha') or '')
        why = answer_after(notes, n['at'], sha, rid, answer_rows)
        if why:
            seen(rid, 'answered: ' + why)
            continue
        fail_t = _epoch(n['at'])
        age = now - fail_t if fail_t is not None else 0
        if fail_t is None or age < AGE_S:
            out['held'].append((rid, 'young: the FAIL is %d min old; its sender has %d min to answer it first'
                                % (age // 60, AGE_S // 60)))
            continue
        pk = problem_key(full.get('title'))
        if pk and pk in paused_keys:
            out['held'].append((rid, 'declared pause on %s: %s' % (pk, str(paused_keys.get(pk) or '')[:80])))
            log('CODEX-ANSWER %s: held, PROBLEM %s is a declared pause' % (rid, pk))
            continue
        seat, how = ready_sender(notes, sha, n['at'], full, roster)
        if seat in paused_seats:
            out['held'].append((rid, 'the READY sender %s is paused' % seat))
            log('CODEX-ANSWER %s: held, its sender %s is paused' % (rid, seat))
            continue
        depth = depth_of(rid, full.get('title'), st) + 1
        if depth > CHAIN_MAX:
            out['held'].append((rid, 'chain: this would be answer row %d deep (CHAIN_MAX %d) - the lead decides; '
                                     'lead_queue lists it' % (depth, CHAIN_MAX)))
            log('CODEX-ANSWER %s: held, a chain %d deep' % (rid, depth))
            continue
        if n_filed >= cap:
            out['over_cap'].append(rid)
            log('CODEX-ANSWER %s: over the cap (%d rows a pass) - left for the next pass' % (rid, cap))
            continue
        title = title_for(rid, findings)
        _s, path, _l = first_finding(findings)
        e = {'source': rid, 'seat': seat, 'title': title, 'fail_at': n['at'], 'sha': sha, 'depth': depth, 'at': _iso(now),
             'brief': brief(rid, full, model, n['at'], vsha, findings, landed_of(notes), seat, how, age,
                            open_problem_rows(tasks, path)),
             'why': 'CODEX-ANSWER: you sent the READY of %s; its CODEX-VERIFY FAIL of %s (%d finding(s), the first at %s) '
                    'had no answer in %d min - fix it, or answer DECIDED: not a bug' % (
                        rid, n['at'], len(findings), path or 'no file:line', age // 60)}
        look = before_line(title)
        if look:
            e['brief'] += '\n' + look
        n_filed += 1
        if dry:
            out['filed'].append((rid, '(dry)', seat))
            log('CODEX-ANSWER %s: would file %r for %s (%s)' % (rid, title, seat, how))
            continue
        body = {'title': title, 'fleet': str(full.get('fleet') or 'engine'), 'lane': str(full.get('lane') or 'engine'),
                'kind': 'build', 'difficulty': 2, 'stale_after_h': 72,
                'client_key': 'codex-answer-' + hashlib.sha1(key.encode('utf-8')).hexdigest()[:24]}
        try:
            nid = created_id(hub.call('/api/v2/tasks', body, tries=2, timeout=60))    # one client_key: CREATE-ONCE
        except Exception as x:                           # noqa: BLE001 - said; nothing marked, so the next pass tries again
            nid, err = '', str(x)[:120]
        else:
            err = 'the hub answered no row id'
        if not nid:
            n_filed -= 1
            out['errors'].append((rid, 'create refused: %s' % err))
            continue
        e['row'] = nid
        st['filed'][key] = e
        save()                                           # ONE ROW PER FAIL: the state holds it before any note or DM
        try:
            e['tries'] = 1
            deliver(hub, e, log=log)
        except (Exception, SystemExit) as x:             # noqa: BLE001 - route_row exits on an unread row; next pass
            out['errors'].append((rid, 'deliver %s: %s' % (nid, str(x)[:120])))
        else:
            out['filed'].append((rid, nid, seat))
            log('CODEX-ANSWER %s: filed %s %r, routed to %s (%s)' % (rid, nid, title, seat, how))
        save()
    if dirty[0]:
        save()
    log('CODEX-ANSWER pass: %d filed, %d held, %d over the cap, %d answered, %d unread, %d error(s); %d candidate(s) from '
        "lead_queue's CODEX-ON-LAND" % (len(out['filed']), len(out['held']), len(out['over_cap']), len(out['answered']),
                                        len(out['unread']), len(out['errors']), len(cand)))
    return out


# -- the plants -------------------------------------------------------------------------------------------------------
def selftest():
    import re
    import shutil
    import tempfile
    import time
    import lead_queue as LQ
    ok = [0]

    def check(what, cond, detail=''):
        if not cond:
            raise AssertionError('FAILED %s -> %s' % (what, detail))
        ok[0] += 1
        print('ok   ' + what)

    NOW = 1795924800.0                                   # 2026-11-29T04:00:00Z
    iso = lambda s: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(NOW - s))   # noqa: E731
    SHA = 'ab12cd34ef56' + '0' * 28

    def landed_row(rid, title='[D2] X-THING: a thing', branch=None, fail_age=3 * 3600, extra=(), sha=SHA, verdict='FAIL',
                   findings=('tools/x.py:12 - breaks when the list is empty - an empty list', 'tools/y.py:3 - a wrong verdict'),
                   assignee='polaris', created=6 * 3600):
        """the live shape of a landed row whose newest CODEX-VERIFY note is FAIL (events with data.note, by engine)"""
        branch = branch or 'polaris/%s' % rid
        ev = [{'at': iso(created), 'by': 'engine', 'kind': 'created', 'data': {'title': title}},
              {'at': iso(fail_age + 120), 'by': 'engine', 'kind': 'note', 'data': {'note': 'READY %s %s' % (branch, sha)}},
              {'at': iso(fail_age), 'by': 'engine', 'kind': 'note', 'data': {'note': 'CODEX-VERIFY gpt-6.1-terra %s in 20 s'
                                                                              ' · sha %s\n%s' % (verdict, sha[:12], '\n'.join(findings))}},
              {'at': iso(fail_age - 60), 'by': 'engine', 'kind': 'status',
               'data': {'status': 'done', 'note': 'LANDED %s %s as %s (engine_autoland closes the row it lands)' % (
                   branch, sha, 'fe' * 6)}}]
        for age, by, note in extra:
            ev.append({'at': iso(age), 'by': by, 'kind': 'note', 'data': {'note': note}})
        return {'id': rid, 'title': title, 'status': 'done', 'done_at': iso(fail_age - 60), 'assignee': assignee,
                'created_by': 'engine', 'lane': 'engine', 'fleet': 'engine', 'created_at': iso(created), 'events': ev}

    def rec(rid, fail_age=3 * 3600, verdict='FAIL', sha=SHA):
        return {'at': iso(fail_age + 2), 'row': rid, 'verdict': verdict, 'sha': sha, 'model': 'gpt-6.1-terra',
                'n_findings': 2, 'seconds': 20.0}

    class FakeHub:
        """the hub calls this tool and route_row make: a row read, a create, a note, a DM; anything else is an error"""

        def __init__(self, rows, unread=()):
            self.rows = {r['id']: r for r in rows}
            self.unread = set(unread)
            self.calls, self.created, self.dms, self.n = [], [], [], 0

        def call(self, path, payload=None, tries=3, timeout=15):
            self.calls.append((path, payload))
            m = re.match(r'^/api/v2/tasks/([^/?]+)$', path)
            if payload is None and m:
                if m.group(1) in self.unread or m.group(1) not in self.rows:
                    raise RuntimeError('fake hub: no answer for %s' % m.group(1))
                return {'task': self.rows[m.group(1)]}
            if payload is None:
                raise AssertionError('fake hub: unexpected read %s' % path)
            if path == '/api/v2/tasks':
                self.n += 1
                tid = 't_new%d' % self.n
                t = dict(payload, id=tid, status='todo', created_at=iso(0),
                         events=[{'at': iso(0), 'by': 'engine', 'kind': 'created', 'data': {'title': payload.get('title')}}])
                self.rows[tid] = t
                self.created.append(t)
                return {'task': {'id': tid}}
            m = re.match(r'^/api/v2/tasks/([^/]+)/update$', path)
            if m and m.group(1) in self.rows:
                self.rows[m.group(1)].setdefault('events', []).append(
                    {'at': iso(0), 'by': 'engine', 'kind': 'note', 'data': {'note': payload.get('note')}})
                return {'ok': True}
            if path == '/api/message':
                self.dms.append(payload)
                return {'ok': True}
            raise AssertionError('fake hub: unexpected write %s %r' % (path, payload))

        def writes(self):
            return [c for c in self.calls if c[1] is not None]

    def board(hub):
        """the board copy's shape: no events, no notes"""
        return [{k: v for k, v in r.items() if k != 'events'} for r in hub.rows.values()]

    def notes_on(hub, rid):
        return [str((e.get('data') or {}).get('note') or '') for e in hub.rows[rid].get('events') or []
                if (e.get('data') or {}).get('note')]

    tmp = tempfile.mkdtemp(prefix='codex_answer_selftest_')
    import areas                                          # the made-up board has no areas: never the live map (AREA-ROUTE)
    real_areas, areas.load = areas.load, lambda *a, **k: {}
    try:
        quiet = []
        log = quiet.append

        # 1. THE PLANT: one unanswered FAIL on a landed row makes ONE row and ONE route (the note and the FIX DM to the
        #    READY's sender, read from the branch - the hub records the READY note as engine's)
        st1 = os.path.join(tmp, 's1.json')
        h = FakeHub([landed_row('t_u')])
        r1 = run(h, board(h), [rec('t_u')], now=NOW, state_path=st1, paused_keys={}, paused_seats=set(), log=log)
        check('PLANT one: an unanswered FAIL on a landed row makes exactly one row',
              [x[0] for x in r1['filed']] == ['t_u'] and len(h.created) == 1, r1)
        new = h.created[0] if h.created else {}
        nid = new.get('id', '')
        check("PLANT one: the row's title is 'CODEX-ANSWER <row id>: <the first finding, short>' (at most 120 characters)",
              str(new.get('title') or '').startswith('CODEX-ANSWER t_u: tools/x.py:12 - breaks when the list is empty')
              and len(new.get('title') or '') <= 120, new.get('title'))
        brief = '\n'.join(notes_on(h, nid)) if nid else ''
        check('PLANT one: its note carries every finding, the landed sha, the master sha and the file:line',
              'tools/x.py:12 - breaks when the list is empty' in brief and 'tools/y.py:3 - a wrong verdict' in brief
              and SHA[:12] in brief and 'fe' * 6 in brief and 'tools/x.py:12' in brief, brief[:400])
        check('PLANT one: routed through route_row to the READY sender polaris - the ROUTED note and ONE FIX DM, no BRIEF-WARN',
              any(n.startswith('ROUTED polaris: lead pick') for n in notes_on(h, nid)) and len(h.dms) == 1
              and h.dms[0]['channel'] == 'dm:polaris' and h.dms[0]['body'].startswith('FIX %s' % nid)
              and 'BRIEF-WARN' not in brief, (h.dms, brief[-300:]))
        marked = notes_on(h, 't_u')
        check("PLANT one: the landed row carries the marker, and lead_queue's own rule now reads its FAIL as answered",
              any(n.startswith('CODEX-ANSWER filed %s' % nid) for n in marked)
              and LQ.from_landed(board(h), records=[rec('t_u')], now=NOW, get=lambda i: h.rows[i]) == [], marked[-1:])
        state = json.load(open(st1, encoding='utf-8'))
        check('PLANT one: the state file names the FAIL and the row it made',
              any(e.get('row') == nid and e.get('source') == 't_u' for e in (state.get('filed') or {}).values()), state)

        # 2. the same FAIL on the next pass makes none - and the state alone holds that: the marker note is removed and the
        #    board copy is one that has not caught the new row yet (the copy may be 30 min old)
        h.rows['t_u']['events'] = [e for e in h.rows['t_u']['events']
                                   if not str((e.get('data') or {}).get('note') or '').startswith('CODEX-ANSWER filed')]
        n_writes = len(h.writes())
        old_copy = [r for r in board(h) if not r['id'].startswith('t_new')]
        r2 = run(h, old_copy, [rec('t_u')], now=NOW + 900, state_path=st1, paused_keys={}, paused_seats=set(), log=log)
        check('PLANT again: the same FAIL on the next pass makes no row, no note and no DM (the state file)',
              r2['filed'] == [] and len(h.created) == 1 and len(h.writes()) == n_writes and len(h.dms) == 1, r2)
        r2b = run(h, board(h), [rec('t_u'), rec('t_u', fail_age=1800 - 600)], now=NOW + 3600, state_path=st1,
                  paused_keys={}, paused_seats=set(), log=log)
        check('a NEW verdict record on the same row is a new FAIL to judge (the key is row, sha and the record time)',
              r2b['answered'] or r2b['filed'] or r2b['held'], r2b)

        # 3. an answered FAIL makes none: each answer shape measured on the 35 landed FAIL rows of 11-29 03:4xZ
        answers = {
            't_fix': (1800, 'engine', 'FIX engine/x: merge master and re-READY'),
            't_dec': (1800, 'engine', 'DECIDED (engine, answer to CODEX-VERIFY on ab12cd34): not a bug - the list is never empty'),
            't_ans': (1800, 'engine', 'ANSWER to CODEX-VERIFY 01:00:00Z on ab12cd34: fixed by ROW-WAITS-3 4fdfa695'),
            't_reply': (1800, 'engine_helper2', 'THE TWO CODEX-VERIFY FINDINGS ON YOUR ROW ARE FIXED, in tools/x.py'),
            't_round': (1800, 'engine', 'READY polaris/t_round 99aa88bb77cc66dd55ee44ff33aa22bb11cc00dd'),
            't_vfix': (1800, 'engine', "VERIFY-FIX filed t_z for this row's sha %s (one fix row per landed sha)" % SHA),
        }
        rows3 = [landed_row(k, extra=[v]) for k, v in sorted(answers.items())]
        rows3.append(landed_row('t_pass', extra=[(1800, 'engine', 'CODEX-VERIFY gpt-6.1-terra PASS in 9 s · sha %s'
                                                                  % SHA[:12])]))
        rows3.append(landed_row('t_byrow'))
        rows3.append({'id': 't_answer_row', 'status': 'done', 'lane': 'engine', 'created_at': iso(2 * 3600),
                      'title': 'CODEX-ANSWER cv-x: the unanswered CODEX-VERIFY FAIL on t_byrow fixed with plants'})
        h3 = FakeHub(rows3)
        ids3 = sorted(list(answers) + ['t_pass', 't_byrow'])
        recs3 = [rec(i) for i in ids3] + [dict(rec('t_pass', fail_age=1700), verdict='PASS')]
        r3 = run(h3, board(h3), recs3, now=NOW, state_path=os.path.join(tmp, 's3.json'), paused_keys={},
                 paused_seats=set(), log=log)
        check('PLANT answered: a FIX round, a DECIDED, an ANSWER note, a reply naming the verdict, a new READY, a '
              'VERIFY-FIX marker, a later PASS and a board row made for it each make NO row',
              r3['filed'] == [] and h3.created == [] and h3.dms == [], r3)
        check('every answered FAIL is said with its reason (or left out by lead_queue itself), none of them silently',
              sorted({x[0] for x in r3['answered']} | {'t_pass', 't_fix', 't_dec'}) == ids3, r3['answered'])

        # 4. older than 30 min only: the sender's own window to answer it first
        h4 = FakeHub([landed_row('t_young', fail_age=600)])
        r4 = run(h4, board(h4), [rec('t_young', fail_age=600)], now=NOW, state_path=os.path.join(tmp, 's4.json'),
                 paused_keys={}, paused_seats=set(), log=log)
        r4b = run(h4, board(h4), [rec('t_young', fail_age=600)], now=NOW + 1500, state_path=os.path.join(tmp, 's4.json'),
                  paused_keys={}, paused_seats=set(), log=log)
        check('a FAIL 10 min old waits (held, not marked); the same FAIL 35 min old is filed',
              r4['filed'] == [] and [x[0] for x in r4['held']] == ['t_young'] and [x[0] for x in r4b['filed']] == ['t_young'],
              (r4, r4b))

        # 5. a row on a DECLARED PAUSE is skipped (fail_signal's keys, idle_route's reading); without the pause it files
        paused = landed_row('t_paused', title='PROBLEM gpu_duty: 16 failure(s) in 7 d, score 20054')
        h5 = FakeHub([paused])
        r5 = run(h5, board(h5), [rec('t_paused')], now=NOW, state_path=os.path.join(tmp, 's5.json'),
                 paused_keys={'gpu_duty': 'the admin strategy freeze'}, paused_seats=set(), log=log)
        h5b = FakeHub([landed_row('t_paused', title='PROBLEM gpu_duty: 16 failure(s) in 7 d, score 20054')])
        r5b = run(h5b, board(h5b), [rec('t_paused')], now=NOW, state_path=os.path.join(tmp, 's5b.json'),
                  paused_keys={}, paused_seats=set(), log=log)
        check('PLANT pause: a row whose PROBLEM key is a declared pause makes no row (held, named); with no pause it files',
              r5['filed'] == [] and h5.created == [] and [x[0] for x in r5['held']] == ['t_paused']
              and 'pause' in r5['held'][0][1] and [x[0] for x in r5b['filed']] == ['t_paused'], (r5, r5b))
        h5c = FakeHub([landed_row('t_seat', branch='atlas/t_seat', assignee='atlas')])
        r5c = run(h5c, board(h5c), [rec('t_seat')], now=NOW, state_path=os.path.join(tmp, 's5c.json'),
                  paused_keys={}, paused_seats={'atlas'}, log=log)
        check('a READY sender on a pause gets no row while the pause stands (held, named)',
              r5c['filed'] == [] and h5c.created == [] and 'atlas' in (r5c['held'] or [('', '')])[0][1], r5c)

        # 6. never more than 10 rows a pass; the rest are logged and filed on the next pass
        ids6 = ['t_c%02d' % i for i in range(12)]
        h6 = FakeHub([landed_row(i, fail_age=3 * 3600 + n) for n, i in enumerate(ids6)])
        lines6 = []
        st6 = os.path.join(tmp, 's6.json')
        r6 = run(h6, board(h6), [rec(i, fail_age=3 * 3600 + n) for n, i in enumerate(ids6)], now=NOW, state_path=st6,
                 paused_keys={}, paused_seats=set(), log=lines6.append)
        check('PLANT cap: 12 unanswered FAILs make 10 rows; the other 2 are refused and logged by name',
              len(r6['filed']) == 10 and len(h6.created) == 10 and len(r6['over_cap']) == 2
              and all(any(i in ln and 'cap' in ln for ln in lines6) for i in r6['over_cap']), (r6, lines6[-4:]))
        r6b = run(h6, board(h6), [rec(i, fail_age=3 * 3600 + n) for n, i in enumerate(ids6)], now=NOW + 900,
                  state_path=st6, paused_keys={}, paused_seats=set(), log=log)
        check('the next pass files the 2 the cap held, and none of the 10 again',
              sorted(x[0] for x in r6b['filed']) == sorted(r6['over_cap']) and len(h6.created) == 12, r6b)

        # 7. the lead as the sender: the ROUTED note and no DM (a DM to oneself costs the lead a turn)
        h7 = FakeHub([landed_row('t_lead', branch='engine/some-fix', assignee='engine')])
        r7 = run(h7, board(h7), [rec('t_lead')], now=NOW, state_path=os.path.join(tmp, 's7.json'),
                 paused_keys={}, paused_seats=set(), log=log)
        nid7 = h7.created[0]['id'] if h7.created else ''
        check("the lead's own READY: one row, the ROUTED engine note, no DM",
              [x[2] for x in r7['filed']] == ['engine'] and h7.dms == []
              and nid7 and any(n.startswith('ROUTED engine: lead pick') for n in notes_on(h7, nid7)), r7)

        # 8. a chain deeper than CHAIN_MAX is held for the lead (lead_queue still lists it)
        st8 = os.path.join(tmp, 's8.json')
        with open(st8, 'w', encoding='utf-8') as f:
            json.dump({'filed': {'t_src|x|y': {'row': 't_deep', 'source': 't_src', 'depth': CHAIN_MAX, 'at': iso(9000),
                                               'done': True}}, 'seen': {}}, f)
        h8 = FakeHub([landed_row('t_deep', title='CODEX-ANSWER t_src: tools/x.py:1 - an old finding')])
        r8 = run(h8, board(h8), [rec('t_deep')], now=NOW, state_path=st8, paused_keys={}, paused_seats=set(), log=log)
        check('an answer row of an answer row past CHAIN_MAX makes no third row (held: the lead decides)',
              r8['filed'] == [] and h8.created == [] and 'chain' in (r8['held'] or [('', '')])[0][1], r8)

        # 9. --dry writes nothing: no create, no note, no DM, no state file
        st9 = os.path.join(tmp, 's9.json')
        h9 = FakeHub([landed_row('t_dry')])
        r9 = run(h9, board(h9), [rec('t_dry')], now=NOW, dry=True, state_path=st9, paused_keys={}, paused_seats=set(),
                 log=log)
        check('--dry: the row it would file is named; nothing is written (hub or state)',
              [x[0] for x in r9['filed']] == ['t_dry'] and h9.writes() == [] and not os.path.exists(st9), r9)

        # 10. an unread row is never filed, and never marked: the next pass reads it again
        st10 = os.path.join(tmp, 's10.json')
        h10 = FakeHub([landed_row('t_unread')], unread={'t_unread'})
        r10 = run(h10, board(h10), [rec('t_unread')], now=NOW, state_path=st10, paused_keys={}, paused_seats=set(), log=log)
        h10.unread.clear()
        r10b = run(h10, board(h10), [rec('t_unread')], now=NOW + 900, state_path=st10, paused_keys={}, paused_seats=set(),
                   log=log)
        check('a row the hub did not answer files nothing this pass and is filed on the next',
              r10['filed'] == [] and 't_unread' in r10['unread'] and [x[0] for x in r10b['filed']] == ['t_unread'],
              (r10, r10b))

        # 11. the newest verdict NOTE decides: a record FAIL whose newest note is a PASS makes none
        h11 = FakeHub([landed_row('t_notepass', verdict='PASS')])
        r11 = run(h11, board(h11), [rec('t_notepass')], now=NOW, state_path=os.path.join(tmp, 's11.json'),
                  paused_keys={}, paused_seats=set(), log=log)
        check('a row whose newest CODEX-VERIFY note is PASS makes no row', r11['filed'] == [] and h11.created == [], r11)

        # 12. the sender is the branch's seat only when the roster knows it; else the row's assignee
        h12 = FakeHub([landed_row('t_ros', branch='feature/t_ros', assignee='engine_helper')])
        r12 = run(h12, board(h12), [rec('t_ros')], now=NOW, state_path=os.path.join(tmp, 's12.json'), paused_keys={},
                  paused_seats=set(), roster={'engine', 'engine_helper', 'polaris'}, log=log)
        check("a branch prefix that is no seat ('feature/...') routes to the row's assignee",
              [x[2] for x in r12['filed']] == ['engine_helper'] and h12.dms and h12.dms[0]['channel'] == 'dm:engine_helper',
              r12)
        h12b = FakeHub([landed_row('t_br', branch='gemini_paid/t_br', assignee='')])
        r12b = run(h12b, board(h12b), [rec('t_br')], now=NOW, state_path=os.path.join(tmp, 's12b.json'), paused_keys={},
                   paused_seats=set(), roster={'engine', 'gemini_paid'}, log=log)
        check("the sender is the READY branch's seat, not the note's author (the hub records ready_post's READY as "
              "engine's) and not a missing assignee (t_2611281917494200c4 has none)",
              [x[2] for x in r12b['filed']] == ['gemini_paid'] and [d['channel'] for d in h12b.dms] == ['dm:gemini_paid'],
              r12b)

        # 14. a DM that fails after the create: the row exists and the state holds it; the next pass finishes the route,
        #     never a second row
        st14 = os.path.join(tmp, 's14.json')
        h14 = FakeHub([landed_row('t_flaky')])
        real_call, fails = h14.call, [1]

        def flaky(path, payload=None, **kw):
            if path == '/api/message' and fails[0]:
                fails[0] -= 1
                raise RuntimeError('fake hub: the DM did not go')
            return real_call(path, payload, **kw)
        h14.call = flaky
        r14 = run(h14, board(h14), [rec('t_flaky')], now=NOW, state_path=st14, paused_keys={}, paused_seats=set(), log=log)
        r14b = run(h14, board(h14), [rec('t_flaky')], now=NOW + 900, state_path=st14, paused_keys={}, paused_seats=set(),
                   log=log)
        # AUDIT-FIX finding 17 (row t_2612080035042496b6): a pass whose deliver raised reports the row under errors,
        # not filed - 'filed' means the row went through this pass; the retried pass completes it (still not 'filed')
        check('a DM that fails after the create is retried on the next pass: one row, then its DM, never a second row',
              r14['filed'] == [] and r14['errors'] and r14b['filed'] == [] and len(h14.created) == 1
              and [d['channel'] for d in h14.dms] == ['dm:polaris']
              and any(n.startswith('CODEX-ANSWER filed t_new1') for n in notes_on(h14, 't_flaky')), (r14, r14b))

        # 15. a create whose answer is lost (the hub made the row, the call raised): the next pass sees the row on the
        #     board copy and makes no second one
        st15 = os.path.join(tmp, 's15.json')
        h15 = FakeHub([landed_row('t_lost')])
        real15 = h15.call

        def lost(path, payload=None, **kw):
            got = real15(path, payload, **kw)
            if path == '/api/v2/tasks':
                raise RuntimeError('fake hub: the answer was lost on the link')
            return got
        h15.call = lost
        r15 = run(h15, board(h15), [rec('t_lost')], now=NOW, state_path=st15, paused_keys={}, paused_seats=set(), log=log)
        h15.call = real15
        r15b = run(h15, board(h15), [rec('t_lost')], now=NOW + 900, state_path=st15, paused_keys={}, paused_seats=set(),
                   log=log)
        check('a create whose answer was lost files no second row: the board copy holds it next pass',
              r15['filed'] == [] and r15['errors'] and r15b['filed'] == [] and len(h15.created) == 1
              and any('t_new1' in w for _r, w in r15b['answered']), (r15, r15b))

        # 13. the job description: every 15 min, this tool, the engine checkout
        check('the job row: every 900 s, argv runs this tool, owner engine',
              JOB_ROW.get('every') == 900 and 'tools/codex_answer_rows.py' in (JOB_ROW.get('argv') or [])
              and JOB_ROW.get('owner') == 'engine' and JOB_ROW.get('limit', 0) >= 300, JOB_ROW)
    finally:
        areas.load = real_areas
        shutil.rmtree(tmp, ignore_errors=True)
    print('CODEX ANSWER ROWS SELFTEST: %d of %d' % (ok[0], ok[0]))
    return 0


def live_pause_keys():
    """{key: why} of the standing declared pauses (fail_signal.declared_pauses(), as idle_route reads them); {} when
    unreadable - said by the caller, never a silent skip"""
    import fail_signal as FS
    pauses, _stale = FS.declared_pauses()
    return {str(k): str((v or {}).get('why') or '') for k, v in (pauses or {}).items()}


def live_paused_seats():
    import lead_scorecard as LS
    return set(LS.paused_seats())


def read_roster(hub):
    """{name} of the hub's agents, None when the read fails (then any seat-shaped branch prefix is taken)"""
    try:
        r = hub.call('/api/agents', tries=1, timeout=20)
        rows = r.get('agents', r) if isinstance(r, dict) else r
        names = {str(a.get('name')) for a in rows or [] if isinstance(a, dict) and a.get('name')}
        return names or None
    except Exception:                                    # noqa: BLE001 - no roster: the shape rule alone
        return None


def board_copy():
    """the board's rows: the laptop's board copy when it is at most SNAP_MAX_S old, else board_snapshot's own bounded hub
    read (the open rows and the copy's closed window), within BOARD_BUDGET_S"""
    import board_snapshot as BS
    import lead_queue as LQ
    rows = BS.rows(statuses=None, lane=None, max_age_s=SNAP_MAX_S, fallback=lambda: None)
    if rows is not None:
        return rows, 'the board copy'
    return LQ.capped(lambda: BS.rows(statuses=None, lane=None, max_age_s=SNAP_MAX_S), BOARD_BUDGET_S), 'the hub (the copy was stale)'


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if '--job-row' in argv:
        print(json.dumps(JOB_ROW, indent=1))
        return 0
    dry = '--dry' in argv
    try:
        tasks, source = board_copy()
    except Exception as x:                               # noqa: BLE001 - a pass that cannot read says so, exit 1
        print('CODEX-ANSWER: the board did not read (%s: %s) - no pass; never read as "no rows"'
              % (type(x).__name__, str(x)[:120] or 'no answer in %d s' % BOARD_BUDGET_S))
        return 1
    import lead_queue as LQ
    records = LQ.codex_records()
    try:
        paused = live_pause_keys()
    except Exception as x:                               # noqa: BLE001 - no pause table: nothing skipped, and said
        paused = {}
        print('CODEX-ANSWER: the declared pauses did not read (%s) - no row is held for a pause this pass' % x)
    try:
        seats = live_paused_seats()
    except Exception as x:                 # noqa: BLE001 - an unreadable modes file pauses nobody, and said
        seats = set()
        print('CODEX-ANSWER: the paused seats did not read (%s) - no seat is held for a pause this pass' % x)
    sys.path.insert(0, CC_DIR)
    import cc
    hub = cc.Hub(LEAD)
    print('CODEX-ANSWER %s: %d board rows from %s, %d verifier records, pauses %s, paused seats %s'
          % ('DRY' if dry else 'pass', len(tasks or []), source, len(records), sorted(paused) or 'none',
             sorted(seats) or 'none'))
    out = run(hub, tasks, records, dry=dry, paused_keys=paused, paused_seats=seats, roster=read_roster(hub))
    return 1 if (out or {}).get('errors') else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
