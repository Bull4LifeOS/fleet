#!/usr/bin/env python
"""review_judge.py - the REVIEW ROOM's judge, by code (engine 53039 item 5, engine_helper, 10-15).

A review task is judged by the deliverable's own checks, never by an agent's opinion of its answer. A deliverable
names each of its checks on its own line, in its file under master_builds/review/:

    CHECK: <id> | <command>

The judge runs each command from the repository root (with a time limit), and reports one line per check and the
counts: PASS (exit 0) and FAIL (any other exit, or the time limit). A check that is only prose is not a check: the
deliverable's clauses are read by the reviewer, the judge counts only the lines above.

    python tools/review_judge.py judge <deliverable.md> [--timeout 60] [--out result.json]
    python tools/review_judge.py scan [--dir master_builds/review]     how many deliverables name checks, and how many
    python tools/review_judge.py selftest

Read-only checks only: a CHECK line must not move money, touch the bot, or change a live service. The judge does not
know which commands are safe; the reviewer who writes the CHECK line does, and a review of a CHECK line counts as a
rating of the deliverable, not as a gate.
"""
import argparse, json, os, re, subprocess, sys, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
# a runner's copy of this file sits in the kit, not in the suite: it sets B4L_REPO (the suite) and B4L_REVIEW_DIR
REPO = os.environ.get('B4L_REPO') or os.path.dirname(HERE)
REVIEW_DIR = os.environ.get('B4L_REVIEW_DIR') or os.path.join(REPO, 'master_builds', 'review')
CHECK_RE = re.compile(r'^\s*CHECK:\s*([^|\n]+?)\s*\|\s*(.+?)\s*$', re.M)


def checks_in(path):
    """(id, command) for each CHECK line of a deliverable file, in file order."""
    with open(path, encoding='utf-8') as f:
        return CHECK_RE.findall(f.read())


def run_check(cid, cmd, timeout):
    t0 = time.time()
    try:
        p = subprocess.run(cmd, shell=True, cwd=REPO, timeout=timeout, capture_output=True, text=True, encoding='utf-8', errors='replace')
        code, tail = p.returncode, (p.stdout + p.stderr).strip().splitlines()[-1:] or ['']
    except subprocess.TimeoutExpired:
        code, tail = None, ['time limit %ds' % timeout]
    secs = round(time.time() - t0, 1)
    verdict = 'PASS' if code == 0 else 'FAIL'
    return {'id': cid, 'verdict': verdict, 'exit': code, 'secs': secs, 'last_line': tail[0][:200]}


def judge(path, timeout):
    rows = [run_check(cid, cmd, timeout) for cid, cmd in checks_in(path)]
    passed = sum(1 for r in rows if r['verdict'] == 'PASS')
    return {'deliverable': os.path.basename(path), 'checks': rows, 'pass': passed, 'fail': len(rows) - passed}


DELIVERABLE_RE = re.compile(r'^DELIVERABLE:\s*([A-Za-z0-9][A-Za-z0-9-]{0,30})\s*$', re.M)


def task_deliverable(answer_path, review_dir):
    """The deliverable a room task names: the answer's DELIVERABLE: line, resolved inside the review folder only."""
    with open(answer_path, encoding='utf-8', errors='replace') as f:
        m = DELIVERABLE_RE.search(f.read())
    if not m:
        return None
    path = os.path.join(review_dir, 'deliverable-%s.md' % m.group(1))
    return path if os.path.isfile(path) else None


