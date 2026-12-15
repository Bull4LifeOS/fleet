# SL-GOAL study: git18 seat claim-age distribution at the wave-43 probe (fill15-cycle458)

Slug: `git18-seat-claim-age-distribution-wave43-1214` · Seat: git18 · This row: `t_2612142253567dea26` (SL-GOAL fill15 cycle458; row-id decode filed 2026-12-14T22:53:56Z, tier D) · Probe: hub 2026-12-14T22:47:40-48:12Z (tier B, proofs PASS), claimed13/todo22/blocked15; zero-open git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48

Study date: 2026-12-14

FILES: studies/git18-seat-claim-age-distribution-wave43-1214.md (new, only changed file)

## STUDY note (FIRST-GO, five parts, written before the first body line)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run: `ls tools/` shows only `study_freshness_check.py`, so the door test does not exist in this clone (same absence recorded by `studies/git15-seat-claim-age-distribution-wave33-1214.md:11`, `studies/git4-fix-to-landed-wave43-1214.md:21`). The note ships in-file ahead of the body, this seat's established pattern; no door pass is claimed.

- **ASKS:** One new file `studies/git18-seat-claim-age-distribution-wave43-1214.md` answering the fill15 cycle458 git18 allocation: seat claim age distribution at probe. At the wave-43 probe (hub 2026-12-14T22:47:40-48:12Z, claimed13/todo22/blocked15), how old were the claims the 15 emptied seats held, what shape does the distribution have (bands, medians, fresh/carried, filing clusters), and what should a lead do per age band - when per-row claim instants are not readable in this clone? Done-when: question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >= 5 dated citations, only this file changed, brief CHECK and full suite green.
- **BEST:** Extend, do not rebuild. The bound-not-point discipline (row age is an upper bound on claim age, never a point), the five bands keyed to board constants (IDLE_S / 30-min READY-wait / AGENT_S), the tier vocabulary, the sweep-locked law and the comparator series come from `studies/git18-seat-claim-age-distribution-wave26-1214.md` (2026-12-14), `studies/git15-seat-claim-age-distribution-wave33-1214.md` (2026-12-14) and `studies/git39-seat-claim-age-distribution-wave28-1214.md` (2026-12-14). Gap only this file fills: (1) no prior file prices the wave-43 probe's claim ages - the cycle458 siblings on main (`studies/git1-double-landing-wave43-rework-1214.md`, `studies/git4-fix-to-landed-wave43-1214.md`, both 2026-12-14) report wave-43 NIC after searching `git log --all` for `t_261214224*` row ids, which matches rows *filed* at 22:4xZ (the refill rows), not the landed rows filed 18:11-21:51Z; at HEAD `67b8b52` the 15 landing commits are reachable and dated (this run, tier M), so the emptying cohort is priced here, n=15 - the largest dated claim-age cohort in the family; (2) the wave-43 probe mix (claimed13/todo22/blocked15) read against the family's distribution series; (3) the first family probe where the 60-120 min middle band holds a third of the cohort (5/15), because the resolving batch drained eight filing fills at once.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `67b8b52` (committer 2026-12-14T19:08:21-05:00) with stdlib `datetime`/`statistics` over `git log --all` (tier M): 15 commits 22:44:21-22:45:23Z (62 s span), seats exactly the brief's zero-open list; row-id filed decodes (tier D, first 12 digits YYMMDDHHMMSS UTC). Tier B (this row's brief, 2026-12-14): hub window 22:47:40-48:12Z, claimed13/todo22/blocked15, doubles git2,9,10,13,14,16,19,24,27,34,40,42, zero-open the 15 seats, blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42, scoped landed >=1863 (15 new since 22:41:48Z). Claim instants are NIC: `burst/supervisor.py:102-106` `notes_of` drops event `at` (re-read this run), so every age is probe-minus-filed or filed->commit - a bound on claim age, never a point. Medians, bands, spans and brackets recomputed this run (tier M).
- **PLAN:** (1) confirm the slug is free and `test_study_door.py` is absent; (2) freeze the wave-43 cohort from the brief's seat list and match it to commits in `git log --all` (15 seats, one commit each, 62 s span); (3) fix boundary commits (git6 22:43:16Z context, git33 `e60fbf87` after the window) as excluded; (4) compute per-row filed->commit and age-at-probe bounds at both probe-window ends; band on the board's constants; group by filed cluster (> 5 min gap); (5) tabulate the family series W6/W7/W8/W12/W26/W33 against W43; (6) rank the lead's per-band rules with deciding numbers; (7) state limits/unscanned scope; (8) checker sub-agent runs the brief CHECK, freshness and the full suite; (9) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK `test -f studies/git18-seat-claim-age-distribution-wave43-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-seat-claim-age-distribution-wave43-1214.md) -ge 5 && python3 -m pytest -q` passes; `python3 tools/study_freshness_check.py studies/git18-seat-claim-age-distribution-wave43-1214.md --today 2026-12-14` exits 0 with no STALE line; question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope all present; claim instants labelled NIC, no invented point claim age; `git status --porcelain` shows only this studies file added (pre-existing harness `opencode.json` edit restored, never staged); full suite green with its pass count pasted.

