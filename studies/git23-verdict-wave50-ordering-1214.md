# git23 verdict-wave50-ordering 1214: verdict ordering inside the wave-50 landing batch (git train 2026-12-15T00:43:57-00:44:16Z, hub window not relayed, 10 rows)

Study date: 2026-12-15

Slug: `git23-verdict-wave50-ordering-1214` · Seat: git23 · This row: `t_261215010216738059` (SL-GOAL fill10 cycle469; allocation git23 verdict-wave50-ordering; filed 2026-12-15T01:02:16Z by row-id decode, tier D) · Scope: for the 10 rows whose seats the brief lists as zero-open at probe (git4, git6, git21, git22, git23, git24, git25, git26, git29, git30; limit100-verified in the brief), analyze the ordering inside the wave-50 batch: what predicts a row's landed position - true READY age, filed time, seat, or dispatch cohort - and which reporting rule keeps a queue position from being read as a seat-speed verdict. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git23-verdict-wave50-ordering-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `test -e studies/git23-verdict-wave50-ordering-1214.md` -> ABSENT; `git log --all --oneline -- studies/git23-verdict-wave50-ordering-1214.md` -> 0 lines; no file in `studies/` carries the slug `verdict-wave50-ordering` (the cycle469 sibling wave-50 studies for git4, git6, git21, git22, git24, git25, git26, git29, git30 are separate allocations, cited not duplicated). The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-50 batch (10 rows; seats git4, git6, git21, git22, git23, git24, git25, git26, git29, git30 zero-open at probe, tier B; git train measured 2026-12-15T00:43:57Z-00:44:16Z, tier M; no hub window relayed in the brief), what orders a row's landed position - true READY age, filed time, seat, or dispatch cohort - and how must the fleet report that order so a queue slot is never quoted as a seat verdict? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The method, clock tiers and cross-wave null discipline are owned by this seat's predecessors `studies/git23-verdict-wave45-ordering-1214.md` (2026-12-15; wave-45 n=12 train 2026-12-14T23:13:45-23:14:46Z, hub 23:17:13-45Z, relay 179-208 s, filed +0.242 / age-asc -0.121 / seat +0.182), `studies/git23-verdict-wave30-ordering-1214.md` (2026-12-14; wave-30 n=7, filed +0.444 / age-asc -0.238 / seat -0.333), `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14; wave-7 n=15: filed +0.058, seat +0.058) and `studies/git23-verdict-wave20-ordering-1214.md` (2026-12-14; wave-20 n=5: filed -0.200, seat 0.000), with the wave-49 cluster read `studies/git17-verdict-cluster-timing-wave49-1214.md` (2026-12-15; wave-49 land train 00:28:39-00:29:08Z, hub 00:31:16-43Z, leg [128,184] s). Gap owned here: the wave-50 batch measured in-clone - 10 first-parent squashes at 00:43:57-00:44:16Z whose seats are exactly the brief's zero-open list - and the first wave in this series whose brief relays no hub window at all, so the relay band is NIC, not merely wide.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `a2009ec` (committer 2026-12-15T01:00:15Z, from 2026-12-14T20:00:15-05:00): first-parent `git log` gives 10 contiguous row-commits 00:43:57-00:44:16Z on 2026-12-15 whose seats are exactly the brief's 10 (tier M); author time == committer time 10/10 (tier M); filed times decode from row ids (tier D); probe mix (claimed34/todo8/blocked15), doubles list, zero-open seat list and scoped landed >=1914 are tier B (this row's brief, cycle469). No hub LANDED window for wave-50 is relayed in the brief (tier B absent). Per-row READY/FIX/LANDED note seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops the event `at`); builder tips are NIC 10/10 (`git log --all --grep=<row>` finds exactly one commit per row - its squash; no `burst/t_<row>` ref exists for any wave-50 row in this clone, measured 2026-12-15).
- **PLAN:** (1) stand-down above; (2) fix the batch as the 10 contiguous first-parent row-commits at 00:43:57-00:44:16Z and verify seat-set match against the brief's zero-open list and isolation on both sides; (3) tabulate per-row filed (D), commit (M), proxy age, seat, fill cohort; (4) concordance of filed-asc / proxy-age-asc / seat-asc / cycle-asc against committer order plus cohort contiguity, halves and outlier sensitivity; (5) state the hub relay bound as NIC (no window relayed) against the [126,208] s bands of the dated waves; (6) measure the refill train (tier D branch names) as the separate dispatch clock; (7) reconcile against waves 2/7/20/28/30/32/34/45 and the wave-49 ordering computed here from the wave-49 land table; (8) ranked recipe by deciding numbers; (9) brief CHECK + freshness + full suite via checker sub-agent; (10) commit only this file by explicit path, harness `opencode.json` restored and never staged.
- **DONE-10/10:** (1) file exists with question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope; (2) >=5 dated citations, all 2026-12-14/15 inside the 60-day tool threshold at reference date 2026-12-15; (3) the committed diff is this one new study file only - `git status --porcelain` before restore lists it plus the pre-existing harness `opencode.json` modification, which is restored before commit and never staged; (4) brief CHECK exit 0 and `python3 -m pytest -q` green with its last line recorded; (5) every number traces to a named commit sha + committer time, a row id + decode, or a dated cited source - nothing imputed.

