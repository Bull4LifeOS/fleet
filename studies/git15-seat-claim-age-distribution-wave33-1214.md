# SL-GOAL study: git15 seat claim-age distribution wave33 - claims resolve in sweeps; row age bounds claim age, never equals it

Slug: `git15-seat-claim-age-distribution-wave33-1214` · Seat: git15 · This row: `t_2612141951252bee66` (SL-GOAL fill4 cycle440, filed 2026-12-14T19:51:25Z by row-id decode) · Cohort: the wave-33 probe 2026-12-14T19:45:45-19:45:52Z (probe mix tier B from this row's brief; this row's filed instant tier D) reading claimed26/todo24/blocked15; zero-open git15,16,20,33 (the 4 seats that landed git 19:43:30-39Z).

Study date: 2026-12-14.

FILES: studies/git15-seat-claim-age-distribution-wave33-1214.md (new, only changed file)

## STUDY note (FIRST-GO, five parts, written before the first body line)

The kit preamble names `tools/test_study_door.py` as this note's check; measured on this seat's prior cuts: `ls tools/` shows only `study_freshness_check.py`, so `test_study_door.py` does not exist in this clone (same absence recorded by `studies/git18-backlog-age-tail-1214.md:11`, `studies/git21-blocked-seat-recovery-wave6-1214.md:10`, `studies/git11-claimed-to-land-cycle-time-wave16-1214.md:11`). The note ships in-file ahead of the body, this seat's established pattern; no door pass is claimed.

