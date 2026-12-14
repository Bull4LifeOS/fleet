# SL-GOAL study: git11 claimed-to-land cycle time wave-16 — a 12-second pass that absorbed a 232-minute age spread, and the no-land zone that doubled

Slug: `git11-claimed-to-land-cycle-time-wave16-1214` · Seat: git11 · Row: t_2612141422306a73d6 (SL-GOAL fill6 cycle409)

Study date: 2026-12-14.

FILES: studies/git11-claimed-to-land-cycle-time-wave16-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (`ls tools/` shows only `study_freshness_check.py`, measured 2026-12-14), so per the
in-tree precedent (`studies/git11-claimed-to-land-cycle-time-wave12-1214.md:17`,
2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git11 cycle409 allocation: the claimed->land
  cycle-time distribution of the wave-16 cohort — the 6 rows that landed git
  2026-12-14T14:15:20Z-31Z on seats git11,13,33,35,44,48 (proofs PASS, incl 3 recent fills) —
  and which clock classifies a wave row's cycle without being re-read every wave.
  Deliverable is one new file `studies/git11-claimed-to-land-cycle-time-wave16-1214.md`; no
  code, no other study touched. This seat owns claimed->land cycle time (same facet as
  `studies/git11-claimed-to-land-cycle-time-wave8-1214.md`, wave-8, and
  `studies/git11-claimed-to-land-cycle-time-wave12-1214.md`, wave-12); git26 owns READY->LAND
  speed, git30/git50 own FIX legs, git23/git49 own verdict timing, git22 owns claim-age
  distribution, git21/git13 own blocked recovery, git13/git33/git35/git44/git48 own the other
  five wave-16 replacement studies (siblings, cited gap-only) — none duplicated here.

- **BEST**: reuse-after-audit. The method is already owned: the three-clock split (filed /
  filed-bound / note) and the claim-at-NIC debt are owned by
  `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (2026-12-14) and
  `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14); the pass-plus-lag
  slow-call and the bound-quoting discipline are owned by
  `studies/git46-wave5-seat-latency-1214.md:86-89` (2026-12-14); the pooled 75-min cut and the
  per-pass zone-reading rule are owned by `studies/git11-claimed-to-land-cycle-time-wave8-1214.md`
  (2026-12-14); the zero-open definition by
  `studies/git22-zero-open-seat-detector-1210.md:25` (2026-12-10). Gap owned here: no study
  has measured the wave-16 cohort — the first wave whose rows' carrier commits exist in this
  clone (6 commits, 2026-12-14T14:13:04Z-16Z), which makes the cross-cohort clock test
  decidable on three independently-filed waves for the first time.

- **DATA**: measured 2026-12-14 in this checkout. Landed times are git committer times
  converted to UTC (tier C, `%cI`, `--date=iso-strict`); committer offsets in this clone are
  -05:00, so an unconverted reading is 5 h wrong (git4:39-40, verified this run). Filing times
  are row-id decoded (tier D, first 12 digits YYMMDDHHMMSS UTC). The hub landing window
  (2026-12-14T14:15:20Z-31Z) and the probe counts are this row's brief's own (tier B). Claim
  instants are NIC in this clone: `burst/supervisor.py:102-106` `notes_of` keeps `by` and
  `note` and drops the event `at` (verified this run), so filed->commit is reported as the
  measured upper bound on claim->commit and labelled as such; the commit->note lag is carried
  as a bracket (tier B), never a point. All six carrier commits verified ancestors of this
  branch's HEAD, each the unique carry commit for its row id (`git log --all --grep`, 1 hit
  per row id, this run).

- **PLAN**: (1) stand-down, confirm the slug is free; (2) reconstruct the wave-16 pass from
  git committer times and match it to the brief's 6 seats; (3) decode filing stamps and
  compute filed->commit per row; (4) band by filing batch and filing age; (5) pool with the
  cited wave-6 (n=13) and wave-8 (n=8) cohorts for the three-cohort clock test; (6) read the
  no-land zone and test the carried constants (170 min, 201 min) against wave-16; (7) derive
  the ranked recipe with deciding numbers; (8) limits stated; (9) checker runs the brief
  CHECK, the freshness check and the full suite.

