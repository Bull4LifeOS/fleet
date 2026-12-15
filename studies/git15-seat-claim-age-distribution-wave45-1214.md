# SL-GOAL study: git15 seat claim-age distribution wave45 - claims resolve in sweeps; row age bounds claim age, never equals it

Slug: `git15-seat-claim-age-distribution-wave45-1214` · Seat: git15 · This row: `t_2612142327095ec8a2` (SL-GOAL fill11 cycle461, filed 2026-12-14T23:27:09Z by row-id decode, tier D) · Cohort: the wave-45 landing 2026-12-14T23:17:13-45Z (this row's brief, tier B; 12 rows landed git, proofs PASS; seats git11,12,13,14,15,16,23,24,25,40,47,49; git11 still covered, zero-open git12,13,14,15,16,23,24,25,40,47,49) at a probe reading claimed27/todo17/blocked15; scoped landed >=1881 (12 new since 2026-12-14T23:12:50Z).

Study date: 2026-12-14.

FILES: studies/git15-seat-claim-age-distribution-wave45-1214.md (new, only changed file)

## STUDY note (FIRST-GO, five parts, written before the first body line)

The kit preamble names `tools/test_study_door.py` as this note's check; measured on this seat's prior cuts and re-measured this run: `ls tools/` shows only `study_freshness_check.py`, so `test_study_door.py` does not exist in this clone (same absence recorded by `studies/git15-seat-claim-age-distribution-wave33-1214.md:11`, `studies/git18-backlog-age-tail-1214.md:11`, `studies/git21-blocked-seat-recovery-wave6-1214.md:10`, `studies/git11-claimed-to-land-cycle-time-wave16-1214.md:11`). The note ships in-file ahead of the body, this seat's established pattern; no door pass is claimed.

- **ASKS:** One new file `studies/git15-seat-claim-age-distribution-wave45-1214.md` answering one question: at the wave-45 probe (landing window 2026-12-14T23:17:13-45Z, claimed27/todo17/blocked15), what claim-age distribution do the seats hold, what shape does it have (bands, medians, fresh/carried split), and what should a lead do per age band - when per-row claim instants are not readable in this clone, the wave-45 landing commits are not in this checkout, and this row itself (`t_2612142327095ec8a2`, filed 23:27:09Z) was filed after the landing window as git15's refill row? Done-when: question, method (row sets + time fields + bands), results table with n + medians/rates, ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations, only this file changed, brief CHECK and full suite green.
- **BEST:** Extend, do not rebuild. The three-clock / bound-not-point discipline (claim age is never reported as a point) comes from `studies/git29-seat-wave6-pace-1214.md` and `studies/git1-double-landing-wave3-rework-1214.md`; the cohort method from `studies/git18-seat-claim-age-distribution-wave8-1214.md` and `studies/git18-seat-claim-age-distribution-wave12-1214.md`; the band-keyed-to-board-constants method from `studies/git2-refill-claim-latency-wave6-1214.md` and `studies/git18-backlog-age-tail-1214.md`; the NIC proof for claim instants from `burst/supervisor.py:102-106`; the NIC-cohort template (price the rule from measured predecessors, invent no wave median) from `studies/git15-seat-claim-age-distribution-wave30-1214.md` and `studies/git28-seat-claim-age-distribution-wave31-1214.md`. Gaps only this file fills: (1) no prior wave-45 claim-age file exists; (2) the wave-45 probe mix (claimed27/todo17/blocked15, 12 seats emptied) has not been read against the prior-wave age distributions; (3) the wave-45 landing hub window (32 s, 12 flips) and the wave-43->wave-45 inter-wave interval are not yet priced against the sweep-locked law.
- **DATA:** Tier B (this row's brief, 2026-12-14): 12 rows landed git 23:17:13-45Z on seats git11,12,13,14,15,16,23,24,25,40,47,49, proofs PASS, git11 still covered; at probe claimed27/todo17/blocked15; doubles git1,2,3,4,8,9,10,19,21,27,34,42; zero-open git12,13,14,15,16,23,24,25,40,47,49; blocked15 rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (HELP originals, study only, cite do not edit); scoped landed >=1881 (12 new since 23:12:50Z). Tier C (measured this run): `git log --all` converted to UTC shows **0 commits in 23:17:13-45Z**; last commit before the window `8c1347a` 2026-12-14T23:14:46Z, first after `681d812` 2026-12-14T23:23:22Z, so per-row wave-45 filed/commit instants are NIC in this clone; `.superleader/` absent (no board export). Tier D: row-id decode - this row filed 23:27:09Z, after the landing window. Tier M: pooled band shares and the wave-43->wave-45 interval recomputed with stdlib `datetime`/`statistics` this run from the cited prior waves. Claim instants are NIC (`burst/supervisor.py:102-106` drops `at`), so every age is probe-minus-filed - an upper bound on claim age, never a claim-age point.
- **PLAN:** (1) stand-down, confirm the slug is free and `test_study_door.py` is absent; (2) freeze the wave-45 probe mix from the brief; (3) confirm the wave-45 commit gap in `git log --all` (0 commits in the window, bracketed 23:14:46Z-23:23:22Z); (4) pull the measured claim-age distributions from waves 6/7/8/12/33 (in-tree, 2026-12-14) and the wave-43 probe (claimed13/todo22/blocked15, >=1863); (5) band the pooled measured cohorts on the board's own constants and compute medians/rates; (6) price the wave-45 hub sweep span (32 s) and the wave-43->wave-45 interval bracket; (7) state the empty-middle / sweep-locked resolution law with the wave-12/wave-33 small-n exceptions noted; (8) rank the lead's per-band rules with deciding numbers; (9) hand CHECK, freshness and the full suite to the checker sub-agent; (10) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK `test -f studies/git15-seat-claim-age-distribution-wave45-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-seat-claim-age-distribution-wave45-1214.md) -ge 5 && python3 -m pytest -q` passes; `python3 tools/study_freshness_check.py studies/git15-seat-claim-age-distribution-wave45-1214.md --today 2026-12-14` exits 0 with no STALE line; question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope all present; claim instants labelled NIC, no invented wave-45 claim age or median; `git status --porcelain` shows only this studies file added (pre-existing harness `opencode.json` edit restored, never staged); full suite green.

Stand-down: `studies/git15-seat-claim-age-distribution-wave45-1214.md` did not exist before this round (glob `studies/*wave45*` returns no match, checked 2026-12-14). The wave-45 siblings in this same fill own their own facets and are cited gap-only, never duplicated: git12 claimed-to-land cycle time, git13/git16/git40 blocked-seat recovery, git14 HELP-escape rate, git23 verdict ordering, git24 READY->land speed, git25 seat pace, git47/git49 verdict cluster timing.

## Question

At the wave-45 landing (2026-12-14T23:17:13-45Z, this row's brief, tier B) the board reads claimed27 / todo17 / blocked15 after 12 seats emptied. **How old are the claims those 27 seats hold, what shape does the claim-age distribution have (bands, medians, fresh vs carried split), and what should a lead do per age band - when per-row claim instants are not readable in this clone, the wave-45 commits are not in this checkout, and this row itself was filed after the landing window?**

Sub-questions:

- (a) What claim-age distribution is measurable at all, given `burst/supervisor.py:102-106` drops note `at`, no board export exists (`.superleader/` absent), and 0 wave-45 commits are in `git log --all` inside the landing window?
- (b) For the cohort that just left the claimed pool (the 12 landing seats git11,12,13,14,15,16,23,24,25,40,47,49; 11 zero-open, git11 still covered), what were the ages at which claims resolved - bands, medians, fresh vs carried split?
- (c) Does the shape hold wave over wave (waves 6/7/8/12/33 measured; wave-43 probe claimed13/todo22/blocked15) so a wave-45 rule can be priced, given the claimed pool doubled 13 -> 27 between the wave-43 and wave-45 probes?
- (d) What sets the age a lead should chase: the claim's own age, the row's filing cohort, or the sweep cadence?
- (e) What is explicitly not measurable here and must not be invented?

## Prior work read (named, read 2026-12-14 before writing)

| Source | What it already settles | Reused here |
|---|---|---|
| `studies/git15-seat-claim-age-distribution-wave33-1214.md` (2026-12-14) | Wave-33 cohort n=4, median bound 39.11 min, range 38.98-84.65, fresh 3/4, commit->hub bracket [126, 142] s; pooling table waves 6/7/8/12 | Direct seat predecessor (git15), same facet, latest measured cohort; band table reused |
| `studies/git15-seat-claim-age-distribution-wave30-1214.md` (2026-12-14) | NIC-cohort template: wave-30 commits absent, per-row ages unscanned, rule priced from waves 6/7/8 invariance | Template applied to wave-45 (same commit-gap measurement, this run) |
| `studies/git15-seat-claim-age-distribution-wave7-1214.md` (2026-12-14) | Wave-7 cohort n=15, probe ~12:01Z, fresh 23.27-42.30 min / carried 154.47-214.53 min, empty middle 0/15 | Predecessor wave, same seat (git15), same facet |
| `studies/git18-seat-claim-age-distribution-wave8-1214.md` (2026-12-14) | Wave-8 cohort n=8, probe 12:16:44Z, median 129.22, fresh 23.80-42.30 / carried 125.97-200.37, bracket [136, 212] s | Wave-8 comparator, bound discipline, tier vocabulary |
| `studies/git18-seat-claim-age-distribution-wave12-1214.md` (2026-12-14) | Wave-12 cohort n=10, probe 13:16:37Z, median 78.11, 60-120 band 2/10 (78.10-78.12 min), bracket [138, 205] s | Fourth-wave comparator, cited for scope and the middle-band exception |
| `studies/git29-seat-wave6-pace-1214.md` (2026-12-14) | Wave-6 cohort n=13, probe 11:17Z, median 143.68, range 43.37-172.95, three batches 6/4/3 | Wave-6 comparator, probe definitions, bound discipline |
| `studies/git4-fix-to-landed-wave43-1214.md` (2026-12-14) | Wave-43 hub window 22:47:40-48:12Z, 15 rows, probe claimed13/todo22/blocked15, scoped landed >=1863; wave-43 commits NIC at its freeze | Latest prior probe: claimed-pool baseline (13) and interval anchor for wave-45 |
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
| E1 | Board rows (`claimed_at`, per-row SEEN/READY/LANDED notes) are hub-side, not exported to this clone; `notes_of` drops the event `at`; `.superleader/` absent | `burst/supervisor.py:102-106` (re-read this run); `ls -d .superleader` this run: absent |
| E2 | Wave-45 landing + probe mix: 12 rows landed git 23:17:13-45Z (seats git11,12,13,14,15,16,23,24,25,40,47,49; proofs PASS; git11 still covered); claimed27/todo17/blocked15; doubles git1,2,3,4,8,9,10,19,21,27,34,42; zero-open git12,13,14,15,16,23,24,25,40,47,49; blocked15 rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1881 (12 new since 23:12:50Z) | this row's brief (row `t_2612142327095ec8a2`), tier B, 2026-12-14 |
| E3 | Wave-45 landing commits are absent from this clone: 0 commits in `git log --all` (UTC-converted) inside 23:17:13-45Z; bracket last-before `8c1347a` 23:14:46Z, first-after `681d812` 23:23:22Z | `git log --all` measured this run, tier C |
| E4 | This row `t_2612142327095ec8a2` filed 23:27:09Z (row-id decode) - after the landing window; git15's refill row, contributes no claim age at the wave-45 probe | Row-id decode (tier D), 2026-12-14 |
| E5 | Measured prior-wave distributions: wave-6 n=13 median 143.68 range 43.37-172.95 empty middle 0/13; wave-7 n=15 median 113.23 range 23.27-214.53 empty middle 0/15; wave-8 n=8 median 129.22 range 23.80-203.53 empty middle 0/8; wave-12 n=10 median 78.11 range 13.60-222.18 middle 2/10; wave-33 n=4 median 39.11 range 38.98-84.65 middle 1/4 | `studies/git15-seat-claim-age-distribution-wave33-1214.md:108-114` and its sources (all 2026-12-14); pooled recompute this run (E7) |
| E6 | Wave-43 probe (latest prior): hub window 22:47:40-48:12Z, claimed13/todo22/blocked15, scoped landed >=1863 (15 new since 22:41:48Z) | `studies/git4-fix-to-landed-wave43-1214.md:5,34` (2026-12-14), tier B there |
| E7 | Pooled measured cohorts (waves 6+7+8+12+33, recomputed this run): n=50, fresh 23/50 (46.0%), carried 27/50 (54.0%), 60-120 min band 3/50 (6.0%); median of the five wave medians 113.23 min | Tier M recompute this run from E5 band counts (stdlib `datetime`/`statistics`) |
| E8 | Wave-43->wave-45 inter-wave interval bracket [29m01s, 30m05s]: wave-45 window start 23:17:13Z minus wave-43 window end 22:48:12Z = 29m01s minimum; wave-45 window end 23:17:45Z minus wave-43 window start 22:47:40Z = 30m05s maximum (both windows tier B) | Tier M recompute this run from E2 + E6 |
| E9 | Board constants: `IDLE_S = 20*60` (= 20 min); `waiting()` defaults to a 30-minute READY-wait | `burst/supervisor.py:32-38`; `superleader/fleet_waiting.py:78` (this repo, re-read 2026-12-14) |

## Method

**Row set** (all times UTC, 2026-12-14):

- **Wave-45 probe pool (primary, tier B):** the 27 claimed seats named by this row's brief at the 23:17:13-45Z landing. Per-row claim instants are NIC (E1) and the wave-45 landing commits are not in this clone (E3), so per-row wave-45 claim ages of the claimed27 are **unscanned** - reported as not measurable, never as points or medians. n (claimed pool) = 27; n (blocked, censored from the age distribution) = 15 rows on 14 seats.
- **The emptying cohort (wave-45, 12 seats):** git11,12,13,14,15,16,23,24,25,40,47,49 - the seats that landed git 23:17:13-45Z (proofs PASS); 11 read zero-open at the probe and git11 was still covered (E2). Their resolution ages are unscanned in-clone (E3), because no wave-45 commit exists here; only the hub window (32 s span, 12 flips) is dated.
- **This row `t_2612142327095ec8a2`** (filed 23:27:09Z, tier D): filed after the landing window (23:27:09Z > 23:17:45Z), so it holds no claim at the wave-45 probe; it is git15's refill row after the wave-45 landing. Excluded from the probe distribution.
- **Comparator row sets (measured, in-tree):** the wave-6 (n=13, E5), wave-7 (n=15, E5), wave-8 (n=8, E5), wave-12 (n=10, E5) and wave-33 (n=4, E5) emptying cohorts - the claims that left the claimed pool at those probes. Same method, same day, same board constants. Wave-43 (E6) is a probe-mix comparator only (its cohort is NIC in-clone, same as wave-45).

**Time fields.** Probe instant = the hub window end (23:17:45Z; wave-45 window 23:17:13-45Z spans 32 s, so window start vs end shifts any age by <= 0.53 min and moves no 20-min band - same convention as waves 6/8/12/33). Row age at probe = probe instant minus the row's filed instant (tier D decode). Claim instant is NIC, and a claim follows its row's filing, so **row age is an upper bound on claim age** - quoted as a bound, never as a claim-age point (the three-clock trap, `studies/git29-seat-wave6-pace-1214.md`). Resolution instant = the commit (tier C); for wave-45 it is NIC (E3), for waves 6/7/8/12/33 it is measured in-clone. The wave-45 commit->hub bracket is therefore unscanned; prior-wave brackets are cited, never transferred as a wave-45 point.

**Bands** (keyed to the board's own constants, no new cap): Band 0: age <= 20 min (`IDLE_S`, `burst/supervisor.py:32`); Band 1: 20-60 min (between IDLE_S and the 30-minute READY-wait default, `superleader/fleet_waiting.py:78`); Band 2: 60-120 min; Band 3: 120-180 min; Band 4: > 180 min. Cohort labels: **fresh** = filed inside the fill immediately preceding the resolving sweep; **carried** = filed at least one sweep earlier.

## Results

### Wave-45 probe mix (tier B, per-row ages unscanned)

| Quantity | Value | Source |
|---|---|---|
| Landing / probe window | 2026-12-14T23:17:13-45Z (32 s span, 12 flips) | E2 (this row's brief) |
| claimed / todo / blocked | 27 / 17 / 15 (= 59 rows; 45.8% / 28.8% / 25.4%) | E2; shares recomputed this run |
| Doubled seats | 12 (git1,2,3,4,8,9,10,19,21,27,34,42) | E2 |
| Zero-open seats at probe | 11 (git12,13,14,15,16,23,24,25,40,47,49) + git11 still covered = 12 emptied | E2 |
| Blocked15 rows / seats | 15 rows on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) | E2 |
| Scoped landed | >=1881 (12 new since 23:12:50Z; 18 cumulative since the wave-43 >=1863 anchor) | E2, E6; delta recomputed this run |
| Per-row wave-45 claim ages (claimed27 and emptied12) | unscanned (NIC; 0 commits in window in-clone) | E1, E3 |
| Commit->hub bracket (wave-45) | unscanned (no in-clone commits to bracket) | E3 |

n (claimed pool) = 27; n (emptied cohort) = 12; n (blocked, censored) = 15 rows / 14 seats. Per-row wave-45 claim-age median/rate for either pool: not claimed - no per-row data exists in this clone (E1, E3), and inventing one would be exam class 4. What the probe mix alone does price: the claimed pool roughly doubled against the wave-43 probe (13 -> 27, +14) while todo fell 22 -> 17 (-5) and blocked held flat 15 -> 15 (0), in the ~29-30 min between the two landing windows (E8). A bigger claimed pool with a flat blocked pool is a refill/sweep-cadence fact, not an age fact - ages inside it are unscanned.

### Claim-age distributions at each measured wave's probe (in-tree, all 2026-12-14)

| Wave | Probe (Z) | n | Median (min) | Range (min) | Fresh share | Carried share | Carried median (min) |
|---|---|---:|---:|---|---|---|---|
| Wave-6 | 11:17:00 | 13 | 143.68 | 43.37-172.95 | 5/13 (38.5%) | 8/13 (61.5%) | 143.74 |
| Wave-7 | ~12:01:00 | 15 | 113.23 | 23.27-214.53 | 8/15 (53%) | 7/15 (47%) | 180.00 |
| Wave-8 | 12:16:44 | 8 | 129.22 | 23.80-203.53 | 3/8 (37.5%) | 5/8 (62.5%) | 173.18 |
| Wave-12 | 13:16:37 | 10 | 78.11 | 13.60-222.18 | 4/10 (40%) | 6/10 (60%) | 113.23 |
| Wave-33 | 19:45:52 | 4 | 39.11 | 38.98-84.65 | 3/4 (75%) | 1/4 (25%) | 84.65 |
| Wave-45 | 23:17:45 | 12 emptied / 27 claimed | **unscanned (NIC)** | **unscanned (NIC)** | **unscanned** | **unscanned** | **unscanned** |

### Age bands at each wave's probe (ages at the probe, row-age bounds)

| Band | Wave-6 (n=13) | Wave-7 (n=15) | Wave-8 (n=8) | Wave-12 (n=10) | Wave-33 (n=4) | Wave-45 (n=12) |
|---|---|---|---|---|---|---|
| <= 20 min (IDLE_S) | 0/13 | 0/15 | 0/8 | 0/10 | 0/4 | unscanned (NIC) |
| 20-60 min | 5/13 - 43.37-54.58 | 8/15 - 23.27-42.30 | 3/8 - 23.80-42.30 | 4/10 - 13.60-13.68 | 3/4 - 38.98-39.12 | unscanned (NIC) |
| 60-120 min | **0/13** | **0/15** | **0/8** | 2/10 - 78.10-78.12 | 1/4 - 84.65 (git20) | unscanned (NIC) |
| 120-180 min | 8/13 - 143.67-172.95 | 0/15 | 4/8 - 129.22-173.42 | 0/10 | 0/4 | unscanned (NIC) |
| > 180 min | 0/13 | 7/15 - 154.47-214.53 | 1/8 - 203.53 | 4/10 - 113.30-222.18 | 0/4 | unscanned (NIC) |
| median / range | 143.68 / 43.37-172.95 | 113.23 / 23.27-214.53 | 129.22 / 23.80-203.53 | 78.11 / 13.60-222.18 | 39.11 / 38.98-84.65 | unscanned (NIC) |

**The middle is near-empty in every measured wave, and wave-45 is priced from that pooled shape, not from an invented wave-45 median:** pooled across waves 6/7/8/12/33 (recomputed this run, E7) the 60-120 min band holds 3/50 (6.0%), fresh holds 23/50 (46.0%) and carried 27/50 (54.0%), with a median-of-wave-medians of 113.23 min. The two small-n exceptions (wave-12 2/10 at 78.10-78.12 min; wave-33 1/4, git20 at 84.65 min) show the middle band can hold a few carried-lite rows; neither is large enough to claim a pattern break, and wave-45 (n=12 emptied, ages NIC) cannot confirm or break it either. Every measured claim resolves either fresh (filed in the fill immediately preceding the resolving sweep) or carried (filed at least one sweep earlier).

### Sweep structure: claims resolve in batches, not individually

| Sweep | Commits (n) | Commit span | Hub window (B) | Probe | Fresh filed->commit | Carried filed->commit |
|---|---|---|---|---|---|---|
| wave-6 | 13 (3 batches 6/4/3) | 29 m 46 s | 10:46-11:15Z | 11:17Z | 20.93 (git2) | 111.00-169.07 |
| 11:58Z sweep (wave-7 by position) | 15 (1 batch) | 47 s | not in brief | ~12:01Z | 23.27-24.18 (8 rows) | 154.47-214.53 (7 rows) |
| wave-8 | 8 (1 batch) | 26 s | 12:15:54-12:16:44Z (50 s) | 12:16:44Z | 20.57-42.30 (3 rows) | 125.97-200.37 (5 rows) |
| wave-12 | 10 (1 batch) | 23 s | 13:15:50-13:16:37Z (47 s) | 13:16:37Z | 12.33-13.68 (4 rows) | 52.03-221.18 (6 rows) |
| wave-33 | 4 (1 batch) | 9 s | 19:45:45-19:45:52Z (7 s) | 19:45:52Z | 36.62-36.83 (3 rows) | 82.43 (1 row, git20) |
| wave-45 | 12 (in-clone commits NIC) | unscanned | **23:17:13-45Z (32 s, 12 flips)** | 23:17:45Z | unscanned (NIC) | unscanned (NIC) |

- The wave-45 hub window puts 12 flips inside 32 s - the same sweep-locked shape as the measured single-batch sweeps (9-47 s commit spans, waves 7/8/12/33). The commit span itself is unscanned (E3); the hub span is the tier-B observable, and at 20-min bands the ~2-3.5 min hub lag (below) cannot move a claim between bands.
- Resolution age is set by the filing cohort; release is set by the sweep. In measured waves a carried bound of 84.65-222.18 min landed in the same batch as fresh bounds of 23-55 min - age is a cohort property, not a seat property (F4).
- Inter-wave cadence priced this run: wave-43 hub window (22:47:40-48:12Z) -> wave-45 hub window (23:17:13-45Z) brackets the gap at [29m01s, 30m05s] (E8), inside the prior measured sweep cadence range 14.4-44.9 min. Wave-44's window is not in this clone's evidence, so [29m01s, 30m05s] is a two-wave-removed bracket, not a single-sweep cadence (L5).
- Refill lag sets the claimed pool's left edge: this row filed 23:27:09Z, 564 s (9.40 min) after the 23:17:45Z window close (recomputed this run). At the wave-45 probe itself the claimed27's youngest claim is unscanned (NIC); the refill cohort opened at ~9-10 min of row age after the close.

### Commit->hub-land bracket (age math must convert clocks)

Wave-45: unscanned (E3 - no in-clone commits to bracket against the hub window). Prior-wave points, all 2026-12-14: wave-33 [126, 142] s (`studies/git15-seat-claim-age-distribution-wave33-1214.md:146`); wave-8 [136, 212] s (`studies/git18-seat-claim-age-distribution-wave8-1214.md`); wave-12 [138, 205] s (`studies/git18-seat-claim-age-distribution-wave12-1214.md`); wave-5 139-181 s (`studies/git46-wave5-seat-latency-1214.md`); wave-6 git2 159 s (`studies/git29-seat-wave6-pace-1214.md`). Five waves put the hub lag at roughly 2-3.5 min. No wave-45 resolution instant is quoted from a hub time in this file.

## Findings

**F1. Claim age at a probe is bracketed, not readable - and at wave-45 not even the bracket's per-row bounds are in-clone.** Claim instants are NIC (`burst/supervisor.py:102-106`, re-read 2026-12-14), this row was filed 23:27:09Z after the landing window, and 0 wave-45 commits exist in `git log --all` inside 23:17:13-45Z (E3, bracketed by `8c1347a` 23:14:46Z and `681d812` 23:23:22Z). Per-row wave-45 claim ages - for the claimed27 pool and the emptied12 - are unscanned; any point claim age or wave-45 median would be invented (exam class 4). Youngest dated refills open ~9.40 min after the window close (this row); oldest resolvable carried bound observed in measured waves 222.18 min (wave-12).

**F2. The distribution is bimodal with a near-empty middle, pooled 3/50 - and wave-45's probe mix cannot extend or break it.** Bands 60-120 min hold 0/13, 0/15, 0/8 (waves 6/7/8), 2/10 (wave-12, 78.10-78.12 min), 1/4 (wave-33, git20 84.65 min): pooled 3/50 = 6.0% (E7). A claim either resolves fresh (23/50 pooled, 46.0%; ~14-55 min across waves) or carried (27/50 pooled, 54.0%; ~78-222 min). A lead waiting for a "middle-aged" claim to resolve is waiting for an event this fleet barely produces. Wave-45's claimed pool doubling (13 -> 27 vs wave-43, E6/E2) is a pool-size fact; it carries no age information (blocked held flat at 15).

**F3. Resolution is sweep-locked, so age does not predict stall.** Wave-45 flipped 12 rows inside a 32 s hub window (tier B); measured waves resolved mixed fresh+carried cohorts inside 9-47 s commit batches, oldest carried bound 222.18 min (wave-12) inside its batch. An old bound is not a stalled claim: it lands with its sweep.

**F4. The age is the filing cohort's, not the seat's.** In measured waves one batch held seats at 23.80 and 203.53 min simultaneously (wave-8), and at 38.98 and 84.65 min (wave-33). Claim age separates cohorts (pooled fresh share 46.0%), not seats; at wave-45 the same law is priced from the pooled shape because per-seat ages are NIC.

**F5. Sweep cadence is the only clock a lead can act on.** Measured cadence between sweeps: 14.4 and 44.9 min (prior waves); wave-43 -> wave-45 hub-window gap brackets at [29m01s, 30m05s] (E8, two waves removed, L5). Rows that miss a sweep resolve exactly one sweep later. So the actionable signal is a missed sweep, not an age threshold: no measured claim, however old, was still unresolved after its cohort's next sweep.

**F6. The hub clock lags the commit clock by ~2-3.5 min, every measured wave - wave-45's own bracket is unscanned.** [126, 142] s (wave-33) vs [136, 212] s (wave-8) vs [138, 205] s (wave-12) vs 139-181 s (wave-5). At 20-min bands this is immaterial; at audit resolution it is the difference between quoting a hub landing and quoting when the work actually committed. Wave-45 quotes hub times only, labelled tier B.

## Ranked recipe: reading the claimed pool at a probe (first = do first)

Weights: latency saved 0.30, risk 0.25, measurability 0.25, board load 0.20. Scores 1-5.

| Rank | Rule | Latency | Risk | Meas. | Load | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Band the claimed pool by row-age bound (probe - filed) and chase the carried band (>= 120 min) first; reap a claim only after its cohort misses a sweep, never on an age threshold; wait one sweep interval past the cohort's observed leg before acting.** Deciding numbers: pooled measured cohorts n=50 - middle band 60-120 min 3/50 (6.0%), fresh 23/50 (46.0%), carried 27/50 (54.0%), median-of-wave-medians 113.23 min; wave-45 emptied 12 flips inside a 32 s hub window; wave-43->wave-45 gap bracket [29m01s, 30m05s]; oldest carried bound resolved 222.18 min (wave-12) inside its sweep batch; commit->hub brackets [126, 142] s (wave-33) to [136, 212] s (wave-8); wave-45 per-row ages NIC, so the rule is priced from the pooled shape, never from an invented wave-45 median. | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Read the probe mix as three pools with different rules:** claimed -> age-band chase (rule 1); todo -> claimable queue (`CLAIM_STATUS = ('todo','open')`, `burst/supervisor.py:38`) whose rows have no claim to age; blocked15 -> HELP escape, study only, censored from the age distribution. Deciding numbers at wave-45: claimed27 (45.8%) / todo17 (28.8%) / blocked15 (25.4%) of 59 rows. | 4 | 5 | 5 | 5 | **4.70** |
| 3 | **Convert hub readings to commit instants before any age math, using the measured commit->hub bracket; never quote a hub-landed time as the row's resolution instant; where the bracket is unscanned (wave-45), quote the hub window as tier B only.** Deciding numbers: wave-33 [126, 142] s; wave-8 [136, 212] s; wave-12 [138, 205] s; wave-5 139-181 s; wave-45 bracket unscanned (0 in-window commits, E3). | 3 | 4 | 5 | 4 | **3.95** |
| 4 | **On doubled seats, read the seat's max row age, not the claim's age: the second row ages unclaimed behind the claim.** Deciding numbers: 12 doubled seats at the wave-45 probe (git1,2,3,4,8,9,10,19,21,27,34,42); whether a doubled seat's second row is todo, claimed, or blocked is unscanned. | 3 | 5 | 4 | 4 | **3.95** |
| 5 (REJECTED) | **Quote per-row wave-45 claim ages, a claimed27 age distribution, or a wave-45 median, from filed ages alone.** Claim instants are NIC (`burst/supervisor.py:102-106`; `superleader/status.py:22-23` defines `claimed_at` but no clone row carries it), 0 wave-45 commits are in this clone (E3), and this row was filed after the landing window. A point claim age would be invented - exam class 4. | 1 | 1 | 1 | 1 | **1.00** |
| 6 (REJECTED) | **Reap a claim at a fixed age cap (e.g. 20 min from IDLE_S).** IDLE_S ends an idle seat with no workable row (`burst/supervisor.py:32`), not a claimed row; claims resolved at bounds 23.27-222.18 min inside their sweeps across measured waves. A fixed cap would reap rows mid-flight and is a new cap the brief did not ask for - exam class 11. | 1 | 3 | 5 | 4 | **3.10** |

Winner: rule 1 - unchanged from waves 30/31/33, now priced on the pooled n=50 shape (middle 3/50) plus the wave-45 hub observables (32 s / 12 flips, [29m01s, 30m05s] gap bracket). It is the only rule consistent with the measured shape (near-empty middle, carried share ~54%, sweep-locked resolution) and it removes nothing by reaping mid-flight. Rule 2 sequences attention across the three pools; rules 3-4 instrument it; rules 5-6 are rejected on this fleet's own numbers, not on taste (rule 5 = invented claim age, rule 6 = an unasked-for cap).

**Measurable check for the winner (DONE WHEN for its follow-up row):** at the next probe with in-clone commits, (a) no resolved claim sits in the 60-120 min band beyond the pooled 3/50 baseline, and (b) every carried claim (bound >= 120 min) resolves inside its cohort's next sweep; no claim is reaped on an age threshold. Rescore before the next wave; do not re-word the prediction to fit.

**Falsifier.** The winner is refuted if, at the next probe with emptied seats and in-clone commits, (a) the 60-120 min band holds a persistent share of resolved claims (pooled baseline 3/50 = 6.0% to beat), or (b) a carried claim (bound >= 120 min) sits unresolved after its cohort's next sweep plus one sweep interval.

## Limits / unscanned scope (stated honestly)

- **L1. Claim instants are NIC.** `burst/supervisor.py:102-106` drops the note event `at` (re-read 2026-12-14); no board export (`.superleader/` absent, measured this run). Every age in this file is probe-minus-filed - an upper bound on claim age. The wave-45 claimed27's and emptied12's per-row claim ages, claim->commit legs for carried rows, and SEEN/READY instants are unscanned. A 200-min-old row may have been claimed for 20 minutes; this file never says otherwise.
- **L2. Wave-45 per-row data is not in this clone.** 0 commits in `git log --all` inside 23:17:13-45Z on 2026-12-14 (E3, UTC-converted; bracket `8c1347a` 23:14:46Z to `681d812` 23:23:22Z). The wave-45 distribution is therefore priced from the pooled measured shape (waves 6/7/8/12/33, n=50), not measured at wave-45; the wave-45 median/rate is not claimed. This row (`t_2612142327095ec8a2`, filed 23:27:09Z after the window) contributes no claim age at the wave-45 probe.
- **L3. Pooled n=50, five probes, one day (2026-12-14).** Medians, shares and brackets describe these cohorts; they are not fleet rates. Wave-33's n=4 median (39.11 min) is fresh-dominated and is one of five wave medians, not a trend.
- **L4. The probe mix does not close arithmetically.** claimed27 + todo17 + blocked15 = 59 rows against 50 seats with 11 zero-open (+ git11 covered) and 12 doubles; the seat roster and any triple-held seats are unscanned. The mix is reported verbatim from the brief, never re-derived.
- **L5. The wave-43->wave-45 interval is a two-wave bracket, not a single-sweep cadence.** [29m01s, 30m05s] spans the wave-44 landing (not in this clone's evidence); prior single-sweep cadence (14.4-44.9 min) is cited, and the bracket falls inside it. Recompute at the next wave before carrying cadence numbers.
- **L6. The blocked15 set is HELP originals, study only, not edited** (per the brief: cite, do not edit; the same caution the wave-45 blocked-seat/HELP-escape siblings carry). Blocked rows are censored from the age distribution.
- **L7. Doubles semantics.** The doubles list is tier B; whether a doubled seat's second row is todo, claimed, or blocked is unscanned, which is why rule 4 reads the seat's max row age.
- **L8. Not duplicated.** Wave-45 siblings in this fill (git12 claimed-to-land cycle time, git13/git16/git40 blocked-seat recovery, git14 HELP-escape rate, git23 verdict ordering, git24 READY->land speed, git25 seat pace, git47/git49 verdict cluster timing) own their facets and are cited gap-only. Prior-wave facets (wave-6 pace `studies/git29-seat-wave6-pace-1214.md`, refill claim latency `studies/git2-refill-claim-latency-wave6-1214.md`, wave-5 latency `studies/git46-wave5-seat-latency-1214.md`, double-landing rework `studies/git1-double-landing-wave3-rework-1214.md`) are likewise cited, never re-measured. This file's gap is the claim-age distribution at the wave-45 probe and the pooled band rule.
- **L9. No code, no keys, no account ids were touched.** One new markdown file only.

## Sources (reference date 2026-12-14; tool sources within 60 d, method sources within 2 y)

| # | Source | Date | Identifier / location | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill11 cycle461, row `t_2612142327095ec8a2`) | 2026-12-14 | tier B | Landing window 23:17:13-45Z, 12 seats (git11 still covered); claimed27/todo17/blocked15; doubles git1,2,3,4,8,9,10,19,21,27,34,42; zero-open 11 seats; blocked15 set (14 seats); scoped landed >=1881 (12 new since 23:12:50Z) |
| S2 | `git log --all` measured this run (UTC-converted) | 2026-12-14 | tier C | Wave-45 commit gap: 0 commits in 23:17:13-45Z; bracket `8c1347a` 23:14:46Z (last before) to `681d812` 23:23:22Z (first after) |
| S3 | Row-id decode (first 12 digits after `t_`, YYMMDDHHMMSS UTC) | 2026-12-14 | tier D | This row filed 23:27:09Z (after the landing window - git15's refill row); refill lag 564 s (9.40 min) after window close |
| S4 | `studies/git15-seat-claim-age-distribution-wave33-1214.md` | 2026-12-14 | in tree | Wave-33 n=4 median 39.11, range 38.98-84.65; waves 6/7/8/12 pooling table; bracket [126, 142] s |
| S5 | `studies/git15-seat-claim-age-distribution-wave30-1214.md` | 2026-12-14 | in tree | NIC-cohort template: commits absent -> ages unscanned, rule priced from measured waves |
| S6 | `studies/git15-seat-claim-age-distribution-wave7-1214.md` | 2026-12-14 | in tree | Wave-7 n=15, probe ~12:01Z, median 113.23, range 23.27-214.53 |
| S7 | `studies/git18-seat-claim-age-distribution-wave8-1214.md` | 2026-12-14 | in tree | Wave-8 n=8, probe 12:16:44Z, median 129.22, range 23.80-203.53; bracket [136, 212] s |
| S8 | `studies/git18-seat-claim-age-distribution-wave12-1214.md` | 2026-12-14 | in tree | Wave-12 n=10, median 78.11, range 13.60-222.18, 60-120 band 2/10; bracket [138, 205] s |
| S9 | `studies/git29-seat-wave6-pace-1214.md` | 2026-12-14 | in tree | Wave-6 n=13, probe 11:17Z, median 143.68, range 43.37-172.95; git2 bracket point 159 s |
| S10 | `studies/git4-fix-to-landed-wave43-1214.md` | 2026-12-14 | in tree | Wave-43 hub window 22:47:40-48:12Z; probe claimed13/todo22/blocked15; scoped landed >=1863 (15 new since 22:41:48Z) - interval anchor |
| S11 | `studies/git2-refill-claim-latency-wave6-1214.md` | 2026-12-14 | in tree | Wave-6 filed/landed table; filed->landed upper bound on claim latency |
| S12 | `studies/git46-wave5-seat-latency-1214.md` | 2026-12-14 | in tree | Commit->LANDED bracket 139-181 s |
| S13 | `burst/supervisor.py:32-38` | 2026-12-14 | in tree (read this run) | IDLE_S = 20 min, NAP_S = 60 s, AGENT_S = 3600 s, LIST_STATUS, CLAIM_STATUS |
| S14 | `burst/supervisor.py:102-106` | 2026-12-14 | in tree (read this run) | `notes_of` drops `at`: claim instants NIC |
| S15 | `superleader/fleet_waiting.py:78` | 2026-12-14 | in tree (read this run) | `waiting()` 30-minute READY-wait default |
| S16 | `superleader/status.py:22-23` | 2026-12-14 | in tree (read this run) | `_TIME_KEYS` includes `claimed_at`; defined, absent in clone |
| S17 | `studies/git1-double-landing-wave3-rework-1214.md` | 2026-12-14 | in tree | Three-leg method; filed->landed must not be read as speed |
| S18 | `studies/git18-backlog-age-tail-1214.md` | 2026-12-14 | in tree | Bands keyed to board constants; door-test absence pattern |

In-threshold tally: 18 dated sources, all 2026-12-14 (tool rows within 60 days; method rows within 2 years).

## Check lines

- Brief CHECK: `test -f studies/git15-seat-claim-age-distribution-wave45-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-seat-claim-age-distribution-wave45-1214.md) -ge 5 && python3 -m pytest -q` -> expected exit 0 (>= 5 dated tokens; full suite green).
- Freshness: `python3 tools/study_freshness_check.py studies/git15-seat-claim-age-distribution-wave45-1214.md --today 2026-12-14` -> expected exit 0, no STALE line.
- Full suite: `python3 -m pytest -q` -> see CHECK output on the board note for this row.
- Scope: `git status --porcelain` shows only `studies/git15-seat-claim-age-distribution-wave45-1214.md` added (pre-existing harness `opencode.json` edit restored, never staged or committed).

## FILES

studies/git15-seat-claim-age-distribution-wave45-1214.md (new, only changed file)
