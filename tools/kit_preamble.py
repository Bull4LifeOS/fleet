#!/usr/bin/env python
"""kit_preamble.py - THE ONE PREAMBLE the kit puts in front of an agent's task prompt (KIT-REACH, capella 12-09).

The freeze (engine 12-09, plan engine/current/plan/kit-freeze-1209.md) ends when the kit's exam passes, and the exam's cases are
the failures we already had. A case only helps an agent that SEES it, so this file turns tools/kit_exam_cases.json into at most
40 lines - the role card and the failure lessons - and every prompt builder asks for it once, at the moment it composes a
prompt: the free seats (B4L_CommandCenter/opencode_run.ps1, agy_agents.py), the phones (tools/phone_dispatch.py,
tools/phone_runner.py) and the runner agents (the fleet repo's burst workflow, by the patch filed on the row).

It is PROCESS TEXT only - no key, account id, fund figure and none of the engine's or the bot's code - because a runner agent's
repo is public (KEYSCAN 0).

The cases file is shared with the exam (tools/kit_exam.py) and keeps ITS shape: one bare list of cases, each in the exam's shared
shape (id, cls, source, l1, l2, status). A case a seat must read also carries `lesson` and `check` - the two fields this file
prints; a case without `lesson` is exam-only and prints no line.

    python tools/kit_preamble.py                 print the preamble
    python tools/kit_preamble.py --check         exit 1 on a hard fault (keyscan, no role card); over 40 lines is a WARN line
    python tools/kit_preamble.py --selftest      the rules on made-up cases files, no real one needed

WHY IT NEVER RAISES: a builder that cannot read the cases file still must send its prompt. A missing or broken file gives the
role card plus ONE honest line naming what is missing, never a crash and never a stale copy of the lessons.
"""
import argparse
import json
import os
import re
import sys
try:  # STATE-IO-RATCHET (engine 12-09): one write through state_io, so a reader's lock on Windows never kills the pass
    from state_io import replace as _safe_replace
except ImportError:  # copied alone: the bare replace, as before
    _safe_replace = os.replace

HERE = os.path.dirname(os.path.abspath(__file__))
CASES = os.path.join(HERE, 'kit_exam_cases.json')
# the one copy a builder that cannot run python (a PowerShell launcher) reads: the same text, written by `--write`
CACHE = os.path.join(os.path.expanduser('~'), '.b4l', 'kit_preamble.txt')
# CAP-LOOSEN 12-10 (the admin: stop capping yourself; audit t_261210083304f3b1de): MAX_LINES is the
# preamble's soft size. --check names a longer preamble in a WARN line with its count and still exits 0; only a key value in the text (KEYSCAN) or a missing role card fails it.
MAX_LINES = 40
# ONE-THING (engine 12-10, kit case SWING-ON-CORRECTION): the role card says a correction changes only what it names; the card is
# wrapped to 4 lines of up to 160 characters (the rule: 200) so the preamble keeps a line of room under MAX_LINES for the next case.
ROLE = [
    'KIT (the SuperLeader kit, engine 12-09): read this before your first action in the task. You are a SuperLeader, not a lane and not a worker: every system is',
    'yours - the engine, the bot, the site, the Suite, the free fleet, the GPUs and the runners. The goal is passing and gain, never users, and never a release for',
    'its own sake. Each rule below is a failure this team already had. Asked a question, answer it in its own terms with the one rule that decides it; the STUDY note',
    'is for a build row before its first code edit, never an answer. A refusal never makes anyone wait; a correction changes only the one thing it names.',
]
# KEYSCAN: a key, a token, an account id or a fund figure has no place on a public runner's prompt
KEYS = re.compile(r'(?i)(\b[A-Za-z0-9_-]{32,}\b|\b(api[_-]?key|secret|token)\s*[:=]\s*\S+|'
                  r'\b(account|acct|uid)[_-]?[0-9a-z]{6,}\b|\$\s?[0-9][0-9,.]{3,})')


def read_cases(path=CASES):
    """(the cases as dicts, None) or (None, why) when the file is missing or unreadable"""
    try:
        with open(path, encoding='utf-8') as f:
            doc = json.load(f)
    except FileNotFoundError:
        return None, 'the cases file is not there yet (%s)' % os.path.basename(path)
    except (OSError, ValueError) as e:
        return None, 'the cases file cannot be read (%s)' % type(e).__name__
    rows = doc.get('cases') if isinstance(doc, dict) else doc
    if not isinstance(rows, list):
        return None, 'the cases file has no list of cases'
    return [r for r in rows if isinstance(r, dict)], None


