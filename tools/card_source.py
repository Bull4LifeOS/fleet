"""card_source: what a code card carries besides its one function (phone study 12-08, the Cards and Judge parts).

REUSE-CHECKED: judge_audit_cards, review_diff_cards, codex_confirm_cards (each builds ONE card and shares nothing of this),
card_source2 (unrelated: mutant cards); this module is the one shared piece the three card tools import.

A card used to carry ONE cut-short function, so a seat could not see who calls it or what it calls, and 73 % of the judge-audit
answers said NONE. Now a code card carries
  S1  the function (or the diff / the source text) as before,
  S2  up to 3 call sites (about 25 lines around each, from git grep -n -w <name> in the engine repo),
  S3  the bodies of up to 3 repo-defined functions it calls,
  a COMMIT line (the engine repo head the code was read from), the judge's real quote rule, and a request for a FULL answer.
A QUOTE line may come from S1, S2 or S3. A line the seat read elsewhere goes as 'SEEN: file:line | the exact line': the judge
ignores it. The whole brief stays under BRIEF_MAX characters (the phone app reads far more than the old 12,000 belief).
Every builder here is fail-soft: a git error gives an empty extra, never a raise (the card then goes with S1 only).
Also: file_lock + update_state, the one writer of a JSON state file under one lock."""
import ast
import bisect
import os
from array import array
import re
import subprocess
import threading
import time
import uuid
from contextlib import contextmanager

BRIEF_MAX = 45000
QUOTE_RULE = '8 or more words, OR 40 or more characters AND 4 or more words'
SHA_TOKEN = '@@SHA@@'
COMMIT_TOKEN = 'COMMIT: ' + SHA_TOKEN
FULL = ('FULL ANSWER: name the case (the input that breaks it), why it happens (which caller passes what) and the evidence lines. '
        'S2 shows up to 3 callers of the function and S3 up to 3 functions it calls; a QUOTE line may come from S1, S2 or S3. '
        'A line you read anywhere else goes as "SEEN: file:line | the exact line" and the judge ignores it.\n\n')
KEYWORDS = {'if', 'for', 'while', 'with', 'return', 'print', 'def', 'class', 'and', 'or', 'not', 'in', 'is', 'lambda', 'elif',
            'else', 'try', 'except', 'assert', 'yield', 'await', 'raise', 'import', 'from', 'del', 'super', 'self'}
import builtins as _b
BUILTINS = set(dir(_b))
CALL_RX = re.compile(r'(?<![\w.])(\w+)\s*\(')
HEADER_RX = re.compile(r'(?m)^---- SOURCE TEXT (S\d+) \([^\n]*\) ----\n')
SEEN_RX = re.compile(r'^[\s>*+\-\u2022]*(?:\d+[.)]\s*)?[*_`]*\s*SEEN\s*[*_`]*\s*:', re.I)
KEY_RX = re.compile(
    r'''(?ix)(\bsk-[A-Za-z0-9_-]{12,} | \bAKIA[0-9A-Z]{16} | \bgh[pousr]_[A-Za-z0-9]{16,} | \bxox[baprs]-[A-Za-z0-9-]{10,}
    | \bBearer\s+[A-Za-z0-9._~+/=-]{16,} | -----BEGIN\ [A-Z\ ]*PRIVATE\ KEY-----
    | (?:api[_-]?key|secret|token|passw(?:or)?d|credential)\w*\s*[:=]\s*['"][^'"\s]{8,}['"]
    | ['"][A-Za-z0-9+/_=-]{40,}['"]
    | (?:account|acct|uid|subaccount)\w*\s*[:=]\s*['"]?\d{5,})''')
END_MARK = '---- END OF SOURCES ----'
_gitdir = [None]


def gitdir():
    if _gitdir[0]:
        return _gitdir[0]
    import review_diff_cards as R
    return R.ORIGIN


def set_gitdir(path):
    """tests point the builders at a temp repo"""
    _gitdir[0] = path
    _cache.clear()
    _refs.clear()
    _greps.clear()
    _index.clear()
    close_store()


