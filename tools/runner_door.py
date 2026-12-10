#!/usr/bin/env python3
"""runner_door.py - RL4 (row t_26120717003412988e): a seat runs a registered test set on the runners and never holds the
fleet token or the kit key.

    python -X utf8 -B tools/runner_door.py run tests --row t_... --wt <your tree> tools/test_a.py [more test files]
    python -X utf8 -B tools/runner_door.py status

The seat's side only writes a request file. serve() runs after the study queue's tick (tools/study_queue.py), where the
token and the key are: it builds the kit from ITS OWN tree, copies the files of the seat's commit over the staged kit
afterwards (copied, never imported or parsed: no seat code runs where the keys are), queues it, and when every shard is
back posts the verdict on the row and as a hub artifact. Row ids, seat names and file names travel only inside the
encrypted kit: the public queue holds a run number and shard numbers.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import b4l_run                                                # noqa: E402  (agent_name: who is asking)
import project_land as PL                                     # noqa: E402  (what a test file is, what its kit needs)
import study_queue as SQ                                      # noqa: E402  (the one queue)
try:  # REPLACE-SAFE (engine 11-23): a reader's lock on Windows never kills the pass
    from state_io import replace as _safe_replace
except ImportError:  # copied alone (the box): the bare replace, as before
    _safe_replace = os.replace

# the allowlist: a name here is all a seat can ask for. A study is registered by adding its line (a reviewed commit).
REGISTRY = {'tests': {'script': 'studies/land_check.py', 'file_seconds': 300, 'timeout_min': PL.RUN_MINUTES}}
ROW_ID = re.compile(r'^t_[0-9a-f]{6,40}$')
MAX_FILES = PL.FILES_PER_SHARD * PL.MAX_SHARDS
MAX_BLOB = 5 * 1024 * 1024
GIVE_UP_S = 6 * 3600


class Refused(RuntimeError):
    pass


def door(*parts):
    return os.path.join(SQ.STATE, 'door', *parts)


def git(root, *args, data=None):
    r = subprocess.run(['git', '-C', root] + list(args), input=data, capture_output=True)
    if r.returncode:
        raise Refused('git %s: %s' % (args[0], r.stderr.decode('utf-8', 'replace').strip()[-200:]))
    return r.stdout


def names(out):
    return [n for n in out.decode('utf-8', 'replace').split('\0') if n]


def checked(name, row, sha, files, root):
    """the request, refused unless every part of it is one the door knows"""
    if name not in REGISTRY:
        raise Refused('"%s" is not a registered name (registered: %s); the door runs no free command or script'
                      % (name, ', '.join(sorted(REGISTRY))))
    if not ROW_ID.match(str(row or '')):
        raise Refused('--row takes a row id (t_...)')
    if not re.fullmatch(r'[0-9a-f]{40}', str(sha or '')):
        raise Refused('not a commit sha')
    git(root, 'cat-file', '-e', sha + '^{commit}')
    files = [str(f).replace('\\', '/') for f in files or []]
    if not files or len(files) > MAX_FILES:
        raise Refused('give 1 to %d test files' % MAX_FILES)
    for f in files:
        if not PL.TEST_PATH.match(f) or '..' in f.split('/'):
            raise Refused('%s is not a test file' % f)
    gone = sorted(set(files) - set(names(git(root, 'ls-tree', '-r', '-z', '--name-only', sha, '--', *files))))
    if gone:
        raise Refused('not in commit %s: %s' % (sha[:8], ', '.join(gone[:5])))
    return {'name': name, 'row': row, 'sha': sha, 'files': files}


def _write(path, doc):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + '.tmp', 'w', encoding='utf-8') as f:
        json.dump(doc, f)
    _safe_replace(path + '.tmp', path)


def _docs(folder):
    out = []
    for p in sorted(glob.glob(os.path.join(glob.escape(door(folder)), '*.json'))):
        try:
            with open(p, encoding='utf-8') as f:
                doc = json.load(f)
        except (OSError, ValueError):
            continue                                          # one unreadable file never stops the others
        if isinstance(doc, dict):
            out.append((p, doc))
    return out


def today(agent, now=None):
    """how many runs this seat asked for in the last 24 h"""
    now = time.time() if now is None else now
    rows = []
    try:
        with open(door('runs.jsonl'), encoding='utf-8') as f:
            for line in f:
                try:
                    rows.append(json.loads(line))
                except ValueError:
                    pass                                      # a torn line costs its own count, never the ask
    except OSError:
        return 0
    return sum(1 for r in rows if r.get('agent') == agent and now - r.get('at', 0) < 86400)


def request(name, row, wt, files, agent, root=ROOT, now=None):
    """the seat's side: a request file, nothing else. -> (the request, this seat's runs in 24 h)"""
    now = time.time() if now is None else now
    if git(wt, 'status', '--porcelain', '--untracked-files=no').strip():
        raise Refused('commit first: only committed files run')
    sha = git(wt, 'rev-parse', 'HEAD').decode().strip()
    req = dict(checked(name, row, sha, files, root), agent=agent, at=now)
    # the ship list is worked out HERE, in the asker's own process: parsing 700 files took 30 s at normal priority and
    # did not finish in 20 min inside the tick, which runs below normal
    req['ship'] = PL.ship_for(req['files'] + confs(req['files'], tracked_at(root, sha)), root=os.path.abspath(wt))
    _write(door('requests', '%020d-%d.json' % (time.time_ns(), os.getpid())), req)
    with open(door('runs.jsonl'), 'a', encoding='utf-8') as f:
        f.write(json.dumps({'at': now, 'agent': agent, 'name': name, 'row': row, 'files': len(req['files'])}) + '\n')
    return req, today(agent, now)


def blobs(root, sha, paths):
    """(path, its bytes at sha or None) for every path, in one git call"""
    out = git(root, 'cat-file', '--batch', data=''.join('%s:%s\n' % (sha, p) for p in paths).encode('utf-8'))
    i = 0
    for path in paths:
        end = out.index(b'\n', i)
        head, i = out[i:end].split(), end + 1
        if len(head) != 3 or not head[2].isdigit():               # "<name> missing": no body follows
            yield path, None
            continue
        size = int(head[2])
        yield path, out[i:i + size] if head[1] == b'blob' else None
        i += size + 1


def tracked_at(root, sha):
    return set(names(git(root, 'ls-tree', '-r', '-z', '--name-only', sha)))


def confs(files, tracked):
    """the conftest.py files pytest reads for these tests"""
    folders = {'/'.join(f.split('/')[:i]) for f in files for i in range(f.count('/') + 1)}
    return sorted({(d + '/conftest.py').lstrip('/') for d in folders} & tracked)


def plan_files(req, root, script):
    """(trusted files the kit is built with, seat files copied over it, files the commit deleted). The asker's ship list
    only picks names: each one must be a tracked file of the commit, and the bytes come from the commit."""
    sha = req['sha']
    tracked = tracked_at(root, sha)
    base = git(root, 'merge-base', 'HEAD', sha).decode().strip()
    diff = names(git(root, 'diff', '--name-status', '--no-renames', '-z', base, sha))
    status = dict(zip(diff[1::2], diff[0::2]))
    changed = {p for p, s in status.items() if s != 'D'}
    ship = (set(req['ship']) | changed | set(req['files']) | set(confs(req['files'], tracked))) & tracked
    ship.discard(script)                                      # the runner's driver stays this tree's own
    trusted = sorted(p for p in ship if os.path.isfile(os.path.join(root, *p.split('/'))))
    return trusted, sorted(ship), sorted(p for p, s in status.items() if s == 'D' and p != script)


def overlay_for(root, sha, copy, delete):
    def overlay(tree):
        def at(path):
            parts = path.split('/')
            if '..' in parts or parts[0] in ('', '.git') or os.path.splitdrive(path)[0]:
                raise Refused('a path the kit does not take: %s' % path)
            return os.path.join(tree, *parts)
        for path, data in blobs(root, sha, copy):
            if data is None:
                continue
            if len(data) > MAX_BLOB:                  # leaving it out would test the old file and call it the new one
                raise Refused('%s is %.1f MB, too big for the kit' % (path, len(data) / 1048576.0))
            os.makedirs(os.path.dirname(at(path)), exist_ok=True)
            with open(at(path), 'wb') as f:
                f.write(data)
        for path in delete:
            if os.path.isfile(at(path)):
                os.remove(at(path))
    return overlay


def start(req, root, enqueue):
    """one request into the queue -> the open run's record"""
    spec = REGISTRY[req['name']]
    trusted, copy, delete = plan_files(req, root, spec['script'])
    n = max(1, min(PL.MAX_SHARDS, -(-len(req['files']) // PL.FILES_PER_SHARD)))
    rid = enqueue(spec['script'], [json.dumps(req['files']), str(spec['file_seconds'])], [glob.escape(p) for p in trusted],
                  [], [str(i) for i in range(n)], {}, spec['timeout_min'], overlay=overlay_for(root, req['sha'], copy, delete))
    return dict(req, rid=str(rid), shards=n, started=time.time())


def verdict(run, folder):
    """(one line, the full report) of a finished run, from the shards' rows"""
    rows, lost = [], []
    for k in range(run['shards']):
        try:
            with open(os.path.join(folder, str(k), 'files', 'rows_%d.json' % k), encoding='utf-8') as f:
                rows += json.load(f)
        except (OSError, ValueError):
            lost.append(str(k))
    bad = [r for r in rows if r[1] != 0]
    silent = sorted(set(run['files']) - {r[0] for r in rows})
    green = not bad and not silent and not lost
    head = 'RUNNER-DOOR %s run %s (commit %s, asked by %s): %d of %d files passed' % (
        'GREEN' if green else 'RED', run['rid'], run['sha'][:8], run['agent'], len(rows) - len(bad), len(run['files']))
    lines = ['%s rc %s: %s' % (r[0], r[1], str(r[2])[:160]) for r in bad]
    for k in lost:
        try:
            with open(os.path.join(folder, k, 'log.txt'), encoding='utf-8', errors='replace') as f:
                lines.append('shard %s wrote no result; its log ends: %s' % (k, f.read().strip().splitlines()[-1][:200]))
        except (OSError, IndexError):
            lines.append('shard %s wrote no result and no log' % k)
    lines += ['%s: no result' % f for f in silent]
    lines += ['%s: changed a tracked file: %s' % (r[0], ', '.join(r[3][:3])) for r in rows if len(r) > 3 and r[3]]
    report = '# %s\n\n' % head + ''.join('- %s\n' % x for x in lines)
    report += '\n| file | rc | last line |\n|---|---|---|\n'
    report += ''.join('| %s | %s | %s |\n' % (r[0], r[1], str(r[2])[:120].replace('|', '/')) for r in rows)
    return head + ''.join('\n' + x for x in lines[:8]), report


def poster():
    """the hub name the door writes as: the ticking agent's, else the queue owner's"""
    return os.environ.get('B4L_AGENT') or 'engine'


def hub_note(row, note):
    """a note and nothing else: a verdict never changes a row's state (ready_post's post would reopen a closed row)"""
    cc_dir = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter')
    if cc_dir not in sys.path:
        sys.path.append(cc_dir)
    import cc
    cc.Hub(poster()).call('/api/v2/tasks/%s/update' % row, {'note': note})


def hub_publish(run, report):
    """the full report as a hub artifact -> its path"""
    who = poster()
    with tempfile.TemporaryDirectory() as td:
        p = os.path.join(td, 'report.md')
        with open(p, 'w', encoding='utf-8') as f:
            f.write(report)
        slug = 'runner-door-%s' % run['rid']
        try:
            r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter', 'cc.py'),
                                'publish', '--as', who, '--type', 'study', '--slug', slug, '--file', p, '--title', slug],
                               capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=300)
        except (OSError, subprocess.TimeoutExpired) as e:         # the verdict note goes out with or without it
            return 'not published: %s' % type(e).__name__
    got = re.search(r'^ok (\S+)$', r.stdout or '', re.M)
    return got.group(1) if got else 'not published: %s' % ((r.stderr or r.stdout or '').strip()[-120:])


def normal_priority():
    """the tick runs below normal; a seat waits on this kit, and below normal it got under 1 % of a core (12-07)"""
    if os.name == 'nt':
        import ctypes
        k = ctypes.windll.kernel32
        k.GetCurrentProcess.restype = ctypes.c_void_p
        k.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
        k.SetPriorityClass(k.GetCurrentProcess(), 0x20)       # NORMAL_PRIORITY_CLASS


def serve(root=ROOT, enqueue=None, post=hub_note, publish=hub_publish, out_root=None, now=None):
    """the trusted side, one process at a time: start what was asked, report what is back"""
    enqueue = enqueue or SQ.enqueue
    with SQ.single('door.lock') as mine:
        if not mine:
            return {'locked': True}
        started, reported = [], []
        for p, req in _docs('starting'):          # we hold the lock, so the pass that was queuing these died (a job limit)
            if req.get('retried'):
                try:
                    post(req.get('row'), 'RUNNER-DOOR could not queue it: the pass died twice while doing it; ask again later')
                except Exception as e:                            # noqa: BLE001
                    print('runner_door: a dead request could not be told: %s' % str(e)[:200])
            else:
                _write(door('requests', os.path.basename(p)), dict(req, retried=True))
            os.remove(p)
        waiting = _docs('requests')
        if waiting:
            normal_priority()
        for p, req in waiting:
            held = door('starting', os.path.basename(p))          # out of the queue before the slow part, kept until done
            os.makedirs(os.path.dirname(held), exist_ok=True)
            if _safe_replace(p, held) is False:
                continue    # still held in requests/: never start a run whose claim move did not land
            try:
                clean = dict(checked(req.get('name'), req.get('row'), req.get('sha'), req.get('files'), root),
                             agent=str(req.get('agent'))[:40], ship=[str(f) for f in req.get('ship') or []], at=req.get('at'))
                run = start(clean, root, enqueue)
            except (Exception, SystemExit) as e:                  # noqa: BLE001 - the asker is told, the tick goes on
                os.remove(held)
                print('runner_door: not queued: %s' % str(e)[:300])
                try:
                    if ROW_ID.match(str(req.get('row') or '')):
                        post(req['row'], 'RUNNER-DOOR could not queue it: %s' % str(e)[:300])
                except Exception as e2:                           # noqa: BLE001
                    print('runner_door: and its row could not be told: %s' % str(e2)[:200])
                continue
            _write(door('open', run['rid'] + '.json'), run)
            os.remove(held)
            started.append(run['rid'])
        folder = out_root or SQ.out_root()
        for p, run in _docs('open'):
            if os.path.isfile(os.path.join(folder, run['rid'], 'QUEUE_DONE.json')):
                normal_priority()                 # below normal, publishing the report ran past its time limit (12-07)
            age = (time.time() if now is None else now) - run['started']
            try:
                if os.path.isfile(os.path.join(folder, run['rid'], 'QUEUE_DONE.json')):
                    line, report = verdict(run, os.path.join(folder, run['rid']))
                    post(run['row'], '%s\nfull report: %s' % (line, publish(run, report)))
                elif age > GIVE_UP_S:
                    post(run['row'], 'RUNNER-DOOR run %s: no answer from the runners in %d h; run the tests another way'
                         % (run['rid'], GIVE_UP_S // 3600))
                else:
                    continue
            except Exception as e:                                # noqa: BLE001 - told again next tick, the others go on
                print('runner_door: run %s not reported: %s' % (run['rid'], str(e)[:200]))
                if age < 4 * GIVE_UP_S:
                    continue
            os.remove(p)
            reported.append(run['rid'])
        return {'started': started, 'reported': reported}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('cmd', choices=['run', 'status'])
    ap.add_argument('name', nargs='?')
    ap.add_argument('files', nargs='*')
    ap.add_argument('--row')
    ap.add_argument('--wt', default='.')
    ap.add_argument('--as', dest='agent')
    a = ap.parse_intermixed_args(argv)
    agent = b4l_run.agent_name(a.agent)
    if a.cmd == 'status':
        print('registered: %s. %s asked for %d run(s) in 24 h.' % (', '.join(sorted(REGISTRY)), agent, today(agent)))
        for kind, folder in (('waiting', 'requests'), ('on the runners', 'open')):
            for _p, d in _docs(folder):
                print('  %s: %s %s for %s by %s' % (kind, d.get('rid', ''), d.get('name'), d.get('row'), d.get('agent')))
        return 0
    try:
        req, n = request(a.name, a.row, a.wt, a.files, agent)
    except Refused as e:
        print('runner_door: refused: %s' % e, file=sys.stderr)
        return 2
    print('asked: %s, %d file(s), commit %s; the verdict lands as a note on %s. Your run %d in 24 h.'
          % (req['name'], len(req['files']), req['sha'][:8], req['row'], n))
    return 0


if __name__ == '__main__':
    sys.exit(main())
