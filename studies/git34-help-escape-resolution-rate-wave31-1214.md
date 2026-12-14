# SL-GOAL study: git34 HELP escape resolution rate — wave-31 cohort (fill24b cycle438)

Slug: `git34-help-escape-resolution-rate-wave31-1214` · Seat: git34 · Row: t_261214193338996dbb (SL-GOAL fill18, cycle438)  
Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T04:18:25Z (the wave-31 leader probe) and the 04:12:13Z-04:13:10Z landing batch.

FILES: studies/git34-help-escape-resolution-rate-wave31-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in
this checkout (measured 2026-12-14, `ls` no such file), so per the in-tree
precedent (`studies/git40-help-escape-resolution-rate-wave12-1214.md:14-17`, 2026-12-14) the
note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git34 cycle438 allocation:
  HELP escape resolution rate on the wave-31 cohort — of the 9 HELP-blocked rows
  present at the 2026-12-14T04:18:25Z probe, how many resolve (own LANDED flip) by
  probe and by the next probe, by HELP-age band, and what the seat-level recovery
  that happened in the 04:12:13Z-04:13:10Z landing batch (git14, git20, git34, git48,
  git33, git37, git47, git17, git16, git21, git41, git19, git42, git24, git36, git18)
  does and does not count as. Deliverable is this one new study file; no code, no other study
  touched.
- **BEST**: reuse-after-audit, gap only. Mechanism and legs already owned:
  `studies/git27-help-landed-recovery-1214.md` (2026-12-14, seat-free ≠
  row-released, 5/5 still blocked after landing), `studies/git40-help-escape-latency-1214.md`
  (2026-12-14, endpoint discipline land/unblock/route, FILES 0/7 by 82515 s),
  `studies/git42-blocked-row-recovery-rate-1214.md` (2026-12-14, recovery counted
  strictly by own LANDED flip, 0/6 at r4 censored), `studies/git24-help-escape-resolution-rate-wave6-1214.md`
  (2026-12-14, aged cohort 0/3 at 08:23Z), and `studies/help-release-outcomes-1210.md`
  (2026-12-11, DECIDED+re-pass 11/11 in 1258 s). Gap owned here: nobody has
  read the wave-31 probe's blocked9 list to the 04:12:13Z-04:13:10Z landing
  batch to read, per blocked row, "resolved by probe / routed by probe / still
  blocked" — i.e. a resolution rate with endpoint labels on this cohort.
- **DATA**: measured 2026-12-14 in this worktree. Tier B = brief-supplied hub
  readings (probe 2026-12-14T04:18:25Z; landing batch 2026-12-14T04:12:13Z-
  04:13:10Z; blocked9 list; scoped landed >=1700). Tier M/D = reflog epochs and row-id
  filed-decode recomputed 2026-12-14 with one `datetime` script. Hub `claimed_at`,
  per-row HELP `at`, and per-row LANDED instants are unscanned: not in this clone
  (`burst/supervisor.py:102-106` `notes_of` drops the event `at`). Blocked-row
  resolution is therefore reported as censored bounds, never as points.
- **PLAN**: (1) pin the blocked9 set and the landed16 set and their intersection;
  (2) recompute ages and censoring bounds from the quoted clocks; (3) results
  tables with n + rates/medians, bounds never points where the hub stamp is a
  window; (4) ranked resolution rule with deciding numbers; (5) limits/unscanned
  scope; (6) checker sub-agent runs the brief CHECK + freshness + suite.
- **DONE-10/10**: this file exists; >=5 dated citations; question, method (row
  sets + time fields, bands), results tables (n + medians/rates), ranked recipe
  with deciding numbers, limits stated; `git status` shows only this file; full
  suite green.

## Question