- **DONE-10/10**: file exists with question, method (row sets + time fields + bands), results
  tables (n + medians/rates/spreads), ranked recipe with named winner and deciding numbers,
  limits/unscanned scope; >= 5 dated citations (reference date 2026-12-14); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py`
  exits 0; `git status --porcelain` shows only this file added (the pre-existing harness
  `opencode.json` edit restored, never committed); full suite green.

Stand-down: `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` did not exist before
this round; slug search across the worktree and `git log --all`
(`grep -c 'claimed-to-land-cycle-time-wave16'` = 0, this run) is clean. Wave-12's file on
this seat (commit 762162f) reported NO wave-12 data in this clone; the wave-16 cohort is the
first wave-16 measurement for this facet and duplicates no sibling's numbers.

## Question

The brief records 6 rows landed git 2026-12-14T14:15:20Z-31Z on seats git11,13,33,35,44,48,
with proofs PASS and 3 recent fills among them. **What did those 6 rows' claim-to-LANDED
cycles actually measure — what is the distribution, not one mean — and which clock classifies
a wave row's cycle without being re-read from scratch at every wave?**

Wave-16 is the narrowest pass on record: 6 commits in 12 s (2026-12-14T14:13:04Z-14:13:16Z)
whose rows were filed 3 h 52 min 20 s apart (09:58:14Z to 13:50:34Z). That combination
isolates the cycle clock the same way wave-8 did: a pass this narrow cannot be explained by
filing-hour cohorts, and an age spread this wide inside one pass cannot be explained by claim
order either.

Claim-to-LANDED is not conflatable with filed-to-LANDED. A row filed 09:58:14Z and landed
255.0 min later may have been claimed anywhere in between (the three-clock trap,
`studies/git4-claim-to-landed-wave-1214.md:25-28`, 2026-12-14). Filed-to-commit is reported
as the measured upper bound on claim-to-commit, because filed <= claimed <= landed; the
filing-to-claim lag is bounded by one agent loop (`NAP_S = 60` s idle, up to one full row
busy, `burst/supervisor.py:33`, verified this run) and is small next to the 22.7-255.0 min
spread, so the banding holds and only the point values are bounds.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (git11, 2026-12-14) — this seat's
   direct predecessor with a measured cohort: n=8, board ages 20.6-200.4 min, no-land zone
   87.0 min (wave-6 85.8, pooled 72.0), pooled 75-min cut, 201-min zero-open threshold,
   commit->note lag anchors 115-212 s, quantile method (`statistics.quantiles(n=4)`,
   exclusive). The structural template this file extends; its constants are tested here, not
   assumed.
2. `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (git5, 2026-12-14) — the wave-6
   comparison cohort (n=13, 20.9-169.1 min, zone 25.2-111.0) and the 170-min re-route
   constant that F5 tests against wave-16.
3. `studies/git11-claimed-to-land-cycle-time-wave12-1214.md` (git11, commit 762162f,
   2026-12-14) — the wave-12 round on this slug reported NO DATA: 0 commits exist in this
   clone inside the wave-12 hub window (13:15:50Z-13:16:37Z), re-verified this run. Its row
   (t_261214132044b000e5) is the git11 row of the wave-16 cohort measured here — the wave-11
   seat's own study landed at 52.33 min board age (E4).
