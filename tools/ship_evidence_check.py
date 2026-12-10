#!/usr/bin/env python3
"""ship_evidence_check.py - the ship evidence, checked against git before any live write (engine-ship step 2).

An evidence text names its pre-registration and its read by sha: 'pre-registered MATH_STUDY_V2 60c80f08, read 41b645e7'
(V20), '(engine-math 388f3ce8, pre-registered 44df9168)' (V24), '(prereg e93439bc, read cda8a30e)'. The check takes that
text and the typed numbers (live median, candidate median, better, worse, p, looks) and asks git:
  (a) each sha is a commit:              git cat-file -e <sha>^{commit}
  (b) the prereg is an ancestor of the read: git merge-base --is-ancestor <prereg> <read>
  (c) the prereg was committed first:   git log -1 --format=%ct, prereg < read
  (d) the read commit holds the numbers as typed: both medians, and better/worse as 'B / W' or 'B/W' (git show <read>)
  (e) when p and looks are both numbers: p <= 0.05 / looks, or p is the bootstrap floor 0.0002 and looks <= 250
  (f) the candidate arm acted (ARM-ACTS, LEAD-CARD v2 rule 4): better + worse > 0 and the two medians differ. A read where
      every start ties, or the candidate's median IS live's, compared live with itself (11-19: a pre-ship check did, for days)
The verdict is PASS, FAIL (with reasons) or UNCHECKED (no prereg or read sha in the text; a FAIL in gate mode).
Every git call is read-only (--no-optional-locks) and goes through an injectable run=, so ship_route's selftest answers it.

    python tools/ship_evidence_check.py row V24          # the VERSIONS.md row (gate: exit 1 unless PASS)
    python tools/ship_evidence_check.py all              # a verdict for every V row (a report: exit 0)
    python tools/ship_evidence_check.py args --evidence '...' --live 470.75 --cand 561.87 --better 24 --worse 0 \
        --p 0.0002 --looks 28
"""
import argparse
import collections
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSIONS = os.path.join(ROOT, 'master_builds', 'VERSIONS.md')
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
FLOOR = 0.0002            # the block bootstrap's smallest p (1 / 5000 draws)
FLOOR_LOOKS = 250         # the floor passes 0.05 / looks up to 250 looks
UNCHECKED_MARK = 'evidence unchecked:'

# a label, at most one name between it and the sha ('pre-registered MATH_STUDY_V2 60c80f08'), then 8 hex standing alone
_SHA = r'[\s:]+(?:[A-Za-z][\w.-]*\s+)?([0-9a-f]{8})(?![0-9A-Za-z])'
PREREG_RX = re.compile(r'(?i)(?<![A-Za-z-])(?:pre-?registered|prereg)' + _SHA)
READ_RX = re.compile(r'(?i)(?<![A-Za-z-])(?:read|engine-math)' + _SHA)

Result = collections.namedtuple('Result', 'verdict reasons prereg read')


def real_run(cmd, inp=None):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', input=inp, **NOWIN)
    return r.returncode, r.stdout or '', r.stderr or ''


def shas(evidence):
    """(prereg shas, read shas) named in the text, each in first-seen order, without repeats"""
    def uniq(rx):
        seen = []
        for m in rx.finditer(evidence or ''):
            if m.group(1) not in seen:
                seen.append(m.group(1))
        return seen
    return uniq(PREREG_RX), uniq(READ_RX)


def num_rx(text):
    """the number as typed, not part of a longer number (470.75 never matches 1470.75 or 470.751)"""
    return re.compile(r'(?<![\d.])%s(?!\d)(?!\.\d)' % re.escape(str(text).strip()))


def pair_rx(better, worse):
    return re.compile(r'(?<![\d.])%s(?: / |/)%s(?!\d)(?!\.\d)' % (re.escape(str(better).strip()), re.escape(str(worse).strip())))


def as_float(v):
    try:
        return float(str(v).strip())
    except (TypeError, ValueError):
        return None


