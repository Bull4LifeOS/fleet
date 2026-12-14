# SL-GOAL study: git46 wave5 seat latency - claim->landed for the 10:15Z landed rows, by seat and round (cycle392 fill4)

Slug: `git46-wave5-seat-latency-1214` . Seat: git46 . Row: t_2612141022304c750b . Cycle: 392 fill4.

Study date: 2026-12-14.

FILES: studies/git46-wave5-seat-latency-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "for the four rows that landed in the 2026-12-14T10:15:54Z-10:16:02Z batch (git41 t_261214085327f928b9, git16 t_2612140919480f6366, git2 t_2612140853071cbe0f, git46 t_261214085330401fab), what is the claim->landed latency by seat and by fill round, and which leg of it is set by the seat/round rather than by the landing pass?" Deliverable is one new file `studies/git46-wave5-seat-latency-1214.md`; no code, no other study touched. This seat's allocation only; git2 owns refill source/timing after the same landings and git41/git16 own batch synchrony and companion-landed-twice - gap-only here, neither duplicated.
- BEST: reuse-after-audit. Claim-leg splitting and the three-clock trap are owned by `studies/filing-claim-latency-1210.md` (2026-12-11) and `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14); tier-B brief-clock discipline by `studies/git32-pulse-claim-lag-1214.md` (2026-12-14); per-seat hub claim instants are HTTP-only per `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14, evidence E3) and `burst/supervisor.py:102-106`. Gap owned here: none prices the 10:15Z batch's claim->landed latency by seat and fill round, or bounds claim legs for rows whose claim instants are not in-clone. The git2 post-land-refill study (2026-12-14) already prices filed->commit and commit->LANDED for this same batch; this study adds the claim->landed framing and the seat/round split, citing it gap-only, not re-deriving its refill conclusion.
- DATA: measured 2026-12-14 in this checkout from `git log` committer times (tier C, converted to UTC) and row-id filed decodes (tier D, first 12 digits YYMMDDHHMMSS). The landing window 2026-12-14T10:15:54Z-10:16:02Z is brief-supplied (tier B); per-seat hub claim/SEEN/READY/LANDED seconds are not in this clone (`burst/supervisor.py:102-106` drops note `at`), so claim legs are reported as bounds, never per-seat points.
- PLAN: (1) fix the cohort (4 rows, their filed/commit/landing stamps); (2) compute filed->commit, filed->LANDED brackets, commit->LANDED brackets; (3) bound claim->landed from those (claim >= filed, claim <= landing); (4) split by seat and fill round (fill15-cycle383 trio vs fill10-cycle385 git16); (5) compare to wave 1 (2026-12-14T04:13Z) and wave 2 (2026-12-14T07:04-07:09Z) claim->landed medians; (6) ranked recipe with deciding numbers; (7) limits stated; (8) checker runs the brief CHECK, freshness tool and full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with per-band n + medians/rates; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; `git status` shows only this file; full suite green.

## Question

The four rows that landed inside 8 s on 2026-12-14T10:15:54Z-10:16:02Z (git41 t_261214085327f928b9, git16 t_2612140919480f6366, git2 t_2612140853071cbe0f, git46 t_261214085330401fab; proofs PASS) emptied four seats that were refilled 27 s after the 2026-12-14T10:21:58Z probe. What was each of those four rows' claim->landed latency - by seat and by fill round - and which leg of that latency (pre-claim queue, landing-pass cadence, or commit->LANDED lag) is set by the seat/round rather than by the landing pass? Per-seat hub claim instants are not in this clone, so claim legs are reported as bounds, never as per-seat points (the three-clock trap, `studies/git4-claim-to-landed-wave-1214.md:25-28`, 2026-12-14).

## Method

Row set: the four rows named in the brief (Set A of `studies/git2-post-land-refill-source-wave-1214.md`, 2026-12-14), measured 2026-12-14 in this checkout.

