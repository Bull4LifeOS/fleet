# SL-GOAL study: git10 HELP escape resolution rate — wave-38 cohort (fill5 cycle449)

Slug: `git10-help-escape-resolution-rate-wave38-1214` · Seat: git10 · Row: `t_2612142121456922b4` (SL-GOAL fill5, cycle449)
Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T21:16:10Z-20Z (tier B, this row's brief); the 5-row landing batch at commit stamps 2026-12-14T21:13:37Z-49Z (tier M, `git log` this run); freeze `date -u` 2026-12-14T22:02:35Z.

FILES: studies/git10-help-escape-resolution-rate-wave38-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (measured 2026-12-14, `ls tools/` holds only `study_freshness_check.py`; same
reading restated 2026-12-12 in-tree, e.g. `studies/git47-wave186-landing-1212.md:15`), so
per the in-tree precedent (`studies/git40-help-escape-resolution-rate-wave12-1214.md:8-13`,
2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git10 fill5-cycle449 allocation: the HELP
  escape resolution rate on the wave-38 cohort — of the 15 HELP rows / 14 seats present at
  the 2026-12-14T21:16:10Z-20Z probe, how many resolve (own LANDED flip) by probe, by
  HELP-age band; what the batch that emptied seats git1,2,3,4,10 at commit stamps
  21:13:37Z-49Z does and does not count as; and which single handling rule follows with
  deciding numbers. Deliverable is this one new study file; no code, no other study touched.
- **BEST**: reuse-after-audit, gap only. Mechanism and legs already owned:
  `studies/git40-help-escape-resolution-rate-wave12-1214.md` (2026-12-14, 0/13 resolved vs
  5/13 routed; two-gauge rule), `studies/git14-help-escape-resolution-rate-wave15-1214.md`
  (2026-12-14, 0/13 vs 2/13; retention ledger 16876/6218/2602 s; 2/2 zero-open blocked
  seats routed vs 0/11), `studies/git34-help-escape-resolution-rate-wave31-1214.md`
  (2026-12-14, 0/9 resolved, 2/9 routed), `studies/git16-blocked-seat-recovery-wave33-1214.md`
  (2026-12-14, E5 retention ledger 08:52:39Z→16:58:01Z, 0 exits), and
  `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14, escape endpoints
  land/unblock/route). Gap owned here: nobody has read the wave-38 probe (21:16:10Z-20Z,
  blocked15/14 seats) against the measured landing batch (commit stamps 21:13:37Z-49Z) to
  give the resolution rate its third consecutive evening measurement, and nobody has tied
  the three zero-open blocked seats {git1, git2, git10} to the batch as a *route* reading
  (3/3) against the 11 non-routed blocked seats (0/11).
- **DATA**: measured 2026-12-14 in this worktree at HEAD `606b1c1`. Tier B = brief-supplied
  hub readings (probe 21:16:10Z-20Z: claimed17/todo29/blocked15; doubles
  git9,10,13,14,16,19,21,24,27,34,40,41,42; zero-open git1,2,3,4,10; blocked15/14-seat HELP
  originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1836, 5 new since
  21:13:28Z). Tier M = commit stamps and row-id decodes recomputed 2026-12-14 with `git log`
  and one `datetime` script. Hub `claimed_at`, per-row HELP `at`, per-row LANDED instants and
  gate states are unscanned: not in this clone (`burst/supervisor.py:102-106` `notes_of`
  drops the event `at`; `.superleader/` board DB gitignored/absent). Blocked-row resolution
  is therefore reported as censored bounds, never as points.
- **PLAN**: (1) pin B15 (15 rows / 14 seats) and the measured batch and their intersection;
  (2) recompute ages, retention intervals and replacement-row legs from the quoted clocks;
  (3) results tables with n + rates/medians, bounds never points where the stamp is a
  window; (4) ranked resolution rule with deciding numbers; (5) limits/unscanned scope;
  (6) checker sub-agent runs the brief CHECK + freshness + suite.
- **DONE-10/10**: this file exists; >=5 dated citations; question, method (row sets + time
  fields, bands), results tables (n + medians/rates), ranked recipe with deciding numbers,
  limits stated; `git status --porcelain` shows only this file; full suite green.

## Question

At the 2026-12-14T21:16:10Z-20Z probe, 15 rows sit HELP-blocked on 14 seats
(git1,2,9,10,13,14,16,19,21,24,27,34,40,42) while a five-row landing batch emptied seats
git1,2,3,4,10 (commit stamps 2026-12-14T21:13:37Z-49Z; the brief's own reading window is
21:16:10Z-20Z, "scoped landed >=1836, 5 new since 21:13:28Z"). What is the HELP escape
resolution rate on this wave-38 cohort — i.e. how many of those 15 blocked rows have actually
resolved (own LANDED flip, per row-id) by the probe, by HELP-age band — and what does the
overlap {git1, git2, git10} (blocked seats that also landed a row in the batch) count as?
Sub-questions: (a) is the resolution rate non-zero at probe, or is 0/15 the honest reading?
(b) does seat-level routing inflate the row-level rate, and by how much? (c) what handling
rule follows, with deciding numbers?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask
(`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is
`todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a
blocked row does not count as open and the seat reads zero-open while still holding it.
Recovered/resolved = the row's own LANDED flip observed per row-id; a replacement row landing
on the seat, a new READY, and a status relabel are not recovery
(`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14, escape endpoints
land/unblock/route kept separate; `studies/git42-blocked-row-recovery-rate-1214.md`,
2026-12-14). "Route" = the seat is refilled with a replacement row while the blocked row
still stands; "doubles" is this brief's word and is undefined in-clone (as
`studies/git11-claimed-to-land-cycle-time-wave16-1214.md:415` records for the same word in
earlier briefs), so the second row's kind on a doubled seat is unscanned.