def git(gd, *args):
    try:
        p = subprocess.run(['git', '--git-dir', str(gd)] + list(args), capture_output=True, timeout=30)
        return p.stdout.decode('utf-8', 'replace') if p.returncode == 0 else ''
    except Exception:
        return ''


REF_TTL = 20.0                      # FILL-SPEED: master is resolved once per this many seconds, not once per card
_refs = {}                          # (git dir, ref) -> (monotonic time, full sha or '')
_pins = {}                          # PHONE-DRY: (git dir, ref) -> the sha a pass pinned it to (open_store .. close_store)


def full_sha(gd, ref):
    """the 40-hex sha of ref in gd, cached REF_TTL seconds (a ref that already is a sha is returned as it is); '' when unknown.
    A ref a pass pinned (open_store) answers its pinned sha until close_store: one pass reads ONE commit."""
    if re.fullmatch(r'[0-9a-f]{40}', ref or ''):
        return ref
    k, now = (str(gd), ref), time.monotonic()
    if k in _pins:
        return _pins[k]
    hit = _refs.get(k)
    if hit and now - hit[0] < REF_TTL:
        return hit[1]
    s = git(gd, 'rev-parse', ref).strip()
    s = s if re.fullmatch(r'[0-9a-f]{40}', s) else ''
    _refs[k] = (now, s)
    return s


def head_sha(gd=None, ref='master'):
    s = full_sha(gd or gitdir(), ref)
    return s[:12] if s else 'unknown'


def _repo_words():
    try:
        import review_diff_cards as R
        return R.REPO_WORDS
    except Exception:
        return ()


def finalize(text, sha):
    """put the sha where the COMMIT token is: plain when no repo word is in the text (the phone filter keeps hex only there),
    else in groups of 6 with a dash, which the filter leaves alone"""
    sha = sha or 'unknown'
    if sha != 'unknown' and any(w in text.lower() for w in _repo_words()):
        sha = '-'.join(sha[i:i + 6] for i in range(0, len(sha), 6))
    return cap(text.replace(SHA_TOKEN, sha))


def cap(text, limit=None):
    """the hard ceiling: over limit characters, whole trailing sources (S3, then S2) go first, then a plain cut"""
    limit = limit or BRIEF_MAX
    while len(text) > limit:
        ms = [m for m in HEADER_RX.finditer(text) if m.group(1) not in ('S1',)]
        if not ms:
            return text[:limit]
        text = text[:ms[-1].start()]
    return text


def decorate(head, full=True):
    """the card head: COMMIT line after the title, the real quote rule, the FULL-answer paragraph, a larger word cap"""
    nl = head.find('\n')
    head = head[:nl + 1] + COMMIT_TOKEN + '\n' + head[nl + 1:] if nl >= 0 else head + '\n' + COMMIT_TOKEN + '\n'
    head = re.sub(r'at least 8 words or 40 characters', 'at least ' + QUOTE_RULE, head)
    if full:
        for mark in ('ANSWER IN THIS FORM', 'HOW TO ANSWER'):
            i = head.find(mark)
            if i >= 0:
                head = head[:i] + FULL + head[i:]
                break
        head = re.sub(r'under (\d+) words', lambda m: 'under %d words' % (int(m.group(1)) + 100), head, count=1)
    return head


def assemble(text, extra, full=True):
    """text = a card with S1 last: decorate its head, append the extra sources after S1"""
    m = re.search(r'(?m)^---- SOURCE TEXT S1 \(', text)
    if not m:
        return decorate(text, full) + (extra or '')
    return decorate(text[:m.start()], full) + text[m.start():] + (extra or '')


def strip_seen(answer):
    return '\n'.join(ln for ln in (answer or '').split('\n') if not SEEN_RX.match(ln))


def sources_plain(brief, plain_fn=None):
    """{S1: text, S2: text, ...} of a brief, each through plain_fn (None: raw); a source ends at the next header or END_MARK"""
    out, ms = {}, list(HEADER_RX.finditer(brief or ''))
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(brief)
        body = brief[m.end():end]
        k = body.find('\n' + END_MARK)
        if k >= 0:
            body = body[:k]
        out[m.group(1)] = plain_fn(body) if plain_fn else body
    return out


