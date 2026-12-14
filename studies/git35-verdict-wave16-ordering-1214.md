# git35 verdict-wave16-ordering 1214: verdict ordering inside the wave-16 sweep (fill6 cycle409)

Slug: `git35-verdict-wave16-ordering-1214` · Seat: git35 · Row: `t_26121414223901a1cf`
(SL-GOAL fill6 cycle409; allocation git35 verdict-wave16-ordering)

Study date: 2026-12-14. Clocks (all UTC): wave-16 commit clock (tier M, measured in this
clone) 2026-12-14T14:13:04Z-14:13:16Z; wave-16 hub landing window (tier B, brief)
2026-12-14T14:15:20Z-31Z; wave-16 probe bracket ≈2026-12-14T14:15:31Z-14:22:36Z; base floor
2026-12-14T14:11:01Z.

FILES: studies/git35-verdict-wave16-ordering-1214.md (new; this file only)

## STUDY note (FIRST-GO, written before the first body line)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (measured 2026-12-14, `ls tools/` shows only `study_freshness_check.py`), so per
the in-tree precedent (`studies/git13-blocked-seat-recovery-wave16-1214.md:9-14`, 2026-12-14)
the note ships inside the deliverable and no door pass is claimed.

- **ASKS:** one dated-source study answering, for the 6 rows the brief records as the
  wave-16 landing wave (2026-12-14T14:15:20Z-31Z, seats git11,13,33,35,44,48, proofs PASS,
  incl 3 recent fills): what orders a row's verdict position inside the batch - filed time,
  proxy age (filed→commit), builder-branch tip time, true READY age, seat, or dispatch
  lane - and what rule should a leader run first. Deliverable: this one new study file:
  question, method (row sets + time fields, bands), results table (n + medians/rates),
  ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** extend, do not rebuild. The ordering method and its discipline are owned by
  `tests/test_git2_batch_landed_order_1214.py` (2026-12-14: committer order is a *labelled
  proxy* for landed order, filed is a row-id decode, proxy age is an upper bound that is
  never labelled READY age, and hub order is unassigned whenever the pairing width exceeds
  the commit train). The wave-6 train `studies/git49-verdict-wave6-ordering-1214.md`
  (n=13, filed -0.128, age-asc +0.455, seat +0.077, hub-bound width 3526 s vs a 1786 s span)
  and the wave-7 train `studies/git23-verdict-wave7-ordering-1214.md` (n=15, 47 s span, filed
  +0.058, age-asc +0.165, seat +0.058, lane switch 11/14 = 0.786) own the cohort-drain and
  interleave rules. Gap owned here: wave-16 (band B10) is the afternoon's largest batch since B06
  (6 rows, 12 s commit span, 11 s relayed window) and the only batch in the comparators read
  here with **equal** lane sizes (3 recent / 3 accumulated; wave-7 was 8/7), so it is the
  first batch that can test the lane-interleave rule at a clean 3/3 split, test the seat key
  under lane stratification, and pin the commit→hub offset to a ~23 s band.
- **DATA:** tier B = this row's brief (row `t_26121414223901a1cf`, 2026-12-14): wave-16
  landing window 2026-12-14T14:15:20Z-31Z, 6 rows, seats git11,13,33,35,44,48, proofs PASS,
  incl 3 recent fills; zero-open git11,13,33,35,44,48; scoped landed >=1755 (6 new since
  2026-12-14T14:11:01Z). Tier M = in-clone measurement, 2026-12-14: the 6 squash commits
  `git log --all --pretty='%h|%ct|%cI|%s'` → 762162f/6442112/55ba14c/630d736/87a975b/3f4e5b6
  at epochs 1797257584-1797257596 (14:13:04Z-14:13:16Z), corroborated by
  `studies/git29-seat-wave18-pace-1214.md:138` (band B10, 14:13:04-14:13:16, 6 rows, 12 s,
  seats git11,33,35,48,13,44, row-clock median 148.85 min, range 22.68-255.03 min) and by
  `studies/git13-blocked-seat-recovery-wave16-1214.md:144-145` (the same row→seat→carrier
  map and its "3 recent fills" split). Tier D = row-id filed decode (chars 2-14, YYMMDDHHMMSS
  UTC). Unscanned: per-row READY/LANDED note seconds and hub `claimed_at`
  (`burst/supervisor.py:102-106` drops the event `at`; no board export in this clone).
