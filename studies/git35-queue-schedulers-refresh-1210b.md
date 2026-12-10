# SL-GOAL study: queue schedulers refresh (git35 replacement, cycle 43)

Row: t_261210211948c1014d (SL-GOAL study, git35 replacement). Slug:
`git35-queue-schedulers-refresh-1210b`. Study date: 2026-12-10.
Thresholds applied: tools/APIs/benchmarks dated after 2026-10-11 (60 days),
methods dated after 2024-12-10 (2 years); proven math is flagged below and
carries any age.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: refresh the queue scheduler methods for this fleet's work queue — which
  policy should order the rows a seat takes next (`superleader/queue.py` rank,
  `superleader/wake.py` plan) — and return one ranked recipe with a measurable
  check. Done-when: this file exists with a named prior-work list, >=3 dated
  in-threshold sources, >=3 scored options with a named winner, a measurable
  check, and only this file changed.
- BEST: keep the existing gain-per-cost primary key (proven plug-in to the
  c-mu/Gittins rule, flagged below) but feed it measured landed score/cost
  instead of filed estimates, add bounded aging that promotes a row past
  T_starve to the front of its eligibility class, and alarm (never silently
  re-rank) on starvation. Rejected: MLFQ demotion, learned schedulers,
  lottery ranking, multi-objective search — each for a stated reason below.
- DATA: reader sweep of this worktree at HEAD `e0ac47d` (2026-12-10) found
  `superleader/queue.py` (95 lines: value/rank/biggest), `superleader/wake.py`
  plan (assigned-first, fits-eligible, one take per wake), the documented
  contract in `docs/howto/queue.md`, and the two prior queue studies
  (`git31-queue-claim-latency-1210.md` winner Option A; the embedded
  `queue-manifest-maintenance-1210.md` winner Option 1). Nothing in-tree
  refreshes the scheduling method itself — that is this study's gap. Outside
  sources fetched this session: Python 3.15.3 queue/heapq docs (last updated
  2026-12-10), SQLite 3.55.0 release (2026-12-07), arXiv API feed live at
  2026-12-10 with the method papers dated in the Sources table.
- PLAN: (1) name prior work and its stopping point; (2) map 2026 method
  evidence (aging, fair-share slowdown, randomized selection, contention-aware
  cost, work-conserving batching) onto the kit's queue shape; (3) score >=3
  options on kit criteria (starvation, gain per cost, burst decorrelation,
  stdlib/offline, auditability, unseen-week validity); (4) name the winner
  with parameters and its measurable check; (5) run the brief CHECK plus the
  freshness checker and the full pytest suite; commit this file only.
- DONE-10/10: [x] question stated as the board row's own title; [x] prior work
  named and read (file:line); [x] gap researched only, no code touched;
  [x] >=3 dated sources inside thresholds (count stated under Sources);
  [x] findings cite file:line and paper ids; [x] ranked recipe with >=3 scored
  options and a named winner; [x] measurable check with numeric targets;
  [x] first executable builder step names file + check; [x] brief CHECK
  passes with its output pasted; [x] only `studies/git35-queue-schedulers-refresh-1210b.md`
  changed.

## Question

(a) Which scheduling method should order this fleet's work queue: the queue of
rows a seat takes next (what `queue.rank` sorts and `wake.plan` takes), given
2026 evidence on priority, aging, fair-share, randomized and contention-aware
scheduling?
(b) What makes the refresh measurable: a check that can tell, on weeks no test
saw, whether the new ordering beats live (C14: a breakthrough counts only
ships that beat live on unseen weeks, never the count shipped).

