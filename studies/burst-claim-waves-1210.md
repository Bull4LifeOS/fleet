# Burst claim waves: when todo rows flip to claimed in waves, lease lengths, and filing timing

Study date: 2026-12-10
Row: t_261210234226c0ab92 (SL-GOAL study, git11 replacement, fill8/cycle46). Slug:
`burst-claim-waves-1210`, seat git11.
Thresholds applied: tools/APIs dated after 2026-10-11 (60 days), methods dated after
2024-12-10 (2 years), proven math any age with its date named.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/burst-claim-waves-1210.md` answering one question end to
  end: what the timestamps show about when todo rows flip to claimed in waves (brief
  examples: the 48-row flip 2026-12-10 21:37:54-21:38:46Z, the 2026-12-10 22:20Z rc125
  retry waves), what lease lengths actually govern a claim, and what a leader should
  expect after filing. Done-when: measured evidence table with row ids + timestamps,
  >=5 dated sources in the brief's date classes, and a ranked conclusion/recipe whose
  first item is "do this first"; only this one studies file changes.
- BEST: reuse-after-audit of fleet material, research only the gap. Nearest
  predecessors read first: `git31-queue-claim-latency-1210` (row-side latency, no
  lease/TTL in the client, recovery must be note-driven not time-driven),
  `git2-burst-claim-fairness-refresh-1210b` (same-tick burst race on the 60 s tick),
  `git4-burst-restart-detection-1210` (claim-wave detector: fresh runner claims first
  rows ~5 s apart after a quiet period), `git30-stale-claim-expiry-handling-1210`
  (the 60-min stale horizon is reporting only; no release mechanism exists), plus the
  brief-named `lander-fix-taxonomy` (git7 fill12), `ready-proof-quality` (git9
  round3), `dispatch-snapshot-timing` (git40 fill12), `s03-readypatch-pattern`
  (git49 fill2) and `preamble-reach` (git40 round1). The gap this study owns: the
  *wave decomposition* of hub timestamps (restart wave vs same-tick poll wave vs
  door-stall cascade) and the filing rule that follows. Claim-lease lifecycle detail
  is sibling git35's allocation (`claim-lease-lifecycle-1210`); only the lengths
  that shape waves are measured here.
- DATA: baseline before edits on this base `python3 -m pytest -q` = 4204 passed,
  4 skipped, 206 xfailed (87.57 s, measured by the builder 2026-12-11). Evidence
  classes, kept separate throughout: (1) brief-supplied hub aggregates cited on row
  t_261210234226c0ab92 — hub row notes and artifacts are NOT in this clone
  (`tests/test_dispatch_snapshot_timing.py:88-94`, `studies/ready-proof-taxonomy-1210.md:36-37`),
  so those aggregates are labelled "brief-supplied, not re-verifiable in-tree" and
  every derived number is labelled derived; (2) in-tree code constants read live
  2026-12-10 (`burst/supervisor.py`, `superleader/status.py`, `superleader/zombie.py`,
  `superleader/sqlite_board.py`); (3) dated external sources in the table below.
  Reference date for age classes is the study date above.
- PLAN: (1) reader sweep of claim/wave/lease machinery with file:line evidence;
  (2) arithmetic on the brief's wave timestamps (span, rate, per-runner bound);
  (3) write this file; (4) checker sub-agent re-runs the brief CHECK, the freshness
  tool and the full suite; (5) hold each done-when line against the file, fix gaps,
  commit only this file (the pre-existing harness edit to `opencode.json` is left
  untouched and uncommitted).
- DONE-10/10: file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/burst-claim-waves-1210.md` >= 5
  (mechanical floor); evidence table carries row ids + timestamps with provenance
  labels; >=5 dated sources inside their age classes (freshness tool exit 0);
  ranked recipe with a named do-first item; full suite green; `git status` shows
  only this studies file added by this row.

## Question

