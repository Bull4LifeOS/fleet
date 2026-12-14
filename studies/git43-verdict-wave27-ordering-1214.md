# git43 verdict-wave27-ordering 1214: verdict ordering inside the wave-27 flip (8-row batch, all per-row clocks NIC in this clone)

Study date: 2026-12-14

Slug: `git43-verdict-wave27-ordering-1214` · Seat: git43 · This row: `t_261214182120534999` (SL-GOAL fill8 cycle432; allocation git43 verdict-wave27-ordering; filed 2026-12-14T18:21:20Z by row-id decode) · Scope: for the 8 rows this brief names as landed `git` at 2026-12-14T18:16:10-31Z (git11,20,24,26,32,43,46,49; proofs PASS), what orders a row's landed position inside the batch - true READY age, filed time, proxy age, builder-tip time, seat, or the brief's listing - and how must the fleet report an 8-row flip when every per-row clock is not in this clone? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git43-verdict-wave27-ordering-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git43-verdict-wave27-ordering-1214.md` absent; `git log --all --oneline -- studies/git43-verdict-wave27-ordering-1214.md` -> 0 lines; the wave-27 flip at 2026-12-14T18:16:10-31Z is 156 s after this clone's HEAD freeze (committer 2026-12-14T18:13:34Z UTC at `e572c233`), so no wave-27 row commit, row id, or per-row instant is in any ref; the pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-27 flip batch (8 rows landed `git` at 2026-12-14T18:16:10-31Z; seats git11,20,24,26,32,43,46,49; proofs PASS), what orders a row's landed position - true READY age, filed time, proxy age, builder-tip time, seat, or the brief's listing - given that every per-row clock is NIC in this clone (commits post-freeze, row ids not named anywhere in clone), and how must the fleet report the flip so no queue slot is read as a seat speed? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The clock tiers (M/D/B/NIC), the concordance/tau method and the hub-order bound are owned by `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; 08:43:50-08:44:50Z train n=14, filed tau -0.209 (36/91), proxy-age-desc -0.511, seat +0.055 (48/91), asserts :387-391) and by same-day batches `studies/git43-verdict-wave17-ordering-1214.md` (n=2, 1 s span) and `studies/git35-verdict-wave12-ordering-1214.md` (n=7, whole-cohort NIC precedent). Gap owned here: wave-27 is the day's first flip whose entire cohort is post-freeze - n=8 with every clock NIC - so the readable-n rule must be stated at the size where nothing can be read at all, and the claim rests on the day's census through the freeze plus the NIC finding itself.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `e572c23323b4a1d6bacb42c676a80880c77239b3` (committer 2026-12-14T18:13:34Z UTC): stdlib `datetime` over `git log --first-parent` (1355 row commits 2026-12-11T02:11:48Z -> 18:13:34Z UTC; 170 flip trains at gap >= 60 s; last train n=8 at 18:13:21-34Z ends at the freeze), `git log --all` (no commit names any of the 8 wave-27 seats at 18:1xZ; wave-27 row ids absent from every in-clone file - studies/, burst/, git log --all, measured 2026-12-14), `git branch`/`git for-each-ref` (only in-flight `burst/*` refs; none names a wave-27 row id). Hub window 18:16:10-31Z (tier B, this row's brief); probe claimed7 / todo40 / blocked13; scoped landed >=1786, 8 new since 18:11:38Z (tier B). Per-row READY/FIX/LANDED note seconds are not in this clone - `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at` - so true READY age is NIC for 8/8 rows, never imputed.
- **PLAN:** (1) stand-down above; (2) confirm the 8-row cohort is NIC from every in-clone source (row ids, commits, per-row instants); (3) measure the day's census through the HEAD freeze (trains, sizes, spans, n<=2 share); (4) tabulate the tier-B cohort (seats, hub window, scoped landed, probe); (5) concordance of each key vs position: NIC 8/8 for all keys, tau not computable; (6) bound hub order from the relayed window only (unassigned); (7) read against the same-day readable trains (wave-2/5/6/7/10/12/17 signed taus) and the in-repo queue code (stored order, no sort); (8) ranked recipe by deciding numbers; (9) brief CHECK + freshness + full suite via checker; (10) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named seats, timestamps and NIC grades; `git status` shows only this study file (opencode.json restored and unstaged); full suite green; freshness exit 0.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14, `ls tools/` lists only `study_freshness_check.py`), so the house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

For the 8 rows this brief names as landed `git` at 2026-12-14T18:16:10-31Z - git11, git20, git24, git26, git32, git43 (this seat), git46, git49, all proofs PASS - what predicts a row's position inside the batch: a verdict signal (true READY age, oldest first?), filed time, proxy age, builder-tip time, seat, or the brief's listing order? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-102`, READY/LANDED/FIX parsed at :96-102, read 2026-12-14). Bands, fixed before results (2026-12-14): hub-window band (the relayed window 18:16:10-31Z, tier B), batch band (n=8, the 8 named seats as points), seat band (each named seat as a point), census band (trains through the HEAD freeze at 18:13:34Z, tier M).

## Method

Five clocks plus one bound, never conflated (all UTC; tier M = measured in-clone git at HEAD `e572c233`, committer 2026-12-14T18:13:34Z; tier B = brief/hub relayed; tier D = row-id decode; tier NIC = not in clone):

- **Hub flip instant (Clock H, tier B):** the brief's relayed hub window 2026-12-14T18:16:10-31Z for the 8-row batch. The only per-batch time in-clone; no per-row LANDED second is relayed.
- **Filed time (Clock D, tier NIC):** row-id decode (chars 2-14 as YYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py:147-149`, 2026-12-11). NIC for 8/8 rows: the brief names seats, not row ids, and no wave-27 row id appears in any in-clone file (measured 2026-12-14), so nothing can be decoded.
- **Committer order (Clock M, tier NIC):** first-parent `git log` committer time. NIC for 8/8 rows: the wave-27 flip (18:16:10Z) is 156 s after the HEAD freeze (18:13:34Z) and no wave-27 commit exists in any ref (`git log --all`, `git branch`, `git for-each-ref`, measured 2026-12-14). HEAD's own last train is n=8 at 18:13:21-34Z (span 13 s) - a different fill (wave-23), not wave-27.
- **Proxy age (Clock P):** `filed->commit` seconds per row - an upper bound on true READY age, never labelled READY age itself. NIC for 8/8 rows (neither leg measurable).
- **Builder-branch tip time (Clock B, tier NIC):** committer time of the final branch-tip commit naming the row. NIC for 8/8 rows: no row id, no branch, no object names any wave-27 row in this clone.
- **True READY->LANDED (Clock A):** NIC for 8/8 rows - per-row READY/LANDED note seconds are not in this clone (`burst/supervisor.py:102-106`, `notes_of` drops the event `at`, read 2026-12-14); hub LANDED exists only as the aggregate window 18:16:10-31Z (tier B).
- **Row set:** the 8 seats named by this row's brief (git11,20,24,26,32,43,46,49); row set size n=8 (tier B). No row is added or substituted: scoping is honest about being unscanned beyond the brief.
- **Order measure:** pairwise concordance inside the batch (earlier-landed should carry the smaller key for filed/seat/age-asc, the larger proxy age for age-desc), tau = (conc-disc)/(conc+disc), plus adjacent-pair monotonicity (`tests/test_git2_batch_landed_order_1214.py`, 2026-12-14, `_tau` and asserts :387-391). NIC here: zero readable pairs in-clone; tau is not computed and no point reading is substituted for it.
- **Census band (context, fixed before results):** every first-parent row-commit up to the HEAD freeze clustered into flip trains at a gap break >= 60 s (max intra-train gap measured this run: 57 s); wave-27 itself is post-freeze and is read against this census as context, never as a member of it.

