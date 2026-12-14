# git33 fix-landed-recovery-wave40 1214: FIX->LANDED recovery on the wave-40 cohort (7 rows, hub 2026-12-14T19:44:09Z-19:45:23Z)

Study date: 2026-12-14

Slug: `git33-fix-landed-recovery-wave40-1214` · Seat: git33 · This row: `t_261214221152beeea4` (SL-GOAL fill3 cycle454; filed 2026-12-14T22:11:52Z by row-id decode, tier D) · Scope: for the 7 rows that landed git in the wave-40 batch on 2026-12-14 (hub 2026-12-14T19:44:09Z-19:45:23Z; seats git15, git16, git17, git23, git26, git33, git36; proofs PASS), what FIX->LANDED recovery path did each take — how many FIX rounds are evidenced, where the time went leg by leg (FIX->re-READY vs re-READY->LANDED), what changed in each round, and which single rule should a lead apply next wave?

Gap-only vs siblings of this same fill (cycle454): git38 owns the verdict-cluster read of this same batch (`studies/git38-verdict-cluster-timing-wave40-1214.md`, 2026-12-14: burst span, inter-verdict gaps, hub/git clock displacement); this file owns the FIX->LANDED recovery path read and cites the batch definition instead of repeating it. git9 owns blocked-seat recovery outcomes wave-40 (HELP escape; study only). The probe's blocked list (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals) is cited, not edited.

FILES: studies/git33-fix-landed-recovery-wave40-1214.md (new, this file only)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row — the row is a study row, so the note lives on its only file)

- **ASKS:** One new file `studies/git33-fix-landed-recovery-wave40-1214.md` answering the fill3 cycle454 git33 allocation: FIX->LANDED recovery on the wave-40 cohort. Done-when: question; method (row sets + time fields, bands); results table (n + medians/rates); ranked recipe with deciding numbers; limits/unscanned scope; >=5 dated citations; full suite green; only this file in the committed diff.
- **BEST:** Reuse, do not rebuild. The wave-40 batch definition and its commit-quiet measurement come from git38's landed wave-40 study (commit c6df5cc, 2026-12-14). The carried recovery scales (wave-7/wave-13 FIX-recovery medians vs no-FIX, FIX->LANDED 1603 s) come from `studies/git32-fix-landed-recovery-wave27-1214.md` (2026-12-14); the ground-location rule from `studies/git33-fix-landed-recovery-wave30-1214.md` (2026-12-14); the zero-FIX comparator from `studies/git50-fix-to-landed-wave7b-1214.md` and `studies/git33-fix-landed-recovery-wave33-1214.md` (both 2026-12-14); the same-evening wave-39 zero-recovery read from commit 510d8fe (2026-12-14). Gap this file fills: no file has yet measured wave-40's per-row FIX->LANDED path; every leg is NIC in this clone, so the honest output is the censored read plus context bounds, not an invented median.
- **DATA:** Measured 2026-12-14 in this worktree. Set A (wave-40 cohort): n=7 rows, seats git15/16/17/23/26/33/36, hub window 2026-12-14T19:44:09Z-19:45:23Z (74 s span, proofs PASS) — tier B from this row's brief and git38's wave-40 study. Per-row hub FIX/READY/LANDED seconds are NIC (`burst/supervisor.py:102-106` `notes_of` keeps only `by`/`note` and drops event `at`, re-read this run). No commit object dated inside the window is reachable across all refs and dangling objects (`git log --all`, measured 2026-12-14): nearest commits 19:43:57Z before, 19:45:30Z after, ~74 s quiet span containing the whole window — so FIX rounds evidenced and every leg are not computable here, bounded only by zero visible landed commits. My own row `t_261214221152beeea4` decodes to filed 2026-12-14T22:11:52Z (tier D), after wave-40; git33's seat is one of the three replacement seats (git9,33,38) empty at probe with zero-open and no git landing since BASE; probe mix claimed47/todo0/blocked15; scoped landed >=1843. Context sets B-G: dated 2026-12-14 quoted carriers, never pooled with Set A.
- **PLAN:** (1) fix the wave-40 cohort from the brief + git38's study (tier B); (2) verify no wave-40 commit objects in-clone (tier M); (3) tabulate Set A as landed with all legs NIC; (4) carry Sets B-G as context bounds; (5) score a ranked recipe with deciding numbers; (6) checker sub-agent runs the brief CHECK + freshness + full suite; (7) commit only this file (pre-existing harness `opencode.json` edit never staged, never committed).
- **DONE-10/10:** this study exists; brief CHECK dated-count >= 5; question + method (row sets + time fields + bands) present; results table with n + medians/rates (NIC stated where a median cannot be computed); ranked recipe with deciding numbers; limits/unscanned scope stated; freshness exit 0; only this file in the committed diff; full suite green with the pass count on the RESULT line.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-14.

