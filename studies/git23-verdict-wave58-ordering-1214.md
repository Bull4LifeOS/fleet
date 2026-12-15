# git23 verdict-wave58-ordering 1214: verdict ordering inside the wave-58 landing batch (1 row reconstructible in-clone; git singleton 2026-12-15T02:43:45Z tier M, brief-relayed hub stamp 2026-12-15T02:45:49Z tier B)

Study date: 2026-12-15

Slug: `git23-verdict-wave58-ordering-1214` · Seat: git23 · This row: `t_261215024749956edf` (SL-GOAL fill7 cycle479; allocation git23 verdict-wave58-ordering; filed 2026-12-15T02:47:49Z by row-id decode, tier D) · Scope: for the wave-58 batch named in the brief, analyze the ordering inside it - what predicts a row's landed position: builder-tip arrival, true READY age, filed time, seat, or dispatch cohort/cycle - and which reporting rule keeps a queue position from being read as a seat-speed verdict. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git23-verdict-wave58-ordering-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `test -e studies/git23-verdict-wave58-ordering-1214.md` -> ABSENT; `git log --all --grep=wave58`, `--grep=wave-58` and `--grep=wave59` at HEAD `535812ec` -> 0 lines each; no `studies/*wave58*` file exists in this clone (the other six cycle479 allocations - git22, git25, git26, git28, git29, git30 - are separate sibling reads of their own clocks, cited by allocation only, never duplicated; prior wave-60 studies record waves 58/59 as unscanned at their freezes, `studies/git17-verdict-cluster-timing-wave60-1214.md:9`, `studies/git8-double-landing-wave60-rework-1214.md:179`, 2026-12-15). The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15: `git status --porcelain` -> ` M opencode.json`) is outside this brief, is restored before commit, and is never staged.

DECIDED: the wave-58 batch is defined by reconstruction, not by label. This row's brief relays exactly one intervening scoped land after wave-57 (scoped landed >=2009, 1 new since 2026-12-15T02:37:43Z: git24 at 2026-12-15T02:45:49Z, tier B), and in-clone `git log --all` between the wave-57 train end (2026-12-15T02:31:25Z) and the wave-60 train start (2026-12-15T02:58:55Z) contains exactly two commits: the non-row Feed `59f18ce` (02:39:30Z) and the git24 singleton `00e5b8f` (02:43:45Z, tier M, measured 2026-12-15). So the reconstructible wave-58 cohort is n=1 (git24), with 0 pairs. Whether the planner's wave-59 number names a zero-land pulse or a label skip is NIC (no second intervening land exists in-clone, and the wave-60 floor reconciles exactly: 2008 + 1 + 25 = 2034, tier B/D); no wave-59 cohort is imputed. A hub-only wave-58 batch with no git commits in this clone, if it exists, is unscanned scope here and is stated as such in Limits.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-58 batch (brief: scoped landed >=2009 with 1 new since 2026-12-15T02:37:43Z, git24 at 2026-12-15T02:45:49Z tier B; probe git claimed42/todo1/blocked15, tier B), what orders a row's landed position - builder-tip arrival, true READY age, filed time, seat, or dispatch cohort - and how must the fleet report that order so a queue slot is never quoted as a seat verdict? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The five-clock method, tau concordance and NIC discipline are owned by `studies/git38-verdict-wave57-ordering-1214.md` (2026-12-15; wave-57 n=25, tips NIC 0/25, halves flip every untagged key, 0/3 cohorts contiguous) and by this seat's predecessor `studies/git23-verdict-wave55-ordering-1214.md` (2026-12-15; wave-55 n=8, tip tau +1.000 on readable 6/8). Gap owned here: wave-58 is the first batch in this series that is n=1 in-clone (0 pairs) - so the ordering machinery must first refuse to run, and the only publishable ordering evidence is (a) the exact n=1 hub leg, (b) a labelled dispatch-cohort extension for the singleton's own fill cohort, and (c) flanking-wave recomputation at the same freeze, never a pooled wave-58 tau.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `535812ecdc74853fb1996a017eeeeb08b82291d9` (committer 2026-12-15T03:44:05Z, converted from 2026-12-14T22:44:05-05:00): `git log --all` in the window (02:31:26Z-02:58:54Z) returns exactly 2 commits (Feed + git24 singleton, tier M); author == committer for the singleton; builder tip readable 0/1 (ref `burst/t_261215020717ef3f15` absent, `--all --grep` returns the squash only, tier M); filed time decodes from the row id (tier D); cycle tag fill8-cycle475 readable from the subject (tier M). Flanking trains recomputed at this freeze: wave-57 (25 commits, 02:29:14-02:31:25Z) and wave-60 (25 commits, 02:58:55-02:59:52Z), tips 0/25 each at this freeze. Brief-relayed values (tier B, this row's brief, cycle479): probe claimed42/todo1/blocked15, doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42, zero-open git22,23,25,26,28,29,30, scoped landed >=2009 (1 new since 02:37:43Z: git24 02:45:49Z). Per-row READY/FIX/LANDED note seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read 2026-12-15).
- **PLAN:** (1) stand-down above; (2) fix the wave-58 set by the brief's scoped +1 relay plus the `--all` window census and isolation; (3) tabulate the singleton (filed D, commit M, hub B, proxy age, cohort); (4) check builder-tip readability; (5) concordance on the n=1 set (0 pairs - undefined by arithmetic) and, labelled separately, on its dispatch-cohort extension (cycle475, n=8) and the flanking wave-57/wave-60 trains recomputed at this freeze; (6) hub leg for n=1 (exact, conditional on the tier-B relay); (7) measure the local refill branch train; (8) reconcile the scoped floors 2008 -> 2009 -> 2034; (9) brief CHECK + freshness + full suite via checker sub-agent; (10) commit only this file by explicit path, harness `opencode.json` restored and never staged.
- **DONE-10/10:** (1) file exists with question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope; (2) >=5 dated citations, all 2026-12-11..2026-12-15 inside the 60-day tool threshold at reference date 2026-12-15; (3) `git status` shows only this one new study file (harness `opencode.json` restored, never staged); (4) brief CHECK exit 0 and `python3 -m pytest -q` green with its last line recorded; (5) every number traces to a named commit sha + committer time, a row id + decode, a brief-relayed value labelled tier B, or a dated cited source - nothing imputed, and no n=1 tau quoted.

