# Claim lease lifecycle in burst practice: expiry flips, pulse flips, and rc125 at lease boundaries

Study date: 2026-12-11
Row: t_26121023423633978b (SL-GOAL fill8, seat git35, slug `claim-lease-lifecycle-1210`)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/claim-lease-lifecycle-1210.md` answering one question end
  to end: how a claim actually lives and ends in burst practice on 2026-12-10 - the
  expiry flip (a standing row going `claimed` -> `todo` at lease lapse, 22:32:51Z),
  the git15 `claimed` -> `todo` pulse flips, and the rc125 no-change retries at lease
  boundaries - and the ranked leader/seat rules that follow (renew early, re-claim
  after a pulse, never read rc125 as a lease event). Done-when: measured evidence
  table (row ids + timestamps, or an explicit not-in-repo label where the hub note is
  not in this checkout); >=5 dated sources inside their age thresholds; a ranked
  recipe whose first item is do-this-first. Only this file is created; the full
  pytest suite stays green.
- BEST: reuse-after-audit, then research only the gap. The neighbouring studies already
  own the design questions: git30 (`studies/git30-stale-claim-expiry-handling-1210.md`)
  designs safe expiry (predicate, incumbent check, fence, bounded re-delivery) on the
  fleet's existing 60-minute horizon, and git40
  (`studies/git40-burst-pickup-recovery-1210.md`) designs pickup recovery and already
  records "Fleet mapping today has no lease" at `:70`. The gap this row studies is
  narrower and later: **observed burst practice on 2026-12-10** - hub-side flips at
  lease lapse, pulse flips on a live seat (git15), and rc125 retries clustering at
  those boundaries - measured against the constants the burst client actually runs
  (`burst/supervisor.py`). Fleet first, external sources only for the lease semantics
  the fleet does not hold.
- DATA: baseline before edits on this base: `python3 -m pytest -q` =
  `4204 passed, 4 skipped, 206 xfailed in 168.61s` (run by this builder, before the
  first edit). Reference date for age classes is the study date above. Thresholds per
  the fleet study-dating spec (`tools/study_freshness_check.py:4-8,30`): tool/model/API
  sources older than 60 days are stale, method sources older than 2 years are stale.
  Hub row notes are **not in this checkout**: grep for `22:32:51` returns 0 matches,
  and the absence is recorded in-tree at `studies/ready-proof-taxonomy-1210.md:90`
  (<-> "This clone carries no board database export") and
  `studies/landing-merge-conflicts-1210.md:98` ("not present in this repo"). Every
  hub-side number below is therefore labelled brief-relayed (source: this row's fill8
  brief, whose context date is 2026-12-10) and is never presented as recomputed.
  In-tree numbers are file reads on this base on the study date.
- PLAN: (1) reader sweep of the claim/lease/rc125 machinery with file:line evidence;
  (2) verify the two load-bearing external lease semantics (Redis min-idle claim,
  SQS visibility) against current docs; (3) write this file; (4) checker sub-agent
  re-runs the brief CHECK, the freshness check and the full suite; (5) hold each
  done-when line against the file and fix gaps; (6) commit only this file.
- DONE-10/10: file exists and is non-empty;
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/claim-lease-lifecycle-1210.md` >= 5;
  freshness check exits 0 with every dated source inside its age class; recipe scores
  >=3 options on stated criteria with a named winner and a first executable step;
  `git status` shows only this studies file; full suite green; READY line names the
  branch and the per-seat CHECK output.

## Question

A burst claim has a lifecycle: a seat lists rows, claims one, works it inside one
turn, and the claim ends when the row is done, the seat dies, or the lease lapses.
On 2026-12-10 that lifecycle became visible on the hub board in three forms: a
standing row flipped `claimed` -> `todo` at 22:32:51Z when its lease lapsed, seat
git15's rows pulsed `claimed` -> `todo` (and back), and rc125 no-change retries
clustered at the same boundaries (neighbouring fill8 allocations record rc125 retry
waves at 22:20Z and rc125/rc1 push retries 22:20-22:38Z).