# ---- git reads ----------------------------------------------------------------------------------------------------------
_cache = {}


def _pin(gd, ref):
    """the ref as the sha it points at now (so every cache below is keyed by content, never by a moving name)"""
    return full_sha(gd, ref) or ref


def show(gd, ref, path):
    ref = _pin(gd, ref)
    st = _stores.get((str(gd), ref))
    if st is not None and path in st.at:
        return st.text(path)                                     # PHONE-DRY: a slice of the pass's one read, no git
    k = (str(gd), ref, path)
    if k not in _cache:
        if len(_cache) > CACHE_MAX:
            _cache.clear()
        _cache[k] = git(gd, 'show', '%s:%s' % (ref, path))
    return _cache[k]


CACHE_MAX = 600                     # FILL-SPEED: a 90-card pass reads ~300 files; the old 200 cleared the cache mid-pass
INDEX_AFTER = 4                     # git grep runs this many times on one sha, then the pass builds the word index once
_greps = {}                         # (git dir, sha, name) -> [(path, line, text)]
_index = {}                         # (git dir, sha) -> {word: [(path, line, text)]}, or None when it could not be built
WORD_RX = re.compile(r'[A-Za-z0-9_]+')
IDENT_RX = re.compile(r'[A-Za-z_][A-Za-z0-9_]*\Z')


class WordIndex:
    """CARD-INDEX-COMPACT (engine 12-08): word -> line ids (array of uint32), each line's path, number and text stored once.
    The tuple-per-hit dict it replaces peaked the live phone_fill pass at 1.6 GB; only identifier words are kept (grep()
    asks the index for nothing else). get(word) answers [(path, line, text)] in git grep's order, like the old dict."""
    __slots__ = ('paths', 'lpath', 'lno', 'ltext', 'words')

    def __init__(self):
        self.paths, self.lpath, self.lno, self.ltext, self.words = [], array('I'), array('I'), [], {}

    def get(self, word, default=()):
        ids = self.words.get(word)
        if ids is None:
            return default
        return [(self.paths[self.lpath[i]], self.lno[i], self.ltext[i]) for i in ids]


def _build_index(gd, sha):
    """a WordIndex of every line of every text .py file at sha, in git grep's file order (one ls-tree, one cat-file
    --batch); None when git fails. Same hits as git grep -n -w -I -e word sha -- '*.py' for an identifier word."""
    tree = git(gd, 'ls-tree', '-r', '-z', sha)
    files = []
    for ent in tree.split('\0'):
        meta, _t, path = ent.partition('\t')
        m = meta.split()
        if path.endswith('.py') and len(m) == 3 and m[1] == 'blob':
            files.append((path, m[2]))
    if not files:
        return None
    try:
        p = subprocess.run(['git', '--git-dir', str(gd), 'cat-file', '--batch'], capture_output=True, timeout=120,
                           input=''.join(b + '\n' for _p, b in files).encode())
    except Exception:
        return None
    if p.returncode != 0:
        return None
    raw, pos, idx = p.stdout, 0, WordIndex()
    words = idx.words
    for path, _b in files:
        nl = raw.find(b'\n', pos)
        head = raw[pos:nl].split()
        if nl < 0 or len(head) != 3 or head[1] != b'blob':
            return None
        size = int(head[2])
        blob, pos = raw[nl + 1:nl + 1 + size], nl + 1 + size + 1
        if b'\0' in blob[:8000]:
            continue                                             # git grep -I: a binary file has no hits
        pi = len(idx.paths)
        idx.paths.append(path)
        for n, line in enumerate(blob.decode('utf-8', 'replace').split('\n'), 1):
            ws = [w for w in set(WORD_RX.findall(line)) if not w[0].isdigit()]
            if not ws:
                continue
            li = len(idx.ltext)
            idx.lpath.append(pi)
            idx.lno.append(n)
            idx.ltext.append(line)
            for w in ws:
                a = words.get(w)
                if a is None:
                    a = words[w] = array('I')
                a.append(li)
    return idx


