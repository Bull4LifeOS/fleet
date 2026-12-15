# git38 verdict-wave52b-ordering 1214: verdict ordering inside the wave-52 second cohort (6-row train 01:13:43-01:14:04Z, brief-relayed landed window 01:16:12-26Z; filed tau -0.200, seat tau -0.467 in-batch but halves +0.333/+0.333 and pooled night +0.143)

Study date: 2026-12-15

Slug: `git38-verdict-wave52b-ordering-1214` · Seat: git38 · Row: `t_261215012220d5fd69` (SL-GOAL fill6 cycle471; allocation git38 verdict-wave52b-ordering; filed 2026-12-15T01:22:20Z by row-id decode, tier D) · Refill for seat git38 emptied when 6 rows landed git at 2026-12-15T01:16:12-26Z per this row's brief (tier B; seats git32,35,36,37,38,39; proofs PASS) · Scope: for the six rows whose git commits form the 2026-12-15T01:13:43-01:14:04Z train (seats exactly the brief's zero-open list), what orders a row's landed position inside the batch in this second-cohort read - true READY age, filed time, proxy age, seat, brief listing, or stored queue order - and how must a second-cohort ordering read report a batch whose aggregate landed window is relayed but whose per-row hub seconds are not? · Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git38-verdict-wave52b-ordering-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git38-verdict-wave52b-ordering-1214.md` is absent from this worktree and `git log --all --oneline -- studies/git38-verdict-wave52b-ordering-1214.md` returns 0 lines (slug free at filing, per the brief's EXISTING section). The first-cohort sibling `studies/git35-verdict-wave52-ordering-1214.md` (allocation git35 verdict-wave52-ordering, same fill6 cycle471) is likewise absent in this clone at this freeze: git35's first-cohort read is cited by allocation only, never quoted or contradicted. No `wave52`/`wave-52` subject exists in `--all` (measured 2026-12-15: 0 lines) - as in wave-50, no commit subject names the hub window, so the batch is named by seat-set match, never by grep. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) is owned by the harness config, is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-52 batch - the six rows that landed git at 2026-12-15T01:16:12-26Z per the brief (tier B; seats git32,35,36,37,38,39 zero-open; probe claimed19/todo27/blocked15; scoped landed >=1943, 6 new since 2026-12-15T01:12:50Z) - what orders a row's landed position in git38's second-cohort read (wave52b, after git35's first-cohort wave52 ordering read): true READY age, filed time, proxy age, seat, brief listing order, or stored queue order, given that all six commits ARE in-clone (tier M) and an aggregate landed window IS relayed but no per-row hub LANDED second is? And how must a second-cohort read report the batch so its split halves and the night's pool, not its single tau, carry the verdict? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The five-clock method (hub window B, filed D, committer M, proxy P, true READY age A), the concordance/tau measure (tau = (conc-disc)/(conc+disc)), the NIC discipline and the census form are owned by `studies/git43-verdict-wave34-ordering-1214.md` (2026-12-14) and this seat's own `studies/git38-verdict-wave44-ordering-1214.md` (2026-12-14; wave-44 n=9 train 2026-12-14T22:58:34-55Z, filed +0.111 null, seat -0.444, both null pooled). The second-cohort form is owned by `studies/git43-verdict-wave44b-ordering-1214.md` (2026-12-14): a `b` read re-measures the same event as the first-cohort read at its own later freeze and adds only its own gap - here the split-half read (which flips sign here, unlike wave-44b where the halves also disagreed but on filed), the pooled-night placement at a post-wave-52 freeze HEAD `0497e03`, and the relay band from the brief-relayed aggregate window (wave-44b and wave-50 relayed none). The tau method and morning comparators are owned by `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; `_tau` :349, filed assert :387, seat assert :391). Gap owned here: wave-52 is the first train in this seat's series that is n=6 with an aggregate hub window relayed yet every per-row hub second NIC, zero of its two multi-row filed cohorts contiguous, and a whole-train seat tau (-0.467) whose sign reverses in both halves (+0.333/+0.333) - a second-cohort-only fact that a first-cohort whole-train tau cannot show.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `0497e03cee43c930fa50f104bc0fc11b5f41f6c8` (committer 2026-12-15T01:43:42Z, converted from 2026-12-14T20:43:42-05:00). The wave-52 train: six first-parent commits 2026-12-15T01:13:43-01:14:04Z (span 21 s, intra-gaps 3/9/3/3/3 s; median gap 3 s), each exactly 1 file, author time == committer time 6/6 (lander squash), all six ancestors of HEAD, each row id in exactly one commit across `--all` (verified per row id this run). Seat set of the train equals the brief's zero-open list exactly (git32,35,36,37,38,39), isolated 808 s after the previous first-parent row commit (01:00:15Z, last of the 25-row 00:58:43Z train) and 876 s before the next (01:28:40Z) - that seat-set match plus isolation is the event identification (tier M for the train, tier B for the brief's landed stamp). Row-id decodes (tier D): filed 2026-12-14T22:54:05Z-2026-12-15T00:27:25Z, spread 5600 s (93.3 min); proxy ages filed->commit 2793-8399 s (46.6-140.0 min), median 7275 s (121.3 min). Hub (tier B, this row's brief): probe claimed19 / todo27 / blocked15; zero-open git32,35,36,37,38,39; doubles git1,2,3,9,10,13,14,16,19,21,24,27,34,40,42; blocked15 rows / 14 seats cited not edited; scoped landed >=1943 (6 new since 2026-12-15T01:12:50Z); aggregate landed stamp 2026-12-15T01:16:12-26Z relayed, NO per-row hub LANDED second relayed - per-row hub order NIC 6/6, permutation-invariant relay band [128,163] s (computed from the two aggregate endpoints, tier B+M, labelled below). Row-commit census at HEAD (predecessor form reproduced, then extended): 1567 commits since 2026-12-11T00:03:33Z -> 2026-12-15T01:43:42Z, 202 trains, n<=2 56/202 = 27.72%, median size 5, 166 multi-row, median span 43 s, min 1 s, max 407 s, span <=3 s 7/166 = 4.22%.
- **PLAN:** (1) stand-down above; (2) identify the wave-52 train in git at HEAD by seat-set match to the brief zero-open list and isolation; verify identity (subject seat + row id, 1 file, ancestry, author==committer, row-id uniqueness); (3) decode row ids for filed stamps and proxy ages; grade every clock M/D/B/NIC; (4) compute order keys vs landed position for the whole train AND its halves (the second-cohort split read) plus drop-extreme sensitivity; (5) read the batch against the night comparator pool (same filter, same tau, trains from 2026-12-15T00:00Z) and the evening pool; (6) bound the relay from the brief-relayed aggregate window, permutation-invariant only; (7) recompute the census in predecessor form; (8) rank the recipe with deciding numbers; (9) brief CHECK + freshness + full suite via the checker sub-agent; (10) commit only this file by explicit path, harness `opencode.json` restored and never staged.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids, timestamps, shas and clock tiers; every per-row clock graded and the NIC ones stated as NIC (never imputed); results tables carry n + medians/rates and per-key conc/disc/tau incl. the split halves; ranked recipe names a winner and a rejected alternative with deciding numbers; `git status` shows only this studies file added by this row (harness `opencode.json` excluded, never staged); full suite green; freshness exit 0.

Form note: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds `study_freshness_check.py` only), so no door pass is claimed and FIRST-GO is discharged by this embedded note, as in this seat's landed wave-44 ordering study and the wave-44b second-cohort read (`studies/git43-verdict-wave44b-ordering-1214.md:19`, 2026-12-14).

## Question

For the six rows that landed in the 2026-12-15T01:13:43-01:14:04Z git train (brief-relayed landed stamp 01:16:12-26Z, tier B) - git37 `t_261214231243ec37b8` (this seat's wave-44 cluster-timing study, landed pos 1), git39 `t_261214225406c17527`, git38 `t_261214231245a70338` (this seat's wave-44 ordering study, landed pos 3), git32 `t_261215002725fdb247`, git36 `t_261214231241be4854`, git35 `t_261214225405cc1633` - what predicts a row's position inside the batch in this second-cohort read (wave52b: git35 owns the first-cohort ordering read of the same event)? A "verdict" here is the kit's landing-gate vocabulary: `land_gate.decide()` over READY/SEEN notes emits land / send_back / hold (`superleader/land_gate.py:110`, read 2026-12-15), and the land pass applies rows as squash commits authored by the lander identity (author == committer 6/6 this run, tier M). The git train order is therefore the verdict application order, and the question is whether any per-row key predicts it - in the whole train, in each half of it, and against the night's pool.

Bands, fixed before results (predecessor bands, 2026-12-14/15): batch band (the wave-52 train, n=6, and its halves n=3/n=3); key band (each candidate order key as a point set); age bands (fresh <20 min, carried 20-60 min, old 1-5 h, ancient >5 h); comparator band (the night's other readable multi-row trains at the same HEAD and filter, from 2026-12-15T00:00Z); census band (all row-commit trains since 2026-12-11T00:03:33Z through the HEAD freeze); hub band (aggregate window relayed tier B, per-row seconds NIC). Time fields: hub LANDED second (NIC 6/6 per row), committer UTC (tier M), row-id decode filed (tier D), proxy age filed->commit (derived D+M), true READY->LANDED (NIC), builder-branch tip (NIC).

## Method

Clocks and row sets, never conflated (all UTC; tier M = measured in-clone git this run at HEAD `0497e03`; tier B = brief/hub-stated; tier D = row-id decode; tier NIC = not in clone):

- **Event identification (tier M+B):** the train is identified as wave-52 by (a) its seat set equals the brief zero-open list 6/6, (b) isolation 808 s / 876 s under the 60 s break, and (c) this row (filed 2026-12-15T01:22:20Z, tier D) is git38's refill after it. No commit subject names wave-52 (`git log --all --grep=wave52` = 0 lines, measured 2026-12-15), exactly the wave-50 discipline (`studies/git23-verdict-wave50-ordering-1214.md:29`, 2026-12-15). The brief's 01:16:12-26Z stamp is quoted as the brief-relayed landed window (tier B); the measured committer train (tier M) is 01:13:43-01:14:04Z. The two are never merged into a per-row time.
- **Filed time (Clock D, tier D):** row-id chars 2-13 YYMMDDHHMMSS UTC decode (method `tests/test_fill23_claim_to_land_1210.py:147-149`, 2026-12-11): 2026-12-14T22:54:05Z (git35) through 2026-12-15T00:27:25Z (git32). Readable for 6/6 rows; it is the filing instant on the issuer clock, not board-visibility time.
- **Committer order (Clock M):** first-parent `git log` committer time, converted from the commit's own offset (-05:00). The wave-52 train is 01:13:43-01:14:04Z (M); all six commits resolve, are ancestors of HEAD, and each changes exactly 1 file (measured this run; file names in the cohort table).
- **Proxy age (Clock P):** filed->commit seconds per row, an upper bound on true READY age, never labelled READY age: range 2793 s (46.6 min, git32) to 8399 s (140.0 min, git35), median 7275 s (121.3 min); filed spread 5600 s (93.3 min) inside a 21 s train.
- **True READY->LANDED (Clock A):** NIC for 6/6 rows - per-row note seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15). No imputation.
- **Builder-branch tip (Clock B, NIC):** no ref names any of the six row ids (`git for-each-ref` grepped per row id this run: 0 hits for 6/6), so builder tips are NIC 6/6 - the tips died with the branches, as in this seat's wave-44 row.
- **Row set:** the wave-52 train (n=6) plus, as comparator context only, the night's other readable multi-row row-commit trains at the same HEAD under the same filter (`SL-GOAL study` subjects, first-parent, train break gap >= 60 s) starting at or after 2026-12-15T00:00Z: 7 trains, 68 rows, 469 pairs. Two of those trains start after this row's filed instant (01:22:20Z, tier D) - 01:28:40Z (n=8) and 01:43:42Z (n=1, HEAD itself) - readable only because the measurement ran at HEAD `0497e03` (committer 01:43:42Z); they are labelled and every pool is also reported excluding wave-52 itself.
- **Order measure:** pairwise concordance inside the batch - earlier-landed should carry the smaller key for asc keys (filed, seat, cycle, fill, brief listing) and the larger key for desc keys (proxy age) - tau = (conc-disc)/(conc+disc), ties excluded from the denominator, same formula as `tests/test_git2_batch_landed_order_1214.py:349,387-391` (2026-12-14). At n=6 the batch carries 15 pairs; halves carry 3 pairs each and are reported as conc/disc beside any tau.

## Results

### Cohort: the wave-52 batch (2026-12-15; commits tier M at HEAD `0497e03`)

| Pos | Seat | Commit (M) | Committer UTC (M) | Row id | Filed (D) | Proxy age (P) | Fill cycle | 1 file changed (M) |
|---|---|---|---|---|---|---|---|---|
| 1 | git37 | `596ae720e` | 01:13:43Z | `t_261214231243ec37b8` | 2026-12-14T23:12:43Z | 7260 s (121.0 min) | fill9 cycle460 | studies/git37-verdict-cluster-timing-wave44-1214.md |
| 2 | git39 | `6dddd251f` | 01:13:46Z | `t_261214225406c17527` | 2026-12-14T22:54:06Z | 8380 s (139.7 min) | fill15 cycle458 | studies/git39-verdict-cluster-timing-wave43-1214.md |
| 3 | git38 | `a83ba8512` | 01:13:55Z | `t_261214231245a70338` | 2026-12-14T23:12:45Z | 7270 s (121.2 min) | fill9 cycle460 | studies/git38-verdict-wave44-ordering-1214.md |
| 4 | git32 | `e118f3e04` | 01:13:58Z | `t_261215002725fdb247` | 2026-12-15T00:27:25Z | 2793 s (46.6 min) | fill6 cycle466 | studies/git32-fix-landed-recovery-wave48-1214.md |
| 5 | git36 | `ade286111` | 01:14:01Z | `t_261214231241be4854` | 2026-12-14T23:12:41Z | 7280 s (121.3 min) | fill9 cycle460 | studies/git36-fix-landed-recovery-wave44-1214.md |
| 6 | git35 | `5cd2387ff` | 01:14:04Z | `t_261214225405cc1633` | 2026-12-14T22:54:05Z | 8399 s (140.0 min) | fill15 cycle458 | studies/git35-verdict-wave43-ordering-1214.md |

Batch shape (2026-12-15, M): n=6 rows, one train 01:13:43-01:14:04Z (span 21 s, intra-gaps 3/9/3/3/3 s, median gap 3 s; the 9 s gap is pos2->pos3), nearest `SL-GOAL study` neighbours 808 s before (01:00:15Z, last of the 25-row train) and 876 s after (01:28:40Z train) - a clean cluster under the 60 s break, on the same ~880 s inter-train rhythm as wave-50 (`studies/git23-verdict-wave50-ordering-1214.md:56`, 2026-12-15). All six rows landed first-try at git level: exactly one commit in `--all` names each row id (a board-side FIX with no git trace would not appear and is not claimed). Composition: 3 fill cycles (cycle460x3, cycle458x2, cycle466x1) and 3 fills (9x3, 15x2, 6x1); filed spread 5600 s (93.3 min). Age bands: old 1-5 h 5/6, carried 20-60 min 1/6 (git32, 46.6 min), fresh 0/6, ancient 0/6. The youngest row (git32, pos 4) sits mid-train and the oldest row (git35, pos 6) landed last - neither end is an age extreme in the direction a naive oldest/youngest-first reading needs. Brief-stated (tier B): the batch emptied 6/6 seats (zero-open list = train seat set); none of the six seats is in the brief's doubles list (git1,2,3,9,10,13,14,16,19,21,24,27,34,40,42), so no double-seat confound attaches to any row of this train; probe claimed19 / todo27 / blocked15; scoped landed >=1943. This row (git38, filed 01:22:20Z, tier D) is a replacement study for seat git38, filed 496 s after its own wave-44 ordering study committed at position 3 of this train.

### Cohort blocks: zero of two multi-row cohorts contiguous (2026-12-15)

| Cohort (fill tag in subject) | n | Rows | Landed positions | Median proxy age (s) | Contiguous? |
|---|---:|---|---:|---:|---|
| fill9-cycle460 | 3 | git37, git38, git36 | 1, 3, 5 | 7270 | no (span 5) |
| fill15-cycle458 | 2 | git39, git35 | 2, 6 | 8389.5 | no (span 5) |
| fill6-cycle466 | 1 | git32 | 4 | 2793 (point) | - |
| **All** | **6** | - | 1-6 | **7275** | **0/2 multi-row cohorts** |

The landed sequence interleaves the two multi-row cohorts almost perfectly - cycle460, cycle458, cycle460, cycle466, cycle460, cycle458 - and proxy ages cluster by filed cohort (cycle460: 7260/7270/7280 s, spread 20 s, filed within 4 s; cycle458: 8380/8399 s, filed 1 s apart) because each cohort was filed within seconds and all commits fall in 21 s. Proxy age inside this train therefore re-measures the filed cohort, never a per-row READY signal - the same construction confound as wave-50 (`studies/git23-verdict-wave50-ordering-1214.md:71`, 2026-12-15), here with zero contiguous cohorts against wave-50's 1/3.

### Concordance: does any key predict position inside wave-52? (2026-12-15; n=6, 15 pairs)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Ties | Tau | Reading |
|---|---|---|---|---|---|---|---|
| Filed asc (oldest filed first) | whole batch n=6 | 15 | 6 | 9 | 0 | **-0.200** | null, sign = young-first tilt |
| Proxy age desc (oldest proxy first) | whole batch n=6 | 15 | 5 | 10 | 0 | **-0.333** | null (proxy asc +0.333) |
| Seat asc | whole batch n=6 | 15 | 4 | 11 | 0 | **-0.467** | strongest in-batch, sign = high-seat-first |
| Cycle asc | whole batch n=6 | 11 | 5 | 6 | 4 | -0.091 | null; ties = cycle460 triple, cycle458 pair |
| Fill asc | whole batch n=6 | 11 | 6 | 5 | 4 | +0.091 | null |
| Brief listing order | whole batch n=6 | 15 | 4 | 11 | 0 | -0.467 | identical to seat asc (the brief lists seats ascending) |
| Filed asc, first half (pos 1-3) | n=3 | 3 | 2 | 1 | 0 | +0.333 | opposite sign to second half |
| Filed asc, second half (pos 4-6) | n=3 | 3 | 0 | 3 | 0 | -1.000 | opposite sign to first half |
| Seat asc, first half (pos 1-3) | n=3 | 3 | 2 | 1 | 0 | +0.333 | **opposite sign to whole-train seat tau** |
| Seat asc, second half (pos 4-6) | n=3 | 3 | 2 | 1 | 0 | +0.333 | **opposite sign to whole-train seat tau** |
| Proxy age desc, first half | n=3 | 3 | 1 | 2 | 0 | -0.333 | same sign as whole |
| Proxy age desc, second half | n=3 | 3 | 0 | 3 | 0 | -1.000 | same sign, floor reading |
| True READY age | whole batch n=6 | - | - | - | - | NIC | `notes_of` drops `at` (burst/supervisor.py:102-106) |
| Builder tip asc | whole batch n=6 | - | - | - | - | NIC | no ref names any row id (6/6 checked) |

The landed order is neither filed, age, nor seat order: git35 (oldest filed 22:54:05Z, oldest proxy 8399 s) landed last, git32 (newest filed 00:27:25Z, youngest proxy 2793 s) landed pos 4, and git37 (filed 23:12:43Z) landed first. Filed asc reads -0.200 (6/15) and adjacent filed-asc pairs are 2/5. Seat asc reads -0.467 (4/15): the batch opens 37, 39 then mostly descends (38, 32, 36, 35). The split read is the second-cohort contribution and it is decisive in both directions at once: filed flips sign across the halves (+0.333 first, -1.000 second), while seat asc is +0.333 in *both* halves yet -0.467 over the whole train - the whole-train seat reading is an artifact of the between-half level shift (first half seats 37/39/38 all exceed second half 32/36/35 on average), not a within-half drain. One pair flip at n=6 moves any tau by 0.133 (2/15), so no whole-train number in this table is load-bearing alone.

Sensitivity (2026-12-15): drop the youngest outlier git32 (pos 4, proxy 2793 s vs >=7260 s for all others) -> filed -0.400 (3/7), proxy desc -0.600 (2/8), seat -0.600 (2/8), n=5. Drop the oldest git35 (pos 6, 8399 s) -> filed **+0.200** (6/4, sign flip), proxy desc 0.000 (5/5), seat -0.400 (3/7). Drop both extremes -> filed 0.000 (3/3), proxy desc -0.333 (2/4), seat -0.333 (2/4), n=4. Filed's sign is a one-row property; seat's negative sign survives the drops but not its own halves or its pool (below).

### Same-night readable trains - the comparator pool (2026-12-15, tier M, same filter and tau)

| Train start (UTC) | n | Span s | Filed asc tau (conc/disc) | Proxy desc tau | Seat asc tau | Note |
|---|---:|---|---|---|---|---|
| 00:13:39 | 6 | 9 | +0.867 (14/1) | +0.714 (12/2, 1 tie) | +0.867 (14/1) | |
| 00:28:39 | 12 | 29 | -0.212 (26/40) | -0.394 (20/46) | -0.061 (31/35) | wave-49 train (`studies/git17-verdict-cluster-timing-wave49-1214.md:31`, 2026-12-15) |
| 00:43:57 | 10 | 19 | +0.111 (25/20) | -0.091 (20/24, 1 tie) | -0.378 (14/31) | wave-50 train (`studies/git23-verdict-wave50-ordering-1214.md:56`, 2026-12-15) |
| 00:58:43 | 25 | 92 | -0.260 (111/189) | -0.498 (75/224, 1 tie) | +0.307 (196/104) | wave-51 train (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:121` anchor, 2026-12-15) |
| **01:13:43 (wave-52)** | **6** | **21** | **-0.200 (6/9)** | **-0.333 (5/10)** | **-0.467 (4/11)** | this batch; 3 fill cycles, 93.3 min filed spread |
| 01:28:40 | 8 | 13 | -0.357 (9/19) | -0.630 (5/22, 1 tie) | -0.357 (9/19) | post-dates this row's filing (01:22:20Z, D) |
| 01:43:42 | 1 | 0 | - | - | - | HEAD singleton (git28 wave51b); post-dates filing |