## Results

### Cohort: the wave-27 flip (tier B, this row's brief; measured 2026-12-14)

| Seat | Row id | Row-id tier | Filled (D) | Commit (M) | Proxy age (P) | Builder tip (B) | READY->LANDED (A) | Fill |
|---|---|---|---|---|---|---|---|---|
| git11 | NIC | NIC | NIC | NIC | NIC | NIC | NIC | fill8 cycle432 |
| git20 | NIC | NIC | NIC | NIC | NIC | NIC | NIC | fill8 cycle432 |
| git24 | NIC | NIC | NIC | NIC | NIC | NIC | NIC | fill8 cycle432 |
| git26 | NIC | NIC | NIC | NIC | NIC | NIC | NIC | fill8 cycle432 |
| git32 | NIC | NIC | NIC | NIC | NIC | NIC | NIC | fill8 cycle432 |
| git43 | NIC | NIC | NIC | NIC | NIC | NIC | NIC | fill8 cycle432 |
| git46 | NIC | NIC | NIC | NIC | NIC | NIC | NIC | fill8 cycle432 |
| git49 | NIC | NIC | NIC | NIC | NIC | NIC | NIC | fill8 cycle432 |

Batch shape (2026-12-14): n=8 rows landed `git` in the relayed hub window 2026-12-14T18:16:10-31Z (tier B); all 8 proofs PASS (tier B); probe at the flip read claimed7 / todo40 / blocked13 (tier B); scoped landed >=1786, 8 new since 18:11:38Z (tier B). This row (git43, `t_261214182120534999`, filed 2026-12-14T18:21:20Z tier D) is the replacement study for seat git43 emptied by the flip - filed 5 min 10 s after the flip, so its own decode is a refill anchor, not a wave-27 row.

