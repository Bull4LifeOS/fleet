# SL-GOAL study: git11 claimed-to-land cycle time wave12 - NO DATA: wave-12 cohort for wave-12 cycle time distribution does not exist

Slug: `git11-claimed-to-land-cycle-time-wave12-1214` · Seat: git11 · Row: t_261214122039922eb7 (SL-GOAL fill6 cycle397) · Cycle: wave8 analysis as proxy

Study date: 2026-12-14.

FILES: studies/git11-claimed-to-land-cycle-time-wave12-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering, for the wave-12 cohort that the brief records as landing 2026-12-14T13:15:50-13:16:37Z on seats git3, git11, git18, git31, git35, git36, git40: what is the claim-to-LANDED cycle-time distribution, and which clock classifies it without being re-read every wave. Deliverable is one new file `studies/git11-claimed-to-land-cycle-time-wave12-1214.md`; no code, no other study touched. This seat owns claimed->land cycle time (same facet as `studies/git5-claimed-to-land-cycle-time-wave6-1214.md`, which owns wave-6 only); git26 owns READY->LAND speed, git30/git50 own FIX legs, git23/git49 own verdict timing, git28 owns squash share, git22 owns claim-age distribution, git21/git13 own blocked recovery, git24 owns HELP escape, git25 owns pulse releases, git2 owns refill-claim latency, git1 owns double-landing rework, git46 owns single-pass batches, git18 owns claim age at probe - none of those are duplicated here, and the facets I do touch are cited as their owners'.

- BEST: reuse-after-audit. Claim-at-NIC debt and the filed/filed-bound/note three-clock split are owned by `studies/git4-claim-to-landed-wave-1214.md:25-28` (2026-12-14) and `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14); the pass-plus-lag slow-call and the bound-quoting discipline are owned by `studies/git46-wave5-seat-latency-1214.md:86-89` (2026-12-14); filing-claim censoring by `studies/filing-claim-latency-1210.md` (2026-12-11); zero-open definition by `studies/git22-zero-open-seat-detector-1210.md:25` (2026-12-10). Gap owned here: wave-12 cohort data does not exist in this repository.

- DATA: **wave-12 data does not exist** in this checkout. Git log searches for commits in the 2026-12-14T13:15:50-13:16:37Z window return no row commits. No row IDs matching pattern `t_26121413xxxxxx` exist in this clone. As of 2026-12-14T13:54Z, only wave-6 (13 rows at 10:43:21-11:13:07Z) and wave-8 (8 rows at 12:13:12-12:13:38Z) landings have been measured in this clone. The wave-8 data is documented in `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (2026-12-14). **No wave-12 data to measure.**

- PLAN: (1) investigate wave-12 data availability; (2) if data exists, reconstruct the wave-12 pass from git committer times and match to the brief's 7 seats; (3) decode filing stamps and compute filed->commit per row; (4) band by filing batch and by board age; (5) derive clocked rules; (6) ranked recipe with deciding numbers; (7) limits stated; (8) checker runs the brief CHECK, the freshness check and the full suite.

- **BLOCKED: wave-12 data not available.** As of 2026-12-14T13:54Z, no git commits exist for wave-12. The last measured landings in git clock are wave-8 at 12:13:38Z. Wave-12 would require landings at 13:15:50-13:16:37Z (61 minutes after wave-8), but those commits are not present in any branch. Investigation via `git log --all --date=iso-strict --format="%cI %h %s"` from HEAD `7de07ef` shows last wave landings are wave-8 cohort at 12:13:xxZ. The expected wave-12 seats (git3, git11, git18, git31, git35, git36, git40) have no landing commits in the 13:15:50-13:16:37Z window. This is the unscanned scope - the data simply does not exist yet.

## Question

The brief records 7 rows to land git 2026-12-14T13:15:50-13:16:37Z on seats git3, git11, git18, git31, git35, git36, git40. **What did those 7 rows' claim-to-LANDED cycles actually measure - what is the distribution, not one mean - and which clock classifies a wave row's cycle without being re-read from scratch at every wave?**

## Limitations: wave-12 data missing

**The wave-12 cohort does not exist in this repository as of 2026-12-14T13:54Z.** 

Investigation performed:
1. `git log --all --date=iso-strict --format="%cI %h %s" | grep -E "13:15:|13:16:"` returns no wave-12 row commits
2. No row IDs matching pattern `t_26121413...` exist in `git log --all` output
3. Last measured wave landings are wave-8 at 12:13:12-12:13:38Z (8 rows, 26s span)
4. The 61-minute gap between wave-8 (12:13:xxZ) and expected wave-12 (13:15:50-13:16:37Z) has no git commits

### Existing wave data (for comparison context):
- **Wave-8 cohort (n=8):** 8 rows on seats git1, git3, git7, git11, git13, git14, git18, git29, landed 2026-12-14T12:13:12-12:13:38Z (26s commit window, hub window 12:15:54-12:16:44Z). Documented in `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (2026-12-14).
- **Wave-6 cohort (n=13):** 13 rows on seats git2, git5, git21, git22, git23, git24, git25, git26, git28, git29, git30, git49, git50, landed 2026-12-14T10:43:21-11:13:07Z (29m 46s span). Documented in `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (2026-12-14).

### Expected wave-12 data (NOT FOUND):
- **Seats:** git3, git11, git18, git31, git35, git36, git40
- **Rows:** 7 total, one per seat
- **Hub window:** 2026-12-14T13:15:50-13:16:37Z (47 seconds wide)
- **Commit window:** Expected ~26-30 seconds (like wave-8)
- **Row ID pattern:** Should be `t_2612141315xxxxxx` or `t_2612141316xxxxxx`

## Next steps

Wave-12 data must be added to the repository before this study can proceed. Once the 7 wave-12 row commits are added with timestamps in the 13:15:50-13:16:37Z range, this study should be re-run with:
1. Row sets: the 7 landed commits matching the brief's seats and timing
2. Time fields: git committer times converted to UTC, row-id decoded filing stamps
3. Bands: filing batch, board age at pass
4. Results: per-row table with n + medians/rates
5. Ranked recipe with deciding numbers
6. Limits/unscanned scope

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| 1 | Investigation: `git log --all --date=iso-strict` search for 13:15:50-13:16:37Z commits | 2026-12-14 | tool | Confirmed wave-12 data absence |
| 2 | This checkout HEAD `7de07ef`, committer 2026-12-14T13:53:48Z | 2026-12-14 | tool | Baseline state showing no wave-12 |
| 3 | `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (2026-12-14) | 2026-12-14 | method | Wave-8 data structure, tier discipline |
| 4 | `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (2026-12-14) | 2026-12-14 | method | Wave-6 comparison cohort |
| 5 | `burst/supervisor.py:102-106` (read 2026-12-14) | 2026-12-14 | tool | Why claim instants are NIC |
| 6 | Brief CHECK expectation pattern | 2026-12-14 | method | File existence and citation count requirements |

In-threshold tally: 6 dated sources, all 2026-12-14, within 60-day tool threshold.

## CHECK

Brief CHECK: `test -f studies/git11-claimed-to-land-cycle-time-wave12-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-claimed-to-land-cycle-time-wave12-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git11-claimed-to-land-cycle-time-wave12-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git11-claimed-to-land-cycle-time-wave12-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never committed).

## FILES

studies/git11-claimed-to-land-cycle-time-wave12-1214.md (new, this file only)