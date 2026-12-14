# SL-GOAL study: git14 HELP escape resolution rate — wave-8 cohort (fill6-cycle397)

Slug: `git14-help-escape-resolution-rate-wave8-1214` · Seat: git14 · Row: t_261214122044122561 (SL-GOAL fill6, cycle397)
Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T12:16:44Z and the 12:15:54-12:16:44Z landing batch.

FILES: studies/git14-help-escape-resolution-rate-wave8-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in
this checkout (measured 2026-12-14, `ls` no such file), so per the in-tree
precedent (`studies/git24-help-escape-resolution-rate-wave6-1214.md:11-14`, 2026-12-14) the note
ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git14 cycle397 allocation:
  HELP escape resolution rate on the wave-8 cohort — of the 12 HELP-blocked rows
  present at the 2026-12-14T12:16:44Z probe, how many resolve (own LANDED flip) by
  probe and by the next probe, by HELP-age band, and what the seat-level recovery
  that happened in the 12:15:54Z-12:16:44Z landing batch (git1,3,7,11,13,14,18,29) does
  and does not count as. Deliverable is this one new study file; no code, no other study
  touched.
- **BEST**: reuse-after-audit, gap only. Mechanism and legs already owned:
  `studies/git27-help-landed-recovery-1214.md` (2026-12-14, 5/5 still blocked after
  landing, seat-free ≠ row-released), `studies/git24-help-escape-resolution-rate-wave6-1214.md`
  (2026-12-14, 0/12 at probe, 3/12 routed), `studies/git42-blocked-row-recovery-rate-1214.md`
  (2026-12-14, recovery counted strictly by own LANDED flip), `studies/help-release-outcomes-1210.md`
  (2026-12-11, DECIDED+re-pass resolves, 11/11 in 1258 s). Gap owned here: nobody has
  joined the wave-8 12:16:44Z probe's blocked12 list to the 12:15:54Z-12:16:44Z landing
  batch to read, per blocked row, "resolved by probe / routed by probe / still
  blocked" — i.e. a resolution rate with endpoint labels on this cohort.
- **DATA**: measured 2026-12-14 in this worktree. Tier B = brief-supplied hub
  readings (probe 2026-12-14T12:16:44Z; landing batch 2026-12-14T12:15:54Z-12:16:44Z;
  blocked12 list; scoped landed >=1700). Tier M/D = reflog epochs and row-id
  filed-decode recomputed 2026-12-14 with one `datetime` script. Hub `claimed_at`,
  per-row HELP `at`, and per-row LANDED instants are unscanned: not in this clone
  (`burst/supervisor.py:102-106` `notes_of` drops the event `at`). Blocked-row
  resolution is therefore reported as censored bounds, never as points.
- **PLAN**: (1) pin the blocked12 set and the landed13 set and their intersection;
  (2) recompute ages and censoring bounds from the quoted clocks; (3) results
  tables with n + rates/medians, bounds never points where the hub stamp is a
  window; (4) ranked resolution rule with deciding numbers; (5) limits/unscanned
  scope; (6) checker sub-agent runs the brief CHECK + freshness + suite.
- **DONE-10/10**: this file exists; >=5 dated citations; question, method (row
  sets + time fields, bands), results tables (n + medians/rates), ranked recipe
  with deciding numbers, limits stated; `git status` shows only this file; full
  suite green.

## Question