## Question

At the wave-43 probe (hub 2026-12-14T22:47:40-48:12Z, tier B) the board reads claimed13 / todo22 / blocked15, and 15 seats read zero-open because their rows landed git in that window (proofs PASS). **How old were the claims those seats held, what shape does the claim-age distribution have at this probe (bands, medians, fresh vs carried, filing clusters), and what should a lead do per age band - when per-row claim instants are not readable in this clone?** Sub-questions: (a) what is measurable given claim instants are NIC; (b) at what ages did the emptying cohort's claims resolve; (c) does the family's shape (near-empty middle, sweep-locked resolution) hold at wave 43; (d) what sets the age a lead should chase - claim age, filing cohort, or sweep; (e) what is explicitly not measurable and must not be invented.

## Method

Row sets and time fields (all UTC; tiers: M = measured in git this run, D = row-id decode, B = brief/hub relayed, NIC = not in clone):

- **Freeze (tier M):** HEAD `67b8b52` (committer 2026-12-14T19:08:21-05:00). All git times are recomputed from git-clock committer times converted to UTC; commit times are never relabelled as hub times.
- **Wave-43 emptying cohort (primary, n=15):** exactly the 15 seats the brief names as landing at hub 22:47:40-48:12Z and reading zero-open - git1, git3, git4, git8, git10, git11, git18, git20, git21, git26, git30, git35, git39, git45, git48. Their landing commits are reachable at this freeze (tier M): one commit per seat, 22:44:21-22:45:23Z (62 s span), seats matching the brief list exactly (verified this run). This is the only cohort whose claims were still held at the probe instant and whose resolution is dated in this clone. Sibling wave-43 studies froze before this batch was reachable or searched `t_261214224*` (filed-22:4x refill ids); their NIC scoping for the landed rows is superseded by this measurement at HEAD `67b8b52`, cited gap-only in Sources.
- **Boundary context (excluded, not cohort):** git6 `c414f469` 22:43:16Z (row `t_261214181136b61a3e`, filed 18:11:36Z, age-at-probe bound 276.60 min) - 65 s before the cohort's first commit, same batch by the > 5 min rule, but seat git6 is not in the brief's zero-open list, so it is context, never a cohort member (same treatment as wave-26's git5 context row). git33 `e60fbf87` 22:48:47Z - after the probe window end, no row id in its subject, seat not zero-open at the probe; excluded.
- **Wave-43 probe pool (tier B, unscanned per-row):** the claimed13 at the probe. Per-row claim instants are NIC, so per-row ages of the claimed13 are **unscanned** - reported as not measurable, never as points or medians. Blocked15 rows / 14 seats are censored from the distribution (HELP originals, study only, cited not edited).
- **Prior-wave comparators (cited, tier M/D/B as tabulated in their studies, all 2026-12-14):** waves 6 (n=13), 7 (n=15), 8 (n=8), 12 (n=10, binning as corrected by wave-26), 26 (n=2, probe bracket), 28 (n=16, resolution basis), 33 (n=4) - the claims that left the claimed pool at those probes. Same method, same day, same board constants.
- **Time fields:** probe instant = hub window end 22:48:12Z (family convention, waves 6/8/12/33); ages also computed at window start 22:47:40Z - bands are identical at both ends this wave (32 s window). Row age at probe = probe instant minus row filed instant (tier D decode) - an upper bound on claim age, since a claim follows its row's filing. Resolution instant = the commit (tier M); hub LANDED instants are tier B and lag commits by [137, 231] s here (measured below), so age math is done on commits and the probe instant, not hub readings.
- **Bands** (keyed to the board's own constants, no new cap): Band 0: age <= 20 min (`IDLE_S` = 20*60, `burst/supervisor.py:32`); Band 1: 20-60 min (between IDLE_S and the 30-minute READY-wait default, `superleader/fleet_waiting.py:78` `waiting(..., min_minutes=30)`); Band 2: 60-120 min (one agent turn, `AGENT_S` = 60*60, `burst/supervisor.py:34`); Band 3: 120-180 min; Band 4: > 180 min. Cohort labels: **fresh** = filed in the fill immediately preceding the resolving sweep (family convention, waves 26/33); **carried** = filed in an earlier fill. Missed-sweep counts are **not** computed: READY instants are NIC, so a filed row cannot be charged with missing a sweep that ran before it was READY (stated in Limits).

## Results

### Per-row legs (measured 2026-12-14, UTC; ages at probe window end 22:48:12Z)

| Seat / row | Filed (D) | Commit (M) | Filed->commit (min) | Age at probe bound (min) | Band | Filed cluster |
|---|---|---|---:|---:|---|---|
| git39 `t_2612141843406e6f24` | 18:43:40 | `8f7f06e2` 22:44:21 | 240.68 | **244.53** | B4 >180 | 18:39-18:43Z (cycle434) |
| git21 `t_261214183944801bf3` | 18:39:44 | `ad222cf9` 22:44:29 | 244.75 | **248.47** | B4 >180 | 18:39-18:43Z (SL-PLAN r53) |
| git26 `t_26121420513581de6c` | 20:51:35 | `524167ea` 22:44:32 | 112.95 | **116.62** | B2 60-120 | 20:51:35Z (cycle446) |
| git3 `t_261214212142decc8b` | 21:21:42 | `b9fe5c2b` 22:44:34 | 82.87 | **86.50** | B2 60-120 | 21:21:39-45Z (cycle449) |
| git20 `t_261214195128f5faaf` | 19:51:28 | `ab0dc2b5` 22:44:37 | 173.15 | **176.73** | B3 120-180 | 19:51:28Z (cycle440) |
| git48 `t_261214184344301343` | 18:43:44 | `131afe7b` 22:44:39 | 240.92 | **244.47** | B4 >180 | 18:39-18:43Z (cycle434) |
| git4 `t_261214212144565908` | 21:21:44 | `161c5b3e` 22:44:44 | 83.00 | **86.47** | B2 60-120 | 21:21:39-45Z (cycle449) |
| git10 `t_2612142121456922b4` | 21:21:45 | `558cca0a` 22:44:46 | 83.02 | **86.45** | B2 60-120 | 21:21:39-45Z (cycle449) |
| git35 `t_261214184337a81b1c` | 18:43:37 | `1d51510f` 22:44:52 | 241.25 | **244.58** | B4 >180 | 18:39-18:43Z (cycle434) |
| git8 `t_261214215143ad1644` | 21:51:43 | `e50e8df3` 22:44:57 | 53.23 | **56.48** | B1 20-60 | 21:51:43Z (cycle452) |
| git18 `t_2612141811385daa06` | 18:11:38 | `12915afd` 22:45:02 | 273.40 | **276.57** | B4 >180 | 18:11:38Z (cycle431) |
| git11 `t_261214193331716cc6` | 19:33:31 | `09f624b0` 22:45:05 | 191.57 | **194.68** | B4 >180 | 19:33:31-37Z (cycle438) |
| git45 `t_2612142011549cf91a` | 20:11:54 | `c50419eb` 22:45:10 | 153.27 | **156.30** | B3 120-180 | 20:11:54Z (cycle442) |
| git30 `t_26121419333756a073` | 19:33:37 | `0dd9690a` 22:45:15 | 191.63 | **194.58** | B4 >180 | 19:33:31-37Z (cycle438) |
| git1 `t_261214212139076ba1` | 21:21:39 | `890262a3` 22:45:23 | 83.73 | **86.55** | B2 60-120 | 21:21:39-45Z (cycle449) |

**Cohort (n=15): median age-at-probe bound 176.73 min (git20), mean 166.67 min, range 56.48-276.57 min, spread 220.08 min. Filed->commit median 173.15 min, range 53.23-273.40 min.** Bands at probe: <=20 min 0/15; 20-60 min 1/15 (git8, 56.48); 60-120 min 5/15 (86.45-116.62); 120-180 min 2/15 (156.30, 176.73); >180 min 7/15 (194.58-276.57). Fresh (family convention: filed in the fill immediately preceding the resolving batch) 1/15 - git8 alone (cycle452, filed 21:51:43Z); carried 14/15. Bands are identical computed at probe window start (22:47:40Z) - the 32 s window moves no row across an edge. Commit span 62 s (22:44:21-22:45:23Z); hub window 22:47:40-48:12Z (tier B) gives a commit->hub bracket of [137, 231] s (window start minus last commit = 137 s; window end minus first commit = 231 s), inside the family's 126-212 s range (wave-33 [126, 142] s, wave-8 [136, 212] s, wave-12 [138, 205] s).

### Filing clusters: the distribution is filed-cohort-shaped

| Filed cluster (gap > 5 min splits) | Seats (n) | Filed span | Age-at-probe bounds (min) | Spread |
|---|---|---|---|---:|
| 18:11:38Z (cycle431) | git18 (1) | 0 s | 276.57 | - |
| 18:39:44-18:43:44Z (SL-PLAN r53 + cycle434) | git21, git35, git39, git48 (4) | 4 m 00 s | 244.47-248.47 | 4.00 |
| 19:33:31-37Z (cycle438) | git11, git30 (2) | 6 s | 194.58-194.68 | 0.10 |
| 19:51:28Z (cycle440) | git20 (1) | 0 s | 176.73 | - |
| 20:11:54Z (cycle442) | git45 (1) | 0 s | 156.30 | - |
| 20:51:35Z (cycle446) | git26 (1) | 0 s | 116.62 | - |
| 21:21:39-45Z (cycle449) | git1, git3, git4, git10 (4) | 6 s | 86.45-86.55 | 0.10 |
| 21:51:43Z (cycle452) | git8 (1) | 0 s | 56.48 | - |

Eight filing clusters, filed over 3 h 40 m 05 s (18:11:38-21:51:43Z), all resolved inside one 62 s commit batch. Multi-seat clusters filed seconds apart land within 0.10 min of each other at the probe (19:33Z pair, 21:21Z quad); the 18:39-18:43Z cluster's 4.00-min spread is its 4-min filing span (git21's SL-PLAN row filed 3 m 53 s before the cycle434 rows). Age separates filing cohorts, not seats (wave-33 F4, confirmed at n=15).

### The family series: wave-43 against prior probes

| Wave | Probe (2026-12-14, Z) | n | Median age bound (min) | Range (min) | Fresh share | 60-120 band |
|---|---|---:|---:|---|---:|---:|
| W6 | 11:17:00 | 13 | 143.68 | 43.37-172.95 | 5/13 (38%) | 0/13 |
| W7 | ~12:01 | 15 | 113.23 | 23.27-214.53 | 8/15 (53%) | 0/15 |
| W8 | 12:16:44 | 8 | 129.22 | 23.80-203.53 | 3/8 (38%) | 0/8 |
| W12 | 13:16:37 | 10 | 78.11 | 13.60-222.18 | 4/10 (40%) | 4/10 (corrected binning) |
| W26 | 18:00:15-18:11:38 bracket | 2 | 126.89-138.28 | 54.12-211.05 | 1/2 (50%) | 0/2 lo / 1/2 hi |
| W33 | 19:45:52 | 4 | 39.11 | 38.98-84.65 | 3/4 (75%) | 1/4 |
| **W43** | **22:48:12** | **15** | **176.73** | **56.48-276.57** | **1/15 (7%)** | **5/15 (33%)** |

W6/W7/W8/W12/W33 rows cited from `studies/git15-seat-claim-age-distribution-wave33-1214.md` (2026-12-14) with wave-12 binning as corrected by `studies/git18-seat-claim-age-distribution-wave26-1214.md` (2026-12-14); W26 from that study's bracket ends; W28 (n=16, resolution-basis median 258.18 min, fresh 0/16, `studies/git39-seat-claim-age-distribution-wave28-1214.md`, 2026-12-14) is on the filed->commit basis and is not in this at-probe table. Reading: among cohorts with n>=8, wave-43's median (176.73 min) is the highest in the series, and its fresh share (1/15) the lowest - this batch drained backlog across eight fills (18:11-21:51Z filings) rather than landing one fresh fill (wave-33: 3/4 fresh, median 39.11 min). The middle band is **not** empty here: 60-120 min holds 5/15 (the 21:21Z cycle449 quad at 86.45-86.55 plus git26 at 116.62), against 0/13, 0/15, 0/8 in W6/W7/W8. The empty-middle pattern was a property of single-fill batches; a multi-fill drain batch fills the middle with the younger fills it sweeps up.

### Probe mix and the left edge (tier B; per-row claimed13 ages unscanned)

| Quantity | Wave-43 value | Source |
|---|---|---|
| Probe window | 2026-12-14T22:47:40-48:12Z (32 s) | brief (tier B) |
| claimed / todo / blocked | 13 / 22 / 15 (claimed share 26.0%, claimed:todo 1:1.7) | brief (tier B) |
| Doubled seats | 12 (git2,9,10,13,14,16,19,24,27,34,40,42) | brief (tier B) |
| Zero-open seats | 15 (the landing seats) | brief (tier B) |
| Blocked | 15 rows / 14 seats (HELP originals, censored) | brief (tier B) |
| Dated emptying cohort | n=15, commits 22:44:21-22:45:23Z (62 s) | git log --all (tier M) |
| Commit->hub bracket | [137, 231] s | tier M vs tier B above |
| This row (git18 refill) filed | 22:53:56Z - 344 s (5.73 min) after probe window end | tier D decode |
| Per-row claimed13 ages | unscanned (claim instants NIC) | `burst/supervisor.py:102-106` |

The mix does not close (13+22+15 = 50 rows against 50 seats with 15 zero-open and 12 doubles; git10 appears in both the doubles and zero-open lists as relayed) - quoted as tier B as given, never repaired; no cohort number depends on it. The claimed pool is small at this probe because the 15 landings had just emptied their seats and the refills had not yet filed: the cycle458 refill rows filed 22:53:47-56Z (5.58-5.73 min after the window end; this row 344 s, git1 335 s, git8 340 s, git10 341 s, git4 338 s after 22:48:12Z, tier D). The youngest dated claim in the emptying cohort is 56.48 min (git8) - no <= 20 min claim resolved at this probe (0/15), and the claimed13's youngest claim is unscanned.

## Findings

**F1. The wave-43 cohort is dated and priced (n=15); the siblings' NIC was a search-pattern artifact.** Fifteen commits, 22:44:21-22:45:23Z, one per brief-named seat, are reachable at HEAD `67b8b52` (tier M, measured this run). The cycle458 siblings (`studies/git1-double-landing-wave43-rework-1214.md`, `studies/git4-fix-to-landed-wave43-1214.md`, 2026-12-14) searched for `t_261214224*` row ids - rows *filed* at 22:4xZ, i.e. the refill rows - and froze the landed cohort (filed 18:11-21:51Z) as unscanned; `studies/git11-claimed-to-land-cycle-time-wave43-1214.md` (2026-12-14) misread the hub window as 17:15Z and froze pre-batch. At-probe age bounds are therefore computable for 15/15 rows here, while per-row *claim* instants remain NIC (`burst/supervisor.py:102-106` drops `at`, re-read this run): every age is probe-minus-filed, never a claim point.

**F2. Wave-43 drained backlog: highest n>=8 median, lowest fresh share in the family.** Median bound 176.73 min (mean 166.67, range 56.48-276.57) against W6 143.68 (n=13), W7 113.23 (n=15), W8 129.22 (n=8), W33 39.11 (n=4); fresh 1/15 (git8, filed in cycle452, the last fill before the batch) against 38-75% in every prior measured cohort. Bands: >180 min 7/15, 60-120 min 5/15, 120-180 min 2/15, 20-60 min 1/15, <=20 min 0/15. This was a multi-fill drain (filings 18:11:38-21:51:43Z), not a fresh-fill landing.

**F3. The age is the filing cohort's, with cluster-tight precision.** Eight filed clusters resolve as eight age clusters; clusters filed 6 s apart (19:33:31-37Z pair, 21:21:39-45Z quad) sit within 0.10 min of each other at the probe, and the 18:39-18:43Z cluster's 4.00-min spread equals its filing span. Seat identity adds nothing: git18's own seat held the oldest bound (276.57 min, filed 18:11:38Z, cycle431) while git8 held the youngest (56.48 min) - both landed 55 s apart in the same batch.

**F4. The empty middle breaks in a drain batch.** 60-120 min holds 5/15 here (33%) against 0/13 (W6), 0/15 (W7), 0/8 (W8) - the corrected W12 exception (4/10) and W33's 1/4 were small-n; wave-43 is the first n>=8 cohort where the middle band is populated. Cause, measured: the 62 s resolving batch swept up filings spanning 3 h 40 m, so the younger fills (21:21Z quad at 86.45-86.55 min, git26 at 116.62 min) land *in* the middle band. A lead must not carry "middle-aged claims don't resolve" into a drain batch.

**F5. Resolution is still sweep-locked.** All 15 claims - bounds 56.48 to 276.57 min, spread 220.08 min - left the claimed pool inside one 62 s commit batch (hub flips inside the tier-B 32 s window). Age predicted neither order nor pass: the oldest claim (git18, 276.57) committed 41 s into the batch, the youngest (git8, 56.48) at its midpoint. Commit->hub bracket [137, 231] s is inside the family's measured range (126-212 s), so commit-clock age math needs no correction at band resolution.

**F6. The claimed pool at the probe is small and its ages are unscanned.** claimed13 (26.0% claimed share, 1:1.7 claimed:todo) because 15 seats had just emptied; refills filed 335-344 s after the window end (this row 344 s). The dated distribution above is the *emptying* cohort's resolution-age distribution; the claimed13's per-row ages at the probe are NIC and unscanned, and the mix as relayed does not close (50 rows vs 50 seats + 12 doubles - 15 zero-open). No number in F1-F5 depends on the pool mix.

## Ranked recipe: reading a claim-age distribution at a probe (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Price the distribution from the dated emptying cohort: match the brief's zero-open seats to landing commits in `git log --all`, quote age-at-probe as probe-minus-filed bounds banded on the board's constants, chase the carried band (>180 min) first, and reap never on an age threshold.** Deciding numbers: wave-43 cohort n=15 priced 15/15 (commits 22:44:21-22:45:23Z, seats = brief list exactly); median bound 176.73 min, bands >180: 7/15, 120-180: 2/15, 60-120: 5/15, 20-60: 1/15, <=20: 0/15; all 15 resolved inside one 62 s batch across a 220.08-min age spread - age ordered nothing. Search landed commits by seat, never by a filed-time row-id pattern (the `t_261214224*` miss in the cycle458 siblings). | 
| 2 | **Group ages by filed cluster (gap > 5 min or fill tag) and report cluster ages; treat seat age as filing-cohort age.** Deciding numbers: 8 clusters over 3 h 40 m of filings; multi-seat clusters filed 6 s apart land within 0.10 min at the probe (19:33Z pair 194.58/194.68; 21:21Z quad 86.45-86.55); the one 4.00-min cluster spread equals its 4-min filing span. |
| 3 | **Size the batch before applying shape expectations: if the resolving batch's filing span is hours, expect the middle band populated; the empty-middle law holds only for single-fill batches.** Deciding numbers: 60-120 min holds 0/13, 0/15, 0/8 in W6/W7/W8 single-fill landings but 5/15 (33%) at wave-43, whose batch drained filings from 18:11:38Z to 21:51:43Z in 62 s; corrected W12 (4/10) and W33 (1/4) are the small-n precedents. |
| 4 | **Quote the probe mix with its non-closure and the claimed pool's unscanned ages; use the refill lag (window end -> refill filed) as the left-edge clock, never an invented youngest claim.** Deciding numbers: claimed13/todo22/blocked15 as relayed (does not close against 50 seats + 12 doubles - 15 zero-open); refills filed 335-344 s after window end (this row 344 s); youngest *dated* resolved bound 56.48 min, <=20 min band 0/15. |
| 5 (REJECTED) | **Quote per-row claim ages, or a claimed13 age distribution, from filed ages alone.** Claim instants are NIC (`burst/supervisor.py:102-106` drops `at`, re-read this run); `superleader/status.py` `_TIME_KEYS` carries `claimed_at` as vocabulary no clone row fills. A point claim age would be invented - exam class 4. |
| 6 (REJECTED) | **Reap a claim at a fixed age cap (IDLE_S 20 min, the 30-min READY-wait, any constant) or read wave-43 as unscanned from a filed-time id search.** A 60-min cap would have reaped the 21:21Z quad (bounds 86.45-86.55 min) mid-flight before they landed normally at filed->commit 82.87-83.73 min; IDLE_S ends an idle seat with no workable row (`burst/supervisor.py:32`), not a claimed one - a new cap is exam class 11. The `t_261214224*` search priced 0/15 where seat-matching prices 15/15. |

Winner: rule 1. It is the only rule consistent with this probe's own shape (a 62 s batch resolving a 220.08-min spread; a median bound of 176.73 min with the middle band populated by the younger drained fills; cluster-tight ages) and with the family's measured series. Rule 2 fixes the unit of analysis (filing cohort, not seat); rule 3 stops the empty-middle expectation being carried into drain batches; rule 4 keeps the pool reading honest; rules 5-6 are rejected on this probe's numbers.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next probe with a named emptying cohort, (a) the cohort prices from seat-matched commits with zero rows priced by a filed-time pattern search, (b) no reap or re-route is issued on a fixed age cap for a row that then lands in its cohort's batch, and (c) the median bound and band shares are recomputed from the new batch's commits - not carried from wave-43's 176.73 min / 5-of-15-in-middle. Falsifier: a row in the 60-120 band at the next drain batch that fails to resolve inside its cohort's batch, or a carried (>180 min) claim still unresolved one batch after its cohort's batch plus the [137, 231] s hub bracket.

## Limits / unscanned scope (stated honestly)

- **Claim instants NIC in-clone.** `burst/supervisor.py:102-106` `notes_of` drops event `at` (re-read this run); no board export in this clone. Every age is probe-minus-filed or filed->commit - a bound on claim age. The claimed13 pool's per-row ages, claim->commit legs, and SEEN/READY instants are unscanned.
- **Dated cohort is the emptying cohort only (n=15).** The distribution priced here is the resolution-age distribution of the claims that left the pool at the probe, not the ages of the 13 claims still held. Missed-sweep counts are not computed: sweeps are defined on READY rows and READY instants are NIC, so fresh/carried uses the family filing-fill convention (fresh = filed in the fill immediately preceding the resolving batch: git8 only) and is labelled as such everywhere it appears.
- **Hub order inside the window unassigned.** The 32 s hub window carries no per-row instants; the [137, 231] s bracket is cohort-level. Commit order is a proxy, never quoted as hub order. Bands are identical at both window ends, so the probe-instant choice moves nothing this wave.
- **Boundary commits excluded by the brief's seat list, stated not hidden.** git6 `c414f469` 22:43:16Z (22:44-batch sibling, age bound 276.60 min) and git33 `e60fbf87` 22:48:47Z (after window end, no row id in subject) are not in the brief's 15 zero-open seats; including git6 would make n=16 with median 185.65 min - quoted here so the exclusion's effect is visible, never pooled.
- **The probe mix does not close.** 13+22+15 = 50 rows vs 50 seats + 12 doubles with 15 zero-open (git10 in both doubles and zero-open as relayed). Quoted tier B as given; no cohort number depends on it.
- **One batch, one day, one probe.** Wave-43's median (176.73 min), band shares and bracket [137, 231] s are this batch's. Fresh share 1/15 rests on the filing-fill convention above. The family series (W6-W33) is same-day cited comparators, never pooled with wave-43's cells.
- **Siblings cited gap-only, not duplicated.** Cycle-time wave-43 (git11), double-landing wave-43/43b (git1/git8), FIX paths (git4), HELP escape (git10) and the other cycle458 allocations own their facets; this file's gap is the claim-age distribution at the wave-43 probe, the filing-cluster shape, and the drain-batch middle-band reading. Where sibling NIC scopings are superseded by the seat-matched measurement at HEAD `67b8b52`, that is stated with the search pattern named (F1), not silently overwritten.
- **Blocked15 cited, not edited.** The 15 blocked rows / 14 seats are HELP originals per the brief; censored from the age distribution.
- **No code changed.** This row ships one study file; the `notes_of` `at`-dropping debt is carried in ranked rule 5, not fixed here. Fleet repo only; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14).

