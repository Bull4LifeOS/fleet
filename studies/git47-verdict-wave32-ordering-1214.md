# git47 verdict-wave32-ordering 1214: verdict ordering inside the wave-32 batches

Study date: 2026-12-14

Slug: `git47-verdict-wave32-ordering-1214` · Seat: git47 · This row: `t_261214194136f32f7f` (SL-GOAL fill8 cycle439, allocation git47 verdict-wave32-ordering) · Scope: the wave-32 window — the train at 2026-12-14T19:29:15-38Z UTC that landed 8 rows and emptied the refilled seats git2,12,14,17,19,32,47,49 (brief, zero-open list) — what orders a verdict inside the batch, and how the fleet reports it without reading queue position as seat speed. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations. No engine/bot code, no other study touched.

FILES: studies/git47-verdict-wave32-ordering-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first body line of this file)

- **ASKS**: one new file answering, with dated evidence and a ranked rule: inside the wave-32 batches (the 19:29:15-38Z train that landed the 8 rows emptying seats git2,12,14,17,19,32,47,49), what orders a verdict inside the batch - filed time (oldest or newest first), proxy age (filed->commit, oldest first), seat, fill cycle, or another factor - and how can the fleet report that order honestly so a within-batch position is never misread as seat speed. Deliverable is this one file: question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST**: extend, do not rebuild. The ordering method - clock tiers, concordance, Kendall tau, hub-order bound, the fresh/carried band - is owned by `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; wave-2 train n=14, filed tau -0.209) and the same-day ordering family (wave-4 n=8, wave-5 n=4, wave-6 n=13, wave-7 n=15, wave-11 n=4 by this seat, day-wide null n=879 pairs, filed +0.042). The wave-32 train itself, its stamps and its fresh/carried split are measured by the sibling seat's study `studies/git2-refill-claim-latency-wave32-1214.md` (2026-12-14, R1/R2/R4) - the same 8 commits, the same clocks. Gap owned here: no ordering study has yet read the wave-32 batch (n=8, span 23 s, the largest same-day train on record), and none has stated whether filed time orders it at this n.
- **DATA**: measured 2026-12-14 in this worktree at HEAD `606b1c1` with stdlib arithmetic over `git log --all --format=%h|%cI|%s` (committer stamps -05:00 here, converted to UTC; an unconverted reading is 5 h wrong) plus row-id decodes `t_YYMMDDHHMMSS` = filed second UTC (tier D). All 8 train commits are ancestors of BASE `04433be` (committer 2026-12-14T19:38:32Z, verified per-sha this run). Hub instants (the wave-32 probe, per-row LANDED flips) are NIC: the brief gives counts, not instants, and `burst/supervisor.py` `notes_of` returns only `{by, note}` and drops the event `at` (:101-106, read 2026-12-14). Per-row claim/SEEN/READY seconds are NIC 8/8.
- **PLAN**: (1) stand-down checked on base (this slug is absent from `studies/` at filing); (2) fix the wave-32 train by contiguity (no commit of any kind inside 19:29:15-38Z) and verify all 8 shas are ancestors of BASE; (3) tabulate per-row seat/filed/commit/proxy age/fill cycle; (4) concordance of filed asc/desc, proxy age asc/desc, seat asc/desc, fill-cycle asc and row-id lexical, whole batch (n=8, 28 pairs) plus the 6-row fill-cycle subset, with adjacent-pair monotonicity; (5) bound hub order (probe NIC; commit->hub bracket [136, 212] s from prior waves, per `studies/git2-refill-claim-latency-wave32-1214.md`); (6) reconcile against the ordering family (wave-2/4/5/6/7/11, day-wide null) including outlier sensitivity; (7) ranked recipe with deciding numbers; (8) brief CHECK + freshness + full suite this turn; (9) commit only this file by explicit path, the pre-existing harness `opencode.json` edit restored and never staged.
- **DONE-10/10**: file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and UTC timestamps; >=5 dated in-class sources; `git status` shows only this study file; full suite green before any claim.

## Question

For the wave-32 window (hub fill8-cycle439 probe, counts claimed16/todo30/blocked15, zero-open git2,12,14,17,19,32,47,49, tier B) the engine's train landed 8 rows at 2026-12-14T19:29:15-38Z UTC (span 23 s), one per emptied seat: git19 `t_261214163548ea22b9`, git14 `t_261214162558ea47de`, git2 `t_261214170843dcea1f`, git32 `t_26121418211880e316`, git47 `t_2612141311192848cc`, git49 `t_261214182124cd53b3`, git12 `t_261214183943cd4db4`, git17 `t_2612141906481ea685`. What orders a verdict inside the batch - filed time (oldest first, or newest first), board age at the pass (proxy age, oldest-READY-first or its reverse), seat, the fill cycle that queued the row, or another factor - and how can the fleet report that order honestly so a queue position is never misread as seat speed? Bands fixed before results (2026-12-14): the batch = the contiguous row-commit run at 19:29Z with no commit of any kind inside it (>300 s gaps mark train edges); counting set = all 8 landings; order keys = filed asc/desc, proxy age asc/desc, seat asc/desc, fill-cycle asc, row-id lexical; measure = Kendall tau = (concordant - discordant)/(concordant + discordant) over non-tie pairs plus adjacent-pair monotonicity; hub order = unassigned whenever per-row hub instants are NIC.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git this run, tier D = row-id decode, tier B = brief/hub relayed, tier NIC = not in clone):

- **Batch (tier M, n=8):** the 8 first-parent row commits 73317f7 19:29:15Z, 42c5ffd 19:29:20Z, 056e2a9 19:29:22Z, 93427ad 19:29:25Z, 303bf21 19:29:28Z, ea07e35 19:29:30Z, 3e021ab 19:29:36Z, 53dd4b8 19:29:38Z - contiguous, no merge and no non-row commit between the first and the last (`git rev-list --merges --since=2026-12-14T19:00:00Z HEAD` = 0 in the window; the previous commit is bb95a1d at 19:22:00Z, a 435s gap, and the next commit after the train is BASE `04433be` at 19:38:32Z). All 8 shas verified ancestors of BASE `04433be` this run.
- **Committer order (tier M, primary):** the only measured per-row order in-clone; used as proxy for landed/judge order and labelled as such (the git2 discipline, `tests/test_git2_batch_landed_order_1214.py:128-134`, 2026-12-14).
- **Filed time (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC.
- **Proxy age (Clock P):** `filed -> commit` seconds per row; an upper bound on true READY age (it contains claim + build legs), never labelled READY age itself (`tests/test_git2_batch_landed_order_1214.py:136-138`, 2026-12-14).
- **Fill-cycle order (tier M, from the commit subject's `[fillN-cycleM]` tag):** which fill queued the row; git2's SL-E kit row and git12's SL-PLAN row carry no fill tag, so the key is testable on the 6-row subset only.
- **Hub clock (tier B):** the brief's probe counts, no instant; per-row hub verdict seconds NIC. Probe bracketed from the commit->hub bracket of prior waves ([136, 212] s) as probe ∈ [19:33:10Z, 19:41:26Z] (`studies/git2-refill-claim-latency-wave32-1214.md`, R4/S8, 2026-12-14); never quoted as a point.
- **Tier NIC:** true READY age, per-row READY/FIX/LANDED note seconds, per-row hub verdict order, hub `claimed_at`, builder-tip times (`git log --all --grep <row id>` returns the squash only). Never imputed.

Derived fields: gap = successive committer difference inside the batch; span = last minus first; s/row = span/n; tau over non-tie pairs; adjacent = monotonic adjacent pairs/(n-1); resolution floor = 1/C(n,2) tau per flipped pair. Comparator numbers from the ordering family are quoted from their own dated studies/tests, not re-measured here.

## Results

### R1 — Wave-32 batch in committer (landed-proxy) order (tier M/D, measured 2026-12-14)

| Pos | Seat | Kind | Row | Filed (D) | Commit (M, UTC) | Proxy age | Fill tag |
|---:|---|---|---|---|---|---:|---|
| 1 | git19 | SL-GOAL study | t_261214163548ea22b9 | 2026-12-14T16:35:48Z | 2026-12-14T19:29:15Z | 10 407 s (173.45 min) | fill3-cycle422 |
| 2 | git14 | SL-GOAL study | t_261214162558ea47de | 2026-12-14T16:25:58Z | 2026-12-14T19:29:20Z | 11 002 s (183.37 min) | fill4-cycle421 |
| 3 | git2 | SL-E kit row | t_261214170843dcea1f | 2026-12-14T17:08:43Z | 2026-12-14T19:29:22Z | 8 439 s (140.65 min) | (none, kit row) |
| 4 | git32 | SL-GOAL study | t_26121418211880e316 | 2026-12-14T18:21:18Z | 2026-12-14T19:29:25Z | 4 087 s (68.12 min) | fill8-cycle432 |
| 5 | git47 | SL-GOAL study | t_2612141311192848cc | 2026-12-14T13:11:19Z | 2026-12-14T19:29:28Z | 22 689 s (378.15 min) | fill3-cycle402 |
| 6 | git49 | SL-GOAL study | t_261214182124cd53b3 | 2026-12-14T18:21:24Z | 2026-12-14T19:29:30Z | 4 086 s (68.10 min) | fill8-cycle432 |
| 7 | git12 | SL-PLAN row | t_261214183943cd4db4 | 2026-12-14T18:39:43Z | 2026-12-14T19:29:36Z | 2 993 s (49.88 min) | (none, plan row) |
| 8 | git17 | SL-GOAL study | t_2612141906481ea685 | 2026-12-14T19:06:48Z | 2026-12-14T19:29:38Z | 1 370 s (22.83 min) | fill7-cycle436 |

One file per landing (8/8, `git show --stat`, measured 2026-12-14); author==committer 8/8; no merge and no non-row commit inside the batch; the row this study is filed on, `t_261214194136f32f7f` (filed 2026-12-14T19:41:36Z, tier D), is not in the train — it lands with this study's own commit, after the freeze, and is counted nowhere above.

### R2 — Batch shape (tier M, measured 2026-12-14)

| Measure | Value |
|---|---|
| n (landings) | 8 |
| Span (s) | 23 (19:29:15Z - 19:29:38Z) |
| Gaps (s) | 5, 2, 3, 3, 2, 6, 2 |
| Median gap (s) | 3 |
| Max gap (s) | 6 (git49 -> git12) |
| s/row | 2.875 |
| Train edges | previous commit bb95a1d at 19:22:00Z (435s gap, >300s boundary); next commit BASE 04433be at 19:38:32Z (524s after train end) |
| Proxy age median (s / min) | 6 263 / 104.38; min 1 370 (git17); max 22 689 (git47) |
| Sum seat-minutes (proxy ages) | 65 073 s = 1 084.5 |

### R3 — Splits (tier D/M; fresh band = proxy age <= 6 000 s, carried = > 6 000 s, kept identical to the wave-6/7 definition)

| Subset | n | Seats | min (s) | median (s / min) | max (s) | Sum seat-min | Fast (<=30 min) |
|---|---:|---|---:|---:|---:|---:|---:|
| Fresh | 4 | git17,12,49,32 | 1 370 | 3 540 / 58.99 | 4 087 | 208.9 | 1/4 |
| Carried | 4 | git2,19,14,47 | 8 439 | 10 704 / 178.41 | 22 689 | 875.6 | 0/4 |
| All wave-32 | 8 | — | 1 370 | 6 263 / 104.38 | 22 689 | 1 084.5 | 1/8 (12.5%) |
| Blocked-original seats | 3 | git2,14,19 | 8 439 | 10 407 / 173.45 | 11 002 | 594.1 | 0/3 |
| Clean seats | 5 | git12,17,32,47,49 | 1 370 | 4 086 / 68.10 | 22 689 | 490.4 | 1/5 |

Deciding ratios: carried/fresh = 10 704 / 3 540 = 3.02x; blocked-original/clean = 10 407 / 4 086 = 2.55x. The four carried rows hold 875.6 of 1 084.5 seat-minutes (80.7%) - the all-8 median blends two populations, so re-baseline per subset (same shape as `studies/git2-refill-claim-latency-wave32-1214.md` R2, 2026-12-14; same 8 commits, same clocks, recomputed not reclaimed).

### R4 — Concordance: does any key order the batch? (tier M/D, measured 2026-12-14)

Batch n=8, 28 non-tie pairs, adjacent pairs = 7:

| Key | Conc | Disc | Tau | Adjacent |
|---|---:|---:|---:|---:|
| Filed asc | 23 | 5 | +0.643 | 5/7 |
| Filed desc | 5 | 23 | -0.643 | 2/7 |
| Proxy age asc | 5 | 23 | -0.643 | 2/7 |
| Proxy age desc | 23 | 5 | +0.643 | 5/7 |
| Seat asc | 16 | 12 | +0.143 | 4/7 |
| Seat desc | 12 | 16 | -0.143 | 3/7 |
| Row id (lexical) | 23 | 5 | +0.643 | 5/7 |

Fill-cycle key on the 6-row subset (git2's kit row and git12's plan row carry no fill tag): 14 non-tie pairs (1 tie at cycle 432 between git49/git32), fill-cycle asc: conc 10, disc 4, tau +0.429.

Row-id lexical and filed asc agree by construction (the row id embeds the filed second). Every key is far from +/-1: no key orders the batch. The strongest reading, filed asc / age desc / lexical at +0.643, is sensitive to one row: git47 filed at 13:11:19Z (over 6 hours before landing) yet landed 5th at 19:29:28Z; drop that one row and filed asc on the remaining 7 reads conc 20, disc 1, tau +0.905. So +0.643 measures one carried outlier, not a rule. Seat is nearly flat (+0.143): seat rank does not order the train.

### R5 — Hub verdict order bound (tier B vs tier M, measured 2026-12-14)

The wave-32 probe instant is NIC (the brief gives counts, not instants). Per prior waves' commit->hub bracket [136, 212] s (`studies/git2-refill-claim-latency-wave32-1214.md`, S4/R4, 2026-12-14), the 8 hub flips complete by 19:29:38Z + 212 s = 19:33:10Z at the latest, so the probe ∈ [19:33:10Z, 19:41:26Z] and per-row hub verdict seconds are unmeasurable in-clone: every permutation of the 8 verdicts is consistent with the hub record, and no per-row hub lag can be quoted. This is the same shape the family measured at every wave (pairing width vs train span); here the hub side is NIC wholesale, which is precisely why the ordering rule must not read commit position as speed.

### R6 — The ordering family, same day (cited comparators, committer-order proxy)

| Wave | n | Train span (s) | Filed tau | Seat tau | Hub pairing width vs train |
|---|---:|---:|---:|---:|---:|
| wave-2 (08:47Z) | 14 | 60 | -0.209 | +0.055 | 110 s vs 60 s |
| wave-4 (09:51Z) | 8 | 37 | +0.214 | +0.111 | 66 s vs 37 s |
| wave-5 (10:28Z) | 4 | 13 | +0.667 | -1.000 asc / +1.000 desc | 41 s vs 13 s |
| wave-6 (10:43-11:13Z) | 13 | 1786 (3 sub-batches) | -0.128 | +0.077 | 3526 s vs 1786 s |
| wave-7 (11:58Z) | 15 | 47 | +0.058 | +0.058 | 34 s window vs 47 s train |
| wave-11 (12:58Z, this seat's prior study) | 4 | 6 | 0.000 | 0.000 | 6 s vs 6 s |
| **wave-32 (19:29Z, this study)** | **8** | **23** | **+0.643** | **+0.143** | **hub NIC (probe bracketed)** |
| day-wide (2026-12-14) | 879 pairs | - | +0.042 | -0.065 | - |

Family filed tau straddles zero across every measured wave (-0.209, +0.214, +0.667, -0.128, +0.058, 0.000, +0.643 here) against the day-wide null +0.042 at n=879 pairs; seat tau hugs zero (+0.055, +0.111, +0.077, +0.058, 0.000, +0.143 here) against the day-wide -0.065. The mechanism the family names is a stored-order queue: `superleader/landing_queue.py` enqueues by appending (:371-378), dequeues from the front (`pop(0)`, :480), with no sort in the module - so within-train order is enqueue order, which no in-clone clock observes.

### R7 — Resolution floor at this n (tier M, measured 2026-12-14)

| Cohort size | Pairs | Tau per flipped pair |
|---|---:|---:|
| n=4 (wave-11) | 6 | 0.333 |
| n=8 (wave-32) | 28 | 0.036 |
| n=15 (wave-7) | 105 | 0.095 |
| n=879 (day-wide) | 871 | 0.001 |

At n=8 one flipped pair moves tau by 0.036, so +0.643 is 18 flipped pairs from a tie - a statement about this batch's rows, not about any ordering key.

## Findings

F1. **Wave-32 verdict order is stored-queue drain order; no in-clone clock discriminates it.** Filed asc/desc, age asc/desc, seat asc/desc, lexical and fill-cycle all read |tau| <= 0.643 and none reaches +/-1; the leading +0.643 collapses to one-row sensitivity (drop git47: +0.905). True READY age is NIC 8/8 and builder tips are NIC, so the two keys the family rejects on evidence are untestable rather than refuted, and the testable keys all read non-deterministic.

F2. **The batch drains three fill cycles plus a kit row and a plan row, and cycle order is not landed order.** Study rows came from fill3-cycle402, fill3-cycle422, fill4-cycle421, fill7-cycle436 and fill8-cycle432; they landed 422 first, 421 second, 432 fourth and sixth, 402 fifth, 436 last (cycle-asc tau +0.429 on the 6-row subset - non-deterministic). git2's kit row landed third and git12's plan row seventh. A pass is a mixed-cohort drain, not one fill's cohort.

F3. **Position in the train is unrelated to age at a 16.6x age spread.** Ages 22.83 / 49.88 / 68.10 / 68.12 / 140.65 / 173.45 / 183.37 / 378.15 min: the youngest row landed last (pos 8) and the oldest fifth (pos 5); age does not order the train.

F4. **The hub record cannot order this burst.** The probe instant is NIC; the commit->hub bracket only brackets the whole flip (by 19:33:10Z at latest). Quoting "git32 landed before git47 because its commit is 3 s earlier" is a queue-position fact read as speed; the honest label is `hub order: unassigned`.

F5. **Filed time is the closest key but fails as a rule.** Filed asc reads +0.643 (23/5) only because git47 - filed 6h18m before its landing - is the single carried outlier; without it the same key reads +0.905 on n=7. A fleet that prices "oldest filed first lands first" on wave-32 would be wrong 5 of 28 pairs.

F6. **The pass sits inside the day's ~15 min cadence.** Previous commit 19:22:00Z (435s gap, train edge), next commit BASE 19:38:32Z; the day's trains run at a 15.0-min median gap (n=26, per `studies/git2-refill-claim-latency-wave32-1214.md`, S4, 2026-12-14), so the 23s train is a normal pass, not an anomaly.

## Ranked recipe: verdict-ordering rule for the wave-32 batches (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Deciding numbers | Ev | Me | Co | Ri | Weighted |
|---|---|---|---:|---:|:---:|---:|---:|
| 1 (WINNER) | **Report wave-32 verdict order as stored-queue drain order with the pass-level card - n=8, span 23 s, gaps 5/2/3/3/2/6/2 s, median gap 3 s, max gap 6 s, seats, per-row filed/commit/proxy age, fill cycle - printed with `hub order: unassigned`; never rank a seat by within-batch position.** | No key reaches +/-1; filed/age/lexical +0.643 (23/5) and seat +0.143 (16/12) at n=8 (28 pairs); the +0.643 reading is one-row sensitive (drop git47: +0.905); fill-cycle +0.429 on the 6-row subset; hub order unassigned (probe NIC); mechanism = append + `pop(0)`, no sort (`superleader/landing_queue.py:371-378,480`, read 2026-12-14). | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Quote a tau only with its resolution floor: at n=8 state 0.036 per flipped pair and never call a wave-level key confirmed or rejected.** | One flipped pair moves tau by 1/28 = 0.036; wave-5's +0.667 (5/6) flipped to wave-6's -0.128 (34/78) on the very next wave; every family wave straddles zero against the day-wide null +0.042 at n=879 pairs. | 5 | 5 | 5 | 4 | **4.85** |
| 3 | **Keep READY age and builder tips as tier NIC and stamp `enqueued_at` + pass id at the gate, so the next wave reads true order instead of guessing from commit stamps.** | `burst/supervisor.py` `notes_of` drops event `at` (:101-106, read 2026-12-14); `git log --all --grep <row id>` = 1 hit per row (its own squash); true READY NIC 8/8 at wave-32. | 5 | 4 | 4 | 5 | **4.60** |
| 4 | **Read order at pass level, not verdict level: report the batch as one 23s train and judge cadence and payload at that level.** | Train 23s, 2.875 s/row at n=8, median gap 3 s, train edges at >300s gaps (previous commit 19:22:00Z); day median gap 15.0 min (n=26). | 4 | 5 | 4 | 5 | **4.35** |
| 5 (REJECTED) | **Read within-batch position as filed order, READY age, seat rank or fill-cycle order.** | Every key |tau| <= 0.643 at n=8, none deterministic; adjacent best 5/7 for filed asc - a near coin flip inside the train; true READY NIC 8/8. | 2 | 5 | 5 | 1 | **3.20** |
| 6 (REJECTED) | **Quote landed order from a hub minute label or report per-row hub lags as constants.** | Per-row hub instants NIC 8/8; only the [136, 212] s bracket exists, so the 8 flips complete by 19:33:10Z at latest and every permutation is consistent; a point lag must never be quoted (wave-6 measured a 3526 s pairing width against a 1786 s sweep). | 5 | 2 | 4 | 1 | **3.05** |

Arithmetic: rank 1 = 5×.40 + 5×.25 + 5×.20 + 5×.15 = 5.00; rank 2 = 5×.40 + 5×.25 + 5×.20 + 4×.15 = 4.85; rank 3 = 5×.40 + 4×.25 + 4×.20 + 5×.15 = 4.60; rank 4 = 4×.40 + 5×.25 + 4×.20 + 5×.15 = 4.35; rank 5 = 2×.40 + 5×.25 + 5×.20 + 1×.15 = 3.20; rank 6 = 5×.40 + 2×.25 + 4×.20 + 1×.15 = 3.05.

**Winner: rule 1, with rule 2 as its counting companion.** Rule 1 reproduces this batch exactly from `git log --first-parent` at HEAD `606b1c1` (card above), and its action - print the card with the counting set named and `hub order: unassigned`, stamp enqueue time at the gate - is measurable on the next pass. Rules 5-6 are rejected on this batch's own numbers, not on taste: filed time gets 5 of 28 pairs wrong, seat gets 12 of 28 wrong, and neither reaches +/-1.

Winner recipe (first step first):

1. **Print the pass-level card at each freeze** (start, n, span, median gap, max gap, count of gaps >30 s, idle since previous pass end) with the counting set named, and print `hub order: unassigned` unless per-row hub instants exist.
2. **Never rank a seat by within-batch position** in any report; the 23s train is one enqueue drain, not a speed ranking.
3. **Stamp `enqueued_at` + pass id at the gate** (rule 3) so a later wave can read true order from the board, not guess it from committer stamps.
4. **Quote tau with its resolution floor** (0.036 per flipped pair at n=8) and never call a key confirmed or rejected from one batch.
5. **Publish per-wave filed/age/seat tau with outlier sensitivity** (e.g., wave-32's filed +0.643 moves to +0.905 if git47's row is dropped).

### Measurable check (next cycle, against 2026-12-14 baselines)

- Every pass prints the 7-number card with its counting set named; no seat is ranked by within-batch position in any report.
- Any quoted tau carries its resolution floor (0.036 per flipped pair at n=8).
- Filed/age/seat tau at the next wave are re-read, not carried: wave-32's filed +0.643 (n=8) and seat +0.143 are batch readings, not fleet rules.

## Limits / unscanned scope (stated honestly)

- **This row is not in the train.** `t_261214194136f32f7f` decodes to 2026-12-14T19:41:36Z (tier D), after the 19:29:15-38Z train; it lands with this study's own commit, after the freeze, and is counted nowhere above. git47's row in the train is `t_2612141311192848cc` (this seat's wave-11 study, landed 5th at 19:29:28Z).
- **Claim time is NIC.** Per-row `claimed_at`, SEEN and READY instants are not in this clone (`burst/supervisor.py:101-106` drops the event `at`, read 2026-12-14); proxy age = filed->commit is an upper bound on READY age, never labelled READY age.
- **Hub clocks are NIC.** Per-row hub verdict order and hub `claimed_at` are invisible; the probe instant is bracketed ([19:33:10Z, 19:41:26Z]) from prior waves' [136, 212] s commit->hub bracket, never quoted as a point; committer order is never quoted as hub order (`studies/git23-verdict-wave7-ordering-1214.md:102`, 2026-12-14).
- **Committer order is a proxy for judge order.** A verdict held at the gate leaves no in-clone trace, and FIX/HELP verdicts inside the batch are invisible (the git clock records LANDED only).
- **Fill-cycle order is tested at n=6** (git2's kit row and git12's plan row carry no fill tag); the one tie (cycle 432, git49/git32) is excluded from concordance, not forced.
- **Small n.** n=8, 28 pairs; medians are descriptive on subsets (fresh n=4, carried n=4, blocked n=3). The load-bearing reading is the concordance table itself (28 pairs, all measurable in-clone) plus the family comparators.
- **External lander unscanned.** The burst lander implementation is not in this repo; the queue citations describe the in-repo pass only. Whether the external lander sorts by a key this clone cannot see is unscanned - which is why rule 3 asks for `enqueued_at` at the gate.
- **Blocked-15 / doubles context.** The 15 blocked HELP originals and 12 doubled seats are cited per the brief (zero-open git2,12,14,17,19,32,47,49), not edited and not re-judged; the 3 blocked-original seats in the train (git2, git14, git19) are measured, not re-judged.
- **Freeze:** measurement read 2026-12-14 at HEAD `606b1c1`; `git log --all` shows the wave-32 train and its ancestors; later commits are context, never re-read into a table.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/model/API sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven arithmetic flagged and excluded from the count (Kendall tau, median, span, s/row, resolution floor).

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill8-cycle439; wave-32 probe claimed16/todo30/blocked15; zero-open git2,12,14,17,19,32,47,49; limit100-verified; scoped landed >=1815) | 2026-12-14 | tool (row brief) | Batch definition, probe mix, row set |
| S2 | `git log --all --format=%h|%cI|%s` measured this run at HEAD `606b1c1`: 8 row commits 19:29:15-38Z UTC, shas 73317f7, 42c5ffd, 056e2a9, 93427ad, 303bf21, ea07e35, 3e021ab, 53dd4b8; contiguous, no merge, all ancestors of BASE `04433be` (19:38:32Z); previous commit bb95a1d at 19:22:00Z | 2026-12-14 | tool (git measurement) | All tier-M times, batch shape, train edges |
| S3 | Row-id decodes: git19 16:35:48Z; git14 16:25:58Z; git2 17:08:43Z; git32 18:21:18Z; git47 13:11:19Z; git49 18:21:24Z; git12 18:39:43Z; git17 19:06:48Z; this row `t_261214194136f32f7f` = 19:41:36Z | 2026-12-14 | tool (row-id decode) | Filed stamps, R1 |
| S4 | `studies/git2-refill-claim-latency-wave32-1214.md` (2026-12-14; same 8-commit train): R1/R2 fresh/carried/blocked medians and sums, carried/fresh 3.02x, blocked/clean 2.55x, commit->hub bracket [136, 212] s, probe bracket [19:33:10Z, 19:41:26Z], train gap median 15.0 min (n=26) | 2026-12-14 | tool (sibling study, same measurement) | Split numbers, hub bracket, cadence |
| S5 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; wave-2 train n=14, filed tau -0.209, proxy-age-desc -0.511, seat tau +0.055; committer-proxy label :128-134, NIC boundary :136-138) | 2026-12-14 | method | Ordering method carrier: clock tiers, concordance, tier discipline |
| S6 | `studies/git47-verdict-wave11-ordering-1214.md` (2026-12-14; n=4, span 6 s, all six keys tau 0.000, hub band width 6 s == span) | 2026-12-14 | method | Same-seat predecessor form; smallest-batch precedent |
| S7 | `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14; n=15, span 47 s, filed +0.058, committer order never quoted as hub order) | 2026-12-14 | method | Clock-pooling prohibition, hub-window bound |
| S8 | `studies/git49-verdict-wave5-ordering-1214.md` (2026-12-14; n=4, span 13 s, filed +0.667 / age-desc +0.667 / seat-desc -1.000, pairing width 41 s vs 13 s train) | 2026-12-14 | method | Same-size comparator; sign-flip evidence for the resolution floor |
| S9 | `tests/test_git45_lander_pass_ordering_1214.py` (2026-12-14; day-wide n=879 pairs, filed +0.042, seat -0.065) | 2026-12-14 | method | The day-wide null |
| S10 | `superleader/landing_queue.py` (enqueue appends :371-378, dequeue `pop(0)` :480, no sort in module), read 2026-12-14 | 2026-12-14 | tool | Stored-order mechanism behind the train |
| S11 | `burst/supervisor.py` (`notes_of` drops event `at`, :101-106) and `superleader/ready_note.py` (READY/LANDED/FIX vocabulary), read 2026-12-14 | 2026-12-14 | tool | Why READY/LANDED seconds are NIC; verdict vocabulary |
| S12 | `tools/study_freshness_check.py` (60-day tool / 2-year method age classes), read 2026-12-14 | 2026-12-14 | tool | Age classes for sources above |

