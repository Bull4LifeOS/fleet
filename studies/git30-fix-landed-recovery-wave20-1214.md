# git30 fix-landed-recovery-wave20 1214: wave-20 is a zero-recovery wave - 0/5 evidenced FIX recoveries while 4/5 landings sit inside wave-7's FIX age band (batch of 15:28Z)

Study date: 2026-12-14

Slug: `git30-fix-landed-recovery-wave20-1214` · Seat: git30 · This row: `t_261214154042f9a03e`
(SL-GOAL fill5 cycle417; filed 2026-12-14T15:40:42Z, tier D) · Scope: of the five rows that
landed git in the wave-20 batch (hub LANDED window 2026-12-14T15:30:51-15:31:09Z, tier B;
git committer window 2026-12-14T15:28:14-24Z, tier M), which ones came back from a FIX, how
did they recover (rounds and delivery form), and how much of the recovery is readable
in-clone when the hub FIX/READY seconds are not?

Gap-only vs the wave-20 siblings (cite landed rows, do not duplicate): git26
(`studies/git26-squash-share-wave20-1214.md`, landed `b751c51` 2026-12-14T18:13:24Z on main)
owns the form/evidence/composition share and pace of this batch (5/5 squash-form, 117/117
cumulative); git29 (`studies/git29-fix-to-landed-wave20-1214.md`, row
`t_261214154040154fbd`, in flight at this freeze) owns the FIX->READY->LANDED leg
decomposition (rounds survived, rework legs, the censoring/bracket discipline); git23
(verdict-wave20-ordering) owns verdict order, git28 (seat-wave20-pace) owns seat pace. This
file owns the recovery classification - which landings are FIX recoveries, by which form,
at which round - and the one deciding rule. It cites the siblings instead of re-deriving
their legs; git29's numbers are cited as in flight, not as landed evidence.

FILES: studies/git30-fix-landed-recovery-wave20-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git30-fix-landed-recovery-wave20-1214.md` answering the
  fill5 cycle417 git30 allocation: FIX->LANDED recovery on the wave-20 cohort (the five
  landings emptied from seats git23/26/28/29/30 at hub LANDED
  2026-12-14T15:30:51-15:31:09Z, tier B). Done-when: question; method (row sets + time fields
  + bands); results table (n + medians/rates); ranked recipe with deciding numbers;
  limits/unscanned scope; >=5 dated citations; full suite green; only this file in the
  committed diff.
- **BEST:** Reuse the house method this slug already has, not a new one: the wave-6 and
  wave-7 git30 studies (`studies/git30-fix-landed-recovery-wave6-1214.md` and
  `studies/git30-fix-landed-recovery-wave7-1214.md`, both 2026-12-14, wave-7 landed
  `fd10910` at 15:28:14Z - itself a wave-20 landing) fix the classification rule: a landing
  counts as a FIX recovery only when its own landed content carries the round-1 FIX (a
  `## FIX answer` section or a round-1-FIX test docstring); filed->squash ages come from
  row-id decode (tier D) plus git committer times (tier M); hub FIX/READY note seconds are
  NIC because `burst/supervisor.py:102-106` `notes_of` drops the event `at`; the recipe is
  scored. Gap this file fills: no row has classified the wave-20 landings by FIX recovery,
  and wave-20 is the first measured batch that lets the age trap be tested directly - 4 of
  5 landings sit inside wave-7's FIX age band (9518-12872 s) with zero own-row FIX markers.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `bc4c772801e` (committer
  2026-12-14T17:08:42Z) with stdlib `datetime` and `git` reads (`%cI` normalised to UTC
  with `TZ=UTC`, `--first-parent`, `rev-list --parents`, `log --all --grep=<row>`,
  `for-each-ref`, `fsck --unreachable --no-reflogs`, `show --numstat`), audit freeze
  2026-12-14T18:52Z. The five wave-20 squashes are one contiguous first-parent run,
  2026-12-14T15:28:14-24Z. The brief's hub window 15:30:51-15:31:09Z is tier B; per-row hub
  FIX/READY note seconds are NIC in this clone (no board export; `notes_of` drops `at`). The
  five fills' brief texts are NIC in this clone, so per-fill FILES shapes are unmeasured for
  the five wave-20 rows; the cycle417 shape is measured verbatim from this row's own brief
  (tier M).
