#!/usr/bin/env python3
"""leader_playbook.py - the leader's reset-proof playbook (engine, 2026-10-29), built from what the free fleet's study SI000002
found (ACE, ExpeL, Mem0, A-MEM; arXiv 2510.04618, 2308.10144, 2504.19413, 2502.12110): context summaries lose the one rule,
bug or run id that mattered, so the leader keeps an APPEND-ONLY list of one-line bullets, each with an id, a why and
helpful / harmful counters, changes it only by four operations, and reads it back after every reset with `brief`.

    python tools/leader_playbook.py add "<rule or lesson>" --why "<the failure or evidence>" [--tag loop,fleet,push,...]
    python tools/leader_playbook.py vote <id> up|down        a bullet that saved work gets +1 helpful, one that misled gets +1 harmful
    python tools/leader_playbook.py edit <id> "<new text>"   the old text is kept in the history line
    python tools/leader_playbook.py drop <id> "<why>"        a bullet is never deleted: it is marked dropped, with the reason
    python tools/leader_playbook.py list [--tag T]           live bullets, best first
    python tools/leader_playbook.py brief                    what to read after a context reset: the top bullets, the work
                                                             list's open rows, the ledger's tail, the last bench
    python tools/leader_playbook.py --selftest

Storage: ~/B4L/agents/engine/PLAYBOOK.jsonl, one JSON line per operation; the last op of an id decides (ADD / UPDATE / DELETE /
NOOP as Mem0 names them: a repeated `add` of the same text is a NOOP that votes the old bullet up). The file is never
rewritten, so a compaction cannot summarize a rule away. No key, token, address or account label goes in a bullet, and
a bullet that CAPS OUR OWN WORK is refused (tools/selfblock_guard.py, Rule 0: PROBLEM correction:selfblock).
"""
import argparse
import json
import os
import re
import sys
import time

import selfblock_guard                      # a cap on our own work is a self-block, refused at the write (Rule 0)

def _resolve_home():
    env_home = os.environ.get('B4L_ENGINE_HOME')
    if env_home and os.path.exists(env_home):
        return env_home
    # If ~/B4L/agents/engine exists and holds PLAYBOOK.jsonl, use it
    candidate = os.path.expanduser('~/B4L/agents/engine')
    if os.path.exists(os.path.join(candidate, 'PLAYBOOK.jsonl')):
        return candidate
    # Fallback for redirected seats (e.g. C:/Users/xxxxx/B4L/agents/gemini_paid/profile):
    for root in ['C:/Users/xxxxx', os.environ.get('SYSTEMDRIVE', 'C:') + '/Users/xxxxx']:
        c = os.path.join(root, 'B4L', 'agents', 'engine')
        if os.path.exists(os.path.join(c, 'PLAYBOOK.jsonl')):
            return c
    return candidate


HOME = _resolve_home()
PLAYBOOK = os.path.join(HOME, 'PLAYBOOK.jsonl')
QUEUE = os.path.join(HOME, 'QUEUE.md')
LEDGER = os.path.join(HOME, 'OPTIMIZATIONS.jsonl')
BENCH = os.path.join(HOME, 'BENCH.jsonl')
SECRET = re.compile(r'(sk-[A-Za-z0-9]{12,}|ghp_[A-Za-z0-9]{20,}|[A-Za-z0-9+/]{40,}={0,2}|\b\d{1,3}(\.\d{1,3}){3}\b|@[A-Za-z0-9.-]+\.[a-z]{2,})')


def iso():
    return time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime())


def norm(text):
    return re.sub(r'\W+', ' ', text.lower()).strip()


def read(path=None):
    """the live bullets {id: bullet}: ops are applied in file order"""
    state = {}
    try:
        for ln in open(path if path is not None else PLAYBOOK, encoding='utf-8'):
            try:
                op = json.loads(ln)
            except ValueError:
                continue
            b = state.get(op.get('id'))
            kind = op.get('op')
            if kind == 'add':
                if not op.get('id') or op.get('text') is None:
                    continue
                state[op['id']] = {'id': op['id'], 'text': op['text'], 'why': op.get('why', ''), 'tags': op.get('tags', []),
                                   'at': op.get('at', ''), 'up': 0, 'down': 0, 'history': [], 'dropped': None}
            elif b and kind == 'vote' and op.get('dir') in ('up', 'down'):
                b['up' if op['dir'] == 'up' else 'down'] += 1
            elif b and kind == 'edit':
                b['history'].append(b['text'])
                b['text'] = op['text']
            elif b and kind == 'drop':
                b['dropped'] = op.get('why') or 'dropped'
    except FileNotFoundError:
        pass
    return state


