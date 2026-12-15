# SL-GOAL study: git8 double-landing wave62 rework paths — 15-seat train = 15-row hub cohort, 10-row zero-open slice, 0 duplicate HEAD lands, 0/15 branch commits reachable at freeze (carries NIC), refill filed 335-340 s after hub-end (fill10 cycle484)

Slug: `git8-double-landing-wave62-rework-1214` · Seat: git8 · This row: `t_261215033850d007d0` (SL-GOAL fill10 cycle484; allocation git8 double-landing-wave62-rework; filed 2026-12-15T03:38:50Z by row-id decode, tier D) · Date: 2026-12-15

FILES: studies/git8-double-landing-wave62-rework-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first action; model/agent config, left untouched and never staged; same precedent as `studies/git8-double-landing-wave60-rework-1214.md:7`, 2026-12-15).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: for wave-62 — the seats emptied when 15 rows landed git at hub 2026-12-15T03:32:23-03:33:12Z (seats git2,3,8,10,11,12,13,14,15,16,18,19,20,36,39; proofs PASS) — did any seat double-land, what rework paths followed (branch carries, salvage commits, carrier forms on the pass rows; refill-and-reclaim legs for the emptied seats afterwards), what were the recovery cycle times, and how does this pass read against the measured passes W37/W39/W43b/W47/W49b/W56b/W60? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations. **Operational slice, fixed here:** report three nested sets and never merge them — git train 15 seats (tier M), brief hub cohort 15 (tier B), slice 10 = cohort ∩ zero-open (tier B join, zero-open git2,3,8,10,11,12,13,14,15,16 per brief). Sibling facets own the other wave-62 reads (blocked-seat recovery, HELP escape, pace, verdict timing, FIX->landed); this file is gap-only against them and against the landed wave-60 study whose refill rows land inside this train.
- **BEST:** Reuse, do not rebuild. The six-field double-landing reporting form, tier labels and carry-vs-double boundary are owned by `studies/git8-double-landing-wave56b-rework-1214.md` (2026-12-15) and `studies/git8-double-landing-wave60-rework-1214.md` (2026-12-15), with the row-id decode by `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10). Gaps only this file fills: (1) wave-62's git train (15) exactly equals its brief hub cohort (15) but its zero-open slice is only 10/15 — the first wave in the series where train=cohort and slice<cohort, the other 5 cohort seats (git18,19,20,36,39) carrying SL engine rows rather than SL-GOAL studies in this pass; (2) at 839 s after the train end, 0/15 branch commits are reachable (vs W60's 4/4 at 553 s post-train, W56b's 0/25 at its freeze) — the snapshot race again, now pricing its expiry side; (3) the 6 wave-56 refill refs W60 left censored at >=41.2 min all clear in the interim 2026-12-15T03:13:53-03:14:20Z train, closing the W60 censor ledger; (4) a 7-commit cluster at 2026-12-15T03:43:52-03:44:05Z (including git17 twice) sits after the wave-62 hub window and is excluded as next-wave unscanned scope, not counted as a wave-62 double.
- **DATA:** Measured 2026-12-15 in this worktree at freeze HEAD `535812e` (committer 2026-12-14T22:44:05-05:00 = 2026-12-15T03:44:05Z), 839 s after the last wave-62 train commit and 653 s after hub-end. Tier M: `git log HEAD` committer clocks, subject seat/row naming, `git log HEAD/--all --grep=<row id>` naming counts, `git diff-tree` file lists, `git for-each-ref refs/heads/burst/`, `git fsck --unreachable` (empty). Tier D: row-id filing decodes (first 12 digits after `t_` as YYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10). Tier B: hub LANDED window 2026-12-15T03:32:23-03:33:12Z, 15-seat list, proofs PASS, probe claimed17/todo24/blocked15, doubles list, blocked15 list, zero-open list, scoped landed >=2058 — all from this row's brief. Tier NIC: per-row hub READY/FIX/claimed/LANDED seconds (`burst/supervisor.py:102-106` `notes_of` drops event `at`), branch commits/patch-ids/blobs for 15/15 wave-62 rows (no ref reachable at freeze), seat attribution of the 03:27:46-03:27:54Z and 03:38:47-03:38:52Z burst refs (ref names carry row ids only), all 15 wave-62 refill land legs (censored at freeze). n = 15 train commits / 15 cohort rows / 10 slice rows / 1 wave.
- **PLAN:** (1) freeze HEAD `535812e` and isolate the git train bracketing the hub window; (2) reconcile train seats against the brief cohort and zero-open lists row by row; (3) tabulate per row: filed decode, land commit + clock, HEAD/--all naming counts, board age, commit->hub bracket, reachable-branch flag; (4) classify carry / single / double honestly (NIC where no branch commit is reachable — never zero); (5) price recovery legs: wave-60 hub-end -> wave-62 filed lags per set, filed->git ages, wave-60 hub-end -> wave-62 hub bracket, git8's own hub-end->filed point and git-clock leg, the known refill-ref batch with its denominator, the W60 censor ledger re-read in the interim train, and the excluded post-window cluster flagged by name; (6) compare to the W37-W60 series without pooling subsets or extending bands; (7) ranked recipe by deciding numbers; (8) hand the brief CHECK, freshness tool and full suite to the checker sub-agent; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; every number traces to a tier label and a denominator; `git status` shows only this study file as row work (the noted harness artifact aside); full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-15). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

DECIDED (H05): report three nested sets and never merge them — git train 15 seats (tier M), brief hub cohort 15 (tier B), slice 10 = cohort ∩ zero-open (tier B join). Count a double only as two HEAD land commits for one row, or two rows of one seat in the pass (boundary owned by `studies/git8-double-landing-wave49b-rework-1214.md`, 2026-12-15); a branch commit plus a land commit with identical patch-id and identical blob is ONE landing (a carry). The brief's probe "doubles" list is quoted as a list fact only, never as double-landings, because its semantics are undefined in-clone. The 2026-12-15T03:43:52-03:44:05Z cluster is excluded from wave-62 by its git clocks (after the 03:32:23-03:33:12Z hub window) and flagged as unscanned next-wave scope.

## Question

When the wave-62 pass lands 15 rows from 15 seats at hub 2026-12-15T03:32:23-03:33:12Z (49 s window; proofs PASS) — these 15 rows being themselves the wave-60 refill rows filed 2026-12-15T03:08:09-03:09:06Z — did any seat double-land, what rework paths followed — branch carries, salvage commits, carrier forms, and refill-and-reclaim legs for the emptied seats afterwards — what were the recovery cycle times, and how does a 15-row cohort whose train equals its cohort but whose zero-open slice is only 10 read against the measured carries (W37 3/3, W39 4/4, W47 4/4, W60 4/4 reachable cited; W56b NIC at its freeze) and salvage share (W47 2/5) of the earlier waves? Which single reporting rule keeps a branch commit plus its land commit from being miscounted as a double landing — including when no branch refs survive at the freeze — and keeps a post-window cluster and a probe list from being read as wave-62 doubles?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git at this freeze, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone / not reachable; censored = no resolving instant at freeze):

- **Freeze (tier M):** HEAD `535812e`, committer 2026-12-14T22:44:05-05:00 = 2026-12-15T03:44:05Z. This is 839 s after the last wave-62 train commit (03:30:06Z) and 653 s after the hub window end.
- **Wave-62 pass (tier B):** 15 rows, 15 seats — git2,3,8,10,11,12,13,14,15,16,18,19,20,36,39 — hub LANDED 2026-12-15T03:32:23Z-03:33:12Z (49 s), proofs PASS; at probe claimed17/todo24/blocked15, doubles git1,9,10,17,19,21,24,27,34,40,42, blocked15 rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals (cite only, owned by sibling facets), zero-open exactly git2,3,8,10,11,12,13,14,15,16; scoped landed >=2058 (15 new since 2026-12-15T03:28:09Z).
- **Git train (tier M):** the contiguous HEAD-ancestry cluster 2026-12-15T03:28:55Z-03:30:06Z (71 s span, 15 commits, gaps 2-10 s, mean 5.07 s), preceded by an 875 s gap (prior commit is the interim train's last land at 03:14:20Z) and followed by an 826 s gap to a 7-commit post-window cluster at 03:43:52Z. Train seats in commit order: git36,10,3,39,18,8,20,2,16,14,13,19,11,15,12 — 15 distinct. Reconciliation: train seats = cohort seats as sets (checked row by row, §2); train − cohort = {} and cohort − train = {}. Carrier files: 15/15 commits touch exactly 1 file.
- **Wave-62 slice (this study):** cohort ∩ zero-open = 10/15 = 66.7% (tier B join). The 10 slice rows are all SL-GOAL studies filed 2026-12-15T03:08:09Z-03:08:25Z; the 5 non-slice cohort rows (git18,19,20,36,39) are SL engine rows (SL-C, SL-E, SL-F, SL-X x2) filed 03:08:48Z-03:09:06Z — a correlation in subjects/filing pattern, recorded without a causal claim (tier M subjects + tier B list join). "Wave-62" is the brief's hub-wave label for this landing event; the engine wave id is NIC (see Limits).
- **Interim train (tier M, context for the censor ledger):** the 15-commit cluster 2026-12-15T03:13:53Z-03:14:20Z (seats git5,48,7,6,31,1,40,4,9,32,33,37,34,38,35) sits between the wave-60 train and this train; it is not wave-62 and is used here only to re-read the W60 censor ledger (§4). Its hub label is NIC in this clone.
- **Post-window cluster (tier M, excluded):** 7 commits 2026-12-15T03:43:52Z-03:44:05Z (git39 study, git17 study, git19 study, git36 study, git18 study, git17 SL-A engine row, git20 study — all fill25-cycle481 rows filed 03:08:26Z-03:08:53Z, board ages 35.27-35.57 min). Git17 appears twice in this cluster, but its git clocks fall 640+ s after the wave-62 hub window end, so it is next-wave unscanned scope, not a wave-62 same-pass double (§3, Limits).
- **HEAD-land count (tier M):** commits in HEAD naming the row id (`git log HEAD --grep=<row id>`) = 1 for all 15 train rows at freeze; `--all` naming = 1 for all 15 (no extra commit anywhere naming a wave-62 row).
- **Branch commits (tier M at this freeze):** 0 of the 15 train branch commits are reachable. The 10 `refs/heads/burst/*` refs present all point at `535812e`: 6 filed 2026-12-15T03:27:46Z-03:27:54Z (HEAD naming = 0 for all 6 row ids; filed 69-79 s before the first train commit, hub-end lags negative) and 4 filed 03:38:47Z-03:38:52Z (this row among them). `git fsck --unreachable` is empty, so patch-id/blob equality and direct-vs-salvage subjects are NIC for 15/15 — never zero, never a cohort rate.
- **Refill rows (tier D + tier M refs):** fill10 cycle484 replacements, one per allocation (10 seats: git2,3,8,10,11,12,13,14,15,16). This row (git8) filed 2026-12-15T03:38:50Z, 0 commits naming it in HEAD at freeze (censored land leg). Three further `burst/t_*` refs filed 2026-12-15T03:38:47Z-03:38:52Z exist pointing at `535812e` (seat attribution NIC in-clone — ref names are row ids only, never assigned by order). The remaining 6/10 refill filings are NIC in this clone at freeze. All 10 filed->land legs are censored at freeze.
- **Bands (carried, not rebuilt, never extended from a subset):** doubles' filing-lag floor 546 s (band [546, 592] s, n=3, per `studies/git8-double-landing-wave37-rework-1214.md`, 2026-12-14); all-measured refill-filed series [470, 592] s (n=5, per `studies/git8-double-landing-wave43b-rework-1214.md`, 2026-12-14); board-age bands A<20, B20-60, C60-120, D120-200, E>=200 min (house form). No clock is pooled across tiers; hub-anchored lags are labelled with their anchor (window-end point vs window bracket).

## Results

### 1. The wave-62 pass (tier B + tier M)

| Item | Train (M) | Cohort (B) | Slice (B join) |
|---|---|---|---|
| Rows / distinct seats | 15 / 15 | 15 / 15 | 10 / 10 |
| Same-pass doubles (seat repeats) | 0/15 | 0/15 | 0/10 |
| Duplicate HEAD lands (2 commits / row) | 0/15 | 0/15 (HEAD naming = 1) | 0/10 |
| Git span | 03:28:55-03:30:06Z = 71 s | 71 s (same endpoints) | 03:28:58-03:30:06Z = 68 s |
| Hub window | — | 03:32:23-03:33:12Z = 49 s (69.0% of train span) | — |
| Commit->hub leg | any-pairing [137, 257] s | any-pairing [137, 257] s; order-preserved endpoints 208 s (first, git36) / 137 s (last, git12) if hub order = commit order (NIC) | same as cohort |
| Board age (filed->commit, min) | median 21.10, range 19.90-21.80 (n=15) | same (n=15) | median 21.30, range 20.55-21.80 (n=10) |
| Board-age bands A/B/C/D/E | 2/13/0/0/0 | same | 0/10/0/0/0 |
| Branch carries evidenced | 0 reachable; 15 NIC | — | — |
| Salvage share | NIC (0 reachable subjects) | — | — |
| Proofs PASS | — | PASS (per brief) | — |

Filing-batch shape of the cohort (tier D): the 10 slice studies were filed in the 17 s 2026-12-15T03:08:09Z-03:08:25Z (fill25-cycle481), and the 5 engine rows 03:08:48Z-03:09:06Z. The 21.10 min median board age is therefore a filing-cadence artefact — this train landed ~20-22 min after its rows were filed — not a seat-pace signal. The cohort rows are the refill filing batch W60 priced at 291-297 s hub-end lags for 4 known refs (`studies/git8-double-landing-wave60-rework-1214.md:113`, 2026-12-15); here the full 15-row filing lag against wave-60 hub-end is priced in §4.

### 2. Per-row landing and rework path (tier M + tier D; commit->hub = [hub-start − land, hub-end − land])

| Seat | Row id (filed, D) | Land commit (M) | HEAD lands | Br. | Board age (min) | Commit->hub (s) |
|---|---|---|---:|---|---:|---|
| git36 | `t_261215030901fef4b5` (03:09:01Z) | `7245f39de` 03:28:55Z | 1 | NIC | 19.90 | [208, 257] |
| git10 | `t_261215030815e6f1d7` (03:08:15Z) | `a9327df5c` 03:28:58Z | 1 | NIC | 20.72 | [205, 254] |
| git3 | `t_261215030811b16780` (03:08:11Z) | `88dd01f3b` 03:29:01Z | 1 | NIC | 20.83 | [202, 251] |
| git39 | `t_2612150309060a706c` (03:09:06Z) | `626274ab2` 03:29:04Z | 1 | NIC | 19.97 | [199, 248] |
| git18 | `t_261215030848b9d3cd` (03:08:48Z) | `5baef89ad` 03:29:13Z | 1 | NIC | 20.42 | [190, 239] |
| git8 | `t_26121503081302cf74` (03:08:13Z) | `f479516e2` 03:29:19Z | 1 | NIC | 21.10 | [184, 233] |
| git20 | `t_261215030856a5208d` (03:08:56Z) | `2dc1d464c` 03:29:29Z | 1 | NIC | 20.55 | [174, 223] |
| git2 | `t_2612150308090e3531` (03:08:09Z) | `ec67a9945` 03:29:38Z | 1 | NIC | 21.48 | [165, 214] |
| git16 | `t_2612150308258d3731` (03:08:25Z) | `3f522cdfa` 03:29:43Z | 1 | NIC | 21.30 | [160, 209] |
| git14 | `t_261215030821365194` (03:08:21Z) | `5769b83f8` 03:29:48Z | 1 | NIC | 21.45 | [155, 204] |
| git13 | `t_2612150308207a56b2` (03:08:20Z) | `209a62948` 03:29:51Z | 1 | NIC | 21.52 | [152, 201] |
| git19 | `t_2612150308532e18b6` (03:08:53Z) | `358319e29` 03:29:54Z | 1 | NIC | 21.02 | [149, 198] |
| git11 | `t_261215030816f135e6` (03:08:16Z) | `62b9d6765` 03:29:58Z | 1 | NIC | 21.70 | [145, 194] |
| git15 | `t_261215030823801ee6` (03:08:23Z) | `6914905ac` 03:30:00Z | 1 | NIC | 21.62 | [143, 192] |
| git12 | `t_261215030818c0bbe9` (03:08:18Z) | `80161d684` 03:30:06Z | 1 | NIC | 21.80 | [137, 186] |

(Br. = reachable branch commit at freeze: none is reachable for any row; "NIC" = no branch commit reachable. All 15 rows are in train and cohort; the 10 slice rows are git10,3,8,2,16,14,13,11,15,12.)

### 3. Carry vs double (the deciding distinction — with no branch snapshot this wave)

| Row class | Train n=15 | At this freeze `535812e` 03:44:05Z (tier M) | Verdict |
|---|---:|---|---|
| Double land (two HEAD commits naming one row) | 0/15 | HEAD naming = 1 and `--all` naming = 1 for 15/15 row ids | — |
| Same-pass double (two rows of one seat in train/cohort) | 0/15 | 15 distinct train seats, 15 distinct cohort seats | — |
| Branch carry (branch + land, identical patch-id/blob) | NIC/15 | 0 branch commits reachable; refs point at `535812e`, `git fsck --unreachable` empty | NIC — never 0/15 |
| Single land (no branch commit) | NIC/15 | indistinguishable from an expired carry at this freeze | NIC |
| Salvage commit (branch subject "left uncommitted") | NIC/15 | all 15 land subjects are direct study/engine subjects; branch subjects unreachable | NIC share |

- Commit-counting at this freeze on HEAD or `--all` reports 15/15 singles, 0 doubles — but that is a naming count, not a landing-form count: the branch side of every row is NIC, so neither "15 singles" nor "0 carries" is an evidenced landing-form claim. W60 froze 553 s post-train with 4/4 reachable carries; W62 froze 839 s post-train with 0/15 reachable; W56b froze with 0/25 reachable at its 02:39:30Z freeze (`studies/git8-double-landing-wave56b-rework-1214.md`, 2026-12-15). The snapshot timing, not the wave, decides what is measurable.
- Probe lists (tier B, quoted never counted): brief doubles git1,9,10,17,19,21,24,27,34,40,42 intersect the cohort in git10 and git19 (2/15) — both measured HEAD naming = 1 above, the in-clone proof (again, cf. W60's git10) that doubles-list membership is not a double landing. Blocked14 seats intersect the cohort in 6/15 (git2,10,13,14,16,19), who are simultaneously in the zero-open slice (5 of them: git2,10,13,14,16) or not (git19) at probe per the brief; that tension is a tier-B list fact with NIC semantics, owned by the sibling blocked-seat facets, not analysed here.
- The post-window cluster (tier M, excluded): git17 lands two rows there (`t_26121503082657b701` study at 03:43:55Z and `t_261215030845b146a7` SL-A engine row at 03:44:03Z). Counting it inside wave-62 would manufacture a same-pass double from the next train; its hub window is NIC, so it is flagged here and left to the next allocated wave. The other 5 post-window seats (git39,19,36,18,20) are second fill25-cycle481 rows for wave-62 cohort seats — a seat reclaiming a second row in a later train is the refill path working, not a same-pass double.
- In-clone extra rounds naming train row ids beyond the land commit: **0 evidenced in HEAD or --all** (naming = 1 everywhere). Hub FIX notes are NIC in this clone either way, so this is a lower bound, not a FIX count. K05 consequence (unchanged): a FIX->re-READY round is a second READY/branch commit but still one landing; a double needs a second HEAD land.
- Carrier form: 1-file land in 15/15 train commits; no multi-file or multi-row squash carrier is evidenced in the train.

### 4. Recovery cycle times (tier D filings + tier M refs/commits; censored legs marked)

| Leg | n | Values / median | Tier |
|---|---:|---|---|
| Wave-60 hub-end (03:03:18Z) -> wave-62 row filed, slice (10 studies) | 10/10 | lags 291-307 s; median 299 s | B+D |
| Wave-60 hub-end -> wave-62 row filed, cohort (15 rows) | 15/15 | lags 291-348 s; median 303 s (10 slice at 291-307 s, 5 engine rows at 330-348 s) | B+D |
| Wave-62 filed -> git land (board age) | 15/15 | median 21.10 min, range 19.90-21.80 min; slice median 21.30 min (n=10) | D+M |
| Wave-60 hub-end -> wave-62 hub land | 15/15 (window) | bracket [1745, 1794] s = [29.08, 29.90] min for every cohort row (per-row hub order NIC); git-clock version [1537, 1608] s from each land commit | B |
| git8 hub-end (03:33:12Z) -> this row filed (03:38:50Z) | 1 (this row) | **338 s** (point, window-end anchor); window bracket [338, 387] s | B+D |
| git8 last-train land (03:30:06Z) -> this row filed | 1 | 524 s (git-clock leg; never pooled with hub-anchored legs); from git8's own land (03:29:19Z) 571 s | M+D |
| Refill-batch refs hub-end -> filed (burst refs filed 03:38:47-03:38:52Z, seats NIC except git8's own) | 4/10 known | lags 335, 336, 338 (this row), 340 s; median 337 s, range 335-340 s | M-ref + D |
| Refill filed -> refill land | 0/10 landed | all censored at freeze (the 4 known refs point at `535812e`; HEAD naming this row = 0) | M |
| W60 censor ledger re-read: 6 wave-56 refs censored at 03:09:05Z | 6/6 cleared | git5,7,6,1,4,9 all land in the interim train 03:13:53-03:14:09Z at board ages 46.12-46.38 min (sub-ledger: git5 46.12, git7 46.13, git6 46.20, git1 46.33, git4 46.38, git9 46.27 min) | M+D |
| Pre-train refs filed 03:27:46-03:27:54Z, seats NIC | 6 refs | HEAD naming = 0 for all 6; filed before the first train commit, so hub-end lags are negative (-326 to -318 s) — they cannot be wave-62 refills and are excluded from the batch | M+D |

Successive git8 refill-filed legs on the hub-end anchor (each row's own convention preserved; brackets recorded, not pooled):

| git8 cycle | Hub-end -> filed | Git-clock -> filed | Source |
|---|---:|---|---|
| W56b | 567 s (bracket [567, 624] s) | 786 s | `studies/git8-double-landing-wave56b-rework-1214.md`, 2026-12-15 |
| W60 | 295 s (bracket [295, 354] s) | 501 s | `studies/git8-double-landing-wave60-rework-1214.md`, 2026-12-15 |
| **W62** | **338 s** (bracket [338, 387] s) | **524 s** (571 s from own land) | this study |

Against the bands: the 338 s hub-end point and the 335-340 s batch sit *below* both carried bands ([470, 592] s n=5 and [546, 592] s n=3) — a fast stamp, not a band extension: the batch is 4/10 known filings with 3 seats unattributed and every land leg censored, and git8's point is n=1. The wave-60-hub-end -> wave-62-filed slice lags (291-307 s, median 299 s, n=10) price the leg W60 left as a 4-ref subset (291-297 s) — the subset estimate held, now on its full slice denominator. The git8 hub-end leg lengthened +43 s vs W60 (295 -> 338 s) while the git-clock leg lengthened +23 s (501 -> 524 s); the two clocks do not move together, which is why every leg keeps its anchor.

### 5. Series context (carried from dated sibling studies, not remeasured except W62)

| Wave | Pass shape | FIX rounds (in-clone) | Carries | Salvage/rescue | Refill-filed |
|---|---|---|---:|---|---:|
| W37 (2026-12-14) | 3 rows / 3 seats | 0/3 | 3/3 | 0 | 478 s |
| W39 (2026-12-14) | 4 rows / 4 seats | 0/4 | 4/4 | 1 rescue (`406cd6f`) | 470 s |
| W47 (2026-12-15) | 5 rows / 5 seats | 0/5 | 4/4 | 2/5 salvage | [366, 425] s batch |
| W49b (2026-12-15) | 13 rows / 13 seats | 0 evidenced | 9/9 (M-cited) | NIC (refs expired) | 344 s median, landed subset n=10 |
| W56b (2026-12-15) | 25 train / 23 cohort / 22 slice | 0 evidenced | NIC (no snapshot) | NIC | 567 s git8 point; 564 s batch median n=8 refs |
| W60 (2026-12-15) | 25 train / 25 cohort / 25 slice | 0 evidenced in HEAD | 4/4 reachable; 21 NIC | 0/4 reachable; 21 NIC | 295 s git8 point; 294 s batch median n=4 refs |
| **W62 (2026-12-15)** | **15 train / 15 cohort / 10 slice** | **0 evidenced in HEAD/--all** | **NIC (0/15 reachable at 839 s freeze)** | **NIC** | **338 s git8 point; 337 s batch median n=4 refs** |

Wave-62 extends the no-duplicate-landing series (0 same-pass doubles, 0 duplicate HEAD lands in every measured pass since wave-29) to a third distinct set shape — train=cohort≠slice — and closes the W60 censor ledger: the 6 wave-56 refs censored at the W60 freeze all landed in the interim train, so no censored leg from W56b/W60 remains open at this freeze.

## Findings

1. **Wave-62 is not a double landing on any evidenced definition: 15 train seats distinct, 15 cohort seats distinct, 0 same-pass doubles, 0 rows with 2 HEAD lands.** HEAD naming = 1 and `--all` naming = 1 for all 15 train row ids at freeze `535812e`. The brief's probe "doubles" list (git1,9,10,17,19,21,24,27,34,40,42) intersects the cohort in git10 and git19 — both measured single HEAD lands. List membership is not a landing count; git17, on that list and absent from this cohort, is the seat that lands twice in the excluded post-window cluster, which is precisely why window discipline matters.

2. **Train = cohort (15 = 15) reconciled by name; slice = 10 is the new shape.** Every train seat is a cohort seat and vice versa (no routing-out, no train-only seat — unlike W56b's 25≠23≠22). The 5 non-slice cohort seats (git18,19,20,36,39) are the SL engine rows of this pass, filed in a second batch 03:08:48Z-03:09:06Z at wave-60-hub-end lags 330-348 s, while the 10 slice studies filed at 291-307 s. The sets are still reported separately because their tiers differ (M vs B vs B-join); the slice denominator moves the board-age median (21.10 min cohort vs 21.30 min slice, n=15 vs n=10) and must never be silently swapped for the cohort.

3. **Carries are NIC on 15/15 — the snapshot race lost on the expiry side.** At 839 s after the last train commit (653 s after hub-end), zero branch commits are reachable: the only burst refs point at `535812e` and `git fsck --unreachable` is empty. W60 measured 4/4 carries at 553 s post-train; W49b proved refs expire between freezes (9/9 at 00:29:08Z, 0/9 at 01:43:42Z on 2026-12-15); W62 adds the third point: by 839 s post-train the branch side is gone. Carry, salvage and branch->land lags for wave-62 are therefore NIC — not 0/15 — and any cohort carry rate quoted from this freeze would be fabricated.

4. **Recovery is priced end-to-end for the slice, and the W60 censor ledger closes.** Wave-60 hub-end -> slice filed: 291-307 s (median 299 s, n=10, full slice denominator — confirming W60's 4-ref subset median of 294 s). Filed -> git land: median 21.10 min (cohort n=15) / 21.30 min (slice n=10) at range 19.90-21.80 min. Wave-60 hub-end -> wave-62 hub land: bracket [1745, 1794] s. The 6 wave-56 refs W60 left censored at >=41.2 min all cleared in the interim train at board ages 46.12-46.38 min — censored legs stayed in the ledger until a later train resolved them, exactly as the form requires.

5. **The refill stamp after wave-62 is fast and priced only as a filing lag.** git8's refill filed 338 s after hub-end (bracket [338, 387] s; 524 s on the last-train git clock, 571 s from its own land), and the 4 known refill refs filed at hub-end lags 335-340 s (median 337 s) — below both carried bands ([470, 592] s, [546, 592] s), recorded not band-extending, and +43 s vs git8's W60 point (295 s). 6/10 refill filings are absent from this clone and 10/10 land legs are censored at freeze, so no cohort recovery time exists for wave-62 yet; quoting 337 s as "recovery" would repeat the subset-to-band error the series forbids. The 6 pre-train refs filed 03:27:46Z-03:27:54Z (negative hub-end lags, HEAD naming = 0, seats NIC) are excluded from the batch by their clocks.

6. **The three clocks compress differently, again.** Git train 71 s vs hub window 49 s (69.0%); commit->hub any-pairing [137, 257] s (order-preserved hub-start endpoints 208 s first / 137 s last); board ages median 21.10 min (n=15) on the 03:08:09-03:09:06Z filing batches — a third faster than W60's 30.90 min purely because these rows were filed ~20-22 min before landing. Reading the 49 s hub window as the land cost would hide ~21 min of board age, 291-348 s of refill filing lag, and the next wave's 338 s stamp.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Count landings, not commits, and capture the branch commit's subject, patch-id and blob at the landing freeze — automatically, inside the landing window, not by a sibling study later. Report per wave: rows/seats/doubles evidenced, HEAD-land count per row, carry pairs (or NIC with ref state), salvage split (or NIC), and each refill leg with denominator and anchor.** | W62: 15/15/10 sets, 0 same-pass doubles, HEAD naming = 1 for 15/15; carries NIC at 839 s post-train (0/15 reachable) vs W60 4/4 reachable at 553 s and W56b 0/25 — whether a wave's carries are measurable at all is decided by snapshot timing, so the snapshot must be taken by the lander at landing, every wave. |
| 2 | **Reconcile the git train against the hub cohort and the zero-open slice by name every wave — including waves where train=cohort.** | W62: train = cohort = 15 seat-for-seat (no exclusions), slice = 10 (git18,19,20,36,39 excluded by the join — the engine-row batch); W60 needed the check at 25=25=25, W56b at 25≠23≠22. Equality in one pair never implies the third set. Slice vs cohort medians differ (21.30 vs 21.10 min board age; lags 299 s vs 303 s). |
| 3 | **Treat unreachable branch refs, list membership and off-window clusters as NIC/list facts — never as zero carries, zero salvage, a cohort carry rate, a double landing, or part of the pass.** | W62: carries NIC 15/15, salvage NIC; probe doubles list intersects cohort in git10/git19, both measured single HEAD lands; git17's two post-window lands (03:43:55Z, 03:44:03Z) are a next-train same-seat pair, excluded by git clock, not a wave-62 double. |
| 4 | **Price each recovery leg on its own denominator and anchor; brackets stay brackets, subset medians stay subsets, censored legs stay in the ledger until a later wave clears them.** | W60-hub-end -> filed: slice median 299 s (n=10, 291-307 s) vs cohort 303 s (n=15, 291-348 s). git8 W62: hub-end point 338 s, bracket [338, 387] s, git-clock 524 s / own-land 571 s (vs W60 295 s / 501 s). Batch refs n=4/10 median 337 s (335-340 s), 3 seats NIC; land legs 0/10 priced. Cleared censors: 6 wave-56 refs at 46.12-46.38 min board ages. Bands [470, 592] s / [546, 592] s untouched. |
| 5 | **Keep git-train, hub-window and board-age clocks separate; quote every leg with its anchor.** | Git span 71 s vs hub 49 s (69.0%); commit->hub [137, 257] s any-pairing; board-age median 21.10 min (n=15) — vs W60 30.90 min on filing cadence alone; refill stamp lag 291-348 s absorbs the wait the windows hide. |
| 6 (REJECTED) | **Call wave-62 a double landing because git10/git19 sit on the probe doubles list, or a 0-carry/15-single wave because no branch refs survive, or a clean-next-wave wave because git17 lands twice at 03:43:55-03:44:05Z, or set a new 335 s band floor from the refill batch.** | git10/git19 are measured single HEAD lands (naming = 1); 0/15 reachable is a snapshot-survival fact, not a rate (W60's 4/4 at 553 s proves reachable carries exist in this era); git17's pair lands 640+ s after hub-end in a separate train with NIC hub window; the 337 s median covers 4/10 filings with all land legs censored. |

Winner: rule 1. It costs one six-field line per wave plus a patch-id/blob/subject snapshot per row taken by the lander inside the landing window; it keeps a carry from being counted as a double (the W60 git10 case), a single (W62's 15 NIC rows read naively), or manufactured from the next train (W62's git17 pair). Rules 2-5 supply the reconciliation, the NIC discipline, the denominator discipline and the three-clock separation; rule 6 is the disqualified reading in all four directions.

Measurable check for the winner (DONE WHEN for its follow-up): at the next allocated wave, the retro output prints per row the branch commit and land commit with patch-id, blob and subject captured at the landing freeze (or NIC with the ref state), the HEAD-land count, the train/cohort/slice reconciliation by named seat, the salvage count (or NIC), and each refill leg with denominator and anchor; a double flag appears only for two HEAD land commits on one row or two rows of one seat in the pass. Recomputing this file's claims at freeze `535812e` (2026-12-15T03:44:05Z) must reproduce train 15 / cohort 15 / slice 10, HEAD naming = 1 and `--all` naming = 1 for 15/15, board-age median 21.10 min (n=15) / 21.30 min (n=10), commit->hub bracket [137, 257] s, wave-60-hub-end filing lags 291-307 s (n=10 slice) and 291-348 s (n=15 cohort), git8 refill 338 s hub-end / 524 s git-clock, the interim-train clearance of the 6 wave-56 censor rows at 46.12-46.38 min, and `git fsck --unreachable` empty — all as stated above.

## Limits / unscanned scope

- **One wave, three sets (15/15/10).** Every rate is a point or a labelled subset; nothing is headline-grade. The strength is the direction (zero duplicate landings, named reconciliation, full slice recovery legs), not a precise cohort carry rate — which remains NIC.
- **Carry and salvage are NIC for 15/15 wave-62 rows.** No branch commit is reachable at the 03:44:05Z freeze; the snapshot race (W49b expiry, W56b total loss, W60's 553 s survival window, W62's 839 s loss) means the other 15 rows' branch commits may never have existed (direct land) or may have expired unrecorded — unscanned here; the lander machine's refs are not in this clone. Hub FIX notes are NIC either way (`burst/supervisor.py:102-106` drops event `at`), so in-clone rounds are lower bounds.
- **Hub instants are NIC.** Per-row hub READY/FIX/claimed/LANDED seconds are not in this clone; the hub window 03:32:23-03:33:12Z is brief-relayed (tier B) and per-row order inside its 49 s is not reconstructible. Order-preserved commit->hub endpoints (208 s / 137 s on the hub-start anchor) assume hub order = commit order, which is NIC.
- **The interim train and the post-window cluster are not wave-62.** The 03:13:53-03:14:20Z train (15 commits) is used only for the censor-ledger re-read; its hub label (wave/window) is NIC in this clone. The 03:43:52-03:44:05Z cluster (7 commits, git17 twice) is excluded by git clock and its hub window/tier is NIC — flagged for the next allocated wave, otherwise unscanned scope, as are the sibling-owned wave-62 facet reads.
- **Recovery denominators are small and partly unattributed.** Wave-60-hub-end -> filed is priced for the full slice (291-307 s, n=10) and cohort (291-348 s, n=15) by decode; hub-end->filed after wave-62 is priced for git8 (338 s, n=1 seat-attributed) and as a batch for 4 known refill refs (335-340 s, median 337 s; 3 seats NIC — never assigned by order). 6/10 refill filings are absent from this clone at freeze and 10/10 filed->land legs are censored, so no cohort recovery median exists for wave-62 refills. The 6 pre-train refs filed 03:27:46Z-03:27:54Z have NIC seat attribution and NIC semantics (HEAD naming = 0; excluded from the batch by clock only).
- **Bands are not extended.** 338 s (n=1), 337 s (n=4 subset) and 299 s (n=10 slice median) are recorded only; the [470, 592] s series and [546, 592] s doubles floor are untouched, and no band value is applied to a censored seat without a resolving instant. The 2026-12-15 filing acceleration (567 s -> 295 s -> 338 s for git8) is a recorded series, not a new floor.
- **Doubles/blocked/zero-open lists are tier B at probe.** Semantics of "doubles" are undefined in-clone; the blocked14 list intersects the cohort in 6 seats (git2,10,13,14,16,19), a list tension this study quotes without analysing per-seat blocked outcomes (owned by the sibling git2/git10/git13/git14/git16 facets). Claimed17/todo24 are probe counts, not wave-62 denominators.
- **Git-clock vs board-clock.** Board ages use tier-D filing decodes against tier-M land commits; hub-anchored legs use the tier-B window as a labelled anchor/bracket. No clock is pooled across tiers, and the W62-vs-W60 commit->hub comparison is kept per-anchor for the same reason.
- **Scope artifact.** `opencode.json` carries a pre-existing unstaged harness edit in this worktree; it is not row work, is left untouched and is never staged or committed by this row.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill10 cycle484, allocation git8 double-landing-wave62-rework): 15 rows landed git at hub 2026-12-15T03:32:23-03:33:12Z (seats git2,3,8,10,11,12,13,14,15,16,18,19,20,36,39; proofs PASS); probe claimed17/todo24/blocked15; doubles git1,9,10,17,19,21,24,27,34,40,42; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; zero-open git2,3,8,10,11,12,13,14,15,16; scoped landed >=2058 (15 new since 2026-12-15T03:28:09Z) | 2026-12-15 | tool (row brief) | Hub LANDED window, cohort/zero-open/doubles/blocked lists, proofs, slice |
| S2 | `git log HEAD` recomputed this run at freeze HEAD `535812e` (committer 2026-12-14T22:44:05-05:00 = 2026-12-15T03:44:05Z): 15-commit train 03:28:55-03:30:06Z (`7245f39de`, `a9327df5c`, `88dd01f3b`, `626274ab2`, `5baef89ad`, `f479516e2`, `2dc1d464c`, `ec67a9945`, `3f522cdfa`, `5769b83f8`, `209a62948`, `358319e29`, `62b9d6765`, `6914905ac`, `80161d684`), 15x1-file; HEAD naming = 1 and `--all` naming = 1 for all 15 row ids; prior commit is the interim train's last land at 03:14:20Z (875 s gap), next cluster at 03:43:52Z (826 s gap) | 2026-12-15 | tool (git measurement) | Train reconciliation, land counts, board ages, cadence |
| S3 | `git for-each-ref refs/heads/burst/` / `git fsck --unreachable` re-run this run 2026-12-15: 10 burst refs all pointing at `535812e` — 6 filed 03:27:46-03:27:54Z (HEAD naming = 0, seats NIC), 4 filed 03:38:47-03:38:52Z (this row among them); unreachable empty; 0/15 wave-62 branch commits reachable | 2026-12-15 | tool (git measurement) | Carry NIC extent, refill-batch filings, pre-train refs |
| S4 | `studies/git8-double-landing-wave60-rework-1214.md` (2026-12-15): W60 25/25/25 at freeze `4379a4c` 03:09:05Z; carries 4/4 reachable (lags 495-796 s); git8 refill 295 s hub-end / 501 s git-clock; 4 known refill refs at 291-297 s; 6 wave-56 refs censored >=41.2 min | 2026-12-15 | method | Direct predecessor, censor ledger baseline, series |
| S5 | `studies/git8-double-landing-wave56b-rework-1214.md` (2026-12-15): W56b 25 train / 23 cohort / 22 slice at freeze `59f18ce` 02:39:30Z; carries NIC (0/25 reachable); git8 refill 567 s hub-end / 786 s git-clock; 8 known refill refs with land legs censored | 2026-12-15 | method | Set-shape precedent, censor ledger origin, series |
| S6 | `studies/git8-double-landing-wave49b-rework-1214.md` (2026-12-15): 9/9 carries patch-id+blob identical at 00:29:08Z freeze, 0/9 reachable at 01:43:42Z; git8 hub-end leg 333 s / git-clock 512 s; carry-vs-double DECIDED definition | 2026-12-15 | method | Carry-expiry precedent, double definition |
| S7 | `studies/git8-double-landing-wave47-rework-1214.md` (2026-12-15): W47 5/5 seats, 4/4 carries, 2/5 salvage (`b84c607` +909 s, `9ff1236` +989 s), refill bracket [366, 425] s | 2026-12-15 | method | Salvage precedent, form |
| S8 | `studies/git8-double-landing-wave43b-rework-1214.md` (2026-12-14): pending-evidence form (tier-B pass, NIC cells never zeroed); git8 refill bracket [340, 372] s; all-measured series [470, 592] s (n=5) | 2026-12-14 | method | NIC discipline, band anchor, git8 successive leg |
| S9 | `studies/git8-double-landing-wave37-rework-1214.md` (2026-12-14): W37 3 rows/3 seats, 0/3 FIX, 3/3 patch-id carries, 478 s refill-filed; doubles floor 546 s (band [546, 592] s, n=3) | 2026-12-14 | method | Carry comparator, doubles floor |
| S10 | Interim and post-window trains recomputed this run 2026-12-15 (`git log HEAD`): interim 03:13:53-03:14:20Z 15 commits clearing git5,7,6,1,4,9 at board ages 46.12-46.38 min; post-window 03:43:52-03:44:05Z 7 commits (git39,17,19,36,18,17,20) with git17 twice | 2026-12-15 | tool (git measurement) | Censor ledger closure, excluded-cluster flag |
| S11 | `studies/same-seat-double-landing-1210.md` (2026-12-10): same-seat-double queue law and carry-vs-double boundary; row-id decode method `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10) | 2026-12-10 | method | Double definition, filing instants |
| S12 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), re-read 2026-12-15: per-row hub READY/FIX/claimed/LANDED seconds absent from this clone | 2026-12-15 | tool | NIC proof for hub instants; FIX lower bound |
| S13 | Refill/ref decodes this run (tier D + tier M refs): this row `t_261215033850d007d0` = 2026-12-15T03:38:50Z (hub-end lag 338 s, bracket [338, 387] s, git-clock lag 524 s from last train commit `80161d684` 03:30:06Z); three further refs filed 03:38:47/03:38:48/03:38:52Z (hub-end lags 335/336/340 s); HEAD naming this row = 0 at freeze | 2026-12-15 | tool (row-id decode + refs) | Recovery legs, denominators |

Dated tally: S1-S13 = 13 dated sources, 2026-12-10 to 2026-12-15, inside the 60-day tool threshold at reference date 2026-12-15.

## CHECK

Brief CHECK: `test -f studies/git8-double-landing-wave62-rework-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-double-landing-wave62-rework-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git8-double-landing-wave62-rework-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git8-double-landing-wave62-rework-1214.md`; the harness `opencode.json` edit is pre-existing, left untouched and never staged.

CHECK output (filled from this run, checker sub-agent):

- `test -f studies/git8-double-landing-wave62-rework-1214.md` → OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-double-landing-wave62-rework-1214.md` → `47` (>= 5 required; checker run, before this block's own fill).
- `python3 tools/study_freshness_check.py studies/git8-double-landing-wave62-rework-1214.md --today 2026-12-15` → exit 0: `dated=32 oldest=2026-12-10 reference=2026-12-15`, no STALE line.
- `python3 -m pytest -q` → `5727 passed, 4 skipped, 409 xfailed in 199.12s`, exit 0 (checker run, this row adds no code).
- Headline spot-check (checker): HEAD naming = 1 and `--all` naming = 1 for all 15 §2 row ids; freeze HEAD `535812e` at 2026-12-15T03:44:05Z; train first/last commits `7245f39de` 03:28:55Z / `80161d684` 03:30:06Z (71 s span) — all match.
- `git status --porcelain` → ` M opencode.json` (pre-existing harness edit, never staged) plus `?? studies/git8-double-landing-wave62-rework-1214.md` only.

## FILES

studies/git8-double-landing-wave62-rework-1214.md (new, this file only)
