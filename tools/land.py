#!/usr/bin/env python3
"""land.py - put commits of the main checkout on origin/master the safe way (engine, 2026-11-01).

The landing procedure had four manual steps and one trap that bit on 11-01: a push chained behind `scan | tail -1 &&` goes through even when the scan has hits (tail always succeeds).
This tool does the whole thing and pushes ONLY when the scan gate printed exactly `HITS: 0`:

    1. fetch origin; in the clean worktree ~/B4L_work/engine_kitpub check out origin/master;
    2. cherry-pick the given commits (default: every commit of the main checkout not yet on origin/master, oldest first);
    3. run the scan gate (~/B4L/agents/engine/tools/scan_diff.py . origin/master HEAD) and read its output as TEXT: push only if a line equals `HITS: 0`;
    4. push HEAD:master; in the main checkout `git reset --keep origin/master` so it follows.
A scan with hits prints them and does NOT push: fix the text, commit again, run this tool again.

    python tools/land.py [<commit> ...]
    python tools/land.py --selftest
    python tools/land.py --no-evidence [<commit> ...]     EVID-ADMIT-1: skip the evidence, review AND trunk-smoke
                                                          gates (an emergency; the land line says the escape was used)
    python tools/land.py --canary-next                    name the next canary diff to slip into the review stream
    python tools/land.py --canary-result <id> <seat> <pass|reject>     record what the reviewer did with it

TRUNK-SMOKE (R-06, RELEASE-1209): a change under engines/, the loop or tools/ lands only after the landed tree's own
tools/trunk_smoke.py read the stage 2 trunk once and got rows. On 12-08 19:30Z an AUDIT-FIX refusal in engines/_wt_extra
made every trunk run raise and stage 2 judged nothing for 4 h (fixed in 40fe02e9c); this gate refuses that change at the
lander instead.

CANARY-LAND (row t_261202073225751e4a, from AIM RS114050 source S5, arXiv 2609.02246): an LLM review verdict must not
open the land gate alone. Two deterministic checks run after the evidence gate, on every land:
  PLANT rule - a commit that cites a review artifact (trailer line `review: <rel>`) must also carry `plant: <id>`, and
    the plant ledger (~/B4L_work/plant_runs.jsonl, written by whoever RAN the test - never by the reviewer) must show
    that id at this commit failing at base (rc not 0/4/5 - rc 4/5 is an errored run, not a red) and passing at HEAD
    (rc 0). A missing ledger only warns (the EVID-ADMIT-1 shape: an unavailable check never blames); a contradicted one
    refuses the land.
  SEAT rule - a reviewer seat that PASSed a canary (a known-bad diff, tools/land_canaries/) is suspended in
    ~/B4L_work/land_canaries.json until it rejects one; commits authored by a suspended seat are not landed.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

from trunk_gate import smoke_needed, trunk_smoke      # R-06: the stage 2 trunk gate, shared with engine_autoland
import main_sync                                      # E2-HALF-SYNC (t_2612092031097f07bd): one writer, half-sync healed

NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
MAIN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIT = os.path.expanduser('~/B4L_work/engine_kitpub')
SCAN = os.path.expanduser('~/B4L/agents/engine/tools/scan_diff.py')
CATALOG = os.environ.get('B4L_CATALOG') or os.path.join('C:' + os.sep, 'B4L', 'catalog.json')
PLANTS = os.path.expanduser('~/B4L_work/plant_runs.jsonl')           # the plant ledger (rc of every real run)
MAP_LOG = os.path.expanduser('~/B4L_work/land_map.jsonl')            # (forge, row t_26120306021754df8e) one line per
CANARY = os.path.expanduser('~/B4L_work/land_canaries.json')         # rotation index + suspended seats
CANARIES = os.path.join(MAIN, 'tools', 'land_canaries', 'canaries.jsonl')   # the known-bad defs, in-repo


def _gate_runner(args):
    """EVID-ADMIT-1: the gate asks git through THIS module's git(), never its own subprocess - so a test that fakes git
    (tools/test_land.py patches land.git and land.subprocess.run) never touches a real repo, and a real land still asks
    every checkout it names. `args` is the shape evidence_backing builds: [git, -C, <root>, <sub>, ...]."""
    if len(args) > 2 and args[1] == '-C':
        return git(args[2], *args[3:])
    return git(MAIN, *args[1:])


def evidence_gate(commits, stores=None, catalog=None, runner=None):
    """EVID-ADMIT-1 (row t_261202005759e97edf): (bad, warn) for the commits about to land. The landing checkout is asked
    first, then every checkout the catalog names, so a commit that lives only in ANOTHER local repo is not a lie (the
    false-blame trap: 15 of 16 blames were this tool's own error before per-repo routing). `bad` = a commit no checkout on
    this laptop has (the land refuses); `warn` = nothing here could be asked (never a refusal). Never raises."""
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        if here not in sys.path:
            sys.path.insert(0, here)
        import evidence_backing as EB
        pairs = stores if stores is not None else ([('here', MAIN)] + EB.load_stores(catalog or CATALOG))
    except Exception:                                            # noqa: BLE001 - no reader, no gate
        return [], [(c, 'the evidence gate is unavailable') for c in commits or ()]
    bad, warn = [], []
    runner = runner or _gate_runner
    for c in commits or ():
        try:
            st, where = EB.ref_state_wide(c, [], pairs, runner=runner)
        except Exception:                                        # noqa: BLE001 - one commit never stops the land
            warn.append((c, 'could not ask any checkout'))
            continue
        if st == 'missing':
            bad.append((c, 'no checkout on this laptop has it (%s)' % (where or 'the landing checkout')))
        elif st not in ('on master', 'branch only', 'exists'):
            warn.append((c, 'nothing here could be asked about it'))
    return bad, warn


def git(cwd, *a):
    r = subprocess.run(['git'] + list(a), cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace', **NOWIN)
    return r.returncode, ((r.stdout or '') + (r.stderr or '')).strip()


def clean_scan(text):
    """True only when one line of the scan output is exactly 'HITS: 0'"""
    return any(ln.strip() == 'HITS: 0' for ln in (text or '').splitlines())


def expand(args, revlist, topo=None):
    """BRANCH-WHOLE (engine 12-01): each argument -> the commits to cherry-pick, oldest first (pure but for revlist). A
    branch name used to be cherry-picked as ONE commit - its tip - so a branch of 3 commits conflicted (hero-live-sizing,
    whose tip needed the WIP commit before it) or, with a tip that applies alone, landed only part of the branch with no
    word. A ref with commits beyond origin/master now lands all of them, merges left out (a merge of master into the
    branch carries nothing new); a bare sha already on master, or one revlist cannot read, is passed through as given.
    revlist(ref) -> [sha] of `git rev-list --reverse --no-merges origin/master..<ref>`, or None when unreadable.
    LANDER-TOPO (atlas 12-01, forge's M-1 of ed828ad2): argument order is NOT commit order - with a revlist that
    answers a passthrough, the union could land a tip before its parents (the old selftest plant blessed exactly
    ['a2','a1','a3']). topo(shas) -> the same shas in commit order (ancestors first), or None when it cannot read;
    when given, the union is re-ordered by it, shas it does not know keeping their place at the end. Fail-open: a
    topo that fails leaves the list exactly as the arguments gave it - never worse than before."""
    out = []
    for a in args:
        got = revlist(a)
        for c in (got if got else [a]):
            if c not in out:
                out.append(c)
    if topo is not None and len(out) > 1:
        order = topo(out)
        if order:
            known = [c for c in order if c in out]
            out = known + [c for c in out if c not in known]
    return out


def pick_all(kit, commits, say=print):
    """cherry-pick every commit onto the kit's checked-out base -> (rc, skipped): 0 when all landed, 2 when one failed,
    and the (commit, subject) of each commit that carried NOTHING once picked.

    LAND-EMPTY-PICK (row t_261210103535a342af): 12-10 10:34Z a land exited 2 on 'The previous cherry-pick is now empty,
    possibly due to conflict resolution'. A branch that touches lines under 14 days old carries an extra READ-WHY commit
    (our edit hook writes it), and once picked that commit can hold nothing - our own hook made a commit our own lander
    could not take. An empty pick is now recorded and skipped, never a stopped land."""
    skipped = []
    for c in commits:
        # LANDER-FIT: a merge commit needs -m 1; a plain cherry-pick refuses it, so try the parent.
        rc, out = git(kit, 'cherry-pick', c)
        if rc and 'is a merge but no -m option was given' in (out or ''):
            rc, out = git(kit, 'cherry-pick', '-m', '1', c)
        if rc and 'is now empty' in (out or ''):
            subject = (git(kit, 'log', '-1', '--format=%s', c)[1] or '').strip() or c[:8]
            rc_skip, out_skip = git(kit, 'cherry-pick', '--skip')
            if not rc_skip:
                skipped.append((c, subject))
                say('cherry-pick %s skipped: empty after pick (%s)' % (c[:8], subject[:70]))
                continue
            say('cherry-pick %s: empty after pick and --skip failed: %s' % (c[:8], (out_skip or '')[-200:]))
            git(kit, 'cherry-pick', '--abort')            # a mid-pick kit would break the NEXT land
            return 2, skipped
        if rc:
            took = take_generated_base(conflicted_paths(kit=kit))      # GENERATED-LAND: a generated file never holds a land
            if took:
                say('cherry-pick %s: took the base copy of the generated %s' % (c[:8], ', '.join(took)))
                rc, staged = git(kit, 'diff', '--cached', '--name-only', 'HEAD')
                if (staged or '').strip():
                    rc, out = git(kit, '-c', 'core.editor=true', 'cherry-pick', '--continue')
                else:
                    rc, out = git(kit, 'cherry-pick', '--skip')   # its whole content was the stale map
                    if not rc:
                        say('cherry-pick %s skipped: its only content was the stale map' % c[:8])
            if rc:
                say('cherry-pick %s failed: %s' % (c[:8], (out or '')[-300:]))
                git(kit, 'cherry-pick', '--abort')
                return 2, skipped
    return 0, skipped


def land_line(n, head, skipped=False):
    """the line a land prints: the commit count, the landed head, and - when the escape was used - that it was."""
    return 'landed %d commit(s): %s%s' % (n, head, ' (--no-evidence: the evidence and review gates were skipped)' if skipped else '')


# ---------------------------------------------------------------- CANARY-LAND gates (row t_261202073225751e4a)
def commit_meta(commits, run=None):
    """[(commit, body, author)] read through this module's git() (the _gate_runner rule: a fake-git test never
    touches a real repo). An unreadable commit is carried with empty body/author - the gates then pass it (no
    citation, no blame); the evidence gate already refused commits that exist nowhere."""
    run = run or (lambda c: git(MAIN, 'show', '-s', '--format=%B\x1f%an', c))
    out = []
    for c in commits or ():
        try:
            rc, text = run(c)
        except Exception:                                          # noqa: BLE001 - a gate never crashes a land
            rc, text = 1, ''
        body, _, author = (text or '').partition('\x1f') if rc == 0 else ('', '', '')
        out.append((c, body, author.strip()))
    return out


def review_trailers(body):
    """{kind: value} for the trailing trailer lines `review: <rel>` / `plant: <id>` of a commit message (last
    paragraph only - the same rule git's own trailer parser uses)."""
    out = {}
    lines = (body or '').rstrip().splitlines()
    while lines and not lines[-1].strip():
        lines.pop()
    for ln in reversed(lines):
        if not ln.strip():
            break
        head, sep, val = ln.partition(':')
        if sep and head.strip().lower() in ('review', 'plant'):
            out.setdefault(head.strip().lower(), val.strip())
    return out


def read_jsonl(path):
    """[{...}] for the lines of a jsonl file, None when the file cannot be read (the EVID-ADMIT-1 shape:
    unavailable is a warning, never a blame). Bad lines are skipped."""
    try:
        with open(path, 'r', encoding='utf-8') as f:
            rows = []
            for ln in f:
                try:
                    d = json.loads(ln)
                    rows.append(d if isinstance(d, dict) else {})
                except ValueError:
                    continue
        return rows
    except OSError:
        return None


def plant_gate(meta, ledger):
    """(bad, warn) for the PLANT rule. `meta` is commit_meta()'s list, `ledger` the plant-run rows (or None when
    the file was unreadable). A commit that cites a review must show its plant RED at base and GREEN at HEAD in the
    ledger - the reviewer's word alone lands nothing. Fail-open only for the unreadable ledger."""
    bad, warn = [], []
    for c, body, _author in meta:
        tr = review_trailers(body)
        if 'review' not in tr:
            continue
        if 'plant' not in tr:
            bad.append((c, 'cites a review (%s) but no plant: trailer - an acceptance check must outrank the reviewer'
                        % (tr['review'][:40],)))
            continue
        if ledger is None:
            warn.append((c, 'the plant ledger is unavailable'))
            continue
        rows = [r for r in ledger if r.get('commit') == c and r.get('test') == tr['plant']]
        base = [r for r in rows if r.get('side') == 'base']
        head = [r for r in rows if r.get('side') == 'head']
        if not base:
            bad.append((c, 'plant %s was never run at base' % (tr['plant'],)))
        elif not any(int(r.get('rc', 0) or 0) not in (0, 4, 5) for r in base):
            rcs = sorted({int(r.get('rc', 0) or 0) for r in base})
            if rcs == [0]:
                bad.append((c, 'plant %s PASSES at base - it tests nothing' % (tr['plant'],)))
            else:
                bad.append((c, 'plant %s at base did not fail, it ERRORED (rc=%s) - an errored run is not a red'
                            % (tr['plant'], ','.join(str(x) for x in rcs))))
        if not head or not any(int(r.get('rc', -1)) == 0 for r in head):
            bad.append((c, 'plant %s does not pass at HEAD' % (tr['plant'],)))
    return bad, warn


def load_state(path=None):
    """the canary state {next: int, suspended: {seat: {...}}}; unreadable -> a fresh default (fail-open)."""
    try:
        with open(path or CANARY, 'r', encoding='utf-8') as f:
            st = json.load(f)
        if not isinstance(st, dict):
            raise ValueError
        st.setdefault('next', 0)
        st.setdefault('suspended', {})
        return st
    except (OSError, ValueError):
        return {'next': 0, 'suspended': {}}


def save_state(st, path=None):
    """write the state whole through a temp file (never half-applied)."""
    p = path or CANARY
    tmp = p + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(st, f, sort_keys=True)
    os.replace(tmp, p)


def canary_next(st, ids):
    """the next canary id (rotation over ids, oldest visit first); advances st['next']. [] when there is no canary."""
    if not ids:
        return None
    cid = sorted(ids)[int(st.get('next', 0) or 0) % len(ids)]
    st['next'] = int(st.get('next', 0) or 0) + 1
    return cid


def canary_record(st, cid, seat, verdict):
    """what a reviewer did with canary `cid`: a PASS suspends the seat (it rubber-stamped a known-bad diff); a
    reject/rework verdict restores its standing."""
    st.setdefault('suspended', {})
    if str(verdict or '').strip().lower() == 'pass':
        st['suspended'][str(seat).strip().lower()] = {'canary': cid, 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}
    else:
        st['suspended'].pop(str(seat).strip().lower(), None)
    return st


def seat_gate(meta, st):
    """bad entries for commits whose author seat stands SUSPENDED from passing a canary - until a lead looks."""
    bad = []
    susp = st.get('suspended') or {}
    for c, _body, author in meta:
        k = (author or '').strip().lower()
        if k and k in susp:
            bad.append((c, 'author %s is suspended: it passed canary %s on %s - a lead first'
                        % (author, susp[k].get('canary', '?'), susp[k].get('at', '?'))))
    return bad


MAP_FILE = 'master_builds/ENGINE_PANEL_MAP.md'


def map_due(changed):
    """PANEL-MAP-AUTO (forge, row t_261203035942df367a): the tool map is generated from every tool's own --selftest marker,
    so only a landing that touched a tool can make it stale."""
    return any(str(p).startswith('tools/') and str(p).endswith('.py') for p in changed or ())

GENERATED_LAND = (MAP_FILE,)          # GENERATED-LAND (forge, row t_261203062245f55cb0): generated, never hand-edited


def conflicted_paths(gitf=None, kit=None):
    """The paths a cherry-pick left unmerged, as git writes them. [] when the tree is clean (or git itself failed)."""
    rc, out = (gitf or git)(kit or KIT, 'diff', '--name-only', '--diff-filter=U')
    return [] if rc else [p for p in (out or '').split() if p.strip()]


def take_generated_base(paths, gitf=None, kit=None):
    """GENERATED-LAND (forge, row t_261203062245f55cb0): a generated file names the commit it was built at, so a branch that
    never touched master_builds/ENGINE_PANEL_MAP.md still carries an old copy of it and the land conflicts on that file
    (measured 12-03: forge/t_26120304573419c76c was refused with a conflict in the map although its commit touched only
    tools/engine_autoland.py). When EVERY conflicting path is generated, take the base copy - the landing's own refresh
    rewrites the file afterwards, so the branch's copy is never the truth - and let the cherry-pick go on. Any other
    conflict still refuses the land, unchanged. Returns the paths taken; [] when the conflict must stand."""
    paths = [p for p in (paths or ()) if str(p).strip()]
    gen = [p for p in paths if p in GENERATED_LAND]
    if not paths or len(gen) != len(paths):
        return []
    g = gitf or git
    kit = kit or KIT
    for p in gen:
        g(kit, 'checkout', 'HEAD', '--', p)
        g(kit, 'add', '--', p)
    return gen


def refresh_panel_map(kit, gitf=None, runmap=None, base='origin/master'):
    """(forge, row t_261203035942df367a): rebuild master_builds/ENGINE_PANEL_MAP.md in the land worktree and commit it WITH
    the land when the landing changed a tool. Three hand rebuilds in three days (253e8ad1, e94dcac6, 6dfc31bd) left master
    red each time, and every gate running test_panel_map_fresh.py failed meanwhile. Best effort: a failure is one printed
    line, never a refused land (a guard may not hold a landing). Returns '' when the map needed nothing."""
    gitf = gitf or git
    runmap = runmap or (lambda: subprocess.run(
        [sys.executable, os.path.join(kit, 'tools', 'panel_brief.py'), '--map'], cwd=kit, capture_output=True,
        text=True, encoding='utf-8', errors='replace', **NOWIN))
    try:
        rc, out = gitf(kit, 'diff', '--name-only', base, 'HEAD')
        if rc or not map_due((out or '').split()):
            return ''
        r = runmap()
        if getattr(r, 'returncode', 1):
            why = (getattr(r, 'stdout', '') or '') + (getattr(r, 'stderr', '') or '')
            return 'NOT refreshed (panel_brief --map failed): %s' % why.strip()[-160:]
        rc, out = gitf(kit, 'status', '--porcelain', '--', MAP_FILE)
        if rc or not (out or '').strip():
            return 'already fresh'
        gitf(kit, 'add', '--', MAP_FILE)
        rc, out = gitf(kit, '-c', 'user.name=land', '-c', 'user.email=land@b4l', 'commit', '-q', '-m',
                       'LAND-MAP: the tool map the landed tools changed (tools/panel_brief.py --map)')
        return ('refreshed and committed with the land' if rc == 0
                else 'NOT refreshed (commit failed): %s' % (out or '').strip()[-160:])
    except Exception as e:                                        # noqa: BLE001 - the map never blocks a land
        return 'NOT refreshed (%s)' % e


def record_map_state(msg, path=None, now=None):
    """(forge, row t_26120306021754df8e): a map refresh that failed must survive the run.

    The phone review of fc37ce8b: land.py printed 'tool map: NOT refreshed (...)' and the landing went on, so a stale
    tool map left no record anyone reads later - the next reader only saw a map that looked current. Rule 8 (no guard
    holds a landing) is why this RECORDS: it never raises, never returns a failing code, never touches the push. '' when
    there is nothing to say, and the one-line summary the caller prints otherwise."""
    if not msg:
        return ''
    row = {'at': now or time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'map': str(msg)[:300]}
    p = path or MAP_LOG
    try:
        d = os.path.dirname(p)
        if d and not os.path.isdir(d):
            os.makedirs(d, exist_ok=True)
        with open(p, 'a', encoding='utf-8') as f:
            f.write(json.dumps(row, sort_keys=True) + '\n')
    except Exception:                                        # noqa: BLE001 (a record never blocks a land)
        return ''
    return 'LAND-MAP-STALE %s' % str(msg)[:120]


def main(argv):
    skip_evid = '--no-evidence' in argv                        # EVID-ADMIT-1's escape, said in the land line
    argv = [a for a in argv if a != '--no-evidence']
    if argv[:1] == ['--canary-next']:
        defs = read_jsonl(CANARIES)
        ids = [str(r.get('id')) for r in (defs or []) if r.get('id')]
        st = load_state()
        cid = canary_next(st, ids)
        save_state(st)
        print(cid or 'no canaries defined')
        return 0
    if argv[:1] == ['--canary-result']:
        if len(argv) != 4:
            print('usage: land.py --canary-result <id> <seat> <pass|reject>')
            return 2
        st = load_state()
        canary_record(st, argv[1], argv[2], argv[3])
        save_state(st)
        print('canary %s: seat %s %s -> %s' % (argv[1], argv[2], argv[3].lower(),
                                               'SUSPENDED from auto-land' if argv[3].lower() == 'pass' else 'stands clean'))
        return 0
    if argv[:1] == ['--selftest']:
        n = [0]
        ok = [0]

        def ck(label, fn):                                       # one named check; a red never hides the rest
            n[0] += 1
            try:
                fn()
                ok[0] += 1
            except AssertionError as e:
                print('LAND PLANT FAIL %s: %s' % (label, e or 'assert'))

        def old_clean_scan():
            assert clean_scan('diff x\nHITS: 0\n') and not clean_scan('HITS: 3\nfile:1 a laptop path') and not clean_scan('') and not clean_scan('HITS: 0 files changed\n')
            assert not clean_scan('foo\nHITS: 10')

        ck('clean_scan', old_clean_scan)

        def old_branch_whole():
            rl = {'engine/x': ['a1', 'a2', 'a3'], 'f00d': None}.get
            assert expand(['engine/x'], rl) == ['a1', 'a2', 'a3'], 'a branch lands all its commits, oldest first'

        ck('BRANCH-WHOLE', old_branch_whole)

        def old_topo_mixed():
            rl = {'engine/x': ['a1', 'a2', 'a3'], 'f00d': None}.get
            tl = lambda cs: [c for c in ('a1', 'a2', 'a3') if c in cs]
            assert expand(['a2', 'engine/x'], rl, tl) == ['a1', 'a2', 'a3'], 'a mixed list lands commit order, not argument order'

        ck('LANDER-TOPO mixed', old_topo_mixed)

        def old_topo_passthrough():
            rl = {'engine/x': ['a1', 'a2', 'a3'], 'f00d': None}.get
            tl = lambda cs: [c for c in ('a1', 'a2', 'a3') if c in cs]
            assert expand(['f00d'], rl) == ['f00d'], 'a sha revlist cannot read passes through as given'
            assert expand(['a2', 'engine/x'], rl, lambda cs: None) == ['a2', 'a1', 'a3'], 'a topo that cannot read fails open to the old order'

        ck('LANDER-TOPO passthrough', old_topo_passthrough)

        def _fake_runner(mapping):
            def r(args):
                root = args[2] if len(args) > 2 and args[1] == '-C' else ''
                ent = mapping.get(root) or {}
                if 'rev-parse' in args:
                    return (0, 'ok') if ent.get('has') else (1, 'no such commit')
                return (1, '')                                   # merge-base: not on the master line
            return r

        def old_evid_other_repo():
            pairs = [('here', 'H:/here'), ('other', 'H:/other')]
            bad, _w = evidence_gate(['cafe1' * 8], stores=pairs,
                                    runner=_fake_runner({'H:/here': {'has': False}, 'H:/other': {'has': True}}))
            assert bad == [], 'a commit that lives only in the other local checkout passes (the false-blame trap)'

        ck('EVID-ADMIT other-repo', old_evid_other_repo)

        def old_evid_nowhere():
            pairs = [('here', 'H:/here'), ('other', 'H:/other')]
            bad, _w = evidence_gate(['cafe2' * 8], stores=pairs,
                                    runner=_fake_runner({'H:/here': {'has': False}, 'H:/other': {'has': False}}))
            assert [c for c, _why in bad] == ['cafe2' * 8], 'a commit no checkout on this laptop has is refused'

        ck('EVID-ADMIT nowhere', old_evid_nowhere)

        def old_evid_docs():
            assert '--no-evidence' in (__doc__ or ''), "the escape is documented in the tool's own usage"

        ck('EVID-ADMIT documented', old_evid_docs)

        def old_land_lines():
            assert land_line(2, 'abc') == 'landed 2 commit(s): abc', 'the plain land line'
            assert '--no-evidence' in land_line(2, 'abc', True), 'the escape is written into the land line'

        ck('land lines', old_land_lines)
        # CANARY-LAND plants (red on master: these functions do not exist there). AIM RS114050 S5: acceptance checks
        # outrank the reviewer, and a reviewer that passes a canary loses standing.
        def assert_trailers():
            tr = review_trailers('subject\n\nbody text: keep\nreview: atlas/current/review/x.md\nplant: t_land_1\n')
            assert tr == {'review': 'atlas/current/review/x.md', 'plant': 't_land_1'}, tr
            assert review_trailers('subject\n\nreview: a\n\nnot a trailer zone\n') == {}, 'trailers are the LAST paragraph'
            assert review_trailers('plain subject, no trailers') == {}

        ck('TRAILER parse', assert_trailers)

        def plant_no_trailer():
            bad, _w = plant_gate([('c1', 'subj\nreview: site/current/review/a.md\n', 'vega')], [])
            assert bad and bad[0][0] == 'c1' and 'no plant:' in bad[0][1], 'a review cite without a plant cite is refused'

        ck('PLANT review needs plant', plant_no_trailer)

        def plant_both_sides():
            ledger = [{'commit': 'c1', 'test': 't1', 'side': 'base', 'rc': 1},
                      {'commit': 'c1', 'test': 't1', 'side': 'head', 'rc': 0}]
            bad, warn = plant_gate([('c1', 'subj\nreview: r\nplant: t1\n', 'vega')], ledger)
            assert bad == [] and warn == [], 'a plant red at base and green at HEAD passes the gate'
            bad2, warn2 = plant_gate([('c9', 'subj\nreview: r\nplant: t1\n', 'vega')], ledger)
            assert bad2 and 'never run at base' in bad2[0][1], 'a different commit may not borrow the ledger row'

        ck('PLANT both sides', plant_both_sides)

        def plant_green_base():
            led0 = [{'commit': 'c1', 'test': 't1', 'side': 'base', 'rc': 0},
                    {'commit': 'c1', 'test': 't1', 'side': 'head', 'rc': 0}]
            bad, _w = plant_gate([('c1', 'subj\nreview: r\nplant: t1\n', 'vega')], led0)
            assert bad and 'tests nothing' in bad[0][1], 'a plant that passes at base tests nothing'
            led4 = [{'commit': 'c1', 'test': 't1', 'side': 'base', 'rc': 4},
                    {'commit': 'c1', 'test': 't1', 'side': 'head', 'rc': 0}]
            bad, _w = plant_gate([('c1', 'subj\nreview: r\nplant: t1\n', 'vega')], led4)
            assert bad and 'ERRORED' in bad[0][1], 'rc 4 (no tests ran) is an errored run, not a red (measured 12-02)'
            ledh = [{'commit': 'c1', 'test': 't1', 'side': 'base', 'rc': 1}]
            bad, _w = plant_gate([('c1', 'subj\nreview: r\nplant: t1\n', 'vega')], ledh)
            assert bad and 'not pass at HEAD' in bad[0][1], 'no green at HEAD refuses'

        ck('PLANT green-base / errored / no-head', plant_green_base)

        def plant_unavailable():
            bad, warn = plant_gate([('c1', 'subj\nreview: r\nplant: t1\n', 'vega')], None)
            assert bad == [] and warn, 'an unreadable ledger warns, it never blames (the EVID-ADMIT-1 shape)'
            bad, warn = plant_gate([('c1', 'plain subject\n', 'vega')], None)
            assert bad == [] and warn == [], 'a commit citing no review is untouched by the gate'

        ck('PLANT fail-open', plant_unavailable)

        def canary_rotation():
            st = {'next': 0, 'suspended': {}}
            got = [canary_next(st, ['b', 'a', 'c']) for _ in range(4)]
            assert got == ['a', 'b', 'c', 'a'], 'the canary rotation visits every known-bad diff'
            assert canary_next({'next': 0, 'suspended': {}}, []) is None, 'no canaries defined -> None, no crash'

        ck('CANARY rotation', canary_rotation)

        def canary_suspend():
            st = {'next': 0, 'suspended': {}}
            canary_record(st, 'a', 'Vega', 'pass')
            assert 'vega' in st['suspended'], 'a reviewer that PASSes a canary is suspended'
            bad = seat_gate([('c1', '', 'vega')], st)
            assert bad and 'suspended' in bad[0][1], 'a suspended seat lands nothing'
            canary_record(st, 'b', 'vega', 'reject')
            assert 'vega' not in st['suspended'], 'rejecting a canary restores standing'
            assert seat_gate([('c2', '', 'lyra')], st) == [], 'a clean seat passes'

        ck('CANARY suspend/restore', canary_suspend)

        def state_io():
            import tempfile
            with tempfile.TemporaryDirectory() as td:
                p = os.path.join(td, 'st.json')
                assert load_state(p) == {'next': 0, 'suspended': {}}, 'unreadable state is a fresh default'
                save_state({'next': 3, 'suspended': {'vega': {'canary': 'a'}}}, p)
                assert load_state(p) == {'next': 3, 'suspended': {'vega': {'canary': 'a'}}}, 'state round-trips'
                assert not os.path.exists(p + '.tmp'), 'the temp file is renamed, never left'

        ck('STATE file round-trip', state_io)

        def panel_map_auto():
            calls = []
            def fg(cwd, *a):
                calls.append(a)
                if a[:2] == ('diff', '--name-only'):
                    return 0, 'tools/new_tool.py\n'
                if a[:2] == ('status', '--porcelain'):
                    return 0, ' M ' + MAP_FILE + '\n'
                return 0, ''
            class R:
                returncode = 0
            msg = refresh_panel_map('H:/kit', gitf=fg, runmap=lambda: R())
            assert 'refreshed' in msg and any('commit' in a for a in calls), msg
            assert refresh_panel_map('H:/kit', gitf=lambda c, *a: (0, 'studies/x.md\n'), runmap=lambda: R()) == '', \
                'a landing that touched no tool rebuilds nothing'
            def boom():
                raise RuntimeError('no panel_brief here')
            assert 'NOT refreshed' in refresh_panel_map('H:/kit', gitf=fg, runmap=boom), 'a broken map step never blocks a land'
            assert map_due(['tools/x.py']) and map_due(['tools/test_x.py']) and not map_due(['studies/a.md'] or [])

        ck('PANEL-MAP-AUTO', panel_map_auto)

        def panel_map_stale_record():
            import tempfile
            with tempfile.TemporaryDirectory() as td:
                p = os.path.join(td, 'land_map.jsonl')
                assert record_map_state('', path=p) == '', 'a refreshed map writes no line'
                got = record_map_state('NOT refreshed (panel_brief --map failed): boom', path=p)
                assert got.startswith('LAND-MAP-STALE'), got
                lines = [l for l in open(p, encoding='utf-8') if l.strip()]
                rows = [json.loads(l) for l in lines]
                assert len(rows) == 1 and rows[0]['map'].startswith('NOT refreshed') and rows[0]['at'], rows
                record_map_state('NOT refreshed again', path=p)
                assert len([l for l in open(p, encoding='utf-8') if l.strip()]) == 2, 'every stale land is a line'
                assert record_map_state('NOT refreshed', path=td) == '', \
                    'a record that cannot be written never blocks a land'

        ck('PANEL-MAP-STALE record', panel_map_stale_record)
        def generated_map_conflict():
            seen = []
            def fg(cwd, *a):
                seen.append(a)
                if a[:3] == ('diff', '--name-only', '--diff-filter=U'):
                    return 0, MAP_FILE + '\n'
                return 0, ''
            assert conflicted_paths(gitf=fg, kit='H:/kit') == [MAP_FILE], 'the unmerged paths are read as git writes them'
            took = take_generated_base([MAP_FILE], gitf=fg, kit='H:/kit')
            assert took == [MAP_FILE], ('the generated map is taken from the base', took)
            assert ('checkout', 'HEAD', '--', MAP_FILE) in seen, ('the base copy is checked out', seen)
            assert ('add', '--', MAP_FILE) in seen, ('and staged, so the cherry-pick can continue', seen)
            seen[:] = []
            assert take_generated_base([MAP_FILE, 'tools/x.py'], gitf=fg, kit='H:/kit') == [], \
                'a conflict that includes a real file still refuses the land'
            assert not [a for a in seen if a and a[0] == 'checkout'], ('a real conflict is never touched', seen)
            assert take_generated_base([], gitf=fg, kit='H:/kit') == [], 'no conflict -> nothing to take'

        ck('GENERATED-LAND map conflict', generated_map_conflict)

        def trunk_paths():
            assert smoke_needed(['engines/x.py', 'docs/x.md']), 'engine/'
            assert smoke_needed(['tools/loop_v2.py']) and smoke_needed(['tools/any.py']), 'the loop and tools/'
            assert smoke_needed(['studies/stage2_ab.py']) and smoke_needed(['studies/multistart_survival.py']), 'stage 2'
            assert smoke_needed(['engines\\x.py']), 'git on Windows prints the repo separator'
            assert not smoke_needed(['docs/x.md', 'master_builds/ENGINE_PANEL_MAP.md', 'plans/x.md']), 'docs are free'
            assert not smoke_needed([]), 'an empty diff asks nothing'

        ck('TRUNK-SMOKE paths', trunk_paths)

        def trunk_refusal():
            tmp = tempfile.mkdtemp(prefix='land_smoke_')
            try:
                os.makedirs(os.path.join(tmp, 'tools'))
                with open(os.path.join(tmp, 'tools', 'trunk_smoke.py'), 'w', encoding='utf-8') as f:
                    f.write('')
                ok, why = trunk_smoke(tmp, run=lambda a, **k: subprocess.CompletedProcess(a, 0, 'TRUNK SMOKE OK\n', ''))
                assert ok and why == '', (ok, why)
                ok, why = trunk_smoke(tmp, run=lambda a, **k: subprocess.CompletedProcess(
                    a, 1, 'TRUNK SMOKE FAIL: judged one-sided split: ValueError: hi/lo split\n', ''))
                assert not ok and 'hi/lo split' in why, (ok, why)
                ok, why = trunk_smoke(os.path.join(tmp, 'gone'))
                assert ok and 'no tools/trunk_smoke.py' in why, (ok, why)
            finally:
                shutil.rmtree(tmp, ignore_errors=True)

        ck('TRUNK-SMOKE refusal', trunk_refusal)

        ck('GATES documented', lambda: (
            ('PLANT rule' in (__doc__ or '') and 'SEAT rule' in (__doc__ or '')
             and 'review gates were skipped' in land_line(1, 'x', True)) or 1 / 0))
        print('LAND SELFTEST: %d of %d' % (ok[0], n[0]))
        return 0 if ok[0] == n[0] else 1
    unknown = [a for a in argv if a.startswith('-')]
    if unknown:   # LAND-UNKNOWN-FLAG (engine 12-02): '--help' was read as a commit, 'landed' and reset the checkout it ran in
        print('NOT LANDED: unknown option(s) %s - the usage:\n%s' % (' '.join(unknown), next((p for p in (__doc__ or '').split('\n\n') if 'python tools/land.py' in p), '')))
        return 2
    git(MAIN, 'fetch', '-q', 'origin')
    def _revlist(ref):
        rc, out = git(MAIN, 'rev-list', '--reverse', '--no-merges', 'origin/master..' + ref)
        return out.split() if rc == 0 and out.strip() else None
    def _topo(shas):
        rc, out = git(MAIN, 'rev-list', '--reverse', '--topo-order', *shas, '--not', 'origin/master')
        return out.split() if rc == 0 and out.strip() else None
    commits = expand(argv, _revlist, _topo) if argv else git(MAIN, 'rev-list', '--reverse', 'origin/master..HEAD')[1].split()
    if not commits:
        print('nothing to land')
        return 0
    if not skip_evid:                                    # EVID-ADMIT-1: no land on a commit no checkout on this laptop has
        bad, warn = evidence_gate(commits)
        for c, why in warn[:3]:
            print('evidence: cannot check %s: %s' % (c[:12], why))
        if bad:
            print('NOT LANDED: %d commit(s) no checkout on this laptop has: %s'
                  % (len(bad), '; '.join('%s (%s)' % (c[:12], why) for c, why in bad[:5])))
            return 2
        # CANARY-LAND: the reviewer's word lands nothing alone - the plant ledger and the seat standing outrank it.
        meta = commit_meta(commits)
        pb, pwarn = plant_gate(meta, read_jsonl(PLANTS))
        sb = seat_gate(meta, load_state())
        for c, why in pwarn[:3]:
            print('plant: cannot check %s: %s' % (c[:12], why))
        refused = pb + sb
        if refused:
            print('NOT LANDED: the review gate refuses %d commit(s): %s'
                  % (len(refused), '; '.join('%s (%s)' % (c[:12], why) for c, why in refused[:5])))
            return 5
    if not os.path.isdir(KIT):     # KIT-MAKE (engine 11-30): a sweep had removed the folder and every land died on its cwd
        git(MAIN, 'worktree', 'prune')
        git(MAIN, 'worktree', 'add', '-q', '--detach', KIT, 'origin/master')
    git(KIT, 'fetch', '-q', 'origin')
    git(KIT, 'checkout', '-q', '--detach', 'origin/master')
    rc, empty = pick_all(KIT, commits)
    if rc:
        return rc
    map_msg = refresh_panel_map(KIT)                            # PANEL-MAP-AUTO: master's tool map can never go stale
    if map_msg:
        _stale = record_map_state(map_msg)
        print('tool map: %s%s' % (map_msg, (' | ' + _stale) if _stale else ''))
    if skip_evid:
        print('trunk smoke: skipped with --no-evidence (the escape says so in the land line)')
    else:                                                       # TRUNK-SMOKE (R-06): the landed tree reads stage 2's trunk once
        rc, out = git(KIT, 'diff', '--name-only', 'origin/master', 'HEAD')
        if rc:
            print('trunk smoke: cannot read the landed paths (%s)' % ((out or 'git failed')[-200:],))
        elif smoke_needed((out or '').split()):
            if not os.path.isfile(os.path.join(KIT, 'engines', 'bull4life_backtest_alt_v1.py')):
                # TRUNK-SMOKE (R-06): a worktree made from the sparse main checkout copies its sparse config, and the smoke
                # cannot read engines/ there. Complete this worktree's own checkout once; the main checkout is never touched.
                git(KIT, 'sparse-checkout', 'disable')
            ok, why = trunk_smoke(KIT)
            if not ok:
                print('NOT LANDED: the stage 2 trunk smoke failed (R-06: a change under engines/, the loop or tools/ '
                      'must not break the live trunk):\n' + ((why or 'no reason given')[-1200:]))
                git(KIT, 'reset', '-q', '--hard', 'origin/master')
                return 6
            print('trunk smoke: the stage 2 trunk read passes')
    r = subprocess.run([sys.executable, SCAN, '.', 'origin/master', 'HEAD'], cwd=KIT, capture_output=True, text=True, encoding='utf-8', errors='replace', **NOWIN)
    text = (r.stdout or '') + (r.stderr or '')
    if not clean_scan(text):
        print('NOT PUSHED: the scan gate has hits:\n' + text[-1500:])
        return 3
    rc, out = git(KIT, 'push', '-q', 'origin', 'HEAD:master')
    if rc:
        print('push refused: %s (fetch, redo the cherry-pick on the new tip)' % out[-300:])
        return 4
    # E2-HALF-SYNC (t_2612092031097f07bd): the follow step used to be a bare `fetch` + `reset --keep` whose result was
    # not read: a half-sync left by a killed writer (origin/master's files untracked, HEAD older) made the reset refuse
    # and said nothing, and every later sync then refused with "untracked working tree files would be overwritten".
    # sync_main takes the one-writer lock, heals a half-sync, resets --keep exactly as before, and reports.
    git(MAIN, 'fetch', '-q', 'origin')
    rep = main_sync.sync_main(MAIN, reset=lambda m: git(MAIN, 'reset', '-q', '--keep', m))
    print('  main checkout follows origin/master: %s' % ('yes' if rep['ok'] else 'NO - ' + rep['why']))
    if rep.get('healed') and rep['healed'].get('removed'):
        print('  healed %d half-sync file(s) first: %s' % (len(rep['healed']['removed']),
                                                           ', '.join(rep['healed']['removed'][:5])))
    for c, subject in empty:
        print('  skipped %s: empty after pick (%s)' % (c[:8], subject[:80]))
    print(land_line(len(commits) - len(empty), git(MAIN, 'log', '--oneline', '-1')[1][:80], skip_evid))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