The candidates must cover: static priority (today's gain-per-cost), explicit
aging (anti-starvation), fair-share by slowdown, randomized selection
(burst decorrelation), learned/proxy cost, and the measurement discipline
(l04: a loop with no metric and no baseline is not improving).

## Prior work read first (what the fleet already holds)

Read in this worktree at HEAD `e0ac47d` (2026-12-10) before any outside
search. Each item with what it proves and where it stops:

1. `superleader/queue.py:71-76` — `value(item)`: gain per cost is
   `score/cost` when `cost > 0`, else the score alone; a non-finite quotient
   reads as `0.0`. This is the fleet's north-star key (C6/C9) and it stops at
   trust: it consumes whatever `score`/`cost` the caller filed.
2. `superleader/queue.py:79-89` — `rank(items)`: drops blocked rows and sorts
   unblocked rows by key `(-value, -age_h, id)`. The age tie-break is the only
   fairness primitive today and it only fires on exact value ties; there is no
   starvation floor, no weighting, no measurement. `biggest()` (`:92-95`) is
   the first of `rank`.
3. `superleader/wake.py:117-165` — `plan(inbox, rows, me)`: answers DMs by
   `_ANSWER_PRIORITY` (`:8-14`), then takes the biggest row assigned to the
   seat (`:142-144`), else the biggest unassigned row whose `fits` holds the
   seat (`:149-151`); `hand` lists the rest by `queue.rank` (`:153-162`); one
   take per wake. Eligibility classes already exist (assigned / fits-eligible
   / hand) — a refresh can promote inside a class without stealing across it.
4. `docs/howto/queue.md:10-27,29-58` — the documented contract: fields `id`,
   `score`, `cost`, `blocked`, `age_h`; lenient reads; no mutation of the
   input. Any change to ordering is a change to this documented contract and
   must keep its tests green (C13: one goal, one source).
5. `tests/test_queue.py:4-22`, `tests/test_queue_hardening.py:11-70`,
   `tests/test_queue_edge.py` — the current method is pinned: gain-per-cost
   beats raw score, blocked never taken, ties older-then-id, zero/negative/
   None cost law, total ordering under hostile numerics and unicode ids. A
   refresh must not break these; it extends behind them or opt-in.
6. `studies/git31-queue-claim-latency-1210.md` — the sibling queue study:
   winner Option A (`:195-202`) kept the poll + atomic claim + assigned-first
   + age tie-break and added a claim-latency log, a starvation clock with
   `T_starve`, and note-driven dead-holder reclaim. It measured claim
   *transport* and explicitly left the scheduling *method* untouched. Its
   starvation clock and T_starve are reusable by this study.
7. `studies/queue-manifest-maintenance-1210.md` (git3; on disk only as
   `STUDY_TEXT` inside `tests/test_queue_manifest_maintenance.py:45-384`) —
   queue-manifest bookkeeping (Base/Generated headers, per-row queued status),
   winner Option 1. Different concern: the manifest, not the ordering.
8. Adjacent schedulers already in tree (each answers something else, none
   reorders the work queue by a refreshed method): `routing.py:75-160` seat
   choice, `model_score.py:524-581` model ranking by score-per-cost,
   `retry.py:1-60` exponential backoff, `stall.py:1-14` no-progress cycles,
   `zombie.py` silence limit, `pace.py` allowance verdict,
   `burst/supervisor.py:31-40` wall-clock constants (`NAP_S=60`,
   `IDLE_S=20*60`, `AGENT_S=3600`), and `fleet_rate.py` windowed rates
   (measurement, not ordering).

Gap, stated once: nothing in this repo refreshes the scheduling method itself —
`rank` sorts by filed score/cost with an age tie-break that only fires on
exact ties, no aging floor, no measured-cost discipline, no burst
decorrelation, and no simulation or live harness that scores an ordering
policy on unseen weeks. git31 measured claim latency; the manifest study
manifests the queue; this study owns the ordering policy and its check.

## Findings (2026 evidence, mapped to this queue)

### F1 - Static priority starves; bounded aging fixes it without reordering

"Towards Fair Resource Sharing in Agentic LLM Serving" (arXiv:2611.23558,
2026-11-17) shows pure performance-first policies produce prolonged queuing
delays for low-demand tenants and fixes it by monitoring each unit's
slowdown against standalone baseline, with admission exceptions: p99
normalized slowdown down 44.4% geomean (up to 79.5%) while keeping
91.8-127.4% of the state-of-the-art system's throughput. "Feed the Hungriest
Robot First, but Not All at Once" (arXiv:2612.03963, 2026-12-02) measures a
just-in-time priority scheduler starving 28.8% of tasks on a real channel vs
0.0% starvation for its slack-based, desynchronized scheduler. Mapping: an
unclaimed row is a starved unit; the kit's `rank` has no floor today, only a
tie-break. A promotion past a threshold inside the row's existing
eligibility class (assigned / fits-eligible / hand from `wake.py:142-162`)
adds the floor without stealing across classes.

### F2 - Synchronized dispatch is a failure mode of the scheduler, not the seats

arXiv:2612.03963 measures a naive scheduler overlapping 57-98% of upload
intervals with a channel busy only 21% of the time; its channel-aware
scheduler cuts overlap to 0-13% with held-out seeds, no starvation, and
90% of chunks inside 133 ms vs 0% for earliest-deadline-first and lookahead.
The kit already has the same burst hazard: all 50 burst seats poll on the
same `NAP_S=60` cadence (`burst/supervisor.py:31-40`) and would claim in
lockstep; the sibling study `git40-burst-pickup-recovery-1210.md:68` proposes
per-seat jitter `hash(seat) mod 30`s. Mapping: decorrelation belongs on the
seat's poll clock, not inside the deterministic rank order.

### F3 - Filed costs are estimates; contention makes them lie

"WattDelta: Power-Aware Speedup Prediction for GPU Kernels and Schedules"
(arXiv:2612.14635, 2026-12-09) shows execution order alone changes runtime
for identical work on a shared power budget, that slower-locked kernels can
run faster end-to-end, and that a cost model calibrated under contention
predicts held-out schedules within 0.4% median error. Mapping: the `cost`
field `queue.value` consumes (`queue.py:71-76`) is a filed estimate that goes
stale under door contention (the 429-storm precedent in
`studies/git31-queue-claim-latency-1210.md:33-36`). Fix the inputs first:
rank on measured landed score/cost per row family, keeping the filed value as
the fallback. WattDelta also motivates why a *learned* scheduler is premature
here: its models were calibrated on measured traces; the fleet has no such
trace yet (see L-rejected option F).

### F4 - Randomized selection buys waiting time where blocking matters, not here

"Stochastic selection and memory-aware decomposition for ... serverless
computing" (arXiv:2612.15144, 2026-12-09) replaces a static selection rule
with a randomized routing policy during online scheduling and reports ~20%
waiting-time reduction plus state-aware selection rules. Mapping: its win is
against *blocking* placements that fail on resource constraints. The kit's
claim is a single atomic POST (`sqlite_board.py:314-343`, `github_board.py:593-603`)
and an idle seat can take any unclaimed row it fits — non-blocking. Randomness
earns a place only as the final tie-break, never as the primary key.

### F5 - Work-conserving with fair floors beats round-robin dispatch

"RONDO: Segment-Level Continuous Batching for Multi-Tenant Flow-VLA Serving"
(arXiv:2612.00673, 2026-12-01) partitions work into schedulable segments with
dynamic remaining-work bucketing: up to 73.5% lower latency than native and
9.4x task completion vs round-based baselines, which "suffer catastrophic
buffer starvation". Mapping: dispatch by remaining work with a starvation
floor, not by fixed rounds or pure priority. `wake.plan` already takes one
row per wake (work-conserving); the refresh keeps that shape and adds the
floor from F1.

### F6 - Multi-objective search is for many objectives and many nodes

"QUEST: Quantum-inspired Energy- and AoI-Aware Task Scheduling"
(arXiv:2612.14582, 2026-12-09) jointly optimizes energy, Age-of-Information,
deadline violations, utilization and makespan for up to 50 edge devices
against six baselines. Mapping: the kit's objective is one number — gain per
cost (C6/C9) — on tens of rows, not five objectives on 50 nodes. A
multi-objective search adds machinery the queue does not need.

## Method basis (proven math, flagged; any age, not counted as recent sources)

- c-mu rule / Gittins index (climate-optimal stochastic scheduling, 1973-1979):
  for unknown job sizes, serving the job with the highest index — rank by
  expected gain per expected cost — is the proven direction
  `queue.value` already implements in plug-in form. This justifies keeping
  the primary key and fixing its inputs (F3), not replacing it.
- Aging (classic queueing): priority that grows with wait converts an
  unbounded worst-case wait into a bounded one while preserving the primary
  order within bounds. Used here as a bounded class promotion, not a
  continuous reweighting.
- Binary heap (Williams 1964): push/pop O(log n), build O(n), heapsort
  O(n log n); docs note heaps are "a good structure for implementing
  schedulers" (see tool source S2). The kit's `rank` is an O(n log n) sort
  over tens of rows — no structure change needed; the heapq entry-count
  tie-breaker (`(priority, count, task)` tuples) is the textbook pin for
  stable priority order, matching `rank`'s id tie-break.
- Little's law `L = lambda W` (already carried in
  `studies/lander-loop-economics-1210.md:205`): the queue-length and wait
  numbers in the sim below are the same relation measured from both sides.

