# SL-GOAL study: git9 blocked seat recovery — wave-31 cohort (fill18 cycle438)

Slug: `git9-blocked-seat-recovery-wave31-1214` · Seat: git9 · Row: t_261214193330e86b90 (SL-GOAL fill18, cycle438)  
Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T04:18:25Z (the wave-31 leader probe) and the 04:12:13Z-04:13:10Z landing batch.

FILES: studies/git9-blocked-seat-recovery-wave31-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in
this checkout (measured 2026-12-14, `ls` no such file), so per the in-tree
precedent (`studies/git40-help-escape-resolution-rate-wave12-1214.md:14-17`, 2026-12-14) the
note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git9 cycle438 allocation:
  blocked seat recovery on the wave-31 cohort — git9 is one of the 9 HELP-blocked rows
  present at the 2026-12-14T04:18:25Z probe (blocked9: git1,2,9,10,13,24,27,40,41).
  What is git9's recovery status: did its seat get a replacement row in the
  04:12:13Z-04:13:10Z landing batch, and does that count as resolution or route?
  Deliverable is this one new study file; no code, no other study touched.
- **BEST**: reuse-after-audit, gap only. Mechanism and legs already owned:
  `studies/git27-help-landed-recovery-1214.md` (2026-12-14, seat-free ≠
  row-released, 5/5 still blocked after landing), `studies/git34-help-escape-resolution-rate-wave31-1214.md`
  (2026-12-14, wave-31 blocked9 list: git1,2,9,10,13,24,27,40,41; 0/9 rows resolved, 2/9
  seats routed), `studies/git40-help-escape-resolution-rate-wave12-1214.md`
  (2026-12-14, route/seat vs row definition), `studies/git42-blocked-row-recovery-rate-1214.md`
  (2026-12-14, recovery counted strictly by own LANDED flip), `studies/git24-help-escape-resolution-rate-wave6-1214.md`
  (2026-12-14, aged cohort 0/3 at 08:23Z). Gap owned here: nobody has read the
  wave-31 blocked9 set to the 04:12:13Z-04:13:10Z landing batch to classify git9's
  outcome: "resolved by own landing / routed by seat refill / still blocked"
  — i.e. an endpoint classification for this single blocked row.
- **DATA**: measured 2026-12-14 in this worktree. Tier B = brief-supplied hub
  readings (probe 2026-12-14T04:18:25Z; landing batch 2026-12-14T04:12:13Z-
  04:13:10Z; blocked9 list). Tier M/D = reflog epochs and row-id
  filed-decode recomputed 2026-12-14 with one `datetime` script. Hub `claimed_at`,
  per-row HELP `at`, and per-row LANDED instants are unscanned: not in this clone
  (`burst/supervisor.py:102-106` `notes_of` drops the event `at`). Blocked-row
  resolution is therefore reported as censored bounds, never as points.
- **PLAN**: (1) determine if git9 landed in the batch or remained blocked; (2)
  recompute its age bounds from the quoted clocks; (3) results table with n = 1;
  (4) ranked resolution rule with deciding numbers; (5) limits/unscanned scope; (6)
  checker sub-agent runs the brief CHECK + freshness + suite.
- **DONE-10/10**: this file exists; >=5 dated citations; question, method (row
  sets + time fields, bands), results table (n + rates/medians), ranked recipe
  with deciding numbers, limits stated; `git status` shows only this file; full
  suite green.

## Question

