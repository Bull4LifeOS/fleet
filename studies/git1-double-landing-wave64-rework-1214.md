# SL-GOAL study: git1 double-landing wave64 rework paths and recovery cycle times — slice/batch 25/25 set-equal, 0 duplicate HEAD lands, 6/6 reachable branch refs identical-patch carries (incl. git1), refill-filed 588 s squash-anchored, landed leg censored > 315 s (2026-12-15)

Slug: `git1-double-landing-wave64-rework-1214` · Seat: git1 · This row: `t_261215043942faa14a` (SL-GOAL fill25 cycle490; allocation git1 double-landing-wave64-rework; filed 2026-12-15T04:39:42Z by row-id decode, tier D) · Study date: 2026-12-15

FILES: studies/git1-double-landing-wave64-rework-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first action, measured 2026-12-15). It is not row work, is never staged or committed by this row, and is restored to HEAD before the final status read (same handling as `studies/git1-double-landing-wave61-rework-1214.md:7`, 2026-12-15).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: for git1 in wave-64 of fill25 cycle490 (probe tier B 2026-12-15: 25 rows landed git 04:32:45-04:33:46Z, seats git1,4,7,8,9,10,19,21,22,25,28,29,31,32,33,34,35,36,37,38,39,40,42,43,48, proofs PASS; at probe claimed25/todo0/blocked15, doubles git2,10,13,14,16,24,27, zero-open the same 25; scoped landed >=2089, 25 new since 04:27:46Z), was it a double landing, what rework path followed (FIX rounds, carry/salvage, commit-in-train, blocked state), what were the recovery cycle times (probe lag, refill-filed lag, refill-landed lag, branch->squash lag), and how do they compare to git1's measured waves W56/W61 (2026-12-15)? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Reuse, do not rebuild. Wave61's three-leg reporting rule (probe / refill-filed with named anchor / refill-landed with `censored` marker) and TWO outcome classes are owned by `studies/git1-double-landing-wave61-rework-1214.md` (2026-12-15); the carry-not-double boundary (branch + land identical patch-id/blob = one landing) by `studies/git1-double-landing-wave61-rework-1214.md:35` citing `studies/git8-double-landing-wave47-rework-1214.md` (2026-12-15). Gap owned here: wave61's slice had expired refs (carries NIC 15/15); wave64 froze inside the branch-ref survival window for 6/25 rows, and one of those (git1) is invisible to subject-string naming — its branch subject lacks the row-id suffix. That naming-blind carry is new.
- **DATA:** Measured 2026-12-15 in this worktree at freeze HEAD `ba43b44` (committer 2026-12-15T04:44:57Z) via stdlib `datetime` over `git log HEAD` / `git log --all` committer clocks (tier M; HEAD 2774 commits, `--all` 3361), `git for-each-ref refs/heads/burst/` + `git patch-id --stable` per reachable ref (tier M), row-id filing decodes (tier D, first 12 digits after `t_` as YYMMDDHHMMSS UTC), and this row's brief (tier B: probe window/counts/lists above, blocked15 rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals — cite only, sibling-owned; scoped landed >=2089). Per-row hub READY/FIX/claimed/LANDED seconds are NIC (`burst/supervisor.py:102-106` drops event `at`), so FIX rounds are in-clone lower bounds and the probe lag is a bracket, never a point.
- **PLAN:** (1) confirm slug free (no `*wave64*` study in clone, measured 2026-12-15); (2) reconcile the tier-B zero-open 25 against HEAD ancestry set-wise: isolate the 04:29:44-04:30:56Z batch, count slice-seat commits after it to freeze, per-row HEAD/`--all` naming counts; (3) price reachable branch refs by patch-id equality (carry test) incl. ref-tip subjects; (4) price git1's three legs on the squash-commit anchor (`eb4227b` 04:29:54Z) with a `censored` refill-landed leg, and resolve the W61 censor (`t_261215032746b81ba3` filed->landed); (5) compare legs to W56/W61 without pooling anchors; (6) ranked recipe by deciding numbers; (7) brief CHECK + freshness + full suite via the checker sub-agent; (8) restore the harness `opencode.json` edit, commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; every lag carries its anchor and tier; censored legs marked `censored`, never read as zero or stall; `git status` shows only this study file; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-15). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