def p_reason(p, looks):
    """None when p passes 0.05 / looks (or is the floor at <= 250 looks); the reason otherwise; None when either is no number"""
    pf, lf = as_float(p), as_float(looks)
    if pf is None or lf is None or lf <= 0:
        return None
    if pf <= 0.05 / lf + 1e-15:
        return None
    if abs(pf - FLOOR) < 1e-12 and lf <= FLOOR_LOOKS:
        return None
    return 'p %s above 0.05 / %s looks (%.3g)%s' % (str(p).strip(), str(looks).strip(), 0.05 / lf,
                                                    ' and the floor passes only up to %d looks' % FLOOR_LOOKS
                                                    if abs(pf - FLOOR) < 1e-12 else '')


def arm_reason(better, worse, live_med, cand_med):
    """(f) None when the candidate arm moved the read; the reason when it did not; None when the numbers are not given"""
    b, w = as_float(better), as_float(worse)
    if b is not None and w is not None and b + w == 0:
        return 'the candidate arm did not act: better + worse = 0 (every start tied: the read compared live with itself)'
    lm, cm = as_float(live_med), as_float(cand_med)
    if lm is not None and cm is not None and lm == cm:
        return 'the candidate arm did not act: candidate median %s = live median (the read compared live with itself)' % str(cand_med).strip()
    return None


def check(a, run=None, root=ROOT):
    """a: evidence, live_med, cand_med, better, worse, p, looks (numbers as typed: their str() is matched in the read)"""
    run = run or real_run

    def git(*args):
        return run(['git', '--no-optional-locks', '-C', root] + list(args))
    evidence = getattr(a, 'evidence', '') or ''
    pre, rd = shas(evidence)
    reasons = []
    if UNCHECKED_MARK in evidence:
        why = evidence.split(UNCHECKED_MARK, 1)[1].strip(' ;.')
        return Result('UNCHECKED', ['marked %s %s' % (UNCHECKED_MARK, why or '<no reason>')], pre, rd)
    # (e) first: it needs no git, and a p over the bar fails whatever git says
    pe = p_reason(getattr(a, 'p', None), getattr(a, 'looks', None))
    if pe:
        return Result('FAIL', [pe], pre, rd)
    ae = arm_reason(getattr(a, 'better', None), getattr(a, 'worse', None), getattr(a, 'live_med', None), getattr(a, 'cand_med', None))
    if ae:                                               # (f) needs no git either
        return Result('FAIL', [ae], pre, rd)
    if len(pre) > 1 or len(rd) > 1:
        reasons.append('more than one sha per label (prereg %s, read %s)' % ('/'.join(pre) or '-', '/'.join(rd) or '-'))
    # (a) every sha named is a commit
    for s in pre + rd:
        rc, _, _ = git('cat-file', '-e', s + '^{commit}')
        if rc:
            reasons.append('missing: %s is no commit here (or ambiguous)' % s)
    if reasons:
        return Result('FAIL', reasons, pre, rd)
    if not pre or not rd:
        return Result('UNCHECKED', ['no %s sha in the evidence (prereg %s, read %s)' % (
            ' or '.join(n for n, l in (('prereg', pre), ('read', rd)) if not l), pre[0] if pre else '-',
            rd[0] if rd else '-')], pre, rd)
    p, r = pre[0], rd[0]
    # (b) the prereg is an ancestor of the read; a wrong order ends the check (the numbers of such a read prove nothing)
    rc, _, se = git('merge-base', '--is-ancestor', p, r)
    if rc == 1:
        return Result('FAIL', ['prereg after read: %s is not an ancestor of %s' % (p, r)], pre, rd)
    if rc:
        return Result('FAIL', ['git merge-base failed: %s' % se.strip()[-200:]], pre, rd)
    # (c) committed first (an ancestor can still carry a later committer time, after a rebase or a hand-set date)
    ts = {}
    for s in (p, r):
        rc, so, se = git('log', '-1', '--format=%ct', s)
        ts[s] = as_float(so.strip()) if not rc else None
    if ts[p] is None or ts[r] is None:
        return Result('FAIL', ['git log gave no committer time for %s' % ' and '.join(s for s in (p, r) if ts[s] is None)],
                      pre, rd)
    if not ts[p] < ts[r]:
        return Result('FAIL', ['prereg after read: %s committed at %d, not before %s at %d' % (p, ts[p], r, ts[r])], pre, rd)
    # (d) the numbers as typed, in the read commit
    rc, show, se = git('show', '--no-color', '--no-ext-diff', r)
    if rc:
        reasons.append('git show %s failed: %s' % (r, se.strip()[-200:]))
    else:
        for name in ('live_med', 'cand_med'):
            v = getattr(a, name, None)
            if v is not None and str(v).strip() and not num_rx(v).search(show):
                reasons.append('number not in read commit: %s %s' % (name.replace('_', ' '), str(v).strip()))
        b, w = getattr(a, 'better', None), getattr(a, 'worse', None)
        if b is not None and w is not None and not pair_rx(b, w).search(show):
            reasons.append('number not in read commit: better / worse %s / %s' % (str(b).strip(), str(w).strip()))
    return Result('FAIL' if reasons else 'PASS', reasons, pre, rd)


