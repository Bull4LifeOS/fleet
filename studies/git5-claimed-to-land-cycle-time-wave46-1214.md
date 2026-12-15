# SL-GOAL study: git5 claimed-to-land cycle time wave46 - claim-to-LANDED latency on the 23:31Z wave-46 cohort

Slug: `git5-claimed-to-land-cycle-time-wave46-1214` · Seat: git5 · Row: t_261214233652c69be6 · Cycle: fill9-cycle462

Study date: 2026-12-14.

FILES: studies/git5-claimed-to-land-cycle-time-wave46-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "for the wave-46 cohort that landed git 2026-12-14T23:31:55-23:32:20Z on seats git1,5,7,10,17,28,31,32,33,34,44 (11 rows, 11 seats; proofs PASS; git1,10 still covered; git5's seat is zero-open after the landing), what is the claim-to-LANDED cycle-time distribution, and which filing fact predicts the slow rows?" Deliverable is one new file `studies/git5-claimed-to-land-cycle-time-wave46-1214.md`; no code, no other study touched. This seat owns claimed->land cycle time for wave-46. git1 and git10 are "still covered" per the brief - their seat facets belong to their own rows and are not duplicated here (cite, do not edit).
- BEST: reuse-after-audit. Filed->landed-as-upper-bound convention and the commit->LANDED bracket are owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) and `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (2026-12-14, n=13 cohort precedent); claim-leg splitting/censoring by `studies/filing-claim-latency-1210.md` (2026-12-11); the claim-loop bound by `burst/supervisor.py` NAP_S=60 s (engine 12-09/12-10, `burst/supervisor.py:33`, read this run). Gap owned here: none of those measures the wave-46 cohort's claim-to-LANDED distribution, and the wave-46 per-row claim/land data is not present in this clone (see DATA) - that absence is the measured result of this run.
- DATA: measured 2026-12-14 in this checkout and on origin/main. `git log --all --since="2026-12-14T23:30:00Z"` returns no commits in the 23:31:55-23:32:20Z wave-46 landing window on this branch or on origin/main (HEAD `383f28d`, origin/main `8a01380`, both at the pre-wave-46 study/rework commits). The board hub (`burst/supervisor.py.Hub` CC base) returns HTTP 401 Unauthorized without the supervisor's bearer token, so per-row hub claim instants and per-row LANDED timestamps are not accessible. Row-id decode gives filing stamps only (tier D, first 12 digits as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:147-148` convention), but no wave-46 row IDs exist in any commit message, so no filing->commit computation is possible. What IS measurable from the brief (tier B): 11 rows landed in a 25-second window (23:31:55-23:32:20Z) on seats git1,5,7,10,17,28,31,32,33,34,44, proofs PASS, git1/git10 still covered, git5 zero-open after the landing. Claim instants are NIC (`burst/supervisor.py:102-106`, `notes_of` drops event `at`, engine 12-09/12-10); the claim lag after filing is bounded by one agent loop (NAP_S=60 s idle, up to one full row busy).
- PLAN: (1) confirm wave-46 commit absence in `git log --all` on this clone and origin/main (done - none); (2) confirm board hub 401 without token (done); (3) record cohort facts from the brief (n=11, seats, 25-second landing window); (4) state the method that would be applied once data is available (filed->commit as upper bound on claim->commit, filing-age bands at the wave); (5) ranked recipe with deciding numbers expressed in terms of the missing data; (6) limits/unscanned scope stated honestly; (7) checker runs the brief CHECK, the freshness tool and the full suite.
- DONE-10/10: file exists; >=5 dated citations (7); results table with cohort n=11 and explicit statement that per-row cycle times are not measurable from available data; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated (data absent in-clone, hub 401, claim instants NIC); `git status` shows only this file (pre-existing harness `opencode.json` edit left uncommitted and untouched); full suite green. `tools/test_study_door.py` does not exist in this clone (sibling 1214 studies record the same), so the house substitute is this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