When a leader files todo rows on the hub board, when do they flip to `claimed`, in
what shapes, and governed by which clocks? Concretely: (a) decompose the brief's
waves — 48 rows flipping 2026-12-10 21:37:54-21:38:46Z and the 2026-12-10 22:20Z
rc125 retry waves — into mechanisms the code can produce; (b) state every lease-like
length that actually governs a claim (pole cadence, turn budget, stall cut, door
cool-down, stale horizon) and whether it is enforced or only reported; (c) give the
leader a ranked filing-timing rule: what to expect after filing, and when filing
earlier or later changes the outcome.

## Prior work read first (fleet first)

1. `studies/git31-queue-claim-latency-1210.md:26-32,108-114,142-147` — polling
   floor `NAP_S=60`; a busy seat does not poll until its turn ends
   (`AGENT_S=3600`); "No lease/TTL is visible in the client; a claim is permanent"
   and no stuck-claim recovery exists. Row side of latency; no wave decomposition.
2. `studies/git2-burst-claim-fairness-refresh-1210b.md:60-65,95-98` — every seat
   wakes on the same 60 s tick (`NAP_S=60`, `burst/supervisor.py:32`), computes the
   same ranked list, and the atomic claim is first-call-wins: a burst degenerates
   to a process race. Cross-seat order inside one tick; cadence source of waves.
3. `studies/git4-burst-restart-detection-1210.md:19,34,63,106` — a redispatched
   runner starts seats ~5 s apart (startup stagger) right after a quiet period;
   detector: a claim wave is k>=3 seats' first claims within `5s*k` after quiet
   >15 min. Restart shape of a wave.
4. `studies/git30-stale-claim-expiry-handling-1210.md:71-80,166-170` — stale-claim
   reporting at `stale_claim_min=60` (`superleader/status.py:429,440`) and
   `DEFAULT_SILENCE_LIMIT_SECONDS=3600.0` (`superleader/zombie.py:45-49`) are the
   same one-hour horizon; "no module enforces it"; no expiry/release mechanism
   exists in backends or lanes (`:116-120`). Lease-length facts for this study.
5. `tests/test_dispatch_snapshot_timing.py:225-230,242-254,269-286` (dispatch-
   snapshot-timing, git40 fill12) — idle burst <=60 s, busy burst <=3600 s, lead
   one-and-done without `--every`; board is fresh per call.
6. `burst/supervisor.py:31-40` — the governing constants: `IDLE_S=1200`,
   `NAP_S=60`, `AGENT_S=3600`, `ROW_MARGIN_S=300`, `STALL_S=420`,
   `HANG_COOL_S=10800`, `PER_RUNNER=10`.
7. `burst/supervisor.py:92-93,520-532` — claim is one POST `/claim`, gated on
   status in `CLAIM_STATUS=('todo','open')` (`:37`); on CLAIM-403 the seat sets
   `may_claim=False` and works its rows unclaimed (precedent quoted at `:529-531`:
   run 48536450204, "the 222 rows the burst finished were all worked unclaimed").
8. `burst/supervisor.py:126-168,337-342,406-422` — rc125 = `STALL_S` seconds with
   no new output and no session-store write (`:158-159` assigns 125 when not past
   budget); `door_failed(125)` is True (`:340-341`); the door+key cools for
   `HANG_COOL_S` (3 h) on that runner (`:421`), and the row walk continues to the
   next door (`:406-422`), capped at `ATTEMPTS=6` (`:215`).
9. `burst/supervisor.py:500-504,537-538` — a row is tried at most twice per
   (row, newest FIX, brief_rel) key, in-process only; a fresh process loses the
   `tries` map (git4 prior work 6).
10. `superleader/sqlite_board.py:314-348` — atomic `BEGIN IMMEDIATE` claim; second
    holder refused 409; same-holder re-claim is a silent no-op; no expiry field.

**Gap, stated once:** prior work holds the poll floor, the same-tick race, the
restart detector and the unenforced stale horizon separately. Nothing decomposes a
hub wave timestamp into which mechanism produced it, bounds a wave per runner, or
turns that decomposition into a filing rule. The 48-row and 22:20Z aggregates exist
only as brief-supplied hub evidence (row t_261210234226c0ab92); the hub notes that
would enumerate their row ids are not in this clone.