Form note: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds `study_freshness_check.py` only), so no door pass is claimed and FIRST-GO is discharged by this embedded note, as in the landed wave-57 study (`studies/git38-verdict-wave57-ordering-1214.md:21`, 2026-12-15).

## Question

For the wave-58 batch the brief names (scoped landed >=2009 with 1 new since 2026-12-15T02:37:43Z, git24 at 2026-12-15T02:45:49Z, tier B; probe git claimed42/todo1/blocked15, doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42, zero-open git22,23,25,26,28,29,30, tier B, 2026-12-15) - what predicts a row's position inside the batch: builder-tip arrival (the carrier commit that reached the branch before landing), a verdict signal (true READY age, oldest first?), filed time, seat, or dispatch cohort/cycle? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, re-read 2026-12-15); a git commit exists iff the row LANDED, so the git clock times LANDED verdicts only. Bands, fixed before results (predecessor bands, 2026-12-14/15): age bands (fresh <20 min, carried 20-60 min, old 1-5 h, ancient >5 h); cluster = maximal run with successive gaps <=120 s (`studies/lander-wave-batching-1210.md` rule via `studies/git17-verdict-cluster-timing-wave49-1214.md:25`, 2026-12-15); halves = first/second halves of landed positions where n permits (the wave-52b split read, `studies/git38-verdict-wave52b-ordering-1214.md:76-79`, 2026-12-15).

## Method

Five clocks plus two bounds, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Batch definition (tier M + B):** the reconstructible wave-58 set is the single first-parent row-commit `00e5b8f1575873acd3c127e7ba71c235b68ae267` (git24, row `t_261215020717ef3f15`) at HEAD `535812ec` (measured 2026-12-15). Window census: `git log --all` with committer times in (2026-12-15T02:31:26Z, 2026-12-15T02:58:54Z) returns exactly 2 commits - the non-row Feed `59f18ce` at 02:39:30Z and the singleton - so no off-main wave-58 row commit exists in this clone either. Isolation: previous row-commit is the wave-57 train end `64c3f6b2f` at 02:31:25Z (740 s before the singleton; 255 s before it sits the Feed commit); next row-commit is the wave-60 train start `3af8cc115` at 02:58:55Z (910 s after). Start-to-start steps are 871 s (wave-57 start 02:29:14Z -> singleton) and 910 s (singleton -> wave-60 start), the ~880 s cadence beat (`studies/git17-verdict-cluster-timing-wave60-1214.md:132-133`, 2026-12-15).
- **Committer order (tier M, primary):** first-parent committer time of the squash. At n=1 it orders nothing; it is quoted as the singleton's landed instant only. Author time == committer time for the singleton, so the committer clock is the lander's squash time, not a builder clock. The singleton changes exactly 1 file (`studies/git24-ready-to-land-speed-wave55-1214.md`, 410 insertions, tier M).
- **Builder-branch tip time (Clock B):** committer time of the final non-squash branch-tip commit naming the row (`git log --all --grep=<row>`). Readable **0/1** for wave-58 at HEAD `535812ec` (measured 2026-12-15): the grep returns the squash only and ref `burst/t_261215020717ef3f15` is absent. Tip tau is NIC - printed as NIC, never filled in from predecessors. The in-repo stored-order mechanism still stands - enqueue appends (`superleader/landing_queue.py:376`, re-read 2026-12-15) and dequeue is `pop(0)` FIFO (`superleader/landing_queue.py:480`, re-read 2026-12-15) - but with readable-n = 0 this batch adds no tip evidence for or against FIFO.
- **Filed time (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC (`tests/test_fill23_claim_to_land_1210.py:147-149`, 2026-12-11, via `studies/git38-verdict-wave52b-ordering-1214.md:32`, 2026-12-15).
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper bound for true READY age (it contains claim+build+tip legs), never labelled READY age itself. At n=1 the median is the single value.
- **True READY->LANDED (Clock A):** NIC - per-row READY and LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-15). The singleton's hub LANDED stamp exists only as the brief-relayed 2026-12-15T02:45:49Z (tier B).
- **Cycle/fill key (tier M where tagged):** parsed from the `[fillN-cycleCCC]` subject tag; the singleton carries fill8-cycle475. Cohort-extension taus (below) are computed on the 8-row fill8-cycle475 dispatch cohort and labelled as extension, never as wave-58 batch taus.
- **Order measure:** pairwise concordance inside the set (earlier-landed should carry the smaller key for asc keys, the larger for proxy-age desc) - tau = (conc-disc)/(conc+disc), ties excluded from the denominator (`tests/test_git2_batch_landed_order_1214.py:349`, 2026-12-14, via `studies/git38-verdict-wave57-ordering-1214.md:38`, 2026-12-15). At n=1 there are 0 pairs and the denominator is 0: every wave-58 tau is undefined by arithmetic, not weak. Halves do not exist at n=1.
- **Relay bound:** posting leg = [last land -> first verdict, first land -> last verdict] (the wave-49 bracket definition, `studies/git17-verdict-cluster-timing-wave49-1214.md:38,85`, 2026-12-15). At n=1 with a named tier-B hub stamp the bracket collapses to a single exact value (conditional on the relay pairing the stamp to this row).
- **Dispatch clock:** filed times (D) of the cycle479 replacement branch refs visible in this clone (this row filed 02:47:49Z), measured as the only ordering clock fully readable for the refill side of wave-58. Seat attribution is brief-readable only for this row (git23); the other refill seats are in other worktrees and are unscanned here.

