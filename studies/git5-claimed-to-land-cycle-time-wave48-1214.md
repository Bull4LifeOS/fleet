# SL-GOAL study: git5 claimed-to-land cycle time wave48 — wave-48 refill landed 4/6 in-clone, median filed->commit 32.23 min, claim->land still an upper bound (n=4 measured, 2 censored)

Slug: `git5-claimed-to-land-cycle-time-wave48-1214` · Seat: git5 · Row: `t_261215002720fc87e8` (SL-GOAL fill6 cycle466, filed 2026-12-15T00:27:20Z by row-id decode) · Cohort: wave-48 probe in this row's brief (tier B, 2026-12-15) — claimed26/todo20/blocked15, scoped landed >=1901, zero-open git5,7,28,32,34,44 emptied by routing-out/lease-expiry with no git landing since BASE (limit100-verified)

Study date: 2026-12-15.

FILES: studies/git5-claimed-to-land-cycle-time-wave48-1214.md (new, only changed file)

## STUDY note (FIRST-GO, five parts, written before the first body line)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run: `ls tools/` shows only `study_freshness_check.py`, so `test_study_door.py` does not exist in this clone (same absence recorded by `studies/git28-seat-claim-age-distribution-wave48-1214.md:11` and `studies/git44-seat-wave48-pace-1214.md:17`, both 2026-12-15). The note therefore ships in-file ahead of the body; no door pass is claimed.

