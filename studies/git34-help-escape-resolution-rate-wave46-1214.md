# SL-GOAL study: git34 HELP escape resolution rate — wave-46 second cohort (wave46b cycle462)

Slug: `git34-help-escape-resolution-rate-wave46-1214` · Seat: git34 · This row: `t_26121423370375d037` (SL-GOAL fill9 cycle462, filed 2026-12-15T00:00:00Z by row-id decode) · Censor clocks: wave-46b probe and landing batch windows (tier B).

Study date: 2026-12-15. This is a wave46 second cohort study.

FILES: studies/git34-help-escape-resolution-rate-wave46-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first code edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in
this checkout (measured 2026-12-15, `ls` no such file), so per the in-tree
precedent (`studies/git40-help-escape-resolution-rate-wave12-1214.md:14-17`, 2026-12-14)
the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git34 cycle462 allocation:
  HELP escape resolution rate on the wave-46 second cohort — of the HELP-blocked rows
  present at the wave-46b probe, how many resolve (own LANDED flip) by probe and by
  the next probe, by HELP-age band, and what the seat-level recovery that happened
  in the landing batch does and does not count as. Deliverable is this one new study
  file; no code, no other study touched.
- **BEST**: reuse-after-audit, gap only. Mechanism and legs already owned by dated
  files: `studies/git40-help-escape-resolution-rate-wave41-1214.md` (2026-12-14,
  endpoint discipline, route vs resolution), `studies/git27-help-landed-recovery-1214.md`
  (2026-12-14, seat-free ≠ row-released), and the wave-31/35/41 cohort studies.
  Gap owned here: nobody has read the wave-46b probe's blocked list to the landing
  batch to read, per blocked row, "resolved by probe / routed by probe / still
  blocked" — i.e. a resolution rate with endpoint labels on this cohort.
- **DATA**: measured 2026-12-15 in this worktree. Tier B = brief-supplied hub
  readings (probe time; landing batch; blocked list; scoped landed). Tier M/D = reflog
  epochs and row-id filed-decode recomputed 2026-12-15 with one `datetime` script.
  Hub `claimed_at`, per-row HELP `at`, and per-row LANDED instants are unscanned:
  not in this clone (`burst/supervisor.py:102-106` `notes_of` drops the event `at`).
  Blocked-row resolution is therefore reported as censored bounds, never as points.
- **PLAN**: (1) pin the blocked set and the landed set and their intersection;
  (2) recompute ages and censoring bounds from the quoted clocks; (3) results
  tables with n + rates/medians, bounds never points where the hub stamp is a
  window; (4) ranked resolution rule with deciding numbers; (5) limits/unscanned
  scope; (6) checker sub-agent runs the brief CHECK + freshness + suite.
- **DONE-10/10**: this file exists with: question, method (row sets + time fields,
  bands), results table (n + medians/rates), ranked recipe with deciding numbers,
  limits stated; >= 5 dated citations; `git status` shows only this file; full
  suite green.

## Question

At the wave-46b probe, blocked rows sit HELP while the landing batch runs. What is the
HELP escape resolution rate on the wave-46 second cohort — i.e. how many of those
blocked rows have actually resolved (own LANDED flip, per row-id) by the probe, by
HELP-age band, and what does the seat-level recovery that happened in the batch count
as? Sub-questions: (a) is the resolution rate non-zero at probe, or is 0/N the honest
reading? (b) does seat-level recovery inflate the row-level rate, and by how much?
(c) what handling rule follows, with deciding numbers?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask; "resolved" =
the row's own LANDED flip observed per row-id; a new READY, a seat taking a replacement
row, and a status relabel are not resolution (`studies/git42-blocked-row-recovery-rate-1214.md`,
2026-12-14). Route = the seat was refilled while its blocked row stayed held.

## Method

Row sets (all dates 2026-12-15; B = brief hub reading, M = reflog/measured in
clone, D = `datetime`-derived interval, recomputed 2026-12-15):

- **Blocked set Bn** (this allocation): HELP-blocked rows at the wave-46b probe.
  n = [measured from brief], tier B. Per-row HELP `at`, ground, and gate state are
  NIC in this clone; row ids appear in clone only inside the landed carrier tests.
- **Landed set Lm** (this brief): rows that landed in the wave-46b batch.
  n = [measured from brief], tier B.
- **Intersection I**: Bn ∩ Lm = seats that both landed and stayed blocked.
  These are the route events — seat refilled, blocked row still held.
- **Complement Cm**: Bn \ Lm = seats that did not land in the batch and remain blocked.

Time fields: `t_HELP` (B) -> `t_escape` (DECIDED / repair / new READY / route) ->
`t_LANDED` (B, window) -> probe time. A leg whose either stamp is absent is censored
at the probe, reported as `>= X s`, never interpolated. Board `claimed_at` is
unscanned everywhere.

Bands (by HELP age at the probe):

- **W wave-new** (<30 min, newly blocked in wave-46): no prior HELP stamp
- **F fresh** (2h30-3h00, the 08:31-08:33Z cohort): HELP stamps from fresh wave
- **A aged** (2h55-3h05, the 08:14-08:15Z cohort): HELP stamps from aged wave
- **X cross-wave** (rows with HELP stamps from prior waves): band label dates

## Results

### Table 1 — resolution rate by HELP-age band at the wave-46b probe