The question: **what does the claim lease actually do in burst practice, and what
should a leader and a seat do at each flip?** Concretely: which clock ends a claim
(the turn budget, the stall cut, the stale horizon, or the hub lease), why does a
lease boundary produce retry traffic, what a pulse flip means when the holder is
still alive, and the ranked rules - renew early, re-claim after a pulse, read rc125
correctly - that keep one row from being worked twice or lost.

In scope: the burst claim lifecycle (list -> claim -> work -> flip/lapse -> re-claim),
the four repo constants that bound it, rc125 as the boundary retry signal, and
leader/seat rules executable today. Out of scope: designing the expiry mechanism
(git30 owns it, cited not duplicated), hub code itself (not in this repo), and
push-failure forensics (git22's fill8 row owns rc1 push evidence).

## Prior work read (fleet first, before any external search)

Read on this base on 2026-12-11, with file:line evidence:

1. **The claim call has no lease**: `burst/supervisor.py:92-93` posts
   `POST /api/v2/tasks/{rid}/claim` with `{'agent', 'by'}` only - no TTL, no renew
   field. Grep for `renew|keepalive|lease|expire` in `burst/supervisor.py` finds no
   renewal path (only `TimeoutExpired` at `:163`).
2. **Who may be claimed**: `CLAIM_STATUS = ('todo', 'open')` (`:37`); the loop claims
   only in that state (`:523`) and lists its own `todo/open/claimed` rows (`:36`,
   `:74-83`). A row already `claimed` is worked again by its owner without a new
   claim call; a flip back to `todo` is what makes the next loop iteration claim it
   again (`:523-525`). That flip/re-claim pair is the pulse, mechanically.
3. **The turn bounds**: `AGENT_S = 60*60` (one 3600 s turn, `:33`),
   `ROW_MARGIN_S = 5*60` (`:34`), a row starts only with `AGENT_S + ROW_MARGIN_S`
   left in the job (`:492`). Derived: a single turn can legitimately hold a row for
   3600 s.
4. **The stall cut (rc125)**: `STALL_S = 7*60` (`:35`); `run_agent` kills a turn
   after that long with no new output and no session-store write (`:126-165`), rc 124
   past budget else rc 125 (`:158-159`). `door_failed` classes rc 124/125 as the
   door's fault, "with no change" (`:337-342`); that (seat, key) is cooled for
   `HANG_COOL_S = 3*60*60` (`:38`, applied `:421`); with no commit ahead the seat
   notes "no change ... the row stays open for the lead" and returns `nothing`
   (`:436-439`). rc125 is a hung-turn cut, not a lease event in this code.
5. **Retry bound**: a row is tried at most twice per (id, newest FIX, brief_rel)
   (`:502-504`); `tries` resets only when that key changes. Seat-side retries at a
   lease boundary are therefore capped at 2 per FIX - a third pulse implies a new
   FIX, a new brief, or another seat/leader, never this loop alone.
6. **Unclaimed work**: on claim HTTP 403 the seat sets `may_claim = False` and works
   rows unclaimed (`:526-532`, CLAIM-403, run 48536450204) - so a `todo` row being
   worked is not proof nobody holds it.
7. **The stale horizon (reporting only)**: `report(..., stale_claim_min=60)`
   (`superleader/status.py:429-440`) flags `claimed` rows whose newest-note age
   exceeds 60 min (`:470-484`) = 3600 s, the same horizon as the turn budget;
   `superleader/zombie.py:45-49` uses `3600.0` s of silence for the same reason. No
   code releases on it. Derived ages: stall cut 420 s < stale horizon 3600 s =
   turn budget 3600 s < hang cool 10800 s (3x the horizon).
8. **The exclusive-claim fence that does exist**:
   `superleader/sqlite_board.py:314-348` - `BEGIN IMMEDIATE`, a different holder is
   refused (`BoardError` 409, `:332-335`), the same holder re-claiming is a no-op
   that writes nothing (`:336-343`). Same-holder re-claim after a pulse is therefore
   safe on the sqlite board by construction; hub semantics for a repeated claim are
   not in this repo and are not assumed below.
9. **Neighbouring studies (cited, not duplicated)**: git30 designs the safe-expiry
   protocol on this same 60-minute horizon and records that no module enforces it
   (`studies/git30-stale-claim-expiry-handling-1210.md:77-80,166-170`); git40 records
   "Fleet mapping today has no lease" and proposes a soft lease as follow-up
   (`studies/git40-burst-pickup-recovery-1210.md:70,112`); git31 constrains takeover
   to be note-driven and never a silent steal
   (`studies/git30-stale-claim-expiry-handling-1210.md:111-115` summarises it; the
   constraint is preserved by every rule below).
10. **What is absent**: grep `22:32:51|21:37:54` over the checkout returns 0 matches;
    `pulse` returns no mechanism (only `impulse` in an unrelated study); no
    `agent-table`/`free-leaders` artifact is checked in. The hub-side flip times
    exist only in the fill8 brief that allocates this row.

Gap researched externally: the lease semantics of a flip - what may be taken over
after how much idle time, how a claim is extended while work continues, and how
repeated takeovers are counted. Covered by the dated sources below.

## Evidence

### Hub-side events (brief-relayed; hub notes are not in this checkout)

Source for every row in this table: the fill8 brief allocating this study (row
`t_26121023423633978b`, seat git35) and its neighbouring allocations in the same
brief. Context date 2026-12-10. Timestamps are as given in the brief; where the
brief names no row id, that absence is itself recorded - it is the measurement gap
the recipe closes.

| # | Event | Timestamp (brief) | Row / seat named in brief | In this checkout? |
|---|---|---|---|---|
| E1 | Standing row flipped `claimed` -> `todo` at lease lapse | 2026-12-10 22:32:51Z | none ("standing row") | No - grep `22:32:51` = 0 |
| E2 | git15 rows pulsed `claimed` -> `todo` (repeated flips) | 2026-12-10 (no times given) | seat git15 | No - no pulse record |
| E3 | rc125 retry waves | 2026-12-10 22:20Z (git11 allocation) | burst-wide | No - mechanism only (`supervisor.py:35,158-159`) |
| E4 | rc125/rc1 push retries | 2026-12-10 22:20-22:38Z (git22 allocation) | git1/git15 originals (git22 topic) | No |
| E5 | 48-row claim flip wave | 2026-12-10 21:37:54-21:38:46Z (git11 allocation) | 48 rows | No |
| E6 | Landing wave, 11 landed | 2026-12-10 22:43-23:34Z (brief Intent) | fleet-wide | No |

### In-repo mechanism (measured on this base, dated 2026-12-11 reads)

| Constant / behaviour | Value | Evidence |
|---|---|---|
| One agent turn budget | 3600 s (`AGENT_S = 60*60`) | `burst/supervisor.py:33` |
| Row start margin | 300 s (`ROW_MARGIN_S = 5*60`); row starts only with 3900 s left | `burst/supervisor.py:34,492` |
| Stall cut -> rc125 | 420 s no output + no store write (`STALL_S = 7*60`) | `burst/supervisor.py:35,126-159` |
| rc124/125 = door fault, no change | cooled 10800 s (`HANG_COOL_S = 3*60*60`) | `burst/supervisor.py:38,337-342,421` |
| Stale-claim horizon (report only) | 60 min = 3600 s newest-note age | `superleader/status.py:429-440,470-484` |
| Silence horizon (same value, by comment) | 3600 s | `superleader/zombie.py:45-49` |
| Empty-queue poll / idle end | `NAP_S = 60` s / `IDLE_S = 1200` s | `burst/supervisor.py:31-32` |
| Seat retries per (row, FIX, brief) | at most 2 | `burst/supervisor.py:502-504` |
| Claim payload (no TTL/renew field) | `{'agent', 'by'}` | `burst/supervisor.py:92-93` |
| Claimable statuses | `todo`, `open` only | `burst/supervisor.py:37,523` |
| Same-holder re-claim (sqlite board) | no-op, writes nothing; other holder -> 409 | `superleader/sqlite_board.py:331-343` |

Derived intervals (arithmetic on the values above, shown so they can be re-run):
stall cut 420 s is 1/8.57 of the 3600 s turn; the stale horizon equals the turn
budget exactly (3600 s = 3600 s); hang-cool 10800 s = 3 x 3600 s; a row may start
only with 3900 s (= 3600 + 300) left in the job.

## Sources

Reference date for age classes: the study date at the top of this file. Thresholds:
tool/API = 60 days, method = 2 years, exactly-at-threshold is fresh
(`tools/study_freshness_check.py:4-8,30`). Sources 1-2 were verified against current
documentation on the study date; sources 3-7 are carried from the git30 study on this
base, where they were read live on 2026-12-10
(`studies/git30-stale-claim-expiry-handling-1210.md:132-140`), and are cited for the
same lease semantics, not re-derived.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Redis Streams consumer groups: `XPENDING`, `XCLAIM` min-idle-time, `XAUTOCLAIM`, idle reset and delivery counter on claim | 2026-12-11 | https://redis.io/docs/latest/develop/data-types/streams/ | tool (60d) | A pending entry may be taken over only after min-idle-time; claiming resets the idle clock and increments the delivery counter, so a second simultaneous claimer fails and repeated takeovers are countable |
| 2 | Amazon SQS visibility timeout: expiry re-exposes the message, `ChangeMessageVisibility` extension and zero-release, 12-hour cap | 2026-12-11 | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html | api (60d) | Clock expiry as the silent-holder default; extend while working (heartbeat); explicit release by setting visibility to 0 |
| 3 | BullMQ stalled jobs: worker heartbeat while active, `maxStalledCount` default 1 | 2026-12-10 | https://docs.bullmq.io/guide/jobs/stalled | tool (60d) | The holder must keep signalling liveness; stalls past the bound fail permanently instead of cycling |
| 4 | etcd leases: grant with TTL, keepalive, revoke deletes immediately, expiry deletes | 2026-12-10 | https://etcd.io/docs/v3.5/tutorials/how-to-create-lease/ | tool (60d) | A lease is a TTL on authority: keepalive while working, revoke for immediate release, expiry only after silence |
| 5 | LeaseGuard: incumbency-preserving admission for privileged LLM agents (arXiv:2609.24077) | 2026-09-21 | https://arxiv.org/abs/2609.24077 | method (2y) | Expiry-only reclamation can expose a healthy incumbent after one missed renewal; check incumbent liveness at release time |
| 6 | Claim Plane: enforceable change intents and dynamic scope for parallel coding agents (arXiv:2607.21909) | 2026-07-24 | https://arxiv.org/abs/2607.21909 | method (2y) | Leases bound to monotonic fencing; fail closed on ambiguous authority |
| 7 | AI-Paging: lease-based execution anchoring (arXiv:2602.15286) | 2026-02-17 | https://arxiv.org/abs/2602.15286 | method (2y) | No lease, no execution; continuity must be make-before-break, evaluated under expiry |

## Foundational methods (not counted in the dated tally above)

- Proven identity, not an empirical claim: a claim is time-bounded authority over
  one row; expiry converts that authority back into availability; a lease is the
  record of the bound. A flip `claimed` -> `todo` is therefore availability being
  restored, never evidence the holder finished.
- AWS Builders Library, "Timeouts, retries, and backoff with jitter" (published
  2019-12-05): retry only when the dependency is healthy; jitter de-correlates
  retries. Carried from the sibling studies on this base (verified live there on
  2026-12-10); at a lease boundary the dependency being retried against is the
  claim, so the retry must be idempotent (source 1) or it manufactures pulses.

## Findings

1. **Four different clocks end four different things, and only one of them is a
   lease.** The stall cut (420 s, `supervisor.py:35`) ends a *turn* with rc125. The
   turn budget (3600 s, `:33`) ends a *row attempt* with rc124. The stale horizon
   (3600 s of newest-note age, `status.py:470-484`) ends nothing - it only flags a
   row for a reader. The hub lease (value not in this repo; flip observed at
   22:32:51Z, E1) ends the *claim*, returning the row to `todo`. Any sentence of the
   form "the lease expired, so rc125" or "rc125, so the claim lapsed" mixes two of
   these clocks and prescribes the wrong fix (H03: raise no time limit before
   reading which clock fired).
2. **The burst client never renews a claim, by construction.** It claims once at
   pickup (`:523-525`), then `run_row` runs synchronously inside the turn; the loop
   that could re-claim does not run again until the turn ends, and it claims only
   `todo`/`open` rows (`:37,523`). So within one turn there is no renewal call, no
   heartbeat note, and no TTL field (`:92-93`). If the hub TTL is shorter than a
   legitimate turn (3600 s), the flip *must* happen mid-work on a healthy holder -
   Finding 1 plus E2 is exactly that shape. If the hub TTL is longer than the turn,
   flips happen only after the turn ends. The brief gives no git15 flip timestamps
   (E2), so the TTL value cannot be recomputed from this checkout; the discriminator
   (flip during fresh session-store writes = TTL < turn; flip only after turn end =
   TTL > turn) is stated in the recipe so the next wave records it.
3. **A pulse is the flip/re-claim pair, and the seat side of it is already bounded.**
   Flip to `todo` -> next list shows the row claimable (`:74-83`) -> same seat claims
   again (`:523-525`) -> hub lease lapses again -> flip. The seat's own contribution
   is capped at 2 tries per (row, newest FIX, brief_rel) (`:502-504`), so pulses
   beyond 2 per FIX key are, mechanically, one of: a new FIX/brief resetting the key,
   a different seat claiming, or a leader flipping the row. Counting pulses without
   naming which of the three produced them cannot distinguish a short hub TTL from
   leader churn - E1/E2 name no row id, which is why this study flags the missing
   id + claim-start time as the first datum the next wave must record.
4. **rc125 retries at a lease boundary are two hazards superimposed, not one.**
   rc125 itself is the 420 s silence cut (`:35,158-159`), classed door-fault with a
   10800 s cool (`:337-342,421`); the no-change note then leaves "the row stays open
   for the lead" (`:436-439`). When that coincides with a lease lapse (E1 at
   22:32:51Z, E3 waves at 22:20Z), the row becomes `todo` at the same moment many
   seats retry - a wave (E5 shows filing waves of 48 rows in 52 s on this board).
   Retrying harder (raising the stall limit) treats the door hazard and worsens
   the lease hazard: a longer silent turn increases the chance the hub TTL lapses
   under a live holder. The hazards need opposite responses - change door/seat for
   rc125, renew/re-claim for the flip - which is why the ranked rules keep them
   separate.
