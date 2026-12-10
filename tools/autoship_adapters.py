#!/usr/bin/env python3
"""autoship_adapters.py - the real box, store and route behind tools/autoship.py (engine's brief AUTOSHIP, 11-06).

autoship.py is the stage machine (one scoreboard row: pre-register -> live-fan check -> read -> ship -> mark). This file is
what it calls:
  Box    the weekly live-fan check on the box (engine-ship step 4): the pre-registration commit, the run_s4x script, the log read,
         the read commit that holds the ship's numbers. A fan-off tag has no box part.
  Store  the knob -> store field map (engine-ship step 5): each field and its new value from the knob and the store's value now.
  Route  tools/ship_route.py ship and mark, then the scoreboard `sent` text and shipped.json (engine-ship step 9).
It never touches money, a key value or the bot's services; a stop line ends that row's chain with a LEADER line and never forces.
A kill switch: while ~/B4L/agents/engine/AUTOSHIP_HOLD exists, `step` does nothing.

    python tools/autoship.py step --dry     what each row would do (acts on nothing; ssh and the store are read only)
    python tools/autoship.py step           one real pass (the orchestrator runs this once a cycle)
    python tools/autoship_adapters.py --selftest
"""
import datetime
import json
import math
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import autoship as A  # noqa: E402  (Stop, Wait, key_of, eligible, step ...)
import ruin_gate as RG  # noqa: E402  (SHIP-RUIN-GATE: the sweep ship path's crash-start check)
try:  # REPLACE-SAFE (engine 11-23): a reader's lock on Windows never kills the pass
    from state_io import replace as _safe_replace
except ImportError:  # copied alone (the box): the bare replace, as before
    _safe_replace = os.replace

NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
ENGINE = os.path.expanduser('~/B4L/agents/engine')
SCOREBOARD = os.path.join(ENGINE, 'scoreboard.json')
SHIPPED = os.path.join(ENGINE, 'shipped.json')
BOX_STATE = os.path.join(ENGINE, 'autoship_box.json')
SHIP_LOG = os.path.join(ROOT, 'studies', 'out', 'ship_log.jsonl')
SHIP_LOG_REL = 'studies/out/ship_log.jsonl'
REPLACE_REPORT_REL = 'bot/current/data/daily-restart-report.json'   # SHIP-LOG-REPLACE: bot's restart report (b4l.daily_restart/1)
VERSIONS_REL = 'master_builds/VERSIONS.md'
V_ROW = re.compile(r'^\| V(\d+) \|')
TAG_WIDTH = {'T': 'tight', 'W': 'wide', 'SWP': 'sweep', 'SWPW': 'sweep wide'}
TAG_RE = re.compile(r'^([A-Z]+?)(\d+m)(SWPW|SWP|T|W)(?:_C)?$')


def tag_words(tag):
    """'NEAR6mSWP' -> 'NEAR 6m sweep (NEAR6mSWP)', as the hand-written V rows name a tag; an unknown shape stays the tag"""
    text = str(tag or '')                       # a missing tag is blank, never the word 'None' (AUDIT-FIX 1)
    m = TAG_RE.match(text)
    return '%s %s %s (%s)' % (m.group(1), m.group(2), TAG_WIDTH[m.group(3)], text) if m else text


def versions_row(n, entry, row, ts, sweep, how=None):
    """AUTOSHIP-VERSIONS (engine 11-23): the V row of a queue ship, in VERSIONS.md's own ten columns. V72/V73 were written
    by hand and today's three (11-23 06:30Z) not at all, so ship_ledger, the RSI meter, the page's SHIPPING line and its
    Versions tab all said the last ship was V73 and 'Ships: no output for 191.7 h' while three were live."""
    tag = str(entry.get('tag') or '')
    f = entry.get('fresh') or {}
    med = list(f.get('median') or [None, None]) + [None, None]
    knobs = entry.get('knobs') or {}
    try:
        gain = '%+.1f%%' % ((float(med[1]) / float(med[0]) - 1) * 100)
    except (TypeError, ValueError, ZeroDivisionError):
        gain = '?'
    looks = _looks(f, row)                      # AUDIT-FIX 2: a real 0 stays 0, a NaN is no count
    what = ('sweep knobs from the hunt: ' if sweep else 'WaveTrend bundle from the hunt, %d settings: ' % len(knobs)) + \
        ', '.join('%s %s' % (k.replace('B4L_', '').lower(), v) for k, v in knobs.items())
    # AUDIT-FIX(t_261206012738a551bf) versions_row (T39): ts may carry an offset ('...+05:00'), whose wall
    # clock sliced out as-is and labelled Z is the wrong instant - convert to UTC first (a naive/Z ts is
    # already the UTC wall). An unreadable ts keeps the old slicing: the row is written either way.
    try:
        dt = ts if isinstance(ts, datetime.datetime) else \
            datetime.datetime.fromisoformat(str(ts).replace('Z', '+00:00'))
        if dt.tzinfo:
            dt = dt.astimezone(datetime.timezone.utc)
        hm, md = dt.strftime('%H:%M'), dt.strftime('%m-%d')
    except (ValueError, TypeError):
        hm, md = str(ts)[11:16], str(ts)[5:10]
    cells = ['V%d' % n, tag_words(tag), what, med[0], med[1], gain, '%s / %s' % (f.get('better'), f.get('worse')),
             '%s%s' % (f.get('boot_p'), (' (%s looks)' % looks) if looks else ''),
             'fresh %s->%s %s/%s %s (autoship row %s, found %s)%s' % (
                 med[0], med[1], f.get('better'), f.get('worse'), f.get('verdict') or '',
                 row.get('candidate') or entry.get('row') or '', entry.get('found') or '?',
                 '; no holdout for sweeps' if sweep else ''),
             'LIVE %sZ %s %s (autoship entry %s; %s)' % (
                 hm, md, how or "through the bot's daily restart queue", entry.get('at') or '',
                 str(entry.get('taken') or '')[:60])]
    # a queue row id is 'TAG|auto: ...': a '|' inside a cell would split the table's columns (11-23 V74-V76 dropped)
    return '| %s |' % ' | '.join(str(c).replace('|', '/') for c in cells)
# AUTOSHIP-SWEEP-CLOSE: the bot's own sweep file as the card loop copies it, read only, every hour (gpu_coin_loop
# SWEEP-FRESH: BOX_SWEEP_LIVE -> SWEEP_LIVE_DIR). The sweep close's second proof reads this copy and never the box.
SWEEP_COPY = os.path.join(ENGINE, 'sweep_live', 'ingested_sweeps.json')
HOLD = os.path.join(ENGINE, 'AUTOSHIP_HOLD')
STUDY = 'master_builds/MATH_STUDY_V2_1103.md'
FRESH_PREREG = 'studies/FRESH_HOLDOUT_1102_PREREG.md'
GO = 'the admin 22:3xZ 11-05: ship it if it is better then live'        # the admin's words, as the engine-ship skill quotes them
S4 = '~/engine_loop/s4'
TEMPLATE = S4 + '/run_s4x9l.sh'
SSH_FAULT_RC = (99, 255)   # FAN-RESTART: ssh's own failures (a dropped or unreachable box) - the run is not at fault
MAX_RESTARTS = 2           # FAN-RESTART: a log that never appears twice is a broken start, not a hiccup
VOID_AGAIN_MAX = 2         # VOID-ERROR-ROWS: a local check that finishes with error rows is sent again at most this often
LIVE_AFTER_H = 14                   # a live-fan run with no read after this many hours is an error (the script gives up at 12 h of sends + 8 h of reads)
MARK_TRIES = 24                     # about 6 h of 15-minute cycles
OWN_N = ('B4L_WT_N1', 'B4L_WT_N2', 'B4L_WT_N3', 'B4L_WT_N4', 'B4L_WT_SIG', 'B4L_WT_CIK')


def utc(t=None):
    return datetime.datetime.fromtimestamp(t if t is not None else time.time(), datetime.timezone.utc)


# AUDIT-FIX t_26120321471336394c: JSON carries NaN, and NaN is truthy, is not None and is not equal to itself, so 'a or b', a None
# test and == all treat it as a value. These three say what 'there' means once.
def _there(x):
    """a value that is present: not None, not NaN"""
    return x is not None and not (isinstance(x, float) and x != x)


def _looks(f, row):
    """the look count of a fresh pass: its own, else the row's. A count is a finite number above zero: 0 is no count (the bar is
    0.05 / looks, a pass has at least one look, and 0 of the 78 live fresh passes carries it - the kill tests pin 0 -> the row's),
    and None / NaN / infinity / text / a bool are none either"""
    for v in ((f or {}).get('looks'), (row or {}).get('looks')):
        if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) and v > 0:
            return v
    return None


def _eq_nan(a, b):
    """a == b, with NaN the same as NaN (two scoreboard rows of one coin read from JSON)"""
    return a == b or (isinstance(a, float) and isinstance(b, float) and a != a and b != b)


def real_run(cmd, inp=None, timeout=300):
    """(code, stdout+stderr) of a command; never raises"""
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', input=inp, timeout=timeout, **NOWIN)
        return r.returncode, (r.stdout or '') + (r.stderr or '')
    except (OSError, subprocess.SubprocessError, IndexError, TypeError, ValueError) as e:   # AUDIT-FIX 3: an empty argv is IndexError on POSIX, None is TypeError, a NUL in an argument is ValueError
        return 99, '%s: %s' % (type(e).__name__, e)


def atomic_json(path, obj):
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(obj, f, indent=1)
        f.write('\n')
        f.flush()
        os.fsync(f.fileno())                    # AUDIT-FIX 4: the bytes are on disk before the rename, so a crash cannot leave an empty file under the name
    _safe_replace(tmp, path)


def load_json(path, default):
    try:
        return json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return default


# ------------------------------------------------------------------------------------------------------- names
LABEL_RX = re.compile(r'^([A-Z]+)(\d+)m([WT])$')
TAG_RX = re.compile(r'^([A-Z]+)(\d+)m([WT])_C$')


SWEEP_RX = re.compile(r'^([A-Z]+)(\d+)m(SWPW?)$')
WT_OWN_FIELDS = ('wt_n1', 'wt_n2', 'wt_n3', 'wt_n4', 'wt_sig', 'wt_cik')      # the settings behind OWN_N
FIELDS_KEY = '_FIELDS'       # studies/arm_fields.py FIELDS_KEY: a field-level change (a GPU hunt's find is settings, not a B4L_ lever)


def wt_ship(plan):
    """AUTOSHIP-WT-QUEUE part 1's key (row t_261121180439500245): is this plan a WaveTrend SHIP - a bundle store-key
    change the bot only applies through its daily-restart queue? A _C bundle tag (TAG_RX) that carries field changes
    or a B4L_WT_* lever. DECIDED, engine's own words 18:04Z ('a WT ship still DMs the bot, which the bot cannot
    apply outside the queue') + the live DOGE1mT_C case: sweeps never reach Route.ship (they raise Queued at the
    store), and non-_C asks (the OWN_N-lever form, B4L_WT_OWN_N_TAGS) keep the DM path untouched."""
    plan = plan or {}
    knobs = plan.get('knobs') or {}
    tag = plan.get('tag')                       # AUDIT-FIX 5: a NaN tag is truthy, and a regex on a float raises
    return isinstance(tag, str) and bool(TAG_RX.match(tag)) and bool(plan.get('fields') or any(k in OWN_N for k in knobs))


def box_off():
    """BOX-OFF (fable 11-15, row W42): since 11-14 the bot's server runs the bot only, and the runners are gone with GitHub
    (the one switch, gh_down.gh_off). So nothing is started or asked there: a step that has a laptop source reads it, a step
    that has none stops with its name."""
    import gh_down
    return gh_down.gh_off()


def label_to_tag(label):
    """the scoreboard `coin` -> the bot's tag: DOGE9mT -> DOGE9mT_C, ENA -> ENA3mW_C (tools/autopilot.label_of is the inverse);
    a sweep tag is its own label (XRP6mSWPW): it read as XRP6mSWPW3mW_C, which no store, catalog or ship knows"""
    if not isinstance(label, str) or not label:
        return ''             # AUDIT-FIX 6: no coin names no tag ('3mW_C' named a tag with no symbol); tag_to_key then stops, loudly
    if SWEEP_RX.match(label):
        return label
    return label + '_C' if LABEL_RX.match(label) else label + '3mW_C'


GPU_CAND_RX = re.compile(r'(?:gpu|loop2)-([A-Z]+\d+m(?:[WT]_C|SWPW?))-[0-9a-f]+')


def row_tag(row):
    """GPU-ROW-TAG (engine 11-16): the tag of a scoreboard row. A GPU find's row names its tag only in its candidate
    ('auto: gpu-NEAR9mT_C-09c1117f') while its coin is the bare coin ('NEAR'), and label_to_tag('NEAR') is NEAR3mW_C: the
    9m tight find was planned onto near_wide_low_lev_3m_counter (autoship --dry, 11-16 00:1xZ). The candidate's tag wins."""
    row = row if isinstance(row, dict) else {}      # AUDIT-FIX 7: a NaN row is truthy, and .get on a float raises
    m = GPU_CAND_RX.search(str(row.get('candidate') or ''))
    return m.group(1) if m else label_to_tag(row.get('coin'))


def ship_label(row):
    """SHIP-LABEL (HOLDOUT-DRY-8D, engine 12-10; engine_helper2's read on SHIP-NEXT t_26121005450914e158): the shipped.json
    key of a scoreboard row is its TAG's label (tools/autopilot.label_of of row_tag), never the bare `coin`. A GPU row's coin
    is 'NEAR' for every NEAR tag, while shipped.json's 'NEAR' is NEAR3mW_C's record and 'NEAR9mT' is its own: 17 of 143 rows
    read another tag's entry, gpu-NEAR9mT_C-6f2515a6 and gpu-NEAR26mT_C-8e80538a were DROPPED as 'part of the stack' on
    NEAR3mW_C's knobs, and a NEAR 9m/26m ship would have overwritten NEAR3mW_C's record. A row with no tag has no key ('')."""
    tag = row_tag(row)
    if tag.endswith('_3mW_C'):              # the same three rules as autopilot.label_of (not imported: it reads the catalog)
        return tag[:-len('_3mW_C')]
    if tag.endswith('3mW_C'):
        return tag[:-len('3mW_C')]
    return tag[:-2] if tag.endswith('_C') else tag


def tag_to_key(tag):
    if not tag:
        raise A.Stop('no store key: the row names no coin, so there is no tag')
    m = SWEEP_RX.match(tag)
    if m:                    # the store's sweep entries: sweep_xrp_6m_tight (XRP6mSWP), sweep_ena_26m_wide (ENA26mSWPW)
        return 'sweep_%s_%sm_%s' % (m.group(1).lower(), m.group(2), 'wide' if m.group(3) == 'SWPW' else 'tight')
    m = TAG_RX.match(tag)
    if not m:
        raise A.Stop('no store key for the tag %s' % tag)
    side = 'wide' if m.group(3) == 'W' else 'tight'
    # 1M-KEY (11-09, engine): the store names its 1-minute entries without the tf (ada_wide_low_lev_counter, tf 1), so six
    # 1m passes (ADA, DOGE, ENA, NEAR, XRP; 91/91 weekly better) stood from 11-07 on 'the store has no entry ..._1m_counter'
    if m.group(2) == '1':
        return '%s_%s_low_lev_counter' % (m.group(1).lower(), side)
    return '%s_%s_low_lev_%sm_counter' % (m.group(1).lower(), side, m.group(2))


# ------------------------------------------------------------------------------------------------------- git (the study file)
class Git:
    def __init__(self, run=real_run, root=ROOT):
        self.run, self.root = run, root

    def ro(self, *a):
        return self.run(['git', '--no-optional-locks', '-C', self.root] + list(a))

    def wr(self, *a):
        return self.run(['git', '-C', self.root] + list(a))

    def head8(self):
        return self.ro('rev-parse', '--short=8', 'HEAD')[1].strip()

    def ct(self, sha):
        return int(self.ro('log', '-1', '--format=%ct', sha)[1].strip() or 0)

    def last8(self, rel):
        """the newest commit of a file, 8 hex (the fresh-holdout rule's commit for a fan-off ship)"""
        return self.ro('log', '-1', '--format=%h', '--abbrev=8', '--', rel)[1].strip()

    def append_commit(self, rel, text, subject):
        """append text to a tracked file and commit ONLY that path on master tracking origin/master, push (fetch + merge on a
        reject, never a stash, a reset or a checkout). Returns the 8-hex sha of the commit."""
        def body_of(raw):
            nl = '\r\n' if '\r\n' in raw else '\n'
            return raw.rstrip('\r\n') + nl + nl + text.strip('\n').replace('\n', nl) + nl
        return self.write_commit(rel, body_of, subject)

    def write_commit(self, rel, body_of, subject):
        """the file's new text from body_of(its text after a fast-forward to origin/master), committed ONLY on that path and pushed,
        under append_commit's rules (11-07: research_harvest appends checked cards to the study catalog, a JSON file)."""
        br = self.ro('rev-parse', '--abbrev-ref', 'HEAD')[1].strip()
        up = self.ro('rev-parse', '--abbrev-ref', '--symbolic-full-name', '@{u}')[1].strip()
        if br != 'master' or up != 'origin/master':
            raise A.Stop('the study commit goes only on master tracking origin/master (here %s, upstream %s)' % (br, up))
        lock = self._lock()
        try:
            return self._write_commit(rel, body_of, subject)
        finally:
            try:
                os.remove(lock)
            except OSError:
                pass

    LOCK_STALE_S = 600

    def _lock(self):
        """WRITE-LOCK (11-12): one study commit at a time per checkout. On 11-11 21:14Z an orchestrator restart left two harvest
        passes running; both appended to RESEARCH_SOURCES.md, one commit took both lines, the other found nothing to commit and
        wrote its old copy back, so the file stayed one line behind HEAD and every harvest after it stopped (21 times by 11-12)."""
        gd = self.ro('rev-parse', '--absolute-git-dir')[1].strip()
        if not gd or not os.path.isdir(gd):
            gd = os.path.join(self.root, '.git') if os.path.isdir(os.path.join(self.root, '.git')) else self.root
        path = os.path.join(gd, 'b4l_write_commit.lock')
        for _ in range(2):
            try:
                fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                os.write(fd, ('%d %d' % (os.getpid(), time.time())).encode())
                os.close(fd)
                return path
            except FileExistsError:
                try:
                    age = time.time() - os.path.getmtime(path)
                except OSError:
                    continue                                         # it went away between the two calls: try once more
                if age < self.LOCK_STALE_S:
                    raise A.Wait('another study commit runs in this checkout (lock %d s old); the next pass writes' % age)
                try:
                    os.remove(path)                                  # a lock left by a killed pass
                except OSError:
                    pass
        raise A.Wait('the study commit lock could not be taken; the next pass writes')

    def _heal_tail(self, rel, path):
        """STALE-TAIL (11-12): when the file is HEAD's text minus whole lines at its end (an old copy written back, nothing of
        anyone's own in it), put HEAD's tail back and go on. Any other edit is someone's work: the stop stays."""
        try:
            raw = open(path, 'rb').read().decode('utf-8')
        except (OSError, UnicodeDecodeError):
            return False
        rc, head = self.ro('show', 'HEAD:%s' % rel)
        if rc or not head:
            return False
        w = raw.replace('\r\n', '\n').rstrip('\n')
        h = head.replace('\r\n', '\n').rstrip('\n')
        if h == w or not h.startswith(w) or h[len(w)] != '\n':
            return False
        nl = '\r\n' if '\r\n' in raw else '\n'
        open(path, 'wb').write((raw.rstrip('\r\n') + h[len(w):].replace('\n', nl) + nl).encode('utf-8'))
        if self.ro('status', '--porcelain', '--', rel)[1].strip():
            open(path, 'wb').write(raw.encode('utf-8'))              # not clean after all: leave it as it was
            return False
        return True

    def _write_commit(self, rel, body_of, subject):
        path = os.path.join(self.root, *rel.split('/'))
        if self.ro('status', '--porcelain', '--', rel)[1].strip() and not self._heal_tail(rel, path):
            raise A.Stop('%s has uncommitted edits: the commit takes the file whole' % rel)
        # take what others pushed BEFORE the append: two appends at the end of one file conflict in a merge, so the race is closed
        # here (fast-forward only), not left to the merge after a rejected push
        self.wr('fetch', 'origin', 'master')
        if self.ro('rev-list', '--count', 'HEAD..origin/master')[1].strip() not in ('', '0'):
            rc, out = self.wr('merge', '--ff-only', 'origin/master')
            if rc:
                raise A.Stop('this checkout cannot fast-forward to origin/master (unpushed commits of its own?): %s' % out.strip()[-160:])
        raw = open(path, 'rb').read().decode('utf-8')
        body = body_of(raw)
        open(path, 'wb').write(body.encode('utf-8'))
        rc, out = self.wr('commit', '-q', '-m', subject, '--', rel)
        if rc:
            # put the old text back only while the file still holds exactly ours: a newer text is someone's committed work
            try:
                still = open(path, 'rb').read().decode('utf-8') == body
            except (OSError, UnicodeDecodeError):
                still = False
            if still:
                rc2, head = self.ro('show', 'HEAD:%s' % rel)
                if not rc2 and head.replace('\r\n', '\n') == body.replace('\r\n', '\n'):
                    return self.last8(rel)                           # HEAD already holds our text: nothing to undo
                open(path, 'wb').write(raw.encode('utf-8'))         # nothing of ours is left in the shared file
            raise A.Stop('the study commit failed: %s' % out.strip()[-200:])
        mine = self.head8()                                          # OUR commit: a merge on a reject makes a newer HEAD, the evidence names this one
        for _ in range(3):
            rc, out = self.wr('push', 'origin', 'master')
            if not rc:
                return mine
            if not re.search(r'rejected|non-fast-forward|fetch first', out):
                break
            self.wr('fetch', 'origin', 'master')
            rc, mout = self.wr('merge', '--no-edit', 'origin/master')
            if rc:                                                   # a conflict: leave the shared checkout as it was (no MERGE_HEAD, no markers)
                self.wr('merge', '--abort')
                raise A.Stop('the study commit %s could not merge origin/master: %s' % (mine, mout.strip()[-160:]))
        raise A.Stop('the study commit %s is not pushed: %s' % (mine, out.strip()[-200:]))


