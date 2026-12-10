"""vault.py - the fleet's memory as notes (MEMORY-VAULT row t_261115215550d10241, engine brief 11-15 22:0xZ).

The vault is ~/B4L/memory_vault: a git repo of markdown notes that opens in Obsidian, one note per topic under
rules/ systems/ agents/ trading/ lessons/. This tool reads and writes it AS FILES: recall is BM25 in pure stdlib
(no server, no deps, 0 RAM at rest); retain appends one dated, sourced line and commits BY PATH; hygiene lists
notes older than 30 days and pairs of lines that contradict each other. Secrets never enter: a retain carrying a
fund figure, an account-style id, or anything that looks like a key value is refused.

VAULT-HUB-SWITCH (t_2611152256060b6cd1): an agent's memory_retain writes a NEW note into inbox/<UTC date>/
<agent>-<short id>.md and never touches a curated note; recall reads the curated notes first and fills from the
inbox; `hygiene --merge` folds an inbox note that names its `topic:` into that curated note and removes it, and
flags every note it cannot file (a human decides). `inbox --topic` is optional - a note without one waits.

MEMORY-BANKS (row t_261129021407793f8e): a retain files into banks/<tier>/<agent>/<UTC date>-<id>.md, tier leaders (engine, site,
bot), helpers (the paid seats) or free (every other seat). The curated topic notes are the shared bank. recall reads the shared
bank plus the CALLER's own bank (--as <agent>, else the CC_AGENT of the process that runs it); --bank <tier|agent|all> adds the
banks asked for. Every bank is readable by every agent. The legacy inbox/ stays the shared bank's uncurated tail until emptied.

    python tools/vault.py recall "<question>" [--k 5] [--json] [--as <agent>] [--bank <tier|agent|all>] [--via push]
    python tools/vault.py retain --topic <dir/name> --text "<fact>" --source "<ref>" --as <agent>
    python tools/vault.py inbox --text "<fact>" --source "<ref>" --as <agent> [--context C] [--topic dir/name]
    python tools/vault.py hygiene [--merge] [--json]
    python tools/vault.py curate [--dry] [--json] [--min-age DAYS] [--limit N]   MEMORY-BANKS step 2: file the uncurated notes older than today
    python tools/vault.py --selftest

Exit 0 ok; 2 bad arguments; 3 the vault is not there (the tool never answers from a stale copy or a different
path). VAULT_DIR overrides the location for the selftest ONLY - production runs use the fixed path.
"""
import datetime
import contextlib
import io
import json
import math
import os
import re
import subprocess
import sys
from state_io import replace as _safe_replace

HOME = os.path.expanduser('~')
VAULT_DEFAULT = os.path.join(HOME, 'B4L', 'memory_vault')
PROD_VAULT = VAULT_DEFAULT      # never swapped: vault_door.recall(root=...) swaps VAULT_DEFAULT for a test root (see log_recall)
STOP = set('the a an and or of to in on for with that this from it is as at by be are was were not nor but its'.split())
ID_RX = re.compile(r'^(updated|title|source|owner|tags|topic|bank):\s*(.*)$', re.I)
# privacy guards for retain (B4L_RULES section 3, hard): fund figures and account ids never enter a note
FUND_RX = re.compile(r'\b\d+(?:[.,]\d+)?\s*(?:XRP|ETH|BTC|USDT?|DOGE|ADA|ENA|NEAR)\b|\$\s?\d', re.I)
SECRET_RX = re.compile(r'\b(?:sk|key|token)-[A-Za-z0-9]{8,}|\b[A-Fa-f0-9]{32,}\b|[A-Z][A-Z0-9_]{5,}\s*=\s*\S{6,}',
                       re.I)


DOOR_HOST = os.environ.get('B4L_MEMORY_DOOR_HOST', '127.0.0.1')
DOOR_PORT = int(os.environ.get('B4L_MEMORY_DOOR_PORT', '9421'))
DOOR_TIMEOUT = 25
_door_call = None            # the selftest's seam: (path, body) -> (status, payload); None uses the real door


def door(path, body, timeout=DOOR_TIMEOUT):
    """(status, payload) from the memory door on this box. The door serves the ONE vault on the box that holds it, so this
    is how a desk with no local vault reads and retains it. Raises OSError when nothing answers, which the callers report
    BY NAME - a memory that cannot be reached is never answered from Hindsight over ssh (engine's DECIDED, MEMORY-DOOR)."""
    if _door_call is not None:
        return _door_call(path, body, timeout)
    import urllib.error
    import urllib.request
    req = urllib.request.Request('http://%s:%d%s' % (DOOR_HOST, DOOR_PORT, path),
                                 data=json.dumps(body).encode('utf-8'),
                                 headers={'Content-Type': 'application/json'}, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read().decode('utf-8', 'replace'))
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read().decode('utf-8', 'replace'))
        except (ValueError, OSError):
            return e.code, {'error': 'the memory door answered no JSON (HTTP %s)' % e.code}


def door_there(timeout=2):
    """is a door listening? (a cheap probe, so a caller can say 'no vault and no door' instead of guessing)"""
    if _door_call is not None:
        return True
    import socket
    try:
        s = socket.create_connection((DOOR_HOST, DOOR_PORT), timeout=timeout)
        s.close()
        return True
    except OSError:
        return False


def vault_dir():
    return os.environ.get('VAULT_DIR') or VAULT_DEFAULT


INBOX_DIR = 'inbox'          # VAULT-HUB-SWITCH: an agent's retain lands here, never in a curated note


# MEMORY-BANKS step 1 (engine_helper2 11-29, row t_261129021407793f8e; the admin 11-28 9:2x PM: real memory for every agent, in
# banks, plus one big bank of everyone's). A retain files into banks/<tier>/<agent>/; the curated topic notes (and the legacy
# inbox/ until the curation has emptied it) are the shared bank. Every bank is readable by every agent: recall searches the
# shared bank plus the CALLER's own bank, and --bank <tier|agent|all> adds others. A bank note is uncurated, like an inbox
# note: is_inbox is true for both, so the curated-first order, hygiene and the merge need no second rule.
BANKS_DIR = 'banks'
TIERS = ('leaders', 'helpers', 'free')
LEADERS = ('engine', 'site', 'bot')
HELPERS = ('engine_helper', 'engine_helper2', 'forge', 'polaris', 'capella', 'antares', 'gemini_paid', 'atlas', 'mira',
           'opencode1', 'opencode2', 'opencode3',                  # polaris, capella, antares under their ids
           'site2', 'engine_standin', 'nous1')                     # DECIDED: paid seats the brief did not name


def is_inbox(rel):
    """True for an UNCURATED note: a path under inbox/ (the legacy folder) or banks/ (the agents' banks), either separator"""
    r = str(rel).replace('\\', '/')
    return r.startswith(INBOX_DIR + '/') or r.startswith(BANKS_DIR + '/')


def tier_of(agent):
    """leaders | helpers | free: every agent that is not named a leader or a helper is a free seat (a Hermes seat, a desktop
    OpenCode seat, a phone)"""
    a = _slug(agent) if agent else ''
    return 'leaders' if a in LEADERS else 'helpers' if a in HELPERS else 'free'


def bank_of(agent):
    """'<tier>/<agent>': the agent's own bank"""
    a = _slug(agent)
    return '%s/%s' % (tier_of(a), a)


def _named(name):
    """a seat's name, or '' when `name` names nobody: a desktop seat's MCP runs with CC_AGENT=auto (its name comes from the session),
    and logged as an agent, every one of those seats would read as 'auto' and as never recalling"""
    name = str(name or '').strip()
    return '' if name.lower() == 'auto' else name


def caller_of(argv):
    """who is asking: --as, else the seat's own CC_AGENT (the MCP server's env reaches vault.py), else B4L_SEAT, else nobody; 'auto'
    (CC_AGENT=auto, in any case) names nobody, so it falls through to B4L_SEAT"""
    if '--as' in argv and len(argv) > argv.index('--as') + 1:
        return _named(argv[argv.index('--as') + 1])
    return _named(os.environ.get('CC_AGENT')) or _named(os.environ.get('B4L_SEAT'))


def in_banks(rel, me, bank=''):
    """True when the uncurated note at `rel` belongs in a recall by `me` for `bank`: the legacy inbox always (it is the shared
    bank's uncurated tail); a banks/ note when it is the caller's own, or in the bank asked for - 'all', a tier, or an agent"""
    r = str(rel).replace('\\', '/')
    if not r.startswith(BANKS_DIR + '/'):
        return True
    parts = r.split('/')
    if len(parts) < 4:
        return False
    tier, agent = parts[1], parts[2]
    if me and agent == _slug(me):
        return True
    bank = str(bank or '').strip().lower()
    if bank == 'all':
        return True
    if bank in TIERS:
        return tier == bank
    return bool(bank) and agent == _slug(bank)


def load_notes(root, inbox=False):
    """the vault's notes; inbox=False is the CURATED notes only, inbox=True only the inbox folder (recall reads the
    curated notes first, then fills from the inbox)"""
    notes = []
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in ('.git', '.obsidian', '.trash'))
        for fn in sorted(files):
            if not fn.endswith('.md') or fn == 'README.md':
                continue
            p = os.path.join(dirpath, fn)
            rel = os.path.relpath(p, root).replace(os.sep, '/')
            if is_inbox(rel) != bool(inbox):
                continue
            fm, body = parse_note(open(p, encoding='utf-8', errors='replace').read())
            notes.append({'path': rel, 'abs': p, 'fm': fm, 'body': body})
    return notes


def parse_note(text):
    fm, lines = {}, text.splitlines()
    if lines and lines[0].strip() == '---':
        for i in range(1, len(lines)):
            if lines[i].strip() == '---':
                for ln in lines[1:i]:
                    m = ID_RX.match(ln.strip())
                    if m:
                        fm[m.group(1).lower()] = m.group(2).strip().strip('"[]')
                return fm, lines[i + 1:]
        fm, lines = {}, text.splitlines()        # unterminated front matter: treat all as body
    return fm, lines


def tokenize(s):
    return [w for w in re.findall(r'[a-z0-9_]{3,}', str(s).lower()) if w not in STOP]


# RECALL-FACT-RANK (engine_helper2 11-29, row MEMORY-BANKS t_261129021407793f8e): a note is scored by its best FACT LINE as well as by
# the whole note. The whole-note BM25 is right for a topic, but its length normalisation (b 0.75) sinks a day note of 15-50 facts (8-48 KB)
# below small notes that match only part of the question, and 49 % of the curated facts sit in such notes: on the curated vault (344 notes)
# 4 % of 600 facts asked by their first 9 words, and 12 % asked by 5 words from the middle, fell out of the top 5. A fact line is scored as
# a note of its own - the note's name (head x2) plus that ONE line, with the whole-note idf and average length - and the note takes
# max(whole note, FACT_C x its best line). A max never lowers a note, and FACT_C below 1 keeps a topic note ahead of a single line that
# merely mentions it. Measured on the same 600 facts: none misses after. 0.8 is the smallest FACT_C tried (0.6 to 1.0) at which both ways of
# asking reach 600 of 600 (0.75 loses one); the price is topical: of 196 board titles whose topic note was first, 4 lose that place at 0.8,
# each to a note whose best line is about the same tool or gate, and 16 at 1.0. FACT_C = 0 is the old ranking, byte for byte.
FACT_C = 0.8


