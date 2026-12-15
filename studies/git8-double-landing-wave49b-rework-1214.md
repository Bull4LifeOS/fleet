# SL-GOAL study: git8 double-landing wave49b rework paths — 13 rows / 13 seats in a 29-second train, 0 HEAD duplicates, 9 branch carries measured at the 00:29Z freeze and 0 branch refs left at the 01:43Z re-run, refill recovery 10/13 landed at filed->land median 1294 s (fill13 cycle467)

Slug: `git8-double-landing-wave49b-rework-1214` · Seat: git8 · This row: `t_261215003716fb0e08` (SL-GOAL fill13 cycle467; allocation git8 double-landing-wave49b-rework; filed 2026-12-15T00:37:16Z by row-id decode, tier D) · Date: 2026-12-15

FILES: studies/git8-double-landing-wave49b-rework-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first action, left untouched and never staged; same precedent as `studies/git8-double-landing-wave47-rework-1214.md:7`, 2026-12-15).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: for the wave-49 second cohort — the seats emptied when 13 rows landed git at hub 2026-12-15T00:31:16-43Z (seats git1,8,11,12,13,14,15,16,17,18,19,20,31; proofs PASS) — did any seat double-land, what rework paths followed (branch carries, salvage commits, carrier forms on the pass rows; refill-and-reclaim legs for the emptied seats afterwards), what were the recovery cycle times, and how does a 13-row/13-seat pass read against the measured carries and salvage shares of waves 37/38/39/43b/47? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations. **Operational b-slice, fixed here:** following the wave-46b precedent (`studies/git7-claimed-to-land-cycle-time-wave46b-1214.md:21,51`, 2026-12-14) and the sibling read (`studies/git12-claimed-to-land-cycle-time-wave49b-1214.md:14,64`, 2026-12-15), the wave-49b cohort is the zero-open-at-probe slice of the wave-49 landing cohort; this brief names no still-covered exclusion, so the slice is 13/13 = 100% of the cohort at probe. Sibling git1 owns the first-cohort double-landing read of the same event (in flight: no wave-49 double-landing file in this clone at freeze, measured 2026-12-15); this file is gap-only against it and against the other eleven fill13 facets.
- **BEST:** Reuse, do not rebuild. The six-field double-landing reporting form, the tier labels and the carry-vs-double boundary are owned by `studies/git8-double-landing-wave47-rework-1214.md` (2026-12-15) and its predecessors wave43b/wave39/wave38/wave37 (all 2026-12-14); the same-seat-double queue law by `studies/same-seat-double-landing-1210.md` (2026-12-10); the row-id decode by `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10); the wave-49 train, cohort reconstruction and b-slice by `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md` (2026-12-15) and `studies/git20-pulse-release-outcomes-wave49-1214.md` (2026-12-15). Gap only this file fills: (1) wave-49b's carry evidence was measured at the 00:29:08Z freeze (9/9 identical patch-id and blob, `studies/git20-pulse-release-outcomes-wave49-1214.md:14,101`, 2026-12-15) but **0 of the 9 branch refs survive at the 01:43:42Z re-run** — the first allocated wave where the carry-vs-double proof itself expires between freezes, so salvage share is NIC here and the capture-at-freeze rule is load-bearing; (2) at this later freeze the refill leg is no longer censored: 10/13 refill rows have landed in HEAD (filed->land median 1294 s, n=10), so recovery can be priced instead of bracketed for the landed subset; (3) git8's own refill leg is now priced on two clocks (hub-end->filed 333 s here; filed->land censored by construction).
- **DATA:** Measured 2026-12-15 in this worktree at freeze HEAD `0497e03` (committer 2026-12-14T20:43:42-05:00 = 2026-12-15T01:43:42Z). Tier M: `git log HEAD` / `git log --all` committer clocks, `git log HEAD --grep=<row id>` naming counts, `git show --stat`, `git patch-id --stable` attempted on every branch commit still reachable (0 of 13 cohort rows have a reachable branch commit at this freeze — see Results §3). Tier D: row-id filing decodes (first 12 digits after `t_` as YYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10). Tier B: hub LANDED window 2026-12-15T00:31:16-43Z, the 13-seat list, proofs PASS, probe claimed15/todo24/blocked15, zero-open exactly those 13 seats, doubles list and blocked15 list — all from this row's brief. Tier M-cited: the 00:29:08Z-freeze branch-carry measurement of `studies/git20-pulse-release-outcomes-wave49-1214.md:14,54-68,101` (2026-12-15), quoted as a dated prior measurement, never re-claimed as re-verified. Per-row hub READY/FIX/claimed/LANDED seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops event `at`), so FIX rounds are in-clone lower bounds. n = 13 rows / 1 wave for the pass; n = 10 refills for the landed recovery leg.
- **PLAN:** (1) freeze HEAD `0497e03` and confirm the 13 land commits are HEAD ancestors, each naming its row id exactly once in HEAD; (2) tabulate per row: filed decode, land commit + clock, branch-carry status at the 00:29Z freeze (cited) vs `--all` naming at this freeze (measured), HEAD-land count, board age, commit->hub bracket; (3) classify every row as carry / single / double and price the salvage share honestly (NIC if branch subjects are unreachable); (4) price the refill legs: hub-end->filed for every refill row with a known filing, filed->land for the subset landed in HEAD at freeze, censored legs marked; (5) compare wave-49b to the W37-W47 series without pooling subsets or extending bands from censored legs; (6) ranked recipe by deciding numbers; (7) hand the brief CHECK, the freshness tool and the full suite to the checker sub-agent; (8) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; every number traces to a tier label and a denominator; `git status` shows only this study file as row work (the noted harness artifact aside); full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-15). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

DECIDED (H05): price wave-49b landings at tier M (HEAD commits naming each row id) joined to tier-B hub window/probe; count a duplicate only as two HEAD land commits for one row, or two rows of one seat in the pass (boundary owned by `studies/git8-double-landing-wave47-rework-1214.md`, 2026-12-15); quote the 9 branch carries from the dated 00:29:08Z measurement (`studies/git20-pulse-release-outcomes-wave49-1214.md`, 2026-12-15) labelled tier M-cited, because the branch refs are unreachable at this freeze — never upgraded to re-verified, and never read as zero carries.

## Question

When the wave-49 pass of 2026-12-15 lands 13 rows from 13 seats at hub 00:31:16-43Z (27 s window; proofs PASS), did any seat double-land, what rework paths followed — branch carries, salvage commits, carrier forms, and refill-and-reclaim legs for the emptied seats afterwards — what were the recovery cycle times, and how does a 13-row/13-seat second-cohort (zero-open slice) pass read against the measured carries (W37 3/3, W39 4/4, W47 4/4) and salvage shares (W47 2/5) of the earlier waves? Which single reporting rule keeps a branch commit plus its land commit from being miscounted as a double landing — including after the branch refs have been cleaned up — and keeps a subset refill median from being written into the band as a cohort point?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git at this freeze, tier M-cited = measured in-clone at an earlier dated freeze and quoted, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone / not reachable; censored = no resolving instant at freeze):

- **Freeze (tier M):** HEAD `0497e03`, committer 2026-12-14T20:43:42-05:00 = 2026-12-15T01:43:42Z. All 13 wave-49 land commits and 10 of the 13 fill13 refill land commits are HEAD ancestors at freeze.
- **Wave-49 pass (tier B):** 13 rows, 13 seats — git1,8,11,12,13,14,15,16,17,18,19,20,31 — hub LANDED 2026-12-15T00:31:16Z-00:31:43Z (27 s window, per this row's brief), proofs PASS; at probe claimed15/todo24/blocked15 with zero-open exactly those 13 seats; doubles list git2,3,9,10,21,24,27,34,40,42 (semantics undefined in-clone, quoted never counted); blocked15 rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (cite only). The 13 seats are distinct, so the brief's seat list evidences 0 same-pass doubles.
- **Wave-49b slice (this study):** the zero-open-at-probe seats of the cohort = 13/13 = 100% (STUDY note, ASKS). "Second cohort" is a second allocation read of the same landing event, not a time-subset.
- **Land commits (tier M):** the contiguous HEAD-ancestry train after `6a29207` (2026-12-15T00:13:48Z, 891 s before): git31 `49b5c05` 00:28:39Z, git1 `1c0e005` 00:28:40Z, git15 `c860111` 00:28:42Z, git8 `0238d4d` 00:28:44Z, git13 `25462c9` 00:28:47Z, git17 `539a19d` 00:28:50Z, git18 `fd426d9` 00:28:52Z, git16 `0602af3` 00:28:54Z, git14 `077e89b` 00:28:55Z, git19 `03b1ba0` 00:28:57Z, git12 `9dbed18` 00:29:00Z, git20 `a765c03` 00:29:02Z, git11 `9f8ddf0` 00:29:08Z. Span 29 s; successive gaps 1,2,2,3,3,2,2,1,2,3,2,6 s. Commit->hub any-pairing bracket [128, 184] s (`studies/git12-claimed-to-land-cycle-time-wave49b-1214.md:55,161`, 2026-12-15; order-preserved endpoints 157 s / 155 s). Each land commit touches exactly 1 file; 12/13 are study-form, git1's `1c0e005` is an SL-C CHECK commit on `skills/superleader/references/loop.md` (5 insertions, 5 deletions).
- **Branch commits (tier M-cited + tier M):** at freeze `9f8ddf0` (2026-12-15T00:29:08Z), 9/13 rows also had a branch-only commit naming the row id and 9/9 pairs were identical on `git patch-id --stable` and blob (`studies/git20-pulse-release-outcomes-wave49-1214.md:14,101`, 2026-12-15). At this freeze (`0497e03`, 2026-12-15T01:43:42Z) `git log --all --grep=<row id>` returns exactly 1 commit per cohort row (the land commit): 0 branch commits are reachable, `git for-each-ref` holds no `burst/t_<cohort row>` ref, and `git fsck --unreachable` returns none. Patch-id/blob re-verification at this freeze is therefore impossible for any row; branch subjects (direct vs salvage) are NIC.
- **HEAD-land count (tier M):** commits in HEAD naming the row id (`git log HEAD --grep=<row id>`). This is the landing count for every row, including git1 (per-file history of `loop.md` is not a landing count: 37 HEAD commits touch that file across all rows).
- **Refill rows (tier D + tier M):** the fill13 cycle467 replacement rows, one per emptied seat. Known filings at freeze: 10 landed refill rows (git11,12,13,14,16,17,18,19,20,31; filed 00:37:18-34Z, landed 00:58:43Z-01:00:06Z), this row (git8, filed 00:37:16Z, land censored by construction), and one unattributed branch row `t_261215003715cd81f6` (filed 00:37:15Z, 0 commits naming it in `--all` at freeze, seat NIC — never assigned by batch order). 1 of 13 refill filings is absent from this clone (NIC). Denominators are stated per leg, never pooled into a cohort median over censored rows.
- **Rework rounds (tier M):** commits naming each row id in HEAD / `--all`; patch-id and blob equality where both sides are reachable. An identical patch-id **and** identical blob means the land carried the row's content unchanged (clean carry, 0 content rework). "0 extra rounds evidenced" is an in-clone lower bound; hub FIX notes are NIC.
- **Bands (carried, not rebuilt, never extended from a subset):** doubles' filing-lag floor 546 s (band [546, 592] s, n=3, per `studies/git8-double-landing-wave37-rework-1214.md`, 2026-12-14); all-measured refill-filed series [470, 592] s (n=5, per `studies/git8-double-landing-wave43b-rework-1214.md`, 2026-12-14). No clock is pooled across tiers; window-end-anchored lags are labelled with their anchor.

## Results

### 1. The wave-49b pass (tier B + tier M)

| Item | Value | Tier |
|---|---|---|
| Hub LANDED window | 2026-12-15T00:31:16Z-00:31:43Z (27 s) | B |
| Rows / seats | 13 / 13 distinct — git1,8,11,12,13,14,15,16,17,18,19,20,31 | B |
| Same-pass doubles | 0 evidenced (no seat repeats); in-clone check below | B |
| Land commits in HEAD | 13/13, one HEAD commit naming each row id | M |
| Git-land spread | 00:28:39Z → 00:29:08Z = 29 s (gaps 1-6 s); hub window 27 s = 93.1% of the spread | M+B |
| Commit->hub leg | [128, 184] s any-pairing; endpoints 157 s (first) / 155 s (last) if order preserved | M+B |
| Proofs | PASS (per brief) | B |

### 2. Per-row landing and rework path

| Seat | Row id (filed, D) | Land commit (M) | Branch commit at 00:29:08Z freeze (M-cited) | `--all` naming at 01:43:42Z freeze (M) | HEAD lands | Board age at commit (min) | Commit->hub (s) |
|---|---|---|---|---:|---:|---:|---:|
| git31 | `t_261215000738f1d130` (00:07:38Z) | `49b5c05` 00:28:39Z | none (single) | 1 | 1 | 21.02 | [157, 184] |
| git1 | `t_261215000822106624` (00:08:22Z) | `1c0e005` 00:28:40Z | none (single) | 1 | 1 | 20.30 | [156, 183] |
| git15 | `t_2612142327095ec8a2` (23:27:09Z, 12-14) | `c860111` 00:28:42Z | carry (patch-id + blob equal) | 1 | 1 | 61.55 | [154, 181] |
| git8 | `t_2612150007331cb6c9` (00:07:33Z) | `0238d4d` 00:28:44Z | none (single) | 1 | 1 | 21.18 | [152, 179] |
| git13 | `t_2612142327065fc6da` (23:27:06Z, 12-14) | `25462c9` 00:28:47Z | none (single) | 1 | 1 | 61.68 | [149, 176] |
| git17 | `t_261214233655ec6815` (23:36:55Z, 12-14) | `539a19d` 00:28:50Z | carry | 1 | 1 | 51.92 | [146, 173] |
| git18 | `t_2612142253567dea26` (22:53:56Z, 12-14) | `fd426d9` 00:28:52Z | carry | 1 | 1 | 94.93 | [144, 171] |
| git16 | `t_261214232711e51207` (23:27:11Z, 12-14) | `0602af3` 00:28:54Z | carry | 1 | 1 | 61.72 | [142, 169] |
| git14 | `t_2612142327087f052b` (23:27:08Z, 12-14) | `077e89b` 00:28:55Z | carry | 1 | 1 | 61.78 | [141, 168] |
| git19 | `t_261215000737ad46b6` (00:07:37Z) | `03b1ba0` 00:28:57Z | carry | 1 | 1 | 21.33 | [139, 166] |
| git12 | `t_26121423270418cd67` (23:27:04Z, 12-14) | `9dbed18` 00:29:00Z | carry | 1 | 1 | 61.93 | [136, 163] |
| git20 | `t_2612142253582cc638` (22:53:58Z, 12-14) | `a765c03` 00:29:02Z | carry | 1 | 1 | 95.07 | [134, 161] |
| git11 | `t_2612150007351f4250` (00:07:35Z) | `9f8ddf0` 00:29:08Z | carry | 1 | 1 | 21.55 | [128, 155] |

Medians (n=13): board age 61.55 min (range 20.30-95.07, spread 74.77 min, git15's row is the median); commit->hub endpoints 155-157 s if order preserved. All 13 land commits touch exactly one file (12 study files + git1's `loop.md`). Carrier form is a single-file land in every case.

### 3. Carry vs double (the deciding distinction — and its expiring proof)

| Row class | n | At 00:29:08Z freeze (M-cited, `studies/git20-pulse-release-outcomes-wave49-1214.md:14,101`) | At 01:43:42Z freeze (M, this run) | Verdict |
|---|---:|---|---|---|
| Branch carry (branch commit + land commit, identical patch-id and blob) | 9/13 | `--all` naming = 2, patch-id + blob equal 9/9 | `--all` naming = 1 (branch refs gone) | 1 landing each (carry) |
| Single land (no branch commit) | 4/13 | `--all` naming = 1 (git1, git8, git13, git31) | `--all` naming = 1 | 1 landing each |
| Double land (two HEAD lands for one row) | 0/13 | 0 | 0 (HEAD naming = 1 for 13/13) | — |
| Same-pass double (two rows of one seat) | 0/13 | 0 | 0 (13 distinct seats) | — |

- Same-pass double (two rows of one seat in the pass): **0/13**.
- Double land of one row (two HEAD commits naming the row id): **0/13**.
- Carry pairs with byte-identical content at the 00:29:08Z freeze: **9/9** (tier M-cited; per-pair patch-id/blob values are not republished in the citing study, so no hash is quoted here).
- Re-verification at 01:43:42Z: **0/9 branch commits reachable** — `git log --all` naming collapses from 2 to 1 for every carry row, exactly as if no branch commit had ever existed. A reader of only the later freeze would miscount the 9 carries as 9 singles (harmless here) — and, symmetrically, could never prove a reworked carry was not a double. The proof expired between freezes; that expiry is this cohort's new rework-path fact.
- Salvage-path share: **NIC for wave-49b**. The 9 branch subjects are not republished in the citing study and the commits are unreachable at this freeze, so direct vs salvage ("the agent left these changes uncommitted") cannot be split. Wave-47's measured salvage share was 2/5 = 40% (`studies/git8-double-landing-wave47-rework-1214.md:74`, 2026-12-15); no salvage number is carried into wave-49b.
- In-clone extra rounds naming cohort row ids beyond the land commit: **0 evidenced** at either freeze (branch carries are the lands' own originals, not extra rounds).

### 4. Recovery cycle times for the 13 emptied seats (tier D filings + tier M refill lands; censored legs marked)

Refill rows are the fill13 cycle467 replacements. Two legs are priced, each on its own stated denominator:

| Leg | n | Values | Median | Range |
|---|---:|---|---:|---|
| Hub window-end (00:31:43Z, B) -> refill filed (D), landed subset | 10/13 | 335, 336, 338, 340, 343, 345, 346, 348, 349, 351 s | **344 s** | 335-351 s |
| Hub window-end -> refill filed, all known filings (10 landed + this row 333 s + unattributed `t_261215003715cd81f6` 332 s) | 12/13 | 332, 333, 335, 336, 338, 340, 343, 345, 346, 348, 349, 351 s | 341.5 s | 332-351 s |
| Refill filed (D) -> refill land commit (M), landed subset | 10/13 | 1285, 1287, 1289, 1290, 1293, 1295, 1295, 1300, 1337, 1367 s | **1294 s (21.57 min)** | 1285-1367 s (82 s spread) |
| Hub window-end -> refill land (M), landed subset | 10/13 | 1620-1703 s | 1639.5 s | 1620-1703 s |

Per-row refill lands (tier M at freeze `0497e03`; all 10 rows: exactly 1 HEAD commit naming the refill row id, 0 duplicate refill lands):

| Seat | Refill row (filed, D) | Land commit (M) | Filed->land (s) | Hub-end->filed (s) |
|---|---|---|---:|---:|
| git11 | `t_2612150037185f5859` (00:37:18Z) | `f6dfc33` 00:58:43Z | 1285 | 335 |
| git13 | `t_2612150037211745cf` (00:37:21Z) | `48f8ac5` 00:58:50Z | 1289 | 338 |
| git14 | `t_2612150037238b1c81` (00:37:23Z) | `5ec2126` 00:58:53Z | 1290 | 340 |
| git19 | `t_261215003731adebea` (00:37:31Z) | `d6922bf` 00:58:58Z | 1287 | 348 |
| git17 | `t_261215003728e7ed1c` (00:37:28Z) | `85cc970` 00:59:01Z | 1293 | 345 |
| git18 | `t_2612150037290b1199` (00:37:29Z) | `c7e7b33` 00:59:04Z | 1295 | 346 |
| git16 | `t_261215003726e4f76a` (00:37:26Z) | `8f2214c` 00:59:06Z | 1300 | 343 |
| git20 | `t_261215003732687676` (00:37:32Z) | `aca5cf2` 00:59:07Z | 1295 | 349 |
| git31 | `t_261215003734384648` (00:37:34Z) | `f742805` 00:59:51Z | 1337 | 351 |
| git12 | `t_2612150037191f1c4d` (00:37:19Z) | `0649f6c` 01:00:06Z | 1367 | 336 |
| git8 | `t_261215003716fb0e08` (00:37:16Z) | censored (this row) | — | 333 |
| unattributed | `t_261215003715cd81f6` (00:37:15Z) | censored (0 commits at freeze) | — | 332 |
| 1 further refill | NIC | NIC | — | — |

Refill land train: 00:58:43Z -> 01:00:06Z = 83 s span (gaps 1-7 s inside the main 8-row cluster, then 44 s to git31 and 15 s to git12). The 10 landed refills are one tight train, not wave-43's two clusters at 3046-3055 s (n=3) / 3887-3901 s (n=2) (`studies/git20-pulse-release-outcomes-wave49-1214.md:118`, 2026-12-15) — wave-49b's filed->land leg is roughly a third of wave-43's.

git8-specific legs: hub-end->filed **333 s** (point, window-end anchor); git cohort land `0238d4d` 00:28:44Z -> this row filed 00:37:16Z = **512 s** on the git-clock->filing clock; filed->land censored by construction. Against the bands: the landed-subset refill median 344 s sits 126 s under the 470 s all-measured floor and 202 s under the 546 s doubles floor, but it is a 10/13 subset median with 3 legs censored/absent, so it is recorded and **not** used to extend either band.

### 5. Series context (carried from dated sibling studies, not remeasured)

| Wave | Pass shape | FIX rounds (in-clone) | Carries | Salvage/rescue | Refill-filed |
|---|---|---|---:|---|---:|
| W37 (2026-12-14) | 3 rows / 3 seats | 0/3 | 3/3 | 0 | 478 s |
| W38 (2026-12-14) | 5 rows / 5 seats | 0/5 (+1 FIX on a carry row) | NIC | 0 | 473 s |
| W39 (2026-12-14) | 4 rows / 4 seats | 0/4 | 4/4 | 1 rescue (`406cd6f`) | 470 s |
| W43b (2026-12-14) | 15 rows / 15 seats | NIC | NIC | NIC | [340, 372] s (git8) |
| W47 (2026-12-15) | 5 rows / 5 seats | 0/5 | 4/4 | 2/5 salvage | [366, 425] s batch |
| **W49b (2026-12-15)** | **13 rows / 13 seats** | **0 evidenced** | **9/9 (M-cited)** | **NIC (refs expired)** | **344 s median, landed subset n=10** |

Wave-49b extends the no-double series (0 same-pass doubles, 0 duplicate HEAD lands in every measured pass since wave-29) to the largest measured pass on this slug yet (13 rows), and is the first where the carry proof could not be re-derived at a later freeze.

## Findings

1. **Wave-49b is not a double landing: 13 rows, 13 distinct seats, 0 same-pass doubles, 0 duplicate HEAD lands.** The brief's seat list has no repeat, and HEAD naming is stronger: exactly one HEAD commit names each of the 13 row ids at both the 00:29:08Z and 01:43:42Z freezes. A pass with one land per row is a single-cohort pass, however many branch commits preceded the lands.

2. **The branch commit plus the land commit is a carry, not a second landing — 9/9 at the landing freeze.** For 9/13 rows the branch commit and the land commit had identical patch-ids and blobs at freeze `9f8ddf0` (2026-12-15T00:29:08Z, tier M-cited). Counting commits at that freeze would misreport 9 carries as 9 doubles on a wave with zero duplicate landings. The other 4 rows (git1, git8, git13, git31) are single lands.

3. **The carry proof expires when branch refs are cleaned up — measurably, within ~75 minutes.** At freeze `0497e03` (2026-12-15T01:43:42Z) 0/9 branch commits are reachable in `--all` and no cohort branch ref exists, so patch-id/blob equality and the direct-vs-salvage split cannot be re-derived. Wave-47's branch commits were still reachable at its freeze; wave-49b is the first cohort where a later reader sees 9 apparent singles and cannot prove carry vs rework. Evidence of a carry must be captured (patch-id, blob, subject) at the landing freeze or it is gone.

4. **Salvage is NIC here, and a FIX count would miss it anyway.** Wave-47 priced salvage at 2/5 (40%) from branch subjects (`studies/git8-double-landing-wave47-rework-1214.md:74`, 2026-12-15). For wave-49b the branch subjects are unreachable and unpublished, so the salvage share is honestly NIC — not zero. In-clone extra rounds are 0 evidenced at both freezes; hub FIX notes are NIC in this clone either way.

5. **Recovery is priced, tight, and subset-bound: refill filed->land median 1294 s (n=10 landed), spread only 82 s.** The 10 landed refills filed within 16 s (00:37:18-34Z) and landed in one 83 s train (00:58:43Z-01:00:06Z) at 1285-1367 s each — about a third of wave-43's 3046-3901 s clusters. Hub-end->filed is 335-351 s on the same subset (median 344 s), matching the 343 s n=9 read at the earlier freeze (`studies/git20-pulse-release-outcomes-wave49-1214.md:118`, 2026-12-15). But 3/13 refill legs are censored or absent at freeze (git8 this row, 1 unattributed branch row, 1 filing NIC), so 344 s / 1294 s are landed-subset medians, never cohort medians, and neither extends a band.

6. **The two clocks stay separate and both compress.** Git train 29 s vs hub window 27 s (93.1%) with leg [128, 184] s; refill train 83 s absorbs filed->land legs of 1285-1367 s. Reading either window as the land cost would underprice the queue wait by ~21 min (refill) to ~95 min (cohort board ages 20.30-95.07 min).

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Count landings, not commits: a branch commit plus a land commit with identical patch-id and identical blob is ONE landing (a carry); a double needs two HEAD land commits for one row, or two rows of one seat inside one pass. Capture the branch subject, patch-id and blob at the landing freeze — before branch cleanup — and report the six fields for every allocated wave even when the answer is "no double".** | W49b: 13 rows / 13 seats / 0 same-pass doubles; 0 rows with 2 HEAD lands at either freeze; 9/9 branch->land pairs identical patch-id and blob at 00:29:08Z (tier M-cited); 4 singles (git1, git8, git13, git31). Counting commits at the landing freeze would report 9 false doubles; re-deriving ~75 min later would report 9 false singles with the salvage split lost. |
| 2 | **Snapshot carry evidence at the landing freeze; treat expired branch refs as NIC, never as zero carries or zero salvage.** | W49b re-run at 01:43:42Z: 0/9 branch commits reachable, 0 cohort branch refs, salvage NIC vs W47's measured 2/5 = 40% (`studies/git8-double-landing-wave47-rework-1214.md:74`, 2026-12-15). A later freeze that silently reads "no branch commit" manufactures a clean-carry history that was never measured. |
| 3 | **Price salvage commits and branch subjects as rework paths next to FIX rounds; a zero FIX count does not mean zero rework, and an unknown subject does not mean a direct commit.** | W47 salvage 2/5 = 40% (git11 `b84c607` -> land +909 s; git19 `9ff1236` -> land +989 s) vs W39 1/4 rescue; W49b in-clone extra rounds 0 evidenced, salvage NIC (9 branch subjects unreachable). |
| 4 | **Report each recovery leg on its own stated denominator and anchor; never write a landed-subset median into the band as a cohort point.** | Landed subset n=10/13: hub-end->filed median 344 s (335-351 s), filed->land median 1294 s (1285-1367 s), hub-end->land median 1639.5 s. Censored/absent 3/13 (git8 this row 333 s filed leg only; unattributed `t_261215003715cd81f6` 332 s; 1 filing NIC). Floors 470 s / 546 s not extended. |
| 5 | **Keep the git-train, hub-window and refill-train clocks separate; quote each leg with its anchor.** | W49b git train 29 s vs hub 27 s (93.1%), leg [128, 184] s; refill train 83 s vs filed->land 1285-1367 s; cohort board ages 20.30-95.07 min (median 61.55) land inside the 29 s train. |
| 6 (REJECTED) | **Call wave-49b a double landing because 9 rows showed two commits at the landing freeze, or a clean single-landing wave because 0 branch commits survive later — or extend the refill band from the 344 s subset median.** | Patch-id/blob equal 9/9 at 00:29:08Z prove carry, not a second land; at 01:43:42Z the same rows read as singles only because the refs expired (0 reachable), so neither commit count is a landing count; the 344 s median covers 10/13 seats with 3 legs censored/absent, earning no band point. |

Winner: rule 1. It costs one six-field line per wave plus a patch-id/blob/subject snapshot per carry row at the landing freeze; it keeps a carry from being counted as a double at the landing freeze and from being silently downgraded to a single (with salvage lost) at a later freeze. Rules 2-5 supply the expiry discipline, the salvage visibility, the denominator discipline and the three-clock separation; rule 6 is the disqualified reading in both directions.

Measurable check for the winner (DONE WHEN for its follow-up): at the next allocated wave, the retro output prints per row the branch commit and land commit with patch-id, blob and subject captured at the landing freeze, the HEAD-land count, the pass shape, the salvage count (or NIC with the ref state), and each refill leg with its denominator and anchor; a double flag appears only for two HEAD land commits on one row or two rows of one seat in the pass. Recomputing this file's claims at freeze `9f8ddf0` (2026-12-15T00:29:08Z) must reproduce W49b 13 rows/13 seats/0 doubles, 9/9 carries, 4 singles; recomputing at `0497e03` (2026-12-15T01:43:42Z) must reproduce 13/13 HEAD naming = 1 and 0/9 branch commits reachable — both as stated above.

## Limits / unscanned scope

- **One wave, n=13 rows (n=10 landed refills).** Every rate is a point or a labelled subset; nothing is headline-grade. The strength is the direction (zero doubles, clean carries at the landing freeze, tight refill train), not a precise value.
- **Carry evidence is cited, not re-verified.** The 9/9 patch-id/blob equality is tier M-cited from `studies/git20-pulse-release-outcomes-wave49-1214.md:14,101` (measured 2026-12-15 at freeze `9f8ddf0`); the per-pair hashes are not republished there, and at this freeze (2026-12-15T01:43:42Z) 0/9 branch commits are reachable, so no hash is quoted and no re-verification is claimed. If the citing measurement were wrong, findings 2-3 would need rework — the HEAD-land counts (0 doubles) are independent of it and stand at tier M.
- **Hub instants are NIC.** Per-row hub READY/FIX/claimed/LANDED seconds are not in this clone (`burst/supervisor.py:102-106` drops event `at`); the hub window 00:31:16-43Z is brief-relayed (tier B) and per-row order inside its 27 s is not reconstructible. In-clone FIX/extra rounds are lower bounds; "0 evidenced" means none evidenced, not none possible.
- **Salvage share is NIC for wave-49b** (branch subjects unreachable, see above). No direct/salvage split and no branch->land lag is quoted for the 9 carries.
- **Recovery denominators are subsets.** Filed->land and hub-end->land medians cover the 10/13 landed refills; hub-end->filed covers 12/13 known filings (10 landed + this row + 1 unattributed). 1 refill filing and its seat are NIC; the unattributed row `t_261215003715cd81f6` (filed 2026-12-15T00:37:15Z) is never assigned to git1 or git15 by batch order. Refill-landed legs for the censored 3 are censored, not zero.
- **Bands are not extended.** 344 s (n=10 subset) and 1294 s (n=10 subset) are below/inside prior ranges but are recorded only; the doubles floor [546, 592] s and all-measured series [470, 592] s are untouched, and no value is applied to a censored seat without a resolving instant.
- **Wave ids are brief-assigned.** The engine wave id is NIC; "wave-49b" is the zero-open slice of the brief's 00:31:16-43Z hub confirmation of commits already in HEAD (00:28:39-00:29:08Z). A hub-side re-land after the window is not in this clone.
- **Git-clock vs board-clock.** Board ages use tier-D filing decodes against tier-M land commits; hub-anchored legs use the tier-B window end as a labelled anchor. Land and commit clocks are tier M. No clock is pooled across tiers.
- **Doubles/blocked lists are tier B at probe.** The brief's doubles list (git2,3,9,10,21,24,27,34,40,42) intersects the cohort in 0 seats and the blocked14 list intersects in 5 (git1,13,14,16,19) (`studies/git20-pulse-release-outcomes-wave49-1214.md:100-101`, 2026-12-15); both are quoted as list facts only — "doubles" semantics are undefined in-clone and no per-seat blocked outcome is analysed here (owned by git13/git16/git19's sibling facets).
- **Scope artifact.** `opencode.json` carries a pre-existing unstaged harness edit in this worktree; it is not row work, is left untouched and is never staged or committed by this row.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill13 cycle467, allocation git8 double-landing-wave49b-rework): 13 rows landed git at 2026-12-15T00:31:16-43Z hub (seats git1,8,11,12,13,14,15,16,17,18,19,20,31; proofs PASS); probe claimed15/todo24/blocked15; zero-open those 13 seats; doubles git2,3,9,10,21,24,27,34,40,42; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >= 1914 (13 new since 2026-12-15T00:27:29Z) | 2026-12-15 | tool (row brief) | Hub LANDED window, seat list, proofs, probe lists, b-slice |
| S2 | `git log HEAD` / `git log --all` recomputed this run at freeze HEAD `0497e03` (committer 2026-12-14T20:43:42-05:00 = 2026-12-15T01:43:42Z): 13 land commits 00:28:39-00:29:08Z (`49b5c05`, `1c0e005`, `c860111`, `0238d4d`, `25462c9`, `539a19d`, `fd426d9`, `0602af3`, `077e89b`, `03b1ba0`, `9dbed18`, `a765c03`, `9f8ddf0`), 1 file each; HEAD naming = 1 and `--all` naming = 1 for all 13 row ids; 10 refill lands 00:58:43Z-01:00:06Z (`f6dfc33`, `48f8ac5`, `5ec2126`, `d6922bf`, `85cc970`, `c7e7b33`, `8f2214c`, `aca5cf2`, `f742805`, `0649f6c`), HEAD naming = 1 each; 0 commits naming `t_261215003715cd81f6` or this row | 2026-12-15 | tool (git measurement) | All tier-M clocks at this freeze, land counts, refill train |
| S3 | `git for-each-ref` / `git log --all --grep` re-run this run 2026-12-15: no `burst/t_<cohort row>` ref for any of the 13 wave-49 rows; 0/9 branch commits reachable; `git fsck --unreachable` empty | 2026-12-15 | tool (git measurement) | Carry-proof expiry, salvage NIC |
| S4 | `studies/git20-pulse-release-outcomes-wave49-1214.md:14,54-68,91-101,118` (2026-12-15): at freeze `9f8ddf0` (2026-12-15T00:29:08Z), 9/13 rows had a branch-only commit naming the row id and 9/9 pairs identical `git patch-id --stable` + blob (git15,17,18,16,14,19,12,20,11 carries; git1,8,13,31 singles); refill present-branch median 343 s (n=9) | 2026-12-15 | method (dated prior measurement) | Carry classification (tier M-cited), singles list |
| S5 | `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md:14,51-55,64,161` (2026-12-15): b-slice = zero-open slice (13/13 here); train span 29 s; commit->hub bracket [128, 184] s, endpoints 155-157 s; per-row filed->commit ages | 2026-12-15 | method | Cohort definition, leg bracket, board ages |
| S6 | `studies/git8-double-landing-wave47-rework-1214.md:9-15,49-74,90-100` (2026-12-15): six-field form; W47 5/5 seats, 4/4 carries, 2/5 salvage (`b84c607` +909 s, `9ff1236` +989 s), refill bracket [366, 425] s; series W37-W43b | 2026-12-15 | method | Form template, salvage precedent, series |
| S7 | `studies/git8-double-landing-wave43b-rework-1214.md` (2026-12-14): git8 refill-filed bracket [340, 372] s; all-measured filing series [470, 592] s (n=5) | 2026-12-14 | method | Successive git8 cycle, upper floor |
| S8 | `studies/git8-double-landing-wave37-rework-1214.md` (2026-12-14): W37 3 rows/3 seats, 0/3 FIX, 3/3 patch-id carries, 478 s refill-filed; doubles floor 546 s (band [546, 592] s, n=3) | 2026-12-14 | method | Carry and refill comparators, doubles floor |
| S9 | `studies/git1-double-landing-wave38-rework-1214.md` (2026-12-14): W38 5 rows/5 seats, 0/5 in-clone FIX (+1 FIX on a carry row), 473 s refill-filed | 2026-12-14 | method | Refill series, FIX-on-carry precedent |
| S10 | `studies/git8-double-landing-wave39-rework-1214.md` (2026-12-14): W39 4 rows/4 seats, 0/4 FIX, 4/4 carries, git36 rescue (`406cd6f`), 470 s refill-filed | 2026-12-14 | method | Rescue precedent, fastest carry series |
| S11 | `studies/same-seat-double-landing-1210.md` (2026-12-10): same-seat-double queue law and carry-vs-double boundary; row-id decode method `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10) | 2026-12-10 | method | Double definition, filing instants |
| S12 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), re-read 2026-12-15: per-row hub READY/FIX/claimed/LANDED seconds absent from this clone | 2026-12-15 | tool | NIC proof for hub instants; FIX lower bound |
| S13 | Refill-filed decodes this run (tier D): this row `t_261215003716fb0e08` = 2026-12-15T00:37:16Z (hub-end lag 333 s); unattributed `t_261215003715cd81f6` = 00:37:15Z (332 s); landed refill filings 00:37:18-34Z (335-351 s) | 2026-12-15 | tool (row-id decode) | Refill legs, denominators |

