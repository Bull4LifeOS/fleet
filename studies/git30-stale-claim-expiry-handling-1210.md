# Handling expired claims safely: evidence-gated expiry, incumbent checks, fenced re-claim, bounded re-delivery

Study date: 2026-12-10
Row: t_261210204736b0d88f (SL-GOAL, seat git30, slug `git30-stale-claim-expiry-handling-1210`)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git30-stale-claim-expiry-handling-1210.md` answering one
  question end to end: how the fleet handles an expired board claim safely. Done-when:
  the question with scope; a prior-work-read list with file:line evidence; a dated
  Sources table (>=3 rows, each inside its age threshold); findings; a ranked recipe
  with >=3 scored options, a named winner and a first executable step; a measurable
  check; a check line. No code file is created, edited or deleted; the full pytest
  suite stays green.
- BEST: reuse-after-audit, then research only the gap. The fleet already computes a
  stale-claim set (`superleader/status.py:429-498`), classifies a dead session that
  still holds a claim (`superleader/zombie.py`), finds unowned/orphan rows
  (`superleader/fleet_orphans.py:406-427`), refuses a second holder at claim time
  (`superleader/sqlite_board.py:314-348`), and documents a heartbeat handoff protocol
  (`study/worker.py:22`). What is missing is the handling itself: no release, no
  expiry predicate with an incumbent check, no fence on the note/update path, no
  bounded re-delivery count. The recipe composes the in-tree primitives; only the
  missing predicate + release + counter are new work for a follow-up builder row.
- DATA: baseline before edits on this base `python3 -m pytest -q` (recorded by this
  row's checker sub-agent and pasted in the check section). Reference date for age
  classes is the study date above. Thresholds per the fleet study-dating spec
  (`tests/test_study_freshness_check.py:44-56`): tool/model/API = 60 days; method =
  2 years; exactly-at-threshold is fresh. All four tool/API sources below were read
  live on the study date (age 0 days); the three method sources carry their 2026
  submission dates, all inside the 2-year method threshold. In-tree numbers cited
  below are from file reads on this base on the study date.
- PLAN: (1) reader sweep of in-tree claim/stale/lease machinery with file:line
  evidence; (2) verify dated external sources by reading them live (no search-engine
  claims, no unverified citations); (3) write this file; (4) checker re-runs the
  brief CHECK, the freshness check and the full suite; (5) hold each done-when line
  against the file and fix gaps; (6) commit only this file.
- DONE-10/10: file exists and is non-empty; `grep -c "202"` >= 3; every Sources row
  inside its age threshold (`tools/study_freshness_check.py` exits 0); recipe scores
  >=3 options on stated criteria with a named winner and a first executable step;
  `git status --porcelain -- studies/ ... ` empty after commit (this file is the only
  change); full suite green; READY line carries branch and sha.

## Question

A **claim** is a board row held by one seat: status `claimed` with a holder name
(`claimed_by` / `assignee`), so no other seat may take it. An **expired claim** is a
claim whose authority should already have ended because the holder is dead or silent
past the fleet's stale-claim horizon, while the row is still marked claimed. Today
nothing ends it: the row sits claimed by a dead seat, other seats cannot take it, and
the work sits undone - the idle failure (exam class 7) in its purest form.

The question: **how does the fleet handle an expired claim safely?** Concretely: what
evidence ends a claim's authority, who may take the row next, what makes two holders
working one row impossible rather than unlikely, what stops a row bouncing between
successive expired holders forever, and what stops a slow-but-alive holder from losing
its row to a clock.

In scope: the claim lifecycle (claim -> expiry -> release -> re-claim -> park), the
holder liveness evidence, the fence that rejects a superseded holder's writes, the
bounded re-delivery counter, and the log that records each release. Out of scope:
worker-side hang cutting (HANG-COOL, `burst/supervisor.py:126-169`), hub-side pickup
stalls (the git40 sibling row), rows whose brief is unreadable (content stall,
`burst/supervisor.py:381-388`), and model-door routing. Taking over a row whose
holder is silent but live is in scope; stealing from a live holder is out of scope
and explicitly forbidden by the recipe.

## Prior work read (fleet first, before any external search)

Read on this base on 2026-12-10, with file:line evidence:

1. **Stale-claim reporting** - `superleader/status.py:429-498`: `report(rows, now,
   agents=(), stale_claim_min=60, ready_wait_min=30)` builds `stale_claims` from rows
   whose status normalizes to `claimed` (`:278-293`) and whose newest note is older
   than the threshold (`:470-484`, age via `:382-393` reading `_TIME_KEYS`
   `:22-23`). The render path `text()` only prints row id + age, capped at 12 lines
   (`:567-627`). Reporting, never acting.
2. **The de-facto lease length** - `status.py:440` (`stale_claim_min` default 60) and
   `zombie.py:45-49` (`DEFAULT_SILENCE_LIMIT_SECONDS = 3600.0`, comment: "the same
   horizon `superleader.status` uses for a stale claim"). The fleet already has a
   one-hour lease horizon in two modules; no module enforces it.
3. **Dead-session classification** - `superleader/zombie.py:635-698`: classifies
   working/idle/stalled/zombie from silence and heartbeat keys it reads if a caller
   supplies them (`:56,120,159-164`); it has no board access, so it names the zombie
   and cannot release its row.
4. **Orphan / unowned rows** - `superleader/fleet_orphans.py:347-427`: a claimed row
   whose owner is not on the roster is an "unknown owner" orphan; a row with no owner
   is "no owner". Roster-based and read-only: no age test, no release, no takeover.
5. **Stall counting** - `superleader/stall.py:14-76`: cycle counts with
   `STALL_LIMIT = 2`; no clock and no holder inspection, so it cannot expire a claim.
6. **The in-tree handoff protocol** - `study/worker.py:22`: "a slot whose heartbeat
   is silent or ending has its shards given to another", with worker-side heartbeat
   writes at `:319-345` (`BEAT_S = 300`, `:40`). The decision side (reading
   `HEARTBEAT.json`, re-pointing `shards`) is not in this repo - grep finds
   `HEARTBEAT` only at `:20,325`. The pattern exists; the board path has no analogue.
7. **The exclusive-claim fence** - `superleader/sqlite_board.py:314-348`: `claim` runs
   `BEGIN IMMEDIATE`, refuses a different holder with `BoardError(409, ...)` and makes
   an identical re-claim a no-op. This already makes two live claimants impossible at
   claim time - the strongest fence the fleet has - but nothing on the note/update
   path checks a superseded holder.
8. **Other claim writes** - `superleader/board.py:370-374` (POST claim),
   `superleader/github_board.py:593-603` (label claim), `superleader/agent_run.py:134`
   (claim is unconditional before a run; no release on failure),
   `burst/supervisor.py:92-93,522-532` (CLAIM-403 makes a seat work rows unclaimed).
9. **The prescriptive rules with no enforcement** - `burst/KIT_PREAMBLE.txt:37` (S06:
   a claim with no live session and no writes for hours is a zombie: release it and
   re-route the row by score) and
   `skills/superleader/references/fleet-health-doctor.md:15` ("release the claim,
   return the row to the board"), whose anti-pattern at `:54` is "reassigning a row
   without releasing the dead claim". No module implements either;
   `docs/next_rows/` holds only `README.md`.
10. **The two sibling studies that constrain the answer** -
    `studies/git31-queue-claim-latency-1210.md:190-223`: recovery must be note-driven,
    not time-driven, to avoid false releases, and "the kit never silently steals a
    claimed row"; `studies/git40-burst-pickup-recovery-1210.md:70,112`: "Fleet mapping
    today has no lease", a soft lease + heartbeat takeover is filed as a follow-up row.
11. **Nothing else** - repo-wide grep for `unclaim|release_row|steal|expire|fencing|
    keepalive|XAUTOCLAIM|min-idle|maxStalledCount|visibilit` finds no claim-expiry
    mechanism in any backend or lane; the only `--expire` in the tree is
    `git worktree prune --expire now` (`superleader/worktree_repair.py:7,378,458`),
    which is about worktrees, not rows.

Gap researched externally: a safe expiry protocol for a claimed row - the expiry
predicate, the incumbent check, the fence on writes, the bounded re-delivery counter,
and the recorded release. Covered by the dated sources below.

## Sources

Reference date for age classes: the study date at the top of this file. Thresholds
per the fleet study-dating spec: tool/model/API = 60 days, method = 2 years,
exactly-at-threshold is fresh. Tool/API rows below were read live on the study date.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Redis Streams consumer groups: `XPENDING`, `XCLAIM` min-idle-time, `XAUTOCLAIM` (6.2), delivery counter, `XNACK` (8.8) | 2026-12-10 | https://redis.io/docs/latest/develop/data-types/streams/ | tool (60d) | A claim may be taken over only after a min-idle-time; claiming resets the idle clock and increments the delivery counter so a second claimer fails; the delivery counter is the dead-letter trigger |
| 2 | BullMQ stalled jobs: worker heartbeat while a job is active, `maxStalledCount` (default 1), max stalled check duration 30s | 2026-12-10 | https://docs.bullmq.io/guide/jobs/stalled | tool (60d) | An active holder must keep notifying the queue; a job past the stall limit fails permanently; the check cadence bounds detection latency |
| 3 | Amazon SQS visibility timeout: expiry re-exposes the message to any consumer, `ChangeMessageVisibility` extension, `VisibilityTimeout=0` immediate release, 12-hour cap, DLQ | 2026-12-10 | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html | api (60d) | Clock-based expiry semantics, heartbeat extension while working, an explicit release-to-zero action, and a dead-letter bound |
| 4 | etcd leases: grant with minimum TTL (cluster chooses the actual TTL), keepalive, revoke deletes attached keys immediately, expiry deletes attached keys | 2026-12-10 | https://etcd.io/docs/v3.5/tutorials/how-to-create-lease/ | tool (60d) | A lease is a TTL on authority: keepalive while working, revoke for immediate release, expiry as the silent-death default |
| 5 | LeaseGuard: Incumbent-Preserving Admission Control for Privileged LLM Agents (arXiv:2609.24077) | 2026-09-21 | https://arxiv.org/abs/2609.24077 | method (2y) | Expiry-only reclamation can expose a healthy incumbent after a missed renewal; admission needs authenticated task ownership and expiry that reflects incumbent liveness |
| 6 | Claim Plane: Enforceable Change Intents and Dynamic Scope for Parallel Coding Agents (arXiv:2607.21909) | 2026-07-24 | https://arxiv.org/abs/2607.21909 | method (2y) | Pre-write admission for parallel coding agents: atomic admit, fail closed on ambiguous authority, leases plus monotonic fencing tokens bound to them |
| 7 | AI-Paging: Lease-Based Execution Anchoring for Network-Exposed AI-as-a-Service (arXiv:2602.15286v2) | 2026-02-17 | https://arxiv.org/abs/2602.15286 | method (2y) | Lease-gated steering (no lease, no execution) and make-before-break continuity; enforcement correctness evaluated under lease expiry |

## Foundational methods (not counted in the dated tally above)

- Proven identity, not an empirical claim: a claim is a time-bounded authority over
  one row; expiry converts that authority back into availability; a lease is the
  record of the bound. Anything else called a claim is an assignment.
- A write fence is a monotonic guard: a store that refuses writes from an older epoch
  makes "two holders" impossible to act on, not merely unlikely. The in-tree analogue
  is `sqlite_board.claim`'s 409 against a different holder (`:331-335`).
- AWS Builders Library, "Timeouts, retries, and backoff with jitter" (published
  2019-12-05): retry only when the dependency is healthy; jitter de-correlates
  retries. Carried from the sibling study `git40` on the same base (verified live
  there on 2026-12-10); the fleet heartbeat itself, not the claimant's clock, is the
  dependency being health-checked here.

## Findings

1. **An expired claim today has exactly one handler: a human reading text output.**
   `status.report()` computes the set (`status.py:470-484`), `status.text()` prints
   ids and ages with a 12-line cap (`:610-615,625-626`), and that is the whole path:
   `fleet_data.collect` copies `stale_claims` into the report and no caller acts on
   it. `zombie.classify` cannot touch a board; `fleet_orphans` is roster-based and
   read-only; `stall.py` has no clock. S06 and the fleet-health doctor say "release
   it"; no module does.

2. **The fleet already has a lease length; it just is not enforced.** One hour: 60
   minutes in `status.py:440`, 3600 seconds in `zombie.py:45-49`, with the comment
   saying they are the same horizon on purpose. The missing piece is not a new
   threshold - it is a predicate, a release action and a counter built on that
   existing horizon.

3. **The one in-tree takeover protocol is heartbeat-driven, and its decision-maker
   is absent.** `study/worker.py:22` hands a silent or ending slot's shards to another
   slot; the worker writes `HEARTBEAT.json` every `BEAT_S = 300`s (`:319-345`). Nothing
   in this repo reads it. So the fleet's proven handoff shape is: heartbeat while
   working, reassign after measured silence, decide from liveness evidence - not from
   the claimant's own status word.

4. **Every external system answers "expired claim" the same four ways, and none of
   them tears a row from a live holder on the first missed beat.** Redis: a takeover
   claim needs `min-idle-time` and *resets the idle clock and increments the delivery
   counter*, so a second claimer fails (source 1). BullMQ: an active job must keep
   heartbeating; a stall past `maxStalledCount` (default 1) fails permanently - stalls
   are meant to be rare (source 2). SQS: expiry re-exposes the message to *any*
   consumer only after the visibility timeout, `ChangeMessageVisibility` extends
   while working, `VisibilityTimeout=0` releases immediately, and a DLQ bounds repeated
   failures (source 3). etcd: the cluster chooses the actual TTL at or above the
   requested minimum, keepalive refreshes, revoke deletes attached keys at once - so
   release is explicit and expiry is the default only after silence (source 4).

5. **The 2026 agent-coordination literature adds the rule the queue docs miss:
   expiry alone is not safe.** LeaseGuard measures that expiry-only reclamation can
   still expose a healthy incumbent after a missed renewal, and supports
   incumbent-preserving admission only when effects are mediated, task ownership is
   authenticated, and lease expiry reflects incumbent liveness (source 5). Claim Plane
   binds leases to monotonic fencing tokens and fails closed on ambiguous authority
   (source 6). AI-Paging gates execution on the lease itself - no lease, no steering -
   and keeps continuity make-before-break (source 7). Read together: *check the
   incumbent's liveness immediately before ending a claim, fence the claim epoch, and
   make the expiry path the rare, bounded one.*

6. **Therefore "safe" is five properties, each with an in-tree anchor.** (E)vidence -
   the expiry decision reads live liveness (`zombie.classify` over a session-store
   read; H10, never felt or relayed). (I)ncumbent check - a release runs the liveness
   check again at release time, so a missed renewal with a live holder never releases.
   (F)ence - the claim carries an epoch; a superseded holder's note/update is refused
   (claim-time exclusivity exists at `sqlite_board.py:331-335`; the write path has no
   epoch check yet). (B)ounded - a per-row delivery counter, incremented on every
   expiry-release; past the bound the row parks with an operator-visible note instead
   of cycling forever. (L)ogged - a release is a note plus a status change naming the
   holder, the measured age, the evidence and the new epoch; the row returns to
   `open`, it is never stolen (this preserves `git31:218-223`).

7. **The expiry predicate must not fire on missing or future data.** A row with no
   timestamp is *unknown*, not expired - releasing it would invent evidence. A
   future-dated note is not expired either. `status.py` already resolves this
   correctly for reporting: `_dict_time` reads `_TIME_KEYS` in order (`:22-23,
   373-393`) and `_row_age_minutes` returns 0 on absence (`:502-512`). The new
   predicate reuses that path instead of a second timestamp reader.

8. **Two failure modes define the tests.** False expiry - a slow-but-alive holder
   loses its row - is prevented by the aligned 60-minute horizon, the claim heartbeat
   while working (etcd keepalive / SQS extension), and the incumbent re-check at
   release time. Livelock - a row bounces between successive expired holders forever -
   is prevented by the bounded counter parking the row for the lead. Both must be
   measured, not assumed (see the measurable check).

## Ranked recipe

### Criteria (stated before scoring)

Each option scores 1-5 (5 = best for this fleet), weighted as shown. The fleet finish
line is passing on unseen weeks at positive gain; here that means rows claimed by dead
seats become worked rows, never wrongly taken ones.

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Incumbent safety | 0.25 | A live holder can never lose its row to the expiry path |
| C2 Duplicate-work prevention | 0.20 | Two holders cannot both hold or both write |
| C3 Recovery time | 0.20 | Expired claim -> re-claimed by a live seat, fast |
| C4 Boundedness | 0.15 | A row cannot bounce between expired holders forever |
| C5 In-tree cost | 0.10 | Stdlib only; no new board field required to start |
| C6 Evidence / audit | 0.10 | Every release names live-read evidence and is logged |

### Options scored

| Option | C1 (0.25) | C2 (0.20) | C3 (0.20) | C4 (0.15) | C5 (0.10) | C6 (0.10) | Weighted total |
|---|---|---|---|---|---|---|---|
| A. Fenced heartbeat lease with incumbent-checked release and bounded re-delivery | 5 | 5 | 4 | 5 | 3 | 5 | 4.60 |
| B. SQS-style visibility expiry with incumbent check and park | 4 | 4 | 5 | 5 | 4 | 4 | 4.35 |
| C. Redis-style min-idle takeover claim with delivery counter and dead-letter | 3 | 4 | 4 | 5 | 3 | 3 | 3.60 |
| D. Note-driven only: expiry requires a note/event on the row (status quo plus rule) | 5 | 5 | 1 | 2 | 5 | 3 | 3.55 |
| E. Report-only (today): stale claims listed for the lead | 4 | 5 | 1 | 1 | 5 | 2 | 3.10 |

Rationale, tied to findings: A earns C1=5 and C6=5 because every release is
evidence-gated, incumbent-checked and logged (Finding 6), and C2=5 because the epoch
fence plus the existing 409 exclusive claim make two holders impossible (Finding 6,
prior work 7); it loses only C5 (the epoch needs one new field on the sqlite board).
B is the same protocol with the clock doing the gate: fastest recovery (C3=5) and
cheapest to start (C5=4) but its C1=4 because a clock alone cannot see a live holder -
the incumbent check has to be added beside it, and etcd's cluster-chosen TTL (source
4) is a reminder that the deadline is approximate. C takes the Redis shape literally:
strong on counter and dead-letter (C4=5) but C1=3 because a min-idle rule steals from
a silent incumbent without a liveness re-read - exactly LeaseGuard's warning (source
5, Finding 5). D is the sibling git31 rule kept pure: safest (C1=5, C2=5) and cheapest,
but a dead holder writes no notes, so nothing ever expires a dead claim - C3=1 - and
rows bounce as the lead manually clears them one at a time (C4=2). E is the measured
status quo: safe only by inaction.

### Winner

**Option A - a fenced heartbeat lease with incumbent-checked release and bounded
re-delivery - shipped as B first where the board cannot yet carry an epoch.** Order
of work for the follow-up builder row: (1) the expiry predicate + incumbent check +
logged release, running on the existing 60-minute horizon with no new board field
(B semantics, A's safety); (2) the delivery counter and the park; (3) the epoch field
and the write-path fence, which completes A. This ordering is a default for the
in-tree setting (sqlite board first, hub/github claim paths have no lease field at
all), not a universal law: if the hub board grows a lease primitive, re-score B up.

### Executable steps for the follow-up builder row

- S1 Predicate (new `superleader/claim_lease.py`, stdlib only). `expired(row, now,
  lease_min=60)` returns `False` (not `True`) for a row with no resolvable timestamp
  or a future-dated one, reusing `status.py`'s time path (`:373-393`); `True` only
  when the holder's newest event age exceeds the horizon. No board writes here - a
  pure predicate, testable without a board.
- S2 Incumbent check. Before any release, read the holder's liveness live (session
  store / `store_activity`) and classify with `zombie.classify`; release only when the
  holder is zombie or absent. DECIDED: classify-vote is `zombie` or `absent` - an
  `idle` holder with a fresh heartbeat is an incumbent, and LeaseGuard's measured
  warning (source 5) is the reason the check runs at release time and not only at
  claim time.
- S3 Logged release. The release is a note plus a status change: row returns to
  `open`, note names holder, measured age, the liveness evidence and the epoch.
  Never a silent reassignment (the `fleet-health-doctor.md:54` anti-pattern) and never
  a steal from a live holder (`git31:218-223`).
- S4 Bounded re-delivery. Each release increments the row's delivery counter; past
  the bound the row is parked with a note naming the counter and is left for the lead.
  DECIDED: `MAX_DELIVERIES = 2` - BullMQ's default `maxStalledCount` is 1 and Redis
  dead-letters by counter (sources 1-2); 2 gives exactly one takeover retry before
  parking, and the row's owner may tune it with evidence at land.
- S5 Fence. The claim carries an epoch (sqlite data column, monotonic); the
  note/update path refuses a write whose epoch is older than the row's current one.
  Claim-time exclusivity already exists (`sqlite_board.py:331-335`); this closes the
  write path.
- S6 Wire and measure. The wake/loop path gains one expiry sweep per cycle: collect
  rows, run S1, run S2 on holders, release (S3), increment (S4). Metrics recorded per
  sweep: expiries, parks, and the three numbers in the measurable check below.

### First executable builder step

Create `tests/test_claim_lease_expiry.py` (red until `superleader/claim_lease.py`
exists) with a fake board (in-memory rows) and a fake clock, asserting: (a) a claimed
  row whose holder is zombie/absent and whose newest note is 61 minutes old is
  released exactly once, with a note naming holder, age and evidence; (b) a claimed
  row whose holder heartbeats every 5 minutes is never released across 3 simulated
  hours (false-expiry count 0); (c) a row released twice parks on the third candidate
  and is not released again; (d) a future-dated or timestamp-free row is never
  released; (e) a note from a superseded epoch is refused by the fence. Then run
  `python3 -m pytest -q tests/test_claim_lease_expiry.py` and `python3 -m pytest -q`.

## Measurable check

Protocol targets, measured in the synthetic harness above and then live per sweep:

| Measure | Target | Why this number |
|---|---|---|
| false_expiry_count (releases of rows whose holder later proves live) | 0 | Any nonzero value is a torn row; the incumbent check exists for this |
| duplicate_work_count (two seats holding or writing one row) | 0 | The 409 exclusive claim plus the epoch fence |
| expiry_to_reclaim (expired -> re-claimed by a live seat) | <= 2 poll cycles | Matches the sibling git40 recovery target (recovery inside two `NAP_S` cycles); slower is indistinguishable from the status quo |
| releases_past_bound (rows released more than MAX_DELIVERIES times) | 0 | The park replaces the cycle |
| releases_without_evidence_note | 0 | A release with no logged evidence is an unverifiable act |

Every number above is a claim that must be produced by the follow-up row's test
output, not restated from this file - the sibling-study evidence rule
(`studies/sl-measures-freshness-1210.md`: flag, never zero).

## Risks and open questions

- **Board asymmetry**: the sqlite board can carry the epoch and the counter in a data
  column; the hub and github claim paths (`board.py:370-374`,
  `github_board.py:593-603`) have no such field and no lease. Ship sqlite-first; do
  not fake client-side lease state for the other backends.
- **Clock skew**: age is computed from note timestamps the holder's clock wrote. A
  holder whose clock runs fast could self-expire. The incumbent check mitigates it
  (the live session store, not the row, is the liveness source); a board-side event
  time would fix it properly and is a backend change, not a client change.
- **Unclaimed workers**: under CLAIM-403 a seat works rows unclaimed
  (`burst/supervisor.py:526-532`). Those rows have no holder and no lease; the sweep
  must skip holderless rows, which `fleet_orphans.unowned` already identifies.
- **The 60-minute horizon is inherited, not invented**: this row adds no new cap. The
  horizon exists in `status.py:440` and `zombie.py:45-49`; changing it is the owner's
  decision with evidence, not this study's.
- **Human-in-the-loop fallback**: the park is where the lead (a person or a lead
  agent) reads the note and decides. The recipe does not automate that decision; a
  parked row is a hand-off, not a failure.

## Row handoff note

- Prior work reused (file:line above): stale-claim computation and age path
  (`status.py`), zombie classification (`zombie.py`), orphan/unowned
  (`fleet_orphans.py`), the 409 exclusive claim (`sqlite_board.py`), the heartbeat
  handoff protocol (`study/worker.py`), the claim write paths (`board.py`,
  `github_board.py`, `agent_run.py`, `burst/supervisor.py`), the sibling constraints
  (git31 note-driven rule, git40 no-lease finding), and the study-dating spec
  (`tests/test_study_freshness_check.py`).
- Gap researched externally: the expiry predicate, the incumbent check, the fence on
  the write path, the bounded re-delivery counter and the recorded release - covered
  by dated sources 1-7 above plus the foundational identities.
- First executable builder step (follow-up row): `tests/test_claim_lease_expiry.py`
  red against an absent `superleader/claim_lease.py`, then the module per S1-S5.
- Only file changed: `studies/git30-stale-claim-expiry-handling-1210.md` (new).

## FILES

studies/git30-stale-claim-expiry-handling-1210.md (new)

## Check line

CHECK (brief): `test -s studies/git30-stale-claim-expiry-handling-1210.md && grep -c "202" studies/git30-stale-claim-expiry-handling-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git30-stale-claim-expiry-handling-1210.md` (must exit 0; every dated source inside its age class)
CHECK (suite): `python3 -m pytest -q` (full suite stays green; this row adds no code)

## READY

READY burst/t_261210204736b0d88f c260d3c