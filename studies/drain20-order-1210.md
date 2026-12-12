# Drain-20 land order vs READY order: land order is git/main order (66/66 on the known hub subset), seat's +0.505 is a cohort artifact, creation-FIFO is refuted overall, and decisive-READY FIFO is tested on n=2 only

Slug: `drain20-order-1210` · Date: 2026-12-12 · Seat: git34 · Row: t_2612120045443406d3

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/drain20-order-1210.md (new; this file)

Evidence freeze: hub/board times are brief- and carrier-supplied for the wave window
2026-12-11T05:18:17Z-05:19:31Z (20 lands, checker END freeze 2026-12-11T05:20:11Z);
git measurements are this clone's `--all` refs at HEAD `bdd9f42ca9941f019d472c7411a7e6e1229017ff`
(committer 2026-12-12T00:52:59Z), replayed 2026-12-12. Hub and git clocks are never
subtracted per row except where both endpoints are stated for that row.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Drain-20 (05:18Z, 2026-12-11) land order vs READY order for the 20:
  compute the rank correlation, test FIFO, and rank ordering rules for a leader
  (first = do first). Deliverable: this one new study file — evidence table
  (row ids + timestamps / artifact + at-time), >=5 dated sources, ranked
  conclusion. No code. Scope excludes wave composition (sibling study
  `drain20-composition-1210`), per-seat journeys, and proof auditing, which
  siblings own in the same fill27 allocation.
- **BEST:** Reuse-after-audit. The direct predecessors settled the method and
  the warning signs: `tests/test_drain18_order_1210.py` (git32, the wave-18
  twin of this study: hub-vs-main 66/66, seat tau -0.046, creation tau +0.333
  overall but -0.733 inside one cohort, decisive-READY n=2) and
  `tests/test_drain20_composition_1210.py` (this seat, fill15: the 20-row
  E1 table, git span 441 s, hub span 74 s, 12 known hub lands monotonic in
  git order). This study adds only the drain-20 order computation: seat,
  row-creation, hub, READY and SEEN rank statistics, each with its n, plus
  the cohort decomposition that the wave-18 study showed can flip a sign.
- **DATA:** Measured 2026-12-12 in this clone at HEAD `bdd9f42`:
  `git log --all --format='%cI%x1f%h%x1f%s'` gives the 20 evid commits at
  2026-12-11T05:08:48Z-05:16:09Z (441 s span, gaps 38,64,49,19,18,26,15,4,5,25,
  61,27,18,8,10,8,25,16,5; median 18 s). Rank correlations recomputed this run
  (190 pairs at n=20): seat tau +0.505 (143 concordant / 47 discordant),
  rho +0.675; row-creation (decoded from the row-id prefix) tau -0.232
  (73 / 117), rho -0.326. Hub subset (12 brief-stated LANDED times):
  66/66 concordant with git order, tau +1.000. Decisive READY usable at face
  value: git11 and git26 only (1/1 pair); including git18's superseded
  round-1 READY makes n=3, 2/1. SEEN points: n=4, 4/2. Hub instants are
  labelled brief-supplied throughout (`.superleader/` is gitignored; board
  notes are not in this clone). Stand-down check first: this slug was absent
  from `studies/` before this write (`ls studies/*drain*` = no match,
  2026-12-12), so no same file landed first from another row.
- **PLAN:** (1) stand-down check; (2) replay the 20 commits and re-measure
  gaps/span independently of the fill15 carrier; (3) compute Kendall tau /
  Spearman rho for seat and row-creation against land position, plus hub,
  READY and SEEN subsets, each labelled with n; (4) decompose seat and
  creation by filing cohort (SL-03:52, fill24-02:22, fill23-02:46, fill1)
  before quoting any overall figure; (5) score leader ordering rules on
  stated criteria, name the winner and its first builder step; (6) run the
  brief CHECK and the freshness tool, have the checker sub-agent run the
  full suite, then commit only this file.
