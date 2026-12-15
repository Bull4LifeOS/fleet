# SL-GOAL study: git8 double-landing wave60 rework paths — 25-seat train = 25-row hub cohort = 25-row zero-open slice, 0 duplicate HEAD lands, 4/4 reachable branch commits are patch-id+blob carries (21 NIC), refill stamped 291-297 s after hub-end (fill25 cycle481)

Slug: `git8-double-landing-wave60-rework-1214` · Seat: git8 · This row: `t_26121503081302cf74` (SL-GOAL fill25 cycle481; allocation git8 double-landing-wave60-rework; filed 2026-12-15T03:08:13Z by row-id decode, tier D) · Date: 2026-12-15

FILES: studies/git8-double-landing-wave60-rework-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first action; model/agent config, left untouched and never staged; same precedent as `studies/git8-double-landing-wave56b-rework-1214.md:7`, 2026-12-15).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: for wave-60 — the seats emptied when 25 rows landed git at hub 2026-12-15T03:02:19-03:03:18Z (seats git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50; proofs PASS) — did any seat double-land, what rework paths followed (branch carries, salvage commits, carrier forms on the pass rows; refill-and-reclaim legs for the emptied seats afterwards), what were the recovery cycle times, and how does this pass read against the measured passes W37/W39/W43b/W47/W49b/W56b? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations. **Operational slice, fixed here:** following the wave-49b/wave-56b precedent (`studies/git8-double-landing-wave56b-rework-1214.md:11,31-32`, 2026-12-15), report three nested sets and never merge them — git train 25 seats (tier M), brief hub cohort 25 (tier B), slice 25 = cohort ∩ zero-open (tier B join) — even though on this wave the three seat lists coincide exactly (see reconciliation, §1). Sibling facets own the other wave-60 reads (blocked-seat recovery, HELP escape, pace, verdict timing, FIX->landed); this file is gap-only against them and against the landed wave-56/57 studies whose rows land inside this train.
- **BEST:** Reuse, do not rebuild. The six-field double-landing reporting form, tier labels and carry-vs-double boundary are owned by `studies/git8-double-landing-wave56b-rework-1214.md` (2026-12-15) and `studies/git8-double-landing-wave49b-rework-1214.md` (2026-12-15), with the pending-evidence discipline of `studies/git8-double-landing-wave43b-rework-1214.md` (2026-12-14); the same-seat-double queue law by `studies/same-seat-double-landing-1210.md` (2026-12-10); the row-id decode by `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10). Gaps only this file fills: (1) wave-60 is the first allocated wave whose git train (25) exactly equals its brief hub cohort (25) and zero-open slice (25) — no routing-out or train-only seat needs excluding, unlike W56b's 25≠23≠22 (2026-12-15); (2) unlike W56b (0/25 branch commits reachable at its 02:39:30Z freeze, carries NIC), wave-60 was measured 553 s after its last train commit with 4 branch commits still reachable — and all 4/4 are identical patch-id+blob carries, pricing the carries W56b could not; (3) two of the eight known refill refs W56b left censored at 2026-12-15T02:39:30Z (git2, git8) clear inside this train while six (git1,4,5,6,7,9 by branch subject) are still in flight at this freeze; (4) git8's refill-filed leg drops to 295 s hub-end (batch 291-297 s, n=4 known refs), below both carried bands — recorded, not band-extending.
- **DATA:** Measured 2026-12-15 in this worktree at freeze HEAD `4379a4c` (committer 2026-12-14T22:09:05-05:00 = 2026-12-15T03:09:05Z), 553 s after the last wave-60 train commit and 347 s after hub-end. Tier M: `git log HEAD` committer clocks, subject seat/row naming, `git log HEAD/--all --grep=<row id>` naming counts, `git show`/`git diff-tree` file lists, `git patch-id --stable`, tree blob ids (`git rev-parse <commit>:<path>`), `git for-each-ref refs/heads/burst/`, `git fsck --unreachable` (empty). Tier D: row-id filing decodes (first 12 digits after `t_` as YYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10). Tier B: hub LANDED window 2026-12-15T03:02:19-03:03:18Z, 25-seat list, proofs PASS, probe claimed16/todo9/blocked15, doubles list, blocked15 list, zero-open list, scoped landed >=2034 — all from this row's brief. Tier NIC: per-row hub READY/FIX/claimed/LANDED seconds (`burst/supervisor.py:102-106` `notes_of` drops event `at`), branch commits/patch-ids/blobs for 21/25 wave-60 rows (no ref reachable at freeze), seat attribution of the 3 other 03:08 refill refs (ref names carry row ids only), all 25 wave-60 refill land legs (censored at freeze). n = 25 train commits / 25 cohort rows / 25 slice rows / 1 wave.
- **PLAN:** (1) freeze HEAD `4379a4c` and isolate the git train bracketing the hub window; (2) reconcile train seats against the brief cohort and zero-open lists row by row; (3) tabulate per row: filed decode, land commit + clock, HEAD/--all naming counts, board age, commit->hub bracket, reachable-branch flag; (4) classify carry / single / double honestly (patch-id+blob where a branch commit is reachable, NIC where it is not — never zero); (5) price recovery legs: git8's own hub-end->filed point and git-clock leg, the known refill-ref batch with its denominator, the 4 branch->land lags, and the W56b censor ledger re-read; (6) compare to the W37-W56b series without pooling subsets or extending bands; (7) ranked recipe by deciding numbers; (8) hand the brief CHECK, freshness tool and full suite to the checker sub-agent; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; every number traces to a tier label and a denominator; `git status` shows only this study file as row work (the noted harness artifact aside); full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-15). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

DECIDED (H05): report three nested sets and never merge them — git train 25 seats (tier M), brief hub cohort 25 (tier B), slice 25 = cohort ∩ zero-open (tier B join). Count a double only as two HEAD land commits for one row, or two rows of one seat in the pass (boundary owned by `studies/git8-double-landing-wave49b-rework-1214.md`, 2026-12-15); a branch commit plus a land commit with identical patch-id and identical blob is ONE landing (a carry). The brief's probe "doubles" list is quoted as a list fact only, never as double-landings, because its semantics are undefined in-clone.

## Question

When the wave-60 pass lands 25 rows from 25 seats at hub 2026-12-15T03:02:19-03:03:18Z (59 s window; proofs PASS), did any seat double-land, what rework paths followed — branch carries, salvage commits, carrier forms, and refill-and-reclaim legs for the emptied seats afterwards — what were the recovery cycle times, and how does a 25-row cohort (whose train, cohort and zero-open slice coincide) read against the measured carries (W37 3/3, W39 4/4, W47 4/4, W49b 9/9 cited; W56b NIC at its freeze) and salvage share (W47 2/5) of the earlier waves? Which single reporting rule keeps a branch commit plus its land commit from being miscounted as a double landing — including when some branch refs survive at the freeze and most do not — and keeps a near-freeze reachable subset (4/25) from being read as the cohort carry rate?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git at this freeze, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone / not reachable; censored = no resolving instant at freeze):

- **Freeze (tier M):** HEAD `4379a4c`, committer 2026-12-14T22:09:05-05:00 = 2026-12-15T03:09:05Z. This is 553 s after the last wave-60 train commit (02:59:52Z) and 347 s after the hub window end.
- **Wave-60 pass (tier B):** 25 rows, 25 seats — git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50 — hub LANDED 2026-12-15T03:02:19Z-03:03:18Z (59 s), proofs PASS; at probe claimed16/todo9/blocked15, doubles git1,9,10,21,24,27,34,40, blocked15 rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals (cite only, owned by sibling facets), zero-open exactly git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50; scoped landed >=2034 (25 new since 2026-12-15T02:57:46Z).
- **Git train (tier M):** the contiguous HEAD-ancestry cluster 2026-12-15T02:58:55Z-02:59:52Z (57 s span, 25 commits, gaps 1-4 s, mean 2.38 s), preceded by a 910 s gap (prior commit is a single git24 land at 02:43:45Z) and followed by a 553 s gap to the Feed freeze commit (03:09:05Z). Train seats in commit order: git16,15,3,44,12,42,46,14,18,50,19,41,17,20,13,2,49,43,45,47,36,11,39,10,8 — 25 distinct. Reconciliation: train seats = cohort seats = zero-open seats as sets (checked row by row, §2); train − cohort = {} and cohort − train = {}. Carrier files: 23/25 commits touch exactly 1 file; git16 (`3af8cc115`) and git12 (`ad1f013a2`) touch 2 plan docs each (SL-PLAN round-55 rows) — multi-file carriers, not double landings.
- **Wave-60 slice (this study):** cohort ∩ zero-open = 25/25 = 100% (zero-open list = cohort list verbatim, tier B). "Wave-60" is the brief's hub-wave label for this landing event; the engine wave id is NIC (see Limits on waves 58/59).
- **HEAD-land count (tier M):** commits in HEAD naming the row id (`git log HEAD --grep=<row id>`) = 1 for all 25 train rows at freeze. `--all` naming = 2 for 4 rows (git3, git2, git10, git8) and 1 for the other 21 — the 4 extras are reachable branch commits at `refs/heads/burst/<row id>`, priced in §3.
- **Branch commits (tier M at this freeze):** 4 of the 25 train branch commits are reachable (`burst/t_2612150239305f73ae`, `burst/t_26121502282182e377`, `burst/t_2612150237262135b4`, `burst/t_261215022751cfc6cb`, all with parent `59f18ce` 2026-12-15T02:39:30Z); for the other 21 rows no branch ref exists and `git fsck --unreachable` is empty, so patch-id/blob equality and direct-vs-salvage subjects are NIC — never zero, never a cohort rate.
- **Refill rows (tier D + tier M refs):** fill25 cycle481 replacements, one per allocation (25). This row (git8) filed 2026-12-15T03:08:13Z, 0 commits naming it in HEAD at freeze (censored land leg). Three further `burst/t_*` refs filed 2026-12-15T03:08:09Z-03:08:15Z exist pointing at `4379a4c` (seat attribution NIC in-clone — ref names are row ids only, never assigned by order). The remaining 21/25 refill filings are NIC in this clone at freeze. All 25 filed->land legs are censored at freeze.
- **Still-in-flight refs re-read (tier M):** six `burst/t_*` refs filed 2026-12-15T02:27:43Z-02:27:53Z still point at branch commits dated 02:51:34Z-02:55:55Z (parent `59f18ce`); their subjects name git1, git4, git5, git6, git7, git9 wave-56 studies — they are the 6 of W56b's 8 known refill refs whose land legs had not cleared at this freeze (§4).
- **Bands (carried, not rebuilt, never extended from a subset):** doubles' filing-lag floor 546 s (band [546, 592] s, n=3, per `studies/git8-double-landing-wave37-rework-1214.md`, 2026-12-14); all-measured refill-filed series [470, 592] s (n=5, per `studies/git8-double-landing-wave43b-rework-1214.md`, 2026-12-14); board-age bands A<20, B20-60, C60-120, D120-200, E>=200 min (house form). No clock is pooled across tiers; hub-anchored lags are labelled with their anchor (window-end point vs window bracket).

## Results

### 1. The wave-60 pass (tier B + tier M)

| Item | Train (M) | Cohort (B) | Slice (B join) |
|---|---|---|---|
| Rows / distinct seats | 25 / 25 | 25 / 25 | 25 / 25 |
| Same-pass doubles (seat repeats) | 0/25 | 0/25 | 0/25 |
| Duplicate HEAD lands (2 commits / row) | 0/25 | 0/25 (HEAD naming = 1) | 0/25 |
| Git span | 02:58:55-02:59:52Z = 57 s | 57 s (same endpoints) | 57 s |
| Hub window | — | 03:02:19-03:03:18Z = 59 s (103.5% of train span) | — |
| Commit->hub leg | any-pairing [147, 263] s | any-pairing [147, 263] s; order-preserved endpoints 204 s (first, git16) / 147 s (last, git8) if hub order = commit order (NIC) | same as cohort |
| Board age (filed->commit, min) | median 30.90, range 19.28-32.02 (n=25) | same (n=25) | same (n=25) |
| Board-age bands A/B/C/D/E | 5/20/0/0/0 | same | same |
| Branch carries evidenced | 4/4 reachable (patch-id+blob equal); 21 NIC | — | — |
| Salvage share | 0/4 reachable; 21 NIC | — | — |
| Proofs PASS | — | PASS (per brief) | — |

Filing-batch shape of the cohort (tier D): three batches drive the ages — 14 rows filed in the two minutes 2026-12-15T02:27Z-02:28Z (5 at 02:27, 9 at 02:28; fill24-cycle477 rows), 6 at 02:37Z (fill11-cycle478 wave-57 rows), and 5 at 02:39Z (SL-PLAN round-55 / SL-X rows, filed 02:39:30-02:39:38Z). The 30.90 min median (vs W56b's 62.70 min) is therefore a filing-cadence artefact — this train landed only ~20-32 min after its rows were filed — not a seat-pace signal.

### 2. Per-row landing and rework path (tier M + tier D; commit->hub = [hub-start − land, hub-end − land])

| Seat | Row id (filed, D) | Land commit (M) | HEAD lands | Br. | Board age (min) | Commit->hub (s) |
|---|---|---|---:|---|---:|---|
| git16 | `t_2612150239384ee0dc` (02:39:38Z) | `3af8cc115` 02:58:55Z (2 files) | 1 | NIC | 19.28 | [204, 263] |
| git15 | `t_2612150239388a75ae` (02:39:38Z) | `85feb51a9` 02:58:57Z | 1 | NIC | 19.32 | [202, 261] |
| git3 | `t_2612150239305f73ae` (02:39:30Z) | `2577c955b` 02:58:59Z | 1 | carry | 19.48 | [200, 259] |
| git44 | `t_2612150237416312ca` (02:37:41Z) | `3d432af80` 02:59:01Z | 1 | NIC | 21.33 | [198, 257] |
| git12 | `t_261215023938ae5103` (02:39:38Z) | `ad1f013a2` 02:59:03Z (2 files) | 1 | NIC | 19.42 | [196, 255] |
| git42 | `t_261215022809b5f3d7` (02:28:09Z) | `bb0586eb6` 02:59:05Z | 1 | NIC | 30.93 | [194, 253] |
| git46 | `t_2612150228144b5a2f` (02:28:14Z) | `f303fb7a5` 02:59:07Z | 1 | NIC | 30.88 | [192, 251] |
| git14 | `t_261215023938290f53` (02:39:38Z) | `1e2e75837` 02:59:09Z | 1 | NIC | 19.52 | [190, 249] |
| git18 | `t_261215023730a46fb6` (02:37:30Z) | `fbcbc5732` 02:59:11Z | 1 | NIC | 21.68 | [188, 247] |
| git50 | `t_2612150228190babe6` (02:28:19Z) | `af0de0c85` 02:59:13Z | 1 | NIC | 30.90 | [186, 245] |
| git19 | `t_261215022758605fce` (02:27:58Z) | `f47c565f9` 02:59:15Z | 1 | NIC | 31.28 | [184, 243] |
| git41 | `t_261215023739e2897b` (02:37:39Z) | `d0254eb39` 02:59:17Z | 1 | NIC | 21.63 | [182, 241] |
| git17 | `t_261215023728ca0145` (02:37:28Z) | `d4af0fe66` 02:59:20Z | 1 | NIC | 21.87 | [179, 238] |
| git20 | `t_261215022759743647` (02:27:59Z) | `de27ec48e` 02:59:21Z | 1 | NIC | 31.37 | [178, 237] |
| git13 | `t_2612150227566b452b` (02:27:56Z) | `4ebe25294` 02:59:24Z | 1 | NIC | 31.47 | [175, 234] |
| git2 | `t_26121502282182e377` (02:28:21Z) | `4dfb0bc69` 02:59:27Z | 1 | carry | 31.10 | [172, 231] |
| git49 | `t_2612150228181c9ece` (02:28:18Z) | `2345feb4e` 02:59:29Z | 1 | NIC | 31.18 | [170, 229] |
| git43 | `t_2612150228113f7f8c` (02:28:11Z) | `70a259c34` 02:59:31Z | 1 | NIC | 31.33 | [168, 227] |
| git45 | `t_261215022813b1dca0` (02:28:13Z) | `4fe83943d` 02:59:34Z | 1 | NIC | 31.35 | [165, 224] |
| git47 | `t_261215022816c53fc5` (02:28:16Z) | `c667011b2` 02:59:38Z | 1 | NIC | 31.37 | [161, 220] |
| git36 | `t_2612150237357d5348` (02:37:35Z) | `f04434500` 02:59:41Z | 1 | NIC | 22.10 | [158, 217] |
| git11 | `t_2612150227545efdd7` (02:27:54Z) | `6b6ad5161` 02:59:44Z | 1 | NIC | 31.83 | [155, 214] |
| git39 | `t_261215022806dcb2e1` (02:28:06Z) | `535ed6bea` 02:59:47Z | 1 | NIC | 31.68 | [152, 211] |
| git10 | `t_2612150237262135b4` (02:37:26Z) | `4bbb66fd9` 02:59:49Z | 1 | carry | 22.38 | [150, 209] |
| git8 | `t_261215022751cfc6cb` (02:27:51Z) | `0e65fc7b4` 02:59:52Z | 1 | carry | 32.02 | [147, 206] |

(Br. = reachable branch commit at freeze: "carry" = branch + land with identical patch-id and blob (§3); "NIC" = no branch commit reachable. All 25 rows are in train, cohort and slice.)

### 3. Carry vs double (the deciding distinction — with a partial near-freeze snapshot this wave)

| Row class | Train n=25 | At this freeze `4379a4c` 03:09:05Z (tier M) | Verdict |
|---|---:|---|---|
| Double land (two HEAD commits naming one row) | 0/25 | HEAD naming = 1 for 25/25 row ids | — |
| Same-pass double (two rows of one seat in train/cohort) | 0/25 | 25 distinct train seats, 25 distinct cohort seats | — |
| Branch carry (branch + land, identical patch-id/blob) | 4/4 reachable | git3 `bd0bb52`/`2577c955b` patch `627a2069` blob `17e1a508`; git2 `09e39d5`/`4dfb0bc` patch `2760c1c2` blob `4dc16bde`; git10 `0ecfbe3`/`4bbb66f` patch `3f77cfcf` blob `f7fb353f`; git8 `41703b8`/`0e65fc7` patch `bcd9bc68` blob `d9517101` — all 4 identical | 21/25 NIC — never a 4/25 rate |
| Single land (no branch commit) | NIC/25 | indistinguishable from an expired carry at this freeze | NIC |
| Salvage commit (branch subject "left uncommitted") | 0/4 reachable | all 4 reachable branch subjects are direct study/rule subjects; the other 21 unreachable | NIC share |

- Commit-counting at this freeze on `--all` would report 4 false doubles (branch + land for git3, git2, git10, git8); on HEAD it would report 25/25 singles. Neither is a landing count: the 4 pairs are measured carries (identical patch-id and blob, branch parent `59f18ce` 2026-12-15T02:39:30Z in all 4 cases), and the other 21 rows are NIC, not proven singles.
- Branch->land lags (tier M, reachable subset only): git10 495 s (branch 02:51:34Z -> land 02:59:49Z), git8 499 s (02:51:33Z -> 02:59:52Z), git2 601 s (02:49:26Z -> 02:59:27Z), git3 796 s (02:45:43Z -> 02:58:59Z); median 550 s, range 495-796 s (n=4). A subset median — recorded, never a cohort branch->land median.
- Probe lists (tier B, quoted never counted): brief doubles git1,9,10,21,24,27,34,40 intersect the cohort in git10 only (1/25) — and git10 is a *measured carry* (§3), the in-clone proof that doubles-list membership is not a double landing. Blocked14 seats intersect the cohort in 7/25 (git2,10,13,14,16,19,42), who are simultaneously zero-open at probe per the brief; that tension is a tier-B list fact with NIC semantics, owned by the sibling blocked-seat facets, not analysed here.
- In-clone extra rounds naming train row ids beyond the land commit: **0 evidenced in HEAD** (naming = 1 everywhere); the 4 `--all` extras are the branch commits above. Hub FIX notes are NIC in this clone either way, so this is a lower bound, not a FIX count. K05 consequence (unchanged): a FIX->re-READY round is a second READY/branch commit but still one landing; a double needs a second HEAD land.
- Carrier form: 1-file land in 23/25 train commits; 2-file lands are git16 and git12 (SL-PLAN round-55 docs). No squash/multi-row carrier is evidenced in the train.

### 4. Recovery cycle times (tier D filings + tier M refs/commits; censored legs marked)

| Leg | n | Values / median | Tier |
|---|---:|---|---|
| git8 hub-end (03:03:18Z) -> this row filed (03:08:13Z) | 1 (this row) | **295 s** (point, window-end anchor); window bracket [295, 354] s | B+D |
| git8 land commit (02:59:52Z) -> this row filed | 1 | 501 s (git-clock leg; never pooled with hub-anchored legs) | M+D |
| Refill-batch refs hub-end -> filed (burst refs filed 03:08:09-03:08:15Z, seats NIC except git8's own) | 4/25 known | lags 291, 293, 295 (this row), 297 s; median 294 s, range 291-297 s | M-ref + D |
| Refill filed -> refill land | 0/25 landed | all censored at freeze (the 4 known refs point at `4379a4c`; HEAD naming this row = 0) | M |
| Branch -> land (reachable carries) | 4/25 rows | 495, 499, 601, 796 s; median 550 s (subset, §3) | M |
| W56b censor ledger re-read: 8 known refill refs at 2026-12-15T02:39:30Z | 2/8 cleared | git8 (`0e65fc7b4`, 32.02 min board age) and git2 (`4dfb0bc69`, 31.10 min) landed in this train; the other 6 refs (subjects naming git1,4,5,6,7,9 wave-56 studies, branch commits 02:51:34-02:55:55Z) still point at unlanded branch commits at this freeze — land legs censored >= 2472-2482 s (41.2-41.4 min) since filing | M |

Successive git8 refill-filed legs on the hub-end anchor (each row's own convention preserved; brackets recorded, not pooled):

| git8 cycle | Hub-end -> filed | Git-clock -> filed | Source |
|---|---:|---|---|
| W43b | [340, 372] s bracket | NIC (land instant inside window) | `studies/git8-double-landing-wave43b-rework-1214.md`, 2026-12-14 |
| W47 | [367, 376] s | NIC | `studies/git8-double-landing-wave47-rework-1214.md`, 2026-12-15 |
| W49b | 333 s (n=1 seat point) | 512 s | `studies/git8-double-landing-wave49b-rework-1214.md:120`, 2026-12-15 |
| W56b | 567 s (bracket [567, 624] s) | 786 s | `studies/git8-double-landing-wave56b-rework-1214.md`, 2026-12-15 |
| **W60** | **295 s** (bracket [295, 354] s) | **501 s** | this study |

Against the bands: the 295 s hub-end point and the 291-297 s batch sit *below* both carried bands ([470, 592] s n=5 and [546, 592] s n=3) — a faster stamp, not a band extension: the batch is 4/25 known filings with 3 seats unattributed and every land leg censored, and git8's point is n=1. Both git8 legs shortened vs W56b — hub-end −272 s (295 vs 567 s) and git-clock −285 s (501 vs 786 s). The commit->hub legs are not comparable as a single number (any-pairing [147, 263] s here vs [116, 222] s in W56b is a different pairing set; order-preserved hub-start endpoints 204/147 s here vs 165/173 s in W56b), which is why every clock is labelled and none is pooled.

### 5. Series context (carried from dated sibling studies, not remeasured except W60)

| Wave | Pass shape | FIX rounds (in-clone) | Carries | Salvage/rescue | Refill-filed |
|---|---|---|---:|---|---:|
| W37 (2026-12-14) | 3 rows / 3 seats | 0/3 | 3/3 | 0 | 478 s |
| W38 (2026-12-14) | 5 rows / 5 seats | 0/5 (+1 FIX on a carry row) | NIC | 0 | 473 s |
| W39 (2026-12-14) | 4 rows / 4 seats | 0/4 | 4/4 | 1 rescue (`406cd6f`) | 470 s |
| W43b (2026-12-14) | 15 rows / 15 seats | NIC | NIC | NIC | [340, 372] s (git8 bracket) |
| W47 (2026-12-15) | 5 rows / 5 seats | 0/5 | 4/4 | 2/5 salvage | [366, 425] s batch |
| W49b (2026-12-15) | 13 rows / 13 seats | 0 evidenced | 9/9 (M-cited) | NIC (refs expired) | 344 s median, landed subset n=10 |
| W56b (2026-12-15) | 25 train / 23 cohort / 22 slice | 0 evidenced | NIC (no snapshot) | NIC | 567 s git8 point; 564 s batch median n=8 refs |
| **W60 (2026-12-15)** | **25 train / 25 cohort / 25 slice** | **0 evidenced in HEAD** | **4/4 reachable; 21 NIC** | **0/4 reachable; 21 NIC** | **295 s git8 point; 294 s batch median n=4 refs** |

Wave-60 extends the no-duplicate-landing series (0 same-pass doubles, 0 duplicate HEAD lands in every measured pass since wave-29) to a 25-row train that exactly matches its hub cohort, and is the first allocated wave measured fresh enough (553 s post-train) to price a reachable carry subset in-clone — the snapshot race W56b lost entirely.

## Findings

1. **Wave-60 is not a double landing on any evidenced definition: 25 train seats distinct, 25 cohort seats distinct, 0 same-pass doubles, 0 rows with 2 HEAD lands.** HEAD naming = 1 for all 25 train row ids at freeze `4379a4c`. The brief's probe "doubles" list (git1,9,10,21,24,27,34,40) intersects the cohort in git10 only — and git10's row is a measured branch+land carry with identical patch-id (`3f77cfcf`) and blob (`f7fb353f`), i.e. one landing counted twice by commit-counting, not a double landing. List membership is not a landing count.

2. **For the first time in the series, train = cohort = slice (25 = 25 = 25) — by reconciliation, not by assumption.** The W56b corrections (git1 routing-out, git10 train-only, git2 excluded from the slice) have no wave-60 counterpart: every train seat is a cohort seat and every cohort seat is zero-open at probe. The three sets are still reported separately because their tiers differ (M vs B vs B-join); equating them without the row-by-row check is exactly the error W56b's 25≠23≠22 exposed.

3. **Carries are priced on a reachable subset — 4/4 — and NIC on the rest (21/25).** At 553 s after the last train commit (347 s after hub-end), the 4 surviving branch refs (git3, git2, git10, git8; all parent `59f18ce`) each carry patch-id+blob identical to their land commit, with branch->land lags 495-796 s (median 550 s, n=4). This confirms the carry form at wave-60 scale but does **not** give a cohort carry rate: 21 rows have no reachable branch commit and `git fsck --unreachable` is empty, so their carry/single/salvage status is NIC. W49b proved refs expire between freezes (9/9 at 00:29:08Z, 0/9 at 01:43:42Z on 2026-12-15); W60 froze inside the survival window for 4 rows; W56b froze outside it for all 25. The snapshot, not the wave, decides what is measurable.

4. **The censor ledger from W56b re-reads cleanly: 2 of its 8 known-ref rows cleared here, 6 are still in flight.** git8's wave-56b row (`t_261215022751cfc6cb`, censored at the W56b freeze) landed 2026-12-15T02:59:52Z at 32.02 min board age; git2's (`t_26121502282182e377`) landed 02:59:27Z at 31.10 min. The other six W56b-era refs (branch subjects naming git1, git4, git5, git6, git7, git9 wave-56 studies) still point at unlanded branch commits dated 02:51:34Z-02:55:55Z — their filed->land legs are censored at >= 41.2 min at this freeze. Censored legs stay in the ledger until a later wave clears them; neither freeze's "0 landed" was a final answer.

5. **Recovery stamping is fast and priced only as a filing lag.** git8's refill filed 295 s after hub-end (bracket [295, 354] s; 501 s on the git clock), and the 4 known refill refs filed at hub-end lags 291-297 s (median 294 s) — below both carried bands ([470, 592] s, [546, 592] s), recorded not band-extending. 21/25 refill filings are absent from this clone and 25/25 land legs are censored at freeze, so no cohort recovery time exists for wave-60 yet; quoting 294 s as "recovery" would repeat the subset-to-band error the series forbids. The filing lag also shortened sharply vs W56b (567 s -> 295 s hub-end, -272 s).

6. **The three clocks compress differently.** Git train 57 s vs hub window 59 s (103.5%); commit->hub any-pairing [147, 263] s (order-preserved hub-start endpoints 204 s first / 147 s last); board ages median 30.90 min (n=25, range 19.28-32.02) on the 02:27/02:28 + 02:37 + 02:39 filing batches — roughly half W56b's 62.70 min median purely because this train's rows were filed ~20-32 min before landing. Reading the 59 s hub window as the land cost would hide ~31 min of board age and ~295 s of refill stamp lag.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Count landings, not commits, and capture the branch commit's subject, patch-id and blob at the landing freeze — automatically, inside the landing window, not by a sibling study hours later. Report per wave: rows/seats/doubles evidenced, HEAD-land count per row, carry pairs (or NIC with ref state), salvage split (or NIC), and each refill leg with denominator and anchor.** | W60: 25/25/25 sets, 0 same-pass doubles, HEAD naming = 1 for 25/25; carries 4/4 reachable at 553 s post-train (patch+blob identical, lags 495-796 s) vs W56b 0/25 reachable at 1439 s post-train and W49b 9/9 -> 0/9 across its two freezes (2026-12-15). Whether a wave's carries are measurable at all is decided by snapshot timing, so the snapshot must be taken by the lander at landing, every wave. |
| 2 | **Reconcile the git train against the hub cohort and the zero-open slice by name every wave — including waves where they look equal.** | W60: train = cohort = slice = 25 seat-for-seat (no exclusions); W56b needed two named exclusions (25≠23≠22) and its medians moved only because of them (62.90/62.70/62.68 min). Equality must be checked row by row (§2), never assumed from counts. |
| 3 | **Treat unreachable branch refs and list membership as NIC/list facts — never as zero carries, zero salvage, a cohort carry rate, or a double landing.** | W60: carries 4/4 reachable, 21/25 NIC; salvage 0/4 reachable, 21 NIC; `--all` naming = 2 on the 4 carry rows is branch+land, not doubles; probe doubles list intersects cohort in git10 only, and git10 is a measured carry. |
| 4 | **Price each recovery leg on its own denominator and anchor; brackets stay brackets, subset medians stay subsets, censored legs stay in the ledger until a later wave clears them.** | git8 W60: hub-end point 295 s, window bracket [295, 354] s, git-clock 501 s (vs W56b 567 s / 786 s). Batch refs n=4/25 median 294 s (291-297 s), 3 seats NIC; land legs 0/25 priced. Cleared censors: git8 32.02 min + git2 31.10 min board ages; still censored: 6 wave-56 refs at >= 41.2 min. Bands [470, 592] s / [546, 592] s untouched. |
| 5 | **Keep git-train, hub-window and board-age clocks separate; quote every leg with its anchor.** | Git span 57 s (103.5% of itself vs hub 59 s); commit->hub [147, 263] s any-pairing; board-age median 30.90 min (n=25) — half of W56b's on filing cadence alone; refill stamp lag 291-297 s absorbs the wait the windows hide. |
| 6 (REJECTED) | **Call wave-60 a double landing because git10 sits on the probe doubles list, or a 4/25-carry wave because 4 branch commits survive, or a clean 25-single wave because 21 refs are gone, or set a new 291 s band floor from the refill batch.** | git10 is a measured carry (patch `3f77cfcf`, blob `f7fb353f` identical) — one landing; 4/25 reachable is a snapshot-survival subset, not a rate (W49b: same reading would have erased 9 measured carries); 21 NIC rows are unmeasured, not proven singles; the 294 s median covers 4/25 filings with all land legs censored. |

Winner: rule 1. It costs one six-field line per wave plus a patch-id/blob/subject snapshot per row taken by the lander inside the landing window; it keeps a carry from being counted as a double (git10 at this freeze), a single (W56b's 21 NIC rows read naively), or unanswerable forever (W56b's missing snapshot). Rules 2-5 supply the reconciliation, the NIC discipline, the denominator discipline and the three-clock separation; rule 6 is the disqualified reading in all four directions.

Measurable check for the winner (DONE WHEN for its follow-up): at the next allocated wave, the retro output prints per row the branch commit and land commit with patch-id, blob and subject captured at the landing freeze (or NIC with the ref state), the HEAD-land count, the train/cohort/slice reconciliation by named seat, the salvage count (or NIC), and each refill leg with denominator and anchor; a double flag appears only for two HEAD land commits on one row or two rows of one seat in the pass. Recomputing this file's claims at freeze `4379a4c` (2026-12-15T03:09:05Z) must reproduce train 25 / cohort 25 / slice 25, HEAD naming = 1 for 25/25, `--all` naming = 2 for exactly git3/git2/git10/git8, board-age median 30.90 min (n=25), commit->hub bracket [147, 263] s, the 4 carry patch-ids/blobs in §3, git8 refill 295 s hub-end / 501 s git-clock, and `git fsck --unreachable` empty — all as stated above.

## Limits / unscanned scope

- **One wave, three sets that coincide (25/25/25).** Every rate is a point or a labelled subset; nothing is headline-grade. The strength is the direction (zero duplicate landings, named reconciliation, 4/4 reachable carries), not a precise cohort carry rate — which remains NIC.
- **Carry, salvage and FIX are NIC for 21/25 wave-60 rows.** Only 4 branch commits are reachable at the 03:09:05Z freeze; the snapshot race (W49b expiry, W56b total loss) means a later freeze may lose even these 4, and the other 21 rows' branch commits may never have existed (direct land) or may have expired unrecorded — unscanned here; the lander machine's refs are not in this clone. Hub FIX notes are NIC either way (`burst/supervisor.py:102-106` drops event `at`), so in-clone rounds are lower bounds.
- **Hub instants are NIC.** Per-row hub READY/FIX/claimed/LANDED seconds are not in this clone; the hub window 03:02:19-03:03:18Z is brief-relayed (tier B) and per-row order inside its 59 s is not reconstructible. Order-preserved commit->hub endpoints (204 s / 147 s on the hub-start anchor) assume hub order = commit order, which is NIC.
- **Waves 58/59 are not reconstructible in this clone.** Between the 02:29:14-02:31:25Z train (wave-57 per sibling studies) and this 02:58:55Z train, HEAD shows only a Feed commit (02:39:30Z) and a single git24 land (02:43:45Z). "Wave-60" is the brief-assigned hub-wave label; the engine wave id is NIC, and any wave-58/59 hub landings without a coherent git train are unscanned scope, as are the sibling-owned wave-57 reads.
- **Recovery denominators are small and partly unattributed.** Hub-end->filed is priced for git8 (295 s, n=1 seat-attributed) and as a batch for 4 known refill refs (291-297 s, median 294 s; 3 seats NIC — never assigned by order). 21/25 refill filings are absent from this clone at freeze and 25/25 filed->land legs are censored, so no cohort recovery median exists for wave-60. The 6 still-in-flight wave-56 refs are attributed by their branch subjects (tier M text), not by ref-name order.
- **Bands are not extended.** 295 s (n=1), 294 s (n=4 subset) and 550 s (n=4 branch->land subset) are recorded only; the [470, 592] s series and [546, 592] s doubles floor are untouched, and no band value is applied to a censored seat without a resolving instant. The 2026-12-15 filing acceleration (567 s -> 295 s for git8) is a recorded point, not a new floor.
- **Doubles/blocked/zero-open lists are tier B at probe.** Semantics of "doubles" are undefined in-clone; the blocked14 list intersects the cohort (and slice) in 7 seats (git2,10,13,14,16,19,42), a list tension this study quotes without analysing per-seat blocked outcomes (owned by the sibling git2/git10/git13/git14/git16/git19/git42 facets). Claimed16/todo9 are probe counts, not wave-60 denominators.
- **Git-clock vs board-clock.** Board ages use tier-D filing decodes against tier-M land commits; hub-anchored legs use the tier-B window as a labelled anchor/bracket. No clock is pooled across tiers, and the W60-vs-W56b commit->hub comparison is kept per-anchor for the same reason.
- **Scope artifact.** `opencode.json` carries a pre-existing unstaged harness edit in this worktree; it is not row work, is left untouched and is never staged or committed by this row.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill25 cycle481, allocation git8 double-landing-wave60-rework): 25 rows landed git at hub 2026-12-15T03:02:19-03:03:18Z (seats git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50; proofs PASS); probe claimed16/todo9/blocked15; doubles git1,9,10,21,24,27,34,40; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; zero-open git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50; scoped landed >=2034 (25 new since 2026-12-15T02:57:46Z) | 2026-12-15 | tool (row brief) | Hub LANDED window, cohort/zero-open/doubles/blocked lists, proofs, slice |
| S2 | `git log HEAD` recomputed this run at freeze HEAD `4379a4c` (committer 2026-12-14T22:09:05-05:00 = 2026-12-15T03:09:05Z): 25-commit train 02:58:55-02:59:52Z (`3af8cc115`, `85feb51a9`, `2577c955b`, `3d432af80`, `ad1f013a2`, `bb0586eb6`, `f303fb7a5`, `1e2e75837`, `fbcbc5732`, `af0de0c85`, `f47c565f9`, `d0254eb39`, `d4af0fe66`, `de27ec48e`, `4ebe25294`, `4dfb0bc69`, `2345feb4e`, `70a259c34`, `4fe83943d`, `c667011b2`, `f04434500`, `6b6ad5161`, `535ed6bea`, `4bbb66fd9`, `0e65fc7b4`), 23x1-file + 2x2-file; HEAD naming = 1 for all 25 row ids, `--all` naming = 2 for git3/git2/git10/git8; prior commit 02:43:45Z (910 s gap), next commit is the freeze itself (553 s gap) | 2026-12-15 | tool (git measurement) | Train reconciliation, land counts, board ages, cadence |
| S3 | `git patch-id --stable` + tree blobs recomputed this run 2026-12-15 for the 4 reachable branch/land pairs (branch parents all `59f18ce`): git3 patch `627a2069` blob `17e1a508`; git2 patch `2760c1c2` blob `4dc16bde`; git10 patch `3f77cfcf` blob `f7fb353f`; git8 patch `bcd9bc68` blob `d9517101` — branch and land identical in all 4; branch->land lags 796/601/495/499 s | 2026-12-15 | tool (git measurement) | Carry subset, branch->land lags |
| S4 | `git for-each-ref refs/heads/burst/` / `git fsck --unreachable` re-run this run 2026-12-15: 14 burst refs — 4 wave-60 carry refs (§3), 6 still-in-flight wave-56 refs filed 02:27:43-02:27:53Z (branch commits 02:51:34-02:55:55Z, subjects naming git1,4,5,6,7,9), 4 wave-60 refill refs filed 03:08:09-03:08:15Z pointing at `4379a4c`; unreachable empty | 2026-12-15 | tool (git measurement) | Carry NIC extent, refill-batch filings, censor ledger |
| S5 | `studies/git8-double-landing-wave56b-rework-1214.md` (2026-12-15): W56b 25 train / 23 cohort / 22 slice at freeze `59f18ce` 02:39:30Z; carries NIC (0/25 reachable); git8 refill 567 s hub-end / 786 s git-clock; 8 known refill refs (02:27:43-02:28:21Z) with 24/24 land legs censored; W37-W49b series table | 2026-12-15 | method | Direct predecessor, censor ledger baseline, series |
| S6 | `studies/git8-double-landing-wave49b-rework-1214.md` (2026-12-15): 9/9 carries patch-id+blob identical at 00:29:08Z freeze, 0/9 reachable at 01:43:42Z; git8 hub-end leg 333 s / git-clock 512 s; carry-vs-double DECIDED definition | 2026-12-15 | method | Carry-expiry precedent, double definition |
| S7 | `studies/git8-double-landing-wave47-rework-1214.md` (2026-12-15): W47 5/5 seats, 4/4 carries, 2/5 salvage (`b84c607` +909 s, `9ff1236` +989 s), refill bracket [366, 425] s | 2026-12-15 | method | Salvage precedent, form |
| S8 | `studies/git8-double-landing-wave43b-rework-1214.md` (2026-12-14): pending-evidence form (tier-B pass, NIC cells never zeroed); git8 refill bracket [340, 372] s; all-measured series [470, 592] s (n=5) | 2026-12-14 | method | NIC discipline, band anchor, git8 successive leg |
| S9 | `studies/git8-double-landing-wave37-rework-1214.md` (2026-12-14): W37 3 rows/3 seats, 0/3 FIX, 3/3 patch-id carries, 478 s refill-filed; doubles floor 546 s (band [546, 592] s, n=3) | 2026-12-14 | method | Carry comparator, doubles floor |
| S10 | `studies/git8-double-landing-wave39-rework-1214.md` (2026-12-14): W39 4 rows/4 seats, 0/4 FIX, 4/4 carries, git36 rescue (`406cd6f`), 470 s refill-filed | 2026-12-14 | method | Rescue precedent, series floor |
| S11 | `studies/same-seat-double-landing-1210.md` (2026-12-10): same-seat-double queue law and carry-vs-double boundary; row-id decode method `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10) | 2026-12-10 | method | Double definition, filing instants |
| S12 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), re-read 2026-12-15: per-row hub READY/FIX/claimed/LANDED seconds absent from this clone | 2026-12-15 | tool | NIC proof for hub instants; FIX lower bound |
| S13 | Refill/ref decodes this run (tier D + tier M refs): this row `t_26121503081302cf74` = 2026-12-15T03:08:13Z (hub-end lag 295 s, bracket [295, 354] s, git-clock lag 501 s from `0e65fc7b4` 02:59:52Z); three further refs filed 03:08:09/03:08:11/03:08:15Z (hub-end lags 291/293/297 s); HEAD naming this row = 0 at freeze | 2026-12-15 | tool (row-id decode + refs) | Recovery legs, denominators |