def score(b):
    """helpful minus harmful, and a small lift for a newer bullet so a fresh lesson is not buried (ACE: recency x usefulness)"""
    return b['up'] - 2 * b['down'] + (0.5 if b['at'] >= time.strftime('%Y-%m-%d', time.gmtime(time.time() - 3 * 86400)) else 0)


ADMIT_MIN = 2          # DAEDALUS: a rule is admitted after it has been SHOWN to help, twice


def admitted(b, min_admit=ADMIT_MIN):
    """has this rule earned its place in front of the lead? up >= min_admit AND still net helpful.
    A tie (up == down) is contested, not admitted - tools/playbook_audit.py calls that bullet harmful, and a
    contested rule must not lead the brief."""
    up, down = int(b.get('up', 0)), int(b.get('down', 0))
    return up >= int(min_admit) and up > down


def append(op, path=None):
    d = os.path.dirname(path or PLAYBOOK)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(path or PLAYBOOK, 'a', encoding='utf-8') as f:
        f.write(json.dumps(dict(op, at=iso())) + '\n')


def add(text, why='', tags=(), path=None, door=None):
    """door: the engine's door class this bullet reaches at action time (rules_door.py). Stored on the add op so
    rules_door.py can show the bullet alongside the PLAYBOOK.md lines; a bullet without a door is brief-only."""
    if not text or not text.strip():
        raise SystemExit('refused: empty bullet text')
    if SECRET.search(text + ' ' + why):
        raise SystemExit('refused: the text looks like a key, an address or an email; write the name, not the value')
    # PROBLEM correction:selfblock (the admin 11-29 "caps", 11-30 "blocking yourself"): the playbook is read back after
    # every reset, so a cap written here becomes a standing block. Rule 0 keeps only four things hard; refuse the rest.
    blocks = selfblock_guard.findings(text, why)
    if blocks:
        raise SystemExit('refused: %r is %s (Rule 0: only money, key values, the live bot and a new paid service are hard; '
                         'a cap on our own work blocks us). Write it as a measurement, or carry the admin\'s own word '
                         'in --why.' % (blocks[0][1], blocks[0][0]))
    state = read(path)
    for b in state.values():
        if not b['dropped'] and norm(b['text']) == norm(text):
            op = {'op': 'vote', 'id': b['id'], 'dir': 'up'}
            if door:
                op['door'] = door
            append(op, path)             # NOOP: the same lesson seen again, keeping the door its caller named
            return b['id'], 'noop'
    nid = 'P%03d' % (1 + max([int(k[1:]) for k in state if len(k) > 1 and k[1:].isdigit()] or [0]))
    op = {'op': 'add', 'id': nid, 'text': text, 'why': why, 'tags': list(tags or ())}
    if door:
        op['door'] = door
    append(op, path)
    return nid, 'add'


def live(path=None, tag=None):
    rows = [b for b in read(path).values() if not b['dropped'] and (not tag or tag in b['tags'])]
    return sorted(rows, key=lambda b: (-score(b), b['id']))


PLAN = os.path.join(HOME, 'LEADER_MASTER_PLAN.md')


def open_rows():
    """the work list: QUEUE.md was retired on 10-30 (site: the board and the plan are the list), so the open rows are the plan's unticked
    boxes ('- [ ] ...'); a QUEUE.md with 'OPEN' lines still counts"""
    out = []
    for path, pat in ((PLAN, r'^- \[ \] '), (QUEUE, r'^OPEN\b')):
        try:
            out += [ln for ln in open(path, encoding='utf-8').read().splitlines() if re.match(pat, ln)]
        except FileNotFoundError:
            pass
    return out


def tail_jsonl(path, n):
    try:
        return [json.loads(x) for x in open(path, encoding='utf-8').read().splitlines()[-n:] if x.strip()]
    except (OSError, ValueError):
        return []


