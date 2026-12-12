# Drain18-order-recompute's own landing, recomputed: git position 13/25, hub==main again (136/136), the lag slope flips sign — so order is the evidence and spacing never is

Slug: `git32-drain18-landing-1212` · Date: 2026-12-12 · Seat: git32 · Row: t_26121201331887afee

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/git32-drain18-landing-1212.md (new; this file)

Evidence freeze: hub times are brief-supplied for the wave window
2026-12-12T01:26:49Z-01:27:42Z (25 flips, 53 s; this row's predecessor at
01:27:14Z); git measurements are this clone's `main` at HEAD `73d19559f212`
(committer 2026-12-12T01:52:47Z, 892 first-parent commits), replayed this run
at freeze 2026-12-12T01:56:57Z. Leader context carried from the brief only —
cycle119 census, the 01:32:52Z probe with OPEN=0 per the seventeen zeroed
seats, 26 READY rows awaiting lander verdicts — enters no statistic below.
Stand-down check this run: this slug was absent from `studies/` (0 hits); no
same file landed first.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Fill17 git32 allocation: the drain18-order-recompute row
  t_261212004541282886 landed 2026-12-12T01:27:14Z in the 25-flip wave —
  its chain (E5) plus the order-recompute evidence standards its own landing
  now tests (E1-E4). Deliverable: this one new study file — evidence table
  (row ids + timestamps), >=5 dated sources, ranked conclusion
  (first = do first). No code changes.
- **BEST:** Recompute, do not copy. The predecessor study's standards are
  applied to its own landing on a later HEAD, not transcribed: the 25-commit
  git block is identified and measured here (count + seat set + tight
  git->hub lag cluster), hub==main is re-tested on the 17 brief-stated hub
  times, and three new comparisons are added against the predecessor wave —
  lag-slope sign flip, seat-tau sign flip, and cohort splits at n=25.
- **DATA:** Measured 2026-12-12 in this clone at `main` HEAD `73d19559f212`.
  The wave's git block is 25 consecutive first-parent commits
  (`16ffac01603f`..`6987594614b6`), 2026-12-12T01:24:19Z-01:25:02Z (43 s;
  internal gaps 1-3 s; 1880 s before, 861 s after), author == committer on
  all 25. Git32's commit `6ba8b74e1a29` is position 13/25 at 01:24:39Z;
  hub lag on the 17 stated rows is 154-160 s (median 157 s), rising —
  the predecessor wave's lag fell 317 s -> 189 s. Hub vs main on those 17:
  136/136 concordant. Seat tau vs main position +0.287 (n=25; predecessor
  wave -0.046, n=18); creation tau +0.047 overall (n=25), +0.086 in the
  00:45Z cohort (n=15) and +0.500 in the 00:48Z cohort (n=9). READY/SEEN
  times for this wave: none stated anywhere — READY n=0, not n=2.
- **PLAN:** (1) stand-down check (slug absent); (2) replay the 25-commit
  block from `git log --first-parent main` and identify it with the hub wave
  by count + seat set + lag tightness; (3) compute Kendall tau / Spearman
  rho for hub-vs-main, seat, and row-creation (overall and per filing
  cohort) against land position, each labelled with its n and clock;
  (4) score >=4 leader rules, name the winner and its first builder step;
  (5) run the brief CHECK, the freshness tool, and the full suite via the
  checker sub-agent, then commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-drain18-landing-1212.md`
  >= 5; `python3 tools/study_freshness_check.py studies/git32-drain18-landing-1212.md`
  exits 0 with no STALE line; evidence table carries row ids + timestamps;
  >=5 in-threshold dated sources under `## Sources`; ranked conclusion with
  first = do first; full suite green; only this file changed in the commit.

## Question

(a) What is the verifiable chain for row t_261212004541282886 — filed,
measured, git-landed, hub-landed — and which links are unstated? (b) Which
order-recompute standards survive a second wave: hub==main, seat, creation
per cohort, lag slope, READY — each with what n, on which clock?

## Prior work read first (this clone, this run)

1. `studies/drain18-order-recompute-1210.md` (git32, 2026-12-12) — the
   predecessor this study audits: hub==main 66/66 (n=12 stated), seat tau
   -0.046 (n=18), creation +0.333 overall but -0.733 in its largest cohort,
   READY n=2, hub sweep compressed (52 s vs git 186 s, lag falling).
   Every number below was recomputed from git this run on HEAD
   `73d19559f212`; predecessor numbers are quoted only as the comparison.