# ------------------------------------------------------------------------------------------------------- texts
def knob_words(knobs):
    return ' + '.join('%s %s' % (k, v) for k, v in knobs.items())


def prereg_entry(row, tag, script, log, now):
    f = row['fresh']
    d = utc(now)
    return (
        '## %s %s: %s %s (%s, %s), live-fan pre-registration (autoship)\n'
        '- Candidate: %s. Holdout %s better / %s worse, block-bootstrap p %s (%s looks). Fresh accounts (%s, %s accounts, prereg %s):\n'
        '  median %s -> %s, %s better / %s worse, p %s under the %s-look bar %.5g, deaths %s / %s: CONFIRMED.\n'
        '- Weekly live-fan check, written before its send: BASE = live + LIVE_FAN, STACK = BASE + %s on the monthly starts of s4ab.py (the first Monday of each month, s4ab.lm_starts)\n'
        '  (send-lm, script %s, log %s). KEEP when STACK is better than BASE on more starts than worse AND two-sided sign p < 0.05\n'
        '  AND STACK deaths <= BASE deaths. Anything else is DROP and the scoreboard row is marked failed the same step.\n'
        '- Read only, not gated: BASE median, STACK median, low_worse (the starts where the worst low is deeper).%s\n'
        % (d.strftime('%m-%d %H:%MZ'), 'autoship', row['coin'], knob_words(row['knobs']), tag, json.dumps(row['knobs']),
           row['candidate'], row.get('better'), row.get('worse'), row.get('boot_p'), row.get('looks'),
           (f.get('at') or '')[11:], f.get('n'), f.get('prereg') or FRESH_PREREG,
           f['median'][0], f['median'][1], f.get('better'), f.get('worse'), f.get('boot_p'), _looks(f, row),
           0.05 / max(1, int(_looks(f, row) or 1)), (f.get('deaths') or ['?', '?'])[0], (f.get('deaths') or ['?', '?'])[1],
           json.dumps(row['knobs']), script, log,
           (' %s acts only when %s is in the bot\'s B4L_WT_OWN_N_TAGS, checked at the ship.' % (knob_words(row['knobs']), tag))
           if any(k in OWN_N for k in row['knobs']) else ''))


def read_entry(row, tag, pre8, pre_ct, fan, send, now):
    """the read entry: the live-fan numbers and, in one place, the ship's numbers as typed (ship_evidence_check reads them from
    this commit: both medians and better / worse). fan is None for a fan-off tag."""
    f = row['fresh']
    d = utc(now)
    # a fan-on row's fresh pass may carry no median: the fan read's own two medians fill it, exactly as numbers_of does
    # (AUDIT-M2's rule, one call earlier here) - this line ran first on the KEEP path and raised before the read commit.
    med = list(f.get('median') or []) + [None, None]
    live_med = med[0] if med[0] is not None else ((fan or {}).get('base_median'))
    cand_med = med[1] if med[1] is not None else ((fan or {}).get('median'))
    lines = ['## %s %s: %s %s read, %s (autoship)' % (d.strftime('%m-%d %H:%MZ'), row['coin'], knob_words(row['knobs']),
                                                         'live-fan KEEP' if fan else 'fan off, ship on the fresh pass', tag)]
    if fan:
        # the laptop's read (livefan_local) names the STACK deaths 'deaths' and carries no medians: '?' says so, never a guess
        g = lambda *ks: next((fan[k] for k in ks if fan.get(k) is not None), '?')
        lines.append('- READ %sZ (%s, after the pre-registration %s at unix %s): KEEP. STACK better than BASE on %s of %s starts, worse on %s,\n'
                     '  two-sided sign p %s, deaths %s vs %s. Read only: BASE median %s, STACK median %s; the worst low is deeper on %s of %s starts.'
                     % (d.strftime('%H:%M'), os.path.basename(send or 'send'), pre8, pre_ct, g('better'), g('starts'), g('worse'),
                        g('sign_p'), g('stack_deaths', 'deaths'), g('base_deaths'), g('base_median'), g('median'), g('low_worse'), g('starts')))
        risk = fan.get('risk') if isinstance(fan.get('risk'), dict) else None
        if risk:
            lines.append('- Risk (read only): %s - the worst low is deeper on %s of %s starts, median gap %s %%, worst %s %% (start %s).'
                         % (risk.get('risk'), risk.get('deeper'), risk.get('n'), risk.get('median_gap_pct'), risk.get('worst_gap_pct'),
                            risk.get('worst_gap_start')))
    else:
        lines.append('- No live-fan check: %s has the fan off in the bot\'s catalog. The rule is the fresh-accounts pass pre-registered in %s (%s).'
                     % (tag, FRESH_PREREG, pre8))
    lines.append('- The ship\'s numbers in one place (fresh accounts, %s under %s): live median %s -> candidate %s, %s / %s, boot p %s at %s looks (bar %.5g)%s.'
                 % ((f.get('at') or '')[11:], f.get('prereg') or FRESH_PREREG, live_med, cand_med, f.get('better'), f.get('worse'),
                    f.get('boot_p'), _looks(f, row), 0.05 / max(1, int(_looks(f, row) or 1)),
                    ('; live-fan above: %s / %s, %s deaths' % (fan.get('better'), fan.get('worse'),
                                                                g('stack_deaths', 'deaths'))) if fan else ''))
    return '\n'.join(lines) + '\n'


# ------------------------------------------------------------------------------------------------------- the live-fan log
RD_RX = re.compile(r'lm read \d+: (\{.*\})\s*$', re.M)
SEND_RX = re.compile(r'lm send try \d+: "(.+?\.out)"', re.M)


def ssh_fault(rc):
    """is this exit code ssh failing to reach the box (99/255) rather than the command failing on it?"""
    return int(rc or 0) in SSH_FAULT_RC


def log_missing(rc, out):
    """did tail answer that the LOG IS NOT THERE? (rc 1 with "No such file" - the run never started)"""
    text = str(out or "").lower()
    return int(rc or 0) == 1 and ("no such file" in text or "cannot open" in text)


def parse_log(text):
    """('running'|'keep'|'drop'|'error', fan numbers or None, send path or None) from the tail of an s4x log. The KEEP rule is the
    pre-registered one: STACK better than BASE on more starts than worse AND sign p < 0.05 AND STACK deaths <= BASE deaths."""
    send = (SEND_RX.findall(text) or [None])[-1]
    if 'no lm send after' in text:
        return 'error', None, send
    for body in reversed(RD_RX.findall(text)):
        try:
            j = json.loads(body)
        except ValueError:
            continue
        s = j.get('STACK')
        if not isinstance(s, dict) or 'starts' not in s:
            continue                                                  # {"error": "rows not all back"}: still running
        base = j.get('BASE') or {}
        fan = {'starts': s.get('starts'), 'better': s.get('better'), 'worse': s.get('worse'), 'sign_p': s.get('sign_p'), 'median': s.get('median'),
               'base_median': s.get('base_median'), 'stack_deaths': s.get('deaths'), 'base_deaths': base.get('deaths'),
               'low_worse': s.get('low_worse')}
        nums = ('starts', 'better', 'worse', 'sign_p', 'stack_deaths', 'base_deaths')
        if any(isinstance(fan[k], bool) or not isinstance(fan[k], (int, float)) or not math.isfinite(fan[k]) for k in nums):
            return 'error', fan, send                                  # a number missing, NaN, infinite or not a number: never a KEEP (AUDIT-FIX 10)
        keep = fan['better'] > fan['worse'] and fan['sign_p'] < 0.05 and fan['stack_deaths'] <= fan['base_deaths']
        return ('keep' if keep else 'drop'), fan, send
    return 'running', None, send


# ------------------------------------------------------------------------------------------------------- Box
FAN_PY = """import json,os
c=json.load(open(os.path.expanduser('~/bybit_configs_live.json')))
t=c.get('tags') or {}
for tag in %r:
    s=(t.get(tag) or {}).get('settings') or {}
    print('FAN', tag, tag in t, bool(s.get('fan_layer')) and any(s.get(k) for k in s if k.startswith('fan_') and k.endswith('_strength')))
"""


CATALOG_COPY = os.path.expanduser(os.environ.get('B4L_CATALOG_COPY') or '~/B4L/cache/bybit_configs_live.json')
CATALOG_OLD_S = 24 * 3600          # tools/gpu_coin_loop.py copies the bot's catalog once an hour (one read-only scp)
BOX_OFF = ('no laptop route yet: this step (%s) ran on the bot\'s server, which runs the bot only since 11-14, so nothing is '
           'started or asked there (BOX-OFF)')


def fan_map_local(tags, path=None, now=None):
    """{tag: (in the catalog, fan on)}: exactly what FAN_PY printed on the box, read from the laptop's hourly copy of the
    bot's catalog. A copy that cannot be read, or is older than a day, is a stop: a fan flag is never guessed."""
    path = path or CATALOG_COPY
    doc = load_json(path, None)
    t = doc.get('tags') if isinstance(doc, dict) else None
    if not isinstance(t, dict):
        raise A.Stop('the catalog copy %s could not be read (tools/gpu_coin_loop.py refreshes it)' % path)
    age = (now if now is not None else time.time()) - os.path.getmtime(path)
    if age > CATALOG_OLD_S:
        raise A.Stop('the catalog copy %s is %.0f h old: the fan flag is not read from it' % (path, age / 3600.0))
    got = {}
    for tag in set(tags):
        st = (t.get(tag) or {}).get('settings') or {}
        got[tag] = (tag in t, bool(st.get('fan_layer')) and any(st.get(k) for k in st if k.startswith('fan_') and k.endswith('_strength')))
    return got


