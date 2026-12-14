# SL-GOAL study: git15 seat claim-age distribution wave23 - the claimed pool inverted to 4/61 and the emptying cohort is all-carried Band 4

Slug: `git15-seat-claim-age-distribution-wave23-1214` · Seat: git15 · This row: `t_2612141635468ee333` (SL-GOAL fill3 cycle422, filed 2026-12-14T16:35:46Z by row-id decode) · Cohort: the wave-23 probe 2026-12-14T16:30:22-27Z (this row's brief, tier B) reading claimed4 / todo44 / blocked13; the 3 seats emptied are git15, git19, git20 (proofs PASS).

Study date: 2026-12-14.

FILES: studies/git15-seat-claim-age-distribution-wave23-1214.md (new, this row's only changed file)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; that path does not exist in this clone (`ls tools/` shows only `study_freshness_check.py`), the same absence recorded by `studies/git18-seat-claim-age-distribution-wave12-1214.md:11` and `studies/git15-seat-claim-age-distribution-wave7-1214.md:19`. The note therefore ships in-file ahead of the body, this seat's established pattern; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git15-seat-claim-age-distribution-wave23-1214.md` answering one question: at the wave-23 probe (2026-12-14T16:30:22-27Z, claimed4/todo44/blocked13), what claim-age distribution do the seats hold, what shape does it have (bands, medians, fresh/carried split), and what should a lead do per band - when per-row claim instants are not readable in this clone? Done-when: question, method (row sets + time fields + bands), results table with n + medians/rates, ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations, only this file changed, brief CHECK and full suite green.
- **BEST:** Extend, do not rebuild. The bound-not-point discipline, band-keyed-to-constants method and tier vocabulary come from the five same-facet studies read below (wave-6/7/8/12/17). Gaps only this file fills: (1) no prior file reads the wave-23 probe - its emptying cohort n=3, its claimed4/todo44 inversion and its all-carried Band-4 cohort; (2) the still-open rows with in-clone evidence (the two unlanded 06:56Z-fill rows, ages 573.7-574.0 min) - a bound beyond every prior wave's resolved maximum (345.25 min, wave-17); (3) the post-16:58Z batch (17:58:20-23Z, a 59.8 min inter-batch gap - the third metronome exception) and the four rows open at the probe resolving +13.2 to +87.9 min after it; (4) the wave-23 commit->hub bracket [130,132] s; (5) the wave-7 file's mis-decode of the row that landed in this cohort, corrected here.
- **DATA:** Tier B (this row's brief, 2026-12-14): hub window 16:30:22-27Z, claimed4 / todo44 / blocked13, doubles git1,2,9,10,13,14,16,21,24,27,40,42 (12), zero-open git15,19,20, blocked13 set cited do-not-edit, landed >=1774 (3 new since 16:26:01Z). Tier C measured this run: the wave-23 commits `05bdeab` 16:28:12Z (git19), `ea1dd49` 16:28:13Z (git15), `47b2308` 16:28:15Z (git20); the 16:13Z, 15:43Z, 15:28Z afternoon batches; post-probe resolutions `e5a39cc` 16:43:40Z, `f1e3b3c` 16:58:34Z, `78cfe80` 17:58:20Z, `f013951` 17:58:21Z, `9243f0c` 17:58:23Z; the `origin/burst/*` ref set (161 branches) minus 2278 landed row ids from commit subjects = 2 unlanded. Tier D: row-id decode (first 12 digits after `t_`, YYMMDDHHMMSS UTC) for every row named. Tier M: medians, bands, spans, brackets recomputed with stdlib `datetime`/`statistics` this run. Claim instants are NIC: `burst/supervisor.py:102-106` drops note `at`, no board export, no JSONL (`.superleader/` absent), so per-row claim ages of the claimed4 are unscanned and every age below is probe-minus-filed or filed->commit - a bound on claim age, never a claim point.
- **PLAN:** (1) freeze the wave-23 cohort (git15, git19, git20) and its commits; (2) compute row age at probe (upper bound on claim age) per row; (3) band the ages on the board's own constants and compute medians/rates; (4) measure the rows that were open at the probe and resolved after it, plus the two still-open rows with branch evidence; (5) read the probe mix, the sweep structure and the refill lag; (6) rank the lead's per-band rules with deciding numbers, additive to wave-17's recipe; (7) hand CHECK, freshness and the full suite to the checker sub-agent; (8) restore the harness-injected `opencode.json` edit and commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK `test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-seat-claim-age-distribution-wave23-1214.md) -ge 5` passes with 16 dated source rows; results tables carry n + medians + rates with row ids and timestamps; ranked recipe names a winner with deciding numbers; limits/unscanned scope stated; claim instants labelled NIC, no invented claim age; `git status` shows only this studies file; full suite green.

Stand-down: `studies/git15-seat-claim-age-distribution-wave23-1214.md` did not exist before this round (checked 2026-12-14 in this worktree; studies/ holds the same-facet wave-6/7/8/12/17 files only). The wave-17 sibling (`f013951`, 17:58:21Z) landed after this row was filed (16:35:46Z) and is cited as in-tree corroboration at this run's refs, not as a probe input. Prior fills in flight are cited gap-only, not duplicated.

## Question

At the wave-23 probe (2026-12-14T16:30:22-27Z, this row's brief, tier B) the board reads claimed4 / todo44 / blocked13 and the three seats that emptied are git15, git19, git20. **How old are the claims those 4 seats hold, what shape does the claim-age distribution have, and what should a lead do per age band - when per-row claim instants are not readable in this clone?**

Sub-questions:

- (a) What claim-age distribution is measurable at all, given `burst/supervisor.py:102-106` drops note `at` and no board export exists (claim instants NIC)?
- (b) For the cohort that just left the claimed pool at the probe (git15, git19, git20), what were the ages at which claims resolved - bands, medians, fresh vs carried split?
- (c) Does that distribution change wave over wave (wave-6 -> wave-8 -> wave-12 -> wave-17 -> wave-23 probes), and where does the day's distribution sit by 16:30Z?
- (d) What sets the age a lead should chase: the claim's own age, the row's filing cohort, or the sweep cadence - and which pool (claimed vs todo) holds the lead's time now?
- (e) What is explicitly not measurable here and must not be invented?

## Prior work read (named, in this worktree at this run's refs)

| Source | What it already settles | Reused here |
|---|---|---|
| `studies/git18-seat-claim-age-distribution-wave17-1214.md` (landed `f013951` 17:58:21Z, 2026-12-14) | Wave-17 cohort n=2 (probe 14:30:27-29Z, claimed16/todo35/blocked13); four-probe band table with wave-12's binning corrected; 17 inter-batch gaps (core median 14.87 min, exceptions 29.97/45.07); hub brackets; probe-mix table | Direct predecessor wave (5th same-day probe); batch/metronome and probe-mix method; its numbered gaps are cited, not re-measured |
| `studies/git18-seat-claim-age-distribution-wave12-1214.md` (`df36bff`, 2026-12-14) | Wave-12 cohort n=10, probe 13:16:37Z (claimed41/todo9/blocked12); sweep-locked resolution law; its band table re-measured by wave-17 (C1 there) | Comparator via wave-17's corrected numbers |
| `studies/git18-seat-claim-age-distribution-wave8-1214.md` (`f46cf2c`, 2026-12-14) | Wave-8 cohort n=8, probe 12:16:44Z; per-row filed/age table | Comparator |
| `studies/git22-seat-claim-age-distribution-wave6-1214.md` (`b9a59e6`, 2026-12-14) | Wave-6 cohort n=13, probe 11:17Z; bands keyed to IDLE_S | Earliest same-day comparator |
| `studies/git15-seat-claim-age-distribution-wave7-1214.md` (`ea1dd49`, 16:28:13Z, 2026-12-14) | Wave-7 study from this seat; its row `t_2612141213426e949f` landed inside this row's wave-23 sweep | Same-seat lineage; its row is a member of this row's cohort and its mis-decode is corrected here (F6) |
| `studies/git29-seat-wave6-pace-1214.md`, `studies/git2-refill-claim-latency-wave6-1214.md` (2026-12-14) | Wave-6 probe 11:17Z; filed->landed as an upper bound on claim latency; refill lag 5.10-9.13 min | Probe definitions, bound discipline, refill-lag comparators |
| `studies/git29-seat-wave18-pace-1214.md` (`4ad3eac`, 2026-12-14) | Afternoon batches B01-B12, 11-gap metronome 14.40-15.12 median 14.82, hub-lead 111-114 s | Metronome's origin reading, cited gap-only |
| `burst/supervisor.py:32-38` (re-read 2026-12-14) | `IDLE_S = 20*60`, `NAP_S = 60`, `AGENT_S = 60*60`, `LIST_STATUS`, `CLAIM_STATUS = ('todo','open')` | Band edge at 20 min; claimable vocabulary; no new cap invented |
| `burst/supervisor.py:102-106` (re-read 2026-12-14) | `notes_of` returns `by`/`note` and drops the event `at` | Why claim instants are NIC |
| `superleader/status.py:22-23` (re-read 2026-12-14) | `_TIME_KEYS` includes `claimed_at` | The vocabulary exists but no row in this clone carries it |
| `superleader/fleet_waiting.py:24-31` (re-read 2026-12-14) | 30-minute READY-wait default | Band-1 vocabulary |

## Method

**Row sets** (all times UTC, 2026-12-14):

- **W23 emptying cohort (primary, n=3):** exactly the 3 seats the brief names as landing at 16:30:22-27Z - git15, git19, git20. Each has exactly one wave-23 commit, measured this run (tier C): git19 `05bdeab` 16:28:12Z, git15 `ea1dd49` 16:28:13Z, git20 `47b2308` 16:28:15Z. This is the only cohort whose claims were still held at the probe instant and whose resolution is dated in this clone.
- **Open-at-probe rows with observed post-probe resolutions (n=4):** rows unlanded at 16:30:22Z that committed later, so provably open at the probe: git16 `t_2612141213441df426` (`e5a39cc` 16:43:40Z), git6 `t_261214122253aaa8c1` (`f1e3b3c` 16:58:34Z), git5 `t_261214122253c477cb` (`78cfe80` 17:58:20Z), git18 `t_2612141440358ee9f0` (`f013951` 17:58:21Z).
- **Still-open rows with branch evidence (n=2):** rows carrying an `origin/burst/*` ref whose id appears in no commit subject (2278 landed ids read from `git log --all`): `t_261214065620e3ecc9` (filed 06:56:20Z) and `t_2612140656397dfc60` (filed 06:56:39Z). Both are from the 06:56Z fill; of its 10 branch-carrying rows, 8 have landed.
- **Post-probe fills (left edge):** this row `t_2612141635468ee333` filed 16:35:46Z and `t_2612141706081147ff` filed 17:06:08Z (git6's wave-25 study, landed `9243f0c` 17:58:23Z); feed `bc4c772` 17:08:42Z ("1 planned briefs filed as board rows, 0 dropped").

**Time fields.** Row age at probe = probe instant minus the row's filed instant (tier D decode). Claim instant is NIC, and a claim follows filing, so **row age is an upper bound on claim age** - quoted as a bound, never as a claim-age point (the three-clock trap). Probe instant = the hub window start 16:30:22Z; ages at the window end (16:30:27Z) differ by <= 0.08 min and move no band. Resolution instant = the commit (tier C); hub-landed instants are tier B and lag commits, so age math is done on commits, not hub readings.

**Bands** (keyed to the board's own constants, no new cap): Band 0: age <= 20 min (`IDLE_S`, `burst/supervisor.py:32`); Band 1: 20-60 min (between IDLE_S and the 30-min READY-wait default, `superleader/fleet_waiting.py:24-31`); Band 2: 60-120 min (one agent turn, `AGENT_S`); Band 3: 120-180 min; Band 4: > 180 min. Cohort labels: **fresh** = filed inside the fill immediately preceding the resolving sweep; **carried** = filed at least one sweep earlier.

**Cohort split of the wave-23 three:** fresh 0, carried 3 - git19 filed 12:42:33Z (fill4-cycle399, 8 sweeps of the ~14.9 min metronome before its resolution), git15 12:13:42Z and git20 12:13:47Z (fill23-cycle396, ~17 sweeps before).

## Results

### Wave-23 cohort: ages at which claims resolved (n=3, probe 16:30:22Z)

| Seat | Row id | Filed (D) | Commit (C) | Filed->commit (min) | Age at probe (min) | Cohort |
|---|---|---|---|---:|---:|---|
| git19 | `t_261214124233bc7174` | 12:42:33 | 05bdeab 16:28:12 | 225.65 | **227.82** | carried |
| git15 | `t_2612141213426e949f` | 12:13:42 | ea1dd49 16:28:13 | 254.52 | **256.67** | carried |
| git20 | `t_261214121347a500d6` | 12:13:47 | 47b2308 16:28:15 | 254.47 | **256.58** | carried |

n=3: **median 256.58 min, mean 247.02 min, range 227.82-256.67 min**. Fresh 0/3 (0%); carried 3/3 (100%), carried median 256.58. All three claims left the pool inside one commit batch spanning **3 s** (16:28:12-15Z). Rates: 0/3 in any band below 180 min; 3/3 in Band 4.

### Age bands at each wave's own probe: emptying cohorts (n per wave)

| Band | W6 (n=13, 11:17:00Z) | W8 (n=8, 12:16:44Z) | W12 (n=10, 13:16:37Z) | W17 (n=2, 14:30:27-29Z) | **W23 (n=3, 16:30:22Z)** |
|---|---|---|---|---|---|
| <= 20 min (IDLE_S) | 0/13 | 0/8 | 4/10 - 13.60-13.68 | 0/2 | 0/3 |
| 20-60 min | 5/13 - 43.37-54.58 | 3/8 - 23.80-42.30 | 0/10 | 0/2 | 0/3 |
| 60-120 min | 0/13 | 0/8 | 4/10 - 78.10-113.30 | 2/2 - 69.68-100.32 | 0/3 |
| 120-180 min | 8/13 - 143.67-172.95 | 4/8 - 129.22-173.42 | 1/10 - 173.30 | 0/2 | 0/3 |
| > 180 min | 0/13 | 1/8 - 203.53 | 1/10 - 222.18 | 0/2 | **3/3 - 227.82-256.67** |
| median / range | 143.68 / 43.37-172.95 | 129.22 / 23.80-203.53 | 78.11 / 13.60-222.18 | 85.00 / 69.68-100.32 | **256.58 / 227.82-256.67** |
| fresh share | 5/13 (38%) | 3/8 (38%) | 4/10 (40%) | 0/2 (0%) | **0/3 (0%)** |

W6-W17 rows are the stable tier-B probes and tier-D filed stamps tabulated by the wave-6/8/12 studies with wave-12's binning corrected by wave-17 (C1 there); W23 is measured this run. The emptying cohort's median age is non-monotone across the day (143.68 -> 129.22 -> 78.11 -> 85.00 -> 256.58) and its band drifts from the middle (W17) to exclusively Band 4 (W23): the fresh share is 0/3 and no claim younger than 227.82 min left the pool at the wave-23 probe.

### The measurable slice of the 61 open rows at the probe (n=9 bounds)

All nine rows below were open at 16:30:22Z (the three emptied there; the others unlanded then, proven by later commits or by an unlanded ref). Their pool membership at the probe - claimed4 vs todo44 - is unscanned except for the three emptiers.

| Row | Filed (D) | Resolution (C) | Age at probe (min) | Status at this run's refs |
|---|---|---|---:|---|
| `t_261214065620e3ecc9` | 06:56:20 | unlanded | **574.03** | still open (branch evidence) |
| `t_2612140656397dfc60` | 06:56:39 | unlanded | **573.72** | still open (branch evidence) |
| `t_2612141213426e949f` (git15) | 12:13:42 | ea1dd49 16:28:13 | 256.67 | emptied at probe |
| `t_261214121347a500d6` (git20) | 12:13:47 | 47b2308 16:28:15 | 256.58 | emptied at probe |
| `t_2612141213441df426` (git16) | 12:13:44 | e5a39cc 16:43:40 | 256.63 | resolved +13.2 min after window end |
| `t_261214122253aaa8c1` (git6) | 12:22:53 | f1e3b3c 16:58:34 | 247.48 | resolved +28.1 min after window end |
| `t_261214122253c477cb` (git5) | 12:22:53 | 78cfe80 17:58:20 | 247.48 | resolved +87.9 min after window end |
| `t_2612141440358ee9f0` (git18) | 14:40:35 | f013951 17:58:21 | 109.78 | resolved +87.9 min after window end |
| `t_261214124233bc7174` (git19) | 12:42:33 | 05bdeab 16:28:12 | 227.82 | emptied at probe |

n=9: median 256.58 min, mean 282.30, range 109.78-574.03. Bands: Band 2 (60-120) 1/9 (109.78); Band 3 (120-180) 0/9; Band 4 (>180) 8/9. The other 52 open rows (44 todo plus the 13 blocked seats' rows, minus scanned overlaps) leave no in-clone trace and are unscanned.

### Probe mix and rates: the claimed pool inverted

| Probe | claimed | todo | blocked | open rows | slots (seats+doubles) | claimed share | claimed:todo |
|---|---:|---:|---:|---:|---:|---:|---:|
| wave-8 12:16:44Z | 31 | 14 | 12 | 62 | 60 | 50.0% | 2.2:1 |
| wave-12 13:16:37Z | 41 | 9 | 12 | 62 | 60 | 66.1% | 4.6:1 |
| wave-17 14:30:27-29Z | 16 | 35 | 13 | 64 | 64 | 25.0% | 1:2.2 |
| **wave-23 16:30:22-27Z** | **4** | **44** | **13** | **61** | **59** | **6.6%** | **1:11** |

All tier B (briefs); slots = 50 seats + doubled seats, per each brief's doubles list. At wave-23 the mix does **not** close: 4+44+13 = 61 rows vs 47 non-zero-open seats + 12 doubles = 59 slots, so at least 2 rows are unaccounted (some seats likely hold 3+ rows, or a blocked row sits on a zero-open seat - git19 appears in both blocked13 and zero-open). Rates: claimed 4/61 (6.6%), todo 44/61 (72.1%), blocked 13/61 (21.3%); the claimed pool is 1/11th of the claimable backlog it used to dominate at wave-12 (41/9).

### Sweep structure: the wave-23 batch is the tightest measured; the metronome's third exception

Wave-17's table already measures the 15:28Z (10 s span, 45.07 min gap), 15:43Z (8 s, 14.87), 16:13Z (10 s, 29.97), 16:28Z (**3 s, 14.67**), 16:43Z (0 s, 15.42) and 16:58Z (0 s, 14.90) batches; those rows are cited, not re-measured. This run adds the post-probe batch:

| Batch | Window (UTC) | Commits | Span | Gap from prev (min) | Seats / rows |
|---|---|---:|---:|---:|---|
| wave-23 | 16:28:12-15 | 3 | **3 s** | 14.67 | git19, git15, git20 - ages 225.65-254.52 min |
| 16:43Z | 16:43:40 | 1 | 0 s | 15.42 | git16 (`t_2612141213441df426`) |
| 16:58Z | 16:58:34 | 1 | 0 s | 14.90 | git6 (`t_261214122253aaa8c1`) |
| **17:58Z** | **17:58:20-23** | **3** | **3 s** | **59.77** | git5 (`t_261214122253c477cb`), git18 (`t_2612141440358ee9f0`), git6 (`t_2612141706081147ff`) |

- The wave-23 sweep's 3 s span is the tightest in the day's sequence (previously 1 s at wave-17, 0 s singles); ages 225.65-254.52 min resolved inside it, indifferent to age (sweep-locked law holds at n=3).
- The 16:58Z -> 17:58Z gap of 59.77 min is the third metronome exception (after 29.97 and 45.07 min) and the longest: the core 14.40-15.42 min median (n=15, wave-17) still holds, but a lead waiting on "the next sweep" near a long gap must budget two intervals.

### Commit->hub-land bracket (age math must convert clocks)

Wave-23, measured this run: window start 16:30:22Z minus last commit 16:28:12Z = **130 s**; window end 16:30:27Z minus first commit 16:28:15Z = **132 s**, so commit->hub-land is in **[130, 132] s** for wave 23 - the tightest bracket of the series: W17 [141,144] s, W18 [111,114] s, W12 recomputed [137,201] s, W8 [136,212] s.

### The age distribution's left edge is the refill lag, not zero

The probe's zero-open seats (git15, git19, git20) were refilled within minutes: this row filed 16:35:46Z, **5.32 min** after the window end - the fastest same-clock comparator in the series (wave-12 4.93 min, wave-6 5.10-9.13 min, wave-17 10.13 min). A second post-probe fill followed at 17:06:08Z (+35.68 min). So at the wave-23 probe the newest rows were minutes old at the left edge while the right edge held 06:56Z-fill rows older than 9.5 h.

## Findings

**F1. Claim age at a probe is bracketed, not readable: [refill lag, still-open bound].** Claim instants are NIC (`burst/supervisor.py:102-106`, re-read 2026-12-14), and a claim follows filing, so row age is an upper bound on claim age. The measured brackets at wave-23: youngest rows ~5.3 min old (refill lag), oldest open bound **574.03 min** (the two unlanded 06:56Z-fill rows). The claimed4's per-row ages inside that bracket are unscanned; any point claim age would be invented (exam class 4).

**F2. The emptying cohort is all-carried and all-Band-4 for the first time.** 3/3 claims resolved at 227.82-256.67 min (median 256.58), fresh share 0/3, zero rows in any band below 180 min. Across five same-day probes the emptying cohort's median is non-monotone (143.68 -> 129.22 -> 78.11 -> 85.00 -> 256.58 min): the day's distribution migrated into the middle bands by wave-17 and out to the carried tail again by wave-23, as the fill cadence left the 12:1x-12:4x block to resolve last.

**F3. Resolution is sweep-locked; age still never predicts stall.** All three carried claims (225.65-254.52 min) left the pool inside one 3 s commit batch, and the four open-at-probe rows resolved +13.2 to +87.9 min later, each with its own batch. The two oldest open rows (573.7-574.0 min) sit past every prior wave's resolved maximum (345.25 min, wave-17) and still show no stall signal that this clone can read - their resolution clock, not their age, is what a lead can watch.

**F4. The claimed pool inverted; the lead's time moved to the todo backlog.** claimed4/todo44/blocked13 = 61 rows; claimed share 6.6% (wave-12: 66.1%), claimed:todo 1:11 (wave-12: 4.6:1). Per-band claim chasing now has at most 4 rows to act on; the age-ranked work sits in the 44 todo rows, whose filed ages (oldest-first: the 06:56Z pair, then the 12:1x block) are decodable the same way.

**F5. The hub clock lags the commit clock by 1.8-3.4 min, every wave.** [130,132] s (wave-23, this run) vs [141,144] s (wave-17), [111,114] s (wave-18), [137,201] s (wave-12 recomputed), [136,212] s (wave-8). At 20-60 min bands this is immaterial; at audit resolution it is the difference between quoting a hub landing and quoting when the work committed.

**F6. The wave-7 file mis-decodes the row that landed in this cohort.** `studies/git15-seat-claim-age-distribution-wave7-1214.md` prints its own row `t_2612141213426e949f` as filed 2026-12-14T12:01:21Z; the prefix decodes to **12:13:42Z**, cross-checked against its eight fill23-cycle396 siblings filed 12:13:40-12:13:55Z. The true decode places the row after the wave-7 probe window (~12:01Z), so the wave-7 file's derived cohort ages for it are superseded by this run's tier-C/tier-D measurement (256.67 min at the wave-23 probe).

## Ranked recipe: reading the wave-23 board (first = do first)

Weights follow the house pattern: deciding numbers, not scores, carry the ranking; latency saved 0.40, cost/risk 0.25, measurability 0.20, board load 0.15.

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read the probe mix before the age bands: when claimed/todo inverts, the claimed-side band rules are near-inert and the age-ranked work moves to the todo backlog, oldest-first - keep wave-17's metronome reap (a claim only after it outlives its cohort's leg by one interval, 14.4-15.4 min) for the few claims, and never reap on an age threshold.** | claimed4/todo44 = 6.6%/72.1% of 61 open rows, ratio 1:11 (wave-12 was 41/9, 4.6:1); 0/3 emptying claims under 227.82 min; oldest open bounds 573.72-574.03 min vs 345.25 max resolved; the two oldest rows still open. |
| 2 | **Budget two metronome intervals near a long gap; the 17:58Z batch is the third exception.** | Core gaps 14.40-15.42 min (median 14.87, n=15); exceptions 29.97, 45.07 and now 59.77 min (16:58Z->17:58Z). |
| 3 | **Convert hub readings to commit instants before any age math, using each wave's own bracket; never quote a hub-landed time as the row's resolution instant.** | Wave-23 [130,132] s (this run); W17 [141,144]; W18 [111,114]; W12 [137,201]; W8 [136,212]. |
| 4 | **On doubled seats read the seat's max row age, not the claim's age: the second row ages unclaimed behind the claim.** | 12 doubled seats at wave-23 (tier B): git1,2,9,10,13,14,16,21,24,27,40,42; the mix's 2-row shortfall (61 vs 59 slots) is unscanned. |
| 5 (REJECTED) | **Quote per-row claim ages, or a claimed4 age distribution, from filed ages alone.** | Claim instants are NIC (`burst/supervisor.py:102-106`; `superleader/status.py:22-23` defines `claimed_at` but no clone row carries it). A point claim age would be invented - exam class 4. |
| 6 (REJECTED) | **Reap a claim at a fixed age cap (e.g. 20 min from IDLE_S).** | IDLE_S ends an idle seat with no workable row (`burst/supervisor.py:32`), not a claimed row; claims resolved at 227.82-256.67 min inside their 3 s sweep and 573.7-min rows are precisely what a cap would reap mid-flight - exam class 11. |

**Falsifier.** The winner is refuted if, at the next probe with >= 3 emptied seats, (a) the emptying cohort holds a fresh claim (filed in the fill immediately preceding its sweep) resolving under 60 min, or (b) a Band-4 claim open at that probe resolves without first sitting one metronome interval, or (c) the claimed/todo ratio returns above 1:2 while the emptying cohort's median stays above 180 min. Rescore before the next wave; do not re-word the prediction to fit.

## Limits / unscanned scope (stated honestly)

- **L1. Claim instants are NIC.** `burst/supervisor.py:102-106` drops the note event `at` (re-read 2026-12-14); no board export, no JSONL (`.superleader/` absent). Every age in this file is probe-minus-filed or filed->commit - an upper bound on claim age. The claimed4's per-row claim ages, claim->commit legs for carried rows, and SEEN/READY instants are unscanned. A 256-min-old row may have been claimed for 20 minutes; this file never says otherwise.
- **L2. Clock tiers.** Hub window and probe counts are tier B (this row's brief); commits are tier C measured this run; filed instants are tier D row-id decodes. Ages at the window start vs end differ by <= 0.08 min and move no band.
- **L3. Refs advanced live during this session.** `origin/main` moved from `bc4c772` (17:08:42Z) to `9243f0c` (17:58:23Z) while this file was written; the four post-probe resolutions and the 17:58Z batch are readings "as of 9243f0c", and the still-open pair is a reading of the ref set at the same instant - both are snapshots, not stable anchors.
- **L4. Branch evidence is a sample, not the roster.** An unlanded `origin/burst/*` ref proves a row had work-in-progress and no landing; it says nothing about its status (claimed vs todo) and 52 of the 61 open rows leave no branch at all. Whether the two still-open 06:56Z rows are among the claimed4 is unscanned.
- **L5. n=3 (emptying cohort), n=9 (measurable open bounds), one probe.** Medians, shares and brackets describe these rows; they are not fleet rates. The five-probe comparison rests on five briefs' tier-B counts, each a single instant.
- **L6. The probe mix does not close.** 61 rows vs 59 slots; at least 2 rows unaccounted; git19 appears in both blocked13 and zero-open, so blocked rows vs blocked seat escapes is unresolved in-clone.
- **L7. The wave-7 sibling's mis-decode is corrected here, not edited there.** `studies/git15-seat-claim-age-distribution-wave7-1214.md` stands as filed (cite, do not edit); its row is measured in this file's cohort table instead.
- **L8. Not duplicated.** Wave-17 (metronome through 16:58Z, corrected band table, probe-mix table), wave-18 pace, wave-6/8/12 claim-age studies, refill claim latency, blocked-seat recovery, verdict ordering and cycle-time siblings are cited gap-only. This file's gap is the wave-23 probe: its inversion to claimed4/todo44, its all-carried Band-4 emptying cohort, its still-open 06:56Z pair, its [130,132] s hub bracket and its post-16:58Z batch.
- **L9. No code, no keys, no account ids were touched.** One new markdown file only; the harness-injected `opencode.json` edit present at session start is restored before the commit and never staged.

## Sources (reference date 2026-12-14; tool sources within 60 d, method within 2 y)

| # | Source | Date | Identifier / location | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill3 cycle422, row `t_2612141635468ee333`) | 2026-12-14 | tier B | Probe window 16:30:22-27Z, claimed4/todo44/blocked13, 12 doubles, zero-open git15/19/20, blocked13 set, landed >=1774 (3 new since 16:26:01Z) |
| S2 | `git log` measured this run (tier C) | 2026-12-14 | commits 05bdeab 16:28:12Z, ea1dd49 16:28:13Z, 47b2308 16:28:15Z, e5a39cc 16:43:40Z, f1e3b3c 16:58:34Z, 78cfe80 17:58:20Z, f013951 17:58:21Z, 9243f0c 17:58:23Z, bc4c772 17:08:42Z | Wave-23 cohort commits, post-probe resolutions, 17:58Z batch, feed |
| S3 | `origin/burst/*` refs read this run | 2026-12-14 | 161 branches; 2278 landed ids from commit subjects; 2 unlanded | Still-open rows `t_261214065620e3ecc9`, `t_2612140656397dfc60` |
| S4 | Row-id decode (first 12 digits after `t_`, YYMMDDHHMMSS UTC) | 2026-12-14 | tier D | Filed instants for all rows named (this row 16:35:46Z; git15's row 12:13:42Z corrected) |
| S5 | `studies/git18-seat-claim-age-distribution-wave17-1214.md` (landed `f013951` 17:58:21Z) | 2026-12-14 | in tree at this run's refs | W17 cohort, four-probe band table (W12 corrected), metronome 14.40-15.42 with exceptions 29.97/45.07, brackets, probe-mix method |
| S6 | `studies/git18-seat-claim-age-distribution-wave12-1214.md` | 2026-12-14 | in tree | W12 cohort n=10, sweep-locked law, falsifier form |
| S7 | `studies/git18-seat-claim-age-distribution-wave8-1214.md` | 2026-12-14 | in tree | W8 cohort n=8, probe 12:16:44Z |
| S8 | `studies/git22-seat-claim-age-distribution-wave6-1214.md` | 2026-12-14 | in tree | W6 cohort n=13, probe 11:17Z |
| S9 | `studies/git15-seat-claim-age-distribution-wave7-1214.md` (landed `ea1dd49` 16:28:13Z) | 2026-12-14 | in tree | Same-seat lineage; mis-decode corrected (F6); its row is a cohort member |
| S10 | `studies/git29-seat-wave18-pace-1214.md` (landed `4ad3eac` 15:28:16Z) | 2026-12-14 | in tree | Metronome origin (11 gaps, median 14.82), hub-lead 111-114 s |
| S11 | `studies/git29-seat-wave6-pace-1214.md` | 2026-12-14 | in tree | Wave-6 probe definitions, bound discipline |
| S12 | `studies/git2-refill-claim-latency-wave6-1214.md` | 2026-12-14 | in tree | Refill-lag comparators 5.10-9.13 min; filed->landed upper bound |
| S13 | `burst/supervisor.py:32-38` | 2026-12-14 | in tree (read this run) | IDLE_S = 20 min, AGENT_S = 60 min, LIST_STATUS, CLAIM_STATUS |
| S14 | `burst/supervisor.py:102-106` | 2026-12-14 | in tree (read this run) | `notes_of` drops `at`: claim instants NIC |
| S15 | `superleader/status.py:22-23` | 2026-12-14 | in tree (read this run) | `_TIME_KEYS` includes `claimed_at` - vocabulary exists, no row carries it |
| S16 | `superleader/fleet_waiting.py:24-31` | 2026-12-14 | in tree (read this run) | 30-minute READY-wait default (Band-1 vocabulary) |

In-threshold tally: 16 dated source rows, all 2026-12-14 (tool rows within 60 days); method sources within 2 years.

## Check lines

- Brief CHECK: `test -f studies/git15-seat-claim-age-distribution-wave23-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-seat-claim-age-distribution-wave23-1214.md) -ge 5 && python3 -m pytest -q` -> expected exit 0.
- Freshness: `python3 tools/study_freshness_check.py studies/git15-seat-claim-age-distribution-wave23-1214.md --today 2026-12-14` -> expected exit 0, no STALE line.
- Scope: `git status --porcelain` shows only `studies/git15-seat-claim-age-distribution-wave23-1214.md` added (the harness-injected `opencode.json` edit is restored, never staged or committed).

## READY

READY burst/t_2612141635468ee333 <sha to be filled by the lander after the content commit>

(CHECK outputs recorded by the checker run; full suite pass count pasted on the RESULT line.)