## Measured evidence

Derived arithmetic is labelled (D); everything else is read live from the cited
file:line or carried from the brief with its provenance. "Row" below means hub row
id where one is named; aggregates the brief gives without ids are not given ids here.

| # | Source (row id / artifact) | Timestamp(s) | Measure | Provenance |
|---|---|---|---|---|
| E1 | Brief of row t_261210234226c0ab92, git11 allocation | 2026-12-10 21:37:54Z-21:38:46Z | 48 rows flip todo->claimed; span 52 s (D); 0.92 rows/s (D); mean interval 1.11 s if evenly spaced (D, not an observed inter-arrival) | brief-supplied aggregate; hub notes not in clone, individual ids not enumerated — not re-verifiable in-tree |
| E2 | Brief of row t_261210234226c0ab92, git11 allocation | 2026-12-10 22:20Z | rc125 retry waves (no count given in brief) | brief-supplied; mechanism measured in code (E5) |
| E3 | Brief of row t_261210234226c0ab92, fill8 intent | 2026-12-10 22:43Z-23:34Z | landing wave: 11 landed; 8 seats (git11/14/22/28/30/35/37/49) left with zero open goals | brief-supplied context |
| E4 | `burst/supervisor.py:529-532` comment (engine 12-10) | run 48536450204 (no clock time in comment) | 222 rows worked unclaimed after CLAIM-403; seat sets `may_claim=False` and continues | in-tree code comment |
| E5 | `burst/supervisor.py:126-131,158-159,340-341,421` | stall cut at `STALL_S=420` s (`:35`); door cool 10800 s (`:38`) | rc125 seats cut after 420 s of no output/no store write, cool that door+key 3 h on the runner, walk to next door (<=6 attempts, `:215`) | in-tree code, read 2026-12-10 |
| E6 | `burst/supervisor.py:130-131` docstring; `studies/git31-queue-claim-latency-1210.md:33-36` | 2026-12-09 08:36Z-12:20Z | 50 burst seats each burned 3600 s on a door stuck in a 429 retry; timeout read as "no change" | in-tree docstring |
| E7 | `burst/supervisor.py:31-40,578-587` | constants, engine 12-10 | `NAP_S=60`, `IDLE_S=1200`, `AGENT_S=3600`, `PER_RUNNER=10`; seats start 5 s apart (`time.sleep(5)`, `:587`), so one runner's first-to-last seat start spans 45 s (D: 9x5) | in-tree code |
| E8 | `superleader/status.py:429,440,483`; `superleader/zombie.py:45-49` | constants | stale-claim horizon 60 min / silence limit 3600 s — reporting/classification only, no release (`studies/git30-stale-claim-expiry-handling-1210.md:166-170`) | in-tree code |
| E9 | `burst/supervisor.py:500-504,537-540` | in-process | at most 2 tries per (row, newest FIX, brief_rel); after a worked row the idle clock resets (`:540`) | in-tree code |

Per-runner bound (D, from E7): one runner fields 10 seats starting at 0,5,...,45 s;
each seat claims at most one row before starting work on it (`:520-533`), so a
single runner can contribute at most 10 first-claims inside the E1 window's first
45 s. 48 flips in 52 s therefore cannot be one runner serially claiming: it needs
several runners starting together (redispatch wave) and/or many already-idle seats
whose 60 s poles land in the same tick (E7 + git2:60-65). It does not need, and the
arithmetic does not support, one seat claiming 48 rows one after another.

## Sources

