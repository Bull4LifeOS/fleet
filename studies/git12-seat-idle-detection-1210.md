# Seat idle detection: the heartbeat x tasks join that separates fillable idle from working, stalled and zombie seats

Row: t_261210204713839228 (SL-GOAL study, git12 replacement, cycle 41). Slug: `git12-seat-idle-detection-1210`.
Study date: 2026-12-10. Seat: git12.

Date: 2026-12-10
Thresholds applied: tools/models/APIs dated after 2026-10-11 (60 days before the
study date); methods after 2024-12-10 (2 years); proven math and long-lived
interfaces flagged any age and not counted in the dated tally (fleet study-dating
spec, `tests/test_study_freshness_check.py:44-56`, `tools/study_freshness_check.py`).
An exactly-at-threshold date is fresh.

FILES: studies/git12-seat-idle-detection-1210.md (new; nothing else changed)

## STUDY note (5 parts, written before any edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one new study file answering one question end to end: how an idle seat is detected
  from heartbeat and tasks — the joint per-seat verdict the brief names when it says this seat
  currently has no OPEN goal (`todo+claimed+running = 0`) and must be filled. Done-when:
  file on branch with READY branch sha; question, prior-work list, >=3 dated sources inside
  thresholds, findings, a ranked recipe with a named winner and a measurable check; brief
  CHECK and freshness check exit 0; no code file changed.
- BEST: reuse-after-audit, then research only the gap. Read first (all in-tree):
  `superleader/zombie.py` `classify`/`gate` (session/heartbeat/progress classification of one
  record, the exam class-7 guard); `superleader/status.py` `report`/`no_work` and its
  stale-claim horizon (board-side task view); `burst/supervisor.py` `agent_loop` (the runner's
  own local idle end and the CLAIM-403 unclaimed-work path); `study/worker.py` (the only
  heartbeat writer in-tree); `superleader/meter.py` / `superleader/wake.py` (idle minutes and
  the boolean idle plan); sibling studies git22 (per-seat open-goal count, explicitly out of
  scope: time/session classification), git30 (expired-claim handling, an idle holder with a
  fresh heartbeat is an incumbent), git40 (supply-x-demand join whose demand side is an
  unspecified boolean "idle seat") and git26 (SEAT-starved). Grep on 2026-12-10 over
  `superleader/` for a joint heartbeat-plus-tasks verdict and over `studies/` for this slug:
  no prior joint detector, no prior study on this slug. The gap is the verdict mapping, and
  only that mapping is researched externally.
