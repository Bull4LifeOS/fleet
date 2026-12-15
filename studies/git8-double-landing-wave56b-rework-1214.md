# SL-GOAL study: git8 double-landing wave56b rework paths — 25-seat git train / 23-row hub cohort / 22-row zero-open slice, 0 duplicate HEAD lands, carry and salvage NIC at the 02:39Z freeze, git8 refill stamped 567 s after hub-end (fill24 cycle477)

Slug: `git8-double-landing-wave56b-rework-1214` · Seat: git8 · This row: `t_261215022751cfc6cb` (SL-GOAL fill24 cycle477; allocation git8 double-landing-wave56b-rework; filed 2026-12-15T02:27:51Z by row-id decode, tier D) · Date: 2026-12-15

FILES: studies/git8-double-landing-wave56b-rework-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first action; model/agent config, left untouched and never staged; same precedent as `studies/git8-double-landing-wave49b-rework-1214.md:7`, 2026-12-15).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: for the wave-56 second cohort — the seats emptied when 23 rows landed git at hub 2026-12-15T02:17:27-02:18:24Z (seats git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50; proofs PASS) plus git1 routing-out, 24 allocations in fill24 cycle477 — did any seat double-land, what rework paths followed (branch carries, salvage commits, carrier forms on the pass rows; refill-and-reclaim legs for the emptied seats afterwards), what were the recovery cycle times, and how does this pass read against the measured carries and salvage shares of waves 37/38/39/43b/47/49b? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations. **Operational b-slice, fixed here:** following the wave-49b precedent (`studies/git8-double-landing-wave49b-rework-1214.md:11,31`, 2026-12-15), the wave-56b cohort is the zero-open-at-probe slice of the wave-56 landing cohort. At probe (brief, tier B) zero-open is git1,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50, so the slice is cohort ∩ zero-open = 22/23 = 95.7% (all of the cohort except git2, which is also on the brief's doubles and blocked lists at probe). git1 (routing-out, zero-open, not in the 23) and git10 (in the git train, in neither the 23 nor zero-open) are reconciled in the train table and excluded from the cohort denominators. Sibling git1 owns the first-cohort double-landing read of the same event; this file is gap-only against it and against the other twenty-three fill24 facets.
- **BEST:** Reuse, do not rebuild. The six-field double-landing reporting form, tier labels and carry-vs-double boundary are owned by `studies/git8-double-landing-wave49b-rework-1214.md` (2026-12-15) and `studies/git8-double-landing-wave47-rework-1214.md` (2026-12-15), with the pending-evidence form of `studies/git8-double-landing-wave43b-rework-1214.md` (2026-12-14); the same-seat-double queue law by `studies/same-seat-double-landing-1210.md` (2026-12-10); the row-id decode by `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10). Gap only this file fills: (1) there is **no landing-freeze sibling measurement of wave-56 carries in this clone at all** (no `*wave56*` study exists at freeze, measured 2026-12-15) and at the 02:39:30Z freeze, 1439 s after the last cohort commit, 0 cohort branch commits are reachable — so unlike wave-49b (carries tier M-cited from an earlier freeze), wave-56b carry and salvage shares are flat NIC and the capture-at-freeze rule is load-bearing in the stronger form; (2) the git train (25 seats) does not equal the brief cohort (23): the two extra seats are git1-routing-out and git10 train-only, a reconciliation no predecessor needed because wave-49b's train matched its cohort 13/13; (3) two wave-49b censored legs clear in this train and are now priced: git8 `t_261215003716fb0e08` and the then-unattributed `t_261215003715cd81f6` (now git1's, by subject); (4) git8's successive refill-filed legs can be read on one anchor (hub-end) across W43b/W47/W49b/W56b.
- **DATA:** Measured 2026-12-15 in this worktree at freeze HEAD `59f18ce` (committer 2026-12-14T21:39:30-05:00 = 2026-12-15T02:39:30Z). Tier M: `git log HEAD` committer clocks, subject seat/row naming, `git log HEAD/--all --grep=<row id>` naming counts, `git show --stat` (1 file per train commit), `git for-each-ref refs/heads/burst/`, `git fsck --unreachable`. Tier D: row-id filing decodes (first 12 digits after `t_` as YYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10). Tier B: hub LANDED window 2026-12-15T02:17:27-02:18:24Z, 23-seat list, proofs PASS, probe claimed27/todo0/blocked15, doubles list, blocked15 list, zero-open list, scoped landed >=1983 — all from this row's brief. Tier NIC: per-row hub READY/FIX/claimed/LANDED seconds (`burst/supervisor.py:102-106` `notes_of` drops event `at`), branch subjects, patch-ids and blobs for wave-56 rows (0 reachable at freeze), seat attribution of refill branch refs (ref names carry row ids only). n = 25 train commits / 23 cohort rows / 22 b-slice rows / 1 wave.
- **PLAN:** (1) freeze HEAD `59f18ce` and isolate the git train bracketing the hub window (commit->hub lag >100 s either side); (2) reconcile train seats against the brief cohort and zero-open lists row by row; (3) tabulate per row: filed decode, land commit + clock, HEAD/--all naming counts, board age, commit->hub bracket, slice flag; (4) classify carry / single / double honestly (NIC where branch commits are unreachable, never zero); (5) price recovery legs: git8's own hub-end->filed point and git-clock leg, the unattributed refill-ref batch with its denominator, successive git8 legs vs W43b/W47/W49b; (6) compare to the W37-W49b series without pooling subsets or extending bands; (7) ranked recipe by deciding numbers; (8) hand the brief CHECK, freshness tool and full suite to the checker sub-agent; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; every number traces to a tier label and a denominator; `git status` shows only this study file as row work (the noted harness artifact aside); full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-15). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

DECIDED (H05): report three nested sets and never merge them — git train 25 seats (tier M), brief hub cohort 23 (tier B), b-slice 22 = cohort ∩ zero-open (tier B join, this study's slice). Count a duplicate only as two HEAD land commits for one row, or two rows of one seat in the pass (boundary owned by `studies/git8-double-landing-wave49b-rework-1214.md`, 2026-12-15); the brief's probe "doubles" list is quoted as a list fact only, never as double-landings, because its semantics are undefined in-clone.

## Question

When the wave-56 pass lands 23 rows from 23 seats at hub 2026-12-15T02:17:27-02:18:24Z (57 s window; proofs PASS), did any seat double-land, what rework paths followed — branch carries, salvage commits, carrier forms, and refill-and-reclaim legs for the emptied seats afterwards — what were the recovery cycle times, and how does a 23-row cohort (22-row zero-open second-cohort slice) read against the measured carries (W37 3/3, W39 4/4, W47 4/4, W49b 9/9 cited) and salvage shares (W47 2/5) of the earlier waves? Which single reporting rule keeps a branch commit plus its land commit from being miscounted as a double landing — including when no landing-freeze snapshot of the branch commits exists in the clone at all — and keeps the 25-commit git train from being silently equated with the 23-row hub cohort?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git at this freeze, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone / not reachable; censored = no resolving instant at freeze):

- **Freeze (tier M):** HEAD `59f18ce`, committer 2026-12-14T21:39:30-05:00 = 2026-12-15T02:39:30Z. This is 1439 s after the last wave-56 train commit (02:15:31Z) and 1266 s after the hub window end.
- **Wave-56 pass (tier B):** 23 rows, 23 seats — git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50 — hub LANDED 2026-12-15T02:17:27Z-02:18:24Z (57 s), proofs PASS; at probe claimed27/todo0/blocked15, doubles git2,3,10,14,16,21,24,27, blocked15 rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (cite only), zero-open exactly git1,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50; scoped landed >=1983 (23 new since 2026-12-15T02:17:25Z).
- **Git train (tier M):** the contiguous HEAD-ancestry cluster 2026-12-15T02:14:38Z-02:15:31Z (53 s span, 25 commits, gaps 1-4 s, mean 2.21 s), preceded by a 938 s gap (prior train ends 01:59:00Z) and followed by an 823 s gap to the next cluster start (02:29:14Z) — the ~15 min train cadence of the wave-53/55 reads (`studies/git22-claimed-to-land-cycle-time-wave55-1214.md`, 2026-12-15). Train seats in commit order: git10,1,46,8,32,6,7,5,4,43,47,2,20,40,35,49,13,42,45,11,34,50,19,39,9 — 25 distinct. Reconciliation: train − cohort = {git1 (routing-out per brief), git10 (train-only; subject is a non-study SL-A commit on `skills/superleader/references/cost-routing.md`)}; cohort − train = {} (every cohort seat is in the train). Each train commit touches exactly 1 file (24 study files + git10's code file).
- **Wave-56b slice (this study):** cohort ∩ zero-open = 22/23 = 95.7% (excludes git2 only). "Second cohort" is a second allocation read of the same landing event, not a time-subset.
- **HEAD-land count (tier M):** commits in HEAD naming the row id (`git log HEAD --grep=<row id>`), and `--all` naming for branch reachability. Both are 1 for all 25 train rows at freeze.
- **Branch commits (tier M at this freeze):** 0 of the 25 cohort/train branch commits are reachable — `git log --all` naming collapses to the single land commit for every row, no `burst/t_<train row>` ref exists (the 10 burst refs present are all rows filed >= 2026-12-15T02:27:43Z, pointing at base `59f18ce`), and `git fsck --unreachable` is empty. No wave-56 sibling study in this clone measured carries at a landing freeze, so patch-id/blob equality and direct-vs-salvage subjects are NIC for wave-56b — not tier M-cited as in wave-49b, and never zero.
- **Refill rows (tier D + tier M refs):** fill24 cycle477 replacements, one per allocation. This row (git8) filed 2026-12-15T02:27:51Z, 0 commits naming it in HEAD at freeze (censored by construction). Eight further `burst/t_*` refs filed 02:27:43-02:28:21Z exist at base (seat attribution NIC in-clone — ref names are row ids only, never assigned by order). The remaining refill filings (24 allocations − 9 known refs incl. this row = 15) are NIC in this clone. All 24 filed->land legs are censored at freeze (every burst ref points at `59f18ce`, the pre-wave base).
- **Bands (carried, not rebuilt, never extended from a subset):** doubles' filing-lag floor 546 s (band [546, 592] s, n=3, per `studies/git8-double-landing-wave37-rework-1214.md`, 2026-12-14); all-measured refill-filed series [470, 592] s (n=5, per `studies/git8-double-landing-wave43b-rework-1214.md`, 2026-12-14); board-age bands A<20, B20-60, C60-120, D120-200, E>=200 min (house form). No clock is pooled across tiers; hub-anchored lags are labelled with their anchor (window-end point vs window bracket).

## Results

### 1. The wave-56 / wave-56b pass (tier B + tier M)

| Item | Train (M) | Cohort (B) | b-slice (B join) |
|---|---|---|---|
| Rows / distinct seats | 25 / 25 | 23 / 23 | 22 / 22 |
| Same-pass doubles (seat repeats) | 0/25 | 0/23 | 0/22 |
| Duplicate HEAD lands (2 commits / row) | 0/25 | 0/23 (HEAD naming = 1) | 0/22 |
| Git span | 02:14:38-02:15:31Z = 53 s | 02:14:42-02:15:31Z = 49 s | 49 s (same endpoints) |
| Hub window | — | 02:17:27-02:18:24Z = 57 s (107.5% of train span; 116.3% of cohort span) | — |
| Commit->hub leg | any-pairing [116, 226] s | any-pairing [116, 222] s; order-preserved endpoints 165 s (first, git46) / 173 s (last, git9) if hub order = commit order (NIC) | same as cohort |
| Board age (filed->commit, min) | median 62.90, range 52.57-182.45 (n=25) | median 62.70, range 52.57-182.45 (n=23) | median 62.68, range 52.57-107.57 (n=22) |
| Board-age bands A/B/C/D/E | 0/3/20/2/0 | 0/3/19/1/0 | 0/3/19/0/0 |
| Branch carries evidenced | NIC (0 reachable) | NIC | NIC |
| Salvage share | NIC | NIC | NIC |
| Proofs PASS | — | PASS (per brief) | — |

Filing-batch shape of the cohort (tier D): 14/23 rows filed in the single minute 2026-12-15T01:12Z, 3 at 01:22Z, 2 at 01:02Z, 2 at 00:27Z, 1 at 00:37Z (git8), 1 at 2026-12-14T23:12:36Z (git2, the 182.45 min outlier and the slice's only exclusion). The tight age median is therefore a filing-batch artefact, not a seat-pace signal.

### 2. Per-row landing and rework path (tier M + tier D; commit->hub = [hub-start − land, hub-end − land])

| Seat | Row id (filed, D) | Land commit (M) | HEAD lands | Board age (min) | Commit->hub (s) | Slice |
|---|---|---|---:|---:|---|---|
| git10 | `t_261214235325f5da5e` (23:53:25Z, 12-14) | `9d9d063` 02:14:38Z | 1 | 141.22 | [169, 226] | train only |
| git1 | `t_261215003715cd81f6` (00:37:15Z) | `9a85163` 02:14:40Z | 1 | 97.42 | [167, 224] | routing-out |
| git46 | `t_2612150112439dd9c1` (01:12:43Z) | `4010aa8` 02:14:42Z | 1 | 61.98 | [165, 222] | C+B |
| git8 | `t_261215003716fb0e08` (00:37:16Z) | `29421a9` 02:14:45Z | 1 | 97.48 | [162, 219] | C+B |
| git32 | `t_2612150122149719c5` (01:22:14Z) | `05c4634` 02:14:48Z | 1 | 52.57 | [159, 216] | C+B |
| git6 | `t_261215010211fb2730` (01:02:11Z) | `460d516` 02:14:50Z | 1 | 72.65 | [157, 214] | C+B |
| git7 | `t_2612150027224ba0fa` (00:27:22Z) | `7dba075` 02:14:52Z | 1 | 107.50 | [155, 212] | C+B |
| git5 | `t_261215002720fc87e8` (00:27:20Z) | `dc3de47` 02:14:54Z | 1 | 107.57 | [153, 210] | C+B |
| git4 | `t_2612150102099822e6` (01:02:09Z) | `e0aa315` 02:14:56Z | 1 | 72.78 | [151, 208] | C+B |
| git43 | `t_2612150112367097f5` (01:12:36Z) | `326e4d6` 02:14:59Z | 1 | 62.38 | [148, 205] | C+B |
| git47 | `t_26121501124449e1f2` (01:12:44Z) | `a2c8a63` 02:15:02Z | 1 | 62.30 | [145, 202] | C+B |
| git2 | `t_2612142312368eee68` (23:12:36Z) | `bd9a647` 02:15:03Z | 1 | 182.45 | [144, 201] | C only |
| git20 | `t_26121501122331a64e` (01:12:23Z) | `7f1d69f` 02:15:05Z | 1 | 62.70 | [142, 199] | C+B |
| git40 | `t_261215011231f6c1c9` (01:12:31Z) | `4abf70c` 02:15:07Z | 1 | 62.60 | [140, 197] | C+B |
| git35 | `t_261215012215674ce8` (01:22:15Z) | `68a254f` 02:15:09Z | 1 | 52.90 | [138, 195] | C+B |
| git49 | `t_261215011247bde635` (01:12:47Z) | `1a15c1c` 02:15:11Z | 1 | 62.40 | [136, 193] | C+B |
| git13 | `t_2612150112124574de` (01:12:12Z) | `6cbb055` 02:15:13Z | 1 | 63.02 | [134, 191] | C+B |
| git42 | `t_261215011235a2ea5b` (01:12:35Z) | `9f69969` 02:15:15Z | 1 | 62.67 | [132, 189] | C+B |
| git45 | `t_261215011240ac4eee` (01:12:40Z) | `0a17080` 02:15:17Z | 1 | 62.62 | [130, 187] | C+B |
| git11 | `t_2612150112091e0a09` (01:12:09Z) | `5859d38` 02:15:19Z | 1 | 63.17 | [128, 185] | C+B |
| git34 | `t_261215011229ac76a0` (01:12:29Z) | `10a7d3c` 02:15:23Z | 1 | 62.90 | [124, 181] | C+B |
| git50 | `t_2612150112499fecbc` (01:12:49Z) | `df59957` 02:15:25Z | 1 | 62.60 | [122, 179] | C+B |
| git19 | `t_261215011221c28558` (01:12:21Z) | `8a14fd3` 02:15:26Z | 1 | 63.08 | [121, 178] | C+B |
| git39 | `t_261215012222f2b77f` (01:22:22Z) | `6b65fd6` 02:15:28Z | 1 | 53.10 | [119, 176] | C+B |
| git9 | `t_26121501120705b2d7` (01:12:07Z) | `ce798d3` 02:15:31Z | 1 | 63.40 | [116, 173] | C+B |

(C+B = in brief cohort and in zero-open slice; C only = cohort but not zero-open at probe.)

### 3. Carry vs double (the deciding distinction — with no landing-freeze snapshot this wave)

| Row class | Train n=25 | At this freeze `59f18ce` 02:39:30Z (tier M) | Verdict |
|---|---:|---|---|
| Double land (two HEAD commits naming one row) | 0/25 | HEAD naming = 1 and `--all` naming = 1 for 25/25 row ids | — |
| Same-pass double (two rows of one seat in train/cohort) | 0/25 | 25 distinct train seats, 23 distinct cohort seats | — |
| Branch carry (branch + land commit, identical patch-id/blob) | NIC/25 | 0 branch commits reachable; no landing-freeze snapshot in clone | NIC — never 0 |
| Single land (no branch commit) | NIC/25 | indistinguishable from an expired carry at this freeze | NIC |
| Salvage commit (branch subject "left uncommitted") | NIC/25 | subjects unreachable and unpublished | NIC share |

- Commit-counting at this freeze would report 25/25 singles; commit-counting at a hypothetical landing freeze (as in wave-49b, where it would have reported 9 false doubles) cannot be recomputed at all for wave-56 — neither number is a landing count.
- Probe lists (tier B, quoted never counted): brief doubles git2,3,10,14,16,21,24,27 intersect the train in git2+git10 (2/25), the cohort in git2 only (1/23), and the b-slice in 0/22 — the slice's only exclusion is exactly the cohort's only doubles-list seat. Blocked14 seats intersect the b-slice in 6/22 (git9,13,19,34,40,42), who are simultaneously zero-open at probe per the brief; that tension is a tier-B list fact with NIC semantics, owned by the sibling blocked-seat facets, not analysed here.
- In-clone extra rounds naming train row ids beyond the land commit: **0 evidenced** (naming = 1 everywhere). Hub FIX notes are NIC in this clone either way, so this is a lower bound, not a FIX count.
- Carrier form: single-file land in 25/25 train commits (24 study files, 1 code file for train-only git10). No squash/multi-file carrier is evidenced in the train.

### 4. Recovery cycle times (tier D filings + tier M refs/commits; censored legs marked)

| Leg | n | Values / median | Tier |
|---|---:|---|---|
| git8 hub-end (02:18:24Z) -> this row filed (02:27:51Z) | 1 (this row) | **567 s** (point, window-end anchor); window bracket [567, 624] s | B+D |
| git8 land commit (02:14:45Z) -> this row filed | 1 | 786 s (git-clock leg; never pooled with hub-anchored legs) | M+D |
| Refill-batch refs hub-end -> filed (burst refs filed 02:27:43-02:28:21Z, seats NIC) | 8/24 known | lags 559, 560, 562, 563, 565, 567 (this row), 569, 597 s; median 564 s, range 559-597 s | M-ref + D |
| Refill filed -> refill land | 0/24 landed | all censored at freeze (all burst refs point at base `59f18ce`; HEAD naming this row = 0) | M |
| Wave-49b censored legs cleared in this train: git8 `29421a9` (97.48 min board age), git1 `9a85163` (97.42 min; the row left unattributed at `studies/git8-double-landing-wave49b-rework-1214.md:115`, 2026-12-15) | 2 | both landed in the wave-56 train, HEAD naming = 1 each | M |

Successive git8 refill-filed legs on the hub-end anchor (each row's own convention preserved; brackets recorded, not pooled):

| git8 cycle | Hub-end -> filed | Git-clock -> filed | Source |
|---|---:|---:|---|
| W43b | [340, 372] s bracket | NIC (land instant inside window) | `studies/git8-double-landing-wave43b-rework-1214.md`, 2026-12-14 |
| W47 | [367, 376] s | NIC | `studies/git8-double-landing-wave47-rework-1214.md`, 2026-12-15 |
| W49b | 333 s (n=1 seat point) | 512 s | `studies/git8-double-landing-wave49b-rework-1214.md:120`, 2026-12-15 |
| **W56b** | **567 s** (bracket [567, 624] s) | **786 s** | this study |

Against the bands: the 567 s hub-end point sits inside both carried bands ([470, 592] s n=5 and [546, 592] s n=3) and the batch refs (559-597 s, median 564 s) sit at the same place — but the batch is 8/24 known filings with seat attribution NIC and every land leg censored, so neither the point nor the subset median extends a band; they are recorded. Both git8 legs lengthened vs W49b — hub-end +234 s (567 vs 333 s) and git-clock +274 s (786 vs 512 s) — while commit->hub endpoints also lengthened slightly (165-173 s here vs 155-157 s in W49b), which is why the clocks are labelled and never pooled.

### 5. Series context (carried from dated sibling studies, not remeasured)

| Wave | Pass shape | FIX rounds (in-clone) | Carries | Salvage/rescue | Refill-filed |
|---|---|---|---:|---|---:|
| W37 (2026-12-14) | 3 rows / 3 seats | 0/3 | 3/3 | 0 | 478 s |
| W38 (2026-12-14) | 5 rows / 5 seats | 0/5 (+1 FIX on a carry row) | NIC | 0 | 473 s |
| W39 (2026-12-14) | 4 rows / 4 seats | 0/4 | 4/4 | 1 rescue (`406cd6f`) | 470 s |
| W43b (2026-12-14) | 15 rows / 15 seats | NIC | NIC | NIC | [340, 372] s (git8 bracket) |
| W47 (2026-12-15) | 5 rows / 5 seats | 0/5 | 4/4 | 2/5 salvage | [366, 425] s batch |
| W49b (2026-12-15) | 13 rows / 13 seats | 0 evidenced | 9/9 (M-cited) | NIC (refs expired) | 344 s median, landed subset n=10 |
| **W56b (2026-12-15)** | **25 train / 23 cohort / 22 slice** | **0 evidenced** | **NIC (no snapshot)** | **NIC** | **567 s git8 point; 564 s batch median n=8 refs** |

Wave-56b extends the no-duplicate-landing series (0 same-pass doubles, 0 duplicate HEAD lands in every measured pass since wave-29) to the largest train yet (25 commits), and is the first allocated wave where the carry question cannot be answered even at second hand in-clone: wave-49b at least had a dated landing-freeze measurement to cite.

## Findings

1. **Wave-56b is not a double landing on any evidenced definition: 25 train seats distinct, 23 cohort seats distinct, 0 same-pass doubles, 0 rows with 2 HEAD lands.** HEAD naming = 1 and `--all` naming = 1 for all 25 train row ids at freeze `59f18ce`. The brief's probe "doubles" list (git2,3,10,14,16,21,24,27) is a different, undefined-in-clone list: it intersects the b-slice in 0/22 seats, so the slice whose seats the brief calls zero-open contains no doubles-list seat at all.

2. **The train is not the cohort: 25 ≠ 23 ≠ 22, and each step is named.** Train (tier M, 25) minus cohort (tier B, 23) = git1 (routing-out, named in the brief) and git10 (train-only, a non-study SL-A commit, on both probe doubles and blocked lists). Cohort minus b-slice (22) = git2 (182.45 min board age, the cohort maximum; on both probe lists). Any study that equates the 02:14Z git train with the 02:17Z hub cohort silently imports git10's 141.22 min age and git2's outlier into the wave-56 median.

3. **Carry and salvage for wave-56 are NIC, in the strong sense.** Unlike wave-49b — where a sibling measured 9/9 identical patch-id+blob at the 00:29:08Z freeze (`studies/git8-double-landing-wave49b-rework-1214.md:84-86`, 2026-12-15) — no wave-56 landing-freeze measurement exists in this clone, and at 02:39:30Z (1439 s after the last train commit) 0/25 branch commits are reachable, no cohort branch ref exists, and `git fsck --unreachable` is empty. Wave-47's salvage share (2/5 = 40%) and wave-49b's 9/9 carries therefore have no wave-56 counterpart: the honest salvage cell is NIC, not 0, and not carried over.

4. **Two previously censored legs cleared in this train, and they price the queue wait.** git8's wave-49b refill row `t_261215003716fb0e08`, censored at the 01:43:42Z wave-49b freeze, landed 2026-12-15T02:14:45Z at 97.48 min board age; the row wave-49b left unattributed, `t_261215003715cd81f6`, is git1's wave-49 study (`9a85163`, 02:14:40Z, 97.42 min) by its subject line. Censored in the W49b ledger, resolved in W56b — the censor ledger works only if later waves re-read it.

5. **Recovery for the emptied seats is stamped fast and priced only as a filing lag.** git8's refill filed 567 s after hub-end (bracket [567, 624] s against the window; 786 s on the git clock), inside both carried bands but recorded, not band-extending. The eight known refill refs filed at hub-end lags 559-597 s (median 564 s) — a tight unattributed batch — while 15/24 refill filings and 24/24 land legs are NIC/censored at freeze. No refill landed-medians exist for wave-56b yet; quoting the 564 s subset as a cohort recovery time would repeat the subset-to-band error wave-49b's rule 4 forbids.

6. **The three clocks compress differently.** Git train 53 s (full) / 49 s (cohort) vs hub window 57 s; commit->hub any-pairing [116, 222] s (cohort) with endpoints 165/173 s under order preservation; board ages median ~62.7 min on all three sets, driven by the 01:12Z filing batch (14/23). Reading the 57 s hub window as the land cost would hide ~62 min of queue age and ~567 s of refill stamp lag.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Count landings, not commits, and capture the branch commit's subject, patch-id and blob at the landing freeze — before branch cleanup, and even when no sibling study will publish it. Report per wave: rows/seats/doubles evidenced, HEAD-land count per row, carry pairs (or NIC with ref state), salvage split (or NIC), and each refill leg with denominator and anchor.** | W56b: 25 train / 23 cohort / 22 slice, 0 same-pass doubles, HEAD naming = 1 for 25/25; carries NIC (0/25 branch commits reachable at freeze, no landing-freeze snapshot in clone). W49b proved the expiry (9/9 at 00:29:08Z, 0/9 at 01:43:42Z); W56b proves the worse case — without a snapshot the carry question is unanswerable at any later freeze, however soon (1439 s here). |
| 2 | **Reconcile the git train against the hub cohort by name every wave; never equate them.** | Train 25 − cohort 23 = git1 (routing-out) + git10 (train-only SL-A); cohort 23 − slice 22 = git2 (age 182.45 min, the cohort max). Medians move only because of these named rows (train 62.90 / cohort 62.70 / slice 62.68 min), and the bands composition changes: slice bands 0/3/19/0/0 vs cohort 0/3/19/1/0. |
| 3 | **Treat unreachable branch refs as NIC — never as zero carries, zero salvage or zero FIX rounds; quote list facts (doubles/blocked) as lists, never as landing counts.** | W56b: carries NIC/25, salvage NIC/25, in-clone extra rounds 0 evidenced (lower bound; hub FIX NIC per `burst/supervisor.py:102-106`). Probe doubles intersect slice 0/22 but train 2/25 (git2, git10) — a list intersection is not a double landing on either set. |
| 4 | **Price each recovery leg on its own denominator and anchor; brackets stay brackets, subset medians stay subsets, censored legs stay in the ledger until a later wave clears them.** | git8 W56b: hub-end point 567 s, window bracket [567, 624] s, git-clock 786 s (vs W49b 333 s / 512 s; +234 s / +274 s). Batch refs n=8/24 median 564 s (559-597 s), seats NIC; land legs 0/24 priced. Cleared censors: git8 97.48 min + git1 97.42 min board ages (W49b ledger -> W56b train). Bands [470, 592] s / [546, 592] s untouched. |
| 5 | **Keep git-train, hub-window and board-age clocks separate; quote every leg with its anchor.** | Cohort git span 49 s vs hub 57 s (116.3%); commit->hub [116, 222] s any-pairing; board-age median 62.7 min (n=23) lands inside the 49 s train; refill stamp lag 559-597 s absorbs the queue wait the windows hide. |
| 6 (REJECTED) | **Call wave-56b a double landing because git2/git10 sit on the probe doubles list, or a clean 25-single wave because 0 branch commits survive, or a 25-row cohort because the train has 25 commits — or extend a band from the 564 s subset median.** | Doubles list intersect slice = 0/22 and its semantics are undefined in-clone; 0 reachable branch commits at 02:39:30Z prove expiry/absence in-clone, not clean singles (W49b: same reading would have erased 9 measured carries); train−cohort rows are named (git1 routing-out, git10 train-only); the 564 s median covers 8/24 unattributed filings with all land legs censored. |

Winner: rule 1. It costs one six-field line per wave plus a patch-id/blob/subject snapshot per carry row at the landing freeze; it keeps a carry from being counted as a double at the freeze, a single at a later freeze, and — wave-56b's new case — unanswerable forever when nobody snapshots. Rules 2-5 supply the train/cohort reconciliation, the NIC discipline, the denominator discipline and the three-clock separation; rule 6 is the disqualified reading in all three directions.

Measurable check for the winner (DONE WHEN for its follow-up): at the next allocated wave, the retro output prints per row the branch commit and land commit with patch-id, blob and subject captured at the landing freeze (or NIC with the ref state), the HEAD-land count, the train/cohort/slice reconciliation by named seat, the salvage count (or NIC), and each refill leg with denominator and anchor; a double flag appears only for two HEAD land commits on one row or two rows of one seat in the pass. Recomputing this file's claims at freeze `59f18ce` (2026-12-15T02:39:30Z) must reproduce train 25 / cohort 23 / slice 22, HEAD naming = 1 for 25/25, ages median 62.68 min (slice, n=22), commit->hub cohort bracket [116, 222] s, git8 refill 567 s hub-end / 786 s git-clock, and 0/25 branch commits reachable — all as stated above.

## Limits / unscanned scope

- **One wave, three nested sets (25/23/22).** Every rate is a point or a labelled subset; nothing is headline-grade. The strength is the direction (zero duplicate landings on any set, named reconciliation, tight filing batch), not a precise value.
- **Carry, salvage and FIX are NIC for wave-56b.** No landing-freeze snapshot exists in this clone (no `*wave56*` study at freeze, 2026-12-15) and 0/25 branch commits are reachable at 02:39:30Z, so no patch-id, blob, subject or branch->land lag is quoted. Whether branch commits ever existed for these rows, or landed direct, is unscanned here — the lander machine's refs are not in this clone.
- **Hub instants are NIC.** Per-row hub READY/FIX/claimed/LANDED seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` drops event `at`); the hub window 02:17:27-02:18:24Z is brief-relayed (tier B) and per-row order inside its 57 s is not reconstructible. Order-preserved commit->hub endpoints (165 s / 173 s) are labelled as assuming hub order = commit order, which is NIC. In-clone extra rounds are lower bounds; "0 evidenced" means none evidenced, not none possible.
- **The git10 exclusion is unexplained in-clone.** git10's train commit (`9d9d063`, SL-A code row filed 2026-12-14T23:53:25Z) is in the train, on the probe doubles and blocked lists, and in neither the brief's 23 nor its zero-open list. This study reports it as train-only (tier M fact + tier B absence) and does not guess why its hub landing sits outside the 02:17:27-02:18:24Z window count.
- **Recovery denominators are small and partly unattributed.** Hub-end->filed is priced for git8 (567 s, n=1 seat-attributed) and as an unattributed batch for 8 known refill refs (559-597 s, median 564 s, seats NIC — never assigned by order). 15/24 refill filings are absent from this clone and 24/24 filed->land legs are censored at freeze, so no cohort recovery median exists for wave-56b.
- **Bands are not extended.** 567 s (n=1), 564 s (n=8 unattributed subset) and 786 s (git-clock, n=1) are recorded only; the doubles floor [546, 592] s and all-measured series [470, 592] s are untouched, and no band value is applied to a censored seat without a resolving instant.
- **Wave ids are brief-assigned.** The engine wave id is NIC; "wave-56b" is the zero-open slice of the brief's 02:17:27-02:18:24Z hub confirmation of commits already in HEAD (02:14:38-02:15:31Z). A hub-side re-land after the window is not in this clone. The next train (02:29:14-02:31:25Z) is visible in HEAD but its hub window is outside this brief and is not analysed beyond the cadence gap.
- **Git-clock vs board-clock.** Board ages use tier-D filing decodes against tier-M land commits; hub-anchored legs use the tier-B window as a labelled anchor/bracket. Land and commit clocks are tier M. No clock is pooled across tiers.
- **Doubles/blocked/zero-open lists are tier B at probe.** Semantics of "doubles" are undefined in-clone; the blocked14 list intersects the zero-open slice in 6 seats (git9,13,19,34,40,42), a list tension this study quotes without analysing per-seat blocked outcomes (owned by the sibling git9/git13/git19/git34/git40/git42 facets).
- **Scope artifact.** `opencode.json` carries a pre-existing unstaged harness edit in this worktree; it is not row work, is left untouched and is never staged or committed by this row.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill24 cycle477, allocation git8 double-landing-wave56b-rework): 23 rows landed git at 2026-12-15T02:17:27-02:18:24Z hub (seats git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50; proofs PASS) plus git1 routing-out; probe claimed27/todo0/blocked15; doubles git2,3,10,14,16,21,24,27; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; zero-open git1,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50; scoped landed >=1983 (23 new since 2026-12-15T02:17:25Z) | 2026-12-15 | tool (row brief) | Hub LANDED window, cohort/zero-open/doubles/blocked lists, proofs, b-slice |
| S2 | `git log HEAD` recomputed this run at freeze HEAD `59f18ce` (committer 2026-12-14T21:39:30-05:00 = 2026-12-15T02:39:30Z): 25-commit train 02:14:38-02:15:31Z (`9d9d063`, `9a85163`, `4010aa8`, `29421a9`, `05c4634`, `460d516`, `7dba075`, `dc3de47`, `e0aa315`, `326e4d6`, `a2c8a63`, `bd9a647`, `7f1d69f`, `4abf70c`, `68a254f`, `1a15c1c`, `6cbb055`, `9f69969`, `0a17080`, `5859d38`, `10a7d3c`, `df59957`, `8a14fd3`, `6b65fd6`, `ce798d3`), 1 file each; HEAD naming = 1 and `--all` naming = 1 for all 25 row ids; prior train ends 01:59:00Z (938 s gap), next cluster starts 02:29:14Z (823 s gap) | 2026-12-15 | tool (git measurement) | Train reconciliation, land counts, board ages, cadence |
| S3 | `git for-each-ref refs/heads/burst/` / `git fsck --unreachable` re-run this run 2026-12-15: 10 burst refs, all pointing at base `59f18ce`, all rows filed >= 02:27:43Z (02:27:43,44,46,47,49,51,53, 02:28:21, 02:37:26, 02:39:30Z); no `burst/t_<train row>` ref; unreachable empty | 2026-12-15 | tool (git measurement) | Carry NIC, refill-batch filings, land-leg censoring |
| S4 | `studies/git8-double-landing-wave49b-rework-1214.md:11,31,84-86,115,120,124-133` (2026-12-15): b-slice precedent; 9/9 carries at 00:29:08Z freeze then 0/9 reachable at 01:43:42Z; unattributed `t_261215003715cd81f6` censored; git8 hub-end leg 333 s / git-clock 512 s; W37-W49b series table | 2026-12-15 | method | Form template, carry-expiry precedent, series, cleared censors |
| S5 | `studies/git8-double-landing-wave47-rework-1214.md` (2026-12-15): six-field form; W47 5/5 seats, 4/4 carries, 2/5 salvage (`b84c607` +909 s, `9ff1236` +989 s), refill bracket [366, 425] s | 2026-12-15 | method | Salvage precedent, form |
| S6 | `studies/git8-double-landing-wave43b-rework-1214.md` (2026-12-14): pending-evidence form (tier-B pass, NIC cells never zeroed); git8 refill bracket [340, 372] s; all-measured series [470, 592] s (n=5) | 2026-12-14 | method | NIC discipline, band anchor, git8 successive leg |
| S7 | `studies/git8-double-landing-wave37-rework-1214.md` (2026-12-14): W37 3 rows/3 seats, 0/3 FIX, 3/3 patch-id carries, 478 s refill-filed; doubles floor 546 s (band [546, 592] s, n=3) | 2026-12-14 | method | Carry comparator, doubles floor |
| S8 | `studies/git8-double-landing-wave39-rework-1214.md` (2026-12-14): W39 4 rows/4 seats, 0/4 FIX, 4/4 carries, git36 rescue (`406cd6f`), 470 s refill-filed | 2026-12-14 | method | Rescue precedent, series floor |
| S9 | `studies/git22-claimed-to-land-cycle-time-wave55-1214.md` (2026-12-15): ~15 min train cadence and hub-lag form for the preceding wave55 pass (git train 01:58:45-01:59:00Z, hub 02:00:49-02:01:15Z as cited therein) | 2026-12-15 | method | Cadence, clock separation form |
| S10 | `studies/same-seat-double-landing-1210.md` (2026-12-10): same-seat-double queue law and carry-vs-double boundary; row-id decode method `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10) | 2026-12-10 | method | Double definition, filing instants |
| S11 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), re-read 2026-12-15: per-row hub READY/FIX/claimed/LANDED seconds absent from this clone | 2026-12-15 | tool | NIC proof for hub instants; FIX lower bound |
| S12 | Refill/ref decodes this run (tier D + tier M refs): this row `t_261215022751cfc6cb` = 2026-12-15T02:27:51Z (hub-end lag 567 s, git-clock lag 786 s from `29421a9` 02:14:45Z); seven further refs filed 02:27:43-02:28:21Z (hub-end lags 559-597 s); HEAD naming this row = 0 at freeze | 2026-12-15 | tool (row-id decode + refs) | Recovery legs, denominators |

Dated tally: S1-S12 = 12 dated sources, 2026-12-10 to 2026-12-15, inside the 60-day tool threshold at reference date 2026-12-15.

## CHECK

Brief CHECK: `test -f studies/git8-double-landing-wave56b-rework-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-double-landing-wave56b-rework-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git8-double-landing-wave56b-rework-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git8-double-landing-wave56b-rework-1214.md`; the harness `opencode.json` edit is pre-existing, left untouched and never staged.

CHECK output (filled from this run, checker sub-agent):

- `test -f studies/git8-double-landing-wave56b-rework-1214.md` → OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-double-landing-wave56b-rework-1214.md` → `47` (>= 5 required; 46 at checker run, +1 from this CHECK block's own date).
- `python3 tools/study_freshness_check.py studies/git8-double-landing-wave56b-rework-1214.md --today 2026-12-15` → exit 0: `dated=30 oldest=2026-12-10 reference=2026-12-15`, no STALE line.
- `python3 -m pytest -q` → `5727 passed, 4 skipped, 409 xfailed in 287.98s`, exit 0 (checker run, this row adds no code).
- `git status --porcelain` → ` M opencode.json` (pre-existing harness edit, never staged) plus `?? studies/git8-double-landing-wave56b-rework-1214.md` only.

## FILES

studies/git8-double-landing-wave56b-rework-1214.md (new, this file only)