- **DONE-10/10:** file exists non-empty; stand-down checked first; brief
  CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain20-order-1210.md`
  >= 5; `python3 tools/study_freshness_check.py studies/drain20-order-1210.md`
  exits 0 with no STALE line; evidence tables carry row ids + timestamps with
  git and hub clocks separate; >=5 in-threshold dated sources under
  `## Sources`; ranked conclusion with first = do first; full suite green;
  `git status` shows only this one studies file added (the pre-existing
  harness `opencode.json` edit is present before any edit here, excluded,
  never staged).

## Question

(a) In the 20-land wave hub-noted 2026-12-11T05:18:17Z-05:19:31Z, does land
order follow READY/enqueue order (FIFO), seat number, row-creation time, or
SEEN time? (b) Which of these can a leader compute before the next wave, with
what n, and what should the leader predict — or refuse to predict?

## Prior work read first (this clone, this run)

1. `tests/test_drain18_order_1210.py` (git32, fill17) — the direct twin:
   wave-18 (2026-12-11T05:27:27Z-05:28:19Z) land order vs READY order.
   Hub-vs-main 66/66, seat tau -0.046, creation +0.333 overall but -0.733
   inside the fill23 cohort, decisive-READY 1/1 at n=2, SEEN subset refuted.
   Method, cohort warning and winner (stamp `enqueued_at`) reused; this
   study is the drain-20 replay and must not import wave-18 numbers.
2. `tests/test_drain20_composition_1210.py` (git34, fill15) — this wave's
   composition carrier: E1 git table (20 commits, 441 s, median gap 18 s),
   E2 hub lands (12 known, monotonic, 0 inversions), E3 READY-age mix
   (fresh median 970 s; legacy git18 7710 s, git40 <=11568 s bound), E4
   checker 13+7 vs subject-tag 14+6. Re-measured this run; not re-argued.
3. `tests/test_own_ready_to_land_wait_1210.py` (git18) — decisive-READY
   caveat for git18: 2026-12-11T03:10:21Z names round-1 sha `371bf7a96b58`,
   which drew a FIX and never landed; the round-2 decisive READY is
   unmeasured, so 7710 s is an upper bound, not a pure lander wait.
4. `studies/wave-landing-order-1210.md` (git5, 2026-12-11) — two 5-row
   batches: 0/10 inversions vs main order for the SEEN batch, seat and
   row-creation predicting nothing, batch/pass label beating age.
5. `studies/lander-wave-batching-1210.md` (git2, 2026-12-11) — two-clocks
   discipline: hub LANDED-note times are not land times; committer-time
   clusters with a 120 s break. The drain-20 git gaps (max 64 s) form one
   cluster under any break in [65, 120] s.
6. `studies/git8-lander-queue-fairness-1210.md` (git8, 2026-12-10) — the
   mechanism: positional FIFO append, `pop(0)` dequeue, one snapshot
   iterated in stored order, no enqueue clock recorded. Its winner (stamp
   `enqueued_at`) is inherited, not re-argued.
7. This row's brief (fill27, git34 allocation, 2026-12-12): drain-20 at
   05:18Z on 2026-12-11, 20 lands; per-row LANDED times and READY/SEEN
   points come from the sibling allocations and carriers above, all dated
   2026-12-11. No per-row READY ledger for drain-20 exists in this clone.

Gap, stated once: the queue mechanism says land order = enqueue order, but
READY/enqueue times are recorded nowhere in the clone, so a full n=20 READY
correlation cannot be computed from evidence here. This study computes
everything that can be computed and marks each subset with its n.

## Method basis (proven math, flagged; bare years, not counted as dated sources)

- **Kendall tau (1938), inversion counting:** concordant vs discordant pairs
  out of n*(n-1)/2; tau = (concordant - discordant) / total; +1 identical,
  0 uncorrelated, -1 reverse. n=20 gives 190 pairs. Normal-approximation
  z uses Var = 2(2n+5) / (9n(n-1)); no ties occur (all seats and all
  row-creation seconds in the wave are distinct).