- **PLAN:** (1) fix the wave-20 cohort by the five squashes and the tier-B hub window;
  (2) decode each row-id filing time and compute filed->squash with stdlib `datetime`;
  (3) classify each landing by delivery form and by own-row FIX evidence (verbatim scan for
  `## FIX answer` / round-1-FIX markers, case-insensitive sweep to catch all `fix` hits);
  (4) count main first-parent commits and branch refs naming each row, plus unreachable
  objects, to bound rounds without hub seconds; (5) test the age trap against wave-7's
  cited FIX band; (6) re-measure `files_of` on the cycle417 brief shape and check whether
  one same-shape row has landed clean; (7) score a ranked recipe; (8) checker sub-agent
  runs the brief CHECK, freshness and the full suite; (9) commit only this file.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row
  sets + time fields + bands) present; results table with n + medians/rates (NIC stated
  where a leg cannot be computed); ranked recipe with deciding numbers; limits/unscanned
  scope stated; freshness exit 0; only this file in the committed diff; full suite green.

The kit preamble names `tools/test_study_door.py` as the FIRST-GO check for this note;
re-measured 2026-12-14 this run, `tools/` holds only `study_freshness_check.py`, so per
in-tree precedent (`studies/git26-squash-share-wave20-1214.md` and
`studies/git29-fix-to-landed-wave20-1214.md`, both 2026-12-14) the note ships inside the
deliverable; no door pass is claimed.

## Question

For the five rows landed in the wave-20 batch of 2026-12-14 (git committer window
15:28:14-24Z, tier M; hub LANDED window 15:30:51-15:31:09Z, tier B), which landings came
back from a FIX, what did the recovery path look like (rounds survived, what changed in
the delivery form), and how much of the recovery is measurable in-clone when the hub
FIX/READY seconds are not? Which single rule should a lead apply at the next wave so a
zero-recovery batch is not misread as a recovering one - and so a real recovery is not
priced by the wrong clock?

One-line answer: **wave-20 is a zero-recovery wave - 0 of 5 landings (0%) carry an own-row
FIX marker, 5/5 are named by exactly one main first-parent commit with 0 branch refs and 0
unreachable objects, and 5/5 landed in the allocated studies/ `.md` form - yet the age
trap is stronger than ever: 4 of the 5 filed->squash ages (9944-11674 s) sit inside
wave-7's FIX-recovery band (9518-12872 s), so age would have read 4/5 as recovery
suspects. The FIX leg itself is NIC; the deciding feature is own-row markers plus the main
first-parent commit count, never age. DECIDED: classify recoveries by markers + naming
commit count, and quote (rounds evidenced, form, cohort median lag) instead of any
FIX->LANDED point (ranked rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, Mq =
quoted inside a landed carrier, B = brief/hub relayed, D = derived from the row id,
NIC = not in clone):

- **Set W20 — wave-20 landed cohort (tier M + D, n=5 rows / 5 seats, 2026-12-14).** The
  five commits on main's first-parent line, 2026-12-14T15:28:14-24Z (10 s span, one pass;
  each single-parent, re-measured this run: `rev-list --parents` = 2 words per commit),
  one per landed row: git30 `fd10910fa` 15:28:14Z, git29 `4ad3eac3` 15:28:16Z, git26
  `e2be85bd` 15:28:19Z, git28 `b44780f5` 15:28:22Z, git23 `3869654b` 15:28:24Z. Row ids
  decode to filing times (tier D): git23 12:13:50Z, git26 12:13:54Z, git30 12:13:55Z
  (three fill23-cycle396 rows), git28 12:42:38Z (fill4-cycle399), git29 14:51:09Z
  (fill2-cycle412). Time fields: `t(filed)` = row-id decode, `t(squash)` = commit committer
  time (`%cI` to UTC), `age` = squash - filed. `t(FIX)` and `t(re-READY)` are NIC (below).
  git26's landed wave-20 study measured the same five commits independently and reports
  the same window, parent counts and cohort lags (cited, not re-derived).
