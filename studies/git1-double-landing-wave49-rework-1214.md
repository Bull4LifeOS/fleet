# SL-GOAL study: git1 double-landing wave49 rework paths and recovery cycle times (2026-12-15)

Slug: `git1-double-landing-wave49-rework-1214` · Seat: git1 · This row: `t_261215003715cd81f6` (SL-GOAL fill13 cycle467; filed 2026-12-15T00:37:15Z by row-id decode, tier D; allocation git1 double-landing-wave49-rework) · Study date: 2026-12-15

FILES: studies/git1-double-landing-wave49-rework-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first edit). It is not row work, is never staged or committed by this row, and is restored to HEAD before the final status read (same handling as `studies/git1-double-landing-wave43-rework-1214.md:7`, 2026-12-14, and the wave-49 siblings, 2026-12-15).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: for git1 in wave-49 of fill13 cycle467 (13 rows landed git at hub 2026-12-15T00:31:16-43Z on seats git1,8,11,12,13,14,15,16,17,18,19,20,31, proofs PASS), was it a double landing, what rework path followed (FIX rounds, carry/salvage, landed-but-blocked), what were the recovery cycle times (probe lag, refill-filed lag, refill-landed lag), and how do they compare to git1's measured waves — wave-3 double (pair gap 51 s), wave-8 single (negative control), wave-29 double (pair gap 36 s), wave-43 (unscanned at its own freeze, 2026-12-14)? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Reuse, do not rebuild. Wave-49 is measurable at tier M in this clone, unlike wave-43: the 13 landing commits are the HEAD-ancestry train `6a29207..9f8ddf0` (00:28:39-00:29:08Z, 29 s) preceding the tier-B hub window by bracket [128, 184] s, owned by `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md` (2026-12-15) and `studies/git20-pulse-release-outcomes-wave49-1214.md` (2026-12-15); the carry-not-double boundary (branch + land commit with identical patch-id/blob = one landing) is owned by `studies/git8-double-landing-wave47-rework-1214.md` (2026-12-15); the three-leg recovery reporting rule (probe / refill-filed / refill-landed with a `censored` marker, never `filed->landed`) is owned by `studies/git1-double-landing-wave43-rework-1214.md` (2026-12-14). Gap owned here: git1's own wave-49 verdict (single, not double), its rework path (landed-but-blocked, 0 in-clone FIX), and its three recovery legs against the W3/W8/W29 measured bands — plus a freeze 76 min later than the sibling freezes, at which git1's refill-landed leg is still censored while sibling refill rows have landed in waves 50/51.
- **DATA:** Measured 2026-12-15 in this worktree at freeze HEAD `0497e03` (committer 2026-12-14T20:43:42-05:00 = 2026-12-15T01:43:42Z) via stdlib `datetime` over `git log --all` / `git log HEAD` committer clocks (tier M), row-id filing decodes (tier D), and this row's brief (tier B: hub window 00:31:16-43Z, probe claimed15/todo24/blocked15, zero-open exactly the 13 cohort seats, doubles git2,3,9,10,21,24,27,34,40,42, blocked15 rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals, scoped landed >=1914 with 13 new since 2026-12-15T00:27:29Z). Per-row hub READY/FIX/claimed seconds are NIC (`burst/supervisor.py:102-106` drops event `at`), so FIX rounds are in-clone lower bounds and the probe lag is a bracket, never a point.
- **PLAN:** (1) confirm slug free and wave-49 absent from this seat's series (last git1 file is wave43, 2026-12-14); (2) reconstruct the 13-row cohort from the HEAD-ancestry train (seat match + [128, 184] s posting bracket), per-row naming counts in HEAD and in `--all` at this freeze; (3) price git1's three recovery legs with anchors named (commit / window-start / window-end) and a `censored` marker where no landing exists at freeze; (4) count FIX rounds and carry/salvage form for git1's row; (5) compare against W3/W8/W29/W43 legs and the wave-49 cohort rates (git20/git12/git11, 2026-12-15); (6) ranked recipe by deciding numbers; (7) brief CHECK + freshness + full suite via the checker sub-agent; (8) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; every lag carries its anchor and tier; censored legs marked `censored`, never read as zero or stall; `git status` shows only this study file as committed diff (the `opencode.json` harness edit is restored, never staged); full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-15). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

