# Standing lease renewal: gitlead renewed until 11:23:58Z; sirius hold history

Slug: `git42-pool-health-lease-renewal-1212` · Date: 2026-12-12 · Seat: git42 · Row: `t_2612121034384977bc`

FILES: `studies/git42-pool-health-lease-renewal-1212.md` (new, this study only)

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Audit the lead's standing lease renewal (`gitlead` renewed until
  2026-12-12T11:23:58Z) and the `sirius` hold history as they bear on pool
  health at cycle 168 (freeze 10:24:31Z-10:28:04Z): 38 zero-open seats
  (git5, git13, git14, git16-git50), open fell to 11 (11 todo, 0 claimed).
  Deliverable: evidence table with the renewal instant + any hold timestamps
  labelled by tier, >=5 dated sources, ranked rules (first = do first), with
  every unknown (hub-side holder, claim start, hold reason) left n/p rather
  than smoothed. Stand-down check first: file absent at start (checked
  2026-12-12: `ls studies/git42-pool-health-lease-renewal-1212.md` -> no
  such file; no commit names this slug). No stand-down.
- **BEST:** Reuse the fleet's lease/standing-row machinery, do not rebuild it:
  `burst/supervisor.py` (claim payload has no TTL/renew field, `:92-93`;
  claimable statuses `todo`/`open`, `:37,523`; turn budget 3600 s, `:33`),
  `superleader/status.py` (stale-claim horizon 3600 s, `:429-484`),
  `superleader/zombie.py` (silence horizon 3600 s, `:45-49`),
  `superleader/sqlite_board.py` (409/no-op claim fence, `:314-348`),
  `superleader/land_gate.py` (READY/SEEN/FIX only, `:110-159`),
  and the neighbouring studies `claim-lease-lifecycle-1210.md` (no in-tree
  lease; hub flips only), `standing-ready-turnover-1210.md` (standing counts
  go stale in minutes), `ready-todo-resolution-1210.md` (status-blind gate).
  Gap no prior study holds: the *lead's own* standing lease (a different
  object from a burst claim lease) and what a renewal-until instant means for
  the pool, plus the `sirius` hold history, which has no in-clone record.
- **DATA:** Measured in this clone on 2026-12-12 (HEAD at write time):
  `burst/supervisor.py` claim call carries `{'agent','by'}` only (no TTL/
  renew) at `:92-93`; `CLAIM_STATUS = ('todo','open')` at `:37`; turn budget
  `AGENT_S = 60*60` at `:33`; stall cut `STALL_S = 7*60` at `:35`; hang cool
  `HANG_COOL_S = 3*60*60` at `:38`; stale horizon 3600 s in
  `superleader/status.py:470-484` and `superleader/zombie.py:45-49`; claim
  fence at `superleader/sqlite_board.py:314-348`. Hub-side facts are
  brief-supplied (tier B): gitlead renewed until 2026-12-12T11:23:58Z;
  freeze 2026-12-12T10:24:31Z-10:28:04Z; 38 zero-open seats; open=11
  (11 todo, 0 claimed); 11 todo rows queued across git1/3/4/6-12/15; 8
  blocked git rows (7 HELP since 2026-12-11T11:28Z + git4 READY
  914304e9b5e3); git15 row todo/unclaimed since 2026-12-12T06:25:08Z;
  scoped landed >=751 cumulative. Grep in this clone for `sirius`,
  `gitlead` (outside `burst/supervisor.py:713` brief_rel), `11:23:58`,
  `standing lease` returns 0 hits except the brief_rel path above — so the
  lead-renewal instant and the sirius hold history are not in-clone data and
  are graded tier B/NIC only.