5. **"Renew early" has a concrete in-tree form today, and a hub form tomorrow.**
   In-tree, the only liveness clock a seat controls is the newest-note age behind
   the stale flag (`status.py:470-484`): a progress note posted before 3600 s of
   note-age resets the measured age a leader reads. (It is *not* proven to renew
   the hub lease - no renew field exists client-side, `:92-93` - and this study does
   not claim it does.) Hub-side, sources 1-2/4 agree on the shape: extend while
   working (SQS `ChangeMessageVisibility`, etcd keepalive), release explicitly
   (visibility-to-zero / revoke), expire only after silence. The follow-up builder
   row for that shape is git30's recipe; this study adds the burst-practice trigger
   that makes it urgent: pulses on a live seat (E2).
6. **Re-claim after a pulse is safe only behind a liveness read.** Same-holder
   re-claim writes nothing on the sqlite board (`sqlite_board.py:336-343`) and a
   different holder is refused (409, `:332-335`), so the fence exists at claim time.
   What does not exist is a rule for *which* seat re-claims: if the original holder
   is live (fresh session-store write - the same signal `run_agent`'s `alive`
   callable reads at `:150-157`), a second seat claiming after the flip duplicates
   the work; if the holder is dead, nobody claiming wastes the row. LeaseGuard's
   measured warning is exactly this case (source 5): expiry alone can expose a
   healthy incumbent after a missed renewal. Read liveness live (H10), then claim.