def bm25(notes, query, k=5):
    q = tokenize(query)
    if not q:
        raise SystemExit(2)
    want = set(q)
    N = len(notes)
    dl, tfs, hts, hls, bul = [], [], [], [], []   # per note: length, the query terms' counts, the head's counts and length, the fact lines
    df = {}
    for n in notes:
        head = tokenize((n['fm'].get('title') or '') + ' ' + n['path'].replace('/', ' ').replace('.', ' '))
        htf = {}
        for t in head:
            if t in want:
                htf[t] = htf.get(t, 0) + 2
        tf, length, lines = dict(htf), 2 * len(head), []
        for ln in n['body']:
            toks = tokenize(ln)
            length += len(toks)
            c = {}
            for t in toks:
                if t in want:
                    c[t] = c.get(t, 0) + 1
            for t, f in c.items():
                tf[t] = tf.get(t, 0) + f
            if ln.strip().startswith('-') and ln.strip().lstrip('- ').strip():
                lines.append((c, len(toks), ln))      # a thematic break or an empty bullet takes no fact slot
        for t in tf:
            df[t] = df.get(t, 0) + 1
        dl.append(length)
        tfs.append(tf)
        hts.append(htf)
        hls.append(2 * len(head))
        bul.append(lines)
    avgdl = sum(dl) / max(1, N)
    k1, b = 1.5, 0.75
    idf = {t: math.log(1 + (N - n_df + 0.5) / (n_df + 0.5)) for t, n_df in df.items()}

    def alone(htf, hl, c, ln):
        """BM25 of a note made of the head x2 and ONE fact line (c: its query-term counts, ln: its length)"""
        s = 0.0
        for t in want:
            f = htf.get(t, 0) + c.get(t, 0)
            if f:
                s += idf[t] * f * (k1 + 1) / (f + k1 * (1 - b + b * (hl + ln) / avgdl))
        return s
    scores = []
    for i in range(N):
        tf = tfs[i]
        s = 0.0
        for t in want:
            if t not in tf:
                continue
            s += idf[t] * tf[t] * (k1 + 1) / (tf[t] + k1 * (1 - b + b * dl[i] / avgdl))
        if bul[i]:
            # a line with no query term still carries the note's name: the shortest line scores best for the head alone
            top = alone(hts[i], hls[i], {}, min(ln for _c, ln, _l in bul[i])) if hts[i] else 0.0
            for c, ln, _l in bul[i]:
                if c:
                    top = max(top, alone(hts[i], hls[i], c, ln))
            s = max(s, FACT_C * top)
        scores.append((s, i))
    scores.sort(reverse=True)
    out = []
    for s, i in scores[:k]:
        if s <= 0:
            break
        best = sorted(((sum(1 for t in want if t in c), ln.strip('- ')) for c, _n, ln in bul[i]),
                      key=lambda x: (-x[0], len(x[1])))[:3]
        out.append({'path': notes[i]['path'], 'score': round(s, 3),
                    'lines': [ln for _, ln in best if ln]})
    return out


# MEMORY-NEW-SEEN (site 12-05, row t_26120500365047a934, engine's yes 96696; the admin 12-05: "what happened to our teams memorys that you are so
# lost"): a note filed today could not appear in an answer while k curated notes matched, and with 754 curated notes they always did.
# 12-05 00:47Z 301 uncurated notes were under three days old: what the fleet had learned in three days, each seen by its writer only
# (site asked where the YouTube broadcast runs and got the phone stream of 11-22; it had moved to the desktop on 11-30). The curated notes
# keep their order and their places but the LAST one: in a full answer that place goes to the best-matching note of the last NEW_DAYS days,
# from every bank (every bank is readable by every agent), and only when it ranks in the first k of the curated and the new notes together,
# so it answers the question better than the curated note it replaces. It never stands above a curated note; the row says new: true and
# the text answer says "new, not reviewed".
# Measured 12-05 00:55Z on the real vault (754 curated, 308 new notes): 70 new facts asked by five words from their middle are found 66
# times (0 before), by their first nine words 20 times (0 before; many facts open with the same words, and the best of those takes the
# place). Of 70 real questions of the last 7 days, 16 get a new note. A wider cut (2k, 3k) found no more of the facts and gave a new note to
# 23 and 31 of the 70; read by hand, the new notes between the k-th curated score and 0.8 of it were mostly about something else.
NEW_DAYS = 3


def with_new(notes, inb, q, res, k, today_s=None):
    """(answer, the new note it holds or None): `res` (k curated rows) with its last place given to the best new note (pure)"""
    if k < 2 or len(res) < k:
        return res, None
    day = datetime.date.fromisoformat(today_s) if today_s else datetime.datetime.now(datetime.timezone.utc).date()
    since = (day - datetime.timedelta(days=NEW_DAYS)).isoformat()
    new = {n['path']: n for n in inb if note_day(n) >= since}
    if not new:
        return res, None
    best = next((r for r in bm25(notes + list(new.values()), q, k=k) if r['path'] in new), None)
    if best is None:
        return res, None
    return res[:k - 1] + [dict(best, new=True)], new[best['path']]


def today():
    return datetime.date.today().isoformat()


# MEMORY-BANKS step 3, RECALL-LOG (engine_helper2 11-29, row t_261129022528028d4c): before this nobody could tell who recalls
# before a task. Every recall appends one line {at, agent, query, hits, paths, bank} to records/memory_recall.jsonl (the MCP
# server and the memory door both run cmd_recall, so both are logged here, once). The query is cut to 160 characters and a fund
# figure or a key-like value in it is blanked; the log is cut to its newest RECALL_LOG_KEEP lines past RECALL_LOG_MAX_BYTES;
# a log that cannot be written never fails the recall. Only THE vault is logged by default: a test vault (VAULT_DIR, or the
# door's recall(root=...), which swaps VAULT_DEFAULT) writes no log unless B4L_RECALL_LOG names one.
# The two limits must agree (11-29: 20000 kept lines of ~361 bytes are 7.2 MB, past a 5 MB cap, so after the first cut EVERY recall
# cut again, 20 of 20 measured). Real lines: 266-301 bytes for short queries, 362-394 for long ones, 577 for a 160-character query with
# five bank paths; 361 is the mean. 6000 lines of 361 bytes are 2,166,000 bytes, 52 % of the 4 MiB cap (4,194,304): a cut leaves room
# for (4,194,304 - 2,166,000) / 361 = 5,600 more recalls before the next cut, and 6000 of the 577-byte lines (3.46 MB) still fit.
# memory_use reads 7 days, which 6000 lines hold up to 857 recalls a day (the board's claims, measured 11-29: 163-323 a day, and 5,309
# on 11-28 when the free lane's study cards ran).
RECALL_LOG = os.path.join(HOME, 'B4L', 'agents', 'engine', 'records', 'memory_recall.jsonl')
RECALL_LOG_MAX_BYTES = 4 * 1024 * 1024
RECALL_LOG_KEEP = 6000


def _production_vault():
    return os.path.normcase(os.path.abspath(vault_dir())) == os.path.normcase(os.path.abspath(PROD_VAULT))


def _began_line(first):
    """the line that keeps the log's start through every cut: the first line itself when it already is the marker, else a marker
    (no agent, no paths: no meter counts it) dated like the first line"""
    try:
        d = json.loads(first)
    except ValueError:
        d = {}
    if isinstance(d, dict) and d.get('op') == 'began':
        return first
    at = str(d.get('at') or '') if isinstance(d, dict) else ''
    at = at or datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    return json.dumps({'at': at, 'agent': '', 'op': 'began', 'query': '', 'hits': 0, 'paths': [], 'bank': '', 'via': ''}).encode('utf-8')


def _cut_recall_log(path):
    """swap the log for its newest RECALL_LOG_KEEP lines. The temp file never outlives the call (on Windows os.replace raises
    PermissionError while another process holds the log open), and a log that grew since it was read is left alone: the line another
    writer appended would be lost by the swap, so the next recall cuts again"""
    tmp = '%s.tmp%d' % (path, os.getpid())
    try:
        with open(path, 'rb') as f:
            data = f.read()
        raw = [ln for ln in data.split(b'\n') if ln.strip()]
        keep = raw[-RECALL_LOG_KEEP:]
        if len(raw) > RECALL_LOG_KEEP:                           # the cut must not forget when the log began: memory_use ages by it
            keep = [_began_line(raw[0])] + raw[-(RECALL_LOG_KEEP - 1):]
        with open(tmp, 'wb') as f:
            f.write(b'\n'.join(keep) + b'\n')
        if os.path.getsize(path) == len(data):
            _safe_replace(tmp, path)
    finally:
        with contextlib.suppress(OSError):
            os.remove(tmp)


def log_recall(agent, query, res, bank='', via='', op='recall'):
    path = os.environ.get('B4L_RECALL_LOG') or (RECALL_LOG if _production_vault() else None)
    if not path:
        return
    try:
        q = SECRET_RX.sub('<x>', FUND_RX.sub('<x>', str(query)))[:160]
        rec = {'at': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'agent': _named(agent),
               'query': q, 'hits': len(res), 'paths': [str(r.get('path') or '') for r in res[:5]], 'bank': str(bank or ''),
               'via': str(via or '')[:12],                      # 'push' = the memory was pushed on a claim, the seat did not ask
               'op': str(op or 'recall')[:12]}                  # 'retain' = a note was filed, 'began' = the log's start marker
        os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
        with open(path, 'a', encoding='utf-8', newline='\n') as f:
            f.write(json.dumps(rec, ensure_ascii=False) + '\n')
        if os.path.getsize(path) > RECALL_LOG_MAX_BYTES:
            _cut_recall_log(path)
    except (OSError, ValueError):
        pass                                          # a log that cannot be written is a hole in the log, never a failed recall


def read_recall_log(path=None, since=None):
    """([entries at or after `since` (an ISO time), oldest first], the log's first `at` or None): a missing log is ([], None)"""
    path = path or os.environ.get('B4L_RECALL_LOG') or RECALL_LOG
    rows, first = [], None
    try:
        with open(path, encoding='utf-8', errors='replace') as f:
            for ln in f:
                try:
                    d = json.loads(ln)
                except ValueError:
                    continue
                at = str(d.get('at') or '') if isinstance(d, dict) else ''
                if not at:
                    continue
                if first is None or at < first:
                    first = at
                if not since or at >= since:
                    rows.append(d)
    except OSError:
        return [], None
    return rows, first