class Box:
    def __init__(self, run=real_run, git=None, now=time.time, state_path=BOX_STATE, scoreboard=SCOREBOARD):
        self.run, self.git, self.now = run, git or Git(run), now
        self.state_path, self.scoreboard = state_path, scoreboard
        self.st = load_json(state_path, {})

    def ssh(self, cmd, inp=None, timeout=120):
        if box_off():
            raise A.Stop(BOX_OFF % ' '.join(cmd.split()[:2])[:40])
        return self.run(['ssh', '-o', 'ConnectTimeout=15', '-o', 'BatchMode=yes', 'vultr', cmd], inp, timeout)

    def save(self):
        atomic_json(self.state_path, self.st)

    def migrate_tie_drops(self, rows, state):
        """MIGRATE-TIE-DROP (AUDIT-M4, row t_261120155935a66fc9, engine's own ask): a live-fan read that tied on every
        start is a VOID, not a loss - but TIES-VOID (11-19) recorded it as state 'drop' and autoship marked the row
        'failed', so it was never judged again. Measured 11-21 in the live box file: XRP|auto: gpu-XRP6mW_C-9db8cd74,
        fan better 0 / worse 0 / sign_p 1.0 over 91 starts, stage 'failed', the row still in play today.

        One-time and self-annulling: a migrated record no longer carries state 'drop', so a second pass matches nothing.
        The signature REQUIRES a recorded read with starts - the audit's literal rule ('drop' and better == worse == 0)
        also matches a drop whose record holds no fan dict at all, and that is a real loss: measured alongside it,
        NEAR1mW|auto: ap_NEAR1mW_RS7907_11121042 (31 better / 60 worse, sign_p 0.0031 at its stage numbers, no 'fan' in
        the box record) would have been resurrected as a void by the bare rule. Never a guess: rows that are not in
        play today are left alone, so a migration cannot wake a candidate the catalog already dropped.
        """
        lines, live = [], {A.key_of(r) for r in rows}
        for k, v in list(self.st.items()):
            if not isinstance(v, dict) or v.get('state') != 'drop' or k not in live:
                continue
            fan = v.get('fan') if isinstance(v.get('fan'), dict) else None
            n = (fan or {}).get('starts') or 0
            if not n or (fan.get('better') or 0) or (fan.get('worse') or 0):
                continue
            why = ('void: arms identical on all %d starts: the knob did not reach the scorer '
                   '(migrated 11-21 from a tie-DROP recorded before TIES-VOID could re-send it)' % n)
            self.st[k] = {'coin': v.get('coin'), 'tag': v.get('tag'), 'voids': 1, 'void_why': why,
                          'void_sent': v.get('sent'), 'void_prereg': v.get('prereg')}
            st = state.get(k) or {}
            if st.get('stage') == 'failed':
                state[k] = {'stage': 'prereg', 'tie_migrated': 1}
                lines.append('MIGRATE-TIE-DROP %s: the read tied on every start of %s (a void, not a loss); back to '
                             'prereg to be judged where the knob applies' % (k, n))
            else:
                lines.append('MIGRATE-TIE-DROP %s: the tie read is marked void; stage %s stands' % (k, st.get('stage')))
        if lines:
            self.save()
        return lines

    def fan_map(self, tags):
        """{tag: True|False} from the box catalog (booleans only; a tag the catalog does not hold is a stop for that row)"""
        if box_off():
            return fan_map_local(tags)
        rc, out = self.ssh('python3 -', FAN_PY % (sorted(set(tags)),))
        got = {}
        for m in re.finditer(r'^FAN (\S+) (True|False) (True|False)$', out, re.M):
            got[m.group(1)] = (m.group(2) == 'True', m.group(3) == 'True')
        if rc == 99:                        # SSH-WAIT: a timeout is no answer, the next pass asks again
            raise A.Wait('the box did not answer (%s)' % out.strip()[-80:])
        if rc or not got:
            raise A.Stop('the box catalog could not be read: %s' % out.strip()[-120:])
        return got

    def busy(self, row):
        """the same coin has a live-fan run now (never two of one coin at once)"""
        coin = row['coin']
        for k, v in self.st.items():
            if k != A.key_of(row) and v.get('coin') == coin and v.get('state') == 'running':
                return k
        tag = row_tag(row)
        # a run_s4x script of this tag that is running now: the bash process of the script stays while it sleeps between tries
        rc, out = self.ssh("for f in $(pgrep -af 'bash run_s4x' | grep -o 'run_s4x[A-Za-z0-9_]*[.]sh' | sort -u); do "
                           "grep -q '^T=%s$' %s/$f && echo BUSY $f; done; true" % (tag, S4), timeout=60)
        m = re.search(r'^BUSY (\S+)', out, re.M)
        return m.group(1) if m else None

    def prereg_and_start(self, row):
        if box_off():                                   # LIVEFAN-LOCAL: the same check, on this laptop, while the box is off
            out = self._livefan_local(row)
            # FAN-ORPHAN (row t_2611201731524e7c4a): the stage may only advance to fan_started on a row that RECORDED what
            # it sent. A start that writes no sent / log / state leaves a record the read can never answer (the 33.5 h
            # shape), so it is a Stop here instead: the row keeps its stage and a person sees the reason.
            s = self.st.get(A.key_of(row)) or {}
            if not (s.get('sent') or s.get('log') or s.get('state')):
                raise A.Stop('the live-fan check started nothing: no run was recorded for this row '
                             '(no sent, no log, no state)')
            return out
        k = A.key_of(row)
        s = self.st.get(k) or {}
        if s.get('state') == 'running':
            return
        if s.get('state') in ('error', 'drop', 'keep'):
            raise A.Stop('a live-fan run of this row ended (%s): it is not started again' % s['state'])
        other = self.busy(row)
        if other:
            raise A.Wait('a live-fan check of %s runs already (%s)' % (row['coin'], other))
        tag = row_tag(row)
        knob = json.dumps(row['knobs'])
        if "'" in knob:
            raise A.Stop('a quote in the knob JSON cannot go into the box script')
        # steps are saved one by one, so a kill between two of them resumes here and never commits a second pre-registration
        # or starts a second run: starting (sid) -> prereg committed -> script written -> started
        if not s:
            t = self.now()
            sid = 'as%s%s' % (re.sub(r'[^a-z0-9]', '', tag.lower()), utc(t).strftime('%m%d%H%M'))
            s = self.st[k] = {'coin': row['coin'], 'tag': tag, 'script': 'run_s4x%s.sh' % sid, 'log': 's4x_%s.log' % sid, 'state': 'starting',
                              'started': t}
            self.save()
        if not s.get('prereg'):
            s['prereg'] = self.git.append_commit(STUDY, prereg_entry(row, tag, s['script'], s['log'], s['started']),
                                                 'MATH_STUDY_V2: pre-register the %s %s live-fan check (KEEP rule before the send)' % (tag, knob_words(row['knobs'])))
            s['prereg_ct'] = self.git.ct(s['prereg'])
            self.save()
        if not s.get('written'):
            rc, tpl = self.ssh('cat %s' % TEMPLATE)
            if rc == 99:                    # 11-13 SSH-WAIT: the laptop's ssh timed out (ADA 9m sat 4.7 h on the leader): ask again
                raise A.Wait('the box did not answer (%s)' % tpl.strip()[-80:])
            if rc or len(re.findall(r'^T=.*$', tpl, re.M)) != 1 or len(re.findall(r'^KNOB=.*$', tpl, re.M)) != 1:
                raise A.Stop('the box script template %s cannot be filled (rc %s)' % (TEMPLATE, rc))
            text = re.sub(r'^T=.*$', lambda m: 'T=' + tag, tpl, flags=re.M)
            text = re.sub(r'^KNOB=.*$', lambda m: "KNOB='%s'" % knob, text, flags=re.M)
            # 11-06 (engine): the text goes through a Windows text-mode pipe, which writes \r\n; bash then failed at its first
            # line (NEAR26mW's first run: "cd: $'.../s4\r': No such file"). tr drops every \r on the box side.
            rc, out = self.ssh("tr -d '\\r' > %s/%s" % (S4, s['script']), text)
            if rc:
                raise A.Stop('the run script could not be written on the box: %s' % out.strip()[-120:])
            s['written'] = True
            self.save()
        rc, out = self.ssh('test -e %s/%s && echo RAN || true' % (S4, s['log']), timeout=60)
        if 'RAN' not in out:                                         # the log is there when an earlier try did start the script
            # 11-07 01:0xZ: 'cd X && nohup ... &' put the whole cd-and-nohup list in a background subshell that kept ssh's output
            # open, so ssh waited for the script's end and timed out: 4 checks ran to DONE but their rows were handed to the leader.
            # With ';' the '&' backgrounds only the redirected nohup, and ssh returns at once.
            rc, out = self.ssh('cd %s || exit 1; nohup bash %s > %s 2>&1 < /dev/null & echo started' % (S4, s['script'], s['log']))
            if rc or 'started' not in out:
                raise A.Stop('the run script did not start: %s' % out.strip()[-120:])
        s['state'] = 'running'
        self.save()

    def _livefan_local(self, row):
        """LIVEFAN-LOCAL (row t_261116035525c30345): the weekly live-fan check on this laptop while the box is off, the
        same pre-registration and the same KEEP rule. The prereg commit is written BEFORE the run (as the box path does),
        then the two arms are scored by tools/livefan_local.py on the card and the numbers land in self.st[k]['fan'],
        where read() answers from - so autoship's stage machine is unchanged."""
        import livefan_local as L
        k = A.key_of(row)
        s = self.st.get(k) or {}
        retry = s.get('state') == 'error' and not (s.get('local') or s.get('local_retry'))
        if s.get('state') in ('keep', 'drop', 'error') and not retry:
            raise A.Stop('a live-fan run of this row ended (%s): it is not started again' % s['state'])
        if retry:
            # LIVEFAN-RETRY (row t_26111614152449f3ec): a stored 'error' with NO local run yet came from a box run that
            # died with the box era, and livefan_local.py makes the same check on this laptop now - so it is not a
            # person's decision. Clear it, mark the record, and let the flow below run it ONCE here; the mark means a
            # second error (a local one) still stops exactly as the line above.
            s['local_retry'] = 1
            s['state'] = 'starting'
            self.save()
        if s.get('state') == 'running' and s.get('sent'):        # already run HERE; read() answers from self.st
            return
        # AUDIT-M1 (row t_2611201559332cce7f): 'running' alone is not a run. The state used to be saved right after the
        # pre-registration commit, BEFORE any send, so a queue-full pass (L.send -> None) left a record that made the line
        # above return for ever and the check was never sent at all. A record with no send falls through and sends now.
        tag = row_tag(row)
        if not s.get('sent'):
            # SHIP-KERNEL-KNOBS (engine_helper 11-19, row t_261119194041863697, measured): knobs no run applies made the
            # check compare BASE with itself (XRP6mW_C: better 0, worse 0 of 91, recorded DROP). ENCODE-KNOBS (11-20, row
            # t_26112001594097ad4f): a hunt's absolute settings now go as the STACK's catalog fields; a knob that still
            # cannot reach a run, or a field the engine does not read, stops the row at the leader, named, BEFORE a
            # pre-registration commit or a send.
            try:
                L.check_fields(tag, L.stack_of(tag, row.get('knobs') or {}))
            except ValueError as e:
                raise A.Stop(str(e)[:600])
        if not s.get('started'):
            t = self.now()
            # LIVEFAN-RETRY: a run made HERE carries s['local'] from its birth - its later 'error' is real, not a
            # box-era artifact, so the retry branch above never spends a second local run on it.
            # VOID-ERROR-ROWS: a record left by a void check holds only its void count; the new run keeps that count.
            s = self.st[k] = dict(s, coin=row['coin'], tag=tag, state='starting', started=t, where='laptop', local=1)
            self.save()
        if not s.get('prereg'):
            s['prereg'] = self.git.append_commit(
                STUDY, prereg_entry(row, tag, 'laptop', 'laptop', s['started']),
                'MATH_STUDY_V2: pre-register the %s %s live-fan check, laptop read (KEEP rule before the run)' % (
                    tag, knob_words(row['knobs'])))
            s['prereg_ct'] = self.git.ct(s['prereg'])
            # AUDIT-M1: the pre-registration is committed and saved HERE, but the state stays 'starting' - only a
            # recorded send may say 'running' (the line that set it here is what made a queue-full row wait for ever).
            self.save()
        if not s.get('sent'):
            # the check is the box's own send (s4ab.send_lm); with GitHub off it lands in fleet_offload's LOCAL queue,
            # so this pass sends and the following ones read (Box.read), exactly as the box path does
            path = L.send(tag, row.get('knobs') or {})
            if not path:
                return                                  # the queue is full: the next pass sends (state still 'starting')
            s['sent'] = path
            s['local'] = 1                              # made on this laptop: its later 'error' is real, not a box artifact
            s['state'] = 'running'
            self.save()

    def log_missing_for(self, row):
        if box_off():                                   # nothing is asked there: the row keeps its park
            return False
        """FAN-RESTART: is the row's live-fan log STILL missing on the box? (autoship's UNPARK asks this before it sends a
        parked row back to prereg; a row whose log IS there keeps its park, because that error was real.)"""
        s = self.st.get(A.key_of(row))
        if not s:
            return False
        rc, out = self.ssh('tail -n 1 %s/%s' % (S4, s['log']))
        return log_missing(rc, out)

    def local_keep(self, row, s):
        """LIVEFAN-LOCAL-EVIDENCE (engine 11-21 02:2xZ, measured): a KEEP read on this laptop returned the live-fan numbers
        alone, so autoship's ship step stopped DOGE1mT_C (KEEP 62/29, sign p 0.0007, 0 deaths) on 'evidence number missing
        from the read commit: live_med, cand_med, p, looks' - and no read entry was ever committed. The first laptop KEEP
        found it. A laptop KEEP now does what the box KEEP does: the pre-registration must stand before the send, the read
        entry is committed once (its commit is the ship's evidence), and the answer is the ship's numbers (numbers_of)."""
        fan = lf_fields(s.get('fan'))
        m = re.search(r'_(\d{9,11})\.out$', str(s.get('sent') or ''))
        if not m or not s.get('prereg_ct'):
            raise A.Stop('the laptop live-fan KEEP has no send time or pre-registration time: the pre-registration cannot be '
                         'shown to be before the send')
        if int(s['prereg_ct']) >= int(m.group(1)):
            raise A.Stop('the pre-registration (unix %s) is not before the send (unix %s)' % (s['prereg_ct'], m.group(1)))
        if not s.get('read'):
            s['read'] = self.git.append_commit(
                STUDY, read_entry(row, s.get('tag') or row.get('tag'), s.get('prereg'), s['prereg_ct'], fan, s['sent'], self.now()),
                'MATH_STUDY_V2: %s %s live-fan read KEEP (%s/%s, %s deaths, laptop)'
                % (s.get('tag') or row.get('tag'), knob_words(row['knobs'])[:120], fan.get('better'), fan.get('worse'),
                   fan.get('stack_deaths', fan.get('deaths'))))
            self.save()
        return numbers_of(row, s.get('prereg'), s['read'], fan)

    def read(self, row):
        if box_off():
            # LIVEFAN-LOCAL (row t_261116035525c30345): the check was sent to the laptop's own queue (fleet_offload local,
            # the same s4ab send/read as the box); this reads its answer. ('running', fan) keeps autoship waiting, and its
            # LIVE_AFTER_H bar still parks a run that never answers.
            import livefan_local as L
            s = self.st.get(A.key_of(row)) or {}
            if s.get('state') == 'keep':
                return 'keep', self.local_keep(row, s)
            if s.get('state') in ('drop', 'error', 'again'):
                return s['state'], s.get('fan')
            if s.get('sent'):
                try:
                    state, nums = L.read(s['sent'])
                except (A.Wait, A.Stop):                                   # our own routing words are not faults
                    raise
                except Exception as e:
                    # AUDIT-M3 (row t_2611201559345eb2c2, engine's order 17:59Z): the reader can raise on ONE bad send
                    # file - ImportError, a KeyError when one arm's rows are missing, a ValueError on a truncated file -
                    # and autoship's step catches only Wait/Queued/Drop/Stop, so that single unreadable file aborted the
                    # WHOLE pass on every cycle: no row moved, asked rows included, the ones waiting on the bot's live
                    # answer. One bad file is this row's problem, not the lane's - wait, name the fault, read again next
                    # pass. The same shape as fleet_offload's L6 lesson (ship_run_ids caught only OSError).
                    why = '%s: %s' % (type(e).__name__, str(e)[:120])
                    if self.now() - float(s.get('started') or self.now()) > LIVE_AFTER_H * 3600:
                        # A file that keeps failing past the run's own bar is an error for a person, with the fault
                        # named - never a silent retry forever. The comment above this branch has promised a
                        # LIVE_AFTER_H bar on the laptop path since 11-17 while nothing here applied it (measured on
                        # the M1 row): this line is that bar.
                        s['fan'] = dict(s.get('fan') or {}, why='the send file never answered: ' + why)
                        s['state'] = 'error'
                        s['read_at'] = self.now()
                        self.save()
                        return 'error', s['fan']
                    raise A.Wait('the live-fan read failed for now (%s): %s keeps its run, the next pass reads again'
                                 % (why, os.path.basename(s['sent'])))
                if state == 'again':
                    # VOID-ERROR-ROWS (row t_261120151602e14152): the check finished with rows that never ran (DOGE1mT_C,
                    # run 96795078806: 60 of BASE's 91 starts died on a broken CPU shard tree). Nothing is read from it:
                    # the row's run record goes, its void count stays, and autoship's 'again' sends a clean pre-registered
                    # check. A check void VOID_AGAIN_MAX times is an error for the leader, not a loop.
                    n = int(s.get('voids') or 0) + 1
                    if n > VOID_AGAIN_MAX:
                        s.update(state='error', fan=nums, read_at=self.now())
                        self.save()
                        return 'error', nums
                    self.st[A.key_of(row)] = {'voids': n, 'void_why': str((nums or {}).get('why') or '')[:400],
                                              'void_sent': s['sent'], 'void_prereg': s.get('prereg')}
                    self.save()
                    return 'again', nums
                s['fan'] = nums = lf_fields(nums)
                if state in ('keep', 'drop', 'error'):
                    s['state'] = state
                    s['read_at'] = self.now()
                self.save()
                if s.get('state') == 'keep':
                    return 'keep', self.local_keep(row, s)
                if s.get('state') in ('drop', 'error'):
                    return s['state'], s.get('fan')
            if not s.get('sent'):
                # FAN-ORPHAN (round 16's one change, row t_2611201731524e7c4a): a fan stage with no record of a run cannot
                # be read, and until this branch it answered 'running' for ever. Measured 11-20: 0 of 120 rows in
                # autoship_state.json carried sent / state / log / prereg, and the one live find (DOGE1mT_C) sat at
                # {'stage': 'fan_started'} for 33.5 h - no lane, shard or kernel change could move it, and the shard-level
                # FAN-FAIL-FAST rule could not fire because there was no path to hand it. Orphaned is not running: the
                # stage machine re-sends it once and then stops it.
                # AUDIT-M1 (row t_2611201559332cce7f) widens it to the OTHER forever shape: while the box is off, a
                # box-era record (a script + log written THERE, no send HERE - measured 11-21: ENA9mT|auto:
                # ap_ENA9mT_RS485c_11121357 at state 'running', sent null, 9.1 days, and 45 records with a log and no
                # sent) can never answer either, because the box is not there to read. Only a send proves a laptop run.
                return 'orphan', {'why': 'no record of a run (%s)' % (
                    'no sent, no log, no state' if not (s.get('log') or s.get('state'))
                    else 'no laptop send to read: state %r, and the box-era log it waits on comes from a box that is off'
                         % s.get('state'))}
            return 'running', s.get('fan')
        k = A.key_of(row)
        s = self.st.get(k)
        if not s:
            raise A.Stop('no live-fan run is recorded for this row')
        rc, out = self.ssh('tail -n 400 %s/%s' % (S4, s['log']))
        if ssh_fault(rc):
            # FAN-RESTART (engine 11-13): an ssh fault is the BOX not answering, not the run failing. It stays 'running'
            # however long it lasts - the LIVE_AFTER_H bar is about a run that started and never read, and a fault tells
            # us nothing about that.
            return 'running', None
        if log_missing(rc, out):
            # FAN-RESTART: the log never appeared. Measured 21:4xZ: the start's ssh fell inside the SSH-WAIT window
            # (before c58f6066), so the script sits on the box and nothing ever ran - autoship then read that as 'error'
            # after LIVE_AFTER_H and parked NEAR 1m for 16 h. Start the same script again and stay 'running'; only when
            # the script is gone too does the row go back for a clean new run.
            rc2, out2 = self.ssh('cd %s || exit 1; test -f %s && echo yes || echo no' % (S4, s['script']))
            if rc2 == 0 and 'yes' in out2:
                if int(s.get('restarts') or 0) >= MAX_RESTARTS:
                    s['state'] = 'again'
                    self.save()
                    return 'again', None
                rc3, out3 = self.ssh('cd %s || exit 1; nohup bash %s > %s 2>&1 < /dev/null & echo started'
                                     % (S4, s['script'], s['log']))
                if rc3 or 'started' not in out3:
                    raise A.Stop('the live-fan log is missing and the run would not restart: %s' % (out3 or '').strip()[-120:])
                s['restarts'] = int(s.get('restarts') or 0) + 1
                s['started'] = self.now()          # the run's clock begins again with the run
                s['state'] = 'running'
                self.save()
                return 'running', None
            if rc2 == 0:
                s['state'] = 'again'
                self.save()
                return 'again', None
        state, fan, send = parse_log(out) if not rc else ('running', None, None)
        if state == 'running':
            if self.now() - s['started'] > LIVE_AFTER_H * 3600:
                s['state'] = 'error'
                self.save()
                return 'error', None
            return 'running', None
        if state == 'error':
            s['state'] = 'error'
            self.save()
            return 'error', fan
        if state == 'drop':
            s['state'] = 'drop'
            self.save()
            mark_failed(self.scoreboard, row, 'live-fan DROP: better %s worse %s sign p %s deaths %s vs %s'
                        % (fan['better'], fan['worse'], fan['sign_p'], fan['stack_deaths'], fan['base_deaths']), fan)
            return 'drop', fan
        m = re.search(r'_(\d{9,11})\.out$', send or '')
        if not m:
            s['state'] = 'error'
            self.save()
            raise A.Stop('the send line is not in the log tail: the pre-registration cannot be shown to be before the send')
        if s['prereg_ct'] >= int(m.group(1)):
            s['state'] = 'error'
            self.save()
            raise A.Stop('the pre-registration (unix %s) is not before the send (unix %s)' % (s['prereg_ct'], m.group(1)))
        if not s.get('read'):
            s['read'] = self.git.append_commit(STUDY, read_entry(row, s['tag'], s['prereg'], s['prereg_ct'], fan, send, self.now()),
                                               'MATH_STUDY_V2: %s %s live-fan read KEEP (%s/%s, %s deaths)'
                                               % (s['tag'], knob_words(row['knobs']), fan['better'], fan['worse'], fan['stack_deaths']))
        s['state'] = 'keep'
        s['fan'] = fan
        self.save()
        return 'keep', numbers_of(row, s['prereg'], s['read'], fan)


def lf_fields(fan):
    """LIVEFAN-LOCAL-SHIP (engine 11-21 02:4xZ, measured): the laptop's live-fan read (livefan_local) names the STACK
    deaths 'deaths' where the box's read says 'stack_deaths', and every writer here (the read entry, the bot's ask, the
    DROP mark) reads 'stack_deaths': DOGE1mT_C's ship ask died on KeyError 'stack_deaths' before its DM. One name, set
    once where the laptop's numbers come in; nothing is invented (a missing count stays missing)."""
    if not isinstance(fan, dict):
        return fan
    out = dict(fan)
    if not _there(out.get('stack_deaths')) and _there(out.get('deaths')):      # AUDIT-FIX 11: a NaN count is a missing one
        out['stack_deaths'] = out['deaths']
    return out


def with_lf_fields(numbers):
    """the ship's numbers with their fan read in the one field set (lf_fields); anything else passes as it is"""
    if isinstance(numbers, dict) and isinstance(numbers.get('fan'), dict):
        return dict(numbers, fan=lf_fields(numbers['fan']))
    return numbers


def numbers_of(row, prereg, read, fan):
    """the ship's numbers. AUDIT-M2 (forge 11-21, row t_26112015593270d581): a laptop live-fan KEEP is the evidence of a fan-on row whose
    fresh pass may carry no medians at all, and this read row['fresh']['median'] blindly - so the first laptop KEEP reached the ship with
    live_med / cand_med None and autoship's evidence() stopped it for ever ('evidence number missing from the read commit: live_med,
    cand_med'). The fan read's own two medians are the same two numbers on ITS starts (s4ab.read_weekly: median of the finals, base_median
    of the same starts), so they fill a field the fresh pass does not have - live_med from the fan's BASE median, cand_med from its STACK
    median, and better / worse from the fan when the row has none. A number NEITHER source has stays None and still Stops, naming itself."""
    f = row.get('fresh') or {}
    g = fan if isinstance(fan, dict) else {}
    m = f.get('median') or ()
    live = m[0] if len(m) > 0 and m[0] is not None else g.get('base_median')
    cand = m[1] if len(m) > 1 and m[1] is not None else g.get('median')
    return {'live_med': live, 'cand_med': cand,
            'better': f.get('better') if f.get('better') is not None else g.get('better'),
            'worse': f.get('worse') if f.get('worse') is not None else g.get('worse'),
            'p': f.get('boot_p'), 'looks': _looks(f, row), 'prereg': prereg, 'read': read, 'fan': fan}


