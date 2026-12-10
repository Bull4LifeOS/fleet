#!/usr/bin/env python3
"""project_cards.py - cover cards for the project room, from the engine's own untested files (engine, 2026-11-02).

11-02 07:2xZ: card_refill found no unused topic, the research pools were all queued, and 13 of 35 seats sat idle. The project
room is the one room whose answers land as code (64 test files so far, tools/project_land.py), and the engine has hundreds
of files no test imports. So when the queue runs short, each such file becomes one card: MODE cover, TARGET the file,
COVER 60, CMD its new test. A target is taken once (state file), and only from the commit the agents' snapshot was cut from,
so the file the card names is the file in their tree.

Order: tools/ before studies/, then the files most other files import (a test there guards the most), then the shorter ones.

    python tools/project_cards.py add N [--board t_...] [--dry]     queue N cover cards in the project room
    python tools/project_cards.py list [N]                         the next N targets, without queueing
    python tools/project_cards.py --selftest
"""
import contextlib
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fleet_kept import KEPT  # noqa: E402 (the one list of kept runners; 11-03: cards went to 0,1,2 only and runners 3-9 starved)

NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.expanduser('~/B4L/agents/engine/project_cards_state.json')
LANDED = os.path.expanduser('~/B4L/agents/engine/project_landed.json')
SNAP_FILE = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'project_snap.json')     # project_snap_publish.py writes it
SNAP_COMMIT = 'afb7fce0'                 # the commit project_snap_publish.py cut the agents' tree from (11-02, 1123 files)
MIN_LINES, MAX_LINES = 60, 900
COVER = 60
BOARD = 't_26110203335733f495'           # [D8] PROJECT ROOM
CHUNK = 256                              # ids one maker may take in one call (the biggest pass queued 150): a call takes a whole block
LOCK_WAIT = 60.0                         # seconds a maker waits for the state lock before it gives up, out loud
LOCK_STALE = 30.0                        # a lock file older than this is a killed process's: broken aside, never trusted


def snap_commit():
    try:
        return json.load(open(SNAP_FILE, encoding='utf-8')).get('commit') or SNAP_COMMIT
    except (OSError, ValueError):
        return SNAP_COMMIT


def snap_files(commit):
    """{path: text} of the .py files under tools/ and studies/ at the snapshot's commit"""
    r = subprocess.run(['git', '-C', ROOT, 'ls-tree', '-r', '--name-only', commit, '--', 'tools', 'studies'], capture_output=True, text=True, encoding='utf-8', errors='replace', **NOWIN)
    paths = [p for p in (r.stdout or '').split() if p.endswith('.py') and p.count('/') == 1]
    # one git process for every file (one `git show` each took a minute for about 1,000 files)
    b = subprocess.run(['git', '-C', ROOT, 'cat-file', '--batch'], input=''.join('%s:%s\n' % (commit, p) for p in paths).encode(), capture_output=True, **NOWIN)
    data, i, out = b.stdout or b'', 0, {}
    for p in paths:
        j = data.index(b'\n', i)
        head = data[i:j].split()
        if len(head) < 3 or head[1] != b'blob':
            i = j + 1
            continue
        size = int(head[2])
        out[p] = data[j + 1:j + 1 + size].decode('utf-8', 'replace')
        i = j + 1 + size + 1
    return out


def stem(p):
    return os.path.basename(p)[:-3]


def tested_blob():
    """the text of every test file in the working tree now (tests landed since the snapshot count)"""
    fs = glob.glob(os.path.join(ROOT, 'tools', 'test_*.py')) + glob.glob(os.path.join(ROOT, 'studies', 'test_*.py')) + glob.glob(os.path.join(ROOT, 'tests', '**', '*.py'), recursive=True)
    return '\n'.join(open(f, encoding='utf-8', errors='replace').read() for f in fs)


def is_tested(s, blob):
    return bool(re.search(r'\b(?:import|from)\s+%s\b|\b%s\.py\b|import_module\([\'"]%s[\'"]' % (s, s, s), blob))


def first_words(text):
    m = re.search(r'^\s*(?:#![^\n]*\n)?\s*(?:"""|\'\'\')(.*?)(?:"""|\'\'\')', text, re.S)
    w = ' '.join((m.group(1) if m else '').split())
    return w[:220]