- **Spearman rho (1904):** Pearson correlation of the ranks, reported as a
  second statistic so no conclusion rests on one coefficient.
- **Conservation law (flagged, via git8):** one sequential work-conserving
  lander has the same mean wait under any order — order decides *who* waits,
  never mean speed. An ordering rule here is about predictability, not speed.

Replay (all git-side numbers below come from this command, run this run):

```
git log --all --format='%cI%x1f%h%x1f%s'   # HEAD bdd9f42ca9941f019d472c7411a7e6e1229017ff
```

Row-creation time is decoded from the row-id prefix `t_YYMMDDHHMMSS...`
(e.g. `t_261211035253c89a83` -> 2026-12-11T03:52:53Z). Seat is parsed from
`burst agent gitN` in the commit subject. Git times below are converted to
UTC (the log carries -05:00 offsets). Land position is git committer order;
E2 shows hub order agrees on every checkable row.

## Evidence

### E1. The wave: land position (git order), seat, row id (creation), git time, hub LANDED, READY/SEEN

All hub times 2026-12-11 (brief/carrier-supplied); all git times measured
this run. "unknown" means not stated for that row in any source read —
never estimated.

| Pos | Seat | Row id (creation UTC) | Commit, git UTC | Hub LANDED (brief) | READY/SEEN evidence (hub) |
|---|---|---|---|---|---|
| 1 | git2 | t_261211035253c89a83 (03:52:53Z) | `bdc8aaa` 05:08:48Z | unknown | unknown |
| 2 | git3 | t_261211035259e486b1 (03:52:59Z) | `1cc8fec` 05:09:26Z | unknown | unknown |
| 3 | git11 | t_261211022153551b3e (02:21:53Z) | `5a93973` 05:10:30Z | 05:18:23Z, evid `5a939735048a` | SEEN+READY 05:01:14Z -> wait 1029 s |
| 4 | git5 | t_2612110353085ee4a4 (03:53:08Z) | `9e49047` 05:11:19Z | unknown | unknown |
| 5 | git19 | t_2612110222040ea70c (02:22:04Z) | `4d1942a` 05:11:38Z | 05:18:30Z, evid `4d1942ad2958` | SEEN 05:01:45Z -> wait <=1005 s (bound) |
| 6 | git4 | t_261211035303b5c7b1 (03:53:03Z) | `ac7be07` 05:11:56Z | unknown | unknown |
| 7 | git40 | t_26121102461529660e (02:46:15Z) | `d226d85` 05:12:22Z | 05:18:36Z, evid `d226d8555eb5` | SEEN 02:05:48Z -> wait <=11568 s (bound) |
| 8 | git17 | t_26121102220086f3cb (02:22:00Z) | `263c8a5` 05:12:37Z | 05:18:39Z, evid `263c8a5e2728` | SEEN 05:03:04Z -> wait <=935 s (bound) |
| 9 | git37 | t_2612110352497fcbbe (03:52:49Z) | `aae4942` 05:12:41Z | unknown | unknown |
| 10 | git1 | t_2612110352510d06ef (03:52:51Z) | `fdbd66d` 05:12:46Z | unknown | unknown |
| 11 | git18 | t_261211022202ae12b8 (02:22:02Z) | `fbf731b` 05:13:11Z | 05:18:51Z, evid `fbf731b4308d` | READY 03:10:21Z names superseded round-1 sha `371bf7a96b58`; decisive READY unknown, wait <=7710 s (bound) |
| 12 | git48 | t_26121103400957c00a (03:40:09Z) | `81a163d` 05:14:12Z | 05:18:56Z | unknown |
| 13 | git35 | t_261211024607e80793 (02:46:07Z) | `668e705` 05:14:39Z | 05:19:02Z, evid `668e705d37ae` | FIX->READY flip in 05:01:45Z-05:06:33Z window -> wait 749-1037 s (bounded) |
| 14 | git12 | t_26121102215599551b (02:21:55Z) | `3101a4c` 05:14:57Z | 05:19:06Z, evid `3101a4c19992` | READY unknown; FIX 03:52:27Z -> wait <5199 s (bound) |
| 15 | git34 | t_2612110246055ee73a (02:46:05Z) | `a3b76e8` 05:15:05Z | unknown | unknown |
| 16 | git36 | t_261211024609a62807 (02:46:09Z) | `1bf7c05` 05:15:15Z | 05:19:15Z, evid `1bf7c051e997` | unknown |
| 17 | git49 | t_261211024626ce0497 (02:46:26Z) | `bc7d40f` 05:15:23Z | unknown | unknown |
| 18 | git38 | t_261211024613246f33 (02:46:13Z) | `a32a318` 05:15:48Z | 05:19:25Z, evid `a32a3180c5d7` | unknown |
| 19 | git26 | t_2612110222099a352f (02:22:09Z) | `a624103` 05:16:04Z | 05:19:29Z, evid `a624103bb085` | READY r3 05:05:15Z -> wait 854 s |
| 20 | git50 | t_261211022225797996 (02:22:25Z) | `b45d214` 05:16:09Z | 05:19:31Z, evid `b45d214a8b96` (last of wave) | unknown |