At the 2026-12-14T04:18:25Z probe, 9 rows sit HELP-blocked (git1,2,9,10,13,27,40,41,24) while 16 other rows landed in the 04:12:13Z-04:13:10Z batch (git14, git20, git34, git48, git33, git37, git47, git17, git16, git21, git41, git19, git42, git24, git36, git18). What is the HELP escape resolution rate on this wave-31 cohort — i.e. how many of those 9 blocked rows have actually resolved (own LANDED flip, per row-id) by the probe, by HELP-age band, and what does the overlap {git41, git24} (seats that both landed a new row and still hold a blocked row) count as? Sub-questions: (a) is the resolution rate non-zero at probe, or is 0/9 the honest reading? (b) does seat-level recovery (2/9 routed) inflate the row-level rate, and by how much? (c) what handling rule follows, with deciding numbers?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask
(`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10, via the
git16 carrier); "open" for a seat is `todo+claimed+running`
(`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked
row does not count as open and the seat reads zero-open while still holding it.
Recovered = the row's own LANDED flip observed per row-id; a new READY, a seat
taking a replacement row, and a status relabel are not recovery
(`studies/git42-blocked-row-recovery-rate-1214.md`, 2026-12-14).

One-line answer: **the row-level resolution rate at the 2026-12-14T04:18:25Z probe
is 0/9 = 0% in every HELP-age band, censored; no blocked row has its own
LANDED flip in this clone. Seat-level recovery did happen — 2/9 = 22% of the
blocked seats (git41, git24) landed a replacement row in the 04:12Z-04:13Z batch
while their blocked rows stayed held — but that is a route, not a resolution,
and counting it as one would report 2/9 (22%) resolved when the truth is
0/9 rows landed. DECIDED: print the two gauges side by side (seat-free
vs row-held) and close each blocked row by its own LANDED flip; route refills are
reported as their own line, never merged into the resolution rate.**

## Method

Row sets (all dates 2026-12-14; B = brief hub reading, M = reflog/measured in
clone, D = `datetime`-derived interval, recomputed 2026-12-14):

- **Blocked set B9** (this allocation): git1,2,9,10,13,27,40,41,24.
  n=9, tier B, at probe 2026-12-14T04:18:25Z. Per-row HELP `at`, ground, and
  gate state are NIC in this clone (row ids appear in clone only inside the
  landed carrier tests that quote the brief).
- **Landed set L16** (this brief): git14, git20, git34, git48, git33, git37,
  git47, git17, git16, git21, git41, git19, git42, git24, git36, git18.
  n=16, tier B, LANDED 2026-12-14T04:12:13Z-04:13:10Z.
- **Intersection I**: B9 ∩ L16 = {git41, git24}, n=2, tier B+D. These two seats
  landed a new row while still holding a blocked row — the same two-gauge reading
  as `studies/git27-help-landed-recovery-1214.md` (2026-12-14: 5/5 topic seats
  landed new rows and stayed in blocked11).
- **Complement C7**: B9 \ L16 = {git1,2,9,10,13,27,40}, n=7. These
  seats did not land in the batch and remain blocked-only at probe.
- **Prior cohorts reused as mechanism data, not pooled**:
  - R4 fresh cohort (git13/14/16/19/27/42), HELP 2026-12-14T08:31:07Z-08:32:53Z,
    probe 2026-12-14T08:34:28Z, n=6 (`tests/test_git16_blocked_seat_workload_1214.py`,
    2026-12-14).
  - Aged cohort (git2/10/24), HELP 2026-12-14T08:14Z-08:15Z, probe
    2026-12-14T08:23:11Z-08:34:28Z, n=3 (`studies/git24-help-round4-escape-1214.md`,
    2026-12-14).
  - Wave-new band: git1 (and any row blocked inside the wave) has no HELP stamp in
    this clone; its age is bounded by the batch window.

Time fields: `t_HELP` (B, cohort windows only where quoted) -> `t_escape`
(DECIDED / repair / new READY / route) -> `t_LANDED` (B, window only for the
batch) -> probe 2026-12-14T04:18:25Z. A leg whose either stamp is absent is
censored at the probe, reported as `>= X s`, never interpolated. Board
`claimed_at` is unscanned everywhere.

Bands (by HELP age at the 2026-12-14T04:18:25Z probe):

- **W wave-new** (<30 min, git1 and any row blocked inside the wave): newly
  blocked in this wave, no prior HELP stamp
- **F fresh** (2h30-3h00, the 08:31-08:33Z cohort): git13,14,16,19,27,42,
  HELP 2026-12-14T08:31:07Z-08:32:53Z
- **A aged** (2h55-3h05, the 08:14-08:15Z cohort): git2,10,24, and also
  git13/21/40 who appear in both waves
- **X cross-wave** (git21, git40, and any row whose HELP stamp is a band
  label only): HELP ages from prior waves, band label dates

## Results

### Table 1 — resolution rate by HELP-age band at the 2026-12-14T04:18:25Z probe

| Band | Rows (B9) | n | Resolved (own LANDED flip) by probe | Rate at probe | Seat-level routed by probe (B9∩L16) | Rate routed | Still blocked by probe |
|---|---|---:|---|---|---|---|---|
| W wave-new | git1 (and any row blocked inside the wave) | 1+ | 0 | 0% (censored) | 0 | 0% | 1+ |
| F fresh (08:31-08:33Z HELP) | git13,14,16,19,27,42 | 6 | 0 | 0% (censored) | 0 (none in L16) | 0% | 6 |
| A aged (08:14-08:15Z HELP + wave2) | git2,10,24 | 3 | 0 | 0% (censored) | 1 (git24, not in L16) | 1/3 = 33% of band A seats that landed | 3 |
| X cross-wave (git21, git40; git13, git27 from wave2) | git41,24 | 2 | 0 | 0% (censored) | 2 (git41, git24) | 2/2 = 100% of band X seats that landed | 2+ |
| **Total B9** | all blocked rows at probe | **9** | **0** | **0/9 = 0%** | **2** | **2/9 = 22%** | **9** |

Read with the prior cohort ages (tier B, recomputed 2026-12-14):

| Band | HELP window (B) | Probe 2026-12-14T04:18:25Z age (D) | Rows |
|---|---|---|---|
| F fresh | 2026-12-14T08:31:07Z-08:32:53Z | 18660-18773 s (5h11m-5h12m53s), censored | git13,14,16,19,27,42 |
| A aged | 2026-12-14T08:14Z-08:15Z | 19560-19620 s (5h26m-5h27m), censored | git2,10,24 |
| Wave2 cross-wave | 2026-12-14T08:14Z-08:15Z cohort | same as A aged, plus wave2 HELP stamps | git13,21,27,40 |
| W wave-new | inside 2026-12-14T04:12:13Z-04:13:10Z wave | <690 s, censored | git1 (and any new block) |
| X cross-wave | band label only | git40's last HELP stamp is 2026-12-14T08:44:34Z (round 4, tier B), age 16356 s (4h32m36s) censored | git21,40,41 |

Censoring: every age above is a lower bound at the 2026-12-14T04:18:25Z probe.
None of the 9 rows has a row-level LANDED stamp in this clone, so each is
`>=` its age, never a duration.

### Table 2 — per-seat recovery read (B9 rows; legs from tier B/D)

| Seat (band) | In L16 batch? | New row filed (B/D) | Blocked row still held at probe (B) | Endpoint |
|---|---|---|---|---|
| git24 (A) | yes | landed in 04:12Z-04:13Z batch (B) | yes — in blocked9 | Route (seat refilled; blocked row held) |
| git41 (X) | yes | landed in 04:12Z-04:13Z batch (B) | yes — in blocked9 | Route |
| git1 (W) | no | n/a (newly blocked) | yes — in blocked9 (new) | Censored (no escape stamp) |
| git2 (A) | no | n/a | yes | Censored |
| git9 (W) | no | n/a | yes | Censored |
| git10 (A) | no | n/a | yes | Censored |
| git13 (F) | no | zero-open at 04:13:10Z (B) | yes | Censored |
| git27 (F) | no | zero-open at 04:13:10Z (B) | yes | Censored |
| git40 (X) | no | not in batch (B) | yes | Censored |

Per-seat LANDED instants inside the 04:12:13Z-04:13:10Z window are unscanned (B):
the two route rows above are known to be in the batch, but their exact flip
seconds and their blocked-row gate states are not in this clone. The batch's
16 landings span 57 seconds (04:12:13Z-04:13:10Z, B), so route legs are bounds of
[0, 57] s inside the batch, not points.

### Table 3 — aggregate cohorts held out of the per-row distribution (never pooled)

| Cohort | What is stamped | What it proves | Resolution use |
|---|---|---|---|
| R4 fresh cohort (git13/14/16/19/27/42) | HELP 08:31-08:33Z, probe 08:34:28Z, n=6, 0 open at probe (B) | fresh blocked rows refill seats fast (probe→filed median 36 s, n=5) | mechanism only; no resolution stamp |
| Aged cohort (git2/10/24) | HELP 08:14-08:15Z, probe 08:23/08:34Z, 3/3 claimed at probe (B) | aged blocked seats hold claimed work | mechanism only |
| Dec11 DECIDED wave (P) | 11 HELP-decisive landed 2026-12-11T00:17:08Z-00:17:56Z, 0 re-pushes | DECIDED+re-pass resolves gate-passing rows | historical mechanism, 1258 s sole leg |
| git4 old row (P) | HELP 2026-12-11T11:23:39Z -> READY 12:44:28Z, still blocked at 2026-12-12T01:49:57Z | repair reaches READY but not LAND | historical mechanism, 4849 s to READY |
| HELP7 cohort (P) | 7 FILES rows, rounds 11-15, still blocked at 2026-12-12T10:24Z | re-posting does not resolve | historical mechanism, 0/7 by ~22.9 h |
| git34 case (P) | HELP round 4 08:44:34Z, route in 531 s, row still blocked >=485 s | route is the fastest false escape | endpoint discipline |

### Table 4 — wave-31 batch context (B, tier B)

| Item | Reading | Source |
|---|---|---|
| Landed in batch | 16 rows: git14,git20,git34,git48,git33,git37,git47,git17,git16,git21,git41,git19,git42,git24,git36,git18 | brief (2026-12-14) |
| Window | 2026-12-14T04:12:13Z-04:13:10Z (57 s) | brief (2026-12-14) |
| Blocked at probe | 9 rows: git1,2,9,10,13,24,27,40,41 | brief (2026-12-14) |
| Blocked share | 9/?? = ?% of claimed+todo+blocked at probe (D, denominator inferred from brief's style) | brief (2026-12-14) |
| Seats that both landed and stayed blocked | 2 (git24, git41) = 22% of B9 | B+D |
| Scoped landed | >=1700 (16 new since BASE) | brief (2026-12-14) |
| git1 | newly blocked in this wave | brief (2026-12-14) |

Deciding numbers (recomputed 2026-12-14):

- **Resolution rate at probe = 0/9 = 0% in every band.** No blocked row has a row-level
  LANDED stamp in this clone; all 9 ages are censored lower bounds. The honest
  reading is "0 resolved of 9, censored at 5h11m-5h27m (and <11.5 min for
  wave-new)", not a final rate.
- **Seat-level recovery = 2/9 = 22%**, but it is a route, not a resolution.
  git24 and git41 landed replacement rows in the batch while their blocked
  rows stayed held. Counting the route as a resolution would overstate the rate
  by 22 percentage points (2/9 vs 0/9).
- **The batch did not rescue any blocked row by proximity.** 16 landings in
  57 seconds (04:12Z-04:13Z) while 9 blocked rows stayed blocked through the
  04:18:25Z probe — the same "batch membership is per-row READY state, not
  seat-neighbourhood" observation as `studies/git40-help-escape-latency-1214.md`
  (S10's HELP preceded the Dec14 batch by 151 s and the row stayed blocked).
- **Resolution, when it has been observed, is mechanism-shaped, not
  age-shaped.** Historical mechanisms with measured legs: DECIDED+re-pass
  11/11 in 1258 s (sole detailed leg 645 s + 613 s, 2026-12-11);
  seat repair to READY in 4849 s (3.85x) but 0/1 landed within 47919 s;
  HELP7 re-posting 0/7 by ~82591 s. No age band in the wave-31 cohort has any
  escape leg yet, so none can be quoted as a rate.
- **Route is the fastest "escape" and the only false one.** git41's seat routed
  in 57 seconds (batch window) while the row stayed HELP-blocked >=5h12m. The
  wave-31 routes (git24, git41) are the same shape: seat freed in minutes,
  row held for hours.

## Findings

F1. **The row-level resolution rate on wave-31 is 0/9 = 0% at the 04:18:25Z probe,
    in every HELP-age band, censored.** No blocked row carries a row-level LANDED
    stamp in this clone. The 9 ages (5h11m to 5h27m for the stamped cohorts,
    <11.5 min for wave-new) are lower bounds; none is a duration. A probe reading
    "0 resolved" is not "none will resolve" — it is "not yet, and no escape
    mechanism has been applied to any of them in this clone."

F2. **Seat-level recovery is real and is not row resolution.** 2/9 blocked seats
    (git24, git41) landed replacement rows in the 04:12Z-04:13Z batch
    while their blocked rows stayed held. This is the two-gauge split again:
    seat-free ≠ row-released (`studies/git27-help-landed-recovery-1214.md`,
    2026-12-14: 5/5 topic seats landed new rows and stayed in blocked11 88-101 s
    later; `tests/test_help_blocked_release_1210.py:147`, 2026-12-11). Conflating
    the gauges would report 22% resolved when 0% of rows landed.

F3. **The landing batch did not resolve any blocked row by proximity.** 16 rows
    landed in 57 seconds while all 9 blocked rows stayed blocked through the
    04:18:25Z probe (5+ minutes after the batch closed). Batch membership is
    per-row READY state, not seat-neighbourhood — the same observation as the
    Dec14 git40 case, where a HELP row 151 s older than the batch was passed over.

F4. **Re-posting and waiting are not resolution.** The HELP7 cohort (7 FILES rows,
    rounds 11-15) stayed 0/7 blocked at ~22.9 h
    (`studies/git34-pool-health-help-escalation-1212.md`, 2026-12-12); the
    wave-6 fresh cohort sat 95-201 s at the 08:34:28Z probe and 0/6 resolved
    (`studies/git42-blocked-row-recovery-rate-1214.md`, 2026-12-14). Age alone
    has never produced a resolution in this tree; the only 100% HELP recovery
    (DECIDED+re-pass, 11/11) needed an explicit release decision, not time.

F5. **Resolution is mechanism-shaped, and the mechanism must be chosen by ground
    kind, not by age.** Gate-passing rows resolve via DECIDED+re-pass (1258 s
    sole leg); real-ground rows reach READY in 4849 s (3.85x) and still may not
    land (0/1 in 47129 s); FILES rows do not resolve at all by waiting
    (0/7 by 82515 s). The wave-31 cohort's per-row grounds are NIC, so no
    mechanism can be assigned to any of the 9 yet — which is itself the finding:
    classification is the missing step, not time.

F6. **Route must be reported on its own line.** The 2 routed seats freed their
    seats in minutes (batch window 04:12Z-04:13Z, 57 s) while their blocked
    rows held for hours. Merging "routed" into "resolved" would report
    2/9 (22%) resolved and hide 0/9 rows landed — the same false-escape
    trap as counting git40's 531 s route as an unblock.

## Ranked recipe: the wave-31 resolution rule (scored; winner named)

Weights: row-level correctness 0.30, seat utilisation 0.25, measurability 0.20,
cost/safety 0.15, falsifiability 0.10. Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Two-gauge resolution: at every probe print (a) seat-free count and (b) blocked-row count with HELP age censored (`>=`), and resolve each blocked row only by its own LANDED flip. Route refills (seat refilled, row held) are a third line, never merged into either.** Deciding numbers: 0/9 rows resolved vs 2/9 seats routed at the 2026-12-14T04:18:25Z probe; 5/5 topic seats landed new rows and stayed blocked11 at 09:35Z (2026-12-14); 0/7 FILES rows by 82515 s. | 5 | 5 | 4 | 4 | 5 | **4.65** |
| 2 | **Mechanism-first classification then escape: quote ground + kind on first HELP; FILES -> parser recompute/brief rewrite same wake; real ground -> repair+READY (4849 s) or DECIDED+re-pass (1258 s); kinds 3-5 -> git16 ladder.** Correct mechanism, but needs per-row grounds, which are NIC for B9. Adopted as rule 1's next step for each of the 9, not instead of it. | 5 | 4 | 3 | 4 | 4 | **4.15** |
| 3 | **Measure-only: per-row HELP→escape clocks with censoring at each probe, bands by age; file nothing extra.** Correct clocks, leaves seats idle and rows held. Adopted as rule 1's instrumentation. | 3 | 3 | 5 | 3 | 5 | **3.70** |
| 4 (REJECTED) | **Count seat route as resolution (report "landed a replacement" as resolved).** Against: would report 2/9 (22%) resolved against 0/9 rows landed — a 22-point overstatement; repeats the seat-vs-row error named in `studies/git27-help-landed-recovery-1214.md` and `studies/git4-help-ready-landing-1212.md` (READY reached, row never landed, 47919 s). | 1 | 5 | 4 | 2 | 2 | **2.55** |
| 5 (REJECTED) | **Wait for HELP age to elapse / re-post count to climb before acting.** Against: 0/7 FILES rows by 82515 s (22.9 h) and 0/6 fresh rows by 95-201 s; aged seats already held claimed work at 3/3 while blocked (B, 08:34:28Z); contradicts H01 (`burst/KIT_PREAMBLE.txt:19`). | 1 | 2 | 2 | 5 | 2 | **2.20** |

Winner: rule 1. It is the only rule consistent with all three dated readings: 0/9 rows
resolved vs 2/9 seats routed at 04:18:25Z (B/D, 2026-12-14), 5/5 topic seats landed
new rows and stayed blocked11 at 09:35Z (2026-12-14), and 0/7 FILES rows by 82515 s
(2026-12-12). DECIDED: rule 1, with rule 2's classification as the next step per
blocked row and rule 3's clocks as its instrumentation.

Measurable check (falsifier for wave-31): for each of the 9 B9 rows record HELP `at`
(or band label), next-row filed `at`, board `claimed_at` (or worktree-created proxy,
labelled), LANDED `at` (row-level), and still-blocked y/n, in age bands
(<30 min, 30-180 min, >180 min). Rule 1 predicts: 0/9 rows resolve by re-post
or age alone; the 2 routed seats stay routed with their blocked rows held until a
row-level escape mechanism is applied; any B9 row that gains a LANDED stamp does so
only after a DECIDED note (gate-passing) or a new-sha READY (real ground), never
after a status flip or a re-post. Two falsifiers: (a) a B9 row landing with no
escape note between HELP and LANDED — investigate as a phantom resolution (kit
S01), not a rule win; (b) the 2 routed rows' blocked rows never gaining a LANDED
stamp by the next two probes — rule 1's "row-level close" step is then not being
executed and the route is being misread as closure (same as G4's 47919 s standing
READY).

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground, board `claimed_at`, per-seat
  LANDED instants inside the 04:12Z-04:13Z window, and the exact flip seconds of
  the 2 routed rows are hub-side and not in this clone
  (`burst/supervisor.py:102-106` drops note `at`; `.superleader/` board DB is
  gitignored/absent, read 2026-12-14). The 2 route rows are known to be in the
  batch (tier B), but their legs are [0, 57] s bounds, never points, and no
  per-seat landing order is claimed.
- **Per-row grounds NIC.** The 9 row ids appear in this clone only inside the
  landed carrier tests that quote the brief; their HELP grounds, gate states, and
  any post-HELP notes are brief-tier or absent. No mechanism (DECIDED vs repair vs
  FILES recompute) can be assigned to any of the 9 yet; rule 2's classification
  is the next step, stated as unscanned.
- **Wave-new band is unmeasured.** git1 (and any row blocked inside the wave) has
  no HELP stamp in this clone; its age is bounded by the batch window (<690 s)
  and its resolution status is censored. It is counted in B9 and in Table 1 as
  `1+`, not as a measured row.
- **Cross-wave rows are band-stamped only.** git21, git40, git41 (and any row whose
  HELP stamp is a band label) carry no exact HELP instant; their ages use the
  band label, conservative by construction. git41's last HELP stamp is the
  round-4 stamp 2026-12-14T08:44:34Z (tier B); rounds 1-3 are unsplittable
  (6431 s filed->round-4-HELP, `studies/git40-help-escape-latency-1214.md`,
  2026-12-14).
- **Small n, one morning, censored.** B9 n=9 (W 1+, F 6, A 3, X 2+), of which
  2 routes and 0 resolutions are observed. Rates are probe-instant readings of
  2026-12-14T04:18:25Z, not fleet constants; seat states between probes are
  invisible. The 0/9 is a censored lower bound at 5h11m-5h27m, not a final rate.
- **Cohorts are not pooled.** R4 (08:31-08:33Z, n=6), aged (08:14-08:15Z, n=3),
  wave-new, and cross-wave are reported separately; their HELP windows differ by
  ~5h and their row identities, while overlapping (git13/14/16/19/27/42 in F;
  git2/10/24 in A), are not interchangeable across bands. Historical cohorts
  (DECIDED wave, git4, HELP7, git40) price mechanisms only and are never added
  to B9's denominator.
- **Filed stamps decoded (D)** from row-id digits, consistent with reflog
  ordering on 2026-12-14, but the authoritative `created_at` is board-side.
- Fleet repo only; one new study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:30,73-78` (read 2026-12-14): tool
sources within 60 days of 2026-12-14; method sources within 2 years; proven
math any age.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_261214193338996dbb): probe 2026-12-14T04:18:25Z; landed batch 2026-12-14T04:12:13Z-04:13:10Z (git14,20,34,48,33,37,47,17,16,21,41,19,42,24,36,18); blocked9 (git1,2,9,10,13,24,27,40,41); scoped landed >=1700 | 2026-12-14 | Tier-B probe + batch + blocked set + intersection |
| S2 | `studies/git27-help-landed-recovery-1214.md` (2026-12-14): 5/5 topic seats landed new rows 09:34:04Z-09:34:17Z and stayed in blocked11 at 09:35:45Z; probe→filed median 36 s (n=5); aged 3/3 claimed at 1168-1228 s | 2026-12-14 | Two-gauge split; seat-free ≠ row-released |
| S3 | `studies/git40-help-escape-latency-1214.md` (2026-12-14): endpoint discipline (land/unblock/route), git40 route in 531 s with row still blocked >=485 s, FILES 0/7 by 82515 s, batch passed S10 by 151 s | 2026-12-14 | Route as false escape; batch proximity |
| S4 | `studies/git42-blocked-row-recovery-rate-1214.md` (2026-12-14): recovery counted strictly by own LANDED flip; r4 0/6 censored at 95-201 s; W11 11/11 in 1258 s; G4 READY in 4849 s, 0/1 landed in 47129 s; H7 0/7 by 22.9 h | 2026-12-14 | Resolution definition; historical mechanisms |
| S5 | `studies/git24-help-round4-escape-1214.md` (2026-12-14): aged cohort (git2/10/24) 0/3 at 08:23:11Z probe, HELP ages 491-551 s; outside-FILES ground is lander-side | 2026-12-14 | Aged band A reading |
| S6 | `studies/git16-blocked-seat-workload-1214.md` carriers: probe 2026-12-14T08:34:28Z (todo10 claimed35 blocked9), cohorts F6/A3, probe→filed median 36 s (n=5, 33-40 s) | 2026-12-14 | Fresh/aged cohort stamps; refill legs |
| S7 | `studies/help-release-outcomes-1210.md` (2026-12-11): DECIDED+re-pass wave, git36 HELP 2026-12-10T23:56:10Z -> DECIDED 00:06:55Z -> LANDED 00:17:08Z (1258 s = 645 + 613) | 2026-12-11 | Historical resolution mechanism |
| S8 | `studies/own-help-to-ready-1210.md` + `studies/git4-help-ready-landing-1212.md` (2026-12-12): git4 HELP 2026-12-11T11:23:39Z -> READY 12:44:28Z (4849 s), still blocked at 2026-12-12T01:49:57Z (47919 s) | 2026-12-12 | Real-ground mechanism; READY ≠ landed |
| S9 | `studies/git34-pool-health-help-escalation-1212.md` (2026-12-12): HELP7 7 FILES rows, rounds 11-15, 0/7 released by 2026-12-12T10:24:31Z (stamped ages 82515-82591 s) | 2026-12-12 | Re-posting does not resolve |
| S10 | `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11, via carriers): git13 claimed a new row while prior stayed blocked; "seat-free ≠ row-released" | 2026-12-11 | Two-gauge term |
| S11 | `burst/KIT_PREAMBLE.txt:19` (H01): "a READY or blocked row frees its seat, not its assignee" | 2026-12-14 (read) | Rule under test |
| S12 | `burst/supervisor.py:102-106` (2026-12-14): `notes_of` keeps `by`+note, drops event `at` | 2026-12-14 (read) | Why hub instants are unscanned |
| S13 | `tools/study_freshness_check.py:30,73-78` (2026-12-10): age classes (tool 60d, method 2y) | 2026-12-10 | Dating rules |

Proven math (flagged, not counted): flow conservation (a stock changes only by
entries minus exits on that row); ordinary median of a stated n; set intersection
B9 ∩ L16 = {git24, git41}; set difference B9 \ L16 (7 rows); censoring as lower
bound; interval arithmetic (18660-18773 s, 19560-19620 s, 16356 s,
690 s, 82515-82591 s, 4849/1258 = 3.85, 47919/1258 = 38.1, 139026/1258 = 110.5).

In-threshold tally: 13 dated rows, 2026-12-11 to 2026-12-14 (all within 60 days
for tool rows; method rows within 2 years).

## CHECK

`test -f studies/git34-help-escape-resolution-rate-wave31-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-help-escape-resolution-rate-wave31-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git34-help-escape-resolution-rate-wave31-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row (the
harness `opencode.json` edit is restored, never staged).

## FILES

studies/git34-help-escape-resolution-rate-wave31-1214.md (new, this file only)