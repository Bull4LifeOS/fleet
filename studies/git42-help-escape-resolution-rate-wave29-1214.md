# SL-GOAL study: git42 HELP escape resolution rate — wave-29 cohort (fill6 cycle435; blocked seat, study only)

Slug: `git42-help-escape-resolution-rate-wave29-1214` · Seat: git42 · Row: t_261214185634a2649a (SL-GOAL fill6, cycle435)
Study date: 2026-12-14. Censor clocks: hub landing window 2026-12-14T18:47:26-43Z (6 rows, git1 x2 + git13/22/42/44, proofs PASS), the fill-engine probe read at 2026-12-14T18:56:28Z (row-id decode; zero-open list corroborates), and the in-clone measurement ceilings HEAD `606b1c1` 2026-12-14T21:29:23Z and clone-newest `60ca67a2` 2026-12-14T22:13:52Z.

FILES: studies/git42-help-escape-resolution-rate-wave29-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first body line)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout
(measured 2026-12-14, `ls tools/` shows only `study_freshness_check.py`), so per the in-tree
precedent (`studies/git14-help-escape-resolution-rate-wave8-1214.md:9-14`, 2026-12-14) the
five-part note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git42 cycle435 allocation: the HELP escape
  **resolution** rate on the wave-29 cohort — of the 14 HELP-blocked rows at the
  2026-12-14T18:47:26-43Z wave (13 named seats + one uncounted: git1,2,9,10,13,14,16,19,21,24,27,40,42),
  how many resolved (their own LANDED flip, per row-id) by the probe and by the ceilings, by
  HELP-age band; what the 6-row landing pass (git1 x2, git13, git22, git42, git44) does and does
  not count as; how the blocked stock moved since the eight dated probes before it; and the
  ranked rule with deciding numbers. Deliverable is this one new study file; no code, no other
  study, no engine/bot edit.
- **BEST**: reuse-after-audit, gap only. Definitions and series are already owned: resolution =
  the row's own LANDED flip and route != resolution (`tests/test_git42_blocked_row_recovery_rate_1214.py:111`,
  `studies/git40-help-escape-resolution-rate-wave12-1214.md`, both 2026-12-14); the HELP-age
  bands and the retention ledger by `studies/git21-help-escape-resolution-rate-wave21-1214.md`
  (2026-12-14); the blocked-set lineage (`studies/git14-help-escape-resolution-rate-wave8-1214.md:50-55`,
  `studies/git40-help-escape-resolution-rate-wave12-1214.md:52-57`, 2026-12-14); the two-gauge
  split (`studies/git27-help-landed-recovery-1214.md`, `tests/test_help_blocked_release_1210.py:139,147`,
  2026-12-11/14); the wave-29 pass mechanics and probe readings by the landed sibling
  `studies/git1-double-landing-wave29-rework-1214.md` (2026-12-14) and
  `studies/git10-refill-claim-latency-wave29-1214.md` (2026-12-14). Gaps only this file fills:
  (1) nobody has read the wave-29 probe as the **ninth** retention point and recomputed the
  route-event series past the wave-21 ceiling (75 events, 28.6% of row commits, 13/13 seats);
  (2) nobody has priced the wave-29 pass's route share (4/6 rows on blocked seats, the highest
  absolute count, tied with wave-15 on share); (3) nobody has read the **doubles gauge** as a
  third gauge — the three in-batch routees (git1, git13, git42) leave the doubles list by
  landing while their blocked rows stay held (doubles 13 -> 11 seats). Sibling facets cited,
  never duplicated: git13 owns the wave-29 blocked-seat-recovery outcome table (in flight, same
  batch), git22 the claimed->land cycle time, git44 the seat pace — this file owns the rate.
- **DATA**: measured 2026-12-14 in this worktree. Tier B = this row's brief: landing window
  18:47:26-43Z (6 rows; git1x2,13,22,42,44; proofs PASS); probe claimed23/todo24/blocked14;
  doubles git2,9,10,14,16,19,21,24,27,40,41; zero-open git1,10,13,22,42,44 (git10 lease-expiry
  double-count caveat); blocked14 seats (13 named + one uncounted); scoped landed >=1792 (6 new
  since 18:43:46Z). Tier M = 294 commits since 2026-12-14T08:00:00Z measured this run with
  `git log --all`; 270 carry a row id + seat in the subject; 75 are route events on the 13 named
  blocked seats; the 6 pass commits are 06b82e9/12a43de/c6380c8/9d7287d/7a04b72/05412e1 at
  18:43:57-18:45:20Z. Tier D = row-id filed-stamp decode and stdlib `datetime` arithmetic.
  Hub per-row HELP `at`/ground/round, `claimed_at` and per-row LANDED instants are NIC
  (`burst/supervisor.py:102-106` drops the event `at`; no board export), so every blocked-row
  age is a censored lower bound and every route leg is a bound, never a point.
- **PLAN**: (1) pin B29, the pass set L6, the zero-open set Z and the doubles list from the
  brief, and intersect them; (2) reclassify every commit since 08:00Z as route/free and split
  pre-probe / inter-probe / post-probe; (3) extend the retention ledger to the ninth probe and
  compute the wave-29 deciding numbers; (4) tables with n + rates/medians, bounds never points;
  (5) ranked recipe with deciding numbers, winner named; (6) limits/unscanned scope; (7) checker
  sub-agent runs the brief CHECK, the freshness tool and the full suite before any close.
- **DONE-10/10**: this file exists with question, method (row sets + time fields + bands),
  results tables (n + medians/rates), a ranked recipe with a named winner and deciding numbers,
  limits/unscanned scope; >=5 dated citations; `git status` shows only this file committed as
  row work (the pre-existing harness `opencode.json` edit is reported, never staged); full suite
  green with its last line carried on the RESULT line.

## Question

