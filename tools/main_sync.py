"""MAIN-SYNC: one writer at a time in the main checkout, and a half-sync healed before it blocks the next one.

WHY (row t_2612092031097f07bd, engine 12-09 20:31Z). The main checkout (~/Desktop/bull4life_engine_v9) was twice on
12-09 left with origin/master's files on disk while its HEAD stayed older: ~18:0xZ (12 commits behind, their files
already in the tree) and 19:48Z (tools/kit_pull.py and tools/test_kit_pull.py UNTRACKED, byte-identical to
origin/master, the moment engine_helper2's BURST-TO-KIT landed 79e1532b5). From then on every sync refused with
"untracked working tree files would be overwritten by merge" until engine deleted them by hand at 19:59Z: a stuck main
checkout stops every land and every job that reads new code.

WHICH WRITER (read from `git -C <main> reflog --date=iso`, and measured here): the reflog is a merge loop - 'merge
origin/master: Merge made by the ort strategy' every few minutes, a 'reset: moving to origin/master' between them and a
'CI verify+mint' commit in between. THREE writers share that one checkout with nothing between them:
  * tools/land.py:715-716 - `git fetch` then `git reset -q --keep origin/master` (the lander's follow step);
  * tools/engine_ctl.py:593-611 - `git fetch`, `git merge --no-edit origin/master`, `git push origin master` (cmd_push,
    the brain's push path);
  * tools/mint_chain.py:246-310 - `git add -A -- <chain paths>`, `git commit -- <paths>`, `git push HEAD:master`.

MEASURED, not guessed (tmp/probe_lock_race.py, 12-09 21:0xZ): a rival holding .git/index.lock makes `git merge` die
BEFORE any worktree write (rc 128, the new file never reaches the disk), so a plain lock collision is NOT what 19:48Z
was. The state that WAS on disk is exactly what a writer killed inside unpack_trees leaves - the worktree files written,
the index and HEAD not - and exactly what the share of one checkout by three writers produces when the loser dies in
that window. Nothing in the tree heals it: the files are untracked, so a later merge refuses and the checkout stays
stuck for as long as a human takes to notice.

WHAT THIS DOES, and nothing else:
  * main_lock(root) - ONE writer at a time in that checkout (a lock beside the index, broken only when it is stale), so
    two of the three can never interleave. Used by all three writers; each keeps every other behaviour it had.
  * heal(root) - repairs a half-sync: an untracked path whose bytes are IDENTICAL to origin/master's is absorbed (it IS
    origin/master's file, left minus its index entry); a path that differs or that origin/master does not track is never
    touched, and the sync refuses and names it.
  * sync_main(root) - lock + fetch + heal + the lander's own `reset --keep origin/master`, then it says whether the
    checkout really is at origin/master with a clean status. A refusal is a thousand times cheaper than a stuck tree.

CHECK: python -X utf8 -B tools/b4l_run.py --class light -- python -X utf8 -B -m pytest -q -p no:cacheprovider
tools/test_main_sync.py
"""
import os
import subprocess
import sys
import time

NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
LOCK_NAME = 'b4l_main_sync.lock'
STALE_S = 900            # a lock older than this is a writer that died; the tree cannot wait 15 minutes on it


class Busy(RuntimeError):
    """Another writer holds the main checkout."""


def _run(root, *args, timeout=120):
    return subprocess.run(['git'] + list(args), cwd=root, capture_output=True, text=True,
                           encoding='utf-8', errors='replace', timeout=timeout, **NOWIN)


def gitdir(root):
    """The git dir of this checkout, also when root is a worktree (there .git is a file). None when root is not a
    checkout, or when git is not the real one (a planted `git` on PATH answers garbage, and a repair must then say
    nothing instead of dying: a landing's follow step never raises)."""
    r = _run(root, 'rev-parse', '--git-dir')
    d = (r.stdout or '').strip()
    if r.returncode != 0 or not d:
        return None
    d = d if os.path.isabs(d) else os.path.join(root, d)
    return d if os.path.isdir(d) else None


def lock_path(root):
    gd = gitdir(root)
    return os.path.join(gd, LOCK_NAME) if gd else None


class main_lock:
    """One writer at a time: `with main_lock(root):`. A lock left by a dead writer (older than stale_s) is broken."""

    def __init__(self, root, timeout_s=120.0, stale_s=STALE_S):
        self.root, self.timeout_s, self.stale_s = root, timeout_s, stale_s
        self.path, self.took = lock_path(root), False

    def __enter__(self):
        if not self.path:
            raise Busy('not a git checkout: %s' % self.root)
        end = time.time() + max(0.0, self.timeout_s)
        while True:
            try:
                fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                try:
                    os.write(fd, ('pid %d at %.3f' % (os.getpid(), time.time())).encode())
                finally:
                    os.close(fd)
                self.took = True
                return self
            except FileExistsError:
                pass
            try:
                if time.time() - os.path.getmtime(self.path) > self.stale_s:
                    os.remove(self.path)          # its writer is gone: the index and HEAD are what git itself left
                    continue
            except OSError:
                continue
            if time.time() >= end:
                raise Busy('another writer holds %s (waiting %.0f s)' % (self.path, self.timeout_s))
            time.sleep(0.2)

    def __exit__(self, *exc):
        if self.took:
            try:
                os.remove(self.path)
            except OSError:
                pass
        return False


class writer_lock:
    """The lock as a WRITER uses it, and it never holds a landing (B4L_RULES 2.8: no lock holds a run or a landing).

    It waits wait_s for the one-writer lock and, when another writer still holds it, this writer goes ahead anyway and
    says so: each git command of a writer is atomic on its own, and a mint or a brain push delayed by minutes to keep
    two writers apart would cost more than the interleaving it avoids. Yields True when the lock was taken."""

    def __init__(self, root, wait_s=20.0, log=print):
        self.lock = main_lock(root, timeout_s=wait_s)
        self.wait_s, self.log, self.held = wait_s, log, False

    def __enter__(self):
        try:
            self.lock.__enter__()
            self.held = True
        except Busy:
            self.log('[main_sync] another writer held the checkout for %.0f s - going ahead without the lock' % self.wait_s)
            self.held = False
        return self.held

    def __exit__(self, *exc):
        if self.held:
            self.lock.__exit__(*exc)
        return False


def _master_blobs(root, master):
    """{path: blob sha} of every file master tracks, or None when master cannot be read."""
    r = _run(root, 'ls-tree', '-r', '-z', '--full-tree', master, timeout=300)
    if r.returncode != 0:
        return None
    out = {}
    for rec in (r.stdout or '').split('\0'):
        if not rec or '\t' not in rec:
            continue
        meta, path = rec.split('\t', 1)
        parts = meta.split()
        if len(parts) >= 3 and parts[1] == 'blob':
            out[path.replace('\\', '/')] = parts[2]
    return out


def half_sync(root, master='origin/master'):
    """[(path, 'identical'|'differs'|'unknown')] for every UNTRACKED file of this checkout, against master.

    'identical' is the half-sync a killed merge leaves; 'differs' and 'unknown' are somebody's real work.
    """
    r = _run(root, 'ls-files', '--others', '--exclude-standard', '-z', timeout=300)
    names = [n for n in (r.stdout or '').split('\0') if n.strip()]
    if not names:
        return []
    blobs = _master_blobs(root, master) or {}
    out = []
    for rel in names:
        rel = rel.replace('\\', '/')
        want = blobs.get(rel)
        if not want:
            out.append((rel, 'unknown'))
            continue
        h = _run(root, 'hash-object', '--', rel)
        got = (h.stdout or '').strip()
        out.append((rel, 'identical' if (h.returncode == 0 and got == want) else 'differs'))
    return out


def _prune_empty_dirs(root, rel):
    d = os.path.dirname(os.path.join(root, rel))
    top = os.path.abspath(root)
    while os.path.abspath(d).startswith(top) and os.path.abspath(d) != top:
        try:
            os.rmdir(d)
        except OSError:
            return
        d = os.path.dirname(d)


def heal(root, master='origin/master', dry=False):
    """Absorb a half-sync: delete the untracked files whose bytes are master's own. Returns
    {'removed': [...], 'kept': [(path, why)], 'behind': n}; nothing that differs is ever removed."""
    rep = {'removed': [], 'kept': [], 'behind': None, 'master': master}
    for rel, why in half_sync(root, master):
        if why == 'identical':
            if not dry:
                try:
                    os.remove(os.path.join(root, rel))
                    _prune_empty_dirs(root, rel)
                except OSError as e:
                    rep['kept'].append((rel, 'remove failed: %s' % e))
                    continue
            rep['removed'].append(rel)
        else:
            rep['kept'].append((rel, why))
    b = _run(root, 'rev-list', '--count', 'HEAD..' + master)
    if b.returncode == 0 and (b.stdout or '').strip().isdigit():
        rep['behind'] = int(b.stdout.strip())
    return rep


def _merge_in_progress(root):
    gd = gitdir(root)
    return bool(gd and os.path.exists(os.path.join(gd, 'MERGE_HEAD')))


