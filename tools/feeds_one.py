"""FEEDS-ONE (site's row 10-27, D2): every feed on the hub measured in one table.

A feed is a hub artifact under <who>/current/data/, or a JSON under <who>/current/reference/ or /report/ (the app reads
some of those as feeds too). For each feed this measures:

- readers: the app's own files (s1/slice apps/, tests left out) and the team's python tools that name the feed's file;
- writer: the scheduled job whose script names the feed, and that job's period;
- writes per day vs writes that changed: measured, not assumed. `sample` polls the hub's artifact list every 60 s; each
  time a feed's `at` moves it reads the body and hashes it twice, whole and with its clock fields taken out
  (generated, updated_at, ...). A write whose clock-free hash equals the last one changed nothing a reader can see.
  The counts in the window are scaled to a day and said as measured over N minutes;
- twin: the other feed that carries the most of the same facts (leaf key + value pairs, clock fields out; Jaccard of
  the two sets). A twin over 0.30 is a candidate to fold into one.

  python tools/feeds_one.py sample --minutes 40 --out studies/out/feeds_one_samples.jsonl
  python tools/feeds_one.py table --samples studies/out/feeds_one_samples.jsonl [--publish]
  python tools/feeds_one.py --selftest

Reads only; publishes one artifact (engine/current/data/feeds-one.json and a .md table) with --publish.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HOME = os.path.expanduser('~')
CC_DIR = os.path.join(HOME, 'B4L_CommandCenter')
JOBS = os.path.join(HOME, 'B4L', 'jobs', 'jobs.json')
# APP-MAIN-LINE (engine 11-27): the app's code is read from its MAIN LINE, the bare repo the git daemon serves
# (~/B4L/git/b4l-suite.git, branch s1/slice; b4l_catalog names it), never from a worktree - the old path
# ~/B4L_work/engine_suite_text was swept, and every feed-age check died on it (NotADirectoryError) from then on.
SUITE = os.environ.get('B4L_SUITE_GIT') or os.path.join(HOME, 'B4L', 'git', 'b4l-suite.git')
APP_REF = 's1/slice' if SUITE.replace(os.sep, '/').rstrip('/').endswith('.git') else 'origin/s1/slice'
OWNERS = ('engine/', 'site/', 'bot/', 'engine_helper/', 'opencode2/', 'nous1/', 'atlas/', 'forge/', 'titan/',
          'opus_boost/', 'computer/')
CLOCK = {'generated', 'generated_at', 'updated', 'updated_at', 'now', 'built', 'built_at', 'asof', 'as_of',
         'published', 'published_at', 'age', 'age_s', 'age_min', 'stamp', 'ts_now', 'took_s', 'seconds', 'elapsed_s',
         'wrote_at', 'checked_at', 'fetched_at', 'read_at', 'run_at', 'next_run'}
NO_WINDOW = 0x08000000 if os.name == 'nt' else 0


PUBLIC = {'public:/feeds/fleet_live.json': 'https://bull4life.com/feeds/fleet_live.json'}
TIME_RE = re.compile(r'\d{4}-\d\d-\d\dT\d\d:\d\d(:\d\d)?(\.\d+)?Z?|\b\d\d:\d\dZ\b|\b\d+ ?(s|min|m|h) ago\b')


def is_feed(rel, extras=False):
    parts = rel.split('/')
    if len(parts) != 4 or parts[1] != 'current':
        return False
    if extras:
        name = parts[3]
        return parts[0] == 'engine' and parts[2] == 'fleet' and (
            rel.endswith('.json') or '.' not in name)
    if parts[2] == 'data':
        return rel.endswith('.json')
    return parts[2] in ('reference', 'report') and rel.endswith('.json')


def hub():
    sys.path.insert(0, CC_DIR)
    import cc  # noqa: E402  (the hub client lives in the Command Center folder)
    return cc.Hub('engine')


def list_feeds(h, extras=False):
    out = {}
    unlisted = []
    for p in (('engine/',) if extras else OWNERS):
        r = None
        for attempt in range(3):
            try:
                r = h.call('/api/artifacts?prefix=' + p, tries=1)
                break
            except Exception:
                if attempt < 2:
                    time.sleep(0.5)
        if r is None:
            unlisted.append(p)
            continue
        for a in r.get('artifacts') or []:
            if is_feed(a.get('rel', ''), extras):
                out[a['rel']] = {'at': a.get('at'), 'bytes': a.get('bytes'), 'by': a.get('by')}
    if unlisted:
        out['_unlisted'] = unlisted
    return out


def strip_clock(x):
    if isinstance(x, dict):
        return {k: strip_clock(v) for k, v in x.items() if k not in CLOCK}
    if isinstance(x, list):
        return [strip_clock(v) for v in x]
    return x


def hashes(body):
    full = hashlib.sha256(body.encode('utf-8')).hexdigest()[:16]
    try:
        doc = json.loads(body)
    except ValueError:
        return full, hashlib.sha256(TIME_RE.sub('', body).encode('utf-8')).hexdigest()[:16]
    if isinstance(doc, dict):
        doc = {k: v for k, v in doc.items() if k != 'ts'}
    stable = hashlib.sha256(json.dumps(strip_clock(doc), sort_keys=True).encode('utf-8')).hexdigest()[:16]
    return full, stable


#: a key that holds a time or an age, not a fact (the strict view: ages and clocks that tick are no change)
TIMEY_KEY = re.compile(r'(^|_)(at|ts|t|age|ago|since|time|when|until|written|built|generated|updated|seen|last|now|'
                       r'secs?|seconds|minutes|min|epoch|stamp|clock|read|fresh|stale|held|idle|wait)(_|$)', re.I)
TIME_VALUE = re.compile(r'^\s*(\d{4}-\d\d-\d\d[T ]\d\d:\d\d(:\d\d(\.\d+)?)?(Z|[+-]\d\d:?\d\d)?|\d\d:\d\dZ|1[6-9]\d{8}(\.\d+)?)\s*$')


def strip_time(x):
    if isinstance(x, dict):
        return {k: strip_time(v) for k, v in x.items() if not TIMEY_KEY.search(str(k))}
    if isinstance(x, list):
        return [strip_time(v) for v in x]
    if isinstance(x, str):
        return TIME_RE.sub('', x) if not TIME_VALUE.match(x) else ''
    return x


def facts_hash(body):
    """the strict hash: every time-like key, time value and 'N min ago' left out; what stays is the facts"""
    try:
        doc = json.loads(body)
    except ValueError:
        return hashlib.sha256(TIME_RE.sub('', body).encode('utf-8')).hexdigest()[:16]
    return hashlib.sha256(json.dumps(strip_time(doc), sort_keys=True).encode('utf-8')).hexdigest()[:16]


def leaves(x, path='', out=None):
    """(key path without list indexes, value) pairs, clock fields out: what a feed says, not where it says it"""
    if out is None:
        out = set()
    if isinstance(x, dict):
        for k, v in x.items():
            if k not in CLOCK:
                leaves(v, k, out)
    elif isinstance(x, list):
        for v in x[:400]:
            leaves(v, path, out)
    elif x is not None and x != '':
        if isinstance(x, float):
            x = round(x, 4)
        out.add((path, str(x)[:80]))
    return out


def jaccard(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / float(len(a | b))


def public_rows(t):
    """the public files the app reads straight (fleet = /feeds/fleet_live.json): its own `ts` is its write time"""
    import urllib.request
    rows = []
    for rel, url in PUBLIC.items():
        row = {'t': int(t), 'rel': rel, 'by': 'engine'}
        try:
            body = urllib.request.urlopen(url, timeout=15).read().decode('utf-8')
            row['bytes'] = len(body)
            ts = (json.loads(body) or {}).get('ts')
            row['at'] = None if ts is None else str(ts)
            row['full'], row['stable'] = hashes(body)
            row['facts'] = facts_hash(body)
        except Exception as e:
            row['err'], row['at'], row['bytes'] = str(e)[:120], None, None
        rows.append(row)
    return rows


def sample(minutes, out, every=60, h=None, now=time.time, sleep=time.sleep, extras=False):
    h = h or hub()
    last = {}
    end = now() + minutes * 60
    n = 0
    with open(out, 'a', encoding='utf-8') as f:
        while True:
            t = now()
            feeds = list_feeds(h, extras)
            if extras:
                for row in public_rows(t):
                    f.write(json.dumps(row) + '\n')
            for rel, a in sorted(feeds.items()):
                if rel.startswith('_'):
                    continue
                row = {'t': int(t), 'rel': rel, 'at': a['at'], 'bytes': a['bytes'], 'by': a['by']}
                if last.get(rel) != a['at']:
                    try:
                        body = h.call('/api/artifacts/read?rel=' + quote(rel), tries=1).get('body') or ''
                        row['full'], row['stable'] = hashes(body)
                        row['facts'] = facts_hash(body)
                    except Exception as e:
                        row['err'] = str(e)[:120]
                    last[rel] = a['at']
                f.write(json.dumps(row) + '\n')
            f.flush()
            n += 1
            if now() + every > end:
                break
            sleep(every)
    return n


def measure(rows):
    """per feed: the window, the writes seen (distinct `at` after the first poll), and the writes that changed"""
    by = {}
    for r in rows:
        by.setdefault(r['rel'], []).append(r)
    out = {}
    for rel, rs in by.items():
        rs.sort(key=lambda r: r['t'])
        t0, t1 = rs[0]['t'], rs[-1]['t']
        writes = changed = facts = 0
        seen_at = {rs[0]['at']}
        prev_stable, prev_facts = rs[0].get('stable'), rs[0].get('facts')
        for r in rs[1:]:
            at = r['at']
            if at is None or at in seen_at:
                continue
            seen_at.add(at)
            writes += 1
            stable, fact = r.get('stable'), r.get('facts')
            if stable is not None:
                if prev_stable is not None and stable != prev_stable:
                    changed += 1
                prev_stable = stable
            if fact is not None:
                if prev_facts is not None and fact != prev_facts:
                    facts += 1
                prev_facts = fact
        mins = (t1 - t0) / 60.0
        strict = rs[0].get('facts') is not None
        out[rel] = {'window_min': round(mins, 1), 'writes': writes, 'changed': changed,
                    'facts_changed': facts if strict else None,
                    'facts_day': round(facts * 1440.0 / mins) if strict and mins >= 10 else None,
                    'writes_day': round(writes * 1440.0 / mins) if mins >= 10 else None,
                    'changed_day': round(changed * 1440.0 / mins) if mins >= 10 else None,
                    'last_at': rs[-1]['at'], 'bytes': rs[-1]['bytes'], 'by': rs[-1]['by']}
    return out


def git(args, cwd):
    return subprocess.run(['git'] + args, cwd=cwd, capture_output=True, text=True, encoding='utf-8',
                          errors='replace', creationflags=NO_WINDOW).stdout


def app_readers(names, cwd=SUITE, ref=APP_REF):
    """the app's non-test files that name each feed's file name"""
    out = {n: [] for n in names}
    for n in names:
        txt = git(['grep', '-l', '-F', n, ref, '--', 'apps', ':!**/*.test.*', ':!**/qa/**', ':!**/fixtures/**'], cwd)
        # with a ref, `git grep -l` prints '<ref>:<path>'; without one it prints the plain path
        out[n] = sorted({l.split(':', 1)[1] if ':' in l and ref else l for l in txt.splitlines() if l})
    return out


def tool_readers(names, dirs):
    """python files outside the app that name the feed's file (writers included; the table says which is which). A
    multi-part job's runner (a top-level JOB_MEMBERS: tools/meters.py) is left out: its text names the feeds its parts
    write (OUTPUTS) and it reads none itself, so it is never a reader (SYSTEM-OPT E5 review)."""
    out = {n: [] for n in names}
    for d in dirs:
        for base, subs, files in os.walk(d):
            subs[:] = [s for s in subs if s not in ('.git', 'node_modules', '__pycache__', '_bak', 'dist', 'mirror')
                       and not s.startswith(('cc2_', '.'))]
            for fn in files:
                if not fn.endswith('.py') or '.bak' in fn:
                    continue
                p = os.path.join(base, fn)
                try:
                    s = open(p, encoding='utf-8', errors='replace').read()
                except OSError:
                    continue
                if job_parts(s) is not None:
                    continue
                for n in names:
                    if n in s:
                        out[n].append(os.path.relpath(p, HOME).replace('\\', '/'))
    return out


def job_parts(src):
    """MULTI-PART JOB (SYSTEM-OPT E5 review): a script that runs several parts, each on its own period, declares them in a
    top-level literal JOB_MEMBERS = ((part, its script beside it, period s), ...) (tools/meters.py). The first part is the
    pass's own step: the job's --only never leaves it out, only its --skip does (meters.tick runs agent_calls so). Read
    with ast, never imported; None when the script declares none or the literal does not read."""
    import ast
    if 'JOB_MEMBERS' not in src:
        return None
    try:
        tree = ast.parse(src)
    except (SyntaxError, ValueError):
        return None
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, 'id', '') == 'JOB_MEMBERS' for t in node.targets):
            try:
                return [(str(m), str(f), int(e)) for m, f, e in ast.literal_eval(node.value)]
            except (ValueError, TypeError, SyntaxError):
                return None
    return None


def _names_in(s, names):
    """the feed names a script's text names: the file name, or its slug in quotes"""
    return [n for n in names if n in s or re.search(r"['\"]%s['\"]" % re.escape(n.rsplit('.', 1)[0]), s)]


