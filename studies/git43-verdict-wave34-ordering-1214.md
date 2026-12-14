# git43 verdict-wave34-ordering 1214: verdict ordering inside the wave-34 batch (3-row flip, hub 20:00:28-37Z; git order exactly reverse-filed at tau -1.000, n=3, every key null pooled at +0.144)

Study date: 2026-12-14

Slug: `git43-verdict-wave34-ordering-1214` · Seat: git43 · Row: `t_261214201152e2fc7c` (SL-GOAL fill2 cycle442; allocation git43 verdict-wave34-ordering; filed 2026-12-14T20:11:52Z by row-id decode, tier D) · Refill for seat git43 emptied by the wave-34 landing · Scope: for the rows that landed `git` at 2026-12-14T20:00:28-37Z (git43 `t_261214182120534999`, git45 `t_26121409581504286a`; proofs PASS), what orders a row's landed position inside the batch - true READY age, filed time, proxy age, seat, brief listing, or stored queue order - and how must the fleet report a 3-row flip whose commits are all in-clone but whose hub seconds are relayed for only 2 of 3 rows? · Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git43-verdict-wave34-ordering-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git43-verdict-wave34-ordering-1214.md` is absent from this worktree and `git log --all --oneline -- studies/git43-verdict-wave34-ordering-1214.md` returns 0 lines (slug free at filing, per the brief's EXISTING section; `ls studies/ | grep -E 'verdict-wave34'` shows only the seat's own `verdict-wave10/17/27-ordering` files, all 2026-12-14 predecessors cited, not duplicated). The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is owned by the harness config, is outside this brief, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-34 batch - the rows landed `git` at 2026-12-14T20:00:28-37Z (git43 `t_261214182120534999` at 20:00:28Z, git45 `t_26121409581504286a` at 20:00:37Z; proofs PASS; seats git43/git45 zero-open at the probe) - what orders a row's landed position: true READY age, filed time, proxy age (filed->commit), seat, brief listing order, or stored queue order, given that all three commits ARE in-clone (tier M) but hub READY/FIX/LANDED seconds are relayed for only 2 of 3 rows? And how must the fleet report the flip so a 3-row train is never read as a seat-speed verdict? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The seat's own methodology is `studies/git43-verdict-wave27-ordering-1214.md` (git43, 2026-12-14; landed as pos 1 OF this very wave-34 batch): the five clocks (hub window B, filed D, committer M, proxy P, true READY age A), the concordance/tau order measure, the NIC discipline ("a NIC grade is never upgraded to a rule"), and its census form at HEAD `e572c233` (18:13:34Z; 1355 row commits, 170 trains, n<=2 49/170 = 28.82%). `studies/git43-verdict-wave17-ordering-1214.md` (2026-12-14) supplies the same-day small-n precedent. The tau method and the morning comparators are owned by `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; filed tau -0.209 (36/91) at :180, seat +0.055 (48/91) at :184, `_tau` at :349, asserts :387-391, day-wide filed +0.042 at 879 pairs at :254). Gap owned here: wave-34 is the day's readable 3-row batch - every row commit in-clone (the wave-27 batch was 8/8 NIC because it post-dated the freeze) - so for the first time this seat can compute real taus AND its two hub seconds are relayed, and the rule must be written at the size where a single train reads the sign-flip extreme (-1.000) while the pooled population reads null.
- **DATA:** Measured 2026-12-14 (run 22:28:37Z) in this worktree at HEAD `606b1c163fabed0f9dacf7a641e8e524bc542acd` (committer 2026-12-14T21:29:23Z, converted from 2026-12-14T16:29:23-05:00). The wave-34 batch: three first-parent commits at 2026-12-14T19:58:27Z-19:58:31Z (span 4 s, intra-gaps 2 s/2 s; nearest neighbours 888 s before and 901 s after, so a clean cluster under the 60 s train break), each exactly 1 file, each author == committer == `B4L Fleet <fleet@b4l.invalid>` (lander squash identity), all three ancestors of HEAD, and each row id present in exactly one commit across `--all` (no FIX round landed). Row-id decodes (tier D): git43 18:21:20Z, git41 15:13:31Z, git45 09:58:15Z. Hub (tier B, this row's brief): LANDED 20:00:28Z (git43) and 20:00:37Z (git45), 28-37Z window; git41's row's hub second not relayed (NIC); probe claimed24 / todo27 / blocked15, zero-open git43,45; scoped landed >=1824 with 2 borderline landings at 20:00Z; doubles list and blocked15/14 seats cited, not re-judged. Row-commit census at HEAD (predecessor form, `SL-GOAL study` subjects, gap >= 60 s): 1438 commits 2026-12-11T00:03:33Z -> 21:29:23Z, 185 trains, n<=2 54/185 = 29.19%, median size 5, 150 multi-row, median span 45.5 s, min 1 s, max 407 s, span <= 3 s 6/150 = 4.00%; 53 row commits land after the predecessor's 18:13:34Z freeze in 12 trains (sizes 1,1,1,2,3,3,4,4,5,6,8,15).
- **PLAN:** (1) stand-down above; (2) read the wave-34 batch from git at HEAD: cluster the train, verify identity (subject seat + row id, 1 file, ancestry, squash author), decode row ids for filed stamps and proxy ages; (3) grade every per-row clock M/D/B/NIC and compute the order keys vs landed position (filed asc, proxy-age desc, seat asc, brief listing, true READY age); (4) read the batch against the day's readable trains (same filter, same tau) and the cited morning comparators; (5) bound hub order from the relayed window and the commit span (lag arithmetic); (6) recompute the census in predecessor form for the n<=2 share; (7) rank the recipe with deciding numbers; (8) brief CHECK + freshness + full suite via the checker sub-agent; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids, timestamps, shas and clock tiers; every per-row clock graded and the NIC ones stated as NIC (never imputed); results tables carry n + medians/rates and per-key conc/disc/tau; ranked recipe names a winner and a rejected alternative with deciding numbers; `git status` shows only this studies file added by this row (harness `opencode.json` excluded, never staged); full suite green; freshness exit 0.

Form note: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-14), so no door pass is claimed and FIRST-GO is discharged by this embedded note, as in the seat's landed wave-17 and wave-27 studies.

