# git38 verdict-wave57-ordering 1214: verdict ordering inside the wave-57 landing batch (25 rows; git train 2026-12-15T02:29:14-02:31:25Z tier M, brief-relayed landed window 2026-12-15T02:33:53-02:35:56Z tier B)

Study date: 2026-12-15

Slug: `git38-verdict-wave57-ordering-1214` · Seat: git38 · This row: `t_26121502373893a8ea` (SL-GOAL fill11 cycle478; allocation git38 verdict-wave57-ordering; filed 2026-12-15T02:37:38Z by row-id decode, tier D) · Scope: for the 25 rows whose seats emptied when they landed (tier B seat multiset git2, git3 x2, git12, git14, git15, git16, git17, git18, git21, git22, git23, git25, git26, git28, git29, git30, git31, git33, git36, git37, git38, git41, git44, git48; proofs PASS), analyze the ordering inside the wave-57 batch: what predicts a row's landed position - builder-tip arrival, true READY age, filed time, seat, or dispatch cohort/cycle - and which reporting rule keeps a queue position from being read as a seat-speed verdict. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git38-verdict-wave57-ordering-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `test -e studies/git38-verdict-wave57-ordering-1214.md` -> ABSENT; `git log --all --oneline --grep=wave57` and `--grep=wave-57` at HEAD `59f18ce` -> 0 lines each; no `studies/*wave57*` file exists at HEAD (the other ten cycle478 allocations - git10, git17, git18, git31, git33, git36, git37, git41, git44, git48 - are separate sibling reads of their own clocks, cited by allocation only, never duplicated). The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15: `git status --porcelain` -> ` M opencode.json`) is outside this brief, is restored before commit, and is never staged.

