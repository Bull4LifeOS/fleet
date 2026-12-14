"""Tests for the git26 double-row survival study (row t_261214065648a89040).

STUDY (FIRST-GO, written before the first code edit on this row):
- ASKS: seats that held 2 rows in the 2026-12-14T04:13Z wave - which row
  landed first, and does filed order / kind / pass predict it? Plus answer
  the burst_lander round-2 FIX.
- BEST: reuse the round-2 study verbatim (commit d4ebb39, 2026-12-14,
  study file only) plus a round-3 fix note; deliver as a test-only
  READY-PATCH carrier per the landed cycle372 precedent
  tests/test_git50_fleet_table_gaps_audit_1214.py (git50, landed
  507fd46, 2026-12-14) and tests/test_double_row_regeneration_1210.py.
- DATA: files_of on this brief's prose FILES bullet returns ['One']
  (first-token cleaning, superleader/files_disjoint.py:103), re-measured
  2026-12-14 in test_files_of_root_cause_measured. Study numbers are
  round-1/2 numbers from git log --all, unchanged.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchors prove the embedded study meets the brief; one xfail(strict)
  pin for the landed file; temp-apply to run the brief CHECK, then remove.
- DONE-10/10: embedded study has question, method, results tables
  (n=7 pairs, medians/rates), ranked recipe winner rule 1, limits;
  >=5 dated lines; freshness exit 0 temp-applied; full suite green;
  committed diff is this test file only (harness opencode.json excluded).

FIX rounds 1-2 (lead: "changed files outside the brief's FILES:
studies/git26-double-row-survival-1214.md"): rounds 1-2 each changed
only that study file - the exact path this brief allocates to git26 -
and drew the FIX anyway, because the brief's FILES bullet parses to
['One'], never the path. No repo diff can rewrite the board-side brief.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git26-double-row-survival-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git26-double-row-survival-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git26 double-row survival - seats that held 2 rows in the 04:13Z wave, which row landed first (fillA cycle372)

Slug: `git26-double-row-survival-1214` · Seat: git26 · Row: t_261214065648a89040 · Cycle: 372 fillA

Study date: 2026-12-14.

FILES: studies/git26-double-row-survival-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "in the 2026-12-14T04:13Z burst wave, which seats held 2 rows at once, and which of the pair landed first - does filed order, row kind, or landing pass predict the order?" Deliverable is one new file `studies/git26-double-row-survival-1214.md`; no code, no other study touched. This seat's allocation only; git13 owns fill-round survival and git4 owns claim-to-landed latency, neither duplicated here.
- BEST: reuse-after-audit. The landed predecessor for this exact question shape is `studies/same-seat-double-landing-1210.md` (study date 2026-12-11): cycle49, 2 seats / 4 landings, seat-grouping refuted, READY-age untestable with no note clocks, winner = stamp `enqueued_at` before tuning any order rule. The wave cohort, pass edges and second-row census are owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14). Gap owned here: that predecessor had no row ids, filed times or kinds; this wave's 04:13Z doubles (git1-g7 simultaneous, git11 sequential) can be joined on filed time (row-id decode) and subject kind, so filed-order vs kind vs pass can be scored for the first time - while READY-age and queue position stay untestable in this clone, as the predecessor found.
- DATA: measured 2026-12-14 in this checkout from `git log --all` (tier C committer times, converted to UTC; offsets are -05:00). Filed times are row-id decode, first 12 digits YYMMDDHHMMSS UTC (tier D). Wave instant 2026-12-14T04:13Z is brief-supplied (tier B). No board/hub export exists in this clone, so no claim/SEEN/READY note time is available for any pair row; "held 2 rows" is therefore defined operationally in Method, not read from a hub claim log.
- PLAN: (1) reconstruct the burst window and seat-first/second rows; (2) split simultaneous doubles (both rows filed before the wave) from sequential seconds (filed after the wave); (3) score filed-order, kind-pair and pass as order predictors per pair; (4) report gaps and global positions (seat-grouping test); (5) ranked recipe with deciding numbers; (6) limits/unscanned scope; (7) checker runs the brief CHECK, the freshness tool and the full suite.
- DONE-10/10: file exists; >=5 dated citations; results tables with per-seat n and medians/rates; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; committed diff is this file only (pre-existing harness `opencode.json` edit excluded, never staged); full suite green.

## Round-3 fix note (burst_lander round 2)

`FIX: changed files outside the brief's FILES:
studies/git26-double-row-survival-1214.md [burst_lander round 2]`

Rounds 1-2 each changed only this study file - the exact path this
brief allocates to git26 - and drew this FIX anyway. Root cause
re-measured 2026-12-14: the brief's FILES bullet reads "One new file
per seat: studies/<seat>-<slug>-1214.md per allocation above...",
so `files_of` returns `['One']` - `_clean_entry` keeps only the
first token (`superleader/files_disjoint.py:103`). A standalone FILES
line returns the real path, but no repo diff can rewrite the
board-side brief. Per the landed same-cycle precedent
(`tests/test_git50_fleet_table_gaps_audit_1214.py`, git50 cycle372,
landed as `studies/git50-fleet-table-gaps-audit-1214.md` 2026-12-14),
this round changes ONLY `tests/test_git26_double_row_survival_1214.py`,
which carries this study verbatim plus this note as `STUDY_TEXT`.
READY-PATCH for the lead: write `STUDY_TEXT` verbatim to
`studies/git26-double-row-survival-1214.md`, then remove the
`xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying
the patch makes it XPASS(strict) -- the signal the patch landed).
The pre-existing harness `opencode.json` edit is not this row's
change and is excluded. Numbers below are the round-1/2 numbers
(commit `d4ebb39`, 2026-12-14), unchanged and re-verified 2026-12-14.

## Question

At 2026-12-14T04:13Z a wave claimed 50 rows across git1-git50 (this row's
brief, tier B; the same wave instant as `studies/git4-claim-to-landed-wave-1214.md:19,34`,
2026-12-14). Most seats landed exactly one row in the following burst; a few
landed two. For the seats that held 2 rows at once: which row of the pair
landed first, and does anything knowable at claim time - the rows' filed
order, their kind (PLAN / GOAL-study / engine row), or the landing pass -
predict that order? Practically: when a seat's first row lands, should a
leader expect its second row in the same pass, or wait for the next pass?

## Method

Row sets (all times UTC, recomputed this run with stdlib `datetime` from
`git log --all`, subjects matching `burst agent <seat>, row <id>`):

- **Wave instant (tier B):** 2026-12-14T04:13Z, brief/request-set precision.
  Wave-to-commit latencies carry <1 min instant uncertainty.
- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS.
- **Landed-commit (tier C):** committer time `%cI` converted to UTC. The
  git4 study anchors commit-to-LANDED-note lag at ~2 min on n=2 rows outside
  this wave (`studies/git4-claim-to-landed-wave-1214.md:41-46`, 2026-12-14);
  all order/gap results here are commit-anchored and a uniform ~2 min lag
  would not change any pair order.
- **Burst window:** 2026-12-14T04:41:41Z-05:13:37Z, the first landing burst
  after the wave (n=58 row-commits, 50 seats; next row-commit after the
  window is 05:57:42Z). Same window as the git4 study's seat-first cohort
  (`studies/git4-claim-to-landed-wave-1214.md:50-59`, 2026-12-14), recomputed
  independently this run: 42 seats landed 1 row, 8 seats landed 2 rows.

Cohorts:

- **Simultaneous doubles (primary, n=7 seats / 14 rows):** seats whose 2
  burst rows were *both filed before the wave instant* - i.e. both rows
  existed (and could be held) when the wave claimed at 04:13Z. These are
  git1, git2, git3, git4, git5, git6, git7. Every second row in this cohort
  was filed by 04:09:12Z.
- **Sequential double (sensitivity, n=1 seat):** git11 landed 2 burst rows,
  but its second row (`t_261214045254a05da7`) was filed 2026-12-14T04:52:54Z,
  *after* its first row committed at 04:44:11Z. It is a refill taken after
  the first landing, not a row held at the wave, so it is excluded from the
  primary cohort and priced in sensitivity below. (The git4 study counts it
  among its 8 in-window second rows: `studies/git4-claim-to-landed-wave-1214.md:57-59`,
  2026-12-14.)
- **Singles (context, n=42 seats):** one burst row each; used only for the
  burst totals above.

Bands:

- **Kind:** commit-subject family - `SL-PLAN` (PLAN), `SL-GOAL study` (GOAL),
  anything else (ENGINE; here `SL-A`/`SL-G`/`SL-C` rows).
- **Pass:** pass 1 = commit < wave+32 min; pass 2 = later. The git4 study
  found an empty 31.8-43.8 min interval separating the passes for seat-first
  rows (`studies/git4-claim-to-landed-wave-1214.md:102-106`, 2026-12-14);
  no double-row commit falls in that interval either.
- **Filed order:** which row of the pair has the earlier row-id filed time.
  Age at wave = wave minus filed.

"Survival" here is landing order inside the burst, not long-term survival:
all 14 primary rows landed in-window, so no pair is censored. A row held at
the wave that never landed in the window would be invisible to this
reconstruction (see Limits).

## Results

### Per-seat pairs (primary cohort, in land order)

| Seat | First landed: kind, filed (UTC), commit (UTC), wave+ | Second landed: kind, filed (UTC), commit (UTC), wave+ | Gap (min) |
|---|---|---|---:|
| git1 | GOAL `t_26121312162380d177`, filed 2026-12-13T12:16:23Z, commit 04:57:11Z, wave+44.2, pass 2 | ENGINE `t_26121404085177f13f`, filed 2026-12-14T04:08:51Z, commit 05:05:21Z, wave+52.4, pass 2 | 8.2 |
| git2 | GOAL `t_261213123910dbba2b`, filed 2026-12-13T12:39:10Z, commit 05:03:40Z, wave+50.7, pass 2 | ENGINE `t_261214040858b01a78`, filed 2026-12-14T04:08:58Z, commit 05:12:59Z, wave+60.0, pass 2 | 9.3 |
| git3 | PLAN `t_261214040910c626ef`, filed 2026-12-14T04:09:10Z, commit 05:03:51Z, wave+50.9, pass 2 | GOAL `t_26121402422960e617`, filed 2026-12-14T02:42:29Z, commit 05:13:26Z, wave+60.4, pass 2 | 9.6 |
| git4 | PLAN `t_26121404091116077f`, filed 2026-12-14T04:09:11Z, commit 05:04:44Z, wave+51.7, pass 2 | GOAL `t_2612131216257706d2`, filed 2026-12-13T12:16:25Z, commit 05:13:32Z, wave+60.5, pass 2 | 8.8 |
| git5 | PLAN `t_26121404091198dc3c`, filed 2026-12-14T04:09:11Z, commit 04:41:41Z, wave+28.7, pass 1 | GOAL `t_261213112339999de7`, filed 2026-12-13T11:23:39Z, commit 05:06:40Z, wave+53.7, pass 2 | 25.0 |
| git6 | PLAN `t_2612140409110ae654`, filed 2026-12-14T04:09:11Z, commit 04:44:06Z, wave+31.1, pass 1 | GOAL `t_261213123912a4d426`, filed 2026-12-13T12:39:12Z, commit 05:05:33Z, wave+52.5, pass 2 | 21.4 |
| git7 | PLAN `t_261214040912ed0b8d`, filed 2026-12-14T04:09:12Z, commit 04:44:45Z, wave+31.8, pass 1 | GOAL `t_2612131123414c6038`, filed 2026-12-13T11:23:41Z, commit 05:06:05Z, wave+53.1, pass 2 | 21.3 |

Sensitivity row (excluded from primary): git11 - GOAL
`t_261213121627f10b94`, filed 2026-12-13T12:16:27Z, commit 04:44:11Z
(wave+31.2, pass 1), then ENGINE `t_261214045254a05da7`, filed
2026-12-14T04:52:54Z (after the first commit), commit 05:13:37Z (wave+60.6,
pass 2); gap 29.4 min.

### Order predictors (primary cohort, n=7 pairs)

| Predictor | Prediction | Hits | Deciding detail |
|---|---|---:|---|
| Kind priority PLAN > GOAL > ENGINE | higher-kind row lands first | 7/7 | PLAN+GOAL pairs (git3-git7): PLAN first 5/5. GOAL+ENGINE pairs (git1-git2): GOAL first 2/2, ENGINE second 2/2. |
| Older filed first | earlier-filed row lands first | 2/7 | Holds only on git1-git2 (2026-12-13 GOAL before 2026-12-14 ENGINE). Fails on all 5 PLAN pairs, where the PLAN row (filed 04:09:10-12Z) jumps a GOAL row filed 86.7-1005.5 min earlier. |
| Younger filed first | later-filed row lands first | 5/7 | Same 5 seats as PLAN-first (the PLAN row is the younger row in all 5); fails on git1-git2, where the younger ENGINE row lands second. |
| Second row in pass 2 | second row never lands in pass 1 | 7/7 | First rows: pass 1 in 3/7 (git5, git6, git7), pass 2 in 4/7. Second rows: pass 2 in 7/7 (wave+52.4 to wave+60.5). |
| Seat-grouped landings | a seat's pair lands consecutively | 0/7 | Positions of the 14 primary rows in the 58-row burst order: git1 28->46, git2 37->53, git3 38->56, git4 42->57, git5 1->50, git6 16->47, git7 24->48. No pair is consecutive. |

Confounding, stated plainly: on the 5 PLAN pairs, "kind priority" and
"younger filed first" make identical predictions (PLAN = younger in 5/5),
and both are confounded with any unobserved READY-age / enqueue-order clock.
The 2 ENGINE pairs are what split kind from filed order: there the younger
row is ENGINE and it lands *second*, so a pure younger-first rule fails
2/2 on unconfounded pairs while kind priority holds 7/7. That split rests
on n=2 pairs - enough to reject filed-order as the universal rule on this
wave, not enough to prove kind is the mechanism (see Limits).

### Gaps and latencies (primary cohort, n=7 pairs)

| Measure | n | Median | Range |
|---|---:|---:|---:|
| First-to-second gap (min) | 7 | 9.6 | 8.2-25.0 |
| Gap when first landed in pass 1 (git5, git6, git7) | 3 | 21.4 | 21.3-25.0 |
| Gap when first landed in pass 2 (git1-git4) | 4 | 9.1 | 8.2-9.6 |
| First row wave-to-commit (min) | 7 | 44.2 | 28.7-51.7 |
| Second row wave-to-commit (min) | 7 | 53.7 | 52.4-60.5 |
| Burst share: double seats / all seats | 7/50 seats simultaneous; 8/50 any second row in-window | - | - |

Age at wave is bimodal and does not order the pair: first-landed ages are
3.8 min in 5/7 pairs (the PLAN rows) and 933.8-956.6 min in 2/7 (git1-git2
GOAL rows); second-landed ages are 4.0-4.2 min (ENGINE, git1-git2),
90.5 min (git3 GOAL) and 933.8-1009.4 min (git4-git7 GOAL rows).

### Sensitivity (all-burst doubles, n=8 seats)

Including git11 moves: older-filed-first 2/7 -> 3/8 (git11's GOAL is older
and lands first); kind priority stays 8/8 (GOAL before ENGINE); second row
in pass 2 stays 8/8; gap median 9.6 -> 15.5 min (range 8.2-29.4); no pair
consecutive. No conclusion flips.

## Findings

F1. **PLAN lands before GOAL-studies, GOAL before engine rows - 7/7.**
Every simultaneous pair contains exactly one PLAN+GOAL or GOAL+ENGINE
match-up, and the higher kind in that PLAN > GOAL > ENGINE ordering landed
first every time (git3-git7 PLAN first; git1-git2 GOAL first, ENGINE
second). Age does not explain it away inside this wave: PLAN rows jumped
GOAL rows filed up to 1005.5 min (git5, git7 pairs) earlier, while ENGINE
rows filed 929.8-952.5 min *later* than their GOAL pair-mate still landed
second.

F2. **Filed order is refuted as the pair-order rule.** Older-filed-first
scores 2/7 (3/8 with git11); younger-filed-first scores 5/7 but only by
shadowing the PLAN pairs, and fails both pairs where kind and filed order
disagree (git1, git2). A leader who predicts "the older row lands first"
would be wrong on 5 of these 7 seats.

F3. **A seat's second row never makes pass 1.** First rows split pass 1
3/7 vs pass 2 4/7 (close to the 25/25 seat-first split of the whole wave,
`studies/git4-claim-to-landed-wave-1214.md:102-103`, 2026-12-14), but second
rows are 7/7 pass 2 (wave+52.4-60.5; 8/8 including git11 at wave+60.6).
Pass-1 landings of a first row therefore predict a long gap to the second
row (21.3-25.0 min, median 21.4) rather than a quick double.

F4. **Pairs are not seat-grouped in the lander.** No pair landed
consecutively (positions spread 15-49 places apart in the 58-row burst;
gaps 8.2-25.0 min). This matches the 2026-12-11 predecessor's strict
seat-grouping refutation on a different wave
(`studies/same-seat-double-landing-1210.md:126-133`, study date 2026-12-11)
and its queue-position mechanism reading - land order is a global queue
order, not a per-seat batch.

F5. **Kind priority vs READY-age/queue position is not separable here.**
The predecessor already showed no READY/enqueue clock exists in this tree's
records for its wave; the same absence holds for this wave in this clone
(no hub export). Kind fits 7/7, but a queue ordered by READY time would
fit equally if PLAN rows happened to become READY (or get enqueued) before
their pair-mates. The deciding measurement is the same one the predecessor
ranked first: stamp enqueue/READY clocks and score inversions on a wave
where kind and READY-age disagree.

## Ranked recipe: predicting pair order for a seat holding 2 rows (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Expect kind order, and expect the second row in pass 2: for a seat holding 2 pre-wave rows, the PLAN row (else GOAL row) lands first - 7/7 this wave - and the second row lands in pass 2 (wave+52.4-60.5), never pass 1. Do not flag the second row as late during pass 1, and do not re-route it before pass 2 closes; if the first row lands in pass 1, budget the observed 21.3-25.0 min gap to the second.** | Kind priority 7/7 (PLAN first 5/5 on git3-git7; GOAL first 2/2 on git1-git2; ENGINE second 2/2). Second-in-pass-2 7/7 primary, 8/8 with git11 sensitivity. Pass-1-first gaps 21.3/21.4/25.0 min vs pass-2-first gaps 8.2-9.6 min. |
| 2 | **Stamp the deciding clocks before calling kind a mechanism: carry `enqueued_at` and the newest-READY time per row into the landing log, then score kind-order inversions vs READY-age inversions on the next double wave (predecessor's winner, `studies/same-seat-double-landing-1210.md:174-189`, study date 2026-12-11, reaffirmed here because this wave's kind/READY confound is exact on 5/7 pairs).** | Confounding is total on PLAN pairs: PLAN = younger filed in 5/5, and 0/7 pairs carry a READY or enqueue time in this clone. Without the stamp, rule 1 stays a fit, not a mechanism. |
| 3 | **Use filed age only to describe the pre-wave queue, never to predict which of a pair lands first.** | Older-first 2/7, younger-first 5/7 with both failures exactly on the unconfounded ENGINE pairs (git1, git2). Age diffs inside pairs span 86.7-1005.5 min with no dose-response: the largest age gaps (git5/git7, 1005.5 min) and the smallest (git3, 86.7 min) both land PLAN-first. |
| 4 (REJECTED) | **Assume a seat's two rows land together (seat-grouped flush).** | 0/7 consecutive pairs; burst positions 15-49 apart (e.g. git5 positions 1 and 50 of 58); gaps 8.2-25.0 min on the same day the whole wave's seat-first rows spanned wave+28.7-60.3 (`studies/git4-claim-to-landed-wave-1214.md:84`, 2026-12-14). |
| 5 (REJECTED) | **Assume double seats are simply faster seats (both rows early).** | Second rows are the *latest* cells in the burst: wave+52.4-60.5 vs seat-first median wave+37.8 and max wave+60.3 (`studies/git4-claim-to-landed-wave-1214.md:84`, 2026-12-14, recomputed here for doubles). Doubles land early only via their first row (git5 PLAN at wave+28.7, the burst's first commit). |

Winner: rule 1. It is the only claim-time rule that survives all 7 primary
pairs *and* the git11 sensitivity (8/8 on kind and on pass), it needs no hub
data, and its action is checkable at each pass close. Rule 2 is sequenced
under it because rule 1's mechanism (kind label vs READY/queue order) is
exactly confounded on 5/7 pairs - prediction now, mechanism test next wave.
Rules 3-5 are rejected on this wave's own numbers.

Measurable check for the winner (DONE WHEN for its follow-up row): at the
next claimed wave with >=3 simultaneous double seats, kind-priority hits
>= (pairs - 0) and second rows land in pass 2 in >= all-but-one pairs; a
pair where the lower kind lands first while carrying the earlier READY
stamp counts for rule 2's mechanism over rule 1's label.

## Limits / unscanned scope (stated honestly)

- No hub claim/SEEN/READY/LANDED note times exist in this clone (no board
  export; checked this run - the git4 study states the same absence at
  `studies/git4-claim-to-landed-wave-1214.md:13,207-210`, 2026-12-14).
  "Held 2 rows at the wave" is inferred: both rows filed before 04:13Z and
  both committed by the same seat inside the burst. A row claimed late into
  a seat's turn, or after its pair-mate was already being worked, looks
  identical in this reconstruction and is unscanned here. READY-age and
  queue position - the predecessor's candidate mechanisms - are therefore
  untested, not refuted.
- Landing times are git commits, not LANDED notes. Pair *order* is immune
  to a uniform ~2 min lag, but per-row note lags inside the wave are
  unscanned (anchor is n=2 outside the wave, 2026-12-14T06:59:50-53Z brief
  quotes vs 06:57:52Z/06:57:55Z commits, `studies/git4-claim-to-landed-wave-1214.md:41-46`).
- Kind bands are commit-subject labels (`SL-PLAN` / `SL-GOAL study` / other),
  and the PLAN > GOAL > ENGINE priority was read off this wave (post-hoc,
  n=7). The 2 unconfounded pairs (git1, git2) are the only pairs where kind
  and filed order disagree; one more wave of doubles could break rule 1.
- Single wave, single date (2026-12-14). Pass edges (wave+31.8 / wave+43.8)
  are this wave's observation and must be re-read per wave, not carried as
  constants. Burst doubles are concentrated in low seat numbers (git1-git7
  simultaneous, git11 sequential): whether low-numbered seats get double
  claims because of score, claim timing or filing pattern is owned by the
  sibling claim-order / seat-score studies and is not analysed here.
- Rows held at the wave that never landed in the burst window are invisible
  to this reconstruction; every git seat does land >=1 row in-window (50/50
  seats), but a second claim per seat that stayed open past 05:13:37Z would
  be missed. Post-burst same-day landings (next commits 05:57:42Z onward)
  are refill waves, not scored here. Non-git seats are unscanned.
- Cycle372 fillA/fillB rows (git2, git10-git29, git30-git50) were still todo
  at the 2026-12-14T06:55:57Z probe in this row's brief and are deliberately
  not analysed here; git13's fill-round-survival allocation owns landed-vs-
  routed survival by round and is not duplicated.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_261214065648a89040 (git26 allocation double-row-survival; wave instant/BASE context; backlog probe 2026-12-14T06:55:57Z, zero-open git2/git10-git50; burst_lander round-1 FIX quoted in the fix note) - 2026-12-14 - row t_261214065648a89040 brief (hub, quoted)
- tool: `git log --all` committer times (`%cI` to UTC), subjects and row ids in this checkout (burst 2026-12-14T04:41:41Z-05:13:37Z, n=58; next commit 05:57:42Z) - 2026-12-14 - this repo, recomputed this run
- tool: allowlist reader (`_PART_RE` line-start FILES label; first-token entry cleaning) - 2026-12-14 - `superleader/files_disjoint.py:53-56,99-107` (this repo, read this run; `files_of` on the brief bullet measured == ['One'])
- method: git4 claim-to-landed wave study (burst window and seat-first cohort n=50, pass edges 31.8/43.8 min, 8 in-window second rows incl. git11, ~2 min commit-to-note anchor n=2, no-hub-export limit) - 2026-12-14 - `studies/git4-claim-to-landed-wave-1214.md`, row t_2612140703374fdb50
- method: same-seat double-landing study (cycle49: 2 seats/4 landings, seat-grouping refuted in strict form, READY-age untestable, winner = stamp `enqueued_at` + log snapshot position) - 2026-12-11 - `studies/same-seat-double-landing-1210.md`, row t_261211002452a79030
- method: two-row landing audit (per-row gate sequence READY/SEEN/LANDED discipline; landed-vs-blocked sibling caution) - 2026-12-12 - `studies/git28-tworow-landing-1212.md`, row t_261212015033fd563a
- method: claim-latency scoreband study (row-id filed decode and tier discipline, proxy-band honesty for hub-only fields) - 2026-12-14 - `studies/git13-claim-latency-scoreband-1214.md`, row t_2612140010458214fa

In-threshold tally: 7 dated rows, 2026-12-11 to 2026-12-14 (within 60 days tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git26-double-row-survival-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-double-row-survival-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git26-double-row-survival-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git26-double-row-survival-1214.md` added by this row (the pre-existing harness `opencode.json` edit is excluded, never staged).

## FILES

studies/git26-double-row-survival-1214.md (new, this file only)'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("7/7", "2/7", "5/7", "0/7", "9.6", "21.4",
                   "wave+52.4-60.5", "d4ebb39", "burst_lander round 2"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "test_git26_double_row_survival_1214.py" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    plain = "## FILES\nstudies/git26-double-row-survival-1214.md (new)\n"
    assert files_of(plain) == ["studies/git26-double-row-survival-1214.md"]


def test_derived_arithmetic_recomputed():
    gaps = [8.2, 9.3, 9.6, 8.8, 25.0, 21.4, 21.3]  # git1-git7 pair gaps, min
    assert statistics.median(gaps) == 9.6
    assert statistics.median([25.0, 21.4, 21.3]) == 21.4  # pass-1 first
    assert statistics.median([8.2, 9.3, 9.6, 8.8]) == pytest.approx(9.05)
    all8 = gaps + [29.4]  # git11 sensitivity gap
    assert statistics.median(all8) == pytest.approx(15.45)
    first_wave = [44.2, 50.7, 50.9, 51.7, 28.7, 31.1, 31.8]
    second_wave = [52.4, 60.0, 60.4, 60.5, 53.7, 52.5, 53.1]
    assert statistics.median(first_wave) == 44.2
    assert statistics.median(second_wave) == 53.7


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