## Question

For the rows that landed `git` at 2026-12-14T20:00:28-37Z - git43 `t_261214182120534999` (the wave-27 verdict-ordering study, this seat's own predecessor row), git45 `t_26121409581504286a` (the wave-4 batch-pytest-variance carrier), and the batch's third row git41 `t_261214151331651345` (wave-19 seat pace; its seat was not emptied, so the brief relays no hub second for it) - what predicts a row's position inside the batch: a verdict signal (true READY age, oldest first?), filed time, proxy age, builder-tip time, seat, or the brief's listing? A "verdict" here is the kit's landing-gate vocabulary: `land_gate.decide()` over READY/SEEN notes emits land / send_back / hold (`superleader/land_gate.py:110`; `superleader/landing_process.py:750-770`, verdict field on `RowResult`), and the land pass applies rows as squash commits authored by the lander identity `B4L Fleet <fleet@b4l.invalid>` (all three wave-34 commits are author == committer == that identity, measured this run; cf. `studies/git10-wave206-landing-1212.md:117,199-200`, 2026-12-12). The git train order is therefore the verdict application order, and the question is whether any per-row key predicts it.

Bands, fixed before results (2026-12-14): batch band (the wave-34 train, n=3); key band (each candidate order key as a point set); comparator band (the day's other readable row-commit trains at the same HEAD and filter); census band (all row-commit trains through the HEAD freeze); hub band (the brief's relayed window, tier B). Time fields: hub LANDED second (tier B), committer UTC (tier M), row-id decode filed (tier D), proxy age filed->commit (derived D+M), true READY->LANDED (NIC), builder-branch tip (NIC).

## Method

Clocks and row sets, never conflated (all UTC; tier M = measured in-clone git this run at HEAD `606b1c1`; tier B = brief/hub-stated; tier D = row-id decode; tier NIC = not in clone):

- **Hub flip instant (Clock H, tier B):** the brief's relayed window 2026-12-14T20:00:28-37Z with per-row LANDED seconds for 2 of 3 rows (git43 20:00:28Z, git45 20:00:37Z). git41's row's hub LANDED second is not relayed: NIC.
- **Filed time (Clock D, tier D):** row-id first-12-digits YYMMDDHHMMSS decode (method `tests/test_fill23_claim_to_land_1210.py:147-149`, 2026-12-11): git43 18:21:20Z, git41 15:13:31Z, git45 09:58:15Z. Readable for 3/3 rows; it is the filing instant on the issuer clock, not board-visibility time.
- **Committer order (Clock M):** first-parent `git log` committer time, converted from the commit's own offset (-05:00). The wave-34 train is 19:58:27Z-19:58:31Z (M); all three commits resolve, are ancestors of HEAD, and each changes exactly 1 file (studies/git43-verdict-wave27-ordering-1214.md +175; studies/git41-seat-wave19-pace-1214.md +124; tests/test_git45_batch_pytest_variance_wave4_1214.py +344, measured this run).
- **Proxy age (Clock P):** filed->commit seconds per row, an upper bound on true READY age, never labelled READY age: git43 5827 s (97.1 min), git41 17098 s (285.0 min), git45 36016 s (600.3 min); spread 30189 s = 8h23m09s of filing inside a 4 s train.
- **True READY->LANDED (Clock A):** NIC for 3/3 rows - per-row note seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, read this run), and while hub rows do carry READY/FIX/LANDED timestamps (per the brief), those hub stamps are not in this clone. No imputation.
- **Builder-branch tip (Clock B, NIC):** no `burst/*` ref or branch names any of the three row ids (172 burst refs measured this run; `git for-each-ref` and `git log --all --grep` per row id: zero hits), so builder tips are NIC 3/3 - the tips died with the branches, as in the seat's wave-27 row.
- **Row set:** the wave-34 train (n=3) plus, as comparator context only, the day's other readable multi-row row-commit trains at the same HEAD under the same filter (`SL-GOAL study` subjects, first-parent, train break gap >= 60 s): 18:13:21Z (n=8, boundary: ends at the predecessor's 18:13:34Z freeze), 18:28:41Z (n=15), 18:43:57Z (n=5), 18:58:45Z (n=4), 19:14:05Z (n=8), 19:29:15Z (n=6), 19:43:30Z (n=4), 20:43:37Z (n=2), 21:13:37Z (n=3). The last two post-date this row's filed instant (20:11:52Z, tier D) and were readable only because the measurement ran at 22:28Z; they are reported separately and excluded from the headline pool.
- **Order measure:** pairwise concordance inside the batch - earlier-landed should carry the smaller key for asc keys (filed, seat) and the larger key for desc keys (proxy age) - tau = (conc-disc)/(conc+disc), same formula as `tests/test_git2_batch_landed_order_1214.py:349,387-391` (2026-12-14). At n=3 the smallest readable unit: 3 pairs; a single pair is reported as n/p, never as a tau.