Reference date: the study date at the top of this file. Tool/API rows were verified
live by the sibling study git30 on 2026-12-10 and are carried here with that
provenance (not re-fetched); method rows carry their publication dates.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Redis Streams consumer groups: `XPENDING`/`XCLAIM` min-idle-time, `XAUTOCLAIM`, delivery counter (via git30, verified live there) | 2026-12-10 | https://redis.io/docs/latest/develop/data-types/streams/ (`studies/git30-stale-claim-expiry-handling-1210.md:134`) | tool (60d) | A takeover claim needs measured idle time and resets the idle clock — the pattern a real lease would need; the fleet has the idle horizon (E8) but no takeover |
| S2 | BullMQ stalled jobs: worker heartbeat, `maxStalledCount` default 1 (via git30, verified live there) | 2026-12-10 | https://docs.bullmq.io/guide/jobs/stalled (`studies/git30-stale-claim-expiry-handling-1210.md:135`) | tool (60d) | Stall detection is heartbeat-based with a bounded stall count — maps to the fleet's rc125 cut + 2-tries cap (E5, E9) |
| S3 | Amazon SQS visibility timeout: expiry re-exposes, extension while working, DLQ after repeated failure (via git30, verified live there) | 2026-12-10 | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html (`studies/git30-stale-claim-expiry-handling-1210.md:136`) | api (60d) | Clock expiry only works with a heartbeat extension and a dead-letter bound; neither exists on the hub claim today |
| S4 | etcd leases: grant TTL, keepalive, revoke, expiry deletes attached keys (via git30, verified live there) | 2026-12-10 | https://etcd.io/docs/v3.5/tutorials/how-to-create-lease/ (`studies/git30-stale-claim-expiry-handling-1210.md:137`) | tool (60d) | TTL-on-authority semantics: keepalive while working, revoke for immediate release, expiry as the silent-death default |
| S5 | LeaseGuard: incumbent-preserving admission for privileged LLM agents (arXiv:2609.24077; via git30) | 2026-09-21 | https://arxiv.org/abs/2609.24077 (`studies/git30-stale-claim-expiry-handling-1210.md:138`) | method (2y) | Expiry-only reclamation can expose a healthy incumbent after a missed renewal — why the fleet's unenforced horizon must not become a bare TTL |
| S6 | Claim Plane: enforceable change intents, leases plus monotonic fencing tokens for parallel coding agents (arXiv:2607.21909; via git30) | 2026-07-24 | https://arxiv.org/abs/2607.21909 (`studies/git30-stale-claim-expiry-handling-1210.md:139`) | method (2y) | Atomic admit + fencing is the shape a future claim log/lease must take; wave counting today has neither |
| S7 | This repo: `burst/supervisor.py` constants, claim path, rc125 path, CLAIM-403 path | 2026-12-10 | burst/supervisor.py:31-40,92-93,126-168,337-342,406-422,500-533,578-587 (local) | method (2y) | Every governing length in E5/E7/E9 and the 222-row precedent E4, read live on the study date |

Recent sources inside thresholds: S1-S7 = 7 sources.

## Foundational methods (not counted in the dated tally above)

- AWS Builders Library, "Timeouts, retries, and backoff with jitter" (published
  2019-12-05): capped exponential backoff plus jitter, because uniformly retrying
  clients keep an overloaded dependency down. Proven practice, any age with date
  named. It is the reason the 22:20Z-style synchronized rc125 cascade (E2/E5) is a
  thundering-herd shape, not independent bad luck per seat.
- Proven identity, not an empirical claim: a wave is a cluster of claim events
  whose inter-arrival times are shorter than the pole cadence that normally spaces
  them. If claims arrive faster than `NAP_S=60` spacing can explain for idle seats,
  a second mechanism (shared restart, shared tick, or shared door failure) must be
  present. Definitions instantiate the decomposition below; they make no dated
  empirical claim.

## Findings

1. **Three mechanisms produce every wave shape the timestamps show, and they are
   separable by their clocks.** (a) *Restart wave*: a redispatched runner starts
   seats 5 s apart (`burst/supervisor.py:587`), 10 per runner (`:40`), so
   first-claims cluster at ~5 s spacing per runner after a quiet period (git4:19,63).
   (b) *Same-tick pole wave*: idle seats re-ask every `NAP_S=60` s (`:32,518`) and
   all compute the same list, so one filing can be claimed by the fastest process
   in the tick and the rest collide or move on (git2:95-98). (c) *Door-stall
   cascade*: seats cut at rc125 after `STALL_S=420` s of silence (`:35,158-159`),
   cool the door 3 h (`:421`), and synchronously walk to the next door (`:406-422`)
   — a retry wave stamped ~420 s after the door went quiet, not a claim wave.
