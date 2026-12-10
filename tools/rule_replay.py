#!/usr/bin/env python3
"""rule_replay.py - a playbook rule is admitted by REPLAY evidence, not by votes.

RULE-ADMIT-BY-REPLAY (row t_261203024606654404, facts 113/116/117 of study t_2612011919261f33e5).
The fleet already audits the playbook after the fact (tools/playbook_audit.py: DAEDALUS ">= 2 helpful" admission,
PEAM merge/discard, coverage of recurring failures) and keeps or reverts a landed fix (tools/rsi_keep_revert.py),
but NOTHING replays a task set with and without a candidate rule, so a rule is admitted on votes and its
exposure is never measured. This is that gate, and the one thing it refuses to do is guess.

THE RULE IT APPLIES (the row's own words): keep a rule only if k=3 replays improve the NET PASS COUNT by >= 2 with no
task worse beyond tolerance, and prune a live rule only when its removal costs nothing. Two additions the source study
names and a vote count cannot see:

  * exposure: a rule that never FIRED in its own arm has no evidence, however the table scores (a rule can only help
    a task it reached).
  * the harness's own noise band: a deterministic check replays to the same answer, a flaky one does not, so a gain
    that does not clear the OFF arm's own disagreement is not a gain.

TWO REAL VERBS (no invented data anywhere in this file):

    python tools/rule_replay.py --replay-checks rows.jsonl --out off.jsonl -k 3 [--limit N] [--timeout 900]
        Replay every board row's own check record (evidence type "check": cmd, exit, dir, at) k times in its folder,
        write one line per (task, arm=off, run) - pass is exit 0 - and print the noise band those replays measure.
        A row with no check record, or a folder that is gone on this machine, is SKIPPED and named: never a pass.

    python tools/rule_replay.py --gate table.jsonl [--rule TEXT] [--min-gain 2] [--tol 1] [-k 3]
        Decide admit / reject / prune from a table holding BOTH arms ({"task", "arm": "on"|"off", "run", "pass",
        "fired"}), and print the deciding numbers. A table missing an arm or a run cannot decide: exit 2, named.

EXIT: 0 a decision was reached as asked (admit, keep, or prune), 1 refused (rejected), 2 the table cannot
decide. Nothing here prints a key or a path with a user name; every path it prints is the one it was given.

    python tools/rule_replay.py --selftest        the gate's own checks, including the counterexamples below
"""
import argparse
import json
import math
import os
import subprocess
import sys

MIN_GAIN = 2          # net pass count a rule must add over the replays
TOLERANCE = 1         # tasks allowed to be worse with the rule in place
K_DEFAULT = 3         # replays per arm
ARMS = ('off', 'on')


# ---------------------------------------------------------------- table reading
def read_table(path):
    """[(task, arm, run, passed, fired)] from a JSONL table; a malformed line is a refusal, not a skip.
    A repeated (task, arm, run) is a refusal too: a table must never silently overwrite one run with
    another and let file order decide a disagreement."""
    rows = []
    seen = set()
    with open(path, encoding='utf-8') as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            try:
                rec = json.loads(line)
            except ValueError as e:
                raise ValueError('%s:%d not JSON (%s)' % (path, i, e))
            for key in ('task', 'arm', 'run', 'pass'):
                if key not in rec:
                    raise ValueError('%s:%d has no %r' % (path, i, key))
            if rec['arm'] not in ARMS:
                raise ValueError('%s:%d arm %r is not one of %s' % (path, i, rec['arm'], '/'.join(ARMS)))
            key = (str(rec['task']), rec['arm'], int(rec['run']))
            if key in seen:
                raise ValueError('%s:%d repeats (task, arm, run) %r' % (path, i, key))
            seen.add(key)
            rows.append((str(rec['task']), rec['arm'], int(rec['run']), bool(rec['pass']),
                         bool(rec.get('fired'))))
    if not rows:
        raise ValueError('%s holds no replay rows' % path)
    return rows


def _by_arm(rows):
    """{arm: {task: {run: passed}}} and {arm: {task: fired}}."""
    passes = {a: {} for a in ARMS}
    fired = {a: {} for a in ARMS}
    for task, arm, run, passed, did_fire in rows:
        passes[arm].setdefault(task, {})[run] = passed
        if did_fire:
            fired[arm][task] = True
    return passes, fired