## Results

### Cohort: the wave-34 batch (2026-12-14; commits tier M at HEAD `606b1c1`)

| Pos | Seat | Commit (M) | Committer UTC (M) | Row id | Filed (D) | Proxy age (P) | Fill cycle | 1 file changed (M) | Hub LANDED (B) | commit->hub |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | git43 | `5e2c2f86c` | 19:58:27Z | `t_261214182120534999` | 18:21:20Z | 5827 s (97.1 min) | fill8 cycle432 | studies/git43-verdict-wave27-ordering-1214.md (+175) | 20:00:28Z | 121 s |
| 2 | git41 | `74b66c4bf` | 19:58:29Z | `t_261214151331651345` | 15:13:31Z | 17098 s (285.0 min) | fill1 cycle414 | studies/git41-seat-wave19-pace-1214.md (+124) | NIC | n/p |
| 3 | git45 | `158c30f62` | 19:58:31Z | `t_26121409581504286a` | 09:58:15Z | 36016 s (600.3 min) | fill7 cycle389 | tests/test_git45_batch_pytest_variance_wave4_1214.py (+344) | 20:00:37Z | 126 s |

Batch shape (2026-12-14, M): n=3 rows, one train 19:58:27Z-19:58:31Z (span 4 s, intra-gaps 2 s/2 s), nearest row commits 888 s before (git20 `a7ef140ea`, 19:43:39Z) and 901 s after (git34 `6fbca380c`, 20:13:32Z) - a clean cluster under the 60 s break. All three rows landed first-try at git level: exactly one commit in `--all` names each row id (no FIX round landed as changed content; a board-side FIX with no git trace would not appear and is not claimed). Three fill generations in one train: cycle432/fill8 (filed 18:21:20Z), cycle414/fill1 (15:13:31Z), cycle389/fill7 (09:58:15Z). Brief-stated (tier B): both proofs PASS; the flip emptied exactly 2 seats (git43, git45, zero-open at the probe) because pos-2's row belongs to git41, a seat that already held other open rows at the probe (git41 in the brief's doubles list); probe claimed24 / todo27 / blocked15; scoped landed >=1824 with 2 borderline landings at 20:00Z. This row (git43, filed 20:11:52Z, tier D) is the replacement study for seat git43, filed 11 min 24 s after the batch's first hub flip.

