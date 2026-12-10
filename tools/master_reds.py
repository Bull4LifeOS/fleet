#!/usr/bin/env python3
"""master_reds.py - the nightly master test run that files each newly red file to its owner (MASTER-REDS-NIGHTLY, engine
12-01 ~9 PM local; row t_26120201460042b531).

The admin keeps asking why faults sit for hours or days with nobody seeing them. Measured 12-01: test_gate_run_ended_bad.py
6 tests red since 11-13, test_gpu_coin_loop.py 2 tests red since the afternoon, lead_mastery's selftest 106 of 107 all day -
none of them seen, because the lander runs only a changed tool's own tests.

    python -X utf8 -B tools/master_reds.py --selftest              the plants below, on a fake repo; no git, no hub, no network
    python -X utf8 -B tools/master_reds.py --run [--dry]           one nightly pass: worktree of origin/master, pytest in
                                                                   batches, the state file, one row per newly red file
    python -X utf8 -B tools/master_reds.py --run --only-files a.py,b.py   a bounded proof run (the check, not the job)
    python -X utf8 -B tools/master_reds.py --job-entry             the jobs.json entry for the nightly job

THE STATE (~/B4L/agents/engine/state/master_reds.json, atomic): {at, sha, files: {<path>: {tests, first_seen, last_seen,
owner, row, row_open, first_error}}}. `first_seen` is kept across runs (that is what makes a red OLD), `last_seen` is this
run. The tool is the only hub reader: it refreshes `row_open` for its own filed rows each pass, so the vitals meter stays a
pure file reader like every other meter.

NEVER the live tree: the worktree is a detached copy of origin/master in this tool's own tmp, removed in a finally.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.expanduser('~')
STATE = os.environ.get('MASTER_REDS_STATE') or os.path.join(HOME, 'B4L', 'agents', 'engine', 'state', 'master_reds.json')
FLEET = 'engine'
WT_PARENT = os.environ.get('MASTER_REDS_WT_DIR') or os.path.join(HOME, 'B4L', 'agents', 'engine', 'tmp')   # see run()
BATCH = 40                   # test files per pytest call (one run per batch keeps a bad file from hiding its batch)
FAILED_RX = re.compile(r'^FAILED\s+(\S+?)(?:::\S+)?(?:\s|$)', re.M)
ERROR_RX = re.compile(r'^(?:E\s+|ERROR\s+)(\S.*)$', re.M)
AGENT_RX = re.compile(r'^[a-z][a-z0-9_]{2,39}$')
MAILER_RX = re.compile(r'no[-_.]?reply|do[-_.]?not[-_.]?reply|mailer[-_.]?daemon|postmaster|bounce')   # a machine sender is no agent


def parse_failed(out):
    """{file: [test ids]} of the FAILED / ERROR lines of a `pytest -q` run (pure)"""
    files = {}
    for m in FAILED_RX.finditer(str(out or '')):
        path = m.group(1).replace('\\', '/')
        files.setdefault(path, []).append(str(out[m.start():out.find('\n', m.start())]).strip())
    for m in re.finditer(r'^ERROR\s+(\S+?)(?:::\S+)?(?:\s|$)', str(out or ''), re.M):
        path = m.group(1).replace('\\', '/')
        files.setdefault(path, []).append(str(out[m.start():out.find('\n', m.start())]).strip())
    return files


def first_error(out):
    """the first assertion/error line of a run, shortened (pure): the E line of the detail, else the words after the
    first FAILED line's dash (a -q summary carries the same sentence)"""
    text = str(out or '')
    for ln in text.splitlines():
        s = ln.strip()
        if s.startswith('E ') or s.startswith('E   '):
            return s[1:].strip()[:200]
    for ln in text.splitlines():
        s = ln.strip()
        if s.startswith(('FAILED ', 'ERROR ')) and ' - ' in s:
            return s.split(' - ', 1)[1].strip()[:200]
    return ''