2. **The 48-row flip (E1) is a restart/pole wave across runners, not filing speed.**
   Span 52 s (D) with a per-runner bound of 10 first-claims (D, E7) means at least
   five runners' worth of seats, or idle seats on many runners whose poles
   coincided, claimed inside one minute. A leader filing 48 rows into a drained
   fleet and then redispatching runners should expect exactly this: the flip time
   measures runner start + first pole, not per-row claim latency. git31's
   median targets (<=1.0 min on a free seat) describe a seat already running.
3. **The 22:20Z rc125 waves (E2) read as mechanism (c), stamped by the stall
   clock.** rc125 fires at 420 s of no output and no store write (`:158-159`);
   `door_failed` then cools that door+key for `HANG_COOL_S=10800` s on the runner
   (`:38,421`) and the same row walk tries the next door, at most 6 attempts
   (`:215`). Seats that started turns together hit the stall together, cool
   together, and cascade together — jitter would de-correlate them (foundational
   method, 2019-12-05), today's code does not. The retry of the *row* is bounded
   separately: at most 2 tries per (row, newest FIX, brief_rel), in-process (E9);
   a fresh process resets that map, so a redispatch can re-try a row the old
   process had already exhausted (git4 prior work 6).
4. **No enforced lease governs a claim; four reported/clock horizons do.**
   Enforced in the client: pole 60 s, seat idle-end 1200 s, turn budget 3600 s,
   stall cut 420 s, ordinary door cool 900 s (`COOL_S`, `:215`), hang door cool
   10800 s, `BURST_ON` cache 600 s (`:463`). Reported only: the 60-min/3600 s
   stale horizon (E8) — a row can sit `claimed` past it indefinitely; recovery is
   a lead note/status act (git31:142-147, git30:158-170), never a client expiry.
   A leader must not expect a claimed row to free itself at 60 min.
5. **`claimed` status is not proof work started.** Under CLAIM-403 a seat works
   unclaimed and stops asking (`:526-532`); the precedent finished 222 rows that
   way (E4). The inverse also holds: same-holder re-claim is a silent no-op
   (`superleader/sqlite_board.py:336-339`), so a re-claim timestamp may not exist
   at all. Wave counting from hub status alone both under-counts working seats
   (403) and misses re-claims (no-op). Seat notes (`WAKE ... took ...`, loop path
   in git2:56-57) are the work-started evidence; status is the claim evidence.
6. **Filing-to-claim latency has two regimes and the wave hides the second.**
   Idle fit seat: first seen within one pole (<=60 s, E7) plus one hub list pass
   (three status queries + a full-row fetch per candidate, `:500-501`). All fit
   seats busy: no pole happens until a turn ends, up to `AGENT_S=3600` s (git31:111-114).
   A 52 s flip (E1) proves the first regime held for at least 48 seats at that
   minute; it says nothing about rows filed into a busy fleet, which wait in
   queue order (`queue.rank` age tie-break, git2:52-53) until a turn ends.
7. **Waves are restart evidence before they are latency evidence.** git4's
   detector (k>=3 first claims within `5s*k` after quiet >15 min, git4:106) is the
   same shape as E1 at fleet scale. Reading a flip as "filing works fast" without
   the quiet-window check confuses a redispatch with pickup of a standing fleet —
   and a restarted seat has lost its in-process `tries` map (E9), so the wave can
   also re-deliver rows already tried twice.
8. **This study's own evidence gap is the finding for the next row.** The two
   headline waves (E1, E2) cannot be re-derived from this clone: no hub notes, no
   `filed_at`/`claimed_at` log (`studies/git31-queue-claim-latency-1210.md:146-147`),
   no per-row ids in the brief aggregates. git31's claim-latency log is still the
   unbuilt measurement half; until it exists, every wave claim — including the
   brief's — rests on hub timestamps a repo reader cannot replay.