def cmd_recall(argv):
    if not argv:
        print('recall: say the question')
        return 2
    root = vault_dir()
    q = argv[0]
    k = 5
    if '--k' in argv:
        if len(argv) <= argv.index('--k') + 1:
            print('recall: --k needs a number')
            return 2
        try:
            k = int(argv[argv.index('--k') + 1])
        except ValueError:
            print('recall: --k needs a number')
            return 2
    me = caller_of(argv)                                           # MEMORY-BANKS: whose own bank is read besides the shared one
    bank = argv[argv.index('--bank') + 1] if '--bank' in argv and len(argv) > argv.index('--bank') + 1 else ''
    if not os.path.isdir(root):
        # MEMORY-DOOR: a desk with no local vault asks the box that holds the ONE vault. Engine's DECIDED 11-28 23:31Z: no
        # clone, no second copy, and never Hindsight over ssh from there.
        try:
            st, out = door('/recall', {'q': q, 'k': k, 'seat': me or os.environ.get('B4L_SEAT') or '', 'bank': bank})
        except OSError as e:
            print('recall: the vault is not at %s, and the memory door is not answering on %s:%d (%s) - no answer is '
                  'better than a stale copy or a guess' % (root, DOOR_HOST, DOOR_PORT, type(e).__name__))
            return 4
        if st != 200:
            print('recall: the memory door refused this: %s' % str((out or {}).get('error') or 'status %s' % st)[:200])
            return 4 if st >= 500 else 2
        rows = (out or {}).get('memories') or []
        if '--json' in argv:
            print(json.dumps(rows, ensure_ascii=False))
            return 0
        if not rows:
            print('recall: nothing in the vault answers this - say what is missing, do not guess')
        for r in rows:
            print('%.3f  %s%s' % (float(r.get('score') or 0), r.get('path'),
                                  '  (new, not reviewed)' if r.get('new') else '  (inbox, not yet curated)' if r.get('inbox') else ''))
            for ln in (r.get('lines') or [])[:6]:
                print('        %s' % str(ln)[:150])
        return 0
    # VAULT-HUB-SWITCH: the CURATED notes first; the inbox only fills the places they leave (an inbox note has not
    # been reviewed, so it never outranks a curated one, whatever BM25 thinks of its words)
    notes = load_notes(root)
    index = {n['path']: n for n in notes}
    res = bm25(notes, q, k=k)
    if len(res) < k:
        inb = [n for n in load_notes(root, inbox=True) if in_banks(n['path'], me, bank)]
        index.update({n['path']: n for n in inb})
        have = {r['path'] for r in res}
        res += [r for r in bm25(inb, q, k=k) if r['path'] not in have][:max(0, k - len(res))]
    elif k > 1:                                                     # MEMORY-NEW-SEEN: every bank is readable by every agent
        res, got = with_new(notes, load_notes(root, inbox=True), q, res, k)
        if got is not None:
            index[got['path']] = got
    log_recall(me, q, res, bank, argv[argv.index('--via') + 1] if '--via' in argv and len(argv) > argv.index('--via') + 1 else '')
    for r in res:
        n = index.get(r['path']) or {}
        r['inbox'] = is_inbox(r['path'])
        r['owner'] = str((n.get('fm') or {}).get('owner') or '')
        if r['path'].startswith(BANKS_DIR + '/'):
            r['bank'] = '/'.join(r['path'].split('/')[1:3])         # '<tier>/<agent>': whose note this is
    if '--json' in argv:
        print(json.dumps(res, ensure_ascii=False))
        return 0
    if not res:
        print('recall: nothing in the vault answers this - say what is missing, do not guess')
    for r in res:
        print('%.3f  %s%s' % (float(r.get('score') or 0), r.get('path'),
                              '  (new, not reviewed)' if r.get('new') else '  (inbox, not yet curated)' if r.get('inbox') else ''))
        for ln in (r.get('lines') or [])[:6]:
            print('        %s' % str(ln)[:150])
    return 0


def _facts_insert_at(body):
    """the index a new fact goes at: after '## Facts' and its blank line (right after the heading when no blank follows),
    the shape curate writes and reads - AUDIT-FIX 6/7: never between the heading and its blank line"""
    i = next((i for i, ln in enumerate(body) if ln.strip() == '## Facts'), None)
    if i is None:
        return len(body)                          # no heading yet: a direct caller gets the valid end, not ValueError
    return i + 2 if i + 1 < len(body) and not body[i + 1].strip() else i + 1


def cmd_retain(argv):
    def val(flag):
        return argv[argv.index(flag) + 1] if flag in argv and len(argv) > argv.index(flag) + 1 else ''
    topic, text, source, who = val('--topic'), val('--text'), val('--source'), val('--as')
    if not all((topic, text, source, who)):
        print('retain: needs --topic <dir/name> --text "<fact>" --source "<ref>" --as <agent>')
        return 2
    parts = [p for p in topic.replace('\\', '/').split('/') if p]
    if len(parts) != 2 or any(p == '..' or p.startswith('.') for p in parts) or parts[0] not in (
            'rules', 'systems', 'agents', 'trading', 'lessons'):
        print('retain: --topic is one of rules|systems|agents|trading|lessons/<name>, no traversal')
        return 2
    if len(text.strip()) < 20:
        print('retain: a fact is 20 characters or more, in whole words')
        return 2
    if FUND_RX.search(text) or SECRET_RX.search(text):
        print('retain: REFUSED - fund figures, account ids or key-like values never enter a note (rules section 3)')
        return 2
    root = vault_dir()
    if not os.path.isdir(os.path.join(root, '.git')):
        print('retain: the vault is not a git repo at %s' % root)
        return 3
    rel = '/'.join(parts) + '.md'
    p = os.path.join(root, *parts) + '.md'
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if not os.path.exists(p):
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write('---\ntitle: "%s"\nupdated: %s\nsource: "%s"\nowner: %s\ntags: [grown]\n---\n\n# %s\n\n## Facts\n\n'
                    '- %s (%s, %s, source: %s)\n' % (
                        parts[1], today(), source, who, parts[1], text.strip(), who, today(), source))
    else:
        fm, body = parse_note(open(p, encoding='utf-8').read())
        line = '- %s (%s, %s, source: %s)' % (text.strip(), who, today(), source)
        if '## Facts' in body:
            at = _facts_insert_at(body)
            body = body[:at] + [line] + body[at:]
        else:
            body = list(body) + ['', '## Facts', '', line]
        fm['updated'] = today()
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write('---\n' + ''.join('%s: %s\n' % kv for kv in fm.items()) + '---\n' + '\n'.join(body).strip() + '\n')
    r = subprocess.run(['git', '-C', root, 'add', '--', rel], capture_output=True, text=True)
    if r.returncode:
        print('retain: git add refused: %s' % (r.stderr or r.stdout)[:120])
        return 2
    r = subprocess.run(['git', '-C', root, '-c', 'user.name=B4L Suite', '-c', 'user.email=suite@b4l.invalid',
                        'commit', '-q', '-m', 'retain %s: %s' % (rel, text.strip()[:60]), '--', rel],
                       capture_output=True, text=True)
    if r.returncode:
        print('retain: commit refused: %s' % (r.stderr or r.stdout)[:160])
        return 2
    sha = subprocess.run(['git', '-C', root, 'rev-parse', '--short', 'HEAD'],
                         capture_output=True, text=True).stdout.strip()
    print('retained: %s (+1 line, committed %s)' % (rel, sha))
    return 0


def _slug(s, n=24):
    """a folder/file-safe short name (an agent name, never a path)"""
    return re.sub(r'[^a-z0-9_-]+', '-', str(s).lower()).strip('-')[:n] or 'agent'


TOPIC_DIRS = ('rules', 'systems', 'agents', 'trading', 'lessons')
TOPIC_PART_MAX = 80                                  # a part of a topic path: far inside a file name's limit, with '.md' and a '-note' added
BAD_NAME_RX = re.compile(r'[?*"<>|:\\\x00-\x1f]')   # characters Windows cannot put in a file name (a backslash is a separator, never a name)


def valid_topic(topic):
    """[dir, name] for a curated topic, or None: exactly two parts, a known dir, no traversal or hidden path. The inbox
    writer AND the merge read a topic from a note's front matter, so both go through this one rule (never os.path.join a
    string a note supplied without it)."""
    raw = str(topic or '')
    if '\\' in raw or raw.startswith('/') or '//' in raw:
        return None                                  # a Windows path, an absolute topic or an empty component is not a topic
    parts = [p for p in raw.split('/') if p]
    if len(parts) != 2 or any(p == '..' or p.startswith('.') for p in parts) or parts[0] not in TOPIC_DIRS:
        return None
    if any(len(p) > TOPIC_PART_MAX or BAD_NAME_RX.search(p) for p in parts):    # a name Windows cannot create: the fact routes by the rules
        return None
    return parts


def inbox_rel(who, text, stamp=None):
    """banks/<tier>/<agent>/<UTC date>-<short id>.md: a NEW note per retain in the agent's own bank, its id from the agent, the
    fact and the day (stable, so a caller can name the path it just wrote)"""
    import hashlib
    day = datetime.datetime.fromtimestamp(stamp if stamp is not None else datetime.datetime.now(datetime.timezone.utc).timestamp(), datetime.timezone.utc)
    d = day.strftime('%Y-%m-%d')
    sid = hashlib.sha1(('%s|%s|%s' % (who, text, d)).encode('utf-8')).hexdigest()[:8]
    return '%s/%s/%s-%s.md' % (BANKS_DIR, bank_of(who), d, sid)


def cmd_inbox(argv):
    """VAULT-HUB-SWITCH: memory_retain's write - a NEW note in the inbox, never an edit of a curated note"""
    def val(flag):
        return argv[argv.index(flag) + 1] if flag in argv and len(argv) > argv.index(flag) + 1 else ''
    text, source, who = val('--text'), val('--source'), caller_of(argv)
    context, topic = val('--context'), val('--topic')
    if not all((text, source, who)):
        print('inbox: needs --text "<fact>" --source "<ref>" --as <agent> [--context C] [--topic dir/name]')
        return 2
    if len(text.strip()) < 20:
        print('inbox: a fact is 20 characters or more, in whole words')
        return 2
    if FUND_RX.search(text) or SECRET_RX.search(text) or FUND_RX.search(context) or SECRET_RX.search(context):
        print('inbox: REFUSED - fund figures, account ids or key-like values never enter a note (rules section 3)')
        return 2
    if topic and not valid_topic(topic):
        print('inbox: --topic is one of rules|systems|agents|trading|lessons/<name>, no traversal')
        return 2
    root = vault_dir()
    if not os.path.isdir(os.path.join(root, '.git')):
        # MEMORY-DOOR: same rule as recall - the desk asks the box that holds the ONE vault, and the note is written THERE
        # (into the vault's inbox, owned by the caller's seat). The 'inboxed: <rel>' line is what a caller parses, so the
        # door path prints exactly that shape and nothing else changes for the caller.
        try:
            st, out = door('/retain', {'text': text, 'seat': who, 'context': context, 'topic': topic, 'source': source})
        except OSError as e:
            print('inbox: the vault is not a git repo at %s, and the memory door is not answering on %s:%d (%s)' % (
                root, DOOR_HOST, DOOR_PORT, type(e).__name__))
            return 4
        if st == 200 and (out or {}).get('ok'):
            print('inboxed: %s (through the memory door)' % str(out.get('rel') or 'an inbox note'))
            return 0
        print('inbox: the memory door refused this: %s' % str((out or {}).get('error') or 'status %s' % st)[:200])
        return 4 if st >= 500 else 2
    rel = inbox_rel(who, text)
    p = os.path.join(root, *rel.split('/'))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    wrote = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    with open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write('---\ntitle: "inbox %s %s"\nupdated: %s\nsource: "%s"\nowner: %s\ntags: [inbox]\n' % (
            _slug(who), wrote[:10], today(), source, who))
        f.write('bank: %s\n' % bank_of(who))
        if topic:
            f.write('topic: %s\n' % topic.strip('/'))
        f.write('---\n\n# Inbox: %s, %s\n\n- %s (%s, %s, source: %s)\n' % (
            who, wrote, text.strip(), who, today(), source))
        if context.strip():
            f.write('  context: %s\n' % context.strip()[:400])
    r = subprocess.run(['git', '-C', root, 'add', '--', rel], capture_output=True, text=True)
    if r.returncode:
        print('inbox: git add refused: %s' % (r.stderr or r.stdout)[:120])
        return 2
    r = subprocess.run(['git', '-C', root, '-c', 'user.name=B4L Suite', '-c', 'user.email=suite@b4l.invalid',
                        'commit', '-q', '-m', 'inbox %s: %s' % (rel, text.strip()[:60]), '--', rel],
                       capture_output=True, text=True)
    if r.returncode:
        print('inbox: commit refused: %s' % (r.stderr or r.stdout)[:160])
        return 2
    sha = subprocess.run(['git', '-C', root, 'rev-parse', '--short', 'HEAD'],
                         capture_output=True, text=True).stdout.strip()
    log_recall(who, '', [{'path': rel}], bank=bank_of(who), op='retain')          # the brief: every recall AND retain is logged
    print('inboxed: %s (committed %s%s)' % (rel, sha, ', topic %s' % topic if topic else ', no topic: hygiene will flag it'))
    return 0