def _home_rel(p):
    """a script's path as tool_readers names a file: from HOME, with '/'"""
    try:
        return os.path.relpath(p, HOME).replace('\\', '/')
    except ValueError:                                  # another drive than HOME's
        return os.path.normpath(p).replace('\\', '/')


def job_of(names, jobs_path=JOBS):
    """the scheduled job whose script names the feed: {name: {job, every_s, writes_day_planned}}. A job that runs several
    parts (job_parts) counts as each part on the part's own period, named by the part, without the parts its --skip names
    (another job still runs them) and those its --only does not name (the first part stays, as the job runs it): meters
    runs every 120 s, but it is not a 120 s writer of an hourly feed. A part's name is not its file (site_meter runs
    session_meter.py), so a part's entry also names its script ('script', as tool_readers names it) for build()."""
    try:
        d = json.load(open(jobs_path, encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    jobs = d['jobs'] if isinstance(d, dict) else d
    out = {}

    def add(n, job, e, script=None):
        w = {'job': job, 'every_s': e, 'writes_day_planned': round(86400 / e) if e else None}
        if script:
            w['script'] = script
        out.setdefault(n, []).append(w)
    for j in jobs:
        if not j.get('enabled', True):
            continue
        cwd = (j.get('cwd') or '').replace('{HOME}', HOME)
        argv = [str(a).replace('{HOME}', HOME) for a in j.get('argv') or []]
        for a in argv:
            if not a.endswith(('.py', '.cmd')):
                continue
            p = a if os.path.isabs(a) else os.path.join(cwd or CC_DIR, a)
            try:
                s = open(p, encoding='utf-8', errors='replace').read()
            except OSError:
                continue
            parts = job_parts(s) if a.endswith('.py') else None
            if parts is not None:
                skip = set(argv[argv.index('--skip') + 1].split(',')) if '--skip' in argv[:-1] else set()
                only = argv[argv.index('--only') + 1] if '--only' in argv[:-1] else ''
                only = set(only.split(',')) if only else None          # as meters.main reads it
                for i, (part, script, e) in enumerate(parts):
                    if part in skip or (i and only is not None and part not in only):
                        continue
                    sp = os.path.join(os.path.dirname(p), script)
                    try:
                        ps = open(sp, encoding='utf-8', errors='replace').read()
                    except OSError:
                        continue
                    for n in _names_in(ps, names):
                        add(n, part, e, _home_rel(sp))
                continue
            if a.endswith('.cmd'):
                for m in re.findall(r'[\w\\/:.\-{}%]+\.py', s):
                    try:
                        s += open(os.path.join(os.path.dirname(p), os.path.basename(m)), encoding='utf-8',
                                  errors='replace').read()
                    except OSError:
                        pass
            for n in _names_in(s, names):
                add(n, j['name'], int(j.get('every') or 0))
    # WRITES-DECLARED (site 11-28, engine 87544): a feed that a job DECLARES it writes (jobs.json "writes": ["wifi"]) maps
    # to its declaring jobs alone. A script naming a feed reads it as often as it writes it: 'wifi' named 12 enabled jobs,
    # and even wifi_state.json is named by its readers vitals.py and uptime.py. So while the declared writer is paused, the
    # feed has no enabled writer here, and feed_age_check's paused rule names the paused one with its why.
    declared = {}
    for j in jobs:
        for w in (j.get('writes') or []) if isinstance(j, dict) else []:
            declared.setdefault(str(w).rsplit('.', 1)[0], []).append(j)
    for n in names:
        decl = declared.get(n.rsplit('.', 1)[0])
        if decl is None:
            continue
        out.pop(n, None)
        for j in decl:
            if j.get('enabled', True):
                add(n, j['name'], int(j.get('every') or 0))
    return out


def twins(bodies, floor=0.05):
    """each feed's closest other feed by shared leaf facts"""
    sets = {}
    for rel, body in bodies.items():
        try:
            sets[rel] = leaves(json.loads(body))
        except ValueError:
            continue
    out = {}
    rels = sorted(sets)
    for a in rels:
        best = (0.0, None)
        for b in rels:
            if a != b:
                j = jaccard(sets[a], sets[b])
                if j > best[0]:
                    best = (j, b)
        out[a] = {'twin': best[1] if best[0] >= floor else None, 'shared': round(best[0], 3), 'facts': len(sets[a])}
    return out


def verdict(row):
    if not row['app_readers'] and not row['other_readers']:
        return 'NO READER'
    wd, cd = row.get('writes_day'), row.get('changed_day')
    if wd and cd is not None and wd >= 24 and cd <= wd * 0.25:
        return 'WRITES SAME'
    if row.get('shared', 0) >= 0.30:
        return 'TWIN'
    if row.get('writes_day') == 0 and row.get('planned_day'):
        return 'NOT WRITTEN'
    return 'OK'


def _writer_files(readers, jobs):
    paths = {reader: os.path.normcase(os.path.normpath(reader)) for reader in readers}
    writers = set()
    for job in jobs:
        script = job.get('script')
        if script:
            script = os.path.normcase(os.path.normpath(script))
            if os.path.dirname(script):
                writers.update(reader for reader, path in paths.items() if path == script)
                continue
            matches = [reader for reader, path in paths.items() if os.path.basename(path) == script]
        else:
            name = os.path.normcase(job['job'])
            matches = [reader for reader, path in paths.items() if os.path.splitext(os.path.basename(path))[0] == name]
        # A name alone cannot identify the writer when multiple paths share it.
        if len(matches) == 1:
            writers.add(matches[0])
    return writers


def build(meas, bodies, app, tools, jobs, now):
    tw = twins(bodies)
    rows = []
    for rel in sorted(set(meas) | set(bodies)):
        name = rel.rsplit('/', 1)[-1]
        m = meas.get(rel, {})
        j = jobs.get(name) or []
        readers = tools.get(name, [])
        writer_files = _writer_files(readers, j)
        r = {'feed': rel, 'owner': rel.split('/')[0], 'bytes': m.get('bytes'), 'last_at': m.get('last_at'),
             'app_readers': app.get(name, []),
             'other_readers': [x for x in readers if x not in writer_files],
             'jobs': [k['job'] for k in j], 'planned_day': sum(k['writes_day_planned'] or 0 for k in j) or None,
             'window_min': m.get('window_min'), 'writes': m.get('writes'), 'changed': m.get('changed'),
             'writes_day': m.get('writes_day'), 'changed_day': m.get('changed_day'),
             'twin': (tw.get(rel) or {}).get('twin'), 'shared': (tw.get(rel) or {}).get('shared', 0.0),
             'facts': (tw.get(rel) or {}).get('facts')}
        r['verdict'] = verdict(r)
        rows.append(r)
    counts = {}
    for r in rows:
        counts[r['verdict']] = counts.get(r['verdict'], 0) + 1
    return {'generated': now, 'about': (
        'FEEDS-ONE: every hub feed (<who>/current/data/*.json, reference and report JSONs). readers = the app files '
        '(s1/slice apps/, tests out) and other python tools naming the file, its writer left out; writes and changed '
        'are measured by polling the hub every 60 s over window_min (changed = the body differs with its clock fields '
        'out), scaled to a day; planned_day = the scheduled job\'s period; twin = the feed sharing the most leaf facts '
        '(Jaccard; 0.30 or more is a fold candidate). verdict: NO READER, WRITES SAME (24+ writes a day, a quarter or '
        'fewer change), TWIN, NOT WRITTEN, OK.'), 'counts': counts, 'feeds': rows}


def table_md(doc):
    L = ['# FEEDS-ONE: every hub feed, one table (%s)' % doc['generated'], '', doc['about'], '',
         'counts: ' + ', '.join('%s %d' % kv for kv in sorted(doc['counts'].items())), '',
         '| feed | verdict | app readers | other readers | job | planned/day | writes/day | changed/day | twin (shared) | KB |',
         '|---|---|---|---|---|---|---|---|---|---|']
    for r in sorted(doc['feeds'], key=lambda r: (r['verdict'] == 'OK', r['feed'])):
        L.append('| %s | %s | %d | %d | %s | %s | %s | %s | %s | %s |' % (
            r['feed'], r['verdict'], len(r['app_readers']), len(r['other_readers']), ', '.join(r['jobs']) or '-',
            r['planned_day'] if r['planned_day'] is not None else '-',
            r['writes_day'] if r['writes_day'] is not None else '-',
            r['changed_day'] if r['changed_day'] is not None else '-',
            ('%s (%.2f)' % (r['twin'].rsplit('/', 1)[-1], r['shared'])) if r['twin'] else '-',
            round((r['bytes'] or 0) / 1024.0, 1)))
    return '\n'.join(L) + '\n'


def table(samples, publish=False):
    rows = [json.loads(l) for l in open(samples, encoding='utf-8') if l.strip()]
    meas = measure(rows)
    h = hub()
    bodies = {}
    for rel in sorted(meas):
        try:
            bodies[rel] = h.call('/api/artifacts/read?rel=' + quote(rel), tries=1).get('body') or ''
        except Exception:
            pass
    names = sorted({rel.rsplit('/', 1)[-1] for rel in meas})
    app = app_readers(names)
    dirs = [os.path.join(ROOT, 'tools'), CC_DIR, os.path.join(HOME, 'B4L', 'agents'), os.path.join(HOME, 'B4L_ProcWatch')]
    tools = tool_readers(names, [d for d in dirs if os.path.isdir(d)])
    jobs = job_of(names)
    doc = build(meas, bodies, app, tools, jobs, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
    bad = check(doc)
    if bad:
        print('check FAIL: ' + '; '.join(bad))
        return 1
    md = table_md(doc)
    out = os.path.join(ROOT, 'studies', 'out')
    json.dump(doc, open(os.path.join(out, 'feeds_one.json'), 'w', encoding='utf-8'), indent=1)
    open(os.path.join(out, 'feeds_one.md'), 'w', encoding='utf-8').write(md)
    print(md)
    if publish:
        for slug, ext, body in (('feeds-one', 'json', json.dumps(doc, indent=1)), ('feeds-one', 'md', md)):
            r = h.call('/api/artifacts', {'type': 'data', 'title': 'FEEDS-ONE: every hub feed measured',
                                          'body': body, 'ext': ext, 'slug': slug})
            print('published', r.get('rel'))
    return 0


def check(doc):
    bad = []
    feeds = doc.get('feeds') or []
    if len({r['feed'] for r in feeds}) != len(feeds):
        bad.append('a feed is listed twice')
    for r in feeds:
        if r.get('writes') is not None and r.get('changed') is not None and r['changed'] > r['writes']:
            bad.append('%s: more changed writes than writes' % r['feed'])
        if r.get('twin') == r['feed']:
            bad.append('%s is its own twin' % r['feed'])
    c = {}
    for r in feeds:
        c[r['verdict']] = c.get(r['verdict'], 0) + 1
    if c != doc.get('counts'):
        bad.append('the counts are not the rows')
    return bad


def selftest():
    fails = []

    def ok(c, m):
        print(('PASS ' if c else 'FAIL ') + m)
        if not c:
            fails.append(m)
    ok(is_feed('engine/current/data/free-burn.json') and is_feed('engine/current/reference/burn-modes.json')
       and not is_feed('engine/current/data/v1-08.md') and not is_feed('engine/2026-09-03/guide/data/x.csv'),
       'is_feed: data and reference JSONs only')
    a = json.dumps({'generated': '2026-10-27T19:00:00Z', 'rows': [1, 2]})
    b = json.dumps({'generated': '2026-10-27T19:05:00Z', 'rows': [1, 2]})
    c = json.dumps({'generated': '2026-10-27T19:10:00Z', 'rows': [1, 3]})
    ok(hashes(a)[0] != hashes(b)[0] and hashes(a)[1] == hashes(b)[1] and hashes(b)[1] != hashes(c)[1],
       'hashes: a new clock alone is not a change; new data is')
    rows = [{'t': 0, 'rel': 'x', 'at': 'A', 'bytes': 1, 'by': 'e', 'stable': 's1'},
            {'t': 600, 'rel': 'x', 'at': 'B', 'bytes': 1, 'by': 'e', 'stable': 's1'},
            {'t': 900, 'rel': 'x', 'at': 'B', 'bytes': 1, 'by': 'e'},
            {'t': 1200, 'rel': 'x', 'at': 'C', 'bytes': 1, 'by': 'e', 'stable': 's2'}]
    m = measure(rows)['x']
    ok(m['writes'] == 2 and m['changed'] == 1 and m['writes_day'] == 144 and m['changed_day'] == 72,
       'measure: 2 writes in 20 min, 1 changed, scaled to a day (%s)' % m)
    ok(measure([rows[0], dict(rows[1], t=300)])['x']['writes_day'] is None, 'measure: no per-day figure under a 10-minute window')
    bodies = {'p/current/data/a.json': json.dumps({'agents': [{'id': 'x', 'v': 1}, {'id': 'y', 'v': 2}]}),
              'p/current/data/b.json': json.dumps({'list': [{'id': 'x', 'v': 1}, {'id': 'y', 'v': 2}], 'now': 5}),
              'p/current/data/c.json': json.dumps({'k': 'other'})}
    tw = twins(bodies)
    ok(tw['p/current/data/a.json']['twin'] == 'p/current/data/b.json' and tw['p/current/data/a.json']['shared'] == 1.0
       and tw['p/current/data/c.json']['twin'] is None, 'twins: same facts under other keys found; a lone feed has none')
    meas = {'p/current/data/a.json': {'writes': 10, 'changed': 1, 'writes_day': 288, 'changed_day': 29,
                                      'window_min': 50, 'bytes': 10, 'last_at': 'Z', 'by': 'e'},
            'p/current/data/c.json': {'writes': 0, 'changed': 0, 'writes_day': 0, 'changed_day': 0,
                                      'window_min': 50, 'bytes': 10, 'last_at': 'Z', 'by': 'e'}}
    doc = build(meas, bodies, {'a.json': ['apps/ui/x.ts']}, {'c.json': ['B4L/w.py']},
                {'c.json': [{'job': 'cj', 'every_s': 600, 'writes_day_planned': 144}]}, 'T')
    v = {r['feed']: r['verdict'] for r in doc['feeds']}
    ok(v['p/current/data/a.json'] == 'WRITES SAME', 'verdict: 288 writes a day, 29 changed = WRITES SAME (%s)' % v)
    ok(v['p/current/data/c.json'] == 'NOT WRITTEN' and v['p/current/data/b.json'] == 'NO READER',
       'verdict: a planned feed with no write = NOT WRITTEN; nobody reads b = NO READER (%s)' % v)
    ok(check(doc) == [], 'check: the built table passes (%s)' % check(doc))
    planted = json.loads(json.dumps(doc))
    planted['feeds'][0]['changed'], planted['feeds'][0]['writes'] = 5, 2
    ok(any('more changed' in x for x in check(planted)), 'plant: more changed writes than writes is caught')
    planted = json.loads(json.dumps(doc))
    planted['counts']['OK'] = 9
    ok(any('counts' in x for x in check(planted)), 'plant: wrong counts are caught')
    # sample() with a fake hub and a fake clock: reads a body only when `at` moves
    class FakeHub:
        def __init__(self):
            self.reads, self.k = 0, 0

        def call(self, path, payload=None, tries=1):
            if path.startswith('/api/artifacts/read'):
                self.reads += 1
                return {'body': json.dumps({'v': self.k // 2})}
            self.k += 1 if path.endswith('engine/') else 0
            if path.endswith('engine/'):
                return {'artifacts': [{'rel': 'engine/current/data/f.json', 'at': 'T%d' % (self.k // 2), 'bytes': 1,
                                       'by': 'engine'}]}
            return {'artifacts': []}
    clock = [0.0]
    fh = FakeHub()
    import tempfile
    tmp = os.path.join(tempfile.mkdtemp(), 's.jsonl')
    n = sample(5, tmp, every=60, h=fh, now=lambda: clock[0], sleep=lambda s: clock.__setitem__(0, clock[0] + s))
    got = [json.loads(l) for l in open(tmp, encoding='utf-8')]
    ok(n == 6 and len(got) == 6 and fh.reads == len({g['at'] for g in got}),
       'sample: one poll a minute, a body read only when `at` moved (%d polls, %d reads)' % (n, fh.reads))
    src = ("    'fund': dict(origin='hub', path='/cc2/throne/data', refresh=10, fresh=30, ts='ts', cut=K),\n"
           "    'safe_burn': dict(origin='hubfile', rel='engine/current/reference/burn-modes.json', refresh=300, "
           "fresh=26 * 3600, ts='generated_utc', cut=K),\n"
           "    'fleet_now': dict(origin='hubfile', rel='engine/current/fleet/', refresh=60, fresh=900, ts=None, cut=K),\n"
           "    'memory': dict(origin='report', refresh=300, fresh=24 * 3600, ts=None, cut=K),\n")
    af = app_feeds(src)
    ok(af['safe_burn'] == {'origin': 'hubfile', 'where': 'engine/current/reference/burn-modes.json', 'refresh': 300,
                           'fresh': 93600} and af['memory']['where'] is None and len(af) == 4,
       'app_feeds: every feed of the app\'s reader with its source and periods (%s)' % sorted(af))
    mm = {'engine/current/reference/burn-modes.json': {'window_min': 40, 'writes': 4, 'changed': 1, 'writes_day': 144,
                                                       'changed_day': 36},
          'engine/current/fleet/room-r0.md': {'window_min': 40, 'writes': 10, 'changed': 9, 'writes_day': 360,
                                              'changed_day': 324},
          'engine/current/fleet/room-r1.md': {'window_min': 38, 'writes': 2, 'changed': 2, 'writes_day': 76,
                                              'changed_day': 76}}
    p2 = {r['feed']: r for r in pass2(af, mm, {})}
    ok(p2['safe_burn']['writes_day'] == 144 and p2['fleet_now']['writes'] == 12 and p2['fleet_now']['changed_day'] == 400
       and not p2['fund']['measured'] and 'live' in p2['fund']['why_not'] and not p2['memory']['measured'],
       'pass2: a hub file measured, the room posts summed, a live answer said as not a file')
    # LISTING-BLIP: retries failed prefixes and reports unlisted in out['_unlisted']
    class FlakyPrefixHub:
        def __init__(self):
            self.calls = []
        def call(self, path, tries=1):
            self.calls.append(path)
            if 'site/' in path and len([p for p in self.calls if 'site/' in p]) < 2:
                raise RuntimeError('temporary network blip')
            if 'bot/' in path:
                raise RuntimeError('down')
            return {'artifacts': [{'rel': path.split('=')[1] + 'current/data/x.json', 'at': 'T', 'bytes': 1, 'by': 'tester'}]}

    fph = FlakyPrefixHub()
    lf = list_feeds(fph, extras=False)
    ok(lf.get('_unlisted') == ['bot/'], 'list_feeds retries transient errors and reports unlisted prefixes (%s)' % lf.get('_unlisted'))
    ok('site/current/data/x.json' in lf, 'list_feeds recovered site/ on retry')

    print('selftest: %s' % ('PASS' if not fails else 'FAIL (%d)' % len(fails)))
    return 1 if fails else 0


SIDECAR_RE = re.compile(r"^\s*'(\w+)': dict\(origin='(\w+)'(?:, (?:rel|path)='([^']*)')?.*?refresh=(\d+(?: \* \d+)?), "
                        r"fresh=([\d *]+),", re.M)


def app_feeds(sidecar_src):
    """{feed id: {origin, where, refresh, fresh}} from the app's own reader (apps/cc/src/b4l_cc/feeds.py)"""
    out = {}
    for m in SIDECAR_RE.finditer(sidecar_src):
        num = lambda x: int(eval(x, {'__builtins__': {}}))  # noqa: E731 - '26 * 3600' as written there
        out[m.group(1)] = {'origin': m.group(2), 'where': m.group(3), 'refresh': num(m.group(4)), 'fresh': num(m.group(5))}
    return out


def fleet_folder(meas):
    """the room posts (fleet_now): one row summed over engine/current/fleet/room-r*.md"""
    rows = [m for rel, m in meas.items() if re.match(r'engine/current/fleet/room-r\d+\.md$', rel)]
    if not rows:
        return None
    return {'window_min': max(r['window_min'] for r in rows), 'writes': sum(r['writes'] for r in rows),
            'changed': sum(r['changed'] for r in rows),
            'writes_day': sum(r['writes_day'] or 0 for r in rows), 'changed_day': sum(r['changed_day'] or 0 for r in rows)}


def pass2(feeds, meas, jobs_by_rel):
    """one row per app feed: its source, the writes a day measured, how many changed"""
    rows = []
    for fid, f in feeds.items():
        r = {'feed': fid, 'origin': f['origin'], 'source': f['where'], 'app_asks_s': f['refresh'], 'app_fresh_s': f['fresh']}
        m = None
        if f['origin'] == 'hubfile' and f['where'] == 'engine/current/fleet/':
            m = fleet_folder(meas)
        elif f['origin'] == 'hubfile':
            m = meas.get(f['where'])
        elif fid == 'fleet':
            m = meas.get('public:/feeds/fleet_live.json')
        if m:
            r.update(window_min=m['window_min'], writes=m['writes'], changed=m['changed'], writes_day=m['writes_day'],
                     changed_day=m['changed_day'])
            r['measured'] = True
        else:
            r['measured'] = False
            r['why_not'] = {'hub': 'answered live by the hub on each ask: no file is written',
                            'compute': 'answered live by the compute box on each ask: no file is written',
                            'file': 'a file on the admin\'s own laptop (the drop zone, the workflows list)',
                            'report': 'no source of its own yet (the reader answers "No data yet")'}.get(
                f['origin'], 'not polled')
        r['jobs'] = jobs_by_rel.get(f['where'] or '', [])
        rows.append(r)
    return rows


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if argv and argv[0] == 'sample':
        mins = int(argv[argv.index('--minutes') + 1]) if '--minutes' in argv else 40
        out = argv[argv.index('--out') + 1] if '--out' in argv else os.path.join(ROOT, 'studies', 'out',
                                                                                'feeds_one_samples.jsonl')
        print('polls: %d' % sample(mins, out, extras='--extras' in argv))
        return 0
    if argv and argv[0] == 'table':
        s = argv[argv.index('--samples') + 1] if '--samples' in argv else os.path.join(ROOT, 'studies', 'out',
                                                                                      'feeds_one_samples.jsonl')
        return table(s, '--publish' in argv)
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
