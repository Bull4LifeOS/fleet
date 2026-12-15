# git35 verdict-wave52-ordering 1214: verdict ordering inside the wave-52 landing batch (git train 2026-12-15T01:13:43-01:14:04Z, hub window 2026-12-15T01:16:12-01:16:26Z, 6 rows)

Study date: 2026-12-15

Slug: `git35-verdict-wave52-ordering-1214` · Seat: git35 · This row: `t_261215012215674ce8` (SL-GOAL fill6 cycle471; allocation git35 verdict-wave52-ordering; filed 2026-12-15T01:22:15Z by row-id decode, tier D) · Scope: for the 6 rows whose seats the brief lists as emptied when they landed git at 2026-12-15T01:16:12-26Z (git32, git35, git36, git37, git38, git39; proofs PASS, tier B), analyze the ordering inside the wave-52 batch: what predicts a row's landed position - true READY age, filed time, seat, dispatch cohort, or the brief's first/second-cohort (wave52 / wave52b) split - and which reporting rule keeps a queue position from being read as a seat-speed verdict. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git35-verdict-wave52-ordering-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `test -e studies/git35-verdict-wave52-ordering-1214.md` -> ABSENT; `git log --all --oneline -- studies/git35-verdict-wave52-ordering-1214.md` -> 0 lines; no file in `studies/` carries the slug `verdict-wave52-ordering` and `git log --all --grep=wave52` / `--grep=wave-52` (case-insensitive) -> 0 lines (the cycle471 sibling wave-52 studies for git32, git36, git37, git38, git39 are separate allocations, cited not duplicated). The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-52 batch (6 rows; seats git32, git35, git36, git37, git38, git39 emptied at hub 2026-12-15T01:16:12-26Z, proofs PASS, tier B; git train measured 2026-12-15T01:13:43-01:14:04Z, tier M), what orders a row's landed position - true READY age, filed time, seat, dispatch cohort, or the a/b cohort split - and how must the fleet report that order so a queue slot is never quoted as a seat verdict? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The method, clock tiers and cross-wave null discipline are owned by this seat's predecessors `studies/git35-verdict-wave28-ordering-1214.md` (2026-12-14; wave-28 n=16, filed +0.083 / seat +0.333) and `studies/git35-verdict-wave43-ordering-1214.md` (2026-12-14), and by the latest ordering read `studies/git23-verdict-wave50-ordering-1214.md` (2026-12-15; wave-50 n=10 train 00:43:57-00:44:16Z, filed +0.111 / age-asc +0.091 / seat -0.378, hub window not relayed), with the wave-51 train priced in `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15; wave-51 train 00:58:43-01:00:15Z n=25, hub 01:02:25-01:03:16Z). Gap owned here: the wave-52 batch measured in-clone - 6 first-parent squashes at 01:13:43-01:14:04Z whose seats are exactly the brief's 6 - including the first ordering read of a batch the brief splits into a first cohort (git32, git35, git36, git37) and a second cohort labelled wave52b (git38, git39), and the first in this series with a hub window relayed for a batch this small (n=6, 15 pairs).
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `0497e03` (committer 2026-12-15T01:43:42Z, from 2026-12-14T20:43:42-05:00): first-parent `git log` gives 6 contiguous row-commits 01:13:43-01:14:04Z on 2026-12-15 whose seats are exactly the brief's 6 (tier M); author time == committer time 6/6 (tier M); filed times decode from row ids (tier D); probe mix (claimed19/todo27/blocked15), doubles list, zero-open seat list, hub window 01:16:12-26Z with proofs PASS, and scoped landed >=1943 are tier B (this row's brief, cycle471). Per-row READY/FIX/LANDED note seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops the event `at`); builder tips are NIC 6/6 (`git log --all --grep=<row>` finds exactly one commit per row - its squash; no `burst/t_<row>` ref exists for any wave-52 row in this clone, measured 2026-12-15).
- **PLAN:** (1) stand-down above; (2) fix the batch as the 6 contiguous first-parent row-commits at 01:13:43-01:14:04Z and verify seat-set match against the brief's emptied list and isolation on both sides; (3) tabulate per-row filed (D), commit (M), proxy age, seat, fill cohort and a/b cohort; (4) concordance of filed-asc / proxy-age-asc / seat-asc / cycle-asc against committer order for the whole train, each a/b sub-slice, position halves and drop-one sensitivity; (5) hub relay bound from the brief's window (same-order legs and permutation-invariant extrema); (6) measure the refill train (tier D branch names) as the separate dispatch clock; (7) reconcile against waves 2/7/20/28/30/32/34/45/49/50 (cited) and wave-51 (computed here from the in-clone train); (8) ranked recipe by deciding numbers; (9) brief CHECK + freshness + full suite via checker sub-agent; (10) commit only this file by explicit path, harness `opencode.json` restored and never staged.
- **DONE-10/10:** (1) file exists with question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope; (2) >=5 dated citations, all 2026-12-14/15 inside the 60-day tool threshold at reference date 2026-12-15; (3) the committed diff is this one new study file only - `git status --porcelain` before restore lists it plus the pre-existing harness `opencode.json` modification, which is restored before commit and never staged; (4) brief CHECK exit 0 and `python3 -m pytest -q` green with its last line recorded; (5) every number traces to a named commit sha + committer time, a row id + decode, or a dated cited source - nothing imputed.

Form note: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds `study_freshness_check.py` only), so no door pass is claimed and FIRST-GO is discharged by this embedded note, as in the seat's landed wave-28 study (2026-12-14).

## Question

For the 6 rows the brief lists as having emptied seats git32, git35, git36, git37, git38, git39 when they landed at hub 2026-12-15T01:16:12-26Z (proofs PASS, tier B; probe claimed19/todo27/blocked15, scoped landed >=1943, all tier B, 2026-12-15) - what predicts a row's position inside the batch: a verdict signal (true READY age, oldest first?), filed time, seat, dispatch cohort, or the brief's a/b split (first cohort git32/35/36/37, second cohort labelled wave52b git38/39)? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, READY/LANDED parsed with branch+sha at :107,:122-128, re-read 2026-12-15); a git commit exists iff the row LANDED, so the git clock times LANDED verdicts only. Bands, fixed before results (2026-12-14/15, predecessor bands): dispatch cohort (fill cohort from each landing subject; filed cohort from row-id decode), age bands (fresh <20 min, carried 20-60 min, old 1-5 h, ancient >5 h), cluster = maximal run with successive gaps <=120 s (`studies/lander-wave-batching-1210.md` rule via `studies/git17-verdict-cluster-timing-wave49-1214.md:25`, 2026-12-15).

## Method

Five clocks plus two bounds, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Batch definition (tier M + B):** the 6 contiguous first-parent row-commits 2026-12-15T01:13:43-01:14:04Z at HEAD `0497e03` whose seats are exactly the brief's emptied list (git32, git35, git36, git37, git38, git39). Named wave-52 by that seat-set match plus the brief's allocation, never by train position alone (the wave-49 discipline, `studies/git17-verdict-cluster-timing-wave49-1214.md:33,163`, 2026-12-15). Isolation: previous first-parent commit `a2009ec` (git33, last wave-51 train commit) 01:00:15Z (808 s before), next `0a77b76` (git30, first commit of the following train) 01:28:40Z (876 s after the train). No commit subject in this clone names a wave-52 hub window (measured 2026-12-15: `git log --all --grep=wave52` and `--grep=wave-52`, case-insensitive, 0 lines).
- **Committer order (tier M, primary):** first-parent committer time of the 6 squashes. The only measured per-row order in-clone; used as a proxy for landed (judge) order, labelled as such - the git2 discipline (`tests/test_git2_batch_landed_order_1214.py:128-134`, 2026-12-14, via `studies/git23-verdict-wave50-ordering-1214.md:30`). Author time == committer time 6/6, so the committer clock is the lander's squash time, not a builder clock.
- **Filed time (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC. Corroborated by the fill tags in the landing subjects (fill9-cycle460, fill15-cycle458, fill6-cycle466).
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper bound for true READY age (it contains claim+build legs), never labelled READY age itself.
- **Builder-branch tip time (Clock B):** committer time of the final branch-tip commit naming the row (`git log --all --grep=<row>`). NIC for 6/6 rows: for every row the only object naming it is its own squash, and no `refs/heads/burst/t_<row>` or `refs/remotes/origin/burst/t_<row>` ref exists for any wave-52 row (measured 2026-12-15).
- **True READY->LANDED (Clock A):** NIC for this batch - per-row READY and LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-15). Hub LANDED exists only as the brief's aggregate window (tier B): 01:16:12-26Z, 14 s span, proofs PASS.
- **Order measure:** pairwise concordance inside the set (earlier-landed should carry the smaller key for filed/age/seat/cycle asc). At n=6 there are 15 pairs; tau = (conc-disc)/(conc+disc) over non-tie pairs, plus adjacent-pair monotonicity, a/b sub-slices, position halves, and drop-one sensitivity. The wave-51 comparator (n=25, 300 pairs) is computed here by the identical code from the in-clone wave-51 train (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:15`, 2026-12-15).
- **Relay bound:** same-order legs (hub start minus train start, hub end minus train end) and the permutation-invariant extrema (hub start minus train end .. hub end minus train start), the dated-wave form of `studies/git17-verdict-cluster-timing-wave49-1214.md:85` (2026-12-15). Per-row hub order stays unassigned: the aggregate window cannot place any single row's hub second.
- **Dispatch clock:** filed times (D) of the cycle471 replacement rows that refilled the emptied seats (this row filed 01:22:15Z; sibling row ids read from local branch names), measured as the only ordering clock fully readable for the refill side of wave-52.

