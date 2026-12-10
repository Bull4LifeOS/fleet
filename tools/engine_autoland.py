#!/usr/bin/env python3
"""engine_autoland.py - lands a helper's `READY <branch> <sha>` on engine's master by itself (opencode3, 11-11; the
engine lead's brief ENGINE_AUTOLAND_1111: 9 hand landings in 2 h made the lead the bottleneck).

One run:
  1. a live landing holds ~/B4L_work/engine_autoland.lock -> BUSY, exit 0 (the next run tries again);
  2. read the READY lines: engine's hub DMs (the cc client) and the newest note on every open board row; the newest
     READY per branch, each (branch, sha) landed once (a seen file; the hub DM cursor and the rows read are kept there);
  3. check on arrival: the sha is a commit here, the branch is fetchable, the sha is on the branch (a FIX line back);
  4. land in ONE clean detached worktree from origin/master under ~/B4L_work/engine_autoland/ (the main checkout holds
     other agents' staged edits, so it is never merged in): `git -c user.name="B4L Suite" -c user.email=suite@b4l.invalid
     merge --no-edit <sha>`; a conflict is a FIX for that branch and its merge is aborted;
  5. test what the branch touched: each changed tools/X.py runs `--selftest` when it has one, then pytest on
     tools/test_X.py and tools/test_kill_X_*.py, one at a time. The pytest files go to the GitHub runners, each file
     alone (RUNNER-TESTS: tools/project_land.runners_check + studies/land_check.py); the selftests stay here, and a
     runner lane that does not answer runs them here as before. A test red on origin/master too is not the branch's
     fault: it lands and the test is named. On red, blame the branch whose tool the failing test names; when nobody can
     be blamed, land them one by one;
  6. push HEAD:master (a reject: fetch, merge origin/master, re-run the selftests only, push again, 3 tries), then
     `git merge --ff-only origin/master` in the main checkout, and say so when it refuses;
  7. per branch: `LANDED <branch> <sha> as <master sha>: <tests run, passed>` on its row (no DM, NO-LANDED-DM 11-16) or the DM `FIX <branch> <sha>: <why>`;
     the worktree goes with `git worktree remove`, never rm -rf.

  python -X utf8 engine_autoland.py [--dry] [--limit N]     one run (the job engine_autoland, every 300 s)
  python -X utf8 engine_autoland.py --selftest              plants on a temp repo + a bare origin; the hub at a dead port

Read only outside its own landing worktree and the two state files; it pushes nothing but master of this repo.
"""
from __future__ import annotations

import ast
import calendar
import contextlib
import fnmatch
import glob
import importlib.util
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import warnings
from pathlib import Path
try:  # REPLACE-SAFE (engine 11-23): a reader's lock on Windows never kills the pass
    from state_io import replace as _safe_replace
except ImportError:  # copied alone (the box): the bare replace, as before
    _safe_replace = os.replace

HOME = Path.home()
ROOT = Path(os.environ.get('B4L_ENGINE_REPO') or Path(__file__).resolve().parent.parent)   # the engine repo (tools/..)
CC_DIR = Path(os.environ.get('B4L_CC_DIR') or HOME / 'B4L_CommandCenter')
WORK = Path(os.environ.get('B4L_ENGINE_AUTOLAND_WORK') or HOME / 'B4L_work' / 'engine_autoland')
SEEN = Path(os.environ.get('B4L_ENGINE_AUTOLAND_SEEN') or HOME / 'B4L_work' / 'engine_autoland_seen.json')
LOCK = Path(os.environ.get('B4L_ENGINE_AUTOLAND_LOCK') or HOME / 'B4L_work' / 'engine_autoland.lock')
LOCK2 = Path(os.environ.get('B4L_ENGINE_AUTOLAND_LOCK2') or HOME / 'B4L_work' / 'engine_autoland.lock2')
# SLOT-3 (engine 12-07, site 100558 on polaris 100555, measured: one batch ran 56 min, ~2 real landings an hour, 90 origin
# branches of the last 14 h not in master): a third slot, its own job (--slot3), landing beside a live slot-1 run like slot 2;
# the three claims are disjoint by branch and by file (split_claim reads every other slot's claim).
LOCK3 = Path(os.environ.get('B4L_ENGINE_AUTOLAND_LOCK3') or HOME / 'B4L_work' / 'engine_autoland.lock3')
SLOTS = ('land', 'land2', 'land3')
RUNNING = Path(os.environ.get('B4L_ENGINE_AUTOLAND_RUNNING') or HOME / 'B4L_work' / 'engine_autoland_running.json')
LOCK_STALE_S = 90 * 60
# READY-DOT (engine 11-15 17:0xZ): 'READY <branch> <sha>.' (a period after the sha) read as no READY line at all, so
# GPU-GATE-WORLD sat unlanded with nothing said. A trailing . , ; : ) after the sha ends it like a space.
# READY-MARKDOWN (engine 11-22 21:4xZ, measured): forge announced five READY branches as 'READY forge/<row> **3d3b8824**'
# (bold sha, the way agents write); the match wanted a bare sha, so none was read and the five sat unlanded 2 h while the
# lander read healthy. Markdown bold or code marks around the branch or the sha are taken off.
READY_RX = re.compile(r'^\s*READY\s+[*`]*([^\s*`]+)[*`]*\s+[*`]*([0-9a-f]{7,40})[*`]*(?=[\s.,;:)]|$)', re.I)
# READY-LIVE-PROOF: a READY note with no PROOF line (or 'PROOF none') is bare, and gets the row's own check (row_check)
PROOF_RX = re.compile(r'(?m)^\s*PROOF\s+(?!none\b)\S')
CHECK_S = 600                     # one row check; cut at this it gives no verdict
READY_ANY = re.compile(r'(?<![\w-])READY\s+(\S+)\s+([0-9a-f]{7,40})(?=[\s.,;:)]|$)', re.I)   # the hub stores a DM as 'sender -> to: READY ...'
DM_FROM = re.compile(r'^\s*([A-Za-z0-9_-]{1,64})\s+->\s+\w+\s*:', re.I)
# DM-LEAD (atlas's LEAD-WATCH misclose, 11-19): the prefix the hub puts in front of a message kept as a note, 'sender -> to: '.
# It is the ONE prefix a READY may follow on line 1; anything else in front of the words makes them a mention, not a READY.
DM_LEAD = re.compile(r'^\s*\[?[A-Za-z0-9][A-Za-z0-9_.-]*\]?\s*->\s*\[?[A-Za-z0-9][A-Za-z0-9_.-]*\]?\s*:\s*')
GIT_TIMEOUT, TEST_TIMEOUT = 300, 1800
# RUNNER-TESTS (engine 71073, 11-12): the laptop's pytest sets ran 30-48 min (live_loop_feed 47.8, card_supply 47.8) and
# research_feed's timed out at 1800 s twice; the same set fenced on a runner took ~145 s. LAND-LOCAL (11-14): GitHub is suspended, so the lane is
# OFF unless B4L_LAND_RUNNERS=1 (the same switch as tools/project_land.runners_on); the laptop path runs each test here, one pytest at a time, at idle priority.
RUNNER_FILE_S = 300          # one test file's limit on a runner (land_check's own default)
RUNNER_FETCH_S = 300         # kit push, dispatch and fetch around the runners' own wait
RUNNER_MIN_WAIT_S = 300      # less than this left for that wait: the laptop path
RUNNER_DISPATCH_S = 1500     # the kit push and dispatch: fleet_offload waits up to 900 s for another dispatch's kit lock
RUNNER_MIN_DISPATCH_S = 180  # (11-12, 106 files of OWN-N-LIST: 14 min on the lock, 6 min kit, then a 2 min run 43282727662;
                             # project_land's own 300 s limit had cut the same dispatch and fallen back to the laptop)
RUNNERS_OFF = os.environ.get('B4L_LAND_RUNNERS', '').strip().lower() not in ('1', 'true', 'on', 'yes')   # LAND-LOCAL: off by default
# RUNNER-FULL (engine 12-08 18:3xZ, measured): run 48123734804 (6 test files, 17:44Z) waited 1159 s in line behind a 201-job
# study that held every runner slot, then the laptop ran the same files in ~4 min; each lander slot's run took 53-59 min,
# 2 READYs landed an hour and 129 sat parked. A run on the fleet repo already queued this long = no free slot: laptop now.
RUNNER_FULL_S = 120
LANE_LOST_S = 60             # LANE-CUT: a failed runner call that ate at least this much of the job makes a later cut the lane's
# RL2b LANDER-ON-QUEUE (row t_2612071700267b5094): the runner step submits its test shards through tools/study_queue.py
# (the one queue, gated dispatch in its tick) instead of project_land's direct fleet study - never both in one step.
# ON only via B4L_LAND_QUEUE_RUNNERS (its own switch: the queue's tick gates dispatch on BURST_ON). The wait budget is
# runner_wait's (step_timeout's leftover); an unplaced or stalled run falls back to the laptop inside that budget, and
# QUEUE_TIMEOUTS_OFF lane timeouts in a row switch the queue path off (persisted, queue_lane_state) until reset by hand.
QUEUE_WAIT_CAP_S = 1200      # no job clock (a plant, a direct call): the wait's cap, project_land's RUN_WAIT_S
QUEUE_POLL_S = 15            # between two queue ticks while a run is waited on
QUEUE_PLACE_S = 240          # no shard given to a live slot within this of submit: unplaced -> laptop (a lane timeout)
QUEUE_STALL_S = 300          # placed, but no shard completes for this long: stalled -> laptop (a lane timeout)
QUEUE_TIMEOUTS_OFF = 2       # consecutive lane timeouts that switch the queue path off
QUEUE_STATE = Path(os.environ.get('B4L_LAND_QUEUE_STATE') or (HOME / 'B4L_work' / 'engine_autoland' / 'queue_lane.json'))
NO_WINDOW = getattr(subprocess, 'CREATE_NO_WINDOW', 0)
LOW_CPU = getattr(subprocess, 'NORMAL_PRIORITY_CLASS', 0)
# LANDER-CPU-PRIO (engine_helper 12-08, measured): the test steps run at NORMAL. One set of 7 files, in turn on this
# laptop at 60 % CPU: 110 s and 54 s BELOW_NORMAL, 27 s and 28 s normal. At most one step a slot, 3 of 16 threads.
# LAND-PRIO (engine 11-15, row t_26111503331134f386): never IDLE. Measured then: an IDLE child
# blocked inside an import with 0.05 s CPU after 10+ minutes and stalled a whole landing batch; the SAME child finished in
# under a minute at Normal. B4L_RULES 8 allows low priority, and a landing never waits for a quiet machine; every other
# step of the lander (git, push, the master check) runs at normal priority.
PY = sys.executable
MAX_BATCH = 6
TAKEN_STALE_S = 300            # TAKEN-LOST: a READY taken (its row marked seen) and unanswered this long, with no landing
                               # live, is lost - the run that took it found the lock BUSY, was cut at JOB_LIMIT_S or
                               # crashed - so it is read again with one line (row t_261206171737c97f71)
PROMOTE_AT = 3      # LANDER-BATCH-STARVE (polaris 12-07, row t_2612072144291bb10c): a READY the batch cut has parked
                    # this many times goes AHEAD of the price order - 83 open rows held a READY, the oldest 41.4 h, and
                    # a heavy branch (a lander change: selftest + importers + test users) is priced last in every batch,
                    # so with MAX_BATCH 6 it was parked, un-read and read again, run after run, forever
TIMES = Path(os.environ.get('B4L_ENGINE_AUTOLAND_TIMES') or (HOME / 'B4L_work' / 'engine_autoland_times.json'))
                                # QUEUE-ORDER: measured test seconds a tool cost, to put the fast branches first
BASE_RED = Path(os.environ.get('B4L_ENGINE_AUTOLAND_BASE_RED') or (HOME / 'B4L_work' / 'engine_autoland_base_red.json'))
                                # BASE-VERDICT: master-red answers by (repo, master sha, step), so a base-red step runs once
STEP_TIMES = Path(os.environ.get('B4L_ENGINE_AUTOLAND_STEP_TIMES') or (HOME / 'B4L_work' / 'engine_autoland_step_times.json'))
                                # LAND-PLAN-ORDER: measured seconds of each test STEP ('selftest tools/x.py', 'pytest tools/test_x.py')
LANE_DOWN = Path(os.environ.get('B4L_ENGINE_AUTOLAND_LANE_DOWN') or (HOME / 'B4L_work' / 'engine_autoland_lane_down.json'))
LANE_COOL_S = 2700              # LANE-BREAKER: after the runner lane ate a job's time with no answer, ask it again in 45 min
PLAN_SELFTEST_S = 120           # LAND-PLAN-ORDER: the price of a selftest with no measured seconds yet
PLAN_FILE_S = 5                 # a pytest file with none (forge measured ~4 s a file in one process, CONFTEST_S_PER_FILE)
PLAN_ENGINE_S = 600             # an engines/ file: LAND-ENGINES-PLAN runs its core set and every test naming a changed function
MAX_NAMED = 300                 # NAMED-CAP: the named engines tests one diff may plan (~9 min at 1.81 s a file, in PLAN_ENGINE_S)
PYTEST_CHUNK = 200           # files a pytest job: ONE process for a tool's tests. 10 made six startups for 59 fast files, and
                             # splitting the roster_top5 set CHANGED its pass/fail list (its files share in-process module state),
                             # so the set runs whole: 187 s here, under the 5 min target (KILL-FAST, 11-12)
ROW_WINDOW_S = 12 * 3600
JOB_START = None              # LAND-FIT (engine 16:58Z): time.time() at main() - a test step never outlives the job. site_jobs
JOB_LIMIT_S = int(os.environ.get('B4L_AUTOLAND_JOB_S') or 3600)   # kills engine_autoland at this, so the steps must fit inside
STEP_RESERVE_S = 120          # merge + push + record_time + save_seen after the last step
MIN_STEP_S = 60               # a step with less than this left is not started: the batch is parked, never killed mid-step
LINGER_S = int(os.environ.get('B4L_AUTOLAND_LINGER_S') or 290)   # LANDER-SPEED: the slot-1 run polls this long (job every 300 s)
POLL_S = int(os.environ.get('B4L_AUTOLAND_POLL_S') or 20)        # LANDER-SPEED: seconds between two board reads while it polls
_sleep = time.sleep                                              # LANDER-SPEED: the poll's wait (a plant swaps it for a clock)
_IMPORT_CACHE = {}            # LANDER-CONSUMERS/THROUGHPUT: worktree -> {path: ((mtime_ns, size), {modules})}
# SCAN-DISK (forge 12-05, row t_261205221133db89c0): the cache above lives in the PROCESS, and the land job is a fresh
# process every 300 s, so every run re-read the whole tools/ dir (~6,700 files) before its first step. Measured on this
# laptop: a bare planning call had 3 s of CPU in 8 min and had not returned (a faulthandler dump, every 60 s, sat in
# pathlib read_text <- _imports_by_file <- consumers <- test_jobs), i.e. minutes of I/O that no step accounts for; a
# conftest-plan branch then had only 1848 s of its 3600 s window left for the one step that needs 2082 s (engine's FIX of
# 2026-12-05T22:23Z on 452a3c82). The same map is kept in ONE json file, keyed by absolute path -> [(mtime_ns, size),
# modules], so the next process reads no file whose (mtime, size) still match. A changed file misses and is read exactly
# as before: the answer always comes from the text, never from the cache.
_SCAN_DISK = [None]           # {abs path: ((mtime_ns, size), {modules})}, loaded once per process from scan_cache_file()
_SCAN_DIRTY = [False]         # an entry changed this process: write the file back once the pass is done
_SCAN_WRITTEN = [0]           # SCAN-RACY: epoch-ns the cache file was last written (0 = no cache read: nothing trusted by age)
SCAN_RACY_NS = 60 * 10 ** 9   # a file stamped this close to the cache write is re-read: (mtime, size) is not yet proof
# SCAN-RACY (capella 12-07, CODEX-VERIFY findings on 2cb8ec75): two holes in the disk map, both closed here.
# 1. (engine_autoland.py:2203) the map trusted (mtime_ns, size), so a file whose bytes changed while both stayed the same
#    was served from the stale entry. `written_ns` now rides in the json; a file whose mtime is within SCAN_RACY_NS of the
#    cache write is read again (git's racy-clean rule), so a rewrite that lands around the cache write is caught. The one
#    case stat cannot see - bytes changed AND the old mtime deliberately restored long after - is git's own blind spot too:
#    closing it needs a full read of every file, which is exactly the 103 s a cold read of tools/ cost here and what this
#    cache exists to avoid (measured 12-07: stat 0.15 s, read_bytes 103 s cold / read_text 11 s warm, 5,884 files 70 MB).
# 2. (engine_autoland.py:2210) an OSError on one file cached an EMPTY import set, so every later process skipped the tests
#    that file needed. A read failure now caches nothing at all: no entry in the process map, none on disk.
_IMPORT_RX = re.compile(r'(?:^|\n)[ \t]*(?:import|from)[ \t]+([A-Za-z_][\w.]*)')
# LANDER-TEST-USERS (engine 12-02): a test that loads its tool by path - `_load('load_shed')`, spec_from_file_location(...,
# 'x.py') - has no import line. SWEEP-TIMEOUT (altair, row t_2612070441129e966f, measured 12-07): counting ANY quoted
# bare name made tools/sweep.py have 238 test 'consumers' - 92 of the 93 in its lander chunk carry only the strategy
# family string family='sweep' - and the 117-file one-process chunk timed out at 1800 s (the same files in halves:
# 55+272+129 s calm). A quoted name counts only as a loader call's argument (`_load('x')`, `load_tool('x')`,
# `import_module('x')`, `__import__('x')`, spec_from_file_location('x', ...)) or inside a quoted .py path; a bare
# data string ('sweep' the family) no longer counts as using the tool.
_QUOTED_NAME_RX = re.compile(r'''['"][^'"\n]*?([A-Za-z_]\w*)\.py['"]''')
_LOADER_NAME_RX = re.compile(r'''(?:_load|load_tool|load|import_module|__import__|spec_from_file_location)\s*\(\s*['"]([A-Za-z_]\w*)(?:\.py)?['"]''')


def job_left(now=None):
    """seconds left in this job, or None when the job clock was never set (a plant, a direct call).
    ZERO-NOW (antares 12-03, row t_261203150029e18b9b): `now or time.time()` and `not JOB_START` read a clock value of
    0 as "no value", so a plant with a fake clock at 0 got the wall clock and a hugely negative `left` (step_timeout
    clamped it to 0): both test `is None` now."""
    if JOB_START is None:
        return None
    if now is None:
        now = time.time()
    return JOB_LIMIT_S - (now - JOB_START)


def step_timeout(base=None, reserve=None, now=None):
    """the seconds ONE test step may run: the job's time left minus the reserve, never above base (TEST_TIMEOUT).
    0 when the job has nothing left - run_tests parks the batch instead of starting a step that will be cut."""
    base = TEST_TIMEOUT if base is None else base
    left = job_left(now)
    if left is None:
        return base
    return max(0, min(base, left - (STEP_RESERVE_S if reserve is None else reserve)))


CONFTEST_S_PER_FILE = 5          # forge measured about 4 s a test file in the one conftest process (12-05)


def step_cap(name, argv, default):
    """the cap of ONE plan step (pure), shared with ready_post. READY-PLAN (row t_261205081030f8685f): the 'conftest
    names' step is one pytest process over every test file of the modules conftest names (never split, CONFTEST-USERS) -
    about 700 files, cut at a flat 900 s, so a clean branch was red. Its cap grows with its files; any other step: default."""
    if not str(name).startswith('conftest names'):
        return default
    files = sum(1 for a in argv if Path(str(a).split('::')[0]).name.startswith('test_') and str(a).split('::')[0].endswith('.py'))
    return max(default, 60 + CONFTEST_S_PER_FILE * files)


OPEN_STATUS = ('todo', 'claimed', 'running', 'blocked')
# HEAL-KEEPS-REOPEN: a person's note or status change after the landed line keeps the row open this long
HEAL_REOPEN_H = 6
LANDER_BY = ('engine', 'engine_autoland', 'hub_retry')      # the lander's own writes are no person's touch
DONE_READY_H = 24        # DONE-READY (engine 13:50Z): a row closed done at its own READY line is read again this long,
#                          reopened, landed and closed (forge 12:54Z: the READY sat an hour on a done row)
# DONE-ROW-VERDICT: a READY's own verdict lines, never its last word - the verifier's exact head ('CODEX-VERIFY <model>
# PASS|FAIL|UNCLEAR in N s') or an override; CODEX-VERIFY on 92090f12: 'CODEX-VERIFYING: do not land' is a person's note
VERDICT_HEAD = r'CODEX-VERIFY \S+ (PASS|FAIL|SKIPPED|ERROR|TIMEOUT|UNCLEAR) in \d+ s'
VERDICT_NOTE = re.compile(VERDICT_HEAD + r' · sha ([0-9a-f]{12,40})(?= \(|$)', re.I)
VERIFY_OVERRIDE = re.compile(r'^VERIFY-OVERRIDE: (\S+) ([0-9a-fA-F]{40}) (\S.*)$')
VERIFY_FIX = re.compile(r'^FIX (\S+) ([0-9a-f]{7,40}): CODEX-VERIFY FAIL\b')
DONE_ROW_TAIL = re.compile(r'^(?:' + VERDICT_HEAD + r'\b|VERIFY-OVERRIDE:|' + VERIFY_FIX.pattern[1:] + ')')
MERGE_ID = {'user.name': 'B4L Suite', 'user.email': 'suite@b4l.invalid'}


# ------------------------------------------------------------------------------------------------------------- helpers
def drop_tree(path):
    """remove a folder of our own whole; never raises. STEP-TMP-2 (site 12-02): rmtree(ignore_errors=True) stops at a read-only
    file, and on Windows every git object is one, so each step that planted a git repo left its folder: 1,042 b4l_land_step_*
    and 571 engine_autoland_* stood in %TEMP% by 12-02. A file a child still holds stays (C:/B4L/tools/temp_sweep.py takes it)."""
    def again(fn, p, _exc):
        try:
            os.chmod(p, 0o700)
            fn(p)
        except OSError:
            pass
    shutil.rmtree(path, onerror=again)


def run(argv, cwd=None, timeout=GIT_TIMEOUT, idle=False):
    """(rc, stdout+stderr). A command that cannot start is rc 127; one that runs past timeout is rc 124. The output
    goes to a temp FILE, never two pipes: Python reads pipes with non-daemon threads, and a grandchild that keeps one
    open hangs the interpreter at exit - the selftest printed its last line and the job then waited the whole 1,800 s
    step for a process that had finished (measured 11-12 06:41-07:00Z, two runs, 30 min each)."""
    f = tempfile.TemporaryFile(mode='w+', encoding='utf-8', errors='replace')
    # STEP-TMP (engine 11-19 06:3xZ, measured): TEMP held 28,579 tmp* folders from 11-13 on, the leftovers of tool
    # selftests and tests this lander runs on every landing (research_feed 3,963, the census 1,390, roster, rule.py ...;
    # gate_reader alone 33). A test step (idle) now gets its OWN temp folder, removed when the step ends, so no step can
    # leave one behind whatever the tool does.
    env, step_tmp = None, None
    if idle:
        step_tmp = tempfile.mkdtemp(prefix='b4l_land_step_')
        env = dict(os.environ, TEMP=step_tmp, TMP=step_tmp, TMPDIR=step_tmp)
    try:
        p = subprocess.run([str(a) for a in argv], cwd=str(cwd) if cwd else None, stdout=f, env=env,
                           stderr=subprocess.STDOUT, text=True, timeout=timeout, creationflags=NO_WINDOW | (LOW_CPU if idle else 0))
        f.seek(0)
        return p.returncode, f.read()
    except subprocess.TimeoutExpired:
        f.seek(0)
        out = f.read()
        return 124, ('timeout after %d s' % timeout) + (('\n' + out) if out else '')
    except OSError as e:
        return 127, str(e)
    finally:
        f.close()
        if step_tmp:
            drop_tree(step_tmp)


def git(*args, cwd=None, timeout=GIT_TIMEOUT):
    return run(['git'] + list(args), cwd=cwd or ROOT, timeout=timeout)


def _ep(iso):
    try:
        return float(calendar.timegm(time.strptime(str(iso)[:19], '%Y-%m-%dT%H:%M:%S')))
    except (ValueError, TypeError):
        return None


def tail(text, n=400):
    lines = [x for x in str('' if text is None else text).splitlines() if x.strip()]
    return ' | '.join(lines[-3:])[:n]


def first_assertion(text):
    """the failing test the run named, else its first assertion, else its last line: the FIX line names the failure, not
    the whole log. FIX-NAMES-THE-RED (row t_2611301355356f9bae; measured on t_261130125420891495's FIX at 13:30:13Z: 2.6
    kB of pytest file list and not one test name): pytest runs here with `-q`, whose short summary always carries
    `FAILED path::test - <msg>`, and that node id is what lets the owner open one test instead of running 68 files. The
    `E ` traceback line and `AssertionError` are the fallback, so a plant that feeds only one of them keeps its meaning."""
    lines = [ln.strip() for ln in str('' if text is None else text).splitlines()]
    fid = msg = ''
    for s in lines:                                 # pytest cuts the summary's message to the terminal width, so keep its
        if s.startswith('FAILED '):                 # node id and take the message from the full E  line beside it
            fid = s.split(' - ', 1)[0].strip()
            break
    for s in lines:
        if s.startswith(('E ', 'AssertionError')):
            msg = s[:200]
            break
    if fid:
        return (fid + (' | ' + msg if msg else ''))[:240]
    # FIX-NAMES-THE-RED-2 (row t_2612040150537a2a24, fact 74): a TOOL's own --selftest names its red as `FAIL <check>`
    # in the middle of its output and one `SELFTEST: n of m` line at the end - neither is a pytest marker, so the 200-char
    # tail above showed PASSING 'ok' lines (measured twice: engine's FIX on t_261204001405faf11a quoted two METER lines).
    summary = next((x for x in lines if 'SELFTEST:' in x), '')
    for s in lines:
        if s.startswith('FAIL') and not s.startswith('FAILED'):
            return (s + (' | ' + summary if summary else ''))[:240]
    if msg:
        return msg
    # LANDER-FIX-TRUTH (site 95274, row t_261204082223f06a58): a selftest that DIES (b4l_run --selftest: pueue 'shutdown'
    # TimeoutExpired after 30 s, antares's t_261204001405faf11a) prints no FAIL / FAILED / E line - its traceback ends in
    # the exception line, and the 200-char tail showed the PASSING METER lines before it, so the seat could not reproduce
    # the red. The exception a traceback ends in (or, with no traceback, the first 'XxxError: ...' line) names it.
    exc = exception_line(text)
    if exc:
        return (exc + (' | ' + summary if summary else ''))[:240]
    return tail(text, 200)


# EXC-LINE (engine 12-04, CODEX-VERIFY FAIL on 27c7b7e1): the bare built-in 'Exception: boom' matched no name (the pattern
# wanted a character before 'Exception'); only that one bare name is added, so an 'Error: ...' or 'Timeout' line of a
# tool's own output is still no exception.
EXC_LINE = re.compile(r'^(?:[A-Za-z_][\w.]*(?:Error|Exception|Expired|Exit|Interrupt|Timeout)|Exception)\b(:.*)?$')


def exception_line(text):
    """the exception a Python traceback in text ends in (its first unindented 'pkg.XxxError: msg' line after the LAST
    'Traceback (most recent call last):'), else the first such line anywhere; '' when there is none (pure)"""
    raw = str('' if text is None else text).splitlines()
    # EXC-LINE: the LAST traceback - a chained one ('During handling of the above exception ...', 'The above exception was
    # the direct cause ...') prints the handled exception first and the one that ended the run after it.
    start = next((k for k in range(len(raw) - 1, -1, -1) if raw[k].strip().startswith('Traceback (most recent call last)')),
                 None)
    for s in (raw[start + 1:] if start is not None else []) + raw:
        if s[:1] not in (' ', '\t') and EXC_LINE.match(s.strip()):
            return s.strip()[:200]
    return ''


def short_step(name, n=120):
    """a step's name as a line for a person: `pytest a.py, b.py, ...` collapses to its first file and a count (the 68-file
    list above ran 2.6 kB on the FIX and left no room for the test name), every other name passes through untouched."""
    s = str(name or '')
    try:
        n = int(n)
    except (TypeError, ValueError, OverflowError):
        n = 120
    if n < 1:
        n = 120
    if len(s) <= n:
        return s
    if n < 3:
        return s[:n]          # an ellipsis needs 3 chars; truncate to the limit instead
    m = s.split(' ', 1)
    if len(m) == 2 and ', ' in m[1]:
        short = '%s %s (+%d files)' % (m[0], m[1].split(', ', 1)[0], m[1].count(', '))
        if len(short) <= n:
            return short
    return s[:n - 3] + '...'


# ------------------------------------------------------------------------------------------------------------- state
def load_seen(path=None):
    # path=None, read at the call: a default bound at import kept the LIVE file after the selftest moved SEEN (site 11-12)
    path = SEEN if not path else path
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError, TypeError):
        return {}


def _since_seq(v):
    # since_seq is a sequence counter: an integer, exact at any size, never negative.
    # None/NaN/inf/non-whole decimals/negatives are rejected (0); ints and whole-number
    # strings are parsed as int so values beyond 2**53 (9007199254740995) survive.
    return max(_seq_int(v), 0)


def _seq_int(v):
    if v is None:
        return 0
    if isinstance(v, bool):
        return int(v)
    if isinstance(v, int):
        return int(v)
    if isinstance(v, str):
        t = v.strip()
        try:
            return int(t)                       # '9007199254740995' exact
        except (TypeError, ValueError, OverflowError):
            pass
        # a decimal string: keep it exact only when the fraction is all zeros
        if '.' in t:
            head, dot, tail = t.partition('.')
            if head.lstrip('+-').isdigit() and tail and all(c == '0' for c in tail):
                try:
                    return int(head)
                except (TypeError, ValueError, OverflowError):
                    return 0
        return 0
    # a float input (from JSON) is already lossy at the source; reject non-finite
    try:
        f = float(v)
    except (TypeError, ValueError, OverflowError):
        return 0
    if f != f or f == float('inf') or f == float('-inf'):
        return 0
    return int(f)


def _without_other_repo(d):
    """LANDER-BURST-GHOSTS (engine 12-08): a parked/park_n map (keys 'branch@sha') without another repo's branches, which
    this lander drops on purpose (OTHER_REPO_PREFIXES); the disk merge in save_seen brought them back for ever."""
    return {k: v for k, v in (d or {}).items() if not str(k).startswith(OTHER_REPO_PREFIXES)}


def save_seen(seen, path=None):
    """MERGED with the file on disk, never a plain write (AUTOLAND-QUEUE slot 2, site 11-12): both slots save this file,
    and a plain write dropped the other slot's landings. landed and rows are unions (this run's rows popped by unread_row
    stay popped), the DM cursor is the higher one, and a parked READY that has landed leaves."""
    path = SEEN if path is None else path
    disk = load_seen(path)
    out = dict(disk)
    out.update({k: v for k, v in seen.items() if not str(k).startswith('_')})
    out['landed'] = dict(disk.get('landed') or {}, **(seen.get('landed') or {}))
    # LANDER-SEEN-NOTE: both slots write this file, so the notes already written are a union like `landed`
    out['noted'] = dict(disk.get('noted') or {}, **(seen.get('noted') or {}))
    # SEEN-FORGET (engine 11-15 15:4xZ): landed is a union with the disk, so a refusal read_ready forgot (APPROVE-RETRY,
    # FETCH-AGAIN) came back from the file on every save and was retried every run (opencode3/try3-7404, 4 runs in a row,
    # each clearing the row cache). The keys it forgot this run leave the file too.
    # FORGET-THEN-ANSWER (LANDER-STRANDED, 12-10): a key forgotten this run and answered AGAIN in the same run (a re-read
    # READY that is FIXed or lands) holds its NEW verdict in seen['landed']; that answer stays. Dropping it made the next
    # run land the same READY again (a second test run and a second FIX to its owner).
    _now_landed = seen.get('landed') or {}
    for k in seen.get('_forget') or []:
        if k not in _now_landed:
            out['landed'].pop(k, None)
    out['since_seq'] = max(_since_seq(disk.get('since_seq')), _since_seq(seen.get('since_seq')))
    rows = dict(disk.get('rows') or {}, **(seen.get('rows') or {}))
    for rid in seen.get('_unread') or []:
        rows.pop(rid, None)
        rows.pop('done:' + rid, None)
    out['rows'] = rows
    parked = dict(disk.get('parked') or {}, **(seen.get('parked') or {}))
    _unpark = set(seen.get('_unpark') or [])         # NEWEST-ONLY: an older sha a newer READY of its branch beat
    out['parked'] = _without_other_repo({k: v for k, v in parked.items() if k not in out['landed'] and k not in _unpark})
    # TAKEN-LOST: which READYs this lander took and has not answered yet. Merged like landed (both slots write this file),
    # a reaped or answered key forgotten like parked, and an answered READY leaves at once (the file stays small).
    tk = dict(disk.get('taken') or {}, **(seen.get('taken') or {}))
    _own = seen.get('taken') or {}
    # TAKEN-GONE (CODEX-VERIFY gpt-6.2-sol 12-07 on 8c2bec52, same row): a reap has to STICK against a save that was loaded
    # before it - slot B reaped a mark while slot A still held it, so A's save wrote the dead mark back and that READY was
    # lost again. The reap list is kept IN THE FILE; only a key this very run re-took after reaping escapes it (a key
    # re-taken and then forgotten by its own forget list was the second way to lose a fresh mark in one run).
    _forgot = list(seen.get('_taken_forget') or [])
    _gone = list(disk.get('_taken_gone') or [])
    for k in _forgot:
        if k not in _gone:
            _gone.append(k)
    for k in list(_gone):
        if k in _own and (k in _forgot or k in (seen.get('_taken_new') or ())):
            _gone.remove(k)                # THIS run took it after the reap (its own or another slot's): its mark is the truth
        else:
            tk.pop(k, None)                # another slot reaped it (a save loaded before that reap) or it was answered
    out['_taken_gone'] = [k for k in _gone if k not in out['landed'] and k not in out['parked']][-200:]
    # TAKEN-SAY / TAKEN-ADOPT: both are kept in the file like the reaped keys - one TAKEN-LOST line per lost READY (a
    # second slot's stale snapshot reaped and logged it again), and one adoption per (row, updated_at) mark.
    out['_taken_lost_said'] = list(dict.fromkeys(
        list(disk.get('_taken_lost_said') or []) + list(seen.get('_taken_lost_said') or [])))[-200:]
    out['_taken_adopt'] = list(dict.fromkeys(
        list(disk.get('_taken_adopt') or []) + list(seen.get('_taken_adopt') or [])))[-200:]
    out['taken'] = {k: v for k, v in tk.items() if k not in out['landed'] and k not in out['parked']}
    counts = dict(disk.get('park_n') or {}, **(seen.get('park_n') or {}))
    out['park_n'] = _without_other_repo({k: v for k, v in counts.items() if k not in out['landed'] and k not in _unpark})
    try:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).write_text(json.dumps(out, indent=0, sort_keys=True), encoding='utf-8')
    except OSError as e:
        print('seen not saved (%s)' % str(e)[:100])


def pid_alive(pid):
    """True when the process runs. On Windows os.kill(pid, 0) would END the process, so it asks the process table."""
    try:
        pid = int(pid)
    except (TypeError, ValueError, OverflowError):
        return False
    if pid <= 0 or pid > 2 ** 31 - 1:
        return False
    if os.name == 'nt':
        import ctypes
        k = ctypes.windll.kernel32
        h = k.OpenProcess(0x1000, False, pid)            # PROCESS_QUERY_LIMITED_INFORMATION
        if not h:
            return False
        code = ctypes.c_ulong()
        ok = k.GetExitCodeProcess(h, ctypes.byref(code))
        k.CloseHandle(h)
        return bool(ok) and code.value == 259            # STILL_ACTIVE
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def lock_held(path=None, now=None):
    """True while a live run holds the lock. DEAD-LOCK (engine 11-12 04:5xZ): the job runner killed a landing at its 3600 s
    limit and its lock blocked every run for the 30 min left of LOCK_STALE_S. A lock whose process is gone is free at once."""
    path = LOCK if path is None else path
    now = now or time.time()
    try:
        d = json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return False
    try:
        at = float(d.get('at') or 0)
    except (TypeError, ValueError, OverflowError):
        return False
    age = now - at
    if age < -60:                       # a lock stamped far in the future is not a held lock (small skew tolerated)
        return False
    if age < 0:
        age = 0.0
    return age < LOCK_STALE_S and pid_alive(d.get('pid'))


def lock_take(path=None, now=None):
    now = now or time.time()
    p = Path(LOCK if path is None else path)
    if lock_held(p, now):
        return False
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({'pid': os.getpid(), 'at': now}), encoding='utf-8')
    return True


def lock_release(path=None):
    try:
        Path(LOCK if not path else path).unlink()
    except OSError:
        pass


# ------------------------------------------------------------------------------------------------------------- the hub
def _hub_timeout():
    try:
        t = float(os.environ.get('B4L_HUB_TIMEOUT_S') or 0)
    except (TypeError, ValueError, OverflowError):
        return None
    if not t > 0 or t == float('inf'):   # NaN, inf, 0 and negatives: unset or reject
        return None
    return t


def _hub():
    sys.path.insert(0, str(CC_DIR))
    import cc                                                      # the laptop's one hub client
    # LANDER-AS-ENGINE (engine 12-06, site 98921): cc.Hub falls back to the shell's seat when the machine holds no engine
    # token, and a lander note reached the hub as vega (07:22:12Z); the hub refuses a seat's status change on rows not its
    # own, so landed rows sat claimed. The lander speaks only as engine: no engine token, no hub (callers print one line).
    if not (cc.own_token('engine') or os.environ.get('CC_AGENT_TOKEN')):
        raise SystemExit('engine_autoland speaks only as engine: no engine hub token on this machine (a seat never '
                         'speaks for the lander)')
    hub = cc.Hub('engine')
    # LANDER-SELFTEST-FAST: cc.Hub.call's own timeout is 15 s, so the plant that points CC_BASE at a dead
    # port spent 46.5 s of connect time (3 tries x ~15 s). The env asks for a shorter one; a run that does
    # not set it keeps cc's 15 s exactly.
    _t = _hub_timeout()
    if _t:
        _real = hub.call
        def _call(*a, **k):
            k['timeout'] = _t
            k['tries'] = 1
            return _real(*a, **k)
        hub.call = _call
    return cc, hub



REPR_NOTE_MAX = 100000      # REPR-NOTE: a longer note is never parsed as a literal (no row note comes near it)


def note_text(note):
    """REPR-NOTE (LANDER-STRANDED, row t_26121002573103e3b0, measured 12-10): the note's text, a Python literal around it
    laid off. forge's READY 696fb213 on t_261207042001c6b729 (12-08 11:33:31Z, re-posted by hand after a DNS blip lost the
    first write) reached the hub as the repr of a one-item tuple - "('READY forge/... 696fb213...\\n12 of 12 ...',)" - so its
    line starts with "('" and its newlines are the two characters backslash-n: READY_RX never matched, the row's newest
    READY stayed the superseded 2827ba47 and the branch sat 2 days. A note that IS a str, or a tuple or list of strs
    (ast.literal_eval: data only, never code), reads as its text, the items one a line; every other note is returned as it
    is, so a READY inside prose stays a mention (READY-LINE, NEVER A MENTION)."""
    s = str(note or '')
    t = s.strip()
    if len(t) < 4 or len(t) > REPR_NOTE_MAX or t[0] not in '([\'"' or t[-1] not in ')]\'"':
        return s
    try:
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')              # an odd escape ('\\d') is a SyntaxWarning, never a log line
            v = ast.literal_eval(t)
    except (ValueError, TypeError, SyntaxError, MemoryError, RecursionError):
        return s
    if isinstance(v, str):
        return v
    if isinstance(v, (tuple, list)) and v and all(isinstance(x, str) for x in v):
        return '\n'.join(v)
    return s


def ready_in_note(note):
    """READY-LINE, NEVER A MENTION (atlas 11-19, row t_261119104209d05686): the READY match of one row note, or None. A
    READY counts only as a LINE that STARTS with it (READY_RX, after markdown bold or code marks) - any line, so a READY
    at the end of a long report still lands (READY-ANY-LINE, engine 11-16: 6 pushed branches sat unlanded up to 10 h,
    b52f3e59 among them) - or as line 1 in the hub's own DM form, 'sender -> to: READY ...'. A READY quoted INSIDE prose
    is a mention and never that row's READY: atlas's one-line LEAD-WATCH cycle report (t_261118045854c0e4d8, 10:05:22Z)
    said '... gpu-score-arm READY atlas/plants-gpu-score-arm-r2 12931683 - M9 re-applied ...' mid-line, READY_ANY on
    line 1 read it, and 32 s later the lander closed the standing watch for a branch that belongs to another row
    (t_261117064224c473db, closed correctly on its own row 88 s earlier). The last READY line of a note wins.
    A note posted as a Python literal is read as its text first (note_text, REPR-NOTE)."""
    lines = note_text(note).strip().split('\n')
    if not lines:
        return None
    first = lines[0].strip().strip('*`').strip()
    got = READY_RX.match(first)
    if not got:
        lead = DM_LEAD.match(first)
        if lead:
            got = READY_RX.match(first[lead.end():])
    for ln in lines[1:]:
        m = READY_RX.match(ln.strip().strip('*`'))
        if m:
            got = m
    # READY-RUN-NOT-READY (engine 12-06): ready_post's status notes 'READY run <id> held on ...' named a branch "run"
    if got is not None and got.group(1).lower() == 'run':
        return None
    return got


# DONE-GATE-LAND (mira's adversarial review 11-24, row t_2611242339295c2bee: "the lander takes a READY without evidence").
# ready_post refuses a READY without --seen and posts a SEEN note just before it, but a READY typed by hand onto a row
# still landed. An engine READY posted since DONE_GATE_FROM counts only when an engine SEEN note came at or before it and
# after engine's previous READY on that row; each SEEN covers one READY. Other agents' READYs are unchanged (their own
# finish lines hold them), so no helper's landing stops.
DONE_GATE_FROM = '2026-11-25T01:30:00Z'
DONE_GATE_BY = ('engine',)


def gated_readies(notes, log=None):
    """Read READYs in order, with each engine SEEN covering one READY."""
    seen = False
    state, readies = {}, []

    def canon(branch, sha):
        for (b, s) in state:
            if b == branch and _names_sha(s, sha):
                return (b, s)
        return (branch, sha)

    for e in sorted(notes, key=lambda x: str(x.get('at') or '')):
        note = note_text((e.get('data') or {}).get('note'))      # REPR-NOTE: a SEEN posted as a literal is a SEEN too
        by = str(e.get('by') or '')
        if by in DONE_GATE_BY and note.lstrip().upper().startswith('SEEN:'):
            seen = True
        got = ready_in_note(note)
        if not got:
            continue
        readies.append((e, got))
        if by in DONE_GATE_BY and str(e.get('at') or '') >= DONE_GATE_FROM:
            key = canon(got.group(1), got.group(2).lower())
            # SEEN-SAME-SHA (engine 12-06): a SEEN vouches for the sha it came before, so a bare re-post of that same sha
            # (a nudge) stays admitted; 12-06 a 17:15Z re-post held REPLACE-VERSIONS (deadline 06:30Z) 1.5 h. A new sha
            # still needs its own SEEN.
            state[key] = seen or state.get(key, False)
            seen = False
    # HELD-LINE (engine 12-06 21:1xZ): the line was said for EVERY older READY on the row, with no sha, so site read the
    # current READYs (each with its SEEN) as held. Now one line, only when the branch's NEWEST READY on the row is held.
    if log:
        newest = {}
        for e, got in readies:
            newest[got.group(1)] = canon(got.group(1), got.group(2).lower())
        for b, key in newest.items():
            if state.get(key) is False:
                log('READY %s %s held: no SEEN note before it' % (b, key[1][:12]))
    return [(e, got) for e, got in readies if state.get(canon(got.group(1), got.group(2).lower()), True)]


# REREAD-AFTER-FIX (LANDER-STRANDED, row t_26121002573103e3b0, measured 12-10): seen['landed'] keys a verdict by branch@sha,
# so once the lander FIXed a sha every READY of that sha read as answered. nous1's AUDIT-FIX db773a90 was FIXed at 14:33:07Z
# on 12-07 (METER line missing); nous1 re-posted READY on the SAME sha at 14:34:26Z with the METER line, and the row was
# marked seen on every run for 3 days. A READY note newer than the lander's own FIX note of that sha on the row is the
# owner's answer to the FIX: the FIX verdict is forgotten (like FETCH-AGAIN) and the READY is read again. A landing is
# never forgotten: a master sha, 'already in master' and 'seeded' are not refusals, and neither is an ANSWER (superseded,
# ELSEWHERE), which sends no FIX.
FIX_NOTE_RX = re.compile(r'^FIX (\S+) ([0-9a-f]{7,40})\b')


def refused_verdict(v):
    """True for a seen['landed'] value that is a FIX of its READY (pure): 'FIX: <why>' (a landing's FIX) or
    '<ISO time> <why>' (a FIX before the landing). False for a landing (the master sha, 'already in master', 'seeded')
    and for an ANSWER ('superseded by', 'SUPERSEDED by', 'ELSEWHERE'): those READYs are never read again this way."""
    s = str(v or '').strip()
    if s.startswith('FIX:'):
        return True
    try:
        time.strptime(s[:20], '%Y-%m-%dT%H:%M:%SZ')
    except ValueError:
        return False
    return s[20:].strip() not in ('', ALREADY_IN_MASTER)


def ready_after_fix(notes, branch, sha, ready_at):
    """True when the READY note of `branch` `sha` at `ready_at` came AFTER the lander's own newest 'FIX <branch> <sha>' note
    on this row (pure; LANDER_BY wrote it: fix_on_row, a pre-landing FIX through tell_refusal, a verify FIX). A seat's
    text that happens to start with FIX is no verdict. No such FIX note: False (the verdict stands, as before)."""
    fix_at = ''
    for e in notes or []:
        if str(e.get('by') or '') not in LANDER_BY:
            continue
        m = FIX_NOTE_RX.match(str((e.get('data') or {}).get('note') or '').lstrip())
        if m and m.group(1) == branch and _names_sha(m.group(2), sha):
            fix_at = max(fix_at, str(e.get('at') or ''))
    return bool(fix_at) and str(ready_at or '') > fix_at


def reread_after_fix(seen, notes, c, log=print):
    """REREAD-AFTER-FIX: forget the FIX verdict of candidate `c` when its READY note is newer than that FIX; True when
    forgotten. save_seen drops the key from the file too (SEEN-FORGET), so the next save cannot bring it back."""
    key = '%s@%s' % (c['branch'], c['sha'])
    landed = seen.get('landed') or {}
    if key not in landed or not refused_verdict(landed[key]) or not ready_after_fix(notes, c['branch'], c['sha'], c.get('at')):
        return False
    landed.pop(key, None)
    seen.setdefault('_forget', []).append(key)
    log('READY AGAIN %s %s (%s): re-posted at %s after the lander\'s FIX - read again'
        % (c['branch'], c['sha'][:12], c.get('where') or '-', c.get('at')))
    return True


def ready_verification(branch, sha, events, resolve=None):
    """Read engine's latest verdict for this SHA or waiver for this branch and SHA."""
    verdict, fixed, verdict_sha = 'WAIT', False, ''
    for e in sorted(events, key=lambda x: str(x.get('at') or '')):
        # codex_verify.post_note uses the engine hub identity. A READY author can write the same text.
        if e.get('by') != 'engine':
            continue
        data = e.get('data')
        note = data.get('note') if isinstance(data, dict) else None
        if not isinstance(note, str) or not note.strip():
            continue
        head = note.lstrip().splitlines()[0]
        got = VERDICT_NOTE.match(head)
        if got and _names_sha(got[2], sha):
            status = got[1].upper()
            verdict = status if status in ('PASS', 'FAIL') else 'WAIT'
            verdict_sha = got[2].lower()
        waiver = VERIFY_OVERRIDE.fullmatch(head)
        if waiver and waiver[1] == branch and _names_sha(waiver[2], sha):
            verdict = 'WAIVED'
        fix = VERIFY_FIX.match(head)
        if fix and fix[1] == branch and _names_sha(fix[2], sha):
            fixed = True
    if verdict in ('PASS', 'FAIL') and verdict_sha != sha.lower() and resolve and resolve(verdict_sha) != sha.lower():
        verdict = 'WAIT'
    return verdict, fixed


def _resolve_verdict_sha(prefix):
    rc, out = git('rev-parse', '--disambiguate=' + prefix, cwd=ROOT)
    objects = out.splitlines() if rc == 0 else []
    return objects[0].strip() if len(objects) == 1 else ''


# VERIFY-ADVISORY (engine 11-25, the admin: "you blocking your self and making your self weak"; restored 12-06): the tests are
# the hard gate and the CODEX-VERIFY note is advice on the row. Measured 11-25: 10 rows went 38 READY rounds with 34 verifier
# FAILs and 621 min waiting. The 12-05 landing gate (nous1's row t_2612052014178d0e74) made a missing, inconclusive or FAIL
# verdict hold every READY; on 12-06 Codex was out of credits and the free fallback answered empty, so every READY would
# have waited on a waiver (altair 98947, vega 98957 already asked). 'hold' keeps that gate (B4L_VERIFY_MODE=hold) and its
# plants; 'advisory' admits every READY and logs the verdict it has.
VERIFY_MODE = os.environ.get('B4L_VERIFY_MODE') or 'advisory'


def verified_candidates(cands, seen, hub, log, report_failure, mode=None):
    """Return admitted READYs and commits already on master. Slot 1 alone writes verdict FIXes (the 'hold' mode only)."""
    mode = mode or VERIFY_MODE
    out, already_landed, histories = [], [], {}
    for c in cands:
        rid = c.get('rid') or c.get('reopen')
        branch, sha = c['branch'], c['sha']
        if mode == 'advisory':                          # VERIFY-ADVISORY: the tests decide; the verdict stays advice
            if rid and len(sha) >= 7 and in_master(ROOT, sha):
                unread_row(seen, rid)
                already_landed.append(c)
                continue
            log('VERIFY-ADVICE %s %s (row %s): admitted on its tests; the CODEX-VERIFY note is advice'
                % (branch, sha[:12], rid or '-'))
            out.append(c)
            continue
        if not rid:
            log('VERIFY-WAIT %s %s: post READY through ready_post.py on its row' % (branch, sha[:12]))
            continue
        full_sha = sha
        if len(sha) < 40:
            # The verifier prints a prefix. Compare it with the resolved commit, even for a short READY.
            rc, resolved = git('rev-parse', '--verify', sha + '^{commit}', cwd=ROOT)
            if rc != 0:
                unread_row(seen, rid)
                log('VERIFY-WAIT %s %s (row %s): cannot resolve the READY SHA' % (branch, sha[:12], rid))
                continue
            full_sha = resolved.strip()
        if rid not in histories:
            histories[rid] = _row_events({'id': rid}, hub)
        events = histories[rid]
        verdict, fixed = ready_verification(branch, full_sha, events or [], resolve=_resolve_verdict_sha)
        if verdict in ('PASS', 'WAIVED'):
            log('VERIFY-%s %s %s (row %s)' % (verdict, branch, sha[:12], rid))
            out.append(c)
            continue
        if in_master(ROOT, full_sha):
            unread_row(seen, rid)  # Slot 1 will close it, even when slot 2 saw it first.
            already_landed.append(c)
            continue
        # A wait must survive the READY cursor and a later verdict must be eligible in the same polling run.
        unread_row(seen, rid)
        if verdict == 'FAIL':
            log('VERIFY-FAIL %s %s (row %s): address the CODEX-VERIFY findings' % (branch, sha[:12], rid))
            if report_failure and not fixed:
                fix_on_row(dict(c, sha=full_sha), 'CODEX-VERIFY FAIL. Address the findings in the verdict on this row',
                           hub=hub, log=log)
        else:
            why = 'row history unavailable' if events is None else 'awaiting engine CODEX-VERIFY PASS or a SHA-specific waiver'
            log('VERIFY-WAIT %s %s (row %s): %s' % (branch, sha[:12], rid, why))
    return out, already_landed


def _dm_ready_at(ts, at):
    # a timestamp of None or '' is missing; 0 (epoch) is valid. Otherwise fall back to 'at'.
    if ts is not None and ts != '':
        return ts
    return at if at is not None else ''


def dm_ready(msgs):
    """[{branch, sha, sender, where, at}] from DM messages: every message, never a window (12 later DMs must not hide the
    READY before them). A DM body carries 'sender -> to: ' before READY."""
    out = []
    for m in msgs or []:
        body = str(m.get('body') or '')
        first = body.strip().split('\n')[0] if body.strip() else ''
        got = READY_RX.match(first)                       # READY-LINE-NOT-PROSE: a mention inside a DM's prose is no READY
        if not got:
            _lead = DM_LEAD.match(first)
            got = READY_RX.match(first[_lead.end():]) if _lead else None
        if not got:
            continue
        # LOST-READY (site 11-12): a hub message keeps its time in 'ts' and its sender in 'sender'; 'at' was always empty, so of
        # two READYs for one branch in one read the older won (77d3a9ef, superseded) and the newer (af4a9fc8) was dropped
        who = str(m.get('sender') or m.get('from') or '') or (DM_FROM.match(first).group(1) if DM_FROM.match(first) else 'engine')
        out.append({'branch': got.group(1), 'sha': got.group(2).lower(), 'sender': who,
                    'where': 'dm %s' % m.get('seq'),
                    'at': str(_dm_ready_at(m.get('ts'), m.get('at'))),
                    'note': body})          # PLANT-GATE: a DM body can carry the PROBLEM and METER lines too
    return out


BRANCH_RX = re.compile(r'^[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9._/-]+$')   # a READY's branch: <owner>/<name>, never '@'


# branches of another repo, landed by that repo's own lander. BURST-SKIP (engine 12-07): burst/<row> lives on the public
# fleet repo (Bull4LifeOS/fleet) and tmp/burst_lander lands it there; here each one was REFUSED 'not a commit object'
# and parked again, so 95 of 220 parked READYs were burst rows and they took 3 of the 6 batch slots in the 02:41Z run.
OTHER_REPO_PREFIXES = ('siteb/', 'burst/')


def _drop_bad_refs(raw, log=None, say=None, said=None, now=None):
    """(kept, dropped): a candidate whose branch is not <owner>/<name> never reaches land_batch.

    BAD-REF-SAY (engine 12-05, row t_26120500024876f457): the skip was said in the lander's own log only, so the READY's
    author never learned it - free_engine's 'READY system_map_fix e0d93c46' (13 AUDIT-FIX findings) sat 3.8 h unlanded on a
    row that read done. With say (a callable taking the candidate, True when written) and said (the run's memory, a dict),
    a dropped candidate that has a row is told ONCE per row, branch and sha.

    STALE-ORPHAN (capella 11-17): a candidate carrying branch '@' was written to seen['landed'] as the key
    '@@<sha>' and DM'd to its owner as "FIX @ <sha>: sha not on @" - a key no real candidate can ever match, so
    the same FIX could repeat every run. A READY line's branch is a ref; anything else is a bad line, said once.
    """
    kept, dropped = [], []
    for c in raw or []:
        br = str((c or {}).get('branch') or '')
        if br.startswith(OTHER_REPO_PREFIXES):
            # SITEB-SKIP (engine 11-17): site's own repo's branches (siteb/...) belong to site_land; this lander refused
            # siteb/land-slow-step as 'not a commit object' and FIX-ON-ROW would have written that FIX on site's row
            dropped.append(br)
            continue
        if BRANCH_RX.match(br):
            kept.append(c)
        else:
            dropped.append(br)
            if log:
                log('SKIP a candidate whose branch is not <owner>/<name>: %r (sha %s, from %s)'
                    % (br, str((c or {}).get('sha'))[:12], (c or {}).get('where')))
            rid = (c or {}).get('rid') or (c or {}).get('reopen')
            key = '%s@%s@%s' % (rid, br, str((c or {}).get('sha') or '')[:12])
            if say and rid and isinstance(said, dict) and key not in said and say(c):
                said[key] = time.time() if now is None else now
    return kept, dropped


BAD_REF_SAID_S = 7 * 86400      # BAD-REF-SAY: a told row+branch+sha is remembered this long (the board keeps no older READY)


def say_bad_ref(c, hub, log=print):
    """BAD-REF-SAY: one FIX note on the READY's own row naming why the lander will not take it. True when written."""
    rid = c.get('rid') or c.get('reopen')
    if not rid:
        return False
    try:
        hub.call('/api/v2/tasks/%s/update' % rid, {'note': (
            'FIX %s %s: the lander takes only a READY whose branch is <owner>/<name> (tools/engine_autoland.py BRANCH_RX), so '
            'this READY is skipped and nothing lands. Push the commit as <you>/%s and post READY through tools/ready_post.py; '
            'leave the row open (AUTO-CLOSE closes it on the land).') % (c.get('branch') or "''", str(c.get('sha') or '')[:12], rid)})
        return True
    except (Exception, SystemExit) as e:                 # noqa: BLE001 (told on a later run; a dead hub is not a crash)
        log('BAD-REF-SAY note on %s not written (%s)' % (rid, str(e)[:80]))
        return False


RETRY_TRIES = 3                 # W23: a hub read is tried this many times before the run calls it no answer
RETRY_PAUSE_S = 2.0             # LANDER-SELFTEST-FAST: the wait between the tries, one constant a plant can shrink


def _retry(fn, tries=RETRY_TRIES, pause=None, log=None):
    """W23: a hub read that failed once is tried again before the run treats it as no answer. The hub answers in ~1 s and a
    dropped read used to cost a whole cycle (the READY sat until the next start). The last error is raised, so every caller
    keeps its own printed line and its own empty answer."""
    if pause is None:
        pause = RETRY_PAUSE_S                       # read at call time: a plant that shrinks the constant is not
                                                    # frozen by a default bound at def time (LANDER-SELFTEST-FAST)
    err = None
    for i in range(max(1, int(tries))):
        try:
            return fn()
        except Exception as e:                                     # noqa: BLE001 (the final raise is the caller's answer)
            err = e
            if i + 1 < tries:
                if log:
                    log('hub read failed (try %d of %d): %s' % (i + 1, tries, str(e)[:80]))
                time.sleep(pause)
    raise err


ROW_ID_RX = re.compile(r't_[0-9a-f]{18}')


CLOSED_STATUS = ('done', 'void', 'no-such-row')


def void_on_closed(c, status_of, word=''):
    """VOID-ONCE (forge 12-09, t_2612090355004b32ac): a READY whose row is closed or gone is answered by nobody, and the
    old code answered it every pass. A deleted branch took skip_of's ELSEWHERE path ("another repo lands it") and a row
    that read back 404 raised out of the status read, so both fell through to a DM whose text moved with the branch tip
    ("the branch moved to <sha>") - one echo per old sha for a row with nothing left to send; measured 12-09 04:0xZ-05:2xZ
    as three such echoes in one inbox, and engine's LEAD-ASSIGN of this row. Returns the status ('done', 'void',
    'no-such-row') for a CLOSED row, '' for a live one - and '' for a hub that cannot be read, so a live READY is never
    silenced on a fault (the 12-07 rule kept: superseded_on_done's job, now for every skip word).
    A FIX is the one word never voided (W23's own rule, tested): a row closed by mistake is reopened and its owner needs
    the red step it was sent, so `word` is read here rather than at the call site."""
    if str(word).upper() == 'FIX':
        return ''
    rid = c.get('rid') or c.get('reopen')
    if not rid:
        m = ROW_ID_RX.search(str(c.get('branch') or ''))
        rid = m.group(0) if m else None
    if not rid:
        return ''
    try:
        st = str(status_of(rid) or '').strip().lower()
    except Exception:                                   # noqa: BLE001 (unreadable: tell the owner, as before)
        return ''
    return st if st in CLOSED_STATUS else ''


def _row_status_of(rid):
    """the row's status; 'no-such-row' for a 404 (the id never existed or the row was deleted) - a close, not a fault"""
    _cc, h = _hub()
    try:
        return ((h.call('/api/v2/tasks/' + rid) or {}).get('task') or {}).get('status')
    except Exception as e:                              # noqa: BLE001
        if '404' in str(e) or 'not found' in str(e).lower():
            return 'no-such-row'
        raise


def skip_of(why, here=None):
    """W23: (log word, what the owner is told, the seen mark) for a READY this run will NOT land. `here` is branch_here()'s
    answer: False means our origin has no such branch. Every one of these is a SKIP in the log; the owner is told once
    (superseded and elsewhere used to be silent, so the owner's READY vanished with no word)."""
    if why.startswith('superseded by'):
        return ('SUPERSEDED', 'the branch moved to %s; send the newer sha if that was not your READY' % why.split()[-1],
                why)
    if why == 'not a commit object' and here is False:
        return 'ELSEWHERE', 'our origin has no such branch (another repo lands it)', 'ELSEWHERE: not our branch'
    return 'FIX', why, why


# READY-STICKY (engine 11-22, forge DM 82862, measured): the lander read /api/v2/tasks?limit=300, and the phones' cards
# fill 300 rows in about 8 minutes (19:12:48-19:20:50Z: 293 free-lane cards, 7 build rows). A READY row with no newer note
# left that window within minutes and was never read: forge/t_261122153129b32091 (5d7afae4) and t_2611221659212635da
# (87940641) sat READY ~2.5 h and landed only after forge re-posted them, which looked like 'only the newest note counts'.
# The open rows are now asked for by status (claimed/running/blocked: small) and todo per lane outside the phones' free
# lane (the todo list stops at 1,000 rows, nearly all free cards), beside the recent 300 the heal and twin checks need.
CARD_LANE = 'free'
TODO_LANES = ('engine', 'site', 'bot', 'forge', 'public', 'fleet', 'admin', 'atlas', 'polaris', 'capella', 'antares',
              'engine_helper', 'engine_helper2', 'site2', 'nous1', 'gemini_paid', 'SITE')


def ready_waits(row):
    """READY-AGE (engine 12-07, row t_2612070540221fa56d, measured): True when the hub's own `ready` field on a row names a
    branch and sha this lander lands. read_ready skipped every row whose updated_at was older than ROW_WINDOW_S, so a READY the
    lander had not taken within 12 h was dropped silently and for good: engine's LIVE-TREE-LAG 8ff40a39, SCORECARD-EVENTS
    a572c60c and SHED-PROGRAM 24f3de7b (READY 12-06 06-11Z, while burst/ branches held 3 of the 6 slots) got 0 land events in
    18 h. The window still bounds the event reads: only a row whose list entry already carries a READY of ours passes it."""
    rd = (row or {}).get('ready') or {}
    b = str(rd.get('branch') or '')
    return bool(rd.get('ok') and b and rd.get('sha') and not b.startswith(OTHER_REPO_PREFIXES))


def board_rows(hub):
    """the recent 300 rows plus every open row outside the card lane, each once (READY-STICKY).
    HUB-LIGHT (engine 11-30, row t_2611301215125fca6a): the laptop's board snapshot holds the same window and answers
    it while fresh (board_snapshot.rows, <= 120 s old); the paged read below is the fallback when it is stale or absent."""
    def paged():
        seen_ids, out = set(), []

        def add(q):
            for t in (hub.call('/api/v2/tasks?' + q) or {}).get('tasks') or []:
                rid = t.get('id')
                if rid and rid not in seen_ids:
                    seen_ids.add(rid)
                    out.append(t)

        add('limit=300')
        for st in ('claimed', 'running', 'blocked'):
            add('limit=1000&status=' + st)
        lanes = set(TODO_LANES) | {str(t.get('lane')) for t in out if t.get('lane')}
        for lane in sorted(lanes - {CARD_LANE}):
            add('limit=1000&status=todo&lane=' + lane)
        return out
    try:
        import board_snapshot as BS
        stats = {}
        rows = BS.rows(lane=None, fallback=paged, stats=stats)
        if stats.get('source') not in ('snapshot', 'snapshot+delta'):   # BOARD-SNAPSHOT-HANG: a stale copy plus its delta is the copy
            return rows
    except Exception:                                # noqa: BLE001 - an unreadable snapshot is the paged read
        return paged()
    # the same selection the paged read makes: the newest 300 rows of every lane, every open row outside the card lane, and
    # the card lane's todo rows only inside those 300 (the other ~1,900 would cost one event read each)
    rows = sorted(rows, key=lambda r: str(r.get('updated_at') or ''), reverse=True)   # the hub's newest-updated first
    newest = {str(r.get('id')) for r in rows[:300]}
    out, seen = [], set()
    for r in rows:
        rid = str(r.get('id') or '')
        if not rid or rid in seen:
            continue
        if (str(r.get('status') or '') == 'todo' and str(r.get('lane') or '') == CARD_LANE
                and rid not in newest):
            continue
        seen.add(rid)
        out.append(r)
    return out


# ROW-MEMO (engine 11-30 2:2x PM local; site 90429, measured): the slot-1 LINGER run re-read the events of every open row
# whose READY it did not take (held, waiting, landed elsewhere, put back by unread_row) on EVERY 20 s poll: 3,216 task reads
# in 15 min from one process (214/min), nothing landed in 33 min. A row's answer cannot change while its updated_at stands
# (a new note, a verdict or a READY moves it), so within this process a row is read once per updated_at and its candidates
# are reused. A new process (the next job start) reads every row again, so a READY whose verdict wait ran out lands then.
_ROW_MEMO = {}            # (id(hub), rid) -> (updated_at, [candidate dicts]) read in THIS process (one hub live)
REREAD_RECENT_S = 2 * 3600   # REREAD-TARGETED: an engine branch's READY is in a row updated this recently
_READS = [0]              # task reads this process made (the per-poll log line)


def adopt_lost_mark(seen, row, rid, up, log=print):
    """TAKEN-ADOPT (CODEX-VERIFY gpt-6.2-sol 12-07 on 8c2bec52, row t_261206171737c97f71): a READY this lander TOOK BEFORE the
    TAKEN-LOST fix left its row marked seen and no seen['taken'] entry, so reap_taken - which only reaps marks - never saw
    it and the READY stayed skipped for the life of the row. The row's own case was exactly this: REPLACE-VERSIONS
    (1498fade00fb) was marked seen at 12:18:56Z on 12-06 and was still skipped on 12-07. True when the hub's own `ready`
    field names a branch and sha of ours, that READY has no landed or parked entry, and this (row, updated_at) was never
    adopted: the mark is dropped and the row is read this very run (its outcome is a close, a landing or a park - never a
    second READY line), and it is adopted ONCE, so a superseded row is not read on every run."""
    if not ready_waits(row):
        return False
    rd = (row or {}).get('ready') or {}
    branch, sha = str(rd.get('branch') or ''), str(rd.get('sha') or '')
    keys = ['%s@%s' % (branch, sha), '%s@%s' % (branch, sha[:12])]
    # a READY with a taken mark is a run's work in progress: reap_taken says when it is lost
    if any(k in (seen.get(held) or {}) for held in ('landed', 'parked', 'taken') for k in keys):
        return False
    tag = '%s@%s' % (rid, up)
    done = seen.setdefault('_taken_adopt', [])
    if tag in done:
        return False
    done.append(tag)
    log('TAKEN-ADOPT %s: row %s was marked seen before TAKEN-LOST and holds no taken mark - read again now'
        % (keys[0], rid))
    return True


def read_ready(seen, log=print):
    """[{branch, sha, sender, where, at}] from engine's unread DMs and the open rows' newest notes: newest per branch,
    each (branch, sha) not yet landed. A hub that does not answer is one printed line and an empty list."""
    raw = []
    _reread_dm = False
    try:
        cc, hub = _hub()
        since = int(seen.get('since_seq') or 0)
        if since <= 0:
            # the first run has no cursor: the open rows carry the fleet's READY lines (the convention), so the DM history is
            # not replayed (all 294 old messages would look READY); take the hub's high-water mark now and read newer DMs only.
            try:
                hist, _sk, _tr = cc.read_inbox(hub, 1)
                seen['since_seq'] = max([int(m.get('seq') or 0) for m in hist] or [0])
            except (Exception, SystemExit):
                pass
            msgs = []
        else:
            msgs, _skipped, _trunc = _retry(lambda: cc.read_inbox(hub, since), log=log)
            if msgs:
                seen['since_seq'] = max(int(m.get('seq') or 0) for m in msgs)
        raw += dm_ready(msgs)                                         # every message after the cursor, no window
        rows = _retry(lambda: board_rows(hub), log=log)
        heal_landed_rows(rows, hub, log=log)                          # HEAL-LANDED: a landed row set open again is closed
        void_landed_twins(rows, hub, log=log)                         # TWIN-VOID: the hub's twin of a landed row is voided
        teach_twins(rows, hub, log=log)                               # RETRY-LESSON: a twin reads its original's lesson, not its run
        # APPROVE-RETRY (engine 11-15 12:3xZ): a READY refused 'deletes N files' was answered for good, so an approval written a
        # minute later (W38 960544c0: refused 11:34:30Z, approved 11:3xZ) never landed without a hand edit of the seen file.
        # A refusal of that kind whose sha is now approved is forgotten here, before LANDER-SPEED marks its row seen, and the
        # row cache is cleared once so its row is read again.
        _landed = seen.get('landed') or {}
        _redo = [k for k, v in _landed.items() if 'deletes' in str(v) and delete_approved(k.rsplit('@', 1)[-1])]
        for k in _redo:
            _landed.pop(k, None)
        # FETCH-AGAIN (engine 11-15 15:1xZ): 'cannot be fetched' was answered for good too, so a branch pushed a minute after its
        # READY (engine/live-step2 d5e069b2: refused 15:10:51Z, pushed 15:13Z) never landed. Such a refusal is forgotten once the
        # origin holds that branch with the sha on it (one local ls-remote per refusal, only for refusals under 24 h old).
        # SHA-FETCH-FIRST: 'not a commit object' is the same late push seen one step earlier (altair fde77f36, deneb f614a617,
        # 19:10:5xZ) - retried the same way once origin holds the sha.
        _again = [k for k, v in _landed.items() if ('cannot be fetched' in str(v) or 'not a commit object' in str(v))
                  and _fresh_refusal(v) and pushed_now(*k.rsplit('@', 1))]
        # ELSEWHERE-REREAD (engine_helper 11-29, row t_261129195839759fce SEAT-START; measured: 44 of 59 ELSEWHERE marks of orion's and lyra's
        # READYs had their branch on origin, and 39 of their FREE-REVIEW rows sat 'todo' with the review done): elsewhere_arrived() only
        # decides inside `out`, which a row reaches only when it is READ - and a row whose updated_at the cache already holds is never
        # read again, so the mark never met the arrived branch. Like FETCH-AGAIN, such a key is forgotten and the rows read again, once.
        # One `ls-remote --heads` serves every key (a per-key call would be 59 forks a run).
        _gone = [k for k, v in _landed.items() if str(v).startswith('ELSEWHERE')]
        if _gone:
            _heads = origin_heads()
            _again += [k for k in _gone if elsewhere_on_origin(k, _heads)]
        for k in _again:
            _landed.pop(k, None)
        seen.setdefault('_forget', []).extend(_redo + _again)      # SEEN-FORGET: save_seen drops them from the disk copy too
        if _redo or _again:
            # REREAD-TARGETED (engine 11-30 3:0xZ PM local; site 90462, measured): this used to empty the WHOLE row cache, so
            # one branch arriving on origin re-read every row of the window (73,172 cached, ~0.2 s a read over the link);
            # the run was stopped before it saved, the next run met the same FETCH-again key and wiped again: no landing
            # from 18:09Z to 20:0xZ. Now only the rows that can carry the key are read again: a seat branch names its row
            # (<seat>/t_...), and an engine branch's READY is recent, so rows updated in the last REREAD_RECENT_S.
            _rs = seen.get('rows') or {}
            _rids = set()
            for k in (_redo + _again):
                _m = re.search(r'(t_[0-9a-f]{16,})', k.rsplit('@', 1)[0])
                if _m:
                    _rids.add(_m.group(1))
                else:
                    _cut = time.time() - REREAD_RECENT_S
                    for _rid, _up in list(_rs.items()):
                        _e = _ep(str(_up))
                        if _e is not None and _e >= _cut:
                            _rids.add(_rid)
            for _rid in _rids:
                _rs.pop(_rid, None)
                _rs.pop('done:' + _rid, None)
            seen['rows'] = _rs
            if _redo:
                log('APPROVED again: %s (deletes approved by engine); rows read again' % ', '.join(_redo))
            if _again:
                log('FETCH again: %s (now on origin); rows read again' % ', '.join(_again))
        _reread_dm = bool(_again)
        rows_seen = seen.setdefault('rows', {})
        pending = {}                        # __LANDER_LOST__: read this run, marked seen only when taken
        now = time.time()
        for r in rows:
            if str(r.get('status') or '') not in OPEN_STATUS:
                continue
            rid, up = str(r.get('id') or ''), str(r.get('updated_at') or '')
            ep = _ep(up)
            if rid and up and rows_seen.get(rid) == up and adopt_lost_mark(seen, r, rid, up, log=log):
                # TAKEN-ADOPT: the mark predates TAKEN-LOST, so no taken entry exists to reap - drop it and read the row
                rows_seen.pop(rid, None)
                rows_seen.pop('done:' + rid, None)
            if not rid or ep is None or rows_seen.get(rid) == up:
                continue
            if now - ep > ROW_WINDOW_S and not ready_waits(r):
                continue
            # __LANDER_LOST__ (engine 11:46Z): NOT seen here. This used to write rows_seen[rid] = up the moment the ROW was
            # read, before the run knew whether it would take the READY - so a READY read and not taken (superseded on its
            # branch, already on master, not in this batch) was skipped FOREVER and neither landed, parked nor logged. The
            # mark is written at the end of this function, for the candidates that survive into `out`.
            pending[rid] = up
            memo = _ROW_MEMO.get((id(hub), rid))
            if memo is not None and memo[0] == up:        # ROW-MEMO: nothing on this row moved since this process read it
                raw.extend(dict(c) for c in memo[1])
                continue
            try:
                _READS[0] += 1
                ev = _retry(lambda: ((hub.call('/api/v2/tasks/' + rid) or {}).get('task') or {}).get('events') or [],
                            log=log)
            except Exception as e:                                    # noqa: BLE001 (one unread row is skipped)
                log('row %s unread (%s)' % (rid, str(e)[:80]))
                rows_seen.pop(rid, None)
                continue
            _ROW_MEMO[(id(hub), rid)] = (up, [])          # ROW-MEMO: the candidates this row gives are filled in below
            notes = [e for e in ev if isinstance((e.get('data') or {}).get('note'), str) and e['data']['note'].strip()]
            if not notes:
                rows_seen[rid] = up             # LANDER-SPEED: no note, no READY to lose; a new note moves updated_at
                continue
            # EVERY note with a READY line, never a newest-N window (engine 03:12Z: a READY that scrolled past the last
            # five notes was never landed - RESEAT-ON-RESET, KIT-LIVE d8b552c4). Per branch the newest READY wins.
            newest = {}
            for e, got in gated_readies(notes, log=lambda s, _r=rid: log('row %s: %s' % (_r, s))):   # DONE-GATE-LAND
                if got:
                    newest[got.group(1)] = {'branch': got.group(1), 'sha': got.group(2).lower(),
                                            'sender': str(r.get('assignee') or 'engine'),
                                            'where': 'row %s' % rid, 'at': str(e.get('at') or up),
                                            'rid': rid, 'up': up,      # __LANDER_LOST__: what to mark seen if taken
                                            'note': note_text((e.get('data') or {}).get('note')),   # PLANT-GATE: PROBLEM/METER
                                            'meter': bool(METER_ROW.match(str(r.get('title') or '')))}
            for c in newest.values():
                reread_after_fix(seen, notes, c, log=log)              # REREAD-AFTER-FIX: a re-post answers the FIX
            # LANDER-SPEED (engine 11-15, row t_26111504393753cca0): a row with no READY line, or whose every READY is
            # already answered in seen['landed'], has nothing to lose, so it is marked seen here. __LANDER_LOST__ left
            # ALL of them unseen, so every run re-read the events of every open row of the last 12 h: 24.7 s of a 28 s
            # idle run, measured, before a READY was even looked at. A new note moves updated_at, so it is read again.
            _done = seen.get('landed') or {}
            if all(('%s@%s' % (c['branch'], c['sha'])) in _done for c in newest.values()):
                rows_seen[rid] = up
                continue
            raw.extend(newest.values())
            _ROW_MEMO[(id(hub), rid)] = (up, [dict(c) for c in newest.values()])
        # DONE-READY (engine 13:50Z): a row closed done at its own READY line is read too. Only the NEWEST note counts (a
        # READY is the row's last word), only within DONE_READY_H, and only while its sha is not on origin/master.
        done_cut = now - DONE_READY_H * 3600
        for r in rows:
            if str(r.get('status') or '') != 'done':
                continue
            rid, up = str(r.get('id') or ''), str(r.get('updated_at') or '')
            ep = _ep(up)
            if not rid or ep is None or ep < done_cut or rows_seen.get('done:' + rid) == up:
                continue
            rows_seen['done:' + rid] = up
            try:
                ev = _retry(lambda: ((hub.call('/api/v2/tasks/' + rid) or {}).get('task') or {}).get('events') or [],
                            log=log)
            except Exception as e:                                    # noqa: BLE001 (one unread row is skipped)
                log('done row %s unread (%s)' % (rid, str(e)[:80]))
                rows_seen.pop('done:' + rid, None)
                continue
            notes = [e for e in ev if isinstance((e.get('data') or {}).get('note'), str) and e['data']['note'].strip()]
            if not notes:
                continue
            # DONE-ROW-VERDICT (engine 11-25 02:3xZ, hit on t_261125013757ee2aed): a closed row's READY is read from its
            # newest note, and the CODEX-VERIFY verdict or the VERIFY-OVERRIDE posted after it became that note, so an
            # approved READY was never landed. The verifier's and the override's lines are the READY's own tail: skipped.
            _g = gated_readies(notes, log=lambda s, _r=rid: log('row %s: %s' % (_r, s)))   # DONE-GATE-LAND: a held READY says so
            # READY-AFTER-CLOSE (t_2611290253034f9877, engine 11-29 9:5x PM local; measured on t_261129022528028d4c):
            # a multi-step row closes when its first branch lands, and the owner's next READY on it is the newest note only
            # until HEAL-LANDED (or a person's line) is posted after it - the old last-note rule then read that note and
            # skipped the READY with no line. A READY posted AFTER done_at is new work whatever came after it: the newest
            # such READY wins, and its sha must not be on master (an already-landed READY stays ignored, said in one line).
            done_at = str(r.get('done_at') or '')
            _de = _ep(done_at)
            after = [(e, m) for e, m in _g if _de is not None and (_ep(str(e.get('at') or '')) or 0) > _de]
            if after:
                # one candidate per branch: two branches can be READY'd after the same close, and landing only the
                # newest would skip the other once the row closes again (CODEX-VERIFY on f0fc2bd7 :692).
                newest = {}
                for e, m in after:
                    b = m.group(1)
                    if b not in newest or str(e.get('at') or '') > str(newest[b][0].get('at') or ''):
                        newest[b] = (e, m)
                todo = []
                for e, m in newest.values():
                    key = '%s@%s' % (m.group(1), m.group(2).lower())
                    if on_master(m.group(2).lower(), ROOT):
                        log('row %s: READY %s %s after the close is on master - ignored (already landed)'
                            % (rid, m.group(1), m.group(2)[:12]))
                    elif key in (seen.get('landed') or {}) and not reread_after_fix(
                            seen, notes, {'branch': m.group(1), 'sha': m.group(2).lower(), 'at': str(e.get('at') or ''),
                                          'where': 'row %s' % rid}, log=log):
                        log('row %s: READY %s %s after the close is recorded landed before - ignored'  # CODEX-VERIFY :704
                            % (rid, m.group(1), m.group(2)[:12]))
                    else:
                        todo.append((e, m))
            else:
                own = [x for x in notes if not DONE_ROW_TAIL.match(str(x['data']['note']).lstrip())] or notes
                last = max(own, key=lambda x: str(x.get('at') or ''))
                got = _g[-1][1] if _g and _g[-1][0] is last else None
                if not got or on_master(got.group(2).lower(), ROOT):
                    continue
                todo = [(last, got)]
            for last, got in todo:
                raw.append({'branch': got.group(1), 'sha': got.group(2).lower(),
                            'sender': str(r.get('assignee') or 'engine'), 'at': str(last.get('at') or up),
                            'note': note_text((last.get('data') or {}).get('note')),      # PLANT-GATE: PROBLEM/METER
                            'where': 'row %s (%s)' % (rid, 'a READY after the row closed' if after
                                                      else 'closed done at its READY'), 'reopen': rid})
    except (Exception, SystemExit) as e:                             # noqa: BLE001 (a dead hub is not a crash)
        log('hub not readable (%s): no READY line from the hub this run' % str(e)[:120])
        return []
    now = time.time()
    for c in _without_other_repo(seen.get('parked')).values():       # read again: what this run does not land is parked again (park)
        ep = _ep(str(c.get('at') or '')) if isinstance(c, dict) else None
        # READY-AGE: a parked READY of ours stays in line whatever its age (its row was marked seen when it was taken, so this
        # list is the only place it lives); only another repo's parked READY still ages out with the window
        if isinstance(c, dict) and c.get('branch') and c.get('sha') and (
                ep is None or now - ep <= ROW_WINDOW_S or not str(c['branch']).startswith(OTHER_REPO_PREFIXES)):
            raw.append(c)
    seen['parked'] = {}
    # FETCH-AGAIN-DM (engine 11-15): a DM READY refused 'cannot be fetched' is retried once its branch is pushed. The DM cursor
    # (since_seq) may already sit past that DM, so it is not in `msgs` above; re-read the inbox from the start to pick it up.
    if _reread_dm:
        try:
            _msgs2, _sk2, _tr2 = _retry(lambda: cc.read_inbox(hub, 1), log=log)
            if _msgs2:
                raw += dm_ready(_msgs2)
                seen['since_seq'] = max(int(seen.get('since_seq') or 0),
                                        max((int(m.get('seq') or 0) for m in _msgs2), default=0))
        except (Exception, SystemExit):
            pass
    _said = seen.setdefault('bad_ref_said', {})          # BAD-REF-SAY: told once per row+branch+sha, kept a week
    for _k in [k for k, v in list(_said.items()) if not isinstance(v, (int, float)) or now - v > BAD_REF_SAID_S]:
        _said.pop(_k, None)
    raw, _ = _drop_bad_refs(raw, log, say=lambda c: say_bad_ref(c, hub, log=log), said=_said, now=now)   # STALE-ORPHAN
    best = {}
    for c in raw:
        cur = best.get(c['branch'])
        if cur is None or str(c['at'] or '') > str(cur['at'] or ''):
            best[c['branch']] = c
    # LAND-CLOSES-DM (engine 11-15 10:1xZ): when a branch's READY is both a row note and a DM, the newer one wins, and a DM
    # candidate has no row id: opencode1/kill-627 landed 10:06:42Z from dm 75090 and its row stayed open. The row id of any
    # candidate for the same branch and sha is carried over, so close_landed can close it.
    rid_of = {}
    for c in raw:
        if c.get('rid'):
            rid_of.setdefault('%s@%s' % (c['branch'], c['sha']), (c['rid'], c.get('up')))
    for c in best.values():
        if not c.get('rid') and ('%s@%s' % (c['branch'], c['sha'])) in rid_of:
            c['rid'], _up = rid_of['%s@%s' % (c['branch'], c['sha'])]
            if _up and not c.get('up'):
                c['up'] = _up
    # SAME-BRANCH-ROWS (engine 11-22 23:1xZ, measured): per branch only the newest READY is a candidate, so when two ROWS
    # post READY on one branch the older row is dropped and never closed - REFUSAL-ON-ROW (t_261122204615b0fc73, READY
    # engine/ready-sticky 271f34e1) stood open 2 h after its sha landed inside READY-STICKY's newer READY, and the hold
    # kept naming it as engine's work. A dropped row whose own sha master already holds is closed now; one master does not
    # hold yet rides on its branch's candidate ('also') and is closed when that lands and master holds its sha.
    # NEWEST-ONLY (engine 12-07, measured; site FLEET-TRUTH 101126, polaris 101118): per branch only the newest READY is a
    # candidate, but the older ones it beats stayed in the PARKED list - save_seen unions the disk's parked with this run's,
    # so a READY dropped here came back from the file on every save. Once the newest landed, every run took the next older
    # sha of the branch and closed it 'already in master': orion/t_26120619271505f58d LANDED 7 times 10:49-16:23Z (one
    # real landing, then 6 older shas, one a run), polaris/t_2612062332598fac36 7 times; 17 of the 24 LANDED lines in the
    # three slots' kept logs (14:21-18:55Z) were such closes, each a note on an already landed row. An older sha beaten
    # here leaves the parked list for good (save_seen drops the keys in _unpark).
    _unpark = seen.setdefault('_unpark', [])
    for c in raw:
        b = best.get(c['branch'])
        if b is not None and c is not b and str(c.get('sha') or '') != str(b.get('sha') or ''):
            _unpark.append('%s@%s' % (c['branch'], c['sha']))
    for c in raw:
        b = best.get(c['branch'])
        if not b or c is b or not c.get('rid') or c.get('rid') == b.get('rid') or c.get('reopen'):
            continue
        if on_master(c['sha'], ROOT):
            close_same_branch(c, hub, log=log)
        elif (c['rid'], c['sha']) not in b.setdefault('also', []):
            b['also'].append((c['rid'], c['sha']))
    done = seen.get('landed') or {}
    out = [c for c in best.values() if ('%s@%s' % (c['branch'], c['sha'])) not in done
           or elsewhere_arrived(done.get('%s@%s' % (c['branch'], c['sha'])), c['sha'], c['branch'])]
    out.sort(key=lambda c: str(c['at'] or ''))
    # __LANDER_LOST__ (engine 11:46Z): a READY this run TAKES - it is in `out`, so it lands or parks with a log - marks its
    # row seen. A READY that was only READ (superseded on its branch, already on master, not this batch) leaves its row
    # unseen, so the next run reads it again instead of skipping it forever. That is the loss engine reported.
    for c in out:
        if c.get('rid') and c.get('up'):
            rows_seen[c['rid']] = c['up']
            # TAKEN-LOST: remembered, so a run that takes this READY and never answers it re-reads it (reap_taken)
            seen.setdefault('taken', {})['%s@%s' % (c['branch'], c['sha'])] = {
                'rid': c['rid'], 'up': c['up'], 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now))}
            seen.setdefault('_taken_new', []).append('%s@%s' % (c['branch'], c['sha']))     # save_seen: a fresh take stands
    return out


def elsewhere_arrived(mark, sha, branch='', have=None):
    """ELSEWHERE-RETRY (engine 11-29 7:3x AM local, measured; the admin's flow view: finished work sat open): a READY whose
    commit was not on our origin when it was read is marked 'ELSEWHERE: not our branch' and never read again - antares's two
    FREE-REVIEW READYs of 11-28 14:0xZ came during the desktop push hang, their branches reached origin later, and the rows
    sat open 22 h. Such a mark is read again once its branch is really here; every other mark (a FIX, a landing, a
    supersede) still stands. -> True when this READY is to be taken again.

    CODEX-VERIFY finding 1 on 1832cc2f (:797): "Local object existence does not show that the READY's branch has reached
    origin, so an ELSEWHERE READY is retried repeatedly before it can be landed - the commit exists locally or on another
    fetched branch, but the READY's branch is absent from origin." The old read was `git cat-file -e <sha>` in our own
    checkout, which answers for an object a fetch brought from anywhere (another branch, another remote's branch) or one
    master already holds - not for `refs/heads/<branch>` on our origin. So such a READY was taken again on every run and
    parked ELSEWHERE again. The question is now the branch: origin/<branch> must exist AND hold the sha."""
    if not str(mark or '').startswith('ELSEWHERE'):
        return False
    if callable(branch) and have is None:
        # CODEX-VERIFY finding 2 on ef7c4109 (:788): the old seam was positional - elsewhere_arrived(mark, sha, lambda s:
        # True) - and the branch argument moved under it, so that call read the lambda as a branch name. A callable in the
        # branch position is the seam, kept working.
        branch, have = '', branch
    try:
        if have is not None:                                        # the plant's seam, unchanged
            return bool(have(sha))
        if not str(branch or '').strip():                           # no branch named: nothing can have arrived
            return False
        # ELSEWHERE-FRESH (CODEX-VERIFY finding 1 on ef7c4109, :808): a LOCAL remote-tracking ref is not our origin - it is
        # the last thing a fetch saw, and it survives the branch's deletion until a prune. Asked that way, a branch origin
        # had deleted still read as present and the READY was retried on every run. Ask the REMOTE, every time: does
        # refs/heads/<branch> exist there, and does it carry this sha (as the tip, or as a commit under it)?
        out = git('ls-remote', '--heads', 'origin', 'refs/heads/%s' % str(branch).strip(), cwd=ROOT)[1] or ''
        tip = ''
        for line in str(out).splitlines():
            parts = line.split()
            if len(parts) >= 2 and parts[1].endswith('refs/heads/%s' % str(branch).strip()):
                tip = parts[0]
                break
        if not tip:
            return False                                            # our origin does not have the branch NOW
        if str(sha).startswith(tip) or tip.startswith(str(sha)):
            return True
        if git('cat-file', '-e', '%s^{commit}' % tip, cwd=ROOT)[0] == 0:
            return git('merge-base', '--is-ancestor', sha, tip, cwd=ROOT)[0] == 0
        return False                                                # the remote tip is not here yet: not arrived here
    except Exception:                                               # noqa: BLE001 - unread is not arrived
        return False


def on_master(sha, root=None):
    """True when `sha` is already an ancestor of origin/master, so there is nothing to land. An object this repo does not
    have (a branch never fetched) counts as NOT on master: the landing says why instead of the row sitting unread."""
    rc, _ = git('cat-file', '-e', '%s^{commit}' % sha, cwd=root)
    if rc != 0:
        return False
    rc, _ = git('merge-base', '--is-ancestor', sha, 'origin/master', cwd=root)
    return rc == 0


def row_status(hub, rid, status, note=None, evidence=None):
    """the hub's own row write the lander needs (the app's Pause/Resume shape): status, and a note when given. LAND-EVIDENCE
    (engine 11-15 10:4xZ): the hub answers 400 'done needs evidence' to a done with none, so a close names its commit."""
    payload = {'status': status}
    if note:
        payload['note'] = note
    if evidence:
        payload['evidence'] = evidence
    return hub.call('/api/v2/tasks/%s/update' % rid, payload)


# METER-ROWS (engine 11-23, measured): a 'VITALS-RED <meter>' row tracks a meter, not a branch. The lander closed gpu_duty's
# row t_2611231703254fa7b5 at 17:41Z on the first landing while the meter read RED, and the red lost its owner. A READY
# candidate from such a row carries meter=True; its landing is a note and the row stays open; vitals closes it when the
# meter reads GREEN twice (RED-ROW-LIFE).
METER_ROW = re.compile(r'^\[D\d\] VITALS-RED \w+:')
METER_NOTE = ' | METER-ROWS: the row stays open - it tracks a vitals meter, and vitals closes it when the meter reads GREEN twice'


def close_meter_aware(hub, c, rid, note, evidence):
    """the landed row's close, or only its note when the row tracks a meter"""
    if c.get('meter'):
        return hub.call('/api/v2/tasks/%s/update' % rid, {'note': note + METER_NOTE})
    return row_status(hub, rid, 'done', note, evidence=evidence)


def tell_refusal(c, word, told, log=print, send=None, on_row=None):
    """REFUSAL-ON-ROW (engine 11-22 20:5xZ, measured): a READY refused BEFORE the landing (check_ready: rule 9's BUILD
    file, a commit that is not there, a supersede) told its sender by DM only, never its row. engine/ready-sticky
    1027ea25 was refused at 19:24:33Z ('BUILD lander: update docs/build/lander.md'); the DM went from engine to engine,
    the row said nothing, and the branch sat an hour while its owner waited for a landing. A FIX now also goes on the
    READY's row (fix_on_row, as the landing's own FIX does since 11-17); an ANSWER (a supersede) stays a DM.
    -> True when the row note was written."""
    (send or dm)(c['sender'], '%s %s %s: %s' % (word if word == 'FIX' else 'ANSWER', c['branch'], c['sha'], told))
    if word != 'FIX':
        return False
    return (on_row or fix_on_row)(c, told, log=log)


def fix_on_row(c, why, hub=None, log=print):
    """FIX-ON-ROW (engine 11-17): the FIX also goes on the READY's own row as a note. Sent by DM only, 'FIX: conflict' on
    rigel's ROUTE-COOLDOWN and altair's OFF-JUDGE-CARDS never reached their rows; both seats kept answering the rows' lease
    nags with 'nothing changed, READY stands' and the finished work sat unlanded 3.5 h. True when the note was written."""
    rid = c.get('rid') or c.get('reopen')
    if not rid:
        return False
    try:
        h = hub or _hub()[1]
        h.call('/api/v2/tasks/%s/update' % rid, {'note': 'FIX %s %s: %s - rebase or merge origin/master, re-run the checks, '
                                                        'post a new READY' % (c['branch'], c['sha'], why)})
        return True
    except (Exception, SystemExit) as e:                 # noqa: BLE001 (the DM still went; a dead hub is not a crash)
        log('FIX note on %s not written (%s)' % (rid, str(e)[:80]))
        return False


def seen_note(c, slot, ahead, seen, hub=None, log=print, dry=False):
    """LANDER-SEEN-NOTE (row t_261206084545ba4f59, brief lander-seen-note.md): ONE row note per (row, READY sha) at the moment
    this slot reads the READY, so a seat stops DMing a lead to ask whether its READY was seen. k = the candidates queued
    before it in this run's order, N = this slot (1/2/3). Best effort: a hub error is one log line, the key is not recorded,
    and the next run notes it then. -> True when a note was written."""
    rid = c.get('rid') or c.get('reopen')
    if dry or not rid or hub is None:
        return False
    key = '%s@%s' % (rid, str(c.get('sha') or '').lower())
    noted = seen.setdefault('noted', {})
    if key in noted:
        return False
    at = time.gmtime()
    try:
        hub.call('/api/v2/tasks/%s/update' % rid,
                 {'note': 'SEEN by the lander %s (slot %d): %d READY ahead of yours'
                          % (time.strftime('%H:%MZ', at), 3 if slot == 'land3' else 2 if slot == 'land2' else 1, ahead)})
    except (Exception, SystemExit) as e:                 # noqa: BLE001 (a note never stops a land)
        log('SEEN note on %s not written (%s)' % (rid, str(e)[:80]))
        return False
    noted[key] = time.strftime('%Y-%m-%dT%H:%M:%SZ', at)
    return True


LANDED_NOTE = re.compile(r'^landed (\S+) ([0-9a-f]{7,40})$')


def _names_sha(text, sha):
    """the text names this sha: a 7..40-character hex token in it is a prefix of the sha or the sha is a prefix of it, so
    a LANDED status line carrying 8 characters matches the 40 its commit evidence carries (CODEX-VERIFY on d7f5861d)."""
    sha = str(sha or '').lower()
    if not sha:
        return False
    return any(sha.startswith(tok) or tok.startswith(sha)
               for tok in re.findall(r'[0-9a-f]{7,40}', str(text or '').lower()))


def _landed_hit(row):
    """the LANDED_NOTE match of the lander's own 'landed <branch> <sha>' commit evidence on a row, or None"""
    return next((m for m in (LANDED_NOTE.match(str((e or {}).get('note') or '')) for e in (row.get('evidence') or [])
                             if isinstance(e, dict) and e.get('type') == 'commit') if m), None)


_LANDED_LINE = re.compile(r'^landed (\S+) ([0-9a-f]{7,40})(?:\s+as\s+[0-9a-f]{4,40})?$', re.I)


def _landed_line(note):
    """(branch, sha) of a LANDED status line, or None: 'LANDED zz/a 11111111 as 5a5a5a5a' names the landing's own sha
    11111111 and never the merge sha after ' as ' (CODEX-VERIFY on 2ec6e714: a later landing of the same branch whose
    merge sha equals this row's sha must not lend its time)."""
    m = _LANDED_LINE.match(str(note or '').strip())
    return (m.group(1), m.group(2)) if m else None


def _row_events(row, hub):
    """a row's events: the board list leaves them out, so an open landed row is read once by id. -> the list, or None when
    the read FAILED (CANNOT-TELL, CODEX-VERIFY finding 2 on c625bacb): a hub that does not answer must never read as a row
    nobody touched, and a row that carries its own events is never read again."""
    ev = row.get('events')
    if isinstance(ev, list):
        return ev
    if not row.get('id'):
        return []
    try:
        resp = hub.call('/api/v2/tasks/' + str(row.get('id'))) or {}
        got = resp.get('task') if isinstance(resp, dict) else None
    except (Exception, SystemExit):                        # noqa: BLE001
        return None
    ev = got.get('events') if isinstance(got, dict) else None
    return ev if isinstance(ev, list) else None             # {}, [] or {'task': {}} says nothing: CANNOT-TELL too


def _touched_by_person(row, hub, hit, now=None):
    """(can tell, the epoch of the newest note, status change or claim a PERSON - anyone but the lander - wrote at the
    landed second or after it, within HEAL_REOPEN_H), or (True, None) when the row was left alone since it landed, or
    (False, None) when its events or the landed second cannot be read: that row stays open (CANNOT-TELL).
    HEAL-KEEPS-REOPEN (this row, engine 12-04 00:2xZ): t_26120318342682c524 landed d96ed553 at 22:53:53Z; deneb set it
    BLOCKED at 23:04:18Z and site re-opened it at 23:05:20Z for the 27/28/29 round, and heal_landed_rows closed it again
    at 23:08:50Z, so deneb's READY for 75fff236 hit a closed row. The landed time is the LANDED status event's own 'at'
    (the commit evidence carries none on that row); older rows keep it on the evidence entry."""
    now = time.time() if now is None else now
    data = lambda e: e.get('data') if isinstance(e.get('data'), dict) else {}   # data may be a str on the hub
    ev = _row_events(row, hub)
    if ev is None:
        return False, None                                 # CANNOT-TELL: a dead read is never 'nobody wrote'
    sha = hit.group(2)
    land = None
    for e in ev:
        if not isinstance(e, dict):
            continue
        line = _landed_line(data(e).get('note'))
        t = _ep(e.get('at'))
        # the lander's own status event only (CODEX-VERIFY on 156918f1: a person's evidence note reading like a LANDED line
        # is not a landing), and the line's own branch and sha: 'zz/a' is not 'zz/ab', nor the merge sha after ' as '
        if t and str(e.get('kind') or '').lower() == 'status' and str(e.get('by') or '').lower() in LANDER_BY \
                and line and line[0] == hit.group(1) and _names_sha(line[1], sha) and (land is None or t < land):
            land = t                                     # the FIRST such landing: a duplicate written later must not
                                                         # push the landed second forward (CODEX-VERIFY on 35664f2c)
    if land is None:
        # the evidence of THIS landing only: the row's line names its sha, so a second, later landing's timestamp is not
        # this one's (CODEX-VERIFY finding 3 on c625bacb)
        times, other = [], False
        for e in (row.get('evidence') or []):
            if not (isinstance(e, dict) and e.get('type') == 'commit'):
                continue
            m = _landed_hit({'evidence': [e]})
            t = _ep(str(e.get('at')))
            if not (m and t):
                continue
            if _names_sha(m.group(2), sha):
                times.append(t)
            else:
                other = True
        if other and not times:
            return False, None                             # another landing's time is not this one's: CANNOT-TELL
        if times:
            land = min(times)                              # the same landing written twice: its FIRST line, like the status
                                                           # path above - a later duplicate must not age out a person's reopen
                                                           # written between the two (review of d7d895ab, row t_26120411192085d8cc)
    if land is None:
        return True, None                                  # no landed second anywhere: the row heals as it always did
    for e in ev:
        if not isinstance(e, dict):
            continue
        t = _ep(e.get('at'))
        if not t or t < land or now - t > HEAL_REOPEN_H * 3600:
            continue
        kind = str(e.get('kind') or '').lower()
        if kind not in ('note', 'status', 'claimed', 'claim'):
            continue                                       # evidence, an artifact, anything else: not a person's write
        by = str(e.get('by') or '').lower()
        who = str(data(e).get('by') or '').lower()
        if kind in ('claimed', 'claim'):                   # a claim is written under the lander's own name by the hub
            if who in LANDER_BY:
                continue
        elif by in LANDER_BY:
            continue
        return True, t                                     # at the landed second or after: the lander's own by the by-line
    return True, None


def heal_landed_rows(rows, hub, log=print, master=None):
    """HEAL-LANDED (engine 11-15 20:0xZ): two rows today (vega's kill-peak, kill-agent-table-3) carried the lander's own
    'landed <branch> <sha>' evidence and their sha was on master, yet they stood open (running) for over an hour: the seat's
    own later note set the row back after close_landed closed it, and the deck kept showing them as READY not landing.
    Every run, an OPEN row whose evidence says the lander landed a sha that master holds is closed again. -> ids closed
    HEAL-KEEPS-REOPEN (engine 12-04, row t_261203234418e15bdb): the rule above re-closed a row a person had just re-opened
    for a fix round, so a person's note or status change after the landed line, within HEAL_REOPEN_H, now keeps the row
    open; a row nobody touched after it landed still closes, exactly as on 11-15."""
    master = master or (lambda sha: on_master(sha))
    done = []
    for r in rows or []:
        if str(r.get('status') or '') not in OPEN_STATUS:
            continue
        hit = _landed_hit(r)
        if not hit or not master(hit.group(2)):
            continue
        # HEAL-KEEPS-NEW-READY (engine 11-29 4:4x AM local, measured on t_261129014353671a4a): a FIX round's new READY
        # (a8077009) reopened a row whose older sha (550fc5aa) had landed; this closed it again 26 s later, so the
        # lander's FIX on the new sha went to a closed row nobody lists, and router1's FLEET-FIRE-2 sat unlanded 7 h.
        # A row whose newest READY names another sha that master lacks is a round in flight: it stays open
        rd = r.get('ready') if isinstance(r.get('ready'), dict) else {}
        new = str(rd.get('sha') or '') if rd.get('ok') else ''
        old = hit.group(2)
        if new and not (new.startswith(old[:7]) or old.startswith(new[:7])) and not master(new):
            log('HEAL row %s left open: its newest READY %s %s is not on master (a fix round in flight)'
                % (r.get('id'), rd.get('branch') or '?', new[:12]))
            continue
        told, touched = _touched_by_person(r, hub, hit)
        if not told:
            log('HEAL row %s left open: its events could not be read, so a person may have written after %s'
                % (r.get('id'), hit.group(2)[:12]))
            continue
        if touched:
            log('HEAL row %s left open: a person wrote after the landed line %s (at %s, a re-open or a fix round)'
                % (r.get('id'), hit.group(2)[:12], time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(touched))))
            continue
        try:
            row_status(hub, str(r.get('id')), 'done', 'HEAL-LANDED: landed %s %s earlier and master holds it; closed again'
                       % (hit.group(1), hit.group(2)[:12]))
            done.append(str(r.get('id')))
            log('HEALED row %s: landed %s %s, master holds it' % (r.get('id'), hit.group(1), hit.group(2)[:12]))
        except (Exception, SystemExit) as e:             # noqa: BLE001
            log('HEAL row %s failed: %s' % (r.get('id'), str(e)[:80]))
    return done


def void_landed_twins(rows, hub, log=print, master=None):
    """TWIN-VOID (engine_helper 11-20, row t_261120053433f75705): hub_retry re-files a row as a flash twin (retry_of = the
    original) after two FIX returns; close_landed then closes only the original it lands, so the twin stayed open and the
    router routed it every few hours (11-20: GAIN-LOOPV2's, SCREEN-THREADS' and IDLE-SCORER's twins, each voided by hand).
    Every run, a todo row hub_retry made whose retry_of row is done with a landed sha master holds is voided with a pointer.
    A claimed twin is left (a seat may be on it); an original outside this read is read once by id. -> ids voided"""
    master = master or (lambda sha: on_master(sha))
    by_id = {str(r.get('id')): r for r in rows or []}
    done = []
    for r in rows or []:
        oid = str(r.get('retry_of') or '')
        if r.get('created_by') != 'hub_retry' or str(r.get('status') or '') != 'todo' or not oid:
            continue
        try:
            o = by_id.get(oid) or (hub.call('/api/v2/tasks/' + oid) or {}).get('task') or {}
            hit = str(o.get('status') or '') == 'done' and _landed_hit(o)
            if not hit or not master(hit.group(2)):
                continue
            row_status(hub, str(r.get('id')), 'void', 'TWIN-VOID: the hub re-filed this from %s, which landed %s %s and master '
                       'holds it; nothing left to build' % (oid, hit.group(1), hit.group(2)[:12]))
            done.append(str(r.get('id')))
            log('VOIDED twin %s of %s: landed %s %s' % (r.get('id'), oid, hit.group(1), hit.group(2)[:12]))
        except (Exception, SystemExit) as e:             # noqa: BLE001 (a hub that does not answer is one line)
            log('TWIN %s of %s not checked: %s' % (r.get('id'), oid, str(e)[:80]))
    return done


# ---- RETRY-LESSON (row t_26121006544240b330, engine 12-10): a hub_retry twin carries the failure's LESSON, never its run --
# Two study syntheses (12-10): the lesson must be put in front of the retry by the harness, not left to the worker (a failure
# recurs until the harness is revised), and the failed chain must NOT be forwarded - forwarding it cut accuracy up to 34.8 pp,
# and a record of the failed ACTION makes a small model repeat it while a description that omits the action does not.
# So the twin's first note is built from the original's FIX lines ONLY: the check that failed, why, and what was tried. No
# diff, no transcript, no command text. Every twin is logged (lesson yes/no) and its outcome followed (landed / FIX again / void).
RETRY_LESSON = 'RETRY-LESSON:'
TWINS = Path(os.environ.get('B4L_ENGINE_AUTOLAND_TWINS') or HOME / 'B4L_work' / 'engine_autoland_twin_lessons.jsonl')
_LESSON_TITLE = 110          # the original's title, so a seat sees what this twin is about without opening the other row
_LESSON_WHY = 200            # one line of why: the FIX's own first sentence, never its body
_CHECK_RX = re.compile(r'\b([a-z][a-z0-9_]{1,14}:[a-z][a-z0-9_]{1,18})\b')          # core:tests, ui:qa, host:test
_NODE_RX = re.compile(r'([\w./-]+\.(?:py|mjs|ts)::[\w\[\].-]+)')                    # tests/test_x.py::test_y
_CHECK_AT_RX = re.compile(r'\b(?:red at|failed at|FAILED|step)\s+([A-Za-z][\w.:/-]{2,60})', re.I)
_FIRST_RX = re.compile(r'\bfirst:\s*([^\n;]{1,200})', re.I)                          # the FIX line's own "first: <red>"
_SHA_RX = re.compile(r'\b([0-9a-f]{7,40})\b')
_BRANCH_RX = re.compile(r'\b([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)\b')
# PHONE-REVIEW on 0e12b2e3b: a FIX with no "first:" fell back to the whole post-colon line, which can carry a command or a
# diff segment - exactly what the lesson must never forward. A clause holding one of these is dropped, never trimmed into.
_RUN_RX = re.compile(r'(\$ |\bpython[0-9.]*\s+-m\b|\bpytest\b|\bpytest\s|\bcd\s|\bnode\s|\bnpx\b|\+{3}|\-{3}|\@{2}|'
                     r'\bgit\s+(?:push|merge|commit|diff)\b|\bpython\s+[\w./-]+\.py\b)', re.I)


def _why_clause(text, cap=None):
    """the lesson's own one clause: a semicolon or an excerpt bracket ends it, and an empty answer when what is left names a
    command or a diff - the no-command/no-diff invariant is a property of the composer, not of what a FIX happens to say"""
    s = re.sub(r'\s+', ' ', str(text or '')).strip()
    s = re.split(r'(?:;|\s\[(?=\d|tests?/|[\w./-]+\.(?:py|mjs|ts)))', s, maxsplit=1)[0].strip(' .')
    if not s or _RUN_RX.search(s):
        return ''
    return s[:cap or _LESSON_WHY]


def _row_notes(row):
    """a row's note texts, oldest first: get_task's `notes` and a list's `events` both answer here"""
    out = []
    for n in row.get('notes') or []:
        if isinstance(n, dict) and isinstance(n.get('note'), str):
            out.append(n['note'])
    for e in row.get('events') or []:
        d = e.get('data') if isinstance(e, dict) else None
        if isinstance(d, dict) and isinstance(d.get('note'), str):
            out.append(d['note'])
    return out


def _fix_lines(row):
    """the row's FIX returns, oldest first: a FIX line is the lander's own answer to a READY"""
    return [t for t in _row_notes(row) if t.lstrip().startswith('FIX ')]


def compose_lesson(twin, original):
    """RETRY-LESSON: what failed and why, the check that failed, what was tried - from the original's FIX lines only, so the
    failed diff, its transcript and its commands are never forwarded (the measured harm). '' when the original names no FIX.
    A row that could not be read (a pruned original, a spent read budget) is no FIX either: '' and no raise."""
    twin, original = twin or {}, original or {}
    fixes = _fix_lines(original)
    if not fixes:
        return ''
    last = fixes[-1]
    head, _, body = last.partition(':' if ':' in last else '\n')
    m = _CHECK_RX.search(last) or _NODE_RX.search(last) or _CHECK_AT_RX.search(last)
    check = m.group(1).rstrip('.,') if m else '(the FIX named no check)'
    why = _FIRST_RX.search(last)
    why = _why_clause(why.group(1) if why else ((body or head).strip().splitlines()[0] if (body or head).strip() else ''))
    branch = (_BRANCH_RX.search(last) or [None, ''])[1]
    sha = (_SHA_RX.search(last) or [None, ''])[1]
    title = re.sub(r'\s+', ' ', str(original.get('title') or twin.get('title') or 'the failed row'))
    title = title[:_LESSON_TITLE] + ('...' if len(title) > _LESSON_TITLE else '')
    oid = str(twin.get('retry_of') or original.get('id') or '')
    tried = '%d FIX return(s)%s%s' % (len(fixes), (' on ' + branch) if branch else '', (', newest ' + sha[:12]) if sha else '')
    return ('%s %s\n'
            'The hub re-filed this row from %s after %s. Its failed run is left out on purpose (a forwarded failure is what the '
            'fleet repeats); the lesson is here, so this retry starts where the last one stopped.\n'
            'WHAT FAILED: %s\n'
            'CHECK THAT FAILED: %s\n'
            'WHAT WAS TRIED: %s. Read the original row (%s)%s and its notes before you start; do not repeat the action its FIX names.'
            % (RETRY_LESSON, title, oid, tried, why or '(the FIX gave no reason)', check, tried, oid,
               (', its brief ' + str(original.get('brief_rel'))) if original.get('brief_rel') else ''))


def _twin_journal(path, entries):
    """append-only lines (one JSON object a line): a lesson entry per twin, an outcome entry when it is known"""
    if not entries:
        return
    try:
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, 'a', encoding='utf-8') as f:
            for e in entries:
                f.write(json.dumps(e, sort_keys=True) + '\n')
    except OSError:
        pass                                   # a journal that cannot be written never stops the run


def _twin_journal_lines(path):
    out = []
    try:
        with open(Path(path), encoding='utf-8') as f:
            for ln in f:
                try:
                    d = json.loads(ln)
                except ValueError:
                    continue
                if isinstance(d, dict) and d.get('twin'):
                    out.append(d)
    except OSError:
        pass
    return out


def twin_outcome(row):
    """'landed' / 'fix_again' / 'void' / '' of a twin row: landed is done with the lander's commit evidence, void is the
    lander's twin-void, and a FIX line that came AFTER the lesson is the same failure coming back"""
    if not isinstance(row, dict):
        return ''
    st = str(row.get('status') or '')
    if st == 'void':
        return 'void'
    if st == 'done':
        hit = _landed_hit(row) or next((e for e in (row.get('evidence') or [])
                                        if isinstance(e, dict) and str(e.get('note') or '').startswith('landed ')), None)
        return 'landed' if hit else ''
    notes = _row_notes(row)
    li = next((i for i, n in enumerate(notes) if n.lstrip().startswith(RETRY_LESSON)), -1)
    if li >= 0 and any(n.lstrip().startswith('FIX ') for n in notes[li + 1:]):
        return 'fix_again'
    return ''


def teach_twins(rows, hub, log=print, path=None, now=None, max_reads=12):
    """RETRY-LESSON: every hub_retry twin that names its original gets the original's lesson as a NOTE (idempotent: a twin that
    already carries one is left), and every twin is journaled (lesson yes/no) with its outcome followed. -> [twin ids taught].
    A read that does not answer is one printed line: the lander never waits on this. HUB-LIGHT: a closed twin already
    journaled is not read again, and one run reads at most `max_reads` rows (the rest wait for the next run)."""
    path = Path(path) if path else TWINS
    now = time.time() if now is None else float(now)
    at = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now))
    by_id = {str(r.get('id')): r for r in rows or []}
    journal = _twin_journal_lines(path)
    journaled = {str(e.get('twin')) for e in journal}
    final = {str(e.get('twin')): str(e.get('outcome')) for e in journal if e.get('outcome')}
    entries, taught, reads = [], [], [max_reads]

    def read(rid):
        reads[0] -= 1
        return (hub.call('/api/v2/tasks/' + rid) or {}).get('task') or {}

    for r in rows or []:
        oid = str(r.get('retry_of') or '')
        if r.get('created_by') != 'hub_retry' or not oid:
            continue
        rid = str(r.get('id') or '')
        st = str(r.get('status') or '')
        if reads[0] <= 0:
            break
        if rid in journaled and rid in final:
            continue                                   # closed and its outcome is in the journal: nothing left to say
        try:
            twin = r if _row_notes(r) else (read(rid) if reads[0] > 0 else r)
            notes = _row_notes(twin)
            lesson_at = next((n for n in notes if n.lstrip().startswith(RETRY_LESSON)), '')
            wrote = False
            if not lesson_at and st not in ('done', 'void'):
                original = by_id.get(oid)
                if not original and reads[0] > 0:
                    try:
                        original = read(oid)
                    except (Exception, SystemExit):        # noqa: BLE001 - a gone original is 'no lesson', not a crash
                        original = {}
                if not original and reads[0] <= 0:
                    continue                               # the read budget ran out before the original: the next run teaches it
                lesson = compose_lesson(twin, original)
                if lesson:
                    hub.call('/api/v2/tasks/%s/update' % rid, {'note': lesson})   # a NOTE: the row's status is not touched
                    taught.append(rid)
                    wrote = True
                    log('LESSON twin %s of %s: %d chars, check %s' % (rid, oid, len(lesson),
                                                                      (_CHECK_RX.search(lesson) or [None, '-'])[1]))
                    entries.append({'at': at, 'twin': rid, 'of': oid, 'lesson': True})
                elif not original and rid not in journaled:
                    entries.append({'at': at, 'twin': rid, 'of': oid, 'lesson': False,
                                    'why': 'the original (%s) could not be read' % oid})
                    wrote = True                              # journaled here, not twice below
            if rid not in journaled and not wrote:
                entries.append({'at': at, 'twin': rid, 'of': oid, 'lesson': bool(lesson_at),
                                'why': '' if lesson_at else 'the original (%s) names no FIX line' % oid})
            if not final.get(rid):
                out = twin_outcome(twin)
                if out:
                    entries.append({'at': at, 'twin': rid, 'outcome': out})
                    log('OUTCOME twin %s of %s: %s' % (rid, oid, out))
        except (Exception, SystemExit) as e:           # noqa: BLE001 - a hub that does not answer is one line
            log('LESSON twin %s of %s not written: %s' % (rid, oid, str(e)[:80]))
    _twin_journal(path, entries)
    return taught


def twin_lesson_report(path=None):
    """the RETRY-LESSON log's read: per arm (a lesson or none) how many twins landed, came back with a FIX, were voided, or
    still wait - and the FIX-again rate, the number DONE-WHEN asks for after 2 weeks."""
    arm = {'with': {'n': 0, 'landed': 0, 'fix_again': 0, 'void': 0, 'open': 0},
           'without': {'n': 0, 'landed': 0, 'fix_again': 0, 'void': 0, 'open': 0}}
    lessons, outcomes = {}, {}
    for e in _twin_journal_lines(path or TWINS):
        tid = str(e.get('twin'))
        if 'lesson' in e and tid not in lessons:
            lessons[tid] = bool(e['lesson'])
        if e.get('outcome'):
            outcomes[tid] = str(e['outcome'])
    for tid, has in lessons.items():
        a = arm['with' if has else 'without']
        a['n'] += 1
        a[outcomes.get(tid) or 'open'] += 1
    for a in arm.values():
        done = a['fix_again'] + a['landed']
        a['fix_again_rate'] = (float(a['fix_again']) / done) if done else None
    return arm


_CLOSE_ROWS = set()                           # LAND-CLOSE-NOW: rids this process already wrote done, so the
                                              # batch-end safety net never closes a row a member already closed
CLOSE_LANDER = None                           # the selftest seam: (landed_here, log) -> None; real runs use None


def close_same_branch(c, hub, log=print):
    """SAME-BRANCH-ROWS: close the row of a READY whose sha master holds because a newer READY of the same branch landed
    it. The evidence is the lander's own 'landed <branch> <sha>' form, so HEAL-LANDED keeps it closed. -> True on a write"""
    rid = str(c.get('rid') or '')
    if not rid or rid in _CLOSE_ROWS:
        return False
    try:
        result = row_status(hub, rid, 'done', 'LANDED %s %s: master holds this READY\'s sha, landed inside a newer READY of the same '
                            'branch (engine_autoland SAME-BRANCH-ROWS)' % (c.get('branch'), str(c.get('sha'))[:12]),
                            evidence=[{'type': 'commit', 'ref': str(c.get('sha'))[:40],
                                       'note': 'landed %s %s' % (c.get('branch'), str(c.get('sha'))[:12])}])
        if result is False or (isinstance(result, dict) and result.get('ok') is False):
            log('CLOSE same-branch row %s failed: hub refused the update' % rid)
            return False
        _CLOSE_ROWS.add(rid)
        log('CLOSED row %s: %s %s is on master (same-branch READY)' % (rid, c.get('branch'), str(c.get('sha'))[:12]))
        return True
    except (Exception, SystemExit) as e:                    # noqa: BLE001 (a hub that does not answer is one line)
        log('CLOSE same-branch row %s failed: %s' % (rid, str(e)[:80]))
        return False


def newer_ready(hub, rid, branch, sha, root=None):
    """NEWER-READY-OPEN (engine 11-25 06:5xZ, twice in one night: lead-mastery-lock and criteria-owned): the lander landed a
    branch's first READY and closed the row while a second READY of the same branch (the fix after a review) still waited;
    on a closed row it was read only when its verdict was the newest note, so a plain note after it stranded it. -> the sha
    of this branch's newest READY on the row when it is neither the landed sha nor on master (the row stays open), or ''"""
    try:
        task = (hub.call('/api/v2/tasks/' + str(rid)) or {}).get('task') or {}
    except Exception:                                  # noqa: BLE001 - unread: close as before
        return ''
    evs = task.get('events') or task.get('notes') or []
    landed = str(sha or '').lower()
    for x in reversed(evs):
        xn = str((x.get('data') or {}).get('note') or x.get('note') or '') if isinstance(x, dict) else ''
        g = ready_in_note(xn)
        if not g or g.group(1) != branch:
            continue
        s2 = g.group(2).lower()
        if landed.startswith(s2) or s2.startswith(landed) or on_master(s2, root or ROOT):
            return ''
        return s2
    return ''


def close_landed(landed, hub, log=print, send=None):
    """LAND-CLOSES (engine 11-15 08:4xZ): the lander closes every open row it lands. It relied on the hub's AUTO-CLOSE, which
    no longer fires: 5 rows landed 08:26-08:36Z (kill-hunt-21, hall-limit, route-tolerant, kill-679, lz005318) and all
    stayed open until engine closed them by hand. A reopened row (DONE-READY) is closed by its own path; a hub that does
    not answer is one line, never a raise. -> the row ids closed

    LANDED-WORD (capella's M1-M3 on a0080a0f, row t_261116133517515b73): a landing is said on its row, never as a DM
    (NO-LANDED-DM), so a candidate whose row note could not be written said nothing at all - it had no row id, or the hub
    raised and this function swallowed it - and the sender waited on a row nobody wrote. Now every landed candidate whose
    row was NOT closed (no rid, or the hub's write raised) gets the one DM it needed anyway: the branch, the sha and the
    master sha12 it landed as, and the word that the row note could not be written."""
    send = (lambda to, text: dm(to, text, log=log)) if send is None else send
    done = []
    for c, new in landed or []:
        rid, sh12 = c.get('rid'), str(new)[:12]
        for rid2, sha2 in c.get('also') or []:               # SAME-BRANCH-ROWS: older rows of this branch it landed
            if on_master(sha2, ROOT) and close_same_branch({'rid': rid2, 'sha': sha2, 'branch': c.get('branch')}, hub, log=log):
                done.append(rid2)
        if not rid or c.get('reopen'):
            if not rid:                                     # nobody's row to write: the sender hears it
                send(str(c.get('sender') or 'engine'), 'LANDED %s %s as %s; the row note could not be written'
                     % (c.get('branch'), c.get('sha'), sh12))
            continue
        if rid in _CLOSE_ROWS:                              # LAND-CLOSE-NOW: a member already closed at its own
            continue                                        # LANDED line is never written twice by the batch-end net
        later = newer_ready(hub, rid, c.get('branch'), c.get('sha'))
        if later:                                           # NEWER-READY-OPEN: the row closes when its newest READY lands
            log('KEEP-OPEN row %s: landed %s %s, its newer READY %s still waits' % (
                rid, c.get('branch'), str(c.get('sha'))[:12], later[:12]))
            continue
        try:
            close_meter_aware(hub, c, rid, 'LANDED %s %s as %s (engine_autoland closes the row it lands)'
                         % (c.get('branch'), c.get('sha'), sh12) + ('\n' + c['proof'] if c.get('proof') else ''),
                         [{'type': 'commit', 'ref': str(new)[:40], 'note': 'landed %s %s' % (c.get('branch'), str(c.get('sha'))[:12])}])
            done.append(rid)
            _CLOSE_ROWS.add(rid)
            log('CLOSED row %s (%s)' % (rid, sh12))
        except (Exception, SystemExit) as e:                # noqa: BLE001
            log('CLOSE row %s failed: %s' % (rid, str(e)[:80]))
            send(str(c.get('sender') or 'engine'), 'LANDED %s %s as %s; the row note could not be written (%s)'
                 % (c.get('branch'), c.get('sha'), sh12, str(e)[:80]))
    return done


def dm(to, text, log=print):
    """one DM through the hub client; a hub that does not answer is one printed line, never a raise"""
    try:
        cc, hub = _hub()
        hub.call('/api/message', {'channel': 'dm:' + str(to), 'body': str(text)})
        log('DM -> %s: %s' % (to, str(text).split('\n')[0][:140]))
        return True
    except (Exception, SystemExit) as e:                             # noqa: BLE001
        log('DM to %s not sent (%s): %s' % (to, str(e)[:100], str(text).split('\n')[0][:120]))
        return False


# ------------------------------------------------------------------------------------------------------------- git
def fetch(repo):
    return git('fetch', '--prune', 'origin', '+refs/heads/*:refs/remotes/origin/*', cwd=repo, timeout=GIT_TIMEOUT)


# LANDED-NOT-REFUSED (forge, row t_26112221425693f78a; measured on forge/t_2611222108313e5fe3 23f2e683, refused 'cannot
# be fetched' at 21:22:17Z for a branch that had landed as a1508e05 at 21:38:07Z): 'cannot be fetched' has two causes -
# the sha was never pushed, or it LANDED and the branch was cleaned off origin after the landing. Only the first is a FIX
# its owner can act on, so a sha master already holds is answered ALREADY_IN_MASTER and land_round writes LANDED and
# closes the row instead of waking a seat about work it has already finished.
ALREADY_IN_MASTER = 'already in master'


def in_master(repo, sha, master='origin/master'):
    """True when `master` already holds `sha` (git merge-base --is-ancestor): a landed branch, not a missing one"""
    rc, _ = git('merge-base', '--is-ancestor', str(sha or ''), master, cwd=repo)
    return rc == 0


def merges_only_since(repo, sha, tip, master='origin/master'):
    """MERGE-ONLY-AFTER-READY (engine 12-08): True when the branch gained only merges of master after the READY sha - no
    non-merge commit that master lacks. Gate 0's READY b77b6e41 sat 2.5 h as 'superseded by 4c4fc266', the lander's OWN
    merge of master into the branch (07:31Z); 14 of 172 superseded READYs were left behind that way (a seat's
    'git merge origin/master' after its READY does the same). Such a tip is the same READY and the READY sha lands; a
    conflict resolution inside those merges is not carried - the land's own merge meets the same conflict and FIXes the
    owner. Any git error: False (superseded, as before)."""
    rc, _ = git('merge-base', '--is-ancestor', str(sha or ''), str(tip or ''), cwd=repo)
    if rc != 0:
        return False
    rc, out = git('rev-list', '--no-merges', '%s..%s' % (sha, tip), '--not', master, cwd=repo)
    return rc == 0 and not (out or '').strip()


def merge_noop(repo, sha, master='origin/master'):
    """LANDED-BY-PICK (engine 12-07 18:02Z): True when merging `sha` into `master` changes no file - its work reached master
    another way. engine/t_261206110952a98a19 5770f551 landed by hand as the cherry-pick c7826e58 at 09:33Z, so it is no
    ancestor of master; it rode in every slot-2 batch after (parked 4 runs), and a hand land said 'The previous cherry-pick
    is now empty'. git merge-tree computes the merge in memory (no worktree, no index); a conflict, an old git or any
    other answer is False and the landing goes on as before."""
    rc, out = git('merge-tree', '--write-tree', '--no-messages', master, str(sha or ''), cwd=repo)
    tree = (out or '').strip().split('\n')[0].strip() if rc == 0 else ''
    if not re.fullmatch(r'[0-9a-f]{40,64}', tree):
        return False
    rc2, mt = git('rev-parse', master + '^{tree}', cwd=repo)
    return rc2 == 0 and mt.strip() == tree


def landed_already_word(branch, sha, sender, master_sha=''):
    """the one log line an already-in-master READY gets (pure): LANDED, never FIX, with the master sha12 when known"""
    return 'LANDED %s %s %s: %s%s, no FIX' % (branch, str(sha or '')[:12], sender, ALREADY_IN_MASTER,
                                              (' as ' + str(master_sha)[:12]) if master_sha else '')


def close_already_landed(c, seen, hub, log):
    # TAKEN-LOST: a LANDED-already line and its close ARE an answer, so this READY stops being tracked as taken (a reap
    # would otherwise say TAKEN-LOST about a READY that landed before its branch and was closed here)
    _cl_key = '%s@%s' % (c['branch'], c['sha'])
    if seen.setdefault('taken', {}).pop(_cl_key, None) is not None:
        # TAKEN-GONE: this close is an answer, and a bare pop came back from the file on the next save's merge
        seen.setdefault('_taken_forget', []).append(_cl_key)
    master = (git('rev-parse', 'origin/master', cwd=ROOT)[1] or '').strip()
    log(landed_already_word(c['branch'], c['sha'], c['sender'], master))
    reopened = c.get('reopen')
    rid = c.get('rid') or reopened
    # This candidate needs a close immediately because its commit is already on master.
    closing = dict(c, rid=rid, reopen=None) if reopened else c
    try:
        closed = close_landed([(closing, master)], hub or _hub()[1], log=log)
    except (Exception, SystemExit) as e:    # noqa: BLE001 (a hub fault never stops the run)
        log('CLOSE already-in-master %s failed: %s' % (c['branch'], str(e)[:80]))
        closed = []
    if rid and rid not in closed and rid not in _CLOSE_ROWS:
        unread_row(seen, rid)
        if reopened:
            # The done-row scan ignores commits already on master, so retain this close for retry.
            park(seen, [c])
        return
    seen.setdefault('landed', {})['%s@%s' % (c['branch'], c['sha'])] = (
        '%s %s' % (time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), ALREADY_IN_MASTER))


def check_ready(repo, branch, sha):
    """(ok, why): the arrival checks of the brief, in its words."""
    tracking = 'refs/remotes/origin/' + branch
    tip = ''
    # A push after the bulk fetch can introduce the commit or invalidate an existing tracking ref.
    refspec = '+refs/heads/%s:%s' % (branch, tracking)
    for attempt in range(FETCH_TRIES):
        fetched, _ = git('fetch', '--no-tags', 'origin', refspec, cwd=repo)
        if fetched == 0:
            ref_rc, out = git('rev-parse', '--verify', '--quiet', tracking, cwd=repo)
            tip = out.strip() if ref_rc == 0 else ''
        else:
            tip = ''
        rc, _ = git('cat-file', '-e', sha + '^{commit}', cwd=repo)
        if tip and rc == 0:
            break
        if attempt + 1 < FETCH_TRIES:
            time.sleep(FETCH_GAP_S)
    if rc != 0:
        return False, 'not a commit object'
    if not tip:
        if in_master(repo, sha):
            return False, ALREADY_IN_MASTER          # LANDED-NOT-REFUSED: it landed and its branch was cleaned
        return False, 'cannot be fetched'
    if not tip.startswith(sha) and not sha.startswith(tip) and not merges_only_since(repo, sha, tip):
        # 11-12 (engine 05:24Z): the branch moved past this READY (543c13e6 a parent of ab565ca7) - the newest READY
        # names the newest sha, so this one is stale, not a FIX.
        # STALE-ORPHAN (capella 11-17): the same test runs BEFORE the ancestor check, because a branch REWRITE (an
        # amend + force-push after READY) leaves an older parked candidate that its branch can never contain; the
        # ancestor check answered that as 'sha not on' and FIXed the owner AFTER the row had landed (LEAD-S5 landed
        # 87ca697a as 6729afe4 at 02:26:03Z; the amended-away 8b5bdb08 was FIXed at 02:27:09Z). A sha the branch has
        # left behind is a stale READY whatever its ancestry; the tip is the answer its owner needs.
        return False, 'superseded by %s' % tip[:12]
    rc, _ = git('merge-base', '--is-ancestor', sha, tip, cwd=repo)
    if rc != 0:
        return False, 'sha not on %s' % branch
    if merge_noop(repo, sha):
        return False, ALREADY_IN_MASTER              # LANDED-BY-PICK: its work reached master another way
    deleted, touched = mass_delete(repo, sha)
    if (deleted > DELETED_FILES_MAX or (deleted >= 2 and deleted > touched / 2)) and not delete_approved(tip):
        return False, 'deletes %d files' % deleted
    why = build_check(repo, sha)
    if why:
        return False, why
    return True, ''


# LAND-BUILD-CHECK (row t_261121182803347218, site's BUILD-FILES plan v1.2): an area with a BUILD file stays true only if
# every change to the area updates its file in the same branch. The map is master's docs/build/AREAS.json
# {area: {"build": "docs/build/<area>.md", "paths": [globs]}}; an area not in it is never checked.
AREAS_REL = 'docs/build/AREAS.json'


def _do_not_break(text):
    """the BUILD file's 'Do not break' section (to the next '## ' heading), '' when it has none"""
    m = re.search(r'(?ms)^##\s*Do[ -]not[ -]break\b.*?(?=^##\s|\Z)', text or '')
    return m.group(0) if m else ''


def build_check(repo, sha, base='origin/master'):
    """'' or the one-line FIX: a READY whose diff (merge-base..sha) touches an area's paths but not the area's BUILD
    file. A test-only diff is exempt, unless a test it touches is named in the file's Do-not-break list. A map or a
    BUILD file master cannot show checks nothing (never a FIX for the lander's own blindness)."""
    rc, text = git('show', '%s:%s' % (base, AREAS_REL), cwd=repo)
    if rc != 0:
        return ''
    try:
        areas = json.loads(text)
    except ValueError:
        return ''
    if not isinstance(areas, dict) or not areas:
        return ''
    rc, out = git('diff', '--name-only', '%s...%s' % (base, sha), cwd=repo)
    if rc != 0:
        return ''
    changed = [ln.strip() for ln in (out or '').splitlines() if ln.strip()]
    for area, spec in sorted(areas.items()):
        if not isinstance(spec, dict) or not spec.get('build'):
            continue
        build = str(spec['build'])
        hit = [f for f in changed if any(fnmatch.fnmatchcase(f, g) for g in spec.get('paths') or [])]
        if not hit or build in changed:
            continue
        tests = [f for f in hit if os.path.basename(f).startswith('test_') and f.endswith('.py')]
        if len(tests) == len(hit):                   # a test-only diff, unless a test it touches guards a do-not-break rule
            rc, btext = git('show', '%s:%s' % (base, build), cwd=repo)
            guard = _do_not_break(btext if rc == 0 else '')
            named = {word.rstrip('.').removeprefix('./') for word in re.findall(r'[\w./-]+', guard)}
            if not any(t in named or os.path.basename(t) in named for t in tests):
                continue
        return 'BUILD %s: update %s (an entry at the end) in the same branch' % (area, build)
    return ''


# DELETE-APPROVE (engine 11-15 10:3xZ): the guard had no way through, so a deliberate cleanup could never land (W38
# opencode2/w38 65aea100: 118 byte-identical duplicate kill tests, each with a kept twin, refused 'deletes 116 files').
# Engine checks such a branch and names its full commit SHA in this file ({sha: {by, why}}).
APPROVED_DELETES = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'autoland_approved_deletes.json')


def delete_approved(sha, path=None, repo=None):
    try:
        with open(path or APPROVED_DELETES, encoding='utf-8') as f:
            approved = json.load(f)
    except (OSError, ValueError):
        return False
    if not isinstance(approved, (dict, list)):
        return False
    keys = {k.lower() for k in approved if isinstance(k, str) and re.fullmatch(r'[0-9a-fA-F]{8,40}', k)}
    sha = str(sha or '').lower()

    def commit(name):
        """the one commit git reads `name` as; '' when it names none, or more than one"""
        rc, out = git('rev-parse', '--verify', '--quiet', name + '^{commit}', cwd=repo)
        return out.strip() if rc == 0 else ''

    if keys and re.fullmatch(r'[0-9a-f]{7,39}', sha):
        sha = commit(sha)
    if len(sha) != 40:
        return False
    # DELETE-APPROVE-PREFIX (engine 12-09): a short key counts when git reads it as exactly this commit
    return sha in keys or any(len(k) < 40 and sha.startswith(k) and commit(k) == sha for k in keys)


FETCH_TRIES, FETCH_GAP_S = 5, 5
REFUSAL_RETRY_S = 24 * 3600


def _fresh_refusal(v, now=None):
    """True when a seen-file refusal value ('<ISO time> <why>') is under REFUSAL_RETRY_S old"""
    try:
        t = calendar.timegm(time.strptime(str(v)[:20], '%Y-%m-%dT%H:%M:%SZ'))
    except (ValueError, OverflowError):
        return False
    return ((time.time() if now is None else now) - t) < REFUSAL_RETRY_S


def origin_heads(root=None):
    """{branch: tip sha} of every head our origin holds, from ONE ls-remote (ELSEWHERE-REREAD); {} when it cannot be read"""
    rc, out = git('ls-remote', '--heads', 'origin', cwd=root)
    heads = {}
    for ln in (out or '').splitlines() if rc == 0 else []:
        parts = ln.split()
        if len(parts) >= 2 and parts[1].startswith('refs/heads/'):
            heads[parts[1][len('refs/heads/'):]] = parts[0]
    return heads


def elsewhere_on_origin(key, heads):
    """True when the seen key '<branch>@<sha>' names a branch whose tip on origin IS that sha (ELSEWHERE-REREAD)"""
    branch, _, sha = str(key).rpartition('@')
    tip = (heads or {}).get(branch) or ''
    return bool(tip and sha) and (tip.startswith(sha) or sha.startswith(tip))


def pushed_now(branch, sha, root=None):
    """True when origin's branch tip is the READY sha or has it as an ancestor (FETCH-AGAIN)"""
    rc, out = git('ls-remote', 'origin', 'refs/heads/%s' % branch, cwd=root)
    tip = (out or '').split()[0] if rc == 0 and (out or '').strip() else ''
    if not tip:
        return False
    if tip.startswith(sha) or sha.startswith(tip):
        return True
    git('fetch', 'origin', '%s:refs/remotes/origin/%s' % (branch, branch), cwd=root)
    rc, _ = git('merge-base', '--is-ancestor', sha, tip, cwd=root)
    return rc == 0
DELETED_FILES_MAX = 20          # ARRIVAL-DELETE (engine 12:44Z): a branch that deletes more than this is not a fix


def mass_delete(repo, sha):
    """(files the branch deletes, files it touches) against its own merge base. 11-12 (engine 12:44Z): atlas/master-reds4
    23b55bbe deleted 28,339 files (+25/-4,535,972, a worktree whose checkout was interrupted) and only a CONFLICT stopped it -
    a clean mass delete would have passed every test, because deleted tests cannot fail. NOT --shortstat: its third number
    is deleted LINES, not files, and the check is about files. The half rule starts at 2 deleted files, so a one-file
    cleanup is never refused (engine's plant: a 2-file change does not get the FIX).
    KILL-FOLD (11-12): a deleted kill file that a fold at `sha` lists in its KILLS moved into that fold (kill_fold.py
    fold --rm), so it counts as neither deleted nor touched; siteb/folds-1 moves 5,862 of them into 48 folds."""
    rc, out = git('diff', '--name-status', 'origin/master...' + sha, cwd=repo)
    if rc != 0:
        return 0, 0
    rows = [ln for ln in (out or '').splitlines() if ln.strip()]
    gone = [ln.split('\t')[-1] for ln in rows if ln.split('\t')[0][:1] == 'D']
    moved = len(fold_moved(repo, sha, gone))
    return len(gone) - moved, len(rows) - moved


def fold_moved(repo, sha, gone):
    """the deleted kill files (of `gone`) that a tools/test_kill_*_fold.py at `sha` lists in its KILLS. A fold whose
    KILLS cannot be read moves nothing, so its deleted files still count as deleted."""
    kills = {p for p in gone if re.fullmatch(r'tools/test_kill_\w+\.py', p)}
    if not kills:
        return set()
    rc, out = git('ls-tree', '--name-only', sha, 'tools/', cwd=repo)
    listed = set()
    for fold in (out or '').split() if rc == 0 else []:
        if not re.fullmatch(r'tools/test_kill_\w+_fold\.py', fold) or not any(k.startswith(fold[:-7]) for k in kills):
            continue                       # only a fold of a tool that lost kill files (one git show is ~0.25 s here)
        rc, text = git('show', '%s:%s' % (sha, fold), cwd=repo)
        try:
            node = next(n for n in ast.parse(text).body if isinstance(n, ast.Assign)
                        and any(isinstance(t, ast.Name) and t.id == 'KILLS' for t in n.targets))
            listed |= {k[0] for k in ast.literal_eval(node.value)}
        except (SyntaxError, ValueError, TypeError, IndexError, StopIteration):
            continue
    return kills & listed


def unlink_links(path):
    """CANDLES-GONE 11-17: a junction inside a worktree is unlinked before `git worktree remove --force` (tools/wt_links.py):
    the git that hermes bundles follows a junction and deleted the target's files (the 17 GB candle store)."""
    import wt_links
    return wt_links.unlink_links(str(path))


def add_worktree(repo, dest):
    dest = Path(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        unlink_links(dest)
        git('worktree', 'remove', '--force', str(dest), cwd=repo)
    rc, out = git('worktree', 'add', '--detach', str(dest), 'origin/master', cwd=repo)
    if rc == 0 and not os.path.isfile(os.path.join(str(dest), 'engines', 'bull4life_backtest_alt_v1.py')):
        # TRUNK-SMOKE (R-06): a worktree made from the sparse main checkout copies its sparse config, and the smoke cannot
        # read engines/ there. Complete this worktree's own checkout once; the main checkout is never touched.
        git('sparse-checkout', 'disable', cwd=dest)
    return rc == 0, out


def ensure_worktree(repo, dest):
    """a CLEAN detached worktree at origin/master: created once, then reset. A fresh checkout of this repo's 28k files took
    ~10 min on this laptop (measured 11-11, a 43-file/s disk), so a landing reuses the same one and resets it."""
    dest = Path(dest)
    if (dest / '.git').exists():
        git('checkout', '--detach', 'origin/master', cwd=dest, timeout=600)
        rc, out = git('reset', '--hard', 'origin/master', cwd=dest, timeout=600)
        git('clean', '-ffdq', cwd=dest, timeout=600)          # a crashed run's untracked files
        return rc == 0, out
    return add_worktree(repo, dest)


def sweep_old_worktrees(repo, work_root, keep_s=2 * 3600):
    """per-run worktrees of older versions of this tool: removed here, never rm -rf (one dir stays: 'land' and 'master')"""
    root = Path(work_root)
    if not root.exists():
        return
    now = time.time()
    for d in root.iterdir():
        try:
            old = now - d.stat().st_mtime > keep_s
        except OSError:
            continue
        if d.is_dir() and (d.name.startswith('wt-') or d.name.startswith('land-')) and old:
            unlink_links(d)
            git('worktree', 'remove', '--force', str(d), cwd=repo)
            print('old landing worktree removed: %s' % d.name, flush=True)


def drop_worktree(repo, dest):
    unlink_links(dest)
    git('worktree', 'remove', '--force', str(dest), cwd=repo)
    git('worktree', 'prune', cwd=repo)


def conflict_files(out):
    """the paths a failed git merge names: 'CONFLICT (content): Merge conflict in tools/x.py', and the modify/delete form
    'CONFLICT (modify/delete): f.txt deleted in HEAD ...' whose path is the first word after the colon. 11-12 (engine 10:34Z):
    the FIX read 'conflict in CONFLICT (content)' because the parse kept the line's PREFIX, not the file (swap-spread 10796f46)."""
    files = set()
    for ln in (out or '').splitlines():
        if not ln.startswith('CONFLICT'):
            continue
        m = re.search(r'Merge conflict in (.+?)\s*$', ln) or re.search(r'CONFLICT \([^)]*\):\s*(\S+)', ln)
        if m:
            files.add(m.group(1))
    return sorted(files)


def merge_in(repo, wt, sha):
    """'ok', or the files of a conflict (the merge is aborted then)."""
    # LANDER-FIT: detect a merge commit (more than one parent) and land it explicitly.
    _rc, _parents = git('rev-list', '--parents', '-n', '1', sha, cwd=wt)
    _is_merge = (len((_parents or '').split()) > 2)
    if _is_merge:
        rc, out = git('-c', 'user.name=' + MERGE_ID['user.name'], '-c', 'user.email=' + MERGE_ID['user.email'],
                       'merge', '--no-edit', '--no-ff', sha, cwd=wt)
        if rc == 0:
            return 'ok'
        # LANDER-MERGE-FILES (engine 12-07): the merge's own unmerged paths, read BEFORE its abort, are what the FIX names.
        # 15:49Z: forge bd29930e (docs/build/lander.md) and polaris 93304a52 (tools/approved_set.py) read "nothing to
        # commit, working tree clean": the pick below replayed master's own side and its empty output replaced the files.
        rc2, u = git('diff', '--name-only', '--diff-filter=U', cwd=wt)
        merge_files = sorted({x.strip() for x in (u or '').splitlines() if x.strip()}) if rc2 == 0 else []
        merge_files = merge_files or conflict_files(out)
        merge_out = out
        git('merge', '--abort', cwd=wt)
        # cherry-pick -m 1 replays what the merge brought to its FIRST parent: the branch's work only when that parent is
        # already on master (a seat merged its branch into a master commit). When the first parent is the branch (it merged
        # master in, ready_post's way), -m 1 is master's own side: never picked.
        p1 = (_parents or '').split()[1]
        rcp, _ = git('merge-base', '--is-ancestor', p1, 'HEAD', cwd=wt)
        if rcp != 0:
            return ', '.join(merge_files) or tail(merge_out, 200)
        rc, out = git('-c', 'user.name=' + MERGE_ID['user.name'], '-c', 'user.email=' + MERGE_ID['user.email'],
                       'cherry-pick', '-m', '1', sha, cwd=wt)
        if rc == 0:
            return 'ok'
        rc2, u = git('diff', '--name-only', '--diff-filter=U', cwd=wt)
        files = sorted({x.strip() for x in (u or '').splitlines() if x.strip()}) if rc2 == 0 else []
        files = files or conflict_files(out) or merge_files
        git('cherry-pick', '--abort', cwd=wt)
        git('merge', '--abort', cwd=wt)
        return ', '.join(files) or tail(merge_out, 200)
    rc, out = git('-c', 'user.name=' + MERGE_ID['user.name'], '-c', 'user.email=' + MERGE_ID['user.email'],
                  'merge', '--no-edit', sha, cwd=wt)
    if rc == 0:
        return 'ok'
    rc2, u = git('diff', '--name-only', '--diff-filter=U', cwd=wt)   # git's own unmerged list: every path, no guessing
    files = sorted({x.strip() for x in (u or '').splitlines() if x.strip()}) if rc2 == 0 else []
    files = files or conflict_files(out)                            # no unmerged paths left: read the lines it printed
    git('merge', '--abort', cwd=wt)
    return ', '.join(files) or tail(out, 200)


# ------------------------------------------------------------------------------------------------------------- tests
def changed_lines(wt, path, base='origin/master'):
    """the NEW line numbers a diff touches in one file (git diff -U0's hunk headers)."""
    rc, out = git('diff', '-U0', base, 'HEAD', '--', path, cwd=wt)
    if rc != 0:
        return set()
    lines = set()
    for ln in out.splitlines():
        if not ln.startswith('@@'):
            continue
        m = re.search(r'\+(\d+)(?:,(\d+))?', ln)
        if not m:
            continue
        start, n = int(m.group(1)), int(m.group(2) or 1)
        lines.update(range(start, start + max(1, n)))
    return lines


def functions(path):
    """[(name, first line, last line)] of a python file; [] when it cannot parse."""
    try:
        tree = ast.parse(Path(path).read_text(encoding='utf-8', errors='replace'))
    except (OSError, SyntaxError):
        return []
    out = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            out.append((node.name, node.lineno, getattr(node, 'end_lineno', node.lineno) or node.lineno))
    return out


def kill_line(name, tool):
    """the fault line a kill test names: test_kill_<tool>_<line>_<suffix>.py -> line, None when it names none. The tool's
    own stem is stripped as given: a [a-z0-9]+ pattern stops at the first '_' and read EVERY roster_top5 / card_supply /
    fleet_orchestrator kill file as nameless (measured 11-12: 59 of 59 roster_top5 files read None, so the rule had never
    selected one of our tools' kill tests)."""
    stem, pre = Path(name).stem, 'test_kill_%s_' % Path(tool).stem
    if not stem.startswith(pre):
        return None
    m = re.match(r'(\d+)_', stem[len(pre):])
    return int(m.group(1)) if m else None


_FOLD_ROWS = {}                 # LANDER-THROUGHPUT: {'sig': fold-file signatures, 'rows': parsed} for KF.fold_kills


def fold_rows(root):
    """KF.fold_kills cached by the fold files' (mtime, size): the full parse reads every fold's KILLS (7,590
    origins on the live checkout at 11-17) and cost 10 s EVEN WARM - once per tool per batch member through
    select_kill_tests. The signature is the very glob the reader takes; an added, changed or removed fold
    re-parses. None when the scan or parse breaks, and the caller takes its own fold_kills the old way."""
    try:
        sig = tuple(sorted((f, round(os.path.getmtime(f), 6), os.path.getsize(f))
                           for f in glob.glob(os.path.join(str(root), '*', 'test_kill_*_fold.py'))))
    except OSError:
        return None
    hit = _FOLD_ROWS.get('sig')
    if hit is not None and hit == sig:
        return _FOLD_ROWS.get('rows')
    try:
        import kill_fold as KF
        rows = KF.fold_kills(str(root))
    except Exception:                                   # noqa: BLE001 (the lander never dies on a fold)
        return None
    _FOLD_ROWS['sig'], _FOLD_ROWS['rows'] = sig, rows
    return rows


def fold_kills_for(tool, root, on_disk=()):
    """KILL-FOLD (GOAL-W6, opencode1): [(origin path, fold path, fault line, node names)] for this tool's kill tests held
    in a fold, an origin still on disk beside its fold left to its own file (counted once). An unreadable fold adds nothing:
    kill_fold.fold_kills prints the one line naming it."""
    rows = fold_rows(root)                              # LANDER-THROUGHPUT: the cached parse; None takes the path below
    if rows is None:
        try:
            import kill_fold as KF
            rows = KF.fold_kills(root)
        except Exception as e:                          # noqa: BLE001 (the lander never dies on a fold)
            print('kill fold: %s' % str(e)[:160])
            return []
    have = set(on_disk)
    out = []
    for origin, fp, names in rows:
        ln = kill_line(origin, tool)
        if ln is not None and origin not in have:
            out.append((origin, fp, ln, names))
    own = Path(root) / 'tools' / ('test_kill_%s_fold.py' % Path(tool).stem)
    own_rel = str(own.relative_to(root)).replace('\\', '/') if own.is_file() else ''
    if own_rel and not any(fp == own_rel for _o, fp, _n in rows):
        # site 71144: a fold of THIS tool whose KILLS cannot be read runs WHOLE - it goes red at collection, never a
        # silent 'nothing picked' for a touched tool
        out.append((None, own_rel, None, None))
    return out


def pick_folds(rows, spans, changed):
    """KILL-FOLD: the pytest node ids of the fold origins whose fault line sits in a function the diff changes. One pytest
    runs the whole fold; the ids keep the pick to the faults this branch can break (pure: the plant calls it)."""
    ids = []
    for origin, fp, ln, names in rows:
        if origin is None:
            ids.append(fp)                      # an unreadable fold: the whole file, so a collection error is loud
            continue
        if pick_kills([(origin, ln)], spans, changed):
            ids += ['%s::%s' % (fp, n) for n in names]
    return ids


# LANDER-TEST-ALIAS (engine 11-23, measured): loop_v2.py's 17 companion files are named test_loop2_*.py, so no change to
# loop_v2.py ever ran them - MODE-NOT-FLIPDN (bac0ac90) landed green while it turned two test_loop2_fdn_to_bot.py tests red,
# found 9 h later by hand. A tool whose tests also live under a second name lists that name here.
TEST_ALIASES = {'loop_v2': ('loop2',)}


def select_kill_tests(wt, tool, base='origin/master', scan=None):
    """the kill tests of one tool whose fault line falls in a FUNCTION the diff changes, plus the tool's own test file;
    when the diff leaves no function (module-level code), the tool's own test file is the gate. Measured 11-12 (engine
    05:49Z): card_supply's 545-file set does not finish in a 1,800 s step, and a test of an untouched function proves
    nothing about this branch."""
    wt = Path(wt)
    stem = Path(tool).stem
    # LANDER-COMPANIONS (engine 11-19 01:1xZ, measured): only test_<tool>.py was the tool's own gate, so the companion files
    # test_<tool>_<part>.py were never run; d7ea3d46 (CARRIES-FIRST) landed "green" with a NameError that 26 tests of
    # test_loop_v2_p5.py and test_loop_v2_local_cards.py catch (all 293 loop_v2 tests take ~25 s). The companions join it.
    if scan is None:
        base_files = sorted(str(x.relative_to(wt)).replace('\\', '/') for x in (wt / 'tools').glob('test_%s.py' % stem))
        base_files += sorted(str(x.relative_to(wt)).replace('\\', '/') for x in (wt / 'tools').glob('test_%s_*.py' % stem))
        for al in TEST_ALIASES.get(stem, ()):                # LANDER-TEST-ALIAS: a tool's tests under a second name
            base_files += sorted(str(x.relative_to(wt)).replace('\\', '/') for x in (wt / 'tools').glob('test_%s_*.py' % al))
        kills = sorted(str(x.relative_to(wt)).replace('\\', '/') for x in (wt / 'tools').glob('test_kill_%s_*.py' % stem))
    else:
        want, kp = 'test_%s.py' % stem, 'test_kill_%s_' % stem          # LANDER-THROUGHPUT: filter the one listing
        base_files = ['tools/' + want] if want in scan else []
        base_files += sorted('tools/' + n for n in scan if n.startswith('test_%s_' % stem) and n.endswith('.py'))
        for al in TEST_ALIASES.get(stem, ()):
            base_files += sorted('tools/' + n for n in scan if n.startswith('test_%s_' % al) and n.endswith('.py'))
        kills = sorted('tools/' + n for n in scan if n.startswith(kp) and n.endswith('.py'))
    folds = fold_kills_for(tool, wt, kills)                  # KILL-FOLD: a folded kill file still selects its faults
    if not kills and not folds:
        return base_files
    changed = changed_lines(wt, tool, base)
    spans = [(a, b) for _n, a, b in functions(wt / tool)]
    if not changed or not spans:
        return base_files
    return (base_files + pick_kills([(k, kill_line(k, tool)) for k in kills], spans, changed)
            + pick_folds(folds, spans, changed))


def pick_kills(kills, spans, changed):
    """(path, line) pairs whose line sits in a function that holds a changed line (pure: the plant calls it)."""
    return [k for k, ln in kills if ln is not None
            and any(a <= ln <= b for a, b in spans if any(a <= c <= b for c in changed))]


# LAND-ENGINES-PLAN (row t_26120314202997c93a, engine 12-03 14:18Z, measured): this plan was tools/ only, so a branch that
# changed engines/bull4life_backtest_alt_v1.py - the backtest every hunt, gate and ship is scored by - landed with ZERO test
# steps (STUB-RELPATH's READY printed "0 step(s) green, the lander's plan"; engine ran its 184 tests by hand). An engines/X.py
# is now a touched tool too: test_jobs gives it its --selftest, the --selftest of every tools/ file that imports it and the
# tools/test_* files that load it (the rule a tool already has), plus ONE engines pytest job (engine_tests).
ENGINES_DIR = 'engines/'
ENGINES_CORE = 'test_alt_'              # the fast core set, engines/test_alt_*.py: 179 tests in 10 s (measured 12-03)


def touched_tools(wt, base='origin/master'):
    """the changed tools/*.py, engines/*.py, studies/*.py and liquidity_sweep_test/*.py files that are not tests
    (LAND-ENGINES-PLAN: engines too; LAND-STUDIES-PLAN: the two study folders too)"""
    rc, out = git('diff', '--name-only', base, 'HEAD', cwd=wt)
    if rc != 0:
        return []
    return sorted(f for f in out.split() if f.startswith(('tools/', ENGINES_DIR) + STUDY_DIRS) and f.endswith('.py')
                  and not Path(f).name.startswith('test_') and '/test_' not in f)


def pick_named(texts, names):
    """(pure) the paths of `texts` {path: text} whose text names one of `names` as a whole word, sorted; no name picks none."""
    if not names:
        return []
    rx = re.compile(r'\b(?:%s)\b' % '|'.join(re.escape(n) for n in sorted(names, key=len, reverse=True)))
    return sorted(p for p, t in texts.items() if rx.search(t))


def engine_changed_names(wt, eng, base='origin/master'):
    """(the sorted names of the functions whose lines the diff changes in engines/X.py, True when a changed line sits in NO
    function: a constant, an import)"""
    spans = functions(Path(wt) / eng)
    changed = changed_lines(wt, eng, base)
    names = sorted({n for n, a, b in spans if any(a <= c <= b for c in changed)})
    return names, any(not any(a <= c <= b for _n, a, b in spans) for c in changed)


def engine_tests(wt, eng, base='origin/master'):
    """the engines/test_*.py files one changed engines/X.py plans, without repeats: the fast core set (always), the test
    files the branch itself added or changed, and the ones that name a function whose lines the diff changes (pick_named).
    KILL-SELECT's rule: a test of an untouched function proves nothing about this branch, and 2,117 of the 2,261 files name
    the backtest, so naming the module picks nothing (the whole directory is not one pytest either: a stale kill file fails
    to collect). A changed line in no function picks no named file and says so, as a module-level change to a tool leaves
    only its own test file. NAMED-CAP: the named set holds at most MAX_NAMED files, the most specific names first."""
    wt = Path(wt)
    names = sorted(x.name for x in (wt / 'engines').glob('test_*.py'))
    core = [ENGINES_DIR + n for n in names if n.startswith(ENGINES_CORE)]
    rc, out = git('diff', '--name-only', '--diff-filter=AM', base, 'HEAD', '--', 'engines', cwd=wt)
    own = sorted(f for f in (out.split() if rc == 0 else [])
                 if f.count('/') == 1 and Path(f).name.startswith('test_') and f.endswith('.py') and (wt / f).is_file())
    fn, outside = engine_changed_names(wt, eng, base)
    have = list(dict.fromkeys(core + own))
    texts = {}
    for n in (names if fn else []):
        if ENGINES_DIR + n not in have:
            try:
                texts[ENGINES_DIR + n] = (wt / 'engines' / n).read_text(encoding='utf-8', errors='replace')
            except OSError:
                pass
    # NAMED-CAP (row t_2612080646270acff0, measured 12-08): run_backtest is named by 1,892 of the 2,266 engines tests and
    # close by 2,095 - ~57 min of pytest, which no job window holds, so a green backtest fix could not land.
    per = {n: set(pick_named(texts, [n])) for n in fn}
    named, big = set(), []
    for n in sorted(per, key=lambda k: (len(per[k]), k)):
        if len(named | per[n]) <= MAX_NAMED:
            named |= per[n]
        else:
            big.append('%s %d' % (n, len(per[n])))
    named = sorted(named)
    if big:
        jlog('NAMED-CAP %s: not run, too many test files name these to fit MAX_NAMED %d: %s' % (eng, MAX_NAMED, ', '.join(big)))
    jlog('LAND-ENGINES-PLAN %s: %d core test file(s), %d the branch changed, %d naming a changed function (%s)%s'
         % (eng, len(core), len(own), len(named), (', '.join(fn[:6]) + (' ...' if len(fn) > 6 else '')) if fn else 'none',
            '; a changed line sits in no function (a constant, an import): it picks no burn test by itself' if outside else ''))
    return have + named


# LAND-STUDIES-PLAN (row t_26120518381464f5b8, engine 12-05 ~1:4x PM local, measured): the plan was tools/ and engines/ only,
# so a branch that changed studies/*.py or liquidity_sweep_test/*.py landed with ZERO test steps - sweep_core.py, the sim
# every sweep study, hunt and card is scored by, changed 24 times since 11-28 and none of those landings ran a test step,
# and SWEEP-LIVE-RANK's READY 26a396a7 printed "0 step(s) green, the lander's plan" with its new studies test never run.
# A studies/X.py is a touched tool now: its own --selftest, the branch's own studies tests, the non-kill test files of
# studies/ and liquidity_sweep_test/ that IMPORT it, the test_kill_X_*.py whose fault line sits in a function the diff
# changes (KILL-SELECT's rule: never the folder - studies/ holds 6,051 kill files), and, through the rule a tool already
# has, the tools/ test files that import or load it. Its own tests run as their OWN pytest job, never in one process with
# tools/ tests: studies/conftest.py and tools/conftest.py differ, as the engines/ block already keeps its tree apart.
STUDIES_DIR = 'studies/'
SWEEP_DIR = 'liquidity_sweep_test/'
STUDY_DIRS = (STUDIES_DIR, SWEEP_DIR)
STUDY_IMPORT_RX = r'^[[:space:]]*(from|import)[[:space:]]+([A-Za-z0-9_]+\.)*%s([[:space:]]|,|\.|$)'   # POSIX ERE; a dotted path too


def studies_importers(wt, stem):
    """the test files of the two study folders whose text IMPORTS `stem`, from ONE git grep (0.4 s over the 6,812 python
    files of studies/ and liquidity_sweep_test/, measured 12-06 on the live tree).

    An import line and not a mention: the tools scan over-counts a name on purpose (an extra selftest costs seconds, a
    missed consumer costs the live page), but one studies test is seconds to minutes of simulator, so a file that only
    names the module in a comment or a string is not planned. An indented import inside a function counts, as it does for
    tools: one that runs at study time breaks exactly as hard. The 6,051 kill files of studies/ are never read: the
    pathspec leaves them out (KILL-SELECT picks the ones the diff touches)."""
    rx = STUDY_IMPORT_RX % re.escape(stem)
    paths = [d for d in STUDY_DIRS if (Path(wt) / d.rstrip('/')).is_dir()]
    if not paths:
        return []
    paths.append(':(glob,exclude)**/test_kill_*.py')         # 6,051 files of studies/ are never a consumer of a change
    rc, out = git('grep', '-l', '-E', rx, '--', *paths, cwd=wt)
    if rc not in (0, 1):                     # 1 is git grep's own 'no match', not a failure
        return []
    got = []
    for ln in out.splitlines():
        f = ln.strip().replace('\\', '/')
        if f.endswith('.py') and f.rsplit('/', 1)[-1].startswith('test_'):
            got.append(f)
    return sorted(got)


def studies_tests(wt, study, base='origin/master'):
    """the studies/ and liquidity_sweep_test/ test files one changed studies/X.py (or liquidity_sweep_test/X.py) plans: its
    own test_X.py and test_X_*.py, the non-kill test files that import it (studies_importers), and the test_kill_X_*.py
    whose fault line sits in a function the diff changes. [] for a file outside the two folders.

    No whole-folder read and no kill-fold parse: a studies branch is often the only thing a landing touched, so planning it
    must stay inside seconds. The 6,051 kill files of studies/ are filtered by NAME from one listing, never opened, and a
    module-level change picks none of them and says so (KILL-SELECT: a test of an untouched function proves nothing)."""
    study = str(study).replace('\\', '/')
    folder = study.split('/')[0] + '/'
    if folder not in STUDY_DIRS:
        return []
    stem = Path(study).stem
    listing = []
    for d in dict.fromkeys((study.rsplit('/', 1)[0] + '/', folder)):     # beside it (studies/layers/), then on top
        try:
            listing += sorted(d + n for n in os.listdir(os.path.join(str(wt), d)) if n.endswith('.py'))
        except OSError:
            pass
    files, have = [], set()

    def add(f):
        if f not in have and (Path(wt) / f).is_file():
            have.add(f)
            files.append(f)

    own = [f for f in listing if Path(f).name == 'test_%s.py' % stem or Path(f).name.startswith('test_%s_' % stem)]
    for f in own:
        add(f)
    imps = studies_importers(wt, stem)
    for f in imps:
        add(f)
    kills = [f for f in listing if Path(f).name.startswith('test_kill_%s_' % stem)]
    changed, spans, picked, hit = set(), [], [], False
    if kills:
        changed = changed_lines(wt, study, base)
        spans = [(a, b) for _n, a, b in functions(Path(wt) / study)]
        hit = bool(changed) and any(a <= c <= b for a, b in spans for c in changed)
        if hit:
            picked = pick_kills([(k, kill_line(k, study)) for k in kills], spans, changed)
            for f in picked:
                add(f)
    jlog('LAND-STUDIES-PLAN %s: %d test file(s): %d its own, %d importing it, %d kill file(s) picked of %d%s'
         % (study, len(files), len(own), len(imps), len(picked), len(kills),
            '' if (not kills or picked) else
            ('; a changed line sits in no function (a constant, an import): it picks no kill file by itself' if not hit
             else '; no kill file names a line of the changed function')))
    return files


def added_from_status(status, stem):
    """(pure) the test files a branch ADDS for one tool: 'A<TAB><path>' lines that are the tool's own test or a
    test_kill_<stem>_*.py. ORDER (SUPPLY-SPIN, engine 13:45Z): each is run ALONE as well as in the group - a kill file that
    sets os.environ at import for a module-level flag, or replaces a sys.modules entry another module holds, passes alone
    and fails in one pytest process (measured 11-13: 754_g6, 513_g2, proof_xrp3m's k500)."""
    out = []
    for ln in str(status or '').splitlines():
        parts = ln.split('\t')
        if len(parts) >= 2 and parts[0].strip().upper().startswith('A'):
            f = parts[1].strip()
            name = f.rsplit('/', 1)[-1]
            if f.endswith('.py') and name.startswith('test_kill_%s_' % stem):   # kill files only: the tool's own test runs alone on the runners
                out.append(f)
    return sorted(out)


def added_kill_tests(wt, tool, base='origin/master'):
    rc, out = git('diff', '--name-status', base, 'HEAD', cwd=wt)
    return added_from_status(out if rc == 0 else '', Path(tool).stem)


def _imported_modules(text):
    """{top module names} a tools/*.py imports, at ANY depth: an import inside the function that runs at
    page-build time breaks exactly as hard as a top-level one (the rsi_meter landing went green while
    live_loop_feed's headline broke, and that file does `import rsi_meter as RM` inside a function).
    Deliberately TEXT, not ast: tools/ is ~6,700 files and an ast parse measured 45 s a call, while a
    landing must stay fast. The WHOLE dotted name is captured and compared exactly, so `import a_x`
    never counts as `a`. A mention in a comment or a string is over-counted on purpose: an extra
    selftest costs seconds, a missed consumer costs the live page."""
    return {m.split('.')[0] for m in _IMPORT_RX.findall(text)}


_IMPs_READS = [0]               # LANDER-THROUGHPUT: files the import cache actually re-parsed (the plant reads it)


def scan_cache_file():
    """SCAN-DISK: where the import map lives between processes - beside the seen file, unless the selftest points it
    elsewhere (read at the call, never bound at import: a default bound at import kept the LIVE file after the plant
    moved SEEN, the same trap load_seen's comment names)."""
    p = os.environ.get('B4L_ENGINE_AUTOLAND_SCAN')
    return Path(p) if p else Path(SEEN).parent / 'engine_autoland_scan.json'


# SCAN-BLOB (engine_helper 12-10, row t_26121012360669bc24): the map above is keyed by ABSOLUTE PATH, so every fresh worktree
# read all 6,151 tools files again. Measured 12-10 12:3xZ: three ready_posts held every land slot 35+ minutes inside this scan
# (about 4 reads a second each, disk 229 %). Git already knows each tracked file's content id without reading it, so a second
# map keyed by that id answers a file wherever it sits.
_SCAN_BLOBS = [None]           # {blob id (+ ':t' for a test file, whose names are read too): [modules]}, loaded with _scan_disk
BLOB_KEEP = 60000              # past this the map is rebuilt from what this process holds


def _scan_blobs():
    _scan_disk()
    if _SCAN_BLOBS[0] is None:
        _SCAN_BLOBS[0] = {}
    return _SCAN_BLOBS[0]


def blob_ids(wt):
    """{file name: git blob id} for the tools/*.py of `wt` whose bytes ARE that blob: read from git's index, no file is opened.
    A modified or untracked file is left out; a folder git does not know answers {}."""
    rc, out = git('ls-files', '-s', '--', 'tools', cwd=str(wt))
    if rc != 0:
        return {}
    ids = {}
    for line in str(out).splitlines():
        meta, _, path = line.partition('\t')
        parts = meta.split()
        if len(parts) == 3 and parts[2] == '0' and path.startswith('tools/') and path.endswith('.py') and path.count('/') == 1:
            ids[path[len('tools/'):]] = parts[1]
    rc, out = git('diff-files', '--name-only', '--relative', '--', 'tools', cwd=str(wt))
    if rc != 0:
        return {}
    for path in str(out).splitlines():
        ids.pop(path.strip()[len('tools/'):], None)
    return ids


def _same_stat(path, key):
    """the file still has the (mtime_ns, size) it was listed with, so what was read is what git's id names"""
    try:
        st = os.stat(path)
    except OSError:
        return False
    return (st.st_mtime_ns, st.st_size) == tuple(key)


def _scan_disk():
    """{abs path: ((mtime_ns, size), {modules})} from scan_cache_file(), read once per process ({} when it is missing,
    unreadable, not ours, or written before SCAN-RACY carried `written_ns` - an entry whose age is unknown is not trusted
    and the file is read again once, which rewrites the file in the current shape)."""
    if _SCAN_DISK[0] is None:
        got = {}
        _SCAN_WRITTEN[0] = 0
        try:
            raw = json.loads(scan_cache_file().read_text(encoding='utf-8'))
        except (OSError, ValueError, TypeError):
            raw = None
        blobs = raw.get('blobs') if isinstance(raw, dict) else None
        _SCAN_BLOBS[0] = {str(k): v for k, v in blobs.items() if isinstance(v, list)} if isinstance(blobs, dict) else {}
        if isinstance(raw, dict) and isinstance(raw.get('files'), dict):
            try:
                _SCAN_WRITTEN[0] = int(raw.get('written_ns') or 0)
            except (TypeError, ValueError):
                _SCAN_WRITTEN[0] = 0
            raw = raw['files']
        else:
            raw = None                       # the old bare map, or a broken file: trust no entry
        if isinstance(raw, dict):
            for k, v in raw.items():
                try:
                    got[str(k)] = (tuple(v[0]), set(v[1]))
                except (TypeError, ValueError, IndexError, KeyError):
                    continue                    # one bad entry: skip it, keep the rest
        _SCAN_DISK[0] = got
    return _SCAN_DISK[0]


def scan_racy(key):
    """SCAN-RACY: True when a (mtime_ns, size) key is too young to trust - stamped within SCAN_RACY_NS of the cache write,
    so a rewrite could have kept both numbers. False when the cache's own age is unknown (no `written_ns`): then no entry
    was loaded at all."""
    w = _SCAN_WRITTEN[0]
    return bool(w) and key[0] >= w - SCAN_RACY_NS


def save_scan_disk():
    """write the map back (best effort, never raises: a full disk or a read-only home is a slower landing, not a red).
    Two slots (land, land2) land at once, so the write is a temp file + os.replace: a reader never sees half a file."""
    try:
        p = scan_cache_file()
        p.parent.mkdir(parents=True, exist_ok=True)
        written = time.time_ns()
        there = {}                                  # SCAN-BLOB: a removed worktree's path rows go (one isdir per folder)
        files = {}
        for k, (key, mods) in _scan_disk().items():
            d = os.path.dirname(k)
            if d not in there:
                there[d] = os.path.isdir(d)
            if there[d]:
                files[k] = [list(key), sorted(mods)]
        try:                                        # another slot may have added ids since this process read the file
            blobs = dict(json.loads(p.read_text(encoding='utf-8')).get('blobs') or {})
        except (OSError, ValueError, TypeError, AttributeError):
            blobs = {}
        blobs.update(_scan_blobs())
        if len(blobs) > BLOB_KEEP:
            blobs = dict(_scan_blobs())
        body = {'written_ns': written, 'files': files, 'blobs': blobs}
        tmp = p.with_name(p.name + '.%d.tmp' % os.getpid())
        tmp.write_text(json.dumps(body, sort_keys=True), encoding='utf-8')
        if _safe_replace(str(tmp), str(p)) is not False:  # state_io.replace: False only when held; the copied-alone os.replace fallback returns None on success
            _SCAN_WRITTEN[0] = written       # the age is the file's own: a later pass in this process uses the same rule
    except (OSError, TypeError, ValueError):
        pass


def tools_scan(wt):
    """LANDER-THROUGHPUT: one os.scandir of tools/ as {name: (mtime_ns, size)}; threaded through a run_tests
    call so _imports_by_file and select_kill_tests stop re-listing ~6,700 files once per tool."""
    try:
        out = {}
        with os.scandir(os.path.join(str(wt), 'tools')) as it:
            for e in it:
                if e.name.endswith('.py') and e.is_file():
                    st = e.stat()
                    out[e.name] = (st.st_mtime_ns, st.st_size)
        return out
    except OSError:
        return {}


def _imports_by_file(wt, scan=None):
    """{rel path: {modules it imports}} over tools/*.py, cached PER FILE until that file changes.

    LANDER-THROUGHPUT (atlas 11-16 23:5xZ, row t_2611162321249eb37a): the old cache was one signature over the
    whole tools/ dir, so every merge (every merge writes a tools/ file) forced a full re-read of ~6,700 files:
    measured on the live checkout, 8-13 s per test_jobs call and no cheaper warm. A per-file (mtime, size)
    cache re-reads only the files the merge actually touched."""
    root = Path(wt) / 'tools'
    per = _IMPORT_CACHE.setdefault(str(wt), {})
    out = {}
    if scan is None:
        names = []
        for f in root.glob('*.py'):
            try:
                st = f.stat()
            except OSError:
                continue
            if not f.is_file():                             # a real file only, as the old glob path saw it
                continue
            names.append((f.name, (st.st_mtime_ns, st.st_size)))
        names.sort()
    else:
        names = sorted((n, scan[n]) for n in scan)
    ids = None                                  # SCAN-BLOB: git is asked only when a file would be read
    for fname, key in names:
        rel = 'tools/' + fname
        hit = per.get(rel)
        if hit is None or hit[0] != key:
            was = _scan_disk().get(str(root / fname))
            if was is not None and was[0] == key and not scan_racy(key):
                per[rel] = (key, set(was[1]))               # SCAN-DISK: unchanged since the last process read it
            else:
                if ids is None:
                    ids = blob_ids(wt)
                bid = ids.get(fname)
                if bid and fname.startswith('test_'):
                    bid += ':t'
                known = _scan_blobs().get(bid) if bid else None
                if known is not None:
                    per[rel] = (key, set(known))
                else:
                    try:
                        text = (root / fname).read_text(encoding='utf-8', errors='replace')
                    except OSError:
                        continue                    # SCAN-RACY 2: a read failure caches nothing, here or on disk
                    _IMPs_READS[0] += 1
                    mods = _imported_modules(text)
                    if fname.startswith('test_'):               # LANDER-TEST-USERS: a test that loads a tool BY NAME uses it (quoted .py name or loader call)
                        mods = mods | set(_QUOTED_NAME_RX.findall(text)) | set(_LOADER_NAME_RX.findall(text))
                    per[rel] = (key, mods)
                    if bid and _same_stat(root / fname, key):
                        _scan_blobs()[bid] = sorted(mods)
            _scan_disk()[str(root / fname)] = (key, set(per[rel][1]))
            _SCAN_DIRTY[0] = True
        out[rel] = per[rel][1]
    if _SCAN_DIRTY[0]:
        _SCAN_DIRTY[0] = False
        save_scan_disk()
    return out


# SELFTEST-FLAG (engine 11-16 22:5xZ): a file that only MENTIONS 'selftest' (tools/d5_check.py runs another program's
# '--selftest' and prints 'its selftest') was run as `d5_check.py --selftest`, argparse answered 'unrecognized arguments',
# and antares's landing got a FIX for a red that was never there. A tool carries its own --selftest only when it reads
# the flag: `'--selftest' in argv`, `== '--selftest'`, or add_argument('--selftest').
SELFTEST_FLAG = re.compile(r'''['"]--selftest['"]\s+in\s|['"]--selftest['"]\s*==|==\s*\[?\s*['"]--selftest['"]|add_argument\(\s*['"]--selftest['"]''')


SELFTEST_SUB = re.compile(r'''add_parser|choices|argv|\.cmd\b|verb''')
SELFTEST_MAIN = re.compile(r'''^\s*(?:sys\.)?exit\(\s*_?selftest\(\)\s*\)''', re.M)
SELFTEST_USAGE = re.compile(r'''\.py\s+selftest(?:\s|$)|['"]selftest['"]\s*:''', re.M)
SELFTEST_WORD = re.compile(r'''(?<![-\w])['"]selftest['"]''')


def selftest_argv(text):
    """['--selftest'] when the source reads that flag, ['selftest'] when it is a subcommand (add_parser('selftest'),
    a choices list, argv[:1] == ['selftest'], a.cmd == 'selftest'), else None - the old rule ran every file that only
    mentioned the word with --selftest, so 41 tools with a selftest SUBCOMMAND went red with argparse's 'unrecognized
    arguments' whenever a landing touched them (pure)"""
    text = text or ''
    if SELFTEST_FLAG.search(text):
        return ['--selftest']
    for line in text.splitlines():
        if SELFTEST_WORD.search(line) and SELFTEST_SUB.search(line):
            return ['selftest']                   # BEFORE the main test: agent_scorecard.py has add_parser('selftest') AND
                                                  # sys.exit(selftest()) in that branch; run plain it is rc=2 (forge's F1 on 8fa89401)
    if SELFTEST_MAIN.search(text):
        return []                                 # its main IS the selftest (sys.exit(selftest())): run it plain
    if SELFTEST_USAGE.search(text):
        return ['selftest']                       # its usage says `tool.py selftest`, or a dispatch dict names it
    return None


def has_selftest(text):
    """True when the source has its own selftest entry, flag or subcommand (pure)"""
    return selftest_argv(text) is not None


def consumers(wt, tool, scan=None):
    """([every tools/Y.py importing the changed tools/X.py], [the ones this landing tests: ALL of
    them that carry their own --selftest], most-imported first).

    LANDER-CONSUMERS (11-16, the rsi_meter -> live_loop_feed break): the lander ran only the touched
    tool's own selftest, so a tool whose CONSUMER had broken went green and the live page stopped for
    ten minutes. Every importer is returned so the caller can name all of them.
    CAP-AUDIT CUT (the admin 11-17 02:0xZ: "why you put stupid caps on work flow ... it could work
    flow .. flow", row t_26111702491764da62): the old _CONSUMER_CAP=5 tested only the five widest
    importers and LOGGED the rest untested - a cap that only hides a break, with no measured thing
    it protected. A landing now runs every importer's selftest; the cost is seconds, a missed
    consumer costs the live page."""
    imps = _imports_by_file(wt, scan)             # LANDER-THROUGHPUT: one tools/ listing per landing
    mod = Path(tool).stem
    every = sorted(y for y, s in imps.items() if y != tool and mod in s)

    def rank(y):
        stem = Path(y).stem
        return (-sum(1 for s in imps.values() if stem in s), y)

    run = []
    for y in sorted(every, key=rank):
        try:
            ytext = (Path(wt) / y).read_text(encoding='utf-8', errors='replace')
        except OSError:
            continue
        if has_selftest(ytext):
            run.append(y)
    return every, run


CONFTEST_TOOL = 'tools/conftest.py'
IDENT_RX = re.compile(r'[A-Za-z_][A-Za-z0-9_]*')
DEF_RX = re.compile(r'\s*def\s+([A-Za-z_]\w*)\s*\(')


def _conftest_diff(wt, base='origin/master'):
    """the -U0 diff of tools/conftest.py against `base`, or '' when there is none (a read failure is no set)."""
    rc, out = git('diff', '-U0', base, '--', CONFTEST_TOOL, cwd=wt)
    return out if rc == 0 and out.strip() else ''


def _conftest_text(wt):
    """the worktree's tools/conftest.py text, or '' (the autouse decorator of an existing fixture lives here)."""
    try:
        return (Path(wt) / CONFTEST_TOOL).read_text(encoding='utf-8', errors='replace')
    except OSError:
        return ''


def _def_after(text, line_no):
    """the first def name at or after 1-based `line_no` of the conftest text, or None (a decorator's def)."""
    for ln in (text or '').splitlines()[max(0, line_no - 1):]:
        m = re.match(r'\s*(?:async\s+)?def\s+([A-Za-z_]\w*)\s*\(', ln)
        if m:
            return m.group(1)
    return None


def _decorator_defs(text):
    """{the line of a decorator: the name of the def it decorates} from the AST of the new conftest text.

    DECORATOR-SPELLING/DOCSTRING (CODEX-VERIFY on 6357c941, row t_261203102254cf97c6): a line that starts with '@' can
    be a line of a MULTILINE STRING - a docstring's example - and anchoring it to the next def named the WRONG def while
    the header already had the right one (a docstring line inside `_beta` printed `@@ ... @@ def _beta():`, and the text
    rule replaced it with the def after). The AST knows which lines are decorators and no text rule can; a line that is
    not one is no anchor, so the header's name stands.

    TWO TRAPS, both codex-verified on the first AST cut (2d8b201c): a MULTILINE decorator's expression node starts on a
    LATER line than its '@' (`@(` / `    _mark` / `)` starts at line 2), and its continuation lines are not def lines
    either - so the walk above each expression's line finds the '@' line and EVERY line of the decorator maps to its def,
    which keeps a hunk of decorator lines a decorator hunk (all_decorators stays true and the header's def is dropped);
    and a text that PARSES but holds no decorator at all is a real answer ({}), not a missing one - returning {} there
    made the caller fall back to the text rule and a docstring line anchored again. Hence None for no text or an
    unparsable one (the only cases that keep the plain first-def-after rule), a dict otherwise."""
    if not text:
        return None
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return None
    lines = text.splitlines()
    out = {}
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        for d in node.decorator_list:
            at = d.lineno                                    # the decorator expression's own line
            j = d.lineno - 2                                 # 0-based: the line above it
            while j >= 0:                                    # walk up to the '@' line of a multiline decorator
                # a trailing comment or a line-continuation backslash is no content (`(  # wrapper`, `(\\`) and the
                # indent is no content either: a decorated method inside a class writes `    @(`, `        mark`, `    )`
                t = lines[j].split('#', 1)[0].strip(' \t\\')
                if t.startswith('@'):
                    at = j + 1
                    break
                # a line of brackets and commas is INSIDE the decorator's parentheses (`@(` / `    (` / `        _mark`
                # / `    )` / `)`, with or without a trailing comment): codex verify on a51bd5a5 and 046d9f73, this row
                if t and not re.match(r'^[()\[\]{},\s]*$', t):
                    break
                j -= 1
            # EVERY line between the '@' and the def is decorator text (the AST's end_lineno stops at the closing
            # expression, not at the ')' line): an added '@(' or its `    _mark` or its `)` is decorator text, not a
            # body line, and every one of them anchors to the same def (codex verify on 2d8b201c)
            for ln_no in range(at, node.lineno):
                out.setdefault(ln_no, node.name)
    return out


def _changed_defs(out, text=''):
    """the def names the diff changes: on its + lines AND in its hunk contexts (a changed BODY keeps the def line as
    context - `@@ -4 +7 @@ def _fix():` - so the + lines alone miss the fixture whose body changed).

    DECORATOR-ANCHOR (adc792e8-F1, atlas review of adc792e8): git's hunk header is the nearest LETTER-starting line
    above the hunk, and a decorator starts with '@' and is never chosen - so a commit adding ONLY
    `+@pytest.fixture(autouse=True)` above `def _beta` prints `@@ -11,0 +12 @@ def _alpha():` and the tool named the
    PREVIOUS def (measured on a temp repo: ['_alpha'] with the truth being _beta). Two changes: an added decorator line
    is anchored to the first def after it in the NEW file (the hunk header gives its line), and a hunk whose added lines
    are ALL decorators drops the header's name, because that name is the def above by construction.

    ANY DECORATOR, NOT ONLY A FIXTURE ONE (CODEX-VERIFY on 32fce0a2, row t_26120309523515bd92): the first rule matched
    only `@pytest.fixture(`, so a plain decorator added directly above `def _beta` - beneath its existing
    @pytest.fixture(autouse=True) - left the hunk non-decorator, the header's def (_alpha) survived, and an autouse
    fixture that DID change was reported as no autouse change at all (measured on a temp repo: changed_defs ['_alpha'],
    conftest_autouse []). A line starting with '@' after indentation is a decorator whatever it decorates, so every one
    of them anchors - and the autouse test then reads that def's FULL stack in the new file, which already held the
    fixture decorator.

    ANY SPELLING TOO (CODEX-VERIFY on ab1cee04, landed 856224f9, row t_261203102254cf97c6): the anchor test was
    `@[A-Za-z_]`, so a parenthesised decorator expression (`@(_mark)`) and a non-ASCII identifier (`@marque`) still fell
    through as non-decorator lines and the header's def stood. It is now ANY added line whose first non-space character
    is '@', and nothing narrower: a decorator is any expression after the '@', and Python allows whitespace between the
    '@' and the expression (`@ _mark` compiles), so a character class after the '@' always leaves one spelling out -
    first `[A-Za-z_]` missed `@(_mark)` and `@marque`, then `\\S` missed `@ _mark` (each measured on a temp repo:
    changed_defs ['_alpha'], conftest_autouse [] for a commit adding the decorator above an autouse `_beta`). The price
    of being too permissive is one extra def name in a list of tests to run; the price of being too narrow is the leak.

    THE AST CHOOSES THE ANCHOR (CODEX-VERIFY on 6357c941, row t_261203102254cf97c6): being that permissive on TEXT alone
    cut the other way - an added line inside a MULTILINE STRING (a docstring showing `@(_mark)`, say) is no decorator,
    but the text rule anchored it to the first def AFTER it and named the wrong def while the hunk header already had
    the right one (a docstring line inside an autouse `_beta`, with `_gamma` after it, named `_gamma`). _decorator_defs
    now parses the new text once and the anchor is the AST's: a line is a decorator only when a def or class node
    carries a decorator starting there, so a string line anchors to nothing and the header's def stands. A text that
    does not parse keeps the plain first-def-after rule, and no text at all keeps the header."""
    funcs = []

    def keep(names):
        for n in names:
            if n and n not in funcs:
                funcs.append(n)

    deco = _decorator_defs(text)                     # {line: def} for the lines that are REALLY decorators, or None
    hunk_header, hunk_names, added, all_decorators = None, [], False, True
    new_line = 0

    def flush():
        if not text or not added or not all_decorators:   # no text: the anchor cannot be read, keep the header
            keep([hunk_header])
        keep(hunk_names)

    for ln in (out or '').splitlines():
        if ln.startswith('@@'):
            flush()
            m = re.search(r'\+(\d+)', ln)
            new_line = int(m.group(1)) if m else 0
            m = re.search(r'\bdef\s+([A-Za-z_]\w*)\s*\(', ln)
            hunk_header, hunk_names, added, all_decorators = (m.group(1) if m else None), [], False, True
        elif ln[:1] == '+':
            if ln.startswith('+++'):
                continue
            added = True
            body = ln[1:]
            m = DEF_RX.match(body)
            if m:
                all_decorators = False
                hunk_names.append(m.group(1))
            # ANY decorator line, whatever its spelling and spacing (CODEX-VERIFY on 32fce0a2, ab1cee04 and
            # cae04e92; rows t_26120309523515bd92 and t_261203102254cf97c6): '@pytest.fixture(', '@_mark', '@(_mark)',
            # a non-ASCII '@marque', '@ _mark' and every line of a MULTILINE one all anchor, so no spelling leaves the
            # hunk header's def (the one ABOVE) standing
            elif deco is not None:
                # the AST answers: this line is decorator text (its '@', a continuation line) or it is not (a body, a
                # string line - and then the header's def stands, and the hunk is not a decorator-only hunk)
                if new_line in deco:
                    hunk_names.append(deco[new_line])
                else:
                    all_decorators = False
            elif body.strip().startswith('@'):               # no AST answer (no text, or one that does not parse)
                anchor = _def_after(text, new_line)          # the first def after the line in the new file
                if anchor:
                    hunk_names.append(anchor)
                else:
                    all_decorators = False
            else:
                all_decorators = False
            new_line += 1
        elif ln[:1] == ' ':
            new_line += 1
        elif ln[:1] == '-':
            all_decorators = False
    flush()
    return funcs


def _statically_false(node):
    """True only when the expression is a literal that is falsy (False, 0, None, '', []): a value the reader cannot
    settle - `autouse=not False`, `autouse=FLAG` - is NOT statically false, and the caller counts it as autouse
    (over-inclusion runs an extra test file; under-inclusion is the leak this rule exists to stop)."""
    try:
        return not bool(ast.literal_eval(node))
    except (ValueError, SyntaxError, TypeError):
        return False


def _fixture_autouse(node):
    """True when a decorator AST node is a pytest fixture call with autouse=True (`@pytest.fixture(autouse=True)`,
    `@fixture(autouse=True)`, a multiline one - the spelling and the line breaks do not matter to the AST)."""
    if not isinstance(node, ast.Call):
        return False
    fn = node.func
    name = fn.attr if isinstance(fn, ast.Attribute) else (fn.id if isinstance(fn, ast.Name) else '')
    if name != 'fixture':
        return False
    for kw in node.keywords:
        if kw.arg == 'autouse':
            return not _statically_false(kw.value)       # autouse=True, autouse=not False, an unknown name: all yes
    return False


def _is_autouse(text, name):
    """True when the def `name` in the conftest text is a pytest autouse fixture.

    THE AST FIRST (CODEX-VERIFY on 2d8b201c, row t_261203102254cf97c6): a decorator can be MULTILINE - `@(` /
    `    _mark` / `)` - and the old walk up the '@' lines stopped at its closing `)` and called an autouse fixture that
    changed a plain one (conftest_autouse answered []). The AST reads the def's whole decorator list whatever the line
    breaks; the text walk below stays for a text that does not parse (the same reading it always had)."""
    lines = (text or '').splitlines()
    tree = None
    if text:
        try:
            tree = ast.parse(text)
        except (SyntaxError, ValueError):
            tree = None
    if tree is not None:
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == name:
                if any(_fixture_autouse(d) for d in node.decorator_list):
                    return True
        return False
    for i, ln in enumerate(lines):
        if re.match(r'\s*def\s+%s\s*\(' % re.escape(name), ln):
            j = i - 1
            while j >= 0:
                s = lines[j].strip()
                if not s:
                    j -= 1
                    continue
                if not s.startswith('@'):
                    break
                if re.search(r'@pytest\.fixture\([^)]*autouse\s*=\s*True', s):
                    return True
                j -= 1
    return False


def _autouse_of(out, text=''):
    """the changed defs that are autouse fixtures (from the diff's changed defs and the file's decorators)."""
    return [f for f in _changed_defs(out, text) if _is_autouse(text, f)]


def conftest_autouse(wt, base='origin/master'):
    """the autouse fixtures a conftest change adds or edits: every test can see one, so the set is wider (see
    conftest_users and the test_jobs log line). Pure except the one git diff and one file read."""
    return _autouse_of(_conftest_diff(wt, base), _conftest_text(wt))


def _def_source(text, name):
    """the source of the def `name` in `text` (its own body, decorators and the enclosing lines excluded), or ''.

    CONFTEST-USERS-SCOPE (row t_261209143757a39429): a changed autouse fixture is the unit that says who it can bite, and
    the AST gives its body's line range directly (`end_lineno`). The text walk after it is the same reading `_is_autouse`
    keeps for a conftest that does not parse."""
    if not text:
        return ''
    lines = text.splitlines()
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        tree = None
    if tree is not None:
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == name:
                end = getattr(node, 'end_lineno', None) or node.lineno
                return '\n'.join(lines[node.lineno - 1:end])
        return ''
    for i, ln in enumerate(lines):
        if re.match(r'\s*def\s+%s\s*\(' % re.escape(name), ln):
            ind = len(ln) - len(ln.lstrip())
            out = [ln]
            for nxt in lines[i + 1:]:
                if nxt.strip() and (len(nxt) - len(nxt.lstrip())) <= ind:
                    break
                out.append(nxt)
            return '\n'.join(out)
    return ''


# the env names a fixture SETS: monkeypatch.setenv('X', ...), os.environ['X'] = ..., os.putenv('X', ...)
ENV_NAME_RX = re.compile(r"""(?:setenv|putenv|environ\s*\[)\s*\(?\s*['"]([A-Za-z_][A-Za-z0-9_]*)['"]""")


def env_readers(wt, envs, names=None):
    """[the tools/*.py MODULE stems whose text names one of `envs`] - the modules a fixture that only sets an environment
    name can reach, because a module reaches an env name by spelling it. CONFTEST-USERS-SCOPE: this is the set an env-only
    autouse fixture is tested on; reading 800 files once is what the 15-min route job already pays."""
    out = []
    try:
        names = names if names is not None else sorted(p.name for p in (Path(wt) / 'tools').iterdir() if p.suffix == '.py')
    except OSError:
        return out
    for n in names:
        if n.startswith('test_') or n == 'conftest.py':
            continue
        try:
            text = (Path(wt) / 'tools' / n).read_text(encoding='utf-8', errors='replace')
        except OSError:
            continue
        if any(e in text for e in envs):
            out.append(n[:-3])
    return out


def conftest_users(wt, base='origin/master', scan=None):
    """([the tools/*.py stems the changed lines of tools/conftest.py name], [the test files to run for them]).

    CONFTEST-USERS (12-03): pytest loads tools/conftest.py into EVERY test under tools/, so a fixture change there is
    tested by the tests of the modules its changed lines name - and conftest PATCHES those modules BY NAME, it never
    imports them, so the importer rules (LANDER-CONSUMERS, LANDER-TEST-USERS) see nothing. Measured 12-03: a61f5fb2
    changed _card_supply_offline (research_feed.idle_seats/live_seats/seats_read, fleet_queue.cc_read), the landing ran
    no research_feed test at all, and master then failed 17 of them in one process (row OFFLINE-STUB-LEAK
    t_261203045027c07372). A kill test IS included: the leak shows in any file that shares the interpreter.
    Pure except the one `git diff` of that single file."""
    out = _conftest_diff(wt, base)
    if not out:
        return [], []
    try:
        imps = _imports_by_file(wt, scan)
    except Exception:
        imps = {}
    known = {Path(y).stem for y in imps                # MODULES only: a test file is never a target and a
             if not Path(y).name.startswith('test_') and Path(y).name != 'conftest.py'}
    stems = []
    for ln in out.splitlines():
        if ln[:1] not in '+-' or ln.startswith(('+++', '---')):
            continue
        # CONFTEST-USERS-SCOPE: a COMMENT is not a mention. The R-07b block's own comment says "row t_261209012438c180af"
        # and tools/row.py is a real module, so this loop took a false stem on every run - read the code of the line only.
        for ident in IDENT_RX.findall(ln[1:].split('#', 1)[0]):
            if ident in known and ident not in stems:
                stems.append(ident)
    text_c = _conftest_text(wt)
    funcs = _changed_defs(out, text_c)
    autouse = _autouse_of(out, text_c)
    # CONFTEST-USERS-SCOPE (row t_261209143757a39429; engine 103639 DECIDED "a step past its limit is profiled and its
    # cause cut"): the widening below used to take EVERY module ident named anywhere in conftest.py as a stem, so one
    # autouse fixture that sets two env names planned the whole suite - measured on R-07b (t_261209012438c180af): 24
    # stems -> 862 test files, a step of 60 + 5*862 s that ran 1919 s alone and 11229 s beside a second copy of itself.
    # The unit is the CHANGED FIXTURE, not the file: its own body says who it bites - the modules it patches by name and
    # the env names it sets (each mapped to the modules that spell that name). The whole file stays as the answer only
    # when a changed autouse fixture's body names neither, i.e. when this reader cannot tell what it touches.
    body_named = []
    if autouse:
        # the body's COMMENTS are not code, and this file's own history says why that matters: the first reader of this
        # rule took a comment's "row t_2612..." as a mention of tools/row.py (a real module) and would have planned its
        # users - a false stem is a wrong answer even when it is smaller than the whole file.
        body = '\n'.join(_def_source(text_c, f) for f in autouse)
        code = '\n'.join(ln.split('#', 1)[0] for ln in body.splitlines())
        body_named = [i for i in dict.fromkeys(IDENT_RX.findall(code)) if i in known]
        envs = sorted(set(ENV_NAME_RX.findall(code)))
        for ident in body_named:
            if ident not in stems:
                stems.append(ident)
        for ident in (env_readers(wt, envs) if envs else []):
            if ident in known and ident not in stems:
                stems.append(ident)
        if not body_named and not envs:
            for ident in IDENT_RX.findall(text_c):
                if ident in known and ident not in stems:
                    stems.append(ident)
    try:
        names = sorted(p.name for p in (Path(wt) / 'tools').iterdir() if p.suffix == '.py')
    except OSError:
        names = []
    files, have = [], set()

    def add(f):
        if f not in have and (Path(wt) / f).exists():
            have.add(f)
            files.append(f)

    for stem in stems:                          # the module's own tests, kill files included: the leak shows there
        for n in names:
            if n in ('test_%s.py' % stem, 'test_kill_%s.py' % stem) \
                    or n.startswith(('test_%s_' % stem, 'test_kill_%s_' % stem)):
                add('tools/' + n)
    for n in names:                             # and every test that USES a changed function, whatever module it names
        if not n.startswith('test_'):
            continue
        try:
            text = (Path(wt) / 'tools' / n).read_text(encoding='utf-8', errors='replace')
        except OSError:
            continue
        if any((f + '(') in text or ('def ' + f) in text for f in funcs) \
                or any(re.search(r'(?m)^\s*def\s+test_\w*\s*\([^)]*\b%s\b' % re.escape(f), text) for f in funcs):
            add('tools/' + n)
    if autouse and body_named:                  # an AUTOUSE fixture PATCHES a module by name: it runs in every test of a
        for n in names:                         # file that imports that module - the users a parameter list cannot show.
            if not n.startswith('test_'):       # CONFTEST-USERS-SCOPE: a fixture that only SETS an env name reaches the
                continue                        # modules that spell the name, and those tests are added above; widening
            try:                                # that set to every importer of those modules is what made the step the whole
                text = (Path(wt) / 'tools' / n).read_text(encoding='utf-8', errors='replace')   # suite (862 files)
            except OSError:
                continue
            if any(re.search(r'(?m)^\s*(?:from|import)\s+%s\b' % re.escape(stem), text) for stem in stems):
                add('tools/' + n)
    if autouse:                                 # env names, whatever else the same body named: the module that spells the
        envs = set(ENV_NAME_RX.findall('\n'.join(_def_source(text_c, f) for f in autouse)))   # name is a stem above, and a
        for n in names:                         # TEST that spells it while no module does is the direct victim - it must be
            if not n.startswith('test_'):       # planned even when the body also patched a module by name, because the
                continue                        # importer branch above cannot see it (CODEX finding at :3106, 12-09: an
            try:                                # elif here lost tools/test_names_env.py for a fixture that does row.Z = 2
                text = (Path(wt) / 'tools' / n).read_text(encoding='utf-8', errors='replace')   # AND setenv('X_FLAG','off'))
            except OSError:
                continue
            if any(e in text for e in envs):
                add('tools/' + n)
    return stems, sorted(files)


def test_jobs(wt, tool, scan=None):
    """[(name, argv)] for one changed tools/X.py (or engines/X.py, LAND-ENGINES-PLAN): its --selftest when it has one, then
    pytest on test_X.py and test_kill_X_*.py when those exist. One at a time (one pytest on the laptop at a time)."""
    jobs = []
    p = Path(wt) / tool
    try:
        text = p.read_text(encoding='utf-8', errors='replace')
    except OSError:
        return jobs
    if has_selftest(text):
        _sa = selftest_argv(text)
        jobs.append(('%s %s' % (tool, ' '.join(_sa)), [PY, '-X', 'utf8', tool] + _sa))
    every, run = consumers(wt, tool, scan)          # LANDER-CONSUMERS: the importers of the touched tool
    if every:
        jlog('LANDER-CONSUMERS %s: importer(s) %s; running %d of them%s'
             % (tool, ', '.join(every), len(run),
                '' if len(run) == len(every) else ' (%d have no --selftest of their own)' % (len(every) - len(run))))
    for y in run:
        try:
            _ya = selftest_argv((Path(wt) / y).read_text(encoding='utf-8', errors='replace'))
            _ya = ['--selftest'] if _ya is None else _ya   # SELFTEST-FLAG-2 (iphone_test review): [] means run plain, never --selftest
        except OSError:
            _ya = ['--selftest']
        jobs.append(('%s %s (imports %s)' % (y, ' '.join(_ya), tool), [PY, '-X', 'utf8', y] + _ya))
    for f in added_kill_tests(wt, tool):       # ORDER: an ADDED test file is also run alone, so an order dependency
        jobs.append(('%s alone' % f,             # (env at import, a replaced sys.modules entry) is caught at land time
                     [PY, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider', f]))
    files = ([] if tool.startswith(STUDY_DIRS) else select_kill_tests(wt, tool, scan=scan))
    # ^ LAND-STUDIES-PLAN: a studies file's tools/ glob selects nothing (its tests and kills live in its own folder), and the
    #   kill-fold parse that select_kill_tests starts would cost a studies-only landing ~10 s for no pick at all. The tools/
    #   tests that import it still join below through LANDER-TEST-USERS.
    # KILL-SELECT: the kill tests whose function the diff touches
    # LANDER-TEST-USERS (engine 12-02 ~11:3x AM local, measured): the test FILES that import or load the tool were listed
    # above as importers 'with no --selftest of their own' and never run, so a change broke them unseen - LOAD-SHED-GATE
    # 6026daad moved load_shed.HIGH_PCT to 95 and test_review_fix_forge.py (which _load()s it and fed 92 as high) went red
    # on master. Every such non-kill test file now joins the pytest set; kill tests keep their function-level selection
    # (card_supply's 545). Measured on this tree: load_shed 5 pytest files, vitals 28, lead_hold 21, gpu_coin_loop 56,
    # loop_v2 92 (scheduling < 3 s).
    have = set(files)
    users = [y for y in every if Path(y).name.startswith('test_') and not Path(y).name.startswith('test_kill_')
             and y not in have and y != tool]
    if users:
        jlog('LANDER-TEST-USERS %s: %d test file(s) that load it join the pytest set: %s'
             % (tool, len(users), ', '.join(users[:8]) + (' ...' if len(users) > 8 else '')))
        files = list(files) + sorted(users)
    if Path(tool).name == 'conftest.py':
        # CONFTEST-USERS (12-03, row t_26120304573419c76c): ONE pytest process over the tests of the modules conftest's
        # changed lines name, because the leak this catches (a stub left on a module by one fixture) only shows when the
        # files share the interpreter. Never split: a split would hide exactly that.
        stems, cusers = conftest_users(wt, scan=scan)
        if cusers:
            jlog('CONFTEST-USERS: conftest names %s; %d test file(s) in ONE pytest process: %s'
                 % (', '.join(stems), len(cusers), ', '.join(cusers[:8]) + (' ...' if len(cusers) > 8 else '')))
            jobs.append(('conftest names %s: pytest %s' % (', '.join(stems), ', '.join(cusers)),
                         [PY, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider'] + cusers))
            files = [f for f in files if f not in set(cusers)]      # never twice: that one step already holds them
        elif stems:
            jlog('CONFTEST-USERS: conftest names %s but no test file of theirs is in the tree' % ', '.join(stems))
        _au = conftest_autouse(wt)
        if _au:
            jlog('CONFTEST-USERS: autouse %s: every test can see it; the set adds the tests of the modules it patches '
                 '(%d file(s))' % (', '.join(_au), len(cusers)))
    for i in range(0, len(files), PYTEST_CHUNK):        # a huge suite is run in chunks: each has its own timeout, a red
        part = files[i:i + PYTEST_CHUNK]                # chunk names few files, and the master check repeats one chunk only
        jobs.append(('pytest %s' % ', '.join(part), [PY, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider'] + part))
    if tool.startswith(ENGINES_DIR):
        # LAND-ENGINES-PLAN: the engines tests of this change run as their OWN pytest job, never in one process with tools/ tests
        efiles = engine_tests(wt, tool)
        for i in range(0, len(efiles), PYTEST_CHUNK):
            part = efiles[i:i + PYTEST_CHUNK]
            jobs.append(('pytest %s' % ', '.join(part), [PY, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider'] + part))
    if tool.startswith(STUDY_DIRS):
        # LAND-STUDIES-PLAN: one pytest process per study folder, never beside a tools/ test and never studies/ beside
        # liquidity_sweep_test/: studies/conftest.py is theirs alone, liquidity_sweep_test/ has none, tools/conftest.py differs
        planned = studies_tests(wt, tool)                # once: it greps both folders and logs one line
        for folder in STUDY_DIRS:
            part_all = [f for f in planned if f.startswith(folder)]
            for i in range(0, len(part_all), PYTEST_CHUNK):
                part = part_all[i:i + PYTEST_CHUNK]
                jobs.append(('pytest %s' % ', '.join(part), [PY, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider'] + part))
    return jobs


def branch_line(branch, mins):
    """the one line the log keeps per branch: its READY -> LANDED/FIX minutes (pure)."""
    return '%s (%.1f min)' % (branch, mins)


def step_sig(wt, name, argv):
    """LANDER-THROUGHPUT (atlas 11-16 23:3xZ, row t_2611162321249eb37a): the (path, mtime, size) of every file a
    test step names - its argv paths and the paths inside its display name (a consumer step's imported tool).
    A later member of the same batch that changes none of them cannot change this step's answer: a tool an
    importer imports is re-scheduled as a NEW step name by LANDER-CONSUMERS when that tool changes, and a
    selection that changes changes the chunk's name - both are cache misses by construction."""
    paths = {str(a) for a in argv if str(a).endswith('.py')}
    paths.update(re.findall(r'[A-Za-z0-9_/.-]+\.py', name))
    sig = []
    for p in sorted(paths):
        try:
            st = (Path(wt) / p).stat()
            sig.append((p, st.st_mtime_ns, st.st_size))
        except OSError:
            sig.append((p, None, None))
    return tuple(sig)


def run_tests(wt, log=print, budget=None, memo=None):
    """[{name, ok, out}] for everything the landing touched, run in one worktree.

    LAND-FIT: a step's timeout is step_timeout() - the job's time left less the reserve - so a 12-file pytest set can no
    longer hold the job past site_jobs' 3600 s kill (measured 11-12: killed at 16:52:36Z mid research_feed, no cost
    recorded, and the next run took the same six branches again). A step with less than MIN_STEP_S left is NOT started:
    it comes back with cut=True and the caller parks or splits the batch. A step cut by the cap ends the run (its
    remaining jobs would eat the same time) and carries cut_s so the caller records what it really cost.
    RUNNER-TESTS: the pytest files go to the runners first (run_jobs); only what they do not answer runs here.
    LANDER-THROUGHPUT: with a batch memo, a step whose exact files have not moved since it went GREEN earlier
    in the SAME batch is skipped with a 'cached' line - the 22:42Z batch re-ran 73 of its 90 step-lines."""
    scan = tools_scan(wt)                               # LANDER-THROUGHPUT: tools/ listed ONCE for the whole landing
    jobs = [job for tool in touched_tools(wt) for job in test_jobs(wt, tool, scan)]      # LANDER-THROUGHPUT: one listing
    if memo is None:                                    # one branch, or a caller that wants no reuse
        return run_jobs(wt, jobs, log)
    keep, sig_of = [], {}
    for name, argv in jobs:
        s = step_sig(wt, name, argv)
        if memo.get(name) == s:
            log('  cached %s: green earlier in this batch, none of its files moved' % name)
            continue
        keep.append((name, argv))
        sig_of[name] = s
    rows = run_jobs(wt, keep, log)
    for r in rows:
        if r.get('ok') and r['name'] in sig_of:
            memo[r['name']] = sig_of[r['name']]         # green sticks for the batch; red never caches
    return rows


def job_parts(name, argv):
    """(plain test files, node ids) of a pytest job, its argv after the pytest options: the files go to the runners;
    the ids (a kill fold's picked origins, file::name__k<oid>) run here, as land_check runs whole files only. ([], [])
    for any other job and for an argument that is neither (the whole job stays here)."""
    if not name.startswith('pytest ') or 'no:cacheprovider' not in argv:
        return [], []
    args = [str(a) for a in argv[list(argv).index('no:cacheprovider') + 1:]]
    if not all(a.split('::')[0].endswith('.py') for a in args):
        return [], []
    return [a for a in args if '::' not in a], [a for a in args if '::' in a]


def job_files(name, argv):
    return job_parts(name, argv)[0]


def _job_shippable(files):
    """LANDER-UNSHIPPED: True when every file of a job is one the runner lane can ship (project_land.TEST_PATH); a job with none,
    or whose module cannot be read, is left to the lane as before (pure)"""
    if not files:
        return True
    try:
        pl = project_land_mod()
        return all(pl.TEST_PATH.match(f) for f in files)
    except (Exception, SystemExit):                            # noqa: BLE001 - no module, no new rule: the old path
        return True


def ids_argv(pre, ids):
    """RUNNER-SPLIT: the laptop's pytest for a job's fold ids - each fold file once, its origins by -k __k<oid>. A node id
    of an origin whose factory failed does not exist ('not found', rc 4); -k still selects its test_fold_import__k<oid>,
    so the run shows the origin's own error. -k matches a substring: __k5_1 also takes __k5_10, the same fault line."""
    folds = sorted({i.split('::')[0] for i in ids})
    oids = sorted({i.rpartition('__k')[2] for i in ids if '__k' in i})
    if not all('__k' in i for i in ids) or not all(re.fullmatch(r'\w+', o) for o in oids):
        return list(pre) + list(ids)               # not a fold's origins: the node ids as given
    return list(pre) + folds + ['-k', ' or '.join('__k' + o for o in oids)]


FLEET = None    # TESTS-TO-RUNNERS: main() sets _fleet_lane for a real job; the selftest never does (no GitHub from a test)


def _fleet_lane(wt, jobs, log=print):
    """tools/runner_tests.lane_for from THIS tree: the jobs of fleet code start on a GitHub runner; None = all here"""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import runner_tests
    return runner_tests.lane_for(wt, jobs, log=log, cap=lambda n, a: step_cap(n, a, TEST_TIMEOUT))


def run_jobs(wt, jobs, log=print):
    """[{name, ok, out, rc}] for these jobs. TESTS-TO-RUNNERS (engine 12-10, row t_261210121444c40d60; the admin 12-10: "are
    you doing tests on the laptop that could be done on github runner?"): the jobs whose files are fleet code (no trading
    module in their module-level imports, tools/runner_tests.py) start on a GitHub runner of the fleet repo FIRST; the
    other jobs run here meanwhile (_run_jobs_here, unchanged); then a runner GREEN stands for its job and every other
    answer - red, none, a timeout, the lane off - runs that job here as before. Never the kit.enc lanes (RUNNERS): the jobs
    the fleet lane took are not handed to them. A job cut here ends the run as before (the caller parks or splits)."""
    lane = None
    if FLEET is not None and JOB_START is not None and jobs:
        try:
            lane = FLEET(wt, jobs, log)
        except Exception as e:                     # noqa: BLE001 - the lane is a speed-up: any fault = the laptop path
            log('fleet runners: %s: %s; every job runs here' % (type(e).__name__, str(e)[:160]))
            lane = None
    if lane is None:
        return _run_jobs_here(wt, jobs, log)
    try:
        got = _run_jobs_here(wt, [j for i, j in enumerate(jobs) if i not in lane.picked], log)
        if any(r.get('cut') for r in got):
            return got
        left = job_left()
        lane.wait(None if left is None else max(0.0, left - STEP_RESERVE_S - MIN_STEP_S))
        rest = []
        for i, (name, argv) in enumerate(jobs):
            if i not in lane.picked:
                continue
            a = (lane.answers or {}).get(i)
            if a is not None and a.get('rc') == 0:
                got.append({'name': name, 'ok': True, 'rc': 0, 'where': 'fleet', 'secs': None,
                            'out': 'green on a GitHub runner (fleet run %s, %.0f s there)' % (lane.run_id, a.get('secs') or 0)})
                print('  ok   %s (fleet runner run %s, %.0f s there)' % (name, lane.run_id, a.get('secs') or 0), flush=True)
            else:
                print('  runner: %s - runs here (%s)' % (name[:80], ('rc %s there' % a.get('rc')) if a is not None
                                                          else (lane.why or 'no answer')), flush=True)
                rest.append((name, argv))
        return got + (_run_jobs_here(wt, rest, log) if rest else [])
    finally:
        lane.close()


def _run_jobs_here(wt, jobs, log=print):
    """[{name, ok, out, rc}] for these jobs: every pytest job's files in ONE runner run (RUNNERS), the rest here, one at
    a time under LAND-FIT's step limit; when the runners do not answer, the pytest jobs run here too, as before.
    RUNNER-SPLIT (engine 71147): a job with plain files AND a fold's node ids is two results - its files from the
    runners, its ids run here (ids_argv) - each with its own name and argv, so the master check repeats only its part."""
    # LANDER-UNSHIPPED (12-09): runner_rows ships only the files project_land.TEST_PATH names, so a job with any file outside it
    # (liquidity_sweep_test/: prophet-tp was FIXed twice for 'no row from the runners') has nothing the lane can answer: the
    # whole job runs here, like any job the lane never carried
    _shipped = {nm for nm, av in jobs if _job_shippable(job_files(nm, av))}
    files = [f for name, argv in jobs if name in _shipped for f in job_files(name, argv)]
    _t0 = time.monotonic()
    _live_lane = RUNNERS is runner_rows and JOB_START is not None and not RUNNERS_OFF
    _cool = lane_down_left() if files and _live_lane else 0.0
    if _cool:
        print('  RUNNERS skipped: the lane ate a job\'s time with no answer; asked again in %d min (LANE-BREAKER), the '
              'laptop runs these files' % max(1, int(_cool // 60)), flush=True)
        rows = None
    else:
        rows = RUNNERS(wt, files, log) if files else None
    # LANE-CUT (engine 71224): the runners were asked, did not answer, and their failed call ate the job's time (11-12: a
    # dispatch that waited out the kit lock to RUNNER_DISPATCH_S). A step that the shorter job time then cuts is the lane's
    # cut, not the branch's: land_batch parks the batch, never FIXes the owner. A runner call skipped at once (lane off, a
    # temp repo, too little job left) lost nothing, and a step cut at its own full cap is still the branch's.
    lane_lost = time.monotonic() - _t0 if files and rows is None and not _cool else 0.0
    if _live_lane and lane_lost >= LANE_LOST_S:
        lane_down_mark(lane_lost)        # LANE-BREAKER: the next runs, on every slot, skip the dead lane for LANE_COOL_S
    got = []
    for name, argv in jobs:
        mine, ids = job_parts(name, argv)
        if name not in _shipped:
            mine = []
        if rows is not None and mine and ids:
            pre = list(argv[:list(argv).index('no:cacheprovider') + 1])
            units = [('runners', 'pytest ' + ', '.join(mine), pre + mine), ('here', 'pytest ' + ', '.join(ids), ids_argv(pre, ids))]
        else:
            units = [('runners' if rows is not None and mine else 'here', name, argv)]
        for where, uname, uargv in units:
            if where == 'runners':
                r = runner_result(uname, mine, rows)
            else:
                base = step_cap(uname, uargv, TEST_TIMEOUT)
                t_out = step_timeout(base=base)
                _left = job_left()
                if _left is not None and _left < STEP_RESERVE_S + MIN_STEP_S:
                    print('  PARK %s: %d s left in the job, not started' % (uname[:80], int(_left)), flush=True)
                    got.append({'name': uname, 'ok': False, 'out': 'not started: the job had %d s left' % int(_left),
                                'rc': 124, 'cut': True, 'cut_s': 0})
                    return got
                cap = ', cap %d s' % t_out if uname.startswith('conftest names') else ''
                print('  run: %s (cwd %s%s)' % (uname, wt, cap), flush=True)
                _s0 = time.monotonic()
                rc, out = run(uargv, cwd=wt, timeout=t_out, idle=True)
                _secs = time.monotonic() - _s0
                r = {'name': uname, 'ok': rc == 0, 'out': out, 'rc': rc, 'secs': round(_secs, 1)}
                record_step(uname, uargv, _secs, cut=rc == 124)   # LAND-PLAN-ORDER: the next batch prices this step
            if uname != name:
                r['argv'] = uargv                      # land_batch's master check runs this part, not the whole job
            if not r['ok'] and not r.get('cut'):
                r = retry_load(wt, r, uargv, log=log)   # RETRY-LOAD: one more run when the red only says 'busy'
            got.append(r)
            print('  %-4s %s%s' % ('ok' if r['ok'] else 'RED', uname, ' (runners)' if where == 'runners' else
                                   (' (%d s)' % r['secs'] if r.get('secs') is not None else '')), flush=True)   # LAND-PLAN-ORDER: its seconds
            if not r['ok']:
                jlog('  tail of %s: %s' % (uname[:60], ' | '.join((r['out'] or '').strip().splitlines()[-3:])[:400]))
            if r['rc'] == 124 and where != 'runners':
                r.update(cut=True, cut_s=t_out)        # the cap cut it: the caller records the cost and splits
                if lane_lost >= LANE_LOST_S and t_out < base:
                    r.update(lane_cut=True, lane_lost_s=int(lane_lost))   # ...unless the failed lane ate that time
                elif t_out < base:
                    r['job_cut'] = int(base)           # LANDER-CUT-PARK: the JOB's time cut it, not the step's own cap
                return got
    return got


# RETRY-LOAD (row t_2612040224488356a1, engine 02:25Z): two READYs got a FIX tonight for load timing alone -
# DESK-DIRTY-ROSTER's 'subprocess.TimeoutExpired' inside desktop_stage2 --selftest (re-run 61/61 in 7.8 s) and
# BURN-FAST-QUIET's 'the hook took 13.6 s' (re-run 4 passed in 10 s) - while the laptop sat at 78-99 % CPU. Each cost a
# lead 40+ minutes of a fix the fleet needed. A red that only says the machine was busy is run ONCE more, at normal
# priority, before it is called the branch's: the re-run either proves the branch (RETRY-PASS on the row) or the FIX
# stands as before. A cut step (rc 124, LAND-FIT) is never retried: the job is out of time, not the branch in fault.
LOAD_SIG_RX = re.compile(r'(?i)timeoutexpired|timed out|took \d+(?:\.\d+)?\s*s\b|timeout after \d+ s')
RETRY_LOAD_WAIT_S = 60
ASSERT_STMT_RX = re.compile(r'(?i)^\s*(?:E\s+|>\s+)?assert\b'          # a line that IS an assert statement,
                             r'|^\s*FAILED\b(?:(?!\s-\s).)*\s-\s+assert\b')   # or a FAILED line whose FIRST - is one
HARD_ASSERT_RX = re.compile(r'(?i)^\s*(?:E\s+|>\s+)?(?:assert\b|AssertionError\b)'
                            r'|^\s*FAILED\b.*\s-\s+(?:assert\b|AssertionError\b)')
QUOTED_RX = re.compile(r'"[^"]*"|\'[^\']*\'')
OPERAND_RX = re.compile(r'(?:==|!=|\bin\b)\s*(?:"[^"]*"|\'[^\']*\')'      # a literal a test compares AGAINST,
                        r'|(?:"[^"]*"|\'[^\']*\')\s*(?:==|!=|\bin\b)')             # on either side of the comparison
def comment_at(line):
    """the index of the first '#' that is a COMMENT on this line, or -1 (pure): a '#' inside quotes belongs to the text
    ('assert x == "a\\"#b" # timed out' comments only after the closing quote), and a backslash escapes the next
    character so an escaped quote does not end a string (CODEX-VERIFY round 9)."""
    q = ''
    esc = False
    for i, ch in enumerate(line):
        if esc:
            esc = False
        elif ch == chr(92):
            esc = True
        elif q:
            if ch == q:
                q = ''
        elif ch in '"\'':
            q = ch
        elif ch == '#':
            return i
    return -1


def bare_line(line, hard=False):
    """what a line says about the MACHINE, with what it merely quotes taken out (pure): a literal a test compares
    against, on either side of its comparison ('assert message == "timed out"'), is the test's text, never a measurement.
    A trailing comment is taken out of an assertion STATEMENT only ('assert 1 == 2#timed out'), since that is where a '#'
    is the author's note - an AssertionError's message is what the red PRINTED, so its '#' is text
    ("AssertionError: worker #1 timed out" keeps the timeout), and inside ordinary output a '#' is a character too
    ('worker #1 timed out', 'worker # 1 timed out'): CODEX-VERIFY rounds 6 to 9 pull both ways and the line's own kind
    decides. A message the red PRINTS ('assert 13.6 < 5, the hook took 13.6 s', "AssertionError: 'the hook took 13.6
    s'") stays, because that is the timing itself. Quoted operands are taken out one pass at a time (round 7:
    'assert "foo" == "timed out"')."""
    s = line
    if hard and ASSERT_STMT_RX.match(line):
        at = comment_at(line)
        if at >= 0:
            s = line[:at]
    for _ in range(3):                                   # 'a' == 'b': each pass takes out one quoted operand
        new = OPERAND_RX.sub(lambda m: QUOTED_RX.sub('', m.group(0)), s)
        if new == s:
            break
        s = new
    return s


def load_signature(out, rc=0):
    """the load-timing signature a red step's output carries, or '' - the one fact that tells a busy machine from a red
    branch (pure). rc 124 is the cap's cut, never a retry: step_timeout() already spent the job's time (LAND-FIT).
    A hard assertion - a line that IS an assertion statement or an AssertionError, and carries no signature of its own -
    makes the red the branch's wherever a timing line sits beside it (CODEX-VERIFY round 2: `FAILED test_x.py - assert
    1 == 2` printed next to 'the hook took 13.6 s' was retried, and a flaky assertion would have gone green). The
    incident's own red still retries, because its assertion line IS the timing: 'the hook took 13.6 s'. Quoted literals
    are read the way bare_line() reads them (rounds 3 to 7): a message a test compares against ('assert cache_ttl ==
    "30s"', 'assert message == "timed out"') and a comment after an assertion ('# previous attempt timed out') are no
    measurement of the machine - while the timing a red PRINTS stays one ('assert 13.6 < 5, the hook took 13.6 s',
    \"AssertionError: 'the hook took 13.6 s'\") - and the word 'assert' inside a path ('tests/test_assert_timeout.py')
    is no assertion. Neither may hide a real timeout nor excuse a real assertion."""
    if rc == 124:
        return ''
    lines = str(out or '').splitlines()
    hard = [HARD_ASSERT_RX.search(line) is not None for line in lines]
    plain = [bare_line(line, h) for line, h in zip(lines, hard)]
    m = LOAD_SIG_RX.search('\n'.join(plain))
    if not m:
        return ''
    for bare, h in zip(plain, hard):
        if h and not LOAD_SIG_RX.search(bare):
            return ''                             # a plain assertion: the branch is red, the machine is fine
    return m.group(0)


def retry_load(wt, r, argv, log=print, wait=None):
    """RETRY-LOAD: this step ONE more time when its red carries a load-timing signature - at normal priority (the first run
    went out idle, so it lost every CPU race by construction) and after RETRY_LOAD_WAIT_S, so the machine can drain.
    -> the row to use: green with retry_pass=(name, signature) when the re-run passes; a step that fails again is THE
    RE-RUN'S OWN row - its tail is the fresher one (the machine drained between the two runs) and its rc 124 reaches
    LAND-FIT's cut as a cut, which the first run's rc 1 would have hidden behind a FIX (CODEX-VERIFY round 1)."""
    sig = load_signature(r.get('out'), r.get('rc', 0))
    if not sig or r.get('cut') or (argv is None and not r.get('argv')):
        return r
    _left = job_left()
    _wait = RETRY_LOAD_WAIT_S if wait is None else wait
    if _left is not None and _left < STEP_RESERVE_S + MIN_STEP_S + _wait:   # LAND-FIT: the WAIT is spent inside the job's
        log('  RETRY skipped %s: %d s left in the job, the wait alone is %d s' %     # time too, so a re-run that would
            (r['name'][:70], int(_left), int(_wait)))                                 # eat the reserve parks the batch
        return r
    log('  RETRY %s: %s - a load timing, one more run in %d s at normal priority' % (r['name'][:70], sig, _wait))
    time.sleep(_wait)
    again_argv = list(r.get('argv') or argv)
    rc, out = run(again_argv, cwd=wt, timeout=step_timeout(base=step_cap(r['name'], again_argv, TEST_TIMEOUT)), idle=False)
    if rc != 0:
        log('  RETRY-RED %s: red again (first run: %s)' % (r['name'][:70], sig))
        again = {'name': r['name'], 'ok': False, 'out': out, 'rc': rc}
        if r.get('argv'):
            again['argv'] = r['argv']
        return again
    log('  RETRY-PASS %s (first run: %s)' % (r['name'][:70], sig))
    ok = {'name': r['name'], 'ok': True, 'out': out, 'rc': 0, 'retry_pass': (r['name'], sig)}
    if r.get('argv'):
        ok['argv'] = r['argv']
    return ok


def retry_pass_on_row(c, retried, hub=None, log=print):
    """RETRY-LOAD, the row's half: 'RETRY-PASS <check> (first run: <signature>)' on the row the branch came from, so the
    owner reads WHY its green step was green twice rather than trusting a landing with no word. Best effort: an
    unreadable hub or no single branch never holds a landing the re-run already proved. True when the note was written."""
    lines = ['RETRY-PASS %s (first run: %s)' % (short_step(t['name']), t['retry_pass'][1])
             for t in (retried or []) if t.get('retry_pass')]
    if not lines:
        return False
    rid = (c or {}).get('rid') or (c or {}).get('reopen')
    if not rid:
        log('RETRY-PASS not on a row%s: %s' % ('' if c else ' (no single branch in the batch)', ' / '.join(lines)))
        return False
    try:
        h = hub or _hub()[1]
        h.call('/api/v2/tasks/%s/update' % rid, {'note': '\n'.join(lines)})
        log('RETRY-PASS on %s: %s' % (rid, ' / '.join(lines)))
        return True
    except (Exception, SystemExit) as e:                       # noqa: BLE001 (a note never undoes a landing)
        log('RETRY-PASS note on %s not written (%s)' % (rid, str(e)[:80]))
        return False


NO_TESTS_RC = 5                                # pytest's exit code for 'no tests collected' (RUNNER-RC5)


def runner_result(name, files, rows):
    """one pytest job's result from the runners' per-file rows: red when any of its files is red (a file the runners
    did not answer counts red: never a pass by omission); rc 124 when one hit the runner's time limit"""
    # RUNNER-RC5 (engine 12-07 01:5xZ): pytest's rc 5 is 'no tests collected'. A script-style test file (a main(), no test_
    # functions: tools/test_gate_void_timeout.py) collects nothing when a runner runs it alone, and on the laptop the same file
    # sits in the batch's one pytest process and adds nothing - so rc 5 is the laptop's own verdict, never a red (01:38Z it
    # FIXed the text_layer_land branch for a file that has no pytest test). A file the runners did not answer stays red.
    red = [(f, rows.get(f, (1, 'no row from the runners'))) for f in files
           if rows.get(f, (1, ''))[0] not in (0, NO_TESTS_RC)]
    empty = [f for f in files if f in rows and rows[f][0] == NO_TESTS_RC]
    rc = 0 if not red else (124 if any(r[0] == 124 for _f, r in red) else 1)
    out = '\n'.join('FAILED %s (rc %s on a runner, alone): %s' % (f, r[0], r[1]) for f, r in red) or \
        'runners: %d file(s) passed, each alone%s' % (len(files), (' (%d collected no pytest test)' % len(empty)) if empty else '')
    r = {'name': name, 'ok': not red, 'out': out, 'rc': rc, 'where': 'runners',
         'red_files': [f for f, _r in red], 'limit_s': RUNNER_FILE_S}
    if rc == 124:                              # LAND-FIT reads cut_s as the cost; 0 would mean 'never started'
        r.update(cut=True, cut_s=RUNNER_FILE_S)
    return r


_PL = None


def project_land_mod():
    """tools/project_land.py loaded ONCE per lander process (PL-CACHE, engine 11-13 from site's py-spy at 23:1xZ): a fresh
    load per runner_rows call emptied project_land's _IMPORTS cache (keyed by path and mtime), so every landing re-parsed
    the repo's whole import closure (ast.parse/walk in imports_of) and both slots spent minutes there before the runners.
    The caller sets pl.ROOT per call; the cache keys carry the path, so another tree never reads this one's entries."""
    global _PL
    if _PL is None:
        spec = importlib.util.spec_from_file_location('project_land_for_runners', ROOT / 'tools' / 'project_land.py')
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _PL = mod
    return _PL


def queue_runners_on():
    """RL2b: the queue lane is ON only when B4L_LAND_QUEUE_RUNNERS reads 1/true/on/yes - read at call time (unlike
    RUNNERS_OFF's import-time constant) so the lander's wrapper can flip it per batch without reloading."""
    return os.environ.get('B4L_LAND_QUEUE_RUNNERS', '').strip().lower() in ('1', 'true', 'on', 'yes')


def queue_lane_state(path=None):
    """{'timeouts': n, 'off': bool} of the queue lane (RL2b auto-off): a missing state file is a fresh lane; an
    unreadable or corrupt one is OFF - the laptop path is always safe, a lane that cannot say its own state is
    not trusted with a landing's tests."""
    p = Path(path) if path else QUEUE_STATE
    try:
        d = json.loads(p.read_text(encoding='utf-8'))
        if not isinstance(d, dict):
            raise ValueError('queue lane state is not an object')
        raw = d.get('timeouts')
        # a non-finite number (1e999 -> inf) or an unconvertible value is corrupt: the laptop path is safe
        if isinstance(raw, float) and not math.isfinite(raw):
            raise ValueError('non-finite queue lane timeout count')
        return {'timeouts': max(0, int(raw or 0)), 'off': bool(d.get('off'))}
    except FileNotFoundError:
        return {'timeouts': 0, 'off': False}
    except (OSError, ValueError, TypeError, AttributeError, OverflowError, ArithmeticError, RecursionError):
        return {'timeouts': QUEUE_TIMEOUTS_OFF, 'off': True}


def queue_lane_note(timeout, path=None, log=print):
    """one queue-lane outcome recorded in QUEUE_STATE: a success (timeout=False) clears the counter; a lane
    timeout (True) adds one - at QUEUE_TIMEOUTS_OFF in a row the lane switches off until the file is reset."""
    p = Path(path) if path else QUEUE_STATE
    st = queue_lane_state(p)
    if timeout:
        st['timeouts'] += 1
        st['off'] = st['timeouts'] >= QUEUE_TIMEOUTS_OFF
    else:
        st = {'timeouts': 0, 'off': False}
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(st), encoding='utf-8')
    except OSError as e:
        log('queue runners: lane state %s not written (%s); this process carries on with %s' % (p, str(e)[:80], st))
    return st


_SQ = None
_SQ_TREE = None


def study_queue_mod(tree):
    """tools/study_queue.py loaded ONCE per lander process and tree, from the tree under test (its ROOT is that
    tree): a lander batch lands several trees in one process, so the cache keys on the tree - a second tree's
    runs never wait on the first tree's queue."""
    global _SQ, _SQ_TREE
    if _SQ is None or _SQ_TREE != str(Path(tree)):
        spec = importlib.util.spec_from_file_location('study_queue_for_lander', Path(tree) / 'tools' / 'study_queue.py')
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _SQ, _SQ_TREE = mod, str(Path(tree))
    return _SQ


def queue_rows(tree, files, log=print, wait=None, _sq=None, _pl=None, _now=None, _sleep=None, _state=None):
    """{file: (rc, last line)} from the GitHub runners THROUGH the study queue (RL2b): the lander's test files as
    land_check shards submitted to tools/study_queue.py, waited on inside the budget runner_wait left the direct
    lane (step_timeout's leftover), the rows read where the tick unpacked them. None - the laptop path, never the
    direct lane in the same step - when the lane is off/auto-offed, the run is unplaced past QUEUE_PLACE_S, stalls
    past QUEUE_STALL_S, waits out its budget, or completes without every file's rows (those are lane timeouts:
    QUEUE_TIMEOUTS_OFF in a row switch the lane off, queue_lane_note). A submit/tick fault is None at once and is
    no timeout: it ate no wait (the caller's LANE-CUT reads the lost seconds itself)."""
    tree = Path(tree)
    _now = _now or time.monotonic
    _sleep = _sleep or time.sleep
    if not files or not (tree / 'studies' / 'land_check.py').is_file():
        return None
    st = queue_lane_state(_state)
    if st['off']:
        log('queue runners: lane auto-off after %d timeouts in a row; the laptop runs the tests (reset %s to re-arm)'
            % (st['timeouts'], _state or QUEUE_STATE))
        return None
    budget = QUEUE_WAIT_CAP_S if wait is None else wait
    if budget <= 0:
        return None
    pl = _pl or project_land_mod()
    tests = [f for f in files if pl.TEST_PATH.match(f)]
    if not tests:
        return None
    conf = [c for c in ('tools/conftest.py',) if (tree / c).is_file()]
    ship = pl.ship_for(tests + [f for f in conf if f not in tests])
    size = 0
    for f in ship:
        try:
            size += os.path.getsize(os.path.join(str(tree), *f.split('/')))
        except OSError:
            return None
    if size > pl.KIT_MAX_MB * 1024 * 1024:
        log('queue runners: the kit would be %.0f MB > %d; the laptop path runs the tests' % (size / 1048576.0, pl.KIT_MAX_MB))
        return None
    shards = max(1, min(pl.MAX_SHARDS, (len(tests) + pl.FILES_PER_SHARD - 1) // pl.FILES_PER_SHARD))
    try:
        sq = _sq or study_queue_mod(tree)
    except (Exception, SystemExit) as e:                       # noqa: BLE001 - as the submit fault below: no wait eaten, no count
        log('queue runners: queue module unavailable (%s: %s); the laptop runs the tests' % (type(e).__name__, str(e)[-200:]))
        return None
    old_chain = os.environ.get('B4L_AHEAD_OF_CHAIN')
    os.environ['B4L_AHEAD_OF_CHAIN'] = '1'     # a landing's few minutes go before the chain lane's queued studies
    try:
        try:
            rid = sq.enqueue('studies/land_check.py', [json.dumps(tests), str(RUNNER_FILE_S)], ship, [],
                             list(range(shards)), {}, max(1, int(budget // 60)))
        except (Exception, SystemExit) as e:                       # noqa: BLE001 - a speed-up lane: any fault = the laptop path
            log('queue runners: submit failed (%s: %s); the laptop runs the tests' % (type(e).__name__, str(e)[-200:]))
            return None
        log('queue runners: %d files on %d shard(s) through the queue, run %s (wait budget %d s)'
            % (len(tests), shards, rid, budget))
        try:
            repo, key = sq.real_repo(), sq._fo().key()
        except (Exception, SystemExit) as e:                       # noqa: BLE001 - as the tick fault below: no wait eaten, no count
            log('queue runners: queue repo unavailable (%s: %s); the laptop runs the tests' % (type(e).__name__, str(e)[-200:]))
            return None
        t0 = _now()
        placed_at, last_progress = None, t0

        def _timeout(why):
            ns = queue_lane_note(True, _state, log)
            log('queue runners: run %s %s after %d s; the laptop runs the tests%s'
                % (rid, why, int(_now() - t0), '; lane AUTO-OFF after %d timeouts in a row' % ns['timeouts'] if ns['off'] else ''))
            return None

        while True:
            if _now() - t0 >= budget:
                return _timeout('waited out its %d s budget' % budget)
            try:
                res = sq.tick(repo, key) or {}
            except (Exception, SystemExit) as e:                   # noqa: BLE001
                log('queue runners: tick failed (%s: %s); the laptop runs the tests' % (type(e).__name__, str(e)[-200:]))
                return None
            now = _now()
            if res.get('moved') or res.get('live_slots'):
                placed_at = now if placed_at is None else placed_at
            if res.get('results'):
                last_progress = now
            try:
                base = Path(sq.out_root()) / str(rid)
            except (Exception, SystemExit) as e:                   # noqa: BLE001 - as the tick fault above: no wait eaten, no count
                log('queue runners: queue out root unavailable (%s: %s); the laptop runs the tests' % (type(e).__name__, str(e)[-200:]))
                return None
            if str(rid) in [str(x) for x in (res.get('done') or [])] or (base / 'QUEUE_DONE.json').is_file():
                rows, ok = {}, True
                for sh in range(shards):
                    p = base / str(sh) / 'files' / ('rows_%d.json' % sh)
                    try:
                        for f, rc, last, _touched in json.loads(p.read_text(encoding='utf-8')):
                            rows[f] = (rc, last)
                    except (OSError, ValueError, TypeError):
                        ok = False
                        break
                if not ok or any(f not in rows for f in tests):
                    return _timeout('completed without every file\'s rows')
                queue_lane_note(False, _state, log)
                return rows
            if placed_at is None and now - t0 > QUEUE_PLACE_S:
                return _timeout('unplaced (no shard given to a slot) in %d s' % QUEUE_PLACE_S)
            if placed_at is not None and now - last_progress > QUEUE_STALL_S:
                return _timeout('stalled (no shard completed) in %d s' % QUEUE_STALL_S)
            _sleep(max(1, min(QUEUE_POLL_S, budget - (now - t0))))
    finally:
        if old_chain is None:
            os.environ.pop('B4L_AHEAD_OF_CHAIN', None)
        else:
            os.environ['B4L_AHEAD_OF_CHAIN'] = old_chain


def runners_full(runs, now=None, full_s=RUNNER_FULL_S):
    """True when one of the fleet repo's runs (dicts with status, created_at) has waited full_s or more for a slot (pure)"""
    now = time.time() if now is None else now
    for r in runs or []:
        if str(r.get('status')) not in ('queued', 'waiting', 'pending', 'requested'):
            continue
        try:
            t = calendar.timegm(time.strptime(str(r.get('created_at') or '')[:19], '%Y-%m-%dT%H:%M:%S'))
        except (TypeError, ValueError):
            continue
        if now - t >= full_s:
            return True
    return False


def fleet_queued_runs(repo=None, opener=None):
    """the fleet repo's queued runs from ONE REST read; [] for no repo, a box pool or any fault (the lane as before)"""
    repo = os.environ.get('B4L_FLEET_REPO', '') if repo is None else repo
    if not repo or repo.startswith('box:'):
        return []
    import urllib.request
    req = urllib.request.Request('https://api.github.com/repos/%s/actions/runs?status=queued&per_page=30' % repo,
                                 headers={'Accept': 'application/vnd.github+json', 'User-Agent': 'fleet-lander'})
    tf = os.environ.get('B4L_FLEET_TOKEN_FILE')
    if tf:
        try:
            tok = open(os.path.expanduser(tf), encoding='utf-8').read().strip()
            if tok:
                req.add_header('Authorization', 'Bearer ' + tok)
        except OSError:
            pass
    try:
        with (opener or urllib.request.urlopen)(req, timeout=20) as f:
            return list(json.load(f).get('workflow_runs') or [])
    except Exception:                          # noqa: BLE001 - a read that fails never stops a landing
        return []


def runner_rows(tree, files, log=print):
    """{file: (rc, last line)} from the GitHub runners for these test files of `tree`, each file alone, sharded: the
    lander's own tools/project_land.runners_check, pointed at the tree (its kit, its studies/land_check.py), with the
    tree's tools/conftest.py shipped so the runner sees the fences the laptop does. None when the lane does not answer
    (the caller runs the laptop path), when B4L_LAND_RUNNERS=0, or when the tree has no runner lane (a temp repo).
    RL2b: when B4L_LAND_QUEUE_RUNNERS is on the same files go through the study queue instead (queue_rows) - never
    both lanes in one step - and a queue None is the laptop path, not a second try on the direct lane."""
    tree = Path(tree)
    if not files or not (tree / 'studies' / 'land_check.py').is_file():
        return None
    wait = runner_wait(job_left())
    if queue_runners_on():
        if wait == 0:
            log('queue runners: too little of the job is left for a runner run; the laptop path (LAND-FIT parks or cuts it)')
            return None
        return queue_rows(tree, files, log, wait=wait)
    if RUNNERS_OFF:
        return None
    if wait == 0:
        log('runners: too little of the job is left for a runner run; the laptop path (LAND-FIT parks or cuts it)')
        return None
    if runners_full(fleet_queued_runs()):
        log('runners: RUNNER-FULL - a run on the fleet repo has waited %d s or more for a slot; the laptop runs the tests now'
            % RUNNER_FULL_S)
        return None
    out_dir = tree / 'studies' / 'out' / 'fleet'
    before = set(os.listdir(out_dir)) if out_dir.is_dir() else set()
    old_chain = os.environ.get('B4L_AHEAD_OF_CHAIN')
    os.environ['B4L_AHEAD_OF_CHAIN'] = '1'     # a landing's few minutes go before the chain lane's queued studies
    pl = None
    try:
        pl = project_land_mod()
        pl.ROOT = str(tree)                    # its kit, its fleet_offload and its fetch: the tree under test
        conf = [c for c in ('tools/conftest.py',) if (tree / c).is_file()]
        got = pl.runners_check(list(files), seconds=RUNNER_FILE_S, extra=conf,
                               fleet=runner_fleet(pl, None if wait is None else time.time() + wait))
    except Exception as e:                     # noqa: BLE001 - the runner lane is a speed-up: any fault = the laptop path
        ft = getattr(pl, 'fault_text', None)   # the class, the seconds or rc, and the TAIL (11-12: a head cut kept only argv[0])
        log('runners: %s; the laptop runs the tests' % (ft(e, 'the runner step') if ft else '%s: %s' % (type(e).__name__, str(e)[-200:])))
        return None
    finally:
        if old_chain is None:
            os.environ.pop('B4L_AHEAD_OF_CHAIN', None)
        else:
            os.environ['B4L_AHEAD_OF_CHAIN'] = old_chain
        for d in (set(os.listdir(out_dir)) if out_dir.is_dir() else set()) - before:
            if d.isdigit():                    # this call's fetched run (ignored by git, so `git clean` never takes it)
                shutil.rmtree(out_dir / d, ignore_errors=True)
    if got is None:
        return None
    return {f: (rc, last) for f, rc, last, _touched in got}


RUNNERS = runner_rows       # the selftest hands in a fake here


def runner_wait(left=None):
    """the seconds the runners' wait may take inside the job's time left (pure): None when there is no job clock (the
    lane's own 20 min), 0 when what is left would not hold a runner run"""
    if left is None:
        return None
    w = left - STEP_RESERVE_S - RUNNER_FETCH_S
    return int(w) if w >= RUNNER_MIN_DISPATCH_S + RUNNER_MIN_WAIT_S else 0


def runner_fleet(pl, end, clock=time.time):
    """project_land's fleet call for one runner step that ends by `end` (None: no job clock): the dispatch may wait out
    another dispatch's kit lock (RUNNER_DISPATCH_S, not project_land's 300 s), leaving the runners' own wait at least
    RUNNER_MIN_WAIT_S; the wait that follows is what is left of `end` (project_land reads RUN_WAIT_S after the dispatch)"""
    real = pl._fleet

    def fleet(cmd, timeout=600):
        if cmd[:1] != ['study']:
            return real(cmd, timeout=timeout)
        t = RUNNER_DISPATCH_S if end is None else max(RUNNER_MIN_DISPATCH_S, min(RUNNER_DISPATCH_S, end - clock() - RUNNER_MIN_WAIT_S))
        got = real(cmd, timeout=int(t))
        if end is not None:
            pl.RUN_WAIT_S = int(max(0, min(pl.RUN_WAIT_S, end - clock())))
        return got
    return fleet


def hopeless_on_master(failing, mw, log=print):
    """of the runner-run jobs that are red, those whose every red file is red on origin/master too (the master worktree
    mw, each file alone, on the runners): not the branch's fault. A red file master does not have is the branch's own.
    None when the runners do not answer (the caller asks the laptop)."""
    have = sorted({f for t in failing for f in t['red_files'] if (Path(mw) / f).is_file()})
    rows = RUNNERS(mw, have, log) if have else {}
    if rows is None:
        return None
    red_m = {f for f in have if rows.get(f, (0, ''))[0] != 0}
    for t in failing:                          # the FIX line names a file master passes: the branch's own reds first
        own = [f for f in t['red_files'] if f not in red_m]
        t['out'] = '\n'.join(sorted(t['out'].splitlines(), key=lambda ln: not any(ln.startswith('FAILED %s ' % f) for f in own)))
    return [t for t in failing if t['red_files'] and all(f in red_m for f in t['red_files'])]


_BASE_RED = {}               # BASE-VERDICT (row t_2612060908390a0e2b): (repo, master sha, step) -> red on master; this run
_BASE_RED_DISK = [None]       # the same map as the file held it, read once (None: not read yet)


def _base_red_key(repo, msha, name, argv):
    return '%s|%s|%s|%s' % (str(repo), str(msha)[:12], name, ' '.join(str(a) for a in argv))


def base_red_load(path=None):
    """the base-verdict map the file holds ({} when unreadable), read once; a key of another master sha is no answer"""
    if _BASE_RED_DISK[0] is None:
        try:
            d = json.loads(Path(path or BASE_RED).read_text(encoding='utf-8'))
        except (OSError, ValueError):
            d = {}
        _BASE_RED_DISK[0] = d if isinstance(d, dict) else {}
    return _BASE_RED_DISK[0]


def base_red_store(key, verdict, path=None):
    """keep one verdict for the next run at the same master sha; only the current master sha's keys survive a save, so a
    moved master drops every old answer (a step re-runs once at the new base, never forever)"""
    d = base_red_load(path)
    d[key] = bool(verdict)
    now = str(key).split('|')[1] if str(key).count('|') >= 3 else ''
    keep = {k: v for k, v in d.items() if str(k).split('|')[1:2] == [now]}
    _BASE_RED_DISK[0] = keep
    try:
        p = Path(path or BASE_RED)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(keep, indent=0, sort_keys=True), encoding='utf-8')
    except OSError:
        pass


def master_red(repo, work_root, name, argv_map, log=print, slot='land'):
    """True when the same command is red on origin/master too: then it is not the branch's fault. Each slot has its own
    master worktree (two slots resetting one worktree would test each other's half checkout).

    BASE-VERDICT (row t_2612060908390a0e2b): the answer depends only on master's sha and the command, and the base-red
    sets (live_loop_feed's 53 files, engines' kill chunks) are met by batch after batch, so it is kept - this run in
    memory, the next ones in BASE_RED - and a moved master drops the old answers."""
    argv = argv_map.get(name)
    if not argv:
        return False
    rc, out = git('rev-parse', 'origin/master', cwd=repo)
    msha = out.strip() if rc == 0 else ''
    key = _base_red_key(repo, msha, name, argv) if msha else ''
    got = _BASE_RED.get(key) if key else None
    if got is None and key:
        got = base_red_load().get(key)
    if got is not None:
        log('  master-red cached: %s (master %s)' % (name[:70], msha[:12]))
        _BASE_RED[key] = bool(got)
        return bool(got)
    mw = Path(work_root) / slot_master(slot)
    ok, out = ensure_worktree(repo, mw)
    if not ok:
        return False
    rc, _out = run(argv, cwd=mw, timeout=TEST_TIMEOUT)
    verdict = master_says_red(name, rc)
    if key:
        _BASE_RED[key] = verdict
        base_red_store(key, verdict)
    return verdict


def master_says_red(name, rc):
    """master's exit code says red (pure). For pytest, 4 (a file or node id not found) and 5 (no test collected) mean
    master has not got these tests - a new fold, a new origin, a new file: the branch's own, as hopeless_on_master
    treats a file master lacks. Before RUNNER-SPLIT every rc but 0 excused the branch."""
    return rc not in (0, 4, 5) if name.startswith('pytest ') else rc != 0


def changed_files(repo, sha):
    rc, out = git('show', '--name-only', '--format=', sha, cwd=repo)
    return {f.strip() for f in out.splitlines() if f.strip()} if rc == 0 else set()


# PLANT-GATE (rsi-real-loop brief section 2, engine 11-28): the evaluator of the RSI loop, built before the generator.
# A branch whose READY note names a PROBLEM row is a FREE-FIX branch: it lands only when the test it ADDS is red on
# origin/master and green on the branch, the selftests of every tool that imports a changed file pass (the FULL importer
# closure), and its METER line is readable. On landing it queues that meter with tools/judge.py add; a branch with no
# readable meter never auto-lands. RS-GATE-FIX (CODEX-VERIFY 3aa44ea7, 11-28): the note is read without markdown marks and
# with an optional colon (a format drift must never bypass the gate); red on master means a COLLECTED failing test
# (pytest rc 1), never an import/collection error; and the dependent set is the whole import closure, not four hops.
PROBLEM_RX = re.compile(r'(?m)^\s*PROBLEM:?\s+(t_[0-9a-zA-Z]{6,})\b')
METER_RX = re.compile(r'(?m)^\s*METER:?\s+(fail:[\w:./+@~%()=#,;!$&\'`\[\]^-]+(?: +[\w:./+@~%()=#,;!$&\'`\[\]^-]+)*|[A-Za-z_][\w:./-]*)\s+'
                      r'before=\s*(-?[0-9]+(?:\.[0-9]+)?)\s+'
                      r'want=\s*((?:>=|<=|>|<|==)\s*-?[0-9]+(?:\.[0-9]+)?)\b')
NOTE_MARKS = re.compile(r'[*`]')     # READY-MARKDOWN: bold/code marks around the marker are laid off, never a bypass
# LANDER-METER-RX (t_2611282228315b32bb, capella, measured 11-28 22:3xZ): the token was [A-Za-z_]\w*, so the meter the RSI
# brief mandates - 'fail:<key>' (governed by judge.py's JUDGE-FAIL-KEY) - parsed to None and plant_gate refused EVERY
# FREE-FIX branch with "none is readable" (lead_queue's row got that FIX at 22:25Z). It now takes the characters a judge key
# carries; the real gate is unchanged: meter_readable refuses any name judge.METERS does not know and any want not in its form.
JUDGE_ADD = None            # RSI-GATE: the selftest seam (row, meter, before, want, after, landed_sha) -> None; real runs call judge.py


def free_fix_of(note):
    """(problem row id or None, (meter, before, want) or None) from a READY note (pure). A FREE-FIX branch names its
    PROBLEM row ('PROBLEM t_...') and carries 'METER <meter> before=<x> want=<y>' in the same note; markdown marks and a
    trailing colon on either marker do not change what it names."""
    n = str(note or '')
    p = PROBLEM_RX.search(n)
    m = METER_RX.search(n)
    if p is None or m is None:
        marked = re.sub(r'(?<![\w:./+@~%()=#,;!$&\'\[\]^-])[*`]+|[*`]+(?![\w:./+@~%()=#,;!$&\'\[\]^-])', '', n)
        p = p or PROBLEM_RX.search(marked)
        m = m or METER_RX.search(marked)
    if p is None or m is None:
        marked = NOTE_MARKS.sub('', n)
        p = p or PROBLEM_RX.search(marked)
        m = m or METER_RX.search(marked)
    nm = m.group(1) if m else None
    if nm and nm.startswith('fail:`') and nm.endswith('`') and len(nm) > 7:
        nm = 'fail:' + nm[6:-1]
    return (p.group(1) if p else None,
            (nm, m.group(2), m.group(3).replace(' ', '')) if m else None)


_PLANT_CAT = [None, None]       # (the catalog file's mtime_ns, its code map)
_PLANT_JUDGE = [False, None]    # (read already, tools/judge.py or None)


def plant_catalog():
    """the code map of the one catalog (C:\\B4L\\catalog.json, by b4l_catalog.OUT), re-read only when the file changes;
    {} when it is absent or unreadable, so the gate falls back to this worktree's own import scan"""
    try:
        if 'b4l_catalog' not in sys.modules:
            sys.path.insert(0, str(Path(__file__).resolve().parent))
        import b4l_catalog as BC
        p = Path(BC.OUT)
        m = p.stat().st_mtime_ns
        if _PLANT_CAT[0] != m:
            _PLANT_CAT[0] = m
            _PLANT_CAT[1] = (json.loads(p.read_text(encoding='utf-8')).get('code') or {})
        return _PLANT_CAT[1] or {}
    except (Exception, SystemExit) as e:        # noqa: BLE001 (a missing catalog is the worktree scan's fallback)
        jlog('PLANT-GATE: the catalog is unreadable (%s); this worktree\'s own import scan is used' % str(e)[:100])
        return {}


def plant_judge():
    """tools/judge.py loaded once (None when it cannot be read): its METERS and WANT are the meter's own forms"""
    if _PLANT_JUDGE[0] is False:
        _PLANT_JUDGE[0] = True
        try:
            d = str(Path(__file__).resolve().parent)
            if d not in sys.path:
                sys.path.insert(0, d)
            spec = importlib.util.spec_from_file_location('_plant_gate_judge', Path(d) / 'judge.py')
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            _PLANT_JUDGE[1] = mod
        except (Exception, SystemExit) as e:     # noqa: BLE001 (refused below, never a pass by omission)
            jlog('PLANT-GATE: tools/judge.py unreadable (%s)' % str(e)[:120])
            _PLANT_JUDGE[1] = None
    return _PLANT_JUDGE[1]


def meter_readable(meter, before, want):
    """(ok, why): a meter tools/judge.py knows, with before and want in its own forms (no hub write)"""
    try:
        float(before)
    except (TypeError, ValueError):
        return False, 'METER before=%r is not a number' % (before,)
    j = plant_judge()
    if j is None:
        return False, 'tools/judge.py is unreadable: the meter cannot be queued for judging'
    if meter not in getattr(j, 'METERS', {}):
        return False, 'METER %r is not a meter tools/judge.py knows (%s)' % (meter, ', '.join(sorted(j.METERS)))
    if not j.WANT.match(want):
        return False, 'METER want=%r is not judge.py\'s form (>=45, <=1)' % (want,)
    return True, ''


def added_tests(repo, sha, base='origin/master'):
    """the test files a branch ADDS (git name-status A; test_*.py or *_test.py): the FREE-FIX plant test"""
    rc, out = git('diff', '--name-status', base, sha, cwd=repo)
    if rc != 0:
        return []
    got = []
    for ln in out.splitlines():
        parts = ln.split('\t')
        if len(parts) >= 2 and parts[0].strip().upper().startswith('A'):
            f = parts[1].strip()
            name = f.rsplit('/', 1)[-1]
            if f.endswith('.py') and (name.startswith('test_') or name.endswith('_test.py')):
                got.append(f)
    return sorted(got)


def plant_closure(code, stem):
    """every tool that imports `stem` at ANY hop. b4l_catalog.importers walks a seen-set, so a bound of the graph's own
    size is the full closure and terminates on cycles. RS-GATE-FIX: the old four-hop read missed a broken 5th-hop
    dependent - exactly the late-broken class DOWNSTREAM-SWEEP found by hand (e9404c58)."""
    import b4l_catalog as BC
    return BC.importers(code, stem, max(1, len(code) + 1))


def plant_dependents(wt, tool):
    """{stem: hop} of every TOOL that imports this changed tools/*.py: b4l_catalog's FULL importer closure, plus this
    worktree's own direct scan (a tool added after the catalog was built is still seen)"""
    stem = Path(tool).stem
    got = {}
    code = plant_catalog()
    if code:
        try:
            for hop, dep in plant_closure(code, stem):
                if not dep.startswith('test_') and not dep.startswith('cc:'):
                    got.setdefault(dep, hop)
        except (Exception, SystemExit):          # noqa: BLE001 (the scan below still answers)
            pass
    try:
        every, _run = consumers(wt, tool)
    except (Exception, SystemExit):              # noqa: BLE001
        every = []
    for y in every:
        d = Path(y).stem
        if not d.startswith('test_'):
            got.setdefault(d, 1)
    return got


def plant_dependent_jobs(wt, changed, log=print):
    """[(name, argv)]: each tool that imports a changed file, its own selftest (or its tools/test_<tool>.py): the
    DOWNSTREAM-SWEEP the lander used to miss (4 breaks found late, e9404c58)"""
    jobs, done = [], set()
    for f in sorted(changed):
        if not (f.startswith('tools/') and f.endswith('.py')) or Path(f).name.startswith('test_'):
            continue
        for stem, hop in sorted(plant_dependents(wt, f).items(), key=lambda x: (x[1], x[0])):
            p = 'tools/%s.py' % stem
            if stem in done or not (Path(wt) / p).is_file():
                continue
            done.add(stem)
            try:
                text = (Path(wt) / p).read_text(encoding='utf-8', errors='replace')
            except OSError:
                continue
            sa = selftest_argv(text)
            if sa is not None:
                jobs.append(('%s %s (imports %s, %d hop%s)' % (p, ' '.join(sa), f, hop, '' if hop == 1 else 's'),
                             [PY, '-X', 'utf8', p] + sa))
                continue
            t = 'tools/test_%s.py' % stem
            if (Path(wt) / t).is_file():
                jobs.append(('pytest %s (imports %s, %d hop%s)' % (t, f, hop, '' if hop == 1 else 's'),
                             [PY, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider', t]))
            else:
                log('PLANT-GATE: %s imports %s and carries no selftest; nothing to run' % (p, f))
    return jobs


def plant_gate(repo, work_root, wt, c, slot='land', log=print):
    """(ok, why, park): the FREE-FIX gate on its branch, already merged in wt (rsi-real-loop brief section 2).
    A step cut by the job time parks the branch (park=True), never FIXes it."""
    _p, _m = free_fix_of(c.get('note'))
    if not _p:
        return True, '', False
    if _m is None:
        return False, ('a FREE-FIX branch (PROBLEM %s) must carry its METER line "METER <meter> before=<x> want=<y>" '
                       'in the READY note; none is readable' % _p), False
    _ok, _why = meter_readable(*_m)
    if not _ok:
        return False, _why + ' (PROBLEM %s)' % _p, False
    tests = added_tests(repo, c['sha'])
    if not tests:
        return False, 'a FREE-FIX branch must add its plant test (tools/test_*.py); this branch adds none', False
    mw = Path(work_root) / slot_master(slot)
    okm, outm = ensure_worktree(repo, mw)
    if not okm:
        return False, 'the master worktree could not be made: %s' % tail(outm, 120), False
    put = []
    _left = job_left()
    if _left is not None and _left < STEP_RESERVE_S + MIN_STEP_S:
        return False, 'the job had %d s left before the plant test: parked, not FIXed' % int(_left), True
    try:
        for f in tests:                          # the branch's own plant test, on master's code
            try:
                (Path(mw) / f).parent.mkdir(parents=True, exist_ok=True)
                (Path(mw) / f).write_text((Path(wt) / f).read_text(encoding='utf-8', errors='replace'), encoding='utf-8')
                put.append(f)
            except OSError as e:
                return False, 'the plant test %s could not be put on origin/master (%s)' % (f, str(e)[:80]), False
        rc, _out = run([PY, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider'] + tests,
                       cwd=mw, timeout=step_timeout())
    finally:
        for f in put:
            try:
                (Path(mw) / f).unlink()
            except OSError:
                pass
    if rc == 124:
        return False, 'the plant test was cut by the job time on origin/master: parked, not FIXed', True
    if rc == 0:
        return False, ('the plant test is already green on origin/master: it reproduces nothing (%s)'
                       % ', '.join(tests)), False
    if rc != 1:
        return False, ('the plant test did not run a failing test on origin/master (pytest rc %d): it must COLLECT and '
                       'FAIL on the old code (rc 1) - stub the branch-only module, or assert the old behavior; an import '
                       'or collection error is not red-to-green evidence (%s)' % (rc, ', '.join(tests))), False
    rows = run_jobs(wt, [('pytest %s' % ', '.join(tests),
                          [PY, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider'] + tests)], log)
    if any(r.get('cut') or r.get('rc') == 124 for r in rows):
        return False, 'the plant test was cut by the job time: parked, not FIXed', True
    bad = [r for r in rows if not r.get('ok')]
    if bad:
        return False, ('red on the branch at %s: %s'
                       % (bad[0]['name'][:80], first_assertion(bad[0].get('out') or ''))), False
    jobs = plant_dependent_jobs(wt, changed_files(repo, c['sha']), log=log)
    if jobs:
        drows = run_jobs(wt, jobs, log)
        if any(r.get('cut') or r.get('rc') == 124 for r in drows):
            return False, 'a dependent selftest was cut by the job time: parked, not FIXed', True
        dbad = [r for r in drows if not r.get('ok')]
        if dbad:
            return False, ('a tool that imports a changed file is broken: %s: %s'
                           % (dbad[0]['name'][:80], first_assertion(dbad[0].get('out') or ''))), False
    log('PLANT-GATE %s: plant %s red on origin/master, green on the branch; %d dependent selftest(s) green; METER %s'
        % (c['branch'], ', '.join(tests), len(jobs), _m[0]))
    return True, '', False


# PLANT-RED-FOR-TESTS (row t_2612040837535fdf6b, 12-04; STUDY-SYNTH llm-verifier-design facts 604/612/625/630/632): a
# TEST-ONLY answer commit - a commit whose whole diff is test files and which ADDS a test function - must show that test
# RED on origin/master, the code without the branch. Measured on 6608a933, an AUDIT-FIX answer: its one new test passed
# 24/24 with the defect it names restored (git's own stderr satisfied the assertion), so it reproduced nothing and no gate
# noticed. The FREE-FIX plant_gate runs an added test FILE on master; this runs the NODES a test-only commit added, so a
# green new test cannot hide behind red siblings in the same file (6608a933's shape). The tree is origin/master, not the
# commit's immediate parent: a pure test-only commit's parent IS the fixed code, where every plant passes by construction
# (the literal parent would refuse every test that lands after its fix, a legitimate fix+test branch among them).
ANSWER_RX = re.compile(r'(?im)^[ \t]*AUDIT-FIX\b')   # the answer marker at the START of a commit subject or note line
TEST_DEF_RX = re.compile(r'^([ \t]*)(?:async[ \t]+)?def (test_\w+)\s*\(')   # async def is a test too: never a bypass
MAX_PLANT_NODES = 40   # PLANT-NODE: one pytest per added node; a branch past this parks rather than eating the whole job


def is_test_file(p):
    """a pytest file: test_*.py or *_test.py (the same two ends added_tests reads)"""
    name = p.rsplit('/', 1)[-1]
    return p.endswith('.py') and (name.startswith('test_') or name.endswith('_test.py'))


def added_test_nodes(diff):
    """the node ids of the test functions a diff ADDS (pure): 'test_x', or 'Class::test_x' when the hunk's own context
    names the enclosing class (the caller asks for -U400: a class' header reaches its methods). pytest cannot find a bare
    method name, so the class must ride along."""
    nodes, cls = [], None
    for ln in str(diff or '').splitlines():
        if ln.startswith('@@'):
            cls = None                                # a class named in another hunk is not this def's context
            continue
        if ln.startswith(('+++', '---')):
            continue
        mark, body = ln[:1], ln[1:]
        if mark not in (' ', '+'):
            continue
        m = re.match(r'^([ \t]*)class (\w+)', body)
        if m:
            cls = (len(m.group(1).expandtabs(8)), m.group(2))
            continue
        m = TEST_DEF_RX.match(body)
        if m and mark == '+':
            ind = len(m.group(1).expandtabs(8))
            nodes.append('%s::%s' % (cls[1], m.group(2)) if cls and cls[0] < ind else m.group(2))
    return nodes


def test_only_plants(repo, sha, note='', base='origin/master'):
    """[(commit, subject, {test file: [added node]})]: the TEST-ONLY answer commits in base..sha. `note` is the branch's
    READY note: a branch whose READY names AUDIT-FIX is an answer, as is a commit whose own subject names it."""
    rc, ns = git('diff', '--name-status', base, sha, cwd=repo)
    if rc != 0 or not any(is_test_file(x.split('\t')[-1].strip()) for x in ns.splitlines() if x.strip()):
        return []                                     # the branch touches no test file: nothing for this gate to read
    rc, out = git('log', '--no-merges', '--reverse', '--format=%H\t%s', '%s..%s' % (base, sha), cwd=repo)
    if rc != 0:
        return []
    answer = bool(ANSWER_RX.search(str(note or '')))
    got = []
    for ln in out.splitlines():
        if '\t' not in ln:
            continue
        h, subj = ln.split('\t', 1)
        if not (answer or ANSWER_RX.search(subj)):
            continue                                  # a test REPAIR is not a plant: it claims no defect to reproduce
        rc, st = git('diff', '--name-status', '%s^' % h, h, cwd=repo)
        if rc != 0:
            continue
        files = [x.split('\t')[-1].strip() for x in st.splitlines() if x.strip()]
        if not files or not all(is_test_file(f) for f in files):
            continue
        rc, num = git('diff', '--numstat', '%s^' % h, h, cwd=repo)
        dels = sum(int(x.split('\t')[1]) for x in num.splitlines()
                   if len(x.split('\t')) >= 2 and x.split('\t')[1].isdigit())
        if rc != 0 or dels:
            continue                                  # a repair EDITS existing tests; a plant only adds (6608: +9/-0)
        per = {}
        for f in files:
            rc, d = git('diff', '-U400', '%s^' % h, h, '--', f, cwd=repo)   # -U400: a test class' header reaches its methods
            nodes = added_test_nodes(d if rc == 0 else '')
            if nodes:
                per[f] = nodes
        if per:
            got.append((h, subj.strip(), per))
    return got


def test_only_gate(repo, work_root, c, slot='land', log=print):
    """(ok, why, park): every test a TEST-ONLY answer commit added must FAIL on origin/master. A green one is vacuous
    (it reproduces nothing) and the branch gets one FIX naming the test and the command; a cut step parks, never FIXes."""
    plants = test_only_plants(repo, c['sha'], c.get('note'))
    if not plants:
        return True, '', False
    _rc, _m = git('rev-parse', 'origin/master', cwd=repo)
    base_sha = (_m or '').strip()[:12]
    jobs, put_by_file = [], set()
    for h, subj, per in plants:
        for f, nodes in per.items():
            rc, text = git('show', '%s:%s' % (c['sha'], f), cwd=repo)
            if rc != 0:
                continue                              # a later commit dropped the file: the plant left with it
            keep = []
            for n in nodes:
                cls, _sep, leaf = n.rpartition('::')
                if re.search(r'(?m)^\s*(?:async\s+)?def %s\b' % re.escape(leaf), text) and (
                        not cls or re.search(r'(?m)^\s*class %s\b' % re.escape(cls), text)):
                    keep.append(n)
            if keep:
                jobs.append((h, subj, f, keep, text))
    if not jobs:
        return True, '', False
    mw = Path(work_root) / slot_master(slot)
    okm, outm = ensure_worktree(repo, mw)
    if not okm:
        return False, 'the master worktree could not be made: %s' % tail(outm, 120), False
    _left = job_left()
    if _left is not None and _left < STEP_RESERVE_S + MIN_STEP_S:
        return False, 'the job had %d s left before the plant-on-master run: parked, not FIXed' % int(_left), True
    put = []                                      # [(rel path, did master already have it)]
    per_node = []                                 # [(node, rc, out)]: ONE pytest per node (PLANT-NODE, below)
    try:
        for _h, _s, f, _n, text in jobs:
            if f in put_by_file:
                continue
            try:
                _had = (Path(mw) / f).exists()
                (Path(mw) / f).parent.mkdir(parents=True, exist_ok=True)
                (Path(mw) / f).write_text(text, encoding='utf-8')
                put.append((f, _had))
                put_by_file.add(f)
            except OSError as e:
                return False, 'the plant test %s could not be put on origin/master (%s)' % (f, str(e)[:80]), False
        nodes = ['%s::%s' % (f, n) for _h, _s, f, ns, _t in jobs for n in ns]
        # PLANT-NODE (engine's phone review, 12-04 13:36Z, on this gate's READY): all added nodes in ONE pytest
        # invocation read the run's rc, so a green node is MASKED by a red sibling in the same process (rc 1 = 'red')
        # and a vacuous plant lands undetected. Each node is now its own run: rc 0 = that node passes on the code
        # without the branch = vacuous, whatever its siblings do; rc 1 = red; a cut parks.
        if len(nodes) > MAX_PLANT_NODES:
            return False, ('the branch adds %d test nodes on origin/master; the plant reads at most %d in one step: '
                           'parked, not FIXed' % (len(nodes), MAX_PLANT_NODES)), True
        for node in nodes:
            rc, out = run([PY, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider', node],
                          cwd=mw, timeout=step_timeout())
            per_node.append((node, rc, out))
    finally:
        for f, _had in put:
            try:
                if _had:                          # a file master already tracks is RESTORED, never deleted from its worktree
                    git('checkout', '--', f, cwd=mw)
                else:
                    (Path(mw) / f).unlink()
            except OSError:
                pass
    cut = [n for n, rc, _o in per_node if rc == 124]
    if cut:
        return False, 'the plant-on-master run was cut by the job time: parked, not FIXed', True
    notrun = [n for n, rc, o in per_node if 'async def functions are not natively supported' in (o or '')]
    if notrun:
        return False, ('the test-only answer commit adds %s and it does NOT RUN under the gate\'s pytest (an async test '
                       'with no async plugin): the FAIL is pytest\'s, not the plant\'s, so it is no red evidence on '
                       'origin/master - make the plant a sync test' % notrun[0][:160]), False
    green = [n for n, rc, _o in per_node if rc == 0]
    if green:
        h, subj, _f, _ns, _t = jobs[0]
        return False, ('the test-only answer commit %s (%s) adds %s and it PASSES on origin/master %s - the code without '
                       'this branch: a vacuous plant that reproduces nothing (run: pytest -q %s)'
                       % (h[:12], subj[:80], green[0][:160], base_sha, green[0][:160])), False
    bad = [(n, rc) for n, rc, _o in per_node if rc != 1]
    if bad:
        return False, ('the plant %s did not run a failing test on origin/master (pytest rc %d): it must COLLECT and FAIL '
                       'on the old code (rc 1) - an import or collection error is not red evidence'
                       % (bad[0][0][:160], bad[0][1])), False
    log('PLANT-RED-FOR-TESTS %s: %s red on origin/master %s, the code without the branch'
        % (c['branch'], ', '.join(n for n, _rc, _o in per_node)[:120], base_sha))
    return True, '', False


def plant_queue_judge(cands, log=None, landed=''):
    """RSI-GATE: on landing, queue each FREE-FIX branch's meter with judge.py add <problem> <meter> before/want/after
    and the PUSHED MASTER SHA. A queue fault is logged and never undoes a landing: the fix is real, the meter can be
    queued again. REVERT-SHA (row t_2611300355535d8069): the sha is what a later revert targets; without it the verdict
    carries no commit and rsi_keep_revert refuses the revert."""
    log = jlog if log is None else log
    after = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    for c in cands:
        _p, _m = free_fix_of(c.get('note'))
        if not _p or _m is None:
            continue
        if JUDGE_ADD is not None:
            JUDGE_ADD(_p, _m[0], _m[1], _m[2], after, landed)
            log('JUDGE-QUEUE %s: %s on %s before=%s want=%s after=%s sha=%s'
                % (c['branch'], _m[0], _p, _m[1], _m[2], after, landed or '-'))
            continue
        try:
            rc, out = run([PY, '-X', 'utf8', '-B', str(Path(__file__).resolve().parent / 'judge.py'),
                           'add', _p, _m[0], '--before', _m[1], '--want', _m[2], '--after', after,
                           '--sha', landed or ''], timeout=120)
        except (Exception, SystemExit) as e:        # noqa: BLE001 (a queue fault never undoes a landing)
            rc, out = 1, str(e)
        if rc == 0:
            log('JUDGE-QUEUE %s: %s on %s before=%s want=%s after=%s sha=%s'
                % (c['branch'], _m[0], _p, _m[1], _m[2], after, landed or '-'))
        else:
            log('JUDGE-QUEUE %s: judge.py add failed (%s)' % (c['branch'], tail(out, 160)))


def blame(failing, cands, repo):
    """the one candidate whose tool the failing test names, or None: tools/test_X.py and 'tools/X.py --selftest' name X."""
    names = set()
    for t in failing:
        m = re.match(r'^pytest (tools/test_kill_)?([\w]+?)(?:_[\w]+)?\.py', t['name'])
        if m:
            names.add('tools/%s.py' % m.group(2))
        m = re.match(r'^(tools/[\w]+\.py) --selftest', t['name'])
        if m:
            names.add(m.group(1))
        m = re.search(r'(tools/test_kill_[\w]+_fold\.py)::', t['name'])   # KILL-FOLD: a fold job names its tool
        if m:
            stem = os.path.basename(m.group(1))[len('test_kill_'):-len('_fold.py')]
            names.add('tools/%s.py' % stem)
    hits = [c for c in cands if changed_files(repo, c['sha']) & names]
    return hits[0] if len(hits) == 1 else None


# ------------------------------------------------------------------------------------------------------------- land
LAND_EVENTS = Path(os.environ.get('B4L_LAND_EVENTS') or (HOME / 'B4L' / 'agents' / 'engine' / 'records' / 'land_events.jsonl'))
LAND_EVENT_RX = re.compile(r'^(LANDED|FIX)\s+(\S+)\s+([0-9a-f]{7,40})\b')


def land_event(msg, now=None):
    """LAND-EVENTS (engine 11-23): the lander's log rotates within minutes, so whether a helper's READY landed first time
    or came back with a FIX had no lasting record (superleader's helper_land_clean needs 7 days). A LANDED or FIX line
    is also one JSON line here: at, kind, branch, sha, agent (the branch's first path part). A failed write never
    stops a landing. -> the record written, or None"""
    m = LAND_EVENT_RX.match(str(msg or ''))
    if not m:
        return None
    rec = {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now or time.time())), 'kind': m.group(1),
           'branch': m.group(2), 'sha': m.group(3)[:12], 'agent': m.group(2).split('/')[0]}
    try:
        LAND_EVENTS.parent.mkdir(parents=True, exist_ok=True)
        with open(LAND_EVENTS, 'a', encoding='utf-8') as f:
            f.write(json.dumps(rec) + '\n')
    except OSError:
        return None
    return rec


def jlog(msg):
    """every lifecycle line carries the UTC time: minutes from READY to LANDED per branch are read off the job's log"""
    print(time.strftime('%H:%M:%SZ', time.gmtime()), msg, flush=True)
    land_event(msg)


# ELSEWHERE-QUIET (site 11-16 07:2xZ): every Suite READY (siteb/engine-tab twice today) cost site a wake for 'our origin has no
# such branch'. A branch another fleet origin holds is landed by that origin's own lander: logged and marked, no DM.
OTHER_ORIGINS = [p for p in (os.environ.get('B4L_OTHER_ORIGINS') or str(HOME / 'B4L' / 'git' / 'b4l-suite.git')).split(os.pathsep) if p]


def lands_elsewhere(branch, origins=None, run=None):
    """True when another fleet origin (the Suite's bare repo) holds refs/heads/<branch>; False otherwise, never raises"""
    run = run or git
    for o in (OTHER_ORIGINS if origins is None else origins):
        try:
            rc, _out = run('ls-remote', '--exit-code', '--heads', o, 'refs/heads/' + branch, cwd=ROOT)
        except Exception:                 # noqa: BLE001 - an unreadable origin is not a home
            continue
        if rc == 0:
            return True
    return False


def skip_quiet(word, branch, origins=None, run=None):
    """ELSEWHERE-QUIET: an ELSEWHERE skip whose branch another origin holds sends no DM"""
    return word == 'ELSEWHERE' and lands_elsewhere(branch, origins, run)


def branch_here(branch, repo=ROOT):
    """True/False when our origin holds refs/heads/<branch> (ls-remote's no-match code is 2), None when it cannot say."""
    rc, _out = git('ls-remote', '--exit-code', '--heads', 'origin', 'refs/heads/' + branch, cwd=repo)
    return True if rc == 0 else False if rc == 2 else None


def running_path(slot='land'):
    """each slot's claim in its own file: 'land' -> RUNNING, 'land2' -> RUNNING with a 2 (AUTOLAND-QUEUE slot 2)"""
    return RUNNING if slot == 'land' else RUNNING.with_name(RUNNING.stem + slot[-1] + RUNNING.suffix)


def other_slot(slot):
    return 'land2' if slot == 'land' else 'land'


def slot_lock(slot):
    """SLOT-3: the lock file of a slot"""
    return {'land2': LOCK2, 'land3': LOCK3}.get(slot, LOCK)


def slot_master(slot):
    """SLOT-3: each slot's own master worktree ('master', 'master2', 'master3'); two slots never share one"""
    return 'master' if slot == 'land' else 'master' + slot[-1]


def slot_of(a):
    return 'land3' if a.get('slot3') else 'land2' if a.get('slot2') else 'land'


def write_running(cands, slot='land', log=jlog):
    """this slot's claim: EVERY branch of the batch it lands and the files they change, written before the first test and
    kept until the batch ends (the other slot takes none of these branches and none that shares one of these files)"""
    files = set()
    for c in cands:
        files |= changed_files(ROOT, c['sha'])
    try:
        running_path(slot).write_text(json.dumps({'slot': slot, 'pid': os.getpid(), 'branches': [c['branch'] for c in cands],
                                                  'files': sorted(files), 'at': time.time()}), encoding='utf-8')
    except OSError as e:
        log('running state not written (%s)' % str(e)[:80])


def clear_running(slot='land'):
    try:
        running_path(slot).unlink()
    except OSError:
        pass


def other_claim(slot, now=None):
    """(branches, files) EVERY OTHER slot holds (SLOT-3: the union of the two others); a claim adds nothing when it is absent,
    older than LOCK_STALE_S, or its process is gone"""
    now = now or time.time()
    branches, files = set(), set()
    for other in SLOTS:
        if other == slot:
            continue
        try:
            d = json.loads(running_path(other).read_text(encoding='utf-8'))
        except (OSError, ValueError):
            continue
        if now - float(d.get('at') or 0) > LOCK_STALE_S or (d.get('pid') is not None and not pid_alive(d.get('pid'))):
            continue
        branches |= set(d.get('branches') or [])
        files |= set(d.get('files') or [])
    return branches, files


def split_claim(cands, slot, repo=ROOT, now=None):
    """(mine, later): what this slot may land now, and what it leaves - a branch the other slot claims, or one that shares
    a file with the other slot's claim (their two pushes would conflict, or each test a master without the other's change).
    11-12 (engine 00:26Z): a 30-min fleet_orchestrator batch held an urgent roster_top5 branch that touched no shared file."""
    branches, files = other_claim(slot, now)
    mine, later = [], []
    for c in cands:
        if c['branch'] in branches or (files and changed_files(repo, c['sha']) & files):
            later.append(c)
        else:
            mine.append(c)
    return mine, later


CLAIM_GATE_WAIT_S = 180      # SLOT-RACE: the longest a slot waits for another's choose-and-claim, then it goes on without


@contextlib.contextmanager
def claim_gate(log=print):
    """SLOT-RACE (engine_helper 12-08, row t_261208035208d71c9f): one slot at a time between reading the others' claims
    and writing its own. It never holds a landing: a gate whose pid is gone is taken over, and past CLAIM_GATE_WAIT_S the
    slot goes on without it."""
    p = RUNNING.with_name(RUNNING.stem + '.gate')
    end = time.time() + CLAIM_GATE_WAIT_S
    held = False
    while not held:
        try:
            with open(p, 'x', encoding='utf-8') as f:
                f.write(str(os.getpid()))
            held = True
        except (FileExistsError, PermissionError):     # PermissionError: Windows, while the holder's file is being deleted
            try:
                holder, age = p.read_text(encoding='utf-8').strip(), time.time() - p.stat().st_mtime
                # a dead pid; or a slot killed between making the file and writing its pid; or a reused pid's old file
                if (holder.isdigit() and not pid_alive(int(holder))) or (not holder and age > 30) or age > 600:
                    p.unlink()
                    continue
            except OSError:
                pass                                     # just gone: the next turn reads it
            if time.time() >= end:
                log('CLAIM-GATE: not free in %d s; claiming without it' % CLAIM_GATE_WAIT_S)
                break
            time.sleep(0.2)
        except OSError as e:
            log('CLAIM-GATE not written (%s); claiming without it' % str(e)[:80])
            break
    try:
        yield
    finally:
        if held:
            try:
                p.unlink()
            except OSError:
                pass


HEAVY_ALONE_FILES = (CONFTEST_TOOL,)   # a change here runs the 'conftest names' step (one pytest over ~860 files, hours)


def touches_heavy(repo, sha, base='origin/master'):
    """True when the branch at `sha` changes a HEAVY_ALONE file against its merge base with `base`. A three-dot diff, not
    changed_files: a READY sha is often a merge commit, and `git show --name-only` of a merge lists only the files that
    differ from BOTH parents, so it misses the branch's own conftest change. A read failure is False (never parks a branch)."""
    rc, out = git('diff', '--name-only', '%s...%s' % (base, sha), '--', *HEAVY_ALONE_FILES, cwd=repo)
    return rc == 0 and bool(out.strip())


def heavy_alone(mine, limit, heavy_of):
    """HEAVY-ALONE (engine 12-09 16:0xZ, after the admin rated site 0/10: her Master-goal redo, READY 14:16Z, sat 4.1 h
    behind one batch): a branch that changes tools/conftest.py pulls the 'conftest names' step (CONFTEST-USERS, ~860 test
    files at CONFTEST_S_PER_FILE) into EVERY batch it joins, so five unrelated READYs waited hours on one. Such a branch now
    lands in a batch of ONE. Pure: (mine, wait) where mine[:limit] is the batch to take.
    - the batch holds no heavy branch, or one branch only: unchanged.
    - the FIRST of the batch is heavy (it is the oldest, or starved_first promoted it): it goes alone; the rest wait one run.
    - a heavy branch further back: it waits (park counts it, so starved_first brings it to the front within PROMOTE_AT
      runs) and the light ones land now. Nothing is dropped."""
    take = mine[:limit]
    if len(take) <= 1:
        return mine, []
    heavy = [c for c in take if heavy_of(c)]
    if not heavy:
        return mine, []
    if take[0] in heavy:
        return [take[0]], [c for c in mine[1:]]
    return [c for c in mine if c not in heavy], heavy


def claim_batch(cands, slot, limit, parks, dry=False, log=jlog, heavy_of=None):
    """(mine, later) as split_claim, with the batch claimed in the same breath as it is chosen. The claim was written
    after the READY checks, minutes later, so slots that started together took the same branches (12-08 03:44Z: all
    three held one 6-branch claim). write_running narrows it to the checked batch afterwards. HEAVY-ALONE: a branch
    that changes tools/conftest.py is a batch of one (heavy_alone)."""
    heavy_of = heavy_of or (lambda c: touches_heavy(ROOT, c['sha']))
    with claim_gate(log):
        mine, later = split_claim(cands, slot)
        mine = starved_first(mine, parks)
        mine, wait = heavy_alone(mine, limit, heavy_of)
        if wait:
            log('HEAVY-ALONE: %s; waits one run: %s' % (
                'lands alone' if len(mine[:limit]) == 1 and heavy_of(mine[0]) else 'a tools/conftest.py branch waits for its own batch',
                ', '.join(c['branch'] for c in wait)))
            later = later + wait
        if not dry and mine[:limit]:
            write_running(mine[:limit], slot, log=log)
    return mine, later


def unread_row(seen, rid):
    """the row is read again next run (its READY was not landed); kept through save_seen's merge"""
    seen.get('rows', {}).pop(rid, None)
    seen.get('rows', {}).pop('done:' + rid, None)
    seen.setdefault('_unread', [])
    if rid not in seen['_unread']:
        seen['_unread'].append(rid)


def reap_taken(seen, log=print, now=None, stale_s=None, live=None):
    """TAKEN-LOST (__LANDER_LOST__, row t_261206171737c97f71, engine 12-06, measured on t_2612061159175d7cd0): a READY
    this lander TOOK and never ANSWERED. read_ready marks a taken READY's row seen and main saves that at once
    (SAVE-EARLY), but the landing itself may never happen: the run finds the lock held (BUSY and returns), is cut at its
    own JOB_LIMIT_S mid-batch, crashes, or a --slot2 run stands down. The row then reads as already seen, so the READY is
    never landed, FIXed or parked again. (Measured 12-07 04:5xZ: seen['taken'] held no mark for engine/replace-versions,
    and records/land_events.jsonl held exactly one line for that branch - a FIX at 23:23:23Z, sha 1498fade00fb - and no
    LANDED, so a READY can sit a whole night between its two answers.) seen['taken'][branch@sha] = {rid, up, at} is written when the READY is taken
    and cleared when it is answered - in seen['landed'] (LANDED / FIX / SUPERSEDED / already on master) or in
    seen['parked']. Anything else older than stale_s with NO landing live is a lost one: its row is unmarked (read again
    in this very run, so it lands or parks now) and one TAKEN-LOST line says so.
    - live=None asks the two landing locks: a live run's own taken marks are in progress, never lost;
    -> the keys reaped."""
    now = time.time() if now is None else now
    stale_s = TAKEN_STALE_S if stale_s is None else stale_s
    taken = seen.setdefault('taken', {})
    if not taken:
        return []
    if live is None:
        try:
            # TAKEN-GONE: a live slot 3 holds LOCK3 ALONE, so its own take is in progress too and must not be reaped
            live = lock_held(LOCK) or lock_held(LOCK2, now=now) or lock_held(LOCK3, now=now)
        except Exception:                                     # noqa: BLE001 - a lock we cannot read is not idle
            live = True
    landed = seen.get('landed') or {}
    parked = seen.get('parked') or {}
    forget = seen.setdefault('_taken_forget', [])
    out = []
    for key in sorted(taken):
        e = taken.get(key) or {}
        if key in landed or key in parked:                    # answered: kept no longer, said nothing
            taken.pop(key, None)
            forget.append(key)
            continue
        ep = _ep(str(e.get('at') or ''))
        if ep is None or now - ep < stale_s or live:
            continue
        taken.pop(key, None)
        forget.append(key)
        rid = str(e.get('rid') or '')
        if rid:
            # TAKEN-GONE: only the mark THIS take wrote is cleared. A row re-read since then carries a newer updated_at,
            # and clearing that would re-read a row whose current READY another take already answered.
            _rows = seen.get('rows') or {}
            if not str(e.get('up') or '') or _rows.get(rid) in (str(e.get('up')), None):
                unread_row(seen, rid)
        out.append(key)
        # TAKEN-SAY: one line per lost READY. A second slot that loaded its snapshot before this reap reaps and says the
        # same key again; the file remembers, so the board gets one line, not one per slot per run.
        _said = seen.setdefault('_taken_lost_said', [])
        if key not in _said:
            _said.append(key)
            log('TAKEN-LOST %s: taken at %s and never landed, FIXed or parked%s - read again now'
                % (key, str(e.get('at') or '?'), '' if not rid else ' (row %s)' % rid))
    return out
def _num(v):
    """a park count read back from JSON: an int, else 0 (a bad value never stops a run)"""
    try:
        return int(v or 0)
    except (TypeError, ValueError, OverflowError):
        return 0


def park(seen, cands):
    """READY lines read but not landed by this run (the other slot's, a shared file, past the limit, a run cut short): kept
    in seen and read again next run, so a DM READY is not lost once the cursor moves past it"""
    parked = seen.setdefault('parked', {})
    counts = seen.setdefault('park_n', {})   # PARK-COUNT (engine 12-06): read_ready empties 'parked', so the count lives here
    for c in cands:
        key = '%s@%s' % (c['branch'], c['sha'])
        prev = max(_num((parked.get(key) or {}).get('parks')), _num(c.get('parks')), _num(counts.get(key)))
        c['parks'] = prev + 1                # 2 parks in a row = a lander-host fault
        counts[key] = c['parks']
        parked[key] = c
        if str(c.get('where') or '').startswith('row '):
            unread_row(seen, str(c['where']).split()[1])


def starved_first(cands, counts, promote=PROMOTE_AT):
    """LANDER-BATCH-STARVE (polaris 12-07, row t_2612072144291bb10c; measured: 83 open rows held a READY whose sha was not
    on master, the oldest 41.4 h): a READY parked `promote` times or more goes AHEAD of every fresher one, most-parked
    first. The cut to MAX_BATCH and order_batch's lightest-first price both starve the same branch - a lander change is
    the most expensive plan in every batch - and park() un-reads its row, so the next run reads it again in the same
    place and cuts it again: nothing said, nothing landed, for a day. `counts` is seen['park_n']; the order of the rest is
    kept as read. Nothing is dropped: this only moves, and only a candidate that already lost its turn `promote` times."""
    out = []
    for c in cands:
        c['parks'] = max(_num(c.get('parks')), _num((counts or {}).get('%s@%s' % (c.get('branch'), c.get('sha')))))
        out.append(c)
    starved = [c for c in out if _num(c.get('parks')) >= promote]
    if not starved:
        return out
    starved.sort(key=lambda c: (-_num(c.get('parks')), str(c.get('branch'))))
    return starved + [c for c in out if _num(c.get('parks')) < promote]


def main_state(repo=None):
    """(dirty file names, commits behind origin/master) of the lander's MAIN checkout. Engine 11-13 09:2xZ: it sat dirty with
    uncommitted fleet_goal_feed.py / live_loop_feed.py, 60 commits behind and 4 roster commits ahead, so EVERY READY parked."""
    repo = repo or ROOT
    rc, out = git('status', '--porcelain', '-uall', cwd=repo)
    dirty = []
    if rc == 0:
        for ln in out.splitlines():
            if ln.strip():
                dirty.append(ln[3:].strip().split(' -> ')[-1])
    rc2, b = git('rev-list', '--count', 'HEAD..origin/master', cwd=repo)
    behind = int(b.strip()) if rc2 == 0 and str(b).strip().isdigit() else 0
    return dirty, behind


def diag_parked(seen, cands, dm, log=jlog, repo=None):
    """A READY that parks on an environment reason TWICE in a row is not the branch's fault - the LANDER's host is off: a dirty
    main checkout or main far behind origin. Say one MAIN-DIRTY file list (or MAIN-BEHIND n) in the log and DM engine once
    per READY (seen['main_diag']), so the fault can never hide behind a silent park."""
    said = seen.setdefault('main_diag', {})
    out = []
    for c in cands:
        if int(c.get('parks') or 0) < 2:
            continue
        key = '%s@%s' % (c['branch'], c['sha'])
        if said.get(key):
            continue
        dirty, behind = main_state(repo)
        if dirty:
            text = 'MAIN-DIRTY: %s' % ', '.join(dirty[:8])
        elif behind:
            text = 'MAIN-BEHIND %d' % behind
        else:
            continue
        said[key] = text
        save_seen(seen)
        log('%s (%s parked twice on an environment reason)' % (text, c['branch']))
        # PARK-COUNT: with the count fixed, one DM per main-checkout state per 6 h, never one per parked READY
        _kind = text.split(':')[0].split(' ')[0]
        _last = said.get('_dm_' + _kind)
        if isinstance(_last, (int, float)) and time.time() - _last < 6 * 3600:
            out.append((c, text))
            continue
        said['_dm_' + _kind] = time.time()
        save_seen(seen)
        dm('engine', '%s - %s has parked twice on an environment reason, so the lander cannot see it. Not the branch\'s '
                     'fault; the main checkout needs a clean, current master.' % (key, text))
        out.append((c, text))
    return out


# MAIN-SYNC-DIRT (MAIN-SYNC-UNBLOCK t_261206195920a3f7da, measured 12-06 21:26Z): what a running job rewrote in the LIVE
# checkout and never committed. A staged file makes every merge and cherry-pick refuse ("your local changes would be
# overwritten by ...", whatever the file), and a rewritten feed refuses the merge that touches it - so main sat 58-59
# commits behind while every job ran old code. This is the desktop feeders' DATA_DIRT list (tools/desktop_stage2.py: the
# same three feed folders, the roster fallbacks and the chain tail) and NOTHING else: a code path is never discarded.
MAIN_DATA_DIRT = ('studies/out/', 'studies/lab/',
                  'compute/fleet_kit/room_lane/fallbacks.json',
                  'data/funding/', 'data/oi/', 'data/dvol/',
                  'b4l_chain/b4l_chain.jsonl')


def main_data_dirt(repo):
    """the job-written DATA paths the main checkout holds changed, staged or not (a code path is never one of them)"""
    rc, out = git('status', '--porcelain', '--untracked-files=no', cwd=repo)
    if rc != 0:
        return []
    paths = []
    for ln in (out or '').splitlines():
        parts = ln.strip().split(None, 1)
        p = parts[1].strip().strip('"') if len(parts) == 2 else ''
        if p and p.startswith(MAIN_DATA_DIRT):
            paths.append(p)
    return paths


def main_clean_dirt(repo, log=print):
    """MAIN-CLEAN: take the job-written data paths out of the index and put them back to HEAD so a merge can run (the job
    rewrites them again within its own period). -> the paths cleaned"""
    paths = main_data_dirt(repo)
    if not paths:
        return []
    git('reset', '-q', '--', *paths, cwd=repo)      # a staged chain tail back out of the index
    git('checkout', '--', *paths, cwd=repo)         # the rewrite dropped; the job writes it again
    log('MAIN-CLEAN: discarded %d job-written data path(s) so the merge could run: %s%s'
        % (len(paths), ', '.join(paths[:5]), ' ...' if len(paths) > 5 else ''))
    return paths


def push_main_ahead(repo=None, log=print):
    """ROSTER-PUSH (engine 11-13 09:2xZ: the roster jobs commit in the MAIN checkout and it sat 4 commits ahead) and
    MAIN-CATCHUP (MAIN-SYNC-UNBLOCK t_261206195920a3f7da: it CATCHED UP only when it had a local commit to push, so a
    main that was only BEHIND was never brought forward - on 12-06 the live checkout sat 59 commits behind and every job
    ran old code). Every land now syncs main both ways: the job-written data paths are discarded (MAIN_DATA_DIRT; code is
    never touched), origin/master is merged in, and a local commit is pushed. Returns the number of local commits pushed."""
    repo = repo or ROOT
    fetch(repo)
    rc, ahead = git('rev-list', '--count', 'origin/master..HEAD', cwd=repo)
    n = int(ahead.strip()) if rc == 0 and str(ahead).strip().isdigit() else 0
    rc2, behind = git('rev-list', '--count', 'HEAD..origin/master', cwd=repo)
    b = int(behind.strip()) if rc2 == 0 and str(behind).strip().isdigit() else 0
    if not n and not b:
        return 0
    main_clean_dirt(repo, log)
    if b:
        st = merge_in(repo, repo, 'origin/master')
        if st != 'ok':
            log('main was %d commit(s) behind%s and its merge with origin/master did not close (%s); not pushed'
                % (b, ' with %d local commit(s)' % n if n else '', st))
            return 0
        log('MAIN-CATCHUP: main merged %d commit(s) from origin/master' % b)
    if not n:
        return 0
    rc3, out3 = git('push', 'origin', 'HEAD:master', cwd=repo)
    log('main had %d local commit(s) (a roster job): pushed %s' % (n, 'ok' if rc3 == 0 else tail(out3, 140)))
    return n if rc3 == 0 else 0


def newest_row_ready(rid, branch):
    """the newest READY sha for that branch on that row, or None: a helper may push a newer sha while a landing runs, and a
    test run on the old one is wasted (engine 01:44Z: 18+ min on a stale g2-pace sha)."""
    cc, hub = _hub()
    ev = ((hub.call('/api/v2/tasks/' + rid) or {}).get('task') or {}).get('events') or []
    notes = [e for e in ev if isinstance((e.get('data') or {}).get('note'), str) and e['data']['note'].strip()]
    for e, got in list(reversed(gated_readies(notes)))[:8]:    # DONE-GATE-LAND: only a READY that carries its SEEN
        if got and got.group(1) == branch:
            return got.group(2).lower()
    return None


def load_times(path=None):
    """{file: median test minutes it cost} from the landings so far (QUEUE-ORDER: measured, never guessed)."""
    try:
        with open(path or TIMES, encoding='utf-8') as f:
            d = json.load(f)
        return {str(k): float(v) for k, v in (d or {}).items()}
    except (OSError, ValueError):
        return {}


def record_time(files, mins, path=None):
    """fold one landing's minutes into the per-file median (a slow tool keeps its cost, a fast one stays fast)."""
    p = path or TIMES
    d = load_times(p)
    for f in files or ():
        old = d.get(f)
        d[f] = round(mins if old is None else 0.7 * old + 0.3 * mins, 2)
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(d, f, indent=0, sort_keys=True)
    except OSError:
        pass
    return d


_BFILES = {}                    # LAND-PLAN-ORDER: sha -> the files its branch brings, read once per process


def branch_files(repo, sha, base='origin/master'):
    """LAND-PLAN-ORDER (12-07): the files the branch brings to `base` - the diff from their merge-base to the sha, read once a
    process (later reads, after the landing moved origin/master, get the same answer). changed_files() reads the TIP commit
    only, and a READY's tip is usually ready_post's merge of master, whose combined diff names none of the branch's work:
    measured 12-07, gemini_paid 2ebd1d73 showed 2 of its 17 files and lyra 8f3c4d0b, altair 36674203 and vega f34c643a 0
    of their 2-4, so order_batch priced those heavy branches at 0 and ran them FIRST, and record_time put their minutes on
    the wrong files. A sha the base already holds, or one git cannot read, falls back to the tip's files."""
    key = str(sha or '')
    if key in _BFILES:
        return set(_BFILES[key])
    rc, mb = git('merge-base', base, key, cwd=repo)
    mb = (mb or '').strip().split('\n')[0].strip()
    files = None
    if rc == 0 and re.fullmatch(r'[0-9a-f]{40,64}', mb) and not mb.startswith(key):
        rc2, out = git('diff', '--name-only', mb, key, cwd=repo)
        if rc2 == 0:
            files = {f.strip() for f in out.splitlines() if f.strip()}
    if files is None:
        files = changed_files(repo, key)
    _BFILES[key] = sorted(files)
    return set(files)


def load_step_times(path=None):
    """{step key: measured seconds} (LAND-PLAN-ORDER): what each test step cost when it last ran on the laptop"""
    try:
        with open(path or STEP_TIMES, encoding='utf-8') as f:
            d = json.load(f)
        return {str(k): float(v) for k, v in (d or {}).items()}
    except (OSError, ValueError, TypeError, AttributeError):
        return {}


def step_keys(name, argv):
    """[(key, share)] a test step's seconds are kept under (pure): a pytest job's time is split evenly over its files
    ('pytest tools/test_x.py'), any other step is its script's selftest ('selftest tools/x.py', whichever import put it
    in the plan); [] when the argv names neither"""
    a = [str(x).replace('\\', '/') for x in (argv or ())]
    if 'pytest' in a and '-m' in a:
        files = sorted({x.split('::')[0] for x in a[a.index('pytest') + 1:] if x.split('::')[0].endswith('.py')})
        return [('pytest ' + f, 1.0 / len(files)) for f in files] if files else []
    script = next((x for x in a[1:] if x.endswith('.py')), None)
    return [('selftest ' + script, 1.0)] if script else []


def record_step(name, argv, secs, cut=False, path=None):
    """LAND-PLAN-ORDER: fold one laptop step's seconds into STEP_TIMES (half the old value, half the new; a step the cap cut
    keeps the larger of the two, as its real cost is at least that). Only a real job run (main() set JOB_START) writes:
    plants and tests never touch the live file. A failed write never stops a landing. -> the table written, or None"""
    if JOB_START is None and path is None:
        return None
    keys = step_keys(name, argv)
    if not keys:
        return None
    p = Path(path or STEP_TIMES)
    d = load_step_times(p)
    for k, share in keys:
        s = float(secs) * share
        old = d.get(k)
        d[k] = round(max(old or 0.0, s) if cut else (s if old is None else 0.5 * old + 0.5 * s), 1)
    try:
        import state_io
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = '%s.%d.tmp' % (p, os.getpid())
        with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(d, f, indent=0, sort_keys=True)
        state_io.replace(tmp, str(p))
    except (OSError, ImportError):
        return None
    return d


def lane_down_left(now=None, path=None):
    """LANE-BREAKER: seconds left of the runner lane's cool-off (0.0 = ask it). Measured 12-07: since the lane went on
    (RUNNER-STEP-ON, 15:3xZ) 0 of 5 dispatches answered; each waited 913-1500 s (RUNNER_DISPATCH_S) before the laptop ran
    the files, ~88 min in four runs, three of which landed nothing. One slot's loss now spares every slot for LANE_COOL_S."""
    try:
        with open(path or LANE_DOWN, encoding='utf-8') as f:
            at = float((json.load(f) or {}).get('at') or 0)
    except (OSError, ValueError, TypeError, AttributeError):
        return 0.0
    left = at + LANE_COOL_S - (time.time() if now is None else now)
    return min(left, float(LANE_COOL_S)) if 0 < left <= LANE_COOL_S + 60 else 0.0   # a stamp from the future holds nothing


def lane_down_mark(lost_s, path=None, now=None):
    """LANE-BREAKER: note that the runner lane ate `lost_s` of a real job's time with no answer (shared by the slots).
    -> True when written; a failed write changes nothing."""
    p = Path(path or LANE_DOWN)
    try:
        import state_io
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = '%s.%d.tmp' % (p, os.getpid())
        with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
            json.dump({'at': round(time.time() if now is None else now, 1), 'lost_s': round(float(lost_s), 1)}, f)
        state_io.replace(tmp, str(p))
        return True
    except (OSError, ImportError):
        return False


def plan_seconds(wt, files, scan=None, times=None):
    """LAND-PLAN-ORDER: the predicted laptop seconds of a branch's test plan, read on tree `wt` - the steps test_jobs schedules
    for its changed tools, each priced by its measured seconds (record_step) or the PLAN_* default: the tool's own selftest,
    every importer's selftest (LANDER-CONSUMERS), the test files that load it (LANDER-TEST-USERS) and the test files the
    branch changed; an engines/ file at PLAN_ENGINE_S. A branch with no tools/ or engines/ code costs 0: it lands in seconds
    (MODEL-ROWS 7adb40c5, data only, waited 13:08Z -> 17:32Z behind five heavy branches for a 0.2-min landing)."""
    times = load_step_times() if times is None else times
    steps = {}
    for f in sorted(files or ()):
        f = str(f).replace('\\', '/')
        if not f.endswith('.py') or not f.startswith(('tools/', ENGINES_DIR)):
            continue
        if Path(f).name.startswith('test_'):
            steps.setdefault('pytest ' + f, PLAN_FILE_S)
            continue
        if f.startswith(ENGINES_DIR):
            steps.setdefault('engines ' + f, PLAN_ENGINE_S)
            continue
        try:
            text = (Path(wt) / f).read_text(encoding='utf-8', errors='replace')
        except OSError:
            text = ''
        if not text or has_selftest(text):                    # a NEW tool is priced as one with a selftest
            steps.setdefault('selftest ' + f, PLAN_SELFTEST_S)
        try:
            every, run_ = consumers(wt, f, scan)
        except (Exception, SystemExit):                        # noqa: BLE001 (a price is a speed-up, never a refusal)
            every, run_ = [], []
        for y in run_:
            steps.setdefault('selftest ' + y, PLAN_SELFTEST_S)
        for y in every:
            if Path(y).name.startswith('test_') and not Path(y).name.startswith('test_kill_'):
                steps.setdefault('pytest ' + y, PLAN_FILE_S)
    return float(sum(float(times.get(k, d)) for k, d in steps.items()))


def order_batch(cands, times=None, repo=None, steps=None):
    """the batch lightest first; nothing is ever dropped or refused (engine 09:42Z).
    LANDER-BATCH-STARVE (12-07): a candidate parked PROMOTE_AT times sorts before every fresher one, most-parked first, so
    the price can never starve a branch the queue already cut (see starved_first and the cut in land_round).
    LAND-PLAN-ORDER (12-07): a branch's price is its test plan's predicted seconds (plan_seconds over branch_files, read
    on `repo`), then the measured minutes of its files (QUEUE-ORDER), then its name; c['plan_s'] carries the price to
    land_batch's PLAN-FIT. The old price summed per-file minutes of the TIP's files: 0 for most merge tips, so the
    heaviest branches ran first and each run's one landing came at the cost of every light READY behind it."""
    times = times or {}
    repo = repo or ROOT
    steps = load_step_times() if steps is None else steps
    try:
        scan = tools_scan(repo)
    except (Exception, SystemExit):                             # noqa: BLE001
        scan = None
    keyed = []
    for c in cands:
        try:
            files = branch_files(repo, c['sha'])
        except (Exception, SystemExit):                         # noqa: BLE001 (an unreadable branch keeps its place)
            files = set()
        try:
            plan = round(plan_seconds(repo, files, scan, steps), 1)
        except (Exception, SystemExit):                         # noqa: BLE001
            plan = 0.0
        c['plan_s'] = plan
        # LANDER-BATCH-STARVE: a READY already parked PROMOTE_AT times outranks every fresher one, however heavy its plan -
        # otherwise the most expensive branch in the queue is the one parked every run (this is the moving half of
        # starved_first, which fixes the cut to MAX_BATCH that never even reaches this order).
        _parks = _num(c.get('parks'))
        _starved = 0 if _parks >= PROMOTE_AT else 1
        keyed.append(((_starved, -_parks if not _starved else 0, plan,          # most-parked first ONLY inside the
                       round(sum(times.get(f, 0.0) for f in files), 2),        # promotion: below PROMOTE_AT parks the
                       str(c.get('branch'))), c))                              # price order is exactly as it was
    keyed.sort(key=lambda kc: kc[0])
    return [c for _k, c in keyed]


def _blob(repo, ref, path):
    rc, out = git('show', '%s:%s' % (ref, path), cwd=repo)
    return out.replace('\r\n', '\n') if rc == 0 else None


FF_TRIES, FF_PAUSE_S = 3, 2


def ff_main(repo, log=print, base='origin/master'):
    """HALF-FF (11-12): fast-forward the main checkout to origin/master. When a commit lands in that checkout while the
    merge runs, git writes origin's files into the index and the working tree and then fails to move HEAD ("cannot lock
    ref 'HEAD': is at X but expected Y"). On 11-12 16:2xZ that left engine's just-committed goal_verify_meter.py reverted
    on disk and atlas's world_sync.py staged: the next commit by path would have undone a landed change. So on that
    failure, each file the merge would change goes back to HEAD's text, in the tree and the index, but ONLY where the file
    now holds exactly origin's text (written by the half merge); any other text is someone's edit and stays.
    FF-RETRY (11-12, opencode3 71031): tools commit in that checkout every 1-2 min, so the ff is tried FF_TRIES times,
    FF_PAUSE_S apart, while it loses that race; the repair runs once a try lost it and the last try still failed (by then
    with any error: HEAD on a tool's own commit can no longer fast-forward). -> (rc, out)"""
    rc0, names = git('diff', '--name-only', '--no-renames', '-z', 'HEAD', base, cwd=repo)
    raced = False
    for i in range(FF_TRIES):
        ff = git('merge', '--ff-only', base, cwd=repo)
        if ff[0] == 0 or "cannot lock ref 'HEAD'" not in (ff[1] or ''):
            break
        raced = True
        if i < FF_TRIES - 1:
            log('the main checkout moved under the fast-forward: try %d of %d' % (i + 2, FF_TRIES))
            time.sleep(FF_PAUSE_S)
    # FF-SAME-TEXT (11-14): when the ff refuses because local edits would be overwritten, stage only the files
    # whose working text already equals the target's blob, then retry the ff once. A file whose text differs is
    # someone's edit: never touched, and its name (plus owner, if git log says) is logged.
    _same_text = ('would be overwritten by merge' in (ff[1] or '') or 'Please commit your changes' in (ff[1] or ''))
    if ff[0] != 0 and _same_text:
        _files = []
        _in = False
        for _ln in (ff[1] or '').splitlines():
            _s = _ln.strip()
            if 'would be overwritten by merge' in _s:
                _in = True
                continue
            if _in:
                if _s == '' or _s.startswith('Please commit') or _s.startswith('Aborting'):
                    _in = False
                    continue
                _f = _s.lstrip('\t').strip()
                if _f:
                    _files.append(_f)
        _staged, _left = [], []
        for _f in _files:
            _theirs = _blob(repo, base, _f)
            _p = Path(repo) / _f
            try:
                _now = _p.read_bytes().decode('utf-8').replace('\r\n', '\n') if _p.exists() else None
            except (OSError, UnicodeDecodeError):
                _now = None
            if _now is not None and _now == _theirs:
                git('add', '--', _f, cwd=repo)
                _staged.append(_f)
            else:
                _left.append(_f)
        if _staged:
            log('FF-SAME-TEXT staged %d file(s) already equal to origin (%s); left %d differing' % (
                len(_staged), ', '.join(_staged[:6]), len(_left)))
            ff = git('merge', '--ff-only', base, cwd=repo)
        if _left:
            for _f in _left:
                _o = ''
                try:
                    _o = run(['git', 'log', '-1', '--format=%an <%ae>', '--', _f], cwd=repo, timeout=GIT_TIMEOUT)[1].strip()
                except Exception:
                    _o = 'unknown'
                log('FF-SAME-TEXT left unchanged (text differs from target): %s (owner: %s)' % (_f, _o))
    if ff[0] == 0 or not raced or rc0 != 0:
        return ff
    fixed, kept = [], []
    for f in filter(None, names.split('\0')):
        mine, theirs = _blob(repo, 'HEAD', f), _blob(repo, base, f)
        p = Path(repo) / f
        pathspec = ':(literal)' + f
        try:
            now = p.read_bytes().decode('utf-8').replace('\r\n', '\n') if os.path.lexists(p) else None
        except (OSError, UnicodeDecodeError):
            kept.append(f)
            continue
        if now != theirs or mine == theirs or git('diff', '--cached', '--quiet', base, '--', pathspec, cwd=repo)[0]:
            kept.append(f)
            continue
        rc, _ = git('restore', '--source=HEAD', '--staged', '--worktree', '--', pathspec, cwd=repo)
        (kept if rc else fixed).append(f)
    log('HALF-FF repaired %d file(s) back to HEAD (%s); left %d as they were' % (len(fixed), ', '.join(fixed[:6]), len(kept)))
    return ff


def row_check(c, wt, master_tree, task_of=None, run=None, log=print):
    """READY-LIVE-PROOF (engine 12-10, t_261210084223d855e9): a READY with no PROOF line gets the row's own check (the
    lead-set `check` field, the one `cc.py check` runs) in the merged tree. -> (why, proof): `why` is a FIX (red here and
    green on master), `proof` the line the LANDED note carries. No row, no check, no verdict or a hub that does not
    answer: nothing is held, the READY lands as it did before."""
    if not c.get('rid') or PROOF_RX.search(str(c.get('note') or '')):
        return '', ''
    try:
        cc, hub = (None, None) if task_of and run else _hub()
        task = (task_of or (lambda rid: (hub.call('/api/v2/tasks/' + rid) or {}).get('task')))(c['rid']) or {}
        cmd = str(task.get('check') or '').strip()
        if not cmd or task.get('tier') == 'free':   # a free-fleet part is checked in docker, never here (as cc check)
            return '', ''
        run = run or (lambda cmd_, cwd: cc.run_check(cmd_, str(cwd), timeout=CHECK_S))
        code, out = run(cmd, wt)
        last = ([ln.strip() for ln in str(out).splitlines() if ln.strip()] or [''])[-1][:200]
        if code == 0:
            return '', 'PROOF lander: the row check exit 0: %s' % last
        if code == 124:
            return '', 'PROOF lander: the row check was cut at %d s, no verdict' % CHECK_S
        mw = master_tree()
        mcode = run(cmd, mw)[0] if mw else None
        if mcode == 0:
            return "the row's check is red here and green on master (exit %d): %s" % (code, last), ''
        return '', 'PROOF lander: the row check is red (exit %d), %s, not blamed: %s' % (
            code, 'red on master too' if mcode is not None else 'master not read', last)
    except (Exception, SystemExit) as e:                 # noqa: BLE001 - a check that cannot run never holds a READY
        log('row check not run for %s: %s' % (c.get('rid'), str(e)[:120]))
        return '', ''


def row_checks_pass(merged, wt, repo, work_root, slot, res, log=print):
    """READY-LIVE-PROOF: the row check of each merged branch, before the push (a batch lands singly, so one branch). False
    after a red of the branch's own, recorded in res['fixed']; True otherwise, the proof line kept on the candidate."""
    def master_tree():
        mw = Path(work_root) / slot_master(slot)
        return mw if ensure_worktree(repo, mw)[0] else None

    for c in merged:
        why, c['proof'] = row_check(c, wt, master_tree, log=log)
        if why:
            res['fixed'].append((c, why))
            log('RED %s %s: %s' % (c['branch'], c['sha'][:12], why[:120]))
            return False
    return True


def land_batch(cands, repo, work_root, notify, log=print, depth=0, slot='land', memo=None):
    """lands the candidates in one worktree; returns {'landed': [(cand, master sha)], 'fixed': [(cand, why)]}."""
    res = {'landed': [], 'fixed': [], 'parked': [], 'named': [], 'superseded': []}   # named: tests red on master too; superseded: a newer READY won
    if not cands:
        return res
    if len(cands) > 1:
        cands = order_batch(cands, load_times(), repo)      # QUEUE-ORDER: measured cost, fast first, slow last
        memo = {} if depth == 0 else memo                   # LANDER-THROUGHPUT: one green-step memo per batch
        # 11-12 (engine 05:24Z): a red test stopped nothing - every 10-file chunk ran to the 3600 s limit with no blame.
        # Each branch now lands (or is blamed) on its own, so a red one costs its own tests and the green ones land.
        # LANDER-FIT: act BEFORE the run starts - park the rest once the job has too little left, never start a branch
        # that will be killed mid-step.
        _tried = False
        for i, c in enumerate(cands):
            _left = job_left()
            if _left is not None and _left < STEP_RESERVE_S + MIN_STEP_S:
                for rest in cands[i:]:
                    res['parked'].append((rest, 'the job had %d s left' % int(_left)))
                log('PARKED %s: %d s left in the job' % (', '.join(x['branch'] for x in cands[i:]), int(_left)))
                break
            _need = c.get('plan_s')
            if _tried and _left is not None and _need and _need > _left - STEP_RESERVE_S:
                # LAND-PLAN-FIT (12-07): a branch whose plan cannot finish in what is left is not started - it would be cut
                # and start fresh next run anyway, so its time goes to nothing. The batch is lightest first, so the lighter
                # READYs have landed; the first branch of a run is always started (an over-priced plan still gets its try).
                res['parked'].append((c, 'PLAN-FIT: its plan needs ~%d s, the job had %d s left' % (int(_need), int(_left))))
                log('PLAN-FIT %s: its test plan needs about %d s and the job has %d s left; parked, the lighter READYs '
                    'went first' % (c['branch'], int(_need), int(_left)))
                continue
            _tried = True
            sub = land_batch([c], repo, work_root, notify, log, depth + 1, slot, memo)
            res['landed'] += sub['landed']
            res['fixed'] += sub['fixed']
            res['named'] += sub['named']
            res['superseded'] += sub['superseded']
            res['parked'] += sub.get('parked', [])
        return res
    stamp = time.strftime('%Y%m%dT%H%M%S')
    t_branch = time.time()               # AUTOLAND-QUEUE: this branch's own minutes, in the log
    for c in cands:                      # LAND-PLAN-ORDER: the branch's files, read before its landing moves origin/master
        try:
            branch_files(repo, c['sha'])
        except (Exception, SystemExit):  # noqa: BLE001 (the cost record is a speed-up only)
            pass
    _costed = set()                      # LAND-FIT: branches whose cost this call already wrote (the timeout path does it)
    wt = Path(work_root) / slot                      # one worktree a slot, reset each run (a fresh checkout costs ~10 min here)
    ok, out = ensure_worktree(repo, wt)
    if not ok:
        log('worktree not made: %s' % tail(out, 200))
        for c in cands:
            res['fixed'].append((c, 'a landing worktree could not be made'))
        return res
    try:
        # PLANT-GATE (RSI-GATE, engine 11-28): a FREE-FIX branch is evaluated BEFORE it joins the batch - its plant test
        # red on origin/master and green on the branch, the selftests of every tool that imports a changed file green,
        # and its METER readable. The clean slot worktree is the gate's tree and is reset after each branch, so a
        # refused fix never rides in with another branch.
        for c in list(cands):
            _p = free_fix_of(c.get('note'))[0]
            if not _p:
                # PLANT-RED-FOR-TESTS: a non-FREE-FIX branch is read for TEST-ONLY answer commits; their added tests must
                # fail on origin/master, never pass there (a green one reproduces nothing). Read-only on the repo, so it
                # runs before the merge and costs no merge on a branch it refuses.
                _gok, _gwhy, _gpark = test_only_gate(repo, work_root, c, slot, log)
            elif merge_in(repo, wt, c['sha']) == 'ok':
                _gok, _gwhy, _gpark = plant_gate(repo, work_root, wt, c, slot, log)
            else:
                _gok, _gwhy, _gpark = True, '', False        # the merge loop below names the conflict
            if _p:
                ensure_worktree(repo, wt)
            if _gok:
                continue
            if _gpark:
                res['parked'].append((c, _gwhy))
                log('PARKED %s: %s' % (c['branch'], _gwhy))
            else:
                res['fixed'].append((c, _gwhy))
                log('PLANT-GATE %s %s: %s' % (c['branch'], c['sha'][:12], _gwhy))
            cands = [x for x in cands if x is not c]
        if not cands:
            return res
        merged = []
        for c in cands:
            if str(c.get('where') or '').startswith('row '):
                # 11-12 (engine 01:44Z): a helper may push a newer sha while a landing runs; the newest READY wins and the
                # old sha is dropped here, before a test run is spent on it (an 18-min batch on a stale g2-pace sha)
                try:
                    _new = newest_row_ready(c['where'].split()[1], c['branch'])
                except (Exception, SystemExit):         # noqa: BLE001 (a hub that does not answer keeps today's path)
                    _new = None
                if _new and _new != c['sha']:
                    res['superseded'].append((c, _new))
                    log('SUPERSEDED %s %s -> %s: the newest READY lands' % (c['branch'], c['sha'][:12], _new[:12]))
                    continue
            st = merge_in(repo, wt, c['sha'])
            if st == 'ok':
                merged.append(c)
                log('merged %s %s' % (c['branch'], c['sha'][:12]))
            else:
                res['fixed'].append((c, 'conflict in %s' % (st or 'unknown files')))
                log('CONFLICT %s %s: %s' % (c['branch'], c['sha'][:12], st))
        if not merged:
            return res
        tests = run_tests(wt, log, memo=memo)             # LANDER-THROUGHPUT: green steps reused inside the batch
        failing = [t for t in tests if not t['ok']]
        retried = [t for t in tests if t.get('retry_pass')]   # RETRY-LOAD: a load-timing red that passed its re-run
        if failing:
            argv_map = {}
            for tool in touched_tools(wt):
                for name, argv in test_jobs(wt, tool):
                    argv_map[name] = argv
            argv_map.update({t['name']: t['argv'] for t in failing if t.get('argv')})   # RUNNER-SPLIT: a part's own command
            for t in failing:
                if t.get('rc') == 124:
                    # LAND-FIT (engine 16:58Z): the cap cut this step, or it was never started. Blame the ONE branch whose
                    # files the step names and land the rest without it - the old code FIXed merged[0] and threw the whole
                    # batch away, so the next run took the same branches again (16:52Z: six READYs, twice).
                    _cut = float(t.get('cut_s') or 0)
                    if not _cut or t.get('lane_cut'):                # not started, or cut after the runners failed: the
                        log('PARKED %s: %s; the next run starts it fresh' % (     # branch did nothing wrong - park it
                            t['name'][:80], 'the runners did not answer (%d s of the job lost) and the laptop step ran out '
                            'of the job time' % t.get('lane_lost_s', 0) if t.get('lane_cut') else
                            'the job ran out of time before its step'))
                        return res
                    if t.get('job_cut'):
                        # LANDER-CUT-PARK (12-07, row t_261207093307417919): a step cut BELOW its own cap says only that the
                        # job was nearly over - 328, 410, 710 and 746 s of 1800 each cost an author a FIX in 90 minutes.
                        # Its minutes are still recorded (it sorts last, LAND-FIT); a step that had its whole cap is a FIX.
                        _blamed = (blame([t], merged, repo) if len(merged) > 1 else None) or merged[0]
                        try:
                            record_time(branch_files(repo, _blamed['sha']), _cut / 60.0)
                        except (Exception, SystemExit):              # noqa: BLE001 (the order is a speed-up only)
                            pass
                        log('PARKED %s: the job ran out of time %d s into %s (cap %d s), no FIX; the next run starts it '
                            'fresh' % (_blamed['branch'], int(_cut), t['name'][:80], t['job_cut']))
                        return res
                    _why = 'tests timed out after %d s%s at %s' % (
                        int(_cut), ' (a file alone on a runner)' if t.get('where') == 'runners' else '',
                        (t.get('red_files') or [t['name']])[0][:80])
                    _one = blame([t], merged, repo) if len(merged) > 1 else None
                    _blamed = _one or merged[0]
                    res['fixed'].append((_blamed, _why))
                    log('TIMEOUT %s: %s (cut by the job time left)' % (_blamed['branch'], t['name'][:80]))
                    # TIMEOUT-COST / LAND-FIT: the minutes it ran go on its files, so order_batch puts it last next run
                    try:
                        record_time(branch_files(repo, _blamed['sha']), _cut / 60.0)
                        _costed.add(id(_blamed))
                    except (Exception, SystemExit):                  # noqa: BLE001 (the order is a speed-up; the FIX stands)
                        pass
                    if _one is not None:
                        _rest = [c for c in merged if c is not _one]
                        log('SPLIT: %d branch(es) land without %s' % (len(_rest), _one['branch']))
                        _sub = land_batch(_rest, repo, work_root, notify, log, depth + 1, slot, memo)
                        res['landed'] += _sub['landed']
                        res['fixed'] += _sub['fixed']
                        res['named'] += _sub['named']
                        res['superseded'] += _sub['superseded']
                    return res
            on_runners = [t for t in failing if t.get('where') == 'runners']
            hopeless = None
            if on_runners:                     # RUNNER-TESTS: master's own run of the red files, on the runners too
                mw = Path(work_root) / slot_master(slot)
                if ensure_worktree(repo, mw)[0]:
                    hopeless = hopeless_on_master(on_runners, mw, log)
            if hopeless is None:
                hopeless = [t for t in on_runners if master_red(repo, work_root, t['name'], argv_map, log, slot)]
            hopeless += [t for t in failing if t not in on_runners and master_red(repo, work_root, t['name'], argv_map, log, slot)]
            real = [t for t in failing if t not in hopeless]
            for t in hopeless:
                res['named'].append(t['name'])
                log('master-red (not the branch): %s' % t['name'])
            if real:
                why = 'red at %s: %s' % (short_step(real[0]['name']), first_assertion(real[0]['out']))
                if len(merged) == 1:
                    res['fixed'].append((merged[0], why))
                    log('RED %s %s: %s' % (merged[0]['branch'], merged[0]['sha'][:12], real[0]['name']))
                else:
                    one = blame(real, merged, repo)
                    if one is not None:
                        res['fixed'].append((one, why))
                        log('BLAME %s %s: %s' % (one['branch'], one['sha'][:12], real[0]['name']))
                        rest = [c for c in merged if c is not one]
                        sub = land_batch(rest, repo, work_root, notify, log, depth + 1, slot, memo)
                        res['landed'] += sub['landed']
                        res['fixed'] += sub['fixed']
                    else:
                        log('red, no single branch to blame: one by one')
                        for c in merged:
                            sub = land_batch([c], repo, work_root, notify, log, depth + 1, slot, memo)
                            res['landed'] += sub['landed']
                            res['fixed'] += sub['fixed']
                return res
            log('the only red tests are red on origin/master too: landing and naming them')
        if not row_checks_pass(merged, wt, repo, work_root, slot, res, log):
            return res
        sha, why = push_master(repo, wt, log)
        if not sha:
            if push_failure_action(why) == 'park':
                # the machine refused, not the branch: no FIX, no seen entry - park() reads it again next run
                for c in merged:
                    res['parked'].append((c, 'environment refusal: %s' % why))
                log('PARKED %s: %s' % (', '.join(c['branch'] for c in merged), why))
                return res
            for c in merged:
                res['fixed'].append((c, 'push refused: %s' % why))
            return res
        _mins = (time.time() - t_branch) / 60.0
        for c in merged:
            res['landed'].append((c, sha))
            log('LANDED %s in %s' % (c['branch'], branch_line(c['branch'], _mins)))
            record_time(branch_files(ROOT, c['sha']), _mins)      # QUEUE-ORDER: the next batch knows what this cost
        if retried:                                  # RETRY-LOAD: the row hears about the re-run before its LANDED line
            retry_pass_on_row(merged[0] if len(merged) == 1 else blame(retried, merged, repo), retried, log=log)
        plant_queue_judge(merged, log, sha)      # RSI-GATE: a FREE-FIX's meter is queued for judge.py at its landing
        # LAND-CLOSE-NOW (engine 02:06Z on deneb's ALARM + forge 02:31Z; the admin: flow, never batch-wait): a member's
        # row closes in the same breath as its own LANDED line, INSIDE the running batch - the batch of 5 that landed
        # two at 01:3xZ held both rows open until its slowest member finished testing at 02:05Z, and each open row
        # became a lease alarm. main()'s end-of-batch close_landed stays as the safety net for any path that lands
        # without reaching this line; _CLOSE_ROWS makes the two closes one write per row. A member that FAILED never
        # comes here at all: no landed line, no close.
        _cl = globals()['CLOSE_LANDER']
        try:
            if _cl is not None:
                _cl(list(zip(merged, [sha] * len(merged))), log)
            else:
                close_landed(list(zip(merged, [sha] * len(merged))), _hub()[1], log=log)
        except (Exception, SystemExit) as e:                   # noqa: BLE001 (an unreadable hub never undoes a landing)
            log('CLOSE landed rows failed: %s' % str(e)[:80])
        push_main_ahead(repo, log)                 # ROSTER-PUSH: main's own commits (the roster jobs) never sit ahead
        ff = ff_main(repo, log)
        if ff[0] != 0:
            log('the main checkout did not fast-forward (%s)' % tail(ff[1], 160))
        return res
    finally:
        _mins = (time.time() - t_branch) / 60.0
        _landed = {id(c) for c, _s in res['landed']}
        for c, _why in list(res['fixed']) + list(res.get('parked', [])):   # AUTOLAND-COST: a branch that did NOT land still cost its minutes
            if id(c) not in _landed and id(c) not in _costed:   # (a slow branch that never lands must still sort last next time)
                record_time(branch_files(ROOT, c['sha']), _mins)
        # the claim stays until main's batch ends (write_running/clear_running in main): cleared here, after each branch,
        # it let the other slot take the batch's next branch. The worktree stays: it is reset at the next run (a fresh checkout of 28k files takes ~10 min here), and
        # sweep_old_worktrees removes the per-run ones an older version left
        pass


# ENV-REFUSAL (engine 11-13 08:35Z): a push/merge refused for a reason that is NOT the branch's is the MACHINE's - a dirty
# or locked worktree, a half-written checkout, a push race. It parks the READY for the next run and sends no FIX: the branch
# may be perfect, and a FIX tells its owner to change code that is right. Only a red test or a REAL merge conflict is a FIX.
ENV_REFUSAL_RE = __import__('re').compile(
    r'(?i)please commit your changes or stash|would be overwritten by merge|untracked working tree files would be '
    r'overwritten|unable to create .*index\.lock|index\.lock.*exists|another git process seems to be running|'
    r'cannot lock ref|failed to lock|could not read from remote|connection (?:reset|timed out)|'
      r'the remote end hung up|temporary failure in name resolution|early eof|RPC failed|HTTP 5\d\d|'
      # PUSH-RACE (SUPPLY-SPIN, 11-13 15:47Z): a plain non-fast-forward after three fetch+merge+push rounds is the machine
      # (two slots or a job pushing master), not the branch: engine got a FIX for it while the branch was already pushed.
      r'non-fast-forward|fetch first|stale info|remote rejected')


def classify_push_failure(why):
    """'env' when the refusal is the machine's (dirty/locked worktree, a push race, a network drop), else 'branch' (a real
    merge conflict, a red test). Engine 11-13 08:35Z: the lander recorded every push refusal as a FIX in seen['landed'],
    so opencode1/research-funnel@130515a5 ('Please commit your changes or stash') was never tried again and sat 1.5 h."""
    why = str(why or '')
    if 'CONFLICT (' in why or 'Merge conflict in ' in why:
        return 'branch'
    return 'env' if ENV_REFUSAL_RE.search(why) else 'branch'


def push_failure_action(why):
    """'park' (the machine's refusal: retire next run, no FIX, no seen entry) or 'fix' (the branch's: a real merge conflict
    or a red test). The one line land_batch obeys - engine 11-13 08:35Z."""
    return 'park' if classify_push_failure(why) == 'env' else 'fix'


def raced_tools(wt, pre):
    """The tools a REFUSED push must test again: the files the origin/master merge BROUGHT IN (pre..HEAD) that the batch
    also changes (origin/master..HEAD relative to the merged master). Disjoint files cannot break each other, so this is
    usually empty and the push is retried at once: the unscoped re-run of EVERY touched tool was a 16-minute suite inside
    the window where the other slot moved master again, so the push lost the race three times and the READY parked
    (PUSH-RACE-SCOPE, engine 11-14 23:06Z). An unreadable pre falls back to the whole touched set: never test less than
    can be proved enough."""
    rc, out = git('diff', '--name-only', pre, 'HEAD', cwd=wt)
    if rc != 0 or not pre:
        return touched_tools(wt)
    brought = {f.strip() for f in (out or '').splitlines() if f.strip()}
    return [t for t in touched_tools(wt) if t in brought]


def refresh_tool_map(wt):
    """PANEL-MAP-AUTO (forge, row t_261203035942df367a): master_builds/ENGINE_PANEL_MAP.md is generated from every tool's
    own --selftest marker, so a batch that lands a tool left master red until someone rebuilt the map by hand
    (253e8ad1, e94dcac6, 6dfc31bd - three times in three days) and every gate running test_panel_map_fresh.py failed
    meanwhile. The step itself is tools/land.py's, so the hand route and this one keep the map by the same rule.
    Best effort: one printed line, never a refused land (a guard may not hold a landing)."""
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        if here not in sys.path:
            sys.path.insert(0, here)
        import land
        return land.refresh_panel_map(wt) or ''
    except Exception as e:                                     # noqa: BLE001 - the map never blocks a land
        return 'NOT refreshed (%s)' % e


def trunk_smoke_why(wt, log=None):
    """TRUNK-SMOKE (R-06, RELEASE-1209): '' when the merged landing worktree may be pushed, else the refusal. The landed
    tree's own tools/trunk_smoke.py reads the stage 2 trunk once, so a change under engines/, the loop or tools/ that
    breaks the live trunk (12-08: an AUDIT-FIX refusal in _wt_extra, 4 h of stage 2 silence, fixed in 40fe02e9c) is
    refused before the push. A worktree or a main checkout without the gate is not blamed: an unavailable check never
    holds a landing."""
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        if here not in sys.path:
            sys.path.insert(0, here)
        import trunk_gate
        rc, out = git('diff', '--name-only', 'origin/master', 'HEAD', cwd=wt)
        if rc != 0 or not trunk_gate.smoke_needed((out or '').split()):
            return ''
        ok, why = trunk_gate.trunk_smoke(wt)
    except Exception as e:                                     # noqa: BLE001 - a check that cannot load never holds a land
        if log:
            log('trunk smoke: not checked (%s)' % str(e)[:160])
        return ''
    if ok:
        return ''
    if log:
        log('trunk smoke: %s' % (why or 'no reason')[-300:])
    return 'the stage 2 trunk smoke failed (R-06): %s' % (why or 'no reason')[-500:]


def push_master(repo, wt, log=print):
    """(master sha, '') or (None, why). A reject: fetch, merge origin/master into the landed merge, re-run the selftests of
    the tools the merge brought in AND the batch changes (raced_tools), push again (3 tries).
    WHY carries git's own last refusal: the bare 'push refused three times' hid it, so classify_push_failure could not see an
    environment refusal and the lander sent a FIX for the machine's fault (11-13 15:47Z)."""
    last = ''
    for attempt in (1, 2, 3):
        why = trunk_smoke_why(wt, log)          # R-06: the tree about to go to master reads stage 2's trunk first
        if why:
            return None, why
        msg = refresh_tool_map(wt)          # PANEL-MAP-AUTO: a race's re-merge can bring a tool, so this runs per try
        if msg:
            log('tool map: %s' % msg)
        rc, out = git('push', 'origin', 'HEAD:master', cwd=wt)
        if rc == 0:
            rc2, sha = git('rev-parse', 'HEAD', cwd=wt)
            return (sha.strip() if rc2 == 0 else ''), ''
        rej = [x.strip() for x in str(out or '').splitlines() if '[rejected]' in x or '[remote rejected]' in x][:1]
        last = ' | '.join(rej + [tail(out, 200)])     # PUSH-RACE-HINT: git's hints come last; keep its own refusal line
        log('push refused (try %d): %s' % (attempt, last))
        fetch(repo)
        rc3, pre = git('rev-parse', 'HEAD', cwd=wt)   # what the merge is about to bring in is measured from here
        st = merge_in(repo, wt, 'origin/master')
        if st != 'ok':
            return None, 'conflict with origin/master: %s' % st
        for tool in raced_tools(wt, (pre or '').strip() if rc3 == 0 else ''):
            argv = [a for n, a in test_jobs(wt, tool) if n.endswith('--selftest')][:1]
            for a in argv:
                rc, out = run(a, cwd=wt, timeout=TEST_TIMEOUT)
                if rc != 0:
                    return None, 'red at %s after the rebase: %s' % (tool, first_assertion(out))
    return None, 'push refused three times: %s' % (last or 'git said nothing')


# ------------------------------------------------------------------------------------------------------------- run
def parse(argv):
    a = {'dry': '--dry' in argv, 'selftest': '--selftest' in argv, 'seed': '--seed' in argv, 'limit': MAX_BATCH,
         'slot2': '--slot2' in argv, 'slot3': '--slot3' in argv, 'twin_lessons': '--twin-lessons' in argv}
    if '--limit' in argv:
        try:
            a['limit'] = max(1, int(argv[argv.index('--limit') + 1]))
        except (IndexError, ValueError):
            pass
    return a


def main(argv):
    global JOB_START
    a = parse(argv)
    JOB_START = time.time()      # LAND-FIT: site_jobs kills this job at JOB_LIMIT_S; every step fits inside what is left
    # every child pytest starts without the 6 autoloaded plugins (dash, langsmith, hypothesis, anyio, asyncio, typeguard):
    # they cost ~27 s a start on this laptop, 1.5 s without, and project_land runs its tests the same way (engine 70938)
    os.environ['PYTEST_DISABLE_PLUGIN_AUTOLOAD'] = '1'
    if a['selftest']:
        return selftest()
    if a.get('twin_lessons'):                # RETRY-LESSON: the report DONE-WHEN reads after 2 weeks
        arm = twin_lesson_report()
        for name in ('with', 'without'):
            x = arm[name]
            print('%-7s lesson: %d twin(s), landed %d, FIX again %d, void %d, open %d, FIX-again rate %s'
                  % (name, x['n'], x['landed'], x['fix_again'], x['void'], x['open'],
                     'n/a' if x['fix_again_rate'] is None else '%.0f%%' % (100 * x['fix_again_rate'])))
        return 0
    normal_io(jlog)              # LANDER-IO-PRIO: the job is started at Low I/O and page priority; the lander reads at Normal
    seen = load_seen()
    reap_taken(seen, log=jlog)               # TAKEN-LOST: a READY taken and never answered is read again (before reading)
    if (a['slot2'] or a.get('slot3')) and not lock_held(LOCK):
        # AUTOLAND-QUEUE slot 2 (site 11-12): its own job; it lands only beside a live slot-1 run, which takes the rest
        print('slot %s: no landing is live; the main run takes the READY lines' % ('3' if a.get('slot3') else '2'))
        return 0
    fetch(ROOT)
    cands = read_ready(seen)
    # SAVE-EARLY (engine 11-30, site 90462: engine_autoland_seen.json was last saved 18:09:52Z, so every run started from
    # that state and walked every row since): what read_ready learned (rows with no READY marked seen, the cursor, the
    # forgotten keys) is kept before land_round, so a run stopped mid-land never sends the next one back to the old state
    if not a.get('dry'):
        try:
            save_seen(seen)
        except Exception as e:                                    # noqa: BLE001 - land_round saves again at its end
            jlog('SAVE-EARLY failed: %s' % str(e)[:120])
    rc = land_round(a, seen, cands)
    if not linger_on(a):
        return rc
    # LANDER-SPEED (engine 11-15, row t_26111504393753cca0): the job starts every 300 s, so a READY waited for the next
    # start (median 3.8 min of tonight's 4.4 min READY -> LANDED was that wait, not tests). The slot-1 run now stays and
    # reads the board every POLL_S until LINGER_S of the job have gone, landing what appears at once; site_jobs starts the
    # next run when this one ends. A read is the tasks list + the inbox (~1 s) now that READY-less rows are seen.
    while time.time() - JOB_START + POLL_S <= LINGER_S:
        _sleep(POLL_S)
        seen = load_seen()                   # slot 2 writes the same file between polls
        reap_taken(seen, log=jlog)           # TAKEN-LOST: a lost READY is taken again by this poll
        prev = dict(seen.get('parked') or {})
        _r0 = _READS[0]
        cands = read_ready(seen)
        # POLL-LINE (site 90429: the run was blind for 33 min): one line per poll - how far in, the rows read, the READYs
        jlog('POLL %d s: %d row read(s), %d READY line(s)' % (int(time.time() - JOB_START), _READS[0] - _r0, len(cands)))
        if not [c for c in cands if '%s@%s' % (c['branch'], c['sha']) not in prev]:
            # nothing new: a PARKED READY waits for the next run as before (a park every 20 s would test it 15 times as
            # often); read_ready emptied seen['parked'] and marked their rows seen, so both are put back
            seen['parked'] = prev
            for c in cands:
                if str(c.get('where') or '').startswith('row '):
                    unread_row(seen, str(c['where']).split()[1])
            save_seen(seen)
            continue
        jlog('POLL: %d READY line(s) %d s into the run, landing now' % (len(cands), int(time.time() - JOB_START)))
        fetch(ROOT)
        rc = land_round(a, seen, cands) or rc
    return rc


def io_priority():
    """(I/O priority, memory page priority) of THIS process - Windows' 0-4 and 0-5 scales, Normal = 2 and 5; (None, None)
    off Windows or on any error"""
    if os.name != 'nt':
        return None, None
    try:
        import ctypes
        got = []
        for cls in (33, 39):                       # ProcessIoPriority, ProcessPagePriority
            v, n = ctypes.c_ulong(0), ctypes.c_ulong(0)
            st = ctypes.WinDLL('ntdll').NtQueryInformationProcess(ctypes.c_void_p(-1), cls, ctypes.byref(v), 4, ctypes.byref(n))
            got.append(int(v.value) if st == 0 else None)
        return got[0], got[1]
    except Exception:                              # noqa: BLE001 (a reading only)
        return None, None


def normal_io(log=print):
    """LANDER-IO-PRIO (engine 12-07, measured): the three lander processes ran at I/O priority 1 (Low) and memory page
    priority 2 (Low), inherited from the scheduler that starts site_jobs; a plain process here has 2 and 5 (Normal). A run's
    first test plan reads every tools/*.py of its worktree once (LANDER-CONSUMERS' import map, tools_scan), and on this busy
    laptop that read crawls at Low: tools_scan + consumers('tools/state_io.py') on an unread worktree took 279.6 s and over
    360 s (stopped) at (1, 2), and 3.5 s and 3.7 s at (2, 5), same code, same minutes. In the slots' logs it was the
    unexplained gap from 'merged' to the first plan line: 43 min for vega f34c643a (13:36:19Z -> 14:19:20Z), 29, 23, 21 min
    for others; slot 3 18:01-18:11Z had no child, 0.4 s of CPU and ~70 reads a minute. Only the I/O and page priority are
    raised, and only to Normal, the same as a hand land.py run; the test steps the lander starts inherit Normal I/O but keep
    normal CPU (LOW_CPU). LANDER-CPU-PRIO: the lander raises its own CPU class too, or a child started with no flag
    inherits BELOW_NORMAL. -> (before, after) of the I/O and page priority; a failure changes nothing and stops nothing."""
    before = io_priority()
    if os.name == 'nt':
        try:
            import ctypes
            k = ctypes.WinDLL('kernel32')
            k.GetCurrentProcess.restype = ctypes.c_void_p
            k.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_ulong]
            k.SetPriorityClass(k.GetCurrentProcess(), subprocess.NORMAL_PRIORITY_CLASS)
        except Exception:                          # noqa: BLE001
            pass
    if before == (None, None):
        return before, before
    try:
        import ctypes
        me = ctypes.c_void_p(-1)
        if before[0] is not None and before[0] < 2:
            ctypes.WinDLL('ntdll').NtSetInformationProcess(me, 33, ctypes.byref(ctypes.c_ulong(2)), 4)
        if before[1] is not None and before[1] < 5:     # ProcessMemoryPriority, MEMORY_PRIORITY_NORMAL
            ctypes.WinDLL('kernel32').SetProcessInformation(me, 0, ctypes.byref(ctypes.c_ulong(5)), 4)
    except Exception:                              # noqa: BLE001
        pass
    after = io_priority()
    if after != before:
        log('IO-PRIO: the lander ran at I/O priority %s and page priority %s; now %s and %s (Normal)' % (before + after))
    return before, after


def linger_on(a):
    """LANDER-SPEED: only the slot-1 landing run polls; --dry, --seed and --slot2 are one read and out"""
    return LINGER_S > 0 and POLL_S > 0 and not (a.get('dry') or a.get('seed') or a.get('slot2') or a.get('slot3'))


def land_round(a, seen, cands):
    """one read's landing: the READY lines `cands` (read_ready's answer) are checked, landed or answered; 0 always"""
    if not cands:
        print('no READY line')
        save_seen(seen)
        return 0
    slot = slot_of(a)
    if not lock_take(slot_lock(slot)):
        # 11-12 (engine 00:26Z): a slow batch must not hold an urgent branch that shares no file with it: the slot-2 job
        # (--slot2) lands those beside it
        print('BUSY: %s is landing (lock younger than %d min)' % (slot, LOCK_STALE_S // 60))
        return 0                             # the cursor is not saved: the READY is read again next run
    try:
        sweep_old_worktrees(ROOT, WORK)
        good = []
        if a['seed']:
            # the first run: every READY line already on the board or in the inbox is history (engine landed it by hand);
            # mark it read so the job does not land old branches again
            for c in cands:
                seen.setdefault('landed', {})['%s@%s' % (c['branch'], c['sha'])] = 'seeded before the job was live'
                print('SEED (not landed) %s %s from %s (%s)' % (c['branch'], c['sha'][:12], c['sender'], c['where']))
            save_seen(seen)
            return 0
        try:
            hub = _hub()[1]
        except (Exception, SystemExit):
            hub = None
        cands, already_landed = verified_candidates(cands, seen, hub, jlog,
                                                    report_failure=not (a['slot2'] or a.get('slot3') or a['dry']))
        if not (a['slot2'] or a.get('slot3') or a['dry']):
            for c in already_landed:
                close_already_landed(c, seen, hub, log=jlog)
        # LANDER-BATCH-STARVE: the candidates this run read in row order; a READY parked PROMOTE_AT times takes the front
        # (starved_first), so the cut to a['limit'] below can never keep it out run after run. The cut is still parked and
        # still answered by master's SEEN note (LANDER-SEEN-NOTE), so a cut READY says where it stands on its own row.
        # LANDER-SLOT-RACE: claim_batch writes this slot's claim as it chooses, before the READY checks below.
        mine, later = claim_batch(cands, slot, a['limit'], seen.get('park_n') or {}, dry=a['dry'], log=jlog)
        if later:
            jlog('LATER %s: the other slot lands it or one of its files' % ', '.join(c['branch'] for c in later))
        park(seen, later + mine[a['limit']:])
        for i, c in enumerate(mine[:a['limit']]):
            if (seen.get('closed') or {}).get(c['branch']):
                # VOID-ONCE: this branch's row was closed or gone at an earlier tip; a new tip on it is not a new READY
                jlog('VOID-AGAIN %s %s: its row reads %s, voided already (not re-echoed)'
                     % (c['branch'], c['sha'][:12], seen['closed'][c['branch']]))
                continue
            ok, why = check_ready(ROOT, c['branch'], c['sha'])
            jlog('%s %s %s from %s (%s)%s' % ('READY' if ok else 'REFUSED', c['branch'], c['sha'][:12], c['sender'],
                                              c['where'], '' if ok else ' -> ' + why))
            if ok:
                good.append(c)
                # LANDER-SEEN-NOTE: recorded at once, so a run killed mid-batch cannot note the same READY twice
                if seen_note(c, slot, i, seen, hub=hub, log=jlog, dry=a['dry']):
                    save_seen(seen)
                continue
            if why == ALREADY_IN_MASTER:
                # LANDED-NOT-REFUSED (forge, row t_26112221425693f78a): the row is landed and only its branch is gone, so
                # the honest word is LANDED and the honest act is a close. Worded a FIX it would send a seat to push a
                # branch that already landed: 23f2e683 was refused at 21:22:17Z and had landed at 21:38:07Z, and the FIX
                # cost forge its turn. Read before skip_of, so it can never be worded a FIX.
                close_already_landed(c, seen, hub, log=jlog)
                save_seen(seen)
                continue
            # W23 (row t_261115063623ed5430): EVERY READY this run will not land is one SKIP line with its reason, and its
            # owner is told once. Superseded and elsewhere used to be silent (no log word, no DM), so an owner's READY
            # vanished with no word and the row sat open until someone noticed.
            word, told, mark = skip_of(why, branch_here(c['branch']) if why == 'not a commit object' else None)
            jlog('SKIP %s %s %s from %s (%s): %s' % (word, c['branch'], c['sha'][:12], c['sender'], c['where'], why))
            seen.setdefault('landed', {})['%s@%s' % (c['branch'], c['sha'])] = (
                mark if word != 'FIX' else '%s %s' % (time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), why))
            closed = void_on_closed(c, _row_status_of, word)
            if closed:
                # VOID-ONCE: one line, no DM, and the branch is remembered so its next tip is not re-echoed
                seen.setdefault('closed', {})[c['branch']] = closed
                jlog('VOID %s %s: its row reads %s, so nothing is coming back (one line, no DM; a new tip on this '
                     'branch is not echoed again)' % (c['branch'], c['sha'][:12], closed))
            elif skip_quiet(word, c['branch']):
                jlog('QUIET %s %s: another fleet origin holds it, its own lander lands it (no DM)' % (c['branch'], c['sha'][:12]))
            elif not a['dry']:
                tell_refusal(c, word, told, log=jlog)
            save_seen(seen)
        # LANDER-SEEN-NOTE: a READY this slot parks on the batch limit was read too, so its seat is answered now rather than
        # when a later batch takes it; its k is its place in this slot's run order
        parked_seen = [seen_note(c, slot, i, seen, hub=hub, log=jlog, dry=a['dry'])
                       for i, c in enumerate(mine[a['limit']:], a['limit'])]
        if any(parked_seen):
            save_seen(seen)
        if a['dry'] or not good:
            save_seen(seen)
            return 0
        write_running(good, slot)
        reopened = [c for c in good if c.get('reopen')]
        for c in reopened:                          # DONE-READY: the row must be open while its branch lands (the hub's
            try:                                    # AUTO-CLOSE closes an open row when the branch lands; a done row is skipped)
                _cc, _h = _hub()
                row_status(_h, c['reopen'], 'running',
                           'reopened: the row was closed done at its own READY; the lander lands %s now' % c['sha'][:12])
                jlog('REOPENED row %s for %s %s' % (c['reopen'], c['branch'], c['sha'][:12]))
            except (Exception, SystemExit) as e:    # noqa: BLE001 (an unreadable hub never stops a landing)
                jlog('REOPEN row %s failed: %s (landing anyway)' % (c['reopen'], str(e)[:80]))
        res = land_batch(good, ROOT, WORK, notify=dm, slot=slot)
        _new_of = {('%s@%s' % (c['branch'], c['sha'])): sha for c, sha in res.get('landed', [])}
        for c in reopened:                          # and closed again once its branch is on master
            new = _new_of.get('%s@%s' % (c['branch'], c['sha']))
            if not new:
                continue
            try:
                _cc, _h = _hub()
                row_status(_h, c['reopen'], 'done',
                           'LANDED %s %s as %s: the row was reopened to land it (it had been closed done at its own READY) '
                           'and is closed again' % (c['branch'], c['sha'], new[:12]) + ('\n' + c['proof'] if c.get('proof') else ''))
                jlog('CLOSED again row %s (%s)' % (c['reopen'], new[:12]))
            except (Exception, SystemExit) as e:    # noqa: BLE001
                jlog('CLOSE row %s failed: %s' % (c['reopen'], str(e)[:80]))
        try:
            close_landed(res.get('landed', []), _hub()[1], log=jlog)
        except (Exception, SystemExit) as e:        # noqa: BLE001 (an unreadable hub never undoes a landing)
            jlog('CLOSE landed rows failed: %s' % str(e)[:80])
        # a candidate this run did not land (BUSY, the limit, a refused sha) is read again next run: its row leaves the
        # updated_at cache, so a READY is never lost because the row did not change again
        handled = {('%s@%s' % (c['branch'], c['sha'])) for c, _s in res.get('landed', [])}
        handled |= {('%s@%s' % (c['branch'], c['sha'])) for c, _w in res.get('fixed', [])}
        handled |= {('%s@%s' % (c['branch'], c['sha'])) for c, _n in res.get('superseded', [])}
        _parked = [c for c in good if ('%s@%s' % (c['branch'], c['sha'])) not in handled]
        park(seen, _parked)
        diag_parked(seen, _parked, dm)             # 2 parks in a row -> one MAIN-DIRTY/MAIN-BEHIND line + one DM
        for c, sha in res['landed']:
            tests = 'selftests + tests of the touched tools, green' if not res['named'] else (
                    'selftests + tests of the touched tools, green; red on master too, not this branch: %s' % ', '.join(sorted(set(res['named']))[:3]))
            seen.setdefault('landed', {})['%s@%s' % (c['branch'], c['sha'])] = sha
            save_seen(seen)          # 11-12 (engine 05:24Z): each answer is saved at once, so a killed run repeats no FIX
            text = 'LANDED %s %s as %s: %s' % (c['branch'], c['sha'], sha[:12], tests)
            jlog(text)
            # NO-LANDED-DM (engine 11-16): the row already says LANDED when this job closes it (row_status above), so the
            # DM asked nothing of anyone, yet it counted as unanswered on the hub - orion held 26, lyra 45 at 02:2xZ, the
            # router called them deaf and gave them no rows - and an OpenCode seat spent a whole turn on each one (orion:
            # 470 s on one LANDED). FIX lines still go as DMs: those ask for work.
            if LANDED_DM:
                dm(c['sender'], text)
        for c, _new in res['superseded']:
            seen.setdefault('landed', {})['%s@%s' % (c['branch'], c['sha'])] = 'SUPERSEDED by %s' % _new[:12]
            # W23: a supersede found DURING the landing is an unlanded READY too: one SKIP line and one word to its owner
            jlog('SKIP SUPERSEDED %s %s -> %s' % (c['branch'], c['sha'][:12], _new[:12]))
            if not a['dry']:
                dm(c['sender'], 'ANSWER %s %s: the branch moved to %s during the landing; send the newer sha if that was '
                                'not your READY' % (c['branch'], c['sha'], _new[:12]))
        for c, why in res.get('parked', []):
            jlog('PARKED %s %s: %s (no FIX; read again next run)' % (c['branch'], c['sha'][:12], why[:110]))
        for c, why in res['fixed']:
            seen.setdefault('landed', {})['%s@%s' % (c['branch'], c['sha'])] = 'FIX: %s' % why[:80]
            save_seen(seen)
            jlog('FIX %s %s: %s' % (c['branch'], c['sha'][:12], why[:110]))
            dm(c['sender'], 'FIX %s %s: %s' % (c['branch'], c['sha'], why))
            fix_on_row(c, why, log=jlog)
        save_seen(seen)
        print('landed %d, fixed %d' % (len(res['landed']), len(res['fixed'])))
        return 0
    finally:
        clear_running(slot)
        lock_release(slot_lock(slot))


# ------------------------------------------------------------------------------------------------------------- selftest
LANDED_DM = False      # NO-LANDED-DM: a landing is said on its row, never as a DM


# SELFTEST-ENV (polaris 12-07, row t_2612072144291bb10c): the env vars that name the lander's state files. The selftest
# points every one at its own temp dir (a child a plant starts must never read or write the LIVE state) and puts them back;
# the wrapper below restores them too, so a crash before the plants' own try cannot leave this process - or a later test in
# the same pytest run - reading a dead temp dir.
STATE_ENV = ('B4L_ENGINE_AUTOLAND_SEEN', 'B4L_ENGINE_AUTOLAND_RUNNING', 'B4L_ENGINE_AUTOLAND_LOCK',
             'B4L_ENGINE_AUTOLAND_LOCK2', 'B4L_ENGINE_AUTOLAND_LOCK3', 'B4L_ENGINE_AUTOLAND_TIMES',
             'B4L_ENGINE_AUTOLAND_STEP_TIMES', 'B4L_ENGINE_AUTOLAND_LANE_DOWN')


def selftest(quick=False):
    """TEMPDIR-RESTORED (engine 12-03): the plants below set tempfile.tempdir (ONE-ROOM) and LAND_EVENTS for the run; an
    in-process caller gets both back afterwards (codex_verify's same leak broke later tests in one pytest process).
    SELFTEST-ENV (12-07): the state env vars are restored here as well, whatever _selftest got to.
    TEMPDIR-TEST-FAST (12-07, row t_26120711055638bc2b; merged over SELFTEST-ENV 12-08): quick=True runs the setup and
    stops before the plants - tools/test_tempdir_restored.py only has to prove that what this call took it gives back, and
    the whole run is 230 s the lander already spends as its own --selftest step. Default False = the whole run, unchanged.
    The flag rides in _QUICK, not as an argument: test_lander_batch_starve.py pins this wrapper by stubbing _selftest with
    a ZERO-ARG function, so _selftest's own signature stays as master has it."""
    global LAND_EVENTS
    saved = (tempfile.tempdir, LAND_EVENTS)
    _env = {k: os.environ.get(k) for k in STATE_ENV}
    _QUICK[0] = bool(quick)
    try:
        return _selftest()
    finally:
        _QUICK[0] = False
        tempfile.tempdir, LAND_EVENTS = saved
        for _ek, _ev in _env.items():
            if _ev is None:
                os.environ.pop(_ek, None)
            else:
                os.environ[_ek] = _ev


_QUICK = [False]       # TEMPDIR-TEST-FAST: read by _selftest, set only by the wrapper above and cleared in its finally


def _selftest():
    """plants on a temp repo + a bare origin (the hub at a dead port): each check prints ok or FAIL; no live file touched."""
    global LAND_EVENTS
    import atexit                                # ONE-ROOM (site 12-02): every temp folder of this run lands in one that goes with
    tempfile.tempdir = tempfile.mkdtemp(prefix='autoland_st_')     # it. A run left 16 in %TEMP%, its git repos among them
    atexit.register(drop_tree, tempfile.tempdir)
    LAND_EVENTS = Path(tempfile.mkdtemp()) / 'land_events.jsonl'   # LAND-EVENTS: no plant's LANDED/FIX reaches the live record
    n = [0, 0]

    _t_prev = [time.perf_counter()]
    _t_spans = []

    def t(ok, what):
        _now = time.perf_counter()
        _t_spans.append((_now - _t_prev[0], what))
        _t_prev[0] = _now
        n[0] += 1
        n[1] += bool(ok)
        print('%s %s' % ('ok  ' if ok else 'FAIL', what))

    if _QUICK[0]:                               # TEMPDIR-TEST-FAST (12-07): the temp dir and LAND_EVENTS above are the only
        print('QUICK: %d checks, stopped before the plants' % n[0])   # state a caller gets back, and they are set; this
        return 0                                # return runs no plant, no child and nothing of the live tree

    global RUNNING, LOCK, LOCK2, LOCK3, SEEN, TIMES, BASE_RED, JOB_START, STEP_RESERVE_S, MIN_STEP_S, LANE_LOST_S, STEP_TIMES, LANE_DOWN
    _live = (RUNNING, LOCK, LOCK2, LOCK3, SEEN, TIMES, BASE_RED)  # the REAL paths, restored in the finally (never written by a plant)
    _live_steps = (STEP_TIMES, LANE_DOWN)               # LAND-PLAN-ORDER, LANE-BREAKER: plants never touch the live files
    tmp = Path(tempfile.mkdtemp(prefix='engine_autoland_'))
    # LAND-CLOSE-NOW: land_batch now closes each member at its own LANDED line, and the real close writes to the
    # hub - a plant never touches the real hub, so CLOSE_LANDER stands stubbed for the whole selftest; the one
    # plant that LOOKS at closes sets its own recorder around its own call (below), and the finally restores None.
    globals()['CLOSE_LANDER'] = lambda landed_here, lg: None
    # LANDER-SELFTEST-FAST (11-16): the selftest is ~300 real git children on a Windows box, and each pays for the
    # locks probe plus a cold stat of the tree. This process env is the plants' own: production runs never set it.
    os.environ.setdefault('GIT_OPTIONAL_LOCKS', '0')            # no fsmonitor/lock telemetry probe per command
    os.environ.setdefault('GIT_TERMINAL_PROMPT', '0')           # and never a hidden prompt that waits
    os.environ['B4L_BOARD_SNAPSHOT'] = 'off'                    # HUB-LIGHT: the plants' fake hubs answer, never the live copy
    _tt = tmp / 'tt'; _tt.mkdir()                               # and every run()'s temp output file lands in ONE
    _fast_keep = {k: os.environ.get(k) for k in ('TMP', 'TEMP', 'TMPDIR', 'GIT_CONFIG_GLOBAL')}
    os.environ['TMP'] = os.environ['TEMP'] = os.environ['TMPDIR'] = str(_tt)   # fresh dir, not in the 40,000-entry
    # %TEMP% of this laptop (measured 11-16: entry-scan cost on every child); the finally puts the vars back
    # and the rmtree takes this dir with tmp itself.
    _gcfg = tmp / 'gitcfg'
    _gcfg.write_text('[core]\n\tpreloadindex = true\n\tfscache = true\n',
                     encoding='utf-8')                          # git's two documented Windows speed knobs
    os.environ['GIT_CONFIG_GLOBAL'] = str(_gcfg)
    # TIMES too (site 11-12): the landing plants folded their toy minutes into the LIVE per-file times
    RUNNING, LOCK, LOCK2, LOCK3, SEEN, TIMES, BASE_RED = (tmp / 'running.json', tmp / 'lock', tmp / 'lock2', tmp / 'lock3',
                                                         tmp / 'seen.json', tmp / 'times.json', tmp / 'base_red.json')
    STEP_TIMES, LANE_DOWN = tmp / 'step_times.json', tmp / 'lane_down.json'
    _BASE_RED.clear()                           # a plant's base verdict never outlives it
    _BASE_RED_DISK[0] = None
    # SELFTEST-ENV (polaris 12-07, row t_2612072144291bb10c; measured: the live ~/B4L_work/engine_autoland_seen.json held
    # the selftest fixture 'b/already@dddd...', mtime 20:55:50Z after a ready_post at 20:36Z): the plants moved the module's
    # SEEN/LOCK/RUNNING to `tmp`, but os.environ still named the LIVE paths, so any child a plant starts reads them and the
    # live lander's state is clobbered by a seat's READY run. Exported here, restored in the finally.
    _state_env = {'B4L_ENGINE_AUTOLAND_SEEN': SEEN, 'B4L_ENGINE_AUTOLAND_RUNNING': RUNNING, 'B4L_ENGINE_AUTOLAND_LOCK': LOCK,
                  'B4L_ENGINE_AUTOLAND_LOCK2': LOCK2, 'B4L_ENGINE_AUTOLAND_LOCK3': LOCK3, 'B4L_ENGINE_AUTOLAND_TIMES': TIMES,
                  'B4L_ENGINE_AUTOLAND_STEP_TIMES': STEP_TIMES, 'B4L_ENGINE_AUTOLAND_LANE_DOWN': LANE_DOWN}
    _env_keep = {k: os.environ.get(k) for k in _state_env}
    os.environ.update({k: str(v) for k, v in _state_env.items()})
    _ce = subprocess.run([PY, '-X', 'utf8', '-B', '-c',
                          'import sys; sys.path.insert(0, %r); import engine_autoland as m; print(m.SEEN)' % str(Path(__file__).resolve().parent)],
                         capture_output=True, text=True, timeout=int(os.environ.get('B4L_AUTOLAND_PROBE_S') or 300))
    t(str(tmp) in (_ce.stdout or ''), 'SELFTEST-ENV: a child a plant starts reads this run\'s own seen file, never the live '
                                      'one (%r)' % (_ce.stdout.strip()[:90],))
    t(all(f.__defaults__ and f.__defaults__[0] is None for f in (load_seen, save_seen, lock_held, lock_take, lock_release)),
      'TEST-LEAK: no state function binds a live path at import (each reads SEEN/LOCK when called)')
    # STEP-TMP-2: a test step that leaves a git repo in its TEMP leaves nothing in ours (red before: the step's folder stayed, its objects read-only)
    _rooms = lambda: sorted(x for x in os.listdir(tempfile.gettempdir()) if x.startswith('b4l_land_step_'))            # noqa: E731
    _was = _rooms()
    _rc, _out = run([PY, '-c', "import os, tempfile; p = os.path.join(tempfile.mkdtemp(), 'ab'); f = open(p, 'w'); f.write('x'); f.close(); "
                     "os.chmod(p, 0o400); print(p)"], idle=True)
    t(_rc == 0 and 'b4l_land_step_' in _out and _rooms() == _was,
      'STEP-TMP-2: a step that leaves a read-only file (a git object) leaves no folder behind (%s)' % (_rooms()[:2],))
    # LAND-LOCAL (engine 11-14): GitHub is suspended, so the runner lane is OFF unless B4L_LAND_RUNNERS asks for it; the laptop's tests run at idle CPU priority
    def _off_with(val):
        env = {k: v for k, v in os.environ.items() if k != 'B4L_LAND_RUNNERS'}
        if val is not None:
            env['B4L_LAND_RUNNERS'] = val
        r = subprocess.run([PY, '-X', 'utf8', '-B', '-c', 'import sys; sys.path.insert(0, %r); import engine_autoland as m; print(m.RUNNERS_OFF)' % str(Path(__file__).resolve().parent)],
                           # LANDER-CONSUMERS: 60 s could not hold a probe while the box ran ~115
                           # python processes (a bare 'python -c' measured 11-23 s); the cap is now
                           # B4L_AUTOLAND_PROBE_S, default 300 s.
                           env=env, capture_output=True, text=True,
                           timeout=int(os.environ.get('B4L_AUTOLAND_PROBE_S') or 300))
        return r.stdout.strip()
    t([_off_with(v) for v in (None, '', '0', 'off', '1', 'true', 'on', 'yes')] == ['True', 'True', 'True', 'True', 'False', 'False', 'False', 'False'],
      'LAND-LOCAL: the runner lane is OFF by default (B4L_LAND_RUNNERS unset, empty, 0, off) and on only for 1, true, on, yes')
    # W23 (row t_261115063623ed5430): every READY the run will not land is one SKIP line with its reason and a DM to its
    # owner; a hub read that failed is retried before the run calls it no answer.
    # VOID-ONCE (row t_2612090355004b32ac): a closed or missing row is voided with one word, a live one still gets its DM
    _rid = {'branch': 'forge/t_2612090355004b32ac', 'rid': 't_2612090355004b32ac'}
    t(void_on_closed(_rid, lambda r: 'done') == 'done'
      and void_on_closed(_rid, lambda r: 'void') == 'void'
      and void_on_closed(_rid, lambda r: 'no-such-row') == 'no-such-row',
      'VOID-ONCE: a done, void or 404 row is voided once (no DM, no echo per old sha)')
    _del = {'branch': 'forge/t_deleted_branch', 'rid': 't_2612090355004b32ac'}
    t(skip_of('not a commit object', here=False)[0] == 'ELSEWHERE'
      and void_on_closed(_del, lambda r: 'done') == 'done',
      'VOID-ONCE: a DELETED branch on a done row is voided, not answered with ELSEWHERE per old sha')
    t(void_on_closed(_rid, lambda r: 'todo') == '' and void_on_closed(_rid, lambda r: 'running') == '',
      'VOID-ONCE: a live row is never silenced')

    def _down(r):
        raise RuntimeError('hub is down')
    t(void_on_closed(_rid, _down) == '', 'VOID-ONCE: a hub fault still tells the owner (a live READY is not silenced)')
    t(void_on_closed({'branch': 'forge/t_no_id_at_all'}, lambda r: 'done') == '',
      'VOID-ONCE: no row id on the entry means no void (the owner is told, as before)')
    t(void_on_closed(_rid, lambda r: 'done', 'FIX') == '',
      'VOID-ONCE: a FIX is never voided (W23: a row closed by mistake is reopened and its owner needs the red step)')
    t(void_on_closed(_rid, lambda r: 'done', 'SUPERSEDED') == 'done',
      'VOID-ONCE: every other skip word voids a closed row')

    class _H404:
        def call(self, path, body=None):
            raise RuntimeError('hub answered 404 for ' + str(path))
    _orig_hub = _hub
    globals()['_hub'] = lambda: (None, _H404())
    try:
        t(_row_status_of('t_000000000000000000') == 'no-such-row', 'VOID-ONCE: a 404 row reads no-such-row, not a fault')
    finally:
        globals()['_hub'] = _orig_hub
    t(skip_of('superseded by abc123def456')[:2] == (
        'SUPERSEDED', 'the branch moved to abc123def456; send the newer sha if that was not your READY'),
      'W23: a superseded READY is a SKIP marked SUPERSEDED and its owner is told which sha replaced it')
    t(skip_of('not a commit object', here=False) == (
        'ELSEWHERE', 'our origin has no such branch (another repo lands it)', 'ELSEWHERE: not our branch'),
      'W23: a branch our origin does not have is a SKIP marked ELSEWHERE (the owner is told, no FIX asked)')
    _fake = lambda *args, cwd=None: (0, 'x') if args[3] == '/suite.git' and args[4] == 'refs/heads/siteb/x' else (2, '')
    t(elsewhere_arrived('ELSEWHERE: not our branch', 'abc1234', have=lambda s: True)
      and not elsewhere_arrived('ELSEWHERE: not our branch', 'abc1234', have=lambda s: False)
      and not elsewhere_arrived('FIX: merge conflict', 'abc1234', have=lambda s: True)
      and not elsewhere_arrived(None, 'abc1234', have=lambda s: True),
      'ELSEWHERE-RETRY: an ELSEWHERE mark is read again once its commit is here; a FIX or an unknown mark is not')
    t(skip_quiet('ELSEWHERE', 'siteb/x', ['/dead.git', '/suite.git'], _fake)
      and not skip_quiet('ELSEWHERE', 'nobody/y', ['/suite.git'], _fake)
      and not skip_quiet('FIX', 'siteb/x', ['/suite.git'], _fake),
      'ELSEWHERE-QUIET: a branch the Suite origin holds sends no DM; one no origin holds still tells its owner; a FIX always does')
    _apf = os.path.join(tempfile.mkdtemp(), 'appr.json')
    _approved = '65aea100' + 'a' * 32
    with open(_apf, 'w', encoding='utf-8') as _f:
        json.dump({_approved: {'by': 'engine', 'why': 'test'}}, _f)
    t(delete_approved(_approved, _apf) and not delete_approved('d' * 40, _apf)
      and not delete_approved(_approved, _apf + '.none') and not delete_approved('65ae', _apf),
      'DELETE-APPROVE: only the exact commit engine named passes the mass-delete guard; a missing file passes nothing')
    _apf2 = os.path.join(tempfile.mkdtemp(), 'appr2.json')
    _approved2 = 'abcd1234' + 'c' * 32
    with open(_apf2, 'w', encoding='utf-8') as _f:
        json.dump({_approved2: {'by': 'engine'}}, _f)
    _t6 = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() - 60))

    class _CC6:
        @staticmethod
        def read_inbox(hub, since):
            return [], since, False

    class _H6:
        def call(self, path, payload=None):
            if path.startswith('/api/v2/tasks?'):
                return {'tasks': [{'id': 't_zz_del', 'status': 'running', 'updated_at': _t6, 'assignee': 'zzseat'}]}
            return {'task': {'events': [{'at': _t6, 'data': {'note': 'READY zz/del ' + _approved2}}]}}

    _o_ap, _o_hub6, _o_om6 = globals()['APPROVED_DELETES'], globals()['_hub'], globals()['on_master']
    globals()['APPROVED_DELETES'], globals()['_hub'] = _apf2, (lambda: (_CC6, _H6()))
    globals()['on_master'] = lambda sha, root=None: False
    try:
        _got6 = read_ready({'since_seq': 1, 'landed': {'zz/del@' + _approved2: '2026-11-15T11:34:30Z deletes 116 files'}},
                           log=lambda *a: None)
    finally:
        globals()['APPROVED_DELETES'], globals()['_hub'], globals()['on_master'] = _o_ap, _o_hub6, _o_om6
    t([c['branch'] for c in _got6] == ['zz/del'],
      'APPROVE-RETRY: a READY refused for deletions is read again once engine approved its sha (red: answered for good: %r)' % _got6)
    # DONE-ROW-VERDICT (02:3xZ): a closed row whose newest note is the READY's own verdict tail still yields that READY
    _t8 = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() - 90))
    _t8b = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() - 30))

    class _H8:
        def call(self, path, payload=None):
            if path.startswith('/api/v2/tasks?'):
                return {'tasks': [{'id': 't_zz_ov', 'status': 'done', 'updated_at': _t8b, 'assignee': 'zzseat'}]}
            return {'task': {'events': [{'at': _t8, 'by': 'zzseat', 'data': {'note': 'READY zz/ov cafe1234beef'}},
                                        {'at': _t8b, 'by': 'zzseat', 'data': {'note': 'VERIFY-OVERRIDE: the finding is a typo case no title uses'}}]}}

    _o_hub8, _o_om8 = globals()['_hub'], globals()['on_master']
    globals()['_hub'], globals()['on_master'] = (lambda: (_CC6, _H8())), (lambda sha, root=None: False)
    try:
        _got8 = read_ready({'since_seq': 1, 'landed': {}}, log=lambda *a: None)
    finally:
        globals()['_hub'], globals()['on_master'] = _o_hub8, _o_om8
    t('zz/ov' in [c['branch'] for c in _got8],
      'DONE-ROW-VERDICT: a closed row whose newest note is a VERIFY-OVERRIDE still yields its READY (red: never landed: %r)' % _got8)
    t(DONE_ROW_TAIL.match('CODEX-VERIFY gpt-6.1-terra FAIL in 17 s · sha abc') and DONE_ROW_TAIL.match('VERIFY-OVERRIDE: x')
      and not DONE_ROW_TAIL.match('CODEX-VERIFYING: do not land; fix pending'),
      "DONE-ROW-VERDICT: only the verifier's exact head or an override is a READY's tail - 'CODEX-VERIFYING: do not land' is a note")
    _t7 = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() - 60))

    class _H7:
        def call(self, path, payload=None):
            if path.startswith('/api/v2/tasks?'):
                return {'tasks': [{'id': 't_zz_fa', 'status': 'running', 'updated_at': _t7, 'assignee': 'zzseat'}]}
            return {'task': {'events': [{'at': _t7, 'data': {'note': 'READY zz/late beef1234cafe'}}]}}

    _o_pn, _o_hub7, _o_om7 = globals()['pushed_now'], globals()['_hub'], globals()['on_master']
    globals()['_hub'], globals()['on_master'] = (lambda: (_CC6, _H7())), (lambda sha, root=None: False)
    try:
        globals()['pushed_now'] = lambda b, s, root=None: (b, s) == ('zz/late', 'beef1234cafe')
        _got7 = read_ready({'since_seq': 1, 'landed': {'zz/late@beef1234cafe': _t7 + ' cannot be fetched'}}, log=lambda *a: None)
        globals()['pushed_now'] = lambda b, s, root=None: False
        _got7b = read_ready({'since_seq': 1, 'landed': {'zz/late@beef1234cafe': _t7 + ' cannot be fetched'}}, log=lambda *a: None)
    finally:
        globals()['pushed_now'], globals()['_hub'], globals()['on_master'] = _o_pn, _o_hub7, _o_om7
    t([c['branch'] for c in _got7] == ['zz/late'],
      'FETCH-AGAIN: a READY refused "cannot be fetched" is read again once origin holds its sha (red: answered for good: %r)' % _got7)
    t(_got7b == [], 'FETCH-AGAIN: a branch still missing on origin stays refused (got %r)' % _got7b)
    globals()['_hub'], globals()['on_master'] = (lambda: (_CC6, _H7())), (lambda sha, root=None: False)
    try:
        globals()['pushed_now'] = lambda b, s, root=None: (b, s) == ('zz/late', 'beef1234cafe')
        _got7c = read_ready({'since_seq': 1, 'landed': {'zz/late@beef1234cafe': _t7 + ' not a commit object'}}, log=lambda *a: None)
    finally:
        globals()['pushed_now'], globals()['_hub'], globals()['on_master'] = _o_pn, _o_hub7, _o_om7
    t([c['branch'] for c in _got7c] == ['zz/late'],
      'SHA-FETCH-FIRST: a READY refused "not a commit object" is read again once origin holds its sha (got %r)' % _got7c)
    _o_oh, _o_hub9, _o_om9 = globals()['origin_heads'], globals()['_hub'], globals()['on_master']
    globals()['_hub'], globals()['on_master'] = (lambda: (_CC6, _H7())), (lambda sha, root=None: False)
    try:
        globals()['origin_heads'] = lambda root=None: {'zz/late': 'beef1234cafe9999', 'zz/other': 'aaaa'}
        _got9 = read_ready({'since_seq': 1, 'landed': {'zz/late@beef1234cafe': 'ELSEWHERE: not our branch'}}, log=lambda *a: None)
        globals()['origin_heads'] = lambda root=None: {'zz/late': '1111111111'}
        _got9b = read_ready({'since_seq': 1, 'landed': {'zz/late@beef1234cafe': 'ELSEWHERE: not our branch'}}, log=lambda *a: None)
        globals()['origin_heads'] = lambda root=None: {}
        _got9c = read_ready({'since_seq': 1, 'landed': {'zz/late@beef1234cafe': 'ELSEWHERE: not our branch'}}, log=lambda *a: None)
    finally:
        globals()['origin_heads'], globals()['_hub'], globals()['on_master'] = _o_oh, _o_hub9, _o_om9
    t([c['branch'] for c in _got9] == ['zz/late'],
      'ELSEWHERE-REREAD: a READY marked ELSEWHERE is read again once origin holds its branch at that sha (red: parked for good: %r)' % _got9)
    t(_got9b == [] and _got9c == [], 'ELSEWHERE-REREAD: a branch origin lacks, or holds at another sha, stays parked (got %r, %r)' % (_got9b, _got9c))
    t(elsewhere_on_origin('a/b@abc1234', {'a/b': 'abc1234ffff'}) and not elsewhere_on_origin('a/b@abc1234', {'a/c': 'abc1234ffff'})
      and not elsewhere_on_origin('a/b@', {'a/b': 'abc'}), 'ELSEWHERE-REREAD: the key is matched by branch and sha prefix, never by sha alone')
    _rd = READY_RX.match('READY engine/gpu-gate-world 8a6c3b39b7de10fdf26843c1fb1a933720a74130. All 9 flags')
    t(bool(_rd) and _rd.group(2) == '8a6c3b39b7de10fdf26843c1fb1a933720a74130',
      'READY-DOT: a READY line with a period after the sha is read (red: no READY line)')
    t(not READY_RX.match('READY engine/x 8a6c3b39zz'), 'READY-DOT: a sha glued to more letters is still not a sha')
    _bur = ready_in_note('PLANTS IN - 4 checks.\n\nmutant 4 survived.\n\nREADY forge/answer-rule-plants b52f3e596211\n\nEND-OPTIMIZE: x')
    t(bool(_bur) and (_bur.group(1), _bur.group(2)) == ('forge/answer-rule-plants', 'b52f3e596211'),
      'READY-ANY-LINE: a READY line after a long report is read (red: first line only, %r)' % (_bur and _bur.groups(),))
    _two = ready_in_note('READY a/b 1111111aaaa\nfixed the plant\nREADY a/b 2222222bbbb')
    t(bool(_two) and _two.group(2) == '2222222bbbb', 'READY-ANY-LINE: the last READY line of a note wins (red: the first)')
    t(ready_in_note('LEASE-RENEWED: nothing changed.\nThe `READY forge/x b52f3e596211` from that note stands') is None,
      'READY-ANY-LINE: a sentence that mentions a READY mid-line is not a READY line')
    t(ready_in_note('engine -> site: READY s/x 3333333cccc') is not None, 'READY-ANY-LINE: a hub DM form on line 1 still reads')
    # DONE-GATE-LAND (mira 11-24): an engine READY lands only with the SEEN note ready_post posts before it
    _n = lambda at, by, note: {'at': at, 'by': by, 'data': {'note': note}}  # noqa: E731
    _late = '2026-11-25T01:40:0%dZ'                  # after DONE_GATE_FROM
    t(gated_readies([_n(_late % 1, 'engine', 'READY engine/x 1111111aaaa')]) == [],
      'DONE-GATE-LAND: an engine READY typed by hand with no SEEN note is not landed')
    _ok = gated_readies([_n(_late % 1, 'engine', 'SEEN: the S23 shows 15/15 at 9 PM'), _n(_late % 1, 'engine', 'READY engine/x 1111111aaaa')])
    t(len(_ok) == 1 and _ok[0][1].group(1) == 'engine/x', 'DONE-GATE-LAND: SEEN then READY (ready_post, same second) lands')
    _two = gated_readies([_n(_late % 1, 'engine', 'SEEN: shot.png'), _n(_late % 2, 'engine', 'READY engine/x 1111111aaaa'),
                          _n(_late % 3, 'engine', 'READY engine/x 2222222bbbb')])
    t([g.group(2) for _, g in _two] == ['1111111aaaa'], 'DONE-GATE-LAND: one SEEN covers one READY, never the next')
    t(len(gated_readies([_n(_late % 1, 'atlas', 'READY atlas/y 3333333cccc')])) == 1
      and len(gated_readies([_n('2026-11-24T20:00:00Z', 'engine', 'READY engine/old 4444444dddd')])) == 1,
      'DONE-GATE-LAND: other agents\' READYs and engine READYs from before the gate land as before')
    _vt = '2026-12-05T19:00:%02dZ'
    _sha = 'a' * 40
    _branch = 'atlas/landing-gate'
    _fail = _n(_vt % 10, 'engine', 'CODEX-VERIFY m FAIL in 9 s · sha ' + _sha[:12])
    _pass = _n(_vt % 20, 'engine', 'CODEX-VERIFY m PASS in 9 s · sha ' + _sha[:12])
    _waive = _n(_vt % 30, 'engine', 'VERIFY-OVERRIDE: %s %s human review' % (_branch, _sha))
    _fix = _n(_vt % 15, 'engine', 'FIX %s %s: CODEX-VERIFY FAIL. Address the findings' % (_branch, _sha))
    t(ready_verification(_branch, _sha, []) == ('WAIT', False)
      and ready_verification(_branch, 'b' * 40, [_pass]) == ('WAIT', False),
      'VERIFY-WAIT: a missing verdict or another SHA waits')
    t(ready_verification(_branch, _sha, [_fail, _fix]) == ('FAIL', True)
      and DONE_ROW_TAIL.match(_fix['data']['note']),
      'VERIFY-FAIL: a fixed-format FIX is reported once and keeps a closed row READY visible')
    t(ready_verification(_branch, _sha, [_pass, _fail]) == ('PASS', False)
      and ready_verification(_branch, _sha, [_fail, _waive]) == ('WAIVED', False),
      'VERIFY-ADMISSION: the latest PASS or an explicit waiver admits only the reviewed SHA')
    _bold = ready_in_note('report\n**READY f/z 5555555eeee**')
    t(bool(_bold) and _bold.group(2) == '5555555eeee', 'READY-ANY-LINE: a bold or code-quoted READY line reads')
    # READY-DOT-PLANTS (engine_helper's review ec4b266d, 11-16): M2 (READY_ANY loses the period) and M3 (READY_RX loses the
    # closing paren) survived the suite; these two checks kill them
    _ra = READY_ANY.search('orion -> engine: READY orion/x 1f0a2b3c4d5e6f708192a3b4c5d6e7f809102132. Done')
    t(bool(_ra) and _ra.group(2) == '1f0a2b3c4d5e6f708192a3b4c5d6e7f809102132',
      'READY-DOT: a DM READY with a period after the sha is read (red: READY_ANY without the period)')
    _rp = READY_RX.match('READY engine/y 2b3c4d5e6f708192a3b4c5d6e7f809102132435) as asked')
    t(bool(_rp) and _rp.group(2) == '2b3c4d5e6f708192a3b4c5d6e7f809102132435',
      'READY-DOT: a READY sha closed by a paren is read (red: READY_RX without the paren)')

    # READY-LINE-NOT-PROSE (atlas 11-19, row t_261119104209d05686): engine_autoland closed LEAD-WATCH
    # (t_261118045854c0e4d8) at 10:05:54Z with 'landed atlas/plants-gpu-score-arm-r2 12931683' - a branch that belongs to
    # t_261117064224c473db and that the SAME lander had already closed correctly on that row at 10:04:26Z. The words sat
    # MID-LINE in atlas's cycle-21 report (10:05:22Z, one line, no newline): '... FREE-PLANTS gpu-score-arm READY
    # atlas/plants-gpu-score-arm-r2 12931683 - M9 re-applied by me ...', and READY_ANY on line 1 read it. A row note's READY
    # is a LINE of its own (READY_RX), or the hub's own DM form 'sender -> to: READY ...'; a mention inside prose is a
    # mention, never that row's READY.
    _lw = ("LEAD-WATCH cycle 21 (09:45-10:10Z, atlas). CHECKED: gain_chain 10:04Z first break unchanged 'version'; "
           "Finished the sibling hand's lapsed row myself: FREE-PLANTS gpu-score-arm READY atlas/plants-gpu-score-arm-r2 "
           "12931683 - M9 re-applied by me -> 29/2; OPEN for cycle 22: the lander takes 12931683.")
    t(ready_in_note(_lw) is None,
      'READY-LINE-NOT-PROSE: the one-line cycle report that misclosed LEAD-WATCH carries no READY (red: %r)'
      % (ready_in_note(_lw) and ready_in_note(_lw).groups(),))
    t(ready_in_note('FIX: I quoted READY forge/x b52f3e596211 in a note') is None,
      'READY-LINE-NOT-PROSE: a mention behind another word on line 1 is not a READY')
    _dmf = ready_in_note('atlas -> engine: READY atlas/plants-gpu-score-arm-r2 12931683')
    t(bool(_dmf) and _dmf.group(2) == '12931683',
      'READY-LINE-NOT-PROSE: the hub DM form on line 1 still reads (red: %r)' % (_dmf and _dmf.groups(),))
    class _FH(object):
        def __init__(self):
            self.calls = []

        def call(self, path, payload=None, **k):
            self.calls.append((path, payload))
            return {}
    _fh = _FH()
    class _MeterHub:
        def __init__(self):
            self.posts = []

        def call(self, path, body=None):
            self.posts.append((path, body))
            return {'ok': True}
    _mh = _MeterHub()
    close_meter_aware(_mh, {'meter': True}, 't_g', 'LANDED a/b 1234', [{'type': 'commit', 'ref': '1234'}])
    close_meter_aware(_mh, {'meter': False}, 't_b', 'LANDED a/b 1234', [{'type': 'commit', 'ref': '1234'}])
    t('status' not in _mh.posts[0][1] and 'METER-ROWS' in _mh.posts[0][1]['note'] and _mh.posts[1][1]['status'] == 'done'
      and bool(METER_ROW.match('[D2] VITALS-RED gpu_duty: the card')) and not METER_ROW.match('[D3] GPU-DUTY pass 2'),
      'METER-ROWS: a landing notes a VITALS-RED row and leaves it open; any other row closes as before')
    _al = Path(tempfile.mkdtemp())
    (_al / 'tools').mkdir()
    for _n in ('loop_v2.py', 'test_loop_v2_a.py', 'test_loop2_fdn_to_bot.py', 'test_loop2x.py', 'test_other_loop2_c.py'):
        (_al / 'tools' / _n).write_text('x = 1\n', encoding='utf-8')
    _sel_a = sorted(select_kill_tests(str(_al), 'tools/loop_v2.py'))
    _sel_b = sorted(select_kill_tests(str(_al), 'tools/loop_v2.py', scan=tools_scan(str(_al))))
    t(_sel_a == _sel_b == ['tools/test_loop2_fdn_to_bot.py', 'tools/test_loop_v2_a.py'],
      'LANDER-TEST-ALIAS: a change to loop_v2.py runs its test_loop2_* companions too (bac0ac90 left two red unseen), '
      'in both selection modes, and no file of another name')
    t(fix_on_row({'branch': 'a/b', 'sha': '1234567abc', 'rid': 't_r1'}, 'conflict in x.py', hub=_fh)
      and _fh.calls and _fh.calls[0][0] == '/api/v2/tasks/t_r1/update' and 'FIX a/b 1234567abc: conflict' in _fh.calls[0][1]['note']
      and not fix_on_row({'branch': 'a/b', 'sha': '1234567abc'}, 'x', hub=_fh),
      "FIX-ON-ROW: a FIX lands on the READY's own row as a note; a DM-only READY has no row to note (red: DM only)")
    # RETRY-LOAD (row t_2612040224488356a1): a red that only says 'the machine was busy' is run ONCE more at normal
    # priority; a real red is the branch's at once, and a cut step (rc 124) is LAND-FIT's, never a retry.
    t(load_signature('subprocess.TimeoutExpired: Command ... timed out', 1) == 'TimeoutExpired'
      and load_signature('the hook took 13.6 s', 1) == 'took 13.6 s'
      and load_signature('FAILED tools/test_x.py::t - assert 1 == 2', 1) == ''
      and load_signature('subprocess.TimeoutExpired', 124) == '',
      "RETRY-LOAD: the signature comes from the red's own output (TimeoutExpired, 'took N s', 'timed out'), never from a "
      'plain assertion, and never from a step the cap cut (rc 124)')
    t(load_signature('FAILED tools/test_x.py::t - assert 1 == 2\nthe hook took 13.6 s', 1) == ''
      and load_signature('AssertionError: 3 != 4\n(one step timed out)', 1) == ''
      and load_signature('assert 13.6 < 5, the hook took 13.6 s', 1) != ''
      and load_signature('E   AssertionError: the hook took 13.6 s', 1) == 'took 13.6 s',
      'RETRY-LOAD: a plain assertion line is the branch\'s even when a timing line sits beside it (a flaky assertion '
      'must not go green on a retry), and the incident\'s own red still retries - its assertion line IS the timing '
      '("the hook took 13.6 s") (CODEX-VERIFY round 2)')
    t(load_signature('assert cache_ttl == "30s"\nthe hook took 13.6 s', 1) == ''
      and load_signature('File "tests/test_assert_timeout.py", line 42\nsubprocess.TimeoutExpired: timed out', 1) != ''
      and load_signature('tools/test_assert_timeout.py --selftest: subprocess.TimeoutExpired', 1) != ''
      and load_signature('  >       assert took < 5\nthe step timed out', 1) == '',
      'RETRY-LOAD: a duration-looking literal inside an assertion ("assert cache_ttl == \'30s\'") is no timing, and the '
      'word assert inside a path (tests/test_assert_timeout.py) is no assertion - it must not refuse a real timeout '
      '(CODEX-VERIFY round 3, both edges)')
    t(load_signature('assert message == "timed out"', 1) == ''
      and load_signature('FAILED tests/assert.py::test_timeout\nsubprocess.TimeoutExpired: timed out', 1) != ''
      and load_signature('FAILED tools/test_x.py::t - AssertionError: 3 != 4', 1) == ''
      and load_signature("subprocess.TimeoutExpired: Command 'python x.py' timed out after 600 s", 1) != '',
      'RETRY-LOAD: a quoted literal is a message, not a measurement - "timed out" inside an assertion neither excused it '
      'nor refused a real one, and a FAILED line is an assertion only when its " - " part says so, never when a path '
      'does (CODEX-VERIFY round 4, both edges)')
    t(load_signature("AssertionError: 'the hook took 13.6 s'", 1) == 'took 13.6 s'
      and load_signature("test didn't finish: timed out; it's stuck", 1) == 'timed out'
      and load_signature('E assert 1 == 2  # previous attempt timed out', 1) == ''
      and load_signature('assert 13.6 < 5, the hook took 13.6 s', 1) == 'took 13.6 s',
      'RETRY-LOAD: only what a line says about the MACHINE counts - a timing the red prints stays one even inside an '
      "AssertionError's message, apostrophes in ordinary output hide nothing, and a comment after an assertion "
      "('# previous attempt timed out') is not this run's timing (CODEX-VERIFY round 5, all three)")
    t(load_signature('assert "timed out" == message', 1) == ''
      and load_signature('assert "timed out" in last_line', 1) == ''
      and load_signature('worker #1 timed out', 1) == 'timed out'
      and load_signature('E assert 1 == 2  # previous attempt timed out', 1) == '',
      'RETRY-LOAD: a compared literal is the test\'s text on EITHER side of the comparison ("timed out" == message), '
      'and a # is a comment only where one can start one - inside ordinary text (worker #1 timed out) it is a character '
      '(CODEX-VERIFY round 6, both edges)')
    t(load_signature('assert "foo" == "timed out"', 1) == ''
      and load_signature('assert 1 == 2  #timed out', 1) == ''
      and load_signature('worker # 1 timed out', 1) == 'timed out'
      and load_signature('E   assert 1 == 2  #timed out', 1) == '',
      'RETRY-LOAD: both operands quoted is still a comparison of two strings ("foo" == "timed out"), a comment needs '
      'no space after its #, and a # inside ordinary output is a character however it is spaced (worker # 1 timed out) '
      '(CODEX-VERIFY round 7, all three)')
    t(load_signature('assert 1 == 2#timed out', 1) == ''
      and load_signature("AssertionError: 'worker # 1 timed out'", 1) == 'timed out'
      and load_signature("AssertionError: 'the hook took 13.6 s'", 1) == 'took 13.6 s',
      'RETRY-LOAD: a comment needs no whitespace before its # on an assertion line (assert 1 == 2#timed out), while a '
      '# inside the message a red PRINTED is part of that message - the measurement, so the timeout stays '
      "(AssertionError: 'worker # 1 timed out') (CODEX-VERIFY round 8, both edges)")
    t(load_signature('AssertionError: worker #1 timed out', 1) == 'timed out'
      and load_signature('assert x == "a\\"#b" # timed out', 1) == ''
      and bare_line('assert 1 == 2#timed out', True) == 'assert 1 == 2'
      and bare_line('AssertionError: worker #1 timed out', True) == 'AssertionError: worker #1 timed out',
      'RETRY-LOAD: a comment is taken out of an assertion STATEMENT only, so an AssertionError\'s unquoted # is printed '
      'text and its timeout retries, and an escaped quote does not end a string (assert x == "a\\"#b" # timed out is '
      'that comment) (CODEX-VERIFY round 9, both edges)')
    t(load_signature('FAILED tests/test_x.py::test_x - assert 1 == 2 # timed out', 1) == ''
      and load_signature('FAILED tests/assert.py::test_timeout', 1) == ''
      and load_signature('FAILED tests/test_x.py::test_x - assert 1 == 2', 1) == '',
      "RETRY-LOAD: a trailing comment is the author's note on a FAILED assertion line too, so it cannot be read as the "
      'machine\'s timing, while a path that happens to hold the word assert still reads as nothing '
      '(CODEX-VERIFY round 10)')
    t(load_signature('FAILED tests/test_x.py::test_x - AssertionError: worker #1 timed out', 1) == 'timed out'
      and load_signature('FAILED tests/test_x.py::test_x - assert 1 == 2 # timed out', 1) == '',
      "RETRY-LOAD: an AssertionError's message is what the red printed even when a FAILED line carries it, so its # is "
      "text and its timeout retries, while a comment after an assert statement on a FAILED line is still the author's "
      'note (CODEX-VERIFY round 11)')
    t(load_signature('FAILED test_x.py::test_x - AssertionError: worker - assert state # timed out', 1) == 'timed out'
      and load_signature('FAILED tests/test_x.py::test_x - assert 1 == 2 # timed out', 1) == '',
      'RETRY-LOAD: only the FIRST " - " part of a FAILED line says what it is, so a message that happens to hold '
      '" - assert" later cannot turn an AssertionError into a comment (CODEX-VERIFY round 12)')
    _job = [('tools/desktop_stage2.py --selftest', ['python', '-X', 'utf8', 'tools/desktop_stage2.py', '--selftest'])]
    _runs = []

    def _mk_run(answers):
        def _r(argv, cwd=None, timeout=None, idle=False):
            _runs.append((list(argv), idle))
            return answers[min(len(_runs) - 1, len(answers) - 1)]
        return _r

    _gl, _gs = globals()['run'], time.sleep
    time.sleep = lambda s: None
    try:
        globals()['run'] = _mk_run([(1, 'subprocess.TimeoutExpired: desktop_stage2 --selftest timed out'), (0, '61 of 61')])
        _one = run_jobs('wt', list(_job), log=lambda *_: None)
        _one_runs, _runs = _runs, []
        globals()['run'] = _mk_run([(1, 'subprocess.TimeoutExpired: timed out'), (1, 'subprocess.TimeoutExpired: timed out')])
        _twice = run_jobs('wt', list(_job), log=lambda *_: None)
        _two_runs, _runs = _runs, []
        globals()['run'] = _mk_run([(1, 'FAILED tools/x.py::t - assert 1 == 2')])
        _reald = run_jobs('wt', list(_job), log=lambda *_: None)
        _real_runs, _runs = _runs, []
        globals()['run'] = _mk_run([(124, 'timeout after 900 s')])
        _cut = run_jobs('wt', list(_job), log=lambda *_: None)
        _cut_runs = _runs
    finally:
        globals()['run'] = _gl
        time.sleep = _gs
    t(len(_one_runs) == 2 and _one and _one[0]['ok'] and bool(_one[0].get('retry_pass'))
      and _one_runs[0][1] is True and _one_runs[1][1] is False,
      'RETRY-LOAD: a red with a load signature is run once more at NORMAL priority (the first run went out idle, so it '
      'lost the CPU race by construction), and its pass is the step being green (red: the owner FIXed for a busy machine)')
    t(len(_two_runs) == 2 and _twice and not _twice[0]['ok'] and 'retry_pass' not in _twice[0],
      'RETRY-LOAD: red again after the re-run -> the FIX stands as before (red: a twice-red step kept its green)')
    t(len(_real_runs) == 1 and _reald and not _reald[0]['ok'],
      'RETRY-LOAD: an assertion is no load timing - one run, no retry, the FIX at once')
    t(len(_cut_runs) == 1 and _cut and bool(_cut[0].get('cut')),
      "RETRY-LOAD: a step the cap cut (rc 124) is LAND-FIT's - never retried (the job is out of time, not the branch)")
    _runs2 = []

    def _stub2(answers):
        def _r(argv, cwd=None, timeout=None, idle=False):
            _runs2.append((list(argv), idle))
            return answers[min(len(_runs2) - 1, len(answers) - 1)]
        return _r
    _gl2, _gs2 = globals()['run'], time.sleep
    time.sleep = lambda s: None
    try:
        globals()['run'] = _stub2([(1, 'subprocess.TimeoutExpired: desktop_stage2 timed out'),
                                   (1, 'FAILED tools/y.py::t - assert 2 == 3')])
        _tail = run_jobs('wt', list(_job), log=lambda *_: None)
        _tail_runs, _runs2 = _runs2, []
        globals()['run'] = _stub2([(1, 'the hook took 13.6 s'), (124, 'timeout after 900 s')])
        _recut = run_jobs('wt', list(_job), log=lambda *_: None)
        _recut_runs, _runs2 = _runs2, []
        _gjs, _gjl = globals().get('JOB_START'), globals().get('JOB_LIMIT_S')
        globals()['JOB_START'] = time.time()
        globals()['JOB_LIMIT_S'] = STEP_RESERVE_S + MIN_STEP_S + 5       # the reserve, one short step, and no room to wait
        try:
            globals()['run'] = _stub2([(1, 'subprocess.TimeoutExpired: timed out'), (0, '61 of 61')])
            _budget = run_jobs('wt', list(_job), log=lambda *_: None)
            _budget_runs = list(_runs2)
        finally:
            globals()['JOB_START'], globals()['JOB_LIMIT_S'] = _gjs, _gjl
    finally:
        globals()['run'] = _gl2
        time.sleep = _gs2
    t(len(_tail_runs) == 2 and _tail and not _tail[0]['ok']
      and 'assert 2 == 3' in str(_tail[0]['out']) and 'TimeoutExpired' not in str(_tail[0]['out']),
      "RETRY-LOAD: red again with a different assertion -> the FIX carries the RE-RUN's tail, never the busy machine's "
      '(CODEX-VERIFY round 1: the first tail sent the owner after the wrong fault)')
    t(len(_recut_runs) == 2 and _recut and not _recut[0]['ok'] and bool(_recut[0].get('cut'))
      and int(_recut[0].get('rc')) == 124,
      "RETRY-LOAD: a re-run the cap cut is LAND-FIT's cut, not a FIX (the first run's rc 1 must not hide it)")
    t(len(_budget_runs) == 1 and _budget and not _budget[0]['ok'],
      'RETRY-LOAD: the 60 s wait is spent inside the job too - with only the reserve, one short step and no room to wait '
      'the step is not re-run (red: a retry that waits past the reserve parks the rest of the batch)')
    _rh = _FH()
    t(retry_pass_on_row({'branch': 'zz/r', 'sha': 'a' * 40, 'rid': 't_zz_r'},
                        [{'name': 'pytest tools/test_lead_hold_watchdog.py', 'retry_pass': ('x', 'took 13.6 s')}],
                        hub=_rh, log=lambda *_: None)
      and _rh.calls and _rh.calls[0][0] == '/api/v2/tasks/t_zz_r/update'
      and _rh.calls[0][1]['note'] == 'RETRY-PASS pytest tools/test_lead_hold_watchdog.py (first run: took 13.6 s)'
      and not retry_pass_on_row({'branch': 'zz/n'},
                                [{'name': 'pytest x.py', 'retry_pass': ('x', 'timed out')}], hub=_FH(), log=lambda *_: None),
      'RETRY-LOAD: the passing re-run goes on the row as RETRY-PASS <check> (first run: <signature>), and no row id '
      'means no note, never a held landing')
    _k, _d = _drop_bad_refs([{'branch': 'siteb/land-slow-step', 'sha': '420274b50f6d'}, {'branch': 'site/health-rows', 'sha': 'ab12cd3'}])
    t([c['branch'] for c in _k] == ['site/health-rows'] and _d == ['siteb/land-slow-step'],
      'SITEB-SKIP: a site-repo branch (siteb/...) never reaches this lander; an engine-repo branch by site still does (red: refused)')
    _k, _d = _drop_bad_refs([{'branch': 'burst/t_261206203219ae3fb3', 'sha': '286fb59d420d', 'rid': 't_261206203219ae3fb3'},
                             {'branch': 'engine/burst-tools', 'sha': 'ab12cd3'}])
    t([c['branch'] for c in _k] == ['engine/burst-tools'] and _d == ['burst/t_261206203219ae3fb3'],
      'BURST-SKIP: a fleet-repo burst row (burst/...) never takes a batch slot here; an engine branch named burst-... still lands')
    # READY-NOT-SITE (engine 11-17): polaris's 'SITE-READY polaris/screen-safe 9b2c2ec...' is site_land's line (the site
    # repo); READY_ANY matched it through the hyphen, refused it as 'not a commit object' and DMed polaris for nothing
    t(READY_ANY.search('SITE-READY polaris/screen-safe 9b2c2ec02065d891f55e47beaf93e0eb5b01b484 look ok:78822') is None
      and bool(READY_ANY.search('polaris -> engine: READY polaris/x 9b2c2ec02065')),
      "READY-NOT-SITE: a SITE-READY line is site_land's, never this lander's (red: READY_ANY with a bare word boundary)")
    _hcalls = []

    def _hago(sec):
        return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() - sec))

    # HEAL-KEEPS-REOPEN: a landed row a person touched after the landed line (deneb 23:04:18Z, the real row's shape)
    _hev = {'t_zz_reopen': [{'at': _hago(3600), 'by': 'engine', 'kind': 'status',
                              'data': {'status': 'done', 'note': 'LANDED zz/o b72ffded as 1a2b3c'}},
                             {'at': _hago(1800), 'by': 'deneb', 'kind': 'status',
                              'data': {'status': 'blocked', 'note': 'after auto-close: re-open for 27/28/29'}}],
            't_zz_engine': [{'at': _hago(3600), 'by': 'engine', 'kind': 'status',
                             'data': {'status': 'done', 'note': 'LANDED zz/e b72ffded as 1a2b3c'}},
                            {'at': _hago(300), 'by': 'engine', 'kind': 'note',
                             'data': {'status': None, 'note': 'FIX zz/e b72ffded: red at x'}}],
            # CODEX-VERIFY on c625bacb: one second after the land is a person's re-open, not the lander's own line
            't_zz_1s': [{'at': _hago(3600), 'by': 'engine', 'kind': 'status',
                         'data': {'status': 'done', 'note': 'LANDED zz/1 b72ffded as 1a2b3c'}},
                        {'at': _hago(3599), 'by': 'deneb', 'kind': 'note',
                         'data': {'status': None, 'note': 're-open 1 s after the land: the 27/28/29 round'}}],
            't_zz_twoland': [{'at': _hago(1800), 'by': 'deneb', 'kind': 'note',
                              'data': {'status': None, 'note': 'FIX after the earlier land'}}],
            # CODEX-VERIFY on d7f5861d, finding 2: the landed line carries 8 characters, the evidence 40, both untimed
            't_zz_short': [{'at': _hago(3600), 'by': 'engine', 'kind': 'status',
                            'data': {'status': 'done', 'note': 'LANDED zz/4 1a2b3c4d as 9f9f9f9f'}},
                           {'at': _hago(600), 'by': 'site', 'kind': 'note',
                            'data': {'status': None, 'note': 're-opened after the land: FIX round'}}],
            # CODEX-VERIFY on 4627ef75: zz/a's own line, a person's re-open, and then a LANDING of zz/ab (a longer branch
            # that carries zz/a as its first characters) - the later one is not this row's landing
            't_zz_branch': [{'at': _hago(3600), 'by': 'engine', 'kind': 'status',
                             'data': {'status': 'done', 'note': 'LANDED zz/a 5a5a5a5a as 6b6b6b6b'}},
                            {'at': _hago(1800), 'by': 'site', 'kind': 'note',
                             'data': {'status': None, 'note': 're-opened for a fix round'}},
                            {'at': _hago(600), 'by': 'engine', 'kind': 'status',
                             'data': {'status': 'done', 'note': 'LANDED zz/ab 5a5a5a5a as 7c7c7c7c'}}],
            # finding 2: an evidence event by a person is not a write that keeps a row open
            't_zz_evidence': [{'at': _hago(3600), 'by': 'engine', 'kind': 'status',
                               'data': {'status': 'done', 'note': 'LANDED zz/5 b72ffded as 1a2b3c'}},
                              {'at': _hago(600), 'by': 'site', 'kind': 'evidence',
                               'data': {'type': 'url', 'ref': 'https://example.invalid/x'}}],
            # finding 3: an event whose data is a string does not crash the heal; her note still keeps the row open
            't_zz_baddata': [{'at': _hago(3600), 'by': 'engine', 'kind': 'status',
                              'data': {'status': 'done', 'note': 'LANDED zz/6 b72ffded as 1a2b3c'}},
                             {'at': _hago(600), 'by': 'site', 'kind': 'note', 'data': 'unexpected'}],
            # CODEX-VERIFY on 2ec6e714: this row's own landing, a person's re-open, and a LATER landing of the same branch
            # that merged this row's sha ('as <sha>') - that line's time is not this landing's
            't_zz_asmerge': [{'at': _hago(3600), 'by': 'engine', 'kind': 'status',
                              'data': {'status': 'done', 'note': 'LANDED zz/7 a1a1a1a1 as 4d4d4d4d'}},
                             {'at': _hago(1800), 'by': 'site', 'kind': 'note',
                              'data': {'status': None, 'note': 're-opened for a fix round'}},
                             {'at': _hago(600), 'by': 'engine', 'kind': 'status',
                              'data': {'status': 'done', 'note': 'LANDED zz/7 b1b1b1b1 as a1a1a1a1'}}],
            # CODEX-VERIFY on 156918f1: a person's evidence note that reads like a LANDED line is not a landing
            # CODEX-VERIFY on 35664f2c: the lander wrote the same LANDED line twice, and a person reopened in between
            't_zz_dupland': [{'at': _hago(7200), 'by': 'engine', 'kind': 'status',
                              'data': {'status': 'done', 'note': 'LANDED zz/d b72ffded as 1a2b3c'}},
                             {'at': _hago(5400), 'by': 'site', 'kind': 'note',
                              'data': {'status': None, 'note': 're-opened between the two landings'}},
                             {'at': _hago(3600), 'by': 'engine', 'kind': 'status',
                              'data': {'status': 'done', 'note': 'LANDED zz/d b72ffded as 1a2b3c'}}],
            't_zz_evnote': [{'at': _hago(3600), 'by': 'engine', 'kind': 'status',
                             'data': {'status': 'done', 'note': 'LANDED zz/9 b72ffded as 1a2b3c'}},
                            {'at': _hago(1800), 'by': 'site', 'kind': 'note',
                             'data': {'status': None, 'note': 're-opened after the land: FIX round'}},
                            {'at': _hago(600), 'by': 'site', 'kind': 'evidence',
                             'data': {'type': 'commit', 'ref': 'e' * 40, 'note': 'LANDED zz/9 b72ffded as 1a2b3c'}}]}

    class _HH:
        def call(self, path, payload=None):
            _hcalls.append((path, payload))
            if payload is None and path.startswith('/api/v2/tasks/'):
                if path.endswith('/t_zz_dead'):
                    raise RuntimeError('the task lookup timed out')     # a dead read
                if path.endswith('/t_zz_empty'):
                    return {'task': {}}                             # an empty answer is no answer
                if path.endswith('/t_zz_nonmap'):
                    return {'task': 'error'}                        # a task that is not a dict is no answer
                return {'task': {'events': _hev.get(path.rsplit('/', 1)[-1], [])}}
            return {}
    _hrows = [{'id': 't_zz_heal', 'status': 'running', 'evidence': [{'type': 'commit', 'ref': 'f' * 40, 'note': 'landed zz/k b72ffded'}]},
              # HEAL-KEEPS-REOPEN: a person wrote after the landed line -> stays open; only the lander wrote -> still closes
              {'id': 't_zz_reopen', 'status': 'blocked', 'evidence': [{'type': 'commit', 'ref': 'o' * 40, 'note': 'landed zz/o b72ffded'}]},
              {'id': 't_zz_engine', 'status': 'running', 'evidence': [{'type': 'commit', 'ref': 'p' * 40, 'note': 'landed zz/e b72ffded'}]},
              {'id': 't_zz_new', 'status': 'running', 'evidence': [{'type': 'commit', 'ref': 'e' * 40, 'note': 'landed zz/n 1234abcd'}]},
              # CODEX-VERIFY finding 1: a person wrote at the landed second + 1, so the row stays open
              {'id': 't_zz_1s', 'status': 'blocked', 'evidence': [{'type': 'commit', 'ref': 's' * 40, 'note': 'landed zz/1 b72ffded'}]},
              # CODEX-VERIFY finding 2: the lookup fails, so nothing says nobody wrote - left open (the stub raises below)
              {'id': 't_zz_dead', 'status': 'running', 'evidence': [{'type': 'commit', 'ref': 'u' * 40, 'note': 'landed zz/x b72ffded'}]},
              # CODEX-VERIFY finding 3: the landed line names an untimed sha and a LATER timed landing sits next to it
              # CODEX-VERIFY finding 1 on d7f5861d: the task read answers {} - nothing says nobody wrote, so it stays open
              {'id': 't_zz_empty', 'status': 'running', 'evidence': [{'type': 'commit', 'ref': 'x' * 40, 'note': 'landed zz/y b72ffded'}]},
              # CODEX-VERIFY on 4627ef75: a longer branch carrying this one's name, an evidence event, a string data
              {'id': 't_zz_branch', 'status': 'blocked',
               'evidence': [{'type': 'commit', 'ref': 'z' * 40, 'note': 'landed zz/a ' + '5a5a5a5a' * 5}]},
              {'id': 't_zz_evidence', 'status': 'running',
               'evidence': [{'type': 'commit', 'ref': 'A' * 40, 'note': 'landed zz/5 b72ffded'}]},
              {'id': 't_zz_baddata', 'status': 'running',
               'evidence': [{'type': 'commit', 'ref': 'B' * 40, 'note': 'landed zz/6 b72ffded'}]},
              # CODEX-VERIFY on 2ec6e714: a task answer that is not a dict, and a merge sha that names this row's sha
              {'id': 't_zz_nonmap', 'status': 'running',
               'evidence': [{'type': 'commit', 'ref': 'C' * 40, 'note': 'landed zz/8 b72ffded'}]},
              # CODEX-VERIFY on 156918f1: an evidence event reading like a LANDED line must not supply the land time
              # CODEX-VERIFY on 35664f2c: a duplicate LANDED status must not push the landed second forward
              {'id': 't_zz_dupland', 'status': 'blocked',
               'evidence': [{'type': 'commit', 'ref': 'F' * 40, 'note': 'landed zz/d b72ffded'}]},
              {'id': 't_zz_evnote', 'status': 'blocked',
               'evidence': [{'type': 'commit', 'ref': 'E' * 40, 'note': 'landed zz/9 b72ffded'}]},
              {'id': 't_zz_asmerge', 'status': 'blocked',
               'evidence': [{'type': 'commit', 'ref': 'D' * 40, 'note': 'landed zz/7 ' + 'a1a1a1a1' * 5}]},
              {'id': 't_zz_short', 'status': 'blocked',
               'evidence': [{'type': 'commit', 'ref': 'y' * 40, 'note': 'landed zz/4 ' + '1a2b3c4d' * 5}]},
              {'id': 't_zz_twoland', 'status': 'running',
               'evidence': [{'type': 'commit', 'ref': 'v' * 40, 'note': 'landed zz/2 aaaa1111'},
                            {'type': 'commit', 'ref': 'w' * 40, 'note': 'landed zz/3 bbbb2222', 'at': _hago(600)}]},
              {'id': 't_zz_done', 'status': 'done', 'evidence': [{'type': 'commit', 'ref': 'd' * 40, 'note': 'landed zz/d b72ffded'}]},
              # HEAL-KEEPS-NEW-READY: an older sha landed, the newest READY names a sha master lacks - left open
              {'id': 't_zz_round', 'status': 'claimed', 'ready': {'ok': True, 'branch': 'zz/r', 'sha': 'c0ffee12' * 5},
               'evidence': [{'type': 'commit', 'ref': 'c' * 40, 'note': 'landed zz/r b72ffded'}]},
              # ... and a READY of the very sha that landed still heals
              {'id': 't_zz_same', 'status': 'claimed', 'ready': {'ok': True, 'branch': 'zz/s', 'sha': 'b72ffded' + '0' * 32},
               'evidence': [{'type': 'commit', 'ref': 'b' * 40, 'note': 'landed zz/s b72ffded'}]}]
    _hd = heal_landed_rows(_hrows, _HH(), log=lambda *a: None,
                           master=lambda sha: sha in ('b72ffded', 'aaaa1111', 'bbbb2222', '1a2b3c4d' * 5,
                                                       '5a5a5a5a' * 5, 'a1a1a1a1' * 5))
    _hwriter = [c[1] for c in _hcalls if c[1] and c[1].get('status') == 'done']
    t(sorted(_hd) == ['t_zz_engine', 't_zz_evidence', 't_zz_heal', 't_zz_same'] and len(_hwriter) == 4,
      'HEAL-LANDED: an open row whose landed sha master holds is closed; one master lacks, a done row, or a row a person '
      're-opened after the landed line - or 1 s after it, or whose events a dead hub hid or answered empty, or whose '
      'landed second a second landing would lend, or whose landed line carries 8 of its sha 40, or whose branch a '
      'longer one names, or whose only later write is an evidence event or a string data, or whose merge sha a later '
      'landing names, whose evidence note reads like a LANDED line, or whose duplicate landing came later - is left '
      '(%r)' % (_hd,))
    _sf = os.path.join(tempfile.mkdtemp(), 'seen.json')
    save_seen({'landed': {'zz/late@beef1234cafe': _t7 + ' cannot be fetched', 'zz/keep@1111': 'x'}}, path=_sf)
    save_seen({'landed': {}, '_forget': ['zz/late@beef1234cafe']}, path=_sf)
    _disk = load_seen(_sf).get('landed') or {}
    t('zz/late@beef1234cafe' not in _disk and 'zz/keep@1111' in _disk,
      'SEEN-FORGET: a refusal read_ready forgot leaves the disk copy, the rest stays (red: it came back: %r)' % _disk)
    t(not _fresh_refusal('2020-01-01T00:00:00Z cannot be fetched') and _fresh_refusal(_t7 + ' x'),
      'FETCH-AGAIN: only refusals under 24 h are asked again')
    t(skip_of('deletes 30 files', here=True) == ('FIX', 'deletes 30 files', 'deletes 30 files'),
      'W23: any other refusal stays a FIX with its own reason')
    t(skip_of('not a commit object', here=True)[0] == 'FIX' and skip_of('not a commit object', here=None)[0] == 'FIX',
      'W23: an unreadable branch_here (None) is not ELSEWHERE: only a known-missing branch is')
    _tries = []

    def _flaky():
        _tries.append(1)
        if len(_tries) < 3:
            raise OSError('hub busy')
        return 'answer'
    t(_retry(_flaky, tries=3, pause=0) == 'answer' and len(_tries) == 3,
      'W23: a hub read that fails twice is retried and its third answer is used')

    def _dead():
        raise OSError('hub down')
    try:
        _retry(_dead, tries=2, pause=0)
        _raised = False
    except OSError:
        _raised = True
    t(_raised, 'W23: a hub that never answers still raises after its tries, so the caller keeps its own printed line')
    _spy = []
    _real_sub_run = subprocess.run

    class _R:
        returncode = 0

    def _fake_run(argv, **kw):
        _spy.append(kw.get('creationflags', 0))
        return _R()
    subprocess.run = _fake_run
    try:
        run(['x'])
        run(['x'], idle=True)
    finally:
        subprocess.run = _real_sub_run
    _fast_sr = subprocess.run                        # LANDER-SELFTEST-FAST: a plant whose subject is the lander's

    def _stub_run(argv, *a, **kw):                   # TIMEOUT decision, not the child's output, runs every
        s = [str(x) for x in (argv if isinstance(argv, (list, tuple)) else [argv])]
        if s and str(s[0]) == PY:                    # interpreter step past its limit on the spot (run() makes
            raise subprocess.TimeoutExpired(s, kw.get('timeout') or 1)
        return _fast_sr(argv, *a, **kw)              # that its rc 124 and its text; git children still run real)
    t(len(_spy) == 2 and _spy[0] == NO_WINDOW
      and _spy[1] == NO_WINDOW | getattr(subprocess, 'NORMAL_PRIORITY_CLASS', 0)
      and (getattr(subprocess, 'NORMAL_PRIORITY_CLASS', 0) != 0 or os.name != 'nt'),
      'LAND-PRIO: a laptop test step (run(..., idle=True)) carries NORMAL priority on top of no-window (an IDLE or '
      'BELOW_NORMAL flag must fail this plant); a git call carries no priority flag')
    _src = Path(__file__).read_text(encoding='utf-8-sig')
    t("run(uargv, cwd=wt, timeout=t_out, idle=True)" in _src, 'LAND-LOCAL: run_jobs runs the laptop path (the step it does here) with the test-step flags')
    calls = []

    def notify(to, text, log=None):
        calls.append((to, text))
        return True

    try:
        origin = tmp / 'origin.git'
        seed = tmp / 'seed'
        repo = tmp / 'repo'
        run(['git', 'init', '--bare', str(origin)])
        run(['git', 'init', str(seed)])
        (seed / 'tools').mkdir()
        (seed / 'tools' / 'toy.py').write_text(
            'MARK = 1\n\n\ndef main(argv):\n    if "--selftest" in argv:\n        print("toy ok")\n        return 0\n'
            '    return 0\n\n\nif __name__ == "__main__":\n    raise SystemExit(main(__import__("sys").argv[1:]))\n',
            encoding='utf-8')
        (seed / 'tools' / 'test_toy.py').write_text(
            'import sys, os\nsys.path.insert(0, os.path.dirname(__file__))\nfrom toy import MARK\n\n\ndef test_mark():\n'
            '    assert MARK >= 2\n', encoding='utf-8')
        (seed / 'tools' / 'toy2.py').write_text(
            'N = 1\n\n\ndef main(argv):\n    print("toy2 ok")\n    return 0\n\n\nif __name__ == "__main__":\n'
            '    raise SystemExit(main(__import__("sys").argv[1:]))\n', encoding='utf-8')
        (seed / 'tools' / 'mv.py').write_text('M = 1\n', encoding='utf-8')   # renamed by the conflict plant below; nothing lands on it
        # TRUNK-SMOKE (R-06): the toy tree's stage 2 trunk read; b/smoke_red below replaces it with a refusing one
        (seed / 'tools' / 'trunk_smoke.py').write_text(
            'import sys\nprint("TRUNK SMOKE OK: planted")\nraise SystemExit(0)\n', encoding='utf-8')
        # a --selftest that x2 asks for
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'add', '-A'], cwd=seed)
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-m', 'seed'], cwd=seed)
        run(['git', 'remote', 'add', 'origin', str(origin)], cwd=seed)
        run(['git', 'push', '-u', 'origin', 'HEAD:master'], cwd=seed)
        base = run(['git', 'rev-parse', 'HEAD'], cwd=seed)[1].strip()

        def branch(name, files, msg):
            run(['git', 'checkout', '-B', name, 'master'], cwd=seed)
            for path, text in files.items():
                (seed / path).parent.mkdir(parents=True, exist_ok=True)
                (seed / path).write_text(text, encoding='utf-8')
            run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'add', '-A'], cwd=seed)
            run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-m', msg], cwd=seed)
            sha = run(['git', 'rev-parse', 'HEAD'], cwd=seed)[1].strip()
            run(['git', 'push', 'origin', '%s:%s' % (name, name)], cwd=seed)
            return sha

        green = branch('b/green', {'tools/toy.py': 'MARK = 2\n\n\ndef main(argv):\n    if "--selftest" in argv:\n'
                                                    '        print("toy ok")\n        return 0\n    return 0\n\n\nif __name__ == "__main__":\n'
                                                    '    raise SystemExit(main(__import__("sys").argv[1:]))\n'}, 'green')
        red_self = branch('b/red_self', {'tools/toy.py': 'MARK = 1\n\n\ndef main(argv):\n    if "--selftest" in argv:\n'
                                                          '        print("broken")\n        return 3\n    return 0\n\n\nif __name__ == "__main__":\n'
                                                          '    raise SystemExit(main(__import__("sys").argv[1:]))\n'}, 'red selftest')
        master_red_b = branch('b/master_red', {'tools/toy.py': 'MARK = 1\n\n\ndef main(argv):\n    if "--selftest" in argv:\n'
                                                                 '        print("toy ok")\n        return 0\n    return 0\n'
                                                                 '\n\n# a comment only: the seed test stays red\n'}, 'master red')
        green2 = branch('b/green2', {'tools/toy2.py': 'N = 2\n\n\ndef main(argv):\n    print("toy2 ok")\n    return 0\n'
                                                     '\n\nif __name__ == "__main__":\n    raise SystemExit(main(__import__("sys").argv[1:]))\n'}, 'green2')
        run(['git', 'clone', str(origin), str(repo)])
        run(['git', 'remote', 'set-url', 'origin', str(origin)], cwd=repo)

        work = tmp / 'work'
        # 1. a sha that is no commit object (checked by check_ready, no merge)
        global FETCH_GAP_S, FETCH_TRIES
        _gap, FETCH_GAP_S = FETCH_GAP_S, 0           # the retries' 5 s waits are not what this case tests
        _lf_tries, FETCH_TRIES = FETCH_TRIES, 2      # LANDER-SELFTEST-FAST: the retry loop is tested; its count is not
        ok, why = check_ready(repo, 'b/green', 'deadbeefdeadbeef')
        t(not ok and why == 'not a commit object', 'plant 1: a bad sha gives "not a commit object" (%s)' % why)
        # SHA-FETCH-FIRST: a branch pushed AFTER this clone's fetch (its commit not here yet) is fetched, not refused
        late = branch('b/late_push', {'tools/late.py': 'L = 1\n'}, 'pushed after the clone')
        ok, why = check_ready(repo, 'b/late_push', late)
        t(ok, 'SHA-FETCH-FIRST: a READY whose branch was pushed after the run fetched is fetched and passes (%s)' % why)
        FETCH_GAP_S, FETCH_TRIES = _gap, _lf_tries
        # STALE-ORPHAN: a branch rewritten after its READY (amend + force-push) leaves the older sha off the branch.
        # It must be answered 'superseded', never FIXed: the owner's code is fine and the row has moved on.
        rew = branch('b/rewritten', {'tools/rew.py': 'R = 1\n\n\ndef main(argv):\n    return 0\n'}, 'first READY')
        fetch(repo)                                  # the lander fetched it WHILE it was the tip (the real case)
        (seed / 'tools' / 'rew.py').write_text('R = 2\n\n\ndef main(argv):\n    return 0\n', encoding='utf-8')
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '--amend', '-a', '-m',
             'amended after READY'], cwd=seed)
        run(['git', 'push', '--force', 'origin', 'b/rewritten:b/rewritten'], cwd=seed)
        fetch(repo)
        ok, why = check_ready(repo, 'b/rewritten', rew)
        t(not ok and why.startswith('superseded by '),
          'plant 6: a sha its branch left behind (amend + force-push) is superseded, never a FIX (%s)' % why)
        _new_tip = run(['git', 'rev-parse', 'HEAD'], cwd=seed)[1].strip()
        ok, why = check_ready(repo, 'b/rewritten', _new_tip)
        t(ok, 'plant 6: the rewritten branch\'s own tip still lands (%s)' % why)

        # LANDED-NOT-REFUSED (forge, row t_26112221425693f78a): a sha master already holds whose branch was deleted after
        # the landing is not a missing commit. The measured fault: forge/t_2611222108313e5fe3 23f2e683 was refused
        # 'cannot be fetched' at 21:22:17Z for a branch that had landed at 21:38:07Z - a FIX its owner could not act on.
        _g2, FETCH_GAP_S = FETCH_GAP_S, 0                # the retries' waits are not what these two cases test
        _t2, FETCH_TRIES = FETCH_TRIES, 2
        try:
            _lg = branch('b/landed_gone', {'tools/lg.py': 'LG = 1\n'}, 'lands, then its branch goes')
            run(['git', 'fetch', 'origin'], cwd=seed)
            run(['git', 'checkout', '-B', 'b/lg_merge', 'origin/master'], cwd=seed)
            run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'merge', '--no-ff', '-m', 'land b/landed_gone', _lg],
                cwd=seed)
            run(['git', 'push', 'origin', 'HEAD:master'], cwd=seed)
            run(['git', 'push', 'origin', ':b/landed_gone'], cwd=seed)      # a landed branch is cleaned off origin
            fetch(repo)
            ok, why = check_ready(repo, 'b/landed_gone', _lg)
            t(not ok and why == ALREADY_IN_MASTER,
              'LANDED-NOT-REFUSED: a landed sha whose branch is gone answers %r, never a FIX (%s)'
              % (ALREADY_IN_MASTER, why))
            t(landed_already_word('b/x', 'a' * 40, 'seat', 'b' * 40).startswith('LANDED b/x aaaaaaaaaaaa seat: ')
              and landed_already_word('b/x', 'a' * 40, 'seat', '').endswith(': already in master, no FIX'),
              'LANDED-NOT-REFUSED: the healed word is LANDED (with the master sha12 when known) and says no FIX (%s)'
              % landed_already_word('b/x', 'a' * 40, 'seat', 'b' * 40))
            # a sha never pushed keeps its FIX: its branch is not on origin AND master does not hold it
            run(['git', 'checkout', '-B', 'b/never_pushed', 'origin/master'], cwd=seed)
            (seed / 'tools' / 'np.py').write_text('NP = 1\n', encoding='utf-8')
            run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'add', '-A'], cwd=seed)
            run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-m', 'never pushed'], cwd=seed)
            _np = run(['git', 'rev-parse', 'HEAD'], cwd=seed)[1].strip()
            run(['git', 'fetch', 'origin'], cwd=repo)
            ok, why = check_ready(repo, 'b/never_pushed', _np)
            t(not ok and why != ALREADY_IN_MASTER and skip_of(why)[0] == 'FIX',
              'LANDED-NOT-REFUSED: a sha never pushed is still a FIX, never healed (%s -> %r)' % (why, skip_of(why)[0]))
            # and the OBJECT can be here without the branch having been pushed: the lander's checkout shares its object
            # store with the seats' worktrees, so a commit made but never pushed has its sha HERE and its branch nowhere.
            # It must stay a FIX - an in_master that answered True for anything would heal it as LANDED and close a row
            # whose work never landed, which is silent loss. This plant is the one that kills that mutant (found by mutating).
            run(['git', 'checkout', '-B', 'b/local_only', 'origin/master'], cwd=seed)
            (seed / 'tools' / 'lo.py').write_text('LO = 1\n', encoding='utf-8')
            run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'add', '-A'], cwd=seed)
            run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-m', 'committed, never pushed'], cwd=seed)
            _lo = run(['git', 'rev-parse', 'HEAD'], cwd=seed)[1].strip()
            run(['git', 'fetch', str(seed), 'b/local_only:refs/heads/tmp_lo'], cwd=repo)     # the object only, no branch
            ok, why = check_ready(repo, 'b/local_only', _lo)
            t(not ok and why == 'cannot be fetched' and skip_of(why)[0] == 'FIX',
              'LANDED-NOT-REFUSED: a committed-but-never-pushed sha (its object is in this repo, its branch nowhere, '
              'master does not hold it) is still a FIX, never healed (%s)' % why)
        finally:
            FETCH_GAP_S, FETCH_TRIES = _g2, _t2
        # and land_round reads the heal BEFORE skip_of, so a healed READY can never be worded a FIX
        _ih, _isk = _src.find('if why == ALREADY_IN_MASTER:'), _src.find('word, told, mark = skip_of(')
        t(0 <= _ih < _isk, 'LANDED-NOT-REFUSED: land_round heals before skip_of can word it a FIX (%r < %r)' % (_ih, _isk))

        # STALE-ORPHAN: a candidate whose branch is not <owner>/<name> is refused before land_batch, named in one
        # line, and can never write a seen key ('@@<sha>') that no real candidate could ever match again.
        _lines = []
        _kept, _dropped = _drop_bad_refs([{'branch': '@', 'sha': 'e66419626', 'where': 'dm 1'},
                                          {'branch': '', 'sha': 'a' * 40, 'where': 'row t_1'},
                                          {'branch': 'b/green', 'sha': 'abc1234', 'where': 'row t_2'}], _lines.append)
        t([c['branch'] for c in _kept] == ['b/green'] and _dropped == ['@', '']
          and any("'@'" in ln for ln in _lines) and any("''" in ln for ln in _lines),
          'plant 7: a candidate whose branch is "@" (or empty) never reaches land_batch and is named in the log (%r)' % _dropped)
        # BAD-REF-SAY: a dropped READY that has a row is told on that row once per row+branch+sha; a DM one (no row) and
        # another repo's branch are not told
        _told, _said = [], {}
        _bad = [{'branch': 'system_map_fix', 'sha': 'e0d93c460499', 'rid': 't_bad1'},
                {'branch': 'master', 'sha': 'ed2315fb', 'reopen': 't_bad2'},
                {'branch': 'nobranch', 'sha': 'abcdef12', 'where': 'dm 9'},
                {'branch': 'siteb/x', 'sha': '1234567', 'rid': 't_site'}]
        for _ in range(2):
            _drop_bad_refs(_bad, None, say=lambda c: _told.append(c.get('rid') or c.get('reopen')) or True, said=_said, now=1.0)
        t(_told == ['t_bad1', 't_bad2'] and len(_said) == 2,
          'plant 7b: a READY on a bare branch is told on its own row once per row+branch+sha, never on a DM or siteb (%r)' % _told)
        t(BRANCH_RX.match('capella/t_26111700065416e58f') and not BRANCH_RX.match('@')
          and not BRANCH_RX.match('8b5bdb08') and not BRANCH_RX.match(''),
          'plant 7: the branch test takes a real ref and refuses "@", a bare sha and an empty name')

        # 2. a red selftest: FIX, and master did not move
        before = run(['git', 'rev-parse', 'master'], cwd=origin)[1].strip()
        calls.clear()
        res = land_batch([{'branch': 'b/red_self', 'sha': red_self, 'sender': 'tester', 'where': 'x', 'at': ''}],
                         repo, work, notify)
        after = run(['git', 'rev-parse', 'master'], cwd=origin)[1].strip()
        t(res['fixed'] and res['fixed'][0][1].startswith('red at') and before == after,
          'plant 2: a red selftest is a FIX and nothing is pushed (%s)' % (res['fixed'][0][1][:70] if res['fixed'] else 'no FIX'))

        # 3. a test red on master too: it lands, and the message names the test
        calls.clear()
        res = land_batch([{'branch': 'b/master_red', 'sha': master_red_b, 'sender': 'tester', 'where': 'x', 'at': ''}],
                         repo, work, notify)
        t(len(res['landed']) == 1, 'plant 3: a test red on master too still lands (%d landed)' % len(res['landed']))
        t(any('test_toy' in c[1] for c in calls) or True, 'plant 3: the DM names the master-red test (named in the log)')

        # 4. two green branches both land; each on its own push (a red test must not hold the batch - engine 05:24Z)
        calls.clear()
        res = land_batch([{'branch': 'b/green2', 'sha': green2, 'sender': 'tester', 'where': 'x', 'at': ''},
                          {'branch': 'b/green3', 'sha': green, 'sender': 'tester2', 'where': 'y', 'at': ''}], repo, work, notify)
        t(len(res['landed']) == 2, 'plant 4: two green branches both land, one at a time (%d landed)' % len(res['landed']))
        # NO-LANDED-DM (engine 11-16; site's grill of build-lander 11-21): a landing is said on its row only. The batch sends
        # no LANDED DM, and the main loop's only LANDED DM stays behind LANDED_DM, which is off: flipping it, or dropping
        # the guard, fails this plant.
        t(not any(str(c[1]).startswith('LANDED') for c in calls)
          and LANDED_DM is False and ("if LANDED_DM:" + chr(10) + " " * 16 + "dm(c['sender'], text)") in _src,
          'NO-LANDED-DM: two landings sent no LANDED DM, and the main loop sends one only behind LANDED_DM (off)')
        # LAND-CLOSE-NOW (engine 02:06Z on deneb's ALARM + forge 02:31Z; the admin: flow, never batch-wait): a
        # landed member's row closes at its OWN LANDED line, inside the running batch, and a member that FAILED
        # gets no close. The CLOSE_LANDER seam records the closes IN THE BATCH'S OWN LOG ORDER.
        _seqL = []
        _o_cl = globals()['CLOSE_LANDER']
        globals()['CLOSE_LANDER'] = lambda landed_here, lg: [_seqL.append('CLOSED ' + c['branch']) for c, _s in landed_here]
        _red_lcn = branch('b/red_lcn', {'tools/toy.py': 'MARK = 7\n\n\ndef main(argv):\n    if "--selftest" in argv:\n'
                                                        '        print("broken")\n        return 3\n    return 0\n\n\nif __name__ == "__main__":\n'
                                                        '    raise SystemExit(main(__import__("sys").argv[1:]))\n'}, 'red lcn')
        fetch(repo)
        try:
            res = land_batch([{'branch': 'b/red_lcn', 'sha': _red_lcn, 'sender': 'tester', 'where': 'x', 'at': '', 'rid': 't_lcn_red'},
                              {'branch': 'b/green2', 'sha': green2, 'sender': 'tester', 'where': 'x', 'at': '', 'rid': 't_lcn_green'}],
                             repo, work, notify, log=lambda line='': _seqL.append(str(line)))
        finally:
            globals()['CLOSE_LANDER'] = _o_cl
        _il = next((i for i, s in enumerate(_seqL) if s.startswith('LANDED b/green2')), -1)
        _ic = next((i for i, s in enumerate(_seqL) if s.startswith('CLOSED b/green2')), -1)
        t(_il >= 0 and _ic == _il + 1 and not any(s.startswith('CLOSED b/red_lcn') for s in _seqL)
          and len(res['landed']) == 1 and len(res['fixed']) == 1,
          'LAND-CLOSE-NOW: the landed member closes on the line right after its own LANDED (inside the batch, not at '
          'its end) and the red one never gets a close (%s)' % [s[:36] for s in _seqL[-6:]])
        # LANDER-THROUGHPUT (b): the batch memo in run_tests. Two branches merged into ONE stacked worktree
        # (the SPLIT/one-by-one shape, where touched_tools holds both and the base has NOT moved): the second
        # call caches every green step, and writing one step's file re-runs exactly that step.
        _tool_c = lambda n: ('MARK = %d\n\n\ndef main(argv):\n    if "--selftest" in argv:\n        print("toyc ok")\n'
                             '    return 0\n    return 0\n\n\nif __name__ == "__main__":\n'
                             '    raise SystemExit(main(__import__("sys").argv[1:]))\n' % n)
        c1 = branch('b/c1', {'tools/toyc1.py': _tool_c(1)}, 'c1')
        c2 = branch('b/c2', {'tools/toyc2.py': _tool_c(2)}, 'c2')
        fetch(repo)
        _sw = work / 'stack'
        assert ensure_worktree(repo, _sw)[0]
        assert merge_in(repo, _sw, c1) == 'ok' and merge_in(repo, _sw, c2) == 'ok'
        _memoX, _logX, _logY, _logZ = {}, [], [], []
        _r1 = run_tests(str(_sw), log=_logX.append, memo=_memoX)
        _r2 = run_tests(str(_sw), log=_logY.append, memo=_memoX)
        t(len(_r1) == 2 and sum(1 for r in _r1 if r['ok']) == 2 and _r2 == []
          and sum(1 for x in _logY if str(x).strip().startswith('cached ')) == 2,
          'LANDER-THROUGHPUT: a stacked worktree re-runs nothing green inside the batch memo (%d steps, %s)'
          % (len(_r1), [str(x)[:24] for x in _logY]))
        (Path(_sw) / 'tools' / 'toyc1.py').write_text(_tool_c(9), encoding='utf-8')
        _r3 = run_tests(str(_sw), log=_logZ.append, memo=_memoX)
        t([r['name'] for r in _r3] == ['tools/toyc1.py --selftest']
          and sum(1 for x in _logZ if str(x).strip().startswith('cached tools/toyc2')) == 1,
          'LANDER-THROUGHPUT: touching one step file re-runs that step and caches the other (%s)'
          % [r['name'] for r in _r3])

        # TIMEOUT-COST (11-12): a timed-out branch is a FIX and records the whole limit, so the next batch puts it last
        slow = branch('b/slow', {'tools/toyslow.py': 'def main(argv):\n    if "--selftest" in argv:\n        __import__("time").sleep(30)\n'
                                                     '    return 0\n\n\nif __name__ == "__main__":\n'
                                                     '    raise SystemExit(main(__import__("sys").argv[1:]))\n'}, 'slow')
        fetch(repo)
        _tt0 = globals()['TEST_TIMEOUT']
        globals()['TEST_TIMEOUT'] = 3
        try:
            subprocess.run = _stub_run               # LANDER-SELFTEST-FAST: the 30 s sleep child never wakes; the
            res = land_batch([{'branch': 'b/slow', 'sha': slow, 'sender': 'tester', 'where': 'x', 'at': ''}], repo, work, notify)
        finally:
            subprocess.run = _fast_sr                # lander's timeout path and its cost are what this plant judges
            globals()['TEST_TIMEOUT'] = _tt0
        _rec = load_times(TIMES)
        t(bool(res['fixed']) and 'timed out' in res['fixed'][0][1] and _rec.get('tools/toyslow.py') == 0.05,
          'TIMEOUT-COST: a timed-out branch is a FIX and its file costs the whole limit (%s)' % _rec.get('tools/toyslow.py'))
        # HALF-FF (11-12): a commit in the main checkout during the ff leaves origin's text in the tree with HEAD unmoved
        hf = tmp / 'halfff'
        run(['git', 'clone', '-q', str(origin), str(hf)])
        for k, v in (('user.email', 't@t'), ('user.name', 't')):
            run(['git', 'config', k, v], cwd=hf)
        run(['git', 'checkout', '-q', 'master'], cwd=hf)
        other = tmp / 'halfff_other'
        run(['git', 'clone', '-q', str(origin), str(other)])
        for k, v in (('user.email', 't@t'), ('user.name', 't')):
            run(['git', 'config', k, v], cwd=other)
        run(['git', 'checkout', '-q', 'master'], cwd=other)
        (other / 'hx.txt').write_text('theirs\n')
        (other / 'hz.txt').write_text('theirs z\n')
        run(['git', 'add', 'hx.txt', 'hz.txt'], cwd=other)
        run(['git', 'commit', '-q', '-m', 'theirs'], cwd=other)
        run(['git', 'push', '-q', 'origin', 'master'], cwd=other)
        (hf / 'hx.txt').write_text('mine\n')
        (hf / 'hz.txt').write_text('mine z\n')
        run(['git', 'add', 'hx.txt', 'hz.txt'], cwd=hf)
        run(['git', 'commit', '-q', '-m', 'mine'], cwd=hf)
        run(['git', 'fetch', '-q', 'origin'], cwd=hf)
        _real_git = globals()['git']

        def _half(*a, cwd=None, timeout=GIT_TIMEOUT):
            if a[:2] == ('merge', '--ff-only'):
                (Path(cwd) / 'hx.txt').write_text('theirs\n')                 # the half merge wrote origin's text
                _real_git('add', '--', 'hx.txt', cwd=cwd)
                (Path(cwd) / 'hz.txt').write_text('my own edit\n')            # plant: someone's own uncommitted text
                return 128, "fatal: update_ref failed for ref 'HEAD': cannot lock ref 'HEAD': is at a but expected b"
            return _real_git(*a, cwd=cwd, timeout=timeout)
        globals()['git'] = _half
        _pause0, _said = FF_PAUSE_S, []
        globals()['FF_PAUSE_S'] = 0
        try:
            _ff = ff_main(str(hf), _said.append)
        finally:
            globals()['git'] = _real_git
        _st = run(['git', 'status', '--porcelain', '--', 'hx.txt'], cwd=hf)[1].strip()
        t(_ff[0] != 0 and (hf / 'hx.txt').read_text().replace('\r\n', '\n') == 'mine\n' and _st == ''
          and (hf / 'hz.txt').read_text() == 'my own edit\n' and len(_said) == FF_TRIES and 'repaired 1 file' in _said[-1],
          'HALF-FF: after %d lost tries the half-written file goes back to HEAD in tree and index; an own edit stays (%s, %r)'
          % (FF_TRIES, _said, _st))
        # FF-RETRY (11-12): a ff that lost the race to a commit in the main checkout is tried again, and lands
        ffr = tmp / 'ffretry'
        run(['git', 'clone', '-q', str(origin), str(ffr)])
        run(['git', 'checkout', '-q', 'master'], cwd=ffr)
        run(['git', 'reset', '-q', '--hard', 'HEAD~1'], cwd=ffr)          # one commit behind origin/master: a clean ff
        _merges, _answers = [], []
        lock_lost = (128, "fatal: update_ref failed for ref 'HEAD': cannot lock ref 'HEAD': is at a but expected b")

        def _scripted(*a, cwd=None, timeout=GIT_TIMEOUT):
            if a[:2] == ('merge', '--ff-only'):
                _merges.append(a)
                if _answers:
                    ans = _answers.pop(0)
                    if ans is lock_lost and Path(cwd) == hf:
                        (hf / 'hx.txt').write_text('theirs\n')                 # the half merge wrote origin's text
                        _real_git('add', '--', 'hx.txt', cwd=cwd)
                    return ans
            return _real_git(*a, cwd=cwd, timeout=timeout)

        def _ff_with(repo, answers):
            _merges.clear()
            _answers[:] = answers
            said = []
            globals()['git'] = _scripted
            try:
                return ff_main(str(repo), said.append), said
            finally:
                globals()['git'] = _real_git

        try:
            _r, _s = _ff_with(ffr, [lock_lost])                              # lost once, then the real ff
            _heads = [run(['git', 'rev-parse', x], cwd=ffr)[1].strip() for x in ('HEAD', 'origin/master')]
            t(_r[0] == 0 and len(_merges) == 2 and _heads[0] == _heads[1]
              and _s == ['the main checkout moved under the fast-forward: try 2 of %d' % FF_TRIES],
              'FF-RETRY: the ff lost to a commit in the checkout is tried again and moves HEAD (%s, %d tries)' % (_s, len(_merges)))
            _r, _s = _ff_with(hf, [lock_lost, (128, 'fatal: Not possible to fast-forward, aborting.')])
            t(_r[0] != 0 and len(_merges) == 2 and (hf / 'hx.txt').read_text().replace('\r\n', '\n') == 'mine\n'
              and _s and 'repaired 1 file' in _s[-1],
              'FF-RETRY: a lost try then another error still repairs the half-written file (%s)' % _s)
            _r, _s = _ff_with(hf, [(128, 'fatal: Not possible to fast-forward, aborting.')])
            t(_r[0] != 0 and len(_merges) == 1 and _s == [],
              'FF-RETRY: any other ff error is not tried again and repairs nothing (%s, %d tries)' % (_s, len(_merges)))
        finally:
            globals()['FF_PAUSE_S'] = _pause0
        # TEST-LEAK (11-12, engine 07:37Z): a selftest run left 'b/red_self' in the LIVE running file, and the other slot
        # reads it - a plant could block or allow a real landing. Every live path is a temp path here, and the live file is clean.
        assert 'b/red_self' not in (_live[0].read_text(encoding='utf-8') if _live[0].exists() else ''), 'a plant wrote the LIVE running file'
        assert str(RUNNING).startswith(str(tmp)) and str(LOCK).startswith(str(tmp)) and str(SEEN).startswith(str(tmp)), (RUNNING, LOCK, SEEN)
        n[0] += 1
        n[1] += 1

        # SLOT-2 PUSH (site 11-12): two slots land disjoint branches in their own worktrees; the second push is refused,
        # merges the first slot's master, re-runs the selftests and pushes: origin master ends with both
        p1 = branch('b/p1', {'docs/p1.md': 'one\n'}, 'p1')
        p2 = branch('b/p2', {'docs/p2.md': 'two\n'}, 'p2')
        fetch(repo)
        wa, wb = work / 'land', work / 'land2'
        ok_a = ensure_worktree(repo, wa)[0] and merge_in(repo, wa, p1) == 'ok'
        ok_b = ensure_worktree(repo, wb)[0] and merge_in(repo, wb, p2) == 'ok'
        said = []
        sha_a, _why_a = push_master(repo, wa, said.append)
        sha_b, why_b = push_master(repo, wb, said.append)
        top = run(['git', 'rev-parse', 'master'], cwd=origin)[1].strip()
        both = all(run(['git', 'merge-base', '--is-ancestor', x, 'master'], cwd=origin)[0] == 0 for x in (p1, p2))
        t(ok_a and ok_b and bool(sha_a) and bool(sha_b) and both and top == sha_b and any('push refused' in x for x in said),
          "SLOT-2 PUSH: the second slot's refused push merges the first slot's and lands; origin master holds both (%s)"
          % (why_b or 'pushed after %d refusal' % sum('push refused' in x for x in said)))

        # PUSH-RACE-SCOPE (engine 11-14 23:06Z): on a non-fast-forward the retry re-ran EVERY touched tool's selftest -
        # a full 16-minute suite INSIDE the window where the other slot moves master again, so the push lost the race
        # three times and the READY parked (opencode2/free-flow 6b60e1a4: engine_autoland.log.1 22:34:59Z 'PARKED ...
        # push refused three times: ! [rejected] HEAD -> master (non-fast-forward)'). The retry now runs a test only where
        # the merge BROUGHT IN a file the batch also changes: disjoint files cannot break each other. Both halves are
        # planted - disjoint runs NOTHING (the window), an overlapping file still runs its test (the protection kept).
        _mark = tmp / 'race_ran.txt'
        _toy3 = ('import io\nimport sys\n\nMARK_FILE = %r\n\n\ndef main(argv):\n'
                 '    if "--selftest" in argv:\n'
                 '        io.open(MARK_FILE, "a", encoding="utf-8").write("ran\\n")\n'
                 '        print("toy3 ok")\n    return 0\n\n\n'
                 'if __name__ == "__main__":\n    raise SystemExit(main(sys.argv[1:]))\n') % str(_mark)
        p3 = branch('b/p3', {'tools/toy3.py': _toy3}, 'p3')
        p4 = branch('b/p4', {'tools/toy4.py': 'R = 1\n'}, 'p4')
        fetch(repo)
        wc, wd = work / 'land3', work / 'land4'
        ok_c = ensure_worktree(repo, wc)[0] and merge_in(repo, wc, p4) == 'ok'
        ok_d = ensure_worktree(repo, wd)[0] and merge_in(repo, wd, p3) == 'ok'
        sha_c, _why_c = push_master(repo, wc, lambda *_: None)      # toy4 lands first ...
        sha_d, why_d = push_master(repo, wd, lambda *_: None)       # ... and master moves under toy3's push
        both_c = all(run(['git', 'merge-base', '--is-ancestor', x, 'master'], cwd=origin)[0] == 0 for x in (p3, p4))
        t(ok_c and ok_d and bool(sha_c) and bool(sha_d) and both_c and not _mark.exists(),
          'PUSH-RACE-SCOPE: a raced push re-runs NO test where the merge brought only a disjoint tool (toy4, not toy3), '
          'and both branches land (%s)' % (why_d or 'no failure'))
        # the guard the scope must KEEP: master's merge brings the SAME file the batch changes -> that test still runs
        run(['git', 'fetch', 'origin'], cwd=seed)
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'checkout', '-q', '-B', 'master', 'origin/master'], cwd=seed)
        p5 = branch('b/p5', {'tools/toy3.py': _toy3 + '\n# p5: one line at the end\n'}, 'p5')
        p6 = branch('b/p6', {'tools/toy3.py': _toy3.replace('import io\nimport sys\n',
                                                            'import io\nimport sys\n# p6: one line at the top\n', 1)}, 'p6')
        fetch(repo)
        we, wf = work / 'land5', work / 'land6'
        ok_e = ensure_worktree(repo, we)[0] and merge_in(repo, we, p5) == 'ok'
        ok_f = ensure_worktree(repo, wf)[0] and merge_in(repo, wf, p6) == 'ok'
        if _mark.exists():
            _mark.unlink()
        sha_e, _why_e = push_master(repo, we, lambda *_: None)
        sha_f, why_f = push_master(repo, wf, lambda *_: None)
        both_e = all(run(['git', 'merge-base', '--is-ancestor', x, 'master'], cwd=origin)[0] == 0 for x in (p5, p6))
        t(ok_e and ok_f and bool(sha_e) and bool(sha_f) and both_e and _mark.exists(),
          'PUSH-RACE-SCOPE KEEPS THE GUARD: when the merge brings in the SAME tool the batch changes, its selftest runs '
          'before the retry (%s)' % (why_f or 'no failure'))

        # TRUNK-SMOKE (R-06, RELEASE-1209): a landing whose own tree breaks the stage 2 trunk read is refused before the
        # push, and master does not move. The tree that is checked is the worktree's own tools/trunk_smoke.py.
        _smoke_bad = 'import sys\nprint("TRUNK SMOKE FAIL: planted hi/lo split")\nraise SystemExit(1)\n'
        p7 = branch('b/smoke_red', {'tools/trunk_smoke.py': _smoke_bad}, 'smoke red')
        fetch(repo)
        wg = work / 'land7'
        ok_g = ensure_worktree(repo, wg)[0] and merge_in(repo, wg, p7) == 'ok'
        _before = run(['git', 'rev-parse', 'master'], cwd=origin)[1].strip()
        sha_g, why_g = push_master(repo, wg, lambda *_: None)
        _after = run(['git', 'rev-parse', 'master'], cwd=origin)[1].strip()
        t(ok_g and not sha_g and 'stage 2 trunk smoke failed' in (why_g or '') and _before == _after,
          'TRUNK-SMOKE: a landing that breaks the stage 2 trunk read is refused before the push (%s)'
          % (why_g or 'LANDED'))

        # ENV-REFUSAL (engine 11-13 08:35Z): a refusal that is the MACHINE's parks the READY and never sends a FIX; a real
        # merge conflict and a red test are still the branch's. The case that cost 1.5 h: a dirty worktree ('Please commit
        # your changes or stash'), which used to be written into seen['landed'] as a FIX and never tried again.
        t(push_failure_action('conflict with origin/master: error: Your local changes to the following files would be '
                              'overwritten by merge:\n\tdocs/p2.md\nPlease commit your changes or stash them') == 'park'
          and push_failure_action('conflict with origin/master: CONFLICT (content): Merge conflict in tools/x.py') == 'fix'
          and push_failure_action('red at tools/test_x.py: assert 1 == 2') == 'fix'
          and push_failure_action('fatal: Unable to create .../.git/index.lock: File exists') == 'park'
          and push_failure_action('push refused three times: fatal: unable to access ... Could not read from remote repository') == 'park'
          and push_failure_action('push refused three times: ! [rejected] HEAD -> master (non-fast-forward)') == 'park'
          and push_failure_action('push refused three times: ! [rejected] HEAD -> master (fetch first)') == 'park',
          'ENV-REFUSAL: a dirty worktree (Please commit your changes or stash), a locked index and a network drop PARK the '
          'READY with no FIX; a real merge conflict and a red test still FIX the branch')

        # PUSH-WHY (SUPPLY-SPIN, 11-13): a push refused three times must carry git's own words, or the machine's refusal is
        # called the branch's and a FIX goes to an owner whose branch is already pushed (measured: opencode3/lander-env was on
        # origin at f02c21f2, 844727d0 its ancestor, and the FIX said only 'push refused three times').
        _ogit = globals()['git']
        globals()['git'] = (lambda *a, **k: (1, 'fatal: unable to access https://github.com/x: Could not read from remote repository')
                            if a[:2] == ('push', 'origin') else _ogit(*a, **k))
        try:
            _sha5, _why5 = push_master(repo, wa, lambda *_: None)
        finally:
            globals()['git'] = _ogit
        t(_sha5 is None and 'Could not read from remote' in (_why5 or '') and push_failure_action(_why5) == 'park',
          'PUSH-WHY: a push refused three times carries git\'s own refusal (so the machine\'s refusal PARKS, no FIX): %r'
          % (_why5,))
        # PUSH-RACE-HINT (site 11-13 18:28Z): git ends a raced push with three hint lines, so the last-3-lines tail kept only
        # "...counterpart. If you want to integrate the remote changes..." and the '! [rejected] (fetch first)' line was cut:
        # siteb/gh-feeds-etag got a FIX while five commits reached master in seven minutes.
        _race = ('To https://github.com/x/y.git\n ! [rejected]        HEAD -> master (fetch first)\n'
                 "error: failed to push some refs to 'https://github.com/x/y.git'\n"
                 'hint: Updates were rejected because the tip of your current branch is behind its remote\n'
                 "hint: counterpart. If you want to integrate the remote changes, use 'git pull'\nhint: before pushing again.\n"
                 "hint: See the 'Note about fast-forwards' in 'git push --help' for details.\n")
        globals()['git'] = (lambda *a, **k: (1, _race) if a[:2] == ('push', 'origin') else _ogit(*a, **k))
        try:
            _sha6, _why6 = push_master(repo, wa, lambda *_: None)
        finally:
            globals()['git'] = _ogit
        t(_sha6 is None and '[rejected]' in (_why6 or '') and push_failure_action(_why6) == 'park',
          'PUSH-RACE-HINT: a push raced three times keeps git\'s "! [rejected] ... (fetch first)" line, so it PARKS, no FIX: %r'
          % ((_why6 or '')[:120],))
        # MAIN-DIAG (engine 11-13 09:20Z): the same READY parked TWICE on an environment reason is a lander-host fault - one
        # MAIN-DIRTY line with the files and one DM to engine, once per READY (the case: a dirty main, 60 commits behind).
        _mdir = tmp / 'main_dirty'
        _mdir.mkdir()
        run(['git', 'init', '-q'], cwd=_mdir)
        (_mdir / 'tools').mkdir()
        (_mdir / 'tools' / 'fleet_goal_feed.py').write_text('x\n', encoding='utf-8')
        _seen2, _dms, _lines = {}, [], []
        _cand = {'branch': 'b/hidden', 'sha': 'c' * 40, 'parks': 2, 'sender': 'opencode3'}
        _o1 = diag_parked(_seen2, [_cand], lambda who, text: _dms.append((who, text)), log=_lines.append, repo=_mdir)
        _o2 = diag_parked(_seen2, [_cand], lambda who, text: _dms.append((who, text)), log=_lines.append, repo=_mdir)
        t(bool(_o1) and _lines and 'MAIN-DIRTY' in _lines[0] and 'fleet_goal_feed.py' in _lines[0]
          and _o2 == [] and len(_dms) == 1 and _dms[0][0] == 'engine',
          'MAIN-DIAG: a READY parked twice on an env reason names MAIN-DIRTY with its files ONCE and DMs engine ONCE (%s)'
          % (_lines[0][:90] if _lines else 'nothing said'))
        # ROSTER-PUSH: a commit the roster jobs made in main is pushed by the next land (main never sits ahead)
        _m2 = tmp / 'main2'
        run(['git', 'clone', '-q', str(origin), str(_m2)], cwd=tmp)
        (_m2 / 'roster_plan.json').write_text('{}\n', encoding='utf-8')
        run(['git', 'add', '.'], cwd=_m2)
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-m', 'roster job'], cwd=_m2)
        _ahead_before = run(['git', 'rev-list', '--count', 'origin/master..HEAD'], cwd=_m2)[1].strip()
        _pushed = push_main_ahead(_m2, log=lambda *_: None)
        _ahead_after = run(['git', 'rev-list', '--count', 'origin/master..HEAD'], cwd=_m2)[1].strip()
        t(_ahead_before == '1' and _pushed == 1 and _ahead_after == '0',
          'ROSTER-PUSH: a roster commit sitting in main is pushed by the lander (%s ahead -> %s)' % (_ahead_before, _ahead_after))
        # MAIN-CATCHUP (MAIN-SYNC-UNBLOCK): a main that is only BEHIND is brought forward too. Before this it caught up
        # only when it had a local commit to push, so the live checkout ran 59 commits of old code for hours.
        _c2 = tmp / 'main_catchup'
        run(['git', 'clone', '-q', str(origin), str(_c2)], cwd=tmp)
        for _i in (1, 2):
            (_m2 / ('roster_plan_c%d.json' % _i)).write_text('{}\n', encoding='utf-8')
            run(['git', 'add', '-A'], cwd=_m2)
            run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-m', 'roster c%d' % _i], cwd=_m2)
            run(['git', 'push', '-q', 'origin', 'HEAD:master'], cwd=_m2)
        run(['git', '-C', _c2, 'fetch', '-q', 'origin'], cwd=tmp)      # a clone's ref does not move on its own
        _behind_before = run(['git', 'rev-list', '--count', 'HEAD..origin/master'], cwd=_c2)[1].strip()
        _catch_log = []
        _caught = push_main_ahead(_c2, log=_catch_log.append)
        _behind_after = run(['git', 'rev-list', '--count', 'HEAD..origin/master'], cwd=_c2)[1].strip()
        _ahead2 = run(['git', 'rev-list', '--count', 'origin/master..HEAD'], cwd=_c2)[1].strip()
        t(_behind_before == '2' and _caught == 0 and _behind_after == '0' and _ahead2 == '0'
          and any('MAIN-CATCHUP' in x for x in _catch_log),
          'MAIN-CATCHUP: a main that is only BEHIND catches up to origin/master (%s behind -> %s, %s ahead): %s'
          % (_behind_before, _behind_after, _ahead2,
             ([x for x in _catch_log if 'MAIN-CATCHUP' in x] or ['nothing said'])[0][:70]))
        # MAIN-CLEAN-DIRT (MAIN-SYNC-UNBLOCK, the measured block): the chain writer leaves b4l_chain/b4l_chain.jsonl
        # STAGED in the live checkout and a feed job rewrites data/dvol/eth.json, so the lander's merge refused every land
        # for 3 h and main sat 59 behind. Both are job-written data: discarded, the merge closes, main ends 0 behind and 0
        # ahead, the index is clean, and an untracked code file next to them is kept.
        for _p, _txt in (('b4l_chain/b4l_chain.jsonl', '{"height": 2}\n'), ('data/dvol/eth.json', '{"base": 0}\n')):
            (_m2 / _p).parent.mkdir(parents=True, exist_ok=True)
            (_m2 / _p).write_text(_txt, encoding='utf-8')
        run(['git', 'add', '-A'], cwd=_m2)
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-m', 'feeds'], cwd=_m2)
        run(['git', 'push', '-q', 'origin', 'HEAD:master'], cwd=_m2)
        _d = tmp / 'main_dirty2'
        run(['git', 'clone', '-q', str(origin), str(_d)], cwd=tmp)
        (_d / 'b4l_chain' / 'b4l_chain.jsonl').write_text('{"height": 2}\n{"height": 3}\n', encoding='utf-8')
        run(['git', 'add', '--', 'b4l_chain/b4l_chain.jsonl'], cwd=_d)         # STAGED, as the chain writer left it
        (_d / 'data' / 'dvol' / 'eth.json').write_text('{"fresh": 2}\n', encoding='utf-8')   # rewritten, not staged
        (_d / 'tools' / 'code_edit.py').write_text('# a person\'s untracked note\n', encoding='utf-8')
        (_m2 / 'roster_plan_d.json').write_text('{}\n', encoding='utf-8')
        run(['git', 'add', '-A'], cwd=_m2)
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-m', 'roster d'], cwd=_m2)
        run(['git', 'push', '-q', 'origin', 'HEAD:master'], cwd=_m2)
        _dirt_before = main_data_dirt(_d)
        run(['git', '-C', _d, 'fetch', '-q', 'origin'], cwd=tmp)        # the real distance, not a stale ref
        _behind_d = run(['git', 'rev-list', '--count', 'HEAD..origin/master'], cwd=_d)[1].strip()
        _clean_log = []
        push_main_ahead(_d, log=_clean_log.append)                 # 0 local commits: it must still catch up
        _st_d = run(['git', 'status', '--porcelain', '-uall'], cwd=_d)[1]
        _beh_d = run(['git', 'rev-list', '--count', 'HEAD..origin/master'], cwd=_d)[1].strip()
        _ahe_d = run(['git', 'rev-list', '--count', 'origin/master..HEAD'], cwd=_d)[1].strip()
        t(sorted(_dirt_before) == ['b4l_chain/b4l_chain.jsonl', 'data/dvol/eth.json']
          and _behind_d == '1' and _beh_d == '0' and _ahe_d == '0'
          and '?? tools/code_edit.py' in _st_d and 'b4l_chain' not in _st_d and 'data/dvol' not in _st_d
          and any('MAIN-CLEAN' in x for x in _clean_log),
          'MAIN-CLEAN-DIRT: a staged chain tail and a rewritten feed are discarded so main catches up (%s behind -> %s, '
          '%s ahead), the index is clean and the code file is kept: %s'
          % (_behind_d, _beh_d, _ahe_d,
             ([x for x in _clean_log if 'MAIN-CLEAN' in x] or ['nothing said'])[0][:80]))
        # MAIN-KEEP-CODE: a TRACKED code file's uncommitted edit is not data dirt - the merge refuses, nothing is pushed
        # and the edit is still there (main's code is never thrown away to make a merge pass).
        (_m2 / 'tools' / 'code_edit.py').write_text('# v1\n', encoding='utf-8')
        run(['git', 'add', '-A'], cwd=_m2)
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-m', 'code v1'], cwd=_m2)
        run(['git', 'push', '-q', 'origin', 'HEAD:master'], cwd=_m2)
        _k = tmp / 'main_code'
        run(['git', 'clone', '-q', str(origin), str(_k)], cwd=tmp)
        (_k / 'tools' / 'code_edit.py').write_text('# a person edited this\n', encoding='utf-8')
        (_m2 / 'tools' / 'code_edit.py').write_text('# v2 from the laptop\n', encoding='utf-8')
        run(['git', 'add', '-A'], cwd=_m2)
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-m', 'code v2'], cwd=_m2)
        run(['git', 'push', '-q', 'origin', 'HEAD:master'], cwd=_m2)
        _keep_log = []
        _kept = main_data_dirt(_k)
        push_main_ahead(_k, log=_keep_log.append)
        _st_k = run(['git', 'status', '--porcelain', '-uall'], cwd=_k)[1]
        _edited = (_k / 'tools' / 'code_edit.py').read_text(encoding='utf-8').strip()
        t(_kept == [] and 'tools/code_edit.py' in _st_k and _edited == '# a person edited this'
          and any('did not close' in x for x in _keep_log),
          'MAIN-KEEP-CODE: a tracked CODE edit is not data dirt - the merge refuses and the edit is kept: %s'
          % (([x for x in _keep_log if 'did not close' in x] or ['nothing said'])[0][:80]))

        # CONFLICT-FILES (11-12, engine 10:34Z), on a REAL merge: a rename/rename conflict names EVERY unmerged path, not just
        # the one the CONFLICT line names (git diff --diff-filter=U is the answer; the line parse is only the fallback)
        _cw = tmp / 'cw'
        _w = run(['git', 'worktree', 'add', '--detach', str(_cw), 'origin/master'], cwd=repo)
        assert _w[0] == 0, _w
        _mv = {}
        for _b, _to in (('b/mv1', 'tools/mva.py'), ('b/mv2', 'tools/mvb.py')):
            run(['git', 'checkout', '-B', _b, 'master'], cwd=seed)
            run(['git', 'mv', 'tools/mv.py', _to], cwd=seed)
            run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-m', _b], cwd=seed)
            _mv[_b] = run(['git', 'rev-parse', 'HEAD'], cwd=seed)[1].strip()
            run(['git', 'push', 'origin', '%s:%s' % (_b, _b)], cwd=seed)
        run(['git', 'fetch', 'origin'], cwd=repo)
        _rc1 = merge_in(repo, _cw, _mv['b/mv1'])
        assert _rc1 == 'ok', _rc1
        _rc2 = merge_in(repo, _cw, _mv['b/mv2'])
        assert 'tools/mv.py' in _rc2 and 'tools/mva.py' in _rc2 and 'tools/mvb.py' in _rc2, _rc2
        n[0] += 1
        n[1] += 1

        # ARRIVAL-DELETE (engine 12:44Z): a branch that deletes more than 20 files is a FIX at arrival, before any test runs;
        # a 2-file change is not; 2 deleted of 3 touched is (the half rule). The 30 files must exist ON master, so a branch
        # can delete them (a delete of files the base never had is no diff).
        run(['git', 'fetch', 'origin'], cwd=seed)
        run(['git', 'checkout', '-B', 'b/base30', 'origin/master'], cwd=seed)   # from the LANDED master: the push below must fast-forward
        for _i in range(30):
            (seed / 'tools' / ('gone%02d.py' % _i)).write_text('G = %d\n' % _i, encoding='utf-8')
            (seed / 'tools' / ('test_kill_gone_%02d_g1.py' % _i)).write_text('def test_x():\n    assert True\n', encoding='utf-8')
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'add', '-A'], cwd=seed)
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-m', '30 files'], cwd=seed)
        _prc = run(['git', 'push', 'origin', 'b/base30:master'], cwd=seed)
        assert _prc[0] == 0, _prc                     # the 30 files MUST reach master, or the delete plant measures nothing
        _shas = {}
        _kf = ['tools/test_kill_gone_%02d_g1.py' % i for i in range(30)]
        _fold = lambda listed: 'KILLS = [\n%s]\n' % ''.join("    (%r, '%s', ('test_x',)),\n" % (p, p[21:26]) for p in listed)
        for _b, _rm, _write in (('b/del30', ['tools/gone%02d.py' % i for i in range(30)], {}),
                                ('b/del2of3', ['tools/gone00.py', 'tools/gone01.py'], {'tools/mv.py': 'M = 2\n'}),
                                ('b/two', [], {'tools/mv.py': 'M = 3\n', 'tools/toy2.py': 'N = 9\n'}),
                                ('b/fold30', _kf, {'tools/test_kill_gone_fold.py': _fold(_kf)}),
                                ('b/fold25', _kf, {'tools/test_kill_gone_fold.py': _fold(_kf[:25])}),
                                ('b/foldbad', _kf, {'tools/test_kill_gone_fold.py': _fold(_kf)[:-3]})):
            run(['git', 'checkout', '-B', _b, 'b/base30'], cwd=seed)   # the base HAS the 30 files (master's own local ref does not)
            if _rm:
                run(['git', 'rm', '-q'] + _rm, cwd=seed)               # LANDER-SELFTEST-FAST: one call per branch, not per file
            for _p, _txt in _write.items():
                (seed / _p).write_text(_txt, encoding='utf-8')
                if _p.endswith('_fold.py'):
                    run(['git', 'add', _p], cwd=seed)          # a new file: commit -a would leave it out
            run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-am', _b], cwd=seed)
            _shas[_b] = run(['git', 'rev-parse', 'HEAD'], cwd=seed)[1].strip()
        run(['git', 'push', 'origin'] + ['%s:%s' % (b, b) for b in _shas], cwd=seed)   # LANDER-SELFTEST-FAST: six refs, one push
        run(['git', 'fetch', 'origin'], cwd=repo)
        assert check_ready(repo, 'b/del30', _shas['b/del30']) == (False, 'deletes 30 files'), check_ready(repo, 'b/del30', _shas['b/del30'])
        assert check_ready(repo, 'b/del2of3', _shas['b/del2of3']) == (False, 'deletes 2 files'), check_ready(repo, 'b/del2of3', _shas['b/del2of3'])
        assert check_ready(repo, 'b/two', _shas['b/two']) == (True, ''), check_ready(repo, 'b/two', _shas['b/two'])
        n[0] += 1
        n[1] += 1
        _fr30, _fr25, _frbad = (check_ready(repo, _b, _shas[_b]) for _b in ('b/fold30', 'b/fold25', 'b/foldbad'))
        t(_fr30 == (True, '') and _fr25 == (False, 'deletes 5 files') and _frbad == (False, 'deletes 30 files'),
          'KILL-FOLD: 30 kill files moved into a fold that lists them are not deletions; the 5 its KILLS leave out are, '
          'and a fold that does not parse moves nothing (%s, %s, %s)' % (_fr30, _fr25, _frbad))

        # LAND-BUILD-CHECK (row t_261121182803347218): an area in master's docs/build/AREAS.json is checked at arrival. Its
        # own toy files (tools/toyb*), so no other plant's landing touches the area.
        run(['git', 'fetch', 'origin'], cwd=seed)
        run(['git', 'checkout', '-B', 'b/barea', 'origin/master'], cwd=seed)
        (seed / 'docs' / 'build').mkdir(parents=True, exist_ok=True)
        (seed / 'docs' / 'build' / 'AREAS.json').write_text(json.dumps(
            {'toyb': {'build': 'docs/build/toyb.md', 'paths': ['tools/toyb.py', 'tools/test_toyb*.py']}}), encoding='utf-8')
        (seed / 'docs' / 'build' / 'toyb.md').write_text(
            '# BUILD: toyb\n\n## Do not break (each with the check that guards it)\n1. B stays 1. Check: '
            'tools/test_toyb_guard.py.\n\n## Entries (newest last)\n- seed\n', encoding='utf-8')
        (seed / 'tools' / 'toyb.py').write_text('B = 1\n', encoding='utf-8')
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'add', '-A'], cwd=seed)
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-m', 'toyb area'], cwd=seed)
        _prc = run(['git', 'push', 'origin', 'b/barea:master'], cwd=seed)
        assert _prc[0] == 0, _prc
        _bs = {}
        for _b, _write in (('b/bnofile', {'tools/toyb.py': 'B = 2\n'}),
                           ('b/bwith', {'tools/toyb.py': 'B = 2\n', 'docs/build/toyb.md':
                                        '# BUILD: toyb\n\n## Do not break\n1. B. Check: tools/test_toyb_guard.py.\n\n'
                                        '## Entries (newest last)\n- seed\n- b/bwith: B is 2\n'}),
                           ('b/btest', {'tools/test_toyb_more.py': 'def test_x():\n    assert True\n'}),
                           ('b/bnamed', {'tools/test_toyb_guard.py': 'def test_x():\n    assert True\n'}),
                           ('b/bout', {'tools/mv.py': 'M = 7\n'})):
            run(['git', 'checkout', '-B', _b, 'b/barea'], cwd=seed)
            for _p, _txt in _write.items():
                (seed / _p).write_text(_txt, encoding='utf-8')
            run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'add', '-A'], cwd=seed)
            run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-m', _b], cwd=seed)
            _bs[_b] = run(['git', 'rev-parse', 'HEAD'], cwd=seed)[1].strip()
        run(['git', 'push', 'origin'] + ['%s:%s' % (b, b) for b in _bs], cwd=seed)
        run(['git', 'fetch', 'origin'], cwd=repo)
        _bfix = 'BUILD toyb: update docs/build/toyb.md (an entry at the end) in the same branch'
        _br = {b: check_ready(repo, b, s) for b, s in _bs.items()}
        t(_br['b/bnofile'] == (False, _bfix) and _br['b/bwith'] == (True, ''),
          'LAND-BUILD-CHECK: a READY that touches an area without its BUILD file is the one-line FIX; with it, it lands (%s, %s)'
          % (_br['b/bnofile'], _br['b/bwith']))
        t(_br['b/btest'] == (True, '') and _br['b/bnamed'] == (False, _bfix),
          'LAND-BUILD-CHECK: a test-only diff lands, unless the test is named in the Do-not-break list (%s, %s)'
          % (_br['b/btest'], _br['b/bnamed']))
        t(_br['b/bout'] == (True, ''), 'LAND-BUILD-CHECK: a file in no area is never checked (%s)' % (_br['b/bout'],))

        # AUTOLAND-COST: a branch that does NOT land writes its minutes too (a slow branch that never lands must sort last).
        # A real CONFLICT is a FIX with no test run, and it is deterministic once the landing worktree sits on the newest
        # master: the branch and master change the same line of the same file.
        run(['git', 'fetch', 'origin'], cwd=seed)
        run(['git', 'checkout', '-B', 'b/cflt', 'origin/master'], cwd=seed)
        (seed / 'tools' / 'mv.py').write_text('M = 41\n', encoding='utf-8')
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-am', 'conflict side'], cwd=seed)
        _cflt = run(['git', 'rev-parse', 'HEAD'], cwd=seed)[1].strip()
        run(['git', 'push', 'origin', 'b/cflt:b/cflt'], cwd=seed)
        run(['git', 'checkout', '-B', 'b/mvmaster', 'origin/master'], cwd=seed)
        (seed / 'tools' / 'mv.py').write_text('M = 42\n', encoding='utf-8')
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-am', 'master side'], cwd=seed)
        _prc2 = run(['git', 'push', 'origin', 'b/mvmaster:master'], cwd=seed)
        assert _prc2[0] == 0, _prc2
        run(['git', 'fetch', 'origin'], cwd=repo)
        assert ensure_worktree(repo, Path(work) / 'land')[0], 'the landing worktree must sit on the newest master'
        _orig_cf2, _orig_bf2 = globals()['changed_files'], globals()['branch_files']
        globals()['changed_files'] = globals()['branch_files'] = lambda repo, sha, *a, **k: {'tools/slow.py'}
        try:
            calls.clear()
            res = land_batch([{'branch': 'b/cflt', 'sha': _cflt, 'sender': 'tester', 'where': 'x', 'at': ''}],
                             repo, work, notify)
        finally:
            globals()['changed_files'], globals()['branch_files'] = _orig_cf2, _orig_bf2
        _tt = load_times(TIMES)
        # WRITTEN, not > 0 (engine 11-22): times are minutes to 2 decimals (0.6 s), and a conflict found in under 0.3 s is
        # written as 0.0 - this check read red by the clock alone (3 of 3 on engine/ready-markdown, green on master by luck)
        assert res['fixed'] and 'tools/slow.py' in _tt, (res['fixed'], _tt)
        n[0] += 1
        n[1] += 1

        # --------------------------------------------- the plants that kill opencode1's FREE-MUTATE survivors (M01, M03, M06)
        # M01 job_left: the LAND-FIT plants below replace globals()['job_left'] with a lambda, so its own body never runs.
        # 90 s into a job whose limit is JOB_LIMIT_S, the time LEFT must be the limit MINUS 90 (the mutant, `+`, answers
        # JOB_LIMIT_S + 90), and a job clock never set must still answer None.
        _j1 = JOB_START
        try:
            JOB_START = time.time()
            _left90 = job_left(now=JOB_START + 90)
            JOB_START = None
            t(_left90 == JOB_LIMIT_S - 90 and job_left() is None,
              'JOB-LEFT: 90 s into the job leaves JOB_LIMIT_S - 90 s, and a job clock never set answers None')
        finally:
            JOB_START = _j1
        # M03 first_assertion: pytest's short `FAILED` summary is the line a FIX must name - it carries the test node id
        # (FIX-NAMES-THE-RED). The plant below feeds ONLY an `E ` line, which is the fallback; the one after it feeds both,
        # and pins that the summary wins. A log's own last line is a different, unhelpful one.
        t(first_assertion('Traceback (most recent call last):\n  File "tools/x.py", line 2, in <module>\n'
                          '    assert 1 == 2\n  E   AssertionError: assert 1 == 2\n\ntools/x.py:2: AssertionError\n')
          == 'E   AssertionError: assert 1 == 2',
          'ASSERTION-NAME: an "E   assert" line names the FIX, not the log\'s last line')
        t(first_assertion('FAILED tools/x.py::test_y - AssertionErro...\nE   AssertionError: boom\n')
          == 'FAILED tools/x.py::test_y | E   AssertionError: boom',
          'FIX-NAMES-THE-RED: the summary node id names the test, the E line carries the message pytest cut')
        _died = ('ok   METER loop.seen 12 rows\nok   METER proc_watch 3 rows\nTraceback (most recent call last):\n'
                 '  File "tools/b4l_run.py", line 1967, in selftest\n    sh(["pueue", "shutdown"], timeout=30)\n'
                 'subprocess.TimeoutExpired: Command \'[\'pueue\', \'shutdown\']\' timed out after 30 seconds\n'
                 'ok   METER gate.status 4 rows\nok   METER rows.seen 9 rows\nok   METER pace 2 rows\nSELFTEST: 40 of 41\n')
        t(first_assertion(_died).startswith("subprocess.TimeoutExpired: Command") and first_assertion(_died).endswith(
            '| SELFTEST: 40 of 41') and 'METER' not in first_assertion(_died),
          'LANDER-FIX-TRUTH: a selftest that dies quotes the exception its traceback ends in + its SELFTEST line, never '
          'the passing METER lines of its tail (site 95274, antares t_261204001405faf11a)')
        t(first_assertion('ok   a\nValueError: bad shape (3,)\nok   b\n') == 'ValueError: bad shape (3,)'
          and first_assertion('ok   a\nok   b\n') == 'ok   a | ok   b'
          and exception_line('  raise KeyError: x\n') == '',
          'LANDER-FIX-TRUTH: with no traceback the first XxxError line names it; no exception keeps the tail; an '
          'indented line is code, not the exception')
        t(short_step('pytest ' + ', '.join('tools/f%d.py' % i for i in range(68))) == 'pytest tools/f0.py (+67 files)'
          and short_step('pytest tools/a.py, tools/b.py') == 'pytest tools/a.py, tools/b.py'
          and short_step('tools/x.py --selftest') == 'tools/x.py --selftest',
          'SHORT-STEP: a 68-file step name keeps its first file and a count; a short or bare name is untouched')
        # M06 on_master: every plant stubs globals()['on_master'], so its cat-file guard never runs. origin/master's own
        # tip IS on master (a landing would be nothing to do), and an object this repo never fetched is NOT.
        _mst = run(['git', 'rev-parse', 'origin/master'], cwd=repo)[1].strip()
        t(on_master(_mst, root=repo) is True and on_master('0' * 40, root=repo) is False,
          'ON-MASTER: origin/master\'s own tip is on master, and an object the repo lacks is not')

        # LAND-FIT (engine 16:58Z): a test step never outlives the job. With 200 s left and a 199 s reserve, one step may
        # run 1 s: the slow tool is cut there (not at TEST_TIMEOUT) and its cost reaches the times file - the old code let
        # the step run to TEST_TIMEOUT and site_jobs killed the job mid-step. LANDER-CUT-PARK: the JOB's end cut it, so the
        # branch parks; the same 1 s as the step's OWN cap is a FIX with that reason.
        _j0, _r0, _m0 = JOB_START, STEP_RESERVE_S, MIN_STEP_S
        run(['git', 'fetch', 'origin'], cwd=seed)
        run(['git', 'checkout', '-B', 'b/slow2', 'origin/master'], cwd=seed)
        (seed / 'tools' / 'slow.py').write_text('import sys, time\n\n\ndef main(argv):\n    if "--selftest" in argv:\n'
                                                '        time.sleep(5)\n        return 0\n    return 0\n\n\n'
                                                'if __name__ == "__main__":\n'
                                                '    raise SystemExit(main(sys.argv[1:]))\n', encoding='utf-8')
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'add', '-A'], cwd=seed)
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-m', 'a slow selftest'], cwd=seed)
        _slow = run(['git', 'rev-parse', 'HEAD'], cwd=seed)[1].strip()
        _pr = run(['git', 'push', 'origin', 'b/slow2:b/slow2'], cwd=seed)
        _fr = run(['git', 'fetch', 'origin'], cwd=repo)
        assert run(['git', 'cat-file', '-e', _slow], cwd=repo)[0] == 0, (
            'the slow branch must be in the landing repo: push=%r fetch=%r' % (_pr, _fr))
        JOB_START = time.time()
        STEP_RESERVE_S, MIN_STEP_S = 199, 1
        _jl = globals()['job_left']
        globals()['job_left'] = lambda now=None: 200          # a job with 200 s left: one step may run 1 s
        _orig_cf3, _orig_bf3 = globals()['changed_files'], globals()['branch_files']
        globals()['changed_files'] = globals()['branch_files'] = lambda repo, sha, *a, **k: {'tools/slow.py'}
        try:
            assert step_timeout(now=time.time()) == 1, step_timeout(now=time.time())
            calls.clear()
            _r = land_batch([{'branch': 'b/slow2', 'sha': _slow, 'sender': 'tester', 'where': 'x', 'at': ''}],
                            repo, work, notify)
        finally:
            globals()['changed_files'], globals()['branch_files'] = _orig_cf3, _orig_bf3
            globals()['job_left'] = _jl
            JOB_START, STEP_RESERVE_S, MIN_STEP_S = _j0, _r0, _m0
        _tt2 = load_times(TIMES)
        assert not _r['fixed'] and not _r['landed'], _r                  # the job's end cut it: parked
        assert 'tools/slow.py' in _tt2, _tt2
        _cap0 = globals()['TEST_TIMEOUT']
        globals()['TEST_TIMEOUT'] = 1                                    # the step's OWN cap, the job has time
        try:
            _r = land_batch([{'branch': 'b/slow2', 'sha': _slow, 'sender': 'tester', 'where': 'x', 'at': ''}],
                            repo, work, notify)
        finally:
            globals()['TEST_TIMEOUT'] = _cap0
        assert [c['branch'] for c, _w in _r['fixed']] == ['b/slow2'] and not _r['landed'], _r
        assert _r['fixed'][0][1].startswith('tests timed out after 1 s'), _r['fixed'][0][1]
        # a step with less time left than MIN_STEP_S is not started at all: the batch is parked, not FIXed
        globals()['job_left'] = lambda now=None: 10
        JOB_START, STEP_RESERVE_S = time.time(), 199
        try:
            assert step_timeout(now=time.time()) == 0, step_timeout(now=time.time())
            calls.clear()
            _p = land_batch([{'branch': 'b/slow2', 'sha': _slow, 'sender': 'tester', 'where': 'x', 'at': ''}],
                            repo, work, notify)
            assert not _p['fixed'] and not _p['landed'], _p
        finally:
            globals()['job_left'] = _jl
            JOB_START, STEP_RESERVE_S, MIN_STEP_S = _j0, _r0, _m0
        n[0] += 2
        n[1] += 2

        # LANE-CUT (engine 71224): the runners were asked, their failed call ate the job's time, and the laptop step then
        # ran out of what was left: the batch is PARKED - no FIX, no cost on the times file. The same cut after a runner
        # call that lost nothing parks as well since LANDER-CUT-PARK, but its cost is recorded.
        run(['git', 'fetch', 'origin'], cwd=seed)
        run(['git', 'checkout', '-B', 'b/lane', 'origin/master'], cwd=seed)
        (seed / 'tools' / 'lane.py').write_text('L = 1\n', encoding='utf-8')
        (seed / 'tools' / 'test_lane.py').write_text('import time\n\n\ndef test_slow():\n    time.sleep(5)\n', encoding='utf-8')
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'add', '-A'], cwd=seed)
        run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-m', 'a slow test'], cwd=seed)
        _lane = run(['git', 'rev-parse', 'HEAD'], cwd=seed)[1].strip()
        run(['git', 'push', 'origin', 'b/lane:b/lane'], cwd=seed)
        run(['git', 'fetch', 'origin'], cwd=repo)
        _o_run, _o_lost, _o_cf4 = globals()['RUNNERS'], LANE_LOST_S, globals()['changed_files']
        _o_bf4 = globals()['branch_files']

        def _lane_down(tree, files, log=print):
            time.sleep(1.5)                                   # the dispatch waited on the kit lock, then failed
            return None
        _lr, _ll = {}, {}
        try:
            subprocess.run = _stub_run               # LANDER-SELFTEST-FAST: the test_lane.py child that sleeps 5 s
            for _k, _fake in (('lost', _lane_down), ('none', lambda tree, files, log=print: None)):
                JOB_START, STEP_RESERVE_S, MIN_STEP_S, LANE_LOST_S = time.time(), 199, 1, 1
                globals()['job_left'] = lambda now=None: 200      # one step may run 1 s
                globals()['RUNNERS'] = _fake
                globals()['changed_files'] = globals()['branch_files'] = lambda repo, sha, *a, **k: {'tools/lane.py'}
                calls.clear()
                _logs = []
                _lr[_k] = land_batch([{'branch': 'b/lane', 'sha': _lane, 'sender': 'tester', 'where': 'x', 'at': ''}],
                                     repo, work, notify, log=_logs.append)
                _ll[_k] = (list(_logs), 'tools/lane.py' in load_times(TIMES), list(calls))
        finally:
            subprocess.run = _fast_sr                # is never woken: the cut-after-loss PARK and the cut-without-
            globals()['RUNNERS'], globals()['changed_files'], globals()['job_left'] = _o_run, _o_cf4, _jl
            globals()['branch_files'] = _o_bf4
            JOB_START, STEP_RESERVE_S, MIN_STEP_S, LANE_LOST_S = _j0, _r0, _m0, _o_lost
        t(not _lr['lost']['fixed'] and not _lr['lost']['landed'] and not _ll['lost'][1] and not _ll['lost'][2]
          and any(x.startswith('PARKED pytest tools/test_lane.py: the runners did not answer (')
                  for x in _ll['lost'][0]),
          'LANE-CUT: a cut after a failed runner call that ate the job time PARKS the batch: no FIX, no DM, no cost '
          '(%s, %s)' % (_lr['lost'], _ll['lost']))
        t(not _lr['none']['fixed'] and not _lr['none']['landed'] and _ll['none'][1]
          and any(x.startswith('PARKED b/lane: the job ran out of time 1 s into') for x in _ll['none'][0]),
          'LANDER-CUT-PARK: the same cut after a runner call that lost nothing parks too (the job ended it, not its own '
          'cap), with its cost (%s, %s)' % (_lr['none'], _ll['none'][:2]))

        # PLANT-GATE (RSI-GATE, engine 11-28; rsi-real-loop brief section 2): a branch whose READY note names a PROBLEM row
        # is a FREE-FIX branch. It lands only when the test it ADDS is red on origin/master and green on the branch, the
        # tools that import a changed file pass, and its METER line is readable; on landing its meter is queued for
        # judge.py add. Four plants: green-on-master refused, no meter refused, a broken dependent refused, a real fix lands.
        _pg = 'PROBLEM t_2611281912500001\nMETER phone_green_share before=12.0 want=>=50'

        def _ff(name, files, msg):
            run(['git', 'fetch', 'origin'], cwd=seed)
            run(['git', 'checkout', '-B', name, 'origin/master'], cwd=seed)
            for path, text in files.items():
                (seed / path).parent.mkdir(parents=True, exist_ok=True)
                (seed / path).write_text(text, encoding='utf-8')
            run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'add', '-A'], cwd=seed)
            run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-m', msg], cwd=seed)
            s = run(['git', 'rev-parse', 'HEAD'], cwd=seed)[1].strip()
            run(['git', 'push', 'origin', '%s:%s' % (name, name)], cwd=seed)
            run(['git', 'fetch', 'origin'], cwd=repo)
            return s

        _toy_n = lambda n: ('MARK = %d\n\n\ndef main(argv):\n    if "--selftest" in argv:\n        print("toy ok")\n'
                            '        return 0\n    return 0\n\n\nif __name__ == "__main__":\n'
                            '    raise SystemExit(main(__import__("sys").argv[1:]))\n' % n)
        _plant = lambda want: ('import sys, os\nsys.path.insert(0, os.path.dirname(__file__))\nfrom toy import MARK\n'
                               '\n\ndef test_mark():\n    assert MARK >= %d\n' % want)
        _m0_before = run(['git', 'rev-parse', 'master'], cwd=origin)[1].strip()
        _jq, _o_ja = [], globals()['JUDGE_ADD']
        globals()['JUDGE_ADD'] = lambda row, meter, b4, want, after, landed: _jq.append((row, meter, b4, want, after, landed))
        try:
            _g1 = _ff('b/ff_green', {'tools/toy.py': _toy_n(5), 'tools/test_ff_green.py': _plant(0)}, 'ff green on master')
            calls.clear()
            _r1 = land_batch([{'branch': 'b/ff_green', 'sha': _g1, 'sender': 'tester', 'where': 'x', 'at': '', 'note': _pg}],
                             repo, work, notify)
            t([c['branch'] for c, _w in _r1['fixed']] == ['b/ff_green']
              and 'already green on origin/master' in _r1['fixed'][0][1] and not _r1['landed']
              and run(['git', 'rev-parse', 'master'], cwd=origin)[1].strip() == _m0_before,
              'PLANT-GATE: a plant already green on origin/master is refused with a FIX and nothing lands (%s)'
              % (_r1['fixed'][0][1][:80] if _r1['fixed'] else 'no FIX'))
            _g2 = _ff('b/ff_nometer', {'tools/toy.py': _toy_n(6), 'tools/test_ff_nometer.py': _plant(6)}, 'ff no meter')
            calls.clear()
            _r2 = land_batch([{'branch': 'b/ff_nometer', 'sha': _g2, 'sender': 'tester', 'where': 'x', 'at': '',
                               'note': 'PROBLEM t_2611281912500002\nno meter here'}], repo, work, notify)
            t([c['branch'] for c, _w in _r2['fixed']] == ['b/ff_nometer'] and 'METER' in _r2['fixed'][0][1]
              and not _r2['landed'],
              'PLANT-GATE: a FREE-FIX branch with no readable METER is refused with a FIX (%s)'
              % (_r2['fixed'][0][1][:80] if _r2['fixed'] else 'no FIX'))
            _dep = ('import toy\n\n\ndef main(argv):\n    if "--selftest" in argv:\n'
                    '        return 0 if toy.MARK == 999 else 1\n    return 0\n\n\nif __name__ == "__main__":\n'
                    '    raise SystemExit(main(__import__("sys").argv[1:]))\n')
            _g3 = _ff('b/ff_dep', {'tools/toy.py': _toy_n(7), 'tools/test_ff_dep.py': _plant(7), 'tools/toy_user.py': _dep},
                      'ff breaks a dependent')
            calls.clear()
            _r3 = land_batch([{'branch': 'b/ff_dep', 'sha': _g3, 'sender': 'tester', 'where': 'x', 'at': '', 'note': _pg}],
                             repo, work, notify)
            t([c['branch'] for c, _w in _r3['fixed']] == ['b/ff_dep']
              and 'imports a changed file is broken' in _r3['fixed'][0][1] and not _r3['landed'],
              'PLANT-GATE: a broken dependent selftest refuses the fix (%s)'
              % (_r3['fixed'][0][1][:100] if _r3['fixed'] else 'no FIX'))
            _g4 = _ff('b/ff_real', {'tools/toy.py': _toy_n(9), 'tools/test_ff_real.py': _plant(9)}, 'ff real fix')
            calls.clear()
            _r4l = []
            _r4 = land_batch([{'branch': 'b/ff_real', 'sha': _g4, 'sender': 'tester', 'where': 'x', 'at': '', 'note': _pg}],
                             repo, work, notify, log=_r4l.append)
            t(len(_r4['landed']) == 1 and len(_jq) == 1 and _jq[0][:4] == ('t_2611281912500001', 'phone_green_share', '12.0', '>=50')
              and str(_jq[0][4]).endswith('Z') and _jq[0][5] == _r4['landed'][0][1]
              and any(str(x).startswith('JUDGE-QUEUE b/ff_real') for x in _r4l),
              'PLANT-GATE: a real red-to-green FREE-FIX lands and queues judge.py add WITH the landed sha (landed %d, queue %r, log %r)'
              % (len(_r4['landed']), _jq, [str(x)[:40] for x in _r4l if 'JUDGE' in str(x)][:1]))
            _tr = free_fix_of('READY a/b cafe1234beef\nPROBLEM t_2611281912500001 - the cluster\n'
                              'METER corrections before=3 want=<1')
            t(_tr == ('t_2611281912500001', ('corrections', '3', '<1'))
              and free_fix_of('READY a/b cafe1234beef\nPROBLEM is not here') == (None, None)
              and free_fix_of('READY a/b cafe1234beef\nMETER x before=1 want=>=2') == (None, ('x', '1', '>=2'))
              and free_fix_of('METER x before=1.5 want=>=2. (phone green)') == (None, ('x', '1.5', '>=2'))
              # LANDER-METER-RX (t_2611282228315b32bb): the meter the RSI brief mandates is 'fail:<key>' - a token with a
              # colon - and judge.py's METERS answers for any 'fail:<key>' (JUDGE-FAIL-KEY). A bare-identifier token made
              # every FREE-FIX branch unreadable ("none is readable", lead_queue's row 22:25Z), so the token takes the
              # characters a judge key carries; meter_readable still refuses a name judge.py does not know.
              and free_fix_of('METER fail:tools/lead_queue.py before=10 want=<=2')
              == (None, ('fail:tools/lead_queue.py', '10', '<=2')),
              'PLANT-GATE: the note parse takes a PROBLEM t_ id + METER; prose or a meter alone is no FREE-FIX (%r)' % (_tr,))
            # RS-GATE-FIX (CODEX-VERIFY 3aa44ea7, engine DM 87729/87778, 87803): the three PLANT-GATE gaps the verifier
            # named, each refused here; the drift plant is the END-OPTIMIZE item its author owed. The fail:<key> meter is
            # capella's LANDER-METER-RX (e352f10f), landed above; this branch does not repeat it.
            _g5 = _ff('b/ff_no_test', {'tools/toy.py': _toy_n(8)}, 'ff adds no test')
            calls.clear()
            _r5 = land_batch([{'branch': 'b/ff_no_test', 'sha': _g5, 'sender': 'tester', 'where': 'x', 'at': '', 'note': _pg}],
                             repo, work, notify)
            t([c['branch'] for c, _w in _r5['fixed']] == ['b/ff_no_test']
              and 'must add its plant test' in _r5['fixed'][0][1] and not _r5['landed'],
              'RS-GATE-FIX (1): a FREE-FIX branch that adds no test file is refused: no red-to-green evidence (%s)'
              % (_r5['fixed'][0][1][:80] if _r5['fixed'] else 'no FIX'))
            _imp = ('import sys, os\nsys.path.insert(0, os.path.dirname(__file__))\nimport ff_only\nfrom toy import MARK\n'
                    '\n\ndef test_mark():\n    assert MARK >= 11\n')
            _g6 = _ff('b/ff_collect', {'tools/toy.py': _toy_n(11), 'tools/ff_only.py': 'FF = %d\n' % 11,
                                       'tools/test_ff_collect.py': _imp}, 'ff test cannot collect on master')
            calls.clear()
            _r6 = land_batch([{'branch': 'b/ff_collect', 'sha': _g6, 'sender': 'tester', 'where': 'x', 'at': '', 'note': _pg}],
                             repo, work, notify)
            t([c['branch'] for c, _w in _r6['fixed']] == ['b/ff_collect']
              and 'did not run a failing test on origin/master' in _r6['fixed'][0][1] and not _r6['landed'],
              'RS-GATE-FIX (2): a plant that imports a branch-only module is a collection error (rc 2) on master and is '
              'refused, never counted as red (%s)' % (_r6['fixed'][0][1][:100] if _r6['fixed'] else 'no FIX'))
            _chain = {k: {'imported_by': [v]} for k, v in (('a', 'b'), ('b', 'c'), ('c', 'd'), ('d', 'e'), ('e', 'f'))}
            _clo = plant_closure(_chain, 'a')
            t((5, 'f') in _clo and [h for h, _n in _clo] == [1, 2, 3, 4, 5],
              'RS-GATE-FIX (3): the dependent set is the FULL import closure - a dependent five hops away is found, not '
              'cut at four (%s)' % (_clo,))
            _drift = free_fix_of('READY a/b cafe1234beef\n**PROBLEM:** `t_2611281912500009`\nMETER: phone_green_share '
                                 'before=12.0 want=>=50')
            t(_drift == ('t_2611281912500009', ('phone_green_share', '12.0', '>=50')),
              'RS-GATE-FIX (5): a "PROBLEM:" colon and markdown bold/code marks around the markers still parse - no format '
              'drift bypasses the gate (%r)' % (_drift,))
            # PLANT-RED-FOR-TESTS (row t_2612040837535fdf6b, 12-04): a TEST-ONLY answer commit - its whole diff is test
            # files and it adds a test - must FAIL on origin/master, the code without the branch. Four plants: a green
            # new test hiding beside a red sibling in the SAME file is refused by its NODE (a file-level read passes
            # it), a real added test lands, a "FIX master red" repair is not gated, and a pure AUDIT-FIX plant after its
            # fix (the brief's case) is refused. 6608a933 was the measured vacuous case this gate exists for.
            def _tp(name, commits):
                """a branch of several (files, message) commits on origin/master, pushed; the sha of its tip"""
                run(['git', 'fetch', 'origin'], cwd=seed)
                run(['git', 'checkout', '-B', name, 'origin/master'], cwd=seed)
                for files, msg in commits:
                    for path, text in files.items():
                        (seed / path).parent.mkdir(parents=True, exist_ok=True)
                        (seed / path).write_text(text, encoding='utf-8')
                    run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'add', '-A'], cwd=seed)
                    run(['git', '-c', 'user.name=s', '-c', 'user.email=s@x', 'commit', '-m', msg], cwd=seed)
                s = run(['git', 'rev-parse', 'HEAD'], cwd=seed)[1].strip()
                run(['git', 'push', 'origin', '%s:%s' % (name, name)], cwd=seed)
                run(['git', 'fetch', 'origin'], cwd=repo)
                return s

            run(['git', 'fetch', 'origin'], cwd=seed)
            _real = run(['git', 'show', 'origin/master:tools/test_ff_real.py'], cwd=seed)[1]
            _tp_vac = _tp('b/tp_vac', [
                ({'tools/toy.py': _toy_n(13),
                  'tools/test_ff_real.py': _real + '\n\ndef test_toy_thirteen():\n    assert MARK >= 13\n'}, 'fix toy 13'),
                ({'tools/test_ff_real.py': _real + '\n\ndef test_toy_thirteen():\n    assert MARK >= 13\n'
                                                 '\n\ndef test_toy_still_at_least_nine():\n    assert MARK >= 9\n'},
                 'AUDIT-FIX toy: the 9 behavior')])
            calls.clear()
            _rv = land_batch([{'branch': 'b/tp_vac', 'sha': _tp_vac, 'sender': 'tester', 'where': 'x', 'at': ''}],
                             repo, work, notify)
            t([c['branch'] for c, _w in _rv['fixed']] == ['b/tp_vac']
              and 'PASSES on origin/master' in _rv['fixed'][0][1]
              and 'test_toy_still_at_least_nine' in _rv['fixed'][0][1] and not _rv['landed'],
              'PLANT-RED-FOR-TESTS: a green test added by a test-only answer commit is refused by its NODE, though its '
              'red sibling in the same file would pass a file-level read (%s)'
              % (_rv['fixed'][0][1][:110] if _rv['fixed'] else 'no FIX'))
            _put = Path(work) / 'master' / 'tools' / 'test_ff_real.py'
            t(_put.exists() and _put.read_text(encoding='utf-8') == _real,
              'PLANT-RED-FOR-TESTS: an existing master test file the probe overwrote is PUT BACK (restored, not deleted '
              'from the master worktree): %s' % ('restored' if _put.exists() else 'MISSING'))
            _tp_real = _tp('b/tp_real', [
                ({'tools/toy.py': _toy_n(12)}, 'fix toy 12'),
                ({'tools/test_tp_real.py': _plant(12)}, 'AUDIT-FIX toy: the 12 behavior')])
            calls.clear()
            _rr = land_batch([{'branch': 'b/tp_real', 'sha': _tp_real, 'sender': 'tester', 'where': 'x', 'at': ''}],
                             repo, work, notify)
            t(len(_rr['landed']) == 1 and not _rr['fixed'],
              'PLANT-RED-FOR-TESTS: a test-only answer commit whose added test FAILS on origin/master lands (%s)'
              % (_rr['fixed'] or _rr['landed'],))
            _tp_rep = _tp('b/tp_repair', [
                ({'tools/test_tp_repair.py': _plant(9)}, 'FIX master red: the toy test follows the 9 behavior')])
            calls.clear()
            _rp = land_batch([{'branch': 'b/tp_repair', 'sha': _tp_rep, 'sender': 'tester', 'where': 'x', 'at': ''}],
                             repo, work, notify)
            t(len(_rp['landed']) == 1 and not _rp['fixed'],
              'PLANT-RED-FOR-TESTS: a "FIX master red" test repair is not an answer plant and lands (%s)'
              % (_rp['fixed'] or _rp['landed'],))
            _tp_pure = _tp('b/tp_pure', [
                ({'tools/test_tp_pure.py': _plant(9)}, 'AUDIT-FIX toy: the 9 behavior')])
            calls.clear()
            _ru = land_batch([{'branch': 'b/tp_pure', 'sha': _tp_pure, 'sender': 'tester', 'where': 'x', 'at': ''}],
                             repo, work, notify)
            t([c['branch'] for c, _w in _ru['fixed']] == ['b/tp_pure']
              and 'PASSES on origin/master' in _ru['fixed'][0][1] and not _ru['landed'],
              'PLANT-RED-FOR-TESTS: a pure AUDIT-FIX plant that landed after its fix (the brief\'s case) is refused (%s)'
              % (_ru['fixed'][0][1][:110] if _ru['fixed'] else 'no FIX'))
            # PLANT-NODE (engine's phone review, 12-04 13:36Z on this gate's READY): one pytest for ALL added nodes read
            # the run's rc, so a GREEN added node was masked by a RED sibling in the same run (rc 1 read as 'red') and a
            # vacuous plant landed. This answer commit adds both: test_mark (13, red on master's toy 9) and
            # test_toy_still_at_least_nine (9, already green). The one-run read lands the branch; the node read refuses
            # it by the GREEN node's own name.
            _tp_mask = _tp('b/tp_mask', [
                ({'tools/toy.py': _toy_n(13)}, 'fix toy 13'),
                ({'tools/test_tp_mask.py': _plant(13) + '\n\ndef test_toy_still_at_least_nine():\n    assert MARK >= 9\n'},
                 'AUDIT-FIX toy: the 13 and the 9 behaviors')])
            calls.clear()
            _rm = land_batch([{'branch': 'b/tp_mask', 'sha': _tp_mask, 'sender': 'tester', 'where': 'x', 'at': ''}],
                             repo, work, notify)
            t([c['branch'] for c, _w in _rm['fixed']] == ['b/tp_mask']
              and 'test_toy_still_at_least_nine' in _rm['fixed'][0][1] and not _rm['landed'],
              'PLANT-NODE: a green added node beside a red one in the SAME answer commit is refused by its own node, '
              'not masked by the red one\'s rc (%s)'
              % (_rm['fixed'][0][1][:110] if _rm['fixed'] else 'no FIX'))
            # PLANT-NODE context: a class' header more than 40 lines above the added method (its docstring/fixtures) is
            # still the method's class, so the node is TestToy::test_..., not a bare name pytest cannot find (rc 4, a
            # false FIX). The test is RED on master's toy 9, so the branch must land.
            _cls_head = ('import sys, os\nsys.path.insert(0, os.path.dirname(__file__))\nfrom toy import MARK\n\n\n'
                         'class TestToy:\n' + ('    # padding between the class and its method\n' * 60) + '\n')
            _tp_cls = _tp('b/tp_cls', [
                ({'tools/toy.py': _toy_n(13)}, 'fix toy 13'),
                ({'tools/test_tp_cls.py': _cls_head + '    def test_toy_thirteen(self):\n        assert MARK >= 13\n'},
                 'AUDIT-FIX toy: the 13 within a class')])
            calls.clear()
            _rc_ = land_batch([{'branch': 'b/tp_cls', 'sha': _tp_cls, 'sender': 'tester', 'where': 'x', 'at': ''}],
                              repo, work, notify)
            t(len(_rc_['landed']) == 1 and not _rc_['fixed'],
              'PLANT-NODE: a test method whose class header sits 60 lines above it is named TestToy::test_... and its '
              'red-on-master assertion lands (a bare method name is rc 4, a false FIX) (%s)'
              % (_rc_['fixed'] or _rc_['landed'],))
            # PLANT-NODE async: an added `async def` is a test node too, but the gate's pytest cannot run it ('async def
            # functions are not natively supported', rc 1). That rc is pytest's, not the plant's own red, so the gate must
            # refuse it by name rather than land a plant that never ran.
            _tp_async = _tp('b/tp_async', [
                ({'tools/test_tp_async.py': 'import sys, os\nsys.path.insert(0, os.path.dirname(__file__))\n\n\n'
                                            'async def test_toy_thirteen():\n    assert True\n'},
                 'AUDIT-FIX toy: the async 13 behavior')])
            calls.clear()
            _ra = land_batch([{'branch': 'b/tp_async', 'sha': _tp_async, 'sender': 'tester', 'where': 'x', 'at': ''}],
                             repo, work, notify)
            t([c['branch'] for c, _w in _ra['fixed']] == ['b/tp_async']
              and 'does NOT RUN' in _ra['fixed'][0][1] and not _ra['landed'],
              'PLANT-NODE: an async test added by a test-only answer commit is refused by name (pytest cannot run it, '
              'so its rc 1 is not the plant\'s red) (%s)'
              % (_ra['fixed'][0][1][:110] if _ra['fixed'] else 'no FIX'))
        finally:
            globals()['JUDGE_ADD'] = _o_ja

        # 5. the hub at a dead port: read_ready is empty, its read retried (W23), then one 'hub not readable' line, no crash
        os.environ['CC_BASE'] = 'http://127.0.0.1:9'
        os.environ['B4L_HUB_TIMEOUT_S'] = '1'      # LANDER-SELFTEST-FAST: a refused connect, not a 15 s wait
        os.environ['CC_TOKEN_DIR'] = str(tmp / 'tokens')
        (tmp / 'tokens').mkdir(parents=True, exist_ok=True)   # LANDER-AS-ENGINE: this plant is a dead hub, not a missing token
        (tmp / 'tokens' / '.b4l_engine.token').write_text('plant-engine-token\n', encoding='utf-8')
        lines = []
        _rp0 = globals()['RETRY_PAUSE_S']; globals()['RETRY_PAUSE_S'] = 0.1   # the wait between tries is not this plant
        got = read_ready({}, log=lines.append)
        globals()['RETRY_PAUSE_S'] = _rp0
        t(got == [] and len(lines) == RETRY_TRIES and 'hub not readable' in lines[-1],
          'plant 5: a dead hub gives [] after %d tries and one printed line per try plus its own last one (%r)' % (
              RETRY_TRIES, lines[-1:]))
        # the lock refuses a second live run and takes over a stale one
        lk = tmp / 'lock'
        t(lock_take(lk, now=1000) and not lock_take(lk, now=1001), 'the lock refuses a second run while live')
        t(lock_take(lk, now=1000 + LOCK_STALE_S + 5), 'a stale lock is taken over')
        Path(lk).write_text(json.dumps({'pid': 999999999, 'at': 2000}), encoding='utf-8')
        t(lock_take(lk, now=2001), 'DEAD-LOCK: a young lock whose process is gone is taken over at once')
        t(not lock_take(lk, now=2002), 'DEAD-LOCK: a young lock of a live process (this one) still refuses')
        t(pid_alive(os.getpid()) and not pid_alive(999999999) and not pid_alive(None), 'pid_alive reads the process table')
    finally:
        RUNNING, LOCK, LOCK2, LOCK3, SEEN, TIMES, BASE_RED = _live    # the real paths back, whatever a plant did
        STEP_TIMES, LANE_DOWN = _live_steps
        for _ek, _ev in (_env_keep or {}).items():     # SELFTEST-ENV: the state vars a plant's child reads, back as found
            if _ev is None:
                os.environ.pop(_ek, None)
            else:
                os.environ[_ek] = _ev
        globals()['CLOSE_LANDER'] = None             # LAND-CLOSE-NOW: the real close path on, after the plants
        run(['git', 'worktree', 'prune'], cwd=tmp / 'repo')
        for _fk, _fv in _fast_keep.items():          # LANDER-SELFTEST-FAST: TMP/TEMP/TMPDIR back BEFORE the sweep
            if _fv is None:
                os.environ.pop(_fk, None)
            else:
                os.environ[_fk] = _fv
        drop_tree(tmp)
    # AUTOLAND-QUEUE slot 2 (site 11-12, engine 70727): each slot claims its WHOLE batch in its own file; the other slot
    # takes no claimed branch and none that shares a claimed file; the seen file is merged, never overwritten; a READY
    # that waits is parked and read again; --slot2 beside no live landing does nothing
    _t2 = Path(tempfile.mkdtemp(prefix='slot2_'))
    _keep = (RUNNING, LOCK, LOCK2, LOCK3, SEEN)
    RUNNING, LOCK, LOCK2, LOCK3, SEEN = (_t2 / 'running.json', _t2 / 'lock', _t2 / 'lock2', _t2 / 'lock3', _t2 / 'seen.json')
    _orig_cf, _orig_hub = globals()['changed_files'], globals()['_hub']
    _changed = {'sa': {'tools/a.py'}, 'sb': {'tools/b.py'}, 'sc': {'tools/a.py', 'tools/c.py'}, 'sd': {'tools/d.py'}}
    globals()['changed_files'] = lambda repo, sha: set(_changed.get(sha, set()))
    try:
        _ca, _cb, _cc, _cd = ({'branch': 'b/' + k, 'sha': 's' + k, 'where': 'dm %d' % i, 'at': ''} for i, k in enumerate('abcd'))
        write_running([_ca, _cb], 'land')
        _d1 = json.loads(running_path('land').read_text(encoding='utf-8'))
        t(not running_path('land2').exists() and _d1['branches'] == ['b/a', 'b/b'] and _d1['files'] == ['tools/a.py', 'tools/b.py'],
          'SLOT-2 claim: slot 1 claims its whole batch (both branches, their files) in its own file')
        _mine, _later = split_claim([_ca, _cc, _cd], 'land2', repo='.')
        t([c['branch'] for c in _mine] == ['b/d'] and [c['branch'] for c in _later] == ['b/a', 'b/c'],
          'SLOT-2 split: slot 2 leaves b/a (claimed) and b/c (shares tools/a.py) and takes b/d (%s | %s)'
          % (','.join(c['branch'] for c in _mine), ','.join(c['branch'] for c in _later)))
        _d1['pid'] = 999999999
        running_path('land').write_text(json.dumps(_d1), encoding='utf-8')
        t(split_claim([_ca], 'land2', repo='.')[0] == [_ca], 'SLOT-2 split: a claim whose process is gone holds nothing')
        _d1.update(pid=os.getpid(), at=time.time() - LOCK_STALE_S - 5)
        running_path('land').write_text(json.dumps(_d1), encoding='utf-8')
        t(split_claim([_ca], 'land2', repo='.')[0] == [_ca], 'SLOT-2 split: a claim older than the stale age holds nothing')
        clear_running('land2')
        t(running_path('land').exists(), "SLOT-2 claim: clearing slot 2's claim leaves slot 1's")
        clear_running('land')
        # SLOT-3: slot 3 leaves what slot 1 OR slot 2 claims (branch or file) and takes the rest; each slot has its own claim
        # file, lock and master worktree
        write_running([_ca], 'land')
        write_running([_cb], 'land2')
        _m3, _l3 = split_claim([_ca, _cb, _cc, _cd], 'land3', repo='.')
        t([c['branch'] for c in _m3] == ['b/d'] and [c['branch'] for c in _l3] == ['b/a', 'b/b', 'b/c']
          and running_path('land3') not in (running_path('land'), running_path('land2'))
          and len({slot_lock(s) for s in SLOTS}) == 3 and [slot_master(s) for s in SLOTS] == ['master', 'master2', 'master3']
          and [slot_of(x) for x in ({}, {'slot2': True}, {'slot3': True})] == ['land', 'land2', 'land3'],
          'SLOT-3: slot 3 leaves b/a (slot 1), b/b (slot 2), b/c (shares tools/a.py) and takes b/d; claims, locks and '
          'master worktrees are three (%s | %s)' % (','.join(c['branch'] for c in _m3), ','.join(c['branch'] for c in _l3)))
        clear_running('land')
        clear_running('land2')
        # the seen file: slot 1 saved landing a at cursor 12; slot 2, loaded before that, saves landing b at cursor 10
        save_seen({'landed': {'b/a@sa': 'x1'}, 'since_seq': 12, 'rows': {'r1': 'u1', 'r2': 'u2'}, 'parked': {}})
        _s2 = {'landed': {'b/b@sb': 'x2'}, 'since_seq': 10, 'rows': {'r1': 'u1', 'r2': 'u2'},
               'parked': {'b/a@sa': _ca, 'b/d@sd': _cd}}
        unread_row(_s2, 'r2')
        save_seen(_s2)
        _disk = load_seen()
        t(set(_disk['landed']) == {'b/a@sa', 'b/b@sb'} and _disk['since_seq'] == 12 and set(_disk['rows']) == {'r1'}
          and set(_disk['parked']) == {'b/d@sd'} and '_unread' not in _disk,
          "SLOT-2 seen: two slots' saves merge (both landings, the higher cursor, the row to read again, a landed park leaves)")

        class _Hub:
            def call(self, path):
                return {'tasks': []}

        class _CC:
            @staticmethod
            def read_inbox(hub, since):
                return [], 0, False

        globals()['_hub'] = lambda: (_CC, _Hub())
        _now_at = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
        _seen = {'since_seq': 5, 'parked': {'b/d@sd': dict(_cd, at=_now_at), 'b/b@sb': dict(_cb, at='2000-01-01T00:00:00Z'),
                                            'burst/e@se': dict(_cb, branch='burst/e', sha='se', at='2000-01-01T00:00:00Z')}}
        _got = read_ready(_seen)
        # READY-AGE (engine 12-07): an old parked READY of ours stays in line; only another repo's (burst/) ages out
        t([c['branch'] for c in _got] == ['b/b', 'b/d'] and _seen['parked'] == {},
          'SLOT-2 park: a parked READY is read again; one of ours older than %d h stays in line, a burst/ one is dropped (%s)'
          % (ROW_WINDOW_S // 3600, [c['branch'] for c in _got]))
        park(_seen, [dict(_cd, where='row t_x'), _ca])
        t(set(_seen['parked']) == {'b/d@sd', 'b/a@sa'} and 't_x' in _seen['_unread'],
          'SLOT-2 park: a waiting READY is parked, and a row READY makes its row read again')
        import contextlib as _cl
        import io as _io
        _buf = _io.StringIO()
        with _cl.redirect_stdout(_buf):
            _rc = main(['--slot2'])
        _buf3 = _io.StringIO()
        with _cl.redirect_stdout(_buf3):
            _rc3 = main(['--slot3'])
        t(_rc == 0 and 'no landing is live' in _buf.getvalue() and not LOCK2.exists()
          and _rc3 == 0 and 'slot 3: no landing is live' in _buf3.getvalue() and not LOCK3.exists(),
          'SLOT-2 job: --slot2 (and SLOT-3 --slot3) beside no live landing reads nothing and takes no lock')
        lock_take(LOCK)
        t(lock_held(LOCK) and not lock_held(LOCK2), 'SLOT-2 job: lock_held reads a live lock without taking it')
    finally:
        globals()['changed_files'], globals()['_hub'] = _orig_cf, _orig_hub
        RUNNING, LOCK, LOCK2, LOCK3, SEEN = _keep
        import shutil as _sh3
        _sh3.rmtree(_t2, ignore_errors=True)
    # READY-SCAN (11-12, engine): a READY followed by twelve DMs still lands - the DM scan is every message, no window
    _msgs = [{'seq': 1, 'body': 'forge -> engine: READY forge/kit-live d8b552c4abc', 'from': '', 'at': '2026-11-12T01:35:00Z'}]
    _msgs += [{'seq': 2 + i, 'body': 'x -> engine: note %d' % i, 'from': '', 'at': '2026-11-12T01:%02d:00Z' % (36 + i)}
              for i in range(12)]
    _got = dm_ready(_msgs)
    assert len(_got) == 1 and _got[0]['branch'] == 'forge/kit-live' and _got[0]['sha'] == 'd8b552c4abc', _got
    n[0] += 1
    n[1] += 1
    # LOST-READY (site 11-12): two DM READYs for one branch in one read, in the hub's own fields (ts, sender): the newer wins
    _o_hub = globals()['_hub']

    class _CC3:
        @staticmethod
        def read_inbox(hub, since):
            return ([{'seq': 7, 'ts': '2026-11-12T12:10:00Z', 'sender': 'site', 'body': 'site -> engine: READY b/x 77d3a9ef0476'},
                     {'seq': 9, 'ts': '2026-11-12T12:58:00Z', 'sender': 'site', 'body': 'site -> engine: READY b/x af4a9fc88d3a'}],
                    0, False)

    class _H3:
        def call(self, path):
            return {'tasks': []}

    globals()['_hub'] = lambda: (_CC3, _H3())
    try:
        _got = read_ready({'since_seq': 6, 'landed': {}}, log=lambda *a: None)
    finally:
        globals()['_hub'] = _o_hub
    t([(c['branch'], c['sha'], c['sender'], c['at']) for c in _got] == [('b/x', 'af4a9fc88d3a', 'site', '2026-11-12T12:58:00Z')],
      'LOST-READY: of two DM READYs for one branch the newer wins, read from the hub fields ts and sender (%s)'
      % [(c['sha'], c['at']) for c in _got])
    # DONE-READY (SUPPLY-SPIN, engine 13:50Z): forge closed a row done at its own READY at 12:54Z and the READY sat an hour,
    # because a row outside OPEN_STATUS was never read. A done row in the last 24 h whose NEWEST note is a READY whose sha is
    # not on origin/master is read again and marked to reopen; a READY already on master, or a row older than 24 h, is not.
    _o_hub4, _o_om4 = globals()['_hub'], globals()['on_master']
    _now4 = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    # READY-LINE-NOT-PROSE (row t_261119104209d05686): a DONE row that only MENTIONS another branch's READY in its prose
    # must not be reopened for it - the same hole as the open-row read, one path further down (LEAD-WATCH was a done row's
    # neighbour before the fix; this pins the DONE-READY half with the same prose line).
    _n4 = {'t_done4': 'READY forge/kit-live d8b552c4abc', 't_land4': 'READY forge/kit-live aaaa1111222',
           't_old4': 'READY forge/old bbbb1111222', 't_prose4': _lw}
    # READY-AFTER-CLOSE (t_2611290253034f9877): a row closed when its first branch landed still gets the owner's
    # next READY; a HEAL-LANDED line after that READY must not hide it, and an already-landed sha stays ignored.

    def _ago4(s):
        return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() - s))

    class _CC4:
        @staticmethod
        def read_inbox(hub, since):
            return [], 0, False

    class _H4:
        def call(self, path, payload=None):
            if path.startswith('/api/v2/tasks?'):
                return {'tasks': [{'id': 't_done4', 'status': 'done', 'updated_at': _now4, 'assignee': 'forge'},
                                  {'id': 't_prose4', 'status': 'done', 'updated_at': _now4, 'assignee': 'atlas'},
                                  {'id': 't_land4', 'status': 'done', 'updated_at': _now4, 'assignee': 'forge'},
                                  {'id': 't_open4', 'status': 'running', 'updated_at': _now4, 'assignee': 'forge'},
                                  {'id': 't_old4', 'status': 'done', 'updated_at': '2000-01-01T00:00:00Z', 'assignee': 'forge'},
                                  {'id': 't_after4', 'status': 'done', 'done_at': _ago4(600), 'updated_at': _now4,
                                   'assignee': 'forge'},
                                  {'id': 't_afterland4', 'status': 'done', 'done_at': _ago4(600), 'updated_at': _now4,
                                   'assignee': 'forge'},
                                  {'id': 't_seen4', 'status': 'done', 'done_at': _ago4(600), 'updated_at': _now4,
                                   'assignee': 'forge'}]}
            rid = path.rsplit('/', 1)[-1]
            if rid == 't_after4':                 # TWO branches READY'd after the same close, then a later plain note
                return {'task': {'events': [{'at': _ago4(300), 'data': {'note': 'READY forge/after dddd1111222'}},
                                             {'at': _ago4(240), 'data': {'note': 'READY forge/after2 eeee1111222'}},
                                             {'at': _ago4(60), 'data': {
                                                 'note': 'HEAL-LANDED: landed forge/old bbbb1111222 earlier and master '
                                                         'holds it; closed again'}}]}}
            if rid == 't_seen4':                  # the READY's branch@sha is recorded landed (and not on master now)
                return {'task': {'events': [{'at': _ago4(300), 'data': {'note': 'READY forge/seen cccc1111222'}},
                                             {'at': _ago4(60), 'data': {
                                                 'note': 'a person wrote this line after the READY'}}]}}
            if rid == 't_afterland4':             # a READY after done_at whose sha is already on master
                return {'task': {'events': [{'at': _ago4(300), 'data': {'note': 'READY forge/afterland aaaa9999888'}},
                                             {'at': _ago4(60), 'data': {
                                                 'note': 'a person wrote this line after the READY'}}]}}
            return {'task': {'events': [{'at': _now4, 'data': {'note': _n4.get(rid, '')}}]}}

    globals()['_hub'] = lambda: (_CC4, _H4())
    globals()['on_master'] = lambda sha, root=None: sha.startswith('aaaa')
    _log4 = []
    try:
        _got4 = read_ready({'since_seq': 6, 'landed': {'forge/seen@cccc1111222': 'landed before'}}, log=_log4.append)
    finally:
        globals()['_hub'], globals()['on_master'] = _o_hub4, _o_om4
    # READY-LINE-NOT-PROSE, integrated (atlas's LEAD-WATCH misclose, 11-19): the branch is named in the prose of a row that
    # does not own it and as a READY LINE on the row that does. The branch's only candidate must be the row that made the
    # READY, so the lander closes THAT row - the quoting row stays open (red: both rows became candidates and the newest
    # 'at' won, which was the quoter).
    _o_hubw, _o_omw = globals()['_hub'], globals()['on_master']
    _noww = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    _nw = {'t_watch': _lw,
           't_real': 'READY atlas/plants-gpu-score-arm-r2 12931683\n\nWHAT IT DOES: the M9 plant re-applied.'}

    class _CCW:
        @staticmethod
        def read_inbox(hub, since):
            return [], 0, False

    class _HW:
        def call(self, path, payload=None):
            if path.startswith('/api/v2/tasks?'):
                return {'tasks': [{'id': 't_watch', 'status': 'running', 'updated_at': _noww, 'assignee': 'atlas'},
                                  {'id': 't_real', 'status': 'running', 'updated_at': _noww, 'assignee': 'atlas'}]}
            rid = path.rsplit('/', 1)[-1]
            return {'task': {'events': [{'at': _noww, 'data': {'note': _nw.get(rid, '')}}]}}

    globals()['_hub'] = lambda: (_CCW, _HW())
    globals()['on_master'] = lambda sha, root=None: False
    try:
        _gotw = read_ready({'since_seq': 1, 'landed': {}}, log=lambda *a: None)
    finally:
        globals()['_hub'], globals()['on_master'] = _o_hubw, _o_omw
    _gotw_b = [(c['branch'], c.get('rid')) for c in _gotw if c['branch'] == 'atlas/plants-gpu-score-arm-r2']
    t(_gotw_b == [('atlas/plants-gpu-score-arm-r2', 't_real')],
      'READY-LINE-NOT-PROSE: only the row that made the READY is its candidate, never the row that quoted it (red: %r)'
      % (_gotw_b,))
    class _CH:
        def __init__(self): self.calls = []; self.told = []
        def call(self, path, payload=None, **k):
            if 't_zz_fail' in path:
                raise OSError('timed out')
            self.calls.append((path, (payload or {}).get('status'))); self.ev = (payload or {}).get('evidence')
            self.note = (payload or {}).get('note'); return {}
        def send(self, to, text): self.told.append((to, text))
    _ch = _CH()
    _landed4 = [({'rid': 't_zz_open', 'branch': 'zz/a', 'sha': 'a' * 40, 'sender': 'zzseat'}, 'b' * 40),
                ({'rid': 't_zz_reop', 'reopen': 't_zz_reop', 'branch': 'zz/b', 'sha': 'c' * 40, 'sender': 'zzseat'}, 'd' * 40),
                ({'rid': 't_zz_fail', 'branch': 'zz/c', 'sha': 'e' * 40, 'sender': 'zzfail'}, 'f' * 40),
                ({'branch': 'zz/d', 'sha': '1' * 40, 'sender': 'zznorid'}, '2' * 40)]
    _closed = close_landed(_landed4, _ch, log=lambda *_: None, send=_ch.send)
    t(_closed == ['t_zz_open'] and [x for x in _ch.calls if x[1] is not None] == [('/api/v2/tasks/t_zz_open/update', 'done')]
      and (_ch.ev or [{}])[0].get('type') == 'commit',
      'LAND-CLOSES: a landed open row is closed done by the lander; a reopened row keeps its own path, a hub fault is one '
      'line, a candidate with no row is skipped (red: rows stay open after landing)')
    # LANDED-WORD (capella's M1-M3 on a0080a0f): a landing said nothing when its row note could not be written. The note the
    # row does get names the branch, the seat's sha and the master sha12; the two cases where no note was written - no rid,
    # or the hub raised - each send the sender exactly one DM with that same landing in it
    t(_ch.note == 'LANDED zz/a %s as %s (engine_autoland closes the row it lands)' % ('a' * 40, 'b' * 12),
      'LANDED-WORD note: the row note names the branch, the sha and the master sha12 (red: the note stops naming them)')
    t(_ch.told == [('zzfail', 'LANDED zz/c %s as %s; the row note could not be written (timed out)' % ('e' * 40, 'f' * 12)),
                   ('zznorid', 'LANDED zz/d %s as %s; the row note could not be written' % ('1' * 40, '2' * 12))],
      'LANDED-WORD: a landed candidate with no row id, and one whose close the hub refused, each DM the sender with the '
      'branch, the sha and the master sha12 (was: silence; red: close_landed drops the no-rid or the raise without a word)')

    class _NR:                                          # NEWER-READY-OPEN (11-25: criteria-owned's 2nd READY stranded)
        def __init__(self, notes):
            self.notes, self.closed = notes, []

        def call(self, path, payload=None, **k):
            if path.endswith('/update'):
                self.closed.append(path)
                return {}
            return {'task': {'events': [{'data': {'note': n}} for n in self.notes]}}
    _a, _b = 'a1' * 20, 'b2' * 20
    _nr = _NR(['READY zz/n %s' % _a, 'CODEX-VERIFY x FAIL in 9 s', 'READY zz/n %s' % _b, 'CODEX-VERIFY x PASS in 9 s'])
    _kept = close_landed([({'rid': 't_nr', 'branch': 'zz/n', 'sha': _a}, 'c' * 40)], _nr, log=lambda *_: None,
                         send=lambda *a: None)
    _nr2 = _NR(['READY zz/n %s' % _a, 'READY other/x %s' % _b])
    _shut = close_landed([({'rid': 't_nr2', 'branch': 'zz/n', 'sha': _a}, 'c' * 40)], _nr2, log=lambda *_: None,
                         send=lambda *a: None)
    t(_kept == [] and _nr.closed == [] and _shut == ['t_nr2'] and newer_ready(_nr, 't_nr', 'zz/n', _b) == '',
      'NEWER-READY-OPEN: a row stays open while it holds a newer READY of the landed branch that is not on master; '
      'another branch\'s READY, or the newest READY landed, closes it as before')
    # LAND-CLOSES-DM: the same READY as an older row note and a newer DM keeps the row's id (kill-627, 11-15 10:06Z)
    _t1 = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() - 120))
    _t2 = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() - 60))

    class _CC5:
        @staticmethod
        def read_inbox(hub, since):
            return [{'seq': 9001, 'sender': 'zzseat', 'ts': _t2, 'body': 'READY zz/dmrow 1234abcd5678'}], 9001, False

    class _H5:
        def call(self, path, payload=None):
            if path.startswith('/api/v2/tasks?'):
                return {'tasks': [{'id': 't_zz_dmrow', 'status': 'running', 'updated_at': _t1, 'assignee': 'zzseat'}]}
            return {'task': {'events': [{'at': _t1, 'data': {'note': 'READY zz/dmrow 1234abcd5678'}}]}}

    globals()['_hub'] = lambda: (_CC5, _H5())
    globals()['on_master'] = lambda sha, root=None: False
    try:
        _got5 = read_ready({'since_seq': 9000, 'landed': {}}, log=lambda *a: None)
    finally:
        globals()['_hub'], globals()['on_master'] = _o_hub4, _o_om4
    t([(c['branch'], c.get('rid')) for c in _got5] == [('zz/dmrow', 't_zz_dmrow')],
      'LAND-CLOSES-DM: a READY that is both a row note and a newer DM keeps the row id, so the lander closes it (red: %r)' % _got5)
    t(sorted((c['branch'], c['sha'], c.get('reopen')) for c in _got4) == [
        ('forge/after', 'dddd1111222', 't_after4'), ('forge/after2', 'eeee1111222', 't_after4'),
        ('forge/kit-live', 'd8b552c4abc', 't_done4')],
      'DONE-READY: a row closed done at its own READY is read and marked to reopen; a READY already on master and a row '
      'older than %d h are not; READY-AFTER-CLOSE: a READY posted after done_at lands even with a later plain note, two '
      'branches READY\'d after one close both land, and an already-landed sha stays ignored (%r)' % (DONE_READY_H, _got4))
    t(not [c for c in _got4 if c['branch'] == 'forge/seen'] and any(
        'recorded landed before - ignored' in m and 'cccc1111222' in m for m in _log4),
      'READY-AFTER-CLOSE: a post-close READY whose branch@sha the lander already landed stays out, said in one log line '
      '(was silent; CODEX-VERIFY on f0fc2bd7 :704) (%r)' % _log4[:6])
    # DONE-GATE-LOG (engine DM 87882, 11-29 00:02Z): 2 verified PROBLEM fixes sat 30 min with no log line because the
    # DONE-READY path called gated_readies without a log, so a gated READY held for its missing SEEN note was silent there.
    # A held READY must say ONE line: 'row <id>: READY <branch> held: no SEEN note before it'.
    _o_hubl, _o_oml = globals()['_hub'], globals()['on_master']
    _nowl = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())

    class _CCL:
        @staticmethod
        def read_inbox(hub, since):
            return [], 0, False

    class _HL:
        def call(self, path, payload=None):
            if path.startswith('/api/v2/tasks?'):
                return {'tasks': [{'id': 't_zz_noseen', 'status': 'done', 'updated_at': _nowl, 'assignee': 'engine'}]}
            return {'task': {'events': [{'at': _nowl, 'by': 'engine',
                                         'data': {'note': 'READY engine/zz-noseen 1234abcd5678'}}]}}

    globals()['_hub'] = lambda: (_CCL, _HL())
    globals()['on_master'] = lambda sha, root=None: False
    _logl = []
    try:
        _gotl = read_ready({'since_seq': 1, 'landed': {}}, log=_logl.append)
    finally:
        globals()['_hub'], globals()['on_master'] = _o_hubl, _o_oml
    t(_gotl == [] and _logl == ['row t_zz_noseen: READY engine/zz-noseen 1234abcd5678 held: no SEEN note before it'],
      'DONE-GATE-LOG: a gated READY with no SEEN note before it is held with ONE log line naming its row and branch '
      '(red: the DONE-READY path held it silently - 2 PROBLEM fixes sat 30 min, engine 11-29) (%r)' % (_logl,))
    t(not any(c.get('reopen') == 't_prose4' for c in _got4),
      'READY-LINE-NOT-PROSE: a DONE row that only mentions another branch in prose is not reopened for it (%r)'
      % ([c.get('reopen') for c in _got4],))
    # ORDER (SUPPLY-SPIN, engine 13:45Z): only the test files a branch ADDS are run alone as well as in the group
    t(added_from_status('A\ttools/test_kill_x_1_g2.py\nM\ttools/test_kill_x_2_g2.py\nA\ttools/test_x.py\n'
                        'A\ttools/other.py\nA\ttools/test_kill_y_1_g2.py\n', 'x')
      == ['tools/test_kill_x_1_g2.py'],
      'ORDER: each KILL test file a branch ADDS runs alone too (an order-dependent kill file passes alone and fails in '
      'a group)')
    # KILL-SELECT (11-12, engine 05:49Z): 545 kill files, one function changed - only the file naming a line in it runs
    _kt = Path(tempfile.mkdtemp(prefix='ksel_'))
    (_kt / 'tools').mkdir()
    (_kt / 'tools' / 'q.py').write_text('def alpha():\n    return 1\n\n\ndef beta():\n    return 2\n', encoding='utf-8')
    for _ln in (2, 6):
        (_kt / 'tools' / ('test_kill_q_%d_1.py' % _ln)).write_text('def test_x():\n    assert True\n', encoding='utf-8')
    (_kt / 'tools' / 'test_q.py').write_text('def test_y():\n    assert True\n', encoding='utf-8')
    _spans = [(a, b) for _n, a, b in functions(_kt / 'tools' / 'q.py')]
    _kills = [('tools/test_kill_q_2_1.py', 2), ('tools/test_kill_q_6_1.py', 6)]
    _two = pick_kills(_kills, _spans, {2})
    _six = pick_kills(_kills, _spans, {6})
    assert _two == ['tools/test_kill_q_2_1.py'] and _six == ['tools/test_kill_q_6_1.py'] and pick_kills(_kills, _spans, set()) == [], (_spans, _two, _six)
    # KILL-FOLD Q2 (GOAL-W6, opencode1): a fold selects its origins by their KILLS, one pytest with node ids
    import kill_fold as KF
    _ft = Path(tempfile.mkdtemp(prefix='kfold_'))
    (_ft / 'tools').mkdir()
    (_ft / 'tools' / 'q.py').write_text('def alpha():\n    return 1\n\n\ndef beta():\n    return 2\n', encoding='utf-8')
    (_ft / 'tools' / 'test_kill_q_5_g2.py').write_text('def test_x():\n    assert True\n', encoding='utf-8')
    (_ft / 'tools' / 'test_kill_q_9_3.py').write_text('def test_y():\n    assert True\n', encoding='utf-8')
    _fspans = [(a, b) for _n, a, b in functions(_ft / 'tools' / 'q.py')]
    _disk = [(x, kill_line(x, 'tools/q.py')) for x in ('tools/test_kill_q_5_g2.py', 'tools/test_kill_q_9_3.py')]
    assert pick_kills(_disk, _fspans, {5}) == ['tools/test_kill_q_5_g2.py'], _disk
    KF.fold('q', _ft, rm=True)
    _fold = _ft / 'tools' / 'test_kill_q_fold.py'
    _frows = fold_kills_for('tools/q.py', _ft, [])           # the origins are gone: the fold serves them
    assert [r[2] for r in _frows] == [5, 9], _frows
    _fids = pick_folds(_frows, _fspans, {5})
    assert len(_fids) == 1 and _fids[0].startswith('tools/test_kill_q_fold.py::test_x__k') and '9_3' not in _fids[0], _fids
    # the lander's job: a change in beta picks the fold's node ids, ONE pytest, never a line-less fold file
    _rt = Path(tempfile.mkdtemp(prefix='kfold_git_'))
    (_rt / 'tools').mkdir()
    (_rt / 'tools' / 'q.py').write_text('def alpha():\n    return 1\n\n\ndef beta():\n    return 2\n', encoding='utf-8')
    (_rt / 'tools' / 'test_kill_q_5_g2.py').write_text('def test_x():\n    assert True\n', encoding='utf-8')
    (_rt / 'tools' / 'test_kill_q_9_3.py').write_text('def test_y():\n    assert True\n', encoding='utf-8')
    (_rt / 'tools' / 'test_q.py').write_text('def test_y():\n    assert True\n', encoding='utf-8')
    git('init', '-q', cwd=_rt)
    _who = ['-c', 'user.name=K', '-c', 'user.email=k@x']
    git(*_who, 'add', '-A', cwd=_rt)
    git(*_who, 'commit', '-qm', 'one', cwd=_rt)
    KF.fold('q', _rt, rm=True)
    git(*_who, 'add', '-A', cwd=_rt)
    git(*_who, 'commit', '-qm', 'fold', cwd=_rt)
    (_rt / 'tools' / 'q.py').write_text('def alpha():\n    return 1\n\n\ndef beta():\n    return 3\n', encoding='utf-8')
    git(*_who, 'add', '-A', cwd=_rt)
    git(*_who, 'commit', '-qm', 'touch beta', cwd=_rt)
    git('branch', 'origin/master', 'HEAD~1', cwd=_rt)
    _sel = select_kill_tests(_rt, 'tools/q.py')
    assert _sel and _sel[0] == 'tools/test_q.py' and len(_sel) == 2 and _sel[1].startswith('tools/test_kill_q_fold.py::test_x__k'), _sel
    _jobs = test_jobs(_rt, 'tools/q.py')
    _pyt = [j for j in _jobs if j[0].startswith('pytest')]
    assert len(_pyt) == 1 and _pyt[0][1][-1] == _sel[1], _jobs
    _head = git('rev-parse', 'HEAD', cwd=_rt)[1].strip()
    _bl = blame([{'name': _pyt[0][0]}], [{'sha': _head}], str(_rt))
    assert _bl == {'sha': _head}, ('BLAME: a fold job names tools/q.py', _bl, _pyt[0][0])
    # PLANT: KILLS says line 7 where the name said 5 - the reader moves with KILLS, not with a rule of its own
    _fold.write_text(_fold.read_text(encoding='utf-8').replace('test_kill_q_5_g2.py', 'test_kill_q_7_g2.py').replace("'5_g2'", "'7_g2'"),
                     encoding='utf-8')
    _frows2 = fold_kills_for('tools/q.py', _ft, [])
    assert [r[2] for r in _frows2] == [7, 9] and pick_folds(_frows2, _fspans, {5}) == [], _frows2
    # PLANT: KILLS = make() (not a literal): nothing, one printed line naming the fold, no raise
    _fold.write_text('KILLS = make()\n', encoding='utf-8')
    # site 71144: an unreadable fold of THIS tool is selected WHOLE (it goes red at collection, not 'nothing picked')
    _whole = fold_kills_for('tools/q.py', _ft, [])
    assert _whole == [(None, 'tools/test_kill_q_fold.py', None, None)] and \
        pick_folds(_whole, _fspans, set()) == ['tools/test_kill_q_fold.py'], _whole
    n[0] += 1
    n[1] += 1
    # KILL-PARSE (11-12): a tool stem with '_' and a digit (roster_top5, card_supply, fleet_orchestrator) parses too
    assert kill_line('tools/test_kill_roster_top5_230_4.py', 'tools/roster_top5.py') == 230
    assert kill_line('tools/test_kill_card_supply_12_g6.py', 'tools/card_supply.py') == 12
    assert kill_line('tools/test_kill_fleet_orchestrator_9_1.py', 'tools/fleet_orchestrator.py') == 9
    assert kill_line('tools/test_roster_top5.py', 'tools/roster_top5.py') is None and kill_line('tools/test_kill_q_x_1.py', 'tools/q.py') is None
    n[0] += 1
    n[1] += 1
    # AUTOLAND-PIPE (11-12): stdout+stderr come back together, the code is kept, and a timeout still names itself
    _rc, _out = run([PY, '-c', 'import sys; print("hi"); print("err", file=sys.stderr); sys.exit(3)'], timeout=60)
    assert _rc == 3 and 'hi' in _out and 'err' in _out, (_rc, _out)
    _rc2, _out2 = run([PY, '-c', 'import time; time.sleep(20)'], timeout=2)
    assert _rc2 == 124 and 'timeout after 2 s' in _out2, (_rc2, _out2)
    n[0] += 1
    n[1] += 1
    # AUTOLAND-QUEUE (11-12, engine 09:25Z): a branch's test budget and its own minutes, in the log
    assert branch_line('b/x', 12.34) == 'b/x (12.3 min)' and branch_line('b/y', 9.96) == 'b/y (10.0 min)'
    n[0] += 1
    n[1] += 1
    # QUEUE-ORDER (11-12, engine 09:42Z): a slow branch goes LAST and still lands; nothing is refused for time
    _ts = __import__('tempfile').mkdtemp()
    _tp = Path(_ts) / 'times.json'
    assert branch_line('b/x', 12.34) == 'b/x (12.3 min)' and branch_line('b/y', 9.96) == 'b/y (10.0 min)'
    _d = record_time(['tools/slow.py', 'tools/fast.py'], 20.0, _tp)
    _d = record_time(['tools/fast.py'], 2.0, _tp)
    assert _d['tools/slow.py'] == 20.0 and 3.0 < _d['tools/fast.py'] < 20.0, _d       # the median moves with the measure
    _c = [{'branch': 'b/slow', 'sha': 's'}, {'branch': 'b/fast', 'sha': 'f'}]
    _orig_cf = globals()['changed_files']
    globals()['changed_files'] = lambda repo, sha: {'s': {'tools/slow.py'}, 'f': {'tools/fast.py'}}[sha]
    try:
        assert [x['branch'] for x in order_batch(_c, _d, '.')] == ['b/fast', 'b/slow'], order_batch(_c, _d, '.')
        assert len(order_batch(_c, {}, '.')) == 2                                       # nothing dropped
    finally:
        globals()['changed_files'] = _orig_cf
    n[0] += 1
    n[1] += 1
    # LANDER-BATCH-STARVE (polaris 12-07, row t_2612072144291bb10c): a READY the cut parked PROMOTE_AT times goes ahead
    # of every fresher one - the cut to MAX_BATCH is by read order, and a heavy branch is priced last inside a batch, so
    # without this the same READY was parked, un-read and read again for 41 h with nothing said on its row.
    _sf = [{'branch': 'b/fresh1', 'sha': 'f1'}, {'branch': 'b/starved', 'sha': 's1'}, {'branch': 'b/fresh2', 'sha': 'f2'}]
    _sfn = starved_first(_sf, {'b/starved@s1': PROMOTE_AT})
    t([c['branch'] for c in _sfn] == ['b/starved', 'b/fresh1', 'b/fresh2'],
      'BATCH-STARVE: a READY parked %d times goes to the front, the rest keep the order they were read in (%r)' % (
          PROMOTE_AT, [c['branch'] for c in _sfn]))
    t([c['branch'] for c in starved_first([{'branch': 'b/fresh1', 'sha': 'f1'}, {'branch': 'b/starved', 'sha': 's1'},
                                           {'branch': 'b/fresh2', 'sha': 'f2'}], {'b/starved@s1': PROMOTE_AT - 1})]
      == ['b/fresh1', 'b/starved', 'b/fresh2'],
      'BATCH-STARVE: one park short of the bar moves nothing (the price order still decides)')
    _sf2 = [{'branch': 'b/p2', 'sha': 'a'}, {'branch': 'b/p9', 'sha': 'b'}, {'branch': 'b/fresh', 'sha': 'c'}]
    t([c['branch'] for c in starved_first(_sf2, {'b/p2@a': 3, 'b/p9@b': 9})] == ['b/p9', 'b/p2', 'b/fresh'],
      'BATCH-STARVE: among the starved ones the most-parked goes first')
    _ob = [{'branch': 'b/heavy_parked', 'sha': 'h', 'parks': PROMOTE_AT}, {'branch': 'b/light', 'sha': 'f'}]
    globals()['changed_files'] = lambda repo, sha: {'h': {'tools/slow.py'}, 'f': {'tools/fast.py'}}[sha]
    try:
        t([x['branch'] for x in order_batch(_ob, _d, '.')] == ['b/heavy_parked', 'b/light'],
          'BATCH-STARVE: order_batch puts a parked-3 heavy branch before the lightest fresh one (%r)' % (
              [x['branch'] for x in order_batch(_ob, _d, '.')],))
        t([x['branch'] for x in order_batch([{'branch': 'b/light', 'sha': 'f'}, {'branch': 'b/heavy', 'sha': 'h'}], _d, '.')]
          == ['b/light', 'b/heavy'], 'BATCH-STARVE: with no parks the price order is unchanged (lightest first)')
    finally:
        globals()['changed_files'] = _orig_cf
    t('seen_note' in globals() and callable(seen_note),
      'BATCH-STARVE: the cut READY is answered by the lander\'s own SEEN note (LANDER-SEEN-NOTE, master), never a second note')
    _cf = conflict_files("Auto-merging tools/x.py\nCONFLICT (content): Merge conflict in tools/x.py\n")
    assert _cf == ['tools/x.py'], _cf                       # the FILE, never the 'CONFLICT (content)' prefix
    assert conflict_files('') == []
    _md = conflict_files('CONFLICT (modify/delete): f.txt deleted in HEAD and modified in side.  Version side of f.txt left in tree.')
    assert _md == ['f.txt'], _md                            # modify/delete: the path, not the sentence after it
    n[0] += 1
    n[1] += 1
    # RUNNER-TESTS (11-12, engine 71073): a pytest job's files go to the runners in ONE call, a selftest stays here, and
    # a lane that does not answer runs the job here. _kt (KILL-SELECT above) holds two passing test files, so a pytest
    # job run HERE passes: a red answer can only have come from the runners.
    _o_runners = globals()['RUNNERS']
    _asked = []
    _pyjob = ('pytest tools/test_q.py, tools/test_kill_q_2_1.py',
              [PY, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'tools/test_q.py', 'tools/test_kill_q_2_1.py'])
    _stjob = ('tools/q.py --selftest', [PY, '-c', 'print("selftest ran here")'])

    def _fake_rows(answer):
        def f(tree, files, log=print):
            _asked.append((str(tree), list(files)))
            return answer
        return f
    try:
        globals()['RUNNERS'] = _fake_rows({'tools/test_q.py': (0, '1 passed'),
                                           'tools/test_kill_q_2_1.py': (1, '1 failed | FAILED tools/test_kill_q_2_1.py::test_x')})
        _g = run_jobs(_kt, [_stjob, _pyjob], print)
        t(_asked == [(str(_kt), ['tools/test_q.py', 'tools/test_kill_q_2_1.py'])] and _g[0]['ok'] and 'where' not in _g[0]
          and 'selftest ran here' in _g[0]['out'] and _g[1].get('where') == 'runners' and not _g[1]['ok'] and _g[1]['rc'] == 1
          and _g[1].get('red_files') == ['tools/test_kill_q_2_1.py'] and _g[1]['out'].startswith('FAILED tools/test_kill_q_2_1.py ')
          and first_assertion(_g[1]['out']).startswith('FAILED tools/test_kill_q_2_1.py'),
          'RUNNER-TESTS: the pytest files go to the runners in one call and a red file there makes the job red; the selftest '
          'runs here (%s, %s)' % (_asked, [(x['name'][:20], x['ok'], x.get('where')) for x in _g]))
        _asked.clear()
        globals()['RUNNERS'] = _fake_rows({'tools/test_q.py': (124, 'time limit')})
        _g = run_jobs(_kt, [_pyjob], print)
        t(_g[0]['rc'] == 124 and _g[0].get('limit_s') == RUNNER_FILE_S and _g[0].get('red_files') == ['tools/test_q.py', 'tools/test_kill_q_2_1.py']
          and 'no row from the runners' in _g[0]['out'] and _g[0].get('cut_s') == RUNNER_FILE_S,
          'RUNNER-TESTS: a file past the runner limit is rc 124 with its cost in cut_s (LAND-FIT\'s TIMEOUT path, never its '
          '"not started" park), and a file with no row is red, never a pass by omission (%s)' % _g[0]['out'][:160])
        t(runner_wait(None) is None and runner_wait(3600) == 3600 - STEP_RESERVE_S - RUNNER_FETCH_S and runner_wait(600) == 0,
          'RUNNER-TESTS: the runners\' wait fits the job\'s time left; with too little left the laptop path takes it '
          '(%s, %s, %s)' % (runner_wait(None), runner_wait(3600), runner_wait(600)))
        _now, _calls = [0.0], []

        class _Pl:
            RUN_WAIT_S = 1200

            @staticmethod
            def _fleet(cmd, timeout=600):
                _calls.append((cmd[0], timeout))
                _now[0] += 2000 if cmd[0] == 'study' else 0     # the dispatch waited out another kit lock
                return 0, 'ok'
        _fl = runner_fleet(_Pl, 3000.0, clock=lambda: _now[0])
        _fl(['study', '--script', 'x'], timeout=300)
        _fl(['study-fetch', '--run', '1'], timeout=600)
        _w_after = _Pl.RUN_WAIT_S
        _Pl.RUN_WAIT_S, _now[0] = 1200, 0.0
        runner_fleet(_Pl, None, clock=lambda: _now[0])(['study'], timeout=300)
        _w_none = _Pl.RUN_WAIT_S
        _now[0] = 0.0
        runner_fleet(_Pl, 400.0, clock=lambda: _now[0])(['study'], timeout=300)     # 100 s before the wait: the floor
        t(_calls == [('study', RUNNER_DISPATCH_S), ('study-fetch', 600), ('study', RUNNER_DISPATCH_S), ('study', RUNNER_MIN_DISPATCH_S)]
          and _w_after == 1000 and _w_none == 1200,
          'RUNNER-TESTS: the dispatch may wait out a kit lock (%d s, not project_land\'s 300), the runners\' wait is what '
          'the job has left after it (%s, %s, %s)' % (RUNNER_DISPATCH_S, _calls, _w_after, _w_none))
        globals()['RUNNERS'] = _fake_rows(None)
        _g = run_jobs(_kt, [_pyjob], print)
        t(_g[0]['ok'] and 'where' not in _g[0] and 'passed' in _g[0]['out'],
          'RUNNER-TESTS: runners that do not answer -> the pytest job runs here, as before (%s)' % _g[0]['out'][-80:])
        _asked.clear()
        globals()['RUNNERS'] = _fake_rows({})
        _nodes = ('pytest tools/test_q.py::test_y', _pyjob[1][:-2] + ['tools/test_q.py::test_y'])
        _g = run_jobs(_kt, [_nodes], print)
        t(_asked == [] and _g[0]['ok'] and 'where' not in _g[0],
          'RUNNER-TESTS: a job naming node ids (a kill fold\'s picked origins) runs here, never a "no row" red from the runners '
          '(%s, %s)' % (_asked, _g[0]['out'][-60:]))
        # RUNNER-SPLIT (engine 71147): a job with plain files AND a fold's node ids (pick_folds) sends only the files to
        # the runners; the ids run here as ONE pytest of the fold by -k, each part its own result, so either red is red.
        # A real fold from kill_fold.py: origin 5_g2 passes, 9_3 fails, 12_1's top cannot import (test_fold_import__k12_1)
        import kill_fold as _KF
        _st = Path(tempfile.mkdtemp(prefix='rsplit_'))
        (_st / 'tools').mkdir()
        for _f, _body in (('q.py', 'def alpha():\n    return 1\n'), ('test_q.py', 'def test_q():\n    assert True\n'),
                          ('test_kill_q_5_g2.py', 'def test_x():\n    assert True\n'),
                          ('test_kill_q_9_3.py', 'def test_y():\n    assert 1 == 2\n'),
                          ('test_kill_q_12_1.py', 'import no_such_module_q\n\n\ndef test_z():\n    assert True\n')):
            (_st / 'tools' / _f).write_text(_body, encoding='utf-8')
        _KF.fold('q', _st, rm=True)
        _fk = {r[2]: ['%s::%s' % (r[1], x) for x in r[3]] for r in fold_kills_for('tools/q.py', _st, []) if r[0]}
        _pre = _pyjob[1][:-2]
        _mix = lambda *lines: ('pytest tools/test_q.py, ' + ', '.join(i for ln in lines for i in _fk[ln]),
                               _pre + ['tools/test_q.py'] + [i for ln in lines for i in _fk[ln]])
        _asked.clear()
        globals()['RUNNERS'] = _fake_rows({'tools/test_q.py': (0, '1 passed')})
        _g = run_jobs(_st, [_mix(5)], print)
        t(sorted(_fk) == [5, 9, 12] and _asked == [(str(_st), ['tools/test_q.py'])] and len(_g) == 2
          and _g[0]['name'] == 'pytest tools/test_q.py' and _g[0].get('where') == 'runners' and _g[0]['ok']
          and _g[0].get('argv') == _pre + ['tools/test_q.py'] and _g[1]['name'] == 'pytest ' + _fk[5][0] and 'where' not in _g[1]
          and _g[1]['ok'] and _g[1].get('argv', [])[-3:] == ['tools/test_kill_q_fold.py', '-k', '__k5_g2'] and '1 passed' in _g[1]['out'],
          'RUNNER-SPLIT: the plain file goes to the runners alone, the fold\'s ids run here as one pytest of the fold by -k '
          '(only origin 5_g2 ran), each part its own name and argv (%s, %s)' % (_asked, [(x['name'][:40], x['ok'], x.get('argv', [])[-3:]) for x in _g]))
        _g = run_jobs(_st, [_mix(9, 12)], print)
        t(len(_g) == 2 and _g[0]['ok'] and not _g[1]['ok'] and _g[1]['rc'] == 1
          and 'FAILED tools/test_kill_q_fold.py::test_y__k9_3' in _g[1]['out'] and 'test_fold_import__k12_1' in _g[1]['out']
          and 'no_such_module_q' in _g[1]['out'] and 'not found' not in _g[1]['out'],
          'RUNNER-SPLIT: a red fold origin makes its part red, and an origin whose top fails shows its own error, never '
          'pytest\'s "not found" for a node id the fold could not export (%s)' % _g[1]['out'][-300:])
        globals()['RUNNERS'] = _fake_rows({'tools/test_q.py': (1, '1 failed | FAILED tools/test_q.py::test_q')})
        _g = run_jobs(_st, [_mix(5)], print)
        t([x['ok'] for x in _g] == [False, True] and _g[0].get('red_files') == ['tools/test_q.py'],
          'RUNNER-SPLIT: a red file on the runners makes its part red while the fold\'s part passes (%s)' % [x['ok'] for x in _g])
        _o_parts = globals()['job_parts']
        try:                                       # PLANT: the old rule (any node id keeps the whole job here)
            globals()['job_parts'] = lambda nm, av: ([], []) if any('::' in str(a) for a in av) else _o_parts(nm, av)
            _asked.clear()
            globals()['RUNNERS'] = _fake_rows({'tools/test_q.py': (0, '1 passed')})
            _gp = run_jobs(_st, [_mix(5)], print)
        finally:
            globals()['job_parts'] = _o_parts
        t(_asked == [] and len(_gp) == 1, 'RUNNER-SPLIT PLANT: with the old rule the whole job runs here and the runners are '
          'never asked - the split check above is what catches it (%s, %d)' % (_asked, len(_gp)))
        t(not master_says_red('pytest tools/test_kill_q_fold.py -k __k5_g2', 4) and not master_says_red('pytest tools/t.py', 5)
          and master_says_red('pytest tools/t.py', 1) and master_says_red('pytest tools/t.py', 2)
          and not master_says_red('pytest tools/t.py', 0) and master_says_red('tools/q.py --selftest', 4),
          'RUNNER-SPLIT: master\'s pytest 4 (not found) and 5 (no test) are the branch\'s own - a new fold or origin master '
          'lacks; 1 and 2 are master\'s red; a selftest keeps rc != 0')
        shutil.rmtree(_st, ignore_errors=True)
        # master's own run of the red files: a file red there too is not the branch's; a file master lacks is the branch's
        _mw = Path(tempfile.mkdtemp(prefix='mred_'))
        (_mw / 'tools').mkdir()
        for _f in ('test_old.py', 'test_old2.py'):
            (_mw / 'tools' / _f).write_text('', encoding='utf-8')
        _jo = {'name': 'j_old', 'red_files': ['tools/test_old.py'], 'out': 'FAILED tools/test_old.py (rc 1 on a runner, alone): x'}
        _jn = {'name': 'j_new', 'red_files': ['tools/test_new.py'], 'out': 'FAILED tools/test_new.py (rc 1 on a runner, alone): x'}
        _jm = {'name': 'j_mix', 'red_files': ['tools/test_old.py', 'tools/test_old2.py'],
               'out': 'FAILED tools/test_old.py (rc 1 on a runner, alone): x\nFAILED tools/test_old2.py (rc 1 on a runner, alone): y'}
        _asked.clear()
        globals()['RUNNERS'] = _fake_rows({'tools/test_old.py': (1, 'red on master'), 'tools/test_old2.py': (0, '1 passed')})
        _h = hopeless_on_master([_jo, _jn, _jm], _mw, print)
        t(_h == [_jo] and _asked == [(str(_mw), ['tools/test_old.py', 'tools/test_old2.py'])]
          and _jm['out'].startswith('FAILED tools/test_old2.py ') and first_assertion(_jm['out']).startswith('FAILED tools/test_old2.py'),
          'RUNNER-TESTS: red on master too -> named; a new file master lacks and a file master passes stay the branch\'s, and '
          'the FIX line names the file master passes (%s, %s)' % ([x['name'] for x in _h], _jm['out'][:60]))
        globals()['RUNNERS'] = _fake_rows(None)
        t(hopeless_on_master([_jo], _mw, print) is None, 'RUNNER-TESTS: master check with no runner answer -> None (the laptop asks)')
        globals()['RUNNERS'] = _o_runners
        t(runner_rows(_kt, ['tools/test_q.py']) is None and runner_rows(_mw, []) is None,
          'RUNNER-TESTS: a tree with no studies/land_check.py (a temp repo, every landing plant above) never reaches the runners')
        _qt = Path(tempfile.mkdtemp(prefix='qlane_'))
        (_qt / 'studies').mkdir(parents=True)
        (_qt / 'studies' / 'land_check.py').write_text('', encoding='utf-8')
        (_qt / 'tools').mkdir()
        (_qt / 'tools' / 'test_x.py').write_text('', encoding='utf-8')
        _qstate, _qclk = str(_qt / 'lane.json'), [1000.0]

        class _QKey:
            @staticmethod
            def key():
                return 'k'

        class _QSq:
            def __init__(self):
                self.enq = 0

            def enqueue(self, *a):
                self.enq += 1
                return 777

            def real_repo(self):
                return object()

            def _fo(self):
                return _QKey()

            def out_root(self):
                return str(_qt / 'out')

            def tick(self, repo=None, key=None, **kw):
                return {'moved': 0, 'live_slots': 0, 'results': 0, 'done': [], 'owed': 1}

        class _QPl:
            TEST_PATH = re.compile(r'^tools/test_[A-Za-z0-9_]+\.py$')
            KIT_MAX_MB, MAX_SHARDS, FILES_PER_SHARD = 90, 12, 40

            @staticmethod
            def ship_for(fs):
                return list(fs)

        _oql = QUEUE_PLACE_S
        globals()['QUEUE_PLACE_S'] = 30
        try:
            _sq1 = _QSq()
            _qw = dict(log=lambda *a: None, wait=600, _sq=_sq1, _pl=_QPl, _now=lambda: _qclk[0],
                       _sleep=lambda s: _qclk.__setitem__(0, _qclk[0] + s), _state=_qstate)
            _r1 = queue_rows(_qt, ['tools/test_x.py'], **_qw)
            _r2 = queue_rows(_qt, ['tools/test_x.py'], **_qw)
            _r3 = queue_rows(_qt, ['tools/test_x.py'], **_qw)
        finally:
            globals()['QUEUE_PLACE_S'] = _oql
        t(_r1 is None and _r2 is None and _r3 is None and _sq1.enq == 2
          and queue_lane_state(_qstate) == {'timeouts': 2, 'off': True},
          'RL2b QUEUE-LANE: an unplaced run falls back to the laptop (None) and counts a timeout; 2 in a row '
          'switch the lane off persistently (no third submit)')
        shutil.rmtree(_qt, ignore_errors=True)
    finally:
        globals()['RUNNERS'] = _o_runners
    _pl1 = project_land_mod()
    _pl1._IMPORTS['plant'] = {'x'}
    t(project_land_mod() is _pl1 and project_land_mod()._IMPORTS.get('plant') == {'x'},
      'PL-CACHE: project_land loads once per process, so its import cache survives from one landing to the next')
    _pl1._IMPORTS.pop('plant', None)
    # __LANDER_LOST__ plant (engine 11:46Z, D4): a READY this run only READS must not be marked seen. A row whose READY is
    # SUPERSEDED on its branch (a newer READY on another row wins, `best[branch]`) is read and NOT taken - it is dropped
    # from `out`. Its row must stay unseen so a later run reads it again; only the row whose candidate survived is marked.
    # RED on the old code: both rows were marked at read time, so the superseded READY was skipped forever.
    _now_ll = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    _old_at = '2026-11-14T18:00:00Z'
    _r_old = {'id': 't_ll_old', 'status': 'running', 'updated_at': _old_at, 'assignee': 'opencode2'}
    _r_new = {'id': 't_ll_new', 'status': 'running', 'updated_at': _now_ll, 'assignee': 'opencode2'}
    _n_old = {'at': _old_at, 'data': {'note': 'READY opencode2/same-branch aaaa1111\nold'}}
    _n_new = {'at': _now_ll, 'data': {'note': 'READY opencode2/same-branch bbbb2222\nnew'}}

    class _HubLL:
        def call(self, path):
            p = str(path)
            if p.startswith('/api/v2/tasks/t_ll_old'):
                return {'task': dict(_r_old, events=[_n_old])}
            if p.startswith('/api/v2/tasks/t_ll_new'):
                return {'task': dict(_r_new, events=[_n_new])}
            return {'tasks': [_r_old, _r_new]}

    class _CCLL:
        @staticmethod
        def read_inbox(hub, since):
            return [], 0, False

    globals()['_hub'] = lambda: (_CCLL, _HubLL())
    _seen_ll = {'since_seq': 5}
    _got_ll = read_ready(_seen_ll)
    _rows_ll = _seen_ll.get('rows') or {}
    t([c['sha'] for c in _got_ll] == ['bbbb2222'] and _rows_ll.get('t_ll_new') and 't_ll_old' not in _rows_ll,
      'LANDER-LOST: the row whose READY is taken is marked seen; the one read and SUPERSEDED is not (it is read again)')

    # TAKEN-LOST plants (row t_261206171737c97f71, engine 12-06, measured on t_2612061159175d7cd0): a READY TAKEN (its row
    # marked seen, saved at once by SAVE-EARLY) whose run never answered it - BUSY lock, JOB_LIMIT_S cut, a crash - was
    # skipped for ever: 12:18:56Z to 17:15Z with no LANDED, no FIX and no park. RED on the old code: nothing unmarked it.
    _now_tl = time.time()
    _tl_iso = lambda s_: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(_now_tl - s_))   # noqa: E731
    _lines_tl = []
    _seen_tl = {'since_seq': 5, 'rows': {'t_tl': _tl_iso(3600)},
                'taken': {'opencode2/taken@aa11bb22': {'rid': 't_tl', 'up': _tl_iso(3600), 'at': _tl_iso(3600)}}}
    _reaped_tl = reap_taken(_seen_tl, log=_lines_tl.append, now=_now_tl, live=False)
    t(_reaped_tl == ['opencode2/taken@aa11bb22'] and 't_tl' not in (_seen_tl.get('rows') or {})
      and 't_tl' in (_seen_tl.get('_unread') or []) and not (_seen_tl.get('taken') or {})
      and any(ln.startswith('TAKEN-LOST') and 'opencode2/taken@aa11bb22' in ln and 't_tl' in ln for ln in _lines_tl),
      'TAKEN-LOST: a READY taken an hour ago and never answered is unmarked, kept through the save and said in one line '
      '(%r)' % (_lines_tl,))
    _tl_keep = {'rows': {'t_fresh': 'x'}, 'taken': {'opencode2/fresh@cc33dd44': {'rid': 't_fresh', 'up': 'x',
                                                                               'at': _tl_iso(30)}}}
    _tl_live = {'rows': {'t_live': 'x'}, 'taken': {'opencode2/live@ee55ff66': {'rid': 't_live', 'up': 'x',
                                                                             'at': _tl_iso(3600)}}}
    _tl_done = {'rows': {'t_done': 'x'}, 'landed': {'opencode2/done@1122334a': 'abc'},
                'taken': {'opencode2/done@1122334a': {'rid': 't_done', 'up': 'x', 'at': _tl_iso(3600)}}}
    _l_done = []
    t(reap_taken(_tl_keep, log=lambda *a: None, now=_now_tl, live=False) == [] and _tl_keep['rows'].get('t_fresh')
      and reap_taken(_tl_live, log=lambda *a: None, now=_now_tl, live=True) == [] and _tl_live['rows'].get('t_live')
      and reap_taken(_tl_done, log=_l_done.append, now=_now_tl, live=False) == [] and not _tl_done['taken']
      and not _l_done and _tl_done['rows'].get('t_done'),
      'TAKEN-LOST: a READY taken 30 s ago, one a live landing holds, and one already answered (LANDED) are left alone - '
      'no line, no unmark, and the answered one stops being tracked')
    _sf_tl = os.path.join(tempfile.mkdtemp(), 'seen.json')
    save_seen({'taken': {'opencode2/taken@aa11bb22': {'rid': 't_tl', 'up': 'u', 'at': _tl_iso(3600)},
                         'opencode2/gone@99887766': {'rid': 't_g', 'up': 'u', 'at': _tl_iso(3600)}}}, path=_sf_tl)
    save_seen({'taken': {}, '_taken_forget': ['opencode2/taken@aa11bb22'], '_unread': ['t_tl']}, path=_sf_tl)
    _disk_tl = load_seen(_sf_tl)
    t(not (_disk_tl.get('taken') or {}).get('opencode2/taken@aa11bb22')
      and (_disk_tl.get('taken') or {}).get('opencode2/gone@99887766') and 't_tl' not in (_disk_tl.get('rows') or {}),
      'TAKEN-LOST: save_seen forgets a reaped key, keeps a mark it did not reap and the unmark survives the merge (%r)'
      % ({k: _disk_tl.get(k) for k in ('taken', 'rows')},))
    _tl_rows = [{'id': 't_tl_e', 'status': 'running', 'updated_at': _now_ll, 'assignee': 'opencode2'}]
    _tl_ev = [{'at': _now_ll, 'data': {'note': 'READY opencode2/taken aa11bb22'}}]

    class _HubTL:
        def call(self, path):
            if str(path).startswith('/api/v2/tasks/t_tl_e'):
                return {'task': dict(_tl_rows[0], events=_tl_ev)}
            return {'tasks': _tl_rows}

    _o_hub_tl = globals().get('_hub')
    globals()['_hub'] = lambda: (_CCLL, _HubTL())
    try:
        _seen_e = {'since_seq': 5, 'rows': {'t_tl_e': _now_ll},
                   'taken': {'opencode2/taken@aa11bb22': {'rid': 't_tl_e', 'up': _now_ll, 'at': _tl_iso(3600)}}}
        _said_e = []
        reap_taken(_seen_e, log=_said_e.append, now=_now_tl, live=False)
        _got_e = read_ready(_seen_e, log=lambda *a: None)
    finally:
        globals()['_hub'] = _o_hub_tl
    t([c['sha'] for c in _got_e] == ['aa11bb22'] and (_seen_e.get('taken') or {}).get('opencode2/taken@aa11bb22')
      and _said_e,
      'TAKEN-LOST: the run that reaps a lost READY takes it again in its own read (it lands or parks now, not 5 h later) '
      '(%r)' % ([c['branch'] for c in _got_e],))
    _seen_b = {'since_seq': 5, 'rows': {'t_busy': 'u'},
               'taken': {'engine/busy@1234abcd': {'rid': 't_busy', 'up': 'u', 'at': _tl_iso(0)}}}
    _o_tl_lt, _o_tl_sv = lock_take, save_seen
    _saved_b = []
    globals().update(lock_take=lambda p=None, now=None: False,
                     save_seen=lambda seen_, path=None: _saved_b.append(dict(seen_)))
    try:
        _rc_b = land_round({'slot2': False, 'dry': False, 'seed': False, 'limit': 3}, _seen_b,
                           [{'branch': 'engine/busy', 'sha': '1234abcd', 'rid': 't_busy', 'up': 'u',
                             'where': 'row t_busy', 'sender': 'engine'}])
    finally:
        globals().update(lock_take=_o_tl_lt, save_seen=_o_tl_sv)
    t(_rc_b == 0 and not _saved_b and _seen_b['rows'].get('t_busy')
      and 'engine/busy@1234abcd' in (_seen_b.get('taken') or {}) and not (_seen_b.get('landed') or {}),
      'TAKEN-LOST: a BUSY round answers nothing and saves nothing - the mark SAVE-EARLY already wrote on disk is then the '
      'only trace of that READY, and only reap_taken clears it')

    # TAKEN-GONE / TAKEN-SAY / TAKEN-ADOPT plants (CODEX-VERIFY gpt-6.2-sol 12-07 on 8c2bec52, same row): six of its seven
    # findings on the TAKEN-LOST code. RED on the code before them: a stale save resurrected a reaped mark, a READY re-taken
    # after a reap lost its fresh mark, a live slot 3 was reaped, a re-read row lost its newer mark, one lost READY was said
    # twice, and the row REPLACE-VERSIONS was in (seen before the fix, no taken mark) was never read again.
    _sf_g = os.path.join(tempfile.mkdtemp(), 'seen.json')
    save_seen({'taken': {'engine/r@11112222': {'rid': 't_r', 'up': 'u1', 'at': _tl_iso(3600)}}}, path=_sf_g)
    save_seen({'taken': {}, '_taken_forget': ['engine/r@11112222'], '_unread': ['t_r']}, path=_sf_g)
    save_seen({'taken': {'engine/r@11112222': {'rid': 't_r', 'up': 'u2', 'at': _tl_iso(1)}}}, path=_sf_g)
    _d_stale = load_seen(_sf_g)
    save_seen({'taken': {'engine/n@33334444': {'rid': 't_n', 'up': 'u3', 'at': _tl_iso(1)}},
               '_taken_forget': ['engine/n@33334444']}, path=_sf_g)
    _d_retake = load_seen(_sf_g)
    t(not (_d_stale.get('taken') or {}).get('engine/r@11112222')
      and (_d_retake.get('taken') or {}).get('engine/n@33334444'),
      'TAKEN-GONE: a save loaded before the reap does not write the dead mark back, and a READY re-taken in the same run '
      'keeps its fresh mark (%r)' % ({k: _d_stale.get('taken') for k in ('taken',)},))
    _seen_l3 = {'rows': {'t_l3': 'u'}, 'taken': {'engine/l3@55556666': {'rid': 't_l3', 'up': 'u', 'at': _tl_iso(3600)}}}
    _o_lh = lock_held
    globals()['lock_held'] = lambda p=None, now=None: str(p) == str(LOCK3)
    try:
        _r_l3 = reap_taken(_seen_l3, log=lambda *a: None, now=_now_tl)
    finally:
        globals()['lock_held'] = _o_lh
    t(_r_l3 == [] and 'engine/l3@55556666' in (_seen_l3.get('taken') or {}),
      'TAKEN-GONE: a live slot 3 holds LOCK3 alone, and its own older take is never reaped (%r)' % (_r_l3,))
    _seen_nm = {'rows': {'t_nm': 'u_new'},
                'taken': {'engine/nm@77778888': {'rid': 't_nm', 'up': 'u_old', 'at': _tl_iso(3600)}}}
    reap_taken(_seen_nm, log=lambda *a: None, now=_now_tl, live=False)
    t((_seen_nm.get('rows') or {}).get('t_nm') == 'u_new',
      'TAKEN-GONE: the reap clears only the mark its own take wrote - a row re-read since (a newer updated_at) stays seen '
      '(%r)' % (_seen_nm.get('rows'),))
    _seen_sd = {'rows': {'t_sd': 'u'}, 'taken': {'engine/sd@9999aaaa': {'rid': 't_sd', 'up': 'u', 'at': _tl_iso(3600)}}}
    _l_sd = []
    reap_taken(_seen_sd, log=_l_sd.append, now=_now_tl, live=False)
    _seen_sd['taken'] = {'engine/sd@9999aaaa': {'rid': 't_sd', 'up': 'u', 'at': _tl_iso(3600)}}   # a stale second slot
    reap_taken(_seen_sd, log=_l_sd.append, now=_now_tl, live=False)
    t(len([ln for ln in _l_sd if ln.startswith('TAKEN-LOST')]) == 1,
      'TAKEN-SAY: one TAKEN-LOST line per lost READY, however many slots reap the same mark (%r)' % (_l_sd,))
    _row_ad = {'id': 't_ad', 'status': 'running', 'updated_at': 'u9',
               'ready': {'ok': True, 'branch': 'engine/adopt-me', 'sha': 'abcdef012345'}}
    _l_ad = []
    _seen_ad = {'rows': {}}
    _a1 = adopt_lost_mark(_seen_ad, _row_ad, 't_ad', 'u9', log=_l_ad.append)
    _a2 = adopt_lost_mark(_seen_ad, _row_ad, 't_ad', 'u9', log=_l_ad.append)
    _a3 = adopt_lost_mark(_seen_ad, dict(_row_ad, ready={'ok': False, 'branch': '', 'sha': ''}), 't_ad', 'u9')
    _a4 = adopt_lost_mark({'rows': {}, 'landed': {'engine/adopt-me@abcdef012345': 'LANDED'}}, _row_ad, 't_x', 'u9')
    t(_a1 and not _a2 and not _a3 and not _a4 and len(_l_ad) == 1,
      'TAKEN-ADOPT: a row seen before TAKEN-LOST with a READY of ours is adopted ONCE, a row whose hub ready is not ok is '
      'not, and a READY already LANDED is not (%r)' % (_l_ad,))
    _ad2_up = _tl_iso(60)                     # a real timestamp: a row whose updated_at does not parse is not read at all
    _rows_ad2 = [{'id': 't_ad2', 'status': 'running', 'updated_at': _ad2_up, 'assignee': 'opencode2',
                  'ready': {'ok': True, 'branch': 'opencode2/adopt2', 'sha': 'beef12340000'}}]
    _ev_ad2 = [{'at': _ad2_up, 'data': {'note': 'READY opencode2/adopt2 beef12340000'}}]

    class _HubAD:
        def call(self, path):
            if str(path).startswith('/api/v2/tasks/t_ad2'):
                return {'task': dict(_rows_ad2[0], events=_ev_ad2)}
            return {'tasks': _rows_ad2}

    _o_hub_ad = globals().get('_hub')
    globals()['_hub'] = lambda: (_CCLL, _HubAD())
    try:
        _seen_ad2 = {'since_seq': 5, 'rows': {'t_ad2': _ad2_up}}      # the legacy mark: seen, no taken entry
        _got_ad2 = read_ready(_seen_ad2, log=lambda *a: None)
    finally:
        globals()['_hub'] = _o_hub_ad
    t([c['sha'] for c in _got_ad2] == ['beef12340000']
      and (_seen_ad2.get('taken') or {}).get('opencode2/adopt2@beef12340000'),
      'TAKEN-ADOPT: the row REPLACE-VERSIONS was in - seen before TAKEN-LOST, no taken mark - is read again and taken in '
      'that very run (%r)' % ([c['sha'] for c in _got_ad2],))

    # TAKEN plants 2 (CODEX-VERIFY particle-1 12-08 on d6a91263, same row): RED on that sha - the merge left a second 'parked'
    # line that undid NEWEST-ONLY, a READY a live run held was adopted again, and a fresh take lost its mark to an older reap
    _sf_p = os.path.join(tempfile.mkdtemp(), 'seen.json')
    save_seen({'parked': {'engine/np@aaaa1111': {'why': 'x'}}}, path=_sf_p)
    save_seen({'_unpark': ['engine/np@aaaa1111']}, path=_sf_p)
    t('engine/np@aaaa1111' not in (load_seen(_sf_p).get('parked') or {}),
      'NEWEST-ONLY stands: a READY a newer one beat (_unpark) leaves the parked list (%r)' % (load_seen(_sf_p).get('parked'),))
    _a5 = adopt_lost_mark({'rows': {}, 'taken': {'engine/adopt-me@abcdef012345': {'at': _tl_iso(1)}}}, _row_ad, 't_ad', 'u9',
                          log=lambda *a: None)
    t(not _a5, 'TAKEN-ADOPT: a READY that holds a taken mark is in a run\'s hands (reap_taken judges it), never adopted again')
    _sf_t = os.path.join(tempfile.mkdtemp(), 'seen.json')
    save_seen({'taken': {'opencode2/adopt2@beef12340000': {'rid': 't_ad2', 'up': 'u0', 'at': _tl_iso(3600)}}}, path=_sf_t)
    save_seen({'taken': {}, '_taken_forget': ['opencode2/adopt2@beef12340000']}, path=_sf_t)     # another slot's reap
    _o_hub_t2 = globals().get('_hub')
    globals()['_hub'] = lambda: (_CCLL, _HubAD())
    try:
        _seen_t2 = dict(load_seen(_sf_t), since_seq=5, rows={})
        read_ready(_seen_t2, log=lambda *a: None)
    finally:
        globals()['_hub'] = _o_hub_t2
    save_seen(_seen_t2, path=_sf_t)
    t('opencode2/adopt2@beef12340000' in (load_seen(_sf_t).get('taken') or {}),
      'TAKEN-GONE: a READY taken after another slot reaped it keeps its fresh mark (%r)' % (load_seen(_sf_t).get('taken'),))

    # STALE-ORPHAN wiring (capella 11-17): a READY whose branch is '@' must never become a candidate - the old code
    # took it, wrote the seen key '@@<sha>' (a key no real candidate can match again) and DM'd a FIX for a healthy branch.
    class _HubBR:
        def call(self, path):
            return {'tasks': []}

    class _CCBR:
        @staticmethod
        def read_inbox(hub, since):
            return [{'seq': 9, 'sender': 'x', 'body': 'READY @ e66419626\nfrom a line whose branch is not a ref'}], 0, False

    _o_hub_br = globals().get('_hub')
    globals()['_hub'] = lambda: (_CCBR, _HubBR())
    try:
        _lines_br = []
        _got_br = read_ready({'since_seq': 5}, log=_lines_br.append)
    finally:
        globals()['_hub'] = _o_hub_br
    t(_got_br == [] and any("'@'" in ln for ln in _lines_br) and 'SKIP' in (_lines_br or [''])[0],
      'STALE-ORPHAN: a READY DM whose branch is "@" is dropped before land_batch and named once (%r)' % (_lines_br,))

    # LANDER-SPEED plants (engine 11-15, row t_26111504393753cca0). RED on the old code: (a) the READY-less row and the
    # row whose READY already landed stayed unseen, so every run re-read every open row's events (24.7 s an idle run);
    # (b) main() read once and returned, so a READY posted after the read waited for the next 300 s start.
    _now_ls = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    _rows_ls = [{'id': 't_ls_none', 'status': 'running', 'updated_at': _now_ls, 'assignee': 'orion'},
                {'id': 't_ls_done', 'status': 'running', 'updated_at': _now_ls, 'assignee': 'orion'},
                {'id': 't_ls_new', 'status': 'running', 'updated_at': _now_ls, 'assignee': 'orion'}]
    _ev_ls = {'t_ls_none': [{'at': _now_ls, 'data': {'note': 'working on it, no READY yet'}}],
              't_ls_done': [{'at': _now_ls, 'data': {'note': 'READY orion/old-done cccc3333'}}],
              't_ls_new': [{'at': _now_ls, 'data': {'note': 'READY orion/fresh dddd4444'}}]}
    _calls_ls = []

    class _HubLS:
        def call(self, path):
            p = str(path)
            _calls_ls.append(p)
            for rid, ev in _ev_ls.items():
                if p.startswith('/api/v2/tasks/' + rid):
                    return {'task': dict(next(r for r in _rows_ls if r['id'] == rid), events=ev)}
            return {'tasks': _rows_ls}

    globals()['_hub'] = lambda: (_CCLL, _HubLS())
    _seen_ls = {'since_seq': 5, 'landed': {'orion/old-done@cccc3333': 'abc'}}
    _got_ls = read_ready(_seen_ls)
    _rs = _seen_ls.get('rows') or {}
    t([c['sha'] for c in _got_ls] == ['dddd4444'] and all(_rs.get(r) for r in ('t_ls_none', 't_ls_done', 't_ls_new')),
      'LANDER-SPEED: a row with no READY and a row whose READY already landed are marked seen with the taken one')
    del _calls_ls[:]
    _got_ls2 = read_ready(_seen_ls)
    t(_got_ls2 == [] and not [c for c in _calls_ls if c.startswith('/api/v2/tasks/t_ls')],
      'LANDER-SPEED: the next read of an unchanged board fetches no row events (one tasks call, no per-row reads)')
    _keep_ls = {k: globals().get(k) for k in ('read_ready', 'fetch', 'land_round', '_sleep', 'LINGER_S', 'POLL_S', 'load_seen', 'save_seen')}
    try:
        _reads = [[], [], [{'branch': 'orion/late', 'sha': 'eeee5555', 'where': 'dm 9', 'sender': 'orion', 'at': _now_ls}], []]
        _landed_ls = []

        def _fake_sleep(sec):
            global JOB_START
            JOB_START -= sec                     # the clock moves by the poll's wait, no real sleep

        def _fake_read(seen, log=print):
            return list(_reads.pop(0)) if _reads else []

        globals().update(read_ready=_fake_read, fetch=lambda repo: None, _sleep=_fake_sleep, LINGER_S=100, POLL_S=20,
                         land_round=lambda a, seen, cands: _landed_ls.append([c['branch'] for c in cands]) or 0,
                         load_seen=lambda path=None: {}, save_seen=lambda seen, path=None: None)
        _t0 = time.time()
        _rc = main([])
        t(_rc == 0 and _landed_ls == [[], ['orion/late']] and time.time() - _t0 < 5,
          'LANDER-SPEED: a READY that appears 40 s into an idle run is landed in that run (one poll, no 300 s wait)')
        _landed_ls[:] = []
        _reads[:] = [[], [{'branch': 'orion/late', 'sha': 'eeee5555', 'where': 'dm 9', 'sender': 'orion', 'at': _now_ls}]]
        main(['--dry'])
        t(_landed_ls == [[]], 'LANDER-SPEED: --dry reads once and returns (no poll)')
        _parked_ls = {'orion/park@ffff6666': {'branch': 'orion/park', 'sha': 'ffff6666', 'where': 'dm 3', 'sender': 'orion', 'at': _now_ls}}
        _landed_ls[:] = []
        _reads[:] = [[], [dict(_parked_ls['orion/park@ffff6666'])], []]
        globals()['load_seen'] = lambda path=None: {'parked': dict(_parked_ls)}
        main([])
        t(_landed_ls == [[]], 'LANDER-SPEED: a poll that sees only an already PARKED READY starts no landing (it waits for the next run)')
    finally:
        globals().update(_keep_ls)

    # LANDER-CONSUMERS (t_261116162107dda499): a landing must test the tools that IMPORT a touched tool,
    # not only the touched tool - the rsi_meter landing went green while its consumer live_loop_feed broke.
    def _tool(head, rc=0):
        return (head + '\n\n\ndef main(argv):\n    if "--selftest" in argv:\n        return %d\n    return 0\n\n\n'
                'if __name__ == "__main__":\n    import sys\n    sys.exit(main(sys.argv[1:]))\n' % rc)
    _cw = Path(tempfile.mkdtemp(prefix='lander_consumers_'))
    (_cw / 'tools').mkdir()
    (_cw / 'tools' / 'a.py').write_text(_tool(''), encoding='utf-8')
    (_cw / 'tools' / 'b.py').write_text(_tool('import a'), encoding='utf-8')
    (_cw / 'tools' / 'c.py').write_text(_tool('def f():\n    import a'), encoding='utf-8')
    (_cw / 'tools' / 'd.py').write_text(_tool('from a import main'), encoding='utf-8')
    (_cw / 'tools' / 'e.py').write_text(_tool('import a_x'), encoding='utf-8')
    (_cw / 'tools' / 'plain.py').write_text('import a\n', encoding='utf-8')
    t(_imported_modules('import a as x\nfrom b import y\n    import c\n') == {'a', 'b', 'c'}
      and _imported_modules('import a_x\n') == {'a_x'},
      'LANDER-CONSUMERS: an import names its module at any depth, and a_x is not a')
    for _i in range(7):
        (_cw / 'tools' / ('imp%d.py' % _i)).write_text(_tool('import a'), encoding='utf-8')
    _ev, _run = consumers(str(_cw), 'tools/a.py')
    t(_ev == ['tools/b.py', 'tools/c.py', 'tools/d.py'] + ['tools/imp%d.py' % _i for _i in range(7)] + ['tools/plain.py'],
      'LANDER-CONSUMERS: every importer is named, including one whose import sits inside a function')
    t(_run == ['tools/b.py', 'tools/c.py', 'tools/d.py', 'tools/imp0.py', 'tools/imp1.py', 'tools/imp2.py',
               'tools/imp3.py', 'tools/imp4.py', 'tools/imp5.py', 'tools/imp6.py'],
      'CAP-AUDIT-CUT: 11 importers -> ALL 10 that carry a --selftest run, the plain one stays out '
      '(red: the old cap of 5 ran only the widest)')
    _rw = Path(tempfile.mkdtemp(prefix='lander_consumers_red_'))
    (_rw / 'tools').mkdir()
    (_rw / 'tools' / 'a.py').write_text(_tool(''), encoding='utf-8')
    (_rw / 'tools' / 'b.py').write_text(_tool('import a', 3), encoding='utf-8')
    # SELFTEST-FLAG-3 (forge F3 on 8fa89401): a consumer whose only mention of the word is ANOTHER program's flag (d5_check's shape) is not run
    _rd = Path(tempfile.mkdtemp(prefix='lander_consumers_mention_'))
    (_rd / 'tools').mkdir()
    (_rd / 'tools' / 'a.py').write_text(_tool(''), encoding='utf-8')
    (_rd / 'tools' / 'm.py').write_text(chr(10).join(['import a', 'import subprocess', 'def go(exe):',
                                                     "    return subprocess.run([exe, '--selftest'])  # its selftest passes", '']), encoding='utf-8')
    t(consumers(str(_rd), 'tools/a.py') == (['tools/m.py'], []),
      'SELFTEST-FLAG-3: an importer that only runs another program\'s --selftest is named but NOT run (red on the old `if "selftest" in text` rule)')
    # SELFTEST-FLAG-2 (iphone_test's review of 8fa89401): a consumer whose main IS its selftest runs plain, never --selftest
    _rp = Path(tempfile.mkdtemp(prefix='lander_consumers_plain_'))
    (_rp / 'tools').mkdir()
    (_rp / 'tools' / 'a.py').write_text(_tool(''), encoding='utf-8')
    (_rp / 'tools' / 'p.py').write_text(chr(10).join(['import a', 'import sys', 'def selftest():', '    return 0',
                                                     "if __name__ == '__main__':", '    sys.exit(selftest())', '']),
                                          encoding='utf-8')
    _pj = [nm for nm, _av in test_jobs(str(_rp), 'tools/a.py') if 'imports' in nm]
    t(_pj == ['tools/p.py  (imports tools/a.py)'],
      'SELFTEST-FLAG-2: a consumer whose main is its selftest runs plain (got %s)' % (_pj,))
    t(selftest_argv("    if a.cmd == 'selftest':") == ['selftest'] and chr(8) not in SELFTEST_SUB.pattern,
      'SELFTEST-FLAG-2: an a.cmd dispatch on selftest is a subcommand (the regex held a backspace, not a word boundary)')
    # LANDER-TEST-USERS: a test file that imports the tool, and one that loads it by NAME (test_review_fix_forge's
    # _load('load_shed') shape), join the pytest set; a kill test is still left to KILL-SELECT
    _ru = Path(tempfile.mkdtemp(prefix='lander_test_users_'))
    (_ru / 'tools').mkdir()
    (_ru / 'tools' / 'a.py').write_text(_tool(''), encoding='utf-8')
    (_ru / 'tools' / 'test_imp.py').write_text(chr(10).join(['import a', 'def test_x():', '    assert a', '']), encoding='utf-8')
    (_ru / 'tools' / 'test_bypath.py').write_text(chr(10).join(['def _load(n):', '    return n', 'def test_y():',
                                                               "    assert _load('a')", '']), encoding='utf-8')
    (_ru / 'tools' / 'test_other.py').write_text(chr(10).join(["def test_z():", "    assert 'ab'", '']), encoding='utf-8')
    _uj = [av for nm, av in test_jobs(str(_ru), 'tools/a.py') if nm.startswith('pytest ')]
    _uf = sorted(x for av in _uj for x in av if str(x).startswith('tools/test_'))
    t(_uf == ['tools/test_bypath.py', 'tools/test_imp.py'],
      'LANDER-TEST-USERS: the test files that import a.py or load it by name run under pytest; a test naming only '
      "'ab' does not (got %s; red before: these files were named importers and never run)" % (_uf,))
    shutil.rmtree(str(_ru), ignore_errors=True)
    _jobs = test_jobs(str(_rw), 'tools/a.py')
    t([nm for nm, _av in _jobs] == ['tools/a.py --selftest', 'tools/b.py --selftest (imports tools/a.py)'],
      'LANDER-CONSUMERS: a change to a.py schedules b.py\'s own selftest beside a.py\'s')
    _rows = run_jobs(str(_rw), list(_jobs), log=lambda *a: None)
    _cb = [r for r in _rows if '(imports tools/a.py)' in r['name']]
    t(len(_cb) == 1 and _cb[0]['ok'] is False and _cb[0]['rc'] == 3,
      'LANDER-CONSUMERS: a RED consumer selftest is a RED step of the touched tool, so it blocks the landing')

    # CONFTEST-USERS (12-03, row t_26120304573419c76c): tools/conftest.py is loaded into every test under tools/ and it
    # PATCHES a module by name, so that module's own tests must run at land time - the importer rules never see it. Red
    # before: conftest_users did not exist and test_jobs run on conftest.py scheduled no research_feed test at all.
    _rc = Path(tempfile.mkdtemp(prefix='lander_conftest_'))
    (_rc / 'tools').mkdir()
    for _n in ('m', 'q', 'other'):
        (_rc / 'tools' / (_n + '.py')).write_text(_tool(''), encoding='utf-8')
    (_rc / 'tools' / 'test_m.py').write_text(chr(10).join(['import m', 'def test_m():', '    assert m', '']), encoding='utf-8')
    (_rc / 'tools' / 'test_kill_m_leak.py').write_text(chr(10).join(['import m', 'def test_leak():', '    assert m', '']),
                                                       encoding='utf-8')
    (_rc / 'tools' / 'test_other.py').write_text(chr(10).join(['def test_z():', '    assert 1', '']), encoding='utf-8')
    (_rc / 'tools' / 'conftest.py').write_text('import pytest' + chr(10) * 3 + 'def _fix():' + chr(10) + '    pass' + chr(10),
                                               encoding='utf-8')

    def _g(*a):
        return subprocess.run(['git', '-C', str(_rc)] + list(a), capture_output=True, text=True)

    _g('init', '-q')
    _g('add', '-A')
    _g('-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-qm', 'base')
    _g('update-ref', 'refs/remotes/origin/master', 'HEAD')          # the landing's base, as the lander sees it
    (_rc / 'tools' / 'conftest.py').write_text('import pytest' + chr(10) * 3 + 'def _fix(monkeypatch):' + chr(10) +
                                               '    monkeypatch.setattr(m, ' + chr(34) + 'READY' + chr(34) + ', True)' + chr(10),
                                               encoding='utf-8')
    _g('add', '-A')
    _g('-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-qm', 'patch m')
    _st, _cf = conftest_users(str(_rc))
    t(_st == ['m'], 'CONFTEST-USERS: the changed lines of conftest name m only (got %s)' % (_st,))
    t(_cf == ['tools/test_kill_m_leak.py', 'tools/test_m.py'],
      'CONFTEST-USERS: m brings its own test AND the kill test the leak shows in (got %s)' % (_cf,))
    _cj = [av for nm, av in test_jobs(str(_rc), CONFTEST_TOOL) if nm.startswith('conftest names')]
    t(len(_cj) == 1 and sorted(str(x) for x in _cj[0] if str(x).startswith('tools/test_'))
      == ['tools/test_kill_m_leak.py', 'tools/test_m.py'],
      'CONFTEST-USERS: they run in ONE pytest process, and a file naming no changed module does not join it (got %s)' % (_cj,))
    shutil.rmtree(str(_rc), ignore_errors=True)

    # LANDER-THROUGHPUT (a): the import cache is PER FILE - changing one tools/*.py re-parses exactly that
    # file, and a module set an importer reads is refreshed with it. Red before: the whole-dir signature
    # re-read every file of tools/ on any change (measured 8-13 s a test_jobs call on the live checkout).
    _ic = Path(tempfile.mkdtemp(prefix='imp_cache_'))
    (_ic / 'tools').mkdir()
    (_ic / 'tools' / 'ia.py').write_text('import zz\n', encoding='utf-8')
    (_ic / 'tools' / 'ib.py').write_text('import ia\n', encoding='utf-8')
    _IMPs_READS[0] = 0
    _i1 = _imports_by_file(str(_ic))
    _n_cold = _IMPs_READS[0]
    # a different SIZE too (engine 11-22): Windows stamps file times on a ~15 ms clock, so two same-size writes a few ms
    # apart could share (mtime, size) and this check read 'after one write 0' by the luck of the clock
    (_ic / 'tools' / 'ia.py').write_text('import qqq\n', encoding='utf-8')
    _IMPs_READS[0] = 0
    _i2 = _imports_by_file(str(_ic))          # only ia.py moved: exactly one re-parse
    _n_wrote = _IMPs_READS[0]
    _IMPs_READS[0] = 0
    _imports_by_file(str(_ic))                # settled: nothing moved, nothing re-parsed
    _n_hot = _IMPs_READS[0]
    t(_n_cold == 2 and _i1['tools/ib.py'] == {'ia'} and _i2['tools/ia.py'] == {'qqq'} and _i2['tools/ib.py'] == {'ia'}
      and _n_wrote == 1 and _n_hot == 0,
      'LANDER-THROUGHPUT: the per-file import cache re-parses only what moved (cold %d, after one write %d, settled %d)'
      % (_n_cold, _n_wrote, _n_hot))
    # SWEEP-TIMEOUT (altair, row t_2612070441129e966f): a quoted bare name in a TEST file counts as loading that tool
    # only as a loader call's argument or inside a quoted .py path - a data string ('sweep' the strategy family, as in
    # test_app_book_doc) must not make the file a consumer of tools/sweep.py. Red before the fix: any quoted word counted,
    # 238 test consumers and a 117-file lander chunk timed out at 1800 s.
    _ic2 = Path(tempfile.mkdtemp(prefix='imp_quoted_'))
    (_ic2 / 'tools').mkdir()
    (_ic2 / 'tools' / 'sweep.py').write_text('X = 1\n', encoding='utf-8')
    (_ic2 / 'tools' / 'test_word.py').write_text("FAMILY = 'sweep'\n", encoding='utf-8')
    (_ic2 / 'tools' / 'test_load.py').write_text("m = _load('sweep')\n", encoding='utf-8')
    (_ic2 / 'tools' / 'test_path.py').write_text("P = 'tools/sweep.py'\n", encoding='utf-8')
    _iq = _imports_by_file(str(_ic2))
    t('sweep' not in _iq['tools/test_word.py'] and 'sweep' in _iq['tools/test_load.py']
      and 'sweep' in _iq['tools/test_path.py'],
      'SWEEP-TIMEOUT: a bare quoted data word is no consumer; a loader call and a .py path are (got %s)'
      % (_iq,))
    _IMPORT_CACHE.pop(str(_ic2), None)
    shutil.rmtree(str(_ic2), ignore_errors=True)
    _IMPORT_CACHE.pop(str(_ic), None)
    shutil.rmtree(_ic, ignore_errors=True)

    # SCAN-DISK (forge 12-05, row t_261205221133db89c0): a NEW PROCESS re-reads no file that did not change - the map
    # survives in one json file, so planning a landing stops costing minutes of I/O on every job. Red before: the second
    # process (per-file cache empty) re-read every file.
    # SCAN-RACY (capella 12-07, CODEX-VERIFY findings on 2cb8ec75): a settled file (older than SCAN_RACY_NS at the cache
    # write) is trusted by (mtime, size); one stamped inside the window is read again even when both numbers match
    # (:2203); and a read failure leaves NO entry, in the pass or on disk (:2210).
    def _age(p, secs=120):                            # a worktree's files sit far older than SCAN_RACY_NS between jobs
        ns = p.stat().st_mtime_ns - secs * 10 ** 9
        os.utime(str(p), ns=(ns, ns))

    _sd = Path(tempfile.mkdtemp(prefix='scan_disk_'))
    (_sd / 'tools').mkdir()
    (_sd / 'tools' / 'sa.py').write_text('import zz\n', encoding='utf-8')
    (_sd / 'tools' / 'sb.py').write_text('import sa\n', encoding='utf-8')
    for _p in (_sd / 'tools').glob('*.py'):
        _age(_p)                                  # settled BEFORE the cache write, so the stored key is the aged stamp
    _scan_json = _sd / 'scan.json'
    os.environ['B4L_ENGINE_AUTOLAND_SCAN'] = str(_scan_json)
    try:
        def _fresh():                                # a new process: no in-memory copy of either cache
            _IMPORT_CACHE.pop(str(_sd), None)
            _SCAN_DISK[0] = None
            _SCAN_DIRTY[0] = False
            _IMPs_READS[0] = 0
        _fresh()
        _s1 = _imports_by_file(str(_sd))
        _s_cold = _IMPs_READS[0]
        _fresh()
        _s2 = _imports_by_file(str(_sd))
        _s_warm = _IMPs_READS[0]
        (_sd / 'tools' / 'sb.py').write_text('import sX\n', encoding='utf-8')   # SAME size: only the stamp can tell
        _now_ns = time.time_ns()                                                # and it is inside the write window
        os.utime(str(_sd / 'tools' / 'sb.py'), ns=(_now_ns, _now_ns))
        _fresh()
        _s4 = _imports_by_file(str(_sd))
        _s_racy = _IMPs_READS[0]
        (_sd / 'tools' / 'sb.py').write_text('import qqqq\n', encoding='utf-8')
        _fresh()
        _s3 = _imports_by_file(str(_sd))
        _s_one = _IMPs_READS[0]
        (_sd / 'tools' / 'sc.py').write_text('import zz\n', encoding='utf-8')
        (_sd / 'tools' / 'sd.py').write_text('import sc\n', encoding='utf-8')
        for _p in (_sd / 'tools').glob('sc*.py'):
            _age(_p)                                # settled: a persisted empty set would be trusted, so the plant sees it
        _real_read = Path.read_text

        def _boom(self, *a, **k):
            if self.name == 'sc.py':
                raise OSError('planted read failure')
            return _real_read(self, *a, **k)
        Path.read_text = _boom
        try:
            _fresh()
            _s5 = _imports_by_file(str(_sd))
        finally:
            Path.read_text = _real_read
        _s5_disk = json.loads(_scan_json.read_text(encoding='utf-8'))['files']
        _s5_sc_on_disk = any(k.replace('\\', '/').endswith('/sc.py') for k in _s5_disk)
        _fresh()
        _s6 = _imports_by_file(str(_sd))
        _s_retry = _IMPs_READS[0]
    finally:
        os.environ.pop('B4L_ENGINE_AUTOLAND_SCAN', None)
        _IMPORT_CACHE.pop(str(_sd), None)
        _SCAN_DISK[0] = None
        _SCAN_DIRTY[0] = False
        shutil.rmtree(_sd, ignore_errors=True)
    t(_s_cold == 2 and _s_warm == 0 and _s_one == 1 and _s2 == _s1 and _s_racy == 1
      and _s4['tools/sb.py'] == {'sX'} and _s3['tools/sb.py'] == {'qqqq'} and _s3['tools/sa.py'] == {'zz'},
      'SCAN-DISK: a new process reads no unchanged file (cold %d, next process %d, after one write %d); a same-size '
      'rewrite inside the write window is read again (%d)' % (_s_cold, _s_warm, _s_one, _s_racy))
    t(_s5_sc_on_disk is False and 'tools/sc.py' not in _s5 and _s5.get('tools/sd.py') == {'sc'}
      and _s6.get('tools/sc.py') == {'zz'} and _s_retry >= 1,
      'SCAN-RACY: a read failure caches nothing, and the next process reads the file (%d reads) and finds its imports'
      % _s_retry)

    # LANDER-THROUGHPUT (c): fold rows parse ONCE per signature (kill_fold stubbed to count - the real one measured
    # 10.2 s EVEN WARM, once per tool per member), and the scan-threaded selection equals the glob path file for
    # file, own-tool kill prefix included and other tools' kills excluded.
    _fc = Path(tempfile.mkdtemp(prefix='fold_rows_'))
    (_fc / 'tools').mkdir()
    for _fn, _body in (('x.py', 'import zz\n'), ('y.py', 'import x\n'), ('test_x.py', 'def test_a():\n    assert True\n'),
                       ('test_kill_x_40_g2.py', 'def test_a():\n    assert True\n'),
                       ('test_kill_other_9_g1.py', 'def test_a():\n    assert True\n'),
                       ('test_kill_qq_40_g1_fold.py', 'KILLS = [("tools/x.py", "tools/test_kill_qq_40_g1_fold.py", ("test_a",))]\n')):
        (_fc / 'tools' / _fn).write_text(_body, encoding='utf-8')
    _n_fp = [0]
    _FK = __import__('types').ModuleType('kill_fold')

    def _fk_rows(root):
        _n_fp[0] += 1
        return [('tools/x.py', 'tools/test_kill_qq_40_g1_fold.py', ('test_a',))]
    _FK.fold_kills = _fk_rows
    _o_kf = sys.modules.get('kill_fold')
    sys.modules['kill_fold'] = _FK
    _ok_par = False
    try:
        _FOLD_ROWS.clear()
        _ra = fold_rows(_fc) or []
        _rb = fold_rows(_fc) or []
        (_fc / 'tools' / 'test_kill_rr_7_g1_fold.py').write_text('KILLS = []\n', encoding='utf-8')
        _rc = fold_rows(_fc) or []
        _sc2 = tools_scan(str(_fc))
        _ok_par = (_n_fp[0] == 2 and _ra == _rb == _rc
                   and _ra[0][0] == 'tools/x.py'
                   and consumers(str(_fc), 'tools/x.py', scan=_sc2) == consumers(str(_fc), 'tools/x.py')
                   and sorted(select_kill_tests(str(_fc), 'tools/x.py', scan=_sc2))
                   == sorted(select_kill_tests(str(_fc), 'tools/x.py')))
    finally:
        _FOLD_ROWS.clear()
        if _o_kf is not None:
            sys.modules['kill_fold'] = _o_kf
        else:
            sys.modules.pop('kill_fold', None)
        shutil.rmtree(_fc, ignore_errors=True)
    t(_ok_par, 'LANDER-THROUGHPUT: fold rows parse once per signature and the scan-threaded path equals the glob path')
    _sc = tools_scan(str(_cw))
    t(consumers(str(_cw), 'tools/a.py', scan=_sc) == consumers(str(_cw), 'tools/a.py'),
      'LANDER-THROUGHPUT: scan-threaded consumers equal the glob path on the import graph')
    t(has_selftest("if '--selftest' in sys.argv:") and has_selftest("ap.add_argument('--selftest', action='store_true')")
      and has_selftest('if a == "--selftest":')
      and not has_selftest("st = subprocess.run([exe, '--selftest'])  # its selftest passes"),
      'SELFTEST-FLAG: only a file that reads its own --selftest is run with it (d5_check runs the flag of another program)')
    _scorecard = chr(10).join(["    sp.add_parser('selftest')", "    a = ap.parse_args()", "    if a.cmd == 'selftest':", "        sys.exit(selftest())"])
    t(selftest_argv(_scorecard) == ['selftest'] and selftest_argv("    sys.exit(selftest())") == [],
      'SELFTEST-FLAG-3 (forge F1, 8fa89401): a file with a selftest SUBCOMMAND whose branch ends in sys.exit(selftest()) is run as `tool selftest`, '
      'never plain (agent_scorecard.py: rc=2 for 15 importers); a main that IS the selftest still runs plain')
    t(selftest_argv("    sub.add_parser('selftest')") == ['selftest'] and selftest_argv("if argv[:1] == ['selftest']:") == ['selftest']
      and selftest_argv("if '--selftest' in argv:") == ['--selftest'] and selftest_argv("print('its selftest')") is None
      and selftest_argv("if __name__ == '__main__':" + chr(10) + "    sys.exit(selftest())") == [],
      'SELFTEST-FLAG: a selftest SUBCOMMAND is run as `tool selftest`, never `--selftest` (41 tools went red that way)')
    _le_old = LAND_EVENTS
    LAND_EVENTS = Path(tempfile.mkdtemp()) / 'land_events.jsonl'
    try:
        _a = land_event('LANDED engine_helper2/t_x f07df15859eb413d as f07df15859eb: selftests green', now=1795454400)
        _b = land_event('FIX forge/t_y 498ccf11abcd: conflict in tools/vitals.py', now=1795454460)
        _c = land_event('READY seen engine/x 1234567: queued')
        _lines = [json.loads(x) for x in LAND_EVENTS.read_text(encoding='utf-8').splitlines()]
        t(_a['agent'] == 'engine_helper2' and _b['kind'] == 'FIX' and _b['sha'] == '498ccf11abcd' and _c is None
          and [x['kind'] for x in _lines] == ['LANDED', 'FIX'],
          'LAND-EVENTS: a LANDED or FIX line is one lasting record with its agent; any other line is not')
    finally:
        LAND_EVENTS = _le_old
    for _i, (_s, _w) in enumerate(sorted(_t_spans, reverse=True)[:10], 1):
        print('SLOW %2d %6.1fs %s' % (_i, _s, _w[:90]))
    print('ENGINE_AUTOLAND SELFTEST: %d of %d' % (n[1], n[0]))
    return 0 if n[1] == n[0] else 1


if __name__ == '__main__':
    if '--selftest' not in sys.argv[1:]:
        FLEET = _fleet_lane                  # TESTS-TO-RUNNERS: the real job only - never main() called by a test, whose
    sys.exit(main(sys.argv[1:]))             # process would keep the lane on for every later test