def unseen_block(row):
    """UNSEEN GATE (engine 11-13, the gate audit ~/B4L/agents/fable/push/GATE_AUDIT.md): every gate before a ship reads only
    bars the hunt traded, so a row ships only with a passing out-of-time read on bars after the hunts' last bar
    (tools/unseen_read.py, prereg ba3497ed): row['unseen'] = {'pass': True, ...}. None when it may ship, else the stop line.
    B4L_AUTOSHIP_UNSEEN_GATE=0 turns the gate off."""
    if os.environ.get('B4L_AUTOSHIP_UNSEEN_GATE', '1') == '0':
        return None
    u = row.get('unseen') if isinstance(row.get('unseen'), dict) else {}
    if u.get('pass') is True:
        return None
    return 'UNSEEN gate: no passing out-of-time read for this row (%s); send one with tools/unseen_read.py' % (
        u.get('why') or 'none yet')


def mark_failed(path, row, why, fan=None):
    rows = load_json(path, None)
    if not isinstance(rows, list):
        raise A.Stop('the scoreboard could not be read to mark the row failed')
    match = [r for r in rows
             if _eq_nan(r.get('coin'), row.get('coin')) and _eq_nan(r.get('candidate'), row.get('candidate'))]      # AUDIT-FIX 13: NaN == NaN is False
    if fan is not None and len(match) > 1:      # AUDIT-FIX 11: several runs of one candidate are told apart by their fan, never all marked
        match = [r for r in match if _eq_nan(r.get('fan'), fan)]
    n = 0
    for r in match:
        r['failed'] = {'at': utc().strftime('%Y-%m-%dT%H:%MZ'), 'by': 'autoship', 'why': why}
        n += 1
    if n != 1:
        raise A.Stop('%d scoreboard rows match %s: not marked failed' % (n, row.get('candidate')))
    atomic_json(path, rows)


# ------------------------------------------------------------------------------------------------------- staleness
def last_ship_ts(key, path=None):
    """the newest ship of a store key in studies/out/ship_log.jsonl ('YYYY-MM-DDTHH:MMZ'), or ''"""
    path = path or SHIP_LOG
    best = ''
    try:
        for ln in open(path, encoding='utf-8'):
            try:
                r = json.loads(ln)
            except ValueError:
                continue
            if key in (r.get('replaced_pins') or []) + (r.get('pinned') or []) and str(r.get('ts') or '') > best:
                best = str(r['ts'])
    except OSError:
        pass
    return best


def stale_reason(row, ship_log=None):
    """None, or why the row's fresh read no longer says anything about the live world: the store key was shipped at or after it (a
    relative knob would scale twice, an old row's stack was read against the old live: engine-ship traps 'reading a knob twice')"""
    at = ((row.get('fresh') or {}).get('at') or '')
    try:
        key = tag_to_key(row_tag(row))
    except A.Stop:
        return None
    ts = last_ship_ts(key, ship_log)
    if ts and at <= ts:
        return 'stale: %s was shipped at %s, not before the fresh read of this row (%s)' % (key, ts, at or 'no time')
    return None


# ------------------------------------------------------------------------------------------------------- Store
def _r(x):
    return float('%.12g' % x)


def _scale(v, f):
    return [_r(x * f) for x in v] if isinstance(v, list) else _r(v * f)


def _plain(v):
    """a bare genome knob keeps its JSON type; a str that means a number is read as one"""
    if isinstance(v, str):
        try:
            return int(v)
        except ValueError:
            try:
                x = float(v)
                return x if math.isfinite(x) else v      # '1e999' is inf: no number the store or JSON holds, keep the text
            except ValueError:
                return v
    return v


WT_ABS = {'B4L_WT_N1': ('wt_n1', int), 'B4L_WT_N2': ('wt_n2', int), 'B4L_WT_N3': ('wt_n3', int), 'B4L_WT_N4': ('wt_n4', int),
          'B4L_WT_SIG': ('wt_sig', int), 'B4L_WT_CIK': ('wt_cik', float), 'B4L_WT_SRC': ('wt_src', str)}


def bot_env_names():
    """BOT-READS-LIVE (engine 11-26 03:1xZ): the env knobs the live bot reads, from the bot's own published list (loop_v2's
    hourly read of bot/current/data/live-knobs.json). A set() when no reading exists: nothing is taken by DM then."""
    try:
        import loop_v2
        return set((loop_v2.live_knob_list() or {}).get('env_read') or [])
    except Exception:                                    # noqa: BLE001 - no list: the knob stays unmapped, as before
        return set()


def fields_from_knobs(knobs, current):
    """{field: (new value, needs --add)} from the stack's knobs and the store entry's settings now. A knob it cannot map, or a field
    the store lacks for a relative knob, is a stop (the sim raises on a key its config lacks: no default is invented)."""
    out = {}
    bot_env = bot_env_names()                # BOT-READS-LIVE: an env knob the bot reads is taken by its DM, never a store field

    def cur(f):
        if f in out:
            return out[f][0]
        if f not in current:
            raise A.Stop('the store entry has no %s to scale' % f)
        return current[f]
    try:
        for k, v in knobs.items():
            if k == FIELDS_KEY:
                # FIELD-KNOB: a GPU find. Its knob IS the settings (the gate's field-level arm), each an absolute new value
                for n, val in (json.loads(v) if isinstance(v, str) else dict(v)).items():
                    out[n] = (val, n not in current)
                continue
            if not str(k).startswith('B4L_') and k in current:
                # BARE FIELD-KNOB (AUTOSHIP-LF-P, engine row t_261115204455e5bde3 11-15): a GPU hunt writes its WHOLE
                # genome flat as knobs - lf_p 0.16, lf_set_thr 95, clf_t2_end 200, bblf_ss_p 26.04 ... - and the row
                # gpu-NEAR9mT_C-09c1117f stopped 'unmapped knob lf_p' because only B4L_ levers and _FIELDS were known.
                # The live settings entry IS the vocabulary: a bare name the store already holds is an absolute field
                # value (autoship never ADDS a setting a genome does not have); anything else stays an unmapped stop.
                out[str(k)] = (_plain(knobs[k]), False)
                continue
            _li = re.match(r'^(.+)_(\d+)$', str(k)) if not str(k).startswith('B4L_') else None
            if _li:
                _f = _li.group(1)
                _src = out[_f][0] if _f in out else current.get(_f)
                if isinstance(_src, list) and 1 <= int(_li.group(2)) <= len(_src):
                    # LIST-ITEM KNOB (AUTOSHIP-LIST-ITEMS, engine 11-15): the genome names a list's items 1-based, tp_long_1..5 =
                    # tp_long[0..4] (hunter/apply_diamond.py:288). After lf_p was mapped, gpu-NEAR9mT_C-09c1117f stopped on
                    # 'unmapped knob tp_long_1'. Each item writes into ONE copy of the list, so 5 items make one field write.
                    _j = int(_li.group(2)) - 1
                    _lst = list(out[_f][0]) if _f in out else list(_src)
                    _lst[_j] = _plain(knobs[k])
                    out[_f] = (_lst, out[_f][1] if _f in out else False)
                    continue
            v = str(v).strip()
            if k in WT_ABS:
                f, t = WT_ABS[k]
                out[f] = (t(v), f not in current)
            elif k == 'B4L_TP_SCALE':
                who, _, kk = v.upper().rpartition(':')
                who = who or 'LS'
                if not set(who) <= {'L', 'S'}:
                    raise A.Stop('unmapped knob %s %s' % (k, v))
                for s, f in (('L', 'tp_long'), ('S', 'tp_short')):
                    if s in who:
                        out[f] = (_scale(cur(f), float(kk)), False)
            elif k == 'B4L_TP_LEVEL':
                p = v.upper().split(':')
                if len(p) not in (2, 3):
                    raise A.Stop('unmapped knob %s %s' % (k, v))
                who, j, kk = p if len(p) == 3 else ['LS'] + p
                who = who or 'LS'                   # ':1:1.5' names no side: LS, as B4L_TP_SCALE and the 2-part form read it
                if not set(who) <= {'L', 'S'} or int(j) < 1:
                    raise A.Stop('unmapped knob %s %s' % (k, v))
                for s, f in (('L', 'tp_long'), ('S', 'tp_short')):
                    if s in who:
                        lst = list(cur(f))
                        lst[int(j) - 1] = _r(lst[int(j) - 1] * float(kk))
                        out[f] = (lst, False)
            elif k == 'B4L_CFG_SCALE':
                for n, fac in json.loads(v).items():
                    out[n] = (_scale(cur(n), float(fac)), False)
            elif k in bot_env:
                continue                             # BOT-READS-LIVE: the bot reads it (its artifact); the ship's DM carries it
            else:
                raise A.Stop('unmapped knob %s' % k)
    except (ValueError, IndexError, TypeError) as e:
        raise A.Stop('unmapped knob value %s: %s' % (knobs, str(e)[:80]))
    return out


def read_store_settings(key):
    """the settings of one store entry, read only (live_change's own gh read)"""
    import base64
    import live_change as L
    if L.gh_off():
        # STORE-LOCAL (11-15): with GitHub off the store is read as the last ship left it, from this computer's ship records
        try:
            doc = json.loads(L.last_ship_copy()[0])
        except (SystemExit, ValueError) as e:
            raise A.Stop('%s: %s' % (A.STORE_READ, str(e)[:160]))
    else:
        rc, out = real_run(['gh', 'api', 'repos/%s/contents/%s' % (L.REPO, L.PATH), '-H', 'Accept: application/vnd.github.raw'], timeout=90)
        try:
            doc = json.loads(out[out.index('{'):])
        except ValueError:
            try:
                doc = json.loads(base64.b64decode(json.loads(out)['content']))
            except Exception:                                   # noqa: BLE001
                if A.TRANSIENT.search(out or ''):               # STORE-RETRY 11-12: a network fault waits for the next pass
                    raise A.Wait('the store read failed for now (%s); the next pass asks again' % out.strip()[-80:])
                raise A.Stop('the store could not be read: %s' % out.strip()[-120:])
    ent = L.configs(doc).get(key)
    if not isinstance(ent, dict) or not isinstance(ent.get('settings'), dict):
        if key.startswith('sweep_'):
            # DAILY-RESTART-QUEUE (engine 11-17 00:0xZ, the admin: "it should be automatic ... on the daily restart of
            # the bot"): a sweep the store does not hold is not a person's park. autoship turns this signal into a queue
            # entry for the bot's daily restart; the message keeps the old words so every reader still says why.
            raise A.Queued(key)
        raise A.Stop('the store has no entry %s' % key)
    return ent['settings']


def _same(a, b):
    """live equality: numbers with the rounding the store carries, lists element-wise, else strings"""
    if isinstance(a, list) or isinstance(b, list):
        return isinstance(a, list) and isinstance(b, list) and len(a) == len(b) and all(_same(x, y) for x, y in zip(a, b))
    try:
        return abs(float(a) - float(b)) <= 1e-9 * max(1.0, abs(float(a)), abs(float(b)))
    except (TypeError, ValueError):
        return str(a) == str(b)


class Store:
    def __init__(self, read_settings=read_store_settings, shipped=SHIPPED):
        self.read_settings, self.shipped = read_settings, shipped

    def held_fields(self, held):
        """a shipped.json entry's knobs in FIELD form: new entries are written that way (engine DM 75991:
        NEAR26mW {wt_n1 20, bblf_ss_p 55.335, bblf_set_p 44.268}); old ones carry B4L_ knob names, mapped
        through the same table the ship uses; FIELDS_KEY entries are settings verbatim"""
        out = {}
        for k, v in (held or {}).items():
            if k == FIELDS_KEY:
                for n, x in (json.loads(v) if isinstance(v, str) else dict(v)).items():
                    out[n] = x
            elif k in WT_ABS:
                try:
                    out[WT_ABS[k][0]] = WT_ABS[k][1](str(v).strip())
                except (ValueError, TypeError):
                    pass
            elif not str(k).startswith('B4L_'):
                out[str(k)] = v
        return out

    def live_field_dup(self, row, held, current=None):
        """AUTOSHIP-NO-RESHIP (engine DM 75991, 11-15): the knob-NAME comparison missed V69's twin - a row of
        B4L_WT_N1 '20' + B4L_CFG_SCALE {bblf_ss_p .85, bblf_set_p .85} against a shipped entry written in FIELD
        form; only the UNSEEN gate stopped it, and a ship would have scaled x0.85 a SECOND time. Here the same
        stack is compared in field form against the live values (shipped.json + the store copy):
        - a relative knob whose field the shipped entry set AND the store still holds at that value -> Stop
          (LEADER): that scale would apply twice, the stack has no fresh proof - re-hunt from the shipped base;
        - every field of the stack equal to the store now -> 'live' (the chain skips the row as already shipped);
        - else None. An unreadable store is None here: fields_for is the hard gate before any act.
        current may be passed in (fields_for read it already - exactly one store read per path)."""
        knobs = row.get('knobs') or {}
        if not knobs:
            return None
        if current is None:
            try:
                current = self.read_settings(tag_to_key(row_tag(row)))
            except (A.Stop, A.Wait):
                return None
        held_f = self.held_fields(held)
        rel = set()
        for k, v in knobs.items():
            try:
                if k == 'B4L_CFG_SCALE':
                    rel |= set(json.loads(str(v)).keys())
                elif k == 'B4L_TP_SCALE':
                    who = str(v).upper().rpartition(':')[0] or 'LS'
                    rel |= {f for s, f in (('L', 'tp_long'), ('S', 'tp_short')) if s in who}
                elif k == 'B4L_TP_LEVEL':
                    p = str(v).upper().split(':')
                    who = (p[0] if len(p) == 3 else 'LS') or 'LS'     # an empty side is LS, as fields_from_knobs reads it
                    rel |= {f for s, f in (('L', 'tp_long'), ('S', 'tp_short')) if s in who}
            except (ValueError, TypeError):
                pass
        twice = ['%s: the store holds %s, exactly the shipped value' % (f, current.get(f))
                 for f in sorted(rel) if f in held_f and _same(current.get(f), held_f[f])]
        if twice:
            raise A.Stop('AUTOSHIP-NO-RESHIP: %s would apply a relative knob a SECOND time (%s); the live value '
                         'already holds that scale - hunt the stack again from the shipped base'
                         % (row['coin'], '; '.join(twice)))
        try:
            intended = fields_from_knobs(knobs, current)
        except A.Stop:
            return None                                  # unmapped knobs: the real path stops on them itself
        if intended and all((not add) and f in current and _same(new, current[f]) for f, (new, add) in intended.items()):
            return 'live'
        return None

    def knobs_to_apply(self, row, current=None):
        """the stack's knobs minus those a shipped.json entry of this coin already holds (relative knobs scale twice otherwise);
        since 11-15 also in FIELD form: 'live' when every field of the stack equals the store now (AUTOSHIP-NO-RESHIP).
        current may come from the caller (fields_for) so the store is read exactly once per path."""
        label = ship_label(row)                         # SHIP-LABEL: this row's tag's own entry, never its bare coin's
        held = ((load_json(self.shipped, {}).get(label) or {}).get('knobs') or {}) if label else {}
        left = {k: v for k, v in (row.get('knobs') or {}).items() if held.get(k) != v}
        if not left:
            raise A.Drop('ALREADY LIVE: every knob of %s is in shipped.json' % label)
        if len(left) != len(row.get('knobs') or {}):
            raise A.Drop('part of the stack of %s is in shipped.json (%s): its fresh read was made on the full stack against the old base, so the rest has no fresh proof of its own; hunt it again from the shipped base'
                         % (label, ', '.join(sorted(set(row['knobs']) - set(left)))))
        if self.live_field_dup(row, held, current) == 'live':
            return 'live'
        return left

    def fields_for(self, row):
        if not row.get('knobs'):
            raise A.Stop('unmapped knob: the row has no knobs')
        tag = row_tag(row)
        key = tag_to_key(tag)
        current = self.read_settings(key)
        knobs = self.knobs_to_apply(row, current)
        if knobs == 'live':                              # mid-chain the answer is the old ALREADY LIVE stop
            raise A.Stop('ALREADY LIVE: the store already holds every field of %s' % knob_words(row['knobs']))
        fields = fields_from_knobs(knobs, current)
        if SWEEP_RX.match(tag):
            # a sweep ships only what its fresh read scored: the engine reads these names from a sweep's params
            # (arm_fields.SWEEP_FIELDS); order_usd_t0 is hunted too, but the read sizes by the bot's own rung, so it has
            # no evidence and never goes to the store
            sys.path.insert(0, os.path.join(ROOT, 'studies'))
            import arm_fields as AF
            fields = {f: v for f, v in fields.items() if f in AF.SWEEP_FIELDS}
        fields = {f: (new, add) for f, (new, add) in fields.items() if current.get(f) != new}
        if not fields:
            raise A.Stop('ALREADY LIVE: the store already holds every field of %s' % knob_words(knobs))
        return {'tag': tag, 'key': key, 'knobs': knobs, 'fields': fields, 'before': {f: current.get(f) for f in fields},
                'settings': current}


# ------------------------------------------------------------------------------------------------------- Route
# the store commit as ship_route prints it ('change: K.F live_change done, store commit 24b87981, pin and ship log written') and as
# live_change itself does ('store commit 24b87981, read back equal'). 11-07 01:1xZ (engine): only the second was read, so V27's
# store commit was never recorded and its row waited at the mark for a person; every AUTOSHIP ship would have.
STORE_RX = re.compile(r'store commit ([0-9a-f]{7,40})\b')


# -------------------------------------------------------------------------------------------- AUTOSHIP-DM (engine DM 75952)
def say_cc_path():
    """the same two places every fleet tool looks for the cc CLI (COMMANDS.md); the first that exists wins"""
    for p in (os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter', 'cc.py'),
              os.path.join(os.path.expanduser('~'), 'B4L_work', 'cc_fallback', 'cc.py')):
        if os.path.exists(p):
            return p
    return os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter', 'cc.py')


def cc_say_argv(file_path):
    """the ONE way an ask leaves: cc say --as engine --to bot --file <file> (never a person's token, never the hub API directly)"""
    return [sys.executable, '-X', 'utf8', '-B', say_cc_path(), 'say', '--as', 'engine', '--to', 'bot', '--file', str(file_path)]


def real_say(file_path):
    """send the ask and return its DM seq; cc answers 'ok dm:bot seq <n>' - anything else stops the row, nothing is guessed"""
    rc, out = real_run(cc_say_argv(file_path), None, 120)
    if rc:
        raise A.Stop('the ask DM was not sent (cc say rc %s): %s' % (rc, str(out)[-160:]))
    m = re.search(r'\bseq (\d+)', str(out))
    if not m:
        raise A.Stop('the ask send did not answer with a DM seq: %s' % str(out)[-160:])
    return int(m.group(1))