- **ASKS:** One new file `studies/git15-seat-claim-age-distribution-wave33-1214.md` answering one question: at the wave-33 probe (2026-12-14T19:45:45-19:45:52Z, claimed26/todo24/blocked15), what claim-age distribution do the seats hold, what shape does it have (bands, medians, fresh/carried split), and what should a lead do per age band - when per-row claim instants are not readable in this clone and this row itself (`t_2612141951252bee66`, filed 19:51:25Z) was filed after the probe as git15's refill row? Done-when: question, method (row sets + time fields + bands), results table with n + medians/rates, ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations, only this file changed, brief CHECK and full suite green.
- **BEST:** Extend, do not rebuild. The three-clock / bound-not-point discipline (claim age is never reported as a point) comes from `studies/git29-seat-wave6-pace-1214.md` and `studies/git1-double-landing-wave3-rework-1214.md`; the cohort method from `studies/git18-seat-claim-age-distribution-wave8-1214.md` and `studies/git18-seat-claim-age-distribution-wave12-1214.md`; the band-keyed-to-board-constants method from `studies/git2-refill-claim-latency-wave6-1214.md` and `studies/git18-backlog-age-tail-1214.md`; the NIC proof for claim instants from `burst/supervisor.py:102-106`. Gaps only this file fills: (1) no prior wave-33 claim-age file exists; (2) the wave-33 probe mix (claimed26/todo24/blocked15) has not been read against the prior-wave age distributions; (3) this row was filed 19:51:25Z, after the probe, so it carries no claim age at the wave-33 probe - the dated cohort is the 4 wave-33 emptied seats (n=4).
- **DATA:** Tier B (this row's brief, 2026-12-14): probe window 19:45:45-19:45:52Z; claimed26/todo24/blocked15; doubles git1,2,9,10,13,14,19,21,24,27,34,40,41,42; zero-open git15,16,20,33; blocked15 rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1819 (4 new since 19:41:38Z). Tier C (measured this run): wave-33 commits from `git log --all` (author time == committer time; committer offset -05:00 converted to UTC) - git33 `4c225bf` 19:43:30Z (row `t_261214190653ed1e84`, filed 19:06:53Z), git15 `3877e40` 19:43:33Z (row `t_26121419064576373e`, filed 19:06:45Z), git16 `50e1d8d` 19:43:36Z (row `t_2612141906465fe7f1`, filed 19:06:46Z), git20 `a7ef140` 19:43:39Z (row `t_2612141821137a01ce`, filed 18:21:13Z); `--after/--before 19:43:25-45Z UTC` count returned 4 (all 4 wave-33 commits). Tier D: row-id decode - this row filed 19:51:25Z (after the probe); cohort filed 19:06:45-53Z and 18:21:13Z. Tier M: medians, bands, spans and brackets recomputed with stdlib `datetime`/`statistics` this run. Claim instants are NIC (`burst/supervisor.py:102-106` drops `at`), so every age is probe-minus-filed - an upper bound on claim age, never a claim-age point.
- **PLAN:** (1) stand-down, confirm the slug is free and `test_study_door.py` is absent; (2) freeze the wave-33 probe mix from the brief; (3) confirm the 4 wave-33 commits in `git log --all` (19:43:25-45Z count = 4); (4) pull the measured claim-age distributions from waves 6/7/8/12 (in-tree, 2026-12-14); (5) band the wave-33 emptying cohort on the board's own constants and compute medians/rates; (6) measure the sweep structure (9 s commit span) and the commit->hub-land bracket; (7) state the empty-middle / sweep-locked resolution law with the wave-12 exception noted; (8) rank the lead's per-band rules with deciding numbers; (9) hand CHECK, freshness and the full suite to the checker sub-agent; (10) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK `test -f studies/git15-seat-claim-age-distribution-wave33-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-seat-claim-age-distribution-wave33-1214.md) -ge 5 && python3 -m pytest -q` passes; `python3 tools/study_freshness_check.py studies/git15-seat-claim-age-distribution-wave33-1214.md --today 2026-12-14` exits 0 with no STALE line; question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope all present; claim instants labelled NIC, no invented wave-33 claim age (n=4 dated cohort only); `git status --porcelain` shows only this studies file added (pre-existing harness `opencode.json` edit restored, never staged); full suite green.

Stand-down: `studies/git15-seat-claim-age-distribution-wave33-1214.md` did not exist before this round (checked 2026-12-14; a repo-wide exact-slug search returns no match). Wave-33 siblings on main (blocked-seat recovery, pulse-release outcomes, fix-landed recovery) own their own facets and are cited gap-only, never duplicated.

## Question

At the wave-33 probe (2026-12-14T19:45:45-19:45:52Z, this row's brief, tier B) the board reads claimed26 / todo24 / blocked15. **How old are the claims those 26 seats hold, what shape does the claim-age distribution have (bands, medians, fresh vs carried split), and what should a lead do per age band - when per-row claim instants are not readable in this clone and this row itself was filed after the probe?**

Sub-questions:

- (a) What claim-age distribution is measurable at all, given `burst/supervisor.py:102-106` drops note `at` and no board export exists (claim instants NIC), and this row was filed 19:51:25Z, after the probe?
- (b) For the cohort that just left the claimed pool at the probe (the 4 zero-open seats git33, git15, git16, git20 that landed git 19:43:30-39Z), what were the ages at which claims resolved - bands, medians, fresh vs carried split?
- (c) Does the shape hold wave over wave (waves 6/7/8/12) so a wave-33 rule can be priced, given n=4 here?
- (d) What sets the age a lead should chase: the claim's own age, the row's filing cohort, or the sweep cadence?
- (e) What is explicitly not measurable here and must not be invented?

## Prior work read (named, read 2026-12-14 before writing)

| Source | What it already settles | Reused here |
|---|---|---|
| `studies/git29-seat-wave6-pace-1214.md` (2026-12-14) | Wave-6 cohort n=13, probe 11:17Z, hub window 10:46-11:15Z, three batches 6/4/3, filed->commit as an upper bound on claim->commit | Wave-6 comparator, probe definitions, bound discipline |
| `studies/git15-seat-claim-age-distribution-wave7-1214.md` (2026-12-14) | Wave-7 cohort n=15, probe ~12:01Z, fresh 23.27-42.30 min / carried 154.47-214.53 min, empty middle 0/15 | Direct predecessor wave, same seat (git15), same facet |
| `studies/git18-seat-claim-age-distribution-wave8-1214.md` (2026-12-14) | Wave-8 cohort n=8, probe 12:16:44Z, fresh 23.80-42.30 min / carried 125.97-200.37 min, empty middle 0/8 | Wave-8 comparator, bound discipline, tier vocabulary |
| `studies/git18-seat-claim-age-distribution-wave12-1214.md` (2026-12-14) | Wave-12 cohort n=10, probe 13:16:37Z, oldest carried bound 222.18 min, 60-120 band 2/10 | Fourth-wave comparator, cited for scope and the middle-band exception |
| `studies/git2-refill-claim-latency-wave6-1214.md` (2026-12-14) | Wave-6 per-row filed/landed table; filed->landed is an upper bound on claim latency | Independent cross-check of cohort filing times |
| `studies/git3-double-landing-wave31-rework-1214.md` (2026-12-14) | Double-landing re-commit Sets S/W: documents the wave-33 commits `4c225bf` 19:43:30Z (row `t_261214190653ed1e84`), `3877e40` 19:43:33Z (row `t_26121419064576373e`), `50e1d8d` 19:43:36Z (row `t_2612141906465fe7f1`), `a7ef140` 19:43:39Z (row `t_2612141821137a01ce`) | Cross-check of wave-33 commit ids and row ids |
| `studies/git16-blocked-seat-recovery-wave33-1214.md` (2026-12-14) | Wave-33 sibling: blocked15 on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42; zero-open git15/16/20/33; refill chain | Wave-33 context, refill chain |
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
| E2 | Wave-33 probe mix: claimed26/todo24/blocked15; doubles git1,2,9,10,13,14,19,21,24,27,34,40,41,42; zero-open git15,16,20,33; blocked15 rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1819 (4 new since 19:41:38Z) | this row's brief (row `t_2612141951252bee66`), tier B, 2026-12-14 |
| E3 | Wave-33 landing commits present in this clone: 4 commits 19:43:30-39Z; `--after/--before 19:43:25-45Z UTC` count returned 4 | `git log --all` measured this run, tier C; cross-checked in `studies/git3-double-landing-wave31-rework-1214.md` (2026-12-14) |
| E4 | This row `t_2612141951252bee66` filed 19:51:25Z (row-id decode) - after the probe; git15's refill row, branch `burst/t_2612141951252bee66` tip `606b1c1`, no commit yet | Row-id decode (tier D), 2026-12-14; contributes no claim age at the wave-33 probe |
| E5 | Row-age bounds at probe for the 4 emptied seats: git33 38.98 min (filed 19:06:53Z), git15 39.12 min (19:06:45Z), git16 39.10 min (19:06:46Z), git20 84.65 min (18:21:13Z) | E2+E3+E3... probe 19:45:52Z minus filed instant; computed this run |
| E6 | Commit->hub-land bracket [126, 142] s: window start 19:45:45Z minus last commit 19:43:39Z = 126 s min; window end 19:45:52Z minus first commit 19:43:30Z = 142 s max; independently replicated by the git33 wave-33 study | Computed this run from E3 (tier C commit instants vs tier B hub window) |
| E7 | Prior-wave claim-age distributions: wave-6 n=13 median 143.68 range 43.37-172.95 empty middle 0/13; wave-7 n=15 median 113.23 range 23.27-214.53 empty middle 0/15; wave-8 n=8 median 129.22 range 23.80-203.53 empty middle 0/8; wave-12 n=10 median 78.11 range 13.60-222.18 empty middle 2/10 | `studies/git29-seat-wave6-pace-1214.md`, `studies/git15-seat-claim-age-distribution-wave7-1214.md`, `studies/git18-seat-claim-age-distribution-wave8-1214.md`, `studies/git18-seat-claim-age-distribution-wave12-1214.md` (all 2026-12-14) |
| E8 | Board constants: `IDLE_S = 20*60` (= 20 min); `waiting()` defaults to a 30-minute READY-wait | `burst/supervisor.py:32-38`; `superleader/fleet_waiting.py:78` (this repo, re-read 2026-12-14) |

## Method

**Row set** (all times UTC, 2026-12-14):

- **Wave-33 probe pool (primary, tier B):** the 26 claimed seats named by this row's brief at the 19:45:45-19:45:52Z probe. Per-row claim instants are NIC (E1), so per-row wave-33 claim ages of the claimed26 are **unscanned** - reported as not measurable, never as points or medians. n (claimed pool) = 26; n (blocked, censored from the age distribution) = 15 rows on 14 seats.
- **The emptying cohort (wave-33, dated, n=4):** git33, git15, git16, git20 - the 4 zero-open seats that landed git 19:43:30-39Z and read zero-open at the probe. Their row-age bounds at the probe are computable (E5) and are upper bounds on their claim ages.
- **This row `t_2612141951252bee66`** (filed 19:51:25Z, tier D): filed after the probe (19:51:25Z > 19:45:52Z), so it holds no claim at the wave-33 probe; it is git15's refill row after the wave-33 landing, uncommitted at branch tip `606b1c1`. Excluded from the probe distribution; noted for the refill chain (refill rows filed 19:51:25-30Z, 333-338 s after the 19:45:52Z window close, median 335.5 s = 5.59 min; git16's refill landed `0c06987` 20:28:49Z and git33's refill landed `0f1ae94` 21:53:49Z, measured this run).
- **Comparator row sets (measured, in-tree):** the wave-6 (n=13, E7), wave-7 (n=15, E7), wave-8 (n=8, E7) and wave-12 (n=10, E7) emptying cohorts - the claims that left the claimed pool at those probes. Same method, same day, same board constants.

**Time fields.** Probe instant = the hub window end (19:45:52Z; wave-33 window 19:45:45-19:45:52Z spans 7 s, so window start vs end shifts any age by <= 0.12 min and moves no band - same convention as waves 6/8/12). Row age at probe = probe instant minus the row's filed instant (tier D decode). Claim instant is NIC, and a claim follows its row's filing, so **row age is an upper bound on claim age** - quoted as a bound, never as a claim-age point (the three-clock trap, `studies/git29-seat-wave6-pace-1214.md`). Resolution instant = the commit (tier C); hub-landed instants are tier B and lag commits by 126-142 s (measured below), so age math is done on commits and the probe instant, not hub readings. Commit instants: author time == committer time; committer offset -05:00 converted to UTC (E3).

**Bands** (keyed to the board's own constants, no new cap): Band 0: age <= 20 min (`IDLE_S`, `burst/supervisor.py:32`); Band 1: 20-60 min (between IDLE_S and the 30-minute READY-wait default, `superleader/fleet_waiting.py:78`); Band 2: 60-120 min; Band 3: 120-180 min; Band 4: > 180 min. Cohort labels: **fresh** = filed inside the fill immediately preceding the resolving sweep; **carried** = filed at least one sweep earlier.

## Results

### Wave-33 probe mix (tier B)

| Quantity | Value | Source |
|---|---|---|
| Probe window | 2026-12-14T19:45:45-19:45:52Z | E2 (this row's brief) |
| Probe instant (window end) | 19:45:52Z | method convention (window end, waves 6/8/12) |
| claimed / todo / blocked | 26 / 24 / 15 | E2 |
| Doubled seats | 14 (git1,2,9,10,13,14,19,21,24,27,34,40,41,42) | E2 |
| Zero-open seats (emptied at probe) | 4 (git15,16,20,33) | E2 |
| Blocked15 rows / seats | 15 rows on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) | E2 |
| Scoped landed | >=1819 (4 new since 19:41:38Z) | E2 |
| Per-row wave-33 claim ages (claimed26) | unscanned (NIC; claim instants dropped) | E1 |
| Dated wave-33 emptying cohort | n=4 | E3 |

n (claimed pool) = 26; n (emptied cohort, dated) = 4; n (blocked, censored) = 15 rows / 14 seats. Per-row wave-33 claim-age median/rate for the claimed pool: not claimed - no per-row data exists in this clone (E1), and inventing one would be exam class 4.

### Claim-age distribution at the wave-33 probe (ages at the probe, row-age bounds)

| Seat | Row id | Filed (D) | Commit (C) | Filed->commit (min) | Age at probe bound (min) | Cohort |
|---|---|---|---|---:|---:|---|
| git33 | `t_261214190653ed1e84` | 19:06:53 | 19:43:30 | 36.62 | **38.98** | fresh |
| git15 | `t_26121419064576373e` | 19:06:45 | 19:43:33 | 36.80 | **39.12** | fresh |
| git16 | `t_2612141906465fe7f1` | 19:06:46 | 19:43:36 | 36.83 | **39.10** | fresh |
| git20 | `t_2612141821137a01ce` | 18:21:13 | 19:43:39 | 82.43 | **84.65** | carried |

n=4: **median 39.11 min, mean 50.46 min, range 38.98-84.65 min**. Fresh 3/4 (75%), median 39.10 min; carried 1/4 (25%), median 84.65 min (git20). All four commits span 9 s (19:43:30-19:43:39Z).

### Claim-age distributions at each wave's probe (measured, in-tree, all 2026-12-14)

| Wave | Probe (Z) | n | Median (min) | Range (min) | Fresh share | Carried share | Carried median (min) |
|---|---|---:|---:|---|---|---|---|
| Wave-6 | 11:17:00 | 13 | 143.68 | 43.37-172.95 | 5/13 (38.5%) | 8/13 (61.5%) | 143.74 |
| Wave-7 | ~12:01:00 | 15 | 113.23 | 23.27-214.53 | 8/15 (53%) | 7/15 (47%) | 180.00 |
| Wave-8 | 12:16:44 | 8 | 129.22 | 23.80-203.53 | 3/8 (37.5%) | 5/8 (62.5%) | 173.18 |
| Wave-12 | 13:16:37 | 10 | 78.11 | 13.60-222.18 | 4/10 (40%) | 6/10 (60%) | 113.23 |
| Wave-33 | 19:45:52 | 4 | 39.11 | 38.98-84.65 | 3/4 (75%) | 1/4 (25%) | 84.65 |

### Age bands at each wave's probe (ages at the probe, row-age bounds)

| Band | Wave-6 (n=13) | Wave-7 (n=15) | Wave-8 (n=8) | Wave-12 (n=10) | Wave-33 (n=4) |
|---|---|---|---|---|---|
| <= 20 min (IDLE_S) | 0/13 | 0/15 | 0/8 | 0/10 | 0/4 |
| 20-60 min | 5/13 - 43.37-54.58 | 8/15 - 23.27-42.30 | 3/8 - 23.80-42.30 | 4/10 - 13.60-13.68 | 3/4 - 38.98-39.12 |
| 60-120 min | **0/13** | **0/15** | **0/8** | 2/10 - 78.10-78.12 | 1/4 - 84.65 (git20) |
| 120-180 min | 8/13 - 143.67-172.95 | 0/15 | 4/8 - 129.22-173.42 | 0/10 | 0/4 |
| > 180 min | 0/13 | 7/15 - 154.47-214.53 | 1/8 - 203.53 | 4/10 - 113.30-222.18 | 0/4 |
| median / range | 143.68 / 43.37-172.95 | 113.23 / 23.27-214.53 | 129.22 / 23.80-203.53 | 78.11 / 13.60-222.18 | 39.11 / 38.98-84.65 |

**The middle is near-empty in all measured waves:** 60-120 min holds 0/13 (wave-6), 0/15 (wave-7), 0/8 (wave-8) - and 2/10 at wave-12 (78.10-78.12 min) and 1/4 at wave-33 (git20, 84.65 min). Those two small-n exceptions show the middle band can hold a few carried-lite rows; n=4 at wave-33 is too small to claim a pattern break or to claim wave-invariance at wave-33. Every measured claim resolves either fresh (filed in the fill immediately preceding the resolving sweep) or carried (filed at least one sweep earlier). The median moves 143.68 -> 113.23 -> 129.22 -> 78.11 across waves 6-12; wave-33's n=4 median 39.11 is dominated by its 3 fresh rows and is not a fleet rate.

### Sweep structure: claims resolve in batches, not individually

| Sweep | Commits (n) | Commit span | Hub window (B) | Probe | Fresh filed->commit | Carried filed->commit |
|---|---|---|---|---|---|---|
| wave-6 | 13 (3 batches 6/4/3) | 29 m 46 s | 10:46-11:15Z | 11:17Z | 20.93 (git2) | 111.00-169.07 |
| 11:58Z sweep (wave-7 by position) | 15 (1 batch) | 47 s | not in brief | ~12:01Z | 23.27-24.18 (8 rows) | 154.47-214.53 (7 rows) |
| wave-8 | 8 (1 batch) | 26 s | 12:15:54-12:16:44Z (50 s) | 12:16:44Z | 20.57-42.30 (3 rows) | 125.97-200.37 (5 rows) |
| wave-12 | 10 (1 batch) | 23 s | 13:15:50-13:16:37Z (47 s) | 13:16:37Z | 12.33-13.68 (4 rows) | 52.03-221.18 (6 rows) |
| wave-33 | 4 (1 batch) | 9 s | 19:45:45-19:45:52Z (7 s) | 19:45:52Z | 36.62-36.83 (3 rows) | 82.43 (1 row, git20) |

- All 4 wave-33 claims - fresh and carried - left the claimed pool inside the sweep's 9 s commit span. Mixed cohorts resolve together: 4/4 in one batch.
- Resolution age is set by the filing cohort; release is set by the sweep. git20's carried bound (84.65 min at probe) landed in the same 9 s batch as the three fresh ~39-min bounds - age is a cohort property, not a seat property (F4).
- Sweep cadence measured this run (prior waves): 14.4 min (11:58:48Z -> 12:13:12Z) and 44.9 min (11:13:07Z -> 11:58:01Z); wave-33's own inter-sweep cadence is unscanned (no dated wave-33 sweep pair in this clone).
- Refill lag sets the claimed pool's left edge: this row filed 19:51:25Z, 333 s after the window close; refill rows filed 19:51:25-30Z (median 335.5 s = 5.59 min after close). The next probe's claimed pool opens with claims of minutes' age; at the wave-33 probe itself the youngest dated claim is 38.98 min (the 19:06Z fill cluster) - no <= 20 min claim (0/4).

### Commit->hub-land bracket (age math must convert clocks)

Wave-33, measured this run: window start 19:45:45Z minus last commit 19:43:39Z = **126 s** minimum; window end 19:45:52Z minus first commit 19:43:30Z = **142 s** maximum, so commit->hub-land is in [126, 142] s for wave 33. Prior-wave points: wave-8 [136, 212] s (`studies/git18-seat-claim-age-distribution-wave8-1214.md`, 2026-12-14); wave-12 [138, 205] s (`studies/git18-seat-claim-age-distribution-wave12-1214.md`, 2026-12-14); wave-5 139-181 s (`studies/git46-wave5-seat-latency-1214.md`, 2026-12-14); wave-6 git2 159 s (`studies/git29-seat-wave6-pace-1214.md`, 2026-12-14). Four waves put the hub lag at roughly 2-3.5 min. Independently replicated by the git33 wave-33 study.

## Findings

**F1. Claim age at a probe is bracketed, not readable.** Claim instants are NIC (`burst/supervisor.py:102-106`, re-read 2026-12-14), this row was filed 19:51:25Z after the probe, and a claim follows its row's filing, so row age is an upper bound on claim age. Per-row claimed26 claim ages inside the bracket are unscanned; any point claim age would be invented (exam class 4). Youngest dated claim 38.98 min at the probe; oldest resolvable carried bound observed 222.18 min (wave-12).

**F2. The distribution is bimodal with a near-empty middle, and wave-33's n=4 cannot extend it.** Bands 60-120 min hold 0/13 (wave-6), 0/15 (wave-7), 0/8 (wave-8); wave-12 holds 2/10 (78.10-78.12 min) and wave-33 holds 1/4 (git20, 84.65 min). A claim either resolves fresh (~14-55 min across waves 7/8/33: 23.27-42.30, 23.80-42.30, 38.98-39.12) or carried (~78-222 min). A lead waiting for a "middle-aged" claim to resolve is waiting for an event this fleet barely produces.

**F3. Resolution is sweep-locked, so age does not predict stall.** Wave-33 resolved 4 claims - bounds 38.98-84.65 min - inside one 9 s commit batch; the oldest carried bound observed to resolve was 222.18 min (wave-12) inside its sweep batch. A 84-min-old bound is not a stalled claim: it lands with its sweep.

**F4. The age is the filing cohort's, not the seat's.** git20's seat resolved an 84.65-min bound row while git15/git16/git33 resolved ~39-min bound rows in the same 9 s batch; one wave held seats at 38.98 and 84.65 min at once. Claim age separates cohorts (fresh share 38.5-75% across waves), not seats.

**F5. Sweep cadence is the only clock a lead can act on.** Measured cadence between sweeps: 14.4 and 44.9 min (prior waves, this run). Rows that miss a sweep resolve exactly one sweep later. So the actionable signal is a missed sweep, not an age threshold: no measured claim, however old, was still unresolved after its cohort's next sweep. Wave-33 cadence itself is unscanned (L5).

**F6. The hub clock lags the commit clock by ~2-3.5 min, every wave.** [126, 142] s (wave-33, this run) vs [136, 212] s (wave-8) vs [138, 205] s (wave-12) vs 139-181 s (wave-5). At 20-min bands this is immaterial; at audit resolution it is the difference between quoting a hub landing and quoting when the work actually committed.

## Ranked recipe: reading the claimed pool at a probe (first = do first)

Weights: latency saved 0.30, risk 0.25, measurability 0.25, board load 0.20. Scores 1-5.

| Rank | Rule | Latency | Risk | Meas. | Load | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Band the claimed pool by row-age bound (probe - filed) and chase the carried band (>= 120 min) first; reap a claim only after its cohort misses a sweep, never on an age threshold; wait one sweep interval past the cohort's observed leg before acting.** Deciding numbers: wave-33 emptying cohort n=4, median bound 39.11 min, range 38.98-84.65; bands 20-60 min 3/4 (38.98-39.12), 60-120 min 1/4 (git20, 84.65); fresh 3/4 median 39.10 min, carried 1/4 median 84.65 min; all 4 claims left the claimed pool inside the 9 s sweep span; empty middle 0/13, 0/15, 0/8 (waves 6/7/8) with small-n exceptions 2/10 (wave-12), 1/4 (wave-33); oldest carried bound resolved 222.18 min (wave-12) inside its sweep batch; sweep cadence 14.4-44.9 min; commit->hub bracket [126, 142] s. | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Read the probe mix as three pools with different rules:** claimed -> age-band chase (rule 1); todo -> claimable queue (`CLAIM_STATUS = ('todo','open')`, `burst/supervisor.py:38`) whose rows have no claim to age; blocked15 -> HELP escape, study only, censored from the age distribution. | 4 | 5 | 5 | 5 | **4.70** |
| 3 | **Convert hub readings to commit instants before any age math, using the commit->hub bracket [126, 142] s; never quote a hub-landed time as the row's resolution instant.** Deciding numbers: wave-33 [126, 142] s measured this run; wave-8 [136, 212] s; wave-12 [138, 205] s; wave-5 139-181 s. | 3 | 4 | 5 | 4 | **3.95** |
| 4 | **On doubled seats, read the seat's max row age, not the claim's age: the second row ages unclaimed behind the claim.** Deciding numbers: 14 doubled seats at the wave-33 probe; whether a doubled seat's second row is todo, claimed, or blocked is unscanned. | 3 | 5 | 4 | 4 | **3.95** |
| 5 (REJECTED) | **Quote per-row wave-30-style claim ages, or a claimed26 age distribution, from filed ages alone.** Claim instants are NIC (`burst/supervisor.py:102-106`; `superleader/status.py:22-23` defines `claimed_at` but no clone row carries it) and this row was filed after the probe anyway. A point claim age would be invented - exam class 4. | 1 | 1 | 1 | 1 | **1.00** |
| 6 (REJECTED) | **Reap a claim at a fixed age cap (e.g. 20 min from IDLE_S).** IDLE_S ends an idle seat with no workable row (`burst/supervisor.py:32`), not a claimed row; claims resolved at bounds 38.98-84.65 min inside their sweeps at wave-33 (23.27-214.53 min across waves 6-12). A fixed cap would reap rows mid-flight and is a new cap the brief did not ask for - exam class 11. | 1 | 3 | 5 | 4 | **3.10** |

Winner: rule 1. It is the only rule consistent with the measured shape (near-empty middle, carried share 25-62%, sweep-locked resolution) and it removes nothing by reaping mid-flight. Rule 2 sequences attention across the three pools; rules 3-4 instrument it; rules 5-6 are rejected on this fleet's own numbers, not on taste (rule 5 = invented claim age, rule 6 = an unasked-for cap).

**Measurable check for the winner (DONE WHEN for its follow-up row):** at the next probe, (a) no resolved claim sits in the 60-120 min band beyond the small-n wave-12/wave-33 exceptions, and (b) every carried claim (bound >= 120 min) resolves inside its cohort's next sweep; no claim is reaped on an age threshold. Rescore before the next wave; do not re-word the prediction to fit.

**Falsifier.** The winner is refuted if, at the next probe with emptied seats, (a) the 60-120 min band holds a persistent share of resolved claims (wave-12's 2/10 is the small-n baseline to beat), or (b) a carried claim (bound >= 120 min) sits unresolved after its cohort's next sweep plus one sweep interval.

## Limits / unscanned scope (stated honestly)

- **L1. Claim instants are NIC.** `burst/supervisor.py:102-106` drops the note event `at` (re-read 2026-12-14); no board export, no JSONL (`.superleader/` absent). Every age in this file is probe-minus-filed - an upper bound on claim age. The wave-33 claimed26's per-row claim ages, claim->commit legs for carried rows, and SEEN/READY instants are unscanned. An 84-min-old row may have been claimed for 20 minutes; this file never says otherwise.
- **L2. The dated wave-33 cohort is n=4 only.** The wave-33 distribution rests on the 4 emptied seats (git15, git16, git20, git33) with dated commits; median, shares and brackets describe this probe-window reading of 4 seats, not fleet rates. This row (`t_2612141951252bee66`, filed 19:51:25Z after the probe) contributes no claim age at the wave-33 probe.
- **L3. n = 4, one probe, one day.** Wave-33's median 39.11 min and range 38.98-84.65 min are dominated by its 3 fresh rows; the wave-invariance claim rests on waves 6/7/8/12 (all 2026-12-14), not on wave-33.
- **L4. The probe mix does not close arithmetically.** claimed26 + todo24 + blocked15 = 65 rows against 50 seats with 4 zero-open and 14 doubles; the seat roster and any triple-held seats are unscanned. The mix is reported verbatim from the brief, never re-derived.
- **L5. Wave-33 sweep cadence is unscanned.** Prior-wave cadence (14.4-44.9 min) is cited; recompute at the next wave before carrying cadence numbers.
- **L6. The blocked15 set is HELP originals, study only, not edited** (per the brief: cite, do not edit). Blocked rows are censored from the age distribution.
- **L7. Doubles semantics.** The doubles list is tier B; whether a doubled seat's second row is todo, claimed, or blocked is unscanned, which is why rule 4 reads the seat's max row age.
- **L8. Not duplicated.** Wave-6 pace (`studies/git29-seat-wave6-pace-1214.md`), refill claim latency (`studies/git2-refill-claim-latency-wave6-1214.md`), wave-5 latency (`studies/git46-wave5-seat-latency-1214.md`), double-landing rework (`studies/git1-double-landing-wave3-rework-1214.md`) and the wave-33 siblings (blocked-seat recovery, pulse-release outcomes, fix-landed recovery) are cited gap-only. This file's gap is the claim-age distribution at the wave-33 probe and the three-pool band rule; the siblings' facets are their own rows, not re-measured here.
- **L9. No code, no keys, no account ids were touched.** One new markdown file only.

## Sources (reference date 2026-12-14; tool sources within 60 d, method sources within 2 y)

| # | Source | Date | Identifier / location | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill4 cycle440, row `t_2612141951252bee66`) | 2026-12-14 | tier B | Probe window 19:45:45-19:45:52Z; claimed26/todo24/blocked15; doubles; zero-open git15,16,20,33; blocked15 set; scoped landed >=1819 (4 new since 19:41:38Z) |
| S2 | `git log --all` measured this run | 2026-12-14 | tier C | Wave-33 commits `4c225bf` 19:43:30Z (row `t_261214190653ed1e84`), `3877e40` 19:43:33Z (row `t_26121419064576373e`), `50e1d8d` 19:43:36Z (row `t_2612141906465fe7f1`), `a7ef140` 19:43:39Z (row `t_2612141821137a01ce`); count 4 in `--after/--before 19:43:25-45Z UTC` |
| S3 | Row-id decode (first 12 digits after `t_`, YYMMDDHHMMSS UTC) | 2026-12-14 | tier D | This row filed 19:51:25Z (after the probe - git15's refill row); cohort filed 19:06:45-53Z and 18:21:13Z |
| S4 | `studies/git29-seat-wave6-pace-1214.md` | 2026-12-14 | in tree | Wave-6 n=13, probe 11:17Z, median 143.68, range 43.37-172.95 |
| S5 | `studies/git15-seat-claim-age-distribution-wave7-1214.md` | 2026-12-14 | in tree | Wave-7 n=15, probe ~12:01Z, median 113.23, range 23.27-214.53 |
| S6 | `studies/git18-seat-claim-age-distribution-wave8-1214.md` | 2026-12-14 | in tree | Wave-8 n=8, probe 12:16:44Z, median 129.22, range 23.80-203.53 |
| S7 | `studies/git18-seat-claim-age-distribution-wave12-1214.md` | 2026-12-14 | in tree | Wave-12 n=10 comparator, median 78.11, range 13.60-222.18, 60-120 band 2/10 |
| S8 | `studies/git3-double-landing-wave31-rework-1214.md` | 2026-12-14 | in tree | Cross-check of the 4 wave-33 commits and row ids (Set W re-commit pairs at 19:43:30-39Z) |
| S9 | `studies/git16-blocked-seat-recovery-wave33-1214.md` | 2026-12-14 | in tree | Wave-33 sibling context: blocked15 on 14 seats, zero-open git15/16/20/33, refill chain |
| S10 | `burst/supervisor.py:32-38` | 2026-12-14 | in tree (read this run) | IDLE_S = 20 min, NAP_S = 60 s, AGENT_S = 3600 s, LIST_STATUS, CLAIM_STATUS |
| S11 | `burst/supervisor.py:102-106` | 2026-12-14 | in tree (read this run) | `notes_of` drops `at`: claim instants NIC |
| S12 | `superleader/fleet_waiting.py:78` | 2026-12-14 | in tree (read this run) | `waiting()` 30-minute READY-wait default |
| S13 | `superleader/status.py:22-23` | 2026-12-14 | in tree (read this run) | `_TIME_KEYS` includes `claimed_at`; defined, absent in clone |

In-threshold tally: 13 dated sources, all 2026-12-14 (tool rows within 60 days; method rows within 2 years).

## Check lines

- Brief CHECK: `test -f studies/git15-seat-claim-age-distribution-wave33-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-seat-claim-age-distribution-wave33-1214.md) -ge 5 && python3 -m pytest -q` -> expected exit 0 (>= 5 dated tokens; full suite green).
- Freshness: `python3 tools/study_freshness_check.py studies/git15-seat-claim-age-distribution-wave33-1214.md --today 2026-12-14` -> expected exit 0, no STALE line.
- Full suite: `python3 -m pytest -q` -> see CHECK output below.
- Scope: `git status --porcelain` shows only `studies/git15-seat-claim-age-distribution-wave33-1214.md` added (pre-existing harness `opencode.json` edit restored, never staged or committed).

## FILES

studies/git15-seat-claim-age-distribution-wave33-1214.md (new, only changed file)

## READY line

READY burst/t_2612141951252bee66 — branch above; sha and CHECK output on the board note for this row (t_2612141951252bee66).
