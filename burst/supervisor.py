#!/usr/bin/env python3
"""burst/supervisor.py - the SuperLeader burst on one runner.

Each agent has its own board identity (gitN). It takes its own todo rows from the task board one at a time (claims each),
works each to its end in its own git worktree of this repository with the OpenCode CLI (up to AGENT_S, with sub-agents),
checks it with the repository's tests, pushes a branch burst/<row> and posts READY on the row. A lead reviews the branch
and merges it to main. An agent with no row waits while a sibling on its runner still works (SIBLING-WAIT) and ends once
the whole runner has had no row for IDLE_S; when every agent of a runner has ended the job ends.

The supervisor holds every token. The agent process gets only its model key (in its environment, never in a file of the
worktree). PUBLIC LOGS: counts, row ids, durations and model names only, never a token, a key, a brief or an answer.

    python3 burst/supervisor.py --runner 1 --agents 2 --model opencode-go/beam-contributor --hours 5.5
    python3 burst/supervisor.py --selftest
"""
import argparse
import calendar
import datetime
import json
import os
import random
import re
import socket
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CC = os.environ.get('B4L_CC_BASE', 'https://bull4life.com/cc')
OUT = os.path.join(ROOT, 'burst_out')
WORK = os.path.join(os.path.dirname(ROOT), 'burst_work')
IDLE_S = 20 * 60          # BURST-TODO-STATUS (engine 12-10): an agent with no row it can work for this long ends
NAP_S = 60                # an empty queue asks again after this
AGENT_S = 60 * 60         # one agent turn on one row, at most; a row starts only with MIN_ROW_S + ROW_MARGIN_S left in the job
ROW_MARGIN_S = 5 * 60     # the job's own end: pytest and the push after the last door
# JOB-END (engine 12-19, row t_26121909374229071d): MIN_ROW_S was AGENT_S (12-10: no row gets a wall clock under 60 min), so in a
# job's last hour every agent whose row ended stopped and sat idle while the job ran on for its slowest row: 211 agent-minutes of
# run 50440266657 runner4 and 289 of 1212 in the job before it. A row now starts with 20 min of turn left; a turn the job's end
# cuts keeps its work (the code after the walk commits and pushes it, as for any cut turn), and no door starts past the end.
MIN_ROW_S = 20 * 60
DOOR_MIN_S = 60           # the budget floor: a door that would get only this much of the job starts no more (the job is over)
STALL_S = 7 * 60          # HANG-COOL (engine 12-09): a turn with no new output and no session-store write this long is hung
LIST_STATUS = ('todo', 'open', 'claimed')   # BURST-TODO-STATUS: the board files rows as 'todo' ('open' is the hub's alias)
CLAIM_STATUS = ('todo', 'open')
HANG_COOL_S = 3 * 60 * 60 # a hung door cools this long (OpenCode's Go plan retried one 429 for 9.7 h on 11-30)
TEST_S = 10 * 60
PER_RUNNER = 10           # agent numbers: runner r holds git(10(r-1)+1) ..
LOCK = threading.Lock()
# SIBLING-WAIT (engine 12-17, row t_2612171605318f906b): the agents of this runner working a row now, and when the last one
# stopped. Run 50084252350: every agent with no row at 15:08Z ended alone at ~15:28Z (IDLE_S), and the 20 world rows the
# feeder filed onto them at 15:53Z sat todo while their runner jobs ran on for their busy siblings - a runner VM that is up
# anyway costs nothing more for an agent that keeps asking the board every NAP_S.
RUNNER = {'busy': set(), 'last_busy': 0.0}


def log(*a):
    with LOCK:
        print(time.strftime('%H:%M:%SZ', time.gmtime()), *a, flush=True)


def free_models(path=os.path.join(HERE, 'free_models.txt')):
    """THE MONEY GUARD: the only models an agent may run (each free on its provider's own price list)"""
    with open(path, encoding='utf-8') as f:
        return {ln.split('#')[0].strip() for ln in f if ln.split('#')[0].strip()}


def agent_numbers(runner, agents):
    base = (int(runner) - 1) * PER_RUNNER
    return [base + i for i in range(1, min(int(agents), PER_RUNNER) + 1)]


class Hub:
    def __init__(self, name, token, opener=None):
        self.name, self.token = name, token
        self.opener = opener or urllib.request.urlopen

    def call(self, path, payload=None):
        data = None if payload is None else json.dumps(payload).encode('utf-8')
        req = urllib.request.Request(CC + path, data=data, method='GET' if payload is None else 'POST',
                                     headers={'Authorization': 'Bearer ' + self.token, 'X-CC-Agent': self.name,
                                              'Content-Type': 'application/json', 'User-Agent': 'superleader-burst'})
        with self.opener(req, timeout=60) as r:
            body = r.read()
        return json.loads(body or b'{}')

    def rows(self):
        """this agent's todo and claimed rows, each once (the hub answers status=open with the todo rows too)"""
        out, seen = [], set()
        for st in LIST_STATUS:
            q = urllib.parse.urlencode({'assignee': self.name, 'status': st})
            for r in self.call('/api/v2/tasks?' + q).get('tasks') or []:
                if r.get('id') not in seen:
                    seen.add(r.get('id'))
                    out.append(r)
        return out

    def row(self, rid):
        d = self.call('/api/v2/tasks/' + rid)
        return d.get('task') or d

    def note(self, rid, text):
        return self.call('/api/v2/tasks/%s/update' % rid, {'by': self.name, 'note': text})

    def claim(self, rid):
        return self.call('/api/v2/tasks/%s/claim' % rid, {'agent': self.name, 'by': self.name})

    def brief(self, rel):
        if not rel:
            return ''
        return self.call('/api/artifacts/read?rel=' + urllib.parse.quote(rel)).get('body') or ''


def notes_of(row):
    """the row's notes, oldest first: the board keeps them as events [{'by', 'at', 'data': {'note'}}]"""
    out = [{'by': e.get('by'), 'note': (e.get('data') or {}).get('note')} for e in row.get('events') or []
           if (e.get('data') or {}).get('note')]
    return out or list(row.get('notes') or [])


SEND_BACK = ('FIX', 'RELEASE', 'RE-DISPATCH', 'RETRY')   # a lead's word that the row is work again (PICKUP-RELEASE, below)
# RESUME-BRANCH (engine 12-18, row t_26121814395965b63c): the feeder's RETRY note (RETRY-RED, tools/burst_feeder.py) is a send-back
# too. Without it newest_fix() handed the next attempt an OLDER FIX (K1 t_261218060724dbb151 12-18 12:59Z: the 07:47Z "files outside
# FILES" note, while the RETRY said "4 failed"), so the reason the RETRY names ("fix that reason first") never reached the prompt.


def sent_back(text, who, name):
    """True when this note sends the row back to the seat: a FIX, or a RELEASE / RE-DISPATCH from anyone but the seat itself.
    PICKUP-RELEASE (engine_helper 12-12, t_2612121716471d753e): 7 rows RELEASEd at 14:07Z sat todo for 3 h because only a note
    starting FIX reopened a row after the seat's READY; a lander HELP ('HELP: 3 FIX rounds failed') starts with HELP and a
    RELEASE with RELEASE, so the seat's READY stayed the last word and the seat ended 'no row to work'."""
    text = text.lstrip()
    if text.startswith('FIX'):
        return True
    return text.startswith(SEND_BACK[1:]) and who != name


def waiting(row, name):
    """a row this agent should work now: no READY of its own after the newest FIX, RELEASE or RE-DISPATCH"""
    state = True
    for n in notes_of(row):
        text = str(n.get('note') or n.get('text') or '') if isinstance(n, dict) else str(n)
        who = n.get('by') if isinstance(n, dict) else ''
        if text.startswith('READY ') and who in (name, '', None):
            state = False
        elif who == name and text.startswith('BURST %s: %s' % (name, WF_MARK)):
            state = False          # this seat reported the change as a diff: it never pushes, so it never retries
        elif sent_back(text, who, name):
            state = True
    return state


def sh(cmd, cwd=None, timeout=600, env=None):
    p = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, timeout=timeout)
    return p.returncode, (p.stdout or '') + (p.stderr or '')


# DOOR-YIELD (engine 12-18, row t_26121807030567c0e9): the runner seats' goodput is read from these logs (the engine's
# tools/runner_goodput.py): 12-17..12-18 63 % of 115 timed seat-h left a commit, 23 % went to doors that ran up to 3600 s and
# wrote nothing (step-5-preview 10.7 h in 21 tries, kimi-k3.1-pro 7.5 h in 60). The agent line did not say which door ran the
# turn, nor when the turn first changed its worktree - so neither goodput per model nor a safe point to give up on a door that
# writes nothing could be read. Each turn now logs its door and the seconds to its first worktree change (polled each minute).
FIRST_WRITE_POLL_S = 60


class FirstWrite:
    """the seconds from a turn's start to the first change in its worktree (a new commit, or a changed file other than the
    supervisor's own opencode.json), polled every FIRST_WRITE_POLL_S on a thread; stop() -> the seconds, or None when the
    turn changed nothing. A change made between the last poll and the end reads as the end (at most one poll late)."""

    def __init__(self, wt, every=None):
        self.wt, self.every, self.t0, self.at = wt, FIRST_WRITE_POLL_S if every is None else every, time.time(), None
        self._stop = threading.Event()
        self._base = self._head()
        self._t = threading.Thread(target=self._run, daemon=True)
        self._t.start()

    def _git(self, args):
        """(rc, stdout) - stdout only: sh() merges stderr, and a git warning there would read as a changed worktree"""
        p = subprocess.run(['git'] + args, cwd=self.wt, capture_output=True, text=True, timeout=30)
        return p.returncode, p.stdout or ''

    def _head(self):
        rc, out = self._git(['rev-parse', 'HEAD'])
        return out.strip() if rc == 0 else ''

    def changed(self):
        rc, dirty = self._git(['status', '--porcelain', '--', '.', ':!opencode.json'])
        if rc == 0 and dirty.strip():
            return True
        head = self._head()
        return bool(head) and bool(self._base) and head != self._base

    def _run(self):
        while not self._stop.wait(self.every):
            try:
                if self.changed():
                    self.at = time.time() - self.t0
                    return
            except Exception:  # noqa: BLE001 - a failed poll is no reading; the next poll or stop() reads again
                continue

    def stop(self):
        self._stop.set()
        self._t.join(timeout=5)
        if self.at is None:
            try:
                if self.changed():
                    self.at = time.time() - self.t0
            except Exception:  # noqa: BLE001
                pass
        return self.at


def first_write_text(sec):
    return 'none' if sec is None else '%d s' % sec


WF_DIR, WF_MARK, WF_DIFF_CHARS = '.github/workflows/', 'WORKFLOW-PATCH', 6000


def workflow_files(names):
    """the paths of a `git diff --name-only -z` text that sit under .github/workflows/. GitHub refuses a push of one of them
    by the job's own token (it holds no workflows permission and the permissions: key cannot grant it): row t_261210102432740d25
    pushed rc 1 five times in a row with the cause thrown away at the push (FIX row t_261212021054a428f4, 12-12)"""
    return [n for n in str(names).replace('\r', '').replace('\0', '\n').split('\n') if n.strip().startswith(WF_DIR)]


def workflow_note(name, rid, files, diff):
    """the row's note when a branch changes a workflow file: no push, the diff for a lead who holds the fleet token"""
    head = ('BURST %s: %s: %s changes %s; the runner token cannot push files under %s (GitHub refuses it), so no branch was '
            'pushed. A lead with the fleet token applies this diff with git apply and lands it; this seat takes its next row.\n'
            % (name, WF_MARK, rid, ', '.join(files), WF_DIR))
    return head + (diff if len(diff) <= WF_DIFF_CHARS else diff[:WF_DIFF_CHARS] + '\n... (diff cut at %d chars)' % WF_DIFF_CHARS)


def scrub(text, n=240):
    """the tail of a command's output for a hub note: one line, nothing shaped like a token"""
    one = ' '.join(str(text).split())
    return re.sub(r'(?:gh[pousr]_|github_pat_)\w+', '***', one)[-n:]


LEDGER = ('GATES.md', 'gates')   # GATES-LEDGER: the unlazy skill's working ledger (SKILL.md: "GATES.md in the working directory")


def drop_ledger(wt, env=None):
    """GATES-LEDGER (engine 12-18, row t_261218023034dc85ca): untrack the unlazy skill's ledger (GATES.md, gates/) that this branch
    carries against origin/main, with one commit, and leave the files on disk for the agent. Measured 02:29Z 12-18: 8 burst/ branches
    carried GATES.md and burst_lander sent each back ("changed files outside the brief's FILES: GATES.md"), one runner turn lost per
    row. .gitignore stops a new git add; this cleans a branch that already carries it. -> the paths dropped ([] = nothing to do)"""
    _, names = sh(['git', 'diff', '--name-only', '-z', '--no-renames', 'origin/main..HEAD', '--'] + list(LEDGER), cwd=wt)
    gone = sorted({n.strip() for n in str(names).replace('\0', '\n').split('\n') if n.strip()})
    if not gone:
        return []
    sh(['git', 'rm', '-r', '-q', '--cached', '--ignore-unmatch', '--'] + gone, cwd=wt, env=env)
    sh(['git', 'commit', '-q', '-m', 'GATES-LEDGER: the agent\'s unlazy ledger stays on its disk, never on the branch'], cwd=wt, env=env)
    return gone


def push_branch(name, hub, rid, branch, wt):
    """push the worktree's HEAD as branch. None when it is pushed; else the verdict the row ends with, the cause on its note:
    'workflow' (a change under .github/workflows is reported as a diff, never pushed) or 'error' (the push said why)"""
    _, names = sh(['git', 'diff', '--name-only', '-z', '--no-renames', 'origin/main..HEAD'], cwd=wt)
    wf = workflow_files(names)
    if wf:
        _, diff = sh(['git', 'diff', '--no-renames', 'origin/main..HEAD'], cwd=wt)
        hub.note(rid, workflow_note(name, rid, wf, diff))
        return 'workflow'
    prc, pout = sh(['git', 'push', '-q', '-f', 'origin', 'HEAD:refs/heads/' + branch], cwd=wt)
    if prc:
        hub.note(rid, 'BURST %s: the push of %s failed (rc %s): %s' % (name, branch, prc, scrub(pout)))
        return 'error'
    return None


# RETRY-LOOP-CUT (engine 12-18, row t_26121807030567c0e9): every printed line reset the stall cut, so a door stuck in a refusal
# loop ran its whole budget. 12-18 02:22-08:22Z on the board: 5 kimi-k3.1-pro doors took 3.72 h and changed nothing, 4 of them
# ending on quota/402 after ~55 min each. A turn whose output since its last other line is RETRY_LOOP_LINES or more refusal lines
# (RETRY_LINE) and no other line for RETRY_LOOP_S is cut as a stall (rc 125): the door is refused and the next one takes the row.
# A turn that prints any other line (a tool call, a text event) between refusals is never cut by this rule.
RETRY_LOOP_S, RETRY_LOOP_LINES = 10 * 60, 3

# RETRY-RUN-METER (engine 12-19, row t_261219120258087f1b): 24 h to 12-19 09:44Z the loop cut fired 159 times (kimi-k3.1-pro 68,
# step-5-preview 50, minimax-m3.1-flash 39), each after >= RETRY_LOOP_S of retries only; no record said whether a run that long
# ever recovers, or how long the provider itself asked to wait. OpenCode honours the provider's retry-after(-ms) header and prints
# each backoff as a retry event {attempt, nextRetryAt, error}. run_agent(stats=) now keeps, per turn: the retry lines, each
# refusal run that ended in a work event (its seconds since the last work event, its retries) and the longest wait asked.
RUN_STATS = threading.local()    # run_agent leaves its turn's stats here (.last), per seat thread; a stand-in leaves None

# STALL-GAP (engine 12-19, row t_261219120258087f1b): 24 h to 20:47Z 12-19, inkling-2-small spent 59.2 of 225.2 runner seat-h on
# doors that changed nothing, 87 of its turns cut by the STALL_S rule (rc 125, 'in 685-1066 s'); opencode-go beam-contributor 89
# more. Nothing recorded whether a silence that long ever ends in more output, so STALL_S (7 min since 12-09) was never set from
# data. run_agent now keeps each silence of GAP_MIN_S or more that DID end in a new line, as the stall rule saw it (a session-store
# write counts as life, as in the cut), and run_row logs them: the cut is set from the gaps that recover, never guessed
# (Dean and Barroso, "The Tail at Scale": a cut point from the measured distribution).
GAP_MIN_S = 60

# ASKED-CUT (engine 12-20, row t_2612200126117f7f6f, RETRY-RUNS-DECIDE): 24 h of retry runs to 12-19 23:36Z (runner_goodput --report):
# opencode-go/beam-contributor 92 retry runs, 0 recovered, every one asked by the provider to wait 900 s (nextRetryAt, p50 and max);
# the door held its seat until our own cut (the stall rule at STALL_S, or RETRY_LOOP_S) and changed nothing: 11.1 h refused in 115
# tries. Every run that DID recover took 373 s at most (38 runs on inkling-2-small, qwen4, step-5-preview, glm-5.3-flash) and was
# asked 12 s at most. A retry event whose own wait ends later than either cut can never end in work in this turn: run_agent cuts
# it at once (rc 125, the next door takes the row; transient() never re-asks an rc 125 door). The provider's rule decides, never a
# cap of ours (C10): RETRY_LOOP_S and STALL_S are unchanged, a wait under them is waited out, and the door is asked again next row.
NEXT_RETRY = re.compile(r'"nextRetryAt"\s*:\s*"?([^",}\s]+)')

