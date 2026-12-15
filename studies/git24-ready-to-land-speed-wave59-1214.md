# SL-GOAL study: git24 ready-to-land speed wave59 - wave-59 legs censored (0/1 landed since BASE at probe 2026-12-15T02:54Z, still 0/1 at HEAD 2026-12-15T03:44:05Z), predecessor pass 34 singleton bounded-only at 2188 s, cadence median 900.0 s (n=37)

Slug: `git24-ready-to-land-speed-wave59-1214` · Seat: git24 · Row: `t_261215025746462ff2` (SL-GOAL fill1, cycle480; filed 2026-12-15T02:57:46Z by row-id decode, tier D) ·
Study date: 2026-12-15 · Cohort: the wave-59 seat - git24 alone, zero-open at probe 2026-12-15T02:54Z, emptied by routing-out/lease-expiry with no git landing since BASE (tier B, this row's brief) ·
Probe at filing (tier B): claimed41/todo8/blocked15; doubles git1,2,9,10,13,14,16,19,21,27,34,40,42; zero-open exactly git24; blocked15 rows on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 - HELP originals, cite-do-not-edit; git24 is in that list and this row is study-only) · Scoped landed >=2009 (tier B).

FILES: studies/git24-ready-to-land-speed-wave59-1214.md (new, this study only)

## STUDY note (FIRST-GO, 5 parts, written before the first body line; this row edits no code)

DECIDED: no separate gates file - the brief allows only this one new study file, so the gates live in DONE-10/10 below and the CHECK section; an extra file would itself fail DONE WHEN 3 (in-tree precedent `studies/git13-blocked-seat-recovery-wave60-1214.md`, STUDY note, 2026-12-15).

