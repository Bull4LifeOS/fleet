# git36 fix-landed-recovery-wave44 1214: FIX->LANDED recovery on the wave-44 cohort — 0/9 own-row recoveries evidenced, every landing round-1 clean, no FIX->LANDED leg computable in-clone

Study date: 2026-12-14

Slug: `git36-fix-landed-recovery-wave44-1214` · Seat: git36 · This row: `t_261214231241be4854`
(SL-GOAL fill9 cycle460; filed 2026-12-14T23:12:41Z by row-id decode, tier D) · Scope: of the
nine rows that emptied seats git2, git22, git29, git36, git37, git38, git42, git43, git50 in the
wave-44 pass (tier B zero-open list at probe; tier M carrier train 2026-12-14T22:58:34-55Z UTC,
21 s span, one single-file studies landing per seat, all ancestors of HEAD `9f8ddf0`; probe
claimed27/todo20/blocked15; doubles git1,3,4,8,9,10,11,13,14,16,19,21,24,27,34,40; blocked15/
14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42 cited, not edited; scoped
landed >=1869), which landings came back from a FIX, what the recovery path cost, and which
single rule prices a recovery without inventing a leg.

Gap-only vs the wave-44 siblings (cite landed rows, do not duplicate): git29 owns the
FIX->READY->LANDED path legs on this cohort (`studies/git29-fix-to-landed-wave44-1214.md`,
branch commit `62bd8ef`, 2026-12-14, cited not pooled) and git22 owns claimed->land cycle time
(`studies/git22-claimed-to-land-cycle-time-wave44-1214.md`, branch commit `e6018bf`, 2026-12-14,
cited not pooled). This file owns only the recovery classification: rounds evidenced, form
change vs identical resubmit, and whether any FIX->LANDED leg exists to price. The wave-44 train
below was re-measured independently in this worktree; sibling numbers are cited as corroboration.

FILE(S): studies/git36-fix-landed-recovery-wave44-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first body line of this row)

- **ASKS:** One new file `studies/git36-fix-landed-recovery-wave44-1214.md` answering the
  fill9 cycle460 git36 allocation: FIX->LANDED recovery wave-44. Done-when: question; method
  (row sets + time fields + bands); results table (n + medians/rates); ranked recipe with
  deciding numbers; limits/unscanned scope; >=5 dated citations; full suite green; only this
  file in the committed diff.
- **BEST:** Extend, do not rebuild. The recovery classification (own-row round marker scoped to
  the row's own message/evidence, naming-commit count as falsifier, recovery priced only from
  evidenced legs) is fixed by this seat's predecessors
  `studies/git36-fix-landed-recovery-wave12-1214.md` (2026-12-14: 0/7 citable recoveries),
  `studies/git36-fix-to-landed-wave30-1214.md` (2026-12-14: 0/7 recoveries) and
  `studies/git36-fix-to-landed-wave39-1214.md` (2026-12-14: 0/4 recoveries, 1/4 lander-salvage,
  prose false-positive guard), and by the leg scales in
  `tests/test_git47_post_fix_ready_quality_1214.py` and
  `tests/test_git39_fix_to_ready_cycle_time_1214.py` (both 2026-12-14). The gap only this file
  fills: wave-44's nine landings classified for recovery (round depth + form change), which
  neither the git29 path study nor the git22 cycle-time study owns.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `9f8ddf0` (committer
  2026-12-14T19:29:08-05:00 = 2026-12-15T00:29:08Z, tier M; committer offsets -05:00 converted
  to UTC throughout) with stdlib `datetime`/`statistics` and `git log`: the wave-44 train is the
  9 commits 22:58:34-55Z UTC (`ab90245` git43, `76d44b7` git42, `320f550` git29, `f58f86b` git50,
  `4a7237b` git37, `510d8fe` git36, `fe25e2b` git2, `c6df5cc` git38, `a57b216` git22), seats
  matching the brief's zero-open list 9/9, each touching exactly one `studies/*.md` file, each an
  ancestor of HEAD, each row id named by exactly 1 commit in `--all` and 1 on first-parent
  `main`; location-scoped own-row FIX scan (commit message + landed diff) finds 0/9 recoveries
  (6 naive pattern lines in 2 diffs are prose citations of other rows' markers or generic
  method quotes). Ceilings filed->squash recomputed this run: range 2819-15303 s, median
  12303 s (n=9). Brief facts (tier B): zero-open seats, probe claimed27/todo20/blocked15, doubles
  list, blocked HELP originals, scoped landed >=1869. Per-row hub READY/FIX/LANDED seconds are
  NIC (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read 2026-12-14).
