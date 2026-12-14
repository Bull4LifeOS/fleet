# SL-GOAL study: git8 double-landing wave43b rework paths and recovery cycle times (2026-12-14)

Slug: `git8-double-landing-wave43b-rework-1214` · Seat: git8 · This row: `t_26121422535231092f` (SL-GOAL fill15 cycle458; allocation git8 double-landing-wave43b-rework) · Date: 2026-12-14

FILES: studies/git8-double-landing-wave43b-rework-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first edit). It is not row work, is left untouched, and is not staged by this row (in-tree precedent `studies/git8-double-landing-wave37-rework-1214.md:7`, 2026-12-14).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: for the wave-43 (second cohort) landing of 2026-12-14 — the 15 rows the brief names landed git at hub 22:47:40-48:12Z (seats git1, 3, 4, 8, 10, 11, 18, 20, 21, 26, 30, 35, 39, 45, 48; 15 distinct seats; proofs PASS) — did any seat double-land, what rework paths followed (FIX rounds, patch-id carries, carrier forms on the pass rows; refill-and-reclaim legs for the emptied seats afterwards), what were the recovery cycle times, and how does a 15-seat single-cohort pass read against the measured doubles (2026-12-12, wave-3, wave-7, wave-29)? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations. Constraint: wave-43's landing commits are not in this freeze's HEAD history, so pass-internal measurement is tier-B/tier-D only; tier-M precedent comes from waves 37-39 already in tree at this freeze.
- **BEST:** Reuse, do not rebuild. The six-field double-landing reporting form, the tier labels and the pooled bands are owned by `studies/git8-double-landing-wave37-rework-1214.md` (2026-12-14), `studies/git1-double-landing-wave38-rework-1214.md` (2026-12-14) and `studies/git8-double-landing-wave39-rework-1214.md` (2026-12-14); the same-seat-double queue law and the carry-vs-double boundary by `studies/same-seat-double-landing-1210.md` (2026-12-10); the row-id decode by `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10); the "no double landing found" negative-control form by `studies/git34-double-landing-wave4-1214.md` (2026-12-14). Gaps only this file fills: (1) wave-43b is the first allocated double-landing wave whose pass-internal evidence is unavailable at freeze — nobody has priced a 15-row/15-seat pass as tier-B-only with NIC markers; (2) it extends the evening block past wave-39 with a tier-B row whose in-clone commits are pending; (3) it prices git8's refill-filed leg as a bracket [340, 372] s against the band floor 470 s.
- **DATA:** Measured 2026-12-14 in this worktree at freeze HEAD `8c1347a` (committer 2026-12-14T23:14:46Z). Tier B (this row's brief): hub LANDED window 22:47:40Z-22:48:12Z, the 15-seat list, proofs PASS. Tier D: this row's filing decode `t_26121422535231092f` -> 22:53:52Z (first 12 digits as YYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10). Tier M: wave-37 (`17cd0ff` 21:43:35Z), wave-38 (21:13:37-49Z) and wave-39 (`985c78b` 21:43:58Z) precedent recomputed at this freeze — all three in HEAD history. Tier NIC: wave-43 landing SHAs and per-row commit clocks (not reached at freeze), per-row hub READY/FIX/claimed/LANDED seconds (`burst/supervisor.py:102-106` `notes_of` drops event `at`), so FIX rounds are in-clone lower bounds and "0" never means "none occurred" for wave-43b — for wave-43b nothing is evidenced yet. n = 1 tier-B pass as the subject; every rate is a point or a labelled bracket, never a headline.
- **PLAN:** (1) freeze HEAD 8c1347a and confirm which wave commits are in history (waves 37-39 in; wave-43 out); (2) tabulate the wave-43b pass from the brief (tier B) with NIC markers where in-clone evidence is pending; (3) decode this row's filing instant (tier D) and price git8's refill-filed lag as a bracket against the band; (4) extend the evening-block table through wave-43b; (5) state rework paths as NIC (never invent 0 FIX rounds); (6) reconcile against the doubles' bands without extending them onto NIC seats; (7) ranked recipe by deciding numbers; (8) hand the brief CHECK, the freshness tool and the full suite to the checker sub-agent; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; every number traces to a tier label; `git status` shows only this study file as row work (the noted harness artifact aside); full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-14). The house substitute used here and by all sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

When the wave-43b burst-lander pass of 2026-12-14 lands 15 rows from 15 seats at hub 22:47:40-48:12Z (40 s window; proofs PASS), did any seat double-land, what rework paths followed — FIX rounds, patch-id carries, carrier forms on the pass rows, and refill-and-reclaim legs for the emptied seats — what were the recovery cycle times, and how does a 15-seat single-cohort pass read against the measured doubles (2026-12-12, wave-3, wave-7, wave-29)? Which single reporting rule keeps a wave whose in-clone evidence is pending from being misread as "the double series stopped being measured", keeps "no double evidenced" from being misread as "no double measured", and keeps a carry seat from being miscounted as a double?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git at this freeze, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone / not reached at freeze; censored = no resolving instant at freeze):

- **Freeze (tier M):** HEAD `8c1347a`, committer 2026-12-14T23:14:46Z. Recomputed this run: the most recent in-clone landing passes in HEAD history are wave-39 (21:43:50-58Z, `985c78b`), wave-38 (21:13:37-49Z) and wave-37 (20:43:35-40Z, `17cd0ff`/`42d770e`/`16bcf3d`), plus the unnumbered 21:13:46-49Z and 21:29:23Z passes. Wave-43's landing commits are NOT in HEAD history (they sit on branches not merged into this freeze) — every wave-43b pass-internal value below is tier B or tier D, never tier M.
- **Wave-43b pass W43b (tier B):** 15 rows, 15 seats — git1, git3, git4, git8, git10, git11, git18, git20, git21, git26, git30, git35, git39, git45, git48 — landed git at hub 22:47:40Z-22:48:12Z (40 s window, tier B, this row's brief), proofs PASS. The 15 seats are distinct, so the brief's seat list evidences 0 same-pass doubles; in-clone verification is NIC at freeze (no landing SHA reachable, per-row hub order inside the 40 s window not reconstructible). Wave id: brief-assigned "wave-43"; this row's allocation slug is "git8 double-landing-wave43b-rework" (wave43b = git8's wave-43 rework allocation); the engine wave id is NIC.
- **This row / git8 refill (tier D):** `t_26121422535231092f` decodes to filed 2026-12-14T22:53:52Z (first 12 digits `261214225352` as YYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10). It is git8's refill/rework row for wave-43b, filed after the pass window.
- **Sibling context (branch-only, NIC at freeze):** git10's wave-43 study row `t_261214225353c7e9f2` filed 22:53:53Z (commit `a30c75c`, 2026-12-14T23:31:30Z, not in HEAD history) and a wave-41 study commit (`864317b`, 2026-12-14T23:22:09Z) reporting 3 landings 22:13:38-48Z UTC, also not in HEAD history — cited as context, never pooled.
- **Rework rounds (tier M for precedent; NIC for wave-43b):** commits naming each row id in `git log --all` plus `git patch-id --stable` — for wave-43b no branch/land commit pair is reachable at freeze, so per-row FIX rounds and patch-id carries are NIC. "0 rounds" is never claimed for wave-43b; NIC is not zero. Measured precedent: W37 0/3 clean carries, W38 0/5 in-clone (+1 evidenced FIX round on git1's carry row via tier Mq), W39 0/4 clean carries including a measured rescue.
- **Recovery (tier D + B):** per emptied seat, the refill row and its filing decode; git8's refill row is this row (filed 22:53:52Z); git8's refill-filed lag is a bracket [340, 372] s because git8's in-pass land instant lies somewhere in [22:47:40Z, 22:48:12Z] and is not recoverable per-row at freeze; the fill-batch leg (last land -> first refill filed) is >= 340 s (last land <= 22:48:12Z, first refill filed 22:53:52Z). git8's own land leg is censored by construction (this study row's land does not exist inside the turn that wrote it).
- **Bands (carried, not rebuilt, never extended onto NIC seats):** doubles' filing-lag band [470, 592] s (n=5: W39 470 s, W38 473 s, W37 478 s, D3 546 s, D1 592 s; per `studies/git8-double-landing-wave39-rework-1214.md` and `studies/git1-double-landing-wave38-rework-1214.md`); doubles' landed-lag band [1773, 7100] s (points 1773 D3, 1789 W7, 2700 D1, 7100 W29 per `studies/git1-double-landing-wave29-rework-1214.md`; wave-38's study additionally prices git8's W37 clearing at 3618 s); hub offset brackets W37 [161, 172] s, W38 [141, 163] s, W39 [158, 174] s. Wave-43b's bracket [340, 372] s is recorded, not used to extend any band. No clock is pooled across tiers.

## Results

### 1. The wave-43b pass (tier B; tier-M internals NIC at freeze)

| Item | Value | Tier |
|---|---|---|
| Pass window (hub LANDED) | 22:47:40Z-22:48:12Z (40 s), 2026-12-14 | B |
| Rows | 15 | B |
| Seats | git1, git3, git4, git8, git10, git11, git18, git20, git21, git26, git30, git35, git39, git45, git48 — 15 distinct | B |
| Same-pass doubles | 0 evidenced by the seat list (no seat repeats); in-clone verification NIC | B |
| In-clone land commits / per-row commit clocks | none reached at freeze HEAD `8c1347a` | NIC |
| Per-row FIX rounds / patch-id carry / carrier form / board age | NIC at freeze — not measured, not zero | NIC |
| Proofs | PASS (per brief) | B |

Reading: wave-43b is an allocated, brief-evidenced pass whose in-clone evidence is pending at this freeze. It is not a measured "no double"; it is a "no double evidenced, verification pending".

### 2. This row / git8 refill (tier D, bracketed)

| Item | Value | Tier |
|---|---|---|
| This row | `t_26121422535231092f` (SL-GOAL fill15 cycle458) | D |
| Filed | 22:53:52Z (decode `261214225352` -> YYMMDDHHMMSS UTC) | D |
| Refill-filed lag, git8 per-seat | [340, 372] s — filed 22:53:52Z minus git8's in-pass land, which lies in [22:47:40Z, 22:48:12Z] | D+B bracket |
| Fill-batch leg | >= 340 s — first refill filed 22:53:52Z; pass's last land <= 22:48:12Z | D+B lower bound |
| git8 land leg (this study row's own land) | censored by construction | NIC |
| git8 in-pass land instant | in [22:47:40Z, 22:48:12Z]; exact instant NIC | B+NIC |

Against the band: the filing-lag band is [470, 592] s (n=5). git8's bracket [340, 372] s sits below the 470 s floor, but it is a bracket derived from an unknown in-pass land instant, so it is recorded here and is not used to extend the band. The same applies to the batch leg >= 340 s.

### 3. Evening block extended through wave-43b (tier M waves 29-39; tier B wave-43b)

| Wave (id) | Pass window | Rows | Seats | Same-pass doubles | Board ages (min) | Median |
|---|---|---:|---:|---|---|---:|
| 29 | 18:43:57-45:20Z | 6 | 5 | **git1 x2** | 138.0-390.6 | 322.5 |
| 30 | 18:58:45-59:07Z | 7 | 7 | 0 | 19.3-337.9 | 37.6 |
| 31 | 19:14:05-26Z | 8 | 8 | 0 | 53.2-333.6 | 213.7 |
| 32 | 19:29:15-38Z | 8 | 8 | 0 | 22.8-378.1 | 104.4 |
| 33 | 19:43:30-39Z | 4 | 4 | 0 | 36.6-82.4 | 36.8 |
| 34 | 19:58:27-31Z | 3 | 3 | 0 | 97.1-600.3 | 285.0 |
| 35 | 20:13:30-33Z | 3 | 3 | 0 | 39.9-485.6 | 125.4 |
| 36 | 20:28:49Z | 1 | 1 | 0 | 37.4 | 37.4 |
| 37 | 20:43:35-40Z | 3 | 3 | 0 | 96.8-124.0 | 107.2 |
| 38 | 21:13:37-49Z | 5 | 5 | 0 | 92.2-154.2 | 125.4 |
| 39 | 21:43:50-58Z | 4 | 4 | 0 | 52.3-576.1 | 168.7 |
| 43b (tier B) | 22:47:40-48:12Z hub | 15 | 15 | 0 evidenced | NIC | NIC |

Doubles: 1/10 measured evening passes (wave-29 only); 0/9 consecutive (waves 30-38) and 0/10 including wave-39. Wave-43b's 15 distinct seats evidence 0 doubles (tier B, in-clone unverified). Waves 40-42 are not anchored at this freeze (their evidence is on unreached branches; branch-only context only, not pooled).

### 4. Rework paths (wave-43b: NIC at freeze; precedent tier M)

| Item | Evidence |
|---|---|
| FIX rounds on the pass | NIC at freeze: no wave-43 landing commit is in HEAD history, so per-row FIX rounds cannot be counted. "0" is not claimed. Precedent: W37 0/3, W38 0/5 in-clone (+1 evidenced FIX round on git1's carry row via tier Mq), W39 0/4 — all clean carries. |
| Patch-id carry | NIC at freeze (no reachable branch/land commit pairs). |
| Carrier forms | NIC at freeze; this row's own carrier is this study. |
| Rescue events | none evidenced at freeze; NIC. |

### 5. Recovery cycle times (tier M commit + tier D filing + tier B window; censored legs marked)

| Seat | Pass land (B window) | Refill row (D) | Refill-filed lag | Land leg | Probe reading |
|---|---|---|---:|---|---|
| git8 | in [22:47:40Z, 22:48:12Z]; exact instant NIC | `t_26121422535231092f` (this row) filed 22:53:52Z | [340, 372] s bracket | censored by construction | this row's filing 22:53:52Z (tier D); wave-43 probe readings are not carried in the brief used here (tier B) |

No other seat's refill row is identifiable at freeze (row ids not in the brief; in-clone unreached) — all 14 other refill legs are NIC.

### 6. Censor ledger (every open or bracketed leg carried with its state)

| Censored/bracketed leg | State at freeze HEAD `8c1347a` |
|---|---|
| git8 W43b refill-filed leg | recorded as bracket [340, 372] s; not a point, not used to extend the band |
| git8 W43b land leg (this study row) | censored by construction |
| 14 other seats' refill rows | NIC (row ids unknown, in-clone unreached) |
| All 15 seats' FIX rounds / patch-id carries | NIC at freeze |
| W29/W7/D3/W1 cleared landed legs | 1773 / 1789 / 2700 / 7100 s (cited from the wave-29 study, not re-measured) |
| git8's W37 clearing | 3618 s (cited from the wave-38 study, not re-measured) |

## Findings

1. **Wave-43b: no double evidenced, verification pending.** 15 rows, 15 distinct seats, proofs PASS — the brief's seat list evidences 0 same-pass doubles. That is tier B, not a tier-M measurement: no wave-43 landing commit is in HEAD history at this freeze, so "no double evidenced" is not "no double measured", and the wave is not closed as "no double" without its censor-ledger line (Result 6).

2. **Wave-43b rework paths are unmeasured at freeze.** Per-row FIX rounds, patch-id carries and carrier forms are all NIC; nothing supports a "0/15 FIX rounds" claim for wave-43b. The measured comparator series reads W37 0/3, W38 0/5 (+1 evidenced FIX round on git1's carry row), W39 0/4 — clean carries throughout, and that series, not wave-43b, is what the bands are built from.

3. **git8's refill-filed leg is a bracket below the band floor.** [340, 372] s against the filing-lag band [470, 592] s (n=5); below the 470 s floor but bracketed because git8's in-pass land instant is unknown, so it is recorded and not used to extend the band. The fill-batch leg is >= 340 s.

4. **Wave-43b reads as a single-cohort pass, not a double.** One row per seat (15 distinct seats) against the doubles' definition (two rows of one seat inside one pass); no seat repeats evidenced. Against the evening block it extends the no-double streak only as a tier-B row: 0 evidenced doubles in waves 30-39 (tier M) plus 0 evidenced in wave-43b (tier B, unverified).

5. **The censor ledger is the accountable object.** Every wave-43b leg that cannot be resolved at freeze is carried as NIC or as a labelled bracket; none is zeroed, none is extended into a band, and none closes the wave.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report every allocated double-landing wave in six fields even when in-clone evidence is pending: pass shape (rows/seats/doubles evidenced), per-row cycles and board ages (point or NIC), FIX rounds and patch-id carry (point or NIC — never invent zero), filed-vs-land order, per-seat recovery legs with censors and brackets, and the cleared-censor ledger. Close a wave as "no double" only after in-clone verification; otherwise report "no double evidenced, verification pending".** | W43b: 15 rows / 15 distinct seats / 0 doubles evidenced (tier B); per-row FIX/patch-id/carrier all NIC at freeze; git8 refill-filed bracket [340, 372] s vs band floor 470 s ([470, 592] s, n=5); batch leg >= 340 s; bands held, not extended onto NIC seats. |
| 2 | **Count a double only as two rows of one seat inside one pass; 15 distinct seats is not a double, and a carry seat is not a double.** | W43b seat list has no repeats (tier B); measured doubles: wave-29 git1 x2 (18:44Z), the last same-pass double in the record; wave-3/2026-12-12 pairs are the comparator positives. |
| 3 | **Price rework by patch-id carry plus FIX evidence when available; NIC at freeze is not a FIX count of zero.** | W43b: all FIX/patch-id cells NIC; measured series W37 0/3, W38 0/5 (+1 evidenced on git1's carry), W39 0/4 with a measured rescue (git36's note `406cd6f`, land carried unchanged 468 s later). |
| 4 | **Keep the recovery legs per emptied seat, censor-mark the unknowns, flag brackets as brackets, and never extend the doubles' bands onto a no-data wave's seats.** | git8 W43b refill-filed [340, 372] s recorded, not band-extended; landed-lag band [1773, 7100] s untouched; offset brackets W37 [161, 172] s, W38 [141, 163] s, W39 [158, 174] s carried; W43b offset NIC. |
| 5 (REJECTED) | **Escalate a "missing double", extend the bands from brackets, reroute git8, or stop allocating double-landing studies because the streak is long.** | 0/9 consecutive evening no-double passes (waves 30-38, tier M), 0/10 including W39; W43b is tier-B-evidenced, not missing; scoped landed counters are tier-B lower bounds (">="), not measured values. |

Winner: rule 1. It costs one six-field line per allocated double-landing wave, keeps a pending-verification wave from being misread as a series that stopped being measured, keeps "evidenced" distinct from "measured", and keeps the censor ledger honest. Rules 2-4 supply the double/carry boundary, the rework pricing and the band discipline; rule 5 is the disqualified reading.

Measurable check for the winner (DONE WHEN for its follow-up): at the next allocated double-landing wave, the retro output prints the six fields for that wave and for every wave since wave-39, and (a) the per-row FIX/patch-id readings recompute from `git log --all` at that HEAD once wave-43's landing commits are reached, (b) git8's row `t_26121422535231092f` (filed 22:53:52Z) is recorded with its refill-filed bracket [340, 372] s resolved to a point when git8's in-pass land instant is known, and the bracket's position vs the 470 s floor is re-checked, (c) the 14 other seats' refill rows are recorded with resolving instants or continued censors, (d) wave-43b is closed as "no double" only with in-clone verification or left as "no double evidenced, verification pending", and (e) no band is extended onto wave-43b seats without a resolving instant — as the wave-43b numbers above recompute exactly at freeze HEAD `8c1347a` (2026-12-14T23:14:46Z).

## Limits / unscanned scope

- **Wave-43b is tier B + tier D at this freeze.** n = 1 pass with 15 rows / 15 seats evidenced by the brief; per-row commit clocks, FIX rounds, patch-ids, carrier forms and board ages are NIC (no wave-43 landing commit is in HEAD history `8c1347a`). Nothing in this file is a tier-M measurement of wave-43b itself; tier M is limited to waves 37-39 precedent already in tree at this freeze.
- **Hub instants are NIC.** Per-row hub READY/FIX/claimed/LANDED seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` drops event `at`); git8's in-pass land instant is unknown inside [22:47:40Z, 22:48:12Z], which is why its refill-filed lag is a bracket [340, 372] s, not a point.
- **Brackets are not band extensions.** git8's [340, 372] s and the batch leg >= 340 s sit below the [470, 592] s floor but are recorded only; they do not extend the filing-lag band, and no band value is applied to a wave-43b seat.
- **This row's own land leg is censored by construction**, and every other seat's refill row is NIC (row ids not in the brief; in-clone unreached).
- **Sibling context is branch-only and not pooled:** git10's wave-43 study row `t_261214225353c7e9f2` (filed 22:53:53Z, commit `a30c75c`, not in HEAD history) and the wave-41 study commit `864317b` (reporting 3 landings 22:13:38-48Z UTC, not in HEAD history) are cited as context only.
- **Wave ids are engine-assigned and only partly reconstructible.** "wave-43" is brief-assigned; this row's allocation slug is wave43b; the engine wave id is NIC. Waves 40-42 are not anchored at this freeze.
- **The landing queue carries no seat key** (`superleader/landing_queue.py:371,480`, enqueue and `pop(0)` dequeue), so queue vs seat debt attribution is NIC.
- **scoped landed counters are tier-B lower bounds** (">=" readings), never measured values, and are not pooled with git clocks.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill15 cycle458, allocation git8 double-landing-wave43b-rework): 15 rows landed git at 2026-12-14T22:47:40-48:12Z hub (seats git1, 3, 4, 8, 10, 11, 18, 20, 21, 26, 30, 35, 39, 45, 48; 15 distinct; proofs PASS); git8 is one of these seats | 2026-12-14 | tool (row brief) | Hub LANDED window, seat list, proofs, double evidence |
| S2 | `git log` recomputed this run at freeze HEAD `8c1347a` (committer 2026-12-14T23:14:46Z): waves 37-39 landing commits in HEAD history; wave-43 landing commits NOT in HEAD history (branches not merged into this freeze); most recent in-clone pass wave-39 21:43:50-58Z (`985c78b`) | 2026-12-14 | tool (git measurement) | Freeze provenance, tier-M scope, NIC determination for wave-43b |
| S3 | Row-id decode (tier D) computed this run: `t_26121422535231092f` -> filed 2026-12-14T22:53:52Z (first 12 digits `261214225352` as YYMMDDHHMMSS UTC); method `tests/test_fill23_claim_to_land_1210.py:145-151`, re-read 2026-12-14 | 2026-12-10 / 2026-12-14 | method | Tier-D filing instant, board-age basis |
| S4 | `studies/git8-double-landing-wave37-rework-1214.md` (2026-12-14): W37 pass 20:43:35-40Z, 0/3 FIX rounds, 3/3 patch-id carries, 478 s refill-filed leg, filing-lag band [546, 592] s (n=3), offset bracket [161, 172] s | 2026-12-14 | method | Precedent form and band anchors |
| S5 | `studies/git1-double-landing-wave38-rework-1214.md` (2026-12-14): W38 pass 21:13:37-49Z, 0/5 in-clone FIX rounds, +1 evidenced FIX round on git1's carry row (tier Mq), 473 s refill-filed leg, offset bracket [141, 163] s, censor clearings 7100 s (W29) and 3618 s (W37 git8) | 2026-12-14 | method | Precedent form, carry FIX round, band points |
| S6 | `studies/git8-double-landing-wave39-rework-1214.md` (2026-12-14): W39 pass 21:43:50-58Z, 0/4 FIX rounds, 4/4 patch-id carries, git36 rescue (note `406cd6f`, 468 s), 470 s refill-filed leg, filing-lag band [470, 592] s (n=5), offset bracket [158, 174] s | 2026-12-14 | method | Current band [470, 592] s, rescue reading |
| S7 | `studies/git1-double-landing-wave29-rework-1214.md` (2026-12-14): last same-pass double (git1 x2, 18:44Z), landed-lag band points 1773 (D3), 1789 (W7), 2700 (D1), 7100 (W29) -> [1773, 7100] s | 2026-12-14 | method | The double the series is measured against; landed-lag band |
| S8 | `studies/git34-double-landing-wave4-1214.md` (2026-12-14): "no double landing found" negative-control form and clock bands | 2026-12-14 | method | Negative-control precedent |
| S9 | `studies/same-seat-double-landing-1210.md` (2026-12-10): same-seat-double queue law; carry-vs-double boundary; the 1210 doubles git7 6 s / git47 40 s cited at second hand | 2026-12-10 | method | Double mechanics and carry boundary |
| S10 | Branch-only context (NIC at freeze, not pooled): git10's wave-43 study row `t_261214225353c7e9f2` filed 22:53:53Z (commit `a30c75c`, 2026-12-14T23:31:30Z); wave-41 study commit `864317b` (2026-12-14T23:22:09Z) reporting 3 landings 22:13:38-48Z UTC | 2026-12-14 | tool | Branch-only context showing work past wave-39; not in HEAD history |
| S11 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`) and `superleader/landing_queue.py:371,480` (enqueue / `pop(0)` dequeue), re-read 2026-12-14 | 2026-12-14 | tool | NIC proof for hub FIX/READY instants; queue carries no seat key |

Dated tally: S1-S11 = 11 dated sources, 2026-12-10 to 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git8-double-landing-wave43b-rework-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-double-landing-wave43b-rework-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git8-double-landing-wave43b-rework-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git8-double-landing-wave43b-rework-1214.md`; the harness `opencode.json` edit is pre-existing, left untouched and never staged.

## FILES

studies/git8-double-landing-wave43b-rework-1214.md (new, this file only)
