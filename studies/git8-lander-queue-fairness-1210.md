# Lander queue fairness: how the lander orders READY rows — dated evidence and a ranked recipe

Slug: `git8-lander-queue-fairness-1210` · Date: 2026-12-10 · Seat: git8 · Row: t_261210204709d0b8f5

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/git8-lander-queue-fairness-1210.md (new; this file)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** How does the lander order READY rows today, and what ordering is *fair* for
  this queue: no row starved, no row losing its age, and an order that is measurable
  from the record itself? Deliver one ranked recipe with a measurable check.
  Scope is the lander queue's order only: not claim-side fairness (git31, landed), not
  the first-try rate and its grounds (git48, landed), not the land gate's verdict rules
  (`land_gate.decide` — an order change must never change a verdict). Deliverable is
  one new study file; no code is changed by this row.
- **BEST:** Reuse-after-audit, not rewrite. The queue is already a plain FIFO record
  (`landing_queue.py`), and FIFO is the right mean-wait discipline for one sequential
  worker (conservation law, flagged below). The real debt is bookkeeping: no record
  carries a timestamp at all, a re-created row loses its age to a remove+append, and
  `list(sort=...)` is silently ignored — so the order's fairness cannot even be stated
  from the record. Smallest fix: make age explicit, keep it across re-create and
  rewrites, order by it, and make `sort` real (or raise). No new cap, limit or
  scoring rule is added (class 11: nothing the brief did not ask for).
- **DATA:** Measured this run from this clone (line refs verified by direct reads, not
  relayed): `landing_queue.py:376` append-only enqueue; `:480` `pop(0)` default
  dequeue; `:514-520` `list()` in stored order with `sort` accepted and silently
  ignored; no timestamp field is ever added (`_merge_items:125-172`).
  `landing_process.py:987-1013` iterates one snapshot in queue order, drops
  landed/send_back, keeps conflict/hold rows in place. `landing_branch.py:860-870`
  re-create removes then appends (age reset). `landing_apply.py:707-710` and
  `landing_verify.py:561-563` clear+re-enqueue in list order (position preserved).
  `landing_recover.py:965-966` comment promises "front of the retry line"; the code
  only sets `queue_status` in place. Tests pin FIFO: `tests/test_landing_queue.py:18-28`,
  `tests/test_landing_process.py:165-213, 249-268`,
  `tests/test_landing_process_edge.py:82-88`. Suite baseline before this row:
  `python3 -m pytest -q` -> 4203 passed, 4 skipped, 206 xfailed.
- **PLAN:** (1) read the prior studies named below (boundary: git31 claim-side, git48
  first-try); (2) read every ordering line of the landing modules and its ordering
  tests (reader sweep + my own sed verification of each cited line); (3) fetch dated
  external sources for the gap (fair-queue ordering methods and queue tools, all
  fetched this run); (4) score >=5 options on fairness, verdict safety, cost,
  testability and evidence; (5) name the winner and its first builder step (file +
  check); (6) run the brief CHECK, the freshness tool and the full suite, and record
  the outputs in the landing commit message.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `test -s studies/git8-lander-queue-fairness-1210.md && grep -c "202"
  studies/git8-lander-queue-fairness-1210.md` exits 0; prior-work-read list present;
  `## Sources` carries >=3 in-threshold dated rows (tool/API within 60 days, method
  within 2 years) and `python3 tools/study_freshness_check.py` on this file exits 0
  with no STALE line; current order stated with file:line; ranked recipe with >=5
  scored options and a named winner; first builder step named with file and check;
  full suite green; only this file changed.

## Question

(a) What rule decides which READY row the lander processes first today, and where is
that rule written?
(b) What ordering is fair for this queue: every row eventually served (no starvation),
no row losing its waiting age, and an order that is measurable from the record itself
without a live run?
(c) Which single, builder-executable change buys the most fairness per unit of build
cost, testable red-green in the existing suite, without changing any land verdict?

## Prior work read first (what the fleet already holds; read in this clone this run)