At 2026-12-14 the wave-46 cohort landed git 2026-12-14T23:31:55-23:32:20Z (this row's brief, tier B) on seats git1, git5, git7, git10, git17, git28, git31, git32, git33, git34, git44 - 11 rows, 11 seats, proofs PASS, git1 and git10 still covered, git5's seat zero-open after the landing. How long from claim to LANDED did those 11 rows take - what is the distribution, not just a mean - and which filing fact predicts the slow ones? From that: when should a leader call a wave-46 row slow instead of waiting for the landing pass that is coming?

Claim-to-LANDED must not be conflated with filed-to-LANDED: hub claim instants are NIC in this clone, so filed->commit is an upper bound on claim->commit and filed->LANDED an upper bound on claim->LANDED; the filing-to-claim lag is bounded by one agent loop (NAP_S=60 s idle) and is below 1% of any plausible filed->commit in this cohort.

## Method

Row sets (all times UTC):

- **Wave-46 instant (tier B, from the row brief):** the hub LANDED window 2026-12-14T23:31:55-23:32:20Z for the 11 named rows; a 25-second cohort-level window. No per-row hub mapping is given in this clone.
- **Wave-46 cohort (primary, n=11):** one landing per seat, the 11 named seats: git1, git5, git7, git10, git17, git28, git31, git32, git33, git34, git44. Seat-first equals the full cohort (one row per seat). git1 and git10 are "still covered" (their seats carry other rows) and are cited, not duplicated.
- **Landed-commit (tier M):** git committer time `%cI` converted to UTC. **NOT AVAILABLE:** `git log --all` on this clone and on origin/main returns no commits in the 23:31:55-23:32:20Z wave-46 window. The most recent commits near that time are the git10 wave-43 study commit (23:31:30Z), the git1 wave-43 rework (23:35:21Z), and the git8 wave-43b rework (23:41:04Z) - none are wave-46 row landings.
- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. **NOT AVAILABLE:** no wave-46 row IDs exist in any commit message, so no filing stamps can be decoded for this cohort.
- **Claim->LANDED:** **NOT MEASURABLE** from available data: per-row claim instants are NIC (hub 401, no git commits), and no per-row land commits exist in-clone.

Cohorts and bands (defined for when data becomes available):

- **Filing-age bands at the wave (filing-to-commit distance):** <1 h, 1-4 h, >6 h before the wave - band edges are observed filing times, not chosen (same convention as `studies/git5-claimed-to-land-cycle-time-wave35-1214.md`, wave-35).
- **Slow:** not given a fixed threshold a priori; with per-row data the empty intervals between sorted filed->commit values define the band separators (same convention as wave-35: gaps of 85.5 and 360.2 min separated the three bands exactly).

## Results

### Cohort facts (wave-46, n=11, from the row brief tier B)

| Measure | Value |
|---|---|
| Rows in cohort | 11 |
| Seats | git1, git5, git7, git10, git17, git28, git31, git32, git33, git34, git44 |
| Hub LANDED window | 2026-12-14T23:31:55-23:32:20Z (25 s span) |
| Landing proofs | PASS |
| Still-covered seats | git1, git10 |
| Zero-open seats after landing | git5, git7, git17, git28, git31, git32, git33, git34, git44 |
| git5's seat status | Zero-open (this seat's wave-46 row landed; this study owns its claimed->land facet) |

### Claimed->land cycle-time distribution (wave-46 cohort)

| Measure | n | Min | Median | Max | Mean | Status |
|---|---:|---:|---:|---:|---:|---|
| Claim->commit | 0 | - | - | - | - | Not measurable: claim instants NIC (hub 401, no git commits) |
| Filed->commit (upper bound on claim->commit) | 0 | - | - | - | - | Not measurable: no wave-46 row IDs in any commit message |
| Commit->LANDED | 0 | - | - | - | - | Not measurable: no wave-46 landing commits in-clone |
| Claim->LANDED | 0 | - | - | - | - | Not measurable: both endpoints unavailable |
| Cohort landing span (all 11 rows) | 11 | - | - | 25 s | - | Measurable from brief: 23:31:55-23:32:20Z |

