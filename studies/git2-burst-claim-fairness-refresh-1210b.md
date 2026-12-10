# Burst claim fairness across seats — dated evidence and a ranked recipe

Study date: 2026-12-10
Row: t_26121021190912d15d (SL-GOAL study, git2 replacement, cycle 43). Slug:
`git2-burst-claim-fairness-refresh-1210b`.
Thresholds applied: tools/APIs dated after 2026-10-11 (60 days), methods dated after
2024-12-10 (2 years), long-lived interfaces flagged explicitly and not counted as recent.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git2-burst-claim-fairness-refresh-1210b.md` answering one
  question end to end: what claim order is fair across seats when several seats wake on
  the same tick. Done-when: question, prior-work-read list with file:line, dated sources
  table (>=3 inside thresholds), findings, a ranked recipe with >=3 scored options and a
  named winner, a measurable check, and a check line; the READY line for the row; only the
  new slug changes.
- BEST: reuse-after-audit of fleet material. git31 (row-side latency/fairness) and git40
  (burst pickup recovery) are read first; the gap researched is the cross-seat order inside
  a same-tick burst, which neither holds. No rebuild of `queue.rank` or the atomic
  `claim()`; the recipe extends what exists.
- DATA: baseline before edits on this base `python3 -m pytest -q` (recorded by the row's
  checker: 4203 passed, 4 skipped, 206 xfailed, 72.37 s, 2026-12-10). Code facts read live from `superleader/queue.py`,
  `superleader/wake.py`, `superleader/loop.py`, `superleader/sqlite_board.py`,
  `burst/supervisor.py` with file:line. Reference date for age classes is the study date
  above; every external source was fetched and dated 2026-12-10.
- PLAN: (1) read fleet prior work with file:line evidence; (2) research the gap with dated
  sources only; (3) write this file; (4) checker re-runs the brief CHECK, the freshness
  tool and the full suite; (5) hold each done-when line against the file and fix gaps.
- DONE-10/10: file exists non-empty; `grep -c "202"` >= 3; every Sources-table row inside
  its age threshold (freshness tool exit 0, 5 dated sources); recipe scores 6 options on 7
  weighted criteria with a named winner and a first executable step; READY line present;
  full suite green; only the new slug added.

## Question

(a) When several seats wake on the same tick (a burst) and compute the same candidate
order, what decides today which seat gets which row — and what claim order is fair across
seats: bounded row waits (row-side), no idle seat while it fits an unclaimed row
(seat-side), no double claim (safety), and gain preserved (value stays primary, C9)?
(b) What measurable check, readable from the board and the events log, proves that order
is fair on live weeks (C14: the win must show on weeks no test saw)?

## Prior work read first (fleet first, before any external search)

1. `studies/git31-queue-claim-latency-1210.md` — row-side latency and fairness study:
   winner "keep the 60 s poll + atomic claim + oldest-unclaimed-first as tie-break"; set
   the claim-log and median_task_min=1.0 / yield=0.95 targets. It holds the row-side term
   but no cross-seat rule.
2. `studies/git40-burst-pickup-recovery-1210.md` — burst pickup recovery after a hub-side
   stall: lease/heartbeat/jittered backoff for a dead holder. It holds recovery, not the
   order among live seats while rows still queue.
3. `superleader/queue.py:3-5,71-95` — `value = score/cost` (cost<=0 keeps score), `rank()`
   sorts `(-value, -age_h, id)`; blocked rows are dropped; `biggest()` takes the head.
4. `superleader/wake.py:62,99,117-151` — `plan()` picks my assigned rows first, else the
   biggest unassigned row my `_fits` allows. Per-seat decision, no shared state read.
5. `superleader/loop.py:148-193` — one wake claims the plan's `take` (`board.claim` at
   :186) and writes the `WAKE ... took ...` note; no fairness account is written.
6. `superleader/sqlite_board.py:314-342` — atomic `BEGIN IMMEDIATE` claim; a second claim
   of a held row fails 409; re-claim by the holder is a no-op.
7. `burst/supervisor.py:31-32` — `NAP_S = 60` and `IDLE_S = 20*60`: every seat on a runner
   wakes on the same 60 s tick, so same-tick multi-seat wakes (bursts) are the normal case.

Gap, stated once: prior work holds the row-side starvation term and the recovery
mechanism; neither holds a rule for cross-seat order inside a same-tick burst, where the
order today is decided by which process calls `claim()` first.

## Sources

| # | Source | Date | URL / identifier | Age class | Used for |
|---|--------|------|------------------|-----------|----------|
| S1 | Kueue Admission Fair Sharing docs (order workloads by each LocalQueue's decaying usage; `usageHalfLifeTime`; entry penalty; per-queue weight) | 2026-11-30 | https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/ | tool (60d) | The seat-side term: per-seat decaying usage with an entry penalty so one seat cannot drain its fit set in a burst before its usage is re-accounted; weights for seat strength |
| S2 | Kueue Fair Sharing docs (dominant-resource-share ordering; proof that fair-sharing preemption cannot cycle between two workloads) | 2026-11-30 | https://kueue.sigs.k8s.io/docs/concepts/fair_sharing/ | tool (60d) | The proof pattern for a scalar fairness order: a strict scalar share order cannot oscillate rows between seats; adopt the proof shape in the test |
| S3 | TOPAS: workflow-aware prefix-state scheduling for multi-agent LLM serving (arXiv:2608.25523v2; task-level aging to prevent starvation) | 2026-12-07 | https://arxiv.org/abs/2608.25523 | model (60d) | Aging as a bounded anti-starvation overlay that keeps the primary objective; JCT gains reported under the aging mechanism |
| S4 | Restoring fair hrtick re-arming after same-task repicks in the Linux EEVDF scheduler (arXiv:2611.19893) | 2026-11-15 | https://arxiv.org/abs/2611.19893 | method (2y) | The defect shape: a same-task repick bypasses the fairness bookkeeping path, so fairness state goes stale; the burst re-pick needs its account refreshed too |
| S5 | (Near-)Pareto-optimal synthesized OS-level scheduling for serverless systems, SoCC '26 (arXiv:2611.35986) | 2026-11-26 | https://arxiv.org/abs/2611.35986 | benchmark (60d) | Scheduler trade-offs are tunable, not fixed: the fairness/aging strength belongs in config with a measured check, not as a rewrite |

Recent sources inside thresholds: S1, S2, S3, S4, S5 = 5 sources. Page-stated dates (Kueue
pages: "Last modified November 30, 2026"); arXiv version dates as published in the API
feed; all fetched 2026-12-10.

## Foundational methods (not counted in the dated tally above)

- Waldspurger & Weihl, "Lottery Scheduling" (USENIX USITS 1994): a client's realized share
  never lags its entitlement by more than one stride/ticket. Proven math, any age. This is
  the audit bound any seat-side term must reach in simulation.
- Weighted fair queuing (Parekh & Gallager): the same bound family for weighted shares.
- Max-min fairness / water-filling: the reserve-the-tail interpretation used for the
  low-value rows below the fairness floor.

## Findings

1. **Today's order is value-primary per seat, and nothing else.** `queue.py:71-95` sorts
   `(-value, -age_h, id)`; equal values are rare, so the age term almost never fires.
   Row-side starvation risk (the gap git31 named) is real but the mechanism is unchanged.
2. **A burst race degenerates to a process race.** Every woken seat computes the same
   ranked list from the same shared board (`wake.py:117` -> `loop.py:186`) and the atomic
   claim is first-call-wins (`sqlite_board.py:334`). The winner is the fastest process, not
   the fair order: with `NAP_S = 60` (`supervisor.py:32`) all seats contend at once.
3. **The fairness-bookkeeping gap (S4).** The EEVDF fix shows that a repick on the fast
   path skips the fairness accounting path, leaving fairness state stale. Our loop has the
   same shape and worse: a seat that re-picks the same row in the next burst refreshes
   nothing, because no seat-fairness account exists at all.
4. **Seat-side starvation is structural, not accidental.** `_fits` gating (`wake.py:149-151`)
   plus value-primary order means a cheap seat's candidates are the low-value rows, which
   surface only when stronger seats stop taking them: the seat idles while it fits
   unclaimed rows, because no term bounds how often a seat may be skipped.
5. **The seat-side term with a burst guard already exists as a pattern (S1).** Kueue
   orders by decaying usage per queue, applies an entry penalty at admission so a burst of
   submissions cannot drain the queue before usage updates, and weights queues. Mapping:
   seat -> LocalQueue, claim -> admission, row value -> resource usage, seat strength ->
   queue weight.
6. **A scalar order is provably safe (S2).** Kueue's fair-sharing proof shows a strict
   scalar-share order cannot cycle (A preempts B implies B never preempts A). A bounded
   age/usage overlay over the value order therefore cannot flip-flop rows between seats;
   the same proof shape becomes the test's no-oscillation assertion.
7. **Aging preserves the primary objective (S3).** TOPAS keeps prefix locality and
   workflow progress as the objective and adds task-level aging against starvation, with
   measured JCT gains. Aging strength is a knob, not a rewrite — which is exactly the
   bounded-overlay recipe this row needs.
8. **Trade-offs belong in config (S5).** Synthesized-scheduler results show one fixed
   heuristic loses somewhere on the latency/cost trade-off; the fairness strength must be
   a named constant with a measured live check, adjustable when live weeks move it.
9. **The audit bound is known math (foundational).** Lottery/stride and WFQ give the
   per-seat bound: realized share within one ticket of entitlement. The simulation check
   below uses that bound; nothing weaker counts as fair.

## Ranked recipe

### Criteria (weights stated before scoring)

| Criterion | Weight | What 5 means |
|-----------|--------|--------------|
| C1 Gain preservation (value stays primary; C9) | 0.20 | The goal order is untouched when rows are young |
| C2 Row starvation bound (max claim wait) | 0.15 | Max wait provably bounded; aged rows always surface |
| C3 Seat fairness (idle-with-fit, share skew) | 0.15 | Every seat's share within the ticket bound; no idle-with-fit seat |
| C4 Duplicate safety | 0.10 | Atomic claim unchanged |
| C5 Burst determinism | 0.10 | Burst outcome follows the order, not the process race |
| C6 Implementation cost | 0.15 | Stdlib, extends existing modules, no new files under docs/ |
| C7 Measurability | 0.15 | Check readable from board/events on live weeks (C6, C14) |

### Options scored

| Option | C1 0.20 | C2 0.15 | C3 0.15 | C4 0.10 | C5 0.10 | C6 0.15 | C7 0.15 | Weighted total |
|--------|---------|---------|---------|---------|---------|---------|---------|----------------|
| A. Keep rule; add the claim log only | 5 | 1 | 1 | 5 | 1 | 5 | 5 | 3.40 |
| B. Linear age boost: value + k*age_h, capped | 4 | 4 | 2 | 5 | 3 | 4 | 4 | 3.70 |
| C. Seat fair share: decaying usage + entry penalty + capped age floor + random tie-break | 4 | 5 | 5 | 5 | 4 | 3 | 5 | 4.40 |
| D. Full stride scheduling per seat (virtual finish time) | 4 | 5 | 5 | 5 | 5 | 2 | 4 | 4.20 |
| E. Randomized burst de-correlation only (jittered offset) | 3 | 1 | 2 | 5 | 4 | 4 | 3 | 3.00 |
| F. Strict FIFO over rows (drop the value order) | 1 | 5 | 3 | 5 | 4 | 4 | 4 | 3.50 |

Why the losers lose: **A** measures but fixes nothing — the burst race and seat
starvation stay. **B** bounds row waits but leaves the seat-side term (and the burst
exploitation) open. **D** reaches the exact bound with a scheduler's worth of machinery
(C6); adopt its virtual-time bound as the test target, not as the implementation. **E**
de-correlates the race but starves rows as before. **F** drops gain-per-cost as the
primary order, which violates C9 — fairness may never reorder goal-first work.

### Winner

**Option C — seat fair share as a bounded overlay on the value order**: per-seat decaying
usage with an entry penalty (S1, finding 5), the capped age term as the row-side floor
(B's surviving part, findings 1-3 and S3), the atomic claim untouched (finding 2, C4), and
a random tie-break only among exact value ties (E's surviving part) to de-correlate the
burst race. Take from the losers: D's virtual-finish audit bound becomes the simulation
test (finding 9); A's claim log becomes C's measurement half (C7) — C without measurement
is unfalsifiable, and an unfalsifiable fairness rule cannot pass C6's end point.

### Executable steps for the follow-up builder row

1. **S1 Red test first.** `tests/test_claim_fairness_1210b.py` (new): a simulated burst
   (12 seats, 40 rows, values across the real range) asserts today's order leaves at least
   one fit-able row unclaimed past W_max and that one seat's burst claims drain its whole
   fit set. Fails red on the current code; passes only after S2-S4.
2. **S2 New small module** `superleader/fairshare.py` (stdlib only): per-seat decaying
   usage (EWMA, half-life default 24 h), entry penalty = row value applied at claim before
   anything else, per-seat weight default 1.0; append-only usage events; read at `plan()`.
3. **S3 Row-side floor** in `superleader/queue.py:79-95`: `value_eff = value +
   min(k*age_h, cap)`, `k = 0.01`, `cap = 0.5 * max value in the batch`. Equal ages keep
   the value order unchanged (C9); an aged row can outrank only within the cap (C2).
4. **S4 Seat-side overlay** in `superleader/wake.py:117` `plan()`: read the shared usage
   ledger; a seat with deficit < 0 takes only rows below the fairness floor while any
   deficit >= 0 seat fits it — the low-value tail becomes the fairness reserve
   (max-min/water-filling, foundational); exact ties break randomly.
5. **S5 Keep `sqlite_board.py:314-342` untouched** — duplicate safety stays atomic.
6. **S6 Measurement** in `superleader/loop.py` after :186: append the usage event /
   claim-wait fact best-effort; a failed write never blocks a claim; replay-safe
   append-only.
7. **S7 Live check from events**: p95 claim wait <= 15 min; every unclaimed row older than
   4 h appears in the next plan (starvation clock); seat idle-with-fit <= 2%; simulated
   share skew <= 1 ticket vs entitlement (finding 9); full suite green.
8. **S8 Config**: k, cap, half-life as named constants in `fairshare.py` with documented
   defaults; no new files under docs/.

### First executable step (follow-up builder row)

`tests/test_claim_fairness_1210b.py` (new) — it must fail on the current order (the
starvation and burst-drain cases) and pass after S2-S4. Nothing ships before that test is
red.

## Measurement targets (the check this study sets)

- `median_task_min <= 1.0` (git31's target, unchanged — the goal order is not traded away).
- `claim_wait_p99 <= 240 min` (W_max = 4 h): no row waits beyond it while a fit-able seat
  is idle.
- `seat_idle_with_fit <= 2%`: of (seat, tick) pairs, at most this fraction have the seat
  idle while an unclaimed row it fits is older than the fairness floor.
- `share_skew <= 1 ticket` per rolling 24 h against each seat's entitlement (the
  lottery/WFQ bound, finding 9).
- Simulated: 0 rows starve past W_max; 0 double claims.
- The win must re-appear on unseen live weeks (C14): these targets are re-measured from
  events on live weeks, not only in simulation; a target met only in simulation is not
  evidence.

## Risks and open questions

- Aging can promote stale junk rows; the cap bounds it (0.5 x batch max value), and the
  live gain check catches drift — if gain drops, lower k, do not raise the cap.
- The shared usage ledger adds board-path state; keep it best-effort and append-only; a
  corrupt line is skipped, never fatal.
- A per-seat `plan()` reading shared usage gives window fairness (one burst = one step),
  not per-burst exact fairness; the bound is asserted over the rolling window only.
- Open: whether the fairness floor uses row value or seat cost — the simulation in S1
  measures both; pick by the measured share skew, not by feel.

## Row handoff note

- Row READY at push (posted by the pusher with the pushed head sha, per
  `docs/howto/landing.md:38`): `READY burst/t_26121021190912d15d <sha of pushed head>`.
- The in-file ready line below names the commit whose content is this study deliverable;
  the row note names the pushed head, recorded at push.
- READY burst/t_26121021190912d15d 3a19b6af (content commit; row note carries the pushed
  head sha)

## FILES

- studies/git2-burst-claim-fairness-refresh-1210b.md (new)

## Check line

CHECK: `test -s studies/git2-burst-claim-fairness-refresh-1210b.md && python3 tools/study_freshness_check.py studies/git2-burst-claim-fairness-refresh-1210b.md` (must exit 0; 5 dated sources inside thresholds).
CHECK (brief): `test -s studies/git2-burst-claim-fairness-refresh-1210b.md && grep -c "202" studies/git2-burst-claim-fairness-refresh-1210b.md`.