# SL-GOAL study: git21 HELP escape resolution rate — wave-21 cohort (fill3 cycle418)

Slug: `git21-help-escape-resolution-rate-wave21-1214` · Seat: git21 · Row: t_26121415505090ad03 (SL-GOAL fill3, cycle418)

Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T15:45:32-37Z (the wave-21 landing wave), the two prior dated probes 2026-12-14T14:00:22-26Z (wave-15) and ≈2026-12-14T14:15:31Z-14:22:36Z (wave-16), and the in-clone measurement ceiling HEAD `f1e3b3c` at 2026-12-14T16:58:34Z (1h12m57s-1h13m02s after the probe window).

FILES: studies/git21-help-escape-resolution-rate-wave21-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout
(measured 2026-12-14: `ls tools/` shows only `study_freshness_check.py`), so per the in-tree
precedent (`studies/git14-help-escape-resolution-rate-wave15-1214.md:10-13`, 2026-12-14) the
five-part note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git21 cycle418 allocation: the HELP escape
  **resolution** rate on the wave-21 cohort — of the 13 HELP-blocked rows present at the
  2026-12-14T15:45:32-37Z probe, how many have resolved (their own LANDED flip, per row-id) by
  the probe, by HELP-age band; what the 3-row landing wave (git21 t_261214121349b39b52,
  git22 t_261214124235a79d47, git38 t_2612140958097cbf00; proofs PASS) does and does not count
  as; how the blocked stock moved since the wave-15 (14:00:22-26Z) and wave-16 (≈14:15:31-
  14:22:36Z) probes; and what the in-clone measurement ceiling (HEAD 16:58:34Z) adds. Deliverable
  is this one new study file; no code, no other study, no engine/bot edit.
- **BEST**: reuse-after-audit, gap only. The definitions are already owned: resolution = the
  row's own LANDED flip and route ≠ resolution
  (`studies/git42-blocked-row-recovery-rate-1214.md`, `tests/test_git40_help_escape_latency_1214.py`,
  2026-12-14); the wave-6/7/8/12/15/16 cohort readings by
  `studies/git21-blocked-seat-recovery-wave6-1214.md`, `studies/git21-help-escape-resolution-rate-wave7-1214.md`,
  `studies/git14-help-escape-resolution-rate-wave8-1214.md`,
  `studies/git40-help-escape-resolution-rate-wave12-1214.md`,
  `studies/git14-help-escape-resolution-rate-wave15-1214.md` and
  `studies/git13-blocked-seat-recovery-wave16-1214.md` (all 2026-12-14); the zero-open refill
  mechanism (fill size = zero-open count) by
  `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:139` (2026-12-14); the historical
  escape mechanisms by `studies/help-release-outcomes-1210.md` (2026-12-11),
  `studies/git4-help-ready-landing-1212.md` and `studies/git34-pool-health-help-escalation-1212.md`
  (2026-12-12). Gap owned here: nobody has read the wave-21 probe as a **retention delta over
  both** wave-15 and wave-16, and nobody has counted **route events as a measured series**
  against the resolution rate at one probe — 42 pre-probe replacement rows landing on the 13
  blocked seats while 0/13 rows resolve. This file also owns the seat-level fact that git21
  (this seat) is the wave-21 routee for the **third** time today, and the counter-vs-ledger
  divergence in the inter-wave window.
- **DATA**: measured 2026-12-14 in this worktree at HEAD `f1e3b3c` (2026-12-14T16:58:34Z).
  Tier B = this row's brief (row t_26121415505090ad03): probe 15:45:32-37Z, claimed9/todo39/
  blocked13, doubles list, zero-open git21,22,38, 3 landed row ids, scoped landed >=1767
  (3 new since 15:40:42Z). Tier M = 176 row commits measured this run with `git log`
  (2026-12-14T08:00:00Z-16:58:34Z): seat, row id, commit instant, per-row route classification.
  Tier D = row-id filed-stamp decode (first 12 digits after `t_` = YYMMDDHHMMSS UTC) and
  interval arithmetic recomputed in one stdlib `datetime` pass. Tier P = the dated in-tree
  studies/tests listed in Sources. Per-row board `claimed_at`, per-row HELP note `at`/ground/
  round and per-row LANDED instants are NIC in this clone (`burst/supervisor.py:102-106` drops
  the event `at`; no board export), so every blocked-row age is a censored bound, never a point.
- **PLAN**: (1) pin B21, L3, Z, the doubles list and the two retention points; (2) classify every
  measured row commit 08:00Z-16:58Z as route (blocked13 seat) or free-seat, pre-probe vs
  post-probe; (3) compute the inter-wave ledger and reconcile it against the scoped-landed
  counter; (4) results tables with n + rates/medians, bounds never points; (5) ranked rule with
  deciding numbers, winner named; (6) limits/unscanned scope; (7) checker sub-agent runs the
  brief CHECK, the freshness check and the full suite, and holds each DONE-WHEN line against the
  file.
- **DONE-10/10**: this file exists with question, method (row sets + time fields + bands),
  results tables (n + medians/rates), ranked recipe with deciding numbers and a named winner,
  limits/unscanned scope; >=5 dated citations; `git status` shows only this file; full suite
  green with its last line carried on the RESULT line.

## Question