# ---------- the VERSIONS.md rows ----------

Row = collections.namedtuple('Row', 'vn evidence live_med cand_med better worse p looks')


def parse_row(line):
    """'| V24 | coin | cand | 470.75 | 561.87 | +19.4% | 24 / 0 | 0.0002 (28 looks) | evidence | state |' -> Row"""
    cols = [c.strip() for c in line.strip().strip('|').split(' | ')]
    if len(cols) < 10:
        raise ValueError('a V row has 10 cells, this one %d' % len(cols))
    m = re.match(r'^(\d+)\s*/\s*(\d+)$', cols[6])
    better, worse = (m.group(1), m.group(2)) if m else (None, None)
    m = re.match(r'^(\S+)\s*\((\d+)\s+looks?\)$', cols[7])
    p, looks = (m.group(1), m.group(2)) if m else (cols[7].split(' ')[0], None)
    return Row(cols[0], cols[8], cols[3], cols[4], better, worse, p, looks)


def rows(text):
    return [ln for ln in re.split(r'\r?\n', text) if re.match(r'^\| V\d+ \|', ln)]


def verdict_line(vn, res):
    return '%s %s%s' % (vn, res.verdict, (': ' + '; '.join(res.reasons)) if res.reasons else
                        ' (prereg %s, read %s)' % (res.prereg[0], res.read[0]))


def main(argv, run=None, root=ROOT, versions=None, out=print):
    ap = argparse.ArgumentParser(prog='ship_evidence_check.py')
    sub = ap.add_subparsers(dest='verb', required=True)
    r = sub.add_parser('row')
    r.add_argument('vn')
    sub.add_parser('all')
    g = sub.add_parser('args')
    g.add_argument('--evidence', required=True)
    g.add_argument('--live', required=True, dest='live_med')
    g.add_argument('--cand', required=True, dest='cand_med')
    g.add_argument('--better', required=True)
    g.add_argument('--worse', required=True)
    g.add_argument('--p')
    g.add_argument('--looks')
    a = ap.parse_args(argv)
    if a.verb == 'args':
        res = check(a, run=run, root=root)
        out(verdict_line('args', res))
        return 0 if res.verdict == 'PASS' else 1
    with open(versions or VERSIONS, encoding='utf-8') as f:
        lines = rows(f.read())
    if a.verb == 'row':
        vn = a.vn if a.vn.upper().startswith('V') else 'V' + a.vn
        hit = [ln for ln in lines if ln.startswith('| %s |' % vn.upper())]
        if not hit:
            out('%s: no such row in VERSIONS.md' % vn)
            return 1
        res = check(parse_row(hit[0]), run=run, root=root)
        out(verdict_line(vn.upper(), res))
        return 0 if res.verdict == 'PASS' else 1
    counts = collections.Counter()
    for ln in lines:
        row = parse_row(ln)
        res = check(row, run=run, root=root)
        counts[res.verdict] += 1
        out(verdict_line(row.vn, res))
    out('ALL: %d rows, %s' % (len(lines), ', '.join('%d %s' % (counts[k], k) for k in ('PASS', 'FAIL', 'UNCHECKED'))))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
