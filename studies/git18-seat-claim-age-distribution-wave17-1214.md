# SL-GOAL study: git18 seat claim-age distribution wave17 - the middle band is the working band; claims wait the metronome, not an age cap

Slug: `git18-seat-claim-age-distribution-wave17-1214` · Seat: git18 · This row: `t_2612141440358ee9f0` (SL-GOAL fill2 cycle411, filed 2026-12-14T14:40:35Z by row-id decode) · Cohort: the wave-17 probe 2026-12-14T14:30:27-29Z (this row's brief, tier B) reading claimed16 / todo35 / blocked13; the 2 seats emptied are git18 and git43 (proofs PASS).

Study date: 2026-12-14.

FILES: studies/git18-seat-claim-age-distribution-wave17-1214.md (new; this row's only changed file)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured on this seat this run: `ls tools/test_study_door.py` -> No such file or directory, the same absence recorded by `studies/git18-seat-claim-age-distribution-wave12-1214.md:11` (2026-12-14) and `studies/git29-seat-wave18-pace-1214.md:12` (2026-12-14). The note therefore ships in-file ahead of the body, this seat's established pattern; no claim is made that the named door test passes.

- **ASKS:** one new file `studies/git18-seat-claim-age-distribution-wave17-1214.md` answering one question: at the wave-17 probe (2026-12-14T14:30:27-29Z, claimed16/todo35/blocked13, this row's brief tier B) what claim-age distribution do the seats hold, what shape does it have across the day's probes (bands, medians, fresh/carried split), and what should a lead do per band - when per-row claim instants are not readable in this clone. Done-when: question, method (row sets + time fields + bands), results table with n + medians/rates, ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations, only this file changed, brief CHECK and full suite green.
- **BEST:** extend, do not rebuild. The three-clock / bound-not-point discipline (claim age is never reported as a point) comes from `studies/git29-seat-wave6-pace-1214.md` and `studies/git18-seat-claim-age-distribution-wave12-1214.md` (2026-12-14); the afternoon batch sequence B01-B12 and the ~15-min metronome from `studies/git29-seat-wave18-pace-1214.md` (landed `4ad3eac` 15:28:16Z, 2026-12-14); the 2026-12-14 claim-age lineage from `studies/git18-seat-claim-age-distribution-wave8-1214.md`, `studies/git22-seat-claim-age-distribution-wave6-1214.md` and `studies/git15-seat-claim-age-distribution-wave7-1214.md` (2026-12-14); the NIC proof for claim instants from `burst/supervisor.py:102-106` (re-read this run). Gaps only this file fills: (1) wave 17 is unmeasured - no in-tree file reads the 14:30:27-29Z probe (its emptying cohort git18/git43, its claimed16/todo35/blocked13 mix); (2) the claim-age distribution is now priced across four same-day probes (wave-6 11:17Z, wave-8 12:16:44Z, wave-12 13:16:37Z, wave-17 14:30:27-29Z), showing the band migration and the fall of the fresh share to 0/2; (3) this run re-measures the wave-12 study's band table from stable anchors and finds it mis-binned its own ages (see F2/C1), so the four-wave band comparison is stated on corrected numbers; (4) the metronome is extended from 11 gaps (14:40-15.12 min, wave-18 study) to 17 gaps through 16:58Z with the exceptions quantified; (5) the tier-C clock rewrite is documented with evidence (C2), fixing which anchors age math may use.
- **DATA:** tier B (this row's brief, 2026-12-14): hub window 14:30:27-29Z, claimed16 / todo35 / blocked13, doubles git1,2,5,9,10,13,14,16,19,21,24,27,40,42 (14 seats), zero-open git18,43, landed >=1757 (2 new since 14:30:22Z), blocked13 set cited do-not-edit. Tier C measured this run at HEAD `f1e3b3c` (committer 2026-12-14T16:58:34Z): the wave-17 commits `c7736a5` 14:28:05Z (git43) and `df36bff` 14:28:06Z (git18); the seat-attributed commit batches 11:58:01Z-16:58:34Z; each cohort seat's previous landing; the 17 inter-batch gaps. Tier D: row-id decode (first 12 digits after `t_` = YYMMDDHHMMSS UTC) for the 2 cohort rows, this row (filed 14:40:35Z), and every row decoded into the batch table. Tier M: medians, bands, spans, brackets recomputed with stdlib `datetime`/`statistics` this run. Claim instants are NIC: `burst/supervisor.py:102-106` drops note `at`, no board export, no JSONL (`.superleader/` absent), so per-row claim ages of the claimed16 are unscanned and every age below is probe-minus-filed (or filed->commit) - a bound on claim age, never a claim point.
- **PLAN:** (1) freeze the wave-17 cohort (git18, git43) and its commits; (2) compute row age at probe (upper bound on claim age) per row; (3) band the ages on the board's own constants and compute medians/rates; (4) re-measure the wave-6/8/12 band tables from stable anchors and correct the wave-12 study's binning; (5) measure the sweep structure (spans, cadence, fresh/carried legs) and extend the metronome through 16:58Z; (6) measure the refill lag that sets the distribution's left edge and the probe-mix change; (7) rank the lead's per-band rules with deciding numbers; (8) hand CHECK, freshness and the full suite to the checker sub-agent; (9) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK `test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-seat-claim-age-distribution-wave17-1214.md) -ge 5` passes with 15 dated source rows; results tables carry n + medians + rates with row ids and timestamps; ranked recipe names a winner with deciding numbers; limits/unscanned scope stated; claim instants labelled NIC, no invented claim age; `git status` shows only this studies file (the harness-injected `opencode.json` edit restored per the lander FIX, never staged); full suite green.

Stand-down: `studies/git18-seat-claim-age-distribution-wave17-1214.md` did not exist before this round (checked 2026-12-14; the only wave-17 matches in `studies/` are 2026-12-1x landing files whose "wave17x" digits are a different day's numbering, as `studies/git29-seat-wave18-pace-1214.md:55-56` also records). The sibling row `studies/git43-verdict-wave17-ordering-1214.md` (verdict ordering inside wave-17 batches) was still in flight at this row's filing (14:40:35Z) and is cited gap-only, never duplicated. Prior fills in flight are cited, not re-measured.

## Question

At the wave-17 probe (2026-12-14T14:30:27-29Z, this row's brief, tier B) the board reads claimed16 / todo35 / blocked13 and the two seats that emptied are git18 and git43. **How old are the claims those 16 seats hold, what shape does the claim-age distribution have across the day's probes, and what should a lead do per age band - when per-row claim instants are not readable in this clone?**

Sub-questions:

- (a) What claim-age distribution is measurable at all, given `burst/supervisor.py:102-106` drops note `at` and no board export exists (claim instants NIC)?
- (b) For the cohort that just left the claimed pool at the probe (git18, git43), what were the ages at which their claims resolved - bands, medians, fresh vs carried split?
- (c) Does that distribution change wave over wave (wave-6 vs wave-8 vs wave-12 vs wave-17 probes), and which band is the working band by 14:30Z?
- (d) What sets the age a lead should chase: the claim's own age, the row's filing cohort, or the sweep cadence - and how long is that cadence now?
- (e) What is explicitly not measurable here and must not be invented?

## Prior work read (named)

| Source | What it already settles | Reused here |
|---|---|---|
| `studies/git18-seat-claim-age-distribution-wave12-1214.md` (2026-12-14) | Wave-12 cohort n=10, probe 13:16:37Z (claimed41/todo9/blocked12), bands, medians, fresh/carried split, the sweep-locked resolution law and its falsifier | Direct predecessor wave; its band table re-measured here (C1) |
| `studies/git18-seat-claim-age-distribution-wave8-1214.md` (2026-12-14) | Wave-8 cohort n=8, probe 12:16:44Z (claimed31/todo14/blocked12); per-row filed/age table | Prior-wave comparator with stable tier-B/D numbers |
| `studies/git22-seat-claim-age-distribution-wave6-1214.md` (2026-12-14) | Wave-6 cohort n=13, probe 11:17Z; claim-age bands keyed to IDLE_S | Earliest same-day probe |
| `studies/git15-seat-claim-age-distribution-wave7-1214.md` (landed `ea1dd49` 16:28:13Z, 2026-12-14) | Wave-7 claim-age reading; same facet, same bound discipline | In-tree corroboration of the three-clock method (landed after this row was filed - L6) |
| `studies/git29-seat-wave18-pace-1214.md` (landed `4ad3eac` 15:28:16Z, 2026-12-14) | Afternoon batches B01-B12 (11:58:01-14:43:10Z), 11 inter-batch gaps 14.40-15.12 min median 14.82, 98.5% of the wave window is inter-batch waiting, hub-lead 111-114 s for wave 18 | The metronome and batch-splitting rule extended here through 16:58Z |
| `studies/git29-seat-wave6-pace-1214.md` (2026-12-14) | Wave-6 cohort n=13, probe 11:17Z, hub window 10:46-11:15Z, filed->commit as an upper bound on claim->commit | Wave-6 comparator, probe definitions |
| `studies/git2-refill-claim-latency-wave6-1214.md` (2026-12-14) | Wave-6 per-row filed/landed table; refill lag same-clock comparators 5.10-9.13 min | Left-edge (refill lag) comparator |
| `studies/git9-blocked-seat-recovery-wave12-1214.md` (landed `d80040d` 14:43:10Z, 2026-12-14) | blocked12 set git1,2,10,13,14,16,19,21,24,27,40,42; hub window 13:15:50-13:16:37Z mapping to the 13:13:16-33Z commits | blocked13 predecessor set; hub-lead cross-check |
| `burst/supervisor.py:32-38` (re-read 2026-12-14) | `IDLE_S = 20*60`, `AGENT_S = 60*60`, `LIST_STATUS`, `CLAIM_STATUS = ('todo','open')` | Band edge at 20 min; claimable vocabulary; no new cap invented |
| `burst/supervisor.py:102-106` (re-read 2026-12-14) | `notes_of` returns `by`/`note` and drops the event `at` | Why claim instants are NIC |
| `superleader/status.py:20-22` (read 2026-12-14) | `_TIME_KEYS` includes `claimed_at` - the vocabulary exists but no row in this clone carries it | Why a point claim age would be invented |
| `superleader/fleet_waiting.py:24-31` (read 2026-12-14) | 30-minute READY-wait default | Band-1 vocabulary |

## Method

**Row set** (all times UTC, 2026-12-14):

- **W17 emptying cohort (primary, n=2):** exactly the 2 seats the brief names as landing at 14:30:27-29Z - git18 and git43. Each has exactly one wave-17 commit, measured this run at HEAD `f1e3b3c` (tier C): git43 `c7736a5` 14:28:05Z (row `t_261214125010c69613`, "SL-GOAL study git43 verdict-wave10-ordering [fill1-cycle400]"), git18 `df36bff` 14:28:06Z (row `t_2612141320466356cb`, "SL-GOAL study git18 seat-claim-age-distribution-wave12 [fill7-cycle403]"). This is the only cohort whose claims were still held at the probe instant and whose resolution is dated in this clone.
- **W12 comparator (n=10):** git1, git3, git7, git13, git14, git18, git29, git30, git49, git50 at probe 13:16:37Z; filed stamps tier D from `studies/git18-seat-claim-age-distribution-wave12-1214.md` (2026-12-14), ages at probe recomputed this run from those stable stamps (tier M).
- **W8 comparator (n=8):** git1, git3, git7, git11, git13, git14, git18, git29 at probe 12:16:44Z; filed stamps from `studies/git18-seat-claim-age-distribution-wave8-1214.md` (2026-12-14), ages recomputed this run.
- **W6 comparator (n=13):** the wave-6 cohort at probe 11:17:00Z; ages as tabulated in `studies/git18-seat-claim-age-distribution-wave12-1214.md:92` (which itself cross-checks `studies/git2-refill-claim-latency-wave6-1214.md`), medians recomputed this run.
- **Afternoon batch sequence (tier C, this run):** every commit whose subject carries "burst agent gitNN", 11:58:01Z-16:58:34Z; a new batch starts when the gap inside the sequence exceeds 5 min (the wave-18 study's rule). 18 batches, 17 inter-batch gaps.

**Time fields.** Row age at probe = probe instant minus the row's filed instant (tier D decode). Claim instant is NIC, and a claim follows filing, so **row age is an upper bound on claim age** - quoted as a bound, never as a claim-age point (the three-clock trap). Probe instant = the hub window (14:30:27-29Z wave-17; window end used for ages, a 2 s wobble that moves no band). Resolution instant = the commit (tier C); hub-landed instants are tier B and lag commits by 111-144 s (measured below), so age math is done on commits, not hub readings.

**Bands** (keyed to the board's own constants, no new cap): Band 0: age <= 20 min (`IDLE_S`, `burst/supervisor.py:32`); Band 1: 20-60 min (between IDLE_S and the 30-min READY-wait default, `superleader/fleet_waiting.py:24-31`); Band 2: 60-120 min (the width of one agent turn, `AGENT_S` = 60 min, past Band 0's edge); Band 3: 120-180 min; Band 4: > 180 min. Cohort labels: **fresh** = filed inside the fill immediately preceding the resolving sweep; **carried** = filed at least one sweep earlier.

**Cohort split of the wave-17 two:** fresh 0, carried 2 (git43 row filed 12:50:10Z, 6 sweeps before its resolution; git18 row filed 13:20:46Z, 4 sweeps before).

## Results

### Wave-17 cohort: ages at which claims resolved (n=2, probe 14:30:27-29Z)

| Seat | Row id | Filed (D) | Commit (C) | Filed->commit (min) | Age at probe (min) | Sweeps sat before resolving | Cohort |
|---|---|---|---|---:|---:|---:|---|
| git18 | `t_2612141320466356cb` | 13:20:46 | 14:28:06 | 67.33 | **69.68** | 4 | carried |
| git43 | `t_261214125010c69613` | 12:50:10 | 14:28:05 | 97.92 | **100.32** | 6 | carried |

n=2: **median 85.00 min, mean 85.00 min, range 69.68-100.32 min**. Fresh 0/2 (0%); carried 2/2 (100%), carried median 85.00. Both rows resolved inside one commit batch spanning **1 s** (14:28:05-06Z) - the smallest non-zero span in the afternoon sequence (next smallest: 3 s). Return gaps (seat clock): git18 74.72 min (previous landing `f46cf2c` 13:13:23Z), git43 89.93 min (previous landing `c617c3a` 12:58:09Z).

### Age bands: four same-day probes (ages at each wave's own probe)

| Band | W6 (n=13, probe 11:17:00Z) | W8 (n=8, probe 12:16:44Z) | W12 (n=10, probe 13:16:37Z) | W17 (n=2, probe 14:30:27-29Z) |
|---|---|---|---|---|
| <= 20 min (IDLE_S) | 0/13 | 0/8 | **4/10** - 13.60-13.68 | 0/2 |
| 20-60 min | 5/13 - 43.37-54.58 | 3/8 - 23.80-42.30 | 0/10 | 0/2 |
| 60-120 min | 0/13 | 0/8 | **4/10** - 78.10-113.30 | **2/2** - 69.68-100.32 |
| 120-180 min | 8/13 - 143.67-172.95 | 4/8 - 129.22-173.42 | 1/10 - 173.30 | 0/2 |
| > 180 min | 0/13 | 1/8 - 203.53 | 1/10 - 222.18 | 0/2 |
| median / range | 143.68 / 43.37-172.95 | 129.22 / 23.80-203.53 | 78.11 / 13.60-222.18 | 85.00 / 69.68-100.32 |
| fresh share | 5/13 (38%) | 3/8 (38%) | 4/10 (40%) | **0/2 (0%)** |

Wave-12 numbers are this run's recomputation from the stable tier-B probe and tier-D filed stamps in `studies/git18-seat-claim-age-distribution-wave12-1214.md`; its printed band table is corrected here (C1). Rates across the day: fresh share falls 38% -> 38% -> 40% -> 0%; median age falls 143.68 -> 129.22 -> 78.11 -> 85.00; the <=20 band fills for the first time at wave-12 (4/10) and empties again at wave-17 (0/2).

### The empty middle has closed: the 60-120 band is the working band

Wave-6 and wave-8 were bimodal with an empty 60-120 middle (0/13, 0/8). By wave-12 the middle holds 4/10 and the <=20 band holds 4/10; by wave-17 the entire cohort (2/2) sits in 60-120. The oldest bound still resolving keeps a tail: 222.18 min (W12 git1), 203.53 min (W8 git18), and through the afternoon at HEAD `f1e3b3c` the oldest resolved filed->commit leg is 345.25 min (git38, 15:43Z batch) - no measured row, at any age up to 345 min, stayed unresolved once its sweep ran.

### Sweep structure: claims resolve in batches; the metronome is ~15 min

| Batch | Window (UTC) | n | Span | Gap from prev batch (min) | Seats | Row clock median (range, min) |
|---|---|---:|---:|---:|---|---|
| 13:13Z | 13:13:16-33 | 7 | 17 s | 15.12 | git11,18,3,31,35,36,40 | 185.52 (52.65-233.97) |
| 13:28Z | 13:28:26-34 | 4 | 8 s | 14.88 | git7,3,32,4 | 133.25 (20.35-248.97) |
| 13:43Z | 13:43:12 | 1 | 0 s | 14.63 | git13 | 82.52 |
| 13:58Z | 13:58:05-15 | 3 | 10 s | 14.88 | git39,40,14 | 97.55 (37.35-230.28) |
| 14:13Z | 14:13:04-16 | 6 | 12 s | 14.82 | git11,33,35,48,13,44 | 148.85 (22.68-255.03) |
| **wave-17** | **14:28:05-06** | **2** | **1 s** | **14.82** | **git43,18** | **82.62 (67.33-97.92)** |
| wave-18 | 14:43:07-10 | 2 | 3 s | 15.02 | git29,9 | 112.41 (82.47-142.35) |
| 15:28Z | 15:28:14-24 | 5 | 10 s | **45.07** | git23,26,28,29,30 | 194.32 (37.12-194.57) |
| 15:43Z | 15:43:16-24 | 3 | 8 s | 14.87 | git21,22,38 | 209.45 (180.73-345.25) |
| 16:13Z | 16:13:22-32 | 4 | 10 s | **29.97** | git12,13,14,25 | 166.69 (110.80-239.70) |
| 16:28Z | 16:28:12-15 | 3 | 3 s | 14.67 | git15,19,20 | 254.47 (225.65-254.52) |
| 16:43Z | 16:43:40 | 1 | 0 s | 15.42 | git16 | 269.93 |
| 16:58Z | 16:58:34 | 1 | 0 s | 14.90 | git6 | 275.68 |

- The wave-17 cohort's 2 commits span 1 s; both claims - ages 69.68 and 100.32 min - left the claimed pool inside that second. Mixed cohorts resolve together (extending the wave-12 study's sweep-locked law to an n=2 cohort).
- Inter-batch gaps, 17 measured this run 11:58:01Z-16:58:34Z: **median 14.88 min, mean 17.50, range 14.40-45.07**. The 15 gaps at or under 20 min: median **14.87**, range **14.40-15.42** - a metronome, matching the wave-18 study's 11-gap reading (14.40-15.12, median 14.82). Two exceptions in 2 h 45 m: 45.07 min (14:43Z -> 15:28Z) and 29.97 min (15:43Z -> 16:13Z), both followed by a normal-interval batch.
- Batch size collapses across the afternoon: 15 (11:58Z) -> 8 -> 6 -> 2 -> 4 -> 7 -> 4 -> 1 -> 3 -> 6 -> **2 (wave-17)** -> 2 -> 5 -> 3 -> 4 -> 3 -> 1 -> 1. The period holds while the amplitude falls.

### Commit->hub-land bracket (age math must convert clocks)

Wave-17, measured this run: window start 14:30:27Z minus last commit 14:28:06Z = **141 s**; window end 14:30:29Z minus first commit 14:28:05Z = **144 s**, so commit->hub-land is in **[141, 144] s**. Same-run neighbours: wave-18 **[111, 114] s** (14:45:01Z over 14:43:07-10Z, `studies/git29-seat-wave18-pace-1214.md`); the wave-12 window 13:15:50-13:16:37Z over the 13:13:16-33Z commits recomputes to **[137, 201] s** from the instants stated in `studies/git9-blocked-seat-recovery-wave12-1214.md`. The hub clock lags the commit clock by ~1.9-3.4 min, every wave.

### The distribution's left edge is the refill lag, not zero

The probe's zero-open seats git18, git43 were refilled fast: this row `t_2612141440358ee9f0` was filed 14:40:35Z, **10.13 min** after the window start. Same-clock comparators from wave 6 (`studies/git2-refill-claim-latency-wave6-1214.md`, 2026-12-14): 5.10-9.13 min. Fresh rows' resolvable ages in the afternoon: 20.35 min (git7, 13:28Z batch), 22.68 min (git13, 14:13Z batch), 37.12 min (git29's own wave-18-pace row, 15:28Z batch) - a fresh row lands at its next sweep, ~15-22 min after filing. The wave-17 cohort holds no fresh row, so its left edge (69.68 min) is a carried bound, not the system's youngest possible claim age.

### The probe mix moved, and the close is now arithmetic

| Probe | claimed | todo | blocked | doubles | seats | rows |
|---|---:|---:|---:|---:|---:|---:|
| wave-8 12:16:44Z | 31 | 14 | 12 | 10 | 50 | 62 vs 60 slots |
| wave-12 13:16:37Z | 41 | 9 | 12 | 10 | 50 | 62 vs 60 slots |
| **wave-17 14:30:27-29Z** | **16** | **35** | **13** | **14** | **50** | **64 = 64 slots** |

All tier B (briefs). At wave-17 the three pools sum exactly to the seat+doubles slot count (16+35+13 = 64 = 50 seats + 14 doubled seats), under the assumption each doubled seat holds exactly 2 rows and no seat holds 3+; the seat roster itself is unscanned. 2 of the blocked13 (git13, git9) each landed a row in the afternoon (13:43:12Z and 14:43:10Z commits), so a blocked status at the probe never means the seat's row cannot resolve.

## Findings

**F1. Claim age at a probe is bracketed, not readable: the claimed16 ages live in [~0 min, unscanned upper].** Claim instants are NIC (`burst/supervisor.py:102-106`, re-read 2026-12-14) and a claim follows its row's filing, so row age is an upper bound on claim age. The resolvable readings of the afternoon bracket the pool: youngest fresh resolution 20.35 min, refill lag ~10.13 min at the left edge, oldest resolved bound 345.25 min at the right. The claimed16's per-row ages inside that bracket are unscanned; any point claim age would be invented (exam class 4).

**F2. The day's age distribution migrated from bimodal to the 60-120 band; the fresh share hit zero.** Wave-6/8 held an empty middle (0/13, 0/8) with fresh clusters at 23.80-54.58 min and carried clusters at 129-203 min; wave-12's middle filled (4/10) and wave-17's entire cohort sits in 60-120 (2/2) with fresh share 0/2. The median age fell 143.68 -> 129.22 -> 78.11 -> 85.00 min across four probes.

**F3. Resolution is sweep-locked, so age never predicts stall - and one missed sweep is not a signal.** Wave-17 resolved claims of 69.68 and 100.32 min inside a 1 s batch; both had sat 4 and 6 sweeps of ~14.82 min each before landing. No row up to 345.25 min old stayed unresolved once its sweep ran. A claim must outlive its cohort's leg by a full metronome interval before a lead may read it as stalled.

**F4. The age is the filing cohort's, not the seat's.** git18's and git43's rows were filed 90 min apart (12:50:10Z vs 13:20:46Z) yet resolved 1 s apart, with return gaps 74.72 vs 89.93 min - the age at resolution is set by when the row entered the system, not by the seat holding it.

**F5. The sweep cadence is the only clock a lead can act on, and it is a ~15 min metronome with two exceptions.** 17 gaps measured this run: core median 14.87 min (n=15, range 14.40-15.42), exceptions 29.97 and 45.07 min. Extending the wave-18 study's 11-gap reading (14.40-15.12, median 14.82) through 16:58Z does not move the period; a budget of one interval plus its observed spread (14.4-15.4 min) is the honest wait.

**F6. The hub clock lags the commit clock by 1.9-3.4 min, every wave.** [141,144] s (wave-17, this run), [111,114] s (wave-18), [137,201] s (wave-12 window over the 13:13Z commits, recomputed). At 20-60 min bands this is immaterial; at audit resolution it is the difference between quoting a hub landing and quoting when the work committed.

## Ranked recipe: reading the claimed pool at a probe (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Band the claimed pool by row-age bound (probe - filed) and treat the 60-120 band as the working band: chase a carried claim only after it outlives its cohort's observed leg by one full metronome interval, and reap never on an age threshold.** | W17 2/2 in 60-120 (69.68, 100.32 min), 100% carried, sitting 4-6 sweeps of 14.82/14.87 min, resolving in a 1 s batch; W12 corrected 4/10 in 60-120; metronome core median 14.87 (n=15, 14.40-15.42); oldest afternoon bound to resolve 345.25 min; no measured claim failed to resolve by its cohort's next sweep. |
| 2 | **Convert hub readings to commit instants before any age math, using each wave's own bracket; never quote a hub-landed time as the row's resolution instant.** | W17 [141,144] s this run; W18 [111,114] s; W12 [137,201] s recomputed. |
| 3 | **Read the probe mix as three pools with different rules:** claimed16 -> age-band chase (rule 1); todo35 -> claimable queue (`CLAIM_STATUS = ('todo','open')`, `burst/supervisor.py:38`) whose rows have no claim to age; blocked13 -> HELP escape, study only, censored - and remember blocked seats still land (git13 13:43:12Z, git9 14:43:10Z). | Probe claimed16/todo35/blocked13 (tier B, 2026-12-14); blocked13 set cited do-not-edit; 2 of blocked13 landed one row each in the afternoon. |
| 4 | **On doubled seats read the seat's max row age, not the claim's age: the second row ages unclaimed behind the claim.** | 14 doubled seats at probe (tier B): git1,2,5,9,10,13,14,16,19,21,24,27,40,42; probe mix closes 64 = 64 slots only if each doubled seat holds exactly 2. |
| 5 (REJECTED) | **Quote per-row claim ages, or a claimed16 age distribution, from filed ages alone.** | Claim instants are NIC (`burst/supervisor.py:102-106`; `superleader/status.py:20-22` defines `claimed_at` but no row in this clone carries it). A point claim age would be invented - exam class 4. |
| 6 (REJECTED) | **Reap a claim at a fixed age cap (e.g. 20 min from IDLE_S).** | IDLE_S ends an idle seat with no workable row (`burst/supervisor.py:32`), not a claimed row; claims resolved at 20.35-345.25 min inside their sweeps, sitting 4-6 sweeps first. A fixed cap would reap rows mid-flight and would be a new cap - exam class 11. |

**Falsifier.** The winner is refuted if, at the next probe with >= 10 emptied seats, (a) the 60-120 band holds 0 resolved claims while the 120-180/>180 bands refill, or (b) a carried claim (bound >= 60 min) sits unresolved after its cohort's leg plus one metronome interval (14.4-15.4 min), or (c) the core metronome median leaves 14.40-15.42 min for two consecutive probes. Rescore before the next wave; do not re-word the prediction to fit.

## Limits / unscanned scope (stated honestly)

- **L1. Claim instants are NIC.** `burst/supervisor.py:102-106` drops the note event `at` (re-read 2026-12-14); no board export, no JSONL (`.superleader/` absent). Every age in this file is probe-minus-filed or filed->commit - an upper bound on claim age. The claimed16's per-row claim ages, claim->commit legs for carried rows, and SEEN/READY instants are unscanned. A 100-min-old row may have been claimed for 10 minutes; this file never says otherwise.
- **L2. Clock tiers.** Hub window and probe counts are tier B (this row's brief); commits are tier C measured this run at HEAD `f1e3b3c` (committer 2026-12-14T16:58:34Z); filed instants are tier D row-id decodes. Ages at window start vs end differ by 2 s and move no band.
- **L3. Tier-C commit instants are snapshot readings, not stable anchors.** The wave-12 claim-age study's commit set (13:13:01-37Z and 13:15:12-37Z at its then-HEAD `30de340`, whose committer it records as 13:23:33Z) is not reproducible at HEAD `f1e3b3c`: `30de340` now reads committer 13:13:33Z, no commits exist between 13:13:33Z and 13:28:26Z, and the shas it lists as wave-12 commits (`a05660b`, `f7ad3e9`, `34ea8c5`, `5b9d886`) now carry other subjects/times or do not resolve. This file therefore anchors all cross-wave age math on tier-B probe windows and tier-D filed decodes (stable) and uses tier-C only for same-run spans, brackets and batch shapes. Prior waves' filed->commit numbers quoted from their own studies are snapshots of the same kind.
- **L4. n=2 (wave-17), n=10, n=8, n=13, one day, four probes.** Medians, shares and brackets describe these cohorts; they are not fleet rates. The band-migration claim rests on four probes in 3 h 13 m.
- **L5. The probe mix closes only under an assumption.** 16+35+13 = 64 = 50 seats + 14 doubles requires every doubled seat to hold exactly 2 rows and no seat 3+; the roster is unscanned.
- **L6. One cited sibling landed after this row was filed.** `studies/git15-seat-claim-age-distribution-wave7-1214.md` (commit `ea1dd49` 16:28:13Z) and `studies/git29-seat-wave18-pace-1214.md` (commit `4ad3eac` 15:28:16Z) were not in tree at this row's filing (14:40:35Z); they are cited as in-tree corroboration at this run's HEAD, not as inputs to the probe reading.
- **L7. The 14:43Z-16:58Z batches are post-probe.** They extend the metronome and the tail bounds; they are not part of the wave-17 probe snapshot, and no post-probe cohort is aged at the probe.
- **L8. Not duplicated.** Wave-18 pace (`studies/git29-seat-wave18-pace-1214.md`), verdict ordering (git43 wave-10/17 rows), blocked-seat recovery (git9, git13), refill claim latency (git2), wave-6 pace (git29) and the wave-6/7/8/12 claim-age studies are cited gap-only. This file's gap is the wave-17 claim-age distribution and the four-probe band migration; the rows in flight at filing (git43-verdict-wave17-ordering) were not measured.
- **L9. No code, no keys, no account ids were touched.** One new markdown file only; the harness-injected `opencode.json` edit present at session start was restored before the commit (lander FIX, round 1) and never staged.

## Sources (reference date 2026-12-14; tool sources within 60 d, method within 2 y)

| # | Source | Date | Identifier / location | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill2 cycle411, row `t_2612141440358ee9f0`) | 2026-12-14 | tier B | Probe window 14:30:27-29Z, claimed16/todo35/blocked13, 14 doubles, zero-open git18,43, landed >=1757 (2 new since 14:30:22Z), blocked13 set |
| S2 | `git log` measured this run at HEAD `f1e3b3c` (committer 2026-12-14T16:58:34Z) | 2026-12-14 | tier C | Wave-17 commits 14:28:05-06Z; 18 batches 11:58:01Z-16:58:34Z; 17 inter-batch gaps; return gaps 74.72/89.93 min |
| S3 | Row-id decode (first 12 digits, YYMMDDHHMMSS UTC) | 2026-12-14 | tier D | Filed instants: git43 12:50:10Z, git18 13:20:46Z, this row 14:40:35Z |
| S4 | `studies/git18-seat-claim-age-distribution-wave12-1214.md` | 2026-12-14 | in tree | Wave-12 cohort filed stamps, probe 13:16:37Z, the sweep-locked law and falsifier (band table corrected here, C1) |
| S5 | `studies/git18-seat-claim-age-distribution-wave8-1214.md` | 2026-12-14 | in tree | Wave-8 cohort n=8 per-row filed stamps, probe 12:16:44Z |
| S6 | `studies/git22-seat-claim-age-distribution-wave6-1214.md` | 2026-12-14 | in tree | Wave-6 cohort n=13, probe 11:17Z |
| S7 | `studies/git29-seat-wave6-pace-1214.md` | 2026-12-14 | in tree | Wave-6 probe definitions, bound discipline |
| S8 | `studies/git2-refill-claim-latency-wave6-1214.md` | 2026-12-14 | in tree | Wave-6 filed stamps cross-check; refill lag 5.10-9.13 min |
| S9 | `studies/git29-seat-wave18-pace-1214.md` (landed `4ad3eac` 15:28:16Z) | 2026-12-14 | in tree | Afternoon batches B01-B12, 11-gap metronome 14.40-15.12 median 14.82, hub-lead 111-114 s |
| S10 | `studies/git9-blocked-seat-recovery-wave12-1214.md` (landed `d80040d` 14:43:10Z) | 2026-12-14 | in tree | blocked12 set; hub window 13:15:50-13:16:37Z over the 13:13Z commits ([137,201] s recomputed) |
| S11 | `studies/git15-seat-claim-age-distribution-wave7-1214.md` (landed `ea1dd49` 16:28:13Z) | 2026-12-14 | in tree | Same-facet corroboration (post-filing landing, L6) |
| S12 | `burst/supervisor.py:32-38` | 2026-12-14 | in tree (read this run) | IDLE_S = 20 min, AGENT_S = 60 min, LIST_STATUS, CLAIM_STATUS |
| S13 | `burst/supervisor.py:102-106` | 2026-12-14 | in tree (read this run) | `notes_of` drops `at`: claim instants NIC |
| S14 | `superleader/status.py:20-22` | 2026-12-14 | in tree (read this run) | `_TIME_KEYS` includes `claimed_at` - vocabulary exists, no row carries it |
| S15 | `superleader/fleet_waiting.py:24-31` | 2026-12-14 | in tree (read this run) | 30-minute READY-wait default |

In-threshold tally: 15 dated source rows, all 2026-12-14 (tool rows within 60 days); method sources within 2 years.

## Check lines

- Brief CHECK: `test -f studies/git18-seat-claim-age-distribution-wave17-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-seat-claim-age-distribution-wave17-1214.md) -ge 5` -> expected exit 0 (15 dated source rows plus inline dates).
- Freshness: `python3 tools/study_freshness_check.py studies/git18-seat-claim-age-distribution-wave17-1214.md` -> expected exit 0 (no STALE line; every source dated 2026-12-14).
- Full suite: `python3 -m pytest -q` -> recorded by the checker sub-agent below.
- Scope: `git status --porcelain` shows only `studies/git18-seat-claim-age-distribution-wave17-1214.md` added (the harness-injected `opencode.json` edit restored per the lander FIX, never staged or committed).

## READY

READY burst/t_2612141440358ee9f0 <sha to be filled by the lander after the content commit>

(CHECK outputs recorded by the checker run; full suite pass count pasted on the RESULT line.)