One-line answer: **the row-level resolution rate at the 2026-12-14T21:16:10Z-20Z probe is
0/15 = 0% in every HELP-age band, censored; no blocked row has its own LANDED flip in this
clone. Seat-level recovery did happen — 3/14 = 21.4% of the blocked seats (git1, git2, git10)
landed replacement rows in the 21:13:37Z-49Z batch while their blocked rows stayed held —
but that is a route, not a resolution, and counting it as one would report 3/14 (21.4%)
resolved when the truth is 0/15 rows landed. The route split is 3/3 of zero-open blocked
seats vs 0/11 of the rest. DECIDED: print the two gauges side by side (seat-free vs
row-held, with route on its own line) and close each blocked row only by its own LANDED
flip.**

## Method

Row sets (all dates 2026-12-14; B = brief hub reading, M = measured in clone via `git log`,
D = `datetime`-derived interval, recomputed 2026-12-14):

- **Blocked set B15** (this allocation): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 — 14
  seats carrying 15 blocked rows, tier B, at probe 21:16:10Z-20Z. Per-row HELP `at`, grounds
  and gate states are NIC in this clone.
- **Landed batch L5** (tier M, commit stamps; tier B, brief reading window): five commits
  `03df352`, `edd0755`, `2dfc7c6`, `5a2961e`, `2d36206` at 2026-12-14T21:13:37Z, 21:13:40Z,
  21:13:43Z, 21:13:46Z, 21:13:49Z — seats git3, git2, git4, git1, git10 (the brief names
  git1,2,3,4,10). Batch commit span 12 s. `git rev-list --count --since=2026-12-14T21:13:28Z`
  = 5 at the probe and 6 at the freeze (the 6th, `606b1c1` at 21:29:23Z, landed after the
  probe), matching the brief's "5 new since 21:13:28Z".
- **Intersection I3 = B15 ∩ L5**: {git1, git2, git10}, n=3, tier B+M. These three seats
  landed a replacement row in the batch while still holding a blocked row — the route
  reading. They are exactly the zero-open blocked seats: B15 ∩ zero-open{git1,2,3,4,10} =
  {git1, git2, git10}; {git3, git4} are zero-open and hold no blocked row.
- **Complement C11**: B15 \ L5 = {git9,13,14,16,19,21,24,27,34,40,42}, n=11. These seats are
  not in the batch; their blocked rows are censored with no escape mechanism applied.
- **Doubles read** (tier B, semantics unscanned): 13 doubled seats
  (git9,10,13,14,16,19,21,24,27,34,40,41,42), of which 12 are blocked (B15 ∩ doubles = the
  12 seats above minus git41) and exactly one doubled seat (git41) is not blocked. B15 \
  doubles = {git1, git2}: these two hold exactly one row — the blocked one. Arithmetic
  consequence stated as a bound, not a fact: 15 rows on 14 seats means exactly one blocked
  seat holds two blocked rows; the seat is NIC (see Limits), and if the doubles list is
  exhaustive for two-row seats the candidates are the 12 blocked ⋂ doubles seats.
- **Prior cohorts reused as mechanism data, never pooled**: wave-12 (git40, probe 13:17Z,
  blocked13, 0/13 resolved, 5/13 routed), wave-15 (git14, probe 14:00:22Z-26Z, blocked13,
  0/13 resolved, 2/13 routed), wave-31 (git34, blocked9, 0/9 resolved, 2/9 routed), wave-33
  (git16, blocked13, 0/13 escaped), wave-32 (git2 brief, blocked15 already, probe counts
  claimed16/todo30/blocked15), and the day-long retention ledger lines quoted in Results.

Time fields: `t_HELP` (B; cohort windows or band labels, never per-row points in this clone)
-> `t_escape` (DECIDED / repair / new READY / route) -> `t_LANDED` (M for the batch rows'
  commits; NIC for blocked rows) -> probe 21:16:10Z-20Z. A leg whose either stamp is absent
  is censored at the probe and reported as `>= X s`, never interpolated.

Bands (by HELP age at the 2026-12-14T21:16:10Z-20Z probe; ages are lower bounds over the
10 s window, tier D):