4. `studies/git46-wave5-seat-latency-1214.md:86-89,105` (git46, 2026-12-14) — owns the
   pass-plus-lag slow call ("call it slow only after the pass's LANDED window closes plus the
   observed lag ... with no landing"), the leg-splitting rule, and the rejected rule that age
   picks the pass.
5. `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40,42-46` (git4, 2026-12-14) — owns
   the three-clock split, the -05:00 committer-offset trap, the 115-121 s commit->note lag
   anchor (n=2) and the seat-score debt.
6. `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (git13, 2026-12-14) — owns the
   claim-at-NIC debt: board fields (`claimed_at`, SEEN, READY) are hub-side; rule 4 cites its
   instrumentation ask rather than re-claiming it.
7. `studies/git13-blocked-seat-recovery-wave16-1214.md` (git13, 2026-12-14) — the wave-16
   sibling on this same landing batch: decodes the same 6 row ids and the "3 recent fills"
   split (E4/E5 there), records blocked13 and the probe bracket. Cited as corroboration of
   the cohort definition; its facet (HELP escape) is not duplicated here.
8. `studies/git22-zero-open-seat-detector-1210.md:25` (2026-12-10) — "open" for a seat is
   todo+claimed+running; used to read the brief's zero-open list for all 6 cohort seats.
9. Searched and absent in this checkout: any prior `studies/*claimed-to-land-cycle-time-
   wave16*` file and any study measuring wave-16 board ages (slug search this run,
   2026-12-14). Sibling fill6 rows git13,33,35,44,48 carry their own wave-16 studies on their
   own files and rows — cited as context, never duplicated.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row SEEN/READY/LANDED notes, assignee stamps) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` `notes_of` keeps `by`/`note`, drops event `at` (verified this run); repo grep 2026-12-14: 0 hits for a per-row claim stamp for the 6 cohort row ids in this worktree |
| E2 | Wave-16 landing: 6 rows landed git 2026-12-14T14:15:20Z-31Z on seats git11,13,33,35,44,48, proofs PASS, incl 3 recent fills; at-probe git claimed16 todo31 blocked13; doubles git1,2,5,9,10,14,16,19,21,24,27,40,42; zero-open git11,13,33,35,44,48; scoped landed >= 1755 (6 new since 2026-12-14T14:11:01Z) | brief of row t_2612141422306a73d6 (2026-12-14), tier-B hub reading |
| E3 | The 6 wave-16 landing commits: 762162f (git11), 6442112 (git33), 55ba14c (git35), 630d736 (git48), 87a975b (git13), 3f4e5b6 (git44), committer times 2026-12-14T14:13:04Z-14:13:16Z (offsets -05:00 read as UTC-converted), all ancestors of this branch's HEAD f1e3b3c, each the unique `--grep` carry commit for its row id (1 hit per id) | `git log --all --date=iso-strict` + `git log --all --grep=<row id>`, measured 2026-12-14 in-clone, tier C |
| E4 | Row-id filing decodes (tier D, YYMMDDHHMMSS UTC): git11 t_261214132044b000e5 filed 13:20:44Z; git35 t_2612141320498c78d6 filed 13:20:49Z; git13 t_261214135034ecf7e1 filed 13:50:34Z; git33 t_2612141007428cb9ab filed 10:07:42Z; git44 t_261214095814a1781e filed 09:58:14Z; git48 t_261214100753c89578 filed 10:07:53Z | row-id decode, measured 2026-12-14; identical decodes published independently in `studies/git13-blocked-seat-recovery-wave16-1214.md` E4 (2026-12-14) |
| E5 | "3 recent fills" cross-check: 3 of 6 rows filed 24m46s-54m36s before the window start (git13 13:50:34Z, git11 13:20:44Z, git35 13:20:49Z); the other 3 filed 4h07m27s-4h17m06s before it (git48 10:07:53Z, git33 10:07:42Z, git44 09:58:14Z) | derived (D) from E4 x E2 window, recomputed 2026-12-14; matches the brief's "incl 3 recent fills" and git13's E5 ranges |
| E6 | Each cohort row's carrier commit adds exactly one study file (79 lines for 762162f, 416 lines for 3f4e5b6, etc.), present in this worktree — corroboration that the landed rows are finished rows with passing proofs | `git show --stat` per E3 commit, measured 2026-12-14, tier M |
| E7 | No other landing pass exists inside this clone between the wave-8 pass (12:13:12Z-12:13:38Z) and the wave-16 pass: the 14:13:04Z-16Z window holds exactly 6 commits, one per cohort seat | `git log --all --date=iso-strict` window scan, measured 2026-12-14, tier C |
| E8 | This row's own filing stamp is 14:22:30Z (tier D decode of t_2612141422306a73d6) — one of the 6 replacement rows filed after the wave; git13's replacement row decodes 14:22:36Z; the other 4 replacement row ids are not known in-clone | row-id decode of this row and t_2612141422363ae33f, measured 2026-12-14 |

## Method

Row sets (all times UTC, recomputed this run):

- **Wave-16 cohort (primary, n=6):** the 6 landing commits in 2026-12-14T14:13:04Z-14:13:16Z,
  one per seat, on git11, git33, git35, git48, git13, git44 — exactly the brief's 6 seats
  (E2/E3). Seat-first equals the full cohort: no seat has two commits in the window, so
  wave-16 has no double-landing inside the pass.
- **Comparison cohorts (cited, not duplicated):** wave-6 (n=13, landed 10:43:21Z-11:13:07Z,
  `studies/git5-claimed-to-land-cycle-time-wave6-1214.md`, 2026-12-14) and wave-8 (n=8,
  landed 12:13:12Z-12:13:38Z, `studies/git11-claimed-to-land-cycle-time-wave8-1214.md`,
  2026-12-14). Their per-row values are quoted from their own studies; the cross-cohort table
  re-uses them without re-measuring.
- **Replacement rows (outside the cohort):** the 6 study rows filed after the wave, one per
  emptied seat (this row at 14:22:30Z, git13's at 14:22:36Z — E8). They are the fill this
  cycle produced, not cycle-time observations.

Time fields and their tiers (git4/git11-wave8's mapping):

- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. Exact to the
  second; the only clock available at filing time.
- **Landed-commit (tier C):** git committer time `%cI` to UTC. Committer offsets in this
  clone are -05:00, so an unconverted reading is 5 h wrong (git4:39-40, verified this run).
- **Hub landing window (tier B):** the brief's 2026-12-14T14:15:20Z-31Z, 11 s wide, second
  precision, quoted as a bracket.
- **Claim instant:** NIC in this clone (E1); `burst/supervisor.py:102-106` drops event `at`
  and no first-claim reducer exists, the debt owned by
  `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14).
- **Derived statistics:** labelled derived. Quantiles are Python `statistics.quantiles(n=4)`
  (exclusive method) on the published per-row table, the same method as the wave-8 study, so
  p25/p75 are reproducible from the values below.

Bands:

- **Board age** = landing commit - filed stamp, in minutes; the measured upper bound on
  claim-to-landed. That is the same quantity a leader can read live at any instant as
  `now - filed`.
- **Filing age band** (new in wave-16, from the brief's own "3 recent fills" fact, E5):
  band R = recent fills (filed 24m46s-54m36s before the window start, n=3); band A = aged
  fills (filed 4h07m27s-4h17m06s before it, n=3).
- **Filing batch:** rows grouped by their tier-D filing stamp minute. Wave-16 has 4 batches
  (09:58Z n=1, 10:07Z n=2, 13:20Z n=2, 13:50Z n=1).
- **No-land zone:** the widest empty interval of board age inside the cohort. "Slow" is read
  off each pass's own zone, never carried as a constant (git46:105 rule 5, 2026-12-14).
- **Cross-cohort bands:** filing-hour bands (the same clock minute in every cohort) against
  board-age bands (the same age band in every cohort) — the test that decides which clock
  classifies, now on three independently-filed waves.

Censoring: the 6 cohort rows all landed inside the studied window, so no censoring applies to
the cohort itself; claim legs stay censored at filing (bound, E1), never counted as zero.

## Results

### Per-row table (wave-16 cohort, n=6, board age = commit - filed, tier C/D)

| Seat | Row id | Filed (D, UTC) | Landed commit (C, UTC) | Board age (min) | Filing batch | Age band |
|---|---|---|---|---:|---|---|
| git11 | t_261214132044b000e5 | 13:20:44 | 14:13:04 (762162f) | 52.33 | 13:20Z | R |
| git35 | t_2612141320498c78d6 | 13:20:49 | 14:13:11 (55ba14c) | 52.37 | 13:20Z | R |
| git13 | t_261214135034ecf7e1 | 13:50:34 | 14:13:15 (87a975b) | 22.68 | 13:50Z | R |
| git33 | t_2612141007428cb9ab | 10:07:42 | 14:13:09 (6442112) | 245.45 | 10:07Z | A |
| git48 | t_261214100753c89578 | 10:07:53 | 14:13:13 (630d736) | 245.33 | 10:07Z | A |
| git44 | t_261214095814a1781e | 09:58:14 | 14:13:16 (3f4e5b6) | 255.03 | 09:58Z | A |

Commit window 12.0 s (14:13:04Z-14:13:16Z); filing window 3 h 52 min 20 s (09:58:14Z-13:50:34Z).

### Distribution (wave-16, n=6; comparison cohorts quoted)

| Cohort | n | Min (min) | p25 (min) | Median (min) | p75 (min) | Max (min) | Mean (min) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Wave-16 board age (upper bound on claim->landed) | 6 | 22.68 | 44.92 | 148.85 | 247.85 | 255.03 | 145.53 |
| Wave-8 board age (`studies/git11-...wave8-1214.md`, 2026-12-14) | 8 | 20.6 | 38.9 | 126.0 | 170.0 | 200.4 | 111.3 |
| Wave-6 board age (`studies/git5-...wave6-1214.md`, 2026-12-14) | 13 | 20.9 | 24.9 | 111.1 | 130.3 | 169.1 | 89.5 |

Wave-16 is bimodal: the cohort median (148.85 min) falls inside the empty 52.37-245.33 min
interval and describes zero actual rows — the same median-is-not-a-row property as wave-8
(126.0) and wave-6 (111.1), now with a 193-min gap instead of ~87. Any report quoting
"median cycle 148.9 min" for wave-16 is quoting a number no row had.

### Filing batch sets the cycle to within 0.12 min (all 4 batches)

| Cohort | Filing batch | n | Board ages (min) | Median (min) | Within-batch spread (min) |
|---|---|---:|---|---:|---:|
| Wave-16 | 13:50Z | 1 | 22.68 | 22.68 | 0.00 |
| Wave-16 | 13:20Z | 2 | 52.33, 52.37 | 52.35 | 0.03 |
| Wave-16 | 10:07Z | 2 | 245.45, 245.33 | 245.39 | 0.12 |
| Wave-16 | 09:58Z | 1 | 255.03 | 255.03 | 0.00 |

Rates: both dense batches have a spread <= 0.12 min (2 of 2); git11/git35 filed 5 s apart
landed 52.33/52.37 min; git33/git48 filed 11 s apart landed 245.45/245.33 min. The cohort's
entire 232.35-min spread is between-batch, not within-batch — the same invariance as wave-8's
10 batches (0.0-0.7 min), on 4 batches.

### The no-land zone doubled: per-cohort and pooled

| Cohort | n | Fast band (min) | No-land zone (min) | Zone width (min) | Slow band (min) | Cut used |
|---|---:|---|---|---:|---|---|
| Wave-6 | 13 | 20.9-25.2 (n=5) | 25.2-111.0 | 85.8 | 111.0-169.1 (n=8) | zone edges |
| Wave-8 | 8 | 20.6-39.0 (n=3) | 39.0-126.0 | 87.0 | 126.0-200.4 (n=5) | zone edges |
| Wave-16 | 6 | 22.68-52.37 (n=3) | 52.37-245.33 | **192.97** | 245.33-255.03 (n=3) | zone edges |
| Pooled (all three) | 27 | 20.6-52.37 (n=11) | 52.37-111.0 | 58.63 | 111.0-255.03 (n=16) | 75 min mid-zone |

The zone width is not stable across waves (85.8 -> 87.0 -> 192.97 min, a 2.2x jump at
wave-16), so the wave-8 finding "stable width, moving position" is refuted on wave-16: both
width and position moved. Pooling shrinks the gap to 58.63 min because wave-6's slow band
starts at 111.0, inside wave-16's fast band's upper half — the pooled 75-min cut still
separates all three cohorts with 0 misclassified rows (n=27, margin 22.63 min on the fast
side, 36.0 min on the slow side), but its margin is now set by wave-6's and wave-16's
opposite edges, not by a shared structure.

### Cross-cohort test: filing hour still fails, board age still holds (n=27)

| Clock class | Band | Wave-6 (n=13) | Wave-8 (n=8) | Wave-16 (n=6) | Verdict |
|---|---|---|---|---|---|
| Filing clock hour | 10:xx filings | 20.9-25.2 (n=5) | 126.0 (n=2) | 245.33-255.03 (n=3) | 12.2x spread for the same hour |
| Board age at the pass | fast, <= 60 min | 20.9-25.2 (n=5) | 20.6-39.0 (n=3) | 22.68-52.37 (n=3) | pooled 20.6-52.37 (n=11) |
| Board age at the pass | slow, > 60 min | 111.0-169.1 (n=8) | 126.0-200.4 (n=5) | 245.33-255.03 (n=3) | pooled 111.0-255.03 (n=16) |

This is the deciding table, now on three independently-filed waves: rows filed inside the
same clock hour land with a 12.2x difference across cohorts (255.03 / 20.9), so no
filing-hour rule can classify; rows inside the same age band land in the same band in all
three cohorts, so board age does. Note-anchored (adding the bracket below) the same table
holds: fast band 24.75-54.83 min, slow band 247.38-257.48 min, and the zone shifts by the
same adder to 54.4-247.3 min, so no row moves across the 75-min cut.

### The slow band creeps with the backlog: filing age at the pass

| Cohort | Oldest filing age at the pass (min) | Slow band (min) | Reading |
|---|---:|---|---|
| Wave-6 | 169.1 | 111.0-169.1 | slow band = the oldest filing present |
| Wave-8 | 200.4 | 126.0-200.4 | slow band = the oldest filing present |
| Wave-16 | 255.03 | 245.33-255.03 | slow band = the oldest filing present |

In all three cohorts the slow band is exactly the oldest filings on the board at the pass, so
the upward creep (111-169 -> 126-200 -> 245-255 min) tracks a growing board backlog (the
wave-16 cohort's oldest rows sat 4h07m27s-4h17m06s, E5), not a changing queue speed. The
fast band, by contrast, is stable: 20.6-52.37 min across all three cohorts (n=11).

### Commit-to-note lag, four anchors (bracket, tier B/C)

| Anchor | n | Lag (s) | Source |
|---|---:|---:|---|
| Wave-1 pair (06:57:52Z/06:57:55Z commits -> 06:59:50-53Z notes) | 2 | 115-121 | `studies/git4-claim-to-landed-wave-1214.md:42-46`, 2026-12-14 |
| 10:15Z single-pass batch | 4 | 139-181 | `studies/git46-wave5-seat-latency-1214.md:89`, 2026-12-14 |
| Wave-8 cohort (commits 12:13:12-38Z vs hub window 12:15:54-12:16:44Z) | 8 | 136-212 | `studies/git11-...wave8-1214.md`, 2026-12-14 |
| Wave-16 cohort (commits 14:13:04-16Z vs hub window 14:15:20-31Z) | 6 | 124-147 | this run, recomputed |

Union evidence: 115-212 s = 1.9-3.5 min. Wave-16's commit window (12.0 s) and hub window
(11 s) are the narrowest pair yet, so per-row note anchoring is impossible from the brief
alone; if note order preserves commit order the per-row lag is the 124-147 s bracket shifted
uniformly, and every note-anchored number in this file is a bracket.

### The pass is age-blind (n=6)

Commit order inside the 12 s window: git11 (R, 52.33), git33 (A, 245.45), git35 (R, 52.37),
git48 (A, 245.33), git13 (R, 22.68), git44 (A, 255.03) — the two filing bands strictly
alternate (R,A,R,A,R,A). The pass did not land oldest-first or newest-first; filing age did
not order the pass. (Observed order only; the mechanism is unscanned, E1.)

## Findings

F1. **Wave-16 is one 12-second pass, and it absorbed the widest age spread on record.** 6
commits in 12.0 s absorbed a 232.35-min board-age spread (22.68-255.03 min). Wave-8 absorbed
179.8 min in 26.0 s and the 10:15Z single-pass batch absorbed 26.9 min in 34 s
(`studies/git46-wave5-seat-latency-1214.md:89`, 2026-12-14), so wave-16 has the highest
minutes-of-age per second-of-pass on file (19.4 min/s vs 6.9 and 0.8). The pass swallows
whatever is READY; age does not choose the pass.

F2. **Inside the pass, filing batch still sets the cycle to within 0.12 min.** Both dense
batches (13:20Z, 10:07Z) land their two rows within 0.03 and 0.12 min of each other though
the batches' rows are 2.7 h apart in absolute age; the cohort's entire 232.35-min spread is
between-batch (F2, wave-8's invariance, holds on wave-16's 4 batches).

F3. **The classifying clock is board age at the pass, and the no-land zone doubled to
192.97 min.** The same 10:xx clock hour is 20.9-25.2 min in wave-6, 126.0 in wave-8 and
245.33-255.03 in wave-16 (12.2x); the same age bands hold in all three cohorts (fast
20.6-52.37, n=11; slow 111.0-255.03, n=16). Wave-8's "stable width, moving position" zone
finding is refuted: the zone width went 85.8 -> 87.0 -> 192.97 min, so the cut must be
re-read per pass — the pooled 75-min cut still classifies wave-16 (0 misclassified, n=27)
but the pooled zone (58.63 min) is an artefact of pooling opposite edges, not a structure.

F4. **The slow band is the backlog, not the queue.** In each cohort the slow band equals the
oldest filings present at the pass (169.1 / 200.4 / 255.03 min), so the upward creep tracks
board age (wave-16's 3 aged rows sat 4h07m27s-4h17m06s, E5), while the fast band is flat
(20.6-52.37, n=11). A leader expecting "slow rows land in ~2-3 h" is reading the backlog,
not the queue: at wave-16 the aged rows waited 4h07m-4h17m.

F5. **Both carried constants misfire on wave-16.** Wave-6's 170-min re-route constant would
have fired on all 3 band-A rows — 50% of the cohort — 75.33-85.03 min before they actually
landed; wave-8's 201-min threshold fires on the same 3 rows 44.33-54.03 min before landing.
All 3 landed inside the same 12-s pass. The first threshold with 0 open rows across the
three cohorts is 256 min (> 255.03), a number this row recommends not storing (F3).

F6. **The zone is one-sided, and wave-16's aged rows prove it twice over.** Band A's 3 rows
were 35.8-75.1 min old at wave-6's pass (inside wave-6's 25.2-111.0 zone) and did not land
(prediction held, n=3); they were 125.8-135.4 min old at wave-8's pass (at/above wave-8's
126.0 edge, i.e. in its slow band) and still did not land (n=3). Inside the zone means "not
this pass"; outside it means "maybe", never "must". Each aged row skipped exactly 2 observed
passes before landing; the 3 recent rows landed in their first possible pass (0 skips).

F7. **The claim leg stays NIC; the bound tightened on the fast side only.** Board age bounds
claim->landed (E1): band R <= 52.37 min (n=3, tight enough to classify — a recent row claimed
at its seat's wake has a true cycle near its board age), band A <= 255.03 min (n=3, loose — a
band-A row claimed 30 min pre-pass has a true ~30-min cycle inside a 255-min bound). Only
the banding survives the missing claim leg, and the fast/slow split is exactly the "3 recent
fills" fact from the brief (E5). Commit->note lag: 124-147 s (n=6), inside the 115-212 s
union from four cohorts.

F8. **The fill was 6 of 6 seats.** All 6 cohort seats read zero-open at this row's probe
(E2), each got a replacement study row (this row filed 14:22:30Z, git13's 14:22:36Z, E8) —
unlike wave-8, where 8 lands produced 6 fills because 2 seats still held another open row.
A landing wave empties exactly the seats that landed, when every landing seat is zero-open.

## Ranked recipe: sizing a wave row's cycle and calling it slow (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Size the expected wait from the row's board age at the pass (landing commit minus the row's filed stamp), read the slow cut off that pass's own empty interval, and never carry a number from the previous wave. A row at board age inside the zone (52.37-245.33 min in wave-16) is not stuck: expect it at that pass's observed max (255.03 min), not at a constant. Re-route only after the pass's hub window plus the observed commit-to-note lag closes with no landing, and only past the pass's own observed max.** | Wave-16 n=6: fast n=3 22.68-52.37 (median 52.35), slow n=3 245.33-255.03 (median 245.39), zone 192.97 min wide — 2.2x wave-8's 87.0 and wave-6's 85.8. Pooled 75-min cut: 0 misclassified over n=27. Filing batch sets the cycle to <= 0.12 min across both dense batches. Zone widths 85.8 -> 87.0 -> 192.97 prove the cut cannot be carried. |
| 2 | **Call a row slow only after the pass closes plus its lag, and then one more pass interval, before re-routing. Age does not predict which pass a row enters; inside the zone means "not this pass", outside it means "maybe".** | Wave-16 lag 124-147 s (union 115-212 s over 4 cohorts, n=2/4/8/6). Band A's 3 rows each skipped 2 observed passes (ages 35.8-75.1 min inside wave-6's zone at that pass; 125.8-135.4 min at/above wave-8's edge and still skipped). Recent rows: 0 skips. Commit order strictly alternates the two age bands, so the pass is age-blind. |
| 3 | **Split the legs when reporting: quote filed->commit (measured, tier D/C) and commit->note separately as their own clocks, and label claim->landed a bound while claim instants are NIC. Never quote one point.** | Every number here is filed->commit. Bound tightness: fast rows <= 52.37 min (n=3), slow rows <= 255.03 min (n=3). Wave-16's hub window is 11 s against a 12.0 s commit window, so a per-row note stamp cannot be recovered from the brief; note-anchored ages shift by +124-147 s (fast 24.75-54.83, slow 247.38-257.48) with no row crossing the 75-min cut. |
| 4 | **Keep the claim clock and the per-row note clock in the hub export: stop dropping event `at` in `notes_of`, and add a first-claim reducer beside the aging tools.** | `burst/supervisor.py:102-106` drops event `at` (verified this run). Existing debt owned by `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14), cited not re-claimed. Direct clocks would replace the <= 255.03-min slow bound with a point and the 124-147 s bracket with a per-row lag. |
| 5 (REJECTED) | **Classify by filing clock hour (any wave's batch rule carried over verbatim).** | 10:xx filings: 20.9-25.2 min (wave-6, n=5) vs 126.0 (wave-8, n=2) vs 245.33-255.03 (wave-16, n=3) = 12.2x. Wave-16's three aged fills would have been called ~25 min on wave-6's rule and its fast rows ~126 min on wave-8's. Rejected on these numbers, not on taste. |
| 6 (REJECTED) | **Carry a slow constant (170 min from wave-6, 201 min from wave-8) or classify by seat identity.** | Constants: 170 min re-routes 3/6 wave-16 rows 75.33-85.03 min before they landed in the same pass; 201 min re-routes the same 3/6 44.33-54.03 min before landing; first zero-open constant over three cohorts is 256 min. Seat: commit order alternates age bands (R,A,R,A,R,A), so seat/claim order adds nothing beyond the filing stamp; seat score is unmeasurable in-clone (git4's debt, cited). |

Winner: rule 1. It is the only rule that classifies this cohort on the one clock that is fixed
at filing, measurable in-clone, and stable across three independently-filed waves (board age
n=27: two disjoint bands, 0 misclassified at the pooled 75-min cut; the same test on filing
hour gives a 12.2x disagreement). Rules 2-4 sequence and instrument it; rules 5-6 are rejected
on this cohort's own numbers.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next pass, the rows
whose board age at their landing commit falls inside that pass's empty interval are still
open at the pass's own zone with no re-route issued inside the zone; the first re-route issued
past the zone lands only on rows whose board age exceeds that pass's observed max (here
255.03 min); and no filing-hour rule is quoted as a cycle estimate at any probe.

## Limits / unscanned scope (stated honestly)

- Claim instants are NIC in this clone; `burst/supervisor.py:102-106` `notes_of` drops event
  `at` (verified this run), so every cycle here is filed->commit, an upper bound on
  claim->commit. For the 3 fast rows the bound is <= 52.37 min and the classification is
  unaffected; for the 3 slow rows the bound is <= 255.03 min and the true claim->commit
  could be far shorter. Only the banding, not the slow point values, survives the missing
  claim leg.
- Landing times are git commits, not LANDED notes. The commit-to-note lag is a bracket from
  four dated anchors (115-121 s n=2 outside these cohorts; 139-181 s on the 10:15Z batch;
  136-212 s on wave-8; 124-147 s cohort-wide on wave-16). Wave-16's hub window is 11 s
  against a 12.0 s commit window, so per-row note lags inside wave-16 are unscanned and every
  note-anchored value is a bracket.
- The wave-16 cohort is reconstructed from git (6 commits, one per seat, each the unique
  carry commit for its row id) and matches the brief's 6 seats and window; it is labelled a
  reconstruction, not a hub join. No board export exists in this clone. A row claimed in the
  14:13Z pass that landed later, or a seat whose row landed in the pass without a carrier
  commit here, would be invisible; non-git seats are unscanned.
- Comparison cohorts (wave-6 n=13, wave-8 n=8) are quoted from their own studies, not
  re-measured here; their per-row values inherit those files' own clocks and limits. Wave-12
  data does not exist in this clone (0 commits in the 13:15:50Z-13:16:37Z window, verified
  this run and by `studies/git11-claimed-to-land-cycle-time-wave12-1214.md`, 2026-12-14), so
  no three-wave trend line is drawn through it. Wave-7 (git12), wave-9 (git22) and the other
  claimed-to-land siblings own their own cohorts and are not pooled here.
- One wave, one date (2026-12-14), n=6. The 192.97-min zone, the 22.68-52.37 fast band and
  the 245.33-255.03 slow band are this cohort's observation; the 2.2x jump from the 85.8 /
  87.0-min zones is two prior samples plus one new one, so even the "widening" reading must
  be re-tested at the next pass rather than stored as a constant (F3/F5).
- Board age is not pass membership. Wave-16's aged rows skipped 2 observed passes each (F6);
  the zone is one-sided (inside -> not this pass, outside -> maybe). This study claims only
  the cycle length inside the pass a row actually entered; git46's rejected rule that age
  orders the pass (2026-12-14) is cited and not revived.
- The probe counts (claimed16 / todo31 / blocked13 / doubles / zero-open git11,13,33,35,44,48
  / base 2026-12-14T14:11:01Z / scoped landed >= 1755) are this row's brief's own, quoted
  verbatim and never re-derived; "doubles" is the brief's word and is undefined in-clone, so
  it is not counted. Seat-level second rows belong to git26's batch-second-row survival and
  git1's double-landing facet and are not analysed here.
- Seat score is unmeasurable in-clone, the debt `studies/git4-claim-to-landed-wave-1214.md`
  (2026-12-14) carries; no score predictor is claimed. Score band as a latency cut was
  already reused-and-rejected (`git4:69-73`; `git5`'s wave-6 study, 2026-12-14) and is not
  re-banded here.
- Sibling overlap, bounded: claimed->land cycle time is owned per wave by git4 (2026-12-14T
  04:13Z, n=50), git5 (wave-6, n=13), git12 (wave-7), git22 (wave-9) and this seat's wave-8 /
  wave-12 / wave-16 files; this file adds wave-16 (n=6) and the three-cohort clock test only.
  The other five wave-16 replacement studies (git13,33,35,44,48) land their own facets on
  their own rows — cited as context, never duplicated; their landed numbers supersede the
  tier-B parts here when they land.
- This study is "study only" per the brief: it changes no other file and owns no engine/bot
  behaviour. The 6 replacement rows' own board ages (filed 14:22:30Z-36Z+) are not yet
  measurable in this clone and are not reported.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:73-77` (read 2026-12-14): tool sources
within 60 days of 2026-12-14; method sources within 2 years; proven math flagged and
excluded.

- tool: brief of row t_2612141422306a73d6 — wave-16 landings 2026-12-14T14:15:20Z-31Z
  (seats git11,13,33,35,44,48, proofs PASS, incl 3 recent fills); at-probe git claimed16
  todo31 blocked13; doubles git1,2,5,9,10,14,16,19,21,24,27,40,42; zero-open
  git11,13,33,35,44,48; scoped landed >= 1755 since 2026-12-14T14:11:01Z — 2026-12-14 —
  row t_2612141422306a73d6 brief (hub, quoted in E2)
- tool: `git log --all --date=iso-strict` committer times for the 6 wave-16 commits
  (762162f, 6442112, 55ba14c, 630d736, 87a975b, 3f4e5b6; 2026-12-14T14:13:04Z-14:13:16Z,
  offsets -05:00 converted to UTC; all ancestors of HEAD f1e3b3c) and row-id filing decodes
  for t_261214132044b000e5, t_2612141320498c78d6, t_261214135034ecf7e1,
  t_2612141007428cb9ab, t_261214095814a1781e, t_261214100753c89578 (13:20:44Z-09:58:14Z) —
  2026-12-14 — this worktree, tier C/D clocks (E3/E4)
- tool: supervisor claim loop and note reader — 2026-12-14 — `burst/supervisor.py:33,102-106`
  (this repo, verified this run: `NAP_S = 60` at line 33; `notes_of` at 102-106 keeps
  `by`/`note`, drops event `at`)
- tool: claimed-to-land cycle-time wave-8 study (n=8, board ages 20.6-200.4 min, zone 87.0,
  lag anchors 115-212 s, 75-min pooled cut, 201-min threshold, quantile method) — 2026-12-14
  — `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (this repo)
- tool: claimed-to-land cycle-time wave-6 study (n=13, board ages 20.9-169.1 min, zone 85.8,
  170-min re-route constant) — 2026-12-14 —
  `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (this repo)
- tool: single-pass batch study (pass-plus-lag slow call, leg splitting, bound quoting,
  commit->LANDED 139-181 s, rejected age-orders-pass rule) — 2026-12-14 —
  `studies/git46-wave5-seat-latency-1214.md:86-89,105` (this repo)
- tool: claim-to-landed 04:13Z wave study (three-clock split, -05:00 committer-offset trap,
  115-121 s lag anchor n=2, seat-score debt) — 2026-12-14 —
  `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40,42-46` (this repo)
- tool: claim-latency scoreband study (claim instant NIC, `notes_of` drops event `at`,
  first-claim reducer debt) — 2026-12-14 —
  `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (this repo)
- tool: blocked-seat recovery wave-16 sibling study (same 6 row-id decodes, "3 recent fills"
  split 24m46s-54m36s and 4h07m27s-4h17m06s before the window, blocked13, probe bracket) —
  2026-12-14 — `studies/git13-blocked-seat-recovery-wave16-1214.md` (this repo)
- tool: claimed-to-land cycle-time wave-12 study on this seat (NO DATA: 0 commits in the
  13:15:50Z-13:16:37Z window; its row t_261214132044b000e5 is the git11 row of the wave-16
  cohort measured here) — 2026-12-14 —
  `studies/git11-claimed-to-land-cycle-time-wave12-1214.md` (this repo, commit 762162f)
- tool: zero-open seat detector study ("open" = todo+claimed+running) — 2026-12-10 —
  `studies/git22-zero-open-seat-detector-1210.md:25` (this repo)
- proven-math (flagged, not counted): ordinary median of a stated n; exclusive quantiles
  (`statistics.quantiles(n=4)`); elapsed-time arithmetic against stated bounds;
  52.33/52.37/22.68/245.33/245.45/255.03 min per-row ages; 192.97 = 245.33 - 52.37;
  124-147 s lag bracket; 12.2x = 255.03 / 20.9; 232.35 = 255.03 - 22.68; flow arithmetic
  (a stock changes only by entries minus exits).

## CHECK

Brief CHECK: `test -f studies/git11-claimed-to-land-cycle-time-wave16-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-claimed-to-land-cycle-time-wave16-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git11-claimed-to-land-cycle-time-wave16-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never committed).

## FILES

studies/git11-claimed-to-land-cycle-time-wave16-1214.md (new, this file only)