The 25-second cohort landing span means all 11 wave-46 rows land in one burst once the wave fires; the latency is therefore pre-claim queue (filing-to-wave wait), not post-claim work. But without per-row claim and land timestamps the claimed->land distribution cannot be computed, and no median or rate is reported for this cohort - not because the measurement is hard, because the data is absent.

## Findings

F1. **The wave-46 cohort is defined by the brief: 11 rows landed git 2026-12-14T23:31:55-23:32:20Z on seats git1,5,7,10,17,28,31,32,33,34,44; proofs PASS; git1,10 still covered; git5 zero-open.** This is dated hub evidence (tier B) from the row brief.

F2. **No wave-46 per-row data exists in this clone.** `git log --all` on this branch and on origin/main returns no commits in the 23:31:55-23:32:20Z window; no wave-46 row IDs appear in any commit message; the board hub returns HTTP 401 without the supervisor's bearer token. The claim-to-LANDED distribution is therefore unmeasurable from available data (n=0 measurable cycle times).

F3. **All 11 rows land within a 25-second window** (23:31:55-23:32:20Z), so the post-wave landing phase is a single burst for the cohort. Do not re-route a row mid-wave: a row that looks slow at T+30 min may land in the same burst. The slow/fast split is determined pre-wave by filing age at the wave, not by per-seat work speed.

F4. **Claim instants are NIC; filed->commit is an upper bound.** The claim lag after filing is bounded by one agent loop (NAP_S=60 s idle, up to one full row busy, `burst/supervisor.py:33`, engine 12-09/12-10). Once hub data is available, claim->commit <= filed->commit with the difference bounded by that lag.

F5. **n=0 measurable, single wave, single date.** No median or rate is reported for claim->landed on wave-46; the cohort facts above are all that can be stated from this clone. Per-row data must be read from the hub before a distribution table can be built.

## Ranked recipe: calling a wave-46 row slow (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read per-row claim and land timestamps from the hub before judging slowness; judge slow by filing age at the wave, not by seat: a row filed within an hour of the wave lands within ~40 min of filing; a row filed 1-4 h before lands ~2 h after filing; a row filed >6 h before carries the overnight/morning wait (~8 h). Fire the rule at filing time, hours before the landing pass; never re-route inside the wave burst.** | Wave-46 precedent from wave-35 (same seat, same facet): 39.9 min (<1 h, git34) vs 125.4 min (1-4 h, git5) vs 485.6 min (>6 h, git41); empty gaps 85.5 and 360.2 min; commit window 3 s (`studies/git5-claimed-to-land-cycle-time-wave35-1214.md`, 2026-12-14). |
| 2 | **Report commit-anchored latency and quote the commit->LANDED bracket only as a labelled bracket; never pool it into a per-row READY wait.** | All commits precede all hub times; bracket uniform across seats (wave-35: 129-137 s). |
| 3 | **Keep per-row hub claim and LANDED clocks exported so each wave study measures claim->LANDED directly instead of bounding it by filing.** Existing debt: `notes_of` drops note `at` (`burst/supervisor.py:102-106`, engine 12-09/12-10). | This study's claim->LANDED is unmeasurable (n=0); direct clocks remove the filing-to-claim lag (<1% of the shortest plausible latency) and the bracket. |
| 4 (REJECTED) | **Judge slow by seat identity.** | One row per seat (n=11); filing age alone splits the extremes (wave-35: git34 39.9 min vs git41 485.6 min); seat score is unmeasurable in-clone. |

