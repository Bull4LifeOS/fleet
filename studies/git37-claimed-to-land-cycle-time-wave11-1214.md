# SL-GOAL study: git37 claimed-to-land cycle time wave11 - the 12:58Z pass, 3 rows on 3 seats, and the no-land zone at its fifth reading

Slug: `git37-claimed-to-land-cycle-time-wave11-1214` · Seat: git37 · Row: t_2612141311176c78d6 · Cycle: fill3 cycle402

Study date: 2026-12-14.

FILES: studies/git37-claimed-to-land-cycle-time-wave11-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering, for the wave-11 cohort the brief records as landing 2026-12-14T13:00:01 on seats git37, git47, git49 (3 study rows, proofs PASS): what is the claim-to-LANDED cycle-time distribution - not one mean - and does the no-land zone's stable width at a climbing position still hold at its fifth measured reading, with which cut a leader should read this pass by. Deliverable is one new file `studies/git37-claimed-to-land-cycle-time-wave11-1214.md`; no code, no other study touched. This seat owns claimed->land cycle time; git26 owns READY->LAND speed, git30/git50 own FIX legs, git23/git49 own verdict timing, git28 owns squash share, git22 owns claim-age distribution, git21/git13 own blocked recovery, git24 owns HELP escape, git25 owns pulse releases, git2 owns refill-claim latency, git1 owns double-landing rework, git29 owns seat pace, git46 owns single-pass batches, git11/git18 own the wave-12 facet - none of those are duplicated here.
- BEST: reuse-after-audit. The claim-at-NIC debt and the filed/filed-bound/note three-clock split are owned by `studies/git4-claim-to-landed-wave-1214.md:25-28` (2026-12-14); filing-claim censoring by `studies/filing-claim-latency-1210.md` (2026-12-11); the per-pass zone reading and the bound-quoting discipline by `studies/git22-claimed-to-land-cycle-time-wave9-1214.md` (2026-12-14, n=27 pooled). Gap owned here: wave-11 is unmeasured, and the zone's width/position and every carried cut are untested at a pass whose fast edge has now passed 60 min and 75 min.
- DATA: measured 2026-12-14 in this checkout. Landing times are git committer times converted to UTC (tier M, `%cI`, offsets here are -05:00); filing times are row-id decoded (tier D, first 12 digits YYMMDDHHMMSS UTC); the LANDED instant is the brief's (tier B, one value 2026-12-14T13:00:01 for all three rows). Claim instants are not in this clone (`burst/supervisor.py:102-106` drops event `at`), so filed->landed is reported as an upper bound on claim->landed. The 3 rows are a brief-to-git reconstruction, not a hub join.
- PLAN: (1) join the brief's 3 rows to their git commits in the 12:58Z pass; (2) decode filing stamps; (3) compute filed->commit, commit->note, filed->landed per row; (4) measure the cohort's empty interval and compare it with the four measured readings; (5) test each carried cut (60 min, 75 min, 201 min) against this cohort; (6) ranked recipe with deciding numbers; (7) limits stated; (8) checker runs the brief CHECK, the freshness check and the full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with per-band n + medians/rates; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; `git status` shows only this file committed; full suite green before any claim.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; sibling 1214 studies record that path does not exist in this clone, so the house substitute is this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

At 2026-12-14 the wave-11 cohort landed 3 study rows on 3 seats (git37, git47, git49) in one commit pass at 2026-12-14T12:58:03-12:58:09Z with the hub LANDED instant at 2026-12-14T13:00:01. How long from claim to LANDED did those rows take - what is the distribution, not one number - and, since wave-9 left the no-land zone at a stable width with a climbing position, does wave-11 confirm both? And which cut should a leader read this pass by, when the fast edge has now passed every constant cut on record (60 min from wave-6, 75 min from wave-9, 201 min from wave-8)?

## Method

Row sets (all times UTC, recomputed this run with stdlib `datetime` from `git log --all`):