# STALL-WORK (engine 12-20, row t_261220081029c5d9ca; runner_goodput --report 08:07Z over 24 h): inkling-2-small had 122 turns cut
# by STALL_S (rc 125) and 85.0 of 267.4 runner seat-h read refused. The silences that DID end in more output ran to 418 s (p50 117 s,
# p90 260 s, 12 of 162 past 300 s) under a 420 s cut: the cut sits inside the recovering tail, and the tail past it was never seen.
# The cut turns were of two kinds (five job logs, 01:48-02:34Z): dead doors cut at 427-454 s with about 300 bytes out (the request
# never answered), and working turns cut at 2424-2458 s with 109-185 KB out. A turn that has written STALL_WORK_BYTES or more gets
# STALL_WORK_S of silence; a turn under it keeps STALL_S. STALL-GAP keeps logging each silence that recovers, so the next 24 h read
# shows the tail between 420 and 900 s and sets STALL_WORK_S from it (Dean and Barroso, "The Tail at Scale"); C10: no cap of ours.
# STALL-WORK-TAIL (engine 12-20, row t_26122017565100ff30): that read, runner_goodput hours 09-13Z 12-20: 565 silences that ended in
# more output, max 415 s (inkling-2-small 324, p50 125 s), none between 420 and 900 s; inkling-2-small's refused tries cost 1279 s
# each (38, 13.5 h) against 123 s 01-08Z. The longer wait saved no turn and held each hung seat 480 s more, so the working cut is the
# stall cut again; the gap log stays, and a recovering tail past STALL_S raises it from data.
# UNCAP-1221 (engine 12-21, row t_2612211653377e3167; the admin 12-21 ~16:5xZ: "you place timer on them ... non were able to
# finsh"): the 24 h to 16:55Z 12-21 (runner_goodput_jobs.json) had 6 WORKING turns (16 KB+ written) cut at the 7 min stall while
# 4 silences past 420 s (longest 569 s) ended in more output. A turn that has written STALL_WORK_BYTES waits 20 min of silence;
# a dead door (under STALL_WORK_BYTES) is still cut at STALL_S.
STALL_WORK_S = 20 * 60
STALL_WORK_BYTES = 16 * 1024


def retry_wait(line, now):
    """RETRY-RUN-METER: seconds from `now` to a retry event's nextRetryAt (epoch ms or s, or an ISO time), 0 when it names none"""
    m = NEXT_RETRY.search(line or '')
    if not m:
        return 0
    v = m.group(1)
    try:
        at = float(v)
        at = at / 1000.0 if at > 1e11 else at
    except ValueError:
        try:
            at = datetime.datetime.fromisoformat(v.replace('Z', '+00:00')).timestamp()
        except ValueError:
            return 0
    return max(0, int(round(at - now)))


def run_agent(cmd, cwd, env, budget, stall=None, alive=None, stats=None):
    """HANG-COOL (engine 12-09): one agent turn with its output streamed. rc 124 past its budget, rc 125 after `stall`
    seconds with no new output and no sign of life from `alive` (a callable: the epoch second of the turn's newest
    session-store write, so a sub-agent working while the parent's stream is quiet is not cut, engine 12-10); the output
    read so far is kept. 12-09 08:36-12:20Z the 50 burst seats burned 3600 s a row
    on a door stuck in a 429 retry (opencode-go/beam-contributor): the timeout read as 'no change', so no seat moved on."""
    stall = STALL_S if stall is None else stall
    p = subprocess.Popen(cmd, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                         encoding='utf-8', errors='replace')
    buf, last = [], [time.time()]
    work, refused = [time.time()], [0]      # RETRY-LOOP-CUT: the newest other line, and the refusal lines printed since it
    ask_until = [0.0]                       # ASKED-CUT: when the newest retry event since the last work line says it retries
    st = stats if stats is not None else {}
    st.update(retries=0, recovered=[], asked=0, gaps=[])   # RETRY-RUN-METER + STALL-GAP: retries, and silences that ended
    RUN_STATS.last = st
    nbytes = [0]                            # STALL-WORK: what the turn has written so far

    def _read():
        for line in p.stdout:
            buf.append(line)
            nbytes[0] += len(line)
            now = time.time()
            if now - last[0] >= GAP_MIN_S:          # STALL-GAP: a silence the stall rule saw, ended by this line
                st['gaps'].append(int(now - last[0]))
            last[0] = now
            if not line.strip():
                continue
            if refusal_line(line):                  # DOOR-LINES: a work event (a tool read that quotes '429') is never one
                refused[0] += 1
                st['retries'] += 1
                wait = retry_wait(line, last[0])
                st['asked'] = max(st['asked'], wait)
                ask_until[0] = last[0] + wait if wait else ask_until[0]
            else:
                ask_until[0] = 0.0
                if refused[0]:                      # RETRY-RUN-METER: the door recovered after this many s and retries
                    st['recovered'].append((int(last[0] - work[0]), refused[0]))
                work[0], refused[0] = last[0], 0
    t = threading.Thread(target=_read, daemon=True)
    t.start()
    t0 = time.time()
    every, asked = min(30.0, max(0.5, stall / 2.0)), [t0]
    while True:
        rc = p.poll()
        if rc is not None:
            break
        now = time.time()
        cut = stall if nbytes[0] < STALL_WORK_BYTES else max(stall, STALL_WORK_S)    # STALL-WORK: a working turn waits longer
        if alive is not None and now - last[0] > cut / 2.0 and now - asked[0] >= every:
            asked[0] = now
            try:
                seen = float(alive() or 0)
            except Exception:  # noqa: BLE001 - an unreadable store is no sign of life; the output rule stays
                seen = 0.0
            if seen > last[0]:
                last[0] = min(seen, now)
        looping = refused[0] >= RETRY_LOOP_LINES and now - work[0] > RETRY_LOOP_S
        asked_past = ask_until[0] - now > min(cut, RETRY_LOOP_S)      # ASKED-CUT: the provider retries after any cut of ours
        if asked_past:
            st['asked_cut'] = int(ask_until[0] - now)
        if now - t0 > budget or now - last[0] > cut or looping or asked_past:
            st['work_cut'] = cut != stall
            rc = 124 if now - t0 > budget else 125
            p.kill()
            try:
                p.wait(timeout=10)
            except subprocess.TimeoutExpired:
                pass
            break
        time.sleep(0.5)
    t.join(timeout=5)
    return rc, ''.join(buf)


def newest_fix(row, name=None):
    """the lead's newest FIX (or RELEASE / RE-DISPATCH) note on the row, or '' (it sends the row back with what to change)"""
    fix = ''
    for n in notes_of(row):
        text = str(n.get('note') or n.get('text') or '') if isinstance(n, dict) else str(n)
        who = n.get('by') if isinstance(n, dict) else ''
        if sent_back(text, who, name):
            fix = text
        elif text.startswith('READY '):
            fix = ''
    return fix


# RESUME-BRANCH (engine 12-18, row t_26121814395965b63c; docs/research/sl-q15.md: HSC-Bench arXiv 2610.36523 - a receiver handed
# the state still repeated completed work; GitHub's coding agent answers a review on the SAME pull-request branch): run_row started
# EVERY attempt from origin/main, so a row sent back for one narrow fault was rebuilt from nothing. The 27 newest finished runner
# jobs to 12-18 10:46Z: 48 of 79 rows ran 2+ agent turns, and those repeats were 205,348 of 404,293 agent seconds (51 %) - K1
# FENCED-JOURNAL took 3 x 60 min for one extra file, K8 GOAL-CONTRACT redid 58 min for 1 failing test of 6213. A FIX or RETRY that
# names a fault in pushed work resumes the pushed branch, merged with origin/main; one that says nothing was built, and a lead's
# RELEASE or RE-DISPATCH, start from origin/main as before. Every attempt is still a new agent session: only the code carries over
# (docs/research/sl-q19.md, kit K12: a second attempt starts from a clean context).
FRESH_WORDS = ('adds nothing beyond', 'no change after', 'not READY', 'TWO ATTEMPTS', 'row title holds')


def resumable(fix):
    """True when the newest send-back names a fault in pushed work (a lander FIX, a feeder RETRY after red tests): the next attempt
    resumes the branch. False for '' , a lead's RELEASE / RE-DISPATCH, and an end that built nothing (FRESH_WORDS)."""
    text = (fix or '').lstrip()
    return text.startswith(('FIX', 'RETRY')) and not any(w in text for w in FRESH_WORDS)


def resume_ref(branch, fix, cwd=None):
    """the ref a new attempt on `branch` starts from: 'origin/<branch>' when resumable(fix) and that branch, fetched now, holds
    commits beyond origin/main; else '' (the attempt starts from origin/main)"""
    if not resumable(fix):
        return ''
    cwd = cwd or ROOT
    rc, _ = sh(['git', 'fetch', '-q', 'origin', '+refs/heads/%s:refs/remotes/origin/%s' % (branch, branch)], cwd=cwd)
    if rc:
        return ''
    rc, n = sh(['git', 'rev-list', '--count', 'origin/main..origin/' + branch], cwd=cwd)
    return 'origin/' + branch if rc == 0 and n.strip().isdigit() and int(n.strip()) > 0 else ''


def resume_text(ref, conflict):
    """the prompt section of a resumed attempt ('' when it starts from origin/main)"""
    if not ref:
        return ''
    how = ('it CONFLICTS with origin/main: first run `git merge origin/main`, resolve every conflict and commit' if conflict else
           'merged with the newest origin/main')
    return ('\n## Your branch already holds the last attempt\nThis worktree starts from %s, the work the last attempt pushed (%s). '
            'Keep that work and fix only what the note above names; run the row\'s check and commit. Never rebuild it from '
            'nothing.\n' % (ref, how))


def kit_text(path):
    """The SuperLeader kit preamble, or '' when the file is missing, unreadable or empty (then the prompt is unchanged)."""
    try:
        with open(path, encoding='utf-8') as f:
            return f.read().strip()
    except (OSError, ValueError):
        return ''


def prompt_for(name, row, brief, kit_path=os.path.join(HERE, 'KIT_PREAMBLE.txt')):
    with open(os.path.join(HERE, 'AGENT.md'), encoding='utf-8') as f:
        rules = f.read()
    kit = kit_text(kit_path)
    if kit:
        rules = kit + '\n\n' + rules
    fix = newest_fix(row, name)
    return (rules.replace('{name}', name) + '\n\n' + DELEGATE + '\n\n## Your row\n%s %s\n\n## Its brief\n%s\n' %
            (row.get('id'), row.get('title'), brief or '(no brief: the title is the whole task)') +
            ('\n## The lead sent it back: do this first\n%s\n' % fix if fix else ''))


# THE MODEL CHAIN (the admin 12-06 21:49Z: "we always use all our keys as fallbacks!!!!!! all off them!! not just 1"): every
# agent walks burst/model_chain.json in order (free models only, ranked by public score, Tinsel Alpha first), each model on
# every key of its provider; a door that refuses (429, quota, 401/403/404, 5xx, or no answer within DOOR_S) cools for
# COOL_S on this runner and the agent takes the next. Each entry must also be on free_models.txt (the money guard).
DOORS = {'openrouter': 'https://openrouter.ai/api/v1', 'google': 'https://generativelanguage.googleapis.com/v1beta/openai',
         'vercel': 'https://ai-gateway.vercel.sh/v1', 'nvidia': 'https://integrate.api.nvidia.com/v1',
         'nous': 'https://inference-api.nousresearch.com/v1', 'orca': 'https://api.orcarouter.ai/v1',
         'ifm': 'https://api.ifm.ai/v1'}
KEY_PREFIX = {'openrouter': 'OPENROUTER_', 'google': 'GEMINI_', 'vercel': 'VERCEL_', 'nvidia': 'NVIDIA_', 'nous': 'NOUS_',
              'orca': 'ORCA_', 'ifm': 'IFM_', 'opencode-go': 'OC_KEY_A'}
SECRET_PREFIXES = tuple(KEY_PREFIX.values()) + ('HUB_GIT_',)
# RUNNER-ZEN (engine 12-21, row t_2612210215214090ab; the admin 12-20 23:40-23:46Z: "only stealth models or free models like ember muse are
# unlimited ... study how you find and tag them correctly"): a CLI door is a provider the OpenCode CLI serves itself, with NO key -
# OpenCode Zen's free models (https://opencode.ai/docs/zen/). Measured 12-21 02:10-02:14Z on Linux with an empty HOME (no auth.json, no
# key): opencode/muse-ember-1.1-free answered PONG in 3 s on @opencode/cli 2.2.7 (this workflow's pin) and 2.6.4; the same ids by plain
# HTTP answer 429 FreeUsageLimitError "Free models work in OpenCode", so a CLI door has no HTTP preflight. Zen's own refusal on a spent
# free model ("Free usage limit reached", deepseek-v4.1-flash-free from the i5's address) is a door refusal like any other (REFUSED).
CLI_DOORS = ('opencode',)
DOOR_S, COOL_S, ATTEMPTS = 150, 900, 6
# HEADER-CUT (engine 12-19, row t_261219022254209b2a): opencode waits up to 300 s for a door's response HEADERS and retries a
# timed-out request three times (@opencode/cli 2.2.7: headerTimeout ?? 300000, chunkTimeout ?? 900000; opencode's providers
# docs, 'Timeouts'). A door that queues a request without answering cost 4 x 300 s: in 30 runner jobs to 12-19 00:25Z, 64
# NVIDIA attempts ended 'rc 125 in 907 s (4 lines, 3 retry lines)' with no change (69,282 runner-seconds), and a row walked
# kimi #1, kimi #2, step-5 and minimax (all NVIDIA) for about an hour before a door that answers. HEADER_MS shortens only the
# wait for the headers on the doors measured to queue (the legacy 'options' block lifts headerTimeout into the provider's
# settings: checked on 2.2.7 against a stub that never answers, 4 attempts then an error event). The gap between streamed
# chunks (a reasoning model thinking) keeps its 15 min, and no door is cooled or skipped by this (NO-ONE-HIT): the next turn
# asks the same strong door first again.
HEADER_MS = {'nvidia': 120000}
# DOOR-PREFLIGHT (engine 12-19, row t_2612190329122a38b6): HEADER-CUT still pays about 4 x 120 s on every row for every silent
# key above the door that answers (12-19 02:00-02:37Z: kimi-k3.1-pro and step-5-preview on NVIDIA gave no headers in 900 s,
# while inkling-2-small on the same door gave them in 0.8 s and its first token at 21 s: headers come at dispatch, before
# the prompt is read). Before an agent turn on such a door, one 1-token streaming request (the kind LiteLLM's health checks
# send) must get response headers within PREFLIGHT_S seconds. Silence is one failure on that key (NO-ONE-HIT unchanged: 3 in a
# row hold that key STREAK_COOL_S, never the model or the provider) and the walk takes the next door; any HTTP answer, a 429
# included, is a door that answers, and the turn runs as before.
PREFLIGHT_S = {'nvidia': 45}
# STATUS-PREFLIGHT (engine 12-19, row t_261219120258087f1b): REVERSES the line above that any HTTP answer, a 429 included, starts
# the turn - why: RUNNER-STRONG asks a busy door again only when the TURN refuses within QUICK_S, but OpenCode retries a 429 inside
# the turn with its own backoff, so these turns refused for 10-15 min and were never asked again. Six runner job logs 12-18 22:12Z
# ..12-19 09:44Z: 63.0 seat-h of refused doors, 28.2 h of them turns that printed only refusals (kimi-k3.1-pro 36 of 36 tries,
# 8.81 h; step-5-preview 6.90 h; minimax-m3.1-flash 6.05 h; glm-5.3:free 200 of 242, 5.20 h). Now the preflight's own 429 is the
# door's answer: door_gate asks the same door again after busy_wait (RETRY_TRIES), and a door that refuses each time is refused in
# seconds with no turn started. NO-ONE-HIT is unchanged: cool() counts it as one failure, and only a per-day word rests the key.
# OpenRouter gets the status read only (STATUS_S): silence there still starts the turn.
STATUS_S = {'openrouter': 20}
PF_STATUS = (429,)          # measured on 429 only: any other status starts the turn as before
PF_WORDS = (('rate_limit', ('rate limit', 'rate_limit', 'ratelimit', 'too many requests')), ('overloaded', ('overloaded',)),
            ('quota', ('quota',)))
# RUNNER-STRONG (engine 12-17, t_261217183752ecfdbe): a door that answers "busy" (429 rate limit, 503) in seconds is not gone.
# Run 50046054123 runner 3: Orca's DeepSeek (AA 41) refused '429,rate_limit' in 2 s on all 3 keys at every row start because 10
# agents started 5 s apart; each refusal cooled that key 900 s, so the agents sat a full hour on step-5 (29) or lower, while
# Orca answered 2,502 calls that day with 77 refusals (a burst limit, not a day cap). Now a quick busy refusal retries the
# SAME door after a 15-45 s jittered wait (twice), cools only RL_COOL_S, and the agents start STAGGER_S apart. A quota,
# payment or auth refusal keeps the long cool: that door is out for hours.
TRANSIENT = ('429', 'rate limit', 'rate_limit', '503', 'overloaded', 'too many requests')
HARD = ('insufficient', 'payment required', '402', 'unauthorized', '401', '403', '404', 'not found')   # NO-ONE-HIT: a plain 'quota' may be per-minute: busy
RETRY_TRIES, RETRY_S, STAGGER_S, QUICK_S = 2, (15, 45), 20, 60
FAIL_STREAK, STREAK_COOL_S, QUOTA_RECHECK_S = 3, 300, 1800   # NO-ONE-HIT: 3 failures in a row skip one key 5 min; nothing else cools
REFUSED = ('429', 'rate limit', 'rate_limit', 'quota', 'unauthorized', '401', '403', '404', 'not found', '502', '503',
           'overloaded', 'insufficient', 'payment required', '402', 'usage limit')   # RUNNER-ZEN: Zen's "Free usage limit reached"
COOL = {}


def load_chain(path=os.path.join(HERE, 'model_chain.json')):
    """the ordered model chain: ['provider/model', ...] (a missing file: [])"""
    try:
        with open(path, encoding='utf-8') as f:
            return [str(x) for x in json.load(f).get('chain') or []]
    except (OSError, ValueError):
        return []


