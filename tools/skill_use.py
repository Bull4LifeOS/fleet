#!/usr/bin/env python3
"""skill_use.py - SKILL-USE (engine 11-21, SuperLeader phase 3): keep engine's own skills alive by measurement.

The admin, 11-21: "what super leader do with skills he write to him self?" Measured that evening: in 107 engine
transcripts over 14 days the Skill tool fired 17 times and SKILL.md files were read about 36 times; 10 of 23 skills in
~/.claude-engine/skills never loaded (study-method among them, through a night of confirm reads), and 19 of 23
descriptions summarized the skill instead of naming its triggers (superpowers writing-skills and mattpocock
writing-for-agents: a description is a context pointer, it says WHEN). A skill nobody loads is context load for nothing.

Per skill (engine's profile skills and the repo's .claude/skills): its loads in the window (Skill tool calls plus
SKILL.md reads by Read or Bash in engine's own transcripts), its description's form (a trigger: "Use when/before ..."),
its size, and whether it is user-invoked (disable-model-invocation: never counted as unused). It also reads the age of
the last retro (~/B4L/agents/engine/retro.jsonl, one line per retro: the retro skill writes it), so the vitals meter can
call an overdue retro RED and LEAD-HOLD holds the turn for it.

    python -X utf8 -B tools/skill_use.py              the table
    python -X utf8 -B tools/skill_use.py --record     also write ~/B4L/agents/engine/skill_use.json (the job)
    python -X utf8 -B tools/skill_use.py --selftest
"""
import collections
import glob
import json
import os
import re
import sys
import time
try:  # REPLACE-SAFE (engine 11-23): a reader's lock on Windows never kills the pass
    from state_io import replace as _safe_replace
except ImportError:  # copied alone (the box): the bare replace, as before
    _safe_replace = os.replace

HOME = os.path.expanduser('~')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRANSCRIPTS = os.path.join(HOME, '.claude-engine', 'projects', 'C--Users-xxxxx-Desktop-bull4life-engine-v9')
SKILL_DIRS = (os.path.join(HOME, '.claude-engine', 'skills'), os.path.join(ROOT, '.claude', 'skills'))
RETRO_LOG = os.path.join(HOME, 'B4L', 'agents', 'engine', 'retro.jsonl')
OUT = os.path.join(HOME, 'B4L', 'agents', 'engine', 'skill_use.json')
WINDOW_DAYS = 14
SKILL_CALL = re.compile(r'"name":"Skill","input":\{"skill":"([^"]+)"')
SKILL_READ = re.compile(r'skills[\\/]+(?:\\\\)?([A-Za-z0-9_.-]+)[\\/]+(?:\\\\)?SKILL\.md')
TRIGGER = re.compile(r'^\W*Use (when|before|whenever|for|after|at)\b', re.I)   # SKILL-TRIGGERS 11-24: 'Use at every wake' is one too


def loads(tdir=TRANSCRIPTS, days=WINDOW_DAYS, now=None):
    """(Counter of loads by skill name, transcripts read) over the window, from engine's own tool calls only"""
    now = time.time() if now is None else now
    c, n = collections.Counter(), 0
    for f in glob.glob(os.path.join(tdir, '*.jsonl')):
        if now - os.path.getmtime(f) > days * 86400:
            continue
        n += 1
        with open(f, encoding='utf-8', errors='replace') as fh:
            for ln in fh:
                if '"type":"assistant"' not in ln:
                    continue
                for m in SKILL_CALL.finditer(ln):
                    c[m.group(1).split(':')[-1]] += 1
                if 'SKILL.md' in ln and ('"name":"Read"' in ln or '"name":"Bash"' in ln):
                    for name in set(SKILL_READ.findall(ln)):
                        c[name] += 1
    return c, n