- **Set F — evidenced FIX recoveries (tier Mq, n=0).** Empty by measurement. A landing
  counts as a FIX recovery only if its own landed content carries the round-1 FIX, the
  house criterion the wave-6 and wave-7 git30 studies fixed: a
  `## FIX answer (burst_lander round 1 ...)` section, or a round-1-FIX test docstring.
  A case-insensitive sweep for `fix` over all five landed carriers returned 102/3/4/4/6
  hits (git30/git29/git26/git28/git23), read line by line on 2026-12-14: every hit is
  prose (`fix the cohort`, `prefix`, `a fixed number of passes`, an `SL-X fix-check` row
  type, or the wave-7 study's own description of this criterion) - none is an own-row FIX
  marker for its own row.
- **Set N — no-FIX landings (tier M + D, n=5).** All five delivered `studies/*.md`, the
  allocated form, one file per row, deletions 0/5, insertions 169-389. A studies-only diff
  that drew an outside-FILES FIX would have had to change form to land, so landing in the
  allocated form is evidence of no form-changing FIX (not proof of zero FIX notes, see
  Limits).
- **Set R — rounds evidence (tier M, n=5).** `git log --all --grep=<row>` names each row
  id exactly once (5/5 count = 1); `git for-each-ref` shows 0 `burst/<row>` refs for the
  five ids; `git fsck --unreachable --no-reflogs` returns 0 unreachable commits naming any
  of the five ids; `git log origin/main -- studies/<file>` shows exactly 1 commit per file
  (no post-landing edit, no post-landing FIX). All measured 2026-12-14.
- **Set C — context, never pooled (tier Mq/B, 2026-12-14).** The wave-7 cohort
  (`studies/git30-fix-landed-recovery-wave7-1214.md`, landed `fd10910` 15:28:14Z): 4/15
  landings (26.7%) evidenced FIX recoveries, all test carriers, all landed on round 2 by a
  form change; filed->squash ceiling 9518-12872 s (median 10616.5 s); 15/15 named by
  exactly one commit; the 8 fill18 refills 1396-1451 s and the three long-lived non-FIX
  rows 5736-9304 s. git47 carrier
  (`tests/test_git47_post_fix_ready_quality_1214.py`): form changes 7/7 PASS vs
  identical-form repeats 0/8 PASS; FIX->re-READY 911 s (n=4), FIX->LANDED median 1603 s
  (n=4). git39 carrier (`tests/test_git39_fix_to_ready_cycle_time_1214.py`): FIX->READY
  median 1274 s (n=13), G1-quoted outside-FILES 548 s (n=6), G7 1597.5 s (n=4). git26's
  landed wave-20 study: 5/5 squash-form, 117/117 cumulative across five measured windows,
  cohort lags 194.42 / 165.73 / 37.12 min, squash->hub offset 157-165 s. git29's in-flight
  wave-20 study (row `t_261214154040154fbd`, freeze 2026-12-14T18:06:53Z) reports 0/5
  evidenced rounds on the same cohort - cited as in flight, not as landed evidence.
- **Bands.** Delivery form (study `.md` vs other); FIX evidence (own-row marker vs none);
  round (1 vs 2 vs >=3 vs HELP); filing cohort (12:13Z fill23-cycle396 n=3 vs 12:42Z
  cycle399 n=1 vs 14:51Z cycle412 n=1); age band relative to wave-7's FIX band
  (9518-12872 s in vs out); study-file gauge (materialized vs deferred); FILES parse shape
  (verbatim cycle417 vs plain path vs prose). Every rate states its denominator; a band
  with n < 5 is a count or a point, never a headline.

## Results table (n + medians/rates)

### Set W20 — the five wave-20 landings, in landing order (tier M/D)

| # | Seat · row | Filed (D) | Squash (M, UTC 2026-12-14) | Age filed->squash | Form | Own-row FIX evidence | Main commits naming row | Study file gauge |
|---:|---|---|---|---:|---|---|---:|---|
| 1 | git30 · `t_261214121355923ad0` | 12:13:55Z | `fd10910fa8a5b9769abbddb057a422a4f439f4e8` 15:28:14Z | 11659 s (194.3 min) | study `.md` (327 ins) | none | 1 | materialized |
| 2 | git29 · `t_261214145109d1f6ae` | 14:51:09Z | `4ad3eac3bd2c438de56e20c2b0165d229c108f80` 15:28:16Z | 2227 s (37.1 min) | study `.md` (315 ins) | none | 1 | materialized |
| 3 | git26 · `t_261214121354d945c7` | 12:13:54Z | `e2be85bd1ca642d6fc21b482a741485c356cfbf4` 15:28:19Z | 11665 s (194.4 min) | study `.md` (389 ins) | none | 1 | materialized |
| 4 | git28 · `t_261214124238911e41` | 12:42:38Z | `b44780f535f7d9e74d96fadf7af6104e6539a3e2` 15:28:22Z | 9944 s (165.7 min) | study `.md` (315 ins) | none | 1 | materialized |
| 5 | git23 · `t_261214121350674b10` | 12:13:50Z | `3869654bf4b65970ee27d2b7cbf7c794e0a904a3` 15:28:24Z | 11674 s (194.6 min) | study `.md` (169 ins) | none | 1 | materialized |

### Summary bands (n + medians/rates; recomputed 2026-12-14 with stdlib datetime)

| Band | n | Median age filed->squash | Range | FIX recoveries | Rounds evidenced | Study-file gauge |
|---|---:|---:|---|---:|---|---|
| Wave-20 all | 5 | 11659 s (194.32 min) | 2227-11674 s | 0/5 = 0% | 5/5 round 1 | 5/5 materialized |
| Fill23-cycle396 cohort (filed 12:13:50-55Z) | 3 | 11665 s (194.42 min) | 11659-11674 s | 0/3 = 0% | 3/3 round 1 | 3/3 materialized |
| Fill4-cycle399 (filed 12:42:38Z) | 1 | 9944 s (165.73 min) | point | 0/1 | 1/1 round 1 | materialized |
| Fill2-cycle412 (filed 14:51:09Z) | 1 | 2227 s (37.12 min) | point | 0/1 | 1/1 round 1 | materialized |
| Ages inside wave-7's FIX band (9518-12872 s) | 4 | 11662 s | 9944-11674 s | **0/4 = 0%** | 4/4 round 1 | 4/4 materialized |
| Ages outside the band | 1 | 2227 s | point | 0/1 | 1/1 round 1 | materialized |

Deciding numbers:

- **0 of 5 wave-20 landings (0%) are evidenced FIX recoveries; 5/5 landed on round 1.**
  The own-row marker scan is empty (Set F = {}), every row id is named by exactly one main
  first-parent commit (5/5 count = 1, measured `--all --grep` plus `fsck --unreachable`),
  and 0 `burst/<row>` refs survive. No recovery round was spent anywhere in the batch.
- **Age would have misread 4/5 of the batch. The four ages inside wave-7's FIX band
  (9944, 11659, 11665, 11674 s - every one of them) carry zero FIX markers and exactly
  one naming commit each.** Wave-7's own FIX band (9518-12872 s, median 10616.5 s,
  `studies/git30-fix-landed-recovery-wave7-1214.md`, 2026-12-14) and wave-20's oldest
  cohort overlap almost completely; the overlap is a filing-cohort clock (three
  fill23-cycle396 rows waited ~194 min for the 15:28Z pass, matching git26's measured
  cohort lag 194.42 min, 2026-12-14), not a FIX price.