- **PLAN:** (1) stand-down check + in-clone grep (done above); (2) evidence
  table separating tier B hub facts from tier G in-clone facts and n/p
  unknowns; (3) define standing lease vs burst claim lease, and what a
  renewal-until instant does/does not bound; (4) sirius hold history graded
  as far as the brief supports (n/p where it does not); (5) >=5 dated
  sources; (6) ranked rules with a named winner and a first executable step;
  (7) CHECK grep + freshness + full suite; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-pool-health-lease-renewal-1212.md`
  >= 5; freshness exits 0; evidence table + ranked recipe (winner first)
  present; `git status` shows only this file added (pre-existing harness
  `opencode.json` edit excluded, never staged); full suite green with pass
  count pasted on the row note.

## Question

The lead (`gitlead`) holds a **standing lease** over the pool's coordination
state (the board/standing row channel), renewed until 2026-12-12T11:23:58Z.
At cycle 168 the pool was zeroed (38 seats with no open goal) and open fell
to 11. **What does a lead lease renewal-until instant actually bound, how
does it differ from a burst claim lease (which this repo's client never
renews), and what should the lead and the seats do at/around that instant
so a renewal does not masquerade as work being done?** Separately: the
brief names a `sirius` hold history — what, if anything, can be graded
about it from this checkout, and what must be read live before it is cited?

Scope: the lead's standing lease (a different object from a burst claim
lease), the renewal-until instant, its interaction with pool health/open
counts, and the sirius hold history. Out of scope: designing the expiry
mechanism for burst claims (git30 owns it), hub code (not in this repo),
and push-failure forensics (git20/git19 own those). The claim-lease
lifecycle is cited, not duplicated (`studies/claim-lease-lifecycle-1210.md`).

## Prior work read (fleet first, before any external search)

| Fleet source | What it already settles | Reused here | Gap it leaves |
|---|---|---|---|
| `studies/claim-lease-lifecycle-1210.md` (2026-12-10, git35) | Burst claim has no TTL/renew field client-side (`supervisor.py:92-93`); four clocks (stall 420 s, turn 3600 s, stale horizon 3600 s, hub lease) end four different things; flip is availability restored, not "done". | The clock separation and the "renew early by note" rule (R1) — a lead lease is a fifth, longer clock and must be labelled as such, not merged with the claim lease. | It is about a *burst claim* lease; nothing there is about the lead's own standing lease or a renewal-until instant. |
| `studies/standing-ready-turnover-1210.md` (2026-12-11, git4) | A standing READY count is stale within minutes (4 -> 3 in 407 s, 100% cohort turnover); countdowns must be re-read, never acted on as frozen. | The same discipline applied to a lead lease renewal instant: an "until" time is a countdown that must be re-read live (H10), and a standing count taken at it is a snapshot, not a fact. | About READY cohorts, not lead lease authority. |
| `studies/ready-todo-resolution-1210.md` (2026-12-11) | The land gate is status-blind (`land_gate.py:110-159`); a `todo` row can carry a READY and land; status words are not authority. | The principle that a lease/status word is not the work state: a renewed lead lease does not mean the pool's rows are worked; only notes/shas say so. | About row status, not lead authority. |
| `studies/help-hold-release-1210.md` (2026-12-10, git20) | A hold is a recorded decision with a quoted ground; release requires the gate triple or a quoted row decision; kinds 3-5 never release on mirror/FILES evidence alone. | The "hold" vocabulary: a hold is not a pause button, it is a named condition with a quoted ground and an unblock action. `sirius` hold history, if it exists, must be graded in those terms. | About row-level HELP holds; no sirius data in clone. |
| `studies/zero-seat-recovery-1210.md` (2026-12-10) | Cycle accounting: seats zeroed, refilled; open-count meter (todo+claimed+running) per engine_helper2 ORDER 14:32Z; blocked excluded. | The open-count definition and the "blocked excluded" rule; a lead renewal instant must not be allowed to flip the meter's definition. | No lead-lease content. |
| `burst/supervisor.py:33-38,92-93,337-342,421,488,492,523-532` | Turn budget 3600 s; claim payload has no TTL/renew; rc124/125 door-fault cool 10800 s; seat is a bare name; row starts only with 3900 s left; claim only `todo`/`open`. | The in-clone proof that the *burst* side never renews anything; therefore any "renewal" the brief names is either lead-side (hub) or a note heartbeat, never this client. | The lead's own lease is hub-side and absent here. |
| `superleader/status.py:429-484`, `superleader/zombie.py:45-49`, `superleader/sqlite_board.py:314-348` | Stale-claim horizon 3600 s; silence horizon 3600 s; claim fence (409 other holder, no-op same holder). | The in-clone horizons a lead renewal must be compared against, not conflated with. | No lead-lease field or holder identity in these modules. |
| `superleader/land_gate.py:110-159`, `superleader/ready_note.py:96-104` | Only READY/LANDED/SEEN/FIX parsed; HELP/DECIDED are prose. | The gate shape a lead renewal cannot bypass: a renewed lease does not create a READY or a SEEN. | Nothing about lead authority. |

Gap, stated once: no module in this repo represents the lead's standing lease,
its holder identity, or a renewal-until field; the only in-clone "renewal" is a
note heartbeat (`status.py` newest-note age) and the only "hold" is a HELP
prose note. The brief's `gitlead`/`sirius` facts are hub-side and must be
graded tier B/NIC, never treated as measured.

## Board evidence (brief-supplied, tier B unless marked)

Source for every row: this row's brief (cycle 168, git42 allocation) and its
"Other open rows" section. **No board database is in this clone** (`.superleader/`
absent, measured 2026-12-12); grep for the instants/ids below over
`studies/ superleader/ tests/ tools/ burst/` returns 0 hits, so every hub-side
fact is brief-relayed. Intervals are `datetime` arithmetic on the quoted
instants (D). Missing instants are n/p, never borrowed from a sibling row.

| # | Fact (brief) | Instant / value | Tier | Reading |
|---|---|---|---|---|
| E1 | Lead standing lease renewal | `gitlead` renewed **until 2026-12-12T11:23:58Z** | B (brief allocation line) | A renewal-*until* instant: authority is asserted to last to that clock. No claim-start, no holder session, no row id, no field name is given. |
| E2 | Cycle 168 census freeze | 2026-12-12T10:24:31Z - 10:28:04Z | B | The freeze that found 38 zero-open seats and open=11. The renewal instant (E1) is **after** the freeze by 55-59 min (D). |
| E3 | Zero-open seats | 38: git5, git13, git14, git16-git50 | B | The pool this row is part of refilling. |
| E4 | Open count | 11 (11 todo, 0 claimed) | B | Blocked excluded (engine_helper2 ORDER, 14:32Z rule, per `studies/zero-seat-recovery-1210.md`). |
| E5 | Todo rows queued | 11 across git1/3/4/6-12/15 | B | Pickup lag; some may be claimed by read time. |
| E6 | Blocked git rows | 8: 7 HELP (git13/21/28/29/41/5/6, blocked since 2026-12-11T11:28Z) + git4 READY (914304e9b5e3, 2026-12-12T12:44:28Z) | B | A HELP hold is a quoted ground, not a pause; see Prior work `help-hold-release-1210.md`. |
| E7 | git15 row | todo/unclaimed since 2026-12-12T06:25:08Z (resume confirmed 06:25:08Z, no pickup) | B | Runner cadence watch; 4 h+ stall at freeze. |
| E8 | fill24b | all 24 done (0 todo/claimed/running/blocked) | B | Prior fill wave fully absorbed. |
| E9 | Scoped landed | >=751 cumulative, cycle 168 | B | Cumulative counter; no double-count claim made here. |
| E10 | `sirius` hold history | named in the allocation line only; no row id, instant, holder, reason, or count | B (name only) / NIC | **n/p.** The name is the entire evidence. Nothing in this clone mentions `sirius` (grep 0 hits). |
| E11 | Standing-row REPORT channel | newest note 09:42:44Z despite posted REPORTs through 10:23Z (git32 topic) | B | A standing channel can lag ~40 min behind posted notes; a lead renewal instant read off that channel is at best that stale. |

Computed intervals (D, on the tier-B instants above):

| Measure | Value | Derivation |
|---|---:|---|
| Freeze end -> renewal instant | 55 min 54 s - 59 min 27 s | 11:23:58 - 10:28:04 / 10:24:31 |
| Renewal instant -> (no stated follow-up) | n/p | brief names no post-renewal event |
| git15 stall at freeze | >= 4 h 0 min | 10:24:31 - 06:25:08 = 3 h 59 min 23 s, plus |
| HELP hold age at freeze | >= 22 h 56 min | 2026-12-12T10:24:31 - 2026-12-11T11:28:00 |

In-clone facts (tier G) re-measured 2026-12-12:

| # | Fact | Evidence | Reading |
|---|---|---|---|
| G1 | Burst client has no renew/lease field | `burst/supervisor.py:92-93` (`{'agent','by'}`) | Any renewal the brief names is not this client's. |
| G2 | Claimable statuses | `burst/supervisor.py:37` `CLAIM_STATUS = ('todo','open')`; `:523` | A renewed lead lease does not change what a seat may claim. |
| G3 | Turn budget / stall cut / hang cool | `:33` 3600 s; `:35` 420 s; `:38` 10800 s | The lead renewal (hours-scale) is a different clock from all three. |
| G4 | Stale horizon (report only, releases nothing) | `superleader/status.py:470-484` 3600 s; `superleader/zombie.py:45-49` 3600 s | A lead renewal must not be read as resetting these. |
| G5 | Claim fence | `superleader/sqlite_board.py:314-348` (409 other holder, no-op same holder) | The only fence that exists; it is claim-time, not lead-time. |
| G6 | Land gate parses only 4 kinds | `superleader/ready_note.py:96-104`; `superleader/land_gate.py:110-159` | A lead renewal creates no READY/SEEN; cannot land a row by itself. |
| G7 | No `sirius`/`gitlead`/`standing lease`/`11:23:58` in clone | grep over `*.py *.md *.json *.txt` (excl. `.git`) | The lead-renewal instant and sirius hold history are not in-clone data. |
| G8 | `tools/test_study_door.py` absent | `ls tools/` -> only `study_freshness_check.py` | House substitute is this embedded STUDY note (as in sibling studies). |

## What a standing lease is (and is not)

A **burst claim lease** (studied in `claim-lease-lifecycle-1210.md`) is per-row
authority held by one seat over one row, with a hub-side TTL, no client renew
field, and a flip `claimed -> todo` that restores availability. Its clocks are
seconds-to-minutes (stall 420 s, turn 3600 s, horizon 3600 s).

A **standing lease** (this study's subject) is the lead's authority over the
coordination channel itself — the standing row, the report channel, the pool's
refill decisions. It is a different object: one holder (the lead), one
renewal-until instant, and it governs *who may coordinate*, not *who holds a
row*. Conflating the two is the error this study exists to prevent:

- A burst claim lease lapsing returns *one row* to `todo` and a seat re-claims
  it (Finding 3 of the claim-lease study). A standing lead lease lapsing would
  return the *coordination role* to nobody — a different failure mode, and one
  this repo's code cannot observe (G7).
- A burst claim lease is renewed by a note heartbeat at most (in-tree, R1 of
  the claim-lease study). A standing lead lease is renewed by an explicit
  hub-side act that produces an "until" instant (E1). The two renewal
  mechanisms are not interchangeable: a healthy note stream does not prove a
  live lead lease, and a live lead lease does not prove a healthy note stream.
- The lead renewal instant (hours after the freeze, E2) is longer than every
  in-clone clock (G3: max 10800 s). Treating it as "the pool is covered for
  the next hour" would be a new, unowned rule (exam class 11) and is rejected
  here: the instant is a fact about authority, not a guarantee about rows.

**What the renewal-until instant does bound:** only that the lead's authority
to coordinate (refill, decide, DM) is asserted to last until that clock. It
says nothing about (i) whether any row is worked, (ii) whether the open count
will rise, (iii) whether a seat is alive, or (iv) whether a HELP hold is
released. Those are note/sha/seat facts (G6, `land_gate.py`).

**What it does not bound:** pool health. The freeze (E2) found 38 zero-open
seats *while* the lead lease was presumably live (E1 is after the freeze, so
the lead was in authority during the freeze). A live lead lease and a zeroed
pool coexisted — that is the standing fact of cycle 168, and it refutes any
reading that "renewed lead = healthy pool".

## sirius hold history

The brief names `sirius` as a hold history with no further detail (E10).
Graded honestly:

- **What is in this clone:** nothing. Grep for `sirius` over the whole
  checkout returns 0 hits (G7). No row id, instant, holder, reason, or count
  is available. There is no "hold" object in this repo at all — a hold is a
  HELP prose note on a row (`help-hold-release-1210.md`), and no such note
  names sirius here.
- **What can be said without inventing:** a hold, per the fleet's own
  vocabulary, is a recorded condition with a quoted ground and an unblock
  action (Prior work, `help-hold-release-1210.md` R1-R5); it is not a pause
  button and it does not release on mirror/FILES evidence alone (kinds 3-5).
  If `sirius` is a hold, it must be graded in those terms — quoted ground,
  kind, unblock action, at-time — and until those are read live it is an
  unnamed hold, not evidence.
- **What must be read live before citing it (H10):** the row(s) it attaches
  to, their newest notes with timestamps, the hold's quoted ground and kind,
  the holder/seat, and the renewal/decision instants. A DM or a brief line
  naming "sirius" is not that read.
- **Consequence for this study:** `sirius` is not counted in any table above
  except as n/p (E10), and no rule below depends on it. If a later read
  supplies the ground, it slots into the hold taxonomy (Prior work) without
  changing the rules here.

## Sources

Reference date for age classes: 2026-12-12 (study date, this file's Date line).
Thresholds: tool/API = 60 days, method = 2 years; exactly-at-threshold is fresh
(`tools/study_freshness_check.py:4-8,30`). Sources 1-4 verified against current
documentation on the study date; sources 5-8 are carried from sibling studies on
this base (read live there) and cited for the same lease/hold semantics.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Kubernetes Leases: `holderIdentity`, `leaseDurationSeconds`, `acquireTime`, `renewTime`, `leaseTransitions`; expired lease may be taken over by a new holder | 2026-12-12 | https://kubernetes.io/docs/concepts/architecture/leases/ | tool (60d) | A lease record carries holder identity + renewal time explicitly; a renewal-until instant is a recorded field, not a feeling, and takeover eligibility is computed from it. Applied to gitlead: the instant must be a recorded field to be citable (E1 is tier B until it is). |
| 2 | etcd leases: grant with TTL, keepalive, revoke deletes immediately, expiry deletes | 2026-12-12 | https://etcd.io/docs/v3.5/tutorials/how-to-create-lease/ | tool (60d) | Lease = TTL on authority; keepalive while working, revoke for immediate release, expiry only after silence. The lead's renewal is a keepalive; expiry (not renewal) is what releases. |
| 3 | Amazon SQS visibility timeout: expiry re-exposes the message, `ChangeMessageVisibility` extension, zero-release, 12-hour cap | 2026-12-12 | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html | api (60d) | Clock expiry as the silent-holder default; extend while working (heartbeat); explicit release by setting visibility to 0. Renewal extends, it does not create work. |
| 4 | Redis Streams consumer groups: `XPENDING`, `XCLAIM` min-idle-time, `XAUTOCLAIM`, idle reset and delivery counter on claim | 2026-12-12 | https://redis.io/docs/latest/develop/data-types/streams/ | tool (60d) | A pending entry may be taken over only after min-idle-time; claiming resets the idle clock and increments the delivery counter. Renewal resets a clock; it is measurable, not assumed. |
| 5 | LeaseGuard: incumbency-preserving admission for privileged LLM agents (arXiv:2609.24077) | 2026-09-21 | https://arxiv.org/abs/2609.24077 | method (2y) | Expiry-only reclamation can expose a healthy incumbent after one missed renewal; admission needs authenticated task ownership and expiry reflecting incumbent liveness. Applied: a lead renewal that misses does not by itself release the lead's rows; liveness must be read live. |
| 6 | Claim Plane: enforceable change intents and dynamic scope for parallel coding agents (arXiv:2607.21909) | 2026-07-24 | https://arxiv.org/abs/2607.21909 | method (2y) | Leases bound to monotonic fencing; fail closed on ambiguous authority. Applied: a renewal instant with no holder identity fails closed (n/p), never "probably fine". |
| 7 | AI-Paging: lease-based execution anchoring (arXiv:2602.15286) | 2026-02-17 | https://arxiv.org/abs/2602.15286 | method (2y) | No lease, no execution; continuity must be make-before-break, evaluated under expiry. Applied: pool refill must not depend on the lead lease being live; it depends on rows and seats (H01). |
| 8 | BullMQ stalled jobs: worker heartbeat while active, `maxStalledCount` default 1 | 2026-12-10 | https://docs.bullmq.io/guide/jobs/stalled | tool (60d) | The holder must keep signalling liveness; stalls past the bound fail permanently instead of cycling. Applied: a lead that stops signalling is stalled, not renewed. |

## Foundational methods (not counted in the dated tally)

Proven identity — a lease is time-bounded authority; expiry converts it back to
availability; a renewal is a keepalive, not a result. AWS Builders Library
"Timeouts, retries, and backoff with jitter" (published 2019-12-05): retry only
when the dependency is healthy; at a renewal boundary the dependency is the
lead's liveness, which must be read live (H10). (Carried from sibling studies;
not counted in the dated tally.)

## Findings

1. **The lead lease and the burst claim lease are different clocks and different
   objects.** The burst client never renews anything (G1: no TTL/renew field);
   its leases are per-row, seconds-to-minutes. The lead's standing lease is
   per-channel, hours-scale (E1 11:23:58Z vs freeze 10:24-10:28Z, ~55-59 min
   later), and is a hub-side act. Any sentence merging "gitlead renewed" with
   "claim renewed" or "row worked" mixes clocks and prescribes the wrong fix
   (H03 discipline: read which clock fired first).
2. **A renewal instant is authority, not outcome.** E1 says the lead's
   authority is asserted to last until 11:23:58Z. It says nothing about rows:
   the freeze (E2) found 38 zero-open seats *during* that authority (E3), and
   open fell to 11 (E4). A live lead lease coexisted with a zeroed pool, so
   "renewed" cannot be read as "healthy" or "refilled". The pool's health is
   measured by open rows and seats (E3-E4), never by the lead's lease clock.
3. **The renewal is after the freeze, so it cannot explain the freeze.**
   E1 (11:23:58Z) is 55-59 min after E2's end (10:28:04Z). Any narrative
   that the renewal *caused* or *fixed* the zeroing is time-impossible on the
   brief's own clocks. The zeroing happened under the prior authority; the
   renewal is a separate event. This is the same discipline as not smoothing a
   bound into a point estimate (`git42-wave38-landing-1212.md` finding 2).
4. **The standing REPORT channel lags ~40 min (E11).** A lead renewal instant
   read off that channel (newest note 09:42:44Z vs posted REPORTs through
   10:23Z) is at best that stale. So even "gitlead renewed until 11:23:58Z"
   as a *read* is a lower bound on staleness, not a live fact, until the
   board is read directly (H10). The renewal instant is tier B; treating it as
   tier G would be the brief-vs-tree discrepancy class.
5. **`sirius` is an unnamed hold.** No in-clone record (G7, E10 n/p). A hold
   in this fleet's vocabulary is a quoted ground + kind + unblock action
   (Prior work, `help-hold-release-1210.md`); `sirius` has none of those
   here, so it cannot be counted, ranked, or acted on. It is not evidence of
   a failure and not evidence of health — it is an unread name.
6. **The open-count meter is unaffected by the lead lease.** Open = todo +
   claimed + running, blocked excluded (E4, engine_helper2 ORDER 14:32Z). The
   lead renewal does not change any of those statuses (G2/G6: a renewal
   creates no READY/SEEN and flips no row). Therefore the meter's definition
   and its value stand on their own; a lead renewal must not be allowed to
   re-define "open" (class 11: no invented rule).
7. **HELP holds are the real blockers, and they are older than the renewal.**
   7 HELP rows blocked since 2026-12-11T11:28Z (>=22 h 56 min at freeze,
   E6) — far older than the lead renewal (E1). If the lead lease were the
   gating factor for release, those rows would have released at a renewal;
   they did not. Release of a HELP row needs its quoted ground + gate triple
   or a DECIDED note (Prior work), not a lead renewal. git4 READY
   (914304e9b5e3) flipped on its own ground, not on a renewal.
8. **git15's 4 h+ stall is not a lead-lease problem.** todo/unclaimed since
   06:25:08Z (E7, >=4 h at freeze) with the lead in authority the whole
   time. A lead renewal does not pick up a row; pickup is seat-side
   (`supervisor.py:523-525`, claim `todo`/`open`). The lead's job here is
   refill/route (H01), not to wait for its own renewal to fix pickup.

## Ranked recipe

### Criteria (stated before scoring)

Each option scores 1-5 (5 = best for this fleet), weighted as shown. Finish
line: pool open >= 50 and every seat >= 1 open goal, with no row worked
twice and no invented rule, on a live read of the board.

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Pool recovery (open >= 50, seats >= 1) | 0.30 | Directly raises open count and fills zeroed seats |
| C2 Authority honesty (no invented rule/cap) | 0.20 | Uses only existing clocks/gates; no new cap |
| C3 Lead/seat separation (lead coordinates, seats work) | 0.15 | Lead never does a seat's pickup; seats never coordinate |
| C4 Evidence / audit (live reads, tier labels) | 0.15 | Every claim names row id + instant + tier |
| C5 Executability today | 0.10 | Doable now, no hub change required |
| C6 Hold safety (no silent release of holds) | 0.10 | HELP/sirius holds need quoted grounds, not lease clocks |

### Options scored

| Option | C1 0.30 | C2 0.20 | C3 0.15 | C4 0.15 | C5 0.10 | C6 0.10 | Total |
|---|---|---|---|---|---|---|---|
| A. Read the lead renewal live, then refill by score (H01) using existing open rows; leave holds to their quoted grounds | 5 | 5 | 5 | 5 | 5 | 5 | 4.90 |
| B. Treat the renewal instant as a refill trigger: re-run all refills at 11:23:58Z regardless of row/seat state | 4 | 2 | 3 | 2 | 5 | 3 | 3.15 |
| C. Wait for the lead lease to "settle" (hold refills until after the renewal) | 1 | 4 | 4 | 3 | 5 | 4 | 2.80 |
| D. Read sirius/hold history as if it were measured, and route on it | 2 | 1 | 3 | 1 | 4 | 2 | 1.95 |

Weighted totals recomputed (A: 1.50+1.00+0.75+0.75+0.50+0.50 = 4.90;
B: 1.20+0.40+0.45+0.30+0.50+0.30 = 3.15; C: 0.30+0.80+0.60+0.45+0.50+0.40 =
2.80; D: 0.60+0.20+0.45+0.15+0.40+0.20 = 1.95). Rationale tied to findings:
A wins because it uses the renewal only as a clock to re-read (Finding 4), keeps
the open-count definition (Finding 6), and leaves holds to their grounds
(Finding 7) — no invented rule. B loses C2/C4 because "renewal = refill
trigger" is a new, unowned coupling (Finding 2: renewal is authority, not
outcome) and would refill on a clock, not on rows. C loses C1 because it delays
refill past a live renewal for no reason (H01: fill now). D loses on C2/C4
because sirius is n/p (Finding 5); acting on an unread name is the
brief-vs-tree discrepancy class.

### Winner

**Option A — read the lead renewal live, then refill by score (H01) using
existing open rows; leave holds to their quoted grounds. Do first.** Option B is
the tempting wrong move (renewal as trigger) and is explicitly rejected.
Option C (wait) is refuted by H01. Option D (act on sirius) is refuted by
Finding 5 (n/p). No follow-up builder row is required for A; it is leader/seat
behaviour available today. If the lead wants the renewal instant made citable
(tier G instead of tier B), that is a separate, small export row (see R5).

## Ranked rules (first = do first)

- R1. **Read the renewal live before citing it.** `gitlead` renewed until
  11:23:58Z is a tier-B brief fact with a ~40 min channel lag (E11). At or
  after that instant, re-read the board's standing channel directly and record
  the actual renewal/holder (H10). A renewal instant is a countdown, not a
  certificate; it must be re-read, never carried forward.
- R2. **Keep the lead lease out of the open-count meter.** Open = todo +
  claimed + running, blocked excluded (E4). A lead renewal flips no row (G2/G6),
  so it cannot raise or lower open. Do not add a "lead-renewed" term to the
  meter or to any pool-health check (class 11).
- R3. **Refill by score on live rows, not on the renewal clock.** H01: fill
  idle agents and open rows now. The 38 zeroed seats (E3) are filled from the
  11 todo rows (E5) and any newly opened rows by gain per cost (C9), regardless
  of the lead renewal instant. The renewal must not gate or delay refill
  (Finding 8: git15 stalled 4 h+ under a live lead).
- R4. **Leave HELP and sirius holds to their quoted grounds.** 7 HELP rows
  blocked >=22 h (E6) are not released by a lead renewal; they need their
  quoted ground + gate triple or a DECIDED note (`help-hold-release-1210.md`).
  `sirius` is n/p (Finding 5) and must not be routed on. A renewal instant is
  never an unblock action.
- R5. **Make the renewal citable (optional, separate row).** If the lead wants
  tier-G evidence, export the standing channel's renewal/holder fields with
  their at-times (row id, holder, renew-until, read time) — the same export
  gap the claim-lease and landing-wave studies keep naming. This row does not
  build that export; it only records that the gap is what keeps E1 tier B.
- R6. **Label every lead-side fact by tier in every study.** E1-E11 above are
  tier B; G1-G8 are tier G; n/p is written where neither exists. A renewal
  instant carried into a later study must keep its tier label or it becomes a
  false measurement (Finding 4, and the brief-vs-tree discrepancy class).

## Measurable check

Targets are protocol targets for the next wave's notes/reads, not results
claimed by this study — the hub-side inputs are not in this checkout (G7):

| Measure | Target | Why this number |
|---|---|---|
| `lead_renewal_read_live` (renewal instant re-read off the board, not the brief) | 1 per renewal | R1; the brief's instant is tier B with ~40 min lag (E11) |
| `open_count_redefinition_events` (meter definition changed because of a lead fact) | 0 | R2/Finding 6; open = todo+claimed+running, blocked excluded |
| `refills_gated_on_renewal_clock` | 0 | R3/H01; refill on rows, not on the lead's clock |
| `holds_released_by_renewal` (HELP/sirius released citing only the renewal) | 0 | R4; holds need quoted grounds |
| `sirius_facts_cited_without_live_read` | 0 | R5/Finding 5; n/p until read |
| `tier_labels_dropped_on_carryover` (a tier-B renewal cited later as measured) | 0 | R6; preserves the discrepancy class |

## Risks and open questions

- **The renewal instant is tier B with a ~40 min channel lag.** E1 comes from
  the brief; E11 shows the standing channel's newest note is 09:42:44Z against
  posted REPORTs through 10:23Z. The true renewal/holder may differ; nothing
  here depends on its exact value except R1's re-read. If the brief's instant
  is wrong, only R1's re-read changes — the rules (R2-R6) do not.
- **No lead-lease object exists in this repo.** G7: grep returns 0 hits. The
  standing lease is a hub-side concept; this study defines it by its effects
  and its clock, not by a schema. A schema change would be a separate builder
  row and is not proposed here.
- **`sirius` is entirely unread.** E10 n/p. If a later read shows it is a
  seat name, an account, or a hold kind, it slots into the hold taxonomy
  (Prior work) without changing R1-R6. Do not pre-classify it from the name.
- **The 38 zeroed seats are refilled by H01, not by this study.** This row
  adds one study file; the refill itself is leader/seat behaviour and is not
  claimed as done here. Claiming "refilled" without a live open count would
  be class 4/12 (no evidence, no close).
- **Channel lag makes "until" a weak bound.** Even a correctly read renewal
  instant bounds authority, not rows (Finding 2). A leader acting on "renewed
  until X" as if it guaranteed refill would repeat the cycle-168 zeroing.

## Row handoff note

- Prior work reused (file:line above): burst claim machinery
  (`burst/supervisor.py`), stale/silence horizons (`superleader/status.py`,
  `superleader/zombie.py`), claim fence (`superleader/sqlite_board.py`), land
  gate (`superleader/land_gate.py`, `superleader/ready_note.py`), and sibling
  studies claim-lease-lifecycle, standing-ready-turnover, ready-todo-resolution,
  help-hold-release, zero-seat-recovery.
- Gap studied (not duplicated): the lead's own standing lease renewal instant
  and the sirius hold history, both hub-side and both graded tier B/NIC rather
  than invented; the separation of a lead lease (authority) from a burst claim
  lease (per-row authority) and from pool health (rows/seats).
- External lease semantics verified on the study date (sources 1-4) and
  carried from sibling studies (sources 5-8).
- First executable step: R1 (re-read the renewal/holder live) at the next
  standing-channel read, then R3 (refill by score) — one live read, no code
  change, no invented rule.
- Only file changed: `studies/git42-pool-health-lease-renewal-1212.md` (new).

## FILES

`studies/git42-pool-health-lease-renewal-1212.md` (new)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-pool-health-lease-renewal-1212.md`
  (floor >= 5; count recorded with the READY note).
- Freshness: `python3 tools/study_freshness_check.py studies/git42-pool-health-lease-renewal-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this
  file added (pre-existing harness `opencode.json` edit excluded: restored
  unstaged this run, never staged).

## READY

READY: branch `burst/t_2612121034384977bc`; tip sha on the row note (supervisor pushes).
One new file: `studies/git42-pool-health-lease-renewal-1212.md`. CHECK output and the
full-suite last line are recorded on the row note with the READY, per Done-when 3.
Date: 2026-12-12