DM_PAGES_MAX = 300      # REPORT-READ-ALL: 10 messages a page; 300 pages is more than the hub's 24 h of DMs


def real_replace_report():
    """SHIP-LOG-REPLACE: bot's newest daily_restart report, read only from the hub (bot republishes it after every --apply that
    reaches a restart, applied or refused; bot a743428). {} when the hub has none."""
    sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
    import cc as CC
    body = CC.Hub('engine').call('/api/artifacts/read?rel=' + REPLACE_REPORT_REL).get('body') or ''
    try:
        return json.loads(body) if body.strip() else {}
    except ValueError:
        return {}          # a truncated or plain-text body is no report: the next pass reads it again (never a failed pass)


def _ship_lines(path):
    """the ship_log's lines as dicts, a bad line skipped (one bad line must never hide the others from the duplicate check)"""
    out = []
    try:
        with open(path, encoding='utf-8') as fh:
            for ln in fh:
                if not ln.strip():
                    continue
                try:
                    out.append(json.loads(ln))
                except ValueError:
                    continue
    except OSError:
        pass
    return out


def replace_queue_entries(path=None):
    """SHIP-LOG-REPLACE: engine's daily-restart queue entries (the file autoship.queue_add writes), [] when unreadable"""
    try:
        with open(A.queue_path(path), encoding='utf-8') as fh:
            doc = json.load(fh)
    except (OSError, ValueError):
        return []
    es = doc.get('entries') if isinstance(doc, dict) else doc
    return [e for e in es if isinstance(e, dict)] if isinstance(es, list) else []      # a scalar is no entry list


def replace_ship_lines(report, old, queue=None):
    """SHIP-LOG-REPLACE (row t_2612041509507309f0, engine 12-04): the ship_log lines bot's restart report owes - ONE per tag
    the report lists applied. The REPLACE route (daily_restart.py taking engine's queue entries that no autoship row
    walks: SWEEP-REPLACE, the re-scores) reached the bot 12-03 23:32Z and 12-04 18:03Z, yet the log's last ship stayed
    12-02 06:30Z, so the ships meter and the admin's live page said nothing went live for 2.5 days. A tag is owed when
    the report is an applied restart (schema b4l.daily_restart/1, apply, restarted, safe_restart_rc 0), the tag has at
    least one knob change, it is not in not_loaded, and the result's 'live ...' list (when it has one) names it. An
    entry autoship queued itself (its queue line's 'by' starts 'autoship', or the log already holds its 'autoship entry
    <at>' line) is autoship's to record, never twice. ts is the report's own minute; source is the queue entry's study
    (prereg, result and landing commits) and its row; taken is the report's own result line. A line with this report's
    'at' in its route and this tag in its ship id is never written twice. Sizing never appears (the report drops it
    before the plan). (pure)"""
    rep = report if isinstance(report, dict) else {}
    if (rep.get('schema') != 'b4l.daily_restart/1' or rep.get('apply') is not True or rep.get('restarted') is not True
            or str(rep.get('safe_restart_rc')) != '0'):
        return []
    at = str(rep.get('at') or '')
    if not re.match(r'\d{4}-\d\d-\d\dT\d\d:\d\d', at):
        return []
    ts = at[:16] + 'Z'
    m = re.search(r'\blive (.+)$', str(rep.get('result') or ''))
    live = {t.strip() for t in m.group(1).split(',') if t.strip()} if m else None
    gone = {str(g.get('tag') if isinstance(g, dict) else g) for g in (rep.get('not_loaded') or [])}
    q = {(str(e.get('tag') or ''), str(e.get('at') or '')): e for e in queue or [] if isinstance(e, dict)}
    out, seen = [], set()
    for p in rep.get('planned') or []:
        if not isinstance(p, dict):
            continue
        tag, pat = str(p.get('tag') or ''), str(p.get('at') or '')
        ch = [c for c in (p.get('changes') or []) if isinstance(c, dict) and c.get('knob')]
        if not tag or not ch or tag in seen or tag in gone or (live is not None and tag not in live):
            continue
        seen.add(tag)
        ent = q.get((tag, pat)) or {}
        mine = [x for x in old or [] if str(x.get('ship') or '').endswith('-' + tag)]
        if (str(ent.get('by') or '').startswith('autoship')
                or any(pat and ('autoship entry %s' % pat) in str(x.get('route') or '') for x in mine)
                or any(('report %s' % at) in str(x.get('route') or '') for x in mine)):
            continue
        study = str((ent.get('fresh') or {}).get('study') or '')
        out.append({
            'ship': '%s-%s' % (ts.replace('-', '').replace(':', ''), tag), 'ts': ts, 'pinned': [], 'replaced_pins': [],
            'route': 'bot daily restart (replace entry %s, report %s)' % (pat, at),
            'go': '%s %d knob(s) by REPLACE: %s (%s)' % (
                tag, len(ch), ', '.join('%s %s->%s' % (c.get('knob'), c.get('before'), c.get('after')) for c in ch), p.get('row')),
            'source': ('%s; row %s' % (study, ent.get('row') or p.get('row'))) if study else 'row %s (no queue entry %s read)' % (
                p.get('row'), pat),
            'taken': 'report %s: %s' % (at, str(rep.get('result') or '')[:300]),
            'store': "none (queue): bot's restart report %s lists %s live (restarted, rc 0, %d not loaded; %s %s)" % (
                at, tag, len(gone), p.get('where'), p.get('key')),
            'rollback': 'the report\'s before values (%s), by a queue entry' % ', '.join(
                '%s=%s' % (c.get('knob'), c.get('before')) for c in ch)})
    return out


def real_dm_read(since):
    """read back the dm:engine channel FROM <since> (a range read; the hub cursor is not what this uses) -> (msgs, cursor).
    REPORT-READ-ALL (engine 11-23 07:0xZ, measured on the live hub): GET /api/messages?since=N answers the OLDEST 10
    messages after N, and since=0 answers none. One page a step meant a queue entry born with cursor 0 never read the
    bot's report (DOGE3mSWP and NEAR6mSWP sat 'DM cursor 0' after going live at 06:30Z), and one far behind needed ~90
    steps (45 h) to reach today's. Every page is read now, from 1 when the cursor is unknown."""
    sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
    import cc as CC
    hub = CC.Hub('engine')
    cur, out = max(1, int(since or 0)), []
    for _ in range(DM_PAGES_MAX):
        msgs = hub.call('/api/messages?channel=dm:engine&since=%d' % cur).get('messages') or []
        page = [{'seq': int(m.get('seq') or 0), 'from': str(m.get('sender') or ''), 'body': str(m.get('body') or ''),
                 'ts': str(m.get('ts') or '')}            # the hub's message object carries `sender`, never `from`
                for m in msgs]
        new = [m for m in page if m['seq'] > cur or not out]
        top = max([m['seq'] for m in page] + [cur])
        out += [m for m in new if m not in out]
        if not page or top <= cur:
            break
        cur = top
    return out, max(1, max([m['seq'] for m in out] + [int(since or 0)]))


def same_knob(have, want):
    """AUTOSHIP-SWEEP-CLOSE: one knob of a sweep entry against the bot's sweep file - numbers equal to 1e-9 relative (both
    are JSON floats of the same value), lists element by element, a bool only to a bool, anything else by =="""
    if isinstance(want, bool) or isinstance(have, bool):
        return isinstance(want, bool) and isinstance(have, bool) and have == want
    if isinstance(want, (int, float)) and isinstance(have, (int, float)):
        # AUDIT-FIX(t_261206012738a551bf) T33: pure relative tolerance degenerates at the ends - it is 0 at want=0
        # (a real zero knob rejected have=1e-12) and inf-inf=NaN made identical infinities unequal. Exact equality
        # first (covers inf==inf); a non-finite that is not identical never matches; at want=0 the 1e-9 is absolute.
        if have == want:
            return True
        try:
            h, w = float(have), float(want)
        except OverflowError:            # a huge int is unequal here (equality was handled above)
            return False
        if not (math.isfinite(h) and math.isfinite(w)):
            return False
        return abs(h - w) <= (1e-9 * abs(w) if w else 1e-9)
    if isinstance(want, (list, tuple)) and isinstance(have, (list, tuple)):
        return len(want) == len(have) and all(same_knob(h, w) for h, w in zip(have, want))
    return have == want


def says_live(body, tag):
    """LIVE-ANSWER-STRICT (engine 11-21 18:3xZ, measured): True only when the bot's text CLAIMS the tag is live - 'live
    <tag>' (the V69 answer form) or '<tag> is (now) live'. Both words anywhere in one message used to ship a row: the
    bot's DM 82124 ("DOGE1mT_C read from the hub queue ... It loads at 11-22 06:30Z, and you get the live/refused line
    from that run's report") marked DOGE1mT_C shipped 12 h before the bot loads it. The tag is a whole word (review H1b:
    the tag set has prefix pairs, ADA3mSWP/ADA3mSWPW)."""
    t = r'(?<![A-Za-z0-9_])' + re.escape(tag) + r'(?![A-Za-z0-9_])'
    # REPORT-LIST (engine 11-23 07:0xZ, measured): the bot's 06:30Z report names every tag it loaded in ONE list - 'live
    # DOGE3mSWP, NEAR1mSWP, NEAR6mSWP' - and only the first tag after 'live' matched, so NEAR1mSWP and NEAR6mSWP would
    # never be marked live. A tag later in that comma (or 'and') list is claimed live too.
    return bool(re.search(r'(?i:\blive\b)\s*:?\s*' + LIST_HEAD + t, body)
                or re.search(t + r'(?i:\s+is\s+(?:now\s+)?live\b)(?!\s*/)', body))


LIST_HEAD = r'(?:[A-Za-z0-9_]+\s*(?:,|\band\b)\s*)*'   # REPORT-LIST: the tags before this one in the same list


def says_refused(body, tag):
    """AUTOSHIP-WT-QUEUE part 4 (row t_261121180439500245): the bot's REFUSE word for its 06:30Z report line -
    the brief's 'live/refused line'. Mirrors LIVE-ANSWER-STRICT: the tag as a whole word, either 'refused <tag>'
    or '<tag> refused / is refused'. The planted negative is DM 82124's own text: 'you get the live/refused line
    from that run's report' says NOTHING was refused and must answer False."""
    t = r'(?<![A-Za-z0-9_])' + re.escape(tag) + r'(?![A-Za-z0-9_])'
    return bool(re.search(r'(?i:\brefus\w*\b)\s*:?\s*' + LIST_HEAD + t, body)
                or re.search(t + r'(?i:\s+(?:is\s+|was\s+)?(?:now\s+)?refus\w*)', body))