### Concordance: does any key predict position inside wave-34? (2026-12-14; n=3, 3 pairs)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tau | Reading |
|---|---|---|---|---|---|---|
| Filed asc (oldest filed first) | whole batch n=3 | 3 | 0 | 3 | **-1.000** | exact reverse-filed |
| Proxy age desc (oldest proxy first) | whole batch n=3 | 3 | 0 | 3 | **-1.000** | exact reverse-age |
| Seat asc | whole batch n=3 | 3 | 2 | 1 | +0.333 | weak |
| Brief listing order | 2 named rows | 1 | 1 | 0 | n/p | matches commit order on the only pair |
| True READY age | whole batch n=3 | - | - | - | NIC | `notes_of` drops `at` (burst/supervisor.py:102-106) |
| Builder tip asc | whole batch n=3 | - | - | - | NIC | no ref names any row id (172 burst refs measured) |

The landed git order is exactly reverse-filed: the row filed 09:58:15Z (git45) landed last (19:58:31Z), the row filed 15:13:31Z (git41) landed second, and the row filed 18:21:20Z (git43) landed first (19:58:27Z). The one relayed hub pair agrees with commit order (git43 20:00:28Z before git45 20:00:37Z, tier B). At n=3 that is 0 concordant of 3 pairs - the sign-flip extreme, not a validated rule (see the comparator pool).

### Same-day readable trains - the comparator pool (2026-12-14, tier M, same filter and tau)

| Train start (UTC) | n | Span s | Filed asc tau (conc/disc) | Proxy desc tau | Seat asc tau | Note |
|---|---|---|---|---|---|---|
| 18:13:21 | 8 | 13 | +0.500 (21/7) | +0.500 (21/7) | -0.071 (13/15) | boundary: ends at the predecessor's 18:13:34Z freeze |
| 18:28:41 | 15 | 49 | +0.010 (53/52) | -0.029 (51/54) | +0.067 (56/49) | the day's largest post-freeze train |
| 18:43:57 | 5 | 74 | 0.000 (5/5) | 0.000 (5/5) | +0.400 (7/3) | |
| 18:58:45 | 4 | 22 | +0.333 (4/2) | +0.333 (4/2) | 0.000 (3/3) | |
| 19:14:05 | 8 | 21 | +0.429 (20/8) | +0.357 (19/9) | -0.357 (9/19) | |
| 19:29:15 | 6 | 23 | +0.467 (11/4) | +0.467 (11/4) | +0.333 (10/5) | |
| 19:43:30 | 4 | 9 | -0.667 (1/5) | -1.000 (0/6) | 0.000 (3/3) | same-generation train (fill7 cycle436 trio filed 19:06:45-53Z, then the 18:21:13Z fill8 row last) |
| **19:58:27 (wave-34)** | **3** | **4** | **-1.000 (0/3)** | **-1.000 (0/3)** | **+0.333 (2/1)** | three fill generations, 8h23m of filing spread |
| 20:43:37 | 2 | 3 | -1.000 (0/1) | -1.000 (0/1) | -1.000 (0/1) | post-dates this row's filing (20:11:52Z, D) |
| 21:13:37 | 3 | 12 | -0.333 (1/2) | -0.333 (1/2) | -1.000 (0/3) | post-dates this row's filing (20:11:52Z, D) |

Pooled pairwise readings (2026-12-14): over the 8 trains through this row's filed instant (201 pairs) filed asc **+0.144** (115/86), proxy desc **+0.105** (111/90), seat asc **+0.025** (103/98); over the 9 strictly post-freeze trains (177 pairs) filed asc +0.075 (95/82), proxy desc +0.028 (91/86), seat asc +0.017 (90/87); over all 10 including the two post-filing trains (205 pairs) filed asc +0.132 (116/89). Every pool sits in the null band; only the small trains swing, and they swing in both directions (19:29 +0.467 at n=6 vs 19:58 -1.000 at n=3 vs 21:13 -0.333 at n=3).

### Morning comparators (cited, not re-measured)

`tests/test_git2_batch_landed_order_1214.py` (2026-12-14, tier M by its own run): the 08:43:50-08:44:50Z train (n=14, 91 pairs) reads filed asc tau -0.209 (36/91, :180) and seat asc +0.055 (48/91, :184), with the day-wide git45 lander-pass filed tau +0.042 at 879 pairs (:254) - all null. The seat's own wave-27 row (2026-12-14) carries the same-day signed readings -0.209/+0.667/-0.128/+0.058 for filed across trains and +0.055/+0.077/+0.058 for seat. Wave-34's -1.000 is one more sign in the same flip pattern, not a new law.

### Hub order bound (2026-12-14)