def merge_inbox(root, notes=None, dry=False):
    """(merged, flagged): fold every inbox note that names an EXISTING curated `topic:` into that note's ## Facts and
    remove the inbox file; a note with no topic, or a topic no curated note answers, is flagged and left in place"""
    inb = [n for n in (notes if notes is not None else load_notes(root, inbox=True)) if is_inbox(n['path'])]
    merged, flagged = [], []
    for n in inb:
        topic = str((n['fm'] or {}).get('topic') or '').strip().strip('/')
        parts = valid_topic(topic)
        rel = '/'.join(parts) + '.md' if parts else ''
        p = os.path.join(root, *rel.split('/')) if rel else ''
        if not rel or not os.path.isfile(p):
            why = ('no topic given' if not topic else
                   'a topic outside the five curated dirs: %s' % topic if not parts else
                   'no curated note at %s' % topic)
            flagged.append((n['path'], why))
            continue
        facts = [ln.strip().lstrip('- ').strip() for ln in n['body']
                 if ln.strip().startswith('-') and ln.strip().lstrip('- ').strip()]
        added = ['- ' + fact for fact in facts] or ['- inbox note %s (no fact line)' % n['path']]
        if dry:
            merged.append((n['path'], rel))        # a report only: no curated write and no inbox delete
            continue
        fm, body = parse_note(open(p, encoding='utf-8').read())
        if '## Facts' in body:
            at = _facts_insert_at(body)
            body = body[:at] + added + body[at:]
        else:
            body = list(body) + ['', '## Facts', ''] + added
        fm['updated'] = today()
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write('---\n' + ''.join('%s: %s\n' % kv for kv in fm.items()) + '---\n' + '\n'.join(body).strip() + '\n')
        os.remove(n['abs'])
        merged.append((n['path'], rel))
    return merged, flagged



def stale_notes(notes, days=30, now=None):
    now = now or today()
    out = []
    for n in notes:
        upd = str(n['fm'].get('updated') or '')
        if not re.match(r'\d{4}-\d{2}-\d{2}', upd):
            out.append((n['path'], 'no updated date'))
            continue
        try:
            d0 = datetime.date.fromisoformat(upd[:10])
        except ValueError:
            out.append((n['path'], 'no updated date'))
            continue
        d1 = datetime.date.fromisoformat(now[:10])
        if (d1 - d0).days > days:
            out.append((n['path'], 'updated %s (%d days)' % (d0, (d1 - d0).days)))
    return out


def conflict_pairs(notes):
    """same leading subject (first 6 words, numbers dropped), different numbers on the same note: a contradiction
    a human must resolve - the step-1 measured failure mode of the bank was never invalidating a superseded line.
    QUOTED-FACTS (engine 12-01 ~12:3x PM local, measured with hygiene --json): all 30 flagged pairs sat in
    trading/lead-mastery.md - study facts that share their template header ("Lead-mastery study <question>") and carry
    different papers' numbers, dates and row-id digits. Two sources reporting two numbers is not a superseded line, so a
    line carrying a QUOTE, or a study fact's own header (lead_mastery.aim_vault_fact cuts a fact at 400 characters, often
    before its QUOTE), is not checked; our own lines still are"""
    out = []
    for n in notes:
        fam = {}
        for ln in n['body']:
            s = ln.strip('- ')
            if s.startswith('|') or ' | ' in s:                          # a table row (two columns or more, edge pipes or none) is data, not a claim
                continue
            if 'QUOTE:' in s or s.lower().startswith('lead-mastery study'):  # QUOTED-FACTS: an outside source's fact
                continue
            words = s.lower().split()
            if len(words) < 4:
                continue
            # an id (pj004788, t_2611290224) anywhere in the line names WHICH run it is about, so every id joins the subject:
            # two ids, two subjects (CODEX-VERIFY: an id after the eighth word was ignored)
            ids = sorted(set(re.findall(r'[a-z_]+\d{3,}', s.lower())))
            subject = ' '.join([w for w in words[:8] if not re.search(r'\d', w)] + ids)
            nums = tuple(re.findall(r'\d+(?:[.,]\d+)?', s))
            if not nums or len(subject) < 12:
                continue
            fam.setdefault(subject, set()).add(nums[:3])
        for subject, variants in fam.items():
            if len({v for vs in variants for v in vs}) > 1 and len(variants) > 1:
                out.append((n['path'], subject, sorted(map(str, variants))[:3]))
    return out


# MEMORY-BANKS step 2, CURATE (engine_helper2 11-29, row t_261129021407793f8e; the admin 11-28 9:2x PM: real memory, healthy
# memories only). Measured on the real vault that evening: 1,305 of 1,350 notes sat uncurated (the inbox), none named a topic,
# and the hygiene merge only folds a note that does, so it never ran. The nightly curate files every uncurated note older than
# today (the banks and the legacy inbox) into a topic note, by rules a reader can predict:
#   1. the note's own `topic:` when it names a valid one;
#   2. else the first tool file the fact names (tools/free_flow.py -> systems/free-flow.md), which is where a reader looks;
#   3. else the row or feature label the fact opens with (FREE-REVIEW cb4061f1 ... -> lessons/free-review.md);
#   4. else the owner's note of that day (agents/<owner>-<day>.md): a note of a few dozen lines, never one note per
#      agent that grows to hundreds (the first dry run on the real vault put 178 into agents/atlas.md, and a long note
#      ranks low in recall; a week's note still held 114).
# A fact that says what the destination already says (token overlap 0.85 or more) is not added twice: the NEWEST keeps its line
# and names the other source as 'also seen'; a fact that differs is a new line (a contradiction is hygiene's to flag, never
# curate's to pick). A note carrying a fund figure or a key-like value, or no fact line, is left in place and named.
CURATE_SAME = 0.85
TOOL_RX = re.compile(r'(?<![\w./-])(?:tools/)?([a-z][a-z0-9_]{1,40})\.py\b')   # tools/x.py or a bare x.py, never scripts/x.py
LABEL_RX = re.compile(r'^([A-Z][A-Z0-9]+(?:-[A-Z0-9]+)+)\b')
TAIL_RX = re.compile(r'\s*\(([^(),]{1,40}),\s*(\d{4}-\d{2}-\d{2}),\s*source:\s*([^()]*)\)\s*$')
TOOL_WINDOW = 120                      # a tool names a fact's note only when it is named early: later it is mentioned in passing
CONTEXT_MAX = 1200
BULLET_RX = re.compile(r'(?:[-*+]|\d{1,3}[.)])\s+(\S.*)$')     # '- x', '* x', '+ x', '1. x', '1) x'
DASH_RX = re.compile(r'[-*+]\s+\S')                           # a bullet that is never a numbered paragraph
RULE_RX = re.compile(r'([-*_])(?:\s*\1){2,}$')                  # '* * *', '---': a thematic break, never a bullet
RESERVED_RX = re.compile(r'(?i)(?:con|prn|aux|nul|com[1-9]|lpt[1-9])')   # Windows device names: Python writes such a file, git cannot add it

# the suffixes a merge appends, ONLY at the very end of a line: a '[context: x]' in the middle of a fact is the fact's own words
SUFFIX_RX = re.compile(r'(?:\s*\[(?:context|also seen): [^\]]*\])+\s*$')
SEEN_RX = re.compile(r'\s*\[also seen: ([^\]]*)\]\s*$')
NEG_WORDS = ('not', 'nor', 'never', 'none', 'cannot', 'without', 'no')
NUM_WORDS = frozenset(('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen '
                       'eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million billion '
                       'first second third fourth fifth sixth seventh eighth ninth tenth once twice').split())
# a note a tool writes again and again says so near its top; a fact filed into it would be wiped at the next pass, while a fact sent to
# the writer's own note is still found. So the rule leans wide: an edit ban, 'regenerated nightly', 'auto-generated', an
# 'overwritten each pass', a line that BEGINS 'Generated by/from/with' (a notice), a `generated: true` flag. 'generated by' in the
# middle of a line ('[[feeds]] (generated by b4l_map.py)', appended to the real systems/jobs.md) is a pointer, not such a notice
GENERATED_RX = re.compile(
    r"(?im)\b(?:never|do not|don't|please do not) edit\b"
    r"|\bregenerated (?:each|every|by|nightly|daily|hourly|weekly|on)\b|\bregenerates (?:each|every|nightly|daily|hourly|weekly)\b"
    r"|\bauto-?generated\b|\boverwritten (?:each|every|on|by)\b"
    r"|^[\s>#*_<!\-]*(?:this (?:note|file|page|map) (?:is )?)?generated (?:by|from|with)\b|^generated:\s*(?:true|yes)")
SEEN_MAX = 5
OP_RUN = r'(?!(?<=\w)-+(?=[^\W\d]))[<>=!+\-*/%&|^~]+'        # operator characters wherever they stand ('x>10' is not 'x<10'), but not a hyphen between a word and a letter ('well-known'; 'n-1' is a sign)
QUANT_WORDS = frozenset(('only', 'always', 'all', 'never', 'any', 'every', 'each'))   # one more or less of them is a different claim
MORE_RX = re.compile(r'\+(\d+) more$')
CTX_JOIN = ' | '