DECIDED (H05): a wave-49 landing is counted in HEAD ancestry only (tier M), never by `--all` naming count, because `--all` is ref-set-dependent (this clone reads 1 naming commit for 13/13 cohort rows at freeze `0497e03`; the git20 clone at freeze `9f8ddf0` read 2 for 9/13, all 9 patch-id/blob-identical carries — `studies/git20-pulse-release-outcomes-wave49-1214.md`, 2026-12-15). Git1 reads 1 under both ref sets, so its single verdict does not depend on the choice.

## Question

When git1 lands in wave-49 (2026-12-15, hub window 00:31:16-43Z), is it a double landing like waves 3 and 29, what rework path follows (FIX rounds, carry/salvage, blocked state), what are the recovery cycle times (probe lag, refill-filed lag, refill-landed lag), and how do they compare to git1's earlier measured waves? Which single reporting rule keeps a single first-try landing from being misread as a recovered seat when the seat is still blocked and its refill has not landed?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Freeze (tier M):** HEAD `0497e03`, committer 2026-12-15T01:43:42Z. All git times recomputed from git-clock committer times (offset -05:00 converted) at this freeze; commit times are never relabelled as hub times.
- **Wave-49 cohort (primary, n=13, tier M+B):** the 13 HEAD-ancestry commits `6a29207..9f8ddf0`, 00:28:39-00:29:08Z (29 s span, max gap 6 s), one per brief seat git1,8,11,12,13,14,15,16,17,18,19,20,31, matching the tier-B hub window 00:31:16-43Z (27 s) with any-pairing posting bracket [128, 184] s (`studies/git12-claimed-to-land-cycle-time-wave49b-1214.md`, 2026-12-15). Fields per row: filed (D, first 12 digits after `t_` as YYMMDDHHMMSS UTC), landing commit (M, HEAD ancestry), filed->commit age (D/M), naming counts in HEAD and in `--all` (M, reported separately), probe outcome (B: zero-open list and blocked-seat list from the brief).
- **Git1 wave-49 row (tier M/D/B):** `t_261215000822106624`, filed 2026-12-15T00:08:22Z (D), landing commit `1c0e005` 2026-12-15T00:28:40Z (M, SL-C CHECK form, `skills/superleader/references/loop.md`, 1 file, 5 insertions / 5 deletions), filed->commit 1218 s (20.30 min, cohort minimum). Previous git1 land `9998f5b` (SL-E CHECK, row `t_261214233816f201da`) at 00:13:43Z — 897 s before the wave-49 land, in an earlier sweep.
- **Refill legs (tier D/B/M):** this row `t_261215003715cd81f6` filed 2026-12-15T00:37:15Z (D) is git1's fill13 cycle467 refill (seat attribution by this brief, certain). Lags are reported against three named anchors — git commit (00:28:40Z), hub window start (00:31:16Z), hub window end (00:31:43Z) — never pooled. Refill-landed = first commit naming this row id in `--all`/`HEAD` at freeze; none exists, so the leg is `censored` with its censoring interval stated.
- **Comparator waves (tier M/B/D, from the git1 series, 2026-12-14):** W3 double (pair 51 s, probe 299 s, refill-filed 546 s, refill-landed 1773 s, FIX 0/2); W8 single control (probe [151, 201] s, refill-filed 434 s, refill-landed censored > 17111 s at its freeze then cleared 23481 s, FIX 0/1); W29 double (pair 36 s, probe/refill-filed 668 s, refill-landed censored > 5293 s at its freeze, FIX 0/2); W43 (hub legs 22:47:40-48:12Z on 2026-12-14 scoped unscanned at freeze `8c1347a`; its carrier commit `1d07ae7` at 23:44:42Z is in-clone at this freeze, but no hub leg is reconstructed here). All comparator legs are commit-anchored.
- **Rework rounds (tier M):** count of distinct commits naming each row id; >1 HEAD land = duplicate land, branch+land identical patch-id/blob = carry (`studies/git8-double-landing-wave47-rework-1214.md`, 2026-12-15). "0 FIX" is an in-clone lower bound: hub FIX notes are NIC (`burst/supervisor.py:102-106` drops event `at`).
- **Bands:** per wave for the measured git1 waves; wave-49 cohort rates (n=13) reported from the measured train; no rate pooled across clocks (tier B probe, tier D filing, tier M commit never added). Medians are ordinary medians of the stated n.

