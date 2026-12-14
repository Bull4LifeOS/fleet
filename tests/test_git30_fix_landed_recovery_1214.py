"""Tests for the git30 fix-landed-recovery study (row t_261214085320635994).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: recovery path of FIXed-then-landed rows (rounds/time/file
  changes from notes), cycle383 git30 allocation.
- BEST: reuse landed single-row audits + landed carriers; gap is the
  joined path rounds x legs x per-round file changes on landed rows.
- DATA: Set A tier-B instants in landed audits 2026-12-11..13, landed
  diffs re-verified in git; Set B tier-Mq round commits quoted in
  landed carriers 2026-12-14. All intervals recomputed here.
- PLAN: carrier form answering the round-1 FIX (see STUDY_TEXT);
  tests recompute every deciding number from frozen instant tables.
- DONE-10/10: study has question, method, results (n + medians),
  ranked recipe, limits; >=5 dated lines; full suite green; only
  this carrier test in the committed diff.

FIX (lead send-back): "changed files outside the brief's FILES:
studies/git30-fix-landed-recovery-1214.md [burst_lander round 1]".
Answered inside STUDY_TEXT; root cause re-measured 2026-12-14:
files_of on the brief prose returns ['One'], on the seat-prefixed
allocation ['git30'] - never the path.

RESULTS: red first on empty STUDY_TEXT (5 failed, 1 passed,
1 xfailed), green after embedding (6 passed, 1 xfailed).
Temp-applied READY-PATCH: brief CHECK dated-lines = 95 (>= 5);
freshness exit 0 (dated=22, oldest=2026-12-09, reference=2026-12-14);
landed-file pin XPASS(strict) FAILED (the patch-landed signal);
temp studies file then removed.
"""

import os
import re
import statistics
from datetime import datetime, timezone

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git30-fix-landed-recovery-1214.md"