- **The delivery form was correct from round 1 in 5/5 cases: the allocated `studies/`
  `.md`.** No lander outside-FILES FIX is evidenced anywhere in the batch, no form change
  was needed, and the deliverable gauge is closed for the whole wave (5/5 files present at
  the freeze) - the contrast with wave-7, where 4/4 carrier recoveries deferred their
  study file behind an `xfail(strict=True)` pin (2026-12-14).
- **The FIX leg is NIC, so no FIX->LANDED point exists for wave-20.** Hub note seconds are
  not in this clone (`burst/supervisor.py:102-106` `notes_of` returns `{by, note}` and
  drops the event `at`, re-read verbatim 2026-12-14). The only dated leg scales are the
  cited predecessors (git39 P13 median 1274 s n=13; git47 FIX->LANDED median 1603 s n=4,
  both 2026-12-14); they are cited, never pooled into wave-20.
- **The wave-7 recovery mechanism did not fire, and the candidate cause is measured, not
  guessed.** The cycle417 brief's own FILES block parses (verbatim, this run,
  `superleader/files_disjoint.py` first-token rule) to `['git23', 'only', 'git26',
  'git28', 'git29', 'git30']` - seat tokens plus noise, never the allocated `studies/...`
  paths - the same non-path family as wave-7's `['One']` / `['gitN']` ground. Yet one
  same-shape row has already landed clean: git26's cycle417 row
  (`t_2612141540377b13bb`, land commit `b751c51` single-parent on main 2026-12-14T18:13:24Z,
  builder branch head `546dd4b`) delivered its allocated
  `studies/git26-squash-share-wave20-1214.md` with no FIX round. The parse shape is broken
  and the lander's outside-FILES decision is currently not keyed to it in-clone (the
  lander implementation is not in this repo - unscanned, following
  `studies/git23-verdict-wave7-ordering-1214.md`, 2026-12-14).