- **Wave-11 cohort (tier B, n=3):** the brief of this row (t_2612141311176c78d6) fixes the wave-11 landings at 2026-12-14T13:00:01 on git37, git47, git49 (proofs PASS), the probe at claimed29/todo21/blocked12, zero-open on git37/git47/git49 (limit100-verified) and scoped landed >=1734 with "3 borderline landings at 13:00Z". One study row per seat, so seat-first equals the full cohort.
- **Landed-commit (tier M):** git committer times `%cI` to UTC (committer offsets in this clone are -05:00; an unconverted reading is 5 h wrong, the two-clock trap named in `studies/git5-claimed-to-land-cycle-time-wave6-1214.md:31`, 2026-12-14). The three wave-11 commits: 2126033 12:58:03Z (git37, t_26121410074649aa7c), 15ece25 12:58:05Z (git49, t_261214113447eaf66a), c617c3a 12:58:09Z (git47, t_261214095817326b21). Independent cross-check: `studies/git29-seat-wave18-pace-1214.md:133` (2026-12-14) maps the same batch, "B05 12:58:03-12:58:09, 4, 6 s, git37,49,7,47, 126.79 (35.22-179.87), 2126033..c617c3a".
- **Boundary row (same pass, outside the cohort):** 7580c86 12:58:07Z (git7, t_2612141222541f4719, an SL-PLAN row, not a study). It is in the same 6 s pass but is not one of the brief's 3 study rows, so it is excluded from the cohort and reported as a boundary in Results.
- **Filed (tier D):** row-id decode, first 12 digits YYMMDDHHMMSS UTC. Filing stamps for the 3 rows: 09:58:17Z (git47), 10:07:46Z (git37), 11:34:47Z (git49); boundary git7 filed 12:22:54Z.
- **LANDED note (tier B, one instant per wave):** 2026-12-14T13:00:01, quoted for all three rows. The brief prints the stamp "2026-12-14T13:00:01-09Z"; it is read as 13:00:01 on the same clock as the other wave studies' hub stamps (see Limits, L6).
- **Claim instants:** not in this clone (`burst/supervisor.py:102-106` drops event `at`, 2026-12-10). filed <= claimed <= landed, so filed->landed is an upper bound on claim->landed; the filing-to-claim lag is bounded by one agent loop (NAP_S=60 s idle, up to one full row busy) and is small next to the 96.6-min spread here.

Bands:

- **Board age at the pass (primary):** filed -> landed-commit per row: 179.87 min (git47), 170.28 min (git37), 83.30 min (git49).
- **Empty interval:** the cohort's gap between its middle two ages, 83.30-170.28 min = 86.98 min wide, holding 0 of 3 rows.
- **Comparator readings (from the owner studies, not re-measured here):** wave-6 n=13 empty 25.2-111.0 min (85.8 wide), wave-7 n=15 empty 24.18-95.60 (71.42), wave-8 n=8 empty 87.0 wide, wave-9 n=6 empty 86.9 wide.

## Results

### Distribution (wave-11 cohort, n=3; filed->landed is the upper bound on claim->landed)

| Measure | n | Min | Median | Max | Mean |
|---|---:|---:|---:|---:|---:|
| Filed->commit (min) | 3 | 83.30 | 170.28 | 179.87 | 144.48 |
| Filed->landed (min) | 3 | 85.23 | 172.25 | 181.73 | 146.40 |
| Commit->LANDED note (s) | 3 | 112 | 116 | 118 | 115.33 |

p25/p75 are not reported at n=3: with three points they collapse onto min/median/max and would read as precision that is not there. Every point above 83.30 min is a bound on claim->landed, not claim->landed itself (see Limits, L2).

### Per-row table (wave-11 cohort, n=3)

| Seat | Row id | Filed (D) | Landed commit (M) | Filed->commit (min) | Commit->note (s) | Filed->landed (min) | Land order in pass |
|---|---|---|---|---:|---:|---:|---:|
| git47 | t_261214095817326b21 | 09:58:17Z | c617c3a 12:58:09Z | 179.87 | 112 | 181.73 | 4th |
| git37 | t_26121410074649aa7c | 10:07:46Z | 2126033 12:58:03Z | 170.28 | 118 | 172.25 | 1st |
| git49 | t_261214113447eaf66a | 11:34:47Z | 15ece25 12:58:05Z | 83.30 | 116 | 85.23 | 2nd |
| git7 (boundary) | t_2612141222541f4719 | 12:22:54Z | 7580c86 12:58:07Z | 35.22 | 114 | 37.12 | 3rd |

