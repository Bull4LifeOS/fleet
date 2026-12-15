# SL-GOAL study: git1 double-landing wave61 rework paths and recovery cycle times — slice batch 15 = probe zero-open 15, 0 duplicate HEAD lands, git1 refill-filed 823 s squash-anchored, landed leg censored > 979 s (2026-12-15)

Slug: `git1-double-landing-wave61-rework-1214` · Seat: git1 · This row: `t_261215032746b81ba3` (SL-GOAL fill15 cycle483; allocation git1 double-landing-wave61-rework; filed 2026-12-15T03:27:46Z by row-id decode, tier D) · Study date: 2026-12-15

FILES: studies/git1-double-landing-wave61-rework-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first action, measured 2026-12-15). It is not row work, is never staged or committed by this row, and is restored to HEAD before the final status read (same handling as `studies/git1-double-landing-wave56-rework-1214.md:7`, 2026-12-15).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: for git1 in wave-61 of fill15 cycle483 (probe tier B 2026-12-15: claimed32/todo9/blocked15, zero-open exactly git1,4,5,6,7,9,31,32,33,34,35,37,38,40,48; seats emptied by routing-out/lease-expiry with no git landing since BASE; scoped landed >=2043), was it a double landing, what rework path followed (FIX rounds, carry/salvage, commit-in-train, blocked state), what were the recovery cycle times (probe lag, refill-filed lag, refill-landed lag), and how do they compare to git1's measured waves W3/W8/W29/W49/W56 (2026-12-14 / 2026-12-15)? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Reuse, do not rebuild. Git1's three-leg reporting rule (probe / refill-filed with named anchor / refill-landed with `censored` marker) and TWO outcome classes (hub-landed vs commit-in-train-only, blocked vs not) are owned by `studies/git1-double-landing-wave56-rework-1214.md` (2026-12-15); the carry-not-double boundary (branch + land identical patch-id/blob = one landing) by `studies/git8-double-landing-wave47-rework-1214.md` (2026-12-15); the three-nested-sets-never-merged discipline (git train / brief cohort / slice) by `studies/git8-double-landing-wave60-rework-1214.md` (2026-12-15). Gap owned here: wave-61 has no git train in this clone at freeze — the 15 emptied seats match, seat-for-seat, the preceding HEAD squash batch 2026-12-15T03:13:53-03:14:20Z, and git1's W56 censored refill leg clears inside that batch. That zero-new-land shape (not W56's commit-in-train-without-hub-land) is new.
- **DATA:** Measured 2026-12-15 in this worktree at freeze HEAD `535812e` (committer 2026-12-14T22:44:05-05:00 = 2026-12-15T03:44:05Z) via stdlib `datetime` over `git log HEAD` / `git log --all` committer clocks (tier M; HEAD 2724 commits, `--all` 3274), row-id filing decodes (tier D, first 12 digits after `t_` as YYMMDDHHMMSS UTC), `git for-each-ref refs/heads/burst/` + `git fsck --unreachable` (empty), and this row's brief (tier B: probe counts/lists above, blocked15 rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals — cite only, sibling-owned; scoped landed >=2043). Per-row hub READY/FIX/claimed/LANDED seconds are NIC (`burst/supervisor.py:102-106` drops event `at`), so FIX rounds are in-clone lower bounds and the probe lag is a bracket, never a point.
- **PLAN:** (1) confirm slug free (no `*wave61*` study in clone, measured 2026-12-15); (2) reconcile the tier-B zero-open 15 against HEAD ancestry set-wise: isolate the 03:13:53-03:14:20Z batch, count slice-seat commits after it to freeze, per-row HEAD/`--all` naming counts; (3) price git1's three legs on the squash-commit anchor (`f94c3c8` 03:14:03Z) with a `censored` refill-landed leg; (4) verify the W56 censor clears (filed->landed 2780 s); (5) compare legs to W3/W8/W29/W49/W56 without pooling anchors; (6) ranked recipe by deciding numbers; (7) brief CHECK + freshness + full suite via the checker sub-agent; (8) restore the harness `opencode.json` edit, commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; every lag carries its anchor and tier; censored legs marked `censored`, never read as zero or stall; `git status` shows only this study file; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-15). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