Form note: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds `study_freshness_check.py` only), so no door pass is claimed and FIRST-GO is discharged by this embedded note, as in the seat's landed wave-45 study (2026-12-15).

## Question

For the 10 rows the brief lists as having emptied seats git4, git6, git21, git22, git23, git24, git25, git26, git29, git30 in the wave-50 batch (zero-open at probe, tier B; probe claimed34/todo8/blocked15, scoped landed >=1914, all tier B, 2026-12-15) - what predicts a row's position inside the batch: a verdict signal (true READY age, oldest first?), filed time, seat, or dispatch cohort? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, READY/LANDED parsed with branch+sha at :107,:122-128, read 2026-12-15); a git commit exists iff the row LANDED, so the git clock times LANDED verdicts only. Bands, fixed before results (2026-12-14/15, predecessor bands): dispatch cohort (fill cohort from each landing subject; filed cohort from row-id decode), age bands (fresh <20 min, carried 20-60 min, old 1-5 h, ancient >5 h), cluster = maximal run with successive gaps <=120 s (`studies/lander-wave-batching-1210.md` rule via `studies/git17-verdict-cluster-timing-wave49-1214.md:25`, 2026-12-15).

## Method

Five clocks plus two bounds, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Batch definition (tier M + B):** the 10 contiguous first-parent row-commits 2026-12-15T00:43:57-00:44:16Z at HEAD `a2009ec` whose seats are exactly the brief's zero-open list (git4, git6, git21, git22, git23, git24, git25, git26, git29, git30). Named wave-50 by that seat-set match plus the brief's allocation, never by train position alone (the wave-49 discipline, `studies/git17-verdict-cluster-timing-wave49-1214.md:33,163`, 2026-12-15). Isolation: previous first-parent commit `9f8ddf0` (git11, last wave-49 land) 00:29:08Z (889 s before), next `f6dfc33` 00:58:43Z (867 s after the train). No commit subject in this clone names a wave-50 hub window (measured 2026-12-15: `git log --all --grep=wave50` and `--grep=wave-50`, case-insensitive, 0 lines).
- **Committer order (tier M, primary):** first-parent committer time of the 10 squashes. The only measured per-row order in-clone; used as a proxy for landed (judge) order, labelled as such - the git2 discipline (`tests/test_git2_batch_landed_order_1214.py:128-134`, 2026-12-14, via `studies/git23-verdict-wave45-ordering-1214.md:30`). Author time == committer time 10/10, so the committer clock is the lander's squash time, not a builder clock.
- **Filed time (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC. Corroborated by the fill tags in the landing subjects (fill3-cycle455, fill5-cycle464, fill9-cycle460, fill11-cycle461, fill15-cycle458).
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper bound for true READY age (it contains claim+build legs), never labelled READY age itself.
- **Builder-branch tip time (Clock B):** committer time of the final branch-tip commit naming the row (`git log --all --grep=<row>`). NIC for 10/10 rows: for every row the only object naming it is its own squash, and no `refs/heads/burst/t_<row>` or `refs/remotes/origin/burst/t_<row>` ref exists for any wave-50 row (measured 2026-12-15).
- **True READY->LANDED (Clock A):** NIC for this batch - per-row READY and LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-15). Hub LANDED also exists only as an aggregate in other waves; for wave-50 the brief relays no aggregate window at all (tier B absent), so even the relay band is NIC here.
- **Order measure:** pairwise concordance inside the set (earlier-landed should carry the smaller key for filed/age/seat/cycle asc). At n=10 there are 45 pairs; tau = (conc-disc)/(conc+disc), plus adjacent-pair monotonicity, position halves, and drop-outlier sensitivity.
- **Relay bound:** in waves 30/45/46/47/49 the hub window trailed the train by a same-order band inside [126,208] s (`studies/git17-verdict-cluster-timing-wave49-1214.md:85,150`, 2026-12-15). For wave-50 no window is relayed, so that band is a dated comparator only - it is never used to place a wave-50 hub second.
- **Dispatch clock:** filed times (D) of the cycle469 replacement rows that refilled the emptied seats (this row filed 01:02:16Z; sibling row ids read from local branch names), measured as the only ordering clock fully readable for the refill side of wave-50.

## Results

