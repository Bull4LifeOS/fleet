# Landing order inside batches: what ordered the 00:06 wave, and what a leader can predict next wave

Slug: `wave-landing-order-1210` · Date: 2026-12-11 · Seat: git5 · Row: t_26121100123066e2da

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/wave-landing-order-1210.md (new; this file)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Landing order inside batches. The brief gives two batches on
  2026-12-11: 00:06:22-00:06:36Z five SEEN rows (git45, git9, git4, git46, git5),
  then 00:07:07-00:07:10Z five older hygiene rows (git14, git11, git10, git16,
  git8); compare with the 2026-12-10 23:49:23-23:51:54Z wave. Which ordering
  variables are visible (READY time? seat? source wave?) and what ranked,
  testable predictions can a leader make next wave? Deliverable: this one new
  study file — evidence table (row ids + timestamps / artifact + at-time),
  >=5 dated sources, ranked conclusion (first = do first). No code changes.
- **BEST:** Reuse-after-audit. The mechanism is already settled by the landed
  git8 lander-queue study (positional FIFO snapshot, no clock on records); it
  was never tested against an actual wave. This study reuses that mechanism,
  the git31 claim-side vocabulary, and the ready-proof gate definitions, and
  adds only the missing measurement: the main first-parent sequence in this
  clone (the in-repo landing order) against the brief's board windows, scored
  by pairwise inversions for each candidate variable (commit/author time,
  main position, row-creation time, seat number).
- **DATA:** Measured 2026-12-11 in this clone, not relayed. (1) Brief windows
  are brief-only: no board database is stored in this repo, so those clock
  times cannot be re-read here; dates are assigned 2026-12-10 / 2026-12-11 from
  the row id context (t_261211...) and flagged as an assignment. (2) Git main
  first-parent order (558 commits at HEAD 2804a73, `git log --first-parent
  main`, author times converted to UTC): the 00:03:33-00:04:30Z cluster
  mainIdx 535-539 is exactly git45, git9, git4, git46, git5 — the brief's SEEN
  seats in the brief's order, 0/10 pairwise inversions vs author time.
  (3) The hygiene seats' commits sit at mainIdx 505 (git14), 508 (git11), 510
  (git8), 519 (git10), 527 (git16) — main order git14, git11, git8, git10,
  git16 vs brief order git14, git11, git10, git16, git8 = 2/10 inversions,
  both from git8 landing last. (4) The 23:49 wave seats/order are not given in
  the brief; the candidate block is mainIdx 514-534 (21 commits authored
  23:44:39-23:47:04Z on 2026-12-10, author monotonic in main order). (5) No
  commit by git14/git11/git10/git16/git8 exists in the all-refs log authored
  2026-12-11T00:00-00:10Z. Code facts verified by direct read:
  `landing_process.py:983-987` (one snapshot, iterated in stored order),
  `landing_queue.py:371-376` (append), `:480` (`pop(0)`), `:514` onward
  (`sort` accepted, not applied — filters exclude it).
- **PLAN:** (1) reader sweep of studies/ and landing code; (2) git measurements
  above with inversion counts per variable; (3) cross-check brief batches
  against main sequence and all-refs log (the hygiene discrepancy is a
  finding, not a rounding error); (4) score >=4 leader rules on
  predictability, verdict safety, cost, testability, evidence; (5) name the
  winner, its first builder step, and falsifiable next-wave predictions;
  (6) run the brief CHECK, the freshness checker, and the full suite via the
  checker sub-agent, then commit only this file.
- **DONE-10/10:** file exists non-empty; stand-down checked first (target
  absent before this write); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave-landing-order-1210.md`
  >= 5; `python3 tools/study_freshness_check.py` on this file exits 0 with no
  STALE line; evidence table carries row ids + timestamps / artifact +
  at-time; >=5 in-threshold dated sources under `## Sources`; ranked
  conclusion with first = do first; full suite green; only this file changed.

## Question