- **ASKS:** One new file `studies/git5-claimed-to-land-cycle-time-wave48-1214.md` answering one question: on the wave-48 cohort (6 seats git5,7,28,32,34,44 emptied at the wave-48 probe per this row's brief, tier B, 2026-12-15), what is the claimed->land cycle-time distribution, and which filing fact predicts the slow rows — when claim instants are not readable in this clone (`burst/supervisor.py:102-106` drops note `at`) and the brief carries no hub LANDED window? Deliverable: question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations; no code, no other study touched.
- **BEST:** Extend, do not rebuild. The bound-not-point discipline (filed->commit is an upper bound on claim->commit, clocks never pooled) comes from this seat's `studies/git5-claimed-to-land-cycle-time-wave46-1214.md` (2026-12-14) and `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14); the wave-48 probe mix and NIC proof from `studies/git28-seat-claim-age-distribution-wave48-1214.md` (2026-12-15); the resolved predecessor batch for exactly these 6 seats from `studies/git44-seat-wave48-pace-1214.md` (2026-12-15). Gap owned here: the wave-48 siblings froze at HEAD `9f8ddf0` (2026-12-15T00:29:08Z) with 0 wave-48 commits in-clone and priced every wave-48 leg censored. This run re-scans at HEAD `0497e03` (2026-12-15T01:43:42Z) and finds 4 of the 6 refill rows landed, so filed->commit is now measurable (n=4) where the siblings reported n=0 — and git5's own row plus git7's second-cohort row are the 2 censored legs.
- **DATA:** Tier B (this row's brief, 2026-12-15): claimed26/todo20/blocked15; doubles git1,2,3,9,10,13,14,16,19,21,24,27,40,42; zero-open git5,7,28,32,34,44 emptied by routing-out/lease-expiry with no git landing since BASE (limit100-verified); blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (HELP originals, study only, cite do-not-edit); scoped landed >=1901; no hub window quoted, probe instant unstated. Tier M (`git log --all`, committer clock converted -05:00 -> UTC, measured 2026-12-15): 3,118 commits scanned; exactly 4 subjects match wave48/cycle466 (`58b0371` git28 00:58:47Z, `339b88a` git44 00:59:13Z, `69fdced` git34 01:00:10Z, `e118f3e` git32 01:13:58Z, all 2026-12-15); `git fsck --unreachable` empty; latest `--all` object 2026-12-15T01:50:37Z. Tier D (row-id decode, first 12 digits after `t_` = YYMMDDHHMMSS UTC): this row filed 2026-12-15T00:27:20Z; landed refill rows filed 00:27:23-00:27:28Z. Tier NIC: claim/SEEN/READY instants (`burst/supervisor.py:102-106` drops `at`, re-read 2026-12-15), so no claim->landed point is reported; filed->commit bounds it from above. git7's wave-48b row id is not in-tree (unscanned beyond the subject-grep absence above); its second-cohort distribution is git7's own file.
- **PLAN:** (1) confirm slug free and `test_study_door.py` absent; (2) separate the two cohorts the brief words together — probe-emptying cohort (0 landings since BASE, tier B) vs refill cohort (the 6 rows filed 2026-12-15T00:27:20-28Z for those seats); (3) re-scan `--all` for wave48/cycle466 commits at current HEAD; (4) measure filed->commit per landed refill row (stdlib `datetime`), bands fixed before results (board constants: fresh <60 min = `AGENT_S`, `burst/supervisor.py:34`); (5) price the predecessor batch (same 6 seats, wave-46 filings) as comparator, never pooled; (6) state censored legs as brackets; (7) ranked recipe with deciding numbers; (8) hand CHECK, freshness and full suite to the checker sub-agent; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; question, method (row sets + time fields, bands), results tables (n + medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope all present; >=5 dated citations (S1-S10, 2026-12-14/15); brief CHECK `test -f <file> && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' <file>) -ge 5 && python3 -m pytest -q` passes; `python3 tools/study_freshness_check.py <file> --today 2026-12-15` exits 0, no STALE; claim instants labelled NIC, no invented claim->landed point or wave-48 probe-emptying cycle time; `git status --porcelain` shows only this study file (pre-existing harness `opencode.json` edit restored, never staged); full suite green.

Stand-down: `studies/git5-claimed-to-land-cycle-time-wave48-1214.md` did not exist before this round (checked 2026-12-15; `studies/*claimed-to-land-cycle-time-wave48*` = 0 files). Prior fills in flight are cited gap-only, not duplicated: git28 (claim-age), git32 (FIX->LANDED recovery), git34 (HELP escape rate) and git44 (seat pace) own their wave-48 facets in sibling fill6-cycle466 studies landed 2026-12-15; git7 owns claimed-to-land wave-48b (second cohort). This file's gap is the post-freeze re-scan: what landed after the siblings' 00:29:08Z freeze, and what its filed->commit distribution is.

## Question

At the wave-48 probe (tier B, 2026-12-15) the board reads claimed26/todo20/blocked15 and six seats stand emptied — git5, git7, git28, git32, git34, git44 — emptied by routing-out/lease-expiry with **no git landing since BASE** (limit100-verified), scoped landed >=1901. **How long from claim to land did the wave-48 rows take — what is the distribution — and which filing fact predicts the slow ones, when claim instants are NIC and the brief quotes no hub LANDED window?**

Two cohorts must not be conflated. **(a) The probe-emptying cohort:** the claims those 6 seats held when they emptied. They left by routing-out/lease-expiry, landed no git (tier B), so they have no landing leg at all — pricing an emptied seat as a resolved claim manufactures a cycle time. **(b) The refill cohort:** the 6 replacement study rows filed for those seats at 2026-12-15T00:27:20-28Z (5 filed stamps in-tree; git7's unscanned). Their landings are ordinary git commits, measurable in-clone once they exist. This study owns (b) for the wave-48 cohort and states (a) as censored-by-mechanism, never pooled.

Filed->commit is an upper bound on claim->commit and filed->landed an upper bound on claim->landed: hub claim instants are NIC (`burst/supervisor.py:102-106`), and the filing-to-claim lag is part of the bound. Every median below is a filed->commit median, labelled as such.

## Method

Row sets and time fields (all UTC):

- **Wave-48 probe pool (tier B, quoted never recomputed):** claimed26/todo20/blocked15 (=61 rows; 42.6%/32.8%/24.6%), doubles 14 seats, zero-open 6 seats, blocked15 rows/14 seats, scoped landed >=1901. Probe instant unstated in the brief; no hub window quoted. Wave-47 comparator (tier B via `studies/git11-claimed-to-land-cycle-time-wave47-1214.md`, 2026-12-15): claimed22/todo25/blocked15, >=1897, hub window 2026-12-15T00:01:17-26Z, 0/5 per-row cycles computable. Floors deltas wave-47 -> wave-48: scoped +4 (>=1897 -> >=1901) — a floor delta, never an exact land count.
- **Probe-emptying cohort (tier B):** 6 seats emptied with 0 git landings since BASE. No row ids, filing stamps or resolution instants in-clone: cycle time **unmeasurable by construction**, reported as such.
- **Refill cohort (primary, tier M+D, measured this run):** one row per emptied seat, filed 2026-12-15T00:27:20-28Z. Landed in-clone at scan time: git28 `t_261215002723052c7a`/`58b0371` 00:58:47Z, git44 `t_2612150027280b9d1c`/`339b88a` 00:59:13Z, git34 `t_2612150027278d565b`/`69fdced` 01:00:10Z, git32 `t_261215002725fdb247`/`e118f3e` 01:13:58Z. Censored: git5 (this row, `t_261215002720fc87e8`, no commit at scan) and git7 (wave-48b row, no wave48-subject commit at scan; row id unscanned). n measured = 4, n censored = 2, denominator 6 refill seats.
- **Predecessor batch (comparator, tier M+D):** the same 6 seats' wave-46 landings, filed 2026-12-14T23:36:52-23:37:05Z, committed 2026-12-15T00:13:39-48Z (`474225f` git5, `fa459ea` git7, `83635f8` git28, `c624a33` git32, `15098ca` git44, `6a29207` git34) — measured in `studies/git44-seat-wave48-pace-1214.md:44-53` (2026-12-15) and recomputed here. Quoted as comparator, never pooled with wave-48.
- **Time fields:** filed = tier-D row-id decode; commit = tier-M committer clock (`%cI` converted -05:00 -> UTC); claimed = NIC (`burst/supervisor.py:102-106` keeps `by`/`note`, drops `at`; re-read 2026-12-15); LANDED hub instant = NIC in-clone (no board export; `.superleader/` gitignored).

Bands (fixed before results, keyed to board constants, no new cap): **fresh** filed->commit <60 min (one agent turn, `AGENT_S = 3600` s, `burst/supervisor.py:34`); commit **batch** = maximal run with internal gaps <120 s (wave-46/47 convention); **slow within cohort** = separated from the cohort cluster by the largest empty interval in sorted filed->commit values (no fixed threshold invented).

## Results

### Wave-48 refill cohort: filed->commit per landed row (tier M+D, n=4 of 6)

| Seat | Row id | Filed (Z, 2026-12-15) | Commit (Z, 2026-12-15) | Filed->commit | Band |
|---|---|---|---|---:|---|
| git28 | `t_261215002723052c7a` | 00:27:23 | `58b0371` 00:58:47 | 1884 s (31.40 min) | fresh |
| git44 | `t_2612150027280b9d1c` | 00:27:28 | `339b88a` 00:59:13 | 1905 s (31.75 min) | fresh |
| git34 | `t_2612150027278d565b` | 00:27:27 | `69fdced` 01:00:10 | 1963 s (32.72 min) | fresh |
| git32 | `t_261215002725fdb247` | 00:27:25 | `e118f3e` 01:13:58 | 2793 s (46.55 min) | fresh, slow-in-cohort |
| git5 | `t_261215002720fc87e8` (this row) | 00:27:20 | — censored | >4582 s at HEAD freeze | censored |
| git7 | wave-48b row (unscanned id) | — | — censored | unscanned | censored |

Distribution (landed n=4): **median 1934 s = 32.23 min**, mean 2136.25 s (35.60 min), range 1884-2793 s (31.40-46.55 min), spread 909 s. Sorted gaps: 21 s, 58 s, **830 s** — three rows cluster inside 79 s (31.40-32.72 min) and git32 sits alone after an 830 s (13.83 min) empty interval. Landed rate at scan: **4/6 (66.7%)**; censored 2/6 (33.3%). All 4 landed rows are fresh-band (<60 min): 4/4.

Commit shape: span 911 s (00:58:47-01:13:58Z), internal commit gaps 26 s, 57 s, 828 s — a 3-row tight cluster (83 s span) plus git32 828 s later, i.e. **not** one <120 s-gap batch. The filed->commit empty gap (830 s) and the commit gap (828 s) match because the 4 filings sit inside 5 s (00:27:23-28Z): in this cohort the slow row is slow at commit time, not at filing time — filing stamps predict nothing here (filed order git28, git32, git34, git44 vs landing order git28, git44, git34, git32).

Censor brackets for this row (git5): filed 2026-12-15T00:27:20Z; branch HEAD `0497e03` committed 01:43:42Z -> **>4582 s (76.37 min)**; latest `--all` object 01:50:37Z -> **>4997 s (83.28 min)**. At the HEAD bracket this row already exceeds the landed cohort max (2793 s) by 1789 s and the cohort median by 2648 s — stated as a bracket on an in-progress row, never as a finished cycle time or a slow call on a turn still running.

### Claimed->land proper: still a bound, not a point

| Measure | n | Median | Range | Status |
|---|---:|---|---|---|
| Filed->commit (upper bound on claim->commit) | 4 | 32.23 min | 31.40-46.55 min | Measurable (tier M+D) |
| Claim->commit | 0 | — | — | NIC: claim instants dropped (`burst/supervisor.py:102-106`) |
| Claim->LANDED | 0 | — | — | NIC: no per-row hub LANDED instants in-clone; brief quotes no window |
| Probe-emptying cohort cycle time | 0 of 6 seats | — | — | No landing since BASE (tier B, limit100-verified): no leg exists |
| Landed rate, refill cohort at scan | 4/6 | 66.7% | — | 2 censored (git5 this row, git7 wave-48b) |

### Predecessor batch comparator (wave-46 filings, same 6 seats; never pooled)

| Seat | Commit (Z, 2026-12-15) | Filed (Z, 2026-12-14) | Filed->commit |
|---|---|---|---:|
| git5 | `474225f` 00:13:39 | 23:36:52 | 2207 s (36.78 min) |
| git7 | `fa459ea` 00:13:40 | 23:36:54 | 2206 s (36.77 min) |
| git28 | `83635f8` 00:13:42 | 23:36:57 | 2205 s (36.75 min) |
| git32 | `c624a33` 00:13:44 | 23:37:00 | 2204 s (36.73 min) |
| git44 | `15098ca` 00:13:47 | 23:37:05 | 2202 s (36.70 min) |
| git34 | `6a29207` 00:13:48 | 23:37:03 | 2205 s (36.75 min) |

n=6, **median 2205 s = 36.75 min**, range 2202-2207 s (spread 5 s), batch span 9 s, all fresh-band 6/6. Wave-48 refill median (32.23 min) sits 4.52 min below the predecessor median, but the shapes differ decisively: predecessor = one 9 s batch with a 5 s filed->commit spread; wave-48 landed = 911 s commit span with a 909 s spread and one row (git32) outside the cluster. Seat rank flips between the two: git32 was 2nd-fastest in the predecessor batch (36.73 min, inside the 5 s spread) and is the wave-48 slow outlier (46.55 min); git44 was fastest in the predecessor (36.70 min) and 2nd in wave-48 (31.75 min). No seat trait survives both cohorts.

Wave-46 precedent at its own freeze (this seat, `studies/git5-claimed-to-land-cycle-time-wave46-1214.md`, 2026-12-14): n=0 measurable because its landing commits had not yet reached the clone — the same censoring the wave-48 siblings reported at 00:29:08Z on 2026-12-15. Both censored cohorts resolved the same way: commits arriving after the freeze. A freeze-time "n=0" is a scan-time fact, not a cycle-time fact.

## Findings

**F1. Wave-48 claimed->land is measurable only as a bound, and only on the refill cohort.** Claim instants are NIC (`burst/supervisor.py:102-106`, re-read 2026-12-15) and no per-row hub LANDED instants exist in-clone, so claim->commit and claim->LANDED stay n=0. Filed->commit (upper bound) is measurable on 4/6 refill rows at scan time: median 32.23 min, range 31.40-46.55 min.

**F2. The probe-emptying cohort has no cycle time to measure.** The 6 seats emptied by routing-out/lease-expiry with no git landing since BASE (tier B, limit100-verified). Quoting a claimed->land time for those emptied claims would invent a landing that the brief says did not happen.

**F3. Filing time predicted nothing in the measurable wave-48 cohort.** The 4 landed filings sit inside 5 s; landing order differs from filing order; the slow row (git32, 46.55 min) filed second-earliest. The 830 s empty gap before git32 is a commit-side gap (828 s), not a filing-age effect. Bands on filing age (wave-35 law, `studies/git5-claimed-to-land-cycle-time-wave35-1214.md`, 2026-12-14: 39.9/125.4/485.6 min) do not fire inside a 5 s filing cluster.

**F4. The batch form changed between predecessor and wave-48.** Predecessor: 6 commits in 9 s, filed->commit spread 5 s — one landing pass. Wave-48 landed: 3 commits in 83 s plus git32 828 s later — a cluster plus a straggler. Same seats, same study shape, different landing form; pooling them (n=10, median ~36.7 min) would hide exactly the difference a lead needs.

**F5. Seat identity predicts nothing across the two cohorts.** Git32: 36.73 min (predecessor, 2nd of 6 inside a 5 s spread) -> 46.55 min (wave-48, slow outlier by 13.83 min). Git44: 36.70 min (fastest) -> 31.75 min (2nd). A per-seat speed table built on either cohort alone is refuted by the other.

**F6. Censoring is scan-time, and this row is the current censor.** Siblings froze wave-48 at n=0 (2026-12-15T00:29:08Z HEAD); by 01:43:42Z the same cohort reads 4/6 landed. This row (git5) is now the longest censored leg (>4582 s at HEAD freeze, >4997 s at latest `--all` object) — a bracket on a running turn, resolved only when its own commit exists, exactly as wave-46's censoring resolved (`474225f`, 2026-12-15T00:13:39Z).

## Ranked recipe: judging a wave-48 claimed->land cycle time (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Quote filed->commit as the bound, on the refill cohort only, with the censored count beside it; call a row slow-in-cohort only past the cohort's own empty gap, never by seat or filing stamp.** Report: n=4 landed of 6, median 32.23 min, cluster 31.40-32.72 min (79 s spread), straggler git32 at 46.55 min after an 830 s gap; censored 2/6 quoted as brackets. | Landed 4/6 (66.7%) at 2026-12-15T01:43:42Z freeze; median 1934 s, range 1884-2793 s; sorted gaps 21/58/830 s; filings inside 5 s; claim instants NIC (`burst/supervisor.py:102-106`) |
| 2 | **Re-scan before quoting any wave's cycle time; a freeze-time n=0 expires when commits arrive.** | Wave-46: n=0 at its freeze (2026-12-14), resolved to n=6 median 36.75 min by 2026-12-15T00:13:39-48Z. Wave-48: n=0 at siblings' 00:29:08Z freeze (2026-12-15), n=4 by 01:43:42Z |
| 3 | **Keep probe-emptying and refill cohorts in separate tables, always.** Emptied-by-routing seats contribute censoring mechanism, refill rows contribute cycle times; pooling manufactures landings. | Probe-emptying: 0 landings since BASE, 6 seats (tier B). Refill: 4 landed, median 32.23 min, span 911 s |
| 4 | **Export per-row claimed_at and LANDED instants so the next wave measures claim->land directly.** Debt: `notes_of` drops `at` (`burst/supervisor.py:102-106`); `_TIME_KEYS` defines `claimed_at` (`superleader/status.py:22-23`) but no clone row carries it. | Claim->commit and claim->LANDED n=0 in every wave-46/47/48 study while filed->commit measures cleanly |
| 5 (REJECTED) | **Judge slow by seat (git32 is a slow seat / git44 a fast seat).** | Git32: 36.73 min predecessor (inside 5 s spread) -> 46.55 min wave-48 outlier. Git44: 36.70 -> 31.75 min. Rank flips across cohorts |
| 6 (REJECTED) | **Quote a wave-48 claim->LANDED median, or a cycle time for the routing-out empties, as a point.** Claim instants NIC, no hub window in brief, empties landed no git. A point here is invented — exam class 4. | Claim->LANDED n=0; probe-emptying landings 0/6 since BASE (tier B) |
| 7 (REJECTED) | **Impose a fixed age cap (e.g. reap at 60 min) from the fresh band.** `AGENT_S` bounds one turn, not a cohort's landing pass; git32 landed fresh-band at 46.55 min and this row's turn is still the measurement subject at >76.37 min. A new cap is unasked-for — exam class 11. | All 4 landed <60 min (`AGENT_S`, `burst/supervisor.py:34`); slow-in-cohort is defined by the 830 s empty gap, not a threshold |

Winner: rule 1, instrumented by rules 2-4. It is the only rule consistent with all three facts: the bound is measurable (n=4, median 32.23 min), the proper claim clock is absent (NIC), and the emptied cohort never landed. Its slow call uses the cohort's own 830 s empty gap — a measured separator, not an invented cap.

**Measurable check / falsifier.** When git5's and git7's wave-48 commits exist, filed->commit must land where rule 1 prices it: inside the 31.40-46.55 min fresh band, or past git32 with a new empty gap above 46.55 min. Refuted if either resolves inside the 32.72-46.55 min gap (then the cluster/straggler split was sampling noise at n=4, n=6 re-measure before reuse) or if a per-row claimed_at export shows claim->commit ordering different from filed->commit ordering (then the bound, not the clock, was driving results).

## Limits / unscanned scope (stated honestly)

- **L1. Claim and LANDED instants are NIC.** `burst/supervisor.py:102-106` drops note `at` (re-read 2026-12-15); no board export in-clone (`.superleader/` gitignored, absent). Filed->commit includes filing-to-claim wait, work and push delay; true claim->land is shorter by the unknown claim lag. No claim->landed point, median or rate is reported.
- **L2. Small n, one wave, one day.** Wave-48 landed n=4 (rate 4/6 = 66.7% at scan). The median (32.23 min), the 830 s gap structure and the cluster/straggler split describe these 4 rows on 2026-12-15; they are not fleet rates. The falsifier above governs reuse at n=6.
- **L3. Two cohorts, one brief paragraph.** Probe-emptying (0 landings since BASE, tier B) vs refill (4 landed) are separated throughout; BASE's identity/date and the emptied claims' row ids are unscanned (not in brief, not in-tree). The wave-48 probe instant is unstated, so no probe-relative age is computed.
- **L4. Git7's wave-48b row is counted, not analysed.** Its commit absence at scan (0 wave48-subject commits for git7 in 3,118 objects) sets the denominator; its filing stamp, row id and second-cohort distribution are git7's own file (`studies/git7-claimed-to-land-cycle-time-wave48b-1214.md`, in flight) and are unscanned here.
- **L5. Commit time may be push time.** Predecessor commits cluster in 9 s and wave-48's first three in 83 s (`git log --all`, 2026-12-15); filed->commit therefore includes any push-batch delay. The lander implementation behind the batches is unscanned.
- **L6. This row's leg is censored by construction.** >4582 s at branch HEAD freeze (2026-12-15T01:43:42Z), >4997 s at latest `--all` object (01:50:37Z), from filing 00:27:20Z. It resolves only when this study's own commit lands; no finished cycle time for git5 wave-48 is claimed.
- **L7. Not duplicated.** Wave-48 siblings own their facets (git28 claim-age, git32 FIX->LANDED, git34 HELP escape, git44 seat pace — all landed 2026-12-15, cited where their tier-B/tier-M facts bind here); git7 owns wave-48b. Prior-wave cycle-time studies (wave-6, wave-35, wave-46, wave-47) are cited as precedent/comparators, never re-measured or pooled.
- **L8. No code, keys or account ids touched.** One new markdown file only; pre-existing harness `opencode.json` edit restored uncommitted.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill6 cycle466, row `t_261215002720fc87e8`): 6 seats emptied git5,7,28,32,34,44 by routing-out/lease-expiry, no git landing since BASE (limit100-verified); probe claimed26/todo20/blocked15; doubles git1,2,3,9,10,13,14,16,19,21,24,27,40,42; blocked15/14 seats (cite, do not edit); scoped landed >=1901 | 2026-12-15 | Cohort definition, probe, scoped floor (tier B) |
| S2 | `git log --all` measured this run at HEAD `0497e03` (committer 2026-12-15T01:43:42Z): 3,118 commits, exactly 4 wave48/cycle466 subjects (`58b0371` 00:58:47Z, `339b88a` 00:59:13Z, `69fdced` 01:00:10Z, `e118f3e` 01:13:58Z), latest `--all` object 01:50:37Z; no git5/git7 wave48 commit; `git fsck --unreachable` empty | 2026-12-15 | Landed set, commit instants, censor brackets, absence proof |
| S3 | Row-id decodes (tier D, first 12 digits = YYMMDDHHMMSS UTC) computed this run: this row filed 2026-12-15T00:27:20Z; refill rows filed 00:27:23-00:27:28Z; predecessor rows filed 2026-12-14T23:36:52-23:37:05Z | 2026-12-15 | Filing stamps, filed->commit legs |
| S4 | `studies/git44-seat-wave48-pace-1214.md` (row `t_2612150027280b9d1c`, commit `339b88a`): predecessor batch table (6 seats, 00:13:39-48Z, median 36.75 min, spread 5 s), wave-48 siblings froze censored at HEAD `9f8ddf0` 00:29:08Z | 2026-12-15 | Predecessor comparator, sibling freeze state |
| S5 | `studies/git28-seat-claim-age-distribution-wave48-1214.md` (row `t_261215002723052c7a`, commit `58b0371`): wave-48 probe mix, probe progression waves 43-48, claim instants NIC | 2026-12-15 | Probe comparator, NIC discipline |
| S6 | `studies/git11-claimed-to-land-cycle-time-wave47-1214.md`: wave-47 hub window 2026-12-15T00:01:17-26Z (n=5), probe claimed22/todo25/blocked15, scoped >=1897, 0/5 per-row cycles computable | 2026-12-15 | Prior-wave probe/scoped comparator, NIC precedent |
| S7 | `studies/git5-claimed-to-land-cycle-time-wave46-1214.md` (this seat, row `t_261214233652c69be6`, commit `474225f`): wave-46 cohort n=0 measurable at its freeze, filed->commit upper-bound convention, filing-age bands | 2026-12-14 | Direct predecessor, censoring-resolution precedent |
| S8 | `studies/git5-claimed-to-land-cycle-time-wave35-1214.md`: filing-age band stand-ins 39.9/125.4/485.6 min, empty gaps 85.5/360.2 min | 2026-12-14 | Filing-age law quoted in F3 (does not fire in a 5 s cluster) |
| S9 | `burst/supervisor.py:32-38,102-106` (read this run) and `superleader/status.py:22-23`: `AGENT_S = 3600` s fresh band; `notes_of` drops `at`; `claimed_at` defined, absent in-clone | 2026-12-15 | Band constant, why claim clocks are NIC |
| S10 | `tools/study_freshness_check.py` (`ls tools/` measured this run: only this tool present, `test_study_door.py` absent) | 2026-12-15 | Dated-source discipline, door-test absence |

In-threshold tally: 10 dated sources, 2026-12-14/15 (0-1 days old at reference date 2026-12-15, inside the 60-day tool class; method sources inside 2 years). Proven math, flagged and not counted as dated sources: medians/means/ranges of stated n; 4/6 = 66.7%; probe shares 26/61, 20/61, 15/61; gaps 830 s and 828 s; span 911 s.

## CHECK

- Brief CHECK: `test -f studies/git5-claimed-to-land-cycle-time-wave48-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-claimed-to-land-cycle-time-wave48-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git5-claimed-to-land-cycle-time-wave48-1214.md --today 2026-12-15` (expect exit 0, no STALE line).
- Scope: `git status --porcelain` shows only `studies/git5-claimed-to-land-cycle-time-wave48-1214.md` added (pre-existing harness `opencode.json` edit restored, never staged).

## FILES

studies/git5-claimed-to-land-cycle-time-wave48-1214.md (new, this file only)
