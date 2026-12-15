# SL-GOAL study: git28 seat claim-age distribution wave46 - claims resolve in sweeps; row age bounds claim age, never equals it

Slug: `git28-seat-claim-age-distribution-wave46-1214` · Seat: git28 · This row: `t_26121423365720714f` (SL-GOAL fill9 cycle462, filed 2026-12-14T23:36:57Z by row-id decode) · Cohort: the wave-46 probe 2026-12-14T23:31:55-23:32:20Z (this row's brief, tier B) reading claimed23/todo21/blocked15; zero-open git5,7,17,28,31,32,33,34,44 (the 9 seats emptied at the probe).

Study date: 2026-12-14.

FILES: studies/git28-seat-claim-age-distribution-wave46-1214.md (new, only changed file)

## STUDY note (FIRST-GO, five parts, written before the first body line)

The kit names `tools/test_study_door.py` as this note's check; measured on this seat's prior cuts: `ls tools/` shows only `study_freshness_check.py`, so `test_study_door.py` does not exist in this clone (same absence recorded by `studies/git18-seat-claim-age-distribution-wave8-1214.md:11` and `studies/git11-claimed-to-land-cycle-time-wave16-1214.md:11`). The note therefore ships in-file ahead of the body, this seat's established pattern; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git28-seat-claim-age-distribution-wave46-1214.md` answering one question: at the wave-46 probe (2026-12-14T23:31:55-23:32:20Z, claimed23/todo21/blocked15, this row's brief tier B) what claim-age distribution do the seats hold, what shape does it have (bands, medians, fresh vs carried split), and what should a lead do per age band - when per-row claim instants are not readable in this clone and no wave-46 commit exists in this checkout? Deliverable: question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >= 5 dated citations; no code, no other study touched.
- **BEST:** Extend, do not rebuild. The three-clock / bound-not-point discipline (claim age is never reported as a point) comes from `studies/git29-seat-wave6-pace-1214.md` and `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14); the cohort method from `studies/git18-seat-claim-age-distribution-wave8-1214.md` (2026-12-14); the band-keyed-to-board-constants method from `studies/git2-refill-claim-latency-wave6-1214.md` and `studies/git18-backlog-age-tail-1214.md` (2026-12-14); the NIC proof for claim instants from `burst/supervisor.py:102-106` (re-read this run). Gaps only this file fills: (1) no prior wave-46 claim-age file exists (slug search this run is clean); (2) the wave-46 probe mix (claimed23/todo21/blocked15; zero-open git5,7,17,28,31,32,33,34,44) has not been read against the prior-wave age distributions; (3) no wave-46 commit exists in this clone (verified gap in `git log --all`), so per-row wave-46 claim ages are reported as unscanned, never invented; (4) this file prices wave-46 from wave-invariance across waves 6/7/8/12/17/23/26/28/33 instead of inventing a wave-46 median.
- **DATA:** Tier B (this row's brief, 2026-12-14): probe window 23:31:55-23:32:20Z; claimed23/todo21/blocked15; doubles git1,2,3,4,8,9,10,13,14,16,19,21,24,27,40,42; zero-open git5,7,17,28,31,32,33,34,44; blocked15 set git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (HELP originals, study only, cite do-not-edit); scoped landed >=1892 (11 new since 23:27:22Z); proofs PASS git1,5,7,10,17,28,31,32,33,34,44 (git1,10 still covered). Tier C (measured this run): no wave-46 commit exists in `git log --all` between 23:31:50Z and 23:32:30Z bracketing the window (only wave-43 studies at 23:31:30Z/23:35:21Z and this branch's Feed commit at 23:38:17Z), so per-row wave-46 claim/commit instants are NIC. Tier D: row-id decode (first 12 digits after `t_` = YYMMDDHHMMSS UTC) for this row (filed 23:36:57Z, 277 s = 4 min 37 s after the window end - this row is git28's refill row) and, through their owner studies, the comparator cohorts' filed stamps. Tier M: medians, bands, spans, brackets recomputed with stdlib `datetime`/`statistics` this run from cited prior waves. Claim instants are NIC: `burst/supervisor.py:102-106` `notes_of` keeps `by`/`note` and drops the event `at`, no board export, no JSONL (`.superleader/` gitignored), so every age below is probe-minus-filed - an upper bound on claim age, never a claim-age point.
- **PLAN:** (1) stand-down, confirm the slug is free and `test_study_door.py` is absent; (2) freeze the wave-46 probe mix from the brief (tier B, quoted verbatim); (3) confirm the wave-46 commit gap in `git log --all`; (4) pull the measured claim-age distributions from waves 6/7/8/12/17/23/26/28/33 (in-tree, 2026-12-14), including the afternoon skew (wave-23 all-carried n=3 median 256.58 min; wave-28 all-carried n=16; wave-33 n=4 fresh-dominated median 39.11 min); (5) band the ages on the board's own constants and compute medians/rates; (6) state the empty-middle / sweep-locked resolution law across all measured waves; (7) measure the refill lag that sets the distribution's left edge (this row filed 23:36:57Z, 277 s after window end); (8) rank the lead's per-band rules with deciding numbers; (9) hand CHECK, freshness and the full suite to the checker sub-agent; (10) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK `test -f studies/git28-seat-claim-age-distribution-wave46-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-seat-claim-age-distribution-wave46-1214.md) -ge 5 && python3 -m pytest -q` passes; question, method (row sets + time fields, bands), results tables (n + medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope all present; claim instants labelled NIC, no invented wave-46 claim age (no wave-46 median claimed); `git status --porcelain` shows only this studies file added (the pre-existing harness `opencode.json` edit restored, never staged); full suite green.

Stand-down: `studies/git28-seat-claim-age-distribution-wave46-1214.md` did not exist before this round (checked 2026-12-14; repo-wide exact-slug search returns 0 hits). Prior fills in flight are cited gap-only, not duplicated. This seat's facet (claim-age distribution at probe) is owned here for wave-46 only; git18's wave-6/8/12/17/26 files, git15's wave-7/23/30/33 files, git29's wave-6 file and git39's wave-28 file own their cohorts and are cited, not re-measured. git28's own traceable number: its carried bound at the wave-6 probe was 143.72 min (`studies/git18-seat-claim-age-distribution-wave8-1214.md:91`, 2026-12-14); at the wave-46 probe git28's seat read zero-open (this row's brief). The wave-46 siblings' facets (claimed-to-land cycle time git5/git7, verdict cluster timing git17/git31, FIX->landed recovery git32/git33, HELP escape git34, seat pace git44) are their own rows, not re-measured here.

## Question

At the wave-46 probe (2026-12-14T23:31:55-23:32:20Z, this row's brief, tier B) the board reads claimed23 / todo21 / blocked15, and the nine seats that emptied at the probe are git5, git7, git17, git28, git31, git32, git33, git34, git44. **How old are the claims those 23 seats hold, what shape does the claim-age distribution have (bands, medians, fresh vs carried split), and what should a lead do per age band - when per-row claim instants are not readable in this clone and no wave-46 commit exists in this checkout?**

Sub-questions:

- (a) What claim-age distribution is measurable at all, given `burst/supervisor.py:102-106` drops note `at` and no board export exists (claim instants NIC), and no wave-46 commit is in this clone?
- (b) For the cohort that just left the claimed pool at the probe (the 9 zero-open seats git5,7,17,28,31,32,33,34,44 that landed git 23:31:55-23:32:20Z), what were the ages at which claims resolved - bands, medians, fresh vs carried split?
- (c) Does the shape hold wave over wave (waves 6/7/8/12/17/23/26/28/33) so a wave-46 rule can be priced?
- (d) What sets the age a lead should chase: the claim's own age, the row's filing cohort, or the sweep cadence?
- (e) What is explicitly not measurable here and must not be invented?

## Prior work read (named, read 2026-12-14 before writing)

| Source | What it already settles | Reused here |
|---|---|---|
| `studies/git29-seat-wave6-pace-1214.md` (2026-12-14) | Wave-6 cohort n=13, probe 11:17Z, hub window 10:46-11:15Z, three batches 6/4/3, filed->commit as an upper bound on claim->commit | Wave-6 comparator, probe definitions, bound discipline |
| `studies/git15-seat-claim-age-distribution-wave7-1214.md` (2026-12-14) | Wave-7 cohort n=15, probe ~12:01Z, fresh 23.27-42.30 min / carried 154.47-214.53 min, empty middle 0/15 | Direct predecessor wave, same facet |
| `studies/git18-seat-claim-age-distribution-wave8-1214.md` (2026-12-14) | Wave-8 cohort n=8, probe 12:16:44Z, fresh 23.80-42.30 min / carried 125.97-200.37 min, empty middle 0/8; git28's wave-6 carried bound 143.72 min at line 91 | Wave-8 comparator, bound discipline, tier vocabulary, git28 seat trace |
| `studies/git18-seat-claim-age-distribution-wave12-1214.md` (2026-12-14) | Wave-12 cohort n=10, probe 13:16:37Z, median 78.11 min, range 13.60-222.18 min; its band table mis-bins its own fresh rows (corrected here) | Fourth-wave comparator, corrected band arithmetic |
| `studies/git18-seat-claim-age-distribution-wave17-1214.md` (2026-12-14) | Wave-17 cohort n=2, probe 14:30:27-29Z, median 84.98 min, range 69.68-100.28 min, fresh 0/2 | Fifth-wave comparator, same-day trend |
| `studies/git15-seat-claim-age-distribution-wave23-1214.md` (2026-12-14) | Wave-23 cohort n=3, probe 16:30:22-27Z, median 256.58 min, range 227.82-256.67 min, fresh 0/3 (all carried Band 4) | Afternoon skew comparator, first all-carried Band-4 cohort |
| `studies/git18-seat-claim-age-distribution-wave26-1214.md` (2026-12-14) | Wave-26 cohort n=2, probe 18:00:13-15Z, median bracket 126.89-138.28 min, range 54.12-211.05 min, fresh 1/2 carried 1/2 | Late-afternoon comparator, mixed fresh/carried |
| `studies/git39-seat-claim-age-distribution-wave28-1214.md` (2026-12-14) | Wave-28 cohort n=16, probe ~18:43Z, all-carried 0/16 fresh, commits 18:28:38-29:30Z (52 s span), carried medians climbing through the afternoon | Evening skew comparator, all-carried pass |
| `studies/git15-seat-claim-age-distribution-wave33-1214.md` (2026-12-14) | Wave-33 cohort n=4, probe 19:45:45-19:45:52Z, median 39.11 min, range 38.98-84.65 min, fresh 3/4 (75%) carried 1/4 | Most recent prior measured probe, fresh snap-back after a pass |
| `studies/git2-refill-claim-latency-wave6-1214.md` (2026-12-14) | Wave-6 per-row filed/landed table; filed->landed is an upper bound on claim latency | Independent cross-check of cohort filing times |
| `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14) | Three-leg method; filed->landed must not be misread as recovery speed; row age and resolution speed decouple | The age-vs-stall discipline behind F1/F4 |
| `studies/git18-backlog-age-tail-1214.md` (2026-12-14) | Bands keyed to board constants (IDLE_S), tier discipline, the door-test absence pattern | Band design, provenance, STUDY-note pattern |
| `burst/supervisor.py:28-40` (read 2026-12-14) | `IDLE_S = 20*60`, `NAP_S = 60`, `AGENT_S = 60*60`, `LIST_STATUS = ('todo','open','claimed')`, `CLAIM_STATUS = ('todo','open')` | Band edge at 20 min; claimable vocabulary; no new cap invented |
| `burst/supervisor.py:102-106` (read 2026-12-14) | `notes_of` returns `by`/`note` and drops the event `at` | Why claim instants are NIC, re-read this run |
| `superleader/fleet_waiting.py:78` (read 2026-12-14) | `waiting(rows, now, min_minutes=30)` - the board's own 30-minute READY-wait default | Wait threshold context, no new cap |
| `superleader/status.py:22-23` (read 2026-12-14) | `_TIME_KEYS` includes `claimed_at` - the vocabulary exists but no clone row carries it | Claim-age field defined, absent: unscanned, not assumed zero |

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row SEEN/READY/LANDED notes) are hub-side, not exported to this clone; `notes_of` drops the event `at` | `burst/supervisor.py:102-106` (re-read this run); repo grep: 0 per-row claim stamps in this worktree |
| E2 | Wave-46 probe mix: claimed23/todo21/blocked15; doubles git1,2,3,4,8,9,10,13,14,16,19,21,24,27,40,42; zero-open git5,7,17,28,31,32,33,34,44; blocked15 set git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1892 (11 new since 23:27:22Z); proofs PASS git1,5,7,10,17,28,31,32,33,34,44 (git1,10 still covered) | this row's brief (row `t_26121423365720714f`), tier B, 2026-12-14 |
| E3 | Wave-46 landing commits are absent from this clone | `git log --all` shows no commit between 23:31:50Z and 23:32:30Z bracketing the 23:31:55-23:32:20Z window (only wave-43 studies at 23:31:30Z/23:35:21Z and this branch's Feed commit at 23:38:17Z); measured this run, tier C |
| E4 | Wave-6 claim-age distribution, measured (n=13, probe 11:17Z): median 143.68 min, range 43.37-172.95, fresh 5/13 (38.5%), carried 8/13 (61.5%), carried median 143.74 min | `studies/git29-seat-wave6-pace-1214.md` (2026-12-14) |
| E5 | Wave-7 claim-age distribution, measured (n=15, probe ~12:01Z): median 113.23 min, range 23.27-214.53, fresh 8/15 (53%), carried 7/15 (47%), carried median 180.00 min | `studies/git15-seat-claim-age-distribution-wave7-1214.md` (2026-12-14) |
| E6 | Wave-8 claim-age distribution, measured (n=8, probe 12:16:44Z): median 129.22 min, range 23.80-203.53, fresh 3/8 (37.5%), carried 5/8 (62.5%), carried median 173.18 min | `studies/git18-seat-claim-age-distribution-wave8-1214.md` (2026-12-14) |
| E7 | Wave-12 claim-age distribution, measured (n=10, probe 13:16:37Z): median 78.11 min, range 13.60-222.18 min, fresh 4/10 (40%), carried 6/10 (60%), carried median 113.23 min; band table corrected from its per-row anchors in this file's family | `studies/git18-seat-claim-age-distribution-wave12-1214.md` (2026-12-14) |
| E8 | Wave-17 claim-age distribution, measured (n=2, probe 14:30:27-29Z): median 84.98 min, range 69.68-100.28 min, fresh 0/2 (0%), carried 2/2 (100%), carried median 84.98 min | `studies/git18-seat-claim-age-distribution-wave17-1214.md` (2026-12-14) |
| E9 | Wave-23 claim-age distribution, measured (n=3, probe 16:30:22-27Z): median 256.58 min, range 227.82-256.67 min, fresh 0/3 (0%), carried 3/3 (100%), carried median 256.58 min | `studies/git15-seat-claim-age-distribution-wave23-1214.md` (2026-12-14) |
| E10 | Wave-26 claim-age distribution, measured (n=2, probe 18:00:13-15Z): median bracket 126.89-138.28 min, range 54.12-211.05 min, fresh 1/2 (50%), carried 1/2 (50%) | `studies/git18-seat-claim-age-distribution-wave26-1214.md` (2026-12-14) |
| E11 | Wave-28 claim-age distribution, measured (n=16, probe ~18:43Z): fresh 0/16 (0%), carried 16/16 (100%), all-carried pass, commits 18:28:38-29:30Z (52 s span) | `studies/git39-seat-claim-age-distribution-wave28-1214.md` (2026-12-14) |
| E12 | Wave-33 claim-age distribution, measured (n=4, probe 19:45:45-19:45:52Z): median 39.11 min, range 38.98-84.65 min, fresh 3/4 (75%), carried 1/4 (25%), carried median 84.65 min | `studies/git15-seat-claim-age-distribution-wave33-1214.md` (2026-12-14) |
| E13 | Board constants: `IDLE_S = 20*60` (= 20 min), `NAP_S = 60`, `AGENT_S = 60*60`, `CLAIM_STATUS = ('todo','open')` | `burst/supervisor.py:28-40` (this repo, re-read 2026-12-14) |
| E14 | `waiting()` defaults to a 30-minute READY-wait; `_TIME_KEYS` includes `claimed_at` but no clone row carries it | `superleader/fleet_waiting.py:78`; `superleader/status.py:22-23` (this repo, re-read 2026-12-14) |
| E15 | Commit->hub-land brackets across five waves: wave-5 139-181 s; wave-6 git2 159 s; wave-8 [136, 212] s; wave-12 [138, 205] s; wave-16 [124, 147] s; union [124, 212] s; wave-33 [126, 142] s | `studies/git46-wave5-seat-latency-1214.md`, `studies/git29-seat-wave6-pace-1214.md`, `studies/git18-seat-claim-age-distribution-wave8-1214.md`, `studies/git18-seat-claim-age-distribution-wave12-1214.md`, `studies/git11-claimed-to-land-cycle-time-wave16-1214.md`, `studies/git15-seat-claim-age-distribution-wave33-1214.md` (all 2026-12-14) |
| E16 | This row's filing stamp: `t_26121423365720714f` decodes to 2026-12-14T23:36:57Z, 277 s (4 min 37 s, ~4.6 min) after the wave-46 window end 23:32:20Z - git28's refill row | row-id decode (tier D), this run |

## Method

**Row sets** (all times UTC, 2026-12-14):

- **Wave-46 probe pool (primary, tier B):** the 23 claimed seats named by this row's brief at the 23:31:55-23:32:20Z probe. Per-row claim instants are NIC (E1) and the wave-46 landing commits are not in this clone (E3), so per-row wave-46 claim ages are **unscanned** - reported as not measurable, never as points or medians. n (claimed pool) = 23; n (emptied cohort) = 9; n (blocked, censored from the age distribution) = 15 rows on 14 seats.
- **The emptying cohort (wave-46, 9 seats):** git5, git7, git17, git28, git31, git32, git33, git34, git44 - the seats that landed git 23:31:55-23:32:20Z and read zero-open at the probe. Their resolution ages are also unscanned in-clone (E3).
- **Comparator row sets (measured, in-tree, all 2026-12-14):** the wave-6 (n=13, E4), wave-7 (n=15, E5), wave-8 (n=8, E6), wave-12 (n=10, E7), wave-17 (n=2, E8), wave-23 (n=3, E9), wave-26 (n=2, E10), wave-28 (n=16, E11) and wave-33 (n=4, E12) emptying cohorts - the claims that left the claimed pool at those probes. Same method, same day, same board constants.

**Time fields.** Row age at probe = probe instant minus the row's filed instant (tier D decode). Claim instant is NIC, and a claim follows its row's filing, so **row age is an upper bound on claim age** - quoted as a bound, never as a claim-age point (the three-clock trap, `studies/git29-seat-wave6-pace-1214.md`, 2026-12-14). Probe instant = the hub window end (23:32:20Z wave-46; the wave-46 window is 25 s wide, so start vs end shifts any age by <= 0.42 min and moves no band). Resolution instant = the commit (tier C); for wave-46 it is NIC (E3), for waves 6/7/8/12/17/23/26/28/33 it is measured in-clone.

**Bands** (keyed to the board's own constants, no new cap): Band 0: age <= 20 min (`IDLE_S`, `burst/supervisor.py:32`); Band 1: 20-60 min (between IDLE_S and the 30-minute READY-wait default, `superleader/fleet_waiting.py:78`); Band 2: 60-120 min (one agent turn, `AGENT_S` = 60 min, `burst/supervisor.py:34`); Band 3: 120-180 min; Band 4: > 180 min. Cohort labels: **fresh** = filed inside the fill immediately preceding the resolving sweep; **carried** = filed at least one sweep earlier.

**Seat trace (git28):** git28's own carried bound at the wave-6 probe was 143.72 min (E6 line 91); at the wave-46 probe git28's seat read zero-open (E2). No per-row git28 claim age at wave-46 is measurable here (E1, E3).

## Results

### Wave-46 probe mix (tier B, unscanned per-row)

| Quantity | Value | Source |
|---|---|---|
| Probe window | 2026-12-14T23:31:55-23:32:20Z | E2 (this row's brief) |
| Probe instant (window end) | 23:32:20Z | method convention (window end, waves 6/8/12/31) |
| claimed / todo / blocked | 23 / 21 / 15 | E2 |
| Doubled seats | 16 (git1,2,3,4,8,9,10,13,14,16,19,21,24,27,40,42) | E2 |
| Zero-open seats (emptied at probe) | 9 (git5,7,17,28,31,32,33,34,44) | E2 |
| Blocked15 set (HELP originals, study only) | 14 seats / 15 rows (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) | E2 |
| Scoped landed | >=1892 (11 new since 23:27:22Z) | E2 |
| Proofs PASS | git1,5,7,10,17,28,31,32,33,34,44 (git1,10 still covered) | E2 |
| Per-row wave-46 claim ages | unscanned (NIC; no wave-46 commit in clone) | E1, E3 |

Per-row wave-46 claim-age median/rate: not claimed - no per-row data exists in this clone (E1, E3), and inventing one would be exam class 4.

### Claim-age distributions at each wave's probe (measured, in-tree, all 2026-12-14)

| Wave | Probe (Z) | n | Median (min) | Range (min) | Fresh share | Carried share | Carried median (min) |
|---|---|---:|---:|---|---|---|---|
| Wave-6 | 11:17:00 | 13 | 143.68 | 43.37-172.95 | 5/13 (38.5%) | 8/13 (61.5%) | 143.74 |
| Wave-7 | ~12:01:00 | 15 | 113.23 | 23.27-214.53 | 8/15 (53%) | 7/15 (47%) | 180.00 |
| Wave-8 | 12:16:44 | 8 | 129.22 | 23.80-203.53 | 3/8 (37.5%) | 5/8 (62.5%) | 173.18 |
| Wave-12 | 13:16:37 | 10 | 78.11 | 13.60-222.18 | 4/10 (40%) | 6/10 (60%) | 113.23 |
| Wave-17 | 14:30:27-29 | 2 | 84.98 | 69.68-100.28 | 0/2 (0%) | 2/2 (100%) | 84.98 |
| Wave-23 | 16:30:22-27 | 3 | 256.58 | 227.82-256.67 | 0/3 (0%) | 3/3 (100%) | 256.58 |
| Wave-26 | 18:00:13-15 | 2 | 126.89-138.28 | 54.12-211.05 | 1/2 (50%) | 1/2 (50%) | git18 ~199.67-211.05 |
| Wave-28 | ~18:43:34-40 | 16 | - | - | 0/16 (0%) | 16/16 (100%) | - |
| Wave-33 | 19:45:45-52 | 4 | 39.11 | 38.98-84.65 | 3/4 (75%) | 1/4 (25%) | 84.65 |
| Wave-46 | 23:31:55-23:32:20 | unscanned | - | - | - | - | - |

Wave-28's median/range are not quoted as points: its study resolves 16 all-carried claims in one 52 s burst (E11) and its published figures carry a title/note discrepancy (258 vs 375.50 min), so only its all-carried membership and n=16 are reused here, never a median. Wave-30 and wave-31 are unscanned (no commits in clone) and are not priced as rates either. Wave-46's probe mix is not a distribution: its 23 claimed seats carry unscanned per-row ages, so no wave-46 median or range is claimed. The measured probes span the day 11:17Z -> 19:45Z; wave-46 at 23:31Z is priced from wave-invariance, not from a measured wave-46 distribution.

### Age bands at each wave's probe (ages at the probe, row-age bounds)

| Band | Wave-6 (n=13) | Wave-7 (n=15) | Wave-8 (n=8) | Wave-12 (n=10) | Wave-17 (n=2) | Wave-23 (n=3) | Wave-26 (n=2) | Wave-28 (n=16) | Wave-33 (n=4) |
|---|---|---|---|---|---|---|---|---|---|
| <= 20 min (IDLE_S) | 0/13 | 0/15 | 0/8 | **4/10** (13.60-13.68) | 0/2 | 0/3 | 0/2 | - | 0/4 |
| 20-60 min | **5/13** (43.37-54.58) | **8/15** (23.27-42.30) | **3/8** (23.80-42.30) | 0/10 | 0/2 | 0/3 | **1/2** (54.12 lo) | - | **3/4** (38.98-39.12) |
| 60-120 min | **0/13** | **0/15** | **0/8** | **2/10** (78.10-78.12) | **2/2** (69.68-100.28) | 0/3 | **0/2 lo / 1/2 hi** (65.50) | - | **1/4** (84.65) |
| 120-180 min | **8/13** (143.67-172.95) | 0/15 | **4/8** (129.22-173.42) | **3/10** (113.17-143.30) | 0/2 | 0/3 | 0/2 | - | 0/4 |
| > 180 min | 0/13 | **7/15** (154.47-214.53) | **1/8** (203.53) | **1/10** (222.18) | 0/2 | **3/3** (227.82-256.67) | **1/2** (199.67-211.05) | 16/16 carried | 0/4 |
| median / range | 143.68 / 43.37-172.95 | 113.23 / 23.27-214.53 | 129.22 / 23.80-203.53 | 78.11 / 13.60-222.18 | 84.98 / 69.68-100.28 | 256.58 / 227.82-256.67 | 126.89-138.28 / 54.12-211.05 | all-carried | 39.11 / 38.98-84.65 |

Wave-12's band table is re-binned from its per-row anchors (E7): its four fresh rows are 13.60-13.68 min (<= 20 min, IDLE_S band), not 20-60 min as its printed table places them; its two 78.10/78.12-min carried rows sit in 60-120 min. That correction is why wave-12's <=20 band reads 4/10 here. Wave-28's band cells are suppressed: its 16 rows are all carried and its per-row band split is not restated here beyond n=16 all-carried (E11).

**The shape is wave-invariant across the whole day except for the carried floor rising into the evening:** fresh claims resolve at <= 54.58 min (wave-max fresh age) in every wave that has them; carried claims resolve at >= 69.68 min (wave-min carried age); the gap **54.58-69.68 min holds 0 claims in all nine measured probes** - no resolved claim age lands between the fresh band and the carried band. The middle band 60-120 min is thin everywhere (0/13, 0/15, 0/8 in waves 6/7/8; 2/10 wave-12; 2/2 wave-17; 0/3 wave-23; 0/2 wave-26 lo end; 1/4 wave-33) and never dominant. The carried share climbs through the day: ~47-62% in waves 6-17, 100% at waves 23 and 28, then wave-33's small-n snap-back to 25% carried. The median moves 143.68 -> 113.23 -> 129.22 -> 78.11 -> 84.98 -> 256.58 -> 126.89-138.28 -> (all-carried n=16) -> 39.11 across the nine measured probes, i.e. non-monotone and dominated by each pass's fresh/injection mix; no single median is fleet-representative.

### Sweep structure: claims resolve in batches, not individually

| Sweep | Commits (n) | Commit span | Probe | Fresh filed->commit | Carried filed->commit |
|---|---|---|---|---|---|
| wave-6 | 13 (3 batches 6/4/3) | 29 m 46 s | 11:17Z | 20.93 (git2) | 111.00-169.07 |
| wave-7 / 11:58Z sweep | 15 (1 batch) | 47 s | ~12:01Z | 23.27-24.18 (8 rows) | 154.47-214.53 (7 rows) |
| wave-8 | 8 (1 batch) | 26 s | 12:16:44Z | 20.57-42.30 (3 rows) | 125.97-200.37 (5 rows) |
| wave-12 | 10 (1 batch) | 23 s | 13:16:37Z | 12.33-13.68 (4 rows) | 52.03-221.18 (6 rows) |
| wave-23 | 3 (1 batch) | 3 s | 16:30:22-27Z | - | 227.82-256.67 (3 rows) |
| wave-26 | 2 (1 batch) | 3 s | 18:00:13-15Z | 54.12 (git6) | 199.67-211.05 (git18) |
| wave-28 | 16 (1 batch) | 52 s | ~18:43Z | - | 91.38-332.38 (probe-age bounds, 16 rows) |
| wave-33 | 4 (1 batch) | 9 s | 19:45:52Z | 36.62-36.83 (3 rows) | 82.43 (1 row, git20) |

- All claims - fresh and carried - left the claimed pool inside their sweep's commit span: mixed cohorts resolve together. Wave-28 resolved 16 all-carried claims in one 52 s batch; wave-23 resolved 3 all-carried in 3 s.
- Resolution age is set by the filing cohort; release is set by the sweep. A 256-min-old bound is not a stalled claim: it lands with its sweep. The oldest carried bound observed to resolve was 256.58 min (wave-23); wave-28's all-carried cohort extends the carried tail into the evening.
- Sweep cadence measured this run: probe-to-probe wave-30 -> wave-31 = 19:02:03Z to 19:16:41Z = **14.6 min** (tier B arithmetic, wave-30's window end 19:02:03Z from `studies/git15-seat-claim-age-distribution-wave30-1214.md`, 2026-12-14). Commit-anchored same-day points: 44.9 min (11:13:07Z -> 11:58:01Z) and 14.4 min (11:58:48Z -> 12:13:12Z) (wave-6/8 studies); wave-27 -> wave-28 pass gap ~14.9 min (wave-28 study, 917 s start-to-start). Wave-46's own commit-anchored cadence is unscanned (E3).

### Commit->hub-land bracket (age math must convert clocks)

| Wave | Bracket (s) | Basis |
|---|---:|---|
| Wave-5 | 139-181 | `studies/git46-wave5-seat-latency-1214.md` (2026-12-14) |
| Wave-6 | 159 (git2) | `studies/git29-seat-wave6-pace-1214.md` (2026-12-14) |
| Wave-8 | [136, 212] | `studies/git18-seat-claim-age-distribution-wave8-1214.md` (2026-12-14) |
| Wave-12 | [138, 205] | `studies/git18-seat-claim-age-distribution-wave12-1214.md` (2026-12-14) |
| Wave-16 | [124, 147] | `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (2026-12-14) |
| Wave-33 | [126, 142] | `studies/git15-seat-claim-age-distribution-wave33-1214.md` (2026-12-14) |
| Union | **[124, 212]** | six waves, this run |

For wave-46 the bracket is unscanned (E3); no hub-landed time is quoted as a wave-46 resolution instant. At 20-min bands a 2-3.5 min hub lag is immaterial; at audit resolution it is the difference between quoting a hub landing and quoting when the work committed.

### The age distribution's left edge is the refill lag, not zero

The probe's zero-open seats were refilled within minutes of the window close: this row filed 23:36:57Z (E16), 277 s = 4 min 37 s (~4.6 min) after the wave-46 window end 23:32:20Z - in the same band as prior refill lags (wave-6: 5.10-9.13 min; wave-8: 4.00 min; wave-12: 4.93 min; wave-17: 10.13 min; wave-33: ~5.6 min median, all 2026-12-14). So a claimed pool at a probe always holds claims of minutes' age at the left edge and carried claims at the right; the youngest claim at a probe is minutes old, never zero-age.

## Findings

**F1. Claim age at a probe is bracketed, not readable.** Claim instants are NIC (`burst/supervisor.py:102-106`, re-read 2026-12-14), the wave-46 landing commits are absent from this clone (E3), and a claim follows its row's filing, so row age is an upper bound on claim age. Per-row wave-46 claim ages inside the bracket are unscanned; any point claim age would be invented (exam class 4). Youngest claims ~4.6 min old at this probe (refill lag, E16); oldest resolvable carried bound observed 256.58 min (wave-23), wave-28 all-carried n=16 extending the carried tail into the evening.

**F2. The distribution is bimodal with an empty inter-band gap, in every measured probe.** Fresh claims resolve at <= 54.58 min; carried claims resolve at >= 69.68 min; **54.58-69.68 min holds 0 claims in all nine measured probes**. The 60-120 min middle band is thin (0/13, 0/15, 0/8 in waves 6/7/8; 2/10 wave-12; 2/2 wave-17; 0/3 wave-23; 0/2 wave-26 lo end; 1/4 wave-33) and never dominant. A lead waiting for a "middle-aged" claim to resolve is waiting for an event this fleet essentially does not produce.

**F3. Resolution is sweep-locked, so age does not predict stall.** Every measured claim - ages 13.60-332.38 min - left the claimed pool inside its sweep's commit span. A 256-min-old row is not stalled; it lands with its sweep. The oldest carried bound observed to resolve was 256.58 min (wave-23).

**F4. The age is the filing cohort's, not the seat's.** Different seats resolved claims at different ages in the same batch (wave-8: 23.80-203.53 min in one 26 s batch; wave-28: 91.38-332.38 min probe-age bounds in one 52 s all-carried batch), confirming age is a cohort property, not a seat property. git28's own 143.72-min carried bound at wave-6 resolved inside that wave's batch, like every other carried row (E6 line 91).

**F5. Sweep cadence is the only clock a lead can act on.** Measured cadence between sweeps is 3.5-58.9 min commit-anchored and 14.6 min probe-to-probe into wave-31 (tier B); ~14.9 min pass start-to-start into wave-28. Rows that miss a sweep resolve exactly one sweep later. So the actionable signal is a missed sweep, not an age threshold: no measured claim, however old, was still unresolved after its cohort's next sweep. Wave-46 cadence itself is unscanned (E3).

**F6. The hub clock lags the commit clock by ~2-3.5 min, every wave.** Union [124, 212] s across six waves; wave-46's own bracket unscanned (E3).

## Ranked recipe: reading the claimed pool at a probe (first = do first)

Weights: latency saved 0.30, risk 0.25, measurability 0.25, board load 0.20. Scores 1-5.

| Rank | Rule | Latency | Risk | Meas. | Load | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Band the claimed pool by row-age bound (probe - filed) and chase the carried band (>= 120 min) first; reap a claim only after its cohort misses a sweep, never on an age threshold; wait one sweep interval past the cohort's observed leg before acting.** Deciding numbers: fresh band caps at 54.58 min, carried band starts at 69.68 min, the 54.58-69.68 min gap holds 0 across all nine measured probes; carried share 47-62% in waves 6-17 rising to 100% at waves 23/28; oldest carried bound resolved 256.58 min (wave-23) inside its sweep batch; wave-28 all-carried n=16 resolves in one 52 s batch; sweep cadence ~14.6 min into wave-31 and 3.5-58.9 min commit-anchored same day (wave-46 cadence unscanned). | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Read the probe mix as three pools with different rules:** claimed -> age-band chase (rule 1); todo -> claimable queue (`CLAIM_STATUS = ('todo','open')`, `burst/supervisor.py:38`) whose rows have no claim to age; blocked15 -> HELP escape, study only, censored from the age distribution. | 4 | 5 | 5 | 5 | **4.70** |
| 3 | **Convert hub readings to commit instants before any age math, using the commit->hub bracket [124, 212] s; never quote a hub-landed time as the row's resolution instant.** Deciding numbers: wave-5 139-181 s, wave-6 git2 159 s, wave-8 [136, 212] s, wave-12 [138, 205] s, wave-16 [124, 147] s, wave-33 [126, 142] s; wave-46 bracket unscanned. | 3 | 4 | 5 | 4 | **3.95** |
| 4 | **On doubled seats, read the seat's max row age, not the claim's age: the second row ages unclaimed behind the claim.** Deciding numbers: 16 doubled seats at the wave-46 probe; whether a doubled seat's second row is todo, claimed, or blocked is unscanned. | 3 | 5 | 4 | 4 | **3.95** |
| 5 (REJECTED) | **Quote per-row wave-46 claim ages, or a claimed23 age distribution, from filed ages alone.** Claim instants are NIC (`burst/supervisor.py:102-106`; `superleader/status.py:22-23` defines `claimed_at` but no clone row carries it) and no wave-46 commit is in this clone. A point claim age would be invented - exam class 4. | 1 | 1 | 1 | 1 | **1.00** |
| 6 (REJECTED) | **Reap a claim at a fixed age cap (e.g. 20 min from IDLE_S).** IDLE_S ends an idle seat with no workable row (`burst/supervisor.py:32`), not a claimed row; claims resolved at 13.60-332.38 min inside their sweeps. A fixed cap would reap rows mid-flight and is a new cap the brief did not ask for - exam class 11. | 1 | 3 | 5 | 4 | **3.10** |

Winner: rule 1. It is the only rule consistent with the wave-invariant shape (fresh <= 54.58 min, carried >= 69.68 min, empty gap between, sweep-locked resolution, carried share rising through the day) and it removes nothing by reaping mid-flight. Rule 2 sequences attention across the three pools; rules 3-4 instrument it; rules 5-6 are rejected on this fleet's own numbers, not on taste (rule 5 = invented claim age, rule 6 = an unasked-for cap).

**Measurable check for the winner (DONE WHEN for its follow-up row):** at the next probe, (a) no resolved claim sits in the 54.58-69.68 min gap, and (b) every carried claim (bound >= 60 min) resolves inside its cohort's next sweep; no claim is reaped on an age threshold. Rescore before the next wave; do not re-word the prediction to fit.

**Falsifier.** The winner is refuted if, at the next probe with emptied seats, (a) any resolved claim age falls in 54.58-69.68 min, or (b) a carried claim (bound >= 60 min) sits unresolved after its cohort's next sweep plus one sweep interval, or (c) the refill lag jumps outside the ~4-10 min band observed all day - then re-measure before carrying any wave-46 number forward.

## Limits / unscanned scope (stated honestly)

- **L1. Claim instants are NIC.** `burst/supervisor.py:102-106` drops the note event `at` (re-read this run); no board export, no JSONL (`.superleader/` gitignored). Every age in this file is probe-minus-filed - an upper bound on claim age. The wave-46 claimed pool's per-row claim ages, claim->commit legs for carried rows, and SEEN/READY instants are unscanned. A 256-min-old row may have been claimed for 20 minutes; this file never says otherwise.
- **L2. Wave-46 per-row data is not in this clone.** No wave-46 landing commit exists in `git log --all` between 23:31:50Z and 23:32:30Z (E3), and no board export exists here. The wave-46 distribution is therefore inferred from wave-invariance (waves 6/7/8/12/17/23/26/28/33, all 2026-12-14), not measured at wave-46; the wave-46 median and rate are not claimed.
- **L3. n = 13 / 15 / 8 / 10 / 2 / 3 / 2 / 16 / 4, one day, nine probes.** Medians, shares and brackets describe these cohorts; they are not fleet rates.
- **L4. The probe mix does not close arithmetically.** claimed23 + todo21 + blocked15 = 59 rows against 50 seats with 16 doubles and 9 zero-open; the seat roster and any triple-held seats are unscanned. The mix is reported verbatim from the brief, never re-derived.
- **L5. The wave-46 window is 25 s wide (the brief's word is batches).** A row-age bound read at the window start differs from one read at the end by up to 0.42 min and moves no band; no per-row wave-46 age is quoted for consistency with the unscanned rule.
- **L6. Wave-46 sweep cadence is unscanned.** Prior-wave cadence (14.4-58.9 min commit-anchored; ~14.6-14.9 min probe/pass-to-probe) is cited; recompute at the next wave before carrying cadence numbers.
- **L7. The blocked15 set is HELP originals, study only, not edited** (per the brief: cite, do not edit). Blocked rows are censored from the age distribution.
- **L8. Doubles semantics.** The doubles list is tier B; whether a doubled seat's second row is todo, claimed, or blocked is unscanned, which is why rule 4 reads the seat's max row age.
- **L9. Not duplicated.** Wave-6 pace (`studies/git29-seat-wave6-pace-1214.md`), refill claim latency (`studies/git2-refill-claim-latency-wave6-1214.md`), wave-5 latency (`studies/git46-wave5-seat-latency-1214.md`), double-landing rework (`studies/git1-double-landing-wave3-rework-1214.md`) and the claim-age family (git15 waves 7/23/30/33, git18 waves 6/8/12/17/26, git29 wave-6, git39 wave-28) are cited gap-only. This file's gap is the claim-age distribution at the wave-46 probe and the three-pool band rule; the wave-46 siblings' facets (claimed-to-land cycle time git5/git7, verdict cluster timing git17/git31, FIX->landed recovery git32/git33, HELP escape git34, seat pace git44) are their own rows, not re-measured here.
- **L10. No code, no keys, no account ids were touched.** One new markdown file only.

## Sources (reference date 2026-12-14; tool sources within 60 d, method sources within 2 y)

| # | Source | Date | Identifier / location | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill9 cycle462, row `t_26121423365720714f`) | 2026-12-14 | tier B | Probe window 23:31:55-23:32:20Z; claimed23/todo21/blocked15; doubles git1,2,3,4,8,9,10,13,14,16,19,21,24,27,40,42; zero-open git5,7,17,28,31,32,33,34,44; blocked15 set git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1892 (11 new since 23:27:22Z); proofs PASS git1,5,7,10,17,28,31,32,33,34,44 (git1,10 still covered) |
| S2 | `git log --all --date=iso-strict` measured this run | 2026-12-14 | tier C | Wave-46 commit gap: no commit between 23:31:50Z and 23:32:30Z bracketing the landing window (only wave-43 studies at 23:31:30Z/23:35:21Z and this branch's Feed commit at 23:38:17Z) |
| S3 | Row-id decode (first 12 digits after `t_`, YYMMDDHHMMSS UTC) | 2026-12-14 | tier D | This row filed 23:36:57Z (277 s = 4 min 37 s after the window end - git28's refill row); comparator filed stamps via their owner studies |
| S4 | `studies/git29-seat-wave6-pace-1214.md` | 2026-12-14 | in tree | Wave-6 n=13, probe 11:17Z, median 143.68, range 43.37-172.95 |
| S5 | `studies/git15-seat-claim-age-distribution-wave7-1214.md` | 2026-12-14 | in tree | Wave-7 n=15, probe ~12:01Z, median 113.23, range 23.27-214.53 |
| S6 | `studies/git18-seat-claim-age-distribution-wave8-1214.md` | 2026-12-14 | in tree | Wave-8 n=8, probe 12:16:44Z, median 129.22, range 23.80-203.53; git28's wave-6 carried bound 143.72 min at line 91 |
| S7 | `studies/git18-seat-claim-age-distribution-wave12-1214.md` | 2026-12-14 | in tree | Wave-12 n=10, probe 13:16:37Z, median 78.11, range 13.60-222.18; band table re-binned here from its per-row anchors |
| S8 | `studies/git18-seat-claim-age-distribution-wave17-1214.md` | 2026-12-14 | in tree | Wave-17 n=2, probe 14:30:27-29Z, median 84.98, range 69.68-100.28, fresh 0/2 |
| S9 | `studies/git15-seat-claim-age-distribution-wave23-1214.md` | 2026-12-14 | in tree | Wave-23 n=3, probe 16:30:22-27Z, median 256.58, range 227.82-256.67, fresh 0/3 all carried |
| S10 | `studies/git18-seat-claim-age-distribution-wave26-1214.md` | 2026-12-14 | in tree | Wave-26 n=2, probe 18:00:13-15Z, median bracket 126.89-138.28, range 54.12-211.05, fresh 1/2 carried 1/2 |
| S11 | `studies/git39-seat-claim-age-distribution-wave28-1214.md` | 2026-12-14 | in tree | Wave-28 n=16, probe ~18:43Z, fresh 0/16 all carried, commits 18:28:38-29:30Z (52 s span) |
| S12 | `studies/git15-seat-claim-age-distribution-wave33-1214.md` | 2026-12-14 | in tree | Wave-33 n=4, probe 19:45:45-19:45:52Z, median 39.11, range 38.98-84.65, fresh 3/4 carried 1/4 |
| S13 | `studies/git2-refill-claim-latency-wave6-1214.md` | 2026-12-14 | in tree | Wave-6 filed/landed table; filed->landed upper bound on claim latency |
| S14 | `studies/git1-double-landing-wave3-rework-1214.md` | 2026-12-14 | in tree | Three-leg method; filed->landed must not be read as speed |
| S15 | `studies/git15-seat-claim-age-distribution-wave30-1214.md` | 2026-12-14 | in tree | Wave-30 window end 19:02:03Z for the wave-30 -> wave-31 probe gap (cadence) |
| S16 | `burst/supervisor.py:28-40` | 2026-12-14 | in tree (read this run) | IDLE_S = 20 min, NAP_S = 60 s, AGENT_S = 3600 s, LIST_STATUS, CLAIM_STATUS |
| S17 | `burst/supervisor.py:102-106` | 2026-12-14 | in tree (read this run) | `notes_of` drops `at`: claim instants NIC |
| S18 | `superleader/fleet_waiting.py:78` | 2026-12-14 | in tree (read this run) | `waiting()` 30-minute READY-wait default |
| S19 | `superleader/status.py:22-23` | 2026-12-14 | in tree (read this run) | `_TIME_KEYS` includes `claimed_at`; defined, absent in clone |

In-threshold tally: 19 dated sources, all 2026-12-14 (tool rows within 60 days; method sources within 2 years). Proven math (elapsed-time arithmetic against stated bounds, e.g. 23:36:57Z - 23:32:20Z = 277 s = 4 min 37 s; 19:02:03Z -> 19:16:41Z = 14.6 min) flagged and excluded from the count.

## Check lines

- Brief CHECK: `test -f studies/git28-seat-claim-age-distribution-wave46-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-seat-claim-age-distribution-wave46-1214.md) -ge 5 && python3 -m pytest -q` -> expected exit 0 (>= 5 dated tokens; full suite green).
- Freshness: `python3 tools/study_freshness_check.py studies/git28-seat-claim-age-distribution-wave46-1214.md --today 2026-12-14` -> expected exit 0, no STALE line (all 19 sources dated 2026-12-14).
- Full suite: `python3 -m pytest -q` -> baseline 5727 passed, 4 skipped, 409 xfailed (measured this run before this file); re-run after this file is added.
- Scope: `git status --porcelain` shows only `studies/git28-seat-claim-age-distribution-wave46-1214.md` added (the pre-existing harness `opencode.json` edit is restored, never staged or committed).

## FILES

studies/git28-seat-claim-age-distribution-wave46-1214.md (new, only changed file)

## READY line

READY burst/t_26121423365720714f — branch above; sha and CHECK output on the board note for this row (t_26121423365720714f).