DECIDED: the batch is named wave-57 by seat-set match (the 25 first-parent row-commits below carry exactly the brief's seat multiset, git3 twice with two distinct rows) plus the brief's allocation and relayed window, never by train position or grep alone. The brief's window `2026-12-15T02:33:53-02:35:56Z` is quoted tier B as the relayed landed window; the measured git committer train is `2026-12-15T02:29:14-02:31:25Z` tier M. The two are never merged into a per-row time; the endpoint offset (first git -> first relayed = 279 s, last git -> last relayed = 271 s) is flagged wherever the hub bracket is quoted.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-57 batch (25 rows landed per brief at 2026-12-15T02:33:53-02:35:56Z, tier B, proofs PASS; probe git claimed17/todo23/blocked15, scoped landed >=2008 with 25 new since 2026-12-15T02:28:21Z, tier B), what orders a row's landed position - builder-tip arrival, true READY age, filed time, seat, or dispatch cohort - and how must the fleet report that order so a queue slot is never quoted as a seat verdict? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The five-clock method, tau concordance and NIC discipline are owned by this seat's predecessor `studies/git38-verdict-wave52b-ordering-1214.md` (2026-12-15; wave-52b n=6, split-half flip read, pooled sign, relay band) and by `studies/git23-verdict-wave55-ordering-1214.md` (2026-12-15; wave-55 n=8, tip tau +1.000 on readable 6/8, filed/seat/age construction confounds, cross-wave sign table). Gap owned here: wave-57 is the first batch in this series at n=25 (300 pairs) where builder tips are readable 0/25 at the measurement freeze - so the tip-FIFO verdict that decided waves 49/53/55 is NIC here and the ordering claim must rest on halves, drop-extremes and cohort composition, with readable-n printed, never on an imputed tip clock.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `59f18ce4d019741d3f04b9db8461778860393e6f` (committer 2026-12-15T02:39:30Z; `origin/main` == HEAD): first-parent `git log` gives 25 contiguous row-commits 02:29:14-02:31:25Z whose seat multiset is exactly the brief's (tier M); author time == committer time 25/25 (tier M); builder tips readable 0/25 (`git log --all --grep=<row>` returns the squash only for every row, tier M at this freeze); filed times decode from row ids (tier D); cycle/fill tags readable 23/25 from subjects (tier M). Brief-relayed landed window 02:33:53-02:35:56Z, probe claimed17/todo23/blocked15, scoped landed >=2008 (25 new since 2026-12-15T02:28:21Z) and doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42 are tier B (this row's brief, cycle478). Per-row READY/FIX/LANDED note seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read 2026-12-15).
- **PLAN:** (1) stand-down above; (2) fix the batch as the 25 contiguous first-parent row-commits 02:29:14-02:31:25Z and verify seat-multiset match against the brief and isolation before; (3) tabulate per-row filed (D), commit (M), proxy age, seat, cohort; (4) check builder-tip readability per row; (5) concordance of filed-asc / seat-asc / proxy-age / cycle-asc vs committer order on the whole train, both halves, and drop-extremes; (6) cohort contiguity; (7) hub leg bracket from the relayed window, permutation-invariant, endpoint offset flagged; (8) measure the local refill branch train; (9) reconcile against waves 49/50/52/53/55; (10) brief CHECK + freshness + full suite via checker sub-agent; (11) commit only this file by explicit path, harness `opencode.json` restored and never staged.
- **DONE-10/10:** (1) file exists with question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope; (2) >=5 dated citations, all 2026-12-08..2026-12-15 inside the 60-day tool threshold at reference date 2026-12-15; (3) `git status` shows only this one new study file (harness `opencode.json` restored, never staged); (4) brief CHECK exit 0 and `python3 -m pytest -q` green with its last line recorded; (5) every number traces to a named commit sha + committer time, a row id + decode, a brief-relayed value labelled tier B, or a dated cited source - nothing imputed.

Form note: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds `study_freshness_check.py` only), so no door pass is claimed and FIRST-GO is discharged by this embedded note, as in the landed wave-55 study (`studies/git23-verdict-wave55-ordering-1214.md:19`, 2026-12-15).

## Question

For the 25 rows the brief lists (seats git2, git3 x2, git12, git14, git15, git16, git17, git18, git21, git22, git23, git25, git26, git28, git29, git30, git31, git33, git36, git37, git38, git41, git44, git48; landed per brief at 2026-12-15T02:33:53-02:35:56Z, proofs PASS, tier B; probe git claimed17/todo23/blocked15, scoped landed >=2008 with 25 new since 2026-12-15T02:28:21Z, tier B, 2026-12-15) - what predicts a row's position inside the batch: builder-tip arrival (the carrier commit that reached the branch before landing), a verdict signal (true READY age, oldest first?), filed time, seat, or dispatch cohort/cycle? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, re-read 2026-12-15); a git commit exists iff the row LANDED, so the git clock times LANDED verdicts only. Bands, fixed before results (predecessor bands, 2026-12-14/15): age bands (fresh <20 min, carried 20-60 min, old 1-5 h, ancient >5 h); cluster = maximal run with successive gaps <=120 s (`studies/lander-wave-batching-1210.md` rule via `studies/git17-verdict-cluster-timing-wave49-1214.md:25`, 2026-12-15); halves = landed positions 1-12 and 13-25 (the wave-52b split read, `studies/git38-verdict-wave52b-ordering-1214.md:76-79`, 2026-12-15).

## Method

Five clocks plus two bounds, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Batch definition (tier M + B):** the 25 contiguous first-parent row-commits 2026-12-15T02:29:14-02:31:25Z at HEAD `59f18ce` (HEAD == `origin/main`, measured 2026-12-15) whose seat multiset is exactly the brief's (git3 appears twice, positions 1 and 17, with two distinct row ids and subjects - seat is not row identity). Isolation before: previous first-parent commit `ce798d3ac` (git9) at 02:15:31Z, 823 s before the train. Isolation after: censored for row-commits - the next first-parent commit is the non-row Feed commit `59f18ce` at 02:39:30Z (485 s after the train's last commit), so no following row-train exists in this clone to bracket the right side.
- **Committer order (tier M, primary):** first-parent committer time of the 25 squashes. The only measured per-row landed order in-clone; used as a proxy for landed (judge) order, labelled as such (the git2 discipline, `tests/test_git2_batch_landed_order_1214.py:128-134`, 2026-12-14, via `studies/git23-verdict-wave55-ordering-1214.md:30`, 2026-12-15). Author time == committer time 25/25, so the committer clock is the lander's squash time, not a builder clock. Each commit changes exactly 1 file except position 17 (`826887a7e`, 2 files under `docs/next_rows/`); 24/25 change exactly 1 file (tier M).
- **Builder-branch tip time (Clock B):** committer time of the final non-squash branch-tip commit naming the row (`git log --all --grep=<row>`). Readable **0/25** for wave-57 at HEAD `59f18ce` (measured 2026-12-15): every row id returns its squash only. Tip tau is therefore NIC for this batch - printed as NIC, never filled in from predecessors.
- **Filed time (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC (`tests/test_fill23_claim_to_land_1210.py:147-149`, 2026-12-11, via `studies/git38-verdict-wave52b-ordering-1214.md:32`, 2026-12-15).
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper bound for true READY age (it contains claim+build+tip legs), never labelled READY age itself. Construction-confounded inside a tight train: age = commit - filed, so its ordering is arithmetic on the other two clocks, not an independent signal (wave-55 mechanism, `studies/git23-verdict-wave55-ordering-1214.md:84`, 2026-12-15).
- **True READY->LANDED (Clock A):** NIC for this batch - per-row READY and LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-15). Hub LANDED exists only as the aggregate relayed window (tier B); per-row hub seconds and per-row hub order are NIC.
- **Cycle/fill keys (tier M where tagged):** parsed from the `[fillN-cycleCCC]` subject tag; readable 23/25 (positions 16 `ccf2da199` git2 SL-F CHECK and 17 `826887a7e` git3 SL-PLAN carry no fill tag). Cycle/fill taus are computed on the readable subset (23 rows, 253 pairs) and stated as subset claims.
- **Order measure:** pairwise concordance inside the set (earlier-landed should carry the smaller key for asc keys, the larger for proxy-age desc) - tau = (conc-disc)/(conc+disc), ties excluded from the denominator (`tests/test_git2_batch_landed_order_1214.py:349`, 2026-12-14). At n=25 there are 300 pairs; halves carry 66 and 78 pairs. Adjacent-pair monotonicity, both halves, and drop-extremes sensitivity accompany every whole-train tau.
- **Relay bound:** posting leg = [last land -> first verdict, first land -> last verdict] (the wave-49 bracket definition, `studies/git17-verdict-cluster-timing-wave49-1214.md:38,85`, 2026-12-15). Any land<->verdict pairing falls inside the bracket, so it is exact without per-row hub seconds; it never assigns a per-row hub second or order.
- **Dispatch clock:** filed times (D) of the cycle478 replacement branch refs visible in this clone (this row filed 02:37:38Z), measured as the only ordering clock fully readable for the refill side of wave-57. Seat attribution is brief-readable only for this row (git38); the other refill seats are in other worktrees and are unscanned here.

## Results

