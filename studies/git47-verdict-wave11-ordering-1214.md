# git47 verdict-wave11-ordering 1214: verdict ordering inside the wave-11 batches (hub 13:00Z, git clock 12:58:03-12:58:09Z)

Study date: 2026-12-14

Slug: `git47-verdict-wave11-ordering-1214` · Seat: git47 · This row: `t_2612141311192848cc` (SL-GOAL fill3 cycle402; allocation git47 verdict-wave11-ordering) · Scope: for the lander pass the brief names as the wave-11 window (hub 2026-12-14T13:00:01, the three landings that emptied seats git37/git47/git49) - git37 `t_26121410074649aa7c`, git49 `t_261214113447eaf66a`, git47 `t_261214095817326b21` - plus git7's plan row `t_2612141222541f4719` that landed inside the same pass: what orders a verdict inside the batch, and how can the fleet report that order honestly. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git47-verdict-wave11-ordering-1214.md (new; this file only)

## STUDY note (FIRST-GO, written before the first body line of this file)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-11 batches (the lander pass at hub 2026-12-14T13:00:01Z that landed the three rows emptying seats git37/git47/git49 - git37 `t_26121410074649aa7c`, git49 `t_261214113447eaf66a`, git47 `t_261214095817326b21` - plus git7's plan row `t_2612141222541f4719` in the same pass, git clock 2026-12-14T12:58:03-12:58:09Z), what determines a verdict's position inside the batch - filed time, proxy age (board age at the pass), seat, fill-queue cycle, or another factor - and how should the fleet report that order without reading queue position as seat speed. Deliverable is this one file: question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The within-train ordering question, clock tiers and the concordance method are owned by `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; wave-2 train n=14, filed tau -0.209, proxy-age-desc -0.511, cohort age-desc -0.508, seat tau +0.055, hub bound [135 s, 245 s]; committer-proxy label :128-134, hub-bound method :212-220) and by the ordering family's same-day waves (wave-4 `tests/test_git47_verdict_wave4_ordering_1214.py` n=8; wave-5 `studies/git49-verdict-wave5-ordering-1214.md` n=4; wave-6 `studies/git49-verdict-wave6-ordering-1214.md` n=13; wave-7 `studies/git23-verdict-wave7-ordering-1214.md` n=15; day-wide null `tests/test_git45_lander_pass_ordering_1214.py` n=879 pairs, filed +0.042). Sibling wave-11 rows landed in the same pass and are cited, never duplicated: cycle time is git37's `studies/git37-claimed-to-land-cycle-time-wave11-1214.md` and verdict cluster timing is git49's `studies/git49-verdict-cluster-timing-wave11-1214.md` (both 2026-12-14). Gap owned here: wave-11 is the smallest measured batch on record (n=4 row landings, 6 s train), it is the first ordering batch that mixes three fill cycles plus a plan row inside one train, and no ordering study has yet stated the resolution floor a tau of this size can carry.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `f1e3b3c` (committer 2026-12-14T11:58:34-05:00 = 16:58:34Z), with stdlib `datetime`/`statistics`/`itertools` over `git log --first-parent --format=%h|%cI|%an|%cn|%s HEAD` (committer stamps carry -05:00 here, converted to UTC; an unconverted reading is 5 h wrong, the two-clock trap named in `studies/git5-claimed-to-land-cycle-time-wave6-1214.md`, 2026-12-14), `git show --stat` per anchor commit, and `git log --all --grep <row id>` for the builder-tip probe. Row-id filing decode (tier D) from chars 2-14 as YYMMDDHHMMSS UTC. True READY age, per-row READY/FIX/LANDED note seconds and hub `claimed_at` are NIC in this clone - `burst/supervisor.py` `notes_of` returns only `{by, note}` and drops the event `at` (:101-106, read 2026-12-14) - so no READY-age ordering claim is made anywhere below.
- **PLAN:** (1) stand-down above; (2) fix the wave-11 pass by first-parent contiguity at HEAD and verify no merge and no non-row commit interrupts the four row landings; (3) tabulate per-row seat/filed/commit/proxy age/file/cycle and the two counting sets; (4) concordance of six ordering keys (filed asc/desc, proxy age asc/desc, seat asc/desc) plus row-id lexical, whole batch and study-row cohort, with adjacent-pair monotonicity; (5) bound hub verdict order from the commit->hub-label offsets; (6) reconcile against the ordering family (wave-2/4/5/6/7, wave-10/12 by position, day-wide null) including one measured transcription correction; (7) ranked recipe with deciding numbers; (8) brief CHECK + freshness + full suite via checker; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and UTC timestamps; `git status` shows only this study file; full suite green before any claim.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14, `ls tools/` lists only `study_freshness_check.py`). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