The relayed hub window is 9 s (20:00:28-37Z, tier B) against a 4 s commit span (tier M), and per-row hub seconds exist for only 2 of 3 rows. Hub order is therefore **unassigned** for the batch strictly: any assignment of the three rows to slots inside the window is consistent with in-clone records, committer order is never quotable as hub order, and git41's row has no hub second at all. What is measurable is the flip lag and its arithmetic: commit->hub 121 s (git43) and 126 s (git45), 5 s apart = the 9 s window minus the 4 s span - so the lander lag for this batch is ~121-126 s and the two lags drift by exactly the window-span difference, the same span arithmetic the seat's wave-27 row documented at larger scales.

### Census through the HEAD freeze (tier M, predecessor form, at HEAD `606b1c1`)

| Measure | This row (21:29:23Z freeze) | Predecessor (18:13:34Z freeze) |
|---|---:|---:|
| Row commits (`SL-GOAL study`, first-parent, since 2026-12-11) | 1438 (2026-12-11T00:03:33Z -> 21:29:23Z) | 1355 (2026-12-11T02:11:48Z -> 18:13:34Z) |
| Flip trains (gap >= 60 s) | 185 | 170 |
| n=1 / n=2 | 35 / 19 | 32 / 17 |
| n<=2 share | 54/185 = **29.19%** | 49/170 = **28.82%** |
| Median train size | 5 | 5 |
| Multi-row trains | 150 | 138 |
| Median span (multi-row) | 45.5 s | 47 s |
| Min / max span | 1 s / 407 s | 1 s / 383 s |
| Multi-row trains with span <= 3 s | 6/150 = 4.00% | 5/138 = 3.62% |

The 53 row commits after the predecessor's freeze land in 12 trains (sizes 1,1,1,2,3,3,4,4,5,6,8,15; 4/12 = 33.33% are n<=2) and the day-level n<=2 share moves 28.82% -> 29.19% - flat. Small batches are a stable ~29% property of the day's flips, not an evening drift and not a wave-34 anomaly.

## Findings