def ranked(files, blob, used):
    """targets in order: tools/ first, then most imported by the other files, then shorter"""
    names = {stem(p) for p in files}
    imports = {s: 0 for s in names}
    for p, text in files.items():
        for s in set(re.findall(r'^\s*(?:import|from)\s+(\w+)', text, re.M)) & names:
            if s != stem(p):
                imports[s] += 1
    # 11-08: is_tested ran one regex over the whole test text (40 MB) per file, over 5 minutes for 1,000 files; the names the
    # tests name are read once here (the same three forms as is_tested)
    hit = (set(re.findall(r'\b(?:import|from)\s+(\w+)', blob)) | set(re.findall(r'\b(\w+)\.py\b', blob))
           | set(re.findall(r'import_module\([\'"](\w+)[\'"]', blob)))
    out = []
    for p, text in files.items():
        s, n = stem(p), text.count('\n') + 1
        if s.startswith(('test_', '_')) or p in used or not (MIN_LINES <= n <= MAX_LINES) or s in hit:
            continue
        out.append((0 if p.startswith('tools/') else 1, -imports[s], n, p))
    return [(p, n) for _a, _b, n, p in sorted(out)]


def card_text(cid, path, n, words, board):
    test = '%s/test_%s.py' % (os.path.dirname(path), stem(path))
    return ('### %s tests for %s\nboard: %s\n'
            '%s (%d lines) has no tests at all.%s\n'
            'Write %s: import the module and test its functions for real inputs - what each returns, the edge cases (empty, one item, bad input), and the branches. '
            'Build any data inside the test (tempfile for files); no network. Do not change %s. If a test shows a real bug, keep that test out, and name the bug in your notes '
            '(file:line, the input, what it gives, what it should give): it becomes a fix card.\n'
            'MODE: cover\nTARGET: %s\nCOVER: %d\nCMD: python -m pytest -q %s\n') % (
        cid, path, board, path, n, (' Its own words: "%s".' % words) if words else '', test, path, path, COVER, test)


def load_state():
    try:
        return json.load(open(STATE, encoding='utf-8'))
    except (OSError, ValueError):
        return {'used': [], 'last': 0}


def save_state(st):
    """written whole and swapped in: a reader never sees half a file, and a killed write cannot lose every key"""
    tmp = '%s.%d.tmp' % (STATE, os.getpid())
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(st, f, indent=1)
    os.replace(tmp, STATE)