### Context (not pooled): predecessor recovery scales (tier Mq/B, 2026-12-14)

| Measure | n | Median | Range | Source |
|---|---:|---:|---|---|
| Wave-7 FIX recoveries (evidenced) | 4 of 15 | - | - | git30 wave-7 study |
| Wave-7 filed->squash, FIX recoveries | 4 | 10616.5 s | 9518-12872 s | git30 wave-7 study |
| Wave-7 filed->squash, fill18 refills (clean) | 8 | 1437 s | 1396-1451 s | git30 wave-7 study |
| Wave-7 filed->squash, long-lived non-FIX | 3 | 9268 s | 5736-9304 s | git30 wave-7 study |
| FIX->READY, all quoted trips (P13) | 13 | 1274 s | 308-10262 s | git39 carrier |
| FIX->READY, G1 outside-FILES | 6 | 548 s | 308-10262 s | git39 carrier |
| FIX->READY, G7 main-conflict | 4 | 1597.5 s | 1241-2064 s | git39 carrier |
| FIX->LANDED, post-FIX passers | 4 | 1603 s | 1134-2010 s | git47 carrier |
| Form-change vs identical resubmit | 7 vs 8 | - | 7/7 vs 0/8 PASS | git47 carrier |
| Wave-20 cohort lag by fill | 3/1/1 | 194.42 / 165.73 / 37.12 min | - | git26 landed study |

Wave-20's pooled median age (11659 s, 194.32 min) sits above wave-7's FIX-recovery median
(10616.5 s) and far above its clean-refill median (1437 s) - the batch looks, on age
alone, like the most recovery-heavy wave on record. It is the least: 0/5 markers, 5/5
single naming commit. That inversion is this study's reason to exist.

## Findings

F1. **Wave-20 is a zero-recovery wave: 0/5 evidenced FIX recoveries, 5/5 single round.**
     No landed carrier carries an own-row FIX marker (the case-insensitive `fix` sweep was
     read line by line to rule out prose look-alikes), every row id has exactly one naming
     commit in `--all` plus 0 surviving branch refs and 0 unreachable objects, and no
     post-landing commit touches any of the five files (2026-12-14). The recovery
     classification for the batch is complete with n(F) = 0.
F2. **The form was right in round 1 for all five: allocated `studies/` `.md`, 5/5.**
     No outside-FILES FIX is evidenced, so no phase of the batch was spent on a delivery
     form the lander could not accept - the exact round wave-7 lost 4 times
     (`studies/git30-fix-landed-recovery-wave7-1214.md`, 2026-12-14). The deliverable
     gauge is closed for the whole batch (5/5 files materialized at the freeze), unlike
     wave-7's 4/4 carrier recoveries, which landed the commit and deferred the file.
F3. **The age trap is the wave-20 headline: 4/5 landings sit inside wave-7's FIX band
     with zero FIX evidence.** Ages 9944-11674 s are inside 9518-12872 s; the three
     fill23-cycle396 rows (11659-11674 s) waited ~194 min for the 15:28Z pass, matching
     git26's measured cohort lag 194.42 min (2026-12-14). Age tracks the filing cohort and
     the sweep wait, not the FIX - quoting these four as recovery suspects misprices the
     wave by a full FIX round that never happened.