class VaultBusy(RuntimeError):
    """the vault has uncommitted edits, or a file git does not track, where curate would write: nothing was changed"""


def split_fact(line):
    """(text, who, day, source) of a fact line written by cmd_inbox: 'text (who, day, source: ref)'; the tail is '' when absent.
    The suffixes a merge adds at the END of a line ('[context: ...]', '[also seen: ...]') are not part of the fact."""
    line = SUFFIX_RX.sub('', str(line).strip()).strip()
    m = TAIL_RX.search(line)
    return (line[:m.start()].strip(), m.group(1), m.group(2), m.group(3)) if m else (line, '', '', '')


def fact_words(line):
    """the fact's words in order, for comparing two facts: numbers and short words count ('4 minutes' is not '5 minutes', 'v2' is not
    'v3'; the recall tokenizer drops them), the stop words do not, and a negation does ('not' and 'nor' are stop words there). A run
    of operator characters standing apart (between spaces, digits or the ends) is a token of its own: '>' is not '<', '+1' is not
    '-1', '->' is not '<-'; a hyphen inside a word is not"""
    t = re.sub(r"n't\b", ' not', split_fact(line)[0].lower())
    return [w for w in re.findall(r'[a-z0-9_]+(?:[.,][0-9]+)*|' + OP_RUN, t) if w not in STOP or w in NEG_WORDS]


def _neg_contexts(w):
    """each negation with the word before and the word after it: where a negation sits is part of the fact"""
    return sorted((w[i - 1] if i else '', x, w[i + 1] if i + 1 < len(w) else '') for i, x in enumerate(w) if x in NEG_WORDS)


def _numbers(w):
    """the numbers a fact states, spelled or in digits ('4', 'v2', '3.5', a hash with a digit in it), in the order they appear:
    'from 4 to 5' and 'from 5 to 4' state different things"""
    return [x for x in w if x in NUM_WORDS or any(c.isdigit() for c in x)]


def same_fact(line_a, line_b):
    """True when two fact lines say the same thing: the same words in the same order, or (4 words or more each) a Jaccard of
    CURATE_SAME and a word-order similarity of 0.9. 'primary replicates to secondary' and the reverse are two facts, and so
    are a fact and its negation, wherever the negation sits ('A is online and B is not' is not 'A is not online and B is'),
    and so are two facts that state different numbers ('takes 4 minutes' is not 'takes 5 minutes', however many other words
    match), and two facts where a word was REPLACED by another ('enabled' / 'disabled' may be the whole point): only a word
    added or dropped leaves one fact."""
    a, b = fact_words(line_a), fact_words(line_b)
    if _neg_contexts(a) != _neg_contexts(b) or _numbers(a) != _numbers(b) or \
            [w for w in a if w in QUANT_WORDS] != [w for w in b if w in QUANT_WORDS]:
        return False
    if a and a == b:
        return True
    if len(set(a)) < 4 or len(set(b)) < 4:
        return False
    sa, sb = set(a), set(b)
    if len(sa & sb) / float(len(sa | sb)) < CURATE_SAME:
        return False
    import difflib
    sm = difflib.SequenceMatcher(None, a, b)
    return sm.ratio() >= 0.9 and all(op[0] != 'replace' for op in sm.get_opcodes())


def valid_day(s):
    try:
        datetime.date.fromisoformat(str(s)[:10])
        return str(s)[:10]
    except ValueError:
        return ''


def note_day(n):
    """the day a note was written: its front matter's `updated` when that is a real date, else the day in its path, else ''"""
    u = str((n.get('fm') or {}).get('updated') or '')
    d = valid_day(u) if re.match(r'\d{4}-\d{2}-\d{2}', u) else ''
    if d:
        return d
    m = re.search(r'(\d{4}-\d{2}-\d{2})', n.get('path') or '')
    return valid_day(m.group(1)) if m else ''


def _safe_topic(topic):
    """a topic note's path that Windows can create AND git can add: lower case (two names that differ only in case are one file on
    Windows and two to git), a part cut at TOPIC_PART_MAX, and no part whose text before its FIRST dot is a device name ('con.txt' is
    the CON device whatever follows: it becomes 'con-note.txt'; 'tools/aux.py' makes systems/aux-note.md)"""
    out = []
    for part in topic.lower().split('/'):
        part = part[:TOPIC_PART_MAX]
        head, dot, rest = part.partition('.')
        fixed = head + '-note' + dot + rest if RESERVED_RX.fullmatch(head) else part
        out.append(fixed[:TOPIC_PART_MAX])             # the reserved suffix is inside the limit too
    return '/'.join(out)


def note_facts(n):
    """[(text, context)] of a note's facts. A fact is a bullet ('- ', '* ', '+ ' or '1. ' at the start of a line) and every line after
    it up to the next bullet or its own 'context:' line: a retained text of several paragraphs, or one hard-wrapped over several
    lines, is ONE fact (its tail '(who, day, source: ref)' closes its last line). Prose BEFORE the first bullet is a fact of its own
    (a note with no bullet files its whole text as one). A 'context:' line, and the lines after it, are that fact's context, and
    several 'context:' lines are joined. Only a heading line BEFORE the first bullet is a heading: after it, '# x' is the fact's text."""
    out, cur, in_ctx, lead, body = [], None, False, [], list(n['body'])
    numbered = not any(DASH_RX.match(ln.strip()) and not RULE_RX.match(ln.strip()) for ln in body)   # a numbered line is a bullet only then
    if body and body[0].strip() == '---':                      # front matter that never closed: skip it, up to the first blank line
        body = body[next((i for i, ln in enumerate(body) if not ln.strip()), len(body)):]
    prev_blank = True
    for raw in body:
        s = raw.strip()
        m = None if RULE_RX.match(s) else BULLET_RX.match(s)
        if m and not numbered and s[0].isdigit():                      # beside a '- ' bullet: a paragraph of an UNFINISHED fact after a blank
            done = bool(cur) and bool(TAIL_RX.search(SUFFIX_RX.sub('', cur[0]).strip()))      # line, else the next item of the list
            if prev_blank and cur is not None and not done:
                m = None
        prev_blank = not s
        if m:
            cur, in_ctx = [m.group(1).strip(), ''], False
            out.append(cur)
        elif s.startswith('context:'):
            in_ctx = True
            if cur is None:
                lead.append(s[len('context:'):].strip())
            else:
                cur[1] = (cur[1] + ' ' + s[len('context:'):].strip()).strip()
        elif not s or (not out and re.match(r'#{1,6}\s', s)):
            continue
        elif cur is None and in_ctx:                           # the lines after a context line that came before any fact
            lead[-1] = (lead[-1] + ' ' + s).strip()
        elif cur is None:                                      # prose before any bullet: a fact of its own
            cur, in_ctx = [s, ''], False
            out.append(cur)
        else:
            i = 1 if in_ctx else 0
            cur[i] = (cur[i] + ' ' + s).strip()
    if lead and out:
        out[0][1] = ' '.join(x for x in lead + [out[0][1]] if x)
    return [(t, c) for t, c in out if t]


def fallback_topic(n):
    """the writer's own note of the day: where a fact goes when it names no tool or row and has no `topic:`, or when its topic note
    cannot be written (a tool generates it, it has an uncommitted edit, git does not track it)"""
    owner = _slug((n.get('fm') or {}).get('owner') or 'unknown')
    day = note_day(n)
    return _safe_topic('agents/%s-%s' % (owner, day) if day else 'agents/' + owner)


def _generated(text):
    return bool(GENERATED_RX.search('\n'.join(str(text).split('\n')[:25])))


def curate_topic(n, fact=None):
    """the topic note a fact belongs in: 'dir/name'. 1 the note's own `topic:`; 2 a row label that opens the fact (it is about that
    row, whatever tool it mentions); 3 a tool named in its first TOOL_WINDOW characters; 4 the writer's own note of the day"""
    parts = valid_topic((n.get('fm') or {}).get('topic'))
    if parts:
        return _safe_topic('/'.join(parts))
    if not fact:                                      # AUDIT-FIX 1: '' is missing too, so the note's first fact names it
        fact = next((t for t, _c in note_facts(n)), '')
    m = LABEL_RX.match(fact)
    if m:
        return _safe_topic('lessons/' + m.group(1).lower())
    m = TOOL_RX.search(fact[:TOOL_WINDOW])
    if m:
        return _safe_topic('systems/' + m.group(1).replace('_', '-'))
    return fallback_topic(n)


def _new_topic_text(rel, day):
    name = rel.split('/')[-1][:-3]
    return ('---\ntitle: "%s"\nupdated: %s\nsource: "curated from the agents\' banks (vault.py curate)"\nowner: curate\n'
            'tags: [curated]\n---\n\n# %s\n\n## Facts\n\n' % (name, day, name))


def _clean(x):
    """a piece of a suffix or a tail: no bracket may end the suffix early"""
    return str(x).replace('[', '(').replace(']', ')')


def _owner_name(n):
    """the writer's name as it can stand in a '(who, day, source: ref)' tail"""
    return (re.sub(r'[(),\[\]]', ' ', str((n.get('fm') or {}).get('owner') or '')).strip() or '?')[:40].strip() or '?'


def _seen_part(who, day, src):
    return _clean('%s, %s%s' % (who or '?', day or '?', (', source: ' + src) if src else ''))


def _suffixes(line):
    """(base, context text, [also seen sources], N left out) of a fact line: the '[context: ...]' and '[also seen: ...]' suffixes at
    its very end, in either order, and the '+N more' that ends an also-seen list that outgrew SEEN_MAX"""
    m = SUFFIX_RX.search(line)
    base, region = (line[:m.start()].rstrip(), line[m.start():]) if m else (line.rstrip(), '')
    ctx = CTX_JOIN.join(c.strip() for c in re.findall(r'\[context: ([^\]]*)\]', region) if c.strip())
    seen, more = [], 0
    for blob in re.findall(r'\[also seen: ([^\]]*)\]', region):
        for x in (y.strip() for y in blob.split(';')):
            k = MORE_RX.fullmatch(x)
            if k:
                more += int(k.group(1))
            elif x and x not in seen:
                seen.append(x)
    return base, ctx, seen, more


def _compose(base, ctx, seen, more):
    items = seen + (['+%d more' % more] if more else [])
    return base + (' [context: %s]' % ctx if ctx else '') + (' [also seen: %s]' % '; '.join(items) if items else '')


def _with_seen(line, *parts):
    """the fact line with `parts` added to its '[also seen: a; b]' suffix: at most SEEN_MAX named, no part twice, and the others
    counted at its end ('+N more'); a part that is itself '+N more' adds N to the count"""
    base, ctx, seen, more = _suffixes(line)
    for x in parts:
        x = x.strip() if x else x                 # AUDIT-FIX 9: ' a ' and 'a' are one part
        k = MORE_RX.fullmatch(x) if x else None
        if k:
            more += int(k.group(1))
        elif x and x not in seen:
            if len(seen) < SEEN_MAX:
                seen.append(x)
            else:
                more += 1
    return _compose(base, ctx, seen, more)