## Results

### 1. Wave-49 cohort shape and git1's place in it (tier M+B, measured this run)

| Measure | Value (2026-12-15) | Reading |
|---|---|---|
| Landing sweep (HEAD ancestry) | 13 commits, 00:28:39-00:29:08Z (29 s, max gap 6 s) | one pass, one row per seat |
| Hub window (B) | 00:31:16-43Z (27 s), proofs PASS | posting bracket vs sweep [128, 184] s |
| Git1 land | `1c0e005` 00:28:40Z, 2nd of 13 in sweep | filed->commit 1218 s = 20.30 min, cohort min (n=13) |
| Filed->commit, cohort | median 61.55 min, range 20.30-95.07 min (4.68x spread) | age does not order the pass |
| Duplicate HEAD lands (D in main) | 0/13 | no row landed twice in main |
| Git1 naming counts | HEAD 1, `--all` 1 (this clone); `--all` 1 (git20 clone, freeze `9f8ddf0`) | single under both ref sets |

Git1's wave-49 land is the **only non-study form** of the 13 (SL-C CHECK on `loop.md`, 5 ins / 5 del; the other 12 are 1-file study-form commits) and the fastest filed->commit leg (20.30 min, n=1 form, no form/speed claim). Git1 also landed `9998f5b` at 00:13:43Z, 897 s earlier — two git1 lands inside 15 min but in different sweeps, so **0 same-sweep doubles** for git1 in wave-49 (contrast W3 pair gap 51 s, W29 pair gap 36 s, both inside one pass).

### 2. Rework path for git1's wave-49 row (tier M+B)

| Path | Evidence (2026-12-15) | Verdict |
|---|---|---|
| FIX rounds reaching git | 1 commit names `t_261215000822106624` in `--all` and in HEAD | 0 in-clone (lower bound; hub FIX notes NIC) |
| Carry (branch + main, identical patch-id/blob) | none in either clone's ref set (naming = 1/1) | no carry; no salvage commit evidenced |
| Duplicate land | HEAD naming = 1 | not a double land |
| Landed-but-blocked (B) | git1 in both the zero-open 13-seat list and the blocked14 list at probe (tier B) | **B: landed, zero-open, still blocked** |