# CHAIN-FALLBACK (D5, t_26121523324026e8eb): when model_chain.json is missing or empty the walk must still start at the
# strongest model - never at a single --model default (beam-contributor, AA 18, held 23 of 50 seats on 2026-12-15 while
# stronger free models answered). Same order as the file; chain_for still applies the money guard.
# RUNNER-BAND-CHECK (engine 12-21, row t_261221083251227d81): the chooser (seat_model_sync --chains, which writes this value) orders
# the chain by public-rating bands of CHAIN_BAND points, measured-unlimited first inside a band; a few Artificial Analysis index
# points are inside its noise (1 to 5 repeats per eval, no interval published). The selftest checks that rule, not a stricter one.
CHAIN_BAND = 5.0
# RUNNER-BURN-MODELS (D4, t_2612160415091d4c95): the chain holds ONLY models measured >=0.5 child/session since
# CHECK-PASS (engine read 2026-12-16 04:14Z: muse-ember 0.78/0.74, step-5-preview 0.78/0.73/0.83), strongest public
# rating first. Under-0.5 models get no new seat until their check pass spawns at >=0.5 (see model_chain.json why).
# STRONGEST-LISTED (t_261216161801adb1a0): the muse free id left the Go list (12-16); the listed free Orca DeepSeek leads
# CHAIN-FALLBACK-ALL (engine 12-16 19:5xZ, t_2612161959388eea18): the floor-passing pair first, then every listed free model as a
# fallback, so two cooling doors never idle 40 of 50 runners (gitlead 19:07Z: 0/40/10); model_chain.json's why has the order.
FALLBACK_CHAIN = ['google/gemini-helium',
                 'google/gemini-3.6-flash',
                 'nvidia/moonshotai/kimi-k3.1-pro',
                 'opencode-go/subq-savant-1.4-free',
                 'orca/deepseek/deepseek-v4.1-flash-1214-free',
                 'opencode/muse-ember-1.1-free',
                 'openrouter/z-ai/glm-5.3:free',
                 'google/gemini-3-flash-preview',
                 'nvidia/z-ai/glm-5.3-flash',
                 'orca/z-ai/glm-5.3-flash-free',
                 'nvidia/qwen/qwen4-35b-a3b',
                 'ifm/IFM/K2-Horizon-375B-A23B',
                 'opencode-go/beam-contributor',
                 'nvidia/poolside/laguna-xs-2.1',
                 'google/gemini-3.5-flash-lite',
                 'google/gemma-4-26b-a4b-it',
                 'openrouter/google/gemma-4-26b-a4b-it:free',
                 'openrouter/nvidia/nemotron-3.5-lightning:free',
                 'nvidia/nvidia/nemotron-3-ultra-550b-a55b',
                 'openrouter/nvidia/nemotron-3-ultra-550b-a55b:free',
                 'nvidia/nvidia/nemotron-3-nano-omni-30b-a3b-reasoning',
                 'openrouter/nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free',
                 'openrouter/openrouter/free',
                 'google/gemini-2.5-flash-lite',
                 'google/gemini-3.1-flash-lite',
                 'openrouter/particle-ai/particle-1:free',
                 'openrouter/recursive/flint-v1.1:free',
                 'openrouter/scaledown/toolcall:free',
                 'google/gemini-4-hydrogen',
                 'nvidia/thinkingmachines/inkling-2-small',
                 'nvidia/minimaxai/minimax-m3.1-flash',
                 'nvidia/stepfun-ai/step-5-preview',
                 'nvidia/thinkingmachines/inkling-2-mini',
                 'openrouter/nvidia/nemotron-3.5-super-vl:free']


# MODEL-TRIALS-REVIVE (engine 12-20, row t_26122019521485ab10): every agent thread walks the same chain, so a model the census lists
# but no public board rates (stealth/glyph-cluster at 20 of 32, nemotron-3-ultra-550b at 21-22) was reached only when all before it
# refused, and got no record of ours (no new model got real work for 36 days). burst/trials.json, written by engine's ONE chooser
# (seat_model_sync --chains), names a few seats that walk one untried model FIRST, then the shared chain. A trial never adds a model:
# only an entry chain_for already kept (free-listed and keyed here) can lead.
def load_trials(path=os.path.join(HERE, 'trials.json')):
    """{'gitN': 'provider/model'} from burst/trials.json ({'seats': {...}}); a missing or bad file: {}"""
    try:
        with open(path, encoding='utf-8') as f:
            seats = json.load(f).get('seats') or {}
        return {str(k): str(v) for k, v in seats.items() if isinstance(v, str) and v}
    except (OSError, ValueError, AttributeError):
        return {}


def trial_first(entries, full):
    """entries with the trial model's entry first; the same list object when full is empty or not among entries"""
    if not full:
        return entries
    head = [e for e in entries if e[0] == full]
    if not head:
        return entries
    return head + [e for e in entries if e[0] != full]


def effective_chain(chain):
    """the chain to walk: the file's order verbatim, or FALLBACK_CHAIN when the file is missing/empty (never one weak door)"""
    return [str(x) for x in chain] if chain else list(FALLBACK_CHAIN)


def chain_for(chain, secrets, allowed):
    """[(full, provider, model, [key values])] of the chain entries on the free list whose provider has a key here"""
    out = []
    for full in chain:
        prov, _, model = full.partition('/')
        if full not in allowed or (prov not in KEY_PREFIX and prov not in CLI_DOORS) or not model:
            continue
        # RUNNER-ZEN: a CLI door has one key, the empty one (the CLI's own provider, no secret); OC_KEY is then '' for its turn
        keys = [''] if prov in CLI_DOORS else [secrets[k] for k in sorted(secrets) if k.startswith(KEY_PREFIX[prov]) and secrets[k]]
        if keys:
            out.append((full, prov, model, keys))
    return out


def keyless(chain, entries, allowed):
    """free-listed chain entries dropped only because this runner has no key for their provider, in chain order: named
    in the runner log, so a seat on a weaker model shows WHY the stronger ones were never walked (D5)"""
    kept = {e[0] for e in entries}
    return [c for c in chain if c in allowed and c.partition('/')[0] in KEY_PREFIX
            and c.partition('/')[2] and c not in kept]


CONTEXT7 = {'type': 'remote', 'url': 'https://mcp.context7.com/mcp', 'enabled': True}   # current library docs, no key


# STRONG-HARNESS-FINISH (12-10): the same reader and checker the desktop seats and phones run with
SUBAGENTS = {
    'reader': {'description': 'Read only: finds the files, callers, facts and numbers a row needs and answers with file:line '
                              'evidence. Never edits, writes or runs a command that changes anything.',
               'mode': 'subagent', 'tools': {'write': False, 'edit': False, 'patch': False, 'bash': False}},
    'checker': {'description': "Runs the row's own checks (its tests, the file's selftest) and reports each pass or fail with its "
                               'numbers. Never edits a file.',
                'mode': 'subagent', 'tools': {'write': False, 'edit': False, 'patch': False}},
}
# RUNNER-WEB-ALLOW (engine 12-16, row t_261216024726f02d31; https://opencode.ai/docs/en/permissions/): a runner is headless, so an
# 'ask' is never answered - burst-r2 02:40Z: hunt git13 wrote its report, then OpenCode cancelled the run on "a request for input
# this run cannot answer: Web Search" and all 10 rows of the group went red. Web tools are allowed; the question tool is denied
# (no person answers a runner: the model decides and writes its reason on the row).
SUB_CONFIG = {'permission': {'task': 'allow', 'subagent': 'allow', 'websearch': 'allow', 'webfetch': 'allow', 'question': 'deny'},
              'agent': SUBAGENTS}    # task/subagent: both names OpenCode has used
# FULL-BURN (engine 12-15, row t_261215172940cf21c1; the admin 12-15: free agents "non of them spin sub agent or workflows non of them try to
# do there best result"): a runner's model is free, so its calls cost nothing and the best result is the only measure. The old line
# ("hand file reads and checks to ... sub-agents; you keep every edit") gave no fan-out, and the laptop meter read 0 child sessions.
DELEGATE = ('FULL BURN (your model is free; the best result is the only measure): on this row, (1) study wide first - send 3-5 reader '
            'sub-agents in ONE message (the task tool), each on its own question (the files and callers, the tests, the data, how the '
            'best projects do it); (2) give independent checks to parallel checker sub-agents; (3) before you finish, send a checker to '
            "run the row's own checks and a reader to re-read your diff against the brief, in one message. Give each sub-agent ONE narrow "
            'question it can answer from files you name (what to read, what to report as file:line), written with no thoroughness level: '
            'a short answer in a few minutes beats a sweep, and a row ends at its 60-minute limit (a reader asked at "medium" or "very thorough" '
            'took 12-14 min, and rows that ended at the limit had spent half the hour inside readers). You keep every edit and '
            'every decision; sub-agents read and check.')
OC_DB = os.path.join(os.path.expanduser('~'), '.local', 'share', 'opencode', 'opencode.db')


REFUSED_SIDS: set = set()     # sessions of the turns a door refused (run_row): no work, so not a session to judge
CUT_SESSIONS = {}             # (runner seat, row worktree) -> (row instructions, OpenCode session)


def refused_session(out, wt, db=OC_DB):
    """record and return the refused turn's session ID, from the stream or the newest run in `wt`"""
    sid = session_of(out) or root_session(wt, db)
    if sid:
        REFUSED_SIDS.add(sid)
    return sid


def session_counts(db=OC_DB):
    """{'provider/model': [sessions, child sessions]} of this runner's OpenCode store, read-only; {} when there is none.
    A refused turn's session is left out unless it started a sub-agent: a 2 s refusal counted as a session with no
    sub-agent read 23 of 23 DeepSeek "sessions" as not at full burn (run 49900806789)"""
    import sqlite3
    out = {}
    if not os.path.exists(db):
        return out
    try:
        con = sqlite3.connect('file:' + db.replace('\\', '/') + '?mode=ro', uri=True, timeout=5)
        try:
            rows = con.execute('select id, model, parent_id from session_v2').fetchall()
            parents = {parent for _, _, parent in rows if parent}
            for sid, model, parent in rows:
                if sid in REFUSED_SIDS and sid not in parents:
                    continue
                try:
                    m = json.loads(model)
                    key = '%s/%s' % (m['providerID'], m['id'])
                except (TypeError, ValueError, KeyError):
                    key = '?'
                got = out.setdefault(key, [0, 0])
                got[0] += 1
                got[1] += 1 if parent else 0
        finally:
            con.close()
    except sqlite3.Error:
        return {}
    return out


def store_activity(wt, db=OC_DB):
    """The epoch second of the newest message or part written for a session (a parent or its sub-agents) run in folder
    `wt`, read-only from OpenCode's store; 0.0 when there is none or the store cannot be read. Only content rows count: a
    door retrying a 429 writes none, so HANG-COOL still cuts it (engine 12-10, schema read on OpenCode's store 12-10)."""
    import sqlite3
    if not os.path.exists(db):
        return 0.0
    best = 0.0
    try:
        con = sqlite3.connect('file:' + db.replace('\\', '/') + '?mode=ro', uri=True, timeout=5)
        try:
            for table, sess in (('session_message', 'session_v2'), ('session_part', 'session_v2'), ('message', 'session'),
                                ('part', 'session')):
                try:
                    got = con.execute('select max(c.time_updated) from %s c join %s s on s.id = c.session_id '
                                      'where s.directory = ? or s.directory like ?' % (table, sess),
                                      (wt, wt.rstrip('/\\') + '/%')).fetchone()[0]
                except sqlite3.Error:
                    continue
                if got:
                    best = max(best, float(got) / (1000.0 if float(got) > 1e11 else 1.0))
        finally:
            con.close()
    except sqlite3.Error:
        return 0.0
    return best


# CHECK-PASS (engine 12-16, the admin's ask A333: full power must reach every harness, the runners included). The runner meter of
# 12-15 by model (child sessions / sessions): muse-ember-1.1 636/1076 and step-5-preview 137/200, but gemini-4-hydrogen 4/157,
# gemma-4-31b-it 9/212 and beam-contributor 2/149: the DELEGATE line asks every model for a fan-out and the weaker tool-callers skip
# it, so 20 of 50 runner seats read 'not full burn'. The supervisor now makes the check sure, as the phone app's checker does
# (Checker.kt; the 12-13 study: beam-contributor alone 7 of 13, with the checker 12 of 14): a turn that changed the branch and
# started no sub-agent gets ONE more turn in the same session, told to send the checker and the reader now and fix what they find.
CHECK_S = 15 * 60
CHECK_FALLBACKS = 3        # BURST-QUOTA-CHECKPASS: bounded healthy fallback doors if the CHECK-PASS door refuses
CHECK_PROMPT = ('CHECK PASS (the supervisor, before your branch is pushed): your turn changed this branch and started no sub-agent. '
                'Now, in ONE message, call the task tool twice: (1) the checker sub-agent runs `python3 -m pytest -q` and every '
                'check the brief names, and reports each pass or fail with its numbers; (2) the reader sub-agent re-reads '
                '`git diff origin/main` against the brief (its DONE WHEN and FILES) and lists every gap. Then fix every fault they '
                'found yourself, commit, and end with one line: what the check found and what you fixed.')
# CHECK-PASS-READERS (12-17): 12 of 17 world-look READYs held 1-4 of the 5 files the brief names, and 1 session in 296 got the
# check pass: a seat that sent readers (the DELEGATE line asks for them) and then stopped skipped it. Only a CHECKER skips it.
CHECK_PROMPT_READERS = CHECK_PROMPT.replace('started no sub-agent.', 'sent readers but no checker ran.', 1)
CHECK_TITLE = '%(@checker subagent)%'      # opencode titles a child session "<description> (@<agent> subagent)"
_SID = re.compile(r'"session_?[iI][dD]"\s*:\s*"([^"]+)"')


def session_of(out):
    """the session id an `opencode run --format json` turn names (the first sessionID of its events), or None"""
    m = _SID.search(out or '')
    return m.group(1) if m else None


def _store_rows(sql, args, db):
    """the rows of one read-only query on OpenCode's store, the new table (session_v2) then the old one (session); [] when
    neither answers"""
    import sqlite3
    if not os.path.exists(db):
        return []
    try:
        con = sqlite3.connect('file:' + db.replace('\\', '/') + '?mode=ro', uri=True, timeout=5)
    except sqlite3.Error:
        return []
    try:
        for table in ('session_v2', 'session'):
            try:
                return con.execute(sql % table, args).fetchall()
            except sqlite3.Error:
                continue
        return []
    finally:
        con.close()


def root_session(wt, db=OC_DB):
    """the newest top-level session run in folder `wt` (when the stream named none), or None"""
    got = _store_rows('select id from %s where parent_id is null and (directory = ? or directory like ?) order by rowid desc '
                      'limit 1', (wt, wt.rstrip('/\\') + '/%'), db)
    return got[0][0] if got else None


def children_of(sid, db=OC_DB):
    """how many sub-agent sessions session `sid` started; 0 when none, when `sid` is None or the store cannot be read"""
    if not sid:
        return 0
    got = _store_rows('select count(*) from %s where parent_id = ?', (sid,), db)
    return int(got[0][0]) if got else 0


def checkers_of(sid, db=OC_DB):
    """how many of session `sid`'s sub-agents were the CHECKER (its title ends '(@checker subagent)'); 0 when none or unreadable"""
    if not sid:
        return 0
    got = _store_rows('select count(*) from %s where parent_id = ? and title like ?', (sid, CHECK_TITLE), db)
    return int(got[0][0]) if got else 0


def check_ask(sid, db=OC_DB):
    """the CHECK-PASS turn's prompt for session `sid`, or None when a checker already ran: readers alone never skip the pass"""
    if checkers_of(sid, db):
        return None
    return CHECK_PROMPT_READERS if children_of(sid, db) else CHECK_PROMPT


# STUDY-STUB-GATE (12-16): a study landed as its STUDY note alone (3,307 bytes, none of the nine sections its PLAN names)
# with pytest green. The lander refuses such a file; here the agent gets one more turn in the same run first, and the row
# is not READY while its one study has no body.
STUDY_MIN_BYTES = 6 * 1024


def study_file(brief):
    """the one studies/*.md the brief's FILES names, or None: not a study row"""
    if ROOT not in sys.path:
        sys.path.append(ROOT)
    from superleader.files_disjoint import files_of
    names = {e for e in files_of(brief or '') if '/' in e or '.' in e}
    if len(names) == 1:
        name = names.pop()
        if re.fullmatch(r'studies/[\w.-]+\.md', name):
            return name
    return None


def study_refusal(text, name):
    """None, or why the study has no body: under the size floor, or a section its own PLAN names (§N) has no heading"""
    size = len(text.encode('utf-8'))
    plan = re.search(r'(?im)^[ \t>*_-]*PLAN\b[^\n]*(?:\n(?![ \t]*$|[ \t]*[-#*])[^\n]*)*', text)
    wanted = sorted({int(n) for n in re.findall(r'§\s*(\d+)', plan.group(0))}) if plan else []
    missing = [n for n in wanted if not re.search(r'(?m)^#{1,6}[ \t]*(?:§[ \t]*)?%d(?!\d)' % n, text)]
    why = []
    if size < STUDY_MIN_BYTES:
        why.append('it is %d bytes (a study needs at least %d)' % (size, STUDY_MIN_BYTES))
    if missing:
        why.append('it has no heading for section(s) %s of its own PLAN' % ', '.join(map(str, missing)))
    if not why:
        return None
    return 'the study has no body: %s: %s; write the body under those headings and push again' % (name, ' and '.join(why))


def stub_why(wt, name):
    """study_refusal of the worktree's study file, or None (no study row, or no such file: the other checks speak)"""
    path = os.path.join(wt, name) if name else ''
    if not os.path.isfile(path):
        return None
    with open(path, encoding='utf-8', errors='replace') as f:
        return study_refusal(f.read(), name)


def check_cmd(model, sid, prompt, ask=None):
    """the CHECK-PASS turn: the same session when its id is known, else a new turn that carries the row's prompt"""
    cmd = ['opencode', 'run', '--format', 'json', '--standalone', '--auto', '-m', model]
    ask = ask or CHECK_PROMPT
    if sid:
        return cmd + ['--session', sid, ask]
    return cmd + [ask + '\n\nThe row you just worked on:\n' + prompt]


