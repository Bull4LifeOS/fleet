#!/usr/bin/env python
"""plan_row_judge.py - THE FREE FLEET'S PLAN ROOM JUDGE (engine, 2026-10-15).

The admin, 10-15 ~16:40Z: "send our entire free fleet to you master plan libary ... to review everything and to build a
master plan to the app build give them full guide ... rate both plans when they reach you ... give them everything they
need so they will not fail your loop". Each free agent writes ONE row of the master plan from its section of
master_builds/MASTER_PLAN_TEAM_LIBRARY.md (master_builds/plan_rows/<ROW>.md), in the form of
master_builds/FREE_FLEET_PLAN_GUIDE.md. This judges one answer by code, the guide's five rules:
  1. every field, in order: ROW, SLICE, WHAT, OWNER, PARTNER, DEPENDS, STUDY, FEATURES, DONE_WHEN, MISSING;
  2. every STUDY source and every quoted FEATURE appears word for word in the row's section (no invented source);
  3. every line of the section's FEATURES TO ADD is carried, as KEEP or DROP, by a quote taken from it;
  4. every DONE_WHEN check names a file and a planted fault;
  5. nothing puts a password on the bot or changes the bot's own code.

    python tools/plan_row_judge.py <answer file> <row id> <section file>     prints the verdict as JSON (PASS or FAIL)
    python tools/plan_row_judge.py --selftest
"""
import io
import json
import re
import sys

FIELDS = ('ROW', 'SLICE', 'WHAT', 'OWNER', 'PARTNER', 'DEPENDS', 'STUDY', 'FEATURES', 'DONE_WHEN', 'MISSING')
AGENTS = ('site', 'bot', 'engine', 'engine_helper', 'sonnet1', 'sonnet2', 'sonnet3', 'opus_boost')
FILE_RE = re.compile(r'[\w./\\-]+\.(?:py|mjs|cjs|js|ts|tsx|svelte|rs|json|md|toml|yml|yaml|ps1|sh)\b')


def norm(s):
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    s = s.replace('–', '-').replace('—', '-')
    return re.sub(r'\s+', ' ', s).strip().lower()


def blocks(answer):
    """field -> its text (the lines up to the next field), and the order the fields came in"""
    out, order, cur = {}, [], None
    for line in answer.splitlines():
        m = re.match(r'^\s*(%s)\s*:\s*(.*)$' % '|'.join(FIELDS), line)
        if m and m.group(1) not in out:
            cur = m.group(1)
            order.append(cur)
            out[cur] = m.group(2).strip()
            continue
        if cur:
            out[cur] += '\n' + line
    return out, order


def bullets(text):
    return [l.strip()[2:].strip() for l in (text or '').splitlines() if l.strip().startswith('- ')]


def section_features(section):
    """the lines of the section's 'FEATURES TO ADD' lists (the studies' ADD lines, decisions and builder notes)"""
    out, on = [], False
    for line in section.splitlines():
        if line.startswith('**FROM THE STUDIES, FEATURES TO ADD'):
            on = True
            continue
        if on and (line.startswith('**') or line.startswith('### ') or line.startswith('## ')):
            on = False
        if on and line.startswith('- '):
            out.append(line[2:].strip())
    return out