DECIDED (H05): report three sets and never merge them — probe zero-open slice 25 (tier B), HEAD squash batch 25 (tier M), post-batch window to freeze (tier M). Equality of the first two is a measured set fact (§1), not an assumption. A double landing counts only as two HEAD land commits naming one row with different patch-ids, or two rows of one seat in one batch (boundary owned by `studies/git8-double-landing-wave60-rework-1214.md`, 2026-12-15). The probe "doubles" list is quoted as a list fact only, never as double-landings: its semantics are undefined in-clone.

## Question

When git1 is zero-open at the wave-64 probe (2026-12-15, tier B) after its row `t_261215032746b81ba3` landed in the HEAD squash batch `eb4227b` 2026-12-15T04:29:54Z (hub window 04:32:45-04:33:46Z) — is that a double landing, what rework path follows (FIX rounds, carry/salvage via the still-reachable branch ref, blocked state, this refill), what are the recovery cycle times (probe lag, refill-filed lag, refill-landed lag, branch->squash lag), and how do they compare to git1's W56/W61 waves? Which single reporting rule keeps a carry from being misread as a double landing, and a zero-open seat from being misread as recovered or stalled?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Freeze (tier M):** HEAD `ba43b44`, committer 2026-12-15T04:44:57Z. All git times recomputed from committer clocks (offset -05:00 converted) at this freeze; squash-commit times are never relabelled as hub times, and the anchor is named `squash-commit` wherever used. Hub window (tier B) 04:32:45-04:33:46Z sits 181 s (start) / 170 s (end) after the git batch below; the offset is reported, never pooled.
- **Wave-64 probe slice (tier B):** zero-open git1,4,7,8,9,10,19,21,22,25,28,29,31,32,33,34,35,36,37,38,39,40,42,43,48 (25 seats, emptied as their rows landed 04:32:45-04:33:46Z, proofs PASS); probe claimed25/todo0/blocked15; doubles list git2,10,13,14,16,24,27; blocked15 rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals (cite only); scoped landed >=2089 (25 new since 04:27:46Z, tier B).
- **Slice batch (tier M, measured this run):** the contiguous HEAD-ancestry cluster 2026-12-15T04:29:44-04:30:56Z (72 s span, 25 commits, 25 distinct seats), preceded by a 2739 s gap (freeze `535812e` 03:44:05Z) and followed by a 473 s gap to the next commit (Feed `e4d1030` 04:38:49Z). Set equality with the tier-B slice verified row by row (§2). Fields per row: filed (D), landing commit + clock (M), filed->commit age (D/M), naming counts in HEAD and in `--all` (M, reported separately), burst-ref reachability + patch-id equality where reachable (M).
- **Post-batch window (tier M):** 25 commits 04:38:49-04:44:57Z to freeze (Feed commit plus 24 study commits, seats git3,6,23,16,47,44,46,14,5,2,18,26,45,50,30,20,13,49,24,11,41,17,12,15) — slice-seat membership counted, never assumed from the brief.
- **Git1 legs (tier M/D/B):** batch land `eb4227b` 2026-12-15T04:29:54Z (M, row `t_261215032746b81ba3`, filed 2026-12-15T03:27:46Z D); branch commit `3e2f9f1` 2026-12-15T04:14:43Z (M, ref `refs/heads/burst/t_261215032746b81ba3`, identical patch-id); this row `t_261215043942faa14a` filed 2026-12-15T04:39:42Z (D). Lags are reported against the named squash-commit anchor (04:29:54Z) unless labelled branch-anchored; no probe instant is in the brief, so no probe point is priced (NIC, not zero).
- **Comparator waves (tier M/B/D, from the git1 series):** W56 single-in-train routing-out 2026-12-15 (probe bracket (167, 783] s, refill-filed 783 s commit-anchored, landed censored > 1490 s at freeze `59f18ce`, FIX 0/1); W61 no-new-land zero-open+blocked 2026-12-15 (probe bracket (0, 823] s, refill-filed 823 s squash-anchored, landed censored > 979 s filed at freeze `535812e`, FIX 0/1). Sources: `studies/git1-double-landing-wave56-rework-1214.md` (2026-12-15), `studies/git1-double-landing-wave61-rework-1214.md` (2026-12-15).
- **Rework rounds (tier M):** count of distinct commits naming each row id; >1 HEAD land with different patch-ids = duplicate land; branch + land identical patch-id = carry, one landing (`studies/git1-double-landing-wave61-rework-1214.md:35`, 2026-12-15). Branch refs are checked by ref tip, not only by subject naming: git1's branch subject `SL-GOAL study git1 double-landing-wave61-rework [fill15-cycle483]` (2026-12-15) carries no row-id string, so subject naming undercounts it. "0 FIX" is an in-clone lower bound: hub FIX notes are NIC (`burst/supervisor.py:102-106` drops event `at`, re-read 2026-12-15).
- **Bands:** board-age A<20, B20-60, C60-120, D120-200, E>=200 min (house form). No clock is pooled across tiers.