Dated tally: S1-S13 = 13 dated sources, 2026-12-10 to 2026-12-15, inside the 60-day tool threshold at reference date 2026-12-15.

## CHECK

Brief CHECK: `test -f studies/git8-double-landing-wave49b-rework-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-double-landing-wave49b-rework-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git8-double-landing-wave49b-rework-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git8-double-landing-wave49b-rework-1214.md`; the harness `opencode.json` edit is pre-existing, left untouched and never staged.

CHECK output (filled from this run):

- `test -f studies/git8-double-landing-wave49b-rework-1214.md` → OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-double-landing-wave49b-rework-1214.md` → `48` (>= 5 required).
- `python3 tools/study_freshness_check.py studies/git8-double-landing-wave49b-rework-1214.md --today 2026-12-15` → exit 0: `dated=33 oldest=2026-12-10 reference=2026-12-15`, no STALE line.
- `python3 -m pytest -q` → `5727 passed, 4 skipped, 409 xfailed in 159.59s`, exit 0 (checker run, this row adds no code).
- `git status --porcelain` → ` M opencode.json` (pre-existing harness edit, never staged) plus `?? studies/git8-double-landing-wave49b-rework-1214.md` only; the harness edit is restored before the final commit read.

## FILES

studies/git8-double-landing-wave49b-rework-1214.md (new, this file only)
