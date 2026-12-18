# SL-RESEARCH r2 Q7 LEASES: keeping a worker's claim alive while it works, never re-assigning running work

Research cutoff: 2026-12-18. Every primary source below was published or substantively updated from 2026-10-18 through 2026-12-18, inclusive. Every URL was opened and its visible date checked; measurements are verbatim source reports, not independently rerun benchmarks.

## Current baseline and remaining gap

LEASE-BY-WORK has already landed an activity keeper: recent holder notes, branch commits, ROW-STATE records, live processes naming the row, and tool calls naming the row can renew a claim before expiry. Its focused suite had 17 passing tests at the inspected engine base. This note therefore does not propose building that keeper again.

The observed failure is narrower. Active read-only audit work was re-offered while its sub-agents were still running, and the former holder's later notes were still accepted after another holder claimed the row. Re-offer writers are multiple, while renewal and result transitions have no mechanically checked claim generation. The remaining design problem is thus stale-owner fencing, plus not treating an unreadable activity store as proof that work stopped.

## Sources

### 1. Airflow — bounded work batches leave time for the heartbeat

- **URL:** https://github.com/apache/airflow/pull/78902
- **Date:** 2026-12-17 (merged; the pull request page also shows the initial description on 2026-12-13).
- **Mechanism:** The triggerer supervisor previously drained its whole event queue before returning to the loop that services its heartbeat, so a burst could make a healthy worker look absent.
  The merged change bounds event and failed-trigger batches, leaves the remainder queued, services heartbeats and sockets between normal batches, and services heartbeats between bounded shutdown drains.
- **Measured:** “During large event bursts (approximately 2,000 events), this can block heartbeat execution for 47–106 seconds, potentially allowing another triggerer to take over.” The change “Limits processing to a maximum of 50 events per invocation” and “Introduces a cooperative processing time budget of 0.5 seconds using time.monotonic().” These are source-reported observations and configuration bounds, not a throughput benchmark.
- **LEASE-BY-WORK:** For t_261218012305d51fe3, run renewal between bounded keeper batches rather than after an unbounded board scan; activity renewal prevents false takeover, but a current claim epoch is still required after a real takeover.

### 2. BullMQ — renew each job's own lock and require confirmation

- **URL:** https://github.com/taskforcesh/bullmq/pull/5041
- **Date:** 2026-10-30 (opened and merged; the page shows both events with the year).
- **Mechanism:** The Elixir lock-extension path supplied a queue key without its trailing separator, while the server script constructed per-job lock keys by appending the job identifier, so renewal addressed the wrong keys and reported failure.
  The fix supplies the correct prefix, extends only locks whose tokens match, returns per-job failures, and removes successfully renewed jobs from the stalled set instead of assuming that a batch request renewed every lock.
- **Measured:** The author reports “606 tests, 0 failures” for the full integration run and, for the repaired script, “two locks extended, stalled set emptied.” The regression uses an initial 1,000 millisecond TTL and requests a 30,000 millisecond extension, asserting only that the resulting TTL exceeds 1,000 milliseconds.
- **LEASE-BY-WORK:** For t_261218012305d51fe3, renewal must be a server-confirmed compare against row, holder, and current claim epoch; a requested renewal or a partially successful batch is not evidence that the claim remains owned.

### 3. Hatchet — pause reassignment when heartbeat persistence is unhealthy

- **URL:** https://github.com/hatchet-dev/hatchet/pull/5632
- **Date:** 2026-11-25 (merged into the main branch; the merge entry shows the full year).
- **Mechanism:** A database outage can delay heartbeat writes while workers continue running, so a reassignment poll can mistake missing records for dead workers and start duplicate attempts.
  The fix uses dispatcher heartbeats through the same database pool as a canary and permits reassignment only with a recent heartbeat and an unbroken healthy interval; otherwise it skips both stale-worker and never-acknowledged reassignment and increments a paused-reassignment counter.
- **Measured:** “We saw the poll win by under a second after a failover.” The same report cautions “Not yet exercised against a real failover.” The mechanism requires a dispatcher heartbeat within 15 seconds and a continuous healthy run of at least 60 seconds; those are configuration values, not outcome measurements.
- **LEASE-BY-WORK:** For t_261218012305d51fe3, an unreadable hub or activity store must pause re-offer rather than fail soft into “no recent work”; require a healthy read/write probe before resuming and still fence completion because duplicate execution remains possible.

### 4. BullMQ — missing or mismatched lock tokens fail explicitly

- **URL:** https://github.com/taskforcesh/bullmq/pull/5215
- **Date:** 2026-11-24 (opened and merged; public metadata also records a later update on 2026-12-02).
- **Mechanism:** The PostgreSQL active-to-wait transition previously skipped the move when the caller did not own the job lock yet still returned the rate-limiter window, leaving the caller unable to distinguish success from rejection.
  New distinct return codes identify a missing lock and a token mismatch, and the language adapters turn them into explicit missing-lock or lock-mismatch errors rather than silently continuing.
- **Measured:** “Full PostgreSQL suite: 184 passed.” The report adds “Three new tests” for the right token, lock mismatch, and missing lock, and states “The two rejection tests fail without the migration.” These are author-reported test results, not latency or conflict-rate measurements.
- **LEASE-BY-WORK:** For t_261218012305d51fe3, every re-offer, reset, and result transition must fail visibly on a missing or mismatched claim epoch; a stale writer must not receive a success-shaped response after changing nothing.

### 5. Temporal — write fencing does not make cached reads current

