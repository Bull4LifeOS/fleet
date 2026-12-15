# SL-GOAL study: git28 seat claim-age distribution wave48 - claimed pool refills past a flat blocked15; row age bounds claim age, never equals it

Slug: `git28-seat-claim-age-distribution-wave48-1214` · Seat: git28 · This row: `t_261215002723052c7a` (SL-GOAL fill6 cycle466, filed 2026-12-15T00:27:23Z by row-id decode) · Cohort: the wave-48 probe reported in this row's brief (2026-12-15, tier B) reading claimed26/todo20/blocked15; zero-open git5,7,28,32,34,44 (the 6 seats emptied by routing-out/lease-expiry with no git landing since BASE, limit100-verified, per the brief); scoped landed >=1901.

Study date: 2026-12-15.

FILES: studies/git28-seat-claim-age-distribution-wave48-1214.md (new, only changed file)

## STUDY note (FIRST-GO, five parts, written before the first body line)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run: `ls tools/` shows only `study_freshness_check.py`, so `test_study_door.py` does not exist in this clone (same absence recorded by `studies/git28-seat-claim-age-distribution-wave46-1214.md:11` and `studies/git11-claimed-to-land-cycle-time-wave47-1214.md:56-59`). The note therefore ships in-file ahead of the body, this seat's established pattern; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git28-seat-claim-age-distribution-wave48-1214.md` answering one question: at the wave-48 probe (this row's brief, tier B, 2026-12-15, claimed26/todo20/blocked15, zero-open git5,7,28,32,34,44) what claim-age distribution do the seats hold, what shape does it have (bands, medians, fresh vs carried split), and what should a lead do per age band - when per-row claim instants are not readable in this clone and the wave-48 probe instant itself is not stated in the brief? Deliverable: question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >= 5 dated citations; no code, no other study touched.
- **BEST:** Extend, do not rebuild. The bound-not-point discipline (row age is an upper bound on claim age, never a point) and the cohort table come from this seat's `studies/git28-seat-claim-age-distribution-wave46-1214.md` (2026-12-14); the multi-fill drain exception (middle band populated) from `studies/git18-seat-claim-age-distribution-wave43-1214.md` (2026-12-14); the freshest probe anchor (wave-47 claimed22/todo25/blocked15, >=1897, hub window 2026-12-15T00:01:17-26Z, per-row cycles NIC) from `studies/git11-claimed-to-land-cycle-time-wave47-1214.md` (2026-12-15); the NIC proof for claim instants from `burst/supervisor.py:102-106` (re-read this run). Gaps only this file fills: (1) no prior wave-48 claim-age file exists (slug search this run is clean); (2) the wave-48 probe mix has not been read against the wave-43/45/46/47 probes or the measured age distributions; (3) wave-48 emptying is routing-out/lease-expiry with no git landing since BASE (brief, limit100-verified) - a different emptying mechanism from the git-landing sweeps of waves 45-47, so the emptied cohort must not be priced as resolved claims.
- **DATA:** Tier B (this row's brief, 2026-12-15): claimed26/todo20/blocked15; doubles git1,2,3,9,10,13,14,16,19,21,24,27,40,42; zero-open git5,7,28,32,34,44; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (HELP originals, study only, cite do-not-edit); scoped landed >=1901; the 6 study seats emptied by routing-out/lease-expiry with no git landing since BASE (limit100-verified). Tier D: row-id decode (first 12 digits after `t_` = YYMMDDHHMMSS UTC) for this row (filed 2026-12-15T00:27:23Z, 1,557 s = 25.95 min after the wave-47 window end 2026-12-15T00:01:26Z - a post-wave-47 refill row, not a wave-48 cohort member with a measurable age). Tier M: probe shares, probe-to-probe deltas and pooled fresh/carried counts recomputed with stdlib `datetime` this run from the cited tier-B mixes and the measured prior waves. Claim instants are NIC: `burst/supervisor.py:102-106` `notes_of` keeps `by`/`note` and drops the event `at`, no board export, no JSONL (`.superleader/` gitignored), so every age below is probe-minus-filed - an upper bound on claim age, never a claim-age point. The wave-48 probe instant is not in the brief and is unscanned; no wave-48 median is claimed.
- **PLAN:** (1) confirm the slug is free and `test_study_door.py` is absent; (2) freeze the wave-48 probe mix from the brief (tier B, quoted verbatim); (3) anchor it against the wave-43/45/46/47 probes (in-tree, 2026-12-14/15); (4) pull the measured claim-age distributions from waves 6/7/8/12/17/23/26/28/33 and the wave-43 drain cohort; (5) band the ages on the board's own constants and compute medians/rates; (6) state what wave-48 changes (flat blocked15, claimed pool back up, emptying without landing) and what it does not (no per-row ages); (7) rank the lead's per-band rules with deciding numbers; (8) hand CHECK, freshness and the full suite to the checker sub-agent; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK `test -f studies/git28-seat-claim-age-distribution-wave48-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-seat-claim-age-distribution-wave48-1214.md) -ge 5 && python3 -m pytest -q` passes; `python3 tools/study_freshness_check.py studies/git28-seat-claim-age-distribution-wave48-1214.md --today 2026-12-15` exits 0 with no STALE line; question, method (row sets + time fields, bands), results tables (n + medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope all present; claim instants labelled NIC, no invented wave-48 claim age or median; `git status --porcelain` shows only this studies file added (the pre-existing harness `opencode.json` edit restored, never staged); full suite green.

Stand-down: `studies/git28-seat-claim-age-distribution-wave48-1214.md` did not exist before this round (checked 2026-12-15; repo-wide wave48 search returns 0 hits). Prior fills in flight are cited gap-only, not duplicated. This seat's facet (claim-age distribution at probe) is owned here for wave-48 only; the wave-48 siblings own their facets and are cited, not re-measured: git5 claimed-to-land cycle time, git7 claimed-to-land cycle time (second cohort), git32 FIX->LANDED recovery, git34 HELP escape resolution rate, git44 seat wave-48 pace. git28's own traceable numbers: carried bound 143.72 min at the wave-6 probe (`studies/git18-seat-claim-age-distribution-wave8-1214.md:91`, 2026-12-14); zero-open at the wave-46 probe (`studies/git28-seat-claim-age-distribution-wave46-1214.md:3`, 2026-12-14); zero-open again at the wave-48 probe via routing-out/lease-expiry (this row's brief, 2026-12-15).

## Question

At the wave-48 probe (this row's brief, tier B, 2026-12-15) the board reads claimed26 / todo20 / blocked15, and the six seats that emptied are git5, git7, git28, git32, git34, git44 - emptied by routing-out/lease-expiry with no git landing since BASE (limit100-verified), not by a landing sweep. **How old are the claims the 26 claimed seats hold, what shape does the claim-age distribution have (bands, medians, fresh vs carried split), and what should a lead do per age band - when per-row claim instants and the wave-48 probe instant are not readable in this clone?**

Sub-questions:

- (a) What claim-age distribution is measurable at all, given `burst/supervisor.py:102-106` drops note `at`, no board export exists, and the wave-48 probe instant is unstated?
- (b) Does the measured shape (waves 6/7/8/12/17/23/26/28/33 plus the wave-43 drain cohort) hold so a wave-48 rule can be priced, given the claimed pool moved 22 -> 26 against wave-47 while blocked held at 15?
- (c) The wave-48 emptied seats left without a git landing: are their claim ages "resolved" ages, and what must a lead not infer from an empty seat here?
- (d) What sets the age a lead should chase: the claim's own age, the row's filing cohort, or the sweep cadence?
- (e) What is explicitly not measurable here and must not be invented?

## Prior work read (named, read 2026-12-15 before writing)

| Source | What it already settles | Reused here |
|---|---|---|
| `studies/git28-seat-claim-age-distribution-wave46-1214.md` (2026-12-14) | Nine measured probes (waves 6/7/8/12/17/23/26/28/33): fresh <= 54.58 min, carried >= 69.68 min, 54.58-69.68 min gap holds 0 in all nine; wave-46 probe claimed23/todo21/blocked15, >=1892 | Direct predecessor, same seat/facet; cohort table and gap law reused |
| `studies/git18-seat-claim-age-distribution-wave43-1214.md` (2026-12-14) | Wave-43 drain cohort n=15 measured in-clone: median bound 176.73 min, range 56.48-276.57, fresh 1/15, carried 14/15, middle band 5/15 - empty middle breaks in a multi-fill drain | The exception that prices rule 1's drain case |
| `studies/git15-seat-claim-age-distribution-wave45-1214.md` (2026-12-14) | Wave-45 probe claimed27/todo17/blocked15, >=1881; pooled waves 6/7/8/12/33 n=50 fresh 23/50 carried 27/50 | Probe progression anchor, pooling precedent |
| `studies/git11-claimed-to-land-cycle-time-wave47-1214.md` (2026-12-15) | Wave-47 hub window 2026-12-15T00:01:17-26Z (9.0 s, n=5, proofs PASS); probe claimed22/todo25/blocked15, >=1897; 0/5 per-row cycles computable; 0 of 3,045 commits in-window | Freshest prior probe; latest proof per-row clocks stay NIC |
| `studies/git15-seat-claim-age-distribution-wave33-1214.md` (2026-12-14) | Wave-33 cohort n=4, median 39.11 min, fresh 3/4 (75%) - fresh snap-back after the wave-28 all-carried pass | Fresh-end comparator |
| `studies/git29-seat-wave6-pace-1214.md` (2026-12-14) | Wave-6 cohort n=13, three batches 6/4/3; filed->commit as an upper bound on claim->commit | Bound discipline (three clocks) |
| `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14) | Filed->landed must not be misread as recovery speed; row age and resolution speed decouple | Age-vs-stall discipline |
| `burst/supervisor.py:32-38` (read 2026-12-15) | `IDLE_S = 20*60`, `NAP_S = 60`, `AGENT_S = 60*60`, `CLAIM_STATUS = ('todo','open')` | Band edges; no new cap invented |
| `burst/supervisor.py:102-106` (read 2026-12-15) | `notes_of` returns `by`/`note` and drops the event `at` | Why claim instants are NIC |
| `superleader/fleet_waiting.py:78` (read 2026-12-15) | `waiting(rows, now, min_minutes=30)` - the board's own 30-min READY-wait default | Wait threshold context |
| `superleader/status.py:22-23` (read 2026-12-15) | `_TIME_KEYS` includes `claimed_at` - defined, no clone row carries it | Claim-age field absent: unscanned, not zero |

## Evidence availability (measured 2026-12-15)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row SEEN/READY/LANDED notes) are hub-side, not exported to this clone; `notes_of` drops the event `at` | `burst/supervisor.py:102-106` (re-read this run); `.superleader/` gitignored, absent |
| E2 | Wave-48 probe mix: claimed26/todo20/blocked15; doubles git1,2,3,9,10,13,14,16,19,21,24,27,40,42; zero-open git5,7,28,32,34,44; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (HELP originals, study only); scoped landed >=1901; the 6 zero-open seats emptied by routing-out/lease-expiry with no git landing since BASE (limit100-verified) | this row's brief (row `t_261215002723052c7a`), tier B, 2026-12-15 |
| E3 | Wave-48 probe instant is not stated in the brief; this row filed 2026-12-15T00:27:23Z (tier D), 1,557 s (25.95 min) after the wave-47 window end 00:01:26Z | row-id decode this run; wave-47 window from `studies/git11-claimed-to-land-cycle-time-wave47-1214.md` (2026-12-15) |
| E4 | Wave-47 probe (prior anchor): hub window 2026-12-15T00:01:17-26Z, n=5 seats git4,8,11,19,31; claimed22/todo25/blocked15; scoped >=1897 (5 new since 2026-12-14T23:48:41Z); 0/5 per-row cycles computable, 0 of 3,045 commits in-window | `studies/git11-claimed-to-land-cycle-time-wave47-1214.md:83-91,161-163` (2026-12-15) |
| E5 | Measured distributions waves 6-33 (nine probes): medians 143.68 / 113.23 / 129.22 / 78.11 / 84.98 / 256.58 / 126.89-138.28 / all-carried n=16 / 39.11 min; fresh <= 54.58 min, carried >= 69.68 min, gap 54.58-69.68 min holds 0/73 | `studies/git28-seat-claim-age-distribution-wave46-1214.md` (2026-12-14), E4-E12 there |
| E6 | Wave-43 drain cohort (n=15, measured in-clone): median bound 176.73 min, range 56.48-276.57, fresh 1/15 (7%), carried 14/15 (93%), bands <=20 0/15, 20-60 1/15, 60-120 5/15, 120-180 2/15, >180 7/15; 62 s commit batch | `studies/git18-seat-claim-age-distribution-wave43-1214.md:57,84` (2026-12-14) |
| E7 | Probe progression: wave-43 claimed13/todo22/blocked15 >=1863 (2026-12-14T22:47:40-48:12Z); wave-45 27/17/15 >=1881; wave-46 23/21/15 >=1892; wave-47 22/25/15 >=1897 (2026-12-15T00:01:17-26Z); wave-48 26/20/15 >=1901 | tier B at each wave (cited in E4/E5/E6 and this row's brief), assembled this run |
| E8 | Board constants: `IDLE_S = 20` min, `AGENT_S = 60` min, `CLAIM_STATUS = ('todo','open')`; `waiting()` 30-min default; `claimed_at` defined, absent in clone | `burst/supervisor.py:32-38`; `superleader/fleet_waiting.py:78`; `superleader/status.py:22-23` (re-read 2026-12-15) |
| E9 | Pooled measured cohorts (waves 6/7/8/12/17/23/26/28/33 + wave-43, recomputed this run): n=88, fresh 25/88 (28.4%), carried 63/88 (71.6%) | Tier M recompute this run from E5 + E6 counts (stdlib `datetime`) |

## Method

**Row sets** (all times UTC):

- **Wave-48 probe pool (primary, tier B):** the 26 claimed rows named by this row's brief at the wave-48 probe. Per-row claim instants are NIC (E1) and the probe instant is unstated (E3), so per-row wave-48 claim ages are **unscanned** - reported as not measurable, never as points or medians. n (claimed pool) = 26; n (todo) = 20; n (blocked, censored from the age distribution) = 15 rows on 14 seats.
- **The emptied cohort (wave-48, 6 seats):** git5, git7, git28, git32, git34, git44 - emptied by routing-out/lease-expiry with no git landing since BASE (limit100-verified, E2). Unlike waves 45-47, these seats did not resolve a claim by landing git, so there is no resolution age to price for them; an empty seat here is a routing fact, not a claim-age observation.
- **This row `t_261215002723052c7a`** (filed 2026-12-15T00:27:23Z, tier D): filed after the wave-47 window (E3); the wave-48 probe instant is unstated, so this row's age at the wave-48 probe cannot be computed and it is excluded from the probe distribution. It is git28's refill row for this fill.
- **Comparator row sets (measured, in-tree, 2026-12-14):** the wave-6 (n=13), wave-7 (n=15), wave-8 (n=8), wave-12 (n=10), wave-17 (n=2), wave-23 (n=3), wave-26 (n=2), wave-28 (n=16) and wave-33 (n=4) cohorts (E5), plus the wave-43 drain cohort (n=15, E6) - the claims that left the claimed pool by landing at those probes. Same method, same board constants.

**Time fields.** Row age at probe = probe instant minus the row's filed instant (tier D decode). Claim instant is NIC, and a claim follows its row's filing, so **row age is an upper bound on claim age** - quoted as a bound, never as a claim-age point (the three-clock trap, `studies/git29-seat-wave6-pace-1214.md`, 2026-12-14). For waves 6-43 resolution instant = the commit (tier M in those studies); for wave-48 there is no landing commit for the emptied seats and no stated probe instant, so no wave-48 age is computed at all.

**Bands** (keyed to the board's own constants, no new cap): Band 0: age <= 20 min (`IDLE_S`, `burst/supervisor.py:32`); Band 1: 20-60 min (between IDLE_S and the 30-minute READY-wait default, `superleader/fleet_waiting.py:78`); Band 2: 60-120 min (one agent turn, `AGENT_S` = 60 min, `burst/supervisor.py:34`); Band 3: 120-180 min; Band 4: > 180 min. Cohort labels: **fresh** = filed inside the fill immediately preceding the resolving sweep; **carried** = filed at least one sweep earlier.

## Results

### Wave-48 probe mix (tier B, per-row ages unscanned)

| Quantity | Value | Source |
|---|---|---|
| Probe date | 2026-12-15 (instant unstated in brief) | E2, E3 |
| claimed / todo / blocked | 26 / 20 / 15 (= 61 rows; 42.6% / 32.8% / 24.6%) | E2; shares recomputed this run |
| Doubled seats | 14 (git1,2,3,9,10,13,14,16,19,21,24,27,40,42) | E2 |
| Zero-open seats (emptied at probe) | 6 (git5,7,28,32,34,44) - routing-out/lease-expiry, no git landing since BASE (limit100-verified) | E2 |
| Blocked15 set (HELP originals, study only) | 14 seats / 15 rows (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) | E2 |
| Scoped landed | >=1901 | E2 |
| Per-row wave-48 claim ages | unscanned (NIC; probe instant unstated) | E1, E3 |

n (claimed pool) = 26; n (emptied cohort) = 6; n (blocked, censored) = 15 rows / 14 seats. Per-row wave-48 claim-age median/rate for either pool: not claimed - no per-row data exists in this clone (E1, E3), and inventing one would be exam class 4. Overlaps in the tier-B lists, quoted as given and never re-derived: git34 is both zero-open and in the blocked seat list; the doubles and blocked seat lists share 13 of 14 seats (git3 doubles-only, git34 blocked-only).

### Probe progression waves 43-48 (tier B at each wave; blocked never moves)

| Wave | Probe (Z) | claimed | todo | blocked | Scoped landed |
|---|---|---:|---:|---:|---:|
| Wave-43 | 2026-12-14T22:48:12 | 13 | 22 | 15 | >=1863 |
| Wave-45 | 2026-12-14T23:17:45 | 27 | 17 | 15 | >=1881 |
| Wave-46 | 2026-12-14T23:32:20 | 23 | 21 | 15 | >=1892 |
| Wave-47 | 2026-12-15T00:01:26 | 22 | 25 | 15 | >=1897 |
| Wave-48 | 2026-12-15 (instant unstated) | 26 | 20 | 15 | >=1901 |

Deltas, recomputed this run: wave-47 -> wave-48 claimed +4 (22 -> 26), todo -5 (25 -> 20), blocked 0 (15 -> 15), scoped +4 (>=1897 -> >=1901). Wave-46 -> wave-48: claimed +3, todo -1, blocked 0, scoped +9. Blocked holds at exactly 15 in all five probes while the claimed pool swings 13 -> 27 -> 23 -> 22 -> 26 - the blocked pool is inert at probe resolution, so all probe-to-probe movement is claimed/todo churn (refills claiming, sweeps landing, seats routing out), carrying no age information by itself.

### Claim-age distributions at each measured wave's probe (in-tree, 2026-12-14)

| Wave | Probe (Z) | n | Median bound (min) | Range (min) | Fresh share | Carried share |
|---|---|---:|---:|---|---|---|
| Wave-6 | 11:17:00 | 13 | 143.68 | 43.37-172.95 | 5/13 (38.5%) | 8/13 (61.5%) |
| Wave-7 | ~12:01:00 | 15 | 113.23 | 23.27-214.53 | 8/15 (53%) | 7/15 (47%) |
| Wave-8 | 12:16:44 | 8 | 129.22 | 23.80-203.53 | 3/8 (37.5%) | 5/8 (62.5%) |
| Wave-12 | 13:16:37 | 10 | 78.11 | 13.60-222.18 | 4/10 (40%) | 6/10 (60%) |
| Wave-17 | 14:30:27-29 | 2 | 84.98 | 69.68-100.28 | 0/2 (0%) | 2/2 (100%) |
| Wave-23 | 16:30:22-27 | 3 | 256.58 | 227.82-256.67 | 0/3 (0%) | 3/3 (100%) |
| Wave-26 | 18:00:13-15 | 2 | 126.89-138.28 | 54.12-211.05 | 1/2 (50%) | 1/2 (50%) |
| Wave-28 | ~18:43:34-40 | 16 | - (all-carried, 52 s batch) | - | 0/16 (0%) | 16/16 (100%) |
| Wave-33 | 19:45:45-52 | 4 | 39.11 | 38.98-84.65 | 3/4 (75%) | 1/4 (25%) |
| Wave-43 | 22:48:12 | 15 | 176.73 | 56.48-276.57 | 1/15 (7%) | 14/15 (93%) |
| Wave-48 | 2026-12-15 | 26 claimed / 6 emptied | **unscanned (NIC)** | **unscanned (NIC)** | **unscanned** | **unscanned** |

Wave-28's median/range are not quoted as points (its study carries a title/note discrepancy; only n=16 all-carried membership is reused, per the wave-46 precedent). Waves 44/45/46/47 per-row ages are likewise NIC in-clone (wave-47: 0/5 computable, E4); they enter this file as probe mixes only, never as distributions.

### Bands and the pooled shape

- **Empty inter-band gap (nine probes, waves 6-33):** fresh claims resolve at <= 54.58 min; carried claims resolve at >= 69.68 min; the gap **54.58-69.68 min holds 0 claims in all nine measured probes** (n=73) - wave-46's law, unchanged by wave-48 because wave-48 adds no measured cohort.
- **Drain exception (wave-43):** in a multi-fill drain batch the 60-120 min middle band is populated - 5/15 (33%) at 86.45-116.62 min - against 0/13, 0/15, 0/8 in waves 6/7/8 (`studies/git18-seat-claim-age-distribution-wave43-1214.md:84-86`, 2026-12-14). The gap law and the drain exception coexist: middle-band drain rows sit at >= 86 min, above the gap.
- **Pooled fresh/carried (recomputed this run, E9):** waves 6/7/8/12/17/23/26/28/33 n=73 (fresh 24, 32.9%); adding wave-43 n=15 (fresh 1) gives **n=88, fresh 25/88 (28.4%), carried 63/88 (71.6%)**. Carried dominates every post-wave-33 measured cohort (wave-43 93%, wave-28 100%, wave-23 100%).
- **Wave-48 reading:** the claimed pool rose to 26 while todo fell to 20 and blocked stayed at 15 (E7). With no per-row ages and no probe instant, wave-48 cannot confirm or break the gap law, the drain exception, or the pooled carried share - it is priced from them, and its delta is a pool-size fact only.

### Sweep structure and the wave-48 emptying mechanism

Every measured cohort above resolved inside one commit batch (spans 3-62 s; wave-43: 15 claims, bounds 56.48-276.57 min, inside 62 s). Wave-48's six emptyings are the first in this series with **no git landing** behind them (routing-out/lease-expiry, limit100-verified, E2): no commit batch, no resolution instant, and therefore no resolution age. A lead reading a zero-open seat at wave-48 must not conclude "claim resolved"; the claim's row went somewhere else (routed out or lease-expired), and where it went is unscanned here. The claimed26 pool that remains is untouched by the emptying - its ages are bracketed only by the prior-wave shape.

Refill left edge: prior waves filed refills 4.00-10.13 min after their probe windows (`studies/git28-seat-claim-age-distribution-wave46-1214.md:172`, 2026-12-14). At wave-48 the probe instant is unstated (E3), so the refill lag cannot be computed; this row filed 25.95 min after the wave-47 window end, which bounds the wave-47 -> wave-48 probe gap at <= 25.95 min only if the probe preceded this filing - stated as a bound, not a lag measurement.

## Findings

**F1. Wave-48 claim ages are bracketed, not readable - and wave-48 adds no measured cohort.** Claim instants are NIC (`burst/supervisor.py:102-106`, re-read 2026-12-15), the probe instant is unstated (E3), and the emptied seats landed no git (E2). Per-row wave-48 claim ages for the claimed26 are unscanned; any wave-48 median would be invented (exam class 4). The distribution is priced from waves 6-43 invariance, exactly as wave-46 priced wave-46.

**F2. Blocked is flat at 15 across five probes; all movement is claimed/todo churn.** claimed 13 -> 27 -> 23 -> 22 -> 26, todo 22 -> 17 -> 21 -> 25 -> 20, blocked 15 -> 15 -> 15 -> 15 -> 15, scoped >=1863 -> >=1881 -> >=1892 -> >=1897 -> >=1901 (E7). A lead watching only the claimed count sees churn, not age: the pool refills and drains while the blocked15 HELP originals sit untouched (censored, study only).

**F3. The pooled shape is carried-dominated, with an empty 54.58-69.68 min gap.** Pooled waves 6-43: n=88, fresh 25/88 (28.4%), carried 63/88 (71.6%) (E9); gap holds 0 in the nine waves 6-33 probes (n=73, E5). The median-of-probes is not fleet-representative (39.11-256.58 min across measured waves) - band by cohort, never by a single median.

**F4. The middle band fills only in a drain batch.** Wave-43 (multi-fill drain, n=15) puts 5/15 in 60-120 min where single-fill waves 6/7/8 put 0/13, 0/15, 0/8 (E6). Rule: expect a populated middle exactly when one batch drains several filing fills; expect it empty for a single-fill sweep. Wave-48's claimed26 mix cannot be assigned to either case (ages NIC).

**F5. Emptying without landing breaks the sweep-age inference for those seats.** Waves 45-47 emptied seats by landing git (resolution ages exist, even where NIC in-clone); wave-48 emptied 6 seats by routing-out/lease-expiry with no git landing since BASE (E2). For those seats there is no resolution age and no sweep to miss - chasing them as "stalled claims" misreads the mechanism. Age still bounds what the remaining claimed26 can hold, via F3.

**F6. Resolution is sweep-locked where it happens by landing; cadence remains the actionable clock.** Measured landing batches resolve mixed fresh+carried cohorts together (oldest bound resolved 276.57 min, wave-43; 256.58 min, wave-23). No measured claim, however old, stayed unresolved after its cohort's next landing sweep. The actionable signal is a missed sweep or a routing-out event, not an age threshold; wave-48's own cadence is unscanned (no probe instant, E3).

## Ranked recipe: reading the claimed pool at a probe (first = do first)

Weights: latency saved 0.30, risk 0.25, measurability 0.25, board load 0.20. Scores 1-5.

| Rank | Rule | Latency | Risk | Meas. | Load | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Band the claimed pool by row-age bound (probe - filed) and chase the carried band (>= 120 min) first; reap only after the cohort misses its landing sweep or a routing-out is confirmed, never on an age threshold; in a multi-fill drain expect the 60-120 min band populated (wave-43: 5/15), in a single-fill sweep expect it empty.** Deciding numbers: pooled waves 6-43 n=88 fresh 25 (28.4%) carried 63 (71.6%); 54.58-69.68 min gap 0/73 across waves 6-33; wave-43 median 176.73 min n=15 with middle 5/15 vs waves 6/7/8 middle 0/13, 0/15, 0/8; oldest bound resolved 276.57 min (wave-43) inside its 62 s batch; wave-48 blocked flat 15/15 across waves 43-48 while claimed swung 13-27. | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Read the probe mix as three pools plus an emptying-mechanism split:** claimed26 -> age-band chase (rule 1); todo20 -> claimable queue (`CLAIM_STATUS = ('todo','open')`, `burst/supervisor.py:38`); blocked15 -> HELP escape, study only, censored; zero-open-by-landing -> resolved cohort; zero-open-by-routing-out/lease (wave-48's 6) -> routed, ages unscanned, never read as resolved. | 4 | 5 | 5 | 5 | **4.70** |
| 3 | **Before any age math, confirm the probe instant and the emptying mechanism from the brief; where either is unstated (wave-48), quote pool counts and deltas only, never ages.** Deciding numbers: wave-48 probe instant unstated (E3); wave-47 window 00:01:17-26Z gives the <= 25.95 min filing bound; wave-48 emptied 6 with 0 landings (limit100-verified, E2). | 3 | 5 | 5 | 4 | **4.20** |
| 4 | **On doubled seats, read the seat's max row age, not the claim's age: the second row ages unclaimed behind the claim.** Deciding numbers: 14 doubled seats at wave-48; 13 of 14 overlap the blocked seat list; whether a doubled seat's second row is todo, claimed or blocked is unscanned (E2). | 3 | 5 | 4 | 4 | **3.95** |
| 5 (REJECTED) | **Quote per-row wave-48 claim ages, a claimed26 age distribution, or a wave-48 median, from filed ages alone.** Claim instants are NIC (`burst/supervisor.py:102-106`; `superleader/status.py:22-23` defines `claimed_at`, no clone row carries it), the probe instant is unstated, and the emptied seats landed no git. A point claim age would be invented - exam class 4. | 1 | 1 | 1 | 1 | **1.00** |
| 6 (REJECTED) | **Reap or re-route a claim/empty seat at a fixed age cap (e.g. 20 min from IDLE_S), or treat wave-48's routing-out empties as stalled claims.** IDLE_S ends an idle seat with no workable row (`burst/supervisor.py:32`), not a claimed row; claims resolved at bounds 39.11-276.57 min inside their batches, and wave-48's empties left by routing, not by age. A fixed cap is a new cap the brief did not ask for - exam class 11. | 1 | 3 | 5 | 4 | **3.10** |

Winner: rule 1 - wave-46's winner, updated with the wave-43 drain exception and the wave-48 emptying-without-landing case (rule 2's mechanism split). It is the only rule consistent with the pooled shape (carried 63/88, empty 54.58-69.68 gap, drain-populated middle, sweep-locked resolution, blocked flat at 15) and it removes nothing mid-flight. Rules 2-4 instrument it; rules 5-6 are rejected on this fleet's own numbers (rule 5 = invented age, rule 6 = unasked-for cap and mechanism misread).

**Measurable check for the winner (DONE WHEN for its follow-up row):** at the next probe with a stated instant and in-clone commits, (a) no resolved claim sits in the 54.58-69.68 min gap, (b) the 60-120 band is populated only if the batch drained multiple fills, and (c) every carried claim (bound >= 120 min) resolves inside its cohort's next landing sweep; no claim is reaped on an age threshold. Rescore before the next wave; do not re-word the prediction to fit.

**Falsifier.** The winner is refuted if, at the next probe with a stated instant and emptied seats, (a) any resolved claim age falls in 54.58-69.68 min, or (b) a single-fill sweep puts a persistent share in 60-120 min beyond the wave-43 drain pattern (5/15), or (c) a carried claim (bound >= 120 min) sits unresolved after its cohort's next landing sweep plus one sweep interval - then re-measure before carrying any wave-48 number forward.

## Limits / unscanned scope (stated honestly)

- **L1. Claim instants are NIC.** `burst/supervisor.py:102-106` drops the note event `at` (re-read this run); no board export (`.superleader/` gitignored, absent). Every age in this file is probe-minus-filed - an upper bound on claim age. The wave-48 claimed26's per-row claim ages and SEEN/READY instants are unscanned.
- **L2. Wave-48 per-row data is not in this clone, and the probe instant is unstated** (E3). The wave-48 distribution is priced from waves 6-43 invariance, not measured at wave-48; the wave-48 median, band split and fresh/carried rate are not claimed. The refill lag at wave-48 is likewise unscanned (only the <= 25.95 min bound in F6/Results).
- **L3. Emptying mechanism.** Wave-48's 6 emptied seats left by routing-out/lease-expiry with no git landing since BASE (limit100-verified, tier B, E2); BASE's identity/date are not in the brief and are unscanned here. Where the routed-out rows went is unscanned; they contribute no resolution ages.
- **L4. Pooled n=88, ten probes, one day (2026-12-14) for the measured cohorts.** Medians, shares and gaps describe these cohorts; they are not fleet rates. Wave-28's median is not quoted (title/note discrepancy in its study, per wave-46 precedent); pooled fresh/carried counts use its firm 0/16 fresh membership only.
- **L5. The probe mix does not close arithmetically.** claimed26 + todo20 + blocked15 = 61 rows against the seat roster with 14 doubles and 6 zero-open; tier-B list overlaps (git34 zero-open and blocked; 13/14 doubles-blocked overlap) are quoted as given, never re-derived. The roster and any triple-held seats are unscanned.
- **L6. Wave-12 middle-band binning carries a correction history** (wave-46 re-binned it to 2/10 in 60-120 min; wave-43's family table prints 4/10 corrected). This file quotes each wave's bands as its owner study corrected them and does not re-pool middle-band counts across the discrepancy; the pooled claim here is fresh/carried counts only (E9), which both corrections agree on.
- **L7. The blocked15 set is HELP originals, study only, not edited** (per the brief: cite, do not edit). Blocked rows are censored from the age distribution; their flat count of 15 across waves 43-48 is a tier-B count, not an age measurement.
- **L8. Doubles semantics.** The doubles list is tier B; whether a doubled seat's second row is todo, claimed or blocked is unscanned, which is why rule 4 reads the seat's max row age.
- **L9. Not duplicated.** Wave-48 siblings (git5/git7 claimed-to-land cycle time, git32 FIX->LANDED recovery, git34 HELP escape rate, git44 seat pace) own their facets and are cited gap-only. Prior-wave facets (wave-6 pace, refill claim latency, wave-45/46/47 claim-age and cycle-time studies, double-landing rework) are likewise cited, never re-measured. This file's gap is the claim-age distribution at the wave-48 probe and the mechanism-aware band rule.
- **L10. No code, no keys, no account ids were touched.** One new markdown file only.

## Sources (reference date 2026-12-15; tool sources within 60 d, method sources within 2 y)

| # | Source | Date | Identifier / location | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill6 cycle466, row `t_261215002723052c7a`) | 2026-12-15 | tier B | claimed26/todo20/blocked15; doubles git1,2,3,9,10,13,14,16,19,21,24,27,40,42; zero-open git5,7,28,32,34,44 emptied by routing-out/lease-expiry, no git landing since BASE (limit100-verified); blocked15/14 seats; scoped landed >=1901 |
| S2 | Row-id decode (first 12 digits after `t_`, YYMMDDHHMMSS UTC) | 2026-12-15 | tier D | This row filed 2026-12-15T00:27:23Z; 1,557 s (25.95 min) after the wave-47 window end |
| S3 | `studies/git11-claimed-to-land-cycle-time-wave47-1214.md` | 2026-12-15 | in tree | Wave-47 hub window 00:01:17-26Z n=5; probe claimed22/todo25/blocked15; scoped >=1897; 0/5 computable; 0 of 3,045 commits in-window |
| S4 | `studies/git28-seat-claim-age-distribution-wave46-1214.md` | 2026-12-14 | in tree | Waves 6/7/8/12/17/23/26/28/33 cohorts, medians/ranges; fresh <= 54.58, carried >= 69.68, gap 0/73; wave-46 probe mix; refill lags 4.00-10.13 min |
| S5 | `studies/git18-seat-claim-age-distribution-wave43-1214.md` | 2026-12-14 | in tree | Wave-43 n=15 median bound 176.73, range 56.48-276.57, fresh 1/15, middle band 5/15; 62 s batch; commit->hub [137, 231] s |
| S6 | `studies/git15-seat-claim-age-distribution-wave45-1214.md` | 2026-12-14 | in tree | Wave-45 probe claimed27/todo17/blocked15 >=1881; pooled waves 6/7/8/12/33 n=50 |
| S7 | `studies/git15-seat-claim-age-distribution-wave33-1214.md` | 2026-12-14 | in tree | Wave-33 n=4 median 39.11, fresh 3/4 - fresh-end comparator |
| S8 | `studies/git29-seat-wave6-pace-1214.md` | 2026-12-14 | in tree | Wave-6 n=13 batches 6/4/3; bound-not-point (three-clock) discipline |
| S9 | `studies/git1-double-landing-wave3-rework-1214.md` | 2026-12-14 | in tree | Filed->landed is not recovery speed; age-vs-stall discipline |
| S10 | `burst/supervisor.py:32-38` | 2026-12-15 | in tree (read this run) | IDLE_S = 20 min, NAP_S = 60 s, AGENT_S = 3600 s, CLAIM_STATUS |
| S11 | `burst/supervisor.py:102-106` | 2026-12-15 | in tree (read this run) | `notes_of` drops `at`: claim instants NIC |
| S12 | `superleader/fleet_waiting.py:78` | 2026-12-15 | in tree (read this run) | `waiting()` 30-minute READY-wait default |
| S13 | `superleader/status.py:22-23` | 2026-12-15 | in tree (read this run) | `_TIME_KEYS` includes `claimed_at`; defined, absent in clone |
| S14 | `tools/study_freshness_check.py` (`ls tools/` measured this run) | 2026-12-15 | in tree | Dated-source discipline; `test_study_door.py` absent, only this tool present |

In-threshold tally: 14 dated sources (S1-S3, S10-S14 at 2026-12-15; S4-S9 at 2026-12-14), all within 60 days (tool/data) and 2 years (method) at reference date 2026-12-15. Proven math flagged and excluded from the count: elapsed-time arithmetic against stated bounds (00:27:23Z - 00:01:26Z = 1,557 s = 25.95 min; probe shares 26/61, 20/61, 15/61; probe deltas +4/-5/0 and +3/-1/0; pooled sums 73 + 15 = 88, fresh 24 + 1 = 25, carried 49 + 14 = 63).

## Check lines

- Brief CHECK: `test -f studies/git28-seat-claim-age-distribution-wave48-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-seat-claim-age-distribution-wave48-1214.md) -ge 5 && python3 -m pytest -q` -> expected exit 0 (>= 5 dated tokens; full suite green).
- Freshness: `python3 tools/study_freshness_check.py studies/git28-seat-claim-age-distribution-wave48-1214.md --today 2026-12-15` -> expected exit 0, no STALE line (all 14 sources dated 2026-12-14/15).
- Full suite: `python3 -m pytest -q` -> see CHECK output on the board note for this row.
- Scope: `git status --porcelain` shows only `studies/git28-seat-claim-age-distribution-wave48-1214.md` added (the pre-existing harness `opencode.json` edit is restored, never staged or committed).

## FILES

studies/git28-seat-claim-age-distribution-wave48-1214.md (new, only changed file)

## READY line

READY burst/t_261215002723052c7a — branch above; sha and CHECK output on the board note for this row (t_261215002723052c7a).