This study serves that goal through the leader's recovery rule: a lead who cannot tell a first-try landing from a FIX recovery misprices both the wait and the rework, and a lead who prices recovery by age or file count instead of by evidenced grounds routes the wrong rounds.

## Question

For the 7 rows that landed git in the wave-40 batch on 2026-12-14 (hub 2026-12-14T19:44:09Z-19:45:23Z, seats git15, git16, git17, git23, git26, git33, git36, proofs PASS), what FIX->LANDED recovery path did each take: how many FIX rounds are evidenced per row, how was elapsed time split between the seat leg and the land leg, what changed on each round — and which path feature, not file count and not age, decides whether the next wave's row enters recovery at all?

One-line answer: **Wave-40's per-row recovery path is censored, and that is the result.** Zero commit objects dated inside the 19:44:09-19:45:23Z window are reachable in this clone (all refs and dangling objects, measured 2026-12-14; nearest commits 19:43:57Z before and 19:45:30Z after) and hub FIX/READY/LANDED seconds are NIC, so rounds-to-land, FIX->re-READY and re-READY->LANDED medians for this cohort cannot be computed — "0 commits visible" bounds but does not prove 0 FIX rounds. The same evening's comparable reads are zero-recovery: wave-33 landed 19:45:45-52Z with 0/4 evidenced FIX rounds and a 126-142 s land leg (n=4, 2026-12-14), and wave-39 landed 21:46:36-44Z with 0/4 evidenced FIX markers and 4/4 first-try rows (n=4, 2026-12-14). Against every measured FIX-recovery family — wave-7 FIX recoveries median 10616.5 s (n=4, 9518-12872 s) and wave-13 median 13405 s (n=2, 12052-14938 s) filed->squash, vs no-FIX 2579 s (n=2, 1221-3937 s) and zero-FIX refills 1437 s (n=8, 1396-1451 s), a 4.1x-9.3x multiple on the medians (proven math on quoted medians) — the deciding feature is delivery form: the exact allocated FILES path as a plain-path token, one file, checks green before READY. Live re-measure 2026-12-14: `files_of` on the brief's prose FILES entry -> `['One']`, on the seat-prefixed entry -> `['git33']`, on a plain-path entry -> the exact path (`superleader/files_disjoint.py` `_clean_entry` first-token rule), so neither "One" nor "git33" names the allocated path. DECIDED: hold the zero-FIX delivery form next wave; if a FIX lands anyway, classify the ground at round 1 — in-diff grounds repair same-form, brief-parse grounds change form that same round — and apply the second-identical-ground stop-loss (ranked rules 1-3 below).

## Method

Row sets and time fields (all timestamps UTC; tiers M = measured in git this run, B = brief/landed-study relay, D = row-id decode, NIC = not in clone):