### Batch rows in committer order (tier M/D, measured 2026-12-15, HEAD `59f18ce`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Cohort / lane |
|---:|---|---|---|---|---:|---|
| 1 | git3 | t_2612142253489e3714 | 2026-12-14T22:53:48Z | 02:29:14Z `2655318b7` | 12926 | fill15-cycle458 / seat-wave43-pace |
| 2 | git37 | t_2612150122191e0977 | 2026-12-15T01:22:19Z | 02:29:54Z `e87ca526f` | 4055 | fill6-cycle471 / verdict-cluster-timing-wave52 |
| 3 | git44 | t_26121501123827c595 | 01:12:38Z | 02:29:59Z `5d6d82929` | 4641 | fill25-cycle470 / seat-wave51b-pace |
| 4 | git31 | t_2612150112264d6ef6 | 01:12:26Z | 02:30:02Z `fc3d2ccf0` | 4656 | fill25-cycle470 / verdict-cluster-timing-wave51b |
| 5 | git18 | t_261215011219c291fc | 01:12:19Z | 02:30:04Z `e4501e542` | 4665 | fill25-cycle470 / seat-claim-age-distribution-wave51 |
| 6 | git38 | t_261215012220d5fd69 | 01:22:20Z | 02:30:08Z `91e5e85e3` | 4068 | fill6-cycle471 / verdict-wave52b-ordering |
| 7 | git36 | t_261215012217962bf2 | 01:22:17Z | 02:30:15Z `d2143f63d` | 4078 | fill6-cycle471 / fix-to-landed-wave52 |
| 8 | git48 | t_261215011246411220 | 01:12:46Z | 02:30:25Z `481282ac9` | 4659 | fill25-cycle470 / fix-to-landed-wave51b |
| 9 | git17 | t_2612150112170b05d4 | 01:12:17Z | 02:30:27Z `8c665a2eb` | 4690 | fill25-cycle470 / verdict-cluster-timing-wave51 |
| 10 | git41 | t_26121501123376eb4d | 01:12:33Z | 02:30:30Z `59f91195a` | 4677 | fill25-cycle470 / seat-wave51-pace |
| 11 | git33 | t_261215011227eaeae6 | 01:12:27Z | 02:30:33Z `148cfad46` | 4686 | fill25-cycle470 / fix-landed-recovery-wave51 |
| 12 | git12 | t_2612150112118faa12 | 01:12:11Z | 02:30:35Z `1809417aa` | 4704 | fill25-cycle470 / claimed-to-land-cycle-time-wave51b |
| 13 | git15 | t_2612150037244fc508 | 00:37:24Z | 02:30:38Z `7394915be` | 6794 | fill13-cycle467 / seat-claim-age-distribution-wave49 |
| 14 | git16 | t_261215011216d2af3d | 01:12:16Z | 02:30:50Z `1281a0e9b` | 4714 | fill25-cycle470 / blocked-seat-recovery-wave51c |
| 15 | git14 | t_261215011214d60739 | 01:12:14Z | 02:30:56Z `d66f6903f` | 4722 | fill25-cycle470 / help-escape-resolution-rate-wave51 |
| 16 | git2 | t_261214233818056e2c | 23:38:18Z | 02:30:58Z `ccf2da199` | 10360 | (no tag) / SL-F CHECK |
| 17 | git3 | t_261214225326e2a7c1 | 22:53:26Z | 02:31:01Z `826887a7e` | 13055 | (no tag) / SL-PLAN round 54 |
| 18 | git22 | t_261215020712ebf4b7 | 02:07:12Z | 02:31:03Z `65ad0f671` | 1431 | fill8-cycle475 / claimed-to-land-cycle-time-wave55 |
| 19 | git21 | t_261215020711a8f201 | 02:07:11Z | 02:31:06Z `954727952` | 1435 | fill8-cycle475 / blocked-seat-recovery-wave55 |
| 20 | git28 | t_261215015705ee0e85 | 01:57:05Z | 02:31:08Z `6f815c254` | 2043 | fill1-cycle474 / seat-claim-age-distribution-wave54 |
| 21 | git29 | t_26121502072280e5bd | 02:07:22Z | 02:31:11Z `d0a999581` | 1429 | fill8-cycle475 / fix-to-landed-wave55 |
| 22 | git26 | t_261215020720abf8bc | 02:07:20Z | 02:31:15Z `9e7d962a0` | 1435 | fill8-cycle475 / squash-share-wave55 |
| 23 | git23 | t_261215020716948f85 | 02:07:16Z | 02:31:18Z `9cb017d13` | 1442 | fill8-cycle475 / verdict-wave55-ordering |
| 24 | git30 | t_261215020723f7dba7 | 02:07:23Z | 02:31:21Z `e4c4ec546` | 1438 | fill8-cycle475 / fix-landed-recovery-wave55 |
| 25 | git25 | t_261215020719d3b1f6 | 02:07:19Z | 02:31:25Z `64c3f6b2f` | 1446 | fill8-cycle475 / seat-wave55-pace |

Batch shape (2026-12-15): a single 131 s train, 02:29:14-02:31:25Z, adjacent gaps 40,5,3,2,4,7,10,2,3,3,2,3,12,6,2,3,2,3,2,3,4,3,3,4 s (median 3.0 s, mean 5.46 s, condensation 131/24 = 5.46 s/commit); one cluster at the <=120 s rule (max gap 40 s, the first gap), so no straggler leg. The train is isolated by 823 s before (`ce798d3ac` git9 at 02:15:31Z); isolation after is censored for row-commits at HEAD (next first-parent commit is the non-row Feed `59f18ce` at 02:39:30Z).

Proxy ages (2026-12-15): median 4656 s (77.6 min), mean 4569.96 s, range 1429-13055 s - a spread of 11626 s (9.14x). Age bands: old 1-5 h 17/25, carried 20-60 min 8/25 (the seven cycle475 rows plus cycle474 git28), fresh 0/25, ancient 0/25. Filed times span 11637 s (3 h 13 min 57 s, 2026-12-14T22:53:26Z to 2026-12-15T02:07:23Z) against a 131 s train - filed, commit and age clocks run on three different scales, which is what makes their concordances separable here (and what makes proxy age, a difference of two of them, construction-determined).

### Builder tips: readable 0/25 at this freeze - the FIFO clock is NIC (2026-12-15)

| Measure | Value (n=25) |
|---|---|
| Tip-asc tau vs committer order | **NIC (0/25 readable; `git log --all --grep=<row>` returns the squash only for every row)** |
| Tip span / filed->tip / tip->commit | NIC 25/25 |