### The pass and its rates

| Measure | Value (UTC, 2026-12-14) |
|---|---|
| Pass window (4 commits, 4 seats) | 12:58:03-12:58:09Z, 6.0 s |
| Cohort filing spread (n=3) | 09:58:17-11:34:47Z = 96.5 min |
| Cohort board-age spread (n=3) | 83.30-179.87 min = 96.6 min |
| Pass board-age spread (n=4) | 35.22-179.87 min = 144.7 min |
| Landed in the same pass | 3/3 rows = 100% |
| Slow by the 60-min constant cut | 2/3 = 66.7% |
| Inside the empty interval 83.30-170.28 min | 0/3 = 0% |

### The no-land zone at its fifth reading (five cohorts)

| Wave | Cohort n | Pass span | Fast edge (min) | Slow floor (min) | Empty width (min) | Cohort max (min) |
|---|---:|---:|---:|---:|---:|---:|
| wave-6 (`studies/git5-...wave6-1214.md`) | 13 | 29.8 min, 3 clusters | 25.2 | 111.0 | 85.8 | 169.1 |
| wave-7 (`studies/git12-...wave7-1214.md`) | 15 | 47 s | 24.18 | 95.60 | 71.42 | 214.53 |
| wave-8 (`studies/git11-...wave8-1214.md`) | 8 | 26.0 s | 39.0 | 126.0 | 87.0 | 200.4 |
| wave-9 (`studies/git22-...wave9-1214.md`) | 6 | 18.0 s | 53.7 | 140.6 | 86.9 | 188.7 |
| **wave-11 (this study)** | **3** | **6.0 s** | **83.30** | **170.28** | **86.98** | **179.87** |

Width: 71.42-87.0 min over five readings, median 86.90, mean 83.62; wave-11's 86.98 is inside the range and within 0.02 min of wave-8's 87.0. Position: fast edge 25.2 -> 24.18 -> 39.0 -> 53.7 -> 83.30; slow floor 111.0 -> 95.60 -> 126.0 -> 140.6 -> 170.28. The wave-9 -> wave-11 steps (two wave steps, wave-10 by position at 12:43Z) are +29.60 min on the fast edge and +29.68 min on the slow floor, i.e. +14.8 min per wave step on both - inside the +13.7-15.0 min per-step band measured at wave-9, so the climb rate is unchanged. Note: with n=3 the width is one observed gap, not a pooled zone (see Limits, L1).

### Every carried cut, tested on this cohort

| Cut | Value | Owner | Wave-11 outcome |
|---|---:|---|---|
| Constant slow cut | 60 min | wave-6 (`studies/git5-...wave6-1214.md`) | False slow on git49 (83.30 min): 1/3 misclassified |
| Per-pass mid-zone cut | 75 min | wave-9, n=27 pooled (`studies/git22-...wave9-1214.md`) | False slow on git49 (83.30 min): 1/3 misclassified |
| This pass's own mid-zone cut | 126.79 min | (83.30 + 170.28) / 2, this study | Separates 3/3 |
| Re-route threshold | 201 min | wave-8, n=21 (`studies/git11-...wave8-1214.md`) | No re-route fired (max 179.87), but already contradicted once by wave-7's 214.53 min |

The pass median age from the independent batch map (`studies/git29-seat-wave18-pace-1214.md:133`, 2026-12-14) is 126.79 min over the 4 commits; this study's cohort median is 170.28 min because that SL-PLAN boundary row (35.22 min) is not a study row. The two numbers are both correct on their own row sets and are the same arithmetic seen from two sides: with four ages in the pass, the median is the average of the 2nd and 3rd, which are exactly the empty interval's endpoints.

## Findings

F1. **Wave-11 is the shortest pass on record and it absorbed the widest same-pass age spread per row.** 4 commits in 6.0 s (12:58:03-12:58:09Z) held a 144.7-min board-age spread (35.22-179.87 min); the 3 study rows alone held 96.6 min (83.30-179.87). Prior pass spans: wave-6 29.8 min across 3 clusters, wave-7 47 s, wave-8 26.0 s, wave-9 18.0 s. The pass takes whatever is READY; age does not choose the pass, which is wave-8's rejected rule carried again here.

