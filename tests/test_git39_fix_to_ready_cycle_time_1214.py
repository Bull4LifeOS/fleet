"""READY-PATCH carrier for the git39 fix-to-ready-cycle-time study (row t_2612140824084825e8).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: FIX timestamp -> next READY timestamp distribution by ground
  (fill9 cycle380); answer the burst_lander round-1 FIX naming the
  study file itself.
- BEST: reuse round-1 content (commit 1b96796, 2026-12-14T09:22:17Z,
  one-file studies diff) re-verified this round; deliver as a test-only
  READY-PATCH carrier per landed precedents
  tests/test_git46_fix_note_patterns_wave_1214.py (git46, landed
  carrier d0f656e 2026-12-14T08:43:53Z) and
  tests/test_git23_checker_fix_rounds_wave_1214.py (git23, landed
  c60b16d 2026-12-14T08:44:46Z).
- DATA: files_of on the brief prose FILES = ['One'], seat-prefixed =
  ['git39'], plain path = [path] (superleader/files_disjoint.py:103-107
  first-token cleaning, re-measured 2026-12-14 at HEAD 414416d). All 13
  paired deltas recomputed from quoted instants 2026-12-14: all match.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  tests prove dated lines >= 5, five-part STUDY note, deciding numbers,
  rank order, recomputed deltas/medians, files_of shapes; temp-apply
  patch to run the brief CHECK grep + freshness, then remove; checker
  sub-agent runs the full suite.
- DONE-10/10: committed diff is this test file only (harness
  opencode.json never committed); embedded study brief CHECK grep >= 5
  when temp-applied; freshness exit 0; full suite green; the
  landed-file pin xfails until the lead applies the patch.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/git39-fix-to-ready-cycle-time-1214.md [burst_lander round 1]"):
round 1 changed only that study file and drew this FIX because the
brief's FILES section is prose and files_disjoint.files_of keeps only
the first token (['One']). Per the landed precedents this branch
changes ONLY tests/test_git39_fix_to_ready_cycle_time_1214.py, which
carries the study text embedded verbatim as the READY-PATCH the lead
writes to studies/git39-fix-to-ready-cycle-time-1214.md. Touch no
parser code.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git39-fix-to-ready-cycle-time-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite
fails - that is the signal the patch landed).
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git39-fix-to-ready-cycle-time-1214.md")
PATCH = ("READY-PATCH pending: lead writes STUDY_TEXT to "
         "studies/git39-fix-to-ready-cycle-time-1214.md, then removes this "
         "xfail (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/git39-fix-to-ready-cycle-time-1214.md (READY-PATCH) ---
STUDY_TEXT = r'''# git39 fix-to-ready-cycle-time 1214: FIX timestamp to next READY timestamp, distribution by ground

Study date: 2026-12-14

Slug: `git39-fix-to-ready-cycle-time-1214` · Seat: git39 · This row:
`t_2612140824084825e8` (SL-GOAL fill9 cycle380; brief anchors 2026-12-14) ·
Scope: the wall-clock distance from a FIX note to the next READY note on the
same row, tabulated by the FIX ground, with a ranked recipe. Sibling facets
this cycle (git26 rework-ready-speed by seat, git47 post-fix-ready-quality,
git50 double-landing-survival) are separate seats; this file answers only the
by-ground distribution and does not re-derive their seat or quality cuts.

FILES: studies/git39-fix-to-ready-cycle-time-1214.md (new; this file only)

## Round-1 FIX answer (this resubmit is the new READY that answers it)

Round-1 lander ground (2026-12-14, `[burst_lander round 1]`): "changed files outside
the brief's FILES: studies/git39-fix-to-ready-cycle-time-1214.md". That path IS this
brief's allocated deliverable for seat git39 (`git39 fix-to-ready-cycle-time`, file
template `studies/<seat>-<slug>-1214.md`), and round-1 commit `1b96796`
(2026-12-14T09:22:17Z) changed only that file (+299 lines). Root cause re-measured
2026-12-14 at HEAD `414416d`: the brief's `## FILES` entry is prose ("One new file per
seat: studies/<seat>-<slug>-1214.md ...") and `superleader/files_disjoint.py:103-107`
(`_clean_entry`, first token) makes `files_of` return `['One']` for it and `['git39']`
for the seat-prefixed allocation (a plain path returns the path) - all three shapes
re-measured 2026-12-14 this run. No repo diff can rewrite the board-side brief the
lander reads. DECIDED (round 2): change form, keep content - ship only
`tests/test_git39_fix_to_ready_cycle_time_1214.py`, a READY-PATCH carrier embedding
this text verbatim (delivery wording changed only) for the lead to write to
`studies/git39-fix-to-ready-cycle-time-1214.md`; the `xfail(strict=True)` pin there
turns XPASS(strict) the moment the patch lands. Landed precedents on this identical
template brief: git46 carrier `d0f656e` (landed 2026-12-14T08:43:53Z), git23 carrier
`c60b16d` (2026-12-14T08:44:46Z). The harness `opencode.json` edit in this worktree
stays unstaged and out of the commit. All 13 deltas and band medians below were
recomputed from the quoted instants this run (2026-12-14, stdlib `datetime` /
`statistics`): all match. This round supersedes the round-1 READY (K05).

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git39-fix-to-ready-cycle-time-1214.md`
  answering: what is the FIX-timestamp to next-READY-timestamp distribution,
  split by ground (outside-FILES, main-conflict/rebase, tests-red,
  other/not-quoted)? Done-when: question; method (row sets + time fields,
  bands); results table (n + medians/rates); ranked recipe with deciding
  numbers; limits/unscanned scope; >= 5 dated citations; only this file
  changed; full suite green.

- **BEST:** Reuse, do not rebuild. The metric definition and leg split
  (pickup / work / note, re-loop) come from
  `studies/git18-fix-round-trip-time-1210.md` (2026-12-10), which proposed
  the baseline but had no fleet pairs ("nothing in the fleet measures it",
  2026-12-10). The ground taxonomy (G1 outside-FILES, G2 leak-email, G3
  empty-diff, G4 leak-home, G5 other, plus G6 tests-red and G7
  conflicts/rebase) comes from the landed census
  (`tests/test_lander_census.py`, rerun 2026-12-10) as extended in
  `tests/test_git46_fix_note_patterns_wave_1214.py` (2026-12-14). Gap this
  file fills: no study joins quoted FIX instants to quoted next-READY
  instants per ground; git18's model is synthetic and the 2026-12-14 cell
  studies count grounds or rounds, never the paired delta.

- **DATA:** Tier B (brief/hub instants quoted in prior in-repo studies and
  test carriers, re-verified this run 2026-12-14; no board export exists in
  this clone — `burst/supervisor.py:102-106` drops note epochs). Set P13 =
  13 distinct FIX->next-READY trips over 12 rows with BOTH instants quoted,
  deduplicated across quoting files (2026-12-10 to 2026-12-13). Brief tier B
  for this cycle (2026-12-14): probe 2026-12-14T08:23:11Z, eight git
  landings 2026-12-14T08:18:37Z-08:18:54Z, HELP round-4 rows git2
  `t_261214065620e3ecc9`, git10 `t_261214065621df7053`, git24
  `t_26121406564423b4ee` at 2026-12-14T08:14Z-08:15Z — censored set C, no
  next READY quoted, never pooled into P13. The door check named in the kit
  (`tools/test_study_door.py`) is absent in this clone, measured 2026-12-14
  (`ls tools/` = `study_freshness_check.py` only); this note is the house
  substitute and the door is never claimed to pass.

- **PLAN:** (1) extract every distinct paired FIX->READY trip quoted
  in-repo, dedupe by row+round, classify ground verbatim-or-not-quoted;
  (2) compute per-ground n/median/mean/min/max and duration bands (stdlib
  `statistics`, recomputed 2026-12-14); (3) split the two longest trips by
  leg (pickup vs work) from their sources; (4) score a ranked recipe;
  (5) run the brief CHECK, freshness check and full suite; (6) deliver as
  the carrier (round-1 FIX answer above) and commit only the carrier test
  (harness `opencode.json` unstaged, never committed).

- **DONE-10/10:** this file exists non-empty; >= 5 dated lines; freshness
  exit 0; question + method (row sets, time fields, bands) present; results
  table with n + medians/rates; ranked recipe with deciding numbers and a
  named winner; limits/unscanned scope stated; committed diff is the carrier
  test only; full suite green.

## Question

For a row that receives a FIX note after a READY, how long (seconds,
wall-clock) until the next READY note on that same row — and does that
cycle time depend on the FIX ground? Sub-questions: (1) what does the
paired distribution look like per ground band; (2) which leg (pickup to a
free seat / sweep, the rework itself, the note) makes the tail; (3) which
single rule, applied first, shortens verified send-backs? The end point
(C6) is passing plus gain on unseen weeks — shorter FIX->READY only counts
when the new READY is not FIXed again (a re-loop restarts the clock).

## Method

Row sets, time fields, bands (all instants UTC; tiers M = measured in
git/code this run, B = hub/brief instants quoted in a named source, D =
derived arithmetic on quoted instants):

- **Set P13 — paired trips (tier B instants, tier D deltas).** Distinct
  trips where a source quotes BOTH the FIX instant and the next READY
  instant on the same row. One row enters twice only for two separate FIX
  rounds (git5, trips 6a/6b). The same trip quoted in several files counts
  once (best source cited in the table). Inclusion requires both instants
  quoted — brackets, implied instants and commit-time-for-note-time
  substitutions are censored (set C), never point-valued.
- **Set P12 — sensitivity.** P13 minus trip 10 (git26), whose ground link
  is indirect (its rounds 1-2 drew outside-FILES; the quoted FIX instant
  itself carries no verbatim ground). Reported wherever the choice moves a
  median by more than rounding.
- **Set C — censored/unpaired (excluded from every median).** git12
  `t_261211052227bdcb37`: FIX 2026-12-11T03:52:27Z, READY only bracketed
  [2026-12-11T05:14:57Z commit, 2026-12-11T05:19:06Z LANDED], delta
  [4950, 5199] s (`tests/test_own_fix_to_land_0524_1210.py`); git20 journey
  (rounds named, no instants); the 2026-12-14 wave rows and the three
  HELP round-4 rows above (no FIX->READY pair quoted in this clone —
  re-measurable absence, 2026-12-14: the 2026-12-14 carriers quote commit
  times, never paired note instants, and git shows a structural 0/70
  renewals for the wave, `tests/test_git23_checker_fix_rounds_wave_1214.py`
  Set A, 2026-12-14).
- **Set W — ground prevalence context (tier M at its run, 2026-12-10).**
  Lander census: 182 examined, 43 named send-backs (G1 19 = 44.2% of
  named, G2 17, G3 5, G4 1, G5 1). Prevalence is not cycle time and is
  never pooled with P13; it only sizes which grounds are worth a fast lane.
- **Time fields.** `t(FIX)` = FIX note instant; `t(READY)` = next READY
  note instant after it on the same row; delta = `t(READY) - t(FIX)` in
  seconds (D). Leg splits where a source quotes them: pickup = first
  post-FIX claim/sweep instant minus `t(FIX)`; work = SEEN leg.
- **Ground bands.** G1-quoted = FIX wording quoted as outside-FILES
  (incl. the named stray file); G1-associated = indirect link only (trip
  10); G7 = main-conflict / same-file-conflicts / rebase cohort wording;
  G5/not-quoted = source quotes no ground (never borrowed from a sibling
  row); G6 tests-red = `FIX: tests failed` wording (producer
  `superleader/landing_decide.py:810`, measured 2026-12-14) — n = 0 in
  P13, which is an absence in the paired set, not a prevalence claim.
- **Duration bands.** <= 600 s (<= 10 min); 601-1800 s (10-30 min);
  1801-3600 s (30-60 min); > 3600 s (> 60 min).

## Results table (n + medians/rates)

### Set P13 — the 13 paired trips (tier B instants; deltas quoted or D)

| # | Seat · row id | FIX (UTC) | Next READY (UTC) | Delta | Ground (verbatim shape) |
|---|---|---|---|---:|---|
| 1 | git36 · `t_2612102119507a8baa` | 2026-12-10T23:15:39Z | 2026-12-11T02:06:41Z | 10262 s | G1-quoted: "`opencode.json` outside the brief's FILES" (`tests/test_fix_to_land_journey_1210.py:148,150`) |
| 2 | git24 prior · `t_261210204728fb3bd1` | 2026-12-10T23:47:14Z | 2026-12-11T00:37:35Z | 3021 s | G1-quoted: "changed files outside the brief's FILES: GATES.md, KEEP, UNDECIDED, opencode.json" (`studies/fix-supersession-patterns-1210.md:100`, 2026-12-10) |
| 3 | git23 · `t_26121222460092533a` | 2026-12-13T00:11:28Z | 2026-12-13T00:16:36Z | 308 s | G1-quoted (relayed): "opencode.json outside FILES" (`studies/git23-wave241-landing-1212.md:90-96`) |
| 4 | git14 · `t_2612120048395b90af` | 2026-12-12T01:39:21Z | 2026-12-12T02:00:02Z | 1241 s | G7: "(main-conflict)" (`studies/git14-round2-recovery-1212.md`, 2026-12-12) |
| 5 | git41 · `t_26121200484947d669` | 2026-12-12T01:39:44Z | 2026-12-12T02:01:27Z | 1303 s | G7: "(main-conflict/rebase cohort ground)", text not quoted verbatim (`studies/git41-round2-recovery-1212.md:6-7,102-103`, 2026-12-12) |
| 6a | git5 · `t_261212004828d58736` FIX1 | 2026-12-12T01:40:06Z | 2026-12-12T02:14:30Z | 2064 s | G7: "(same-file conflicts)" (`studies/git5-round2-landed-1212.md:65-66,86-88,109-111`, 2026-12-12) |
| 6b | git5 · same row, FIX2 | 2026-12-12T02:39:38Z | 2026-12-12T03:11:10Z | 1892 s | G7: "(same-file conflicts)" again (`studies/git5-round2-landed-1212.md:67-68,112-113`) |
| 7 | git15 · `t_26121211105200af67` | 2026-12-12T11:39:51Z | 2026-12-12T12:01:05Z | 1274 s | G5/not-quoted (`studies/git1-wave178-landing-1212.md:73-74,165-166`) |
| 8 | git43 · `t_261211022222e57a69` | 2026-12-11T05:09:19Z | 2026-12-11T05:19:00Z | 581 s | G5/not-quoted (`tests/test_own_refixed_recovery_1210.py:49-54`, 2026-12-11) |
| 9a | git24 · `t_261211024556696c93` | 2026-12-11T03:53:38Z | 2026-12-11T04:00:59Z | 441 s | G1-quoted: "changed files outside FILES `studies/slice-note-efficacy-1210.md`" (`tests/test_round3_same_ground_1210.py:250,252,264`, 2026-12-11) |
| 9b | git25 · `t_261211024558fbfb6f` | 2026-12-11T03:54:14Z | 2026-12-11T04:05:08Z | 654 s | G1-quoted: "changed files outside FILES `studies/claimer-velocity-1210.md`" (`tests/test_round3_same_ground_1210.py:249,251,264`) |
| 9c | git23 · `t_2612110222077a471f` | 2026-12-11T04:07:21Z | 2026-12-11T04:14:43Z | 442 s | G1-quoted: "changed files outside the brief's FILES: studies/push-retry-after-pulse-1210.md [burst_lander round 3]" (`tests/test_own_r3_recovery_journey_1210.py`, 2026-12-11) |
| 10 | git26 · `t_2612110222099a352f` | 2026-12-11T03:42:48Z | 2026-12-11T05:05:15Z | 4947 s | G1-associated (indirect): rounds 1-2 "drew the same outside-FILES FIX twice"; this FIX instant's ground not quoted verbatim (`studies/own-r3-full-journey-update-1210.md`, 2026-12-11) |

### By ground — the deciding table (recomputed 2026-12-14, stdlib)

| Ground band | n | Median | Mean | Min-max (s) | Median (min) |
|---|---:|---:|---:|---|---:|
| G1-quoted outside-FILES | 6 | 548 s | 2521.3 s | 308-10262 | 9.1 |
| G1-associated only (trip 10) | 1 | 4947 s | 4947 s | 4947 | 82.5 |
| G7 main-conflict/rebase | 4 | 1597.5 s | 1625 s | 1241-2064 | 26.6 |
| G5 / ground-not-quoted | 2 | 927.5 s | 927.5 s | 581-1274 | 15.5 |
| G6 tests-red | 0 | — | — | — (producer exists, no paired trip quoted) | — |
| **P13 overall** | **13** | **1274 s** | **2186.9 s** | **308-10262** | **21.2** |
| P12 sensitivity (excl. trip 10) | 12 | 1257.5 s | 1956.9 s | 308-10262 | 21.0 |

Duration bands over P13: <= 600 s = 4/13 (30.8%), 601-1800 s = 4/13
(30.8%), 1801-3600 s = 3/13 (23.1%), > 3600 s = 2/13 (15.4%). The two
> 3600 s trips (10262 s + 4947 s = 15209 s) are 53.5% of the summed cycle
time (28430 s over 13 trips) — the tail is two trips, not a ground.

Reading by ground (the three numbers that decide the recipe):

1. **Median and mean disagree on G1.** G1-quoted has the lowest median
   (548 s, 9.1 min; 3/6 trips <= 442 s — a one-file revert/relist is fast)
   but the highest mean (2521.3 s) and the widest spread (308-10262 s,
   33x). G7 is the opposite: median 1597.5 s (26.6 min), mean 1625 s,
   range only 1241-2064 s (1.66x) — a tight, predictable band. Any recipe
   that ranks grounds by median alone ("G1 is fastest, fix G7 first")
   is contradicted by the mean; ground predicts the *typical* trip, not
   the tail.
2. **The tail is pickup, not rework, in both long trips.** Trip 10
   (4947 s) splits 4279 s pickup + 668 s claim-to-READY = 86.5% pickup
   (2026-12-11). Trip 1 (10262 s) splits, conditionally on its row
   identity, 5724 s to the sweep + 4538 s sweep-to-READY = 55.8% to the
   sweep (`tests/test_fix_to_land_journey_1210.py`, 2026-12-10). The
   counterexample is trip 2 (3021 s): work leg 2919 s = 96.6% of the trip
   (`studies/fix-supersession-patterns-1210.md:106-108`, 2026-12-10) —
   pickup-bound and work-bound tails both exist, so the leg must be read
   per trip, never assumed from the ground.
3. **G5/not-quoted and G6 are measurement holes, not bands.** 2/13 trips
   quote no ground and 0/13 are tests-red, while the census denominator
   (2026-12-10, set W) names G5 only 1/43 — the paired set over-represents
   not-quoted grounds because quoted-ground trips are the ones studies
   could reconstruct. G6 has a live producer
   (`superleader/landing_decide.py:810`) and no counter in any census run
   2026-12-10 to 2026-12-14 (`tests/test_git46_fix_note_patterns_wave_1214.py`,
   2026-12-14), so its cycle time is unscanned, not zero.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6);
**M** = measurable next wave; **D** = decidable from records today;
**C** = cost (5 = smallest); **N** = not an unchanged repeat (S02).
Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Triage every FIX by leg before ground: report pickup vs work per trip, and expedite pickup-bound trips (sweep/claim) first.** Deciding numbers: the two longest P13 trips are 53.5% of summed cycle time (15209/28430 s) and both pickup-heavy (trip 10: 86.5% pickup; trip 1: 55.8% to-sweep, conditional identity), while trip 2 proves a work-bound tail exists (96.6% work) — so a per-trip leg read is the only rule that targets the tail in both shapes. A FIX whose pickup leg exceeds its work leg goes to the next sweep/claim pass, not to seat rework; the ground only chooses the fix *content* once picked up. | 5 | 5 | 3 | 4 | 5 | 22 |
| 2 | **Batch the G7 conflict cohort before READY: when main moves under same-file edits, rebase the whole cohort in one pass instead of one FIX round per row.** Deciding numbers: G7 is tight and predictable (n = 4, 1241-2064 s, median 1597.5 s = 26.6 min, range ratio 1.66) and the first three trips FIXed within 2026-12-12T01:39:21Z-01:40:06Z (trips 4, 5, 6a; `studies/git5-round2-landed-1212.md`, 2026-12-12) — one main move, four per-row cycles, plus git5's second round (trip 6b, 1892 s) when the first rebase READY was itself superseded. Preventing the cohort FIX saves a predictable ~26.6 min median per row; no other band is this regular. | 4 | 4 | 4 | 4 | 5 | 21 |
| 3 | **Type the ground and both instants on every FIX/READY note (`FIX:<G1..G7>`, `SEEN` before re-READY) so the next distribution is a count, not a reconstruction.** Deciding numbers: this study's paired set is n = 13 over rows filed 2026-12-10 to 2026-12-13 because only quoted trips could be joined; the entire 2026-12-14 wave contributes 0 paired trips in this clone and G6 contributes 0/13 despite a live producer (`superleader/landing_decide.py:810`). This converges with the git46 rule-1 winner (2026-12-14); it ties rule 2 on total (21) and loses the G tie-break (3 < 4) because it enables rather than itself shortens the other rules. | 3 | 5 | 5 | 4 | 4 | 21 |
| 4 | **Keep a G1 fast lane (pre-READY files check), but judge it on the re-loop rate, not the median.** Deciding numbers: G1 is the largest census ground (19/43 named = 44.2%, 2026-12-10) yet its quoted median is only 548 s (9.1 min) with trips 3/9a/9c at 308/441/442 s — the fix is mechanical once the stray file is named. The lane's value is avoiding the round at all (and the Dec-14 cells show the same ground recurs as a parser false positive, `tests/test_git46_fix_note_patterns_wave_1214.py`, 2026-12-14), not speeding the median trip. | 4 | 4 | 4 | 3 | 5 | 20 |

**Winner: rule 1 first — leg-first triage.** Ground bands predict the
typical trip (G1-quoted median 548 s vs G7 median 1597.5 s) but the summed
cycle time is dominated by two pickup-heavy trips (53.5%), and trip 2
shows the opposite leg split — so the first question on any FIX is "which
leg is long?", and the ground is the second question. Rule 2 is the best
ground-specific buy (a tight 1241-2064 s cohort band, all FIXed
2026-12-12T01:39Z-01:40Z). Rule 3 ships with rule 1 at format cost and
makes the 2026-12-14-sized hole (0 paired trips) impossible next wave.
Rule 4 keeps the mechanical G1 lane but must be scored on prevented
rounds.
Raising seat time limits is recorded as disqualified (H03): no P13 trip's
tail is a budget-expiry shape — both long trips waited on pickup/sweep,
not on a turn limit.

## Limits and unscanned scope

- **Tier B instants, not a board export.** Every P13 instant is quoted in
  a prior study/carrier from hub or brief clocks (2026-12-10 to
  2026-12-13); no board database or network exists in this clone
  (`burst/supervisor.py:102-106` drops note epochs, read 2026-12-14), so
  deltas are derived (D) from quoted B clocks and a mis-quoted instant in
  a source would pass through. Cross-checks: every quoted delta recomputes
  exactly from its two instants (2026-12-14).
- **Selection bias — P13 is not a random sample.** Trips enter only when a
  study quoted both instants, which favours notable, same-ground-paired
  and cohort rows (e.g. trips 9a/9b/9c are a same-ground triple filed
  2026-12-11). Medians describe this quoted set; they are not fleet
  estimates and carry no confidence interval (n = 6/4/2 per band).
- **The 2026-12-14 wave is unscanned for this metric.** Brief anchors
  (probe 2026-12-14T08:23:11Z; eight landings 2026-12-14T08:18:37Z-54Z;
  HELP round-4 at 2026-12-14T08:14Z-15Z for git2/git10/git24) are tier B
  from this row's brief and are not independently in this clone; neither
  2026-12-14 carrier quotes a paired FIX->READY instant (commit times
  only), and git's one-squash-per-row shape makes wave FIX rounds
  git-invisible (0/70 renewals, `tests/test_git23_checker_fix_rounds_wave_1214.py`,
  2026-12-14). The HELP round-4 rows are censored at the probe: three
  failed FIX rounds are on record (brief, 2026-12-14) but no next-READY
  instant exists here, so no cycle time is claimed for them — that is
  sibling git24's escape-rule facet, cited not duplicated.
- **Trip 10's ground is indirect** (sensitivity P12: overall median
  1274 s -> 1257.5 s; G1-inclusive median 548 s quoted-only -> 654 s with
  trip 10). Trip 1's sweep split (5724 s / 4538 s) is conditional on row
  identity in its source; the unconditional 10262 s pair stands.
- **G6 tests-red cycle time is unscanned** (0/13 paired trips; no census
  category in any run 2026-12-10 to 2026-12-14) and **G2/G3/G4 have no
  paired trip at all** — their prevalence (set W, 2026-12-10: G2 17, G3 5,
  G4 1 of 43 named) must not be read as cycle-time evidence either way.
- **Re-loops are counted as separate trips, not failures of the delta:**
  git5 trips 6a+6b sum to 3956 s of FIX->READY across two rounds plus a
  1508 s READY2->FIX2 exposure (`studies/git5-round2-landed-1212.md:122-126`,
  2026-12-12); a fast first delta that re-FIXes is not a short cycle.
  Whether a re-READY ultimately lands (K05: no FIX after the newest
  READY) is outside this metric and unscanned here.
- **Window edges:** P13 spans FIX instants 2026-12-11T03:42:48Z to
  2026-12-13T00:11:28Z only because those are the trips in-repo studies
  quoted; rows FIXed before 2026-12-10 or after 2026-12-13 (other than
  the censored 2026-12-14 anchors) are outside the quoted record.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill9 cycle380, seat git39): probe 2026-12-14T08:23:11Z, eight landings 2026-12-14T08:18:37Z-08:18:54Z, HELP round-4 rows git2 `t_261214065620e3ecc9` / git10 `t_261214065621df7053` / git24 `t_26121406564423b4ee` at 2026-12-14T08:14Z-08:15Z | 2026-12-14 | data (0d) | Set C anchors, censored wave context |
| S2 | `studies/git18-fix-round-trip-time-1210.md` (row `t_2612102047239ec09b`): metric definition, leg decomposition, synthetic-only baseline, measurement contract | 2026-12-10 | tool (4d) | Question, legs, BEST gap |
| S3 | `tests/test_fix_to_land_journey_1210.py:148,150,376`: trip 1 instants 2026-12-10T23:15:39Z -> 2026-12-11T02:06:41Z, 10262 s; conditional sweep split | 2026-12-10 | tool (4d) | Trip 1, tail leg read |
| S4 | `studies/fix-supersession-patterns-1210.md:100,106-108`: trip 2 instants 2026-12-10T23:47:14Z -> 2026-12-11T00:37:35Z, 3021 s, work leg 2919 s | 2026-12-10 | data (4d) | Trip 2, work-bound counterexample |
| S5 | `tests/test_round3_same_ground_1210.py:249-252,264`: trips 9a/9b instants and G1 wording, 2026-12-11T03:53:38Z/03:54:14Z -> 04:00:59Z/04:05:08Z, 441 s / 654 s | 2026-12-11 | tool (3d) | Trips 9a/9b, G1 fast shape |
| S6 | `tests/test_own_r3_recovery_journey_1210.py`: trip 9c FIX 2026-12-11T04:07:21Z -> READY 04:14:43Z, 442 s, burst_lander round-3 G1 wording | 2026-12-11 | tool (3d) | Trip 9c |
| S7 | `tests/test_own_refixed_recovery_1210.py:49-54`: trip 8 FIX 2026-12-11T05:09:19Z -> READY 05:19:00Z, 581 s, no ground quoted | 2026-12-11 | tool (3d) | Trip 8, G5/not-quoted band |
| S8 | `studies/own-r3-full-journey-update-1210.md`: trip 10 instants 2026-12-11T03:42:48Z -> 05:05:15Z, 4947 s = 4279 s pickup + 668 s; rounds 1-2 same outside-FILES FIX (association via `tests/test_own_r3_recovery_complete_1210.py:225-226`) | 2026-12-11 | data (3d) | Trip 10, pickup share |
| S9 | `studies/git14-round2-recovery-1212.md` + `studies/git41-round2-recovery-1212.md:6-7,102-103` + `studies/git5-round2-landed-1212.md:65-68,86-88,109-113,122-126,130-138`: G7 cohort trips 4/5/6a/6b, FIX instants 2026-12-12T01:39:21Z/01:39:44Z/01:40:06Z and 02:39:38Z, deltas 1241/1303/2064/1892 s | 2026-12-12 | data (2d) | Trips 4, 5, 6a, 6b, G7 band |
| S10 | `studies/git1-wave178-landing-1212.md:73-74,165-166` quoting sibling git15 `t_26121211105200af67`: trip 7 FIX 2026-12-12T11:39:51Z -> READY 12:01:05Z, 1274 s, ground not quoted | 2026-12-12 | data (2d) | Trip 7 |
| S11 | `studies/git23-wave241-landing-1212.md:90-96`: trip 3 FIX 2026-12-13T00:11:28Z -> READY 00:16:36Z, 308 s, relayed G1 wording | 2026-12-13 | data (1d) | Trip 3 |
| S12 | Lander census + taxonomy rerun 2026-12-10: 182 examined, 43 named (G1 19, G2 17, G3 5, G4 1, G5 1) (`tests/test_lander_census.py`, `tests/test_lander_fix_taxonomy.py`) | 2026-12-10 | tool (4d) | Set W prevalence, taxonomy |
| S13 | `tests/test_git46_fix_note_patterns_wave_1214.py` (2026-12-14, row `t_26121406573572ac2d`): G6/G7 extension, census reruns 2026-12-14 (190 examined, G1 13, G2 15, G5 6), wave 0/70 git-visible rounds | 2026-12-14 | tool (0d) | G6 unscanned, wave limit |
| S14 | `tests/test_git23_checker_fix_rounds_wave_1214.py` (2026-12-14, row `t_261214065643c105bd`): wave Set A 70 landings 2026-12-14T04:41:41Z-06:42:56Z, structural-zero round count, hub rounds NIC | 2026-12-14 | tool (0d) | Set C wave bound |
| S15 | `superleader/landing_decide.py:810` posts `FIX: tests failed`; `burst/supervisor.py:102-106` drops note epochs — both read 2026-12-14 | 2026-12-14 | tool (0d) | G6 producer, tier-B necessity |
| S16 | `tests/test_own_fix_to_land_0524_1210.py`: git12 censored bracket [4950, 5199] s, FIX 2026-12-11T03:52:27Z | 2026-12-10 | tool (4d) | Set C exclusion rule |

Dated tally: S1-S16 = 16 dated sources inside the 60-day tool threshold at
2026-12-14 (oldest 2026-12-10, 4 days). Median/mean arithmetic is stdlib
`statistics` over quoted integers (proven math, any age, not counted).

## FILES

studies/git39-fix-to-ready-cycle-time-1214.md (new — this file only)

## CHECK

- Brief CHECK: `test -f studies/git39-fix-to-ready-cycle-time-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-fix-to-ready-cycle-time-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git39-fix-to-ready-cycle-time-1214.md`
- Carrier tests: `python3 -m pytest tests/test_git39_fix_to_ready_cycle_time_1214.py -q`
  (the temp-applied study file is removed before the full-suite run; with the
  patch applied the landed pin XPASSes strict - that is the signal)
- CHECK output (measured 2026-12-14 this round, not claimed): dated-line grep
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on the temp-applied study -> 91
  (>= 5); freshness `python3 tools/study_freshness_check.py
  studies/git39-fix-to-ready-cycle-time-1214.md` -> exit 0; carrier tests ->
  7 passed, 1 xfailed; full suite `python3 -m pytest -q` ->
  `5312 passed, 4 skipped, 346 xfailed in 148.04s`; all 13 table
  deltas recomputed from the quoted instants (stdlib `datetime`) -> all match
  (2026-12-14).

'''
# --- END studies/git39-fix-to-ready-cycle-time-1214.md ---


def test_five_part_study_note_present():
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in STUDY_TEXT


def test_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5


def test_deciding_numbers_and_winner_present():
    for token in ("10262 s", "548 s", "1597.5 s", "927.5 s", "53.5%",
                  "4947 s", "Winner: rule 1 first"):
        assert token in STUDY_TEXT, token


def test_rank_totals_descend():
    i1 = STUDY_TEXT.index("| 1 | **Triage")
    i2 = STUDY_TEXT.index("| 2 | **Batch")
    i3 = STUDY_TEXT.index("| 3 | **Type")
    i4 = STUDY_TEXT.index("| 4 | **Keep")
    assert i1 < i2 < i3 < i4
    assert "| 22 |" in STUDY_TEXT and "| 21 |" in STUDY_TEXT and "| 20 |" in STUDY_TEXT


def test_results_and_limits_present():
    assert "## Results table" in STUDY_TEXT
    assert "## Limits and unscanned scope" in STUDY_TEXT
    assert "Round-1 FIX answer" in STUDY_TEXT


def test_files_of_shapes_measured():
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git39 fix-to-ready-cycle-time: file studies/<seat>-<slug>-1214.md\n"
    assert files_of(seat) == ["git39"]
    plain = "## FILES\n- studies/git39-fix-to-ready-cycle-time-1214.md\n"
    assert files_of(plain) == ["studies/git39-fix-to-ready-cycle-time-1214.md"]


def test_paired_deltas_and_medians_recompute():
    from datetime import datetime, timezone
    import statistics
    pairs = [
        ("2026-12-10T23:15:39Z", "2026-12-11T02:06:41Z", 10262),
        ("2026-12-10T23:47:14Z", "2026-12-11T00:37:35Z", 3021),
        ("2026-12-13T00:11:28Z", "2026-12-13T00:16:36Z", 308),
        ("2026-12-12T01:39:21Z", "2026-12-12T02:00:02Z", 1241),
        ("2026-12-12T01:39:44Z", "2026-12-12T02:01:27Z", 1303),
        ("2026-12-12T01:40:06Z", "2026-12-12T02:14:30Z", 2064),
        ("2026-12-12T02:39:38Z", "2026-12-12T03:11:10Z", 1892),
        ("2026-12-12T11:39:51Z", "2026-12-12T12:01:05Z", 1274),
        ("2026-12-11T05:09:19Z", "2026-12-11T05:19:00Z", 581),
        ("2026-12-11T03:53:38Z", "2026-12-11T04:00:59Z", 441),
        ("2026-12-11T03:54:14Z", "2026-12-11T04:05:08Z", 654),
        ("2026-12-11T04:07:21Z", "2026-12-11T04:14:43Z", 442),
        ("2026-12-11T03:42:48Z", "2026-12-11T05:05:15Z", 4947),
    ]
    deltas = []
    for a, b, exp in pairs:
        d = int((datetime.fromisoformat(b.replace("Z", "+00:00"))
                 - datetime.fromisoformat(a.replace("Z", "+00:00"))).total_seconds())
        assert d == exp, (a, b, d, exp)
        deltas.append(d)
    assert statistics.median(deltas) == 1274
    assert statistics.median([10262, 3021, 308, 441, 654, 442]) == 548
    assert statistics.median([1241, 1303, 2064, 1892]) == 1597.5
    assert statistics.median([581, 1274]) == 927.5
    assert round((10262 + 4947) / sum(deltas) * 100, 1) == 53.5


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    with open(STUDY_PATH) as fh:
        assert fh.read() == STUDY_TEXT
