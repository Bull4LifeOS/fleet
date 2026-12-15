# SL-GOAL study: git18 seat claim-age distribution at the wave-49 probe, second cohort (fill13-cycle467)

Slug: `git18-seat-claim-age-distribution-wave49b-1214` · Seat: git18 · This row: `t_2612150037290b1199` (SL-GOAL fill13 cycle467; row-id decode filed 2026-12-15T00:37:29Z, tier D) · Probe: hub landing window 2026-12-15T00:31:16-43Z (tier B, proofs PASS), claimed15/todo24/blocked15; zero-open git1,8,11,12,13,14,15,16,17,18,19,20,31

Study date: 2026-12-15

FILES: studies/git18-seat-claim-age-distribution-wave49b-1214.md (new, only changed file)

## STUDY note (FIRST-GO, five parts, written before the first body line)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run: `ls tools/` shows only `study_freshness_check.py`, so the door test does not exist in this clone (same absence recorded by `studies/git18-seat-claim-age-distribution-wave43-1214.md:11`, `studies/git15-seat-claim-age-distribution-wave45-1214.md:11`). The note ships in-file ahead of the body, this seat's established pattern; no door pass is claimed.

- **ASKS:** One new file `studies/git18-seat-claim-age-distribution-wave49b-1214.md` answering the fill13 cycle467 git18 allocation, second cohort: seat claim age distribution at the wave-49 probe. At the probe (hub 2026-12-15T00:31:16-43Z, claimed15/todo24/blocked15), how old were the claims the 13 emptied seats held, what shape does the distribution have (bands, medians, fresh/carried, filing clusters, on which time basis), and what should a lead do per age band - when per-row claim instants are not readable in this clone? Done-when: question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >= 5 dated citations, only this file changed, brief CHECK and full suite green.
- **BEST:** Extend, do not rebuild. The bound-not-point discipline, the five bands keyed to board constants (`IDLE_S` / 30-min READY-wait / `AGENT_S`), the tier vocabulary and the seat-matched-cohort pricing come from `studies/git18-seat-claim-age-distribution-wave43-1214.md` (2026-12-14, this seat, n=15 priced), `studies/git15-seat-claim-age-distribution-wave45-1214.md` (2026-12-14, pooled n=50) and `studies/git28-seat-claim-age-distribution-wave46-1214.md` (2026-12-14, gap law fresh <= 54.58 / carried >= 69.68 min at-probe). Gap only this second-cohort file fills: (1) the wave-49 cohort is priced here from seat-matched commits reachable at HEAD `9f8ddf0` (n=13, commits 2026-12-15T00:28:39-29:08Z, tier M) - git15's first-cohort wave-49 file is in flight in a parallel seat and absent from this clone, cited gap-only, not duplicated; (2) the inherited gap law is retested at wave-49 on both time bases (filed->commit and age-at-probe) instead of being carried across bases; (3) the pooled band shares are updated with the wave-43 and wave-49 priced cohorts (n=50 -> 78); (4) the zero-open seats are read against the blocked and doubles lists at this probe (overlap rates), which no prior seat-claim-age file tabulates.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `9f8ddf0` (committer 2026-12-14T19:29:08-05:00 = 2026-12-15T00:29:08Z) with stdlib `datetime`/`statistics` over `git log` (tier M): 13 commits 2026-12-15T00:28:39-29:08Z (29 s span), seats exactly the brief's zero-open list; row-id filed decodes (tier D, first 12 digits YYMMDDHHMMSS UTC). Tier B (this row's brief, 2026-12-15): hub window 00:31:16-43Z, claimed15/todo24/blocked15, doubles git2,3,9,10,21,24,27,34,40,42, zero-open the 13 seats, blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42, scoped landed >=1914 (13 new since 2026-12-15T00:27:29Z). Claim instants are NIC: `burst/supervisor.py:102-106` `notes_of` drops event `at` (re-read this run), so every age is probe-minus-filed or filed->commit - a bound on claim age, never a point. Medians, bands, spans and brackets recomputed this run (tier M).
- **PLAN:** (1) confirm the slug is free and `test_study_door.py` is absent; (2) brief CHECK red on the absent file; (3) freeze the wave-49 cohort from the brief's seat list and match it to commits at HEAD (13 seats, one commit each, 29 s span); (4) compute per-row filed->commit and age-at-probe bounds at both hub-window ends; band on the board's constants; group by filed cluster (gap > 5 min); split fresh (cycle464 fill, filed 2026-12-15) vs carried (filed 2026-12-14); (5) retest the wave-46 gap law on each basis and re-pool the measured cohorts including wave-43; (6) tabulate probe-mix overlaps (zero-open vs blocked vs doubles) and refill lags; (7) rank the lead's per-band rules with deciding numbers; (8) state limits/unscanned scope; (9) checker sub-agent runs the brief CHECK, freshness and the full suite; (10) restore the harness `opencode.json` edit and commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK `test -f studies/git18-seat-claim-age-distribution-wave49b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-seat-claim-age-distribution-wave49b-1214.md) -ge 5 && python3 -m pytest -q` passes; `python3 tools/study_freshness_check.py studies/git18-seat-claim-age-distribution-wave49b-1214.md --today 2026-12-15` exits 0 with no STALE line; question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope all present; claim instants labelled NIC, no invented point claim age; `git status --porcelain` shows only this studies file added (pre-existing harness `opencode.json` edit restored, never staged); full suite green with its pass count pasted.

## Question

At the wave-49 probe (hub 2026-12-15T00:31:16-43Z, tier B) the board reads claimed15 / todo24 / blocked15, and 13 seats read zero-open because their rows landed git in that window (proofs PASS). **How old were the claims those seats held, what shape does the claim-age distribution have at this probe (bands, medians, fresh vs carried, filing clusters - and on which time basis), and what should a lead do per age band - when per-row claim instants are not readable in this clone?** This is the second-cohort read of the wave-49 event (git15 wave-49 is the first-cohort read, in flight in a parallel seat): sub-questions (a) what is measurable given claim instants are NIC; (b) at what ages did the emptying cohort's claims resolve, on both the filed->commit and age-at-probe bases; (c) does the inherited shape hold at wave 49 (pooled near-empty middle; the wave-46 gap law fresh <= 54.58 / carried >= 69.68 min) - stated on which basis; (d) what does zero-open mean at this probe once the blocked and doubles overlaps are counted; (e) what is explicitly not measurable and must not be invented.

## Method

Row sets and time fields (all UTC; tiers: M = measured in git this run, D = row-id decode, B = brief/hub relayed, NIC = not in clone):

- **Freeze (tier M):** HEAD `9f8ddf0` (committer 2026-12-14T19:29:08-05:00 = 2026-12-15T00:29:08Z). All git times are recomputed from git-clock committer times converted to UTC; commit times are never relabelled as hub times.
- **Wave-49 emptying cohort (primary, n=13):** exactly the 13 seats the brief names as landing at hub 00:31:16-43Z and reading zero-open - git1, git8, git11, git12, git13, git14, git15, git16, git17, git18, git19, git20, git31. Their landing commits are reachable at this freeze (tier M): one commit per seat, 2026-12-15T00:28:39-29:08Z (29 s span), seats matching the brief list exactly (verified this run). This is the only cohort whose claims were still held at the probe instant and whose resolution is dated in this clone. One member (git1, `1c0e005`) carries an SL-C CHECK subject, not an SL-GOAL study subject; it is in the cohort because the brief's seat list includes git1, and its exclusion effect is quoted in Limits.
- **Wave-49 probe pool (tier B, unscanned per-row):** the claimed15 at the probe. Per-row claim instants are NIC, so per-row ages of the claimed15 are **unscanned** - reported as not measurable, never as points or medians. Blocked15 rows / 14 seats are censored from the distribution (HELP originals, study only, cited not edited).
- **Prior-wave comparators (cited, tier M/D/B as tabulated in their studies, 2026-12-14 to 2026-12-15):** waves 6 (n=13), 7 (n=15), 8 (n=8), 12 (n=10, banding as corrected by the wave-46 family read), 17 (n=2), 23 (n=3), 26 (n=2, probe bracket), 28 (n=16, all-carried, median not reused - title/note discrepancy recorded by wave-46), 33 (n=4) pooled at n=50 by wave-45; wave-43 (n=15, priced by this seat); wave-47 probe mix (hub 2026-12-15T00:01:17-26Z, claimed22/todo25/blocked15, `studies/git11-claimed-to-land-cycle-time-wave47-1214.md`) as the interval anchor. Same method, same board constants.
- **Time fields (two bases, never pooled across):** probe instant = hub window end 00:31:43Z (family convention); ages also computed at window start 00:31:16Z. **Basis A (age-at-probe):** probe instant minus row filed instant (tier D decode) - an upper bound on claim age, since a claim follows its row's filing. **Basis B (filed->commit):** commit instant (tier M) minus filed instant - the resolution leg, also a bound on claim age. Hub LANDED instants are tier B and lag commits by [128, 184] s here (measured below), so age math is done on commits and the probe instant, not hub readings.
- **Bands** (keyed to the board's own constants, no new cap): Band 0: age <= 20 min (`IDLE_S` = 20*60, `burst/supervisor.py:32`); Band 1: 20-60 min (between `IDLE_S` and the 30-minute READY-wait default, `superleader/fleet_waiting.py:78` `waiting(..., min_minutes=30)`); Band 2: 60-120 min (one agent turn, `AGENT_S` = 60*60, `burst/supervisor.py:34`); Band 3: 120-180 min; Band 4: > 180 min. Cohort labels: **fresh** = filed in the fill immediately preceding the resolving batch (cycle464, filed 2026-12-15T00:07:33-08:22Z); **carried** = filed in an earlier fill (2026-12-14). Missed-sweep counts are **not** computed: READY instants are NIC.

## Results

### Per-row legs (measured 2026-12-15, UTC; Basis A at probe window end 00:31:43Z)

| Seat / row | Filed (D) | Commit (M) | Filed->commit B (min) | Age-at-probe A (min) | Band (A) | Filed cluster |
|---|---|---|---:|---:|---|---|
| git20 `t_2612142253582cc638` | 2026-12-14 22:53:58 | `a765c03` 00:29:02 | 95.07 | 97.75 | B2 60-120 | 22:53:56-58Z (cycle458) |
| git18 `t_2612142253567dea26` | 2026-12-14 22:53:56 | `fd426d9` 00:28:52 | 94.93 | **97.78** | B2 60-120 | 22:53:56-58Z (cycle458) |
| git12 `t_26121423270418cd67` | 2026-12-14 23:27:04 | `9dbed18` 00:29:00 | 61.93 | 64.65 | B2 60-120 | 23:27:04-11Z (cycle461) |
| git13 `t_2612142327065fc6da` | 2026-12-14 23:27:06 | `25462c9` 00:28:47 | 61.68 | 64.62 | B2 60-120 | 23:27:04-11Z (cycle461) |
| git14 `t_2612142327087f052b` | 2026-12-14 23:27:08 | `077e89b` 00:28:55 | 61.78 | 64.58 | B2 60-120 | 23:27:04-11Z (cycle461) |
| git15 `t_2612142327095ec8a2` | 2026-12-14 23:27:09 | `c860111` 00:28:42 | 61.55 | 64.57 | B2 60-120 | 23:27:04-11Z (cycle461) |
| git16 `t_261214232711e51207` | 2026-12-14 23:27:11 | `0602af3` 00:28:54 | 61.72 | **64.53** | B2 60-120 | 23:27:04-11Z (cycle461) |
| git17 `t_261214233655ec6815` | 2026-12-14 23:36:55 | `539a19d` 00:28:50 | 51.92 | 54.80 | B1 20-60 | 23:36:55Z (cycle462) |
| git8 `t_2612150007331cb6c9` | 2026-12-15 00:07:33 | `0238d4d` 00:28:44 | 21.18 | 24.17 | B1 20-60 | 00:07:33-08:22Z (cycle464) |
| git11 `t_2612150007351f4250` | 2026-12-15 00:07:35 | `9f8ddf0` 00:29:08 | 21.55 | 24.13 | B1 20-60 | 00:07:33-08:22Z (cycle464) |
| git19 `t_261215000737ad46b6` | 2026-12-15 00:07:37 | `03b1ba0` 00:28:57 | 21.33 | 24.10 | B1 20-60 | 00:07:33-08:22Z (cycle464) |
| git31 `t_261215000738f1d130` | 2026-12-15 00:07:38 | `49b5c05` 00:28:39 | 21.02 | 24.08 | B1 20-60 | 00:07:33-08:22Z (cycle464) |
| git1 `t_261215000822106624` | 2026-12-15 00:08:22 | `1c0e005` 00:28:40 | 20.30 | 23.35 | B1 20-60 | 00:07:33-08:22Z (cycle464) |

**Cohort (n=13): Basis A median 64.53 min (git16), mean 53.32 min, range 23.35-97.78 min. Basis B median 61.55 min (git15), mean 50.46 min, range 20.30-95.07 min. Bands identical on both bases and at both probe ends: <=20 min 0/13; 20-60 min 6/13; 60-120 min 7/13; 120-180 min 0/13; >180 min 0/13.** Fresh (cycle464) 5/13: Basis A median 24.10 min, range 23.35-24.17; Basis B median 21.18, range 20.30-21.55. Carried 8/13: Basis A median 64.60 min, range 54.80-97.78; Basis B median 61.75, range 51.92-95.07. Commit span 29 s (00:28:39-29:08Z); hub window 00:31:16-43Z (tier B) gives a commit->hub bracket of [128, 184] s (window start minus last commit = 128 s; window end minus first commit = 184 s), inside the family union [124, 212] s (wave-46, six waves to 2026-12-14). Bands at probe window start (median A 64.08 min) are identical - the 27 s window moves no row across a band edge.

### Filing clusters: the distribution is filed-cohort-shaped

| Filed cluster (gap > 5 min splits) | Seats (n) | Filed span | Age-at-probe A (min) | Spread |
|---|---|---|---|---:|
| 2026-12-14 22:53:56-58Z (cycle458) | git18, git20 (2) | 2 s | 97.75-97.78 | 0.03 |
| 2026-12-14 23:27:04-11Z (cycle461) | git12, git13, git14, git15, git16 (5) | 7 s | 64.53-64.65 | 0.12 |
| 2026-12-14 23:36:55Z (cycle462) | git17 (1) | 0 s | 54.80 | - |
| 2026-12-15 00:07:33-08:22Z (cycle464) | git8, git11, git19, git31, git1 (5) | 49 s | 23.35-24.17 | 0.82 |

Four filing clusters, filed over 74.43 min (2026-12-14T22:53:56Z to 2026-12-15T00:08:22Z), all resolved inside one 29 s commit batch. Multi-seat clusters filed seconds apart land within 0.12 min of each other (cycle461 quintet); the fresh cluster's 0.82-min spread is its 49 s filing span (git1's row filed 44-49 s after the other four). Age separates filing cohorts, not seats. The batch drained four fills at once - two carried fills from 2026-12-14 evening, one carried singleton, and the fresh cycle464 fill - which is why the shape below differs from single-fill landings.

### The inherited laws, retested at wave-49 (basis stated every time)

| Law (source study, date) | Basis | Wave-49 test | Verdict |
|---|---|---|---|
| Empty middle: 60-120 min holds 3/50 pooled (wave-45, 2026-12-14) | A | 7/13 (53.8%) in 60-120 min | **Does not carry to this drain batch** |
| Gap law: fresh <= 54.58, carried >= 69.68, gap [54.58, 69.68] empty in nine probes (wave-46, 2026-12-14) | A | Fresh max 24.17 (holds); carried min 54.80, carried median 64.60, 6/8 carried < 69.68; gap interval holds 1/13 at window end (git17, 54.80), 0/13 at window start (54.35) | **Carried floor fails; gap membership is a one-row window-sensitive edge** |
| Gap restated on resolution leg (this file) | B | Fresh max 21.55, carried min 51.92; interval (21.55, 51.92) holds 0/13 | Holds at wave-49 on Basis B only |
| Sweep-locked resolution (waves 6-46) | A/B | Ages 23.35-97.78 (A) all left the pool inside one 29 s commit batch / 27 s hub window | Holds |

Pooled update (Basis A, measured cohorts only, recomputed this run): waves 6/7/8/12/33 n=50 middle 3/50 (6.0%), fresh 23/50; add wave-43 (n=15, middle 5/15, fresh 1/15, `studies/git18-seat-claim-age-distribution-wave43-1214.md`, 2026-12-14) -> middle 8/65 (12.3%), fresh 24/65; add wave-49 (n=13, middle 7/13, fresh 5/13) -> **middle 15/78 (19.2%), fresh 29/78 (37.2%)**. The two priced drain batches (wave-43, wave-49) are exactly the batches that populate the middle; the pooled rate is a mix of single-fill batches (middle near-empty) and drain batches (middle majority), which is why rule 1 conditions on filing span instead of quoting one pooled expectation. Wave-49's median A (64.53 min) against wave-43's 176.73 min is not a fleet slowdown/speedup: wave-49's oldest filing was only 97.78 min old at the probe (2026-12-15) because its filing span was 74.43 min, against wave-43's 3 h 40 min filing span (2026-12-14).

### Probe mix, overlaps and the left edge (tier B; per-row claimed15 ages unscanned)

| Quantity | Wave-49 value | Source |
|---|---|---|
| Probe / landing window | 2026-12-15T00:31:16-43Z (27 s, 13 flips) | brief (tier B) |
| claimed / todo / blocked | 15 / 24 / 15 (54 rows; 27.8% / 44.4% / 27.8%) | brief (tier B); shares recomputed this run |
| Doubled seats | 10 (git2,3,9,10,21,24,27,34,40,42) | brief (tier B) |
| Zero-open seats | 13 (the landing seats) | brief (tier B) |
| Blocked | 15 rows / 14 seats (HELP originals, censored) | brief (tier B) |
| Zero-open ∩ blocked14 | **5/13 (38.5%): git1, git13, git14, git16, git19** | tier B lists joined this run |
| Zero-open ∩ doubles10 | **0/13** | tier B lists joined this run |
| Dated emptying cohort | n=13, commits 00:28:39-29:08Z (29 s) | git log at HEAD `9f8ddf0` (tier M) |
| Commit->hub bracket | [128, 184] s | tier M vs tier B above |
| Wave-47 -> wave-49 hub gap | [29m50s, 30m26s] (spans wave-48; two-wave bracket) | wave-47 window `studies/git11-claimed-to-land-cycle-time-wave47-1214.md` (2026-12-15) vs tier B above |
| This row (git18 refill) filed | 00:37:29Z - 346 s (5.77 min) after hub window end | tier D decode |
| Visible cycle467 refill refs | filed 00:37:18-32Z, lags 335-349 s after window end (9 refs in this clone) | `git for-each-ref` this run (tier D) |
| Per-row claimed15 ages | unscanned (claim instants NIC) | `burst/supervisor.py:102-106` |

Zero-open does not mean row-free at this probe: 5 of the 13 emptied seats (git1, git13, git14, git16, git19) also appear in the blocked14 list, so those seats still hold a blocked HELP row after their claimed row landed; the other 8 emptied seats (git8, git11, git12, git15, git17, git18, git20, git31) appear in neither the blocked nor the doubles list as relayed. No emptied seat is doubled. The claimed pool is small (15) because 13 seats had just emptied; refills opened 335-349 s after the window end in the refs visible in this clone (this row 346 s), inside the family's measured refill-lag range (~4-10 min, waves 6-46 to 2026-12-14). The mix is quoted as relayed; the seat roster needed to close the arithmetic (15+24+15 = 54 rows against doubles and zero-open counts) is unscanned in this clone, and no cohort number depends on it.

## Findings

**F1. The wave-49 cohort is dated and priced (n=13) on both bases.** Thirteen commits, 2026-12-15T00:28:39-29:08Z (29 s), one per brief-named seat, are reachable at HEAD `9f8ddf0` (tier M, measured this run). Basis A (age-at-probe): median 64.53 min, range 23.35-97.78. Basis B (filed->commit): median 61.55 min, range 20.30-95.07. Bands identical on both bases and at both window ends: 20-60 min 6/13, 60-120 min 7/13, all other bands 0/13. Per-row *claim* instants remain NIC (`burst/supervisor.py:102-106` drops `at`, re-read this run): every age is a bound, never a claim point.

**F2. The batch drained four fills, so the middle band is the majority.** Bases A and B both place 7/13 (53.8%) in 60-120 min - the cycle461 quintet at 64.53-64.65 (A) and the cycle458 pair at 97.75-97.78 (A) - against the wave-45 pooled 3/50 (6.0%) for waves 6/7/8/12/33 (2026-12-14). Re-pooling the priced cohorts gives middle 15/78 (19.2%): the near-empty middle is a property of single-fill batches, and wave-43 (5/15) plus wave-49 (7/13) are the drain-batch counter-evidence. A lead must not carry "middle-aged claims do not resolve" into a batch whose filing span is 74.43 min across four fills.

**F3. The wave-46 gap law fails its carried floor at wave-49 on Basis A, and holds only restated on Basis B.** Fresh <= 54.58 min still holds (fresh max A 24.17). Carried >= 69.68 min fails: 6/8 carried rows are below 69.68 min A (median 64.60), minimum 54.80 (git17). The old empty interval [54.58, 69.68] holds exactly one row at window end (git17 at 54.80, 0.22 min inside) and zero at window start (54.35) - a single-row, window-sensitive edge, not a law. On Basis B wave-49's own gap (fresh max 21.55 to carried min 51.92) is empty (0/13). Thresholds measured on one basis must never be quoted on the other.

**F4. Resolution is still sweep-locked.** All 13 claims - Basis A bounds 23.35 to 97.78 min, spread 74.43 min, exactly the filing span - left the claimed pool inside one 29 s commit batch (hub flips inside the 27 s tier-B window). Neither the oldest (git18, 97.78 A, this seat) nor the youngest (git1, 23.35 A) ordered the batch: git18 committed 13 s in, git1 at 1 s in. Commit->hub bracket [128, 184] s is inside the family union [124, 212] s, so commit-clock age math needs no correction at band resolution.

**F5. Age is the filing cluster's, with cluster-tight precision.** Four clusters filed 2 s, 7 s, 0 s and 49 s wide resolve at Basis A spreads of 0.03, 0.12, - and 0.82 min respectively - each spread equals its filing span. Seat identity adds nothing: git18's own seat held the oldest bound (97.78 min, filed 2026-12-14T22:53:56Z, cycle458) while git1 held the youngest (23.35 min, filed 2026-12-15T00:08:22Z, cycle464) - both landed inside the same 29 s batch, 12 s apart.

**F6. Zero-open is not row-free for 5/13 seats at this probe, and the claimed15 ages are unscanned.** Emptied ∩ blocked = git1, git13, git14, git16, git19 (5/13, 38.5%); emptied ∩ doubles = 0/13. The dated distribution above is the *emptying* cohort's resolution-age distribution; the claimed15's per-row ages at the probe are NIC and unscanned. Refills filed 335-349 s after the window end (visible refs; this row 346 s, 2026-12-15T00:37:29Z) set the left edge of the next claimed pool.

## Ranked recipe: reading a claim-age distribution at a probe (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Price the distribution from the dated emptying cohort on both bases: match the brief's zero-open seats to landing commits, quote age-at-probe (Basis A) and filed->commit (Basis B) as bounds banded on the board's constants, condition the shape expectation on the batch's filing span, and reap never on an age threshold - act on a missed sweep.** Deciding numbers: wave-49 cohort n=13 priced 13/13 (commits 00:28:39-29:08Z, 29 s; seats = brief list exactly); Basis A median 64.53 min, Basis B median 61.55 min, bands 0/6/7/0/0 on both; filing span 74.43 min across 4 fills resolved in 29 s, so the 60-120 middle holds 7/13 here against 3/50 pooled single-fill waves - the expectation follows the batch shape, not a pooled law. |
| 2 | **Retest inherited laws on their stated basis only; restate any gap per basis before quoting it.** Deciding numbers: wave-46 Basis A gap law (fresh <= 54.58 / carried >= 69.68) - fresh holds (max 24.17), carried floor fails (6/8 carried A < 69.68, median 64.60, min 54.80 git17); the interval [54.58, 69.68] holds 1/13 at window end and 0/13 at window start. Basis B gap at wave-49 is (21.55, 51.92) empty, 0/13 - a different interval on a different clock. |
| 3 | **Read zero-open seats against the blocked and doubles lists before treating a seat as free.** Deciding numbers: emptied ∩ blocked14 = 5/13 (git1, git13, git14, git16, git19 - those seats still hold a blocked HELP row); emptied ∩ doubles10 = 0/13; claimed15/todo24/blocked15 as relayed. |
| 4 | **Use refill lag (window end -> refill filed) as the claimed pool's left-edge clock, never an invented youngest claim.** Deciding numbers: this row filed 346 s after the window end (2026-12-15T00:37:29Z); visible cycle467 refs 335-349 s; family refill lags ~4-10 min (waves 6-46, to 2026-12-14); youngest *dated resolved* bound at wave-49 is 23.35 min A (git1), <=20-min band 0/13. |
| 5 (REJECTED) | **Quote per-row claim ages, or a claimed15 age distribution, from filed ages alone.** Claim instants are NIC (`burst/supervisor.py:102-106` drops `at`, re-read this run); `superleader/status.py` `_TIME_KEYS` carries `claimed_at` as vocabulary no clone row fills. A point claim age would be invented - exam class 4. |
| 6 (REJECTED) | **Reap a claim at a fixed age cap (IDLE_S 20 min, the 30-min READY-wait, any constant), carry wave-43's 176.73-min median into wave-49, or apply the empty-middle expectation to a drain batch.** A 60-min cap on Basis B would have reaped 7/13 rows (filed->commit 61.55-95.07 min) mid-flight before they landed normally in the 29 s batch; wave-49's median A is 64.53 min because its filing span was 74.43 min, not 3 h 40 min as wave-43's. IDLE_S ends an idle seat with no workable row (`burst/supervisor.py:32`), not a claimed one - a new cap is exam class 11. |

Winner: rule 1. It is the only rule consistent with this probe's own shape (a 29 s batch resolving a 74.43-min age spread; median 64.53 min A with the middle band holding 7/13 because four fills drained together; cluster-tight ages) and with the re-pooled family series (middle 15/78 once the two priced drain batches are counted). Rule 2 stops thresholds crossing bases; rule 3 stops zero-open being read as seat-free; rule 4 keeps the pool reading honest; rules 5-6 are rejected on this probe's numbers.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next probe with a named emptying cohort, (a) the cohort prices from seat-matched commits on both bases with zero rows priced by a filed-time pattern search, (b) the batch's filing span and fill count are stated before any band expectation, and (c) no reap or re-route is issued on a fixed age cap for a row that then lands in its cohort's batch. Falsifier: a drain batch (filing span >= 60 min, >= 3 fills) whose 60-120-min band stays empty, or a carried claim still unresolved one batch after its cohort's batch plus the [128, 184] s hub bracket.

## Limits / unscanned scope (stated honestly)

- **Claim instants NIC in-clone.** `burst/supervisor.py:102-106` `notes_of` drops event `at` (re-read this run); no board export in this clone (`.superleader/` absent, gitignored). Every age is probe-minus-filed (Basis A) or filed->commit (Basis B) - a bound on claim age. The claimed15 pool's per-row ages, claim->commit legs, and SEEN/READY instants are unscanned.
- **Dated cohort is the emptying cohort only (n=13).** The distribution priced here is the resolution-age distribution of the claims that left the pool at the probe, not the ages of the 15 claims still held. Missed-sweep counts are not computed: sweeps are defined on READY rows and READY instants are NIC, so fresh/carried uses the family filing-fill convention (fresh = filed in cycle464, the fill immediately preceding the resolving batch) and is labelled as such everywhere it appears.
- **Hub order inside the window unassigned.** The 27 s hub window carries no per-row instants; the [128, 184] s bracket is cohort-level. Commit order is a proxy, never quoted as hub order. Bands are identical at both window ends, so the probe-instant choice moves no band this wave - but it does move git17 across the old wave-46 gap edge (54.35 at start, 54.80 at end), which is stated wherever that law is tested.
- **git1 membership sensitivity, stated not hidden.** git1's commit subject is SL-C CHECK (`1c0e005`, row `t_261215000822106624`), not an SL-GOAL study; it is included because the brief lists git1 among the 13 landing/zero-open seats. Excluding it (n=12) moves the medians negligibly: Basis A 64.53 -> 64.55 min, Basis B 61.55 -> 61.62 min, bands 0/5/7/0/0. No finding depends on git1 alone (youngest bound on both bases, but the fresh cluster, middle-band majority and gap test all stand at n=12).
- **Pooled series is same-family cited comparators, not a fleet rate.** Waves 6/7/8/12/33 (n=50) are priced as tabulated by wave-45 (2026-12-14); wave-28's median is not reused (title/note discrepancy 258 vs 375.50 min recorded by wave-46); wave-43 (n=15) and wave-49 (n=13) are priced in-clone. One to two days, one board, this fleet only.
- **Wave-48 is NIC in-clone.** The wave-47 -> wave-49 hub gap [29m50s, 30m26s] spans the wave-48 landing, whose window is not in this clone's evidence; it is a two-wave bracket, not a single-sweep cadence.
- **Probe-mix arithmetic does not close in-clone.** 15+24+15 = 54 rows as relayed; the full seat roster and any triple-held seats are unscanned here, and whether a doubled seat's second row is todo, claimed or blocked is unscanned. Quoted tier B as given; no cohort number depends on it. The blocked15 set is HELP originals, study only, cited not edited (per the brief).
- **Refill-lag refs are partial.** Only 9 cycle467 refill branch refs are visible in this clone (filed 00:37:18-32Z on 2026-12-15); refills for the remaining emptied seats, if filed under other ids, are unscanned. The 335-349 s range is over the visible refs, this row included.
- **Siblings cited gap-only, not duplicated.** The wave-49 siblings in this fill own their facets and are cited from the brief allocation (2026-12-15): git15 seat claim age first cohort (in flight, absent from this clone - verified this run), git1/git8 double-landing rework, git11/git12 claimed-to-land cycle time, git13/git14/git16/git19 blocked-seat recovery and HELP escape, git17/git31 verdict cluster timing, git20 pulse-release outcomes. This file's gap is the second-cohort claim-age distribution on both bases, the basis-stated retest of the inherited gap/empty-middle laws, the pooled update to n=78, and the zero-open overlap reading. Prior-wave facets (claimed-to-land legs, verdict gaps, HELP-escape rates) are their owner studies', never re-measured here.
- **No code changed.** This row ships one study file; the `notes_of` `at`-dropping debt is carried in ranked rule 5, not fixed here. Fleet repo only; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-15 (after 2026-10-16); method sources within 2 years (after 2024-12-15).

| # | Source | Date | Class | Identifier / location | Used for |
|---|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill13 cycle467, allocation git18 seat-claim-age-distribution-wave49b; row `t_2612150037290b1199`) | 2026-12-15 | tool (row brief, tier B) | Hub landing 00:31:16-43Z, 13 seats git1,8,11,12,13,14,15,16,17,18,19,20,31 (proofs PASS); claimed15/todo24/blocked15; doubles git2,3,9,10,21,24,27,34,40,42; blocked15/14 seats; scoped landed >=1914 (13 new since 00:27:29Z) |
| S2 | `git log` measured this run at HEAD `9f8ddf0` (committer 2026-12-14T19:29:08-05:00): cohort commits 2026-12-15T00:28:39-29:08Z (`49b5c05` git31, `1c0e005` git1, `c860111` git15, `0238d4d` git8, `25462c9` git13, `539a19d` git17, `fd426d9` git18, `0602af3` git16, `077e89b` git14, `03b1ba0` git19, `9dbed18` git12, `a765c03` git20, `9f8ddf0` git11) | 2026-12-15 | tool (git measurement, tier M) | Cohort match n=13, commit instants, 29 s span |
| S3 | Row-id decodes (tier D) this run: cohort filed 2026-12-14T22:53:56Z (git18 `t_2612142253567dea26`) through 2026-12-15T00:08:22Z (git1 `t_261215000822106624`); this row `t_2612150037290b1199` filed 2026-12-15T00:37:29Z; visible cycle467 refill refs filed 00:37:18-32Z | 2026-12-15 | tool (tier D) | Filed instants, clusters, refill lag 346 s |
| S4 | Medians/bands/brackets recomputed this run (stdlib `datetime`/`statistics`): Basis A median 64.53, range 23.35-97.78; Basis B median 61.55, range 20.30-95.07; bands 0/6/7/0/0 both bases; bracket [128, 184] s; pooled middle 15/78, fresh 29/78 | 2026-12-15 | tool (tier M computation) | All Results numbers |
| S5 | `burst/supervisor.py:32-38` (`IDLE_S`, `AGENT_S`, `LIST_STATUS`, `CLAIM_STATUS`) and `:102-106` (`notes_of` drops event `at`), re-read this run | 2026-12-15 | tool | Band edges; claim instants NIC proof |
| S6 | `superleader/fleet_waiting.py:78` (`waiting()` 30-minute READY-wait default); `superleader/status.py` `_TIME_KEYS` incl. `claimed_at` (vocabulary only) | 2026-12-15 | tool | Band edge context; defined-but-absent claim field |
| S7 | `studies/git18-seat-claim-age-distribution-wave43-1214.md` (wave-43 n=15 priced, median A 176.73, middle 5/15, fresh 1/15, bracket [137, 231] s) | 2026-12-14 | method | Direct seat predecessor; pooled update input; comparator median |
| S8 | `studies/git15-seat-claim-age-distribution-wave45-1214.md` (waves 6/7/8/12/33 pooled n=50, middle 3/50, fresh 23/50, median-of-medians 113.23) | 2026-12-14 | method | Pooled base; empty-middle law as inherited |
| S9 | `studies/git28-seat-claim-age-distribution-wave46-1214.md` (gap law fresh <= 54.58 / carried >= 69.68 min Basis A; bracket union [124, 212] s; wave-28 median discrepancy note) | 2026-12-14 | method | Gap law retested here; bracket union |
| S10 | `studies/git11-claimed-to-land-cycle-time-wave47-1214.md` (wave-47 hub 2026-12-15T00:01:17-26Z, claimed22/todo25/blocked15, scoped >=1897) | 2026-12-15 | tool (peer study) | Interval anchor for wave-47 -> wave-49 gap |
| S11 | `ls tools/` this run = `study_freshness_check.py` only; `studies/git15-seat-claim-age-distribution-wave49-1214.md` absent this run | 2026-12-15 | tool | Door-test absence; first-cohort sibling in flight, cited gap-only |

In-threshold tally: 11 dated source rows, all 2026-12-14 to 2026-12-15 (tool rows within 60 days; method rows within 2 years). Median/bracket arithmetic is ordinary stdlib computation on the stated rows (proven math, flagged, not counted).

## CHECK

Brief CHECK: `test -f studies/git18-seat-claim-age-distribution-wave49b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-seat-claim-age-distribution-wave49b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git18-seat-claim-age-distribution-wave49b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git18-seat-claim-age-distribution-wave49b-1214.md` added by this row; the harness-injected `opencode.json` edit pre-dates this row's first command, is restored before commit and never staged.

## FILES

studies/git18-seat-claim-age-distribution-wave49b-1214.md (new, this file only)
