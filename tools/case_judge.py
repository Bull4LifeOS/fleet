#!/usr/bin/env python
"""case_judge.py - keeps a per-clause test case only when its form is right and two runners agree (engine_helper, 2026-10-15).

Opus_boost, 10-15 23:48Z (order 53634): the free fleet writes the cases; a judge in code keeps one only when
  1. its FORM is right: an input, an expected answer, and the library line it cites, and that line EXISTS in the
     library (the file exists, the line number is inside it, and cite.text, when given, is on that line);
  2. TWO RUNNERS AGREE: the same input gives the same expected answer (case and spacing ignored). A disagreement is
     DROPPED, never settled by a third vote; one runner alone is not kept.

A case is one JSON object per line:
  {"clause": "D4.1", "runner": "r0", "input": "...", "expected": "...",
   "cite": {"file": "master_builds/plan_rows/D4.md", "line": 21, "text": "DONE WHEN"}}

    python tools/case_judge.py judge <cases.jsonl> --root <library root> --out <kept.jsonl>

Nothing is sent anywhere; it reads the cases and the library and writes kept.jsonl.
"""
import argparse
import fleet_files as FF  # the void rows (opus_boost 54776)
import json
import os
import re
import sys

REQUIRED = ('clause', 'runner', 'input', 'expected')


def _norm(text):
    return re.sub(r'\s+', ' ', str(text or '')).strip().lower()


CITE_FILE = re.compile(r'Cite file (facts/[A-Za-z0-9_.\-]+)')


def named_source(task_id, room):
    """(file, why): the source file the queued task names ('Cite file facts/D6.md'), read from the room's own queue
    (queue/CC.md, the feed the runner wrote). file is '' and why says which of the three reads failed. opus_boost
    10-16 19:26Z and 19:30Z: a cite from any other file is refused, and the judge fails closed when it cannot read the
    named file (TC494 cited facts/D4.md for a facts/D6.md question)."""
    try:
        with open(os.path.join(room, 'queue', 'CC.md'), encoding='utf-8') as f:
            text = f.read()
    except OSError:
        return '', 'no queue/CC.md in the room folder'
    m = re.search(r'(?m)^### %s(?=\s).*?(?=^### |\Z)' % re.escape(str(task_id)), text, re.S)
    if not m:
        return '', 'the task %s is not in queue/CC.md' % task_id
    found = CITE_FILE.search(m.group(0))
    if not found:
        return '', 'the task %s has no Cite file line' % task_id
    return found.group(1), ''


def named_file(task_id, room):
    """the named source file, or '' (see named_source)"""
    return named_source(task_id, room)[0]


def check_form(case, root, named=''):
    """(ok, reason). A case with any form fault is refused before any agreement is read. `named` is the file the task
    names; when given, the cite must be that file."""
    for key in REQUIRED:
        if not str(case.get(key) or '').strip():
            return False, 'form: %s is missing or empty' % key
    if not str(case.get('expected') or '').strip():
        return False, 'form: no expected answer'
    if not re.fullmatch(r'[0-9]', str(case['runner']).strip()):
        return False, 'runner: not a room runner id (0-9)'
    cite = case.get('cite')
    if not isinstance(cite, dict) or not cite.get('file'):
        return False, 'form: no cite file'
    if named and cite['file'] != named:
        return False, 'file: the task names %s, the cite is %s: the cite must be the named file' % (named, cite['file'])
    if os.path.isabs(cite['file']):
        return False, 'outside: the cited file is an absolute path, the library is named by a path inside its root'
    root_real = os.path.realpath(root)
    path = os.path.realpath(os.path.join(root_real, cite['file']))
    if path != root_real and not path.startswith(root_real + os.sep):
        return False, 'outside: the cited file resolves outside the library root'
    if not os.path.isfile(path):
        return False, 'file: the cited file is not in the library (%s)' % cite['file']
    try:
        line_no = int(cite.get('line'))
    except (TypeError, ValueError):
        return False, 'line: cite line is not a number'
    with open(path, encoding='utf-8') as f:
        lines = f.read().split('\n')
    if line_no < 1 or line_no > len(lines):
        return False, 'line: cited line %d is outside the library file (%d lines)' % (line_no, len(lines))
    cited = _norm(lines[line_no - 1])
    want = cite.get('text') or ''
    if want and want not in lines[line_no - 1]:
        return False, 'line: cited text is not on line %d' % line_no
    # opus_boost 53646: the expected answer and the input must be the library's words, on the cited line
    if _norm(case['expected']) not in cited:
        return False, 'expected: the expected answer is not on cited line %d' % line_no
    if _norm(case['input']) not in cited:
        return False, 'input: the input is not on cited line %d' % line_no
    # opus_boost 53679: the expected must say what the check prints or returns, not repeat its own question or its line
    if _norm(case['expected']) == _norm(case['input']):
        return False, 'expected: copies the input, not an answer'
    if _norm(case['expected']) == cited or _norm(cite.get('text')) == _norm(case['expected']):
        return False, 'expected: copies the cited line, not an answer'
    return True, 'ok'