## Results

### Wave-58 reconstructible row (tier M/B/D, measured 2026-12-15, HEAD `535812ec`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Hub stamp (B, UTC) | Proxy age (s) | Cohort / lane |
|---:|---|---|---|---|---|---:|---|
| 1 | git24 | t_261215020717ef3f15 | 2026-12-15T02:07:17Z | 02:43:45Z `00e5b8f` | 02:45:49Z | 2188 | fill8-cycle475 / ready-to-land-speed-wave55 |

Batch shape (2026-12-15): n=1, span 0 s, no gaps (n-1 = 0), one cluster trivially at the <=120 s rule. Isolation 740 s after the wave-57 train end (255 s after the intervening Feed commit) and 910 s before the wave-60 train start. The singleton is the 8th and last row of its dispatch cohort (fill8-cycle475 filed 2026-12-15T02:07:11Z-02:07:23Z, a 12 s filing span, tier D): the other seven cycle475 rows landed in the wave-57 train at 02:31:03Z-02:31:25Z (ages 1429-1446 s), and this row landed 740 s after the seventh, at age 2188 s (36.5 min, band carried 20-60 min; the seven train-mates sat in the same carried band at 23.8-24.1 min). Filed->hub (tier B endpoint) is 2312 s.

### Builder tip: readable 0/1 at this freeze - the FIFO clock is NIC (2026-12-15)

| Measure | Value (n=1) |
|---|---|
| Tip-asc tau vs committer order | **NIC (0/1 readable; `--all --grep` returns the squash only, branch ref absent)** |
| Tip span / filed->tip / tip->commit | NIC 1/1 |

Tip readability at this freeze (HEAD `535812ec`, committer 2026-12-15T03:44:05Z, ~60 min after the singleton landed) is also 0/25 for the wave-57 train and 0/25 for the wave-60 train (measured 2026-12-15, `--all --grep` count 1 for every row). Wave-60 read 10/25 at its 03:14:20Z freeze (`studies/git17-verdict-cluster-timing-wave60-1214.md:15,108`, 2026-12-15); by this freeze those 10 are gone too - readability is a clone-ref-survival property decaying within the hour, so every ordering claim must print readable-n at measurement time (the wave-57 lesson, `studies/git38-verdict-wave57-ordering-1214.md:174`, 2026-12-15, here extended to a second wave).

### Concordance: undefined at n=1; the cohort extension and the flanks carry the comparable numbers (2026-12-15)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tie | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|---:|
| Filed asc | wave-58 n=1 | 0 | - | - | - | **undefined (0/0)** | 0/0 |
| Seat asc | wave-58 n=1 | 0 | - | - | - | **undefined (0/0)** | 0/0 |
| Proxy age desc (oldest first) | wave-58 n=1 | 0 | - | - | - | **undefined (0/0)** | 0/0 |
| Proxy age asc | wave-58 n=1 | 0 | - | - | - | **undefined (0/0)** | 0/0 |
| Cycle asc | wave-58 n=1 | 0 | - | - | - | **undefined (0/0)** | 0/0 |
| Builder tip asc | wave-58 n=1 | - | - | - | - | NIC (0/1 readable) | NIC |

An n=1 tau reading of +1.000 or -1.000 would be a vacuous artifact of an empty denominator; no such reading is quoted anywhere in this file. The two labelled extensions below are the only concordance evidence offered, and neither is a wave-58 batch tau.