## Results

### Batch rows in committer order (tier M/D/B, measured 2026-12-15, HEAD `0497e03`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Cohort / lane |
|---:|---|---|---|---|---:|---|
| 1 | git37 | t_261214231243ec37b8 | 2026-12-14T23:12:43Z | 2026-12-15T01:13:43Z `596ae72` | 7260 | fill9-cycle460 / verdict-cluster-timing-wave44 (a) |
| 2 | git39 | t_261214225406c17527 | 2026-12-14T22:54:06Z | 01:13:46Z `6dddd25` | 8380 | fill15-cycle458 / verdict-cluster-timing-wave43 (b) |
| 3 | git38 | t_261214231245a70338 | 2026-12-14T23:12:45Z | 01:13:55Z `a83ba85` | 7270 | fill9-cycle460 / verdict-wave44-ordering (b) |
| 4 | git32 | t_261215002725fdb247 | 2026-12-15T00:27:25Z | 01:13:58Z `e118f3e` | 2793 | fill6-cycle466 / fix-landed-recovery-wave48 (a) |
| 5 | git36 | t_261214231241be4854 | 2026-12-14T23:12:41Z | 01:14:01Z `ade2861` | 7280 | fill9-cycle460 / fix-landed-recovery-wave44 (a) |
| 6 | git35 | t_261214225405cc1633 | 2026-12-14T22:54:05Z | 01:14:04Z `5cd2387` | 8399 | fill15-cycle458 / verdict-wave43-ordering (a) |

