#!/usr/bin/env python3
"""pause_ledger.py - every pause on this laptop, with its owner and its end (PAUSE-LEDGER, engine 11-20, row t_261120153755c0c80e).

Why: the 11-19 burn paused jobs and seats to save the machine, and nothing said when each pause should end. A day later
three jobs (autoship_step, loop_v2_tick, local_sweep) were still off, and the burn's seat parking (board_pass) stopped
nine free seats again five minutes after they were resumed: the ship chain sat 118 h with no output. A pause is now a
claim with an end: this tool lists every one and flags the two kinds that cost us.

  NO-END   the pause names no end: no `until` field and no "until ..." in its reason
  DUE      its end has come: `until` names a row that is done or void, or a UTC time that has passed

Sources (read-only): ~/B4L/jobs/jobs.json (enabled false: owner, why_paused, until), the Command Center's
agent_modes.json (mode paused: by, at, why, until), and the CPU-OFF switch ~/B4L/no_cpu_research (its first word and age).
A pause's `until` is a row id (t_...), an ISO UTC time, or 'admin' (the admin's own pause, never flagged DUE).

    python -X utf8 -B tools/pause_ledger.py            the list, flagged first
    python -X utf8 -B tools/pause_ledger.py --json
    python -X utf8 -B tools/pause_ledger.py --selftest
"""
import json
import os
import re
import sys
import time
from state_io import replace as _safe_replace

HOME = os.path.expanduser('~')
JOBS = os.path.join(HOME, 'B4L', 'jobs', 'jobs.json')
MODES = os.path.join(HOME, 'B4L_CommandCenter', 'agent_modes.json')
SWITCH = os.path.join(HOME, 'B4L', 'no_cpu_research')
ROW_RX = re.compile(r'\bt_[0-9a-f]{18}\b')
UNTIL_RX = re.compile(r'\buntil\b', re.I)


def _epoch(s):
    m = re.match(r'(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d)(?::(\d\d))?', str(s or ''))
    if not m:
        return None
    import calendar
    return calendar.timegm(tuple(int(x or 0) for x in m.groups()) + (0, 0, 0))


def _load(path, default):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def pauses(jobs=None, modes=None, switch=None):
    """-> [{'kind', 'name', 'owner', 'since', 'why', 'until'}] from the three sources (None = read the live file)"""
    out = []
    jobs = _load(JOBS, []) if jobs is None else jobs
    items = jobs.get('jobs', jobs) if isinstance(jobs, dict) else jobs
    if isinstance(items, dict):
        items = [dict(v, name=k) for k, v in items.items()]
    for j in items or []:
        if isinstance(j, dict) and j.get('enabled') is False:
            out.append({'kind': 'job', 'name': j.get('name'), 'owner': j.get('owner') or '?', 'since': j.get('paused_at'),
                        'why': str(j.get('why_paused') or j.get('why') or ''), 'until': j.get('until')})
    modes = _load(MODES, {}) if modes is None else modes
    for name, m in (modes or {}).items():
        if isinstance(m, dict) and m.get('mode') == 'paused':
            out.append({'kind': 'seat', 'name': name, 'owner': m.get('by') or '?', 'since': m.get('at'),
                        'why': str(m.get('why') or ''), 'until': m.get('until')})
    if switch is None:
        try:
            with open(SWITCH, encoding='utf-8') as f:
                word = (f.read().split() or [''])[0]
            switch = {'word': word, 'since': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(os.path.getmtime(SWITCH)))}
        except OSError:
            switch = {}
    if switch:
        out.append({'kind': 'switch', 'name': 'no_cpu_research (%s)' % switch.get('word'), 'owner': 'engine',
                    'since': switch.get('since'), 'why': 'CPU research off on the laptop', 'until': switch.get('until') or 'admin'})
    return out