### Batch rows in committer order (tier M/D, measured 2026-12-15, HEAD `a2009ec`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Cohort / lane |
|---:|---|---|---|---|---:|---|
| 1 | git30 | t_261214225403800c33 | 2026-12-14T22:54:03Z | 2026-12-15T00:43:57Z `498fe41` | 6594 | fill15-cycle458 / fix-landed-recovery-wave43 |
| 2 | git23 | t_261214232713c7d0ea | 2026-12-14T23:27:13Z | 00:44:01Z `f4094fa` | 4608 | fill11-cycle461 / verdict-wave45-ordering |
| 3 | git22 | t_2612142312380b352f | 2026-12-14T23:12:38Z | 00:44:03Z `b71d36c` | 5485 | fill9-cycle460 / claimed-to-land-cycle-time-wave44 |
| 4 | git29 | t_261214231240511a6f | 2026-12-14T23:12:40Z | 00:44:05Z `020435b` | 5485 | fill9-cycle460 / fix-to-landed-wave44 |
| 5 | git21 | t_261214225400c95752 | 2026-12-14T22:54:00Z | 00:44:07Z `c7547be` | 6607 | fill15-cycle458 / blocked-seat-recovery-wave43 |
| 6 | git24 | t_26121423271513bdc6 | 2026-12-14T23:27:15Z | 00:44:09Z `aca45f2` | 4614 | fill11-cycle461 / ready-to-land-speed-wave45 |
| 7 | git26 | t_2612142254017fc81b | 2026-12-14T22:54:01Z | 00:44:11Z `9877b5d` | 6610 | fill15-cycle458 / squash-share-wave43 |
| 8 | git25 | t_261214232716bba754 | 2026-12-14T23:27:16Z | 00:44:13Z `cc80da8` | 4617 | fill11-cycle461 / seat-wave45-pace |
| 9 | git4 | t_2612150007325dbb92 | 2026-12-15T00:07:32Z | 00:44:14Z `cda363d` | 2202 | fill5-cycle464 / fix-to-landed-wave47 |
| 10 | git6 | t_261214222143426246 | 2026-12-14T22:21:43Z | 00:44:16Z `34dee8a` | 8553 | fill3-cycle455 / claimed-to-land-cycle-time-wave41 |

Batch shape (2026-12-15): a single 19 s train, 00:43:57-00:44:16Z, adjacent gaps 4,2,2,2,2,2,2,1,2 s (median 2.0 s, mean 2.11 s); one cluster at the <=120 s rule (max gap 4 s), so no straggler leg. The train is isolated by 889 s before and 867 s after - the same ~880 s inter-train rhythm as wave-47 -> intervening -> wave-49 (885 s, 891 s; `studies/git17-verdict-cluster-timing-wave49-1214.md:119-126`, 2026-12-15).

Proxy ages (2026-12-15): median 5485.0 s (91.4 min), range 2202-8553 s (3.88x). Age bands: old 1-5 h 9/10, carried 20-60 min 1/10 (git4, 2202 s = 36.7 min), fresh 0/10, ancient 0/10. The youngest row (git4, pos 9) and the oldest row (git6, 8553 s, pos 10) both sit at the tail of the train - the first wave in this series where the two age extremes are adjacent (positions 9-10), which is exactly the pair a naive oldest/youngest-first reading would have predicted at opposite ends. Filed times span 6349 s (2026-12-14T22:21:43Z-2026-12-15T00:07:32Z, 105.8 min) against a 19 s train.

### Cohort blocks: one of three multi-row cohorts contiguous (2026-12-15)

| Cohort (fill tag in subject) | n | Rows | Landed positions | Median proxy age (s) | Contiguous? |
|---|---:|---|---:|---:|---|
| fill15-cycle458 | 3 | git30, git21, git26 | 1, 5, 7 | 6607 | no (span 7) |
| fill11-cycle461 | 3 | git23, git24, git25 | 2, 6, 8 | 4614 | no (span 7) |
| fill9-cycle460 | 2 | git22, git29 | 3, 4 | 5485.0 | **yes** |
| fill5-cycle464 | 1 | git4 | 9 | 2202 (point) | - |
| fill3-cycle455 | 1 | git6 | 10 | 8553 (point) | - |
| **All** | **10** | - | 1-10 | **5485.0** | **1/3 multi-row cohorts** |

Proxy ages cluster almost perfectly by cohort (fill15: 6594, 6607, 6610 s - spread 16 s; fill11: 4608, 4614, 4617 s - spread 9 s; fill9: 5485, 5485 s) because each cohort was filed within 3 s and all commits fall in 19 s - proxy age here is filed-cohort arithmetic, not a per-row READY signal. Every filed-second cohort is a singleton (10 distinct filed seconds), so filed-cohort contiguity is undefined - itself the finding: this train drains five dispatch cohorts interleaved, with only the n=2 cohort landing as a block.