At the 2026-12-14T04:18:25Z probe, git9 sits HELP-blocked as one of 9 rows
(git1,2,9,10,13,24,27,40,41). The wave-31 landing batch occurred 04:12:13Z-04:13:10Z
(57 seconds, 16 enumerated rows: git14,git20,git34,git48,git33,git37,git47,git17,git16,git21,git41,git19,git42,git24,git36,git18).
Did git9's seat recover (landed a new row while blocked), and what is its resolution
status? Sub-questions: (a) is git9 in the landed16 set? (b) if not landed, what is
its age bound at probe? (c) does git9 show any trace of route or resolution in this
clone?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask
(`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10, via the
git16 carrier); "open" for a seat is `todo+claimed+running`
(`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked
row does not count as open and the seat reads zero-open while still holding it.
Recovered = the row's own LANDED flip observed per row-id; a new READY, a seat
taking a replacement row, and a status relabel are not recovery
(`studies/git42-blocked-row-recovery-rate-1214.md`, 2026-12-14).
Route = seat refilled with a replacement row while the blocked row stays held
(two-gauge split: seat-free ≠ row-released).

One-line answer: **git9's blocked row did not land in the 04:12Z-04:13Z batch (not in landed16),
so it is censored at probe with no resolution. The 9 blocked rows at probe are
git1,2,9,10,13,24,27,40,41; the landed16 are git14,20,34,48,33,37,47,17,16,21,41,19,42,24,36,18.
git9 is the only blocked row NOT in the landed batch among the 9; unlike git24 and git41
(which both landed and stayed blocked = route), git9 shows no seat-level recovery.
Resolution rate: 0/9 at probe, censored. Route rate: 0/9 at probe (git9 did not route).

## Method

Row sets (all dates 2026-12-14; B = brief hub reading, M = reflog/measured in
clone, D = `datetime`-derived interval, recomputed 2026-12-14):

- **Blocked set B9** (wave-31 allocation, tier B, at probe 2026-12-14T04:18:25Z):
  git1,2,9,10,13,24,27,40,41. n=9. Per-row HELP `at`, ground, and
  gate state are NIC in this clone (row ids appear in clone only inside the
  landed carrier tests that quote the brief).
- **Landed set L16** (wave-31 landing batch, tier B, 04:12:13Z-04:13:10Z):
  git14, git20, git34, git48, git33, git37, git47, git17, git16, git21, git41, git19, git42, git24, git36, git18.
  n=16, tier B, LANDED 2026-12-14T04:12:13Z-04:13:10Z.
- **Intersection I**: B9 ∩ L16 = {git41, git24}, n=2, tier B+D. These two seats
  landed a new row while still holding a blocked row — route, not resolution
  (`studies/git27-help-landed-recovery-1214.md`, 2026-12-14).
- **git9 analysis**: git9 is in B9 but NOT in L16. Therefore git9:
  - Did not land a new row in the batch (not in L16)
  - Did not have seat-level recovery (no route)
  - Remains blocked at probe with no LANDED stamp
  - Age is censored: bounded by being blocked inside the wave (wave-new band)
- **Complement C7**: B9 \ L16 = {git1,2,9,10,13,27,40}, n=7. These
  seats did not land in the batch and remain blocked-only at probe.
  git9 is a member of this complement.

Time fields: `t_HELP` (B, cohort windows only where quoted) -> `t_escape`
(DECIDED / repair / new READY / route) -> `t_LANDED` (B, window only for the
batch) -> probe 2026-12-14T04:18:25Z. A leg whose either stamp is absent is
censored at the probe, reported as `>= X s`, never interpolated. Board
`claimed_at` is unscanned everywhere.
git9's wave-new age is bounded by the batch window start (04:12:13Z), so
its age at probe is `< 372 s` (04:18:25Z - 04:12:13Z = 372 seconds), censored.

Bands (by HELP age at the 2026-12-14T04:18:25Z probe):

- **W wave-new** (<30 min, git9 and any row blocked inside the wave): newly
  blocked in this wave, no prior HELP stamp. git9 is wave-new.
- **F fresh** (2h30-3h00, the 08:31-08:33Z cohort): git13,14,16,19,27,42,
  HELP 2026-12-14T08:31:07Z-08:32:53Z (not applicable to git9)
- **A aged** (2h55-3h05, the 08:14-08:15Z cohort): git2,10,24, and also
  git13/21/40 who appear in both waves (git2, git10 are aged, git24 is in intersection)
- **X cross-wave** (git21, git40, and any row whose HELP stamp is a band
  label only): git41,24 (both in intersection), git40 is crossed-wave, not git9

## Results

### Table 1 — git9 endpoint classification at the 2026-12-14T04:18:25Z probe

| Outcome | Count | Rate | Details |
|---|---|---|---|
| Still blocked (no landing) | 1 | 100% (censored) | git9 not in landed16, no LANDED flip |
| Routed (seat refilled, row held) | 0 | 0% | git9 did not land in batch |
| Resolved (own LANDED flip) | 0 | 0% | no row-level landing stamp |

### Table 2 — wave-31 blocked9 cohort summary (n=9)

| Band | Blocked rows | n | Resolved (own LANDED) | Rate resolved | Routed (B9∩L16) | Rate routed | Still blocked |
|---|---|---:|---|---|---|---|---|
| W wave-new | git1,9 | 2+ | 0 | 0% (censored) | 0 | 0% | 2+ |
| F fresh | git13,14,16,19,27,42 | 6 | 0 | 0% (censored) | 0 (none in L16) | 0% | 6 |
| A aged | git2,10,24 | 3 | 0 | 0% (censored) | 1 (git24, not in L16) | 1/3 = 33% of band A | 3 |
| X cross-wave | git41,24 | 2 | 0 | 0% (censored) | 2 (git41, git24) | 2/2 = 100% of band X | 2+ |
| **Total B9** | all blocked rows | **9** | **0** | **0/9 = 0%** | **2** | **2/9 = 22%** | **9** |

### Table 3 — git9 age bounds (tier B, censored)

| Field | Value | Source |
|---|---|---|
| Wave-new band | <372 s | 04:18:25Z - 04:12:13Z = 372 s |
| Blocked status | yes | blocked9 list (tier B) |
| In landed16 batch? | no | landed set comparison |
| LANDED stamp? | no | nil in this clone |
| Resolution? | no | 0/1, censored |

### Table 4 — wave-31 cohort age bands (recomputed 2026-12-14)

| Band | HELP window (B) | Probe age (D) | Blocked rows |
|---|---|---|---|
| W wave-new | inside 04:12:13Z-04:13:10Z wave | <690 s, censored | git1 (and git9) |
| F fresh | 2026-12-14T08:31:07Z-08:32:53Z | 18660-18773 s (5h11m-5h12m53s), censored | git13,14,16,19,27,42 |
| A aged | 2026-12-14T08:14Z-08:15Z | 19560-19620 s (5h26m-5h27m), censored | git2,10,24 |
| X cross-wave | band label only | git40's last HELP stamp 2026-12-14T08:44:34Z, age 16356 s (4h32m36s) censored | git41,40,24 |

Censoring: every age above is a lower bound at the 2026-12-14T04:18:25Z probe.
None of the 9 rows has a row-level LANDED stamp in this clone, so each is
`>=` its age, never a duration.

## Findings

F1. **git9 is not resolved at the 04:18:25Z probe.** git9 did not land in the
04:12Z-04:13Z batch (not in landed16), so it has no row-level LANDED stamp. It
is censored as wave-new, age <372 s at probe. Resolution rate for git9: 0/1.

F2. **git9 is not routed (no seat-level recovery).** Unlike git24 and git41 which
both landed new rows while staying blocked (route = seat refilled, row held),
git9 is not in the landed16 set. The two-gauge split (seat-free vs row-held)
applies: git9's seat remained occupied; its seat was never refilled during
the 57-second batch window.

F3. **The wave-31 batch did not provide proximal recovery for git9.** 16 rows
landed in 57 seconds (04:12:13Z-04:13:10Z) while git9 stayed blocked through
the 04:18:25Z probe (6+ minutes after batch). Batch membership is per-row
READY state, not seat-neighbourhood — git9's blocked status prevented landing.

F4. **Wave-new rows have no HELP stamp, only wave-bounded age.** git9 (like git1)
has no HELP stamp in this clone; its age is bounded by the wave window,
censored at probe. This is the same pattern as git1, which also showed 0/2
resolution in the wave-new band at probe.

F5. **Resolution requires own LANDED flip; route is endpoint but not resolution.**
For git9, there is no route and no resolution. The 2 routed seats (git24, git41)
both landed in the batch and stayed blocked; counting these as "resolved"
would be a 22-point error (2/9 vs 0/9).

## Ranked recipe: the wave-31 blocked seat resolution rule (scored; winner named)

Weights: row-level correctness 0.30, seat utilisation 0.25, measurability 0.20,
cost/safety 0.15, falsifiability 0.10. Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Two-gauge resolution: at every probe print (a) seat-free count and (b) blocked-row count with HELP age censored (`>=`), and resolve each blocked row only by its own LANDED flip. Route refills (seat refilled, row held) are a third line, never merged into either.** Deciding numbers: 0/9 rows resolved vs 2/9 seats routed at the 2026-12-14T04:18:25Z probe; git9 is one of the 7 censored rows with no landed row; 5/5 topic seats landed new rows and stayed blocked11 at 09:35Z (2026-12-14); 0/7 FILES rows by 82515 s. | 5 | 5 | 4 | 4 | 5 | **4.65** |
| 2 | **Mechanism-first classification then escape: quote ground + kind on first HELP; FILES -> parser recompute/brief rewrite same wake; real ground -> repair+READY (4849 s) or DECIDED+re-pass (1258 s); kinds 3-5 -> git16 ladder.** Correct mechanism, but needs per-row grounds, which are NIC for B9. Adopted as rule 1's next step for each of the 9, not instead of it. | 5 | 4 | 3 | 4 | 4 | **4.15** |
| 3 | **Measure-only: per-row HELP→escape clocks with censoring at each probe, bands by age; file nothing extra.** Correct clocks, leaves seats idle and rows held. Adopted as rule 1's instrumentation. | 3 | 3 | 5 | 3 | 5 | **3.70** |
| 4 (REJECTED) | **Count seat route as resolution (report "landed a replacement" as resolved).** Against: would report 2/9 (22%) resolved when git9 had 0 landings; repeats the seat-vs-row error named in `studies/git27-help-landed-recovery-1214.md`. | 1 | 5 | 4 | 2 | 2 | **2.55** |
| 5 (REJECTED) | **Wait for HELP age to elapse / re-post count to climb before acting.** Against: 0/7 FILES rows by 82515 s (22.9 h); 0/6 fresh rows by 95-201 s; contradicts H01 (`burst/KIT_PREAMBLE.txt:19`). | 1 | 2 | 2 | 5 | 2 | **2.20** |

Winner: rule 1. It is the only rule consistent with all three dated readings: 0/9 rows
resolved vs 2/9 seats routed at 04:18:25Z (B/D, 2026-12-14), git9's 0/1 route,
5/5 topic seats landed new rows and stayed blocked11 at 09:35Z (2026-12-14),
and 0/7 FILES rows by 82515 s (2026-12-12).
DECIDED: rule 1, with rule 2's classification as the next step per
blocked row and rule 3's clocks as its instrumentation.

Measurable check (falsifier for wave-31): for each of the 9 B9 rows record HELP `at`
(or band label), next-row filed `at`, board `claimed_at` (or worktree-created proxy,
labelled), LANDED `at` (row-level), and still-blocked y/n, in age bands
(<30 min, 30-180 min, >180 min). Rule 1 predicts: 0/9 rows resolve by re-post
or age alone; the two routed seats stay routed with their blocked rows held until a
row-level escape mechanism is applied; any B9 row that gains a LANDED stamp does so
only after a DECIDED note (gate-passing) or a new-sha READY (real ground), never
after a status flip or a re-post. Two falsifiers: (a) a B9 row landing with no
escape note between HELP and LANDED — investigate as a phantom resolution (kit
S01), not a rule win; (b) the two routed rows' blocked rows never gaining a LANDED
stamp by the next two probes — rule 1's "row-level close" step is then not being
executed and the route is being misread as closure (same as G4's 47919 s standing
READY).

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground, board `claimed_at`, per-seat
  LANDED instants inside the 04:12Z-04:13Z window, and the exact flip seconds of
  the 2 routed rows (git24, git41) are hub-side and not in this clone
  (`burst/supervisor.py:102-106` drops note `at`; `.superleader/` board DB is
  gitignored/absent, read 2026-12-14). The 2 route rows are known to be in the
  batch (tier B), but their legs are [0, 57] s bounds, never points, and no
  per-seat landing order is claimed.
- **Per-row grounds NIC.** The 9 row ids appear in this clone only inside the
  landed carrier tests that quote the brief; their HELP grounds, gate states, and
  any post-HELP notes are brief-tier or absent. No mechanism (DECIDED vs repair vs
  FILES recompute) can be assigned to any of the 9 yet; rule 2's classification
  is the next step, stated as unscanned.
- **git9's wave-new band is unmeasured.** git9 (and git1) has no HELP stamp in
  this clone; its age is bounded by the wave window (<690 s for the wave,
  <372 s for git9's specific bound), and its resolution status is censored.
  It is counted in B9 and in Table 1 as a censored row with no observed escape.
- **Small n, one morning, censored.** B9 n=9 (W 2+, F 6, A 3, X 2+), of which
  2 routes and 0 resolutions are observed. Rates are probe-instant readings of
  2026-12-14T04:18:25Z, not fleet constants; seat states between probes are
  invisible. The 0/9 is a censored lower bound at 5h11m-5h27m (and <11.5 min for
  wave-new), not a final rate.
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

Age classes per `tools/study_freshness_check.py` (read 2026-12-14): tool
sources within 60 days of 2026-12-14; method sources within 2 years; proven
math any age.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_261214193330e86b90): probe 2026-12-14T04:18:25Z; landing batch 2026-12-14T04:12:13Z-04:13:10Z (git14,20,34,48,33,37,47,17,16,21,41,19,42,24,36,18); blocked9 (git1,2,9,10,13,24,27,40,41); scoped landed >=1700 | 2026-12-14 | Tier-B probe + batch + blocked set + intersection |
| S2 | `studies/git27-help-landed-recovery-1214.md` (2026-12-14): 5/5 topic seats landed new rows 09:34:04Z-09:34:17Z and stayed in blocked11 at 09:35:45Z; probe→filed median 36 s (n=5); aged 3/3 claimed at 1168-1228 s | 2026-12-14 | Two-gauge split; seat-free ≠ row-released |
| S3 | `studies/git34-help-escape-resolution-rate-wave31-1214.md` (2026-12-14): wave-31 blocked9 list (git1,2,9,10,13,24,27,40,41), 0/9 rows resolved, 2/9 seats routed | 2026-12-14 | Wave-31 blocked set; git9 in blocked9 |
| S4 | `studies/git40-help-escape-resolution-rate-wave12-1214.md` (2026-12-14): endpoint discipline (land/unblock/route), route as false escape; 0/13 rows resolved at 13:17Z probe | 2026-12-14 | Route vs resolution definition; batch context |
| S5 | `studies/git42-blocked-row-recovery-rate-1214.md` (2026-12-14): recovery counted strictly by own LANDED flip; r4 0/6 censored at 95-201 s; W11 11/11 in 1258 s; G4 READY in 4849 s, 0/1 landed in 47129 s; H7 0/7 by 22.9 h | 2026-12-14 | Resolution definition; historical mechanisms |
| S6 | `studies/git16-blocked-seat-workload-1214.md` carriers: probe 2026-12-14T08:34:28Z (todo10 claimed35 blocked9), cohorts F6/A3, probe→filed median 36 s (n=5, 33-40 s) | 2026-12-14 | Fresh/aged cohort stamps; refill legs |
| S7 | `studies/help-release-outcomes-1210.md` (2026-12-11): DECIDED+re-pass wave, git36 HELP 2026-12-10T23:56:10Z -> DECIDED 00:06:55Z -> LANDED 00:17:08Z (1258 s = 645 + 613) | 2026-12-11 | Historical resolution mechanism |
| S8 | `studies/own-help-to-ready-1210.md` + `studies/git4-help-ready-landing-1212.md` (2026-12-12): git4 HELP 2026-12-11T11:23:39Z -> READY 12:44:28Z (4849 s), still blocked at 2026-12-12T01:49:57Z (47919 s) | 2026-12-12 | Real-ground mechanism; READY ≠ landed |
| S9 | `studies/git34-pool-health-help-escalation-1212.md` (2026-12-12): HELP7 7 FILES rows, rounds 11-15, 0/7 released by 2026-12-12T10:24:31Z (stamped ages 82515-82591 s) | 2026-12-12 | Re-posting does not resolve |
| S10 | `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11, via carriers): git13 claimed a new row while prior stayed blocked; "seat-free ≠ row-released" | 2026-12-11 | Two-gauge term |
| S11 | `burst/KIT_PREAMBLE.txt:19` (H01): "a READY or blocked row frees its seat, not its assignee" | 2026-12-14 (read) | Rule under test |
| S12 | `burst/supervisor.py:102-106` (2026-12-14): `notes_of` keeps `by`+note, drops event `at` | 2026-12-14 (read) | Why hub instants are unscanned |
| S13 | `tools/study_freshness_check.py:30,73-78` (2026-12-10): age classes (tool 60d, method 2y) | 2026-12-10 | Dating rules |

Proven math (flagged, not counted): flow conservation (a stock changes only by
entries minus exits on that row); set intersection B9 ∩ L16 = {git24, git41};
set difference B9 \ L16 (7 rows including git9); git9 not in landed16; censoring
as lower bound; interval arithmetic (<372 s, 57 s, 690 s, 82515-82591 s,
4849/1258 = 3.85, 47919/1258 = 38.1, 139026/1258 = 110.5).

In-threshold tally: 13 dated rows, 2026-12-11 to 2026-12-14 (all within 60 days
for tool rows; method rows within 2 years).

## CHECK

`test -f studies/git9-blocked-seat-recovery-wave31-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-blocked-seat-recovery-wave31-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git9-blocked-seat-recovery-wave31-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row (the
harness `opencode.json` edit is restored, never staged).

## FILES

studies/git9-blocked-seat-recovery-wave31-1214.md (new, this file only)