Cohort context (tier M+B, `studies/git20-pulse-release-outcomes-wave49-1214.md`, 2026-12-15): landed 13/13, recovered 8/13, landed-but-blocked 5/13 = 38.5% (git1, git13, git14, git16, git19 — the largest B count on the pulse slug since wave-7's 12/12), duplicate main lands 0/13. Git1 belongs to the B population, not the recovered one: **the rework after git1's first-try land is a blocked-seat state plus a refill row, not a FIX/re-READY loop** — the same shape as W3->rule-refinement and W29->censored-refill in the earlier waves, with the block added.

### 3. Recovery legs: git1 across waves (anchors named; censored marked)

| Wave | Form | Probe lag (commit-anchored) | Refill-filed lag | Refill-landed lag | FIX (in-clone) |
|---|---|---:|---:|---:|---:|
| W3 2026-12-14 | double, gap 51 s | 299 s (5.0 min) | 546 s (9.1 min) | 1773 s (29.6 min), cleared | 0/2 |
| W8 2026-12-14 | single, neg. control | [151, 201] s | 434 s (7.2 min) | censored > 17111 s -> cleared 23481 s (391.4 min) | 0/1 |
| W29 2026-12-14 | double, gap 36 s | 668 s (11.1 min) | 668 s (11.1 min) | censored > 5293 s at its freeze | 0/2 |
| **W49 git1 2026-12-15** | **single (0 same-sweep double)** | **bracket (156, 515] s — probe instant NIC** | **515 s commit-anchored; 359 s window-start; 332 s window-end** | **censored > 4502 s at freeze `0497e03` (commit->HEAD); > 3987 s (filed->HEAD)** | **0/1** |

Reading the wave-49 legs honestly:

- **Probe lag is a bracket, not a point.** The probe (tier B) found git1 zero-open and blocked after the land and at/before the refill filing batch, so commit-anchored the lag lies in (156, 515] s — 156 s is the commit->window-start posting leg, 515 s is the commit->refill-filing leg. It sits inside the measured-double probe range (299 / 668 s) without extending it.
- **Refill-filed lag depends on the anchor by 183 s.** Same leg, three anchors: 515 s (git commit), 359 s (hub window start), 332 s (hub window end). The commit-anchored 515 s is the only value comparable to W3/W8/W29 (546 / 434 / 668 s) and sits just under the doubles' filed median (607 s, n=2). The window-end 332 s matches the cohort present-batch median 343 s (n=9 of 13 present in the git20 clone, range 335-349 s, `studies/git20-pulse-release-outcomes-wave49-1214.md`, 2026-12-15); this clone's ref subset also carries the sibling refill `t_261215003716fb0e08` filed 00:37:16Z (333 s window-end anchor) — ref subsets differ by runner, so the two batches are never pooled.
- **Refill-landed is censored, and the censor is now informative.** At freeze `0497e03` (2026-12-15T01:43:42Z) no commit in `--all` names this row or any later git1 row: `1c0e005` is git1's newest commit in the clone. Sibling refill rows from the same fill13 batch landed in the wave-50 train (commits 01:28:40-01:28:53Z in HEAD) and wave-51b train, so git1's leg had not cleared > 4502 s (75.0 min) after its land while cohort siblings recovered inside that interval. That is debt under censoring (this row's own land is by construction future, as in W29), not a stall verdict — but it forbids reading the 515 s filed leg as "recovered".

Median context (commit-anchored, points only): measured doubles probe median 483.5 s (299 / 668, n=2), refill-filed median 607 s (546 / 668, n=2); git1 wave-49 refill-filed 515 s sits between the W8 control (434 s) and the W3 double (546 s). Filed->commit board age (20.30 min cohort-min for git1) prices none of the three recovery legs.

## Findings

1. **Wave-49 is not a double landing for git1: single land, 0 same-sweep doubles, 0 duplicate HEAD lands.** One commit (`1c0e005`, 00:28:40Z) names the row in HEAD and in `--all` under both clones' ref sets; git1's previous land was 897 s earlier in a different sweep. Against W3 (51 s pair) and W29 (36 s pair), wave-49 git1 is the negative-control shape (like W8's single), extended by a blocked outcome.
2. **Zero in-clone FIX rounds again — the rework is the blocked state, not a FIX loop.** 0/1 naming commits beyond the land; the visible post-land path is landed-but-blocked (B, tier B probe) plus refill filing. Hub FIX notes remain NIC, so 0 is a lower bound; no salvage/carry commit is evidenced for this row in either ref set (contrast wave-47's salvage share 2/5 = 40%, `studies/git8-double-landing-wave47-rework-1214.md`, 2026-12-15).
3. **The three recovery legs stay in their separate clocks and only the filed leg is a point.** Probe: bracket (156, 515] s. Refill-filed: 515 s commit-anchored (332 s window-end — the 183 s anchor spread is the posting bracket plus window width). Refill-landed: censored > 4502 s at freeze `0497e03`. Quoting any one leg as "the recovery cycle time" misstates the other two by up to 8.7x (515 vs > 4502 s).
4. **A censored refill-landed leg at a late freeze is stronger evidence than at filing+minutes, and still not a stall.** Wave-50/51 sibling lands cleared inside git1's censored interval, so git1's refill is the cohort's slowest to re-land at freeze — but this row is that refill in flight, exactly the W29/W8 censoring shape (W8 cleared at 23481 s). Mark `censored` with the interval; never zero, never "stalled".
5. **The cohort-minimum board age predicts nothing about recovery.** Git1 filed->commit 20.30 min (fastest of 13) yet lands in the B population (5/13) with the longest censored refill-landed leg measurable at freeze. Board age, landing order (2nd of 13), and form (only non-study land) each fail as recovery predictors on this n=1 seat read; the tier-B probe clearance decides.
6. **Method discrepancy priced, not hidden.** `studies/git11-claimed-to-land-cycle-time-wave49-1214.md` (2026-12-15) reports filed->commit 0/13 NIC because it searched only inside the hub window and read the 00:28:39-00:29:08Z batch as a different clock; the HEAD-ancestry reconstruction (git12/git20 and this file) recovers 13/13 with posting bracket [128, 184] s. Searching only inside the hub window discards the cohort — the load-bearing step is searching before the window.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report every seat-wave as three tier-labelled legs — probe (bracket if the instant is NIC), refill-filed (anchor named), refill-landed (instant or `censored >` interval) — plus the probe outcome class (recovered vs landed-but-blocked) taken from the next probe, never from the land itself. A single first-try land with 0 FIX is not a recovery.** | Git1 W49: single land 1/1, FIX 0/1 in-clone, outcome B (5/13 cohort); legs (156, 515] s / 515 s commit-anchored / censored > 4502 s at freeze `0497e03`. Collapsing them quotes one number spanning 515 to > 4502 s (8.7x). |
| 2 | **Count doubles and lands in HEAD ancestry only; report `--all` naming counts separately with the ref set named, because `--all` is runner-local.** | This clone: `--all` naming 1 for 13/13 cohort rows at freeze `0497e03`. Git20 clone at freeze `9f8ddf0`: 2 for 9/13, patch-id/blob identical 9/9 (carries). Git1 = 1 under both; HEAD naming = 1/13 everywhere. Counting `--all` invents 0-9 doubles depending on the runner. |
| 3 | **Price the non-FIX rework paths next to FIX rounds: carry/salvage commits and the landed-but-blocked state.** | W47 salvage 2/5 = 40% with FIX 0/5 (`studies/git8-double-landing-wave47-rework-1214.md`, 2026-12-15); W49 B 5/13 = 38.5% with D-in-main 0/13; git1 W49: no carry/salvage evidenced, B outcome, refill filed anyway (332 s window-end anchor). |
| 4 | **Name the anchor on every lag; convert before comparing (commit anchor for cross-wave legs, window anchor for cohort refill budgets).** | Git1 refill-filed = 515 s commit / 359 s window-start / 332 s window-end (spread 183 s = posting bracket [128, 184] s + 27 s window, widths dated 2026-12-15). Commit-anchored 515 s compares to W3 546 s / W8 434 s / W29 668 s; window-end 332 s compares to cohort median 343 s (n=9 present, git20 clone). |
| 5 (REJECTED) | **Read a first-try single land, a fast board age, or an early refill filing as "recovered" — or read a censored refill-landed leg as a stall.** | Git1 has all three surface wins (single 1/1, cohort-min age 20.30 min, filed leg 515 s < doubles median 607 s) and is still B with refill-landed censored > 4502 s at a freeze where wave-50/51 siblings landed. W8's identical shape cleared at 23481 s (`studies/git1-double-landing-wave43-rework-1214.md`, 2026-12-14): censored is debt, not a stall. |

Winner: rule 1, with rule 2 as its counting discipline. One tier-labelled three-leg line per seat-wave — probe bracket, filed leg with anchor, landed leg with censor marker, outcome class from the next probe — priced git1's wave-49 without inventing a probe instant, a FIX round, or a recovery the freeze does not carry.

Measurable check for the winner (DONE WHEN for its follow-up): at the next git1 observation, recompute from `git log HEAD`/`--all`: land naming count in HEAD, probe outcome class, refill-filed leg (both anchors), refill-landed leg or its censoring interval at that HEAD, and FIX/naming count — each tier-labelled; this file's W49 line must reproduce exactly (single 1/1, B, (156, 515] s / 515 s / censored > 4502 s at `0497e03`) until this row's landing commit clears the censored leg, at which point the resolving sha and recomputed lag replace the censor marker.

## Limits / unscanned scope

- **Hub seconds are NIC.** Per-row READY/FIX/claimed/LANDED instants and the probe second are not in this clone (`burst/supervisor.py:102-106` drops event `at`; claim POST at `:93-94` stamps nothing, re-read 2026-12-15). The probe lag is therefore a bracket (156, 515] s commit-anchored under the tier-B sequencing (probe after landing, at/before refill filing), not a measured point.
- **FIX rounds are in-clone lower bounds.** 0/1 means no second commit naming the row reached git at freeze `0497e03`; a hub FIX note that never reached git is invisible. The same bound applies to carry/salvage: none evidenced in either clone's refs, not proven absent hub-side.
- **Ref-set dependence is stated, not pooled.** `--all` naming counts differ between this clone (0/13 rows at 2 at freeze `0497e03`) and the git20 clone (9/13 at freeze `9f8ddf0`) because local branch/worktree refs are runner-local. HEAD-ancestry counts agree (1 per row everywhere). Git1's verdict is invariant (1 under both), quoted because it was checked both ways.
- **n = 1 seat for the wave-49 git1 legs; n = 13 for cohort rates.** Every git1 leg is a single-seat point or bracket; cohort rates (B 5/13, median filed leg 343 s n=9 present) are the git20 clone's tier-M/B join, cited not re-derived. Nothing here is a fleet rate.
- **Freeze-bound censoring.** "No git1 commit after `1c0e005`" is true at freeze `0497e03` (2026-12-15T01:43:42Z) in `--all`; this row's own landing commit will clear the censored leg after freeze by construction (the W29 shape, 2026-12-14). A git1 land under a different seat label would not be counted.
- **Comparator waves are cited, not re-measured.** W3/W8/W29 legs and W43's unscanned hub legs come from `studies/git1-double-landing-wave43-rework-1214.md` (2026-12-14) and its sources; W43's carrier `1d07ae7` (2026-12-14T23:44:42Z) is noted in-clone but its hub legs stay unscanned here. Wave-47/50/51 trains are cited for context (salvage, sibling refill clearing) via the git8/git20 studies and this run's `git log`, not re-priced per row.
- **Sibling facets are owned elsewhere (fill13 cycle467, 2026-12-15):** git8 double-landing second cohort, git11/git12 claimed->land, git13/git16/git19 blocked-seat recovery, git14 HELP-escape, git15/git18 claim-age, git17/git31 verdict clusters, git20 pulse outcomes. Their landed numbers supersede tier-B parts here when they land; this file owns only git1's wave-49 rework path and recovery legs.
- **Single-date study (2026-12-15).** All wave-49 instants are same-day; no cross-day claim is made beyond the cited 2026-12-14 comparators.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (`t_261215003715cd81f6`, SL-GOAL fill13 cycle467): 13 landings git1,8,11,12,13,14,15,16,17,18,19,20,31 at hub 2026-12-15T00:31:16-43Z, proofs PASS; probe claimed15/todo24/blocked15; zero-open those 13 seats; doubles git2,3,9,10,21,24,27,34,40,42; blocked15 rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals; scoped landed >=1914 (13 new since 2026-12-15T00:27:29Z) | 2026-12-15 | data (0 d) | Cohort row set, probe outcome classes, hub window, allocation |
| S2 | Measured this run at freeze HEAD `0497e03` (committer 2026-12-14T20:43:42-05:00 = 2026-12-15T01:43:42Z): 13 HEAD-ancestry commits 00:28:39-00:29:08Z (`49b5c05`, `1c0e005`, `c860111`, `0238d4d`, `25462c9`, `539a19d`, `fd426d9`, `0602af3`, `077e89b`, `03b1ba0`, `9dbed18`, `a765c03`, `9f8ddf0`), HEAD naming 1/13 each, `--all` naming 1/13 each in this clone; git1 `1c0e005` 00:28:40Z SL-C CHECK `loop.md` 1 file 5 ins/5 del; previous git1 land `9998f5b` 00:13:43Z (gap 897 s); no commit naming this row or any later git1 row in `--all` (refill-landed censored > 4502 s); rev-list `6a29207..9f8ddf0` = 13 | 2026-12-15 | tool (0 d) | All tier-M instants, legs, naming counts, censoring |
| S3 | Row-id decodes this run: git1 wave-49 row = 2026-12-15T00:08:22Z; this row = 2026-12-15T00:37:15Z; sibling refill `t_261215003716fb0e08` = 00:37:16Z; cohort filings 2026-12-14T22:53:56Z-2026-12-15T00:08:22Z | 2026-12-15 | tool (0 d) | Filed instants, refill-filed legs (332/359/515 s anchors) |
| S4 | `studies/git20-pulse-release-outcomes-wave49-1214.md` (2026-12-15): wave-49 landed-M 13/13, D-in-main 0/13, `--all` naming 2 for 9/13 (patch-id/blob identical 9/9 carries), recovered 8/13, B 5/13 (git1,13,14,16,19), refill median 343 s (n=9 of 13 present, range 335-349 s, window-end anchor), sweep 29 s, bracket [128, 184] s | 2026-12-15 | tool (0 d) | Cohort outcome classes, carry boundary in the git20 ref set, refill budget |
| S5 | `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md` (2026-12-15): HEAD-ancestry reconstruction, filed->commit median 61.55 min range 20.30-95.07 (n=13), git1 20.30 min cohort min, posting bracket [128, 184] s endpoints 155-157 s, off-mainline exclusions | 2026-12-15 | tool (0 d) | Cohort identification, board ages, bracket family |
| S6 | `studies/git11-claimed-to-land-cycle-time-wave49-1214.md` (2026-12-15): filed->commit 0/13 NIC under inside-window search, 0 commits in hub window, 00:28 batch read as predecessor clock | 2026-12-15 | tool (0 d) | Method discrepancy priced in Finding 6 |
| S7 | `studies/git1-double-landing-wave43-rework-1214.md` (2026-12-14): W3 probe 299 s / filed 546 s / landed 1773 s FIX 0/2; W8 probe [151, 201] s / filed 434 s / landed cleared 23481 s FIX 0/1; W29 probe+filed 668 s / landed censored > 5293 s FIX 0/2; W43 hub legs unscanned at freeze `8c1347a`; three-leg reporting rule | 2026-12-14 | tool (1 d) | Comparator legs, censor discipline, form of this file |
| S8 | `studies/git8-double-landing-wave47-rework-1214.md` (2026-12-15): carry = branch/salvage + land commit identical patch-id/blob (4/4), salvage 2/5 = 40%, FIX 0/5, refill batch [366, 425] s, floors 546 s / 470 s carried not extended | 2026-12-15 | tool (0 d) | Carry/salvage boundary, rework-path pricing |
| S9 | `burst/supervisor.py:93-94,102-106` (re-read 2026-12-15): claim POST stamps nothing; `notes_of` keeps `{by, note}`, drops event `at`; section shown in sibling studies (2026-12-15) | 2026-12-15 | tool (0 d) | NIC boundary for hub seconds; FIX lower-bound proof |
| S10 | `tools/study_freshness_check.py` (read 2026-12-15; `tools/` holds only this file, no `test_study_door.py`): dated-source age classes, 60-day tool / 2-year method | 2026-12-15 | tool (0 d) | Freshness validation, FIRST-GO substitute form |

Dated tally: S1-S10 = 10 dated sources, 2026-12-14 to 2026-12-15, inside the 60-day tool threshold at reference date 2026-12-15. Proven math (flagged, not counted): ordinary medians/ratios of stated n; lag arithmetic (1218 s filed->commit; 897 s inter-land gap; 332/359/515 s refill-filed anchors; 4502/3987 s censoring intervals; 29 s sweep; [128, 184] s bracket); stdlib `datetime` interval arithmetic; row-id decoding.

## CHECK

Brief CHECK: `test -f studies/git1-double-landing-wave49-rework-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-double-landing-wave49-rework-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git1-double-landing-wave49-rework-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git1-double-landing-wave49-rework-1214.md`; the harness `opencode.json` edit is pre-existing, restored to HEAD and never staged.

## FILES

studies/git1-double-landing-wave49-rework-1214.md (new, this file only)