Git span 441 s (05:08:48Z-05:16:09Z, 2026-12-11), median gap 18 s, max gap
64 s. Hub span 74 s (05:18:17Z-05:19:31Z), 16.22 lands/min hub-side vs
2.72 lands/min git-side: the hub span measures a compressed post-land note
sweep, never seat work rate (fill15 carrier E2). Endpoint lags under the
stated correspondence assumption: first git->first hub +569 s, last
git->last hub +202 s. Per-row git->hub lags on the 12 stated rows fall
monotonically 473 s (git11, pos 3) -> 202 s (git50, pos 20) in land order —
the sweep posted notes in land order faster than the lands arrived, the
same two-clocks shape as wave-18.

### E2. Rank correlations against land position (each computed this run; n stated per row)

| Variable | n | Pairs | Concordant / Discordant | Kendall tau | Spearman rho | Reading |
|---|---|---|---|---|---|---|
| Seat number | 20 | 190 | 143 / 47 | +0.505 | +0.675 | positive overall (z approx +3.11) — see E3 cohort artifact |
| Row-creation (row id) | 20 | 190 | 73 / 117 | -0.232 | -0.326 | negative overall (z approx -1.43) — see E3 |
| Hub LANDED time vs git position (brief-stated rows only) | 12 | 66 | 66 / 0 | +1.000 | +1.000 | hub notes preserve land order exactly |
| Decisive final READY, usable pair only (git11 pos 3, git26 pos 19) | 2 | 1 | 1 / 0 | +1.000 | — | consistent, not significant |
| Decisive READY incl. git18's superseded round-1 time (pos 11) | 3 | 3 | 2 / 1 | +0.333 | — | the extra pair is a superseded clock; do not quote it as a wait |
| SEEN point times (git11, git19, git40, git17 in land order) | 4 | 6 | 4 / 2 | +0.333 | — | legacy git40 SEEN 02:05:48Z breaks FIFO-by-SEEN |

### E3. Cohort decomposition (the overall signs do not survive it)

Filing cohorts by row-creation minute cluster and mean land position:

| Cohort | Seats (land order) | Creations | Mean position | Seat tau inside | Creation tau inside |
|---|---|---|---|---|---|
| SL 03:52-03:53Z | git2, git3, git5, git4, git37, git1 | 03:52:49Z-03:53:08Z | 5.33 (pos 1,2,4,6,9,10) | +0.200 (9/6, 15 pairs) | -0.200 (6/9) |
| fill24 02:22Z | git11, git19, git17, git18, git12, git26, git50 | 02:21:53Z-02:22:25Z | 11.43 (pos 3,5,8,11,14,19,20) | +0.524 (16/5, 21 pairs) | +0.524 (16/5) |
| fill23 02:46Z | git40, git35, git34, git36, git49, git38 | 02:46:05Z-02:46:26Z | 14.33 (pos 7,13,15,16,17,18) | +0.200 (9/6, 15 pairs) | +0.200 (9/6) |
| fill1 | git48 | 03:40:09Z | 12.0 (pos 12) | — (n=1) | — (n=1) |

