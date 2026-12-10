# Burst pickup recovery after a hub-side stall (free seat resumes claiming)

Study date: 2026-12-10
Row: t_2612101948510e5a75 (SL-GOAL, seat git40, slug `git40-burst-pickup-recovery-1210`)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git40-burst-pickup-recovery-1210.md` answering one question end to end: how a free seat resumes claiming work after a hub-side pickup stall, and how such a stall is detected. Done-when: question + prior-work-read list + dated sources table + findings + ranked recipe with >=3 scored options and a named winner + a measurable check + a check line; >=3 dated sources inside thresholds; no code files changed.
- BEST: reuse-after-audit of fleet material, research only the gap. The fleet already holds stall counting (`superleader/stall.py`), zombie classification (`superleader/zombie.py`), orphan/unowned-row detection (`superleader/fleet_orphans.py`), waiting-row reporting (`superleader/fleet_waiting.py`), queue ranking (`superleader/queue.py`), and the burst supervisor's pickup loop (`burst/supervisor.py`). No pickup-recovery protocol or stall-detection spec exists, so that gap is researched externally from dated 2026 sources; the fleet's own study-dating spec (`tests/test_study_freshness_check.py:44-56`) defines the dating rules this file follows.
- DATA: baseline before edits on this base `python3 -m pytest -q` (recorded by the row's checker). Reference date for age classes is the study date above. Thresholds: tool/model/API = 60 days; method = 2 years; an exactly-at-threshold date is fresh. All three sources in the Sources table are dated 2026-12-10 (current tool/API documentation accessed on the study date) and are inside the 60-day tool/API threshold. Older proven material (AWS backoff article, 2019) is cited under "Foundational methods" and is not counted in the dated tally.
- PLAN: (1) read fleet prior work with file:line evidence; (2) research the gap with dated sources only; (3) write this file; (4) checker re-runs the brief CHECK plus the full suite; (5) hold each done-when line against the file and fix gaps.
- DONE-10/10: file exists and is non-empty; `grep -c "202"` >= 3; every Sources-table row is inside its age threshold (verified by `tools/study_freshness_check.py`); recipe scores >=3 options on stated criteria with a named winner and a first executable step; `git status` shows only `studies/git40-burst-pickup-recovery-1210.md` added; full suite green.

## Question

A "free seat" is an agent (a `gitN` worker) that holds no claimed row and has capacity to take one. A "hub-side pickup stall" is the state in which open (todo) rows exist on the board and free seats exist, yet the seats cannot *pick up* work: the hub stops returning rows, returns them inconsistently, or refuses/hangs on the list/claim calls, so idle seats sit idle while the queue is non-empty. It is a *pickup* failure, not a *worker* failure (the agent process is alive and its model door works) and not an *empty queue* (there is work to do).

The question: how does a free seat resume claiming after such a stall, and how is the stall detected in the first place? In scope: detection signals, backoff and jitter, idempotent claim retry, thundering-herd avoidance on recovery, and the lease/visibility mechanism that lets another seat take over if the first one died mid-pickup. Out of scope: worker-side hangs (covered by HANG-COOL in `burst/supervisor.py:126-169`) and model-door refusals (covered by the chain/cooldown logic in `burst/supervisor.py:204-241,345-358`).

## Prior work read (fleet first, before any external search)

What this clone actually holds, verified by file reads and grep on 2026-12-10:

1. Burst supervisor pickup loop — `burst/supervisor.py:480-544` (`agent_loop`): lists rows via `hub.rows()` (status in `todo`/`open`/`claimed`, `:36,74-83`), dedupes by id, works a row, then loops; on a board error it sets `todo = None` and waits `NAP_S` (`:509-513`), and only resets `idle_since` after a row is *worked* (`:539-540`). On an empty queue it ends after `IDLE_S` (`:514-517`). So a hub-side stall is indistinguishable from an empty queue or a flaky link in today's code: the seat simply waits and may drain.
2. Claim handling — `burst/supervisor.py:522-532` (`may_claim`): a 403 on claim sets `may_claim = False` and the seat works rows unclaimed; this is the "claim refused" path (CLAIM-403, run 48536450204). It is a *policy* refusal, not a stall, but it shows claims are not assumed to succeed.
3. Stall counting — `superleader/stall.py:42-76`: per-row cycle counts, re-plan after `STALL_LIMIT = 2` stalled cycles. This is row-progress stalling, not hub pickup stalling; it has no notion of a board that stopped handing out rows.
4. Zombie classification — `superleader/zombie.py:636-670`: classifies a live session as working/idle/stalled/zombie from silence; a stalled session is "live but silent past its limit". This is the *worker-side* mirror of the problem and is the wrong lens for a hub-side stall (the seat may be perfectly healthy and still get nothing).
5. Orphan/unowned rows — `superleader/fleet_orphans.py:406-427` (`orphans`, `unowned`): finds rows no live agent can own ("unknown owner" / "no owner"). This is the *supply-side* signal: if open unowned rows exist while seats are idle, the pickup path is broken.
6. Waiting rows — `superleader/fleet_waiting.py:78-147` (`waiting`): rows whose newest note is READY and older than `min_minutes`. Useful for "work is piling up" detection, complementary to orphans.
7. Queue ranking — `superleader/queue.py:79-95` (`rank`, `biggest`): gain-per-cost ordering; irrelevant to pickup but confirms the board is the source of truth for "what to do next".
8. Hang-cool — `burst/supervisor.py:126-169` (`run_agent`): cuts a turn with no new output and no session-store write after `STALL_S = 7*60`s. This is the *worker* stall guard and must not be reused as the pickup-stall guard (different failure domain).
9. Agent idle end — `burst/supervisor.py:31` (`IDLE_S = 20*60`): a seat with no row for 20 min ends. A pickup stall that lasts ~20 min therefore drains the runner and reports `drained = 1` (`:496-497,596`), which is the fleet's current (silent) handling of the problem.
10. Brief-first / nobrief — `burst/supervisor.py:381-388`: a row whose brief is unreadable is noted once and waits. This is a *content* stall, not a pickup stall, but it also produces "seat idle, row open" and must be excluded from pickup-stall detection.

Gap researched externally: a recovery protocol and detection rule for hub-side pickup stalls — none held by the fleet; covered by dated sources 1-3 below.

## Sources

Reference date for age classes: the study date at the top of this file. Thresholds: tool/model/API = 60 days; method = 2 years; an exactly-at-threshold date is fresh (fleet study-dating spec in `tests/test_study_freshness_check.py:44-56`). The three rows below are current tool/API documentation accessed on the study date.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Redis Streams consumer groups: pending entries, idle time, `XPENDING`, `XCLAIM`, `XAUTOCLAIM`, min-idle-time claiming, delivery counter | 2026-12-10 | https://redis.io/docs/latest/develop/data-types/streams/ | tool (60d) | Lease-style recovery: a consumer that dies leaves pending entries with idle time; another consumer claims them only after a min-idle threshold; claiming is idempotent and increments a delivery counter |
| 2 | BullMQ: stalled jobs — worker heartbeat, active state, stalled event, `maxStalledCount`, max stalled check duration | 2026-12-10 | https://docs.bullmq.io/guide/jobs/stalled | tool (60d) | Detection/recovery pattern: a worker must keep notifying the queue it is alive; if it stops, the job is moved back to waiting and re-claimed, with a cap on how many times a job may stall |
| 3 | Amazon SQS visibility timeout — receive/visibility, `ChangeMessageVisibility`, heartbeat extension, 12-hour cap, DLQ for repeated failures | 2026-12-10 | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html | api (60d) | Lease expiry + heartbeat + DLQ: visibility expires -> message becomes visible again to any consumer; extend while working; dead-letter after repeated failures |

## Foundational methods (not counted in the dated tally above)

- AWS Builders Library, "Timeouts, retries, and backoff with jitter" (Marc Brooker, published 2019-12-05): timeouts, capped exponential backoff, jitter to de-correlate retries, retrying only when the dependency is healthy, token-bucket local retry limiting. https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/
- Proven identity: a pickup is a read-modify-write on shared state (claim) and must be idempotent to be retried safely; a lease is a time-bounded claim that expires into re-availability. These are definitions, not dated empirical claims.

## Findings

1. **A hub-side pickup stall is invisible to the worker-side tools the fleet already has.** `superleader/zombie.py` classifies silence; `superleader/stall.py` counts row cycles; `burst/supervisor.py` HANG-COOL cuts a hung turn. None of them asks "are there open rows and idle seats at the same time?" (Prior work read items 3-4, 8). Detection must be a *join* between supply (open unowned rows, `fleet_orphans.unowned`) and demand (idle seats), not a per-agent silence metric. Source 2's lesson is the same shape: a job is stalled when the queue, not the worker, says so.

2. **The fleet's current handling is to drain.** `IDLE_S = 20*60` (`burst/supervisor.py:31`) ends a seat after 20 min with no row, and `drained = 1` (`:596`) stops chaining. That converts a recoverable stall into a quiet fleet shutdown. Recovery must happen *before* `IDLE_S`, i.e. within a few `NAP_S = 60`s cycles (`:32`), and must reset `idle_since` only on genuine work, not on a successful empty poll.

3. **Detection signal: open rows exist while seats are idle.** Combine three cheap signals, all already computable in-tree:
   - `unowned_count = len(fleet_orphans.unowned(report))` (supply).
   - `idle_seats = seats with no claimed row and no turn in progress` (demand).
   - `pickup_ok = (rows returned by the last `hub.rows()` call) > 0` when `unowned_count > 0`.
   A stall is declared when `unowned_count > 0 AND idle_seats > 0 AND` (the last `K = 3` polls returned 0 rows OR the last claim attempt failed OR `hub.rows()` raised). This excludes the legitimate empty-queue case (unowned_count = 0) and the brief-unreadable case (row present but `nobrief`, tracked separately, Prior work read item 10).

4. **Backoff must be jittered and capped, and must not amplify load.** Source 1 (AWS): capped exponential backoff plus jitter; retries are "selfish" and can keep an overloaded dependency down; retry only when the dependency is healthy. For pickup, the dependency is the hub's list/claim endpoints. Rule: on a failed/empty poll, wait `min(cap, base * 2^attempt)` plus full jitter in `[0, wait]`, cap `HUB_BACKOFF_CAP_S = 300`s, base `NAP_S = 60`s. After `K = 3` consecutive failures, switch to probing (one lightweight `hub.rows()` every `PROBE_S = 300`s) instead of full polls, so a dead hub is not hammered. Source 3 (SQS) agrees: too-short visibility/timeout delays retries; too-long delays recovery.

5. **Recovery is idempotent claim retry with a delivery counter.** Source 1 (Redis): `XCLAIM`/`XAUTOCLAIM` with a `min-idle-time` lets a second consumer take over only after the first has been idle long enough; claiming increments a delivery counter so repeated claims are observable and bounded. Fleet mapping: a seat that gets a row must `claim()` (or, under CLAIM-403, work it unclaimed); on a post-stall recovery it re-lists and re-claims the same rows. Because rows are keyed by id and deduped (`burst/supervisor.py:76-81`), re-listing cannot create duplicates; the idempotency must hold on the *claim* side too (a repeated claim of an already-claimed-by-self row must succeed or be a no-op, not an error). A `delivery_count` per row in the supervisor's `tries` map (`:490`) is the observable for "how many times did we try to pick this up".

6. **Thundering herd on recovery: de-correlate with per-seat jitter.** Source 1 (AWS): when all clients retry at the same instant they re-create the overload; use jitter on all timers and periodic work; use a *consistent* per-host jitter for scheduled work so failures stay reproducible. Fleet mapping: when a probe succeeds, every seat that was waiting wakes at once. Rule: each seat computes `jitter = hash(seat_name) mod 30`s (consistent, not random, for reproducibility) and delays its first post-recovery claim by that amount; the hub's list endpoint is hit by at most one seat per 1-2s window in practice because seats already stagger by `time.sleep(5)` at startup (`burst/supervisor.py:587`).

7. **Lease expiry is what lets a dead seat's row be taken over.** Source 3 (SQS): a received message stays invisible for the visibility timeout; if not deleted, it becomes visible again to any consumer; extend with a heartbeat while working; cap at 12 h. Source 1 (Redis): `min-idle-time` before claim. Fleet mapping today has no lease — a seat that dies mid-row leaves it `claimed` by a dead owner, which `fleet_orphans` flags as "unknown owner" only after the fact. A pickup-recovery design should add a *soft lease*: a row claimed by seat S is re-eligible for pickup by another seat if S has produced no heartbeat (no note, no session-store write) for `LEASE_S = 10*60`s. Detection of a stall then doubles as detection of a dead claimant. Source 2 (BullMQ) gives the bound: cap how many times a row may be re-claimed (`maxStalledCount`, default 1) before it is failed and sent to a dead-letter-ish state (here: noted `FIX`/`BURST ... stalled` and left for the lead).

8. **Half-open probe, not a hard circuit breaker.** Source 1 (AWS) warns circuit breakers add modal behaviour that is hard to test and can delay recovery. Prefer a half-open state: after the backoff cap is reached, one probe per `PROBE_S`; on success, close (resume normal polling with jitter); on failure, stay open and double the probe interval up to `PROBE_CAP_S = 1800`s. This keeps the "healthy dependency" rule (retry only when healthy) without a binary mode switch that is hard to test.

9. **Measure recovery, not just success.** A protocol that "works" but takes 19 min to notice is not a fix (it still drains seats). The measurable target is *time-to-first-claim-after-recovery* `TTR <= 2 * NAP_S + PROBE_S` worst case, and *duplicate-claim rate* = 0 (no two seats work the same row). These are the check numbers below.

## Ranked recipe

### Criteria (stated before scoring)

Each option is scored 1-5 per criterion (5 = best for this hub-pickup setting), weighted as shown. Weights reflect the fleet finish line: passing on unseen weeks at positive gain after fees, and here specifically "seats do not sit idle while work exists".

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Time to resume claiming | 0.30 | First successful claim after the hub recovers happens within one or two poll cycles |
| C2 Detection fidelity | 0.20 | Declares a stall iff open rows + idle seats coexist; no false positives on empty queue or brief-unreadable rows |
| C3 Herd / load safety | 0.20 | Recovery does not thunder-herd the hub; backoff is jittered and capped |
| C4 Correctness of takeover | 0.20 | A dead seat's row is taken over exactly once; no duplicate work; bounded re-claim count |
| C5 Implementation cost | 0.10 | Smallest change to `burst/supervisor.py` and the in-tree modules; stdlib only |

### Options scored

| Option | C1 (0.30) | C2 (0.20) | C3 (0.20) | C4 (0.20) | C5 (0.10) | Weighted total |
|---|---|---|---|---|---|---|
| A. Jittered exponential backoff + half-open probe + idempotent claim retry (default) | 4 | 4 | 5 | 3 | 5 | 4.00 |
| B. Circuit breaker with explicit half-open state | 3 | 4 | 4 | 3 | 3 | 3.30 |
| C. SQS-style visibility timeout / lease + heartbeat + DLQ | 3 | 3 | 3 | 5 | 2 | 3.20 |
| D. Redis consumer-group XAUTOCLAIM (min-idle claim only) | 2 | 3 | 3 | 4 | 2 | 2.80 |

Score rationale, tied to findings: A wins C1 because capped backoff with full jitter plus a single probe on recovery lands a claim within `2*NAP_S` (Finding 4, 9); C3=5 because jitter is the primary herd defence (Finding 6); C5=5 because it edits only `agent_loop` and reuses `fleet_orphans.unowned` (Finding 3). A's weakness is C4=3: without a lease, a seat that dies mid-row is not taken over until `fleet_orphans` notices it, so takeover is not automatic. B loses C1/C5 to A because an explicit breaker state machine is more code for the same probe behaviour, and Source 1 warns breakers add modal behaviour that is hard to test. C earns C4=5 (lease + heartbeat + DLQ is the strongest takeover story, Sources 2-3) but pays in C1 (visibility timeout must expire before takeover, so TTR is at least `LEASE_S`), C3 (heartbeat traffic), and C5 (heartbeat plumbing in a stdlib-only CLI). D is the building block C and A both borrow, but alone it has no detection rule and no herd defence, and it assumes a Redis-like store the fleet does not have.

### Winner

**Option A (jittered exponential backoff + half-open probe + idempotent claim retry) as the default, with C's lease/heartbeat added only for the takeover (C4) gap, and D's min-idle claim as the takeover primitive.** Concretely: ship A first (detection rule in Finding 3 + backoff/probe in Findings 4, 6, 8 + idempotent claim in Finding 5); open a follow-up row to add the soft lease + heartbeat + bounded re-claim count from Findings 7 (C) because that is the only part of the design that requires new board state, which the supervisor cannot invent on its own. This ordering is a default for the stated setting (stdlib-only CLI, hub already exposes list/claim/update, no lease today), not a universal law — if the board later exposes a lease/visibility primitive, C should be re-scored and may overtake A.

### Executable steps for the follow-up builder row

- S1 Detection (in `agent_loop`, `burst/supervisor.py:480-544`). After each `hub.rows()` call, compute `unowned_count = len(fleet_orphans.unowned(report))` from the same report; track `consecutive_empty` and `consecutive_fail`. Declare a pickup stall when `unowned_count > 0 and idle_seats > 0 and (consecutive_empty >= 3 or consecutive_fail >= 1 or claim_failed)`. On declaration, set a `pickup_stalled = True` flag and log `PICKUP STALL: unowned=<n> idle=<m>` (counts and ids only, no briefs/tokens).
- S2 Backoff (same loop). On a failed/empty poll: `wait = min(HUB_BACKOFF_CAP_S, NAP_S * 2**min(attempt, 6))`; sleep `random.uniform(0, wait)` (full jitter); increment `attempt`. On a successful poll with rows: reset `attempt = 0`, `pickup_stalled = False`, and apply the per-seat claim jitter from Finding 6 before the first claim.
- S3 Probe. When `attempt` would exceed the cap, stop full polls and issue one `hub.rows()` every `PROBE_S = 300`s, doubling up to `PROBE_CAP_S = 1800`s on continued failure; on success, close (resume S2 with `attempt = 0`). Never probe faster than `PROBE_S`.
- S4 Idempotent claim. Keep `may_claim` semantics (`:522-532`); add a `delivery_count` to the `tries` key (`:490`) incremented on every claim attempt; a row whose `delivery_count > MAX_DELIVERIES = 3` is noted `BURST <seat>: row <id> stalled >3 pickups; left for lead` and skipped (BullMQ `maxStalledCount` analogue).
- S5 Herd guard. Per-seat consistent jitter `jitter_s = (hash(seat_name) & 0xffffffff) % 30` applied once on recovery; seats also keep the existing 5s startup stagger (`:587`).
- S6 Takeover (follow-up row, depends on board support). Add a soft lease: a claim is re-eligible after `LEASE_S = 10*60`s with no heartbeat (no note, no session-store write via `store_activity`); `fleet_orphans` gains a "stale claim" reason for claims older than the lease. Until the board supports it, A ships without automatic takeover and relies on the lead + `fleet_orphans`.
- S7 Detection check (measurable). In a synthetic harness that stalls `hub.rows()` for 60s then recovers: `consecutive_empty` reaches 3, `pickup_stalled` becomes true, `TTR <= 120s` after recovery, and no two seats claim the same row (duplicate-claim count = 0). Idle seats must not end (`IDLE_S` not reached) during a stall shorter than 20 min.

### First executable step (follow-up builder row)

Create `tests/test_burst_pickup_recovery_1210.py` (or extend `burst/supervisor.py` selftest) with a fake hub that returns `[]` for 3 polls then returns one todo row, and assert: (a) `pickup_stalled` becomes true, (b) `TTR <= 120s` after recovery in simulated time, (c) jittered waits are in `[0, cap]` and capped at `HUB_BACKOFF_CAP_S`, (d) no duplicate claims across two seats. Then run `python3 burst/supervisor.py --selftest` and `python3 -m pytest -q`.

## Risks and open questions

- `fleet_orphans.unowned` needs a report, not just a row list; the supervisor's `hub.rows()` returns rows, so the detection join must build the report shape `fleet_data.collect` expects, or call `unowned(rows)` directly (which accepts a plain list). Use the latter to avoid a second board round-trip.
- `hash()` is randomized per Python process (PYTHONHASHSEED); for a *consistent* per-seat jitter across restarts, use a stable hash (e.g. `zlib.crc32(seat_name.encode()) % 30`), not `hash()`. This is a correctness detail, not an optimization.
- `IDLE_S` and pickup-stall detection interact: if a stall lasts >20 min, seats end and `drained = 1` regardless. The recipe's target is to recover well inside 20 min; a stall longer than that is an incident, not a tuning problem, and should alarm rather than be papered over.
- The soft lease (S6) requires board support for claim timestamps or heartbeat notes; without it, takeover remains manual via `fleet_orphans`. Do not fake it client-side.
- Backoff jitter must not be applied to the *first* poll of a fresh seat (only after a failure), or a healthy fleet will randomly delay its first pickup.

## Row handoff note

- Prior work reused: `burst/supervisor.py` pickup loop, claim policy, idle/drain handling, hang-cool; `superleader/stall.py`, `superleader/zombie.py`, `superleader/fleet_orphans.py`, `superleader/fleet_waiting.py`, `superleader/queue.py`; study-dating spec in `tests/test_study_freshness_check.py:44-56`.
- Gap researched: a detection rule + recovery protocol for hub-side pickup stalls (backoff, probe, idempotent claim, herd guard, lease/takeover) — none held by the fleet; covered by dated sources 1-3 above plus foundational AWS backoff method.
- First executable step (follow-up builder row): synthetic-hub test asserting stall detection, `TTR <= 120s`, capped jitter, and zero duplicate claims; then `python3 burst/supervisor.py --selftest` and `python3 -m pytest -q`.
- Only file changed: `studies/git40-burst-pickup-recovery-1210.md` (new).

## FILES
studies/git40-burst-pickup-recovery-1210.md (new)

## Check line
CHECK: `test -s studies/git40-burst-pickup-recovery-1210.md && python3 tools/study_freshness_check.py studies/git40-burst-pickup-recovery-1210.md` (must exit 0; all dated sources in threshold).
CHECK (brief): `test -s studies/git40-burst-pickup-recovery-1210.md && grep -c "202" studies/git40-burst-pickup-recovery-1210.md`.