## Ranked recipe (filing timing for a leader)

### Criteria (stated before scoring)

Each option scores 1-5 (5 = best here), weighted by the fleet finish line: rows
picked up fast by fit seats on unseen weeks, never by tearing claims from live
holders (C6/C14). C1 Pickup latency on an idle fleet; C2 Honesty under a busy
fleet; C3 Wave interpretability (can the next reader tell restart/pole/cascade
apart); C4 Cost (stdlib, no new fleet machinery); C5 Safety (no false expiry, no
double work).

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Pickup latency (idle fleet) | 0.25 | Filed row claimed within one pole |
| C2 Busy-fleet honesty | 0.20 | Expectation for busy seats is measured, not masked by waves |
| C3 Wave interpretability | 0.20 | Each wave decomposes into mechanism (a)/(b)/(c) from the note |
| C4 Implementation cost | 0.15 | Leader rule today = 5; new code or receivers score down |
| C5 Holder safety | 0.20 | No claim torn, no row double-claimed or double-tried silently |

### Options scored

| Option | C1 0.25 | C2 0.20 | C3 0.20 | C4 0.15 | C5 0.20 | Weighted total |
|---|---|---|---|---|---|---|
| A. File-and-expect rule: live idle-fit check before filing; wave-shape note after | 5 | 4 | 4 | 5 | 5 | **4.60** |
| B. A + claim-latency/wave log (`filed_at`, `claimed_at`, seat, rc) per row | 5 | 5 | 5 | 2 | 5 | 4.55 |
| C. Jittered poles/backoff to de-correlate same-tick and rc125 cascades | 3 | 3 | 3 | 3 | 4 | 3.20 |
| D. Enforced claim TTL (auto-release at the 60-min horizon) | 3 | 4 | 3 | 2 | 2 | 2.85 |
| E. Push/webhook pickup on filing | 5 | 3 | 2 | 1 | 4 | 3.20 |

Rationale, tied to findings: B is A's rule plus the measurement this study lacked
(Finding 8), and loses only on cost: it needs a builder row (git31's log spec,
`git31-queue-claim-latency-1210.md:208-213`), where A is executable by a leader
today with a live read and a note. B is therefore recipe item 5, not item 1. C attacks mechanism (b)/(c)
synchrony (foundational backoff, 2019-12-05) but delays idle pickup below the
60 s floor git31 set, and git2 already scored de-correlation-only low (3.00).
D is the bare TTL git30/S5 warn against: it would release slow-but-alive holders
whose turns legitimately run to `AGENT_S=3600` s (Finding 4) — safety 2.
E was rejected by git31 for the same reason (no receiver, stdlib rule); carried
here unchanged.

### Winner — ranked recipe, do the first item first

1. **DO THIS FIRST — file against a live idle-fit read, and expect two regimes.**
   Before filing a batch, read live whether at least one fit seat is idle
   (`status` `no_work` / idle-with-fit, H10 — never felt). If yes: expect claim
   within one pole (<=60 s + hub list pass, E7) and a same-tick flip shape; do
   not trickle — file the batch at once, because the pole is shared and queue
   age breaks ties. If every fit seat is busy: expect up to `AGENT_S=3600` s
   (Finding 6); filing earlier only buys queue position, so file once, note the
   expected window on the row, and do not re-file duplicates into the wave.
2. **Name the wave on the row.** When a flip arrives, post/keep one note naming
   its shape by the clocks: restart wave (quiet >15 min, then ~5 s-spaced first
   claims — git4 detector), pole wave (idle fleet, one tick), or stall cascade
   (rc125 cluster ~420 s after door silence, door cooled 3 h). A wave without a
   shape note will be misread as latency proof (Finding 7).
3. **Do not file refill batches into an rc125 cascade.** If seats are returning
   rc125 (E2/E5 shape), the current door is cooled 3 h per runner and walks are
   burning attempts; new rows wait behind `tries` and door walks. Fix/cool the
   door first (H03: read the log, measure the cause), then file into the next
   pole.