- **URL:** https://github.com/temporalio/temporal/issues/13833
- **Date:** 2026-12-12 (opened; the issue also shows substantive activity on 2026-12-13 and 2026-12-17).
- **Mechanism:** A new shard owner persists an increased range identifier conditional on the previous value, so the old owner's next write hits the range fence and is rejected.
  The open bug report shows that a paused or idle former owner may perform no write, never discover the lost lease, and later reuse its old context and cached workflow state for a stale read; it is evidence of the failure mode, not a shipped fix.
- **Measured:** The reproduction “reproduces the problem deterministically (5 of 5 runs on main with SQLite)”; its assertion reports “expected: 2 (COMPLETED)” versus “actual  : 1 (RUNNING)”.
- **LEASE-BY-WORK:** For t_261218012305d51fe3, revalidate the current claim epoch before reusing cached ROW-STATE or resuming a paused branch as well as before writes; a write-only fence leaves stale read/resume decisions alive.

### 6. Kafka — losing the lease must erase the usable generation

- **URL:** https://github.com/apache/kafka/pull/24692
- **Date:** 2026-12-17 (merged; the initial pull-request description is dated 2026-12-15).
- **Mechanism:** After fencing, poll-timer expiry, or fatal departure, an empty member epoch signals that ownership is already lost, but group metadata previously retained the old positive generation.
  The fix maps the empty epoch to the unknown generation, so closing the old member selects lost-partition or lost-task callbacks instead of orderly revocation callbacks that imply it still owns the work.
- **Measured:** The page reports “13 checks passed”; it gives no separate numeric per-test or benchmark result. The added tests cover generation reset and the lost-partition/lost-task callback paths.
- **LEASE-BY-WORK:** For t_261218012305d51fe3, lease loss must immediately clear the old holder's usable claim epoch, making its later shutdown or completion path abort/reconcile rather than gracefully finalize work under its last valid ownership.

### 7. DynamoDB Lock Client — takeover and release are conditional on a version

- **URL:** https://github.com/awslabs/amazon-dynamodb-lock-client/pull/135
- **Date:** 2026-12-16 (opened and merged; the page shows both events with the year).
- **Mechanism:** At the inspected merge revision, a contender treats a lock as expired only after its record version remains unchanged for the lease duration, and expired-lock takeover is a conditional write against the previously observed version.
  Release requires both the expected record version and owner, so a changed record rejects the old owner's terminal write; this pull request modernizes CI and repairs a flaky test rather than introducing that locking algorithm.
- **Measured:** “The stubbed lease is 1 ms, so once the record version stops changing the client treats the lock as expired and takes it.” “With the default 1000 ms refresh period the wait budget is 1000 ms plus the 1 ms lease.” The post-read check “throws only when more than 1001 ms have passed on the millisecond clock since the call started.”
- **LEASE-BY-WORK:** For t_261218012305d51fe3, takeover must compare-and-swap the previously observed expired claim, and renewal, checkpoint, completion, and release should carry row, owner, and current epoch so an old holder cannot overwrite a newer one.

### 8. Celery — requeue before execution, never blindly after side effects

- **URL:** https://github.com/celery/celery/pull/11014
- **Date:** 2026-11-28 (merged; the initial pull-request description is dated 2026-11-04).
- **Mechanism:** When a late-acknowledged task cannot record that it started, the worker retries retryable state-store failures for a bounded period and then rejects with requeue before running the task body.
  Failures after the body has run are not blindly requeued, because repeating the body can duplicate external effects; those stores receive bounded retries instead, with documented long-outage and time-limit limitations.
- **Measured:** The rejected post-execution experiment says “With the backend down for 15 seconds, the 10 tasks ran 1509 times: each run's store failed, the message was requeued, and the task ran again immediately.” The accepted pre-execution design's table reports “10, each exactly once” after an 8-second backend restart; the final check says “with a real Redis backend down for 15 s, all 10 tasks ran once, 0.5 s after it came back.”
- **LEASE-BY-WORK:** For t_261218012305d51fe3, distinguish unstarted work that is safe to re-offer from an uncertain in-flight result that needs bounded reconcile; availability retry is not proof of current ownership or exactly-once side effects.

### 9. Celery — interrupted work must not become a success acknowledgement

- **URL:** https://github.com/celery/celery/pull/11134
- **Date:** 2026-11-28 (merged; the initial pull-request description is dated 2026-11-19).
- **Mechanism:** On cold shutdown, killing a late-acknowledged task under gevent previously returned a success-shaped result, causing the request layer to acknowledge work that had actually been interrupted.
  The fix reports termination through the failure path and returns without acknowledgement or rejection for the cancelled request, leaving the broker message unacknowledged for redelivery; the same correction covers eventlet.
- **Measured:** The focused test command reports “229 passed”; a later coverage report says “Coverage for the patch is now 100%” for both changed concurrency implementations. The before/after reproduction changed from one acknowledgement call to zero, and the report explicitly leaves a small pre-existing startup callback window unchanged.
- **LEASE-BY-WORK:** For t_261218012305d51fe3, never synthesize completion from a stopped holder or a lost process: reconcile its last durable checkpoint, require the current epoch for any result write, and leave uncertain work unacknowledged rather than recording success.

## Take first

Build a hub-issued monotonic **claim epoch** on every claim and takeover; renewal, re-offer/reset, holder notes, completion, and landing must all compare-and-swap the current epoch.
Keep the landed activity keeper as the liveness input, attach that epoch to ROW-STATE and live runs, revalidate it before cached reads or resumed work, pause re-offer when activity reads fail, and reject a stale epoch instead of accepting a late note or success.
Route every current re-offer/result writer through this guarded hub API and require future writers to use it; measure false re-offers, stale-write rejections, renewal latency, and resumed-work duplicates.