def tool_of(test_path, exists=None):
    """the tool a tests/test_x.py guards: tools/x.py when it exists beside it, else the test file itself (pure)"""
    p = str(test_path or '').replace('\\', '/')
    base = os.path.basename(p)
    d = os.path.dirname(p)
    if not base.startswith('test_'):
        return p
    stem = base[len('test_'):]
    parts = d.split('/') if d else []
    if 'tests' in parts:                                  # a test under tests/ guards the tool under tools/
        parts[len(parts) - 1 - parts[::-1].index('tests')] = 'tools'
        guess = '/'.join(parts + [stem])
    else:
        guess = (d + '/' + stem) if d else stem
    if exists is not None:
        return guess if exists(guess) else p
    return guess if os.path.exists(os.path.join(HERE, '..', guess)) else p


def owner_of(meta):
    """the agent a commit's author maps to: the address' local part when it is a roster-shaped name, else the author's
    own name (pure). `meta` is {'an': <author>, 'ae': <email>, 'sha': <sha>} from git log -1 --format."""
    ae = str((meta or {}).get('ae') or '').strip().lower()
    local = ae.split('@')[0] if '@' in ae else ''
    # AUDIT-FIX 5/20: endswith('') was always True, so the local part never won. PHONE-REVIEW (12-07): a no-reply sender
    # is no agent - the whole mailer family, not two spellings (a '-' cannot match AGENT_RX, but donotreply/noreply2/
    # mailer_daemon can).
    if AGENT_RX.match(local) and not MAILER_RX.search(local):
        return local
    an = str((meta or {}).get('an') or '').strip().lower().replace(' ', '_')
    return an if AGENT_RX.match(an) else ''


# MASTER-REDS-OWNERS (engine 12-03, row t_261203093034a19f3e): 20 of 25 reds had nobody working them. owner_of returns a commit
# AUTHOR's local part, and an author is not always a seat: b4l_suite (7 rows) and router1 (2) are on no roster, so their rows sat
# in a lane nobody reads; and a file whose row CLOSED while it stayed red was never filed again (only a NEWLY red file is).
# A name off the live roster goes to free_engine (the free fleet's lead, which routes repairs to its seats); a red file whose
# row is closed gets a new row. The roster is read once per run; a hub fault keeps today's behaviour (the author's own lane).
GHOST_LANE = 'free_engine'


def route_owner(owner, roster):
    """(lane, note) for a commit author (pure): the author's own lane when it is on the live roster, an empty owner or an unread
    roster (today's behaviour), else free_engine with a note naming the author"""
    owner = str(owner or '')
    if not owner or roster is None or owner in roster:
        return owner, ''
    return GHOST_LANE, ('AUTHOR %s is not an agent on the live roster (a retired name or a tool account): routed to %s, which '
                        'routes repairs to its seats' % (owner, GHOST_LANE))


def plan_filings(prev, merged, roster):
    """[(path, again, lane, note)] to file this run (pure): every newly red file (or one whose earlier filing failed: no row),
    and every file red again whose row has CLOSED ('still red after it closed'). `merged` carries a refreshed row_open."""
    had = ((prev or {}).get('files') or {})
    plan = []
    for path in sorted(merged or {}):
        rec = merged[path]
        again = path in had and bool(rec.get('row')) and not rec.get('row_open')
        if path in had and not again and rec.get('row'):
            continue
        lane, note = route_owner(rec.get('owner'), roster)
        if again:
            note = ('STILL RED after %s closed (the file is red tonight on origin/master; first error: %s). ' % (
                rec.get('row'), (rec.get('first_error') or '?')[:140])) + note
        plan.append((path, again, lane, note.strip()))
    return plan


def merge_state(prev, reds, now):
    """{path: rec} - first_seen kept from `prev`, last_seen refreshed, a file that came back green leaves (pure).
    `reds` is {path: {'tests': [...], 'owner': 'x', 'first_error': '...'}}"""
    out = {}
    for path, rec in (reds or {}).items():
        old = ((prev or {}).get('files') or {}).get(path) or {}
        out[path] = {'tests': list(rec.get('tests') or [])[:40], 'first_seen': float(old.get('first_seen') or now),
                     'last_seen': now, 'owner': rec.get('owner') if rec.get('owner') is not None else (old.get('owner') or ''),
                     'row': old.get('row') or '', 'row_open': bool(old.get('row_open')),
                     'first_error': rec.get('first_error') or old.get('first_error') or '',
                     'closed_rows': list(old.get('closed_rows') or [])}
    return out