For the lander pass the brief names as the wave-11 window (hub 2026-12-14T13:00:01, tier B) - git37 `t_26121410074649aa7c` (`2126033`, 12:58:03Z), git49 `t_261214113447eaf66a` (`15ece25`, 12:58:05Z), git47 `t_261214095817326b21` (`c617c3a`, 12:58:09Z) - plus git7's SL-PLAN row `t_2612141222541f4719` (`7580c86`, 12:58:07Z) which landed inside the same pass: what orders a verdict inside the batch - filed time (oldest first, or newest first), board age at the pass (Clock P, oldest-READY-first or its reverse), seat, the fill cycle that queued the row, or another factor - and how can the fleet report that order honestly so a queue position is never misread as seat speed? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-102`, read 2026-12-14) - and on the git clock only LANDED verdicts are visible. Bands, fixed before results (2026-12-14, predecessor bands from the ordering family): the batch = the contiguous first-parent run of row landings at 12:58Z; counting set A = the 3 study rows; counting set B = all 4 row landings; order keys tested = filed asc/desc, proxy age (filed->commit) asc/desc, seat asc/desc, row-id lexical, fill-cycle asc; measure = pairwise concordance, tau = (conc-disc)/(conc+disc), adjacent-pair monotonicity; hub order = unassignable whenever the commit->hub-label offset band width >= the train span.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Batch (tier M, n=4):** the four first-parent row commits `2126033` 12:58:03Z, `15ece25` 12:58:05Z, `7580c86` 12:58:07Z, `c617c3a` 12:58:09Z - contiguous with no intervening commit of any kind and no merge in the window (`git rev-list --merges --since=2026-12-14T12:00:00Z HEAD` = 0, measured 2026-12-14). The pass's parent is `8b19f86` at 12:43:07Z; the next row commit is at 13:13:16Z after a Feed commit at 13:08:05Z.
- **Counting set A (cohort, n=3):** the three study-row landings the brief names as emptying seats git37/git47/git49. Set B (n=4): set A plus git7's SL-PLAN row, which is a LANDED verdict of a different row type inside the same 6 s pass.
- **Committer order (tier M, primary):** first-parent `git log` committer time converted to UTC at HEAD `f1e3b3c`. The only measured per-row order in-clone; used as proxy for landed (judge) order, labelled as such (the git2 discipline, `tests/test_git2_batch_landed_order_1214.py:128-134`, 2026-12-14).
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC. A forward clock for identification; the cycle-time question it feeds is git37's row, not this one.
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper bound for true READY age (it contains claim+build legs), never labelled READY age itself (`tests/test_git2_batch_landed_order_1214.py:136-138`, 2026-12-14).
- **Fill-cycle order (tier M, from the commit subject's `[fillN-cycleM]` tag):** which fill queued the row; tested as an ordering key on the study-row cohort.
- **Builder-branch tip time (Clock B):** committer time of the final branch-tip commit naming the row. Probed with `git log --all --grep <row id>`: exactly one commit names each of the four rows (its own squash), so tips are NIC 4/4.
- **Hub clock (tier B):** the single hub label 2026-12-14T13:00:01 quoted verbatim from the brief (its offset suffix included, see Limits L6) plus the brief's probe facts. Per-row hub verdict seconds are NIC.
- **Tier NIC:** true READY->LANDED per row and FIX/HELP verdicts inside the pass (`burst/supervisor.py:101-106` drops event `at`), per-row hub verdict order, hub `claimed_at`, builder-tip times (NIC 4/4). Never imputed.

Derived fields: gap = successive committer difference inside the pass; span = last minus first; s/row = span/n; tau = (concordant - discordant)/(concordant + discordant) over non-tie pairs; adjacent=monotonic adjacent pairs/(n-1); offset band = max-min of commit->hub-label seconds. Comparator numbers from the ordering family are quoted from their own dated studies/tests, not re-measured here.

## Results

### Wave-11 pass rows in committer order (tier M/D, measured 2026-12-14, HEAD `f1e3b3c`)

| Pos | Seat | Kind | Row | Filed (D) | Commit (M, UTC) | Proxy age | File landed | Fill tag |
|---:|---|---|---|---|---|---:|---|---|
| 1 | git37 | SL-GOAL study | t_26121410074649aa7c | 2026-12-14T10:07:46Z | 12:58:03Z (`2126033`) | 10217 s (170.28 min) | tests/test_git37_landed_batch_synchrony_wave4_1214.py (+519) | fill14-cycle390 |
| 2 | git49 | SL-GOAL study | t_261214113447eaf66a | 2026-12-14T11:34:47Z | 12:58:05Z (`15ece25`) | 4998 s (83.30 min) | studies/git49-verdict-wave6-ordering-1214.md (+165) | fill18-cycle394 |
| 3 | git7 | SL-PLAN | t_2612141222541f4719 | 2026-12-14T12:22:54Z | 12:58:07Z (`7580c86`) | 2113 s (35.22 min) | docs/next_rows/G-c14-held-count-on-card.md (+34) | round 52 areas G H |
| 4 | git47 | SL-GOAL study | t_261214095817326b21 | 2026-12-14T09:58:17Z | 12:58:09Z (`c617c3a`) | 10792 s (179.87 min) | tests/test_git47_verdict_wave4_ordering_1214.py (+482) | fill7-cycle389 |

One file per landing (4/4, `git show --stat`, measured 2026-12-14); author==committer 4/4 in the pass; no merge in the window; builder tip NIC 4/4.

### Batch shape (tier M, measured 2026-12-14)

| Set | n | Span (s) | Gaps (s) | Median gap (s) | Max gap (s) | s/row | Proxy age range (min) |
|---|---:|---:|---|---:|---:|---:|---|
| A (study rows, pos 1/2/4) | 3 | 6 | 2, 4 | 3.0 | 4 | 2.00 | 83.30-179.87 (2.16x) |
| B (all row landings) | 4 | 6 | 2, 2, 2 | 2.0 | 2 | 1.50 | 35.22-179.87 (5.11x) |

Both readings are the same 6 s train; the counting set moves the gap list, not the span. git7's plan landing sits exactly inside set A's 4 s gap, splitting it 2+2 s. Median proxy age over all four = 126.79 min (the average of the middle two ages), which is the same number git37's row and the independent batch map quote, reached from the other side.

### Concordance: does any key order the batch? (tier M/D; earlier-landed should carry the smaller key for asc, the larger for desc)

Batch, n=4, 6 non-tie pairs, adjacent pairs = 3:

| Key | Conc | Disc | Tau | Adjacent |
|---|---:|---:|---:|---:|
| Filed asc | 3 | 3 | 0.000 | 2/3 |
| Filed desc | 3 | 3 | 0.000 | 1/3 |
| Proxy age asc | 3 | 3 | 0.000 | 1/3 |
| Proxy age desc | 3 | 3 | 0.000 | 2/3 |
| Seat asc | 3 | 3 | 0.000 | 2/3 |
| Seat desc | 3 | 3 | 0.000 | 1/3 |
| Row id (lexical) | 3 | 3 | 0.000 | 2/3 |

Study-row cohort, n=3, 3 pairs:

| Key | Conc | Disc | Tau |
|---|---:|---:|---:|
| Filed asc | 1 | 2 | -0.333 |
| Filed desc | 2 | 1 | +0.333 |
| Proxy age asc | 2 | 1 | +0.333 |
| Proxy age desc | 1 | 2 | -0.333 |
| Seat asc | 2 | 1 | +0.333 |
| Seat desc | 1 | 2 | -0.333 |
| Fill-cycle asc (390, 394, 389 vs landed 1,2,4) | 1 | 2 | -0.333 |

Row-id lexical and filed asc give identical pair verdicts (the row id is monotone in filed time by construction). Every key predicts exactly half the pairs in the batch: 3/6 concordant, 3/6 discordant, tau 0.000 on all six keys - the strongest small-n statement available, i.e. no key in this clone discriminates the wave-11 order in either direction.

### Hub verdict order bound (tier B vs tier M, measured 2026-12-14)

| Edge | Git time (M) | Hub label (B) | Offset (s) |
|---|---|---|---:|
| Pos 1 (git37) | 2026-12-14T12:58:03Z | 2026-12-14T13:00:01Z | 118 |
| Pos 2 (git49) | 2026-12-14T12:58:05Z | same label | 116 |
| Pos 3 (git7 plan) | 2026-12-14T12:58:07Z | same label | 114 |
| Pos 4 (git47) | 2026-12-14T12:58:09Z | same label | 112 |

Offset band width 6 s equals the 6 s train span, so every permutation of the four verdicts is consistent with the hub record: **hub order is unassigned by construction.** This is the same shape the family measured at every wave - pairing width 41 s vs a 13 s train (wave-5), 66 s vs 37 s (wave-4), 110 s vs 60 s (wave-2), 3526 s vs 1786 s (wave-6), a 34 s hub window vs a 47 s train (wave-7) - here at its tightest: width == span.

### The ordering family, same day (cited comparators, committer-order proxy)

| Wave | n | Train span (s) | Filed tau | Age tau | Seat tau | Hub pairing width vs train |
|---|---:|---:|---:|---:|---:|---|
| wave-2 (08:47Z) | 14 | 60 | -0.209 | -0.511 (desc) | +0.055 | 110 s vs 60 s |
| wave-4 (09:51Z) | 8 | 37 | +0.214 | +0.214 (desc) | +0.111 | 66 s vs 37 s |
| wave-5 (10:28Z) | 4 | 13 | +0.667 | +0.667 (desc) | -1.000 (asc, 0/6) / +1.000 (desc, 6/6) | 41 s vs 13 s |
| wave-6 (10:43-11:13Z) | 13 | 1786 (3 sub-batches) | -0.128 | +0.455 (asc) | +0.077 | 3526 s vs 1786 s |
| wave-7 (11:58Z) | 15 | 47 | +0.058 | +0.165 (asc) | +0.058 | 34 s window vs 47 s |
| wave-10 (by position) | 5 | (provisional bands) | not measured | not measured | not measured | provisional |
| **wave-11 (12:58Z, this study)** | **4** | **6** | **0.000** | **0.000 (both signs)** | **0.000** | **6 s vs 6 s** |
| wave-12 (13:13Z by position) | 7 | 47 at that freeze | `?` (all cells unmeasured) | `?` | `?` | post-window |
| day-wide (2026-12-14) | 879 pairs | - | +0.042 | - | -0.065 | - |

Family filed tau straddles zero across every wave with a measured rank (-0.209, +0.214, +0.667, -0.128, +0.058, 0.000 here) against the day-wide null +0.042 at n=879 pairs; seat tau hugs zero (+0.055, +0.111, +0.077, +0.058, 0.000) against the day-wide -0.065. The mechanism the family names is a stored-order queue: `superleader/landing_queue.py` enqueues by appending (:371-378), dequeues from the front (`pop(0)`, :480), with no sort in the module and an unsorted snapshot at apply time - so within-train order is enqueue order, which no in-clone clock observes.

### Resolution floor at this n (tier M, measured 2026-12-14)

| Cohort size | Pairs | tau step per flipped pair |
|---:|---:|---:|
| n=3 (wave-11 cohort) | 3 | 0.667 |
| n=4 (wave-11 batch) | 6 | 0.333 |
| n=15 (wave-7) | 105 | 0.095 |
| n=879 (day-wide) | 871 | 0.001 |

At n=4 one flipped pair moves tau by 0.333; wave-5's +0.667 (5/6) flipped to wave-6's -0.128 (34/78) on the very next wave, which is the same effect. A tau measured on a 4-row train can be quoted only as a resolution statement, never as evidence for or against an ordering key.

## Findings

F1. **Wave-11 verdict order is stored-queue drain order; no in-clone clock discriminates it.** All six keys are exactly 3 concordant / 3 discordant, tau 0.000, adjacent 2/3 for filed-asc / age-desc / seat-asc / row-id-lex and 1/3 for their reverses. True READY age is NIC 4/4 and builder tips are NIC 4/4, so the two keys the family rejects on evidence (oldest-READY-first, seat-drain) are here untestable rather than refuted - and the testable keys all read zero. This is the family's standing rule confirmed at the smallest cohort on record.
F2. **The batch drains three fill cycles plus a plan row, and cycle order is not landed order.** Study rows came from fill7-cycle389, fill14-cycle390 and fill18-cycle394; they landed 390 first, 394 second, 389 last (cycle-asc tau -0.333 at n=3). The only different-type verdict (git7's SL-PLAN row) landed third, exactly inside the largest study-row gap. A pass is a mixed-cohort drain, not one fill's cohort.
F3. **Position in the train is unrelated to age, at a 5.11x age spread.** Ages 35.22 / 83.30 / 170.28 / 179.87 min: the oldest row landed last (pos 4) and the youngest third (pos 3), with tau 0.000 in both directions. Combined with the family's readings, age-desc anti-predicts at some waves and predicts at others; the safe statement is that age does not order the train.
F4. **The hub record cannot order this burst.** One minute label (13:00:01Z) against a 6 s train with offsets 112-118 s: band width 6 s == train span, so every permutation is consistent. Quoting "git49 landed before git47 because its commit is 4 s earlier" would be a queue-position fact read as speed; the honest label is `hub order: unassigned`.
F5. **Cross-check on the sibling wave-11 study: one transcription correction.** git49's `studies/git49-verdict-cluster-timing-wave11-1214.md` F8 (2026-12-14) quotes the pass as "agrees on 2/6 pairs (tau -0.333)" for filed order and gives git7's filed stamp as 12:25:41Z. Recomputed this run on the same four rows, the count is 3/6 (tau 0.000) and the stamp decodes to 2026-12-14T12:22:54Z, corroborated by git37's study and by arithmetic (12:58:07Z - 12:22:54Z = 35.22 min, the age both studies quote). Only those two figures are corrected here; git49's burst statistics are not re-opened by this row.
F6. **The pass sits in the measured ~15 min cadence with the day's rhythm unchanged.** Parent pass 12:43:04-12:43:07Z (2 rows, 3 s) and next pass 13:13:16-13:13:33Z (7 rows), with pass-to-pass idle 878 / 896 / 907 s around wave-11 - inside the 848-916 s joint band the sibling studies measure for the day, so the 6 s train is a normal pass, not an anomaly of the fleet's drain.

## Ranked recipe: verdict-ordering rule for the wave-11 batches (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Deciding numbers | Ev | Me | Co | Ri | Weighted |
|---|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Report wave-11 verdict order as stored-queue drain order with the pass-level card - n, span (6 s), gaps (2/2/2 s), seats, per-row filed/commit/proxy age, fill cycle - printed with `hub order: unassigned`; never rank a seat by within-batch position.** | All six keys 3C/3D, tau 0.000 at n=4 (6 pairs); hub band width 6 s == train span; cycle order also zero (tau -0.333 at n=3); mechanism = append + `pop(0)`, no sort (`superleader/landing_queue.py:371-378,480`, read 2026-12-14). | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Quote a tau only with its resolution floor: at n<=5 state the tau step per flipped pair (0.333 at n=4, 0.667 at n=3) and never call a wave-level key confirmed or rejected.** | wave-5 +0.667 (5/6) flipped to wave-6 -0.128 (34/78); every family wave straddles zero (-0.209 / +0.214 / +0.667 / -0.128 / +0.058 / 0.000) against the day-wide null +0.042 at n=879 pairs. | 5 | 5 | 5 | 4 | **4.85** |
| 3 | **Keep READY age and builder tips as tier NIC and say so: at wave-11 the two keys the family rejects on evidence are untestable (NIC 4/4), because `notes_of` drops the event `at` and only the squash names each row.** | `burst/supervisor.py:101-106` (read 2026-12-14); `git log --all --grep <row id>` = 1 hit per row (its own squash); store `enqueued_at` + pass id at the gate so the next wave reads true order. | 5 | 4 | 4 | 5 | **4.60** |
| 4 | **Read order at pass level, not verdict level: report the batch as one 6 s train and judge cadence and payload at that level.** | wave-11 train 6 s, 1.50 s/row at n=4, 2.00 at n=3, sibling pass idle 878/896/907 s; the day's duty fell while the cadence held (1.25% in the sibling context window). | 4 | 5 | 4 | 5 | **4.35** |
| 5 (REJECTED) | **Read within-batch position as READY age, filed order, seat rank or fill-cycle order.** | Every key 3C/3D, tau 0.000 at n=4; adjacent 2/3 for the best key, 1/3 for its reverse - a coin flip inside the train; true READY NIC 4/4. | 2 | 5 | 5 | 1 | **3.20** |
| 6 (REJECTED) | **Quote landed order from the hub minute label (or report per-row hub lags as a constant).** | Offsets 112-118 s (width 6 s == span) here, 113-159 s (wave-6b) and 123-471 s day brackets (git37 carrier), all 2026-12-14; wave-6 measured a 3526 s pairing width against a 1786 s sweep. A point lag must never be quoted. | 5 | 2 | 4 | 1 | **3.05** |

Winner: rule 1, with rule 2 as its counting companion. Rule 1 reproduces this pass exactly from `git log --first-parent` at HEAD `f1e3b3c` (card above), and its action - print the card with the counting set named and `hub order: unassigned`, stamp enqueue time at the gate - is measurable on the next pass. Rules 5-6 are rejected on this cohort's own numbers, not on taste.

Measurable check for the winner's follow-up row: at the next freeze, every pass prints the 7-number card (start, n, span, median gap, max gap + position, count of gaps >30 s, idle since previous pass end) with its counting set named, no seat is ranked by within-batch position in any report, and any tau quoted carries its resolution floor.

## Limits / unscanned scope

- **n=4 verdicts in the batch (3 study rows), one day, one pass.** The batch is the smallest measured cohort on record; its 6-pair concordance is a point reading, and every claim here is the joint reading with the ordering family (wave-2 n=14, wave-4 n=8, wave-5 n=4, wave-6 n=13, wave-7 n=15) and the day-wide null (n=879 pairs) - never the 6 s train alone.
- **True READY age and per-row READY/FIX/LANDED note seconds are NIC.** No board export in this clone; `burst/supervisor.py` `notes_of` drops the event `at` (:101-106, read 2026-12-14). Builder-branch tip times are NIC 4/4 (`git log --all --grep <row id>` returns only the squash per row). Whether the gate's READY order inside the pass followed READY age is unscanned, and nothing above claims it did or did not.
- **Committer order is a proxy for judge order.** It is the only measured per-row order in-clone; a verdict held at the gate leaves no in-clone trace, and FIX/HELP verdicts inside the pass are invisible (the git clock records LANDED only).
- **Committer stamps are per-landing artifacts.** All tier-M stamps here are frozen at HEAD `f1e3b3c` (2026-12-14); the wave-12 train carries different committer stamps in this clone than the wave-12 study recorded at its own freeze, so a re-land can move tier-M stamps. Wave-11's four shas and stamps reproduce at this HEAD and at the two sibling wave-11 studies' freezes.
- **Fill-cycle order is tested at n=3** (3 pairs, tau -0.333); the plan row carries a plan tag, not a fill tag, so cycle order cannot be tested on the 4-row set.
- **Tier B relay, not re-measured:** the single hub label (suffix quoted verbatim), the probe counts (claimed29/todo21/blocked12, zero-open git37/47/49 limit100-verified, scoped landed >=1734, "3 borderline landings at 13:00Z", the blocked12 HELP list and the doubles list) are quoted from this row's brief and are not re-read from the hub.
- **External lander unscanned.** The burst lander implementation is not in this repo; the queue citations describe the in-repo pass only (`superleader/landing_queue.py`, read 2026-12-14). Whether the external lander sorts by a key this clone cannot see is unscanned - which is precisely why rule 3 asks for `enqueued_at` at the gate.
- **Blocked-12 rows (git1,2,10,13,14,16,19,21,24,27,40,42)** are cited as context only and not edited. Wave-10 and wave-12 rows are cited by position from the family's dated studies, not re-measured as cohorts here. Measured this run, wave-10's cohort is not reproducible in-clone: of the five row ids its study lists, only `t_261214100751e5b386` has a commit in this clone (`5f61476`, 2026-12-14T12:43:04Z - not 12:33:45Z as that study's table reads) and the other four have none, so wave-10 contributes no comparator number here, only its standing recipe.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill3 cycle402, allocation git47 verdict-wave11-ordering; row `t_2612141311192848cc`): wave-11 window 2026-12-14T13:00:01 with the three seat-emptying landings git37 `t_26121410074649aa7c`, git49 `t_261214113447eaf66a`, git47 `t_261214095817326b21` (proofs PASS); probe claimed29/todo21/blocked12, zero-open git37/47/49 (limit100-verified), scoped landed >=1734, 3 borderline landings at 13:00Z | 2026-12-14 | tool (row brief) | Batch definition, hub label, probe counts |
| S2 | `git log --first-parent --format=%h|%cI|%an|%cn|%s HEAD` recomputed this run at HEAD `f1e3b3c` (committer 2026-12-14T11:58:34-05:00 = 16:58:34Z): four row landings 12:58:03-12:58:09Z, contiguous, 0 merges since 12:00Z, parent `8b19f86` 12:43:07Z, next row commit 13:13:16Z, Feed `662edda` 13:08:05Z between | 2026-12-14 | tool (git measurement) | All tier-M times, pass shape, cadence |
| S3 | `git show --stat` per anchor commit: `2126033` tests/test_git37_landed_batch_synchrony_wave4_1214.py (+519), `15ece25` studies/git49-verdict-wave6-ordering-1214.md (+165), `7580c86` docs/next_rows/G-c14-held-count-on-card.md (+34), `c617c3a` tests/test_git47_verdict_wave4_ordering_1214.py (+482); `git log --all --grep <row id>` = 1 hit per row (builder tips NIC 4/4) | 2026-12-14 | tool (git measurement) | Cohort identity, one-file-per-row hygiene, tip-NIC probe |
| S4 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; wave-2 train n=14, filed tau -0.209, proxy-age-desc -0.511, cohort age-desc -0.508, seat tau +0.055, hub bound [135 s, 245 s]; committer-proxy label :128-134, hub-bound method :212-220) | 2026-12-14 | method | Ordering method carrier: clock tiers, concordance, hub bound |
| S5 | `studies/git49-verdict-wave5-ordering-1214.md` (2026-12-14; n=4 train 13 s, gaps 4/5/4, filed +0.667, age-desc +0.667, seat-desc -1.000, pairing width 41 s vs 13 s) | 2026-12-14 | method | Same-size comparator; sign-flip evidence for the resolution floor |
| S6 | `studies/git49-verdict-wave6-ordering-1214.md` (2026-12-14; n=13, three sub-batches 75/35/9 s, sweep 1786 s, filed -0.128, proxy-age-asc +0.455, seat +0.077, pairing width 3526 s, hub order unassigned) | 2026-12-14 | method | Comparator with a measured tau per key |
| S7 | `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14; n=15, 47 s train, two-lane interleave, filed +0.058, proxy-age-asc +0.165, seat +0.058, hub window 34 s vs 47 s train) | 2026-12-14 | method | Lane-interleave comparator, hub-window bound |
| S8 | `tests/test_git45_lander_pass_ordering_1214.py` (2026-12-14; day-wide n=125 landings, 16 clusters, filed +0.042 at 454/871 pairs, seat -0.065, row id +0.040, subject +0.049, adjacent 55/109 = 50.5%) | 2026-12-14 | method | The null with resolution; the family's reference point |
| S9 | `tests/test_git47_verdict_wave4_ordering_1214.py` (2026-12-14; wave-4 train n=8, 37 s span, gaps 18/2/3/3/3/3/5, median 3 s, hub bound [398 s, 464 s] width 66 s > 37 s train, READY/round/branch-tip seconds NIC) | 2026-12-14 | method | In-seat predecessor; hub-bound shape |
| S10 | `studies/git35-verdict-wave12-ordering-1214.md` (2026-12-14; wave-12 n=7, 47 s sweep at that freeze, all concordance cells `?` - no in-clone clocks predict position) | 2026-12-14 | method | Nearest wave; the "no key measured" precedent |
| S11 | `studies/git37-claimed-to-land-cycle-time-wave11-1214.md` and `studies/git49-verdict-cluster-timing-wave11-1214.md` (both 2026-12-14, landed in this same pass; wave-11 ages 179.87/170.28/83.30 min, sibling burst 6 s, gaps 2/2/2 s, duty 1.25%, hub offsets 112-118 s) | 2026-12-14 | method | Sibling wave-11 rows (cycle time, cluster timing) - cited, not duplicated |
| S12 | `burst/supervisor.py` (`notes_of` drops event `at`, :101-106) and `superleader/ready_note.py` (READY :96-97, LANDED :98-99, FIX :102), read 2026-12-14 | 2026-12-14 | tool | Why READY/LANDED seconds are NIC; verdict vocabulary |
| S13 | `superleader/landing_queue.py` (enqueue appends :371-378, dequeue `pop(0)` :480, no sort in module), read 2026-12-14 | 2026-12-14 | tool | Stored-order mechanism behind the 6 s train |
| S14 | `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (2026-12-14; committer-offset two-clock trap) | 2026-12-14 | method | Clock-tier discipline for tier M |

Dated tally: S1-S14 = 14 dated sources, all 2026-12-14 entries and 2026-12-14 method rows (tool rows within 60 days; method rows within 2 years). Proven math flagged and excluded from the count: median of a gap list; s/row = span/n; Kendall tau = (concordant-discordant)/(concordant+discordant) over non-tie pairs; adjacent-pair monotonicity; proxy age = filed->commit seconds; pairwise count = n(n-1)/2.

## CHECK

Brief CHECK: `test -f studies/git47-verdict-wave11-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-verdict-wave11-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git47-verdict-wave11-ordering-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git47-verdict-wave11-ordering-1214.md` added; the pre-existing harness `opencode.json` edit (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

## FILES

studies/git47-verdict-wave11-ordering-1214.md (new, this file only)

## READY

READY: branch `burst/t_2612141311192848cc` - this row adds only `studies/git47-verdict-wave11-ordering-1214.md` (one new study file: question, method, batch and concordance tables measured this run at HEAD `f1e3b3c`, ranked recipe with deciding numbers, limits, 14 dated sources). No engine, bot or test code changed; full suite green at this commit. Ranked rule: wave-11 verdict order is stored-queue drain order - all six keys read tau 0.000 at n=4, the hub label cannot order the 6 s train (band width 6 s == span), and a tau at n<=5 may only be quoted with its resolution floor.

---
*Study conducted 2026-12-14, reference date 2026-12-14.*