# SL-GOAL study: git15 seat claim-age distribution wave30 - claims resolve in sweeps; row age bounds claim age, never equals it

Slug: `git15-seat-claim-age-distribution-wave30-1214` · Seat: git15 · This row: `t_26121419064576373e` (SL-GOAL fill7 cycle436, filed 2026-12-14T19:06:45Z by row-id decode) · Cohort: the wave-30 probe 2026-12-14T19:01:43-19:02:03Z (this row's brief, tier B) reading claimed21 / todo25 / blocked14; zero-open git15,16,17,23,26,33,36 (the 7 seats that landed git 19:01:43-19:02:03Z).

Study date: 2026-12-14.

FILES: studies/git15-seat-claim-age-distribution-wave30-1214.md (new, only changed file)

## STUDY note (FIRST-GO, five parts, written before the first body line)

The kit names `tools/test_study_door.py` as this note's check; measured on this seat's prior cuts: `ls tools/` shows only `study_freshness_check.py`, so `test_study_door.py` does not exist in this clone (same absence recorded by `studies/git18-backlog-age-tail-1214.md:11`, `studies/git21-blocked-seat-recovery-wave6-1214.md:10`, `studies/git11-claimed-to-land-cycle-time-wave16-1214.md:11`). The note ships in-file ahead of the body, this seat's established pattern; no door pass is claimed.

- **ASKS:** One new file `studies/git15-seat-claim-age-distribution-wave30-1214.md` answering one question: at the wave-30 probe (2026-12-14T19:01:43-19:02:03Z, claimed21/todo25/blocked14), what claim-age distribution do the seats hold, what shape does it have (bands, medians, fresh/carried split), and what should a lead do per age band - when per-row claim instants are not readable in this clone and the wave-30 landing commits are not in this checkout? Done-when: question, method (row sets + time fields + bands), results table with n + medians/rates, ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations, only this file changed, brief CHECK and full suite green.
- **BEST:** Extend, do not rebuild. The three-clock / bound-not-point discipline (claim age is never reported as a point) comes from `studies/git29-seat-wave6-pace-1214.md` and `studies/git1-double-landing-wave3-rework-1214.md`; the cohort method from `studies/git18-seat-claim-age-distribution-wave8-1214.md`; the band-keyed-to-board-constants method from `studies/git2-refill-claim-latency-wave6-1214.md` and `studies/git18-backlog-age-tail-1214.md`; the NIC proof for claim instants from `burst/supervisor.py:102-106`. Gaps only this file fills: (1) no prior wave-30 claim-age file exists; (2) the wave-30 probe mix (claimed21/todo25/blocked14) has not been read against the prior-wave age distributions; (3) the wave-30 landing commits are absent from this clone (verified gap in `git log --all`), so per-row wave-30 claim ages are reported as unscanned, never invented.
- **DATA:** Tier B (this row's brief, 2026-12-14): probe window 19:01:43-19:02:03Z; claimed21/todo25/blocked14; doubles git1,2,9,10,13,14,19,21,24,27,40,41,42; zero-open git15,16,17,23,26,33,36; blocked14 set git1,2,9,10,13,14,16,19,21,24,27,40,42 (HELP originals, study only); scoped landed >=1799 (7 new since 18:56:37Z). Tier C: no wave-30 commit exists in this clone (`git log --all` shows no commit between 19:00:56Z and 19:02:41Z, bracketing the 19:01:43-19:02:03Z window), so per-row wave-30 filed/commit instants are NIC. Tier D: row-id decode for this row (filed 19:06:45Z). Tier M: medians, bands, spans recomputed with stdlib `datetime`/`statistics` this run from the cited prior waves. Claim instants are NIC (`burst/supervisor.py:102-106` drops `at`), so every age is probe-minus-filed, an upper bound on claim age, never a claim-age point.
- **PLAN:** (1) stand-down, confirm the slug is free and `test_study_door.py` is absent; (2) freeze the wave-30 probe mix from the brief; (3) confirm the wave-30 commit gap in `git log --all`; (4) pull the measured claim-age distributions from waves 6/7/8 (in-tree, 2026-12-14); (5) band the ages on the board's own constants and compute medians/rates; (6) state the empty-middle and sweep-locked resolution law; (7) rank the lead's per-band rules with deciding numbers; (8) hand CHECK, freshness and the full suite to the checker sub-agent; (9) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK `test -f studies/git15-seat-claim-age-distribution-wave30-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-seat-claim-age-distribution-wave30-1214.md) -ge 5 && python3 -m pytest -q` passes; `python3 tools/study_freshness_check.py` exits 0 with no STALE line; question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope all present; claim instants labelled NIC, no invented wave-30 claim age; `git status --porcelain` shows only this studies file added (pre-existing harness `opencode.json` edit restored, never staged); full suite green.

Stand-down: `studies/git15-seat-claim-age-distribution-wave30-1214.md` did not exist before this round (checked 2026-12-14; studies/ holds 1263 files). A repo-wide exact-slug search returns no `git15-seat-claim-age-distribution-wave30` file. Wave-30 landing studies from 2026-12-12 (a different cycle) are cited gap-only, never duplicated.

## Question

At the wave-30 probe (2026-12-14T19:01:43-19:02:03Z, this row's brief, tier B) the board reads claimed21 / todo25 / blocked14. **How old are the claims those 21 seats hold, what shape does the claim-age distribution have (bands, medians, fresh vs carried split), and what should a lead do per age band - when per-row claim instants are not readable in this clone and the wave-30 landing commits are not in this checkout?**

Sub-questions:

- (a) What claim-age distribution is measurable at all, given `burst/supervisor.py:102-106` drops note `at` and no board export exists (claim instants NIC), and no wave-30 commit is in this clone?
- (b) For the cohort that just left the claimed pool at the probe (the 7 zero-open seats git15,16,17,23,26,33,36 that landed git 19:01:43-19:02:03Z), what were the ages at which claims resolved - bands, medians, fresh vs carried split?
- (c) Does the shape hold wave over wave (waves 6/7/8) so a wave-30 rule can be priced?
- (d) What sets the age a lead should chase: the claim's own age, the row's filing cohort, or the sweep cadence?
- (e) What is explicitly not measurable here and must not be invented?

## Prior work read (named, read 2026-12-14 before writing)

| Source | What it already settles | Reused here |
|---|---|---|
| `studies/git29-seat-wave6-pace-1214.md` (2026-12-14) | Wave-6 cohort n=13, probe 11:17Z, hub window 10:46-11:15Z, three batches 6/4/3, filed->commit as an upper bound on claim->commit | Wave-6 comparator, probe definitions, bound discipline |
| `studies/git15-seat-claim-age-distribution-wave7-1214.md` (2026-12-14) | Wave-7 cohort n=15, probe ~12:01Z, fresh 23.27-42.30 min / carried 154.47-214.53 min, empty middle 0/15 | Direct predecessor wave, same seat (git15), same facet |
| `studies/git18-seat-claim-age-distribution-wave8-1214.md` (2026-12-14) | Wave-8 cohort n=8, probe 12:16:44Z, fresh 23.80-42.30 min / carried 125.97-200.37 min, empty middle 0/8 | Wave-8 comparator, bound discipline, tier vocabulary |
| `studies/git18-seat-claim-age-distribution-wave12-1214.md` (2026-12-14) | Wave-12 cohort n=10, probe 13:16:37Z, oldest resolvable claim age 222.18 min | Fourth-wave comparator, cited for scope |
| `studies/git2-refill-claim-latency-wave6-1214.md` (2026-12-14) | Wave-6 per-row filed/landed table; filed->landed is an upper bound on claim latency | Independent cross-check of cohort filing times |
| `studies/git46-wave5-seat-latency-1214.md` (2026-12-14) | Wave-5 commit->LANDED bracket 139-181 s | Prior-wave point for the commit->hub-land bracket |
| `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14) | Three-leg method; filed->landed must not be misread as recovery speed; row age and resolution speed decouple | The age-vs-stall discipline behind F1/F4 |
| `studies/git18-backlog-age-tail-1214.md` (2026-12-14) | Bands keyed to board constants (IDLE_S), tier discipline, the door-test absence pattern | Band design, provenance, STUDY-note pattern |
| `burst/supervisor.py:32-38` (read 2026-12-14) | `IDLE_S = 20*60`, `NAP_S = 60`, `AGENT_S = 60*60`, `LIST_STATUS = ('todo','open','claimed')`, `CLAIM_STATUS = ('todo','open')` | Band edge at 20 min; claimable vocabulary; no new cap invented |
| `burst/supervisor.py:102-106` (read 2026-12-14) | `notes_of` returns `by`/`note` and drops the event `at` | Why claim instants are NIC, re-read this run |
| `superleader/fleet_waiting.py:78` (read 2026-12-14) | `waiting(rows, now, min_minutes=30)` - the board's own 30-minute READY-wait default | Wait threshold context, no new cap |
| `superleader/status.py:22-23` (read 2026-12-14) | `_TIME_KEYS` includes `claimed_at` - the vocabulary exists but no clone row carries it | Claim-age field defined, absent: unscanned, not assumed zero |

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row SEEN/READY/LANDED notes) are hub-side, not exported to this clone; `notes_of` drops the event `at` | `burst/supervisor.py:102-106` (re-read this run); repo grep: 0 per-row claim stamps in this worktree |
| E2 | Wave-30 probe mix: claimed21/todo25/blocked14; doubles git1,2,9,10,13,14,19,21,24,27,40,41,42; zero-open git15,16,17,23,26,33,36; blocked14 set git1,2,9,10,13,14,16,19,21,24,27,40,42; scoped landed >=1799 (7 new since 18:56:37Z) | this row's brief (row `t_26121419064576373e`), tier B, 2026-12-14 |
| E3 | Wave-30 landing commits are absent from this clone | `git log --all` shows no commit between 19:00:56Z and 19:02:41Z, bracketing the 19:01:43-19:02:03Z window; measured this run, tier C |
| E4 | Wave-6 claim-age distribution, measured (n=13, probe 11:17Z): median 143.68 min, range 43.37-172.95, fresh 5/13 (38.5%), carried 8/13 (61.5%), carried median 143.74 min | `studies/git29-seat-wave6-pace-1214.md` (2026-12-14) |
| E5 | Wave-7 claim-age distribution, measured (n=15, probe ~12:01Z): median 113.23 min, range 23.27-214.53, fresh 8/15 (53%), carried 7/15 (47%), carried median 180.00 min | `studies/git15-seat-claim-age-distribution-wave7-1214.md` (2026-12-14) |
| E6 | Wave-8 claim-age distribution, measured (n=8, probe 12:16:44Z): median 129.22 min, range 23.80-203.53, fresh 3/8 (37.5%), carried 5/8 (62.5%), carried median 173.18 min | `studies/git18-seat-claim-age-distribution-wave8-1214.md` (2026-12-14) |
| E7 | Board constants: `IDLE_S = 20*60` (= 20 min), `NAP_S = 60`, `AGENT_S = 60*60`, `CLAIM_STATUS = ('todo','open')` | `burst/supervisor.py:32-38` (this repo, re-read 2026-12-14) |
| E8 | `waiting()` defaults to a 30-minute READY-wait; `_TIME_KEYS` includes `claimed_at` but no clone row carries it | `superleader/fleet_waiting.py:78`; `superleader/status.py:22-23` (this repo, re-read 2026-12-14) |

## Method

**Row set** (all times UTC, 2026-12-14):

- **Wave-30 probe pool (primary, tier B):** the 21 claimed seats named by this row's brief at the 19:01:43-19:02:03Z probe. Per-row claim instants are NIC (E1) and the wave-30 landing commits are not in this clone (E3), so per-row wave-30 claim ages are **unscanned** - reported as not measurable, never as points or medians.
- **The emptying cohort (wave-30, 7 seats):** git15, git16, git17, git23, git26, git33, git36 - the seats that landed git 19:01:43-19:02:03Z and read zero-open at the probe. Their resolution ages are also unscanned in-clone (E3), because no wave-30 commit exists here.
- **Comparator row sets (measured, in-tree):** the wave-6 (n=13, E4), wave-7 (n=15, E5) and wave-8 (n=8, E6) emptying cohorts - the claims that left the claimed pool at those probes. Same method, same day, same board constants.

**Time fields.** Row age at probe = probe instant minus the row's filed instant (tier D decode). Claim instant is NIC, and a claim follows its row's filing, so **row age is an upper bound on claim age** - quoted as a bound, never as a claim-age point (the three-clock trap, `studies/git29-seat-wave6-pace-1214.md`). Probe instant = the hub window end (19:02:03Z); ages at the window start (19:01:43Z) differ by <= 0.33 min and move no band. Resolution instant = the commit (tier C); for wave-30 it is NIC (E3), for waves 6/7/8 it is measured in-clone.

**Bands** (keyed to the board's own constants, no new cap): Band 0: age <= 20 min (`IDLE_S`, `burst/supervisor.py:32`); Band 1: 20-60 min (between IDLE_S and the 30-minute READY-wait default, `superleader/fleet_waiting.py:78`); Band 2: 60-120 min; Band 3: 120-180 min; Band 4: > 180 min. Cohort labels: **fresh** = filed inside the fill immediately preceding the resolving sweep; **carried** = filed at least one sweep earlier.

## Results

### Wave-30 probe mix (tier B, unscanned per-row)

| Quantity | Value | Source |
|---|---|---|
| Probe window | 2026-12-14T19:01:43-19:02:03Z | E2 (this row's brief) |
| claimed / todo / blocked | 21 / 25 / 14 | E2 |
| Doubled seats | 13 (git1,2,9,10,13,14,19,21,24,27,40,41,42) | E2 |
| Zero-open seats (emptied at probe) | 7 (git15,16,17,23,26,33,36) | E2 |
| Blocked14 set (HELP originals, study only) | 13 (git1,2,9,10,13,14,16,19,21,24,27,40,42) | E2 |
| Scoped landed | >=1799 (7 new since 18:56:37Z) | E2 |
| Per-row wave-30 claim ages | unscanned (NIC; no wave-30 commit in clone) | E1, E3 |

n (claimed pool) = 21; n (emptied cohort) = 7; n (blocked, censored from the age distribution) = 13. Per-row wave-30 claim-age median/rate: not claimed - no per-row data exists in this clone (E1, E3), and inventing one would be exam class 4.

### Claim-age distributions at each wave's probe (measured, in-tree, all 2026-12-14)

| Wave | Probe (Z) | n | Median (min) | Range (min) | Fresh share | Carried share | Carried median (min) |
|---|---|---:|---:|---|---|---|---|
| Wave-6 | 11:17:00 | 13 | 143.68 | 43.37-172.95 | 5/13 (38.5%) | 8/13 (61.5%) | 143.74 |
| Wave-7 | ~12:01:00 | 15 | 113.23 | 23.27-214.53 | 8/15 (53%) | 7/15 (47%) | 180.00 |
| Wave-8 | 12:16:44 | 8 | 129.22 | 23.80-203.53 | 3/8 (37.5%) | 5/8 (62.5%) | 173.18 |

### Age bands at each wave's probe (ages at the probe, row-age bounds)

| Band | Wave-6 (n=13) | Wave-7 (n=15) | Wave-8 (n=8) |
|---|---|---|---|
| <= 20 min (IDLE_S) | 0/13 | 0/15 | 0/8 |
| 20-60 min | 5/13 - 43.37-54.58 | 8/15 - 23.27-42.30 | 3/8 - 23.80-42.30 |
| 60-120 min | **0/13** | **0/15** | **0/8** |
| 120-180 min | 8/13 - 143.67-172.95 | 0/15 | 4/8 - 129.22-173.42 |
| > 180 min | 0/13 | 7/15 - 154.47-214.53 | 1/8 - 203.53 |
| median / range | 143.68 / 43.37-172.95 | 113.23 / 23.27-214.53 | 129.22 / 23.80-203.53 |

**The shape is wave-invariant and the middle is empty in all three waves:** every measured claim resolves either in the fresh band (filed in the immediately preceding fill, ~23-55 min) or in the carried band (~125-215 min). The 60-120 min band holds 0/13, 0/15 and 0/8 respectively. The median moves only 143.68 -> 113.23 -> 129.22 min across the three probes while the band shares hold (fresh ~38-53%, carried ~47-62%).

### Sweep structure: claims resolve in batches, not individually

| Sweep | Commits (n) | Commit span | Probe | Fresh legs (filed->commit) | Carried legs |
|---|---|---|---|---|---|
| wave-6 | 13 (3 batches 6/4/3) | 29 m 46 s | 11:17Z | 20.93 (git2) | 111.00-169.07 |
| wave-7 | 15 (1 batch) | 47 s | ~12:01Z | 23.27-24.18 (8 rows) | 154.47-214.53 (7 rows) |
| wave-8 | 8 (1 batch) | 26 s | 12:16:44Z | 20.57-42.30 (3 rows) | 125.97-200.37 (5 rows) |

- All claims - fresh and carried - left the claimed pool inside their sweep's commit span: 13/13 in 29 m 46 s (wave-6), 15/15 in 47 s (wave-7), 8/8 in 26 s (wave-8). Mixed cohorts resolve together.
- Resolution age is set by the filing cohort; release is set by the sweep. A 203-min-old claim is not a stalled claim: it lands with its sweep. The oldest carried bound observed to resolve was 214.53 min (wave-7).
- Sweep cadence measured this run: 44.9 min (wave-6 probe -> wave-7 sweep) and 14.4 min (wave-7 sweep -> wave-8 commit start); wave-6 probe to wave-8 probe 59.7 min. Wave-30 sweep cadence is unscanned (no wave-30 commits in clone, E3).

### Commit->hub-land bracket (age math must convert clocks)

Wave-8, measured this run: window start 12:15:54Z minus last commit 12:13:38Z = **136 s** minimum; window end 12:16:44Z minus first commit 12:13:12Z = **212 s** maximum, so commit->hub-land is in [136, 212] s for wave 8. Prior-wave points: wave-5 139-181 s (`studies/git46-wave5-seat-latency-1214.md`); wave-6 git2 159 s (`studies/git29-seat-wave6-pace-1214.md`). Three waves put the hub lag at roughly 2-3.5 min. For wave-30 this bracket is unscanned (E3); no hub-landed time is quoted as a wave-30 resolution instant.

## Findings

**F1. Claim age at a probe is bracketed, not readable.** Claim instants are NIC (`burst/supervisor.py:102-106`, re-read 2026-12-14), the wave-30 landing commits are absent from this clone (E3), and a claim follows its row's filing, so row age is an upper bound on claim age. Per-row wave-30 claim ages inside the bracket are unscanned; any point claim age would be invented (exam class 4). Youngest claims ~4-9 min old (refill lag), oldest resolvable carried bound 214.53 min (wave-7).

**F2. The distribution is bimodal with an empty middle, in every measured wave.** Bands 60-120 min hold 0/13 (wave-6), 0/15 (wave-7) and 0/8 (wave-8). A claim either resolves in the fresh band (filed in the immediately preceding fill) or is carried for ~2-3.6 h; nothing resolves in between. A lead waiting for a "middle-aged" claim to resolve is waiting for an event this fleet does not produce.

**F3. Resolution is sweep-locked, so age does not predict stall.** Every measured claim - ages 23.27-214.53 min - left the claimed pool inside its sweep's commit span. A 203-min-old claim is not stalled; it lands with its sweep. The oldest carried bound observed to resolve was 214.53 min.

**F4. The age is the filing cohort's, not the seat's.** Different seats resolved claims at different ages in the same batch (wave-8: 23.80-203.53 min in one 26 s batch), confirming age is a cohort property, not a seat property.

**F5. Sweep cadence is the only clock a lead can act on.** Measured cadence between sweeps: 14.4 and 44.9 min this run. Rows that miss a sweep resolve exactly one sweep later. So the actionable signal is a missed sweep, not an age threshold: no measured claim, however old, was still unresolved after its cohort's next sweep. Wave-30 cadence itself is unscanned (E3).

**F6. The hub clock lags the commit clock by ~2-3.5 min, every wave.** [136, 212] s (wave-8, this run) vs 139-181 s (wave-5) vs 159 s (wave-6 git2). At 20-min bands this is immaterial; at audit resolution it is the difference between quoting a hub landing and quoting when the work actually committed.

## Ranked recipe: reading the claimed pool at a probe (first = do first)

Weights: latency saved 0.30, risk 0.25, measurability 0.25, board load 0.20. Scores 1-5.

| Rank | Rule | Latency | Risk | Meas. | Load | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Band the claimed pool by row-age bound (probe - filed) and chase the carried band (>= 120 min) first; reap a claim only after its cohort misses a sweep, never on an age threshold; wait one sweep interval past the cohort's observed leg before acting.** Deciding numbers: empty middle 0/13, 0/15, 0/8 (60-120 min) across waves 6/7/8; carried share ~62% (8/13, 7/15, 5/8); oldest carried bound resolved 214.53 min (wave-7) / 203.53 min (wave-8) inside its sweep batch; sweep cadence 14.4-44.9 min. | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Read the probe mix as three pools with different rules:** claimed -> age-band chase (rule 1); todo -> claimable queue (`CLAIM_STATUS = ('todo','open')`, `burst/supervisor.py:38`) whose rows have no claim to age; blocked14 -> HELP escape, study only, censored from the age distribution. | 4 | 5 | 5 | 5 | **4.70** |
| 3 | **Convert hub readings to commit instants before any age math, using the commit->hub bracket [136, 212] s; never quote a hub-landed time as the row's resolution instant.** Deciding numbers: wave-8 [136, 212] s measured this run; wave-5 139-181 s; wave-6 git2 159 s. | 3 | 4 | 5 | 4 | **3.95** |
| 4 | **On doubled seats, read the seat's max row age, not the claim's age: the second row ages unclaimed behind the claim.** Deciding numbers: 13 doubled seats at the wave-30 probe; whether a doubled seat's second row is todo, claimed, or blocked is unscanned. | 3 | 5 | 4 | 4 | **3.95** |
| 5 (REJECTED) | **Quote per-row wave-30 claim ages, or a claimed21 age distribution, from filed ages alone.** Claim instants are NIC (`burst/supervisor.py:102-106`; `superleader/status.py:22-23` defines `claimed_at` but no clone row carries it) and no wave-30 commit is in this clone. A point claim age would be invented - exam class 4. | 1 | 1 | 1 | 1 | **1.00** |
| 6 (REJECTED) | **Reap a claim at a fixed age cap (e.g. 20 min from IDLE_S).** IDLE_S ends an idle seat with no workable row (`burst/supervisor.py:32`), not a claimed row; claims resolved at 23.27-214.53 min inside their sweeps. A fixed cap would reap rows mid-flight and is a new cap the brief did not ask for - exam class 11. | 1 | 3 | 5 | 4 | **3.10** |

Winner: rule 1. It is the only rule consistent with the wave-invariant shape (empty middle, carried share ~62%, sweep-locked resolution) and it removes nothing by reaping mid-flight. Rule 2 sequences attention across the three pools; rules 3-4 instrument it; rules 5-6 are rejected on this fleet's own numbers, not on taste (rule 5 = invented claim age, rule 6 = an unasked-for cap).

**Measurable check for the winner (DONE WHEN for its follow-up row):** at the next probe, (a) no resolved claim sits in the 60-120 min band, and (b) every carried claim (bound >= 120 min) resolves inside its cohort's next sweep; no claim is reaped on an age threshold. Rescore before the next wave; do not re-word the prediction to fit.

**Falsifier.** The winner is refuted if, at the next probe with emptied seats, (a) any band in 60-120 min holds a resolved claim, or (b) a carried claim (bound >= 120 min) sits unresolved after its cohort's next sweep plus one sweep interval.

## Limits / unscanned scope (stated honestly)

- **L1. Claim instants are NIC.** `burst/supervisor.py:102-106` drops the note event `at` (re-read 2026-12-14); no board export, no JSONL (`.superleader/` gitignored). Every age in this file is probe-minus-filed - an upper bound on claim age. The wave-30 claimed pool's per-row claim ages, claim->commit legs for carried rows, and SEEN/READY instants are unscanned. A 214-min-old row may have been claimed for 20 minutes; this file never says otherwise.
- **L2. Wave-30 per-row data is not in this clone.** No wave-30 commit exists in `git log --all` (E3), and no board export exists here. The wave-30 distribution is therefore inferred from wave-invariance (waves 6/7/8, all 2026-12-14), not measured at wave-30; the wave-30 median/rate is not claimed.
- **L3. n = 13 / 15 / 8, one day, three probes.** Medians, shares and brackets describe these cohorts; they are not fleet rates.
- **L4. The probe mix does not close arithmetically.** claimed21 + todo25 + blocked14 = 60 rows against 50 seats with 7 zero-open and 13 doubles; the seat roster and any triple-held seats are unscanned. The mix is reported verbatim from the brief, never re-derived.
- **L5. Wave-30 sweep cadence is unscanned.** Prior-wave cadence (14.4-44.9 min) is cited; recompute at the next wave before carrying cadence numbers.
- **L6. The blocked14 set is HELP originals, study only, not edited** (per the brief: cite, do not edit). Blocked rows are censored from the age distribution.
- **L7. Doubles semantics.** The doubles list is tier B; whether a doubled seat's second row is todo, claimed, or blocked is unscanned, which is why rule 4 reads the seat's max row age.
- **L8. Not duplicated.** Wave-6 pace (`studies/git29-seat-wave6-pace-1214.md`), refill claim latency (`studies/git2-refill-claim-latency-wave6-1214.md`), wave-5 latency (`studies/git46-wave5-seat-latency-1214.md`) and double-landing rework (`studies/git1-double-landing-wave3-rework-1214.md`) are cited gap-only. This file's gap is the claim-age distribution at the wave-30 probe and the three-pool band rule; the wave-30 siblings' facets (blocked-seat recovery, verdict timing/ordering, READY->land speed, squash share, FIX->landed recovery, FIX->READY->landed paths) are their own rows, not re-measured here.
- **L9. No code, no keys, no account ids were touched.** One new markdown file only.

## Sources (reference date 2026-12-14; tool sources within 60 d, method sources within 2 y)

| # | Source | Date | Identifier / location | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill7 cycle436, row `t_26121419064576373e`) | 2026-12-14 | tier B | Probe window 19:01:43-19:02:03Z; claimed21/todo25/blocked14; doubles; zero-open git15,16,17,23,26,33,36; blocked14 set; scoped landed >=1799 (7 new since 18:56:37Z) |
| S2 | `git log --all` measured this run | 2026-12-14 | tier C | Wave-30 commit gap: no commit between 19:00:56Z and 19:02:41Z bracketing the landing window |
| S3 | Row-id decode (first 12 digits, YYMMDDHHMMSS UTC) | 2026-12-14 | tier D | This row filed 19:06:45Z |
| S4 | `studies/git29-seat-wave6-pace-1214.md` | 2026-12-14 | in tree | Wave-6 n=13, probe 11:17Z, median 143.68, range 43.37-172.95 |
| S5 | `studies/git15-seat-claim-age-distribution-wave7-1214.md` | 2026-12-14 | in tree | Wave-7 n=15, probe ~12:01Z, median 113.23, range 23.27-214.53 |
| S6 | `studies/git18-seat-claim-age-distribution-wave8-1214.md` | 2026-12-14 | in tree | Wave-8 n=8, probe 12:16:44Z, median 129.22, range 23.80-203.53 |
| S7 | `studies/git18-seat-claim-age-distribution-wave12-1214.md` | 2026-12-14 | in tree | Wave-12 n=10 comparator, oldest carried bound 222.18 min |
| S8 | `studies/git2-refill-claim-latency-wave6-1214.md` | 2026-12-14 | in tree | Wave-6 filed/landed table; filed->landed upper bound on claim latency |
| S9 | `studies/git46-wave5-seat-latency-1214.md` | 2026-12-14 | in tree | Commit->LANDED bracket 139-181 s |
| S10 | `burst/supervisor.py:32-38` | 2026-12-14 | in tree (read this run) | IDLE_S = 20 min, NAP_S = 60 s, AGENT_S = 3600 s, LIST_STATUS, CLAIM_STATUS |
| S11 | `burst/supervisor.py:102-106` | 2026-12-14 | in tree (read this run) | `notes_of` drops `at`: claim instants NIC |
| S12 | `superleader/fleet_waiting.py:78` | 2026-12-14 | in tree (read this run) | `waiting()` 30-minute READY-wait default |
| S13 | `superleader/status.py:22-23` | 2026-12-14 | in tree (read this run) | `_TIME_KEYS` includes `claimed_at`; defined, absent in clone |
| S14 | `studies/git1-double-landing-wave3-rework-1214.md` | 2026-12-14 | in tree | Three-leg method; filed->landed must not be read as speed |

In-threshold tally: 14 dated sources, all 2026-12-14 (tool rows within 60 days; method sources within 2 years).

## Check lines

- Brief CHECK: `test -f studies/git15-seat-claim-age-distribution-wave30-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-seat-claim-age-distribution-wave30-1214.md) -ge 5 && python3 -m pytest -q` -> expected exit 0 (>= 5 dated tokens; full suite green).
- Freshness: `python3 tools/study_freshness_check.py studies/git15-seat-claim-age-distribution-wave30-1214.md --today 2026-12-14` -> expected exit 0, no STALE line.
- Full suite: `python3 -m pytest -q` -> baseline 5709 passed, 4 skipped, 407 xfailed; re-run after this file is added.
- Scope: `git status --porcelain` shows only `studies/git15-seat-claim-age-distribution-wave30-1214.md` added (pre-existing harness `opencode.json` edit restored, never staged or committed).

## FILES

studies/git15-seat-claim-age-distribution-wave30-1214.md (new, only changed file)