def majority(runs):
    """True when more than half of the replays passed; None on a tie (a tie is not a pass)."""
    yes = sum(1 for r in runs.values() if r)
    no = len(runs) - yes
    if yes == no:
        return None
    return yes > no


def noise_band(passes):
    """the OFF arm's own disagreement: how many tasks do not replay to the same answer within their runs."""
    band = 0
    for task, runs in passes.get('off', {}).items():
        answers = {bool(r) for r in runs.values()}
        if len(answers) > 1:
            band += 1
    return band


# ---------------------------------------------------------------- the gate
def gate(rows, min_gain=MIN_GAIN, tolerance=TOLERANCE, k=K_DEFAULT, prune=False, keep=False):
    """{'verdict', 'why', 'numbers'} - the deciding numbers always, an invented verdict never."""
    passes, fired = _by_arm(rows)
    off, on = passes['off'], passes['on']
    tasks = sorted(set(off) | set(on))
    missing = []
    for task in tasks:
        for arm in ARMS:
            runs = passes[arm].get(task) or {}
            if len(runs) < k:
                missing.append('%s/%s has %d of %d replays' % (task, arm, len(runs), k))
    if missing:
        return {'verdict': 'undecidable', 'why': 'both arms are required; %s' % '; '.join(missing[:6]),
                'numbers': {}, 'exit': 2}

    off_pass = sum(1 for t in tasks if majority(off[t]) is True)
    on_pass = sum(1 for t in tasks if majority(on[t]) is True)
    gain = on_pass - off_pass
    worse = [t for t in tasks if majority(off[t]) is True and majority(on[t]) is False]
    ties = [t for t in tasks if majority(off[t]) is None or majority(on[t]) is None]
    band = noise_band(passes)
    numbers = {'tasks': len(tasks), 'off_pass': off_pass, 'on_pass': on_pass, 'gain': gain,
               'worse': len(worse), 'tolerance': tolerance, 'min_gain': min_gain,
               'noise_band': band, 'ties': len(ties), 'fired_in_on': len(fired['on']),
               'fired_in_off': len(fired['off'])}

    if prune:
        # a live rule is pruned only when taking it away costs nothing: no task loses a pass and the arm without
        # it does no better. A rule that fired but moved nothing is the fleet's commonest dead weight (the audit
        # counts the lines that never surface), so firing is reported, never a reason to keep it.
        kept = gain <= 0 and not worse
        verdict = 'prune' if kept else 'keep'
        why = ('removal costs nothing: gain %+d, %d task(s) worse, the rule fired on %d task(s) of its off arm'
               % (gain, len(worse), len(fired['off'])) if kept else
               'removal would cost: gain %+d, %d task(s) worse, %d firing(s) in the off arm'
               % (gain, len(worse), len(fired['off'])))
        return {'verdict': verdict, 'why': why, 'numbers': numbers, 'exit': 0 if kept else 1}

    if not fired['on']:
        why = 'the rule never fired in its own arm: a rule cannot be credited for a task it never reached'
    elif gain < min_gain:
        why = 'net pass gain %+d is below the bar of +%d' % (gain, min_gain)
    elif len(worse) > tolerance:
        why = '%d task(s) are worse with the rule, over the tolerance of %d' % (len(worse), tolerance)
    elif gain <= band:
        why = 'gain %+d does not clear the harness noise band (%d task(s) in the off arm do not replay to one answer)' % (gain, band)
    elif ties:
        why = 'the gain clears the bar but %d task(s) replay to a tie, which is not a pass' % len(ties)
    else:
        return {'verdict': 'admit', 'why': 'gain %+d over %d replays, %d task(s) worse (tolerance %d), %d firing(s), noise band %d'
                % (gain, k, len(worse), tolerance, len(fired['on']), band), 'numbers': numbers, 'exit': 0}
    if keep:
        return {'verdict': 'keep', 'why': why, 'numbers': numbers, 'exit': 0}
    return {'verdict': 'reject', 'why': why, 'numbers': numbers, 'exit': 1}