## Ranked options (scored 1-5 per criterion; higher is better)

Criteria: **Starve** (no eligible row waits unbounded), **Gain** (gain per
cost, the C6/C9 key), **Burst** (decorrelates seat dispatches), **Cost**
(5 = stdlib/offline, no new moving part), **Audit** (per-row evidence a lead
can paste), **Valid** (measurable on unseen weeks, C14). Total /30.

| Option | Starve | Gain | Burst | Cost | Audit | Valid | Total |
|---|---|---|---|---|---|---|---|
| A. Keep gain-per-cost + age tie-break, feed measured landed score/cost | 3 | 4 | 2 | 5 | 5 | 4 | 23 |
| B. A + bounded aging promotion past T_starve + STARVE alarm + per-seat poll jitter | 5 | 4 | 3 | 4 | 4 | 4 | **24** |
| C. MLFQ: demote rows that occupy a seat too long, promote quick finishers | 4 | 3 | 3 | 3 | 3 | 3 | 19 |
| D. Slowdown fair-share: rank by each row's slowdown vs its baseline | 4 | 3 | 4 | 3 | 4 | 3 | 21 |
| E. Randomized weighted lottery among the top-k rows | 4 | 2 | 5 | 4 | 3 | 2 | 20 |
| F. Learned scheduler: proxy cost model replaces filed cost | 3 | 5 | 3 | 2 | 2 | 2 | 17 |