- **PLAN:** (1) identify the wave-44 train by seat-set match (tier M+B, validated against the
  git29/git22 siblings); (2) decode filings, compute ceilings; (3) location-scoped own-row FIX
  scan + naming-commit counts + round-depth read; (4) band by delivery form and filing cohort;
  (5) price FIX->LANDED only from cited dated leg scales, never pooled onto wave-44; (6) score a
  ranked recipe; (7) state limits/unscanned scope; (8) checker sub-agent runs the brief CHECK,
  freshness and the full suite; (9) commit only this file by explicit path. No production code is
  added (one study file), so there is no new function to test-first; the brief CHECK + freshness
  tool + full suite are the tests (red verified: CHECK fails while the file is absent).
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets
  + time fields + bands) present; results table with n + medians/rates; ranked recipe with
  deciding numbers; limits/unscanned scope stated; freshness exit 0 at reference 2026-12-14;
  only this file in the committed diff; full suite green with its pass count pasted.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path
does not exist in this clone (`tools/` holds `study_freshness_check.py` only, re-verified
2026-12-14). The house substitute used here and by the sibling 1214 studies is this embedded
STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed. No separate
GATES file is kept: done-when 3 allows only this one study file in git status.

## Question

For the 9 rows of the wave-44 cohort on 2026-12-14 (git train 22:58:34-55Z UTC, tier M; seats
git2, git22, git29, git36, git37, git38, git42, git43, git50 matching the tier-B zero-open list
9/9), which landings came back from a FIX, what did the recovery path look like (rounds
evidenced, form change vs identical resubmit, how much of the FIX->LANDED leg is measurable
in-clone), and which single rule should a lead apply at the next wave so a real recovery is
priced by the right clock and a clean wave is not misread as a fleet-wide FIX rate?

One-line answer: **0 of the 9 wave-44 landings carry any own-row FIX evidence in this clone
(0/9 location-scoped round markers; 9/9 row ids name exactly 1 commit in `--all` and 1 on
first-parent main), every landing delivered its allocated studies `.md` in round 1 with no
round-2/round-3 submission and no form-change recovery to price, and the 6 naive
`[burst_lander round` pattern lines in 2 diffs are prose citations of other rows' markers —
location-scoping removes all 6. DECIDED: classify a wave's recoveries from location-scoped
own-row markers plus naming-commit counts (never from a naive diff grep or from filed->commit
age), quote clean rows as round-1 clean with the censoring bound stated, and price FIX->LANDED
only from evidenced legs cited per seat (ranked rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run,
Mq = quoted inside a landed diff, B = brief/hub-relayed, D = row-id decode, NIC = not in clone):

- **Freeze (tier M):** HEAD `9f8ddf0` (committer 2026-12-14T19:29:08-05:00 =
  2026-12-15T00:29:08Z). Committer offsets in this clone are -05:00; all git times below are
  converted to UTC. Commit times are never relabelled as hub times.
