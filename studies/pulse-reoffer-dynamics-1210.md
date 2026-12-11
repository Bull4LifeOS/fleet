# AGENT-PULSE re-offer dynamics: when silent-seat pulses fire, what changes after, and ranked leader pulse rules

Study date: 2026-12-11
Row: t_261210235716677163 (SL-GOAL fill17, seat git17, slug `pulse-reoffer-dynamics-1210`)
Date: 2026-12-11

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/pulse-reoffer-dynamics-1210.md` answering one question:
  AGENT-PULSE re-offer dynamics for silent seats — when pulses fire, what changes after
  a pulse, and the ranked rules a leader should follow. Distinct from the fill8
  lease-lifecycle seat study: pulse events, not leases. Done-when: evidence table of
  hub row ids + note timestamps (or artifact + at-time); >=5 dated sources inside
  their age classes (tool/data 60d, method 2y, proven math any age named); a ranked
  conclusion/recipe, first rule = do first; `git status` shows only this file; READY
  note names branch/sha + CHECK output. No code file is created, edited or deleted.
- BEST: reuse-after-audit, research only the gap. Grep on 2026-12-11 (base 2804a73)
  finds no `AGENT-PULSE` and no pulse mechanism anywhere in `superleader/`, `tools/`,
  `burst/`, `skills/`, `docs/`, `tests/`, `evals/` — the only substring hit is the
  false positive "EWMA impulse" (`studies/volatility-estimators-1210.md:380`). Pulses
  therefore live only on the hub board. The nearest in-tree proxies for a silent seat
  are the stale-claim report (`superleader/status.py:429-498`, 60-min horizon), the
  silence classifier (`superleader/zombie.py:635-698`), the supervisor timers
  (`burst/supervisor.py:31-35`: IDLE_S 20 min, NAP_S 60 s, STALL_S 7 min), and the
  predecessor studies git30 (stale-claim expiry), git40 (burst pickup recovery),
  git26 (pickup starvation, bounded re-offer counter), git22 (zero-open seats),
  git31 (queue claim latency). The gap: no in-tree definition of a pulse, no consumer
  of one, and only two timed pulse events supplied by the brief — so the recipe must
  make a pulse a *prompt to read live state*, never an authority to act alone.
- DATA: hub evidence supplied by the brief for row t_261210235716677163: a site pulse
  standing row at 2026-12-10T22:45:19Z and git15 pulse flips at 2026-12-10T23:40:27Z.
  Gaps between supplied timestamps were computed with Python `datetime` arithmetic on
  2026-12-11 (method stated in Findings; n=2 pulse events, no denominator claimed).
  In-tree numbers are from file reads on this base on 2026-12-11. The hub is not
  configured in this worktree (`board_from(load())` raises ConfigError: missing
  `board_url` — the supervisor holds the board token, `burst/supervisor.py:9-10`), so
  this STUDY note lives on its only file, per the git22/git30 precedent
  (`studies/git22-zero-open-seat-detector-1210.md:15`, `studies/git30-stale-claim-expiry-handling-1210.md:6`),
  and no pulse row was read live here. Nothing below invents a pulse count, a flip
  direction, or a causal link to the landing wave.
- PLAN: (1) reader sweep for pulse/lease/silent-seat predecessors and any in-tree
  pulse consumer; (2) verify dated external sources live on 2026-12-11;
  (3) compute the three inter-timestamp gaps from brief-supplied times only;
  (4) write this file; (5) checker re-runs the brief CHECK, the freshness check and
  the full suite; (6) commit only this file.
- DONE-10/10: file exists and is non-empty; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`
  >= 5 dated lines and every Sources row inside its threshold
  (`tools/study_freshness_check.py` exits 0); evidence table carries row ids +
  timestamps; ranked recipe scores >=3 options on stated criteria with a named
  winner and a first executable step; `git status --porcelain` shows only this file
  added (the harness-local `opencode.json` delta is excluded, never committed);
  full suite green; READY line carries branch and sha.

## Question