@contextlib.contextmanager
def state_lock(what='cards', wait=LOCK_WAIT):
    """one maker at a time on the state file. 11-06 (engine's assignment): project_cards, engine_cards, card_source2 and
    the pool top-up each read 'last', made their cards, then wrote 'last' back, so two of them read the same number and
    one card was refused or lost (the clash seen 11-03 05:2xZ). The lock is a file made with O_EXCL: atomic on Windows
    and on Linux, one code path. It is held for a read and a write, never across the making of the cards."""
    p = STATE + '.lock'
    os.makedirs(os.path.dirname(p), exist_ok=True)
    t0 = time.time()
    while True:
        try:
            fd = os.open(p, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            break
        except FileExistsError:
            aside = '%s.stale.%d' % (p, os.getpid())
            try:
                if time.time() - os.path.getmtime(p) > LOCK_STALE:
                    os.rename(p, aside)          # only ONE process wins the rename, so a live lock is never broken
                    os.unlink(aside)
                    continue
            except OSError:
                pass
            if time.time() - t0 > wait:
                raise RuntimeError('%s: the state lock was held over %.0f s: %s' % (what, wait, p))
            time.sleep(0.02)
    try:
        os.write(fd, ('%d\n' % os.getpid()).encode())
        yield
    finally:
        os.close(fd)
        try:
            os.unlink(p)
        except OSError:
            pass


def free_number(st):
    """the first number no id in the state or the landed file has yet"""
    seen = [st.get('last') or 0]
    try:
        seen += [int(k[2:]) for k in json.load(open(LANDED, encoding='utf-8')) if re.fullmatch(r'PJ\d+', k)]
    except (OSError, ValueError):
        pass
    return max(max(seen) + 1, 1100)


def next_number(st=None, chunk=CHUNK):
    """The first free id, and the state's 'last' moved past a WHOLE BLOCK of ids at once, under the state lock, before
    any card carries a number. A caller takes the block's first ids and leaves the rest, so two tools that make cards at
    the same moment (a refill, the pool top-up, card_source2) can never be handed the same number. A caller that needs
    more than CHUNK numbers passes chunk= its count."""
    chunk = max(1, int(chunk))
    with state_lock():
        fresh = load_state()
        k0 = max(free_number(st or {}), free_number(fresh))
        fresh['last'] = k0 + chunk - 1
        save_state(fresh)
    if st is not None:
        st['last'] = max(st.get('last') or 0, k0 + chunk - 1)
    return k0


def id_clash(why):
    """True when the gate refused a card for its ID (queued or closed already, twice in the file), not for its question"""
    return bool(re.search(r'PJ\d+ is (queued|closed) already|PJ\d+ is twice in this file', why))


def past_ids(said, k):
    """the first free number after every PJ id the gate's answer names (an id clash names the taken one)"""
    return max([k] + [int(x) + 1 for x in re.findall(r'PJ(\d+)', said)])


def settle(todo, k0, said):
    """(placed paths, repeat paths, other refusals) of one add: card PJ<k0+i> is todo[i]. A card refused as a repeat names a
    file an older card already took (11-02 16:2xZ: PJ0014 and PJ0068, closed SPENT long ago), so that file is used up too;
    before this, the same five top files were refused at every refill and the queue starved (0, 2, 0 open)."""
    why = dict(re.findall(r'REFUSED (PJ\d+): ([^\n]*)', said))
    placed, repeats, other = [], [], []
    for i, (path, _n) in enumerate(todo):
        w = why.get('PJ%04d' % (k0 + i))
        if w is None:
            placed.append(path)
        elif 'the same question' in w:
            # only a repeated QUESTION uses the file up. An id clash ("PJ3976 is queued already": another tool took the
            # number first, 11-03 05:2xZ) refused the card, and its file is still open
            repeats.append(path)
        elif id_clash(w):
            other.append((path, w))
        elif 'a repeat' in w:
            repeats.append(path)
        else:
            other.append((path, w))
    return placed, repeats, other


def add(n, board=BOARD, dry=False, rounds=6):
    st = load_state()
    files = snap_files(snap_commit())
    blob = tested_blob()
    placed_all = 0
    for _ in range(rounds):
        todo = ranked(files, blob, set(st['used']))[:n - placed_all]
        if not todo:
            print('project_cards: no untested target left')
            break
        k0 = k = next_number(st)
        cards = []
        for path, lines in todo:
            cards.append(card_text('PJ%04d' % k, path, lines, first_words(files[path]), board))
            k += 1
        f = os.path.join(tempfile.mkdtemp(), 'pj_cards.md')
        open(f, 'w', encoding='utf-8').write('\n'.join(cards))
        if dry:
            print('dry: %d cards, first %s' % (len(cards), todo[0][0]))
            return len(cards)
        r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'fleet_queue.py'), 'add', f, '--room', 'project', '--runners', ','.join(KEPT)],
                           capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=300, **NOWIN)
        said = (r.stdout or '') + (r.stderr or '')
        placed, repeats, other = settle(todo, k0, said)
        clash = [p for p, w in other if id_clash(w)]
        used = st['used'] + placed + repeats
        st = load_state()                           # re-read: engine_cards may have written it meanwhile
        st['used'] = sorted(set(st.get('used') or []) | set(used))
        st['last'] = max(st.get('last') or 0, past_ids(said, k) - 1)
        save_state(st)
        placed_all += len(placed)
        print('project_cards: %d queued, %d repeats (used up), %d id clashes (renumbered next round), %d refused otherwise'
              % (len(placed), len(repeats), len(clash), len(other) - len(clash)))
        for ln in said.strip().splitlines()[-4:]:
            print('  ' + ln[:200])
        if len(other) > len(clash) or placed_all >= n or not (repeats or clash):
            break                                   # only repeats call for another round; any other refusal stops it
    return placed_all