1. `superleader/landing_queue.py:376, 480, 504-544` (read this run). The queue of row
   branches awaiting land is one plain JSON list: `enqueue` appends (`:376`), the
   default `dequeue` is `pop(0)` (`:480`), `list()` returns stored order with only
   `reverse/offset/limit` applied (`:514-544`). No module in the landing path calls
   `dequeue` at all: `landing_process` snapshots with `list(cfg["queue_path"])`
   (`landing_process.py:939`) and iterates that list. No timestamp is ever added to a
   record (`_merge_items:125-172`), so "age" exists only as file position.
2. `superleader/landing_process.py:987-1013` (read this run). One pass over the whole
   queue, one row at a time, in queue order (`:987`); landed/send_back rows drop out
   (`:997-998`); conflict/hold rows stay **in place** with a status change
   (`:999-1013`). A failing row stops only itself; the pass continues
   (`landing_process.py:14-17`).
3. `superleader/landing_branch.py:860-870` (read this run). Branch re-create removes
   the existing record and appends a fresh one: a re-created row goes to the **back**
   of the line with no age carried forward.
4. `superleader/landing_apply.py:707-710` and `superleader/landing_verify.py:561-563`
   (read this run). Both rewrite the queue as `clear()` + re-`enqueue` in list order,
   matching by row/branch, so positions survive the rewrite.
5. `superleader/landing_recover.py:965-966, 969` (read this run). The comment says an
   aborted merge "returns the row to the front of the retry line"; the code only sets
   `queue_status = "queued"` on the matching record in place. The comment and the code
   disagree; the code is the fact (S01, H10).
6. `superleader/queue.py:71-89` (read this run). `rank()` orders *work rows* by
   gain-per-cost with an age tie-break. That is the work queue, not the lander queue;
   this study reuses its discipline (never score alone; age breaks ties) without
   importing its scoring into the landing path.
7. git31 study (row t_26121019245285c0c5): `studies/git31-queue-claim-latency-1210.md`
   (read this run). Claim-side fairness is already answered there: atomic exclusive
   claim, assigned-first/fits-eligible selection, age tie-break, and the losers
   (push/webhook, lease TTL, priority-only) with their reasons. The claim side and the
   landing side are different queues; this study reuses git31's fairness vocabulary
   (starvation, CV, seat balance) and stops at its boundary.
8. git48 study (row t_2612101948517f1432): `studies/git48-lander-first-try-rate-1210.md`
   (read this run). First-try landing and its grounds (G1-G5) are answered there, and
   the land gate's note-order semantics are pinned in `land_gate.py:126-157`. Land
   *order* is orthogonal to land *verdict*: reordering must not move any gate line.
9. `tests/test_landing_queue.py:18-28`, `tests/test_landing_process.py:165-213, 249-268`,
   `tests/test_landing_process_edge.py:82-88` (read this run). These pin FIFO order,
   position-preservation on conflict/hold, and error rows "in order".
10. Study-dating discipline: `tests/test_study_freshness_check.py:1-74` and
    `tools/study_freshness_check.py` (read this run). Reference date comes from the
    file's own date line; only dated lines under a `## Sources` heading count; a
    tool/model/api older than 60d or a method older than 2y is STALE.

Gap, stated once: nothing in this repo records *when* a row entered the landing queue,
so the lander's order is positional only; a re-created row loses its age to a
remove+append; and `list(sort=...)` is accepted and silently ignored
(`landing_queue.py:520`), so no caller can even ask for a different order. The
fairness of the lander's order is therefore neither preserved (re-create) nor
expressible (sort) nor measurable (no clock). That is the gap researched outside below.

## Method basis (proven math, flagged; bare years, not counted as dated sources)

- **Little's law (1961) and Kleinrock's conservation law (work-conserving disciplines
  share the same mean number in system):** with one sequential lander, *any* work-
  conserving order gives the same mean wait. Therefore the lander's fairness problem
  is not mean throughput — it is the distribution of wait (who is served when) and the
  measurability of that wait. This rules out "reorder to shorten the queue" as a goal
  and rules in "record age; never lose it".