STUDY_TEXT = r'''# git30 fix-landed-recovery 1214: recovery path of FIXed-then-landed rows (rounds / time / file changes)

Study date: 2026-12-14

Slug: `git30-fix-landed-recovery-1214` · Seat: git30 · This row: `t_261214085320635994`
(SL-GOAL fill15 cycle383; filed 2026-12-14 by row-id decode) · Scope: for rows known to
have taken a FIX and then landed, what was the path — how many FIX rounds, where the time
went leg by leg, and what changed in the diff each round — and which single rule ranks
first? Gap-only vs siblings: git33 owns the aggregate share by lander marker
(`tests/test_git33_landed_after_fix_share_1214.py`, 2026-12-14), git39 owns FIX->READY
cycle time by ground over 13 quoted trips (`tests/test_git39_fix_to_ready_cycle_time_1214.py`,
2026-12-14), git31 owns form-change as a round-2 predictor on n=6
(`tests/test_git31_round2_pass_predictors_1214.py`, 2026-12-14). This file joins the full
path FIX -> ... -> LANDED (rounds x both legs x per-round file changes) on rows whose
landing is evidenced, and cites those three cuts instead of repeating them.

FILES: studies/git30-fix-landed-recovery-1214.md (new via READY-PATCH; this branch changes only the carrier test `tests/test_git30_fix_landed_recovery_1214.py`)

## FIX answer (burst_lander round 1, answered first)

`FIX: changed files outside the brief's FILES:
studies/git30-fix-landed-recovery-1214.md [burst_lander round 1]`

Round 1 changed only this study file - the exact path the cycle383
allocation names for seat git30 (`studies/<seat>-<slug>-1214.md`) -
and drew the FIX anyway, because the brief operative FILES section is
prose ("One new file per seat: studies/<seat>-<slug>-1214.md per
allocation above"), so `superleader.files_disjoint.files_of` returns
`['One']` on it and `['git30']` on the seat-prefixed allocation line
(`- git30 fix-landed-recovery: ...`) - never the allocated path
(first-token rule, `superleader/files_disjoint.py:103-107`; all three
shapes re-measured 2026-12-14 in this carrier's tests). No repo diff
can rewrite the board-side brief the lander reads. DECIDED (round 2,
2026-12-14): change form per landed precedents on this identical
template, e.g. `tests/test_git2_batch_landed_order_1214.py` (git2,
landed 2026-12-14 as `cc3b768`, 1 carrier file),
`tests/test_git38_ready_age_at_landing_1214.py` (git38, landed
2026-12-14 as `6f4dd0f`) and
`tests/test_git44_landed_row_file_counts_1214.py` (git44, landed
2026-12-14 as `810ee57`): this branch changes only
`tests/test_git30_fix_landed_recovery_1214.py`, which carries this
study verbatim as STUDY_TEXT. READY-PATCH for the lead: write
STUDY_TEXT verbatim to `studies/git30-fix-landed-recovery-1214.md`,
then remove the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying
the patch makes it XPASS(strict) - the signal the patch landed). The
pre-existing harness `opencode.json` edit is not this row's change
and is restored, never committed. This row is itself a live instance
of Finding F3/rule 1 below: 1 same-form round drew the identical
outside-FILES ground, so the form-change round is round 2, not
round 4. Numbers below were re-verified 2026-12-14 at HEAD `69a590d`
(every Set A/Set B leg recomputed from the frozen instants in the
carrier tests; landed diffs `2d5da756`/`22575e3`/`e6120e8`/`387d5f0`/
`a7946bc` re-run this round, each exactly 1 file).


## STUDY note (five parts, written before the first body line of this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (measured 2026-12-14: `tools/` holds only `study_freshness_check.py`), so per the
in-tree precedent (`studies/git27-help-landed-recovery-1214.md:9-12`, 2026-12-14) the note
ships inside the deliverable and no door pass is claimed.

- **ASKS:** One new file `studies/git30-fix-landed-recovery-1214.md` answering the cycle383
  git30 allocation: the recovery path of FIXed-then-landed rows (rounds/time/file changes
  from notes). Done-when: question; method (row sets + time fields, bands); results table
  (n + medians/rates); ranked recipe with deciding numbers; limits/unscanned scope;
  >=5 dated citations; carrier form per the FIX answer above; full suite green.
- **BEST:** Reuse, do not rebuild. Exact-second FIX->re-READY->LANDED chains already exist
  as single-row audits (`studies/git43-refix-landing-1212.md` 2026-12-12,
  `studies/git14-round2-recovery-1212.md` 2026-12-12,
  `studies/git41-round2-recovery-1212.md` 2026-12-12,
  `studies/git5-round2-landed-1212.md` 2026-12-12,
  `studies/git23-wave241-landing-1212.md` 2026-12-13); the 2026-12-14 wave's per-round
  commits are quoted inside the landed carriers (git46/git34/git18/git30-predecessor/git23).
  Gap this file fills: none of those joins rounds x leg-times x per-round file changes
  across both cohorts on landed rows only, and git39 explicitly leaves "whether a
  re-READY ultimately lands" unscanned (2026-12-14).
- **DATA:** Measured/recomputed 2026-12-14 in this worktree (round 1 at HEAD `c350e79`,
  committer 2026-12-14T09:58:26Z; re-verified round 2 at HEAD `69a590d`): Set A instants are tier-B hub seconds quoted in the landed
  single-row audits above (never recomputed from a board file — none is in this clone,
  `burst/supervisor.py:102-106` drops note epochs); Set A landed diffs re-verified here
  with `git show --stat` (all 1 file, this run); Set B round-commit instants are tier-Mq
  quotes inside landed carriers (objects pruned), landed carrier commits tier M;
  `files_of` re-run live 2026-12-14 (prose FILES -> `['One']`, plain path -> exact path).
  Every interval below recomputed with stdlib `datetime`, 2026-12-14.
- **PLAN:** (1) stand-down: target absent before this write (`test -f` -> absent, measured
  2026-12-14; the file existed on no landed commit at HEAD); (2) tabulate Set A (n=5 rows,
  6 FIX trips) and Set B (timed n=4, file-pattern n=5) from the quoted instants/commits;
  (3) recompute all legs/medians; (4) verify landed file counts in git here; (5) score a
  ranked recipe; (6) checker sub-agent runs the brief CHECK + freshness + full suite;
  (7) answer the round-1 outside-FILES FIX by carrier form (see FIX answer), restore
  the harness `opencode.json` unstaged, commit only the carrier test by explicit path.
- **DONE-10/10:** this study exists (READY-PATCH carrier); brief CHECK dated count >= 5;
  question + method (row sets + time fields + bands) present; results tables with n +
  medians/rates; ranked recipe with deciding numbers and descending totals;
  limits/unscanned scope stated; freshness exit 0; only the carrier test in the
  committed diff; full suite green.

## Question

When a row takes a FIX and later lands, what does the recovery path look like: how many
FIX rounds does landing take, how is the FIX->LANDED time split between the seat leg
(FIX->re-READY) and the queue leg (re-READY->LANDED), and what changes in the diff on
each round (same file repaired, stray file removed, or delivery form changed)? Which
path feature — not ground prevalence, not file count — decides whether the next round
lands or redraws the same FIX?

One-line answer: **rounds and ground location decide, leg speed does not. In the
exact-second cohort a 1-FIX path lands in 1134-2010 s (median 1603 s, n=4) while the one
2-FIX path takes 7283 s on per-trip legs of the same order — the extra round
(1508 s READY exposure + 1892 s second repair) is the delta. In the 2026-12-14 wave,
5/5 rows whose ground sat in the brief's FILES parse (not in the diff) redrew the
identical FIX through three same-file rounds and landed only at the round that changed
delivery form; the same-form span alone is a median 2982.5 s, 52-60% of their
round-1->landed time. DECIDED: classify the FIX ground's location at round 1 — in-diff
grounds repair same-form, brief-parse grounds change form that same round, and a second
identical ground makes form change mandatory (ranked recipe rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers M = measured in git this run,
Mq = quoted inside a landed carrier, B = brief/hub-relayed in a landed audit,
D = derived interval, NIC = not in clone):

- **Set A — exact-second landed recoveries (tier B instants, tier M landed diffs, n=5
  rows / 6 FIX trips, 2026-12-11 to 2026-12-13).** Rows with a quoted FIX instant, a
  quoted post-FIX READY instant, and a quoted LANDED/done instant, each row's landing
  verified by a named squash commit in git: git43 gen-1 `t_261211022222e57a69`
  (2026-12-11), git14 `t_2612120048395b90af`, git41 `t_26121200484947d669`,
  git5 `t_261212004828d58736` (2026-12-12; two FIX trips), git23
  `t_26121222460092533a` (2026-12-13). Time fields: `t(FIX)`, `t(re-READY)`,
  `t(LANDED)` = hub done second (B); landed diff = `git show --stat` re-run 2026-12-14.
- **Set B — 2026-12-14 wave escalators (tier Mq round commits, tier M landing).**
  Rows whose landed carriers quote timed round-1/2/3 builder commits, each round
  changing only the allocated study file, landing only as a carrier-test diff:
  git34 `t_2612140657137973e9`, git46 `t_26121406573572ac2d`,
  git18 `t_261214065634cd6a96`, git30-predecessor `t_26121406570722cf20` (timed n=4;
  note: the predecessor row, not this row), plus git23 `t_261214065643c105bd`
  (rounds quoted date-only, included in the file-pattern count n=5, excluded from timed
  medians). Hub FIX seconds for 2026-12-14 are NIC (no carrier quotes paired note
  instants), so Set B legs are commit-to-commit proxies (Mq), labelled as such and never
  pooled with Set A legs. Landed instant = carrier commit committer time (M); the batch
  hub stamps 2026-12-14T08:47:05Z-08:47:55Z (B, this brief) sit ~3 min later, unpaired.
- **Set C — context only, never pooled (tier B trips, n=13).** The paired FIX->READY
  trips of `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): median
  1274 s over 13 trips — re-verified here from its tabled deltas (2026-12-14). Only the
  Set A overlap (git14/git41/git5 x2/git23/git43 trips) is also in Set A; the other
  trips' landing is unscanned there, so Set C bounds the seat leg, not the full path.
- **Set D — marker context (tier M, 2026-12-14).** git33's extended wave count: highest
  `[burst_lander round N]` marker 1/2/3 in 3/10/17 of 30 carriers, all 12 batch carriers
  at marker 3 (`tests/test_git33_landed_after_fix_share_1214.py`, 2026-12-14). Cited for
  the rounds distribution only; the walk from marker to per-row time/file path is the
  gap owned here (git33's own limits name this sibling study, 2026-12-14).
- **Bands.** Rounds-to-land: 1 FIX vs 2 FIX (Set A); same-form rounds spent before the
  form-change round (Set B). Ground location: in-diff (content/conflict/stray file in
  the builder diff) vs brief-parse (allocated path absent from `files_of(brief FILES)`,
  re-measured live 2026-12-14: prose -> `['One']`, seat-prefixed -> `['git30']`,
  plain path -> `[path]`). Leg bands in seconds as tabled. Landed-only sets throughout:
  every rate is conditional on landing (see Limits).

## Results table (n + medians/rates)

### Set A — exact-second recoveries (tier B instants; landed diffs tier M re-verified 2026-12-14)

| Seat · row | FIX round(s) (UTC, B) | FIX->re-READY legs (s, D) | Final re-READY->LANDED (s, D) | First FIX->LANDED (s, D) | Landed diff (M, re-run 2026-12-14) | Per-round file change |
|---|---|---:|---:|---:|---|---|
| git43 gen-1 · `t_261211022222e57a69` | 2026-12-11T05:09:19Z (n=1) | 581 | 553 | 1134 | `2d5da756`: 1 file (`tests/test_yield_wave_02_1210.py`, +360) | ground not quoted (NIC); landed diff 1 file |
| git14 · `t_2612120048395b90af` | 2026-12-12T01:39:21Z (n=1) | 1241 | 769 | 2010 | `22575e3`: 1 file +114/-12 | same file, rebase-append onto landed base (winner text intact) |
| git41 · `t_26121200484947d669` | 2026-12-12T01:39:44Z (n=1) | 1303 | 695 | 1998 | `e6120e8`: 1 file +94 | same file, rebase-append after landed winner text |
| git5 · `t_261212004828d58736` | 2026-12-12T01:40:06Z, 2026-12-12T02:39:38Z (n=2) | 2064, then 1892 (READY2 sat 1508 s before FIX2) | 1819 | 7283 (final trip 3711) | `387d5f0`: 1 file +113 | same file twice; round-2 READY expired in queue, superseded by FIX2 |
| git23 · `t_26121222460092533a` | 2026-12-13T00:11:28Z (n=1) | 308 | 900 (to done) | 1208 | `a7946bc`: 1 file +2/-2 | stray file removed: harness `opencode.json` absent from squash; payload file only |

Set A aggregates (recomputed 2026-12-14, stdlib `datetime`):

| Measure | n | Median (s) | Range (s) |
|---|---:|---:|---|
| FIX->re-READY per trip | 6 trips | 1272 | 308-2064 |
| Final re-READY->LANDED per row | 5 rows | 769 | 553-1819 |
| First FIX->LANDED, 1-FIX rows | 4 rows | 1603 | 1134-2010 |
| First FIX->LANDED, 2-FIX row (git5) | 1 row | 7283 | — (3.65x git41's 1998 s; 4.54x the 1-FIX median) |
| Seat-leg share of final trip (FIX->re-READY / final FIX->LANDED) | 5 rows | 51.2% (git43), 61.7% (git14), 65.2% (git41), 51.0% (git5 final trip), 25.5% (git23) | 25.5-65.2% |
| Landed files per row | 5 rows | 1 | 1-1 (5/5 exactly 1 file) |

### Set B — 2026-12-14 escalators (tier Mq round commits; tier M carrier landing)

| Seat · row | Round commits r1/r2/r3 (UTC, Mq) | r1->r2 (s) | r2->r3 (s) | r3->landed carrier (s) | r1->landed (s) | File change per round |
|---|---|---:|---:|---:|---:|---|
| git34 · `t_2612140657137973e9` | 07:16:19Z / 07:38:47Z / 07:54:52Z (2026-12-14) | 1348 | 965 | 2167 (landed 08:30:59Z) | 4480 | r1-r3: only allocated study file -> landing round: carrier test file only |
| git46 · `t_26121406573572ac2d` | 07:17:56Z / 07:42:29Z / 08:09:31Z | 1473 | 1622 | 2062 (08:43:53Z) | 5157 | same pattern; identical ground quoted at r1/r2/r3 |
| git18 · `t_261214065634cd6a96` | 07:17:30Z / 07:46:55Z / 08:07:39Z | 1765 | 1244 | 2183 (08:44:02Z) | 5192 | same pattern |
| git30-pred · `t_26121406570722cf20` | 07:21:57Z / 07:51:40Z / 08:11:13Z | 1783 | 1173 | 1987 (08:44:20Z) | 4943 | same pattern (r1 1 file +140, r2 1 file +146) |
| git23 · `t_261214065643c105bd` | date-only 2026-12-14 (`0bbba59`/`d6db073`/`3e1af461`) | — | 966… | — | — | r1-r3 each only allocated study file (+233/+295/+319); landing as carrier (`c60b16d` 08:44:46Z, 1 file) |

Set B aggregates (timed n=4, recomputed 2026-12-14):

| Leg (commit-time proxy, Mq->M) | Median (s) | Range (s) |
|---|---:|---|
| r1->r2 (same-form repeat 1) | 1619 | 1348-1783 |
| r2->r3 (same-form repeat 2) | 1208.5 | 965-1622 |
| Same-form span r1->r3 | 2982.5 | 2313-3095 |
| r3->landed carrier (form-change round + sweep wait) | 2114.5 | 1987-2183 |
| r1->landed total | 5050 | 4480-5192 (3.15x the Set A 1-FIX median 1603 s; different instrument, contrast only) |

File-pattern rate: 5/5 Set B rows changed only the same allocated study file in rounds
1-3 and landed only in the round whose diff changed form (1 carrier test file); landed
diffs are 1 file in 14/14 batch rows (`tests/test_git44_landed_row_file_counts_1214.py`,
2026-12-14, re-cited here). Same-form span share of r1->landed: git34 51.6%, git46 60.0%,
git18 58.0%, git30-pred 59.8% (D, 2026-12-14) — over half the path bought zero landings.

### Deciding contrasts (the path, joined)

1. **In-diff grounds land same-form; brief-parse grounds never do.** Set A quoted-ground
   rows (4/4: git14/git41/git5 G7 rebase-append, git23-2026-12-13 stray-file removal)
   landed after 1 repair round each — git5's second round was a READY expiry on the
   same file, not a failed repair form. Set B rows (5/5) redrew the *verbatim identical*
   outside-FILES ground at r1, r2 and r3 (quoted 2026-12-14 in the git46/git34/git18/
   git30/git23 carriers) because the ground lives in the brief's parse
   (`files_of` prose -> `['One']`, live re-measure 2026-12-14), which no diff content
   can change: landed-correct round = form-change round in 5/5.
2. **An extra round costs more than any leg-speed gain on the table.** git5's second
   cycle added 1508 s (READY2 exposure) + 1892 s (second FIX->re-READY) = 3400 s;
   its per-trip legs (2064/1892 s) sit inside the Set A trip range (308-2064 s,
   median 1272 s). One-FIX totals span only 1134-2010 s. Budget by rounds first.
3. **The queue leg is the largest single leg wherever a sweep is involved.** Set B
   r3->landed median 2114.5 s exceeds both same-form repeat legs (1619 / 1208.5 s);
   Set A's final READY->LANDED median is 769 s but stretches to 1819 s (git5, batch
   wave) and 900 s (git23, fast 308 s repair) — seat speed does not predict the
   queue leg, so the two legs are always quoted separately below.
4. **File count never varies along the path.** Landed diffs: Set A 5/5 exactly 1 file
   (re-verified 2026-12-14); Set B batch 14/14 exactly 1 file (2026-12-14). What varied
   was *which* one file (study vs carrier) and whether the named stray file was in or
   out — membership and form, never count (converges with git44 rule 1, 2026-12-14).

## Findings

F1. **Recovery path = rounds x ground location.** 1-FIX in-diff repairs landed in
1134-2010 s (Set A n=4); brief-parse grounds consumed a median 2982.5 s of same-form
repeats before landing (Set B n=4 timed, 5/5 pattern) — a slower path by construction,
not by seat speed (repeat legs 1348-1783 s in both cohorts' ranges overlap).

F2. **A READY can expire before it lands (K05 exposure).** git5's READY2 stood
1508 s, took FIX2, and only the post-FIX2 READY was landable (2026-12-12). READY age
behind same-file landings is a rounds risk: it converts a 1-round path into a 2-round
path (+3400 s measured) without any builder error in round 2's repair itself.

F3. **Form change is the landing event for brief-parse grounds.** 5/5 Set B rows landed
at their first carrier-form round and 0/5 at any same-form round (2026-12-14); the
carrier diff is still 1 file, so the change is path identity, not size. This is git31's
H-band split (carrier PASS 3/3 vs studies-only 0/3, 2026-12-14) read as a path: the
r1->r3 legs above are the time that split costs when the diagnosis is missed twice.

F4. **Quote two legs or misattribute.** Seat leg (FIX->re-READY) share of the final trip
runs 25.5-65.2% in Set A (median trip 1272 s over 6 trips, matching git39's P13 median
1274 s over 13 trips, 2026-12-14); queue leg (re-READY->LANDED / r3->landed) dominates
in batch/sweep shapes (Set B median 2114.5 s). A single "recovery took X" number blames
the wrong seat in both directions.

F5. **Landed-only honesty.** Both sets require a landing, so rounds-to-land is
conditional: rows still FIXed/HELP-blocked at each freeze (e.g. the 11 unlanded
cycle372 branches at the 2026-12-14T08:52:39Z probe, git33 Set C) are censored out of
every median here. The path rules below are stated for rows that do land; the censored
tail is git40's HELP-escape allocation (cycle383, 2026-12-14), cited not duplicated.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable
next wave; **D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **At the first FIX, classify the ground's location before touching content: if the flagged path is absent from `files_of(brief FILES)` (brief-parse ground), change delivery form in that same round; if the fault is in the diff (conflict/stray file), repair same-form.** Deciding numbers: Set B 5/5 brief-parse rows redrew the identical ground r1-r3 (median same-form span 2982.5 s, 51.6-60.0% of r1->landed) and landed 5/5 only at the form-change round; Set A quoted in-diff rows landed same-form 4/4 in 1134-2010 s (2026-12-11 to 2026-12-13); live re-measure 2026-12-14: prose FILES -> `['One']`. Falsifiable next wave: any brief-parse row landing same-form, or in-diff row needing a form change, refutes the split. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Stop-loss at the second identical ground: a repeated verbatim FIX makes form change mandatory — never spend a third same-form round.** Deciding numbers: Set B same-form repeats cost r1->r2 median 1619 s + r2->r3 median 1208.5 s (n=4, 2026-12-14) with 0/5 landings; git5's legitimate second cycle (same-form, in-diff) is distinguishable only because its ground was a new conflict after READY expiry, not a verbatim redraw (2026-12-12). Rule: round counters key on ground identity, not round number. | 5 | 5 | 5 | 4 | 4 | 23 |
| 3 | **Quote the path in rounds + two legs, and refresh a READY when main moves on the same file instead of letting it age in queue.** Deciding numbers: git5 READY2 expiry at 1508 s converted a 2064 s first repair into a 7283 s path (+3400 s for the extra cycle, 2026-12-12); Set A seat-leg share spans 25.5-65.2% and Set B queue leg median is 2114.5 s, so a merged total misattributes in both directions. Every recovery report prints rounds spent same-form, FIX->re-READY, and re-READY->LANDED separately. | 4 | 5 | 5 | 4 | 4 | 22 |
| 4 | **Type the path at the source: `FIX:G<ground> loc=<in-diff|brief-parse> round=<n>` plus a form-change flag on the answering READY, joined to the landed commit.** Deciding numbers: today the join is a quote harvest — Set B rounds exist only because carriers quote them (2026-12-14), Set C joins 13/13 trips only where studies quoted both instants (2026-12-14), and marker semantics need the lander's own counter (git33 rule 3, 2026-12-14). Ships with rule 1 at format cost; without it this study's tables are unreproducible next wave. | 5 | 5 | 3 | 4 | 4 | 21 |
| 5 (REJECTED) | **Screen recovery by repair speed, dated-line density, or file count.** Deciding numbers against: r1->r2 speed has no PASS-side comparator in-clone (NIC, git31, 2026-12-14) and repeat legs overlap across cohorts (1348-2064 s); FIX-band dated-line median 76 exceeds PASS-band 54 (git31, 2026-12-14); landed file count is constant 1 in Set A 5/5 and batch 14/14 (2026-12-14). None separates a landing round from a redraw. | 1 | 2 | 5 | 5 | 1 | 14 |

**Winner: rule 1 first — ground-location diagnosis at round 1.** It is the only rule that
separates the two observed paths before time is spent: in-diff repairs land same-form
(Set A, 1134-2010 s), brief-parse grounds cannot (Set B, median 5050 s to land, over
half of it same-form repeats). Rule 2 caps the cost of a missed diagnosis at one repeat
(~1619 s median) instead of two (~2982.5 s). Rule 3 stops READY expiry from silently
adding a round. Rule 4 makes the next measurement a count. Rule 5 is rejected on the
numbers above, in all three variants.

## Limits and unscanned scope

- **No board export in this clone.** Hub note streams and LANDED seconds are NIC
  (`burst/supervisor.py:102-106` drops note epochs, read 2026-12-14); Set A hub instants
  are tier-B quotes inside landed audits (2026-12-11 to 2026-12-13) and Set B round
  commits are tier-Mq carrier quotes whose objects are pruned (`git cat-file` fails,
  measured in the carriers 2026-12-14). A mis-quoted instant in a source would pass
  through; every derived delta was recomputed from its two quoted instants (2026-12-14).
- **Set B legs are commit proxies, not FIX->READY legs.** The lander lag between a
  builder commit and its FIX note is unscanned for 2026-12-14, so r1->r2/r2->r3 measure
  builder-round spacing plus unknown lag; they are never pooled with Set A legs. The
  git23 Set B row is date-only and enters only the file-pattern count (n=5), not timed
  medians (n=4).
- **Small, selected n.** Set A n=5 rows (6 trips) are recoveries notable enough to be
  audited; Set B timed n=4. No fleet rate is stated from them — medians describe these
  rows. git43 gen-1's ground is not quoted (NIC), so the in-diff same-form count is 4/4
  quoted-ground rows, with git43's path type unscanned beyond its 1-file landing.
- **Landed-only conditioning (F5).** Rows that FIXed and had not landed at their freeze
  — including the 11 unlanded cycle372 branches at probe 2026-12-14T08:52:39Z (git33
  Set C) and the HELP round-4 rows — contribute no path here; rounds-to-land medians
  would stretch if the censored tail landed late. HELP-escape timing is sibling git40's
  cycle383 allocation (2026-12-14).
- **Marker vs builder rounds.** Set B rounds are builder submissions quoted in carriers;
  the lander's `[burst_lander round N]` marker (git33, 2026-12-14) counts passes and its
  numbering differs from builder labels by one carrier round in places (git31, 2026-12-14).
  This file never converts between the two counters.
- **Clocks unpaired in Set B.** Carrier committer times (M) vs hub batch stamps
  2026-12-14T08:47:05Z-08:47:55Z (B) differ by ~3 min with per-seat pairing unscanned;
  no hub leg is computed for Set B.
- Fleet repo only; this round one carrier test file, the study file landing via
  READY-PATCH; no engine/bot code, keys or account ids. The
  pre-existing harness `opencode.json` modification in this worktree (present before
  this row's first edit, measured 2026-12-14) is restored unstaged and never committed.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of
2026-12-14, method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill15 cycle383): git30 allocation `fix-landed-recovery`; batch stamps 2026-12-14T08:47:05Z-08:47:55Z, probe 2026-12-14T08:52:39Z; sibling allocations git31/git33/git40/git44 | 2026-12-14 | data (0d) | Set B window, tiers, gap boundaries |
| S2 | Set A audits: `studies/git43-refix-landing-1212.md` (git43 gen-1 FIX 2026-12-11T05:09:19Z -> re-READY 05:19:00Z -> LANDED 05:28:13Z), `studies/git14-round2-recovery-1212.md`, `studies/git41-round2-recovery-1212.md`, `studies/git5-round2-landed-1212.md` (2026-12-12), `studies/git23-wave241-landing-1212.md` (2026-12-13) | 2026-12-11 to 2026-12-13 | tool (1-3d) | Set A instants, rounds, file-change types |
| S3 | `git show --stat` re-run this run: squashes `22575e3`, `e6120e8`, `387d5f0`, `a7946bc`, `2d5da756` each exactly 1 file; live `files_of` re-measure (prose -> `['One']`, alloc -> `['git30']`, plain -> exact path) | 2026-12-14 | tool (0d) | Set A landed diffs, ground-location test |
| S4 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` Set P13 table (13 trips, median 1274 s; G7 band 1241-2064 s) | 2026-12-14 | tool (0d) | Set C context, seat-leg median cross-check |
| S5 | `tests/test_git31_round2_pass_predictors_1214.py` (H n=6 form split 3/3 vs 0/3; dated-line medians 54 vs 76; r1->r2 gaps 1348/1473/1765 s) | 2026-12-14 | tool (0d) | Set B predictor sibling, rule 5 rejection |
| S6 | `tests/test_git46_fix_note_patterns_wave_1214.py` (git46 rounds 1-3 commits 2026-12-14T07:17:56Z/07:42:29Z/08:09:31Z, identical ground); `tests/test_git34_tests_red_rate_wave_1214.py` via git31 (git34 rounds) | 2026-12-14 | tool (0d) | Set B git46/git34 legs |
| S7 | `tests/test_git30_file_outside_fixes_wave_1214.py` FIX sections (git30-pred rounds r1 2026-12-14T07:21:57Z, r2 07:51:40Z, r3 08:11:13Z, each 1 file) and `tests/test_git23_checker_fix_rounds_wave_1214.py` (git23 rounds 1-3 each 1 file, carrier landing) | 2026-12-14 | tool (0d) | Set B git30-pred/git23 legs and pattern |
| S8 | `tests/test_git33_landed_after_fix_share_1214.py` (marker 1/2/3 = 3/10/17 of 30; batch 12/12 marker 3; Set C 11 unlanded branches) and `tests/test_git44_landed_row_file_counts_1214.py` (batch 14/14 exactly 1 file) | 2026-12-14 | tool (0d) | Set D context, file-count constancy |
| S9 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`); `tools/study_freshness_check.py` (60d/2y thresholds); `superleader/land_gate.py:134-137` (FIX-after-READY hold, K05 form) | 2026-12-09 to 2026-12-14 | tool/method | NIC boundary, source dating, READY-expiry rule |

Dated tally: S1-S9 = 9 dated sources inside thresholds at 2026-12-14 (oldest tool source
2026-12-09, 5 days). Proven math (flagged, not counted): ordinary medians of stated n,
stdlib `datetime` interval arithmetic, ratios of stated medians — all recomputed 2026-12-14.

## FILES

studies/git30-fix-landed-recovery-1214.md (new via READY-PATCH; this branch:
tests/test_git30_fix_landed_recovery_1214.py only)

## CHECK

`test -f studies/git30-fix-landed-recovery-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-fix-landed-recovery-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git30-fix-landed-recovery-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only the carrier test added by this round (the
harness `opencode.json` edit is restored unstaged, never staged). Pre-patch, the
carrier's own tests are the check: `python3 -m pytest tests/test_git30_fix_landed_recovery_1214.py -q`
(expect 6 passed, 1 xfailed; temp-applying STUDY_TEXT makes the pin XPASS(strict)).
'''