- **F fresh round-4** (HELP 2026-12-14T08:31:07Z-08:32:53Z, tier B via
  `tests/test_git16_blocked_seat_workload_1214.py:143`): git13,14,16,19,27,42 — age
  45807-45903 s (12h43m27s-12h45m03s) at probe, censored.
- **A aged** (HELP 2026-12-14T08:14Z-08:15Z, tier B, same carrier): git2,10,24 — age
  46880-46930 s (13h01m20s-13h02m10s) at probe, censored.
- **S stock-era** (the 11-seat blocked stock first swept 2026-12-14T08:52:39Z, tier B via
  `studies/git16-blocked-seat-recovery-wave33-1214.md:44`): git2,10,13,14,16,19,21,24,27,40,42
  — age 44611-44621 s (12h23m31s-12h23m41s), censored. git13 and git14 were in the wave-15
  fresh HELP band (08:31:07Z-08:32:53Z) with ages 19649-19759 s at the 14:00:22Z probe
  (tier B, `studies/git13-blocked-seat-recovery-wave22-1214.md:162`), so band membership is
  quoted from the row's own cohort, not re-derived.
- **E wave-entry** (rows that grew the stock 11 -> 13 by the 16:58:01Z cycle436 probe, tier B
  via `studies/git16-blocked-seat-recovery-wave33-1214.md:44`): git1 (newly blocked in
  wave-12, 13:06Z-13:15Z window, tier B via `studies/git40-help-escape-resolution-rate-wave12-1214.md:146`) —
  age >= 28870 s (>=8h01m10s); git9 — HELP bounded only by the 16:58:01Z probe, age
  >= 15489 s (>=4h18m09s).
- **W wave-31-era entry**: git34, named in the blocked-15 set since the fill9-cycle438 brief
  (tier B, `studies/git3-double-landing-wave31-rework-1214.md:95,152`); its day bracket
  "blocked interval between land 1 (09:58:17Z) and the rescue (19:21:53Z)" = 33816 s
  (9h23m36s, tier B, same file:143) is cited, but its per-row HELP instant is NIC, so git34
  is counted in B15 without an age.
- **U unresolved 15th row**: seat and HELP stamp both NIC; counted in B15 without an age.

## Results

### Table 1 — resolution rate by HELP-age band at the 2026-12-14T21:16:10Z-20Z probe

| Band | Rows (B15) | n | Resolved (own LANDED flip) by probe | Rate at probe | Routed in batch (B15 ∩ L5) | Rate routed | Still blocked at probe |
|---|---|---:|---|---|---|---|---|
| F fresh round-4 | git13,14,16,19,27,42 | 6 | 0 | 0% (censored at 45807-45903 s) | 0 | 0/6 = 0% | 6 |
| A aged | git2,10,24 | 3 | 0 | 0% (censored at 46880-46930 s) | 2 (git2, git10) | 2/3 = 66.7% | 3 |
| S stock-era | git2,10,13,14,16,19,21,24,27,40,42 | 11 | 0 | 0% (censored at 44611-44621 s) | 2 (git2, git10) | 2/11 = 18.2% | 11 |
| E wave-entry | git1, git9 | 2 | 0 | 0% (censored at >=28870 s / >=15489 s) | 1 (git1) | 1/2 = 50% | 2 |
| W wave-31-era entry | git34 | 1 | 0 | 0% (age NIC) | 0 | 0/1 = 0% | 1 |
| U unresolved 15th row | seat + HELP stamp NIC | 1 | 0 | 0% (age NIC) | 0 | 0/1 = 0% | 1 |
| **Total B15** | all blocked rows at probe | **15** | **0** | **0/15 = 0%** | **3 seats** | **3/14 seats = 21.4%** | **15** |

Bands overlap by construction (F/A/E are row-cohort bands; S is the stock-era band those
rows sit inside; W and U are entries with no dated cohort stamp). Without double counting,
B15's 15 rows decompose as F 6 + A 3 + E 2 + S-only 2 (git21, git40) + W 1 + U 1 = 15, and
the 14 seats are the same 15 rows' seats with one seat carrying two rows (see Limits). Band
route rates are counts over n<=6, printed for completeness only — the same caution as
`studies/git14-help-escape-resolution-rate-wave15-1214.md:137` (2026-12-14); the only stable
readings are the totals 0/15 and 3/14.

### Table 2 — per-seat read at the probe (B15 rows; legs from tier B/M/D)