def judge(p, row_status=None, now=None):
    """-> ('ok' | 'NO-END' | 'DUE', why). row_status(id) -> the row's status or None (unknown)."""
    now = time.time() if now is None else now
    until = str(p.get('until') or '').strip()
    if not until:
        if UNTIL_RX.search(p.get('why') or ''):
            rows = ROW_RX.findall(p.get('why') or '')
            if rows and row_status:
                ended = [r for r in rows if row_status(r) in ('done', 'void')]
                if ended:
                    return 'DUE', 'its reason waits on %s, which is %s' % (ended[0], row_status(ended[0]))
            return 'ok', 'its reason names an end in words'
        return 'NO-END', 'no until field and no end in its reason'
    if until == 'admin':
        return 'ok', "the admin's own pause"
    if ROW_RX.fullmatch(until):
        st = row_status(until) if row_status else None
        return ('DUE', 'its row %s is %s' % (until, st)) if st in ('done', 'void') else ('ok', 'its row %s is %s' % (until, st or 'unread'))
    t = _epoch(until)
    if t is not None:
        return ('DUE', 'its end %s has passed' % until) if t <= now else ('ok', 'ends %s' % until)
    return 'NO-END', 'until %r is not a row, a time or admin' % until


def _row_status_live():
    sys.path.insert(0, os.path.join(HOME, 'B4L_CommandCenter'))
    try:
        from cc import Hub
        h = Hub('engine')
    except (Exception, SystemExit):                       # noqa: BLE001 (rows read as unknown)
        return None
    cache = {}

    def st(rid):
        if rid not in cache:
            try:
                cache[rid] = ((h.call('/api/v2/tasks/%s' % rid) or {}).get('task') or {}).get('status')
            except (Exception, SystemExit):               # noqa: BLE001
                cache[rid] = None
        return cache[rid]
    return st


def report(ps, row_status=None, now=None):
    lines, flagged = [], 0
    judged = [(judge(p, row_status, now), p) for p in ps]
    judged.sort(key=lambda x: (x[0][0] == 'ok', x[1]['kind'], str(x[1]['name'])))
    for (verdict, why), p in judged:
        flagged += verdict != 'ok'
        lines.append('%-7s %-6s %-22s owner %-10s %s' % (verdict, p['kind'], str(p['name'])[:22], p['owner'], why))
    return flagged, lines


# PAUSE-RESUME (ENGINE-RSI P3, engine 11-25): the admin 11-24 ~6:2x PM: "stop the free fleet loop ... stop them all, we
# will resume them later". engine paused 14 jobs by hand, overwriting each job's `why` with "PAUSED ...; was: <old>", and
# its resume was a sentence ("set enabled true on each job"). A pause is now one command each way, kept as a named SET:
#   pause <SET> --jobs a,b --why "<reason>" [--until admin|t_<row>|<UTC>] [--by <agent>] [--dry]
#   resume <SET> [--dry]
# pause writes PAUSED_<SET>.json beside the plans and sets enabled false with why_paused / until / paused_at /
# paused_by, never touching `why`; resume enables every job of the set, drops those fields, and puts back a `why` the
# old hand form overwrote (the text after "; was: "). Both write jobs.json whole through a temp file (the runner re-reads
# it on change). The ledger above then reads the pause with its end (until 'admin' is never flagged).
SETS = os.path.join(HOME, 'B4L', 'agents', 'engine', 'plans')
PAUSE_KEYS = ('why_paused', 'until', 'paused_at', 'paused_by')


def set_path(name, root=None):
    n = str(name or '').strip()
    n = n[len('PAUSED_'):] if n.upper().startswith('PAUSED_') else n
    return os.path.join(root or SETS, 'PAUSED_%s.json' % n.upper().replace('.JSON', ''))


