#!/usr/bin/env python
"""project_snap_publish.py - THE PROJECT ROOM'S CODE, packed from one commit and published to the hub (engine, 2026-11-02).

A runner's setup (compute/fleet_kit/project_judge.py setup --snap) reads engine/current/kit/project-snap.md with engine's
runner key and writes <kit>/project_snap/<sha12>.tar.gz; every agent of rooms/project works on a copy of it.

What rides: the engine's Python at HEAD (PATHS below), no data. The admin, 11-02: "all our info is public ... stop making
our agents weak", so the code goes whole; only a file that holds a KEY SHAPE stays out (it is named, never printed).
The canary scorer stays out too: it holds the reference answers its judge scores against.

    python tools/project_snap_publish.py [--dry | --tar FILE | --via-box]
    --via-box   pack and upload on the box (vultr) from a throwaway worktree at this pushed HEAD, then record it here.
                11-04: the laptop's Wi-Fi sent about 52 KB/s, so the ~15 MB upload timed out at 600 s twice; the box did
                it in 12 s. The box has engine's hub token (~/.b4l_engine.token) and a clone of this repo.
    --no-record upload, but write no ~/B4L/agents/engine/project_snap.json (the box run; the laptop writes it)
"""
import argparse
import base64
import io
import json
import os
import re
import subprocess
import sys
import tarfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REL = 'engine/current/kit/project-snap.md'
SNAP_DONE = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'project_snap.json')     # the commit last published
# 11-05: the repo-root modules ride too (':(glob)*.py' is the top level only). Without safety_account.py the judge's engine ran
# with its safety overlay OFF, so 87 of 91 held kill tests carried golden numbers the real engine never gives.
PATHS = (':(glob)*.py', ':(glob)tools/*.py', ':(glob)engines/*.py', ':(glob)compute/*.py', ':(glob)compute/fleet_kit/*.py',
         ':(glob)compute/fleet_kit/room_lane/*.py', ':(glob)studies/*.py', ':(glob)tools/**/*.py',
         ':(glob)portfolio_sim/*.py')         # G4 (11-10): the fund simulator's cover cards need it in the agents' tree
NEVER = re.compile(r'^(compute/fleet_kit/canary_scorer/|tools/_archive/)')
sys.path.insert(0, os.path.join(ROOT, 'compute', 'fleet_kit'))
import room_ws as WS  # noqa: E402