2. `studies/drain20-order-1210.md` (git34, 2026-12-12) — sibling twin of
   the same 01:24Z block below (its own commit is position 16): seat +0.505
   named a cohort artifact there, creation-FIFO refuted, READY n=2.
3. `studies/git8-lander-queue-fairness-1210.md` (git8, 2026-12-10) — the
   mechanism and its winner (stamp `enqueued_at`): append-only queue, no
   enqueue clock. Inherited, not re-argued.
4. `studies/wave-landing-order-1210.md` (git5, 2026-12-11) — batch order:
   sweep label beats age/commits; hub order preserved inside batches.
5. `studies/fill12-cohort-rest-1210.md` (git44, 2026-12-12) — freeze-stamped
   cohort rates: the freeze must be printed beside every rate.
6. This row's brief (fill17, git32 allocation): LANDED
   2026-12-12T01:27:14Z for t_261212004541282886; wave window
   01:26:49Z-01:27:42Z, 25 flips; per-row hub times for the 17 allocated
   seats. No READY/SEEN ledger for this wave exists in this clone.

## Method basis (proven math, flagged; bare years, not counted as dated sources)

- **Kendall tau (1938), inversion counting:** concordant vs discordant
  pairs out of n*(n-1)/2; tau = (concordant - discordant) / total; +1
  identical order, 0 uncorrelated, -1 reverse. n=25 gives 300 pairs,
  n=17 gives 136. No ties occur below (all seats, creation seconds, and
  hub seconds are distinct in their samples).
- **Spearman rho (1904):** Pearson correlation of the ranks, reported as a
  second statistic so no conclusion rests on one coefficient.
- **Two clocks, kept apart throughout:** git committer instants (measured
  here, UTC) and hub LANDED notes (brief-stated). Hub order may be compared
  by rank; hub spacing and git->hub lag are sweep artefacts (Finding 4).

Replay (all numbers below come from this command family, run this run):

```
git log --first-parent main --format='%H|%cI|%s'   # HEAD 73d19559f212
```

Row-creation time is decoded from the row-id prefix `t_YYMMDDHHMMSS...`
in the commit subject (e.g. `t_261212004541282886` -> 2026-12-12T00:45:41Z).
Seat is parsed from `burst agent gitN` in the subject. Cluster rule: the
25 evidence commits are consecutive on first-parent `main` with internal
gaps 1-3 s, an 1880 s gap before the block and an 861 s gap after it, so
any break in [3, 861] s gives the same wave.

## Evidence

### E1. Identifying the git block with the hub 01:27 wave (four independent checks)

| Check | Git side (this clone, this run) | Hub/brief side |
|---|---|---|
| Count | exactly 25 consecutive lands, 2026-12-12T01:24:19Z-01:25:02Z, then 861 s with no land | 25 flips, 2026-12-12T01:26:49Z-01:27:42Z |
| Seat set | {6,11,13,16,17,18,19,20,21,31,32,33,34,35,36,37,39,40,42,43,44,45,46,47,48} (parsed from subjects) | the 17 allocated seats are a subset; the other 8 (git11,17,18,19,33,36,40,45) are unstated per row |
| Proximity | block ends 01:25:02Z | hub window starts 150 s after the git block starts, 160 s after it ends |
| Lag tightness | git->hub lags on the 17 stated rows: 154-160 s, median 157 s | a wrong block would scatter these lags over minutes; a 6 s spread identifies the block |

Spans differ — git 43 s vs hub 53 s — but both are sweep-shaped: hub notes
were posted after the lands at roughly land spacing, never one per land.
No per-row hub time is computed anywhere except where the brief states it
(E2); the 8 unstated rows are bounded by the window, never assigned.

### E2. The wave: land position (main order), seat, commit, row id, hub LANDED where brief-stated