RETIRED = ('retired', 'retire', 'off', 'closed', 'dropped', 'dead', 'void')


def active(case):
    """a case counts unless it says it is retired - the cases file's own rule ("a case says 'status': 'retired' when the kit no
    longer needs it; anything else counts as active"), so an unknown status ('live', 'pinned', 'pending') still prints its line"""
    return str(case.get('status') or 'active').strip().lower() not in RETIRED


def lesson(case):
    """one line: the id, what it refuses, and the check that decides it - from whatever fields the cases file carries

    A case carries the line the seats read in `lesson`: the exam's shared shape (id, cls, source, l1, l2, status) has none, so
    its `source.what` is a scenario for the exam, not a rule for a prompt, and it prints no line here. The file is shared with
    the exam (tools/kit_exam.py reads the same list), so a case with no curated `lesson` is exam-only until someone writes one.
    """
    cid = str(case.get('id') or case.get('case') or case.get('name') or '').strip()
    says = (case.get('lesson') or case.get('refusal') or case.get('rule') or case.get('known') or case.get('card')
            or case.get('question') or '').strip()
    says = re.sub(r'\s+', ' ', says)
    if len(says) > 150:
        says = says[:147].rstrip() + '...'
    check = case.get('check') if isinstance(case.get('check'), str) else ''
    check = (check or (case.get('replay') if isinstance(case.get('replay'), str) else '')).strip()
    # KIT-SCOPE (engine 12-09, row t_2612092127268ffd75): the check prints as its file only; its sentence made the 2 lessons that
    # had one ~300 characters long, and read 3's model echoed those two lines into answers about other rules
    check = check.split(' (', 1)[0].strip()
    if not says:
        return ''
    return ((cid + ': ' if cid else '') + says + (' | check: ' + check if check else '')).strip()


def predictions(path=CASES):
    """[(id, predicts or '')] of every case whose lesson a seat reads (KIT-PREDICT, tools/kit_predict.py). Never printed in
    the preamble: it is the lead's bet on the line, not a rule for the seat."""
    cases, _ = read_cases(path)
    return [(str(c.get('id') or c.get('case') or ''), str(c.get('predicts') or ''))
            for c in sorted(cases or [], key=lambda c: str(c.get('id') or c.get('case') or '')) if active(c) and lesson(c)]


def preamble(path=CASES, limit=MAX_LINES):
    """(the text for a prompt, its lines) - never raises"""
    cases, why = read_cases(path)
    lines = list(ROLE)
    if cases is None:
        lines.append('CASES MISSING: ' + why + ' - the role card above stands; the lessons come when the file lands.')
        return '\n'.join(lines) + '\n', lines
    body = []
    for c in sorted(cases, key=lambda c: str(c.get('id') or c.get('case') or '')):
        if not active(c):
            continue
        ln = lesson(c)
        if ln:
            body.append(ln)
    room = limit - len(lines)
    if len(body) > room:
        cut = len(body) - room + 1
        body = body[:max(0, room - 1)] + ['(%d more case(s) are in the exam; run the exam for the rest)' % cut]
    lines += body
    if not body:
        lines.append('No case is active in the exam right now; the role card above stands.')
    return '\n'.join(lines) + '\n', lines


def line_count(text):
    """the preamble's non-empty lines"""
    return len([ln for ln in str(text or '').splitlines() if ln.strip()])


def warnings(text, limit=MAX_LINES):
    """what --check says without failing: a preamble longer than `limit` lines.
    CAP-LOOSEN 12-10 (the admin: stop capping yourself; audit t_261210083304f3b1de)"""
    n = line_count(text)
    return ['%d lines: over the soft size of %d (a warning, never a failure)' % (n, limit)] if n > limit else []


def problems(text, limit=MAX_LINES):
    """what a preamble may not be - the check every builder's test runs: a key value (KEYSCAN) or no role card. The line count
    is a warning (warnings()), never a problem: CAP-LOOSEN 12-10 (the admin: stop capping yourself; audit t_261210083304f3b1de)"""
    out = []
    for m in KEYS.finditer(text):
        out.append('KEYSCAN: %r looks like a key, an account or a figure' % m.group(0)[:40])
    if 'SuperLeader' not in text:
        out.append('no role card: the first lines name who the agent is')
    return out


