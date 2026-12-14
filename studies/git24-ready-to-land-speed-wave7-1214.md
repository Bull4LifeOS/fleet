# SL-GOAL study: git24 ready-to-land speed wave7 - READY->LAND speed on the wave-7 cohort (15 rows, 14 seats, one 47 s pass)

Slug: `git24-ready-to-land-speed-wave7-1214` · Seat: git24 · Row: `t_2612141213522ba007` (SL-GOAL fill23, cycle396) ·
Study date: 2026-12-14 · Cohort: the wave-7 landings — 15 rows by 14 seats (git2,5,6x2,8,9,15,17,21,23,24,26,30,41,50),
git commits 2026-12-14T11:58:01Z-11:58:48Z, relayed hub LANDED window 12:01:09Z-12:01:43Z, probe 2026-12-14T12:01:43Z-12:16:44Z (bracketed) ·
Scoped landed >=1715 (15 new since the 2026-12-14T11:52:33Z BASE).

FILES: studies/git24-ready-to-land-speed-wave7-1214.md (new, this study only)

## STUDY note (FIRST-GO, 5 parts, written before the first body line; this row edits no code)

- **ASKS:** For the wave-7 cohort, how fast is READY->LAND: what do the *provable* bounds say per row (no fabricated
  median), how many rows are provably inside the 30-min READY-wait threshold (`superleader/fleet_waiting.py:78-84`,
  `superleader/status.py:429-462`), how many rows still sit in READY at the probe, and which single rule stops a
  leader mis-flagging a normal pass wait as a slow READY row? Deliverable: one new file, this study; no code, no
  other study, no engine/bot edits, no cap added (C10/C11).