- **Set W44 — wave-44 cohort (tier M train + tier B seat corroboration, n=9 rows / 9 seats,
  2026-12-14).** The 9-commit train 22:58:34-55Z UTC (21 s span): git43 `ab90245`, git42
  `76d44b7`, git29 `320f550`, git50 `f58f86b`, git37 `4a7237b`, git36 `510d8fe`, git2 `fe25e2b`,
  git38 `c6df5cc`, git22 `a57b216` — each landing exactly one `studies/*.md` file, all 9
  ancestors of HEAD, each row id named by exactly 1 commit in `--all` and 1 on first-parent
  `main`. Identification: the train's seats match the cycle460 brief's zero-open list
  (git2,22,29,36,37,38,42,43,50) 9/9 (tier B), and the same train is priced independently by the
  git29 and git22 sibling studies (branch commits `62bd8ef`/`e6018bf`, 2026-12-14, cited not
  pooled). Context from the same probe (tier B): claimed27/todo20/blocked15; doubles
  git1,3,4,8,9,10,11,13,14,16,19,21,24,27,34,40; blocked15/14-seat HELP originals
  git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (cited, never edited, never counted as wave-44
  landings); scoped landed >=1869. Per-row hub FIX/READY/LANDED seconds are NIC
  (`burst/supervisor.py:102-106` `notes_of` drops the event `at`); no wave-44 hub window is
  quoted in this cycle's brief, so no per-row commit->hub point is assigned. This row itself,
  `t_261214231241be4854` filed 23:12:41Z (tier D), is a post-wave refill and is not part of W44.
- **Recovery scan (tier M, location-scoped).** A landing counts as a FIX recovery only if its
  own commit message quotes `[burst_lander round N]`, or its landed diff carries its own row's
  round marker / `## FIX answer` section for its own row (the wave-39 lesson,
  `studies/git36-fix-to-landed-wave39-1214.md`, 2026-12-14). Prose citations of another row's
  marker and generic method definitions do not count. Falsifier: a second naming commit for the
  row id (`--all` or first-parent), or any round-2/round-3 submission commit.
- **Set C — dated comparators (cited, tier M/Mq/method, never pooled with W44):** this seat's
  wave-12 (0/7 citable recoveries, `studies/git36-fix-landed-recovery-wave12-1214.md`), wave-30
  (0/7 recoveries, ceiling median 37.62 min, `studies/git36-fix-to-landed-wave30-1214.md`) and
  wave-39 (0/4 recoveries, 1/4 lander-salvage, `studies/git36-fix-to-landed-wave39-1214.md`), all
  2026-12-14; wave-46 (0/9 own-row FIX markers, all round-1 clean,
  `studies/git32-fix-landed-recovery-wave46-1214.md`, 2026-12-14); wave-43 cohort NIC in its
  clone, 0/15 priced, "0 FIX" not claimed there (`studies/git4-fix-to-landed-wave43-1214.md`,
  2026-12-14). Leg scales (cited, never interpolated onto W44): FIX->re-READY 911 s (n=4),
  re-READY->LANDED 732 s (n=4), FIX->LANDED 1603 s (n=4) and identical-form repeats 0/8 PASS at
  median interval 1622 s (n=5) vs form changes 7/7 PASS
  (`tests/test_git47_post_fix_ready_quality_1214.py`, 2026-12-14); FIX->READY median 1274 s
  (n=13) with outside-FILES band 548 s (n=6)
  (`tests/test_git39_fix_to_ready_cycle_time_1214.py`, 2026-12-14).
- **Bands.** Delivery form (studies `.md` only — W44 is 9/9 study-form); filing cohort
  (18:43-18:56Z / 19:33-21:51Z / 22:11Z); recovery evidence (own-row marker vs none-evidenced,
  location-scoped); rounds evidenced (1 vs >=2). Every rate states its denominator; a band with
  n < 5 is a count or a point, never a headline.

## Results table (n + medians/rates)

### Set W44 — the 9 wave-44 rows, in train order (tiers M/D, recomputed 2026-12-14)