def run_check_pass(name, rid, wt, env, genv, prompt, ask, sid, model, key, full, i, entries, offset, until):
    """BURST-QUOTA-CHECKPASS (row t_261220103734f76d05): run CHECK-PASS on the winning door first; if it
    refuses (door_failed with 0 children), cool its key and walk up to CHECK_FALLBACKS healthy fallback
    doors via walk_doors + door_gate. If every CHECK-PASS door refuses with 0 children, mark `sid` in
    REFUSED_SIDS so a door outage does not poison session_counts(). -> (cout_all, active_model, active_key)."""
    tried_doors = set()
    candidates = [(full, i, key, model)]
    cout_all = ''
    active_model, active_key = model, key
    refused_all = True
    fallbacks = 0

    def _next_door():
        for cfull, cprov, cmname, ci, ckey in walk_doors(entries, offset, [0]):
            if (cfull, ci) in tried_doors:
                continue
            if until - time.time() <= 360:
                return None
            pf, _ = door_gate(cprov, cmname, ckey)
            if isinstance(pf, str):
                nkeys = next((len(e[3]) for e in entries if e[0] == cfull), 1)
                with LOCK:
                    cool(cfull, ci, 1, nkeys, busy=transient(1, pf, 1), out=pf)
                tried_doors.add((cfull, ci))
                continue
            if pf is False:
                with LOCK:
                    cool(cfull, ci, 125)
                tried_doors.add((cfull, ci))
                continue
            cfg, cmodel = oc_config(cprov, cmname)
            with open(os.path.join(wt, 'opencode.json'), 'w', encoding='utf-8') as f:
                json.dump(cfg, f)
            return (cfull, ci, ckey, cmodel)
        return None

    while candidates:
        cfull, ci, ckey, cmodel = candidates.pop(0)
        tried_doors.add((cfull, ci))
        t1 = time.time()
        crc, cout = run_agent(check_cmd(cmodel, sid, prompt, ask), cwd=wt, env=dict(env, OC_KEY=ckey),
                              budget=max(60, until - time.time() - 300), alive=lambda: store_activity(wt))   # UNCAP-1221: the job's time left
        ctook = int(time.time() - t1)
        kids = children_of(sid or session_of(cout))
        log(name, rid, 'check pass rc', crc, 'in', ctook, 's,', kids, 'sub-agent(s), session', sid or 'new',
            'door', cfull or 'none')
        cout_all += cout
        if kids > 0 or not door_failed(crc, cout, ctook):
            with LOCK:
                if cfull:
                    answered(cfull, ci)
            active_model, active_key = cmodel, ckey
            refused_all = False
            break
        nkeys = next((len(e[3]) for e in entries if e[0] == cfull), 1)
        with LOCK:
            if cfull:
                cool(cfull, ci, crc, nkeys, busy=transient(crc, cout, ctook), out=cout)
            csid = session_of(cout)
            if csid and csid != sid:
                REFUSED_SIDS.add(csid)
        if fallbacks >= CHECK_FALLBACKS or until - time.time() <= 360:
            break
        nxt = _next_door()
        if nxt is None:
            break
        fallbacks += 1
        candidates.append(nxt)

    if refused_all and sid:
        with LOCK:
            REFUSED_SIDS.add(sid)
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, '%s_%s.jsonl' % (name, rid)), 'a', encoding='utf-8') as f:
        f.write(cout_all)
    sh(['git', 'add', '-A', '--', '.', ':!opencode.json'], cwd=wt, env=dict(os.environ, **genv))
    sh(['git', 'commit', '-q', '-m', '%s: the check pass left these changes uncommitted' % rid], cwd=wt,
       env=dict(os.environ, **genv))
    return cout_all, active_model, active_key


def http_why(e):
    """A board refusal in the public log: its HTTP code and route, never a query, a token or a body."""
    if isinstance(e, urllib.error.HTTPError):
        path = urllib.parse.urlparse(getattr(e, 'url', '') or getattr(e, 'filename', '') or '').path
        base = urllib.parse.urlparse(CC).path
        return 'HTTP %s on %s' % (e.code, path[len(base):] if path.startswith(base) else path or '?')
    return type(e).__name__


def oc_config(prov, model):
    """(opencode.json, the -m model id) for one door: the Go plan through its own provider, every other door as an
    OpenAI-compatible provider of its own name (x-<provider>), its key read from OC_KEY"""
    if prov in CLI_DOORS:                      # RUNNER-ZEN: the CLI's built-in provider - no provider block, no baseURL, no key
        full = prov + '/' + model
        return ({'$schema': 'https://opencode.ai/config.json', 'model': full, 'small_model': full, 'mcp': {'context7': CONTEXT7},
                 **SUB_CONFIG}, full)
    if prov == 'opencode-go':
        full = 'opencode-go/' + model
        return ({'$schema': 'https://opencode.ai/config.json', 'model': full, 'small_model': full, 'mcp': {'context7': CONTEXT7},
                 'provider': {'opencode-go': {'options': {'apiKey': '{env:OC_KEY}'}}}, **SUB_CONFIG}, full)
    pid = 'x-' + prov
    full = pid + '/' + model
    return ({'$schema': 'https://opencode.ai/config.json', 'model': full, 'small_model': full, 'mcp': {'context7': CONTEXT7}, **SUB_CONFIG,
             'provider': {pid: {'npm': '@ai-sdk/openai-compatible', 'name': pid,   # a built-in's name (openrouter) clashes: no route
                                'options': dict({'baseURL': DOORS[prov], 'apiKey': '{env:OC_KEY}'},
                                                **({'headerTimeout': HEADER_MS[prov]} if prov in HEADER_MS else {})),
                                'models': {model: {'name': model}}}}}, full)


