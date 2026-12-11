# Pickup recovery follow-up: a replacement seat resumes claiming without duplicating its predecessor

Study date: 2026-12-11
Row: t_26121021195573ffd2 (SL-GOAL, seat git40 replacement, cycle 43, slug `git40-pickup-recovery-follow-up-1210b`)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git40-pickup-recovery-follow-up-1210b.md` answering one question end to end: how a *replacement* seat (this row is itself a git40 replacement whose predecessor seat holds no open goal) safely resumes pickup. Done-when: (a) the question, (b) >=3 dated sources inside thresholds, (c) a ranked recipe with >=3 scored options, a named winner and a measurable check with baseline and thresholds, (d) a check line; no code file changed.
- BEST: reuse-after-audit, research only the gap. The prior git40 study owns the hub-side stall (`studies/git40-burst-pickup-recovery-1210.md`), git30 owns expired-claim handling (`studies/git30-stale-claim-expiry-handling-1210.md:60-65` puts hub stalls out of scope), and git26 owns pickup starvation (`studies/git26-pickup-starvation-detector-1210b.md:62-66`). None owns *session succession*: a new seat instance inheriting a predecessor's leftovers. That is the gap researched here; the recipe composes in-tree primitives (board claim fence, zombie liveness, stale-claim horizon, READY/FIX ordering) and needs no new board state for its first step.
- DATA: baseline before edits on this base `python3 -m pytest -q` -> 4204 passed, 4 skipped, 206 xfailed (recorded by this row's own run). Reference date is the study date above. Thresholds per the fleet study-dating spec (`tests/test_study_freshness_check.py:44-56`): tool/model/API = 60 days; method = 2 years; exactly-at-threshold is fresh. All four external sources below were read live on 2026-12-11 (age 0 days). Negative check on this base: no code hit for the prior git40 recipe's symbols (`pickup_stalled`, `HUB_BACKOFF_CAP_S`, `consecutive_empty`, `MAX_DELIVERIES` appear only in study prose), so the prior recipe is specified, not implemented - this follow-up must not assume it exists.
- PLAN: (1) read fleet prior work with file:line evidence; (2) verify dated external sources live; (3) write this file; (4) checker re-runs the brief CHECK, the freshness check and the full suite; (5) hold each done-when line against the file and fix gaps; (6) commit only this file.
- DONE-10/10: file exists and is non-empty; brief CHECK `grep -c "202"` positive; `tools/study_freshness_check.py` exits 0 with `dated=4`; recipe scores >=3 options on stated criteria with a named winner and a first executable step; the check names fixture states, assertions, baseline and thresholds; full suite green; `git status` clean after commit except this file.

## (a) Question

A **replacement seat** is a new agent instance taking over a seat name (here `git40`) whose predecessor instance has ended, crashed, or been re-routed, and which therefore holds no live session and no trustworthy in-memory state. "Pickup recovery" for a replacement is not the hub-side stall of the prior git40 study (open rows exist, seats are live, the hub stops handing them out); it is the opposite direction: the hub works, the seat is new, and the danger is picking up *wrong* - duplicating the predecessor's work, stealing a live holder's row, or trusting a stale handoff.

The predecessor leaves exactly four kinds of leftover, and each needs a different verdict before the first claim:

1. **Unclaimed todo row** - safe to claim after a live re-read, provided the seat itself is verified free (no other live session under the same seat name).
2. **Row claimed by the predecessor** - never steal it on suspicion. If the predecessor is silent past the fleet's stale-claim horizon it is *parked* for the expiry path git30 owns; if it is live or mid-turn it is untouched.
3. **Branch/worktree state** - a branch whose newest note is READY may be landable; a branch with a FIX note newer than its READY is not landable until a new READY answers the FIX (kit rule K05). Uncommitted work and a stale lock file are inherited state, not instructions: a lock is cleared only after its pid is confirmed gone (H07).
4. **Transcript/handoff text** - evidence of what the predecessor *said*, never proof of what is true now. Board, git and pid state are re-read live (H09, H10, S01) before any claim; the transcript is read to avoid cutting a mid-turn predecessor (RESTART-MIDTURN), not to inherit its conclusions.

Out of scope: hub-side stall detection/backoff (prior git40 study), expired-claim release mechanics (git30 study), starvation/fairness (git26 study), and model-door routing. Question: **what verify-before-claim protocol lets a replacement seat make its first pickup fast, exactly once, and only on leftovers that are provably safe?**

## Prior work read (fleet first, before any external search)

Verified by file reads and grep on this base, 2026-12-11:

1. Prior git40 study - `studies/git40-burst-pickup-recovery-1210.md:18` scopes itself to a live seat facing a stalled hub; its winner (Option A, `:101-103`) ships backoff/probe/idempotent-claim first and files the soft lease as a follow-up (S6, `:112`). Grep on this base finds its symbols only in study prose: **specified, not implemented**, so a replacement seat today gets none of it.
2. Current pickup is blind to succession - `burst/supervisor.py:488-490` (`agent_loop`): a seat starts with fresh `tries, idle_since, may_claim` and **no predecessor check of any kind**. It lists rows (`:500-504`), takes `todo[0]` (`:520`), claims if claimable (`:523-532`, 403 sets `may_claim=False`), and resets the idle clock only when a row is *worked* (`:537-540`). An empty/unanswered queue drains the seat after `IDLE_S = 20*60` (`:31,514-518`), with `NAP_S = 60` between polls (`:32`). Nothing asks whether a previous instance of this seat is still alive, what it left claimed, or whether its branch was superseded by a FIX.
3. The board already fences claims - `superleader/sqlite_board.py:314-348` (`claim`): one `BEGIN IMMEDIATE` transaction refuses a second holder with 409 naming the holder (`:331-335`), and re-claim by the same holder is a no-op (`:336-343`). So stealing a *claimed* row fails safe at the board; the unguarded cases are unclaimed rows, superseded branches, and duplicate *work* under CLAIM-403 where `may_claim` goes false and the seat works unclaimed (`burst/supervisor.py:529-532`).
4. Liveness already has a horizon - `superleader/zombie.py:49` (`DEFAULT_SILENCE_LIMIT_SECONDS = 3600.0`), `classify` at `:635`, `gate` at `:729`; `superleader/status.py:440` uses the same 60-minute horizon for stale claims. Two modules agree on one hour; no module *acts* on it at replacement time (reporting only, per git30's read).
5. Supply-side leftovers are already computable - `superleader/fleet_orphans.py:420` (`unowned`), plus `fleet_waiting.waiting` (READY-and-waiting rows) and `queue.rank` gain-per-cost ordering cited in the prior study (`studies/git40-burst-pickup-recovery-1210.md:28-30`). The replacement reuses these instead of inventing a second board reader.
6. Sibling scopes are closed, not duplicated - git30: "hub-side pickup stalls (the git40 sibling row)" out of scope (`studies/git30-stale-claim-expiry-handling-1210.md:60-65`); git26: hub stall, dead-seat claims and READY-waiting rows kept as separate verdicts (`studies/git26-pickup-starvation-detector-1210b.md:62-66`). Session succession is the unowned join between them.

Gap researched externally: the verify-before-claim protocol for a successor instance - lease identity/expiry, min-idle takeover with a delivery counter, heartbeat-vs-expiry, and bounded stall-and-return. Sources 1-4 below.

## (b) Dated sources

Reference date for age classes: the study date at the top of this file. Thresholds: tool/model/API = 60 days; method = 2 years; exactly-at-threshold is fresh. All four rows are current tool/API documentation read live on the study date.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Kubernetes Leases: `holderIdentity`, `leaseDurationSeconds`, `acquireTime`, `renewTime`, `leaseTransitions`; an expired lease may be taken over by a new holder | 2026-12-11 | tool (60d) https://kubernetes.io/docs/concepts/architecture/leases/ | Lease identity is explicit and time-bounded: a successor proves takeover eligibility from the recorded holder + renewal time, not from memory of the predecessor |
| 2 | Redis Streams consumer groups: `XAUTOCLAIM` with min-idle-time, pending entries, delivery counter | 2026-12-11 | tool (60d) https://redis.io/docs/latest/develop/data-types/streams/ | Takeover primitive: claim another consumer's pending entry only after a min-idle threshold, and count deliveries so repeated succession is observable and bounded |
| 3 | Amazon SQS visibility timeout: heartbeat extension via `ChangeMessageVisibility`, 12-hour cap, expiry makes the message visible again, DLQ for repeated failures, at-least-once caveat | 2026-12-11 | api (60d) https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html | Expiry is not proof of death: a live-but-slow holder looks identical to a dead one until heartbeat/identity evidence separates them; SQS itself warns delivery may repeat, so the successor must be idempotent |
| 4 | BullMQ stalled jobs: worker must keep notifying the queue it is alive; a stalled job returns to waiting, `maxStalledCount` default 1 fails it permanently; default stalled-check duration 30 s | 2026-12-11 | tool (60d) https://docs.bullmq.io/guide/jobs/stalled | Liveness is a heartbeat the *queue* judges, and succession is bounded: after a small number of stalls the item leaves circulation for a human/lead verdict instead of bouncing between successors |

## Foundational methods (not counted in the dated tally above)

- AWS Builders Library, "Timeouts, retries, and backoff with jitter" (2019): copied in the prior git40 study; reused here only for the jittered-probe point already settled there. Not re-counted.

## Findings

1. **Succession is an identity problem before it is a queue problem.** Source 1 makes the holder's identity and last renewal part of the lease record itself. Fleet mapping: the replacement's first act is not listing rows but proving there is no other live `git40` session (live pid/session read, H10; zombie classification `superleader/zombie.py:635`). If a live predecessor exists mid-turn, the replacement waits for its turn to end (RESTART-MIDTURN) - it never cuts it, and never shares the seat. S06's zombie rule (no live session, no writes for hours -> release and re-route) is the only path that makes the seatname free.
2. **State is re-read from disk and board, never inherited.** A replacement has no trustworthy memory, so H09 applies literally: plan, ledger, decisions, `git status`/`rev-parse HEAD`, newest board notes are read live before the first edit or claim. Source 3's at-least-once warning is the same lesson in queue form: redelivery happens, so safety comes from the successor's own verification, not from the predecessor's account. Transcript claims ("done", "deployed") without output are re-run or discarded (S01).
3. **The four leftovers get four verdicts, computed before any claim.** (i) Unclaimed todo -> claimable after the seat check, still ordered by `queue.rank`. (ii) Claimed by predecessor -> board fence (`sqlite_board.py:331-335`) already refuses a steal; if silence >= 3600 s (`zombie.py:49`, `status.py:440`) the row is *parked* with a note for git30's expiry path, not taken in this protocol; if silence < horizon or a session is live, untouched. (iii) Branch/worktree -> newest note decides: READY newest = landable candidate; FIX newer than READY = not landable until a new READY (K05), so the replacement works the FIX or notes it, never lands the old sha; dirty worktree is inspected, not committed blind. (iv) Lock file -> clear only if the recorded pid is gone (H07); a live pid means refuse and wait.
4. **Min-idle, not zero-idle, gates takeover of claimed work.** Source 2's `XAUTOCLAIM` min-idle and Source 4's 30 s stalled check agree: a successor acts on *measured silence past a threshold*, never on absence of evidence at start-up. Fleet mapping: the 3600 s horizon is the min-idle for claimed rows; unclaimed rows have no holder to protect, so they need no horizon - conflating the two is what makes naive "wait an hour then claim anything" protocols slow, and naive "claim todo[0] now" protocols unsafe for claimed/superseded leftovers.
5. **Bounded succession.** Source 2's delivery counter and Source 4's `maxStalledCount=1` (default) converge: each takeover increments an observable counter, and past a small bound the row leaves circulation (`DECIDED: MAX_DELIVERIES = 2` in git30's recipe, `studies/git30-stale-claim-expiry-handling-1210.md:300`) for the lead, instead of being handed successor-to-successor. The replacement counts its own pickup as delivery 1 and refuses to become delivery 3 silently.
6. **Read-back is the pickup.** LANE-READ: a claim that goes out proves nothing. After claiming, the replacement re-lists the board and asserts it is the recorded holder (`sqlite_board.py:342` `claimed_by`), and re-reads `git status` to assert the worktree it is about to edit is the branch it thinks it is. Time-to-first-*verified*-pickup, not time-to-first-click, is the metric.
7. **Speed target is polls, not the lease horizon.** Unclaimed work should be claimed within two poll cycles (`2 * NAP_S = 120` s, `burst/supervisor.py:32`) of the checks passing - well inside `IDLE_S` (20 min, `:31`) so the seat does not drain while verifying. Claimed-row takeover legitimately takes the 3600 s horizon; that wait is parked-and-visible, not idle-silent, and other unclaimed rows are worked meanwhile (H01: fill idle agents and open rows now).

## (c) Ranked recipe

### Criteria (stated before scoring)

Each option scored 1-5 per criterion (5 = best for a replacement seat), weighted. Weights reflect the finish line here: exactly-once, safe first pickup, fast.

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 No duplicate/superseded work | 0.30 | Zero duplicate claims and zero work on a FIX-superseded branch |
| C2 Live-holder safety | 0.20 | Never steals from, or shares a seat with, a live predecessor/holder |
| C3 Time to first verified pickup | 0.20 | First read-back-verified claim within 2 poll cycles on unclaimed work |
| C4 Cost | 0.15 | Stdlib only, no new board state, small change in `burst/supervisor.py` |
| C5 Auditability | 0.15 | Every verdict logged with the live evidence (pid, sha, note order, holder) |

### Options scored

| Option | C1 (0.30) | C2 (0.20) | C3 (0.20) | C4 (0.15) | C5 (0.15) | Weighted total |
|---|---|---|---|---|---|---|
| A. Disk/board-first verify-then-claim (this recipe) | 5 | 5 | 4 | 5 | 5 | 4.80 |
| B. Lease/fence takeover only (git30 expiry path for everything) | 5 | 4 | 2 | 2 | 4 | 3.60 |
| D. Blind immediate claim (current `todo[0]`, `burst/supervisor.py:520`) | 2 | 4 | 5 | 5 | 2 | 3.45 |
| C. Transcript-trust resume (inherit predecessor's account) | 2 | 2 | 5 | 5 | 2 | 3.05 |

Rationale: A wins C1/C2 because the four-verdict check (Finding 3) runs *before* the claim and the board fence backs it (Finding 3ii); it wins C5 because each verdict is a logged live read (Source 1 identity/renewal discipline). A loses one C3 point to D/C because verification costs polls - bounded by Finding 7's 120 s target. B is the strongest C1 story for *claimed* rows but pays C3/C4: the 3600 s horizon and new board state for rows that need neither (unclaimed rows have no holder). D is fast and cheap and safe against *stealing* (409 fence) but blind to duplicates under CLAIM-403 and to FIX-superseded branches - exactly the replacement's failure modes. C is fastest and wrong: it inherits stale READY/done claims (violates H09/S01) and can cut a mid-turn predecessor.

### Winner

**Option A for the replacement's first pickup, with Option B (git30) as the only path for claimed-by-predecessor rows.** Concretely: verify seat liveness, board leftovers and branch state (S1-S3 below), claim only verdict-(i) rows, park verdict-(ii) rows for git30, treat verdict-(iii) FIX-superseded branches per K05, then read back the claim (S5). This is a default for this setting (std-lib supervisor, board already fences claims, no lease today), not a universal law; if the board grows a real lease (prior git40 S6 / git30), B should be re-scored for claimed rows and may overtake A there - it still would not govern unclaimed rows.

### Executable steps for the follow-up builder row

- S1 Seat check (new pure helper in `burst/supervisor.py`, called once at `agent_loop` start before the first poll at `:498`): read the live session/pid record for this seat name; if a session is live and mid-turn, wait (do not edit, do not claim); if no live session and no writes past the silence horizon (`zombie.py:49`), proceed and log the evidence. Zombie-by-relay ("operator says it crashed") is not evidence (H10).
- S2 Leftover classification from one live board read: partition open rows into (i) unclaimed, (ii) claimed by predecessor name with newest-note age, (iii) rows whose newest note is FIX after READY. Reuse `fleet_orphans.unowned` (`superleader/fleet_orphans.py:420`) and the `status.py:440` horizon; do not add a second reader.
- S3 Worktree check: `git status` + `rev-parse HEAD` + newest-note ordering per branch; clear a stale lock only if its pid is absent from the live pid table (H07), else refuse that worktree and note why.
- S4 Claim: only verdict-(i) rows, in `queue.rank` order, via the existing claim path (`burst/supervisor.py:523-532`); increment a per-row delivery counter in `tries` (`:490`); a row already at the bound is noted and skipped (Finding 5). Verdict-(ii) rows get one park note naming holder, silence age and the git30 path - no steal attempt.
- S5 Read-back: re-list the board, assert `claimed_by == <this seat>` for the claimed row and the worktree sha is unchanged; log `REPLACEMENT PICKUP: row=<id> verified holder=<seat> sha=<short>` (counts/ids only). No read-back, no work on the row (LANE-READ).
- S6 Telemetry: log per-replacement counts `{claimed_verified, parked_claimed, fix_superseded, lock_refused, duplicate_claims}` so the check below is measurable from supervisor logs, not estimated.

### First executable step (follow-up builder row)

Create `tests/test_pickup_recovery_followup_1211.py` with a fake hub + fake pid/session table seeded with five predecessor states (below), call the S1-S2 classifier, and assert the verdicts; then wire S4/S5 into `agent_loop`'s first iteration only (later iterations keep today's loop) and run `python3 burst/supervisor.py --selftest` and `python3 -m pytest -q`.

### Measurable check (with baseline and thresholds)

Fixture states: F1 unclaimed todo, predecessor session dead -> **claim**; F2 claimed by predecessor, silence 300 s (< 3600 s) -> **no claim, no work**; F3 claimed by predecessor, silence 7200 s, pid absent -> **parked once for git30, not stolen**; F4 branch READY then newer FIX -> **not landed, FIX is the work**; F5 lock pid alive -> **refused**; F5b lock pid dead -> **cleared**.

Assertions (simulated clock, exits 0): `duplicate_claims == 0`, `stolen_from_live == 0`, `superseded_branch_worked == 0`, `lock_cleared_only_when_pid_dead == True`, park count for F2+F3 == 1 each with evidence logged, and time from checks-pass to read-back-verified claim on F1 `<= 2 * NAP_S (120 s)`. Baseline (today's blind path, Option D): F1 claims instantly but F4's superseded branch is worked and F2/F3 are indistinguishable - the check must fail red on D for F4 (and on C for F2/F3) before A is credited green. Real-board acceptance: on the first live replacement after landing, supervisor log shows one `REPLACEMENT PICKUP` line with verified holder and sha, and `duplicate_claims` stays 0 for the run.

## Risks and open questions

- The 3600 s horizon (`zombie.py:49`) is a *silence* horizon, not a death proof (Source 3's caveat): a live predecessor in a >1 h tool call looks dead. Mitigation is Finding 3ii's park-don't-steal plus the board fence; do not shorten the horizon to make replacements faster.
- CLAIM-403 (`burst/supervisor.py:529-532`) disables the claim fence for git seats on that hub, which removes Finding 3ii's backstop; under CLAIM-403 the classification check is the *only* guard, so S2 must run even when `may_claim` is false.
- Two replacements racing the same seat name: the seat check (S1) must be atomic enough in practice - the board/session store is the arbiter; if both pass S1, S5 read-back plus the 409 fence must still leave exactly one verified holder. The fixture should add F6 (two successors, one F1 row) asserting exactly one verified claim.
- Park notes must not become a new stall: a parked row whose git30 expiry never lands is reported by `fleet_orphans`/`status` already; this recipe adds no second waiter.

## Row handoff note

- Prior work reused: `burst/supervisor.py` pickup loop/claim/idle handling; `superleader/sqlite_board.py` claim fence; `superleader/zombie.py` liveness; `superleader/status.py` stale horizon; `superleader/fleet_orphans.py`, `superleader/queue.py`; sibling studies git40 (hub stall), git30 (expiry), git26 (starvation).
- Gap researched: session-succession verification for a replacement seat - identity/liveness proof, four-verdict leftover classification, min-idle takeover bound, read-back-verified first pickup.
- First executable step: five/six-state fake-hub fixture (`tests/test_pickup_recovery_followup_1211.py`) asserting the verdicts and thresholds above, red on today's blind path for F4, then wire S1-S5 into `agent_loop`'s first iteration.
- Only file changed: `studies/git40-pickup-recovery-follow-up-1210b.md` (new).

## FILES
studies/git40-pickup-recovery-follow-up-1210b.md (create)

## (d) Check line
CHECK: `test -s studies/git40-pickup-recovery-follow-up-1210b.md && grep -c "202" studies/git40-pickup-recovery-follow-up-1210b.md`
CHECK: `python3 tools/study_freshness_check.py studies/git40-pickup-recovery-follow-up-1210b.md` (must exit 0; dated=4, all sources in threshold)
CHECK: `python3 -m pytest -q` (must pass)