def head():
    return subprocess.run(['git', '-C', ROOT, 'rev-parse', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip()


def pack(sha):
    """(tar.gz bytes, files kept, [names left out for a key shape])"""
    raw = subprocess.run(['git', '-C', ROOT, '-c', 'core.autocrlf=false', 'archive', '--format=tar', sha, '--', *PATHS],
                         capture_output=True, check=True).stdout
    out, kept, left = io.BytesIO(), 0, []
    with tarfile.open(fileobj=io.BytesIO(raw)) as src, tarfile.open(fileobj=out, mode='w:gz') as dst:
        for m in src.getmembers():
            if not m.isfile() or NEVER.match(m.name):
                continue
            data = src.extractfile(m).read()
            if WS.KEY_RE.search(data.decode('utf-8', 'replace')):
                left.append(m.name)
                continue
            ti = tarfile.TarInfo(m.name)
            ti.size, ti.mode, ti.mtime = len(data), 0o644, m.mtime
            dst.addfile(ti, io.BytesIO(data))
            kept += 1
    return out.getvalue(), kept, left


BOX_REPO = '~/engine_loop/repo'


def box_script(sha):
    """the shell the box runs: a detached worktree at sha, the upload, the worktree removed whatever happened"""
    wt = '/tmp/snapwt_%s' % sha[:12]
    return ('set -u; cd %s && git fetch -q origin master && git cat-file -e %s^{commit} || { echo "BOX: %s not on the box after a fetch"; exit 3; }\n'
            'git worktree remove --force %s 2>/dev/null; git worktree prune; git worktree add -q --detach %s %s || exit 4\n'
            'cd %s && python3 -B tools/project_snap_publish.py --no-record; rc=$?\n'
            'cd %s && git worktree remove --force %s; git worktree prune; exit $rc\n') % (
                BOX_REPO, sha, sha[:12], wt, wt, sha, wt, BOX_REPO, wt)


def read_box(said):
    """(files, matched) from the box run's lines"""
    m = re.search(r'^project snapshot \w+: (\d+) files', said, re.M)
    return (int(m.group(1)) if m else None), bool(re.search(r'^published .* read back MATCH$', said, re.M))


def record(sha, kept):
    os.makedirs(os.path.dirname(SNAP_DONE), exist_ok=True)
    json.dump({'commit': sha[:12], 'files': kept}, open(SNAP_DONE, 'w', encoding='utf-8'))


def via_box(sha):
    pushed = subprocess.run(['git', '-C', ROOT, 'branch', '-r', '--contains', sha], capture_output=True, text=True).stdout.strip()
    if not pushed:
        print('via-box: %s is not on any remote branch: push it first' % sha[:12])
        return 2
    r = subprocess.run(['ssh', '-o', 'ConnectTimeout=20', 'vultr', 'bash -s'], input=box_script(sha).encode('utf-8'),
                       capture_output=True, timeout=900)
    said = (r.stdout or b'').decode('utf-8', 'replace') + (r.stderr or b'').decode('utf-8', 'replace')
    print(said.strip()[-1500:])
    kept, ok = read_box(said)
    if r.returncode != 0 or not ok or kept is None:
        print('via-box: no MATCH read back (rc %s): nothing recorded' % r.returncode)
        return 1
    record(sha, kept)
    print('via-box: recorded %s, %d files, in %s' % (sha[:12], kept, SNAP_DONE))
    return 0


def selftest():
    ok = 0
    s = box_script('c353dfd957fa0000')
    assert 'worktree add -q --detach /tmp/snapwt_c353dfd957fa c353dfd957fa0000' in s and 'git fetch -q origin master &&' in s and '--no-record' in s, s; ok += 1
    assert s.rstrip().endswith('exit $rc') and s.count('worktree remove --force /tmp/snapwt_c353dfd957fa') == 2, s; ok += 1
    said = 'project snapshot c353dfd957fa: 2021 files, 11468272 bytes\npublished engine/current/kit/project-snap.md, read back MATCH\n'
    assert read_box(said) == (2021, True) and read_box(said.replace('MATCH', 'DIFFERS')) == (2021, False); ok += 1
    assert read_box('Traceback ...') == (None, False); ok += 1
    rode = set(subprocess.run(['git', '-C', ROOT, 'ls-files', '--', *PATHS], capture_output=True, text=True).stdout.split())
    eng = open(os.path.join(ROOT, 'engines', 'bull4life_backtest_alt_v1.py'), encoding='utf-8').read()
    need = {m + '.py' for m in re.findall(r'^\s*(?:from|import) (\w+)', eng, re.M) if os.path.isfile(os.path.join(ROOT, m + '.py'))}
    assert need and need <= rode, 'root modules the engine imports and the snapshot lacks: %s' % sorted(need - rode); ok += 1
    print('PROJECT_SNAP_PUBLISH SELFTEST: %d of %d' % (ok, ok))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--dry', action='store_true')
    ap.add_argument('--tar', metavar='FILE')
    ap.add_argument('--via-box', action='store_true')
    ap.add_argument('--no-record', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    sha = head()
    if a.via_box:
        return via_box(sha)
    tgz, kept, left = pack(sha)
    print('project snapshot %s: %d files, %d bytes%s' % (sha[:12], kept, len(tgz),
                                                         '; left out for a key shape: %s' % ', '.join(left) if left else ''))
    if a.tar:
        open(a.tar, 'wb').write(tgz)
        return 0
    if a.dry:
        return 0
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import fleet_lanes as F
    body = json.dumps({'sha': sha, 'files': kept, 'tgz': base64.b64encode(tgz).decode()})
    F.api('/api/artifacts', {'type': 'kit', 'slug': 'project-snap', 'title': 'project room code snapshot', 'body': body},
          timeout=600)                                    # ~15 MB of base64: the 30 s default timed out (11-04 20:3xZ)
    back = F.read_art(REL)
    same = back is not None and back.strip() == body
    print('published %s, read back %s' % (REL, 'MATCH' if same else 'DIFFERS'))
    if same and not a.no_record:  # project_cards picks targets from the tree the agents get (11-02: it read afb7fce0 109 commits on)
        record(sha, kept)
    return 0 if same else 1


if __name__ == '__main__':
    sys.exit(main())