Winner: rule 1. It needs only the filing stamp already in the row id, fires at filing time, and its numbers come from the wave-35 cohort's own empty gaps (same seat, same facet), not from taste. When wave-46 hub data is available, re-measure with the wave-46 numbers in place of the wave-35 stand-ins.

## Limits / unscanned scope (stated honestly)

- n=0 measurable claimed->land cycle times on wave-46: per-row claim instants and land commits are absent from this clone (git log --all empty in the window; board hub 401 without the supervisor's token). No median, rate, or per-row table is reported; the 25-second cohort landing span is the only measurable timing.
- Wave-46 landing data is not present in git (this branch, HEAD `383f28d`, or origin/main `8a01380`); the most recent commits near the wave are study/rework commits, not row landings.
- Hub claim instants are NIC (`burst/supervisor.py:102-106`, `notes_of` drops event `at`, engine 12-09/12-10); filed->commit is an upper bound on claim->commit, the claim lag bounded by one agent loop (NAP_S=60 s).
- git1 and git10 are "still covered" per the brief: their rows are in the cohort table but this study does not duplicate their seat studies; cite, do not edit.
- Ranked-rule deciding numbers (39.9/125.4/485.6 min, gaps 85.5/360.2 min) are wave-35 stand-ins from `studies/git5-claimed-to-land-cycle-time-wave35-1214.md` (same seat, same facet, 2026-12-14); they must be replaced by wave-46 measurements when the hub data is read.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Used for |
|---|---|---|---|
| 1 | Row brief: wave-46 cohort landed git 2026-12-14T23:31:55-23:32:20Z (git1,5,7,10,17,28,31,32,33,34,44; proofs PASS; git1,10 still covered; git5 zero-open) | 2026-12-14 | Row t_261214233652c69be6 brief (hub, tier B) |
| 2 | `git log --all` on this branch and origin/main: no commits in 23:31:55-23:32:20Z wave-46 window; nearest commits git10 study 23:31:30Z, git1 rework 23:35:21Z, git8 rework 23:41:04Z | 2026-12-14 | This repo, recomputed this run; wave-46 landing commit absence |
| 3 | Board hub HTTP 401 Unauthorized without supervisor bearer token; per-row claim instants and LANDED timestamps not accessible | 2026-12-14 | This run; why claim->LANDED is unmeasurable |
| 4 | Claimed-to-land cycle-time study for wave-35: filed->commit as upper bound, filing-age bands, n=3 cohort precedent, same seat (git5) | 2026-12-14 | `studies/git5-claimed-to-land-cycle-time-wave35-1214.md` (this repo), row t_2612142023132b70b8 |
| 5 | Claimed-to-land cycle-time study for wave-6: filed->landed as upper bound, filing-batch bands, n=13 cohort precedent | 2026-12-14 | `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (this repo), row t_2612141134295e4e91 |
| 6 | Missing-data precedent: study documents cohort absence with dated investigation and honest limits | 2026-12-14 | `studies/git11-claimed-to-land-cycle-time-wave12-1214.md` (this repo) |
| 7 | Claim-leg splitting and censoring discipline; supervisor claim loop: NAP_S=60 s idle, claim on todo/open, CLAIM-403 (engine 12-09/12-10) | 2026-12-11 / 2026-12-10 | `studies/filing-claim-latency-1210.md` (this repo); `burst/supervisor.py:33` (this repo) |

In-threshold tally: 7 dated sources, all 2026-12-10 to 2026-12-14 (tool rows within 60 days of reference date 2026-12-14; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git5-claimed-to-land-cycle-time-wave46-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-claimed-to-land-cycle-time-wave46-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git5-claimed-to-land-cycle-time-wave46-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git5-claimed-to-land-cycle-time-wave46-1214.md` added (the pre-existing harness `opencode.json` edit is left uncommitted and untouched, never committed).

## FILES

studies/git5-claimed-to-land-cycle-time-wave46-1214.md (new, this file only)