def frontmatter(path):
    try:
        with open(path, encoding='utf-8', errors='replace') as f:
            s = f.read()
    except OSError:
        return None, 0
    m = re.match(r'^---\s*\n(.*?)\n---', s, re.S)
    fm = {}
    if m:
        for k in ('name', 'description', 'disable-model-invocation'):
            km = re.search(r'^%s:\s*(.*?)(?=^\w[\w-]*:|\Z)' % re.escape(k), m.group(1), re.S | re.M)
            if km:
                fm[k] = re.sub(r'\s+', ' ', km.group(1)).strip().strip('"\'>|').strip()
    return fm, len(s)


def skills(dirs=SKILL_DIRS):
    out = []
    for d in dirs:
        for p in sorted(glob.glob(os.path.join(d, '*', 'SKILL.md'))):
            fm, size = frontmatter(p)
            if fm is None:
                continue
            name = fm.get('name') or os.path.basename(os.path.dirname(p))
            out.append({'name': name, 'dir': os.path.basename(os.path.dirname(p)), 'bytes': size,
                        'trigger': bool(TRIGGER.match(fm.get('description') or '')),
                        'user_invoked': str(fm.get('disable-model-invocation', '')).lower() == 'true',
                        'description': (fm.get('description') or '')[:140], 'home': d})
    return out


def retro_age_h(path=RETRO_LOG, now=None):
    now = time.time() if now is None else now
    last = None
    try:
        with open(path, encoding='utf-8') as f:
            for ln in f.read().splitlines()[-50:]:
                try:
                    d = json.loads(ln)
                except ValueError:
                    continue
                if isinstance(d, dict) and d.get('t'):
                    last = max(last or 0, float(d['t']))
    except OSError:
        return None
    return None if last is None else round((now - last) / 3600.0, 1)


def installed_at(path):
    """SKILL-NEW: when a skill folder came onto this machine - its creation time on Windows (a copy keeps the files' old
    mtimes, never the folder's creation), else its oldest stat time; None unread"""
    try:
        st = os.stat(path)
        return st.st_ctime if os.name == 'nt' else min(st.st_ctime, st.st_mtime)
    except OSError:
        return None


def audit(tdir=TRANSCRIPTS, dirs=SKILL_DIRS, retro=RETRO_LOG, now=None, installed=None):
    now = time.time() if now is None else now
    c, n = loads(tdir, now=now)
    rows = []
    for s in skills(dirs):
        s['loads'] = c.get(s['name'], 0) + (c.get(s['dir'], 0) if s['dir'] != s['name'] else 0)
        at = (installed or installed_at)(os.path.join(s['home'], s['dir']))
        s['new'] = at is not None and now - at < WINDOW_DAYS * 86400     # SKILL-NEW: younger than the window
        rows.append(s)
    # SKILL-NEW (engine 11-30): 3 of the 6 'unused' skills were installed that evening - hours old, not 14 days unloaded
    unused = [s['name'] for s in rows if s['loads'] == 0 and not s['user_invoked'] and not s['new']]
    return {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now)), 't': int(now), 'days': WINDOW_DAYS,
            'transcripts': n, 'skills': rows, 'unused': unused,
            'new': [s['name'] for s in rows if s['new'] and s['loads'] == 0 and not s['user_invoked']],
            'not_trigger': [s['name'] for s in rows if not s['trigger'] and not s['user_invoked']],
            'retro_age_h': retro_age_h(retro, now)}


def text(a):
    L = ['SKILL USE %s: %d skills, %d transcripts in %d days; unused %d, descriptions not a trigger %d; last retro %s'
         % (a['at'], len(a['skills']), a['transcripts'], a['days'], len(a['unused']), len(a['not_trigger']),
            'never' if a['retro_age_h'] is None else '%.1f h ago' % a['retro_age_h'])]
    for s in sorted(a['skills'], key=lambda s: (s['loads'], s['name'])):
        L.append('  %4d  %-26s %-7s %6d B  %s' % (s['loads'], s['name'][:26], 'trigger' if s['trigger'] else
                                                  ('user' if s['user_invoked'] else 'SUMMARY'), s['bytes'], s['description'][:70]))
    return '\n'.join(L)