def agree(cases):
    """(kept, dropped). Cases must already have passed check_form. Grouped by clause and input: one group is kept
    only when two or more DIFFERENT runners give the same normalised expected answer."""
    groups = {}
    for c in cases:
        groups.setdefault((c['clause'], _norm(c['input'])), []).append(c)
    kept, dropped = [], []
    for (clause, _inp), group in groups.items():
        runners = sorted({c['runner'] for c in group})
        answers = {_norm(c['expected']) for c in group}
        if len(runners) < 2:
            dropped.append({'clause': clause, 'cases': group, 'reason': 'one runner alone, not settled'})
        elif len(answers) > 1:
            dropped.append({'clause': clause, 'cases': group, 'reason': 'runners disagree, dropped not voted'})
        else:
            first = group[0]
            kept.append({'clause': clause, 'input': first['input'], 'expected': first['expected'],
                         'cite': first['cite'], 'runners': runners})
    return kept, dropped


def run(src, root, out):
    """Judge a cases file. Returns the summary counts; writes the kept cases to out (JSON lines)."""
    with open(src, encoding='utf-8') as f:
        raw = [json.loads(x) for x in f if x.strip()]
    good, refused, void = [], [], []
    for c in raw:
        ok, why = check_form(c, root)
        if ok and FF.is_void(c.get('task_id'), c.get('room')):      # opus_boost 54776: a void PASS counts 0, never kept
            void.append(c)
        elif ok:
            good.append(c)
        else:
            refused.append({'case': c, 'reason': why})
    kept, dropped = agree(good)
    with open(out, 'w', encoding='utf-8') as f:
        for k in kept:
            f.write(json.dumps(k) + '\n')
    return {'read': len(raw), 'kept': len(kept), 'refused_form': len(refused), 'void': len(void),
            'dropped_agreement': sum(len(d['cases']) for d in dropped), 'refused': refused, 'dropped': dropped}


def task(answer, root, out, task_id='', room_dir=''):
    """The room's judge: one runner's case in, {"verdict": PASS|FAIL, "why": [...]} out, in the plan judge's shape.
    task_id and room_dir (the room's folder, from the judge command) name the task whose source file the cite must be."""
    room = (os.environ.get('B4L_RUNNER') or '').strip()     # set by the room for this job, never by the answer
    try:
        with open(answer, encoding='utf-8') as f:
            case = json.load(f)
    except (ValueError, OSError) as e:
        v = {'verdict': 'FAIL', 'why': ['1: the answer is not one JSON case (%s)' % e]}
    else:
        named, nwhy = named_source(task_id, room_dir) if task_id else ('', '')
        if task_id and not named:                  # opus_boost 19:30Z: fail closed, a cite from any file must not pass
            ok, why = False, 'file: the task\'s named source could not be read (%s)' % nwhy
        else:
            ok, why = check_form(case, root, named)
        if ok and not room:
            ok, why = False, 'runner: the room set no B4L_RUNNER for this job (the id the room started the task on)'
        if ok and str(case['runner']).strip() != room:
            ok, why = False, 'runner: the answer names runner %s, the room started this task on %s' % (case['runner'], room)
        v = {'verdict': 'PASS' if ok else 'FAIL', 'why': [] if ok else [why], 'runner': room}
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(v, f, ensure_ascii=False, indent=1)
    print('%s: %s' % (v['verdict'], '; '.join(v['why']) or 'form is right'))
    return 0 if v['verdict'] == 'PASS' else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description='keep a test case only when its form is right and two runners agree')
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('judge')
    p.add_argument('cases')
    p.add_argument('--root', required=True, help='the library root that the cite.file paths are under')
    p.add_argument('--out', required=True)
    t = sub.add_parser('task', help='the room judge: one runner\'s case (a JSON file) in, a verdict out')
    t.add_argument('--answer', required=True)
    t.add_argument('--root', required=True)
    t.add_argument('--out', required=True)
    t.add_argument('--task', default='', help='the task id the answer is for (the judge command passes {task})')
    t.add_argument('--room', default='', help='the room folder that holds queue/CC.md (the judge command passes {room})')
    a = ap.parse_args(argv)
    if a.cmd == 'task':
        return task(a.answer, a.root, a.out, a.task, a.room)
    s = run(a.cases, a.root, a.out)
    print('read %d, kept %d, refused on form %d, dropped on agreement %d (cases)' %
          (s['read'], s['kept'], s['refused_form'], s['dropped_agreement']))
    for r in s['refused']:
        print('  refused %s %s: %s' % (r['case'].get('clause'), r['case'].get('runner'), r['reason']))
    for d in s['dropped']:
        print('  dropped %s: %s' % (d['clause'], d['reason']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
