# Machine queue schedulers for heavy local jobs — dated sources and a ranked recipe

Row: t_2612101130120f893f (SL-GOAL study, git35). Slug: `machine-queue-schedulers-1210`.
Date of this study: 2026-12-10. Thresholds applied: tools/APIs dated after 2026-10-11
(60 days), methods dated after 2024-12-10 (2 years), long-lived interfaces flagged
explicitly and not counted as recent.

## Question

For heavy jobs on ONE local machine (not a cluster, not hosted CI), which scheduler
should the fleet use so that jobs are admitted only when the machine can afford them,
run in a defensible priority order, and cannot starve the machine of RAM or CPU?
Candidates must cover: persistent queue across sessions/crashes, priority and job
classes, hard RAM/CPU caps, and admission under live load/memory pressure.

## Prior work read first (what the fleet already holds)

Read before any outside search. Named items, with what each one already proves and
where it stops:

1. `study/worker.py` — long-lived study slots on a hosted runner; the lead pre-assigns
   shards in `QUEUE.jsonl` on a branch (`study/worker.py:2-6`, `:13-16`). Admission is
   time-fit only: a slot takes no shard it cannot finish before its own end
   (`can_finish`, `study/worker.py:100-101`; `MARGIN_S`, `study/worker.py:41`), and the
   chained run is sized to the longest waiting shard (`next_hours`,
   `study/worker.py:104-116`). Shards run via plain `subprocess.run` with a timeout
   (`study/worker.py:288`) — no rlimit, no cgroup, no CPU/RAM measurement.
   `.github/workflows/study_workers.yml:15-16` states the only CPU rationale in the
   repo: slots default to 4 because a public runner has 4 CPUs. Commits:
   6227ad2 (2026-12-06, long-lived slots), d139f47 (2026-12-06, idle-end),
   f71563a (2026-12-10, `next_hours` sizing).
2. `superleader/queue.py:71-89` — pure gain-per-cost ranking of board rows:
   `value` = score/cost, `rank` drops blocked rows, ties break by age then id.
   `docs/howto/queue.md` (lines 1-27) documents the input shape `{id, score, cost,
   blocked, age_h}`. This is row ranking, not job scheduling: no persistence, no
   resource fields, no worker.
3. `superleader/landing_queue.py:6-7` — FIFO JSON file of row branches awaiting
   land; bookkeeping only, no scheduling or resources.
4. `superleader/wake.py:9-13` — the repo's one explicit priority map (STOP 0,
   ALARM 1, FIX 2, HELP 3, MERGE 4), for direct messages, not machine jobs.
5. `burst/supervisor.py:33,40` — `AGENT_S = 3600`, `PER_RUNNER = 10`: concurrency is
   a fixed agent count per runner, never measured from the machine.
6. `skills/superleader/references/cost-routing.md:21` — "cap each child: a compute or
   token limit per child and a cap on the number of children"; `:38` — a limit is a
   fact about one provider and one exact id, read supplier rule first. Useful fleet
   rules, but no local-machine enforcement mechanism is named there.
7. Negative results (searched this tree before going outside): no matches for
   `pueue`, `scheduler`, `cgroup`, `systemd-run`, `MemoryMax`, or the prior-hunt ids
   RS115468 / RS122140 / RS126042 in `superleader/`, `study/`, `burst/`, `tests/`,
   `docs/`, `skills/`. `README.md:33-36` records hosted-runner limits (dispatches
   per hour/day, minute limits) — GitHub-side caps, not a local scheduler.

Gap, stated once: nothing in this repo measures local RAM/CPU, admits/rejects/preempts
jobs by resource pressure, supports priority groups for jobs, or applies
cgroup/systemd limits. The only reusable precedents are (a) time-fit admission and
fixed slot counts in `study/worker.py`, and (b) gain-per-cost ordering in
`superleader/queue.py`. Everything else in this study is the outside gap research.

## Sources