Inside the five SL seats 1-5 alone (land order git2, git3, git5, git4, git1),
seat tau is exactly 0.000 (5 concordant / 5 discordant). The overall seat
+0.505 is therefore a between-cohort effect: the late-filed (03:52Z) SL
cohort landed first (mean pos 5.33) and the high-numbered fill23 seats
landed last (mean pos 14.33). Wave-18 showed the mirror image (seat tau
-0.046 overall, creation +0.333 overall / -0.733 inside fill23): two
adjacent waves give opposite overall seat signs, which is what a variable
with no within-wave mechanism does when cohort mix changes. Creation's
overall -0.232 is the same artifact with the sign flipped: the
latest-created cohort (SL 03:52Z) landed earliest, dragging older cohorts
(fill24 02:22Z) to the back half on average while creation-FIFO holds
*inside* fill24 (+0.524) and fill23 (+0.200) weakly and fails inside SL
(-0.200). No cohort-internal creation tau is significant at these n
(5-21 pairs); they are reported so the overall figure is never quoted
without its decomposition.

### E4. The READY/FIFO evidence, row by row (stated times only)

| Seat | READY / SEEN point (hub, 2026-12-11) | Land pos | Hub LANDED | Wait to hub land |
|---|---|---|---|---|
| git11 | SEEN+READY 05:01:14Z | 3 | 05:18:23Z | 1029 s (point) |
| git26 | READY r3 05:05:15Z | 19 | 05:19:29Z | 854 s (point) |
| git18 | READY 03:10:21Z (round-1, superseded) | 11 | 05:18:51Z | <=7710 s (bound only) |
| git19 | SEEN 05:01:45Z | 5 | 05:18:30Z | <=1005 s (bound) |
| git17 | SEEN 05:03:04Z | 8 | 05:18:39Z | <=935 s (bound) |
| git40 | SEEN 02:05:48Z | 7 | 05:18:36Z | <=11568 s (bound) |
| git35 | flip window 05:01:45Z-05:06:33Z | 13 | 05:19:02Z | 749-1037 s (bounded) |

The one usable decisive-READY pair (git11 05:01:14Z pos 3, git26 05:05:15Z
pos 19) is concordant with land order — but a single pair is concordant
with probability 1/2 under no order at all, so this is
mechanism-consistency, not a measured correlation. The SEEN subset points
both ways at once: the fresh trio (git11, git19, git17) is 3/3 concordant,
but legacy git40 (SEEN 02:05:48Z, the earliest SEEN in the subset) lands
pos 7 behind both fresh rows it precedes on the SEEN clock. SEEN is not
enqueue: the queue only ever sees a row at READY, and git40's READY time is
not stated. READY times for the other 13 rows are not in any source read
here — labelled unknown in E1, never inferred from commit times (on squash
lands the commit time is the lander's and both known decisive cases put it
minutes after READY: git11 +556 s READY->git-commit, git26 +649 s).