Batch shape (2026-12-15): a single 21 s train, 01:13:43-01:14:04Z, adjacent gaps 3,9,3,3,3 s (median 3.0 s, mean 4.2 s); one cluster at the <=120 s rule (max gap 9 s), so no straggler leg. The train is isolated by 808 s before and 876 s after - the same ~880 s inter-train rhythm as waves 49->50->51 (`studies/git23-verdict-wave50-ordering-1214.md:56`, 2026-12-15).

Proxy ages (2026-12-15): median 7275.0 s (121.3 min), mean 6897.0 s, range 2793-8399 s (3.01x). Age bands: old 1-5 h 5/6, carried 20-60 min 1/6 (git32, 2793 s = 46.6 min), fresh 0/6, ancient 0/6. The youngest row (git32, 2793 s) lands at position 4 - neither first (youngest-first) nor last (oldest-first would also put the 8399 s git35 first; it lands last). Filed times span 5600 s (2026-12-14T22:54:05Z-2026-12-15T00:27:25Z, 93.3 min) against a 21 s train.

### Cohort blocks: 0 of 2 multi-row cohorts contiguous; a/b cohorts interleaved (2026-12-15)

| Cohort (fill tag in subject) | n | Rows | Landed positions | Median proxy age (s) | Contiguous? |
|---|---:|---|---:|---:|---|
| fill9-cycle460 | 3 | git37, git38, git36 | 1, 3, 5 | 7270 | no (span 5) |
| fill15-cycle458 | 2 | git39, git35 | 2, 6 | 8389.5 | no (span 5) |
| fill6-cycle466 | 1 | git32 | 4 | 2793 (point) | - |
| **All** | **6** | - | 1-6 | **7275.0** | **0/2 multi-row cohorts** |

Proxy ages cluster almost perfectly by cohort (fill9: 7260, 7270, 7280 s - spread 20 s; fill15: 8380, 8399 s - spread 19 s) because each cohort was filed within 4 s and all commits fall in 21 s - proxy age here is filed-cohort arithmetic, not a per-row READY signal. The brief's a/b split (a = git32/35/36/37, b = git38/39, tier B) does not appear as a temporal split in-clone: the b seats land at positions 2 and 3, inside the a seats' positions 1, 4, 5, 6. Whatever the a/b labels encode externally (allocation grouping), the measured train is one undivided 21 s cluster; no second wave52b train exists in this clone (the next train at 01:28:40Z carries cycle469 seats, tier M).