An **AGENT-PULSE** here is a hub-board re-offer signal aimed at a seat that has gone
silent (no claim progress, no new writes): in the supplied evidence it appears as a
standing site pulse row (2026-12-10T22:45:19Z) and as pulse flips for seat git15
(2026-12-10T23:40:27Z). The question: **when do pulses fire, what actually changes
after one fires, and what should the leader do — in what order — when a pulse lands?**

In scope: pulse timing against the fleet's existing silence horizons, what a flip can
and cannot prove, and leader rules that reuse the in-tree stale/zombie/idle signals.
Out of scope: lease mechanics themselves (the git30 expiry study owns the lease
predicate and fence), pickup supply/demand joins (git40), and per-seat zero-open
counting (git22). A pulse is not a lease expiry: the pulse says "look at this seat",
it does not by itself end anything.

## Evidence table

Hub evidence is cited as row id + note timestamp exactly as supplied in the brief for
row t_261210235716677163; in-tree evidence as artifact + at-time read on 2026-12-11.
No other hub rows were readable from this worktree (see DATA).

| # | Evidence | At / location | What it proves |
|---|---|---|---|
| E1 | Brief for t_261210235716677163: site pulse standing row | 2026-12-10T22:45:19Z | A pulse existed as a standing hub row from this time; the seat-supply side had a persistent re-offer target, not a one-shot message |
| E2 | Brief for t_261210235716677163: git15 pulse flips | 2026-12-10T23:40:27Z | At least one named seat's pulse state changed ("flips") at this time; flip direction/field are not supplied, so none is claimed here |
| E3 | Brief for t_261210235716677163: landing wave | 2026-12-10T23:49:23Z to 2026-12-10T23:51:54Z, 21 lands | Context only: the wave followed both pulse events; no causal claim is made from two pulse events (see Finding 2) |
| E4 | Repo-wide grep for `AGENT-PULSE` / `pulse` on base 2804a73, read 2026-12-11 | `studies/volatility-estimators-1210.md:380` is the only substring hit ("impulse") | There is no in-repo pulse definition, emitter, or consumer; any leader rule must bridge hub state to in-tree signals explicitly |
| E5 | Silence horizons already in-tree | `superleader/zombie.py:45-49` (3600 s, "the same horizon `superleader.status` uses for a stale claim"); `superleader/status.py:440,483` (60 min, newest note older than threshold) | The fleet's de-facto silent-seat horizon is one hour, computed identically in two modules |
| E6 | Supervisor timers | `burst/supervisor.py:31-35` (IDLE_S = 20*60, NAP_S = 60, STALL_S = 7*60, AGENT_S = 3600) | A seat with no workable row ends after 20 min idle and re-asks every 60 s while the queue is empty — pulses operate alongside, not instead of, these timers |
| E7 | Silence classifier | `superleader/zombie.py:635-698`; stalled = live session with `silence > limit` (`:689-690`), exactly-at-limit is not past it; zombie = claim without live session | The in-tree "flip" a leader can actually read: working/idle/stalled/zombie from measured silence, not from a self-report |
| E8 | Claim fence | `superleader/sqlite_board.py:314-348` (`BEGIN IMMEDIATE`; second holder refused 409 at `:331-335`) | Re-offering a row to a new seat cannot produce two live holders at claim time in the sqlite backend; hub semantics are outside this repo (E4) |
| E9 | Predecessors | `studies/git30-stale-claim-expiry-handling-1210.md:158-170` (expired claim's only handler today is a human reading text; the 60-min/3600 s horizon exists unenforced); `studies/git26-pickup-starvation-detector-1210b.md:202-208` (bounded re-offer counter, `MAX_REOFFERS = 3`); `studies/git22-zero-open-seat-detector-1210.md:44` (H01 fill rule) | Pulse rules must compose these, not replace them: report-only stale set, bounded re-offers, fill idle seats now |

Computed gaps (Python `datetime` subtraction on the supplied timestamps, 2026-12-11;
n=2 pulse events — a timing observation, not a sample):

| Gap | Value |
|---|---|
| E1 site pulse 22:45:19Z -> E2 git15 flips 23:40:27Z | 55m08s (3308 s) |
| E2 git15 flips 23:40:27Z -> E3 wave start 23:49:23Z | 8m56s (536 s) |
| E1 site pulse 22:45:19Z -> E3 wave start 23:49:23Z | 64m04s (3844 s) |
| E3 wave span 23:49:23Z -> 23:51:54Z | 2m31s (151 s) |

## Sources

Reference date: the study date at the top. Thresholds per the fleet study-dating
spec: tool/API = 60 days, method = 2 years, exactly-at-threshold is fresh
(`tools/study_freshness_check.py:148-151`). External tool rows were read live on
2026-12-11; in-tree rows carry their read date.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Redis Streams consumer groups: `XAUTOCLAIM` min-idle-time, delivery counter, `XNACK` | 2026-12-11 | https://redis.io/docs/latest/develop/data-types/streams/ | tool (60d) | A pending entry is re-offered only after min-idle-time; claiming resets the idle clock and increments the delivery counter — the bounded re-offer shape |
| 2 | BullMQ stalled jobs: worker must heartbeat while active, `maxStalledCount` default 1, 30 s stalled check | 2026-12-11 | https://docs.bullmq.io/guide/jobs/stalled | tool (60d) | Silence past a bounded count moves work back to waiting or fails it permanently; detection cadence bounds how stale a pulse can be |
| 3 | Amazon SQS visibility timeout: expiry re-exposes the message, `ChangeMessageVisibility` extension / `VisibilityTimeout=0` release, DLQ | 2026-12-11 | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html | api (60d) | A re-offer after silence is clock-driven and extendable while the holder proves life — the model for "pulse prompts a liveness read, holder heartbeat cancels it" |
| 4 | etcd leases: grant with TTL, keepalive, revoke deletes immediately, expiry deletes | 2026-12-11 | https://etcd.io/docs/v3.5/tutorials/how-to-create-lease/ | tool (60d) | Authority is a TTL on the record: keepalive while working, revoke for a deliberate release, expiry as the silent-death default |
| 5 | In-tree silence horizons: stale-claim 60 min and silence limit 3600 s, stated as the same horizon | 2026-12-11 | `superleader/status.py:440,483-484`; `superleader/zombie.py:45-49` | tool (60d) | The thresholds a pulse rule must reuse instead of inventing a third silent-seat horizon |
| 6 | In-tree supervisor timers: IDLE_S 20 min, NAP_S 60 s, STALL_S 7 min | 2026-12-11 | `burst/supervisor.py:31-35` | tool (60d) | Pulse cadence sits on top of a 60 s re-ask loop and a 20 min idle end; a leader rule slower than 60 s adds no detection value |
| 7 | Predecessor studies git30 (expiry), git26 (bounded re-offer `MAX_REOFFERS = 3`), git22 (zero-open/H01) | 2026-12-10 | `studies/git30-stale-claim-expiry-handling-1210.md:158-170`; `studies/git26-pickup-starvation-detector-1210b.md:202-208`; `studies/git22-zero-open-seat-detector-1210.md:44` | method (2y) | Findings this study composes: report-only stale set today, bounded re-offers, fill idle seats now |

## Foundational methods (proven, any age — flagged, not counted in the dated tally)

- Work-conserving discipline (Erlang, 1917/1948): a free seat with open work waits
  for no one — the reason a pulse must trigger a same-cycle liveness read and fill,
  not a scheduled review.
- Proven timeout/retry identity: a re-offer without new evidence is a retry, and a
  retry loop needs a bound and a backoff or it is a busy loop (timeout-and-retry
  discipline, any age — flagged). Sources 1-3 above are the dated tool instances.

## Findings

1. **A pulse is a hub-only signal with no in-tree consumer.** E4: no code in this
   repo defines, emits, or reacts to `AGENT-PULSE`. Whatever the hub flips, no
   module here changes state because of it. The only state flips a leader can read
   from this repo are the measured ones: `status.stale_claims` (newest note older
   than 60 min, E5) and `zombie.classify` (working/idle/stalled/zombie from silence
   vs the same 3600 s limit, E7). Any pulse rule that does not translate the hub
   signal into one of those reads is acting on an unverifiable field.
2. **Timing: the flips landed inside one stale horizon; the wave followed minutes
   later — correlation only.** E1->E2 is 55m08s, inside the 60-min stale horizon
   (E5); E2->wave start is 8m56s. With n=2 pulse events and a 21-land wave whose
   filings are documented in the brief as a separate fill17 cause, no causal claim
   "pulses caused the wave" is supportable. What the timing does support: pulses
   fired *before* the 60-min stale horizon would have named the seats stale on
   their own, so a pulse is an earlier prompt than the report-only stale set —
   useful only if the leader reads live state at pulse time (rule 1 below).
3. **What changes after a pulse, provably, is nothing in-tree.** E4+E7: no consumer
   exists, so the seat's classification, claim, and supervisor timers are unchanged
   by the pulse itself. "Flips" (E2) name a hub-side state change whose direction
   the brief does not supply. The honest post-pulse checklist is therefore a
   translation: read the seat live (session alive? newest write/note age?), classify
   with `zombie.classify`, then act on that verdict — release and re-route by score
   only for zombie/stalled (kit S06, `burst/KIT_PREAMBLE.txt`), leave a live
   working seat alone (RESTART-MIDTURN: never cut a working turn).
4. **Repeated pulses without evidence are the failure mode to bound.** A standing
   pulse row (E1) can re-fire at every hub cycle; without a per-seat dedup key and
   a counter, the leader re-reads the same silence forever or, worse, re-offers the
   same row until two seats chase it. The predecessors already bound this shape:
   `MAX_REOFFERS = 3` then note FIX for the lead (E9, git26), and BullMQ's
   `maxStalledCount` default 1 with a 30 s check (Source 2). Pulse handling needs
   the same bound: count pulses per seat+row since the last live evidence, act at
   the bound, then stop pulsing that pair.
5. **The supervisor already polls faster than any pulse can.** NAP_S = 60 s re-ask,
   IDLE_S = 20 min idle end (E6). A pulse arriving on a hub cycle slower than 60 s
   adds information only about seats the supervisor loop cannot see (silent seats
   that still hold claims, or seats on other runners) — exactly the stale/zombie
   set of E5/E7. Pulses aimed at seats with no claim are redundant with the
   supervisor's own idle end and should be ignored in favour of H01 filling from
   the zero-open set (E9, git22).

## Ranked recipe (scored; winner named)

### Criteria (stated before scoring)

Each option scores 1-5 (5 = best); weights reflect the finish line (passing checks
and gain, here: silent seats filled without ever stealing live work).

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 No false release | 0.30 | A live, working seat never loses its row to a pulse (cutting a turn/writes is the costly error) |
| C2 Fill latency | 0.25 | A genuinely silent seat is refilled in the same cycle the pulse is read (H01) |
| C3 Evidence discipline | 0.20 | Every action cites a live read (session, writes, note age), never the pulse alone |
| C4 Boundedness | 0.15 | Repeated pulses on one seat+row stop at a stated bound and escalate as a note, not a loop |
| C5 Build cost | 0.10 | Leader-side rule only; no new module required to start |

### Options scored

| Option | C1 | C2 | C3 | C4 | C5 | Weighted |
|---|---|---|---|---|---|---|
| A. Pulse = prompt to read live, then act on the verdict | 5 | 5 | 5 | 4 | 5 | **4.85** |
| B. Pulse triggers immediate re-offer of the seat's rows | 1 | 5 | 1 | 2 | 4 | 2.45 |
| C. Ignore pulses; rely on supervisor IDLE_S + stale report | 5 | 2 | 4 | 3 | 5 | 3.75 |
| D. Pulse faster (shorter hub cycle) | 3 | 4 | 2 | 1 | 3 | 2.75 |

### Winner

**Option A: a pulse buys exactly one live read, in the same cycle, and the action
follows the read — never the pulse.** B is rejected on C1/C3: the pulse field is
unreadable in-tree (E4) and its flip direction is not even supplied (E2), so acting
on it alone risks stealing from a live seat. C is the safe fallback but wastes the
E1->E2 timing (Finding 2): pulses preceded the 60-min stale horizon. D attacks
cadence, which Finding 5 shows is not the bottleneck.

### Leader pulse rules (ranked — do first first)

1. **On any pulse/flip, read the seat live in the same cycle** — session alive,
   newest session-store write, newest note age — and classify with
   `zombie.classify` (`superleader/zombie.py:635-698`) against the existing 3600 s
   horizon. No action is taken on the pulse text itself. (H10: read live, never relayed.)
2. **Zombie or stalled verdict -> release and re-route by score now** (kit S06):
   a claim with no live session, or a live session silent `> 3600 s`, frees the row;
   fill the seat per H01 from the zero-open set. The claim fence (E8) makes the
   handover single-holder where the backend supports it.
3. **Working verdict -> consume the pulse and do nothing.** A live seat with recent
   writes keeps its row and its turn (RESTART-MIDTURN). Record the pulse id/time so
   the next pulse on the same seat is treated as new evidence, not a duplicate alarm.
4. **Bound re-offers per seat+row: at `MAX_REOFFERS = 3` pulses without intervening
   live evidence, stop re-offering and leave one FIX note for the lead** (E9, git26).
   A counter nobody reads is a loop; the note is the bound becoming visible.
5. **Ignore pulses for claim-less seats.** The supervisor's 60 s re-ask and 20 min
   idle end (E6) already own that case; fill such seats from the zero-open count
   (git22), not from pulse traffic.
6. **Log pulse->verdict->action with timestamps** (pulse at-time, read at-time,
   verdict, action). Without that triple, the next study repeats this one's n=2 —
   every future pulse claim must be re-checkable from the log, exactly.

First executable step (follow-up builder row, not this study): add the pulse-read
triple to the leader's status path — a `pulse_reads` list of
`{seat, pulse_at, read_at, verdict}` built from `zombie.classify` over hub rows —
with a fixture test asserting rules 2/3/4 on the E5/E7 shapes (live+silent 3601 s ->
stalled; dead+claimed -> zombie; live+recent -> working, pulse consumed).

## Measurable check

This row (the study file):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/pulse-reoffer-dynamics-1210.md` >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/pulse-reoffer-dynamics-1210.md` exits 0
- Scope: `git status --porcelain` shows only `studies/pulse-reoffer-dynamics-1210.md` added
- Suite: `python3 -m pytest -q` green

Follow-up row (rule 1 implementation): fixture assertions above pass, and a replay
of the E1/E2 timestamps classifies the seat from measured silence rather than from
pulse state; `python3 -m pytest -q` green.

## Risks and open questions

- Hub pulse semantics (what flips, which field, what cadence) are not in this repo
  and were not supplied beyond E1/E2; rules above deliberately depend only on
  in-tree reads so they survive any hub-side rename.
- n=2 pulse events: every timing statement here is descriptive. If the pulse log
  (rule 6) is adopted, re-run Finding 2 with a real denominator before tightening
  any horizon.
- The hub claim endpoint's fence is not evidenced in-tree (E8 covers the sqlite
  backend only); rule 2's single-holder guarantee on the hub remains an open check
  for the follow-up row.

## FILES

- `studies/pulse-reoffer-dynamics-1210.md` (new; nothing else changed)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/pulse-reoffer-dynamics-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/pulse-reoffer-dynamics-1210.md`
CHECK (scope): `git status --porcelain`

## READY

READY burst/t_261210235716677163 <sha-at-commit>

- Evidence: E1 site pulse standing row 2026-12-10T22:45:19Z; E2 git15 flips
  2026-12-10T23:40:27Z (both brief-supplied, row t_261210235716677163); gaps
  55m08s / 8m56s / 64m04s computed 2026-12-11 by datetime subtraction (n=2).
- Gap found: no in-tree pulse emitter/consumer (grep, base 2804a73); pulses are
  hub-only, so the winner is pulse-as-prompt-to-read-live (Option A, 4.85).
- Only file changed: `studies/pulse-reoffer-dynamics-1210.md` (new).
