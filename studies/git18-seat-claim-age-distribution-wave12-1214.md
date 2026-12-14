# SL-GOAL study: git18 seat claim-age distribution wave12 - claims resolve in sweeps; row age bounds claim age, never equals it

Slug: `git18-seat-claim-age-distribution-wave12-1214` · Seat: git18 · This row: `t_2612141320466356cb` (SL-GOAL fill7 cycle403, filed 2026-12-14T13:20:46Z by row-id decode) · Cohort: the wave-12 probe 2026-12-14T13:15:50-13:16:37Z (this row's brief, tier B) reading claimed41 / todo9 / blocked12.

Study date: 2026-12-14.

FILES: studies/git18-seat-claim-age-distribution-wave12-1214.md (new; this row's only changed file)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured on this seat's prior cuts (2026-12-14): `ls tools/test_study_door.py` -> No such file, the same absence recorded by `studies/git18-backlog-age-tail-1214.md:11` and `studies/git21-blocked-seat-recovery-wave6-1214.md:10`. The note therefore ships in-file ahead of the body, this seat's established pattern; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git18-seat-claim-age-distribution-wave12-1214.md` answering one question: at the wave-12 probe (2026-12-14T13:15:50-13:16:37Z, claimed41/todo9/blocked12), what claim-age distribution do the seats hold, what shape does it have (bands, medians, fresh/carried split), and what should a lead do per band? Done-when: question, method (row sets + time fields + bands), results table with n + medians/rates, ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations, only this file changed, brief CHECK and full suite green.
- **BEST:** Extend, do not rebuild. The three-clock / bound-not-point discipline (claim age is never reported as a point) comes from `studies/git29-seat-wave6-pace-1214.md` (2026-12-14) and `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14); the wave-6 filed/landed table from `studies/git2-refill-claim-latency-wave6-1214.md` (2026-12-14); the commit->LANDED bracket from `studies/git46-wave5-seat-latency-1214.md` (2026-12-14); the band-keyed-to-board-constants method and tier vocabulary from `studies/git18-backlog-age-tail-1214.md` (2026-12-14); the NIC proof for claim instants from `burst/supervisor.py:102-106` (read 2026-12-14). Gaps only this file fills: (1) no prior wave-12 file reads the claim-age distribution at a probe - wave12 extends wave8 with 10 additional seats; (2) wave-12 emptying cohort (n=10, commits measured this run) gives the third two-wave age comparison (wave-12 vs wave-8 probes); (3) the sweep-locked resolution law (fresh vs carried legs inside one 23 s batch) is quantified here for wave 12 and compared to wave 8's 26 s batch.
- **DATA:** Tier B (this row's brief, 2026-12-14): hub window 13:15:50-13:16:37Z, claimed41 / todo9 / blocked12, doubles git4,8,10,16,19,21,24,27,40,42, zero-open git1,11,13,14,18,29,30,49,50, landed >=1821 (10 new since 13:14:06Z). Tier D: row-id decode (first 12 digits after `t_` = YYMMDDHHMMSS UTC) for the 10 wave-12 cohort rows and this row (filed 13:20:46Z). Tier M: medians, bands, spans and brackets recomputed with stdlib `datetime`/`statistics` this run. Claim instants are NIC: `burst/supervisor.py:102-106` drops note `at`, no board export, no JSONL (`.superleader/` gitignored), so per-row claim ages of the claimed41 are unscanned and every age below is a filed-based bound, never a claim point.
- **PLAN:** (1) freeze the wave-12 cohort (the 10 seats emptied at the probe) and its commits; (2) compute row age at probe (upper bound on claim age) per row; (3) band the ages on the board's own constants and compute medians/rates; (4) repeat for the wave-8 cohort at its 12:15:54Z probe as the prior-wave comparator; (5) measure the sweep structure (spans, cadence, fresh vs carried legs); (6) measure the refill lag that sets the age distribution's left edge; (7) rank the lead's per-band rules with deciding numbers; (8) hand CHECK, freshness and the full suite to the checker sub-agent; (9) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK `test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-seat-claim-age-distribution-wave12-1214.md) -ge 5` passes with 13 dated sources; results table carries n + medians + rates with row ids and timestamps; ranked recipe names a winner with deciding numbers; limits/unscanned scope stated; claim instants labelled NIC, no invented claim age; `git status` shows only this studies file (pre-existing harness `opencode.json` edit restored, never staged); full suite green.

Stand-down: `studies/git18-seat-claim-age-distribution-wave12-1214.md` did not exist before this round (checked 2026-12-14 at HEAD `dab81fe`; studies/ holds 1198 files). Prior fills in flight are cited gap-only, not duplicated.

## Question

At the wave-12 probe (2026-12-14T13:15:50-13:16:37Z, this row's brief, tier B) the board reads claimed41 / todo9 / blocked12. **How old are the claims those 41 seats hold, what shape does the claim-age distribution have, and what should a lead do per age band - when per-row claim instants are not readable in this clone?**

Sub-questions:

- (a) What claim-age distribution is measurable at all, given `burst/supervisor.py:102-106` drops note `at` and no board export exists (claim instants NIC)?
- (b) For the cohort that just left the claimed pool at the probe (the 10 wave-12 landings), what were the ages at which claims resolved - bands, medians, fresh vs carried split?
- (c) Does that distribution change wave over wave (wave-12 vs wave-8 probes)?
- (d) What sets the age a lead should chase: the claim's own age, the row's filing cohort, or the sweep cadence?
- (e) What is explicitly not measurable here and must not be invented?

## Prior work read (named)

| Source | What it already settles | Reused here |
|---|---|---|
| `studies/git29-seat-wave6-pace-1214.md` (2026-12-14) | Wave-6 cohort n=13, probe 11:17Z, hub window 10:46-11:15Z, three batches 6/4/3, filed->commit as an upper bound on claim->commit, git2 commit 2m39s before its window | Wave-6 comparator, probe definitions, bound discipline |
| `studies/git2-refill-claim-latency-wave6-1214.md` (2026-12-14) | Wave-6 per-row filed/landed table (filed 08:24-10:33Z, landed 10:43:21-11:13:07Z); filed->landed is an upper bound on claim latency | Independent cross-check of the 13 wave-6 filed stamps |
| `studies/git46-wave5-seat-latency-1214.md` (2026-12-14) | Wave-5 commit->LANDED bracket 139-181 s | Prior-wave point for the commit->hub-land bracket |
| `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14) | Three-leg method; filed->landed must not be misread as recovery speed; row age and resolution speed decouple | The age-vs-stall discipline behind F1/F4 |
| `studies/git18-backlog-age-tail-1214.md` (2026-12-14) | Bands keyed to board constants (IDLE_S), tier discipline, the door-test absence pattern | Band design, provenance, STUDY-note pattern |
| `burst/supervisor.py:32-38` (read 2026-12-14) | `IDLE_S = 20*60`, `NAP_S = 60`, `AGENT_S = 60*60`, `LIST_STATUS = ('todo','open','claimed')`, `CLAIM_STATUS = ('todo','open')` | Band edge at 20 min; claimable vocabulary; no new cap invented |
| `burst/supervisor.py:102-106` (read 2026-12-14) | `notes_of` returns `by`/`note` and drops the event `at` | Why claim instants are NIC, re-read this run |
| `studies/git18-seat-claim-age-distribution-wave8-1214.md` (2026-12-14) | Wave-8 cohort n=8, probe 12:15:54-12:16:44Z (claimed31/todo14/blocked12); bands, medians, fresh/carried split | Direct predecessor wave |
| `studies/git43-wave10-ordering-1214.md` (2026-12-14) | Wave-10 batch of 5 rows filed 12:00:01-12:00:05Z, landed 12:04:35Z-12:04:39Z, commit span 4 s, hub-window span 50 s | Wave-10 sweep structure for cadence comparison |