### Concordance: does any key predict position? (2026-12-15)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tie | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|---:|
| Filed asc | wave-52 n=6 | 15 | 6 | 9 | 0 | -0.200 | 2/5 |
| Proxy age asc | wave-52 n=6 | 15 | 10 | 5 | 0 | +0.333 | 3/5 |
| Proxy age desc | wave-52 n=6 | 15 | 5 | 10 | 0 | -0.333 | 2/5 |
| Seat asc | wave-52 n=6 | 15 | 4 | 11 | 0 | -0.467 | 2/5 |
| Cycle asc | wave-52 n=6 | 15 | 5 | 6 | 4 | -0.091 | - |

No key predicts the batch. The largest whole-batch reading is seat-asc at -0.467 - and seat is the key whose sign flipped from +0.307 at wave-51 (next section) to -0.378 at wave-50, so a -0.467 here is within the observed sign-flip envelope, not an exception to it. At n=6 one pair flip moves tau by 0.133 (2/15); every reading above is within three flips of zero except seat (four flips).

Sub-slices and sensitivity (2026-12-15): within-a (git32/35/36/37, n=4, 6 pairs) filed -0.667 / age-asc +0.667 / seat -0.333; within-b (git38/39, n=2, 1 pair) filed +1.000 / age-asc -1.000 / seat -1.000 - opposite signs on filed and age-asc between two slices of the same 21 s train, at pair counts where one pair is the whole reading. Position halves: positions 1-3 filed +0.333 / age-asc +0.333 / seat +0.333; positions 4-6 filed -1.000 / age-asc +1.000 / seat +0.333 (n=3 each, 3 pairs). Drop-one: dropping git35 alone flips filed -0.200 -> +0.200 and zeroes age-asc (+0.333 -> 0.000); dropping git36 alone zeroes filed (-0.200 -> 0.000); dropping the youngest git32 moves age-asc to +0.600 and seat to -0.600. No key keeps its sign and magnitude across the slices of this one train.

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
| wave-49 | 13 | -0.308 | +0.462 (asc) | +0.077 | computed in `studies/git23-verdict-wave50-ordering-1214.md:99` (2026-12-15) |
| wave-50 | 10 | +0.111 | +0.091 (asc) | -0.378 | `studies/git23-verdict-wave50-ordering-1214.md:77-81` (2026-12-15) |
| wave-51 | 25 | -0.260 | +0.498 (asc) | +0.307 | computed here 2026-12-15 from the in-clone train (00:58:43-01:00:15Z; cycle tau -0.410) |
| **wave-52** | **6** | **-0.200** | **+0.333 (asc)** | **-0.467** | **this study, 2026-12-15** |

Every key flips sign across waves; no portable ordering law survives twelve measured batches. The wave-51 -> wave-52 step (~880 s cadence, one train apart) flips seat from +0.307 (300 pairs, the largest-n reading in the table) to -0.467 (15 pairs) while filed stays negative (-0.260 -> -0.200) and age-asc stays positive but shrinks (+0.498 -> +0.333). The joint null across keys and waves is the evidence, not any individual reading - and at n=6 the wave-52 readings individually carry almost no weight (one flip = 0.133).

### Hub pairing bound (2026-12-15): relayed window, per-row order unassigned

| Measure | Value | Tier |
|---|---|---|
| Hub window | 01:16:12-01:16:26Z (14 s span, proofs PASS) | B (brief, cycle471) |
| Commit train | 01:13:43-01:14:04Z (21 s span) | M (this worktree) |
| Same-order legs | 149 s (first-first), 142 s (last-last) | B+M |
| Permutation-invariant extrema | [128, 163] s | B+M |
| Dated-wave leg band (comparator) | [126,208] s across waves 33/39/46/47/49 | `studies/git17-verdict-cluster-timing-wave49-1214.md:85` (2026-12-15) |

Unlike wave-50 (no hub window relayed, relay NIC; `studies/git23-verdict-wave50-ordering-1214.md:104-114`, 2026-12-15), wave-52 arrives with a hub window, and its permutation-invariant relay band [128,163] s sits inside the dated [126,208] s band - the same relay shape at the band's low end. But the band is an aggregate bound only: per-row hub seconds are NIC in-clone (`burst/supervisor.py:102-106`), so hub LANDED order is unassigned and committer order must never be quoted as hub order. In particular, whether the hub received the b-cohort seats (git38, git39) after the a-cohort seats cannot be read from the aggregate window; the committer clock - the only per-row clock - interleaves them at positions 2-3.

### Refill train: the separate dispatch clock (tier D/M, measured 2026-12-15)