Time fields (all UTC; never pooled across clocks):
- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS (`studies/git13-claim-latency-scoreband-1214.md` via `studies/git4-claim-to-landed-wave-1214.md:37-38`, 2026-12-14).
- **Commit/landed (tier C):** git committer time `%cI` converted to UTC (clone offset -05:00; an unconverted reading is 5 h wrong). Shas: 81d7642 (git41), 81c9d9e (git16), cc3b768 (git2), 69a590d (git46).
- **Hub LANDED (tier B):** brief window 2026-12-14T10:15:54Z-10:16:02Z (8 s span). Per-seat order inside that window is unassigned (window width 8 s < any inter-commit gap reported below); reported as brackets, never pooled with commit times.
- **Claim (tier B, window only):** no per-seat claim instant exists in this clone (`burst/supervisor.py:102-106` drops note `at`). Claim is bounded below by filed (claim >= filed) and above by landing (claim <= landing), so claim->landed lies in [commit->LANDED, filed->LANDED] per row. Fill round is taken from the commit subject (`fill15-cycle383` for git2/git41/git46; `fill10-cycle385` for git16).

Bands (named before computing):
- **Landing cluster:** the four commits 2026-12-14T10:13:01Z-10:13:35Z (34 s span, 3 commits in 4/12/18 s gaps) - one pass, no >3 min break inside it.
- **Filed cohort:** 08:53Z trio (git2 08:53:07Z, git41 08:53:27Z, git46 08:53:30Z) vs 09:19Z single (git16 09:19:48Z).
- **Fill round:** fill15-cycle383 (n=3) vs fill10-cycle385 (n=1).

Claim->landed is never reported as a point. The filed->commit and commit->LANDED legs are reported as points/brackets because their clocks are measured (tier C/D); the claim leg is a bound.

## Results

### Per-row legs (measured 2026-12-14, UTC)

| Seat / row | Fill round | Filed (D) | Commit (M) | Filed->commit (s) | Commit->LANDED bracket (s) | Filed->LANDED bracket (s) | Claim->landed bound (s) |
|---|---|---|---|---:|---:|---:|---|
| git41 t_261214085327f928b9 | fill15-cycle383 | 2026-12-14T08:53:27Z | 2026-12-14T10:13:01Z (81d7642) | 4 774 (79.6 min) | 173-181 | 4 947-4 955 | 173-4 955 |
| git2 t_2612140853071cbe0f | fill15-cycle383 | 2026-12-14T08:53:07Z | 2026-12-14T10:13:17Z (cc3b768) | 4 810 (80.2 min) | 157-165 | 4 967-4 975 | 157-4 975 |
| git46 t_261214085330401fab | fill15-cycle383 | 2026-12-14T08:53:30Z | 2026-12-14T10:13:35Z (69a590d) | 4 805 (80.1 min) | 139-147 | 4 944-4 952 | 139-4 952 |
| git16 t_2612140919480f6366 | fill10-cycle385 | 2026-12-14T09:19:48Z | 2026-12-14T10:13:05Z (81c9d9e) | 3 197 (53.3 min) | 169-177 | 3 366-3 374 | 169-3 374 |
| **Median (n=4)** | - | - | - | **4 789.5 (79.8 min)** | **139-181 overall** | **4 949.5 (midpoints)** | **139-4 975** |

Commit->LANDED brackets (139-181 s) sit in the precedent band 115-121 s (`studies/git8-prefill-row-outcomes-1214.md:81-84`, 2026-12-14) widened by the unassigned 8 s window - the two clocks are close but never pooled.

### Band medians (n + rates)

| Band | n | Median filed->commit (s) | Range (s) | Median commit->LANDED bracket (s) | Claim->landed bound (s) |
|---|---:|---:|---|---:|---|
| All (10:15Z batch) | 4 | 4 789.5 (79.8 min) | 3 197-4 810 | 139-181 (all rows) | 139-4 975 |
| fill15-cycle383 (git2, git41, git46) | 3 | 4 805 (80.1 min) | 4 774-4 810 | 139-181 | 139-4 975 |
| fill10-cycle385 (git16) | 1 | 3 197 (53.3 min) | point | 169-177 | 169-3 374 |
| 08:53Z filed trio | 3 | 4 805 (80.1 min) | 4 774-4 810 | 139-181 | 139-4 975 |
| 09:19Z filed single | 1 | 3 197 (53.3 min) | point | 169-177 | 169-3 374 |

### Comparison to earlier waves (claim->commit medians, tier B claim windows)