| Seat (band) | In L5 batch? | Replacement row filed (D) -> landed (M) | Blocked row still held (B) | Endpoint |
|---|---|---|---|---|
| git1 (E) | yes | t_261214190822a4d2c9 filed 19:08:22Z -> landed 21:13:46Z (7524 s) | yes — row held | Route |
| git2 (A) | yes | t_26121419412680cdec filed 19:41:26Z -> landed 21:13:40Z (5534 s) | yes — row held | Route |
| git10 (A) | yes | t_261214185629c6aef7 filed 18:56:29Z -> landed 21:13:49Z (8240 s) | yes — row held; seat also doubled (kind NIC) | Route |
| git3, git4 | yes | t_2612141933265891fb 19:33:26Z -> 21:13:37Z (6011 s); t_261214183932e1e93b 18:39:32Z -> 21:13:43Z (9251 s) | n/a — hold no blocked row | Refill only |
| git9 (E) | no | n/a | yes — row held, age >= 15489 s | Censored |
| git13,14,16,19,27,42 (F) | no | n/a | yes — rows held, ages 45807-45903 s | Censored |
| git21 (S) | no | n/a | yes — row held (band label only) | Censored |
| git24 (A) | no | n/a | yes — row held, age 46880-46930 s | Censored |
| git27 (F/S) | no | n/a | yes — row held | Censored |
| git34 (W) | no | n/a | yes — row held, age NIC | Censored |
| git40 (S) | no | n/a | yes — row held, band label only | Censored |
| U 15th row | no | n/a | yes — row held, seat NIC | Censored |

Replacement-row legs (tier M+D, n=5): 5534, 6011, 7524, 8240, 9251 s — median 7524 s
(2h05m24s), span 5534-9251 s (1h32m14s-2h34m11s). These are *file-to-land* legs of the rows
that emptied the seats, all five filed between 18:39:32Z and 19:41:26Z and landed in one
12 s commit sweep: the batch drains the evening's filed rows, it does not serve fills
promptly. Per-row LANDED instants for any blocked row are NIC in this clone; the three routed
seats are known to have landed in the batch (tier M), and their blocked rows stayed held
(tier B).

### Table 3 — blocked-stock retention ledger (tier B stamps, tier D intervals; 0 exits all day)

| Reading | Stock | Interval to probe 21:16:10Z | Retained | Entries | Exits |
|---|---|---|---|---|---|
| 08:34:28Z carrier probe (`tests/test_git16_blocked_seat_workload_1214.py:142`) | blocked9 (per-row ids NIC beyond the enumerated stock) | 45702-45712 s (12h41m42s-12h41m52s) | count bound only: the next enumerated reading (08:52:39Z, 11 seats) is the first superset identity list; no per-row carry-forward asserted | 9 rows -> 15 rows = +6 entries, 0 exits | 0 |
| 08:52:39Z 11-seat sweep (`studies/git16-blocked-seat-recovery-wave33-1214.md:44`) | blocked11 seats / 11 rows | 44611-44621 s (12h23m31s-41s) | 11/11 retained (same ids enumerated in S) | +3 seats (git1, git9, git34) +1 row (U) -> 14 seats / 15 rows | 0 |
| 09:19:06Z cohort (via `studies/git14-help-escape-resolution-rate-wave15-1214.md:151`) | blocked11 | 43024-43034 s (11h57m04s-14s) | 11/11 | +2 then +2 | 0 |
| 13:17:00Z cohort (`studies/git40-help-escape-resolution-rate-wave12-1214.md`) | blocked13 | 28750-28760 s (7h59m10s-20s) | 13/13 | +2 rows (git34, U) | 0 |
| 19:41:26Z brief (`studies/git2-refill-claim-latency-wave32-1214.md:14`) | blocked15 | 5684 s (1h34m44s) | 15/15 | 0 | 0 |
| Prior printed legs (S3) | blocked11 -> blocked13 | 16876 s (11/11), 6218 s (12/12), 2602 s (13/13) | all retained | +2, +1, 0 | 0 |

### Table 4 — probe recon and post-probe movement (tiers as marked)

| Item | Reading | Tier |
|---|---|---|
| Probe board counts | claimed17 / todo29 / blocked15 | B (brief) |
| Blocked share | 15/61 = 24.6% (claimed+todo+blocked = 17+29+15); the wave-32 reading was 15/61 with claimed16/todo30/blocked15 — same total, composition shifted +1 claimed / -1 todo | D (from B counts) |
| Landing batch | 5 commits 21:13:37Z-49Z (12 s span), seats git1,2,3,4,10 | M |
| Scoped landed | >=1836; 5 new since 21:13:28Z at probe; 6 new at freeze (`606b1c1` git41 seat-wave7-pace, fill23-cycle396, landed 21:29:23Z, after the probe) | B + M |
| This row | filed 21:21:45Z (row-id decode), age 2450 s (40m50s) at freeze `date -u` 22:02:35Z | D + M |
| Seat-emptying to study filing | batch closed 21:13:49Z -> this row filed 21:21:45Z = 476 s (7m56s); the other four fill5 briefs' filed instants are NIC (their rows are not landed commits in this clone) | D |

Deciding numbers (recomputed 2026-12-14):

- **Resolution rate at probe = 0/15 = 0% in every band, censored.** No blocked row carries a
  row-level LANDED stamp in this clone; stamped ages are 45807-46930 s (12h43m-13h02m) and
  the entry-censored rows are >= 15489 s / >= 28870 s. The honest reading is "0 resolved of
  15", not a final rate.