class Route:
    def __init__(self, run=real_run, git=None, box=None, ship_route=None, scoreboard=SCOREBOARD, shipped=SHIPPED, now=time.time,
                 state_path=BOX_STATE, pins=None, say=None, dm_read=None, ask_file=None, local_read=None,
                 sweep_copy=None, ship_log=None, ruin=None):
        self.sweep_copy = sweep_copy or SWEEP_COPY        # AUTOSHIP-SWEEP-CLOSE: the bot's sweep file, the local copy
        self.ship_log = ship_log or SHIP_LOG              # AUTOSHIP-SWEEP-CLOSE part 2: the tracked ship log
        self.ruin = ruin                                 # SHIP-RUIN-GATE: the live pass sets ruin_gate.block; tests keep None
        self.run, self.git, self.box, self.now = run, git or Git(run), box, now
        # UNSEEN-AUTO (row t_261116010905911419 part 2): with the box off the chain runs the same preregistered read on
        # this laptop (tools/unseen_read.py send-local, GPU first). Tests inject local_read.
        self.local_read = local_read
        self.pins = pins or os.path.join(ROOT, 'compute', 'live_picks_pinned.json')
        self.ship_route = ship_route or os.environ.get('AUTOSHIP_SHIP_ROUTE') or os.path.join(ROOT, 'tools', 'ship_route.py')
        self.scoreboard, self.shipped, self.state_path = scoreboard, shipped, state_path
        self.ships = load_json(state_path + '.ships', {})
        # AUTOSHIP-DM (engine DM 75952, 11-15): under gh_off the ship becomes an ASK to the bot over the DM channel.
        # The ask leaves only through cc say as engine to bot; the answer is read back as a RANGE read of dm:engine
        # (no hub cursor is advanced - engine's own wakes are untouched). Tests inject both.
        self.say = say or real_say
        self.dm_read = dm_read or real_dm_read
        self.ask_file = ask_file or (state_path + '.ask')
        self.last_ask = {}
        self.last_queue = {}             # AUTOSHIP-WT-QUEUE: a WT box_off ship sets it (advance maps it to queued_restart)

    def sr(self, *args):
        return self.run([sys.executable, '-X', 'utf8', '-B', self.ship_route] + list(args), None, 600)

    def evidence_text(self, row, numbers):
        f = row['fresh']
        fan = numbers.get('fan')
        return ('fresh %s->%s %s/%s%s (prereg %s, read %s)' % (
            numbers['live_med'], numbers['cand_med'], numbers['better'], numbers['worse'],
            ('; live-fan %s weekly %s/%s, %s deaths' % (fan['starts'], fan['better'], fan['worse'], fan['stack_deaths'])) if fan else '; fan off',
            numbers['prereg'], numbers['read']))

    def ensure_read(self, row, numbers, dry):
        """a fan-off row has no live-fan read yet: its read commit (the ship's numbers) is written here, before the ship; the
        pre-registration is the fresh-holdout rule. In a dry pass nothing is written and the ship runs with its evidence marked unchecked."""
        if numbers.get('read'):
            return numbers
        pre8 = self.git.last8(FRESH_PREREG)
        if dry or not pre8:
            return dict(numbers, prereg=pre8 or 'none', read='none', unchecked=True)
        tag = row_tag(row)
        rd = self.git.append_commit(STUDY, read_entry(row, tag, pre8, self.git.ct(pre8), None, None, self.now()),
                                    'MATH_STUDY_V2: %s %s fresh pass, fan off (ship numbers)' % (tag, knob_words(row['knobs'])))
        return dict(numbers, prereg=pre8, read=rd)

    def ship_args(self, row, plan, numbers, dry):
        fan = numbers.get('fan')
        risk = ('worst low deeper on %s/%s starts' % (fan['low_worse'], fan['starts'])) if fan else 'no live-fan check (fan off)'
        unseen_risk = (row.get('unseen') or {}).get('risk') if isinstance(row.get('unseen'), dict) else None
        if unseen_risk:                                 # UNSEEN-DIP-RISK (the admin 11-21): the dip is a named risk, not a gate
            risk += '; UNSEEN risk named, not a veto: ' + '; '.join(str(x) for x in unseen_risk)
        field_knob = FIELDS_KEY in plan['knobs']
        if any(k in OWN_N for k in plan['knobs']) or (field_knob and TAG_RX.match(plan['tag'])
                                                       and any(f in WT_OWN_FIELDS for f in plan['fields'])):
            risk += '; the bot must add %s to B4L_WT_OWN_N_TAGS or the setting never reaches live' % plan['tag']
        # FIELD-KNOB: ship_route takes a field-level knob in its JSON form, and it names exactly the fields that ship
        knob = json.dumps({FIELDS_KEY: {f: new for f, (new, _add) in plan['fields'].items()}}) if field_knob else knob_words(plan['knobs'])
        a = ['ship', '--tag', plan['tag'], '--key', plan['key'], '--knob', knob,
             '--live-med', str(numbers['live_med']), '--cand-med', str(numbers['cand_med']), '--better', str(numbers['better']),
             '--worse', str(numbers['worse']), '--p', str(numbers['p']), '--looks', str(numbers['looks']),
             '--evidence', self.evidence_text(row, numbers),
             '--go', GO, '--risk', risk, '--note', row.get('candidate', '') + ' (autoship)'
             + ((' | unseen: %s' % row['unseen']['label']) if (row.get('unseen') or {}).get('label') else '')]
        if numbers.get('unchecked'):
            a += ['--evidence-unchecked', 'dry plan: the read entry is not written yet']
        if SWEEP_RX.match(plan['tag']):
            a += ['--tag-unchecked']                    # a sweep key has no form ship_route can check the tag by (as the 11-13 sweep ships)
        for f, (new, add) in plan['fields'].items():
            a += ['--field', f, '--new', json.dumps(new)]
            if add:
                a += ['--add', f]
        if not self.pinned(plan['key']):
            a += ['--pin-new']          # 11-07 01:0xZ: the N-COVERAGE wins (ADA 9m T, ENA 9m W and T) are keys never shipped: no pin entry
        return a + (['--dry'] if dry else [])

    def pinned(self, key):
        """True when the pin file holds the store key (a key never shipped has no entry: live_change then needs --pin-new, and
        without it every such ship stopped on 'store and pins disagree'). An unreadable pin file reads as pinned: no flag is added
        on a guess, and live_change itself stops if the entry is missing."""
        try:
            d = json.load(open(self.pins, encoding='utf-8'))
        except (OSError, ValueError):
            return True
        return key in (d.get('configs') or {})

    UNSEEN_SCRIPT = '~/engine_loop/unseen1025/unseen_read.py'
    UNSEEN_CWD = '~/engine_loop/repo'
    UNSEEN_PREREG = 'e482abed'
    UNSEEN_WAIT_LIMIT_S = 6 * 3600     # UNSEEN-STALL: the meter's own 6 h limit; past it a waiting read goes to a person

    def unseen(self, row, plan, dry=False):
        """UNSEEN-AUTOSHIP (engine 11-13): the standing gate's out-of-time read, sent and read by the chain itself, so no row
        parks at the gate. One send per row (send-rows never sends a name twice, and the route records it too), then the read
        settles the row: ('ship', line) the read passed and row['unseen'] stands on the scoreboard (its label goes in the
        ship's note); ('wait', line) just sent or the read is out - the next pass asks again; ('failed', line) vetoed, the row
        is marked failed with the numbers; ('leader', line) blind or an arm did not run - a person looks."""
        k = A.key_of(row)
        if dry:
            return 'wait', 'WOULD run the UNSEEN out-of-time read for %s (%s)%s' % (
                k, plan['tag'], ' on the laptop' if box_off() else '')
        if box_off():
            return self._unseen_local(row, k)
        sent = load_json(self.state_path + '.unseen', {})
        if not sent.get(k):
            self._unseen_send(row, plan)
            sent[k] = {'at': self.now(), 'tag': plan['tag']}
            atomic_json(self.state_path + '.unseen', sent)
            return 'wait', 'UNSEEN %s: sent the out-of-time read; the next pass reads it' % k
        got = self._unseen_read(k)
        if got is None or got.get('waiting'):
            # UNSEEN-STALL (engine 71866, 11-13 08:3xZ): a wait past this limit must never stay silent. Measured: ADA1mW's
            # read was sent 03:54:58Z, the box answered 'waiting' for 5 h, and autoship kept answering 'wait' every pass
            # with nothing on the board - the row sat at unseen_sent while rsi_meter flagged it. Past the limit the row goes
            # to a person with the hours and what the box said, instead of waiting for ever.
            age = max(0.0, float(self.now()) - float((sent.get(k) or {}).get('at') or self.now()))
            if age > self.UNSEEN_WAIT_LIMIT_S:
                return 'leader', ('UNSEEN %s: the out-of-time read has been out %.1f h (limit %d h) and the box answers %s'
                                  ' - a person looks' % (k, age / 3600.0, self.UNSEEN_WAIT_LIMIT_S // 3600,
                                                         'waiting' if got else 'no row for this name'))
            return 'wait', 'UNSEEN %s: the out-of-time read is out, waiting' % k
        u = {'pass': got.get('pass') is True, 'prereg': self.UNSEEN_PREREG,
             'at': utc(self.now()).strftime('%Y-%m-%dT%H:%MZ')}
        for f in ('before', 'after', 'days', 'days_after_better', 'days_after_worse'):
            if got.get(f) is not None:
                u[f] = got.get(f)
        if got.get('risk'):                             # UNSEEN-DIP-RISK: a named dip is carried, never a veto
            u['risk'] = list(got.get('risk'))
        if u['pass']:
            u['label'] = got.get('label') or 'passed'
        else:
            u['why'] = str(got.get('why') or 'no passing read')
        self._unseen_write(row, u)
        nums = 'before %s -> after %s, %s unseen days (%s better / %s worse)' % (
            got.get('before'), got.get('after'), got.get('days'), got.get('days_after_better'), got.get('days_after_worse'))
        if u['pass']:
            return 'ship', 'UNSEEN %s: PASS (%s)' % (k, u['label'])
        why = u['why']
        if why.startswith('vetoed'):
            mark_failed(self.scoreboard, row, 'UNSEEN %s; %s' % (why, nums))
            return 'failed', 'UNSEEN VETO %s: %s; %s' % (k, why, nums)
        if why.startswith('waiting-window'):
            # UNSEEN-WINDOW (row t_26111304382158cefc): no out-of-time evidence for this knob can exist yet because the
            # tag's own five-counter-entry rhythm is longer than the window. It waits for the candle day, never fails;
            # re-arm the clock so the 6 h stall below does not call a person for a wait that is expected.
            sent[k]['at'] = self.now()
            atomic_json(self.state_path + '.unseen', sent)
            return 'wait', 'UNSEEN %s: %s - it waits for the candle day' % (k, why)
        if why.startswith('blind'):
            # H1: a blind read is no person's decision. The setting changes no trade on the unseen bars, so there is no
            # out-of-time evidence for it, and the standing gate ships only on a passing read: dropped with the reason
            mark_failed(self.scoreboard, row, 'UNSEEN %s; %s' % (why, nums))
            return 'failed', 'UNSEEN BLIND %s: %s; %s' % (k, why, nums)
        if why.startswith('arm did not run'):
            return 'leader', 'UNSEEN %s: %s; %s' % (k, why, nums)
        return 'leader', 'UNSEEN %s: %s' % (k, why)

    def _local_read_default(self, candidate):
        """the laptop's own read: tools/unseen_read.py send-local, GPU first. (rc, its last line).
        rc 3 = NO READ (0 trades on an arm, an early candle, an arm that did not run) - never a fail."""
        rc, out = self.run([sys.executable, '-X', 'utf8', '-B', os.path.join(ROOT, 'tools', 'unseen_read.py'),
                            'send-local', '--row', str(candidate)], None, 3600)
        lines = [ln for ln in str(out or '').splitlines() if ln.strip()]
        why = [ln.strip() for ln in lines if 'NO READ' in ln]          # UNSEEN-CANDLE-WAIT: the reason, not the footer
        return rc, (why[-1] if why else (lines[-1] if lines else ''))

    def _unseen_local(self, row, k):
        """UNSEEN-AUTO (row t_261116010905911419 part 2): the same preregistered read, run here while the box is off.
        The tool writes row['unseen'] itself, so this maps that result exactly as the box path maps `got`: a pass ships,
        a veto or a blind read fails the row with its numbers, a NO READ (exit 3) only waits and marks nothing."""
        cand = str(row.get('candidate') or '')
        rc, said = (self.local_read or self._local_read_default)(cand)
        if rc == 3:
            # UNSEEN-CANDLE-WAIT (engine 11-16 10:2xZ, measured): NEAR9mT_C made 0 trades on both arms in the unseen window,
            # which ends at the laptop candle's last day (2026-11-14) - no read can exist until the weekly candle task
            # (11-21) adds days. A wait for candle days, said as one, so the meter does not call it a stall.
            if '0 trades' in said:
                return 'wait', 'UNSEEN %s: no read on the laptop, waits for new candle days (%s)' % (k, said)
            return 'wait', 'UNSEEN %s: no read on the laptop (%s)' % (k, said)
        if rc != 0:
            return 'leader', 'UNSEEN %s: the laptop read failed (%s)' % (k, said)
        rows = load_json(self.scoreboard, None)
        u = {}
        for r in rows if isinstance(rows, list) else []:
            if r.get('coin') == row.get('coin') and r.get('candidate') == cand:
                u = r.get('unseen') if isinstance(r.get('unseen'), dict) else {}
        nums = 'before %s -> after %s, %s unseen days (%s better / %s worse)' % (
            u.get('before'), u.get('after'), u.get('days'), u.get('days_after_better'), u.get('days_after_worse'))
        if u:
            # LIVEFAN-LOCAL-SHIP (engine 11-21 02:4xZ, measured): the read wrote its pass to the scoreboard FILE only, and the
            # ship in the same pass re-checks the row in memory (Route.ship -> unseen_block): DOGE1mT_C's pass (494.36 ->
            # 498.24 on 16 unseen days) parked at leader on 'no passing out-of-time read'. The box path sets row['unseen'].
            row['unseen'] = u
        if u.get('pass') is True:
            return 'ship', 'UNSEEN %s: PASS (%s)' % (k, u.get('label') or 'passed')
        why = str(u.get('why') or 'no passing read')
        if why.startswith('vetoed') or why.startswith('blind'):
            mark_failed(self.scoreboard, row, 'UNSEEN %s; %s' % (why, nums))
            return 'failed', 'UNSEEN VETO %s: %s; %s' % (k, why, nums)
        return 'leader', 'UNSEEN %s: %s; %s' % (k, why, nums)

    def _unseen_send(self, row, plan):
        """one row to send-rows, on the box, in the shape unseen_read.py reads: WT tags by their knobs, sweep tags by the
        factor of the store's own settings now."""
        k = A.key_of(row)
        tag = plan['tag']
        if 'SWP' in tag:
            settings = plan.get('settings') or {}
            scale = {}
            for f, (new, _add) in plan['fields'].items():
                now = settings.get(f)
                if not isinstance(now, (int, float)) or not now or not isinstance(new, (int, float)):
                    raise A.Stop('the sweep change of %s cannot be sent as a factor (%s %r -> %r): send it by hand'
                                 % (k, f, now, new))
                scale[f] = round(new / now, 6)
            entry = {'name': k, 'tag': tag, 'scale': scale, 'store_now': settings}
        else:
            entry = {'name': k, 'tag': tag, 'knobs': plan['knobs']}
        path = '/tmp/autoship_unseen_%s.json' % re.sub(r'[^A-Za-z0-9_]', '_', k)
        body = json.dumps([entry])
        rc, out = self.box.ssh('cat > %s' % path, body)
        if rc:
            raise A.Wait('the UNSEEN rows file could not be written on the box: %s' % out.strip()[-120:])
        rc, out = self.box.ssh('cd %s && python3 -X utf8 %s send-rows %s' % (self.UNSEEN_CWD, self.UNSEEN_SCRIPT, path), timeout=300)
        if rc:
            raise A.Wait('the UNSEEN read was not sent: %s' % out.strip()[-200:])
        return out.strip()

    def _unseen_read(self, name):
        # shortcut: one full `read --json` per waiting row per pass; upgrade to a per-pass cache if the waiting set grows past ~5
        rc, out = self.box.ssh('cd %s && python3 -X utf8 %s read --json' % (self.UNSEEN_CWD, self.UNSEEN_SCRIPT), timeout=300)
        if rc:
            raise A.Wait('the UNSEEN read could not be read back: %s' % out.strip()[-200:])
        try:
            doc = json.loads(out[out.find('{'):])
        except ValueError:
            raise A.Wait('the UNSEEN read answered no JSON: %s' % out.strip()[-160:])
        for r in doc.get('rows') or []:
            if isinstance(r, dict) and r.get('name') == name:
                return r
        return None

    def _unseen_write(self, row, u):
        """row['unseen'] on the scoreboard, for the one row this coin+candidate names (mark_failed's rule)"""
        rows = load_json(self.scoreboard, None)
        if not isinstance(rows, list):
            raise A.Stop('the scoreboard could not be read to write the UNSEEN read')
        n = 0
        for r in rows:
            if r.get('coin') == row.get('coin') and r.get('candidate') == row.get('candidate'):
                r['unseen'] = u
                n += 1
        if n != 1:
            raise A.Stop('%d scoreboard rows match %s: the UNSEEN read not written' % (n, row.get('candidate')))
        atomic_json(self.scoreboard, rows)
        row['unseen'] = u

    def ship(self, row, plan, numbers, dry=True):
        # SHIP-RUIN-GATE (row t_26120316371103564b): a sweep candidate a crash-adjacent account start would wipe is
        # refused before any read, ask or store write - the liquidation-only 'survived' never saw a -85 % crash day.
        # The live pass sets self.ruin = ruin_gate.block; a Route built by a test keeps None.
        if getattr(self, 'ruin', None) is not None and SWEEP_RX.match(str((plan or {}).get('tag') or '')):
            line = self.ruin(plan)
            if line:
                raise A.Drop(line)
        why = unseen_block(row)
        if why:
            raise A.Stop(why)
        numbers = with_lf_fields(numbers)          # LIVEFAN-LOCAL-SHIP: numbers a pass stored before the fix carry 'deaths' only
        if not dry and box_off():
            # AUTOSHIP-DM (engine DM 75952, 11-15): with GitHub off this laptop cannot write the store, but the chain no
            # longer stops for a person's turn - the ship becomes an ASK in the V69 form, sent to the bot as a DM, and the
            # row waits at 'asked' (advance maps the code-None sentinel). Only the bot's own 'live <tag>' ships it;
            # never re-ask inside 24 h (autoship.ASK_RESEND_S).
            numbers = self.ensure_read(row, numbers, dry)
            if wt_ship(plan):
                # AUTOSHIP-WT-QUEUE part 1 (row t_261121180439500245, engine's brief 18:04Z + DECIDED 19:01Z): a
                # WaveTrend ship is a BUNDLE store-key change - the bot cannot apply a DM outside its queue, so the ask
                # was a dead end with an answer that arrives 12 h late (DM 82124). The entry goes to the daily-restart
                # queue in wt_entry's bot shape (distance floor written in, the hub copy published), and the row ends at
                # queued_restart (advance maps the same None sentinel by last_queue). The sweep path (step's Queued
                # handler -> restart_entry) is NOT reused: SWEEP_FIELDS filtering would drop these bundle fields.
                # DECIDED key: a _C bundle tag (TAG_RX) carrying fields or a B4L_WT_* lever - the DOGE1mT_C shape.
                entry = A.wt_entry(row, plan, numbers, self.now)
                if entry.get('adds'):
                    # WT-ADDS (the bot's DM 89768; engine's ADD TO SCOPE on row t_2611300939039dd74a): the bot's loader
                    # refuses every knob its live bundle entry lacks, so an entry that names a field NEW to the store is
                    # refused at the 06:30Z load - queueing it is a ship that cannot happen. The row reads leader with the
                    # fields named (the bot takes store-new fields as their own ask), and adds [] queues as today.
                    raise A.Stop('needs a bot change first: %s' % ', '.join(entry['adds']))
                A.queue_add(entry, None, self.now)
                # part 4's cursor seed: the channel HEAD at the queueing moment - a 'live <tag>' claim older than
                # this entry is some other era's word and must never prove the take. A hub fault never fails the
                # ship (the entry is already written): then the close starts reading from the state's own cursor.
                try:
                    head = int(self.dm_read(0)[1])
                except Exception:                                   # noqa: BLE001 (the ship outlives its cursor seed)
                    head = None
                self.last_queue = {'at': entry['at'], 'tag': entry['tag'], 'key': entry['key'],
                                   'queued_at': int(self.now()), 'dm_head': head}
                return None, ('queued the bot daily restart (entry %s): %s for %s (GitHub is off: the bot loads it at '
                              '06:30Z, never before)' % (entry['at'], knob_words(plan['knobs']), plan['tag']))
            self.last_queue = {}
            seq, cur = self.ask_ship(row, plan, numbers)
            self.last_ask = {'dm': seq, 'dm_cur': cur, 'asked_at': int(self.now())}
            return None, 'asked the bot in DM %s (GitHub is off): %s for %s' % (seq, knob_words(plan['knobs']), plan['tag'])
        done = self.ships.get(A.key_of(row))
        if done and not dry:
            if done.get('stores'):                                  # a crash between the ship and the saved stage: go on to the mark, never ship twice
                return True, 'shipped by autoship earlier: store %s' % done['stores'][-1]
            raise A.Stop('a ship of this row was started at %s and its store commit was not recorded: look in ~/.b4l_ship and studies/out/ship_log.jsonl '
                         '(nothing is shipped again)' % done.get('at'))
        numbers = self.ensure_read(row, numbers, dry)
        if not dry:                                                 # written BEFORE the call: a kill during it leaves this record, not a silent re-ship
            self.ships[A.key_of(row)] = {'stores': [], 'tag': plan['tag'], 'pending': True, 'at': self.now()}
            atomic_json(self.state_path + '.ships', self.ships)
        rc, out = self.sr(*self.ship_args(row, plan, numbers, dry))
        bad = rc != 0 or 'STOP:' in out
        if bad or 'ALREADY LIVE' in out:
            if not dry and not STORE_RX.search(out):
                self.ships.pop(A.key_of(row), None)                 # it stopped before any write: a later pass may try again (the row is a LEADER now)
                atomic_json(self.state_path + '.ships', self.ships)
            return False, A.condense(out)
        if not dry:
            stores = STORE_RX.findall(out)
            vn = (re.findall(r'\bV(\d+)\b', out) or [''])[-1]
            self.ships[A.key_of(row)] = {'stores': stores, 'tag': plan['tag'], 'v': vn, 'at': self.now(), 'marks': 0}
            atomic_json(self.state_path + '.ships', self.ships)
        return True, self.plain_line(row, plan, numbers) + ' | ' + A.condense(out)

    def plain_line(self, row, plan, numbers):
        """the ship in plain words for the engine's summary: coin + what changes + the numbers + the risk (the VERSIONS row and the LIVE page
        come from ship_route itself)"""
        fan = numbers.get('fan')
        return '%s %s: %s; fresh accounts %s -> %s (%s better, %s worse)%s; risk: %s' % (
            row['coin'], plan['tag'], knob_words(plan['knobs']), numbers['live_med'], numbers['cand_med'], numbers['better'], numbers['worse'],
            ('; weekly check %s of %s starts better, %s worse, %s deaths' % (fan['better'], fan['starts'], fan['worse'], fan['stack_deaths'])) if fan else '; fan off',
            ('worst low deeper on %s of %s starts' % (fan['low_worse'], fan['starts'])) if fan else 'no live-fan check')

    # ------------------------------------------------------------------ AUTOSHIP-DM: the ask, its send, the bot's answer
    def ask_text(self, row, plan, numbers):
        """the V69 ask in five parts (engine DM 75952): the ask line; the store key + fields before -> new; the evidence
        numbers; the risk line; the GO quote - and the rollback on the same line as each change (the before-values)"""
        fan = numbers.get('fan')
        fields, before = plan.get('fields') or {}, plan.get('before') or {}
        ch = ', '.join('%s: %s -> %s (rollback: set back to %s)' % (f, before.get(f), v[0], before.get(f)) for f, v in fields.items())
        ev = ('the ship\'s numbers (fresh accounts): live median %s -> candidate %s, %s better / %s worse, boot p %s at %s looks'
              % (numbers.get('live_med'), numbers.get('cand_med'), numbers.get('better'), numbers.get('worse'),
                 numbers.get('p'), numbers.get('looks')))
        risk = ('risk: worst low deeper on %s of %s starts; live-fan %s of %s weekly starts better, %s worse, %s deaths'
                % (fan['low_worse'], fan['starts'], fan['better'], fan['starts'], fan['worse'], fan['stack_deaths'])) if fan \
            else 'risk: no live-fan check (the fan is off for this tag in the bot\'s catalog)'
        return ('SHIP ASK %s (%s): GitHub is off, this laptop cannot write the store. Apply it on the bot and answer "live %s" '
                'to this DM.\n- Store %s, %s\n- %s\n- %s\n- GO: %s\n'
                % (plan['tag'], knob_words(plan['knobs']), plan['tag'], plan['key'], ch, ev, risk, GO))

    def ask_ship(self, row, plan, numbers, since=0):
        """write the ask, scan it with ship_route's own forbidden() (an account id, a fund figure or key-shaped text stops
        the row BEFORE anything leaves), send it through cc say, return (dm_seq, cursor)"""
        numbers = with_lf_fields(numbers)          # LIVEFAN-LOCAL-SHIP: the re-ask path comes here without Route.ship
        import ship_route as SR
        text = self.ask_text(row, plan, numbers)
        bad = SR.forbidden(text)
        if bad:
            raise A.Stop('the ask DM says %s: nothing was sent for %s' % (bad, plan.get('tag')))
        with open(self.ask_file, 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
        seq = int(self.say(self.ask_file))
        # AUTOSHIP-DM-FIX (row t_261116064427b81bf0, review M3): the read window stays at the FIRST ask. A re-ask must not
        # move it past the earlier ask, or an answer that arrived between the two (seq 950 between an ask at 900 and its
        # re-ask at 990) is never read: the row waits another 24 h and the bot may apply the same change twice.
        return seq, min(int(since or seq), seq)

    def ask_answered(self, row, tag, cur, dry=False):
        """the bot's own DM saying live for THIS tag is the only thing that ships an asked row (V69: the answer was DM 75692);
        a message from anyone else, or one without the tag, never ships it. The tag is matched as a WHOLE word: the live tag
        set has prefix pairs (ADA3mSWP/ADA3mSWPW, ADA3mT/ADA3mT_C), so a bot reply 'live ADA3mSWPW' must not ship an
        ADA3mSWP row (row t_261116064427b81bf0, review H1b)."""
        if dry or not tag:
            return False, int(cur or 0)
        msgs, new_cur = self.dm_read(int(cur or 0))
        hit = any(m.get('from') == 'bot' and says_live(str(m.get('body') or ''), tag) for m in msgs)
        return bool(hit), int(new_cur or cur or 0)

    def queue_answered(self, entry, cur, dry=False, after=None):
        """AUTOSHIP-WT-QUEUE part 4 (the close's proof (a) over the DM channel): the bot's 06:30Z report line about its
        daily-restart run answers a queued entry - ask_answered's rules to the letter (only the bot, the tag as a whole
        word, LIVE-ANSWER-STRICT). The NEWEST claim wins: a refuse the same window retracts with a live is a live.
        -> ('live' | 'refused' | 'no', the proving body (truncated), the read cursor)"""
        if dry:
            return 'no', '', int(cur or 0)
        msgs, new_cur = self.dm_read(int(cur or 0))
        tag = str(entry.get('tag') or '')
        hit = None
        for m in sorted(msgs, key=lambda m: int(m.get('seq') or 0)):
            if str(m.get('from') or '') != 'bot' or not tag:
                continue
            if after and m.get('ts') and str(m['ts']) < str(after):
                continue                                 # AUTOSHIP-SWEEP-CLOSE: a claim older than the entry proves nothing
            body = str(m.get('body') or '')
            if says_live(body, tag):
                hit = ('live', body.strip()[:200])
            elif says_refused(body, tag):
                hit = ('refused', body.strip()[:200])
        if hit is None:
            return 'no', '', int(new_cur or cur or 0)
        return hit[0], hit[1], int(new_cur or cur or 0)

    def report_proof(self, entry):
        """QUEUE-CLOSE-REPORT (row t_2611300939039dd74a, engine's brief 11-30 ~10 AM local): the bot's OWN daily-restart
        report and state, read on the box through ship_route's report-check verb - ONE read-only call, the same shape as
        mark_from_queue's catalog proof, nothing written and nothing started there. The bot's loader never writes `taken`
        into the queue (its DM 89762), so its report is the only record of what it did at 06:30Z: an entry it lists
        applied is proof (a) with no DM to parse, and an entry in `other` is a refusal the SAME day.

        -> ('applied' | 'refused' | 'no', the bot's reason or the proving line, the answer's lines).
        The box or a file unreadable is A.Wait: a report nobody read proves nothing and refuses nothing."""
        tag = str(entry.get('tag') or '')
        at = str(entry.get('at') or '')
        rc, out = self.sr('report-check', '--tag', tag, '--at', at)
        if rc == 2:
            raise A.Wait('the bot report could not be read for %s (%s): %s' % (tag, at or 'the queue entry', A.condense(out)))
        if rc:
            raise A.Stop('the bot report check for %s answered rc %s: %s' % (tag, rc, A.condense(out)))
        lines = [ln.strip() for ln in str(out).splitlines() if ln.strip()]
        if 'applied True' in lines:
            return 'applied', ('the bot report lists %s applied at %s' % (tag, at or 'its load')), lines
        ref = [ln[8:].strip() for ln in lines if ln.startswith('refused ')]
        ref = [r for r in ref if r]                     # an empty 'refused' line names no reason: it is not a refusal
        if ref:
            return 'refused', ref[0], lines
        return 'no', '', lines

    def mark_from_queue(self, entry, row, dry=True):
        """AUTOSHIP-WT-QUEUE part 4 (engine's DECIDED 11-21 19:01Z): a queue entry the caller proved TAKEN becomes
        live on the SECOND proof - the bot's own catalog holds every knob of the entry - asked of ship_route's OWN
        box check through its catalog-check verb (the snippet is not retyped here). A queue ship has no store commit:
        never a fake store key, never a VERSIONS.md row, no git while the store is off. The scoreboard live is
        'queue:<entry at>' (engine's word, not a store sha); shipped.json keeps the ROW's knobs so AUTOSHIP-NO-RESHIP
        knows the stack, and a re-hunt of the same find never re-queues. The box not answering is a Wait (DECIDED
        atlas 20:2xZ): never mark on an unread catalog. Taken but a field the catalog does not hold: the leader line
        naming the fields, no write. -> ('shipped' | 'leader', the line)"""
        tag = str(entry.get('tag') or '')
        knobs = entry.get('knobs') or {}
        rc, out = self.sr('catalog-check', '--tag', tag, '--fields', json.dumps(knobs))
        if rc == 2:
            raise A.Wait('the box catalog could not be read for %s (the bot took %s, but the second proof waits the box): %s'
                         % (tag, entry.get('at'), A.condense(out)))
        if rc:
            raise A.Stop('the catalog check for %s answered rc %s: %s' % (tag, rc, A.condense(out)))
        seen = {}
        for ln in str(out).splitlines():
            m = re.match(r'^field (\S+) (True|False)$', ln.strip())
            if m:
                seen[m.group(1)] = m.group(2) == 'True'
        bad = [f for f in sorted(knobs) if seen.get(f) is not True]
        if bad:
            return 'leader', ("the bot took %s but its catalog does not hold %s: no mark (engine 19:01Z - the fields "
                              'name the ask to the bot)' % (tag, ', '.join(bad)))
        return self._queue_live(entry, row, dry, 'the bot catalog holds every knob of the daily-restart entry it took',
                                'its catalog holds every knob of it')

    def _queue_live(self, entry, row, dry, bot_why, line_why, trust_live=False, mark=None, sent_why=None):
        """the queue close's one write (mark_from_queue's, shared with mark_from_sweep): scoreboard live 'queue:<entry at>',
        shipped.json the row's knobs. A row already live on that mark is left as it is - for a sweep (trust_live) the mark
        alone says so, so a lead's hand mark of the same entry keeps its own text (engine marked NEAR3mSWPW so on 11-22).
        DM-SHIP-RECORDS (row t_261126123125ef9ad1): the same write for a ship the bot confirms by DM, with its own mark
        ('dm:<seq>') and sent text - the queue's words never describe a DM ship."""
        tag = str(entry.get('tag') or '')
        qmark = mark or ('queue:%s' % (entry.get('at') or ''))
        rows = load_json(self.scoreboard, [])
        hit = [r for r in rows if r.get('coin') == row.get('coin') and r.get('candidate') == row.get('candidate')]
        # SHIP-DUP-ROWS (engine 11-29 3:5x AM local, measured): ADA9mSWP sat unmarked 2.3 h after the bot loaded it live,
        # because a second fresh-account run of the SAME candidate left two scoreboard rows equal in every field but
        # `fresh`, and this mark stopped on 'two rows'. Rows that agree on coin, candidate and knobs are one find: the
        # newest fresh run is the row marked; rows that differ in their knobs still stop for a person
        if len(hit) > 1 and len({json.dumps(r.get('knobs') or {}, sort_keys=True) for r in hit}) == 1:
            hit = [max(hit, key=lambda r: str((r.get('fresh') or {}).get('at') or ''))]
        if len(hit) != 1:
            raise A.Stop('%d scoreboard rows match %s|%s: nothing is marked from the queue'
                         % (len(hit), row.get('coin'), row.get('candidate')))
        if str(hit[0].get('live') or '') == qmark and (trust_live or str(hit[0].get('bot') or '').startswith('LIVE (')):
            return 'shipped', 'already live %s: the queue mark this row carries' % qmark
        d = utc(self.now())
        if dry:
            return 'shipped', 'dry: would set live %s on %s|%s' % (qmark, row['coin'], row['candidate'])
        hit[0]['live'] = qmark
        hit[0]['bot'] = 'LIVE (%s; %s, mark %s)' % (qmark, bot_why, d.strftime('%H:%MZ %m-%d'))
        hit[0]['sent'] = ('%s %s ship: %s' % (
            d.strftime('%H:%MZ %m-%d'), qmark,
            sent_why or ('the bot loaded the daily-restart entry at %s (GitHub off: no store, no V row)' % entry.get('at'))))
        atomic_json(self.scoreboard, rows)
        sh = load_json(self.shipped, {})
        sh[ship_label(row) or row.get('coin')] = {'knobs': row.get('knobs') or {}, 'mark': qmark}     # SHIP-LABEL
        atomic_json(self.shipped, sh)
        return 'shipped', ('%s: the bot took the queue entry %s and %s; scoreboard live %s'
                           % (tag, entry.get('at'), line_why, qmark))

    def mark_from_sweep(self, entry, row, dry=True):
        """AUTOSHIP-SWEEP-CLOSE (engine_helper2 11-22, row t_261122065550c8c2d9; engine's ask 06:55Z): a SWEEP entry the
        caller proved TAKEN becomes live on its second proof - the bot's own sweep file holds every knob of the entry.
        The file is read from the copy the card loop takes each hour (SWEEP_COPY, read only: no box access here), and
        only as booleans (a field equal or not, never a value in a line). A copy older than the entry is a Wait: the
        bot loads the entry at its 06:30Z restart, so only a copy taken after the entry can show it. Taken but a field
        the file does not hold: the leader line naming the fields, no write. Both proofs: the same write as
        mark_from_queue. -> ('shipped' | 'leader', the line)"""
        kind, got = self._sweep_proof(entry)
        if kind == 'leader':
            return kind, got
        return self._queue_live(entry, row, dry, "the bot's sweep file holds every knob of the daily-restart entry it took",
                                'its sweep file holds every knob of it', trust_live=True)

    def _sweep_proof(self, entry):
        """AUTOSHIP-BUNDLE-CLOSE: mark_from_sweep's own proofs, split out so a queue entry with no scoreboard row closes on the
        same ones (the copy newer than the entry and than the bot's load of it, holding every knob). -> ('held', the bot's
        sweep file entry for the tag) | ('leader', the line, no write); a Wait when the copy cannot say yet"""
        tag = str(entry.get('tag') or '')
        knobs = entry.get('knobs') or {}
        try:
            copied = os.path.getmtime(self.sweep_copy)
        except OSError:
            copied = None
        doc = load_json(self.sweep_copy, None) if copied is not None else None
        if not isinstance(doc, dict):
            raise A.Wait("the bot's sweep file copy %s does not read (the bot took %s; the second proof waits the card "
                         "loop's hourly copy)" % (self.sweep_copy, entry.get('at')))
        try:
            at_s = datetime.datetime.strptime(str(entry.get('at') or ''), '%Y-%m-%dT%H:%M:%SZ').replace(
                tzinfo=datetime.timezone.utc).timestamp()
        except ValueError:
            at_s = None
        if at_s is not None and copied < at_s:
            raise A.Wait("the bot's sweep file copy (%s) is older than the entry %s: the second proof waits the next "
                         'hourly copy' % (utc(copied).strftime('%Y-%m-%dT%H:%MZ'), entry.get('at')))
        # COPY-AFTER-LOAD (engine 11-23 14:2xZ, measured): the bot loads an entry at its first 06:30Z restart AFTER the
        # entry, so a copy taken between the entry and that load still holds the OLD knobs. On 11-23 the hourly copy failed
        # on DNS from ~07:2xZ; autoship compared DOGE3mSWP and NEAR6mSWP against a copy from before the 06:30Z load, read
        # 10 of 11 knobs 'not held' and parked both at leader, while the 14:17Z copy held all 11 exactly. A copy older
        # than the load slot is a Wait, never a verdict.
        slot = A.restart_slot(entry.get('at'))
        try:
            slot_s = datetime.datetime.strptime(slot, '%Y-%m-%dT%H:%MZ').replace(tzinfo=datetime.timezone.utc).timestamp()
        except ValueError:
            slot_s = None
        if slot_s is not None and copied < slot_s:
            raise A.Wait("the bot's sweep file copy (%s) was taken before the bot's %s load of the entry: the second proof "
                         'waits a copy taken after it' % (utc(copied).strftime('%Y-%m-%dT%H:%MZ'), slot))
        held = doc.get(tag) if isinstance(doc.get(tag), dict) else None
        if held is None:
            return 'leader', ("the bot took %s but its sweep file holds no %s: no mark (the ask to the bot names it)"
                              % (tag, tag))
        bad = [f for f in sorted(knobs) if f not in held or not same_knob(held[f], knobs[f])]
        if bad:
            return 'leader', ("the bot took %s but its sweep file does not hold %s as the entry has it: no mark (the "
                              'fields name the ask to the bot)' % (tag, ', '.join(bad)))
        return 'held', held

    def close_bare_sweep(self, entry, dry=True):
        """AUTOSHIP-BUNDLE-CLOSE (engine_helper2 12-04, row t_2612041132593dc515; the admin wants every strategy change the bot
        loads to show live on our side within the hour, no hand step): the close for a queue entry with NO scoreboard row (a
        SWEEP-REPLACE bundle: one entry per tag, its `row` a board row id). The same two proofs as mark_from_sweep, but the
        only write is shipped.json[tag] = {knobs: the bot's params for the tag, mark: 'queue:<at>'} - there is no row to mark
        live and no ship_log line. An entry with no knob or no readable `at` proves nothing: a leader line, no write.
        -> None (a scoreboard row owns the entry, or shipped.json already holds this entry's mark - engine's hand marks of
        12-04 keep their `why`) | ('shipped' | 'leader', the line); a Wait when the copy cannot say yet"""
        tag = str(entry.get('tag') or '')
        rowtxt = str(entry.get('row') or '')
        for r in load_json(self.scoreboard, []):
            if (rowtxt and isinstance(r, dict)
                    and (A.key_of(r) == rowtxt or str(r.get('candidate') or '') == rowtxt.split('|', 1)[-1])):
                return None
        qmark = 'queue:%s' % (entry.get('at') or '')
        sh = load_json(self.shipped, {})
        if isinstance(sh, dict) and isinstance(sh.get(tag), dict) and sh[tag].get('mark') == qmark:
            return None
        if not isinstance(entry.get('knobs'), dict) or not entry['knobs']:
            return 'leader', 'the queue entry of %s names no knob: nothing to prove, no mark' % tag
        if not A.restart_slot(entry.get('at')):
            return 'leader', 'the queue entry of %s has no readable at: the bot\'s load slot is unknown, no mark' % tag
        kind, got = self._sweep_proof(entry)
        if kind == 'leader':
            return kind, got
        if dry:
            return 'shipped', 'dry: would mark %s %s in shipped.json (the sweep file holds every knob of the entry)' % (tag, qmark)
        if not isinstance(sh, dict):
            sh = {}
        sh[tag] = {'knobs': dict(got), 'mark': qmark}
        atomic_json(self.shipped, sh)
        return 'shipped', ("%s: the bot's sweep file holds every knob of the queue entry %s (no scoreboard row: shipped.json "
                           'mark %s)' % (tag, entry.get('at'), qmark))

    def log_queue_ship(self, entry, row, sweep=False, dry=True, dm=None, ts=None):
        """AUTOSHIP-SWEEP-CLOSE part 2 (engine 06:59Z): a queue ship closed by autoship (WaveTrend or sweep) appends ONE
        line to studies/out/ship_log.jsonl in the log's own shape, the only source vitals' ships meter reads (V72/V73 left
        it RED until engine added them by hand). ts is the bot's daily restart slot after the entry (it loads the entry
        then, never before). A line for the same entry (its `at` in the route and its tag in the ship id) is never
        written twice. Committed on that path alone and pushed (Git.append_commit: never a stash). -> the pass's words
        DM-SHIP-RECORDS (row t_261126123125ef9ad1): dm=<seq> writes the same line for a ship the bot answered live in a
        DM - ts is the answer's own minute (the bot applied it then, no restart slot to wait for), the route names the
        DM, and the duplicate check is keyed on that DM number, so a retried pass never writes a second line."""
        tag = str(entry.get('tag') or '')
        at = str(entry.get('at') or '')
        dm = int(dm or 0)
        try:
            with open(self.ship_log, encoding='utf-8') as fh:
                old = [json.loads(ln) for ln in fh if ln.strip()]
        except (OSError, ValueError):
            old = []
        dup = (any(('DM %d' % dm) in str(x.get('route') or '') and str(x.get('ship') or '').endswith(tag) for x in old)
               if dm else
               any(at and at in str(x.get('route') or '') and str(x.get('ship') or '').endswith(tag) for x in old))
        if dup:
            return 'ship_log already holds %s of %s' % (('DM %d' % dm) if dm else ('entry %s' % at), tag)
        # SHIP-TS-NOT-FUTURE (engine 11-30): a queue ship is dated its restart slot only when that slot has passed. The
        # bot can prove an entry live BEFORE its slot (NEAR3mW_C: queued 10:29:15Z, its DM 89847 'APPLIED ... is live',
        # closed 10:57Z), and the slot then dated V84 a day ahead ('12-01 06:30Z' on bull4life.com). A ship is never
        # dated after the close that proved it: the close's own minute.
        now_min = utc(self.now()).strftime('%Y-%m-%dT%H:%MZ')
        slot = '' if dm else A.restart_slot(at)
        ts = ts or (slot if slot and slot <= now_min else now_min)
        f = entry.get('fresh') or {}
        med = f.get('median') or [None, None]
        what = ('%d sweep knobs' % len(entry.get('knobs') or {})) if sweep else \
            ('%d-setting WaveTrend bundle' % len(entry.get('knobs') or {}))
        proof = ("ingested_sweeps.json holds every knob (the bot's own file)" if sweep
                 else 'the bot catalog holds every knob')
        line = {'ship': '%s-%s' % (ts.replace('-', '').replace(':', ''), tag), 'ts': ts, 'pinned': [], 'replaced_pins': [],
                'route': (('bot DM %d (autoship entry %s)' % (dm, at)) if dm
                          else ('bot daily restart queue (autoship entry %s)' % at)),
                'go': '%s %s: fresh %s->%s %s/%s p %s (autoship, %s)' % (
                    tag, what, med[0], med[1], f.get('better'), f.get('worse'), f.get('boot_p'), row.get('candidate')),
                'store': (('none (DM): the bot answered live in DM %d; the ask carried the knobs' % dm) if dm
                          else ('none (queue): taken %s; %s' % (str(entry.get('taken') or 'by the queue file')[:120], proof))),
                'rollback': "the bot's previous %s settings, by DM to the bot" % tag}
        if dry:
            return 'dry: would append the ship_log line %s' % line['ship']
        sha = self.git.append_commit(
            SHIP_LOG_REL, json.dumps(line),
            ("ship_log: %s, live %s by the bot's DM answer (autoship)" % (tag, ts)) if dm
            else ('ship_log: %s, live %s through the bot daily restart queue (autoship)' % (tag, ts)))
        return 'ship_log line %s (%s); %s' % (line['ship'], sha, self.log_queue_version(entry, row, ts, sweep, dm=dm))

    def log_replace_ships(self, report, dry=True, queue=None):
        """SHIP-LOG-REPLACE: the lines replace_ship_lines owes for bot's newest restart report, appended in ONE commit on the
        ship_log path alone (Git.append_commit: never a stash) -> the pass's words. queue: engine's queue entries (the
        source of each line); None reads the queue file.
        REPLACE-VERSIONS (engine 12-06): each REPLACE line of this report - appended now or by an earlier pass - also gets
        its V row in VERSIONS.md (log_queue_version, keyed on its queue entry's 'autoship entry <at>' and tag, so never
        twice), as a queue ship does. The 12-06 06:30Z replace (ENA3mW_C, NEAR3mT_C, NEAR6mW_C) reached the ship log and no
        V row: VERSIONS.md stood at V85 (12-02), and the live page's chain section read dead for 99 h with three new
        configs live. A line with no queue entry read gets no row (it would carry no test numbers)."""
        queue = replace_queue_entries() if queue is None else queue
        old = _ship_lines(self.ship_log)
        new = replace_ship_lines(report, old, queue)
        at = str((report or {}).get('at') or '')
        said = []
        if new and dry:
            said.append('dry: would append %d REPLACE ship_log line(s): %s' % (len(new), ', '.join(x['ship'] for x in new)))
        elif new:
            sha = self.git.append_commit(
                SHIP_LOG_REL, '\n'.join(json.dumps(x) for x in new),
                'ship_log: %d tag(s) live %s through the bot daily restart REPLACE (its report)' % (len(new), new[0]['ts']))
            said.append('ship_log REPLACE: %d line(s) (%s): %s' % (len(new), sha, ', '.join(x['ship'] for x in new)))
        if not dry:
            said += self.log_replace_versions(new + [x for x in old if at and ('report %s' % at) in str(x.get('route') or '')],
                                              queue, at)
        return '; '.join(said) if said else 'ship_log REPLACE: nothing owed (report %s)' % (at or 'none')

    def log_replace_versions(self, lines, queue, at):
        """REPLACE-VERSIONS: the V rows these REPLACE ship lines owe -> the words of the rows written or refused (a row
        VERSIONS already holds says nothing)."""
        q = {(str(e.get('tag') or ''), str(e.get('at') or '')): e for e in queue or [] if isinstance(e, dict)}
        try:                                    # read first: a row VERSIONS holds costs no fetch on every 30-minute pass
            held = open(os.path.join(self.git.root, *VERSIONS_REL.split('/')), encoding='utf-8').read().splitlines()
        except (AttributeError, OSError, TypeError, UnicodeDecodeError):
            held = []
        out = []
        for x in lines:
            tag = str(x.get('ship') or '').split('-', 1)[-1]
            m = re.search(r'replace entry ([^,)]+)', str(x.get('route') or ''))
            ent = dict(q.get((tag, m.group(1).strip() if m else '')) or {})
            if not tag or not ent or any(('autoship entry %s' % ent.get('at')) in ln and ('(%s)' % tag) in ln for ln in held):
                continue
            ent['taken'] = x.get('taken') or ''
            v = self.log_queue_version(ent, {}, str(x.get('ts') or ''), 'SWP' in tag,
                                       how="through the bot's daily restart REPLACE (report %s)" % at)
            if not v.startswith('VERSIONS already holds'):
                out.append(v)
        return out

    def log_queue_version(self, entry, row, ts, sweep, dm=None, how=None):
        """AUTOSHIP-VERSIONS: the ship's V row under the last V row of VERSIONS.md, numbered after it, committed on that path
        alone (Git.write_commit). An entry already in a V row (its `autoship entry <at>` and its tag) is never written
        twice - DM-SHIP-RECORDS: a DM ship is keyed on its DM number instead, and its LIVE cell names the answer. A
        failure is the pass's words, never a failed close (the ship is live either way)."""
        tag, at = str(entry.get('tag') or ''), str(entry.get('at') or '')
        dm = int(dm or 0)
        made = {}

        def body_of(raw):
            nl = '\r\n' if '\r\n' in raw else '\n'
            lines = raw.split(nl)
            vs = [(i, int(m.group(1))) for i, ln in enumerate(lines) for m in [V_ROW.match(ln)] if m]
            if not vs:
                raise A.Stop('VERSIONS.md holds no V row to follow')
            if dm and any(('DM %d' % dm) in ln and ('(%s)' % tag) in ln for ln in lines):
                made['skip'] = True
                return raw
            if any(('autoship entry %s' % at) in ln and ('(%s)' % tag) in ln for ln in lines if at):
                made['skip'] = True
                return raw
            n = max(v for _, v in vs) + 1
            made['n'] = n
            last = max(i for i, _ in vs)
            return nl.join(lines[:last + 1] + [versions_row(n, entry, row, ts, sweep,
                                                           how=("by the bot's own answer in DM %d" % dm) if dm else how)]
                           + lines[last + 1:])
        try:
            sha = self.git.write_commit(
                VERSIONS_REL, body_of,
                ("VERSIONS: %s live %s by the bot's DM answer (autoship)" % (tag, ts)) if dm
                else ('VERSIONS: %s live %s %s (autoship)' % (tag, ts, how or 'through the bot daily restart queue')))
        except Exception as e:                                   # noqa: BLE001 (the ship is live; the row is a record)
            return 'VERSIONS row NOT written: %s' % str(e)[:120]
        if made.get('skip'):
            return 'VERSIONS already holds %s of %s' % (('DM %d' % dm) if dm else ('entry %s' % at), tag)
        return 'VERSIONS row V%s (%s)' % (made.get('n'), sha)

    def record_dm_ship(self, row, tag, dm, dry=True):
        """DM-SHIP-RECORDS (row t_261126123125ef9ad1; engine 11-26 06:47Z + 07:08Z, measured on NEAR1mSWPW): a ship the bot
        confirms by DM ('live <tag>') leaves the same four records a queue close leaves, ONCE - the scoreboard's live mark
        and sent text, the shipped.json entry, the ship_log line and the VERSIONS row. Measured 11-26: the row read
        'shipped' while the scoreboard kept live None and 'sent: never (offline only)', shipped.json had no entry, VERSIONS
        no row and the ship_log no line; engine wrote all four by hand (fbd2a632, dd6f7731). The mark is 'dm:<seq>' - the
        answer the bot gave; a row already carrying it writes nothing new, and the ship_log/VERSIONS checks are keyed on
        the DM number, so a retried pass writes no second line. -> the pass's words"""
        dm = int(dm or 0)
        if not tag or not dm:
            return 'nothing recorded: %s' % ('no tag on the state' if not tag else 'the state holds no DM number')
        mark = 'dm:%d' % dm
        rows = load_json(self.scoreboard, [])
        hit = [r for r in rows if r.get('coin') == row.get('coin') and r.get('candidate') == row.get('candidate')]
        entry = {'tag': tag, 'at': utc(self.now()).strftime('%Y-%m-%dT%H:%M:%SZ'), 'row': row.get('candidate') or '',
                 'knobs': row.get('knobs') or {}, 'fresh': row.get('fresh') or {}, 'found': row.get('found') or '',
                 'taken': 'DM %d: the bot answered live for %s' % (dm, tag)}
        if dry:
            return 'dry: would record %s on %s|%s in the scoreboard, shipped.json, the ship_log and VERSIONS' % (
                mark, row.get('coin'), row.get('candidate'))
        if len(hit) != 1:                                         # never a failed close: the words say what is missing
            words = ('the scoreboard holds %d rows for %s|%s: its live mark is NOT written (the ship is live; the row '
                     'needs a hand)' % (len(hit), row.get('coin'), row.get('candidate')))
        elif str(hit[0].get('live') or '') == mark:               # a retried pass: the mark is already there
            words = 'already live %s: the DM mark this row carries' % mark
        else:
            _, words = self._queue_live(
                entry, row, dry, 'the bot answered live in DM %d' % dm, 'the bot answered live for it', mark=mark,
                sent_why='the bot answered live in DM %d (GitHub off: no store, no V row)' % dm)
        return words + '; ' + self.log_queue_ship(entry, row, dry=dry, dm=dm)

    def freeze_forward(self, s):
        """H3b: freeze THIS ship's forward spec at its mark, through ship_forward's own plan (the rule unchanged: min_weeks 4,
        keep_frac 0.25); a spec already frozen is never rewritten. Returns the one line the pass prints; a failure is that
        line, never a failed mark."""
        vn = ('V%s' % s['v']) if s.get('v') else ''
        if not vn:
            return 'forward spec: the ship names no V, nothing to freeze'
        try:
            import ship_forward as SF
            had = vn in SF.load_specs()
            new = SF.plan(only=[vn], git=self.git)          # the freeze commits its own spec file (Fable, 11-13)
            if vn in new:
                if vn in SF.load_specs():
                    return 'forward spec %s frozen at its mark' % vn
                return 'forward spec %s NOT frozen: its commit failed, the next pass retries' % vn
            return ('forward spec %s already frozen' % vn) if had else ('forward spec %s NOT frozen: no route record yet' % vn)
        except Exception as e:                                   # noqa: BLE001 (a freeze never fails a mark)
            return 'forward spec %s NOT frozen: %s' % (vn, str(e)[:120])

    def mark(self, row, dry=True):
        s = self.ships.get(A.key_of(row))
        if not s or not s.get('stores'):
            raise A.Stop('no store commit is recorded for the ship of this row')
        a = ['mark', '--tag', s['tag'], '--row-candidate', row['candidate']] + sum((['--store', x] for x in s['stores']), []) + (['--dry'] if dry else [])
        rc, out = self.sr(*a)
        if rc:
            if dry:
                raise A.Stop('mark --dry stopped: %s' % A.condense(out))
            s['marks'] = int(s.get('marks') or 0) + 1                 # the mark refuses before any write: ssh blips and world_sync's 10 minutes are a wait
            atomic_json(self.state_path + '.ships', self.ships)
            if s['marks'] <= MARK_TRIES:
                raise A.Wait('the mark did not go yet (try %d of %d): %s' % (s['marks'], MARK_TRIES, A.condense(out)[:160]))
            raise A.Stop('mark stopped %d times: %s' % (s['marks'], A.condense(out)))
        if dry:
            return
        d = utc(self.now())
        sent = 'V%s %s (autoship; store %s; box copy == bot catalog, mark %s)%s' % (
            s.get('v') or '?', d.strftime('%H:%MZ %m-%d'), s['stores'][-1], d.strftime('%H:%MZ'),
            ('; live_note: %s acts only when %s is in the bot\'s B4L_WT_OWN_N_TAGS (asked in the ship DM, not checked here)' % (knob_words(row['knobs']), s['tag']))
            if any(k in OWN_N for k in row['knobs']) else '')
        rows = load_json(self.scoreboard, [])
        for r in rows:
            if r.get('coin') == row['coin'] and r.get('candidate') == row['candidate']:
                r['sent'] = sent
        atomic_json(self.scoreboard, rows)
        sh = load_json(self.shipped, {})
        sh[ship_label(row) or row['coin']] = {'knobs': row['knobs'], 'mark': s['stores'][-1][:8]}     # SHIP-LABEL
        atomic_json(self.shipped, sh)
        return self.freeze_forward(s)                            # H3b: the ship freezes its own forward spec, after the mark


# ------------------------------------------------------------------------------------------------------- the pass
def prepare(rows, state, box):
    """each row with its tag and fan flag; the box catalog is asked once, and only for rows that may start or are in a chain"""
    live = [r for r in rows if A.eligible(r) is None or (state.get(A.key_of(r)) or {}).get('stage') not in (None, 'new', 'shipped', 'failed', 'leader')]
    live_keys = {A.key_of(x) for x in live}
    fans = {}
    if live:
        try:
            fans = box.fan_map([row_tag(r) for r in live])
        except A.Stop as e:
            return rows, str(e)
    out = []
    for r in rows:
        tag = row_tag(r)
        r = dict(r, tag=tag)
        r['stale'] = stale_reason(r)
        f = r.get('fresh') or {}
        if f.get('median'):
            r['evidence'] = {'live_med': f['median'][0], 'cand_med': f['median'][1], 'better': f.get('better'), 'worse': f.get('worse'),
                             'p': f.get('boot_p'), 'looks': _looks(f, r)}
        if tag in fans:
            known, fan = fans[tag]
            r['fan'] = fan if known else None
        elif A.key_of(r) in live_keys:                      # a row that may act whose tag the catalog read did not return: fail closed
            r['fan'] = None
        out.append(r)
    return out, None


def run_pass(dry, rows=None, state=None, box=None, store=None, route=None, save=None, queue=None):
    rows = A.load_rows() if rows is None else rows
    state = A.load_state() if state is None else state
    git = Git()
    box = box or Box(git=git)
    store = store or Store()
    route = route or Route(git=git, box=box)
    prepared, err = prepare(rows, state, box)
    lines = []
    if err:
        return state, ['LEADER box catalog: %s' % err]
    keep = []
    for r in prepared:
        if 'fan' in r and r['fan'] is None:                     # the tag is not in the box catalog
            lines.append('LEADER %s: the tag %s is not in the box catalog' % (A.key_of(r), r['tag']))
            continue
        keep.append(r)
    st, more = A.step(keep, state, box, store, route, dry=dry, save=None if dry else save, queue=queue)
    return st, lines + more


def explain(rows, state, store, route, box):
    """step --dry: for every row that may start, what the chain would do (read only: ssh and the store are read, the ship runs --dry)"""
    prepared, err = prepare(rows, state, box)
    out = []
    for r in prepared:
        why = A.eligible(r)
        if why or r.get('fan', 0) is None:
            continue
        k = A.key_of(r)
        try:
            plan = store.fields_for(r)
            fan = r.get('fan')
            out.append('PLAN %s: tag %s, key %s, %s; knobs %s -> %s' % (k, plan['tag'], plan['key'],
                       'fan-on: pre-register, live-fan check, read, then ship' if fan else 'fan-off: ship on the fresh pass',
                       knob_words(plan['knobs']), ', '.join('%s %s -> %s' % (f, plan['before'][f], plan['fields'][f][0]) for f in plan['fields'])))
            nums = numbers_of(r, 'none', 'none', {'starts': '?', 'better': '?', 'worse': '?', 'stack_deaths': '?', 'low_worse': '?'} if fan else None)
            nums['unchecked'] = True
            ok, text = route.ship(r, plan, nums, True)
            out.append('  ship --dry: %s' % ('ok' if ok else 'stops') + ': ' + (text.strip().splitlines() or [''])[-1][:200])
        except A.Queued as e:
            out.append('PLAN %s: queues for the bot\'s daily restart: %s' % (k, e))
        except A.Stop as e:
            out.append('PLAN %s: stops: %s' % (k, e))
    return err, out


LOCK = os.path.join(ENGINE, 'autoship.lock')
LOCK_STALE_S = 3600


def _pid_alive(pid):
    try:
        if os.name == 'nt':
            import ctypes
            h = ctypes.windll.kernel32.OpenProcess(0x1000, False, int(pid))   # PROCESS_QUERY_LIMITED_INFORMATION
            if not h:
                return False
            code = ctypes.c_ulong()
            ctypes.windll.kernel32.GetExitCodeProcess(h, ctypes.byref(code))
            ctypes.windll.kernel32.CloseHandle(h)
            return code.value == 259                                         # STILL_ACTIVE
        os.kill(int(pid), 0)
        return True
    except Exception:
        return False


def _lock_pid(path):
    try:
        text = open(path, encoding='utf-8', errors='replace').read().strip()
        if not text:
            return None
        return int(text.split()[0])
    except Exception:
        return None


def take_lock(path=None):
    """True when this process holds the pass lock (created atomically); a lock whose holder pid is dead or unreadable is stale at once and is replaced, and a lock older than LOCK_STALE_S is a dead pass's and is replaced"""
    path = path or LOCK
    for _ in range(2):
        try:
            fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, ('%d %s' % (os.getpid(), utc().strftime('%H:%MZ'))).encode())
            os.close(fd)
            # AUDIT-FIX +1 (take_lock T54): between the creation and this write a rival could read the still-empty
            # lock as pid None, remove it and create its own - this write then landed in an orphan fd. Only the
            # creator whose pid still stands at the path holds the lock; a replaced or vanished file is not ours.
            return _lock_pid(path) == os.getpid()
        except PermissionError:
            # Windows: O_CREAT|O_EXCL on a path that is a directory, or a lock file another process holds open, raises
            # PermissionError, not FileExistsError; the pass does not hold the lock, so it says so instead of crashing
            return False
        except FileExistsError:
            try:
                pid = _lock_pid(path)
                if pid is None or not _pid_alive(pid):
                    os.remove(path)
                    continue
                if time.time() - os.path.getmtime(path) < LOCK_STALE_S:
                    return False
                os.remove(path)
            except OSError:
                return False
    return False