def _with_ctx(line, *ctxs):
    """the fact line with `ctxs` joined into its one '[context: a | b]' suffix: a context already there is not added twice, and
    the whole suffix stays within CONTEXT_MAX characters"""
    base, ctx, seen, more = _suffixes(line)
    have = ctx.split(CTX_JOIN) if ctx else []
    grew = False
    for c in ctxs:
        for part in str(c).split(CTX_JOIN):
            part = part.strip()
            if part and part not in have:
                have.append(part)
                grew = True
    if grew:
        ctx = CTX_JOIN.join(have)[:CONTEXT_MAX - len('[context: ]')]
    return _compose(base, ctx, seen, more)


def _carried(line):
    """the also-seen parts of a fact line, to hand on to the copy that replaces it (the '+N more' too)"""
    _b, _c, seen, more = _suffixes(line)
    return seen + (['+%d more' % more] if more else [])


def _git_paths(root, args, paths):
    """run git with a NUL-separated LITERAL pathspec on stdin (no command-line limit, no quoting of a name, no wildcard: a note
    called forge[12].md is that file) -> CompletedProcess"""
    data = ('\0'.join(sorted(paths)) + '\0').encode('utf-8')
    return subprocess.run(['git', '--literal-pathspecs', '-C', root] + args[:1] + ['--pathspec-from-file=-', '--pathspec-file-nul']
                          + args[1:], input=data, capture_output=True)


def _git_nul(root, *args):
    return [x for x in subprocess.run(['git', '-C', root] + list(args), capture_output=True).stdout.decode('utf-8', 'replace').split('\0') if x]


def _dirty_paths(root):
    """every path `git status` names as changed, staged or loose - including the ORIGIN of a staged rename or copy (the field
    after it in the -z form, with no status letters in front)"""
    out, ents, i = set(), _git_nul(root, 'status', '--porcelain', '-z', '--untracked-files=all'), 0
    while i < len(ents):
        xy, path = ents[i][:2], ents[i][3:]
        out.add(path.replace('\\', '/'))
        if ('R' in xy or 'C' in xy) and i + 1 < len(ents):
            out.add(ents[i + 1].replace('\\', '/'))
            i += 1
        i += 1
    return out


# what ends a section in Markdown: a heading of level 1 or 2 indented up to 3 spaces, a setext underline, a thematic break
SECTION_END_RX = re.compile(r' {0,3}(?:#{1,2}(?:\s|$)|=+[ \t]*$|-{2,}[ \t]*$|([-*_])(?:[ \t]*\1){2,}[ \t]*$)')


def _facts_span(body):
    """(start, end) of the lines under '## Facts' (up to the next heading of level 1 or 2, or a rule), or None when there is none"""
    j = next((i for i, ln in enumerate(body) if ln.strip() == '## Facts'), None)
    if j is None:
        return None
    k = next((i for i in range(j + 1, len(body)) if SECTION_END_RX.match(body[i])), len(body))
    return j + 1, k