def selftest():
    files = {'tools/a.py': '"""a.py - the first module."""\n' + 'x = 1\n' * 80,
             'tools/b.py': 'import a\n' + 'y = 2\n' * 70,
             'tools/c.py': 'import a\n' + 'z = 3\n' * 100,
             'studies/s.py': 'import a\n' + 'w = 4\n' * 65,
             'tools/test_a2.py': 'q\n' * 80,
             'tools/tiny.py': 'x = 1\n',
             'tools/done.py': 'v = 1\n' * 90}
    r = ranked(files, 'import done\n', set())
    assert [p for p, _ in r] == ['tools/a.py', 'tools/b.py', 'tools/c.py', 'studies/s.py'], r      # imported most first, tools before studies, tiny and tested out
    assert [p for p, _ in ranked(files, '', {'tools/a.py', 'tools/done.py'})][:1] == ['tools/b.py']
    assert is_tested('d11_reads', 'from tools import x\nimport d11_reads as D') and not is_tested('d11', 'import d11_reads')
    assert first_words(files['tools/a.py']) == 'a.py - the first module.'
    c = card_text('PJ1100', 'studies/s.py', 66, 'w', 't_x')
    assert c.startswith('### PJ1100 tests for studies/s.py\nboard: t_x\n') and 'TARGET: studies/s.py\nCOVER: 60\nCMD: python -m pytest -q studies/test_s.py\n' in c and 'MODE: cover' in c
    said = ('REFUSED PJ1922: a repeat: the same question is queued or closed already in room project: PJ0014\n'
            'REFUSED PJ1924: the room is full\n0 accepted, 2 refused')
    assert settle([('a', 1), ('b', 1), ('c', 1)], 1922, said) == (['b'], ['a'], [('c', 'the room is full')])     # 11-02: a repeat is used up
    clash = ('REFUSED PJ3976: a repeat: PJ3976 is queued already (runner r3, room project): withdraw it first\n'
             'REFUSED PJ3977: a repeat: PJ3977 is closed already (runner r1): a runner never takes a closed id again\n')
    pl, rp, ot = settle([('s', 0), ('t', 0), ('u', 0)], 3976, clash)          # 11-03: an id clash is no repeat
    assert pl == ['u'] and rp == [] and [p for p, _ in ot] == ['s', 't'] and all(id_clash(w) for _, w in ot)
    assert not id_clash('a repeat: the same question is queued or closed already in room project: PJ0014')
    assert past_ids(clash, 3979) == 3979 and past_ids(clash + 'PJ3990 x', 3979) == 3991
    closed = {'PJ0001': {'room': 'project', 'verdict': 'SPENT', 'title': 'tests for tools/b.py'},
              'PJ0002': {'room': 'project', 'verdict': 'PASS', 'title': 'tests for tools/c.py'},
              'PJ0003': {'room': 'project', 'verdict': 'SPENT', 'title': 'tests for tools/done.py'},
              'PJ0004': {'room': 'project', 'verdict': 'SPENT', 'title': 'tests for tools/c.py'},
              'XX0001': {'room': 'fetch', 'verdict': 'SPENT', 'title': 'tests for tools/a.py'}}
    rt = retry_targets(closed, files, 'import done\n', {'tools/c.py'})
    assert rt == [('tools/b.py', 72, 'PJ0001')], rt          # SPENT, untested, not retried; a tested file, a retried one and another room are out
    gf = {'tools/calc.py': 'x\n' * 70, 'tools/test_calc.py': 'import calc\n', 'tools/test_other.py': 'import calcx\n',
          'studies/test_calc.py': 'import calc\n'}
    assert base_tests(gf, 'tools/calc.py') == ['tools/test_calc.py']          # same folder, imports it by name
    assert (gain_of(30), gain_of(70), gain_of(85)) == (25, 10, 10)
    sys.path.insert(0, os.path.join(ROOT, 'compute', 'fleet_kit'))
    import project_judge as PJ
    d = tempfile.mkdtemp()
    os.makedirs(os.path.join(d, 'queue'))
    open(os.path.join(d, 'queue', 'CC.md'), 'w', encoding='utf-8').write(gain_text('PJ0001', 'tools/calc.py', 70, ['tools/test_calc.py'], 41.0, 24, 2, 't_x'))
    card, why = PJ.card_of('PJ0001', d)
    assert card and card['mode'] == 'gain' and card['base'] == ['tools/test_calc.py'] and card['gain'] == 24 and card['target'] == 'tools/calc.py', (card, why)
    shutil.rmtree(d, ignore_errors=True)
    # G4 MONEY-PATH: a part card names its lines and its own test file; a carded key or a landed test file is left out
    mt = {'tools/live_change.py': 'x\n' * 170, 'portfolio_sim/multi_replay.py': 'y\n' * 1336}
    todo = money_todo(mt, {'tools/live_change.py'}, {'portfolio_sim/test_multi_replay_428.py'})
    assert [k for k, _p, _a, _n in todo] == ['portfolio_sim/multi_replay.py:1-427', 'portfolio_sim/multi_replay.py:913-1336'], todo
    mc = money_card('PJ9001', 'portfolio_sim/multi_replay.py', (913, 1336), 424, '', 't_x')
    assert mc.endswith('MODE: cover\nTARGET: portfolio_sim/multi_replay.py\nLINES: 913-1336\nCOVER: 90\n'
                       'CMD: python -m pytest -q portfolio_sim/test_multi_replay_913.py\n'), mc[-200:]
    d = tempfile.mkdtemp()
    os.makedirs(os.path.join(d, 'queue'))
    open(os.path.join(d, 'queue', 'CC.md'), 'w', encoding='utf-8').write(mc)
    card, why = PJ.card_of('PJ9001', d)
    assert card and card['mode'] == 'cover' and card['target'] == 'portfolio_sim/multi_replay.py', (card, why)
    shutil.rmtree(d, ignore_errors=True)
    print('PROJECT_CARDS SELFTEST: 11 of 11')
    return 0