- **ASKS:** For the wave-59 cohort the brief records as a single seat (git24) emptied by routing-out/lease-expiry
  with no git landing since BASE, zero-open at probe 2026-12-15T02:54Z (scoped landed >=2009), how fast is
  READY->LAND: which legs are measurable at all in this clone, is any row *provably* inside the 1800-s READY-wait
  threshold, what does the landing line's cadence (re-read to this clone's tip) say the leg's wait must be, and
  do my wave-50/wave-53/wave-55 predecessors' rules survive a one-seat censored cohort whose own legs have no
  landing train? Specifically: price wave-59 per seat as a censor, never a median; price its predecessor pass
  (the last landing of exactly this seat) on the commit clock; and test the winner rule ("flag only when age
  crosses 30 min AND the next measured pass has already run with no land") where four later passes ran with no
  git24 landing but the seat itself was routed out, not READY-waiting. Deliverable: one new file, this study; no
  code, no other study, no engine/bot edits, no cap added (C10/C11). This seat (git24, blocked at probe, study
  only) owns READY->LAND speed on wave-59 only.
- **BEST:** Reuse-after-audit, gap-only. Predecessors for this exact facet: immediate prior wave
  `studies/git24-ready-to-land-speed-wave55-1214.md` (2026-12-15, n=8, 8/8 provably fast margins 370-382 s, lag
  [109, 150] s, cadence median 901.0 s n=30, AND-next-pass winner) and
  `studies/git24-ready-to-land-speed-wave53-1214.md` (2026-12-15, n=8, 8/8, margins 56-67 s, lag [126, 157] s,
  cadence 900.0 s n=28) and `studies/git24-ready-to-land-speed-wave50-1214.md` (2026-12-15, n=10 seats censored
  10/10 by routing-out/lease-expiry, predecessor pass exactly the 10 seats 0/10 provable, cadence 901.5 s n=26 -
  the censoring form this wave reuses at n=1) and `studies/git24-ready-to-land-speed-wave45-1214.md`
  (2026-12-14, n=12, 1/12, lag [147, 240] s); bounds discipline of `studies/ready-to-landed-latency-1210.md`
  (2026-12-10, n=21, support [864 s, 2874 s], never a fabricated median) and the only two exact pairs
  (912 s, 397 s, 2026-12-11) of `studies/ready-verdict-latency-1212.md` (2026-12-12). Bracketing hub legs are
  owned by siblings, cited never re-derived as primary: `studies/git31-verdict-cluster-timing-wave57b-1214.md`
  (2026-12-15, wave-57 leg [148, 402] s) and `studies/git39-verdict-cluster-timing-wave60b-1214.md` (2026-12-15,
  wave-60 leg [147, 263] s); their scoped-floor hole is
  `studies/git14-help-escape-resolution-rate-wave60b-1214.md:109,164` (2026-12-15: 2008 + 25 = 2033 != >=2034,
  at least one intervening land). Gap owned here: nobody has read READY->LAND for wave-59; wave-59 is the first
  one-seat routing-censored cohort on this facet, its predecessor pass is a singleton (pass 34,
  2026-12-15T02:43:45Z, exactly git24), that singleton is also the only landing-form commit in-clone between
  the wave-57 and wave-60 batches (the +1 the floor hole needs), and cadence + bracketing lags must be re-read
  on this pass (median 900.0 s n=37; legs [148, 402] s / [147, 263] s) rather than wave-55's constants carried.
  Sibling facets on this cycle are cited, never re-derived.
- **DATA:** Tier B (this row's brief, 2026-12-15): git24 zero-open at probe 2026-12-15T02:54Z, emptied by
  routing-out/lease-expiry, no git landing since BASE (BASE instant not named); probe claimed41/todo8/blocked15;
  doubles git1,2,9,10,13,14,16,19,21,27,34,40,42; blocked15 rows/14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42
  HELP originals (cite, do not edit; git24 in that list, this row study-only); scoped landed >=2009. Tier M
  (measured this run, this checkout, stdlib `datetime`): HEAD = `main` tip `535812ec` committer
  2026-12-15T03:44:05Z (offset -05:00; an unconverted reading is 5 h wrong), 2724 HEAD commits, 2557 landing-form
  ancestors of HEAD; the landing line on HEAD ancestors 2026-12-14T18:13:21Z-2026-12-15T03:44:05Z (38 passes,
  332 landed rows, intervals n=37); passes 1-31 reproduce wave-55's table exactly (31 passes, 219 rows ending
  2026-12-15T01:59:00Z); passes 32-38 are new this run (25+25+1+25+15+15+7 = 113 rows); pass 34
  (2026-12-15T02:43:45Z, 1 row) is exactly git24; 0 commits in `--all` name wave59, wave58, cycle479 or cycle480;
  no git24 landing-form commit exists after `00e5b8f1` (2026-12-15T02:43:45Z) on HEAD. Tier D: filing stamps
  decoded from row ids (first 12 digits YYMMDDHHMMSS UTC; method
  `studies/git32-pulse-claim-lag-1214.md:29-34`, 2026-12-14); this row's own stamp 02:57:46Z (226 s after the
  probe). NIC: the wave-59 seat's READY/claimed instant, its LANDED hub instant (none - routed out), pass 34's
  hub window, the BASE instant - `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops
  event `at` (verified this run), no board export and no events/queue file in this worktree.
- **PLAN:** (1) stand-down: slug free, no prior wave-59 READY->LAND file, `tools/test_study_door.py` absent
  (house substitute = this note + brief CHECK + freshness tool); (2) verify the wave-59 cohort is censored two
  ways (brief tier B at probe, tier M through HEAD freeze: no git24 commit in passes 35-38); (3) identify the
  predecessor pass by exact seat match (pass 34 singleton git24, tier M); (4) price the predecessor row on
  filed->commit and band by provability against 1800 s; (5) re-read the landing-line cadence on HEAD ancestors
  extended past wave-55's tip, reproducing passes 1-31 exactly before trusting passes 32-38; (6) price the two
  bracketing hub legs (wave-57 pass 33, wave-60 pass 35) from sibling tier-B windows + tier-M trains, and
  reconcile the scoped floors 2008 -> 2009 -> 2034 against the in-clone commit count between batches;
  (7) overlap rates with the blocked/doubles lists; (8) rank the recipe with deciding numbers; (9) limits;
  (10) checker runs brief CHECK, freshness and the full suite.
- **DONE-10/10:** file exists with question, method (row sets + time fields + bands), results tables (n +
  medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope; >=5 dated
  citations; per-row values and cadence recomputed in-run from values published in this file; `git status
  --porcelain` shows only this file (the pre-existing harness `opencode.json` edit, present before this row's
  first edit, is restored before commit and never staged); brief CHECK, freshness check and full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in
this clone (`ls tools/` shows only `study_freshness_check.py`, verified 2026-12-15), so the house substitute is this
embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

The wave-59 refill emptied one seat without landing it: git24 came out zero-open by routing-out/lease-expiry,
with no git landing since BASE, at a probe reading claimed41/todo8/blocked15 and scoped landed >=2009 (tier B) -
and the last landing pass that seat flew was pass 34 at 2026-12-15T02:43:45Z (1 commit, git24 alone, tier M), 615 s
before the probe. **How fast was READY->LAND for the wave-59 cohort: which legs exist to measure, is any row
provably inside the 1800-s READY-wait threshold on the wave-59 clock or on its predecessor pass, what does the
landing line's cadence (re-read to 2026-12-15T03:44:05Z) say the leg's wait must be, and does the wave-53/55
winner rule - flag only when age crosses 30 min AND the next measured pass has already run with no land - survive
a one-seat cohort whose own leg is censored and whose seat was routed out rather than READY-waiting?**

READY->LAND must not be conflated with filed->LANDED or with either batch instant: filed <= claimed <= READY <=
LAND, so filed->commit is an *upper bound* on READY->commit whose slack is the queue wait, the claim lag and the
build time; the shortest possible READY->LAND is bounded below only by the commit->hub-note lag; and a seat
emptied by routing-out/lease-expiry has no LAND instant at all, so its READY->LAND leg is censored, not zero and
not slow. The wave-59 per-row pair is NIC in this clone (verified below), so this facet's wave-59 answer is a
censor statement, a predecessor-pass bracket, a floor reconciliation, and a cadence - never a median.

## Method

Row sets (all times UTC, recomputed this run with stdlib `datetime`; `TZ`-free reads are 5 h wrong, the -05:00
committer trap; 2724 commits on HEAD at tip `535812ec` 2026-12-15T03:44:05Z, which is also the `main` tip in this
clone, so the cadence universe is HEAD ancestors = `main` ancestors here):

- **Wave-59 cohort (primary, n=1 seat, 0 landed rows measurable):** the one seat the brief records as zero-open
  after routing-out/lease-expiry with no git landing since BASE - git24 (tier B). No other seat is zero-open at
  probe and no cohort row ids or hub window are given. Censoring is verified two ways this run: (a) tier B states
  no git landing since BASE for git24 at probe 2026-12-15T02:54Z; (b) tier M: 0 commits in `--all` name
  wave59/wave58/cycle480/cycle479, and no git24 landing-form commit exists on HEAD after predecessor `00e5b8f1`
  (2026-12-15T02:43:45Z) - git24 is absent from passes 35 (2026-12-15T02:58:55Z, n=25), 36 (03:13:53Z, n=15),
  37 (03:28:55Z, n=15) and 38 (03:43:52Z, n=7), so the seat is still landingless at the HEAD freeze
  2026-12-15T03:44:05Z. This row itself (`t_261215025746462ff2`, filed 2026-12-15T02:57:46Z) has not landed in
  this clone at write time (0 `--all` subjects name it as landed). Wave-59 ∩ blocked15 seats = {git24} (1/1,
  tier B lists it); wave-59 ∩ doubles = {} (0/1).
- **Predecessor pass (primary measurable, n=1 row):** pass 34 on HEAD, 2026-12-15T02:43:45Z, exactly git24 alone -
  `00e5b8f1` (git24, `t_261215020717ef3f15`, the wave-55 study row of `studies/git24-ready-to-land-speed-wave55-1214.md`,
  2026-12-15). No hub window for pass 34 exists in any brief in this clone, so its READY->LANDED-note leg is NIC;
  what is measurable is the commit clock (filed->commit) and the neighbouring passes on the filed clock. Pass 34
  is also, tier M, the only landing-form commit strictly between pass 33's end (2026-12-15T02:31:25Z) and pass 35's
  start (2026-12-15T02:58:55Z) - the singleton the scoped-floor reconciliation in Results prices.
- **Landing line (extended this run):** every commit ancestral to HEAD with the landing subject form
  "(burst agent gitN, row t_...)" in 2026-12-14T18:13:21Z-2026-12-15T03:44:05Z (38 passes, 332 landed rows).
  Passes 1-31 reproduce wave-55's published table exactly (same starts, sizes, spans and intervals; wave-55
  measured to tip `871754bc`, this run to `535812ec`, which contains that tip plus passes 32-38). Passes 32-38
  are new this run.
- **Comparison cohorts (dated, cited, never pooled):** my wave-7 (n=15, 2026-12-14, 8/15 provably fast), my
  wave-27 (n=8, 2026-12-14, 0/8), my wave-45 (n=12, 2026-12-14, 1/12), wave-49 (n=13, 2026-12-15, 5/13 provably
  fast), wave-50 (n=10 seats, 2026-12-15, censored 10/10; predecessor pass 26 on these seats' prior rows 0/10
  provable), wave-53 (n=8, 2026-12-15, 8/8 provably fast, margins 56-67 s), wave-55 (n=8, 2026-12-15, 8/8,
  margins 370-382 s), the bracketing landing batches wave-57 (n=25, hub 2026-12-15T02:33:53-02:35:56Z, tier B via
  git10/git31) and wave-60 (n=25, hub 2026-12-15T03:02:19-03:03:18Z, tier B via git13/git39) whose trains are
  passes 33 and 35 here, the 2026-12-10 wave (n=21, support [864 s, 2874 s]), ready-verdict-latency's two exact
  pairs (2026-12-11: 912 s and 397 s). Wave-57/wave-60 provably-fast counts are not computed here (sibling
  facets own those cohorts); only their train/hub lag brackets are priced, as brackets.

Time fields and their tiers (house mapping, kept):

- **t(commit), tier M:** the row's landing merge, committer `%cI` converted to UTC (offset -05:00).
- **t(LANDED hub note), tier B window where given, NIC for wave-59/pass 34:** wave-57's window
  2026-12-15T02:33:53-02:35:56Z and wave-60's 2026-12-15T03:02:19-03:03:18Z are tier B via sibling studies in
  this clone (lag brackets [148, 402] s and [147, 263] s, recomputed in Results from tier-M trains); no window
  exists for wave-59 or pass 34 in this clone, so no per-row lag is claimed there and no prior wave's bracket
  is carried as pass 34's own.
- **t(filed), tier D:** row-id decode, first 12 digits as YYMMDDHHMMSS UTC; exact to the second.
- **t(READY), tier NIC 1/1 wave-59 and 1/1 predecessor:** hub-only. `burst/supervisor.py:102-106`
  `notes_of` returns `{by, note}` and drops the event `at` even though the board keeps
  `[{'by','at','data':{'note'}}]` (its own docstring, `:103`); no board export and no events/queue file exists
  in this worktree; the kit side *can* read the instant (`superleader/status.py:306-361` preserves note `at`;
  `superleader/fleet_waiting.py:78-84` ages the READY note) - the debt is exactly the burst-side reducer,
  verified this run.
- **Gate (why floors exist where a window exists):** `superleader/landing_process.py` merges only on a land
  decision whose gate requires SEEN before READY and no later FIX; so for every landed row
  t(READY note) <= t(merge commit) <= t(LANDED hub note) on the measured cohorts.

Bands (decided by *provability*, as in wave-7/wave-27/wave-45/wave-50/wave-53/wave-55; the threshold is the
code's, unchanged):

- **Provably fast:** READY->LAND upper bound (hub-end minus filed, where a hub window exists; filed->commit on
  the commit clock for pass 34) < 1800 s, the READY-wait threshold (`superleader/fleet_waiting.py:78-84`
  `waiting(rows, now, min_minutes=30)`, strictly-more-than; `superleader/status.py:429-462`
  `report(..., ready_wait_min=30)`). Margins are stated in seconds (1800 - ceiling).
- **Bounded-only:** upper bound >= 1800 s - the true delta lies below the ceiling; no rate claimed for the leg.
- **Censored (wave-59's own band, as in wave-50):** no landing commit and no hub window in clone - the leg has
  not completed, so it is neither fast nor slow; reported as "> elapsed since predecessor commit / since probe"
  brackets only, never pooled with landed rows.
- **Pass (tier M):** a maximal run of landing merges with successive committer gaps <= 300 s. Cadence = pass-start
  to pass-start interval.

## Results

### Wave-59 primary (n=1 seat): the leg is censored at probe and still censored at HEAD freeze

| Seat | Wave-59 status (B) | Blocked at probe (B) | Doubles (B) | Landing since BASE (B+M) | READY->LAND |
|---|---|---|---|---|---|
| git24 | zero-open | **yes (HELP original)** | no | none at probe (B); none through HEAD freeze (M: absent from passes 35-38) | censored (this row) |

Rates (tier-labelled, n=1 seat): landed since BASE 0/1 at probe (tier B) and 0/1 through the HEAD freeze
2026-12-15T03:44:05Z (tier M); provably fast measurable 0/1 - *censored, not 0/1 fast*; READY stamps NIC 1/1;
zero-open 1/1 with blocked overlap 1/1 (git24) and doubles overlap 0/1. Probe mix at filing: claimed41/todo8/
blocked15 (tier B), a swing from wave-57's claimed17/todo23/blocked15 (2026-12-15, git10) with blocked flat at 15
and claimed +24 / todo -15 - claim-saturated, as at wave-55 (claimed43/todo1, 2026-12-15). Elapsed brackets at
the HEAD freeze: predecessor-pass commit (2026-12-15T02:43:45Z) -> HEAD `535812ec` (03:44:05Z) = **3620 s**
(60.3 min, 4.02 cadences at the re-read 900.0-s median); probe (02:54:00Z) -> HEAD = **3005 s**; this row filed
(02:57:46Z) -> HEAD = 2779 s, and this row had not landed in this clone at write time (0 `--all` commits name
wave59/cycle480). At the probe itself the predecessor commit was only 615 s old - under one cadence - so the
censoring deepened after the probe, on the tier-M clock, across the four git24-less passes 35-38 (62 landed rows).
First such pass (35) started 910 s after the predecessor commit.

### Predecessor pass 34 (2026-12-15T02:43:45Z, exactly git24 alone; READY->commit bracketed by filed->commit)

| Seat | Row id | Filed (D, UTC) | Commit (M, UTC) | Filed->commit | Band (ceiling vs 1800 s) |
|---|---|---|---|---|---|
| git24 | t_261215020717ef3f15 | 02:07:17 | 02:43:45 (`00e5b8f1`) | **2188 s (36.47 min)** | bounded-only (388 s over) |

(Date on every stamp above: 2026-12-15, UTC.) The predecessor row is the wave-55 study row
(`studies/git24-ready-to-land-speed-wave55-1214.md`, 2026-12-15), whose own cohort landed at pass 31 but whose
commit here is the later singleton pass 34 - stated, not renamed. On the filed clock it crossed two full passes
without landing (pass 32 at 2026-12-15T02:14:38Z, 441 s after filing, n=25 no git24; pass 33 at 02:29:14Z,
1317 s after filing, n=25 no git24) and landed in pass 34. Because t(READY) is NIC, "crossed" is a filed-clock
statement only: whether the READY note preceded either pass is unscanned, and no READY->LAND number is claimed
for this row beyond the bounded-only ceiling. Its hub lag is likewise NIC (no pass-34 hub window in-clone).

### The scoped-floor reconciliation: pass 34 is the +1 neither neighbour priced

| Reading | Scoped landed (B) | Base stamp (B) | In-clone landing-form commits priced by that reading |
|---|---|---|---|
| Wave-57 (2026-12-15, git10) | >=2008, 25 new | 2026-12-15T02:28:21Z | pass 33 batch (25) |
| **Wave-59 (this brief)** | **>=2009** | probe 2026-12-15T02:54Z | - |
| Wave-60 (2026-12-15, git13) | >=2034, 25 new | 2026-12-15T02:57:46Z | pass 35 batch (25) |

Git14's wave-60b read flagged the hole: 2008 + 25 = 2033 != >=2034, "at least one intervening land priced by
neither wave-57's nor this wave's batch" (`studies/git14-help-escape-resolution-rate-wave60b-1214.md:109,164`,
2026-12-15). Tier M this run: exactly **one** landing-form commit exists strictly between pass 33's end
(2026-12-15T02:31:25Z) and pass 35's start (2026-12-15T02:58:55Z) - the pass-34 singleton `00e5b8f1` at
2026-12-15T02:43:45Z - and the wave-59 floor at probe is exactly >=2009 = >=2008 + 1. The +1 matches the singleton
count exactly. "Scoped landed" is undefined in-clone (Limits), so this is stated as an exact tier-B/tier-M
consistency, never as proof that the board's counter counts that commit: the correlation is 1-for-1 on
count and on ordering (singleton commit 02:43:45Z < probe 02:54Z < wave-60 base 02:57:46Z), which is the
strongest statement this clone supports.

### The bracketing hub legs (pass 33 = wave-57, pass 35 = wave-60; pass 34's own leg NIC)

| Pass | Train (M, UTC) | Hub window (B, UTC) | Lag cross bracket | Width |
|---|---|---|---|---|
| 33 (wave-57, n=25) | 02:29:14-02:31:25 (131 s) | 02:33:53-02:35:56 (123 s) | **[148, 402] s** | 254 s = 131+123 |
| 35 (wave-60, n=25) | 02:58:55-02:59:52 (57 s) | 03:02:19-03:03:18 (59 s) | **[147, 263] s** | 116 s = 57+59 |

(Dates: 2026-12-15, UTC.) Floors agree to 1 s (148 vs 147) across two batches whose spans differ by 74 s (train)
and 64 s (hub); the upper ends differ because bracket width is exactly train span + hub span (proven arithmetic,
also in `studies/git31-verdict-cluster-timing-wave57b-1214.md:126` and
`studies/git39-verdict-cluster-timing-wave60b-1214.md:116`, 2026-12-15). Pass 34 sits between them with no hub
window in-clone: its lag is NIC and is **not** assigned either bracket - the brackets bound the family
([147, 402] s union across the two neighbours), nothing more. Wave-57 hub-end -> wave-60 hub-start =
1583 s (2026-12-15), the gap git16's wave-60b read prices as the unscanned waves-58/59 span
(`studies/git16-blocked-seat-recovery-wave60b-1214.md:174`, 2026-12-15); this study prices one commit inside
that span and leaves the probes themselves unscanned (Limits).

### The pass cadence on the extended landing line (tier M, 2026-12-14T18:13:21Z-2026-12-15T03:44:05Z; pass = run, gap <= 300 s)

Passes 1-31 reproduce wave-55's table exactly (31 passes, 219 rows ending 2026-12-15T01:59:00Z on HEAD
ancestors). The seven new passes:

| # | Pass start (UTC) | Landed rows n | Span (s) | Interval from previous pass (s) | Note |
|---:|---|---:|---:|---:|---|
| 32 | 02:14:38 | 25 | 53 | 953 | no git24 |
| 33 | 02:29:14 | 25 | 131 | 876 | wave-57 train; no git24 |
| 34 | **02:43:45** | **1** | **0** | **871** | **predecessor singleton: exactly git24 (`00e5b8f1`)** |
| 35 | 02:58:55 | 25 | 57 | 910 | wave-60 train; no git24 |
| 36 | 03:13:53 | 15 | 27 | 898 | no git24 |
| 37 | 03:28:55 | 15 | 71 | 902 | no git24 |
| 38 | 03:43:52 | 7 | 13 | 897 | no git24 |

(Dates: 2026-12-15, UTC.) Intervals (n=37, start-to-start, sorted): 844, 853, 855, 867, 871, 876, 886, 886, 888,
891, 897, 897, 897, 897, 897, 898, 900, 900, 900, 902, 902, 903, 903, 907, 910, 910, 911, 917, 918, 919, 919, 920,
943, 946, 946, 953, 1802 s. **Median 900.0 s (15.00 min); 36/37 in the tight band [844, 953] s; one 1802-s skip**
(pass 11 -> pass 12, 2026-12-14T20:43:35Z -> 21:13:37Z - still the only skip in 37 intervals). The seven new
intervals (953, 876, 871, 910, 898, 902, 897 s) move the median from wave-55's 901.0 s (n=30) to 900.0 s (n=37);
the 953-s interval (pass 31 -> 32) is the widest non-skip yet. 38 passes, 332 landed rows on the extended line;
pass sizes 1-25, spans 0-131 s; max intra-pass successive gap 41 s over 294 gaps (2026-12-15, re-measured).

### The threshold against the re-read cadence (1800 s, strictly-more-than, unchanged code)

| Quantity | Value | Reading |
|---|---:|---|
| Code threshold | 1800 s (`fleet_waiting.py:78-84`, `status.py:429-462`) | kept exactly; no new cap (C10/C11) |
| Threshold in cadences | 1800 / 900.0 = **2.000** median cadences | re-measured - not carried from wave-55's 1.998 |
| One missed pass costs | 2 x 900.0 + [147, 402] s = **[1947, 2202] s = 32.5-36.7 min** (bracketing-lag union); tight wave-60 leg [1947, 2063] s | a healthy READY row that misses one pass is over 30 min |
| Expected READY->LAND at the median cadence | wait [0, 900] + in-pass offset (0 on the singleton predecessor) + lag [147, 263] s = **[147, 1163] s = 2.5-19.4 min** (wide-leg [148, 1302] s) | model from the measured line + bracketing legs; a model envelope, not a per-row measurement |

Cross-validation against the only exact pairs in the clone's literature (2026-12-11,
`studies/ready-verdict-latency-1212.md`): git48 912 s and git24 `t_261210204728fb3bd1` 397 s - **both inside the
[147, 1163] s envelope** (and the wide [148, 1302] s). Git50's n=21 support [864 s, 2874 s] (2026-12-10,
`ready-to-landed-latency-1210.md`) overlaps the envelope from above; its upper end is a support bound from
aggregate windows, not a contradiction.

### Cohorts side by side (dated, cited, never pooled)

| Cohort (dated) | n | Resolution shape | Provably fast under 1800 s | Exact pairs in clone | READY stamps |
|---|---|---|---|---|---|
| 2026-12-10 wave (`ready-to-landed-latency-1210.md`) | 21 | 151-s burst, windows only | not computable per row (support [864, 2874] s) | 0 | aggregate windows |
| Wave-6, 2026-12-14 (`git26-ready-to-land-speed-wave6-1214.md`) | 13 | 29-min window ~2 passes | 0/13 | 0 | NIC 13/13 |
| Wave-7, 2026-12-14 (this seat) | 15 | one 47-s pass | **8/15 (53.3%)** | 0 | NIC 15/15 |
| Wave-27, 2026-12-14 (this seat) | 8 | one 13-s pass | 0/8 | 0 | NIC 8/8 |
| Wave-45, 2026-12-14 (this seat) | 12 | one 61-s train, 32-s hub window | 1/12 (git11 ceiling 1458 s) | 0 | NIC 12/12 |
| Wave-49, 2026-12-15 (git20, recomputed in wave-50) | 13 | one 29-s sweep, 27-s hub window | **5/13 (38.5%)** | 0 | NIC 13/13 |
| Wave-50, 2026-12-15 (this seat) | 10 seats | no landing since BASE; predecessor pass 19 s | 0 measurable (censored 10/10; predecessor 0/10) | 0 | NIC 10/10 |
| Wave-53, 2026-12-15 (this seat) | 8 | one 13-s train, 18-s hub window, one filing cluster | **8/8 (100%), margins 56-67 s** | 0 | NIC 8/8 |
| Wave-55, 2026-12-15 (this seat) | 8 | one 15-s train, 26-s hub window, one filing cluster | **8/8 (100%), margins 370-382 s** | 0 | NIC 8/8 |
| **Wave-59, 2026-12-15 (this study)** | **1 seat** | **no landing since BASE; predecessor singleton pass 34** | **0 measurable (censored 1/1; predecessor 0/1 bounded-only)** | **0** | **NIC 1/1** |

## Findings

F1. **Wave-59 has no leg to price: the one seat is censored at probe and censored at freeze, on two independent
clocks.** Tier B: zero-open by routing-out/lease-expiry, no git landing since BASE, probe 2026-12-15T02:54Z.
Tier M: no git24 landing-form commit after `00e5b8f1` (2026-12-15T02:43:45Z) through HEAD `535812ec`
(03:44:05Z) - absent from passes 35-38 (62 rows). Elapsed censor bounds at freeze: 3620 s since the predecessor
commit (4.02 cadences), 3005 s since probe, 2779 s since this row filed. Like wave-50 (2026-12-15, censored
10/10) the honest rate is "0 measurable", never "0% fast": censored is a third state, not a slow outcome.

F2. **The predecessor singleton is bounded-only at 2188 s - 388 s over the threshold on the filed clock.**
Pass 34 (`00e5b8f1`, git24 `t_261215020717ef3f15`, filed 2026-12-15T02:07:17Z, commit 02:43:45Z) is the only
row in its pass (span 0 s), the only git24 landing in the 2026-12-15 window after pass 31, and its
filed->commit ceiling (2188 s) exceeds 1800 s, so it is not provably fast - the first git24 predecessor row on
this facet to be priced singly rather than as one of a cluster. On the filed clock it crossed passes 32 and 33
(441 s and 1317 s after filing, neither containing git24) before landing alone in pass 34; its READY instant is
NIC, so no claim that a READY note missed those passes is made or needed. Its hub lag is NIC (no pass-34 window
in-clone) - the bracketing legs [148, 402] s / [147, 263] s bound the family, they do not price this row.

F3. **Pass 34 exactly reconciles the scoped-floor hole the wave-60b reads left open - as a consistency, not a
counting proof.** Floors: >=2008 (wave-57, tier B) -> >=2009 (wave-59 probe, tier B) -> >=2034 (wave-60, tier B,
25 new since 2026-12-15T02:57:46Z). Git14 priced the missing increment as "at least one intervening land"
(`studies/git14-help-escape-resolution-rate-wave60b-1214.md:109`, 2026-12-15). Tier M: pass 34 is the sole
landing-form commit between the wave-57 train's end and the wave-60 train's start, i.e. exactly one intervening
land in-clone, and the floor move 2008 -> 2009 is exactly +1, ordered before the probe (commit 02:43:45Z <
probe 02:54Z). The waves-58/59 *probes* remain unscanned (no `*wave58*`/`*wave59*` file, 0 `--all` commits
naming them, 2026-12-15); what closes here is the arithmetic hole in the neighbouring reads, with the
"scoped landed" counting universe still undefined in-clone (Limits).

F4. **The cadence re-reads at median 900.0 s over 37 intervals - 1800 s is exactly 2.000 cadences - and the
AND-next-pass clause survives only with a censor companion.** 38 passes, 332 rows,
2026-12-14T18:13:21Z-2026-12-15T03:44:05Z on HEAD ancestors; 36/37 intervals in [844, 953] s, one 1802-s skip
(still exactly one skipped pass in the whole line). The seven new intervals move the median 901.0 -> 900.0 s.
One missed pass costs [1947, 2202] s at the bracketing-lag union > 30 min, so a bare age flag would fire on
healthy single-miss rows. Wave-59 adds the converse trap: four measured passes (35-38) ran with no git24 land
and the predecessor commit is 3620 s old, which under a seat-level reading of the old rule would "flag" git24 -
but git24 has no READY note in this clone and its seat was routed out, not READY-waiting. The clause must
therefore test a READY-noted row, not a seat (Rank 1). The code threshold is unchanged - no cap added (C10/C11).

F5. **The one wave-59 seat is landed-blocked and zero-open at once (git24), and that is a seat fact, not a leg
speed.** Git24 is in the tier-B zero-open statement (emptied by routing-out), in the blocked15/14-seat HELP list
(1/1 overlap), and absent from doubles (0/1). Its predecessor row landed at pass 34 (2026-12-15T02:43:45Z)
615 s before the probe and the seat still reads blocked at probe - the landed-but-blocked shape wave-55 read at
2/8 seats (git21, git24; 2026-12-15) and wave-50 at 2/10. No blocked-row READY->LAND distinct from the landed
row is claimed here; the blocked facet belongs to the git24 HELP originals' own allocations (cite, do not edit).

F6. **The measurement gap is still exactly one reducer, and wave-59 adds a singleton-hub gap.** The hub keeps
note instants (board events `[{'by','at','data':{'note'}}]`, `burst/supervisor.py:103` docstring); the kit reads
them (`superleader/status.py:306-361`); but `notes_of` (`burst/supervisor.py:102-106`) drops `at`, and no
board/events file exists in this worktree - READY stays NIC 1/1, the wave-59 seat's routing instant and BASE
instant stay NIC, and pass 34's hub window (a one-row window, had it been relayed) does not exist in-clone at
all. The bracketing legs ([148, 402] s, [147, 263] s, both 2026-12-15) are therefore context for the family
floor (147-148 s, stable to 1 s across the neighbours), never a substitute measurement for the singleton.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report wave-59 READY->LAND as censored with elapsed brackets, never a point or a fast rate - and flag only a READY-noted row: age > 1800 s AND the next measured pass has run with no land for that row. A routing-emptied zero-open seat with no READY note in-clone is a censored gauge, kept separate from READY waits.** | Censored 1/1 at probe (tier B) and at HEAD freeze 2026-12-15T03:44:05Z (tier M); elapsed 3620 s since predecessor commit (4.02 cadences), 3005 s since probe; predecessor ceiling 2188 s bounded-only (388 s over); 4 passes (35-38, 62 rows) ran with no git24 land - a seat-level flag would fire on a routed seat with no READY note (F4). |
| 2 | **Publish the pass with the facet - new-pass table, cadence (median, n, tight share, skips), bracketing legs and the floor reconciliation - so the next wave reads its own line instead of importing these constants.** | 38 passes, 332 rows; median 900.0 s (wave-55's 901.0 s was its n=30 subset; passes 1-31 reproduce exactly); tight 36/37 in [844, 953] s; floors 2008 -> 2009 -> 2034 reconciled by the single pass-34 commit (F3). |
| 3 | **Keep the 1800-s READY-wait rule exactly as it is: at 2.000 measured cadences it is the right discriminator and it is not this study's to change.** | Code: `superleader/fleet_waiting.py:78-84` strictly-more-than; `superleader/status.py:429-462` `ready_wait_min=30`. No new cap (C10/C11). |
| 4 | **State the effective sample size with every rate: 1 seat, 1 predecessor row, 1 filing - never quote 0/1 as a percentage ranking or a seat-speed verdict.** | n=1 seat (git24); predecessor n=1 row (`00e5b8f1`, span 0 s); effective draws = 1, not a cohort. Wave-55's 8/8 was likewise one filing cluster (2026-12-15) - the discipline scales down, not away. |
| 5 | **Keep the bounds discipline at any n: label the chain filed <= claimed <= READY <= LAND, publish ceilings + censor brackets + margins, and re-read cadence and legs per pass - never carry a neighbour's leg as this pass's own.** | READY NIC 1/1 and pass-34 hub NIC (verified this run); lag brackets by neighbour: [148, 402] s (pass 33/wave-57, 2026-12-15) vs [147, 263] s (pass 35/wave-60, 2026-12-15) vs [109, 150] s (wave-55, 2026-12-15) - floors drift 109-148 s (F2/F6). |
| 6 (REJECTED) | **Publish a wave-59 READY->LAND median, or a "0% provably fast" rate for the cohort.** | No landing leg exists for the seat (censored 1/1, tier B+M); the predecessor's 2188 s is one row's filed->commit ceiling, not a cohort median (F1/F2; wave-50 discipline kept). |
| 7 (REJECTED) | **Flag git24's seat from the four git24-less passes or the 3620-s elapsed censor bound.** | The seat was routed out (tier B) and has no READY note in-clone (NIC); passes 35-38 prove absence of a landing, not a READY wait (F4). Seat-censor and READY-wait are different gauges. |
| 8 (REJECTED) | **Flag a >30-min READY age with no pass read, or carry wave-55 constants (901.0 s median, [109, 150] s lag) as stored numbers.** | One missed pass = [1947, 2202] s > 1800 s at the re-read cadence; the re-read median is 900.0 s != 901.0 s and this pass's bracketing floors are 147-148 s, not 109 s (F4/F6). |

Winner: rule 1. It is the only rule that answers wave-59 without inventing a stamp: the seat's leg is censored
(0/1 landed since BASE on tier B at probe, confirmed tier M through the freeze), the predecessor is priced as a
single bounded-only ceiling (2188 s, 388 s over), and the old AND-next-pass clause is kept but bound to a
READY-noted row - the deciding numbers being the 3620-s/4-pass absence (which a seat-level flag would misread as
a READY wait) against the NIC READY stamp. Rules 2-5 are its reporting, code, sample-size and discipline
companions; 6-8 are rejected on this cohort's own numbers.

Measurable check for the winner (DONE WHEN for the next pass): the next landed cohort publishes its own hub
window (in full, not shorthand), per-row ceilings with margins against 1800 s, its own lag bracket (a singleton
pass publishes its one-row hub instant if relayed) and its own cadence re-read (median, n, tight share, skips)
instead of importing wave-59's 900.0 s / [147, 402] s; censored seats are listed on their own gauge with elapsed
brackets; no row is flagged before age > 1800 s AND a measured pass has run with no land for it; and any claim
of a READY->LAND median waits for per-row READY instants to be readable in-clone (the `notes_of` debt, F6).

## Limits / unscanned scope (stated honestly)

- Per-row READY note epochs are NIC 1/1 and the wave-59 seat's routing-out/lease-expiry instant and BASE instant
  are NIC: `burst/supervisor.py:102-106` `notes_of` drops event `at` (verified this run; the board keeps it per
  its own docstring `:103`), no board export and no events/queue file exist in this worktree. The wave-59 leg
  is a censor bracket; the pre-READY share of the predecessor ceiling (queue wait, claim lag, build time) is
  unscanned.
- Pass 34's hub window is NIC: no brief in this clone relays a one-row hub window for the singleton, so the
  predecessor's commit->hub lag is unmeasured and neither neighbour bracket ([148, 402] s pass 33, [147, 263] s
  pass 35, both 2026-12-15) is assigned to it. If a pass-34 hub instant surfaces later, the predecessor row's
  ceiling becomes hub-end minus filed (2188 s + lag) and stays bounded-only under any lag in the family;
  the classification does not depend on the missing window, the exact ceiling does.
- The probe counts, doubles/blocked lists, zero-open statement, "no git landing since BASE" and scoped landed
  >=2009 are tier B (this row's brief), quoted verbatim and never re-derived; 0 commits in `--all` name
  wave59/wave58/cycle480/cycle479 (verified this run) and no hub text exists in-clone for wave-59. BASE is not
  named in the brief, so "since BASE" cannot be re-anchored in-clone; the tier-M confirmation (no git24 commit
  after 2026-12-15T02:43:45Z through 03:44:05Z) covers the probe-to-freeze span only. "Scoped landed" and
  "doubles" are undefined in-clone and are not counted here beyond the tier-B floor arithmetic in Results;
  in-clone counts (2724 HEAD commits, 2557 landing-form) are a different universe, never pooled with scoped
  numbers. The floor reconciliation (2008 -> 2009 -> 2034 vs the one pass-34 commit) is therefore a
  1-for-1 consistency between a tier-B counter of unknown definition and a tier-M commit count - the strongest
  statement available, labelled as one.
- Wave-57 and wave-60 hub windows are tier B via sibling studies (`studies/git31-...-wave57b-1214.md`,
  `studies/git39-...-wave60b-1214.md`, both 2026-12-15); their trains are tier M here (passes 33/35 reproduce
  exactly). Passes 36-38 (2026-12-15T03:13:53Z-03:44:05Z) have tier-M trains only - no sibling hub read for
  them exists in this clone at write time, so no lag is priced there and the "no git24" statement for those
  passes is a commit-clock statement (sufficient for censoring, which needs only the absence of a git24 commit).
- Cadence universe: this run measures ancestors of HEAD (= `main` tip `535812ec`, 2026-12-15T03:44:05Z);
  wave-55 measured ancestors of its HEAD (tip `871754bc`, 2026-12-15T01:59:00Z). Passes 1-31 reproduce exactly
  under both; the median move 901.0 -> 900.0 s is the subset effect of passes 32-38, stated, not smoothed over.
  Landing-form commits on other refs in this object store are excluded from the cadence universe - unscanned
  here, never pooled. The 300-s pass-break rule is robust in this window (max intra-pass successive gap 41 s
  over 294 gaps, re-measured this run; inter-pass gaps >= 844 s except the one 1802-s skip) but is this
  window's observation.
- Sample size: n=1 seat, n=1 predecessor row. Rates like censored 1/1 describe this cohort only; no seat
  ranking, no per-row probability, and no cross-seat generalisation is claimed. Git24's earlier landing rows in
  the window (passes 1, 20, 26, 29, 31; 2026-12-14/15, tier M subjects) belong to other waves' cohorts and are
  not pooled into wave-59.
- Unscanned waves: waves 58 and 59 probes beyond this brief are NIC - no `*wave58*`/`*wave59*` study file and
  no `--grep=wave58/wave59` commit exists in this clone (verified this run, 2026-12-15); the wave-57 -> wave-60
  retention chain's 1583-s hub gap (`studies/git16-blocked-seat-recovery-wave60b-1214.md:174`, 2026-12-15)
  contains exactly one intervening landing-form commit in-clone (pass 34), but intervening probes may have read
  different board states that this clone cannot see. Pass 32's hub window is likewise NIC here (its train is
  pass 32, tier M; the wave-57b read prices it only as the preceding train, 2026-12-15).
- Single day-plus-one clone window (2026-12-14 to 2026-12-15 local). The cadence median (900.0 s), tight band
  [844, 953] s, bracketing legs [147, 402] s, predecessor ceiling 2188 s and the censored 1/1 are this window's
  observation and must be re-read at each pass, never carried as constants (F4 is the proof that carrying fails).
- The blocked15/14-seat list and doubles list are cited as context (tier B); git24 is in the blocked list and
  this row is study-only. The git24 blocked overlap (1/1) is a seat fact (F5); the blocked row's own
  READY->LAND stays with its own allocation - no blocked-row leg is claimed here.
- This row's own leg: `t_261215025746462ff2` (filed 2026-12-15T02:57:46Z, 226 s after the probe) had not landed
  in this clone at write time (2779 s filed->HEAD at freeze); its READY->LAND bracket belongs to a future pass
  and is not claimed here.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215025746462ff2` (SL-GOAL fill1 cycle480): git24 zero-open at probe 2026-12-15T02:54Z, routing-out/lease-expiry, no git landing since BASE; probe claimed41/todo8/blocked15; doubles git1,2,9,10,13,14,16,19,21,27,34,40,42; blocked15 rows/14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals (cite-do-not-edit); scoped landed >=2009 | 2026-12-15 | tool | Cohort definition (n=1 seat), probe state (tier B) |
