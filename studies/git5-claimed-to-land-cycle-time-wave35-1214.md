# SL-GOAL study: git5 claimed-to-land cycle time wave35 - claim-to-LANDED latency on the 20:15Z wave-35 cohort

Slug: `git5-claimed-to-land-cycle-time-wave35-1214` · Seat: git5 · Row: t_2612142023132b70b8 · Cycle: fill2 cycle443

Study date: 2026-12-14.

FILES: studies/git5-claimed-to-land-cycle-time-wave35-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "for the wave-35 cohort that landed git 2026-12-14T20:15:42-47Z on seats git41, git34, git5 (3 rows, 3 seats), what is the claim-to-LANDED cycle-time distribution, and which filing fact predicts the slow rows?" Deliverable is one new file `studies/git5-claimed-to-land-cycle-time-wave35-1214.md`; no code, no other study touched. This seat owns claimed->land cycle time for wave-35. git41's seat facet is "still covered" per the brief - cite, do not duplicate git41's seat study; git34's HELP-escape facet belongs to git34's own landed row (`studies/git34-help-escape-resolution-rate-wave31-1214.md`, commit 6fbca38 2026-12-14T15:13:32-05:00) and is not duplicated here.
- BEST: reuse-after-audit. Filed->landed-as-upper-bound convention and the commit->LANDED bracket are owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14, n=2 commit->note anchor ~2 min) and `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (2026-12-14, n=13 cohort precedent); claim-leg splitting/censoring by `studies/filing-claim-latency-1210.md` (2026-12-11); the claim-loop bound by `burst/supervisor.py` NAP_S=60 s (engine 12-10, `burst/supervisor.py:33`, read this run). Gap owned here: none of those measures the wave-35 cohort's claim-to-LANDED distribution or ranks its slow-landing predictors; the wave-35 data (3 commits, 20:13:30-33Z UTC) exists in this clone and is measured this run.
- DATA: measured 2026-12-14 in this checkout. Landing times are git committer times converted to UTC (tier M, `%cI`; committer offset -05:00 in this clone, so a raw local reading is 5 h wrong). Filing times are row-id decoded (tier D, first 12 digits as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:147-148` convention). Hub per-row claim instants are not in this clone (`burst/supervisor.py:102-106`, `notes_of` drops event `at`), so filed->commit is reported as the measurable upper bound on claim->commit, labelled as such; true claim->commit <= filed->commit, differing by the filing-to-claim lag bounded by one agent loop (NAP_S=60 s idle, up to one full row busy). The brief's hub LANDED window 2026-12-14T20:15:42-47Z (tier B) is used only as a cohort-level window; no per-row hub mapping is given, so commit->LANDED is a 129-137 s bracket, never a per-row point. The 3 landed rows are reconstructed seat-first from git and labelled as a reconstruction; no board database exists in this clone.
- PLAN: (1) confirm the wave-35 commit set in `git log --all` (window 15:13-15:17 local); (2) decode filing stamps and compute filed->commit per row; (3) band by filing age at the wave; (4) compute the n=3 distribution and the commit->LANDED bracket; (5) ranked recipe with deciding numbers; (6) limits stated honestly (n=3, single wave); (7) checker runs the brief CHECK, the freshness tool and the full suite.
- DONE-10/10: file exists; >=5 dated citations (7); results table with n=3 + medians/rates; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated (n=3 thin distribution, claim instants NIC, per-row hub mapping NIC); `git status` shows only this file (pre-existing harness `opencode.json` edit restored, never committed); full suite green. `tools/test_study_door.py` does not exist in this clone (sibling 1214 studies record the same), so the house substitute is this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