**Extension A - dispatch cohort (fill8-cycle475, n=8, landed order = the 7 wave-57 tail rows + this singleton, tier M/D, recomputed 2026-12-15):** filed asc +0.214 (17 conc / 11 disc, 28 pairs), seat asc +0.214 (17/11), proxy-age desc -0.778 (3/24, 1 tie at 1435 s), proxy-age asc +0.778. The cohort filed within 12 s (02:07:11Z git21 to 02:07:23Z git30) and its first seven landed inside 22 s (02:31:03Z-02:31:25Z); the singleton, filed 4th of 8 (02:07:17Z, seat rank 4 of 8), landed 8th of 8, 740 s after the seventh. Every pair involving the singleton (7/28) is discordant for proxy-age desc and concordant for proxy-age asc by construction: a straggler landing last inside a 12 s filing span automatically carries the largest proxy age (2188 s vs 1429-1446 s) regardless of any READY clock. The cohort extension therefore refutes "oldest first within a filing cohort" for this cohort's straggler only; it cannot price a batch law, because the age spread is the 740 s straggler gap wearing an age label.

**Extension B - flanking trains recomputed at this freeze (tier M/D, 2026-12-15):**

| Batch | n | Span (s) | Gaps median (s) | Filed tau | Seat tau | Age-desc tau | Cycle tau (tagged) | Tips readable |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| wave-57 (02:29:14-02:31:25Z) | 25 | 131 | 3.0 | +0.267 (190/110) | -0.130 (130/169, 1 tie) | +0.137 (170/129, 1 tie) | +0.598 (147/37, 69 ties, n=23) | 0/25 |
| **wave-58 (singleton 02:43:45Z)** | **1** | **0** | **-** | **undefined** | **undefined** | **undefined** | **undefined** | **0/1** |
| wave-60 (02:58:55-02:59:52Z) | 25 | 57 | 2.0 | -0.469 (78/216, 6 ties) | -0.013 (148/152) | -0.639 (54/245, 1 tie) | -0.190 (34/50, 106 ties, n=20 of 25) | 0/25 |

Wave-57 recomputation at HEAD `535812ec` reproduces the landed wave-57 study's taus exactly (`studies/git38-verdict-wave57-ordering-1214.md:91-95`, 2026-12-15) - the method is freeze-stable where the commits are. Wave-60 taus are computed here for the first time (no wave-60 ordering file exists in this clone, measured 2026-12-15): filed halves -0.467/-0.154 (66/78 pairs, same sign), seat halves +0.303/-0.154 (flip), age-desc halves -0.576/-0.325 (same sign, negative). Filed and age signs flip between wave-57 (+0.267 / age-desc +0.137) and wave-60 (-0.469 / age-desc -0.639) with the n=1 batch between them contributing no sign at all - the cross-wave table's filed/seat/age columns carry no law through wave-58, and the singleton must not be pooled into either flank to manufacture one.

### Hub pairing (2026-12-15): at n=1 the bracket collapses to one exact leg

| Measure | Value | Tier |
|---|---|---|
| Hub stamp (brief relay, names git24) | 2026-12-15T02:45:49Z | B (brief) |
| Commit | 02:43:45Z `00e5b8f` | M (this worktree) |
| Posting leg | **[124, 124] s** (single landing, single stamp; pairing forced) | B+M |
| Filed->hub | 2312 s | B+D |

The 124 s leg sits inside the [120,160] s follow-up band and just below the dated lower-bound series 152, 143, 128, 130, 128, 116, 148, 147 s (waves 46/47/49/51/52/56/57/60, `studies/git17-verdict-cluster-timing-wave60-1214.md:93-104`, 2026-12-15) - inside the band, so the wave-51 re-price trigger (a lower bound outside [120,160] s) is not met. Endpoint caveat carried, not hidden: if the brief's 02:45:49Z is a probe/scoped stamp rather than this row's hub verdict second, the leg is a relay-to-commit difference, not a posting leg; the pairing is quoted conditional on the brief's naming (below, Limits). Per-row hub order for wave-58 is trivially assigned (n=1) in a way no n>=2 batch in this series can claim.

### Scoped-floor reconciliation (2026-12-15): the +1 is this singleton

| Floor reading | Value (tier B) | Source |
|---|---|---|
| Wave-57 probe | >=2008 (25 new since 2026-12-15T02:28:21Z) | `studies/git38-verdict-wave57-ordering-1214.md:211` (2026-12-15) |
| This row's probe (cycle479) | >=2009 (1 new since 02:37:43Z: git24 02:45:49Z) | this brief, 2026-12-15 |
| Wave-60 probe | >=2034 (25 new since 2026-12-15T02:57:46Z) | `studies/git17-verdict-cluster-timing-wave60-1214.md:31` (2026-12-15) |

2008 + 1 + 25 = 2034 exactly. The wave-60 studies' unexplained "at least one intervening land" (`studies/git14-help-escape-resolution-rate-wave60b-1214.md:109,164`, 2026-12-15) is this singleton, priced here. Floors are `>=` readings quoted as floors; the reconciliation is consistency (tier D over tier B), not a proof that the hub DB holds no other land - but the in-clone census (exactly 2 `--all` commits in the window) independently bounds the git-visible intervening set to this one row.