(a) Inside one landing batch, what decides which row lands first: READY/enqueue
time, seat, row-creation time, commit time, or the batch/pass it arrived in?
(b) Why did a SEEN batch (commits authored 2026-12-11 00:03:33-00:04:30Z) get
board times 00:06:22-00:06:36Z while older hygiene rows got 00:07:07-00:07:10Z,
and how does the 2026-12-10 23:49:23-23:51:54Z wave compare?
(c) Which one leader rule, applied next wave, predicts within-batch order best
— and how will the leader know it failed?

## Prior work read first (this clone, this run)

1. `studies/git8-lander-queue-fairness-1210.md:177-214,249-255` — the mechanism:
   positional FIFO, no enqueue clock, re-create removes then appends (age
   reset), `list(sort=...)` silently ignored; winner = stamp `enqueued_at`,
   carry earliest across re-create, order by `(enqueued_at, row, branch)`.
   Reused here as the hypothesis to test against wave data; its boundary
   note (`:209-210`: batching/second worker is capacity, not order) is kept.
2. `studies/git31-queue-claim-latency-1210.md:108-120` — claim-side cadence
   (`NAP_S = 60` s poll, busy-seat bound) and first-seen vocabulary. Claim
   order and landing order are different queues; only the vocabulary is reused.
3. `studies/ready-proof-taxonomy-1210.md:88-95` — board notes (READY/FIX/
   LANDED/SEEN with timestamps) are not stored in this clone (`.superleader/`
   is gitignored); tallies must be git-derived and labelled as such. This is
   why the brief's board windows below are marked brief-sourced throughout.
4. `superleader/landing_process.py:974-1018` (read this run) — one pass over
   one `_load_records` snapshot (`:983`), processed in snapshot order (`:987`);
   landed/send_back leave, conflict/hold stay in place (`:1001-1015`).
5. `superleader/landing_queue.py:371-376,480,514-520` (read this run) —
   `enqueue` appends, default `dequeue` is `pop(0)`, `list()` returns stored
   order and never applies `sort` (it is in the non-filter key set).
6. Brief predecessors named in the row (`lander-wave-batching` git2,
   `ready-proof-strict-rule` git3, `first-seen-duration-drivers` git18):
   **not found under those slugs in this clone** (repo-wide search, 0 matches).
   The seat-number files that do exist are `studies/git2-burst-claim-
   fairness-refresh-1210b.md`, `studies/git3-quota-aware-queue-scheduling-
   1210.md`, `studies/git18-fix-round-trip-time-1210.md`. They are cited by
   their real names where used; nothing in this study depends on the
   brief's slug names.

Gap, stated once: git8 settled *how the queue orders records in code*, but no
study measured whether that order matches an actual wave — nor separated
within-batch order (queue position) from batch formation (which pass/sweep a
row fell into), nor checked whether board-wave times and git merge order are
even the same clock. That measurement is this study.

## Method basis (proven math, flagged; bare years, not counted as dated sources)

- **Kendall tau / inversion counting (1938):** for two orderings of the same
  n items, count discordant pairs out of n*(n-1)/2; 0 = identical order,
  half = uncorrelated. With n=5 there are 10 pairs, so one swapped item
  (git8 in the hygiene batch) produces exactly 2 inversions.
- **Little's law (1961) and the conservation law:** one sequential lander
  gives the same mean wait under any work-conserving order (git8 `:122-129`);
  order questions are therefore about *who waits*, never about mean speed.
- **ECDF / snapshot semantics:** a pass that iterates a snapshot taken at
  pass start cannot see rows enqueued after the snapshot; batch boundaries
  are snapshot times, not row properties. This is the formal version of
  `landing_process.py:983-987`.

## Evidence

### E1. Brief windows (brief-sourced; dates assigned from row context, not re-readable in this clone)

| Window (assigned date) | Batch | Seats in brief list order | Source |
|---|---|---|---|
| 2026-12-11T00:06:22Z-00:06:36Z | SEEN | git45, git9, git4, git46, git5 | row t_26121100123066e2da brief |
| 2026-12-11T00:07:07Z-00:07:10Z | hygiene | git14, git11, git10, git16, git8 | row t_26121100123066e2da brief |
| 2026-12-10T23:49:23Z-23:51:54Z | wave (seats not given) | — | row t_26121100123066e2da brief |