# ---- PHONE-DRY (engine 12-10, row t_2612031345525a339a): one pass reads ONE commit ONCE --------------------------------
# MEASURED 12-10 09:5xZ (cProfile of one phone_fill pass, the laptop at 56-70 % CPU): ONE card took 131 s. The word index
# (_build_index: every word of all 18,381 .py files, 153 MB) was built TWICE inside that card (99.5 s), because grep() re-pins
# 'master' every REF_TTL and master moved; and each git process cost 1.2-2.5 s just to start (CreateProcess: 286 s over 233
# spawns - a git show per call-site file, a rev-parse, a git grep per name). The live passes posted 3-9 cards in 160-300 s
# while 17 phone seats answer ~15 a minute, so the phones ran dry. Now a pass opens ONE BlobStore: the ref is pinned to one
# sha for the whole pass, one ls-tree and one cat-file --batch read every text .py blob (2.1 s unloaded), show() of a .py is
# a slice of that read, call_sites finds the same picks with str.find (non-test files first, then path, then line; one per
# file; it stops at n), and callee_bodies asks a def index built once. No card starts a process.
DEF_RX = re.compile(r'def[ \t]+([A-Za-z_][A-Za-z0-9_]*)')
_LEAD_RX = re.compile(r'[ \t]*(?:async[ \t]+)?\Z')
SEP = '\n\0\n'                                                # between two files: never part of a word or a line
SCAN_MAX = 200000                                             # substring hits checked one by one before a regex takes over
_stores = {}                                                  # (git dir, sha) -> BlobStore (open_store .. close_store)


_WORDCH = frozenset('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_')


def _word(ch):
    """git grep -w's word character: an ASCII letter, a digit or '_'"""
    return ch in _WORDCH


class BlobStore:
    """every text .py file of one commit, in ONE string ordered as call_sites sorts its hits (non-test first, then path)"""

    def __init__(self, files, sha='', oids=None):
        order = sorted(files, key=lambda f: (_is_test(f[0]), f[0]))
        self.sha, self.paths, self.starts, self.ends, self.at = sha, [], [], [], {}
        self.oids = dict(oids or {})                              # path -> blob id (judge_audit_cards' parse cache key)
        pos, parts = 0, []
        for path, text in order:
            self.at[path] = len(self.paths)
            self.paths.append(path)
            self.starts.append(pos)
            self.ends.append(pos + len(text))
            parts.append(text)
            pos += len(text) + len(SEP)
        self.corpus = SEP.join(parts)
        self._defs = None

    def text(self, path):
        i = self.at[path]
        return self.corpus[self.starts[i]:self.ends[i]]

    def _file(self, pos):
        return bisect.bisect_right(self.starts, pos) - 1

    def _line(self, fi, pos):
        """(line number, line start, line end) of the corpus position pos inside file fi"""
        a = self.corpus.rfind('\n', self.starts[fi], pos) + 1 or self.starts[fi]
        if a < self.starts[fi]:
            a = self.starts[fi]
        b = self.corpus.find('\n', pos, self.ends[fi])
        b = self.ends[fi] if b < 0 else b
        return self.corpus.count('\n', self.starts[fi], a) + 1, a, b

    def def_paths(self, name):
        """the files that define name (a def or async def line, methods too), in call_sites' order: grep's _is_def rows"""
        if self._defs is None:
            defs, c = {}, self.corpus
            for m in DEF_RX.finditer(c):
                i = m.start()
                if i and _word(c[i - 1]):
                    continue
                a = c.rfind('\n', 0, i) + 1
                if not _LEAD_RX.match(c, a, i):
                    continue
                fi = self._file(i)
                xs = defs.setdefault(m.group(1), [])
                if not xs or xs[-1] != fi:
                    xs.append(fi)
            self._defs = defs
        return [self.paths[i] for i in self._defs.get(name, ())]

    def first_sites(self, name, own_path=None, own_range=None, n=3):
        """[(path, line)]: the first call site of the word name in each of up to n files, exactly the hits call_sites keeps from
        git grep -n -w -I (no def line of name, no comment line, nothing inside the function's own range), in its order"""
        c, out, pos, L, k = self.corpus, [], 0, len(name), 0
        rx = None
        while len(out) < n:
            if rx is not None:
                m = rx.search(c, pos)
                i = m.start() if m else -1
            else:
                i = c.find(name, pos)
                k += 1
                if k > SCAN_MAX:                                   # a name inside many longer words: let the regex skip them
                    rx = re.compile(r'(?<![A-Za-z0-9_])%s(?![A-Za-z0-9_])' % re.escape(name))
                    continue
            if i < 0:
                break
            if (i and _word(c[i - 1])) or (i + L < len(c) and _word(c[i + L])):
                pos = i + 1
                continue
            fi = self._file(i)
            ln, a, b = self._line(fi, i)
            txt = c[a:b]
            path = self.paths[fi]
            if (_is_def(txt, name) or txt.lstrip().startswith('#')
                    or (path == own_path and own_range and own_range[0] <= ln <= own_range[1])):
                pos = b + 1
                continue
            out.append((path, ln))
            pos = self.ends[fi] + 1                                # one per file: on to the next file
        return out