- **Seat-level route = 3/14 = 21.4%**, and it is a route, not a resolution. git1, git2 and
  git10 landed replacement rows (commit stamps 21:13:40Z/46Z/49Z) while their blocked rows
  stayed held — the third evening in a row of the same two-gauge split (wave-12: 5/13,
  wave-15: 2/13, wave-38: 3/14). Counting the route as a resolution would overstate the
  rate by 21.4 percentage points (3/14 vs 0/15).
- **The route is entirely a zero-open-seat phenomenon: 3/3 = 100% of zero-open blocked
  seats routed, 0/11 = 0% of the rest.** The three blocked seats in the batch are exactly
  the blocked seats with no open row; the same split was printed at wave-15 (2/2 vs 0/11,
  `studies/git14-help-escape-resolution-rate-wave15-1214.md:283`, 2026-12-14). The refill
  loop reaches a blocked seat only when something else on the seat lands — kit H01's
  "a READY or blocked row frees its seat, not its assignee" (`burst/KIT_PREAMBLE.txt:19`,
  read 2026-12-14) works at the seat gauge and never at the row gauge.
- **The batch did not rescue any blocked row by proximity.** Five landings in a 12 s commit
  sweep while 13/13 of the 13:17Z cohort stayed blocked through the 21:16Z probe, 28750 s
  later with 0 exits: batch membership is per-row READY state, not seat-neighbourhood.
- **Blocked rows outlive their seats' replacement rows by 5.9-6.2x.** The oldest blocked
  stock is 44611 s (12h23m31s) at probe while the batch's replacement rows took a median
  7524 s from filing to landing (44611/7524 = 5.93; 46880/7524 = 6.23 for the aged band):
  a fresh row crosses filed->landed in ~2h at the median, while the rows these seats already
  hold have sat 12h43m-13h02m with no escape mechanism applied.
- **The blocked stock has never lost a row today.** Across the 08:34:28Z, 08:52:39Z,
  09:19:06Z, 13:17:00Z, 16:58:01Z, 19:41:26Z and 21:16:10Z readings the exits column is 0
  in every generation; the stock grew 9 rows -> 15 rows by entries only. Resolution in this
  tree has only ever been observed mechanism-shaped, never age-shaped: DECIDED+re-pass
  11/11 in 1258 s (2026-12-11, `studies/help-release-outcomes-1210.md`), repair to READY in
  4849 s with 0/1 landed within 47919 s (2026-12-12,
  `studies/git4-help-ready-landing-1212.md`), and FILES re-posting 0/7 by 82515 s
  (2026-12-12, `studies/git34-pool-health-help-escalation-1212.md`).

## Findings

F1. **The row-level resolution rate on wave-38 is 0/15 = 0% at the 21:16:10Z-20Z probe, in
    every HELP-age band, censored.** No blocked row carries a row-level LANDED stamp in this
    clone; every band's ages are lower bounds (45807-46930 s stamped, >=15489/>=28870 s
    entry-censored, NIC for git34 and the 15th row). "0 resolved" at a probe means "not yet,
    and no escape mechanism has been applied", never "none will resolve".

F2. **Seat-level recovery is real and is not row resolution.** 3/14 blocked seats (git1,
    git2, git10) landed replacement rows in the 12 s batch while their blocked rows stayed
    held — the same two-gauge split as `studies/git27-help-landed-recovery-1214.md`
    (2026-12-14: 5/5 topic seats landed new rows and stayed in blocked11 88-101 s later) and
    `tests/test_help_blocked_release_1210.py:147` (2026-12-11: "seat-free ≠ row-released").
    Conflating the gauges would report 21.4% resolved when 0% of rows landed.

F3. **The refill loop only reaches blocked seats through the zero-open gauge.** All three
    routed seats are exactly the blocked seats in zero-open{git1,2,3,4,10}; the other 11
    blocked seats got nothing from the batch (0/11). The batch emptied seats because five
    *filed* rows landed (median 7524 s after filing) — seat recovery is a fill-drain
    phenomenon, and a blocked row on a zero-open seat is what makes the seat eligible; the
    row itself is never touched by the loop.

F4. **The batch did not resolve any blocked row by proximity.** Five landings in a 12 s
    commit sweep, 13/13 of the 13:17Z cohort retained through the probe 28750 s later, 0
    exits. A blocked row is passed over regardless of what its seat lands — the same
    observation as the wave-12 batch (14 landings in 9 min, 13 blocked rows untouched,
    `studies/git40-help-escape-resolution-rate-wave12-1214.md:243-247`, 2026-12-14).

F5. **The blocked stock is a growing queue with a zero exit rate, and its share is flat.**
    9 rows at 08:34:28Z -> 15 rows at 21:16:10Z (+6 entries, 0 exits): 4 of the entries are
    identifiable (git1, git9, git34 and the U 15th row); the 2 that grew blocked9 to the
    11-seat sweep at 08:52:39Z are NIC. Blocked share 15/61 = 24.6% at probe vs 15/61 at
    the wave-32 probe — the stock is not draining at the same rate it grows.