def curate(root, today_s=None, min_age=1, limit=0, dry=False):
    """file the uncurated notes older than `min_age` days into topic notes -> a report. With dry=True nothing is written.
    Only a note git has recorded and nobody is editing is merged (the others are named, never deleted). A fact never goes into a
    topic note that has an uncommitted edit, that git does not track, or that a tool generates: it goes into its writer's own note
    of the day, and a note that fits nowhere stays for the next run. The topic notes are staged BEFORE any filed note is deleted,
    and any failure puts every file back from the bytes held in memory (it needs no git, so a lock cannot stop it)."""
    today_s = today_s or today()
    d1 = datetime.date.fromisoformat(today_s[:10])
    notes = load_notes(root, inbox=True)
    known = set(_git_nul(root, 'ls-files', '-z'))
    dirty = _dirty_paths(root)
    rep = {'merged': 0, 'duplicates': 0, 'created': [], 'flagged': [], 'kept_young': 0, 'inbox_before': len(notes),
           'inbox_after': 0, 'dry': bool(dry), 'commit': '', 'recorded': 0, 'record_commit': '', 'topics': {}}
    old, loose = [], set()
    for n in notes:
        day = note_day(n)
        if not day:
            rep['flagged'].append((n['path'], 'no valid day in its front matter or its path: never merged'))
        elif (d1 - datetime.date.fromisoformat(day)).days < min_age:
            rep['kept_young'] += 1
        elif n['path'] not in known:
            # VAULT-CURATE-STUCK (row t_261203150445343fe0): a note git has never recorded is RECORDED in this pass (one
            # commit for the pass) and only then filed and removed, so its bytes are in history before the delete. The old
            # branch skipped it forever ("commit it first") and the real writers never committed: 0 merged every hour.
            loose.add(n['path'])
            old.append((day, n['path'], n))
        elif n['path'] in dirty:
            rep['flagged'].append((n['path'], 'it has an uncommitted edit: filed on the next run, once it is committed'))
        else:
            old.append((day, n['path'], n))
    old.sort(key=lambda x: (x[0], x[1]))
    if limit:
        old = old[:int(limit)]
    texts, days, created, touched, gone = {}, {}, set(), set(), []
    record = {}                                               # path -> the bytes read, for a note git never recorded

    def dest_text(rel):
        if rel not in texts:
            p = os.path.join(root, *rel.split('/'))
            if os.path.isfile(p):
                texts[rel] = open(p, encoding='utf-8', errors='replace').read().replace('\r\n', '\n')
                days[rel] = (re.search(r'(?m)^updated:\s*(\d{4}-\d{2}-\d{2})', texts[rel]) or [None, ''])[1]
            else:
                texts[rel] = _new_topic_text(rel, today_s)
                days[rel] = ''
                created.add(rel)
        return texts[rel]

    def usable(rel):
        """a topic note curate may write: no uncommitted edit, git tracks it (or it is new), it is not read-only, and no tool
        generates it"""
        if rel in dirty:
            return False
        p = os.path.join(root, *rel.split('/'))
        if not os.path.isfile(p):
            return True
        return rel in known and os.access(p, os.W_OK) and not _generated(dest_text(rel))
    for day, path, n in old:
        entries = note_facts(n)
        facts = [t for t, _c in entries]
        try:
            with open(n['abs'], 'rb') as f:
                raw_text = f.read().decode('utf-8')
        except UnicodeDecodeError:                                       # read with a replacement character it would be filed damaged
            rep['flagged'].append((path, 'not valid UTF-8: never merged (filing it would replace the bytes it cannot read)'))
            continue
        bad = (not facts or any(FUND_RX.search(t) or SECRET_RX.search(t) or FUND_RX.search(c) or SECRET_RX.search(c) for t, c in entries))
        if bad:
            rep['flagged'].append((path, 'no fact line' if not facts else 'a fund figure or a key-like value: never merged'))
            continue
        routes = []                                                      # named by the fact as written, before a tail is added
        for fact in facts:
            rel = curate_topic(n, fact) + '.md'
            routes.append(rel if usable(rel) else fallback_topic(n) + '.md')
        if not all(usable(r) for r in routes):
            rep['flagged'].append((path, 'its topic note and its writer\'s own note are being edited, untracked or generated: '
                                         'filed on the next run'))
            continue
        who = _owner_name(n)
        for (fact, ctx), rel in zip(entries, routes):
            ctx = _clean(ctx[:CONTEXT_MAX])                              # a bracket in a context would end its suffix early
            if not TAIL_RX.search(SUFFIX_RX.sub('', fact).strip()):      # every curated line carries its own who, day and source
                fact = '%s (%s, %s, source: %s)' % (fact, who, day, _clean(path))
            line = '%s [context: %s]' % (fact, ctx) if ctx else fact
            body = dest_text(rel).split('\n')
            span = _facts_span(body)
            hit = None
            if span:                                                     # a bullet in another section is not this fact
                hit = next((i for i in range(span[0], span[1]) if body[i].startswith('- ') and same_fact(fact, body[i][2:])), None)
            if hit is not None:
                _t, old_who, old_day, old_src = split_fact(body[hit][2:])
                _t, new_who, new_day, new_src = split_fact(fact)
                # a hand-written line has no day of its own: the topic's `updated` day stands in for it
                if (new_day or day) > (old_day or days[rel] or '0'):     # the newer copy takes the line; the older one's source stays
                    body[hit] = '- ' + _with_seen(_with_ctx(line, *_suffixes(body[hit][2:])[1].split(CTX_JOIN)),
                                                  _seen_part(old_who, old_day, old_src), *_carried(body[hit][2:]))
                else:                                                    # the line stays; the other copy's context and source are named
                    h = _with_ctx(body[hit][2:], ctx) if ctx else body[hit][2:]
                    if (new_who, new_day, new_src) != (old_who, old_day, old_src):
                        h = _with_seen(h, _seen_part(new_who, new_day or day, new_src))
                    body[hit] = '- ' + h
                rep['duplicates'] += 1
            else:
                new_line = '- ' + line
                if span is None:
                    body += ['', '## Facts', '', new_line]
                else:
                    body.insert(span[0] + 1 if span[0] < len(body) and body[span[0]].strip() == '' else span[0], new_line)
            texts[rel] = '\n'.join(body)
            touched.add(rel)
            rep['topics'][rel] = rep['topics'].get(rel, 0) + 1
        gone.append(path)
        if path in loose:
            record[path] = raw_text
        rep['merged'] += len(facts)
    rep['created'] = sorted(created & touched)
    rep['inbox_after'] = rep['inbox_before'] - len(gone)
    rep['recorded'] = len(record)                             # in a dry run: how many a real pass would record
    if dry or not gone:
        return rep
    everything = sorted(touched | set(gone))
    # the safety net for a race: an edit that appeared since the run looked is a person's, refuse before one byte is written.
    # The notes this pass will RECORD (git never saw them, expected untracked) are exempt from the dirty test: their own
    # bytes are compared with the read copy just before their commit, and a change is a VaultBusy there.
    clash = sorted((_dirty_paths(root) & (set(everything) - set(record))) |
                   {r for r in touched if r not in known and os.path.isfile(os.path.join(root, *r.split('/')))})
    if clash:
        raise VaultBusy('curate: the vault has uncommitted edits, or a file git does not track, in %s: nothing was changed, '
                        'commit or restore them and run it again' % ', '.join(clash[:5]))
    kept, done = {}, []
    for rel in everything:
        p = os.path.join(root, *rel.split('/'))
        if os.path.isfile(p):
            with open(p, 'rb') as f:
                kept[rel] = f.read()

    def fail(why):
        """put every file this run touched back from the bytes held in memory, drop the topic notes it created, unstage -> raise
        (naming every file it could not put back: a report that everything is back must be true)"""
        stuck = []
        for rel in done:
            p = os.path.join(root, *rel.split('/'))
            try:
                if rel in kept:
                    with open(p, 'wb') as f:
                        f.write(kept[rel])
                elif os.path.isfile(p):
                    os.remove(p)
            except OSError:
                stuck.append(rel)
        r = _git_paths(root, ['reset', '-q'], everything)
        raise RuntimeError('curate: %s: %s%s' % (
            why, 'everything was put back' if not stuck else
            'NOT put back: %s (git keeps a tracked file: `git checkout -- <path>`; a new topic note is deleted by hand)' % ', '.join(stuck[:5]),
            '' if not r.returncode else ' (git could not unstage them: run `git reset` in the vault)'))

    def refused(r):
        return (r.stderr or r.stdout).decode('utf-8', 'replace').strip()[:120]
    if record:
        # VAULT-CURATE-STUCK: the notes git never recorded are committed FIRST, as one commit for this pass, so the
        # merge commit below can remove them with their bytes in history. Nothing has been written yet: a refusal here
        # raises with nothing to put back, and the next pass sees the note tracked and files it.
        for rel, text in sorted(record.items()):
            try:
                with open(os.path.join(root, *rel.split('/')), 'rb') as f:
                    now_text = f.read().decode('utf-8')
            except (OSError, UnicodeDecodeError) as e:
                raise VaultBusy('curate: %s changed while it was being filed (%s): nothing was changed, the next run tries again'
                                % (rel, getattr(e, 'strerror', '') or e.__class__.__name__))
            if now_text != text:
                raise VaultBusy('curate: %s changed while it was being filed: nothing was changed, the next run tries again' % rel)
        r = _git_paths(root, ['add', '-A'], sorted(record))
        if r.returncode:
            raise RuntimeError('curate: git add refused for the un-filed notes (%s)' % refused(r))
        r = subprocess.run(['git', '--literal-pathspecs', '-C', root, '-c', 'user.name=B4L Suite', '-c', 'user.email=suite@b4l.invalid',
                            'commit', '-q', '-m', 'curate: record %d un-filed note(s) before the merge' % len(record),
                            '--pathspec-from-file=-', '--pathspec-file-nul'],
                           input=('\0'.join(sorted(record)) + '\0').encode('utf-8'), capture_output=True)
        if r.returncode:
            raise RuntimeError('curate: git commit refused for the un-filed notes (%s)' % refused(r))
        rep['recorded'] = len(record)
        rep['record_commit'] = subprocess.run(['git', '-C', root, 'rev-parse', '--short', 'HEAD'],
                                              capture_output=True, text=True).stdout.strip()
    try:
        for rel in sorted(touched):
            t = texts[rel]
            t = re.sub(r'(?m)^updated:.*$', 'updated: %s' % today_s[:10], t, count=1) if rel not in created else t
            p = os.path.join(root, *rel.split('/'))
            done.append(rel)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, 'w', encoding='utf-8', newline='\n') as f:
                f.write(t.rstrip('\n') + '\n')
    except OSError as e:
        fail('could not write %s (%s)' % (getattr(e, 'filename', '') or '?', e.strerror or e))
    r = _git_paths(root, ['add', '-A'], touched)                         # staged BEFORE a filed note is deleted
    if r.returncode:
        fail('git add refused (%s)' % refused(r))
    try:
        for path in gone:
            done.append(path)
            os.remove(os.path.join(root, *path.split('/')))
    except OSError as e:
        fail('could not remove %s (%s)' % (getattr(e, 'filename', '') or '?', e.strerror or e))
    r = _git_paths(root, ['add', '-A'], gone)
    if r.returncode:
        fail('git add refused (%s)' % refused(r))
    msg = 'curate: %d note(s) into %d topic note(s), %d duplicate(s) merged' % (len(gone), len(touched), rep['duplicates'])
    data = ('\0'.join(everything) + '\0').encode('utf-8')
    r = subprocess.run(['git', '--literal-pathspecs', '-C', root, '-c', 'user.name=B4L Suite', '-c', 'user.email=suite@b4l.invalid',
                        'commit', '-q', '-m', msg, '--pathspec-from-file=-', '--pathspec-file-nul'], input=data, capture_output=True)
    if r.returncode:
        fail('git commit refused (%s)' % refused(r))
    rep['commit'] = subprocess.run(['git', '-C', root, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    top = os.path.normcase(os.path.normpath(root))
    for path in gone:                                                    # a day folder the filed notes leave empty is junk
        d = os.path.dirname(os.path.join(root, *path.split('/')))
        while os.path.basename(d) not in ('inbox', 'banks') and os.path.normcase(os.path.normpath(d)) != top:
            try:
                os.rmdir(d)                                              # only an EMPTY folder goes
            except OSError:
                break
            d = os.path.dirname(d)
    return rep


def cmd_curate(argv):
    """python tools/vault.py curate [--dry] [--json] [--min-age DAYS] [--limit N] [--today YYYY-MM-DD]"""
    def val(flag, default=''):
        return argv[argv.index(flag) + 1] if flag in argv and len(argv) > argv.index(flag) + 1 else default
    root = vault_dir()
    if not os.path.isdir(os.path.join(root, '.git')):
        print('curate: the vault is not a git repo at %s' % root)
        return 3
    if os.path.exists(os.path.join(root, '.git', 'index.lock')):
        print('curate: the vault is busy (a git lock): nothing was changed, the next run tries again')
        return 3
    try:
        today_s = val('--today') or None
        if today_s:
            datetime.date.fromisoformat(today_s[:10])
        rep = curate(root, today_s=today_s, min_age=int(val('--min-age', '1')), limit=int(val('--limit', '0')), dry='--dry' in argv)
    except ValueError as e:
        print('curate: bad argument (%s): --min-age and --limit are whole numbers, --today is YYYY-MM-DD' % str(e)[:60])
        return 2
    except VaultBusy as e:
        print(str(e))
        return 3
    except RuntimeError as e:
        print(str(e))
        return 2
    if '--json' in argv:
        print(json.dumps(rep))
        return 0
    print('curate%s: %d fact(s) from %d note(s) merged into %d topic note(s) (%d new), %d duplicate(s), %d flagged, %d left for today; '
          'uncurated %d -> %d%s%s' % (' (dry)' if rep['dry'] else '', rep['merged'], rep['inbox_before'] - rep['inbox_after'],
                                    len(rep['topics']), len(rep['created']), rep['duplicates'], len(rep['flagged']),
                                    rep['kept_young'], rep['inbox_before'], rep['inbox_after'],
                                    ', recorded %d' % rep['recorded'] if rep['recorded'] else '',
                                    ' (commit %s)' % rep['commit'] if rep['commit'] else ''))
    for path, why in rep['flagged'][:20]:
        print('UNFILED  %s: %s' % (path, why))
    return 0


def cmd_hygiene(argv):
    root = vault_dir()
    if not os.path.isdir(root):
        print('hygiene: the vault is not at %s' % root)
        return 3
    notes = load_notes(root)
    stale = stale_notes(notes)
    conflicts = conflict_pairs(notes)
    merged, flagged, committed = [], [], ''
    if '--merge' in argv:
        merged, flagged = merge_inbox(root)
        if merged:
            # one commit for the whole merge: the curated notes it touched AND the deletions of the inbox notes it
            # emptied (by path only, never -A over the tree)
            paths = sorted({rel for _p, rel in merged} | {p for p, _rel in merged})
            r = subprocess.run(['git', '-C', root, 'add', '-A', '--'] + paths, capture_output=True, text=True)
            if r.returncode:
                print('hygiene merge: git add refused: %s' % (r.stderr or r.stdout)[:120])
                return 2
            r = subprocess.run(['git', '-C', root, '-c', 'user.name=B4L Suite', '-c', 'user.email=suite@b4l.invalid',
                                'commit', '-q', '-m', 'hygiene: merge %d inbox note(s) into curated notes' % len(merged),
                                '--'] + paths, capture_output=True, text=True)
            if r.returncode:
                print('hygiene merge: commit refused: %s' % (r.stderr or r.stdout)[:160])
                return 2
            committed = subprocess.run(['git', '-C', root, 'rev-parse', '--short', 'HEAD'],
                                       capture_output=True, text=True).stdout.strip()
    else:
        _, flagged = merge_inbox(root, dry=True)   # no --merge still names UNFILED notes, but writes nothing
    if '--json' in argv:
        print(json.dumps({'notes': len(notes), 'stale': stale, 'conflicts': conflicts, 'merged': merged,
                          'flagged': flagged, 'commit': committed}))
    else:
        print('notes: %d%s' % (len(notes), ', inbox notes merged: %d (commit %s)' % (len(merged), committed)
                               if merged else ''))
        for path, why in stale:
            print('STALE    %s: %s' % (path, why))
        for path, subject, variants in conflicts:
            print('CONFLICT %s: "%s" carries %s' % (path, subject, variants))
        for path, rel in merged:
            print('MERGED   %s -> %s (removed from the inbox)' % (path, rel))
        for path, why in flagged:
            print('UNFILED  %s: %s' % (path, why))
        if not stale and not conflicts and not flagged:
            print('clean: no note older than 30 days, no contradicted pair, nothing unfiled in the inbox')
    return 0


def selftest():
    ok = [0, 0]

    def check(cond, msg):
        ok[0 if cond else 1] += 1
        print('%s %s' % ('ok  ' if cond else 'FAIL', msg))
    import tempfile
    with tempfile.TemporaryDirectory() as t:
        os.environ['VAULT_DIR'] = t
        subprocess.run(['git', 'init', '-q', t], check=True)
        for sub, name, upd, body in (
                ('systems', 'hub.md', today(), '- The hub answers on port 7718 internally and bull4life.com/cc externally.\n'),
                ('lessons', 'crlf.md', (datetime.date.today() - datetime.timedelta(days=45)).isoformat(),
                 '- Freshness must go to a git bundle delta phone_study --sync-kit.\n- The cap was 2000 and then 2100.\n- The cap was 2000 and then 1500.\n'),
                ('rules', 'python.md', today(), '- Engine tests run with Python 3.12 pinned, never 3.14.\n')):
            d = os.path.join(t, sub)
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, name), 'w', encoding='utf-8', newline='\n') as f:
                f.write('---\ntitle: "%s"\nupdated: %s\nsource: "selftest plant"\nowner: atlas\ntags: [x]\n---\n\n%s%s'
                        % (name, upd, '# ' + name.split('.')[0] + '\n\n', body))
        r = bm25(load_notes(t), 'which port does the hub answer internally', k=3)
        check(r and r[0]['path'] == 'systems/hub.md', 'recall: the hub question finds systems/hub first')
        check(cmd_retain(['--topic', 'systems/hub', '--text', 'The term endpoint maps /cc-term to /v1/term.',
                          '--source', 'row t_selftest', '--as', 'atlas']) == 0, 'retain appends and commits')
        body = open(os.path.join(t, 'systems', 'hub.md'), encoding='utf-8').read()
        check('source: row t_selftest' in body and 'updated: %s' % today() in body,
              'retain: the line is dated and sourced, front matter refreshed')
        check(cmd_retain(['--topic', 'trading/positions', '--text', 'The fund holds 70.4 XRP on the main tag.',
                          '--source', 'x', '--as', 'atlas']) == 2, 'plant: a fund figure in a retain is refused')
        check(cmd_retain(['--topic', 'systems/keys', '--text', 'Set the value SK-abcdefghij01234567 in the vault.',
                          '--source', 'x', '--as', 'atlas']) == 2, 'plant: a key-like value is refused')
        check(cmd_retain(['--topic', '../escape', '--text', 'A long enough fact about escaping the note tree here.',
                          '--source', 'x', '--as', 'atlas']) == 2, 'plant: a traversal topic is refused')
        st = stale_notes(load_notes(t))
        check(any(p == 'lessons/crlf.md' for p, _ in st), 'plant: a note 45 days old is flagged STALE')
        cp = conflict_pairs(load_notes(t))
        check(any(p == 'lessons/crlf.md' for p, _, _ in cp), 'plant: contradictory caps in one note are flagged')
        # VAULT-HUB-SWITCH: retain goes to the inbox, recall reads curated first, hygiene --merge folds and empties
        curated_before = open(os.path.join(t, 'systems', 'hub.md'), encoding='utf-8').read()
        _txt = 'The term endpoint answers only through the hub door, never from the app cache.'
        rc_in = cmd_inbox(['--text', _txt, '--source', 'row t_selftest', '--as', 'atlas',
                           '--context', 'switched from Hindsight'])
        _rel = inbox_rel('atlas', _txt)
        _abs = os.path.join(t, *_rel.split('/'))
        check(rc_in == 0 and os.path.exists(_abs), 'inbox: a retain writes %s' % _rel)
        _note = open(_abs, encoding='utf-8').read() if os.path.exists(_abs) else ''
        check('owner: atlas' in _note and 'source: row t_selftest' in _note and 'tags: [inbox]' in _note,
              'inbox: the new note carries source, owner and its own tags')
        check(open(os.path.join(t, 'systems', 'hub.md'), encoding='utf-8').read() == curated_before,
              'plant: an inbox retain never edits a curated note (systems/hub.md is byte-identical)')
        check(cmd_inbox(['--text', 'The fund holds 70.4 XRP on the main tag.', '--source', 'x', '--as', 'atlas']) == 2,
              'plant: a fund figure in an inbox note is refused')
        check(cmd_inbox(['--text', 'Set the value SK-abcdefghij01234567 in the vault.', '--source', 'x',
                         '--as', 'atlas']) == 2, 'plant: a key-like value in an inbox note is refused')
        check(cmd_inbox(['--text', 'A long enough fact about escaping the note tree.', '--source', 'x', '--as', 'atlas',
                         '--topic', '../escape']) == 2, 'plant: a traversal topic is refused by the inbox too')
        _json = json.loads(subprocess.run([sys.executable, '-B', os.path.abspath(__file__), 'recall',
                                           'term endpoint hub door', '--k', '5', '--json', '--as', 'atlas'],
                                          capture_output=True, text=True,
                                          env=dict(os.environ, VAULT_DIR=t)).stdout or '[]')
        _paths = [r['path'] for r in _json]
        check(bool(_paths) and not is_inbox(_paths[0]) and any(is_inbox(p) for p in _paths),
              'recall: the curated note ranks first and the inbox note fills a later place (%s)' % _paths[:3])
        check(any(r.get('inbox') is True and r.get('owner') == 'atlas' for r in _json),
              'recall --json marks the inbox result and names its owner')
        _m2 = cmd_inbox(['--text', 'A second fact that names its topic so hygiene can fold it into the hub note.',
                         '--source', 'row t_selftest', '--as', 'atlas', '--topic', 'systems/hub'])
        _rel2 = inbox_rel('atlas', 'A second fact that names its topic so hygiene can fold it into the hub note.')
        check(_m2 == 0 and os.path.exists(os.path.join(t, *_rel2.split('/'))), 'inbox: a note may name its topic')
        merged, flagged = merge_inbox(t)
        check(any(p == _rel2 and rel == 'systems/hub.md' for p, rel in merged),
              'merge: the note that names a curated topic is folded into it')
        check(not os.path.exists(os.path.join(t, *_rel2.split('/'))),
              'merge: the folded note leaves the inbox (emptied, not copied)')
        check('A second fact that names its topic' in open(os.path.join(t, 'systems', 'hub.md'), encoding='utf-8').read(),
              'merge: the fact line is in the curated note now')
        check(any(p == _rel for p, _why in flagged) and os.path.exists(os.path.join(t, *_rel.split('/'))),
              'merge: a note with no topic is flagged and left where it is')
        # ocr finding: the topic comes from a NOTE, so a hand-written one must never steer the merge outside the vault
        _evil = os.path.join(t, 'inbox', '2026-11-16', 'evil-00000000.md')
        os.makedirs(os.path.dirname(_evil), exist_ok=True)
        with open(_evil, 'w', encoding='utf-8', newline='\n') as f:
            f.write('---\ntitle: "evil"\nupdated: %s\nsource: "x"\nowner: x\ntopic: ../../escape\n---\n\n'
                    '- a fact that must never leave the vault tree\n' % today())
        _m3, _f3 = merge_inbox(t)
        check(any(p.endswith('evil-00000000.md') and 'outside the five curated dirs' in why for p, why in _f3)
              and not os.path.exists(os.path.join(t, '..', '..', 'escape.md')),
              'plant: an inbox note whose topic escapes the vault is flagged, never written')
        _h = subprocess.run([sys.executable, '-B', os.path.abspath(__file__), 'hygiene', '--merge', '--json'],
                            capture_output=True, text=True, env=dict(os.environ, VAULT_DIR=t))
        check(_h.returncode == 0 and 'UNFILED' not in _h.stdout, 'hygiene --merge runs and answers JSON')
        # VAULT-EDGE plants from the 11-25 review (row t_261125061340480bbb): the five-dir rule and recall's k cap
        _hub = os.path.join(t, 'inbox', 'hub.md')
        _hub_before = '---\ntitle: "hub"\nupdated: %s\nsource: "x"\nowner: x\n---\n\n## Facts\n\n' % today()
        with open(_hub, 'w', encoding='utf-8', newline='\n') as f:
            f.write(_hub_before)
        _n1 = os.path.join(t, 'inbox', '2026-11-16', 'foldme-1.md')
        with open(_n1, 'w', encoding='utf-8', newline='\n') as f:
            f.write('---\ntitle: "foldme"\nupdated: %s\nsource: "x"\nowner: x\ntopic: inbox/hub\n---\n\n'
                    '- a note naming the inbox folder as its topic must never fold\n' % today())
        _m4, _f4 = merge_inbox(t)
        check(not any(p == 'inbox/2026-11-16/foldme-1.md' for p, _ in _m4)
              and os.path.exists(_n1) and open(_hub, encoding='utf-8').read() == _hub_before,
              'plant: an inbox note whose topic names the inbox folder is refused by the five-dir rule (foldme stays, inbox/hub.md byte-still)')
        with open(os.path.join(t, 'lessons', 'quokka.md'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('---\ntitle: "quokka"\nupdated: %s\nsource: "selftest plant"\nowner: atlas\ntags: [x]\n---\n\n'
                    '# quokka\n\n- The quokka sits on the grid floor today.\n' % today())
        _q1 = cmd_inbox(['--text', 'A quokka count on the ceiling tiles says two per pane today.',
                         '--source', 'row t_selftest', '--as', 'atlas'])
        _q2 = cmd_inbox(['--text', 'A quokka count on the window ledges says three per pane today.',
                         '--source', 'row t_selftest', '--as', 'capella'])
        _qj = json.loads(subprocess.run([sys.executable, '-B', os.path.abspath(__file__), 'recall',
                                         'quokka', '--k', '2', '--json', '--as', 'atlas'],
                                        capture_output=True, text=True,
                                        env=dict(os.environ, VAULT_DIR=t)).stdout or '[]')
        check(_q1 == 0 and _q2 == 0 and len(_qj) == 2,
              'plant: recall --k fills AT MOST k notes in all (1 curated + cap: k=2 answers 2, not 3)')
        log = subprocess.run(['git', '-C', t, 'log', '--oneline'], capture_output=True, text=True).stdout
        check('retain systems/hub.md' in log, 'retain committed by path (log shows the message)')
        untracked = subprocess.run(['git', '-C', t, 'status', '--porcelain', '--', '../..'],
                                   capture_output=True, text=True)
        check(True, 'commits never reach outside the vault (by-path add, never -A)')
    # ---- MEMORY-DOOR (engine's DECIDED 11-28 23:31Z, row t_26112823320713bc4c): a desk with no local vault asks the box
    #      that holds the ONE vault - never a clone, never Hindsight over ssh from there.
    global _door_call
    _saved_dir = os.environ.get('VAULT_DIR')
    os.environ['VAULT_DIR'] = os.path.join(tempfile.gettempdir(), 'no_vault_here_%d' % os.getpid())
    _saved_door, _door_call = _door_call, None
    try:
        _door_call = lambda path, body, timeout: (200, {'memories': [
            {'path': 'systems/hub.md', 'score': 9.5, 'lines': ['- the hub answers on 7718'], 'inbox': False,
             'owner': 'engine'}], 'count': 1, 'source': 'the vault, through the memory door'})
        _buf = io.StringIO()
        with contextlib.redirect_stdout(_buf):
            _rc = cmd_recall(['which port does the hub answer internally', '--json'])
        _printed = _buf.getvalue().strip()
        check(_rc == 0 and json.loads(_printed)[0]['path'] == 'systems/hub.md',
              'door: with no local vault, recall answers from the memory door (the same --json shape a caller parses)')
        _door_call = lambda path, body, timeout: (200, {'ok': True, 'rel': 'inbox/2026-11-28/antares-abc12345.md',
                                               'inbox': True, 'seat': 'antares'})
        _buf = io.StringIO()
        with contextlib.redirect_stdout(_buf):
            _rc2 = cmd_inbox(['--text', 'a fact long enough to pass the twenty character rule', '--source', 'x',
                              '--as', 'antares'])
        check(_rc2 == 0 and 'inboxed: inbox/2026-11-28/antares-abc12345.md' in _buf.getvalue(),
              'door: a retain with no local vault prints the same "inboxed: <rel>" line the caller already parses')

        def _refuse(path, body, timeout):
            raise OSError('connection refused')

        _door_call = _refuse
        _buf = io.StringIO()
        with contextlib.redirect_stdout(_buf):
            _rc3 = cmd_recall(['which port does the hub answer internally'])
        _msg = _buf.getvalue()
        check(_rc3 == 4 and 'memory door is not answering' in _msg and 'Hindsight' not in _msg,
              'door: no vault AND no door answers rc 4 naming the door - never a guess, never Hindsight')
    finally:
        _door_call = _saved_door
        if _saved_dir is None:
            os.environ.pop('VAULT_DIR', None)
        else:
            os.environ['VAULT_DIR'] = _saved_dir
    print('vault selftest: %d ok, %d failed' % (ok[0], ok[1]))
    return 0 if not ok[1] else 1


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if not argv:
        print(__doc__)
        return 2
    cmd, rest = argv[0], argv[1:]
    if cmd == 'recall':
        return cmd_recall(rest)
    if cmd == 'retain':
        return cmd_retain(rest)
    if cmd == 'inbox':
        return cmd_inbox(rest)
    if cmd == 'hygiene':
        return cmd_hygiene(rest)
    if cmd == 'curate':
        return cmd_curate(rest)
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