| S2 | `git log HEAD` committer times (`%cI` -> UTC, -05:00 trap) in this checkout, measured 2026-12-15: tip `535812ec` 2026-12-15T03:44:05Z (= `main` tip; 2724 HEAD commits, 2557 landing-form); the 38-pass landing line 2026-12-14T18:13:21Z-2026-12-15T03:44:05Z, 332 rows, intervals n=37; pass 34 (02:43:45Z) exactly git24 alone; git24 absent from passes 35-38; 0 `--all` commits naming wave59/wave58/cycle480/cycle479 | 2026-12-15 | tool | Train identification (tier M), cadence, censor confirmation, floor count |
| S3 | Row-id filing decodes (first 12 digits, YYMMDDHHMMSS UTC) for predecessor `t_261215020717ef3f15` = 02:07:17Z and this row `t_261215025746462ff2` = 02:57:46Z; method `studies/git32-pulse-claim-lag-1214.md:29-34` | 2026-12-14 | tool | Filing stamps (tier D), predecessor ceiling, probe->filing gap |
| S4 | `studies/git24-ready-to-land-speed-wave55-1214.md` (this seat, row `t_261215020717ef3f15`, 2026-12-15: n=8, 8/8 provably fast margins 370-382 s, lag [109, 150] s, cadence median 901.0 s n=30, AND-next-pass winner; passes 1-31 table) | 2026-12-15 | method | Immediate predecessor; passes 1-31 reproduced exactly; constants superseded by F4 |
| S5 | `studies/git24-ready-to-land-speed-wave50-1214.md` (this seat, row `t_261215010217b5b165`, 2026-12-15: n=10 seats censored 10/10 by routing-out/lease-expiry, predecessor pass 26 exactly the 10 seats 0/10 provable, cadence 901.5 s n=26) | 2026-12-15 | method | The censoring form reused at n=1; the predecessor-pass method |
| S6 | `studies/git24-ready-to-land-speed-wave53-1214.md` (this seat, 2026-12-15: n=8, 8/8, margins 56-67 s, lag [126, 157] s, cadence 900.0 s n=28) and `studies/git24-ready-to-land-speed-wave45-1214.md` (this seat, 2026-12-14: n=12, 1/12, lag [147, 240] s) | 2026-12-15 | method | Winner-rule origin; bracket method; cohort table |
| S7 | `studies/git31-verdict-cluster-timing-wave57b-1214.md` (git31, 2026-12-15: wave-57 train 02:29:14-02:31:25Z n=25, hub 02:33:53-02:35:56Z, leg [148, 402] s at `:119-126`) and `studies/git10-help-escape-resolution-rate-wave57-1214.md` (git10, 2026-12-15: probe claimed17/todo23/blocked15, scoped >=2008 25 new since 02:28:21Z) | 2026-12-15 | method | Left bracketing leg; wave-57 probe swing baseline |
| S8 | `studies/git39-verdict-cluster-timing-wave60b-1214.md` (git39, 2026-12-15: wave-60 train 02:58:55-02:59:52Z n=25, hub 03:02:19-03:03:18Z, leg [147, 263] s at `:107-116`) and `studies/git13-blocked-seat-recovery-wave60-1214.md` (git13, 2026-12-15: scoped >=2034, 25 new since 02:57:46Z) | 2026-12-15 | method | Right bracketing leg; wave-60 floor |
| S9 | `studies/git14-help-escape-resolution-rate-wave60b-1214.md:109,164` (2026-12-15: 2008 + 25 = 2033 != >=2034, at least one intervening land) and `studies/git16-blocked-seat-recovery-wave60b-1214.md:130,174` (2026-12-15: 1583-s hub gap, waves 58/59 unscanned) | 2026-12-15 | method | The scoped-floor hole this study prices with pass 34 (F3) |
| S10 | `studies/ready-to-landed-latency-1210.md` (row `t_261210235736fb4ced`; n=21, 151-s burst 2026-12-10, W support [864 s, 2874 s], "state the support, never a fabricated median") and `studies/ready-verdict-latency-1212.md` (two exact pairs 2026-12-11: git48 912 s, git24 `t_261210204728fb3bd1` 397 s) | 2026-12-12 | method | Bounds discipline; the only exact pairs; envelope cross-check in Results (S10 dates: 2026-12-10 / 2026-12-12) |
| S11 | Code, verified 2026-12-15: `burst/supervisor.py:102-106` (`notes_of` drops `at`, docstring `:103` board keeps it); `superleader/fleet_waiting.py:78-84` and `superleader/status.py:429-462` (1800-s threshold); `superleader/status.py:306-361` (note `at` preserved); `superleader/landing_process.py` gate (SEEN before READY, no later FIX, merge only on land); `tools/study_freshness_check.py` (tool <= 60 d) | 2026-12-15 | code | The NIC location; the unchanged threshold; freshness classes |