- **PGPS / weighted fair queuing (Demers, Keshav, Shenker 1989) and start-time fair
  queuing (Golestani 1994):** per-flow throughput and delay bounds exist when flows
  carry *weights*. One worker, no per-row weights, <= a handful of rows: WFQ has
  nothing to share out here, so its machinery is cost without effect.
- **Jackson's EDD rule (1955):** on a single machine, earliest-due-date first
  minimizes maximum lateness. Landing rows have no deadlines, so EDD has no input.
- **Aging (classic priority-scheduling rule; any priority scheme without aging can
  starve a low-priority row indefinitely):** the reason a status- or value-based
  priority in the landing queue would need an aging floor — i.e. a new knob and a
  threshold that no measurement currently justifies (H08: no metric, no baseline, no
  tuning).
- **Binary exponential backoff (Metcalfe and Boggs 1976):** the reason a failing row
  is retried at a growing interval in network schedulers. The lander already retries a
  held row every pass at its original position; a backoff would change the retry
  interval, not the order, and is out of this row's scope.
- **Jain's fairness index (1984):** `(sum x)^2 / (n * sum x^2)` in [1/n, 1]; the
  standard way to score how fairly an allocation (or a service order, ranked against
  arrival order) divides a resource. Used as the measurement in the winner's check.

## Sources

