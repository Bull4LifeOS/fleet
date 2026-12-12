# Wave-18 land order vs READY order, recomputed: hub order is main order (66/66), seat and SEEN predict nothing, and FIFO-by-READY still rests on n=2

Slug: `drain18-order-recompute-1210` · Date: 2026-12-12 · Seat: git32 · Row: t_261212004541282886

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/drain18-order-recompute-1210.md (new; this file)

Evidence freeze: hub/brief times are brief-supplied for the wave window
2026-12-11T05:27:27Z-05:28:19Z (18 lands); git measurements are this clone's
`main` at HEAD `bdd9f42ca994` (2026-12-12T00:52:59Z, 843 first-parent commits),
replayed this run. The checker END freeze 2026-12-11T05:30:33Z is context only
and enters no correlation. Stand-down check this run: this slug was absent
from `studies/` (repo-wide search, 0 hits); no same file landed first.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Wave-18 land order vs READY order, recomputed (fill27, git32
  allocation): 18 lands 2026-12-11T05:27:27Z-05:28:19Z against READY
  timestamps; rank correlation computed myself. Deliverable: this one new
  study file — evidence table (row ids + timestamps / artifact + at-time),
  >=5 dated sources, ranked conclusion (first = do first). No code changes.
- **BEST:** Recompute, do not copy. The fill17 predecessor exists only as a
  test carrier (`tests/test_drain18_order_1210.py`, git32) whose study file
  never landed; its numbers are re-derived here from this clone's git log on
  a later HEAD, not transcribed. Two new cuts are added: creation order
  split by filing cohort (E4) and SEEN-duration tau beside its rho (E3).
  Mechanism inherited from git8 (append-only queue, one snapshot in stored
  order, no enqueue clock).
- **DATA:** Measured 2026-12-12 in this clone at `main` HEAD `bdd9f42ca994`.
  The 18 evidence commits are one consecutive first-parent block
  (`35a7c6c049ea`..`aaacd3c21385`), author == committer on all 18, main times
  2026-12-11T05:22:04Z-05:25:10Z (186 s span, median gap 6 s; gaps of 355 s
  before and 846 s after the block). Kendall tau vs land position (153
  pairs): seat -0.046 (73/80), rho -0.028; row-creation +0.333 (102/51),
  rho +0.492 overall — but -0.733 (2/13) inside the six-row 02:45Z cohort
  and mixed (+1.000 / -0.333) in the four smaller cohorts (E4). Hub-vs-main
  on the 12 per-row-stated hub times: 66/66 concordant. Final READY is
  stated for only 2 of 18 rows (git2 2026-12-11T05:08:43Z, git43
  2026-12-11T05:19:00Z), 1/1 pair concordant — consistent, not a measured
  correlation. SEEN-note subset 1/3 concordant; SEEN-duration subset
  tau -0.800 / rho -0.900 on n=5 (1/10 concordant). Code verified by direct
  read: `superleader/landing_queue.py:371` enqueue, `:480` `pop(0)`;
  `superleader/landing_process.py:983,987` one snapshot in stored order.
- **PLAN:** (1) stand-down check (slug absent); (2) replay the 18-commit
  block from `git log --first-parent main` and identify it with the hub
  wave by count + seat set + proximity; (3) compute Kendall tau / Spearman
  rho for seat, row-creation (overall and per cohort), hub, final READY,
  SEEN-note time, and SEEN duration against land position, each labelled
  with its n; (4) score >=4 leader rules, name the winner and its first
  builder step; (5) run the brief CHECK, the freshness tool, and the full
  suite via the checker sub-agent, then commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain18-order-recompute-1210.md`
  >= 5; `python3 tools/study_freshness_check.py studies/drain18-order-recompute-1210.md`
  exits 0 with no STALE line; evidence table carries row ids + timestamps /
  artifact + at-time; >=5 in-threshold dated sources under `## Sources`;
  ranked conclusion with first = do first; full suite green; only this
  file changed in the commit.

## Question

(a) In the 18-land wave hub-noted 2026-12-11T05:27:27Z-05:28:19Z, does land
order follow READY/enqueue order (FIFO), seat number, row-creation time, or
SEEN time/duration? (b) Which of these can a leader compute before the next
wave, with what n — and what must the leader refuse to predict?