## Sources

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief t_2612120045443406d3, fill27 git34 allocation (drain-20 05:18Z, 20 lands) | 2026-12-12 | row brief (board-side, not stored in clone) | tool, within 60d |
| 2 | This repo: git `--all` history replayed this run (HEAD `bdd9f42`, 20 evid commits, gaps re-measured) | 2026-12-12 | `git log --all --format='%cI%x1f%h%x1f%s'` (local) | tool, within 60d |
| 3 | Drain-20 composition carrier (git34 fill15): E1 git table, E2 hub monotonicity, E3 waits, E4 checker 13+7 | 2026-12-11 | tests/test_drain20_composition_1210.py (local) | data, within 60d |
| 4 | Wave-18 land order vs READY order (git32 fill17): twin method, cohort-artifact warning, winner | 2026-12-11 | tests/test_drain18_order_1210.py (local) | method, within 2y |
| 5 | Own READY-to-land wait (git18): decisive points, bounds, git18 superseded-READY caveat, note lags | 2026-12-11 | tests/test_own_ready_to_land_wait_1210.py (local) | data, within 60d |
| 6 | Landing order inside batches (git5): main-order inversions, seat/creation nulls | 2026-12-11 | studies/wave-landing-order-1210.md (local) | method, within 2y |
| 7 | Lander wave batching (git2): two-clocks discipline, committer-cluster replay | 2026-12-11 | studies/lander-wave-batching-1210.md (local) | method, within 2y |
| 8 | Lander queue fairness (git8): FIFO append/pop(0), no enqueue clock, stamp winner | 2026-12-10 | studies/git8-lander-queue-fairness-1210.md (local) | method, within 2y |

In-threshold dated sources: 8 (tool 2, data 2, method 4). Proven math
(flagged in Method basis, bare years, not counted): Kendall tau 1938,
Spearman rho 1904, Little's law 1961.

## Findings

1. **Land order is git order, exactly, on every row where both clocks are
   stated.** The 12 brief-stated hub LANDED times rise strictly with git
   position (positions 3,5,7,8,11,12,13,14,16,18,19,20): 66/66 concordant,
   tau +1.000. The 8 unstated rows (positions 1,2,4,6,9,10,15,17) are
   bounded by the hub window 05:18:17Z-05:19:31Z (2026-12-11) and their git
   times sit in the same order — their per-row hub times are not invented
   here. A leader can read land order off git after the wave; the hub sweep
   preserves it.
2. **Seat's overall +0.505 is a cohort artifact and must not be used as a
   predictor.** Between cohorts it is real arithmetic (SL seats 1-5 filed
   03:52Z and landed at mean pos 5.33; fill23 seats 34-49 filed 02:46Z and
   landed at mean pos 14.33), but inside the SL 1-5 seats seat tau is
   0.000 (5/5), inside fill23 +0.200, inside the SL-03:52 cohort +0.200 —
   and wave-18, one wave later, gave seat tau -0.046. A rule "higher seat
   lands later" fitted on drain-20 would have misordered 47 of 190 pairs
   here and roughly half the pairs in wave-18. Refuse it.
3. **Creation-FIFO is refuted overall (-0.232) and only weakly positive
   inside two cohorts.** The latest-filed cohort (SL, 03:52:49Z-03:53:08Z)
   landed first, ahead of the 02:22Z fill24 rows — the opposite of
   older-row-first. Inside fill24 creation tau is +0.524 (16/5) and inside
   fill23 +0.200 (9/6), both at n=6-7 where neither is significant, and
   inside SL it is -0.200. Claim: creation order is not land order; the
   queue only sees rows at READY/enqueue, and a FIX->re-READY re-enqueues
   to the back regardless of filing time.
4. **FIFO-by-decisive-READY survives its only direct test and nothing more.**
   git11 (READY 05:01:14Z, pos 3) before git26 (READY r3 05:05:15Z, pos 19):
   1/1 concordant, which is also the base rate under no order. Including
   git18's 03:10:21Z round-1 READY (pos 11) makes 2/1, but that clock names
   a superseded commit that drew a FIX; the decisive round-2 READY is
   unmeasured (Finding in carrier 5). Honest verdict: consistent with the
   queue mechanism (append on enqueue, snapshot in stored order), untested
   at wave scale — n=2, labelled weak wherever used.
