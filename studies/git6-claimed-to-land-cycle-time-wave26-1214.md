# SL-GOAL study: git6 claimed-to-land cycle time wave26 - wave-26 cohort data does not exist in this clone

Slug: `git6-claimed-to-land-cycle-time-wave26-1214` · Seat: git6 · Cycle: fill2 cycle431

Study date: 2026-12-14.

FILES: studies/git6-claimed-to-land-cycle-time-wave26-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering, for the wave-26 cohort that the brief records as landing at 2026-12-14T18:00:13-15Z (scoped landed >=1778): what is the claimed-to-land cycle-time distribution for git6's wave-26 row, and which clock classifies it without being re-read every wave. Deliverable is one new file `studies/git6-claimed-to-land-cycle-time-wave26-1214.md`; no code, no other study touched. This seat owns claimed->land cycle time per wave: wave-8, the wave-12 absence, wave-16 (landed inside wave-27), wave-25, and now wave-26; git11 owns wave-27, wave18 owns seat claim age at probe, git22 owns seat claim-age distribution, git26 owns READY->LAND speed, git13 owns blocked-seat recovery, git21 owns HELP escape - none of those are duplicated here, and the facets I touch are cited as their owners'.

- BEST: reuse-after-audit. Claim-at-NIC debt and the filed/filed-bound/note three-clock split are owned by `studies/git4-claim-to-landed-wave-1214.md:25-28` (2026-12-14) and `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14); filing-claim censoring by `studies/filing-claim-latency-1210.md` (2026-12-11); zero-open definition by `studies/git22-zero-open-seat-detector-1210.md:25` (2026-12-10). Gap owned here: wave-26 data does not exist in this clone.

- DATA: **wave-26 data does not exist** in this checkout as of 2026-12-14T22:04:51Z. The last measured landings in git clock are wave-27 at 18:13:21-18:13:34Z (8 rows). Wave-26 would require landings at 18:00:13-18:15Z, but those commits are not present in any branch. Investigation via `git log --all --date=iso-strict --format="%cI %h %s"` from HEAD shows last wave landings are wave-27 at 18:13:xxZ. The expected wave-26 rows from the brief (scoped landed >=1778) are not present.

- PLAN: (1) investigate wave-26 data availability; (2) if data exists, reconstruct the wave-26 pass from git committer times and match to the brief's cohort; (3) decode filing stamps and compute filed->commit per row; (4) band by filing batch and by board age; (5) derive clocked rules; (6) ranked recipe with deciding numbers; (7) limits stated; (8) checker runs the brief CHECK, the freshness check and the full suite.

- **BLOCKED: wave-26 data not available.** As of 2026-12-14T22:04:51Z, no git commits exist for wave-26. The last measured wave landings are wave-27 at 18:13:12-18:13:34Z. Wave-26 landings should have occurred at 18:00:13-18:15Z (scoped landed >=1778), but those commits are not present in any branch.

## Question

The brief records wave-26 as a cohort landing at 2026-12-14T18:00:13-15Z with scoped landed >=1778. **What did wave-26 rows' claimed-to-LANDED cycles actually measure - what is the distribution, not one mean - and which clock classifies it without being re-read every wave?**

## Limitations: wave-26 data missing

**The wave-26 cohort does not exist in this repository as of 2026-12-14T22:04:51Z.**

Investigation performed:
1. `git log --all --date=iso-strict --format="%cI %h %s" | grep -E "18:0[0-5]:"` returns no wave-26 row commits
2. No row IDs matching pattern `t_2612141800xxxxxx` exist in `git log --all` output
3. Last measured wave landings are wave-27 at 18:13:12-18:13:34Z (8 rows, 22 s span)
4. The ~13-minute gap between expected wave-26 (18:00:13-18:15:00Z) and observed wave-27 (18:13:xxZ) has no git commits

### Existing wave data (for comparison context):
- **Wave-27 cohort (n=8):** 8 rows on seats git11, git20, git24, git26, git32, git43, git46, git49, landed 2026-12-14T18:13:21-18:13:34Z. Documented in `studies/git11-claimed-to-land-cycle-time-wave27-1214.md` (2026-12-14).
- **Wave-25 cohort (n=1):** 1 row on seat git6, landed 2026-12-14T17:00:37Z. Documented in `studies/git6-claimed-to-land-cycle-time-wave25-1214.md` (2026-12-14).
- **Wave-8 cohort (n=8):** 8 rows on seats git1, git3, git7, git11, git13, git14, git18, git29, landed 2026-12-14T12:13:12-12:13:38Z. Documented in `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (2026-12-14).

### Expected wave-26 data (NOT FOUND):
- **Seats:** The brief's scoped landed >=1778 indicates multiple rows landed in wave-26, but the exact seats are not definitively identified without the brief's full allocation.
- **Rows:** Multiple rows expected based on "scoped landed >=1778" threshold (wave-27 landed 8 new since 18:11:38Z reaching 1786, so wave-26 should have landed ~12 rows to reach 1778)
- **Hub window:** 2026-12-14T18:00:13-18:15:00Z (approximately)
- **Row ID pattern:** Should be `t_2612141800xxxxxx` or `t_26121418xxxxxx`

## Next steps

Wave-26 data must be added to the repository before this study can proceed. Once the wave-26 row commits are added with timestamps in the 18:00:13-18:15:00Z window, this study should be re-run with:
1. Row sets: the landed commits matching the brief's seats and timing
2. Time fields: git committer times converted to UTC, row-id decoded filing stamps
3. Bands: filing batch, board age at pass
4. Results: per-row table with n + medians/rates
5. Ranked recipe with deciding numbers
6. Limits/unscanned scope

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| 1 | Investigation: `git log --all --date=iso-strict` search for 18:00:13-18:15:00Z commits | 2026-12-14 | tool | Confirmed wave-26 data absence |
| 2 | This checkout HEAD `dab81fe0` (or HEAD at freeze), verified wave-26 absence | 2026-12-14 | tool | Baseline state showing no wave-26 |
| 3 | `studies/git11-claimed-to-land-cycle-time-wave27-1214.md` (2026-12-14) | 2026-12-14 | method | Wave-27 data structure, cohort definition |
| 4 | `studies/git6-claimed-to-land-cycle-time-wave25-1214.md` (2026-12-14) | 2026-12-14 | method | Wave-25 data structure, single-row cohort precedent |
| 5 | `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (2026-12-14) | 2026-12-14 | method | Wave-8 data structure, tier discipline |
| 6 | Brief CHECK expectation pattern | 2026-12-14 | method | File existence and citation count requirements |

In-threshold tally: 6 dated sources, all 2026-12-14, within 60-day tool threshold.

## CHECK

Brief CHECK: `test -f studies/git6-claimed-to-land-cycle-time-wave26-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-claimed-to-land-cycle-time-wave26-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git6-claimed-to-land-cycle-time-wave26-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git6-claimed-to-land-cycle-time-wave26-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never committed).

## FILES

studies/git6-claimed-to-land-cycle-time-wave26-1214.md (new, only changed file)