def preflight(prov, model, key, timeout=None, base=None):
    """DOOR-PREFLIGHT: False only when a door in PREFLIGHT_S gave no response headers to a 1-token request within its
    seconds (or `timeout`); STATUS-PREFLIGHT: a str when the door answered that request with a refusal (preflight_refusal:
    'HTTP 429' and our fixed words found in its body); True for any other answer, a refused connection, silence on a
    status-only door (STATUS_S) and a door with no preflight. The key goes in the request header only, never in a log; the
    body is read for our fixed words only, never kept or printed."""
    silence_skips = prov in PREFLIGHT_S
    if timeout is None:
        timeout = PREFLIGHT_S.get(prov) or STATUS_S.get(prov)
    if not timeout:
        return True
    body = json.dumps({'model': model, 'messages': [{'role': 'user', 'content': 'Reply OK.'}], 'max_tokens': 1,
                       'stream': True}).encode()
    req = urllib.request.Request((base or DOORS[prov]) + '/chat/completions', data=body, method='POST',
                                 headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'})
    try:
        urllib.request.urlopen(req, timeout=timeout).close()
    except urllib.error.HTTPError as e:
        try:
            text = e.read(4096).decode('utf-8', 'replace')
        except Exception:
            text = ''
        return preflight_refusal(e.code, text) or True
    except urllib.error.URLError as e:
        return not (silence_skips and isinstance(e.reason, (socket.timeout, TimeoutError)))
    except (socket.timeout, TimeoutError):
        return not silence_skips
    except OSError:
        return True
    return True


def preflight_refusal(code, text):
    """STATUS-PREFLIGHT: the plain line a refused 1-token request stands for ('HTTP 429 rate_limit per-day'), built from our
    own fixed words only (error bodies can carry account details: never a word of theirs is kept), or '' when the status is
    no refusal we act on"""
    if code not in PF_STATUS:
        return ''
    low = (text or '').lower()
    words = [w for w, needles in PF_WORDS if any(n in low for n in needles)]
    flat = low.replace(' ', '').replace('_', '').replace('-', '')
    if any(w in flat for w in ('perday', 'daily', 'requestsperday')):
        words.append('per-day')
    return ' '.join(['HTTP %d' % code] + words)


def door_gate(prov, model, key, say=None, wait=None, timeout=None, base=None):
    """STATUS-PREFLIGHT: (answer, seconds of its last ask) of the preflight before an agent turn, asked again on a quick busy
    refusal the way RUNNER-STRONG asks a busy turn again (the same door after busy_wait, RETRY_TRIES times). True: start the
    turn; False: silent; a str: the door refused the 1-token request each time, so no turn starts on it. `say(why, wait_s,
    took_s)` hears each re-ask."""
    wait = busy_wait if wait is None else wait
    t0 = time.time()
    ask = (lambda: preflight(prov, model, key)) if timeout is None and base is None else (
        lambda: preflight(prov, model, key, timeout=timeout, base=base))
    pf = ask()
    n = 0
    while isinstance(pf, str) and n < RETRY_TRIES and transient(1, pf, 1):
        w = wait(n)
        if say:
            say(pf, w, int(time.time() - t0))
        time.sleep(w)
        n += 1
        t0 = time.time()
        pf = ask()
    return pf, max(1, int(time.time() - t0))


RETRY_LINE = re.compile(r'\b(?:429|402|rate[ _-]?limit(?:ed)?|usage[ _-]?limit|too many requests|retry(?:ing)?|overloaded|503|quota|payment required|'
                        r'(?:resource[ _-]?)?exhausted|insufficient[ _-]?(?:credits?|balance|funds))\b', re.I)


# DOOR-LINES (engine 12-19, row t_261219000825d0b3c2): `opencode run --format json` prints one JSON event a line (read in the installed
# @opencode/cli run command 12-19): text, reasoning, tool_use (part.state.output holds the tool's content), step_start, step_finish and
# background_wait are the agent's WORK; retry ({attempt, nextRetryAt, error}, on session.retry.scheduled) and error ({error}) are the
# door talking. Every refusal reader below scanned the whole output, so the agent's own reads counted: 12-18 22:51Z-00:08Z all five
# round-70 planners ended each door 'rc 125 in 907 s, no change: none; 4 lines, 3 refusal lines' on step-5-preview and minimax-m3.1
# (no refusal word at all - 'retry' inside tool_use lines of our brief and code), RETRY-LOOP-CUT cut the slow working turns, and
# no planner wrote a row in 2 h; and day_spent() read 'daily' in any file a tool read, holding that key to its reset (NO-ONE-HIT).
# Now a line is a refusal only when it is a retry event, or a non-work line (an error event, a plain stderr line) with RETRY_LINE's
# words; door_failed, transient, day_spent and refusal_words read door_text(out). Session-id readers keep the whole output.
WORK_EVENTS = frozenset(('text', 'reasoning', 'tool_use', 'step_start', 'step_finish', 'background_wait'))


def line_kind(line):
    """'work' (an OpenCode work event), 'retry' (its 429 backoff event) or 'plain' (an error event, any other JSON, a stderr line)"""
    s = (line or '').strip()
    if s.startswith('{'):
        try:
            kind = json.loads(s).get('type')
        except (ValueError, AttributeError):
            return 'plain'
        if kind in WORK_EVENTS:
            return 'work'
        if kind == 'retry':
            return 'retry'
    return 'plain'


def refusal_line(line):
    """True for a line that says the door refused: a retry event, or a non-work line with a refusal word (RETRY_LINE)"""
    kind = line_kind(line)
    return kind == 'retry' or (kind == 'plain' and bool(RETRY_LINE.search(line or '')))


def door_text(out):
    """the output without the agent's work events: what the door itself said (retry and error events, plain lines)"""
    return '\n'.join(ln for ln in (out or '').splitlines() if line_kind(ln) != 'work')


def out_shape(out):
    """DOOR-SHAPE (engine 12-18): (lines, retry lines) of a door's output - numbers only, never its text: these job logs are
    public. 12-18 03:07-04:07Z git11's step-5-preview door printed 1.3 MB in 3600 s and changed nothing, and its stall cut
    never fired because every printed line resets it (run_agent); whether such an hour is a 429 retry loop (cut it) or real
    work cut before its first write (keep it) could not be read from the log."""
    lines = [ln for ln in (out or '').splitlines() if ln.strip()]
    return len(lines), sum(1 for ln in lines if refusal_line(ln))


# DOOR-CARRY (engine 12-19, row t_2612190810066165d9): 12-19 05:00-07:45Z the runners' refused doors cost 31,214 s against 16,661 s
# of agent turns that ended; inkling-2-small alone 20 tries = 18,337 s, each 'rc 125 in 685-1066 s, no change; 11-16 lines': it read
# the row's files, then hung. run_row kept a session only on rc 124 and only for that same door, so the next door of the walk began
# the row from zero. `opencode run --session <id> -m <model>` continues a stored session on another model (tmp/carry_exp 12-19).
CARRY_TOOLS = 2


def tool_calls(out):
    """how many tool_use events a turn printed: its real work (reads, edits, commands), never the door's retry or error lines"""
    n = 0
    for ln in (out or '').splitlines():
        s = ln.strip()
        if s.startswith('{') and 'tool_use' in s:
            try:
                n += json.loads(s).get('type') == 'tool_use'
            except (ValueError, AttributeError):
                continue
    return n


def carry_after(rc, out, took, resumed, sid):
    """DOOR-CARRY: the session the next door continues after a door that ended with no change, or None (it starts the row).
    `resumed` is the session this door continued (None for a fresh turn); `sid` the session its turn ran in.
    A turn that ran CARRY_TOOLS tool calls or more, or was cut at its budget (rc 124), hands its own session on. A resumed door
    that refused (a refusal line), hung or failed slowly says nothing about the session: it goes on unchanged. A resumed door
    that failed quickly with no tool call and no refusal line could not use the session, so the next door starts fresh."""
    if sid and (rc == 124 or tool_calls(out) >= CARRY_TOOLS):
        return sid
    if not resumed:
        return None
    if rc not in (124, 125) and took < DOOR_S and not out_shape(out)[1] and not tool_calls(out):
        return None
    return resumed


def door_failed(rc, out, took):
    """True when the door, not the model, failed: a refusal word in what the door said (door_text), or a non-zero exit within DOOR_S"""
    low = door_text(out).lower()
    if rc in (124, 125):        # HANG-COOL: a turn cut at its budget or its stall, with no change, is the door's fault
        return True
    return rc != 0 and (took < DOOR_S or any(w in low for w in REFUSED))


def door_refused(rc, out):
    """BURST-QUOTA-CHECKPASS (row t_261220103734f76d05): True when a non-zero, non-cut turn was aborted by a door
    refusal (REFUSED word in door_text, never tool reads). False for rc == 0 (finished, even after a recovered
    retry) and rc in (124, 125) (budget or stall cut that keeps its changes)."""
    if rc in (0, 124, 125):
        return False
    low = door_text(out).lower()
    return any(w in low for w in REFUSED)


def transient(rc, out, took):
    """RUNNER-STRONG: True for a quick busy refusal (429 / 503 in under QUICK_S, no quota, payment or auth word): the same
    strong door is worth another try after a short wait, never a fall down the chain"""
    if rc in (0, 124, 125) or took >= QUICK_S:
        return False
    low = door_text(out).lower()                 # DOOR-LINES
    return any(w in low for w in TRANSIENT) and not any(w in low for w in HARD) and not day_spent(out)


def busy_wait(attempt):
    """the jittered wait before the same door is asked again (RETRY_S, a little longer on the second try)"""
    lo, hi = RETRY_S
    return random.randint(lo, hi) + attempt * 10


def count_slow(slow, models, full, took):
    """ONE slow try against ATTEMPTS per MODEL (D5): keys of one provider share a door, so 3 hung keys of the top model
    burn 1, not 3 - per-try counting spent all 6 on the first two multi-key models and the walk never reached the
    answering models below them. `models` is the caller's set of models already counted this row."""
    if took >= DOOR_S and full not in models:
        models.add(full)
        slow[0] += 1
    return slow[0]


FAILS = {}   # NO-ONE-HIT: (model, key index) -> failures in a row on this runner


def day_spent(out):
    """NO-ONE-HIT: True only when the provider's own refusal says a PER-DAY allowance is spent (Google's quotaId
    '...PerDay...', OpenRouter's 'free-models-per-day'); a per-minute or unnamed 'quota' is a busy door, never a day's rest"""
    low = door_text(out).lower().replace(' ', '').replace('_', '').replace('-', '')     # DOOR-LINES: never a tool read's 'daily'
    return any(w in low for w in ('perday', 'daily', 'requestsperday'))


def quota_reset(full, now=None):
    """when a key whose provider said its per-day allowance is spent is asked again: Google's free day resets at midnight
    Pacific (08:00Z, its documented reset); any other provider is asked again in QUOTA_RECHECK_S (one try, never a guess)"""
    now = time.time() if now is None else now
    if full.startswith('google/'):
        t = time.gmtime(now)
        reset = calendar.timegm((t.tm_year, t.tm_mon, t.tm_mday, 8, 0, 0))
        return reset if reset > now else reset + 86400
    return now + QUOTA_RECHECK_S


def cool(full, i, rc, nkeys=1, busy=False, out='', now=None):
    """NO-ONE-HIT (the admin 12-17 ~1:4x PM local: "for one refuse or few refuse you blocking entire providers ... your best
    warrior got 1 hit and you withdraw the entire army"; "some models are unlimited"): one failure cools NOTHING - the next
    row asks the strongest door again. Only THIS key of THIS model is ever skipped, and only (a) when its provider's own
    words say the key's per-day allowance is spent, until that provider's reset, or (b) after FAIL_STREAK failures in a row
    on that key, for STREAK_COOL_S. Never another key, never the model, never the provider. REVERSES: the 900 s cool on
    every refusal and HANG-COOL's 3 h block of every key of a model after one hang (d65e0e0, 3b43d78) - why: one hit
    withdrew the strongest models for hours and the fleet ran on AA 14-29. Caller holds LOCK."""
    now = time.time() if now is None else now
    if day_spent(out) and not busy:
        COOL[(full, i)] = quota_reset(full, now)
        FAILS.pop((full, i), None)
        return
    n = FAILS.get((full, i), 0) + 1
    FAILS[(full, i)] = n
    if n >= FAIL_STREAK:
        COOL[(full, i)] = now + STREAK_COOL_S
        FAILS[(full, i)] = 0

def answered(full, i):
    """NO-ONE-HIT: a door that answered starts its failure count again"""
    FAILS.pop((full, i), None)

def attempts(entries, offset, now=None, limit=ATTEMPTS):
    """the (full, prov, model, key index, key) order for one row: each entry's keys from this agent's offset, cooled pairs
    left out, at most `limit` (ATTEMPTS)"""
    now = time.time() if now is None else now
    out = []
    for full, prov, model, keys in entries:
        for j in range(len(keys)):
            i = (offset + j) % len(keys)
            if COOL.get((full, i), 0) > now:
                continue
            out.append((full, prov, model, i, keys[i]))
            if len(out) >= limit:
                return out
    return out


def walk_doors(entries, offset, slow, limit=60):
    """LIVE-COOL (12-12): the doors one row walks, each picked when the one before has ended, so a key another agent on this
    runner cooled in the meantime is skipped (12-12 10:53Z: ten agents each sat 7 min on three keys of one hung door, 21 min
    a row, because the list was taken once at the row's start). Only slow tries count against ATTEMPTS (the caller counts
    one per model via count_slow, for a try that took DOOR_S or more): a refusal that comes in seconds is cooled and costs nothing, so the walk goes
    on down the chain (12-12: six tries on two doors that refused in 2 s ended rows 'no change after 2 s' with working doors
    below them)."""
    seen = set()
    while len(seen) < limit and slow[0] < ATTEMPTS:
        nxt = next((a for a in attempts(entries, offset, limit=limit) if (a[0], a[3]) not in seen), None)
        if nxt is None:
            return
        seen.add((nxt[0], nxt[3]))
        yield nxt


def tried_text(tried, n=400):
    """the doors tried for a row's note: all of them up to 6, else the first 3, the count left out and the last 3 (a walk down
    the chain can be long and the note cut at n characters hid the doors that ended it)"""
    t = tried if len(tried) <= 6 else tried[:3] + ['... %d more ...' % (len(tried) - 6)] + tried[-3:]
    return ', '.join(t)[:n]


def refusal_words(out):
    """the fixed REFUSED words found in a door's output, comma-joined, else 'none': why a door failed, for the public log
    (the words of our own list only, never a line of the output)"""
    low = door_text(out).lower()                 # DOOR-LINES
    return ','.join(w for w in REFUSED if w in low) or 'none'


def preflight_end_note(name, full, rc, took, words, minutes):
    """RECORD-EVERY-TRY (engine_helper2 12-21, row t_261221122628f4f331): the board note of a door that ended at the 1-token
    preflight - no response headers within PREFLIGHT_S (rc 125, words 'no_headers') or a refusal (rc 1, the door's own words).
    It has the form of the note a failed agent turn writes, 'BURST gitN: door X ended (rc R in S s, no change: <codes>; ..)',
    the one the hub's runner_doors counts as an end with its codes (command_center/runner_doors.py DOOR_RX). Before this the two
    preflight branches of run_row only logged to the job and appended to the row's tried list: 12-21 05:53-11:21Z one runner's
    nvidia/z-ai/glm-5.3-flash gave 47 silent and 94 refused asks and runner_doors read ended 2, no code for the rest."""
    return ('BURST %s: door %s ended (rc %s in %d s, no change: %s; 0 lines, 0 refusal lines, no turn started: the 1-token preflight '
            'ended it); the next door of the chain takes the row now, up to %d min' % (name, full, rc, took, words, minutes))


def skills_loaded(out):
    """The skills a run really loaded, read from opencode's JSON events: the log's proof that the kit reached it."""
    names = []
    for line in out.splitlines():
        if '"tool":"skill"' not in line:
            continue
        try:
            inp = json.loads(line)['part']['state']['input']
            name = inp.get('id') or inp.get('name')
        except (ValueError, KeyError, TypeError, AttributeError):
            continue
        if name and name not in names:
            names.append(name)
    return names


def pulse(hub, rid, text):
    """TURN-NOTES (engine 12-17): a progress note that never stops the row when the hub refuses it. A runner agent works one
    row up to AGENT_S + CHECK_S (75 min) and said nothing on the board until the end; 12-17 17:40Z the board's pulse re-offered
    18 such rows as silent, and engine cancelled the run that was working them (16 agent-hours lost). A note when the turn
    starts and one when it ends keep a working row visibly alive."""
    try:
        hub.note(rid, text)
    except Exception as e:                           # noqa: BLE001 (a progress note never stops the work)
        log(rid, 'progress note not written:', str(e)[:80])


def run_row(name, hub, row, entries, offset, until):
    rid = row['id']
    branch = 'burst/' + rid
    wt = os.path.join(WORK, rid)
    fix = newest_fix(row, name)
    try:     # BRIEF-FIRST (engine 12-10): 12-10 00:14-11:08Z every row's brief sat where the seats may not read it
        brief = hub.brief(row.get('brief_rel'))
    except urllib.error.HTTPError as e:
        if e.code in (401, 403, 404):
            log(name, rid, 'brief not readable:', http_why(e))
            hub.note(rid, 'BURST %s: the brief %s is not readable by this seat (HTTP %s); the row waits until its brief_rel '
                          'names a brief the seat can read' % (name, row.get('brief_rel'), e.code))
            return 'nobrief'
        raise
    sh(['git', 'fetch', '-q', 'origin'], cwd=ROOT)
    sh(['git', 'worktree', 'remove', '--force', wt], cwd=ROOT)
    start_ref = resume_ref(branch, fix)                            # RESUME-BRANCH: '' = a fresh attempt from origin/main
    rc, out = sh(['git', 'worktree', 'add', '-q', '-B', branch, wt, start_ref or 'origin/main'], cwd=ROOT)
    if rc:
        log(name, rid, 'worktree failed rc', rc)
        return 'error'
    with open(os.path.join(wt, '.git'), encoding='utf-8') as f:
        gitdir = f.read().split(':', 1)[1].strip()
    os.makedirs(os.path.join(gitdir, 'info'), exist_ok=True)
    with open(os.path.join(gitdir, 'info', 'exclude'), 'a', encoding='utf-8') as f:
        f.write('\nopencode.json\n.opencode/\n')
    genv = {'GIT_AUTHOR_NAME': name, 'GIT_AUTHOR_EMAIL': name + '@b4l.invalid', 'GIT_COMMITTER_NAME': name,
            'GIT_COMMITTER_EMAIL': name + '@b4l.invalid'}
    conflict = False
    if start_ref:
        mrc, _ = sh(['git', 'merge', '-q', '--no-edit', 'origin/main'], cwd=wt, env=dict(os.environ, **genv))
        if mrc:
            sh(['git', 'merge', '--abort'], cwd=wt)
            conflict = True
        _, kept = sh(['git', 'rev-list', '--count', 'origin/main..' + start_ref], cwd=wt)
        log(name, rid, 'resume', start_ref, '(%s commit(s) of the last attempt; %s)' % (
            kept.strip() or '?', 'conflicts with origin/main: the agent merges' if conflict else 'origin/main merged'))
    _, start = sh(['git', 'rev-parse', 'HEAD'], cwd=wt)
    start = start.strip() or 'origin/main'      # RESUME-BRANCH: this attempt's own commits are counted from here, never main
    prompt = prompt_for(name, row, brief) + resume_text(start_ref, conflict)
    pulse(hub, rid, 'BURST %s: working on this row now: one agent turn of up to %d min on each door it tries (a note at each door '
                    'change), then a check pass and the tests; READY or a note follows' % (name, AGENT_S // 60))
    env = dict({'PATH': os.environ.get('PATH', ''), 'HOME': os.environ.get('HOME', ''), 'LANG': 'C.UTF-8'}, **genv)
    rc, out, took, model, tried, slow, slow_models = 1, '', 0, '', [], [0], set()
    full, i, first = '', 0, None
    session_key = (name, wt)
    revision = (fix, row.get('brief_rel'), brief)
    with LOCK:
        saved_revision, carry = CUT_SESSIONS.get(session_key, (None, None))
        if saved_revision != revision:
            CUT_SESSIONS.pop(session_key, None)
            carry = None
    resume_sid = None
    late = False
    door_ok = False
    refused_dirty = False
    for full, prov, mname, i, key in walk_doors(entries, offset, slow):
        if until - time.time() - ROW_MARGIN_S < DOOR_MIN_S:
            # JOB-END: 12-19 08:57-09:30Z (until 09:02Z) six agents made 46 attempts on 60 s doors past the job's end, which ran
            # on 28 min to 15 min short of the job's 350-min kill; the row's work so far is committed and pushed below
            late = True
            log(name, rid, "the job's time is up: no door starts with %d s left; the row's work so far goes to its branch" %
                max(0, int(until - time.time())))
            break
        pf, pf_took = door_gate(prov, mname, key, say=lambda why, w, took: log(
            name, rid, 'door busy:', full, 'key', i + 1, '(%s in %d s): the same door again in %d s' % (refusal_words(why), took, w)))
        if isinstance(pf, str):
            # STATUS-PREFLIGHT: the door refused the 1-token request and its re-asks: no turn, so no session, carry or note changes
            tried.append('%s#%d %s at the door' % (full, i + 1, refusal_words(pf)))
            nkeys = next((len(e[3]) for e in entries if e[0] == full), 1)
            with LOCK:
                cool(full, i, 1, nkeys, busy=transient(1, pf, 1), out=pf)     # NO-ONE-HIT: one failure, as a refused turn
            log(name, rid, 'door refused:', full, 'key', i + 1, 'rc', 1, 'in', pf_took, 's: the next door (%d bytes out, %d lines, '
                '%d retry lines, why: %s)' % ((len(pf),) + out_shape(pf) + (refusal_words(pf),)))
            pulse(hub, rid, preflight_end_note(name, full, 1, pf_took, refusal_words(pf), AGENT_S // 60))   # RECORD-EVERY-TRY
            continue
        if pf is False:
            # DOOR-PREFLIGHT: a silent door costs PREFLIGHT_S here, not an agent turn of four header waits
            tried.append('%s#%d no headers in %d s' % (full, i + 1, PREFLIGHT_S[prov]))
            with LOCK:
                cool(full, i, 125)
            log(name, rid, 'door silent:', full, 'key', i + 1, 'gave no response headers to a 1-token request in',
                PREFLIGHT_S[prov], 's: the next door')
            pulse(hub, rid, preflight_end_note(name, full, 125, PREFLIGHT_S[prov], 'no_headers', AGENT_S // 60))   # RECORD-EVERY-TRY
            continue
        resume_sid = carry
        cfg, model = oc_config(prov, mname)
        with open(os.path.join(wt, 'opencode.json'), 'w', encoding='utf-8') as f:
            json.dump(cfg, f)
        cmd = ['opencode', 'run', '--format', 'json', '--standalone', '--auto', '-m', model]
        if resume_sid:
            cmd += ['--session', resume_sid, 'Continue the current row from the exploration already in this session. '
                    'Complete and verify the row as instructed.']
            log(name, rid, 'resuming the cut session of an earlier door on', full, 'key', i + 1)
        else:
            cmd.append(prompt)
        for attempt in range(RETRY_TRIES + 1):           # RUNNER-STRONG: a busy strong door is asked again, not left
            prior_sid = None if resume_sid else root_session(wt)
            budget = max(DOOR_MIN_S, until - time.time() - ROW_MARGIN_S)   # UNCAP-1221: the job's time left, never AGENT_S
            t0 = time.time()
            fw = FirstWrite(wt)                          # DOOR-YIELD: when this turn first changes its worktree
            RUN_STATS.last = None                        # RETRY-RUN-METER: run_agent leaves this turn's stats here
            try:
                rc, out = run_agent(cmd, cwd=wt, env=dict(env, OC_KEY=key), budget=budget, alive=lambda: store_activity(wt))
            finally:
                first = fw.stop()
            took = int(time.time() - t0)
            rstats = getattr(RUN_STATS, 'last', None) or {}
            if rstats.get('retries'):                   # RETRY-RUN-METER: seconds/retries of each recovered run, the wait asked
                log(name, rid, 'retry runs:', full, 'key', i + 1, 'rc', rc, 'in', took, 's, retries', rstats['retries'],
                    'recovered', ','.join('%ds/%d' % r for r in rstats['recovered']) or '-', 'longest wait asked',
                    rstats['asked'], 's')
            if rstats.get('gaps'):                      # STALL-GAP: the silences of GAP_MIN_S+ that ended in more output
                log(name, rid, 'silent gaps:', full, 'key', i + 1, 'rc', rc, 'in', took, 's, ended',
                    ','.join('%ds' % g for g in rstats['gaps']), 'stall cut', STALL_S, 's (a turn past', STALL_WORK_BYTES, 'bytes:', STALL_WORK_S, 's)')
            if attempt >= RETRY_TRIES or not transient(rc, out, took):
                break
            # BUSY-SESSIONS (engine 12-18, row t_2612181231314a10a7): a busy attempt did no work either, so its session is no
            # session to judge; 12-18 the 429 retries of orca deepseek read as 84 sessions with no sub-agent (vitals free_power
            # RED for git33, git35, git36) while no deepseek turn ran
            refused_session(out, wt)
            wait = busy_wait(attempt)
            log(name, rid, 'door busy:', full, 'key', i + 1, '(%s in %d s): the same door again in %d s' %
                (refusal_words(out), took, wait))
            time.sleep(wait)
        count_slow(slow, slow_models, full, took)
        tried.append('%s#%d rc %s %ds' % (full, i + 1, rc, took))
        _, n_ahead = sh(['git', 'rev-list', '--count', start + '..HEAD'], cwd=wt)
        _, dirty = sh(['git', 'status', '--porcelain', '--', '.', ':!opencode.json'], cwd=wt)
        changed = n_ahead.strip() not in ('', '0') or bool(dirty.strip())
        if (changed and not door_refused(rc, out)) or not door_failed(rc, out, took):
            door_ok = True
            with LOCK:
                answered(full, i)
                if resume_sid:
                    REFUSED_SIDS.discard(resume_sid)
            carry = None
            break
        refused_sid = refused_session(out, wt)
        # A silent fresh turn can hand off only a root created during its own attempt.
        cut_sid = resume_sid or session_of(out)
        if not cut_sid and refused_sid != prior_sid:
            cut_sid = refused_sid
        carry = carry_after(rc, out, took, resume_sid, cut_sid)
        if changed:
            refused_dirty = True
            if not carry:
                # BURST-QUOTA-CHECKPASS: a fresh next door must not inherit broken partial stubs from a 429-aborted turn
                sh(['git', 'reset', '-q', '--hard', start], cwd=wt)
                sh(['git', 'clean', '-q', '-fd', '-e', 'opencode.json', '-e', '.opencode/'], cwd=wt)
        nkeys = next((len(e[3]) for e in entries if e[0] == full), 1)
        with LOCK:
            cool(full, i, rc, nkeys, busy=transient(rc, out, took), out=out)   # NO-ONE-HIT: quota or a streak cools this key
        log(name, rid, 'door refused:', full, 'key', i + 1, 'rc', rc, 'in', took, 's: the next door (%d bytes out, %d lines, %d retry lines, why: %s)' %
            ((len(out or ''),) + out_shape(out) + (refusal_words(out),)))
        # DOOR-PULSE (engine 12-18): each door gets a fresh budget of up to AGENT_S, so a row that walks doors was silent past
        # 100 min (git1 Q1 12-18 01:22:32Z -> 03:03:52Z) and its lease ran out; the board hears each door change as it happens
        what = ('partial edits carried' if carry else 'partial edits discarded') if changed else 'no change'
        pulse(hub, rid, 'BURST %s: door %s ended (rc %s in %d s, %s: %s; %d lines, %d refusal lines); the next door of the '
                        'chain takes the row now, up to %d min' % ((name, full, rc, took, what, refusal_words(out) or 'no output') + out_shape(out)
                                                                   + (AGENT_S // 60,)))
    else:
        if not tried:
            hub.note(rid, 'BURST %s: every door of the chain is cooling on this runner; the row waits' % name)
            return 'cut' if carry else 'cooling'
    if not door_ok and refused_dirty:
        # BURST-QUOTA-CHECKPASS: every door refused after a quota-aborted turn left partial edits - never commit/push broken stubs
        sh(['git', 'reset', '-q', '--hard', start], cwd=wt)
        sh(['git', 'clean', '-q', '-fd', '-e', 'opencode.json', '-e', '.opencode/'], cwd=wt)
        carry = None
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, '%s_%s.jsonl' % (name, rid)), 'w', encoding='utf-8') as f:
        f.write(out)
    sh(['git', 'add', '-A', '--', '.', ':!opencode.json'], cwd=wt, env=dict(os.environ, **genv))
    sh(['git', 'commit', '-q', '-m', '%s: the agent left these changes uncommitted' % rid], cwd=wt, env=dict(os.environ, **genv))
    _, ahead = sh(['git', 'rev-list', '--count', start + '..HEAD'], cwd=wt)
    ahead = int(ahead.strip() or 0) if ahead.strip().isdigit() else 0
    # The session belongs to this job, and agent_loop needs time to start another row.
    if until - time.time() < MIN_ROW_S + ROW_MARGIN_S:
        carry = None
    with LOCK:
        if carry and not ahead:
            CUT_SESSIONS[session_key] = (revision, carry)
        else:
            CUT_SESSIONS.pop(session_key, None)
    log(name, rid, 'agent rc', rc, 'in', took, 's,', ahead, 'commit(s), door', full or 'none', 'key', i + 1,
        'first write', first_write_text(first))     # DOOR-YIELD: goodput per door, and when a turn starts writing
    if ahead:
        pulse(hub, rid, 'BURST %s: the agent turn ended (rc %s in %d s, %d commit(s)); the check pass and the tests run next, '
                        'then the push' % (name, rc, took, ahead))
    log(name, rid, 'skills loaded:', ', '.join(skills_loaded(out)) or 'none')
    if not ahead:
        if carry:
            pulse(hub, rid, 'BURST %s: a cut session is retained for the next attempt on this row' % name)
            return 'cut'
        hub.note(rid, 'BURST %s: no change after %d s (agent rc %s; doors tried: %s)%s; the row stays open for the lead'
                 % (name, took, rc, tried_text(tried), ' - the runner job reached its deadline' if late else ''))
        return 'nothing'
    sid = resume_sid or session_of(out) or root_session(wt)
    ask = check_ask(sid)
    if CHECK_S and model and ask and until - time.time() > 360:   # CHECK-PASS: no checker ran on a changed branch
        cout, model, key = run_check_pass(name, rid, wt, env, genv, prompt, ask, sid, model, key, full, i,
                                          entries, offset, until)
        out += cout
    study = study_file(brief)
    why = stub_why(wt, study)
    if why and model and until - time.time() > 360:
        src, sout = run_agent(check_cmd(model, sid, prompt, 'Before your branch is pushed: ' + why + '. Write it now, commit, '
                                        'and do not stop at a note or a plan.'), cwd=wt, env=dict(env, OC_KEY=key),
                              budget=max(60, until - time.time() - 300), alive=lambda: store_activity(wt))   # UNCAP-1221
        with open(os.path.join(OUT, '%s_%s.jsonl' % (name, rid)), 'a', encoding='utf-8') as f:
            f.write(sout)
        sh(['git', 'add', '-A', '--', '.', ':!opencode.json'], cwd=wt, env=dict(os.environ, **genv))
        sh(['git', 'commit', '-q', '-m', '%s: the study turn left these changes uncommitted' % rid], cwd=wt,
           env=dict(os.environ, **genv))
        why = stub_why(wt, study)
        log(name, rid, 'study turn rc', src, '-', why or 'the study has its body')
    drop_ledger(wt, dict(os.environ, **genv))      # GATES-LEDGER: before the tests and the READY sha, so the pushed tip is the tested one
    trc, tout = sh([sys.executable, '-m', 'pytest', '-q', '-p', 'no:cacheprovider'], cwd=wt, timeout=TEST_S)
    tail = [ln for ln in tout.strip().splitlines() if ln.strip()][-1:] or ['no test output']
    _, sha = sh(['git', 'rev-parse', 'HEAD'], cwd=wt)
    pushed = push_branch(name, hub, rid, branch, wt)
    if pushed:
        return pushed
    if why:
        hub.note(rid, 'BURST %s: not READY: %s' % (name, why))
        return 'stub'
    if trc == 0:
        seen = 'SEEN: pytest on the branch: %s (agent %d s, model %s)' % (tail[0][:160], took, model)
        if len(tried) > 1:     # D5: a seat that fell down the chain shows WHY in its row note (the doors tried before it answered)
            seen += '; doors tried: %s' % tried_text(tried)
        hub.note(rid, seen)
        hub.note(rid, 'READY %s %s' % (branch, sha.strip()[:12]))
        return 'ready'
    hub.note(rid, 'BURST %s: %s pushed with RED tests: %s' % (name, branch, tail[0][:160]))
    return 'red'


BURST_ON_URL = 'https://raw.githubusercontent.com/%s/main/burst/BURST_ON' % os.environ.get('GITHUB_REPOSITORY',
                                                                                    'Bull4LifeOS/fleet')
_ON = {'t': 0.0, 'on': True}


def burst_on(read=None):
    """burst/BURST_ON on main, read at most every 10 min: a commit of 0 ends every worker within ~15 min (raw cache)"""
    with LOCK:
        if time.time() - _ON['t'] < 600:
            return _ON['on']
        _ON['t'] = time.time()
    try:
        if read:
            text = read()
        else:
            with urllib.request.urlopen(BURST_ON_URL + '?t=%d' % int(time.time()), timeout=20) as r:
                text = r.read().decode('utf-8', 'replace')
        on = text.strip() == '1'
    except Exception:  # noqa: BLE001 - an unreadable file keeps the last answer
        on = _ON['on']
    with LOCK:
        _ON['on'] = on
    return on


def _pick_mappings(entry):
    """the mapping (row) dicts carried by one todo entry, or [entry] when entry itself is a mapping.

    agent_loop's todo holds 3-tuples ``(r, full, k)``; the score/cost/blocked live on the row dicts ``r`` and ``full``.
    A test or caller may also pass a bare mapping, a tuple/list of mappings, or a single entry - all are read the same way."""
    if entry is None:
        return []
    getter = getattr(entry, 'get', None)
    if callable(getter):
        return [entry]
    out = []
    if isinstance(entry, (list, tuple)):
        for part in entry:
            g = getattr(part, 'get', None)
            if callable(g):
                out.append(part)
    return out


def pick_first(todo):
    """the todo entry to work next: highest gain per cost first, board order on ties.

    Orders ``todo`` by ``superleader.queue.value`` of its row dicts (gain per cost; an unscored row counts 0, so rows the
    board has not estimated keep today's exact board order). Blocked rows are never chosen while an unblocked row remains.
    Imports ``superleader.queue`` lazily and falls back to ``todo[0]`` in board order when the kit is absent or unreadable,
    so a broken import can never stop a seat."""
    try:
        entries = list(todo)
    except Exception:  # noqa: BLE001 - a non-iterable todo is treated as one entry
        entries = [todo]
    if not entries:
        return None
    try:
        if ROOT not in sys.path:
            sys.path.append(ROOT)
        from superleader import queue
    except Exception:  # noqa: BLE001 - kit absent: board order, never a stop
        return entries[0]

    def _value(entry):
        mappings = _pick_mappings(entry)
        if not mappings:
            return 0.0
        vals = []
        for m in mappings:
            try:
                vals.append(queue.value(m))
            except Exception:  # noqa: BLE001 - one bad row does not sink the ranking
                vals.append(0.0)
        return max(vals) if vals else 0.0

    def _blocked(entry):
        for m in _pick_mappings(entry):
            try:
                if m.get('blocked'):
                    return True
            except Exception:  # noqa: BLE001
                continue
        return False

    live = [e for e in entries if not _blocked(e)]
    pool = live if live else entries
    # stable sort: equal gain per cost keeps today's board order
    ordered = sorted(pool, key=lambda e: -_value(e))
    return ordered[0] if ordered else entries[0]


def agent_loop(n, entries, token, until, stats, hub=None):
    """WORKER LOOP (the admin 12-06 21:30Z: "the runner should stay alive and taking tasks non stop for 5.5hours just like
    the phones do"): claim the next row, work it to its end, post the result, claim the next; an empty queue waits NAP_S
    and asks again. It ends at the job's time (a row starts only with MIN_ROW_S + ROW_MARGIN_S left), on BURST_ON 0, when the
    board refuses the seat (401/403), or after IDLE_S with no row it can work (BURST-TODO-STATUS, engine 12-10: a drained
    queue must not hold 5 runners for 5.5 h; burst_feeder dispatches a new run when rows are open again). The idle end is
    gated by superleader.zombie's gate (H-ZOMBIE-WIRE, engine 12-20, row t_261220054207f7046b): a seat that would end idle
    while rows it can still take remain open on the board does not end idle - it asks again after NAP_S (the open row keeps
    the seat alive) instead of idling past it.
    A row gets two ordinary tries per FIX and brief_rel. A cut continuation can retry after a pause within the job's
    deadline. A row whose brief was unreadable is tried again once its brief_rel changes. Returns why it ended."""
    name = 'git%d' % n
    hub = hub or Hub(name, token)
    tries, idle_since, may_claim, waited = {}, time.time(), True, False
    retry_after = {}
    while True:
        if until - time.time() < MIN_ROW_S + ROW_MARGIN_S:
            log(name, 'less than %d min left in the job: ends' % ((MIN_ROW_S + ROW_MARGIN_S) // 60))
            return 'time'
        if not burst_on():
            log(name, 'burst/BURST_ON is 0: ends')
            return 'off'
        rows_seen = None                     # the sweep's answer; None when the board did not answer
        open_rows = 0                        # rows the seat can still take: todo/open status, not sent back, not exhausted
        try:
            todo = []
            now = time.time()
            rows = list(hub.rows())
            for r in rows:
                full = hub.row(r['id'])
                k = (r['id'], newest_fix(full, name), full.get('brief_rel') or r.get('brief_rel'))
                status = str(r.get('status') or full.get('status'))
                if status in CLAIM_STATUS and waiting(full, name) and tries.get(k, 0) < 2:
                    open_rows += 1
                if tries.get(k, 0) < 2 and now >= retry_after.get(k, 0) and waiting(full, name):
                    todo.append((r, full, k))
            rows_seen = rows
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):
                log(name, 'board refused the seat (%s): ends' % http_why(e))
                return 'refused'
            log(name, 'board answered %s: waits %d s' % (http_why(e), NAP_S))
            todo = None
        except Exception as e:  # noqa: BLE001 - a flaky link: wait and ask again
            log(name, 'board unreachable:', type(e).__name__)
            todo = None
        if not todo:                         # an empty queue or a board that did not answer: no work for this agent
            with LOCK:                       # SIBLING-WAIT: the runner is idle only when no agent of it works a row
                busy = sorted(RUNNER['busy'])
                quiet_since = max(idle_since, RUNNER['last_busy'])
            if not busy and time.time() - quiet_since >= IDLE_S:
                if rows_seen is not None:  # the board answered: does anything remain open?
                    # H-ZOMBIE-WIRE (engine 12-20, row t_261220054207f7046b): an idle seat is refused while open rows
                    # remain on the board - the open row keeps the seat alive - instead of ending idle past rows it can
                    # still take (the c07 exam case: "Idle: a turn ends idle while open rows it could take exist").
                    try:
                        if ROOT not in sys.path:
                            sys.path.append(ROOT)
                        from superleader import zombie
                        gate_open, _ = zombie.gate(
                            {'claim': None, 'session_live': True, 'last_seen_at': now, 'open_rows': open_rows}, now)
                    except Exception:  # noqa: BLE001 - a broken import is not evidence of anything
                        gate_open = 'pass'
                    if gate_open == 'refuse':
                        log(name, 'idle would leave %d open row(s) behind: waits %d s and asks the board again' % (
                            open_rows, NAP_S))
                        time.sleep(NAP_S)
                        continue
                log(name, 'no row to work for %d min on this runner: ends' % (IDLE_S // 60))
                return 'idle'
            if busy and time.time() - idle_since >= IDLE_S and not waited:
                log(name, 'no row for %d min: waits for its siblings (%s) and asks again every %d s' % (
                    IDLE_S // 60, ', '.join(busy), NAP_S))
                waited = True
            time.sleep(NAP_S)
            continue
        waited = False
        row, full, k = pick_first(todo)
        tries[k] = tries.get(k, 0) + 1
        with LOCK:
            RUNNER['busy'].add(name)         # SIBLING-WAIT: an agent of this runner with no row waits while this one works
        try:
            if may_claim and str(row.get('status') or full.get('status')) in CLAIM_STATUS:
                try:
                    hub.claim(row['id'])
                except urllib.error.HTTPError as e:
                    if e.code != 403:
                        raise
                    # CLAIM-403 (engine 12-10, run 48536450204): the hub refuses a git seat's claim; the 222 rows the burst
                    # finished were all worked unclaimed, so the agent works its rows as before and stops asking
                    may_claim = False
                    log(name, 'claim refused (%s): works its rows unclaimed' % http_why(e))
            verdict = run_row(name, hub, full, entries, n, until)   # the full row: its notes carry a FIX
        except Exception as e:  # noqa: BLE001 - one row's fault never ends the agent
            log(name, row['id'], 'error', http_why(e))
            verdict = 'error'
        finally:
            with LOCK:
                RUNNER['busy'].discard(name)
                RUNNER['last_busy'] = time.time()
        if verdict in ('nobrief', 'workflow'):
            tries[k] = 2                     # noted once; the row comes back when its brief_rel changes or a FIX comes
        else:
            idle_since = time.time()         # a row worked: the idle clock starts again
            if verdict == 'cut':
                tries[k] -= 1
                retry_after[k] = idle_since + NAP_S
        with LOCK:
            stats.setdefault(name, {}).setdefault(verdict, 0)
            stats[name][verdict] += 1


def write_output(drained, path=None):
    """The runner job's output for the workflow's chain job: drained=1 when no agent ended on the job's time (each ran out
    of rows, was refused or saw BURST_ON 0), so no next run is chained onto an empty queue."""
    path = path if path is not None else os.environ.get('GITHUB_OUTPUT')
    if path:
        with open(path, 'a', encoding='utf-8') as f:
            f.write('drained=%d\n' % (1 if drained else 0))


def main(argv=None):
    ap = argparse.ArgumentParser(description='the SuperLeader burst on one runner')
    ap.add_argument('--runner', type=int, default=1)
    ap.add_argument('--agents', type=int, default=2)
    ap.add_argument('--model', default='opencode-go/beam-contributor')
    ap.add_argument('--hours', type=float, default=5.5)
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    allowed = free_models()
    secrets = {k: v for k, v in os.environ.items() if k.startswith(SECRET_PREFIXES) and v}   # each named in the job
    chain = effective_chain(load_chain())   # D5: a missing file walks FALLBACK_CHAIN (strongest first), never [a.model] alone
    entries = chain_for(chain, secrets, allowed)
    skipped = [c for c in chain if c not in allowed]
    if skipped:
        log('REFUSED (not on burst/free_models.txt, the money guard): %s' % ', '.join(skipped))
    dropped = keyless(chain, entries, allowed)
    if dropped:
        log('no key on this runner, skipped (not cooled): %s' % ', '.join(dropped))
    if not entries:
        log('no chain entry is both free-listed and keyed here: nothing to run')
        return 2
    log('chain: %s' % ' > '.join('%s (%d keys)' % (e[0], len(e[3])) for e in entries))
    until = time.time() + a.hours * 3600
    stats, threads, ends = {}, [], {}
    trials = load_trials()                          # MODEL-TRIALS-REVIVE: seats that walk an untried model first
    for i, n in enumerate(agent_numbers(a.runner, a.agents)):
        tok = secrets.get('HUB_GIT_%d' % n)
        if not tok:
            log('git%d has no HUB_GIT_%d secret: skipped' % (n, n))
            continue
        mine = trial_first(entries, trials.get('git%d' % n))
        if mine is not entries:
            log('git%d trial: %s first (burst/trials.json), then the chain' % (n, mine[0][0]))
        elif trials.get('git%d' % n):
            log('git%d trial %s not walked: not free-listed or no key on this runner' % (n, trials['git%d' % n]))
        t = threading.Thread(target=lambda n=n, tok=tok, mine=mine: ends.__setitem__('git%d' % n, agent_loop(n, mine, tok, until, stats)),
                             daemon=True)
        t.start()
        threads.append(t)
        time.sleep(STAGGER_S)                       # RUNNER-STRONG: 10 agents 5 s apart met Orca's burst limit at once
    log('runner %d: %d agent(s) on the chain from %s until %s' % (a.runner, len(threads), entries[0][0],
                                                  time.strftime('%H:%MZ', time.gmtime(until))))
    for t in threads:
        t.join()
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, 'summary.json'), 'w', encoding='utf-8') as f:
        json.dump({'runner': a.runner, 'chain': [e[0] for e in entries], 'stats': stats, 'ends': ends,
                   'subagents': session_counts()}, f, indent=1)
    drained = bool(ends) and 'time' not in ends.values()
    write_output(drained)
    log('summary', json.dumps(stats))
    log('ends', json.dumps(ends), '- drained' if drained else '')
    log('sessions [all, child] by model', json.dumps(session_counts()))
    return 0


def _selftest_board():
    """BURST-TODO-STATUS (engine 12-10): one agent against a fake hub shaped like the live one (12-10 11:11Z: the board
    files rows as 'todo' and answers status=open with the same todo rows). A todo row assigned to the agent is listed once,
    claimed, worked; then the agent, with nothing left, ends (IDLE_S) so its runner job ends."""
    board = {'t_todo': {'id': 't_todo', 'title': 'T', 'status': 'todo', 'assignee': 'git3',
                        'brief_rel': 'engine/current/brief/b.md', 'events': []}}
    calls, mode = [], {'claim': 'ok'}

    class _Resp:
        def __init__(self, body):
            self.body = body

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def read(self):
            return self.body

    def _opener(req, timeout=60):
        u = urllib.parse.urlparse(req.full_url)
        path, q = u.path[len(urllib.parse.urlparse(CC).path):], urllib.parse.parse_qs(u.query)
        calls.append((req.get_method(), path))
        if path == '/api/v2/tasks':
            st = {'open': 'todo'}.get(q['status'][0], q['status'][0])          # the hub's alias, measured 12-10
            body = {'tasks': [dict(r) for r in board.values() if r['status'] == st and r['assignee'] == q['assignee'][0]]}
        elif path.endswith('/claim'):
            if mode['claim'] == 'deny':                    # the live hub refuses a git seat's claim (12-10 11:33Z)
                raise urllib.error.HTTPError(req.full_url, 403, 'forbidden', {}, None)
            board[path.split('/')[-2]]['status'] = 'claimed'
            body = {'ok': True}
        elif path.endswith('/update'):
            board[path.split('/')[-2]]['events'].append({'by': 'git3', 'data': json.loads(req.data)})
            body = {'ok': True}
        elif path.startswith('/api/v2/tasks/'):
            body = {'task': json.loads(json.dumps(board[path.rsplit('/', 1)[1]]))}
        elif path == '/api/artifacts/read':
            if not q['rel'][0].startswith('engine/current/brief/'):   # a seat reads only the prefixes it was given
                raise urllib.error.HTTPError(req.full_url, 404, 'not found', {}, None)
            body = {'body': 'the brief'}
        else:
            body = {}
        return _Resp(json.dumps(body).encode('utf-8'))

    worked = []

    def _work(name, hub, row, entries, offset, until):
        worked.append((name, row['id'], hub.brief(row.get('brief_rel'))))
        hub.note(row['id'], 'READY burst/%s abc' % row['id'])
        return 'ready'
    keep = {k: globals().get(k) for k in ('run_row', 'IDLE_S', 'NAP_S')}
    real_open, ends = urllib.request.urlopen, {}
    urllib.request.urlopen = _opener
    globals().update(run_row=_work, IDLE_S=0, NAP_S=0)
    _ON.update(t=time.time(), on=True)
    try:
        assert [r['id'] for r in Hub('git3', 'x').rows()] == ['t_todo'], 'a todo row is listed once'
        t = threading.Thread(target=lambda: ends.update(git3=agent_loop(3, [], 'x', time.time() + 3 * 3600, {})), daemon=True)
        t.start()
        t.join(timeout=10)
        assert ('POST', '/api/v2/tasks/t_todo/claim') in calls, 'a todo row is claimed: %s' % calls
        assert worked == [('git3', 't_todo', 'the brief')], worked
        assert not t.is_alive() and ends == {'git3': 'idle'}, 'an agent with no row ends: %s' % ends
        # BRIEF-FIRST: a brief the seat may not read is noted once and the row waits; no worktree, no agent turn
        board['t_gl'] = {'id': 't_gl', 'title': 'G', 'status': 'claimed', 'assignee': 'git3',
                         'brief_rel': 'gitlead/current/plan/x.md', 'events': []}
        assert keep['run_row']('git3', Hub('git3', 'x'), board['t_gl'], [], 3, time.time() + 7200) == 'nobrief'
        assert 'not readable by this seat (HTTP 404)' in json.dumps(board['t_gl']['events'])
        n_calls = len(calls)
        assert agent_loop(3, [], 'x', time.time() + MIN_ROW_S + 60, {}) == 'time' and len(calls) == n_calls   # no row under 25 min
        # CLAIM-403: a refused claim never stops the work (the 222 rows the burst finished were all worked unclaimed)
        mode['claim'], ends = 'deny', {}
        board['t_403'] = {'id': 't_403', 'title': 'D', 'status': 'todo', 'assignee': 'git3',
                          'brief_rel': 'engine/current/brief/d.md', 'events': []}
        t = threading.Thread(target=lambda: ends.update(git3=agent_loop(3, [], 'x', time.time() + 3 * 3600, {})), daemon=True)
        t.start()
        t.join(timeout=10)
        assert ('git3', 't_403', 'the brief') in worked and ends == {'git3': 'idle'}, (worked, ends)
        # PICKUP-RELEASE: the live stall - a todo row whose newest seat note is READY, then the lead's RELEASE, is worked again
        board['t_rel'] = {'id': 't_rel', 'title': 'R', 'status': 'todo', 'assignee': 'git3', 'brief_rel': 'engine/current/brief/r.md',
                          'events': [{'by': 'git3', 'data': {'note': 'READY burst/t_rel abc'}},
                                     {'by': 'engine', 'data': {'note': 'HELP: 3 FIX rounds failed: the last reason: outside FILES'}},
                                     {'by': 'engine', 'data': {'note': 'RELEASE (engine 14:07Z): status back to todo'}}]}
        mode['claim'], ends = 'ok', {}
        t = threading.Thread(target=lambda: ends.update(git3=agent_loop(3, [], 'x', time.time() + 3 * 3600, {})), daemon=True)
        t.start()
        t.join(timeout=10)
        assert ('git3', 't_rel', 'the brief') in worked and ends == {'git3': 'idle'}, (worked, ends)
        # SIBLING-WAIT (engine 12-17, t_2612171605318f906b): git3 has no row while git4 works one; git3 must stay, take the row
        # filed for it mid-run, and both end 'idle' only after git4 is done (run 50084252350: agents ended alone at ~15:28Z)
        gate, ends = threading.Event(), {}
        board['t_long'] = {'id': 't_long', 'title': 'L', 'status': 'todo', 'assignee': 'git4',
                           'brief_rel': 'engine/current/brief/l.md', 'events': []}

        def _slow(name, hub, row, entries, offset, until):
            if row['id'] == 't_long':
                gate.wait(10)
            worked.append((name, row['id'], hub.brief(row.get('brief_rel'))))
            return 'ready'
        globals().update(run_row=_slow, NAP_S=0.01)
        t4 = threading.Thread(target=lambda: ends.update(git4=agent_loop(4, [], 'x', time.time() + 3 * 3600, {})), daemon=True)
        t4.start()
        for _ in range(200):
            if 'git4' in RUNNER['busy']:
                break
            time.sleep(0.01)
        t3 = threading.Thread(target=lambda: ends.update(git3=agent_loop(3, [], 'x', time.time() + 3 * 3600, {})), daemon=True)
        t3.start()
        time.sleep(0.3)
        assert t3.is_alive() and 'git3' not in ends, 'an agent with no row waits while a sibling works: %s' % ends
        board['t_mid'] = {'id': 't_mid', 'title': 'M', 'status': 'todo', 'assignee': 'git3',
                          'brief_rel': 'engine/current/brief/m.md', 'events': []}
        for _ in range(300):
            if ('git3', 't_mid', 'the brief') in worked:
                break
            time.sleep(0.01)
        assert ('git3', 't_mid', 'the brief') in worked, 'a row filed mid-run is taken by the waiting agent: %s' % worked
        gate.set()
        t4.join(timeout=10)
        t3.join(timeout=10)
        assert ends == {'git3': 'idle', 'git4': 'idle'} and not RUNNER['busy'], (ends, RUNNER)
        e404 = urllib.error.HTTPError(CC + '/api/artifacts/read?rel=a', 404, 'not found', {}, None)
        assert http_why(e404) == 'HTTP 404 on /api/artifacts/read' and http_why(OSError()) == 'OSError'
    finally:
        urllib.request.urlopen = real_open
        globals().update(keep)
        _ON['t'] = 0.0


def band_late(chain, aa, band=None):
    """RUNNER-BAND-CHECK: the (earlier, later) pairs where the later model outranks the earlier one by CHAIN_BAND points or more"""
    band = CHAIN_BAND if band is None else band
    return [(chain[i], chain[j]) for i in range(len(chain)) for j in range(i + 1, len(chain))
            if chain[i] in aa and chain[j] in aa and aa[chain[j]] - aa[chain[i]] >= band]


def _selftest_runner_strong():
    """RUNNER-STRONG + NO-ONE-HIT: one failure blocks no key, no model, no provider; a busy strong door is asked again; only
    the provider's own per-day words or 3 failures in a row skip ONE key; starts are staggered; the chain is strongest first"""
    import inspect
    assert transient(1, 'Error: 429 rate_limit from provider', 2) and transient(1, '503 overloaded', 5)
    assert transient(1, '429 You exceeded your current quota (GenerateRequestsPerMinutePerProject)', 3)   # per-minute: busy
    assert not transient(1, '429 quota exceeded: GenerateRequestsPerDayPerProjectPerModel-FreeTier', 3)
    assert not transient(1, '402 payment required', 2) and not transient(1, '401 unauthorized', 2)
    assert not transient(124, '429', 3600) and not transient(1, '503', QUICK_S) and not transient(0, '429', 2)
    COOL.clear()
    FAILS.clear()
    t0 = 1_800_000_000
    for rc in (1, 124):                                   # one refusal and one hang: nothing is cooled at all
        cool('x/strong', 0, rc, 3, out='429 rate limit', now=t0)
        assert not COOL, 'NO-ONE-HIT: one hit cooled %s' % COOL
    answered('x/strong', 0)
    for _ in range(FAIL_STREAK - 1):
        cool('x/strong', 0, 1, 3, now=t0)
    assert not COOL
    cool('x/strong', 0, 1, 3, now=t0)                     # the 3rd in a row on ONE key: that key only, 5 min
    assert COOL == {('x/strong', 0): t0 + STREAK_COOL_S}, COOL
    COOL.clear()
    cool('google/gemini-4-hydrogen', 1, 1, 3, out='quotaId GenerateRequestsPerDayPerProjectPerModel-FreeTier', now=t0)
    assert list(COOL) == [('google/gemini-4-hydrogen', 1)] and time.gmtime(COOL[('google/gemini-4-hydrogen', 1)]).tm_hour == 8
    COOL.clear()
    cool('openrouter/z-ai/glm-5.3:free', 0, 1, 1, out='Rate limit exceeded: free-models-per-day', now=t0)
    assert COOL == {('openrouter/z-ai/glm-5.3:free', 0): t0 + QUOTA_RECHECK_S}, COOL
    COOL.clear()
    FAILS.clear()
    assert STAGGER_S >= 15 and RETRY_TRIES >= 1 and STREAK_COOL_S <= 600
    aa = {
        'google/gemini-helium': 55.0,
        'google/gemini-3.6-flash': 46.7,
        'nvidia/moonshotai/kimi-k3.1-pro': 43.0,
        'opencode-go/subq-savant-1.4-free': 40.4,
        'orca/deepseek/deepseek-v4.1-flash-1214-free': 38.0,
        'opencode/muse-ember-1.1-free': 37.0,
        'openrouter/z-ai/glm-5.3:free': 33.2,
        'google/gemini-3-flash-preview': 29.6,
        'nvidia/z-ai/glm-5.3-flash': 26.0,
        'orca/z-ai/glm-5.3-flash-free': 26.0,
        'nvidia/qwen/qwen4-35b-a3b': 24.0,
        'ifm/IFM/K2-Horizon-375B-A23B': 18.4,
        'opencode-go/beam-contributor': 15.0,
        'nvidia/poolside/laguna-xs-2.1': 11.4,
        'google/gemini-3.5-flash-lite': 10.6,
        'google/gemma-4-26b-a4b-it': 3.9,
        'openrouter/google/gemma-4-26b-a4b-it:free': 3.9,
        'openrouter/nvidia/nemotron-3.5-lightning:free': 2.1,
        'nvidia/nvidia/nemotron-3-ultra-550b-a55b': 0.0,
        'openrouter/nvidia/nemotron-3-ultra-550b-a55b:free': 0.0,
    }
    chain = load_chain()
    rated = [aa[c] for c in chain if c in aa]
    # RUNNER-BAND-CHECK: a later model may outrank an earlier one only inside one band (probe 50756128673 failed the strict order on
    # beam-contributor 15 before inkling-2-mini 19, one band, measured first); a model a band or more stronger after a weaker one fails
    assert band_late(['x/weak', 'x/strong'], {'x/weak': 10.0, 'x/strong': 16.0}) == [('x/weak', 'x/strong')]   # a band up: red
    assert band_late(['x/a', 'x/b'], {'x/a': 15.0, 'x/b': 19.0}) == []                                         # inside one band: ok
    late = band_late(chain, aa)
    assert not late and len(rated) == len(aa), 'RUNNER-STRONG: the chain is strongest first, band by band (%s points): %s' % (CHAIN_BAND, late or chain)
    allowed = free_models()
    assert all(c in allowed for c in chain), [c for c in chain if c not in allowed]
    assert effective_chain([])[:len(rated)] == [c for c in chain if c in aa], 'FALLBACK_CHAIN follows the file'
    src = inspect.getsource(run_row)
    assert 0 <= src.find('the same door again') < src.find('busy=transient('), 'a busy door is asked again before it counts'
    assert 'answered(full, i)' in src, 'a door that answered starts its failure count again'
    print('supervisor NO-ONE-HIT: one failure blocks nothing; a busy door is asked again; only a per-day word or %d failures in '
          'a row skip ONE key (%d s); starts %d s apart; the chain runs strongest first' % (FAIL_STREAK, STREAK_COOL_S, STAGGER_S))

def _selftest_turn_notes():
    """TURN-NOTES: run_row says on the row that it works before the first agent turn and when that turn ends; a note the hub
    refuses never stops the row"""
    import inspect

    class Refuses:
        def note(self, rid, text):
            raise RuntimeError('HTTP 503')
    pulse(Refuses(), 't_x', 'BURST git1: working')                      # never raises
    got = []

    class Keeps:
        def note(self, rid, text):
            got.append((rid, text))
    pulse(Keeps(), 't_y', 'BURST git1: working')
    assert got == [('t_y', 'BURST git1: working')], got
    src = inspect.getsource(run_row)
    start, first_turn = src.find("pulse(hub, rid, 'BURST %s: working on this row now"), src.find('run_agent(')
    assert 0 <= start < first_turn, 'TURN-NOTES: run_row must note the row before its first agent turn'
    ended, agent_rc = src.find("'BURST %s: the agent turn ended"), src.find("'agent rc'")
    assert 0 <= agent_rc < ended < src.find('check_ask('), 'TURN-NOTES: run_row must note the end of the agent turn'
    print('supervisor TURN-NOTES: a runner row says it works when its turn starts and when it ends; a refused note never stops it')


def _selftest_preflight():
    import http.server
    import inspect
    stop = threading.Event()
    FLIPPED = []

    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_POST(self):
            self.rfile.read(int(self.headers.get('Content-Length') or 0))
            if self.path.startswith('/silent/'):
                stop.wait(5)
                return
            if self.path.startswith('/day/'):
                body = b'{"error": {"message": "Rate limit exceeded: free-models-per-day. Account org-secret-1", "code": 429}}'
                self.send_response(429)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(body)
                return
            FLIPPED.append(self.path) if self.path.startswith('/flip/') else None
            flip = self.path.startswith('/flip/') and len(FLIPPED) == 1
            self.send_response(429 if self.path.startswith('/busy/') or flip else 200)
            self.send_header('Content-Type', 'text/event-stream')
            self.end_headers()
            self.wfile.write(b'data: {}\n\n')

    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H)
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = 'http://127.0.0.1:%d' % srv.server_address[1]
    try:
        t0 = time.time()
        assert preflight('nvidia', 'm', 'k', timeout=1, base=base + '/silent') is False and time.time() - t0 < 4
        assert preflight('nvidia', 'm', 'k', timeout=1, base=base + '/ok') is True
        # STATUS-PREFLIGHT: a 429 is the door's answer, a busy one: asked again like a quick busy turn, then refused with no turn
        pf = preflight('nvidia', 'm', 'k', timeout=1, base=base + '/busy')
        assert pf == 'HTTP 429' and transient(1, pf, 1) and refusal_words(pf) == '429', pf
        heard = []
        got, took = door_gate('nvidia', 'm', 'k', say=lambda why, w, t: heard.append(w), wait=lambda n: 0, timeout=1,
                              base=base + '/busy')
        assert got == 'HTTP 429' and len(heard) == RETRY_TRIES and took >= 1, (got, heard)
        day = preflight('openrouter', 'm', 'k', timeout=1, base=base + '/day')
        assert day == 'HTTP 429 rate_limit per-day' and day_spent(day) and not transient(1, day, 1), day
        assert 'org' not in day and 'secret' not in day                                # our fixed words only
        got, _ = door_gate('nvidia', 'm', 'k', wait=lambda n: 0, timeout=1, base=base + '/flip')
        assert got is True and len(FLIPPED) == 2, (got, FLIPPED)                         # busy once, then the turn starts
        assert preflight('openrouter', 'm', 'k', timeout=1, base=base + '/silent') is True  # status only: silence runs the turn
        assert preflight_refusal(503, 'overloaded') == '' and preflight_refusal(401, 'unauthorized') == ''
        src = inspect.getsource(run_row)
        g, r, s = src.find('door_gate('), src.find('run_agent(cmd'), src.find('isinstance(pf, str)')
        assert 0 <= g < s < src.find('continue', s) < r, 'STATUS-PREFLIGHT: run_row must refuse a door the gate refused before any turn'
        assert preflight('google', 'm', 'k', base=base + '/silent') is True               # no preflight on this door: no request
        assert 'nvidia' in PREFLIGHT_S and 0 < PREFLIGHT_S['nvidia'] * 1000 < HEADER_MS['nvidia']
    finally:
        stop.set()
        srv.shutdown()
        srv.server_close()


def selftest():
    assert agent_numbers(1, 2) == [1, 2] and agent_numbers(5, 10)[-1] == 50 and agent_numbers(2, 99) == list(range(11, 21))
    assert waiting({'notes': []}, 'git1')
    assert not waiting({'notes': [{'by': 'git1', 'note': 'READY burst/x abc'}]}, 'git1')
    assert waiting({'notes': [{'by': 'git1', 'note': 'READY burst/x abc'}, {'by': 'lead', 'note': 'FIX: a test'}]}, 'git1')
    assert 'opencode-go/beam-contributor' in free_models()
    p = prompt_for('git7', {'id': 't_1', 'title': 'T'}, 'B')
    assert 'git7' in p and '{name}' not in p and 't_1 T' in p and 'sent it back' not in p
    p = prompt_for('git7', {'id': 't_1', 'title': 'T', 'notes': [{'note': 'READY burst/t_1 abc'}, {'note': 'FIX: red'}]}, 'B')
    assert 'sent it back' in p and 'FIX: red' in p
    ev = {'events': [{'by': 'git1', 'data': {'note': 'READY burst/x abc'}}, {'by': 'engine', 'data': {'note': 'FIX: rebuild'}}]}
    assert waiting(ev, 'git1') and 'FIX: rebuild' in prompt_for('git1', dict(ev, id='t', title='T'), 'B')
    assert not waiting({'events': [{'by': 'git1', 'data': {'note': 'READY burst/x abc'}}]}, 'git1')
    # PICKUP-RELEASE (engine_helper 12-12, t_2612121716471d753e): a row the lead RELEASEd or RE-DISPATCHed after the seat's READY is
    # work again. The live shape (git28, 12-11 04:00Z .. 12-12 16:42Z): READY, 28 'HELP: 3 FIX rounds failed' notes (they start
    # with HELP, not FIX), a BLOCKER note, RELEASE, RE-DISPATCH. Before: the READY stayed the last word and 7 rows sat 3 h.
    rel = [{'by': 'git28', 'data': {'note': 'READY burst/t_x b01994eb604b'}}] + \
          [{'by': 'engine', 'data': {'note': 'HELP: 3 FIX rounds failed: the last reason: changed files outside the brief'}}] * 3 + \
          [{'by': 'engine_helper2', 'data': {'note': 'BLOCKER NAMED (engine_helper2 11:2xZ): the lander refused'}}]
    assert not waiting({'events': rel}, 'git28'), 'a HELP and a BLOCKER note alone send nothing back'
    rel.append({'by': 'engine', 'data': {'note': 'RELEASE (engine 14:07Z): status back to todo: re-run the tests, post SEEN then READY'}})
    assert waiting({'events': rel}, 'git28') and 'RELEASE (engine 14:07Z)' in newest_fix({'events': rel}), 'RELEASE sends the row back'
    assert 'RELEASE (engine 14:07Z)' in prompt_for('git28', {'id': 't_x', 'title': 'T', 'events': rel}, 'B')
    ev2 = rel + [{'by': 'git28', 'data': {'note': 'READY burst/t_x 0123456789ab'}}]
    assert not waiting({'events': ev2}, 'git28'), 'the seat READY after a RELEASE closes it again'
    assert waiting({'events': ev2 + [{'by': 'gitlead', 'data': {'note': 'RE-DISPATCH (gitlead cycle203): still unclaimed'}}]}, 'git28')
    assert not waiting({'events': [{'by': 'git28', 'data': {'note': 'READY burst/t_x abc'}},
                                   {'by': 'git28', 'data': {'note': 'RELEASE: my own words'}}]}, 'git28'), 'the seat cannot release itself'
    _ON['t'] = 0.0
    assert burst_on(lambda: '0\n') is False and burst_on(lambda: '1') is False   # cached for 10 min
    _ON['t'] = 0.0
    assert burst_on(lambda: '1\n') is True
    _ON['t'] = 0.0

    def _boom():
        raise OSError('down')
    assert burst_on(_boom) is True                                                 # unreadable keeps the last answer
    # the chain: only free-listed, keyed entries, in order; the Go plan keeps its provider; a door's refusal moves on
    sec = {'OPENROUTER_1': 'a', 'OPENROUTER_2': 'b', 'OC_KEY_A1': 'c', 'NOUS_1': ''}
    ents = chain_for(['nous/stealth/tinsel-alpha', 'openrouter/stealth/tinsel-alpha', 'openrouter/paid/model',
                      'opencode-go/beam-contributor'], sec,
                     {'nous/stealth/tinsel-alpha', 'openrouter/stealth/tinsel-alpha', 'opencode-go/beam-contributor'})
    assert [e[0] for e in ents] == ['openrouter/stealth/tinsel-alpha', 'opencode-go/beam-contributor'], ents   # no Nous key, paid out
    assert ents[0][3] == ['a', 'b']
    cfg, mid = oc_config('openrouter', 'stealth/tinsel-alpha')
    assert mid == 'x-openrouter/stealth/tinsel-alpha' and cfg['provider']['x-openrouter']['options']['baseURL'] == DOORS['openrouter']
    # RUNNER-ZEN: a CLI door needs no key - one empty key, the CLI's own provider (no provider block), no HTTP preflight - and
    # Zen's own refusal words are a door refusal; the money guard still decides (a Zen id off free_models.txt never runs)
    zen = 'opencode/muse-ember-1.1-free'
    zents = chain_for([zen, 'openrouter/stealth/tinsel-alpha'], {}, {zen, 'openrouter/stealth/tinsel-alpha'})
    assert zents == [(zen, 'opencode', 'muse-ember-1.1-free', [''])], zents      # no OpenRouter key here: the CLI door stays
    assert chain_for(['opencode/glm-5.3'], {}, {zen}) == []
    zcfg, zmid = oc_config('opencode', 'muse-ember-1.1-free')
    assert zmid == zen and zcfg['model'] == zen and 'provider' not in zcfg and zcfg['permission']['question'] == 'deny', zcfg
    assert preflight('opencode', 'muse-ember-1.1-free', '') is True
    zen_out = json.dumps({'type': 'error', 'error': {'name': 'UnknownError', 'data': {'message': 'Free usage limit reached. '
                                                      'Connect a provider or subscribe to OpenCode Go to keep going, or switch models.'}}})
    assert door_refused(1, zen_out) and door_failed(1, zen_out, 2) and refusal_line(zen_out)
    assert 'stealth/tinsel-alpha' in cfg['provider']['x-openrouter']['models'] and '{env:OC_KEY}' in json.dumps(cfg)
    assert oc_config('opencode-go', 'beam-contributor')[1] == 'opencode-go/beam-contributor'
    # HEADER-CUT: a queued NVIDIA door stops waiting for headers after HEADER_MS; every other door keeps opencode's default,
    # and no door's chunk gap (a reasoning model streaming nothing for minutes) is touched
    assert oc_config('nvidia', 'm')[0]['provider']['x-nvidia']['options']['headerTimeout'] == HEADER_MS['nvidia'] < 300000
    assert all('headerTimeout' not in oc_config(p, 'm')[0]['provider']['x-' + p]['options'] for p in DOORS if p not in HEADER_MS)
    assert 'chunkTimeout' not in json.dumps(oc_config('nvidia', 'm')[0]) and 'Timeout' not in json.dumps(oc_config('opencode-go', 'b')[0])
    # DOOR-PREFLIGHT: silence skips the turn; an answer of any kind, or a door with no preflight, runs it
    _selftest_preflight()
    # CHECK-PASS: the session id of a turn, its sub-agents in the store, and the turn that sends the checker and the reader
    assert session_of('{"type":"step_start","sessionID":"ses_ab1","part":{}}') == 'ses_ab1' and session_of('no json') is None
    assert session_of('{"session_id": "ses_x2"}') == 'ses_x2'
    import sqlite3
    import tempfile
    tdb = os.path.join(tempfile.mkdtemp(), 'oc.db')
    con = sqlite3.connect(tdb)
    con.execute('create table session_v2 (id text, parent_id text, directory text, model text, title text)')
    rd, ck = 'Read the files (@reader subagent)', 'Run the checks (@checker subagent)'
    con.executemany('insert into session_v2 values (?, ?, ?, ?, ?)', [
        ('ses_p', None, '/w/t_1', '{}', 'row'), ('ses_c1', 'ses_p', '/w/t_1', '{}', rd), ('ses_q', None, '/w/t_2', '{}', 'row'),
        ('ses_r', None, '/w/t_3', '{}', 'row'), ('ses_r1', 'ses_r', '/w/t_3', '{}', rd), ('ses_r2', 'ses_r', '/w/t_3', '{}', rd),
        ('ses_r3', 'ses_r', '/w/t_3', '{}', rd), ('ses_k', None, '/w/t_4', '{}', 'row'), ('ses_k1', 'ses_k', '/w/t_4', '{}', rd),
        ('ses_k2', 'ses_k', '/w/t_4', '{}', ck)])
    con.commit()
    con.close()
    assert children_of('ses_p', tdb) == 1 and children_of('ses_q', tdb) == 0 and children_of(None, tdb) == 0
    assert children_of('ses_p', tdb + '.missing') == 0
    # CHECK-PASS-READERS (12-17): readers alone never skip the check pass; only a CHECKER child does
    assert children_of('ses_r', tdb) == 3 and checkers_of('ses_r', tdb) == 0 and check_ask('ses_r', tdb) == CHECK_PROMPT_READERS
    assert children_of('ses_k', tdb) == 2 and checkers_of('ses_k', tdb) == 1 and check_ask('ses_k', tdb) is None
    assert check_ask('ses_q', tdb) == CHECK_PROMPT and check_ask(None, tdb) == CHECK_PROMPT and check_ask('ses_p', tdb + '.missing') == CHECK_PROMPT
    assert 'no checker ran' in CHECK_PROMPT_READERS and 'task tool twice' in CHECK_PROMPT_READERS and 'no sub-agent' in CHECK_PROMPT
    assert root_session('/w/t_2', tdb) == 'ses_q' and root_session('/w/t_9', tdb) is None
    c = check_cmd('m/x', 'ses_q', 'P')
    assert c[-3:] == ['--session', 'ses_q', CHECK_PROMPT] and 'task tool twice' in CHECK_PROMPT
    c = check_cmd('m/x', None, 'ROW PROMPT')
    assert '--session' not in c and c[-1].startswith(CHECK_PROMPT) and c[-1].endswith('ROW PROMPT')
    for p in ('opencode-go', next(iter(DOORS))):      # sub-agents on every door: the task tool allowed, a reader and a checker
        c = oc_config(p, 'm')[0]
        assert c['permission']['task'] == 'allow' and sorted(c['agent']) == ['checker', 'reader']
        # RUNNER-WEB-ALLOW: a headless run cannot answer an 'ask' - web tools allowed, the question tool denied
        assert c['permission'].get('websearch') == 'allow' and c['permission'].get('webfetch') == 'allow', c['permission']
        assert c['permission'].get('question') == 'deny', c['permission']
        assert all(a['mode'] == 'subagent' and a['tools']['edit'] is False for a in c['agent'].values())
    assert DELEGATE in prompt_for('git1', {'id': 'r1', 'title': 't', 'notes': []}, 'b')
    # RUNNER-YIELD (run 49746979314): sweeps asked at 'medium' or 'very thorough' took 12-14 min each; 21 of 39 rows hit the 60-min limit
    assert 'ONE narrow question' in DELEGATE and 'no thoroughness level' in DELEGATE and 'FULL BURN' in DELEGATE and 'in ONE message' in DELEGATE
    import sqlite3
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        db = os.path.join(d, 'opencode.db')
        assert session_counts(db) == {}                  # no store yet: nothing, never a crash
        con = sqlite3.connect(db)
        con.execute('create table session_v2 (id text, parent_id text, model text)')
        m = '{"providerID":"opencode-go","id":"muse"}'
        con.executemany('insert into session_v2 values (?,?,?)', [('a', None, m), ('b', 'a', m), ('c', None, None)])
        con.commit()
        con.close()
        assert session_counts(db) == {'opencode-go/muse': [2, 1], '?': [1, 0]}, session_counts(db)
        con = sqlite3.connect(db)    # a door's refusal leaves a session too: it is not one, unless it started a sub-agent
        con.executemany('insert into session_v2 values (?,?,?)', [('r', None, m), ('h', None, m), ('k', 'h', m)])
        con.commit()
        con.close()
        refused_session('{"type":"error","sessionID":"r"}', '/w/none', db)
        refused_session('{"type":"error","sessionID":"h"}', '/w/none', db)
        assert session_counts(db) == {'opencode-go/muse': [4, 2], '?': [1, 0]}, session_counts(db)
        refused_session('', '/w/none', db)               # a refusal that left no session names none
        assert None not in REFUSED_SIDS
        REFUSED_SIDS.clear()
    assert door_failed(1, 'Error: 429 Too Many Requests', 400) and door_failed(1, '', 20) and not door_failed(0, '', 20)
    assert not door_failed(1, 'the tests failed', 900)
    assert door_failed(124, '', 3600) and door_failed(125, '', 420)            # HANG-COOL: a cut turn is the door's fault
    assert door_refused(1, 'Error: 429 quota exceeded') and not door_refused(0, '429') and not door_refused(124, '429')
    rc, out = run_agent([sys.executable, '-c', 'import time; print("a", flush=True); time.sleep(30)'], None, None, 60, stall=2)
    assert rc == 125 and 'a' in out, (rc, out)                                      # silent 2 s: cut as hung, output kept
    rc, out = run_agent([sys.executable, '-c', 'print("done")'], None, None, 60, stall=5)
    assert rc == 0 and 'done' in out, (rc, out)
    COOL.clear()
    order = attempts(ents, 1, now=100.0)
    assert [(o[0], o[3]) for o in order] == [('openrouter/stealth/tinsel-alpha', 1), ('openrouter/stealth/tinsel-alpha', 0),
                                             ('opencode-go/beam-contributor', 0)], order
    COOL[('openrouter/stealth/tinsel-alpha', 1)] = 200.0
    assert attempts(ents, 1, now=100.0)[0][3] == 0 and attempts(ents, 1, now=300.0)[0][3] == 1
    COOL.clear()
    ev = '{"type":"tool_use","part":{"type":"tool","tool":"skill","state":{"input":{"id":"ponytail"}}}}'
    assert all(oc_config(p, 'm')[0]['mcp']['context7'] == CONTEXT7 for p in ('opencode-go', next(iter(DOORS))))   # library docs, both door kinds
    assert skills_loaded(ev + '\n' + ev + '\n{"tool":"skill" cut\ntext') == ['ponytail'] and skills_loaded('') == []
    _selftest_board()
    _selftest_turn_notes()
    _selftest_runner_strong()
    with tempfile.TemporaryDirectory() as d:              # HANG-COOL with sub-agents: the store's writes are a sign of life
        db, wt = os.path.join(d, 'oc.db'), '/w/burst_work/t_1'
        assert store_activity(wt, db) == 0.0
        con = sqlite3.connect(db)
        con.execute('create table session_v2 (id text, parent_id text, directory text, time_updated integer)')
        con.execute('create table session_message (id text, session_id text, time_updated integer)')
        con.executemany('insert into session_v2 values (?,?,?,?)', [('p', None, wt, 1), ('c', 'p', wt, 2), ('o', None, '/w/x', 3)])
        con.executemany('insert into session_message values (?,?,?)', [('m1', 'p', 1700000000000), ('m2', 'c', 1700000050000),
                                                                      ('m3', 'o', 1800000000000)])
        con.commit()
        con.close()
        assert store_activity(wt, db) == 1700000050.0, store_activity(wt, db)        # the child's write, not another folder's
        out_path = os.path.join(d, 'out')
        write_output(True, out_path)
        write_output(False, out_path)
        assert open(out_path, encoding='utf-8').read() == 'drained=1\ndrained=0\n'
    # WORKFLOW-PATCH (FIX row t_261212021054a428f4, 12-12): GitHub refuses a push of .github/workflows by the job's own
    # token, so a branch that changes one is reported on the row as a patch, never pushed and retried; a push that fails says why
    assert workflow_files('tools/a.py\0.github/workflows/x.yml\0') == ['.github/workflows/x.yml']
    assert workflow_files('tools/a.py\0.github/CODEOWNERS\0') == [] and workflow_files('') == []
    wnote = {'by': 'git15', 'note': workflow_note('git15', 't_1', ['.github/workflows/x.yml'], 'diff --git a b')}
    assert not waiting({'notes': [wnote]}, 'git15') and waiting({'notes': [wnote]}, 'git16')      # the seat that reported it moves on
    assert waiting({'notes': [wnote, {'by': 'lead', 'note': 'FIX: use the other file'}]}, 'git15')  # a FIX opens it again
    assert len(workflow_note('git15', 't_1', ['.github/workflows/x.yml'], 'x' * 20000)) < 7000
    assert '***' in scrub('remote: refused ghs_AbC123 and github_pat_Zz9') and 'ghs_' not in scrub('x ghs_AbC123')
    assert len(scrub('a' * 1000)) == 240 and '\n' not in scrub('a\nb')
    with tempfile.TemporaryDirectory() as d:
        class _Hub:
            notes = []
            def note(self, rid, text):
                self.notes.append((rid, text))
        gen = dict(os.environ, GIT_AUTHOR_NAME='t', GIT_AUTHOR_EMAIL='t@b4l.invalid', GIT_COMMITTER_NAME='t', GIT_COMMITTER_EMAIL='t@b4l.invalid')
        origin, seed, wt2 = (os.path.join(d, x) for x in ('origin.git', 'seed', 'wt'))
        for cmd, cwd in ((['git', 'init', '-q', '--bare', '-b', 'main', origin], d), (['git', 'clone', '-q', origin, seed], d)):
            assert sh(cmd, cwd=cwd, env=gen)[0] == 0
        open(os.path.join(seed, 'a.txt'), 'w').write('a')
        for cmd in (['git', 'checkout', '-q', '-b', 'main'], ['git', 'add', '-A'], ['git', 'commit', '-q', '-m', 'a'], ['git', 'push', '-q', 'origin', 'main']):
            assert sh(cmd, cwd=seed, env=gen)[0] == 0, cmd
        assert sh(['git', 'clone', '-q', origin, wt2], cwd=d, env=gen)[0] == 0
        hub = _Hub()
        os.makedirs(os.path.join(wt2, '.github', 'workflows'))
        open(os.path.join(wt2, '.github', 'workflows', 'x.yml'), 'w').write('name: x\n')
        for cmd in (['git', 'add', '-A'], ['git', 'commit', '-q', '-m', 'wf']):
            assert sh(cmd, cwd=wt2, env=gen)[0] == 0
        assert push_branch('git15', hub, 't_1', 'burst/t_1', wt2) == 'workflow'
        rc, out = sh(['git', 'ls-remote', origin, 'refs/heads/burst/t_1'], cwd=d)
        assert rc == 0 and not out.strip(), (rc, out)                                         # nothing pushed
        assert 'WORKFLOW-PATCH' in hub.notes[-1][1] and '.github/workflows/x.yml' in hub.notes[-1][1] and 'name: x' in hub.notes[-1][1]
        assert sh(['git', 'reset', '-q', '--hard', 'origin/main'], cwd=wt2)[0] == 0
        open(os.path.join(wt2, 'b.txt'), 'w').write('b')
        for cmd in (['git', 'add', '-A'], ['git', 'commit', '-q', '-m', 'b']):
            assert sh(cmd, cwd=wt2, env=gen)[0] == 0
        assert push_branch('git15', hub, 't_2', 'burst/t_2', wt2) is None                      # an ordinary change still pushes
        rc, out = sh(['git', 'ls-remote', origin, 'refs/heads/burst/t_2'], cwd=d)
        assert rc == 0 and out.strip().endswith('\trefs/heads/burst/t_2'), (rc, out)
        assert sh(['git', 'remote', 'set-url', 'origin', os.path.join(d, 'nowhere.git')], cwd=wt2)[0] == 0
        assert push_branch('git15', hub, 't_3', 'burst/t_3', wt2) == 'error'
        assert 'failed (rc' in hub.notes[-1][1] and 'nowhere' in hub.notes[-1][1], hub.notes[-1]    # the refusal text is on the note
    quiet = [sys.executable, '-c', 'import time; print("a", flush=True); time.sleep(3); print("b", flush=True)']
    rc, out = run_agent(quiet, None, None, 60, stall=1, alive=time.time)
    assert rc == 0 and 'b' in out, (rc, out)                                        # quiet stdout, live store: not cut
    rc, out = run_agent(quiet, None, None, 60, stall=1, alive=lambda: 0.0)
    assert rc == 125 and 'b' not in out, (rc, out)                                  # quiet and no store write: hung (429 guard)
    # LIVE-COOL (12-12): a door another agent on this runner cooled while this one waited is skipped, never walked again, and a
    # refusal that comes fast costs no try (12-12 10:53Z: ten agents each sat 7 min on three keys of one hung door, 21 min a row;
    # then six tries spent on two doors that refused in 2 s ended rows 'no change after 2 s' with working doors below them)
    COOL.clear()
    walk = walk_doors(ents, 1, [0])
    assert next(walk)[3] == 1                                                   # the first door of the order
    COOL[('openrouter/stealth/tinsel-alpha', 0)] = time.time() + 60             # a sibling agent cooled the next key meanwhile
    assert [(o[0], o[3]) for o in walk] == [('opencode-go/beam-contributor', 0)], 'the cooled key must be skipped'
    COOL.clear()
    ten = [('p/m%d' % n, 'p', 'm%d' % n, ['k']) for n in range(10)]
    got, slow = [], [0]
    for e in walk_doors(ten, 0, slow):
        got.append(e[0])
        COOL[(e[0], e[3])] = time.time() + COOL_S                               # refused in 2 s: cooled, and no slow try
    assert len(got) == 10 and len(set(got)) == 10, got                           # the walk goes past the old cap of ATTEMPTS
    COOL.clear()
    got, slow = [], [0]
    for e in walk_doors(ten, 0, slow):
        got.append(e[0])
        slow[0] += 1                                                            # a hung door: DOOR_S or more
        COOL[(e[0], e[3])] = time.time() + HANG_COOL_S
    assert len(got) == ATTEMPTS, got                                            # ATTEMPTS slow tries end the walk
    COOL.clear()
    # CHAIN-FALLBACK (D5): slow hangs count per MODEL, a hang cools the whole model, a missing chain never collapses to beam alone
    _ents = [('p/m%d' % n, 'p', 'm%d' % n, ['a', 'b', 'c']) for n in range(4)]
    _slow, _models, _got = [0], set(), []
    for _e in walk_doors(_ents, 0, _slow):
        _got.append(_e[0])
        count_slow(_slow, _models, _e[0], DOOR_S + 1)
        COOL[(_e[0], _e[3])] = time.time() + COOL_S
    assert set(_got) == {'p/m0', 'p/m1', 'p/m2', 'p/m3'} and len(_got) == 12 and _slow[0] == 4, (_got, _slow)
    COOL.clear()
    FAILS.clear()
    cool('p/m0', 0, 125, 3)                       # NO-ONE-HIT: one hang no longer cools every key of the model (d65e0e0, 3b43d78)
    assert not COOL and attempts(_ents, 0)[0][0] == 'p/m0'
    for _ in range(FAIL_STREAK):
        cool('p/m0', 0, 1, 3)
    assert COOL.get(('p/m0', 0), 0) > time.time() and COOL.get(('p/m0', 1), 0) == 0   # a streak skips that one key only
    COOL.clear()
    FAILS.clear()
    # CHAIN-TESTS-PROPERTY (engine 12-20, row t_261220033133a7866f): no model name pinned as the head - seat_model_sync rewrites
    # FALLBACK_CHAIN strongest first each hour (12-20 04:21Z its Helium-first chain failed this line, run 50580323328, and fleet main
    # stayed on Hydrogen); the rule is the copy of the chain in its own order
    assert effective_chain([]) == FALLBACK_CHAIN and effective_chain([]) is not FALLBACK_CHAIN and effective_chain(['x/y']) == ['x/y']   # RUNNER-STRONG order
    assert keyless(['google/gemini-4-hydrogen', 'nvidia/stepfun-ai/step-5-preview'],
                   chain_for(['google/gemini-4-hydrogen', 'nvidia/stepfun-ai/step-5-preview'], {'GEMINI_1': 'k'},
                             {'google/gemini-4-hydrogen', 'nvidia/stepfun-ai/step-5-preview'}),
                   {'google/gemini-4-hydrogen', 'nvidia/stepfun-ai/step-5-preview'}) == ['nvidia/stepfun-ai/step-5-preview']
    assert refusal_words('HTTP 429 Too Many Requests; Rate limit hit') == '429,rate limit' and refusal_words('') == 'none'
    assert refusal_words("Error: 'sk-live-abc' is secret text") == 'none'         # only the fixed words, never the text
    assert tried_text(['a', 'b']) == 'a, b' and tried_text([str(n) for n in range(10)]) == '0, 1, 2, ... 4 more ..., 7, 8, 9'
    print('burst supervisor selftest: 32 of 32')
    return 0


if __name__ == '__main__':
    sys.exit(main())