## Results

### 1. Slice = batch (set-verified), zero slice lands after it (tier B join tier M, measured this run)

| Measure | Value (2026-12-15) | Reading |
|---|---|---|
| Probe zero-open slice (B) | 25 seats: git1,4,7,8,9,10,19,21,22,25,28,29,31,32,33,34,35,36,37,38,39,40,42,43,48 | emptied by their row landing 04:32:45-04:33:46Z |
| HEAD squash batch (M) | 25 commits, 04:29:44-04:30:56Z (72 s span), 25 distinct seats | set-identical to the slice (checked row by row, §2) |
| Hub window vs git batch (B vs M) | hub 04:32:45-04:33:46Z (61 s) trails git by +181 s / +170 s | offset reported, anchors never pooled |
| Same-batch doubles (seat repeats) | 0/25 tier M; 0/25 tier B (slice list distinct) | — |
| Duplicate HEAD lands (batch rows) | 0/25 — HEAD naming = 1 for every batch row; `--all` naming = 2 for 5 rows (git4,7,8,9,10), each a branch twin (§2) | no row landed twice in HEAD |
| Slice ∩ probe-doubles (B) | {git10} — 1/25 | git10 is a measured carry (§2), not a double |
| Slice ∩ blocked14 (B) | {git1,9,10,19,21,34,40,42} — 8/25 | cite only; sibling facets own HELP reads |
| Slice-seat commits after batch, to freeze `ba43b44` | 0/25 in 25 post-batch commits (04:38:49-04:44:57Z) | wave-64 seats have no second land in clone |
| Filed->commit age, batch | median 3741 s (62.35 min), range 1933-6605 s (n=25); bands A/B/C/D/E = 0/5/20/0/0 | five filing sub-batches (02:39 / 02:47 / 03:08 / 03:27-03:28 / 03:38 / 03:58) drive the range |

### 2. Per-row landing, rework path and carry status, slice batch (tier M + tier D)

| Seat | Row id (filed, D) | Land commit (M) | HEAD / `--all` naming | Age (s) |
|---|---|---|---:|---:|
| git21 | `t_261215023939f433b8` (02:39:39Z) | `2a16876` 04:29:44Z | 1 / 1 | 6605 |
| git31 | `t_2612150327561da363` (03:27:56Z) | `d3a2dc2` 04:29:46Z | 1 / 1 | 3710 |
| git32 | `t_261215032758485796` (03:27:58Z) | `d32de5f` 04:29:48Z | 1 / 1 | 3710 |
| git34 | `t_261215032801750762` (03:28:01Z) | `5c9ffa9` 04:29:51Z | 1 / 1 | 3710 |
| **git1** | **`t_261215032746b81ba3` (03:27:46Z)** | **`eb4227b` 04:29:54Z** | **1 / 1 by subject; ref tip `3e2f9f1` carries identical patch-id (§3)** | **3728** |
| git42 | `t_2612150308396e5bc9` (03:08:39Z) | `b5ecdcd` 04:29:56Z | 1 / 1 | 4877 |
| git29 | `t_261215024756cf1a97` (02:47:56Z) | `f6210d3` 04:29:59Z | 1 / 1 | 6123 |
| git33 | `t_261215032759242fe0` (03:27:59Z) | `d88f106` 04:30:03Z | 1 / 1 | 3724 |
| git38 | `t_261215032806916499` (03:28:06Z) | `8a56995` 04:30:06Z | 1 / 1 | 3720 |
| git4 | `t_261215032748f96c59` (03:27:48Z) | `d18dc46` 04:30:09Z | 1 / 2 | 3741 |
| git35 | `t_261215032802f018df` (03:28:02Z) | `7dd1374` 04:30:12Z | 1 / 1 | 3730 |
| git36 | `t_26121503580346b5ef` (03:58:03Z) | `819bc96` 04:30:16Z | 1 / 1 | 1933 |
| git39 | `t_26121503580528f07b` (03:58:05Z) | `75d0a70` 04:30:18Z | 1 / 1 | 1933 |
| git7 | `t_26121503275352850b` (03:27:53Z) | `d90e619` 04:30:20Z | 1 / 2 | 3747 |
| git25 | `t_261215024751374203` (02:47:51Z) | `16996ae` 04:30:25Z | 1 / 1 | 6154 |
| git43 | `t_261215030841f6bc0d` (03:08:41Z) | `4be398f` 04:30:28Z | 1 / 1 | 4907 |
| git8 | `t_261215033850d007d0` (03:38:50Z) | `b50dcfe` 04:30:32Z | 1 / 2 | 3102 |
| git22 | `t_2612150247474c2abb` (02:47:47Z) | `4bed844` 04:30:34Z | 1 / 1 | 6167 |
| git9 | `t_261215032754be156f` (03:27:54Z) | `0efa3c9` 04:30:37Z | 1 / 2 | 3763 |
| git40 | `t_261215032807aaa942` (03:28:07Z) | `470886a` 04:30:44Z | 1 / 1 | 3757 |
| git19 | `t_2612150358003aa907` (03:58:00Z) | `c9ddabc` 04:30:47Z | 1 / 1 | 1967 |
| git10 | `t_26121503385200e6fb` (03:38:52Z) | `e9aac88` 04:30:50Z | 1 / 2 | 3118 |
| git28 | `t_26121502475459521c` (02:47:54Z) | `5b8364b` 04:30:52Z | 1 / 1 | 6178 |
| git48 | `t_261215032809bfc57a` (03:28:09Z) | `bc16b92` 04:30:54Z | 1 / 1 | 3765 |
| git37 | `t_261215032804ee78ff` (03:28:04Z) | `49630dc` 04:30:56Z | 1 / 1 | 3772 |