Every source carries a date. Age class uses the row thresholds above: 60d = tool/API
release after 2026-10-11; 2y = method/tool after 2024-12-10; flagged = long-lived
interface of any age, not counted toward the recent-source minimum.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| S1 | pueue v4.0.5 release (daemon secret/TLS fixes; feature-complete line) | 2026-11-18 | https://github.com/Nukesor/pueue/releases/tag/v4.0.5 | tool, 60d |
| S2 | pueue v4.0.0 release (state redesign, editable priority field, breaking compat) | 2025-03-09 | https://github.com/Nukesor/pueue/releases/tag/v4.0.0 | tool, 2y |
| S3 | systemd v262 feature release (`systemd.exec`, `systemd.resource-control` docs are v262) | 2026-09-22 | https://github.com/systemd/systemd/releases/tag/v262 | tool, 2y |
| S4 | systemd stable v262.2 (current stable patch line at study date) | 2026-11-05 | https://github.com/systemd/systemd/releases/tag/v262.2 | tool, 60d |
| S5 | GNU Parallel 20261122, tutorial "Limiting the resources" (`--load`, `--memfree`, `--noswap`, `--nice`, file-driven `--jobs`, joblog resume) | 2026-11-22 | https://www.gnu.org/software/parallel/parallel_tutorial.html | tool, 60d |
| S6 | Slurm 26.11.0 release | 2026-11-24 | https://github.com/SchedMD/slurm/releases/tag/slurm-26-11-0-1 | tool, 60d |
| S7 | Linux cgroup v2 documentation (kernel docs 7.4.0-rc6; interface files `cpu.weight`, `cpu.max`, `memory.high`, `memory.max`) | 2015-10 | https://docs.kernel.org/admin-guide/cgroup-v2.html | flagged long-lived interface, any age |
| S8 | This repo: `study/worker.py` `next_hours` slot sizing, commit f71563a | 2026-12-10 | study/worker.py:104-116 (local) | internal method, 2y |

Recent sources inside thresholds: S1, S2, S3, S4, S5, S6, S8 = 7 sources.
S7 is flagged proven/long-lived and is not counted in that number.

## Findings

### pueue (S1, S2) — queue, groups, priority; no resource caps

- Persistent local daemon queue: tasks survive terminal close and crash (queue and
  logs saved to disk, restored on restart). JSON `status`/`log` output, `wait`,
  pause/resume per task or group, stash/enqueue, dependencies, scheduled start times.
- Groups are the admission knob pueue actually has: each group has its own parallel
  count, covered by the upstream Groups wiki with an `io` group at parallel 1 and a
  `cpu` group at parallel 2 as the worked example. Lowering `parallel` stops new
  starts; it never kills running tasks.
- Priority exists as an editable task property (S2's file/TOML edit examples show
  `priority` alongside command/label/path). There is no RAM/CPU estimate, no
  memory-aware admission, and no hard cap anywhere in the v4.0.5 feature set.
- Upstream is explicit about scope (README, current at S1): "feature-complete",
  "not designed to be a heavy-duty programmable task scheduler", scheduling logic
  "relatively naive". S2 also warns the v4 state redesign wipes pre-v4 state on
  upgrade — version pinning and drain-before-upgrade are mandatory.
- Verdict for this question: best available persistent queue + groups + priority
  for one machine, but admission by RAM/CPU must come from outside pueue.

### systemd + cgroup v2 (S3, S4, S7) — hard caps and weights, no queue

- `systemd.resource-control` (v262 docs, S3) provides scope/service/slice settings
  backed by cgroup v2: `CPUWeight=` (1-10000, default 100, or `idle`),
  `CPUQuota=` (percent of one CPU; over 100% allows multiple CPUs),
  `MemoryHigh=` (throttle/reclaim — the docs call it "the main mechanism to control
  memory usage"), `MemoryMax=` (absolute limit; OOM killer fires inside the unit —
  docs recommend it as "last line of defense" behind `MemoryHigh=`),
  `MemoryLow=`/`MemoryMin=` protections, `IOWeight=`, `TasksMax=`.
- cgroup v2 kernel semantics (S7, flagged long-lived): weights divide a contended
  resource proportionally and limits may be over-committed; controllers are
  hierarchical and cannot be escaped by descendants.
- systemd has no job queue, no priority-ordered admission, and no estimate checking.
  It is the enforcement layer, not the scheduler.

### GNU Parallel (S5) — real admission gates, ephemeral batch

