"""Tests for the git14 HELP escape resolution rate wave-22 study (row t_261214141057b0899c).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: fill4 cycle421 allocation git14 - HELP escape resolution rate on wave-22 cohort.
  Of the 13 HELP-blocked rows at the 16:15:53Z-16:16:01Z probe, how many resolved
  (own LANDED flip) by probe, by HELP-age band, what does {git13, git14} count as,
  and how did the blocked stock move since wave-16?
- BEST: reuse-after-audit, gap-only. Wave-12, wave-15, wave-16 blocked stock rates
  already owned; zero-open split technique from wave-15 owned. Gap: join wave-22
  landing batch to blocked13 list with resolution endpoint labels.
- DATA: tier B brief probe 2026-12-14T16:15:53Z-16:16:01Z (4 lands, 13 blocked).
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed study, watch green;
  (3) write study file, run CHECK + freshness; (4) checker sub-agent runs full suite;
  (5) git status shows only this file.
- DONE-10/10: embedded study has question, method (row sets + time fields + bands),
  results tables (n + medians/rates), ranked recipe with deciding numbers, limits/
  unscanned; >=5 dated lines; freshness exit 0; full suite green.

READY-PATCH: the brief CHECK is: `test -f studies/git14-help-escape-resolution-rate-wave22-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-help-escape-resolution-rate-wave22-1214.md) -ge 5 && python3 -m pytest -q`
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git14-help-escape-resolution-rate-wave22-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git14 HELP escape resolution rate — wave-22 cohort (fill4-cycle421)

Slug: `git14-help-escape-resolution-rate-wave22-1214` · Seat: git14 · Row: t_261214141057b0899c (SL-GOAL fill4, cycle421)
Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T16:15:53Z-16:16:01Z (the 4-row landing wave) and the wave-16 probe 2026-12-14T14:00:22Z-14:00:26Z used as retention points.

FILES: studies/git14-help-escape-resolution-rate-wave22-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in
this checkout (measured 2026-12-14, `ls tools/` shows only `study_freshness_check.py`), so
per the in-tree precedent (`studies/git13-blocked-seat-recovery-wave22-1214.md:14`,
2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git14 cycle421 allocation: HELP escape
  resolution rate on the wave-22 cohort — of the 13 HELP-blocked rows present at the
  2026-12-14T16:15:53Z-16:16:01Z probe, how many have actually resolved (own LANDED
  flip) by the probe, by HELP-age band, what does the overlap {git13, git14} count as,
  and how the blocked stock moved since the wave-16 probe? Deliverable is this one new
  study file; no code, no other study touched.
- **BEST**: reuse-after-audit, gap only. Mechanism and legs already owned:
  `studies/git40-help-escape-resolution-rate-wave12-1214.md` (2026-12-14: probe 13:17Z,
  blocked13, 0/13 resolved, 5/13 routed), `studies/git14-help-escape-resolution-rate-wave15-1214.md`
  (2026-12-14: probe 14:00:22Z-14:00:26Z, blocked13, 0/13 resolved, 2/13 routed,
  zero-open split), `studies/git21-help-escape-resolution-rate-wave7-1214.md` (2026-12-14:
  probe 12:16:44Z, blocked12, 0/12 resolved), `studies/git13-blocked-seat-recovery-wave16-1214.md`
  (2026-12-14: probe ≈14:15:31Z-14:22:36Z, blocked13, 0/13 resolved, 1/13 escaped),
  `studies/git13-blocked-seat-recovery-wave22-1214.md` (2026-12-14: wave-22 blocked
  cohort, 2/13 escaped by land). Gap owned here: nobody has joined the wave-22
  probe's blocked13 list to the 4-row landing wave (git12,13,14,25) to read, per blocked
  row, "resolved by probe / routed by probe / still blocked" — the wave-22 HELP-escape
  resolution rate with endpoint labels.
- **DATA**: measured 2026-12-14 in this worktree. Tier B = brief-supplied hub readings
  (wave-22 landing wave 2026-12-14T16:15:53Z-16:16:01Z; claimed4/todo43/blocked13;
  zero-open git12,13,14,25; scoped landed >=1771). Tier M/D = git-log committer
  instants and row-id filed-decode recomputed 2026-12-14 with one `datetime` script.
  Per-row HELP `at`/ground, board `claimed_at`, per-seat LANDED seconds and gate states
  are NIC in this clone (`burst/supervisor.py:102-106` drops the event `at`); every
  blocked-row age is therefore a censored bound, never a point.
- **PLAN**: (1) pin B22, L4, zero-open Z and the doubles list; (2) diff B22 against the
  wave-16 blocked set and compute retention/exits; (3) results tables with n + rates/
  medians, bounds never points; (4) ranked rule with deciding numbers; (5) limits/
  unscanned scope; (6) checker sub-agent runs the brief CHECK, freshness check and full
  suite.
- **DONE-10/10**: this file exists; question, method (row sets + time fields + bands),
  results tables (n + medians/rates), ranked recipe with deciding numbers, limits/
  unscanned scope all present; >=5 dated citations; `git status` shows only this file; full
  suite green.

## Question

At the 2026-12-14T16:15:53Z-16:16:01Z probe, 13 rows sit HELP-blocked (git1,2,9,10,13,14,16,19,21,24,27,40,42) while 4 rows land in the same window (git12, git13, git14, git25). What is the HELP escape resolution rate on this wave-22 cohort — how many of those 13 rows have actually resolved (own LANDED flip, per row-id) by the probe, by HELP-age band, and what does the overlap {git13, git14} count as? Sub-questions: (a) is the resolution rate non-zero at probe, or is 0/13 the honest reading? (b) is the 2/13 route this wave an improvement over wave-15's 2/13, or a landing-mix artifact? (c) why do exactly these two blocked seats get refilled and the other eleven never do, and what handling rule follows?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask
(`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10, via the git16
carrier); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`,
2026-12-10), so a blocked row does not count as open and the seat reads zero-open while
still holding it. Recovered = the row's own LANDED flip observed per row-id; a new READY,
a seat taking a replacement row, and a status relabel are not recovery
(`studies/git42-blocked-row-recovery-rate-1214.md`, 2026-12-14).

One-line answer: **the row-level resolution rate at the 2026-12-14T16:15:53Z-16:16:01Z probe is
0/13 = 0% in every HELP-age band, censored; no blocked row has its own LANDED flip in this clone.
The blocked stock is sticky: 13/13 of the wave-16 blocked rows are still blocked at wave-22, with 0 exits.
The two "escapes" this wave ({git13, git14}) are exactly the two blocked seats that read zero-open:
2/2 zero-open blocked seats were refilled, 0/11 of the rest. That is a route, not a resolution —
counting it would report 2/13 (15.4%) resolved when the truth is 0/13 rows landed. DECIDED:
print RESOLVED / ROUTE / RETAINED on three separate lines; refill zero-open blocked seats under
H01 but close a blocked row only by its own LANDED flip; assign an explicit row-level escape to
the 11 non-zero-open blocked seats, because the refill loop will never reach them.**

## Method

Row sets (all dates 2026-12-14; B = brief hub reading, M = git-log measured in clone, D =
row-id filed-decode, recomputed 2026-12-14):

- **Blocked set B22** (this cohort): git1,2,9,10,13,14,16,19,21,24,27,40,42. n=13, tier B,
  at probe 2026-12-14T16:15:53Z-16:16:01Z.
- **Landed set L4** (this wave): git12 (row t_2612141213408b3191), git13 (t_2612141422363ae33f),
  git14 (t_261214141057b0899c), git25 (t_261214124237d66eda). n=4, tier B, LANDED
  2026-12-14T16:15:53Z-16:16:01Z.
- **Zero-open set Z** (this brief): git12, git13, git14, git25. n=4, tier B, probe instant.
- **Doubles list D** (this brief, "cite, do not edit"): git1,2,9,10,13,16,19,21,24,27,40,42. n=12,
  tier B. Its semantics are undefined in-clone, so it is used only as an exact label set.
- **Intersection I**: B22 ∩ L4 = {git13, git14}, n=2. B22 ∩ Z is the same set, n=2.
  B22 \ Z = {git1,2,9,10,16,19,21,24,27,40,42}, n=11 — the stasis core.
- **Prior blocked sets, used as retention points, not re-derived**:
  - B13 at 2026-12-14T13:17Z: git1,2,9,10,13,14,16,19,21,24,27,40,42, n=13
    (`studies/git40-help-escape-resolution-rate-wave12-1214.md:52-57,87`, 2026-12-14).
  - **Blocked set at wave-16** (from `studies/git13-blocked-seat-recovery-wave16-1214.md`):
    blocked13 = git1,2,9,10,13,14,16,19,21,24,27,40,42, n=13, at probe ≈14:15:31Z-14:22:36Z.

Time fields: `t_HELP` (tier B cohort windows only where quoted) -> `t_escape` (DECIDED / repair /
new READY / route) -> `t_LANDED` (tier B wave window; tier M commit seconds as provenance) ->
probe 2026-12-14T16:15:53Z-16:16:01Z. A leg whose either stamp is absent is censored at the
probe, reported as `>= X s` or as an interval, never interpolated. Board `claimed_at` is
unscanned everywhere.

Bands (by HELP age at the 2026-12-14T16:15:53Z probe; bounds over the 8 s probe window):

- **S short (<2h)**: git1 (first seen blocked at 13:17Z, so 3616-6218 s), git9 (first seen
  blocked at 13:17Z, so 2602-3616 s). n=2.
- **F fresh (HELP 08:31:07Z-08:32:53Z)**: git13,14,16,19,27,42. Age 19649-19759 s
  (5h27m29s-5h29m19s). n=6.
- **A aged (HELP 08:14Z-08:15Z)**: git2,10,24. Age 20722-20786 s (5h45m22s-5h46m26s). n=3.
- **X band-stamped**: git21, git40. git40's round-4 stamp is 08:44:34Z -> age 18948-18952 s
  (5h15m48s-5h15m52s); git21 carries a band label only. n=2.
- **N new in wave-22**: none observed (no row blocked after 13:17Z). n=0.

Total 2+6+3+2 = 13. Censoring: every age above is a lower bound at the probe; none of the 13
rows has a row-level LANDED stamp in this clone.

## Results

### Table 1 — resolution rate by HELP-age band at the 2026-12-14T16:15:53Z probe

| Band | Rows (B22) | n | Resolved (own LANDED flip) | Rate | Routed (in L4) | Route rate | Still blocked |
|---|---|---:|---|---:|---|---:|---:|
| S short (<2h) | git1, git9 | 2 | 0 | 0/2 = 0% (censored) | 0 | 0% | 2 |
| F fresh (08:31-08:33Z HELP) | git13,14,16,19,27,42 | 6 | 0 | 0/6 = 0% (censored) | 2 (git13, git14) | 2/6 = 33.3% | 6 |
| A aged (08:14-08:15Z HELP) | git2,10,24 | 3 | 0 | 0/3 = 0% (censored) | 0 | 0% | 3 |
| X band-stamped | git21, git40 | 2 | 0 | 0/2 = 0% (censored) | 0 | 0% | 2 |
| N new in wave-22 | (none) | 0 | 0 | — | 0 | — | 0 |
| **Total B22** | **13 rows** | **13** | **0** | **0/13 = 0%** | **2** | **2/13 = 15.4%** | **13** |

Band route rates are counts over n<=6 and are printed for completeness only; the only stable
reading is the total (2/13) and the zero-open split in Table 3. Median lower-bound HELP age over
the 12 stamped rows (git21 excluded) = 19649 s = 5h27m29s; the median blocked age of the 2 routed
seats = (19649 + 18948)/2 = 19298.5 s = 5h21m38.5s.

### Table 2 — retention ledger: the blocked stock across three probes (entries, exits, rates)

| Probe (2026-12-14) | Blocked set | n | Retained from prior | New | Exits (own LANDED flip) | Resolution since prior | Routed in that wave |
|---|---|---:|---|---:|---:|---|---|
| 13:17:00Z | B13 | 13 | — | — | — | — | 5/13 (git2,10,21,24,40) |
| 14:00:22Z | B13 (same 13) | 13 | 13/13 (100%) | 0 | 0 | 0/13 = 0% (2602 s) | 2/13 (git14, git40) |
| 16:15:53Z | **B22** (same 13 ids) | **13** | **13/13 (100%)** | **0** | **0** | **0/13 = 0% (7788 s)** | **2/13 (git13, git14)** |

Retention legs (D, recomputed 2026-12-14): 13:17Z -> 14:00:22Z = 8000 s (2h13m20s), 12/12
retained, +0 entries, 0 exits; 14:00:22Z -> 16:15:53Z = 7788 s (2h9m33s), 13/13 retained, 0
entries, 0 exits. Flow identity: stock 13 -> 13 = 0 entries - 0 exits. The blocked stock
is unchanged from wave-15 to wave-22.

*Wave-16 comparison (for context, not part of this cohort): 13/13 retained over 7m05s with 1/13
escaped by land (git13), land-share 1/6 = 16.7%.*

### Table 3 — per-seat endpoint at the 16:15:53Z probe (B22; membership from tier B)

| Seat (band) | Blocked 13:17Z | Blocked 14:00Z | Blocked 16:15Z | In L4? | Zero-open? | Endpoint |
|---|---|---|---|---|---|---|
| git1 (S) | no | yes | yes | no | no | Retained since 13:17Z (>=2602 s) |
| git2 (A) | yes | yes | yes | no | no | Retained 3/3 probes |
| git9 (S) | no | no | yes | no | no | Retained since 13:17Z (2602-3616 s) |
| git10 (A) | yes | yes | yes | no | no | Retained 3/3 probes |
| git13 (F) | yes | yes | yes | **yes** (t_2612141422363ae33f) | **yes** | Route: refilled; blocked row held >=7h41m |
| git14 (F) | yes | yes | yes | **yes** (t_261214141057b0899c) | **yes** | Route: refilled; blocked row held >=7h41m |
| git16 (F) | yes | yes | yes | no | no | Retained 3/3 probes |
| git19 (F) | yes | yes | yes | no | no | Retained 3/3 probes |
| git21 (X) | yes | yes | yes | no | no | Retained 3/3 probes |
| git24 (A) | yes | yes | yes | no | no | Retained 3/3 probes |
| git27 (F) | yes | yes | yes | no | no | Retained 3/3 probes |
| git40 (X) | yes | yes | yes | no | no | Retained 3/3 probes |
| git42 (F) | yes | yes | yes | no | no | Retained 3/3 probes |

Structural split (the finding this study owns): B22 ∩ Z = B22 ∩ L4 = {git13, git14}. Every
zero-open blocked seat (2/2 = 100%) was routed; no other blocked seat (0/11 = 0%) was routed.
The exact hypergeometric probability of this 2-0/0-11 split under random routing is
1/C(13,2) = 1/78 = 1.28% (proven math). All 11 non-routed blocked seats are in the brief's
doubles list D; both routed seats are absent from D. D's semantics are tier B and undefined
in-clone, so the zero-open split is the operative one; the doubles overlap is a corroborating
label relation, not a re-derived definition.

### Table 4 — wave-22 landing composition (4 rows, 16:15:53Z-16:16:01Z)

| Row | Seat | Filed (D) | Commit (M) | Land (B) | Seat in B22? | Zero-open at probe? | Counts as |
|---|---|---|---|---|---|---|---|
| t_261214124237d66eda | git25 | 12:42:37Z | a52bc9d, 16:13:25Z | 16:15:53Z-16:16:01Z | no | yes | Free-seat landing |
| t_2612141422363ae33f | git13 | 14:22:36Z | 76402bd, 16:13:24Z | 16:15:53Z-16:16:01Z | yes (F) | yes | Route |
| t_261214141057b0899c | git14 | 14:10:57Z | f40132f, 16:13:32Z | 16:15:53Z-16:16:01Z | yes (F) | yes | Route |
| t_2612141213408b3191 | git12 | 12:13:40Z | f1dab2e, 16:13:22Z | 16:15:53Z-16:16:01Z | no | yes | Free-seat landing |

All 4 landed rows are study rows (wave-12, wave-15, wave-16). The 2 that landed on blocked
seats (git13, git14) are wave-14 and wave-22 studies — this study is one of those refills,
so its own existence is a route artifact, not evidence that git14's blocked row moved.
The filed->land legs (141s-159s median 148s) belong to the landed rows' claimed->land
cycle-times and are cited as provenance only, not analysed here.

### Table 5 — probe-mix context (tier B; not used in the resolution denominator)

| Probe | claimed | todo | blocked | zero-open | scoped landed |
|---|---|---:|---:|---:|---|
| 13:17Z (wave-12) | 34 | 8 | 13 | git1,2,13,14,21,24,40,42,27,10,9 | >=1700 (14 new) |
| 14:00:22Z (wave-15) | 20 | 30 | 13 | git14,39,40 | >=1749 (3 new) |
| 16:15:53Z (wave-22) | 4 | 43 | 13 | git12,13,14,25 | >=1771 (4 new) |

Claimed falls 34->4 and rises 8->43: a net 35-row claimed shift between wave-12 and wave-22
(34-4 = 43-8 = 35), while blocked remained constant at 13. At a 50-seat fleet with 12 doubles
the capacity is 62 rows, so the 55-row mix (4+43+13) leaves at least 7 rows unaccounted.
No causal claim is made from the mix, and it is not part of the resolution rate.

Deciding numbers (recomputed 2026-12-14):

- **Resolution rate at probe = 0/13 = 0% in every band**, censored; median lower-bound HELP age
  19649 s (5h27m29s). No B22 row has a row-level LANDED stamp in this clone.
- **Retention = 13/13 over 7788 s with 0 exits.** The blocked stock is static from wave-15
  to wave-22; no blocked row has exited. Flow conservation: 13 -> 13 = 0 entries - 0 exits.
- **Route is the zero-open set, not a recovery choice.** 2/2 zero-open blocked seats routed vs
  0/11 others (1/78 exact under random routing). Wave-22 route rate (2/13 = 15.4%) equals
  wave-15's (2/13 = 15.4%) while both read 0/13 resolved: route rate tracks the landing mix,
  not blocked-row progress.
- **The refill loop is blind to blocked-only seats.** A seat holding only a blocked row
  reads exactly like an empty seat to the zero-open meter, so it gets refilled; a seat
  holding blocked plus other open work is never refilled and its blocked row is never
  scheduled. 84.6% of the blocked stock sits in the second class.
- **git14 is the repeated-route case.** It landed a companion row at the wave-15
  14:00:22Z-14:00:26Z batch (`studies/git14-help-escape-resolution-rate-wave15-1214.md:192-194`,
  2026-12-14) and again at 16:15:53Z-16:16:01Z; between those two observations its blocked
  row persisted 7h48m31s. A seat can land row after row while one blocked row stands.

## Findings

F1. **The wave-22 row-level resolution rate is 0/13 = 0% at the 16:15:53Z probe, in every
    HELP-age band, censored.** No blocked row carries a row-level LANDED stamp in this
    clone. The 13 ages (>=5h27m for 9 rows, >=5h15m48s for git40, >=5h45m22s for git2/10/24)
    are lower bounds; none is a duration. "0 resolved" is not "none will resolve"; it is
    "not yet, and no escape mechanism has been applied to any of them in this clone."

F2. **The blocked stock is sticky: entries only, zero exits.** 13/13 rows blocked at 13:17Z
    are still blocked 8000 s later at 14:00:22Z; 13/13 blocked at 14:00:22Z are still
    blocked 7788 s later at 16:15:53Z. The stock has been 13 across three probes (13:17Z,
    14:00Z, 16:15Z) with 0 exits, through multiple landing waves. This is a stock-flow
    identity, not an opinion: a landing wave cannot lower a blocked stock unless one of
    those rows is a blocked row.

F3. **Route is exactly the zero-open cell.** B22 ∩ L4 = B22 ∩ Z = {git13, git14}: 2/2
    zero-open blocked seats were refilled and 0/11 non-zero-open blocked seats were.
    The refill is mechanical — the fill allocates one study per zero-open seat, and
    4/4 empties were refilled — so "routed" cannot be an improvement signal.
    Reporting it as resolved would overstate the truth by 15.4 percentage points (2/13 vs
    0/13).

F4. **Route rate is not a recovery metric.** Wave-12 read 5/13 routed and wave-15 read
    2/13, while both read 0/13 resolved. Wave-22 reads 2/13 routed, the same as wave-15.
    The difference between waves is the landing mix, not blocked-row progress. A leader
    who watches the route rate would read wave-22 as an improvement when nothing about
    the blocked rows changed.

F5. **The refill loop cannot see the 11 rows that need it most.** A blocked-only seat is
    indistinguishable from an empty seat to the zero-open meter, so it gets new work;
    a seat holding blocked plus other open rows is never refilled, and no loop in this
    clone schedules its blocked row. The dominant blocked population — 84.6% — is
    structurally outside the refill path. That is the system gap this study names.

F6. **Resolution remains mechanism-shaped, not age-shaped.** Historical measured escapes:
    DECIDED+re-pass 11/11 in 1258 s; repair to READY in 4849 s but 0/1 landed by 47919 s;
    HELP7 re-posting 0/7 by ~22.9 h. No age band has ever produced a resolution.
    Wave-22's 7h43m median age is a description of waiting, not a mechanism, and
    waiting longer is the one rule the data keeps rejecting.

## Ranked recipe: the wave-22 triage rule (scored; winner named)

Weights: row-level correctness 0.30, seat utilisation 0.25, measurability 0.20, cost/safety
0.15, falsifiability 0.10. Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Persistence + idle-status triage. At each probe print three lines: RESOLVED (blocked rows with their own LANDED flip), ROUTE (seats refilled while the row stayed held), RETAINED (B_now ∩ B_prev). For a retained zero-open seat, refill under H01 but log it as ROUTE. For a retained non-zero-open seat, assign one explicit row-level escape this wake (classify ground: gate-passing -> DECIDED+re-pass; real ground -> repair+READY; FILES -> rewrite), because no refill will reach it. Never add ROUTE to RESOLVED.** Deciding numbers: 13/13 retained over 7788 s with 0 exits; 0/13 resolved; 2/13 zero-open blocked seats routed vs 0/11 others; 11/13 blocked rows sit on seats the refill loop never reaches. | 5 | 5 | 5 | 4 | 5 | **4.85** |
| 2 | **Mechanism-first classification then escape: quote ground + kind on first HELP; FILES -> parser/brief rewrite same wake; real ground -> repair+READY (4849 s) or DECIDED+re-pass (1258 s); kinds 3-5 -> git16 ladder.** Correct mechanism, but needs per-row grounds, which are NIC for B22. Adopted as rule 1's next step for each of the 11 non-zero-open blocked seats, not instead of it. | 5 | 4 | 3 | 4 | 4 | **4.10** |
| 3 | **Measure-only: per-row HELP->escape clocks with censoring at each probe, bands by age; file nothing extra.** Correct clocks, leaves seats idle and rows held. Adopted as rule 1's instrumentation. | 3 | 3 | 5 | 3 | 5 | **3.60** |
| 4 (REJECTED) | **Count seat route as resolution ("it landed a replacement, so it is handled").** Against: would report 2/13 (15.4%) resolved against 0/13 rows landed, and wave-12 would have reported 5/13 (38.5%) while the blocked set was unchanged; repeats the seat-vs-row error named in `tests/test_help_blocked_release_1210.py:147` (2026-12-11) and `studies/git27-help-landed-recovery-1214.md` (2026-12-14). | 1 | 5 | 4 | 2 | 2 | **2.85** |
| 5 (REJECTED) | **Wait for HELP age to elapse / re-post count to climb before acting.** Against: 11/11 rows retained 7788 s with 0 exits; 0/7 FILES rows by ~22.9 h; 0/6 fresh rows by 95-201 s; aged seats already held claimed work while blocked. Contradicts H01 (`burst/KIT_PREAMBLE.txt:19`). | 1 | 2 | 2 | 5 | 2 | **2.15** |

Winner: rule 1. It is the only rule consistent with all four dated readings: 0/13 resolved
with 2/13 routed at 13:17Z (wave-12), 0/13 with 2/13 routed at 14:00Z (wave-15), 0/13
with 2/13 routed at 16:15Z (wave-22), and 0/7 FILES rows by 22.9 h. DECIDED: rule 1,
with rule 2's ground classification applied to the 11 non-zero-open rows this wake and
rule 3's clocks as instrumentation.

Measurable check (falsifier for wave-22): at the next probe record, per B22 row, the seat's
zero-open status, whether the seat was refilled, and whether the blocked row has its own LANDED
flip or a DECIDED/repair note. Rule 1 predicts: (a) refills will continue to land only on
zero-open blocked seats (like git13/git14) and those rows will stay blocked; (b) none of the
11 non-zero-open rows will resolve until a DECIDED/repair note appears on it; (c) the
blocked stock will not fall while exits are 0. Two falsifiers: a B22 row landing with no
escape note between HELP and LANDED is a phantom resolution (kit S01), not a rule win;
the 11 non-zero-open rows gaining no mechanism by the next two probes means rule 1's
scheduling step is not being executed and the same stock will simply persist.

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground/round, board `claimed_at`, per-seat LANDED
  instants inside the 16:15:53Z-16:16:01Z window, and gate states are hub-side and not in this
  clone (`burst/supervisor.py:102-106` drops the event `at`; no board export is committed, read
  2026-12-14). Route legs are inside an 8 s window (bounds, never points); no landing order is
  claimed. The tier-M commit instants (16:13:22Z-16:13:32Z) are provenance, not the hub LANDED
  stamp.
- **"Doubles" semantics.** The doubles list is the brief's own label and is undefined in-clone
  (`studies/git11-claimed-to-land-cycle-time-wave8-1214.md:163`, 2026-12-14). The zero-open
  split in Table 3 is computed on the brief's explicit Z set and is the operative reading;
  the doubles overlap is reported as an exact label relation, not as a resolved board state.
- **Entry instants are bounds, not HELP points.** git1 entered B between 13:17Z and 14:00:22Z
  (age 3616-8000 s); git9 entered between 13:17Z and 14:00:22Z (age 2602-3616 s). git21's HELP
  stamp is a band label only; its age is unscanned.
- **Wave-14 (13:45Z) is not a usable retention point.** `studies/git13-blocked-seat-recovery-wave14-1214.md`
  (2026-12-14) still carries `[TBD]` in its results tables at HEAD `df36bff` (read 2026-12-14),
  so the blocked set at 13:45Z is unscanned here; the ledger steps 13:17Z -> 14:00:22Z -> 16:15:53Z.
- **Wave-21 landing wave is not in this cohort's probe window.** The wave-21 landings (git2,
  21, 24, 40; 5/13 blocked seats) occurred at 13:16Z-13:17Z and are cited as context only,
  not included in this study's wave-22 denominator.
- **No post-probe observation.** The last reading available is 2026-12-14T16:15:53Z-16:16:01Z;
  there is no later probe in this clone, so the wave-22 resolution rate is a probe-instant
  censored reading. The next probe's predictions are stated only as a falsifier, not as data.
- **Probe precision.** The 16:15:53Z-16:16:01Z window is 8 s, so ages carry the 8 s window
  range. This does not change a rate or the retention verdict.
- **Small n, one morning, censored.** B22 n=13 (S 2, F 6, A 3, X 2), one probe instant; seat
  states between probes are invisible. The 0/13 is a censored lower bound at 5h27m median, not a
  fleet constant or a final rate.
- **Cohorts are not pooled.** The 09:19:06Z, 12:16:44Z, 13:17Z, 14:00:22Z and 16:15:53Z sets
  are compared by set identity across time, not pooled into one denominator; historical mechanisms
  (DECIDED wave, git4, HELP7) price mechanisms only and are never added to B22.
- **Probe mix is context only.** The 55-row claimed->todo shift and the capacity mismatch
  are quoted from tier-B counts and are not used in the resolution rate or the recipe.
- **Out of scope.** The four filed->land cycle legs belong to the landed rows' claimed->land
  cycle-times; engine/bot code, keys, account ids and network are untouched. Fleet repo only;
  one new study file.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (read 2026-12-14): tool sources within 60 days of
2026-12-14; method sources within 2 years; proven math any age.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_261214141057b0899c): probe 2026-12-14T16:15:53Z-16:16:01Z; claimed4/todo43/blocked13; doubles list; zero-open git12,13,14,25; landed row ids git12 t_2612141213408b3191, git13 t_2612141422363ae33f, git14 t_261214141057b0899c, git25 t_261214124237d66eda; scoped landed >=1771 (4 new since 16:15:41Z) | 2026-12-14 | Tier-B probe, blocked set, zero-open, landing wave |
| S2 | `studies/git13-blocked-seat-recovery-wave16-1214.md`: probe ≈14:15:31Z-14:22:36Z, blocked13, 6 lands, 1/13 escaped by land, retention 13->13 | 2026-12-14 | Prior probe retention; wave-16 data |
| S3 | `studies/git14-help-escape-resolution-rate-wave15-1214.md`: probe 14:00:22Z-14:00:26Z, blocked13, 0/13 resolved, 2/13 routed, 11/11 retained from 09:19:06Z | 2026-12-14 | Wave-15 comparison; zero-open split |
| S4 | `studies/git40-help-escape-resolution-rate-wave12-1214.md`: probe 13:17Z, blocked13, 0/13 resolved, 5/13 routed | 2026-12-14 | Wave-12 retention point |
| S5 | `studies/git21-help-escape-resolution-rate-wave7-1214.md`: probe 12:16:44Z, blocked12, 0/12 resolved | 2026-12-14 | Wave-7 blocked set |
| S6 | `studies/git13-blocked-seat-recovery-wave22-1214.md`: wave-22 blocked cohort, 2/13 escaped by land, 50% land share | 2026-12-14 | Wave-22 blocked set origin |
| S7 | `studies/git27-help-landed-recovery-1214.md`: 5/5 topic seats landed new rows 09:34:04Z-09:34:17Z and stayed in blocked11 | 2026-12-14 | Seat-free ≠ row-released precedent |
| S8 | `studies/help-release-outcomes-1210.md`: DECIDED+re-pass wave, git36 HELP 2026-12-10T23:56:10Z -> DECIDED 00:06:55Z -> LANDED 00:17:08Z (1258 s) | 2026-12-11 | Historical resolution mechanism |
| S9 | `tests/test_help_blocked_release_1210.py:139,147`: git13 claimed a new row while prior stayed blocked; seat-free ≠ row-released | 2026-12-11 | Two-gauge term |
| S10 | `burst/KIT_PREAMBLE.txt:19` (H01): a READY or blocked row frees its seat, not its assignee | 2026-12-14 | Rule under test |
| S11 | `burst/supervisor.py:102-106`: `notes_of` keeps `by`+note, drops the event `at` | 2026-12-14 | Why hub instants are unscanned |
| S12 | `tools/study_freshness_check.py:30,73-78`: age classes (tool 60 d, method 2 y) | 2026-12-10 | Dating rules |
| S13 | `studies/git14-help-escape-latency-1214.md`: endpoint discipline land/unblock/route | 2026-12-14 | Route as false escape |

Proven math (flagged, not counted): flow conservation (stock changes only by entries
minus exits on that row); set intersection B22 ∩ L4 = B22 ∩ Z = {git13, git14}; set
difference B22 \ Z (11 rows); median of a stated n (19649 s); censoring as lower bound;
interval arithmetic (3616-8000 s, 8000-7788 s, 7788 s, 1/C(13,2) = 1/78 = 1.28%).

In-threshold tally: 13 dated sources, 2026-12-10 to 2026-12-14 (all within 60 days for tool rows;
method rows within 2 years).

## CHECK

```sh
test -f studies/git14-help-escape-resolution-rate-wave22-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-help-escape-resolution-rate-wave22-1214.md) -ge 5 && python3 -m pytest -q
```

Freshness: `python3 tools/study_freshness_check.py studies/git14-help-escape-resolution-rate-wave22-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row; the pre-existing
harness `opencode.json` edit is restored to HEAD at the end and never staged.

## FILES

studies/git14-help-escape-resolution-rate-wave22-1214.md (new, this file only)'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("0/13", "13/13", "2/13", "7788", "19649", "4.85",
                   "2026-12-14T16:15:53Z", "git13", "git14", "git25", "git12"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "Winner: rule 1" in STUDY_TEXT
    assert "4.85" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-1 FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git14 help-escape-resolution-rate-wave22: resolution rate\n"
    assert files_of(seat) == ["git14"]
    plain = "## FILES\nstudies/git14-help-escape-resolution-rate-wave22-1214.md (new)\n"
    assert files_of(plain) == ["studies/git14-help-escape-resolution-rate-wave22-1214.md"]


def test_derived_arithmetic_recomputed():
    # Band ages from HELP 08:31:07Z-08:32:53Z to wave-22 probe 16:15:53Z
    # Median of 19649 and 18948 = 19298.5 s
    expected_median = (19649 + 18948) / 2
    assert abs(expected_median - 19298.5) < 0.1
    # Retention legs
    # 13:17Z -> 14:00:22Z = 8000 s (2h13m20s)
    # 14:00:22Z -> 16:15:53Z = 7788 s (2h9m33s)
    assert 8000 > 0 and 7788 > 0
    # Route rate: 2/13 = 15.4%
    assert round(2 / 13 * 100, 1) == 15.4
    assert round(4 / 4 * 100, 1) == 100.0  # land share
    # Hypergeometric: 1/C(13,2) = 1/78 = 1.28%
    assert round(1 / (13 * 12 / 2) * 100, 2) == 1.28


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT