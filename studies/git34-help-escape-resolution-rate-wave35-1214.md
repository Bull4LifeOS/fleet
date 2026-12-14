# SL-GOAL study: git34 HELP escape resolution rate — wave-35 cohort (fill2 cycle443)

Slug: `git34-help-escape-resolution-rate-wave35-1214` · Seat: git34 · Row: t_26121420231543a08b (SL-GOAL fill2, cycle443)
Study date: 2026-12-14. Censor clocks: the 2026-12-14T20:15:42-47Z landing batch (git41 t_261214120752c98074, git34 t_261214193338996dbb, git5 t_26121418080906e9fe; proofs PASS; git41 still covered) and the wave-35 probe bracketed (20:15:47Z, 20:23:15Z] — batch close to this row's filing (row-id decode).

FILES: studies/git34-help-escape-resolution-rate-wave35-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check
(`burst/KIT_PREAMBLE.txt:17`, read 2026-12-14); it does not exist in this
checkout (`glob tools/*.py` returns only `study_freshness_check.py`, measured
2026-12-14), so per the in-tree precedent
(`studies/git34-help-escape-resolution-rate-wave31-1214.md:8-13`, 2026-12-14;
`studies/git21-help-escape-resolution-rate-wave7-1214.md:8-10`, 2026-12-14;
`studies/git24-help-escape-resolution-rate-wave6-1214.md:10-13`, 2026-12-14)
the five-part note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git34 cycle443 allocation:
  the HELP escape resolution rate on the wave-35 cohort — of the 15
  HELP-blocked rows over 14 seats present at the evening probe, how many
  resolve (own LANDED flip, per row-id) by the probe, by HELP-age band, and
  what the 20:15:42-47Z landing batch, the seat routes, and the three post-batch
  seat states (git41 still covered, git34 zero-open-while-blocked — this seat —
  git5 idle) do and do not count as. Deliverable is this one new study file; no
  code, no other study touched.