| Pos | Seat · row | Filed (D) | Squash (M) | Ceiling filed->squash | Own-row FIX evidence | Naming `--all` / fp |
|---|---|---|---|---:|---|---:|
| 1 | git43 · `t_261214201152e2fc7c` | 20:11:52Z | `ab90245` 22:58:34Z | 10002 s | none | 1 / 1 |
| 2 | git42 · `t_261214185634a2649a` | 18:56:34Z | `76d44b7` 22:58:36Z | 14522 s | none | 1 / 1 |
| 3 | git29 · `t_2612141933353ecb27` | 19:33:35Z | `320f550` 22:58:38Z | 12303 s | none (5 prose pattern lines, scoped out) | 1 / 1 |
| 4 | git50 · `t_2612141843450a7883` | 18:43:45Z | `f58f86b` 22:58:40Z | 15295 s | none | 1 / 1 |
| 5 | git37 · `t_261214184339f200a1` | 18:43:39Z | `4a7237b` 22:58:42Z | 15303 s | none | 1 / 1 |
| 6 | git36 · `t_261214215146076a12` | 21:51:46Z | `510d8fe` 22:58:44Z | 4018 s | none (1 prose pattern line, scoped out) | 1 / 1 |
| 7 | git2 · `t_2612142121409a366f` | 21:21:40Z | `fe25e2b` 22:58:47Z | 5827 s | none | 1 / 1 |
| 8 | git38 · `t_261214221153bbac95` | 22:11:53Z | `c6df5cc` 22:58:52Z | 2819 s | none | 1 / 1 |
| 9 | git22 · `t_26121418563361f354` | 18:56:33Z | `a57b216` 22:58:55Z | 14542 s | none | 1 / 1 |

All filings and squashes 2026-12-14; every landing touches exactly one `studies/*.md` file;
train span 21 s (22:58:34-55Z). This seat's own wave-44 row (git36, pos 6) lands its wave-39
study (`studies/git36-fix-to-landed-wave39-1214.md`) in one commit with one prose pattern line —
the generic method quote of `[burst_lander round 1]` — scoped out below.

### Summary bands (n + medians/rates; recomputed 2026-12-14 with stdlib datetime/statistics)

| Band | n | Median ceiling filed->squash | Range | Recoveries evidenced | Rounds evidenced |
|---|---:|---:|---|---:|---|
| Wave-44 cohort | 9 | **12303 s (205.1 min)** | 2819-15303 s | **0/9 = 0%** (lower bound) | 9/9 round 1 |
| W44 study-form (all 9) | 9 | 12303 s | 2819-15303 s | **0/9** | 9/9 round 1 |
| W44 filed 18:43-18:56Z (git37,50,22,42) | 4 | 14918.5 s | 14522-15303 s | 0/4 | 4/4 round 1 |
| W44 filed 19:33-21:51Z (git29,43,2,36) | 4 | 7914.5 s | 4018-12303 s | 0/4 | 4/4 round 1 |
| W44 filed 22:11Z (git38) | 1 | 2819 s | — | 0/1 | 1/1 round 1 |
| Wave-46 cohort (cited) | 9 | — | — | 0/9 | 9/9 round 1 |
| This seat wave-39 (cited) | 4 | 171.36 min ceiling median | — | 0/4 (+1/4 lander-salvage) | — |

Deciding numbers:

- **0/9 wave-44 landings carry any own-row FIX evidence.** 0/9 location-scoped markers in
  message or diff, 0/9 second naming commits (`--all` = first-parent `main` = 1 for every row
  id), 9/9 single-commit single-file landings, 0 round-2/round-3 submissions. The recovery share
  is 0/9 = 0% as an in-clone lower bound, never as a fleet FIX rate.