# ---------------------------------------------------------------- the replay
def check_records(path):
    """board rows that carry their own check: [(task, cmd, folder)]; anything else is skipped and named.

    Two conventions are real on the board and both are read: a PART row carries its check on the row itself
    ("check" + "check_dir"), and a done row may carry a {"type": "check", "cmd", ...} evidence record.
    """
    kept, skipped = [], []
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            row = json.loads(line)
            task = str(row.get('id') or row.get('task') or '?')
            cmd = row.get('check')
            folder = row.get('check_dir') or row.get('dir')
            if not cmd:
                rec = None
                for ev in row.get('evidence') or []:
                    if isinstance(ev, dict) and ev.get('type') == 'check' and ev.get('cmd'):
                        rec = ev
                        break
                if rec is not None:
                    cmd = rec['cmd']
                    folder = rec.get('check_dir') or rec.get('dir') or folder
            if not cmd:
                skipped.append((task, 'no check on the row and no check record'))
            elif not folder:
                skipped.append((task, 'its check names no folder'))
            else:
                kept.append((task, cmd, folder))
    return kept, skipped


def replay_checks(path, k=K_DEFAULT, out=None, limit=None, timeout=900):
    """run each check k times in its own folder; one table line per (task, off, run). Returns the rows."""
    kept, skipped = check_records(path)
    for task, why in skipped:
        print('skip %s: %s' % (task, why))
    if limit:
        kept = kept[:limit]
    rows, band = [], 0
    for task, cmd, folder in kept:
        folder = os.path.expanduser(folder)
        if not os.path.isdir(folder):
            print('skip %s: its folder is not on this machine (%s)' % (task, folder))
            continue
        seen = []
        for run in range(1, k + 1):
            try:
                got = subprocess.run(cmd, shell=True, cwd=folder, timeout=timeout,
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                passed = got.returncode == 0
            except subprocess.TimeoutExpired:
                passed = False
                print('timeout %s run %d after %ds' % (task, run, timeout))
            seen.append(passed)
            rows.append({'task': task, 'arm': 'off', 'run': run, 'pass': passed, 'fired': False})
        if len(set(seen)) > 1:
            band += 1
            print('flaky %s: replays %s' % (task, seen))
        else:
            print('%s %s x%d' % ('pass' if seen[0] else 'FAIL', task, k))
    if out:
        with open(out, 'w', encoding='utf-8', newline='\n') as f:
            for rec in rows:
                f.write(json.dumps(rec, sort_keys=True) + '\n')
        print('wrote %s: %d rows' % (out, len(rows)))
    print('NOISE BAND: %d of %d task(s) do not replay to one answer' % (band, len(rows) // k if k else 0))
    return rows


# ---------------------------------------------------------------- selftest
def _table(**tasks):
    """a table from task -> (off answers, on answers, fired): [1,1,1] is three passes; fired may be
    (off_fired, on_fired) when the arms differ."""
    rows = []
    for task, (off, on, fired) in tasks.items():
        f_off, f_on = fired if isinstance(fired, tuple) else (fired, fired)
        for i, p in enumerate(off, 1):
            rows.append((task, 'off', i, bool(p), bool(f_off)))
        for i, p in enumerate(on, 1):
            rows.append((task, 'on', i, bool(p), bool(f_on)))
    return rows


def selftest():
    checks = []

    def ok(name, cond):
        checks.append((name, bool(cond)))

    # the counterexample a vote count cannot see: +1 net gain bought with two tasks going worse is refused
    t = _table(a=([1, 1, 1], [0, 0, 0], True), b=([1, 1, 1], [0, 0, 0], True),
               c=([0, 0, 0], [1, 1, 1], True), d=([0, 0, 0], [1, 1, 1], True),
               e=([0, 0, 0], [1, 1, 1], True), f=([1, 1, 1], [1, 1, 1], True))
    g = gate(t)
    ok('a +1 gain bought with two worse tasks is refused',
       g['verdict'] == 'reject' and g['numbers']['gain'] == 1 and g['numbers']['worse'] == 2)
    ok('the gate prints the counting numbers', g['numbers']['tasks'] == 6 and g['numbers']['tolerance'] == 1)

    # a clean +2 with nothing worse is admitted
    t2 = _table(a=([0, 0, 0], [1, 1, 1], True), b=([0, 0, 0], [1, 1, 1], True), c=([1, 1, 1], [1, 1, 1], True))
    ok('+2 and nothing worse is admitted', gate(t2)['verdict'] == 'admit')
    ok('no task is worse when every task keeps its answer', gate(t2)['numbers']['worse'] == 0)

    # the rule never fired: no credit
    t3 = _table(a=([0, 0, 0], [1, 1, 1], False), b=([0, 0, 0], [1, 1, 1], False))
    ok('a rule that never fired is refused', gate(t3)['verdict'] == 'reject'
       and 'never fired' in gate(t3)['why'])

    # a flaky harness cannot justify a gain that does not clear its own disagreement
    t4 = _table(a=([1, 1, 0], [1, 1, 1], True), b=([1, 1, 0], [1, 1, 1], True),
                c=([0, 0, 0], [1, 1, 1], True), d=([0, 0, 0], [1, 1, 1], True),
                e=([0, 0, 0], [0, 0, 0], True))
    g4 = gate(t4)
    ok('the noise band is measured from the off arm', g4['numbers']['noise_band'] == 2)
    ok('the gain clears the bar of +2', g4['numbers']['gain'] == 2)
    ok('a gain inside the noise band is refused', g4['verdict'] == 'reject' and 'noise band' in g4['why'])

    # the gain clears the bar but two tasks go worse: the regression branch alone refuses it
    t8 = _table(a=([1, 1, 1], [1, 1, 1], True), b=([1, 1, 1], [0, 0, 0], True), c=([1, 1, 1], [0, 0, 0], True),
                d=([0, 0, 0], [1, 1, 1], True), e=([0, 0, 0], [1, 1, 1], True),
                f=([0, 0, 0], [1, 1, 1], True), g=([0, 0, 0], [1, 1, 1], True))
    g8 = gate(t8)
    ok('a +2 gain over two worse tasks is refused', g8['verdict'] == 'reject'
       and g8['numbers']['gain'] == 2 and g8['numbers']['worse'] == 2 and 'worse' in g8['why'])

    # one arm missing: undecidable, exit 2, never a guess
    t5 = [('a', 'off', 1, True, False), ('a', 'off', 2, True, False), ('a', 'off', 3, True, False)]
    g5 = gate(t5)
    ok('a table with no on arm is undecidable', g5['verdict'] == 'undecidable' and g5['exit'] == 2)
    ok('fewer than k replays is undecidable', gate([('a', 'off', 1, True, False), ('a', 'on', 1, True, True)])['exit'] == 2)

    # a tie is not a pass
    ok('a 1-1 tie is not a pass', majority({1: True, 2: False}) is None)
    ok('2 of 3 is a pass', majority({1: True, 2: False, 3: True}) is True)

    # prune: removal costs nothing only when nothing is lost
    t6 = _table(a=([1, 1, 1], [1, 1, 1], False))
    ok('a rule whose removal loses nothing is pruned', gate(t6, prune=True)['verdict'] == 'prune')
    t10 = _table(a=([1, 1, 1], [1, 1, 1], True), b=([0, 0, 0], [0, 0, 0], True))
    g10 = gate(t10, prune=True)
    ok('a rule that fired but moved nothing is pruned', g10['verdict'] == 'prune'
       and g10['numbers']['fired_in_off'] == 2)
    t11 = _table(a=([1, 1, 1], [0, 0, 0], True), b=([0, 0, 0], [0, 0, 0], True))
    ok('a rule that adds a pass somewhere else cannot be pruned away', gate(t11, prune=True)['verdict'] == 'keep')
    t7 = _table(a=([1, 1, 1], [0, 0, 0], True))
    ok('a rule whose removal costs a pass is kept', gate(t7, prune=True)['verdict'] == 'keep')
    t12 = _table(a=([0, 0, 0], [1, 1, 1], True), b=([0, 0, 0], [1, 1, 1], True))
    g12 = gate(t12, prune=True)
    ok('a rule whose removal costs two passes is kept', g12['verdict'] == 'keep' and g12['numbers']['gain'] == 2)
    t9 = _table(a=([1, 1, 1], [0, 0, 0], (False, False)))
    ok('a rule that never fired but whose removal costs a pass is kept', gate(t9, prune=True)['verdict'] == 'keep')

    # helpers for the F-legs
    def raises(exc, fn):
        try:
            fn()
        except exc:
            return True
        return False

    # F1 :113 thin table unpinned at exactly k-1 runs per arm -> undecidable, exit 2
    thin = [('a', 'off', 1, True, False), ('a', 'off', 2, True, False),
            ('a', 'on', 1, True, False), ('a', 'on', 2, True, False)]
    gf1 = gate(thin)
    ok('exactly k-1 replays per arm is undecidable, exit 2', gf1['verdict'] == 'undecidable' and gf1['exit'] == 2)

    # F2 :78 a repeated (task, arm, run) refuses to overwrite (ValueError)
    import tempfile
    dup = tempfile.mktemp(prefix='rr_dup_', suffix='.jsonl')
    with open(dup, 'w', encoding='utf-8') as f:
        f.write(json.dumps({'task': 'a', 'arm': 'off', 'run': 1, 'pass': True}) + '\n')
        f.write(json.dumps({'task': 'a', 'arm': 'off', 'run': 1, 'pass': False}) + '\n')
    ok('a repeated (task, arm, run) raises ValueError', raises(ValueError, lambda: read_table(dup)))

    bad_arm = tempfile.mktemp(prefix='rr_badarm_', suffix='.jsonl')
    with open(bad_arm, 'w', encoding='utf-8') as f:
        f.write(json.dumps({'task': 'a', 'arm': 'weird', 'run': 1, 'pass': True}) + '\n')
    ok('a bad arm name raises ValueError', raises(ValueError, lambda: read_table(bad_arm)))

    missing_key = tempfile.mktemp(prefix='rr_missing_', suffix='.jsonl')
    with open(missing_key, 'w', encoding='utf-8') as f:
        f.write(json.dumps({'task': 'a', 'arm': 'off', 'run': 1}) + '\n')
    ok('a missing key raises ValueError', raises(ValueError, lambda: read_table(missing_key)))

    # F3 :213 replay_checks: exit 0 -> pass true, exit 3 -> pass false, all under a tmp path
    rd = tempfile.mkdtemp(prefix='rr_')
    recs = os.path.join(rd, 'rows.jsonl')
    with open(recs, 'w', encoding='utf-8') as f:
        f.write(json.dumps({'id': 't1', 'check': 'python -c "raise SystemExit(0)"', 'check_dir': rd}) + '\n')
        f.write(json.dumps({'id': 't2', 'check': 'python -c "raise SystemExit(3)"', 'check_dir': rd}) + '\n')
    out = os.path.join(rd, 'off.jsonl')
    rows = replay_checks(recs, k=1, out=out)
    ok('replay_checks exit 0 writes pass true', rows[0]['pass'] is True)
    ok('replay_checks exit 3 writes pass false', rows[1]['pass'] is False)

    # F4 :30 prune exit codes: prune kept -> rc 0; prune not kept -> rc 1
    ok('prune kept reaches rc 0', gate(t6, prune=True)['exit'] == 0)
    ok('prune not kept reaches rc 1', gate(t7, prune=True)['exit'] == 1)

    bad = 0
    for name, passed in checks:
        print('%s %s' % ('ok  ' if passed else 'FAIL', name))
        bad += 0 if passed else 1
    print('RULE_REPLAY SELFTEST: %d of %d' % (len(checks) - bad, len(checks)))
    return 1 if bad else 0


# ---------------------------------------------------------------- main
def main(argv=None):
    ap = argparse.ArgumentParser(description='admit a playbook rule by replay evidence, never by votes')
    ap.add_argument('--replay-checks', metavar='ROWS.jsonl')
    ap.add_argument('--gate', metavar='TABLE.jsonl')
    ap.add_argument('--out', metavar='OFF.jsonl')
    ap.add_argument('--rule', metavar='TEXT', default='')
    ap.add_argument('-k', type=int, default=K_DEFAULT)
    ap.add_argument('--min-gain', type=int, default=MIN_GAIN)
    ap.add_argument('--tol', type=int, default=TOLERANCE)
    ap.add_argument('--prune', action='store_true')
    ap.add_argument('--keep', action='store_true')
    ap.add_argument('--limit', type=int)
    ap.add_argument('--timeout', type=int, default=900)
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.replay_checks:
        try:
            replay_checks(a.replay_checks, k=a.k, out=a.out, limit=a.limit, timeout=a.timeout)
        except (OSError, ValueError) as e:
            print('rule_replay: %s' % e)
            return 2
        return 0
    if a.gate:
        try:
            rows = read_table(a.gate)
        except (OSError, ValueError) as e:
            print('rule_replay: %s' % e)
            return 2
        got = gate(rows, min_gain=a.min_gain, tolerance=a.tol, k=a.k, prune=a.prune, keep=a.keep)
        if a.rule:
            print('rule: %s' % a.rule)
        print('VERDICT %s: %s' % (got['verdict'].upper(), got['why']))
        print('numbers: %s' % json.dumps(got['numbers'], sort_keys=True))
        return got['exit']
    ap.print_help()
    return 2


if __name__ == '__main__':
    sys.exit(main())