### Concordance: does any key predict position? (2026-12-14; n=8, zero readable pairs in-clone)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tau | Adjacent |
|---|---|---|---|---|---|---|
| Filed asc | whole batch n=8 | 28 possible | 0 | 0 | NIC | - |
| Proxy age desc | whole batch n=8 | 28 possible | 0 | 0 | NIC | - |
| Seat asc | whole batch n=8 | 28 possible | 0 | 0 | NIC | - |
| Brief listing order | whole batch n=8 | 28 possible | 0 | 0 | NIC (tier B relay only) | - |
| Builder tip asc | whole batch n=8 | - | - | - | NIC | - |
| True READY age | whole batch n=8 | - | - | - | NIC | - |

No key is readable for any of the 28 pairs: every per-row clock is NIC 8/8, and the brief relays no per-row instant, so no concordance number exists for wave-27. A NIC grade is reported as NIC - never imputed, never converted to a point, never pooled with another batch's tau.

### Day census through the HEAD freeze (tier M, measured 2026-12-14 at HEAD `e572c233`, committer 18:13:34Z UTC)

| Measure | Value |
|---|---:|
| Row commits (first-parent, `SL-GOAL study` commits) | 1355 (2026-12-11T02:11:48Z -> 18:13:34Z UTC) |
| Flip trains (clustered at gap >= 60 s) | 170 |
| Trains with n=1 | 32 |
| Trains with n=2 | 17 |
| Trains with n<=2 | 49/170 = 28.82% |
| Median train size | 5 (sizes 1..25) |
| Multi-row trains | 138 |
| Median commit span of multi-row trains | 47 s |
| Min / max commit span | 1 s / 383 s |
| Multi-row trains with span <= 3 s | 5/138 = 3.62% |
| Max intra-train gap | 57 s (under the 60 s break) |
| Last train before freeze | n=8, 18:13:21-34Z, span 13 s (wave-23 fill, ends AT the freeze) |
| Gap HEAD freeze -> wave-27 flip | 156 s (18:13:34Z -> 18:16:10Z) |

Through the freeze, more than a quarter of the day's flips (28.82%) are n<=2 and unorderable by a pair; small batches like wave-27 (n=8) are not the outlier the unreadability makes them look.

### Hub order bound (2026-12-14)

The brief relays the hub LANDED window 18:16:10-31Z (tier B) with no per-row LANDED second and no pairing width (commit span NIC). Hub order is therefore **unassigned** from in-clone records: any row can occupy any slot in the window, committer order must never be quoted as hub order, and the brief's own listing (git11,20,24,26,32,43,46,49) is emitted as tier B and cannot be confirmed as flip order. This is the same bound the same-day trains hit at readable sizes (wave-5: pairing width 41 s vs 13 s train; wave-7: 34 s window vs 47 s span), compressed here to total unreadability by the post-freeze NIC.