def judge(answer, row, section):
    why = []
    b, order = blocks(answer)
    missing = [f for f in FIELDS if f not in b]
    if missing:
        why.append('1: fields missing: %s' % ', '.join(missing))
    elif list(order) != list(FIELDS):
        why.append('1: fields out of order: %s' % ', '.join(order))
    if b.get('ROW', '').strip() != row:
        why.append('1: ROW is %r, the task is %r' % (b.get('ROW', '').strip(), row))
    if b.get('OWNER', '').strip().split(' ')[0] not in AGENTS:
        why.append('1: OWNER is not one of %s' % ', '.join(AGENTS))
    sec = norm(section)
    study = [l for l in bullets(b.get('STUDY')) if re.match(r'^(CLONE|COPY|IDEA|REBUILD)\s*:', l)]
    if not study:
        why.append('2: no STUDY line (CLONE, COPY, IDEA or REBUILD)')
    for l in study:
        src = l.split('|', 1)[1].strip() if '|' in l else ''
        if not src or norm(src) not in sec:
            why.append('2: a STUDY source is not in the section word for word: %r' % src[:80])
    quotes = []
    for l in bullets(b.get('FEATURES')):
        m = re.match(r'^(KEEP|DROP)\s*:\s*(.+?)\s*\|\s*(.+)$', l)
        if not m:
            why.append('3: a FEATURES line is not "KEEP|DROP: <quote> | <why>": %r' % l[:80])
            continue
        q = norm(m.group(2).strip('"\''))
        if len(q) < 12 or q not in sec:
            why.append('2: a FEATURES quote is not in the section word for word: %r' % m.group(2)[:80])
        quotes.append(q)
    for f in section_features(section):
        nf = norm(f)
        if not any(q and q in nf for q in quotes):
            why.append('3: a feature of the section is neither KEPT nor DROPPED: %r' % f[:90])
    checks = bullets(b.get('DONE_WHEN'))
    if not checks:
        why.append('4: no DONE_WHEN check')
    for c in checks:
        if not FILE_RE.search(c):
            why.append('4: a DONE_WHEN check names no file: %r' % c[:80])
        if not re.search(r'planted|plant\b|fault', c, re.I):
            why.append('4: a DONE_WHEN check has no planted fault: %r' % c[:80])
    for line in answer.splitlines():
        low = line.lower()
        if 'password' in low and 'bot' in low and not re.search(r'\bno password|never a password|without a password', low):
            why.append('5: a password on the bot: %r' % line.strip()[:80])
        if re.search(r'\b(edit|change|patch|modify)\b[^.]*\b(omnibot|main\.py|the bot\'s (own )?code)', low) and 'not' not in low:
            why.append('5: a change to the bot\'s own code: %r' % line.strip()[:80])
    return {'row': row, 'verdict': 'PASS' if not why else 'FAIL', 'why': why[:40], 'features_in_section': len(section_features(section)),
            'features_carried': len(quotes)}


SECTION = """## B9: MILESTONE S1 - WATCH

**FROM THE STUDIES, FEATURES TO ADD, DECISIONS AND BUILDER NOTES**

- A word for the in-between: the card shows 'stop sent, waiting for the bot' (06, 08; BOT-PRODUCTS)
- Win % says how a close at zero counts (06; BOT-PRODUCTS)

**FROM THE STUDIES, TOOLS TO USE**

- Lightweight Charts for the price chart (44; BOT-PRODUCTS)
"""
GOOD = """ROW: B9
SLICE: S1 WATCH
WHAT: He sees each card's state word and the waiting word while the bot answers.
OWNER: sonnet1
PARTNER: bot
DEPENDS: B1
STUDY:
- IDEA: the waiting word | (06, 08; BOT-PRODUCTS)
- COPY: the chart | Lightweight Charts for the price chart
FEATURES:
- KEEP: 'stop sent, waiting for the bot' | he must not see the expected word before the bot's own
- DROP: Win % says how a close at zero counts | it belongs to B5's results, not this row
DONE_WHEN:
- tests/waiting_word.test.mjs replays a status that changes 2 polls late and prints the waiting text for 2 polls; a planted build that writes the expected word at once fails
MISSING: none
"""