- **The naive marker grep lies twice on this cohort.** A raw `[burst_lander round` /
  `## FIX answer` scan finds 6 pattern lines in 2 of 9 diffs: git29's landed wave-31 study
  (`320f550`) carries 5 — a generic `## FIX answer` definition, lines quoting git38's wave-31
  round-1 marker (`ac3291c9`, row `t_261214155053436ab9`) and another row's round-3 marker
  (`cff8db65`/`bb95a1db`) — and this seat's landed wave-39 study (`510d8fe`) carries 1 generic
  method quote of the marker pattern. Location-scoping removes all 6; counting rows blindly
  would print a false 2/9 recovery rate on a cohort whose rows never opened the leg in-clone.
- **No recovery depth is readable for any wave-44 row.** There is no second submission, no
  branch-side READY pair, and no form-change evidence: the git clock is closed at 1 commit
  landed per row, so neither the delete-the-stray-file path nor the change-the-form path (the
  two dated recovery grounds) was reached. The FIX->LANDED leg has no wave-44 point-value; the
  dated scales stay cited where they were measured (git47 FIX->LANDED 1603 s n=4; git39
  FIX->READY 1274 s n=13, outside-FILES band 548 s n=6).
- **Ceiling is filing-cohort queue age, not recovery time.** Ceilings fall with filing recency
  (18:43-18:56Z filings: 14522-15303 s, median 14918.5 s; 19:33-21:51Z: 4018-12303 s, median
  7914.5 s; 22:11Z: 2819 s) while the recovery count is constant 0 in every band. Within W44 the
  oldest filing (git37, 15303 s) and the newest (git38, 2819 s) differ 5.4x in ceiling with zero
  difference in path.
- **Train span (21 s) prices nothing about recovery.** All 9 squashes land inside one
  21-second train after filing ages of 47-255 min; the burst is the landing pass firing, not
  nine recoveries completing together.

## Findings

F1. **Wave-44 landed 9/9 rows round-1 with zero evidenced recoveries.** Each row delivered its
   allocated studies `.md` in round 1, naming count 1/1, single-commit landings, 0 own-row FIX
   markers under location scoping. Recovery share 0/9 = 0% (in-clone lower bound; hub FIX
   seconds NIC). This extends this seat's own series (wave-12 0/7, wave-30 0/7, wave-39 0/4 —
   all 2026-12-14, cited) with a priced, non-censored wave: unlike wave-43 (0/15 priced, NIC),
   wave-44's train is fully reachable at HEAD, so the zero is measured, not unscanned.