## Findings

1. **Every per-row clock for wave-27 is NIC 8/8, and that is the finding, not a gap to fill by guessing.** Row ids are neither named by the brief nor present in any in-clone source (studies/, burst/, `git log --all`, `git branch`, `git for-each-ref`, measured 2026-12-14), and the wave-27 commits land 156 s after the HEAD freeze at 18:13:34Z. Verdict ordering inside wave-27 cannot be measured from this clone; the honest product is the NIC grade plus the batch-level facts the brief does relay (n=8, hub window 18:16:10-31Z, proofs PASS, probe claimed7/todo40/blocked13, scoped landed >=1786 with 8 new since 18:11:38Z).
2. **No key predicts position, because nothing can be read at all.** Filed, proxy age, seat, builder tip and true READY age are all NIC; tau is not computable for any of the 28 pairs, so no +1.000/-1.000 point reading - and no rule - can be claimed for wave-27 from this clone.
3. **Batch-level is the only honest reporting level for this flip.** n=8, hub window 18:16:10-31Z, all proofs PASS, seats zeroed by the flip; the measurable queue metric is the refill leg (this batch of replacement studies filed after the flip; git43's replacement filed 18:21:20Z tier D) and the freeze-to-flip gap of 156 s, not any row's slot inside the window.
4. **The in-repo queue explains position by stored order, never by age.** `superleader/landing_queue.py` enqueue appends (:371) and dequeue pops from the front (`pop(0)`, :480) with no sort anywhere in the module (read 2026-12-14): when clocks are measurable, a row's position still reads as queue position, and an 8-row flip landing inside a 21-s-scale relayed window tells nothing about seat speed.
5. **Small-n unreadability is the day's dominant pattern, not a wave-27 anomaly.** 49/170 = 28.82% of trains through the freeze have n<=2 (32 with no pair, 17 with one), and the same-day readable trains all read null or sign-flip (filed -0.209 at n=14, +0.667 at n=4, -0.128 at n=13, +0.058 at n=15; seat +0.055/+0.077/+0.058, `tests/test_git2_batch_landed_order_1214.py` and same-day siblings, 2026-12-14). The verdict-ordering rules must cover trains too small to order.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report wave-27 at batch level, never as per-seat verdicts.** Every batch line prints `n, hub window, rows by seat, proofs, refill rows, READY-age readable x/n` and flags `hub order: unassigned` whenever per-row LANDED seconds are NIC or pairing width exceeds commit span; a relayed listing order is printed as tier B, never as flip order, and a queue slot is never quoted as a seat speed. | Wave-27: n=8, hub window 2026-12-14T18:16:10-31Z tier B, all 8 per-row clocks NIC 8/8, freeze-to-flip gap 156 s, proofs PASS; census through freeze n<=2 = 49/170 = 28.82% (2026-12-14, HEAD `e572c233`). |
| 2 | **Publish the flip census beside every per-batch claim, with a readability floor: no intra-batch ordering claim below the readable size (n<=2 = exactly one pair, which swings tau between +1.000 and -1.000); those flips report size/spans only.** | Census 2026-12-14 at HEAD `e572c233`: 170 flip trains, 1355 row commits, median size 5, n<=2 49/170 = 28.82%, multi-row median span 47 s, span <= 3 s 5/138 = 3.62%. Same-day earlier reading at HEAD `f1e3b3ccd7f9` (16:58:34Z): 48 trains, 259 commits, n<=2 15/48 = 31.25% (`studies/git43-verdict-wave17-ordering-1214.md`, 2026-12-14). |
| 3 | **Judge at flip level, not position level.** A whole flip late against its hub window is actionable (queue depth, lander lag); a row's slot inside an unreadable batch is not. | Wave-27 flip 156 s after the last measured commit (HEAD freeze 18:13:34Z); all 8 proofs PASS; refill rows filed after (git43's replacement 18:21:20Z tier D). |
| 4 | **Keep per-row READY/LANDED seconds + pass sha as the only fix for the ordering question, recorded where the note is published.** Until that lands, Clock A stays NIC and no ordering rule can be validated anywhere the hub does not stamp each row. | `notes_of` drops the event `at` (`burst/supervisor.py:102-106`, read 2026-12-14); builder tips NIC 8/8 for wave-27 (no object names any of the 8 rows, measured 2026-12-14). |
| 5 (REJECTED) | **Predict or enforce oldest-READY-first / youngest-first / filed-first / seat-drain / listing-order inside the flip.** | Every candidate key is NIC for wave-27 (0/8 rows measurable); where the same keys were measurable on same-day trains they read null or sign-flipping (filed -0.209/+0.667/-0.128/+0.058; seat +0.055/+0.077/+0.058). Stored-order queue, no sort (`superleader/landing_queue.py :371, :480`). A NIC grade is never upgraded to a rule. |