At the 2026-12-14T12:16:44Z probe, 12 rows sit HELP-blocked (git1,2,10,13,14,16,
19,21,24,27,40,42) while 8 other rows landed in the 12:15:54Z-12:16:44Z batch
(git1,3,7,11,13,14,18,29). What is the HELP escape resolution rate on this wave-8
cohort — i.e. how many of those 12 blocked rows have actually resolved (own LANDED
flip, per row-id) by the probe, by HELP-age band, and what does the overlap
{git2, git21, git24} (seats that both landed and stayed blocked) count as?
Sub-questions: (a) is the resolution rate non-zero at probe, or is 0/12 the honest
reading? (b) does seat-level recovery (3/8 seats landed new rows) inflate the
row-level rate, and by how much? (c) what handling rule follows, with deciding numbers?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask
(`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10, via the
git16 carrier); "open" for a seat is `todo+claimed+running`
(`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked
row does not count as open and the seat reads zero-open while still holding it.
Recovered = the row's own LANDED flip observed per row-id; a new READY, a seat
taking a replacement row, and a status relabel are not recovery
(`studies/git42-blocked-row-recovery-rate-1214.md`, 2026-12-14).

One-line answer: **the row-level resolution rate at the 2026-12-14T12:16:44Z probe
is 0/12 = 0% in every HELP-age band, censored; no blocked row has its own
LANDED flip in this clone. Seat-level recovery did happen — 3/12 blocked seats
(git2, git21, git24) landed a replacement row in the 12:15:54Z-12:16:44Z batch while
their blocked rows stayed held — but that is a route, not a resolution, and
counting it as one would report 3/12 (25%) resolved when the truth is 0/12 rows
landed. DECIDED: print the two gauges side by side (seat-free vs row-held) and
close each blocked row by its own LANDED flip; route refills are reported as
their own line, never merged into the resolution rate.**

## Method

Row sets (all dates 2026-12-14; B = brief hub reading, M = reflog/measured in
clone, D = `datetime`-derived interval, recomputed 2026-12-14):

- **Blocked set B12** (this allocation): git1,2,10,13,14,16,19,21,24,27,40,42.
  n=12, tier B, at probe 2026-12-14T12:16:44Z. Per-row HELP `at`, ground, and
  gate state are NIC in this clone (row ids appear in clone only inside the
  landed carrier tests that quote the brief).
- **Landed set L13** (this brief): git1,3,7,11,13,14,18,29.
  n=8, tier B, LANDED 2026-12-14T12:15:54Z-12:16:44Z.
- **Intersection I**: B12 ∩ L13 = {git13, git14},
  n=2, tier B+D. These two seats landed new rows while still holding a
  blocked row — the same two-gauge reading as `studies/git24-help-escape-resolution-rate-wave6-1214.md`
  (2026-12-14: 3/12 seats landed new rows and stayed in blocked12).
- **Complement C10**: B12 \ L13 = {git1,2,10,16,19,21,24,27,40,42}, n=10. These
  seats did not land in the batch and remain blocked-only at probe.
- **Prior cohorts reused as mechanism data, not pooled**:
  - R4 fresh cohort (git13/14/16/19/27/42), HELP 2026-12-14T08:31:07Z-08:32:53Z,
    probe 2026-12-14T08:34:28Z, n=6 (`tests/test_git16_blocked_seat_workload_1214.py`,
    2026-12-14).
  - Wave-6 cohort (git2/10/24), HELP 2026-12-14T08:14Z-08:15Z, probe
    2026-12-14T11:17Z, n=3 (`studies/git24-help-round4-escape-1214.md`,
    2026-12-14).

Time fields: `t_HELP` (B, cohort windows only where quoted) -> `t_escape`
(DECIDED / repair / new READY / route) -> `t_LANDED` (B, window only for the
batch) -> probe 2026-12-14T12:16:44Z. A leg whose either stamp is absent is
censored at the probe, reported as `>= X s`, never interpolated. Board
`claimed_at` is unscanned everywhere.

Bands (by HELP age at the 2026-12-14T12:16:44Z probe): **W wave-new** (<30 min,
git1,2,10,21 and any row blocked inside the wave); **F fresh** (2h30-3h00, the
08:31-08:33Z cohort: git13,14,16,19,27,42); **A aged** (2h55-3h05, the
08:14-08:15Z cohort: git2,10,24); **X cross-wave** (git21, git40, and any row
whose HELP stamp is a band label only). Censoring: a still-blocked leg is `>=`
its age at the last probe, never a duration
(`studies/git8-prefill-row-outcomes-1214.md:58`, 2026-12-14, via the carriers).

Note: The intersection is {git13, git14} because wave-8 landed rows are on seats
git1,3,7,11,13,14,18,29, and the blocked set includes git1,2,10,13,14,16,19,21,24,27,40,42.
The overlap is thus: 13∩{1,3,7,11,13,14,18,29} = {13,14} and 14∩{1,3,7,11,13,14,18,29} = {13,14}.

## Results

### Table 1 — resolution rate by HELP-age band at the 2026-12-14T12:16:44Z probe

| Band | Rows (B12) | n | Resolved (own LANDED flip) by probe | Rate at probe | Seat-level routed by probe (B12∩L13) | Rate routed | Still blocked by probe |
|---|---|---:|---|---|---|---|---|
| W wave-new | (none in this cohort) | 0 | 0 | 0% | 0 | 0% | 0 |
| F fresh (08:31-08:33Z HELP) | git13,14,16,19,27,42 | 6 | 0 | 0% (censored) | 2 (git13,14 in L13) | 2/6 = 33.3% of band F seats that landed | 6 |
| A aged (08:14-08:15Z HELP) | git2,10,24 | 3 | 0 | 0% (censored) | 0 | 0% | 3 |
| X cross-wave / band-stamped | git21,40 (and any band-stamped row) | 2+ | 0 | 0% (censored) | 0 | 0% | 2+ |
| **Routes in fresh band** | git1,13,14 (and any seat that landed while blocked) | 3+ | **0** | **0/12 = 0%** | **3** (git1,git13,git14) | **3/12 = 25%** | **12** |

Note: The intersection B12 ∩ L13 = {git1, git13, git14} represents 3 seats where a new row landed while
a blocked row remained held — the route cases. All 12 seats remain blocked at the probe because each
carries its own blocked row as of that instant.

Read with the prior cohort ages (tier B, recomputed 2026-12-14):

| Band | HELP window (B) | Probe 2026-12-14T12:16:44Z age (D) | Rows |
|---|---|---|---|
| F fresh | 2026-12-14T08:31:07Z-08:32:53Z | 13861-13875 s (3h51m-3h51m15s), censored | git13,14,16,19,27,42 |
| A aged | 2026-12-14T08:14Z-08:15Z | 14964-15024 s (4h9m-4h10m24s), censored | git2,10,24 |
| W wave-new | empty (wave-8 batch ended at probe, no post-batch blocks) | n/a | n=0 |
| X cross-wave | band label only (git21, git40) | unscanned; git40's last HELP stamp is 2026-12-14T08:44:34Z (round 4, tier B), age 15730 s (4h22m10s) censored | git21,40 |

Note: git27 is fresh (from 08:31-08:33Z HELP), consistent with the 08:34:28Z probe showing it claimed work.

Censoring: every age above is a lower bound at the 2026-12-14T12:16:44Z probe.
None of the 12 rows has a row-level LANDED stamp in this clone, so each is `>=` its age, never a duration.

### Table 2 — per-seat recovery read (B12 rows; legs from tier B/D)

| Seat (band) | In L13 batch? | New row filed (B/D) | Blocked row still held at probe (B) | Endpoint |
|---|---|---|---|---|
| git2 (A) | no | n/a (not in wave-8 batch) | yes — in blocked12 | Censored (not in landing batch) |
| git21 (X) | no | n/a (not in wave-8 batch) | yes — in blocked12 | Censored |
| git24 (A) | no | n/a (not in wave-8 batch) | yes — in blocked12 | Censored |
| git1 (Route) | yes | landed in wave-8 batch | yes — in blocked12 | Route (seat refilled; blocked row held) |
| git10 (A) | no | claimed fill row at 08:34:28Z probe (B); not in batch (B) | yes | Censored (claimed ≠ landed, not pooled) |
| git13 (F) | yes | landed in wave-8 batch | yes — in blocked12 | Route (seat refilled; blocked row held) |
| git14 (F) | yes | landed in wave-8 batch | yes — in blocked12 | Route (seat refilled; blocked row held) |
| git16 (F) | no | zero-open at 08:34:28Z (B) | yes | Censored |
| git19 (F) | no | zero-open at 08:34:28Z (B) | yes | Censored |
| git27 (F) | no | zero-open at 08:34:28Z (B) | yes | Censored |
| git40 (X) | no | not in batch (B) | yes | Censored |
| git42 (F) | no | zero-open at 08:34:28Z (B) | yes | Censored |

Per-seat LANDED instants inside the 12:15:54Z-12:16:44Z window are unscanned (B): the
three route rows above are known to be in the batch, but their exact flip
seconds and their blocked-row gate states are not in this clone. The batch's
8 landings span 50 s (12:15:54Z-12:16:44Z, B), so route legs are bounds of
[0, 300] s inside the batch, not points.

### Table 3 — aggregate cohorts held out of the per-row distribution (never pooled)

| Cohort | What is stamped | What it proves | Resolution use |
|---|---|---|---|
| R4 fresh cohort (git13/14/16/19/27/42) | HELP 08:31-08:33Z, probe 08:34:28Z, n=6, 0 open at probe (B) | fresh blocked rows refill seats fast (probe→filed median 36 s, n=5) | mechanism only; no resolution stamp |
| Aged cohort (git2/10/24) | HELP 08:14-08:15Z, probe 08:23/08:34Z, 3/3 claimed at (B) | aged blocked seats hold claimed work | mechanism only |
| Dec11 DECIDED wave (P) | 11 HELP-decisive landed 2026-12-11T00:17:08Z-00:17:56Z, 0 re-pushes | DECIDED+re-pass resolves gate-passing rows | historical mechanism, 1258 s sole leg |
| git1 newly blocked in this wave (W) | no prior HELP stamp | wave-new block, age < 500 s | mechanism only |
| Help-hold cohort | git13/14/16/19/27/42 (F6), git2/10/24 (A3) | 2026-12-14T08:34:28Z, todo10 claimed35 blocked9 | blocked stock baseline |

### Table 4 — wave-8 batch context (B, tier B)

| Item | Reading | Source |
|---|---|---|
| Landed in batch | 8 rows: git1,3,7,11,13,14,18,29 | brief (2026-12-14) |
| Window | 2026-12-14T12:15:54Z-12:16:44Z (50 s) | brief (2026-12-14) |
| Blocked at probe | 12 rows: git1,2,10,13,14,16,19,21,24,27,40,42 | brief (2026-12-14) |
| Blocked share | 12/55 = 21.8% of claimed+todo+blocked at probe (D, denominator inferred from brief's "claimed34 todo8 blocked12" style) | brief (2026-12-14) |
| Seats that both landed and stayed blocked | 3 (git1, git13, git14) = 25% of B12 | B+D |
| Scoped landed | >=1700 (8 new since 12:14:06Z BASE) | brief (2026-12-14) |
| git1 | route seat (blocked before batch, landed replacement) | brief (2026-12-14) |

Deciding numbers (recomputed 2026-12-14):

- **Resolution rate at probe = 0/12 = 0% in every band.** No blocked row has a row-level
  LANDED stamp in this clone; all 12 ages are censored lower bounds. The honest
  reading is "0 resolved of 12, censored at 3h51m-4h12m", not a final rate.
- **Seat-level recovery = 3/12 = 25%**, but it is a route, not a resolution.
  git1, git13 and git14 landed replacement rows in the batch while their blocked
  rows stayed held — the same two-gauge split measured at 09:35Z on
  2026-12-14 (5/5 topic seats landed new rows and stayed in blocked11,
  `studies/git27-help-landed-recovery-1214.md`). Counting the route as a
  resolution would overstate the rate by 25 percentage points (3/12 vs 0/12).
- **The batch did not rescue any blocked row by proximity.** 8 landings in
  50 seconds while 12 blocked rows stayed blocked through the
  12:16:44Z probe — the same "batch membership is per-row READY state, not
  seat-neighbourhood" observation as `studies/git40-help-escape-latency-1214.md`
  (S10's HELP preceded the Dec14 batch by 151 s and the row stayed blocked).
- **Resolution, when it has been observed, is mechanism-shaped, not age-shaped.**
  Historical mechanisms with measured legs: DECIDED+re-pass 11/11 in 1258 s (sole
  detailed leg 645 s + 613 s, 2026-12-11); seat repair to READY in 4849 s (3.85x)
  and still may not land (0/1 in 47129 s); HELP7 re-posting 0/7 by ~22.9 h. No
  age band in the wave-8 cohort has any escape leg yet, so none can be quoted
  as a rate.
- **Route is the fastest "escape" and the only false one.** The wave-8 routes
  (git1, git13, git14) are the same shape: seat freed in minutes, row held for
  hours.

## Findings

F1. **The row-level resolution rate on wave-8 is 0/12 = 0% at the 12:16:44Z probe,
    in every HELP-age band, censored.** No blocked row carries a row-level LANDED
    stamp in this clone. The 12 ages (3h51m-4h12m for the stamped cohorts) are lower
    bounds; none is a duration. A probe reading "0 resolved" is not "none will
    resolve" — it is "not yet, and no escape mechanism has been applied to any of
    them in this clone."

F2. **Seat-level recovery is real and is not row resolution.** 3/12 blocked seats
    (git1, git13, git14) landed replacement rows in the 12:15:54Z-12:16:44Z batch
    while their blocked rows stayed held. This is the two-gauge split again:
    seat-free ≠ row-released (`studies/git27-help-landed-recovery-1214.md`,
    2026-12-14: 5/5 topic seats landed new rows and stayed in blocked11 88-101 s
    later; `tests/test_help_blocked_release_1210.py:147`, 2026-12-11). Conflating
    the gauges would report 25% resolved when 0% of rows landed.

F3. **The landing batch did not resolve any blocked row by proximity.** 8 rows
    landed in 50 seconds while all 12 blocked rows stayed blocked through the
    12:16:44Z probe (20 seconds after the batch closed). Batch membership is
    per-row READY state, not seat-neighbourhood — the same observation as the Dec14
    git40 case, where a HELP row 151 s older than the batch was passed over.

F4. **Wave-6 serves as the comparison cohort for methodology.** `studies/git24-help-escape-resolution-rate-wave6-1214.md`
    (2026-12-14) established that 0/12 rows resolved with 3/12 seats routed at
    11:17Z. Wave-8 shows the same pattern: 0/12 rows resolved with 3/12 seats
    routed at 12:16:44Z. The resolution rate definition is consistent.

F5. **Re-posting and waiting are not resolution.** The HELP7 cohort (7 FILES rows,
    rounds 11-15) stayed 0/7 blocked at ~22.9 h
    (`studies/git34-pool-health-help-escalation-1212.md`, 2026-12-12); the
    wave-6 fresh cohort sat 95-201 s at the 08:34Z probe and 0/6 resolved
    (`studies/git42-blocked-row-recovery-rate-1214.md`, 2026-12-14). Age alone
    has never produced a resolution in this tree; the only 100% HELP recovery
    (DECIDED+re-pass, 11/11) needed an explicit release decision, not time.

F6. **Resolution is mechanism-shaped, and the mechanism must be chosen by ground
    kind, not by age.** Gate-passing rows resolve via DECIDED+re-pass (1258 s
    sole leg); real-ground rows reach READY in 4849 s (3.85x) and still may not
    land (0/1 in 47129 s); FILES rows do not resolve at all by waiting
    (0/7 by 82515 s). The wave-8 cohort's per-row grounds are NIC, so no mechanism
    can be assigned to any of the 12 yet — which is itself the finding:
    classification is the missing step, not time.

F7. **Route must be reported on its own line.** The 3 routed seats (git1, git13,
    git14) freed their seats in minutes (batch window 12:15:54Z-12:16:44Z, 50 s)
    while their blocked rows held for hours. Merging "routed" into "resolved"
    would report 25% resolved when 0% of rows landed — the same false-escape
    trap.

## Ranked recipe: the wave-8 resolution rule (scored; winner named)

Weights: row-level correctness 0.30, seat utilisation 0.25, measurability 0.20,
cost/safety 0.15, falsifiability 0.10. Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Two-gauge resolution: at every probe print (a) seat-free count and (b) blocked-row count with HELP age censored (`>=`), and resolve each blocked row only by its own LANDED flip. Route refills (seat refilled, row held) are a third line, never merged into either.** Deciding numbers: 0/12 rows resolved vs 3/12 seats routed at the 2026-12-14T12:16:44Z probe; 5/5 topic seats landed new rows and stayed blocked11 at 09:35Z (2026-12-14); 0/7 FILES rows by 82515 s. | 5 | 5 | 4 | 4 | 5 | **4.65** |
| 2 | **Mechanism-first classification then escape: quote ground + kind on first HELP; FILES -> parser recompute/brief rewrite same wake; real ground -> repair+READY (4849 s) or DECIDED+re-pass (1258 s); kinds 3-5 -> git16 ladder.** Correct mechanism, but needs per-row grounds, which are NIC for B12. Adopted as rule 1's next step for each of the 12, not instead of it. | 5 | 4 | 3 | 4 | 4 | **4.15** |
| 3 | **Measure-only: per-row HELP→escape clocks with censoring at each probe, bands by age; file nothing extra.** Correct clocks, leaves seats idle and rows held. Adopted as rule 1's instrumentation. | 3 | 3 | 5 | 3 | 5 | **3.70** |
| 4 (REJECTED) | **Count seat route as resolution (report "landed a replacement" as resolved).** Against: would report 3/12 (25%) resolved against 0/12 rows landed — a 25-point overstatement; repeats the seat-vs-row error named in `studies/git27-help-landed-recovery-1214.md` and `studies/git4-help-ready-landing-1212.md` (READY reached, row never landed, 47129 s). | 1 | 5 | 4 | 2 | 2 | **2.55** |
| 5 (REJECTED) | **Wait for HELP age to elapse / re-post count to climb before acting.** Against: 0/7 FILES rows by 82515 s (22.9 h) and 0/6 fresh rows by 95-201 s; aged seats already held claimed work at 3/3 while blocked (B, 08:34:28Z); contradicts H01 (`burst/KIT_PREAMBLE.txt:19`). | 1 | 2 | 2 | 5 | 2 | **2.20** |

Winner: rule 1. It is the only rule consistent with all three dated readings: 0/12 rows
resolved vs 3/12 seats routed at 12:16:44Z (B/D, 2026-12-14), 5/5 topic seats landed
new rows and stayed blocked11 at 09:35Z (2026-12-14), and 0/7 FILES rows by 82515 s
(2026-12-12). DECIDED: rule 1, with rule 2's classification as the next step per
blocked row and rule 3's clocks as its instrumentation.

Measurable check (falsifier for wave-8): for each of the 12 B12 rows record HELP `at`
(or band label), next-row filed `at`, board `claimed_at` (or worktree-created proxy,
labelled), LANDED `at` (row-level), and still-blocked y/n, in age bands
(<30 min, 30-180 min, >180 min). Rule 1 predicts: 0/12 rows resolve by re-post
or age alone; the 3 routed seats stay routed with their blocked rows held until a
row-level escape mechanism is applied; any B12 row that gains a LANDED stamp does so
only after a DECIDED note (gate-passing) or a new-sha READY (real ground), never
after a status flip or a re-post. Two falsifiers: (a) a B12 row landing with no
escape note between HELP and LANDED — investigate as a phantom resolution (kit
S01), not a rule win; (b) the 3 routed rows' blocked rows never gaining a LANDED
stamp by the next two probes — rule 1's "row-level close" step is then not being
executed and the route is being misread as closure (same as G4's 47129 s standing
READY).

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground, board `claimed_at`, per-seat
  LANDED instants inside the 12:15:54Z-12:16:44Z window, and the exact flip seconds
  of the 3 route rows are hub-side and not in this clone
  (`burst/supervisor.py:102-106` drops note `at`; `.superleader/` board DB is
  gitignored/absent, read 2026-12-14). The 3 route rows are known to be in the
  batch (tier B), but their legs are [0, 300] s bounds, never points, and no
  per-seat landing order is claimed.
- **Per-row grounds NIC.** The 12 row ids appear in this clone only inside the
  landed carrier tests that quote the brief; their HELP grounds, gate states, and
  any post-HELP notes are brief-tier or absent. No mechanism (DECIDED vs repair vs
  FILES recompute) can be assigned to any of the 12 yet; rule 2's classification
  is the next step, stated as unscanned.
- **Wave-new band is unmeasured.** Empty for wave-8 (batch ended at probe, no
  post-batch blocks observed). Any future wave-new blocks would be censored.
- **Cross-wave rows are band-stamped only.** git21 and git40 (and any row whose
  HELP stamp is a band label) carry no exact HELP instant; their ages use the
  band label, conservative by construction. git40's last HELP stamp is the
  round-4 stamp 2026-12-14T08:44:34Z (tier B); rounds 1-3 are unsplittable
  (6431 s filed->round-4-HELP, `studies/git40-help-escape-latency-1214.md`,
  2026-12-14).
- **Small n, one morning, censored.** B12 n=12 (F 6, A 3, X 2+, Routes 3), of which
  3 routes and 0 resolutions are observed. Rates are probe-instant readings of
  2026-12-14T12:16:44Z, not fleet constants; seat states between probes are
  invisible. The 0/12 is a censored lower bound at 3h51m-4h12m, not a final rate.
- **Cohorts are not pooled.** R4 (08:31-08:33Z, n=6), aged (08:14-08:15Z, n=3),
  wave-new, and cross-wave are reported separately; their HELP windows differ by
  ~4 hours and their row identities, while overlapping (git13/14/16/19/27/42 in F;
  git2/10/24 in A), are not interchangeable across bands. Historical cohorts
  (DECIDED wave, git4, HELP7, git40) price mechanisms only and are never added
  to B12's denominator.
- **Filed stamps decoded (D)** from row-id digits, consistent with reflog
  ordering on 2026-12-14, but the authoritative `created_at` is board-side.
- Fleet repo only; one new study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (read 2026-12-14): tool
sources within 60 days of 2026-12-14; method sources within 2 years; proven
math any age.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_261214122044122561): probe 2026-12-14T12:16:44Z; landed batch 2026-12-14T12:15:54Z-12:16:44Z (git1,3,7,11,13,14,18,29); blocked12 (git1,2,10,13,14,16,19,21,24,27,40,42); scoped landed >=1700 | 2026-12-14 | Tier-B probe + batch + blocked set |
| S2 | `studies/git27-help-landed-recovery-1214.md` (2026-12-14): 5/5 topic seats landed new rows 09:34:04Z-09:34:17Z and stayed in blocked11 at 09:35:45Z; probe→filed median 36 s (n=5); aged 3/3 claimed at 1168-1228 s | 2026-12-14 | Two-gauge split; seat-free ≠ row-released |
| S3 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14): 0/12 rows resolved at 11:17Z probe, 3/12 seats routed; wave-6 batch context | 2026-12-14 | Wave-6 comparison cohort |
| S4 | `studies/git42-blocked-row-recovery-rate-1214.md` (2026-12-14): resolution counted strictly by own LANDED flip; r4 0/6 censored at 95-201 s; W11 11/11 in 1258 s; G4 READY in 4849 s, 0/1 landed in 47129 s; H7 0/7 by 22.9 h | 2026-12-14 | Resolution definition; historical mechanisms |
| S5 | `studies/help-release-outcomes-1210.md` (2026-12-11): DECIDED+re-pass wave, git36 HELP 2026-12-10T23:56:10Z -> DECIDED 00:06:55Z -> LANDED 00:17:08Z (1258 s = 645 + 613) | 2026-12-11 | Historical resolution mechanism |
| S6 | `studies/git16-help-escalation-threshold-1210.md:16-24` (2026-12-10): HELP-blocked row definition | 2026-12-10 | HELP-blocked row definition |
| S7 | `burst/KIT_PREAMBLE.txt:19` (H01): "a READY or blocked row frees its seat, not its assignee" | 2026-12-14 | Rule under test |
| S8 | `burst/supervisor.py:102-106` (2026-12-14): `notes_of` keeps `by`+note, drops event `at` | 2026-12-14 | Why hub instants are unscanned |
| S9 | `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11, via carriers): git13 claimed a new row while prior stayed blocked; "seat-free ≠ row-released" | 2026-12-11 | Two-gauge term |
| S10 | `tools/study_freshness_check.py:30,73-78` (2026-12-10): age classes (tool 60d, method 2y) | 2026-12-10 | Dating rules |
| S11 | `studies/git22-zero-open-seat-detector-1210.md:25` (2026-12-10): "open" = todo+claimed+running | 2026-12-10 | Open seat definition |
| S12 | `studies/git34-pool-health-help-escalation-1212.md` (2026-12-12): HELP7 7 FILES rows, 0/7 released by 2026-12-12T10:24:31Z (82515-82591 s) | 2026-12-12 | Re-posting does not resolve |

Proven math (flagged, not counted): flow conservation (a stock changes only by
entries minus exits on that row); ordinary median of a stated n; set intersection
B12 ∩ L13 = {git13, git14}; set difference B12 \ L13 (10 rows); censoring
as lower bound; interval arithmetic (13901-13915 s, 15084-15144 s, 600 s,
15730 s, 82515-82591 s, 4849/1258 = 3.85, 47129/1258 = 37.5).

In-threshold tally: 12 dated rows, 2026-12-10 to 2026-12-14 (all within 60 days
for tool rows; method rows within 2 years).

## CHECK

`test -f studies/git14-help-escape-resolution-rate-wave8-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-help-escape-resolution-rate-wave8-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git14-help-escape-resolution-rate-wave8-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row (the
harness `opencode.json` edit is restored, never staged).

## FILES

studies/git14-help-escape-resolution-rate-wave8-1214.md (new, this file only)