def real_step(lock=None):
    lock = lock or LOCK
    if not take_lock(lock):
        print('BUSY: another autoship pass runs (%s)' % lock)
        return 0                                                    # and its lock stays: only the process that made it removes it
    try:
        rows, state = A.load_rows(), A.load_state()                 # read AFTER the lock: a pass that waited never works from old state
        git = Git()
        box = Box(git=git)
        store, route = Store(), Route(git=git, box=box)
        if hasattr(route, 'ship'):                         # a kill test may monkeypatch Route to a fake
            route.ruin = RG.block                          # SHIP-RUIN-GATE: the sweep ship path checks the crash starts

        def save(st):
            A.save_state(st)
            try:
                os.utime(lock, None)                                # alive: the lock is not stale while the pass saves
            except OSError:
                pass                                                # AUDIT-FIX +1 (real_step T53): a concurrent pass removed it as stale; the save stands, the pass must not crash on the refresh
        # MIGRATE-TIE-DROP (AUDIT-M4, row t_261120155935a66fc9): once, under the pass lock, BEFORE the walk. A live-fan
        # read that tied on every start is a void, not a loss, but TIES-VOID (11-19) stored it as 'drop' and autoship
        # marked the row 'failed', so it was never judged again (measured live: XRP6mW_C, 0/0 of 91 starts, still
        # 'failed'). The step is self-annulling - see Box.migrate_tie_drops for the signature and its vacuity guard.
        moved = box.migrate_tie_drops(rows, state)
        if moved:
            save(state)                                             # the stage move persists with the box record it pairs with
        st, lines = run_pass(False, rows, state, box, store, route, save=save)
        if hasattr(route, 'log_replace_ships'):  # SHIP-LOG-REPLACE (a kill test may monkeypatch Route to a fake: no hub read)
            try:                                 # the replace route's ships; never fails the pass, silent when nothing is owed
                said = route.log_replace_ships(real_replace_report(), dry=False)
                lines = list(lines) + ([] if said.startswith('ship_log REPLACE: nothing owed') else [said])
            except Exception as e:               # noqa: BLE001 (a hub fault leaves the next pass to try again)
                lines = list(lines) + ['ship_log REPLACE: not written (%s: %s)' % (type(e).__name__, str(e)[:120])]
    finally:
        if os.path.exists(lock):
            os.remove(lock)
    for ln in moved + lines:
        print(ln)
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['step']:
        if os.path.exists(HOLD):
            print('HOLD: %s exists, autoship does nothing (%s)' % (HOLD, open(HOLD, encoding='utf-8', errors='replace').read().strip()[:120]))
            return 0
        dry = '--dry' in argv
        if not dry:
            return real_step()
        rows, state = A.load_rows(), A.load_state()
        git = Git()
        box = Box(git=git)
        store, route = Store(), Route(git=git, box=box)
        if dry:
            err, plan = explain(rows, state, store, route, box)
            st, lines = run_pass(True, rows, state, box, store, route)
            for ln in ([('LEADER box catalog: %s' % err)] if err else []) + lines + plan:
                print(ln)
            if not (lines or plan):
                print('no row to walk')
            return 0
        return 0
    if argv[:1] == ['replace-ships']:                 # SHIP-LOG-REPLACE by hand: [--dry]
        print(Route(git=Git()).log_replace_ships(real_replace_report(), dry='--dry' in argv))
        return 0
    print('usage: autoship.py step [--dry] | autoship_adapters.py replace-ships [--dry] | autoship_adapters.py --selftest')
    return 2


def selftest():
    """the plants live in tools/test_autoship_adapters.py (a real temporary git repo, a fake box, store and ship_route)"""
    import pytest
    return int(pytest.main(['-q', '-p', 'no:cacheprovider', os.path.join(ROOT, 'tools', 'test_autoship_adapters.py')]))


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