Spans (first-to-last listed time, interiors unknown): SEEN 14 s over 5 rows,
hygiene 3 s over 5 rows, 23:49 wave 151 s (row count not given). Gap between
the 00:06 and 00:07 batches: 31 s (00:06:36Z -> 00:07:07Z).

### E2. Measured git main sequence (this clone, 2026-12-11; first-parent, author == committer on every row below)

SEEN batch identified as the consecutive mainIdx 535-539 cluster — the only
5-commit cluster whose seats are exactly {git45, git9, git4, git46, git5}:

| mainIdx | Seat | Commit (UTC, author) | Row id in commit subject |
|---|---|---|---|
| 535 | git45 | 54a75b7 2026-12-11T00:03:33Z | t_26121021195779e26f |
| 536 | git9 | 3c1e450 2026-12-11T00:03:50Z | t_2612102124494fc015 |
| 537 | git4 | 4faaa20 2026-12-11T00:03:59Z | t_26121020470405300e |
| 538 | git46 | 615f5a0 2026-12-11T00:04:14Z | t_261210211958a0eab8 |
| 539 | git5 | 7596541 2026-12-11T00:04:30Z | t_261210212448e7c9cf |

Brief SEEN order git45, git9, git4, git46, git5 == main order == author-time
order: **0/10 inversions** vs commit time. Vs row-creation time embedded in
the row id (git4 2026-12-10T20:47:04Z earliest, git9 latest):
**4/10 inversions**. Vs seat number ascending: **6/10 inversions**.
Lag from first/last author time to first/last brief time: 169 s / 126 s —
consistent with the brief times being post-commit board events (READY/land
notes), not commit times.

Hygiene seats' only commits in the window (all on main, none NOT-main):

| mainIdx | Seat | Commit (UTC, author) | Row id |
|---|---|---|---|
| 505 | git14 | 2836db5 2026-12-10T23:12:05Z | t_261210204717552cad |
| 508 | git11 | 546f998 2026-12-10T23:12:46Z | t_261210204712df5da5 |
| 510 | git8 | dfc7e4f 2026-12-10T23:13:12Z | t_261210204709d0b8f5 |
| 519 | git10 | 2dbafe7 2026-12-10T23:45:07Z | t_2612102047109fa0e0 |
| 527 | git16 | 658506e 2026-12-10T23:46:27Z | t_26121020472149da9f |

Main/author order: git14, git11, git8, git10, git16. Brief order: git14,
git11, git10, git16, git8 = **2/10 inversions vs commit/main order** (git8
behind git10 and git16), **7/10 vs row-creation time**, **7/10 vs seat
number**. All-refs check: no commit by these five seats is authored in
2026-12-11T00:00:00Z-00:10:00Z. If the brief's 00:07:07Z time were the merge
time of these commits, their lag would be 1240-3302 s and they would sit on
main *after* mainIdx 539; they sit at 505-527, *before* it.

23:49 candidate block (identification by timing proximity only — brief gives
no seats): mainIdx 514-534, 21 commits authored 2026-12-10T23:44:39Z to
23:47:04Z, author times strictly monotonic in main order, seats in main
order: git5, git2, git29, git4, git41, git10, git44, git17, git27, git6,
git25, git19, git20, git16, git3, git18, git26, git43, git9, git23, git50.
Lag from first/last author time to brief window start/end: 284 s / 290 s.
Neighbouring blocks for scale: mainIdx 505-513 (9 commits, 2026-12-10
23:12:05Z-23:18:24Z) and mainIdx 540-553 (14 commits, 2026-12-11
00:11:39Z-00:14:35Z), both author-monotonic in main order.