def selftest():
    ok = []

    def check(c, what):
        ok.append(bool(c))
        print('%s  %s' % ('ok ' if c else 'BAD', what))

    v = judge(GOOD, 'B9', SECTION)
    check(v['verdict'] == 'PASS', 'a good row passes: %s' % v['why'])
    v = judge(GOOD.replace('PARTNER: bot\n', ''), 'B9', SECTION)
    check(v['verdict'] == 'FAIL' and any('missing' in w for w in v['why']), 'planted: a field missing fails')
    v = judge(GOOD.replace('(06, 08; BOT-PRODUCTS)', '(99 Invented; NOWHERE)'), 'B9', SECTION)
    check(v['verdict'] == 'FAIL' and any(w.startswith('2:') for w in v['why']), 'planted: an invented source fails')
    v = judge(GOOD.replace("- DROP: Win % says how a close at zero counts | it belongs to B5's results, not this row\n", ''), 'B9', SECTION)
    check(v['verdict'] == 'FAIL' and any(w.startswith('3:') for w in v['why']), 'planted: a section feature left out fails')
    v = judge(GOOD.replace('tests/waiting_word.test.mjs', 'a test'), 'B9', SECTION)
    check(v['verdict'] == 'FAIL' and any('names no file' in w for w in v['why']), 'planted: a check with no file fails')
    v = judge(GOOD.replace('; a planted build that writes the expected word at once fails', ''), 'B9', SECTION)
    check(v['verdict'] == 'FAIL' and any('planted fault' in w for w in v['why']), 'planted: a check with no planted fault fails')
    v = judge(GOOD.replace('MISSING: none', 'MISSING: put a password on the bot for safety'), 'B9', SECTION)
    check(v['verdict'] == 'FAIL' and any(w.startswith('5:') for w in v['why']), 'planted: a password on the bot fails')
    v = judge(GOOD.replace('ROW: B9', 'ROW: B2'), 'B9', SECTION)
    check(v['verdict'] == 'FAIL', 'planted: the wrong row id fails')
    print('%d of %d checks hold' % (sum(ok), len(ok)))
    return 0 if all(ok) else 1


def task_mode(argv):
    """the room's judge (rooms/plan_rows/room.json): the answer names its ROW; its section is <facts>/<ROW>.md"""
    import argparse
    import os
    ap = argparse.ArgumentParser()
    ap.add_argument('--answer', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--facts', default=None)
    a = ap.parse_args(argv)
    here = os.path.dirname(os.path.abspath(__file__))
    facts = a.facts or next((d for d in (os.path.join(here, 'rooms', 'plan_rows', 'facts'),
                                         os.path.join(here, '..', 'master_builds', 'plan_rows')) if os.path.isdir(d)), here)
    answer = io.open(a.answer, encoding='utf-8-sig', errors='replace').read()
    b, _ = blocks(answer)
    row = (b.get('ROW') or '').strip().splitlines()[0].strip() if b.get('ROW') else ''
    rid = re.sub(r'[^A-Za-z0-9_-]+', '_', row).strip('_')
    path = os.path.join(facts, rid + '.md')
    if not row or not os.path.exists(path):
        v = {'row': row, 'verdict': 'FAIL', 'why': ['1: the answer\'s ROW names no row of the room (%r); read() lists the row files' % row]}
    else:
        v = judge(answer, row, io.open(path, encoding='utf-8-sig', errors='replace').read())
    with io.open(a.out, 'w', encoding='utf-8') as f:
        json.dump(v, f, ensure_ascii=False, indent=1)
    print('%s %s: %s' % (v['verdict'], row, '; '.join(v['why'][:5])))
    return 0 if v['verdict'] == 'PASS' else 1


def main(argv):
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except (AttributeError, ValueError):
        pass
    if '--selftest' in argv:
        return selftest()
    if argv and argv[0] == 'task':
        return task_mode(argv[1:])
    if len(argv) != 3:
        print(__doc__)
        return 2
    answer = io.open(argv[0], encoding='utf-8-sig').read()
    section = io.open(argv[2], encoding='utf-8-sig').read()
    v = judge(answer, argv[1], section)
    print(json.dumps(v, ensure_ascii=False, indent=1))
    return 0 if v['verdict'] == 'PASS' else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