## Prior work read first (this clone, this run)

1. `tests/test_drain18_order_1210.py` (git32, fill17, row
   t_261211053225593b40) — the direct predecessor, carried as a test because
   its allocated study file (`drain18-order-1210`) never landed in
   `studies/`. Every number below was recomputed from git this run on HEAD
   `bdd9f42ca994` and matches its carrier; this file adds the per-cohort
   creation cut and the SEEN-duration tau, and is the fill27 deliverable.
2. `studies/wave-landing-order-1210.md` (git5, 2026-12-11) — two 5-row
   batches: 0/10 inversions vs commit/main order for the SEEN batch; seat
   and row-creation predict nothing; sweep label beats age.
3. `studies/git8-lander-queue-fairness-1210.md` (git8, 2026-12-10) — the
   mechanism: positional FIFO append, `pop(0)` dequeue, `sort` accepted but
   not applied, no timestamp recorded; re-create resets age. Its winner
   (stamp `enqueued_at`) is inherited, not re-argued.
4. `studies/lander-wave-batching-1210.md` (git2, 2026-12-11) — two-clocks
   discipline: hub-note times are not merge times.
5. `tests/test_fastest_seen_to_land_1210.py` (git9, fill17) — SEEN durations
   for five wave-18 rows (274/296/408/626/628 s) and the warning that SEEN
   seconds are the final agent leg, not the note-to-land interval.
6. This row's brief (fill27, git32 allocation): hub window
   2026-12-11T05:27:27Z-05:28:19Z, 18 lands. No per-row READY ledger for
   wave-18 exists in this clone.

Gap, stated once: the queue mechanism says land order = enqueue order, but
READY/enqueue times are recorded nowhere in the clone, so an n=18
land-vs-READY correlation cannot be computed from evidence here. This study
computes everything computable (main order, seat, creation overall and per
cohort, hub subset, final-READY subset, SEEN subsets) and marks each n.

## Method basis (proven math, flagged; bare years, not counted as dated sources)

- **Kendall tau (1938), inversion counting:** concordant vs discordant
  pairs out of n*(n-1)/2; tau = (concordant - discordant) / total; +1
  identical order, 0 uncorrelated, -1 reverse. n=18 gives 153 pairs. No
  ties occur below (all seats, creation seconds, and SEEN values are
  distinct in their samples). Normal-approximation z for tau uses
  Var = 2(2n+5) / (9n(n-1)).
- **Spearman rho (1904):** Pearson correlation of the ranks, reported as a
  second statistic so no conclusion rests on one coefficient.
- **Conservation law (flagged, via git8):** one sequential work-conserving
  lander has the same mean wait under any order — order decides *who*
  waits, never mean speed. A FIFO verdict here is about predictability.

Replay (all numbers below come from this command family, run this run):

```
git log --first-parent main --format='%H|%aI|%cI|%s'   # HEAD bdd9f42ca994
```

Row-creation time is decoded from the row-id prefix `t_YYMMDDHHMMSS...`
(e.g. `t_261211024617830869` -> 2026-12-11T02:46:17Z). Seat is parsed from
`burst agent gitN` in the commit subject. Git times are converted to UTC.
Cluster rule: the 18 evidence commits are consecutive on first-parent
`main` with internal gaps 4-31 s, a 355 s gap before the block and an
846 s gap after it, so any break in [31, 355] s gives the same wave.

## Evidence

### E1. Identifying the git block with the hub wave-18 (three independent checks)

| Check | Git side (this clone, this run) | Hub/brief side |
|---|---|---|
| Count | exactly 18 consecutive lands, 2026-12-11T05:22:04Z-05:25:10Z, then 846 s with no land | 18 landed, 2026-12-11T05:27:27Z-05:28:19Z |
| Seat set | {git1,2,3,6,8,9,16,20,22,30,31,32,33,42,43,44,45,46} (parsed from subjects) | same 18 seats per the fill17 brief listing (brief-side) |
| Proximity | block ends 05:25:10Z; next git cluster starts 05:39:16Z | hub window starts 323 s after the git block starts, 189 s after it ends |

Spans differ — git 186 s vs hub 52 s — so hub LANDED notes were posted in a
compressed sweep after the lands, not one per land at land spacing. No
per-row hub gap is computed anywhere except where the brief states the
row's own time (E2).