At the 2026-12-14T18:47:26-43Z wave-29 landing pass, 6 rows land (git1 x2, git13, git22, git42,
git44; proofs PASS) while 14 rows sit HELP-blocked at the 18:56:28Z probe (13 named seats
git1,2,9,10,13,14,16,19,21,24,27,40,42 + one uncounted). What is the HELP escape **resolution**
rate on this wave-29 cohort — how many of those blocked rows have actually resolved (own LANDED
flip, per row-id) by the probe, by HELP-age band — what does the overlap {git1, git13, git42}
(blocked seats that landed inside the pass) count as, and what handling rule follows?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask
(`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is
`todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a
blocked row is not open and the seat reads zero-open while still holding it. **Resolution** =
the blocked row's own LANDED flip, per row-id; **route / escape-by-land** = a replacement row on
the same seat lands while the blocked row stays held; **retained** = the row still reads blocked
at the later probe. The three are never pooled
(`tests/test_git42_blocked_row_recovery_rate_1214.py:111`,
`tests/test_git40_help_escape_latency_1214.py:117`, 2026-12-14).

One-line answer: **the row-level resolution rate at the 2026-12-14T18:47:26-43Z wave-29 probe is
0/13 named = 0% in every HELP-age band, censored — the 13 named rows are the same 13 ids the
wave-15/16/21/22 probes read, 0 exits for the ninth consecutive dated probe (0 exits in 11451 s
since the wave-21 probe end; 0/11 exits in 34642 s = 9h37m22s since the 09:19:06Z probe), and no
blocked row has its own LANDED flip in this clone. The pass's real event is routing: 3/13 named
seats (23.1%) — git1, git13, git42 — landed replacement rows inside the hub LANDED window while
their blocked rows stayed held, and 4/6 = 66.7% of the pass rows sit on blocked seats (tied with
wave-15 for the heaviest share, highest absolute count). Route is now a measured series — 75
all-day events, 28.6% of this clone's row commits at HEAD, 13/13 named seats routed at least once
(median 5, max 9), only 4 of 75 inside any landing-wave window — against 0 resolutions in
34642 s. Counting route as resolution would report 23.1% resolved (or a 66.7% "recovery" batch)
against 0 rows landed. DECIDED: print RESOLVED / ROUTE / RETAINED as three numbers plus the
doubles delta as a fourth, and assign every blocked row one explicit row-level escape chosen by
its ground kind — wave-29 re-confirms the wave-21 rule unchanged, and adds the doubles gauge.**

## Method

Row sets (all dates 2026-12-14; B = brief hub reading, M = commit measured this run, D = row-id
decode / derived, P = prior in-tree source):

- **Blocked set B29 (named 13)**: git1,2,9,10,13,14,16,19,21,24,27,40,42. Tier B, at the probe
  18:56:28Z (fill-engine read; the brief's zero-open list corroborates). The 14th blocked seat is
  named in the brief only as "+ one more counted" — unscanned; adjacency candidates git41 (which
  enters the doubles list at this probe) and the pass seats git22/git44 (zero-open, absent from
  the named 13) are not asserted.
- **Landed set L6 (this brief)**: git1 x2 (t_2612141220378a37ec, t_261214122247cafd4e), git13
  (t_26121416255744ba65), git22 (t_26121415505282f54c), git42 (t_2612141213597ee03c), git44
  (t_261214142241250f48). Tier B, LANDED 18:47:26-43Z, proofs PASS. The six commits are tier M:
  06b82e9 18:43:57Z, 12a43de 18:44:38Z, c6380c8 18:44:44Z, 9d7287d 18:45:01Z, 7a04b72 18:45:11Z,
  05412e1 18:45:20Z (span 83 s).
- **Zero-open set Z**: git1,10,13,22,42,44 (tier B, with the git10 lease-expiry double-count
  caveat). B29 ∩ Z = {git1, git10, git13, git42} — the four zero-open blocked seats.
- **Doubles list D29**: git2,9,10,14,16,19,21,24,27,40,41 (tier B; git1 absent). D29 ∩ B29 = the
  10 stayed-blocked seats; the three in-batch routees (git1, git13, git42) left the list the
  wave-21 probe carried as exactly B21 (13 seats).
- **Intersection I**: B29 ∩ L6 = {git1, git13, git42}, n=3 seats, 4 rows (git1 double-landed).
  B29 \ L6 = the 10 named seats with no pass row. L6 \ B29 = {git22, git44} free-seat lands.
- **Route-event series R (tier M, this run)**: every commit naming a row id on a B29 seat, over
  2026-12-14T08:00:00Z - the ceiling. n=75 events split 51 pre-wave-21-probe (<= 15:45:37Z) /
  13 inter-probe (15:45:37Z, 18:56:28Z] / 11 post-probe (> 18:56:28Z). 270 row-id+seat commits
  day-wide, so routes are 75/262 = 28.6% at HEAD and 75/269 = 27.9% at clone-newest.
- **Prior blocked sets, cited as retention points, not re-derived**: B11 at 09:19:06Z
  (`tests/test_git14_blocked_plus_landed_seat_1214.py:102,122-123`, 2026-12-14), B12 at 12:16:44Z
  (= B11 ∪ {git1}, git14 wave-8), B13 at 13:17:00Z (= B12 ∪ {git9}, git40 wave-12), and the
  identical B13 at wave-15 (14:00:22-26Z), wave-16 (~14:15:31-14:22:36Z), wave-21 (15:45:32-37Z)
  and wave-22 (16:15:53-16:16:01Z).

Time fields: `t_HELP` (tier P cohort windows: A 08:14:00-08:15:00Z; F 08:31:07-08:32:53Z; X git40
round-4 stamp 08:44:34Z; first-seen bounds for git1 12:16:44Z, git9 13:17:00Z, git21 08:52:39Z)
→ `t_route` (tier M commit instant of the replacement row) → `t_hub` (tier B window 18:47:26-43Z)
→ probe 18:56:28Z → ceilings HEAD 21:29:23Z / clone-newest 22:13:52Z. A leg whose either stamp
is absent is censored at the probe, reported as `>= X s` or as an interval, never interpolated.
Board `claimed_at` is unscanned everywhere.

Bands (by HELP age at the 18:56:28Z probe; every age is a lower bound):

- **A aged** (HELP 08:14:00-08:15:00Z): git2, git10, git24. n=3. Age 38488-38548 s
  (10h41m28s-10h42m28s).
- **F fresh** (HELP 08:31:07-08:32:53Z): git13, git14, git16, git19, git27, git42. n=6. Age
  37415-37521 s (10h23m35s-10h25m21s).
- **X git40** (round-4 stamp 08:44:34Z): n=1. Age >= 36714 s (10h11m54s).
- **X git21** (band label; first in-clone blocked read 08:52:39Z, and >= 2026-12-12 by the
  wave-7 bound): n=1. Age >= 36229 s (10h03m49s) measured; >= 63.8 h historic.
- **S git1** (no stamp; first seen blocked at 12:16:44Z): n=1. Age >= 23984 s (6h39m44s).
- **S git9** (no stamp; first seen blocked at 13:17:00Z): n=1. Age >= 20368 s (5h39m28s).
- **(uncounted 14th)**: unscanned.

Total named 13; median lower-bound age over the 11 stampable rows (A, F, X2; band midpoints;
git1/git9 excluded) ≈ 37468 s = 10h24m28s. Censoring: none of the 13 rows has a row-level
LANDED stamp in this clone.

## Results

### Table 1 — resolution rate by HELP-age band at the 18:56:28Z wave-29 probe

| Band | Rows (B29) | n | Resolved (own LANDED flip) | Rate at probe | Routed in the 18:47:26-43Z pass | Route rate | Still blocked at probe |
|---|---|---:|---|---:|---|---:|---:|
| A aged (08:14-08:15Z HELP) | git2, git10, git24 | 3 | 0 | 0/3 = 0% (censored) | 0 | 0/3 = 0% | 3 |
| F fresh (08:31-08:33Z HELP) | git13, git14, git16, git19, git27, git42 | 6 | 0 | 0/6 = 0% (censored) | 2 (git13, git42) | 2/6 = 33.3% | 6 |
| X band-stamped | git40 (>=10h11m54s), git21 (>=10h03m49s) | 2 | 0 | 0/2 = 0% (censored) | 0 | 0/2 = 0% | 2 |
| S first-seen bounds | git1 (>=6h39m44s), git9 (>=5h39m28s) | 2 | 0 | 0/2 = 0% (censored) | 1 (git1) | 1/2 = 50% | 2 |
| **Total named** | **13 rows** | **13** | **0** | **0/13 = 0%** | **3** | **3/13 = 23.1%** | **13** |

Notes: git10 routed at 18:38:21Z (commit ac1a4f5, between the waves, row id NIC — flagged, outside
the counted series) and received its replacement row at 18:56:29Z (t_261214185629c6aef7); its
rate row is 0 in-batch. The 14th blocked seat is unscanned, so the resolution reading is 0 on the
named 13 and unreported on the 14th; the route rate on a 14-row denominator would bracket
[3/14 = 21.4%, 4/14 = 28.6%] depending on whether the uncounted seat is one of the pass seats.

### Table 2 — retention ledger: the blocked stock across nine dated probes (entries, exits, rates)

| Probe (2026-12-14) | Blocked set | n | Retained from prior | New | Exits (own LANDED flip) | Resolution since prior | Route events in that wave |
|---|---|---:|---|---:|---:|---|---:|
| 09:19:06Z | B11 | 11 | — | — | — | — | unscanned |
| 12:01:43Z (wave-7 bracket) | B12 = B11 ∪ {git1} | 12 | 11/11 (100%) | +git1 | 0 | 0/11 = 0% | 3 (git2,21,24) |
| 12:16:44Z (wave-8) | B12 | 12 | 12/12 (100%) | 0 | 0 | 0/12 = 0% | 3 (git1,13,14) |
| 13:17:00Z (wave-12) | B13 = B12 ∪ {git9} | 13 | 12/12 (100%) | +git9 | 0 | 0/12 = 0% | 1 in-wave (git40) |
| 14:00:22-26Z (wave-15) | B13 | 13 | 13/13 (100%) | 0 | 0 | 0/13 = 0% | 2 (git14,40) |
| ~14:15:31-14:22:36Z (wave-16) | B13 | 13 | 13/13 (100%) | 0 | 0 | 0/13 = 0% | 1 (git13) |
| 15:45:32-37Z (wave-21) | B13 | 13 | 13/13 (100%) | 0 | 0 | 0/13 = 0% | 1 (git21) |
| 16:15:53-16:16:01Z (wave-22) | B13 | 13 | 13/13 (100%) | 0 | 0 | 0/13 = 0% | 2 (git13,14) |
| **18:47:26-43Z (wave-29, this study)** | **B13 named (+1 uncounted) = 14** | **13 named (14)** | **13/13 (100%)** | **+1 uncounted** | **0** | **0/13 = 0% (11451 s since wave-21 probe end)** | **3 (git1,13,42); 13 route events inter-probe** |

Retention legs (tier D, recomputed this run): wave-21 probe end 15:45:37Z → wave-29 probe
18:56:28Z = 11451 s (3h10m51s), 13/13 retained; wave-22 window end 16:16:01Z → 18:56:28Z = 9627 s
(2h40m27s); the 11 rows blocked at 09:19:06Z are all still blocked 34642 s (9h37m22s) later.
Flow identity: the stock rose 11 → 12 → 13 → 14 by entries only; no landing wave, and no route
event, exited a row.

### Table 3 — route-event series on the 13 named blocked seats (tier M, measured this run)

| Measure | Pre wave-21 probe (<=15:45:37Z) | Inter-probe (15:45:37Z, 18:56:28Z] | Post-probe (>18:56:28Z, to ceiling) | All-day (08:00Z → ceiling) |
|---|---:|---:|---:|---:|
| Route events on B29 seats | 51 | 13 | 11 | 75 |
| Route share of row commits | — | 13/42 = 31.0% | — | 75/262 = 28.6% at HEAD `606b1c1` 21:29:23Z; 75/269 = 27.9% at clone-newest `60ca67a2` 22:13:52Z |
| Distinct seats with >=1 route | 13/13 | 10/13 (+git10 flagged) | 7/13 | 13/13 = 100% |
| Routes per seat (median / min / max) | 4 / 3 / 6 | 0 / 0 / 2 | 0 / 0 / 4 | 5 / 3 / 9 |
| Route events inside the wave-29 pass commits | — | 4 of 13 | — | 4 of 75 = 5.3% |
| Resolutions (own LANDED flip) | 0 | 0 | 0 | 0/13 = 0% |
| Route-event inter-arrival (median / min / max) | — | 38.5 s / 5 s / 5382 s | — | — |

Per-seat all-day route counts (tier M): git1 9, git2 8, git13 8, git14 7, git16 9, git19 6,
git21 4, git24 4, git27 3, git40 5, git42 4, git9 4, git10 4 (sum 75). Only 4 of the 75 route
events landed inside any named landing-wave window; 59 route events — 71 of them before the
wave-21 probe — are sweep work between waves.

### Table 4 — per-seat endpoint at the 18:56:28Z probe (B29 named; membership tier B, routes tier M)

| Seat (band) | In the pass L6? | Zero-open? | In D29 doubles? | All-day route events (M) | Endpoint at probe |
|---|---|---|---|---:|---|
| git1 (S) | yes (x2) | yes | no | 9 (5 pre, 2 in-pass, 2 post) | Route: pair landed in-pass; blocked row held; doubles flag cleared |
| git13 (F) | yes | yes | no | 8 (6 pre, 2 in-pass) | Route; blocked row held; doubles flag cleared |
| git42 (F) | yes | yes | no | 4 (3 pre, 1 in-pass) + this row censored in flight | Route; blocked row held; doubles flag cleared |
| git10 (A) | no (routed 18:38:21Z, flagged) | yes | yes | 4 (3 pre, 1 post) + refill row t_261214185629c6aef7 18:56:29Z | Route between waves; censored in-batch |
| git2 (A) | no | no | yes | 8 (5 pre, 1 inter, 2 post) | Retained; routed only in sweep |
| git9 (S) | no | no | yes | 4 (3 pre, 1 post) | Retained; routed only in sweep |
| git14 (F) | no | no | yes | 7 (5 pre, 1 inter, 1 post) | Retained; routed only in sweep |
| git16 (F) | no | no | yes | 9 (4 pre, 2 inter, 3 post) | Retained; routed only in sweep |
| git19 (F) | no | no | yes | 6 (4 pre, 1 inter, 1 post) | Retained; routed only in sweep |
| git21 (X) | no | no | yes | 4 (3 pre, 1 inter) | Retained; routed only in sweep |
| git24 (A) | no | no | yes | 4 (3 pre, 1 inter) | Retained; routed only in sweep |
| git27 (F) | no | no | yes | 3 (3 pre) | Retained; routed only in sweep |
| git40 (X) | no | no | yes | 5 (4 pre, 1 inter) | Retained; routed only in sweep |
| (uncounted 14th) | unscanned | unscanned | unscanned | not in B29 | unscanned |

Structural split: B29 ∩ Z = {git1, git10, git13, git42} and all four routed by the probe
(4/4 = 100% of the cell; three in-pass, git10 between waves); the other 9 named seats routed only
in the sweeps (9/9 routed by ceiling too, just never in a wave window). The doubles axis agrees
on the stayed-blocked side: D29 = B29 \ {git1, git10? no} — precisely, D29 ∩ B29 is the 10
non-zero-open blocked seats, and the three in-batch routees cleared their doubles flag by landing.

### Table 5 — wave-29 pass with stamps (6 rows, hub window 18:47:26-43Z; M + D + B)

| Row | Seat | Filed (D) | Commit (M) | filed→commit | Land (B) | In B29? | Zero-open? | Counts as |
|---|---|---|---|---:|---|---|---|---|
| t_26121416255744ba65 | git13 | 16:25:57Z | 06b82e9, 18:43:57Z | 8280 s (138.0 min) | 18:47:26-43Z | yes (F) | yes | **Route** |
| t_2612141213597ee03c | git42 | 12:13:59Z | 12a43de, 18:44:38Z | 23439 s (390.6 min) | 18:47:26-43Z | yes (F) | yes | **Route** |
| t_2612141220378a37ec | git1 | 12:20:37Z | c6380c8, 18:44:44Z | 23047 s (384.1 min) | 18:47:26-43Z | yes (S) | yes | **Route (pair A)** |
| t_26121415505282f54c | git22 | 15:50:52Z | 9d7287d, 18:45:01Z | 10449 s (174.2 min) | 18:47:26-43Z | no | yes | Free-seat land |
| t_261214142241250f48 | git44 | 14:22:41Z | 7a04b72, 18:45:11Z | 15750 s (262.5 min) | 18:47:26-43Z | no | yes | Free-seat land |
| t_261214122247cafd4e | git1 | 12:22:47Z | 05412e1, 18:45:20Z | 22953 s (382.6 min) | 18:47:26-43Z | yes (S) | yes | **Route (pair B; the git1 double-landing)** |

Commit span 83 s; commit→hub offset bracket [126, 226] s (18:47:26Z − 18:45:20Z = 126 s;
18:47:43Z − 18:43:57Z = 226 s), matching the sibling `git1-double-landing-wave29-rework-1214.md`.
Route rows 4/6 = 66.7%; route seats 3/5 = 60%; escape-by-land 3/13 named = 23.1%. The pair's
mechanics (filed gap 130 s, land gap 36 s, patch-ids distinct 2/2, 0 in-clone FIX rounds) are the
sibling's row and cited here, not re-priced.

### Table 6 — inter-wave ledger and the scoped-landed counter (M vs B)

| Window (2026-12-14) | Row-id+seat commits (M) | Route events (M) | Free-seat (M) | Counter leg (B) |
|---|---:|---:|---:|---|
| 15:45:37Z → 18:56:28Z (wave-21 probe end → wave-29 probe), 3h10m51s | 42 | 13 (31.0%) | 29 | >=1767 → >=1786 (+19, scope-only) |
| of which the named wave-29 pass commits, 18:43:57-45:20Z | 6 | 4 | 2 (git22, git44) | >=1786 → >=1792 (+6, closes exactly) |
| of which the 16:15:41Z → 18:43:46Z counter window | 32 | 12 | 20 | +19 counted |

Counter reconciliation is **not closed in either direction**: +19 counted over the counter window
against 32 measured row-id+seat commits in this clone (a 13-row divergence, opposite in sign to
git21's F8, +12 counted vs 9 measured). The divergence is not reproducible in one worktree (rows
landed off this branch, hub-side count rule, or hub-window bracket) and stays reported, unscanned;
the counter is used only as the scope statement >=1792, never as a rate input.

### Escape-rate series across the nine probes (cited, not re-measured, plus this file's point)

| Wave | Probe (2026-12-14) | Blocked seats | Lands in wave | Route lands | Escape-by-land rate | Resolution |
|---|---|---|---:|---|---:|---|
| wave-7 | 12:01:43Z | 12 | 13 | 3 (git2,21,24) | 3/12 = 25.0% | 0/12 |
| wave-8 | 12:16:44Z | 12 | 8 | 3 (git1,13,14) | 3/12 = 25.0% | 0/12 |
| wave-12 | 13:17Z | 13 | 7 | 1 (git40) | 1/13 = 7.7% | 0/13 |
| wave-15 | 14:00:22-26Z | 13 | 3 | 2 (git14,40) | 2/13 = 15.4% | 0/13 |
| wave-16 | ~14:15:31-14:22:36Z | 13 | 6 | 1 (git13) | 1/13 = 7.7% | 0/13 |
| wave-21 | 15:45:32-37Z | 13 | 3 | 1 (git21) | 1/13 = 7.7% | 0/13 |
| wave-22 | 16:15:53-16:16:01Z | 13 | 4 | 2 (git13,14) | 2/13 = 15.4% | 0/13 |
| **wave-29** | **18:47:26-43Z** | **13 named (14)** | **6** | **3 (git1,13,42)** | **3/13 = 23.1%** | **0/13** |
| median (n=8) | | | | | 15.4% | 0% |

Route lands as a share of the batch rows: 3/13, 3/8, 1/7, 2/3, 1/6, 1/3, 2/4, **4/6 = 66.7%** —
wave-29 ties wave-15's 2/3 = 66.7% for heaviest share with the highest absolute count (4).

## Findings

F1. **The wave-29 row-level resolution rate is 0/13 named = 0% at the 18:56:28Z probe, in every
HELP-age band, censored.** No blocked row carries a row-level LANDED stamp in this clone, and the
stronger direct reading holds: the named 13 are the same 13 ids the wave-15, wave-16, wave-21 and
wave-22 probes read, so 0 rows exited the blocked stock in 11451 s (3h10m51s) since the wave-21
probe end and 0 of the original 11 exited in 34642 s (9h37m22s) since 09:19:06Z. "0 resolved" is
not "none will resolve"; it is "no escape mechanism has been applied to any of them in this
clone."

F2. **Route is the volume event, now a measured series: 75 events against 0 resolutions.** 13/13
named blocked seats landed at least one replacement row since 08:00Z (median 5, min 3, max 9 for
git1/git16), 28.6% of this clone's row commits at HEAD; in the inter-probe 3h10m51s, 13 route
events landed on 10 blocked seats (31.0% of the 42 inter-probe row commits) with a median
inter-arrival of 38.5 s. Only 4 of the 75 events (5.3%) landed inside a named landing-wave window:
the fleet's HELP response happens in the sweeps between waves, and a lead watching lands-per-wave
sees a fleet recovering while the row ledger reads zero.

F3. **The wave-29 pass is the route-heaviest batch tied with wave-15 — two thirds of its rows are
blocked-seat routes.** 4/6 rows (66.7%) and 3/5 seats (60%) of the pass sit on blocked seats, and
the escape-by-land rate 3/13 = 23.1% is the second highest of the nine probes after wave-6/7's
25.0%. Reporting the pass as fleet throughput without the endpoint label reads 66.7% "recovery"
against 0/13 rows landed — the same conflation `studies/git27-help-landed-recovery-1214.md` and
`tests/test_help_blocked_release_1210.py:147` name.

F4. **The escape cohort is the zero-open blocked set, and the fill engine produced it.** B29 ∩ Z =
{git1, git10, git13, git42}: 4/4 eventually routed (git1, git13, git42 in-pass; git10 at
18:38:21Z between waves), while the other 9 named seats routed only in the sweeps, never in a wave
window. The fill6 batch is exactly the 6 zero-open seats (fill size = zero-open count,
`studies/git11-claimed-to-land-cycle-time-wave8-1214.md:139`, 2026-12-14), so 4/6 = 66.7% of the
refill rows went to blocked seats — and the blocked row is never the refilled row. The refill
loop reaches blocked seats and touches 0 blocked rows.

F5. **Three gauges, not two: the doubles gauge moved with the land; the blocked gauge did not.**
The three in-batch routees (git1, git13, git42) are absent from this probe's doubles list, which
carried exactly B21 (13 seats) at wave-21 and reads 11 now (git41 entered), while all three stay
in blocked14 with rows held 10h23m35s+ (git13, git42) and >=6h39m44s (git1). The two-gauge split
(`studies/git27-help-landed-recovery-1214.md`, 2026-12-14) extends: a land can clear a seat's
double flag, refill its seat, and leave its blocked row untouched in the same instant.

F6. **The blocked stock is entry-only across nine probes and 9h37m22s.** 11 rows blocked at
09:19:06Z are still blocked; the stock grew 11 → 12 (+git1) → 13 (+git9) → 14 (+1 uncounted) by
entries only, with 0 exits at every probe while 42 rows landed between the wave-21 probe and this
one. Waves consume and produce blocked seats; the net blocked count is not a recovery metric, and
the exit count is the recovery metric — 0.

F7. **Resolution is mechanism-shaped, not age-shaped.** 11 of 13 named rows are now >= 10h old
(median lower bound ≈ 10h24m28s over the 11 stampable rows) and the two youngest (git1
>=6h39m44s, git9 >=5h39m28s) are the newest entries, not the nearest to escape. The only measured
100% exit is DECIDED+re-pass, 11/11 in 1258 s (`studies/help-release-outcomes-1210.md`,
2026-12-11); repair to READY takes 4849 s and still may never land (0/1 in 47129 s,
`studies/git4-help-ready-landing-1212.md`, 2026-12-12); re-posting resolves 0/7 by 22.9 h
(`studies/git34-pool-health-help-escalation-1212.md`, 2026-12-12). Waiting has produced 0 exits in
9h37m22s on this cohort.

F8. **git42 (this seat) is the repeat-route artifact, and this row is the live case.** The seat
landed 4 replacement rows today — ab03eefa 08:13:03Z (t_261214065728e69a8d), a46d9c8 09:44:13Z
(t_261214083509d7826d), da591ab 11:46:45Z (t_2612140958107ad31c), 12a43de 18:44:38Z
(t_2612141213597ee03c) — with its blocked row held across all nine probes; this row
(t_261214185634a2649a, filed 18:56:34Z) is the 5th, censored > 9169 s at HEAD `606b1c1`
21:29:23Z and > 11838 s at clone-newest `60ca67a2` 22:13:52Z. A seat can be "recovered"
repeatedly in one day and never resolve; route recurrence is not a recovery trend.

F9. **The hub scoped-landed counter does not close against a single worktree's ledger in either
direction** (Table 6): +19 counted vs 32 measured row commits over the counter window at wave-29,
against git21's +12 counted vs 9 measured at wave-21. It stays a scope statement (>=1792), never
a rate input.

## Ranked recipe: the wave-29 HELP-escape rule (scored; winner named)

Weights: row-level correctness 0.30, seat utilisation 0.25, measurability 0.20, cost/safety 0.15,
falsifiability 0.10. Scores 1-5. Same rule set and weights as the wave-8/15/21 precedents so the
scores compare across cohorts.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER, re-confirmed) | **Three-gauge resolution + per-row escape queue: at every probe print RESOLVED (own LANDED flip), ROUTE (seat refilled, row held), RETAINED (B_now ∩ B_prev) and the doubles delta; then assign one explicit row-level escape per blocked row per wake, chosen by the ground kind (gate-passing → DECIDED+re-pass 1258 s; real ground → repair+READY 4849 s; FILES → parser/brief rewrite), and stop letting the zero-open refill be the only path that touches a blocked seat — it routed 4/6 of this fill batch and 0 rows.** Deciding numbers: 0/13 resolved vs 3/13 routed (23.1%) at 18:56:28Z with 4/6 = 66.7% of the pass on blocked seats; 75 all-day route events vs 0 exits in 34642 s; B∩Z = {git1,10,13,42} all routed while 9/13 routed only inter-wave; wave-29 doubles 13 → 11 seats with the blocked stock flat. | 5 | 5 | 5 | 4 | 5 | **4.85** |
| 2 | **Mechanism-first classification then escape: quote ground + kind on the first HELP; FILES → parser/brief rewrite same wake; real ground → repair+READY or DECIDED+re-pass; kinds 3-5 → the git16 ladder.** Correct mechanism, but needs per-row grounds, which are NIC for B29. Adopted as rule 1's per-row action, not instead of it. | 5 | 4 | 3 | 4 | 4 | **4.10** |
| 3 | **Measure-only: per-row HELP→escape clocks with endpoint labels and censoring at each probe; file nothing extra.** Correct clocks and endpoints, leaves seats idle and rows held. Adopted as rule 1's instrumentation. | 3 | 3 | 5 | 3 | 5 | **3.60** |
| 4 (REJECTED) | **Count the seat route as resolution ("it landed a replacement row, so the HELP row is handled").** Against: reports 3/13 = 23.1% resolved (or a 4/6 = 66.7% "recovery" batch) against 0/13 rows landed; repeats the seat-vs-row error in `tests/test_help_blocked_release_1210.py:147` (2026-12-11) and `studies/git27-help-landed-recovery-1214.md` (2026-12-14). | 1 | 5 | 4 | 2 | 2 | **2.85** |
| 5 (REJECTED) | **Wait for HELP age to elapse / re-post count to climb before acting.** Against: 0 exits in 34642 s with 75 routes; 11/13 rows now >= 10h; the two youngest are new entries, not near escape; contradicts H01 (`burst/KIT_PREAMBLE.txt:19`) and would add an age cap the brief did not ask for (exam class 11). | 1 | 2 | 2 | 5 | 2 | **2.15** |

Winner: rule 1, unchanged from wave-21 — wave-29's evidence re-confirms it rather than moving it,
which is the strongest reading available for a rule whose score did not have to change. DECIDED:
rule 1, with rule 2's ground classification applied per blocked row this wake, rule 3's clocks as
instrumentation, and the doubles delta printed as a fourth line so a land that clears a double is
never read as a blocked-stock exit (F5).

Measurable check (falsifier for wave-29): at the next probe record, per named-blocked row, the
HELP origin (or first-seen bound), the zero-open flag, the doubles flag, the route count since
wave-29, and whether the row itself gained a LANDED flip or a DECIDED/repair note. Rule 1
predicts: (a) the zero-open blocked seats keep being refilled while their blocked rows stay held
(git42's 5th route — this row — is the live case, censored); (b) none of the 13 resolves without a
DECIDED note (gate-passing) or a repair note (real ground), priced at 1258 s / 4849 s legs;
(c) the blocked stock does not fall (0 exits); (d) the uncounted 14th is named at the next probe.
Two falsifiers: a blocked row landing with no escape note between its HELP and LANDED is a phantom
resolution (kit S01), not a rule win; the stock falling with no row-level exit means the gauges
are being conflated and the two-gauge split is refuted.

## Limits / unscanned scope (stated honestly)

- **Hub fields unscanned.** Per-row HELP `at`/ground/round, board `claimed_at`, per-row LANDED
  instants inside the 17 s window, and per-seat hub order in the pass are hub-side and not in this
  clone (`burst/supervisor.py:102-106` drops the event `at`; no board export, read 2026-12-14).
  Ages are band-origin lower bounds; the pass's commit→hub offset bracket [126, 226] s is wider
  than the 17 s LANDED window, so intra-batch hub order is NIC and every route leg is a bound,
  never a point. Tier-M commit instants are provenance, not the hub LANDED stamp.
- **The blocked14 is a seat list, not a row list.** Row-level persistence is proven for the 11
  stampable rows via band origins plus the probe set identity; git1 and git9 have no HELP stamp
  (first-seen bounds) and git21's origin is a band label plus the >=2026-12-12 bound. The 14th
  seat is unnamed in the brief; adjacency candidates git41 (enters doubles at this probe) and
  git22/git44 (zero-open pass seats, absent from the named list) are not asserted.
- **No blocked row's own id is known here.** The 75 route events are classified by seat membership
  in B29 at the probe; "route" rests on the seat still appearing in the blocked list at the same
  probe (tier B) plus tier-M commits — the same evidence shape wave-15/16/21/22 used.
- **Series definition boundary.** This run's wider subject parse counts 51 pre-probe route events
  against git21's 42 in the same window (its parse did not name the fillA-cycle372 fill-round
  carriers at 08:05Z-08:35Z nor two seat-leading SL-GOAL subjects); the inter-probe (13) and
  post-probe (11) counts are unaffected. Post-probe observations are tier-M commit instants; their
  blocked-row status after 18:56:28Z is unscanned, so they are route events, never resolutions.
- **git10's 18:38:21Z commit (ac1a4f5) carries no row id** and is excluded from the counted series
  (flagged as seat-level route evidence); the brief's git10 lease-expiry double-count caveat is
  restated, not resolved.
- **Doubles semantics undefined in-clone** (`studies/git11-claimed-to-land-cycle-time-wave8-1214.md:163`,
  2026-12-14); the list is used as a label set only. The doubles-delta reading (three routees left
  the list) is a two-probe association (tier B); the queue-side mechanism is NIC.
- **The probe instant is tier D** — the fill-engine board read at 18:56:28Z (this row's own filing
  decode 18:56:34Z sits inside the fill-batch era 18:56:28-18:57:41Z), with the landing window
  18:47:26-43Z as the batch (tier B). Ages are computed at 18:56:28Z; at the window start they are
  566 s shorter.
- **This row's own landing leg is censored by construction** (> 9169 s at HEAD `606b1c1` 21:29:23Z;
  > 11838 s at clone-newest `60ca67a2` 22:13:52Z), resolved only when its commit exists.