- **Set A — wave-40 cohort (tier B, n=7 rows, 2026-12-14).** The 7 rows landed git at hub 2026-12-14T19:44:09Z-19:45:23Z (74 s span, one cluster under the 120 s cluster break), seats git15, git16, git17, git23, git26, git33, git36, proofs PASS. Time fields: per-row `t(FIX)`, `t(READY)`, `t(LANDED)`, plus per-round builder commits. All per-row seconds are NIC in this clone (no wave-40 commit object dated inside the window reachable across all refs and dangling objects; `notes_of` drops event `at`), so no FIX->re-READY, re-READY->LANDED or FIX->LANDED leg is computed for this cohort and no median or rate is stated from it. FIX rounds evidenced: not computable; bounded only by zero visible landed commits inside the window. Landing window is the only interval on record (B).
- **Set B — context only, never pooled (wave-33, tier M+B, n=4 rows, 2026-12-14).** 4 rows landed 2026-12-14T19:45:45-52Z (22 s after wave-40's close), seats git15/16/20/33, 0/4 evidenced FIX rounds, one commit per row id, one file per landed diff, commit->LANDED bracket 126-142 s (midpoint median 134.0 s, D).
- **Set C — context only, never pooled (wave-39, tier M+B, n=4 rows, 2026-12-14).** 4 rows landed 2026-12-14T21:46:36-44Z, seats git8/31/36/41, proofs PASS, 0/4 evidenced FIX markers, 4/4 first-try rows, one commit per carrier branch, 4/4 patch-id carry; carrier->merge 157-468 s (median 197 s), merge->hub 165-166 s (bracket 158-174 s).
- **Set D — context only, never pooled (wave-30, tier B, n=5 allocated rows, 2026-12-12).** Landing window 2026-12-12T03:41:14Z-03:41:29Z; per-row FIX/READY/LANDED seconds NIC; commit->LANDED bracket 120-123 s (n=5, median 121 s, cited as timing context only).
- **Set E — context only, never pooled (FIX-recovery benchmarks, tier Mq/B, n per row, 2026-12-14).** Wave-7 FIX recoveries filed->squash median 10616.5 s (n=4, 9518-12872 s); wave-13 FIX recoveries median 13405 s (n=2, 12052-14938 s); wave-13 no-FIX filed->squash median 2579 s (n=2, 1221-3937 s); FIX->LANDED post-FIX passers median 1603 s (n=4, 1134-2010 s).
- **Set F — context only, never pooled (zero-FIX refills, tier B/M, n=8 rows, 2026-12-14).** Wave-7b fill18 refills: 0/8 FIX legs, filed->squash median 1437 s (1396-1451 s).
- **Set G — context only, never pooled (landing-quality denominators, tier B/M, 2026-12-14).** First-try 139/182 = 76.4%, send-back 43/182 = 23.6%, G1 outside-FILES 19/43 = 44.2% of send-backs; outside-FILES observable 0/70 = 0% across 70 wave landings (95% upper bound 4.3%, study-file cohorts 0/37).
- **Bands.** Rounds-to-land: 0 FIX vs >=1 FIX. Leg bands in seconds as tabled. Cluster rule: maximal run with successive gaps <=120 s (applies only where per-row times exist; here it bounds the aggregate 74 s window). Landed-only sets throughout: every rate is conditional on landing (see Limits).

## Results table (n + medians/rates)

### Set A — wave-40 cohort (tier B window only; legs NIC)

| Field | Value | Tier | Source |
|---|---|---:|---|
| n (rows) | 7 | B | brief + git38 wave-40 study |
| Seats | git15, git16, git17, git23, git26, git33, git36 | B | same |
| Hub window start | 2026-12-14T19:44:09Z | B | same |
| Hub window end | 2026-12-14T19:45:23Z | B | same |
| Hub span | 74 s | B | derived |
| Proofs | PASS | B | same |
| Cluster at <=120 s rule | 1 cluster, n=7, span 74 s | B+inference | aggregate window below break |
| Commits dated inside window | 0 | M | git log --all, all refs + dangling objects, 2026-12-14 |
| Nearest commit before | 19:43:57Z | M | same |
| Nearest commit after | 19:45:30Z | M | same |
| Quiet span containing window | ~74 s | M | same |
| FIX rounds evidenced per row | NIC | - | per-row hub seconds not in clone; no commit |
| FIX->re-READY (s per row) | NIC | - | not computable |
| re-READY->LANDED (s per row) | NIC | - | not computable |
| FIX->LANDED (s per row) | NIC | - | not computable |

Set A aggregates (n=7 rows): landing span 74 s; aggregate window rate ~1 landing per 10.6 s of window (D, window-level rate only, not a per-row rate); per-row FIX/READY/LANDED instants and round commits NIC, so no per-row median or rate is stated for this cohort. Any wave-40 per-row number quoted without a tier-M carrier commit or tier-B hub instant is invented and must not be used.

### Context (not pooled): evening zero-recovery reads

| Measure | n | Median | Range | Source (all 2026-12-14) |
|---|---:|---:|---:|---|
| Wave-33 evidenced FIX rounds | 0/4 rows | — | — | git33 wave-33 study, 19:45:45-52Z |
| Wave-33 commit->LANDED bracket | 4 rows | 134.0 s (midpoint) | 126-142 s | git33 wave-33 study |
| Wave-39 evidenced FIX markers | 0/4 rows | — | — | git36 wave-39 study, 21:46:36-44Z |
| Wave-39 first-try rows | 4/4 rows | — | — | git36 wave-39 study |
| Wave-39 carrier->merge | 4 rows | 197 s | 157-468 s | git36 wave-39 study |
| Wave-39 merge->hub | 4 rows | 165-166 s | bracket 158-174 s | git36 wave-39 study |
| Wave-30 commit->LANDED bracket | 5 rows | 121 s | 120-123 s | git33 wave-30 study |

### Context (not pooled): FIX cost scales against which wave-40 reads

| Measure | n | Median | Range | Source (all 2026-12-14) |
|---|---:|---:|---:|---|
| Filed->squash, wave-7 FIX recoveries | 4 rows | 10616.5 s | 9518-12872 s | git32 wave-27 cross-band |
| Filed->squash, wave-13 FIX recoveries | 2 rows | 13405 s | 12052-14938 s | git32 wave-27 cross-band |
| Filed->squash, wave-13 no-FIX | 2 rows | 2579 s | 1221-3937 s | git32 wave-27 cross-band |
| FIX->LANDED, post-FIX passers | 4 rows | 1603 s | 1134-2010 s | git47 carrier |
| Filed->squash, zero-FIX refills (wave-7b) | 8 rows | 1437 s | 1396-1451 s | git50 wave-7b study |
| FIX->re-READY (git47 carrier) | 4 rows | 911 s | — | quoted in git30 wave-7 / git32 wave-27 |
| First-try baseline | 139/182 = 76.4% | — | send-back 43/182 = 23.6% | git35 verify-fix-rate |
| G1 outside-FILES share of send-backs | 19/43 = 44.2% | — | G2 17/43 = 39.5% | git35 verify-fix-rate |
| Outside-FILES observable | 0/70 = 0% | — | 95% upper bound 4.3%; study cohorts 0/37 | tests/test_git30_file_outside_fixes_wave_1214 |

### Deciding contrasts (the path, joined)

1. **Wave-40 gives no per-row path data, and that is the finding.** Seven rows landed in a 74 s hub window, but zero commits are dated inside the window and every per-row FIX/READY/LANDED second is NIC, so the cohort's rounds-to-land and leg medians are censored. The honest output for wave-40 is the landing window plus the gap note, not an invented median; "0 commits visible" is a bound on evidence, not a proof of 0 FIX rounds.
2. **The evening's shape is zero-recovery.** Wave-33 (0/4 evidenced FIX, land leg 126-142 s) and wave-39 (0/4 evidenced FIX, 4/4 first-try, one commit per carrier branch) read the same way as the wave-7b zero-FIX refills (0/8, median 1437 s): rows that never draw a FIX land at the batch cadence. Nothing in wave-40's censored read contradicts this.
3. **The FIX, not the queue, is the dominant cost.** Every measured recovery family costs a median 10616.5 s (wave-7, n=4) / 13405 s (wave-13, n=2) filed->squash against no-FIX medians of 2579 s (wave-13, n=2) and 1437 s (wave-7b, n=8) — a 4.1x-9.3x multiple on the medians (proven math on quoted medians, any age). Keeping a row out of recovery is the single biggest saving a lead can price.
4. **Delivery form, not ground prevalence or file count, decides entry into recovery.** G1 outside-FILES is 44.2% of all send-backs (19/43, 2026-12-14) while study-file cohorts show 0/70 = 0% observable outside-FILES FIX (95% upper bound 4.3%); landed file count is constant 1 (wave-33 4/4, wave-39 4/4). The separable feature is whether the delivered path is the exact allocated FILES entry as a plain-path token — `files_of` returns `['One']` for prose and `['git33']` for the seat-prefixed entry, never the allocated path — with checks green before READY.
5. **Ground location decides the recovery path once a FIX is drawn (carried).** In-diff repairs land same-form; brief-parse grounds (allocated path absent from `files_of(brief FILES)`) redrew the identical ground r1-r3 (median same-form span 2982.5 s) and landed only at the form-change round (wave-30/wave-6 context, 2026-12-14). Wave-40 adds no contradicting evidence because its legs are NIC.

## Findings

F1. **Wave-40's recovery path is censored.** n=7 landed rows, hub window 19:44:09-19:45:23Z, but per-row FIX/READY/LANDED seconds and round commits are NIC; no leg median or rate is stated for this cohort.
F2. **Zero visible commits in the window is an evidence bound, not a path read.** No commit object dated 19:44:09Z-19:45:23Z is reachable (all refs + dangling objects; nearest commits 19:43:57Z before, 19:45:30Z after); the git clock is quiet across the window and cannot order landings.
F3. **The evening's comparable waves are zero-recovery.** Wave-33 0/4 evidenced FIX at 19:45:45-52Z (126-142 s land leg) and wave-39 0/4 evidenced FIX at 21:46:36-44Z (4/4 first-try) match the wave-7b zero-FIX refills (0/8, median 1437 s).
F4. **Fix cost dominates.** Recovery families median 10616.5-13405 s filed->squash (row spans 9518-14938 s) vs zero-FIX 1437 s / no-FIX 2579 s: a 4.1x-9.3x multiple on medians.
F5. **The deciding feature is delivery form.** Exact FILES path as plain token, one file, green pre-READY: outside-FILES observable 0/70 = 0% for study-file cohorts vs G1 = 19/43 = 44.2% of send-backs fleet-wide.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6/C14); **M** = measurable next wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Hold the zero-FIX delivery form: deliver exactly the allocated FILES entry as a plain-path token (for study rows: one file, `studies/git33-fix-landed-recovery-wave40-1214.md`), with checks green before the READY — never a deferred round that changes files after the READY.** Deciding numbers: wave-33 0/4 evidenced FIX, commit->LANDED 126-142 s (n=4); wave-39 0/4 evidenced FIX, 4/4 first-try, one commit per carrier branch (n=4); wave-7b zero-FIX refills 8/8, median 1437 s vs FIX-recovery families wave-7 10616.5 s (n=4) / wave-13 13405 s (n=2) filed->squash vs no-FIX 2579 s (n=2) — a 4.1x-9.3x multiple (proven math on quoted medians); outside-FILES observable 0/70 = 0%, study cohorts 0/37 (2026-12-14) vs G1 19/43 = 44.2% of send-backs. Falsifiable next wave: any direct-delivery study row lands after >=1 FIX with an outside-FILES ground. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **At the first FIX, classify the ground's location before touching content: if the flagged path is absent from `files_of(brief FILES)` (brief-parse ground), change delivery form that same round; if the fault is in the diff (conflict/stray file), repair same-form.** Deciding numbers: in-diff rows landed same-form 4/4 quoted in 1134-2010 s (wave-6 context, 2026-12-14); brief-parse rows redrew the identical ground r1-r3 (median same-form span 2982.5 s) and landed only at the form-change round 5/5; live re-measure 2026-12-14: `files_of` prose FILES -> `['One']`, seat-prefixed -> `['git33']`, plain path -> exact path; wave-40 adds no contradicting evidence (all legs NIC). | 5 | 5 | 5 | 4 | 4 | 23 |
| 3 | **Stop-loss at the second identical ground: a repeated verbatim FIX makes a form change mandatory — never a third same-form round; round counters key on ground identity, not round number.** Deciding numbers: 0/5 same-form redraws landed across r1-r3 while the form-change round landed 5/5 (wave-30 context, 2026-12-14); identical-form repeats PASS 0/8 vs form changes PASS 7/7 at median interval 1622 s (n=5, git47 carrier quoted 2026-12-14). Caps a missed round-1 diagnosis at one repeat (~1619 s median r1->r2) instead of two (~2982.5 s). | 5 | 5 | 4 | 4 | 4 | 22 |
| 4 | **Refresh a READY when main moves on the same file instead of letting it age in queue (K05); print recovery as rounds + two legs (FIX->re-READY, re-READY->LANDED), never one merged total.** Deciding numbers: git5 READY2 stood 1508 s and cost +3400 s for the extra cycle (2026-12-12, quoted in git33 wave-30); FIX->re-READY median 911 s vs FIX->LANDED median 1603 s (n=4 each, git47 carrier) — the legs differ ~2x, so a merged total misattributes both ways. Wave-40's per-row land instants stay NIC, so next wave types the path at the source. | 4 | 5 | 4 | 4 | 4 | 21 |
| 5 (REJECTED) | **Screen recovery by filed age, dated-line density or file count.** Deciding numbers against: 4/5 filed->squash ages 9944-11674 s sit inside wave-7's FIX band 9518-12872 s with zero own-row FIX markers (git30 wave-20 trap, 2026-12-14); FIX-band dated-line median 76 exceeds PASS-band 54 (git31, quoted 2026-12-14); landed file count is constant 1 (wave-33 4/4, wave-39 4/4). None separates a landing round from a redraw. | 1 | 2 | 5 | 5 | 1 | 14 |