This is the wave-57 gap over waves 49/53/55: at wave-53 tips were readable 8/8 and tip-FIFO was batch-exact (`studies/git23-verdict-wave53-ordering-1214.md:58-68`, 2026-12-15); at wave-55 readable 6/8 subset-exact (`studies/git23-verdict-wave55-ordering-1214.md:58-66`, 2026-12-15); here 0/25 - the branch tips named no wave-57 row at HEAD `59f18ce` (measured 2026-12-15; the wave-55 study's example tip `66912f7` is likewise no longer a resolvable revision in this clone, measured 2026-12-15). The in-repo stored-order mechanism still stands - enqueue appends (`superleader/landing_queue.py:371,376`, re-read 2026-12-15) and dequeue is `pop(0)` FIFO (`superleader/landing_queue.py:480`, re-read 2026-12-15) - but with readable-n = 0 this batch adds **no** tip evidence for or against FIFO, and any wave-57 tip claim would be imputation.

### Concordance: whole-train keys are weak, and the halves disagree (2026-12-15)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tie | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|---:|
| Filed asc | wave-57 n=25 | 300 | 190 | 110 | 0 | +0.267 | 17/24 |
| Seat asc | wave-57 n=25 | 300 | 130 | 169 | 1 | -0.130 | 12/24 |
| Proxy age desc (oldest first) | wave-57 n=25 | 300 | 170 | 129 | 1 | +0.137 | 17/24 |
| Proxy age asc | wave-57 n=25 | 300 | 129 | 170 | 1 | -0.137 | 7/24 |
| Cycle asc (tagged subset) | n=23/25 | 253 | 147 | 37 | 69 | +0.598 | 4/8 non-tie |
| Builder tip asc | wave-57 n=25 | - | - | - | - | NIC (0/25) | NIC |
| Filed asc, first half (pos 1-12) | n=12 | 66 | 27 | 39 | 0 | -0.182 | 8/11 |
| Filed asc, second half (pos 13-25) | n=13 | 78 | 61 | 17 | 0 | +0.564 | 8/12 |
| Seat asc, first half | n=12 | 66 | 32 | 34 | 0 | -0.030 | 6/11 |
| Seat asc, second half | n=13 | 78 | 60 | 18 | 0 | +0.538 | 6/12 |
| Proxy age desc, first half | n=12 | 66 | 20 | 46 | 0 | -0.394 | 8/11 |
| Proxy age desc, second half | n=13 | 78 | 50 | 27 | 1 | +0.299 | 8/12 |
| Cycle asc, first half (tagged) | n=11/12 | 55 | 17 | 18 | 20 | -0.029 | 2/4 non-tie |
| Cycle asc, second half (tagged) | n=12/13 | 66 | 31 | 2 | 33 | +0.879 | 1/3 non-tie |

Three structural facts decide this table:

1. **The halves flip sign on every untagged key.** Filed asc reads -0.182 in positions 1-12 and +0.564 in positions 13-25; seat asc -0.030 vs +0.538; proxy-age desc -0.394 vs +0.299. The whole-train readings (+0.267 / -0.130 / +0.137) are therefore between-half level artifacts, not within-half drains - the wave-52b mechanism (`studies/git38-verdict-wave52b-ordering-1214.md:85`, 2026-12-15), here at readable half sizes (66/78 pairs, so a half reading is 2/66 = 0.030 or 2/78 = 0.026 of tau per flipped pair, reported as conc/disc, not as a half law).
2. **Cycle asc (+0.598) is the strongest whole-train key and it is mostly ties and generation grouping.** Of the 253 tagged pairs, 69 tie (same-cycle pairs), and adjacent non-tie pairs split only 4/8. Its halves disagree in magnitude (-0.029 first, +0.879 second, the second half carrying the cycle474 singleton at pos20 before the cycle475 block at pos21-25). Cycle records dispatch generation - cohorts filed together mostly landing near each other (see cohort table) - not a per-row drain a reader can enforce.
3. **Proxy age remains arithmetic.** Age = commit - filed. Commits increase strictly with position (+131 s across the train, by definition of committer order) while filed times are a 11637 s backlog spray, so age ordering inherits the filed order inverted plus cohort structure; proxy-age desc (+0.137 whole) flips sign across halves (-0.394 / +0.299) and its two 1435 s rows tie (git21 pos19, git26 pos22). True READY age is NIC (`burst/supervisor.py:102-106`).

Sensitivity (2026-12-15): drop the youngest git29 (pos21, age 1429 s) -> filed +0.225 (169/107), seat -0.149 (117/158, 1 tie), age-desc +0.091 (150/125, 1 tie), cycle +0.560. Drop the oldest git3-PLAN (pos17, age 13055 s, also a cycle-NIC row) -> filed +0.319 (182/94), seat -0.123 (121/155), age-desc +0.178 (162/113, 1 tie), cycle +0.598 unchanged. Drop both extremes -> filed +0.281 (162/91), seat -0.138 (109/144), age-desc +0.135 (143/109, 1 tie). Whole-train signs survive drop-extremes at n=25 (unlike wave-52b at n=6) - which is exactly why the halves, not the drops, carry the refutation here: a sign can be drop-stable and still be a between-half artifact.

### Cohort blocks: 0/3 multi-row tagged cohorts contiguous (2026-12-15)

| Cohort (fill tag in subject) | n | Rows | Landed positions | Median proxy age (s) | Contiguous? |
|---|---:|---|---:|---:|---|
| fill25-cycle470 | 10 | git44, git31, git18, git48, git17, git41, git33, git12, git16, git14 | 3,4,5,8,9,10,11,12,14,15 | 4681.5 | no (span 13) |
| fill8-cycle475 | 7 | git22, git21, git29, git26, git23, git30, git25 | 18,19,21,22,23,24,25 | 1435 | no (span 8, pos20 singleton interleaved) |
| fill6-cycle471 | 3 | git37, git38, git36 | 2,6,7 | 4068 | no (span 6) |
| fill15-cycle458 | 1 | git3 (SL-GOAL) | 1 | 12926 | - |
| fill13-cycle467 | 1 | git15 | 13 | 6794 | - |
| fill1-cycle474 | 1 | git28 | 20 | 2043 | - |
| (no tag) | 2 | git2, git3 (SL-PLAN) | 16,17 | 11707.5 | cohort NIC |
| **All** | **25** | - | 1-25 | **4656** | **0/3 tagged multi-row** |

The landed sequence interleaves cohorts at every boundary: cycle458, cycle471, cycle470 x3, cycle471 x2, cycle470 x5, cycle467, cycle470 x2, untagged x2, cycle475 x2, cycle474, cycle475 x5. Proxy ages cluster by filed cohort (cycle470: 4641-4722 s; cycle471: 4055-4078 s; cycle475: 1429-1446 s) because each cohort was filed within seconds-to-minutes and all commits fall in 131 s - proxy age inside this train re-measures the filed cohort, never a per-row READY signal (the wave-50/wave-52b construction confound, `studies/git38-verdict-wave52b-ordering-1214.md:64`, 2026-12-15). Brief-stated (tier B): train seats git2, git14, git16, git21 also appear in the brief's doubles list (git1,2,9,10,13,14,16,19,21,24,27,34,40,42), so probe-time seat counts for those seats must not be read as one row per seat; git3's two train rows are distinct rows (t_2612142253489e3714, t_261214225326e2a7c1), counted twice in the multiset above.

### Sign comparison across waves (2026-12-14/15, cited not re-measured)

| Batch | n | Filed tau | Proxy-age tau | Seat tau | Tip tau | Source |
|---|---:|---:|---:|---:|---:|---|
| wave-45 | 12 | +0.242 | -0.121 (asc) | +0.182 | NIC | `studies/git23-verdict-wave55-ordering-1214.md:107` (2026-12-15) |
| wave-49 | 13 | -0.308 | +0.462 (asc) | +0.077 | +1.000 (10/13 readable) | `studies/git23-verdict-wave55-ordering-1214.md:108` (2026-12-15) |
| wave-50 | 10 | +0.111 | +0.091 (asc) | -0.378 | NIC 0/10 | `studies/git23-verdict-wave55-ordering-1214.md:109` (2026-12-15) |
| wave-52 | 6 | -0.200 | +0.333 (asc equiv.) | -0.467 | NIC 0/6 | `studies/git38-verdict-wave52b-ordering-1214.md:70-72` (2026-12-15) |
| wave-53 | 8 | -0.357 | +0.630 (asc) | -0.357 | +1.000 (8/8 readable) | `studies/git23-verdict-wave55-ordering-1214.md:112` (2026-12-15) |
| wave-55 | 8 | +0.143 | +0.704 (asc) | +0.143 | +1.000 subset (6/8 readable) | `studies/git23-verdict-wave55-ordering-1214.md:75-77` (2026-12-15) |
| **wave-57** | **25** | **+0.267** | **+0.137 (desc) / -0.137 (asc)** | **-0.130** | **NIC 0/25** | **this study, 2026-12-15** |

Filed and seat flip sign across the table (wave-53 -0.357 -> wave-55 +0.143 -> wave-57 filed +0.267 but seat -0.130, on a batch where filed and seat are no longer the same permutation - the cycle470/471/475 dispatches filed in mixed seat order); proxy-age-asc flips sign again (wave-55 +0.704 -> wave-57 -0.137). No filed/age/seat law survives; tip-asc remains +1.000 in every batch where tips survive (wave-49, wave-53, wave-55 subset) and NIC in wave-57, wave-50 and wave-52 - tip survival is selective and decreasing with age of measurement, so the FIFO claim's readable base does not grow from this batch.

### Hub pairing bound (2026-12-15): wide bracket from two long spans, hub order unassigned

| Measure | Value | Tier |
|---|---|---|
| Hub window (brief relay) | 2026-12-15T02:33:53-02:35:56Z (123 s span, n=25, proofs PASS) | B (brief) |
| Commit train | 02:29:14-02:31:25Z (131 s span) | M (this worktree) |
| Posting leg (permutation-invariant) | **[148,402] s** (last land 02:31:25Z -> first verdict 02:33:53Z = 148 s; first land 02:29:14Z -> last verdict 02:35:56Z = 402 s) | B+M |
| Hub condensation | 123/24 = 5.125 s/verdict, rate 0.195 verdicts/s | B (derived) |
| Dated-wave leg band (comparator only) | [126,208] s across waves 33/39/46/47/49 | `studies/git17-verdict-cluster-timing-wave49-1214.md:85` (2026-12-15) |

Any land<->verdict pairing for wave-57 falls inside [148,402] s, so the bracket is exact without per-row hub seconds - but it is 254 s wide (123 s hub span + 131 s git span, arithmetic), far wider than wave-55's [109,150] s or wave-52b's [128,163] s, and its upper edge exceeds the dated [126,208] s band for purely span reasons. The lower edge (148 s) sits inside that band. Endpoint offsets first->first = 279 s and last->last = 271 s are same-order alignments, an assumption never asserted; they are quoted only to flag that the brief's window trails the measured git train by ~4.5 min. Per-row hub seconds and per-row hub order are NIC in-clone (`burst/supervisor.py:102-106`); tip-FIFO hub-order prediction is untestable here (tips 0/25) and must not be quoted as measured hub order. Committer order is a labelled proxy only, never hub order.

### Refill train: the separate dispatch clock (tier D/M, measured 2026-12-15)

Five local `burst/t_2612150237*` branch refs exist in this clone at HEAD `59f18ce` (each tip = `59f18ce`, so no seat subject is readable from any tip):

| Refill # | Row (branch name) | Filed (D) |
|---:|---|---|
| 1 | t_261215023731b0ead8 | 2026-12-15T02:37:31Z |
| 2 | t_261215023733547f75 | 02:37:33Z |
| 3 | t_2612150237357d5348 | 02:37:35Z |
| 4 | t_2612150237360966dd | 02:37:36Z |
| 5 | t_26121502373893a8ea (**this row**, git38 per brief) | 02:37:38Z |

Filing gaps 2,2,1,2 s (median 2.0 s), span 7 s - the same dispatch-train shape as wave-55's refill (12 s span; `studies/git23-verdict-wave55-ordering-1214.md:146`, 2026-12-15). Lag: last git commit 02:31:25Z -> first local refill 02:37:31Z = 366 s; brief-relayed window end 02:35:56Z -> first local refill = 95 s. Only 5 of the 11 cycle478 refill seats are visible as branches in this clone; the other six seats' rows are in other worktrees (unscanned here), and seat attribution is readable only for this row (git38, refill #5 of 5 locally, from the brief). Five earlier local refs `burst/t_2612150228*` (filed 02:28:01-02:28:08Z) predate the wave-57 train start and are excluded from the refill train - their seat is NIC and they cannot be refills for a landing that had not happened.

## Findings

1. **The wave-57 batch is identifiable in-clone by seat-multiset match, and its hub leg is bracketed wide.** The 25 squashes at 02:29:14-02:31:25Z carry exactly the brief's 25-row multiset (git3 twice, distinct rows), author == committer 25/25, isolated by 823 s before and censored after for row-commits at HEAD `59f18ce`. The brief relays the landed window 02:33:53-02:35:56Z (proofs PASS, tier B) trailing the git train by 279 s (first) / 271 s (last) endpoint offsets, giving a permutation-invariant posting-leg bracket of [148,402] s - but per-row hub order remains NIC, so committer order must never be quoted as hub order.
2. **No untagged key orders landed position in wave-57 - the halves refute the whole.** Filed +0.267 (190/110), seat -0.130 (130/169, 1 tie), proxy-age desc +0.137 (170/129, 1 tie) whole-train, but filed halves -0.182/+0.564, seat halves -0.030/+0.538 and age-desc halves -0.394/+0.299: every whole-train sign is a between-half level artifact. This batch's own halves are the refutation, at 66/78 pairs per half - not a small-n excuse.
3. **Cycle asc (+0.598 on 253 tagged pairs) is generation grouping, not a drain law.** 69/253 pairs tie on cycle, adjacent non-tie pairs split 4/8, first-half cycle reads -0.029 against second-half +0.879, and 0/3 tagged multi-row cohorts are contiguous (cycle470 lands at 3,4,5,8,9,10,11,12,14,15; cycle471 at 2,6,7; cycle475 at 18,19,21-25). A cycle-block landing rule would have mispredicted positions 2, 6, 7, 13 and 20 in this very train.
4. **The tip clock — the only key ever exact in this series — is NIC 0/25 here.** Tip-FIFO was batch-exact at wave-53 (8/8) and subset-exact at wave-55 (6/8) and wave-49 (10/13); at wave-57 every row's `--all` grep returns the squash only, and even wave-55's example tip sha no longer resolves in this clone. Wave-57 therefore neither confirms nor refutes FIFO; it proves tip readability decays to zero within ~40 min of landing at this freeze, so every future ordering claim must print readable-n at measurement time.
5. **Composition is publishable where order is not.** 25 rows from 7 filed cohorts (11637 s filed spread) drained inside a 131 s train (median gap 3.0 s); proxy-age median 4656 s, bands old 17 / carried 8 / fresh 0 / ancient 0; four train seats (git2, git14, git16, git21) also sit in the brief's doubles list. "A 25-row backlog drain, 0/3 cohorts contiguous, halves disagree on filed/seat/age" is a per-batch fact; "oldest first" (+0.137 desc, halves -0.394/+0.299) is not a law.
6. **Dispatch and landed clocks remain different clocks, and only the local refill slice is seat-readable here.** The 5 visible cycle478 refill branches (02:37:31-38Z, span 7 s, median gap 2.0 s) follow the hub window end by 95 s and the git train end by 366 s; seat attribution is NIC for the other refill seats in this clone. Neither clock is a seat-speed signal; both are queue artifacts.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report every batch at batch level with readable-n printed for every clock (tips x/n, true READY x/n, hub per-row x/n), publish whole-train taus only beside their halves and drop-extremes, and flag `per-row hub order: unassigned` whenever per-row hub seconds are NIC.** Scan tips first where they survive; where readable-n = 0 (wave-57: 0/25) state the tip verdict as NIC, never imputed from a prior wave. | Wave-57: n=25, span 131 s (gaps median 3.0 s), isolation 823 s before / censored after at HEAD `59f18ce`; filed +0.267 whole vs halves -0.182/+0.564, seat -0.130 vs -0.030/+0.538, age-desc +0.137 vs -0.394/+0.299 (300 pairs whole, 66/78 per half, tier M/D 2026-12-15); tips NIC 0/25, true READY NIC 25/25 (`burst/supervisor.py:102-106`), hub order unassigned 25/25 - rule 1 is the only reading consistent with all three. |
| 2 | **Name a batch by seat-multiset match + isolation, quote the brief-relayed window tier B beside the measured git train tier M (never merged), and bracket the hub leg permutation-invariantly.** | Wave-57: seat multiset = brief's 25 exactly (git3 x2 distinct rows), isolation 823 s before; git train 02:29:14-02:31:25Z (M) vs relayed window 02:33:53-02:35:56Z (B), endpoint offsets 279 s / 271 s flagged; leg [148,402] s (254 s wide = 123 s hub span + 131 s git span), lower edge 148 s inside dated band [126,208] s (`studies/git17-verdict-cluster-timing-wave49-1214.md:85`, 2026-12-15). |
| 3 | **Report filed/seat/age/cycle as a joint null with conc/disc, ties, halves and drop-extremes; flag key-collinearity (cohort-filed rows share proxy ages) and cycle tie mass before quoting any tau.** | Wave-57: filed +0.267 (190/110), seat -0.130 (130/169, 1 tie), age-desc +0.137 (170/129, 1 tie at 1435 s), cycle +0.598 on tagged 253 pairs with 69 ties and adjacent 4/8; drop-youngest filed +0.225, drop-oldest +0.319 (signs drop-stable, half-refuted); signs flip across waves 45/49/50/52/53/55 (2026-12-14/15). |
| 4 | **Keep dispatch and landed clocks separate; stamp each row with its fill cohort and report tip readability at measurement time, never a position as a seat verdict.** | Local refill train 02:37:31-38Z: 5 branch refs visible here, gaps 2,2,1,2 s, span 7 s, seat attribution NIC except this row (git38, #5 locally); lag 366 s from git-train end, 95 s from relayed-window end; 6 of 11 refill seats unscanned in other worktrees (2026-12-15). |
| 5 (REJECTED) | **Enforce oldest-filed-first, seat-drain, cohort-block or cycle-block landing order; merge proxy age into READY age; or quote committer order as hub order.** | Filed/seat/age-desc halves flip sign (-0.182/+0.564, -0.030/+0.538, -0.394/+0.299); cycle471 lands at pos2 before nine cycle470 rows and cycle467 singleton lands at pos13 after them (0/3 cohorts contiguous); true READY seconds NIC 25/25; per-row hub order NIC despite relayed window; tips NIC 0/25 so no FIFO shortcut exists for this batch either. |

Winner: rule 1. It is the only rule that survives wave-57 intact: tips are NIC here (whereas they decided waves 49/53/55), so the batch can only be reported as a queue drain with its halves, its cohort composition (0/3 contiguous) and its readable-n printed - predicting no row's position from filed, seat, age or cycle. Rules 2-4 are its reporting discipline; rule 5 is rejected on this batch's own halves.

Measurable check for the winner (DONE WHEN for its follow-up): at the next brief emptied-seat list, the lander/retro output scans first-parent git for the contiguous train whose seat multiset matches the list exactly, prints per train `n, span, gaps, median gap, tip readable x/n, tip tau + readable-adjacent x/(x-1) or NIC, filed/seat/age/cycle conc/disc/tau whole + halves + drop-extremes, cohort contiguity x/n, hub window relayed y/n (verbatim), leg bracket or NIC, READY-age readable x/n`, flags `hub order: unassigned` whenever per-row hub seconds are NIC, and a recomputation from git at that HEAD reproduces the committer table exactly. If tips ever read < +1.000 on a fully readable batch, the tip-FIFO branch of rule 1 falls back to rule 3's joint-null reporting for that batch (as here, at readable-n = 0).

## Limits / unscanned scope

- **True READY->LANDED per row is NIC for this batch.** Per-row READY/FIX/LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-15), so Clock A order and true READY-age order are untested. Filed (tier D), proxy age (Clock P, construction-confounded) and cycle (tagged 23/25) are the only per-row clocks measured. Proxy age is not a READY second.
- **All 25 builder tips are NIC at this freeze, and tip survival decays fast.** Tips were readable 8/8 at wave-53's freeze and 6/8 at wave-55's (measured 2026-12-15 at those HEADs), but 0/25 here and wave-55's example tip `66912f7` no longer resolves in this clone (measured 2026-12-15). Rule 1's tip branch therefore rests on prior waves' readable subsets (28 rows across waves 49/53/55, `studies/git23-verdict-wave55-ordering-1214.md:68`, 2026-12-15), and this batch adds zero tip rows to that base - selective survival may hide exactly the batches that could refute FIFO.
- **Hub LANDED order is NIC; the relayed window trails the measured git train by ~4.5 min.** The brief states the window 02:33:53-02:35:56Z tier B (proofs PASS) but no per-row hub second, so the [148,402] s bracket is a pairing bound over aggregate endpoints only, and its width is span arithmetic. If the brief's window was meant as git committer times, it contradicts tier M by 279 s/271 s at the endpoints; this file DECIDED to treat it as the hub-relayed aggregate (predecessor form) and flag the offset. Whether the hub drained in any particular order is untested and unscanned.
- **Isolation after the wave-57 train is censored for row-commits.** The next first-parent commit is the non-row Feed `59f18ce` (HEAD, 02:39:30Z); no later row-train exists in this clone, so the right-hand isolation gap is unmeasurable here, not asserted.
- **Cycle/fill keys are NIC for 2/25 rows.** Positions 16 (git2) and 17 (git3 SL-PLAN) carry no fill tag in their subjects; cycle/fill concordances are subset claims on 253 pairs, and the untagged pair's cohort contiguity (positions 16-17) is not counted in the 0/3 figure.
- **Refill seats are mostly unscanned in this clone.** Five of eleven cycle478 branch refs are visible locally (02:37:31-38Z, tips all = HEAD `59f18ce`); the other six refill rows live in other worktrees, and seat attribution is brief-readable only for this row (git38). No seat-ascending rate is claimed for wave-57 refill. The five `t_2612150228*` refs (filed 02:28:01-08Z, before the train) are excluded as prior/stray, seat NIC.
- **Doubles confound at probe time (tier B).** Train seats git2, git14, git16, git21 appear in the brief's doubles list; probe claimed17/todo23/blocked15 and scoped landed >=2008 are floors/relays at probe, and no seat-level speed arithmetic is done on them in this file.
- **n=25 is one train on one morning (2026-12-15).** Whole-train taus rest on 300 pairs (one flip = 0.007 of tau), halves on 66/78 pairs (one flip = 0.030/0.026); the halves' sign disagreement, 0/3 cohort contiguity and 0/25 tip readability are the load-bearing readings, all reported as counts. Filed decode is tier D; ages inherit any row-id decode error.
- **Sibling readings are separate allocations, cited not duplicated.** The other ten cycle478 studies (git10, git17, git18, git31, git33, git36, git37, git41, git44, git48) measure their own clocks (escape rate, cluster timing, claim-age, pace, FIX paths) over this and neighbouring trains; this file measures ordering only. Prior fills in flight (wave-55 and earlier) are cited, not re-measured.
- **Wave slice only.** No lineage, day or era re-census was run (allocation: gap-only, wave slice only). The brief's do_not_repeat note records no veto.
- **No wave-57 lander unscanned.** The burst lander implementation is not in this repo; `superleader/landing_queue.py` (enqueue appends :371,376, dequeue `pop(0)` :480, no sort in module) is the in-repo stored-order mechanism only, re-read 2026-12-15. Whether the external lander sorts by a key this clone cannot see is unscanned - and with tips NIC 0/25, even the observed drain order cannot be attributed here.
- **No claim, no READY, no seat score.** The clone carries no claim clock, READY second, or seat-score field (`burst/supervisor.py:102-106`), so a seat-speed versus queue-position comparison cannot be tested; rules 1-4 are reporting discipline, not a proven speed law.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill11 cycle478, allocation git38 verdict-wave57-ordering): 25 rows landed (git2, git3 x2, git12, git14, git15, git16, git17, git18, git21, git22, git23, git25, git26, git28, git29, git30, git31, git33, git36, git37, git38, git41, git44, git48) at relayed window 2026-12-15T02:33:53-02:35:56Z, proofs PASS (git23,25,26,28,29,30 still covered); probe git claimed17/todo23/blocked15; doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42; blocked15 rows / 14 seats cited not edited; scoped landed >=2008 (25 new since 2026-12-15T02:28:21Z) | 2026-12-15 | tool (row brief) | Batch seat multiset, relayed window, probe, doubles |
| S2 | `git log --first-parent` at HEAD `59f18ce` (committer 2026-12-15T02:39:30Z; HEAD == `origin/main`): 25 contiguous row-commits 02:29:14-02:31:25Z (`2655318b7`..`64c3f6b2f`), author==committer 25/25, gaps 40,5,3,2,4,7,10,2,3,3,2,3,12,6,2,3,2,3,2,3,4,3,3,4 s, isolation before 823 s (`ce798d3ac` 02:15:31Z), censored after (Feed `59f18ce` 02:39:30Z); `git show --name-only` per commit: 1 file 24/25, 2 files at pos17 | 2026-12-15 | tool (git measurement) | All tier-M times, gaps, cohort tags, identity |
| S3 | `git log --all --grep=<row>` for all 25 row ids at HEAD `59f18ce` -> squash only, tips readable 0/25; `git log --all --grep=wave57` / `--grep=wave-57` -> 0 lines; predecessor tip `66912f7` -> unknown revision in this clone; local refs `burst/t_261215023731b0ead8`, `...023733547f75`, `...0237357d5348`, `...0237360966dd`, `...02373893a8ea` (this row) and prior `...0228*` x5, all tips = `59f18ce` | 2026-12-15 | tool (git measurement) | Tip NIC, slug-free, refill scope |
| S4 | Row-id decode for the 25 batch rows and the local refill branch names (tier D; e.g. `t_26121502373893a8ea` -> 2026-12-15T02:37:38Z; method `tests/test_fill23_claim_to_land_1210.py:147-149`, 2026-12-11) | 2026-12-15 | tool (decode) | Filed times, proxy ages, refill train |
| S5 | `studies/git23-verdict-wave55-ordering-1214.md` (2026-12-15; wave-55 n=8 train 01:58:45-01:59:00Z, taus :72-79, tip table :58-66, construction confound :84, sign table :98-116, refill form :131-146) and `studies/git38-verdict-wave52b-ordering-1214.md` (2026-12-15; wave-52b n=6, halves :76-79, artifact mechanism :85, cohort confound :64) | 2026-12-15 | method | Predecessor method, cross-wave comparators, split-half read |
| S6 | `studies/git17-verdict-cluster-timing-wave49-1214.md` (2026-12-15; cluster definition :25, bracket definition :38, leg band [126,208] s :85, wave-49 tips 10/13 :87-102) via `studies/lander-wave-batching-1210.md` (2026-12-11) | 2026-12-15 | method | Cluster rule, relay bracket method, leg band |
| S7 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; tau formula :349, proxy discipline :128-134, wave-2 filed -0.209 / seat +0.055 :387-391) | 2026-12-14 | method | Tau formula, proxy-label discipline |
| S8 | `burst/supervisor.py` (`notes_of` drops event `at`, :102-106) and `superleader/ready_note.py` (READY :96-97, LANDED :98-99, FIX :102-103), re-read 2026-12-15; `superleader/landing_queue.py` (enqueue :371, append :376, dequeue `pop(0)` :480), re-read 2026-12-15 | 2026-12-15 | tool | Why true READY/LANDED seconds are NIC; verdict vocabulary; FIFO mechanism |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; present in `tools/`, `tools/test_study_door.py` absent, measured 2026-12-15) | 2026-12-15 | tool | Dated-source discipline, form note |
| S10 | `datetime` stdlib - leg decomposition, gap, span and tau arithmetic | 2026-12-15 | proven math (any age, named and excluded from the tally) | Order arithmetic |