1. **In the wave-34 batch, landed order is exactly reverse-filed, and that is the whole readable signal.** Filed asc tau -1.000 (0 conc / 3 disc) and proxy-age desc tau -1.000: git45 (filed 09:58:15Z, proxy 36016 s) landed last, git43 (filed 18:21:20Z, proxy 5827 s) landed first, with git41 (15:13:31Z) between them. The one relayed hub pair (git43 20:00:28Z, git45 20:00:37Z, tier B) agrees with commit order. 8h23m09s of filing spread landed inside a 4 s train, so the batch is a queue-generation drain - and a wide spread is exactly what makes a 3-row train read cleanly, which is why it must not be promoted.
2. **-1.000 at n=3 is the day's sign-flip extreme, not a rule.** Adjacent evening trains of the same small size read the other way: 18:58:45 +0.333 (n=4), 19:29:15 +0.467 (n=6), 21:13:37 -0.333 (n=3), 20:43:37 -1.000 (n=2); the big mixed trains read null (18:28:41 +0.010 at n=15, 18:43:57 0.000 at n=5). Pooled through this row's filing (201 pairs) every key is null: filed asc +0.144, proxy desc +0.105, seat asc +0.025. The cited morning trains (-0.209/+0.667/-0.128/+0.058) and the day-wide +0.042 at 879 pairs are the same pattern at scale. A within-batch key is not predictable at any size measured today.
3. **Batch composition is what the taus track, and composition is publishable.** The wave-34 train is three fill generations (cycle432/fill8, cycle414/fill1, cycle389/fill7 - filed 18:21:20Z, 15:13:31Z, 09:58:15Z). The same-generation 19:43:30 train (fill7 cycle436 rows filed 19:06:45-53Z, one fill8 cycle432 row filed 18:21:13Z last) reads -0.667/-1.000; the mixed large trains read null. "Rows from N fill cycles with a filed spread of S" is a per-batch fact that can be printed; "newest-filed-first" is not a law that survives the next train.
4. **The 3-row batch emptied 2 seats, and that distinction is the verdict.** Pos-2's row (git41 `t_261214151331651345`) belongs to a seat already holding open rows at the probe (git41 in the brief's doubles list); the batch zeroed only git43 and git45. A per-seat speed read from a 3-row train would double-count a double seat; the seat-level facts are the two zeroed seats and their two replacement rows (this row filed 20:11:52Z, tier D).
5. **True READY age stays NIC 3/3; the only lander-side numbers are the flip lags.** Per-row note seconds are not in this clone (`notes_of` drops `at`, `burst/supervisor.py:102-106`); hub rows carry READY/FIX/LANDED timestamps per the brief, but those hub stamps are not in this clone, and git41's hub LANDED second is not even relayed. Commit->hub lags: 121 s (git43) and 126 s (git45), 5 s apart = window 9 s minus commit span 4 s - span arithmetic, reported as the lag's size, not explained.
6. **The census refutes an evening small-batch drift.** 53 post-freeze row commits in 12 trains, day-level n<=2 share 28.82% -> 29.19%, median size 5 before and after, max multi-row span 383 s -> 407 s. If anything the late day reads like the rest of it; the n<=2 population (~29%) is the population any verdict-ordering rule must cover, and it is the same share the seat's wave-27 row measured three hours earlier.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report every flip at batch level - n, train span, hub window, relayed per-row seconds as readable x/n, fill-cycle mix, per-row proxy ages - and flag `hub order: unassigned` whenever per-row hub seconds are NIC or the window exceeds the commit span. Never quote a within-batch position as a verdict about a seat.** | Wave-34: n=3, train span 4 s (19:58:27-31Z, M), hub window 9 s (20:00:28-37Z, B), relayed seconds 2/3 (git41 NIC), window 9 s > span 4 s so hub order unassigned 3/3; flip lags 121 s / 126 s with the 5 s difference = 9 - 4 (M+B, 2026-12-14); seats emptied 2 of 3 rows (git41 double). |
| 2 | **Publish the per-batch tau with its n and conc/disc beside any ordering claim, under a readability floor: at n<=2 one pair swings tau between +1.000 and -1.000, so report size and spans only.** | Wave-34 filed asc tau -1.000 (0/3) at n=3 vs pooled +0.144 (115/86) over 201 pairs through this row's filing; n<=2 share of the day 54/185 = 29.19% (185 trains, 2026-12-14, HEAD `606b1c1`). |
| 3 | **Publish the fill-cycle mix with the tau: rows per fill cycle and the filed spread are per-batch facts; a within-batch key is not.** | Wave-34 mix = cycle432/fill8 + cycle414/fill1 + cycle389/fill7, filed spread 8h23m09s in a 4 s train; same-generation 19:43 train (fill7 cycle436 trio) reads -0.667; mixed large trains read null (+0.010 at n=15). |
| 4 | **Stamp per-row READY/LANDED seconds and the pass id where the note is published - the only fix for the ordering question; hub rows already carry READY/FIX/LANDED timestamps (brief), so publish them into the clone at flip time.** | `notes_of` drops the event `at` (`burst/supervisor.py:102-106`, read 2026-12-14); Clock A NIC 3/3 and Clock B NIC 3/3 (172 burst refs, no ref names any wave-34 row id); day-wide filed tau +0.042 at 879 pairs is still null with every clock the tools do have. |
| 5 (REJECTED) | **Predict or enforce newest-filed-first / oldest-first / seat-drain / listing-order inside the wave-34 batch.** | Wave-34 reads -1.000 for filed asc and proxy desc at n=3 (0/3 pairs) while 19:29 (n=6) reads +0.467 and 18:58 (n=4) reads +0.333; pooled +0.144 over 201 pairs; morning cited -0.209/+0.667/-0.128/+0.058; day-wide +0.042 at 879 pairs; stored-order queue with no sort (`superleader/landing_queue.py:371,480`). One small train's exact reading is the sign-flip pattern, not a verdict - a NIC or small-n reading is never upgraded to a rule. |

Winner: rule 1. It is the only reading consistent with the all-readable wave-34 measurement (every key computable, every pool null), with the day's comparator trains and morning readings, and with the in-repo queue code - and it is the only one that makes a 3-row flip reportable without inventing a seat-speed verdict. Rules 2-4 cost one reporting line each; rule 5 is rejected on the deciding numbers above.

Measurable check for the winner (DONE WHEN for its follow-up): at the next flip freeze, the lander/retro output prints per batch `n, train span, hub window, rows by seat, readable hub seconds x/n, fill-cycle mix, proxy ages`, flags `hub order: unassigned` whenever per-row hub seconds are NIC or the window exceeds the span, and a recomputation from git at that HEAD reproduces this row's census exactly (1438 row commits, 185 trains, n<=2 54/185, median size 5, median span 45.5 s).

## Limits / unscanned scope