F2. **The no-land zone keeps its width at its fifth reading and its position kept climbing at the same rate.** Width 85.8 / 71.42 / 87.0 / 86.9 / 86.98 min (median 86.90); the wave-11 measurement sits inside that range and within 0.02 min of wave-8. Fast edge and slow floor each moved +14.8 min per wave step over wave-9 -> wave-11, inside the +13.7-15.0 band set at wave-9. A row inside 83.30-170.28 min is therefore not stuck at wave-11; 0 of 3 cohort rows sit in the interval.

F3. **Inside a single 6 s pass the cycle time is the filing age by construction.** Pass span 6.0 s against a 96.6-min cohort age range means filed->commit differs from board age by at most 6 s, and board age differs from the filed stamp by the same. Wave-11 therefore cannot separate "filing batch" from "board age at the pass" as predictors - that separation was made at wave-9 (`studies/git22-claimed-to-land-cycle-time-wave9-1214.md` F6, 2026-12-14): use the filing stamp to order one pass, use board age to call a row slow. Land order is not age order either: the oldest row (git47, 179.87 min) landed last and the newest (git49, 83.30 min) second, rho = +0.200 on n=4 commits, which at this n is noise and consistent with wave-7's +0.101 (n=15).

F4. **The note lag is corroborated but per-row lags are not separable.** commit->LANDED is 112/116/118 s (median 116) - inside the 115-226 s anchor of `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) and 3 s below its low edge. All three rows share one hub instant (13:00:01), so the 6 s spread in the measured lag is exactly the pass span and cannot be attributed to rows; per-row note lags inside wave-11 are unscanned.

F5. **Every constant cut is now broken; only the per-pass re-read survives.** The 60-min cut has been broken since wave-9 (fast edge 53.7); wave-9's own 75-min mid-zone cut would have called wave-11's fresh 83.30-min row slow; the 201-min re-route threshold already failed once on wave-7's git17 (214.53 min, landed). At wave-11 the per-pass cut is 126.79 min and the observed max is 179.87 min, so the correct action on the two carried rows was to wait, not re-route: both landed 170.28 and 179.87 min after filing, inside the pass.

F6. **Wave-11 is a 3-row brief-to-git reconstruction, not a hub join.** The cohort identity comes from the brief (tier B) joined to three commits (tier M); the hub calls these landings "borderline" in the scoped count (>=1734) and quotes one instant per wave. No board database exists in this clone, so a row claimed in the wave that never landed in the window would be invisible.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read the cut off the pass's own empty interval, never off a constant: at wave-11 the interval is 83.30-170.28 min (86.98 wide) and its mid-zone point is 126.79 min. A row inside the interval is not stuck - expect it in the next pass about 15 min away - and re-route only past that pass's own observed max (179.87 min here).** | Zone width median 86.90 min over five readings (71.42-87.0), wave-11 measured 86.98; edges climb +14.8 min per wave step on both sides. The 60-min cut and wave-9's 75-min cut each misclassify 1/3 of this cohort (git49, 83.30 min). Re-routing at 75 or 126.79 min would have split a cohort whose slowest row landed at 179.87 min. |
| 2 | **Count passes, not minutes, for the re-route trigger: a row that misses one pass lands in the next (cadence 15.0 min, 12:43Z -> 12:58Z -> 13:13Z), so one missed pass is not staleness.** | Pass cadence 15.0 min across wave-10/11/12 (2 observed intervals); wave-11's max 179.87 min is 14.9 min below wave-7's record 214.53 min, so waiting one more pass never cost a row on record. |
| 3 | **Keep per-row claim and LANDED-note clocks in the hub export so the next wave study joins claim->LANDED directly and receives one instant per row instead of one per wave.** (Debt: `notes_of` drops event `at`, `burst/supervisor.py:102-106`; no first-claim reducer - `studies/git4-claim-to-landed-wave-1214.md:185`, `studies/git13-claim-latency-scoreband-1214.md:38,86`, 2026-12-14.) | This study's claim->landed is an upper bound (filed->landed 85.23-181.73 min); direct clocks remove the filing-to-claim lag (bounded by one agent loop) and the 6 s of unattributable note spread. |
| 4 (REJECTED) | **Carry the 60-min slow cut, or wave-9's 75-min mid-zone cut, into wave-11.** | The fast edge has moved 25.2 -> 83.30 min over five waves (+14.8 min/step); the 60-min cut is broken since wave-9 and the 75-min cut is broken at wave-11 (false slow on git49, 83.30 min, 1/3 of the cohort). |
| 5 (REJECTED) | **Predict cycle time from pass position or seat.** | Land order is not age order (oldest row landed last, rho = +0.200 on n=4, noise at this n); wave-7 measured rho = +0.101 (n=15) and the 04:13Z study 0.147 (n=50). Seat adds nothing: wave-11's three seats show 83.30/170.28/179.87 min, and seat score is unmeasurable in-clone (same debt as `studies/git4-claim-to-landed-wave-1214.md:169-173`, 2026-12-14). |

Winner: rule 1. It is the only rule that was right on all five readings including this one, it needs nothing beyond the filing stamp already in the row id plus that pass's own commits, and its action (wait through 179.87 min from filing, i.e. one pass) is checkable 15 min later. Rule 2 is sequenced under it as the staleness companion. Rules 4-5 are rejected on this cohort's own numbers, not on taste.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next claimed wave, rows inside that pass's own empty interval land in the next pass (about 15 min later, not stalled), no re-route fires inside a pass's own empty interval, and the interval's width still lands in the observed 71.42-87.0 min band.

## Limits / unscanned scope (stated honestly)

- L1. **n=3 is the smallest cohort on record** (wave-6 13, wave-7 15, wave-8 8, wave-9 6). The zone "width" here is one observed gap between two rows, not a pooled zone, and the cohort median 170.28 min is a value inside the slow band, not a cohort centre. The 86.98-min width and the +14.8 min per-step climb are single-cohort readings corroborated only by the four prior studies' bands; wave-10's cohort (pass 12:43Z, `studies/git29-seat-wave18-pace-1214.md:150`, 2026-12-14, by position) is unscanned because no brief or row ids for it exist in this clone.
- L2. **Claim instants are NIC in this clone** (`burst/supervisor.py:102-106` drops event `at`); filed->landed is an upper bound on claim->landed. The filing-to-claim lag is bounded by one agent loop (NAP_S=60 s idle, up to one full row busy) and is small next to the 96.6-min spread, so the banding and the rule are unaffected, but point values are upper bounds.
- L3. **Landing times are git commits, not LANDED notes**, and the three rows share one hub instant (2026-12-14T13:00:01). Per-row note lags carry 6 s of unattributable spread (exactly the pass span) and sit 3 s below the git4 anchor's low edge; per-row note lags inside wave-11 are unscanned.
- L4. **The git7 SL-PLAN row (35.22 min) is a boundary, not a cohort member.** It is in the same 6 s pass but is not one of the brief's 3 study rows; including it would make the pass median 126.79 min (the batch map's number) instead of the cohort's 170.28 min. Both are stated so the two studies do not read as a contradiction.
- L5. **Scope not scanned:** per-row READY/FIX clocks, hub claim stamps, seat scores, and any second claim per seat inside the window. Blocked-12 rows (git1,2,10,13,14,16,19,21,24,27,40,42) are cited as context only and not edited.
- L6. **The brief prints the landing instant as "2026-12-14T13:00:01-09Z".** It is read as 13:00:01 on the same clock as the other wave studies' hub stamps: read literally as a -09:00 offset it would put the LANDED note 9 h after the wave-11 commits at 12:58Z, and every prior wave measures the note lag in 112-226 s. The suffix is a stamp artifact, but if it is in fact an offset, all note lags in this study shift by 9 h and the edges' climb reading (F2) is unaffected because it uses filed->commit, not notes.
- L7. **Single date (2026-12-14), single wave line.** Interval edges, the +14.8 min per-step climb and the 126.79-min mid-zone point are this wave's readings and must be re-read per pass, never carried as constants.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_2612141311176c78d6 (wave-11: 3 study rows land 2026-12-14T13:00:01 on git37, git47, git49, proofs PASS; probe claimed29/todo21/blocked12; zero-open git37/git47/git49, limit100-verified; scoped landed >=1734 with 3 borderline landings at 13:00Z) — 2026-12-14 — this row's brief (tier B), quoted in Method and Limits.
- tool: `git log --all` committer times (`%cI` to UTC) and commit subjects in this checkout (wave-11 pass 2126033 12:58:03Z git37, 15ece25 12:58:05Z git49, 7580c86 12:58:07Z git7, c617c3a 12:58:09Z git47; wave-10 pass 12:43:04-12:43:07Z by position; wave-12 pass 13:13:16-13:13:33Z) — 2026-12-14 — this repo, recomputed this run with stdlib datetime.
- tool: row-id filing decode (first 12 digits YYMMDDHHMMSS UTC) for the 4 pass rows: 09:58:17Z, 10:07:46Z, 11:34:47Z, 12:22:54Z — 2026-12-14 — this repo, recomputed this run.
- method: claim-to-landed cycle-time study for wave-6 (n=13, empty interval 25.2-111.0 min = 85.8 min wide, the 60-min constant cut, filed->landed as an upper bound, committer-offset trap) — 2026-12-14 — `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (this repo), row t_2612141134295e4e91.
- method: claim-to-landed cycle-time study for wave-7 (n=15, 47 s pass, empty interval 71.42 min, carried max 214.53 min on git17, filing-cohort split 0/8 vs 7/7, land-order rho +0.101) — 2026-12-14 — `studies/git12-claimed-to-land-cycle-time-wave7-1214.md` (this repo), row t_2612141213408b3191.
- method: claim-to-landed cycle-time study for wave-8 (n=8, 26.0 s pass absorbing a 179.8-min spread, zone width 87.0 min, the 201-min re-route threshold on n=21, fast edge 39.0 / slow floor 126.0) — 2026-12-14 — `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (this repo), row t_261214122039922eb7.
- method: claim-to-landed cycle-time study for wave-9 (n=6, 18.0 s pass, zone width 86.9 min, edges climbing +13.7-15.0 min per wave step, the per-pass 75-min mid-zone cut on the n=27 pooled zone, board-age vs filing-stamp separation) — 2026-12-14 — `studies/git22-claimed-to-land-cycle-time-wave9-1214.md` (this repo), row t_261214124235a79d47.
- method: claim-to-landed study for the 04:13Z wave (commit-to-note 115-226 s anchor, three-clock trap, seat score unmeasurable) — 2026-12-14 — `studies/git4-claim-to-landed-wave-1214.md` (this repo), row t_2612140703374fdb50.
- method: seat-wave18 pace study (batch map: B05 12:58:03-12:58:09Z, 4 commits, 6 s, seats git37/49/7/47, median age 126.79 min, range 35.22-179.87 min, shas 2126033..c617c3a) — 2026-12-14 — `studies/git29-seat-wave18-pace-1214.md` (this repo), row t_261214145109d1f6ae.
- method: claim-to-landed cycle-time study for wave-12, NO DATA precedent (a wave whose commits are absent from the clone is reported as unscanned, not fabricated) — 2026-12-14 — `studies/git11-claimed-to-land-cycle-time-wave12-1214.md` (this repo), row t_261214122039922eb7.
- method: supervisor claim loop (`notes_of` drops event `at`, NAP_S=60 s, claim on todo/open) — 2026-12-10 — `burst/supervisor.py` (this repo), engine 12-10.
- method: filing-claim latency study (filing/claim/land three-clock split, censoring discipline) — 2026-12-11 — `studies/filing-claim-latency-1210.md` (this repo).

In-threshold tally: 12 dated sources, all 2026-12-10 to 2026-12-14 (tool rows inside 60 days; method rows inside 2 years).

## CHECK

Brief CHECK: `test -f studies/git37-claimed-to-land-cycle-time-wave11-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-claimed-to-land-cycle-time-wave11-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git37-claimed-to-land-cycle-time-wave11-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git37-claimed-to-land-cycle-time-wave11-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never committed).

## FILES

studies/git37-claimed-to-land-cycle-time-wave11-1214.md (new, this file only)

## READY

READY: branch `burst/t_2612141311176c78d6` — this row adds only `studies/git37-claimed-to-land-cycle-time-wave11-1214.md` (one new study file); no engine, bot or test code changed; full suite green at this commit.

---

*Study conducted 2026-12-14, reference date 2026-12-14.*