F4. **The wave-7 FIX ground (brief-FILES first-token parse) is a filing-time hazard that
     is currently decoupled from the lander's outside-FILES decision in-clone.** Measured
     verbatim this run, the cycle417 FILES block parses to seat tokens (`['git23',
     'only', 'git26', 'git28', 'git29', 'git30']`), never the allocated paths; a plain
     path line does resolve (`['studies/...md', 'only']`); prose still returns
     `['One', 'keys', 'account']`. One same-shape row has landed clean anyway (git26's
     `t_2612141540377b13bb`, `b751c51` 18:13:24Z on main, allocated file delivered, no FIX
     round). Whether the lander's check keys on this parse is unscanned (the lander is not
     in this repo); the measurable fact is that the broken shape stopped producing FIX
     rounds before or during wave-20.
F5. **The recovery leg is NIC, and that is the honest quote, not a gap to fill.** With
     5/5 naming-commit counts at 1 and 0 branch refs, there is no second event to interval;
     `notes_of` drops the event `at` (`burst/supervisor.py:102-106`, re-read 2026-12-14),
     so hub FIX/READY seconds are unavailable. The dated FIX-leg scales remain the cited
     git39 (1274 s, n=13) and git47 (1603 s, n=4) carriers (2026-12-14) - context, never
     pooled into wave-20.
F6. **Landed-only honesty.** A row that FIXed and had not landed by the freeze contributes
     no recovery here; the zero-recovery reading is "no recovery evidenced among the five
     landings", a lower bound on the wave's FIX exposure (hub notes NIC). The brief's
     thirteen blocked seats (git1,2,9,10,13,14,16,19,21,24,27,40,42, 2026-12-14) are
     cited, not edited, and not counted as wave-20 landings.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable
next wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not
an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Classify a wave's recoveries from own-row markers plus the main first-parent naming-commit count before quoting any FIX leg - never from filed->squash age.** Deciding numbers: wave-20 0/5 markers and 5/5 count = 1 while 4/5 ages (9944-11674 s) sit inside wave-7's FIX band (9518-12872 s); wave-7 itself could not have been ranked by age (its clean refills were 1396-1451 s and its long-lived non-FIX rows 5736-9304 s, overlapping the FIX band). Falsifiable next wave: a landing with an own-row FIX marker and count = 1 only, or an in-band age with a second naming commit and no marker, refutes the marker rule. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **While hub FIX seconds are NIC, quote a recovery as (rounds evidenced, form change, cohort median lag); require a second main first-parent commit or a live `burst/<row>` ref before quoting any FIX->LANDED point - and count first-parent main commits, not `--all` commits.** Deciding numbers: 5/5 wave-20 rows at count = 1 (no point exists); git26's cycle417 row shows why `--all` overcounts - 2 naming commits (land `b751c51` + builder head `546dd4b`) for one round; git47's FIX->LANDED median 1603 s (n=4) is the only dated leg scale and stays cited, not pooled (2026-12-14). | 5 | 5 | 5 | 4 | 5 | 24 |
| 3 | **Spend a form change only on a FIX that names an outside-FILES ground: wave-7's form-change rule stays the recovery fallback, but never pre-empt a carrier form for a clean row.** Deciding numbers: wave-20 5/5 allocated-form landings with 0 FIX rounds spent; wave-7 4/4 recoveries changed form and landed on round 2; git47 7/7 form-change PASS vs 0/8 identical repeats (2026-12-14). A pre-emptive carrier spends a round to fix a FIX that has not been issued. | 4 | 5 | 5 | 4 | 4 | 22 |
| 4 | **Register each fill's brief-FILES parse shape at filing time: the cycle417 shape parses to seat tokens (`['git23', 'only', ...]`), so if the lander's outside-FILES check ever keys on `files_disjoint.files_of`, wave-7's ground re-exposes; one same-shape row (`b751c51`) has landed clean, so the coupling is currently unmeasured.** Deciding numbers: verbatim parse measurement this run; git26's row landed its allocated file with no FIX round (18:13:24Z); the lander implementation is unscanned (`studies/git23-verdict-wave7-ordering-1214.md`, 2026-12-14). | 4 | 4 | 4 | 4 | 5 | 21 |
| 5 (REJECTED) | **Rank a wave's recovery by age band, or infer rounds from total `--all` naming commits.** Deciding numbers against: 4/5 wave-20 ages in wave-7's FIX band with 0/5 markers; git26's row has 2 `--all` commits for 1 round; wave-7's clean long-lived rows (5736-9304 s) overlapped the FIX band. Age is a cohort clock and raw commit counts include the builder's own branch - both misprice the recovery. | 1 | 2 | 5 | 5 | 2 | 15 |