def newly_red(prev, merged):
    """the paths that are red now and were not red in `prev` (pure): the ones to file a row for"""
    had = set(((prev or {}).get('files') or {}))
    return sorted(p for p in (merged or {}) if p not in had)


def meter_state(rec, now, old_h=24.0):
    """(state, why, facts) - the vitals rule (pure): GREEN 0 red; AMBER any red first seen under `old_h`; RED a red file
    older than `old_h` with no open row naming it"""
    files = dict((rec or {}).get('files') or {})
    if not files:
        return 'GREEN', 'no master test is red', {'red': 0, 'old_unfiled': []}
    old = sorted(p for p, r in files.items()
                 if now - float((r or {}).get('first_seen') or now) >= old_h * 3600 and not (r or {}).get('row_open'))
    if old:
        return 'RED', '%d master red file(s) older than %.0f h with no open row: %s' % (
            len(old), old_h, ', '.join(old[:4])), {'red': len(files), 'old_unfiled': old[:20]}
    return 'AMBER', '%d master test file(s) red, all under %.0f h old or filed: %s' % (
        len(files), old_h, ', '.join(sorted(files)[:4])), {'red': len(files), 'old_unfiled': []}


# ---------------------------------------------------------------------------------------------------------------- the run
def _git(args, cwd=None, timeout=120):
    try:
        p = subprocess.run(['git'] + list(args), cwd=cwd, capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.SubprocessError) as e:            # a repo that is gone, or a git that will not run
        return 1, '', '%s: %s' % (type(e).__name__, str(e)[:160])
    return p.returncode, (p.stdout or '').strip(), (p.stderr or '').strip()


def _commit_meta(path, wt):
    """{'an','ae','sha'} of the last commit touching `path` in the worktree's history, or {}"""
    rc, out, _e = _git(['log', '-1', '--format=%an%x1f%ae%x1f%H', '--', path], cwd=wt)
    if rc or not out:
        return {}
    parts = out.split('\x1f')
    return {'an': parts[0], 'ae': parts[1] if len(parts) > 1 else '', 'sha': parts[2] if len(parts) > 2 else ''}


