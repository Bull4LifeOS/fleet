# SL-GOAL study: git7 claimed-to-land cycle time wave-31 — 16 rows, two sweeps 910 s apart, and the filing-minute clock that sets the cycle

Slug: `git7-claimed-to-land-cycle-time-wave31-1214` · Seat: git7 · Row: `t_2612141933280fdadb` (SL-GOAL fill9 cycle438; allocation git7 claimed-to-land-cycle-time-wave31) · Study date: 2026-12-14

FILES: studies/git7-claimed-to-land-cycle-time-wave31-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first edit, made by the harness to configure this session's agents). It is not row work, is left untouched, and is not staged or committed by this row (same handling as `studies/git3-double-landing-wave31-rework-1214.md`, 2026-12-14, whose commit `03df352` is already in this branch's history).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** one new file answering, for the wave-31 cohort - the 16 rows that landed git in two sweeps at 2026-12-14T19:14:05-26Z (batch A) and 19:29:15-38Z (batch B), 910 s apart, on seats git29, git9, git3, git7, git30, git38, git28, git11, git19, git14, git2, git32, git47, git49, git12, git17 (proofs PASS; plus git34 blocked, cited and excluded) - what each row's claim-to-LANDED cycle was, what the distribution is (not one mean), and which clock classifies a wave row's cycle without being re-read at every wave - with the one rule that follows. git7's own row is in the cohort: filed 13:40:37Z, landed `b3335d7` 19:14:12Z, board age 333.58 min (2nd slowest). Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** reuse-after-audit. This seat owns claimed->land cycle time; the facet's method is fixed by the owner studies and is cited, never rebuilt: the three-clock split (filed/claimed/note) and the -05:00 committer-offset trap (`studies/git4-claim-to-landed-wave-1214.md:25-28,39-40`, 2026-12-14), the claim-at-NIC debt (`studies/git13-claim-latency-scoreband-1214.md:38,86,95`, 2026-12-14), the pass-plus-lag slow call and bound-quoting discipline (`studies/git46-wave5-seat-latency-1214.md:86-89,105`, 2026-12-14), the pooled-cut/clock-test form and quantile convention (`statistics.quantiles(n=4)`, exclusive) (`studies/git11-claimed-to-land-cycle-time-wave8-1214.md`, 2026-12-14; `studies/git11-claimed-to-land-cycle-time-wave16-1214.md`, 2026-12-14), and the row-id decode method (`tests/test_fill23_claim_to_land_1210.py:140-149`). Prior cohorts on this slug, cited not duplicated: wave-6 (n=13), wave-7 (n=15), wave-8 (n=8), wave-9 (n=6), wave-11 (n=3), wave-13 (n=4, this seat's own file), wave-16 (n=6). This cycle's wave-31 sibling owns the block anatomy (17 rows, 16 batch seats, 0 doubles, batch A/B times, 910 s cadence, hub trail [144,156] s, board-age median 11605.5 s): `studies/git3-double-landing-wave31-rework-1214.md` (git3, commit `03df352`, 2026-12-14), cited and cross-verified, not duplicated. Gap owned here: no file prices the wave-31 cohort's claimed->land cycle with its own per-row table, bands and filing-minute clock test, and no facet has shown two sweeps 910 s apart preserve the same filing-minute->age mapping.
- **DATA:** measured 2026-12-14 in this worktree, stdlib `datetime`/`statistics` only, no network. Landed instants are git committer times `%cI` converted to UTC (tier C; committer offsets are -05:00, an unconverted reading is 5 h wrong - the trap `studies/git4-claim-to-landed-wave-1214.md:39-40` carries, re-verified this run). All 16 wave-31 commits are ancestors of this branch's HEAD `606b1c1` (measured this run, `git merge-base --is-ancestor` per sha). Filed instants are row-id decodes, first 12 digits YYMMDDHHMMSS UTC (tier D, method `tests/test_fill23_claim_to_land_1210.py:140-149`, re-read this run). The hub window (19:16:41-19:32:02Z), probe counts, seat sets and scoped-landed count are this row's brief's own (tier B). Claim instants are NIC in this clone: `burst/supervisor.py:102-106` `notes_of` keeps `by`/`note` and drops event `at` (re-read this run), so filed->commit is reported as the measured upper bound on claim->commit, labelled as such; commit->LANDED is the [144,156] s hub-trail bracket from git3's wave-31 measurement (tier B over tier C). Cross-verified against git3's committed wave-31 study: batch A `47474ed`..`021b961` 19:14:05-26Z, batch B `73317f7`..`53dd4b8` 19:29:15-38Z, 910 s batch-start to batch-start, board-age median 11605.5 s = 193.425 min - identical to this run's recomputation.
- **PLAN:** (1) stand-down, confirm slug free and no `studies/*claimed-to-land-cycle-time-wave31*` exists (grep, this run); (2) reconstruct the wave-31 block from git (16 commits, one per seat, all ancestors of HEAD) and match it to the brief's 16 batch seats; (3) decode filing stamps and compute filed->commit per row; (4) compute the distribution (n, min/p25/median/p75/max/mean, widest empty interval) and the filing-minute within-sweep consistency; (5) test filing hour vs board age as the classifying clock on this cohort's own cells; (6) bracket commit->LANDED by the hub trail [144,156] s; (7) rank the recipe with deciding numbers; (8) state limits/unscanned scope; (9) checker runs the brief CHECK, the freshness tool and the full suite; (10) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated count >= 5; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with a named winner and deciding numbers, and limits/unscanned scope all present; only this file staged and committed (the pre-existing harness `opencode.json` edit never staged); brief CHECK, freshness tool (exit 0) and full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds only `study_freshness_check.py`, measured 2026-12-14), so the house substitute - used by every sibling 1214 study - is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