DECIDED (H05): report three sets and never merge them — probe zero-open slice 15 (tier B), HEAD squash batch 15 (tier M), post-batch window to freeze (tier M). Equality of the first two is a measured set fact (§1), not an assumption. A double landing counts only as two HEAD land commits naming one row, or two rows of one seat in one batch (boundary owned by `studies/git8-double-landing-wave60-rework-1214.md`, 2026-12-15). The probe "doubles" list is quoted as a list fact only, never as double-landings: its semantics are undefined in-clone.

## Question

When git1 is zero-open at the wave-61 probe (2026-12-15, tier B) with no git landing since BASE — its last landing being commit `f94c3c8` in the 03:13:53-03:14:20Z squash batch — is that a double landing, what rework path follows (FIX rounds, carry/salvage, blocked state, routing-out/lease-expiry emptying), what are the recovery cycle times (probe lag, refill-filed lag, refill-landed lag), and how do they compare to git1's earlier measured waves? Which single reporting rule keeps a zero-land emptied seat from being misread as a double landing, a recovery, or a stall?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Freeze (tier M):** HEAD `535812e`, committer 2026-12-15T03:44:05Z. All git times recomputed from committer clocks (offset -05:00 converted) at this freeze; squash-commit times are never relabelled as hub times, and the anchor is named `squash-commit` wherever used.
- **Wave-61 probe slice (tier B):** zero-open git1,4,5,6,7,9,31,32,33,34,35,37,38,40,48 (15 seats, emptied by routing-out/lease-expiry, no git landing since BASE); probe claimed32/todo9/blocked15; doubles list git2,10,13,14,16,17,18,19,20,21,24,27,36,39,42; blocked15 rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals (cite only); scoped landed >=2043 (tier B, semantics of the increment vs wave-60's >=2034 on 2026-12-15 not priced here).
- **Slice batch (tier M, measured this run):** the contiguous HEAD-ancestry cluster 2026-12-15T03:13:53-03:14:20Z (27 s span, 15 commits, 15 distinct seats), preceded by a 288 s gap (Feed freeze `4379a4c` 03:09:05Z) and followed by an 875 s gap to the next commit (03:28:55Z). Set equality with the tier-B slice verified row by row (§1). Fields per row: filed (D), landing commit + clock (M), filed->commit age (D/M), naming counts in HEAD and in `--all` (M, reported separately).
- **Post-batch window (tier M):** 22 commits 03:28:55-03:44:05Z to freeze (the wave-60 squash groups, seats git36,10,3,39,18,8,20,2,16,14,13,19,11,15,12,39,17,19,36,18,17,20 in commit order) — slice-seat membership counted, never assumed from the brief.
- **Git1 legs (tier M/D/B):** last land `f94c3c8` 2026-12-15T03:14:03Z (M, row `t_261215022743fe67e5`, filed 2026-12-15T02:27:43Z D); this row `t_261215032746b81ba3` filed 2026-12-15T03:27:46Z (D). Lags are reported against the named squash-commit anchor (03:14:03Z); no hub window for this batch exists in the brief, so no window anchor is priced (NIC, not zero).
- **Comparator waves (tier M/B/D, from the git1 series):** W3 double 2026-12-14 (pair 51 s, probe 299 s, refill-filed 546 s, refill-landed 1773 s, FIX 0/2); W8 single control 2026-12-14 (probe [151, 201] s, refill-filed 434 s, landed cleared 23481 s, FIX 0/1); W29 double 2026-12-14 (pair 36 s, probe/refill-filed 668 s, landed censored > 5293 s at freeze, FIX 0/2); W49 single landed-but-blocked 2026-12-15 (probe bracket (156, 515] s, refill-filed 515 s, landed censored > 4502 s at freeze, FIX 0/1); W56 single-in-train routing-out 2026-12-15 (probe bracket (167, 783] s, refill-filed 783 s commit-anchored, landed censored > 1490 s at freeze `59f18ce`, FIX 0/1). Sources: `studies/git1-double-landing-wave43-rework-1214.md` (2026-12-14), `studies/git1-double-landing-wave49-rework-1214.md` (2026-12-15), `studies/git1-double-landing-wave56-rework-1214.md` (2026-12-15).
- **Rework rounds (tier M):** count of distinct commits naming each row id; >1 HEAD land = duplicate land, branch+land identical patch-id/blob = carry (`studies/git8-double-landing-wave47-rework-1214.md`, 2026-12-15). "0 FIX" is an in-clone lower bound: hub FIX notes are NIC (`burst/supervisor.py:102-106` drops event `at`, re-read 2026-12-15).
- **Bands:** board-age A<20, B20-60, C60-120, D120-200, E>=200 min (house form); refill-filed series bands carried from the git8 series ([470, 592] s n=5; doubles floor [546, 592] s n=3 — context only, git1 legs are priced against the git1 series). No clock is pooled across tiers.

## Results

### 1. Slice = batch (set-verified), and zero slice lands after it (tier B join tier M, measured this run)

| Measure | Value (2026-12-15) | Reading |
|---|---|---|
| Probe zero-open slice (B) | 15 seats: git1,4,5,6,7,9,31,32,33,34,35,37,38,40,48 | emptied by routing-out/lease-expiry, no landing since BASE |
| HEAD squash batch (M) | 15 commits, 03:13:53-03:14:20Z (27 s), 15 distinct seats | set-identical to the slice (checked row by row, §2) |
| Same-batch doubles (seat repeats) | 0/15 tier M; 0/15 tier B (slice list distinct) | — |
| Duplicate HEAD lands (batch rows) | 0/15 — HEAD naming = 1 and `--all` naming = 1 for every batch row | no row landed twice in either ref set |
| Slice-seat commits after batch, to freeze `535812e` | 0/15 in 22 post-batch commits (03:28:55-03:44:05Z) | wave-61 has no git train for this slice in clone |
| Filed->commit age, batch | median 2768 s (46.13 min), range 2172-2783 s (n=15); bands A/B/C/D/E = 0/15/0/0/0 | two filing sub-batches (02:27:43-02:28:08Z, 02:37:31-02:37:43Z) drive the range |

The wave-61 slice is **not** a wave-61 landing train in this clone: it is the preceding batch's seat set, empty at probe, with zero new lands to freeze. Any "wave-61 double landing" claim for these seats would need a second HEAD land that does not exist here (0/15 tier M) and is not on the brief's doubles list either (slice ∩ doubles = {} tier B join). Probe-doubles semantics remain undefined in-clone (priced as unscanned scope, not reinterpreted); for context the doubles list intersects the wave-60 cohort in 12 seats (git2,10,13,14,16,17,18,19,20,36,39,42), and git10 was a measured carry, not a double, on 2026-12-15 (`studies/git8-double-landing-wave60-rework-1214.md`).

### 2. Per-row landing and rework path, slice batch (tier M + tier D)

| Seat | Row id (filed, D) | Land commit (M) | HEAD / `--all` naming | Age (s) |
|---|---|---|---:|---:|
| git5 | `t_261215022746784fc2` (02:27:46Z) | `1437729` 03:13:53Z | 1 / 1 | 2767 |
| git48 | `t_2612150237433c1d29` (02:37:43Z) | `90ce72d` 03:13:55Z | 1 / 1 | 2172 |
| git7 | `t_2612150227498a52d0` (02:27:49Z) | `d129f04` 03:13:57Z | 1 / 1 | 2768 |
| git6 | `t_26121502274722b968` (02:27:47Z) | `7496226` 03:13:59Z | 1 / 1 | 2772 |
| git31 | `t_261215023731b0ead8` (02:37:31Z) | `5775dcf` 03:14:01Z | 1 / 1 | 2190 |
| **git1** | **`t_261215022743fe67e5` (02:27:43Z)** | **`f94c3c8` 03:14:03Z** | **1 / 1** | **2780** |
| git40 | `t_261215022808775cfb` (02:28:08Z) | `50d1aca` 03:14:05Z | 1 / 1 | 2757 |
| git4 | `t_261215022744d85a38` (02:27:44Z) | `05782fa` 03:14:07Z | 1 / 1 | 2783 |
| git9 | `t_261215022753a8ce55` (02:27:53Z) | `60bf05a` 03:14:09Z | 1 / 1 | 2776 |
| git32 | `t_261215022801771c45` (02:28:01Z) | `e981781` 03:14:11Z | 1 / 1 | 2770 |
| git33 | `t_261215023733547f75` (02:37:33Z) | `df8e8be` 03:14:13Z | 1 / 1 | 2200 |
| git37 | `t_2612150237360966dd` (02:37:36Z) | `b006d89` 03:14:15Z | 1 / 1 | 2199 |
| git34 | `t_2612150228034a8cad` (02:28:03Z) | `1061ad0` 03:14:16Z | 1 / 1 | 2773 |
| git38 | `t_26121502373893a8ea` (02:37:38Z) | `aa96b53` 03:14:18Z | 1 / 1 | 2200 |
| git35 | `t_26121502280483e331` (02:28:04Z) | `6c150cb` 03:14:20Z | 1 / 1 | 2776 |

Branch refs for all 15 batch rows are gone at freeze (only this fill's refill refs remain; `git fsck --unreachable` empty, measured 2026-12-15), so carry/salvage patch-id equality is NIC for 15/15 — never zero, never a cohort rate (snapshot race owned by `studies/git8-double-landing-wave60-rework-1214.md`, 2026-12-15).

### 3. Rework path for git1's wave-61 seat (tier M+B)

| Path | Evidence (2026-12-15) | Verdict |
|---|---|---|
| FIX rounds reaching git | 1 commit names `t_261215022743fe67e5` in HEAD and in `--all` | 0 in-clone (lower bound; hub FIX notes NIC) |
| Carry (branch + main, identical patch-id/blob) | naming = 1/1 both ref sets; branch ref expired at freeze | no carry evidenced; carry status NIC, not proven single |
| Duplicate land | HEAD naming = 1; 0 slice-seat commits after batch to freeze | not a double land |
| Hub-landed for the batch? | no hub window for this batch in the brief | NIC — not claimed either way |
| Blocked? (B) | git1 in the blocked14 list at probe (HELP original, cite only) | **B: zero-open and blocked** |
| On probe doubles list? (B) | git1 absent; slice ∩ doubles = {} | **B: not listed** |

Git1's wave-61 rework path is therefore: **single squash-batch land (`f94c3c8`, 03:14:03Z), then routing-out/lease-expiry emptying to zero-open, blocked state at probe, and this refill row — no FIX/re-READY loop evidenced in git, no second land, no wave-61 train landing in clone.** This resolves the W56 censor ledger entry for this same row: filed 02:27:43Z -> landed 03:14:03Z is 2780 s, consistent with the W56 study's `censored > 707 s` (filed-anchored) / `> 1490 s` (commit-anchored) at freeze `59f18ce` (2026-12-15) — the censored leg cleared at the next batch, it did not stall.

### 4. Recovery legs: git1 across waves (squash/commit anchor named; censored marked)

| Wave | Form | Probe lag | Refill-filed lag | Refill-landed lag | FIX (in-clone) |
|---|---|---:|---:|---:|---:|
| W3 2026-12-14 | double, pair 51 s | 299 s | 546 s | 1773 s, cleared | 0/2 |
| W8 2026-12-14 | single, neg. control | [151, 201] s | 434 s | censored > 17111 s -> cleared 23481 s | 0/1 |
| W29 2026-12-14 | double, pair 36 s | 668 s | 668 s | censored > 5293 s at freeze | 0/2 |
| W49 2026-12-15 | single, landed-but-blocked | bracket (156, 515] s | 515 s | censored > 4502 s at freeze `0497e03` | 0/1 |
| W56 2026-12-15 | single in train, routing-out | bracket (167, 783] s | 783 s | censored > 1490 s at `59f18ce` -> **cleared 2780 s filed->landed** (§3) | 0/1 |
| **W61 2026-12-15** | **no new land (0/15 slice), zero-open + blocked** | **bracket (0, 823] s — probe instant NIC** | **823 s squash-commit-anchored** | **censored > 979 s filed-anchored (> 1802 s commit-anchored) at freeze `535812e`** | **0/1** |

Reading the wave-61 legs honestly:

- **Probe lag is a weak bracket.** The probe (tier B) found git1 zero-open and blocked after the batch land and at/before this refill's filing batch, so squash-commit-anchored the lag lies in (0, 823] s — 823 s is the commit->filing leg. Width 823 s is the bracket, not noise; no probe point is claimed.
- **Refill-filed 823 s is the longest git1 commit-anchored leg measured** (vs W56 783 s, W29 668 s, W3 546 s, W49 515 s, W8 434 s) — 40 s over W56. Anchor caveat: this leg is squash-clock to squash-clock (batch land 03:14:03Z -> refill filed 03:27:46Z). Git1's branch commit for the batch row existed in the 02:51:34-02:55:55Z window (`studies/git8-double-landing-wave60-rework-1214.md` §4, 2026-12-15), so a branch-clock leg would be longer still; the exact branch instant is NIC and the leg is not pooled with hub-anchored legs.
- **Refill-landed is censored and the censor is short.** At freeze `535812e` (2026-12-15T03:44:05Z) no commit names this row; filed->freeze is 979 s. That is weaker evidence than W56's cleared censor (2780 s filed->landed) and far weaker than W8's cleared 23481 s. Censored here means "not yet landed at a near freeze" — by construction this row's own land is future work. Never read as stall, never read as zero.
- **Inter-land gap:** git1's previous land `9a85163` (02:14:40Z) -> `f94c3c8` (03:14:03Z) = 3563 s (59.4 min), spanning the W56 routing-out + refill cycle. Board age (2780 s, above the batch median 2768 s by 12 s) prices none of the three recovery legs.

## Findings

1. **Wave-61 is not a double landing for git1 or the slice: 0/15 duplicate HEAD lands, 0/15 same-batch seat repeats, 0/15 acute post-batch lands.** HEAD naming = 1 and `--all` naming = 1 for all 15 batch rows at freeze `535812e`; slice ∩ probe-doubles = {} (tier B). Against W3 (51 s pair) and W29 (36 s pair), wave-61 git1 is a negative-control shape extended by an emptying: no land at all in the wave-61 window, in clone.
2. **Zero in-clone FIX rounds again — the rework is emptying + blocked + refill, not a FIX loop.** 0 naming commits beyond the land for git1's batch row and for all 15 slice rows; the visible post-land path is zero-open (B) + blocked (B, HELP original, cite only) + refill filing (D). Hub FIX notes remain NIC, so 0 is a lower bound; no salvage commit is evidenced for any slice row in either ref set.
3. **Slice = batch is a measured set identity (15 = 15), and it is what makes the zero-land verdict priceable.** Without the row-by-row join, "no git landing since BASE" (tier B) could not be priced in git at all. With it: the slice's last lands are one 27 s batch (03:13:53-03:14:20Z, median age 2768 s, all band B), after which 22 commits landed for other seats and none for the slice.
4. **The W56 censored leg cleared cleanly at 2780 s filed->landed** — censoring intervals stated at near freezes (W56: > 707 s filed / > 1490 s commit at `59f18ce`, 2026-12-15) were debt under censoring, not stalls. The same discipline applies to wave-61's > 979 s: keep it in the ledger, labelled weak, until a later freeze clears or ages it.
5. **Board age again fails as a recovery predictor.** Git1 batch age 2780 s sits 12 s above the batch median (2768 s, n=15), yet git1 carries the longest commit-anchored refill-filed leg of its measured series (823 s). Filing sub-batch (02:27 vs 02:37), landing order (6th of 15), and age each fail on this read; the tier-B probe outcome classes (zero-open, blocked, not-on-doubles) decide the form.
6. **Carry status is NIC for the whole slice at this freeze.** All 15 branch refs expired before the 03:44:05Z freeze (`git fsck --unreachable` empty); naming = 1/1 proves no duplicate land but cannot prove single-vs-carry. Snapshot timing, not the wave, decides measurability (W60 froze inside the survival window for 4 rows; W56b outside it for all 25 — `studies/git8-double-landing-wave60-rework-1214.md`, 2026-12-15).

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report every emptied seat-wave as three tier-labelled legs — probe (bracket if the instant is NIC), refill-filed (anchor named), refill-landed (instant or `censored >` interval) — plus outcome classes from the next probe: zero-open vs claimed, blocked vs not, on-doubles-list vs not. A zero-land wave is not a double landing and not a recovery.** | Git1 W61: 0 new lands (slice 0/15 post-batch), FIX 0/1 in-clone, zero-open YES, blocked YES, on-doubles NO (tier B); legs (0, 823] s / 823 s squash-anchored / censored > 979 s at freeze `535812e` (2026-12-15). Collapsing them quotes one number spanning (0, 823] s to > 979 s. |
| 2 | **Reconcile the probe slice against HEAD ancestry set-wise before pricing any leg — including naming the batch that emptied it.** | Slice 15 (B) = batch 15 (M) seat-for-seat, 03:13:53-03:14:20Z (27 s, 2026-12-15); post-batch 22 commits, slice membership 0/15. Counts alone (15 = 15) would not prove identity. |
| 3 | **Count doubles and lands in HEAD ancestry only; report `--all` naming separately with the ref set named; treat expired branch refs as NIC, never as proven singles.** | Freeze `535812e`: HEAD 2724 commits, `--all` 3274; all 15 batch rows naming 1/1 both sets; carries NIC 15/15 (refs expired, fsck empty). |
| 4 | **Keep censored legs in the ledger with their censoring interval and freeze; re-read them at the next freeze before calling any recovery time.** | W56 git1: censored > 707 s filed at `59f18ce` -> cleared filed->landed 2780 s at `f94c3c8` 03:14:03Z. W61: censored > 979 s filed at `535812e` — weak, to be re-read, not aged into a rate. |
| 5 (REJECTED) | **Read probe lists as landings — doubles-list membership as a double, zero-open as recovered, or a short censored leg as a stall.** | Slice ∩ doubles = {} yet wave-60's git10 sat on its doubles list as a measured carry (2026-12-15). Git1 is zero-open + blocked with 0 wave-61 lands: calling that "recovered" invents a land; calling its > 979 s censor a stall repeats the W56 error that cleared at 2780 s. |

Winner: rule 1, with rule 2 as its counting discipline. One tier-labelled three-leg line per emptied seat-wave — probe bracket, filed leg with anchor, landed leg with censor marker, zero-open/blocked/doubles classes from the next probe read — priced git1's wave-61 without inventing a probe instant, a FIX round, a carry, a hub land, or a recovery the freeze does not carry.

Measurable check for the winner (DONE WHEN for its follow-up): at the next git1 observation, recompute from `git log HEAD`/`--all`: land naming count in HEAD, probe outcome classes, refill-filed leg (squash anchor), refill-landed leg or its censoring interval at that HEAD, and FIX/naming count — each tier-labelled; this file's W61 line must reproduce exactly (0 new lands, zero-open YES, blocked YES, on-doubles NO, (0, 823] s / 823 s / censored > 979 s at `535812e`) until this row's landing commit clears the censored leg, at which point the resolving sha and recomputed lag replace the censor marker.

## Limits / unscanned scope

- **Hub seconds are NIC.** Per-row READY/FIX/claimed/LANDED instants, the probe second, and any hub window for the 03:13:53-03:14:20Z batch are not in this clone (`burst/supervisor.py:102-106` drops event `at`; claim POST at `:93-94` stamps nothing, re-read 2026-12-15). The probe lag is a bracket (0, 823] s squash-anchored, never a point; hub-landed status for the batch is NIC.
- **FIX rounds and carries are lower bounds / NIC.** 0/1 means no second commit naming the row reached git at freeze `535812e`; carries are NIC 15/15 because every branch ref expired before freeze. A hub FIX note or carry that never reached this clone's refs is invisible.
- **Probe semantics (tier B) are quoted, not reinterpreted.** "Doubles" and "zero-open" list definitions, the routing-out vs lease-expiry split per seat, and the meaning of scoped landed >=2043 (vs >=2034 at wave-60 probe, 2026-12-15) are unscanned here; sibling facets own blocked-seat and HELP-escape reads for git9/git34/git40 and the other HELP seats.
- **Anchor is the squash clock.** Legs use HEAD squash-commit times (house convention of the git1 series). Git1's batch branch commit existed only within the 02:51:34-02:55:55Z window per `studies/git8-double-landing-wave60-rework-1214.md` §4 (2026-12-15); the exact branch instant is NIC, so no branch-clock leg is priced and no cross-anchor pooling is done.
- **n = 1 seat for the wave-61 git1 legs; n = 15 for slice counts.** Every git1 leg is a single-seat point or bracket; slice medians (2768 s age) are this run's tier-M measurements. Nothing here is a fleet rate.
- **Freeze-bound, short censoring.** "No wave-61 land for git1/slice" is true at freeze `535812e` (2026-12-15T03:44:05Z) in HEAD and `--all`; this row's own land clears the censored leg after freeze by construction. The 03:38:47-03:38:52Z refill refs visible at freeze (4 refs, seats NIC) are unscanned scope except as ref-state evidence.
- **Comparator waves are cited, not re-measured.** W3/W8/W29 legs from `studies/git1-double-landing-wave43-rework-1214.md` (2026-12-14); W49 from `studies/git1-double-landing-wave49-rework-1214.md` (2026-12-15); W56 and its censor from `studies/git1-double-landing-wave56-rework-1214.md` (2026-12-15); wave-60 carry/snapshot context from `studies/git8-double-landing-wave60-rework-1214.md` (2026-12-15).
- **Sibling facets are owned elsewhere (fill15 cycle483, 2026-12-15):** git4/git48 fix-to-landed, git5/git6/git7 claimed->land, git9/git40 blocked-seat recovery, git32/git33 fix-landed recovery, git34 HELP-escape, git31/git37 verdict clusters, git35/git38 verdict ordering. Their landed numbers supersede tier-B parts here when they land; this file owns only git1's wave-61 rework path and recovery legs.
- **Single-date study (2026-12-15).** All wave-61 instants are same-day; cross-day comparators are the cited 2026-12-14 waves only.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (`t_261215032746b81ba3`, SL-GOAL fill15 cycle483): seats emptied by routing-out/lease-expiry, no git landing since BASE (git1,4,5,6,7,9,31,32,33,34,35,37,38,40,48); probe claimed32/todo9/blocked15; doubles git2,10,13,14,16,17,18,19,20,21,24,27,36,39,42; zero-open git1,4,5,6,7,9,31,32,33,34,35,37,38,40,48; blocked15 rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals; scoped landed >=2043 | 2026-12-15 | data (0 d) | Slice row set, probe outcome classes, allocation |
| S2 | Measured this run at freeze HEAD `535812e` (committer 2026-12-14T22:44:05-05:00 = 2026-12-15T03:44:05Z): batch 15 commits 03:13:53-03:14:20Z (`1437729`, `90ce72d`, `d129f04`, `7496226`, `5775dcf`, `f94c3c8`, `50d1aca`, `05782fa`, `60bf05a`, `e981781`, `df8e8be`, `b006d89`, `1061ad0`, `aa96b53`, `6c150cb`), HEAD/`--all` naming 1/1 for all 15 batch rows (HEAD 2724, `--all` 3274); 22 post-batch commits 03:28:55-03:44:05Z with 0 slice seats; ages median 2768 s range 2172-2783 s; git1 `f94c3c8` 03:14:03Z age 2780 s, prev land `9a85163` 02:14:40Z (gap 3563 s); no commit naming this row (censored > 979 s filed / > 1802 s commit); `git fsck --unreachable` empty | 2026-12-15 | tool (0 d) | All tier-M instants, legs, naming counts, censoring, slice medians |
| S3 | Row-id decodes this run: git1 batch row filed 2026-12-15T02:27:43Z; this row filed 2026-12-15T03:27:46Z; squash-anchored legs 823 s (commit->filed), 979 s (filed->freeze), 1802 s (commit->freeze); probe bracket (0, 823] s | 2026-12-15 | tool (0 d) | Filed instants, filed leg, probe bracket, censoring intervals |
| S4 | `studies/git1-double-landing-wave56-rework-1214.md` (2026-12-15): W56 git1 single in train (0 same-sweep doubles), probe bracket (167, 783] s, refill-filed 783 s commit-anchored, refill-landed censored > 1490 s at freeze `59f18ce`, FIX 0/1, routing-out + blocked; three-leg reporting rule | 2026-12-15 | tool (0 d) | W56 comparator legs, censor baseline cleared in §3, form of this file |
| S5 | `studies/git1-double-landing-wave49-rework-1214.md` (2026-12-15): W49 git1 single landed-but-blocked, probe bracket (156, 515] s, refill-filed 515 s, landed censored > 4502 s at freeze `0497e03`, FIX 0/1 | 2026-12-15 | tool (0 d) | W49 comparator legs |
| S6 | `studies/git1-double-landing-wave43-rework-1214.md` (2026-12-14): W3 probe 299 s / filed 546 s / landed 1773 s FIX 0/2; W8 probe [151, 201] s / filed 434 s / landed cleared 23481 s FIX 0/1; W29 probe+filed 668 s / landed censored > 5293 s FIX 0/2; three-leg reporting rule | 2026-12-14 | tool (1 d) | Comparator legs, censor discipline |
| S7 | `studies/git8-double-landing-wave60-rework-1214.md` (2026-12-15): W60 train = cohort = slice (25/25/25), 0 duplicate HEAD lands, carries 4/4 reachable + 21 NIC, git10 measured carry on the probe doubles list; §4 in-flight refs incl. git1 branch commit in 02:51:34-02:55:55Z window | 2026-12-15 | tool (0 d) | Carry/snapshot boundary, doubles-list context, branch-clock caveat |
| S8 | `studies/git8-double-landing-wave47-rework-1214.md` (2026-12-15): carry = branch/salvage + land commit identical patch-id/blob (one landing); salvage share pricing | 2026-12-15 | method (0 d) | Carry-vs-double boundary |
| S9 | `burst/supervisor.py:93-94,102-106` (re-read 2026-12-15): claim POST stamps nothing; `notes_of` keeps `{by, note}`, drops event `at` | 2026-12-15 | tool (0 d) | NIC boundary for hub seconds; FIX lower-bound proof |
| S10 | `tools/study_freshness_check.py` (read 2026-12-15; `tools/` holds only this file, no `test_study_door.py`): dated-source age classes, 60-day tool / 2-year method | 2026-12-15 | tool (0 d) | Freshness validation, FIRST-GO substitute form |

Dated tally: S1-S10 = 10 dated sources, 2026-12-14 to 2026-12-15, inside the 60-day tool threshold at reference date 2026-12-15. Proven math (flagged, not counted): ordinary medians/ratios of stated n; lag arithmetic (2780 s filed->land age; 3563 s inter-land gap; 823/979/1802 s legs; 27 s batch span; 288 s / 875 s gaps); stdlib `datetime` interval arithmetic; row-id decoding.

## CHECK

Brief CHECK: `test -f studies/git1-double-landing-wave61-rework-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-double-landing-wave61-rework-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git1-double-landing-wave61-rework-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git1-double-landing-wave61-rework-1214.md`; the harness `opencode.json` edit is pre-existing, restored to HEAD and never staged.

## FILES

studies/git1-double-landing-wave61-rework-1214.md (new, this file only)