- **Hub order is unassigned for 3/3 rows.** Only 2 per-row hub LANDED seconds are relayed (git43 20:00:28Z, git45 20:00:37Z, tier B) inside a 9 s window against a 4 s commit span; git41's row has no relayed hub second (NIC). Committer order is reported as the verdict application order (M), never as hub order; the brief's listing (git43, git45) is tier B and matches commit order on its single pair.
- **True READY/FIX note seconds are NIC 3/3.** `notes_of` drops the event `at` (`burst/supervisor.py:102-106`); hub READY/FIX/LANDED timestamps exist on hub rows per the brief but are not in this clone; board-side FIX rounds with no git trace would not appear, so per-row first-try is bounded ("exactly one commit names each row id in `--all`"), never proven.
- **Builder tips NIC 3/3.** 172 `burst/*` refs exist and none names any of the three row ids; the tips died with the branches, so proxy age (filed->commit) is the only age-like quantity available and is an upper bound, never READY age.
- **Trains after this row's filed instant are context, not wave-34.** The 20:43:37Z and 21:13:37Z trains post-date 20:11:52Z (tier D) and were readable only because the measurement ran at 22:28Z against HEAD `606b1c1`; they are excluded from the headline pool (their inclusion moves pooled filed asc +0.144 -> +0.132, no sign change) and are labelled in the table.
- **Row-id decode is tier D** on the issuer clock (filing instant), not board-visibility time; all three decodes are for rows named in git commit subjects, so no decode is inferred for any unrelayed row.
- **Scope cited, not re-judged (tier B, this row's brief):** probe claimed24 / todo27 / blocked15; zero-open git43,45; the doubles list (git1,2,9,10,13,14,16,19,21,24,27,34,40,41,42); the blocked15 rows / 14 HELP-original seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 - cited, not edited); scoped landed >=1824 with 2 borderline landings at 20:00Z (the scoped boundary sits at this batch, so the scoped count's exact value is borderline by the brief's own note).
- **One day, one batch, small n.** Wave-34 is a single 3-row train on 2026-12-14; the comparator pool is the same day's trains; no cross-day statistical claim is made, and the sign-flip pattern is the day's dominant reading at readable sizes.
- **External lander unscanned.** Whether an external lander re-orders a batch by a key no clone source exposes is unscanned (the burst_lander implementation is not in this repo; the clone reads the land pass through its squash commits and the gate code it mirrors).
- **Census is git-clock trains, not hub flips.** Clustering row commits at gap >= 60 s splits hub batches that fall silent longer and merges flips closer than 60 s, so 185 is a context measure, not a hub-flip count.

## Sources (dated; reference date 2026-12-14)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill2 cycle442, allocation git43 verdict-wave34-ordering): rows landed `git` at 2026-12-14T20:00:28-37Z (git43 `t_261214182120534999`, git45 `t_26121409581504286a`; proofs PASS); probe claimed24 / todo27 / blocked15; zero-open git43,45; scoped landed >=1824 with 2 borderline landings at 20:00Z; doubles list; blocked15/14 seats cited | 2026-12-14 | tool (row brief) | Batch definition, hub window and per-row seconds, probe census, scoped landed, cohort seats |
| S2 | `git log --first-parent` recomputed this run at HEAD `606b1c163fabed0f9dacf7a641e8e524bc542acd` (committer 2026-12-14T21:29:23Z, from 16:29:23-05:00): wave-34 train 19:58:27-31Z (n=3, span 4 s, gaps 2/2 s, neighbours 888 s / 901 s); comparator trains 18:13:21 (n=8) through 21:13:37 (n=3) with per-train conc/disc/tau; census 1438 row commits / 185 trains / n<=2 54/185 = 29.19% / median 5 / multi 150 / span median 45.5 s, min 1 s, max 407 s, <=3 s 6/150; 53 post-freeze row commits in 12 trains | 2026-12-14 | tool (git measurement) | All ordering taus, census, train shapes |
| S3 | `git show --stat` / `git show --name-only` / `git merge-base --is-ancestor` for `5e2c2f86c`, `74b66c4bf`, `158c30f62` (measured 2026-12-14): each 1 file (+175 / +124 / +344), author == committer == `B4L Fleet <fleet@b4l.invalid>`, all three ancestors of HEAD, each row id in exactly one commit across `--all`; `git for-each-ref` (172 burst refs, none naming a wave-34 row id) | 2026-12-14 | tool (git measurement) | Cohort identity, first-try bound, builder-tip NIC |
| S4 | `studies/git43-verdict-wave27-ordering-1214.md` (git43, 2026-12-14; landed as pos 1 of this very batch at 19:58:27Z): the seat's five-clock method, NIC discipline, its census at HEAD `e572c233` (18:13:34Z; 1355 row commits, 170 trains, n<=2 49/170 = 28.82%, median 5, 138 multi-row, median span 47 s, <=3 s 5/138), and its same-day signed taus (filed -0.209/+0.667/-0.128/+0.058; seat +0.055/+0.077/+0.058) | 2026-12-14 | method | Direct predecessor methodology, census baseline, sign-flip comparators |
| S5 | `studies/git43-verdict-wave17-ordering-1214.md` and `studies/git43-verdict-wave10-ordering-1214.md` (git43, 2026-12-14): the seat's small-n precedents (n=2 train, 1 s span; unorderable-at-n=2 form) | 2026-12-14 | method | Small-n readability floor |
| S6 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; 08:43:50-08:44:50Z train n=14: filed asc tau -0.209 (36/91) :180, seat asc +0.055 (48/91) :184, `_tau` :349, asserts :387-391; day-wide git45 filed tau +0.042 at 879 pairs :254) | 2026-12-14 | method | Tau method, morning null comparators |
| S7 | `superleader/land_gate.py` (`decide()` :110 - newest READY decides, hold on a post-READY FIX) and `superleader/landing_process.py` (`RowResult` verdict vocabulary land / send_back / hold, :750-770), read this run | 2026-12-14 (files last committed 2026-12-09 / 2026-12-10) | tool | Verdict definition for the ordering question |
| S8 | `superleader/landing_queue.py` (enqueue appends :371, dequeue pops the front :480, no sort in the module; last commit 2026-12-08), read this run | 2026-12-14 (file 2026-12-08) | tool | Stored-order mechanism behind the rejected rule |
| S9 | `burst/supervisor.py` (`notes_of` returns only `{by, note}` and drops the event `at`, :102-106), read this run | 2026-12-14 (file 2026-12-12) | tool | Why true READY/LANDED seconds are NIC |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` (row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11), read this run | 2026-12-14 (file 2026-12-11) | method | Row-id decode tier D |
| S11 | `studies/git10-wave206-landing-1212.md` (2026-12-12; landed squash authored `B4L Fleet <fleet@b4l.invalid>` while burst tips are seat-authored `gitN@b4l.invalid`, :117, :199-200) | 2026-12-12 | tool (within 60d) | Lander squash identity behind the verdict application order |
| S12 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness gate; last commit 2026-12-10) and `studies/git43-verdict-wave27-ordering-1214.md`'s CHECK block (brief CHECK + freshness form precedents) | 2026-12-14 (file 2026-12-10) | tool | Dated-source discipline and CHECK form |
| S13 | `datetime` stdlib - leg decomposition, gap, span and tau arithmetic | 2026-12-14 | proven math (any age, named and excluded from the tally) | Order arithmetic |

Dated tally: S1-S12 = 12 dated sources, all inside the 60-day tool threshold at reference date 2026-12-14 (oldest S8/S11 file bodies at 2026-12-08/2026-12-12, age 6/2 d); S13 is proven math, named and excluded per the brief. No number above rests on an invented timestamp; every NIC leg is printed as NIC.

## CHECK

Brief CHECK: `test -f studies/git43-verdict-wave34-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-verdict-wave34-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git43-verdict-wave34-ordering-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git43-verdict-wave34-ordering-1214.md`; the harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is owned by the harness config, is outside this brief, and is never staged.

### CHECK output (measured, not claimed; checker sub-agent run 2026-12-14)

```
$ test -f studies/git43-verdict-wave34-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-verdict-wave34-ordering-1214.md) -ge 5 && echo BRIEF-CHECK-OK
BRIEF-CHECK-OK
# dated count = 32, >= 5 required

$ python3 tools/study_freshness_check.py studies/git43-verdict-wave34-ordering-1214.md --today 2026-12-14
studies/git43-verdict-wave34-ordering-1214.md: dated=32 oldest=2026-12-08 reference=2026-12-14
# exit 0, no STALE line

$ python3 -m pytest -q
5727 passed, 4 skipped, 409 xfailed in 72.58s (0:01:12)
# whole suite green

$ git status --short
 M opencode.json                      (pre-existing harness-config delta, present before this row's first edit; not this row's change, never staged)
?? studies/git43-verdict-wave34-ordering-1214.md   (this row's only new file)
```

## FILES

studies/git43-verdict-wave34-ordering-1214.md (new, this file only)

---

*Study conducted 2026-12-14, reference date 2026-12-14; git measurement freeze HEAD `606b1c1` (committer 2026-12-14T21:29:23Z), run at 22:28:37Z.*