# SL-GOAL study: git8 double-landing wave47 rework paths and recovery cycle times (2026-12-15)

Slug: `git8-double-landing-wave47-rework-1214` · Seat: git8 · This row: `t_2612150007331cb6c9` (SL-GOAL fill5 cycle464; allocation git8 double-landing-wave47-rework) · Date: 2026-12-15

FILES: studies/git8-double-landing-wave47-rework-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first action, left untouched and never staged; same precedent as `studies/git8-double-landing-wave43b-rework-1214.md:7`, 2026-12-14).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: for the wave-47 pass of 2026-12-15 — the 5 rows the brief names landed git at hub 00:01:17-26Z (seats git4, 8, 11, 19, 31; 5 distinct; proofs PASS) — did any seat double-land, what rework paths followed (FIX rounds, patch-id carries, salvage commits, carrier forms on the pass rows; refill-and-reclaim legs for the emptied seats afterwards), what were the recovery cycle times, and how does a 5-row/5-seat pass read against the measured carries and the refill-filed series? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Reuse, do not rebuild. The six-field double-landing reporting form, the tier labels, the carry-vs-double boundary and the refill bands are owned by `studies/git8-double-landing-wave43b-rework-1214.md` (2026-12-14), `studies/git8-double-landing-wave37-rework-1214.md` (2026-12-14), `studies/git1-double-landing-wave38-rework-1214.md` (2026-12-14) and `studies/git8-double-landing-wave39-rework-1214.md` (2026-12-14); the same-seat-double queue law by `studies/same-seat-double-landing-1210.md` (2026-12-10); the row-id decode by `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10). Gaps only this file fills: (1) wave-47 is the first allocated wave whose five landed rows are all already reachable in HEAD at freeze, so every row's land commit, per-file history, patch-id and blob can be measured directly instead of bracketed; (2) it is the first measured pass where a *salvage* commit ("the agent left these changes uncommitted") is the branch-side carrier for 2/5 rows, a rework path invisible to a FIX-round count; (3) git8's refill leg is now measured twice in succession (W43b [340, 372] s, W47 [367, 376] s) against the 546 s doubles floor.
- **DATA:** Measured 2026-12-15 in this worktree at freeze HEAD `67b8b52` (committer 2026-12-14T19:08:21-05:00 = 2026-12-15T00:08:21Z). Tier M: `git log --all` / `git log HEAD -- <path>` committer clocks, `git show --stat`, `git show -s --format=%P`, `git patch-id --stable` on each branch/salvage commit vs its land commit, and `git rev-parse <commit>:<path>` blob identity. Tier D: row-id filing decodes (first 12 digits as YYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10). Tier B: hub LANDED window 2026-12-15T00:01:17-26Z, the 5-seat list, proofs PASS, and the five refill allocations — all from this row's brief. Per-row hub READY/FIX/claimed/LANDED seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops event `at`), so FIX rounds are in-clone lower bounds. n = 5 rows / 1 wave; every rate is a point or a labelled bracket, never a headline.
- **PLAN:** (1) freeze HEAD `67b8b52` and confirm the five land commits are in history and each names exactly one study file; (2) tabulate per row: filed decode, HEAD land commit + clock, branch/salvage commit + subject, patch-id and blob equality, board age at hub land, commit→hub-LANDED lag; (3) classify every branch→land pair as carry or double (two HEAD lands for one row, or two rows of one seat in the pass); (4) price the 5 emptied seats' refill rows from their row-id decodes as brackets against the hub window, and mark the 2 refill rows not reachable in this clone NIC; (5) compare wave-47 to the measured carry and refill series without extending any band from a bracket; (6) ranked recipe by deciding numbers; (7) hand the brief CHECK, the freshness tool and the full suite to the checker sub-agent; (8) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; every number traces to a tier label; `git status` shows only this study file as row work (the noted harness artifact aside); full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-15). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

When the wave-47 pass of 2026-12-15 lands 5 rows from 5 seats at hub 00:01:17-26Z (9 s window; proofs PASS), did any seat double-land, what rework paths followed — FIX rounds, patch-id carries, salvage commits, carrier forms, and refill-and-reclaim legs for the emptied seats — what were the recovery cycle times, and how does a 5-row/5-seat pass read against the measured carries (W37 0/3, W38 0/5, W39 0/4, W43b 0 evidenced) and the refill-filed series? Which single reporting rule keeps a branch/salvage commit plus its land commit from being miscounted as a double landing, and keeps a fast refill bracket from being written into the band as a point?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git at this freeze, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone / not reachable; censored = no resolving instant at freeze):

- **Freeze (tier M):** HEAD `67b8b52`, committer 2026-12-14T19:08:21-05:00 = 2026-12-15T00:08:21Z. The five wave-47 land commits are ancestors of HEAD; each is the only HEAD commit that touches its study file (`git log HEAD -- <path>` returns 1 commit per file).
- **Wave-47 pass (tier B):** 5 rows, 5 seats — git4, git8, git11, git19, git31 — hub LANDED 2026-12-15T00:01:17Z-00:01:26Z (9 s window, per this row's brief), proofs PASS. The 5 seats are distinct, so the brief's seat list evidences 0 same-pass doubles.
- **Land commits (tier M):** git8 `8a01380` 2026-12-14T23:44:47Z; git19 `f1bca8c` 23:58:39Z; git11 `4da38c0` 23:58:42Z; git4 `965de41` 23:58:51Z; git31 `7ba9043` 23:58:54Z. Git-land spread: 23:44:47Z → 23:58:54Z = 847 s (14 min 7 s).
- **Branch/salvage commits (tier M):** git4 `5b0e2ad` 23:50:59Z; git8 `50eeaab` 23:41:04Z; git11 `b84c607` 23:43:33Z (subject "t_2612142253556454ad: the agent left these changes uncommitted"); git19 `9ff1236` 23:42:10Z (same salvage subject for its row); git31 none in `--all`. Each branch/salvage commit is a different parent from its land commit, so the pair is a rebase/carry, not two landings.
- **Row sets (tier D):** wave-47 landed rows are the latest studies of the five seats: git4 `t_26121422535083905d` (filed 22:53:50Z), git8 `t_26121422535231092f` (22:53:52Z), git11 `t_2612142253556454ad` (22:53:55Z), git19 `t_261214194132194972` (19:41:32Z), git31 `t_26121423365841abfc` (23:36:58Z).
- **Refill rows (tier D):** the three refill rows reachable as branches in this clone decode to `t_2612150007325dbb92` 00:07:32Z, `t_2612150007331cb6c9` 00:07:33Z (this row, git8), `t_261215000822106624` 00:08:22Z. All three branches sit at base `67b8b52` with 0 commits at freeze, so no refill-landed leg exists yet. The other 2 of the 5 allocated refill rows are NIC in this clone.
- **Rework rounds (tier M):** commits naming each row id in `git log --all`; `git patch-id --stable` on the branch/salvage commit vs the land commit; blob identity via `git rev-parse <commit>:<path>`. An identical patch-id **and** identical blob means the land carried the row's content unchanged (clean carry, 0 content rework). "0 FIX rounds" is an in-clone lower bound; hub FIX notes are NIC.
- **Bands (carried, not rebuilt, never extended from a bracket):** doubles' filing-lag floor 546 s (band [546, 592] s, n=3 W1/D3/W7 per `studies/git8-double-landing-wave37-rework-1214.md`, 2026-12-14); all-measured refill-filed series [470, 592] s (n=5: W39 470, W38 473, W37 478, D3 546, D1 592, per `studies/git8-double-landing-wave43b-rework-1214.md`, 2026-12-14); doubles' landed-lag band [1773, 7100] s. No clock is pooled across tiers.

## Results

### 1. The wave-47 pass (tier B + tier M)

| Item | Value | Tier |
|---|---|---|
| Hub LANDED window | 2026-12-15T00:01:17Z-00:01:26Z (9 s) | B |
| Rows / seats | 5 / 5 distinct — git4, git8, git11, git19, git31 | B |
| Same-pass doubles | 0 evidenced (no seat repeats); in-clone check below | B |
| Land commits in HEAD | 5/5 (`8a01380`, `f1bca8c`, `4da38c0`, `965de41`, `7ba9043`) | M |
| Git-land spread | 23:44:47Z → 23:58:54Z = 847 s; hub window 9 s = 1.06% of the spread | M+B |
| Proofs | PASS (per brief) | B |

### 2. Per-row landing and rework path

| Seat | Row id (filed, D) | Land commit (M) | Branch/salvage commit (M) | Patch-id / blob | HEAD lands for row | Board age at hub land (min) | Commit→hub LANDED (s) |
|---|---|---|---|---:|---:|---:|---:|
| git4 | `t_26121422535083905d` (22:53:50Z) | `965de41` 23:58:51Z | `5b0e2ad` 23:50:59Z (direct) | `7a66aac…` / equal | 1 | 67.45-67.60 | 146-155 |
| git8 | `t_26121422535231092f` (22:53:52Z) | `8a01380` 23:44:47Z | `50eeaab` 23:41:04Z (direct) | `e53311b…` / equal | 1 | 67.42-67.57 | 990-999 |
| git11 | `t_2612142253556454ad` (22:53:55Z) | `4da38c0` 23:58:42Z | `b84c607` 23:43:33Z (**salvage**) | `21faaa0…` / equal | 1 | 67.37-67.52 | 155-164 |
| git19 | `t_261214194132194972` (19:41:32Z) | `f1bca8c` 23:58:39Z | `9ff1236` 23:42:10Z (**salvage**) | `2a1db8f…` / equal | 1 | 259.75-259.90 | 158-167 |
| git31 | `t_26121423365841abfc` (23:36:58Z) | `7ba9043` 23:58:54Z | none in `--all` | single commit | 1 | 24.32-24.47 | 143-152 |

Medians (midpoints, n=5): board age 67.50 min (range 24.32-259.90); commit→hub LANDED 159.5 s (range 143-999; the 23:58 cluster of 4 rows is 143-167 s). All 5 land commits touch exactly one study `.md` (176 / 139 / 121 / 177 / 151 added lines), so the carrier form is a single study-file land in every case.

### 3. Carry vs double (the deciding distinction)

| Row | Branch/salvage commit diff | Land commit diff | Same patch-id | Same blob | Verdict |
|---|---|---|---|---:|---:|---|
| git4 | 1 file, 139+ | 1 file, 139+ | yes | yes | carry (1 landing, not 2) |
| git8 | 1 file, 176+ | 1 file, 176+ | yes | yes | carry (1 landing, not 2) |
| git11 | 1 file, 121+ | 1 file, 121+ | yes | yes | carry (1 landing, not 2) |
| git19 | 1 file, 177+ | 1 file, 177+ | yes | yes | carry (1 landing, not 2) |
| git31 | — | 1 file, 151+ | — | — | single land |

- Same-pass double (two rows of one seat in the pass): **0/5**.
- Double land of one row (two HEAD commits for one row): **0/5**.
- Carry pairs with byte-identical content: **4/4** (`e53311b6…`, `7a66aac0…`, `21faaa02…`, `2a1db8f8…`, each equal on both sides; blobs `1768e739…`, `f4bce645…`, `b218dc9f…`, `5a0512b6…`).
- Salvage-path share: **2/5 = 40%** (git11, git19); both salvaged 15-16 min before the 23:58 land cluster (+909 s and +989 s from salvage to land). The two direct branch commits applied in 472 s (git4) and 223 s (git8). The gap is queue position inside the 23:58 cluster, not evidence that salvage is slower.

### 4. Recovery cycle times for the 5 emptied seats (tier D over tier B window; censored legs marked)

| Refill row | Decode → filed | Spot | Refill-filed lag | Note |
|---|---|---|---:|---|
| `t_2612150007325dbb92` | 00:07:32Z | near | [366, 375] s | seat NIC (sibling) |
| `t_2612150007331cb6c9` | 00:07:33Z | this row (git8) | [367, 376] s | bracket; git8's own land instant inside the hub window |
| `t_261215000822106624` | 00:08:22Z | far | [416, 425] s | seat NIC (sibling) |
| 2 further refill rows | NIC | — | NIC | not reachable in this clone |
| Refill batch | 00:07:32Z → 00:08:22Z | 3/5 | **[366, 425] s (6.10-7.08 min)** | bracket, not a point |

git8-specific point: its git land commit `8a01380` 23:44:47Z → this row filed 00:07:33Z = **1366 s (22.77 min)** on the git-clock→filing clock. Against the bands: [366, 425] s sits 121-180 s under the 546 s doubles floor, and 45-104 s under the 470 s all-measured floor. It is a bracket, so it is recorded and **not** used to extend either band.

Successive git8 refill cycles: W43b [340, 372] s → W47 [367, 376] s (delta +27 s / +4 s at the two bounds) — a stable ~6-min refill cadence across the two waves, both below the 546 s floor. Refill-landed leg: all 3 reachable refill branches still sit at base `67b8b52` with 0 commits at freeze, so the leg is censored; this row's own land leg is censored by construction.

### 5. Series context (carried from dated sibling studies, not remeasured)

| Wave | Pass shape | FIX rounds (in-clone) | Carries | Salvage/rescue | Refill-filed |
|---|---|---|---:|---:|---|---:|
| W37 (2026-12-14) | 3 rows / 3 seats | 0/3 | 3/3 | 0 | 478 s |
| W38 (2026-12-14) | 5 rows / 5 seats | 0/5 (+1 FIX on a carry row) | NIC | 0 | 473 s |
| W39 (2026-12-14) | 4 rows / 4 seats | 0/4 | 4/4 | 1 rescue (`406cd6f`) | 470 s |
| W43b (2026-12-14) | 15 rows / 15 seats | NIC | NIC | NIC | [340, 372] s (git8) |
| **W47 (2026-12-15)** | **5 rows / 5 seats** | **0/5** | **4/4** | **2/5 salvage** | **[366, 425] s batch** |

Wave-47 extends the no-double series (0 same-pass doubles in every measured pass since wave-29) and lifts the measured salvage share to 40%, the highest in the series.

## Findings

1. **Wave-47 is not a double landing: 5 rows, 5 distinct seats, 0 same-pass doubles, 0 duplicate HEAD lands.** The brief's seat list has no repeat, and the in-clone per-file history is stronger: exactly one HEAD commit touches each of the five study files. A wave with one land per row is a single-cohort pass, not a double.

2. **The branch commit plus the land commit is a carry, not a second landing.** For 4/5 rows the branch/salvage commit and the land commit have identical patch-ids and identical blobs (4/4), on different parents. Counting commits instead of landings would misreport 4 carries as 4 doubles. git31 has no branch commit in `--all` and is a single land.

3. **Salvage is a real wave-47 rework path and a FIX count misses it.** git11 and git19 were branch-carried by "the agent left these changes uncommitted" commits (2/5 = 40%) before their land commits 909 s / 989 s later. In-clone FIX rounds are 0/5 and carry pairs are clean 4/4, so the only visible rework cost is the salvage path plus queue position.

4. **The hub window compresses an 847 s git-land spread into 9 s (1.06%).** Four rows landed at 23:58:39-54Z and were confirmed 143-167 s later; git8 landed 14 min earlier (23:44:47Z) and was confirmed 990-999 s later. Reading the hub window as the land cost would underprice git8's queue wait by ~14 min.

5. **Recovery is fast and bracketed: refill batch [366, 425] s (6.1-7.1 min), git8 [367, 376] s.** This is below the 546 s doubles floor and the 470 s all-measured floor, but every value is a bracket over the 9 s hub window, so none extends a band. git8's two successive cycles (W43b [340, 372] s, W47 [367, 376] s) are stable within 27 s, and its git-land→filing leg is 1366 s.

6. **The refill leg is not yet a recovery.** All three reachable refill rows are at base `67b8b52` with 0 commits at freeze; the refill-landed leg and this row's own land leg are censored, not zero. Two of the five refill rows are NIC in this clone.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Count landings, not commits: a branch/salvage commit plus a land commit with identical patch-id and identical blob is ONE landing (a carry); a double needs two HEAD land commits for one row, or two rows of one seat inside one pass. Report the six fields for every allocated wave even when the answer is "no double".** | W47: 5 rows / 5 seats / 0 same-pass doubles; 0 rows with 2 HEAD lands; 4/4 branch→land pairs identical patch-id and blob (`e53311b…`, `7a66aac0…`, `21faaa02…`, `2a1db8f8…`); git31 single. Counting commits instead would report 4 false doubles. |
| 2 | **Price a salvage commit ("the agent left these changes uncommitted") as a rework path next to FIX rounds; a zero FIX count does not mean zero rework.** | W47 salvage 2/5 = 40% (git11 `b84c607` 23:43:33Z → land +909 s; git19 `9ff1236` 23:42:10Z → land +989 s) vs W39 1/4 rescue; in-clone FIX 0/5; carries clean 4/4. |
| 3 | **Report the refill-filed leg as a bracket when the per-seat hub land instant is unknown; never write a bracket into the band as a point.** | W47 batch [366, 425] s; git8 [367, 376] s; W43b git8 [340, 372] s; floors 546 s (doubles, n=3) and 470 s (all measured, n=5). Brackets recorded, bands not extended. |
| 4 | **Keep the git-land spread and the hub LANDED window as separate clocks.** | W47 git spread 847 s (23:44:47Z → 23:58:54Z) vs hub window 9 s (00:01:17-26Z) = 1.06%; commit→hub lag 143-167 s for the 23:58 cluster vs 990-999 s for git8. |
| 5 (REJECTED) | **Call wave-47 a double landing because each row shows two commits, or extend the refill band from a [366, 425] s bracket.** | Patch-id and blob equal 4/4 on different parents prove carry, not a second land; the bracket's upper bound is 45 s under the 470 s floor and the per-seat land instant is unresolved, so no band point is earned. |

Winner: rule 1. It costs one six-field line per wave and one patch-id/blob check per row; it keeps a carry from being counted as a double, keeps salvage visible, and keeps a genuinely fast refill from being quoted as a band point. Rules 2-4 supply the rework path, the bracket discipline and the two-clock separation; rule 5 is the disqualified reading.

Measurable check for the winner (DONE WHEN for its follow-up): at the next allocated wave, the retro output prints per row the branch/salvage commit and land commit with patch-id and blob equality, the HEAD-land count, the pass shape, the salvage count, and the refill-filed bracket against both floors; a double flag appears only for two HEAD land commits on one row or two rows of one seat in the pass. Recomputing at freeze `67b8b52` (2026-12-15T00:08:21Z) must reproduce W47 5 rows/5 seats/0 doubles, 4/4 carries, 2/5 salvage, refill [366, 425] s, exactly as above.

## Limits / unscanned scope

- **One wave, n=5 rows.** Every rate is a point or bracket; nothing is headline-grade. The strength is the direction of the result (zero doubles, clean carries, fast refill), not a precise value.
- **Hub instants are NIC.** Per-row hub READY/FIX/claimed/LANDED seconds are not in this clone (`burst/supervisor.py:102-106` drops event `at`); the hub window 00:01:17-26Z is brief-relayed (tier B) and per-row order inside its 9 s is not reconstructible. In-clone FIX rounds are lower bounds; "0/5" means none evidenced, not none possible.
- **Refill-row seats are only partly mapped.** This row is git8's refill; the two sibling refill row ids are decode-dated but their seat labels are not in the brief or the clone. The other 2 of 5 refill rows are NIC.
- **Recovery is not complete at freeze.** The three reachable refill branches sit at base `67b8b52` with 0 commits; their land legs and this row's own land leg are censored by construction.
- **Brackets are not band extensions.** [366, 425] s and git8's [367, 376] s are below the 546 s / 470 s floors but are recorded only; the doubles' landed-lag band [1773, 7100] s is untouched and no value is applied to a wave-47 seat without a resolving instant.
- **Wave ids are brief-assigned.** The engine wave id is NIC; "wave-47" is the brief's label for the 00:01:17-26Z hub confirmation of five commits already in HEAD (23:44:47-23:58:54Z). A hub-side re-land after 00:01 is not in this clone.
- **Git-clock vs board-clock.** Board ages use tier-D filing decodes against the tier-B hub window; they are not commit clocks. Land and commit clocks are tier M. No clock is pooled across tiers.
- **Scope artifact.** `opencode.json` carries a pre-existing unstaged harness edit in this worktree; it is not row work, is left untouched and is never staged or committed by this row.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill5 cycle464, allocation git8 double-landing-wave47-rework): 5 rows landed git at 2026-12-15T00:01:17-26Z hub (seats git4, 8, 11, 19, 31; 5 distinct; proofs PASS); zero-open git4,8,11,19,31; 5 refill allocations | 2026-12-15 | tool (row brief) | Hub LANDED window, seat list, proofs, refill allocations |
| S2 | `git log --all`/`git log HEAD -- <path>` recomputed this run at freeze HEAD `67b8b52` (committer 2026-12-14T19:08:21-05:00 = 2026-12-15T00:08:21Z): land commits `8a01380` 23:44:47Z, `f1bca8c` 23:58:39Z, `4da38c0` 23:58:42Z, `965de41` 23:58:51Z, `7ba9043` 23:58:54Z; branch/salvage commits `50eeaab` 23:41:04Z, `9ff1236` 23:42:10Z, `b84c607` 23:43:33Z, `5b0e2ad` 23:50:59Z; one HEAD commit per study file | 2026-12-15 | tool (git measurement) | All tier-M clocks, land counts, carrier forms |
| S3 | `git patch-id --stable` and `git rev-parse <commit>:<path>` computed this run: 4/4 branch→land pairs identical (`e53311b…`, `7a66aac0…`, `21faaa02…`, `2a1db8f8…`; blobs `1768e739…`, `f4bce645…`, `b218dc9f…`, `5a0512b6…`) | 2026-12-15 | tool (git measurement) | Carry-vs-double boundary |
| S4 | Suffix decode (tier D) computed this run: `t_2612150007325dbb92` 00:07:32Z, `t_2612150007331cb6c9` 00:07:33Z, `t_261215000822106624` 00:08:22Z (first 12 digits YYMMDDHHMMSS UTC); method `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10) | 2026-12-10 / 2026-12-15 | method | Refill filing instants, brackets |
| S5 | `studies/git8-double-landing-wave43b-rework-1214.md` (2026-12-14): git8 refill-filed bracket [340, 372] s; all-measured filing series [470, 592] s (n=5) | 2026-12-14 | method | Successive git8 cycle, upper floor |
| S6 | `studies/git8-double-landing-wave37-rework-1214.md` (2026-12-14): W37 3 rows/3 seats, 0/3 FIX, 3/3 patch-id carries, 478 s refill-filed; doubles floor 546 s (band [546, 592] s, n=3) | 2026-12-14 | method | Carry and refill comparators, doubles floor |
| S7 | `studies/git1-double-landing-wave38-rework-1214.md` (2026-12-14): W38 5 rows/5 seats, 0/5 in-clone FIX (+1 FIX on a carry row), 473 s refill-filed, 470 s fill-batch | 2026-12-14 | method | Refill series, FIX-on-carry precedent |
| S8 | `studies/git8-double-landing-wave39-rework-1214.md` (2026-12-14): W39 4 rows/4 seats, 0/4 FIX, 4/4 carries, git36 rescue (`406cd6f`), 470 s refill-filed | 2026-12-14 | method | Rescue precedent, fastest carry series |
| S9 | `studies/same-seat-double-landing-1210.md` (2026-12-10): same-seat-double queue law and carry-vs-double boundary | 2026-12-10 | method | Double definition |
| S10 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), re-read 2026-12-15: per-row hub READY/FIX/claimed/LANDED seconds absent from this clone | 2026-12-15 | tool | NIC proof for hub instants; FIX lower bound |
| S11 | `git rev-parse burst/t_2612150007325dbb92 burst/t_2612150007331cb6c9 burst/t_261215000822106624` re-read 2026-12-15: all three at base `67b8b52`, 0 commits | 2026-12-15 | tool (git measurement) | Refill-landed leg censored, not zero |

Dated tally: S1-S11 = 11 dated sources, 2026-12-10 to 2026-12-15, inside the 60-day tool threshold at reference date 2026-12-15.

## CHECK

Brief CHECK: `test -f studies/git8-double-landing-wave47-rework-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-double-landing-wave47-rework-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git8-double-landing-wave47-rework-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git8-double-landing-wave47-rework-1214.md`; the harness `opencode.json` edit is pre-existing, left untouched and never staged.

## FILES

studies/git8-double-landing-wave47-rework-1214.md (new, this file only)