| Pos | Seat | Commit (main, UTC) | Row id (creation UTC) | Hub LANDED 2026-12-12 (brief-stated) | Git->hub lag |
|---|---|---|---|---|---|
| 1 | git17 | 16ffac01603f 01:24:19Z | t_2612120048438fb181 (00:48:43Z) | not stated per row | — |
| 2 | git18 | eab287b00404 01:24:20Z | t_261212004844302b49 (00:48:44Z) | not stated per row | — |
| 3 | git33 | 299c8c6af39f 01:24:22Z | t_261212004542fdf6f1 (00:45:42Z) | not stated per row | — |
| 4 | git19 | 13c56eb89405 01:24:23Z | t_261212004517a5e9ee (00:45:17Z) | not stated per row | — |
| 5 | git11 | fee5bf2763ba 01:24:25Z | t_26121200483517abc1 (00:48:35Z) | not stated per row | — |
| 6 | git40 | 4595c56ec63c 01:24:27Z | t_26121200455130177c (00:45:51Z) | not stated per row | — |
| 7 | git45 | 44b56b0eac08 01:24:28Z | t_261212004555016386 (00:45:55Z) | not stated per row | — |
| 8 | git36 | 4eaeb16a6e01 01:24:30Z | t_261212004546ab6b18 (00:45:46Z) | not stated per row | — |
| 9 | git35 | 41db765e3c91 01:24:32Z | t_261212004846a5a99e (00:48:46Z) | 01:27:06Z | 154 s |
| 10 | git6 | 6ac1ded02c6a 01:24:34Z | t_26121121524521ea6a (2026-12-11T21:52:45Z) | 01:27:08Z | 154 s |
| 11 | git39 | fc25496fb384 01:24:36Z | t_261212004549cf078a (00:45:49Z) | 01:27:10Z | 154 s |
| 12 | git31 | 6f9253ff114b 01:24:37Z | t_261212004539ea6ef2 (00:45:39Z) | 01:27:12Z | 155 s |
| 13 | git32 | 6ba8b74e1a29 01:24:39Z | t_261212004541282886 (00:45:41Z) | 01:27:14Z | 155 s |
| 14 | git13 | 8bb554918769 01:24:41Z | t_2612120048385ea68d (00:48:38Z) | 01:27:17Z | 156 s |
| 15 | git37 | 293b3fce8e29 01:24:43Z | t_261212004848a8f008 (00:48:48Z) | 01:27:19Z | 156 s |
| 16 | git34 | 176e4e37860c 01:24:44Z | t_2612120045443406d3 (00:45:44Z) | 01:27:21Z | 157 s |
| 17 | git16 | 2551481b1607 01:24:46Z | t_261212004841fa3315 (00:48:41Z) | 01:27:23Z | 157 s |
| 18 | git47 | 9f25d892bed1 01:24:49Z | t_26121200455749ec04 (00:45:57Z) | 01:27:25Z | 156 s |
| 19 | git48 | 771202bbb101 01:24:50Z | t_261212004558c9c3ac (00:45:58Z) | 01:27:27Z | 157 s |
| 20 | git42 | e00a22b69fec 01:24:52Z | t_26121200455208fc78 (00:45:52Z) | 01:27:29Z | 157 s |
| 21 | git20 | 1cd0c6c91f87 01:24:54Z | t_261212004519d7cb35 (00:45:19Z) | 01:27:32Z | 158 s |
| 22 | git43 | 54897199bf1f 01:24:56Z | t_261212004851832a99 (00:48:51Z) | 01:27:34Z | 158 s |
| 23 | git46 | 80781df55c04 01:24:58Z | t_2612120048533b5001 (00:48:53Z) | 01:27:38Z | 160 s |
| 24 | git44 | 8e318fc6ba29 01:25:00Z | t_261212004554938d9e (00:45:54Z) | 01:27:40Z | 160 s |
| 25 | git21 | 6987594614b6 01:25:02Z | t_26121200452052bd22 (00:45:20Z) | 01:27:42Z | 160 s |

Author == committer on all 25. Git->hub lags on the 17 stated rows rise
154 s -> 160 s in land order (one 1 s dip at git47): the hub sweep posted
notes slightly slower than the lands arrived. Internal git gaps:
1,2,1,2,2,1,2,2,2,2,1,2,2,2,1,2,3,1,2,2,2,2,2,2 s (sum 43 s, median 2 s).

### E3. Rank correlations against land position (each computed this run; n stated per row)

