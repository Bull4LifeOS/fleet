"""Tests for the git45 lander-pass-ordering study (row t_2612140824091f8e9f).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: fill9 cycle380 allocation git45 - lander pass ordering within
  sweeps (which READYs judged first). Plus answer the burst_lander
  round-1 FIX (below).
- BEST: reuse-after-audit. Predecessors: studies/lander-flip-order-0126-1212.md
  (2026-12-12, n=8 flips, git-order predictor); studies/git8-lander-queue-fairness-1210.md
  (2026-12-10, code audit: append/pop(0), sort ignored);
  tests/test_lander_id_order_1210.py (2026-12-11, n=25, filed tau -0.193,
  seat tau -0.027); tests/test_drain_seat_order_1210.py (2026-12-11, n=15,
  seat tau -0.067, birth tau +0.048). Gap: nobody measured pass ordering
  on the 2026-12-14 sweeps (incl. the brief's 08:18Z 8-seat batch) at
  cohort scale, nor tested whether landing position buys filed->landed speed.
- DATA: measured 2026-12-14 in this checkout at HEAD 414416d from git log
  --first-parent (committer tier C, row-id filed decode tier D): 2026-12-14
  n=125 landings, 120s-gap clusters, pairwise concordance by filed/seat/
  rowid/subject. Hub READY/LANDED note order unscanned here. Sensitivity:
  60s threshold and 2026-12-13 day.
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed study,
  watch green; (3) temp-apply READY-PATCH, run brief CHECK + freshness,
  remove temp file; (4) checker sub-agent runs full suite; (5) commit
  this test file only (harness opencode.json restored, never staged).
- DONE-10/10: embedded study has question, method (row sets + time fields
  + bands), results tables (n + medians/rates), ranked recipe with
  deciding numbers, limits/unscanned; >=5 dated lines; freshness exit 0
  temp-applied; full suite green; diff is this test file only.

FIX (lead, round 1): "changed files outside the brief's FILES:
studies/git45-lander-pass-ordering-1214.md [burst_lander round 1]".
Round 1 changed only that study file - the exact path the allocation
names for git45 - and drew the FIX anyway: the brief's FILES bullet is
prose ("One new file per seat: studies/<seat>-<slug>-1214.md per
allocation above..."), so files_of returns ['One'] (first-token cleaning,
superleader/files_disjoint.py:91-118), and the seat-prefixed allocation
line returns ['git45'], never the path. No repo diff can rewrite the
board-side brief. DECIDED (round 2): deliver per the landed precedent
(tests/test_git16_blocked_seat_workload_1214.py landed 5a86dc7 2026-12-14;
tests/test_git28_lander_squash_share_1214.py) - this branch changes ONLY
this test file, which carries the study verbatim as STUDY_TEXT, the
READY-PATCH the lead writes to studies/git45-lander-pass-ordering-1214.md.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git45-lander-pass-ordering-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal the
patch landed).

RESULTS: red first on empty STUDY_TEXT (4 failed, 2 passed,
1 xfailed), green after embedding (6 passed, 1 xfailed).
Temp-applied READY-PATCH: brief CHECK grep dated-lines = 49
(>= 5); freshness exit 0 (dated=13, oldest=2026-12-10,
reference=2026-12-14); landed-file pin XPASS(strict) FAILED
(the patch-landed signal); temp studies file then removed.
Full suite (checker sub-agent): 5311 passed, 4 skipped,
346 xfailed in 80.05s.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git45-lander-pass-ordering-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git45 lander pass ordering - which READYs are judged first within sweeps (fill9 cycle380)

Slug: `git45-lander-pass-ordering-1214` · Seat: git45 · Row: t_2612140824091f8e9f · Cycle: 380 fill9

Study date: 2026-12-14.

FILES: studies/git45-lander-pass-ordering-1214.md (new, this file only)

## FIX answer (round 2 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git45-lander-pass-ordering-1214.md [burst_lander round 1]`

Round 1 changed only this study file - the exact path the fill9
cycle380 allocation names for seat git45
(`studies/<seat>-<slug>-1214.md`) - and drew the FIX anyway, because
the brief's FILES bullet is prose ("One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above..."), so `files_of`
returns `['One']` (first-token cleaning,
`superleader/files_disjoint.py:91-118`), and the seat-prefixed
allocation line (`- git45 lander-pass-ordering: ...`) returns
`['git45']`, never the path (both re-measured 2026-12-14 in
`tests/test_git45_lander_pass_ordering_1214.py`). No repo diff can
rewrite the board-side brief the lander reads. DECIDED (round 2):
deliver per the landed precedent
(`tests/test_git16_blocked_seat_workload_1214.py`, landed 2026-12-14
as `5a86dc7`; `tests/test_git28_lander_squash_share_1214.py`) - this
branch changes only `tests/test_git45_lander_pass_ordering_1214.py`,
which carries this study verbatim as `STUDY_TEXT`. READY-PATCH for
the lead: write `STUDY_TEXT` verbatim to
`studies/git45-lander-pass-ordering-1214.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) - the signal
the patch landed). The pre-existing harness `opencode.json` edit is
restored, never staged.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering only "within a lander sweep,
  which READYs are judged first - does landing order follow filed
  time, seat, or row id?" Plus the round-2 FIX answer above.
  Deliverable is the one allocated study file; no engine/bot code, no
  other study touched.
- BEST: reuse-after-audit, gap only. Already landed and not duplicated:
  `studies/lander-flip-order-0126-1212.md` (2026-12-12 - n=8 flips,
  git-order predictor); `studies/git8-lander-queue-fairness-1210.md`
  (2026-12-10 - code audit: append/`pop(0)`, sort ignored);
  `tests/test_lander_id_order_1210.py` (2026-12-11 - n=25, filed tau
  -0.193, seat tau -0.027, READY subset n=4 graded weak);
  `tests/test_drain_seat_order_1210.py` (2026-12-11 - n=15, seat tau
  -0.067, birth tau +0.048). Gap owned here: the 2026-12-14 sweeps at
  cohort scale (incl. the brief's 08:18Z 8-seat batch), plus whether
  landing position buys any filed->landed speed.
- DATA: measured 2026-12-14 in this checkout at HEAD `414416d`
  (committer 2026-12-14T09:23:26Z) from `git log --first-parent`
  (committer tier C, row-id filed decode tier D): 2026-12-14 n=125
  landings, 120 s-gap sweep clusters, pairwise concordance by filed
  time / seat / row id / subject. Hub READY order and note seconds are
  not in this clone (see Limits); sensitivities at 60 s and on
  2026-12-13.
- PLAN: (1) reconstruct the 2026-12-14 landing cohort; (2) cluster
  into sweeps (gap <= 120 s, the 2026-12-12 flip-order precedent);
  (3) pairwise concordance of landing order vs filed/seat/rowid,
  overall and per cluster; (4) filed->landed lag by landing position;
  (5) ranked recipe with deciding numbers; (6) limits;
  (7) checker sub-agent runs the brief CHECK and the full suite.
- DONE-10/10: file exists (via READY-PATCH, round 2); >=5 dated
  citations; results tables with n + medians/rates; ranked recipe
  with named winner + deciding numbers; limits/unscanned scope
  stated; committed diff is the carrier test only (round 2).

## Question

When the burst lander works a sweep - a burst of READYs judged in
quick succession - which READY is judged first? Practically: a row's
position in the landing order is visible in git history, so it is
tempting to read it as READY order, age order, or a seat-order drain.
For the 2026-12-14 sweeps, does landing order actually follow filed
time (oldest first), seat number, or row id - and does an early
position buy a row any speed?

## Method

Row sets (all measured 2026-12-14 in this checkout; stdlib only):

- **Set A (primary):** first-parent commits on HEAD `414416d` with
  committer time (`%cI`, converted to UTC; tier C) on 2026-12-14,
  excluding `Feed:` commits, keeping rows whose subject carries a row
  token (`t_[0-9a-f]{16,}`): **n=125 landings**, window
  2026-12-14T04:41:41Z-09:14:13Z. Filed time (tier D) is row-id
  decode: characters 2-14 of the row id as `YYMMDDHHMMSS` UTC. Seat is
  parsed from the subject's `(burst agent gitNN, row ...)` suffix.
- **Sweep definition (set A):** clusters chained by committer gap
  <= 120 s (the cluster rule of `studies/lander-flip-order-0126-1212.md:186-188`, 2026-12-12).
  Sensitivity at 60 s. At 120 s: 16 clusters, sizes
  25, 25, 14, 11, 8, 8, 8, 8, 6, 3, 2, 2, 2, 1, 1, 1; n=122 landings
  sit in multi-row clusters, n=116 in clusters of >= 3.
- **Set B (sensitivity):** the same construction on 2026-12-13
  (n=525 landings). Cluster spans for set B were not measured; it is
  reported only as a day-band sensitivity, never pooled with set A.

Ordering measures (within clusters only; earlier-landed = smaller
position):

- **Pairwise concordance:** for every pair in a cluster, concordant
  if the earlier-landed row also has the smaller key (filed time,
  seat, row id, or subject). Reported as concordant/discordant counts,
  concordant share, and Kendall-style tau = (conc-disc)/(conc+disc).
- **Adjacent monotonicity:** share of neighbouring landing pairs
  whose key ascending follows landing order.
- **Lag by position:** filed->landed minutes (tier D filed, tier C
  committer) by normalised position tertile within clusters of >= 6,
  and for first-in-sweep rows (n=10, clusters of >= 3).

Landing order here is squash-committer order, used as the observable
proxy for judge order: a READY the lander judged but held, or judged
in a later pass, leaves no separate in-clone trace (see Limits). The
brief's hub batch times are tier B (brief of row
t_2612140824091f8e9f, probe 2026-12-14T08:23:11Z) and are cited
labelled, never merged with tier C committer times.

## Results

### Set A - 2026-12-14 sweeps (n=125; 120 s clusters, 16 clusters)

Inter-landing gaps (n=124): median 9 s, mean 131.9 s, max 2645 s;
105/124 gaps <= 60 s, 109/124 <= 120 s - the sweeps are dense bursts
separated by idle gaps, exactly the regime where a queue order would
show.

Pairwise concordance within multi-row clusters (879 pairs):

| Key (earlier-landed should have smaller key) | Concordant | Discordant | Ties | Concordant share | Tau |
|---|---:|---:|---:|---:|---:|
| Filed time (row-id decode) | 454 | 417 | 8 | 52.1% | +0.042 |
| Seat number | 410 | 467 | 2 | 46.8% | -0.065 |
| Row id (lexical) | 457 | 422 | 0 | 52.0% | +0.040 |
| Subject text | 461 | 418 | 0 | 51.9% | +0.049 |

Adjacent-pair monotonicity (109 neighbouring pairs): filed ascending
55/109 (50.5%), seat ascending 57/109 (52.3%), row id ascending
56/109 (51.4%) - indistinguishable from a coin flip on every key.

Per-cluster filed-time tau (clusters of >= 6) straddles zero in both
directions - there is no stable per-sweep rule to inherit:

| Sweep start (Z, 2026-12-14) | n | Filed concordant | Filed tau | Seat tau |
|---|---:|---:|---:|---:|
| 04:41:41 | 25 | 140/299 | -0.064 | +0.220 |
| 04:56:47 | 25 | 187/300 | +0.247 | -0.365 |
| 05:12:47 | 8 | 17/28 | +0.214 | -0.143 |
| 05:57:42 | 6 | 5/12 | -0.167 | -0.200 |
| 07:28:12 | 8 | 18/27 | +0.333 | 0.000 |
| 08:13:43 | 8 | 10/28 | -0.286 | -0.286 |
| 08:29:42 | 8 | 9/28 | -0.357 | -0.357 |
| 08:43:50 | 14 | 36/91 | -0.209 | +0.055 |
| 09:12:57 | 11 | 31/52 | +0.192 | +0.222 |

The brief's batch (tier B: seats git17, 26, 31, 39, 45, 47, 49, 50
landed 2026-12-14T08:18:37-54Z per the brief) is the 08:13:43Z
committer cluster in this clone: 8 landings 08:13:43-08:16:07Z in
seat order [50, 31, 26, 47, 49, 39, 45, 17], filed times 06:56:33Z
(git17) to 07:52:51Z (git50). Its filed concordance is 10/28
(tau -0.286) - neither oldest-first nor seat-ascending; the
first-landed row (git50) is the *youngest* filed of the eight.
Hub LANDED-note seconds are unscanned here (see Limits), so the
08:18Z hub window and the 08:13Z committer window are reported as
two labelled tiers, not reconciled.

Lag by landing position (filed->landed, clusters of >= 6, n=113):

| Position tertile | n | Median lag (min) |
|---|---:|---:|
| First third | 39 | 106.3 |
| Middle third | 33 | 107.2 |
| Last third | 41 | 106.9 |

Whole-cohort filed->landed: median 95.2 min, mean 354.0 min, range
19.9-1092.2 min. First-in-sweep rows (n=10, clusters of >= 3) have
median lag 72.9 min but mean 256.5 min (lags include two ~1000 min
stale rows at 1088.5 and 993.5 min) - with n=10 and that spread, the
tertile flatness above is the deciding measurement, not the
first-row median.

### Sensitivities (reported flagged, never pooled)

| Band | Filed tau | Seat tau | Note |
|---|---:|---:|---|
| Set A, 120 s clusters (primary) | +0.042 (454/871) | -0.065 (410/877) | table above |
| Set A, 60 s clusters | -0.089 (311 concordant, 372 discordant) | +0.072 (370/320) | sign flips vs primary |
| Set B, 2026-12-13, 120 s (n=525) | +0.169 (2808/1998, 14 ties) | +0.010 (2431/2382) | cluster spans unscanned |

The 60 s sensitivity flips the filed-tau sign (+0.042 -> -0.089) and
the seat-tau sign (-0.065 -> +0.072): at these magnitudes the
"ordering" is threshold noise. The 2026-12-13 day shows a weak
positive filed tau (+0.169) - an order below what a real FIFO queue
would produce (tau near +1) and confounded by day-long chaining
(unmeasured spans), so it bounds, not rescues, an ordering claim.

Code audit (read 2026-12-14): the in-repo landing queue is stored
order with no sort - `enqueue` appends (`superleader/landing_queue.py:371-378`),
dequeue is `pop(0)` (`superleader/landing_queue.py:480`), `list()`
excludes `sort` from its filters and never applies one
(`superleader/landing_queue.py:514-520`), and the pass iterates the
snapshot unsorted (`superleader/landing_process.py:983-987`). This
matches the 2026-12-10 queue-fairness audit
(`studies/git8-lander-queue-fairness-1210.md:177-195`). The external
burst_lander itself has no code in this repo (see Limits).

## Findings

F1. **Within-sweep landing order follows no observable key.**
Filed-time concordance is 52.1% (454/871, tau +0.042), seat is 46.8%
(tau -0.065), row id 52.0%, subject 51.9%; adjacent monotonicity is
50.5% on filed time. Every key sits within noise of a coin flip, at
n=879 pairs - five times the n=25 cohort of 2026-12-11, which found
the same null (filed tau -0.193, seat tau -0.027,
`tests/test_lander_id_order_1210.py:262-264`, 2026-12-11).

F2. **Per-sweep order is not even self-consistent.** Filed tau by
cluster ranges -0.357 to +0.333; the brief's own 08:18Z/08:13Z batch
is tau -0.286 on both filed time and seat, with the youngest-filed
row landed first. A rule fitted to one sweep (e.g. "oldest first"
from the 07:28Z sweep, tau +0.333) anti-predicts the next.

F3. **Early position buys no speed.** Median filed->landed lag by
position tertile is flat: 106.3 / 107.2 / 106.9 min (n=39/33/41).
Whatever order the queue holds, a row's wait is decided before the
sweep, not by its slot in it.

F4. **The mechanism in-tree explains the null.** Stored-order queue,
append/`pop(0)`, snapshot iterated unsorted, `sort` excluded from
filters: landing order = upstream READY/record order as stored, a
quantity this clone cannot see and filed/seat/rowid keys cannot
proxy (F1). This reaffirms the 2026-12-10 fairness audit's root
cause (`studies/git8-lander-queue-fairness-1210.md:177-195`,
2026-12-10) at cohort scale.

F5. **Any single-number ordering claim is unstable by construction.**
Filed tau flips sign with the gap threshold (+0.042 at 120 s,
-0.089 at 60 s) and moves by day (+0.169 on 2026-12-13). Quoting one
tau without its day + threshold band manufactures a rule from noise.

## Ranked recipe: reading (or fixing) lander pass order

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Treat within-sweep landing order as stored queue order: unpredictable from filed time, seat, or row id. Never infer READY order, age, or fairness from landing position; if order matters, stamp `enqueued_at` + pass id at judge time (reaffirming `studies/git8-lander-queue-fairness-1210.md:249-255`, 2026-12-10, and `tests/test_lander_id_order_1210.py:370-371`, 2026-12-11).** | Filed concordant 52.1% (454/871, tau +0.042); seat 46.8% (tau -0.065); adjacent filed-ascending 50.5% (55/109); lag flat by tertile (106.3/107.2/106.9 min). |
| 2 | **Make order explicit where it is wanted:** sort the snapshot by a stamped key (e.g. `(enqueued_at, row, branch)`) before the pass, instead of relying on stored order. | Code today: append `superleader/landing_queue.py:371-378`, `pop(0)` `:480`, `sort` excluded `:514-520`, unsorted snapshot iteration `superleader/landing_process.py:983-987` - no stamped key exists to sort by. |
| 3 | **Band every ordering statistic by day + gap threshold** (quote tau only as e.g. "filed tau +0.042, 2026-12-14, 120 s clusters, n=871 pairs"). | Sign flips: +0.042 (120 s) -> -0.089 (60 s) same day; +0.169 on 2026-12-13. |
| 4 (REJECTED) | **Predict the next landing in a sweep (oldest-filed-first, seat-ascending drain, or git-order extrapolation from the 2026-12-12 flip study).** | Per-cluster filed tau straddles zero (-0.357..+0.333); brief batch tau -0.286 on both keys; `studies/lander-flip-order-0126-1212.md:186-188` (2026-12-12) was n=8 with 4 anchored (`:220`). |

Winner: rule 1. It is the only reading consistent with all three
bands measured (52.1% filed concordance at n=879 pairs, flat lag
tertiles, sign-flipping sensitivities), and the code audit names the
mechanism that produces it. Rule 2 is the fix if predictability is
ever actually required; rules 3-4 guard the two failure modes this
cohort makes measurable.

## Limits / unscanned scope (stated honestly)

- Hub READY order, READY timestamps, and LANDED-note seconds are not
  in this clone (no board export). Landing order here is squash
  committer order (tier C) as a proxy for judge order; a READY judged
  but held, requeued, or judged in a pass that produced no landing
  leaves no in-clone trace, so judge-order-without-landing is
  unscanned. The brief's 08:18:37-54Z hub window (tier B) vs the
  08:13:43-08:16:07Z committer window (tier C) for the same 8 seats
  is reported labelled, not reconciled - the committer-to-note lag
  for this batch is unscanned.
- The external burst_lander has no implementation in this repo
  (searched 2026-12-14: ordering logic found only in
  `superleader/landing_queue.py` / `landing_process.py`); whether the
  burst lander mirrors that queue or holds its own order is
  unscanned. Code citations describe the in-repo pass only.
- Sweep clusters are chained by a gap threshold; a slow pass inside
  one sweep (gap > 120 s) would split it, and two same-minute passes
  would merge. The 60 s sensitivity bounds this, but true pass
  boundaries (pass ids) are unscanned - they do not exist in-clone.
- Set B (2026-12-13, n=525) cluster spans were not measured; long
  chains there can correlate filed order with calendar drift. It is
  a sensitivity bound only.
- Filed times are tier D row-id decode; seat parsing depends on the
  `(burst agent gitNN, ...)` subject suffix. Rows whose subject lacks
  either token are excluded (set A keeps only token-carrying rows),
  so tokenless landings are unscanned.
- First-in-sweep lag (n=10, median 72.9 min, mean 256.5 min) is
  reported for completeness and decided nothing: the lag-by-tertile
  table (n=113) is flat, and the first-row sample is bimodal.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_2612140824091f8e9f (git45 allocation lander-pass-ordering; probe 2026-12-14T08:23:11Z; 08:18Z 8-seat batch git17/26/31/39/45/47/49/50; burst_lander round-1 FIX quoted in the FIX answer) - 2026-12-14 - row t_2612140824091f8e9f brief (hub, quoted)
- tool: `git log --first-parent` in this checkout at HEAD `414416d` (2026-12-14 n=125, gaps median 9 s, 120 s clusters, concordance tables, lag tertiles; 2026-12-13 n=525 sensitivity) - 2026-12-14 - this repo, recomputed this run
- tool: landing queue stored order, no sort - 2026-12-14 - `superleader/landing_queue.py:371-378,480,514-520`, `superleader/landing_process.py:983-987` (this repo, read this run)
- tool: allowlist reader (`files_of` first-token cleaning) - 2026-12-14 - `superleader/files_disjoint.py:91-118,405-414` (this repo, re-measured this run)
- method: lander flip order study (n=8 flips, 4 anchored; git-order predictor within <=120 s clusters) - 2026-12-12 - `studies/lander-flip-order-0126-1212.md:103-106,186-188,220`, row t_2612120128158eb316
- method: lander queue fairness audit (append/pop(0)/snapshot, sort ignored; stamp enqueued_at winner) - 2026-12-10 - `studies/git8-lander-queue-fairness-1210.md:177-195,227,249-255`, row t_261210204709d0b8f5
- method: lander id-order study (n=25; filed tau -0.193, seat tau -0.027; READY subset n=4 weak) - 2026-12-11 - `tests/test_lander_id_order_1210.py:87-110,262-264,370-371`, row t_2612110222166a1850
- method: drain seat-order study (n=15; seat tau -0.067, birth tau +0.048) - 2026-12-11 - `tests/test_drain_seat_order_1210.py:92-95,240-245,344-345`, row t_261211024607e80793

In-threshold tally: 8 dated rows, 2026-12-10 to 2026-12-14 (within 60 days).

## CHECK

Brief CHECK: `test -f studies/git45-lander-pass-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-lander-pass-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git45-lander-pass-ordering-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `tests/test_git45_lander_pass_ordering_1214.py` added by this row (round-2 carrier, per FIX answer; the pre-existing harness `opencode.json` edit is restored, never staged).

## FILES

studies/git45-lander-pass-ordering-1214.md (new, this file only)'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("454", "417", "414416d", "burst_lander round 1",
                   "READY-PATCH", "test_git45_lander_pass_ordering_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git45 lander-pass-ordering: lander pass ordering\n"
    assert files_of(seat) == ["git45"]
    plain = "## FILES\nstudies/git45-lander-pass-ordering-1214.md (new)\n"
    assert files_of(plain) == ["studies/git45-lander-pass-ordering-1214.md"]


def test_derived_arithmetic_recomputed():
    assert round(454 / 871 * 100, 1) == 52.1      # filed concordant share
    assert round((454 - 417) / 871, 3) == 0.042   # filed tau
    assert round((410 - 467) / 877, 3) == -0.065  # seat tau
    assert round(55 / 109 * 100, 1) == 50.5       # adjacent filed-ascending
    assert round((311 - 372) / 683, 3) == -0.089  # 60s-threshold filed tau
    assert round((2808 - 1998) / 4806, 3) == 0.169  # 2026-12-13 filed tau
    assert statistics.median([10.0]) == 10.0
    for needle in ("52.1%", "0.042", "-0.065", "50.5%", "-0.089", "0.169"):
        assert needle in STUDY_TEXT, needle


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