F2. **The marker hit count is a trap without location-scoping.** A raw pattern scan prints 2/9
   rows "with markers" on wave-44; both are prose (git29 quoting git38's wave-31 round-1 marker
   and another row's round-3 marker; git36 quoting the marker pattern in its own method). The
   wave-39 lesson repeats here: scan the row's own message and evidence section, never the whole
   diff blindly. This is the recovery-facet guard the next wave needs most, because studies
   about FIX rounds quote other rows' markers by construction.
F3. **No FIX->LANDED leg exists for wave-44 at this freeze.** Hub FIX/READY/LANDED note seconds
   are NIC per row (`burst/supervisor.py:102-106` `notes_of` drops the event `at`), no row has
   an own-row FIX marker, and no round-2/round-3 submission exists for any wave-44 row. The
   only computable legs are filed->squash ceilings (queue age); no FIX leg is interpolated, and
   the cited dated scales (911 s / 732 s / 1603 s, git47) are never assigned to wave-44 rows.
F4. **"0/9 recovery" is an in-clone lower bound, stated as such.** A hub-side FIX that changed
   no visible form would leave no landed marker and no second naming commit; while hub notes
   are NIC that censoring cannot be excluded. What is claimed: no row's own evidence opens the
   leg, and whenever the leg visibly opens in the dated series it leaves marker + second-commit
   evidence (wave-7 carriers 4/4, cited via git29's wave-44 study, 2026-12-14).
F5. **Wave-44 does not close wave44b or wave-45/46 questions.** git50's allocation names a
   wave44b second cohort; neither is defined by this brief's train nor pooled here. The
   blocked-15 HELP originals (tier B) are cited as probe context only — seats git2/git42 appear
   in both lists, but their blocked HELP rows are not wave-44 landings and contribute no cell.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **Classify a wave's recoveries from location-scoped own-row markers (quoted `[burst_lander round N]` / `## FIX answer` in the row's own message or evidence section) plus the naming-commit count — never from a naive diff grep or the filed->squash age.** Deciding numbers: wave-44 0/9 location-scoped markers vs 2/9 rows with naive pattern lines (6 lines, all prose: git29 quoting git38's and another row's markers, git36 quoting the pattern generically); 9/9 naming count 1/1; ceilings 2819-15303 s median 12303 s with 0 recoveries in every filing band; this seat's wave-39 prose false-positive guard (2026-12-14). Falsifiable next wave: a landing priced FIX-evidenced from a prose quote alone, or a second naming commit with no marker, refutes the marker rule. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Ground-check before pricing a recovery: stray-file ground (round 1 added a path FILES did not name) -> delete the stray file and land the allocated file alone, form unchanged; parse-ground (no such path) -> change the delivery form; an identical-form resubmit is rejected.** Deciding numbers: wave-38 git1 1/1 stray-file recovery (landed `5a2961e`, form unchanged, cited 2026-12-14); wave-7 4/4 parser-ground carriers with identical-form repeats 0/8 PASS at median interval 1622 s (n=5) vs form changes 7/7 PASS (git47 test, 2026-12-14). No W44 row reaches this rule (0/9 opened the leg) — it prices the next FIXed row, not this cohort. | 4 | 5 | 5 | 5 | 3 | **22** |
| 3 | **Price FIX->LANDED only from evidenced legs, cited per seat and never pooled into a clean wave.** Deciding numbers: wave-44 has no evidenced FIX leg at all (0 markers, no round 2/3), so no FIX->LANDED point is quoted; the dated scales git47 FIX->LANDED 1603 s (n=4), FIX->re-READY 911 s (n=4), git39 FIX->READY 1274 s (n=13) stay in their own cohorts — pooling them into wave-44 would invent a leg for 9 clean rows. | 4 | 5 | 5 | 4 | 4 | **22** |
| 4 | **At the next wave, flag any landing whose naming count exceeds 1 (in `--all` or first-parent) or whose own message quotes a round >=2 marker as a candidate recovery, before reading age; quote round-1 clean rows as round-1 clean with the hub-window/censor bound stated.** Deciding numbers: wave-44 baseline is naming 1/1 and rounds evidenced 1 for 9/9 rows, wave-46 the same at 9/9 (cited 2026-12-14); any departure at the next wave is the recovery signal, not the filed->squash gap (2819-15303 s here with 0 recoveries). | 4 | 5 | 5 | 4 | 4 | **22** |
| 5 (REJECTED) | **Infer a FIX leg, or count it, from a row's ceiling/board age, from the train span, or from a raw diff grep for `fix` / marker patterns.** Deciding numbers against: W44 ceilings span 2819-15303 s (5.4x) with 0 markers at every age; the 21 s train follows filing ages of 47-255 min; a raw grep prints a false 2/9 recovery rate on this cohort (6 prose lines). Age, span and raw grep separate nothing. | 1 | 2 | 5 | 5 | 1 | **14** |

**Winner: rule 1 first — classify recoveries by location-scoped own-row markers plus naming
counts, never by age or raw grep.** Wave-44 is 0/9 round-1 clean on that rule, and the wave's own
two prose-hit diffs prove the naive scan would misprice it. Rule 2 keeps the recovery honest once
a FIX is on a row; rule 3 keeps FIX legs cited per seat and out of clean waves; rule 4 sets the
next wave's candidate flag (naming > 1 or round >=2). Rule 5 is rejected on the numbers above.

## Limits and unscanned scope

- **Hub FIX/READY/LANDED note seconds are NIC per row.** No board export in this clone;
  `notes_of` returns only `{by, note}` and drops the event `at` (`burst/supervisor.py:102-106`,
  re-read 2026-12-14). FIX->re-READY and re-READY->LANDED point values are NIC for all 9 rows;
  no FIX leg is interpolated and no FIX->LANDED point exists for wave-44 at this freeze.
- **No wave-44 hub window in the brief.** The cycle460 brief quotes probe counts and the scoped
  floor (>=1869) but no hub LANDED window for wave-44, so the train is anchored by seat-set
  match (9/9) and train position, not by a quoted window; committer order is never hub order.
- **"0/9 recovery" is a lower bound, not "zero FIX occurred".** Nine landings carry no own-row
  FIX marker and no second naming commit; a hub FIX that changed no visible form is invisible
  here. The 0/9 line is a lower bound on clean landings and on FIX exposure alike (the censoring
  caveat shared with every predecessor in the series).
- **Prose-hit exclusion is judgement, stated.** 6 pattern lines in 2 landed diffs are excluded
  as citations/method quotes (git29 `320f550`: 5 lines — 1 generic `## FIX answer` definition,
  quotes of git38's wave-31 round-1 marker `ac3291c9` and of another row's round-3 marker
  `cff8db65`/`bb95a1db`; git36 `510d8fe`: 1 generic pattern quote). A reader who counts raw hits
  per row gets 2/9 — the location-scoped rule in ranked rule 1 is exactly the guard, and the
  exclusion is greppable in those two commits (2026-12-14).
- **One wave, one day, n=9, all study-form.** The `wave44` label in HEAD's tracked studies is
  absent at this freeze (it exists only in the git29/git22 sibling branch commits `62bd8ef`/
  `e6018bf`), so the 0/9 recovery share and the 12303 s ceiling median are points for this single
  dated cohort, not fleet prevalence; filing bands of n=4/n=4/n=1 are points, never headlines.
  Cross-wave form split is a form-discipline reading, not a causal estimate.
- **Sibling facets unscanned here.** git29's FIX->READY->LANDED legs, git22's claimed->land
  cycle time, git37/git38/git43 verdict facets on this cohort, git42's HELP-escape rate over the
  blocked originals, git50's wave44b second cohort: cited as sibling allocations, never
  duplicated, never pooled. Blocked15 HELP originals (tier B) are context, not wave-44 rows.
- **Scoped-floor delta noted, not reconciled.** The brief's scoped floor is >=1869 (tier B); no
  per-row landed count is derived from the floor here — the priced cohort is the in-clone train
  (n=9, seats 9/9 vs zero-open).
- Fleet repo only; this round one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill9 cycle460, allocation git36 fix-landed-recovery-wave44): zero-open git2,22,29,36,37,38,42,43,50 (limit100-verified); probe claimed27/todo20/blocked15; doubles git1,3,4,8,9,10,11,13,14,16,19,21,24,27,34,40; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1869 | 2026-12-14 | tool (row brief) | Wave-44 row set, probe mix, blocked set, scoped floor |
| S2 | `git log` recomputed this run at HEAD `9f8ddf0` (committer 2026-12-14T19:29:08-05:00): wave-44 train 22:58:34-55Z UTC (ab90245, 76d44b7, 320f550, f58f86b, 4a7237b, 510d8fe, fe25e2b, c6df5cc, a57b216), one studies file each, all ancestors of HEAD, naming counts 1/1 (`--all` and first-parent main), ceilings 2819-15303 s median 12303 s (n=9); filing bands 14918.5 s (n=4) / 7914.5 s (n=4) / 2819 s (n=1); own row `t_261214231241be4854` decodes filed 23:12:41Z | 2026-12-14 | tool (git measurement) | Cohort train, ceilings, naming counts |
| S3 | Location-scoped own-row FIX scan of each wave-44 commit message + landed diff this run: 0/9 own-row markers; 6 naive pattern lines in 2 diffs (`320f550` git29: 5 lines quoting git38 wave-31 `ac3291c9` + round-3 `cff8db65`/`bb95a1db` + 1 definition; `510d8fe` git36: 1 generic quote), all prose, scoped out | 2026-12-14 | tool (Mq) | Recovery evidence set F = empty, F2 guard |
| S4 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`; re-read verbatim 2026-12-14); no board export in clone | 2026-12-14 | tool | NIC boundary for every per-row hub second |
| S5 | `studies/git36-fix-landed-recovery-wave12-1214.md` (this seat, 2026-12-14): 0/7 citable FIX recoveries on wave-12 | 2026-12-14 | tool (peer study) | Direct predecessor, marker criterion |
| S6 | `studies/git36-fix-to-landed-wave30-1214.md` (this seat, 2026-12-14): 0/7 recoveries, ceiling filed->commit 19.27-337.90 min median 37.62 min | 2026-12-14 | tool (peer study) | Predecessor recovery series |
| S7 | `studies/git36-fix-to-landed-wave39-1214.md` (this seat, 2026-12-14): 0/4 recoveries, 1/4 lander-salvage, location-scoped marker rule (prose quote = false positive), ceiling median 171.36 min | 2026-12-14 | tool (peer study) | Prose-hit exclusion rule, salvage caveat |
| S8 | `studies/git29-fix-to-landed-wave44-1214.md` on branch commit `62bd8ef` (2026-12-14): same 22:58Z train priced 9/9, 0/9 own-row FIX markers, ceiling median 12303 s; owns FIX->READY->LANDED legs on this cohort, cited not pooled | 2026-12-14 | tool (branch-only context) | Sibling corroboration, gap boundary |
| S9 | `studies/git22-claimed-to-land-cycle-time-wave44-1214.md` on branch commit `e6018bf` (2026-12-14): same 9-commit train, median board age 205.05 min; owns cycle-time facet, cited not pooled | 2026-12-14 | tool (branch-only context) | Sibling corroboration, train identity |
| S10 | `studies/git32-fix-landed-recovery-wave46-1214.md` (2026-12-14): wave-46 0/9 own-row FIX markers, all round-1 clean; ranked-rule template for recovery pricing | 2026-12-14 | tool (peer study) | Next-wave comparator, rule form |
| S11 | `studies/git4-fix-to-landed-wave43-1214.md` (2026-12-14): wave-43 NIC in its clone, 0/15 priced, "0 FIX" not claimed; previous-wave anchor for the series wave-44 extends | 2026-12-14 | method | Previous-wave censoring precedent |
| S12 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->re-READY 911 s, re-READY->LANDED 732 s, FIX->LANDED 1603 s (n=4 each); identical-form repeats 0/8 PASS at median interval 1622 s (n=5), form changes 7/7 PASS | 2026-12-14 | method | Dated FIX-leg scales (cited, not pooled), form-change split |
| S13 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): FIX->READY median 1274 s (n=13, 308-10262 s), outside-FILES band 548 s (n=6) | 2026-12-14 | method | Dated FIX-leg scale (cited, not pooled) |

Dated tally: S1-S13 = 13 dated sources, 2026-12-14, inside the 60-day tool threshold at reference
date 2026-12-14. Medians and interval arithmetic are ordinary stdlib `datetime`/`statistics`
computations on the stated rows (proven math, flagged, not counted).

## FILES

studies/git36-fix-landed-recovery-wave44-1214.md (new, this file only)

## CHECK

Brief CHECK: `test -f studies/git36-fix-landed-recovery-wave44-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-fix-landed-recovery-wave44-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git36-fix-landed-recovery-wave44-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file as row work; the pre-existing
harness `opencode.json` edit (present before this row's first edit) is restored before commit
and never staged.
