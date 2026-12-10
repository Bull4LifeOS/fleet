#!/usr/bin/env python
"""burst_lander: lands the SuperLeader burst's good branches on the fleet repo's main, sends the bad ones back.

The burst's agents (seats git1..git50) push branches burst/<row id> to the public fleet repo and note their row
"SEEN: pytest on the branch: ...". Every tick (15 min) this tool takes each such row, squash-merges the branch onto
origin/main in a temp worktree, and checks it: conflicts, files outside the brief's FILES, superleader/cli.py in a
non-CLI row, a secret or private word in the added lines, red tests. A pass joins this tick's TRAIN: each branch is one commit by "B4L Fleet" on a temp worktree at origin/main,
the train is pushed to land/train-<stamp>, the fleet repo's workflow runs the full tests ONCE on the GitHub runner, and on green main
fast-forwards to the tip (on red the longest green prefix lands, the first red row gets the FIX with the runner log tail; on a
timeout or a gh error nothing lands and no agent is told). The row goes done; a fail goes back to the agent as a note "FIX: <reason>" with status todo (its supervisor reads the
newest FIX). A 4th failure blocks the row with "HELP:" for engine.

  python tools/burst_lander.py [--dry] [--clone DIR] [--max-checks N] [--local-tests]

--dry checks everything and prints each decision; it pushes, notes and writes nothing. One status line on stdout, the
state in state/burst_lander.json, exit 0 on any network failure (the next tick retries). Stdlib only.
REUSE-CHECKED: lead_queue.py, fleet_row.py, fleet_budget.py, fleet_waste.py, work_tree.py, publish_fleet_skills.py - none lands
branches of the public fleet repo (they queue, meter or publish for the engine tree); this one is the fleet repo's own lander.
The fleet token is read from a file by name and goes only into a git extraheader; it is never printed or written.
"""
import argparse
import base64
import fnmatch
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

HOME = os.path.expanduser('~')
STATE_DIR = os.path.join(HOME, 'B4L', 'agents', 'engine', 'state')
STATE_PATH = os.path.join(STATE_DIR, 'burst_lander.json')
CLONE = os.path.join(STATE_DIR, 'fleet_clone')
WORK = os.path.join(STATE_DIR, 'burst_lander_wt')
TOKEN_FILE = os.path.join(HOME, '.b4l_gh_fleet.token')
PRIVATE_FILE = os.path.join(STATE_DIR, 'burst_private_words.txt')   # engine's own list, never committed
CC_DIR = os.path.join(HOME, 'B4L_CommandCenter')
REMOTE = 'https://github.com/Bull4LifeOS/fleet.git'
BASE = 'origin/main'
SEATS = range(1, 51)
MAX_LANDS = 25
MAX_CHECKS = 40
FIX_ROUNDS = 3
TEST_S = 600
JOB_LIMIT_S = 3600     # the job's limit in jobs.json (burst_lander): the job host kills a tick at it, finally blocks and all
TICK_S = 1500          # LANDER-LOCK (engine 12-08): no new check starts past this, so the slowest check ends inside JOB_LIMIT_S
CI_WAIT_S = 600        # the train's runner answer: past this the lander is at fault, nothing lands
CI_POLL_S = 15
REPO = 'Bull4LifeOS/fleet'
WORKFLOW = 'superleader_tests.yml'
TAG = 'burst_lander'
AUTHOR = ('B4L Fleet', 'fleet@b4l.invalid')
PRIVATE_DEFAULT = ('private-word-example',)   # generic placeholder; the real words live in PRIVATE_FILE

SECRET_RES = (
    ('token ghp_', re.compile(r'\bghp_[A-Za-z0-9]{10,}')),
    ('token github_pat_', re.compile(r'github_pat_[A-Za-z0-9_]{10,}')),
    ('token sk-', re.compile(r'\bsk-[A-Za-z0-9_-]{16,}')),
    ('token AIza', re.compile(r'AIza[0-9A-Za-z_-]{20,}')),
    ('token xox', re.compile(r'\bxox[abprs]-[0-9A-Za-z-]{8,}')),
    ('private key block', re.compile(r'-----BEGIN')),
)
# SCAN-PLACEHOLDER (engine 12-08): a home path is a hit only when its user segment is not a generic placeholder. The 07:18 AM local
# tick sent t_261208053322616259 back for a test fixture's board.db under the placeholder user 'someone'; GitHub's own runner home is /home/runner.
# The real user name stays caught twice: here (not a placeholder) and as a private word (PRIVATE_FILE).
HOME_RE = re.compile(r'(?:[A-Za-z]:[\\/]+Users[\\/]+|/Users/|/home/)([^\s\\/"\'`]*)')
PLACEHOLDER_USERS = frozenset(('someone', 'user', 'username', 'me', 'you', 'runner', 'example', 'alice', 'bob', 'carol', 'name',
                               'dev', 'test', 'tester', 'foo', 'bar', 'jane', 'john', 'jdoe', 'x', '<user>', '$user', '${user}',
                               '{user}', '%username%', '<username>', '...',
                               # 12-08 8:4x AM local: the burst's test fixtures use these (C:/<Users>/nobody, .../builder, ...)
                               'nobody', 'builder', 'file', 'board', 'missing', 'some', 'agent', 'bot', 'ci', 'default', 'guest',
                               'public', 'shared', 'temp', 'tmp', 'demo', 'sample', 'other', 'anyone', 'none', 'null', 'owner',
                               'lead', 'worker', 'seat', 'admin', 'home', 'fake', 'dummy', 'placeholder', 'nonexistent'))