In-threshold tally: 11 dated sources (2026-12-10 to 2026-12-15), every one inside the 60-day tool threshold at
the 2026-12-15 reference date; no source outside 60 days is relied on for any number.

## CHECK

Brief CHECK: `test -f studies/git24-ready-to-land-speed-wave59-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-ready-to-land-speed-wave59-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git24-ready-to-land-speed-wave59-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git24-ready-to-land-speed-wave59-1214.md` added - the
pre-existing harness `opencode.json` edit (present before this row's first edit, never this row's work) is
restored before commit and never staged.

Arithmetic: every statistic in this file was recomputed in-run from the per-row values published in it (ages =
UTC-normalized committer times minus row-id decodes; predecessor ceiling = commit 2026-12-15T02:43:45Z minus
filed 02:07:17Z = 2188 s; censor brackets = HEAD 03:44:05Z minus predecessor/probe/filing; bracketing lags =
[hub-start - last train commit, hub-end - first train commit] for passes 33/35; the cadence median is the
start-to-start median of the 37 listed intervals). Passes 1-31 reproduce wave-55's table exactly; pass 34's
seat is exactly the brief's zero-open seat; both exact pairs (397 s, 912 s, 2026-12-11) are inside the
predicted [147, 1163] s envelope.

## FILES

studies/git24-ready-to-land-speed-wave59-1214.md (new, this file only)