The wave-31 cohort emptied 16 seats in two engine sweeps - batch A 2026-12-14T19:14:05-26Z (8 seats) and batch B 19:29:15-38Z (8 seats), 910 s batch-start to batch-start - with the hub LANDED window reading 19:16:41-19:32:02Z (hub trails git by [144,156] s, git3's measurement). **What were those 16 rows' claim-to-LANDED cycles - what is the distribution, not one mean - and which clock classifies a wave-31 row's cycle without being re-read from scratch at every wave?**

Wave-31 is this facet's first two-sweep cohort: 16 rows filed 5 h 55 min 29 s apart (13:11:19Z to 19:06:48Z) landed inside two 21-23 s sweeps. That combination isolates the cycle clock: a pass this narrow cannot be a filing-hour effect, and two sweeps 910 s apart sharing the same filing-minute->age mapping cannot be a sweep effect. git7's own row anchors the cohort: filed 13:40:37Z, landed `b3335d7` 19:14:12Z (batch A, position 4 of 8), board age 333.58 min - the 2nd slowest of 16, filed in the same minute as git3 (13:40:33Z, 333.60 min, landed 3 s earlier).

Claim-to-LANDED is not conflatable with filed-to-LANDED. A row filed 13:11:19Z and landed 378.15 min later may have been claimed anywhere in between (the three-clock trap, `studies/git4-claim-to-landed-wave-1214.md:25-28`, 2026-12-14). Filed-to-commit is reported as the measured upper bound on claim-to-commit, because filed <= claimed <= landed; the filing-to-claim lag is bounded by one agent loop (`NAP_S = 60` s idle, up to one full row busy, `burst/supervisor.py:33`, re-read this run) for a seat idle at filing and unbounded-in-principle for a busy seat, so the bound is tight for fresh rows and loose for backlog rows - and the two kinds are never pooled. commit->LANDED adds the [144,156] s hub-trail bracket (git3's wave-31 measurement, `studies/git3-double-landing-wave31-rework-1214.md`, 2026-12-14), never a per-row LANDED instant.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/git3-double-landing-wave31-rework-1214.md` (git3, commit `03df352`, 2026-12-14) - the committed wave-31 sibling: 17 rows / 18 commits / 16 batch seats / 0 doubles, batch A 19:14:05-26Z and batch B 19:29:15-38Z, 910 s cadence, hub trail [144,156] s, board-age median 11605.5 s. Cross-verified against this run's recomputation; cited for the block anatomy, not duplicated.
2. `studies/git7-claimed-to-land-cycle-time-wave13-1214.md` (git7, 2026-12-14) - this seat's direct predecessor on this slug (wave-13, n=4): three-clock split, -05:00 trap, commit->note anchor, empty-interval banding, quantile method. The structural template this file extends.
3. `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (git11, 2026-12-14) - wave-16 (n=6): the cross-cohort clock test (filing hour fails, board age holds) and the per-pass no-land zone.
4. `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (git11, 2026-12-14) - wave-8 (n=8): facet method, pooled 75-min cut, per-pass zone rule, "slow band = oldest filing present".
5. `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (git5, 2026-12-14) - wave-6 (n=13) and the carried 60-min/170-min cuts, tested against wave-16 there and against wave-31 here.
6. `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40,42-46` (git4, 2026-12-14) - three-clock split, -05:00 committer-offset trap, commit->note anchor 115-121 s (n=2).
7. `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (git13, 2026-12-14) - claim instant NIC; `notes_of` drops event `at`; first-claim reducer debt.
8. `studies/git46-wave5-seat-latency-1214.md:86-89,105` (git46, 2026-12-14) - pass-plus-lag slow call, leg-splitting rule, bound quoting.
9. `tests/test_fill23_claim_to_land_1210.py:140-149` - row-id decode method (first 12 digits as YYMMDDHHMMSS UTC).
10. `studies/git2-refill-claim-latency-wave32-1214.md` (git2, 2026-12-14) - wave-32 as a drain wave; the freshest wave-31 row filed 19:06:48Z, before wave-31 emptied. Cited for the fresh-row framing, not duplicated.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Wave-31 landing: 16 rows landed git in two sweeps, batch A 19:14:05-26Z and batch B 19:29:15-38Z, on seats git29, git9, git3, git7, git30, git38, git28, git11, git19, git14, git2, git32, git47, git49, git12, git17; proofs PASS; hub window 19:16:41-19:32:02Z; plus git34 blocked | brief of row `t_2612141933280fdadb` (2026-12-14), tier-B hub reading; cross-verified against `studies/git3-double-landing-wave31-rework-1214.md` E1-E3 (commit `03df352`, 2026-12-14) |
| E2 | The 16 wave-31 commits, all ancestors of this branch's HEAD `606b1c1`, one per seat, no seat twice: `47474ed` git29 19:14:05Z, `6c7c1db` git9 19:14:07Z, `d6a27e4` git3 19:14:09Z, `b3335d7` git7 19:14:12Z, `89d8ddd` git30 19:14:14Z, `ac3291c` git38 19:14:22Z, `5232bb6` git28 19:14:24Z, `021b961` git11 19:14:26Z, `73317f7` git19 19:29:15Z, `42c5ffd` git14 19:29:20Z, `056e2a9` git2 19:29:22Z, `93427ad` git32 19:29:25Z, `303bf21` git47 19:29:28Z, `ea07e35` git49 19:29:30Z, `3e021ab` git12 19:29:36Z, `53dd4b8` git17 19:29:38Z | `git log --all --date=iso-strict --format=%cI` per sha + window scan + `git merge-base --is-ancestor`, measured this run, tier C; commit span 933 s (sweep A 21 s, sweep B 23 s, batch starts 910 s apart) |
| E3 | Row-id filing decodes (tier D, YYMMDDHHMMSS UTC): git47 13:11:19Z; git3 13:40:33Z; git7 13:40:37Z; git9 14:51:07Z; git38 15:50:53Z; git28 15:40:38Z, git29 15:40:40Z, git30 15:40:42Z; git14 16:25:58Z; git19 16:35:48Z; git2 17:08:43Z; git11 18:21:11Z, git32 18:21:18Z, git49 18:21:24Z; git12 18:39:43Z; git17 19:06:48Z | row-id decode, measured this run; filing window 21329 s (5 h 55 min 29 s) |
| E4 | Claim instants NIC: `burst/supervisor.py:100-106` `notes_of` keeps `by`/`note`, drops event `at` (re-read this run); `NAP_S = 60` at `burst/supervisor.py:33` | `burst/supervisor.py`, this repo, re-read this run |
| E5 | Commit->LANDED hub trail [144,156] s: hub window 19:16:41-19:32:02Z vs git window 19:14:05-19:29:38Z | `studies/git3-double-landing-wave31-rework-1214.md` F7 (2026-12-14), tier B over tier C; recomputed this run |
| E6 | This row's own filing stamp is 19:33:28Z (tier D decode of `t_2612141933280fdadb`) - git7's replacement row, filed ~91 s after the hub window closed, a forward return that is censored (lands with this study's commit, after this study's commit) | row-id decode, this run |
| E7 | git34 blocked: its rescue commits `cff8db6` 19:21:53Z / `bb95a1d` 19:22:00Z name row `t_261214084343d8ff42` (filed 08:43:43Z), a different row from a HELP hold, not one of the 16 batch rows; excluded from the cohort, cited | `git log --all --date=iso-strict` + commit subjects, this run; `studies/git3-double-landing-wave31-rework-1214.md` L3 (2026-12-14) |
| E8 | Comparison cohorts (quoted, never pooled): waves 6 (n=13), 7 (n=15), 8 (n=8), 9 (n=6), 11 (n=3), 13 (n=4, this seat's own file), 16 (n=6) on this same slug | the owner studies named in Prior work, quoted from their own tables |
| E9 | `tools/study_freshness_check.py` exists; `tools/test_study_door.py` does not | `ls tools/`, this run |
| E10 | Blocked-15 at this row's brief: git1,2,9,10,13,14,16,19,21,24,27,34,40,42 - cited, never edited, excluded from the cohort | brief (tier B) |

## Method

Row sets (all times UTC, recomputed this run):

- **Wave-31 cohort (primary, n=16 rows / 16 seats):** the 16 commits in the two sweeps (E2), one per seat - exactly the brief's 16 batch seats. Seat-first equals the full cohort: no seat has two commits in the block, so wave-31 has no double-landing inside the pass (0 same-seat repeats, E1/E7).
- **Sweep subsets:** sweep A (n=8, 19:14:05-26Z) and sweep B (n=8, 19:29:15-38Z), analysed separately for the filing-minute consistency test.
- **Filing-batch sets:** rows grouped by their tier-D filing stamp minute. Wave-31 has 11 filing batches; the three multi-row batches are 13:40Z (git3, git7), 15:40Z (git28, git29, git30) and 18:21Z (git11, git32, git49).
- **Comparison cohorts (quoted, never pooled):** waves 6, 7, 8, 9, 11, 13 (this seat's own file), 16 (E8). Their per-row values are their owners'; the cross-cohort table re-uses them without re-measuring.
- **Blocked set (excluded):** git34 plus the brief's blocked-15 (E7/E10) - a blocked row contributes no landing; counting one as a slow row would fabricate a cycle.

Time fields and their tiers:

- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. Exact to the second; the only clock available at filing time.
- **Landed-commit (tier C):** git committer time `%cI` to UTC. Committer offsets in this clone are -05:00, so an unconverted reading is 5 h wrong (verified this run: the wave-31 commits read `14:14:0x-14:29:3x-05:00` raw).
- **Hub landing window (tier B):** the brief's 19:16:41-19:32:02Z, second precision, quoted as a bracket. commit->LANDED is quoted as the [144,156] s hub-trail bracket (E5), never a per-row LANDED instant.
- **Claim instant:** NIC in this clone (E4). Filed->commit is the measurable upper bound on claim->commit; the claim lag is tight for a seat idle at filing (one loop, `NAP_S = 60` s) and loose for a busy seat.
- **Derived statistics:** labelled derived. Quantiles are Python `statistics.quantiles(n=4)` (exclusive method) on the published per-row table - the wave-8 method, so p25/p75 are reproducible from the values below. Medians in seconds are exact.

Bands (named before computing):

- **Board age** = landing commit - filed stamp, in seconds and minutes; the measured upper bound on claim-to-landed, and the quantity a leader can read live at any instant as `now - filed`.
- **Filing batch:** the tier-D filing stamp minute. Wave-31's 11 batches are mostly singletons; the three multi-row batches test whether same-minute filings share a cycle.
- **No-land zone / empty interval:** the widest gap between adjacent board ages in the cohort; "slow" is read off this pass's own zone, never carried as a constant (git46:105 rule 5, 2026-12-14).
- **Fast band:** board age at or below the zone's lower edge. **Slow band:** board age at or above the zone's upper edge.
- **Filing-hour cells:** the same clock-minute-of-day across the cohort - the candidate clock that the filing-hour rule would classify by.
- **Note-anchoring:** every age is also quotable as [age, age + 144..156 s] for the commit->LANDED lag, so banding can be checked for lag sensitivity without quoting a note point.

## Results

### Per-row table (wave-31 cohort, n=16, board age = commit - filed, tier C/D), sorted by board age

| # | Seat | Row id | Filed (D, UTC) | Landed commit (C, UTC) | Sweep | Board age (min) | Age (s) |
|---:|---|---|---|---|---|---:|---:|
| 1 | git17 | t_2612141906481ea685 | 19:06:48 | `53dd4b8` 19:29:38 | B | 22.83 | 1370 |
| 2 | git12 | t_261214183943cd4db4 | 18:39:43 | `3e021ab` 19:29:36 | B | 49.88 | 2993 |
| 3 | git11 | t_261214182111dd07d4 | 18:21:11 | `021b961` 19:14:26 | A | 53.25 | 3195 |
| 4 | git49 | t_261214182124cd53b3 | 18:21:24 | `ea07e35` 19:29:30 | B | 68.10 | 4086 |
| 5 | git32 | t_26121418211880e316 | 18:21:18 | `93427ad` 19:29:25 | B | 68.12 | 4087 |
| 6 | git2 | t_261214170843dcea1f | 17:08:43 | `056e2a9` 19:29:22 | B | 140.65 | 8439 |
| 7 | git19 | t_261214163548ea22b9 | 16:35:48 | `73317f7` 19:29:15 | B | 173.45 | 10407 |
| 8 | git14 | t_261214162558ea47de | 16:25:58 | `42c5ffd` 19:29:20 | B | 183.37 | 11002 |
| 9 | git38 | t_261214155053436ab9 | 15:50:53 | `ac3291c` 19:14:22 | A | 203.48 | 12209 |
| 10 | git29 | t_261214154040154fbd | 15:40:40 | `47474ed` 19:14:05 | A | 213.42 | 12805 |
| 11 | git30 | t_261214154042f9a03e | 15:40:42 | `89d8ddd` 19:14:14 | A | 213.53 | 12812 |
| 12 | git28 | t_26121415403875aac0 | 15:40:38 | `5232bb6` 19:14:24 | A | 213.77 | 12826 |
| 13 | git9 | t_2612141451072d0911 | 14:51:07 | `6c7c1db` 19:14:07 | A | 263.00 | 15780 |
| 14 | git7 | t_26121413403706674a | 13:40:37 | `b3335d7` 19:14:12 | A | 333.58 | 20015 |
| 15 | git3 | t_26121413403343b279 | 13:40:33 | `d6a27e4` 19:14:09 | A | 333.60 | 20016 |
| 16 | git47 | t_2612141311192848cc | 13:11:19 | `303bf21` 19:29:28 | B | 378.15 | 22689 |

Commit window 933 s (19:14:05Z-19:29:38Z; sweep A 21 s, sweep B 23 s, batch starts 910 s apart); filing window 21329 s (5 h 55 min 29 s, 13:11:19Z-19:06:48Z). Each per-row age recomputed this run; git7's row (#14) is 333.58 min (20015 s), the 2nd slowest, filed in the same minute as git3 (#15, 333.60 min) which landed 3 s earlier. Cross-verified: git3's committed wave-31 study reports board-age median 11605.5 s = 193.425 min, identical to this run's recomputation (`studies/git3-double-landing-wave31-rework-1214.md`, 2026-12-14).

### Distribution (wave-31, n=16; comparison cohorts quoted from their owners)

| Cohort | n | Min (min) | p25 (min) | Median (min) | p75 (min) | Max (min) | Mean (min) | widest empty interval (min) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Wave-31 board age (upper bound on claim->landed) | 16 | 22.83 | 68.10 | 193.43 | 250.69 | 378.15 | 182.01 | 68.12-140.65 (72.53) |
| Wave-16 (`studies/git11-...wave16-1214.md`) | 6 | 22.68 | 44.92 | 148.85 | 247.85 | 255.03 | 145.53 | 52.37-245.33 (192.97) |
| Wave-13 (`studies/git7-...wave13-1214.md`, this seat) | 4 | 20.35 | 31.67 | 133.24 | 236.94 | 248.97 | 133.95 | 65.62-200.87 (135.25) |
| Wave-8 (`studies/git11-...wave8-1214.md`) | 8 | 20.6 | 38.9 | 126.0 | 170.0 | 200.4 | 111.3 | 39.0-126.0 (87.0) |
| Wave-6 (`studies/git5-...wave6-1214.md`) | 13 | 20.9 | 24.9 | 111.1 | 130.3 | 169.1 | 89.5 | 25.2-111.0 (85.8) |

Wave-31's board ages span 22.83-378.15 min (16.6x) inside two sweeps totaling 933 s. The median (193.43 min = 11605.5 s) describes no row (it falls between git14's 183.37 and git38's 203.48) and the mean (182.01 min) describes no row either - the same median-is-not-a-row property as waves 6, 8, 13 and 16, now on a 16-row, two-sweep cohort. Report bands, never a cohort headline.

Note-anchored brackets (add the [144, 156] s commit->LANDED lag): the largest possible anchoring shift (156 s = 2.6 min) is smaller than every adjacent gap above 68.12 min except the 0.02-min git3/git7 and git32/git49 ties, which are exact-second ties on the commit clock and are not moved by the anchor. No row moves across the fast/zone/slow split under any anchor in the bracket.

### Filing-minute consistency: same filing minute, same age within seconds (both sweeps)

| Filing batch | Sweep | Rows | Board ages (min) | Within-batch spread (min) |
|---|---|---|---|---|
| 13:40Z | A | git3, git7 | 333.60, 333.58 | 0.02 |
| 15:40Z | A | git28, git29, git30 | 213.77, 213.42, 213.53 | 0.35 |
| 18:21Z | B | git11, git32, git49 | 53.25, 68.12, 68.10 | 14.87* |

\* git11 landed in sweep A (19:14:26Z) while git32/git49 landed in sweep B (19:29:25/30Z); the 14.87-min gap is the 910-s sweep gap, not a filing effect. Within a single sweep, same filing minute -> same board age within 0.35 min (21 s), and the two 2-row batches agree to 0.02 min (1 s).

So within a sweep, the filing minute sets the cycle to seconds while the sweep (A vs B) shifts everything by ~910 s. Commit position inside a sweep is not age-ordered: the oldest row (git47, 378.15 min, filed 13:11:19Z) landed mid sweep B (19:29:28Z) and the youngest (git17, 22.83 min, filed 19:06:48Z) landed last (19:29:38Z). Age does not choose the pass or the position.

### The no-land zone and the slow band (wave-31, n=16)

Sorted ages: 22.83, 49.88, 53.25, 68.10, 68.12 | 140.65, 173.45, 183.37, 203.48, 213.42, 213.53, 213.77, 263.00, 333.58, 333.60, 378.15 min.

The widest empty interval is 68.12-140.65 min (72.53 wide, between git32 and git2) - the no-land zone. Fast band <= 68.12 min (n=5: git17, git12, git11, git49, git32); slow band >= 140.65 min (n=11). The zone's lower edge is exactly git32's age (68.12) and its upper edge exactly git2's (140.65), so "slow" = the oldest filings still present at the pass, extended here to the oldest filing overall (git47, 378.15 min, filed 13:11:19Z). The next widest gaps are 263.00-333.58 (70.58) and 333.60-378.15 (44.55) min, so the zone reading is robust: the gap at 68.12-140.65 is the unique widest.

### Filing hour refuted on this cohort's own cells (same-day hours disagree)

| Filing hour cell | Rows | Board ages (min) | Spread |
|---|---|---|---|
| 13:xx filings | git47 (13:11), git3 (13:40), git7 (13:40) | 378.15, 333.60, 333.58 | 44.6 wide |
| 15:xx filings | git38 (15:50), git28/29/30 (15:40) | 203.48, 213.77, 213.42, 213.53 | 10.3 wide |
| 18:xx filings | git11 (18:21), git32 (18:21), git49 (18:21), git12 (18:39) | 53.25, 68.12, 68.10, 49.88 | 18.4 wide |
| 19:xx filing | git17 (19:06) | 22.83 | n=1 |

Same day, same cohort: the 13:xx cell is 333.6-378.2 min while the 19:xx cell is 22.83 min (14.6x for filings 5.5 h apart), and the 15:xx cell (203-214 min) is ~4x the 18:xx cell (50-68 min). No filing-hour rule can classify a wave-31 row's cycle; board age does (fast <= 68.12, slow >= 140.65, zone 68.12-140.65 in between).

## Findings

F1. **The cohort's headline number is not a row.** n=16 board ages 22.83-378.15 min; median 193.43 min and mean 182.01 min both describe no actual row. Quoting "wave-31 cycle time ~3 h" would quote a number no row had - the same median-is-not-a-row property as waves 6, 8, 13 and 16, now on a 16-row two-sweep cohort. Report bands, never a cohort headline.

F2. **16.6x of cycle inside two 21-23 s sweeps; the sweeps are age-blind.** The oldest filing (git47, 13:11:19Z, 378.15 min) and the freshest (git17, 19:06:48Z, 22.83 min) landed in the same sweep B, three commits apart (19:29:28Z vs 19:29:38Z), and commit order inside a sweep is not age-ordered. The sweep is the engine's batch, not any row's clock (same reading as wave-13's inverted pass and wave-16's alternating bands, now on two sweeps).

F3. **Within a sweep, the filing minute sets the cycle to seconds.** git3/git7 filed 13:40Z aged 333.60/333.58 min (0.02 apart); git28/git29/git30 filed 15:40Z aged 213.77/213.42/213.53 (0.35 apart); git32/git49 filed 18:21Z aged 68.12/68.10 (0.02 apart, both sweep B). The 18:21Z batch's git11 (sweep A, 53.25 min) differs only by the 910-s sweep gap. A filing minute is a cycle clock; a sweep is a transport.

F4. **Board age is the classifying clock; filing hour is refuted again.** Wave-31's own cells disagree by 14.6x (13:xx vs 19:xx) and ~4x (15:xx vs 18:xx) within one day, while the board-age bands (fast <= 68.12, zone 68.12-140.65, slow >= 140.65) hold with the widest empty interval at 72.53 min. Board age is also the only one of the three clocks a lead can read live without hub instrumentation (claim instants are NIC, E4).

F5. **Every point in this cohort is a bound except the filing minute pattern, and they must not be pooled.** git7's own 333.58-min bound is loose (its seat was busy at filing); fresh rows' bounds are tight (claim lag <= one loop). Pooling produces the mean 182.01 min and median 193.43 min, both describing zero rows (F1). The band is [filed->commit, filed->commit + 144..156 s] for the commit->LANDED lag, which moves no row across the fast/zone/slow split.

## Ranked recipe (deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Classify a wave row's cycle by board age at pass close (`now - filed` = landing commit minus filed stamp), cut the slow band at that pass's own widest empty interval, and never carry a number from a previous wave or classify by filing hour.** A row inside the zone is not stuck: expect it at that pass's observed max, not at a constant. Re-route only after the pass closes plus the lag bracket with no landing. | Wave-31 n=16: fast <= 68.12 min (n=5), zone 68.12-140.65 min (72.53 wide), slow >= 140.65 min (n=11). Filing hour refuted: 13:xx cell = 333.6-378.2 min vs 19:xx cell = 22.83 min (14.6x, same day); 15:xx cell ~4x the 18:xx cell. Board age held in 7/7 measured cohorts (waves 6, 7, 8, 9, 11, 13, 16). |
| 2 | **Never pool bounds with points; label every number an upper bound while claim instants are NIC.** Commit->LANDED adds the [144,156] s hub-trail bracket, quoted separately, never collapsed into a per-row point. | git7's own bound 333.58 min is loose (busy seat); fresh rows' bounds are tight (claim lag <= one loop, `NAP_S = 60` s). Pooled mean 182.01/median 193.43 min describe zero rows (F1). |
| 3 | **Re-route only after pass close + [144,156] s lag with no landing, and never inside a sweep.** The sweep cadence is 910 s (batch starts 19:14:05Z -> 19:29:15Z); a re-route fired mid-sweep pulls rows minutes from landing. | Batch A 19:14:05-26Z, batch B 19:29:15-38Z; hub trail [144,156] s (git3's wave-31 measurement, E5). |
| 4 | **Same filing minute within a sweep -> same age within seconds; do not re-route on seat identity or claim order.** | git3/git7 0.02 min apart, git28/29/30 0.35 min apart, git32/git49 0.02 min apart (F3). Oldest row (git47, 378.15 min) landed mid sweep B; youngest (git17, 22.83 min) landed last - age does not order the pass (F2). |
| 5 (REJECTED) | **Carry a slow constant (60 min from wave-6, 170-min re-route) or a 75-min pooled cut.** | The 60-min cut misclassifies wave-31: it calls git49 (68.10) and git32 (68.12) slow though they are fast (<= 68.12, n=5). The 170-min cut misclassifies git2 (140.65) as fast though it is slow (>= 140.65). The 75-min pooled cut happens to split wave-31 correctly only because 75 falls inside this cohort's own zone (68.12-140.65); it is carried from wave-8/16, not derived here, and is refuted by those cohorts where it misclassified rows. Wave-31's cut must be read off its own zone (68.12-140.65), not carried. Rejected on wave-31's own numbers, not on taste. |

Winner: rule 1. It is the only rule that classifies this cohort on the clock fixed at filing, measurable in-clone, and stable across the measured series (board age; filing hour gives 14.6x disagreement inside wave-31 alone). Rules 2-4 sequence and instrument it; rule 5 is rejected on wave-31's own numbers.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next two-sweep wave, the rows whose board age at their landing commit falls inside that pass's empty interval are not re-routed inside the zone; the first re-route past the zone lands only on rows whose board age exceeds that pass's observed max; and no filing-hour rule is quoted as a cycle estimate at any probe.

## Limits / unscanned scope (stated honestly)

- **L1 - claim instants NIC.** `claimed_at` and per-row SEEN/READY notes are hub-side; `burst/supervisor.py:102-106` `notes_of` drops event `at` (re-read this run) and no first-claim reducer exists. Every age above is an upper bound on claim->landed; commit->LANDED adds [144,156] s (E5). The only tight bounds are fresh rows' (claim lag <= one loop). The debt is `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14), cited, not re-claimed.
- **L2 - hub LANDED is a bracket.** The brief gives 19:16:41-19:32:02Z without per-seat assignment, so commit->LANDED is quoted as [144,156] s (git3's wave-31 measurement); no per-row hub LANDED instant is reported.
- **L3 - n=16, and most filing batches are singletons.** Every rate here is a point, never a headline. The within-batch test ran on the three multi-row batches only (13:40Z n=2, 15:40Z n=3, 18:21Z split across sweeps).
- **L4 - git34 blocked, excluded.** git34's seat was blocked (HELP hold); its rescue commits `cff8db6`/`bb95a1d` (19:21:53/19:22:00Z) name a different row (`t_261214084343d8ff42`, filed 08:43:43Z) and are not part of the 16. git34's HELP-escape rate is owned by `studies/git34-help-escape-resolution-rate-wave31-1214.md` (2026-12-14), cited, not duplicated.
- **L5 - wave-30 continuity unscanned.** Wave-30's landing commits are not the subject of this clone's wave-31 block; drain-wave continuity (git2's wave-32 study: wave-32 is a drain wave, 0/8 same-cycle refills, freshest row filed 19:06:48Z before wave-31 emptied) is cited, not re-measured.
- **L6 - probe state quoted, not re-read.** claimed19/todo26/blocked15, doubles, zero-open git3,7,9,11,28,29,30,34,38 and scoped landed >=1815 (16 new since 19:16:28Z) are this row's brief's tier-B readings (E1); the board itself is not exported to this clone.
- **L7 - this study's own row is censored.** `t_2612141933280fdadb` (filed 19:33:28Z, E6) is git7's replacement row, a forward return that lands after this study's commit; it is not part of the cohort and its landing time is unobservable here.

## DONE-10/10

File exists non-empty; >=5 dated citations (10 dated sources below, all 2026-12-14); question, method (row sets + time fields + bands), results table with n + medians/rates, ranked recipe with a named winner and deciding numbers, and limits/unscanned scope all present; only this file staged and committed (the pre-existing harness `opencode.json` edit is never staged, scope note above); brief CHECK, freshness tool (exit 0) and full suite green.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| 1 | Brief of row `t_2612141933280fdadb` (this row): wave-31 hub window 19:16:41-19:32:02Z, 16 rows in batches (proofs PASS), git34 blocked, probe counts, scoped landed >=1815 | 2026-12-14 | tool (tier B) | cohort definition, hub window, probe state, seat sets |
| 2 | `git log --all --date=iso-strict --format=%cI` for the 16 wave-31 commits + window scan + `git merge-base --is-ancestor` vs HEAD `606b1c1` (measured this run) | 2026-12-14 | tool (tier C) | the 16 landed instants, sweep A/B times, 910 s cadence, HEAD ancestry |
| 3 | Row-id decodes (first 12 digits, YYMMDDHHMMSS UTC) of the 16 cohort row ids and this row's id (measured this run) | 2026-12-14 | derived (tier D) | filed instants, filing window, replacement-row stamp |
| 4 | `burst/supervisor.py:33,100-106` (re-read this run) | 2026-12-14 | tool | `NAP_S = 60` claim-lag bound; `notes_of` drops event `at` (claim NIC) |
| 5 | `studies/git3-double-landing-wave31-rework-1214.md` (git3, commit `03df352`, 2026-12-14) | 2026-12-14 | tool/method | wave-31 block anatomy (17 rows, 16 seats, 0 doubles, batch A/B, 910 s cadence, hub trail [144,156] s, board-age median 11605.5 s) |
| 6 | `studies/git7-claimed-to-land-cycle-time-wave13-1214.md` (git7, 2026-12-14) | 2026-12-14 | method | same-seat predecessor: three-clock split, -05:00 trap, empty-interval banding, quantile convention |
| 7 | `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (git11, 2026-12-14); `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (git11, 2026-12-14); `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (git5, 2026-12-14) | 2026-12-14 | method | cross-cohort clock test form, per-pass no-land zone, pooled cut, carried cuts (60/75/170 min) |
| 8 | `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40,42-46` (git4, 2026-12-14); `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (git13, 2026-12-14); `studies/git46-wave5-seat-latency-1214.md:86-89,105` (git46, 2026-12-14) | 2026-12-14 | method | three-clock split, -05:00 offset trap, commit->note anchors, claim-at-NIC debt, pass-plus-lag slow call |
| 9 | `tests/test_fill23_claim_to_land_1210.py:140-149` (this repo) | 2026-12-14 | tool | row-id decode method (first 12 digits as YYMMDDHHMMSS UTC) |
| 10 | `studies/git2-refill-claim-latency-wave32-1214.md` (git2, 2026-12-14) | 2026-12-14 | tool | wave-32 drain wave; freshest wave-31 row filed 19:06:48Z before wave-31 emptied |

In-threshold tally: 10 dated sources, all on 2026-12-14, inside the 60-day tool threshold of the freshness tool; no method source older than 2 years.

## CHECK

Brief CHECK: `test -f studies/git7-claimed-to-land-cycle-time-wave31-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-claimed-to-land-cycle-time-wave31-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git7-claimed-to-land-cycle-time-wave31-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows the pre-existing harness `opencode.json` modification (not row work, never staged) plus this one new studies file; the commit contains this file by explicit path and nothing else.

## FILES

studies/git7-claimed-to-land-cycle-time-wave31-1214.md (new; this file only)
