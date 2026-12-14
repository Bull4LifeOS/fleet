# git49 verdict-wave5-ordering 1214: verdict ordering inside the 10:30:38-31:06Z wave-5 batch (READY age vs landed order)

Study date: 2026-12-14

Slug: `git49-verdict-wave5-ordering-1214` · Seat: git49 · This row: `t_261214103336025625` (SL-GOAL fill4 cycle393; allocation git49 verdict-wave5-ordering) · Scope: for the four rows that landed in the wave-5 batch of 2026-12-14 (hub 10:30:38-10:31:06Z, tier B), does any clock available in this clone - true READY age, filed time, proxy age (filed->commit), builder-branch tip time, or seat - predict their landed order, and which reporting rule stops a 4-row train from being read as a READY-age verdict?

FILES: studies/git49-verdict-wave5-ordering-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git49-verdict-wave5-ordering-1214.md` absent; brief CHECK red on the absent file. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the 10:30:38-31:06Z batch (git50 `t_261214082414343cf8`, git49 `t_26121408241218392c`, git25 `t_261214090839afe956`, git5 `t_2612140919383f1d37`), does READY age predict landed order? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The within-train ordering question, clock tiers and concordance method are owned by the git2 study (`tests/test_git2_batch_landed_order_1214.py`, 2026-12-14: 08:47Z batch, n=14, filed tau -0.209 all / -0.091 shared cohort, proxy-age-desc tau -0.511, seat tau +0.055, hub order unassigned). The batch-signature discipline is owned by `studies/git13-batch-evidence-signature-1214.md` (2026-12-14). Gap owned here: the same slice measured on the wave-5 train that landed 2026-12-14T10:28:13-26Z in git clock (hub 10:30:38-31:06Z), where the filed spread is wide enough (2,326 s) that cohort-block separation can be tested - a shape the git2 train (72 s shared-cohort filed spread) could not test.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `16a877b465f0` (committer 2026-12-14T10:28:26Z, the git5 squash itself), stdlib `datetime` over `git log --first-parent` committer times, `git log --all --grep=<row>` branch-tip times, and row-id filing decode (tier D). Hub batch window 10:30:38-31:06Z and probe 2026-12-14T10:33:02Z are tier B (this row's brief). Per-row READY/LANDED note seconds are not in this clone - `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at` - so true READY age is NIC for 0/4 rows, never imputed.
- **PLAN:** (1) stand-down above; (2) fix the 4-row cohort by first-parent contiguity at HEAD and verify no non-row commit intervenes; (3) tabulate per-row filed (D), commit (M), proxy age, builder tip (partial, labelled); (4) concordance of each key vs committer order, whole batch and inside filed cohorts; (5) bound hub order from the commit->hub offset range; (6) reconcile against git2; (7) ranked recipe by deciding numbers; (8) brief CHECK + freshness + full suite via checker; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

For the 4 rows the brief (probe 2026-12-14T10:33:02Z) lists as landed in the 10:30:38-31:06Z batch - git50 `t_261214082414343cf8`, git49 `t_26121408241218392c`, git25 `t_261214090839afe956`, git5 `t_2612140919383f1d37` - what predicts a row's position inside the train: true READY age (oldest READY first?), filed time, proxy age, builder-tip time, or seat? Bands, fixed before results (2026-12-14, predecessor bands): filed cohort (08:24Z pair vs 09:08/09:19Z pair, tier D), seat band (git1-9 / git25 / git49-50 as points, n=4 total).

## Method

Four clocks plus one bound, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Committer order (tier M, primary):** first-parent `git log` committer time at HEAD `16a877b465f0` (2026-12-14T10:28:26Z). The only measured per-row order in-clone; used as proxy for landed (judge) order, labelled as such - exactly the git2 discipline (`tests/test_git2_batch_landed_order_1214.py:131-134`, 2026-12-14).
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC.
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper bound for true READY age (it contains claim+build legs), never labelled READY age itself.
- **Builder-tip time (Clock B, partial):** committer time of the final branch-tip commit naming the row (`git log --all --grep=<row>`), measured for 3/4 rows; git25's tip object is absent from this clone (NIC). A READY note is posted after the tip is pushed, so tip time is a lower-bound proxy for READY-note time, never the note time.
- **True READY->LANDED (Clock A):** NIC for this batch - per-row READY and LANDED note seconds are not in this clone (`burst/supervisor.py:102-106`, measured 2026-12-14). Hub LANDED exists only as the aggregate window 10:30:38-31:06Z (tier B, brief probe 2026-12-14T10:33:02Z).
- **Order measure:** pairwise concordance within the train (earlier-landed should carry the smaller key for filed/seat/tip-asc, the larger proxy age for age-desc), tau = (conc-disc)/(conc+disc), plus adjacent-pair monotonicity. At n=4 there are 6 pairs; one flipped pair moves tau by 0.333, so every tau here is a point reading, never a headline - the claim strength comes from the joint reading with git2 (2026-12-14).
- **Cohort:** the 4 squash commits are first-parent positions HEAD-3..HEAD at `16a877b465f0`, contiguous with no intervening commit (measured 2026-12-14); the previous batch's last commit (git46 `69a590d5a8df`, 2026-12-14T10:13:35Z) sits 878 s before position 1, so the train is isolated.

## Results

### Batch rows in committer order (tier M/D, measured 2026-12-14, HEAD `16a877b465f0`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Builder tip (M) | Tip->commit (s) |
|---:|---|---|---|---|---:|---|---:|
| 1 | git50 | t_261214082414343cf8 | 2026-12-14T08:24:14Z | 10:28:13Z `0553e038e862` | 7439 | 10:18:28Z `bd9874057122` | 585 |
| 2 | git49 | t_26121408241218392c | 2026-12-14T08:24:12Z | 10:28:17Z `411c21926521` | 7445 | 10:19:10Z `020bd88a51fe` | 547 |
| 3 | git25 | t_261214090839afe956 | 2026-12-14T09:08:39Z | 10:28:22Z `835694e79939` | 4783 | NIC (no tip object in clone) | - |
| 4 | git5 | t_2612140919383f1d37 | 2026-12-14T09:19:38Z | 10:28:26Z `16a877b465f0` | 4128 | 10:06:42Z `3ededb50cceb` | 1304 |

Train shape (2026-12-14): git-clock span 13 s (gaps 4, 5, 4 s; median gap 4 s); hub span 28 s (tier B). The brief's listing order (git50, git49, git25, git5) matches committer order exactly; per-row hub seconds are NIC, so whether that listing is hub flip order cannot be confirmed in-clone (see Hub bound).

### Concordance: does any key predict position? (2026-12-14)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tau | Adjacent |
|---|---|---|---:|---:|---:|---:|
| Filed asc (oldest filed first) | all n=4 | 6 | 5 | 1 | +0.667 | 2/3 |
| Proxy age desc (oldest age first) | all n=4 | 6 | 5 | 1 | +0.667 | 2/3 |
| Seat asc | all n=4 | 6 | 0 | 6 | -1.000 | 0/3 |
| Seat desc | all n=4 | 6 | 6 | 0 | +1.000 | 3/3 |
| Builder tip asc (oldest tip first) | avail. n=3 | 3 | 1 | 2 | -0.333 | 1/2 |
| Filed asc, cross-cohort only | n=2+2 | 4 | 4 | 0 | +1.000 | - |
| Filed asc, inside 08:24Z cohort | n=2 | 1 | 0 | 1 | -1.000 (point) | 0/1 |
| Filed asc, inside 09:xxZ cohort | n=2 | 1 | 1 | 0 | +1.000 (point) | 1/1 |

The single filed/proxy-age discordant pair is positions 1-2: git49 filed 2 s before git50 (08:24:12Z vs 08:24:14Z) and carries the larger proxy age (7445 s vs 7439 s), yet git50's commit lands first. Both keys rank git49 ahead of git50; the train swaps them. Every other pair is concordant because the filed spread is dominated by the cohort gap: the 08:24Z pair filed 2,665-3,326 s before the 09:xxZ pair, while the whole train spans 13 s in git clock.

### Age and cohort bands (medians; never pooled across clocks)

| Band | n | Positions | Median proxy age (s) | Range (s) | Median filed->hub-window-end (s, tier B bound) |
|---|---:|---|---:|---|---|
| All | 4 | 1-4 | 6111 | 4128-7445 | - |
| Filed 08:24Z cohort (git50, git49) | 2 | 1-2 | 7442 | 7439-7445 | 3938-3967 |
| Filed 09:xxZ cohort (git25, git5) | 2 | 3-4 | 4455.5 | 4128-4783 | 1237-1764 |
| Seat git1-9 (git5) | 1 | 4 | 4128 (point) | - | - |
| Seat git25 | 1 | 3 | 4783 (point) | - | - |
| Seat git49-50 | 2 | 1-2 | 7442 | 7439-7445 | - |

Cohort separation is perfect (4/4 cross-cohort filed pairs concordant, no interleaving), but it is a 2+2 split in one train: the early cohort's median proxy age is 1.67x the late cohort's, and seat is perfectly confounded with cohort here (the two high seats are the early-filed pair, the two low seats the late-filed pair), so seat-desc (6/6) and filed-asc (5/6) differ only on the single 2-second pair at positions 1-2.

### Builder-tip clock (Clock B, partial - the anti-oldest-first witness)

The earliest known builder tip landed last: git5's tip (2026-12-14T10:06:42Z, 706 s before git50's tip and 748 s before git49's) is position 4, and its tip->commit leg (1304 s) is 2.2-2.4x the other two (585 s, 547 s). Tip-asc concordance on the available 3 rows is 1/3 (tau -0.333). Tip time is not READY-note time (the note follows the push by an unmeasured leg), and git25's tip is NIC, so Clock B is a labelled partial witness only - but it is the only clock here measured forward from the builder side, and oldest-tip-first is contradicted on 2 of its 3 pairs.

### Hub order bound (2026-12-14)

Per-row commit->hub-flip offset lies in [132 s, 173 s] for every batch row (hub window 10:30:38-31:06Z tier B minus git committer range 10:28:13-26Z tier M; midpoint offset 152.5 s). That 41 s pairing width exceeds the whole 13 s git train and every inter-commit gap (4-5 s), so hub LANDED order is unassigned from in-clone records: any adjacent swap - indeed any permutation consistent with the window - is possible, and committer order must never be quoted as hub order. This is the same shape as the git2 bound (110 s width vs 60 s train, `tests/test_git2_batch_landed_order_1214.py:214-219`, 2026-12-14), scaled down.

## Findings

1. **No clock available in-clone is a READY-age verdict for this train.** True READY age is NIC for 0/4 rows (2026-12-14); the two forward clocks that survive (filed, proxy age) agree with committer order on 5/6 pairs only because cohort blocks do not interleave, and they disagree with each other nowhere except the pair they both lose (positions 1-2, a 2 s filed gap).
2. **Cohort blocks, not seat, describe the train - and seat-desc's perfect 6/6 is the confound trap.** Seat desc predicts this train exactly (tau +1.000) but is perfectly confounded with filed cohort at n=4, and the day's larger train refutes a seat rule: git2's 08:47Z batch (2026-12-14) measured seat-asc tau +0.055 over 91 pairs - a null. Promoting seat-desc from 6 pairs here would invert the larger measurement on thinner evidence.
3. **The builder-side clock contradicts oldest-first.** Earliest tip (git5, 2026-12-14T10:06:42Z) landed last (position 4 of 4); tip-asc tau -0.333 on the 3 available rows (2026-12-14). Whatever queued these rows, it was not tip-time order.
4. **Neighbouring trains disagree on sign, which is the point.** git2's 08:47Z train (2026-12-14, n=14): filed tau -0.209, proxy-age-desc tau -0.511. This wave-5 train (n=4): filed tau +0.667, proxy-age-desc +0.667. Opposite signs on both keys across two same-day trains is the signature of queue order with no portable key - at n=4 (6 pairs) the wave-5 tau additionally swings 0.333 per flipped pair.
5. **Hub order remains unassigned.** Commit->hub pairing width 41 s (2026-12-14) vs 13 s train: the 10:30:38-31:06Z hub window cannot order these 4 rows, and the probe (2026-12-14T10:33:02Z, 116 s after the window end) adds no per-row seconds.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Never read landed order inside a train as READY-age (or seat) order. Report cohort blocks and clock labels; make order auditable by stamping READY/LANDED seconds + pass id per row at judge time.** Every retro line for a batch prints: n, git-clock train span, hub window, pairing width, filed-cohort blocks, and `hub order: unassigned` whenever pairing width exceeds train span. | True READY readable 0/4 rows (2026-12-14); pairing width 41 s vs 13 s train; filed tau +0.667 here vs -0.209 at git2 (same day, n=14) - opposite signs, no portable key. |
| 2 | **Judge and escalate at train level, not position level.** A whole train late vs its hub window is actionable; a row's slot inside a 13 s train is not. | All 4 rows inside one 28 s hub window, probe 116 s after window end (2026-12-14); cohort median proxy ages 7442 s vs 4455.5 s (1.67x) separate by block, not by slot. |
| 3 | **Quote the builder-tip clock separately, labelled partial, never merged into READY age.** Where a tip exists it is a forward witness from the builder side; where it is NIC (git25 here) the band prints NIC, not an imputed value. | Tip-asc 1/3 concordant (tau -0.333, n=3 avail.); earliest tip git5 10:06:42Z landed position 4; tip->commit legs 547-1304 s (2026-12-14). |
| 4 (REJECTED) | **Predict or enforce oldest-READY-first, youngest-first, or seat-drain order inside a sweep.** | Oldest-READY-first (proxy): 5/6 here but 16/65 in git2's shared cohort (tau -0.508, 2026-12-14) - sign flips between trains. Seat-desc: 6/6 here, refuted as a rule by seat tau +0.055 (asc) over 91 pairs at git2. Tip-asc: 1/3 here. All three anti- or null-predict on the joint evidence. |

Winner: rule 1. It is the only reading consistent with all measured keys on both trains (filed +0.667 at n=4 here, -0.209 at n=14 for git2, 2026-12-14), with the builder-tip witness (1/3), and with the in-repo queue code, which appends and pops from the front with no sort (`superleader/landing_queue.py` enqueue/`pop(0)`, read 2026-12-14) - stored order, not age order. Rules 2-3 cost one reporting line each; rule 4 is rejected on deciding numbers above.

Measurable check for the winner (DONE WHEN for its follow-up): at the next wave freeze, the lander/retro output prints per batch `n, train span, hub window, pairing width, cohort blocks, READY-age readable x/n`, flags `hub order: unassigned` when width > span, and a recomputation from git at that HEAD reproduces the committer table exactly (as positions 1-4 reproduce here at `16a877b465f0`, 2026-12-14).

## Limits / unscanned scope

- **True READY->LANDED per row is NIC for this batch.** Per-row READY/LANDED note seconds are not in this clone (no board export; `burst/supervisor.py:102-106` drops event `at`, measured 2026-12-14), so Clock A order and true READY-age order are untested here - filed (tier D), proxy age (Clock P, construction-confounded: age embeds the commit time itself) and builder tip (Clock B, partial) are the only clocks measured.
- **Hub LANDED order is unassigned.** Only the aggregate window 10:30:38-31:06Z (tier B, brief probe 2026-12-14T10:33:02Z) plus the [132 s, 173 s] offset bound (2026-12-14). Committer order is a proxy for judge order; a READY judged but held leaves no in-clone trace.
- **Builder-tip clock is 3/4.** git25 `t_261214090839afe956` has no branch-tip object naming its row in this clone (only its squash `835694e79939`, 2026-12-14); whether its tip was never pushed under a row-naming subject or was garbage-collected is unscanned. Tip times for the other 3 are final-tip committer times from `--all --grep` (2026-12-14), not READY-note times.
- **n=4 is one train on one day (2026-12-14).** Six pairs cannot carry a tau headline (one flip = 0.333 tau); the claim is the joint null across clocks plus the sign flip against git2's n=14 train the same day, never the +0.667 alone.
- **Filed decode is tier D.** Ages inherit any row-id decode error; the 08:24Z/09:xxZ cohort split is corroborated by the briefs of the four landing rows themselves (2026-12-14), but per-row decode is not independently hub-verified in-clone.
- **The git41 wave-5 sibling is unscanned here.** The brief names `git41 landed-batch-evidence-wave5` as in flight and instructs cite-don't-duplicate; no file, carrier, or reflog entry by that slug exists in this clone at HEAD `16a877b465f0` (2026-12-14), so its evidence legs are neither duplicated nor relied on - if it lands after this freeze, its window/proof lines are a later study's input, not this one's.
- **External lander unscanned.** The burst_lander implementation is not in this repo (searched 2026-12-14, following git2); queue citations describe the in-repo pass only. Whether the external lander sorts by a key this clone cannot see is unscanned.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill4 cycle393, allocation git49 verdict-wave5-ordering): probe 2026-12-14T10:33:02Z; rows git50 `t_261214082414343cf8`, git49 `t_26121408241218392c`, git25 `t_261214090839afe956`, git5 `t_2612140919383f1d37` landed 10:30:38-31:06Z, proofs PASS sampled; git41 wave-5 study in flight (cite, do not duplicate) | 2026-12-14 | tool (row brief) | Batch definition, hub window, probe |
| S2 | `git log --first-parent` + `git log --all --grep` recomputed this run at HEAD `16a877b465f0` (committer 2026-12-14T10:28:26Z; 4 contiguous squash commits 10:28:13-26Z, gaps 4/5/4 s; builder tips git5 10:06:42Z, git50 10:18:28Z, git49 10:19:10Z; git25 tip absent) | 2026-12-14 | tool (git measurement) | All tier-M times, concordance, bands |
| S3 | `tests/test_git2_batch_landed_order_1214.py` (git2 batch-landed-order, 2026-12-14; 08:47Z train n=14, filed tau -0.209/-0.091, proxy-age-desc -0.511, seat +0.055, hub bound [135 s, 245 s]) | 2026-12-14 | method | Predecessor method, cross-train comparator |
| S4 | `studies/git13-batch-evidence-signature-1214.md` (2026-12-14; sampled-proofs legs, tier discipline, STUDY-note form for 1214 fills) | 2026-12-14 | method | Format, tier/NIC discipline |
| S5 | `burst/supervisor.py` (`notes_of` drops event `at`, :102-106) and `superleader/ready_note.py` (`parse` LANDED sha, :107), read 2026-12-14 | 2026-12-14 | tool | Why true READY/LANDED seconds are NIC |
| S6 | `superleader/landing_queue.py` (enqueue appends, dequeue `pop(0)`, no sort), read 2026-12-14 | 2026-12-14 | tool | Stored-order mechanism behind rule 1 |
| S7 | `tests/test_git49_seat_claim_rhythm_wave2_1214.py` (git49 predecessor carrier, landed `411c21926521` 2026-12-14T10:28:17Z; per-seat claim/LANDED seconds NIC in-clone) | 2026-12-14 | tool (git measurement) | Position-2 row's own NIC statement |
| S8 | `studies/git25-refill-lag-wave-1214.md` (git25 predecessor study, landed `835694e79939` 2026-12-14T10:28:22Z as a strict `.md` study; row `t_261214090839afe956` in its header) | 2026-12-14 | tool (git measurement) | Position-3 row identity and form |

Dated tally: S1-S8 = 8 dated sources, all 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git49-verdict-wave5-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-verdict-wave5-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git49-verdict-wave5-ordering-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git49-verdict-wave5-ordering-1214.md`; the harness `opencode.json` edit is restored and never staged.

## FILES

studies/git49-verdict-wave5-ordering-1214.md (new, this file only)