GAIN_UNDER = 75                         # a file whose tests run less than this share of it takes a gain card
GAIN_MAX_LINES = 3000


def base_tests(files, path):
    """the snapshot's test files that import the target (its BASE)"""
    s = stem(path)
    return sorted(p for p, t in files.items() if stem(p).startswith('test_') and os.path.dirname(p) == os.path.dirname(path)
                  and re.search(r'^\s*(?:import|from)\s+%s\b|import_module\([\'"]%s[\'"]' % (s, s), t, re.M))


def measure(path, base, timeout=240):
    """the share of path's lines its BASE tests run here (coverage.py, as the judge measures), or None"""
    d = tempfile.mkdtemp(prefix='pjgain_')
    data = os.path.join(d, 'cov')
    try:
        subprocess.run([sys.executable, '-m', 'coverage', 'run', '--data-file=' + data, '--include=' + path, '-m', 'pytest', '-q',
                        '-p', 'no:cacheprovider'] + base, cwd=ROOT, capture_output=True, timeout=timeout, **NOWIN)
        r = subprocess.run([sys.executable, '-m', 'coverage', 'report', '--data-file=' + data, '--format=total'], cwd=ROOT,
                           capture_output=True, text=True, timeout=60, **NOWIN)
        return float(r.stdout.strip()) if r.returncode == 0 and r.stdout.strip() else None
    except (subprocess.TimeoutExpired, ValueError, OSError):
        return None
    finally:
        shutil.rmtree(d, ignore_errors=True)


def gain_of(pct):
    """points to ask for: half the way to 90 %, between 10 and 25"""
    return max(10, min(25, int((90 - pct) / 2)))


def gain_text(cid, path, n, base, pct, gain, rnd, board):
    test = '%s/test_%s_more%d.py' % (os.path.dirname(path), stem(path), rnd)
    return ('### %s more tests for %s (round %d)\nboard: %s\n'
            '%s (%d lines) has tests (%s) that run %.0f%% of its lines. Write %s: new tests that run what they miss - the branches, '
            'the error paths, the functions they never call - so that the old and new tests together run at least %d points more. '
            'Read the old tests first; measure with ws_run(\'python -m coverage run --include=%s -m pytest -q %s %s\') and '
            'ws_run(\'python -m coverage report -m\'). Build any data inside the test (tempfile for files); no network. Do not change %s or the old tests. '
            'If a test shows a real bug, keep that test out, and name the bug in your notes (file:line, the input, what it gives, what it should give).\n'
            'MODE: gain\nTARGET: %s\nBASE: %s\nGAIN: %d\nCMD: python -m pytest -q %s\n') % (
        cid, path, rnd, board, path, n, ', '.join(base), pct, test, gain, path, ' '.join(base), test, path, path, ' '.join(base), gain, test)


GAIN_FRESH_S = 24 * 3600


def gain_candidates(files, busy=()):
    """[(path, lines, base)]: snapshot files with tests of their own and no open gain card"""
    out = []
    for p, t in files.items():
        lines = t.count('\n') + 1
        if stem(p).startswith(('test_', '_')) or p in busy or not (MIN_LINES <= lines <= GAIN_MAX_LINES):
            continue
        base = base_tests(files, p)
        if base:
            out.append((p, lines, base))
    return out