- `--memfree 1G` refuses to start a job without that much free memory and kills the
  youngest job (requeued, retried later) if free memory falls below half the gate;
  `--load` and `--noswap` gate starts on load/swap; `--nice` lowers scheduling
  priority; `--jobs` may read a file re-read as jobs finish.
- `--joblog` + `--resume`/`--retry-failed` resumes an interrupted known batch.
- But there is no daemon, no persistent multi-session queue, no per-job hard
  RAM/CPU cap, and no priority queue for jobs arriving over time. It fits a batch
  whose whole job list is known up front, not an ad-hoc local queue.

### Slurm (S6) — full cluster scheduler, wrong size for one machine

- S6 is current (2026-11-24) and Slurm is the feature-rich multi-node option;
  pueue's own README (S1) positions it for "multiple worker pools or distributed
  nodes". On one local machine most of that machinery is unused, and operating a
  controller/accounting stack to run local commands is heavier than the problem.
- Treat Slurm numbers in the ranking below as "capable but oversized"; a follow-up
  must verify any specific Slurm resource/preemption feature against the 26.11 docs
  before relying on it. Not recommended here.

### Existing fleet code (S8, prior-work list)

- `study/worker.py` proves the fleet can do time-fit admission (`can_finish`) and
  sizing-to-longest-waiting-job (`next_hours`, S8). The missing twin is space-fit
  admission: same idea, with RAM/CPU estimates instead of minutes.
- `superleader/queue.py` proves gain-per-cost ordering with blocked-row exclusion.
  Mapping that order onto a job queue's priority at enqueue time is a thin adapter,
  not new scheduling theory.

## Ranked recipe

Criteria (0-5 each, 5 best; stated before scoring):

- C1 Persistent queue + crash/session resume
- C2 Priority and job classes/groups for mixed work
- C3 Hard RAM/CPU caps enforced below the job (kernel-level)
- C4 Admission under live pressure (load / free memory / estimates)
- C5 Simplicity on ONE local machine (install + operate)
- C6 Fit with existing fleet code (`study/worker.py` fit idea, `superleader/queue.py`)
- C7 Maturity and upstream candour (recent releases, stated limits)

| Rank | Option | C1 | C2 | C3 | C4 | C5 | C6 | C7 | Total /35 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | A. pueue queue/groups + systemd-run scope wrapper (cgroup caps) | 5 | 4 | 5 | 3 | 3 | 4 | 4 | 28 |
| 2 | B. pueue alone (group parallel counts as the only cap) | 5 | 4 | 1 | 1 | 5 | 3 | 4 | 23 |
| 3 | D. Slurm single-node | 5 | 5 | 2 | 4 | 1 | 1 | 5 | 23* |
| 4 | E. build our own Python queue in-repo | 3 | 4 | 2 | 4 | 2 | 5 | 1 | 21 |
| 5 | C. GNU Parallel alone | 2 | 1 | 1 | 4 | 5 | 2 | 5 | 20 |

\* B and D tie at 23; B ranks higher on the row constraint (ONE local machine,
criteria C5/C6), D is the oversized-capability option. B is also the fallback if
systemd/cgroups are unavailable on the host. D's C3 is scored 2 because cgroup
enforcement in Slurm needs extra plugin configuration not verified in this study.

Winner: Option A — pueue for queueing, groups, priority and pause/stash; a thin
systemd-run scope wrapper for kernel-enforced RAM/CPU caps; a fleet wrapper (later
row) for estimate-based admission and gain-per-cost priority mapping.

Exception clause: if the job list is fully known up front as one batch, GNU Parallel
(C) with `--joblog`, `--memfree` and `--load` is the better tool for that batch.
The winner above is for jobs arriving over time on one interactive machine.

### Recipe steps (for the follow-up builder row, in order)

1. Host smoke + pin. Install pueue v4.0.5 (S1, dated 2026-11-18); run the daemon
   under a user service; verify on the target binary: `pueue add -h` priority flag
   semantics, `pueue group add`, `pueue parallel -g <group> <n>`,
   `pueue status --json`. Confirm systemd user scopes work and cgroup v2 is mounted
   (`stat -fc %T /sys/fs/cgroup` prints `cgroup2fs`). Create groups: `io`
   (parallel 1), `cpu` (parallel = cores minus 1), `heavy` (parallel 1).