- **PLAN:** (1) stand-down (slug free); (2) fix bands and keys before any tau; (3) measure
  the 6-row wave-16 cohort from committer order and row-id filed stamps; (4) pairwise
  concordance (tau) for filed, proxy age, seat, fill id - whole batch and per lane;
  (5) bound hub order from the per-row commit→window offset; (6) reconcile against the
  wave-6, wave-7 and git2 taus (same-day sign stability) and against git29's B10 band;
  (7) ranked recipe with deciding numbers and a named winner; (8) limits/unscanned scope;
  (9) checker runs the brief CHECK + freshness + full suite; (10) commit only this file by
  explicit path.
- **DONE-10/10:** file exists and is non-empty; question, method (row sets + time fields +
  bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named
  winner, limits/unscanned scope all present with named row ids and timestamps; >=5 dated
  citations inside the Sources section; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file; full
  suite green (`python3 -m pytest -q`).

Stand-down: `studies/git35-verdict-wave16-ordering-1214.md` did not exist before this round
(slug search 2026-12-14; `git log --all --grep` for this slug: 0 hits). No earlier study owns
wave-16 verdict ordering; the wave-12 round on this same slug
(`studies/git35-verdict-wave12-ordering-1214.md`) shipped its concordance table as `?`
placeholders (read 2026-12-14), so no wave-12 numbers are inherited or duplicated here.

## Question

For the 6 rows the brief (fill6 cycle409, read 2026-12-14) records as the wave-16 landing
wave - git11 `t_261214132044b000e5`, git33 `t_2612141007428cb9ab`, git35
`t_2612141320498c78d6`, git48 `t_261214100753c89578`, git13 `t_261214135034ecf7e1`, git44
`t_261214095814a1781e` - **what predicts a row's position inside the batch**: filed time
(oldest first?), proxy age (filed→commit), builder-branch tip time, true READY age, seat, or
the dispatch lane the row came from? A "verdict" here is the kit's own note vocabulary -
READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:98-99,107`, READY/LANDED
parsed with branch+sha at :122-128, read 2026-12-14); the landing order is what this study
tries to predict.

One-line answer: **nothing file- or seat-shaped orders a wave-16 row's verdict position; the
batch drains as a perfect two-lane interleave - recent-fill rows (git11, git35, git13) hold
positions 1/3/5 and accumulated rows (git33, git48, git44) hold 2/4/6, a 5/5 = 1.00 lane
switch rate - while every portable key stays null or flips sign across the day (filed tau
-0.067 here vs +0.667 at wave-5 and +0.058 at wave-7; seat tau +0.467 here dissolves to
+0.333 inside each lane), and the relayed 11 s hub window cannot fix the order at all (hub
order: unassigned).**

## Method

Row sets (all 2026-12-14 unless stated):

- **Wave-16 cohort W16 (n=6)** - the 6 squash commits of the wave-16 train, measured in this
  clone: `762162f` (git11), `6442112` (git33), `55ba14c` (git35), `630d736` (git48),
  `87a975b` (git13), `3f4e5b6` (git44), one per row, contiguous on first-parent history with
  no intervening commit (isolation: the train sits inside band B10 of
  `studies/git29-seat-wave18-pace-1214.md:138`, bounded by `762162f`..`3f4e5b6`).
- **Lanes (bands, fixed before any tau was computed).** Band = the dispatch lane the row came
  from, split on the row-id filed stamp at a 13:00Z boundary: **recent lane R (n=3)** = filed
  >= 13:00Z (git11 13:20:44Z, git35 13:20:49Z, git13 13:50:34Z); **accumulated lane A (n=3)**
  = filed < 13:00Z (git33 10:07:42Z, git48 10:07:53Z, git44 09:58:14Z). The split is robust
  to the exact boundary: the nearest stamps on either side are 10:07:53Z and 13:20:44Z, a
  3h12m51s (11571 s) void, so any boundary inside that void yields the same two lanes. It
  reproduces the brief's own "incl 3 recent fills" split and
  `studies/git13-blocked-seat-recovery-wave16-1214.md:145` (2026-12-14) exactly.
- **Sub-batch band:** none. The 6 commit gaps are 5/2/2/2/1 s (median 2 s, max 5 s), one
  continuous train - unlike wave-6, whose 815 s and 852 s silences split it into S1/S2/S3.
- **Comparator cohorts (cited, never re-measured here):** wave-2 train n=14
  (`tests/test_git2_batch_landed_order_1214.py`), wave-6 train n=13
  (`studies/git49-verdict-wave6-ordering-1214.md`), wave-7 train n=15
  (`studies/git23-verdict-wave7-ordering-1214.md`), wave-12 n=7 (this seat's prior round,
  placeholders only), wave-10 n=5 (`studies/git43-verdict-wave10-ordering-1214.md`, no taus).

Time fields, never conflated:

- **Committer order (tier M, primary):** first-parent committer time per row. The only
  measured per-row order in this clone; used as a *labelled proxy* for landed (verdict)
  order, per the method owner.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC.
- **Proxy age (Clock P):** `commit − filed` seconds per row. An upper bound for true READY
  age (it contains the claim and build legs), never labelled READY age.
- **Builder-branch tip (Clock B):** committer time of the final branch-tip commit naming the
  row. **NIC 6/6**: for every wave-16 row the only object naming it in this clone is its own
  squash (`git log --all --grep=<row>` → 1 hit each, the squash).
- **True READY→LANDED (Clock A):** **NIC 6/6** - per-row READY and LANDED note seconds are
  not in this clone (`burst/supervisor.py:102-106` drops the event `at`).
- **Hub LANDED order:** the relayed window 2026-12-14T14:15:20Z-31Z (tier B), treated as an
  interval, never as a per-row stamp.

Order measure: pairwise concordance inside the batch (earlier-landed carries the smaller key
for asc, the larger for desc), tau = (conc − disc)/(conc + disc), ties excluded, plus
adjacent-pair monotonicity. At n=6 there are 15 pairs (3 per lane, 9 cross-lane).

## Results

### Wave-16 rows in committer order (tier M/D, measured 2026-12-14)

| Pos | Seat | Row | Filed (D) | Commit (M) | Proxy age (s) | Lane | Fill | Carrier |
|---:|---|---|---|---|---:|---|---|---|
| 1 | git11 | t_261214132044b000e5 | 2026-12-14T13:20:44Z | 14:13:04Z | 3140 (52m20s) | R | fill7 cycle403 | `762162f` |
| 2 | git33 | t_2612141007428cb9ab | 2026-12-14T10:07:42Z | 14:13:09Z | 14727 (4h05m27s) | A | fill14 cycle390 | `6442112` |
| 3 | git35 | t_2612141320498c78d6 | 2026-12-14T13:20:49Z | 14:13:11Z | 3142 (52m22s) | R | fill7 cycle403 | `55ba14c` |
| 4 | git48 | t_261214100753c89578 | 2026-12-14T10:07:53Z | 14:13:13Z | 14720 (4h05m20s) | A | fill14 cycle390 | `630d736` |
| 5 | git13 | t_261214135034ecf7e1 | 2026-12-14T13:50:34Z | 14:13:15Z | 1361 (22m41s) | R | fill1 cycle406 | `87a975b` |
| 6 | git44 | t_261214095814a1781e | 2026-12-14T09:58:14Z | 14:13:16Z | 15302 (4h15m02s) | A | fill7 cycle389 | `3f4e5b6` |

Batch shape (n=6): commit span **12 s** (14:13:04Z-14:13:16Z) in one continuous train, gaps
5/2/2/2/1 s (median 2 s). Row-clock collapse: proxy-age **median 8931 s = 148.85 min**,
range **1361-15302 s (22.68-255.03 min)** - an 11.2x row-clock spread inside a 12 s span.
Cross-check: the median and range reproduce `studies/git29-seat-wave18-pace-1214.md:138`
(B10: 148.85, 22.68-255.03) exactly, measured independently.

Lane medians: recent lane **3140 s** (1361/3140/3142, 22.7-52.4 min); accumulated lane
**14727 s** (14720/14727/15302, 245.3-255.0 min). Cross-lane ratio of medians **4.69x**.

### Lane sequence and switch rate (n=6)

| Position | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Seat | git11 | git33 | git35 | git48 | git13 | git44 |
| Lane | R | A | R | A | R | A |

Lane sequence **R A R A R A**: **5/5 adjacent transitions switch lanes = 1.00 switch rate**
(medians/rates: 3/6 = 50% of rows per lane; 5/5 = 100% switches). A random interleave of 3 R
and 3 A rows alternates perfectly with probability 2/C(6,3) = **0.10**, so 1.00 is 10x the
chance rate on this one batch - the strongest lane signal of the day (wave-7: 11/14 = 0.786
on 8 fresh / 7 backlog rows, `studies/git23-verdict-wave7-ordering-1214.md`, 2026-12-14).

### Concordance: does any key predict position? (n=6, 15 pairs, measured 2026-12-14)

Whole batch:

| Key (earlier-landed should carry...) | Pairs | Conc | Disc | Tie | Tau | Adjacent |
|---|---:|---:|---:|---:|---:|---:|
| Filed asc | 15 | 7 | 8 | 0 | **-0.067** | 2/5 |
| Filed desc | 15 | 8 | 7 | 0 | +0.067 | 3/5 |
| Proxy age asc | 15 | 9 | 6 | 0 | **+0.200** | 3/5 |
| Proxy age desc | 15 | 6 | 9 | 0 | -0.200 | 2/5 |
| Seat asc | 15 | 11 | 4 | 0 | **+0.467** | 4/5 |
| Seat desc | 15 | 4 | 11 | 0 | -0.467 | 1/5 |
| Fill cycle asc | 13 | 5 | 8 | 2 | -0.231 | - |
| Fill number asc | 11 | 4 | 7 | 4 | -0.273 | - |
| Builder tip asc | - | - | - | - | **NIC 6/6** | - |
| True READY age (Clock A) | - | - | - | - | **NIC 6/6** | - |

Stratified by lane (3 pairs inside each lane; 9 cross-lane pairs):

| Key | Recent lane R (pos 1,3,5) | Accumulated lane A (pos 2,4,6) | Cross-lane (9 pairs) |
|---|---|---|---|
| Filed asc | **+1.000** (3/0) | **-0.333** (1/2) | +0.333 (6/3), construction: filed defines the lane |
| Proxy age asc | **-0.333** (1/2) | **+0.333** (2/1) | **+0.333** (6/3) |
| Seat asc | +0.333 (2/1) | +0.333 (2/1) | **+0.556** (7/2) |

Cross-lane cells are computed on the 9 recent x accumulated pairs using each row's real
position. Reading: the whole-batch proxy-age tau (+0.200) is carried by the between-lane
row-clock gap (median 3140 s vs 14727 s, 4.69x), because inside each lane the same key reads
only +0.333 and -0.333; the whole-batch seat tau (+0.467) is likewise carried by the 9
cross-lane pairs (+0.556) and reads +0.333 inside each lane - one flipped pair from zero.

Same-day sign table for the same keys (cited, not re-measured):

| Batch | n | Span | Filed tau | Age tau (sign shown) | Seat tau | Source |
|---|---:|---:|---:|---|---:|---|
| wave-2 | 14 | 60 s train | -0.209 | -0.511 (desc) | +0.055 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14) |
| wave-5 | 4 | - | +0.667 | +0.667 (desc) | +1.000 (desc) | `studies/git49-verdict-wave6-ordering-1214.md:97` (2026-12-14) |
| wave-6 | 13 | 1786 s | -0.128 | +0.455 (asc) | +0.077 | `studies/git49-verdict-wave6-ordering-1214.md` (2026-12-14) |
| wave-7 | 15 | 47 s | +0.058 | +0.165 (asc) | +0.058 | `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14) |
| wave-16 (this study) | 6 | 12 s | -0.067 | +0.200 (asc) | +0.467 (artifact) | this file, 2026-12-14 |