| # | Source | Date | Class | Identifier / location | Used for |
|---|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill15 cycle458, allocation git18 seat-claim-age-distribution-wave43; row `t_2612142253567dea26`) | 2026-12-14 | tool (row brief, tier B) | Hub window 22:47:40-48:12Z, 15 seats git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48 (proofs PASS); claimed13/todo22/blocked15; doubles git2,9,10,13,14,16,19,24,27,34,40,42; blocked15/14 seats; scoped landed >=1863 (15 new since 22:41:48Z) |
| S2 | `git log --all` measured this run at HEAD `67b8b52` (committer 2026-12-14T19:08:21-05:00): cohort commits 22:44:21-22:45:23Z (`8f7f06e2` git39, `ad222cf9` git21, `524167ea` git26, `b9fe5c2b` git3, `ab0dc2b5` git20, `131afe7b` git48, `161c5b3e` git4, `558cca0a` git10, `1d51510f` git35, `e50e8df3` git8, `12915afd` git18, `09f624b0` git11, `c50419eb` git45, `0dd9690a` git30, `890262a3` git1); boundary commits `c414f469` git6 22:43:16Z, `e60fbf87` git33 22:48:47Z; batch sequence 17:00-22:45Z (22 batches) | 2026-12-14 | tool (git measurement, tier M) | Cohort match n=15, commit instants, 62 s span, boundaries, sweep context |
| S3 | Row-id decodes (tier D) this run: cohort filed 18:11:38Z (git18 `t_2612141811385daa06`) through 21:51:43Z (git8 `t_261214215143ad1644`); this row `t_2612142253567dea26` filed 22:53:56Z; cycle458 sibling refills filed 22:53:47-53Z | 2026-12-14 | tool (tier D) | Filed instants, clusters, refill lag 344 s |
| S4 | Medians/bands/brackets recomputed this run (stdlib `datetime`/`statistics`): median bound 176.73 min, mean 166.67, range 56.48-276.57; filed->commit median 173.15; bands 0/1/5/2/7; bracket [137, 231] s; bands identical at both probe ends | 2026-12-14 | tool (tier M computation) | All Results numbers |
| S5 | `burst/supervisor.py:32-38` (`IDLE_S`, `AGENT_S`, `LIST_STATUS`, `CLAIM_STATUS`) and `:102-106` (`notes_of` drops event `at`), re-read this run | 2026-12-14 | tool | Band edges; claim instants NIC proof |
| S6 | `superleader/fleet_waiting.py:78` (`waiting()` 30-minute READY-wait default); `superleader/status.py` `_TIME_KEYS` incl. `claimed_at` (vocabulary only) | 2026-12-14 | tool | Band edge context; defined-but-absent claim field |
| S7 | `studies/git15-seat-claim-age-distribution-wave33-1214.md` (wave-33 n=4 median 39.11, fresh 3/4, family table W6/W7/W8/W12, bracket [126, 142] s, filing-cohort discipline) | 2026-12-14 | method | Direct predecessor, comparator series, band design |
| S8 | `studies/git18-seat-claim-age-distribution-wave26-1214.md` (wave-26 n=2 bracket median 126.89-138.28, wave-12 binning correction C1, probe-mix table, metronome) | 2026-12-14 | method | Comparator, corrected W12 bands, bracket discipline |
| S9 | `studies/git39-seat-claim-age-distribution-wave28-1214.md` (wave-28 n=16 resolution median 258.18 min, fresh 0/16, probe claimed20/todo26/blocked13) | 2026-12-14 | method | Resolution-basis comparator (not pooled with at-probe table) |
| S10 | Cycle458 sibling wave-43 studies on main: `studies/git1-double-landing-wave43-rework-1214.md` (NIC scoping, `t_261214224*` search), `studies/git4-fix-to-landed-wave43-1214.md` (wave-43 tier-B cohort, NIC 15/15 at its freeze), `studies/git11-claimed-to-land-cycle-time-wave43-1214.md` (17:15Z window reading, pre-batch freeze) | 2026-12-14 | tool (peer studies) | Sibling NIC claims superseded by S2 seat-matching; facets not duplicated |
| S11 | `git log --all` re-read this run: the two unlanded 06:56Z-fill rows (`t_261214065620e3ecc9`, `t_2612140656397dfc60`, carried from wave-26/33 studies) still carry 0 landing hits; `ls tools/` = `study_freshness_check.py` only | 2026-12-14 | tool | Right-edge context; door-test absence |

In-threshold tally: 11 dated source rows, all 2026-12-14 (tool rows within 60 days; method rows within 2 years). Median/bracket arithmetic is ordinary stdlib computation on the stated rows (proven math, flagged, not counted).

## CHECK

Brief CHECK: `test -f studies/git18-seat-claim-age-distribution-wave43-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-seat-claim-age-distribution-wave43-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git18-seat-claim-age-distribution-wave43-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git18-seat-claim-age-distribution-wave43-1214.md` added by this row; the harness-injected `opencode.json` edit pre-dates this row's first command, is restored before commit and never staged.

## FILES

studies/git18-seat-claim-age-distribution-wave43-1214.md (new, this file only)