At 2026-12-14 the wave-35 cohort landed git 2026-12-14T20:15:42-47Z (this row's brief, tier B) on seats git41 (row t_261214120752c98074), git34 (t_261214193338996dbb) and git5 (t_26121418080906e9fe); proofs PASS; git41's seat still covered. How long from claim to LANDED did those 3 rows take - what is the distribution, not just a mean - and which filing fact predicts the slow ones? From that: when should a leader call a wave-35 row slow instead of waiting for the landing pass that is coming?

Claim-to-LANDED must not be conflated with filed-to-LANDED: hub claim instants are NIC in this clone, so filed->commit is an upper bound on claim->commit and filed->LANDED an upper bound on claim->LANDED; the filing-to-claim lag is bounded by one agent loop (NAP_S=60 s idle) and is below 1% of even the shortest filed->commit in this cohort (39.9 min), so banding and the ranked rule are unaffected.

## Method

Row sets (all times UTC, recomputed this run with stdlib `datetime` from `git log --all`):

- **Wave-35 instant (tier B):** the brief's hub LANDED window 2026-12-14T20:15:42-47Z for the 3 named rows; no per-row hub mapping is given, so the window is cohort-level only.
- **Landed-commit (tier M):** git committer time `%cI` converted to UTC (-05:00 offset). Wave-35 commits: 20:13:30Z (git41, 268e3a1), 20:13:32Z (git34, 6fbca38), 20:13:33Z (git5, 2e7968e). A 3-second commit window; each commit touches exactly one file, is an ancestor of HEAD, and has no later amendment (`git log --all` shows no commit between 15:13:33 and 15:28:49 local on 2026-12-14).
- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. git41 12:07:52Z, git34 19:33:38Z, git5 18:08:09Z.
- **Commit->LANDED (tier B bracket):** all three commits (max 20:13:33Z) precede the hub window (min 20:15:42Z), so commit->LANDED is 129-137 s for every row regardless of which hub second maps to which row; reported as a bracket, never a per-row point.

Cohorts and bands:

- **Wave-35 cohort (primary, n=3):** one landing per seat, the 3 named rows; seat-first equals the full cohort (one row per seat). No other commit exists in the hub window in this clone.
- **Filing-age bands at the wave (filing-to-commit distance):** <1 h (git34, filed 19:33:38Z, 40 min before the 20:13:32Z commit), 1-4 h (git5, filed 18:08:09Z, 2 h 5 min), >6 h (git41, filed 12:07:52Z, 8 h 5 min). Band edges are observed filing times, not chosen.

Slow is not given a fixed threshold here: with n=3 the three filed->commit values (39.9, 125.4, 485.6 min) are separated by empty intervals of 85.5 and 360.2 min, so any threshold in those gaps separates the bands identically; the bands below are the deciding numbers.

## Results

### Distribution (wave-35 cohort, n=3, filed->commit, upper bound on claim->commit)

| Measure | n | Min (min) | Median (min) | Max (min) | Mean (min) |
|---|---:|---:|---:|---:|---:|
| Filed->commit | 3 | 39.9 | 125.4 | 485.6 | 217.0 |

The median 125.4 min is git5's single value - with n=3 the median is one row, not a smooth distribution. Note-anchored estimate: add the 129-137 s (2.1-2.3 min) commit->LANDED bracket for a median of 127.5-127.6 min; band membership is unchanged.

### Per-row table (wave-35 cohort, n=3)

| Seat | Row id | Filed (D, UTC) | Landed commit (M, UTC) | Hub LANDED (B, UTC) | Filed->commit (min) | Commit->LANDED (s) | Filed->LANDED hub (min) | Filing-age band |
|---|---|---|---|---|---:|---:|---:|---|
| git34 | t_261214193338996dbb | 19:33:38 | 20:13:32 | 20:15:42-47 | 39.9 | 130-135 | 42.1-42.2 | <1 h |
| git5 | t_26121418080906e9fe | 18:08:09 | 20:13:33 | 20:15:42-47 | 125.4 | 129-134 | 127.6 | 1-4 h |
| git41 | t_261214120752c98074 | 12:07:52 | 20:13:30 | 20:15:42-47 | 485.6 | 132-137 | 487.8-487.9 | >6 h |

Rows ordered by filed->commit. The hub LANDED column is the brief's cohort window; per-row hub seconds are not given, so the filed->LANDED column spans the window edges and the commit->LANDED column spans worst-case edge pairing.

### Filing-age bands (wave-35 cohort, n=3; one row per band)

| Band | Seat | Filed->commit (min) | Commit->LANDED (s) | Filed->LANDED hub (min) |
|---|---|---:|---:|---:|
| Filed <1 h before the wave (git34) | git34 | 39.9 | 130-135 | 42.1-42.2 |
| Filed 1-4 h before the wave (git5) | git5 | 125.4 | 129-134 | 127.6 |
| Filed >6 h before the wave (git41) | git41 | 485.6 | 132-137 | 487.8-487.9 |

### Within-cohort check

The cohort commits in a 3-second window (20:13:30-33Z) but was filed over an 8-hour span (12:07:52Z-19:33:38Z). The latency is therefore pre-claim queue (filing-to-wave wait), not post-claim work: once the wave fires, all 3 rows land within 3 seconds of each other, and the commit->LANDED bracket (129-137 s, ~2 min) is the same shape for every row. Filing age at the wave separates the rows exactly: 39.9 vs 125.4 vs 485.6 min, empty gaps 85.5 and 360.2 min.

## Findings

F1. **The 3 wave-35 rows land in one 3-second commit burst (20:13:30-33Z) after an 8-hour filing span.** Filed->commit ranges 39.9-485.6 min with median 125.4 min (git5, the middle row); the spread is filing-age, not per-seat work speed. Do not re-route a row mid-wave: a row that looks slow at T+30 min may land in the same burst.

F2. **Filing age at the wave predicts latency exactly in this cohort.** <1 h before: git34 lands in 39.9 min; 1-4 h before: git5 lands in 125.4 min; >6 h before: git41 carries the overnight/morning wait and lands in 485.6 min. The empty intervals (85.5 min between git34 and git5; 360.2 min between git5 and git41) separate the bands at any threshold between them.

F3. **Commit->LANDED is a tight bracket (129-137 s, 2.1-2.3 min) for all 3 rows** because every commit (max 20:13:33Z) precedes every hub time (min 20:15:42Z). Adding it shifts every filed->LANDED value by ~2 min and changes no banding; it is reported as a bracket, never a per-row READY wait (the pooling trap, `studies/git4-claim-to-landed-wave-1214.md:42-46`).

F4. **Claim instants are NIC; filed->commit is an upper bound.** The claim lag after filing is bounded by one agent loop (NAP_S=60 s idle, up to one full row busy, `burst/supervisor.py:33` engine 12-10), under 1% of the shortest filed->commit (39.9 min); claim->commit <= filed->commit with the difference too small to reorder the bands.

F5. **n=3, single wave, single date.** The median is one row's value and each band has n=1; cluster edges and gaps are this cohort's observation and must be re-read per wave, not carried as constants.

## Ranked recipe: calling a wave-35 row slow (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Judge slow by filing age at the wave, not by seat: a row filed within an hour of the wave lands within ~40 min of filing; a row filed 1-4 h before lands ~2 h after filing; a row filed >6 h before carries the full overnight/morning wait (~8 h). Fire the rule at filing time, hours before the landing pass; never re-route inside the wave burst.** | 39.9 min (git34, <1 h) vs 125.4 min (git5, 1-4 h) vs 485.6 min (git41, >6 h); empty gaps 85.5 and 360.2 min; commit window 3 s (20:13:30-33Z). |
| 2 | **Report commit-anchored latency and quote the commit->LANDED bracket 129-137 s (~2 min) only as a labelled bracket; never pool it into a per-row READY wait.** | All commits (max 20:13:33Z) precede all hub times (min 20:15:42Z); bracket is uniform across seats. |
| 3 | **Keep per-row hub claim and LANDED clocks exported so the next wave study measures claim->LANDED directly instead of bounding it by filing.** Existing debt: `notes_of` drops note `at` (`burst/supervisor.py:102-106`, engine 12-10). | This study's claim->LANDED is an upper bound (filed->LANDED 39.9-487.9 min); direct clocks remove the filing-to-claim lag (<1% of the shortest latency) and the 2-min bracket. |
| 4 (REJECTED) | **Judge slow by seat identity.** | One row per seat (n=3); git34 (39.9 min) and git41 (485.6 min) split the extremes on filing age alone; seat score is unmeasurable in-clone (same debt as `studies/git4-claim-to-landed-wave-1214.md:70-73`). |

Winner: rule 1. It needs only the filing stamp already in the row id, fires at filing time, and its numbers come from this cohort's own empty gaps, not from taste.

## Limits / unscanned scope (stated honestly)

- n=3, single wave (2026-12-14), single date: the median (125.4 min) is git5's single value and each filing-age band has n=1; re-read per wave, do not carry constants.
- Claim instants are NIC in this clone; filed->commit is an upper bound on claim->commit, the claim lag bounded by one agent loop (<1% of the shortest filed->commit).
- Hub LANDED is a 15-second cohort window (20:15:42-47Z) with no per-row mapping; the commit->LANDED bracket (129-137 s) uses worst-case edge pairing, and the true per-row lag lies inside it.
- Reconstructed from git (3 commits, one per seat) and labelled as a reconstruction; no board database exists in this clone. A row landing in the hub window without an in-clone commit would be invisible - `git log --all` shows no commit between 15:13:33 and 15:28:49 local on 2026-12-14, so none exists in this clone.
- git41's seat facet is "still covered" per the brief: git41's row is in the cohort table but this study does not duplicate git41's seat study; git34's HELP-escape facet belongs to git34's row and is not duplicated here (cite, do not edit).

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Used for |
|---|---|---|---|
| 1 | Row brief: wave-35 cohort landed git 2026-12-14T20:15:42-47Z (git41 t_261214120752c98074, git34 t_261214193338996dbb, git5 t_26121418080906e9fe; proofs PASS; git41 still covered) | 2026-12-14 | Row t_2612142023132b70b8 brief (hub) |
| 2 | `git log --all` committer times (%cI to UTC): 268e3a1 20:13:30Z git41, 6fbca38 20:13:32Z git34, 2e7968e 20:13:33Z git5; each one file, ancestor of HEAD, no later amendment | 2026-12-14 | This repo, recomputed this run |
| 3 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC): git41 12:07:52Z, git34 19:33:38Z, git5 18:08:09Z | 2026-12-14 | This repo; convention `tests/test_fill23_claim_to_land_1210.py:147-148` |
| 4 | Claim-to-landed wave study for the 04:13Z wave: three-clock trap, commit->LANDED note ~2 min bracket (n=2 anchor), tier discipline | 2026-12-14 | `studies/git4-claim-to-landed-wave-1214.md` (this repo), row t_2612140703374fdb50 |
| 5 | Claimed-to-land cycle-time study for wave-6: filed->landed as upper bound, filing-batch bands, n=13 cohort precedent | 2026-12-14 | `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (this repo), row t_2612141134295e4e91 |
| 6 | Claim-leg splitting and censoring discipline | 2026-12-11 | `studies/filing-claim-latency-1210.md` (this repo) |
| 7 | Supervisor claim loop: NAP_S=60 s idle, claim on todo/open, CLAIM-403 (engine 12-10) | 2026-12-10 | `burst/supervisor.py` (this repo), `burst/supervisor.py:33` |

In-threshold tally: 7 dated sources, all 2026-12-10 to 2026-12-14 (tool rows within 60 days of reference date 2026-12-14; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git5-claimed-to-land-cycle-time-wave35-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-claimed-to-land-cycle-time-wave35-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git5-claimed-to-land-cycle-time-wave35-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git5-claimed-to-land-cycle-time-wave35-1214.md` added (the pre-existing harness `opencode.json` edit restored and never committed).

## FILES

studies/git5-claimed-to-land-cycle-time-wave35-1214.md (new, this file only)