7. **Boundedness already has a seat-side count; it needs a row-side one.** The
   2-tries cap (`:502-504`) bounds one seat. Nothing bounds flips across seats and
   FIXes - the row-side delivery counter all three queue sources share (source 1
   increments on claim, source 3 fails past `maxStalledCount`). git30 already
   decided `MAX_DELIVERIES = 2` with a park for the lead on its base
   (`git30...:298-302`); burst practice (E2/E3) is the evidence that the park is
   needed at the seat/leader level too, not only in the future lease module.

## Ranked recipe

### Criteria (stated before scoring)

Each option scores 1-5 (5 = best for this fleet), weighted as shown, reusing git30's
criteria on this base so the two studies score comparably. Finish line: rows worked
exactly once, by a live holder, to a passing verdict - a flip is never a result.

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Incumbent safety | 0.25 | A live holder can never lose its row to the expiry path |
| C2 Duplicate-work prevention | 0.20 | Two holders cannot both hold or both write the row |
| C3 Recovery time | 0.20 | Flipped row is re-claimed by a live seat within ~2 poll cycles |
| C4 Boundedness | 0.15 | Pulses/retries per row are counted and parked, not cycled |
| C5 Repo-local executability | 0.10 | Doable by leader/seat behaviour or this repo's code today, no hub change |
| C6 Evidence / audit | 0.10 | Every flip, claim and park names row id, times and the liveness read |