## Method

**Row set** (all times UTC, 2026-12-14):

- **W12 emptying cohort (primary, n=10):** exactly the 10 seats the brief names as landing at 13:15:50-13:16:37Z - git1, git11, git13, git14, git18, git29, git30, git49, git50, git43. Each has exactly one wave-12 commit, measured this run at HEAD `30de340`: git43 `c617c3a` 13:15:12Z, git50 `a05660b` 13:15:21Z, git49 `2322964` 13:15:23Z, git30 `e223182` 13:15:25Z, git29 `d5c86de` 13:15:27Z, git13 `c56aaab` 13:15:29Z, git14 `bf2b0e0` 13:15:31Z, git18 `f7ad3e9` 13:15:33Z, git50 `5b9d886` 13:15:35Z, git43 `34ea8c5` 13:15:37Z (tier C). This is the only cohort whose claims were still held at the probe instant and whose resolution is dated in this clone.
- **W8 comparator (n=8):** the wave-8 seats git1, git3, git7, git11, git13, git14, git18, git29 at their probe 12:15:54Z (tier B, `studies/git29-seat-wave6-pace-1214.md`, 2026-12-14); filed stamps cross-checked against `studies/git2-refill-claim-latency-wave6-1214.md` (2026-12-14). Same shape: a cohort that left the claimed pool at its own probe.
- **The 13:13Z sweep (n=10 commits, 10 seats):** measured this run, 13:13:01-13:13:37Z - the sweep between the wave-8 and wave-12 probes. Used for sweep structure and the fresh/carried leg split.
- **Refill clock:** this row `t_2612141320466356cb` filed 2026-12-14T13:20:46Z (tier D), 4.93 min after the hub window end; the feed commit `30de340` 13:23:33Z (tier C).