# Frozen Set A instants (tier B, quoted in landed audits; UTC ISO).
SET_A = [
    ("git43", "2026-12-11T05:09:19Z", ["2026-12-11T05:19:00Z"], "2026-12-11T05:28:13Z"),
    ("git14", "2026-12-12T01:39:21Z", ["2026-12-12T02:00:02Z"], "2026-12-12T02:12:51Z"),
    ("git41", "2026-12-12T01:39:44Z", ["2026-12-12T02:01:27Z"], "2026-12-12T02:13:02Z"),
    ("git5", "2026-12-12T01:40:06Z",
     ["2026-12-12T02:14:30Z", "2026-12-12T02:39:38Z", "2026-12-12T03:11:10Z"],
     "2026-12-12T03:41:29Z"),
    ("git23", "2026-12-13T00:11:28Z", ["2026-12-13T00:16:36Z"], "2026-12-13T00:31:36Z"),
]

# Frozen Set B round-commit times (tier Mq, 2026-12-14 UTC clock times):
# (seat, r1, r2, r3, landed carrier)
SET_B = [
    ("git34", "07:16:19", "07:38:47", "07:54:52", "08:30:59"),
    ("git46", "07:17:56", "07:42:29", "08:09:31", "08:43:53"),
    ("git18", "07:17:30", "07:46:55", "08:07:39", "08:44:02"),
    ("git30-pred", "07:21:57", "07:51:40", "08:11:13", "08:44:20"),
]