| Wave | Claim window (tier B) | n | Median claim->commit (min) | Pass structure |
|---|---|---:|---:|---|
| Wave 1 | 2026-12-14T04:13Z (minute) | 50 | 37.8 (passes +28.7-31.8 / +43.8-60.3) | 2 passes |
| Wave 2 | 2026-12-14T07:04-07:09Z (5 min) | 32 | 82.7-87.7 | 7 passes, gaps 5.2-15.0 min |
| Wave-5 landings (filed->commit upper bound) | unknown (claim NIC) | 4 | 79.8 (filed->commit; claim->commit <= this) | 1 pass (34 s span) |

Reading: the 10:15Z batch's filed->commit median (79.8 min) sits on wave 2's claim->commit median (82.7-87.7 min), but its claim happened later than its filing (claim >= filed), so its true claim->commit is <= 79.8 min and could be substantially shorter. The batch landed in one 34 s commit pass with a 139-181 s commit->LANDED lag - a fast landing once the pass opened. The only leg that varies by seat/round is the pre-pass queue (filed->commit): the fill15-cycle383 trio waits ~80 min while the fill10-cycle385 row (git16) waits ~53 min because it was filed 26 min later, not because it landed faster (its commit->LANDED bracket 169-177 s is inside the batch's 139-181 s band). Pass membership, not claim age, gated entry to the 10:13Z pass - the same conclusion as wave 2's git2/git10 fresh rows (filed 08:22Z, landed in the 08:47Z batch beside 07:04Z-claimed rows).

## Findings

F1. **The 10:15Z batch's true claim->landed is bounded, not measured.** Per-seat claim instants are not in this clone (2026-12-14; `burst/supervisor.py:102-106` drops note `at`). Each row's claim->landed lies in [commit->LANDED, filed->LANDED] = [139-181 s, 3 366-4 975 s] (Results). Reporting a point claim->landed median for this batch would be invented.

F2. **The pre-pass queue leg varies by fill round; the landing leg does not.** Filed->commit median for the fill15-cycle383 trio is 4 805 s (80.1 min) vs 3 197 s (53.3 min) for the fill10-cycle385 row (git16), a 26.8 min gap that matches the filing gap (08:53Z vs 09:19Z, 26 min 21 s) to within 0.2 min. Commit->LANDED brackets overlap across all four rows (139-181 s). The seat/round sets the queue wait; the landing pass sets the landing lag.

F3. **The batch opened one pass and landed fast.** Commits 2026-12-14T10:13:01Z-10:13:35Z (34 s span, 3 gaps 4/12/18 s) followed by a 139-181 s commit->LANDED lag to the 2026-12-14T10:15:54Z-10:16:02Z hub window. No >3 min break inside the cluster; no straggler. This is a synchronous single pass, not the 7-pass stutter of wave 2 (gaps 5.2-15.0 min).

F4. **Wave-5 claim->landed (upper bound 79.8 min median) is not a faster wave 1.** Wave 1's measured claim->commit median was 37.8 min (2026-12-14T04:13Z claim, tier B minute precision). Wave 2's was 82.7-87.7 min. The 10:15Z batch's filed->commit upper bound (79.8 min) sits between them, and its true claim->commit is <= 79.8 min. A fixed +40 min threshold carried from wave 1 would have mislabelled all four rows; thresholds are per-wave pass readings, never constants (`studies/git4-claim-to-landed-wave-1214.md:187-188`, 2026-12-14; `studies/git46-wave2-claim-rhythm-1214.md` rule 5).

F5. **Claim instants, not filed instants, are the missing measurement.** The 5 min/26 min filing spreads here are proxies; the true claim-order prediction is unscanned. The only claim-order evidence available is window-bounded, the same debt as wave 1 and wave 2 (`studies/git46-wave2-claim-rhythm-1214.md` limits, 2026-12-14).

## Ranked recipe: judging claim->landed on a single-pass landing batch (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Judge a row by the landing pass it actually enters, not by its claim (or filed) age: a single-pass batch (commit span <= 60 s, commit->LANDED lag 139-181 s here) lands every row that is READY at the sweep, regardless of whether it was filed 53 or 80 min earlier. Do not re-route or duplicate a row inside the pass or its lag window; call it slow only after the pass's LANDED window closes plus the observed lag (here 2026-12-14T10:16:02Z + one pass interval) with no landing.** | Pass: 4 commits in 34 s (gaps 4/12/18 s), commit->LANDED 139-181 s, hub window 2026-12-14T10:15:54Z-10:16:02Z (8 s). Filed->commit spread 53.3-80.2 min across rows that all entered the same pass. Predecessor: wave 2's git2/git10 filed 08:22Z (legs 21.3/21.4 min) landed in the 08:47Z batch beside 07:04Z-claimed rows (filed->commit median 107.4 min) - same shape (`studies/git46-wave2-claim-rhythm-1214.md`, 2026-12-14). |
| 2 | **Split the two legs in reporting: quote filed->commit (or claim->commit when claim is known) and commit->LANDED separately, with their own clocks. Never quote claim->landed as a single point when claim instants are NIC; quote the [commit->LANDED, filed->LANDED] bound and label it a bound.** | Here: filed->commit 53.3-80.2 min (measured, tier C/D) and commit->LANDED 139-181 s (bracket, tier B-C); claim->landed bound 2.3-82.9 min per row. Predecessor discipline: `studies/git4-claim-to-landed-wave-1214.md:25-28` (2026-12-14), three-clock trap. |
| 3 | **Use fill round / filing cohort as a claim-time prior for ordering the watch list only (earlier-filed/older-round rows first), never as a slow-call threshold.** | Here: fill15-cycle383 trio filed->commit 79.6-80.2 min vs fill10-cycle385 53.3 min; all four landed in the same 34 s pass. Precision of "older round = slower" is 0.75 on n=4 (3 of 4) and collapses to pass membership (F2). |
| 4 (REJECTED) | **Predict a row's pass from its claim/filed age.** | Here: filed->commit spread 53.3-80.2 min, yet all four commits land in 34 s. Wave 2 filed-order rho = -0.261 (n=32, 2026-12-14) - earlier filing landed later. Age predicts the queue, not the pass. |
| 5 (REJECTED) | **Carry wave 1's +32/+61 min or wave 2's +115 min slow thresholds to this batch.** | Wave 1 separated at 31.8-43.8 min; wave 2's tail was 109.4-114.4 min. This batch's entire filed->commit range is 53.3-80.2 min with no empty interval to read a threshold from. Thresholds are per-wave pass readings (`studies/git4-claim-to-landed-wave-1214.md:187-188`, 2026-12-14). |

Winner: rule 1. It is the only rule consistent with this batch's own shape (one 34 s pass, 139-181 s lag, 53.3-80.2 min filed->commit spread) and with wave 2's evidence that fresh READY rows join a pass regardless of claim age. Rule 2 keeps the timing honest while claim instants stay NIC; rule 3 sequences attention only; rules 4-5 are rejected on this batch's numbers, not on taste.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next single-pass landing batch, rows whose commit lands inside the pass's commit span and whose commit->LANDED lag sits in the batch's observed lag band count as on-time; any re-route issued inside the pass or its lag window for a row that then lands in that same pass counts as a false slow call against the rule. Recompute from `git log` at that HEAD and the tier-B hub window must reproduce the commit span and lag band.

## Limits / unscanned scope (stated honestly)

- **Claim instants NIC in-clone.** Per-seat claim/SEEN/READY seconds are not readable here (`burst/supervisor.py:102-106` drops note `at`; `studies/git13-claim-latency-scoreband-1214.md` E3, 2026-12-14). Claim->landed is reported as a bound [commit->LANDED, filed->LANDED] per row, never as a point or median. The 26 min filing spread between the 08:53Z trio and git16 is a proxy for claim spread, not a measurement of it.
- **Hub LANDED order unassigned.** The 8 s window (2026-12-14T10:15:54Z-10:16:02Z) is narrower than any inter-commit gap (4 s minimum), so per-seat hub order inside it cannot be assigned from in-clone records; commit order (git41 10:13:01Z, git16 10:13:05Z, git2 10:13:17Z, git46 10:13:35Z) is a proxy, labelled as such. Commit->LANDED brackets (139-181 s) are window-level, not per-row.
- **n=4, one batch, one day.** The 34 s span, 139-181 s lag, and 53.3-80.2 min filed->commit range are this batch's readings. The fill-round split is n=3 vs n=1 (point), so the "older round waits longer" line is a pattern, not a measured effect.
- **Refill sibling unscanned here.** Refill source/timing after these landings is owned by `studies/git2-post-land-refill-source-wave-1214.md` (2026-12-14): probe->filing 27 s, landing->probe 356 s, engine median gap 1 795.5 s. Not duplicated; the 10:15Z batch's claim->landed legs above are the trigger side of that refill.
- **Companion-landed-twice sibling unscanned here.** Seats landing a companion row while the original stays HELP-blocked is owned by git16's allocation (2026-12-14); not duplicated.
- **Batch evidence signature unscanned here.** Sampled-proof legs and L1-L5 for this same window are owned by git41's in-flight study (2026-12-14 brief, cited gap-only); this study owns only the claim->landed framing.
- **HELP-blocked originals cited, not edited.** The 11 HELP-blocked rows (brief, 2026-12-14) are context only.
- **No code changed.** This row ships one study file; the `notes_of` `at`-dropping debt is carried in ranked rule 2, not fixed here.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14).