def pause_jobs(doc, names, why, until='admin', by='engine', at=None):
    """pure: (doc, the names it paused); unknown names are skipped, `why` is never changed"""
    at = at or time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    done = []
    for j in doc.get('jobs') or []:
        if isinstance(j, dict) and j.get('name') in names and j.get('enabled', True) is not False:
            j.update(enabled=False, why_paused=why, until=until, paused_at=at, paused_by=by)
            done.append(j['name'])
    return doc, done


def resume_jobs(doc, names, stamp=None):
    """pure: (doc, the names it resumed); an overwritten why ('PAUSED ...; was: <old>') gets <old> back.
    stamp: the set's own pause time - CODEX-VERIFY on e91dd596: a job that carries ANOTHER pause's stamp (paused again
    since, by anyone) is that pause's and is left alone; a job with no stamp (tonight's hand form) is this set's."""
    done = []
    for j in doc.get('jobs') or []:
        if not (isinstance(j, dict) and j.get('name') in names):
            continue
        mine = stamp.get(j['name']) if isinstance(stamp, dict) else stamp
        if mine and j.get('paused_at') and j.get('paused_at') != mine:
            continue
        if j.get('enabled') is False:
            j['enabled'] = True
            done.append(j['name'])
        for k in PAUSE_KEYS:
            j.pop(k, None)
        w = str(j.get('why') or '')
        if w.startswith('PAUSED ') and '; was: ' in w:
            j['why'] = w.split('; was: ', 1)[1]
    return doc, done


def _write_jobs(doc, path=None):
    path = path or JOBS
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(doc, f, indent=1, ensure_ascii=False)
    _safe_replace(tmp, path)


def _opt(argv, flag, default=None):
    return argv[argv.index(flag) + 1] if flag in argv and len(argv) > argv.index(flag) + 1 else default


def cmd_pause(argv, jobs_path=None, root=None):
    name = argv[1] if len(argv) > 1 else ''
    names = [x.strip() for x in str(_opt(argv, '--jobs', '')).split(',') if x.strip()]   # CODEX-VERIFY: "a, b"
    why = _opt(argv, '--why', '')
    if not name or not names or len(why) < 10:
        print('pause: name the set, --jobs a,b and --why "<the reason, 10+ characters>"')
        return 2
    doc = _load(jobs_path or JOBS, None)
    if not isinstance(doc, dict):
        print('pause: %s cannot be read' % (jobs_path or JOBS))
        return 2
    until, by = _opt(argv, '--until', 'admin'), _opt(argv, '--by', 'engine')
    # a job already off is another pause's (its owner resumes it): left alone and named, never taken into this set
    off = sorted(j['name'] for j in doc.get('jobs') or [] if isinstance(j, dict) and j.get('name') in names
                 and j.get('enabled') is False)
    at = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())       # one stamp: the jobs' paused_at and the set's record
    doc, done = pause_jobs(doc, names, why, until, by, at=at)
    print('pause %s: %d job(s) %s%s%s' % (name, len(done), ', '.join(done) or '-',
                                         ('; already off, left to its owner: %s' % ', '.join(off)) if off else '',
                                         ' (dry)' if '--dry' in argv else ''))
    if '--dry' not in argv and done:
        sp = set_path(name, root)
        prev = _load(sp, None)
        fresh = not isinstance(prev, dict) or bool(prev.get('resumed_at'))   # CODEX-VERIFY: a resumed set starts fresh
        stamps = {} if fresh else dict(prev.get('stamps') or {})
        stamps.update({n: at for n in done})
        rec = {'at': at, 'by': by, 'word': why, 'until': until,
               'resume': 'python -X utf8 -B tools/pause_ledger.py resume %s' % name,
               'jobs': sorted(set(([] if fresh else list(prev.get('jobs') or [])) + done), key=str),
               'stamps': stamps, 'left_alone': off}

        def put(body):
            tmp = sp + '.tmp'
            with open(tmp, 'w', encoding='utf-8') as f:
                json.dump(body, f, indent=1, ensure_ascii=False)
            _safe_replace(tmp, sp)
        try:                                             # CODEX-VERIFY: the resume record is written BEFORE any job stops
            put(rec)
        except OSError as e:
            print('pause %s: NOT paused - the set file %s cannot be written (%s)' % (name, sp, type(e).__name__))
            return 2
        try:
            _write_jobs(doc, jobs_path)
        except OSError as e:                             # CODEX-VERIFY on e91dd596: no record of a pause that never happened
            try:
                put(prev) if isinstance(prev, dict) else os.remove(sp)
            except OSError:
                pass
            print('pause %s: NOT paused - jobs.json cannot be written (%s); the set file is put back' % (name, type(e).__name__))
            return 2
    return 0