Branch-ref reachability at freeze `ba43b44` (2026-12-15): 6/25 batch rows still have a `refs/heads/burst/<row>` ref — git1, git4, git7, git8, git9, git10 — and **6/6 are carries**: each ref tip's `git patch-id --stable` equals its squash land's patch-id (measured this run). Branch->squash lags: git1 911 s (`3e2f9f1` 04:14:43Z -> `eb4227b` 04:29:54Z), git4 837 s, git8 798 s, git7 789 s, git9 743 s, git10 725 s; median 793.5 s (n=6). The other 19/25 refs have expired before freeze: carry status NIC for 19/25 — never zero, never a cohort rate (snapshot race owned by `studies/git8-double-landing-wave60-rework-1214.md`, 2026-12-15). `git fsck --unreachable` empty at freeze.

### 3. Rework path for git1's wave-64 seat (tier M+B)

| Path | Evidence (2026-12-15) | Verdict |
|---|---|---|
| FIX rounds reaching git | 1 HEAD commit names `t_261215032746b81ba3`; branch twin `3e2f9f1` identical patch-id `500b7691...` | 0 in-clone (lower bound; hub FIX notes NIC) |
| Carry (branch + main, identical patch-id) | ref `refs/heads/burst/t_261215032746b81ba3` tip `3e2f9f1` 04:14:43Z, patch-id equal to squash `eb4227b`; subject lacks the row-id suffix, so subject naming reads 1/1 | **M: carry, one landing — not a double** |
| Duplicate land | HEAD naming = 1; 0 slice-seat commits after batch to freeze | not a double land |
| Hub-landed for the batch? | tier-B window 04:32:45-04:33:46Z, proofs PASS (25 seats incl. git1) | B: landed; per-row hub second NIC |
| Blocked? (B) | git1 in the blocked14 list at probe (HELP original, cite only) | **B: zero-open and blocked** |
| On probe doubles list? (B) | git1 absent; slice ∩ doubles = {git10} | **B: not listed (git10 is a measured carry)** |

Git1's wave-64 rework path is therefore: **single carry landing (branch `3e2f9f1` 04:14:43Z -> squash `eb4227b` 04:29:54Z, 911 s, identical patch-id), hub-landed in the 04:32:45-04:33:46Z window, then zero-open + blocked at probe and this refill row — no FIX/re-READY loop evidenced in git, no second land.** This also resolves the W61 censor ledger entry for the same row: filed 03:27:46Z -> squash land 04:29:54Z is 3728 s (filed->branch 2817 s), consistent with the W61 study's `censored > 979 s` filed-anchored at freeze `535812e` (2026-12-15) — the censored leg cleared at the wave-64 batch, it did not stall.