5. **FIFO-by-SEEN fails as stated and passes only after deleting its
   counterexample.** All four SEEN points: 4/6 concordant (tau +0.333),
   because git40's SEEN (02:05:48Z, earliest in the subset) lands behind
   git11 and git19. Deleting git40 post hoc leaves a 3/3 fresh trio — that
   is subset selection, not evidence. SEEN precedes READY by an unmeasured
   gap; order on the SEEN clock is not order on the enqueue clock.
6. **Hub times are a compressed sweep, not land spacing.** Git span 441 s
   vs hub span 74 s; per-row git->hub lags fall monotonically 473 s -> 202 s
   across the 12 stated rows. Reading hub spacing (a 7 s gap between git11
   and git19's notes) as land spacing manufactures a lander acceleration
   that is only the note queue draining. Waves are measured on the git
   clock; hub times are order evidence only where stated per row.
7. **What a leader can predict next wave:** (i) land order = enqueue order =
   git order, auditable after the wave against git; (ii) a FIX->re-READY
   row drops toward the back of its wave, never jumps it; (iii) seat,
   SEEN, and row-creation predict nothing general — drain-20's +0.505 seat
   tau and wave-18's -0.046 must both be refused as tie-breaks; (iv) READY
   order itself cannot be read today — no clock records it — which is the
   one gap worth a builder row.

## Ranked recipe

Criteria (each scored 1-5, 5 best), stated before scoring: **C1
predictability** (does it forecast within-wave order) · **C2 verdict safety**
(5 = order-only, never gates a land) · **C3 build cost** (5 = smallest diff,
reuse) · **C4 testability** (red-green in the suite / measurable next wave) ·
**C5 dated evidence** above.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **A. Stamp `enqueued_at` + pass/snapshot id on landing queue records (git8 winner, reused), and audit each wave: hub order vs git order vs enqueue order, inversions reported per wave with n** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | B. Interim leader rule only: predict land order = git/enqueue order; expect FIX->READY demotion to the back; never rank by seat, SEEN, or row-creation | 4 | 5 | 5 | 3 | 4 | 21 |
| 3 | C. Checker publishes the per-row hub table each wave (READY/SEEN + LANDED per row, n/n complete) so order studies are re-measurable 20/20 | 3 | 5 | 4 | 5 | 3 | 20 |
| 4 | D. Predict land order by seat number (the +0.505) | 2 | 4 | 5 | 3 | 2 | 16 |
| 5 | E. Predict land order by row-creation FIFO (older row first) | 1 | 5 | 5 | 3 | 1 | 15 |

Why the losers lose:

- **B** is right as far as it goes (Findings 1, 4, 7) and applies today at
  zero build cost, but without an enqueue clock it cannot separate a genuine
  FIFO violation from a re-enqueue next wave — it predicts the shape, not
  the anomalies. Interim rule until A lands, not the destination.
- **C** removes the n=2/n=4 evidence ceiling (Finding 4/5) and is worth
  doing alongside A, but a published table still records hub-note times on
  the sweep clock (Finding 6); it makes order *measurable*, it does not
  make order *predictable* before the wave. hence below A.
- **D** is refuted twice over: seat tau 0.000 inside SL seats 1-5 and
  +0.200 inside fill23 (Finding 2), and the opposite sign (-0.046) in
  wave-18. The overall +0.505 is the most tempting number in E2 precisely
  because it is the only large statistic a leader can compute without board
  notes — it must be named and rejected explicitly.
- **E** is refuted overall (tau -0.232, Finding 3): the 03:52Z SL cohort
  landed positions 1,2,4,6,9,10 ahead of rows filed 90 minutes earlier.
  Inside-cohort positives (+0.524 fill24, +0.200 fill23) are n=6-7 noise
  until an enqueue clock says otherwise.

**Winner: A, with B as the interim leader rule until it lands.** A is git8's
winner reused, not a new invention: one `enqueued_at` stamp per queue record
plus a pass/snapshot sequence number. Expected effect: the next wave's
READY-order correlation becomes computable from the queue file alone (n=20,
not n=2), a FIX->re-READY demotion shows as a fresh enqueue sequence instead
of an unexplained position, and the hub-vs-git audit in E2 becomes a
one-command check. B applies today: judge next wave by git/enqueue order,
treat a FIXed row's back-of-wave position as expected, and refuse seat,
SEEN and creation rankings however large their in-wave tau looks.

### Winner catch spec (first executable step for the follow-up builder row)

- **File (red first):** `tests/test_landing_queue_order.py` (the file git8's
  spec already names). Red assertions on current wiring, then green:
  1. `enqueue` stamps `enqueued_at`; `list()` order is `(enqueued_at, row,
     branch)` (git8 assertions, reused).
  2. Each record carries the `pass_id` of the snapshot that first processed
     it; records enqueued after a snapshot do not appear in it.
  3. A re-created/re-READY'd record keeps its earliest `enqueued_at` but
     gets a fresh `enqueue_seq` — so a drop-to-back is visible instead of
     silently correct-looking.
- **Then wire:** stamp at `superleader/landing_queue.py:371`, carry-forward
  where records are re-created, snapshot id at
  `superleader/landing_process.py:983`.
- **Wave audit (leader check, no new tool):** after each landing wave,
  compare hub order, git order, and enqueue order for the same seats;
  report the READY-order tau with its n. A fails (red) if a wave's land
  order inverts enqueue order for a record with no re-enqueue event. Target
  next two waves: every discordant pair explained by a re-enqueue or a
  sweep boundary, with the READY n stated — never a tau quoted without its n.

## Honest negatives

- READY/enqueue times for 13 of the 20 rows are not in this clone and not in
  any source read here; only git11 (05:01:14Z) and git26 (05:05:15Z) are
  usable decisive points. The headline FIFO question therefore has an n=2
  direct test (E4) — labelled weak wherever used. No READY time was inferred
  from a commit time: on squash lands the commit time is the lander's, and
  both known cases put it 556-649 s *after* decisive READY.
- Per-row hub LANDED times are stated for 12 of 20 rows. Positions
  1,2,4,6,9,10,15,17 are git-order positions only; their hub times are
  bounded by the window 2026-12-11T05:18:17Z-05:19:31Z, never assigned. The
  66/66 hub-vs-git result is conditional on the 12 stated rows.
- git18's READY 2026-12-11T03:10:21Z names superseded round-1 sha
  `371bf7a96b58`; including it as a decisive clock (E2 row 5) is shown only
  to be refused. Its <=7710 s span crosses whole later landing clusters and
  is a FIX-hold span, not a lander wait.
- Row-creation is decoded from the row-id prefix; it is the filing second,
  not a board field read back here. Cohort boundaries (SL 03:52Z, fill24
  02:22Z, fill23 02:46Z) are the filing-minute clusters visible in E1.
- The seat-tau cohort decomposition (E3) is one wave. It refutes seat as a
  general predictor (opposite overall signs in drain-20 and wave-18); it
  does not claim seat anti-predicts inside any cohort.
- Dates for hub/READY/SEEN clock times are assigned 2026-12-11 from the row
  ids and brief context (t_261211...); git times are measured. If the
  assigned date were wrong, E4 intervals shift by a day uniformly and no
  rank statistic changes.

## Check

- Brief CHECK (must be >= 5): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain20-order-1210.md` -> output recorded in the row READY note and commit message.
- Freshness (must exit 0, no STALE line):
  `python3 tools/study_freshness_check.py studies/drain20-order-1210.md`
- Full suite (whole suite):
  `python3 -m pytest -q` (run via the checker sub-agent; result recorded in the row READY note).
- Stand-down: slug absent from `studies/` before this write (verified 2026-12-12; `ls studies/*drain*` = no match at HEAD `bdd9f42`).
- Diff: `git status` shows only this studies file added (pre-existing harness `opencode.json` edit present before any edit here, excluded, never staged).

## FILES

studies/drain20-order-1210.md (new)