| Variable | n | Pairs | Concordant / Discordant | Kendall tau | Spearman rho | Reading |
|---|---|---|---|---|---|---|
| Hub LANDED vs main position (brief-stated rows) | 17 | 136 | 136 / 0 | +1.000 | +1.000 | hub notes preserve land order exactly (2nd wave) |
| Seat number vs main position | 25 | 300 | 193 / 107 | +0.287 | +0.419 | positive here; -0.046 in the predecessor wave — sign flips |
| Seat number vs hub position (stated rows) | 17 | 136 | 87 / 49 | +0.279 | +0.387 | same subset, same story as above |
| Row-creation vs main position, overall | 25 | 300 | 157 / 143 | +0.047 | +0.064 | no signal overall — cohort split in E4 |
| Row-creation vs hub position (stated rows) | 17 | 136 | 76 / 60 | +0.118 | +0.147 | weak, subset of the row above |
| Final READY vs land position | 0 | 0 | — / — | — | — | no READY time stated for any of the 25 rows |

### E4. Row-creation split by filing cohort (cohorts cut at >60 s gaps in sorted creation)

| Cohort (creation) | Seats in creation order | Land positions in that order | n | Tau (pairs) |
|---|---|---|---|---|
| 2026-12-11T21:52:45Z | git6 | 10 | 1 | — (single CHECK row, oldest of the 25, lands 10th) |
| 2026-12-12T00:45:17Z-00:45:58Z | git19, git20, git21, git31, git32, git33, git34, git36, git39, git40, git42, git44, git45, git47, git48 | 4, 21, 25, 12, 13, 3, 16, 8, 11, 6, 20, 24, 7, 18, 19 | 15 | +0.086 (57/48), rho +0.111 |
| 2026-12-12T00:48:35Z-00:48:53Z | git11, git13, git16, git17, git18, git35, git37, git43, git46 | 5, 14, 17, 1, 2, 9, 15, 22, 23 | 9 | +0.500 (27/9), rho +0.567 |

The overall +0.047 mixes three filings made minutes apart (plus one
row from the previous evening). Inside the largest cohort creation order
is scrambled (git32 is 5th filed, lands 13th; git19 filed first lands 4th;
git21 filed 3rd lands last). The 00:48Z cohort's +0.500 is this wave's
only positive-looking cut — and the predecessor wave's largest cohort
read -0.733, so cohort sign is not stable either.

### E5. Git32's own chain (the allocated predecessor row, link by link)

| Step | Instant (UTC) | Source | Interval from previous stated link |
|---|---|---|---|
| Row created (id prefix) | 2026-12-12T00:45:41Z | commit subject of 6ba8b74e1a29; predecessor study :3 | — |
| Predecessor study freeze (HEAD bdd9f42ca994) | 2026-12-12T00:52:59Z | predecessor study :13-15 | 438 s after creation |
| Git landing, main position 13/25 | 2026-12-12T01:24:39Z | this clone, measured this run (commit 6ba8b74e1a29d59a32783280effe9e685d8697d1, 370 insertions, only studies/drain18-order-recompute-1210.md) | 2338 s after creation |
| Hub LANDED (brief-stated) | 2026-12-12T01:27:14Z | this row's brief allocation | 155 s after git; 2493 s after creation |
| SEEN / READY / FIX notes | not stated | absent from brief and from this clone | unknown — never estimated |

Git32 is 5th among the 17 brief-stated hub times (git35, git6, git39,
git31 precede it). Its full-wave hub position is 13 only conditionally —
if hub==main, verified on the stated 17, extends to the 8 unstated rows
that precede it in git (positions 1-8). That conditional is labelled
wherever used below; the git position 13/25 is measured, not inferred.

## Sources

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief t_26121201331887afee, fill17 git32 allocation (wave 01:26:49Z-01:27:42Z; predecessor LANDED 01:27:14Z; 17 per-row hub times) | 2026-12-12 | row brief (board-side, not stored in clone) | tool, within 60d |
| 2 | This repo: git main first-parent history measured this run (HEAD 73d19559f212) | 2026-12-12 | `git log --first-parent main` (local) | tool, within 60d |
| 3 | Predecessor study audited here: wave-18 land order vs READY order, recomputed (git32, row t_261212004541282886; landing commit 6ba8b74e1a29) | 2026-12-12 | studies/drain18-order-recompute-1210.md (local) | method, within 2y |
| 4 | Sibling twin in the same 01:24Z block: drain-20 land order vs READY order (git34, position 16 of E2) | 2026-12-12 | studies/drain20-order-1210.md (local) | method, within 2y |
| 5 | Landing queue mechanism read this run: append enqueue, pop(0) dequeue, snapshot pass in stored order | 2026-12-12 | superleader/landing_queue.py:371,480; superleader/landing_process.py:983,987 (local) | tool, within 60d |
| 6 | Landing order inside batches: the 00:06 wave (git5) | 2026-12-11 | studies/wave-landing-order-1210.md (local) | method, within 2y |
| 7 | Lander queue fairness: FIFO mechanism, no enqueue clock (git8) | 2026-12-10 | studies/git8-lander-queue-fairness-1210.md (local) | method, within 2y |
| 8 | Fill12 cohort rest: freeze-stamped rates at the 05:44:04Z burst freeze (git44) | 2026-12-12 | studies/fill12-cohort-rest-1210.md (local) | method, within 2y |