### Concordance: does any key predict position? (2026-12-15)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tie | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|---:|
| Filed asc | wave-50 n=10 | 45 | 25 | 20 | 0 | +0.111 | 5/9 |
| Proxy age asc | wave-50 n=10 | 45 | 24 | 20 | 1 | +0.091 | 4/9 |
| Proxy age desc | wave-50 n=10 | 45 | 20 | 24 | 1 | -0.091 | 5/9 |
| Seat asc | wave-50 n=10 | 45 | 14 | 31 | 0 | -0.378 | 4/9 |
| Cycle asc | wave-50 n=10 | 45 | 20 | 18 | 7 | +0.053 | - |

No key predicts the batch - the same 10 rows read **+0.111 on filed, +0.091 on age-asc, -0.378 on seat**. Filed-asc and age-asc are near-equal here (not mirrors as at wave-45) because the youngest and oldest rows sit adjacent at the tail. At n=10 one pair flip moves tau by 0.044 (2/45).

Sensitivity (2026-12-15): drop the youngest outlier git4 (pos 9, age 2202 s vs >=4608 s for all others) -> filed -0.056, age-asc +0.314, seat -0.278 (n=9, 36 pairs): filed's sign flips on one row. Drop the oldest git6 (pos 10, 8553 s) -> filed +0.389, age-asc -0.143, seat -0.278. Drop both extremes -> filed +0.214, age-asc +0.111, seat -0.071 (n=8, 28 pairs). Position halves: positions 1-5 filed -0.200 (4/10), age-asc +0.333 with 1 tie, seat -0.600; positions 6-10 filed 0.000 (5/10), age-asc +0.200, seat -0.400. Seat is the only key with the same (negative) sign in both halves, and it is the weakest-magnitude whole-batch reading in the other direction at wave-49 (+0.077) - a halved sign that flips across waves is still not a law.

### Sign comparison across waves (2026-12-14/15)