def measure_all(budget_s, st=None, cands=None):
    """measure the BASE coverage of the candidates within budget_s: never measured first, then the stalest; saved as it goes"""
    own = st is None
    st = load_state() if own else st
    cands = gain_candidates(snap_files(snap_commit())) if cands is None else cands
    pcts, ats = st.setdefault('gain_pct', {}), st.setdefault('gain_at', {})
    order = sorted(cands, key=lambda c: (c[0] in pcts, ats.get(c[0], 0)))
    start, done = time.time(), 0
    for p, _lines, base in order:
        if time.time() - start > budget_s or (p in pcts and time.time() - ats.get(p, 0) < GAIN_FRESH_S):
            break
        pct = measure(p, base)
        pcts[p], ats[p] = (pct if pct is not None else 100.0), time.time()
        done += 1
        if own:                           # a refill writes the same file meanwhile: merge only the two gain keys into it
            cur = load_state()
            cur.setdefault('gain_pct', {})[p], cur.setdefault('gain_at', {})[p] = pcts[p], ats[p]
            tmp = STATE + '.tmp%d' % os.getpid()
            json.dump(cur, open(tmp, 'w', encoding='utf-8'), indent=1)
            os.replace(tmp, STATE)
    under = sum(1 for p, *_x in cands if pcts.get(p, 100.0) < GAIN_UNDER)
    print('project_cards measure: %d measured now, %d of %d candidates measured, %d under %d%%' % (
        done, sum(1 for p, *_x in cands if p in pcts), len(cands), under, GAIN_UNDER))
    return done


def gain(n, board=BOARD, dry=False, budget_s=240):
    """queue up to n gain cards: tested files whose tests run under GAIN_UNDER %, least covered first (measured here), tools/ first"""
    import fleet_queue as F
    st = load_state()
    files = snap_files(snap_commit())
    _q, _d, queued, closed = F.read_all(list(KEPT))
    rounds, busy = {}, set()
    for cid, row in list(closed.items()) + list(queued.items()):
        m = re.match(r'more tests for (\S+) \(round (\d+)\)', str(row.get('title') or ''))
        if m:
            rounds[m.group(1)] = max(rounds.get(m.group(1), 0), int(m.group(2)))
            if cid in queued and cid not in closed:
                busy.add(m.group(1))
    cands = gain_candidates(files, busy)
    pcts, ats = st.setdefault('gain_pct', {}), st.setdefault('gain_at', {})
    fresh = lambda p: p in pcts and time.time() - ats.get(p, 0) < GAIN_FRESH_S
    todo = []
    for p, lines, base in sorted(cands, key=lambda c: (not c[0].startswith('tools/'), pcts.get(c[0], 100.0))):
        if len(todo) < n and fresh(p) and pcts[p] < GAIN_UNDER:
            todo.append((p, lines, base, pcts[p], gain_of(pcts[p]), rounds.get(p, 0) + 1))
    if len(todo) < n:                     # measure more within the budget (measure_all fills the cache in the background)
        measure_all(budget_s, st, cands)
        have = {t[0] for t in todo}
        for p, lines, base in cands:
            if len(todo) < n and p not in have and fresh(p) and pcts[p] < GAIN_UNDER:
                todo.append((p, lines, base, pcts[p], gain_of(pcts[p]), rounds.get(p, 0) + 1))
    for t in todo:
        ats[t[0]] = 0                     # carded: measure it again before its next round
    save_state(st)
    if not todo:
        print('project_cards gain: no file under %d%% in this pass (%d measured)' % (GAIN_UNDER, len(st.get('gain_pct', {}))))
        return 0
    k0 = k = next_number(st)
    cards = []
    for p, lines, base, pct, g, rnd in todo:
        cards.append(gain_text('PJ%04d' % k, p, lines, base, pct, g, rnd, board))
        k += 1
    f = os.path.join(tempfile.mkdtemp(), 'pj_gain.md')
    open(f, 'w', encoding='utf-8').write('\n'.join(cards))
    if dry:
        print('dry: %d gain cards: %s' % (len(cards), ', '.join('%s %.0f%%+%d' % (p, pct, g) for p, _l, _b, pct, g, _r in todo[:8])))
        return len(cards)
    r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'fleet_queue.py'), 'add', f, '--room', 'project', '--runners', ','.join(KEPT)],
                       capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=300, **NOWIN)
    said = (r.stdout or '') + (r.stderr or '')
    placed, repeats, other = settle([(p, 0) for p, *_x in todo], k0, said)
    st['last'] = max(st.get('last') or 0, k - 1)
    save_state(st)
    print('project_cards gain: %d queued, %d repeats, %d refused otherwise' % (len(placed), len(repeats), len(other)))
    for ln in said.strip().splitlines()[-4:]:
        print('  ' + ln[:200])
    return len(placed)


def retry_targets(closed, files, blob, retried):
    """[(path, lines, old id)]: cover cards that closed SPENT (no test landed) whose file is still in the agents' tree,
    still has no test and was not retried yet. 11-02 16:3xZ: every untested file had its card (no target left) and the
    seats starved at 0, 2 and 0 open; 77 cover cards had closed SPENT, most on the seats the Go and Vercel beam seats replaced."""
    out = []
    for cid, row in sorted(closed.items()):
        m = re.match(r'tests for (\S+)$', str(row.get('title') or ''))
        if row.get('room') != 'project' or row.get('verdict') != 'SPENT' or not m:
            continue
        path = m.group(1)
        if path in files and path not in retried and not is_tested(stem(path), blob):
            out.append((path, files[path].count('\n') + 1, cid))
    return out