4. **Judge pickup by seat notes, not `claimed` status.** Under CLAIM-403 status
   under-counts working seats entirely (E4, 222-row precedent); same-holder
   re-claims are invisible no-ops. `WAKE ... took ...`/seat notes are the
   work-started evidence (Finding 5).
5. **Build the claim/wave log next (option B, follow-up builder row).** One
   best-effort JSONL record per claim `{row_id, filed_at, claimed_at, seat, rc}`
   (git31:208-213) makes E1/E2-class waves replayable from the repo instead of
   brief-only. Until it exists, label every wave aggregate with its source class
   as the evidence table above does — flag, never zero-fill.
6. **Do not add a bare claim TTL or jittered poles as a wave fix.** TTL without
   keepalive + incumbent check tears live holders (S3/S4 patterns, S5 warning,
   Finding 4); jitter trades away the 60 s idle-pickup floor (git31 target).
   Lease lifecycle is sibling git35's study; its recipe governs if it lands one.

### First executable step (follow-up builder row, for item 5)

Create `tests/test_claim_wave_log.py` (red first): a fake board + fake clock
asserting one JSONL record per successful claim with `row_id, filed_at,
claimed_at, seat, rc`, and that a 48-claims-in-52 s scripted wave decomposes into
restart/pole/cascade labels by the three clocks (5 s spacing per runner, 60 s
pole tick, 420 s stall stamp). Then add the best-effort append at the claim site
(`burst/supervisor.py:523-525` / `superleader/loop.py` claim) per git31:208-213.
Check: `python3 -m pytest tests/test_claim_wave_log.py -q` green, then the full
suite. No production code is changed by this study row.

## Risks and open questions

- E1/E2 are brief-supplied aggregates; if the hub's own timestamps differ (clock
  skew between runners is unverified in this clone), the decomposition in
  Findings 1-2 shifts but the per-runner bound (D) and the three-clock test do
  not. Item 5 exists precisely to retire this risk.
- Hub claim timestamps may be server-assigned while seat pole times are
  runner-local; a wave's 5 s spacing could be hub serialization, not seat
  stagger. git4's detector assumes seat-side spacing; the log row (item 5) must
  record both clocks to settle it.
- CLAIM-403 prevalence on 2026-12-10 evening is not stated in the brief; if 403s
  were live during E1, the 48 flips under-count seats that started work
  unclaimed (Finding 5). Do not compare flip counts across 403 regimes.
- `BURST_ON` cache (600 s, `:463`) can delay a redispatch wave by up to 10 min
  after a fill decision; a slow wave is not necessarily a filing problem.

## Row handoff note

- Prior work reused: git31 latency/lease facts, git2 same-tick race, git4 wave
  detector, git30 stale-horizon synthesis, dispatch-snapshot-timing cadence lags,
  and the code constants/paths cited in E4-E9. Brief-named neighbours
  `lander-fix-taxonomy`, `ready-proof-quality`, `s03-readypatch-pattern` and
  `preamble-reach` hold no wave/lease mechanism and were cited as non-duplicates,
  not re-studied.
- Gap researched: wave decomposition by mechanism clocks + per-runner wave bound
  + filing rule, from dated sources S1-S7 plus the 2019-12-05 backoff foundation.
- First executable builder step (follow-up row): `tests/test_claim_wave_log.py`
  red, then the claim/wave log append; see recipe item 5.
- Only file changed by this row: `studies/burst-claim-waves-1210.md` (new). The
  pre-existing harness edit to `opencode.json` in this worktree is not this row's
  change and is not committed.

## FILES

- studies/burst-claim-waves-1210.md (new)

## Check line

CHECK (brief, per-seat git11): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/burst-claim-waves-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/burst-claim-waves-1210.md` (must exit 0; 7 dated sources inside thresholds)
CHECK (suite): `python3 -m pytest -q` (full suite green; this row adds no code)

## READY

READY burst/t_261210234226c0ab92 (branch burst/t_261210234226c0ab92; the row note
at push carries the pushed head sha and the CHECK output, per done-when 3)