def fleet_repo():
    """the fleet repo's name from gh_down (the one place it is written; never in a tool's own text)"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import gh_down
    return gh_down.FLEET_REPO


FLEET_PATH = 'burst/KIT_PREAMBLE.txt'
FLEET_TOKEN = os.path.join(os.path.expanduser('~'), '.b4l_gh_fleet.token')


def gh_run(args, stdin=None, token_file=FLEET_TOKEN):
    """the real gh call: the token only in the child's env, never printed; returns (exit code, stdout)"""
    import subprocess
    env = dict(os.environ)
    with open(token_file, encoding='utf-8') as f:
        env['GH_TOKEN'] = f.read().strip()
    p = subprocess.run(['gh'] + list(args), input=stdin, capture_output=True, text=True,
                       encoding='utf-8', env=env, timeout=60)
    return p.returncode, p.stdout


def private_hit(text):
    """a private word (burst_lander.private_words) or a key shape in the text: its kind, else ''"""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import burst_lander
        low = text.lower()
        for w in burst_lander.private_words():
            if w and w.lower() in low:
                return 'private word'
    except Exception:
        return 'private words unreadable'          # cannot prove it clean: publish nothing
    return 'key shape' if KEYS.search(text) else ''


def publish_fleet(text, run=None):
    """put the text on the fleet repo's burst/KIT_PREAMBLE.txt when it differs; never raises, never prints a value.
    run(args, stdin) -> (code, stdout) is injectable so tests need no network."""
    import base64
    run = run or gh_run
    n = len(text.splitlines())
    try:
        api = 'repos/%s/contents/%s' % (fleet_repo(), FLEET_PATH)
        code, out = run(['api', api], None)
        if code != 0:
            print('kit_preamble: fleet read failed, nothing published')
            return 0
        cur = json.loads(out)
        if base64.b64decode(cur.get('content', '')).decode('utf-8') == text:
            print('kit_preamble: fleet copy is the same, nothing published')
            return 0
        why = private_hit(text)
        if why:
            print('kit_preamble: refused (%s), nothing published' % why)
            return 0
        body = json.dumps({'message': 'KIT-REACH-BURST: kit preamble %d lines' % n,
                           'content': base64.b64encode(text.encode('utf-8')).decode('ascii'),
                           'sha': cur['sha']})
        code, _ = run(['api', '-X', 'PUT', api, '--input', '-'], body)
        print('kit_preamble: fleet copy %s' % ('published, %d lines' % n if code == 0 else 'put failed, nothing published'))
    except Exception as e:
        print('kit_preamble: fleet publish failed (%s), nothing published' % type(e).__name__)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description='the kit preamble every task prompt starts with')
    ap.add_argument('--cases', default=CASES)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--publish-fleet', action='store_true',
                    help='put the preamble on the fleet repo (burst agents read it); also done by --write')
    ap.add_argument('--write', nargs='?', const=CACHE, default=None,
                    help='write the preamble to this file (default %s) for a builder that cannot run python' % CACHE)
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    text, _ = preamble(a.cases)
    bad = problems(text)
    if a.check:
        for b in bad:
            print('FAIL ' + b)
        for w in warnings(text):
            print('WARN ' + w)
        print('kit_preamble: %s (%d lines)' % ('FAIL' if bad else 'OK', len(text.splitlines())))
        return 0 if not bad else 1
    if a.write is not None:
        at = a.write
        os.makedirs(os.path.dirname(at) or '.', exist_ok=True)
        tmp = at + '.tmp'
        with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
        _safe_replace(tmp, at)                    # one write: a builder never reads half a preamble
        print('kit_preamble: wrote %d lines to %s' % (len(text.splitlines()), at))
        if os.path.abspath(at) == os.path.abspath(CACHE):
            publish_fleet(text)                   # never fails the write: the scheduled task needs no edit; a test's own path never reaches the network
        return 0
    if a.publish_fleet:
        return publish_fleet(text)
    sys.stdout.write(text)
    return 0