def cmd_resume(argv, jobs_path=None, root=None):
    name = argv[1] if len(argv) > 1 else ''
    sp = set_path(name, root)
    rec = _load(sp, None)
    if not isinstance(rec, dict) or not rec.get('jobs'):
        print('resume: no pause set %s (%s)' % (name, sp))
        return 2
    if rec.get('resumed_at') and '--again' not in argv:   # CODEX-VERIFY: a repeat would undo pauses made since
        print('resume %s: already resumed at %s - a job paused since is another pause; --again to force' % (name, rec['resumed_at']))
        return 2
    doc = _load(jobs_path or JOBS, None)
    if not isinstance(doc, dict):
        print('resume: %s cannot be read' % (jobs_path or JOBS))
        return 2
    names = {j if isinstance(j, str) else str((j or {}).get('name') or '') for j in rec['jobs']}   # names or {name: ...}
    doc, done = resume_jobs(doc, names - {''}, stamp=rec.get('stamps') or rec.get('at'))
    print('resume %s: %d job(s) on again: %s%s' % (name, len(done), ', '.join(done) or '-', ' (dry)' if '--dry' in argv else ''))
    if '--dry' not in argv:
        _write_jobs(doc, jobs_path)
        rec['resumed_at'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
        with open(sp, 'w', encoding='utf-8') as f:
            json.dump(rec, f, indent=1, ensure_ascii=False)
    return 0


def selftest():
    now = _epoch('2026-11-20T16:00:00Z')
    status = {'t_261120153359000001': 'done', 't_261120153359000002': 'claimed'}.get
    jobs = [{'name': 'autoship_step', 'enabled': False, 'owner': 'engine',
             'why_paused': 'off until the CPU lane runs on the GPU (row CPU-LANE-TO-GPU t_261120153359000001)'},
            {'name': 'seat_stop', 'enabled': False, 'owner': 'engine', 'why_paused': 'machines first: the parked seats pause'},
            {'name': 'loop_v2_tick', 'enabled': False, 'owner': 'engine', 'why_paused': 'x', 'until': 't_261120153359000002'},
            {'name': 'gate', 'enabled': False, 'owner': 'engine', 'why_paused': 'x', 'until': '2026-11-20T12:00Z'},
            {'name': 'live_job', 'enabled': True}]
    modes = {'gemini_paid': {'mode': 'paused', 'by': 'admin', 'why': 'DEAD: out of credits', 'until': 'admin'},
             'router1': {'mode': 'paused', 'by': 'engine', 'why': 'engine pressed stop'}, 'atlas': {'mode': 'night'}}
    ps = pauses(jobs, modes, {'word': 'layer_code', 'since': '2026-11-20T09:40:00Z'})
    v = {p['name']: judge(p, status, now)[0] for p in ps}
    checks = [
        ('every disabled job, paused seat and the switch is listed (7)', len(ps) == 7),
        ('an enabled job and a night seat are not pauses', 'live_job' not in v and 'atlas' not in v),
        ('a reason that waits on a row now done is DUE (autoship_step, the 11-20 case)', v['autoship_step'] == 'DUE'),
        ('a pause with no end in its reason is NO-END (seat_stop, router1)', v['seat_stop'] == 'NO-END' and v['router1'] == 'NO-END'),
        ('until a claimed row is ok; until a passed time is DUE', v['loop_v2_tick'] == 'ok' and v['gate'] == 'DUE'),
        ("the admin's pause is never flagged", v['gemini_paid'] == 'ok'),
        ('the flagged lines come first', report(ps, status, now)[1][0].split()[0] in ('DUE', 'NO-END')),
    ]
    # PAUSE-RESUME: one command each way, on a temp jobs file and set folder (never the live ones)
    import tempfile
    d = tempfile.mkdtemp(prefix='pause_ledger_')
    jp = os.path.join(d, 'jobs.json')
    legacy = 'PAUSED 2026-11-24T23:21:26Z by engine (the admin: free fleet stopped); was: POST-ON-DEMAND: asks every 180 s'
    _write_jobs({'schema': 1, 'jobs': [{'name': 'hlev', 'enabled': True, 'why': 'THE ONE HLEV JOB'},
                                       {'name': 'loop_v2_tick', 'enabled': False, 'why': legacy},
                                       {'name': 'other', 'enabled': True, 'why': 'stays'}]}, jp)
    rc_bad = cmd_pause(['pause', 'T1', '--jobs', 'hlev'], jp, d)
    cmd_pause(['pause', 'T1', '--jobs', 'hlev,nope', '--why', 'the admin: stop the loops for the RSI'], jp, d)
    after = {j['name']: j for j in _load(jp, {})['jobs']}
    checks.append(('pause: refuses with no reason; sets enabled false with why_paused and until admin; why untouched',
                   rc_bad == 2 and after['hlev']['enabled'] is False and after['hlev']['until'] == 'admin'
                   and after['hlev']['why'] == 'THE ONE HLEV JOB' and after['other']['enabled'] is True))
    rec = _load(set_path('T1', d), {})
    rec['jobs'] = list(rec.get('jobs', [])) + [{'name': 'loop_v2_tick', 'why': 'x'}]   # tonight's hand form: {name: ...}
    with open(set_path('T1', d), 'w', encoding='utf-8') as f:
        json.dump(rec, f)
    cmd_resume(['resume', 'T1', '--dry'], jp, d)
    dry_same = _load(jp, {})['jobs'][1]['enabled'] is False
    cmd_resume(['resume', 'T1'], jp, d)
    back = {j['name']: j for j in _load(jp, {})['jobs']}
    checks.append(('resume: --dry writes nothing; then every job of the set is on, the pause fields gone, and the hand '
                   "form's overwritten why comes back", dry_same and back['hlev']['enabled'] is True
                   and 'why_paused' not in back['hlev'] and back['loop_v2_tick']['enabled'] is True
                   and back['loop_v2_tick']['why'] == 'POST-ON-DEMAND: asks every 180 s'
                   and bool(_load(set_path('T1', d), {}).get('resumed_at'))))
    checks.append(('the set file names its own resume command', 'resume T1' in str(rec.get('resume'))))
    # CODEX-VERIFY on 3236e65d: names with spaces; a repeat resume; a resumed set reused; another owner's pause left alone
    _write_jobs({'jobs': [{'name': 'a', 'enabled': True, 'why': 'A'}, {'name': 'b', 'enabled': True, 'why': 'B'},
                          {'name': 'c', 'enabled': False, 'why_paused': 'site: off for the deploy'}]}, jp)
    cmd_pause(['pause', 'T2', '--jobs', 'a, c', '--why', 'the admin: stop a for the night'], jp, d)
    j2 = {j['name']: j for j in _load(jp, {})['jobs']}
    r2 = _load(set_path('T2', d), {})
    checks.append(('pause: "a, c" matches a; c (another owner\'s pause) is left alone and named, not taken into the set',
                   j2['a']['enabled'] is False and r2.get('jobs') == ['a'] and r2.get('left_alone') == ['c']))
    cmd_resume(['resume', 'T2'], jp, d)
    cmd_pause(['pause', 'X', '--jobs', 'a', '--why', 'someone else pauses a again'], jp, d)
    rc_again = cmd_resume(['resume', 'T2'], jp, d)
    j3 = {j['name']: j for j in _load(jp, {})['jobs']}
    checks.append(('resume: a second resume of a resumed set is refused, so a pause made since stays',
                   rc_again == 2 and j3['a']['enabled'] is False and j3['c']['enabled'] is False))
    cmd_pause(['pause', 'T2', '--jobs', 'b', '--why', 'the admin: now stop b only'], jp, d)
    checks.append(('pause: a resumed set reused starts fresh (b only, never the old a)', _load(set_path('T2', d), {}).get('jobs') == ['b']))
    # CODEX-VERIFY on e91dd596: resume leaves a job another pause stamped since; a failed jobs write leaves no set record
    _write_jobs({'jobs': [{'name': 'p', 'enabled': True, 'why': 'P'}, {'name': 'q', 'enabled': True, 'why': 'Q'}]}, jp)
    cmd_pause(['pause', 'T3', '--jobs', 'p,q', '--why', 'the admin: stop p and q for now'], jp, d)
    doc3 = _load(jp, {})
    for jj in doc3['jobs']:
        if jj['name'] == 'q':
            jj['paused_at'], jj['why_paused'] = '2099-01-01T00:00:00Z', 'site: q off for its own deploy'
    _write_jobs(doc3, jp)
    cmd_resume(['resume', 'T3'], jp, d)
    j4 = {j['name']: j for j in _load(jp, {})['jobs']}
    checks.append(("resume: a job another pause stamped since stays that pause's (q off); this set's p is on",
                   j4['p']['enabled'] is True and j4['q']['enabled'] is False))
    rc_w = cmd_pause(['pause', 'T4', '--jobs', 'p', '--why', 'the admin: stop p again now'], os.path.join(d, 'nodir', 'jobs.json'), d)
    checks.append(('pause: an unreadable jobs file pauses nothing and writes no set record',
                   rc_w == 2 and not os.path.exists(set_path('T4', d))))
    _real_w = globals()['_write_jobs']

    def _boom(doc, path=None):
        if path == jp:
            raise PermissionError('jobs.json locked')
        return _real_w(doc, path)
    globals()['_write_jobs'] = _boom
    try:
        rc_b = cmd_pause(['pause', 'T5', '--jobs', 'p', '--why', 'the admin: stop p once more'], jp, d)
    finally:
        globals()['_write_jobs'] = _real_w
    checks.append(('pause: a jobs.json write that fails takes the new set record back (no record of a pause that never happened)',
                   rc_b == 2 and not os.path.exists(set_path('T5', d))
                   and {j['name']: j for j in _load(jp, {})['jobs']}['p']['enabled'] is True))
    for fn in os.listdir(d):
        os.remove(os.path.join(d, fn))
    os.rmdir(d)
    for w, ok in checks:
        print(('ok   ' if ok else 'FAIL ') + w)
    bad = sum(1 for _, ok in checks if not ok)
    print('PAUSE_LEDGER SELFTEST: %d of %d' % (len(checks) - bad, len(checks)))
    return 1 if bad else 0


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if argv and argv[0] == 'pause':
        return cmd_pause(argv)
    if argv and argv[0] == 'resume':
        return cmd_resume(argv)
    ps, st = pauses(), _row_status_live()
    if '--json' in argv:
        print(json.dumps([dict(p, verdict=judge(p, st)[0], verdict_why=judge(p, st)[1]) for p in ps], ensure_ascii=False))
        return 0
    flagged, lines = report(ps, st)
    print('PAUSE LEDGER %s: %d pauses, %d flagged (NO-END or DUE)' % (time.strftime('%H:%MZ', time.gmtime()), len(ps), flagged))
    for ln in lines:
        print('  ' + ln)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