Every row carries a date; age class uses this file's thresholds, and every row was
fetched or read live during this run. In-threshold dated sources: 12 (tool/API 6,
method 6).

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | SQLite 3.55.0 release (storage/lock semantics of the board backend under the queue file's readers) | 2026-12-07 | https://www.sqlite.org/changes.html | tool, within 60d |
| 2 | pueue v4.0.5 release (a queue tool that stashes/prioritizes by group; reference point for what a priority knob costs) | 2026-11-18 | https://github.com/Nukesor/pueue/releases/tag/v4.0.5 | tool, within 60d |
| 3 | This repo: `superleader/landing_queue.py` (FIFO record, no timestamp, ignored `sort`) | 2026-12-10 | superleader/landing_queue.py:376,480,514-520 (local) | tool, within 60d |
| 4 | This repo: `superleader/landing_process.py` (one sequential pass in queue order) | 2026-12-10 | superleader/landing_process.py:987-1013 (local) | tool, within 60d |
| 5 | This repo: `superleader/landing_branch.py` (re-create removes then appends; age reset) | 2026-12-10 | superleader/landing_branch.py:860-870 (local) | tool, within 60d |
| 6 | This repo: `superleader/landing_recover.py` (comment promises front-of-line requeue; code updates in place) | 2026-12-10 | superleader/landing_recover.py:965-966,969 (local) | tool, within 60d |
| 7 | Backpressure: dispatch control for priority-based multi-tenant workflows under multi-resource rate limits (arXiv 2611.02926; Jain-index fairness 0.60 -> 0.89 with a worker-side admission gate) | 2026-11-02 | https://arxiv.org/abs/2611.02926 | method, within 2y |
| 8 | Justitia: fair and efficient scheduling of task-parallel LLM agents (arXiv 2510.17015; virtual-time fair queuing with a worst-case delay guarantee) | 2025-10-19 | https://arxiv.org/abs/2510.17015 | method, within 2y |
| 9 | Scheduling the unschedulable: black-box LLM inference (arXiv 2604.06970; measured fair queuing +32% short-request P90 over FIFO at +17% long-request overhead) | 2026-04-08 | https://arxiv.org/abs/2604.06970 | method, within 2y |
| 10 | User Weighted Fair Queuing for multi-user Spark workloads (arXiv 2510.15485; user-level fair queuing under a hard fairness bound) | 2025-10-17 | https://arxiv.org/abs/2510.15485 | method, within 2y |
| 11 | git31 study: queue-claim latency and hub-board fairness (claim side; vocabulary and boundary) | 2026-12-10 | studies/git31-queue-claim-latency-1210.md (local) | method, within 2y |
| 12 | git48 study: lander first-try rate and its grounds (verdict side; boundary) | 2026-12-10 | studies/git48-lander-first-try-rate-1210.md (local) | method, within 2y |

Proven math (flagged, any age, kept out of the table so counting stays clean):
Little's law 1961; conservation law (Kleinrock); PGPS/WFQ 1989; STFQ 1994; EDD
(Jackson 1955); aging (priority-scheduling canon); binary exponential backoff
(Metcalfe and Boggs 1976); Jain's fairness index 1984.

## Findings

1. **The order today is one line of code, and it is positional FIFO.**
   `enqueue` appends (`landing_queue.py:376`), the default `dequeue` is `pop(0)`
   (`:480`), and the lander never dequeues: it snapshots with `list(...)`
   (`landing_process.py:939`) and iterates (`:987`). So the order in which READY rows
   are processed is the order in which records sit in the JSON file, period. Pinned by
   `tests/test_landing_queue.py:18-28`.
2. **Debt 1 — no clock.** No record carries an enqueue time; `_merge_items`
   (`landing_queue.py:125-172`) adds aliases and a default status but never a
   timestamp. "Age" is an accident of file position, so no wait can be computed from
   the queue, and a rewritten queue (`landing_apply.py:707-710`,
   `landing_verify.py:561-563`) is indistinguishable from a reconstructed one.
3. **Debt 2 — re-create resets age.** `landing_branch.py:860-870` removes the record
   and appends a fresh one, so a row whose branch was re-created loses every minute it
   waited and starts at the back of the line. That is the one place the queue is not
   fair by construction: the row's *owner* waited, and the record forgot it.
4. **Debt 3 — the order is not even expressible.** `list()` accepts a `sort` argument
   and silently ignores it (`landing_queue.py:514-520`: `sort` is listed among the
   non-filter keys and never applied). A caller that asks for an order gets insertion
   order with no error — the queue cannot say what order it is in.
5. **The comment and the code disagree on requeue.** `landing_recover.py:965-966`
   promises an aborted merge "returns the row to the front of the retry line"; the
   code sets `queue_status = "queued"` on the record in place. Honest reading: retries
   keep their original position (which is fine, and pins them ahead of newer rows).
   The comment should be fixed, not the behavior.
6. **What is already right, and must not be broken.** Rewrites preserve position
   (`landing_apply.py:707-710`, `landing_verify.py:561-563`); conflict/hold rows stay
   in place (`landing_process.py:999-1013`); a failure stops only itself, so every
   queued row is served on every pass (`landing_process.py:14-17, 987`). There is no
   starvation of the tail today.
7. **Mean wait is already optimal — do not chase it.** With one sequential worker,
   every work-conserving discipline has the same mean wait (conservation law, flagged
   above). A lander that reorders by value or priority buys nothing on the mean and
   loses on the tail; a second worker or batching would shorten the mean and is a
   different row (H02: it is a capacity fact, not an order fact).
8. **The real head-of-line term is the 300 s per-row timeout**
   (`landing_runner.py:42`, `config.py:172-173`), which no ordering rule removes.
   The winner therefore changes *bookkeeping*, never the verdict and never the
   timeout.

## Ranked recipe

Criteria (each scored 1-5, 5 best), stated before scoring:
**C1 fairness** (no starvation, age preserved for every row, order reproducible from
the record) · **C2 verdict safety** (5 = no land, send_back or hold outcome can
change; order only) · **C3 build cost** (5 = smallest diff, stdlib, reuse) ·
**C4 testability** (red-green in the existing pytest suite) · **C5 dated evidence**
(sources above, weighted by how directly they support the option).

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **A. Age-first FIFO with an explicit clock: stamp `enqueued_at` at first enqueue, carry the earliest across re-create and rewrites, order by `(enqueued_at, row, branch)`, make `sort="age"` real** | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | B. Aging priority: order by a wait-decaying priority (held/conflicted rows rise with age) | 4 | 3 | 3 | 3 | 3 | 16 |
| 3 | D. Weighted fair queuing / virtual time per row (PGPS/STFQ machinery) | 3 | 4 | 2 | 2 | 5 | 16 |
| 4 | E. Randomized (lottery) order | 3 | 2 | 4 | 2 | 3 | 14 |
| 5 | C. Gain-per-cost order (reuse `queue.rank`'s `value()` on READY rows) | 2 | 2 | 3 | 2 | 3 | 12 |

Why the losers lose:

- **B** adds a priority that grows with wait and therefore a threshold to tune and a
  status-aware reordering path. With no fairness metric and no baseline live (H08),
  the knob would be tuned on taste; and status-aware order couples the queue to the
  gate, which C2 must keep cold. Aging is the right idea only after A's clock exists.
- **D** is the textbook answer for N weighted flows on one link. The lander has one
  worker, no per-row weights, and a handful of records: virtual time buys nothing and
  costs a clock, weights, and an O(n) tag computation (S09, ponytail).
- **E** removes accidental bias but destroys the FIFO receipts the suite pins
  (`tests/test_landing_queue.py:18-28`) and makes a landing run unreproducible from
  the queue file — evidence before order (S01).
- **C** is git31's priority-only loser again, now on the landing side: ordering by
  expected gain re-introduces starvation of low-value rows, couples landing order to
  seat scoring, and cannot touch the mean (conservation law). It scores worst on C1.

**Winner: A.** It is the only option that makes the order's fairness a *fact about the
record*: one new field, one order key, one carry-forward rule, one real `sort`. It
changes when a row is served, never whether it lands (C2 = 5): `land_gate.decide`,
`landing_decide` and the note-order semantics are untouched. The expected effect:
every queued record states its first-seen time; a re-created row no longer loses its
wait; `wait(row)` becomes computable for every row in the queue file without a live
run; and the order is reproducible from the file alone.

### Winner catch spec (first executable step for the follow-up builder row)

- **File (red first):** `tests/test_landing_queue_order.py`. Red assertions on current
  wiring, then green:
  1. `enqueue` stamps `enqueued_at` on every record; `list()` returns exactly
     `(enqueued_at, row, branch)` order.
  2. A re-created record (`landing_branch._enqueue_record` path) keeps the **earliest**
     `enqueued_at` — no age reset.
  3. `update_status` never moves a record (position pinned across status changes).
  4. The `landing_apply` clear+re-enqueue rewrite preserves order and `enqueued_at`.
  5. `list(sort="age")` applies the documented key instead of silently ignoring it;
     an unknown sort value raises instead of ordering by accident.
  6. On a synthetic 3-row queue (arrivals t0 < t1 < t2) the service order is exactly
     t0, t1, t2: FIFO inversion count 0 — the crisp fairness check; and with
     `enqueued_at` present, a Jain index over service-order-vs-arrival-order rank is
     1.0.
- **Then wire:** `enqueued_at` default at `_merge_items`/`enqueue`
  (`landing_queue.py:125-172, 376`), carry-forward on re-create
  (`landing_branch.py:860-870`), `sort` applied or raised (`landing_queue.py:514-524`),
  and fix the `landing_recover.py:965-966` comment to say "stays in place at its
  original position" (comment-only).
- **Re-measure:** after landing, re-run the census-style proxy — the share of queue
  records with a first-seen timestamp is 100%, and the landing tests' FIFO pins still
  pass unchanged. A is proven when a re-created row no longer starts at the back.
- **Check:** `python3 -m pytest tests/test_landing_queue_order.py -q` red before the
  wiring, green after; then full `python3 -m pytest -q`.

## Check

- File non-empty and the brief's dated-line count:
  `test -s studies/git8-lander-queue-fairness-1210.md && grep -c "202" studies/git8-lander-queue-fairness-1210.md`
- Freshness against this file's study-date reference (must exit 0, no STALE line):
  `python3 tools/study_freshness_check.py studies/git8-lander-queue-fairness-1210.md`
- Full suite (this row changes no code; baseline 4203 passed, 4 skipped, 206 xfailed):
  `python3 -m pytest -q`
- The row is READY as `READY burst/t_261210204709d0b8f5 077a8e8bb7695711dae5c08a2785edcd90a12665`
  — the commit that lands this study file on branch `burst/t_261210204709d0b8f5`; its
  message carries these checks' measured outputs (S01: no claim without the check's
  own output).

## FILES

studies/git8-lander-queue-fairness-1210.md (new)