In-threshold dated sources: 8 (tool 3, method 5). Proven math (flagged in
Method basis, bare years, not counted): Kendall tau 1938, Spearman rho 1904.

## Findings

1. **The predecessor's landing chain verifies end to end on stated links,
   and its unstated links stay unstated.** Creation 00:45:41Z -> freeze
   00:52:59Z -> git commit 01:24:39Z (main position 13/25, commit
   6ba8b74e1a29, only the predecessor study file) -> hub LANDED 01:27:14Z
   (brief). SEEN/READY/FIX times exist nowhere in the brief or the clone;
   the chain is complete exactly where stated and unknown exactly where
   not (E5). A chain table with labelled gaps is the landable form.
2. **Hub==main replicates: 136/136 concordant pairs on 17 stated rows,
   tau +1.000.** Second wave, second seat set, same result as the
   predecessor's 66/66 (n=12). Hub order is a trustworthy rank clock;
   a leader may read land order off `main` and audit the hub against it.
   The 8 unstated rows inherit position only through this verified-on-
   stated-rows pattern — conditional, labelled in E5, never assigned.
3. **Seat predicts nothing stable: -0.046 (n=18) last wave, +0.287 (n=25)
   this wave.** Same statistic, opposite signs across waves. The +0.287
   is real arithmetic on this wave's 300 pairs and still must not be used:
   a rule that flips sign wave to wave is a property of the seat set that
   happened to file, not of the lander. Report tau with n, per wave,
   never as a tie-break (predecessor standard, now twice-tested).
4. **The lag slope flips sign, so lag and spacing carry no lander meaning.**
   Predecessor wave: lag fell 317 s -> 189 s (hub sweep faster than lands,
   52 s vs 186 s). This wave: lag rises 154 s -> 160 s (hub sweep slower,
   53 s vs 43 s, median lag 157 s). Reading either slope as acceleration
   or deceleration invents a signal the sweep artefacts fully explain.
   Order is the invariant; spacing, lag, and slope are not evidence.
5. **Creation order is cohort mixing again, at n=25.** Overall tau +0.047;
   the 00:45Z filing cohort (n=15, the bulk of the wave) reads +0.086 —
   scrambled (E4). The 00:48Z cohort (n=9) reads +0.500 here but its
   predecessor-wave counterpart read -0.733. The oldest row of the wave
   (git6, filed 2026-12-11T21:52:45Z) lands 10th, mid-block. No creation
   cut survives as a FIFO proxy.
6. **READY-order evidence is weaker this wave, not stronger: n=0.** The
   predecessor wave had 2 stated final READY times (1 concordant pair);
   this wave's brief and clone state none for any of the 25 rows. The
   FIFO-by-READY question therefore remains mechanism-consistency only
   (append enqueue at superleader/landing_queue.py:371, pop(0) at :480,
   one snapshot in stored order at superleader/landing_process.py:983,987
   — re-read this run, unchanged), untested at wave scale for a second
   consecutive wave. That is the one gap worth a builder row.

## Ranked recipe

