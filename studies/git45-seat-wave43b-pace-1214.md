# SL-GOAL study: git45 seat wave-43b pace - one 62-second sweep of 15 seats, git45's return gap decomposes exactly (803 s refill + 9196 s row = 9999 s), and the pulse, not the seat, sets the pace

Study date: 2026-12-14
Seat: git45 · Row: `t_26121422540849c5fb` · Slug: `git45-seat-wave43b-pace-1214` · This row: `t_26121422540849c5fb` (SL-GOAL fill15 cycle458; allocation git45 seat-wave43b-pace) · Filed (tier D row-id decode): 2026-12-14T22:54:08Z

Scope: the seats' measured landing pace in the wave-43 cohort on its second-cohort (b) read - the hub landing window 2026-12-14T22:47:40-48:12Z (this row's brief, tier B; proofs PASS) whose commits ran 22:44:21-22:45:23Z (tier M): 15 seats git1, git3, git4, git8, git10, git11, git18, git20, git21, git26, git30, git35, git39, git45, git48, one commit each, all zero-open at the probe. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git45-seat-wave43b-pace-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git45-seat-wave43b-pace-1214.md` absent; `git log --all --oneline -- studies/git45-seat-wave43b-pace-1214.md` = 0 lines. The pre-existing harness `opencode.json` modification (present before this row's first edit) is outside this brief, is restored before commit, and is never staged.

DECIDED (H05): "second cohort" (wave43b) is this seat's second allocation read of the same 15-row wave-43 event, not a time-sorted subset of the 62 s batch - the same definition `studies/git8-double-landing-wave43b-rework-1214.md:28` (2026-12-14) states for its wave43b allocation ("wave43b = git8's wave-43 rework allocation; the engine wave id is NIC") and the wave-46b precedent (`studies/git31-verdict-cluster-timing-wave46b-1214.md:23,31`, 2026-12-14, the second study of the same 11-row event). The batch is therefore never split into a- and b-subsets by commit order; git3's first-cohort pace read (`studies/git3-seat-wave43-pace-1214.md`, absent in this clone, measured 2026-12-14) is cited gap-only, not duplicated.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One dated-source study answering, for the wave-43 cohort on its second-cohort read (hub window 2026-12-14T22:47:40-48:12Z): (a) what was each seat's wave-43 pace - row clock (filed->commit), return gap (seat's previous landing->this landing, decomposed into refill lag + row clock), and wave clock (the 62 s sweep and the evening pulse it opened on); (b) where does git45's own leg sit - against the cohort, against its wave-34 leg (600.27 min row / 614.35 min return, `studies/git45-seat-wave34-pace-1214.md`, 2026-12-14), and against its refill leg as this row (filed 22:54:08Z); (c) which single ranked rule decides whether a long-held seat row is routed out or kept in-seat, with deciding numbers. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

- **BEST:** Extend, do not rebuild. The three-clock discipline (row / seat-return / wave), the tier labels and the tight-band pulse budget come from this seat's own `studies/git45-seat-wave34-pace-1214.md` (2026-12-14: wave-34 = one 4 s sweep, row clocks 97.12-600.27 min, tight band 14.17-15.57 min median 14.783, refill lead median 5.33 min n=21) and the 2x-median-gap stall trigger it prices from `studies/git41-seat-wave7-pace-1214.md` (2026-12-14). The wave-43 cohort's dated shape (62 s span, filed->commit median 173.15 min, commit->hub bracket [137, 231] s) is measured in `studies/git18-seat-claim-age-distribution-wave43-1214.md` (2026-12-14) and re-measured here for the pace facet; the refill-filed legs (335-346 s, n=6 attributed) come from `studies/git20-pulse-release-outcomes-wave43-1214.md` (2026-12-14) and are extended here to n=8 attributed by adding git18's and this row's decodes. Gap this file fills: (1) no prior file prices wave-43 as per-seat pace - return gaps decomposed per seat, git45's included exactly; (2) the evening pulse context (wave-43 opened 15.72 min after the 22:28:38Z batch, inside the day's tight band, as the largest evening batch by 3x); (3) git45's refill leg measured on its own row (356 s from hub window end, the slowest of the 8 attributed, inside a 21 s spread).

- **DATA:** Measured 2026-12-14 in this worktree at HEAD `9f8ddf0` (committer 2026-12-14T19:29:08-05:00 = 2026-12-15T00:29:08Z) over `git log --all` (3068 commits reachable; committer dates converted to UTC, tier M), stdlib `datetime`/`statistics`. Wave-43 batch: 15 seat-attributed commits at 22:44:21-22:45:23Z, one per brief-named seat. Era cohorts deduped by (seat, row id) keeping the first committer time: git45 n=36 landings Dec 6-14. Day frame: 68 seat-attributed batches, 404 commits, 67 inter-batch gaps on 2026-12-14. Row clocks and return gaps from row-id prefix decode (tier D) and the previous seat-attributed commit (tier M). Tier B (this row's brief, 2026-12-14): hub window 22:47:40-48:12Z, proofs PASS, zero-open the 15 seats, probe claimed13/todo22/blocked15, scoped landed >=1863 (15 new since 22:41:48Z). Claim/SEEN/READY/hub-LANDED per-row instants are NIC in this clone (`burst/supervisor.py:102-106` `notes_of` drops event `at`, re-read 2026-12-14), so filed->commit is an upper bound on seat work.

- **PLAN:** (1) stand-down/collision check above; (2) freeze the wave-43 cohort from the brief and confirm it is one 62 s commit batch matching the seat list exactly; (3) build the per-seat filed/row-clock/previous-landing/return table and decompose each return gap; (4) price git45's leg against the cohort and its own wave-34/era legs; (5) measure the evening pulse (21:13-22:58Z batches) and the day frame, and wave-43's place in it; (6) extend the attributed refill legs to n=8 with this row; (7) derive the ranked recipe with deciding numbers; (8) state limits/unscanned scope; (9) checker sub-agent runs the brief CHECK, the freshness tool, and the full suite; (10) commit only this file by explicit path (harness `opencode.json` restored, never staged).

- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file (plus restored harness edit); full suite green; freshness exit 0.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-14). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

At the wave-43 hub window (2026-12-14T22:47:40-48:12Z, brief tier B, proofs PASS) 15 seats emptied at once - git1, git3, git4, git8, git10, git11, git18, git20, git21, git26, git30, git35, git39, git45, git48 - and this row (git45, filed 22:54:08Z) is one of the cycle458 refills that followed. On the second-cohort read: **what was each seat's wave-43 pace on the three clocks (row, return, wave), is wave-43 one sweep or fifteen independent seat paces, where does git45's leg sit, and which single ranked rule decides whether a long-held seat row is routed out or kept in-seat?**

Pace is defined on three clocks, never pooled: (a) **row clock** - filed->commit; (b) **seat clock** - the same seat's previous landing->this landing (return gap), decomposed as refill lag (previous landing->this row filed) + row clock; (c) **wave clock** - the commit batch and the inter-batch pulse it joins. Claim->commit is not reported as a point because claim instants are NIC in this clone (`burst/supervisor.py:102-106`, re-read 2026-12-14); filed->commit is an upper bound on it.

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub-relayed, tier D = row-id decode, tier NIC = not in clone):

- **W43 cohort (primary, n=15):** exactly the brief's zero-open seat list. One commit per seat, 22:44:21-22:45:23Z (tier M, `git log --all`, measured this run at HEAD `9f8ddf0`): git39 `8f7f06e2`, git21 `ad222cf9`, git26 `524167ea`, git3 `b9fe5c2b`, git20 `ab0dc2b5`, git48 `131afe7b`, git4 `161c5b3e`, git10 `558cca0a`, git35 `1d51510f`, git8 `e50e8df3`, git18 `12915afd`, git11 `09f624b0`, git45 `c50419eb`, git30 `0dd9690a`, git1 `890262a3`. Seats match the brief list exactly, 15 distinct, no seat twice. Boundary context excluded: git6 `c414f469` 22:43:16Z (65 s before the batch, seat not zero-open) and git33 `e60fbf87` 22:48:47Z (after the hub window) - same treatment as `studies/git18-seat-claim-age-distribution-wave43-1214.md:29` (2026-12-14). Early sibling freezes (git1/git4/git20, 2026-12-14) reported the cohort NIC after searching for `t_261214224*` row ids (rows *filed* 22:4xZ, i.e. the refills); that scoping is superseded by this seat-matched measurement, cited gap-only in Sources.
- **Second-cohort (b) read:** the whole 15-row event read again under the git45 pace allocation (DECIDED above). No time sub-cohort is carved out of the 62 s batch.
- **Filed (tier D):** first 12 digits of the row id as YYMMDDHHMMSS, the decode discipline of `studies/git32-pulse-claim-lag-1214.md` (2026-12-14). Cohort filings span 18:11:38Z (git18 `t_2612141811385daa06`) to 21:51:43Z (git8 `t_261214215143ad1644`).
- **Previous landing (tier M):** the latest earlier commit attributed to that seat ("burst agent gitNN") before its wave-43 commit, from deduped (seat, row id) cohorts keeping the first committer time. Return gap = wave-43 commit - previous landing; refill lag = this row's filed - previous landing; row clock = commit - filed. The three sum exactly by construction and are checked per seat in Results (git45 shown; cohort refill lags are in the per-seat table's source run).
- **Day/evening frame (tier M):** every deduped seat-attributed commit on 2026-12-14, batched on a >5 min internal-gap split: 68 batches, 404 commits, 67 gaps; evening subset 21:13-22:58Z tabulated. Non-seat commits (Feed, carrier, carried subjects without a seat attribution) are excluded from the frame.
- **Refill legs (tiers D/M/B):** hub window end 22:48:12Z (tier B) -> refill row filed (tier D) for the 8 seats whose cycle458 refill row id is attributable in-clone: git1 335 s, git4 338 s, git8 340 s, git10 341 s, git11 343 s, git18 344 s, git20 346 s (all `studies/git20-pulse-release-outcomes-wave43-1214.md:84-93` and `studies/git18-seat-claim-age-distribution-wave43-1214.md:158` (2026-12-14)), plus this row git45 356 s (22:54:08Z, tier D this run). The other 7 seats' refill legs are NIC here (git3, git21, git26, git30, git35, git39, git48) - denominators always printed.
- **Time fields:** `filed_at` = row-id decode (tier D); `commit_at` = committer date UTC (tier M); hub LANDED window = brief-stated 22:47:40-48:12Z (tier B). The clone leg is filed->commit; the hub leg is commit->LANDED, bracketed [137, 231] s. These clocks are bounded against each other, never pooled.
- **Bands (named before computing):**
  - **Commit batch:** a gap >5 min inside the sequence splits batches.
  - **Inter-batch gap:** tight 14-16 min; drought >30 min.
  - **Row clock:** <60 min, 60-120 min, 120-180 min, >180 min.
  - **Return gap:** <120 min, 120-210 min, >210 min.
- **Medians** are ordinary medians of the stated n; ranges are min-max; ratios are spread quotients, computed explicitly. n < 5 is a point, never a headline.

## Results

### Per-seat wave-43 pace (n=15, UTC 2026-12-14, ordered by commit time)

| Seat | Commit (M) | Sha | Row id (D) | Filed (D) | Row clock (min) | Previous landing (M) | Return gap (min) |
|---|---|---|---|---|---:|---|---:|
| git39 | 22:44:21 | `8f7f06e2` | `t_2612141843406e6f24` | 18:43:40 | **240.68** | 18:29:27 `3e755ced` | **254.90** |
| git21 | 22:44:29 | `ad222cf9` | `t_261214183944801bf3` | 18:39:44 | **244.75** | 18:28:43 `9d636387` | **255.77** |
| git26 | 22:44:32 | `524167ea` | `t_26121420513581de6c` | 20:51:35 | **112.95** | 20:43:37 `42d770e4` | **120.92** |
| git3 | 22:44:34 | `b9fe5c2b` | `t_261214212142decc8b` | 21:21:42 | **82.87** | 21:13:37 `03df3526` | **90.95** |
| git20 | 22:44:37 | `ab0dc2b5` | `t_261214195128f5faaf` | 19:51:28 | **173.15** | 19:43:39 `a7ef140e` | **180.97** |
| git48 | 22:44:39 | `131afe7b` | `t_261214184344301343` | 18:43:44 | **240.92** | 18:29:13 `6c2254c1` | **255.43** |
| git4 | 22:44:44 | `161c5b3e` | `t_261214212144565908` | 21:21:44 | **83.00** | 21:13:43 `2dfc7c6c` | **91.02** |
| git10 | 22:44:46 | `558cca0a` | `t_2612142121456922b4` | 21:21:45 | **83.02** | 21:13:49 `2d362069` | **90.95** |
| git35 | 22:44:52 | `1d51510f` | `t_261214184337a81b1c` | 18:43:37 | **241.25** | 18:28:59 `beb2b859` | **255.88** |
| git8 | 22:44:57 | `e50e8df3` | `t_261214215143ad1644` | 21:51:43 | **53.23** | 21:43:53 `17cd0ffd` | **61.07** |
| git18 | 22:45:02 | `12915afd` | `t_2612141811385daa06` | 18:11:38 | **273.40** | 17:58:21 `f013951b` | **286.68** |
| git11 | 22:45:05 | `09f624b0` | `t_261214193331716cc6` | 19:33:31 | **191.57** | 19:14:26 `021b9617` | **210.65** |
| git45 | 22:45:10 | `c50419eb` | `t_2612142011549cf91a` | 20:11:54 | **153.27** | 19:58:31 `158c30f6` | **166.65** |
| git30 | 22:45:15 | `0dd9690a` | `t_26121419333756a073` | 19:33:37 | **191.63** | 19:14:14 `89d8dddb` | **211.02** |
| git1 | 22:45:23 | `890262a3` | `t_261214212139076ba1` | 21:21:39 | **83.73** | 21:13:46 `5a2961ec` | **91.62** |

### The single batch (n + medians)

| Batch | Commit window (UTC) | n | Span | Intra-gap median (max) | Row-clock median (range, min) | Return-gap median (range, min) |
|---|---|---:|---:|---|---|---|
| **W43** | 22:44:21-22:45:23 | **15** | **62 s** | **5 s (8 s)** | **173.15 (53.23-273.40)** | **180.97 (61.07-286.68)** |

Deciding shape: **all 15 landings fall inside one 62 s sweep** (intra-commit gaps 2-8 s, median 5 s). Row clocks span 53.23-273.40 min (5.14x) and return gaps 61.07-286.68 min (4.69x) across the 15 seats; per seat, the row clock is 52-273x and the return gap 59-278x the 62 s span. Bands: row clock <60 min 1/15 (git8), 60-120 min 5/15, 120-180 min 2/15, >180 min 7/15; return gap <120 min 6/15, 120-210 min 2/15 (git45 166.65, git20 180.97), >210 min 7/15. The batch collects; it does not sort by age or by seat speed - the oldest row (git18, filed 18:11:38Z) commits 41 s into the sweep and the youngest (git8, filed 21:51:43Z) 36 s into it.

### git45's own leg, decomposed exactly

| Leg | Instant / value (UTC 2026-12-14) | Tier |
|---|---|---|
| Previous git45 landing | 19:58:31Z `158c30f6` (wave-34 study row `t_26121409581504286a`) | M |
| This wave-43 row filed | 20:11:54Z (`t_2612142011549cf91a`, cycle442) | D |
| Refill lag (previous landing -> filed) | **803 s (13.38 min)** | D+M |
| Row clock (filed -> commit) | **9196 s (153.27 min)** | D+M |
| Wave-43 commit | 22:45:10Z `c50419eb` | M |
| **Return gap (previous landing -> commit)** | **9999 s (166.65 min) = 803 + 9196 exactly** | M |

No intervening git45 landing exists between 19:58:31Z and 22:45:10Z in `git log --all` (measured this run; the seat's deduped Dec 6-14 cohort is n=36 with this commit last). git45 sits 7th of 15 on both clocks (ascending): row clock 153.27 min vs cohort median 173.15; return 166.65 min vs cohort median 180.97 (git20). Against its own wave-34 leg (row 600.27 min, return 614.35 min, `studies/git45-seat-wave34-pace-1214.md:60`, 2026-12-14) the same seat's clocks shrank 3.92x / 3.69x - the seat did not change, the sweep it landed in did. Against its era (deduped n=36: inter-landing gap median 8121 s = 135.35 min all legs, 5512 s = 91.87 min active <6 h; career row-clock median 85.96 min): wave-43 return is 1.23x its all-leg median and row clock 1.78x its career median - ordinary legs, not tails. The wave-7 2x trigger (`studies/git41-seat-wave7-pace-1214.md`, 2026-12-14) priced on git45 is 270.70 min (all-leg) / 183.73 min (active): the 166.65 min return fires on neither - and at wave-34 the same trigger fired 372.95 min before an in-seat landing (false slow-call, priced there). The trigger's verdict on this seat flips with the leg, which is why the decomposition, not the trigger, decides (Ranked recipe rule 2).

### The evening pulse frame and wave-43's place (tier M)

| Landing batch | Window (UTC) | n | Span | Gap from previous batch (min) | Seats |
|---|---|---:|---:|---:|---|
| 21:13 | 21:13:37-21:13:49 | 5 | 12 s | - | git3, git2, git4, git1, git10 |
| 21:29 | 21:29:23 | 1 | 0 s | 15.57 | git41 |
| 21:43 | 21:43:50-21:43:58 | 4 | 8 s | 14.45 | git36, git8, git41, git31 |
| 21:58 | 21:58:41-21:58:48 | 3 | 7 s | 14.72 | git9, git38, git33 |
| 22:13 | 22:13:38-22:13:48 | 3 | 10 s | 14.83 | git32, git34, git6 |
| 22:28 | 22:28:35-22:28:38 | 2 | 3 s | 14.78 | git41, git46 |
| **22:44 (wave 43)** | **22:44:21-22:45:23** | **15** | **62 s** | **15.72** | **the 15 brief seats** |
| 22:58 | 22:58:34-22:58:55 | 9 | 21 s | 13.18 | git43, git42, git29, git50, git37, git36, git2, git38, git22 |

Day frame (tier M, 2026-12-14, measured this run): 68 batches, 404 seat commits, 67 inter-batch gaps, gap median 14.783 min, 44/67 (65.7%) inside the tight 14-16 min band, range 5.22-59.77 min. Wave-43 opened **on cadence** - a 15.72 min gap from the 22:28:38Z batch, inside the tight band - as the evening's largest batch by 3x (previous evening batches n=1-5, spans 0-12 s; wave-43 n=15, span 62 s). Day-wide it is one of only 5 batches with n>=15 (batch-size median 4, max 25 at 04:41:41Z and 04:56:47Z, tier M this run). The next batch opened 13.18 min later (22:58:34Z, n=9) - just under the tight band, the cadence resuming immediately after the drain. Comparators (tier M this run): the 21:13 batch (wave-38's evening sibling, n=5, 12 s) carried row-clock median 125.40 min (92.23-154.18) and return median 119.47 min; wave-34 (n=3, 4 s) carried row median 284.97 min (97.12-600.27) and return median 480.42 min (`studies/git45-seat-wave34-pace-1214.md:66`, 2026-12-14). Wave-43's medians sit between the two - the sweep size, not the seats, is what grew.

### Refill pace after the sweep (tiers B/D/M)

| Seat | Refill row | Filed (D) | Hub window end -> filed (s) |
|---|---|---|---:|
| git1 | `t_2612142253470c8729` | 22:53:47 | **335** |
| git4 | `t_26121422535083905d` | 22:53:50 | **338** |
| git8 | `t_26121422535231092f` | 22:53:52 | **340** |
| git10 | `t_261214225353c7e9f2` | 22:53:53 | **341** |
| git11 | `t_2612142253556454ad` | 22:53:55 | **343** |
| git18 | `t_2612142253567dea26` | 22:53:56 | **344** |
| git20 | `t_2612142253582cc638` | 22:53:58 | **346** |
| git45 (this row) | `t_26121422540849c5fb` | 22:54:08 | **356** |

Extended attributed set (n=8 of 15): window-end -> filed **335-356 s, median 342.0 s (5.70 min)**, spread 21 s (1.06x). This row extends the n=6 median 340.5 s of `studies/git20-pulse-release-outcomes-wave43-1214.md:93` (2026-12-14) by 1.5 s and is the slowest attributed refill by 10 s (git45 commit->filed = 538 s, the difference being the 182 s commit->window-end bracket inside [137, 231] s). Ordering is filing order, not seat merit: the attributed rows were filed 22:53:47-22:54:08Z in one fill (cycle458). The 7 unattributed seats (git3, git21, git26, git30, git35, git39, git48) are excluded from every refill median. Refill->land legs for the 5 landed sibling refills (3046-3901 s in two sweep clusters 835 s apart, `studies/git20-pulse-release-outcomes-wave43-1214.md:95`, 2026-12-14) are cited gap-only; this row's own land leg is censored by construction at this write.

### Hub window reconciliation (tier B vs tier M)

| Wave | Hub LANDED window | Commits | Bracket (s) |
|---|---|---|---:|
| wave 34 (19:58Z batch) | 20:00:28-20:00:37Z | 19:58:27-19:58:31Z | [117, 130] (`studies/git45-seat-wave34-pace-1214.md:119`, 2026-12-14) |
| **wave 43 (22:44Z batch)** | **22:47:40-22:48:12Z** | **22:44:21-22:45:23Z** | **[137, 231]** |

The bracket (window start minus last commit = 137 s; window end minus first commit = 231 s) sits inside the family range 126-212 s for waves 33/8/12 and wave-34's [117, 130] s neighbourhood (`studies/git18-seat-claim-age-distribution-wave43-1214.md:57`, 2026-12-14), so the brief's hub window and the measured commits are the same cohort; per-row hub lag is unscanned (L3). Note the hub span is 32 s (22:47:40->22:48:12), not the "40 s" some sibling studies copy - recomputed, not inherited.

## Findings

**F1. Wave-43b is one 62-second sweep of 15 seats, not fifteen seat paces - and not two cohorts.** All 15 commits fall in 22:44:21-22:45:23Z with intra-gaps 2-8 s (median 5 s). Row clocks span 5.14x and return gaps 4.69x across the seats; per seat both clocks run 52-278x the sweep span. Splitting the batch into a first-cohort and a second-cohort time subset would invent a boundary the commit clock does not contain: the (b) in wave43b is an allocation label (DECIDED; `studies/git8-double-landing-wave43b-rework-1214.md:28`, 2026-12-14), and the same shape - one sweep, wide clock spreads - is wave-34's (4 s, 6.18x/5.85x) and wave-20's (10 s, 5.24x/4.64x, `studies/git28-seat-wave20-pace-1214.md`, 2026-12-14).

**F2. The wave opened on the day's pulse; the sweep size, not the seats, is the anomaly.** The 15.72 min gap from the 22:28:38Z batch sits inside the day's tight 14-16 min band (44/67 day gaps on band, median 14.783 min), and the next batch followed 13.18 min later. But at n=15 (span 62 s) wave-43 is 3x the largest other evening batch (n=5, span 12 s at 21:13Z) and one of only 5 day batches with n>=15. A lead budgeting only the clock would call wave-43 normal; budgeting the batch size catches the drain: 8 filing clusters from 18:11:38Z to 21:51:43Z (`studies/git18-seat-claim-age-distribution-wave43-1214.md:61-72`, 2026-12-14) resolved at once.

**F3. git45's leg is ordinary on every clock, and its return gap decomposes exactly.** Row clock 153.27 min (7th of 15 ascending; cohort median 173.15), return 166.65 min (7th of 15; cohort median 180.97), and return = refill lag 803 s + row clock 9196 s = 9999 s with 0 s residual. The seat's previous landing is its wave-34 commit (`158c30f6` 19:58:31Z); no intervening git45 landing exists. The same seat's wave-34 legs were 600.27 / 614.35 min - 3.92x / 3.69x larger - so the leg length is a property of the sweep the row landed in, not of the seat. Career medians (row 85.96 min n=36; return 135.35 min all-leg) put both wave-43 legs inside 1.23-1.78x: no tail, no stall.

**F4. The 2x-median-gap trigger does not decide this seat - in either direction.** Priced on git45's era it is 270.70 min (all-leg median 135.35) or 183.73 min (active median 91.87): the wave-43 return (166.65 min) fires on neither, so no route-out would have issued - correctly. But at wave-34 the same trigger fired 372.95 min before git45's in-seat landing on a 614.35 min return (`studies/git45-seat-wave34-pace-1214.md:131,146`, 2026-12-14). A trigger that is silent here and false there is not a routing rule; the deciding test is the decomposition plus the cohort/day frame (rule 2), which prices wave-34's leg as the day's normal tail (37/340 rows >600 min that day) and wave-43's as mid-cohort.

**F5. The refill clock is one fill, ~5.7 min, and this row is its slowest attributed leg by 10 s - filing order, not seat pace.** Window-end -> refill-filed spans 335-356 s across the 8 attributed seats (median 342.0 s, spread 21 s): git45's 356 s (filed 22:54:08Z) is last because its row was filed last in the cycle458 batch, 10 s after git20's 22:53:58Z. Read as seat speed it would misrank git45 as slowest to refill; read as fill order it is exactly what one batch filing 15 rows in 21 s looks like. The 7 unattributed refill legs (git3, git21, git26, git30, git35, git39, git48) stay NIC - the median is n=8 of 15, never a cohort median.

**F6. A seat inside the sweep is not an empty seat, and a landed seat is not a recovered one.** All 15 seats read zero-open at the probe (tier B), but git1, git10 and git21 were also on the probe's blocked list (`studies/git20-pulse-release-outcomes-wave43-1214.md:57-58,78`, 2026-12-14) - landed in the sweep, never cleared. Pace accounting that scores the sweep as 15 recoveries overcounts by 15/12 = 1.25x at tier B. git45 itself is clean on this reading (landed, zero-open, not blocked) and its refill is this row.

## Ranked recipe (winner first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Budget a seat's wave-class landing from the day's pulse and the batch size, never from the seat's own clocks: an on-cadence opening (gap 14-16 min) with a batch >=3x the evening norm is a drain - expect wide row/return spreads inside a seconds-wide sweep, and refill emptied seats from the next fill (~5.7 min), not by routing.** | Day frame n=67 gaps: median 14.783 min, 44/67 (65.7%) in 14-16 min; wave-43 opened at 15.72 min, n=15 in 62 s vs evening norm n=1-5 in 0-12 s; spreads 5.14x row / 4.69x return inside the sweep; refill median 342.0 s (n=8 attributed, range 335-356 s). |
| 2 | **Price a long return gap by its decomposition (refill lag + row clock) against the cohort and the seat's own era before any route-out: route only when BOTH legs are outliers (return > cohort p75-ish >210 min here AND >2x the seat's era median), never on the 2x trigger alone.** | git45 wave-43: return 166.65 min = 803 s + 9196 s exact, 1.23x era all-leg median (135.35 min), below both 2x triggers (270.70 / 183.73 min), 7th of 15 in cohort. Cohort >210 min return band holds 7/15 - the drain's carried tail, all landed in-seat. |
| 3 | **Quote refill legs with their attributed denominator and as fill order, never as seat-speed ranks; budget 335-356 s from hub window end for an attributed seat.** | n=8 attributed of 15, median 342.0 s, range 335-356 s (1.06x); git45 slowest by 10 s on filing order alone (filed 22:54:08Z, last in the batch); commit->filed 538 s includes the [137, 231] s hub bracket - price from window end, not commit. |
| 4 (REJECTED) | **Split wave43b into a time sub-cohort of the 62 s batch, or read (b) as a distinct later wave.** | The batch is one 62 s sweep with intra-gaps 2-8 s and no internal >5 min split; (b) is the allocation label (`studies/git8-double-landing-wave43b-rework-1214.md:28`, 2026-12-14). Any a/b time split is invented on a clock that contains no boundary. |
| 5 (REJECTED) | **Route out (or call dead) a seat on the 2x-median-gap trigger or on its raw return gap alone.** | git45 at wave-34: trigger fired 372.95 min before its in-seat landing (600.27 min row, the day's normal tail, 37/340 >600 min). git45 at wave-43: return 166.65 min fires on neither trigger variant. The trigger flips verdicts on the same seat 3.69x apart - a false slow-call machine (wave-34 study rules 4-5, repeated here at n=15). |

Winner: rule 1. It is the only rule the three clocks support at n=15: the same 62 s sweep holds 5.14x and 4.69x spreads, so neither the seat nor its row's filing cohort decides the landing - the pulse opens the batch (15.72 min, on band) and the batch size (15 vs evening norm <=5) marks it as a drain. Rule 2 turns a long return into an evidence test (decomposition + cohort + era) that correctly keeps git45 in-seat at wave-43 and would have kept it at wave-34. Rule 3 keeps the refill budget honest (342.0 s, n=8 of 15). Rules 4-5 are rejected on this cohort's own numbers, not on taste.

Measurable check for the winner (follow-up row): at the next wave opening on cadence (gap 14-16 min) with batch n>=10, if all rows land inside a <120 s sweep with row-clock spread >=4x and the attributed refill rows file within 335-380 s of the hub window end, rules 1-3 hold. Record any route-out issued inside an on-cadence gap on a row whose decomposed return is <2x its seat era median as a false slow-call against rule 5.

## Limits / unscanned scope

- **L1. Primary n=15, one wave, one day.** The sweep shape, medians and spreads describe this cohort; they are not fleet rates. The day frame (68 batches, 404 commits, 67 gaps) is one clone's 2026-12-14 measured at HEAD `9f8ddf0`; the 14-16 min tight band is that phase's reading (the day also holds gaps to 59.77 min), not a constant.
- **L2. Claim/SEEN/READY instants are NIC.** `burst/supervisor.py:102-106` drops note `at` (re-read 2026-12-14), so filed->commit is an upper bound on seat work; the true work leg is shorter by the unknown claim delay. The split of each row clock between work, queue wait and FIX rounds is unscanned, and the "aged cohort" reading is an upper bound from filing, not measured work.
- **L3. Hub window vs commit window.** The brief's 22:47:40-48:12Z is tier B (hub LANDED, 32 s span - not 40 s as some siblings copy); the measured commits are 22:44:21-22:45:23Z (tier M). The [137, 231] s bracket is cohort-level; per-row hub instants and order inside the window are NIC, and commit order is never quoted as hub order.
- **L4. Batch boundaries are commit-time clusters**, not hub states. The >5 min split groups the 68 day batches; boundary commits git6 `c414f469` 22:43:16Z and git33 `e60fbf87` 22:48:47Z are excluded by the brief's seat list (stated, effect visible in the git18 study: including git6 would make its n=16). Census difference stated, not resolved: the wave-34 study's frame (59 batches / 340 commits through ~22:15Z) extends to this run's 68 / 404 through the full day - same classification, later freeze.
- **L5. Era cohorts dedupe by (seat, row id)**, keeping the first committer time, so a carried row counts once; git45 n=36 is a deduped count from `git log --all`. Rows landed by a non-owner seat under a carrier commit would be missed by the subject pattern and are unscanned.
- **L6. Refill attribution is partial (n=8 of 15).** The 7 unattributed seats (git3, git21, git26, git30, git35, git39, git48) have no attributed refill row in this clone at this freeze; their legs are NIC and excluded from every refill median. This row's own refill->land leg is censored at this write (the study landing is the leg itself).
- **L7. Row types are commit-subject strings**, not hub states. All 15 wave-43 rows are SL-GOAL/SL-PLAN studies or plans, whose row clocks include study-writing time; the cohort medians are not evidence about non-study rows.
- **L8. Not duplicated.** Sibling allocations own their facets, cited gap-only: git3 seat-wave43-pace (first-cohort pace read, absent in this clone), git18 claim-age distribution (`studies/git18-seat-claim-age-distribution-wave43-1214.md`, 2026-12-14 - cohort shape, bands, filing clusters reused here, not re-derived), git11 claimed->land cycle time, git20 pulse-release outcomes (`studies/git20-pulse-release-outcomes-wave43-1214.md`, 2026-12-14 - refill legs and landed-but-blocked split reused), git8/git1 double-landing rework, git4/git48 FIX paths, git10 HELP escape, git21 blocked-seat recovery, git35/git39 verdict facets. Where sibling NIC scopings (git1/git4/git20 freezes, searching `t_261214224*`) are superseded by the seat-matched measurement at HEAD `9f8ddf0`, that is stated with the search pattern named (Method), not silently overwritten.
- **L9. Wave-44 and the git45 post-wave-43 landing are unscanned.** The inter-wave cadence across wave-44 is not priced here (wave-45's hub start 23:17:13Z is cited in `studies/git15-seat-claim-age-distribution-wave45-1214.md:62-64`, 2026-12-14, gap-only). Whether git45's seat landed again after this row is censored by this file's own commit.
- **L10. No code changed.** This row adds one study file only; the `notes_of` `at`-dropping debt and any route-out automation are out of scope. Fleet repo only; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (row `t_26121422540849c5fb`, SL-GOAL fill15 cycle458): hub window 2026-12-14T22:47:40-48:12Z, 15 seats git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48, proofs PASS, zero-open those seats, probe claimed13/todo22/blocked15, doubles git2,9,10,13,14,16,19,24,27,34,40,42, scoped landed >=1863 (15 new since 22:41:48Z), allocation git45 seat-wave43b-pace | 2026-12-14 | tool (row brief, hub-relayed) | cohort, hub window, proof context, (b) definition in brief |
| S2 | `git log --all` measured this run at HEAD `9f8ddf0` (committer 2026-12-15T00:29:08Z): the 15 wave-43 commits and shas (22:44:21-22:45:23Z); each seat's previous landing; git45's deduped era (n=36, no intervening landing 19:58:31-22:45:10Z); the day frame (68 batches / 404 commits / 67 gaps, median 14.783 min, 44/67 in 14-16 min); the evening batches 21:13-22:58Z; batch sizes (median 4, max 25, 5 batches n>=15); wave-38-evening and wave-34 comparator legs recomputed | 2026-12-14 | tool (git measurement) | all tier-M times, batches, return gaps, pulse series, decompositions |
| S3 | Row-id decodes (tier D) this run: cohort filed 18:11:38Z (git18) through 21:51:43Z (git8); this row `t_26121422540849c5fb` filed 22:54:08Z; attributed cycle458 refills filed 22:53:47-22:54:08Z (lags 335-356 s from hub window end) | 2026-12-14 | tool (tier D) | filed instants, row clocks, refill lags |
| S4 | Medians/brackets recomputed this run (stdlib `datetime`/`statistics`): row median 173.15 min (53.23-273.40, 5.14x), return median 180.97 min (61.07-286.68, 4.69x), intra-gap median 5 s (max 8 s), span 62 s, opening gap 15.72 min, next gap 13.18 min, refill median 342.0 s (n=8), git45 decomposition 803+9196=9999 s exact, era trigger prices 270.70/183.73 min | 2026-12-14 | tool (tier M computation) | all Results numbers |
| S5 | `studies/git45-seat-wave34-pace-1214.md` (2026-12-14): wave-34 = one 4 s sweep n=3, git45 row 600.27 min / return 614.35 min (filed 09:58:15Z -> `158c30f` 19:58:31Z, previous landing 09:44:10Z `a8b4c52`), tight band 14.17-15.57 min (n=37, median 14.783), feed lead median 5.33 min (n=21), 2x trigger false slow-call priced (372.95 min), hub bracket [117, 130] s | 2026-12-14 | method | this seat's prior pace study; three-clock discipline; git45 comparator legs |
| S6 | `studies/git18-seat-claim-age-distribution-wave43-1214.md` (2026-12-14): cohort priced 15/15 at HEAD `67b8b52` (commits 22:44:21-22:45:23Z, bracket [137, 231] s, 32 s hub span), filed->commit median 173.15 min, bands 0/1/5/2/7, 8 filing clusters, boundary commits git6/git33 excluded, sibling `t_261214224*` miss named | 2026-12-14 | tool (peer study) | cohort shape cross-check (medians agree exactly), boundaries, NIC supersession |
| S7 | `studies/git20-pulse-release-outcomes-wave43-1214.md` (2026-12-14): refill legs n=6 (335-346 s, median 340.5 s), refill->land clusters 3046-3055 s / 3887-3901 s (835 s apart), landed-but-blocked git1/git10/git21 (recovered-B 12/15), probe mix | 2026-12-14 | tool (peer study) | refill legs extended here to n=8; recovery split F6 |
| S8 | `studies/git8-double-landing-wave43b-rework-1214.md` (2026-12-14): wave43b = git8's wave-43 rework allocation, engine wave id NIC, 15 rows/15 seats tier B at its freeze HEAD `8c1347a` | 2026-12-14 | method | (b)-definition precedent (DECIDED) |
| S9 | `studies/git41-seat-wave7-pace-1214.md` (2026-12-14): 2x median inter-landing gap route-out trigger = 11084 s (~3.08 h); git-log census method | 2026-12-14 | method | the stall trigger priced and rejected in rules 2/5 |
| S10 | `studies/git28-seat-wave20-pace-1214.md` (2026-12-14): wave-20 = one 10 s sweep, n=5, row clocks 37.12-194.57 min (5.24x), return gaps 45.15-209.73 (4.64x), tight band median 14.75 min | 2026-12-14 | tool (60 d) | prior-wave sweep-shape contrast (F1) |
| S11 | `studies/git32-pulse-claim-lag-1214.md` (2026-12-14): tier-D row-id filed decode (t_YYMMDDHHMMSS) | 2026-12-14 | method | filed-time decode method |
| S12 | `burst/supervisor.py:102-106` `notes_of` drops event `at` (keeps only `{by, note}`), re-read 2026-12-14 | 2026-12-14 | tool (60 d) | why claim/READY instants are NIC (L2) |
| S13 | `studies/git15-seat-claim-age-distribution-wave45-1214.md` (2026-12-14): wave-45 hub start 23:17:13Z, wave-43->45 gap bracket [29m01s, 30m05s], wave-44 unscanned | 2026-12-14 | tool (peer study) | L9 inter-wave context, gap-only |

Dated tally: S1-S13 = 13 dated sources, all 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14. Proven math (flagged, not counted): ordinary medians/ratios of stated n, span/lag arithmetic (62 s sweep; 32 s hub span; 803+9196=9999 s decomposition; 335-356 s refill lags), stdlib `datetime` interval arithmetic, row-id decoding - all recomputed this run.

## CHECK

Brief CHECK: `test -f studies/git45-seat-wave43b-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-seat-wave43b-pace-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git45-seat-wave43b-pace-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git45-seat-wave43b-pace-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never staged).

## FILES

studies/git45-seat-wave43b-pace-1214.md (new, this file only)