F6. **Post-probe movement confirms the gauges keep separating.** git41 — the one doubled,
    unblocked seat — landed its row at 21:29:23Z (the 6th commit since 21:13:28Z, after the
    probe): a seat moves while the 15 blocked rows stand. The 15th row's seat and the
    doubles' row kinds stay NIC, so the queue's per-row shape is a bounds problem, not a
    count problem.

## Ranked recipe: the wave-38 resolution rule (scored; winner named)

Weights: row-level correctness 0.30, seat utilisation 0.25, measurability 0.20,
cost/safety 0.15, falsifiability 0.10. Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Two-gauge close with route on its own line: at every probe print (a) seat-free/refilled count and (b) blocked-row count with HELP age censored (`>=`), and resolve each blocked row only by its own LANDED flip; report routed seats (seat refilled, row held) as a third line, never merged.** Deciding numbers: 0/15 rows resolved vs 3/14 seats routed at the 2026-12-14T21:16:10Z-20Z probe; route split 3/3 zero-open blocked seats vs 0/11 others; 13/13 retained over 28750 s with 2 entries and 0 exits; blocked rows hold 45807-46930 s while replacement rows land 5534-9251 s after filing. | 5 | 5 | 4 | 4 | 5 | **4.65** |
| 2 | **Mechanism-first classification then escape: quote ground + kind on first HELP; FILES -> parser recompute/brief rewrite same wake; real ground -> repair+READY (4849 s) or DECIDED+re-pass (1258 s); kinds 3-5 -> the escalation ladder.** Correct mechanism, but needs per-row grounds, which are NIC for B15. Adopted as rule 1's next step for each of the 15, not instead of it. | 5 | 4 | 3 | 4 | 4 | **4.10** |
| 3 | **Measure-only: per-row HELP->escape clocks with censoring at each probe, bands by age; file nothing extra.** Correct clocks, leaves seats idle and rows held. Adopted as rule 1's instrumentation. | 3 | 3 | 5 | 3 | 5 | **3.60** |
| 4 (REJECTED) | **Count the seat route as resolution (report "landed a replacement" as resolved).** Against: would report 3/14 (21.4%) resolved against 0/15 rows landed — a 21.4-point overstatement; repeats the seat-vs-row error named in `studies/git27-help-landed-recovery-1214.md` (2026-12-14) and `studies/git4-help-ready-landing-1212.md` (2026-12-12, READY reached, row never landed, 47919 s). | 1 | 5 | 4 | 2 | 2 | **2.85** |
| 5 (REJECTED) | **Wait for HELP age to elapse / re-post count to climb before acting.** Against: 0 exits across every generation today with the oldest stock at 44611 s; FILES rows 0/7 by 82515 s (2026-12-12); fresh rows 0/6 at 95-201 s (2026-12-14); contradicts H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14). | 1 | 2 | 2 | 5 | 2 | **2.15** |

Winner: rule 1. It is the only rule consistent with all three dated readings: 0/15 rows
resolved vs 3/14 seats routed at 21:16:10Z-20Z (B/M/D, 2026-12-14), the 3/3 vs 0/11 route
split (B/D, 2026-12-14, same shape as wave-15's 2/2 vs 0/11), and 0 exits across the whole
day's retention ledger (B/D, 2026-12-14). DECIDED: rule 1, with rule 2's classification as
the next step per blocked row and rule 3's clocks as its instrumentation.

Measurable check (falsifier for wave-38): for each of the 15 B15 rows record HELP `at` (or
band label), seat's next-row filed `at`, board `claimed_at` (or worktree-created proxy,
labelled), LANDED `at` (row-level), and still-blocked y/n, in age bands (<30 min, 30-180
min, >180 min). Rule 1 predicts: 0/15 rows resolve by re-post or age alone; the 3 routed
seats stay routed with their blocked rows held until a row-level escape mechanism is
applied; any B15 row that gains a LANDED stamp does so only after a DECIDED note
(gate-passing) or a new-sha READY (real ground), never after a status flip or a re-post. Two
falsifiers: (a) a B15 row landing with no escape note between HELP and LANDED —
investigate as a phantom resolution (kit S01), not a rule win; (b) the exit column staying 0
at the next two probes while the entry column keeps growing — rule 1's "row-level close"
step is then not being executed and the route is being misread as closure.

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground, board `claimed_at`, per-row LANDED
  instants for all 15 blocked rows, and gate states are hub-side and not in this clone
  (`burst/supervisor.py:102-106` drops note `at`; `.superleader/` board DB is
  gitignored/absent, read 2026-12-14). Bands F/A/S/E exist only where a dated tier-B stamp
  names the row's cohort; git34 and the 15th row are counted in B15 without an age.