def brief(top=15, path=None, min_admit=ADMIT_MIN, new=5):
    """what to read after a context reset. The admission bar goes on the READ (DAEDALUS): a rule that helped twice
    leads, and the rules that have not proven themselves yet are marked as new instead of sitting in the store
    forever. The counts the bar moved are printed, so a lead can see the bar working."""
    rows = live(path)
    adm = [b for b in rows if admitted(b, min_admit)]
    un = [b for b in rows if not admitted(b, min_admit)]
    out = ['LEADER BRIEF %s' % iso(), '', 'PLAYBOOK (best first; +helpful -harmful; admitted = %d+ helpful):' % min_admit]
    for b in (adm + un)[:top]:
        out.append('  %s +%d -%d [%s] %s' % (b['id'], b['up'], b['down'], ','.join(b['tags']), b['text']))
    pct = round(100.0 * len(un) / len(rows), 2) if rows else 0.0
    out.append('  ADMISSION BAR: %d admitted of %d live bullets; %d of the top %d shown are admitted; %d unadmitted (%s%%)'
               % (len(adm), len(rows), min(len(adm), top), top, len(un), pct))
    if un:
        out += ['', 'UNADMITTED (new; %d live):' % len(un)]
        for b in un[:new]:
            out.append('  %s +%d -%d [%s] %s' % (b['id'], b['up'], b['down'], ','.join(b['tags']), b['text']))
    out += ['', 'WORK LIST, open rows:'] + ['  ' + r for r in open_rows()]
    out += ['', 'OPTIMIZATION LEDGER, last 6:']
    last = {}
    for r in tail_jsonl(LEDGER, 200):
        last[r['id']] = dict(last.get(r['id'], {}), **r)
    for r in list(last.values())[-6:]:
        out.append('  %s %-7s %s' % (r['id'], r.get('status'), (r.get('what') or '')[:150]))
    bn = tail_jsonl(BENCH, 1)
    if bn:
        out += ['', 'LAST BENCH %s: %s' % (bn[0]['at'], ('bad: ' + ', '.join(bn[0]['bad'])) if bn[0]['bad'] else 'all tools ok')]
    return '\n'.join(out)


def reflect(path=None, apply_pairs=(), thresh=0.5, min_down=2, min_n=2):
    """the weekly reflection pass (PEAM arXiv 2610.14855): what the store holds twice, what evidence contradicts,
    and which recurring failures have no rule at all. It is MEASURE-ONLY by default: it applies ONLY the pairs a
    human approved (apply_pairs: 'P091+P077' - the first id survives, the second is dropped with its reason) and
    it never deletes a line: the store stays append-only, so a merged twin is a drop op with a reason."""
    import playbook_audit as A
    state = read(path)
    rows = live(path)
    bullets = [{'id': b['id'], 'text': b['text'], 'why': b['why'], 'up': b['up'], 'down': b['down']} for b in rows]
    pairs = A.duplicate_pairs(bullets, thresh=thresh)
    approved = set()
    if isinstance(apply_pairs, str):
        apply_pairs = [apply_pairs]
    for x in apply_pairs or ():
        parts = str(x).replace('+', ' ').split()
        if len(parts) == 2:
            approved.add((parts[0], parts[1]))
    out = ['PLAYBOOK REFLECTION %s' % iso(), '', 'MERGE CANDIDATES (the same lesson twice; overlap >= %s):' % thresh]
    for a, b in pairs:
        ta, tb = A.tokens(state[a]['text']), A.tokens(state[b]['text'])
        ov = A.overlap(ta, tb)
        done = ''
        if (a, b) in approved or (b, a) in approved:
            keep, twin = (a, b) if (a, b) in approved else (b, a)
            ov2 = A.overlap(A.tokens(state[keep]['text']), A.tokens(state[twin]['text']))
            append({'op': 'vote', 'id': keep, 'dir': 'up'}, path)        # the same lesson, seen twice: a real up-vote
            append({'op': 'drop', 'id': twin,
                    'why': 'merged into %s: token overlap %.2f (approved)' % (keep, ov2)}, path)
            done = '  -> APPLIED: %s kept (+1 up), %s dropped with the reason' % (keep, twin)
        out.append('  %s + %s  overlap %.2f%s' % (a, b, ov, done))
    if not pairs:
        out.append('  none')
    out += ['', 'DROP PROPOSALS (harmful or net negative; a human drops with a reason, the pass does not):']
    harm = [b for b in rows if A.admission_state(b, min_admit=ADMIT_MIN) == 'harmful']
    disc = A.discard_proposal(bullets, min_down=min_down)
    for b in harm:
        out.append('  %s +%d -%d %s' % (b['id'], b['up'], b['down'], b['text'][:120]))
    for d in disc:
        if d['id'] not in {b['id'] for b in harm}:
            out.append('  %s +%d -%d %s' % (d['id'], d['up'], d['down'], d['text']))
    if not harm and not disc:
        out.append('  none')
    out += ['', 'RECURRING FAILURES WITH NO RULE (why is there no bullet for this one?):']
    rec = A.recurring_failures(A.DEFAULT_QUEUE, min_n)
    if rec is None:
        out.append('  the judge queue was not read (%s): nothing is claimed' % A.DEFAULT_QUEUE)
    else:
        cov = A.coverage(bullets, rec, extra=[os.path.join(HOME, 'PLAYBOOK.md')])
        for e in rec:
            if e['meter'] in cov['covered']:
                continue
            where = cov['where'].get(e['meter'], '?')
            out.append('  %-34s x%-2d %-22s %s' % (e['meter'], e['n'], where, json.dumps(e['verdicts'])))
        out.append('  missed_learning: %s' % cov['missed_learning'])
    return '\n'.join(out)