### E2. The wave: land position (main order), seat, commit, row id, hub LANDED where brief-stated

| Pos | Seat | Commit (main, UTC) | Row id (creation UTC) | Hub LANDED 2026-12-11 (brief-stated) | Git->hub lag |
|---|---|---|---|---|---|
| 1 | git42 | 35a7c6c049ea 05:22:04Z | t_261211024617830869 (02:46:17Z) | not stated per row | — |
| 2 | git30 | 86ad3417d729 05:22:10Z | t_261211035246a07b1e (03:52:46Z) | not stated per row | — |
| 3 | git45 | 82d9db332b11 05:22:16Z | t_26121102462067bbfa (02:46:20Z) | 05:27:33Z | 317 s |
| 4 | git22 | d7269a02f7c2 05:22:22Z | t_2612110245541a8597 (02:45:54Z) | 05:27:36Z | 314 s |
| 5 | git31 | c69387c647de 05:22:29Z | t_2612110222142f56eb (02:22:14Z) | 05:27:38Z | 309 s |
| 6 | git33 | 7cddfc8923ef 05:23:00Z | t_2612110222166a1850 (02:22:16Z) | 05:27:42Z | 282 s |
| 7 | git32 | 80ec263e8a87 05:23:06Z | t_2612110246035fc617 (02:46:03Z) | not stated per row | — |
| 8 | git6 | 96f58023c54d 05:23:18Z | t_261211035309e5cc7e (03:53:09Z) | not stated per row | — |
| 9 | git3 | 5079630224ba 05:23:46Z | t_261211024547bd6711 (02:45:47Z) | not stated per row | — |
| 10 | git2 | 15dabf307f82 05:23:51Z | t_2612110245452c6780 (02:45:45Z) | 05:27:52Z | 241 s |
| 11 | git1 | c3b24d4e65de 05:24:15Z | t_26121103524335eef9 (03:52:43Z) | 05:27:55Z | 220 s |
| 12 | git20 | b611e8fd7d1d 05:24:30Z | t_261211043036b78c08 (04:30:36Z) | 05:27:58Z | 208 s |
| 13 | git16 | 3656c7f03914 05:24:35Z | t_261211044944703753 (04:49:44Z) | 05:28:01Z | 206 s |
| 14 | git8 | 544c901c76fc 05:24:39Z | t_261211044939d9018b (04:49:39Z) | 05:28:04Z | 205 s |
| 15 | git9 | 2112788faa06 05:24:52Z | t_2612110449412f3649 (04:49:41Z) | 05:28:08Z | 196 s |
| 16 | git43 | 2d5da756a510 05:25:00Z | t_261211022222e57a69 (02:22:22Z) | 05:28:13Z | 193 s |
| 17 | git44 | 03972a1c5f92 05:25:05Z | t_261211043047ea501a (04:30:47Z) | not stated per row | — |
| 18 | git46 | aaacd3c21385 05:25:10Z | t_261211043049eaec7d (04:30:49Z) | 05:28:19Z | 189 s |

Author == committer on all 18. Git->hub lags on the 12 stated rows fall
monotonically 317 s -> 189 s in land order: the hub sweep posted notes in
land order faster than the lands arrived. Internal git gaps:
6,6,6,7,31,6,12,28,5,24,15,5,4,13,8,5,5 s (sum 186 s, median 6 s).

### E3. Rank correlations against land position (each computed this run; n stated per row)

| Variable | n | Pairs | Concordant / Discordant | Kendall tau | Spearman rho | Reading |
|---|---|---|---|---|---|---|
| Seat number | 18 | 153 | 73 / 80 | -0.046 | -0.028 | no signal (z approx -0.27) |
| Row-creation (row id), overall | 18 | 153 | 102 / 51 | +0.333 | +0.492 | borderline overall (z approx +1.93) — cohort artifact, see E4 |
| Hub LANDED vs main position (brief-stated rows) | 12 | 66 | 66 / 0 | +1.000 | +1.000 | hub notes preserve land order exactly |
| Final READY vs land position (git2, git43 only) | 2 | 1 | 1 / 0 | +1.000 | +1.000 (trivial) | consistent, not significant |
| SEEN-note time vs land (git20, git31, git33) | 3 | 3 | 1 / 2 | -0.333 | -0.500 | FIFO-by-SEEN fails its subset |
| SEEN duration vs land (git46 274 s, git9 296 s, git1 408 s, git31 626 s, git33 628 s) | 5 | 10 | 1 / 9 | -0.800 | -0.900 | shortest SEEN landed last; longest first |