def read_store(gd, sha):
    """a BlobStore of every text .py file at sha (one ls-tree, one cat-file --batch), or None when git fails"""
    tree = git(gd, 'ls-tree', '-r', '-z', sha)
    files = []
    for ent in tree.split('\0'):
        meta, _t, path = ent.partition('\t')
        m = meta.split()
        if path.endswith('.py') and len(m) == 3 and m[1] == 'blob':
            files.append((path, m[2]))
    if not files:
        return None
    try:
        p = subprocess.run(['git', '--git-dir', str(gd), 'cat-file', '--batch'], capture_output=True, timeout=180,
                           input=''.join(b + '\n' for _p, b in files).encode())
    except Exception:
        return None
    if p.returncode != 0:
        return None
    raw, pos, out = p.stdout, 0, []
    for path, _b in files:
        nl = raw.find(b'\n', pos)
        head = raw[pos:nl].split()
        if nl < 0 or len(head) != 3 or head[1] != b'blob':
            return None
        size = int(head[2])
        blob, pos = raw[nl + 1:nl + 1 + size], nl + 1 + size + 1
        if b'\0' in blob[:8000]:
            continue                                             # git grep -I: a binary file has no hits
        out.append((path, blob.decode('utf-8', 'replace')))
    p = raw = blob = None                                        # the bytes go before the one string is joined (peak RAM)
    return BlobStore(out, sha, dict(files))


def open_store(gd=None, ref='master'):
    """PHONE-DRY: pin ref to the sha it names now (every read of this pass answers that one commit) and read that commit once
    -> the BlobStore, or None (git failed: the pin still holds, the old per-card reads serve the pass)"""
    gd = gd or gitdir()
    sha = full_sha(gd, ref)
    if not sha:
        return None
    _pins[(str(gd), ref)] = sha
    k = (str(gd), sha)
    if k not in _stores:
        _stores.clear()
        st = read_store(gd, sha)
        if st is None:
            return None
        _stores[k] = st
    return _stores[k]


def close_store():
    """end of the pass: the pins and the read go (a later pass reads master again)"""
    _pins.clear()
    _stores.clear()


def store_of(gd, ref):
    """the open BlobStore for ref in gd, or None"""
    if not _stores:
        return None
    return _stores.get((str(gd), _pin(gd, ref)))


def grep(gd, ref, name):
    """[(path, line, text)] of git grep -n -w name at ref (cached per sha; after INDEX_AFTER runs one word index serves the rest)"""
    ref = _pin(gd, ref)
    k = (str(gd), ref, name)
    if k in _greps:
        return list(_greps[k])
    ik = (str(gd), ref)
    if len(ref) == 40 and IDENT_RX.match(name or '') and (ik in _index or len(_greps) >= INDEX_AFTER):
        if ik not in _index:
            _index.clear()
            _index[ik] = _build_index(gd, ref)
        if _index[ik] is not None:
            out = list(_index[ik].get(name, ()))
            if len(_greps) > CACHE_MAX:
                _greps.clear()
            _greps[k] = out
            return list(out)
    out = []
    for ln in git(gd, 'grep', '-n', '-w', '-I', '-e', name, ref, '--', '*.py').split('\n'):
        if ln.startswith(ref + ':'):
            ln = ln[len(ref) + 1:]
        p = ln.split(':', 2)
        if len(p) == 3 and p[1].isdigit():
            out.append((p[0], int(p[1]), p[2]))
    if len(_greps) > CACHE_MAX:
        _greps.clear()
    _greps[k] = out
    return list(out)