### 4. Recovery legs: git1 across waves (anchor named; censored marked)

| Wave | Form | Probe lag | Refill-filed lag | Refill-landed lag | Branch->squash | FIX (in-clone) |
|---|---|---:|---:|---:|---:|---:|
| W56 2026-12-15 | single in train, routing-out | bracket (167, 783] s | 783 s commit-anchored | censored > 1490 s at `59f18ce` -> cleared 2780 s filed->landed (W61 §3) | NIC | 0/1 |
| W61 2026-12-15 | no new land, zero-open + blocked | bracket (0, 823] s | 823 s squash-anchored | censored > 979 s filed at `535812e` -> **cleared 3728 s filed->squash-land** (§3) | 911 s (this run) | 0/1 |
| **W64 2026-12-15** | **carry land, zero-open + blocked** | **bracket (0, 588] s — probe instant NIC** | **588 s squash-anchored** | **censored > 315 s filed-anchored (> 903 s commit-anchored) at freeze `ba43b44`** | **911 s** | **0/1** |

Reading the wave-64 legs honestly:

- **Probe lag is a weak bracket.** The probe (tier B) found git1 zero-open and blocked after the hub landing window and at/before this refill's filing, so squash-commit-anchored the lag lies in (0, 588] s — 588 s is the commit->filing leg. Width 588 s is the bracket, not noise; no probe point is claimed.
- **Refill-filed 588 s is mid-series** (vs W61 823 s, W56 783 s, W49 515 s, W3 546 s, W8 434 s from the git1 series, 2026-12-14/15). Anchor caveat: this leg is squash-clock to row-id filing (batch land 04:29:54Z -> refill filed 04:39:42Z); against the branch clock (04:14:43Z) the same leg is 1499 s. The leg is priced squash-anchored and never pooled with branch- or hub-anchored legs.
- **Refill-landed is censored and the censor is the shortest yet.** At freeze `ba43b44` (2026-12-15T04:44:57Z) no commit names this row; filed->freeze is 315 s. That is weaker evidence than W61's cleared 3728 s censor. Censored here means "not yet landed at a near freeze" — by construction this row's own land is future work. Never read as stall, never read as zero.
- **Inter-land gap:** git1's previous land `f94c3c8` (03:14:03Z) -> `eb4227b` (04:29:54Z) = 4551 s (75.85 min), spanning the W61 routing-out + refill cycle. Board age (3728 s, 13 s below the batch median 3741 s, n=25) prices none of the three recovery legs.

## Findings