### Options scored

| Option | C1 (0.25) | C2 (0.20) | C3 (0.20) | C4 (0.15) | C5 (0.10) | C6 (0.10) | Weighted total |
|---|---|---|---|---|---|---|---|
| A. Note-heartbeat renewal + liveness-gated re-claim + pulse counting (leader/seat rules, today) | 5 | 5 | 4 | 4 | 5 | 5 | 4.65 |
| B. Hub TTL aligned above the turn budget + a renew endpoint (follow-up builder row, hub-side) | 5 | 5 | 5 | 4 | 1 | 4 | 4.35 |
| C. Report-only status quo (stale list for the lead; git30's option E) | 4 | 5 | 1 | 1 | 5 | 2 | 3.05 |
| D. Clock-only flip acceptance: treat every flip as normal, rely on 2-tries cap | 2 | 2 | 4 | 2 | 5 | 2 | 2.70 |

Weighted totals recomputed from the table (A: 1.25+1.00+0.80+0.60+0.50+0.50 =
4.65; B: 1.25+1.00+1.00+0.60+0.10+0.40 = 4.35; C: 1.00+1.00+0.20+0.15+0.50+0.20 =
3.05; D: 0.50+0.40+0.80+0.30+0.50+0.20 = 2.70). Rationale, tied to findings: A earns
C1/C2=5 because re-claim is gated on a live liveness read and same-holder re-claim
is a no-op behind the 409 fence (Findings 6, prior work 8); it loses C3 by one
because notes are coarser than a renew call. B is the strongest protocol on paper
(C3=5: TTL above 3600 s makes mid-turn pulses impossible, Finding 2) but scores
C5=1 because the claim endpoint and its TTL live hub-side, outside this repo
(prior work 10) - it cannot be the first move from here. C is safe only by inaction
(git30 Finding 1). D is the measured hazard: it accepts Finding 4's superimposed
waves as normal and lets a short hub TTL duplicate work under live holders.

### Winner

**Option A - note-heartbeat renewal plus liveness-gated re-claim, with pulse
counting - do first. Option B filed as the follow-up builder row.** A's rules need
no board field and no hub change, so they apply to the next flip (E1's shape will
recur); B remains the correct end state once the hub exposes TTL/renew, and A is
the behaviour B's client side will need anyway (a renew call is still placed by
the seat, gated by the same liveness read).

