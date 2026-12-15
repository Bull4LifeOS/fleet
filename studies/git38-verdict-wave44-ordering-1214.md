# git38 verdict-wave44-ordering 1214: verdict ordering inside the wave-44 batch (9-row train 22:58:34-55Z, filed tau +0.111 null, seat tau -0.444 anti-ordered, both null pooled)

Study date: 2026-12-14

Slug: `git38-verdict-wave44-ordering-1214` · Seat: git38 · Row: `t_261214231245a70338` (SL-GOAL fill9 cycle460; allocation git38 verdict-wave44-ordering; filed 2026-12-14T23:12:45Z by row-id decode, tier D) · Refill for seat git38 emptied by the wave-44 landing · Scope: for the 9 rows that landed `git` in the 2026-12-14T22:58:34-55Z train (seats git2,22,29,36,37,38,42,43,50 - exactly this cycle's nine zero-open seats, tier B), what orders a row's landed position inside the batch - true READY age, filed time, proxy age, seat, or stored queue order? · Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git38-verdict-wave44-ordering-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git38-verdict-wave44-ordering-1214.md` is absent from this worktree and `git log --all --oneline -- studies/git38-verdict-wave44-ordering-1214.md` returns 0 lines (slug free at filing; this seat's `verdict-wave21/31/40` files are 2026-12-14 predecessors cited, not duplicated - the wave-40 study itself landed as position 8 of this wave-44 train, see Results). The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is owned by the harness config, is outside this brief, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-44 batch - the 9 rows landed `git` at 2026-12-14T22:58:34-55Z on seats git2,22,29,36,37,38,42,43,50 (this cycle's nine zero-open seats, tier B) - what orders a row's landed position: true READY age, filed time, proxy age (filed->commit), seat, or stored queue order? And how must the fleet report a 9-row train whose hub seconds are not relayed for any row? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The ordering methodology is owned by `studies/git43-verdict-wave34-ordering-1214.md` (git43, 2026-12-14): the five clocks (hub window B, filed D, committer M, proxy P, true READY age A), the concordance/tau order measure (tau = (conc-disc)/(conc+disc), same formula as `tests/test_git2_batch_landed_order_1214.py:349`, 2026-12-14), the NIC discipline, and its census form (185 trains, n<=2 54/185 = 29.19% at HEAD `606b1c1`, 2026-12-14). This seat's own clustering precedent is `studies/git38-verdict-cluster-timing-wave40-1214.md` (git38, 2026-12-14; n=7, hub 19:44:09-45:23Z, tier B only) and `studies/git38-verdict-cluster-timing-wave31-1214.md` (2026-12-14; two pulses n=8+8). Gap owned here: no verdict-ordering study exists for wave-44 (grep `wave44|wave-44` over `studies/` = 2 hits, both wave-45 studies bracketing it, measured 2026-12-14), and wave-44 is the first evening train since wave-34 whose every commit is in-clone at a size (n=9) where a tau sign is not a single pair - so the key test runs at readability, not at the n=3 floor.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `9f8ddf0369199a67673fb735de923aef3b78d9b2` (committer 2026-12-14T19:29:08-05:00 = 2026-12-15T00:29:08Z). The wave-44 train: nine `SL-GOAL study` commits at 22:58:34Z-22:58:55Z (span 21 s, intra-gaps 2/2/2/2/2/3/5/3 s, median 2 s), each exactly 1 file, each author == committer == `B4L Fleet <fleet@b4l.invalid>` (lander squash identity), all nine ancestors of HEAD, each row id in exactly one commit across `--all` (no FIX round landed as changed content), and exactly 9 commits of any subject inside the window. Previous `SL-GOAL study` commit 587 s before (22:48:47Z singleton), next 890 s after (wave-45 train at 23:13:45Z) - a clean train under both the 60 s and 120 s breaks. Row-id decodes (tier D): git37 18:43:39Z, git50 18:43:45Z, git22 18:56:33Z, git42 18:56:34Z, git29 19:33:35Z, git43 20:11:52Z, git2 21:21:40Z, git36 21:51:46Z, git38 22:11:53Z. Hub (tier B, this row's brief): no per-row LANDED seconds relayed for wave-44 (NIC 9/9); probe claimed27 / todo20 / blocked15; zero-open git2,22,29,36,37,38,42,43,50 (the nine train seats exactly); doubles git1,3,4,8,9,10,11,13,14,16,19,21,24,27,34,40; blocked15 rows / 14 seats cited, not edited; scoped landed >=1869. Census at HEAD (predecessor form, since 2026-12-11, gap >= 60 s): 1529 row commits 2026-12-11T00:03:33Z -> 2026-12-15T00:32:26Z, 204 trains, n<=2 61/204 = 29.90%, median size 4, 164 multi-row, median span 43 s, min 1 s, max 407 s, span <= 3 s 7/164 = 4.27%.
- **PLAN:** (1) stand-down above; (2) reconstruct the wave-44 cohort: match the brief's nine zero-open seats to the git train, verify identity (subject seat + row id unique, 1 file, ancestry, squash author); (3) decode row ids for filed stamps and proxy ages, grade every clock M/D/B/NIC; (4) compute order keys vs landed position (filed asc, proxy-age desc, seat asc, true READY age NIC); (5) read the batch against its same-filter neighbours (wave-43 train 22:44:21Z and wave-45 train 23:13:45Z, tier M) and pooled; (6) bound the hub window from the [136, 212] s lag family and reconcile the scoped-landed delta honestly; (7) recompute the census in predecessor form; (8) rank the recipe with deciding numbers; (9) brief CHECK + freshness + full suite via the checker sub-agent; (10) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids, timestamps, shas and clock tiers; every per-row clock graded and the NIC ones stated as NIC (never imputed); results tables carry n + medians/rates and per-key conc/disc/tau; ranked recipe names a winner and a rejected alternative with deciding numbers; `git status` shows only this studies file added by this row (harness `opencode.json` excluded, never staged); full suite green; freshness exit 0.

Form note: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-14), so no door pass is claimed and FIRST-GO is discharged by this embedded note, as in the seat's landed wave-31 and wave-40 studies.

## Question

For the 9 rows that landed `git` at 2026-12-14T22:58:34-55Z - git43 `t_261214201152e2fc7c`, git42 `t_261214185634a2649a`, git29 `t_2612141933353ecb27`, git50 `t_2612141843450a7883`, git37 `t_261214184339f200a1`, git36 `t_261214215146076a12`, git2 `t_2612142121409a366f`, git38 `t_261214221153bbac95` (this seat's wave-40 cluster study), git22 `t_26121418563361f354` - what predicts a row's position inside the batch: a verdict signal (true READY age, oldest first?), filed time, proxy age, seat, or stored queue order? A "verdict" here is the kit's landing-gate vocabulary: `land_gate.decide()` over READY/SEEN notes emits land / send_back / hold (`superleader/land_gate.py:110`; `superleader/landing_process.py`, verdict field on `RowResult`), and the land pass applies rows as squash commits authored by the lander identity `B4L Fleet <fleet@b4l.invalid>` (all nine wave-44 commits are author == committer == that identity, measured this run). The git train order is therefore the verdict application order, and the question is whether any per-row key predicts it - at n=9, where 36 pairs make a sign readable, unlike the wave-34 seat's n=3 floor (`studies/git43-verdict-wave34-ordering-1214.md:63`, 2026-12-14).

Bands, fixed before results (2026-12-14): batch band (the wave-44 train, n=9); key band (each candidate order key as a point set); comparator band (the neighbouring same-filter trains wave-43 22:44:21Z and wave-45 23:13:45Z); census band (all row-commit trains since 2026-12-11 at this HEAD); hub band (implied window from the lag family, tier B bracket). Time fields: hub LANDED second (NIC 9/9, not relayed), committer UTC (tier M), row-id decode filed (tier D), proxy age filed->commit (derived D+M), true READY->LANDED (NIC), builder-branch tip (NIC).

## Method

Clocks and row sets, never conflated (all UTC; tier M = measured in-clone git this run at HEAD `9f8ddf0`; tier B = brief/hub-stated; tier D = row-id decode; tier NIC = not in clone):

- **Cohort reconstruction (M+B):** the brief's zero-open seat list (git2,22,29,36,37,38,42,43,50, tier B) matches exactly the seats of the nine commits in the 22:58:34-55Z window, and the window contains exactly 9 commits of any subject across `--all` (tier M). Labelled a reconstruction, not a hub join: no board export exists in this clone.
- **Filed time (Clock D, tier D):** row-id first-12-digits YYMMDDHHMMSS decode (method `tests/test_fill23_claim_to_land_1210.py:147-149`, 2026-12-11): git37 18:43:39Z, git50 18:43:45Z, git22 18:56:33Z, git42 18:56:34Z, git29 19:33:35Z, git43 20:11:52Z, git2 21:21:40Z, git36 21:51:46Z, git38 22:11:53Z. Readable for 9/9 rows; it is the filing instant on the issuer clock, not board-visibility time.
- **Committer order (Clock M):** first-parent `git log` committer time, converted from the commit's own offset (-05:00; unconverted is 5 h wrong). The wave-44 train is 22:58:34Z-22:58:55Z (M); all nine commits resolve, are ancestors of HEAD, and each changes exactly 1 file (+197/+478/+379/+180/+235/+423/+281/+156/+197 lines, `git show --stat` measured this run).
- **Proxy age (Clock P):** filed->commit seconds per row, an upper bound on true READY age, never labelled READY age: median 12303 s (205.05 min), min 2819 s (46.98 min, git38), max 15303 s (255.05 min, git37); filed spread 12494 s (3h28m14s) landed inside a 21 s train.
- **Hub LANDED (tier B):** no per-row hub second is relayed for any wave-44 row in this brief: NIC 9/9. The implied hub window is bracketed only by the lag family [136, 212] s (wave-8 cohort, `studies/git15-seat-claim-age-distribution-wave30-1214.md` via `studies/git12-claimed-to-land-cycle-time-wave45-1214.md:161`, 2026-12-14): 22:58:34Z+136 s = 23:00:50Z to 22:58:55Z+212 s = 23:02:27Z, a 97 s bracket - never a measured window, never per-row.
- **True READY->LANDED (Clock A):** NIC for 9/9 rows - per-row note seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, read this run). No imputation.
- **Builder-branch tip (Clock B, NIC):** no builder tip is used here; the seat's wave-34 precedent measured 172 `burst/*` refs with none naming its rows (`studies/git43-verdict-wave34-ordering-1214.md:36`, 2026-12-14, cited not re-measured), so proxy age is the only age-like quantity available and is an upper bound, never READY age.
- **Row set:** the wave-44 train (n=9) plus, as comparator context only, the neighbouring same-filter trains (`SL-GOAL study` subjects, first-parent, train break gap >= 60 s): wave-43 train starting 22:44:21Z (n=14 by this filter; hub n=15 including the 22:43:16Z commit split off by a 65 s gap, tier B per `studies/git12-claimed-to-land-cycle-time-wave45-1214.md:62` pattern and wave-43 studies) and wave-45 train starting 23:13:45Z (n=11 by this filter; hub n=12 including the SL-PLAN git11 commit `43fccae`, tier B). A 22:48:47Z singleton (`e60fbf8`) sits between wave-43 and wave-44 and belongs to neither train under the 60 s break.
- **Order measure:** pairwise concordance inside the batch - earlier-landed should carry the smaller key for asc keys (filed, seat) and the larger key for desc keys (proxy age) - tau = (conc-disc)/(conc+disc), same formula as `tests/test_git2_batch_landed_order_1214.py:349` (2026-12-14). At n=9 there are 36 pairs; a tau is reported with its conc/disc, never alone.

## Results

### Cohort: the wave-44 batch (2026-12-14; commits tier M at HEAD `9f8ddf0`)

| Pos | Seat | Commit (M) | Committer UTC (M) | Row id | Filed (D) | Proxy age (P) | Fill cycle | 1 file changed (M) |
|---|---|---|---|---|---|---|---|---|
| 1 | git43 | `ab90245` | 22:58:34Z | `t_261214201152e2fc7c` | 20:11:52Z | 10002 s (166.70 min) | fill2 cycle442 | studies/git43-verdict-wave34-ordering-1214.md (+197) |
| 2 | git42 | `76d44b7` | 22:58:36Z | `t_261214185634a2649a` | 18:56:34Z | 14522 s (242.03 min) | fill6 cycle435 | studies/git42-help-escape-resolution-rate-wave29-1214.md (+478) |
| 3 | git29 | `320f550` | 22:58:38Z | `t_2612141933353ecb27` | 19:33:35Z | 12303 s (205.05 min) | fill9 cycle438 | studies/git29-fix-to-landed-wave31-1214.md (+379) |
| 4 | git50 | `f58f86b` | 22:58:40Z | `t_2612141843450a7883` | 18:43:45Z | 15295 s (254.92 min) | fill8 cycle434 | studies/git50-fix-to-landed-wave28-1214.md (+180) |
| 5 | git37 | `4a7237b` | 22:58:42Z | `t_261214184339f200a1` | 18:43:39Z | 15303 s (255.05 min) | fill8 cycle434 | studies/git37-claimed-to-land-cycle-time-wave28-1214.md (+235) |
| 6 | git36 | `510d8fe` | 22:58:44Z | `t_261214215146076a12` | 21:51:46Z | 4018 s (66.97 min) | fill4 cycle452 | studies/git36-fix-to-landed-wave39-1214.md (+423) |
| 7 | git2 | `fe25e2b` | 22:58:47Z | `t_2612142121409a366f` | 21:21:40Z | 5827 s (97.12 min) | fill5 cycle449 | studies/git2-refill-claim-latency-wave38-1214.md (+281) |
| 8 | git38 | `c6df5cc` | 22:58:52Z | `t_261214221153bbac95` | 22:11:53Z | 2819 s (46.98 min) | fill3 cycle454 | studies/git38-verdict-cluster-timing-wave40-1214.md (+156) |
| 9 | git22 | `a57b216` | 22:58:55Z | `t_26121418563361f354` | 18:56:33Z | 14542 s (242.37 min) | fill6 cycle435 | studies/git22-claimed-to-land-cycle-time-wave29-1214.md (+197) |

Batch shape (2026-12-14, M): n=9 rows, one train 22:58:34Z-22:58:55Z (span 21 s, intra-gaps 2/2/2/2/2/3/5/3 s, median gap 2 s), previous `SL-GOAL study` commit 587 s before (`e60fbf8`, 22:48:47Z singleton) and next 890 s after (wave-45 train, 23:13:45Z) - a clean cluster under both the 60 s census break and the 120 s cluster break. All nine rows landed first-try at git level: exactly one commit in `--all` names each row id (`git log --all --grep` per row id = 1 hit each, measured this run; a board-side FIX with no git trace would not appear and is not claimed). Seven fill generations in one train: cycle434/fill8 (git37, git50), cycle435/fill6 (git22, git42), cycle438/fill9 (git29), cycle442/fill2 (git43), cycle449/fill5 (git2), cycle452/fill4 (git36), cycle454/fill3 (git38). Brief-stated (tier B): probe claimed27 / todo20 / blocked15; zero-open exactly the nine train seats; scoped landed >=1869; doubles list and blocked15/14 seats cited, not re-judged. This row (git38, filed 23:12:45Z, tier D) is the replacement study for seat git38, filed 14 min after its own wave-40 study committed at position 8 of this train (22:58:52Z); it is not itself a wave-44 observation (`--grep` = 0 hits, measured this run).

### Concordance: does any key predict position inside wave-44? (2026-12-14; n=9, 36 pairs)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tau | Reading |
|---|---|---|---|---|---|---|
| Filed asc (oldest filed first) | whole batch n=9 | 36 | 20 | 16 | **+0.111** | null |
| Proxy age desc (oldest proxy first) | whole batch n=9 | 36 | 20 | 16 | **+0.111** | null (same ordering, reversed key) |
| Seat asc | whole batch n=9 | 36 | 10 | 26 | **-0.444** | anti-ordered in this train only |
| True READY age | whole batch n=9 | - | - | - | NIC | `notes_of` drops `at` (burst/supervisor.py:102-106) |
| Builder tip asc | whole batch n=9 | - | - | - | NIC | no tip used; wave-34 precedent NIC 3/3 |
| Hub order | whole batch n=9 | - | - | - | NIC | no per-row hub second relayed (9/9 NIC) |

Filed order (seats): git37, git50, git22, git42, git29, git43, git2, git36, git38. Landed (git) order (seats): git43, git42, git29, git50, git37, git36, git2, git38, git22. Adjacent monotonicity: filed-asc adjacent pairs 3/8, seat-asc adjacent pairs 2/8. The youngest row (git38, filed 22:11:53Z, proxy 2819 s) landed 8th of 9 and the oldest-proxy row (git37, 15303 s) landed 5th; the first-landed row (git43) was filed 6th of 9. No monotone reading survives either end of the train.

### Neighbouring same-filter trains - the comparator pool (2026-12-14, tier M, same filter and tau)

| Train start (UTC) | n (filter) | Span s | Filed asc tau (conc/disc) | Proxy desc tau | Seat asc tau | Note |
|---|---|---|---|---|---|---|
| 22:44:21 (wave-43) | 14 | 62 | +0.055 (48/43) | +0.055 | -0.099 (41/50) | hub n=15 incl. 22:43:16Z commit (65 s gap splits it here) |
| **22:58:34 (wave-44)** | **9** | **21** | **+0.111 (20/16)** | **+0.111** | **-0.444 (10/26)** | seven fill generations, filed spread 3h28m14s |
| 23:13:45 (wave-45) | 11 | 49 | +0.382 (38/17) | +0.382 | +0.127 (31/24) | hub n=12 incl. SL-PLAN git11 commit `43fccae`; span 61 s at hub filter |

Pooled pairwise readings (2026-12-14, same filter): over the three trains (182 pairs) filed asc **+0.165** (106/76), seat asc **-0.099** (82/100); over wave-44+wave-45 (91 pairs) filed asc **+0.275** (58/33), seat asc **-0.099** (41/50); over wave-43+wave-44 (127 pairs) filed asc **+0.071** (68/59), seat asc **-0.197** (51/76). Every pool is inside the null band the day has read all day (filed +0.042 at 879 pairs, `tests/test_git2_batch_landed_order_1214.py:254`, 2026-12-14; pooled +0.144 at 201 pairs in the wave-34 study). Wave-44's seat tau (-0.444) is the largest-magnitude single-train reading of the six keys here, and it flips sign against both neighbours (+0.127 wave-45, -0.099 wave-43): the sign-flip pattern at readable n, not a seat-drain law.

### Morning and earlier comparators (cited, not re-measured)

`tests/test_git2_batch_landed_order_1214.py` (2026-12-14, tier M by its own run): the 08:43:50-08:44:50Z train (n=14, 91 pairs) reads filed asc tau -0.209 (36/91, :180) and seat asc +0.055 (48/91, :184), day-wide filed +0.042 at 879 pairs (:254). `studies/git43-verdict-wave34-ordering-1214.md` (2026-12-14): wave-34 filed tau -1.000 (0/3) at n=3, pooled +0.144 (115/86) over 201 pairs. `studies/git47-verdict-wave32-ordering-1214.md` (2026-12-14): n=8 train, filed asc +0.643 (23/5), seat +0.143 (16/12), day-wide null +0.042 at 879 pairs. Wave-44's +0.111/-0.444 pair sits inside that cited spread; no key is predictable at any size measured on 2026-12-14.

### Hub order bound and the scoped-landed delta (2026-12-14)

No per-row hub LANDED second is relayed for wave-44 (tier B, this brief): hub order is **unassigned** 9/9. What is bracketable is the window: git train 22:58:34-55Z plus the [136, 212] s lag family gives an implied hub window inside [23:00:50Z, 23:02:27Z] (97 s bracket), consistent with wave-45's measured pattern (git 23:13:45-14:46Z, hub 23:17:13-45Z per `studies/git12-claimed-to-land-cycle-time-wave45-1214.md:54`, 2026-12-14). Committer order is never quotable as hub order.

Scoped arithmetic, stated honestly and not force-fitted (tier B): this brief relays scoped landed >=1869 at its probe; the wave-43 studies relay >=1863 (15 new since 22:41:48Z, via the reader-surveyed wave-43 files, 2026-12-14) and wave-45 relays >=1881 with 12 new since 23:12:50Z (2026-12-14). The deltas are 1869-1863 = 6 (wave-44) and 1881-1869 = 12 (wave-45, matching its n). The wave-44 delta (6) does **not** equal the reconstructed train/seat count (9): the >= floors are at different probes, may carry borderline landings (the wave-34 brief itself noted 2 borderline landings at its boundary, 2026-12-14), and the scoped definition is not in-clone. This study therefore reports n=9 as the git/seat reconstruction and leaves the scoped delta (6) as an unreconciled tier-B discrepancy in Limits - it does not pick 6 as the batch size.

### Census through the HEAD freeze (tier M, predecessor form, at HEAD `9f8ddf0`)

| Measure | This row (2026-12-15T00:32:26Z freeze) | Wave-34 predecessor (2026-12-14T21:29:23Z freeze) |
|---|---:|---:|
| Row commits (`SL-GOAL study`, first-parent, since 2026-12-11) | 1529 (2026-12-11T00:03:33Z -> 2026-12-15T00:32:26Z) | 1438 (2026-12-11T00:03:33Z -> 21:29:23Z) |
| Flip trains (gap >= 60 s) | 204 | 185 |
| n=1 / n<=2 | n<=2 61 | n<=2 54 |
| n<=2 share | 61/204 = **29.90%** | 54/185 = **29.19%** |
| Median train size | 4 | 5 |
| Multi-row trains | 164 | 150 |
| Median span (multi-row) | 43 s | 45.5 s |
| Min / max span | 1 s / 407 s | 1 s / 407 s |
| Multi-row trains with span <= 3 s | 7/164 = 4.27% | 6/150 = 4.00% |

91 row commits after the predecessor's freeze land in the evening trains; the day-level n<=2 share moves 29.19% -> 29.90% - flat. Small batches remain a stable ~29-30% property of the day's flips, and a 9-row train is above that floor (median size 4-5), which is what makes wave-44's null taus readable rather than pair-tests.

## Findings

1. **At readable size (n=9, 36 pairs), no key orders the wave-44 batch.** Filed asc +0.111 (20/16) and proxy desc +0.111 are null; the youngest row (git38, proxy 2819 s) landed 8th and the oldest-proxy row (git37, 15303 s) landed 5th; adjacent filed-asc pairs are 3/8. This is the first wave-44-sized test since wave-34's n=3 floor, and it reads the same null.
2. **Seat asc reads -0.444 (10/26) in this train and flips against both neighbours.** Wave-45 reads +0.127 and wave-43 -0.099 (same filter); pooled over 182 pairs seat is -0.099 (82/100). A seat-drain rule fitted to wave-44 alone (highest seat first) would mis-order wave-45. Largest magnitude here, still the sign-flip pattern.
3. **Composition is the publishable fact: seven fill generations, 3h28m14s of filing spread in a 21 s train.** Cycle434 (git37, git50) through cycle454 (git38); proxy ages 2819-15303 s, median 12303 s (205.05 min). "Rows from 7 fill cycles with a filed spread of 12494 s" is a per-batch fact; "oldest first" is not a law that survives the next train (wave-45 filed +0.382, wave-43 +0.055, wave-34 -1.000 at n=3).
4. **The batch emptied exactly its nine seats, and this row is one of the refills.** Zero-open list (tier B) = train seats (tier M) = git2,22,29,36,37,38,42,43,50; this row filed 23:12:45Z (tier D), 14 min after the train's last-but-one commit, as git38's replacement study. Its own prior study (wave-40 cluster timing) landed at position 8 of this train - gap-only against that file, cited not duplicated.
5. **Hub order stays unassigned 9/9; the only hub-side number is a 97 s implied bracket.** No per-row hub second relayed; lag-family bracket [23:00:50Z, 23:02:27Z] (tier B family [136, 212] s applied to tier M endpoints, 2026-12-14). Committer order is the verdict application order, never hub order.
6. **The scoped-landed delta (6) and the reconstructed count (9) disagree, and both are reported.** >=1869 vs >=1863 is a tier-B delta between different probes with possible borderline landings; the git/seat reconstruction (9 commits, 9 zero-open seats, exact match) is tier M+B. Picking the smaller number as "the batch size" would be force-fitting; the discrepancy is a limit, not a result.
7. **Census refutes an evening small-batch drift (again).** n<=2 share 29.19% -> 29.90% from the wave-34 freeze to this HEAD, median size 5 -> 4, max span unchanged at 407 s. Wave-44 (n=9) is a readable train in a population where ~30% of trains are n<=2 readability floors.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report every flip at batch level - n, train span and gaps, seats emptied, fill-cycle mix, per-row proxy ages, readable hub seconds x/n - and flag `hub order: unassigned` whenever per-row hub seconds are NIC. Never quote a within-batch position as a verdict about a seat.** | Wave-44: n=9 (M+B: 9 commits, 9 zero-open seats), span 21 s (22:58:34-55Z, gaps 2/2/2/2/2/3/5/3, median 2 s), hub seconds readable 0/9 (NIC, tier B), implied hub bracket [23:00:50Z, 23:02:27Z] 97 s (lag family, 2026-12-14); proxy median 12303 s, range 2819-15303 s; filed spread 12494 s over 7 fill cycles (434-454). |
| 2 | **Publish the per-batch tau with its n and conc/disc beside any ordering claim, under a readability floor: at n<=2 report size and spans only.** | Wave-44 filed asc +0.111 (20/16) and seat asc -0.444 (10/26) at n=9 (36 pairs) vs pooled filed +0.165 (106/76) and seat -0.099 (82/100) over 182 pairs (wave-43/44/45, same filter, 2026-12-14); n<=2 share of the day 61/204 = 29.90% (204 trains at HEAD `9f8ddf0`). |
| 3 | **Publish the fill-cycle mix with the tau: rows per fill cycle and the filed spread are per-batch facts; a within-batch key is not.** | Wave-44 mix = cycle434x2 + cycle435x2 + cycle438 + cycle442 + cycle449 + cycle452 + cycle454, filed spread 12494 s in a 21 s train; neighbours read filed +0.055 (wave-43 filter n=14) and +0.382 (wave-45 filter n=11) - no key survives all three. |
| 4 | **Stamp per-row READY/LANDED seconds and the pass id where the note is published - the only fix for the ordering question; hub rows already carry READY/FIX/LANDED timestamps (brief), so publish them into the clone at flip time.** | `notes_of` drops the event `at` (`burst/supervisor.py:102-106`, read 2026-12-14); Clock A NIC 9/9 and hub seconds NIC 9/9 in wave-44; day-wide filed tau +0.042 at 879 pairs is still null with every clock the tools do have (2026-12-14). |
| 5 (REJECTED) | **Predict or enforce oldest-filed-first / newest-first / seat-drain / listing-order inside the wave-44 batch.** | Wave-44 filed asc +0.111 (20/16), seat asc -0.444 (10/26 - a seat-drain rule fitted here flips on wave-45's +0.127); pooled filed +0.165 / seat -0.099 over 182 pairs; cited morning -0.209/+0.055 (n=14) and day-wide +0.042 at 879 pairs; wave-34 -1.000 at n=3. One train's reading is the sign-flip pattern, not a verdict - a NIC or single-train reading is never upgraded to a rule. |

Winner: rule 1. It is the only reading consistent with the wave-44 measurement (every computable key null or sign-flipping, every hub second NIC), with the neighbouring trains pooled (+0.165 filed / -0.099 seat over 182 pairs), and with the cited day-wide null (+0.042 at 879 pairs, 2026-12-14). Rules 2-4 cost one reporting line each; rule 5 is rejected on the deciding numbers above.

Measurable check for the winner (DONE WHEN for its follow-up): at the next flip freeze, the lander/retro output prints per batch `n, train span, hub window, rows by seat, readable hub seconds x/n, fill-cycle mix, proxy ages`, flags `hub order: unassigned` whenever per-row hub seconds are NIC, and a recomputation from git at that HEAD reproduces this row's census exactly (1529 row commits since 2026-12-11, 204 trains, n<=2 61/204 = 29.90%, median size 4, median span 43 s).

## Limits / unscanned scope

- **Hub order is unassigned for 9/9 rows.** No per-row hub LANDED second is relayed for wave-44 (tier B); the implied window [23:00:50Z, 23:02:27Z] is a lag-family bracket (97 s), not a measured window. Committer order is reported as the verdict application order (M), never as hub order.
- **True READY/FIX note seconds are NIC 9/9.** `notes_of` drops the event `at` (`burst/supervisor.py:102-106`); hub READY/FIX/LANDED timestamps exist on hub rows per the brief but are not in this clone; board-side FIX rounds with no git trace would not appear, so per-row first-try is bounded ("exactly one commit names each row id in `--all`", measured 2026-12-14), never proven.
- **Builder tips NIC.** No tip is used; the wave-34 precedent (172 `burst/*` refs, none naming its rows, 2026-12-14) is cited, not re-measured. Proxy age (filed->commit) is an upper bound, never READY age.
- **Scoped-landed delta unscanned.** Tier-B scoped counts >=1863 (wave-43 probe) -> >=1869 (this brief) -> >=1881 (wave-45 probe, 12 new since 23:12:50Z) imply a wave-44 delta of 6 against a reconstructed train/seat count of 9. The >= floors are at different probes, borderline landings are documented at other boundaries (2026-12-14), and the scoped definition is not in-clone: the discrepancy is reported, not resolved, and n=9 is labelled a git/seat reconstruction, not a hub join.
- **Filter sensitivity.** Comparator counts use the `SL-GOAL study` first-parent filter with a >=60 s break: wave-43 reads n=14 here vs hub n=15 (the 22:43:16Z commit is 65 s before the train), wave-45 reads n=11 here vs hub n=12 (SL-PLAN commit `43fccae` excluded by the subject filter). Wave-44 itself is n=9 under both the 60 s and 120 s breaks and under `--all` (exactly 9 commits in-window, measured 2026-12-14), so the headline batch is filter-invariant; the comparators are not, and are labelled.
- **Row-id decode is tier D** on the issuer clock (filing instant), not board-visibility time; all nine decodes are for rows named in git commit subjects, so no decode is inferred for any unrelayed row.
- **Scope cited, not re-judged (tier B, this row's brief):** probe claimed27 / todo20 / blocked15; zero-open git2,22,29,36,37,38,42,43,50; doubles git1,3,4,8,9,10,11,13,14,16,19,21,24,27,34,40; blocked15 rows / 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals - cited, not edited); scoped landed >=1869 (see delta limit above).
- **One batch, one day, n=9.** Wave-44 is a single 9-row train on 2026-12-14; the comparator pool is the same day's neighbouring trains plus cited same-day readings; no cross-day statistical claim is made, and the sign-flip pattern is the day's dominant reading at readable sizes.
- **External lander unscanned.** Whether an external lander re-orders a batch by a key no clone source exposes is unscanned (the lander implementation is not in this repo; the clone reads the land pass through its squash commits and the gate code it mirrors).
- **Census is git-clock trains, not hub flips.** Clustering row commits at gap >= 60 s splits hub batches that fall silent longer and merges flips closer than 60 s, so 204 is a context measure, not a hub-flip count.
- **Sibling facets on this cohort are gap-only.** The other eight cycle460 allocations (git2 refill latency, git22 claimed->land, git29/git50 fix->landed, git36 fix recovery, git37 verdict timing, git42 HELP rate, git43 verdict ordering on wave-44b) own their facets; this file adds only wave-44 verdict ordering (n=9 reconstruction, filed +0.111 / seat -0.444, pooled nulls). Prior fills in flight were not duplicated: `grep wave44 studies/` finds only the wave-45 brackets cited.

## Sources (dated; reference date 2026-12-14)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill9 cycle460, allocation git38 verdict-wave44-ordering): probe claimed27 / todo20 / blocked15; zero-open git2,22,29,36,37,38,42,43,50; doubles list; blocked15/14 seats cited; scoped landed >=1869; nine replacement seats listed (git2,22,29,36,37,38,42,43,50) | 2026-12-14 | tool (row brief) | Cohort seats, probe census, scoped landed, hub-second NIC statement |
| S2 | `git log --all` / `--first-parent` recomputed this run at HEAD `9f8ddf0369199a67673fb735de923aef3b78d9b2` (committer 2026-12-15T00:29:08Z): wave-44 train 22:58:34-55Z (n=9, span 21 s, gaps 2/2/2/2/2/3/5/3, neighbours 587 s / 890 s); exactly 9 commits in-window; comparator trains 22:44:21 (n=14 filter) and 23:13:45 (n=11 filter) with per-train conc/disc/tau; pooled filed +0.165 / seat -0.099 at 182 pairs; census 1529 row commits since 2026-12-11 / 204 trains / n<=2 61/204 = 29.90% / median 4 / multi 164 / span median 43 s, min 1 s, max 407 s, <=3 s 7/164 | 2026-12-14 | tool (git measurement) | All ordering taus, cohort reconstruction, census |
| S3 | `git show --stat` / `git merge-base --is-ancestor` / `git log --all --grep=<row id>` for the nine wave-44 commits (measured 2026-12-14): each 1 file (+197/+478/+379/+180/+235/+423/+281/+156/+197), author == committer == `B4L Fleet <fleet@b4l.invalid>`, all ancestors of HEAD, each row id exactly 1 hit, this row `t_261214231245a70338` 0 hits | 2026-12-14 | tool (git measurement) | Cohort identity, first-try bound, refill status |
| S4 | `studies/git43-verdict-wave34-ordering-1214.md` (git43, 2026-12-14): five-clock method, tau measure, NIC discipline, wave-34 filed -1.000 (0/3) at n=3, pooled +0.144 at 201 pairs, census at HEAD `606b1c1` (1438 / 185 / 29.19% / median 5 / 45.5 s), 172 burst refs NIC precedent | 2026-12-14 | method | Direct predecessor methodology, census baseline, comparators |
| S5 | `studies/git38-verdict-cluster-timing-wave40-1214.md` and `studies/git38-verdict-cluster-timing-wave31-1214.md` (git38, 2026-12-14): this seat's cluster precedents (wave-40 hub 19:44:09-45:23Z n=7 tier B; wave-31 two pulses n=8+8) - the wave-40 file landed as pos 8 of the wave-44 train | 2026-12-14 | method | Seat precedent, gap-only boundary |
| S6 | `studies/git47-verdict-wave32-ordering-1214.md` (git47, 2026-12-14): n=8 train filed asc +0.643 (23/5), seat +0.143 (16/12), day-wide null +0.042 at 879 pairs | 2026-12-14 | method | Larger-n ordering comparator |
| S7 | `studies/git12-claimed-to-land-cycle-time-wave45-1214.md` (git12, 2026-12-14): wave-45 hub window 23:17:13-45Z (n=12, scoped >=1881, 12 new since 23:12:50Z), git train times, commit->hub bracket [136, 212] s application (147-240 s window-to-window), pass age-blind Spearman +0.392 | 2026-12-14 | tool | Neighbour hub window, lag family, scoped wave-45 delta |
| S8 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; 08:43:50-08:44:50Z train n=14: filed asc tau -0.209 (36/91) :180, seat asc +0.055 (48/91) :184, `_tau` :349; day-wide filed tau +0.042 at 879 pairs :254) | 2026-12-14 | method | Tau method, morning null comparators |
| S9 | `superleader/land_gate.py` (`decide()` :110 - newest READY decides) and `superleader/landing_process.py` (`RowResult` verdict vocabulary land / send_back / hold), read this run | 2026-12-14 (files last committed 2026-12-09 / 2026-12-10) | tool | Verdict definition for the ordering question |
| S10 | `burst/supervisor.py` (`notes_of` returns only `{by, note}` and drops the event `at`, :102-106), read this run | 2026-12-14 (file 2026-12-12) | tool | Why true READY/LANDED seconds are NIC |
| S11 | `tests/test_fill23_claim_to_land_1210.py:147-149` (row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11), read this run | 2026-12-14 (file 2026-12-11) | method | Row-id decode tier D |
| S12 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness gate; `tools/` listing measured 2026-12-14) | 2026-12-14 | tool | Dated-source discipline and CHECK form |

Dated tally: S1-S12 = 12 dated sources, all inside the 60-day tool threshold at reference date 2026-12-14 (oldest file bodies at 2026-12-09/2026-12-11/2026-12-12, age 5/3/2 d); proven math (tau, median, gap/span arithmetic on stated values) is named in Method and not counted as a source. No number above rests on an invented timestamp; every NIC leg is printed as NIC.

## CHECK

Brief CHECK: `test -f studies/git38-verdict-wave44-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-verdict-wave44-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git38-verdict-wave44-ordering-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git38-verdict-wave44-ordering-1214.md`; the harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is owned by the harness config, is outside this brief, and is never staged.

### CHECK output (measured, not claimed; checker sub-agent run 2026-12-14)

```
$ test -f studies/git38-verdict-wave44-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-verdict-wave44-ordering-1214.md) -ge 5 && echo BRIEF-CHECK-OK
BRIEF-CHECK-OK
# dated grep count = 57 lines, >= 5 required (checker measured 54 pre-edit, 2026-12-14; recount after this block filled = 57)

$ python3 tools/study_freshness_check.py studies/git38-verdict-wave44-ordering-1214.md --today 2026-12-14
studies/git38-verdict-wave44-ordering-1214.md: dated=30 oldest=2026-12-09 reference=2026-12-14
# exit 0, no STALE line

$ python3 -m pytest -q
5727 passed, 4 skipped, 409 xfailed in 279.70s (0:04:39)
# whole suite green, exit 0 (checker run 2026-12-14; this row adds no code)

$ git status --short
 M opencode.json                      (pre-existing harness-config delta, present before this row's first edit; restored before commit, never staged)
?? studies/git38-verdict-wave44-ordering-1214.md   (this row's only new file)
```

## FILES

studies/git38-verdict-wave44-ordering-1214.md (new, this file only)

---

*Study conducted 2026-12-14, reference date 2026-12-14; git measurement freeze HEAD `9f8ddf0` (committer 2026-12-15T00:29:08Z), census freeze 2026-12-15T00:32:26Z.*
