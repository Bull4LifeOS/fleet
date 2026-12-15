# SL-GOAL study: git15 seat claim-age distribution at the wave-49 probe, first cohort (fill13-cycle467)

Slug: `git15-seat-claim-age-distribution-wave49-1214` · Seat: git15 · This row: `t_2612150037244fc508` (SL-GOAL fill13 cycle467; row-id decode filed 2026-12-15T00:37:24Z, tier D) · Probe: hub landing window 2026-12-15T00:31:16-43Z (tier B, proofs PASS), claimed15/todo24/blocked15; zero-open git1,8,11,12,13,14,15,16,17,18,19,20,31

Study date: 2026-12-15

FILES: studies/git15-seat-claim-age-distribution-wave49-1214.md (new, only changed file)

## STUDY note (FIRST-GO, five parts, written before the first body line)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run: `ls tools/` shows only `study_freshness_check.py`, so the door test does not exist in this clone (same absence recorded by `studies/git18-seat-claim-age-distribution-wave49b-1214.md:11`, `studies/git15-seat-claim-age-distribution-wave45-1214.md:11`). The note ships in-file ahead of the body, this seat's established pattern; no door pass is claimed.

- **ASKS:** One new file `studies/git15-seat-claim-age-distribution-wave49-1214.md` answering the fill13 cycle467 git15 allocation, first cohort: seat claim age distribution at the wave-49 probe. At the probe (hub 2026-12-15T00:31:16-43Z, claimed15/todo24/blocked15), how old were the claims the 13 emptied seats held, what shape does the distribution have (bands, medians, fresh/carried, filing clusters, on which time basis), and what should a lead do per age band - when per-row claim instants are not readable in this clone? Done-when: question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >= 5 dated citations, only this file changed, brief CHECK and full suite green.
- **BEST:** Extend, do not rebuild. The bound-not-point discipline, five bands keyed to board constants (`IDLE_S` / 30-min READY-wait / `AGENT_S`), tier vocabulary and two-basis pricing come from this seat's own `studies/git15-seat-claim-age-distribution-wave45-1214.md` (2026-12-14, pooled n=50) and `studies/git28-seat-claim-age-distribution-wave46-1214.md` (2026-12-14, gap law). The wave-49 cohort itself was priced by the second-cohort sibling `studies/git18-seat-claim-age-distribution-wave49b-1214.md` (2026-12-15, landed in this clone at HEAD before this file was written), so this first-cohort file cites those medians gap-only after independent recomputation and adds only what that file does not tabulate: (1) this seat's own leg in the priced cohort (`t_2612142327095ec8a2`, filed 2026-12-14T23:27:09Z, commit `c860111` 2026-12-15T00:28:42Z - the Basis-B median row at 61.55 min) and the own-seat exclusion sensitivity (dropping git15 moves Basis A 64.53 -> 59.67 min and Basis B 61.55 -> 56.80 min at n=12, moving the Basis-A median across the 60-min band edge); (2) the pooled update through the later wave-51 train priced 2026-12-15 (middle 15/78 -> 22/103, fresh 29/78 -> 39/103, `studies/git28-seat-claim-age-distribution-wave51b-1214.md`), which post-dates the second-cohort file; (3) the four-probe progression (wave-48 claimed26 -> wave-49 claimed15 -> wave-50 claimed34 -> wave-51 claimed19, blocked constant at 15) as the pool context the wave-49 snapshot sits in; (4) the fresh-definition invariance at wave-49: cycle464 is both the latest fill before the resolving batch and the only 2026-12-15 fill in the cohort, so the latest-fill and both-fills fresh definitions coincide here (5/13 either way), unlike wave-51 where they diverge.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `0497e03` (committer 2026-12-14T20:43:42-05:00 = 2026-12-15T01:43:42Z) with stdlib `datetime`/`statistics` over `git log` (tier M): the 13 wave-49 commits 2026-12-15T00:28:39-29:08Z (29 s span), seats exactly the brief's zero-open list, recomputed this run and matching the second-cohort pricing (Basis A median 64.53 min, Basis B median 61.55 min, bands 0/6/7/0/0 on both bases). Row-id filed decodes (tier D, first 12 digits after `t_` YYMMDDHHMMSS UTC). Tier B (this row's brief, 2026-12-15): hub window 00:31:16-43Z, claimed15/todo24/blocked15, doubles git2,3,9,10,21,24,27,34,40,42, zero-open the 13 seats, blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42, scoped landed >=1914 (13 new since 2026-12-15T00:27:29Z). Claim instants are NIC: `burst/supervisor.py:102-106` `notes_of` drops event `at` (re-read this run), so every age is probe-minus-filed or filed->commit - a bound on claim age, never a point.
- **PLAN:** (1) confirm the slug is free and `test_study_door.py` is absent; (2) brief CHECK red on the absent file; (3) recompute the wave-49 cohort from seat-matched commits and row-id decodes; (4) price both bases, bands on board constants, filing clusters (gap > 5 min), fresh (cycle464) vs carried; (5) add this seat's own-leg and exclusion sensitivity, the fresh-definition invariance check, and the pooled-through-wave-51 update cited from landed studies; (6) tabulate probe overlaps and this row's refill lag (341 s); (7) rank the lead's per-band rules with deciding numbers; (8) state limits/unscanned scope; (9) checker sub-agent runs brief CHECK, freshness and full suite; (10) restore harness `opencode.json` edit and commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK `test -f studies/git15-seat-claim-age-distribution-wave49-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-seat-claim-age-distribution-wave49-1214.md) -ge 5 && python3 -m pytest -q` passes; `python3 tools/study_freshness_check.py studies/git15-seat-claim-age-distribution-wave49-1214.md --today 2026-12-15` exits 0 with no STALE line; question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope all present; claim instants labelled NIC, no invented point claim age; `git status --porcelain` shows only this studies file added (pre-existing harness `opencode.json` edit restored, never staged); full suite green with its pass count pasted.