- DATA: measured on this base (commit 2804a73, 2026-12-10) before any edit, by calling
  `superleader.zombie.classify(record, now=100000)` on an 8-seat fixture (full table in
  Findings): a live seat with a fresh heartbeat and no claim, a live seat working unclaimed,
  and an empty record all return `idle` — three different correct actions (fill, leave,
  probe) behind one label — while a seat with a fresh heartbeat but 2-hour-old progress
  returns `stalled`, proving heartbeat is not progress. Also measured in-tree: the burst
  seat identity in `burst/supervisor.py:488` is a bare name with no heartbeat write, and the
  only `HEARTBEAT.json` writer is `study/worker.py` (`BEAT_S = 300`, `:40`). No
  `superleader/zero_open.py` exists on this base yet (git22's winner is unbuilt), so the
  task-count input the verdict needs is itself a named prerequisite, not an assumption.
- PLAN: (1) reader sweep of in-tree idle/heartbeat/task machinery with file:line evidence
  (done above); (2) read external heartbeat/lease sources live on the study date and measure
  the join gap on the fixture; (3) score the options on stated criteria; (4) write this
  file; (5) checker sub-agent re-runs the brief CHECK, the freshness check and the full
  suite; (6) hold each DONE-10/10 line against the file and fix gaps. No code is written on
  this row; the winner ships as the follow-up builder row named below.
- DONE-10/10: file exists and is non-empty; `grep -c "202"` >= 3; every dated source inside
  its threshold (`tools/study_freshness_check.py` exits 0); ranked recipe scores >=3 options
  on stated criteria with a named winner and a first executable step; a measurable check
  names the exact follow-up fixture verdicts; `git status --porcelain` shows only this file
  added; full suite green (its pass count pasted on the row note).

## Question

A **seat** is one named agent identity on the fleet roster (`git12`, `git22`, ...: in the
burst runner a seat is the string `'git%d' % n`, `burst/supervisor.py:488`). A seat is
**idle** in the sense the fleet must act on when two independent signals agree:

1. **Task signal:** the seat holds no open goal — `todo+claimed+running = 0` over board rows
   (the brief's own definition; the canonical held-work vocabulary and its construction are
   the git22 study's subject, consumed here, not rebuilt).
2. **Heartbeat signal:** the seat is demonstrably alive right now — a live session, or a
   heartbeat/progress/write timestamp inside the fleet's existing silence horizon — so that
   "holds nothing" means *available to fill* (kit rule H01: fill idle agents and open rows
   now), not *dead*, *stalled on hidden work*, or *never heard from*.

The question, in one line: **from a seat's heartbeat/liveness evidence and its board task
count, which seats are idle-available to fill, and what single verdict mapping separates
them from working, stalled, working-unclaimed, zombie-claim and unknown seats?**

Sub-questions:

- (a) What counts as heartbeat evidence? A live-session flag or identifier when present, a
  heartbeat timestamp, and progress/write timestamps — read in that precedence by the
  existing classifier, which tries progress keys *before* heartbeat keys on purpose: "a
  fresh heartbeat with an old last progress line is a live session making no progress,
  which is stalled, not working" (`superleader/zombie.py:109-112`). Heartbeat proves the
  process is up; progress proves it is moving. The detector needs both kept separate.
- (b) What horizon separates fresh from silent? The fleet already has one, in two modules:
  `DEFAULT_SILENCE_LIMIT_SECONDS = 3600.0` (`superleader/zombie.py:45-50`, "the same horizon
  `superleader.status` uses for a stale claim", `stale_claim_min=60`). This study reuses
  that horizon and invents none: a new minutes-level cap with no owner's word is exam class
  11 (invented rule). Silence exactly at the limit is not past it (`zombie.py:670-671`).
- (c) What action follows each joint state? Fill an idle-available seat while unowned open
  rows exist (H01, ranked by gain per cost); leave a working seat alone; treat a stalled
  live seat as an incumbent to probe, never to steal from (git30); release and re-route a
  zombie's claim (kit rule S06); recruit or restart a gone seat; probe — do not fill — a
  seat about which there is no evidence at all.
- (d) What proves the detector? A fixture whose eight seats cover every joint state with
  expected verdicts, replayed against the existing classifier today, plus the exam class-7
  gate case (`evals/cases/c07-idle-open-rows.json`) staying green in the follow-up.

Out of scope: how an expired claim is released and fenced (the git30 study owns expiry and
incumbent checks; this study only names the `zombie_claim` verdict that hands off to it);
constructing the per-seat open-goal predicate (the git22 study owns the count, including the
8-variant held-work set and the 7 owner aliases — this study consumes that count as the task
signal); the supply side — which unowned rows exist and the pickup-stall recovery protocol
(the git40 study); the runner-local end after `IDLE_S` with no workable row
(`burst/supervisor.py:514-517`, already implemented per runner and not duplicated here).

## The board's own goal and rules (quoted, not rewritten by this file)

Per the kit's one-goal rule, this detector serves the board's own rules, quoted from
`burst/KIT_PREAMBLE.txt`: H01 "Fill idle agents and open rows now; a READY or blocked row
frees its seat, not its assignee"; S06 "A claim with no live session and no writes for hours
is a zombie: release it and re-route the row by score"; and the exam's class 7, "Idle: a
turn ends idle while open rows it could take exist" (`evals/cases/README.md:50`). H01 is the
reason an idle-available verdict must be exact: a false idle-available wastes a fill on a
working seat, and a missed idle seat is the class-7 failure itself.

## Prior work read (EXISTING first; research only the gap)

Verified by file reads and grep on 2026-12-10:

1. `superleader/zombie.py:635-698` — `classify(record, now, silence_limit)` returns
   `working`/`idle`/`stalled`/`zombie` from one record: claim + not-live = `zombie`;
   live + silence past the limit = `stalled`; live + claim = `working`; everything else =
   `idle` (`:687-696`). Silence comes from progress keys first, then heartbeat keys
   (`:113-124`), then the newest note/event, then a measured duration (`:642-645`); a damaged
   record classes as `idle` rather than raising (`:671-673,697-698`).
2. `superleader/zombie.py:45-50` — the silence horizon is 3600 s, shared with
   `superleader/status.py`'s stale-claim default (60 min, `status.py:440`).
3. `superleader/zombie.py:729-757` — `gate()` is the inverse guard: it refuses a turn end
   when a record classes `idle` while its *self-reported* `open_rows` count is positive. It
   reads the agent record, never board rows, and is driven by exam case
   `evals/cases/c07-idle-open-rows.json` (class 7, expect `refuse`). It proves "idle WITH
   rows"; nothing proves "idle with NO rows, and alive".
4. `superleader/status.py:429,486-490` — `report(rows, now, agents=())` returns `no_work`:
   caller-supplied agent names with no `open`/`claimed` row. `_has_work` (`:405-412`) knows
   only 2 statuses and 4 owner keys, so per the git22 fixture it returns false zeros for a
   seat running an `in_progress` row or owning via an alias key. Task signal, yes; heartbeat
   signal, none; exact count, no.
5. `burst/supervisor.py:31,514-517,540` — the runner-local idle mechanism: a seat loop ends
   `idle` after `IDLE_S = 20 * 60` with no row it can work, and working any row resets
   `idle_since`. This is per-runner process lifetime, using the seat's own queue view; it
   knows nothing about heartbeat freshness, board-wide task counts, or other runners' seats.
6. `burst/supervisor.py:488,529-532` — the seat is a bare name with no heartbeat write, and
   under CLAIM-403 a seat whose claim the hub refuses (403) works its rows *unclaimed*
   (`may_claim = False`). Board task count zero therefore does not imply the seat is doing
   nothing: the unclaimed-work false-idle is a real, measured shape in this runner.
7. `study/worker.py:20,40,47,325` — the only heartbeat writer in-tree: a slot pushes
   `HEARTBEAT.json` (`{"slot", "at", "until", "ending", "doing", "done", "failed"}`) every
   `BEAT_S = 300` s while idle, and a slot silent or ending has its shards given to another.
   The burst seat path has no analogue; the cadence exists, the fleet-wide reader does not.
8. `superleader/meter.py:140` + `superleader/wake.py:117,164` — idle *minutes* measured per
   agent from events, and a boolean idle plan when there is nothing to take or answer.
   Time-domain summaries with no per-seat verdict and no liveness evidence requirement.
9. `studies/git22-zero-open-seat-detector-1210.md:36,130-143` — sibling study: builds the
   per-seat `todo+claimed+running` count (winner `superleader/zero_open.py`, unbuilt on
   this base) and explicitly puts "time-based idle minutes (`meter.py`); session silence
   classification (`zombie.py:636-670`)" out of scope. The task half of this row's join is
   git22's deliverable; the heartbeat half is git22's stated exclusion.
10. `studies/git30-stale-claim-expiry-handling-1210.md` (sibling) — a claimed row whose
    holder is silent-but-live is an incumbent; expiry needs an incumbent check plus a fence,
    not a clock alone. Constrains this study: a `stalled` verdict must never be filled or
    stolen, only handed to the git30 path.
11. `studies/git40-burst-pickup-recovery-1210.md:54,60` (sibling) — pickup-stall detection
    "must be a *join* between supply (open unowned rows …) and demand (idle seats)", with the
    demand side left as an unspecified boolean. This study is that demand side, made exact.
12. `studies/git26-pickup-starvation-detector-1210b.md:57-58` (sibling) — SEAT-starved is
    defined over claims served in a window while a claimable row existed; a claims-window
    signal, not heartbeat recency. Complementary, not a substitute: it detects a live seat
    the queue failed to feed, this detector decides whether a seat may be fed at all.

Gap researched externally: the verdict mapping itself — how heartbeat freshness, progress
recency and task possession combine into one action per seat, and how the horizon is applied
without inventing a new one. Covered by the dated sources below.

## Sources

All rows read live on the study date. Thresholds as stated at the top of this file; no
threshold dates are repeated inside this section. A tool row's date is its page's own
last-updated date where the page carries one, else the date it was read live here.

| # | Source | Date read / updated | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Temporal, Detecting Activity failures: Activity Heartbeats and Heartbeat Timeout (page last-updated 2026-12-01) | 2026-12-01 | https://docs.temporal.io/encyclopedia/detecting-activity-failures | tool | A heartbeat is a progress ping: "informs the server that the execution is making progress and the worker has not crashed"; heartbeat timeout is the max gap between pings, `0s` disables it, and a timed-out attempt keeps running until it next heartbeats — a fresh ping from a stuck worker must not read as progress |
| 2 | Kubernetes, Leases: node heartbeats and leader election (read live 2026-12-10) | 2026-12-10 | https://kubernetes.io/docs/concepts/architecture/leases/ | tool | Every kubelet heartbeat updates `spec.renewTime` on the node's Lease and the control plane reads availability from that timestamp's age; cadence (renewals) and duration (lease TTL) are separate knobs, and expiry — not a missed single beat — ends authority |
| 3 | BullMQ, Stalled jobs (read live 2026-12-10) | 2026-12-10 | https://docs.bullmq.io/guide/jobs/stalled | tool | An active holder must continuously notify the queue it is still working; silence past the stalled check (default 30 s cadence, `maxStalledCount` default 1) moves the job back to waiting or fails it — liveness is a repeated signal, and one stall budget bounds false positives |
| 4 | In-tree session classifier and its 3600 s horizon (commit 53880c2, this repo) | 2026-12-09 | `superleader/zombie.py:45-50,109-124,635-698` | tool | The classification this study maps, not replaces: progress before heartbeat, exactly-at-limit is fresh, damaged record classes idle |
| 5 | In-tree board report: no-work list and 60-minute stale-claim horizon (commit 1d90de8, this repo) | 2026-12-08 | `superleader/status.py:405-412,429,440,470-490` | tool | The task-side input available today (2-status, 4-key — the git22 drifts) and the shared 3600 s horizon; board recency today comes from the newest row note |
| 6 | In-tree burst runner seat loop: local idle end and unclaimed work (commit 491f63a, this repo) | 2026-12-10 | `burst/supervisor.py:31,488,514-517,529-532,540` | tool | The seat-local signals a fleet detector must not mistake for its own: `IDLE_S` end, `idle_since` reset on worked row, CLAIM-403 unclaimed work, and no heartbeat write |
| 7 | In-tree heartbeat writer precedent (commit f71563a, this repo) | 2026-12-10 | `study/worker.py:20,40,47,319-345` | tool | Cadence precedent only: push every 300 s, silent-or-ending slot loses its shards — the writer shape a later delta mirrors for burst seats |
| 8 | The fleet study-dating spec and freshness checker (commit 1a4a4c6, this repo) | 2026-12-10 | `tests/test_study_freshness_check.py:44-56`, `tools/study_freshness_check.py` | tool | 60-day / 2-year thresholds and Sources-section counting this file follows |

Dated sources inside thresholds: S1-S8 = 8 sources (S1 dated 2026-12-01 is 9 days before the
study date; S4-S8 are in-tree commits of 2026-12-08..10; S2 and S3 were read live on the
study date).

## Foundational methods (proven math / long-lived interfaces, any age — flagged, not counted in the dated tally)

- Unreliable failure detectors (Chandra and Toueg, 1996): completeness (a crashed seat is
  eventually suspected) trades against accuracy (a live seat is never suspected). The
  verdict taxonomy below is that trade-off made operational: `unknown` is the accuracy
  guard — suspected only on evidence, never on an empty record.
- The phi accrual failure detector (Hayashibara et al., 2004): suspect from the *distribution*
  of heartbeat inter-arrival times, not a fixed timeout. Flagged as the upgrade path once
  burst seats actually emit heartbeats and an interval distribution exists to fit; today's
  base has exactly one writer cadence (300 s, `study/worker.py:40`) and no fleet interval
  data, so a fixed reused horizon is the honest first version.
- Work-conserving discipline (Erlang, 1917/1948; carried from the git22/30 siblings): a free
  seat with work waiting stays busy. `idle_available` exists only to keep the fleet
  work-conserving; the verdict is worthless if the fill it triggers is not ranked by gain
  per cost (`superleader/queue.py`, `superleader/routing.py`, via git22's step 5).

## Findings

1. **Heartbeat is not progress, and the fleet classifier already encodes the split.**
   `zombie._ACTIVITY_KEYS` tries `last_progress_at` before `last_heartbeat_at` exactly so a
   fresh heartbeat over old progress classes `stalled` (`zombie.py:109-124`). External
   practice agrees in the same shape: Temporal's heartbeat is explicitly a *progress* ping
   carrying an optional progress payload, and its timeout kills the *attempt record* while
   the stuck worker keeps running until it next heartbeats (S1); BullMQ requires the active
   worker to keep notifying and treats silence past a bounded stall budget as stalled (S3).
   Any seat detector that reads heartbeat age alone will call a hung-but-pinging seat idle
   or working; both are wrong.
2. **The existing `idle` label conflates three seats that need three different actions.**
   Measured fixture (`zombie.classify(record, now=100000)`, silence limit default 3600 s),
   run on this base before any edit:

   | Seat | Record evidence | `todo+claimed+running` | `classify` today | Correct action |
   |---|---|---|---|---|
   | A | `session_live`, heartbeat 60 s ago | 0 | `idle` | fill (idle-available) |
   | B | `session_live`, heartbeat+progress 60 s ago, claim rB | 1 | `working` | leave alone |
   | C | `session_live`, heartbeat 60 s ago, progress 7200 s ago, claim rC | 1 | `stalled` | probe as incumbent (git30 path), never fill or steal |
   | D | not live, heartbeat 7200 s ago, claim rD | 1 | `zombie` | release + re-route claim (S06) |
   | E | `session_live`, heartbeat 60 s ago, no claim, supervisor in-flight row present | 0 on board | `idle` | leave alone (working unclaimed, CLAIM-403 shape) |
   | F | empty record: no live flag, no heartbeat, no progress | 0 | `idle` | probe for evidence; do not fill blind |
   | G | no live flag, newest note 7200 s ago, claim rG | 1 | `zombie` | release + re-route claim (S06) |
   | H | `session_live`, heartbeat 60 s ago, self-reported `open_rows: 3` | 0 on board | `idle` (gate: `refuse`) | the class-7 case: idle *with* rows — refuse turn end, then fill from own rows |

   A, E and F are indistinguishable to `classify` alone (all `idle`, all `gate`-pass except
   H) yet A must be filled, E must be left, and F must be probed. The missing inputs are
   exactly the two this study joins: the board task count (separates H from A, B/C/G from
   A/E/F) and an evidence-presence / in-flight signal (separates E and F from A).
3. **Task count alone conflates the dead holder with the live idle seat.** D and G hold a
   claimed row and are dead (`zombie`); A holds nothing and is fillable. A board-only
   zero-open count (git22's deliverable, including its unbuilt state on this base) ranks A
   fillable and says nothing about D — hence the count must be *joined* with the session
   verdict per seat, which is Finding 2's table and the winner recipe below. The git22
   drifts also carry into the join: a task count built on `status._has_work`'s 2 statuses
   would read seat B's `in_progress`-only load as zero and fill a working seat.
4. **Burst seats emit no heartbeat today, so the board-side detector's evidence is
   notes and flags — and absence of evidence must be its own verdict.** The seat loop
   (`supervisor.py:488-517`) keeps `idle_since` in runner-local memory and writes no
   heartbeat to the board; the only heartbeat writer is `study/worker.py`'s shard slots
   (S7). On the board path, recency evidence is the newest note/write per row (the same
   source `status` stale-claim ages use) plus any live flag a roster record carries. Seat F
   (empty record classes `idle`, `zombie.py:671-673`) is therefore not an edge case but the
   default shape until a writer lands: mapping empty evidence to idle-available would fill
   seats blind and repeat class 12 (done without evidence). The join needs an explicit
   `unknown` verdict, and the writer is a later delta (recipe step 7), not a prerequisite
   for correct verdicts on the evidence that exists.
5. **The runner-local idle end is a different mechanism and must not be duplicated or
   fought.** After `IDLE_S` (20 min) with no workable row the seat ends and a new run is
   dispatched when rows open (`supervisor.py:514-517`); working a row resets the clock
   (`:540`). That is process lifetime inside one runner. The fleet detector answers the
   lead's question — which roster seats can take a row *now*, and which claimed rows have a
   dead holder — across runners, from board and heartbeat evidence. A seat that ended
   `idle` locally is `gone` to the fleet verdict (Finding 2, seat F/D shapes), and the
   fleet detector must never assign to it on the strength of a stale heartbeat.
6. **The horizon is already decided; cadence is the only new number available, and it is
   a writer property, not a detector threshold.** Both fleet modules use 3600 s
   (`zombie.py:49`, `status.py:440`), matching the S06 "no writes for hours" wording.
   External practice separates the knobs the same way: Kubernetes renewals update
   `renewTime` continuously while the lease duration decides expiry (S2); Temporal throttles
   heartbeats to a fraction of the heartbeat timeout and treats `0s` as disabled, not
   instant (S1); BullMQ's 30 s stalled-check cadence is far below its stall budget (S3).
   So the detector reuses 3600 s unchanged (exactly-at-limit fresh, `zombie.py:670-671`),
   and the only cadence a later writer needs is the cadence already in-tree (300 s,
   `study/worker.py:40`, S7) — comfortably inside the horizon, exactly as S1-S3 prescribe.

## Ranked recipe (scored; winner named)

### Criteria (stated before scoring)

Each option scores 1-5 (5 = best) per criterion; weights reflect the kit's finish line:
passing checks and gain, here specifically "a fillable seat is filled, a working or
incumbent seat is never disturbed, and a dead holder's row is freed".

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Joint correctness | 0.30 | All Finding-2 shapes get their correct verdict: no false idle-available (E, F), no filled incumbent (C), no missed zombie (D, G) |
| C2 Reuse / no drift | 0.20 | Reuses `zombie.classify` and the git22 task count; no second copy of the silence rules or the held-work vocabulary |
| C3 Works on today's signals | 0.15 | Correct verdicts from board notes/flags that exist now, before any heartbeat writer lands |
| C4 Regression risk | 0.15 | `classify`/`gate` and the class-7 case c07 keep their documented meaning; existing suites stay green |
| C5 Audit evidence | 0.20 | The Finding-2 fixture is a ready-made test; every verdict is traceable to named evidence keys |

### Options scored

| Option | C1 | C2 | C3 | C4 | C5 | Weighted total |
|---|---|---|---|---|---|---|
| A. New `superleader/seat_idle.py` composing git22 counts + `zombie.classify` + evidence-presence mapping | 5 | 5 | 5 | 4 | 5 | **4.85** |
| B. Extend `zombie.classify` in place to accept board rows and return the joint verdict | 4 | 3 | 4 | 2 | 4 | 3.50 |
| E. Board-only: git22 zero-open count plus `status.no_work`, no heartbeat input | 2 | 4 | 5 | 3 | 2 | 3.00 |
| D. Runner-local only: extend `supervisor` `IDLE_S` logic fleet-wide, no board join | 2 | 3 | 5 | 4 | 2 | 2.95 |
| C. Heartbeat-only: add a `HEARTBEAT.json` writer per burst seat, threshold on its age | 3 | 2 | 2 | 3 | 3 | 2.65 |

Arithmetic, checked: A = 1.5+1.0+0.75+0.6+1.0 = 4.85; B = 1.2+0.6+0.6+0.3+0.8 = 3.50;
E = 0.6+0.8+0.75+0.45+0.4 = 3.00; D = 0.6+0.6+0.75+0.6+0.4 = 2.95;
C = 0.9+0.4+0.3+0.45+0.6 = 2.65.

Rationale, tied to Findings: A wins C1 because the mapping in the winner spec separates
all eight fixture shapes (Finding 2) while C3 holds on today's board evidence (Finding 4).
B is rejected on C4: `classify`/`gate` are driven by exam case c07 against a record shape,
and growing board parameters into the one passing idle guard risks the class-7 protection
for a mapping that does not need to live there. E fails C1 outright: with no liveness input
it fills seat E (working unclaimed) and seat F (no evidence) exactly as readily as A, and
it leaves D's dead claim looking merely "busy". D fails the same way one level down: the
runner-local clock cannot see other runners, the board, or a dead holder in another
process (Findings 3, 5). C is the right *writer* at the wrong *layer*: heartbeat age alone
calls seat C (fresh ping, no progress) healthy — Finding 1 — and it cannot run at all until
a writer exists (C3 = 2). C is therefore demoted to a named later delta of A (step 7), not
discarded.

### Winner

**Option A: one new module `superleader/seat_idle.py` composing the git22 per-seat counts
with `zombie.classify` and an evidence-presence mapping.** A default for this setting
(stdlib-only, plain-dict rows and records, roster from the caller), not a universal law:
if the board someday stores per-seat heartbeat and counts server-side, re-score A against
B and C on this table.

### Winner recipe (builder spec for the follow-up row)

Deliverable shape — FILES: `superleader/seat_idle.py` (new), `tests/test_seat_idle.py`
(new). One row = one new module plus its test. Prerequisite: the git22 count module
(`zero_open_seat_counts` / its winner spec, `studies/git22-zero-open-seat-detector-1210.md:138-140`)
landed first or in the same row's first step; this detector consumes that predicate and
never re-types the held-work vocabulary.

1. **Per-seat task count.** For each roster seat, `goals = seat_open_counts(rows, seats)[seat]`
   (`todo+claimed+running`, canonical predicate). Roster order preserved; off-roster owners
   ignored (the git22 fixture's dead-seat row contributes to no seat's count).
2. **Per-seat classifier record.** Build the record `classify` already reads, from board
   evidence only, inventing nothing:
   - `claim`: one held row id for the seat when `goals > 0`, else absent;
   - `session_live`: copied only when the roster record carries a live flag — never
     defaulted to `True`;
   - `last_progress_at`: the newest note/write timestamp across the seat's rows (the
     `status` newest-note source), when any exists;
   - `last_heartbeat_at`: passed through when the roster record carries one (today: only a
     `study/worker.py`-style writer supplies this; absent on the burst path);
   - `current_row`: passed through when the runner supplies its in-flight row (the
     CLAIM-403 signal, `supervisor.py:529-532`); absent today on the board path.
3. **Classify by reuse.** Call `zombie.classify(record, now, silence_limit)` with the
   caller's limit or the fleet default 3600 s. No new threshold constants in this module;
   exactly-at-limit stays fresh because `classify` already guarantees it.
4. **Map to the joint verdict** (the new logic, and the whole study):

   | `classify` | goals | Evidence present? | `current_row`? | Verdict | Action |
   |---|---|---|---|---|---|
   | `working` | >0 | — | — | `working` | leave alone |
   | `stalled` | >0 | — | — | `stalled` | probe as incumbent; hand to git30 path, never fill/steal |
   | `zombie` | >0 | — | — | `zombie_claim` | release + re-route by score (S06, git30 mechanics) |
   | `idle` | 0 | yes (live flag, heartbeat, or progress/write inside horizon) | no | `idle_available` | fill while unowned rows exist (H01) |
   | `idle` | 0 | yes | yes | `working_unclaimed` | leave alone; record the unclaimed work |
   | `idle` | 0 | explicit not-live | no | `gone` | do not assign; restart/recruit the seat |
   | `idle` | 0 | none at all | no | `unknown` | probe for a heartbeat first; never fill blind |

   Evidence-present means at least one of: a live flag key present, a heartbeat timestamp
   present, or a progress/note timestamp present on the record built in step 2. A damaged
   record follows `classify`'s idle-on-damage rule into `unknown`, never into
   `idle_available`.
5. **Fill only from `idle_available`.** When unowned open rows exist, rank them by gain
   per cost and place on the cheapest fitting `idle_available` seat (git22 step 5:
   `queue.py` + `routing.py`). `stalled` and `zombie_claim` seats are never fill targets;
   `working_unclaimed` is reported, not filled, until the claim path is fixed upstream.
6. **Exam.** Add a gate case replaying class 7 into the new path (seat H shape: live, fresh
   heartbeat, board goals 0 but the seat's own rows open — the joint verdict must not read
   it `idle_available` while its rows exist) and keep c07 green;
   `python3 -m pytest -q` and `python evals/run_evals.py --cases evals/cases` stay green.
7. **Later delta, its own row (not this winner's first step): a burst-seat heartbeat
   writer.** Mirror the `study/worker.py` precedent (S7): each seat loop pushes a small
   heartbeat record (seat name, timestamp, current row or none) at the existing 300 s
   cadence, and the runner passes `current_row` into the roster record. Cadence << the
   3600 s horizon is the S1-S3 pattern (renew often, expire rarely). Until this delta
   lands, `unknown` and the board-note progress fallback are the honest verdicts for
   evidence-free seats (Finding 4) — the detector is correct today and gets sharper, not
   merely different, when the writer lands. A phi-accrual adaptive threshold (Foundational
   methods) is scored only after real inter-heartbeat intervals exist to fit.

### Measurable check

Follow-up row (the detector itself), on the Finding-2 fixture with `now` fixed and the
default horizon:

- `seat_verdicts(...) == {"A": "idle_available", "B": "working", "C": "stalled",
  "D": "zombie_claim", "E": "working_unclaimed", "F": "unknown", "G": "zombie_claim",
  "H": "working"}` — H's board goals are its own open rows once the count is joined, so it
  must not read idle-available; E differs from A only by the `current_row` signal, and
  dropping that signal from seat E's record must flip E to `idle_available` in the test
  (proving the guard is the signal, not the fixture label).
- Boundary: a claimed seat silent exactly 3600 s reads `working`, at 3601 s `stalled`
  (reuse, not reimplementation, of `zombie.py:670-671`).
- Empty-record seat with 0 goals reads `unknown`, never `idle_available`; explicit
  not-live seat with 0 goals reads `gone`.
- A seat whose only row is `in_progress` (or an alias-owned row) reads `working`, never
  `idle_available` — the git22 drift guard carried into the join.
- `python3 -m pytest -q` green with the new tests; class-7 gate case green in
  `python evals/run_evals.py --cases evals/cases`; c07 unchanged and green.

This row (the study file):

- File non-empty: `test -s studies/git12-seat-idle-detection-1210.md`.
- Dated sources: `grep -c "202" studies/git12-seat-idle-detection-1210.md` >= 3
  (8 dated rows in the Sources table).
- Freshness: `python3 tools/study_freshness_check.py studies/git12-seat-idle-detection-1210.md`
  exits 0 (no STALE line) against the 2026-12-10 reference date.
- FIRST-GO markers: `ASKS:`, `BEST:`, `DATA:`, `PLAN:`, `DONE-10/10:` each present.

## Check line

CHECK (brief): `test -s studies/git12-seat-idle-detection-1210.md && grep -c "202" studies/git12-seat-idle-detection-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git12-seat-idle-detection-1210.md` (exit 0)
CHECK (suite): `python3 -m pytest -q` (full suite stays green; this row adds no code)
CHECK (scope): `git status --porcelain` shows only `studies/git12-seat-idle-detection-1210.md` added.

## Row note (for row t_261210204713839228)

READY burst/t_261210204713839228 ca2fe0d

- Prior work reused: `zombie.classify`/`gate` (progress-before-heartbeat, 3600 s horizon),
  `status.report`/`no_work` + stale-claim horizon, `supervisor` seat loop (`IDLE_S`,
  CLAIM-403), `study/worker` heartbeat writer precedent, `meter`/`wake`, and the git22
  (task count), git30 (incumbent/expiry), git40 (supply-x-demand join) and git26
  (SEAT-starved) studies. No prior joint heartbeat-plus-tasks verdict exists (grep-verified
  2026-12-10); the gap is measured, not assumed.
- Gap found: `classify`'s `idle` label conflates fillable (A), working-unclaimed (E) and
  no-evidence (F) seats identically, and burst seats write no heartbeat today — so the
  joint verdict needs the git22 task count, an evidence-presence guard, and a
  `current_row` signal, mapped onto the reused classifier. Heartbeat age alone misreads
  the hung-but-pinging seat C.
- First executable step (follow-up builder row): create `superleader/seat_idle.py` +
  `tests/test_seat_idle.py` per the Winner recipe (consuming the git22 count spec);
  assert the Finding-2 fixture verdicts, the 3600/3601 s boundary, the E-signal flip, and
  the class-7 gate case; then `python3 -m pytest -q` and
  `python evals/run_evals.py --cases evals/cases`.
- Only file changed: `studies/git12-seat-idle-detection-1210.md` (new).