1. **Wave-64 is not a double landing for git1 or the slice: 0/25 duplicate HEAD lands, 0/25 same-batch seat repeats, 0/25 post-batch slice lands.** HEAD naming = 1 for all 25 batch rows at freeze `ba43b44`; slice ∩ probe-doubles = {git10} (tier B), and git10 is a measured identical-patch carry (branch `483b041` 04:18:45Z -> squash `e9aac88` 04:30:50Z, 725 s). `--all` naming = 2 for 5 rows (git4,7,8,9,10) is in every reachable case a branch twin, not a second land.
2. **Zero in-clone FIX rounds again — the rework is carry + blocked + refill, not a FIX loop.** No second distinct-patch commit names any batch row; the visible post-land path is zero-open (B) + blocked (B, HELP original, cite only) + refill filing (D). Hub FIX notes remain NIC, so 0 is a lower bound; no salvage commit is evidenced for any slice row.
3. **Slice = batch is a measured set identity (25 = 25), and the hub window is a separate, later clock.** Without the row-by-row join, "25 rows landed 04:32:45-04:33:46Z" (tier B) could not be priced in git at all. With it: the slice's lands are one 72 s squash batch (04:29:44-04:30:56Z, median age 3741 s, bands B5/C20) trailing the hub window by 170-181 s, after which 24 study commits landed for other seats and none for the slice.
4. **Carry detection by subject string alone misses git1 — the wave-64 headline measurement.** Git1's branch ref is reachable and its patch-id equals the squash land's, yet HEAD/--all subject naming reads 1/1 because the branch subject lacks the `(burst agent git1, row ...)` suffix. Subject-naming would misread the 5 visible twins as candidate doubles *and* misread git1 as a proven single; patch-id equality on the ref tip settles both (6/6 reachable = carries, branch->squash median 793.5 s).
5. **The W61 censored leg cleared cleanly at 3728 s filed->landed** — censoring intervals stated at near freezes (W61: > 979 s filed at `535812e`, 2026-12-15) were debt under censoring, not stalls. The same discipline applies to wave-64's > 315 s: keep it in the ledger, labelled weak, until a later freeze clears or ages it.
6. **Board age again fails as a recovery predictor.** Git1 batch age 3728 s sits 13 s below the batch median (3741 s, n=25), yet git1 carries the longest branch->squash lag of the reachable carries (911 s vs median 793.5 s, n=6) and its refill-filed leg (588 s) is mid-series. Filing sub-batch, landing order (5th of 25) and age each fail on this read; the tier-B probe outcome classes (zero-open, blocked, not-on-doubles) and the ref-tip patch-id decide the form.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report every emptied seat-wave as three tier-labelled legs — probe (bracket if the instant is NIC), refill-filed (anchor named), refill-landed (instant or `censored >` interval) — plus a carry test on every reachable `refs/heads/burst/<row>` ref tip by patch-id equality, and outcome classes from the next probe: zero-open vs claimed, blocked vs not, on-doubles-list vs not. A carry is one landing; a zero-land wave is not a double landing and not a recovery.** | Git1 W64: carrier ref `3e2f9f1` patch-id `500b7691...` = squash `eb4227b`, branch->squash 911 s (2026-12-15); slice 0/25 duplicate HEAD lands, FIX 0/1 in-clone, zero-open YES, blocked YES, on-doubles NO (tier B); legs (0, 588] s / 588 s squash-anchored / censored > 315 s at freeze `ba43b44`. Subject naming alone reads git1 1/1 and misses the carry entirely. |
| 2 | **Reconcile the probe slice against HEAD ancestry set-wise before pricing any leg — naming the batch that emptied it and the hub-window offset separately.** | Slice 25 (B) = batch 25 (M) seat-for-seat, git 04:29:44-04:30:56Z (72 s, 2026-12-15), hub 04:32:45-04:33:46Z trailing +181 s/+170 s; post-batch 24 study commits, slice membership 0/25. Counts alone (25 = 25) would not prove identity. |
| 3 | **Count doubles and lands in HEAD ancestry only; report `--all` naming separately with the ref set named; test carries by patch-id on ref tips, and treat expired branch refs as NIC, never as proven singles.** | Freeze `ba43b44`: HEAD 2774 commits, `--all` 3361; `--all` naming = 2 for git4,7,8,9,10, all patch-id-equal twins; carries measured 6/6 reachable, NIC 19/25 expired (fsck empty). |
| 4 | **Keep censored legs in the ledger with their censoring interval and freeze; re-read them at the next freeze before calling any recovery time.** | W61 git1: censored > 979 s filed at `535812e` -> cleared filed->squash-land 3728 s at `eb4227b` 04:29:54Z (2026-12-15). W64: censored > 315 s filed at `ba43b44` — weak, to be re-read, not aged into a rate. |
| 5 (REJECTED) | **Read probe lists or subject naming as landings — doubles-list membership as a double, `--all` naming = 2 as a duplicate land, subject naming = 1 as a proven single, or a short censored leg as a stall.** | Slice ∩ doubles = {git10}, a measured carry (725 s, identical patch-id, 2026-12-15). Git1 subject naming 1/1 hides an identical-patch carrier. Git1 is zero-open + blocked with 0 duplicate lands: calling that "recovered" invents a land; calling its > 315 s censor a stall repeats the W56/W61 error that cleared at 2780 s / 3728 s. |

Winner: rule 1, with rule 2 as its counting discipline and rule 3's patch-id test as its carry detector. One tier-labelled three-leg line per emptied seat-wave — probe bracket, filed leg with anchor, landed leg with censor marker, carry verdict from the ref tip, zero-open/blocked/doubles classes from the next probe read — priced git1's wave-64 without inventing a probe instant, a FIX round, a hub second, or a recovery the freeze does not carry.