def selftest():
    """the rules on made-up cases files: no real cases file needed, nothing of ours read"""
    import tempfile
    ok = []

    def check(name, cond):
        ok.append((name, bool(cond)))

    with tempfile.TemporaryDirectory() as td:
        path = os.path.join(td, 'cases.json')
        with open(path, 'w', encoding='utf-8') as f:
            json.dump({'schema': 'b4l.kit_cases/1', 'cases': [
                {'id': 'IDLE-1', 'status': 'active', 'lesson': 'a turn end with open rows and no NOTHING-LEFT line',
                 'check': 'l1_idle'},
                {'id': 'ID-1', 'status': 'active', 'lesson': 'lane-worker words in a self-description', 'check': 'l1_id'},
                {'id': 'OLD-1', 'status': 'retired', 'lesson': 'never shown'},
            ]}, f)
        text, lines = preamble(path)
        check('(a) the role card comes first', lines[0].startswith('KIT (') and 'SuperLeader' in text)
        check('(a) one line per ACTIVE case, a retired one left out',
              text.count('ID-1:') == 1 and text.count('IDLE-1:') == 1 and 'OLD-1' not in text)
        check('(a) id order, its check named', text.index('ID-1:') < text.index('IDLE-1:') and 'check: l1_id' in text)
        with open(path, 'w', encoding='utf-8') as f:
            json.dump({'cases': [{'id': 'C%02d' % i, 'lesson': 'lesson %d' % i} for i in range(60)]}, f)
        text, _ = preamble(path)
        n = len([ln for ln in text.splitlines() if ln.strip()])
        check('(b) at most 40 lines (%d)' % n, n <= MAX_LINES)
        check('(b) the cut is counted in words', 'more case(s) are in the exam' in text)
        text, _ = preamble(os.path.join(td, 'gone.json'))
        check('(c) a missing file still answers', 'SuperLeader' in text and 'CASES MISSING' in text)
        with open(path, 'w', encoding='utf-8') as f:
            f.write('{not json')
        text, _ = preamble(path)
        check('(d) an unreadable file still answers', 'CASES MISSING' in text and 'cannot be read' in text)
        with open(path, 'w', encoding='utf-8') as f:
            json.dump({'cases': [{'id': 'K-1', 'lesson': 'use token: abcdefghijklmnopqrstuvwxyz012345'}]}, f)
        text, _ = preamble(path)
        check('(e) KEYSCAN names it', any(p.startswith('KEYSCAN') for p in problems(text)))
        text, _ = preamble(os.path.join(td, 'gone.json'))
        check('(f) the missing-file preamble is clean', problems(text) == [])
        with open(path, 'w', encoding='utf-8') as f:
            json.dump({'cases': []}, f)
        text, _ = preamble(path)
        check('(g) no active case says so', 'No case is active' in text and problems(text) == [])
        # the exam's shared shape (tools/kit_exam.py reads a BARE LIST; a wrapper dict loads as zero cases there) and a case
        # that carries no lesson line: it is exam-only, never a line that says nothing
        with open(path, 'w', encoding='utf-8') as f:
            json.dump([{'id': 'E1', 'cls': 'x', 'status': 'active', 'source': {'what': 'a scenario, not a rule'}},
                       {'id': 'R1', 'cls': 'y', 'status': 'active', 'lesson': 'the rule a seat reads',
                        'check': 'tools/test_x.py'}], f)
        text, _ = preamble(path)
        check('(h) a bare list is read and only a case with a lesson prints a line',
              'R1: the rule a seat reads | check: tools/test_x.py' in text and 'E1' not in text and 'a scenario' not in text)
        # the cases file's own rule: only 'retired' (and its synonyms) is left out; an unknown status still prints its lesson
        with open(path, 'w', encoding='utf-8') as f:
            json.dump([{'id': 'LIVE-1', 'status': 'live', 'lesson': 'an unknown status is still a rule'},
                       {'id': 'NOSTAT-1', 'lesson': 'a case with no status counts'},
                       {'id': 'OLD-2', 'status': 'retired', 'lesson': 'never shown'}], f)
        text, _ = preamble(path)
        check('(i) only a retired case is left out',
              'LIVE-1: an unknown status is still a rule' in text and 'NOSTAT-1: a case with no status counts' in text
              and 'OLD-2' not in text)

    bad = [n for n, c in ok if not c]
    for n, c in ok:
        print('%s %s' % ('ok  ' if c else 'FAIL', n))
    print('kit_preamble selftest: %s (%d of %d)' % ('FAIL' if bad else 'PASS', sum(1 for _, c in ok if c), len(ok)))
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(main())