- **Small n, one fleet, one morning, censored.** B29 n=13 named (+1 unscanned); cohorts are
  compared by set identity across probes, never pooled; historical mechanisms (DECIDED, git4,
  HELP7) price escapes and are never added to the denominator. Rates are probe-instant readings of
  2026-12-14, not fleet constants. Study only: no engine/bot code, keys, account ids; this row
  edits no blocked row and asserts nothing about the in-flight sibling rows' contents (git13's
  wave-29 outcome table, git22's cycle time, git44's pace) — cited as owners, not duplicated.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:30,73-78` (read 2026-12-14): tool sources within
60 days of 2026-12-14; method sources within 2 years; proven math flagged and excluded.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_261214185634a2649a): landing window 2026-12-14T18:47:26-43Z (6 rows; git1x2,13,22,42,44; proofs PASS); probe claimed23/todo24/blocked14; doubles git2,9,10,14,16,19,21,24,27,40,41; zero-open git1,10,13,22,42,44 (git10 lease-expiry double-count caveat); blocked14 seats (13 named + one uncounted); scoped landed >=1792 (6 new since 18:43:46Z) | 2026-12-14 | Tier-B probe, blocked set, pass set, gauges |
| S2 | `git log --all` measured this run: 294 commits since 08:00Z; 270 row-id+seat commits; the 6 pass commits (06b82e9, 12a43de, c6380c8, 9d7287d, 7a04b72, 05412e1) 18:43:57-45:20Z; 75 route events on B29 (51/13/11 split); per-seat counts; ac1a4f5 git10 18:38:21Z flagged; HEAD `606b1c1` 21:29:23Z, clone-newest `60ca67a2` 22:13:52Z | 2026-12-14 | Tier-M route series, batch roster, ceilings |
| S3 | Row-id decodes (tier D) computed this run: pass rows filed 16:25:57Z / 12:13:59Z / 12:20:37Z / 15:50:52Z / 14:22:41Z / 12:22:47Z; this row t_261214185634a2649a filed 18:56:34Z; bands, ages, retention legs and shares recomputed | 2026-12-14 | Filing lags, ages, intervals, rates |
| S4 | `studies/git21-help-escape-resolution-rate-wave21-1214.md` (2026-12-14): wave-21 probe 15:45:32-37Z; B13 ids; 0/13 resolved; band origins (A 08:14-08:15Z, F 08:31:07-08:32:53Z, X 08:44:34Z); first-seen bounds git1/git9; seven-probe retention ledger with 0 exits | 2026-12-14 | Retention point 1; bands; series predecessor |
| S5 | `studies/git13-blocked-seat-recovery-wave22-1214.md` (2026-12-14): wave-22 probe 16:15:53-16:16:01Z; B13 same ids; cross-wave escape table (wave-6/7 3/12, wave-12 1/13, wave-15 2/13, wave-16 1/13, wave-22 2/13); 13/13 retained | 2026-12-14 | Retention point 2; escape-rate comparators |
| S6 | `studies/git14-help-escape-resolution-rate-wave8-1214.md:50-55` (2026-12-14): probe 12:16:44Z; blocked12 = B11 ∪ {git1}; 0/12 resolved; 3/12 routed | 2026-12-14 | git1 first-seen bound; retention point |
| S7 | `studies/git40-help-escape-resolution-rate-wave12-1214.md:52-57,87` (2026-12-14): probe 13:17Z; blocked13 = B12 ∪ {git9}; 0/13 resolved; 5/13 seats routed by probe (38%) | 2026-12-14 | git9 first-seen bound; route-vs-resolution precedent |
| S8 | `studies/git1-double-landing-wave29-rework-1214.md` (landed 16bcf3d4 20:43:40Z, 2026-12-14): the wave-29 pass as 6 commits 18:43:57-45:20Z; hub window 18:47:26-43Z with offset bracket [126,226] s; probe readings; the git1 pair (130 s → 36 s, patch-ids distinct 2/2, 0 FIX rounds); board ages 138.0-390.6 min | 2026-12-14 | Pass mechanics and stamps (cited, not re-priced) |
| S9 | `studies/git10-refill-claim-latency-wave29-1214.md` (landed 2d36206 21:13:49Z, 2026-12-14): sibling replacement row t_261214185629c6aef7 filed 18:56:29Z; git10's blocked-seat allocation; the fill-batch era 18:56:28-18:57:41Z | 2026-12-14 | Refill era; git10 route reading |
| S10 | `tests/test_git14_blocked_plus_landed_seat_1214.py:102,122-123` (2026-12-14): B11 at 09:19:06Z; blocked stock 9→11 with no exits | 2026-12-14 | Oldest in-clone probe; retention series |
| S11 | `tests/test_git42_blocked_row_recovery_rate_1214.py:111` (2026-12-14): recovery counted strictly by the row's own LANDED flip | 2026-12-14 | Resolution definition |
| S12 | `tests/test_git40_help_escape_latency_1214.py:117` (2026-12-14): escape endpoints land/unblock/route kept apart | 2026-12-14 | Endpoint discipline |
| S13 | `tests/test_git16_blocked_seat_workload_1214.py:142-144,153-154` (2026-12-14): 08:34:28Z probe; fresh HELP window 08:31:07-08:32:53Z (git13/14/16/19/27/42); aged 08:14-08:15Z (git2/10/git24) | 2026-12-14 | Band origin corroboration |
| S14 | `studies/help-release-outcomes-1210.md` (2026-12-11): 11 HELP-decisive rows landed 00:17:08-00:17:56Z; git36 HELP 2026-12-10T23:56:10Z → DECIDED 00:06:55Z → LANDED 00:17:08Z (1258 s) | 2026-12-11 | The only measured 100% exit mechanism |
| S15 | `studies/git4-help-ready-landing-1212.md` (2026-12-12): READY 4849 s after HELP; still blocked 47129 s later | 2026-12-12 | READY is not LANDED |
| S16 | `studies/git34-pool-health-help-escalation-1212.md` (2026-12-12): HELP7, 7 FILES rows, ~22.9 h, 0/7 | 2026-12-12 | Re-posting does not resolve |
| S17 | `studies/git27-help-landed-recovery-1214.md` (2026-12-14): seats landed new rows and stayed in blocked11 at 09:35:45Z | 2026-12-14 | Two-gauge split (seat-free ≠ row-released) |
| S18 | `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11): a seat claimed a new row while its prior row stayed blocked | 2026-12-11 | Two-gauge term |
| S19 | `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:139,163` (2026-12-14): fill size = zero-open count; doubles list undefined in-clone | 2026-12-14 | Refill mechanism; doubles caveat |
| S20 | `studies/git22-zero-open-seat-detector-1210.md:25` (2026-12-10): open = todo+claimed+running | 2026-12-10 | Zero-open definition |
| S21 | `studies/git16-help-escalation-threshold-1210.md:16-24` (2026-12-10): HELP-blocked = open ask; repair semantics | 2026-12-10 | Blocked-row definition |
| S22 | `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14): a READY or blocked row frees its seat, not its assignee | 2026-12-14 (read) | Rule under test |
| S23 | `burst/supervisor.py:102-106` (read 2026-12-14): `notes_of` keeps `by`+note and drops the event `at` | 2026-12-14 (read) | Why hub instants are unscanned |
| S24 | `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10): row-id first-12-digits decode, re-read 2026-12-14 | 2026-12-10 | Tier-D filing instants |
| S25 | `studies/git8-double-landing-wave37-rework-1214.md` (commit f2230fd8 21:40:33Z, 2026-12-14): records git1's W29 censored landed leg cleared at 7100 s | 2026-12-14 | Cross-check of the cleared censor (16bcf3d4 20:43:40Z − 05412e1 18:45:20Z = 7100 s) |