Measurable check for the winner (DONE WHEN for its follow-up): at the next git1 observation, recompute from `git log HEAD`/`--all` and `git for-each-ref refs/heads/burst/`: land naming count in HEAD, ref-tip patch-id equality vs the squash land, probe outcome classes, refill-filed leg (squash anchor), refill-landed leg or its censoring interval at that HEAD, and FIX/naming count — each tier-labelled; this file's W64 line must reproduce exactly (carry YES patch-equal, 0 duplicate lands, zero-open YES, blocked YES, on-doubles NO, (0, 588] s / 588 s / censored > 315 s at `ba43b44`) until this row's landing commit clears the censored leg, at which point the resolving sha and recomputed lag replace the censor marker.

## Limits / unscanned scope

- **Hub seconds are NIC.** Per-row READY/FIX/claimed/LANDED instants, the probe second, and per-row hub landing seconds inside the 04:32:45-04:33:46Z window are not in this clone (`burst/supervisor.py:102-106` drops event `at`; claim POST at `:93-94` stamps nothing, re-read 2026-12-15). The probe lag is a bracket (0, 588] s squash-anchored, never a point; the 170-181 s hub-vs-git offset is a window-level fact, not a per-row leg.
- **FIX rounds and carries are lower bounds / NIC.** 0/1 means no second distinct-patch commit naming the row reached git at freeze `ba43b44`; carries are measured 6/6 reachable but NIC for 19/25 because those branch refs expired before freeze. A hub FIX note or carry that never reached this clone's refs is invisible. Subject-string naming is additionally blind to git1's carrier (subject lacks the row-id suffix) — ref-tip inspection is required, and rows whose refs expired cannot be re-tested that way.
- **Probe semantics (tier B) are quoted, not reinterpreted.** "Doubles" and "zero-open" list definitions, the per-seat emptying cause, and the meaning of scoped landed >=2089 (25 new since 04:27:46Z, 2026-12-15) are unscanned here; sibling facets own blocked-seat and HELP-escape reads for git9/git10/git19/git21/git34/git40/git42 and the other HELP seats.
- **Anchors are the squash and branch clocks, never pooled.** Legs use HEAD squash-commit times (house convention of the git1 series) or the named branch-commit time where labelled. The exact hub instant per row is NIC, so no hub-anchored leg is priced and no cross-anchor pooling is done.
- **n = 1 seat for the wave-64 git1 legs; n = 25 for slice counts; n = 6 for reachable carries.** Every git1 leg is a single-seat point or bracket; slice medians (3741 s age) and carry medians (793.5 s branch->squash) are this run's tier-M measurements. Nothing here is a fleet rate.
- **Freeze-bound, short censoring.** "0 duplicate lands / 0 post-batch slice lands" is true at freeze `ba43b44` (2026-12-15T04:44:57Z) in HEAD and `--all`; this row's own land clears the censored leg after freeze by construction. Burst refs for the post-batch rows (visible at freeze) are unscanned scope except as ref-state evidence.
- **Comparator waves are cited, not re-measured.** W56 legs and its 2780 s clear from `studies/git1-double-landing-wave56-rework-1214.md` (2026-12-15) via `studies/git1-double-landing-wave61-rework-1214.md` §3-4 (2026-12-15); W61 censor baseline from the same study. The 3728 s clear is re-measured this run from row-id decode + committer clock.
- **Sibling facets are owned elsewhere (fill25 cycle490, 2026-12-15):** git8 double-landing wave64b, git4/git29/git36/git48 fix-to-landed, git7/git22 claimed->land, git9/git19/git21/git40 blocked-seat recovery, git10/git34/git42 HELP-escape, git32/git33 fix-landed recovery, git31/git37/git39 verdict clusters, git35/git38/git43 verdict ordering, git25 seat pace, git28 claim-age. Their landed numbers supersede tier-B parts here when they land; this file owns only git1's wave-64 rework path and recovery legs.
- **Single-date study (2026-12-15).** All wave-64 instants are same-day; cross-day comparators are the cited 2026-12-14/15 git1 waves only.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (`t_261215043942faa14a`, SL-GOAL fill25 cycle490): 25 rows landed git 2026-12-15T04:32:45-04:33:46Z, seats git1,4,7,8,9,10,19,21,22,25,28,29,31,32,33,34,35,36,37,38,39,40,42,43,48, proofs PASS; probe claimed25/todo0/blocked15, doubles git2,10,13,14,16,24,27, zero-open the same 25; blocked15 rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals; scoped landed >=2089 (25 new since 04:27:46Z) | 2026-12-15 | data (0 d) | Slice row set, hub window, probe outcome classes, allocation |
| S2 | Measured this run at freeze HEAD `ba43b44` (committer 2026-12-15T04:44:57Z): batch 25 commits 04:29:44-04:30:56Z in HEAD order (`2a16876`..`49630dc`, §2), HEAD naming = 1 for all 25, `--all` naming = 2 for git4,7,8,9,10 only (HEAD 2774, `--all` 3361); 24 post-batch study commits 04:43:58-04:44:57Z with 0 slice seats; ages median 3741 s range 1933-6605 s (n=25); git1 `eb4227b` 04:29:54Z age 3728 s, prev land `f94c3c8` 03:14:03Z (gap 4551 s); no commit naming this row (censored > 315 s filed / > 903 s commit); `git fsck --unreachable` empty | 2026-12-15 | tool (0 d) | All tier-M instants, legs, naming counts, censoring, slice medians |
| S3 | Measured this run, ref-tip carry test: `refs/heads/burst/<row>` reachable for 6/25 batch rows (git1,4,7,8,9,10); `git patch-id --stable` equal branch-vs-squash for 6/6 (git1 `3e2f9f1` 04:14:43Z patch-id `500b769176a2561e333d061114fe8e86fed29859` = `eb4227b`; lags 911/837/798/789/743/725 s, median 793.5 s); git1 branch subject lacks the row-id suffix | 2026-12-15 | tool (0 d) | Carry verdicts, branch->squash lags, naming-blindness finding |
| S4 | Row-id decodes this run: git1 batch row filed 2026-12-15T03:27:46Z; this row filed 2026-12-15T04:39:42Z; squash-anchored legs 588 s (commit->filed), 315 s (filed->freeze), 903 s (commit->freeze), 3728 s (W61 filed->land clear); probe bracket (0, 588] s | 2026-12-15 | tool (0 d) | Filed instants, filed leg, probe bracket, censoring intervals |
| S5 | `studies/git1-double-landing-wave61-rework-1214.md` (2026-12-15): W61 git1 no-new-land zero-open+blocked, probe bracket (0, 823] s, refill-filed 823 s squash-anchored, landed censored > 979 s filed at freeze `535812e`, FIX 0/1; carry boundary `:35`; W56 censor cleared at 2780 s §3 | 2026-12-15 | tool (0 d) | W61 comparator legs, censor baseline, form of this file |
| S6 | `studies/git1-double-landing-wave56-rework-1214.md` (2026-12-15): W56 git1 single in train, probe bracket (167, 783] s, refill-filed 783 s commit-anchored, landed censored > 1490 s at freeze `59f18ce`, FIX 0/1, routing-out + blocked; three-leg reporting rule | 2026-12-15 | tool (0 d) | W56 comparator legs |
| S7 | `studies/git8-double-landing-wave60-rework-1214.md` (2026-12-15): three nested sets never merged; carries by patch-id; snapshot race (refs inside/outside survival window decide measurability) | 2026-12-15 | method (0 d) | Set discipline, carry/snapshot boundary |
| S8 | `burst/supervisor.py:93-94,102-106` (re-read 2026-12-15): claim POST stamps nothing; `notes_of` keeps `{by, note}`, drops event `at` | 2026-12-15 | tool (0 d) | NIC boundary for hub seconds; FIX lower-bound proof |
| S9 | `tools/study_freshness_check.py` (read 2026-12-15; `tools/` holds only this file, no `test_study_door.py`): dated-source age classes, 60-day tool / 2-year method | 2026-12-15 | tool (0 d) | Freshness validation, FIRST-GO substitute form |

Dated tally: S1-S9 = 9 dated sources, 2026-12-14 to 2026-12-15, inside the 60-day tool threshold at reference date 2026-12-15. Proven math (flagged, not counted): ordinary medians/ratios of stated n; lag arithmetic (3728 s filed->land age; 4551 s inter-land gap; 588/315/903 s legs; 72 s batch span; 2739 s / 473 s gaps; 181 s / 170 s hub offsets); `git patch-id --stable` equality; stdlib `datetime` interval arithmetic; row-id decoding.

## CHECK

Brief CHECK: `test -f studies/git1-double-landing-wave64-rework-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-double-landing-wave64-rework-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git1-double-landing-wave64-rework-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git1-double-landing-wave64-rework-1214.md`; the harness `opencode.json` edit is pre-existing, restored to HEAD and never staged.

## FILES

studies/git1-double-landing-wave64-rework-1214.md (new, this file only)