## Sources

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This repo: landing queue record (append, pop(0), ignored sort) | 2026-12-11 | superleader/landing_queue.py:371-376,480,514-520 (local) | tool, within 60d |
| 2 | This repo: one snapshot pass in stored order | 2026-12-11 | superleader/landing_process.py:974-1018 (local) | tool, within 60d |
| 3 | This repo: git main first-parent history measured this run | 2026-12-11 | git log --first-parent main (HEAD 2804a73, local) | tool, within 60d |
| 4 | Row brief t_26121100123066e2da (board windows, batch seat lists) | 2026-12-11 | this row's brief (board-side, not stored in clone) | tool, within 60d |
| 5 | git8 study: lander queue fairness (FIFO mechanism, age-reset debt) | 2026-12-10 | studies/git8-lander-queue-fairness-1210.md (local) | method, within 2y |
| 6 | git31 study: queue-claim latency (poll cadence, first-seen vocabulary) | 2026-12-10 | studies/git31-queue-claim-latency-1210.md (local) | method, within 2y |
| 7 | READY-proof taxonomy follow-up (board notes absent from clone) | 2026-12-10 | studies/ready-proof-taxonomy-1210.md:88-95 (local) | method, within 2y |
| 8 | Backpressure dispatch under rate limits (fairness index 0.60 -> 0.89; via git8) | 2026-11-02 | https://arxiv.org/abs/2611.02926 | method, within 2y |
| 9 | Justitia fair scheduling of task-parallel agents (via git8) | 2025-10-19 | https://arxiv.org/abs/2510.17015 | method, within 2y |
| 10 | SQLite 3.55.0 release notes (board backend semantics; via git8) | 2026-12-07 | https://www.sqlite.org/changes.html | tool, within 60d |

In-threshold dated sources: 10 (tool 5, method 5). Proven math (flagged in
Method basis, bare years, not counted): Kendall tau 1938, Little 1961.

## Findings

1. **Within-batch order is queue/snapshot order, and commit time is its best
   available proxy — when READY follows commit promptly.** Mechanism:
   `landing_process.py:983-987` iterates one snapshot in stored order;
   stored order comes from appends (`landing_queue.py:371-376`). Prediction
   of that mechanism against the SEEN batch is exact: brief order = main
   order = author order for mainIdx 535-539, 0/10 inversions. An exact
   5-item order match by chance is 1/120, so this is evidence, not fit —
   provided the brief list is in landing order (see Honest negatives).
2. **Seat number and row-creation time do not order batches.** SEEN: 6/10
   inversions vs seat, 4/10 vs row-creation. Hygiene: 7/10 vs both. Values
   near or above the uncorrelated 5/10 mean "no signal", and 7/10 is mildly
   *reverse*. A leader predicting "lower seat lands first" or "older row
   lands first" would have been wrong on most pairs in both batches.
   Row-creation time in particular is the wrong clock: rows here were
   created 2026-12-10 20:47-21:24Z and landed hours later in commit order,
   not creation order.
3. **Batch formation (which pass/sweep) is a separate variable from
   within-batch order, and it dominates across batches.** The SEEN batch
   (authors 00:03:33-00:04:30Z) got board times before the hygiene batch
   (authors 2026-12-10 23:12:05-23:46:27Z, i.e. older) with only a 31 s gap
   between batch end and next batch start. Older commits did not board-note
   first; the sweep label did. This is exactly snapshot semantics: a pass
   sees its snapshot, the next sweep (hygiene) sees its own, and cross-sweep
   age never competes.
4. **The hygiene batch disagrees with git by exactly one row: git8.** Brief
   order vs main/author order differs only by git8 moving from 3rd (mainIdx
   510, authored 2026-12-10T23:13:12Z) to last — the 2 inversions. Ranked
   explanations, all consistent with known mechanisms, none provable from
   this clone: (a) git8's row was re-enqueued or re-created after a FIX/hold
   — `landing_branch` re-create is remove+append (git8 study Debt 2), which
   sends a row to the back of the line exactly like this; (b) the hygiene
   sweep re-sorts by a hygiene-specific key (e.g. check order) that demotes
   git8's row; (c) the brief's hygiene list is a set, not a strict order.
   (a) is testable next wave (a re-enqueued row shows a READY->FIX->READY
   note chain); (b) and (c) are indistinguishable without board notes.
5. **Brief board-wave times are not git merge times — the hygiene batch
   proves the clocks differ.** The hygiene commits are already consecutive
   history on main at mainIdx 505-527, before the SEEN cluster at 535-539,
   and no all-refs commit by those seats exists at 2026-12-11T00:00-00:10Z.
   So "00:07:07Z hygiene landed" cannot be the merge instant of those
   commits. Readings that survive: the brief times are board-note/sweep
   event times (LANDED-note posting, hygiene re-check), lagging author time
   by 126-290 s for the SEEN and 23:44 blocks but 1240-3302 s for hygiene —
   i.e. hygiene rows were re-touched by a later sweep. A leader must never
   read a board wave as merge order without checking main first-parent.