def home_path_hits(text):
    """the home paths in text whose user segment is a real-looking name (not a placeholder, not empty)"""
    out = []
    for m in HOME_RE.finditer(text):
        u = m.group(1).lower()
        if u and u not in PLACEHOLDER_USERS:
            out.append(m.group(0))
    return out
EMAIL_RE = re.compile(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+')
EMAIL_OK = ('.invalid', 'example.com', 'example.org', 'users.noreply.github.com')


def scrub(text, token=None):
    text = text or ''
    if token:
        text = text.replace(token, '***').replace(base64.b64encode(('x-access-token:' + token).encode()).decode(), '***')
    return text


# ---- git -----------------------------------------------------------------------------------------------------

class Git:
    """git in one directory; network verbs carry the token as an extraheader (never in a URL, never printed)."""

    def __init__(self, token=None, timeout=300):
        self.token, self.timeout = token, timeout

    def run(self, args, cwd, net=False, check=False, env=None, timeout=None, input=None):
        # LANDER-IDENT (engine 12-08 06:0xZ): a non-fast-forward `merge --squash` needs a committer identity; the job host's
        # env has none (git: "unable to auto-detect email address"), so 14 good branches went back as "conflicts in (unknown)"
        # on the first live tick. Every git call carries the fleet identity.
        cmd = ['git', '-c', 'core.autocrlf=false', '-c', 'commit.gpgsign=false', '-c', 'user.name=' + AUTHOR[0],
               '-c', 'user.email=' + AUTHOR[1]]
        if net and self.token:
            b = base64.b64encode(('x-access-token:' + self.token).encode()).decode()
            cmd += ['-c', 'http.extraheader=Authorization: Basic ' + b]
        cmd += list(args)
        e = dict(os.environ, GIT_TERMINAL_PROMPT='0')
        e.update(env or {})
        p = subprocess.run(cmd, cwd=cwd, env=e, capture_output=True, text=True, encoding='utf-8', errors='replace',
                           timeout=timeout or self.timeout, input=input)
        out = scrub((p.stdout or '') + (p.stderr or ''), self.token)
        if check and p.returncode:
            raise RuntimeError('git %s failed (rc %d): %s' % (' '.join(args[:3]), p.returncode, out.strip()[-300:]))
        return p.returncode, out


def ensure_clone(git, clone, remote=REMOTE):
    if os.path.isdir(os.path.join(clone, '.git')):
        return
    os.makedirs(os.path.dirname(clone), exist_ok=True)
    git.run(['clone', '-q', remote, clone], os.path.dirname(clone), net=True, check=True)


def fetch(git, clone):
    git.run(['fetch', '-q', '--prune', 'origin'], clone, net=True, check=True)


def branch_state(git, clone, rid):
    """(exists, commits on origin/burst/<id> that origin/main does not have)"""
    ref = 'origin/burst/' + rid
    rc, _ = git.run(['rev-parse', '--verify', '-q', ref], clone)
    if rc:
        return False, 0
    rc, out = git.run(['rev-list', '--count', BASE + '..' + ref], clone)
    return True, int(out.strip()) if rc == 0 and out.strip().isdigit() else 0


def snapshot(git, clone):
    """ONE read of what branch_state and landed_sha ask per row (12-08: 2 to 3 git calls per candidate, 83 candidates):
    -> (branches on origin, branches with commits main lacks, {row id: main commit that landed it}). Three git calls
    per tick, however many candidates."""
    pre = 'refs/remotes/origin/burst/'
    rc, out = git.run(['for-each-ref', '--format=%(refname)', pre], clone)
    exist = {x[len(pre):] for x in out.splitlines() if x.startswith(pre)} if rc == 0 else set()
    rc, out = git.run(['for-each-ref', '--format=%(refname)', '--no-merged', BASE, pre], clone)
    ahead = {x[len(pre):] for x in out.splitlines() if x.startswith(pre)} if rc == 0 else set()
    landed = {}
    rc, out = git.run(['log', BASE, '--format=%H %s'], clone)
    if rc == 0:
        for line in out.splitlines():
            m = re.search(r', row (\S+)\)\s*$', line)
            if m and m.group(1) not in landed:      # newest first, as 'log -n 1 --grep' answered
                landed[m.group(1)] = line.split(' ', 1)[0]
    return exist, ahead, landed


def landed_sha(git, clone, rid):
    """the main commit an earlier tick made for this row, or ''"""
    rc, out = git.run(['log', BASE, '-n', '1', '--format=%H', '--fixed-strings', '--grep=, row %s)' % rid], clone)
    return out.strip() if rc == 0 else ''


# ---- hub rows ------------------------------------------------------------------------------------------------

def notes_of(row):
    """the row's notes, oldest first: the board keeps events [{'by','at','data':{'note'}}] (as supervisor.py reads them)"""
    out = [{'by': e.get('by'), 'at': e.get('at') or '', 'note': (e.get('data') or {}).get('note')}
           for e in row.get('events') or [] if (e.get('data') or {}).get('note')]
    if out:
        return out
    return [n if isinstance(n, dict) else {'by': '', 'at': '', 'note': str(n)} for n in row.get('notes') or []]


def _text(n):
    return str(n.get('note') or n.get('text') or '')


def row_state(row):
    """(green, fix_rounds, seen_at): green = the newest of SEEN / RED / FIX / LANDED is a SEEN; rounds = our FIX notes"""
    last, seen_at, rounds = '', '', 0
    for n in notes_of(row):
        t = _text(n)
        m = re.search(r'\[%s round (\d+)\]' % TAG, t)
        if m:
            rounds = max(rounds, int(m.group(1)))
        if 'pushed with RED tests' in t or t.startswith('FIX') or t.startswith('LANDED'):
            last = 'other'
        elif t.startswith('SEEN: pytest on the branch'):
            last, seen_at = 'seen', n.get('at') or ''
    return last == 'seen', rounds, seen_at


def is_seat(name):
    return bool(re.fullmatch(r'git\d+', str(name or '')))


def update_body(note, status):
    """DONE-EVIDENCE (engine 12-08): the hub refuses a 'done' with no evidence (HTTP 400 "done needs evidence"); 12-08 14:16Z
    the first green train put 15 commits on main and then stopped at the first row it closed. A LANDED note carries its
    public commit as a url."""
    body = {'status': status, 'note': note}
    m = re.search(r'LANDED ([0-9a-f]{7,40})', note or '')
    if status == 'done' and m:
        body['evidence'] = [{'type': 'url', 'ref': 'https://github.com/%s/commit/%s' % (REPO, m.group(1))}]
    return body


class CCHub:
    """the real hub: cc.Hub('engine') and cc.py read"""

    def __init__(self):
        sys.path.insert(0, CC_DIR)
        import cc
        self.h = cc.Hub('engine')

    def rows(self):
        def one(args):
            g, st = args
            return self.h.call('/api/v2/tasks?assignee=git%d&status=%s' % (g, st)).get('tasks') or []
        seen = {}
        with ThreadPoolExecutor(8) as ex:
            for lst in ex.map(one, [(g, st) for g in SEATS for st in ('open', 'claimed', 'doing', 'ready')]):
                for r in lst:
                    seen[r['id']] = r
        with ThreadPoolExecutor(8) as ex:
            full = list(ex.map(lambda i: (self.h.call('/api/v2/tasks/' + i).get('task') or {}), list(seen)))
        return [f for f in full if f.get('id')]

    def update(self, rid, note, status):
        self.h.call('/api/v2/tasks/%s/update' % rid, update_body(note, status))

    def brief(self, rel):
        p = subprocess.run([sys.executable, '-X', 'utf8', '-B', os.path.join(CC_DIR, 'cc.py'), 'read', '--as', 'engine', rel],
                           capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120)
        if p.returncode or not p.stdout.strip():
            raise RuntimeError('brief %s unreadable: %s' % (rel, (p.stderr or '')[-120:]))
        return p.stdout


# ---- the checks ----------------------------------------------------------------------------------------------

def files_section(brief):
    """the FILES entries of a brief, parsed as superleader/brief_lint.py does"""
    parts = ('INTENT', 'OPEN', 'DONE WHEN', 'FILES')
    cur, body = None, []
    for line in (brief or '').splitlines():
        text = line.strip()
        if text.startswith('#'):
            text = text.lstrip('#').strip()
        hit = None
        for p in parts:
            if text.upper() == p:
                hit = (p, '')
            elif text.upper().startswith(p) and not text[len(p):][:1].isalnum():
                rest = text[len(p):].strip()
                if rest[:1] in (':', '-', '\u2014'):
                    rest = rest[1:].strip()
                hit = (p, rest)
            if hit:
                break
        if hit:
            cur = hit[0]
            if cur == 'FILES' and hit[1]:
                body.append(hit[1])
        elif cur == 'FILES' and line.lstrip().startswith('#'):
            cur = None
        elif cur == 'FILES':
            body.append(line)
    entries = []
    for line in body:
        s = line.strip()
        if s[:2] in ('- ', '* '):
            s = s[2:].strip()
        for piece in s.split(','):
            piece = re.sub(r'\(new\)', '', piece, flags=re.I).strip().strip('` ')
            # FILES-COLON (engine 12-09): 'docs/next_rows/*.md (new): only files whose name starts with ...' kept the words
            # after the colon in the entry, so no path matched it and 20 SL-PLAN rows were refused 3 times and blocked
            piece = re.split(r'\s+[\(\u2014-]\s|\s+\(|\s*:\s', piece)[0].strip().strip('` ')
            if piece:
                entries.append(piece.replace('\\', '/'))
    return entries


def outside_files(changed, entries):
    """changed paths no FILES entry names (tests/ files are always fine); an entry may be a file, a dir/ or a glob"""
    out = []
    for f in changed:
        f = f.replace('\\', '/')
        if f.startswith('tests/') or '/tests/' in f:
            continue
        ok = any(f == e or fnmatch.fnmatch(f, e) or (e.endswith('/') and f.startswith(e)) for e in entries)
        if not ok:
            out.append(f)
    return out


def private_words(path=PRIVATE_FILE):
    words = list(PRIVATE_DEFAULT)
    try:
        with open(path, encoding='utf-8') as f:
            words += [w.strip().lower() for w in f if w.strip() and not w.startswith('#')]
    except OSError:
        pass
    return words


def scan_added(diff, words):
    """secret or private word in the ADDED lines of a diff: [(kind, file:line)]; never the value itself"""
    hits, fname, ln = [], '?', 0
    for line in diff.splitlines():
        if line.startswith('+++ '):
            fname = line[4:].strip()
            fname = fname[2:] if fname[:2] in ('b/', 'a/') else fname
        elif line.startswith('@@'):
            m = re.search(r'\+(\d+)', line)
            ln = int(m.group(1)) - 1 if m else 0
        elif line.startswith('+'):
            ln += 1
            t = line[1:]
            low = t.lower()
            for kind, rx in SECRET_RES:
                if rx.search(t):
                    hits.append((kind, '%s:%d' % (fname, ln)))
            if home_path_hits(t):
                hits.append(('home path with a user name', '%s:%d' % (fname, ln)))
            for m in EMAIL_RE.finditer(t):
                if not m.group(0).lower().endswith(EMAIL_OK):
                    hits.append(('an email address', '%s:%d' % (fname, ln)))
            for w in words:
                if w and w in low:
                    hits.append(('a private word', '%s:%d' % (fname, ln)))
        elif not line.startswith('-'):
            ln += 1
    return hits


def run_pytest(wt, timeout=TEST_S):
    """(ok, tail) of pytest in the merged tree, at low priority"""
    env = {k: v for k, v in os.environ.items() if 'TOKEN' not in k.upper() and not k.startswith('PYTEST')}
    kw = {}
    if sys.platform == 'win32':
        kw['creationflags'] = subprocess.BELOW_NORMAL_PRIORITY_CLASS | subprocess.CREATE_NO_WINDOW
    try:
        p = subprocess.run([sys.executable, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider'], cwd=wt, env=env,
                           capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout, **kw)
    except subprocess.TimeoutExpired:
        return False, 'tests did not finish in %d s' % timeout
    lines = [x.strip() for x in ((p.stdout or '') + (p.stderr or '')).splitlines() if x.strip()]
    tail = ' | '.join(lines[-3:])[-300:] or 'no test output'
    return p.returncode in (0, 5), tail


def remove_wt(git, clone, wt):
    import wt_links        # links first: remove --force follows a junction into live data (the 11-17 loss), and a branch of the
    try:                   # public repo can add one; a failed unlink must not strand the remove (hazard is links, not the unlink)
        wt_links.unlink_links(wt)
    except Exception:      # noqa: BLE001
        pass
    git.run(['worktree', 'remove', '--force', wt], clone)
    if os.path.exists(wt):
        shutil.rmtree(wt, ignore_errors=True)
    git.run(['worktree', 'prune'], clone)


class LanderError(Exception):
    """a failure on the lander's side (git, disk): the row is skipped this tick, never sent back to its agent"""


def strip_ignored(git, wt):
    """STRIP (engine 12-08): a path ORIGIN/MAIN's .gitignore ignores is a runtime artifact (.superleader/board.db,
    __pycache__), never part of the change; 5 rows went back for it. Only paths the branch ADDED (not tracked on main: an
    ignored file main tracks is a real edit and stays). The ignore rules are main's own, read from HEAD of the temp worktree
    (= origin/main before the squash is committed) into a scratch repo, never the merged tree's: a branch that edits or adds
    a .gitignore must not hide its own files. -> the stripped names"""
    _, names = git.run(['diff', '--cached', '--name-only', '--diff-filter=A', '-z'], wt)
    added = [x for x in names.split('\0') if x]
    if not added:
        return []
    _, tree = git.run(['ls-tree', '-r', '--name-only', '-z', 'HEAD'], wt)
    ignores = [x for x in tree.split('\0') if x and x.split('/')[-1] == '.gitignore']
    if not ignores:
        return []
    scratch = tempfile.mkdtemp(prefix='b4l_strip_')
    try:
        git.run(['init', '-q'], scratch, check=True)
        for g in ignores:
            rc, body = git.run(['show', 'HEAD:' + g], wt)
            if rc:
                continue
            dst = os.path.join(scratch, g)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, 'w', encoding='utf-8', newline='\n') as f:
                f.write(body)
        quiet = {'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_CONFIG_NOSYSTEM': '1'}   # no user-level excludes
        rc, out = git.run(['check-ignore', '--no-index', '-z', '--stdin'], scratch, input='\0'.join(added) + '\0', env=quiet)
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    bad = sorted({x for x in out.split('\0') if x} & set(added)) if rc == 0 else []
    if bad:
        git.run(['rm', '--cached', '-q', '--'] + bad, wt, check=True)
        for b in bad:
            p = os.path.join(wt, b)
            try:
                os.remove(p)
                d = os.path.dirname(p)
                while os.path.abspath(d) != os.path.abspath(wt):   # a dir left empty goes too
                    os.rmdir(d)
                    d = os.path.dirname(d)
            except OSError:
                pass
    return bad


def _check_squash(git, wt, row, brief, test_fn, words):
    """squash-merge origin/burst/<id> into the worktree's HEAD and check it. -> None when it passes (the squash stays staged), else the FIX reason"""
    rid = row['id']
    rc, out = git.run(['merge', '--squash', 'origin/burst/' + rid], wt)
    if rc:
        _, u = git.run(['ls-files', '-u'], wt)
        files = sorted({x.split('\t', 1)[1].strip() for x in u.splitlines() if '\t' in x})
        if not files:   # not a conflict of the branch: the lander's own fault, never the agent's (LANDER-IDENT)
            raise LanderError('git merge failed with no conflicted file: %s' % ' '.join(out.split())[-240:])
        return 'conflicts with main in %s; rebase your branch on origin/main and push again' % ', '.join(files[:8])
    row['_stripped'] = strip_ignored(git, wt)
    # the names go into the public commit body: a name that trips the scan (home path, email) is counted, not printed
    if row['_stripped'] and scan_added('+++ n\n@@ -0,0 +1 @@\n+' + '\n+'.join(row['_stripped']), words if words is not None else private_words()):
        row['_stripped'] = ['%d paths' % len(row['_stripped'])]
    _, names = git.run(['diff', '--cached', '--name-only'], wt)
    changed = [x for x in names.splitlines() if x.strip()]
    if not changed:
        return 'the branch adds nothing beyond origin/main; push the real change'
    reasons = []
    bad = outside_files(changed, files_section(brief))
    if bad:
        reasons.append("changed files outside the brief's FILES: %s" % ', '.join(bad[:10]))
    if 'superleader/cli.py' in changed and not str(row.get('title') or '').startswith('CLI:'):
        reasons.append('superleader/cli.py changed by a row whose title does not start "CLI:"; undo that change')
    _, diff = git.run(['diff', '--cached', '-U0'], wt)
    hits = scan_added(diff, words if words is not None else private_words())
    if hits:
        kinds = sorted({'%s at %s' % h for h in hits})[:4]
        reasons.append('added lines hold a secret or private word (%s); remove it' % '; '.join(kinds))
    if reasons:
        return '; '.join(reasons)
    hits = scan_added('+++ subject\n@@ -0,0 +1 @@\n+' + str(row.get('title') or ''), words if words is not None else private_words())
    if hits:
        return 'the row title holds a secret or private word; the lander cannot publish it'
    if test_fn:     # --local-tests only: the default gate is the GitHub runner, once per train
        ok, tail = test_fn(wt)
        if not ok:
            return 'tests red after merging main: %s' % tail
    return None


def check_in_tree(git, wt, row, brief, test_fn=None, words=None):
    """the static checks of one branch ON the train's tip (the lander-private worktree wt). -> None when it passes (the squash
    stays staged for the commit), else the FIX reason, and the squash is reset out of the tree (git reset --hard HEAD in the
    lander's own temp worktree)."""
    ok = False
    try:
        reason = _check_squash(git, wt, row, brief, test_fn, words)
        ok = reason is None
        return reason
    finally:
        if not ok:
            git.run(['reset', '-q', '--hard', 'HEAD'], wt)
            git.run(['clean', '-fdq'], wt)


def check_branch(git, clone, row, brief, wt, test_fn=None, words=None):
    """squash-merge origin/burst/<id> onto origin/main in a temp worktree. -> None when it passes (the worktree is
    kept for the commit), else the FIX reason (the worktree is removed)."""
    if os.path.exists(wt):
        remove_wt(git, clone, wt)
    git.run(['worktree', 'add', '-q', '--detach', wt, BASE], clone, check=True)
    keep, reason = False, None
    try:
        reason = check_in_tree(git, wt, row, brief, test_fn, words)
        keep = reason is None
        return reason
    finally:
        if not keep:
            remove_wt(git, clone, wt)


def commit_msg(row):
    seat, rid = row.get('assignee') or 'git?', row['id']
    title = ' '.join(str(row.get('title') or rid).split())
    subject = '%s (burst agent %s, row %s)' % (title, seat, rid)
    if row.get('_stripped'):
        subject += '\n\nRuntime artifacts left out (ignored by the tree): %s' % ', '.join(row['_stripped'][:10])
    return subject


def commit_local(git, wt, row):
    """commit the staged squash as B4L Fleet on the worktree's HEAD. -> (sha, '') or ('', why)"""
    env = {'GIT_AUTHOR_NAME': AUTHOR[0], 'GIT_AUTHOR_EMAIL': AUTHOR[1], 'GIT_COMMITTER_NAME': AUTHOR[0], 'GIT_COMMITTER_EMAIL': AUTHOR[1]}
    rc, out = git.run(['-c', 'user.name=' + AUTHOR[0], '-c', 'user.email=' + AUTHOR[1], 'commit', '-q', '-m', commit_msg(row)], wt, env=env)
    if rc:
        return '', 'commit failed: ' + out.strip()[-200:]
    _, sha = git.run(['show', '-s', '--format=%H', 'HEAD'], wt)     # 'show', not rev-parse: no per-candidate rev reads (test_git_calls_per_tick)
    return sha.strip(), ''


def commit_and_push(git, wt, row):
    """commit the staged squash as B4L Fleet and push main. -> (sha, '') or ('', why)"""
    sha, why = commit_local(git, wt, row)
    if not sha:
        return '', why
    rc, out = git.run(['push', '-q', 'origin', 'HEAD:refs/heads/main'], wt, net=True)
    if rc:
        return '', 'push of main refused (a race; the next tick redoes it): ' + out.strip()[-160:]
    return sha, ''


# ---- the CI gate: one train per tick on the GitHub runners ----------------------------------------------------

class GhCi:
    """the default gate: gh with the fleet token only (GH_OFF=0: the laptop's own gh login is a suspended account)"""

    def __init__(self, token, repo=REPO, workflow=WORKFLOW, sleep=time.sleep, poll_s=CI_POLL_S):
        self.token, self.repo, self.workflow, self.sleep, self.poll_s = token, repo, workflow, sleep, poll_s
        self.run_of = {}        # (ref, sha) -> the failing run's id

    def _gh(self, args):
        env = dict(os.environ, GH_OFF='0', GH_TOKEN=self.token or '')
        try:
            p = subprocess.run(['gh'] + list(args), env=env, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120)
        except (OSError, subprocess.TimeoutExpired) as e:
            return 1, scrub(str(e), self.token)
        return p.returncode, scrub((p.stdout or '') if p.returncode == 0 else (p.stderr or p.stdout or ''), self.token)

    def dispatch(self, ref):
        rc, out = self._gh(['workflow', 'run', self.workflow, '-R', self.repo, '--ref', ref])
        if rc:
            raise LanderError('gh workflow run failed: %s' % out.strip()[-200:])

    def result(self, ref, sha, timeout=CI_WAIT_S):
        """'success' | 'failure' | 'timeout' for the runs whose headSha is sha on ref (a push-triggered run counts too)"""
        t0, bad = time.time(), 0
        while True:
            rc, out = self._gh(['run', 'list', '-R', self.repo, '-w', self.workflow, '--branch', ref, '-L', '30',
                                '--json', 'databaseId,headSha,status,conclusion'])
            runs = []
            if rc == 0:
                bad = 0
                try:
                    runs = [r for r in json.loads(out or '[]') if r.get('headSha') == sha]
                except ValueError:
                    runs = []
            else:
                bad += 1
                if bad >= 5:
                    raise LanderError('gh run list failed: %s' % out.strip()[-200:])
            for r in runs:
                # only a real red counts: a run cancelled or skipped (a duplicate push/dispatch run of the same sha) is no verdict
                if r.get('status') == 'completed' and r.get('conclusion') in ('failure', 'timed_out'):
                    self.run_of[(ref, sha)] = r.get('databaseId')
                    return 'failure'
            if any(r.get('status') == 'completed' and r.get('conclusion') == 'success' for r in runs):
                return 'success'
            if time.time() - t0 >= timeout:
                return 'timeout'
            self.sleep(self.poll_s)

    def failed_log(self, ref, sha):
        rid = self.run_of.get((ref, sha))
        if not rid:
            return ''
        rc, out = self._gh(['run', 'view', str(rid), '-R', self.repo, '--log-failed'])
        return ' '.join(out.split())[-300:] if rc == 0 else ''


def send_back(hub, res, rid, rounds, reason, dry, out):
    """FIX note (status todo) for round 1..FIX_ROUNDS, then HELP and blocked"""
    n = rounds + 1
    if n > FIX_ROUNDS:
        note = 'HELP: %d FIX rounds failed: the last reason: %s [%s round %d]' % (FIX_ROUNDS, reason, TAG, n)
        out('%s: %sBLOCKED - %s' % (rid, 'WOULD ' if dry else '', reason))
        if not dry:
            hub.update(rid, note[:900], 'blocked')
            res['blocked'].append(rid)
    else:
        note = 'FIX: %s [%s round %d]' % (reason, TAG, n)
        out('%s: %sSEND BACK (round %d) - %s' % (rid, 'WOULD ' if dry else '', n, reason))
        if not dry:
            hub.update(rid, note[:900], 'todo')
            res['sent_back'].append(rid)


PREFIX_PAR = 4      # PREFIX-SEARCH (engine 12-08): at most this many prefix runs (+ main's, in the first round) at once


def prefix_search(n, test, par=PREFIX_PAR):
    """the longest green prefix of a train whose tip (prefix n) is red, by a (par+1)-way search instead of one runner run per
    prefix. 12-08 15:38-16:08Z: a red 25-branch train dispatched 25 SuperLeader Tests runs at once, 31 of 40 runs failed, and
    the account's 20 job slots sat full while a 120-shard study send waited queued. Here a round asks at most par prefixes
    (main, j = 0, rides in the first round), so a 25-branch train needs about 10 runs, at most 5 at once.
    test(js) -> {j: 'success' | 'failure' | 'timeout'} runs the prefixes js (one round). Green prefixes are taken to be a
    run from the start (the train's own rule: the first red row gets the FIX).
    -> (k, main_v, hi, stuck): k the longest green prefix found (0 = none), main_v main's verdict, hi the shortest prefix
    known red above k (n = the tip), stuck the prefix whose run did not answer (None when the search finished)."""
    lo, hi, main_v, first = 0, n, None, True
    while hi - lo > 1:
        span = hi - lo
        pts = sorted({lo + max(1, (span * i) // (par + 1)) for i in range(1, par + 1)})
        pts = [p for p in pts if lo < p < hi]
        got = test(([0] if first else []) + pts)
        if first:
            main_v, first = got.get(0), False
        greens = [p for p in pts if got.get(p) == 'success']
        new_lo = max([lo] + greens)
        new_hi = min([hi] + [p for p in pts if got.get(p) == 'failure' and p > new_lo])
        unknown = [p for p in pts if new_lo < p < new_hi and got.get(p) not in ('success', 'failure')]
        lo, hi = new_lo, new_hi
        if unknown:
            return lo, main_v, hi, min(unknown)
    if first:                                   # a one-branch train: only main is left to ask
        main_v = test([0]).get(0)
    return lo, main_v, hi, None


def land_train(git, clone, wt, train, ci, hub, res, out, wait_s=CI_WAIT_S):
    """push the train, let the runner test it, fast-forward main to the longest green prefix, send the first red row back.
    train: [{'rid','row','sha','rounds'}] oldest first, all committed on wt's HEAD. Lander faults (gh, a moved main, no answer in
    wait_s) land nothing and note nothing to any agent: res['last_error'] says why."""
    n = len(train)
    base = 'land/train-' + time.strftime('%Y%m%d%H%M%S', time.gmtime())
    pushed = []
    rc, o = git.run(['ls-remote', '--heads', 'origin', 'refs/heads/land/train-*'], clone, net=True)    # a killed tick's leftovers
    old = [l.split('refs/heads/', 1)[1].strip() for l in o.splitlines() if 'refs/heads/land/train-' in l] if rc == 0 else []
    if old:
        git.run(['push', 'origin', '--delete'] + old, clone, net=True)

    def push_ref(sha, name):
        pushed.append(name)
        git.run(['push', '-q', 'origin', '%s:refs/heads/%s' % (sha, name)], wt, net=True, check=True)

    try:
        push_ref(train[-1]['sha'], base)
        ci.dispatch(base)
        res['ci'] = ci.result(base, train[-1]['sha'], wait_s)
        k, red = n, None
        if res['ci'] == 'timeout':
            res['last_error'] = 'CI did not answer in %d s for %s: nothing landed this tick' % (wait_s, base)
            return
        if res['ci'] == 'failure':
            # BASE-RED (engine 12-08): main itself rides as prefix 0. 12-08 13:55Z the fleet main was red on its own
            # (tests/test_skill.py vs the v3 SKILL.md), every prefix failed, and the first branch got a FIX for main's fault.
            _, base_sha = git.run(['rev-parse', train[0]['sha'] + '^'], wt)
            base_sha = base_sha.strip()
            names, shas = {}, {}

            def test(js):                       # one PREFIX-SEARCH round: push, dispatch, then wait on every run together
                for j in js:
                    names[j], shas[j] = '%s-p%d' % (base, j), (base_sha if j == 0 else train[j - 1]['sha'])
                    push_ref(shas[j], names[j])
                for j in js:
                    ci.dispatch(names[j])
                with ThreadPoolExecutor(max(1, min(8, len(js)))) as ex:
                    return dict(zip(js, ex.map(lambda j: ci.result(names[j], shas[j], wait_s), js)))
            k, main_v, hi, stuck = prefix_search(n, test)
            res['prefix_runs'] = len(names)
            if k == 0 and main_v != 'success':
                res['last_error'] = ('fleet main %s is itself %s on the runner: nothing landed, no FIX to any agent; fix main first'
                                     % (base_sha[:10], 'red' if main_v == 'failure' else 'unanswered'))
                return
            if stuck is not None:
                res['last_error'] = 'CI did not answer for prefix %d of %d in %d s' % (stuck, n, wait_s)
            elif k < n and hi == k + 1:          # the tip itself (k + 1 == n) is red
                ref, sha = (base, train[-1]['sha']) if k + 1 == n else (names[k + 1], train[k]['sha'])
                red = (train[k], 'tests red on the GitHub runner: %s' % (scrub(ci.failed_log(ref, sha)) or 'no log'))
        if k:
            rc, o = git.run(['push', '-q', 'origin', '%s:refs/heads/main' % train[k - 1]['sha']], wt, net=True)
            if rc:
                res['last_error'] = ('main moved or refused the fast-forward; nothing landed, the next tick rebuilds: ' + o.strip()[-120:])[:200]
                return
            for t in train[:k]:
                out('%s: LANDED %s' % (t['rid'], t['sha'][:10]))
                try:    # a refused row update never strands the rest: the next tick closes it from main ('already on main')
                    hub.update(t['rid'], 'LANDED %s on fleet main by %s' % (t['sha'][:12], TAG), 'done')
                except Exception as e:      # noqa: BLE001
                    res['last_error'] = ('row %s not closed: %s' % (t['rid'], scrub(str(e))))[:200]
                    continue
                git.run(['push', 'origin', '--delete', 'burst/' + t['rid']], clone, net=True)
                res['landed'].append(t['rid'])
        if red:
            send_back(hub, res, red[0]['rid'], red[0]['rounds'], red[1], False, out)
    except (LanderError, RuntimeError) as e:
        res['last_error'] = scrub(str(e), getattr(git, 'token', None))[:200]
    finally:
        if pushed:
            git.run(['push', 'origin', '--delete'] + pushed, clone, net=True)


# ---- the tick ------------------------------------------------------------------------------------------------

def tick(hub, git, clone, work=WORK, dry=False, test_fn=None, words=None, out=print, max_lands=MAX_LANDS, max_checks=MAX_CHECKS, res=None,
         tick_s=TICK_S, ci=None):
    res = res if res is not None else {'candidates': [], 'landed': [], 'sent_back': [], 'blocked': [], 'last_error': '', 'train': 0, 'ci': ''}
    t0 = time.time()
    fetch(git, clone)
    rows = [r for r in hub.rows() if is_seat(r.get('assignee')) and r.get('status') != 'done']
    cands = []
    for r in rows:
        green, rounds, seen_at = row_state(r)
        if green:
            cands.append((seen_at, r['id'], r, rounds))
    cands.sort(key=lambda c: (c[0], c[1]))
    res['candidates'] = [c[1] for c in cands]
    checks = 0
    snap = snapshot(git, clone)
    train, wt = [], os.path.join(work, 'train')
    if os.path.exists(wt):
        remove_wt(git, clone, wt)
    git.run(['worktree', 'add', '-q', '--detach', wt, BASE], clone, check=True)
    try:
        for _, rid, row, rounds in cands:
            if len(res['landed']) + len(train) >= max_lands or checks >= max_checks:
                break
            if time.time() - t0 > tick_s:
                out('time budget of %d s spent: the next tick goes on from %s' % (tick_s, rid))
                break
            exists, ahead = rid in snap[0], rid in snap[1]
            sha = snap[2].get(rid, '')      # first: a land whose row update or branch delete failed must never land twice
            if sha or not exists or not ahead:
                if sha:
                    out('%s: already on main as %s - close the row%s' % (rid, sha[:10], ' (dry)' if dry else ''))
                    if not dry:
                        hub.update(rid, 'LANDED %s on fleet main by %s' % (sha[:12], TAG), 'done')
                        if exists:
                            git.run(['push', 'origin', '--delete', 'burst/' + rid], clone, net=True)
                        res['landed'].append(rid)
                else:
                    out('%s: skip - %s' % (rid, 'no commits beyond main' if exists else 'branch burst/%s not on origin' % rid))
                continue
            checks += 1
            try:
                brief = hub.brief(row.get('brief_rel') or '')
            except Exception as e:
                out('%s: skip - %s' % (rid, scrub(str(e))[:160]))
                res['last_error'] = scrub(str(e))[:200]
                continue
            try:
                reason = check_in_tree(git, wt, row, brief, test_fn, words)
            except LanderError as e:   # the lander's fault: skip this tick, never a FIX round for the agent
                out('%s: skip - lander error: %s' % (rid, e))
                res['last_error'] = scrub(str(e))[:200]
                continue
            if reason is None:
                csha, why = commit_local(git, wt, row)
                if not csha:
                    git.run(['reset', '-q', '--hard', 'HEAD'], wt)
                    out('%s: not landed - %s' % (rid, why))
                    res['last_error'] = why[:200]
                    continue
                train.append({'rid': rid, 'row': row, 'sha': csha, 'rounds': rounds})
                if dry:
                    out('%s: WOULD LAND (%s) "%s"' % (rid, row.get('assignee'), row.get('title')))
                continue
            send_back(hub, res, rid, rounds, reason, dry, out)
        res['train'] = len(train)
        if train and not dry:
            land_train(git, clone, wt, train, ci or GhCi(getattr(git, 'token', None)), hub, res, out)
            try:
                fetch(git, clone)
            except RuntimeError:
                pass
    finally:
        remove_wt(git, clone, wt)
    return res


def run(hub=None, git=None, clone=CLONE, work=WORK, state_path=STATE_PATH, dry=False, test_fn=None, words=None,
        out=print, **kw):
    """one tick; never raises on a network or hub failure. -> (result dict, status line)"""
    res = {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'candidates': [], 'landed': [], 'sent_back': [],
           'blocked': [], 'last_error': '', 'train': 0, 'ci': ''}
    try:
        git = git or Git(read_token())
        ensure_clone(git, clone)
        hub = hub or CCHub()
        if not dry and not take_lock(state_path):
            res['last_error'] = 'another tick is running'
            raise _Skip()
        try:
            tick(hub, git, clone, work, dry, test_fn, words, out, res=res, **kw)
        finally:
            if not dry:
                drop_lock(state_path)
    except _Skip:
        pass
    except Exception as e:      # network, hub, git: the next tick retries; nothing is half-landed (a push is atomic)
        res['last_error'] = scrub(str(e), getattr(git, 'token', None))[:300]
    line = 'burst_lander%s: candidates=%d landed=%d sent_back=%d blocked=%d train=%d ci=%s%s' % (
        ' (dry)' if dry else '', len(res['candidates']), len(res['landed']), len(res['sent_back']), len(res['blocked']),
        res.get('train', 0), res.get('ci') or '-', (' error: ' + res['last_error']) if res['last_error'] else '')
    if not dry and state_path:
        os.makedirs(os.path.dirname(state_path), exist_ok=True)
        with open(state_path, 'w', encoding='utf-8') as f:
            json.dump(res, f, indent=1)
    return res, line


class _Skip(Exception):
    pass


def _lock_path(state_path):
    return (state_path or STATE_PATH) + '.lock'


def take_lock(state_path, stale_s=JOB_LIMIT_S + 120):
    """one tick at a time: a second tick (a slow test run past 15 min) would check and land the same rows twice.
    A lock older than the job's limit belongs to a tick the job host killed (its finally never ran): 12-08 06:13Z one
    such lock, stale only after 2 h, stopped every tick of the freshly fixed lander."""
    p = _lock_path(state_path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    try:
        if time.time() - os.path.getmtime(p) > stale_s:
            os.remove(p)
    except OSError:
        pass
    try:
        os.close(os.open(p, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        return True
    except OSError:
        return False


def drop_lock(state_path):
    try:
        os.remove(_lock_path(state_path))
    except OSError:
        pass


def read_token():
    try:
        with open(TOKEN_FILE, encoding='utf-8') as f:
            return f.read().strip() or None
    except OSError:
        return None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--dry', action='store_true')
    ap.add_argument('--clone', default=CLONE)
    ap.add_argument('--max-checks', type=int, default=MAX_CHECKS)
    ap.add_argument('--local-tests', action='store_true', help='run the full pytest per branch here (the old gate) instead of the GitHub runner train')
    a = ap.parse_args(argv)
    res, line = run(clone=a.clone, dry=a.dry, max_checks=a.max_checks, test_fn=run_pytest if a.local_tests else None)
    print(line)
    return 0


if __name__ == '__main__':
    sys.exit(main())