### E4. Row-creation split by filing cohort (cohorts cut at >60 s gaps in sorted creation)

| Cohort (creation 2026-12-11) | Seats in creation order | Land positions in that order | n | Tau (pairs) |
|---|---|---|---|---|
| 02:22:14Z-02:22:22Z | git31, git33, git43 | 5, 6, 16 | 3 | +1.000 (3/0) |
| 02:45:45Z-02:46:20Z | git2, git3, git22, git32, git42, git45 | 10, 9, 4, 7, 1, 3 | 6 | -0.733 (2/13), rho -0.886 |
| 03:52:43Z-03:53:09Z | git1, git30, git6 | 11, 2, 8 | 3 | -0.333 (1/2) |
| 04:30:36Z-04:30:49Z | git20, git44, git46 | 12, 17, 18 | 3 | +1.000 (3/0) |
| 04:49:39Z-04:49:44Z | git8, git9, git16 | 14, 15, 13 | 3 | -0.333 (1/2) |

The overall +0.333 mixes these cohorts: late-filed cohorts (04:30Z, 04:49Z)
landed in the back half, which manufactures a positive overall figure even
though creation order inside the cohorts is +1.000, -0.733, -0.333, +1.000,
-0.333 — i.e. no consistent within-cohort rule, and a near-perfect reversal
in the only cohort large enough to matter (n=6, 02:45Z).

### E5. The READY/FIFO evidence, row by row (brief-supplied times only)

| Seat | Final READY 2026-12-11 (brief) | Main land (git, UTC) | Hub LANDED (brief) | READY->main-commit | READY->hub-land |
|---|---|---|---|---|---|
| git2 | 05:08:43Z (after FIX-last residue) | 05:23:51Z pos 10 | 05:27:52Z | 908 s | 1149 s |
| git43 | 05:19:00Z (second READY, after FIX 05:09:19Z) | 05:25:00Z pos 16 | 05:28:13Z | 360 s | 553 s |

The one final-READY pair is concordant with land order (git2 READY first,
lands first) — but a single pair is concordant with probability 1/2 under
no order at all, so this is mechanism-consistency, not a measured
correlation. Supporting shape, not a correlation: git43 was created in the
earliest filing batch (02:22:22Z, with git31/git33) yet lands 16th, exactly
where a FIX -> re-READY re-enqueue to the back of the queue puts it.

## Sources

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief t_261212004541282886, fill27 git32 allocation (hub window 05:27:27Z-05:28:19Z) | 2026-12-12 | row brief (board-side, not stored in clone) | tool, within 60d |
| 2 | This repo: git main first-parent history measured this run (HEAD bdd9f42ca994) | 2026-12-12 | `git log --first-parent main` (local) | tool, within 60d |
| 3 | Predecessor carrier: wave-18 land order vs READY order (git32, fill17, row t_261211053225593b40) | 2026-12-11 | tests/test_drain18_order_1210.py (local) | method, within 2y |
| 4 | Landing order inside batches: the 00:06 wave (git5) | 2026-12-11 | studies/wave-landing-order-1210.md (local) | method, within 2y |
| 5 | Lander queue fairness: FIFO mechanism, no enqueue clock (git8) | 2026-12-10 | studies/git8-lander-queue-fairness-1210.md (local) | method, within 2y |
| 6 | Fastest SEEN->LANDED in wave18: SEEN durations and the agent-leg warning (git9) | 2026-12-11 | tests/test_fastest_seen_to_land_1210.py (local) | method, within 2y |
| 7 | Landing queue: append enqueue, pop(0) dequeue, snapshot pass in stored order (read this run) | 2026-12-12 | superleader/landing_queue.py:371,480; superleader/landing_process.py:983,987 (local) | tool, within 60d |
| 8 | Lander wave batching: two-clocks cluster replay (git2) | 2026-12-11 | studies/lander-wave-batching-1210.md (local) | method, within 2y |