Dated tally: S1-S9 = 9 dated sources; 1 dated 2026-12-14 (S7) and the rest dated 2026-12-15 - all inside the 60-day tool threshold at reference date 2026-12-15. The cluster rule itself originates in `studies/lander-wave-batching-1210.md` (2026-12-11) via S6, also inside threshold.

## CHECK

Brief CHECK: `test -f studies/git38-verdict-wave57-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-verdict-wave57-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git38-verdict-wave57-ordering-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git38-verdict-wave57-ordering-1214.md`; the harness `opencode.json` edit is restored and never staged.

CHECK output (measured, not claimed; checker sub-agent run, 2026-12-15, in this worktree):

- Brief CHECK: exit 0 (`BRIEF_OK`); dated-line count 67 at the checker run (checker sub-agent run, 2026-12-15); `python3 -m pytest -q` last line `5727 passed, 4 skipped, 409 xfailed in 291.33s (0:04:51)`.
- Freshness: exit 0; output `studies/git38-verdict-wave57-ordering-1214.md: dated=27 oldest=2026-12-11 reference=2026-12-15`, no STALE line (oldest date is the 2026-12-11 `studies/lander-wave-batching-1210.md` citation via S6, inside the 60-day tool threshold).
- Independent git re-verification at HEAD `59f18ce` (checker sub-agent, same run): 25 first-parent row-commits 02:29:14-02:31:25Z with seats git3, git37, git44, git31, git18, git38, git36, git48, git17, git41, git33, git12, git15, git16, git14, git2, git3, git22, git21, git28, git29, git26, git23, git30, git25 in that order and exactly this study's shas (25/25 match); span 131 s, gaps median 3.0 s; isolation before `ce798d3ac` 02:15:31Z (823 s), after censored for row-commits (Feed `59f18ce` 02:39:30Z); per-row `git log --all --grep=<row>` count 1 (squash only) for all 25 rows - tips readable 0/25.
- `git status --porcelain` before restore, verbatim: ` M opencode.json` (pre-existing harness session config, present before this row's first edit) and `?? studies/git38-verdict-wave57-ordering-1214.md`; `opencode.json` is restored before commit and never staged, so the committed diff is this study file only.

## FILES

studies/git38-verdict-wave57-ordering-1214.md (new, only changed file)

---

*Study conducted 2026-12-15 on the 2026-12-15 wave-57 batch, reference date 2026-12-15.*