- **The 15th row's seat is NIC.** 15 rows on 14 seats forces exactly one doubly-blocked
  seat by arithmetic, but no in-clone source names it; the candidates are bounded to the 12
  blocked ⋂ doubles seats if the brief's doubles list is exhaustive for two-row seats. No
  per-seat identity is claimed.
- **"Doubles" semantics are unscanned.** The word is brief-tier and undefined in-clone
  (precedent: `studies/git11-claimed-to-land-cycle-time-wave16-1214.md:415`, 2026-12-14);
  whether a doubled seat's second row is todo, claimed, landed or blocked is not read here,
  and the only claims made from it are set bounds (B15 \ doubles = {git1, git2} hold one row
  each).
- **Small n, one evening, censored.** B15 n=15 rows on 14 seats (F 6, A 3, E 2, W 1, U 1,
  S 11 overlapping), of which 3 routes and 0 resolutions are observed. Rates are
  probe-instant readings of 2026-12-14T21:16:10Z-20Z, not fleet constants; seat states
  between probes are invisible; the 0/15 is a censored lower bound at 44611-46930 s for
  stamped rows, not a final rate.
- **Cohorts are not pooled.** Wave-6, -8, -12, -15, -22, -31, -32 and -33 cohorts are cited
  as mechanism and retention evidence with their own stamps; their row identities overlap
  (git1,2,9,10,13,14,16,19,21,24,27,40,42 persist across the day) but their HELP windows
  differ by hours, and no historical row is added to B15's denominator.
- **Name collision stated.** "wave38" in this repository names the 2026-12-12 fill21c burst
  (21 flips 2026-12-12T06:29:22Z-30:23Z, `studies/git31-wave38-landing-1212.md:8`,
  2026-12-12); 21 such landing studies are dated 2026-12-12. This file's "wave-38" is the
  brief's own label for the 2026-12-14T21:16Z fill5-cycle449 wave; the two are never mixed,
  and none of the 2026-12-12 wave-38 studies is edited or relied on for its cohort.
- **Measured stamps are commit author dates in `-0500`**, converted to UTC in this file
  (21:13:37Z-49Z); the brief's landing reading window (21:16:10Z-20Z) is quoted verbatim as
  tier B and reconciled as "the same five commits, read at the probe", not re-derived.