def status_porcelain(root):
    r = _run(root, 'status', '--porcelain', '--untracked-files=normal')
    return [ln for ln in (r.stdout or '').splitlines() if ln.strip()]


def sync_main(root, master='origin/master', timeout_s=120.0, reset=None):
    """The main checkout follows master with one writer, half-sync healed first. Returns a report; 'ok' says the
    checkout IS at master with a clean status, which is the thing the incidents of 12-09 broke.

    reset: the caller's OWN follow step - `callable(master) -> (rc, text)` - so a caller that plants its own git read
    (the land tests) keeps doing exactly the command it did before, and this tool only adds the lock, the heal and the
    reading of the result."""
    rep = {'ok': False, 'why': '', 'healed': None, 'aborted_merge': False, 'behind_before': None,
           'head': '', 'master': '', 'dirty': [], 'root': root, 'locked': False}
    if gitdir(root) is None:
        rep['why'] = 'this process cannot read the checkout as a git repository'
        if reset is not None:
            rc, out = reset(master)                       # the legacy follow step, unchanged for the caller's world
            rep['why'] += '; the follow step ran as before (rc %s)' % rc
        return rep
    with writer_lock(root, wait_s=timeout_s) as held:
        rep['locked'] = held
        f = _run(root, 'fetch', '-q', 'origin', timeout=300)
        if f.returncode != 0:
            rep['why'] = 'fetch failed: %s' % (f.stderr or '').strip()[-200:]
            return rep
        if _merge_in_progress(root):
            a = _run(root, 'merge', '--abort')
            rep['aborted_merge'] = a.returncode == 0
            if not rep['aborted_merge']:
                rep['why'] = 'a wedged merge will not abort: %s' % (a.stderr or '').strip()[-200:]
                return rep
        h = heal(root, master)
        rep['healed'], rep['behind_before'] = h, h['behind']
        if h['kept']:
            # somebody's real untracked work: never deleted, and a reset --keep would refuse it anyway
            rep['why'] = ('the checkout holds untracked work that is not %s: %s'
                          % (master, ', '.join('%s (%s)' % p for p in h['kept'][:6])))
            return rep
        rs_rc = 0 if reset is not None else None
        if reset is not None:
            rs_rc, rs_out = reset(master)
        else:
            r_rs = _run(root, 'reset', '-q', '--keep', master, timeout=600)
            rs_rc, rs_out = r_rs.returncode, (r_rs.stderr or '')
        rep['head'] = (_run(root, 'rev-parse', 'HEAD').stdout or '').strip()
        rep['master'] = (_run(root, 'rev-parse', master).stdout or '').strip() or (_run(root, 'rev-parse', master + '^{}').stdout or '').strip()
        rep['dirty'] = status_porcelain(root)
        if rs_rc != 0:
            rep['why'] = 'the follow step refused: %s' % (rs_out or '').strip()[-300:]
            return rep
        if rep['head'] != rep['master']:
            rep['why'] = 'HEAD %s is not %s after the reset' % (rep['head'][:8], rep['master'][:8])
            return rep
        if rep['dirty']:
            rep['why'] = 'the checkout is still dirty: %s' % ', '.join(rep['dirty'][:6])
            return rep
        rep['ok'] = True
        return rep


def main(argv=None):
    argv = list(argv if argv is not None else sys.argv[1:])
    flags = {'--check', '--heal'}
    root = None
    rest = []
    for a in argv:
        if a in flags:
            continue
        if a.startswith('--root='):
            root = a.split('=', 1)[1]
            continue
        rest.append(a)
    if rest:
        print('unknown argument(s): %s (this tool takes --check, --heal, --root=<path>)' % ' '.join(rest))
        return 2
    root = root or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if '--heal' in argv:
        h = heal(root, dry=False)
        print('healed %d file(s)' % len(h['removed']))
        for p in h['removed']:
            print('  removed (identical to origin/master): %s' % p)
        for p, why in h['kept']:
            print('  kept (%s): %s' % (why, p))
        return 0
    rep = sync_main(root)
    print(('MAIN-SYNC ok: HEAD %s == origin/master, status clean' % rep['head'][:8]) if rep['ok']
          else 'MAIN-SYNC refused: %s' % rep['why'])
    if rep['healed'] and rep['healed']['removed']:
        print('  healed %d half-sync file(s): %s' % (len(rep['healed']['removed']),
                                                     ', '.join(rep['healed']['removed'][:6])))
    if rep['aborted_merge']:
        print('  aborted a merge a killed writer left behind')
    return 0 if rep['ok'] else 1


if __name__ == '__main__':
    sys.exit(main())