def retry(n, board=BOARD, dry=False):
    """queue up to n second tries ("tests for X (try 2)": a new question, so the repeat gate takes it; the old SPENT row stays)"""
    import fleet_queue as F
    st = load_state()
    files = snap_files(snap_commit())
    _q, _d, _queued, closed = F.read_all(list(KEPT))
    todo = retry_targets(closed, files, tested_blob(), set(st.get('retried') or []))[:n]
    if not todo:
        print('project_cards: no SPENT cover card left to retry')
        return 0
    k0 = k = next_number(st)
    cards = []
    for path, lines, old in todo:
        c = card_text('PJ%04d' % k, path, lines, first_words(files[path]), board)
        cards.append(c.replace('tests for %s\n' % path, 'tests for %s (try 2, after %s closed SPENT)\n' % (path, old), 1))
        k += 1
    f = os.path.join(tempfile.mkdtemp(), 'pj_retry.md')
    open(f, 'w', encoding='utf-8').write('\n'.join(cards))
    if dry:
        print('dry: %d retries, first %s' % (len(cards), todo[0][0]))
        return len(cards)
    r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'fleet_queue.py'), 'add', f, '--room', 'project', '--runners', ','.join(KEPT)],
                       capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=300, **NOWIN)
    said = (r.stdout or '') + (r.stderr or '')
    placed, repeats, other = settle([(p, n_) for p, n_, _o in todo], k0, said)
    st['retried'] = (st.get('retried') or []) + placed + repeats
    st['last'] = max(st.get('last') or 0, k - 1)
    save_state(st)
    print('project_cards retry: %d queued, %d repeats, %d refused otherwise' % (len(placed), len(repeats), len(other)))
    for ln in said.strip().splitlines()[-4:]:
        print('  ' + ln[:200])
    return len(placed)


# G4 MONEY-PATH (11-10, engine): the money path's own files that no test runs, so the fault hunt (card_supply.candidates
# needs a test_<stem>*.py beside the file) never planted a fault in them. live_change writes the live store; world_sync
# keeps the hunts' catalog equal to live; world_fidelity scores a hunt's world; portfolio_sim is the fund simulator.
# ranked() never carded them: each name shows up in some other test's text (ship_route's tests name live_change.py), and
# is_tested reads any mention as a test. A big file goes in parts (LINES a-b), each its own test file; multi_replay's
# main() (666-912, the CLI that reads the real sweep files) is left for a later card.
MONEY = [('tools/live_change.py', None), ('tools/world_sync.py', None), ('tools/world_fidelity.py', None),
         ('portfolio_sim/asset_tier_table.py', None), ('portfolio_sim/hunt_btc_spot.py', None),
         ('portfolio_sim/hero_ladder.py', None), ('portfolio_sim/sim_v1.py', None), ('portfolio_sim/scaling.py', None),
         ('portfolio_sim/tier_table.py', None), ('portfolio_sim/survival.py', None),
         ('engines/fan_keys_policy.py', None), ('engines/open_space.py', None),
         ('portfolio_sim/multi_replay.py', (1, 427)), ('portfolio_sim/multi_replay.py', (428, 665)),
         ('portfolio_sim/multi_replay.py', (913, 1336))]
MONEY_COVER = 90


def money_card(cid, path, part, n, words, board):
    """one G4 cover card: the whole file, or lines a-b of it in their own test file (test_<stem>_<a>.py)"""
    test = '%s/test_%s%s.py' % (os.path.dirname(path), stem(path), '_%d' % part[0] if part else '')
    where = ('lines %d-%d of %s' % (part[0], part[1], path)) if part else path
    return ('### %s tests for %s\nboard: %s\n'
            'FLEET GOAL G4: the money path measured. %s (%d lines) is on the path from a hunt to the live bot, and no test runs '
            'it, so no fault planted there can be caught.%s\n'
            'Write %s: import the module and test %s for real inputs - what each function returns, the edge cases (empty, one '
            'item, bad input) and every branch, with exact values. Build any data inside the test (tempfile for files); no '
            'network, no ssh, no box: stub a subprocess or a request with monkeypatch. Do not change %s. If a test shows a real '
            'bug, keep that test out and name the bug in your notes (file:line, the input, what it gives, what it should give).\n'
            'MODE: cover\nTARGET: %s\n%sCOVER: %d\nCMD: python -m pytest -q %s\n') % (
        cid, where, board, where, n, (' Its own words: "%s".' % words) if words else '', test, where, path, path,
        ('LINES: %d-%d\n' % part) if part else '', MONEY_COVER, test)


