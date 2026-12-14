# SL-GOAL study: git4 claim-to-landed wave - latency and predictors for the 04:13Z wave (cycle373 fill2)

Slug: `git4-claim-to-landed-wave-1214` · Seat: git4 · Row: t_2612140703374fdb50 · Cycle: 373 fill2

Study date: 2026-12-14.

FILES: studies/git4-claim-to-landed-wave-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "for the 04:13Z wave's 50 claimed rows, what is the claim-to-LANDED latency distribution, and do seat score, row age, or fill round predict a slow landing?" Deliverable is one new file `studies/git4-claim-to-landed-wave-1214.md`; no code, no other study touched. This seat's allocation only; git8 owns prefill-row-outcomes and is not duplicated here.
- BEST: reuse-after-audit. Claim-leg splitting and censoring are owned by `studies/filing-claim-latency-1210.md` (2026-12-11) and `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14); seat-score integrity by `studies/seat-score-drift-1210.md` (2026-12-11); tier-B brief-clock discipline by `studies/git32-pulse-claim-lag-1214.md` (2026-12-14). Gap owned here: none of those measures a whole claimed wave's claim-to-LANDED distribution or ranks predictors of a slow landing inside one wave. Cycle372 fillA (git2, git10-29) and fillB (git30-50) briefs are cited as prior context only; their wave facets are not duplicated (gap-only, per this row's brief).
- DATA: measured 2026-12-14 in this checkout. Wave instant and the two named LANDED notes are brief-supplied (tier B, minute/second precision as quoted); filing times are row-id decoded (tier D, first 12 digits YYMMDDHHMMSS UTC); landing times are git committer times converted to UTC (tier C, `git log --all` %cI). No board database exists in this clone and hub per-row claim notes are HTTP-only, so the wave cohort is reconstructed seat-first from git (see Method) and labelled as a reconstruction, not a hub join. Seat score is not in this clone; only the one verified hub point and the cycle354 open-goal proxy from the git13 study are available.
- PLAN: (1) reconstruct the wave burst from git committer times; (2) define the seat-first cohort (n=50) matching the brief's 50 claimed rows, plus an all-commits sensitivity cohort (n=58); (3) band wave-to-landing latency by row age at wave, fill round, and seat-score proxy; (4) test each predictor within landing passes to expose confounding; (5) ranked rule for predicting slow landings with deciding numbers; (6) limits stated; (7) checker runs the brief CHECK, freshness tool and full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with per-band n + medians; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; `git status` shows only this file (pre-existing harness `opencode.json` edit excluded, never committed); full suite green.

## Question

At 2026-12-14T04:13Z a wave claimed 50 rows (this row's brief, tier B). How long from that claim
to LANDED did those rows take - what is the distribution, not just a mean - and which claim-time
facts predict the slow ones: the seat's score, the row's age when the wave claimed it, or its fill
round? From that: when should a leader call a wave row slow (and risk re-routing it) instead of
waiting for the landing pass that is coming?

Claim-to-LANDED must not be conflated with filed-to-LANDED. A row filed on 2026-12-13 and claimed
in the 04:13Z wave waited ~15 h before its claim clock even started (the three-clock trap named in
`studies/filing-claim-latency-1210.md`, 2026-12-11; `studies/git13-claim-latency-scoreband-1214.md:19,59`,
2026-12-14). Filed-to-landing medians below are reported only to expose that trap.

## Method

Row sets (all times UTC, recomputed this run with stdlib `datetime` from `git log --all`):

- **Wave instant (tier B):** 2026-12-14T04:13Z, minute precision, brief of this row. Every
  wave-to-landing latency therefore carries <1 min of instant uncertainty; medians are reported to
  0.1 min on that understanding.
- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS (`studies/git32-pulse-claim-lag-1214.md:29-34`,
  2026-12-14, for the tier discipline).
- **Landed-commit (tier C):** git committer time `%cI` converted to UTC. Committer offsets in this
  clone are -05:00; an unconverted reading is 5 h wrong (the two anchor rows below catch this).
- **LANDED note (tier B, anchor only):** the brief quotes both pre-fill rows landed at
  2026-12-14T06:59:50-53Z - git8 `t_261214063757f83bb1` and git4 `t_2612140637431a8f4e`. Their git
  commits are 2026-12-14T06:57:52Z (a71188a, git8) and 2026-12-14T06:57:55Z (50ec7df, git4), so the
  board LANDED note follows the commit by ~2 min (115-121 s allowing for the 3 s quoted window,
  n=2, outside the wave cohort). Wave latencies are therefore reported commit-anchored, with the
  note-anchored estimate stated separately in Results.

Cohorts:

- **Seat-first cohort (primary, n=50):** the first row-commit per git seat at/after the wave inside
  the first landing burst (2026-12-14T04:41:41Z to 05:13:19Z seat-first; next row-commit after a
  44 min gap at 05:57:42Z). This yields exactly 50 seats, git1-git50, matching the brief's "50
  claimed rows", and every seat-first row was filed at or before the wave (min filed-to-commit
  32.5 min), so no row needs a post-wave claim. The join claim->commit per row is inferred from
  seat + burst, not from a hub claim log (none exists in this clone); that inference is the main
  limit, priced by the sensitivity cohort below.
- **All-burst cohort (sensitivity, n=58):** every row-commit in the burst window. Eight seats
  (git1, git2, git3, git4, git5, git6, git7, git11) landed a second row inside the window; those
  second rows are excluded from the primary cohort and included here.

Bands:

- **Landing pass:** pass 1 = commits before 2026-12-14T04:45Z; pass 2 = commits from
  2026-12-14T04:56:47Z. The 04:44:50Z to 04:56:47Z gap (11.95 min) contains no seat-first commit
  (one non-row Feed commit at 04:52:59Z).
- **Row age at wave:** wave minus filed, banded >12 h / 3-12 h / 0-3 h.
- **Fill round:** commit-subject labels - `fill19*` (2026-12-13 studies), `fill1-cycle*`, `fill3`,
  `fill4` (2026-12-14 studies), and unlabelled engine rows filed 2026-12-14T04:08-04:12Z.
- **Seat-score proxy:** open-goal count at the cycle354 census (`studies/git13-claim-latency-scoreband-1214.md:39,48-51`,
  2026-12-14): band H = git13 (0 open, n=1 seat), band L = git9 and git33 (>=2 open, n=2 seats),
  band M = all other git seats (1 open, n=47 seats). The hub score itself is unavailable in-clone;
  the only verified hub point is git1 = 8.8 (`studies/seat-score-drift-1210.md:76`, 2026-12-11, via
  `studies/git13-claim-latency-scoreband-1214.md:37`, 2026-12-14).

Slow is defined as wave-to-commit >40 min, which in this wave is exactly pass 2 (pass-1 max 31.8,
pass-2 min 43.8; the 31.8-43.8 interval is empty).

## Results

### Distribution (seat-first cohort, n=50)

| Measure | n | Min | p25 | Median | p75 | Max | Mean |
|---|---:|---:|---:|---:|---:|---:|---:|
| Wave-to-commit (min) | 50 | 28.7 | 30.7 | 37.8 | 50.9 | 60.3 | 40.5 |
| Filed-to-commit (min) | 50 | 32.5 | 228.2 | 984.9 | 1014.9 | 1092.2 | 702.3 |
| Age at wave (min) | 50 | 3.8 | 199.4 | 933.7 | 984.1 | 1044.8 | 661.7 |

The age-at-wave p25/median split reflects the mix of 2026-12-13-filed and 2026-12-14-filed rows,
not a latency.

Reading: claim-to-landing (commit-anchored) is a **bimodal** distribution, not a bell. The median
37.8 min sits in the empty 31.8-43.8 gap between passes and describes almost no actual row. Note-
anchored estimate: add the ~2 min LANDED-note lag (n=2 anchor above) for a median of ~39.8 min;
pass medians ~32.7 and ~52.9 min. Filed-to-commit median 984.9 min measures the pre-wave queue
(mostly 2026-12-13 filings), not post-claim work - reporting it as claim latency would overstate
wave latency 26x (984.9 / 37.8).

### Landing passes (seat-first, n=50)

| Pass | Window (UTC, 2026-12-14) | n | Wave-to-commit median (min) | Range (min) |
|---|---|---:|---:|---:|
| Pass 1 | 04:41:41-04:44:50 | 25 | 30.7 | 28.7-31.8 |
| Pass 2 | 04:56:47-05:13:19 | 25 | 50.9 | 43.8-60.3 |

Pass 1 lands 25 rows inside a 3.1 min commit span; pass 2 lands the other 25 over 16.5 min. The
12.0 min empty interval (31.8 to 43.8) separates them perfectly at any threshold in between.

### Predictors (seat-first, n=50; slow = wave-to-commit >40 min = pass 2, n=25)

| Predictor band | n | Wave-to-commit median (min) | Range (min) | Slow (pass 2) |
|---|---:|---:|---:|---:|
| Age at wave >12 h | 32 | 45.2 | 29.2-60.3 | 21/32 (0.66) |
| Age at wave 3-12 h | 6 | 29.9 | 28.8-60.2 | 1/6 (0.17) |
| Age at wave 0-3 h | 12 | 31.2 | 28.7-51.7 | 3/12 (0.25) |
| Fill `fill19*` (2026-12-13) | 33 | 45.5 | 29.2-60.3 | 22/33 (0.67) |
| Fill `fill1-cycle*` (2026-12-14) | 6 | 29.8 | 29.1-48.1 | 1/6 (0.17) |
| Fill `fill3` (2026-12-14) | 2 | 30.4 | 29.5-31.4 | 0/2 (0.00) |
| Fill `fill4` (2026-12-14) | 4 | 29.8 | 28.8-31.4 | 0/4 (0.00) |
| Fill (none), engine 2026-12-14 | 5 | 31.8 | 28.7-51.7 | 2/5 (0.40) |
| Score proxy H (git13, 0 open) | 1 | 29.1 | 29.1 | 0/1 |
| Score proxy L (git9, git33, >=2 open) | 2 | 46.9 | 45.0-48.8 | 2/2 |
| Score proxy M (others, 1 open) | 47 | 31.8 | 28.7-60.3 | 23/47 (0.49) |

Claim-time classification of slow: predicting slow from `fill19*` gives TP22 FP11 FN3 TN14
(precision 0.67, recall 0.88); from age >12 h gives TP21 FP11 FN4 TN14 (precision 0.66, recall
0.84). Spearman rank correlation between age at wave and wave-to-commit is rho=0.147 (seat-first,
n=50) - weak. The one verified high-score seat, git1 = 8.8 (2026-12-11 point), landed seat-first
at 44.2 min in pass 2 - a direct counterexample to "high score lands fast" inside this wave.

### Within-pass check (the confounding test)

| Pass | Band | n | Median wave-to-commit (min) |
|---|---|---:|---:|
| 1 | Age >12 h / 3-12 h / 0-3 h | 11 / 5 / 9 | 31.0 / 29.1 / 29.9 |
| 1 | Fill `fill19*` / `fill1` / `fill3` / `fill4` / (none) | 11 / 5 / 2 / 4 / 3 | 31.0 / 29.6 / 30.4 / 29.8 / 31.1 |
| 2 | Age >12 h / 3-12 h / 0-3 h | 21 / 1 / 3 | 50.7 / 60.2 / 50.9 |
| 2 | Fill `fill19*` / `fill1` / (none) | 22 / 1 / 2 | 50.9 / 48.1 / 51.3 |

Inside a pass, age and fill medians overlap completely (pass 1 spans 29.1-31.1 across every band;
pass 2 spans 48.1-60.2 with n=1 cells). Age/fill only correlate with *which pass* a row lands in
(`fill19*` and >12 h rows are 66-67% pass 2; 2026-12-14-labelled `fill1`+`fill3`+`fill4` rows are
1/12 = 0.08 pass 2). Pass membership, not row age or fill work, sets the latency.

### Sensitivity (all-burst cohort, n=58)

Including the 8 second rows (git1, git2, git3, git4, git5, git6, git7, git11) moves the wave-to-
commit median from 37.8 to 44.7 min (range 28.7-60.6) because second rows land mostly in pass 2.
Pass separation, within-pass overlap, and the git1 counterexample are unchanged. If the brief's 50
claimed rows are not the seat-first rows, the honest median range is therefore 37.8-44.7 min, not a
point.

## Findings

F1. **A claimed wave lands in passes, not smoothly.** Seat-first rows split exactly 25/25 across
two commit bursts (wave+28.7-31.8 min and wave+43.8-60.3 min, 2026-12-14T04:41:41Z to 05:13:19Z),
separated by a 12.0 min empty interval. The overall median (37.8 min) falls in the gap and
describes no row; pass medians (30.7 / 50.9 min) are the usable numbers.

F2. **Row age does not predict claim-to-LANDED latency.** Rho=0.147 (n=50); within-pass age-band
medians overlap (pass 1: 29.1-31.0 min). Age predicts filed-to-commit (median 984.9 min) only
because it measures the pre-wave queue. Using age to call a claimed row slow at, say, wave+35 min
would re-route pass-2 rows that land at wave+44-60 min anyway.

F3. **Fill round is a weak claim-time prior, mediated by pass.** `fill19*` rows are 22/33 pass 2
versus 1/12 for 2026-12-14-labelled fill1/fill3/fill4 rows, but inside each pass fill medians are
indistinguishable. Precision of the `fill19*` slow prior is 0.67 - useful for ordering attention,
never sufficient alone to re-route.

F4. **Seat score is unmeasurable here and the one checkable point contradicts it.** Hub scores are
not in this clone (2026-12-11, `studies/seat-score-drift-1210.md:77`); the cycle354 proxy bands are
n=1 (H, 29.1 min, pass 1) and n=2 (L, median 46.9 min, both pass 2) against n=47 in M spanning
both passes. Git1, the only verified score (8.8), landed pass 2 at 44.2 min. No score threshold is
supported by this wave.

F5. **The actionable predictor appears only after pass 1 closes.** A row not landed by wave+31.8 min
was, in this wave, certainly a pass-2 row (25/25, min 43.8). Before that instant, the best claim-time
prior is right only 67% of the time (F3); after it, the wait-to-pass-2 prediction is exact.

## Ranked recipe: predicting slow landings in a claimed wave (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Judge slow by the landing pass, not by claim-time fields: a wave row still open when pass 1 closes (observed wave+31.8 min, n=25 landed) is a predicted pass-2 landing - expect it at wave+44-60 min and do not re-route or duplicate it before wave+61 min. Rows landed by wave+32 min are fast by definition.** | Perfect separation: pass-1 max 31.8 < pass-2 min 43.8 (12.0 min empty gap, n=50). Pass medians 30.7 vs 50.9 min. Re-routing at wave+35 min on pass membership alone would have hit 25 rows that all landed by wave+60.3 min. |
| 2 | **Use fill/age only as a claim-time prior for ordering the pass-2 watch list: `fill19*` or age >12 h rows first (slow rate 0.66-0.67), 2026-12-14-labelled rows last (0.08, 1/12). Never re-route on the prior alone.** | `fill19*` TP22 FP11 FN3 TN14, precision 0.67, recall 0.88; age >12 h precision 0.66. Within-pass medians overlap (F3), so the prior orders attention but proves nothing per row. |
| 3 | **Keep per-row claim and LANDED-note clocks in the hub export so the next wave study joins claim->LANDED directly instead of reconstructing seat-first from git.** (Existing debt: `notes_of` drops note `at`; no first-claim reducer - `studies/git13-claim-latency-scoreband-1214.md:38,86`, 2026-12-14.) | This study's primary join is inferred (seat-first from git); the sensitivity cohort moves the median 37.8 -> 44.7 min. Direct clocks would remove that 6.9 min ambiguity. |
| 4 (REJECTED) | **Predict slow from seat score.** | Proxy bands n=1/n=2/n=47 cannot support a threshold; the only verified high score (git1 = 8.8) landed slow-side at 44.2 min in pass 2. Revisit only with a hub score join per seat. |
| 5 (REJECTED) | **Predict slow from row age at claim.** | Rho=0.147; age-band slow rates 0.66/0.17/0.25 collapse to pass membership (F2). Age measures pre-claim queue (filed-to-commit median 984.9 min), not post-claim latency (median 37.8 min). |

Winner: rule 1. It is the only predictor that separates this wave exactly (25/25 at the 31.8-43.8
gap), it needs no hub data, and its action (wait one more pass, ~12-28 min, instead of re-routing)
is directly checkable at the next pass close. Rule 2 is sequenced under it as an ordering prior
only. Rules 4-5 are rejected on this wave's own numbers, not on taste.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next claimed wave, rows
open at (observed pass-1 close + 1 min) land in the following pass before wave+61 min equivalents,
i.e. the empty interval reappears; a re-route issued inside the gap for a row that then lands in
pass 2 counts as a false slow call against the rule.

## Limits / unscanned scope (stated honestly)

- The wave instant is minute-tier (tier B, brief of this row, 2026-12-14): all wave-to-landing
  latencies carry <1 min uncertainty from the instant alone.
- Landing times are git commits, not LANDED notes. The ~2 min commit-to-note lag is anchored on
  n=2 rows outside the wave (git8 `t_261214063757f83bb1`, git4 `t_2612140637431a8f4e`, brief-quoted
  2026-12-14T06:59:50-53Z vs commits 06:57:52Z/06:57:55Z); per-row note lags inside the wave are
  unscanned. Note-anchored wave medians in Results are labelled estimates.
- The seat-first join (first post-wave commit per seat = the row claimed at 04:13Z) is a
  reconstruction from git, not a hub claim log; no board export exists in this clone. The all-burst
  sensitivity (n=58, median 44.7 min) bounds the join risk. Eight second rows are enumerated in
  Method/Results and excluded from the primary cohort.
- A row claimed at 04:13Z that never landed in the burst window would be invisible to this
  reconstruction; all 50 git seats do have a first landing in the window, but non-git seats and any
  second claims per seat are unscanned beyond the sensitivity cohort.
- Seat score: hub values unreachable in-clone; proxy bands are a cycle354 census reading from
  earlier on 2026-12-14 (`studies/git13-claim-latency-scoreband-1214.md:39`), so H/L membership at
  04:13Z is itself an assumption (n=1 and n=2 seats). Fill labels are commit-subject strings.
- Single wave, single date (2026-12-14). Pass timing (28.7/43.8 min edges) is this wave's
  observation; rule 1's +32/+61 min thresholds must be re-read per wave from that wave's pass
  close, not carried as constants.
- Cycle372 fillA/fillB rows (git2, git10-29, git30-50) were still todo at this row's filing freeze
  per the brief and are deliberately not analysed here; git8's prefill-row-outcomes allocation owns
  pre-fill vs refill outcomes and is not duplicated.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_2612140703374fdb50 (04:13Z wave, 50 claimed rows; pre-fill landings 2026-12-14T06:59:50-53Z; backlog probe 2026-12-14T07:03:10Z, 48 git todo / 0 claimed git / 0 blocked git; cycle372 fillA/fillB still todo) — 2026-12-14 — row t_2612140703374fdb50 brief (hub, quoted in Method/Limits)
- tool: `git log --all` committer times (`%cI` to UTC) and commit subjects in this checkout (burst 2026-12-14T04:41:41Z-05:13:37Z; anchors a71188a 06:57:52Z git8, 50ec7df 06:57:55Z git4) — 2026-12-14 — this repo, recomputed this run
- tool: `burst/supervisor.py` cadence constants via the git13 study (`NAP_S=60`, `AGENT_S=3600`, `TEST_S=600`) — 2026-12-10 — `studies/git13-claim-latency-scoreband-1214.md:40,63` (this repo)
- method: claim-latency by seat-score-band study (leg split, cycle354 census proxy bands H/M/L n=1/47/2, derived-median labelling) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md` (this repo), row t_2612140010458214fa
- method: seat-score drift study (agent-table HTTP-only, only verified point git1 = 8.8 landed/done_7d 28/28) — 2026-12-11 — `studies/seat-score-drift-1210.md` (this repo), row t_26121023423301bba9
- method: filing-claim latency study (three-clock split, censoring discipline) — 2026-12-11 — `studies/filing-claim-latency-1210.md` (this repo), via `studies/git13-claim-latency-scoreband-1214.md:24,59`
- method: pulse-claim-lag study (tier-B brief clocks + row-id filed decode discipline, backlog snapshot reading) — 2026-12-14 — `studies/git32-pulse-claim-lag-1214.md` (this repo), row t_2612140235159d8121

In-threshold tally: 7 dated rows, all 2026-12-10 to 2026-12-14 (within 60 days for tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git4-claim-to-landed-wave-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-claim-to-landed-wave-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git4-claim-to-landed-wave-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git4-claim-to-landed-wave-1214.md` added (the pre-existing harness `opencode.json` edit is excluded, never committed).

## FILES

studies/git4-claim-to-landed-wave-1214.md (new, this file only)