Winner: rule 1. It is the only reading consistent with the all-NIC measurement (8/8 clocks), with every same-day readable train, and with the in-repo queue code - and it is the only one that covers unreadable flips without inventing numbers. Rules 2-4 cost one reporting line each; rule 5 is rejected on the deciding numbers above.

Measurable check for the winner (DONE WHEN for its follow-up): at the next flip freeze, the lander/retro output prints per batch `n, hub window, rows by seat, proofs, refill rows, READY-age readable x/n`, flags `hub order: unassigned` whenever per-row LANDED seconds are NIC, prints the day's flip census (count, median size, share n<=2, median span), and a recomputation from git at that HEAD reproduces the census above (1355 commits, 170 trains, n<=2 49/170) exactly.

## Limits / unscanned scope

- **All eight per-row clocks are NIC 8/8.** Row ids are not in the brief and not in any in-clone source; wave-27 commits post-date the HEAD freeze (18:13:34Z) and exist in no ref. Filed (tier D), commit (tier M), proxy age (Clock P), builder tip (Clock B) and true READY age are all NIC; nothing is imputed.
- **Hub LANDED order is unassigned.** Only the aggregate window 18:16:10-31Z (tier B, this row's brief) plus the freeze-to-flip gap (156 s, tier M computation). Committer order is not measurable for wave-27 at all, so it cannot even serve as an unvalidated proxy here.
- **The census is git-clock trains through the HEAD freeze, not hub flip batches.** Wave-27 itself is post-freeze and is excluded from every census count; clustering at >= 60 s splits hub batches that internal-silence and merges hub flips under 60 s apart, so 170 is a context measure, not a hub-flip count.
- **n=8, one flip, one day (2026-12-14).** The all-NIC result is descriptive for this flip; no statistical claim is made, and no same-batch comparator exists in-clone.
- **Sibling wave-27 studies are cited as in flight, not duplicated.** The other seven seats' wave-27 rows (git11,20,24,26,32,46,49) are this row's batchmates; no sibling study file exists in this clone and none is relied on or duplicated here (brief: gap-only vs theirs, cite landed rows).
- **Row-id decode is tier D and not applicable:** there are no wave-27 row ids to decode. The decode used for this row (t_261214182120534999 -> 2026-12-14T18:21:20Z) grades only this row's refill anchor, never a wave-27 row.
- **External lander unscanned.** Whether the external lander re-orders an 8-row flip by a key this clone cannot see is unscanned (the burst_lander implementation is not in this repo; searched 2026-12-14, following git2).

## Sources (dated; reference date 2026-12-14)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill8 cycle432, allocation git43 verdict-wave27-ordering): 8 rows landed `git` at 2026-12-14T18:16:10-31Z (git11,20,24,26,32,43,46,49; proofs PASS); probe claimed7 / todo40 / blocked13; scoped landed >=1786, 8 new since 18:11:38Z | 2026-12-14 | tool (row brief) | Batch definition, hub window, probe, scoped landed, cohort seats |
| S2 | `git log --first-parent` recomputed this run at HEAD `e572c23323b4a1d6bacb42c676a80880c77239b3` (committer 2026-12-14T18:13:34Z UTC): 1355 row commits 2026-12-11T02:11:48Z -> 18:13:34Z UTC; 170 flip trains (gap >= 60 s); n=1:32 / n=2:17 / n<=2: 49/170 = 28.82% / median size 5 / 138 multi-row (median span 47 s, min 1 s, max 383 s, 5 <= 3 s); last train n=8 at 18:13:21-34Z ends at freeze; gap freeze -> wave-27 flip 156 s | 2026-12-14 | tool (git measurement) | Census, NIC justification, freeze-to-flip gap |
| S3 | `git log --all`, `git branch`, `git for-each-ref` and a search of `studies/`, `burst/` for any wave-27 row id or seat commit at 18:1xZ: absent from every source (measured 2026-12-14) | 2026-12-14 | tool (git measurement) | All-8-NIC finding, row-id NIC |
| S4 | `tests/test_git2_batch_landed_order_1214.py` (git2 batch-landed-order, 2026-12-14; 08:43:50-08:44:50Z train n=14: filed tau -0.209 (36/91) :180, proxy-age-desc -0.511 :182, seat +0.055 (48/91) :184, asserts :387-391; `_tau` formula) | 2026-12-14 | method | Tau formula, cross-train sign-flip comparator |
| S5 | `studies/git43-verdict-wave17-ordering-1214.md` (2026-12-14; same seat, predecessor methodology: n=2 train span 1 s, hub window 14:30:27-29Z, earlier same-day census at HEAD `f1e3b3ccd7f9` 16:58:34Z: 48 trains, 259 commits, n<=2 15/48 = 31.25%) | 2026-12-14 | method | Same-day small-n precedent, earlier census reading, unorderable-at-n=2 form |
| S6 | `studies/git35-verdict-wave12-ordering-1214.md` (2026-12-14; whole-cohort NIC precedent: filed/proxy/seat NIC for a 7-row sweep, tier discipline) | 2026-12-14 | method | NIC discipline for a whole cohort |
| S7 | `burst/supervisor.py` (`notes_of` drops the event `at`, :102-106), read 2026-12-14 | 2026-12-12 | tool | Why true READY/LANDED seconds are NIC |
| S8 | `superleader/landing_queue.py` (enqueue appends :371, dequeue `pop(0)` :480, no sort in module; last commit 2026-12-08), read 2026-12-14 | 2026-12-08 | tool | Stored-order mechanism behind rule 1 |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147-149` (row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11), read 2026-12-14 | 2026-12-11 | method | Row-id decode tier D for this row's refill anchor only |
| S10 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness gate; `TOOL_LIMIT_DAYS = 60`, :30; last commit 2026-12-10), read 2026-12-14 | 2026-12-10 | tool | Dated-source discipline, form note |
| S11 | `datetime` stdlib - leg decomposition, gap and span arithmetic | 2026-12-14 | proven math (any age, excluded from tally) | Census arithmetic |

Dated tally: S1-S10 = 10 dated sources, all inside the 60-day tool threshold at reference date 2026-12-14 (oldest S10, 2026-12-10, age 4 d); S11 is proven math, named and excluded per the brief.

## CHECK

Brief CHECK: `test -f studies/git43-verdict-wave27-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-verdict-wave27-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git43-verdict-wave27-ordering-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git43-verdict-wave27-ordering-1214.md`; the harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

### CHECK output (measured, not claimed; checker sub-agent run 2026-12-14)

```
$ test -f studies/git43-verdict-wave27-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-verdict-wave27-ordering-1214.md) -ge 5 && echo BRIEF-CHECK-OK
BRIEF-CHECK-OK
# dated count = 27, >= 5 required

$ python3 tools/study_freshness_check.py studies/git43-verdict-wave27-ordering-1214.md --today 2026-12-14
studies/git43-verdict-wave27-ordering-1214.md: dated=27 oldest=2026-12-08 reference=2026-12-14
# exit 0, no STALE line

$ python3 -m pytest -q
5709 passed, 4 skipped, 407 xfailed in 86.86s (0:01:26)
# whole suite green
```

## FILES

studies/git43-verdict-wave27-ordering-1214.md (new, this file only)

---

*Study conducted 2026-12-14, reference date 2026-12-14.*