6. **The 23:49 wave looks like one big snapshot pass, the 00:06 wave like two
   small sweeps.** Candidate block mainIdx 514-534: 21 commits in a 145 s
   author burst (23:44:39-23:47:04Z), board window 151 s starting 139 s
   after the burst ends. SEEN: 5 commits, 57 s author burst, 14 s board
   window, then a separate hygiene sweep 31 s later. Per-row board span is
   not a rate (interiors unknown), but the shapes differ in kind: one
   snapshot pass over a burst vs two labelled sweeps. Snapshot-cutoff is
   the visible variable: the SEEN pass at 00:06:22Z included every commit
   authored up to 00:04:30Z and nothing authored after (next block starts
   00:11:39Z on main).
7. **What a leader can predict next wave, ranked by the evidence above:**
   (i) within-batch order follows enqueue/READY order, proxied by
   author/main order when commits precede READY promptly (SEEN 10/10 pairs,
   hygiene 8/10 pairs); (ii) batch label beats age across sweeps — a newer
   SEEN-sweep row board-notes before an older hygiene-sweep row;
   (iii) a re-enqueued/FIXed row drops to the back of its batch (git8
   pattern, mechanism in git8 Debt 2); (iv) seat number predicts nothing
   (13/20 pairs inverted across both batches); (v) row-creation time
   predicts nothing (11/20 inverted). Predictions (iv)-(v) are the cheap
   falsifiers: if next wave lands seat-monotonic, the mechanism changed.

## Ranked recipe

Criteria (each scored 1-5, 5 best), stated before scoring:
**C1 predictability** (does it forecast within- and across-batch order) ·
**C2 verdict safety** (5 = order-only, no land/send_back/hold can change) ·
**C3 build cost** (5 = smallest diff, reuse) · **C4 testability** (red-green
in the existing suite / measurable next wave) · **C5 dated evidence** above.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **A. Measure the order you predict: stamp `enqueued_at` + pass/snapshot id per queue record (git8 winner), and audit each wave: brief/board order vs main first-parent order, inversion count per batch** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | B. Batch-aware leader rule only: expect labelled sub-batches (SEEN sweep, then hygiene sweep ~30 s later); judge inversions within batch, never across batches or by seat/row age | 4 | 5 | 5 | 3 | 4 | 21 |
| 3 | C. Read board waves as merge order (status quo ante) | 1 | 5 | 5 | 2 | 1 | 14 |
| 4 | D. Predict by seat number or row-creation time | 1 | 5 | 5 | 3 | 1 | 15 |
| 5 | E. Reorder by value/gain inside the landing queue | 2 | 2 | 3 | 2 | 2 | 11 |

Why the losers lose:

- **B** is the no-code fallback and is right as far as it goes (Finding 3),
  but without timestamps it cannot distinguish explanation (a) re-enqueue
  from (b) hygiene re-sort next wave — it predicts the split, not the
  within-batch anomalies. It is the interim rule until A lands, not the
  destination.
- **C** is refuted by E2: the hygiene commits sit on main at 505-527, before
  the SEEN cluster, yet board-note at 00:07:07Z. Board waves and merges are
  different clocks (Finding 5).
- **D** scores 13/20 and 11/20 inverted pairs across the two batches
  (Finding 2/7). It is also the most tempting rule — seat and row id are the
  only numbers visible without a clock — which is why it must be named and
  rejected explicitly.
- **E** was already git8's lowest-ranked option: the queue has no score
  input (`landing_queue.py` appends records), gain-ordering a lander couples
  verdict-adjacent code to seat scoring, and no wave evidence here supports
  it. Nothing in this wave changes that.

**Winner: A, with B as the interim leader rule until it lands.** A is
git8's winner reused, not a new invention: one `enqueued_at` stamp, carried
earliest across re-create, plus a pass/snapshot sequence number so batch
formation is recorded instead of inferred. Expected effect: every wave
becomes auditable — within-batch inversions vs enqueue order are computable
from the queue file alone, a git8-style drop-to-back is visible as a
re-enqueue timestamp, and the board-vs-main clock gap stops being a matter
of interpretation. B applies today at zero build cost: judge next wave's
order inside each labelled sweep, by author/main order, and treat a
cross-sweep inversion as expected.