Filed tau flips sign in **4 of the 4 adjacent batch transitions** (-0.209 → +0.667 → -0.128 →
+0.058 → -0.067): 3 negative, 2 positive across 5 same-day batches.

### Hub-order bound (tier B window x tier M commits, measured 2026-12-14)

Relayed window 2026-12-14T14:15:20Z-31Z (**11 s wide**) against the 12 s commit train:

| Seat | Commit (M) | commit→hub offset range (s) |
|---|---|---|
| git11 | 14:13:04Z | [136, 147] |
| git33 | 14:13:09Z | [131, 142] |
| git35 | 14:13:11Z | [129, 140] |
| git48 | 14:13:13Z | [127, 138] |
| git13 | 14:13:15Z | [125, 136] |
| git44 | 14:13:16Z | [124, 135] |
| **all rows** | - | **[124, 147] s, width 23 s** |

The feasible commit→hub offset is near-constant (124-147 s) and its width (**23 s**) exceeds
the whole relayed window (**11 s**): a hub stamp in commit order is feasible (offsets
136/133/133/133/133/134 s) and so is a fully **reversed** hub order (offsets 124/126/129/132/
135/141 s, every one inside its row's range). **Hub LANDED order is unassigned** from
in-clone records; committer order must never be quoted as hub order.

## Findings

F1. **The relayed window trails the commits by a near-constant 124-147 s; the two clocks are
2 minutes apart and must never be merged.** The brief's "landed git 2026-12-14T14:15:20Z-31Z"
is a hub reading of the same 6-row batch whose squash commits are at 14:13:04Z-14:13:16Z
(tier M; same seats, same count, same "3 recent fills" split). This is the tightest and
lowest commit→hub band of the day (wave-2 [135,245] s, wave-7 175-188 s, wave-6
[-1627,+1899] s) and the first whose per-row width (11-12 s) is as small as the window
itself - yet still too wide to fix the order (F4).

F2. **Wave-16 is the day's cleanest two-lane interleave, and the lanes are equal.** Recent
rows (git11, git35, git13; filed 13:20:44Z-13:50:34Z) take positions 1/3/5 and accumulated
rows (git33, git48, git44; filed 09:58:14Z-10:07:53Z) take 2/4/6: switch rate 5/5 = 1.00,
10x the 0.10 chance rate for a random 3/3 interleave, against wave-7's 0.786. The batch
order is a lane-level fact; position-level "why was git13 5th" questions are not answerable
from any key measured here.

F3. **Every portable key is null, sign-unstable, or a lane artifact.** Filed tau -0.067
(n=15 pairs) with adjacent monotonicity 2/5, and it flips sign across the day's five batches
(4/4 adjacent transitions). Proxy age asc +0.200 whole, but -0.333 inside the recent lane and
+0.333 inside the accumulated lane - the whole-batch value is the between-lane row-clock gap
(4.69x), not inside-batch ordering. Seat tau +0.467 is the day's only non-null seat value and
it is a lane artifact: +0.556 on cross-lane pairs versus +0.333 inside each lane, and the two
attributes are near-collinear in this batch (recent seats 11/13/35, accumulated seats
33/44/48 - every accumulated seat outranks every recent seat except git33 vs git35). Fill-id
keys are worse (cycle asc -0.231 with 2 ties, fill number asc -0.273 with 4 ties).

F4. **Hub verdict order cannot be read from this clone at all for wave-16.** The pairing
width 23 s exceeds the relayed window 11 s, so both the commit order and its reverse are
feasible hub orders; `hub order: unassigned` is the only honest reading. True READY age and
builder-tip clocks are NIC 6/6 (`burst/supervisor.py:102-106`; no branch-tip objects), so the
one clock that would decide the question is unmeasured, not merely weak.

F5. **The younger rows are not served first inside their lane - the sign flips again.** In the
recent lane the youngest proxy age (git13, 1361 s) lands *last* (position 5) and the two
52-minute rows land 1st and 3rd: age-asc tau -0.333. In the accumulated lane the oldest
(15302 s, git44) lands last: +0.333. Both lanes read as stored-queue order with no portable
key, which is why any oldest-first or youngest-first rule must be stated per lane and never
for the batch.

F6. **The wave-16 landing wave is 12 s of verdict activity inside a ~15 min metronome.**
Band B10 sits 14.82 min after B09 in the 12-batch afternoon sequence
(`studies/git29-seat-wave18-pace-1214.md:138-145`, 2026-12-14: inter-batch gaps 14.40-15.12
min, median 14.82 min, spans sum to 151 s of a 9909 s window = 1.5%). Verdict ordering is
therefore a 12-second question repeated every quarter hour; the cadence, not the order, is
the stable quantity.

## Ranked recipe: verdict ordering inside a landing batch (scored; winner named)

Weights: correctness of the order reading 0.35, measurability 0.25, decision usefulness
0.25, cost/safety 0.15. Scores 1-5, same rule set as the wave-6 and wave-7 precedents,
re-scored on wave-16 deciding numbers.

| Rank | Rule | Corr. | Meas. | Use | Cost | Weighted |
|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Read a multi-lane batch as an interleaved dispatch drain, never as one age-ordered train: stamp each landed row with its dispatch lane (fill recency) and report the lane sequence and switch rate.** Deciding numbers: wave-16 n=6, 12 s span, sequence R A R A R A, switch rate 5/5 = 1.00 (chance 0.10; wave-7 0.786); lanes are 3/3 with a 3h12m51s filed void at the split; portable keys null or sign-unstable (filed -0.067, 4/4 day-wide sign flips). | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Stratify every whole-batch key by lane before quoting it; judge at lane level, never at position level.** Deciding numbers: seat tau +0.467 whole → +0.556 cross-lane vs +0.333 inside each lane; proxy age asc +0.200 whole → -0.333 recent lane / +0.333 accumulated lane; recent-lane filed asc +1.000 is construction-confounded (filed span 29m50s vs the 12 s commit span). | 5 | 4 | 4 | 5 | **4.50** |
| 3 | **Print `hub order: unassigned` whenever the relayed window is narrower than the commit span or the pairing width exceeds the window, and keep committer order labelled a proxy.** Deciding numbers: window 11 s vs span 12 s; per-row commit→hub offsets [124,147] s, width 23 s; reversed hub order feasible; Clock A and builder tips NIC 6/6. | 5 | 4 | 3 | 5 | **4.40** |
| 4 (REJECTED) | **Predict or enforce oldest-filed-first, youngest-first, or seat-drain order inside a batch.** Deciding numbers against: filed tau -0.067 (2/5 adjacent); the oldest-filed row (git44, 09:58:14Z) lands 6th and the youngest (git13, 13:50:34Z) lands 5th; seat +0.467 is a lane artifact (F3); filed tau flips sign in 4/4 adjacent same-day batches (-0.209/+0.667/-0.128/+0.058/-0.067). | 1 | 2 | 2 | 3 | **1.90** |
| 5 (REJECTED) | **Read wave-16 as a post-window cluster, as the wave-12 round did.** Deciding numbers against: wave-16's relayed window *trails* the commits by 124-147 s, while wave-12's window closed 88-147 s *before* its commits (`studies/git35-verdict-wave12-ordering-1214.md`, 2026-12-14) - opposite orientations need opposite rules; wave-16 has 6 rows in one 12 s train, wave-12 claimed 7 rows in a 47 s train. | 1 | 3 | 2 | 3 | **2.05** |
| 6 (REJECTED) | **Merge proxy age into READY age to make the ordering decidable.** Deciding numbers against: Clock A NIC 6/6 while Clock P spans 1361-15302 s (11.2x) - a proxy-age order is a row-clock order, and wave-16 shows it flips sign inside the recent lane (-0.333). | 1 | 1 | 2 | 2 | **1.40** |

Winner: rule 1. It is the only rule that reads what the batch actually does (lanes, with
5/5 = 1.00 switches at equal 3/3 sizes) without inventing a per-row key the clone cannot
measure. Rules 2 and 3 are adopted as rule 1's instrumentation, not as rivals: without lane
stratification the seat key looks like a +0.467 seat effect (F3), and without the hub bound a
leader quotes committer order as verdict order (F4).

Measurable check for the winner (follow-up probe): for each row of the next 2-3 batches,
stamp the dispatch lane (fill recency), the filed stamp, the committer time and - once the
hub exposes it - the true READY and LANDED seconds. Rule 1 predicts: the lane switch rate
stays at or above the wave-7 level (>=0.786) with lanes alternating inside the batch, and no
portable filing/seat/age key reaches |tau| > 0.3 whole-batch. A batch in which one lane
drains completely before the other starts (switch rate <= 0.5) refutes the interleave
reading and moves rule 1 to a lane-block reading.

## Limits / unscanned scope (stated honestly)

- **True READY→LANDED per row is NIC 6/6.** Per-row READY and LANDED note seconds are not in
  this clone (`burst/supervisor.py:102-106` drops the event `at`; no board export). The
  verdict-order question is therefore answered on a labelled committer-order proxy, never on
  verdict stamps.
- **Hub LANDED order is unassigned**, not "probably commit order": the pairing width 23 s
  exceeds the 11 s relayed window and a reversed order is feasible (F4). The window bounds
  14:15:20Z-31Z are tier B (this row's brief).
- **Builder-branch tips are NIC 6/6.** `git log --all --grep=<row>` returns exactly one
  object per row (its own squash); no branch-tip commit naming any wave-16 row exists in this
  clone at HEAD.
- **n=6 is one 12-second batch on one day (2026-12-14).** The 15 pairs rest on a small
  sample: one flipped pair moves a whole-batch tau by 0.133, and the per-lane taus rest on 3
  pairs each (one flip = 0.667). The lane-switch 1.00 is a descriptive reading of one batch,
  not a rate; the 0.10 chance figure is the random-interleave bound for a 3/3 split only.
- **The lane boundary is a fixed 13:00Z filed cut, not a hub field.** It reproduces the
  brief's "3 recent fills" split and `studies/git13-...-wave16-1214.md:145`, but the
  authoritative dispatch/fill cohort field is board-side and unscanned; the lane names used
  here (recent / accumulated) are a filed-age reading of that cohort.
- **Filed decode is tier D** and inherits any row-id stamp error; the cohort split is
  corroborated by the fill ids in the landing subjects themselves (fill7 cycle403, fill14
  cycle390, fill1 cycle406, fill7 cycle389, measured 2026-12-14).
- **The commit clock and the relayed window are 124-147 s apart (F1)**; the offset is bounded
  but not measured per row, so no statement is made about which row the hub stamped first.
- **Self-reference, stated:** this row (`t_26121414223901a1cf`, seat git35, filed
  2026-12-14T14:22:39Z, row-id decode) is a *post-wave replacement* on one of the six seats
  wave-16 emptied. It is not in the wave-16 batch (no commit for it exists in this clone at
  measurement time), and its seat's wave-16 row is `t_2612141320498c78d6` (position 3). Its
  own landing will land in a later batch and is not scored here.
- **Unscanned scope:** the 12-batch afternoon sequence's other batches, non-study
  (engine/bot) rows, and the wave-8/wave-14 rounds on this same slug (clocks published,
  cohort tables shipped as placeholders, `studies/git13-blocked-seat-recovery-wave8-1214.md`
  / `-wave14-1214.md`, 2026-12-14) are cited for clocks only, never re-measured here.
- **Study only:** this row changes no other file, edits no engine/bot code, and holds no
  keys, account ids or seats' row ids beyond the six it measures.

## Sources (dated; reference date 2026-12-14)

- tool: in-clone measurement of the 6 wave-16 squash commits (`git log --all --pretty=
  '%h|%ct|%cI|%s'`): 762162f/6442112/55ba14c/630d736/87a975b/3f4e5b6 at epochs
  1797257584-1797257596 = 2026-12-14T14:13:04Z-14:13:16Z, plus `git log --all --grep=<row>`
  (1 hit per row; builder tips NIC 6/6) — 2026-12-14 — this worktree, tier M
- tool: this row's brief (row t_26121414223901a1cf, SL-GOAL fill6 cycle409): wave-16 landing
  window 2026-12-14T14:15:20Z-31Z, 6 rows, seats git11,13,33,35,44,48, proofs PASS, incl 3
  recent fills; zero-open git11,13,33,35,44,48; scoped landed >=1755 (6 new since
  2026-12-14T14:11:01Z) — 2026-12-14 — hub reading quoted in the row brief, tier B
- tool: wave-16 blocked-seat recovery study: the row→seat→carrier map for the same 6 rows
  (git11 762162f, git33 6442112, git35 55ba14c, git48 630d736, git13 87a975b, git44 3f4e5b6)
  and the "3 recent fills" filed split (git13 13:50:34Z, git11 13:20:44Z, git35 13:20:49Z vs
  git33 10:07:42Z, git48 10:07:53Z, git44 09:58:14Z) — 2026-12-14 —
  `studies/git13-blocked-seat-recovery-wave16-1214.md:144-145` (this repo)
- tool: seat pace study, band B10: 14:13:04-14:13:16, 6 rows, 12 s span, seats
  git11,33,35,48,13,44, row-clock median 148.85 min (22.68-255.03), boundary shas
  762162f..3f4e5b6; the 12-batch afternoon sequence (gaps 14.40-15.12 min, median 14.82 min;
  spans 151 s of a 9909 s window) — 2026-12-14 — `studies/git29-seat-wave18-pace-1214.md:138-145`
  (this repo)
- method: wave-7 verdict-ordering train (n=15, 47 s span, filed +0.058, age-asc +0.165, seat
  +0.058, two-lane interleave 11/14 = 0.786, hub window 34 s narrower than the 47 s commit
  span ⇒ hub order unassigned; the interleave rule this study re-scores) — 2026-12-14 —
  `studies/git23-verdict-wave7-ordering-1214.md` (this repo)
- method: wave-6 verdict-ordering train (n=13, 1786 s span in S1/S2/S3, filed -0.128,
  age-asc +0.455, seat +0.077, hub-bound width 3526 s vs the 1786 s span; the same-day
  sign-flip table for wave-5 filed +0.667 / age-desc +0.667 / seat-desc +1.000) — 2026-12-14 —
  `studies/git49-verdict-wave6-ordering-1214.md` (this repo)
- method: batch-landed-order method owner (committer order is a labelled proxy for landed
  order; filed is a row-id decode; proxy age is an upper bound never labelled READY age;
  hub order unassigned whenever the pairing width exceeds the commit train; wave-2 train n=14
  filed -0.209, age-desc -0.511, seat +0.055, per-row commit→flip [135,245] s) — 2026-12-14 —
  `tests/test_git2_batch_landed_order_1214.py` (this repo)
- method: wave-12 verdict-ordering round on this same slug (7 rows, 47 s claimed span, hub
  window 13:06Z-13:15Z closing 88-147 s *before* the commits; concordance table shipped as
  `?` placeholders, so no wave-12 numbers are cited) — 2026-12-14 —
  `studies/git35-verdict-wave12-ordering-1214.md` (this repo)
- tool: supervisor note reader drops the event `at` (`notes_of`, :102-106), which is why
  per-row READY/LANDED seconds and hub `claimed_at` are NIC for all 6 rows — 2026-12-14 —
  `burst/supervisor.py` (this repo)
- tool: READY/LANDED note vocabulary (READY/FIX at the gate, LANDED at the hub, parsed with
  branch+sha) — 2026-12-14 — `superleader/ready_note.py:98-99,107,122-128` (this repo)
- tool: kit fill rule H01 and FIRST-GO — 2026-12-14 — `burst/KIT_PREAMBLE.txt:17,19`
  (this repo, read 2026-12-14)
- tool: wave-8 and wave-14 rounds on this same slug family (clocks published, cohort result
  tables shipped as placeholders, cited for clocks only) — 2026-12-14 —
  `studies/git13-blocked-seat-recovery-wave8-1214.md`,
  `studies/git13-blocked-seat-recovery-wave14-1214.md` (this repo)
- proven-math (flagged, not counted): Kendall tau = (concordant − discordant)/(concordant +
  discordant) with ties excluded; ordinary median of a stated n; elapsed-time arithmetic
  against stated bounds; the random-interleave bound 2/C(6,3) = 0.10; 1/6 = 16.7%, 3/6 = 50%,
  5/5 = 100%, 4/4 = 100%, 1.2x/4.69x/11.2x ratios of the stated medians and ranges.

## CHECK

Brief CHECK: `test -f studies/git35-verdict-wave16-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-verdict-wave16-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git35-verdict-wave16-ordering-1214.md --today 2026-12-14` (expect exit 0, no STALE line; every dated source is 2026-12-14, inside the 60-day tool threshold, and the method sources are 2026-12-14 too).

Numbers re-checked 2026-12-14 in one pass against the measured table above (tau arithmetic on
15 pairs, lane medians, hub offsets, and the day-wide sign table).

Scope: this row's committed diff is only `studies/git35-verdict-wave16-ordering-1214.md`; the
harness `opencode.json` modification (present before this row's first edit, measured
2026-12-14) is outside this brief, is restored before commit, and is never staged.