def _is_test(path):
    b = os.path.basename(path)
    return b.startswith('test_') or b.endswith('_test.py') or '/tests/' in path


def _is_def(txt, name):
    return re.match(r'\s*(async\s+)?def\s+%s\b' % re.escape(name), txt) is not None


def call_sites(gd, ref, name, own_path=None, own_range=None, n=3, ctx=12):
    """[(path, a, b, [lines])]: up to n call sites, non-test files first, one per file, never the definition or the function itself"""
    st = store_of(gd, ref)
    if st is not None and IDENT_RX.match(name or ''):
        hits = st.first_sites(name, own_path, own_range, n)     # PHONE-DRY: the same picks, from the pass's one read
    else:
        hits = []
        for path, ln, txt in grep(gd, ref, name):
            if _is_def(txt, name) or txt.lstrip().startswith('#'):
                continue
            if path == own_path and own_range and own_range[0] <= ln <= own_range[1]:
                continue
            hits.append((path, ln))
    hits.sort(key=lambda h: (_is_test(h[0]), h[0], h[1]))
    seen, out = set(), []
    for path, ln in hits:
        if path in seen:
            continue
        seen.add(path)
        lines = show(gd, ref, path).split('\n')
        a, b = max(1, ln - ctx), min(len(lines), ln + ctx)
        out.append((path, a, b, lines[a - 1:b]))
        if len(out) >= n:
            break
    return out


_defs = {}                      # text -> [(a, b, name)] of its defs in ast.walk order, or None when it does not parse
DEFS_MAX = 64


def _defs_of(text):
    """the defs of a python text, parsed ONCE per text (FILL-SPEED 12-08: the same file was parsed again for every card,
    461 parses = 83 s of a dry pass)"""
    if text in _defs:
        return _defs[text]
    try:
        res = [(nd.lineno, getattr(nd, 'end_lineno', nd.lineno), nd.name) for nd in ast.walk(ast.parse(text))
               if isinstance(nd, (ast.FunctionDef, ast.AsyncFunctionDef))]
    except Exception:
        res = None
    if len(_defs) >= DEFS_MAX:
        _defs.pop(next(iter(_defs)))
    _defs[text] = res
    return res


def _def_range(text, name, line=None):
    """(a, b, name) of the def named name in a python text (name None: any; line: the innermost one holding it), else None"""
    defs = _defs_of(text)
    if defs is None:
        return None
    best = None
    for a, b, nm in defs:
        if name is None or nm == name:
            if line is not None and not a <= line <= b:
                continue
            if best is None or (line is not None and b - a < best[1] - best[0]):
                best = (a, b, nm)
            if line is None and best:
                break
    return best


def callee_bodies(gd, ref, code, own_name, own_path=None, n=3, cap=60):
    """[(path, a, b, [lines])]: bodies of up to n repo-defined functions the code calls (same file first)"""
    names, seen = [], set()
    for nm in CALL_RX.findall(code or ''):
        if nm in KEYWORDS or nm in BUILTINS or nm == own_name or nm in seen or len(nm) < 3:
            continue
        seen.add(nm)
        names.append(nm)
    out, tries = [], 0
    st = store_of(gd, ref)
    own_text = show(gd, ref, own_path) if own_path else ''
    for nm in names:
        if len(out) >= n or tries >= 12:
            break
        tries += 1
        r = _def_range(own_text, nm) if own_text else None
        path, text = own_path, own_text
        if not r:
            if st is not None and IDENT_RX.match(nm):
                found = st.def_paths(nm)                         # PHONE-DRY: the def index, built once a pass
            else:
                found = [p for p, _l, t in grep(gd, ref, nm) if _is_def(t, nm)]
            found = [p for p in found if not _is_test(p)] or found
            if not found:
                continue
            path = found[0]
            text = show(gd, ref, path)
            r = _def_range(text, nm)
        if not r:
            continue
        lines = text.split('\n')
        a, b = r[0], min(r[1], r[0] + cap - 1)
        out.append((path, a, b, lines[a - 1:b]))
    return out