def selftest():
    import tempfile
    p = os.path.join(tempfile.mkdtemp(), 'p.jsonl')
    a, how = add('Read the jobs of a run, never its status alone', 'a queued run hid 34 running jobs', ['fleet'], p)
    assert (a, how) == ('P001', 'add')
    b, how = add('Check the scan gate result with grep -q', '', ['push'], p)
    assert b == 'P002'
    assert add('read the jobs of a RUN never its status alone!', '', (), p) == ('P001', 'noop')         # the same lesson: a vote
    st = read(p)
    assert st['P001']['up'] == 1 and len(st) == 2
    append({'op': 'vote', 'id': 'P002', 'dir': 'down'}, p)
    append({'op': 'edit', 'id': 'P002', 'text': 'Check the scan gate result with grep -q HITS: 0'}, p)
    st = read(p)
    assert st['P002']['down'] == 1 and st['P002']['history'] == ['Check the scan gate result with grep -q']
    assert [x['id'] for x in live(p)] == ['P001', 'P002']
    append({'op': 'drop', 'id': 'P001', 'why': 'replaced'}, p)
    assert [x['id'] for x in live(p)] == ['P002'] and read(p)['P001']['dropped'] == 'replaced'
    assert [x['id'] for x in live(p, 'push')] == ['P002'] and live(p, 'fleet') == []
    try:
        add('the key is ghp_' + 'a' * 30, '', (), p)
        raise AssertionError('a token-shaped text was accepted')
    except SystemExit:
        pass
    assert len(open(p, encoding='utf-8').read().splitlines()) == 6                                    # nothing was rewritten
    print('LEADER_PLAYBOOK SELFTEST: 8 of 8')
    return 0


def main():
    if sys.argv[1:] == ['--selftest']:
        sys.exit(selftest())
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    a = sub.add_parser('add')
    a.add_argument('text')
    a.add_argument('--why', default='')
    a.add_argument('--tag', default='')
    a.add_argument('--door', default='', help="engine's door class this bullet reaches at action time")
    v = sub.add_parser('vote')
    v.add_argument('id')
    v.add_argument('dir', choices=['up', 'down'])
    e = sub.add_parser('edit')
    e.add_argument('id')
    e.add_argument('text')
    d = sub.add_parser('drop')
    d.add_argument('id')
    d.add_argument('why')
    ls = sub.add_parser('list')
    ls.add_argument('--tag')
    sub.add_parser('brief')
    rf = sub.add_parser('reflect')
    rf.add_argument('--apply', default='', help='the merge pairs a human approved: P091+P077,P077+P092')
    rf.add_argument('--thresh', type=float, default=0.5)
    rf.add_argument('--min-down', type=int, default=2, dest='min_down')
    rf.add_argument('--min-n', type=int, default=2, dest='min_n')
    x = ap.parse_args()
    if x.cmd == 'add':
        print('%s %s' % add(x.text, x.why, [t for t in x.tag.split(',') if t], door=x.door or None))
    elif x.cmd in ('vote', 'edit', 'drop'):
        if x.id not in read():
            raise SystemExit('no such id: ' + x.id)
        if x.cmd in ('edit', 'drop'):
            txt = x.text if x.cmd == 'edit' else x.why
            if SECRET.search(txt):
                raise SystemExit('refused: the text looks like a key, an address or an email; write the name, not the value')
            blocks = selfblock_guard.findings(txt, '')
            if blocks:
                raise SystemExit('refused: %r is %s (Rule 0: only money, key values, the live bot and a new paid service are hard; '
                                 'a cap on our own work blocks us). Write it as a measurement, or carry the admin\'s own word '
                                 'in --why.' % (blocks[0][1], blocks[0][0]))
        op = {'op': x.cmd, 'id': x.id}
        op.update({'vote': {'dir': getattr(x, 'dir', None)}, 'edit': {'text': getattr(x, 'text', None)}, 'drop': {'why': getattr(x, 'why', None)}}[x.cmd])
        append(op)
        print('ok')
    elif x.cmd == 'list':
        for b in live(None, x.tag):
            print('%s +%d -%d [%s] %s | %s' % (b['id'], b['up'], b['down'], ','.join(b['tags']), b['text'], b['why']))
    elif x.cmd == 'reflect':
        print(reflect(None, [p.strip() for p in x.apply.split(',') if p.strip()], thresh=x.thresh, min_down=x.min_down, min_n=x.min_n))
    else:
        print(brief())


if __name__ == '__main__':
    main()