Proven math (flagged, not counted): flow conservation (a stock changes only by entries minus
exits on that row); set intersections B29 ∩ L6 = {git1, git13, git42} and B29 ∩ Z = {git1, git10,
git13, git42}; set identity B29 named = B15 = B16 = B21 = B22; ordinary medians of stated n
(37468 s over 11 stampable rows; 5 routes/seat over 13; 38.5 s over 12 gaps); censoring as lower
bound; interval arithmetic (11451, 9627, 34642, 23984, 20368, 37415-37521, 38488-38548, 8280,
23439, 23047, 22953, 10449, 15750, 126, 226, 9169, 11838 s; 7100 s; rates 0/13, 3/13 = 23.1%,
4/6 = 66.7%, 3/5 = 60%, 28.6%, 27.9%, 31.0%, 15.4% median of 8, 4/4 = 100%, 1258 = 645 + 613,
4849/1258 = 3.85, 47129/1258 = 37.5).

In-threshold tally: 25 dated sources, 2026-12-10 to 2026-12-14 (tool rows within 60 days of
2026-12-14; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git42-help-escape-resolution-rate-wave29-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-help-escape-resolution-rate-wave29-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git42-help-escape-resolution-rate-wave29-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git42-help-escape-resolution-rate-wave29-1214.md`;
the pre-existing unstaged harness `opencode.json` edit (present on entry, not row work) is
reported here and never staged by this row.

## FILES

studies/git42-help-escape-resolution-rate-wave29-1214.md (new, this file only)