- **BEST:** Reuse-after-audit, gap-only. Predecessors for this exact facet:
  `studies/git26-ready-to-land-speed-wave6-1214.md` (2026-12-14, wave-6, n=13): bounds-only discipline because per-row
  READY stamps are NIC, the pass-scheduled framing, the 30-min threshold. Gap owned here: nobody has read READY->LAND
  for the wave-7 cohort — the *first cohort that resolves in one single 47 s pass* — and nobody has converted the
  git committer clock plus row-id filing decodes into a **provable per-row fast band** (8/15 rows provably under the
  threshold with zero hub data, versus wave-6's 0/13). Claim->LANDED is git12's facet (`studies/git12-claimed-to-land-cycle-time-wave7-1214.md`,
  2026-12-14); filed->LANDED there is my per-row upper bound, cited not duplicated. Blocked-seat recovery is
  git16's facet; my row is "blocked seat; study only" — the HELP original stands cited, never edited.
- **DATA:** Tier B (this row's brief, 2026-12-14): 15 rows landed git 2026-12-14T12:01:09-43Z; seats git2,5,6x2,8,9,15,17,21,23,24,26,30,41,50;
  incl. 8 fill18 rows; proofs PASS sampled git50 `a05660b`; probe claimed35/todo3/blocked12; blocked-12
  git1,2,10,13,14,16,19,21,24,27,42 (cite, do not edit); zero-open includes git24; scoped landed >=1715 since 11:52:33Z BASE.
  Tier M (measured this run, this checkout, stdlib `datetime`): `git log --all --first-parent` committer times `%cI`
  converted to UTC (offset -05:00, an unconverted reading is 5 h wrong): 15 commits 11:58:01Z-11:58:48Z, shas
  `23bcb00`...`9634ba6`, one per seat except git6 twice (`9ce9007`, `02c982e`); every seat on the brief's list has
  exactly one landing and git50's short sha matches the sampled proof. Tier D: filing stamps decoded from row ids
  (first 12 digits YYMMDDHHMMSS UTC, method of `studies/git32-pulse-claim-lag-1214.md:29-34`, 2026-12-14).
  NIC (not in clone): every row's `claimed_at` / READY / LANDED note epoch — `burst/supervisor.py:102-106`
  `notes_of` drops event `at`, and no board export exists here; the probe instant is only bracketed
  12:01:43Z <= t < 12:16:44Z (wave-8 probe 12:16:44Z, `studies/git21-help-escape-resolution-rate-wave7-1214.md`, 2026-12-14).
- **PLAN:** (1) verify the wave-7 commit burst against the brief's seat list and the git50 sha (stand-down: slug free,
  no prior wave-7 READY->LAND file); (2) decode filing stamps and recompute filed->LAND per row; (3) bound
  READY->LAND per row by the chain filed <= claimed <= READY <= LAND; (4) band by provability against the 1800 s
  READY-wait threshold; (5) count rows in READY at the bracketed probe; (6) measure pass shape (span, offsets,
  hub lag) and contrast the wave-6 predecessor cohort, never pooling its numbers; (7) rank leader rules with
  deciding numbers; (8) limits; (9) checker runs the brief CHECK, the freshness check and the full suite before close.
- **DONE-10/10:** file exists non-empty; >=5 dated citations; results tables carry n and medians/rates or stated
  bounds with the proof chain; ranked recipe names a winner with deciding numbers; limits/unscanned scope stated;
  `git status --porcelain` shows only this file added (the round-1 FIX's GATES.md edit is verified absent; the
  pre-existing harness `opencode.json` edit is restored after commit and never staged); `python3 -m pytest -q` green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in
this clone (verified 2026-12-14), so the house substitute is this embedded STUDY note plus the brief CHECK and
`tools/study_freshness_check.py`; no door pass is claimed.

## Question

The wave-7 cohort emptied 14 seats: 15 rows landed by git commits inside one 47 s window (11:58:01Z `23bcb00` to
11:58:48Z `9634ba6`; hub LANDED notes 12:01:09Z-12:01:43Z), then the fill23 cycle396 rows (this study one of them)
were filed 12:13:4xZ. How fast is READY->LAND for those 15 rows — which rows are *provably* inside the 30-min
READY-wait threshold, which are bounded-only, and how many rows sat in READY at the probe? From that: when is a
READY->LAND "slow" verdict earned, and when is it a normal pass wait the kit must not alarm on?

READY->LAND must not be conflated with filed->LANDED (git12's facet) or with the sweep instant: filed <= claimed
<= READY <= LAND, so filed->LANDed is an *upper bound* on READY->LAND whose slack is the agent claim lag and the
builder's push lag, and the shortest possible READY->LAND is 0.

## Method

Row sets (all times UTC, recomputed this run with stdlib `datetime` from `git log --all --first-parent`):

- **Wave-7 cohort (primary, n=15 rows, 14 seats):** commit-complete for the 11:58:01Z-11:58:48Z window; the seat
  list matches the brief exactly (git6 twice); the LANDED-note window is relayed in the brief (tier B) and quoted,
  never recomputed.
- **Wave-6 predecessor (context only, never pooled):** 13 seats, landings 2026-12-14T10:46Z-11:15Z, probe 11:17Z
  (`studies/git26-ready-to-land-speed-wave6-1214.md`, row `t_26121411344015f7f8`, 2026-12-14).
- **2026-12-10 READY window study (method ancestor):** 21 lands in a 151 s burst with published READY-note windows,
  W support [864 s, 2874 s] (`studies/ready-to-landed-latency-1210.md`, row `t_261210235736fb4ced`, 2026-12-10).

Time fields:

- **t(LAND), tier M:** the row's landing git commit (committer `%cI`, offset -05:00 converted). Tier-M facts: 15
  commits, 47 s span, shas `23bcb00`,`423cf9b`,`a05660b`,`f7e85c2`,`9ce9007`,`dbbd9a9`,`664e676`,`e223182`,`5b9d886`,
  `547a293`,`02c982e`,`4c23860`,`d5c86de`,`06362ae`,`9634ba6`.
- **t(filed), tier D:** row-id decode (first 12 digits YYMMDDHHMMSS UTC).
- **t(READY), tier NIC:** hub-only; `notes_of` drops event `at` (`burst/supervisor.py:102-106`); no per-row READY->LAND
  pair exists in this clone, so no delta is point-valued — bounds only.
- **t(probe), tier B bracket:** 12:01:43Z <= t < 12:16:44Z (wave-8 probe).

Bands (performance for READY->LAND, decided by *provability*, not by assumed speed):

- **Provably fast:** READY->LAND upper bound (filed->LAND) < 1800 s, the READY-wait threshold
  (`superleader/fleet_waiting.py:78-84` `waiting(rows, now, min_minutes=30)` strictly-more-than;
  `superleader/status.py:429-462` `report(..., ready_wait_min=30)`).
- **Bounded-only:** upper bound >= 1800 s — the true delta lies in [0, bound]; no rate claimed.
- **Waiting at probe:** newest note READY with age > threshold at t(probe); here countable at wave level only.
- **Pass (tier M):** the maximal run of landing commits (wave-7: all 15, gaps 1-10 s, median 2 s).

## Results

### Per-row table (wave-7 cohort, n=15; READY->LAND is bounded, never point-valued)

| # | Seat | Row id | Filed (D, UTC) | Landed commit (M, UTC) | Pass offset (s) | READY->LAND upper bound = filed->LAND (min) | Band |
|---:|---|---|---|---|---:|---:|---|
| 1 | git9 | t_26121409233367b5c8 | 09:23:33 | 11:58:01 | 0 | 154.47 | bounded-only |
| 2 | git41 | t_2612141022289f38e1 | 10:22:28 | 11:58:04 | 3 | 95.60 | bounded-only |
| 3 | git50 | t_261214113449509e6b | 11:34:49 | 11:58:05 | 4 | 23.27 | provably fast |
| 4 | git5 | t_2612141134295e4e91 | 11:34:29 | 11:58:15 | 14 | 23.77 | provably fast |
| 5 | git6 | t_261214091939141a65 | 09:19:39 | 11:58:17 | 16 | 158.63 | bounded-only |
| 6 | git2 | t_261214113428799680 | 11:34:28 | 11:58:27 | 26 | 23.98 | provably fast |
| 7 | git15 | t_2612140843380624d6 | 08:43:38 | 11:58:29 | 28 | 194.85 | bounded-only |
| 8 | git30 | t_26121411344549c20c | 11:34:45 | 11:58:31 | 30 | 23.77 | provably fast |
| 9 | git17 | t_26121408240197b49c | 08:24:01 | 11:58:33 | 32 | 214.53 | bounded-only |
| 10 | git26 | t_26121411344015f7f8 | 11:34:40 | 11:58:35 | 34 | 23.92 | provably fast |
| 11 | git6 | t_261214092333d1b88a | 09:23:33 | 11:58:37 | 36 | 155.07 | bounded-only |
| 12 | git21 | t_261214113431eb534f | 11:34:31 | 11:58:39 | 38 | 24.13 | provably fast |
| 13 | git23 | t_261214113434658719 | 11:34:34 | 11:58:42 | 41 | 24.13 | provably fast |
| 14 | git8 | t_261214091943e44c84 | 09:19:43 | 11:58:45 | 44 | 159.03 | bounded-only |
| 15 | git24 | t_26121411343729bf0d | 11:34:37 | 11:58:48 | 47 | 24.18 | provably fast |

Band totals: provably fast 8/15 (53.3%), bounded-only 7/15 (46.7%), waiting-at-probe 0/15. The bands equal the
filing cohorts (verified against `studies/git12-claimed-to-land-cycle-time-wave7-1214.md`, 2026-12-14): the 8 fill18
cycle394 rows filed 11:34:28Z-11:34:49Z, the 7 carried rows filed 08:24:01Z-10:22:28Z; the empty interval between the
band upper bounds is 71.42 min (24.18 -> 95.60 min), so no row sits near the threshold edge.

### Distribution of the provable bounds (n=15 rows)

| Measure | n | Min (min) | Median (min) | Max (min) | vs 30-min threshold |
|---|---:|---:|---:|---:|---|
| READY->LAND upper bound (all) | 15 | 23.27 | 95.60 | 214.53 | bimodal; median describes no row |
| Provably fast (fresh band) | 8 | 23.27 | 23.95 | 24.18 | all 8 under 1800 s with proof |
| Bounded-only (carried band) | 7 | 95.60 | 158.63 | 214.53 | all 7 upper bounds over 1800 s; true delta in [0, bound] |

The upper bound for every row is filed->LAND (proof chain filed <= claimed <= READY <= LAND), so the fresh band is
not "expected fast" but *proven* fast: 8 of 15 rows have READY->LAND < 24.18 min < 30 min with zero hub data. The
carried band's upper bounds (95.60-214.53 min) are the same numbers git12 reports for filed->commit; they bound my
facet from above only, and the true READY->LANDS for those 7 rows are unscanned.

### Pass shape and probe state (tier M/B)

| Measure | Value (UTC, 2026-12-14) |
|---|---|
| First / last landing commit | 11:58:01Z `23bcb00` / 11:58:48Z `9634ba6` |
| Pass span (15 commits) | 47 s |
| Pass offsets (s, ordered) | 0,3,4,14,16,26,28,30,32,34,36,38,41,44,47 |
| Median / max inter-landing gap | 2 s / 10 s |
| Hub LANDED window (relayed, tier B) | 12:01:09Z-12:01:43Z (34 s) |
| Commit -> hub window lag | 188 s (first), 175 s (last) — inside the 115-226 s note anchor of `studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14 |
| Probe bracket (tier B) | 12:01:43Z <= t < 12:16:44Z |
| Rows still in READY at probe | 0/15 (probe's lower bound is the last LANDED window edge) |

### Predecessor cohorts (dated, cited, never pooled into wave-7 numbers)

| Cohort (dated) | n | Resolution shape | Provably fast under 30 min | READY pairs in clone |
|---|---:|---|---|---|
| 2026-12-10 wave (`ready-to-landed-latency-1210.md`, 2026-12-10) | 21 lands | 151 s burst; READY windows published | bounds only: W in [864 s, 2874 s] | aggregate windows, no per-row pairs |
| Wave-6, 2026-12-14 (`git26-ready-to-land-speed-wave6-1214.md`, row `t_26121411344015f7f8`) | 13 | 29 min window, ~2 passes | 0/13 (bounds 0-31 min, all censored) | NIC 13/13 |
| **Wave-7, 2026-12-14 (this study)** | **15** | **one 47 s pass** | **8/15 proven (upper bound <= 24.18 min)** | **NIC 15/15 (confirmed by `studies/git23-verdict-wave7-ordering-1214.md`, 2026-12-14)** |

Wave-7 is the first cohort where a READY-speed verdict is *provable per row* without hub data: wave-6's 29-min
window straddled pass boundaries and proved nothing; wave-7's single pass bounds the whole cohort at once.

## Findings

F1. **Wave-7 resolves in one pass, so READY->LAND is pass-scheduled for all 15 rows.** 15 landing commits inside
47 s (median gap 2 s, max 10 s): the pass, not the seat, is the release unit. Every READY->LAND is (pass wait) +
(in-pass offset 0-47 s), so no row's READY->LAND requires a second pass.

F2. **8 of 15 rows are provably fast with zero hub data.** The proof chain filed <= claimed <= READY <= LAND plus
the tier-M commit and tier-D filing stamps bounds those rows at <= 24.18 min, under the 1800 s READY-wait
threshold: 8/15 = 53.3% proven fast, fresh-band spread 0.92 min (23.27-24.18), wave-6 proved 0/13 on the same facet
(`studies/git26-ready-to-land-speed-wave6-1214.md`, 2026-12-14).

F3. **7 of 15 rows are bounded-only; no rate is claimed for them.** Their READY->LANDS live in [0, filed->LAND] with
upper bounds 95.60-214.53 min; a builder may have pushed READY minutes before the pass, so the true deltas are
unscanned. Bounds discipline of `studies/ready-to-landed-latency-1210.md` (2026-12-10): state the support, never a
fabricated median.

F4. **At the probe, the READY queue is empty: 0/15 rows waiting.** The probe's lower bound (12:01:43Z) equals the
last LANDED window edge, so every cohort row had already landed; a single-pass wave empties its own READY queue at
its own probe. A nonzero READY-waiting count at a wave's probe is therefore a wave-level signal, not a seat-speed
signal — wave-6's probe at 11:17Z also sat 2 min after its last LAND.

F5. **Inside a single-pass wave the 30-min threshold cannot mis-flag a fast row.** The threshold is strictly-more-than
30 min on the newest READY note (`superleader/fleet_waiting.py:78-84`, `superleader/status.py:429-462`); since the
pass resolves in 47 s and 8/15 rows are proven under 24.18 min, any row flagged at a wave-7-style probe has a READY
that predates the wave (carried band), never a fast row. Deciding numbers: threshold 1800 s; pass span 47 s; proven
fast bound 24.18 min.

F6. **In-pass position carries no READY information.** The pass offsets are uncorrelated with filing order: the
oldest row (git17, filed 08:24:01Z) landed at offset 32 s (9th of 15) and the newest (git24, filed 11:34:37Z) landed
last at 47 s; git12's independent Spearman rho of filing order vs landing order is +0.101 (n=15,
`studies/git12-claimed-to-land-cycle-time-wave7-1214.md`, 2026-12-14). READY->LAND speed cannot be read off the
landing order.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read READY->LANDS speed as pass-scheduled bounds, never as per-row stamps: a wave that lands in one pass (wave-7: 15 commits, 47 s, median gap 2 s) resolves every READY inside that pass; rows filed in the pre-sweep refill batch are provably fast (<= 24.18 min, 8/15) and only carried rows (upper bounds 95.60-214.53 min) can cross the threshold. Action: flag a READY row only when its age crosses 30 min AND the next pass has already run with no land; inside a single-pass wave expect the probe's READY queue to be 0.** | Threshold 1800 s strictly-more-than (`superleader/fleet_waiting.py:78-84`); pass span 47 s; proven fast bound 24.18 min (n=8, spread 0.92 min); carried upper bounds 95.60-214.53 min (n=7); 0/15 waiting at probe; wave-6 proved 0/13. |
| 2 | **Report the facet as three counts — provably fast / bounded-only / waiting-at-probe — with the proof chain named, never a point median.** | 8/15 provably fast with the chain filed <= claimed <= READY <= LAND; 7/15 bounded-only; 0/15 at probe; READY stamps NIC (`burst/supervisor.py:102-106` drops `at`). |
| 3 | **Keep the 30-min READY-wait rule exactly as it is: it is the right discriminator and it is not this study's to change.** | Code: `superleader/fleet_waiting.py:78-84` `min_minutes=30` strictly-more-than, default fallback on bad input; `superleader/status.py:429-462` `ready_wait_min=30`; tests `tests/test_fleet_waiting.py` and `tests/test_fleet_waiting_edge.py`. No new cap (C10/C11). |
| 4 | **Use the filing cohort as the speed predictor before any READY stamp exists (git12's law, reused here as the band boundary).** | Fresh n=8 filed 11:34:28-49Z vs carried n=7 filed 08:24:01-10:22:28Z; empty interval 71.42 min (24.18-95.60); wave-6 fresh band 20.93-25.2 min (n=5, `studies/git5-claimed-to-land-cycle-time-wave6-1214.md`, 2026-12-14). |
| 5 (REJECTED) | **Flag from in-pass landing order or offset.** | Offsets uncorrelated with filing order; oldest row at 32 s (9th), newest at 47 s (15th); rho +0.101 (n=15, git12). Pass position is a release, not a speed. |
| 6 (REJECTED) | **Publish a per-row READY->LAND median from the bounds' midpoints.** | True pairs NIC 15/15; any midpoint would be invented (bounds discipline, `studies/ready-to-landed-latency-1210.md`, 2026-12-10). |

Winner: rule 1. It is the only rule that both fits the single-pass wave (47 s spans the whole cohort) and keeps the
30-min threshold from false alarms, it needs no data beyond what the clone proves, and it converts wave-6's
"bounds only, 0/13 provable" into "8/15 provably fast" on the same facet. Rules 2-4 are its reporting and
prediction companions; 5-6 are rejected on this cohort's numbers.

Measurable check for a follow-up row (DONE WHEN): at the next single-pass wave, every row filed in its pre-sweep
refill batch lands with a READY->LAND upper bound under 30 min, the probe's READY-waiting count is 0, and no flag
fires for a row that lands in that same pass.

## Limits / unscanned scope (stated honestly)

- Per-row READY note epochs are NIC in this clone (`burst/supervisor.py:102-106` drops event `at`; no board export
  here). All 15 READY->LANDS deltas are bounded, never point-valued; the carried band (7 rows) could be faster than
  its upper bounds by an unknown builder push lag, and its rate is unscanned.
- Landing times are git commits, not LANDED notes. The 115-226 s commit->note anchor is anchored on n=2 rows outside
  this cohort (`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14); per-row note lags inside wave-7 are
  unscanned, so note-anchored values would be brackets and are not used in the bands.
- The hub LANDED window 12:01:09Z-12:01:43Z is relayed in the brief (tier B) and quoted; per-row flip instants are
  unscanned. The probe instant is only bracketed 12:01:43Z <= t < 12:16:44Z; the 0/15 waiting count holds across the
  whole bracket because the bracket's lower bound is the last LANDED edge.
- The cohort is reconstructed from git: commit-complete for the 11:58:01Z-11:58:48Z window, verified seat-by-seat
  against the brief's list and the git50 sampled sha `a05660b`. A row claimed in the wave that never landed by the
  probe would be invisible; non-git seats and later re-claims per seat are unscanned.
- The blocked-12 HELP rows (git1,2,10,13,14,16,19,21,24,27,42) are cited as boundary only and never edited; this row
  is study-only. git2, git21 and git24 appear in the cohort as landed study rows while their blocked originals stand
  cited, not recounted.
- Single wave, single date (2026-12-14). Band edges (24.18 / 95.60 min), the 71.42 min empty interval and the 214.53
  min carried max are this cohort's observation; the law must be re-read per sweep, never carried as constant.
- Sibling overlap, bounded: git12 owns filed/claimed->LANDED cycle time, git23 owns verdict ordering (and confirms
  READY->LANDED NIC 0/15), git26 owns the wave-6 predecessor of this facet, git16/git21 own blocked-seat recovery and
  HELP escape, git15/git17 own claim age and verdict timing — cited here, not duplicated; their tier-M numbers
  supersede relayed parts.
- This fill's own rows (fill23 cycle396, filed 12:13:4xZ, this study among them) land in later sweeps and are not
  part of the wave-7 cohort.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_2612141213522ba007` (15 rows landed git 2026-12-14T12:01:09-43Z; seats git2,5,6x2,8,9,15,17,21,23,24,26,30,41,50; 8 fill18 rows; proof git50 `a05660b`; probe claimed35/todo3/blocked12; blocked-12; zero-open; scoped landed >=1715 since 11:52:33Z BASE) | 2026-12-14 | B | Cohort seats, hub window, probe state, proof sample |
| S2 | `git log --all --first-parent` committer times (`%cI` -> UTC) and subjects in this checkout; 15 wave-7 commits 11:58:01Z-11:58:48Z (`23bcb00`...`9634ba6`), measured this run | 2026-12-14 | M | Land instants, pass span/offsets/gaps, filed->LAND recomputation |
| S3 | Row-id filing decode (first 12 digits YYMMDDHHMMSS UTC) for the 15 wave-7 row ids; method `studies/git32-pulse-claim-lag-1214.md:29-34` | 2026-12-14 | D | Filing stamps, per-row upper bounds |
| S4 | `studies/git12-claimed-to-land-cycle-time-wave7-1214.md`, row `t_2612141213408b3191` | 2026-12-14 | M | Independent cohort reconstruction, band boundaries, empty interval 71.42 min, rho +0.101, note anchor 115-226 s |
| S5 | `studies/git26-ready-to-land-speed-wave6-1214.md`, row `t_26121411344015f7f8` | 2026-12-14 | M | Wave-6 predecessor on this facet: bounds-only discipline, 0/13 provable, 30-min threshold reuse, hub lag 185-607 s |
| S6 | `superleader/fleet_waiting.py:78-84` (`waiting(..., min_minutes=30)`, strictly-more-than) and `superleader/status.py:429-462` (`report(..., ready_wait_min=30)`), last commit 2026-12-08 | 2026-12-08 | code | The 1800 s READY-wait threshold, unchanged by this study |
| S7 | `studies/ready-to-landed-latency-1210.md`, row `t_261210235736fb4ced` | 2026-12-10 | method | Bounds-only W discipline, [864 s, 2874 s] support n=21, no fabricated median |
| S8 | `studies/git23-verdict-wave7-ordering-1214.md`, row `t_261214121350674b10` | 2026-12-14 | M | Wave-7 pass shape read independently; READY->LANDED NIC 0/15 confirmed |
| S9 | `studies/git21-help-escape-resolution-rate-wave7-1214.md`, row `t_261214121349b39b52` | 2026-12-14 | B/M | Probe bracket 12:01:43Z <= t < 12:16:44Z (wave-8 probe 12:16:44Z) |
| S10 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), last commit 2026-12-12 | 2026-12-12 | code | Why per-row READY/claimed epochs are NIC |
| S11 | `tests/test_fleet_waiting.py` and `tests/test_fleet_waiting_edge.py` (default 30-min strictly-more-than wait), last commits 2026-12-06 / 2026-12-08 | 2026-12-06 | code | The threshold's regression tests; no rule changed here |

Dated tally: S1-S11 = 11 dated sources, 2026-12-06 to 2026-12-14, all inside the 60-day tool threshold at the
reference date; code ages 6-8 days.

## CHECK

Brief CHECK:
`test -f studies/git24-ready-to-land-speed-wave7-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-ready-to-land-speed-wave7-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git24-ready-to-land-speed-wave7-1214.md --today 2026-12-14`
(expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git24-ready-to-land-speed-wave7-1214.md` added — the round-1
FIX (stray `GATES.md` edit) is verified absent from this worktree before commit; the pre-existing harness
`opencode.json` edit is restored after commit and never staged.

## FILES

studies/git24-ready-to-land-speed-wave7-1214.md (new, this file only)