### Refill train: the separate dispatch clock (tier D/M, measured 2026-12-15)

Seven local `burst/t_2612150247*` branch refs exist in this clone at HEAD `535812ec` (each tip = `535812ec`, so no seat subject is readable from any tip):

| Refill # | Row (branch name) | Filed (D) |
|---:|---|---|
| 1 | t_2612150247474c2abb | 2026-12-15T02:47:47Z |
| 2 | t_261215024749956edf (**this row**, git23 per brief) | 02:47:49Z |
| 3 | t_261215024751374203 | 02:47:51Z |
| 4 | t_26121502475283a997 | 02:47:52Z |
| 5 | t_26121502475459521c | 02:47:54Z |
| 6 | t_261215024756cf1a97 | 02:47:56Z |
| 7 | t_261215024757fa3e2b | 02:47:57Z |

Filing gaps 2,2,1,2,2,1 s (median 2.0 s), span 10 s - the same dispatch-train shape as wave-57's refill (7 s span; `studies/git38-verdict-wave57-ordering-1214.md:167`, 2026-12-15). Lag: singleton commit 02:43:45Z -> first local refill 02:47:47Z = 242 s; brief-relayed hub stamp 02:45:49Z -> this row filed 02:47:49Z = 120 s. Seven refs for seven cycle479 seats (brief: git22,23,25,26,28,29,30 zero-open at probe) - the count matches the brief's zero-open list, but seat attribution is readable only for this row (git23, refill #2 of 7 locally, from the brief); assigning the other six by filing order would be imputation. The `t_261215025746462ff2` ref (filed 02:57:46Z, the wave-60 scoped base instant) and `t_261215023939f433b8` (02:39:39Z) are excluded from this refill train as belonging to neighbouring dispatches.

## Findings

1. **The wave-58 batch is identifiable in-clone, and it is n=1.** The brief's scoped +1 (git24 at 2026-12-15T02:45:49Z tier B) plus an `--all` window census containing exactly Feed + singleton (tier M) fix the reconstructible set at one row, isolated 740 s after wave-57's end and 910 s before wave-60's start, on the ~880 s start-to-start beat (871 s / 910 s). The scoped floors reconcile exactly (2008 + 1 + 25 = 2034), resolving the wave-60 studies' unexplained intervening land.
2. **No ordering key exists for wave-58 - 0 pairs, tau undefined for filed, seat, age and cycle alike.** Any numeric tau quoted for this batch would be a 0/0 artifact. This is not a small-n caveat on a reading; it is the absence of a reading, and the reporting rule must print `pairs: 0, tau: undefined` rather than a sign.
3. **The tip clock is NIC 0/1 here, and at this freeze it is NIC everywhere nearby (wave-57 0/25, wave-60 0/25, down from wave-60's 10/25 roughly 30 min earlier).** Tip-FIFO was batch-exact at wave-53 (8/8) and subset-exact at wave-55 (6/8) (`studies/git38-verdict-wave57-ordering-1214.md:141`, 2026-12-15); wave-58 adds zero readable tips, and the decay of wave-60's readable set to zero within the hour proves readability must be re-printed at every freeze, never carried.
4. **The singleton is a straggler of its own dispatch cohort, and that is the only ordering fact it carries.** Filed 4th of 8 in fill8-cycle475 (12 s filing span), it landed 8th of 8, 740 s after its seven cohort-mates (ages 1429-1446 s vs its 2188 s). In the labelled cohort extension (n=8) proxy-age desc reads -0.778 (3/24, 1 tie) - all 7 singleton pairs discordant by construction, since a last landing in a 12 s filing span mechanically holds the largest proxy age. Filed/seat read +0.214 (17/11) on the extension. None of this is a wave-58 batch law.
5. **At n=1 the hub leg is exact where n>=2 batches only bracket.** Commit 02:43:45Z (M) to the brief-relayed hub stamp 02:45:49Z (B) = 124 s, forced pairing, inside the [120,160] s band (series lower bounds 116-152 s across waves 46-60); filed->hub = 2312 s. The exactness is conditional on the tier-B relay naming this row (Limits).
6. **Flanking taus flip across the n=1 gap and the singleton must not be pooled to bridge them.** Recomputed at this freeze: wave-57 filed +0.267 / age-desc +0.137 (reproduces the landed study exactly) vs wave-60 filed -0.469 / age-desc -0.639 (first computation; halves -0.467/-0.154 and -0.576/-0.325). A pooled wave-57+58+60 tau would let the 25-row trains dominate and cite the singleton as a middle observation it never was.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report every batch with its n and pair count first; at n=1 print `pairs: 0, tau: undefined` for every key, quote the single row's filed/commit/hub/proxy-age and the exact leg, and never pool a singleton into a neighbouring batch's concordance.** Scan tips first where they survive; where readable-n = 0 (wave-58: 0/1) state the tip verdict as NIC. | Wave-58: n=1, 0 pairs (denominator 0 for filed/seat/age/cycle), span 0 s, isolation 740 s before / 910 s after (tier M, 2026-12-15, HEAD `535812ec`); leg [124,124] s exact (tier B+M); tips NIC 0/1, true READY NIC 1/1 (`burst/supervisor.py:102-106`). Rule 1 is the only reading that quotes no vacuous tau. |
| 2 | **Name a batch by scoped-floor reconciliation + `--all` window census + isolation, quoting each clock in its own tier; a wave number with no reconstructible commits is reported as unscanned, never assigned a cohort.** | Floors 2008 -> 2009 (+1 git24, tier B) -> 2034 (+25, tier B) reconcile exactly (2008+1+25=2034); the (02:31:26Z, 02:58:54Z) `--all` census holds exactly 2 commits (Feed + singleton, tier M, 2026-12-15) - this resolves wave-60's unexplained +1 (`studies/git14-help-escape-resolution-rate-wave60b-1214.md:109`, 2026-12-15) and leaves wave-59 NIC, not imputed. |
| 3 | **Report a singleton's ordering evidence only as a labelled dispatch-cohort extension (its fill cohort's landed order), with the straggler-construction confound printed beside every tau.** | Fill8-cycle475 extension n=8 (28 pairs): filed +0.214 (17/11), seat +0.214 (17/11), age-desc -0.778 (3/24, 1 tie), age-asc +0.778; cohort filed span 12 s, first seven landed in 22 s, singleton 740 s later at filed-rank/seat-rank 4/8 but landed 8/8 (tier M/D, 2026-12-15). |
| 4 | **Keep dispatch and landed clocks separate; stamp each row with its fill cohort and re-print tip readability at measurement time, never a position as a seat verdict.** | Local refill train 02:47:47-02:47:57Z: 7 branch refs (the brief's 7 zero-open seats git22,23,25,26,28,29,30), gaps 2,2,1,2,2,1 s, span 10 s, seat attribution NIC except this row (git23, #2 locally); lag 242 s from the singleton commit, 120 s hub-stamp->this-row-filed (tier B/D/M, 2026-12-15). Tips 0/1 here and 0/25+0/25 on both flanks at this freeze vs 10/25 for wave-60 ~30 min earlier. |
| 5 (REJECTED) | **Quote a wave-58 ordering law (oldest-first, filed-first, seat drain, FIFO), pool the singleton into wave-57/60 taus, merge proxy age into READY age, or assign the wave-59 cohort / refill seats by filing order.** | n=1 gives 0 pairs - no law is falsifiable or confirmable; the cohort extension's age-desc -0.778 is straggler construction (all 7 singleton pairs mechanical); flank signs flip across the gap (filed +0.267 -> -0.469, age-desc +0.137 -> -0.639, tier M/D recomputed 2026-12-15); true READY seconds NIC 1/1; tips NIC 0/1; refill seat attribution NIC 6/7. |

Winner: rule 1. It is the only rule that survives wave-58 intact: with 0 pairs the batch can only be reported as one row with an exact 124 s leg, a carried-band proxy age (2188 s), a labelled cohort-extension straggler fact, and its readable-n printed - predicting no row's position from filed, seat, age or cycle, because there is no second row to predict against. Rules 2-4 are its reporting discipline; rule 5 is rejected on the batch's own arithmetic.

Measurable check for the winner (DONE WHEN for its follow-up): at the next brief emptied-seat list, the lander/retro output scans first-parent git for the contiguous train whose seat multiset matches the list exactly (or prints the window census when it does not), prints per train `n, pairs=n(n-1)/2, span, gaps, median gap, tip readable x/n, tip tau + readable-adjacent x/(x-1) or NIC, filed/seat/age/cycle conc/disc/tau whole + halves + drop-extremes or `undefined (0 pairs)` at n=1, cohort contiguity x/n, hub window relayed y/n (verbatim) with leg bracket or exact n=1 leg, READY-age readable x/n`, flags `hub order: unassigned` whenever per-row hub seconds are NIC and n>=2, and a recomputation from git at that HEAD reproduces the committer table exactly. If tips ever read < +1.000 on a fully readable batch, the tip-FIFO branch of rule 1 falls back to joint-null reporting for that batch (as here, at readable-n = 0).

## Limits / unscanned scope

- **Wave-58 is n=1 in-clone; all batch-ordering statistics are undefined.** 0 pairs (n(n-1)/2 = 0), no gaps, no halves, no adjacent pairs. The cohort extension (n=8) and flanking recomputations (n=25 each) are labelled comparators, not wave-58 evidence, and their taus are never pooled with the singleton.
- **A hub-only wave-58 batch, if one exists, is unscanned here.** The scoped floors are `>=` readings (tier B); the exact reconciliation 2008+1+25=2034 and the 2-commit `--all` census bound the git-visible intervening set to the singleton, but hub DB landings without git commits in this clone cannot be excluded from this clone. The brief names no other wave-58 row.
- **Wave-59 is NIC.** No in-clone brief, commit or study names a wave-59 landing (measured 2026-12-15: `--grep=wave59` 0 hits, no `*wave59*` file). Whether it is a zero-land pulse or a label skip is untested; no cohort is imputed for it, and the wave-60 label is taken as brief-assigned (`studies/git8-double-landing-wave60-rework-1214.md:179`, 2026-12-15).
- **The 124 s leg is conditional on the tier-B relay.** The brief's "git24 02:45:49Z" in the scoped note is read as this row's hub LANDED stamp. If it is instead a probe instant, the leg degrades to a commit->relay difference; the filed->commit proxy age (2188 s, tier D/M) is unaffected either way. Per-row READY/FIX seconds are NIC (`burst/supervisor.py:102-106`).
- **True READY->LANDED is NIC for the singleton.** Filed (tier D), proxy age (Clock P, construction-confounded for a straggler) and the tier-B hub stamp are the only per-row clocks. Proxy age is not a READY second.
- **The single builder tip is NIC, and tip survival decayed measurably between freezes.** 0/1 here at ~60 min post-land; wave-60 fell from 10/25 (03:14:20Z freeze, `studies/git17-verdict-cluster-timing-wave60-1214.md:108`, 2026-12-15) to 0/25 at this freeze (03:44:05Z). Rule 1's tip branch rests on prior waves' readable subsets (waves 49/53/55, `studies/git38-verdict-wave57-ordering-1214.md:141`, 2026-12-15); wave-58 adds zero tip rows, and selective survival may hide batches that could refute FIFO.
- **Refill seats are mostly unscanned in this clone.** Seven cycle479 branch refs are visible locally (02:47:47-02:47:57Z, tips all = HEAD `535812ec`); seat attribution is brief-readable only for this row (git23). The count matches the brief's zero-open list (git22,23,25,26,28,29,30) but no seat-by-seat assignment is claimed. The 02:39:39Z and 02:57:46Z refs are excluded as neighbouring dispatches.
- **Doubles/probe lists are tier B at probe and confound seat counts.** The brief lists doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (including the singleton's seat git24) and probe claimed42/todo1/blocked15; no seat-level speed arithmetic is done on them in this file. Blocked15 rows / 14 seats are cited, not edited, per the brief.
- **Wave-60 taus are new computations, wave-57 taus are a recomputation.** Both were recomputed at HEAD `535812ec` on 2026-12-15 (tier M/D); wave-57 matches the landed study exactly, wave-60 has no landed ordering comparator in this clone. Cycle keys are tagged on the singleton (1/1) and on 23/25 (wave-57) resp. 20/25 (wave-60) flank rows; flank cycle taus are subset claims.
- **Sibling readings are separate allocations, cited not duplicated.** The other six cycle479 studies (git22 claimed-to-land, git25 seat pace, git26 squash share, git28 claim age, git29 fix-to-landed, git30 fix-landed-recovery) measure their own clocks over this and neighbouring batches; this file measures ordering only. Prior fills in flight (wave-55/56/57/60 and earlier) are cited, not re-measured, except the labelled flank recomputations above.
- **One singleton on one morning (2026-12-15).** No lineage, day or era re-census was run (allocation: gap-only, wave slice only). The brief's do_not_repeat note records no veto. Whether n=1 batches recur, and whether the lander emits them on the same ~880 s beat, is a follow-up measurement, not claimed here.
- **No wave-58 lander unscanned.** The burst lander implementation is not in this repo; `superleader/landing_queue.py` (enqueue appends :376, dequeue `pop(0)` :480, no sort in module) is the in-repo stored-order mechanism only, re-read 2026-12-15. Whether the external lander sorts by a key this clone cannot see is unscanned - and with n=1 and tips NIC 0/1, even the observed drain order cannot be attributed here.
- **No claim, no READY, no seat score.** The clone carries no claim clock, READY second, or seat-score field (`burst/supervisor.py:102-106`), so a seat-speed versus queue-position comparison cannot be tested; rules 1-4 are reporting discipline, not a proven speed law.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill7 cycle479, allocation git23 verdict-wave58-ordering): scoped landed >=2009 (1 new since 2026-12-15T02:37:43Z: git24 02:45:49Z, seat still covered); probe git claimed42/todo1/blocked15; doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42; blocked15 rows / 14 seats cited not edited; zero-open git22,23,25,26,28,29,30; seven allocations git22,23,25,26,28,29,30 | 2026-12-15 | tool (row brief) | Wave-58 scoped anchor, hub stamp, probe, doubles, zero-open |
| S2 | `git log --first-parent` + `--all` at HEAD `535812ec` (committer 2026-12-15T03:44:05Z): window (02:31:26Z, 02:58:54Z) = exactly 2 commits (Feed `59f18ce` 02:39:30Z, singleton `00e5b8f157` 02:43:45Z, 1 file/410 insertions, author==committer); wave-57 train 02:29:14-02:31:25Z (25 commits), wave-60 train 02:58:55-02:59:52Z (25 commits); isolation 740 s / 910 s; flank gaps medians 3.0 s / 2.0 s | 2026-12-15 | tool (git measurement) | Batch census, singleton identity, flank spans/gaps |
| S3 | Tip scan measured at HEAD `535812ec` (2026-12-15): `git log --all --grep=<row>` count 1 (squash only) for the singleton (0/1), all 25 wave-57 rows (0/25) and all 25 wave-60 rows (0/25); ref `burst/t_261215020717ef3f15` absent; `--grep=wave58`/`wave-58`/`wave59` = 0 hits; cohort-extension and flank taus recomputed this run from S2 subjects (filed tier D) | 2026-12-15 | tool (git measurement) | Tip NIC + decay, slug-free, all conc/disc/tau numbers |
| S4 | Row-id decodes (tier D) this run: singleton `t_261215020717ef3f15` -> 2026-12-15T02:07:17Z (proxy age 2188 s, filed->hub 2312 s); cycle475 cohort filed span 12 s (02:07:11Z-02:07:23Z); refill refs `t_2612150247474c2abb`...`t_261215024757fa3e2b` filed 02:47:47Z-02:47:57Z; this row `t_261215024749956edf` -> 2026-12-15T02:47:49Z; method `tests/test_fill23_claim_to_land_1210.py:147-149`, 2026-12-11 | 2026-12-15 | tool (decode) | Filed times, proxy ages, refill train |
| S5 | `studies/git38-verdict-wave57-ordering-1214.md` (2026-12-15; wave-57 taus :91-95, tip decay :85,174, refill form :155-167, floors :211) and `studies/git23-verdict-wave55-ordering-1214.md` (2026-12-15; tip subset-exact 6/8) | 2026-12-15 | method | Predecessor method, flank comparator (reproduced exactly), tip precedent |
| S6 | `studies/git17-verdict-cluster-timing-wave60-1214.md` (2026-12-15; waves 58/59 absent :9, leg series :93-104, tips 10/25 at 03:14:20Z freeze :15,108, rhythm steps 871/910 s :132-133, scoped >=2034 :31) and `studies/git8-double-landing-wave60-rework-1214.md:179` (2026-12-15; waves 58/59 not reconstructible at that freeze) | 2026-12-15 | method | Leg band, rhythm, tip-decay baseline, prior unscanned statement |
| S7 | `studies/git14-help-escape-resolution-rate-wave60b-1214.md:109,164` (2026-12-15; wave-57 floor 2008 + 25 = 2033 != wave-60 floor >=2034, intervening land unscanned) | 2026-12-15 | method | Scoped-floor discrepancy this file reconciles with S1 |
| S8 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; tau formula :349, proxy discipline :128-134, via S5 :38) | 2026-12-14 | method | Tau formula, proxy-label discipline |
| S9 | `burst/supervisor.py` (`notes_of` drops event `at`, :102-106) and `superleader/ready_note.py` (READY :96-97, LANDED :98-99, FIX :102-103), re-read 2026-12-15; `superleader/landing_queue.py` (enqueue append :376, dequeue `pop(0)` :480), re-read 2026-12-15 | 2026-12-15 | tool | Why true READY/LANDED seconds are NIC; verdict vocabulary; FIFO mechanism |
| S10 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; present in `tools/`, `tools/test_study_door.py` absent, measured 2026-12-15) | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S10 = 10 dated sources; 1 dated 2026-12-14 (S8) and the rest dated 2026-12-15 (S4 embeds a 2026-12-11 method citation) - all inside the 60-day tool threshold at reference date 2026-12-15.