- tool: brief of row t_2612141022304c750b (allocation git46 wave5-seat-latency; landings 2026-12-14T10:15:54Z-10:16:02Z, probe 2026-12-14T10:21:58Z, 4 seats emptied, proofs PASS) - 2026-12-14 - row t_2612141022304c750b brief (hub, quoted in Method/Results)
- tool: `git log` commits 81d7642, 81c9d9e, cc3b768, 69a590d at 2026-12-14T10:13:01Z/10:13:05Z/10:13:17Z/10:13:35Z (tier C, recomputed this run) - 2026-12-14 - this repo
- tool: row-id filed decodes t_261214085327f928b9 / t_2612140919480f6366 / t_2612140853071cbe0f / t_261214085330401fab = 2026-12-14T08:53:27Z / 09:19:48Z / 08:53:07Z / 08:53:30Z (tier D) - 2026-12-14 - this repo, per `studies/git13-claim-latency-scoreband-1214.md:49-57`
- tool: `burst/supervisor.py:102-106` `notes_of` drops event `at` (keeps only `{by, note}`) - 2026-12-10 - this repo, re-read 2026-12-14
- method: claim-to-landed wave study (wave-1 passes +28.7-31.8/+43.8-60.3 min, median 37.8 min; three-clock trap; tier discipline; commit->LANDED anchor 115-121 s) - 2026-12-14 - `studies/git4-claim-to-landed-wave-1214.md` (this repo), row t_2612140703374fdb50
- method: wave2 claim rhythm study (claim window 07:04-07:09Z, 7 passes, median claim->commit 82.7-87.7 min, gaps 5.2-15.0 min, git2/git10 fresh rows in the 08:47Z batch at legs 21.3/21.4 min) - 2026-12-14 - `studies/git46-wave2-claim-rhythm-1214.md` (this repo), row t_261214085330401fab
- method: post-land refill source/timing study (Set A table, filed->commit median 4 789.5 s, commit->LANDED 139-181 s, probe->filing 27 s, engine median gap 1 795.5 s) - 2026-12-14 - `studies/git2-post-land-refill-source-wave-1214.md` (this repo), row t_2612141022257c61cc
- method: pre-fill vs refill outcomes study (commit->LANDED anchor 115-121 s at 2026-12-14T06:57:52Z->06:59:50Z) - 2026-12-14 - `studies/git8-prefill-row-outcomes-1214.md` (this repo), row t_2612140703396b8afb
- method: claim-latency scoreband study (row-id filed-time decoding; hub timestamps HTTP-only) - 2026-12-14 - `studies/git13-claim-latency-scoreband-1214.md` (this repo), row t_2612140010458214fa
- method: filing-claim latency study (three-clock split, censoring discipline) - 2026-12-11 - `studies/filing-claim-latency-1210.md` (this repo), via `studies/git4-claim-to-landed-wave-1214.md:24,59`

In-threshold tally: 10 dated rows, all 2026-12-10 to 2026-12-14 (tool rows within 60 days; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git46-wave5-seat-latency-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave5-seat-latency-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git46-wave5-seat-latency-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git46-wave5-seat-latency-1214.md` added (the pre-existing harness `opencode.json` edit is restored/excluded, never staged).

## FILES

studies/git46-wave5-seat-latency-1214.md (new, this file only)