Dated tally: S1-S13 = 13 dated sources, 2026-12-10 to 2026-12-15, inside the 60-day tool threshold at reference date 2026-12-15.

## CHECK

Brief CHECK: `test -f studies/git8-double-landing-wave60-rework-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-double-landing-wave60-rework-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git8-double-landing-wave60-rework-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git8-double-landing-wave60-rework-1214.md`; the harness `opencode.json` edit is pre-existing, left untouched and never staged.

CHECK output (filled from this run, checker sub-agent):

- `test -f studies/git8-double-landing-wave60-rework-1214.md` → OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-double-landing-wave60-rework-1214.md` → `52` (>= 5 required; checker run, before this block's own fill).
- `python3 tools/study_freshness_check.py studies/git8-double-landing-wave60-rework-1214.md --today 2026-12-15` → exit 0: `dated=32 oldest=2026-12-10 reference=2026-12-15`, no STALE line.
- `python3 -m pytest -q` → `5727 passed, 4 skipped, 409 xfailed in 109.57s`, exit 0 (checker run, this row adds no code).
- `git status --porcelain` → ` M opencode.json` (pre-existing harness edit, never staged) plus `?? studies/git8-double-landing-wave60-rework-1214.md` only.

## FILES

studies/git8-double-landing-wave60-rework-1214.md (new, this file only)