Arithmetic (G,M,D,C,N; max 25): rule 1 = 5+5+5+4+5 = 24. Rule 2 = 5+5+5+4+4 = 23. Rule 3 = 5+5+4+4+4 = 22. Rule 4 = 4+5+4+4+4 = 21. Rule 5 = 1+2+5+5+1 = 14.

**Winner: rule 1 — hold the zero-FIX delivery form.** It is the only rule that keeps the row out of recovery before any time is spent: wave-33's and wave-39's zero-FIX evening batches land at a ~126-142 s / 165-166 s land leg, while every measured entry into recovery costs a median 10616.5-13405 s filed->squash. Rule 2 caps the cost of a missed delivery form at one classified round; rule 3 caps a missed classification at one repeat; rule 4 stops READY ageing from silently adding a round; rule 5 is rejected on the numbers above, in all three variants.

### First executable step (this wake, no code change)

This row's one-line answer carries the DECIDED line for rule 1 (H05). Next wave's landing print should record per row: allocated FILES entry as parsed (`files_of`), landed file count, FIX rounds evidenced (or NIC), commit->LANDED bracket — the four fields that make rule 1 falsifiable without a board export.

### Measurable check (falsifier for the next wave)

Rule 1 predicts: (a) direct-delivery study rows land with 0 FIX rounds evidenced and a commit->LANDED bracket inside the zero-FIX band (~120-145 s); (b) any FIX round's ground is classifiable in-clone from the carrier's own FIX quote as in-diff or brief-parse; (c) no wave-41 study row's landed diff names a path outside its brief's FILES. Falsifiers: a direct-delivery study row lands only after a form change (rule 1's form claim fails); a row draws >=2 FIX rounds with the identical ground (rule 3's stop-loss was not applied); the zero-FIX land leg drifts past ~145 s (re-measure, do not assume).