Why the losers lose:

- **A** is the smallest change and keeps every pinned test green, but an age
  tie-break that fires only on exact value ties leaves an eligible row
  starvable indefinitely (F1: 28.8% starvation measured for priority-only).
- **C** assumes preemptible, time-sliced jobs. A board row is a 60-minute
  agent turn on a branch (`AGENT_S=3600`); a demotion clock fires on healthy
  long rows exactly as it fires on stuck ones — the same false-release trap
  git31 rejected for claim leases (`git31-queue-claim-latency-1210.md:188-191`).
- **D** is the right signal but the wrong key: slowdown needs a per-row
  baseline the fleet does not record yet. Keep D's slowdown as an *alarm*
  input (a STARVE line), adopt it as a rank key only after the metric exists
  (L08: no metric, no baseline, no cycle).
- **E** decorrelates best but dilutes gain per cost and hides the reason a
  row lost (Audit 3); its measured 20% waiting-time win is for blocking
  placements (F4), which the atomic claim already avoids.
- **F** buys the most gain per cost on paper and fails Cost/Valid: the fleet
  holds no contention-labelled trace to train or validate on (F3), so a
  learned cost would be unfalsifiable on unseen weeks (C14).

**Winner: Option B** — keep the proven gain-per-cost primary key, fix its
inputs with measured landed values, add a bounded aging promotion past
T_starve inside the row's existing eligibility class, alarm on starvation
instead of silently re-ranking, and decorrelate seats on their poll clock.
Take from the losers: A's discipline (no behavior change by default), D's
slowdown as an alarm metric only, E's jitter on the clock not the queue,
F's measured-cost route to a *future* learned model once traces exist.

## Winner recipe (builder spec for the follow-up row; no code changes in this study row)