### Winner catch spec (first executable step for the follow-up builder row)

- **File (red first):** `tests/test_landing_queue_order.py` (the file git8's
  spec already names). Red assertions on current wiring, then green:
  1. `enqueue` stamps `enqueued_at`; `list()` order is `(enqueued_at, row,
     branch)` (git8 assertions 1-6, reused verbatim).
  2. Each queue record carries the `pass_id` of the snapshot that first
     processed it; records enqueued after a snapshot do not appear in it.
  3. A re-created/re-enqueued record keeps the earliest `enqueued_at` but
     gets a fresh `enqueue_seq` — so a drop-to-back (git8 hygiene pattern)
     is *visible* instead of silently correct-looking.
- **Then wire:** stamp at `landing_queue.py:371-376`, carry-forward where
  `landing_branch.py` re-creates records, snapshot id at
  `landing_process.py:983`.
- **Wave audit (leader check, no new tool):** after each landing wave,
  compare the board wave list against `git log --first-parent main` order
  for the same seats; report inversions within batch and across batches
  separately. A fails (red) if a batch's board order inverts enqueue order
  for a record with no re-enqueue event. Target on the next two waves:
  within-batch concordance vs enqueue order >= 9/10 pairs per 5-row batch,
  with every discordant pair explained by a re-enqueue or a sweep boundary.
- **Check:** `python3 -m pytest tests/test_landing_queue_order.py -q` red
  before, green after; then full `python3 -m pytest -q`.

## Honest negatives

- Board notes are not in this clone (`ready-proof-taxonomy-1210.md:88-95`);
  every brief board time above is brief-sourced and its date (2026-12-10 vs
  2026-12-11) is assigned from the row id t_26121100123066e2da context.
  If the assigned dates are wrong, E1 lags shift but no git measurement
  (E2) or inversion count changes.
- The brief's parenthetical seat lists are *assumed* to be in landing order.
  For the SEEN batch this assumption is corroborated independently: the
  same order is the main first-parent order of the only seat-matching
  cluster (mainIdx 535-539). For the hygiene batch it cannot be corroborated
  the same way (those commits are scattered at mainIdx 505-527), so the
  hygiene inversion counts (2/10 vs commit) are conditional on that
  assumption; the main-order facts stand regardless.
- Seat alone does not name a row: git9 and git5 each have two commits in the
  window (a study row at 2026-12-10 23:44:39-23:46:51Z and an SL-PLAN row
  at 2026-12-11 00:03:50-00:04:30Z). The SEEN identification uses the
  00:03:50/00:04:30 commits because they are the consecutive main block
  whose seats match exactly; if the landed SEEN rows were instead the
  earlier study rows, the batch would not be a main-consecutive block at
  all — which is itself informative (a SEEN batch need not be a merge
  batch, Finding 5).
- The 23:49 candidate block (mainIdx 514-534) is identified by timing
  proximity only. The brief gives no seats for that wave, so no inversion
  statistic is claimed for it; its role is shape comparison (Finding 6).
- READY/enqueue times — the mechanism's true input — are not recorded
  anywhere in this clone (git8 Debt 1). Author time is a proxy: it is exact
  for main order inside these blocks (author == committer, monotonic), but
  a builder can commit long before posting READY. Finding 1's perfect SEEN
  fit may partly reflect prompt READY-after-commit behaviour in this wave;
  the git8-pattern anomaly (git8 last) is precisely what a delayed or
  repeated READY would produce.

## Check

- Brief CHECK (must be >= 5):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave-landing-order-1210.md`
- Freshness (must exit 0, no STALE line):
  `python3 tools/study_freshness_check.py studies/wave-landing-order-1210.md`
- Full suite (this row changes no code):
  `python3 -m pytest -q`
- Only this file changed: `git status --short` shows only
  `studies/wave-landing-order-1210.md` added.

## FILES

studies/wave-landing-order-1210.md (new)
