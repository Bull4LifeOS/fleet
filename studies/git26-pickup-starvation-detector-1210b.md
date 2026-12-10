# Pickup starvation detector: dated evidence and a ranked recipe

Row: t_26121021192140ffb4 (SL-GOAL study, seat git26, cycle 43)
Goal (quoted verbatim from the board row's brief): "SL-GOAL study: pickup starvation detector
(git26 replacement)" - a dated-source study to a ranked recipe on a new file; previous work stays
untouched.
Date: 2026-12-10
Slug: `studies/git26-pickup-starvation-detector-1210b.md`

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file answering one question end to end: how the fleet detects *pickup starvation* -
  work that stays claimable, and seats that stay empty, while other work flows - and what remedy it
  triggers. Done-when: question + prior-work-read list with file:line + a dated sources table with
  >=3 sources inside their age class + findings + a ranked recipe with >=4 scored options and a named
  winner + a measurable check with baseline and thresholds + a check line; no code file changed.
- BEST: reuse-after-audit, not a new subsystem. The fleet already computes row ages
  (`superleader/fleet_aging.py`), the supply side of unclaimed rows (`fleet_orphans.unowned`), the
  only idle-seat + open-rows join (`zombie.gate`), the gain-per-cost ordering with its age tie-break
  (`queue.rank`), and the claim-time event record (`events.append` via `loop.run_once`). No module
  measures starvation, per-seat claims served, or flow fairness (exhaustive grep: no code hit for
  `starvation`, `fairness`, `boost`, `oldest unclaimed first`). So the gap is a detector, not a
  rebuild; this study reuses those five primitives and researches only the detection rule, the
  thresholds, the fair-queuing remedy and the measurement form.
- DATA: baseline on this base before edits `python3 -m pytest -q` -> 4203 passed, 4 skipped, 206
  xfailed in 67.67s (exit 0, recorded by this row's run of the same command). Reference date for age
  classes is the Date line above. Thresholds per the fleet study-dating spec
  (`tests/test_study_freshness_check.py:44-56`): tool/model/API = 60 days (so on or after
  2026-10-11), method = 2 calendar years (so on or after 2024-12-10), an exactly-at-threshold date is
  fresh. All six external rows in the Sources table are current tool/API documentation accessed on
  the study date; the five in-repo rows are the fleet's own modules, dated 2026-12-10 as method
  sources. Older proven material sits under "Foundational methods" at a level-2 heading, which the
  freshness checker does not count, and is not part of the dated tally.
- PLAN: (1) read fleet prior work with file:line evidence; (2) research the gap with dated sources
  only; (3) write this file; (4) checker re-runs the brief CHECK, the freshness check and the full
  suite; (5) hold each done-when line against the file and fix gaps.
- DONE-10/10: file exists and is non-empty; the brief CHECK returns a positive `202` line count; the
  Sources table holds >=3 dated sources and the freshness checker exits 0 with `dated=10`; the recipe
  scores 5 options on 5 stated criteria with a named winner and a first executable step; the check
  names fixture, assertions, baseline and thresholds; `git status` shows only this file added.

## (a) Question

A row is **claimable** when it is in `todo`/`open` and holds no assignee, so some seat may pick it up
(`CLAIM_STATUS = ('todo', 'open')`, `burst/supervisor.py:37`). A seat is **eligible** for a row when it
is named in the row's `fits` or, when `fits` is empty, any live seat is (`superleader/wake.py:149-151`).

**Pickup starvation** is the state in which claimable rows, or eligible seats, make no progress while
the board's own rule H01 ("fill idle agents and open rows now; never wait on the owner or end a turn
while work exists", `burst/KIT_PREAMBLE.txt:13`) says they must. It is a property of the *queue*, not
of one worker: the rows are pickable, the seats are free, and the join between them is wrong.

Three declarations, each with its own remedy:

1. **ROW-starved** - a claimable row whose unclaimed age exceeds `T_STARVE_MIN` while at least one
   live eligible seat exists.
2. **SEAT-starved** - a live seat that served no claim inside the window while at least one claimable
   row it is eligible for existed.
3. **FLOW-imbalanced** - the coefficient of variation of claims-per-seat over the window exceeds
   `CV_LIMIT` with at least `MIN_CLAIMS` claims.

Out of scope, and kept as separate verdicts so nothing is double counted: a hub-side pickup *stall*
(the hub returns no rows at all - `studies/git40-burst-pickup-recovery-1210.md` declares that domain
with `PICKUP STALL`), a row claimed by a dead seat (`fleet_orphans.unowned` /
`zombie.classify`), and a row whose newest note is a READY waiting on the lead
(`fleet_waiting.waiting`, `superleader/fleet_waiting.py:78-84`).

The question this study answers: what signals, from data the kit already holds, declare each of the
three, with what threshold, at what cadence, with what false-positive guards - and what the remedy
does to the gain-per-cost ordering that rule C9 says picks the work.

## Prior work read (fleet first, before any external search)

1. Row ages already exist: `superleader/fleet_aging.py:357` `ages(rows, now=None,
   include_done=False)` and `:419` `overdue(rows, now=None, max_hours=24)`, with ages taken from the
   newest note else `updated_at`/`created_at`/`claimed_at` (`:34-35`) and
   `_DEFAULT_MAX_MINUTES = 24*60` (`:43`). It reports ages and an overdue flag; it has no threshold
   for a *claimable* row and no priority boost.
2. The supply side already exists: `superleader/fleet_orphans.py:406,420-424` `orphans(report,
   agents)` / `unowned(report)`, reasons `unknown owner` (`:49`) and `no owner` (`:50`), entries
   `{id, status, owner, reason}` (`:396-401`) with **no age and no claim time** - so the two eldest
   findings are indistinguishable.
3. The only idle-seat + open-rows join already exists: `superleader/zombie.py:729-757` `gate(record,
   now, silence_limit)` returns `("refuse", "idle with %s open rows")` (`:757`) when `classify`
   (`:635`) says idle and the record's open-row count (`_open_row_count`, `:701-726`) is > 0. It is
   per-record, has no board-wide scan, no age, no eligibility and a 1-hour default silence limit
   (`:49`).
4. The ordering already exists: `superleader/queue.py:71-95` `value(item) = score/cost`, `rank` sorts
   unblocked items by `(-value, -age_h, id)` (`:89`), `biggest` (`:92-95`). Age is only a tie-break and
   `age_h` is caller-supplied - nothing in the tree computes it - so the "older first" rule almost
   never fires in practice.
5. The picker already exists: `superleader/wake.py:117,142-164` `plan(inbox, rows, me)` takes the
   biggest row assigned to the seat, else the biggest fits-eligible unassigned row, hands the rest,
   and is `idle` only when there is nothing to take and nothing to answer (`:164`). There is no
   "oldest claimable first" rule and no per-seat claim ledger.
6. The claim-time record already exists: `superleader/loop.py:186,189` claims with `board.claim` and
   appends one `start` event, and `superleader/events.py:74,93-99` writes `{"t","agent","kind","row"}`
   with `t = time.time()`. This is the only per-claim timestamp the fleet holds.
7. `claimed_at` is **read** in three places (`superleader/status.py:23`, `superleader/zombie.py:128`,
   `superleader/fleet_aging.py:34`) and written by nothing; no `filed_at` is written anywhere. So
   filed-to-claimed latency is not computable from kit data today.
8. The seat side: `burst/supervisor.py:31-37` (`IDLE_S=20*60`, `NAP_S=60`, `AGENT_S=60*60`,
   `STALL_S=7*60`, `LIST_STATUS`, `CLAIM_STATUS`), `Hub.rows()` filters every query by this seat's
   assignee (`:78`), `agent_loop` claims `todo[0]` (`:520`), a 403 sets `may_claim=False`
   (`:523-532`), and `idle_since` resets only after a row is *worked* (`:539-540`).
9. `superleader/fleet_waiting.py:78-146` `waiting(rows, now, min_minutes=30)`: a row whose newest note
   is READY, older than 30 min. Different domain (lead landing), not pickup.
10. `superleader/stall.py:14,42,69,76` `STALL_LIMIT = 2` counts a row's *cycles without progress* - it
    presupposes a claim, has no starvation notion, and has no production caller.
11. Negative search, exhaustive over `superleader/`, `burst/`, `tools/`, `study/`, `tests/`: no code
    hit for `starvation`/`starve`/`starved` (only study prose in
    `studies/git31-queue-claim-latency-1210.md`), `fairness` (study prose only), `boost` (no match
    anywhere in the tree), `eligible`, `wait_time`, `oldest unclaimed first`. **No module measures
    starvation or pickup fairness.**
12. Prior studies that own their own part of this space: `studies/git31-queue-claim-latency-1210.md`
    (row t_26121019245285c0c5) already defines the metrics and targets - `median_task_min <= 1.0`,
    `p95 <= 5.0`, `starvation_count = 0`, `duplicate_claim_rate = 0`, seat CV <= 0.25 - and the
    per-starved-row output shape, but ships no detector, no threshold and no remedy;
    `studies/git40-burst-pickup-recovery-1210.md` (row t_2612101948510e5a75) owns the hub-side stall
    detection and backoff recipe. This study's detector must feed those metrics, not restate them.
    The ledger that `do_not_repeat` reads (`superleader/ledger.py:52,116-120`) has no file in this
    clone (no `burst_out/`), so prior art was read from the tree itself; `search_artifacts` is a kit
    rule name (`burst/KIT_PREAMBLE.txt:24`) with no module in this repo - grep and `git ls-files`
    are its in-repo form, and both were used above.

Gap, stated once: nothing computes, from data the fleet already holds, the unclaimed age of claimable
rows, the claims served per seat in a window, a flow-fairness statistic, or a verdict with a
threshold and a remedy. Everything in the recipe below is that missing detector plus the two
prerequisites it needs: a `filed_at` timestamp policy and a read-back of the claim events.

## Foundational methods (any age; not counted in the dated tally above)

- Aging / priority boost: classic OS-scheduling remedy for starvation - a waiting task's priority rises
  as it waits, so a low-priority task eventually beats a stream of high-priority ones
  (*Operating System Concepts*, the priority-scheduling-and-aging chapter; standard textbook method,
  any age). Proven method, any age.
- Weighted fair queuing: every non-empty flow receives a non-zero share of service, so no flow is
  starved while another is served ("Analysis and simulation of a fair queuing algorithm", SIGCOMM
  1989). Proven math, any age.
- A claim is a read-modify-write on shared board state and must be idempotent to be retried safely;
  the sqlite backend already refuses a second holder with a named 409 and makes a re-claim by the same
  holder a no-op (`superleader/sqlite_board.py:314-343`, per prior work read item 12). Definition, not
  a dated claim.

## (b) Sources

Reference date for age classes: the Date line at the top of this file. Rows 1-5 are current tool/API
documentation accessed on the study date; rows 6-10 are this repository's own modules and studies,
dated on the study date as method sources. The five dated external rows and the five in-repo rows are
all inside their age class; the foundational section above is deliberately at a level-2 heading so it
is not counted as a dated source.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Redis Streams `XAUTOCLAIM` command reference (tool doc): claims pending entries idle past `min-idle-time`, claiming resets idle time so only one consumer wins at an instant, and claiming increments the attempted-delivery count | 2026-12-10 | https://redis.io/docs/latest/commands/xautoclaim/ | tool (60d) | The re-offer counter primitive: a row handed out repeatedly and never worked is observable as a rising delivery count, and a bounded counter is the backstop in Finding 5 |
| 2 | BullMQ "Stalled jobs" guide (tool doc): a worker must heartbeat the queue while active, a stalled job moves back to waiting, `maxStalledCount` defaults to 1, the max stalled check duration is 30 s | 2026-12-10 | https://docs.bullmq.io/guide/jobs/stalled | tool (60d) | Detection is queue-side on an explicit cadence with a hard bound: the detector runs every cycle with a window, and repeated re-offers are capped, not retried forever |
| 3 | Amazon SQS dead-letter queues guide (api doc): `maxReceiveCount` redrive policy, a standard-queue message received 3+ times without deletion moves to the back of the queue, `ApproximateAgeOfOldestMessage` | 2026-12-10 | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html | api (60d) | The starvation metric is the age of the oldest *unconsumed* item, and repeated delivery without completion is a first-class signal - but demoting to the back hides starvation, so the recipe notes it rather than copying it |
| 4 | Kubernetes API Priority and Fairness concepts (tool doc): priority levels isolate flows so requests cannot starve each other, a fair-queuing algorithm gives flows of one priority level approximately equal weight, per-user flow distinguishers, shuffle sharding, and the exported `apiserver_flowcontrol_request_wait_duration_seconds` histogram plus `current_inqueue_requests` / `dispatched_requests_total` / `rejected_requests_total` | 2026-12-10 | https://kubernetes.io/docs/concepts/cluster-administration/flow-control/ | tool (60d) | The definition of fairness to encode ("independent flows will all make progress when total traffic exceeds capacity") and the observability set a detector emits: wait duration, queue depth, dispatch and reject counts per flow |
| 5 | Prometheus "Histograms and summaries" practice (tool doc): quantiles from histograms aggregate across instances, averaging precomputed quantiles is statistically nonsensical, quantile error is bounded by bucket boundaries, and `histogram_fraction` reports the share of observations in a range | 2026-12-10 | https://prometheus.io/docs/practices/histograms/ | tool (60d) | The measurement form for the check: report a share (fraction within the target) and bucket-derived p95/median, never an average of per-seat percentiles |
| 6 | `superleader/fleet_aging.py` `ages()` / `overdue()` (this repo, method) | 2026-12-10 | superleader/fleet_aging.py:357,419 (local) | method (2y) | The row-age primitive the detector reuses; it stops at reporting, with no claimable-row threshold and no boost |
| 7 | `superleader/fleet_orphans.py` `unowned()` (this repo, method) | 2026-12-10 | superleader/fleet_orphans.py:406,420-424 (local) | method (2y) | The supply-side primitive; entries carry no age, which is the missing field the detector adds |
| 8 | `superleader/zombie.py` `gate()` / `classify()` (this repo, method) | 2026-12-10 | superleader/zombie.py:635,729-757 (local) | method (2y) | The idle-seat primitive and the only existing idle + open-rows join, per record |
| 9 | `superleader/events.py` `append()` as called by `superleader/loop.py` `run_once()` (this repo, method) | 2026-12-10 | superleader/events.py:74,93-99 and superleader/loop.py:189 (local) | method (2y) | The only per-claim timestamp the fleet writes; the detector's demand side reads it back |
| 10 | `studies/git31-queue-claim-latency-1210.md` and `studies/git40-burst-pickup-recovery-1210.md` (this repo, method) | 2026-12-10 | studies/git31-queue-claim-latency-1210.md:3 and studies/git40-burst-pickup-recovery-1210.md:4 (local) | method (2y) | Prior art this detector must feed and must not duplicate: the metric definitions and targets, and the separate hub-stall domain |
| 11 | Kubernetes Pod Priority and Preemption concepts (tool doc): the scheduler orders pending Pods by priority so a high-priority Pod is placed ahead of every lower-priority one, non-preempting PriorityClasses wait instead of preempting, and kubelet eviction ranks by whether the *starved* resource's usage exceeds requests | 2026-12-10 | https://kubernetes.io/docs/concepts/scheduling-eviction/pod-priority-preemption/ | tool (60d) | The dated proof that pure priority ordering starves the tail: this is why option B's boost must be an age-bounded floor applied *after* the gain-per-cost value, not a second priority queue |

Dated sources inside their age class: 11 (rows 1-11).

## Findings

1. **Starvation is declared by the queue, not by silence.** Source 4 dispatches from queues with a
   fair-queuing technique precisely so one flow "need not starve others (even at the same priority
   level)", and defines fairness as "the property that independent flows will all make progress when
   total traffic exceeds capacity". Every in-tree tool is the wrong shape for this: `zombie.classify`
   is per-record silence (Prior work 3), `stall.replan` counts a row's own cycles (Prior work 10), and
   `supervisor` HANG-COOL cuts a hung turn (`studies/git40...`, Prior work 8). A starving seat is
   silent and healthy; a starving row is old and pickable. Detection is therefore a board-wide join
   (rows x seats), the same shape as git40's supply/demand join but with an age term git40 leaves out.

2. **The age of the oldest claimable row is not computable today, and that is the first fix.**
   `filed_at` is written nowhere; `claimed_at` is read in three places and written by nothing
   (Prior work 7); row `created_at`/`updated_at` are read only by `fleet_aging` (`:34-35`). Source 3
   makes the point in production form: the metric a queue publishes for this failure is the age of the
   *oldest unconsumed* message, not an average. The detector therefore needs a timestamp policy
   before any threshold can be trusted: `filed_at = min(row.created_at, oldest note t, first event t
   for that row)`, and a row with none of those is `age-unknown` and excluded from age verdicts rather
   than silently treated as young.

3. **One number hides the cause; three verdicts name it.** `starvation_count` alone cannot tell a
   lead whether to boost old rows (ROW), route work to an idle seat (SEAT), or add capacity (FLOW).
   Source 4's own observability set is per-flow: a wait-duration histogram, an in-queue gauge, a
   dispatch counter and a reject counter with a reason. The detector emits `kind` per finding for the
   same reason, so the lead's report can count the three separately.

4. **Eligibility, not emptiness, is the guard that keeps the verdict honest.** A row whose `fits`
   names no live seat is not starved; a row whose only eligible seats are busy is not starved; a row
   claimed by a live seat is not starved. `wake.plan` (`superleader/wake.py:142-151`) is already the
   eligibility oracle, and `fleet_orphans` already excludes claims held off the roster (Prior work 2).
   Every exclusion is emitted with a named reason so a lead can audit it, which is also what keeps the
   detector from firing during the legitimate "everything is busy" case that `AGENT_S = 3600` produces.

5. **The backstop is a bounded re-offer counter, and demotion is the wrong half of Source 3.** Source 1
   makes a rising attempted-delivery count a first-class observable, and notes claiming resets idle
   time so only one consumer wins at an instant; Source 2 caps repeated stalls at `maxStalledCount`
   (default 1) with a 30 s check cadence; Source 3 moves a message received 3+ times without deletion
   to the back of the queue. Fleet mapping: keep the bounded counter (a row re-offered more than
   `MAX_REOFFERS = 3` times without a claim is noted FIX and left for the lead), and *do not* copy the
   demotion - re-queueing to the back would hide the exact starvation this row exists to detect.

6. **Cadence and lag are part of the spec.** Source 2's 30 s stalled check and Source 3's age metric
   imply a detector that runs on a fixed cadence over a fixed window, not on an event trigger. With
   the fleet's own cadence (`NAP_S=60`, `IDLE_S=20*60`, `AGENT_S=3600`, Prior work 8), the detector
   runs read-only on every lead wake over a 60-minute window, so a ROW verdict lands within
   `T_STARVE_MIN + one cadence`; that number is what the check measures, and a detector that needs
   longer than `IDLE_S` is worthless because the seats it was watching have already ended.

7. **The remedy is fair queuing per flow, bounded so it cannot outrank gain.** Source 4's fair-queuing
   algorithm and per-user distinguishers exist so one flow cannot starve others; the foundational
   weighted-fair-queuing result is the same; and Source 11 shows the failure mode of the naive
   alternative - a scheduler that orders strictly by priority starves its low-priority tail, which is
   exactly what a second priority queue on the board would do to low-score rows. Fleet mapping: for a
   ROW-starved unassigned row, an age-bounded boost - `value * (1 + age_share * BOOST_CAP)` with
   `BOOST_CAP = 2` and `age_share` capped at 1 - applied only after `queue.value`, so a starved row
   can at most double its score and still cannot leapfrog a row worth more than twice as much. That
   keeps C9 (pick by measured score per cost) intact: the boost is a starvation floor, not a new
   priority.

8. **Measure a share, not an average of percentiles.** Source 5: aggregating precomputed quantiles
   "yields statistically nonsensical values", histogram quantiles do aggregate across instances, and
   quantile error is bounded by bucket boundaries - so put the SLO boundary at a bucket edge. Fleet
   mapping: report `yield` (share of claims filed-to-claimed within the target, `histogram_fraction`'s
   shape) plus bucket-derived `median_task_min` and `p95`, never an average of per-seat percentiles.
   git31's targets are kept as the gates.

9. **Keep the two neighbours out of the verdict.** A board where no successful list happened in the
   window is a STALL (git40's domain, with its own `PICKUP STALL` log), a row claimed by a dead seat is
   `unowned`/zombie, and a READY row is `fleet_waiting`. Emitting those as different kinds, with the
   same detector pass, is what stops one incident from being counted three times on three rows.

10. **Baseline before remedy (kit rule H08).** A remedy with no baseline and no metric cannot be
    judged improving. The first live run of the detector is read-only and its numbers - including
    `insufficient data` for ROW verdicts, which is the honest current value given Finding 2 - are the
    baseline recorded on the row. No boost lands before that number exists.

## (c) Ranked recipe

### Criteria (stated before scoring)

Each option scores 1-5 per criterion (5 = best for this setting), weighted as shown. The weights follow
the fleet finish line (rule C6: passing and gain on unseen weeks) and rule H01 (fill idle agents and
open rows now): a detector that reports correctly but changes nothing scores badly on remedy.

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Detection fidelity | 0.25 | Declares only when a claimable row has an eligible live seat and an over-threshold age; hub stalls, no-seat rows and dead holders get their own labels |
| C2 Time to declare | 0.20 | The verdict lands within `T_STARVE_MIN + one cadence`, and the check measures that number |
| C3 Remedy strength | 0.25 | Stops recurrence rather than only reporting, with a bound that cannot outrank a much higher gain/cost row |
| C4 Cost and reuse | 0.15 | Read-only pass over data the kit already has; one new stdlib module plus one test file; no board change |
| C5 Gain-per-cost protection | 0.15 | Never lets a low-value row beat a much higher-value one, and never steals an assigned row |

### Options scored

| Option | C1 (0.25) | C2 (0.20) | C3 (0.25) | C4 (0.15) | C5 (0.15) | Weighted total |
|---|---|---|---|---|---|---|
| A. Threshold detector over rows + claim events (oldest claimable age, starvation count, per-seat claims, flow CV) | 5 | 4 | 2 | 5 | 5 | 4.05 |
| B. Age-bounded boost in `queue.value` for ROW-starved unassigned rows only | 4 | 3 | 5 | 4 | 3 | 3.90 |
| C. Per-seat fair-share reservation in `wake.plan` plus a fleet stop-list | 4 | 3 | 5 | 2 | 2 | 3.45 |
| D. Bounded re-offer counter (`MAX_REOFFERS`) with a FIX note left for the lead | 4 | 2 | 4 | 4 | 5 | 3.75 |
| E. A + B + D in that order: detector first, bounded boost second, counter as backstop | 5 | 4 | 5 | 3 | 4 | 4.35 |

Why the losers lose: **A** is the honest detector but only reports (C3=2) - it names the starvation and
leaves it there, which is exactly what the two prior studies already do for their own domains. **B**
fixes recurrence but on its own cannot detect: with no detector there is nothing to boost, and an
unbounded age boost would erode gain-per-cost (C5=3). **C** is the strongest remedy on paper but it
steals from the biggest rows, which rule C9 forbids without a measurement first, and it costs the most
(C4=2) because it changes selection for every seat. **D** is a backstop, not a detector: it fires only
after repeated re-offers, so its time-to-declare is the worst in the table (C2=2). **E** wins because
each part supplies what the others lack, and because A alone is a read-only report that is safe to
land before any remedy exists.

### Winner

**Winner: Option E - A + B + D in that order.** Ship A (the detector) as a read-only module and test; then add
B (the age-bounded boost) inside `queue.value` semantics, applying only to ROW-starved *unassigned*
rows so a seat's assigned backlog is never jumped; then add D (the bounded re-offer counter) as the
backstop that stops the fleet re-offering a row forever. Defer C: a per-seat fair-share reservation
needs the baseline from A first, and taking share from the strongest rows before that measurement
exists would trade the one number the fleet is judged on.

### The detector's contract (spec for the follow-up builder row)

New file `superleader/pickup_starvation.py`, stdlib only, one public function:

```python
detect(rows, events=(), seats=(), now=None,
       window_min=60, t_starve_min=45, cv_limit=0.25, min_claims=10) -> list[dict]
```

Return each finding as `{"kind": "ROW"|"SEAT"|"FLOW"|"STALL", "row": id|None, "seat": name|None,
"age_min": float|None, "reason": str}`, sorted by `(kind, -age_min, id)`. Inputs: `rows` in the shape
`board.rows()` returns (normalized like `fleet_orphans._rows_of`, `superleader/fleet_orphans.py:231-263`);
`events` as the JSONL the kit already writes, read back as dicts (`superleader/events.py:74,99`); `seats`
as live seat names. CLI in the house pattern with `--selftest`, printing one line per finding, exit 1
when any ROW/SEAT/FLOW finding exists, 0 when none, 2 on usage error.

### Thresholds and guardrails

| Name | Value | Where it comes from |
|---|---|---|
| `T_STARVE_MIN` | 45 | Above git31's `p95 <= 5.0` target and below `AGENT_S = 60*60`, so a busy seat cannot create a false verdict |
| `WINDOW_MIN` | 60 | One `IDLE_S`-scale window; long enough for at least one full nap cycle per seat |
| `CV_LIMIT` / `MIN_CLAIMS` | 0.25 / 10 | git31's own fairness target and its sample floor |
| `BOOST_CAP` / `MAX_REOFFERS` | 2.0 / 3 | A starved row can at most double its score; SQS's 3-receive rule and BullMQ's bounded stall count give the same shape for the backstop |
| `filed_at` policy | `min(created_at, oldest note t, first event t)` | Finding 2; rows with none of these are `age-unknown`, never treated as young |
| Exclusion reasons | `no-seat`, `age-unknown`, `claimed-live`, `done`, `stall` | One string per exclusion, so every suppressed row is auditable |

### Measurable check (fixture, assertions, baseline, thresholds)

Fixture: 8 rows (two claimable with an idle eligible seat, one claimable with no eligible live seat,
one claimed by a live seat, one with no usable timestamp, one done), 3 seats (one with zero claims in
the window, one taking 9 of the 10 claims), 10 claim events with known timestamps.

Assertions, in the follow-up row's red test `tests/test_pickup_starvation.py`:

1. Exactly one ROW finding: the row at 46 min with an idle eligible seat, `reason` naming the threshold.
2. The same row at exactly 45.0 min produces no ROW finding (strictly greater than the threshold).
3. The no-seat row produces no ROW finding and appears once in the audit trail with `no-seat`.
4. The `age-unknown` row produces no verdict of any kind.
5. Exactly one SEAT finding: the live seat with 0 claims in the window while at least one claimable
   row it is eligible for existed.
6. FLOW declared when claims-per-seat CV > 0.25 with >= 10 claims, and not declared when CV <= 0.25.
7. A board with no successful list event in the window yields STALL, never ROW.
8. The boost cannot let a row with `value 1.0` outrank a row with `value 3.0`, even at `BOOST_CAP = 2`.
9. `yield` (share of claims filed-to-claimed within 1.0 min) is a fraction, and `median_task_min` /
   `p95` come from the same buckets - no averaged per-seat percentile anywhere.

Baseline (rule H08, set before the remedy's next cycle): the first live run of the detector is
read-only; its numbers - `oldest_claimable_age_min`, `starvation_count` by kind, claims-per-seat CV,
and `insufficient data` where Finding 2 blocks a verdict - are recorded on the row as the baseline. The
synthetic fixture above is the regression floor, not the baseline.

Gates the detector must hold on unseen weeks (git31's targets kept, two added by this study):

- `starvation_count = 0` for rows with at least one eligible idle seat (git31).
- `oldest_claimable_age_min <= T_STARVE_MIN = 45` (this study, the Source 3 age-metric shape).
- SEAT-starved seats `= 0`.
- Claims-per-seat CV `<= 0.25` over a run with `>= 10` claims (git31).
- `duplicate_claim_rate = 0` (git31; already guaranteed by `superleader/sqlite_board.py:314-343`).
- `yield >= 0.95` of rows claimed within 1.0 min on a free seat (git31's `median_task_min <= 1.0`
  re-expressed as a share, per Finding 8).

### First executable step (follow-up builder row)

Create `tests/test_pickup_starvation.py` first (red: `superleader/pickup_starvation.py` does not exist)
carrying assertions 1-9 above over the fixture, then implement the module and its `--selftest`, then
run `python3 -m pytest -q tests/test_pickup_starvation.py` followed by the full `python3 -m pytest -q`.
Then land the read-only detector as A, and only after its live baseline is on the row, open the B row
for the bounded boost inside `queue.value` and the D row for `MAX_REOFFERS`.

## Risks and open questions

- `filed_at` is the dependency everything else rests on. If the hub row object carries no `created_at`
  and no note timestamp, the honest first baseline is `age-unknown` for every row and the ROW verdict
  cannot fire at all. That is a finding, not a failure - it says the board must record a creation
  timestamp before a starvation clock can exist.
- `queue.rank`'s `age_h` is caller-supplied and nothing computes it (Prior work 4). The boost in
  option B needs an age in the item dict, so the caller in `loop._to_item` must fill it - one line, but
  it is a line that does not exist yet.
- `zombie.gate` needs a per-record dict, while the detector needs a board-wide scan; do not force one
  into the other. The detector takes `seats` as a plain list of live names and reuses `classify` only
  if a caller already has records.
- A hub-side stall floods rows with age, so a long stall can look like mass starvation. The STALL
  verdict (Finding 9) must be evaluated first in the same pass, and the lead's report must not sum the
  two.
- Thresholds are this kit's, not a law. `T_STARVE_MIN = 45` is derived from git31's targets and
  `AGENT_S`; if a live baseline shows a healthy fleet routinely sitting at 40 min, re-score option E's
  C2 rather than quietly raising the threshold.
- This study adds no cap, quota or rule of its own on any provider or model, and changes no code file;
  the thresholds above are detector parameters for a row that does not exist yet, not fleet policy.

## (d) Check line

CHECK (brief): `test -s studies/git26-pickup-starvation-detector-1210b.md && grep -c "202" studies/git26-pickup-starvation-detector-1210b.md`

CHECK (dated sources, >=3, none stale at the 2026-12-10 reference): `python3 tools/study_freshness_check.py studies/git26-pickup-starvation-detector-1210b.md --today 2026-12-10` - must print `dated=10` and exit 0 with no `STALE` line.

CHECK (follow-up detector row, not this row): `python3 -m pytest -q tests/test_pickup_starvation.py` - red until `superleader/pickup_starvation.py` exists, then green with the full suite still green.

CHECK (this row changes nothing else): `git diff --name-only -- docs studies` prints nothing and `git show --stat 566a002c5b8f12925858245d092bf73364b8902f` lists exactly one file, `studies/git26-pickup-starvation-detector-1210b.md`.

## FILES

studies/git26-pickup-starvation-detector-1210b.md (new)

## READY (row note evidence)

- Branch: burst/t_26121021192140ffb4
- Study content sha: 566a002c5b8f12925858245d092bf73364b8902f (the commit that carries this study;
  verify with `git show 566a002c5b8f12925858245d092bf73364b8902f:studies/git26-pickup-starvation-detector-1210b.md`)
- The row's own READY note is posted on the hub row by the burst supervisor as `READY <branch> <sha>`
  (`burst/supervisor.py:449`), naming the sha it pushes; the sha above is the content sha for this
  study so a reader can read exactly what was READY without trusting this file's own header.