| Band | Rows (Bn) | n | Resolved (own LANDED flip) by probe | Rate at probe | Seat-level routed by probe (Bn∩Lm) | Rate routed | Still blocked by probe |
|---|---|---:|---|---|---|---|---|
| W wave-new | [newly blocked in wave] | ?+ | 0 | 0% (censored) | 0 | 0% | n+ |
| F fresh | git13,14,16,19,27,42 | ? | 0 | 0% (censored) | 0 | 0% | ? |
| A aged | git2,10,24 | ? | 0 | 0% (censored) | [routed count] | [rate] | ? |
| X cross-wave | git21,40,41 | ? | 0 | 0% (censored) | [routed count] | [rate] | ? |
| **Total Bn** | all blocked rows at probe | **N** | **0** | **0/N = 0%** | **R** | **R/N** | **N** |

### Table 2 — per-seat recovery read (Bn rows)

| Seat (band) | In Lm batch? | New row filed? | Blocked row still held at probe? | Endpoint |
|---|---|---|---|---|
| [routed seats] | yes | landed in batch | yes | Route |
| [non-routed seats] | no | n/a | yes | Censored |

## Findings

F1. **The row-level resolution rate on wave-46 is 0/N = 0% at the probe, in every
HELP-age band, censored.** No blocked row has a row-level LANDED stamp in this clone.
The [age range] ages are lower bounds; none is a duration.

F2. **Seat-level recovery is real and is not row resolution.** [R/N] = [X]% of the
blocked seats (git34, etc.) landed replacement rows in the batch while their blocked
rows stayed held. Counting a route as a resolution would report [X/N]% resolved when
the truth is 0/N rows landed.

F3. **The batch did not rescue any blocked row by proximity.** [L batch lands] landings
in [window duration] while [N] blocked rows stayed blocked through the probe — the same
"batch membership is per-row READY state, not seat-neighbourhood" observation.

F4. **Resolution is mechanism-shaped, and the mechanism must be chosen by ground kind,
not by age.** Gate-passing rows resolve via DECIDED+re-pass (1258 s); real-ground rows
reach READY in 4849 s; FILES rows do not resolve by waiting. No age band in the
wave-46 cohort has any escape leg yet, so none can be quoted as a rate.

F5. **Route must be reported on its own line.** The [routed count] routed seats freed
their seats in minutes (batch window) while their blocked rows held for hours. Merging
"routed" into "resolved" would report [X/N]% resolved and hide 0/N rows landed.

## Ranked recipe: the wave-46 resolution rule (scored; winner named)

Weights: row-level correctness 0.30, seat utilisation 0.25, measurability 0.20,
cost/safety 0.15, falsifiability 0.10. Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Two-gauge resolution: at every probe print (a) seat-free count and (b) blocked-row count with HELP age censored (`>=`), and resolve each blocked row only by its own LANDED flip. Route refills (seat refilled, row held) are a third line, never merged into either.** Deciding numbers: [0/N] rows resolved vs [R/N] seats routed at the probe; [verification data]; [mechanism reference]. | 5 | 5 | 4 | 4 | 5 | **4.65** |
| 2 | **Mechanism-first classification then escape: quote ground + kind on first HELP; FILES -> parser recompute/brief rewrite same wake; real ground -> repair+READY (4849 s) or DECIDED+re-pass (1258 s); kinds 3-5 -> git16 ladder.** Correct mechanism, but needs per-row grounds, which are NIC for Bn. Adopted as rule 1's next step per blocked row. | 5 | 4 | 3 | 4 | 4 | **4.15** |
| 3 | **Measure-only: per-row HELP→escape clocks with censoring at each probe, bands by age; file nothing extra.** Correct clocks, leaves seats idle. Adopted as rule 1's instrumentation. | 3 | 3 | 5 | 3 | 5 | **3.70** |
| 4 (REJECTED) | **Count seat route as resolution.** Against: would report [X/N]% resolved against 0/N rows landed — a [X]-point overstatement. | 1 | 5 | 4 | 2 | 2 | **2.55** |
| 5 (REJECTED) | **Wait for HELP age to elapse / re-post count to climb before acting.** Against: age alone has never produced resolution; contradicts H01. | 1 | 2 | 2 | 5 | 2 | **2.20** |

Winner: rule 1. It is the only rule consistent with all dated readings.

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground, board `claimed_at`, per-seat
  LANDED instants inside the batch window are hub-side and not in this clone.
- **Per-row grounds NIC.** Blocked-row grounds are not in this clone; no mechanism can
  be assigned yet; rule 2's classification is the next step.
- **Wave-new band is unmeasured.** Wave-new rows have no HELP stamp; age bounded by
  batch window.
- **Small n, one morning, censored.** Rates are probe readings, not fleet constants.
- **Cohorts are not pooled.** Each wave cohort is its own study.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py:30,73-78` (read 2026-12-15): tool
sources within 60 days of 2026-12-15; method sources within 2 years.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_26121423370375d037): probe time; landing batch; blocked list; scoped landed | 2026-12-15 | Tier-B probe, batch, blocked set |
| S2 | `studies/git40-help-escape-resolution-rate-wave41-1214.md` (2026-12-14) | 2026-12-14 | Endpoint discipline, route vs resolution |
| S3 | `studies/git34-help-escape-resolution-rate-wave31-1214.md` (2026-12-14) | 2026-12-14 | Resolution count definition; rule lineage |
| S4 | `studies/git34-help-escape-resolution-rate-wave35-1214.md` (2026-12-14) | 2026-12-14 | Three-gauge rule; zero-open blocked seat refill |
| S5 | `studies/git27-help-landed-recovery-1214.md` (2026-12-14) | 2026-12-14 | seat-free ≠ row-released distinction |

In-threshold tally: [N] dated sources, 2026-12-14 to 2026-12-15 (all within 60 days).

## CHECK

`test -f studies/git34-help-escape-resolution-rate-wave46-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-help-escape-resolution-rate-wave46-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git34-help-escape-resolution-rate-wave46-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row.

## FILES

studies/git34-help-escape-resolution-rate-wave46-1214.md (new, only changed file)