Criteria (each scored 1-5, 5 best), stated before scoring: **C1
predictability** (does it forecast within-wave order) · **C2 verdict
safety** (5 = order-only) · **C3 build cost** (5 = smallest diff, reuse) ·
**C4 testability** (red-green in the suite / measurable next wave) · **C5
dated evidence** above.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **A. Wave-audit standard (this study's method, kept): identify the git block by count + seat set + lag tightness, print the freeze, hub==main on stated rows with n/pairs, every tau with its n and cohort split, unstated rows bounded not assigned — plus stamp `enqueued_at` (git8/predecessor winner, reused) so the next wave's READY n is full, not 0 or 2** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | B. Interim leader rule only: land order = main/enqueue order; expect FIX->READY demotion to the back; never rank by seat, creation, SEEN, hub spacing, or lag slope | 4 | 5 | 5 | 3 | 4 | 21 |
| 3 | C. Read hub spacing / git->hub lag slope as lander speed or FIFO evidence | 2 | 5 | 5 | 2 | 1 | 15 |
| 4 | D. Quote one overall tau (this wave's seat +0.287, or a pooled seat/creation figure) without n or cohort split, and use it as a tie-break | 1 | 5 | 5 | 3 | 1 | 14 |

Why the losers lose:

- **B** is right as far as it goes (Findings 2, 3, 5) and applies today at
  zero build cost, but without an enqueue clock it cannot separate a
  genuine FIFO violation from a re-enqueue next wave — and this wave could
  not even be tested at n=2 (Finding 6). Interim rule until A lands.
- **C** is refuted twice, in opposite directions: lag fell 317->189 s in
  the predecessor wave and rose 154->160 s here (Finding 4), because sweep
  posting rate relative to land rate sets the slope. A statistic whose sign
  is set by note-posting pace cannot evidence land order.
- **D** is refuted by sign flips: seat -0.046 then +0.287; largest-cohort
  creation -0.733 then +0.086/+0.500 (Findings 3, 5). The tempting number
  this wave is seat +0.287 (300 pairs) — named here and rejected explicitly,
  because E4 shows the filing-cohort mix differs per wave while the lander
  mechanism does not.

**Winner: A, with B as the interim leader rule until it lands.** A is the
predecessor wave-audit method reused, hardened by this wave's two sign
flips: the audit prints order statistics only (hub==main pairs, tau with n,
cohort splits), treats every spacing/lag figure as non-evidence, and stamps
`enqueued_at` so READY order becomes computable from the queue file alone.
Expected effect: next wave's READY tau is computed at full n (not 0, not 2),
a FIX->re-READY demotion shows as a fresh enqueue sequence, and hub-vs-main
becomes a stated-rows check a leader runs before quoting any order claim.

### Winner catch spec (first executable step for the follow-up builder row)

- **File (red first):** `tests/test_landing_queue_order.py` (the file git8's
  and the predecessor's specs already name). Red assertions on current
  wiring, then green:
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
  replay `git log --first-parent main`, identify the block (count + seat
  set + lag tightness on stated rows), and report hub==main pairs, seat and
  creation tau with n overall and per filing cohort, and READY tau only
  when READY times are stated. A fails (red) if a wave's land order inverts
  enqueue order for a record with no re-enqueue event, or if any quoted tau
  lacks its n.

## Honest negatives

- SEEN/READY/FIX times for git32's predecessor row and for all 25 rows of
  this wave are not in this clone and not in this brief. The READY-order
  test therefore has n=0 here (E3) — weaker than the predecessor wave's
  n=2, labelled wherever the mechanism is invoked. No READY time was
  inferred from a commit time: git32's commit sits 2338 s after creation
  and 155 s before its hub note; both stamps are the lander's/sweep's,
  not the agent's READY.
- Hub LANDED times are brief-stated for 17 of 25 rows. Positions 1-8 are
  git positions whose hub times are bounded by the window
  01:26:49Z-01:27:42Z; git32's full-wave hub position (13) is conditional
  on hub==main extending to unstated rows (Finding 2), never assigned.
  The 136/136 result is conditional on the 17 stated rows.
- Brief context (cycle119 census, 01:32:52Z OPEN=0 probe, 26 READY rows
  awaiting verdicts) is brief-supplied and enters no statistic; it is
  carried only as the freeze context this allocation states.
- Row-creation is decoded from the row-id prefix in the git subject; it
  is the filing second, not a board field read back here. Cohort cuts
  (>60 s gaps) are this study's grouping, inherited from the predecessor.
- The 25-commit block is identified with the hub wave by count + seat set
  + proximity + lag tightness (E1), not by a shared clock; every git->hub
  lag inherits that identification. The next first-parent block starts
  861 s later (01:39:23Z, different seats), so the identification is not
  merely the nearest cluster by default.

## Check

- Brief CHECK (must be >= 5):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-drain18-landing-1212.md`
- Freshness (must exit 0, no STALE line):
  `python3 tools/study_freshness_check.py studies/git32-drain18-landing-1212.md`
- Full suite (this row changes no code):
  `python3 -m pytest -q`
- Only this file in the commit: `git status --short` before commit shows
  this studies file added (a pre-existing harness `opencode.json` edit in
  the worktree is not this row's change and is never staged).

## FILES

studies/git32-drain18-landing-1212.md (new)