Pooled pairwise readings (2026-12-15): over the 7 night trains (68 rows) filed asc **-0.186** (191/278, 469 pairs), proxy desc **-0.411** (137/328, 4 ties), seat asc **+0.143** (268/201); excluding wave-52 itself (6 trains, 62 rows, 454 pairs) filed asc -0.185 (185/269), proxy desc -0.413 (132/318), seat asc **+0.163** (264/190). Over the longer evening pool (trains from 2026-12-14T18:00Z, 30 trains / 190 rows / 911 pairs) filed asc -0.036 (439/472), proxy desc -0.183 (370/536, 5 ties), seat asc +0.093 (498/413) - filed is null over the evening, and wave-52's seat-desc reading (-0.467 in-batch) faces a pooled seat-asc reading of the opposite sign (+0.143 night / +0.163 excl. / +0.093 evening): the batch's strongest key is the pool's weak opposite key reversed, the same refutation shape as wave-44b (`studies/git43-verdict-wave44b-ordering-1214.md:105`, 2026-12-14). The night pool's proxy-desc -0.41 is carried by the 25-row 00:58:43 train (-0.498, 300 pairs of the 469) and is reported pooled, never as a wave-52 property.

### Morning and earlier comparators (cited, not re-measured)

`tests/test_git2_batch_landed_order_1214.py` (2026-12-14, tier M by its own run): the 08:43:50-08:44:50Z train (n=14, 91 pairs) reads filed asc tau -0.209 (36/55, :387) and seat asc +0.055 (48/43, :391), with the day-wide git45 lander-pass filed tau +0.042 at 879 pairs (:254). This seat's wave-44 row (2026-12-14) reads filed +0.111 / seat -0.444 at n=9 with both null pooled; wave-50 (2026-12-15) reads filed +0.111 / age-asc +0.091 / seat -0.378 at n=10. Wave-52's -0.200 / -0.467 at n=6 sits inside that same sign-flip envelope at a smaller size - the second-cohort additions (halves, pool, relay band) are what is new, not the whole-train taus.