def _block(kind, name, items, plus):
    pre = '+' if plus else ''
    return ''.join('=== FILE %s %s %s lines %d-%d ===\n%s\n' % (
        path, kind, name, a, b, '\n'.join(pre + l for l in lines)) for path, a, b, lines in items)


def fit(name, sites, callees, plus, room):
    """the S2 and S3 text, whole blocks only, inside room characters"""
    out = ''
    for tag, title, items, kind in (('S2', 'call sites of %s' % name, sites, 'call site of'),
                                    ('S3', 'functions %s calls' % name, callees, 'function called by')):
        keep = []
        for it in items:
            if KEY_RX.search('\n'.join(it[3])):
                continue                                  # a key-shaped line never reaches a free model
            if len(out) + len(_block(kind, name, keep + [it], plus)) + 120 <= room:
                keep.append(it)
        if keep:
            out += '---- SOURCE TEXT %s (%s) ----\n%s' % (tag, title, _block(kind, name, keep, plus))
    return out


PIN_HOLD_S = 600                    # a branch name keeps the commit it had for this long (one fill pass and more)
_held = {}                          # (git dir, ref) -> (when, sha)


def held_sha(gd, ref):
    """head_sha, held: every cache below is per commit, and a master that moved every 80 s (12-10) rebuilt the word index,
    20-65 s over 2.6 million lines, for nearly every card - 129 of a 215 s fill pass"""
    k = (str(gd), ref)
    got = _held.get(k)
    if got and time.monotonic() - got[0] < PIN_HOLD_S:
        return got[1]
    sha = head_sha(gd, ref)
    if sha != 'unknown':
        _held[k] = (time.monotonic(), sha)
    return sha


def _build(name, path, rng, code, ref, plus, room):
    gd = gitdir()
    sha = held_sha(gd, ref)
    if sha == 'unknown' or not name:
        return sha, ''
    try:
        # the held commit, not the branch name: every grep and show below reads the commit the card names, so one index serves a pass
        return sha, fit(name, call_sites(gd, sha, name, path, rng), callee_bodies(gd, sha, code, name, path), plus, room)
    except Exception:
        return sha, ''


def for_function(path, name, a, b, code, room, ref='master'):
    """judge-audit: (sha, extra) for the function name at path lines a-b; code is its text without the plus"""
    return _build(name, path, (a, b), code, ref, True, room)


def for_diff(src, room, ref='master'):
    """review / refute: a diff text with + lines; the name is the first function the diff defines"""
    names = re.findall(r'(?m)^\+\s*(?:async\s+)?def\s+(\w+)\s*\(', src or '')
    if not names:
        return head_sha(gitdir(), ref), ''
    code = '\n'.join(l[1:] for l in src.split('\n') if l.startswith('+') and not l.startswith('+++'))
    return _build(names[0], None, None, code, ref, True, room)


def for_source(path, line, src, sha_judged, room):
    """codex-confirm: raw text; the function enclosing line in path at the judged sha (else master)"""
    gd = gitdir()
    ref = 'master'
    if sha_judged and git(gd, 'cat-file', '-t', sha_judged).strip() == 'commit':
        ref = sha_judged
    text = show(gd, ref, path) if path else ''
    r = _def_range(text, None, line) if text else None
    if not r:
        return head_sha(gd, ref), ''
    return _build(r[2], path, (r[0], r[1]), src, ref, False, room)


def room_for(head, src):
    return max(0, BRIEF_MAX - len(head) - len(src) - 600)