**Winner: rule 1 first - classify recoveries by own-row markers plus the main
first-parent commit count, and never by age.** It is the only rule that makes a
zero-recovery wave readable as zero-recovery: wave-20 would have been misread as 4/5
recoveries by age alone (the inversion of the usual error, and the more expensive one -
it spends engineer attention and a phantom round). Rule 2 keeps the leg honest while hub
seconds stay NIC, and fixes the count metric to first-parent main commits so a normal
squash lifecycle (2 `--all` commits, 1 round) is not read as rework. Rule 3 bounds the
wave-7 form-change rule to FIXed rows. Rule 4 registers the parse hazard at filing so the
decoupling is measured before it silently re-couples. Rule 5 is rejected on the numbers
above.

## Limits and unscanned scope

- **Hub FIX/READY/LANDED note seconds are NIC per row.** No board export in this clone;
  `notes_of` returns only `{by, note}` and drops the event `at`
  (`burst/supervisor.py:102-106`, re-read verbatim 2026-12-14). FIX->re-READY and
  FIX->LANDED point values are NIC for all five wave-20 rows; the computable legs are
  filed->squash (D->M) and the evidenced round count (Mq/M). No FIX leg is interpolated.
- **The five fills' brief texts are not in this clone.** The cycle417 FILES shape is
  measured verbatim from this row's own brief; the fill23-cycle396, fill4-cycle399 and
  fill2-cycle412 FILES shapes are NIC, so the no-FIX landing of those rows cannot be
  attributed to their brief shapes - only to the measured absence of FIX evidence.
- **The lander's outside-FILES check is unscanned.** The burst lander implementation is
  not in this repository (following `studies/git23-verdict-wave7-ordering-1214.md`, searched
  2026-12-14). That `files_of` returns seat tokens for the cycle417 shape is measured; that
  the check does or does not key on `files_of` is not. Rule 4 is a registration rule, not a
  claim about the lander's code.
- **The brief's hub land window is a batch window, not per-row stamps.** The brief names
  2026-12-14T15:30:51-15:31:09Z (tier B) and git26 measured the 157-165 s squash->hub
  offset (2026-12-14); the two clocks are never paired per seat here, so no per-row hub
  LANDED instant is quoted.
- **Set N is "no FIX evidenced," not "zero FIX occurred."** Five landings carry no own-row
  marker; a hub FIX note that did not change the landed form is invisible here. The 0/5
  line is a lower bound on the wave's FIX exposure, and the age-band inversion (4/5
  in-band) is a warning that exposure cannot be read from age either way.
- **Small, selected n.** n=5 landings, one batch, one day, five seats. The 0% recovery
  rate and the 4/5 in-band count are points, not fleet prevalence; no rate here is
  headline-grade alone. git29's in-flight study of the same cohort (freeze
  2026-12-14T18:06:53Z) independently read 0/5 evidenced rounds; if it lands it supersedes
  the in-flight citation here.
- **Sibling overlap, bounded.** git26 (landed `b751c51`) owns form/share/pace; git29 (in
  flight) owns the FIX->READY->LANDED legs and the censoring discipline; git23 owns verdict
  order; git28 owns seat pace. This file owns the recovery classification and the deciding
  rule only; their landed numbers supersede the context cited here.
- **Blocked rows are cited, not edited.** The brief lists thirteen blocked seats
  (git1,2,9,10,13,14,16,19,21,24,27,40,42, 2026-12-14); this study does not re-judge or
  edit them and does not count them as wave-20 landings.