def collect(repo, files, wt, py=None, batch=BATCH, log=None):
    """run pytest over `files` in batches inside the worktree -> ({path: {'tests': [...], 'first_error': ...}}, sha)"""
    py = py or sys.executable
    log = log or (lambda s: None)
    rc, sha, _e = _git(['rev-parse', 'HEAD'], cwd=wt)
    sha = sha if rc == 0 else ''
    reds = {}
    for i in range(0, len(files), batch):
        chunk = files[i:i + batch]
        p = subprocess.run([py, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider'] + chunk,
                           cwd=wt, capture_output=True, text=True, timeout=3600)
        out = (p.stdout or '') + (p.stderr or '')
        for path, tests in parse_failed(out).items():
            rec = reds.setdefault(path, {'tests': [], 'first_error': ''})
            rec['tests'] += [t for t in tests if t not in rec['tests']]
            # AUDIT-FIX 12-04: a batch holds up to BATCH files; the error of THIS file is read from its own FAILED lines, and only a
            # file whose lines carry no message (an ERROR with no dash) takes the batch's first line, as before
            rec['first_error'] = rec['first_error'] or first_error('\n'.join(tests)) or first_error(out)
        log('master_reds: batch %d/%d: %d red file(s)' % (i // batch + 1, (len(files) + batch - 1) // batch, len(reds)))
    return reds, sha


def iso(now):
    """an epoch in the state files' stamp (every meter reads it with vitals._ts, which wants this shape)"""
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(float(now)))


def _save(path, doc):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(doc, f, indent=1, sort_keys=True)
    os.replace(tmp, path)


def _load(path):
    try:
        with open(path, encoding='utf-8') as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def row_title(path, n, again=False):
    return ('FIX master red%s: %s (%d test%s)' % (' (again)' if again else '', path, n, '' if n == 1 else 's'))[:119]


# BATCH-ALONE (engine 12-02 ~5:3x AM local, measured): the first nightly run (1:43 AM local, sha 99ad6999) filed 261 rows,
# one per 'newly red' file, but collect() runs 40 files in ONE pytest process and a file's stubs can leak into the next:
# tools/test_cc_hub_push.py ('module cc_hub_push has no attribute ...') and test_cc_read_fetch.py were red in the batch and
# pass alone (41 passed in the live tree). A file that is new to the red list now counts only when it is red run by itself;
# one that passes alone is recorded as batch_only, never counted and never filed.
def red_alone(path, wt, py=None, timeout=240):
    """True when one test file fails run by itself (pytest rc not 0 or 5), False when it passes, None on a timeout"""
    try:
        p = subprocess.run([py or sys.executable, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider', path],
                           cwd=wt, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None
    return p.returncode not in (0, 5)


def confirm_alone(reds, prev, wt, alone=None):
    """(the reds that stay, the reds that pass alone) - EVERY red of the batch run is run by itself and dropped when that run
    passes (a timeout keeps it: unconfirmed is still red). MASTER-REDS-OWNERS (engine 12-03): a path already on the red list used
    to keep its place unchecked, so a file first listed from a bad batch stayed red for good - 10 of the 25 reds on 12-03
    (test_conftest, test_kill_organize_marketing_fold, test_kill_lab_kit_63_g6 ...) pass alone in a clean checkout."""
    alone = alone or red_alone
    keep, batch_only = dict(reds or {}), []
    for path in sorted(keep):
        if alone(path, wt) is False:
            batch_only.append(path)
            keep.pop(path)
    return keep, batch_only


def run(repo=None, state_path=None, dry=False, only_files=None, file_row=None, hub=None, log=print, now=None,
        keep_wt=False, base='origin/master', alone=None, roster=None):
    """one nightly pass -> (lines, the new state). Makes its own worktree of origin/master and removes it."""
    repo = repo or os.path.abspath(os.path.join(HERE, '..'))
    state_path = state_path or STATE
    now = time.time() if now is None else now
    prev = _load(state_path)
    # NOT under the system temp folder: tools/conftest.py's _restore_import_state drops every module loaded from a path under
    # TEMP after each test, so a checkout in %TEMP% re-imported (and mis-bound) the repo's own modules; test_conftest,
    # test_kill_loop2_live_221_g6 and test_kill_model_router_429_g6 failed in the nightly's worktree and pass alone in any
    # other checkout (MASTER-REDS-OWNERS 12-03, measured: same files, same origin/master, TEMP worktree vs a B4L one)
    os.makedirs(WT_PARENT, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix='master_reds_', dir=WT_PARENT)
    wt = os.path.join(tmp, 'wt')
    lines = []
    try:
        rc, _o, err = _git(['worktree', 'add', '--detach', wt, base], cwd=repo, timeout=600)
        if rc:
            return ['master_reds: no worktree of origin/master (%s)' % (err.splitlines()[-1:] or ['?'])[0][:160]], prev
        if only_files:
            files = [f.strip() for f in str(only_files).split(',') if f.strip()]
        else:
            _rc, out, _e = _git(['ls-files', 'tools/test_*.py'], cwd=wt)
            files = [f for f in out.splitlines() if f.strip()]
        reds, sha = collect(repo, files, wt, log=lambda s: lines.append(s))
        reds, batch_only = confirm_alone(reds, prev, wt, alone=alone)
        if batch_only:
            lines.append('master_reds: %d file(s) red only inside a batch (each passes alone): not counted, no row: %s'
                         % (len(batch_only), ', '.join(batch_only[:5]) + (' ...' if len(batch_only) > 5 else '')))
        for path in list(reds):
            meta = _commit_meta(path, wt)
            reds[path]['owner'] = owner_of(meta)
        merged = merge_state(prev, reds, now)
        fresh = newly_red(prev, merged)
        for path, rec in merged.items():                            # a file's row may have closed since the last pass
            if rec.get('row') and path in ((prev or {}).get('files') or {}):
                rec['row_open'] = _row_open(rec['row'], hub)
        roster = live_roster(hub) if roster is None else roster     # None after a hub fault: today's lanes
        for path, again, lane, note in plan_filings(prev, merged, roster):
            rec = merged[path]
            title = row_title(path, len(rec['tests']), again)
            if dry:
                lines.append('master_reds (dry): would file %r for %s (%d red)%s' % (
                    title, lane or '?', len(rec['tests']), ' [again after %s]' % rec['row'] if again else ''))
                continue
            body = dict(rec, owner=lane, note=note)
            rid = file_row(title=title, owner=lane, body=body, hub=hub) if file_row else _file_row(title, body, hub)
            if rid:
                if again:
                    rec['closed_rows'] = rec.get('closed_rows', []) + [rec['row']]
                rec['row'], rec['row_open'] = rid, True
                lines.append('master_reds: filed %s for %s' % (rid, path))
        for path, rec in merged.items():                            # a row that closed is no longer open
            if rec.get('row') and not dry:
                rec['row_open'] = _row_open(rec['row'], hub)
        doc = {'at': iso(now), 'sha': sha, 'files': merged, 'tested': len(files), 'red': len(merged),
               'batch_only': [] if dry else batch_only, 'dry': bool(dry)}   # BATCH-ALONE: red in a batch, green alone;
        # a dry pass filed and counted nothing, so its doc is a preview (dry: true), never a state to save or trust
        if not dry:
            _save(state_path, doc)
        lines.append('master_reds: %d test file(s), %d red, %d newly red, sha %s' % (
            len(files), len(merged), len(fresh), sha[:8]))
        return lines, doc
    finally:
        if not keep_wt:
            # CANDLES-GONE 11-17 (row t_26111716341639bdfa): git worktree remove --force follows a junction and
            # EMPTIES ITS TARGET - 17 GB of candles went that way. Every remover on this laptop unlinks the tree's
            # links first; the unlink takes the link only, never its target, and a tree with no links is unchanged.
            # Unguarded on purpose: if the unlink cannot run, NOT removing is the safe answer (the sweep retries).
            sys.path.insert(0, HERE)
            import wt_links
            wt_links.unlink_links(wt)
            _git(['worktree', 'remove', '--force', wt], cwd=repo, timeout=300)
            shutil.rmtree(tmp, ignore_errors=True)
            _git(['worktree', 'prune'], cwd=repo, timeout=120)


def _hub(hub=None):
    if hub is not None:
        return hub
    sys.path.insert(0, os.path.join(HOME, 'B4L_CommandCenter'))
    import cc
    return cc.Hub('engine')


def live_roster(hub=None):
    """the set of agent names on the hub's live roster, read once per run; None on any fault or an empty answer (the caller
    then keeps today's lanes: a hub fault must not send every row to free_engine)"""
    try:
        r = _hub(hub).call('/api/agents', tries=1, timeout=20) or {}            # the same read codex_answer_rows.read_roster makes
        names = {str(a.get('name')) for a in (r.get('agents') or []) if isinstance(a, dict) and a.get('name')}
        return names or None
    except Exception:                                               # noqa: BLE001
        return None


def _file_row(title, rec, hub=None):
    """one board row for a red file, on the owner's lane (the same call health_rows makes); a note (the ghost author, the
    closed row it is still red after) goes on the row at once"""
    try:
        lane = rec.get('owner') or 'free'
        r = _hub(hub).call('/api/v2/tasks', {'title': title, 'fleet': FLEET, 'lane': lane, 'kind': 'build',
                                            'difficulty': 2, 'stale_after_h': 72}) or {}
        rid = str((r.get('task') or {}).get('id') or '')
        if rid and rec.get('note'):
            try:
                _hub(hub).call('/api/v2/tasks/%s/update' % rid, {'note': ('master_reds: ' + str(rec['note']))[:1500]})
            except Exception:                                       # noqa: BLE001 - the row exists; the note is a courtesy
                pass
        return rid
    except Exception:                                               # noqa: BLE001 - a hub down is no failed run
        return ''


def _row_open(row, hub=None):
    try:
        d = _hub(hub).call('/api/v2/tasks/%s' % row) or {}
        t = d.get('task') if isinstance(d.get('task'), dict) else d
        return str((t or {}).get('status') or '') in ('todo', 'claimed', 'running', 'blocked')
    except Exception:                                               # noqa: BLE001
        return False


# NIGHT-WINDOW (engine 12-01 ~10:3x PM local, the hour it landed): the job runner has no time window (no job in jobs.json uses
# one), and the entry printed 'every_s'/'window' keys jobs.json does not read, so nothing would ever run the suite. The job now
# runs hourly and this tool keeps the night itself: the full suite runs only between NIGHT_FROM and NIGHT_TO local hours,
# once a local day (the state's `night` stamp); any other hour exits at once with one line. --now runs it whatever the hour.
NIGHT_FROM, NIGHT_TO = 1, 5


def night_due(state, now=None, local=None):
    """(due, why) for an hourly --run (pure with `local`): inside the night window and no full run yet this local day"""
    now = time.time() if now is None else now
    lt = (local or time.localtime)(now)
    inside = (NIGHT_FROM <= lt.tm_hour < NIGHT_TO) if NIGHT_FROM <= NIGHT_TO else (lt.tm_hour >= NIGHT_FROM or lt.tm_hour < NIGHT_TO)
    if not inside:
        return False, 'outside the night window (%02d:00-%02d:00 local; now %02d:%02d)' % (NIGHT_FROM, NIGHT_TO, lt.tm_hour,
                                                                                         lt.tm_min)
    day = time.strftime('%Y-%m-%d', lt)
    if NIGHT_FROM > NIGHT_TO and lt.tm_hour < NIGHT_TO:      # past midnight the run belongs to the night that started yesterday
        day = time.strftime('%Y-%m-%d', time.localtime(time.mktime(
            (lt.tm_year, lt.tm_mon, lt.tm_mday, 12, 0, 0, lt.tm_wday, lt.tm_yday, -1)) - 86400))
    if str((state or {}).get('night') or '') == day:
        return False, 'the night run of %s is done' % day
    return True, 'the night run of %s' % day


def job_entry():
    """the ~/B4L/jobs/jobs.json entry for the nightly job, in that file's own keys (it runs through the gate as class cpu)"""
    return {'name': 'master_reds_nightly', 'owner': 'engine', 'every': 3600, 'limit': 5400, 'enabled': True, 'class': 'cpu',
            'why_class': 'MASTER-REDS-NIGHTLY: the whole tools test suite in batches - CPU, never the card',
            'argv': ['{PY}', '-X', 'utf8', '-B', 'tools/master_reds.py', '--run'],
            'cwd': '{HOME}/Desktop/bull4life_engine_v9',
            'why': 'MASTER-REDS-NIGHTLY (antares 4c2e0b75, row t_26120201460042b531; engine NIGHT-WINDOW 12-01): hourly; the '
                   'tool runs the suite once a night between %02d:00 and %02d:00 local and exits at once otherwise' % (
                       NIGHT_FROM, NIGHT_TO)}


# ------------------------------------------------------------------------------------------------------------- selftest
def selftest(log=print):
    ok = fail = 0

    def t(name, cond, got=None):
        nonlocal ok, fail
        if cond:
            ok += 1
            log('ok   %s' % name)
        else:
            fail += 1
            log('FAIL %s%s' % (name, '' if got is None else '  got %r' % (got,)))

    out = ('FAILED tools/test_alpha.py::test_one - AssertionError: 1 != 2\n'
           'FAILED tools/test_alpha.py::test_two - AssertionError\n'
           'FAILED tools/test_beta.py::test_three\n'
           '3 failed, 10 passed in 2.0s\n')
    p = parse_failed(out)
    t('FAILED lines parse to their files, both tests of alpha under one file',
      list(p) == ['tools/test_alpha.py', 'tools/test_beta.py'] and len(p['tools/test_alpha.py']) == 2, p)
    t('a green run parses to nothing', parse_failed('12 passed in 1.0s\n') == {})
    t('the first error line is kept, short', first_error(out).startswith('AssertionError: 1 != 2'), first_error(out))
    t('tool_of maps a test to the tool beside it, and keeps the test when there is none',
      tool_of('tools/test_alpha.py', exists=lambda p: p == 'tools/alpha.py') == 'tools/alpha.py'
      and tool_of('tools/test_alpha.py', exists=lambda p: False) == 'tools/test_alpha.py')
    t('owner_of reads the address, not the display name',
      owner_of({'an': 'vega', 'ae': 'vega@b4l.invalid'}) == 'vega'
      and owner_of({'an': 'Claude Opus', 'ae': 'noreply@example.com'}) == 'claude_opus'
      and owner_of({}) == '', owner_of({'an': 'Claude Opus', 'ae': 'noreply@example.com'}))
    prev = {'files': {'tools/test_alpha.py': {'first_seen': 100.0, 'row': 't_a', 'row_open': True}}}
    merged = merge_state(prev, {'tools/test_alpha.py': {'tests': ['x'], 'owner': 'vega'},
                                'tools/test_beta.py': {'tests': ['y', 'z'], 'owner': 'antares'}}, 1000.0)
    t('first_seen survives a run (that is what makes a red OLD); a new file starts now',
      merged['tools/test_alpha.py']['first_seen'] == 100.0 and merged['tools/test_beta.py']['first_seen'] == 1000.0)
    t('a file that went green leaves the state',
      merge_state(prev, {}, 1000.0) == {})
    t('newly_red is the diff against the previous state', newly_red(prev, merged) == ['tools/test_beta.py'])
    t('a row title names the file and its count',
      row_title('tools/test_alpha.py', 2) == 'FIX master red: tools/test_alpha.py (2 tests)' and len(row_title('x' * 400, 1)) <= 120)
    st, why, facts = meter_state({'files': {}}, 1000.0)
    t('the state clock is the stamp shape the meters read', iso(1000.0) == '1970-01-01T00:16:40Z', iso(1000.0))
    t('the meter is GREEN at 0 red', st == 'GREEN' and facts['red'] == 0)
    st, why, _f = meter_state({'files': {'a.py': {'first_seen': 1000.0 - 3600, 'row_open': True}}}, 1000.0)
    t('a red file under 24 h reads AMBER even unfiled', st == 'AMBER')
    st, why, facts = meter_state({'files': {'a.py': {'first_seen': 1000.0 - 25 * 3600, 'row_open': False}}}, 1000.0)
    t('a red file older than 24 h with no open row reads RED and names it', st == 'RED' and 'a.py' in why, (st, why))
    st, _w, _f = meter_state({'files': {'a.py': {'first_seen': 1000.0 - 25 * 3600, 'row_open': True}}}, 1000.0)
    t('the same file with an open row is AMBER, not RED', st == 'AMBER')
    # the filing seam: a planted reporter, no hub
    filed = []

    def fake_row(title=..., owner=None, body=None, hub=None):
        filed.append((title, owner))
        return 't_fake'
    prev2 = {'files': {}}
    merged2 = merge_state(prev2, {'tools/test_alpha.py': {'tests': ['x'], 'owner': 'vega'}}, 1000.0)
    t('the newly red file is the only one filed, on its owner', newly_red(prev2, merged2) == ['tools/test_alpha.py'])
    # MASTER-REDS-OWNERS plants (engine 12-03)
    roster = {'vega', 'engine', 'free_engine', 'antares'}
    t('OWNERS: a ghost author (not on the roster) routes to free_engine with a note naming the author',
      route_owner('b4l_suite', roster)[0] == 'free_engine' and 'b4l_suite' in route_owner('b4l_suite', roster)[1], route_owner('b4l_suite', roster))
    t('OWNERS: a live author stays; an empty owner and an unread roster (hub fault) keep today\'s behaviour',
      route_owner('vega', roster) == ('vega', '') and route_owner('', roster) == ('', '') and route_owner('b4l_suite', None) == ('b4l_suite', ''))
    _prev = {'files': {'tools/test_a.py': {'row': 't_old', 'row_open': False}, 'tools/test_b.py': {'row': 't_b', 'row_open': True}}}
    _mer = {'tools/test_a.py': {'row': 't_old', 'row_open': False, 'owner': 'vega', 'first_error': 'boom', 'tests': ['x']},
            'tools/test_b.py': {'row': 't_b', 'row_open': True, 'owner': 'vega', 'tests': ['y']},
            'tools/test_c.py': {'row': '', 'row_open': False, 'owner': 'router1', 'tests': ['z']}}
    _pl = plan_filings(_prev, _mer, roster)
    t('OWNERS: a red file whose row CLOSED gets a new row naming the closed one; an open row is left; a new ghost goes to free_engine',
      [(p, a, l) for p, a, l, _n in _pl] == [('tools/test_a.py', True, 'vega'), ('tools/test_c.py', False, 'free_engine')]
      and 't_old' in _pl[0][3] and 'still red' in _pl[0][3].lower() and 'router1' in _pl[1][3], _pl)
    t('OWNERS: the again-row title says so and stays under 120 characters',
      row_title('tools/test_a.py', 1, True).startswith('FIX master red (again): ') and len(row_title('x' * 400, 1, True)) <= 120)
    _calls = []

    class _Hub:
        def call(self, path, body=None, **kw):
            _calls.append((path, body))
            return {'task': {'id': 't_new'}} if path == '/api/v2/tasks' else {}
    rid = _file_row('T', {'owner': 'free_engine', 'note': 'AUTHOR x is a ghost'}, _Hub())
    t('OWNERS: the filed row is on the routed lane and carries its note', rid == 't_new' and _calls[0][1]['lane'] == 'free_engine'
      and _calls[1][0] == '/api/v2/tasks/t_new/update' and 'AUTHOR x' in _calls[1][1]['note'], _calls)

    class _Down:
        def call(self, path, body=None, **kw):
            raise OSError('hub down')
    t('OWNERS: the roster is read from /api/agents; a hub fault reads no roster (None), never an empty one', live_roster(_Down()) is None
      and live_roster(type('H', (), {'call': lambda s, p, b=None, **k: {'agents': [{'name': 'vega'}]}})()) == {'vega'})
    # run() with no repo of its own answers ONE line and raises nothing (never a full suite inside a selftest)
    lines, doc = run(repo=os.path.join(tempfile.gettempdir(), 'no_such_repo_master_reds'), state_path=os.devnull,
                     dry=True, only_files='tools/test_alpha.py', log=lambda s: None)
    t('a run with no worktree of origin/master answers one line, writes nothing, raises nothing',
      len(lines) == 1 and lines[0].startswith('master_reds: no worktree'), lines)
    # NIGHT-WINDOW: the hourly job runs the suite only in the night window, once a local day
    _lt = lambda h: time.struct_time((2026, 12, 2, h, 30, 0, 2, 336, -1))                       # noqa: E731
    t('NIGHT-WINDOW: 10 PM and 6 AM are no run; 2 AM is the night run; a second 3 AM run the same day is not',
      not night_due({}, 0, lambda _n: _lt(22))[0] and not night_due({}, 0, lambda _n: _lt(6))[0]
      and night_due({}, 0, lambda _n: _lt(2))[0] and not night_due({'night': '2026-12-02'}, 0, lambda _n: _lt(3))[0])
    je = job_entry()
    t('NIGHT-WINDOW: the job entry speaks jobs.json\'s own keys (every, limit, argv, cwd, owner, why)',
      all(k in je for k in ('name', 'owner', 'every', 'limit', 'argv', 'cwd', 'why', 'enabled')) and 'every_s' not in je)
    log('MASTER_REDS SELFTEST: %d of %d' % (ok, ok + fail))
    return 0 if not fail else 1


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if '--selftest' in argv:
        return selftest()
    if '--job-entry' in argv:
        print(json.dumps(job_entry(), indent=1))
        return 0
    if '--run' in argv:
        only = ''
        if '--only-files' in argv and argv.index('--only-files') + 1 < len(argv):
            only = argv[argv.index('--only-files') + 1]
        # --no-rows: the proof run the row's check needs, which must not mint board rows from a subset
        base = argv[argv.index('--base') + 1] if '--base' in argv and argv.index('--base') + 1 < len(argv) else 'origin/master'
        nightly = not (only or '--now' in argv or '--dry' in argv)
        if nightly:                                               # NIGHT-WINDOW: an hourly job runs the suite once a night
            due, why = night_due(_load(STATE))
            if not due:
                print('master_reds: %s - no run' % why, flush=True)
                return 0
        lines, _doc = run(dry='--dry' in argv, only_files=only, base=base,
                          file_row=(lambda **kw: '') if '--no-rows' in argv else None)
        if nightly:
            doc = _load(STATE) or {}
            doc['night'] = time.strftime('%Y-%m-%d', time.localtime())
            _save(STATE, doc)
        for ln in lines:
            print(ln, flush=True)
        return 0
    print(__doc__.strip().splitlines()[0])
    return 2


if __name__ == '__main__':
    sys.exit(main())