At the 2026-12-14T15:45:32-37Z probe, 13 rows sit HELP-blocked (git1,2,9,10,13,14,16,19,21,24,27,40,42)
while 3 rows land in the same window (git21, git22, git38). What is the HELP escape **resolution**
rate on this wave-21 cohort — how many of those 13 rows have actually resolved (own LANDED flip, per
row-id) by the probe, by HELP-age band — and what does the overlap {git21} count as?
Sub-questions: (a) is the wave-21 resolution rate non-zero at probe, or is 0/13 the honest reading?
(b) is the 1/13 escape this wave an improvement on wave-15's 2/13 and wave-12's 5/13, or a
landing-mix and refill artifact? (c) why does exactly this seat get refilled and the other twelve
never do, and what handling rule follows?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask
(`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10, via carriers); "open" for a
seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so
a blocked row does not count as open and the seat reads zero-open while still holding it.
**Resolution** = the blocked row's own LANDED flip, per row-id; **route / escape-by-land** = a
replacement row on the same seat lands while the blocked row stays held; **retained** = the row
still reads blocked at the later probe. The three are never pooled
(`tests/test_git40_help_escape_latency_1214.py:117`, `tests/test_git42_blocked_row_recovery_rate_1214.py:111`,
2026-12-14).

One-line answer: **the row-level resolution rate at the 2026-12-14T15:45:32-37Z probe is 0/13 = 0%
in every HELP-age band, censored — the 13 blocked rows are the same 13 that wave-15 and wave-16 read
(13/13 retained over 6310 s from 14:00:22Z and 4976-5406 s from the wave-16 bracket, with 0 exits in
23186 s since the 09:19:06Z probe), and no blocked row has its own LANDED flip in this clone. The
wave-21 escape is a route: B21 ∩ L3 = {git21}, 1/13 = 7.7% escape-by-land, while 2/3 of the batch
(git22, git38) is free-seat work. Route, not resolution, is the high-volume event: 42 replacement
rows landed on the 13 blocked seats before the probe (46 by the 16:58:34Z ceiling), 13/13 seats
routed, median 3 routes per seat, 25.1% of all pre-probe row commits. Counting the wave-21 route as
resolution would report 1/13 = 7.7% resolved against 0/13 rows landed. DECIDED: print RESOLVED /
ROUTE / RETAINED as three separate numbers at every probe; assign one explicit row-level escape per
blocked row per wake, chosen by the ground kind (gate-passing → DECIDED+re-pass, 1258 s; real
ground → repair+READY, 4849 s; FILES → rewrite), and stop letting the zero-open refill loop be the
only path that touches a blocked seat — it reaches 1/13 of the blocked stock at wave-21 (7.7%),
which is exactly the escape rate it is credited with.**

## Method

Row sets (all dates 2026-12-14; B = brief hub reading, M = commit measured this run, D = row-id
decode / derived, P = prior in-tree source):

- **Blocked set B21** (this allocation): git1,2,9,10,13,14,16,19,21,24,27,40,42. n=13, tier B,
  at probe 2026-12-14T15:45:32-37Z. Identical to the wave-15 set at 14:00:22-26Z (tier B/P,
  `studies/git14-help-escape-resolution-rate-wave15-1214.md:85`) and to the wave-16 set at ≈14:15:31-
  14:22:36Z (tier B/P, `studies/git13-blocked-seat-recovery-wave16-1214.md:157`).
- **Landed set L3** (this brief): git21 (row t_261214121349b39b52), git22 (t_261214124235a79d47),
  git38 (t_2612140958097cbf00). n=3, tier B, LANDED 2026-12-14T15:45:32-37Z; proofs PASS. The three
  commits are tier M: c606878 at 15:43:16Z, 59fc6b2 at 15:43:19Z, c3841c3 at 15:43:24Z (span 8 s).
- **Zero-open set Z** (this brief): git21, git22, git38. n=3, tier B, probe instant.
- **Doubles list D** (this brief, "cite, do not edit"): git1,2,9,10,13,14,16,19,21,24,27,40,42.
  n=13, tier B. Its semantics are undefined in-clone
  (`studies/git11-claimed-to-land-cycle-time-wave8-1214.md:163`, 2026-12-14), so it is used only as
  an exact label set. New at wave-21: D = B21 exactly (13/13 = 100% overlap), where wave-15's list
  carried git5 and omitted git14 and git40 and wave-16's carried git5 and omitted git13.
- **Intersection I**: B21 ∩ L3 = B21 ∩ Z = {git21}, n=1. B21 \ Z = B21 \ L3 = the other 12 seats,
  n=12.
- **Route-event series R (tier M, this run)**: every row commit on a B21 seat, measured with `git
  log` over 2026-12-14T08:00:00Z-16:58:34Z. n=46 events (42 of them at or before the probe window
  end 15:45:37Z), classified route by seat membership in B21 at the probe. Free-seat row commits
  are the remaining 125 pre-probe (167 − 42) and 130 all-day (176 − 46).
- **Prior blocked sets, used as retention points, not re-derived**: B11 at 09:19:06Z (11 seats,
  `tests/test_git14_blocked_plus_landed_seat_1214.py:123`), B12 at 12:16:44Z (B11 ∪ {git1},
  `studies/git14-help-escape-resolution-rate-wave8-1214.md:50-55`), B13 at 13:17Z (B12 ∪ {git9},
  `studies/git40-help-escape-resolution-rate-wave12-1214.md:52-57,87`), wave-15 at 14:00:22-26Z and
  wave-16 at ≈14:15:31-14:22:36Z (both B21, tier B/P).

Time fields: `t_HELP` (tier P cohort windows 08:14:00-08:15:00Z, 08:31:07-08:32:53Z, 08:44:34Z;
git21 ≥2026-12-12 per `studies/git21-help-escape-resolution-rate-wave7-1214.md:63`) →
`t_route` (tier M commit instant of the replacement row) → `t_hub` (tier B window 15:45:32-37Z) →
probe 2026-12-14T15:45:32-37Z → measurement ceiling HEAD 16:58:34Z. A leg whose either stamp is
absent is censored at the probe or the ceiling, reported as `>= X s` or as an interval, never
interpolated. Board `claimed_at` is unscanned everywhere.

Bands (by HELP age at the wave-21 probe; bounds over the 6 s probe window 15:45:32-37Z):

- **A aged (HELP 08:14:00-08:15:00Z)**: git2, git10, git24. Age 27032-27097 s
  (7h30m32s-7h31m37s). n=3.
- **F fresh (HELP 08:31:07-08:32:53Z)**: git13, git14, git16, git19, git27, git42. Age 25959-26070 s
  (7h12m39s-7h14m30s). n=6.
- **X git40 (round-4 stamp 08:44:34Z)**: age 25258-25263 s (7h00m58s-7h01m03s). n=1.
- **X git21 (band label only)**: first dated in-clone blocked probe 08:52:39Z, so ≥24773 s
  (6h52m53s) measured; the wave-7 file's bound (blocked since at least 2026-12-12) gives ≥63.8 h.
  Origin unscanned. n=1.
- **S git1 (no stamp; first seen blocked at 12:16:44Z)**: ≥12528 s (3h28m48s). n=1.
- **S git9 (no stamp; first seen blocked at 13:17Z)**: ≥8912 s (2h28m32s). n=1.

Total 3+6+1+1+1+1 = 13. Censoring: every age above is a lower bound at the probe; none of the 13
rows has a row-level LANDED stamp in this clone.

## Results

### Table 1 — resolution rate by HELP-age band at the 2026-12-14T15:45:32 probe

| Band | Rows (B21) | n | Resolved (own LANDED flip) | Rate | Routed in L3 | Route rate | Route events pre-probe (M) | Still blocked |
|---|---|---:|---|---:|---|---:|---:|---:|
| S newest (first seen 12:16:44Z / 13:17Z) | git1, git9 | 2 | 0 | 0/2 = 0% (censored) | 0 | 0/2 = 0% | 7 (git1 4, git9 3) | 2 |
| F fresh (08:31-08:33Z HELP) | git13,14,16,19,27,42 | 6 | 0 | 0/6 = 0% (censored) | 0 | 0/6 = 0% | 19 (git13 5, git14 4, git16 3, git19 3, git27 2, git42 2) | 6 |
| A aged (08:14-08:15Z HELP) | git2, git10, git24 | 3 | 0 | 0/3 = 0% (censored) | 0 | 0/3 = 0% | 10 (git2 5, git10 3, git24 2) | 3 |
| X band-stamped | git21, git40 | 2 | 0 | 0/2 = 0% (censored) | 1 (git21) | 1/2 = 50% (n=2) | 6 (git21 3, git40 3) | 2 |
| **Total B21** | **13 rows** | **13** | **0** | **0/13 = 0%** | **1** | **1/13 = 7.7%** | **42** | **13** |

Band route counts are seat-level counts over small n and are printed for completeness; the only
stable readings are the total route rate (1/13) and the route-event series in Table 4. Median
lower-bound HELP age over the 11 stamped rows (git1, git9, git21 excluded) = 25959 s = 7h12m39s.

### Table 2 — retention ledger: the blocked stock across seven dated probes (entries, exits, rates)

| Probe (2026-12-14) | Blocked set | n | Retained from prior | New | Exits (own LANDED flip) | Resolution since prior | Route events in that wave |
|---|---|---:|---|---:|---:|---|---:|
| 09:19:06Z | B11 | 11 | — | — | — | — | unscanned |
| hub 12:01:09-43Z (wave-7; probe bracket 12:01:43Z ≤ t < 12:16:44Z) | B12 = B11 ∪ {git1} | 12 | 11/11 (100%) | +git1 | 0 | 0/11 = 0% | 3 (git2, git21, git24) |
| 12:16:44Z (wave-8) | same 12 | 12 | 12/12 (100%) | 0 | 0 | 0/12 = 0% | 3 (git1, git13, git14) |
| 13:17:00Z | B13 = B12 ∪ {git9} | 13 | 12/12 (100%) | +git9 | 0 | 0/12 = 0% | 5 (git2, git10, git21, git24, git40) |
| 14:00:22-26Z (wave-15) | same 13 | 13 | 13/13 (100%) | 0 | 0 | 0/13 = 0% (2602 s since 13:17Z) | 2 (git14, git40) |
| ≈14:15:31-14:22:36Z (wave-16) | same 13 | 13 | 13/13 (100%) | 0 | 0 | 0/13 = 0% | 1 (git13) |
| 15:45:32-37Z (wave-21) | same 13 | 13 | 13/13 (100%) | 0 | 0 | 0/13 = 0% (6310 s since wave-15) | 1 (git21) |

Retention legs (tier D, recomputed 2026-12-14): wave-15 probe 14:00:22Z → wave-21 probe 15:45:32Z =
6310 s (1h45m10s) and 14:00:26Z → 15:45:37Z = 6311 s, 13/13 retained, 0 entries, 0 exits; wave-16
bracket 14:15:31Z-14:22:36Z → wave-21 probe = 4976-5406 s (1h22m56s-1h30m06s), 13/13 retained,
0 entries, 0 exits; the oldest in-clone probe 09:19:06Z → wave-21 probe = 23186 s (6h26m26s),
13/13 of the original 11 retained, +2 entries (git1, git9), 0 exits. Flow identity: the stock rose
11 → 13 by entries only; no landing wave, and no route event, removed a row.

### Table 3 — per-seat endpoint at the 15:45:32Z probe (B21; membership tier B, route counts tier M)

| Seat (band) | Blocked 09:19:06Z | Blocked 12:16:44Z | Blocked 13:17Z | Blocked 14:00:22Z | Blocked ≈14:15Z (wave-16) | In L3? | Zero-open at probe? | Pre-probe route events (M) | Endpoint |
|---|---|---|---|---|---|---|---|---:|---|
| git1 (S) | no | yes | yes | yes | yes | no | no | 4 | Retained since 12:16:44Z (≥3h28m48s) |
| git2 (A) | yes | yes | yes | yes | yes | no | no | 5 | Retained 7/7 probes |
| git9 (S) | no | no | yes | yes | yes | no | no | 3 | Retained since 13:17Z (≥2h28m32s) |
| git10 (A) | yes | yes | yes | yes | yes | no | no | 3 | Retained 7/7 probes |
| git13 (F) | yes | yes | yes | yes | yes | no | no | 5 | Retained 7/7 probes; routed in wave-16 too |
| git14 (F) | yes | yes | yes | yes | yes | no | no | 4 | Retained 7/7 probes; routed in wave-15 too |
| git16 (F) | yes | yes | yes | yes | yes | no | no | 3 | Retained 7/7 probes |
| git19 (F) | yes | yes | yes | yes | yes | no | no | 3 | Retained 7/7 probes |
| git21 (X) | yes | yes | yes | yes | yes | **yes** | **yes** | **3** | Route: refilled at wave-21; blocked row held ≥6h52m53s (≥63.8 h by the wave-7 bound) |
| git24 (A) | yes | yes | yes | yes | yes | no | no | 2 | Retained 7/7 probes |
| git27 (F) | yes | yes | yes | yes | yes | no | no | 2 | Retained 7/7 probes |
| git40 (X) | yes | yes | yes | yes | yes | no | no | 3 | Retained 7/7 probes; routed in wave-15 too |
| git42 (F) | yes | yes | yes | yes | yes | no | no | 2 | Retained 7/7 probes |

Structural split (the finding this study owns): B21 ∩ Z = B21 ∩ L3 = {git21}. The 1 zero-open
blocked seat (1/1 = 100%) was refilled; no non-zero-open blocked seat (0/12 = 0%) was. All 12
non-routed seats are in the doubles list D and all 13 of B21 are in D at this probe (D = B21
exactly), so the doubles label no longer separates the routed seat from the rest — the zero-open
split is the only discriminating one. The exact hypergeometric probability of a 1-of-13 seat
routing purely by chance is 1/C(13,1) = 1/13 = 7.7% (proven math), which is why the route rate
tracks the refill rule, not the blocked rows.

### Table 4 — route-event series on the 13 blocked seats (tier M, measured 2026-12-14)

| Measure | Value (pre-probe, ≤15:45:37Z) | Value (all-day, ≤16:58:34Z ceiling) |
|---|---:|---:|
| Row commits measured (`git log`, row-id commits only, 08:00:00Z onward) | 167 | 176 |
| Route events on B21 seats | 42 (25.1% of commits) | 46 (26.1%) |
| Seats with ≥1 route | 13/13 = 100% | 13/13 = 100% |
| Routes per seat (median / min / max) | 3 / 2 / 5 | 3 / 2 / 5 |
| Resolutions (own LANDED flip) | 0/13 = 0% | 0/13 = 0% |
| First route → probe span | 25288 s (7h01m28s) | — |
| Route-event inter-arrival gap (median / min / max) | 20 s / 2 s / 3606 s | 20 s / 2 s / 3606 s |
| Routes per blocked seat per hour of blocking | 0.46 (42 routes / 13 seats / 7.02 h) | 0.43 (46 routes / 13 seats / 8.24 h) |

Per-seat pre-probe counts (tier M): git13 5, git2 5, git1 4, git14 4, git9 3, git10 3, git16 3,
git19 3, git21 3, git40 3, git24 2, git27 2, git42 2 (sum 42). git21's three route instants:
52ce711 (row t_261214084339ebdc58) 11:13:00Z, 4c23860 (t_261214113431eb534f) 11:58:39Z, and this
row c606878 (t_261214121349b39b52) 15:43:16Z — 3 routes in a 4h30m16s span (16216 s) with the
blocked row held throughout. Post-probe routes measured at the ceiling (1h12m57s after the probe
window end): git13 16:13:24Z (76402bd, t_2612141422363ae33f), git14 16:13:32Z (f40132f,
t_261214141057b0899c), git19 16:28:12Z (05bdeab, t_261214124233bc7174), git16 16:43:40Z
(e5a39cc, t_2612141213441df426) — four more replacement rows on blocked seats, still zero
row-level LANDED flips. 59% of route-event gaps are ≤120 s: routes arrive in batch bursts, so the
fleet produces them cheaply.

### Table 5 — wave-21 landing composition (3 rows, hub 15:45:32-37Z; M + D)

| Row | Seat | Filed (D) | Commit (M) | filed→commit | Land (B) | Seat in B21? | Zero-open? | Counts as |
|---|---|---|---|---:|---|---|---|---|
| t_261214121349b39b52 | git21 | 2026-12-14T12:13:49Z | c606878, 15:43:16Z | 12567 s (3h29m27s) | 15:45:32-37Z | yes (X) | yes | **Route** |
| t_261214124235a79d47 | git22 | 2026-12-14T12:42:35Z | 59fc6b2, 15:43:19Z | 10844 s (3h00m44s) | 15:45:32-37Z | no | yes | Free-seat landing |
| t_2612140958097cbf00 | git38 | 2026-12-14T09:58:09Z | c3841c3, 15:43:24Z | 20715 s (5h45m15s) | 15:45:32-37Z | no | yes | Free-seat landing |

Commit span 8 s; commit→hub lag [128, 141] s (15:45:32Z − 15:43:24Z = 128 s; 15:45:37Z −
15:43:16Z = 141 s), which overlaps the [141, 222] s commit→hub lag measured for the wave-15 batch
(`studies/git14-help-escape-resolution-rate-wave15-1214.md:145`, 2026-12-14) at its lower bound.
All 3 landed rows are study rows, so the wave-21 batch is 100% study work: 1/3 = 33.3% a HELP-escape
land and 2/3 = 66.7% free-seat work. All three filed→commit legs are carried, not fresh
(3h00m44s-5h45m15s); the three filed→land legs belong to git22's claimed→land cycle-time row and are
cited as provenance only.

### Table 6 — inter-wave ledger and the scoped-landed counter (M vs B)

| Window (2026-12-14) | Row commits (M) | Route events (M) | Free-seat (M) | Counter leg (B) |
|---|---:|---:|---:|---|
| 14:00:26Z → 15:45:32Z (wave-15 probe → wave-21 probe), 1h45m06s | 18 | 3 (git13 14:13:15Z, git9 14:43:10Z, git21 15:43:16Z) | 15 | >=1749 → >=1767 (+18) |
| of which the named wave-16 batch, 14:13:04-16Z | 6 | 1 (git13) | 5 | >=1749 → >=1755 (+6 since 14:11:01Z) |
| of which the named wave-21 batch, 15:43:16-24Z | 3 | 1 (git21) | 2 | >=1767 (+3 since 15:40:42Z) |
| floor window 14:22:36Z → 15:40:42Z | 9 | 1 (git9) | 8 | +12 counted (1755 → 1767) |

Counter reconciliation is **not closed**: the counter's +12 over the floor window is 3 more than the
9 row commits measured on this branch in the same window (15 measured in the wider
[14:11:01Z, 15:40:42Z] window). The 3-row difference is not reproducible in this clone and is
reported as an unscanned divergence (see Limits); the counter is used only as a scope statement
(>=1767), never as a rate input. What the measured ledger does prove is the inter-wave route share:
3/18 = 16.7% of the rows that landed between the two probes were replacement rows on blocked seats.

### Deciding numbers (recomputed 2026-12-14)

- **Resolution rate at probe = 0/13 = 0% in every band**, censored; median lower-bound HELP age
  25959 s (7h12m39s) over 11 stamped rows. No B21 row has a row-level LANDED stamp in this clone.
- **Retention = 13/13 over 6310 s from wave-15 and 4976-5406 s from wave-16, with 0 exits**, and
  0 exits in 23186 s (6h26m26s) since the 09:19:06Z probe. The blocked stock grew 11 → 13 by
  entries only and no wave removed a row.
- **Route is 42 pre-probe events (46 by the ceiling) against 0 resolutions**: 13/13 blocked seats
  routed at least once, median 3 routes per seat, 25.1% of pre-probe row commits, 0.46 routes per
  blocked seat per hour. Route is the fleet's default HELP response and it has never once been a
  resolution.
- **The wave-21 escape rate (1/13 = 7.7%) equals the zero-open ∩ blocked fraction (1/13)**, and
  both equal wave-12's git40 escape (7.7%) and wave-16's git13 escape (7.7%). The wave "recovery"
  reading is the refill rule's reading, not a property of the blocked rows.
- **git21 is the repeat-route seat**: 3 routes in 4h30m16s while the seat holds one blocked row
  across all 7 dated probes. This study is itself the third of those routes (c606878), exactly as
  the wave-7 file was its own route artifact (`studies/git21-help-escape-resolution-rate-wave7-1214.md`,
  2026-12-14).
- **Post-probe evidence (tier M, 4377 s to HEAD) keeps the same endpoint**: 4 more routes, 0
  resolutions. The measurement ceiling already falsifies "the wave-21 route was a recovery".

## Findings

F1. **The wave-21 row-level resolution rate is 0/13 = 0% at the 15:45:32Z probe, in every
   HELP-age band, censored.** No blocked row carries a row-level LANDED stamp in this clone. The
   13 ages (≥7h30m for 3 rows, ≥7h12m39s for 6, ≥7h00m58s for git40, ≥6h52m53s measured and
   ≥63.8 h by the prior bound for git21, ≥3h28m48s for git1, ≥2h28m32s for git9) are lower
   bounds. "0 resolved" is not "none will resolve"; it is "no escape mechanism has been applied to
   any of them in this clone."

F2. **The blocked stock is entry-only across the whole measured morning.** 11 seats blocked at
   09:19:06Z are still blocked 23186 s (6h26m26s) later; +git1 by 12:16:44Z; +git9 by 13:17Z; zero
   exits at every one of the seven dated probes. This is a stock-flow identity, not an opinion:
   a 3-row landing wave cannot lower a blocked stock unless one of those rows is a blocked row.

F3. **Route, not resolution, is the volume event — 42 pre-probe events against 0 resolutions.**
   13/13 blocked seats landed at least one replacement row before the probe (median 3, max 5 for
   git13 and git2), 25.1% of all pre-probe row commits, 0.46 routes per blocked seat per hour,
   with route-event gaps at a median of 20 s. Every earlier wave file counted route events inside
   one wave (3, 3, 3, 5, 2, 1); measured as a series over the morning the ratio is 42:0 pre-probe
   (46:0 by the ceiling). A lead
   who watches lands-per-wave sees a busy fleet recovering; the row ledger sees zero.

F4. **The wave-21 escape is a route and the escape rate is the refill rate.** B21 ∩ L3 = B21 ∩ Z
   = {git21}: the only blocked seat refilled is the only zero-open blocked seat, 1/1 = 100% of
   that cell, 0/12 of the rest. git21 was not zero-open at wave-15 (git14,39,40 were) nor at
   wave-16 (git11,13,33,35,44,48); it reads zero-open at wave-21 after its 11:58:39Z replacement
   row had landed (tier B reading; the rows it held in between are unscanned), so the seat entered
   the refill path by routing and the refill then produced another route. Reporting the wave as
   "1 escape" without the endpoint label reads 7.7% recovery against 0/13 rows landed.

F5. **git21 is the repeat-route case and this study is its own artifact.** The seat landed
   52ce711 (11:13:00Z), 4c23860 (11:58:39Z) and this row (c606878, 15:43:16Z) while holding one
   blocked row across all seven probes, and it routed in wave-6 and wave-7 as well
   (`studies/git21-blocked-seat-recovery-wave6-1214.md:90`, `studies/git21-help-escape-resolution-rate-wave7-1214.md:99`).
   A seat can be "recovered" repeatedly in one day and never resolve; route recurrence is not a
   recovery trend.

F6. **The refill loop is blind to 12 of the 13 rows that need it.** A blocked-only seat reads
   zero-open and gets refilled (1/1 here); a seat holding blocked plus other open rows (12/13) is
   never refilled and no loop in this clone schedules its blocked row. 92.3% of the blocked stock
   therefore sits outside the refill path entirely: the routes land on the seats the loop can see,
   never on the rows it cannot, which is why 42 refill events moved 0 rows.

F7. **Resolution is mechanism-shaped, not age-shaped.** The only measured 100% exit is
   DECIDED+re-pass, 11/11 in 1258 s (`studies/help-release-outcomes-1210.md`, 2026-12-11); repair
   to READY takes 4849 s and still may not land (47129 s standing READY,
   `studies/git4-help-ready-landing-1212.md`, 2026-12-12); re-posting resolves 0/7 by 22.9 h
   (`studies/git34-pool-health-help-escalation-1212.md`, 2026-12-12). Ten of the 13 wave-21 rows
   are now 7h+ old and the two youngest (git9 ≥2h28m32s, git1 ≥3h28m48s) are the newest entries,
   not the nearest to escape. Waiting is the one rule the data keeps rejecting.

F8. **The hub scoped-landed counter does not close against a single worktree's ledger.** +12
   counted over the 14:22:36Z-15:40:42Z floor window against 9 measured row commits (15 in the
   wider [14:11:01Z, 15:40:42Z] window). The 3-row gap is unscanned here; every prior wave file
   used the counter as a scope number without this check. It stays a scope statement
   (>=1767), never a rate input.

## Ranked recipe: the wave-21 triage rule (scored; winner named)

Weights: row-level correctness 0.30, seat utilisation 0.25, measurability 0.20, cost/safety 0.15,
falsifiability 0.10. Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Row-level escape queue + three-gauge print. At each probe print RESOLVED (blocked rows with their own LANDED flip), ROUTE (seats refilled while the row stayed held) and RETAINED (B_now ∩ B_prev) as three numbers. Then assign one explicit row-level escape per blocked row per wake, chosen by the ground kind (gate-passing → DECIDED+re-pass 1258 s; real ground → repair+READY 4849 s; FILES → parser/brief rewrite), and stop gating escapes on the zero-open refill: the refill reached 1/13 of the blocked stock and produced 1 of the 42 routes.** Deciding numbers: 0/13 resolved with 1/13 routed at wave-21 and 0 exits over 23186 s; 42 pre-probe routes vs 0 resolutions; B21 ∩ Z = B21 ∩ L3 = {git21}; 12/13 blocked seats never refilled. | 5 | 5 | 5 | 4 | 5 | **4.85** |
| 2 | **Mechanism-first classification then escape: quote ground + kind on first HELP; FILES → parser/brief rewrite same wake; real ground → repair+READY or DECIDED+re-pass; kinds 3-5 → git16 ladder.** Correct mechanism, but needs per-row grounds, which are NIC for B21. Adopted as rule 1's per-row action, not instead of it. | 5 | 4 | 3 | 4 | 4 | **4.10** |
| 3 | **Measure-only: per-row HELP→escape clocks with censoring at each probe, bands by age; file nothing extra.** Correct clocks, leaves seats idle and rows held. Adopted as rule 1's instrumentation. | 3 | 3 | 5 | 3 | 5 | **3.60** |
| 4 (REJECTED) | **Count the seat route as resolution ("it landed a replacement row, so it is handled").** Against: reports 1/13 = 7.7% resolved against 0/13 rows landed, and wave-12 would have reported 5/13 = 38.5% while the blocked set was unchanged; repeats the seat-vs-row error in `tests/test_help_blocked_release_1210.py:147` (2026-12-11) and `studies/git27-help-landed-recovery-1214.md` (2026-12-14). | 1 | 5 | 4 | 2 | 2 | **2.85** |
| 5 (REJECTED) | **Wait for HELP age to elapse / re-post before acting.** Against: 0 exits over 23186 s with 42 routes; 0/7 FILES rows at 22.9 h; 10/13 rows now ≥7h; the two youngest are new entries, not near escape. Contradicts H01 (`burst/KIT_PREAMBLE.txt:19`) and would add an age cap the brief did not ask for (exam class 11). | 1 | 2 | 2 | 5 | 2 | **2.15** |

Winner: rule 1. It is the only rule consistent with every dated reading: 0/13 resolved with 1/13
routed at the 2026-12-14T15:45:32Z probe; 13/13 retained with 0 exits over 6310 s from wave-15 and
23186 s from 09:19:06Z; 42 pre-probe route events (46 by the ceiling) against 0 resolutions; and
historical escapes only after an explicit mechanism (1258 s DECIDED+re-pass, 22.9 h of re-posting
with 0/7). DECIDED: rule 1, with rule 2's ground classification applied to the 13 rows this wake
and rule 3's clocks as instrumentation.

Measurable check (falsifier for wave-21): at the next probe record, per B21 row, the seat's
zero-open status, whether the seat was refilled, the count of route events on that seat since
wave-21, and whether the blocked row has its own LANDED flip or a DECIDED/repair note. Rule 1
predicts: (a) refills will keep landing only on zero-open blocked seats and those rows will stay
blocked (git21's 3-route pattern is the prediction); (b) none of the 12 non-zero-open rows will
resolve until a DECIDED/repair note appears on it; (c) the blocked stock will not fall while exits
are 0. Two falsifiers: a B21 row landing with no escape note between HELP and LANDED is a phantom
resolution (kit S01), not a rule win; the 12 non-zero-open rows gaining no mechanism by the next
two probes means rule 1's scheduling step is not being executed and the same stock will simply
persist.

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground/round, board `claimed_at`, per-seat LANDED
  instants inside the 15:45:32-37Z window and gate states are hub-side and not in this clone
  (`burst/supervisor.py:102-106` drops the note `at`; no board export, read 2026-12-14). Route legs
  are inside a 6 s probe window and an 8 s commit span (bounds, never points); no landing order is
  claimed. The tier-M commit instants are provenance, not the hub LANDED stamp.
- **The blocked13 is a seat list, not a row list.** Row-level persistence is proven for the 11
  stamped rows via the band origins plus the probe lists; git1 and git9 have no HELP stamp (their
  ages are lower bounds from first-seen probes) and git21's origin is a band label plus the ≥2026-12-12
  bound in `studies/git21-help-escape-resolution-rate-wave7-1214.md:63`. None of the three has a
  HELP-original row id in this clone, so its row is censored, not counted as resolved.
- **No blocked row's own id is known here.** The 42 pre-probe route events are classified by seat
  membership in B21 at the probe; a row id for the blocked row itself is NIC, so "route" rests on
  the seat still appearing in the blocked list at the same probe (tier B), which is the same
  evidence shape wave-15 and wave-16 used.
- **The wave-16 probe instant is bracketed** (≈14:15:31Z-14:22:36Z, from its window end to its row
  filing bound, `studies/git13-blocked-seat-recovery-wave16-1214.md:181`), so the 4976-5406 s
  retention leg carries that bracket; the wave-15→wave-21 leg (6310-6311 s) is exact.
- **Post-probe observations are tier M only.** The 4 routes at 16:13-16:43Z are commit instants on
  blocked seats; their blocked-row status after the probe is unscanned (no board read between
  15:45:37Z and the 16:58:34Z ceiling), so they are reported as route events and as counter-evidence
  to "the wave-21 route was a recovery", never as resolutions.
- **The scoped-landed counter is not closed** (F8): +12 counted vs 9 measured row commits in the
  floor window, a 3-row divergence not reproducible in one worktree (rows landed off this branch,
  non-row events, or a hub-side count rule). Used only as the scope statement >=1767.
- **"Doubles" semantics undefined in-clone.** At wave-21 the list equals B21 exactly, a label
  relation only; it is not used as a band or a rate (contrast wave-16, where the doubles flag was
  the only per-seat attribute its brief exposed).
- **Small n, one morning, one fleet, censored.** B21 n=13 (S 2, F 6, A 3, X 2); route events n=42
  pre-probe; one probe instant with a 6 s window. Cohorts are compared by set identity across
  probes, never pooled; historical mechanisms (DECIDED, git4, HELP7) price escapes and are never
  added to the B21 denominator. Rates are probe-instant readings of 2026-12-14, not fleet
  constants.
- **Out of scope.** Engine/bot code, keys, account ids and network are untouched; the three
  filed→land legs belong to git22's row and are cited as provenance; the wave-21 batch's own
  proofs are the brief's PASS reading, not re-run here. Fleet repo only; one new study file.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:30,73-78` (read 2026-12-14): tool sources within
60 days of 2026-12-14; method sources within 2 years; proven math any age.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_26121415505090ad03): probe 2026-12-14T15:45:32-37Z, claimed9/todo39/blocked13, doubles list, zero-open git21,22,38, 3 landed row ids (git21 t_261214121349b39b52, git22 t_261214124235a79d47, git38 t_2612140958097cbf00, proofs PASS), scoped landed >=1767 (3 new since 15:40:42Z), gap-only vs landed rows | 2026-12-14 | Tier-B probe, blocked set, zero-open, landing wave |
| S2 | `git log` measured this run in this worktree at HEAD `f1e3b3c` (2026-12-14T16:58:34Z): 167 row-id commits pre-probe and 176 all-day over 2026-12-14T08:00:00Z-16:58:34Z; 42 pre-probe and 46 all-day route events on B21 seats (per-seat counts in Table 4); wave-21 batch commits c606878 (git21) 15:43:16Z, 59fc6b2 (git22) 15:43:19Z, c3841c3 (git38) 15:43:24Z; post-probe routes 76402bd (git13) 16:13:24Z, f40132f (git14) 16:13:32Z, 05bdeab (git19) 16:28:12Z, e5a39cc (git16) 16:43:40Z | 2026-12-14 | Tier-M route series, batch roster, ceiling |
| S3 | `studies/git14-help-escape-resolution-rate-wave15-1214.md:85,147,152-155,190,201`: probe 14:00:22-26Z, blocked13 (same 13 ids), 0/13 resolved, 2/13 routed (git14, git40), 11/11 retained over 16876 s with 0 exits, zero-open∩blocked = {git14, git40}, hub lag 141-222 s | 2026-12-14 | Retention point 1; route-rate comparator |
| S4 | `studies/git13-blocked-seat-recovery-wave16-1214.md:157,182,206,244-247`: probe ≈14:15:31-14:22:36Z, blocked13 (same 13), 1/13 escape-by-land (git13), 6 lands 14:15:20-31Z, scoped landed >=1755 (6 new since 14:11:01Z) | 2026-12-14 | Retention point 2; escape-rate comparator |
| S5 | `studies/git40-help-escape-resolution-rate-wave12-1214.md:52-57,87`: probe 13:17Z, blocked13, 0/13 resolved, 5/13 routed; wave-12's git40 escape-by-land | 2026-12-14 | Earlier probe; 7.7% escape precedent |
| S6 | `studies/git14-help-escape-resolution-rate-wave8-1214.md:50-55`: probe 12:16:44Z, blocked12 = B11 ∪ {git1}, 0/12 resolved | 2026-12-14 | git1's first-seen bound; retention point |
| S7 | `studies/git21-help-escape-resolution-rate-wave7-1214.md:55,63,99,136,156`: hub 12:01:09-43Z, 0/12 seat and 0/10 named-row resolutions, 3/12 routed (git2,21,24), git21 blocked since at least 2026-12-12, git21 route recurrence 9/14 events | 2026-12-14 | This seat's prior rounds; git21 origin bound |
| S8 | `studies/git21-blocked-seat-recovery-wave6-1214.md:90`: wave-6 3/12 escape-by-land (git2, git21, git24) inside 10:46Z-11:15Z | 2026-12-14 | git21's earlier route; same-slug precedent |
| S9 | `tests/test_git14_blocked_plus_landed_seat_1214.py:102,122-123,157-174`: probe 09:19:06Z, blocked11 list, blocked stock 9→11 with no exits, git14 blocked-plus-landed | 2026-12-14 | Oldest in-clone probe; retention series |
| S10 | `tests/test_git40_help_escape_latency_1214.py:117,171`: escape endpoints land/unblock/route kept apart; route 531 s while the row stayed blocked ≥485 s | 2026-12-14 | Endpoint discipline; false escape |
| S11 | `tests/test_git42_blocked_row_recovery_rate_1214.py:111`: recovery counted strictly by the row's own LANDED flip | 2026-12-14 | Resolution definition |
| S12 | `studies/help-release-outcomes-1210.md`: git36 HELP 23:56:10Z → DECIDED 00:06:55Z → LANDED 00:17:08Z (1258 s = 645 + 613), 11/11 in the DECIDED wave | 2026-12-11 | The only measured 100% exit mechanism |
| S13 | `studies/git4-help-ready-landing-1212.md`: git4 HELP → READY 4849 s, still blocked 47129 s later | 2026-12-12 | READY is not LANDED |
| S14 | `studies/git34-pool-health-help-escalation-1212.md`: HELP7 7 FILES rows, rounds 11-15, 0/7 by 22.9 h | 2026-12-12 | Re-posting does not resolve |
| S15 | `tests/test_help_blocked_release_1210.py:139,147`: a seat claimed a new row while its prior row stayed blocked; seat-free ≠ row-released | 2026-12-11 | Two-gauge term |
| S16 | `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:139,163`: fill size = the zero-open count; doubles list undefined in-clone | 2026-12-14 | Refill mechanism; doubles caveat |
| S17 | `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14): a READY or blocked row frees its seat, not its assignee | 2026-12-14 (read) | Rule under test |
| S18 | `burst/supervisor.py:102-106` (read 2026-12-14): `notes_of` keeps `by`+note and drops the event `at` | 2026-12-14 (read) | Why hub instants are unscanned |
| S19 | `tools/study_freshness_check.py:30,73-78` (read 2026-12-14): age classes (tool 60 d, method 2 y) | 2026-12-14 (read) | Dating rules |

Proven math (flagged, not counted): flow conservation (a stock changes only by entries minus
exits on that row); set intersections B21 ∩ L3 = B21 ∩ Z = {git21} and the 12-seat complement;
set identity B21 = B15 = B16; ordinary median of a stated n (25959 s over 11 stamped rows; 3 routes
per seat over 13); censoring as lower bound; interval arithmetic (6310, 6311, 4976-5406, 23186,
25288, 16216, 4377 s; 25959-26070, 27032-27097, 25258-25263, 24773, 12528, 8912 s; lag 128-141 s;
legs 12567, 10844, 20715 s; 0/13 = 0%, 1/13 = 7.7%, 3/13 = 23.1%, 2/3 = 66.7%, 1/3 = 33.3%,
3/18 = 16.7%, 25.1%, 26.1%, 13/13 = 100%, 12/13 = 92.3%, 0.46 and 0.43 routes/seat/h,
1/C(13,1) = 7.7%).

In-threshold tally: 19 dated sources, 2026-12-11 to 2026-12-14 (all within 60 days for tool rows;
method rows within 2 years).

## CHECK

```sh
test -f studies/git21-help-escape-resolution-rate-wave21-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-help-escape-resolution-rate-wave21-1214.md) -ge 5 && python3 -m pytest -q
```

Freshness: `python3 tools/study_freshness_check.py studies/git21-help-escape-resolution-rate-wave21-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row; the pre-existing
harness `opencode.json` edit is restored to HEAD and never staged.

## FILES

studies/git21-help-escape-resolution-rate-wave21-1214.md (new, this file only)