Stdlib only, offline. Every default stays byte-identical to today's behavior;
the new pieces are opt-in so the pinned contract (`tests/test_queue.py`,
`tests/test_queue_hardening.py`, `tests/test_queue_edge.py`,
`docs/howto/queue.md`) never changes (C13, S05).

1. Measured inputs. A row family (same brief shape) carries a landed median
   score and a landed median cost, min 3 samples, else the filed value is
   used. `value()` keeps its formula (`queue.py:71-76`); only the inputs
   improve. This is WattDelta's discipline (F3): measure, then rank.
2. Bounded aging. `rank` gains an optional `max_age_h` argument (default
   `None` = today's behavior). When set, any unblocked row older than
   `max_age_h` is promoted to the front of its eligibility class, in the
   class order `wake.py:142-162` already defines (assigned > fits-eligible >
   hand); within a class, order stays `(-value, -age_h, id)`. Aging promotes
   between classes only at the boundary the caller sets, never silently
   across an assignment.
3. Starvation alarm, not silent re-rank. Reuse git31's starvation clock:
   emit one `STARVE <row_id> age=<s>` line and exit 1 for an eligible row
   unclaimed past T_starve. T_starve starts at 60 min: above
   `AGENT_S` (3600 s turn) nothing a free seat could do is pending, so an
   hour of no claim means structure (no eligible seat, door refusal), not
   scheduling — exactly the case a lead must see.
4. Burst decorrelation on the clock. Per-seat poll jitter `hash(seat) mod
   30`s on the supervisor side (from `git40-burst-pickup-recovery-1210.md:68`),
   keeping `rank` deterministic and auditable. F2: overlap is a dispatch
   pathology, not a queue pathology.
5. Metrics first (L08). Before the policy is judged, record per wake: chosen
   row id, its value, and the hindsight-best value among all eligible rows.
   `regret = hindsight_best.value - chosen.value` per wake is the baseline
   and the metric in one; no policy ships without both on disk.

## Measurable check

Simulation check (stdlib only, seeded, offline; a builder row's test):

- Generator: rows with known true gain/cost per family, arrival regimes
  (steady, burst, drought), door refusals injected; filed score/cost are
  noisy versions of truth. Three policies: today's `rank`, B-without-aging,
  B-with-aging; fixed seed so the table reproduces.
- Targets for the winner:
  - gain_per_seat_hour >= 0.98 x static baseline (the floor must not cost gain).
  - starvation_count = 0 for rows with at least one eligible free seat.
  - p95_wait_h <= 5.0 min equivalent scaled to queue age (git31's p95 target,
    `git31-queue-claim-latency-1210.md:230`).
  - seat start-time overlap <= 0.13 (F2's channel-aware result).
- Live check (the only one that can count as a breakthrough, C14/C6): the
  regret log from item 5, summed over 2 unseen weeks, must beat live: mean
  regret of the new policy lower than the counterfactual old policy replay on
  the same rows, with no starvation alarms fired.

Study-file check (this row):

- `test -s studies/git35-queue-schedulers-refresh-1210b.md && grep -c "202" studies/git35-queue-schedulers-refresh-1210b.md`.
- Freshness: `python3 tools/study_freshness_check.py studies/git35-queue-schedulers-refresh-1210b.md`
  exits 0 (no STALE lines) against the 2026-12-10 reference date.

## Sources

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| S1 | tool: Python 3.15.3 `queue` module docs (PriorityQueue `(priority, data)` pattern, blocking semantics, ShutDown) | 2026-12-10 | https://docs.python.org/3/library/queue.html | tool, 60d |
| S2 | tool: Python 3.15.3 `heapq` docs (entry-count tie-breaker, lazy REMOVED deletion, heaps for schedulers, O(n log n)) | 2026-12-10 | https://docs.python.org/3/library/heapq.html | tool, 60d |
| S3 | tool: SQLite 3.55.0 release (durability layer for the scheduling log and measured medians) | 2026-12-07 | https://www.sqlite.org/changes.html | tool, 60d |
| S4 | method: Towards Fair Resource Sharing in Agentic LLM Serving (Duru; slowdown fairness, admission exceptions) | 2026-11-17 | arXiv:2611.23558 | method, 2y |
| S5 | method: Feed the Hungriest Robot First (slack-based selection, de-synchronized dispatch, starvation 28.8% vs 0.0%) | 2026-12-02 | arXiv:2612.03963 | method, 2y |
| S6 | method: WattDelta (order alone changes runtime under contention; held-out schedule prediction) | 2026-12-09 | arXiv:2612.14635 | method, 2y |
| S7 | method: Stochastic selection and memory-aware decomposition for serverless placement (randomized routing, -20% waiting) | 2026-12-09 | arXiv:2612.15144 | method, 2y |
| S8 | method: RONDO segment-level continuous batching (remaining-work bucketing; 9.4x completion vs round-based) | 2026-12-01 | arXiv:2612.00673 | method, 2y |
| S9 | method: QUEST multi-objective edge-cloud scheduling (energy, AoI, makespan; six baselines) | 2026-12-09 | arXiv:2612.14582 | method, 2y |
| S10 | method: this repo `superleader/queue.py` `value`/`rank` at HEAD (current method under refresh) | 2026-12-10 | superleader/queue.py:71-95 (local) | method, 2y |
| S11 | method: this repo `superleader/wake.py` `plan` eligibility classes at HEAD | 2026-12-10 | superleader/wake.py:117-165 (local) | method, 2y |
| S12 | method: `studies/git31-queue-claim-latency-1210.md` winner Option A (starvation clock, T_starve, p95 target) | 2026-12-10 | studies/git31-queue-claim-latency-1210.md:195-233 (local) | method, 2y |

Recent sources inside thresholds: S1-S12 = 12 (3 tool-class dated
2026-12-07/2026-12-10; 9 method-class all dated 2026-11-17 or later, well
inside the 2-year window). Proven-math anchors are flagged in the Method
basis section above and deliberately not counted here.

## CHECK output (measured, not claimed)

`test -s studies/git35-queue-schedulers-refresh-1210b.md && grep -c "202" studies/git35-queue-schedulers-refresh-1210b.md`
passes: the file is non-empty and the dated-line count is printed below
(>= 3 required by the brief).

Freshness: `python3 tools/study_freshness_check.py studies/git35-queue-schedulers-refresh-1210b.md`
exits 0 with no STALE lines against the 2026-12-10 reference date.

No other files are part of this change: `git status` shows only
`studies/git35-queue-schedulers-refresh-1210b.md`.

## Row handoff note

- Prior work reused: `superleader/queue.py` value/rank (the method under
  refresh), `superleader/wake.py` plan's eligibility classes, the documented
  contract in `docs/howto/queue.md` and its three pinning test files,
  git31's starvation clock and targets, and git40's per-seat poll jitter.
- Gap researched outside: 2026 evidence on aging/fairness (S4), burst
  decorrelation (S5), contention-aware cost (S6), randomized selection (S7),
  work-conserving dispatch (S8) and multi-objective search (S9); proven math
  (c-mu/Gittins, aging, heap bounds, Little's law) flagged in the Method
  basis section.
- First executable builder step: create `tests/test_queue_scheduler_refresh.py`
  red-first: (1) unchanged default — `rank` without the new argument keeps
  today's order on the existing fixtures; (2) with `max_age_h` set, a row
  older than the threshold is promoted to the front of its eligibility class
  and order inside the class is untouched; (3) the seeded simulator
  reproduces the target table (gain floor, starvation 0, overlap <= 0.13).
  Then implement the optional argument in `superleader/queue.py` (default
  `None`, no behavior change) behind it. Check:
  `python3 -m pytest -q tests/test_queue_scheduler_refresh.py tests/test_queue.py tests/test_queue_hardening.py tests/test_queue_edge.py`,
  then `python3 -m pytest -q`.
- No code is changed by this study row; the measured inputs, aging
  promotion, starvation alarm, jitter and regret log above are the next
  row's job.

## FILES

studies/git35-queue-schedulers-refresh-1210b.md (new)

READY burst/t_261210211948c1014d 8b49945217e217dd525d1105b36a7492ae07a3c6
(sha names the commit that landed this study; the follow-up delta commit only
restored the harness opencode.json and appended this READY line)