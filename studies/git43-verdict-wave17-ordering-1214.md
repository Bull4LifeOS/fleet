# git43 verdict-wave17-ordering 1214: verdict ordering inside the wave-17 flip (a 2-row train)

Study date: 2026-12-14

Slug: `git43-verdict-wave17-ordering-1214` · Seat: git43 · This row: `t_261214144037d55930` (SL-GOAL fill2 cycle411; allocation git43 verdict-wave17-ordering) · Scope: for the 2 rows this brief names as landed `git` at 2026-12-14T14:30:27-29Z (git18 `t_2612141320466356cb`, git43 `t_261214125010c69613`; proofs PASS), what orders a row's landed position inside the train - true READY age, filed time, proxy age, builder-tip time, seat, or the relayed listing - and which reporting rule keeps a queue slot inside an n=2 train from being read as a verdict on the later row's seat? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git43-verdict-wave17-ordering-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git43-verdict-wave17-ordering-1214.md` absent; brief CHECK red on the absent file. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-17 flip batch (2 rows landed 2026-12-14, git clock 14:28:05-06Z, relayed hub window 14:30:27-29Z tier B), what orders a row's landed position - true READY age, filed time, proxy age, builder-branch tip, seat, or the brief's own listing - and how must the fleet report the order of a 2-row train so a queue slot is never quoted as a seat speed? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The clock tiers, tau concordance and the hub-order bound are owned by `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; 08:47Z train n=14, filed tau -0.209 (36/91), age-desc -0.511, seat +0.055 (48/91), asserts :387-391) and by the same-day batches `studies/git49-verdict-wave5-ordering-1214.md` (n=4) and `studies/git49-verdict-wave6-ordering-1214.md` (n=13), with the two-lane interleave reading at `studies/git23-verdict-wave7-ordering-1214.md` (n=15). Gap owned here: wave-17 is the smallest flip of the-day set - a 2-row train with a 1 s commit span - where every larger batch's winner rule ("order is stored-queue order, hub order unassigned") must be restated at the size where no key can be read at all (n=2 gives 1 pair; one flipped pair swings tau between +1.000 and -1.000). The wave-17 fill itself is the replacement (fill2-cycle411) for the two seats this 14:30Z flip emptied, so the train is measured here against the day's whole flip census, not as an isolated case.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `f1e3b3ccd7f9fc76eb3628edc39cbbec1d79ae4a` (committer 2026-12-14T16:58:34Z), stdlib `datetime` over `git log --first-parent` (the wave-17 train is 2 contiguous row-commits at 14:28:05-06Z, isolated 889 s before / 901 s after by neighbouring row-commits `3f4e5b6` 14:13:16Z and `b725b74` 14:43:07Z), `git log --all --grep=<row>` (builder tips: 1 object per row = its own squash, NIC 2/2), `git branch` (only in-flight `burst/*` branches; neither wave-17 row names one), and row-id filing decode (tier D). Hub window 14:30:27-29Z, the probe readings (claimed16 / todo35 / blocked13, scoped landed >=1757, 2 new since 14:30:22Z) and the 2-row batch definition are tier B (this row's brief). Per-row READY/FIX/LANDED note seconds are not in this clone - `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at` - so true READY age is NIC for 0/2 rows, never imputed.
- **PLAN:** (1) stand-down above; (2) fix the 2-row cohort by first-parent contiguity at HEAD and verify isolation; (3) tabulate per-row filed (D), commit (M), proxy age, fill id; (4) concordance of each key vs committer order at n=2; (5) bound hub order from the relayed window and commit span; (6) read the train against the day's flip census (48 trains, 259 row commits) and against wave-2/5/6/7 signed taus; (7) ranked recipe by deciding numbers; (8) brief CHECK + freshness + full suite via checker; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14, `ls tools/` lists only `study_freshness_check.py`), so the house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

For the 2 rows this brief names as landed `git` at 2026-12-14T14:30:27-29Z - git18 `t_2612141320466356cb` (seat-claim-age-distribution-wave12, fill7-cycle403) and git43 `t_261214125010c69613` (verdict-wave10-ordering, fill1-cycle400; this seat's own predecessor row) - what predicts a row's position inside the train: a verdict signal (true READY age, oldest first?), filed time, proxy age, builder-tip time, seat, or the brief's listing order? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-102`, READY/LANDED/FIX parsed at :96-102, READY formatted `READY <branch> <sha12>` at :49-65, read 2026-12-14). Bands, fixed before results (2026-12-14, predecessor bands): filed cohort (one row per dispatch fill - cycle400 vs cycle403), sub-batch (a single 1 s train), seat band (git18 / git43 as points, n=2 total).

## Method

Four clocks plus one bound, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Committer order (tier M, primary):** first-parent `git log` committer time at HEAD `f1e3b3ccd7f9` (2026-12-14T16:58:34Z). The only measured per-row order in-clone; used as proxy for landed (judge) order, labelled as such - the git2 discipline (`tests/test_git2_batch_landed_order_1214.py:128-134`, 2026-12-14).
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC.
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper bound for true READY age (it contains claim+build legs), never labelled READY age itself.
- **Builder-branch tip time (Clock B):** committer time of the final branch-tip commit naming the row (`git log --all --grep=<row>`). NIC for 2/2 rows at this HEAD: for each row the only object naming it is its own squash; `git branch` carries no branch for either row id (measured 2026-12-14).
- **True READY->LANDED (Clock A):** NIC for this batch - per-row READY and LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`). Hub LANDED exists only as the aggregate window 14:30:27-29Z (tier B, this row's brief).
- **Order measure:** pairwise concordance inside the train (earlier-landed should carry the smaller key for filed/seat/listing-position, the larger proxy age for age-desc), tau = (conc-disc)/(conc+disc), plus adjacent-pair monotonicity. At n=2 there is 1 pair; one flipped pair moves tau between +1.000 and -1.000, so every tau here is a point reading, never a headline - the claim strength comes from the joint reading with the day's larger trains.
- **Cohort:** the 2 squash commits are first-parent positions contiguous with no intervening commit at HEAD (measured 2026-12-14); the previous row-commit `3f4e5b6` (2026-12-14T14:13:16Z) sits 889 s before position 1 and the next `b725b74` (14:43:07Z) 901 s after, so the train is isolated. One row was dispatched by fill1-cycle400 and the other by fill7-cycle403 - two dispatch fills, one row each.
- **Census band (context, fixed before results):** every first-parent row-commit of 2026-12-14 clustered into flip trains at a gap break >= 60 s (max intra-train gap measured this run: 57 s, the 07:58Z two-row train; the break threshold's own cautions are in Limits); the wave-17 train is then read against the size and span distribution of the day.

## Results

### Train rows in committer order (tier M/D, measured 2026-12-14, HEAD `f1e3b3ccd7f9`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Dispatch fill |
|---:|---|---|---|---|---:|---|
| 1 | git43 | t_261214125010c69613 | 2026-12-14T12:50:10Z | 14:28:05Z `c7736a58b9e0` | 5875 | fill1-cycle400 |
| 2 | git18 | t_2612141320466356cb | 2026-12-14T13:20:46Z | 14:28:06Z `df36bffd1a81` | 4040 | fill7-cycle403 |

Train shape (2026-12-14): commit span 1 s (14:28:05-06Z, the tightest of the day's 39 multi-row trains); median proxy age of the pair 4957.5 s (5875/4040, ratio 1.45); filed gap 1836 s (30m36s) across a 1 s commit gap. The brief's listing order (git18, then git43) is the **reverse** of measured committer order (git43, then git18). The relayed hub window is 2 s wide (14:30:27-29Z, tier B).

### Concordance: does any key predict position? (2026-12-14; n=2, exactly 1 pair)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|
| Filed asc (oldest filed first) | whole train n=2 | 1 | 1 | 0 | +1.000 (point) | 1/1 |
| Proxy age desc (oldest age first) | whole train n=2 | 1 | 1 | 0 | +1.000 (point) | 1/1 |
| Seat asc | whole train n=2 | 1 | 1 | 0 | +1.000 (point) | 1/1 |
| Brief listing order (git18 first) | whole train n=2 | 1 | 0 | 1 | -1.000 (point, if it is hub order) | 0/1 |
| Builder tip asc | whole train n=2 | - | - | - | NIC | - |
| True READY age | whole train n=2 | - | - | - | NIC | - |

The three in-clone keys agree unanimously and read +1.000: git43 filed 1836 s earlier (12:50:10Z vs 13:20:46Z), carries 1.45x the proxy age (5875 s vs 4040 s), and sorts first by seat. Against them stands the brief's own listing, which names git18 first. Both readings can coexist only because the train cannot be ordered: see the hub bound. A 1-pair tau carries no rule - it is +1.000 on all three keys and -1.000 on the listing simultaneously, which is precisely why n=2 is the floor of readability.

### Day flip census (tier M, measured 2026-12-14 at HEAD `f1e3b3ccd7f9`; 259 row commits)

| Measure | Value |
|---|---:|
| Flip trains (row-commits clustered at gap >= 60 s) | 48 |
| Trains with n=1 | 9 |
| Trains with n=2 | 6 (06:28, 06:57, 07:58, 12:43, 14:28, 14:43Z) |
| Median train size | 4.0 (sizes 1..25) |
| Trains with n<=2 | 15/48 = 31.25% |
| Multi-row trains | 39 |
| Median commit span of multi-row trains | 18 s |
| Min / max commit span | 1 s (the wave-17 train) / 210 s |
| Multi-row trains with span <= 3 s | 5/39 = 12.8% |

Wave-17 is the smallest flip of the-day set by span (1 s, against the 18 s median and the 210 s max) and one of 6 two-row flips. Nearly a third of the day's flips (31.25%) leave no pair at all or exactly one pair, so the population the verdict-ordering rules must cover is dominated by trains too small to read.

### Hub order bound (2026-12-14)

The brief relays the hub LANDED window 14:30:27-29Z (2 s, tier B) for the train whose measured git committer range is 14:28:05-06Z (1 s, tier M). Per-row commit->hub-flip offsets lie in [141 s, 144 s] - a pairing width of 3 s against a 1 s train span, so either row can occupy either slot in the window and hub LANDED order is **unassigned** from in-clone records: committer order must never be quoted as hub order, and the relayed listing (git18 first) cannot be confirmed as flip order. This is the git49 wave-5 bound (41 s width vs 13 s train, `studies/git49-verdict-wave5-ordering-1214.md`, 2026-12-14) compressed to its limit - a 2-row train with zero slack. The wave-7 bound has the same shape (relayed hub window 34 s vs 47 s commit span, `studies/git23-verdict-wave7-ordering-1214.md`, 2026-12-14).

### Cross-train sign comparison (same day, 2026-12-14)

| Batch | n | Filed tau | Age tau (as named) | Seat tau | Hub order | Source |
|---|---:|---:|---|---|---|---|
| wave-2 (08:47Z) | 14 | -0.209 (36/91) | -0.511 (desc) | +0.055 (48/91) | unassigned | `tests/test_git2_batch_landed_order_1214.py` |
| wave-5 | 4 | +0.667 | +0.667 (desc) | -1.000 (desc) | unassigned | `studies/git49-verdict-wave5-ordering-1214.md` |
| wave-6 | 13 | -0.128 (34/78) | +0.455 (asc) | +0.077 (42/78) | unassigned | `studies/git49-verdict-wave6-ordering-1214.md` |
| wave-7 | 15 | +0.058 | +0.165 (asc) | +0.058 | unassigned | `studies/git23-verdict-wave7-ordering-1214.md` |
| wave-12 | 7 | not measurable in-clone | - | - | post-window | `studies/git35-verdict-wave12-ordering-1214.md` |
| wave-17 (this) | 2 | +1.000 (1 pair, point) | +1.000 (desc, point) | +1.000 (point) | unassigned | this study |

Filed tau flips sign across every batch large enough to read and is a point +1.000 at n=2; seat stays null wherever pairs exist (+0.055 / +0.077 / +0.058). No portable key survives the day at any size, and the smallest trains - 31.25% of the day's flips - cannot carry a tau at all.

## Findings

1. **The wave-17 train is unorderable, and every clock knows it except the brief's listing.** All three in-clone keys (filed, age-desc, seat) rank git43 first at +1.000 while the relayed listing names git18 first; the 3 s pairing width against a 1 s span makes both readings consistent with the same 2 s hub window (2026-12-14). The listing is therefore not a flip order, and the reversal is not a contradiction - it is the bound made visible.
2. **At n=2 a verdict-ordering claim is structurally impossible, not just underpowered.** One pair supports tau +1.000 and -1.000 at once depending on which key is named; 15/48 of the day's flips (31.25%) sit at n<=2 (9 with no pair, 6 with one). The same-day trains large enough to read all land in the null band or flip sign (filed -0.209/+0.667/-0.128/+0.058, seat +0.055/+0.077/+0.058).
3. **The train's 1836 s filed spread is the day's clearest queue-order witness at small n.** git43's row filed 30m36s before git18's and carried 1.45x the proxy age, yet the two commits land 1 s apart - age and filing moved nothing at the gate, consistent with the in-repo queue code, which appends and pops from the front with no sort (`superleader/landing_queue.py` enqueue :371, dequeue `pop(0)` :480, read 2026-12-14): stored order, not age order.
4. **True READY age and builder tips are NIC 0/2 and 0/2.** Per-row note seconds are dropped by `notes_of` (`burst/supervisor.py:102-106`); no branch-tip object names either row (`git log --all --grep`, `git branch`, measured 2026-12-14). The two clocks the predecessors rule out are unavailable, not measured-null - the verdict question stays open to the judge-time stamp described in rule 1 below.
5. **The wave-17 flip's real payload is substitution, not ordering.** Both rows were study rows (this seat's predecessor verdict-wave10 and git18's seat-claim-age-distribution-wave12), both proofs PASS, and both seats zeroed at the probe (claimed16 / todo35 / blocked13; scoped landed >=1757, tier B). The 1 s train cost the fleet two seat-seconds; the substantive fact is that flips this small are routine (12.8% of multi-row trains have span <= 3 s) and must be reported at train level.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report an n<=2 flip as an unassignable queue slot at train level, never as a verdict on either seat. Every batch line prints `n, commit span, hub window, pairing width, filed gap, READY-age readable x/n` and flags `hub order: unassigned` whenever pairing width > commit span; a relayed listing order is printed as tier B, never as flip order.** | Wave-17: n=2, span 1 s, hub window 2 s, offsets [141 s, 144 s], pairing width 3 s > 1 s span; filed asc / age desc / seat asc all +1.000 while the listing reads -1.000 (2026-12-14). Same shape as wave-5 (41 s vs 13 s) and wave-7 (34 s window vs 47 s span). |
| 2 | **Publish the flip-size census beside every per-batch claim, and set a readability floor: no intra-batch ordering claim at n<=2 (1 pair swings tau between +1.000 and -1.000); report those flips as size/spans only.** | 2026-12-14 census at HEAD `f1e3b3ccd7f9`: 48 flip trains, 259 row commits, median size 4, n<=2 15/48 = 31.25%, multi-row median span 18 s, span <= 3 s 5/39 = 12.8%. |
| 3 | **Judge at flip level, not position level.** A whole flip late against its hub window is actionable (queue depth, lander lag); a row's slot inside a 1 s train is not. | Wave-17 offsets [141 s, 144 s] - a consistent commit->hub relay, zero slack inside; the two emptied seats were refilled by the wave-17 fill itself (this row, 2026-12-14T14:40:37Z filed, tier D). |
| 4 | **Keep the judge-time stamp as the only fix for the ordering question: per-row READY/LANDED seconds + pass id recorded where the note is published.** Until that lands, Clock A stays NIC and no ordering rule can be validated. | `notes_of` drops the event `at` (`burst/supervisor.py:102-106`, read 2026-12-14); builder tips NIC 2/2 for wave-17 (only the squash names each row, measured 2026-12-14). |
| 5 (REJECTED) | **Predict or enforce oldest-READY-first / youngest-first / filed-first / seat-drain / listing-order inside a flip.** | Every candidate key reads a point +1.000 (or -1.000 for the listing) on wave-17's single pair; the day's readable trains read null or sign-flipping (filed -0.209 at n=14, +0.667 at n=4, -0.128 at n=13, +0.058 at n=15; seat +0.055/+0.077/+0.058). A 1-pair reading is never a rule; in-repo queue is stored-order, no sort (`superleader/landing_queue.py` :371, :480). |

Winner: rule 1. It is the only reading consistent with every measured key on all five same-day batches and with the in-repo queue code - and it is the only one that also covers the 31.25% of the day's flips that are too small to order at all. Rules 2-4 cost one reporting line each; rule 5 is rejected on the deciding numbers above.

Measurable check for the winner (DONE WHEN for its follow-up): at the next flip freeze, the lander/retro output prints per batch `n, commit span, hub window, pairing width, filed gap, READY-age readable x/n`, flags `hub order: unassigned` when pairing width > commit span, prints the day's flip census (count, median size, share n<=2, median span), and a recomputation from git at that HEAD reproduces the committer table exactly (as the 2-row table reproduces here at `f1e3b3ccd7f9`, 2026-12-14).

## Limits / unscanned scope

- **True READY->LANDED per row is NIC for this batch.** Per-row READY/FIX/LANDED note seconds are not in this clone (no board export; `burst/supervisor.py:102-106` drops the event `at`, measured 2026-12-14), so Clock A order and true READY-age order are untested here. Filed (tier D) and proxy age (Clock P, construction-confounded: age embeds the commit time itself) are the only clocks measured.
- **Hub LANDED order is unassigned.** Only the aggregate window 14:30:27-29Z (tier B, this row's brief) plus the [141 s, 144 s] offset bound (tier M computation, 2026-12-14). Committer order is a proxy for judge order; a READY judged but held leaves no in-clone trace. The brief's listing order (git18, git43) is emitted as tier B and cannot be confirmed as flip order - the wave-5 predecessor's listing matched committer order exactly, so listing order is not a clock across instances either.
- **Builder-tip clock is 0/2.** No branch-tip object naming either wave-17 row exists in this clone at HEAD `f1e3b3ccd7f9` (each row is named by exactly one object, its own squash; `git branch` carries only in-flight `burst/*` branches, measured 2026-12-14). Whether tips were never pushed under row-naming subjects or were garbage-collected is unscanned.
- **The census counts git-clock trains, not hub flip batches.** Clustering row-commits at a gap break >= 60 s splits a hub batch that internal-silences (e.g. wave-6's three sub-batches split by 815 s / 852 s silences, `studies/git49-verdict-wave6-ordering-1214.md`, 2026-12-14) into several trains, so 48 is an upper count of hub flips; conversely two hub flips < 60 s apart would merge. Hub windows for the other 47 trains are NIC in-clone (only wave-17's is relayed at second resolution), so the pairing-width check is computed only for wave-17.
- **n=2 is one train on one day (2026-12-14).** The single pair can carry no tau headline; the claim is the joint null across the day's readable trains plus the readability floor at n<=2, never the +1.000 readings alone.
- **Filed decode is tier D.** Ages inherit any row-id decode error; the cohort split (two dispatch fills, one row each) is corroborated by the fill ids in the landing subjects themselves (fill1-cycle400, fill7-cycle403, measured 2026-12-14), but per-row decode is not independently hub-verified in-clone.
- **Sibling rows cited, not duplicated.** The wave-17 trigger batch's two landed rows are this seat's predecessor `t_261214125010c69613` (`c7736a58b9e0`, verdict-wave10-ordering, 2026-12-14T14:28:05Z commit) and git18's `t_2612141320466356cb` (`df36bffd1a81`, seat-claim-age-distribution-wave12, 14:28:06Z); their claim-age and ordering legs are their own rows' evidence and are not re-measured here beyond the table above. The wave10 study's hub instants (READY/done columns) are not reproducible from this clone (its stated filed times do not match its row-id decodes, measured 2026-12-14), so this study relies on measured git only. The in-flight wave-17 sibling `git18 seat-claim-age-distribution-wave17` answers a different question (seat claim age) and is neither duplicated nor relied on.
- **Wave-17 label derivation.** This row's brief is the wave-17 fill (fill2-cycle411), the replacement for the two seats emptied by the 14:30:27-29Z flip; the wave-17 batch is therefore read here as that flip's 2-row train (tier B, rows named in the brief). If the hub later relays other flips under the wave-17 label, they are a later study's input, not this one's.
- **External lander unscanned.** The burst_lander implementation is not in this repo (searched 2026-12-14, following git2); queue citations describe the in-repo pass only. Whether the external lander re-orders a 2-row flip by a key this clone cannot see is unscanned.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill2 cycle411, allocation git43 verdict-wave17-ordering): 2 rows landed `git` at 2026-12-14T14:30:27-29Z (git18 `t_2612141320466356cb`, git43 `t_261214125010c69613`; proofs PASS); probe claimed16 / todo35 / blocked13, scoped landed >=1757, 2 new since 14:30:22Z; cite-don't-duplicate list | 2026-12-14 | tool (row brief) | Batch definition, hub window, probe |
| S2 | `git log --first-parent` recomputed this run at HEAD `f1e3b3ccd7f9fc76eb3628edc39cbbec1d79ae4a` (committer 2026-12-14T16:58:34Z): 259 row commits, 48 flip trains (gap >= 60 s), 9 n=1 / 6 n=2 / median size 4 / 39 multi-row (median span 18 s, min 1 s, max 210 s, 5 <= 3 s); wave-17 train 2 contiguous commits 14:28:05-06Z, isolated 889 s / 901 s to `3f4e5b6` / `b725b74` | 2026-12-14 | tool (git measurement) | All tier-M times, census, concordance inputs |
| S3 | `git log --all --grep=<row>` for the 2 row ids (1 object each = own squash; builder tips NIC 2/2) and `git branch` (only in-flight `burst/*` branches), measured 2026-12-14 | 2026-12-14 | tool (git measurement) | Builder-tip NIC |
| S4 | `tests/test_git2_batch_landed_order_1214.py` (git2 batch-landed-order, 2026-12-14; 08:47Z train n=14: filed -0.209 (36/91) :180, age-desc -0.511 :182, seat +0.055 (48/91) :184, cohort filed -0.091, asserts :387-391) | 2026-12-14 | method | Cross-batch comparator, tau formula, hub-bound method |
| S5 | `studies/git49-verdict-wave5-ordering-1214.md` (2026-12-14; wave-5 train n=4, filed +0.667, age-desc +0.667, pairing width 41 s vs 13 s train; brief listing matched committer order there) | 2026-12-14 | method | Same-day comparator, bound shape, listing-order evidence |
| S6 | `studies/git49-verdict-wave6-ordering-1214.md` (2026-12-14; wave-6 sweep n=13, filed -0.128 (34/78) :63, age-asc +0.455 :65, seat +0.077 (42/78) :66; hub window 10:46-11:15Z; 815/852 s silences) | 2026-12-14 | method | Same-day comparator, sign-flip evidence, census-threshold caution |
| S7 | `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14; wave-7 batch n=15, two-lane interleave, filed +0.058, seat +0.058, hub window 34 s vs 47 s span, hub order unassigned) | 2026-12-14 | method | Largest same-day train, bound shape, form |
| S8 | `burst/supervisor.py` (`notes_of` drops the event `at`, :102-106), read 2026-12-14 | 2026-12-14 | tool | Why true READY/LANDED seconds are NIC |
| S9 | `superleader/landing_queue.py` (enqueue appends :371, dequeue `pop(0)` :480, no sort in module), read 2026-12-14 | 2026-12-14 | tool | Stored-order mechanism behind rule 1 |
| S10 | `superleader/ready_note.py` (READY/LANDED/FIX kinds :96-102, READY format :49-65), read 2026-12-14 | 2026-12-14 | tool | Verdict vocabulary |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness gate; `tools/test_study_door.py` absent, `ls` this run), read 2026-12-14 | 2026-12-14 | tool | Dated-source discipline, form note |

Dated tally: S1-S11 = 11 dated sources, all 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git43-verdict-wave17-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-verdict-wave17-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git43-verdict-wave17-ordering-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git43-verdict-wave17-ordering-1214.md`; the harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

## FILES

studies/git43-verdict-wave17-ordering-1214.md (new, this file only)

---

*Study conducted 2026-12-14, reference date 2026-12-14.*