In-threshold dated sources: 8 (tool 3, method 5). Proven math (flagged in
Method basis, bare years, not counted): Kendall tau 1938, Spearman rho 1904,
Little's law 1961.

## Findings

1. **Land order is main order, exactly, on every row where both clocks are
   stated.** The 12 brief-stated hub LANDED times rise strictly with main
   position (positions 3,4,5,6,10,11,12,13,14,15,16,18): 66/66 concordant
   pairs. The 6 unstated rows (pos 1,2,7,8,9,17) are bounded by the hub
   window; their per-row hub times are not invented here. A leader can read
   land order off `main` after the wave; the hub sweep preserves it.
2. **The headline READY correlation cannot be computed at n=18 — it is
   n=2, and n=2 proves nothing.** Only git2 (05:08:43Z) and git43
   (05:19:00Z, final READY) carry a stated READY time; the pair is
   concordant (1/1), which happens half the time under no order at all.
   Verdict: consistent with the queue mechanism (append on enqueue,
   snapshot in stored order), untested at wave scale. Any quote of a
   wave-18 READY tau without its n=2 is fabricated precision.
3. **Seat number predicts land order not at all.** tau -0.046, rho -0.028
   over 153 pairs: a coin flip, re-derived this run. "Lower seat lands
   first" would have been wrong on 80 of 153 pairs. The wave opens git42,
   git30, git45, git22 and closes git43, git44, git46.
4. **Row-creation's overall +0.333 is a cohort-mixing artifact (E4).**
   Inside cohorts it is +1.000 (n=3), -0.733 (n=6), -0.333 (n=3), +1.000
   (n=3), -0.333 (n=3): no consistent rule, and the largest cohort
   (02:45Z, six rows filed within 35 s) lands almost exactly backwards
   (creation git2,git3,git22,git32,git42,git45 -> positions 10,9,4,7,1,3).
   The overall figure only says late-filed cohorts tended to land in the
   back half this wave. Creation order must not be used as a FIFO proxy.
5. **SEEN predicts land order backwards in both its clocks.** SEEN-note
   time: 1/3 concordant (git20 SEEN earliest at 05:01:12Z yet lands pos 12,
   behind git31/git33). SEEN duration: tau -0.800 / rho -0.900 on n=5 —
   git46's shortest leg (274 s) landed last (pos 18), git31/git33's longest
   (626/628 s) landed first (pos 5/6). The land gate accepts any SEEN note
   and reads no duration, so neither clock is an input to land order.
6. **The two clocks compress differently: lands span 186 s, hub notes
   52 s, and the git->hub lag falls 317 s -> 189 s in land order.** Hub
   LANDED times are a post-land sweep in land order, not land instants.
   Subtracting hub from git per row manufactures a fake "acceleration".
7. **What a leader can predict next wave:** (i) land order = enqueue order
   = main order, auditable after the wave against `main`; (ii) a FIX ->
   re-READY row drops toward the back of its wave (git43 shape); (iii)
   seat, SEEN (either clock), and row-creation predict nothing and must not
   be tie-breaks; (iv) READY order itself cannot be read today — no clock
   records it — which is the one gap worth a builder row.

## Ranked recipe

Criteria (each scored 1-5, 5 best), stated before scoring: **C1
predictability** (does it forecast within-wave order) · **C2 verdict
safety** (5 = order-only) · **C3 build cost** (5 = smallest diff, reuse) ·
**C4 testability** (red-green in the suite / measurable next wave) · **C5
dated evidence** above.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **A. Stamp `enqueued_at` + pass/snapshot id on landing queue records (git8 winner, reused), and audit each wave: hub order vs main order vs enqueue order, inversions reported per wave with n** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | B. Interim leader rule only: predict land order = main/enqueue order; expect FIX->READY demotion to the back; never rank by seat, SEEN, or row-creation | 4 | 5 | 5 | 3 | 4 | 21 |
| 3 | C. Read the hub window as land spacing/order evidence per row | 2 | 5 | 5 | 2 | 1 | 15 |
| 4 | D. Predict by seat number or row-creation time (the overall +0.333) | 1 | 5 | 5 | 3 | 1 | 14 |

Why the losers lose:

- **B** is right as far as it goes (Findings 1, 2, 5) and applies today at
  zero build cost, but without an enqueue clock it cannot separate a
  genuine FIFO violation from a re-enqueue next wave. Interim rule until
  A lands, not the destination.