def selftest():
    import tempfile
    ok, n = 0, 0

    def t(cond, what):
        nonlocal ok, n
        n += 1
        ok += 1 if cond else 0
        print(('ok   ' if cond else 'FAIL ') + what)
    d = tempfile.mkdtemp()
    tdir, sdir = os.path.join(d, 'tr'), os.path.join(d, 'sk')
    os.makedirs(tdir)
    for name, desc, extra in (('alpha', 'Use when a check is red.', ''), ('beta', 'The engine method for studies.', ''),
                              ('gamma', 'Use before reporting a state.', ''), ('cmd', 'A command.', 'disable-model-invocation: true\n')):
        os.makedirs(os.path.join(sdir, name))
        with open(os.path.join(sdir, name, 'SKILL.md'), 'w', encoding='utf-8') as f:
            f.write('---\nname: %s\ndescription: "%s"\n%s---\nbody\n' % (name, desc, extra))
    with open(os.path.join(tdir, 's1.jsonl'), 'w', encoding='utf-8') as f:
        f.write('{"type":"assistant","message":{"content":[{"type":"tool_use","name":"Skill","input":{"skill":"userSettings:alpha"}}]}}\n')
        f.write('{"type":"assistant","message":{"content":[{"type":"tool_use","name":"Read","input":{"file_path":"C:\\\\Users\\\\x\\\\skills\\\\beta\\\\SKILL.md"}}]}}\n')
        f.write('{"type":"user","message":{"content":"the admin typed skills/gamma/SKILL.md"}}\n')
    old = os.path.join(tdir, 'old.jsonl')
    with open(old, 'w', encoding='utf-8') as f:
        f.write('{"type":"assistant","message":{"content":[{"type":"tool_use","name":"Skill","input":{"skill":"gamma"}}]}}\n')
    os.utime(old, (time.time() - 30 * 86400, time.time() - 30 * 86400))
    rl = os.path.join(d, 'retro.jsonl')
    now = time.time()
    with open(rl, 'w', encoding='utf-8') as f:
        f.write(json.dumps({'t': int(now - 36 * 3600), 'taken': ['x']}) + '\n')
    a = audit(tdir, (sdir,), rl, now, installed=lambda d: now - 30 * 86400)   # SKILL-NEW: the planted skills are old ones
    by = {s['name']: s for s in a['skills']}
    t(by['alpha']['loads'] == 1 and by['beta']['loads'] == 1, 'a Skill call (prefix stripped) and a SKILL.md Read both count as loads')
    t(by['gamma']['loads'] == 0, "a user's text naming a skill and a transcript older than the window do not count")
    t(a['unused'] == ['gamma'], 'unused lists the model-invoked skill with no load, never the user-invoked command (got %s)' % a['unused'])
    t(by['alpha']['trigger'] and by['gamma']['trigger'] and not by['beta']['trigger'] and a['not_trigger'] == ['beta'],
      'a "Use when/before" description is a trigger; a summary is not')
    t(TRIGGER.match('Use at every wake, after a restart.') and not TRIGGER.match('Ship one setting. Use when a hunt passes.'),
      'SKILL-TRIGGERS: "Use at every wake" is a trigger; a summary with its "Use when" buried later is not')
    t(a['transcripts'] == 1 and abs(a['retro_age_h'] - 36.0) < 0.2, 'the window counts 1 transcript; the last retro is 36 h old')
    t(retro_age_h(os.path.join(d, 'none.jsonl'), now) is None, 'no retro log: the age is None (never retro-ed)')
    print('SKILL USE SELFTEST: %d of %d' % (ok, n))
    return 0 if ok == n else 1


def main(argv):
    if '--selftest' in argv:
        return selftest()
    a = audit()
    if '--record' in argv:
        tmp = OUT + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(a, f, indent=1)
        _safe_replace(tmp, OUT)
    print(json.dumps(a, indent=1) if '--json' in argv else text(a))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