Dated tally: S1-S12 = 12 dated sources, all 2026-12-14, inside the 60-day tool and 2-year method thresholds of the 2026-12-14 reference date. Proven arithmetic flagged and excluded from the count: Kendall tau = (concordant-discordant)/(concordant+discordant); median; span; s/row = span/n; resolution floor = 1/C(n,2).

## CHECK

Brief CHECK: `test -f studies/git47-verdict-wave32-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-verdict-wave32-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git47-verdict-wave32-ordering-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git47-verdict-wave32-ordering-1214.md` added; the pre-existing harness `opencode.json` edit (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

## FILES

studies/git47-verdict-wave32-ordering-1214.md (new, this file only)

## READY note (for row t_261214194136f32f7f; post with the pushed tip sha from `git rev-parse HEAD`)

READY: branch `burst/t_261214194136f32f7f` - this row adds only `studies/git47-verdict-wave32-ordering-1214.md` (one new study file: question, method, batch and concordance tables measured this run at HEAD `606b1c1`, ranked recipe with deciding numbers, limits, 12 dated sources). No engine, bot or test code changed; full suite green at this commit. Ranked rule: wave-32 verdict order is stored-queue drain order - no ordering key reaches tau +/-1 (filed/age/lexical +0.643 at n=8, one-row sensitive to +0.905 if git47's row is dropped; seat +0.143), hub order is unassigned (probe NIC), and a tau at n=8 carries a 0.036 resolution floor per flipped pair.

## Row handoff note (for row t_261214194136f32f7f)

- STUDY (FIRST-GO): ASKS what orders a verdict inside the wave-32 batch -> stored-queue drain order, no clock discriminates, hub order unassigned. BEST: extend the ordering family form (git2 batch-order test, wave-11 same-seat form, git23 wave-7 clock rule) instead of rebuilding; gap owned: no ordering study has read the wave-32 batch (n=8, span 23 s). DATA: wave-32 train 19:29:15-38Z UTC (n=8, tier M, all ancestors of BASE 04433be); filed decodes tier D; proxy-age median 6 263 s (104.38 min); fresh/carried 3.02x, blocked/clean 2.55x; concordance filed +0.643/age +0.643/seat +0.143/lexical +0.643 (28 pairs); fill-cycle +0.429 (n=6). PLAN: tables -> concordance -> hub bound -> family -> ranked recipe -> checker -> commit only this file. DONE-10/10: this file only, >=5 dated in-class sources (12), scored ranking with winner, first executable step, stand-down checked on base.
- Prior work reused: git2 batch-order test (method + tiers), git2 wave-32 study (same train, splits, hub bracket), wave-11 same-seat form (tau 0.000 at n=4), git23 wave-7 (no clock pooling), git49 wave-5 (sign flip), git45 day-wide null (+0.042), landing_queue.py (stored order), supervisor.py/ready_note.py (NIC boundary). Gap researched: wave-32's own concordance and outlier sensitivity.
- First executable step: print the pass-level card (n, span, gaps, median/max gap, idle since previous pass) with `hub order: unassigned` and stamp `enqueued_at` at the gate; reject within-batch position as seat speed.
- CHECK outputs: filled from this turn's runs before commit (see CHECK output section).
- Only file changed: `studies/git47-verdict-wave32-ordering-1214.md` (new).

## CHECK output (measured, not claimed; from this turn's runs, 2026-12-14)

- Brief CHECK `test -f studies/git47-verdict-wave32-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-verdict-wave32-ordering-1214.md) -ge 5 && python3 -m pytest -q` -> exit 0; file-exists passes, the date gate passes (53 date lines, >= 5), and the suite: 5727 passed, 4 skipped, 409 xfailed in 66.80s, exit 0 (identical to the pre-existing baseline; this file adds no code).
- Freshness: `python3 tools/study_freshness_check.py studies/git47-verdict-wave32-ordering-1214.md --today 2026-12-14` -> exit 0, `dated=26 oldest=2024-12-14 reference=2026-12-14`, no STALE line (2024-12-14 is exactly the 2-year method threshold, at-threshold fresh, not STALE).
- `git status --porcelain` at checker time: ` M opencode.json` (pre-existing harness edit, never staged) and `?? studies/git47-verdict-wave32-ordering-1214.md` (this file); at commit the harness edit is restored and only this file is staged.