- **C** is refuted by Finding 6/E2: hub notes are a compressed post-land
  sweep (52 s span, lag falling 317 s -> 189 s). Reading them as land times
  invents the very intervals a FIFO test would consume.
- **D** is refuted twice over: seat tau -0.046 over the full wave, and
  creation tau -0.733 inside the largest cohort (E4). The overall +0.333
  is the tempting number — named here and rejected explicitly, because it
  is the only positive-looking statistic a leader can compute without
  board notes, and E4 shows it is cohort mixing, not a rule.

**Winner: A, with B as the interim leader rule until it lands.** A is
git8's winner reused, not a new invention: one `enqueued_at` stamp per
queue record plus a pass/snapshot sequence number. Expected effect: the
next wave's READY-order correlation becomes computable from the queue file
alone (n=18, not n=2), a git43-style demotion shows as a fresh enqueue
sequence, and the hub-vs-main audit in E3 becomes a one-command check.

### Winner catch spec (first executable step for the follow-up builder row)

- **File (red first):** `tests/test_landing_queue_order.py` (the file git8's
  spec already names). Red assertions on current wiring, then green:
  1. `enqueue` stamps `enqueued_at`; `list()` order is `(enqueued_at, row,
     branch)` (git8 assertions, reused).
  2. Each record carries the `pass_id` of the snapshot that first processed
     it; records enqueued after a snapshot do not appear in it.
  3. A re-created/re-READY'd record keeps its earliest `enqueued_at` but
     gets a fresh `enqueue_seq` — so a drop-to-back (git43 shape) is visible
     instead of silently correct-looking.
- **Then wire:** stamp at `superleader/landing_queue.py:371`, carry-forward
  where records are re-created, snapshot id at
  `superleader/landing_process.py:983`.
- **Wave audit (leader check, no new tool):** after each landing wave,
  compare hub order, `main` first-parent order, and enqueue order for the
  same seats; report the READY-order tau with its n. A fails (red) if a
  wave's land order inverts enqueue order for a record with no re-enqueue
  event. Target next two waves: every discordant pair explained by a
  re-enqueue or a sweep boundary, with the READY n stated.

## Honest negatives

- READY/enqueue times for 16 of the 18 rows are not in this clone and not
  in this brief; only git2 (05:08:43Z) and git43 final (05:19:00Z) are
  stated. The headline FIFO question therefore has an n=2 direct test
  (E5) — labelled weak wherever used. No READY time was inferred from a
  commit time: on squash lands the main commit time is the lander's, and
  both known cases put it 360-908 s *after* final READY.
- Per-row hub LANDED times are brief-stated for 12 of 18 rows. Positions
  1, 2, 7, 8, 9, 17 are main-order positions only; their hub times are
  bounded by the window, never assigned. The 66/66 hub-vs-main result is
  conditional on the 12 stated rows.
- Hub/READY/SEEN clock dates are assigned 2026-12-11 from the row ids and
  brief context (t_261211...); git times are measured absolute instants,
  so the wave's git date is 2026-12-11 regardless. One carrier
  (`tests/test_wave18_proof_sample_1210.py`, git42) dates the wave
  2026-12-10; that assignment contradicts the measured git block and no
  rank statistic here depends on it.
- Row-creation is decoded from the row id prefix; it is the filing second,
  not a board field read back here. Cohort cuts (>60 s gaps) are this
  study's grouping; the fill23-cohort reversal (tau -0.733, n=6) refutes
  creation-FIFO as a general rule, not a claim that creation anti-predicts.
- The 18-commit block is identified with the hub wave by count + seat set
  + proximity (E1), not by a shared clock; every hub-vs-git lag inherits
  that identification.

## Check

- Brief CHECK (must be >= 5):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain18-order-recompute-1210.md`
- Freshness (must exit 0, no STALE line):
  `python3 tools/study_freshness_check.py studies/drain18-order-recompute-1210.md`
- Full suite (this row changes no code):
  `python3 -m pytest -q`
- Only this file in the commit: `git status --short` before commit shows
  this studies file added (a pre-existing harness `opencode.json` edit in
  the worktree is not this row's change and is never staged).

## FILES

studies/drain18-order-recompute-1210.md (new)