The 6 emptied seats were to be refilled by fill6-cycle471 (this row's brief allocates 6 replacement studies, tier B). Six local `burst/t_2612150122*` branch refs exist in this clone at HEAD `0497e03` (each tip = `0497e03`, committer 2026-12-15T01:43:42Z, so no seat subject is readable from any tip):

| Refill # | Row (branch name) | Filed (D) |
|---:|---|---|
| 1 | t_2612150122149719c5 | 2026-12-15T01:22:14Z |
| 2 | t_261215012215674ce8 (**this row**, git35 per brief) | 01:22:15Z |
| 3 | t_261215012217962bf2 | 01:22:17Z |
| 4 | t_2612150122191e0977 | 01:22:19Z |
| 5 | t_261215012220d5fd69 | 01:22:20Z |
| 6 | t_261215012222f2b77f | 01:22:22Z |

Filing gaps 1,2,2,1,2 s (median 2.0 s), span 8 s - the same dispatch-train shape as wave-50's refill (01:02:13-24Z, 11 s; `studies/git23-verdict-wave50-ordering-1214.md:131`, 2026-12-15), compressed to 6 rows. Land->refill lag: last commit 01:14:04Z -> first refill 01:22:14Z = 490 s on the commit clock (348 s from hub-window end 01:16:26Z, tier B). Seat attribution for 5/6 of these rows is NIC in this clone (branch tips carry no seat subject), so no seat-ascending rate can be computed for the wave-52 refill side - the same limit as wave-50.

## Findings

1. **The wave-52 batch is identifiable in-clone by seat-set match, and its a/b split is not a temporal split.** The 6 squashes at 01:13:43-01:14:04Z carry exactly the brief's 6 emptied seats, author == committer 6/6, isolated by 808 s / 876 s. The brief labels git38/git39 "second cohort" (wave52b), but in committer order they land at positions 2 and 3, between a-cohort seats at positions 1 and 4-6; no contiguous second slice and no second train exist in-clone. An a/b ordering claim would have to rest on hub seconds, which are NIC per row.
2. **No clock orders the batch; the joint null is the finding.** Filed -0.200, proxy-age-asc +0.333, seat -0.467, cycle -0.091 - mixed signs on 15 pairs, adjacent rates 2/5, 3/5, 2/5. Across waves 2/7/20/28/30/32/34/45/49/50/51/52 every key flips sign at least once; seat flips between the two most recent trains (+0.307 at wave-51 n=25, -0.467 at wave-52 n=6). A position inside a 21 s train is queue order, not a verdict.
3. **Cohort structure is mixed, and proxy age is cohort arithmetic - now including the a/b labels.** 0 of 2 multi-row fill cohorts land contiguously (fill9 at 1,3,5; fill15 at 2,6). Cohort proxy ages cluster within 19-20 s because filings were within 4 s and commits within 21 s - an age reading inside this train mostly re-measures the filed cohort, never a per-row READY age. The youngest row (git32, 2793 s, the only carried-band row) lands mid-train at position 4, refuting youngest-first and oldest-first in one row.
4. **Hub order is unassigned, but the relay band is computable and ordinary.** Hub window relayed (tier B): same-order legs 149 s / 142 s, permutation-invariant extrema [128,163] s, inside the dated [126,208] s band (waves 33/39/46/47/49). That prices the aggregate align­ment only; per-row hub seconds are dropped at `burst/supervisor.py:102-106`, so no row's hub position - and no a-then-b hub sequence - is readable. Committer order is a labelled proxy only.
5. **Dispatch and landed clocks are different clocks, and only one is seat-readable here.** The refill train (01:22:14-22Z, 6 branch names, span 8 s, median gap 2.0 s) is fully filed-readable but seat-NIC 5/6 in this clone; the landing train is seat-readable but reads seat tau -0.467. Land->refill lag is 490 s on the commit clock (348 s hub clock). Neither clock is a seat-speed signal; both are queue artifacts.
6. **Halves, sub-slices and single rows decide every reading at n=6, so report them, not a point tau.** Within-a filed -0.667 vs within-b filed +1.000 (one pair); halves filed +0.333 vs -1.000 on 3 pairs each; dropping git35 alone flips filed to +0.200. At n=6 (15 pairs, one flip = 0.133) any single-number order claim is an artifact of which slice is quoted.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Name a batch by seat-set match + isolation, then read the whole train - never by train position, by cohort label, or by a borrowed hub window.** For a brief emptied-seat list, scan first-parent git for the contiguous row-commit train whose seats are exactly that list, isolated by gaps on both sides, and report its n, span, gaps, cohort stamps, a/b positions and contiguity. Wave-52: train 01:13:43-01:14:04Z (M), n=6, 21 s, gaps 3,9,3,3,3 (median 3.0 s), seats = brief's 6 exactly, isolation 808 s / 876 s; b-labeled seats at positions 2-3 show the label is not a slice. |
| 2 | **Report order keys as a joint null across clocks, slices and waves, with halves and drop-one sensitivity, never as a per-key law - and never quote a sub-slice tau at n<=4 as a cohort law.** | Wave-52 whole train: filed -0.200 / age-asc +0.333 / seat -0.467 / cycle -0.091 (15 pairs); within-a filed -0.667 vs within-b +1.000 (1 pair); halves filed +0.333 vs -1.000; drop-git35 flips filed to +0.200; signs flip across waves 2/7/20/28/30/32/34/45/49/50/51/52 (2026-12-14/15). |
| 3 | **Quote hub landed order as unassigned; where a window is relayed, bound it with the permutation-invariant relay band.** | Wave-52: hub 01:16:12-26Z (B) vs train 01:13:43-01:14:04Z (M): same-order legs 149/142 s, extrema [128,163] s inside dated band [126,208] s (waves 33/39/46/47/49, `studies/git17-verdict-cluster-timing-wave49-1214.md:85`, 2026-12-15); per-row hub seconds NIC (`burst/supervisor.py:102-106`). Committer order is a labelled proxy, never hub order (2026-12-15). |
| 4 | **Keep dispatch and landed clocks separate; stamp each row with its fill cohort and report cohort contiguity, never a position as a seat verdict.** | Refill train 01:22:14-22Z: 6 branch refs, gaps 1,2,2,1,2 s, span 8 s, seat attribution NIC 5/6 (tips = HEAD `0497e03`); landed train seat tau -0.467, adjacent 2/5; land->refill lag 490 s (commit clock) / 348 s (hub clock); multi-row cohorts contiguous 0/2 (2026-12-15). |
| 5 (REJECTED) | **Enforce oldest-first / youngest-first / seat-drain / a-then-b order, merge proxy age into READY age, or read b-cohort labels as landing slices.** | Ages 2793-8399 s (3.01x) with youngest at position 4 (mid-train) and oldest at position 6; filed -0.200 vs age-asc +0.333 vs seat -0.467 in one batch; b seats at committer positions 2-3, interleaved with a seats 1,4,5,6; true READY seconds NIC (`burst/supervisor.py:102-106`); proxy age clusters by filed cohort within 19-20 s, construction-confounded (2026-12-15). |

Winner: rule 1. It recovers this batch from in-clone records when the only hub evidence is an aggregate window, and it exposes the a/b split as allocation labels rather than landing slices - the one structural fact about wave-52 that a position-first or label-first reading would have gotten wrong. Rules 2-4 are its reporting discipline.

Measurable check for the winner (DONE WHEN for its follow-up): at the next brief emptied-seat list, the lander/retro output scans first-parent git for the contiguous train whose seats match the list exactly, prints per train `n, span, gaps, median gap, cohort stamps, a/b positions, contiguity x/n, hub window relayed y/n, relay band (same-order vs permutation extrema) or NIC, READY-age readable x/n`, flags `hub order: unassigned`, and a recomputation from git at that HEAD reproduces the committer table exactly.

## Limits / unscanned scope

- **True READY->LANDED per row is NIC for this batch.** Per-row READY/FIX/LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-15), so Clock A order and true READY-age order are untested. Filed (tier D) and proxy age (Clock P, construction-confounded) are the only per-row clocks measured.
- **Hub LANDED order is NIC - only the aggregate window is relayed.** The brief gives the window (01:16:12-26Z, proofs PASS, tier B) and a scoped-landed floor (>=1943) but no per-row hub seconds, so no same-order relay leg per row and no hub-order concordance is computable; the [128,163] s band is permutation-invariant by construction. Whether hub receipt followed the a/b labels is externally encoded if at all; unscanned and unreadable in-clone.
- **The a/b cohort definition is tier B only.** "First cohort" (git32/35/36/37) and "second cohort / wave52b" (git38/39) come from this brief's allocation; no in-clone record defines the split, and the measured train contradicts it as a temporal slice. If the split encodes an external dispatch or hub fact, that fact is NIC here; this study reports the labels as brief annotations, tested against the committer clock and rejected as slices.
- **Builder-tip clock is 0/6.** `git log --all --grep=<row>` finds exactly one commit per row - its squash - and no local or remote `burst/t_<row>` ref exists for any wave-52 row in this clone (measured 2026-12-15), so no pre-landing builder tip is readable. A tip whose subject carries neither the row id nor a ref in this clone would be missed; unscanned.
- **Refill train is complete by branch count but seat-NIC: 6/6 branches, 1/6 seat-attributed.** Six cycle471 branch names filed 01:22:14Z-01:22:22Z exist locally (tips all = HEAD `0497e03`, no seat subject); seat attribution is readable only for this row (git35, from the brief). No seat-ascending rate is claimed for wave-52 refill.
- **The wave-51 comparator row is computed here, tier M/D.** Its taus (-0.260 filed, +0.498 age-asc, +0.307 seat, -0.410 cycle; n=25, 300 pairs) derive from the in-clone train at `studies/git28-seat-claim-age-distribution-wave51b-1214.md:15` (2026-12-15) plus row-id decode, by the same concordance code as wave-52. No `verdict-wave51-ordering` study exists in-clone (measured 2026-12-15: only the wave51b claim-age file), so nothing is duplicated; if a sibling later measures wave-51 ordering by another clock, that reading supersedes this comparator row only.
- **n=6 is one small train on one morning (2026-12-15).** Cohort taus rest on 15 pairs; one flip moves a tau by 0.133, and the b sub-slice rests on 1 pair. The claim is the joint null across keys, slices and waves, not any individual reading.
- **Filed decode is tier D.** Ages inherit any row-id decode error; the cohort split is corroborated by the fill tags in the landing subjects themselves, but per-row decode is not independently hub-verified in-clone.
- **Cycle-asc tau crosses fill generations.** The -0.091 cycle reading compares cycle numbers across different fillN generations (fill6-cycle466 vs fill15-cycle458); it is reported as a predecessor-form key, not as a dispatch law.
- **Sibling readings are separate allocations, cited not duplicated.** The other five cycle471 wave-52 studies (git32 fix-landed-recovery, git36 fix-to-landed, git37 cluster-timing, git38 wave52b ordering, git39 wave52b cluster-timing) measure their own clocks (FIX paths, cluster timing, pace); this file measures ordering only, whole-train plus the a/b sub-slices the brief names. Git38's wave52b ordering allocation overlaps this file's within-b slice by construction (n=2, 1 pair); the whole-train reading here is the gap this seat owns.
- **Wave slice only.** No lineage, day or era re-census was run (allocation: gap-only, wave slice only). The brief's do_not_repeat note records no veto.
- **No wave-52 lander unscanned.** The burst lander implementation is not in this repo; `superleader/landing_queue.py` (enqueue appends `:371`, dequeue `pop(0)` `:480`, no sort in module) is the in-repo stored-order mechanism only. Whether the external lander sorts by a key this clone cannot see is unscanned.
- **No claim, no READY, no seat score.** The clone carries no claim clock, READY second, or seat-score field (`burst/supervisor.py:102-106`), so a seat-speed versus queue-position comparison cannot be tested; rules 1-4 are reporting discipline, not a proven speed law.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill6 cycle471, allocation git35 verdict-wave52-ordering): 6 rows landed git at 2026-12-15T01:16:12-26Z (git32,35,36,37,38,39; proofs PASS); probe claimed19/todo27/blocked15; doubles git1,2,3,9,10,13,14,16,19,21,24,27,34,40,42; zero-open git32,35,36,37,38,39; scoped landed >=1943; a/b allocation (git38 verdict-wave52b-ordering, git39 verdict-cluster-timing-wave52b) | 2026-12-15 | tool (row brief) | Batch seat list, hub window, probe, a/b labels |
| S2 | `git log --first-parent` at HEAD `0497e03` (committer 2026-12-15T01:43:42Z / 2026-12-14T20:43:42-05:00): 6 contiguous row-commits 01:13:43-01:14:04Z (`596ae72`,`6dddd25`,`a83ba85`,`e118f3e`,`ade2861`,`5cd2387`), author==committer 6/6, isolation gaps 808 s / 876 s (`a2009ec` 01:00:15Z, `0a77b76` 01:28:40Z); wave-51 train 00:58:43-01:00:15Z n=25 measured by the same scan | 2026-12-15 | tool (git measurement) | All tier-M times, gaps, cohort split, wave-51 comparator |
| S3 | `git log --all` at HEAD `0497e03`: `git log --all --grep=wave52` / `--grep=wave-52` (case-insensitive) -> 0 lines; `git log --all --grep=<row>` for all 6 row ids -> exactly one commit each (the squash); no `burst/t_<row>` ref (local or remote) for any wave-52 row; local refill refs `burst/t_2612150122149719c5`, `...012215674ce8`, `...012217962bf2`, `...0122191e0977`, `...012220d5fd69`, `...012222f2b77f` all pointing at `0497e03` | 2026-12-15 | tool (git measurement) | No hub-window subject, builder-tip NIC 6/6, refill train scope |
| S4 | Row-id decode for the 6 batch rows and the 6 cycle471 refill branch names (tier D; e.g. `t_261215012215674ce8` -> 2026-12-15T01:22:15Z) | 2026-12-15 | tool (decode) | Filed times, proxy ages, refill train |
| S5 | `studies/git23-verdict-wave50-ordering-1214.md` (2026-12-15; wave-50 n=10 train 00:43:57-00:44:16Z, hub window not relayed, taus :77-81, cross-wave table :89-102, refill train :118-131, relay NIC :104-114) and `studies/git23-verdict-wave45-ordering-1214.md` (2026-12-15; wave-45 n=12, taus :80-86) | 2026-12-15 | method | Predecessor method, cross-wave comparators, refill comparator |
| S6 | `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15; wave-51 train 00:58:43-01:00:15Z n=25 at `a2009ec` :15, hub window 01:02:25-01:03:16Z tier B :3) | 2026-12-15 | method | Wave-51 train identification for the comparator row |
| S7 | `studies/git35-verdict-wave28-ordering-1214.md` (2026-12-14; wave-28 n=16, filed +0.083, seat +0.333) and `studies/git35-verdict-wave43-ordering-1214.md` (2026-12-14) | 2026-12-14 | method | Same-seat predecessors, cross-wave comparators |
| S8 | `studies/git17-verdict-cluster-timing-wave49-1214.md` (2026-12-15; wave-49 land table :44-58, hub window :31, leg [128,184] s :79-85, [126,208] s band :85,150, rhythm :119-126, naming discipline :33,163, cluster rule :25) | 2026-12-15 | method | Leg band, rhythm, naming rule, cluster rule |
| S9 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; wave-2 train n=14: filed -0.209, age-desc -0.511, seat tau +0.055, asserts :387-391; proxy discipline :128-134) | 2026-12-14 | method | Cross-wave comparator, tau formula, proxy-label discipline |
| S10 | `burst/supervisor.py` (`notes_of` drops event `at`, :102-106) and `superleader/ready_note.py` (READY :96-97, LANDED :98-99, FIX :102-103, `parse` fills branch+sha :107,:122-128), re-read 2026-12-15; `superleader/landing_queue.py` (enqueue :371, dequeue `pop(0)` :480), re-read 2026-12-15 | 2026-12-15 | tool | Why true READY/LANDED seconds are NIC; verdict vocabulary; stored-order mechanism |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; present in `tools/`, `tools/test_study_door.py` absent, measured 2026-12-15) | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S11 = 11 dated sources; 2 dated 2026-12-14 (S7, S9) and 9 dated 2026-12-15 (S1-S6, S8, S10, S11) - all inside the 60-day tool threshold at reference date 2026-12-15. The cluster rule itself originates in `studies/lander-wave-batching-1210.md` (2026-12-11) via S8, also inside threshold.

## CHECK

Brief CHECK: `test -f studies/git35-verdict-wave52-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-verdict-wave52-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git35-verdict-wave52-ordering-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git35-verdict-wave52-ordering-1214.md`; the harness `opencode.json` edit is restored and never staged.

CHECK output (measured, not claimed; checker sub-agent run, 2026-12-15, in this worktree):

- Brief CHECK: exit 0; dated-line count 71 at the checker run (more with this block); `python3 -m pytest -q` last line `5727 passed, 4 skipped, 409 xfailed in 116.78s (0:01:56)`.
- Freshness: exit 0; output `studies/git35-verdict-wave52-ordering-1214.md: dated=29 oldest=2026-12-11 reference=2026-12-15`, no STALE line (oldest date is the 2026-12-11 `studies/lander-wave-batching-1210.md` citation inside the S-source tally, inside the 60-day tool threshold).
- Independent git re-verification at HEAD `0497e03` (checker sub-agent, same run): 6 first-parent row-commits 01:13:43-01:14:04Z with seats git37, git39, git38, git32, git36, git35 in that order and exactly this study's shas; span 21 s, gaps 3,9,3,3,3 (median 3, mean 4.2); isolation `a2009ec` 01:00:15Z (808 s) and `0a77b76` 01:28:40Z (876 s); 1 commit per row id for all 6 ids (tips NIC 6/6); author == committer 6/6; `wave52`/`wave-52` subject grep 0 lines.
- `git status --porcelain` before restore, verbatim: ` M opencode.json` (pre-existing harness session config, present before this row's first edit) and `?? studies/git35-verdict-wave52-ordering-1214.md`; `opencode.json` is restored before commit and never staged, so the committed diff is this study file only.

## FILES

studies/git35-verdict-wave52-ordering-1214.md (new, only changed file)

---

*Study conducted 2026-12-15 on the 2026-12-15 wave-52 batch, reference date 2026-12-15.*