def money_todo(texts, used, tests):
    """[(key, path, part, lines)] of MONEY not carded yet (key path or path:a-b) whose test file is not in `tests`"""
    out = []
    for path, part in MONEY:
        key = path if not part else '%s:%d-%d' % (path, part[0], part[1])
        test = '%s/test_%s%s.py' % (os.path.dirname(path), stem(path), '_%d' % part[0] if part else '')
        if key in used or path not in texts or test in tests:
            continue
        n = (part[1] - part[0] + 1) if part else texts[path].count('\n') + 1
        out.append((key, path, part, n))
    return out


def money(board=BOARD, dry=False, only=None):
    """queue the G4 money-path cover cards not queued yet, from the agents' snapshot"""
    st = load_state()
    snap = snap_commit()
    texts = {}
    for path in {p for p, _ in MONEY}:
        r = subprocess.run(['git', '-C', ROOT, 'show', '%s:%s' % (snap, path)], capture_output=True, text=True,
                           encoding='utf-8', errors='replace', **NOWIN)
        if r.returncode == 0:
            texts[path] = r.stdout
    tests = set(subprocess.run(['git', '-C', ROOT, 'ls-files', 'tools', 'portfolio_sim', 'engines'], capture_output=True, text=True,
                               **NOWIN).stdout.split())
    # only: path prefixes to take now (portfolio_sim waits until the agents' tree holds it)
    todo = [x for x in money_todo(texts, set(st.get('money_used') or []), tests) if not only or x[1].startswith(tuple(only))]
    if not todo:
        print('project_cards money: every money-path card is queued')
        return 0
    k0 = k = next_number(st)
    cards = []
    for _key, path, part, n in todo:
        cards.append(money_card('PJ%04d' % k, path, part, n, first_words(texts[path]), board))
        k += 1
    f = os.path.join(tempfile.mkdtemp(), 'pj_money.md')
    open(f, 'w', encoding='utf-8').write('\n'.join(cards))
    if dry:
        print('dry: %d money cards, first %s' % (len(cards), todo[0][0]))
        return len(cards)
    r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'fleet_queue.py'), 'add', f, '--room', 'project', '--runners', ','.join(KEPT)],
                       capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=300, **NOWIN)
    said = (r.stdout or '') + (r.stderr or '')
    placed, repeats, other = settle([(key, n) for key, _p, _a, n in todo], k0, said)
    st = load_state()
    st['money_used'] = sorted(set(st.get('money_used') or []) | set(placed) | set(repeats))
    st['last'] = max(st.get('last') or 0, past_ids(said, k) - 1)
    save_state(st)
    print('project_cards money: %d queued, %d repeats, %d refused otherwise' % (len(placed), len(repeats), len(other)))
    for ln in said.strip().splitlines()[-4:]:
        print('  ' + ln[:200])
    return len(placed)


def main(argv):
    if argv[:1] == ['money']:
        board = argv[argv.index('--board') + 1] if '--board' in argv else BOARD
        money(board, '--dry' in argv, argv[argv.index('--only') + 1].split(',') if '--only' in argv else None)
        return 0
    if argv[:1] == ['measure']:
        measure_all(float(argv[1]) if len(argv) > 1 else 3600)
        return 0
    if argv[:1] == ['gain'] and len(argv) > 1:
        board = argv[argv.index('--board') + 1] if '--board' in argv else BOARD
        gain(int(argv[1]), board, '--dry' in argv)
        return 0
    if argv[:1] == ['retry'] and len(argv) > 1:
        board = argv[argv.index('--board') + 1] if '--board' in argv else BOARD
        retry(int(argv[1]), board, '--dry' in argv)
        return 0
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['list']:
        n = int(argv[1]) if len(argv) > 1 else 20
        for p, lines in ranked(snap_files(snap_commit()), tested_blob(), set(load_state()['used']))[:n]:
            print('%5d  %s' % (lines, p))
        return 0
    if argv[:1] == ['add'] and len(argv) > 1:
        board = argv[argv.index('--board') + 1] if '--board' in argv else BOARD
        add(int(argv[1]), board, '--dry' in argv)
        return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