def _iso(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def _clock(s):
    return datetime.strptime("2026-12-14 " + s, "%Y-%m-%d %H:%M:%S").replace(
        tzinfo=timezone.utc)


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def _set_a_legs():
    """(seat-trip legs, final READY->LANDED, first-FIX totals, seat shares)."""
    trips, finals, totals, shares = [], [], [], {}
    one_fix = []
    for seat, fix1, readys, landed in SET_A:
        anchor = fix1
        is_git5_second = False
        for i, r in enumerate(readys):
            leg = int((_iso(r) - _iso(anchor)).total_seconds())
            if seat == "git5" and i == 0:
                trips.append(leg)
                anchor = r
                continue
            if seat == "git5" and i == 1:  # READY2 expiry leg, not a repair leg
                assert leg == 1508, (seat, leg)
                anchor = r
                continue
            if seat == "git5" and i == 2:
                trips.append(leg)
                finals.append(int((_iso(landed) - _iso(r)).total_seconds()))
                shares[seat] = round(leg / int((_iso(landed) - _iso(anchor)).total_seconds()) * 100, 1)
                is_git5_second = True
                anchor = r
                continue
            trips.append(leg)
            finals.append(int((_iso(landed) - _iso(r)).total_seconds()))
            total = int((_iso(landed) - _iso(fix1)).total_seconds())
            shares[seat] = round(leg / total * 100, 1)
            anchor = r
        total = int((_iso(landed) - _iso(fix1)).total_seconds())
        totals.append(total)
        if seat != "git5":
            one_fix.append(total)
        assert not is_git5_second or total == 7283
    return trips, finals, totals, shares, one_fix


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: >=5 dated lines, required sections present."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_set_a_path_recomputed():
    """Set A legs/medians in the study, recomputed from frozen instants."""
    trips, finals, totals, shares, one_fix = _set_a_legs()
    assert trips == [581, 1241, 1303, 2064, 1892, 308]
    assert statistics.median(trips) == 1272
    assert finals == [553, 769, 695, 1819, 900]
    assert statistics.median(finals) == 769
    assert totals == [1134, 2010, 1998, 7283, 1208]
    assert statistics.median(one_fix) == 1603
    assert shares == {"git43": 51.2, "git14": 61.7, "git41": 65.2,
                      "git5": 51.0, "git23": 25.5}
    for needle in ("1272", "1603", "7283", "1508", "3400", "25.5-65.2%"):
        assert needle in STUDY_TEXT, needle


def test_set_b_path_recomputed():
    """Set B commit-proxy legs/medians in the study, recomputed."""
    r12, r23, r3l, tot, span, shares = [], [], [], [], [], []
    for _seat, a, b, c, e in SET_B:
        r12.append(int((_clock(b) - _clock(a)).total_seconds()))
        r23.append(int((_clock(c) - _clock(b)).total_seconds()))
        r3l.append(int((_clock(e) - _clock(c)).total_seconds()))
        tot.append(int((_clock(e) - _clock(a)).total_seconds()))
        sp = int((_clock(c) - _clock(a)).total_seconds())
        span.append(sp)
        shares.append(round(sp / tot[-1] * 100, 1))
    assert r12 == [1348, 1473, 1765, 1783] and statistics.median(r12) == 1619
    assert r23 == [965, 1622, 1244, 1173] and statistics.median(r23) == 1208.5
    assert r3l == [2167, 2062, 2183, 1987] and statistics.median(r3l) == 2114.5
    assert tot == [4480, 5157, 5192, 4943] and statistics.median(tot) == 5050
    assert span == [2313, 3095, 3009, 2956] and statistics.median(span) == 2982.5
    assert shares == [51.6, 60.0, 58.0, 59.8]
    for needle in ("1619", "1208.5", "2982.5", "2114.5", "5050", "51.6-60.0%"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_and_order():
    """Ranked recipe: winner first, totals strictly descending, rejected last."""
    assert "| 1 |" in STUDY_TEXT and "ground's location" in STUDY_TEXT
    assert "| 5 (REJECTED) |" in STUDY_TEXT
    totals = [int(m) for m in re.findall(r"\| (24|23|22|21|14) \|$", STUDY_TEXT, re.M)]
    assert totals == [24, 23, 22, 21, 14], totals
    assert "Winner: rule 1" in STUDY_TEXT


def test_files_of_root_cause_and_fix_answer():
    """The round-1 FIX ground, re-measured: prose -> ['One'], alloc -> ['git30']."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git30 fix-landed-recovery: recovery path\n"
    assert files_of(alloc) == ["git30"]
    plain = "## FILES\n- studies/git30-fix-landed-recovery-1214.md\n"
    assert files_of(plain) == ["studies/git30-fix-landed-recovery-1214.md"]
    assert "burst_lander round 1" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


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
