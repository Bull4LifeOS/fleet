# SL-GOAL study: git1 double-landing wave29 rework paths and recovery cycle times (2026-12-14)

Slug: `git1-double-landing-wave29-rework-1214` · Seat: git1 · This row: `t_2612141856288b8c31` (SL-GOAL fill6 cycle435; allocation git1 double-landing-wave29-rework) · Date: 2026-12-14

FILES: studies/git1-double-landing-wave29-rework-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit (1 line, present before this row's first edit). It is not row work, is left untouched, and is not staged by this row (same precedent as `studies/git1-double-landing-wave8-rework-1214.md:7`, 2026-12-14).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: for git1's wave-29 double landing of 2026-12-14 (rows `t_2612141220378a37ec` landed `c6380c8` 18:44:44Z and `t_261214122247cafd4e` landed `05412e1` 18:45:20Z in the 6-commit pass; hub LANDED window 18:47:26-43Z), what rework/recovery paths did the seat take afterwards, what were the recovery cycle times (probe lag, refill-filing lag, refill-landed lag incl. the wave-8 censored leg now cleared), and how do the pair mechanics compare with the predecessor doubles (2026-12-12, wave-3) and the wave-8 negative control? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Reuse, do not rebuild. The three-leg recovery reporting rule (probe / refill-filed / refill-landed-with-censor, never collapsed, never `filed->landed`) and the D1/D3 legs are owned by `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14); the W1/D3 pair mechanics by `studies/git1-double-landing-1212.md` (2026-12-12) and commit `28b7bca` (2026-12-14); the wave-8 negative control, the censored-leg form, the tier labels and the sweep cadence by `studies/git1-double-landing-wave8-rework-1214.md` (2026-12-14); the W7 pooled bands by `studies/git8-double-landing-wave7-rework-1214.md` (2026-12-14); the same-seat-double queue law by `studies/same-seat-double-landing-1210.md` (2026-12-12). Gaps only this file fills: (1) wave-29 is the first double landing whose pair rows both arrive as long-held blocked debt (384/383 min board age) — nobody has priced a debt-release double against the fast-carry doubles; (2) the wave-8 study's censored next-land leg ("> 17111 s") is cleared here by its resolving commit `c6380c8` 18:44:44Z = 23481 s, answering that study's own measurable check; (3) the pair's rework path is priced by carrier file history (a fourth same-day reword of one kit rule on one path), not by a FIX-round count that reads 0.
- **DATA:** Measured 2026-12-14 in this worktree at freeze HEAD `2e7968e` (committer 2026-12-14T15:13:33-05:00 = 20:13:33Z; clone-newest `9885608` 20:15:54Z): tier M `git log --all` committer clocks (offsets -05:00, converted with `--date=format-local`), patch-ids via `git patch-id --stable`, FIX-round counts via `git log --all | grep -F <row id>`, path history via `git log -- <path>`. Row-id filing decodes (tier D, first 12 digits as YYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10). Hub LANDED window 18:47:26-43Z, probe readings (claimed23/todo24/blocked14; doubles git2,9,10,14,16,19,21,24,27,40,41; zero-open git1,10,13,22,42,44) and scoped landed >= 1792 are tier B from this row's brief. Per-row hub READY/FIX seconds are NIC (`burst/supervisor.py:101-106` drops event `at`), so FIX rounds are in-clone lower bounds. n = 3 positive doubles for git1 (2026-12-12, wave-3, wave-29) + 1 negative control (wave-8); every rate is a point, never a headline.
- **PLAN:** (1) freeze the wave-29 pass from git (tier M) and the git1 pair with row ids; (2) measure pair mechanics: filed gap, land gap, positions, intervening count, board ages, patch-ids, FIX rounds; (3) read the landed carriers for rework-path form (file history, embedded study notes); (4) measure post-double legs: probe lag (tier D decode), refill-filing lag, refill-landed lag with censor, plus the cleared W8 censor; (5) reconcile against the predecessor double/recovery studies; (6) pool bands over the 3 positive doubles with tier labels; (7) ranked recipe by deciding numbers; (8) hand CHECK, freshness and the full suite to the checker sub-agent; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file as row work; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-14). The house substitute used here and by all sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

When git1 lands two rows in the wave-29 burst-lander pass of 2026-12-14 — rows filed 14 minutes apart at midday and released 36 s apart at 18:44-18:45Z — what rework paths followed (FIX rounds and form changes on the pair itself; refill-and-reclaim legs for the seat afterwards), what were the recovery cycle times, and how do the pair mechanics compare with the 2026-12-12 and wave-3 doubles and the wave-8 negative control? Which single reporting rule keeps this double's 384-minute board ages and censored next-land leg from being misread as "the seat stalled"?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Freeze (tier M):** HEAD `2e7968e`, committer 2026-12-14T20:13:33Z (offset -05:00 converted); clone-newest `9885608` 20:15:54Z. Quoted wherever a leg is censored.
- **Wave-29 pass W29 (tier M, primary):** 6 commits, 18:43:57Z-18:45:20Z (83 s window), 5 seats: `06b82e9` git13 18:43:57Z (row `t_26121416255744ba65`, blocked-seat-recovery-wave22), `12a43de` git42 18:44:38Z (`t_2612141213597ee03c`, refill-claim-latency-wave7), `c6380c8` git1 18:44:44Z (`t_2612141220378a37ec`, double-landing-wave8-rework), `9d7287d` git22 18:45:01Z (`t_26121415505282f54c`, claimed-to-land-cycle-time-wave21), `7a04b72` git44 18:45:11Z (`t_261214142241250f48`, seat-wave16-pace), `05412e1` git1 18:45:20Z (`t_261214122247cafd4e`, SL-A A-c12). Inter-commit gaps 41, 6, 17, 10, 9 s. Hub LANDED window 18:47:26Z-18:47:43Z (tier B, this row's brief) gives the commit->hub offset bracket [126, 226] s.
- **Double pair (tier M + D):** git1 rows `t_2612141220378a37ec` (filed 12:20:37Z, `c6380c8` 18:44:44Z, carrier `studies/git1-double-landing-wave8-rework-1214.md`, 173 lines new) and `t_261214122247cafd4e` (filed 12:22:47Z, `05412e1` 18:45:20Z, carrier `skills/superleader/references/cost-routing.md`, 3+/3-). Board age = t(commit) - t(filed) (tier D vs tier M, reported per row, never pooled).
- **Rework rounds (tier M):** commits naming each row id in `git log --all`; >1 means a FIX round reached git. Carrier form from `git log -- <carrier path>` and `git show --stat`; a `## FIX answer` block inside a landed carrier would count as tier-Mq evidence (none in this pair).
- **Probe / refill (tier D + B):** probe instant = this row's filing decode `t_2612141856288b8c31` (2026-12-14T18:56:28Z); the brief names git1 zero-open at that probe. The refill row for git1 is this row itself; its landing commit is by construction after the freeze, so the refill-landed leg is censored. Sibling replacement rows are visible only as branch `burst/t_261214185629c6aef7` (filed 18:56:29Z); the other four wave-29 replacement row ids are NIC.
- **Predecessors (tier M/B, cited):** D1 2026-12-12 pair `e3486638b0cb` 01:39:50Z + `03c3e1340312` 01:40:16Z, probe 01:49:57Z B, refill `4f01c64c` 02:25:16Z; D3 wave-3 pair `c5af3297c674` 09:13:16Z + `f57c2ba7aa14` 09:14:07Z, probe 09:19:06Z B, refill `003486d` 09:43:40Z; W8 negative control `60f464a` 12:13:23Z with probe window 12:15:54-12:16:44Z B and refill filing 12:20:37Z D (all re-verified at freeze).
- **Bands:** per double for the pooled table (n=3 positives: D1, D3, W29; n=2 for the landed leg, W29 censored); the W8 censored leg is reported with its resolving commit. No rate is pooled across clocks (tier B probe, tier D filing, tier M commit are never added).

## Results

### 1. The wave-29 pass and the double pair (tier M/D; clocks labelled per leg)

| Pass row | Seat | Filed (D) | Landed commit (M) | Pass position | Board age (min) | FIX rounds (in-clone) | Carrier |
|---|---|---|---|---:|---:|---:|---|
| `t_26121416255744ba65` | git13 | 16:25:57Z | `06b82e9` 18:43:57Z | 1/6 | 138.0 | 0 (1 commit) | blocked-seat-recovery-wave22 study |
| `t_2612141213597ee03c` | git42 | 12:13:59Z | `12a43de` 18:44:38Z | 2/6 | 390.6 | 0 (1 commit) | refill-claim-latency-wave7 study |
| `t_2612141220378a37ec` | git1 (pair A) | 12:20:37Z | `c6380c8` 18:44:44Z | 3/6 | 384.1 | 0 (1 commit) | wave-8 rework study (173 lines) |
| `t_26121415505282f54c` | git22 | 15:50:52Z | `9d7287d` 18:45:01Z | 4/6 | 174.2 | 0 (1 commit) | claimed-to-land-cycle-time-wave21 study |
| `t_261214142241250f48` | git44 | 14:22:41Z | `7a04b72` 18:45:11Z | 5/6 | 262.5 | 0 (1 commit) | seat-wave16-pace study |
| `t_261214122247cafd4e` | git1 (pair B) | 12:22:47Z | `05412e1` 18:45:20Z | 6/6 | 382.6 | 0 (1 commit) | `skills/.../cost-routing.md` 3+/3- |

Cohort board ages (n=6): median 19351.5 s (322.5 min), range 8280-23439 s (138.0-390.6 min). The six rows were filed across five fill eras (12:13:59Z, 12:20:37Z, 12:22:47Z, 14:22:41Z, 15:50:52Z, 16:25:57Z): the wave-29 pass is a blocked-debt sweep, not a fresh batch release.

### 2. Pair mechanics (tier M/D) vs the predecessor doubles

| Double | Filed gap | Land gap | Collapse | Intervening lands | Queue-age diff at land | Patch-ids | FIX rounds |
|---|---:|---:|---:|---:|---:|---|---|
| D1 2026-12-12 git1 | 275 s | 26 s | 9.5% | 10 | 249 s (3087 vs 2838 s) | equal 2/2 (cited) | 0/2 |
| D3 wave-3 git1 | 19 s (order inverted) | 51 s | inverted | 5 | 70 s (4824 vs 4894 s) | distinct 2/2 (cited) | 0/2 |
| W29 wave-29 git1 | 130 s | 36 s | 27.7% | 2 (git22, git44) | 94 s | distinct 2/2 (measured `51f6c672a399` / `4297126ff585`) | 0/2 (measured) |
| W8 negative control | — | — | — | 0 (1 commit/seat) | — | — | 0/8 |

Filed gaps 275 / 19 / 130 s (median 130); land gaps 26 / 51 / 36 s (median 36). W29's pair drained both carried rows in an 83 s pass with only 2 intervening lands, while queue ages at land differ by just 94 s (23047 vs 22953 s board age). Patch-ids are distinct 2/2: two real rows, not a re-land. The pair spans two allocation families (fill6-cycle397 SL-GOAL study + SL-A kit rule), as D1 and D3 did — the double is a cross-family carry release again, but this one from debt, not from a fast queue.

### 3. Rework paths (tier M: path history + carrier reads)

| Item | Evidence |
|---|---|
| FIX rounds on the pair | 0 in-clone: exactly 1 commit names each pair row id in `git log --all` (measured 2026-12-14); no `## FIX answer` block in either carrier. "0" is a lower bound — a hub FIX note that never reached git is NIC (`burst/supervisor.py:101-106`). |
| Pair A form | the wave-8 rework study itself: 1 file, 173 insertions. Its own subject wave had measured its W8 next-land leg as censored; that leg is the study's landing leg, cleared in Result 4. |
| Pair B form | `skills/superleader/references/cost-routing.md` 3+/3- — the 4th C12 reword of that one path on 2026-12-14 by git1 (`d8267d4` 05:22:37Z, `003486d` 09:43:40Z, `05412e1` 18:45:20Z, plus `f57c2ba` 09:14:07Z in the D3 pair; path history measured this run). |
| Re-filed continuation | `05412e1`'s carrier STUDY note reads "written before this row's first content edit, 2026-12-14, row `t_261214092313937651`" — the D3 recovery row id. The reword was prepared under that earlier row id and re-filed as `t_261214122247cafd4e` (12:22:47Z), landing 9 h 02 m after `003486d` (the 09:43:40Z landing of the earlier reword). |
| Rework-path reading | The wave-29 double drew no FIX/re-READY loop; its rework cost sits in carrier history: a repeated same-file rule reword across four lands on one path, one of them re-filed under a new row id carrying the earlier row's study note. |

### 4. Recovery cycle times (tier M commit + tier D filing + tier B probe; censored legs marked)

| Double | Last land of pair (M) | Probe (B/D) | Probe lag | Refill filed (D) | Refill-filing lag | Refill-landed (M) | Refill-landed lag | Recovery form |
|---|---|---|---:|---|---:|---|---:|---|
| D1 2026-12-12 git1 | `03c3e1340312` 01:40:16Z | 01:49:57Z B | 581 s (9.7 min) | `t_26121201500828dac8` 01:50:08Z | 592 s (9.9 min) | `4f01c64c` 02:25:16Z | 2700 s commit clock (2520 s hub-published, corrected by `git1-double-landing-wave8-rework-1214.md:49`, 2026-12-14) | self-audit study of the double |
| D3 wave-3 git1 | `f57c2ba7aa14` 09:14:07Z | 09:19:06Z B | 299 s (5.0 min) | `t_261214092313937651` 09:23:13Z | 546 s (9.1 min) | `003486d` 09:43:40Z | 1773 s (29.6 min) | SL-A rule refinement (`key-is-not-price-proof`) |
| W8 negative control | `60f464a` 12:13:23Z | window 12:15:54-12:16:44Z B | [151, 201] s | `t_2612141220378a37ec` 12:20:37Z | 434 s (7.2 min) | **`c6380c8` 18:44:44Z — censor cleared** | **was censored > 17111 s at its own freeze; cleared at 23481 s (391.4 min, 6 h 31 m 21 s)** | meta study (this wave's pair A) |
| W29 wave-29 git1 | `05412e1` 18:45:20Z | 18:56:28Z D (brief: git1 zero-open) | 668 s (11.1 min) | `t_2612141856288b8c31` (this row) 18:56:28Z | 668 s (11.1 min) | none at freeze — **censored > 5293 s at HEAD `2e7968e` 20:13:33Z; > 5434 s at clone-newest `9885608` 20:15:54Z** | censored (by construction: this row's own landing) | wave-29 rework study (this row) |

Pools over the three positive doubles (points, not rates): probe lag 581 / 299 / 668 s, median 581 s; refill-filing lag 592 / 546 / 668 s, median 592 s; refill-landed lag 2700 / 1773 / censored, median 2236.5 s over the two measured (n=2). Hub-clock bracket for W29's probe refill vs the LANDED window: [525, 542] s (never pooled with the git-clock 668 s).

### 5. Cohort / queue context (tier M/B/D)

| Item | Value |
|---|---|
| Pass window (git clock) | 18:43:57Z-18:45:20Z, 83 s, 6 commits, 5 seats, git1 x2 the only double |
| Hub LANDED window (tier B, brief) | 18:47:26Z-18:47:43Z (17 s); commit->hub offset bracket [126, 226] s (per-row hub order NIC) |
| Sweep cadence around the pass (tier M, this run) | last pre-pass commit 18:29:15Z, pass 18:43:57Z (+14 m 42 s), first post-pass sweep 18:58:45Z (+13 m 25 s) — the ~15 min cadence (W8 measured median 901 s, 2026-12-14) |
| Fill-batch lag (batch end -> replacement rows filed, tier M/D) | 419 s at fill6-cycle397 (12:13:38Z -> 12:20:37Z) vs 668 s at fill6-cycle435 (18:45:20Z -> 18:56:28Z), +59% |
| Probe (tier B, brief) | claimed23 / todo24 / blocked14; doubles git2,9,10,14,16,19,21,24,27,40,41 (git1 absent); zero-open git1,10,13,22,42,44; scoped landed >= 1792 (6 new since 18:43:46Z) |

## Findings

1. **Wave-29 is a debt-release double, and the board ages say so.** The pair rows sat 384.1 / 382.6 min on the board against 51.2 / 47.3 min (D1) and 80.4 / 81.6 min (D3) — a 7.5-8.1x jump over D1 — while the pass mechanics stayed inside the series: filed gap 130 s (band 19-275 s), land gap 36 s (band 26-51 s), collapse 27.7%, 2 intervening lands, patch-ids distinct 2/2. The whole 6-row pass drained rows from five fill eras spanning 4 h 12 m of filing; cohort board-age median 322.5 min. The double is the same shape as its predecessors (cross-family carry release) arriving through a debt queue instead of a fast one.
2. **The 384-min board ages are not the double's cycle time.** filed->landed grows 47/51 -> 81 -> 384 min across the three positives while every seat-side leg after landing stays in its band (probe median 581 s, refill-filing median 592 s). Quoting board age as "double-landing cycle time" would invert the trend, exactly as the wave-3 study warned against 50-82 min ages.
3. **Zero in-clone FIX rounds on the pair (0/2), a lower bound.** One commit names each pair row id; neither carrier holds a `## FIX answer` block. The rework this double did draw is invisible to a FIX-round count: pair B's carrier is the 4th C12 reword of `cost-routing.md` on one day by one seat, and its study note names the earlier row `t_261214092313937651` — a re-filed continuation prepared under an older row id and re-landed 9 h 02 m after that row's own landing.
4. **The wave-8 censored leg cleared at 23481 s, 13.2x the D3 landed lag — and it ended in a double.** The wave-8 study censored git1's next land at "> 17111 s"; its resolving commit is this wave's pair A (`c6380c8` 18:44:44Z, 23481 s = 391.4 min after `60f464a` 12:13:23Z). A censored leg was debt, not a stall: it resolved into the very double this row studies.
5. **Recovery cycle times after the double: probe 668 s, refill-filed 668 s, refill-landed censored.** Probe and filing share one instant (this row's decode 18:56:28Z); the hub-clock bracket for the same refill is [525, 542] s, never pooled with the git-clock value. The landed leg is censored by construction (> 5293 s at freeze HEAD, resolving when this row's own landing commit exists). The fill-batch lag behind the probe grew 419 -> 668 s (+59%) with no git1 commit in between — the probe/filing legs are the fill engine's clock, not the seat's.
6. **By the probe the carry had drained.** At 18:56:28Z the brief names git1 zero-open and absent from the doubles list; all four sibling pass seats (git13, git22, git42, git44) also show no further land at freeze, their wave-29 replacement rows in flight. Escalation or reroute on this pass would have been wrong on every reading.
7. **The double did not slow the seat's own legs, even from debt.** Probe lag 668 s sits above D1/D3 (581/299 s) and below the W8 window's own hub-window reading only because the fill batch ran 668 s instead of 419 s; the seat re-engaged with its next row in the same batch era as every measured wave. Nothing in the wave-29 evidence supports reading the seat as stalled.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report every double landing as six fields, each tier-labelled: filed gap (D), land gap + intervening count (M), per-row board ages (D), per-row FIX rounds (in-clone lower bound), and the post-double legs (probe B/D, refill-filed D, refill-landed M with a `censored` marker until its resolving commit exists). Read board age as blocked debt and the landed leg as queue-owned; never quote `filed->landed` as the double's cycle time.** | W29: 130 -> 36 s collapse (27.7%) with board ages 384.1/382.6 min — the gap mechanics are band-normal (26-51 s land gaps across D1/D3/W29) while ages moved 7.3-7.7x; W8 censor "> 17111 s" cleared at 23481 s by `c6380c8` 18:44:44Z. Collapsing the W29 pair to one "double landed after 6.4 h" number would price the queue, not the pair. |
| 2 | **When a censored next-land leg clears, record the resolving sha and recompute the pooled median; a censored leg is debt, never a stall call.** | "> 17111 s" resolved to 23481 s (391.4 min) = 13.2x D3's 1773 s landed lag; the clearing commit became pair A of the next double. W29's own landed leg stays censored (> 5293 s at HEAD `2e7968e`) until this row's commit exists. |
| 3 | **Price rework by carrier path history, not only by FIX-round counts: a repeated same-file edit under new row ids is rework a 0/2 count hides.** | `cost-routing.md`: 4 git1 rewords on 2026-12-14 (`d8267d4` 05:22:37Z, `f57c2ba` 09:14:07Z, `003486d` 09:43:40Z, `05412e1` 18:45:20Z); `05412e1`'s carrier note names row `t_261214092313937651`, filed 12:22:47Z, landed 9 h 02 m after that row's own landing. In-clone FIX rounds 0/2 (patch-ids distinct 2/2). |
| 4 | **Attribute the probe and refill-filing legs to the fill engine's batch clock; quote the hub-clock bracket beside the git-clock leg, never pooled.** | Fill-batch lag 419 s (fill6-cycle397) -> 668 s (fill6-cycle435), +59%; hub-clock bracket [525, 542] s vs git-clock 668 s; sweep cadence ~15 min (18:29:15Z -> 18:43:57Z -> 18:58:45Z; W8 median 901 s). |
| 5 (REJECTED) | **Escalate a doubled seat, or read a 384-min board age / 90-min censored leg as a stall.** | Probe 18:56:28Z: git1 zero-open and off the doubles list (tier B brief); pair land gap 36 s inside the 26-51 s band; the governing legs are engine-timed (batch +59%, sweep 15 min). All four readings cut against escalation. |

Winner: rule 1, with rule 2 as its censoring discipline. Six tier-labelled fields per double landing cost one row of any retro table, remove both misreadings measured across four waves (seconds-as-stall and filed->landed-as-cycle-time), and carry the debt reading that makes the wave-29 double legible for what it was. Rules 3-4 keep the rework cost and its clock honest; rule 5 is the disqualified reading.

Measurable check for the winner (DONE WHEN for its follow-up): at the next double landing, the retro output prints per double: filed gap, land gap + intervening count, per-row board ages, per-row FIX-round counts with carrier path history, probe/filing/landed legs each tier-labelled with a `censored` marker, plus for every previously censored leg its resolving sha; a recomputation from `git log --all` at that HEAD reproduces 130/36 s, 384.1/382.6 min, 668/668 s and the cleared 23481 s exactly (as W1/W3 legs 275/26 s and 581/592 s reproduce here, 2026-12-14).

## Limits / unscanned scope

- **n = 3 positive doubles (git1) + 1 negative control.** Every pooled value is a three-point value (n=2 for the landed leg); nothing here is headline-grade. The strength of the verdict is the joint reading with the W1/W3/W7/W8 studies, not the point values. The 1210 doubles (git7 6 s, git47 40 s) are cited at second hand from `studies/same-seat-double-landing-1210.md` (2026-12-12), not re-measured.
- **The W29 probe instant is tier D** — this row's own filing decode (18:56:28Z), with the brief's zero-open reading as tier B around it. Per-row hub READY/FIX/claimed/LANDED seconds are NIC (`burst/supervisor.py:101-106` drops event `at`); hub-side FIX rounds and intra-batch hub order are invisible in-clone, so "0 FIX rounds" is a lower bound and per-row hub assignment inside the 17 s LANDED window is not reconstructible.
- **The W29 refill-landed leg is censored by construction.** This row's own landing commit does not exist inside the turn that wrote this study; the honest bound is "> 5293 s at HEAD `2e7968e` (20:13:33Z), > 5434 s at clone-newest `9885608` (20:15:54Z)".
- **Sibling wave-29 facets are in flight and cited, not duplicated.** The pass seats' other replacement rows (git13 blocked-seat recovery wave-29, git22 claimed-to-land cycle time wave-29, git42 refill-claim latency wave-29, git44 seat wave-29 pace, git10 refill-claim latency wave-29 as blocked seat) own their seats' recovery readings; only one sibling replacement row id is visible in this clone (branch `burst/t_261214185629c6aef7`, filed 18:56:29Z) — the other four row ids are NIC, so the refill batch is measured as one era, not per row.
- **Path history is repo-level.** The four-reword reading for `cost-routing.md` counts commits touching the path by any seat across the day; which reword answered which hub FIX, and whether the wave-29 SL-A row drew hub-side review, is unscanned. Patch-id and FIX-round measurements are `--all`-wide and freeze-bound: a row edited on a branch that never lands is counted once.
- **Debt attribution is board-clocked.** The blocked-14 set named by the brief (git1,2,9,10,13,14,16,19,21,24,27,40,42 + one uncounted) is tier B; git22/git44's blocked status belongs to the uncounted seat and is not asserted here. Which fill batch held each queue row longest (queue vs seat) is NIC — the landing queue carries no seat key or landing stamp (`superleader/landing_queue.py:371,480` enqueue/`pop(0)` dequeue, re-read 2026-12-14).
- **Hub offset not assigned per row.** The [126, 226] s bracket is wider than the 17 s LANDED window, so intra-batch hub order is NIC; every recovery leg uses commit-clock last land and decode/probe clocks, never pooled.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill6 cycle435, allocation git1 double-landing-wave29-rework): 6 rows landed git 2026-12-14T18:47:26-43Z (git1x2,13,22,42,44; proofs PASS); probe claimed23/todo24/blocked14, doubles git2,9,10,14,16,19,21,24,27,40,41, zero-open git1,10,13,22,42,44 (git10 lease-expiry double-count caveat); scoped landed >= 1792 (6 new since 18:43:46Z) | 2026-12-14 | tool (row brief) | Hub LANDED window, probe readings, blocked set |
| S2 | `git log --all` committer clocks recomputed this run at HEAD `2e7968e`: the 6-commit pass 18:43:57-45:20Z with row ids; git1 pair `c6380c8` 18:44:44Z + `05412e1` 18:45:20Z; patch-ids `51f6c672a399`/`4297126ff585`; exactly 1 commit naming each of the 6 row ids; no git1 commit between `60f464a` 12:13:23Z and `c6380c8` 18:44:44Z; sweep instants 18:29:15Z / 18:43:57Z / 18:58:45Z; clone-newest `9885608` 20:15:54Z | 2026-12-14 | tool (git measurement) | All tier-M instants, legs, patch-ids, FIX counts, censor bounds |
| S3 | Row-id decodes (tier D) computed this run: pair rows filed 12:20:37Z / 12:22:47Z; pass rows 16:25:57Z, 12:13:59Z, 15:50:52Z, 14:22:41Z; this row 18:56:28Z; sibling replacement branch `burst/t_261214185629c6aef7` 18:56:29Z | 2026-12-14 | tool (row-id decode) | Filing lags, board ages, probe instant |
| S4 | `git log -- skills/superleader/references/cost-routing.md` and `git show --stat` for both pair commits, measured this run: `d8267d4` 05:22:37Z, `f57c2ba` 09:14:07Z, `003486d` 09:43:40Z, `05412e1` 18:45:20Z; `05412e1` carrier 3+/3- with study note naming row `t_261214092313937651` | 2026-12-14 | tool (git measurement) | Rework-path form, re-filed continuation |
| S5 | `studies/git1-double-landing-wave8-rework-1214.md` (2026-12-14): W8 negative control, the censored-leg form (> 17111 s), the tier labels, sweep cadence median 901 s, and the W1 landed-leg correction 2520 -> 2700 s | 2026-12-14 | method | Predecessor legs, censor discipline, cadence |
| S6 | `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14): D1/D3 three legs (581/592 s, 299/546 s, 1773 s), 0 in-clone FIX rounds, patch-id 2/2, ranked winner (three legs never collapsed, never `filed->landed`) | 2026-12-14 | method | Comparator legs and the rule this file extends |
| S7 | `studies/git1-double-landing-1212.md` (2026-12-12): D1 pair 26 s git gap, 10 intervening, hub offset 179-182 s, probe 01:49:57Z | 2026-12-12 | tool (git measurement) | D1 mechanics and probe lag |
| S8 | `studies/git8-double-landing-wave7-rework-1214.md` (2026-12-14): W7 pair 234 s -> 20 s, 5 intervening, filing lag 558 s / land lag 1789 s, 1/2 FIX round recovered in-pass, pooled bands n=3 | 2026-12-14 | tool (git measurement) | Cross-seat band context |
| S9 | `studies/same-seat-double-landing-1210.md` (2026-12-12): same-seat-double ranked law H1 (FIFO queue order, `enqueued_at` stamp); 1210 doubles git7 6 s / git47 40 s cited at second hand | 2026-12-12 | method | Double mechanics cited, not rebuilt |
| S10 | `superleader/landing_queue.py:371,480` (enqueue, `pop(0)` dequeue) and `burst/supervisor.py:101-106` (`notes_of` drops event `at`), re-read 2026-12-14 | 2026-12-14 | tool | NIC proof for hub FIX/READY instants; queue has no seat key |
| S11 | `tests/test_fill23_claim_to_land_1210.py:145-151` (row-id first-12-digits decode, validated 2026-12-10), re-read 2026-12-14 | 2026-12-10 | method | Tier-D filing instants |

Dated tally: S1-S11 = 11 dated sources, 2026-12-10 to 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git1-double-landing-wave29-rework-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-double-landing-wave29-rework-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git1-double-landing-wave29-rework-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git1-double-landing-wave29-rework-1214.md`; the harness `opencode.json` edit is pre-existing, left unstaged and never staged.

## FILES

studies/git1-double-landing-wave29-rework-1214.md (new, this file only)