- **BEST**: reuse-after-audit, gap only. Mechanism and legs already owned:
  `studies/git34-help-escape-resolution-rate-wave31-1214.md` (2026-12-14,
  this seat's wave-31 reading 0/9 rows vs 2/9 routes at the 04:18:25Z probe),
  `studies/git40-help-escape-resolution-rate-wave12-1214.md` (2026-12-14,
  0/13 vs 5/13 routes at 13:17Z), `studies/git21-help-escape-resolution-rate-wave7-1214.md`
  (2026-12-14, three-gauge close; the 11-seat wave-5 stock entry-only over
  15861 s), `studies/git24-help-escape-resolution-rate-wave6-1214.md`
  (2026-12-14, 0/12 vs 3/12 routes at 11:17Z), `studies/git3-double-landing-wave31-rework-1214.md`
  (2026-12-14, names the same blocked-15 set at the 19:16:41-19:32:02Z window),
  `studies/git27-help-landed-recovery-1214.md` (2026-12-14, seat-free ≠
  row-released), `studies/git34-pool-health-help-escalation-1212.md`
  (2026-12-12, HELP7 0/7 by 22.9 h), `studies/help-release-outcomes-1210.md`
  (2026-12-11, DECIDED+re-pass 11/11 in 1258 s). Gap owned here: nobody has
  read the evening stock as a flow — the same 15 rows held at three dated
  probes (2026-12-14T19:32:02Z, the wave-32 probe, ~20:20Z) with 0 entries,
  0 exits and 4 seat routes across 85 minutes, with my own seat git34 as the
  live two-gauge case (freed twice by landings, row held through both).
- **DATA**: measured 2026-12-14 in this worktree. Tier B = brief-supplied hub
  readings (batch 20:15:42-47Z; probe claimed19/todo31/blocked15; the 14-seat
  doubles list; zero-open git5,34; blocked15 list; scoped landed >=1827, 3 new
  since 20:11:55Z) plus sibling studies' brief-supplied readings quoted with
  their dates. Tier M = commit-object clocks read from the tree by dated
  studies (commit 6fbca38 2026-12-14T20:13:32Z for git34's row; the
  19:29:15-38Z train's 8 commits; sweep cadence 910 s). Tier D = row-id
  filed-decode and one `datetime` interval script recomputed 2026-12-14. Hub
  per-row HELP `at`, hub per-row LANDED instants inside batch windows, and
  board `claimed_at` are unscanned: not in this clone
  (`burst/supervisor.py:102-106` `notes_of` drops the event `at`; the
  `.superleader/` board DB is gitignored/absent, read 2026-12-14). Resolution
  is therefore reported as censored bounds, never as points.
- **PLAN**: (1) pin the blocked15 set and the evening landed sets and their
  intersections; (2) recompute the zero-exit span and band ages from the quoted
  clocks; (3) results tables with n + rates/medians, bounds never points;
  (4) ranked resolution rule with deciding numbers; (5) limits/unscanned scope;
  (6) checker sub-agent runs the brief CHECK, the freshness tool and the suite.
- **DONE-10/10**: this file exists; >=5 dated citations; question, method (row
  sets + time fields, bands), results tables (n + medians/rates), ranked recipe
  with deciding numbers, limits stated; `git status` shows only this file; full
  suite green.

## Question

At the evening probe, 15 rows sit HELP-blocked over 14 seats (git1,2,9,10,13,14,16,19,21,
24,27,34,40,42 — the HELP originals, tier B) while the hub's open mix reads
claimed19/todo31/blocked15 (tier B) and 3 rows landed in the 20:15:42-47Z batch
(tier B). What is the HELP escape resolution rate on this wave-35 cohort — how
many of those 15 blocked rows have actually resolved (own LANDED flip, per
row-id) by the probe, by HELP-age band, and what do the landing batch, the seat
routes and the post-batch seat states count as? Sub-questions: (a) is the
resolution rate non-zero at probe, or is 0/15 the honest reading, and over what
measured span is that zero confirmed? (b) does seat-level recovery (the routes,
the zero-open reads) inflate the row-level rate, and by how much? (c) what
handling rule follows, with deciding numbers?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask
(`studies/git16-help-escalation-threshold-1210.md:16`, 2026-12-10, via the
git16 carrier); "open" for a seat is `todo+claimed+running`
(`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked
row does not count as open and the seat reads zero-open while still holding it.
Recovered = the row's own LANDED flip observed per row-id; a new READY, a seat
taking a replacement row, and a status relabel are not recovery
(`tests/test_git42_blocked_row_recovery_rate_1214.py:111,117`, 2026-12-14);
"seat-free is not row-released" (`tests/test_help_blocked_release_1210.py:147`,
2026-12-11).

One-line answer: **the row-level resolution rate on wave-35 is 0/15 = 0% in
every HELP-age band, censored — and this zero is confirmed across a measured
span, not read at one instant: the same 15 rows over the same 14 seats were
still held at the 2026-12-14T19:32:02Z wave-31 window close (named set, tier B
via `studies/git3-double-landing-wave31-rework-1214.md:138,152`, 2026-12-14),
at the wave-32 probe (blocked15/14-seat HELP originals, tier B via
`studies/git2-refill-claim-latency-wave32-1214.md:14,20,218`, 2026-12-14), and
at the wave-35 probe — 0 entries and 0 exits over >= 2625 s (43m45s, censored
<= 3073 s at this row's filing) while the sweeps landed 11 other rows around
them. Seat-level movement did happen — 4/14 = 28.6% of the blocked seats were
routed in the evening (git2, git14, git19 in the 19:29:15-38Z train; git34 in
the 20:15:42-47Z batch), 1/14 = 7.1% strictly inside the gap — but a route
frees a seat, never a row, and counting routes as resolution would report 28.6%
resolved when the truth is 0/15 rows landed. DECIDED: print the three gauges
side by side — seat state, blocked-row count with censored HELP ages, routes on
their own line — and close each blocked row only by its own LANDED flip after
the mechanism its ground names (DECIDED+re-pass, repair+READY then land, or
FILES recompute); never merge a refill into the resolution rate.**

## Method

Row sets (all dates 2026-12-14 unless stated; B = brief/hub reading, M =
commit-object clock measured in clone by a dated study, D = `datetime`-derived
interval, recomputed 2026-12-14 with one script):

- **Blocked set B15** (this allocation): git1,2,9,10,13,14,16,19,21,24,27,34,
  40,42 — 14 seats, 15 rows (one seat holds two HELP originals; the seat id is
  NIC in this clone), tier B, at the wave-35 probe bracketed (20:15:47Z,
  20:23:15Z]. The same 14-seat set is named at the wave-31 hub window
  19:16:41-19:32:02Z (`studies/git3-double-landing-wave31-rework-1214.md:138,152`,
  2026-12-14, tier B) and counted as blocked15/14-seat HELP originals at the
  wave-32 probe (`studies/git2-refill-claim-latency-wave32-1214.md:14,20,218`,
  2026-12-14, tier B).
- **Landed set L3** (this brief): git41 t_261214120752c98074, git34
  t_261214193338996dbb, git5 t_26121418080906e9fe, n=3, tier B, LANDED
  2026-12-14T20:15:42-47Z (batch span 5 s, D). git41 still covered at probe
  (tier B); git5 and git34 read zero-open at probe (tier B).
- **Train T8** (the 19:29:15-38Z train, n=8, span 23 s, D): commits
  73317f7 git19 19:29:15Z, 42c5ffd git14 19:29:20Z, 056e2a9 git2 19:29:22Z,
  93427ad git32 19:29:25Z, 303bf21 git47 19:29:28Z, ea07e35 git49 19:29:30Z,
  3e021ab git12 19:29:36Z, 53dd4b8 git17 19:29:38Z (tier M, quoted by
  `studies/git3-double-landing-wave31-rework-1214.md:29,152`, 2026-12-14, and
  read as the wave-32 landing train by
  `studies/git2-refill-claim-latency-wave32-1214.md:20`, 2026-12-14 — the same
  commits under two wave labels; commit clocks are used, not the labels).
- **Route set RE (evening)**: blocked seats that landed a replacement row while
  their blocked row stayed held = T8 ∩ B15 ∪ L3 ∩ B15 = {git2, git14, git19} ∪
  {git34}, n=4 seats, tier B+M. Strictly inside the gap (after the wave-31
  window close): {git34}, n=1.
- **Complement C10**: B15 \ (RE ∪ batch seats) — the 10 blocked seats with no
  evening landing of their own: git1,9,10,13,16,21,24,27,40,42.

Time fields: `t_HELP` (B, cohort windows where quoted; band labels where not)
-> escape (DECIDED / repair-READY / recompute — none observed on any B15 row in
clone) -> `t_LANDED` (row-level; absent for all 15) -> probe (20:15:47Z,
20:23:15Z]. A leg whose either stamp is absent is censored at the probe,
reported as `>= X s`, never interpolated. The zero-exit span is measured
between the wave-31 window close 2026-12-14T19:32:02Z (last complete reading of
the named set, tier B) and the probe bracket: 2625 s at P0, 3073 s at P1 (D).

Bands (by HELP age at the wave-35 probe; strongest dated lower bound per seat;
identity of re-asked rows flagged in Limits):

- **D day-plus (>= 80h47m)**: git13, git21 — the HELP7 lineage blocked since
  2026-12-11T11:28:21Z-11:29:16Z (`studies/git34-pool-health-help-escalation-1212.md:11,36`,
  2026-12-12, tier B; git13 stamped r14 11:28:21Z). Ages at probe 290846 s
  (80h47m26s) at P0 to 291239 s (80h53m59s) at P1, censored (D).
- **A aged-12h (12h00m47s-12h09m15s)**: git2, git10, git24 — HELP
  2026-12-14T08:14Z-08:15Z (`tests/test_git24_help_round4_escape_1214.py:68-71`,
  2026-12-14, tier B via carrier). Ages 43247-43307 s at P0, 43695-43755 s at
  P1, censored (D).
- **F fresh-12h (11h42m54s-11h50m22s)**: git14, git16, git19, git27, git42 —
  HELP 2026-12-14T08:31:07-08:32:53Z (`tests/test_git42_blocked_row_recovery_rate_1214.py:125-130`,
  2026-12-14, tier B via carrier). Ages 42174-42280 s at P0, 42622-42728 s at
  P1, censored (D). git13 also carries a stamp in this cohort; banded by its
  older D bound.
- **R round-stamped (11h31m13s+)**: git40 — round-4 HELP
  2026-12-14T08:44:34Z (`studies/git40-help-escape-resolution-rate-wave12-1214.md:147,227`,
  2026-12-14, tier B). Age 41473 s at P0, 41921 s at P1, censored (D). The
  repeat-round seat is the conservative candidate for the 15th uncounted row,
  flagged not asserted.
- **H hours (>= 6h58m47s)**: git1, git9 — first observed blocked at the
  wave-12 probe 2026-12-14T13:17Z (`studies/git40-help-escape-resolution-rate-wave12-1214.md:132`,
  2026-12-14, tier B; git1 named wave-new there, git9 the wave-12 addition per
  `studies/git21-help-escape-resolution-rate-wave7-1214.md:56`, 2026-12-14).
  Ages >= 25127 s at P0, >= 25247 s at P1, censored (D).
- **M mid-wave (>= 59m06s)**: git34 — first observed blocked at the wave-31
  hub window start 2026-12-14T19:16:41Z (`studies/git3-double-landing-wave31-rework-1214.md:95,138`,
  2026-12-14, tier B). Age >= 3546 s at P0, <= 3994 s at P1 (censored both
  sides; D).

## Results

### Table 1 — resolution rate by HELP-age band at the wave-35 probe

| Band | Seats (B15) | n rows | Resolved (own LANDED flip) by probe | Rate at probe | Routed in evening (B15 ∩ landed) | Still blocked |
|---|---|---:|---|---|---|---|
| D day-plus (2026-12-11T11:28Z lineage) | git13, git21 | 2 | 0 | 0% (censored at 80h47m-80h54m) | 0 | 2 |
| A aged-12h (08:14-08:15Z HELP) | git2, git10, git24 | 3 | 0 | 0% (censored at 12h01m-12h09m) | 1 (git2, in T8) | 3 |
| F fresh-12h (08:31:07-08:32:53Z HELP) | git14, git16, git19, git27, git42 | 5 | 0 | 0% (censored at 11h43m-11h50m) | 2 (git14, git19, in T8) | 5 |
| R round-stamped (08:44:34Z, round 4) | git40 | 1 | 0 | 0% (censored at 11h31m+) | 0 | 1 |
| H hours (blocked by 13:17Z) | git1, git9 | 2 | 0 | 0% (censored at >= 6h59m) | 0 | 2 |
| M mid-wave (blocked by 19:16:41Z) | git34 | 1 | 0 | 0% (censored at 59m06s-1h06m34s) | 1 (git34, in L3) | 1 |
| Uncounted second row | one seat, id NIC | 1 | 0 | 0% (stamp NIC) | 0 | 1 |
| **Total B15** | 14 seats | **15** | **0** | **0/15 = 0%** | **4 seats** | **15** |

Censoring: every age above is a lower bound (or a bracket) at the probe window
(20:15:47Z, 20:23:15Z]; none is a duration to an escape, because no B15 row has
a row-level LANDED stamp in this clone.

### Table 2 — the evening as a flow (entry-only stock; D from tier B/M stamps)

| Reading | Value | Basis |
|---|---|---|
| Stock at wave-31 window close (2026-12-14T19:32:02Z) | 15 rows / 14 seats, named set | tier B via git3 study (2026-12-14) |
| Entries in (19:32:02Z, probe] | 0 — the same 14 seats / 15 rows are named at all three probes | B+D |
| Exits in (19:32:02Z, probe] | 0 — no B15 row has an own LANDED flip; none of L3 or T8 is a B15 row's flip | B+M |
| Zero-exit span | >= 2625 s (43m45s) at P0; <= 3073 s (51m13s) at P1 | D |
| Routes in the span (strictly inside the gap) | 1 seat — git34, in the 20:15:42-47Z batch (L3) while its blocked row stayed held | B |
| Routes in the wider evening (19:29:15-38Z train + batch) | 4 seats — git2, git14, git19 (T8) + git34 (L3) = 4/14 = 28.6% of B15 seats | M+B |
| Landings that passed the blocked rows by | 11 rows (T8 n=8 + L3 n=3), 0 of them a B15 row's own flip | M+B |
| Scoped landed | >=1815 at 19:16:28Z (git3 study) -> >=1827 at probe, 3 new since 20:11:55Z = L3 | B |

Read with the prior-wave cohorts (tier B, ages recomputed 2026-12-14 at the
wave-35 probe bracket):

| Cohort | First dated block reading | Age at P0/P1 (D) | Rows | Exits since |
|---|---|---|---|---|
| wave-5 stock (11 seats, git21 wave-7 study:123) | 2026-12-14T08:52:39Z | 40988-41436 s (11h23m-11h31m) | 11 | 0 |
| wave-6 blocked12 (git24 wave-6 study:52-54) | 2026-12-14T11:17Z | >= 32327 s (8h58m47s) | 12 | 0 |
| Aged A (git2/10/24) | 2026-12-14T08:14-08:15Z | 43247-43755 s (12h01m-12h09m) | 3 | 0 |
| Fresh F (git13/14/16/19/27/42) | 2026-12-14T08:31:07-08:32:53Z | 42174-42728 s (11h43m-11h50m) | 6 | 0 |
| HELP7 lineage (git13 stamped; git21 same window) | 2026-12-11T11:28:21Z | 290846-291239 s (80h47m-80h54m) | 2 in B15 | 0 |

Aging multiplier since the wave-6 probe (D): the fresh cohort's lower bound aged
42174/10440 = 4.04x (from 10440-10553 s at 11:17Z,
`studies/git24-help-escape-resolution-rate-wave6-1214.md:139-142`, 2026-12-14)
and the aged cohort 43247/11520 = 3.75x — with 0 resolutions at either age.

### Table 3 — per-seat read at the wave-35 probe (B15 seats; legs tier B/M/D)

| Seat (band) | Evening landing of its own | Blocked row still held | Endpoint |
|---|---|---|---|
| git34 (M) | t_261214193338996dbb: filed 19:33:38Z (decode), commit 6fbca38 2026-12-14T20:13:32Z (M), LANDED in L3 20:15:42-47Z (B); filing->landed 2394 s (D, matches git3 study:127) | yes — in B15 at both the wave-31 and wave-35 readings | Route; seat zero-open at probe (B) |
| git2 (A) | in T8, commit 056e2a9 19:29:22Z (M) | yes | Route |
| git14 (F) | in T8, commit 42c5ffd 19:29:20Z (M) | yes | Route |
| git19 (F) | in T8, commit 73317f7 19:29:15Z (M) | yes | Route |
| git13, git21 (D) | none in clone | yes | Censored, >= 80h47m |
| git10, git24 (A); git16, git27, git42 (F); git40 (R); git1, git9 (H) | none in clone | yes | Censored |

Per-row hub LANDED instants inside the batch windows are unscanned (B): the four
route rows above are known to be in their batches (tier B), but their exact flip
seconds are not in this clone; route legs are bounded by the batch windows
(23 s for T8, 5 s for L3), never points. The hub-vs-commit lag used only to
align windows is the measured 126-226 s bracket
(`studies/git1-double-landing-wave29-rework-1214.md:28`, 2026-12-14); git34's
commit 20:13:32Z to the batch start 20:15:42Z is 130 s, inside it (D).

### Table 4 — batch L3 is a debt sweep, not a release of the blocked stock

| Row | Seat | Filed (decode, D) | LANDED (B) | filed->landed (D) | Note |
|---|---|---|---|---|---|
| t_261214120752c98074 | git41 | 2026-12-14T12:07:52Z | 20:15:42-47Z | 29270-29275 s (8h08m) | old debt; seat still covered at probe (B) |
| t_261214193338996dbb | git34 | 2026-12-14T19:33:38Z | 20:15:42-47Z | 2394 s (39m54s, D; commit 20:13:32Z, M) | the route of a blocked seat; blocked row still held |
| t_26121418080906e9fe | git5 | 2026-12-14T18:08:09Z | 20:15:42-47Z | 7653-7658 s (2h08m) | seat reads zero-open, holds no blocked row (B) |

The batch's three rows are all old-filed debt landing late (D) — the same
debt-sweep shape as wave-29 (`studies/git1-double-landing-wave29-rework-1214.md:12,48`,
2026-12-14). It freed 3 seats and resolved 0 rows.

### Table 5 — post-batch seat states (tier B, probe bracket)

| Seat | State at probe | Reading |
|---|---|---|
| git41 | landed in L3, still covered (in the 14-seat doubles list) | a double: seat refilled, work in flight |
| git34 | landed in L3 (route), zero-open, still in B15 | the live two-gauge case, in this seat |
| git5 | landed in L3, zero-open, not blocked | idle seat — H01 (`burst/KIT_PREAMBLE.txt:19`) |
| git1,2,9,10,13,14,16,19,21,24,27,40,42 | in the 14-seat doubles list | blocked row + at least one more open goal |

Deciding numbers (recomputed 2026-12-14):

- **Resolution rate at probe = 0/15 = 0% in every band, and the zero is
  confirmed over a measured span.** The same 15 rows / 14 seats are named at
  2026-12-14T19:32:02Z (tier B), counted at the wave-32 probe (tier B) and
  named again at the wave-35 probe: 0 entries, 0 exits over >= 2625 s
  (43m45s, censored <= 3073 s at 20:23:15Z) while 11 rows landed around them
  (T8 + L3). The blocked stock is entry-only in this window — the same flow
  reading as `studies/git21-help-escape-resolution-rate-wave7-1214.md:123`
  (2026-12-14: "11 original seats blocked 15861 s with 2 entries and 0 exits"),
  now over an evening instead of a morning.
- **Seat-level routes = 4/14 = 28.6% of B15 seats in the evening (1/14 = 7.1%
  strictly inside the gap), and they are not resolutions.** git2, git14, git19
  and git34 landed replacement rows while their blocked rows stayed held;
  counting them as resolution would overstate the rate by 28.6 percentage
  points (4/14 vs 0/15) — the third evening instance of the false escape the
  wave-6, wave-7, wave-12 and wave-31 files each rejected.
- **The landing batch did not resolve any blocked row by proximity.** 11
  landings inside 28 s of commits (T8 23 s, L3 5 s) while all 15 blocked rows
  stayed blocked through the probe; batch membership is per-row READY state,
  not seat-neighbourhood (`studies/git40-help-escape-resolution-rate-wave12-1214.md:210-214`,
  2026-12-14).
- **Aging does not resolve, and now the ages are large.** The fresh cohort's
  lower bound aged 4.04x since the wave-6 probe and the aged cohort 3.75x, with
  0 resolutions at either age; the HELP7 lineage (git13 stamped
  2026-12-11T11:28:21Z) reads 80h47m+ with 0 exits
  (`studies/git34-pool-health-help-escalation-1212.md:36-64`, 2026-12-12).
- **Resolution, when ever observed, is mechanism-shaped.** The only measured
  100% path is DECIDED+re-pass: 11/11 in 1258 s (645 s + 613 s), 2026-12-11
  (`studies/help-release-outcomes-1210.md:22,26,33`, 2026-12-11). Repair reaches
  READY in 4849 s but the row stood 47129 s and never landed in-clone
  (2026-12-12, `studies/git4-help-ready-landing-1212.md:82-86,110-114`).
  Re-posting resolved 0/7 by 22.9 h (`studies/git34-pool-health-help-escalation-1212.md:11,64`,
  2026-12-12).
- **Route is the fastest false escape.** git34's seat routed in 130 s from
  commit to the batch (2394 s filed->landed, D) while its blocked row was held
  through both probes — the wave-35 instance of the 531 s route the wave-12
  file recorded for git40 (2026-12-14).

## Findings

F1. **The row-level resolution rate on wave-35 is 0/15 = 0% at the probe, in
   every HELP-age band, censored — and confirmed across >= 43m45s.** No blocked
   row carries a row-level LANDED stamp in this clone. The 15 ages (80h47m+
   for the HELP7 lineage, 11h43m-12h09m for the 08:14-08:33Z cohorts, >= 6h59m
   for git1/git9, 59m06s+ for git34) are lower bounds or brackets, never
   durations. The same set being named at three dated probes turns the single-
   instant censor into a measured entry-only stock.

F2. **Seat-level movement is real and is not row resolution.** 4/14 blocked
   seats (git2, git14, git19, git34) landed replacement rows in the evening and
   their blocked rows stayed held — the two-gauge split
   (`tests/test_help_blocked_release_1210.py:139,147`, 2026-12-11;
   `studies/git27-help-landed-recovery-1214.md:61-68`, 2026-12-14). Merging the
   gauges would report 28.6% resolved when 0/15 rows landed.

F3. **This seat git34 is the live case.** git34 was freed twice by landings —
   its wave-31 study row t_261214193338996dbb (commit 6fbca38 20:13:32Z, hub
   LANDED 20:15:42-47Z, filing->landed 2394 s, D) while its blocked row stayed
   held across the wave-31 and wave-35 readings (tier B) — and at the probe
   git34 reads zero-open AND blocked (tier B), the exact state H01 describes
   (`burst/KIT_PREAMBLE.txt:19`, 2026-12-14). A seat can be freed twice and
   carry its HELP original the whole time.

F4. **The evening's 11 landings were debt sweeps that passed the blocked stock
   by.** T8 (8 commits, 23 s) and L3 (5 s) landed 11 rows — old-filed debt
   (filed->landed 29270/7658/2394 s, D) — and 0 of them was a B15 row's own
   flip. Batch membership is per-row READY state; "a sweep is coming" is not a
   resolution mechanism.

F5. **Mechanism is the only measured resolver, and it must be chosen by ground
   kind, then verified by the row's own LANDED flip.** DECIDED+re-pass 11/11 in
   1258 s (2026-12-11); repair->READY 4849 s with 0/1 landed in 47129 s
   (2026-12-12); re-post 0/7 by 22.9 h (2026-12-12). For B15 the per-row
   grounds are NIC in this clone, so classification is the missing first step,
   not time — which is itself the finding.

F6. **The hub's open mix moved into refills, not escapes.** claimed19/todo26
   (wave-31 probe, tier B) -> claimed19/todo31 (wave-35 probe, tier B) with
   blocked pinned at 15: the evening's work landed seats' next rows while the
   blocked stock never moved. Post-batch seat states split three ways — git41
   still covered (double), git34 zero-open-while-blocked (route), git5 idle
   (zero-open, unblocked; H01 says fill it now) — and all three are seat gauges,
   none a row gauge.

## Ranked recipe: the wave-35 resolution rule (scored; winner named)

Weights: row-level correctness 0.30, seat utilisation 0.25, measurability 0.20,
cost/safety 0.15, falsifiability 0.10. Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Three-gauge close + ground-kind escape in the same wake: at every probe print (a) per-seat state (idle / double / zero-open-while-blocked), (b) the blocked-row count with HELP ages censored (`>=`), (c) routes on their own line; resolve a blocked row only by its own LANDED flip, and in the same wake apply the mechanism its ground names — gate-passing -> DECIDED+re-pass (1258 s), real ground -> repair+READY then land (4849 s to READY is not a close), FILES -> parser recompute / brief rewrite.** Deciding numbers: 0/15 rows resolved across three dated probes with 0 entries/0 exits over >= 2625 s while 4/14 seats routed in the evening; DECIDED 11/11 in 1258 s is the only measured 100% path (2026-12-11); aging 3.75-4.04x since wave-6 resolved nothing; the HELP7 lineage sat 80h47m+ with 0 exits (2026-12-12). | 5 | 5 | 4 | 4 | 5 | **4.65** |
| 2 | **Two-gauge report only (seat-free vs row-held), no per-row mechanism.** Correct gauges, leaves rows held and seats idle. This was the wave-12 and wave-31 winner; adopted as rule 1's first two lines, not instead of it. | 5 | 4 | 3 | 4 | 4 | **4.10** |
| 3 | **Measure-only: per-row HELP->escape clocks with censoring at each probe, bands by age; file nothing extra.** Correct clocks, no resolution. Adopted as rule 1's instrumentation. | 3 | 3 | 5 | 3 | 5 | **3.60** |
| 4 (REJECTED) | **Count routes / seat refills as resolution (report "landed a replacement" or "zero-open" as resolved).** Against: would report 4/14 = 28.6% resolved against 0/15 rows landed — a 28.6-point overstatement; repeats the error rejected in `studies/git21-help-escape-resolution-rate-wave7-1214.md:192` and `studies/git40-help-escape-resolution-rate-wave12-1214.md:281` (both 2026-12-14). | 1 | 5 | 4 | 2 | 2 | **2.85** |
| 5 (REJECTED) | **Wait for HELP age or the 24 h needs_lead clock to elapse before acting.** Against: the HELP7 cohort sat 22.9 h at 0/7 (2026-12-12); the Dec-11 lineage reads 80h47m+ with 0 exits; the fresh cohort aged 4.04x since wave-6 with 0 resolutions; contradicts H01 (`burst/KIT_PREAMBLE.txt:19`). | 1 | 2 | 2 | 5 | 2 | **2.15** |

Winner: rule 1. It is the only rule consistent with all four dated readings:
0/15 rows resolved with 0 entries/0 exits over >= 2625 s across the three
evening probes (B/M/D, 2026-12-14), 4/14 seats routed in the same evening
(M+B, 2026-12-14), DECIDED 11/11 in 1258 s (2026-12-11), and the HELP7
lineage at 80h47m+ with 0 exits (2026-12-12). DECIDED: rule 1, with rule 2's
two gauges as its first two printed lines, rule 3's clocks as its
instrumentation, and H01's fill-now applied to the idle zero-open git5 seat.

Measurable check (falsifier for wave-35): for each of the 15 B15 rows record
HELP stamp (or band label), next-route filed `at`, board `claimed_at` (or the
row-id filed decode, labelled), the row's own LANDED `at`, and still-blocked
y/n, in age bands (<1 h, 1-12 h, 12-24 h, >24 h). Rule 1 predicts: (a) no B15
row gains a LANDED flip without a DECIDED note or a new-sha READY on the row
itself; (b) the 4 routed seats' blocked rows stay held at the next two probes;
(c) the next probe reads blocked 15 again (0 entries, 0 exits) unless a
mechanism is applied. Two falsifiers: (a) a B15 row landing with no escape note
between HELP and LANDED — investigate as a phantom resolution (kit S01), not a
rule win; (b) the 4 routed rows' blocked rows never gaining a LANDED stamp by
the next two probes — rule 1's mechanism step is then not being executed and
routes are being misread as closure (same as G4's 47129 s standing READY).

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground, board `claimed_at`,
  per-row LANDED instants inside the batch windows, and the exact flip seconds
  of the 4 route rows are hub-side and not in this clone
  (`burst/supervisor.py:102-106` drops note `at`; `.superleader/` board DB is
  gitignored/absent, read 2026-12-14). Route legs are bounded by the batch
  windows (T8 23 s, L3 5 s) and the 126-226 s hub-lag bracket, never points.
- **The 15th row's seat is NIC.** 15 rows over 14 seats means one seat holds
  two HELP originals; the pairing is not in this clone. git40 is the
  documented repeat-round seat (rounds 1-4 on 2026-12-14) and is the
  conservative candidate, flagged as inference, not measurement.
- **Band membership uses the strongest dated lower bound, and row identity
  across waves is assumed for two seats.** git13 (stamped r14
  2026-12-11T11:28:21Z) and git21 (same window, unstamped) are banded D by
  their HELP7 lineage; if either blocked row is a different, newer row, that
  seat falls to its 08:31Z-band bound (git13) or to the H/M bands (git21) —
  the resolution reading is 0 either way, and the flag records the assumption.
- **The probe instant is bracketed, not stamped.** It lies after the batch
  close 2026-12-14T20:15:47Z and no later than this row's filing 20:23:15Z
  (row-id decode); all ages are computed at both bounds as a censored window.
- **git34's own blocked-row HELP stamp is NIC**; first observed blocked at the
  wave-31 hub window start 19:16:41Z (tier B), so its age is a lower bound
  (>= 59m06s at P0) with no upper bound inside 2026-12-14.
- **Wave labels differ between siblings for the same commits.** The
  19:29:15-38Z train's 8 commits are the wave-31 second batch in
  `studies/git3-double-landing-wave31-rework-1214.md:29` (2026-12-14) and the
  wave-32 landing train in `studies/git2-refill-claim-latency-wave32-1214.md:20`
  (2026-12-14); commit clocks (tier M) are used, not the labels.
- **Scoped landed counts are brief-tier bounds** (>=1815 at 19:16:28Z via the
  git3 study; >=1827 at probe, 3 new since 20:11:55Z, via this row's brief);
  the 9 landings between 19:32:02Z and 20:11:55Z are not attributed to a named
  wave in this clone.
- **Small n, one evening, censored.** B15 n=15 over 14 seats, of which 4 routes
  and 0 resolutions are observed; rates are probe readings of 2026-12-14
  evening, not fleet constants; seat states between probes are invisible.
- **Cohorts are not pooled.** The wave-5 stock, wave-6 blocked12, aged, fresh,
  HELP7, round-stamped, hours and mid-wave bands are reported separately;
  historical cohorts (DECIDED wave, git4, HELP7) price mechanisms only and are
  never added to B15's denominator.
- Fleet repo only; one new study file; no engine/bot code, keys or account ids.
  The `opencode.json` harness edit present in this worktree is pre-existing,
  not row work, and is never staged.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:30,73-77` (read 2026-12-14):
tool sources within 60 days of 2026-12-14; method sources within 2 years;
proven math any age.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_26121420231543a08b): batch 2026-12-14T20:15:42-47Z (git41/git34/git5, proofs PASS, git41 still covered); probe claimed19/todo31/blocked15; doubles git1,2,9,10,13,14,16,19,21,24,27,40,41,42; zero-open git5,34; blocked15 git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1827 (3 new since 20:11:55Z) | 2026-12-14 | Tier-B batch, probe, blocked set, seat states |
| S2 | `studies/git3-double-landing-wave31-rework-1214.md:29,78,95,127,138,152` : wave-31 hub window 19:16:41-19:32:02Z; probe claimed19/todo26/blocked15; the same blocked-15 set; doubles; zero-open 9 seats; scoped >=1815; git34's row t_261214193338996dbb filed 19:33:38Z, commit 6fbca38 20:13:32Z, filing->landed 2394 s; sweep cadence 910 s | 2026-12-14 | Named blocked set at 19:32:02Z; train T8; git34's route legs |
| S3 | `studies/git34-help-escape-resolution-rate-wave31-1214.md:3-4,53,79,86,90,190` : wave-31 probe 2026-12-14T04:18:25Z, 0/9 rows vs 2/9 routes (git41, git24), batch 04:12:13-04:13:10Z, blocked9, scoped >=1700 | 2026-12-14 | This seat's prior wave reading; two-gauge winner |
| S4 | `studies/git21-help-escape-resolution-rate-wave7-1214.md:4,26,56,185,189,195` : three-gauge close; 0/12 seats / 0/10 rows at wave-7, still 0/12 at 12:16:44Z; "11 original seats blocked 15861 s with 2 entries and 0 exits"; routes 3/12 = 25.0% | 2026-12-14 | Flow form; entry-only stock precedent |
| S5 | `studies/git40-help-escape-resolution-rate-wave12-1214.md:4,132,147,281` : 0/13 at 13:17Z vs 5/13 routes; git40 round-4 HELP 08:44:34Z; bands F 5h11m-5h13m, A 5h26m-5h27m then | 2026-12-14 | Wave-12 reading; round-stamp; rejected route-count rule |
| S6 | `studies/git24-help-escape-resolution-rate-wave6-1214.md:52-54,127-142` : 0/12 at 11:17Z vs 3/12 routes; F band ages 10440-10553 s then | 2026-12-14 | Aging multiplier baseline (4.04x / 3.75x) |
| S7 | `studies/git2-refill-claim-latency-wave32-1214.md:14,20,218` : wave-32 probe claimed16/todo30/blocked15, blocked15/14-seat HELP originals; train 19:29:15-38Z (n=8); BASE 04433be 19:38:32Z | 2026-12-14 | Second dated probe inside the zero-exit span |
| S8 | `studies/git27-help-landed-recovery-1214.md:61-68,140-146` : 5/5 topic seats landed 09:34:04-09:34:17Z and stayed blocked11 at 09:35:45Z; probe->filed median 36 s (n=5) | 2026-12-14 | Two-gauge split; refill speed |
| S9 | `studies/help-release-outcomes-1210.md:8,22,26,33` : 11 HELP-decisive rows landed 2026-12-11T00:17:08-00:17:56Z, 0 re-pushes; git36 HELP 23:56:10Z -> DECIDED 00:06:55Z -> LANDED 00:17:08Z; 1258 s = 645 + 613 | 2026-12-11 | The only measured 100% mechanism |
| S10 | `studies/git4-help-ready-landing-1212.md:82-86,110-114` + `studies/own-help-to-ready-1210.md:76-94` : git4 HELP 2026-12-11T11:23:39Z -> READY 12:44:28Z (4849 s), still blocked 2026-12-12T01:49:57Z (47129 s) | 2026-12-12 | READY is not a close; repair mechanism |
| S11 | `studies/git34-pool-health-help-escalation-1212.md:9,11,36-64` : HELP7 7 FILES rows rounds 11-15, 0/7 by 2026-12-12T10:24:31Z, ages 22.92-22.94 h; git13 r14 11:28:21Z stamped | 2026-12-12 | HELP7 lineage; re-posting does not resolve |
| S12 | `tests/test_help_blocked_release_1210.py:139,147` : git13 claimed a new row while the prior stayed blocked; "Seat-free is not row-released" | 2026-12-11 | Two-gauge term |
| S13 | `tests/test_git42_blocked_row_recovery_rate_1214.py:111,117,125-130` + `tests/test_git24_help_round4_escape_1214.py:68-71,139,143` : recovery = own LANDED flip; aged cohort git2/10/24 HELP 08:14Z-08:15Z, 0/3 at 08:23:11Z, ages 491-551 s | 2026-12-14 | Resolution definition; aged-cohort stamps (carrier tests; the study md files are absent in this checkout) |
| S14 | `studies/git16-help-escalation-threshold-1210.md:16,21-24` : HELP ask definition; repair as reset event; needs_lead at 4 counted asks or 24 h | 2026-12-10 | Terms; the clock rule 5 rejects |
| S15 | `studies/git22-zero-open-seat-detector-1210.md:25` : zero-open = todo+claimed+running = 0 | 2026-12-10 | Seat-gauge definition |
| S16 | `burst/KIT_PREAMBLE.txt:19` (H01): "a READY or blocked row frees its seat, not its assignee" | 2026-12-14 (read) | Rule under test; git5 idle gap |
| S17 | `burst/supervisor.py:102-106` : `notes_of` keeps `by`+note, drops event `at` | 2026-12-14 (read) | Why hub instants are unscanned |
| S18 | `tools/study_freshness_check.py:30,73-77,191-207` : age classes (tool 60 d, method 2 y); CLI `--today` | 2026-12-10 (read) | Dating rules |

Proven math (flagged, not counted): flow conservation on a stock (entries minus
exits on the same rows); ordinary median of a stated n; set intersections
B15 ∩ L3 = {git34} and B15 ∩ T8 = {git2, git14, git19}; censoring as lower
bound; interval arithmetic (2625/3073 s zero-exit span, 42174-42728 s,
43247-43755 s, 41473/41921 s, 290846-291239 s, 3546/3994 s, 25127/25247 s,
2394/130/135 s, 29270-29275 s, 7653-7658 s, 42174/10440 = 4.04,
43247/11520 = 3.75, 4/14 = 28.6%, 1/14 = 7.1%, 2394/1258 = 1.90,
291239/1258 = 231.5).

In-threshold tally: 18 dated rows, 2026-12-10 to 2026-12-14 (all within 60
days for tool rows; method rows within 2 years).

## CHECK

`test -f studies/git34-help-escape-resolution-rate-wave35-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-help-escape-resolution-rate-wave35-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git34-help-escape-resolution-rate-wave35-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row
(the pre-existing harness `opencode.json` edit is not row work and is never
staged).

## FILES

studies/git34-help-escape-resolution-rate-wave35-1214.md (new, this file only)