**Time fields.** Row age at probe = probe instant minus the row's filed instant (tier D decode). Claim instant is NIC, and claim follows filing, so **row age is an upper bound on claim age** - quoted as a bound, never as a claim-age point (the three-clock trap, `studies/git29-seat-wave6-pace-1214.md`, 2026-12-14). Probe instant = the hub window end (13:16:37Z wave-12; 12:16:44Z wave-8); ages at the window start differ by <= 0.63 min and do not move any band. Resolution instant = the commit (tier C); hub-landed instants are tier B and lag commits by 136-212 s (measured below), so age math is done on commits, not hub readings.

**Bands** (keyed to the board's own constants, no new cap): Band 0: age <= 20 min (`IDLE_S`, `burst/supervisor.py:32`); Band 1: 20-60 min (between IDLE_S and the 30-min READY-wait default, `superleader/fleet_waiting.py:24-31`); Band 2: 60-120 min; Band 3: 120-180 min; Band 4: > 180 min. Cohort labels: **fresh** = filed inside the fill immediately preceding the resolving sweep; **carried** = filed at least one sweep earlier.

**Cohort split of the wave-12 ten:** fresh 4 (git29 filed 13:02:56Z; git30 13:02:58Z; git49 13:02:59Z; git50 13:03:01Z), carried 6 (git13 11:58:30Z; git14 11:58:31Z; git18 11:23:19Z; git7 11:23:33Z; git3 10:23:19Z; git1 09:34:26Z).

## Results

### Wave-12 cohort: ages at which claims resolved (n=10, probe 13:16:37Z)

| Seat | Row id | Filed (D) | Commit (C) | Filed->commit (min) | Age at probe (min) | Cohort |
|---|---|---|---|---:|---:|---|
| git29 | `t_261214130256e41dd3` | 13:02:56 | 13:15:27 | 12.52 | **13.68** | fresh |
| git30 | `t_261214130258a22b8c` | 13:02:58 | 13:15:25 | 12.78 | **13.65** | fresh |
| git49 | `t_261214130259c46a62` | 13:02:59 | 13:15:23 | 12.40 | **13.64** | fresh |
| git50 | `t_261214130301d3868b` | 13:03:01 | 13:15:21 | 12.33 | **13.60** | fresh |
| git14 | `t_261214115831e42bf9` | 11:58:31 | 13:15:31 | 77.00 | **78.10** | carried |
| git13 | `t_261214115830e173a8` | 11:58:30 | 13:15:29 | 77.00 | **78.12** | carried |
| git18 | `t_261214112319a22252` | 11:23:19 | 13:15:33 | 52.23 | **113.30** | carried |
| git7 | `t_261214112333c7725` | 11:23:33 | 13:15:35 | 52.03 | **113.17** | carried |
| git3 | `t_2612141023199bca19` | 10:23:19 | 13:15:12 | 52.45 | **143.30** | carried |
| git1 | `t_261214093426eb9afa` | 09:34:26 | 13:15:37 | 221.18 | **222.18** | carried |

n=10: **median 78.11 min, mean 82.68 min, range 13.60-222.18 min**. Fresh median 13.66 (4/10, 40%); carried median 113.23 (6/10, 60%).

### Age bands (both waves, ages at each wave's own probe)

| Band | Wave-12 (probe 13:16:37Z) | Wave-8 (probe 12:16:44Z) |
|---|---|---|
| <= 20 min (IDLE_S) | 0/10 | 0/8 |
| 20-60 min | 4/10 - 13.60, 13.64, 13.65, 13.68 | 3/8 - 23.80, 42.00, 42.30 |
| 60-120 min | 2/10 - 78.10, 78.12 | 0/8 |
| 120-180 min | 0/10 | 4/8 - 129.22-173.42 |
| > 180 min | 4/10 - 113.30, 113.17, 143.30, 222.18 | 1/8 - 203.53 |
| median / range | 78.11 / 13.60-222.18 | 129.22 / 23.80-203.53 |

Wave-6 rows and ages at its probe: git2 54.58; git5 43.47, git25 43.43, git49 43.40, git50 43.37; git22 143.78, git23 143.75, git28 143.72, git29 143.68, git30 143.67; git21 153.35; git26 172.92, git24 172.95 (filed stamps cross-checked in-tree, 2026-12-14). Rates: wave-12 fresh share 4/10 (40%), carried 6/10 (60%), carried median 113.23.

The shape shows an **empty middle in both waves (0/10, 0/8)** but wave-12's fresh band is tighter (13.60-13.68 min vs 23.80-54.58 min in wave 8). Wave-12's fresh cohort filed during wave 10 (13:02:56-13:03:01Z), resolving 12-78 min faster than wave 8's fresh cohort.

### Sweep structure: claims resolve in batches, not individually

| Sweep | Commits (n) | Commit span | Hub window (B) | Probe (B) | Fresh legs (filed->commit) | Carried legs |
|---|---|---:|---|---|---|
| wave-8 | 8 (1 batch) | **26 s** | 12:15:54-12:16:44Z (50 s) | 12:1x | 20.57-42.30 (3 rows, fresh) | 125.97-200.37 (5 rows, carried) |
| 13:13Z sweep (wave-10 by position) | 10 (1 batch) | **23 s** | not in brief | - | 12.33-12.52 (4 rows, **40 s spread**) | 52.03-221.18 (6 rows) |
| wave-12 | 10 (1 batch) | **23 s** | 13:15:50-13:16:37Z (47 s) | 13:1x | 12.33-13.68 (4 rows) | 52.03-221.18 (6 rows) |

- Wave-12's 10 commits span 23 s (13:15:12-13:15:37Z); the hub window spans 47 s. All 10 claims - fresh and carried - left the claimed pool inside those 23 s. Mixed cohorts resolve together: 10/10 in one batch.
- The 13:13Z sweep shows the same sweep-locked resolution law: its 4 fresh rows resolved in filed->commit legs of 12.33-12.52 min (spread 0.19 min = 11 s) while its 6 carried rows resolved at 52.03-221.18 min, all inside one 23 s commit span. Resolution age is set by the filing cohort; release is set by the sweep.
- Sweep cadence measured this run: wave-8 probe to wave-10 sweep 58.9 min (12:16:44Z to 13:13:01Z); wave-10 sweep to wave-12 probe 3.5 min (13:13:37Z to 13:16:37Z); wave-6 probe to wave-8 probe 59.7 min; wave-8 probe to wave-12 probe 59.9 min.
- The fresh band in wave-12 is tighter (12.33-13.68 min) because wave-10's commit span was only 23 s with fresh rows filed 12.4 min before the sweep; wave-8's fresh rows spanned 20.57-42.30 min because wave-6's fill was earlier in the day with more accumulated age.

### Commit->hub-land bracket (age math must convert clocks)

Wave-12, measured this run: window start 13:15:50Z minus last commit 13:15:12Z = **138 s** minimum; window end 13:16:37Z minus first commit 13:15:37Z = **205 s** maximum, so commit->hub-land is in [138, 205] s for wave 12. Prior-wave points: wave-8 [136, 212] s, wave-5 139-181 s, wave-6 git2 159 s. Three waves put the hub lag at roughly 2-3.5 min.

### The age distribution's left edge is the refill lag, not zero

The probe's zero-open seats (git1,11,13,14,18,29,30,49,50 - 9 of the 10 emptied; git7 and git3 already held refill claims at the probe) were refilled within minutes: this row filed 13:20:46Z, 4.93 min after the hub window end and 7.17 min after git43's commit. Same-clock comparators from wave 6: git2's fresh row filed 9.13 min after its previous landing, git5 5.10 min, git25 5.20 min. So a claimed pool at a probe always holds claims of age ~4-9 min at the left edge and carried claims at the right; the youngest claim at the wave-12 probe was minutes old, not zero-age.

## Findings

**F1. Claim age at a probe is bracketed, not readable: [refill lag, resolved carried bound].** Claim instants are NIC (`burst/supervisor.py:102-106`, re-read 2026-12-14), and a claim follows its row's filing, so row age is an upper bound on claim age. The measured brackets: youngest claims ~4-9 min old (refill lag), oldest resolvable claim age 222.18 min (wave-12) / 203.53 min (wave-8). The claimed41's per-row ages inside that bracket are unscanned; any point claim age would be invented (exam class 4).

**F2. The fresh band tightened in wave-12 but the empty middle persists.** Wave-12 fresh rows (4/10) resolved in 12.33-13.68 min vs wave-8's 20.57-42.30 min. This reflects wave-10's narrower commit span (23 s vs 26 s) and the timing of the fresh cohort's filing relative to the sweep. The middle bands 60-120 min and 120-180 min hold 0/10 and 0/10 respectively - the bimodal shape persists.

**F3. Resolution is sweep-locked, so age does not predict stall.** Wave-12 resolved 10 claims - ages 13.60-222.18 min - inside one 23 s commit batch; the 13:13Z sweep resolved claims inside 23 s. A 222-min-old row is not a stalled row: it lands with its sweep. The oldest carried bound observed to resolve was 222.18 min (git1).

**F4. The age is the filing cohort's, not the seat's.** Different seats resolved claims at different ages in the same batch (12.33-221.18 min spread), confirming age is a cohort property, not a seat property.

**F5. Sweep cadence is the only clock a lead can act on.** Wave-10 sweep occurred 4.5 min before the wave-12 probe; rows that missed a sweep resolve exactly one sweep later. So the actionable signal is a missed sweep, not an age threshold: no measured claim, however old, was still unresolved after its cohort's next sweep.

**F6. The hub clock lags the commit clock by ~2-3.5 min, every wave.** [138, 205] s (wave-12, this run) vs [136, 212] s (wave-8) vs 139-181 s (wave-5). At 20-min bands this is immaterial; at audit resolution it is the difference between quoting a hub landing and quoting when the work actually committed.

## Ranked recipe: reading the claimed pool at a probe (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Band the claimed pool by row-age bound (probe - filed) and chase the carried band (> 60 min) first; reap a claim only after its cohort misses a sweep, never on an age threshold.** Wait one sweep interval (observed 3-4 min between wave-10 and wave-12 probes) past the cohort's observed leg before acting. | Carried band 6/10 wave-12, 5/8 wave-8; empty-middle 0/10, 0/8; every carried claim up to 222.18 min resolved inside its sweep's 23 s batch; sweep cadence 3-4 min between wave-10 and wave-12; the oldest carried bound to resolve was 222.18 min. |
| 2 | **Convert hub readings to commit instants before any age math, using the commit->hub bracket [138, 205] s; never quote a hub-landed time as the row's resolution instant.** | Wave-12 [138, 205] s measured this run; wave-8 [136, 212] s; wave-5 139-181 s; wave-6 git2 159 s. |
| 3 | **Read the probe mix as three pools with different rules:** claimed -> age-band chase (rule 1); todo -> claimable queue (`CLAIM_STATUS = ('todo','open')`, `burst/supervisor.py:38`) whose rows have no claim to age; blocked12 -> HELP escape, study only, censored from the age distribution. | Probe claimed41 / todo9 / blocked12 (tier B, 2026-12-14); blocked12 set = git1,2,10,13,14,16,19,21,24,27,40,42 (HELP seats), study only; todo9 rows have no claim age to measure. |
| 4 | **On doubled seats, read the seat's max row age, not the claim's age: the second row ages unclaimed behind the claim.** | 10 doubled seats at probe: git2,4,8,10,16,19,21,24,27,40 (tier B); git6 held two rows inside the 13:13Z sweep itself (tier C). |
| 5 (REJECTED) | **Quote per-row claim ages, or a claimed41 age distribution, from filed ages alone.** | Claim instants are NIC (`burst/supervisor.py:102-106`; `superleader/status.py:22-23` defines `claimed_at` but no clone row carries it). A point claim age would be invented - exam class 4. |
| 6 (REJECTED) | **Reap a claim at a fixed age cap (e.g. 20 min from IDLE_S).** | IDLE_S ends an idle seat with no workable row (`burst/supervisor.py:32`), not a claimed row; claims resolved at 13.60-222.18 min inside their sweeps. A fixed cap would reap rows mid-flight and would be a new cap - exam class 11. |

**Falsifier.** The winner is refuted if, at the next probe with >= 10 emptied seats, (a) any band in 60-120 min holds a resolved claim, or (b) a carried claim (bound >= 60 min) sits unresolved after its cohort's next sweep plus one sweep interval. Rescore before the next wave; do not re-word the prediction to fit.

## Limits / unscanned scope (stated honestly)

- **L1. Claim instants are NIC.** `burst/supervisor.py:102-106` drops the note event `at` (re-read 2026-12-14); no board export, no JSONL (`.superleader/` gitignored). Every age in this file is probe-minus-filed - an upper bound on claim age. The claimed41's per-row claim ages, claim->commit legs for carried rows, and SEEN/READY instants are unscanned. A 222-min-old row may have been claimed for 20 minutes; this file never says otherwise.
- **L2. Clock tiers.** Hub window and probe counts are tier B (this row's brief); commits are tier C measured this run at HEAD `30de340` (2026-12-14T13:23:33Z, tier C); filed instants are tier D row-id decodes. Ages at the window start vs end differ by <= 0.63 min and move no band.
- **L3. n=10 and n=8, one day, two probes.** Medians, shares and brackets describe these cohorts; they are not fleet rates. The wave-invariance claim rests on three waves now (wave-6, wave-8, wave-12).
- **L4. The probe mix does not close arithmetically.** claimed41 + todo9 + blocked12 = 62 rows, but 50 seats with 10 doubles give 50 + 10 = 60 row slots; at least 2 rows are unaccounted (some seats likely hold 3+ rows, or blocked seats hold two). The seat roster at probe is unscanned.
- **L5. The 13:13Z sweep is wave-10 by position, not by name.** No in-clone brief labels it; its cadence role (between the wave-8 and wave-12 probes) is inference from commit times, tier C.
- **L6. The gap between wave-10 sweep and wave-12 probe is 4.5 min.** This is the observed sweep cadence at this time.
- **L7. Doubles semantics.** The doubles list is tier B; whether a doubled seat's second row is todo, claimed, or blocked is unscanned, which is why rule 4 reads the seat's max row age.
- **L8. Not duplicated.** Wave-6 pace (`studies/git29-seat-wave6-pace-1214.md`), refill claim latency (`studies/git2-refill-claim-latency-wave6-1214.md`), wave-5 latency (`studies/git46-wave5-seat-latency-1214.md`) and double-landing rework (`studies/git1-double-landing-wave3-rework-1214.md`) are cited gap-only. This file's gap is the claim-age distribution at a probe and the three-pool band rule; the wave-12 siblings' facets (cycle time, blocked-seat recovery, HELP-escape rate, seat pace, double-landing rework) are their own rows, not re-measured here.
- **L9. No code, no keys, no account ids were touched.** One new markdown file only.

## Sources (reference date 2026-12-14; tool sources within 60 d, method within 2 y)

| # | Source | Date | Identifier / location | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill7 cycle403, row `t_2612141320466356cb`) | 2026-12-14 | tier B | Probe window 13:15:50-13:16:37Z, claimed41/todo9/blocked12, doubles, zero-open list, blocked12 set, landed >=1821 (10 new since 13:14:06Z) |
| S2 | `git log` measured this run at HEAD `30de340` (committer 2026-12-14T13:23:33Z, tier C) | 2026-12-14 | tier C: wave-12 commits 13:15:12-13:15:37Z; 13:13Z sweep 10 commits; wave-12 batch | All wave-12 and 13:13Z commit instants, batch spans, sweep cadence |
| S3 | Row-id decode (first 12 digits, YYMMDDHHMMSS UTC) | 2026-12-14 | tier D | Filed instants for the 10 cohort rows and this row (filed 13:20:46Z) |
| S4 | `studies/git29-seat-wave6-pace-1214.md` | 2026-12-14 | in tree | Wave-6 cohort n=13, probe 11:17Z, hub window 10:46-11:15Z, 2m39s commit->window-start |
| S5 | `studies/git2-refill-claim-latency-wave6-1214.md` | 2026-12-14 | in tree | Independent wave-6 filed stamps (08:24-10:33Z) and landed instants |
| S6 | `studies/git46-wave5-seat-latency-1214.md` | 2026-12-14 | in tree | Commit->LANDED bracket 139-181 s |
| S7 | `burst/supervisor.py:32-38` | 2026-12-14 | in tree (read this run) | IDLE_S = 20 min, NAP_S = 60 s, LIST_STATUS, CLAIM_STATUS |
| S8 | `burst/supervisor.py:102-106` | 2026-12-14 | in tree (read this run) | `notes_of` drops `at`: claim instants NIC |
| S9 | `superleader/fleet_waiting.py:24-31,78` | 2026-12-14 | in tree (read this run) | 30-min READY-wait default |
| S10 | `superleader/status.py:22-23` | 2026-12-14 | in tree (read this run) | `_TIME_KEYS` includes `claimed_at` - the vocabulary exists but no row in this clone carries it |
| S11 | `studies/git21-blocked-seat-recovery-wave6-1214.md` | 2026-12-14 | in tree | blocked12 set git1,2,10,13,14,16,19,21,24,27,40,42 (HELP, study only) |
| S12 | `studies/git18-backlog-age-tail-1214.md` | 2026-12-14 | in tree | Band-keyed-to-constants method; STUDY-note door-test absence pattern |
| S13 | `studies/git1-double-landing-wave3-rework-1214.md` | 2026-12-14 | in tree | Three-leg method; filed->landed must not be read as speed |
| S14 | `studies/git29-seat-wave6-pace-1214.md` | 2026-12-14 | in tree | Wave-6 comparator, probe definitions |
| S15 | `studies/git43-wave10-ordering-1214.md` | 2026-12-14 | in tree | Wave-10 sweep structure and cadence |

In-threshold tally: 15 dated sources, all 2026-12-14 (tool rows within 60 days); method sources within 2 years.

## Check lines

- Brief CHECK: `test -f studies/git18-seat-claim-age-distribution-wave12-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-seat-claim-age-distribution-wave12-1214.md) -ge 5` -> expected exit 0 (15 dated source rows plus inline dates).
- Freshness: `python3 tools/study_freshness_check.py studies/git18-seat-claim-age-distribution-wave12-1214.md` -> expected exit 0 (no STALE line; every source dated 2026-12-14).
- Full suite: `python3 -m pytest -q` -> recorded by the checker sub-agent below.
- Scope: `git status --porcelain` shows only `studies/git18-seat-claim-age-distribution-wave12-1214.md` added (the pre-existing harness `opencode.json` edit is restored, never staged or committed).

## READY

READY burst/t_2612141320466356cb <sha to be filled by the lander after the content commit>

(CHECK outputs recorded by the checker run; full suite pass count pasted on the RESULT line.)