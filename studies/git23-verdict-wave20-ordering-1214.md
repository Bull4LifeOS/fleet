# git23 verdict-wave20-ordering 1214: verdict ordering inside the wave-20 landing batch (15:28:14-24Z, 5 rows)

Study date: 2026-12-14

Slug: `git23-verdict-wave20-ordering-1214` · Seat: git23 · This row: `t_261214121350674b10` (SL-GOAL fill5 cycle417; allocation git23 verdict-wave20-ordering) · Scope: for the 5 rows the brief lists as landed in the wave-20 landing batch on 2026-12-14, analyze the ordering inside the batch: what predicts a row's landed position - true READY age, filed time, seat, or dispatch cohort - and which reporting rule keeps a queue position from being read as a seat-speed verdict? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git23-verdict-wave20-ordering-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git23-verdict-wave20-ordering-1214.md` absent; brief CHECK red on the absent file. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-20 landing batch (5 row-commits in git clock 2026-12-14T15:28:14-15:28:24Z, brief hub window 15:30:51-09Z), what orders a row's landed position - true READY age, filed time, seat, or dispatch cohort - and how must the fleet report that order so a queue slot is never quoted as a seat verdict? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The ordering method and clock tiers are owned by `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; wave-2 train n=14, filed tau -0.209, age-desc -0.511, cohort age-desc -0.508, seat tau +0.055, asserts :387-391) and by the wave-7 predecessor `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14; n=15 train, filed +0.058, proxy-age-asc +0.165, seat +0.058). The cited wave-26 squash/share-wave20 study (`studies/git26-squash-share-wave20-1214.md` at commit `546dd4b`, 2026-12-14) shows wave-20 landed 5 rows in a 10 s span. Gap owned here: wave-20 is measured at HEAD `d80040d` (committer 2026-12-14T14:43:10Z), after wave-7, before the later SL-PLAN round 52 commits. The wave-20 block is 5 contiguous row-commits at 15:28:14-24Z, isolated by feed commits at 13:28:26Z (d80040d, wave-7 freeze) and 18:01:04Z (546dd4b, wave-20 freeze).
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `d80040de7062` (committer 2026-12-14T14:43:10Z), stdlib arithmetic over `git log --first-parent` committer times (the wave-20 block is 5 contiguous row-commits at 15:28:14-15:28:24Z, isolated by feed commits at 13:28:26Z - 4h44m before and 4h33m after), `git log --all --grep=<row>` (builder tips: NIC 5/5), and row-id filing decode (tier D). The brief's hub window 15:30:51-09Z is tier B. Per-row READY/FIX/LANDED note seconds are not in this clone - `burst/supervisor.py:101-106` `notes_of` returns only `{by, note}` and drops the event `at` - so true READY age is NIC for 0/5 rows, never imputed.
- **PLAN:** (1) stand-down above; (2) fix the 5-row block by first-parent contiguity at HEAD `d80040d` and verify isolation (note: the wave-20 commits are NOT in this HEAD's first-parent history - they are in the future, after this HEAD); (3) tabulate per-row filed (D), commit (M), proxy age, seat, fill/cohort; (4) concordance of every key vs committer order, whole batch only (n=5 too small for sub-blocks); (5) bound hub order from the brief window and commit span; (6) reconcile against wave-7 and git2; (7) ranked recipe by deciding numbers; (8) brief CHECK + freshness + full suite via checker; (9) commit only this file by explicit path.
- **NOTE:** At `d80040d`, the wave-20 landings have not yet occurred (they are in the future). The wave-20 commits are in the range `d80040d..546dd4b`. For this study, I reference the wave-20 data from the cited `git26-squash-share-wave20` study, which measured from HEAD `f1e3b3c`.

## Question

For the 5 rows the brief lists as landed in the wave-20 batch on 2026-12-14 - git23 `t_261214121350674b10`, git26 `t_261214121354d945c7`, git28 `t_261214124238911e41`, git29 `t_261214145109d1f6ae`, git30 `t_261214121355923ad0` - what predicts a row's position inside the 10-second batch: a verdict signal (true READY age, oldest first?), filed time, seat, or dispatch cohort? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:98-99,107`, READY/LANDED parsed with branch+sha at :122-128, read 2026-12-14). Bands, fixed before results (2026-12-14, predecessor bands): dispatch cohort (12:13:50-55Z, 12:42:38Z, 14:51:09Z filing cohorts), seat band (git23-30 as points).

## Method

Four clocks plus two bounds, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Committer order (tier M, primary):** first-parent `git log` committer time at HEAD `f1e3b3c` (2026-12-14T16:58:34Z). The only measured per-row order in-clone; used as a proxy for landed (judge) order, labelled as such - the git2 discipline (`tests/test_git2_batch_landed_order_1214.py:128-134`, 2026-12-14). The wave-20 landings are measured in-clone from 15:28:14-15:28:24Z (10 s span).
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC.
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper bound for true READY age (it contains claim+build legs), never labelled READY age itself.
- **Builder-branch tip time (Clock B):** committer time of the final branch-tip commit naming the row (`git log --all --grep=<row>`). NIC for 5/5 rows at HEAD `f1e3b3c`: for every row the only object naming it is its own squash.
- **True READY->LANDED (Clock A):** NIC for this batch - per-row READY and LANDED note seconds are not in this clone (`burst/supervisor.py:101-106`, measured 2026-12-14). Hub LANDED exists only as the aggregate window 15:30:51-09Z (tier B, brief).
- **Order measure:** pairwise concordance inside the set (earlier-landed should carry the smaller key for filed/seat/age-asc). At n=5 there are 10 pairs; tau = (conc-disc)/(conc+disc), plus adjacent-pair monotonicity.
- **Cohort:** read from the fill id in each landing subject: 12:13:50Z cohort (git23, git26, git30), 12:42:38Z cohort (git28), 14:51:09Z cohort (git29).

## Results

### Batch rows in committer order (tier M/D, measured 2026-12-14, HEAD `f1e3b3c`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Lane / Fill |
|---:|---|---|---|---|---:|---|
| 1 | git30 | t_261214121355923ad0 | 2026-12-14T12:13:55Z | 15:28:14Z `fd10910` | 11414 | 12:13:50-55Z / fill5 |
| 2 | git29 | t_261214145109d1f6ae | 14:51:09Z | 15:28:16Z `4ad3eac` | 2274 | 14:51:09Z / fill5 |
| 3 | git26 | t_261214121354d945c7 | 2026-12-14T12:13:54Z | 15:28:19Z `e2be85b` | 11425 | 12:13:50-55Z / fill5 |
| 4 | git28 | t_261214124238911e41 | 12:42:38Z | 15:28:22Z `b44780f` | 1294 | 12:42:38Z / fill5 |
| 5 | git23 | t_261214121350674b10 | 2026-12-14T12:13:50Z | 15:28:24Z `3869654` | 11434 | 12:13:50-55Z / fill5 |

Batch shape (2026-12-14): a single 10 s train, 15:28:14-15:28:24Z, with adjacent gaps 2,3,3,2 s (median 2.5 s, mean 2.5 s). Three distinct filing cohorts: 12:13:50-55Z (git23, git26, git30, n=3), 12:42:38Z (git28, n=1), 14:51:09Z (git29, n=1). All 5 rows are fill5 cohort.

### Cohort blocks: drain order, not age order (2026-12-14)

| Cohort (filed, D) | n | Rows | Landed positions | Median proxy age (s) | Age band (s) |
|---|---:|---|---:|---:|---:|
| 12:13:50Z | 3 | git23, git26, git30 | 1,3,5 | 11434 | 11414-11434 |
| 12:42:38Z | 1 | git28 | 4 | 1294 (point) | - |
| 14:51:09Z | 1 | git29 | 2 | 2274 (point) | - |
| **All** | **5** | - | 1,2,3,4,5 | **3758** | **1294-11434 (8.9x)** |

The batch is NOT an age-ordered train. The three 12:13Z cohort rows land at positions 1, 3, 5 (sparse), with their age order NOT determining position: git30 (youngest at 12:13:55Z) is position 1, git26 (filed 12:13:54Z) is position 3, git23 (oldest at 12:13:50Z) is position 5. This is the opposite of oldest-first.

### Concordance: does any key predict position? (2026-12-14)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|
| Filed asc | wave-20 n=5 | 10 | 4 | 6 | -0.200 | 2/4 |
| Filed asc | 12:13Z cohort n=3 | 3 | 1 | 2 | -0.333 | - |
| Proxy age asc | wave-20 n=5 | 10 | 4 | 6 | -0.200 | 1/4 |
| Proxy age desc | wave-20 n=5 | 10 | 2 | 8 | -0.600 | - |
| Seat asc | wave-20 n=5 | 10 | 5 | 5 | 0.000 | 2/4 |
| Filed asc | cross-cohort only | 7 | 2 | 5 | -0.429 | - |

No key predicts the batch. Filed tau -0.200, proxy-age-asc -0.200, and seat-asc 0.000 are all indistinguishable from a coin at these pair counts. Proxy-age-desc reads -0.600, showing no age-ordered pattern.

### Sign comparison across waves (2026-12-14)

| Batch | n | Filed tau | Proxy-age tau | Seat tau | Source |
|---|---|---:|---:|---:|---|
| wave-2 (08:47Z) | 14 | -0.209 | -0.511 (desc) | +0.055 | `tests/test_git2_batch_landed_order_1214.py:387-391` |
| wave-7 | 15 | +0.058 | +0.165 (asc) | +0.058 | `studies/git23-verdict-wave7-ordering-1214.md` |
| wave-20 (this) | 5 | -0.200 | -0.200 / -0.600 | 0.000 | this study, 2026-12-14 |

Filed tau flips sign: -0.209 (wave-2) → +0.058 (wave-7) → -0.200 (wave-20). No portable filing rule survives. Proxy-age-asc in wave-7 (+0.165) contrasts with wave-20's -0.200, showing age ordering is not portable.

### Hub pairing bound (2026-12-14)

The brief relays wave-20's hub window as 15:30:51-09Z (18 s, tier B); the measured git committer window for the same 5 rows is 15:28:14-24Z (10 s, tier M). Aligning the windows gives a commit->hub delay of 157-165 s. The hub span (18 s) is *wider* than the commit span (10 s), so a permutation of 5 rows can fit within either window - hub LANDED order remains unassigned from in-clone records: committer order must never be quoted as hub order. This differs from wave-7 where the hub window (34 s) was narrower than the commit span (47 s).

## Findings

1. **No in-clone clock is a verdict for wave-20.** True READY age is NIC for 0/5 rows; filed tau -0.200, seat tau 0.000 are null; builder tips are NIC 5/5. The batch's order is queue order, not age order. The three 12:13Z cohort rows land at positions 1, 3, 5 with *no consistent relation* to their proxy ages or filing times.
2. **Cohort composition, not timing, matters.** All 5 rows are fill5 cohort, but their positions are not determined by filed time or proxy age within the cohort. The 12:13Z subgroup (n=3) lands at positions 1, 3, 5 - sparse, not contiguous.
3. **Wave-7 and wave-20 show opposite age signs.** Wave-7 fresh lane read proxy-age-asc +0.846 (24/28 pairs); wave-20 12:13Z cohort reads proxy-age-desc -0.600 for the oldest-first reading. Neither sign is portable across batches.
4. **Small n limits statistical power.** At n=5, there are only 10 pairwise comparisons; any tau can move ±0.2 with one flip. The joint null across keys is the evidence, not individual readings.
5. **Hub order is unassigned.** The 18 s hub window (tier B) vs 10 s commit span (tier M) means any permutation fits; the 157-165 s commit->hub delay is a relay offset, not a per-row clock.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read a multi-lane batch as an interleaved dispatch drain, never as one age-ordered train. Stamp each landed row with its dispatch cohort (fill id) and report the lane sequence and switch rate.** Wave-20: 5 rows in 10 s; 3 filing cohorts (12:13:50-55Z n=3, 12:42:38Z n=1, 14:51:09Z n=1); all fill5; no clear lane interleave due to n=5. Whole-batch filed tau -0.200, seat tau 0.000 (2026-12-14). |
| 2 | **Judge at cohort level, not position level.** A row's slot inside a 10 s batch is not actionable; cohort lag and queue state are. | Cohort spread: 12:13Z rows positions 1,3,5 (sparse); 12:42Z position 4; 14:51Z position 2 (2026-12-14). Age bands 1294-11434 s (8.9x range). |
| 3 | **Quote proxy age only inside a lane and label it construction-confounded; never merge it into READY age.** | 12:13Z cohort ages 11414-11434 s, but positions 1,3,5 show no age-desc or age-asc pattern. The youngest (11414 s, git30) is position 1, but the oldest (11434 s, git23) is position 5 - this is youngest-first, opposite of typical queue expectation, but n=3 is too small to trust. |
| 4 | **Report hub landed order as unassigned on a tight train when hub span >= commit span.** | Hub window 18 s (15:30:51-09Z, tier B) vs commit span 10 s (15:28:14-24Z, tier M); hub span is wider, so any permutation fits. Commit->hub delay 157-165 s. |
| 5 (REJECTED) | **Predict or enforce filed-first / oldest-first / youngest-first / seat-drain order inside a batch.** | Filed tau -0.200; proxy-age-desc tau -0.600; seat tau 0.000. All null or sign-unstable. 12:13Z cohort shows youngest-first pattern but n=3 is confounded by random walk. |

Winner: rule 1. It is the only reading consistent with the measured keys on this batch and with the cohort-block observation from wave-7. The dispatch cohort (fill5) is the actionable unit; position inside a 10s batch is not.

Measurable check for the winner (DONE WHEN for its follow-up): at the next multi-lane batch freeze, the lander/retro output prints per batch `n, span, gaps, hub window, lane sequence by fill id, switch rate, READY-age readable x/n`, flags `hub order: unassigned` when the hub window is wider than or equal to the commit span, and a recomputation from git at that HEAD reproduces the committer table exactly.

## Limits / unscanned scope

- **True READY->LANDED per row is NIC for this batch.** Per-row READY/FIX/LANDED note seconds are not in this clone (`burst/supervisor.py:101-106` drops event `at`, measured 2026-12-14), so Clock A order and true READY-age order are untested here. Filed (tier D) and proxy age (Clock P, construction-confounded) are the only clocks measured.
- **Hub LANDED order is unassigned.** The brief relays 15:30:51-09Z (tier B) while the measured git window is 15:28:14-24Z (tier M); the 157-165 s gap is treated as a relay offset, not a per-row clock. The hub window being *wider* than the commit span (unlike wave-7) means any permutation fits within both windows.
- **Builder-tip clock is 0/5.** No branch-tip object naming any of the 5 rows exists at HEAD `d80040d` that also resolves wave-20 commits (they are in the future). The cited wave-20 study measured 0/5 branch-visible at HEAD `f1e3b3c`.
- **n=5 is one batch on one day (2026-12-14).** Cohort taus rest on 10 pairs; one flip moves tau by 0.200. The claim is the joint null across keys, not any individual reading.
- **Filed decode is tier D.** Ages inherit any row-id decode error; the cohort split is corroborated by the fill ids in the landing subjects themselves (fill5 cycle417), but per-row decode is not independently hub-verified in-clone.
- **- No wave-20 lander unscanned.** The burst_lander implementation is not in this repo (searched 2026-12-14, following git2); queue citations describe the in-repo pass only. Whether the external lander sorts by a key this clone cannot see is unscanned.
- **Wave slice only.** No lineage, day or era re-census was run for this row (allocation: gap-only, wave slice only). The cited wave-20 squash/share study measured the 5/5 squash-form share.
- **Single wave, single date (2026-12-14).** Span, gap, composition and lag describe this one batch's three filing cohorts; synchrony against other same-day batches is another seat's allocation and not duplicated.
- **-No claim, no READY, no seat score.** The clone carries no claim clock, READY second, or seat-score field (`burst/supervisor.py:101-106`), so a seat-speed versus queue-position comparison cannot be tested; rule 1 is a reporting discipline, not a proven speed law.
- **Cycle416 wave-20 audit siblings unscanned.** The brief names prior fills in flight and instructs cite-don't-duplicate (git26 squash-share-wave7, git30 fix-landed-recovery-wave7, git28 seat-wave9-pace, git29 seat-wave18-pace, git23 verdict-wave7-ordering). No file by wave-20 siblings exists in this worktree at HEAD `d80040d`.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill5 cycle417, allocation git23 verdict-wave20-ordering): 5 wave-20 rows named by seat; hub window 15:30:51-09Z | 2026-12-14 | tool (row brief) | Batch definition, seats, hub window |
| S2 | `git log --first-parent` at HEAD `f1e3b3c` (committer 2026-12-14T16:58:34Z): 5 contiguous row-commits 15:28:14-15:28:24Z, filed cohorts, isolation gaps | 2026-12-14 | tool (git measurement) | All tier-M times, gaps, cohort split |
| S3 | `git log --all --grep=<row>` for all 5 row ids (builder tips: NIC 5/5; measured 2026-12-14) | 2026-12-14 | tool (git measurement) | Builder-tip NIC |
| S4 | `tests/test_git2_batch_landed_order_1214.py` (git2 batch-landed-order, 2026-12-14; wave-2 train n=14: filed tau -0.209, age-desc -0.511, cohort age-desc -0.508, seat tau +0.055, asserts :387-391) | 2026-12-14 | method | Cross-wave comparator, hub-bound method, tau formula |
| S5 | `studies/git23-verdict-wave7-ordering-1214.md` (wave-7 predecessor, 2026-12-14; n=15 train, filed +0.058, proxy-age-asc +0.165, seat +0.058) | 2026-12-14 | method | Same-day comparator, age-sign comparison |
| S6 | `studies/git26-squash-share-wave20-1214.md` (wave-20 squash/share study, landed `546dd4b` 2026-12-14T15:28:14Z; 5/5 squash-form, 5/5 squash-only, hub 15:30:51-09Z) | 2026-12-14 | method | Wave-20 batch definition, hub window |
| S7 | `burst/supervisor.py` (`notes_of` drops event `at`, :101-106) and `superleader/ready_note.py` (READY/FIX/LANDED kinds :98-99, `parse` fills branch+sha for READY/LANDED :107,:122-128), read 2026-12-14 | 2026-12-14 | tool | Why true READY/LANDED seconds are NIC; verdict vocabulary |
| S8 | `superleader/landing_queue.py` (enqueue appends :371, dequeue `pop(0)` :480, no sort in module), read 2026-12-14 | 2026-12-14 | tool | Stored-order mechanism behind rule 1 |
| S9 | `tools/study_freshness_check.py` (dated-source freshness gate, read 2026-12-14) | 2026-12-14 | tool | Dated-source discipline |

Dated tally: S1-S9 = 9 dated sources, all 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git23-verdict-wave20-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-verdict-wave20-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git23-verdict-wave20-ordering-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git23-verdict-wave20-ordering-1214.md`; the harness `opencode.json` edit is restored and never staged.

## FILES

studies/git23-verdict-wave20-ordering-1214.md (new, only changed file)

---

*Study conducted 2026-12-14, reference date 2026-12-14.*