| Batch | n | Filed tau | Proxy-age tau | Seat tau | Source |
|---|---:|---:|---:|---:|---|
| wave-2 (08:47Z class) | 14 | -0.209 | -0.511 (desc) | +0.055 | `tests/test_git2_batch_landed_order_1214.py:387-391` |
| wave-7 | 15 | +0.058 | +0.165 (asc) | +0.058 | `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14) |
| wave-20 | 5 | -0.200 | -0.200 (asc) | 0.000 | `studies/git23-verdict-wave20-ordering-1214.md` (2026-12-14) |
| wave-28 | 16 | +0.083 | -0.050 (asc) | +0.333 | `studies/git35-verdict-wave28-ordering-1214.md` (2026-12-14) |
| wave-30 | 7 | +0.444 | -0.238 (asc) | -0.333 | `studies/git23-verdict-wave30-ordering-1214.md:70-72` (2026-12-14) |
| wave-32 | 8 | +0.643 | -0.643 (asc) | +0.143 | `studies/git47-verdict-wave32-ordering-1214.md` (2026-12-14) |
| wave-34 | 3 | -1.000 | -1.000 (desc) | (3 pairs) | `studies/git43-verdict-wave34-ordering-1214.md` (2026-12-14) |
| wave-45 | 12 | +0.242 | -0.121 (asc) | +0.182 | `studies/git23-verdict-wave45-ordering-1214.md:80-86` (2026-12-15) |
| wave-49 | 13 | -0.308 | +0.462 (asc) | +0.077 | computed here 2026-12-15 from the land table at `studies/git17-verdict-cluster-timing-wave49-1214.md:44-58` |
| **wave-50** | **10** | **+0.111** | **+0.091 (asc)** | **-0.378** | **this study, 2026-12-15** |

Every key flips sign across waves; no portable ordering law survives ten measured batches. Wave-49's age-asc +0.462 is the largest whole-batch |tau| in the table and wave-50, the very next isolated train (~880 s cadence), reads +0.091 on the same key with filed at +0.111 - the joint null across keys and waves is the evidence, not any individual reading. The wave-49 row above is a comparator computed from a cited land table in this file's own clone; no `verdict-wave49-ordering` study exists (measured 2026-12-15: only the two wave-49 cluster-timing files), so nothing is duplicated.

### Hub pairing bound (2026-12-15): NIC - no window relayed

| Measure | Value | Tier |
|---|---|---|
| Hub window | **not relayed in this brief** | B absent |
| Commit train | 00:43:57-00:44:16Z (19 s span) | M (this worktree) |
| Same-order relay delay | NIC (no window to align) | - |
| Permutation-invariant extrema | NIC | - |
| Dated-wave leg band (comparator only) | [126,208] s across waves 33/39/46/47/49 | `studies/git17-verdict-cluster-timing-wave49-1214.md:85` (2026-12-15) |

Unlike wave-45 (hub window relayed, band 147-240 s) and wave-49 (hub window relayed, leg [128,184] s), wave-50 arrives with **no hub window in the brief**, so no relay band of either kind can be computed and hub LANDED order is unassigned twice over: per-row hub seconds are NIC in-clone (`burst/supervisor.py:102-106`) and the aggregate window itself was not relayed. Borrowing the [126,208] s band to invent a wave-50 hub window (~00:46:23-00:47:44Z by that arithmetic) is explicitly rejected here - it would be an imputed timestamp dressed as a measurement. Committer order must never be quoted as hub order.

### Refill train: the separate dispatch clock (tier D/M, measured 2026-12-15)

The 10 emptied seats were to be refilled by fill10-cycle469 (this row's brief allocates 10 replacement studies, tier B). Eight local `burst/t_2612150102*` branch refs exist in this clone at HEAD `a2009ec` (each tip = `a2009ec`, committer 2026-12-15T01:00:15Z, so no seat subject is readable from any tip):

| Refill # | Row (branch name) | Filed (D) |
|---:|---|---|
| 1 | t_261215010213d1f1dc | 2026-12-15T01:02:13Z |
| 2 | t_261215010214971df4 | 01:02:14Z |
| 3 | t_261215010216738059 (**this row**, git23 per brief) | 01:02:16Z |
| 4 | t_261215010217b5b165 | 01:02:17Z |
| 5 | t_261215010219e94a17 | 01:02:19Z |
| 6 | t_2612150102218ddbab | 01:02:21Z |
| 7 | t_26121501022264f4da | 01:02:22Z |
| 8 | t_2612150102243aa2ad | 01:02:24Z |

Filing gaps 1,2,1,2,2,1,2 s (median 2.0 s), span 11 s - the same dispatch-train shape as wave-45 (23:27:04-13Z, gaps 2,2,1,2,2 s; `studies/git23-verdict-wave45-ordering-1214.md:123-132`, 2026-12-15). Land->refill lag: last commit 00:44:16Z -> first refill 01:02:13Z = 1077 s. Seat attribution for 7/8 of these rows is NIC in this clone (branch tips carry no seat subject), and 2 of the 10 allocated seats have no local branch ref at this freeze - unscanned, not asserted absent and not asserted late. Unlike wave-45, no seat-ascending rate can be computed for the refill side.

## Findings

1. **The wave-50 batch is identifiable in-clone by seat-set match, not by a hub window.** The 10 squashes at 00:43:57-00:44:16Z carry exactly the brief's 10 zero-open seats, author == committer 10/10, isolated by 889 s / 867 s. The brief relays no hub window for this wave (tier B absent), so the batch is named wave-50 by seat-set + allocation, and its hub stage is NIC - the first wave in this series with no relay band computable at all.
2. **No clock orders the batch; the joint null is the finding.** Filed +0.111, proxy-age-asc +0.091, seat -0.378, cycle +0.053 - near-zero readings of mixed sign on 45 pairs, adjacent rates 5/9, 4/9, 4/9. Across waves 2/7/20/28/30/32/34/45/49/50 every key flips sign at least once; wave-49 (age-asc +0.462) and wave-50 (+0.091) are one ~880 s cadence step apart with opposite magnitudes. A position inside a 19 s train is queue order, not a verdict.
3. **Cohort structure is mixed, and proxy age is cohort arithmetic.** One of three multi-row cohorts lands contiguously (fill9-cycle460, positions 3-4); fill15 (1,5,7) and fill11 (2,6,8) interleave. Cohort proxy ages cluster within 9-16 s because filings were within 3 s and commits within 19 s - so an age reading inside this train mostly re-measures the filed cohort, never a per-row READY age. The age extremes sit adjacent at the tail (git4 2202 s at pos 9, git6 8553 s at pos 10), refuting oldest-first and youngest-first in a single pair.
4. **Hub order is unassigned and the relay is NIC.** No window relayed, per-row hub seconds dropped at `burst/supervisor.py:102-106`. The dated [126,208] s leg band (waves 33/39/46/47/49) is a comparator that prices what a window *would* cost to align; it must not be used to fabricate wave-50 hub seconds. Committer order is a labelled proxy only.
5. **Dispatch and landed clocks are different clocks, and only one is seat-readable here.** The refill train (01:02:13-24Z, 8 branch names, span 11 s, median gap 2.0 s) is fully filed-readable but seat-NIC 7/8 in this clone; the landing train is seat-readable but reads seat tau -0.378. Land->refill lag is 1077 s on the commit clock. Neither clock is a seat-speed signal; both are queue artifacts.
6. **Halves and outliers decide the reading, so report them, not a point tau.** Dropping git4 alone flips filed from +0.111 to -0.056; dropping git6 alone moves it to +0.389. Filed is -0.200 in positions 1-5 and 0.000 in positions 6-10 of the same 19 s train. At n=10 (45 pairs, one flip = 0.044) any single-number order claim is an artifact of which rows are kept.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Name a batch by seat-set match + isolation, then read the train - never by train position or by a borrowed hub window.** For a brief zero-open seat list, scan first-parent git for the contiguous row-commit train whose seats are exactly that list, isolated by gaps on both sides, and report its n, span, gaps, cohort stamps and contiguity. Wave-50: train 00:43:57-00:44:16Z (M), n=10, 19 s, gaps 4,2,2,2,2,2,2,1,2 (median 2.0 s), seats = brief's 10 exactly, isolation 889 s / 867 s; hub window NIC (not relayed) - a window-first read would find nothing to bracket. |
| 2 | **Report order keys as a joint null across clocks and waves, with halves and outlier sensitivity, never as a per-key law.** | Wave-50: filed +0.111 / age-asc +0.091 / seat -0.378 / cycle +0.053 on the same 10 rows (45 pairs each); drop-git4 flips filed to -0.056, drop-git6 moves it to +0.389; halves filed -0.200 vs 0.000; signs flip across waves 2/7/20/28/30/32/34/45/49/50 (2026-12-14/15). |
| 3 | **Quote hub landed order as unassigned; where a window is relayed, bound it with the permutation-invariant relay band, and where none is relayed, say NIC - never borrow a prior wave's leg band as a timestamp.** | Wave-50: no window relayed (tier B absent), per-row hub seconds NIC (`burst/supervisor.py:102-106`); comparator band [126,208] s from waves 33/39/46/47/49 (`studies/git17-verdict-cluster-timing-wave49-1214.md:85`, 2026-12-15) prices alignment only. Committer order is a labelled proxy, never hub order (2026-12-15). |
| 4 | **Keep dispatch and landed clocks separate; stamp each row with its fill cohort and report cohort contiguity, never a position as a seat verdict.** | Refill train 01:02:13-24Z: 8 branch refs, gaps 1,2,1,2,2,1,2 s, span 11 s, seat attribution NIC 7/8 (tips = HEAD `a2009ec`); landed train seat tau -0.378, adjacent 4/9; land->refill lag 1077 s (commit clock); multi-row cohorts contiguous 1/3 (2026-12-15). |
| 5 (REJECTED) | **Enforce oldest-first / youngest-first / seat-drain order, merge proxy age into READY age, or impute a hub window from prior waves.** | Ages 2202-8553 s (3.88x) with youngest at position 9 and oldest at position 10 (adjacent); filed +0.111 vs age-asc +0.091 vs seat -0.378 in one batch; true READY seconds NIC (`burst/supervisor.py:102-106`); proxy age clusters by filed cohort within 9-16 s, construction-confounded; no wave-50 window relayed to align. |

Winner: rule 1. It is the only reading that recovers this batch from in-clone records when the hub side relays nothing, and it names the batch by a checkable seat-set match instead of by position or by a fabricated window. Rules 2-4 are its reporting discipline.

Measurable check for the winner (DONE WHEN for its follow-up): at the next brief zero-open seat list, the lander/retro output scans first-parent git for the contiguous train whose seats match the list exactly, prints per train `n, span, gaps, median gap, cohort stamps, contiguity x/n, hub window relayed y/n, relay band (same-order vs permutation extrema) or NIC, READY-age readable x/n`, flags `hub order: unassigned`, and a recomputation from git at that HEAD reproduces the committer table exactly.

## Limits / unscanned scope

- **True READY->LANDED per row is NIC for this batch.** Per-row READY/FIX/LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-15), so Clock A order and true READY-age order are untested. Filed (tier D) and proxy age (Clock P, construction-confounded) are the only per-row clocks measured.
- **Hub LANDED window and order are NIC - not relayed, not in clone.** The brief gives probe counts and a scoped-landed floor (>=1914, tier B) but no wave-50 hub window and no "n new since <timestamp>" anchor, so no relay band (same-order or permutation-invariant) is computable. The [126,208] s dated-wave band is cited as a comparator only; applying it to fabricate wave-50 hub seconds (~00:46:23-00:47:44Z) is rejected in rule 3/5. Committer order is quoted only as a labelled proxy.
- **Builder-tip clock is 0/10.** `git log --all --grep=<row>` finds exactly one commit per row - its squash - and no local or remote `burst/t_<row>` ref exists for any wave-50 row in this clone (measured 2026-12-15), so no pre-landing builder tip is readable. A tip whose subject carries neither the row id nor a ref in this clone would be missed; unscanned.
- **Refill train is partial and seat-NIC: 8/10 allocated.** Eight cycle469 branch names filed 01:02:13Z-01:02:24Z exist locally (tips all = HEAD `a2009ec`, no seat subject); seat attribution is readable only for this row (git23, from the brief). The remaining 2 allocated seats have no local ref at this freeze - unscanned, not asserted absent, late, or seat-ordered. No seat-ascending rate is claimed for wave-50 refill.
- **The wave-49 comparator row is computed here, tier M/D.** Its taus (+0.462 age-asc etc.) derive from the land table at `studies/git17-verdict-cluster-timing-wave49-1214.md:44-58` (2026-12-15) plus row-id decode; no separate wave-49 ordering study exists in-clone (measured 2026-12-15). If a sibling allocation later measures wave-49 ordering by another clock, that reading supersedes this comparator row only.
- **n=10 is one train on one morning (2026-12-15).** Cohort taus rest on 45 pairs; one flip moves a tau by 0.044. The claim is the joint null across keys and waves, not any individual reading.
- **Filed decode is tier D.** Ages inherit any row-id decode error; the cohort split is corroborated by the fill tags in the landing subjects themselves, but per-row decode is not independently hub-verified in-clone.
- **Cycle-asc tau crosses fill generations.** The +0.053 cycle reading compares cycle numbers across different fillN generations (fill3-cycle455 vs fill5-cycle464); it is reported as a predecessor-form key, not as a dispatch law.
- **Sibling readings are separate allocations, cited not duplicated.** The other nine cycle469 wave-50 studies (git4, git6, git21, git22, git24, git25, git26, git29, git30) measure their own clocks (cycle time, FIX paths, pace, squash share, recovery); this file measures ordering only. Sibling wave-49 cluster studies are comparators above, not duplicated.
- **Wave slice only.** No lineage, day or era re-census was run (allocation: gap-only, wave slice only). The brief's do_not_repeat note records no veto.
- **No wave-50 lander unscanned.** The burst lander implementation is not in this repo; `superleader/landing_queue.py` (enqueue appends :371-378, dequeue `pop(0)` :480, no sort in module) is the in-repo stored-order mechanism only. Whether the external lander sorts by a key this clone cannot see is unscanned.
- **No claim, no READY, no seat score.** The clone carries no claim clock, READY second, or seat-score field (`burst/supervisor.py:102-106`), so a seat-speed versus queue-position comparison cannot be tested; rules 1-4 are reporting discipline, not a proven speed law.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill10 cycle469, allocation git23 verdict-wave50-ordering): seats emptied git4,6,21,22,23,24,25,26,29,30 (limit100-verified); probe claimed34/todo8/blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open git4,6,21,22,23,24,25,26,29,30; scoped landed >=1914; no hub window relayed | 2026-12-15 | tool (row brief) | Batch seat list, probe, hub-window absence |
| S2 | `git log --first-parent` at HEAD `a2009ec` (committer 2026-12-15T01:00:15Z / 2026-12-14T20:00:15-05:00): 10 contiguous row-commits 00:43:57-00:44:16Z (`498fe41`,`f4094fa`,`b71d36c`,`020435b`,`c7547be`,`aca45f2`,`9877b5d`,`cc80da8`,`cda363d`,`34dee8a`), author==committer 10/10, isolation gaps 889 s / 867 s (`9f8ddf0` 00:29:08Z, `f6dfc33` 00:58:43Z) | 2026-12-15 | tool (git measurement) | All tier-M times, gaps, cohort split |
| S3 | `git log --all` at HEAD `a2009ec`: `git log --all --grep=wave50` / `--grep=wave-50` (case-insensitive) -> 0 lines; `git log --all --grep=<row>` for all 10 row ids -> exactly one commit each (the squash); no `burst/t_<row>` ref (local or remote) for any wave-50 row; local refill refs `burst/t_261215010213d1f1dc`, `...010214971df4`, `...010216738059`, `...010217b5b165`, `...010219e94a17`, `...0102218ddbab`, `...01022264f4da`, `...0102243aa2ad` all pointing at `a2009ec` | 2026-12-15 | tool (git measurement) | No hub-window subject, builder-tip NIC 10/10, refill train scope |
| S4 | Row-id decode for the 10 batch rows and the 8 cycle469 refill branch names (tier D; e.g. `t_261215010216738059` -> 2026-12-15T01:02:16Z) | 2026-12-15 | tool (decode) | Filed times, proxy ages, refill train |
| S5 | `studies/git23-verdict-wave45-ordering-1214.md` (2026-12-15; wave-45 n=12 train 23:13:45-23:14:46Z 2026-12-14, hub 23:17:13-45Z, relay extrema 147-240 s :107-117, taus :80-86, refill train :119-132) and `studies/git23-verdict-wave30-ordering-1214.md` (2026-12-14; wave-30 n=7, relay 176-178 s, taus :70-72) | 2026-12-15 | method | Predecessor method, relay comparator, refill comparator |
| S6 | `studies/git17-verdict-cluster-timing-wave49-1214.md` (2026-12-15; wave-49 land table :44-58, hub window :31, leg [128,184] s :79-85, [126,208] s band :85,150, rhythm :119-126, naming discipline :33,163) | 2026-12-15 | method | Wave-49 comparator row, leg band, rhythm, naming rule |
| S7 | `studies/git31-verdict-cluster-timing-wave47-1214.md` (2026-12-15; wave-47 leg [143,167] s, wave-46 replicate [152,208] s, via `studies/git17-verdict-cluster-timing-wave49-1214.md:66-73,111-112`) and `studies/git23-verdict-wave7-ordering-1214.md` / `studies/git23-verdict-wave20-ordering-1214.md` (both 2026-12-14) | 2026-12-15 | method | Leg-band precedent, cross-wave comparators |
| S8 | `studies/git35-verdict-wave28-ordering-1214.md` (2026-12-14; wave-28 n=16, filed +0.083, seat +0.333) and `studies/git47-verdict-wave32-ordering-1214.md` (2026-12-14; wave-32 n=8, filed +0.643, seat +0.143) and `studies/git43-verdict-wave34-ordering-1214.md` (2026-12-14; wave-34 n=3, filed -1.000) | 2026-12-14 | method | Cross-wave comparators |
| S9 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; wave-2 train n=14: filed -0.209, age-desc -0.511, seat tau +0.055, asserts :387-391; proxy discipline :128-134) | 2026-12-14 | method | Cross-wave comparator, tau formula, proxy-label discipline |
| S10 | `burst/supervisor.py` (`notes_of` drops event `at`, :102-106) and `superleader/ready_note.py` (READY :96-97, LANDED :98-99, FIX :102-103, `parse` fills branch+sha :107,:122-128), read 2026-12-15; `superleader/landing_queue.py` (enqueue appends :371-378, dequeue `pop(0)` :480, no sort in module), read 2026-12-15 | 2026-12-15 | tool | Why true READY/LANDED seconds are NIC; verdict vocabulary; stored-order mechanism |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; present in `tools/`, `tools/test_study_door.py` absent, measured 2026-12-15) | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S11 = 11 dated sources; 2 dated 2026-12-14 (S8, S9) and 9 dated 2026-12-15 (S1-S7, S10, S11) - all inside the 60-day tool threshold at reference date 2026-12-15. The cluster rule itself originates in `studies/lander-wave-batching-1210.md` (2026-12-11) via S6, also inside threshold.

## CHECK

Brief CHECK: `test -f studies/git23-verdict-wave50-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-verdict-wave50-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git23-verdict-wave50-ordering-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git23-verdict-wave50-ordering-1214.md`; the harness `opencode.json` edit is restored and never staged.

CHECK output (measured, not claimed; checker sub-agent run, 2026-12-15, in this worktree):

- Brief CHECK: exit 0; dated-line count 72 at the checker run, 73 with this block (checker sub-agent run, 2026-12-15); `python3 -m pytest -q` last line `5727 passed, 4 skipped, 409 xfailed in 159.55s (0:02:39)`.
- Freshness: exit 0; output `studies/git23-verdict-wave50-ordering-1214.md: dated=31 oldest=2026-12-11 reference=2026-12-15`, no STALE line (oldest date is the 2026-12-11 `studies/lander-wave-batching-1210.md` citation inside S-source tally, inside the 60-day tool threshold).
- Independent git re-verification at HEAD `a2009ec` (checker sub-agent, same run): 10 first-parent row-commits 00:43:57-00:44:16Z with seats git30, git23, git22, git29, git21, git24, git26, git25, git4, git6 in that order and exactly this study's shas; span 19 s, gaps 4,2,2,2,2,2,2,1,2 (median 2, mean 2.1111); isolation `9f8ddf0` 00:29:08Z (889 s) and `f6dfc33` 00:58:43Z (867 s); 1 commit per row id for all 10 ids (tips NIC 10/10); author == committer 10/10; `wave50`/`wave-50` subject grep 0 lines.
- `git status --porcelain` before restore, verbatim: ` M opencode.json` (pre-existing harness session config, present before this row's first edit) and `?? studies/git23-verdict-wave50-ordering-1214.md`; `opencode.json` is restored before commit and never staged, so the committed diff is this study file only.

## FILES

studies/git23-verdict-wave50-ordering-1214.md (new, only changed file)

---

*Study conducted 2026-12-15 on the 2026-12-15 wave-50 batch, reference date 2026-12-15.*