2. Caps per job class (in the wrapper, step 4): wrap each heavy command as
   `systemd-run --scope --user -p MemoryHigh=<budget> -p MemoryMax=<ceiling>
   -p CPUWeight=<band> ... -- <command>`. Per S3 docs: `MemoryHigh=` is the
   working control, `MemoryMax=` only a generous last-defense ceiling (OOM inside
   the unit is a failed job, not a host crash). Use `CPUQuota=` only for a
   background class that must never exceed a share; otherwise prefer `CPUWeight=`
   bands so idle capacity is not wasted.
3. Space-fit admission (the `can_finish` twin). Before enqueue/start of a `heavy`
   job, the wrapper checks: declared RAM estimate vs `MemAvailable`, and the sum of
   estimates of running `heavy` jobs vs a RAM budget (start at 70% of total RAM).
   If it does not fit, stash the job (`pueue stash`) and log the reason — the same
   "take no job you cannot finish" shape as `study/worker.py:41,100-101`, with bytes
   instead of seconds. v1 keeps estimates declared per job class, measured later
   from cgroup `memory.peak` read-back.
4. Priority mapping. At enqueue, rank ready jobs with
   `superleader/queue.py` gain-per-cost (`value`/`rank`, blocked excluded) and map
   the result onto pueue priority + group. Re-read `pueue status --json` after any
   restart and verify order survived (S1: queue persists to disk).
5. Read-back verdicts before trusting the lane. First live run must show, per job:
   exit state, cgroup `memory.peak` and `cpu.stat` throttling counters, and that
   killing/pausing via pueue actually stops the whole scope tree. A send that goes
   out proves nothing; the lane is trusted only after these read-backs pass.
6. Upgrade discipline. Drain the queue before any pueue upgrade (S2: major versions
   wipe state). Pin the exact version in the wrapper; bump deliberately.

Explicit non-goals: no Slurm/controller stack on one machine; no fork of pueue
(upstream warns it is not a programmable scheduler — keep our wrapper thin outside
it); no custom queue daemon (Option E) unless pueue groups prove insufficient in
the step-5 read-back.

## Row note (prior work / gap / first step)

- Prior work reused: `study/worker.py` time-fit admission and `next_hours` sizing
  (S8, 2026-12-10); `superleader/queue.py` gain-per-cost ranking; group/parallel
  pattern from pueue Groups wiki under S1.
- Gap researched: no local RAM/CPU admission, priority groups, or cgroup caps exist
  in this repo (negative search above); researched outside via S1-S7 — pueue
  2026-11-18, systemd 2026-09-22 / 2026-11-05, GNU Parallel 2026-11-22, Slurm
  2026-11-24, cgroup v2 flagged long-lived.
- First executable step for the follow-up builder row: create
  `tests/test_local_jobs.py` (red first) asserting the wrapper maps a job class to
  {pueue group, `MemoryHigh=`, `MemoryMax=`, `CPUWeight=` band, priority from
  gain-per-cost}; then build `superleader/local_jobs.py` to pass it.
  Check: `python3 -m pytest tests/test_local_jobs.py -q` green, plus the step-1
  host smoke (`pueue status --json` parses with the three groups present).
- Lander FIX (burst_lander round 3, "changed files outside the brief's FILES"):
  DECIDED: keep this sole file and land it — the brief names it correctly. The brief
  has no FILES heading; its CHANGE ONLY section names `studies/<slug>.md` and the
  allocation table fixes this row's slug, so `files_of` on such a brief returns
  `[]` (`superleader/files_disjoint.py:284-286`) and every changed file reads as
  outside an empty FILES list. The prior commit for this row (07583249) already
  contained only this file (`git show --stat`: 1 file, 231 insertions), so no
  out-of-scope change exists to remove. Re-verified live 2026-12-10 before
  resubmitting: pueue v4.0.5 (2026-11-18), systemd v262 (2026-09-22) and v262.2
  (2026-11-05), Slurm 26.11.0 (2026-11-24) release dates match S1/S3/S4/S6 above.
- No code is changed by this study row; the wrapper above is the next row's job.