## Limits and unscanned scope

- **No board export in this clone.** Hub note streams keep only `by`/`note` (`burst/supervisor.py:102-106`, `notes_of` drops event `at`, re-read 2026-12-14); per-row hub FIX/READY/LANDED instants for wave-40 are therefore NIC, never estimated.
- **No wave-40 commit is reachable in this clone.** `git log --all` across all refs and dangling objects (measured 2026-12-14) returns no commit dated 19:44:09Z-19:45:23Z; nearest commits 19:43:57Z before, 19:45:30Z after — the git clock is quiet across the whole window, so committer order cannot proxy landed order and "0 commits visible" bounds but does not prove 0 FIX rounds.
- **The cluster read is aggregate-only.** The 74 s span / n=7 / one-cluster inference comes from the tier-B window; the gap list, median/max gap, max-gap position, CV and condensation are all NIC (compare wave-7, where per-row git times were available).
- **Context sets are not pooled.** Sets B-G describe their own cohorts; their medians bound, they do not estimate, wave-40. Small-n bands (wave-13 n=2) are points, never rates.
- **Landed-only conditioning.** Rows that drew a FIX and had not landed at the freeze contribute no path; the probe's blocked seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42, HELP originals) are a later seat state, cited and never edited; git9 owns blocked-seat recovery wave-40.
- **Small, selected n.** n=7 is one cohort on one date (2026-12-14); no fleet rate is stated from it. Scoped landed >=1843 (brief) is a fleet-wide count this study does not recompute.
- **git33's own wave-40 row.** Git33's seat membership in the cohort comes from git38's wave-40 study (tier B); its per-row instants are NIC in this clone, consistent with this study's censored read. This row itself (`t_261214221152beeea4`, filed 22:11:52Z) is after wave-40 and contributes no wave-40 leg.
- Fleet repo only; this round one study file, no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill3 cycle454): git33 fix-landed-recovery-wave40 allocation; probe claimed47/todo0/blocked15, zero-open git9/33/38, scoped landed >=1843 | 2026-12-14 | data (0d) | Set A framing, probe state |
| S2 | `studies/git38-verdict-cluster-timing-wave40-1214.md` (commit c6df5cc, 2026-12-14): wave-40 batch 7 landings git at hub 19:44:09-19:45:23Z, seats git15/16/17/23/26/33/36, proofs PASS, 74 s span; no wave-40 commit reachable, nearest commits 19:43:57Z before / 19:45:30Z after | 2026-12-14 | tool/data (board relay + git) | Set A row set, hub window, commit-quiet measurement |
| S3 | `studies/git33-fix-landed-recovery-wave33-1214.md` (2026-12-14): wave-33 4 rows landed 19:45:45-52Z, 0/4 evidenced FIX rounds, commit->LANDED bracket 126-142 s | 2026-12-14 | tool (0d) | Set B context, evening zero-recovery read |
| S4 | `studies/git36-fix-to-landed-wave39-1214.md` (commit 510d8fe, 2026-12-14; read via git show, not in this worktree): wave-39 4 landings at 21:46:36-44Z, seats git8/31/36/41, proofs PASS, 0/4 evidenced FIX markers, 4/4 first-try, carrier->merge 157-468 s median 197 s, merge->hub 165-166 s | 2026-12-14 | tool/data (git) | Set C context |
| S5 | `studies/git33-fix-landed-recovery-wave30-1214.md` (2026-12-14): wave-30 5 allocated rows landed 03:41:14-29Z, legs NIC, commit->LANDED bracket 120-123 s (n=5, median 121 s); ground-location rule carried | 2026-12-14 | tool (0d) | Set D context, rule 2 deciders |
| S6 | `studies/git32-fix-landed-recovery-wave27-1214.md` (2026-12-14): cross-band FIX-recovery medians wave-7 10616.5 s (n=4, 9518-12872 s) / wave-13 13405 s (n=2, 12052-14938 s) vs no-FIX 2579 s (n=2, 1221-3937 s); FIX->LANDED 1603 s (n=4, 1134-2010 s); same-form repeats 0/5 landings | 2026-12-14 | tool (0d) | Set E context, deciding ratios |
| S7 | `studies/git50-fix-to-landed-wave7b-1214.md` (2026-12-14): wave-7b fill18 refills 0/8 FIX legs, filed->squash median 1437 s (1396-1451 s) | 2026-12-14 | tool (0d) | Set F context, zero-FIX cost |
| S8 | `studies/git35-verify-fix-rate-1214.md` (2026-12-14): first-try 139/182 = 76.4%, send-back 43/182 = 23.6%, G1 outside-FILES 19/43 = 44.2% of send-backs | 2026-12-14 | tool (0d) | Set G denominators |
| S9 | `tests/test_git30_file_outside_fixes_wave_1214.py` (2026-12-14): outside-FILES observable 0/70 = 0%, 95% upper bound 4.3%, study cohorts 0/37; `files_of` re-measured: prose -> `['One']`, seat-prefixed -> `['git30']`, plain path -> exact path | 2026-12-14 | tool (0d) | Delivery-form contrast, ground-location test |
| S10 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`; tool files last changed 2026-12-12); `superleader/files_disjoint.py` (`_clean_entry` first-token rule, last changed 2026-12-12); `tools/study_freshness_check.py` (60d/2y thresholds, last changed 2026-12-11) | 2026-12-11 to 2026-12-12 | tool/method | NIC boundary, freshness |

Dated tally: S1-S10 = 10 dated sources, all inside thresholds at reference 2026-12-14 (oldest tool source 2026-12-11, 3 days). Proven math (flagged, not counted): medians vs medians 10616.5/2579 ≈ 4.1x, 13405/2579 ≈ 5.2x, 10616.5/1437 ≈ 7.4x, 13405/1437 ≈ 9.3x; window rate 74 s / 7 ≈ 10.6 s per landing — recomputed where quoted, and none computed for a wave-40 leg (all NIC).

## FILES

studies/git33-fix-landed-recovery-wave40-1214.md (new, this file only)

## CHECK

Brief CHECK: `test -f studies/git33-fix-landed-recovery-wave40-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-fix-landed-recovery-wave40-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git33-fix-landed-recovery-wave40-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file (the pre-existing harness `opencode.json` edit is left unstaged and will be restored to HEAD before commit, never committed).