# ---- one writer of a json state, under one lock ------------------------------------------------------------------------
_HELD = threading.local()
_TOKENS = set()       # LOCK-LEAK (engine 12-10): the lock tokens this process holds now, on every thread


def _alive(pid):
    """is process pid running (pure read; never signals it)"""
    try:
        pid = int(pid)
    except (TypeError, ValueError):
        return True                                             # unreadable owner: not proof of a crash
    if pid <= 0:
        return True
    if os.name == 'nt':
        try:
            import ctypes
            h = ctypes.windll.kernel32.OpenProcess(0x1000, False, pid)      # PROCESS_QUERY_LIMITED_INFORMATION
            if not h:
                return ctypes.windll.kernel32.GetLastError() == 5          # access denied: it exists
            ctypes.windll.kernel32.CloseHandle(h)
            return True
        except Exception:                                       # noqa: BLE001
            return True
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except OSError:
        return True


def _owner(lk):
    try:
        with open(lk, 'r') as f:
            return f.read().strip()
    except OSError:
        return ''


def _drop(lk, tries=40):
    """remove a lock file. LOCK-LEAK (engine 12-10, measured on phone_fill pid 50684, 11:43-11:55Z): Windows refuses to delete
    a file another process has open (WinError 32), and a writer's _owner() read holds it open for an instant; the one failed
    remove left the pass's own lock behind, and every later take in that process waited its full 120 s (5 takes, 11 min,
    the phones dry). A refusal is tried again for up to 2 s."""
    for _i in range(tries):
        try:
            os.remove(lk)
            return True
        except FileNotFoundError:
            return True
        except PermissionError:
            time.sleep(0.05)
        except OSError:
            return False
    return False


@contextmanager
def file_lock(path, wait=120, stale=1800):
    """O_EXCL lock file beside path, holding the owner's pid and a token. Waits up to wait seconds. A lock whose owner process
    is gone is a crashed writer's and is broken at once; one older than stale seconds is broken too (the rename is atomic, so
    one breaker wins). Re-entrant in one thread (a nested take never waits on itself). A lock that cannot be taken in time is
    never an error: the writer goes on unlocked (the work is never held, only ordered). Only the owner's own token is removed.
    LOCK-LEAK: a lock that names this process with a token no take of it holds now was left behind by this process (a remove
    Windows refused): it is broken at once, as a dead owner's is."""
    held = getattr(_HELD, 'paths', None)
    if held is None:
        held = _HELD.paths = set()
    if path in held:
        yield True
        return
    lk, tok, fd = path + '.lock', '%d:%s' % (os.getpid(), uuid.uuid4().hex), None
    t0 = time.time()
    _TOKENS.add(tok)                  # before the take: another thread never reads this token as a leftover
    while True:
        try:
            fd = os.open(lk, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, tok.encode())
            break
        except FileExistsError:
            try:
                own = _owner(lk)
                pid = own.split(':', 1)[0]
                dead = bool(own) and not _alive(pid)
                left = bool(own) and pid == str(os.getpid()) and own not in _TOKENS
                if dead or left or time.time() - os.path.getmtime(lk) > stale:
                    gone = '%s.broken.%d.%s' % (lk, os.getpid(), uuid.uuid4().hex[:6])
                    os.rename(lk, gone)
                    try:
                        os.remove(gone)
                    except OSError:
                        pass
                    continue
            except OSError:
                pass
            if time.time() - t0 > wait:
                break
            time.sleep(0.05)
        except OSError:
            break
    if fd is not None:
        held.add(path)
    else:
        _TOKENS.discard(tok)
    try:
        yield fd is not None
    finally:
        if fd is not None:
            held.discard(path)
            try:
                os.close(fd)
            except OSError:
                pass
            try:
                if _owner(lk) == tok:
                    _drop(lk)
            except OSError:
                pass
            _TOKENS.discard(tok)


def update_state(path, mutate, load, save):
    """read, mutate, save under one lock; load(path) -> state, save(state, path); returns what mutate returns"""
    with file_lock(path):
        st = load(path)
        out = mutate(st)
        save(st, path)
        return out