## CHECK

Brief CHECK: `test -f studies/git23-verdict-wave58-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-verdict-wave58-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git23-verdict-wave58-ordering-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git23-verdict-wave58-ordering-1214.md`; the harness `opencode.json` edit is restored and never staged.

CHECK output (measured, not claimed; checker sub-agent run, 2026-12-15, in this worktree):

- Brief CHECK: exit 0 (`BRIEF_FILE_OK`); dated-line count 67 at the checker run (checker sub-agent run, 2026-12-15); `python3 -m pytest -q` last line `5727 passed, 4 skipped, 409 xfailed in 164.53s (0:02:44)`.
- Freshness: exit 0; output `studies/git23-verdict-wave58-ordering-1214.md: dated=29 oldest=2026-12-11 reference=2026-12-15`, no STALE line (oldest date is the 2026-12-11 row-id-decode method citation via S4, inside the 60-day tool threshold).
- Independent git re-verification at HEAD `535812ec` (checker sub-agent, same run): window (02:31:26Z, 02:58:54Z) `--all` census = exactly 2 commits (Feed `59f18ce`, singleton `00e5b8f1`); singleton filed decode 2026-12-15T02:07:17Z, commit 02:43:45Z, proxy age 2188 s; `--all --grep` count 1 for the singleton and for all 25+25 flank rows - tips readable 0/1, 0/25, 0/25; flank taus recomputed match this file (wave-57 filed +0.267, wave-60 filed -0.469).
- `git status --porcelain` before restore, verbatim: ` M opencode.json` (pre-existing harness session config, present before this row's first edit) and `?? studies/git23-verdict-wave58-ordering-1214.md`; `opencode.json` is restored before commit and never staged, so the committed diff is this study file only.

## FILES

studies/git23-verdict-wave58-ordering-1214.md (new, only changed file)

---

*Study conducted 2026-12-15 on the 2026-12-15 wave-58 singleton, reference date 2026-12-15.*