- Fleet repo only; one new study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (read 2026-12-14): tool sources within 60
days of 2026-12-14; method sources within 2 years; proven math any age.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_2612142121456922b4, SL-GOAL fill5 cycle449; row-id decode filed 2026-12-14T21:21:45Z): probe 21:16:10Z-20Z (claimed17/todo29/blocked15); doubles git9,10,13,14,16,19,21,24,27,34,40,41,42; zero-open git1,2,3,4,10; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1836 (5 new since 21:13:28Z); other open rows (git claimed17 todo29; blocked15) | 2026-12-14 | Tier-B probe counts, blocked set, doubles, zero-open, scoped-landed base |
| S2 | `studies/git40-help-escape-resolution-rate-wave12-1214.md:52,93,137,146` (probe 2026-12-14T13:17Z; blocked13; 0/13 resolved; 5/13 routed {git2,10,21,24,40}; git1 newly blocked in wave-12; ranked rule 4.65) | 2026-12-14 | Wave-12 precedent cohort; two-gauge rule |
| S3 | `studies/git14-help-escape-resolution-rate-wave15-1214.md:137,151-153,283` (probe 2026-12-14T14:00:22Z-26Z; blocked13; 0/13 resolved; 2/13 routed {git14,40}; retention 11/11 over 16876 s, 12/12 over 6218 s, 13/13 over 2602 s, 0 exits; "2/2 zero-open blocked seats routed vs 0/11 others") | 2026-12-14 | Route-split precedent; retention ledger method |
| S4 | `studies/git34-help-escape-resolution-rate-wave31-1214.md` (blocked9; 0/9 resolved, 2/9 routed {git41,24}; landed sha `6fbca38` 2026-12-14T20:13:32Z via S7) | 2026-12-14 | Wave-31 precedent cohort |
| S5 | `studies/git16-blocked-seat-recovery-wave33-1214.md:44,60` (blocked13; 0/13 escaped/13 censored; E5: 11-seat stock first swept 2026-12-14T08:52:39Z still blocked at the 16:58:01Z cycle436 probe; stock grew 11 -> 13 by two HELP entries git1, git9; Band D n=12) | 2026-12-14 | Stock-era band stamps; retention ledger |
| S6 | `studies/git2-refill-claim-latency-wave32-1214.md:14,20` (wave-32 probe counts claimed16/todo30/blocked15; blocked15/14-seat HELP originals) | 2026-12-14 | Prior blocked15 reading for the share comparison |
| S7 | `studies/git3-double-landing-wave31-rework-1214.md:95,143,152` (git9 and git34 named in the blocked-15 set; git34's blocked interval land1 09:58:17Z -> rescue 19:21:53Z; git34's own wave-31 study owns the HELP-escape rate) | 2026-12-14 | git34 membership and bracket |
| S8 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (escape endpoints land/unblock/route; probe 2026-12-14T11:17Z; 0/12 resolved, 3/12 routed {git2,21,24}) | 2026-12-14 | Endpoint definitions; wave-6 cohort |
| S9 | `studies/git13-blocked-seat-recovery-wave22-1214.md:162,213,225` (E9/E10 precedent cohorts quoted from S3/S2; E12: git13/git14 in the wave-15 fresh HELP band, ages 19649-19759 s at the 14:00:22Z probe) | 2026-12-14 | Band-stamp cross-check |
| S10 | `tests/test_git16_blocked_seat_workload_1214.py:142-146,179-182,315-326` (carrier asserts: probe 2026-12-14T08:34:28Z todo10/claimed35/blocked9, zero-open git13,14,16,19,27,42; fresh cohort HELP 08:31:07Z-08:32:53Z 0/6 at 95-201 s; aged 3/3 at 1168-1228 s; medians 763.5/191.5/35.0/1447.5 s) | 2026-12-14 | F/A cohort stamps in-clone (tier M test carrier) |
| S11 | Measured in this worktree at HEAD `606b1c1` (`git log` 2026-12-14): batch commit stamps 21:13:37/40/43/46/49Z for `03df352` (row t_2612141933265891fb), `edd0755` (t_26121419412680cdec), `2dfc7c6` (t_261214183932e1e93b), `5a2961e` (t_261214190822a4d2c9), `2d36206` (t_261214185629c6aef7); `git rev-list --count --since=2026-12-14T21:13:28Z` = 5 at probe, 6 at freeze (`606b1c1`, git41 seat-wave7-pace fill23-cycle396, landed 21:29:23Z) | 2026-12-14 | Tier-M batch stamps, replacement-row legs, post-probe movement |
| S12 | `studies/help-release-outcomes-1210.md` (2026-12-11: DECIDED+re-pass wave, git36 HELP 2026-12-10T23:56:10Z -> DECIDED 00:06:55Z -> LANDED 00:17:08Z, 1258 s) and `studies/git4-help-ready-landing-1212.md` (2026-12-12: git4 HELP 2026-12-11T11:23:39Z -> READY 12:44:28Z, 4849 s; still blocked at 2026-12-12T01:49:57Z, 47919 s) | 2026-12-11 / 2026-12-12 | Historical resolution mechanisms |
| S13 | `studies/git34-pool-health-help-escalation-1212.md` (2026-12-12: HELP7, 7 FILES rows, rounds 11-15, 0/7 released by 2026-12-12T10:24:31Z, ages 82515-82591 s) | 2026-12-12 | Re-posting does not resolve |
| S14 | `studies/git27-help-landed-recovery-1214.md` (2026-12-14: 5/5 topic seats landed new rows 09:34:04Z-09:34:17Z and stayed in blocked11 at 09:35:45Z) and `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11: "seat-free ≠ row-released") | 2026-12-14 / 2026-12-11 | Two-gauge term |
| S15 | `studies/git21-help-escape-resolution-rate-wave7-1214.md:189` (2026-12-14: 11 original seats blocked 15861 s with 2 entries and 0 exits) | 2026-12-14 | Blocked-gauge series |
| S16 | `burst/supervisor.py:102-106` (read 2026-12-14: `notes_of` keeps `by` + note, drops event `at`) and `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) and `tools/study_freshness_check.py:30,73-78` (2026-12-10: 60-day tool window) | 2026-12-14 / 2026-12-10 | Why hub instants are unscanned; the rule under test; dating rules |
| S17 | `studies/git11-claimed-to-land-cycle-time-wave16-1214.md:415` (2026-12-14: "'doubles' is the brief's word and is undefined in-clone") | 2026-12-14 | Doubles semantics limitation |

Proven math (flagged, not counted): ordinary median of a stated n (7524 s of n=5, values
5534/6011/7524/8240/9251 s); set intersections (B15 ∩ L5 = {git1, git2, git10}; B15 ∩
doubles = 12 seats; B15 \ doubles = {git1, git2}); set-difference arithmetic (14 seats - 3
routed = 11); censoring as a lower bound; interval arithmetic over the 10 s probe window
(45807-45903, 46880-46930, 44611-44621, 43024-43034, 28750-28760, 26148-26158, 28870,
15489, 5684, 33816, 2450, 476 s); ratios 44611/7524 = 5.93, 46880/7524 = 6.23,
15/61 = 24.6%; subtraction across UTC commit stamps in `-0500`.

In-threshold tally: 17 dated rows, 2026-12-10 to 2026-12-14 (all within 60 days for tool
rows; method rows within 2 years).

## CHECK

`test -f studies/git10-help-escape-resolution-rate-wave38-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-help-escape-resolution-rate-wave38-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git10-help-escape-resolution-rate-wave38-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row (the harness
`opencode.json` edit is restored, never staged).

## FILES

studies/git10-help-escape-resolution-rate-wave38-1214.md (new, this file only)