### Ranked leader/seat rules (first item = do this first)

- R1. **Renew early by note.** A seat holding a row posts a progress note before
  its newest-note age reaches the stale horizon (3600 s, `status.py:470-484`) -
  in practice well before, with the turn budget (3600 s, `supervisor.py:33`) as the
  outer bound. This resets the measured age a leader reads; it does not claim to
  renew the hub lease (no renew field client-side, `:92-93`).
- R2. **Re-claim after a pulse only after a live liveness read.** If a held row
  flips `claimed` -> `todo`: read the holder's liveness live first (session-store
  freshness, the `alive` signal at `supervisor.py:150-157`; zombie classification
  at `superleader/zombie.py:45-49`). Holder live -> the *same* seat re-claims
  (no-op same-holder, `sqlite_board.py:336-343`) and notes the pulse with both
  timestamps. Holder dead/absent -> leader releases and re-routes by score
  (prescriptive S06, `burst/KIT_PREAMBLE.txt` via git30 prior work; `queue.rank`)
  - never a silent steal from a live holder.
- R3. **Read rc125 as a stall cut, never as a lease event, and never answer it by
  raising a limit alone.** rc125 = 420 s without output or store write
  (`supervisor.py:35,158-159`), door-fault with a 10800 s cool (`:38,421`): move to
  the next door/seat, keep the no-change note (`:436-439`) as the record. Raising
  `STALL_S` lengthens silent turns and *increases* mid-turn lease lapses (Finding 4).