def cmd_task_judge(a):
    """The room's judge (room.json): the answer names a deliverable; code runs ITS checks and gives the verdict."""
    out = {'verdict': 'FAIL', 'why': []}
    path = task_deliverable(a.answer, a.review_dir)
    if path is None:
        out['why'].append('the answer has no DELIVERABLE: line naming a deliverable in the review folder')
    else:
        res = judge(path, a.timeout)
        out.update(res)
        if not res['checks']:
            out['why'].append('%s names no CHECK line: nothing judged' % res['deliverable'])
        for r in res['checks']:
            if r['verdict'] == 'FAIL':
                out['why'].append('%s FAIL (exit %s): %s' % (r['id'], r['exit'], r['last_line']))
        out['verdict'] = 'PASS' if res['checks'] and res['fail'] == 0 else 'FAIL'
    with open(a.out, 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print('%s: PASS %d, FAIL %d' % (out['verdict'], out.get('pass', 0), out.get('fail', 0)))
    for w in out['why']:
        print('why: ' + w)
    return 0 if out['verdict'] == 'PASS' else 1


def cmd_judge(a):
    res = judge(a.deliverable, a.timeout)
    for r in res['checks']:
        print('  %s %s (exit %s, %ss) %s' % (r['verdict'], r['id'], r['exit'], r['secs'], r['last_line']))
    if not res['checks']:
        print('  no CHECK line in %s: nothing judged' % res['deliverable'])
    print('%s: PASS %d, FAIL %d' % (res['deliverable'], res['pass'], res['fail']))
    if a.out:
        with open(a.out, 'w', encoding='utf-8') as f:
            json.dump(res, f, indent=1, ensure_ascii=False)
    return 1 if res['fail'] else 0


def cmd_scan(a):
    files = sorted(f for f in os.listdir(a.dir) if f.startswith('deliverable-') and f.endswith('.md'))
    named = [f for f in files if checks_in(os.path.join(a.dir, f))]
    print('deliverables %d, naming checks %d, with no CHECK line %d' % (len(files), len(named), len(files) - len(named)))
    return 0


def cmd_selftest(_a):
    ok = True

    def check(name, cond):
        nonlocal ok
        print(('PASS ' if cond else 'FAIL ') + name)
        ok = ok and cond

    tmp = tempfile.mkdtemp(prefix='review_judge_')
    good = os.path.join(tmp, 'deliverable-GOOD.md')
    with open(good, 'w', encoding='utf-8') as f:
        f.write('# Deliverable GOOD\n\nprose clause, not a check\nCHECK: c1 | python -c "import sys; sys.exit(0)"\n'
                'CHECK: c2 | python -c "import sys; sys.exit(3)"\n')
    rows = checks_in(good)
    check('judge: two CHECK lines are read, prose is not', len(rows) == 2)
    res = judge(good, 30)
    check('judge: an exit-0 check is PASS and an exit-3 check is FAIL (1 negative)', res['pass'] == 1 and res['fail'] == 1)
    prose = os.path.join(tmp, 'deliverable-PROSE.md')
    with open(prose, 'w', encoding='utf-8') as f:
        f.write('Done when: (1) the file exists. CHECK means nothing here without the bar.\n')
    res2 = judge(prose, 30)
    check('judge: a deliverable with no CHECK line judges nothing (0 checks)', res2['checks'] == [] and res2['fail'] == 0)
    slow = os.path.join(tmp, 'deliverable-SLOW.md')
    with open(slow, 'w', encoding='utf-8') as f:
        f.write('CHECK: s1 | python -c "import time; time.sleep(5)"\n')
    res3 = judge(slow, 1)
    check('judge: a check over the time limit is FAIL (1 negative)', res3['checks'][0]['verdict'] == 'FAIL' and res3['checks'][0]['exit'] is None)
    # the room's task mode: the answer names a deliverable in the review folder; the verdict is the checks'
    rdir = os.path.join(tmp, 'review')
    os.makedirs(rdir)
    with open(os.path.join(rdir, 'deliverable-GOOD.md'), 'w', encoding='utf-8') as f:
        f.write('CHECK: c1 | python -c "import sys; sys.exit(0)"\n')
    with open(os.path.join(rdir, 'deliverable-BAD.md'), 'w', encoding='utf-8') as f:
        f.write('CHECK: c1 | python -c "import sys; sys.exit(1)"\n')
    with open(os.path.join(rdir, 'deliverable-NONE.md'), 'w', encoding='utf-8') as f:
        f.write('prose only\n')
    ans = os.path.join(tmp, 'answer.md')
    outs = {}
    for name, body in [('good', 'DELIVERABLE: GOOD\nreview: fine\n'), ('bad', 'DELIVERABLE: BAD\n'),
                       ('none', 'DELIVERABLE: NONE\n'), ('missing', 'DELIVERABLE: NOPE\n'), ('nofield', 'no field here\n'),
                       ('traversal', 'DELIVERABLE: ../../etc\n')]:
        with open(ans, 'w', encoding='utf-8') as f:
            f.write(body)
        out = os.path.join(tmp, 'out_%s.json' % name)
        rc = cmd_task_judge(argparse.Namespace(answer=ans, out=out, review_dir=rdir, timeout=30))
        with open(out, encoding='utf-8') as f:
            outs[name] = (rc, json.load(f)['verdict'])
    check('task: a deliverable whose checks all pass is PASS', outs['good'] == (0, 'PASS'))
    check('task: a deliverable with a failing check is FAIL (1 negative)', outs['bad'] == (1, 'FAIL'))
    check('task: a deliverable with no CHECK line is FAIL, nothing judged (1 negative)', outs['none'] == (1, 'FAIL'))
    check('task: a missing deliverable is FAIL (1 negative)', outs['missing'] == (1, 'FAIL'))
    check('task: an answer with no DELIVERABLE line is FAIL (1 negative)', outs['nofield'] == (1, 'FAIL'))
    check('task: a path outside the review folder is refused (1 negative)', outs['traversal'] == (1, 'FAIL'))
    print('selftest %s' % ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    j = sub.add_parser('judge')
    j.add_argument('deliverable')
    j.add_argument('--timeout', type=int, default=60)
    j.add_argument('--out')
    j.set_defaults(fn=cmd_judge)
    tk = sub.add_parser('task')
    tk.add_argument('--answer', required=True)
    tk.add_argument('--out', required=True)
    tk.add_argument('--review-dir', default=REVIEW_DIR)
    tk.add_argument('--timeout', type=int, default=60)
    tk.set_defaults(fn=cmd_task_judge)
    s = sub.add_parser('scan')
    s.add_argument('--dir', default=REVIEW_DIR)
    s.set_defaults(fn=cmd_scan)
    t = sub.add_parser('selftest')
    t.set_defaults(fn=cmd_selftest)
    a = p.parse_args()
    return a.fn(a)


if __name__ == '__main__':
    sys.exit(main())