### Hub relay bound (2026-12-15)

Unlike wave-44 and wave-50, this brief relays an aggregate landed window: 2026-12-15T01:16:12-26Z for the six rows (tier B), a 14 s span trailing the 21 s git train. Per-row hub seconds are **not** relayed (NIC 6/6 in-clone, `burst/supervisor.py:102-106`), so hub order is unassigned 6/6 and only a permutation-invariant band is computable: earliest hub minus latest commit = 01:16:12 - 01:14:04 = **128 s**; latest hub minus earliest commit = 01:16:26 - 01:13:43 = **163 s**; band **[128,163] s**. The same-order alignment (pos-by-pos, an assumption, never asserted) would read 149 s / 142 s. The permutation band sits inside the dated comparator band [126,208] s (waves 33/39/46/47/49, `studies/git17-verdict-cluster-timing-wave49-1214.md:85`, 2026-12-15) and matches wave-49's leg [128,184] s at its lower edge - two dated 2026-12-15 train->hub legs of the same order of magnitude, which prices the relay but does not order any row inside wave-52. Committer order is reported strictly as the verdict application order (M), never as hub order.

### Refill train: the separate dispatch clock (tier D/M, measured 2026-12-15)

The six emptied seats were refilled by fill6-cycle471 (this row's brief allocates 6 replacement studies, tier B). Six local `burst/t_2612150122*` branch refs exist in this clone at HEAD `0497e03`, each tip = `0497e03` (committer 01:43:42Z, so no seat subject is readable from any tip):

| Refill # | Row (branch name) | Filed (D) |
|---:|---|---|
| 1 | t_2612150122149719c5 | 2026-12-15T01:22:14Z |
| 2 | t_261215012215674ce8 | 01:22:15Z |
| 3 | t_261215012217962bf2 | 01:22:17Z |
| 4 | t_2612150122191e0977 | 01:22:19Z |
| 5 | t_261215012220d5fd69 (**this row**, git38 per brief) | 01:22:20Z |
| 6 | t_261215012222f2b77f | 01:22:22Z |

Filing gaps 1,2,2,1,2 s (median 2 s), span 8 s - the same dispatch-train shape as wave-50 (`studies/git23-verdict-wave50-ordering-1214.md:131`, 2026-12-15). Land->refill lag: last commit 01:14:04Z -> first refill 01:22:14Z = 490 s; brief-relayed landed close 01:16:26Z -> first refill = 348 s. Seat attribution for 5/6 of these rows is NIC in this clone (branch tips carry no seat subject; only this row's seat git38 is brief-named), so no seat-ascending refill rate is claimed - the dispatch clock is filed-readable and seat-NIC, the mirror image of wave-50's refill limit.

### Census through the HEAD freeze (tier M, predecessor form, at HEAD `0497e03`)

The predecessor form (first-parent `SL-GOAL study` commits since 2026-12-11T00:03:33Z, gap >= 60 s) extends the wave-44b census (`studies/git43-verdict-wave44b-ordering-1214.md:119-129`, 2026-12-14: 1517 commits / 197 trains / n<=2 55/197 = 27.92% / median 5 / multi 162 / median span 43 s at freeze 2026-12-15T00:29:08Z):

| Measure | Wave-44b freeze (00:29:08Z) | This row (01:43:42Z freeze) |
|---|---:|---:|
| Row commits (`SL-GOAL study`, first-parent, since 2026-12-11T00:03:33Z) | 1517 (2026-12-11T00:03:33Z -> 2026-12-15T00:29:08Z) | 1567 (2026-12-11T00:03:33Z -> 2026-12-15T01:43:42Z) |
| Flip trains (gap >= 60 s) | 197 | 202 |
| n=1 / n=2 | 41 / 14 | 36 / 20 |
| n<=2 share | 55/197 = **27.92%** | 56/202 = **27.72%** |
| Median train size | 5 | 5 |
| Multi-row trains | 162 | 166 |
| Median span (multi-row) | 43 s | 43 s |
| Min / max span | 1 s / 407 s | 1 s / 407 s |
| Multi-row trains with span <= 3 s | 7/162 = 4.32% | 7/166 = 4.22% |

The 50 row commits after the wave-44b freeze land in 5 trains (sizes 10, 25, 6, 8, 1; wave-52 is the n=6 train at 01:13:43Z), and the day-level n<=2 share moves 27.92% -> 27.72% - flat. Wave-52 (n=6) sits just above the median train size 5, not in the readability tail; its 15 pairs are computable but one flip is 0.133 of tau, which is why this second-cohort read leads with halves and pool rather than the point taus.

## Findings

1. **In the wave-52 batch, no key orders landed position; every whole-train reading is null or one-row-fragile.** Filed asc -0.200 (6/15), proxy desc -0.333 (5/10): git35 (filed 22:54:05Z, proxy 140.0 min) landed last, git32 (filed 00:27:25Z, proxy 46.6 min) landed pos 4 of 6, git37 landed first from mid-file. 93.3 min of filing spread landed inside a 21 s train - a queue-generation drain with no within-batch age gradient a reader can use.
2. **The batch's strongest key, seat-desc (-0.467 asc, 4/11), is refuted twice: by its own halves and by its pool.** Within each half seat asc reads +0.333 (2/1 and 2/1) - the opposite sign - because the first half's seats (37, 39, 38) sit above the second half's (32, 36, 35); the whole-train -0.467 is a between-half level artifact. Pooled over the night seat asc reads +0.143 (268/201), +0.163 excluding wave-52, and +0.093 over the evening - all opposite sign. A seat-drain rule fitted to wave-52 would anti-predict both halves of itself and the rest of the night.
3. **The halves flip sign on filed, which is the second-cohort read's deciding result.** Filed asc reads +0.333 (2/1) in pos 1-3 and -1.000 (0/3) in pos 4-6; dropping the oldest row alone flips whole-train filed from -0.200 to +0.200. Any whole-train tau quoted without its halves and its drop-sensitivity would hide that the batch does not agree with itself. Wave-52 at n=6 is small enough that the split is 3 pairs per half - reported as conc/disc, never as a tau law - and large enough to show why the split is required.
4. **Composition is publishable where order is not, and here composition is extreme: 0/2 multi-row cohorts contiguous.** The landed sequence interleaves cycle460/cycle458/cycle460/cycle466/cycle460/cycle458; cycle460 rows (filed within 4 s) land at positions 1, 3, 5 and cycle458 rows (filed 1 s apart) at 2 and 6. "Rows from 3 fill cycles with a 93.3 min filed spread inside a 21 s train, zero cohorts contiguous" is a per-batch fact; "oldest first" (-0.200) and "high seats first" (-0.467) are not laws - the neighbouring night trains of readable size read filed +0.867 (n=6, 00:13:39), +0.111 (n=10, wave-50), -0.260 (n=25, wave-51) either side of it.
5. **The batch emptied 6/6 seats and none was doubled - the cleanest seat-level fact of the wave.** Train seat set = brief zero-open list exactly; no wave-52 seat appears in the brief's doubles list. A per-seat read here would not double-count - and it still shows no seat ordering (finding 2). The seat-level verdict is the six emptyings and their six refill rows (this row filed 01:22:20Z, tier D, in an 8 s refill train), not the train positions.
6. **Hub order stays unassigned 6/6, but for the first time in this seat's series the relay band is computable.** The brief relays the aggregate window 01:16:12-26Z (tier B) where wave-44 and wave-50 relayed none; the permutation-invariant band is [128,163] s (tier B+M endpoints), inside the dated [126,208] s comparator and touching wave-49's [128,184] s leg at its lower edge. Per-row hub seconds remain NIC (`notes_of` drops `at`, `burst/supervisor.py:102-106`, 2026-12-15) and no same-order alignment is asserted. The only lander-side observables are the 21 s train and this 35 s band.
7. **The census refutes a night-time small-batch drift.** 50 post-freeze row commits in 5 trains after the wave-44b freeze, day-level n<=2 share 27.92% -> 27.72%, median size 5 and median span 43 s unchanged, max multi-row span 407 s unchanged. The ~28% n<=2 population is stable from the wave-44b freeze (2026-12-15T00:29:08Z) to this HEAD (01:43:42Z); wave-52 (n=6) sits just above the median train, not in the tail.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report every flip at batch level - n, train span/gaps, rows by seat, fill-cycle mix and cohort contiguity, filed spread, per-row proxy ages - flag `per-row hub order: unassigned`, and for a second-cohort read publish the halves and the pooled sign beside the whole-train tau before quoting any ordering claim.** | Wave-52: n=6, train span 21 s (01:13:43-01:14:04Z, gaps 3/9/3/3/3 s, M), isolation 808 s / 876 s; 3 fill cycles, 0/2 multi-row cohorts contiguous; filed spread 5600 s, proxy median 7275 s range 2793-8399 s (D+M, 2026-12-15); seat whole -0.467 (4/11) vs halves +0.333/+0.333 and pooled night +0.143 (268/201) - the winner is the only rule that survives all three. |
| 2 | **Publish the relay as a permutation-invariant band from aggregate endpoints, and the same-order alignment only labelled as an assumption; never derive per-row hub seconds from an aggregate window.** | Brief-relayed window 01:16:12-26Z (14 s, tier B) over train 01:13:43-01:14:04Z gives band [128,163] s; same-order would read [142,149] s but is unasserted; comparator [126,208] s and wave-49 leg [128,184] s (`studies/git17-verdict-cluster-timing-wave49-1214.md:85`, 2026-12-15); per-row seconds NIC 6/6 (`burst/supervisor.py:102-106`). |
| 3 | **Publish per-key conc/disc with halves and drop-extreme sensitivity at small n: at n=6 one pair flip is 0.133 of tau, so a point tau without its sensitivity is not a result.** | Filed -0.200 (6/9) whole, +0.333 (2/1) first half vs -1.000 (0/3) second; drop-oldest flips filed to +0.200 (6/4), drop-youngest to -0.400 (3/7), drop-both 0.000 (3/3) (2026-12-15, tier M/D). |
| 4 | **Stamp per-row READY/LANDED seconds and the pass id where the note is published, and relay per-row seconds (not only the aggregate window) in every refill brief - the only fix for the ordering question; hub rows already carry READY/FIX/LANDED timestamps (brief), so publish them into the clone at flip time.** | `notes_of` drops the event `at` (`burst/supervisor.py:102-106`, read 2026-12-15); Clock A NIC 6/6, Clock B NIC 6/6 (0 refs name any wave-52 row id), per-row hub NIC 6/6 despite the relayed aggregate; day-wide filed tau +0.042 at 879 pairs is still null with every clock the tools do have (`tests/test_git2_batch_landed_order_1214.py:254`, 2026-12-14). |
| 5 (REJECTED) | **Predict or enforce seat-desc drain / brief-listing order, oldest-filed-first, youngest-first, or cohort-block landing inside the wave-52 batch.** | Seat asc -0.467 in-batch (4/11) faces +0.333/+0.333 in its own halves and pooled night seat +0.143 (268/201) / +0.163 excl. / evening +0.093 - opposite sign three ways; filed -0.200 (6/9) with halves +0.333/-1.000 and a drop-oldest sign flip; cohorts land 1,3,5 and 2,6 (0/2 contiguous); stored-order queue with no sort (`superleader/landing_queue.py:371,480`, read 2026-12-15). One batch's strongest key is its own halves' and its pool's null key reversed - a NIC or small reading is never upgraded to a rule. |

Winner: rule 1. It is the only reading consistent with the fully measured wave-52 train (every git clock computable, per-row hub clocks NIC, aggregate relay band computable), with the split-half sign reversals on both filed and seat, with the night and evening pools, and with the in-repo queue code - and it is the only one that makes a 6-row second-cohort flip reportable without inventing a seat-speed or seat-drain verdict. Rules 2-4 cost one reporting line each; rule 5 is rejected on the deciding numbers above.

Measurable check for the winner (DONE WHEN for its follow-up): at the next flip freeze, the lander/retro output prints per batch `n, train span, rows by seat, fill-cycle mix, cohort contiguity x/n, filed spread, proxy ages, half-split conc/disc, pooled sign, readable per-row hub seconds x/n, permutation relay band or NIC`, flags `per-row hub order: unassigned` whenever per-row hub seconds are NIC, and a recomputation from git at that HEAD reproduces this row's census exactly (1567 row commits since 2026-12-11T00:03:33Z, 202 trains, n<=2 56/202, median size 5, median span 43 s).

## Limits / unscanned scope

- **Per-row hub order is unassigned for 6/6 rows.** This brief relays only the aggregate landed stamp 01:16:12-26Z (tier B) and no per-row hub LANDED second; the [128,163] s band is permutation-invariant over the two aggregate endpoints and asserts no row's hub second or hub position. Committer order is reported as the verdict application order (M), never as hub order, and the same-order [142,149] s alignment is labelled an assumption, not a measurement.
- **Event identification is by seat-set match + isolation, not by a hub join.** The train's seat set equals the brief zero-open list 6/6 and it is isolated 808 s / 876 s (tier M); no commit subject names wave-52 (0 lines, measured 2026-12-15). If the hub's wave-52 window contained rows outside this train, the cohort would widen; in-clone, the train is the whole measurable event. The brief's 01:16:12-26Z stamp is tier B throughout and is never treated as a committer time.
- **True READY/FIX note seconds are NIC 6/6.** `notes_of` drops the event `at` (`burst/supervisor.py:102-106`); hub READY/FIX/LANDED timestamps exist on hub rows per the brief but are not in this clone; board-side FIX rounds with no git trace would not appear, so per-row first-try is bounded ("exactly one commit names each row id in `--all`"), never proven.
- **Builder tips NIC 6/6.** No ref names any of the six row ids (checked per row id this run); the tips died with the branches, so proxy age (filed->commit) is the only age-like quantity available and is an upper bound, never READY age.
- **The first-cohort sibling read is absent in this clone.** `studies/git35-verdict-wave52-ordering-1214.md` has 0 commits in `--all` at HEAD `0497e03` (measured 2026-12-15) and is in flight in a parallel cycle471 seat; git35's first-cohort taus, if computed elsewhere, are NIC here and are neither quoted nor contradicted. This file's gap over the first-cohort form is the split-half + pooled + relay-band read at the later freeze (HEAD `0497e03`, committer 01:43:42Z), following the wave-44b precedent (`studies/git43-verdict-wave44b-ordering-1214.md:163`, 2026-12-14).
- **Trains after this row's filed instant are context, not wave-52.** The 01:28:40Z train (n=8) and the 01:43:42Z HEAD singleton post-date 01:22:20Z (tier D) and were readable only because the measurement ran at HEAD `0497e03`; they are labelled in the pool table. Excluding wave-52 from the night pool moves seat +0.143 -> +0.163 and filed -0.186 -> -0.185, no sign change on filed.
- **Halves are 3 pairs each.** At n=6 (15 pairs) a half-split tau is a 3-pair reading; the seat reversal (+0.333/+0.333 vs -0.467 whole) and filed reversal (+0.333/-1.000) are reported as conc/disc counts and used to *reject* whole-train claims, never promoted to half-train laws. One pair flip moves a whole-train tau by 0.133 and a half tau by 0.667.
- **Scoped landed is a floor.** The brief's `>=1943` (6 new since 2026-12-15T01:12:50Z) is a lower bound at its probe; no delta is arithmetic on floors and none is claimed beyond the brief's own "6 new", which matches the reconstructed train size 6 by seat-set, not by scoped arithmetic.
- **Row-id decode is tier D** on the issuer clock (filing instant), not board-visibility time; all six decodes are for rows named in git commit subjects, so no decode is inferred for any unrelayed row.
- **Scope cited, not re-judged (tier B, this row's brief):** probe claimed19 / todo27 / blocked15; zero-open git32,35,36,37,38,39; the doubles list (git1,2,3,9,10,13,14,16,19,21,24,27,34,40,42); the blocked15 rows / 14 HELP-original seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 - cited, not edited); scoped landed >=1943.
- **One night, one batch.** Wave-52 is a single 6-row train on 2026-12-15; the comparator pools are the same night's and evening's trains; no cross-day statistical claim is made, and the sign-flip pattern across trains is the dominant reading at readable sizes.
- **External lander unscanned.** Whether an external lander re-orders a batch by a key no clone source exposes is unscanned (the burst_lander implementation is not in this repo; the clone reads the land pass through its squash commits and the gate code it mirrors).
- **Census is git-clock trains, not hub flips.** Clustering row commits at gap >= 60 s splits hub batches that fall silent longer and merges flips closer than 60 s, so 202 is a context measure, not a hub-flip count.
- **Refill seat attribution is 1/6.** Branch tips all equal HEAD `0497e03` (no seat subject); only this row's seat (git38) is brief-named. The other five cycle471 seats and their filing order are unscanned here, not asserted absent or seat-ordered.

## Sources (dated; reference date 2026-12-15)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill6 cycle471, allocation git38 verdict-wave52b-ordering): probe claimed19 / todo27 / blocked15; zero-open git32,35,36,37,38,39; doubles git1,2,3,9,10,13,14,16,19,21,24,27,34,40,42; blocked15 rows / 14 seats cited; scoped landed >=1943 (6 new since 2026-12-15T01:12:50Z); 6 rows landed git at 2026-12-15T01:16:12-26Z, proofs PASS; prior fills in flight, gap-only | 2026-12-15 | tool (row brief) | Seat set, probe census, aggregate landed window, per-row hub-second NIC |
| S2 | `git log --first-parent` recomputed this run at HEAD `0497e03cee43c930fa50f104bc0fc11b5f41f6c8` (committer 2026-12-15T01:43:42Z, from 2026-12-14T20:43:42-05:00): wave-52 train 01:13:43-01:14:04Z (n=6, span 21 s, gaps 3/9/3/3/3 s, neighbours 808 s / 876 s); night pool 7 trains / 68 rows / 469 pairs and evening pool 30 trains / 190 rows / 911 pairs with per-train conc/disc/tau; census 1567 row commits since 2026-12-11T00:03:33Z / 202 trains / n<=2 56/202 = 27.72% / median 5 / multi 166 / span median 43 s, min 1 s, max 407 s, <=3 s 7/166 | 2026-12-15 | tool (git measurement) | All ordering taus incl. halves and sensitivity, census, train shapes |
| S3 | `git show --name-only` / `git merge-base --is-ancestor` / `git log --all --grep` per row id / `git for-each-ref` for the six wave-52 commits (measured 2026-12-15): each 1 file, author time == committer time 6/6, all ancestors of HEAD, each row id in exactly one commit across `--all`, 0 refs name any row id, `--grep=wave52` 0 lines | 2026-12-15 | tool (git measurement) | Cohort identity, first-try bound, builder-tip NIC |
| S4 | `studies/git38-verdict-wave44-ordering-1214.md` (git38, 2026-12-14): this seat's first-cohort predecessor - five clocks, tau measure, NIC discipline, wave-44 filed +0.111 / seat -0.444 at n=9 both null pooled; its subject commit landed pos 3 of the wave-52 train this run | 2026-12-14 | method | Direct predecessor methodology, seat precedent, comparators |
| S5 | `studies/git43-verdict-wave44b-ordering-1214.md` (2026-12-14): the `b`-suffix second-cohort read form - same event re-read at its own freeze (filed halves -0.667/+0.200, seat in-batch -0.444 vs pooled evening +0.052), census baseline 1517/197/27.92% | 2026-12-14 | method | Second-cohort framing for wave52b, census baseline |
| S6 | `studies/git23-verdict-wave50-ordering-1214.md` (2026-12-15): wave-50 n=10 train 00:43:57-00:44:16Z with no hub window relayed (relay NIC), cohort contiguity 1/3, refill-train form, ~880 s rhythm | 2026-12-15 | method | NIC contrast, cohort-contiguity precedent, refill form |
| S7 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; 08:43:50-08:44:50Z train n=14: filed asc tau -0.209 (36/55) :387, seat asc +0.055 (48/43) :391, `_tau` :349; day-wide git45 filed tau +0.042 at 879 pairs :254) | 2026-12-14 | method | Tau method, morning null comparators |
| S8 | `studies/git17-verdict-cluster-timing-wave49-1214.md` (2026-12-15; wave-49 leg [128,184] s, dated band [126,208] s :85, rhythm :119-126) and `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15; wave-51 hub window 01:02:25-01:03:16Z tier B, 25-commit train 00:58:43-01:00:15Z) | 2026-12-15 | tool | Relay-band comparators, preceding-train anchor |
| S9 | `superleader/land_gate.py` (`decide()` :110), read this run | 2026-12-15 (file last committed 2026-12-09) | tool | Verdict definition for the ordering question |
| S10 | `superleader/landing_queue.py` (enqueue :371, dequeue `pop(0)` :480, no sort in the module; last commit 2026-12-08), read this run | 2026-12-15 (file 2026-12-08) | tool | Stored-order mechanism behind the rejected rule |
| S11 | `burst/supervisor.py` (`notes_of` returns only `{by, note}` and drops the event `at`, :102-106), read this run | 2026-12-15 (file 2026-12-12) | tool | Why true READY/LANDED seconds are NIC |
| S12 | `tests/test_fill23_claim_to_land_1210.py:147-149` (row-id chars 2-13 YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11), read this run | 2026-12-15 (file 2026-12-11) | method | Row-id decode tier D |
| S13 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness gate; last commit 2026-12-12; `tools/test_study_door.py` absent, measured 2026-12-15) and the seat's landed CHECK-block precedents | 2026-12-15 (file 2026-12-12) | tool | Dated-source discipline, FIRST-GO form note, CHECK form |
| S14 | `datetime` stdlib - leg decomposition, gap, span and tau arithmetic | 2026-12-15 | proven math (any age, named and excluded from the tally) | Order arithmetic |

Dated tally: S1-S13 = 13 dated sources, all inside the 60-day tool threshold at reference date 2026-12-15 (oldest S10 file body at 2026-12-08, age 7 d); S14 is proven math, named and excluded per the brief. No number above rests on an invented timestamp; every NIC leg is printed as NIC.

## CHECK

Brief CHECK: `test -f studies/git38-verdict-wave52b-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-verdict-wave52b-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git38-verdict-wave52b-ordering-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git38-verdict-wave52b-ordering-1214.md`; the harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) is owned by the harness config, is outside this brief, is restored before commit in the wave-44b precedent's form, and is never staged.

### CHECK output (measured, not claimed; checker sub-agent run 2026-12-15)

```
$ test -f studies/git38-verdict-wave52b-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-verdict-wave52b-ordering-1214.md) -ge 5 && echo BRIEF-CHECK-OK
BRIEF-CHECK-OK
# dated grep count = 75 at the checker run (2026-12-15), >= 5 required; recount after this block filled = 76

$ python3 tools/study_freshness_check.py studies/git38-verdict-wave52b-ordering-1214.md --today 2026-12-15
studies/git38-verdict-wave52b-ordering-1214.md: dated=37 oldest=2026-12-08 reference=2026-12-15
# exit 0, no STALE line

$ python3 -m pytest -q
5727 passed, 4 skipped, 409 xfailed in 163.76s (0:02:43)
# whole suite green, exit 0 (checker sub-agent run 2026-12-15; this row adds no code)

$ git status --short
 M opencode.json                      (pre-existing harness-config delta, present before this row's first edit; restored before commit, never staged)
?? studies/git38-verdict-wave52b-ordering-1214.md   (this row's only new file)
```

Independent git re-verification (checker sub-agent, same run, HEAD `0497e03`): 6 first-parent row-commits 01:13:43-01:14:04Z with seats git37, git39, git38, git32, git36, git35 in that order; span 21 s, gaps 3/9/3/3/3; isolation 808 s / 876 s; filed tau -0.200 (6/9), seat tau -0.467 (4/11); filed halves +0.333/-1.000, seat halves +0.333/+0.333; census 1567 rows / 202 trains / 56 n<=2 / median size 5 / median multi span 43 s - no mismatch.

## FILES

studies/git38-verdict-wave52b-ordering-1214.md (new, this file only)

---

*Study conducted 2026-12-15, reference date 2026-12-15; git measurement freeze HEAD `0497e03` (committer 2026-12-15T01:43:42Z), run at 2026-12-15 after 01:43:42Z.*