## Question

At the wave-49 probe (hub 2026-12-15T00:31:16-43Z, tier B) the board reads claimed15 / todo24 / blocked15, and 13 seats read zero-open because their rows landed git in that window (proofs PASS). **How old were the claims those seats held, what shape does the claim-age distribution have at this probe (bands, medians, fresh vs carried, filing clusters - and on which time basis), and what should a lead do per age band - when per-row claim instants are not readable in this clone?** This is the first-cohort read of the wave-49 event (git18 wave49b is the second-cohort read, priced and landed 2026-12-15 in this clone and cited gap-only here): sub-questions (a) what is measurable given claim instants are NIC; (b) at what ages did the emptying cohort's claims resolve, on both bases; (c) does the inherited shape hold at wave 49 (pooled near-empty middle; wave-46 gap law fresh <= 54.58 / carried >= 69.68 min Basis A) - and does the answer depend on the fresh definition, as it later did at wave-51; (d) what does zero-open mean at this probe once blocked/doubles overlaps are counted, including this seat's own leg; (e) what is explicitly not measurable and must not be invented.

## Method

Row sets and time fields (all UTC; tiers: M = measured in git this run, D = row-id decode, B = brief/hub relayed, NIC = not in clone):

- **Freeze (tier M):** HEAD `0497e03` (committer 2026-12-14T20:43:42-05:00 = 2026-12-15T01:43:42Z). All git times recomputed from git-clock committer times converted to UTC; commit times never relabelled as hub times.
- **Wave-49 emptying cohort (primary, n=13):** exactly the 13 seats the brief names as landing at hub 00:31:16-43Z and reading zero-open - git1, git8, git11, git12, git13, git14, git15, git16, git17, git18, git19, git20, git31. One landing commit per seat, 2026-12-15T00:28:39-29:08Z (29 s span), reachable at HEAD (tier M, recomputed this run; same commits priced by `studies/git18-seat-claim-age-distribution-wave49b-1214.md`, 2026-12-15). One member (git1, `1c0e005`) carries an SL-C CHECK subject, not an SL-GOAL study; included because the brief lists git1, exclusion effect quoted in Limits.
- **Wave-49 probe pool (tier B, unscanned per-row):** the claimed15 at the probe. Per-row claim instants are NIC, so per-row ages of the claimed15 are **unscanned** - reported as not measurable, never as points or medians. Blocked15 rows / 14 seats are censored (HELP originals, study only, cited not edited).
- **Prior/later comparators (cited, 2026-12-14 to 2026-12-15):** this seat's wave-45 pooling (waves 6/7/8/12/33, n=50); wave-46 gap law and bracket union; wave-43 priced drain (n=15); wave-49 second-cohort pricing (`studies/git18-seat-claim-age-distribution-wave49b-1214.md`); wave-51 second-cohort train (n=25, landed subset n=23; `studies/git28-seat-claim-age-distribution-wave51b-1214.md`) for the pooled update to n=103 and the fresh-definition contrast. Same method, same board constants.
- **Time fields (two bases, never pooled across):** probe instant = hub window end 00:31:43Z (family convention); ages also checked at window start 00:31:16Z. **Basis A (age-at-probe):** probe instant minus row filed instant (tier D) - an upper bound on claim age. **Basis B (filed->commit):** commit instant (tier M) minus filed instant - the resolution leg, also a bound. Hub LANDED instants are tier B and lag commits by [128, 184] s here, so age math is done on commits and the probe instant.
- **Bands** (board constants, no new cap): Band 0 <= 20 min (`IDLE_S` = 20*60, `burst/supervisor.py:32`); Band 1 20-60 min (to the 30-minute READY-wait default, `superleader/fleet_waiting.py:78`); Band 2 60-120 min (one agent turn, `AGENT_S` = 60*60, `burst/supervisor.py:34`); Band 3 120-180 min; Band 4 > 180 min. **Fresh** = filed in the fill immediately preceding the resolving batch (cycle464, 2026-12-15T00:07:33-08:22Z); **carried** = filed earlier (2026-12-14). Sensitivity checked this run: fresh under a both-2026-12-15-fills definition is identical at wave-49 (cycle464 is the cohort's only 2026-12-15 fill). Missed-sweep counts not computed: READY instants are NIC.

## Results

### Per-row legs (recomputed 2026-12-15, UTC; Basis A at probe window end 00:31:43Z)

| Seat / row | Filed (D) | Commit (M) | Filed->commit B (min) | Age-at-probe A (min) | Band (A) | Filed cluster |
|---|---|---|---:|---:|---|---|
| git20 `t_2612142253582cc638` | 2026-12-14 22:53:58 | `a765c03` 00:29:02 | 95.07 | 97.75 | B2 60-120 | 22:53:56-58Z (cycle458) |
| git18 `t_2612142253567dea26` | 2026-12-14 22:53:56 | `fd426d9` 00:28:52 | 94.93 | **97.78** | B2 60-120 | 22:53:56-58Z (cycle458) |
| git12 `t_26121423270418cd67` | 2026-12-14 23:27:04 | `9dbed18` 00:29:00 | 61.93 | 64.65 | B2 60-120 | 23:27:04-11Z (cycle461) |
| git13 `t_2612142327065fc6da` | 2026-12-14 23:27:06 | `25462c9` 00:28:47 | 61.68 | 64.62 | B2 60-120 | 23:27:04-11Z (cycle461) |
| git14 `t_2612142327087f052b` | 2026-12-14 23:27:08 | `077e89b` 00:28:55 | 61.78 | 64.58 | B2 60-120 | 23:27:04-11Z (cycle461) |
| git15 `t_2612142327095ec8a2` | 2026-12-14 23:27:09 | `c860111` 00:28:42 | **61.55** | 64.57 | B2 60-120 | 23:27:04-11Z (cycle461) |
| git16 `t_261214232711e51207` | 2026-12-14 23:27:11 | `0602af3` 00:28:54 | 61.72 | **64.53** | B2 60-120 | 23:27:04-11Z (cycle461) |
| git17 `t_261214233655ec6815` | 2026-12-14 23:36:55 | `539a19d` 00:28:50 | 51.92 | 54.80 | B1 20-60 | 23:36:55Z (cycle462) |
| git8 `t_2612150007331cb6c9` | 2026-12-15 00:07:33 | `0238d4d` 00:28:44 | 21.18 | 24.17 | B1 20-60 | 00:07:33-08:22Z (cycle464) |
| git11 `t_2612150007351f4250` | 2026-12-15 00:07:35 | `9f8ddf0` 00:29:08 | 21.55 | 24.13 | B1 20-60 | 00:07:33-08:22Z (cycle464) |
| git19 `t_261215000737ad46b6` | 2026-12-15 00:07:37 | `03b1ba0` 00:28:57 | 21.33 | 24.10 | B1 20-60 | 00:07:33-08:22Z (cycle464) |
| git31 `t_261215000738f1d130` | 2026-12-15 00:07:38 | `49b5c05` 00:28:39 | 21.02 | 24.08 | B1 20-60 | 00:07:33-08:22Z (cycle464) |
| git1 `t_261215000822106624` | 2026-12-15 00:08:22 | `1c0e005` 00:28:40 | 20.30 | 23.35 | B1 20-60 | 00:07:33-08:22Z (cycle464) |

**Cohort (n=13): Basis A median 64.53 min (git16), mean 53.32 min, range 23.35-97.78 min. Basis B median 61.55 min (git15 - this seat), mean 50.46 min, range 20.30-95.07 min. Bands identical on both bases and at both probe ends: <=20 min 0/13; 20-60 min 6/13; 60-120 min 7/13; 120-180 min 0/13; >180 min 0/13.** Fresh (cycle464) 5/13: Basis A median 24.10 min, range 23.35-24.17; Basis B median 21.18, range 20.30-21.55. Carried 8/13: Basis A median 64.60 min, range 54.80-97.78; Basis B median 61.75, range 51.92-95.07. Commit span 29 s; hub window 00:31:16-43Z gives commit->hub bracket [128, 184] s.

### This seat's leg and own-seat sensitivity (gap this file adds)

git15's own claimed row at the probe was `t_2612142327095ec8a2` (filed 2026-12-14T23:27:09Z, cycle461 quintet; commit `c860111` 2026-12-15T00:28:42Z, 3 s into the 29 s batch): Basis B 61.55 min - exactly the cohort Basis-B median - Basis A 64.57 min, band B2 on both bases. Dropping this one seat (n=12, recomputed this run) moves Basis A median 64.53 -> 59.67 min (git13/git17 average across the 60-min edge) and Basis B median 61.55 -> 56.80 min, bands 0/6/6/0/0: a single median-row seat flips the quoted median's band. The cohort shape (middle majority, 6/12 or 7/13) does not depend on git15 alone; the *median's band label* does. Quote the median with its basis, n and median seat, or not at all - the wave-51 train later showed the same fragility at larger scale (median A 35.88 -> 86.23 min between n=25 and its n=23 landed subset, `studies/git28-seat-claim-age-distribution-wave51b-1214.md`, 2026-12-15).

### Filing clusters: the distribution is filed-cohort-shaped

| Filed cluster (gap > 5 min splits) | Seats (n) | Filed span | Age-at-probe A (min) | Spread |
|---|---|---|---|---:|
| 2026-12-14 22:53:56-58Z (cycle458) | git18, git20 (2) | 2 s | 97.75-97.78 | 0.03 |
| 2026-12-14 23:27:04-11Z (cycle461) | git12, git13, git14, git15, git16 (5) | 7 s | 64.53-64.65 | 0.12 |
| 2026-12-14 23:36:55Z (cycle462) | git17 (1) | 0 s | 54.80 | - |
| 2026-12-15 00:07:33-08:22Z (cycle464) | git8, git11, git19, git31, git1 (5) | 49 s | 23.35-24.17 | 0.82 |

Four clusters filed over 74.43 min (2026-12-14T22:53:56Z to 2026-12-15T00:08:22Z), all resolved inside one 29 s commit batch. Each cluster's Basis-A spread equals its filing span (0.03-0.82 min). Age separates filing cohorts, not seats: this seat (git15, 64.57 A) sits inside a five-seat cluster spanning 64.53-64.65 A.

### The inherited laws at wave-49, and the fresh-definition check (this file's addition)

| Law (source, date) | Basis / definition | Wave-49 test | Verdict |
|---|---|---|---|
| Empty middle 3/50 pooled (wave-45, 2026-12-14) | A | 7/13 (53.8%) in 60-120 min | **Does not carry to this drain batch** |
| Gap law fresh <= 54.58 / carried >= 69.68 (wave-46, 2026-12-14) | A, fresh=cycle464 | Fresh max 24.17 holds; carried min 54.80 (git17), 6/8 carried < 69.68; interval [54.58, 69.68] holds 1/13 at window end, 0/13 at start | **Carried floor fails; interval is a one-row edge** |
| Gap restated this wave (wave49b) | B | Fresh max 21.55, carried min 51.92; (21.55, 51.92) empty 0/13 | Holds on Basis B only |
| Fresh-definition sensitivity (wave-51b precedent, 2026-12-15) | A, fresh=latest-fill vs both-2026-12-15-fills | Both definitions give fresh 5/13 (cycle464 is the only 2026-12-15 fill in the cohort); every verdict above is identical under either definition | **Definition-invariant at wave-49** |

At wave-51 the same law's carried floor failed under latest-fill fresh (3/15 below 69.68, all cycle466) and held under both-fills fresh (0/12 below) - the definition was part of the law there (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:91-92,125`, 2026-12-15). Wave-49 is the clean contrast: with one 2026-12-15 fill, no definition choice can rescue the carried floor (carried min A 54.80 either way), so its failure here is a property of the drain batch, not of labelling.

Pooled update (Basis A, measured cohorts, cited pricing): waves 6/7/8/12/33 n=50 middle 3/50, fresh 23/50 (wave-45, 2026-12-14); + wave-43 (n=15, middle 5/15, fresh 1/15) -> 8/65, 24/65; + wave-49 (n=13, middle 7/13, fresh 5/13, priced by wave49b and recomputed here) -> middle 15/78 (19.2%), fresh 29/78 (37.2%); + wave-51 train n=25 (middle 7/25, fresh 10/25, `studies/git28-seat-claim-age-distribution-wave51b-1214.md`, 2026-12-15) -> **middle 22/103 (21.4%), fresh 39/103 (37.9%)**. The three priced drain batches (wave-43, wave-49, wave-51) populate the middle; pooled rates mix single-fill and drain shapes, so rule 1 conditions on filing span.

### Probe mix, progression and the left edge (tier B; per-row claimed15 ages unscanned)

| Quantity | Wave-49 value | Source |
|---|---|---|
| Probe / landing window | 2026-12-15T00:31:16-43Z (27 s, 13 flips) | brief (tier B) |
| claimed / todo / blocked | 15 / 24 / 15 (54 rows; 27.8% / 44.4% / 27.8%) | brief (tier B); shares recomputed this run |
| Doubled seats | 10 (git2,3,9,10,21,24,27,34,40,42) | brief (tier B) |
| Zero-open seats | 13 (the landing seats) | brief (tier B) |
| Blocked | 15 rows / 14 seats (HELP originals, censored) | brief (tier B) |
| Zero-open ∩ blocked14 | **5/13 (38.5%): git1, git13, git14, git16, git19** | tier B lists joined this run |
| Zero-open ∩ doubles10 | **0/13** | tier B lists joined this run |
| Dated emptying cohort | n=13, commits 00:28:39-29:08Z (29 s) | git log, recomputed this run (tier M) |
| Commit->hub bracket | [128, 184] s | tier M vs tier B |
| This row (git15 refill) filed | 00:37:24Z - 341 s (5.68 min) after hub window end | tier D decode |
| Per-row claimed15 ages | unscanned (claim instants NIC) | `burst/supervisor.py:102-106` |

Zero-open ∩ blocked = git1, git13, git14, git16, git19 (5/13): those seats still hold a blocked HELP row after their claimed row landed; this seat (git15) is in neither the blocked14 nor the doubles10 list at this probe. Probe progression across the landed studies (tier B each wave): wave-48 claimed26/todo20/blocked15 (2026-12-15, `studies/git28-seat-claim-age-distribution-wave48-1214.md`); wave-49 15/24/15 (hub 00:31:16-43Z); wave-50 34/8/15 (sibling relay via wave51b, 2026-12-15); wave-51 19/8/15 >=1937 (hub 01:02:25-01:03:16Z). Blocked holds at exactly 15 in all four probes while claimed swings 26 -> 15 -> 34 -> 19: at wave-49 the claimed pool is at its four-probe low because 13 seats had just emptied (scoped landed >=1914, 13 new since 2026-12-15T00:27:29Z). This refill row filed 341 s after the window end, inside the visible cycle467 refill range 335-349 s quoted by wave49b and the family's ~4-10 min band; it sets this seat's left edge for the next claimed pool. The mix is quoted as relayed; closing the roster arithmetic (15+24+15 = 54 rows against doubles/zero-open counts) is unscanned in this clone and no cohort number depends on it.

## Findings

**F1. The wave-49 cohort is dated and priced (n=13) on both bases.** Thirteen commits, 2026-12-15T00:28:39-29:08Z (29 s), one per brief-named seat (tier M, recomputed this run; first priced by `studies/git18-seat-claim-age-distribution-wave49b-1214.md`, 2026-12-15). Basis A median 64.53 min (git16), range 23.35-97.78; Basis B median 61.55 min (git15, this seat), range 20.30-95.07. Bands identical on both bases and both window ends: 20-60 min 6/13, 60-120 min 7/13, all other bands 0/13. Per-row claim instants remain NIC (`burst/supervisor.py:102-106` drops `at`): every age is a bound, never a claim point.

**F2. The batch drained four fills, so the middle band is the majority - and the pooled middle keeps rising.** 7/13 (53.8%) in 60-120 min on both bases (cycle461 quintet 64.53-64.65 A; cycle458 pair 97.75-97.78 A) against wave-45's pooled 3/50 (6.0%, 2026-12-14). Re-pooled through wave-51: middle 22/103 (21.4%), fresh 39/103 (37.9%). The near-empty middle is a single-fill property; wave-43 (5/15), wave-49 (7/13) and wave-51 (7/25) are the drain counter-evidence.

**F3. The wave-46 gap law fails its carried floor at wave-49 on Basis A under either fresh definition.** Fresh <= 54.58 holds (max A 24.17). Carried >= 69.68 fails: 6/8 carried below (median 64.60), min 54.80 (git17); the old interval [54.58, 69.68] holds 1/13 at window end (54.80) and 0/13 at window start (54.35). Unlike wave-51 (2026-12-15), wave-49's failure is definition-invariant: cycle464 is the only 2026-12-15 fill, so latest-fill and both-fills fresh both give 5/13. On Basis B wave-49's own gap (21.55, 51.92) is empty. Thresholds must never cross bases - and where a law survives only under one fresh definition, the definition is part of the law (wave-51) or its absence must be stated (wave-49).

**F4. Resolution is sweep-locked and age is the filing cluster's.** All 13 claims (Basis A bounds 23.35-97.78 min, spread 74.43 min = filing span) left inside one 29 s commit batch / 27 s hub window. Neither oldest (git18, 97.78 A) nor youngest (git1, 23.35 A) ordered the batch. Cluster spreads equal filing spans (0.03-0.82 min). This seat committed 3 s into the batch at the Basis-B median age - seat identity adds nothing to age.

**F5. The median's band label is one-seat fragile at wave-49.** git15 is the exact Basis-B median row (61.55 min). Excluding git15 alone (n=12) moves Basis A median 64.53 -> 59.67 min and Basis B 61.55 -> 56.80 min, bands 0/6/6/0/0: the Basis-A median crosses the 60-min edge on one seat's inclusion. The middle-band majority (7/13, 6/12) survives the exclusion; the median label does not. Wave-51 showed the same fragility at ~50-min scale (35.88 -> 86.23 A between subsets, 2026-12-15). A quoted median without n, basis and median seat is not a usable number.

**F6. Zero-open is not row-free for 5/13 seats, and the claimed15 ages are unscanned.** Emptied ∩ blocked = git1, git13, git14, git16, git19 (5/13, 38.5%); emptied ∩ doubles = 0/13; git15 in neither list. The dated distribution is the emptying cohort's resolution-age distribution; the claimed15's per-row ages are NIC. Refills filed 335-349 s after the window end (visible refs, wave49b; this row 341 s, 2026-12-15T00:37:24Z) set the next pool's left edge. In the four-probe progression claimed swings 26 -> 15 -> 34 -> 19 while blocked holds at 15 - wave-49's low claimed15 is an emptying artefact, not an age signal.

## Ranked recipe: reading a claim-age distribution at a probe (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Price the distribution from the dated emptying cohort on both bases, conditioning the shape expectation on the batch's filing span, and reap never on an age threshold - act on a missed sweep.** Deciding numbers: wave-49 n=13 priced 13/13 (commits 00:28:39-29:08Z, 29 s; seats = brief list exactly); Basis A median 64.53 min, Basis B median 61.55 min, bands 0/6/7/0/0 on both; filing span 74.43 min across 4 fills resolved in 29 s, so the middle holds 7/13 here against 3/50 pooled single-fill waves and 22/103 in the pooled-through-wave-51 series. |
| 2 | **Quote every median with basis, n, subset and median seat; retest inherited laws only on their stated basis and fresh definition, and state when a verdict is definition-invariant.** Deciding numbers: dropping the Basis-B median seat (git15) moves A 64.53 -> 59.67 (crossing the 60-min edge) and B 61.55 -> 56.80 at n=12; wave-46 carried floor fails at wave-49 under both fresh definitions (carried min A 54.80, 6/8 below 69.68) but at wave-51 only under latest-fill (3/15 below) and not both-fills (0/12 below) - the definition is part of the law. |
| 3 | **Read zero-open seats against blocked and doubles lists, and place the snapshot in its probe progression, before treating a seat or a pool count as free/slow.** Deciding numbers: emptied ∩ blocked14 = 5/13 (git1,13,14,16,19 still hold blocked HELP rows); emptied ∩ doubles10 = 0/13; claimed progression wave-48 26 -> wave-49 15 -> wave-50 34 -> wave-51 19 with blocked constant 15 (2026-12-15 probes) - the claimed15 low is the emptying itself. |
| 4 | **Use filing clusters and refill lag as the shape clocks, never an invented youngest claim.** Deciding numbers: 4 clusters (2 s/7 s/0 s/49 s wide) resolve at A spreads 0.03/0.12/-/0.82 min, each equal to its filing span; this row's refill lag 341 s after window end (2026-12-15T00:37:24Z), visible cycle467 range 335-349 s, family band ~4-10 min; youngest dated resolved bound 23.35 min A (git1), <=20-min band 0/13. |
| 5 (REJECTED) | **Quote per-row claim ages, or a claimed15 age distribution, from filed ages alone.** Claim instants are NIC (`burst/supervisor.py:102-106` drops `at`, re-read this run); `superleader/status.py` `_TIME_KEYS` carries `claimed_at` as vocabulary no clone row fills. A point claim age would be invented - exam class 4. |
| 6 (REJECTED) | **Reap at a fixed age cap, quote a bare median, or carry the empty-middle expectation into a drain batch.** A 60-min Basis-B cap would have reaped 7/13 rows (61.55-95.07 min) mid-flight before they landed in the 29 s batch; the single-seat median flip (F5) shows a bare "median 64.53" mislabels its own band at n=12; IDLE_S ends an idle seat (`burst/supervisor.py:32`), not a claimed one - a new cap is exam class 11. |

Winner: rule 1. It is the only rule consistent with this probe's shape (29 s batch resolving a 74.43-min spread; middle 7/13 because four fills drained together; cluster-tight ages) and with the pooled-through-wave-51 series (middle 22/103). Rule 2 is this file's first-cohort addition: F5's one-seat median flip at wave-49 and wave-51's definition flip are the same lesson at two scales. Rules 5-6 are rejected on this probe's numbers.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next probe with a named emptying cohort, (a) the cohort prices from seat-matched commits on both bases with median seat and exclusion sensitivity quoted, (b) filing span, fill count and fresh definition stated before any band expectation, (c) no reap on a fixed age cap for a row that then lands in its cohort's batch. Falsifier: a drain batch (filing span >= 60 min, >= 3 fills) whose 60-120-min band stays empty, or a carried claim still unresolved one batch after its cohort's batch plus the [128, 184] s hub bracket.

## Limits / unscanned scope (stated honestly)

- **Claim instants NIC in-clone.** `burst/supervisor.py:102-106` `notes_of` drops event `at` (re-read this run); no board export in this clone (`.superleader/` absent, gitignored). Every age is probe-minus-filed (Basis A) or filed->commit (Basis B) - a bound on claim age. The claimed15 pool's per-row ages, claim->commit legs, and SEEN/READY instants are unscanned.
- **Dated cohort is the emptying cohort only (n=13).** The distribution priced is the resolution-age distribution of claims that left the pool at the probe, not the ages of the 15 claims still held. Missed-sweep counts not computed: READY instants are NIC, so fresh/carried uses the filing-fill convention, labelled everywhere; at wave-49 the latest-fill and both-fills conventions coincide (5/13), stated in F3.
- **Hub order inside the window unassigned.** The 27 s hub window carries no per-row instants; the [128, 184] s bracket is cohort-level. Commit order is a proxy, never quoted as hub order. Bands identical at both window ends, but git17 crosses the old wave-46 gap edge between ends (54.35 at start, 54.80 at end).
- **git1 membership sensitivity, stated not hidden.** git1's commit subject is SL-C CHECK (`1c0e005`, row `t_261215000822106624`), not an SL-GOAL study; included because the brief lists git1. Excluding it (n=12): Basis A median 64.53 -> 64.55 min, Basis B 61.55 -> 61.62 min, bands 0/5/7/0/0 (wave49b pricing, 2026-12-15). No finding depends on git1 alone.
- **git15 own-seat sensitivity is the median-label risk, stated in F5.** Excluding git15 (the Basis-B median row) moves A -> 59.67 and B -> 56.80 min (n=12, bands 0/6/6/0/0, recomputed this run). Shape findings stand at n=12; only the median's band label flips.
- **Pooled series is same-family cited comparators, not a fleet rate.** Waves 6/7/8/12/33 (n=50) as tabulated by wave-45 (2026-12-14); wave-28's median not reused (discrepancy recorded by wave-46); wave-43 (n=15), wave-49 (n=13, wave49b + recomputed here) and wave-51 (n=25/23, wave51b) priced in-clone. Two days, one board, this fleet only.
- **Probe progression mixes tiers.** Wave-49/51 windows and counts are tier B brief/hub relays; wave-50's mix (claimed34/todo8/blocked15) is relayed via the wave51b sibling read with no hub window quoted there; wave-48's probe instant is unstated in its study. Blocked = 15 in all four is a relayed-count observation, not a measured invariant.
- **Probe-mix arithmetic does not close in-clone.** 15+24+15 = 54 rows as relayed; full seat roster and triple-held seats unscanned; whether a doubled seat's second row is todo/claimed/blocked unscanned. No cohort number depends on it. Blocked15 set is HELP originals, study only, cited not edited (per the brief).
- **Refill-lag range is partial.** The 335-349 s visible range is wave49b's count over refs visible in its clone (2026-12-15); this file adds only this row's own 341 s lag (tier D). Refills for other emptied seats under other ids are unscanned here.
- **Siblings cited gap-only, not duplicated.** Wave-49 siblings own their facets (brief allocation, 2026-12-15): git18 seat claim age second cohort (landed, priced the cohort medians cited here), git1/git8 double-landing rework, git11/git12 claimed-to-land cycle time, git13/git14/git16/git19 blocked-seat recovery and HELP escape, git17/git31 verdict cluster timing, git20 pulse-release outcomes. This file's gap is the first-cohort read: own-seat leg and exclusion sensitivity, fresh-definition invariance at wave-49, pooled update through wave-51, and the four-probe progression. Prior-wave facets (claimed-to-land legs, verdict gaps, HELP-escape rates) are their owner studies', never re-measured here.
- **No code changed.** This row ships one study file; the `notes_of` `at`-dropping debt is carried in ranked rule 5, not fixed here. Fleet repo only; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-15 (after 2026-10-16); method sources within 2 years (after 2024-12-15).

| # | Source | Date | Class | Identifier / location | Used for |
|---|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill13 cycle467, allocation git15 seat-claim-age-distribution-wave49; row `t_2612150037244fc508`) | 2026-12-15 | tool (row brief, tier B) | Hub landing 00:31:16-43Z, 13 seats git1,8,11,12,13,14,15,16,17,18,19,20,31 (proofs PASS); claimed15/todo24/blocked15; doubles git2,3,9,10,21,24,27,34,40,42; blocked15/14 seats; scoped landed >=1914 (13 new since 00:27:29Z) |
| S2 | `git log`/`git show` measured this run at HEAD `0497e03` (committer 2026-12-14T20:43:42-05:00): cohort commits 2026-12-15T00:28:39-29:08Z (`49b5c05` git31, `1c0e005` git1, `c860111` git15, `0238d4d` git8, `25462c9` git13, `539a19d` git17, `fd426d9` git18, `0602af3` git16, `077e89b` git14, `03b1ba0` git19, `9dbed18` git12, `a765c03` git20, `9f8ddf0` git11) | 2026-12-15 | tool (git measurement, tier M) | Cohort match n=13, commit instants, 29 s span, own-seat leg |
| S3 | Row-id decodes (tier D) this run: cohort filed 2026-12-14T22:53:56Z (git18 `t_2612142253567dea26`) through 2026-12-15T00:08:22Z (git1 `t_261215000822106624`); git15 own row `t_2612142327095ec8a2` filed 2026-12-14T23:27:09Z; this row `t_2612150037244fc508` filed 2026-12-15T00:37:24Z | 2026-12-15 | tool (tier D) | Filed instants, clusters, refill lag 341 s |
| S4 | Medians/bands/brackets recomputed this run (stdlib `datetime`/`statistics`): Basis A median 64.53 (n=13) / 59.67 (excl. git15, n=12), range 23.35-97.78; Basis B median 61.55 / 56.80, range 20.30-95.07; bands 0/6/7/0/0 and 0/6/6/0/0; bracket [128, 184] s | 2026-12-15 | tool (tier M computation) | All Results numbers; own-seat sensitivity |
| S5 | `burst/supervisor.py:32-38` (`IDLE_S`, `AGENT_S`) and `:102-106` (`notes_of` drops event `at`), re-read this run | 2026-12-15 | tool | Band edges; claim instants NIC proof |
| S6 | `superleader/fleet_waiting.py:78` (`waiting()` 30-minute READY-wait default); `superleader/status.py` `_TIME_KEYS` incl. `claimed_at` (vocabulary only) | 2026-12-15 | tool | Band edge context; defined-but-absent claim field |
| S7 | `studies/git18-seat-claim-age-distribution-wave49b-1214.md` (wave-49 n=13 priced second-cohort, median A 64.53, middle 7/13, fresh 5/13, pooled middle 15/78, bracket [128, 184] s, refill refs 335-349 s) | 2026-12-15 | tool (peer study) | Cohort pricing cited gap-only; pooled base to n=78 |
| S8 | `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (wave-51 n=25/23, median flip 35.88 -> 86.23 A, fresh-definition sensitivity, pooled middle 22/103 fresh 39/103, four-probe progression) | 2026-12-15 | tool (peer study) | Pooled update to n=103; fresh-definition contrast; progression |
| S9 | `studies/git15-seat-claim-age-distribution-wave45-1214.md` (waves 6/7/8/12/33 pooled n=50, middle 3/50, fresh 23/50) | 2026-12-14 | method | This seat's predecessor; pooled base; empty-middle law as inherited |
| S10 | `studies/git28-seat-claim-age-distribution-wave46-1214.md` (gap law fresh <= 54.58 / carried >= 69.68 min Basis A; bracket union [124, 212] s) | 2026-12-14 | method | Gap law retested here |
| S11 | `studies/git18-seat-claim-age-distribution-wave43-1214.md` (wave-43 n=15, median A 176.73, middle 5/15, fresh 1/15, drain exception) | 2026-12-14 | method | Drain comparator; pooled update input |
| S12 | `ls tools/` this run = `study_freshness_check.py` only | 2026-12-15 | tool | Door-test absence, stated not claimed |

In-threshold tally: 12 dated source rows, all 2026-12-14 to 2026-12-15 (tool rows within 60 days; method rows within 2 years). Median/bracket arithmetic is ordinary stdlib computation on the stated rows (proven math, flagged, not counted).

## CHECK

Brief CHECK: `test -f studies/git15-seat-claim-age-distribution-wave49-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-seat-claim-age-distribution-wave49-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git15-seat-claim-age-distribution-wave49-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git15-seat-claim-age-distribution-wave49-1214.md` added by this row; the harness-injected `opencode.json` edit pre-dates this row's first command, is restored before commit and never staged.

## FILES

studies/git15-seat-claim-age-distribution-wave49-1214.md (new, this file only)