- Fleet repo only; this round one study file, no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill5 cycle417): wave-20 rows landed git 2026-12-14T15:30:51-15:31:09Z, seats git23,26,28,29,30, proofs PASS; scoped landed >=1764 (5 new since 15:30:43Z); blocked seats git1,2,9,10,13,14,16,19,21,24,27,40,42 | 2026-12-14 | data (0d) | Wave-20 row set, hub window, blocked list |
| S2 | `git log --all` / `origin/main` measured this run (HEAD `bc4c772801e`, committer 2026-12-14T17:08:42Z; `%cI` to UTC): five squashes `fd10910fa8a5b9769abbddb057a422a4f439f4e8`, `4ad3eac3bd2c438de56e20c2b0165d229c108f80`, `e2be85bd1ca642d6fc21b482a741485c356cfbf4`, `b44780f535f7d9e74d96fadf7af6104e6539a3e2`, `3869654bf4b65970ee27d2b7cbf7c794e0a904a3` at 2026-12-14T15:28:14-24Z; single-parent 5/5; `--grep=<row>` count 1 per row (5/5); 0 `burst/<row>` refs; 0 unreachable naming commits; 1 main commit per study file | 2026-12-14 | tool (git measurement) | Tier-M squash times, ages, rounds bound |
| S3 | `studies/git26-squash-share-wave20-1214.md` (landed `b751c51` on main 2026-12-14T18:13:24Z): 5/5 squash-form, 117/117 cumulative across five measured windows, cohort lags 194.42 / 165.73 / 37.12 min, squash->hub offset 157-165 s | 2026-12-14 | tool (0d) | Wave-20 form/share/pace context, offset bracket |
| S4 | `studies/git30-fix-landed-recovery-wave7-1214.md` (landed `fd10910` 2026-12-14T15:28:14Z): 4/15 (26.7%) evidenced FIX recoveries, all carriers, all round 2 by form change; filed->squash 9518-12872 s (median 10616.5 s); refills 1396-1451 s; long-lived non-FIX 5736-9304 s; 15/15 count = 1 | 2026-12-14 | tool (0d) | Predecessor recovery classification, FIX age band |
| S5 | `superleader/files_disjoint.py` first-token rule; live re-measure this run on the verbatim cycle417 brief: seat-prefixed FILES -> `['git23', 'only', 'git26', 'git28', 'git29', 'git30']`; plain path -> `['studies/git30-fix-landed-recovery-wave20-1214.md', 'only']`; prose -> `['One', 'keys', 'account']` | 2026-12-14 | tool (0d) | FILES parse shapes, wave-7 ground family |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), re-read verbatim this run | 2026-12-14 | tool (0d) | NIC boundary for hub FIX/READY seconds |
| S7 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): P13 FIX->READY median 1274 s (n=13), G1-quoted outside-FILES 548 s (n=6), G7 1597.5 s (n=4) | 2026-12-14 | tool (0d) | FIX-leg scale, cited not pooled |
| S8 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): form changes 7/7 PASS vs identical repeats 0/8 PASS; pass 911 s (n=4); FIX->LANDED median 1603 s (n=4) | 2026-12-14 | tool (0d) | Form-change split, FIX-leg scale |
| S9 | Sibling in flight: `studies/git29-fix-to-landed-wave20-1214.md` (row `t_261214154040154fbd`, freeze 2026-12-14T18:06:53Z): 0/5 evidenced rounds on the same cohort | 2026-12-14 | data (0d) | Leg-ownership boundary; cited as in flight |
| S10 | `studies/git23-verdict-wave7-ordering-1214.md` (landed `3869654` 2026-12-14T15:28:24Z): the external lander is unscanned; READY/FIX/LANDED note seconds NIC | 2026-12-14 | tool (0d) | Unscanned lander claim |
| S11 | git26's cycle417 row `t_2612141540377b13bb` measured this run: land commit `b751c51` single-parent on main 2026-12-14T18:13:24Z, builder branch head `546dd4b`, allocated `studies/git26-squash-share-wave20-1214.md` delivered, no FIX round | 2026-12-14 | tool (git measurement) | Same-shape row landed clean; `--all` count overcounts rounds |

Dated tally: S1-S11 = 11 dated sources inside thresholds at 2026-12-14 (newest and oldest
both 2026-12-14, 0d). Proven math (flagged, not counted): ordinary medians of stated n and
stdlib `datetime` interval arithmetic; every median/ratio above was recomputed 2026-12-14.

## FILES

studies/git30-fix-landed-recovery-wave20-1214.md (new, this file only)

## CHECK

`test -f studies/git30-fix-landed-recovery-wave20-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-fix-landed-recovery-wave20-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git30-fix-landed-recovery-wave20-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file; the pre-existing harness
config edit is restored before commit and never staged.