- R4. **Count flips per row; park at the bound.** Leader notes each pulse
  (row id, flip time, claim-start time - the datum E1/E2 lacked); at
  `MAX_DELIVERIES = 2` flips (git30's decided bound) the row parks for the lead
  instead of cycling. The seat-side 2-tries cap (`:502-504`) does not cover pulses
  from other seats/FIXes (Finding 3).
- R5. **File the hub-side follow-up (option B):** hub TTL strictly greater than the
  3600 s turn budget (derived bound, prior work 3/7) or a renew endpoint the burst
  client calls from its existing `alive` check (`:150-157`); record per flip:
  row id, claim start, flip time, holder liveness - enough to recompute the TTL
  exactly instead of bounding it.

### First executable step (this cycle, no code change)

At the next `claimed` -> `todo` flip, the leader posts one note on the row naming:
row id, claimed-at time, flip time, and the holder's live-read liveness (fresh or
absent). That single note makes R1/R2/R4 measurable and converts E1's unnamed
"standing row" into a recomputable TTL (flip minus claim start). Cost: one note.

## Measurable check

Targets are protocol targets (to be produced by the next wave's notes), not results
claimed by this study - the hub-side inputs are not in this checkout (prior work 10):

| Measure | Target | Why this number |
|---|---|---|
| duplicate_holders (two seats holding/writing one row after a flip) | 0 | The 409 fence + R2's liveness gate (Finding 6) |
| flips_without_row_id_and_times (flip notes naming row, claim start, flip time) | 0 | E1/E2 lacked exactly this; without it the TTL is unrecomputable |
| flip_to_reclaim (flip -> re-claimed by a live seat) | <= 2 poll cycles (<= 120 s at `NAP_S = 60`) | git40's recovery target on this base; slower is the status quo (C3) |
| releases_of_live_holders (false expiries) | 0 | Source 5's measured hazard; R2's live read is the guard |
| pulses_past_bound (rows flipped more than `MAX_DELIVERIES = 2` times unparked) | 0 | R4; sources 1/3 bound re-delivery the same way |
| rc125_notes_naming_stall (rc125 no-change notes that name the 420 s stall cause) | all | Finding 4: the two hazards must stay separable in the record |

## Risks and open questions

- **The hub TTL value is unknown from this checkout.** E1 gives one flip time
  (22:32:51Z) with no claim start and no row id; E2 gives pulses with no times.
  Every TTL statement above is therefore a derived bound (turn budget 3600 s,
  prior work 3/7), not a measurement. R5's per-flip note is what closes this.
- **Hub same-holder re-claim semantics are unverified.** The no-op guarantee is
  measured on the sqlite board (`sqlite_board.py:336-343`); the hub endpoint
  (`supervisor.py:92-93`) is outside this repo. R2 assumes only that a *different*
  holder must not win silently - if the hub refused same-holder re-claims too, the
  seat-side symptom would be pulses with no successful re-claim note; watch for it.
- **Unclaimed work (CLAIM-403, `:526-532`) blurs flip reading:** a `todo` row may
  already be worked unclaimed, so a flip is availability restored, not proof of
  idleness. R2's liveness read, not the status word, decides.
- **Note-heartbeat (R1) renews the in-tree stale clock only.** It must not be
  recorded as renewing the hub lease; conflating the two would hide a short hub
  TTL behind healthy-looking notes (Finding 5).
- **Clock skew:** ages are computed from note timestamps the holder's clock wrote
  (git30 Risks). The liveness read mitigates it; board-side event times would fix
  it properly and are a backend change, not a client change.

## Row handoff note

- Prior work reused (file:line above): the burst claim/loop/stall machinery
  (`burst/supervisor.py`), the stale horizon (`superleader/status.py`), the silence
  horizon (`superleader/zombie.py`), the 409/no-op claim fence
  (`superleader/sqlite_board.py`), and the neighbouring studies git30 (safe-expiry
  design + decided `MAX_DELIVERIES = 2`), git40 (pickup recovery, no-lease finding),
  git31 (note-driven takeover constraint).
- Gap studied (not duplicated): burst practice on 2026-12-10 - expiry flips, git15
  pulse flips, rc125 at lease boundaries (E1-E6) - against the client's own
  constants, with the hub-side unknowns labelled rather than filled in.
- External lease semantics verified on the study date (sources 1-2) and carried
  from git30's live reads on 2026-12-10 (sources 3-7).
- First executable step: R1-R4 as leader/seat behaviour at the next flip (one note,
  above); option B as a follow-up builder row.
- Only file changed: `studies/claim-lease-lifecycle-1210.md` (new).

## FILES

studies/claim-lease-lifecycle-1210.md (new)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/claim-lease-lifecycle-1210.md` (mechanical floor: >= 5 dated lines)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/claim-lease-lifecycle-1210.md` (must exit 0)
CHECK (suite): `python3 -m pytest -q` (full suite stays green; this row adds no code)

## CHECK output

Run by the checker sub-agent on 2026-12-11 (each exit 0, pasted in substance;
the grep count is the value measured before this section was appended):

- brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`: 26 lines (floor 5)
- freshness `python3 tools/study_freshness_check.py <file>`: exit 0, dated=8,
  no STALE lines (oldest dated source is a 2026 method source, inside 2 years)
- suite `python3 -m pytest -q`: `4204 passed, 4 skipped, 206 xfailed in 145.21s`
  (baseline before this file: 4204 passed, 4 skipped, 206 xfailed in 168.61s)

Base HEAD at write time: 2804a73 (parent commit, not this row's sha).
Branch: burst/t_26121023423633978b.
