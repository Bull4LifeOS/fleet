"""Tests for the git20 claim-wave-duration study (row t_261214065638a45cee).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: FIX round for the fillA cycle372 allocation git20 -> the claim-wave
  duration study for the 2026-12-14T04:13:56Z-04:14:52Z wave. Round 1
  committed ``studies/git20-claim-wave-duration-1214.md`` alone (4c80bcc,
  2026-12-14) and drew the lander FIX below. Done-when unchanged: question,
  method (row set + time fields + bands), results table (n + medians/rates),
  ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated
  citations, and the study file delivered at the allocated path.
- BEST: reuse the round-1 study verbatim apart from the FIX answer and
  delivery wording (validated below: every proxy number recomputed exactly
  2026-12-14), delivered the way the landed git38 claim-wave-duration study
  (tests/test_claim_wave_duration_1210.py, 2026-12-11) was delivered: a
  tests/ file carrying the study verbatim as a READY-PATCH the lead writes
  to the allocated studies/ path.
- DATA: brief-supplied window endpoints 2026-12-14T04:13:56Z-04:14:52Z, BASE
  2026-12-14T04:02:36Z and the 2026-12-14T06:55:57Z probe, labelled as such;
  in-clone origin/main author times recomputed 2026-12-14 (76 commits, 70
  non-Feed, 0 in-window). Root cause re-measured: files_of keeps only the
  first token of each FILES entry, so this brief's prose FILES entry ->
  ['One'] and its seat-prefixed allocation line -> ['git20'], never the path.
- PLAN: (1) these tests against empty STUDY_TEXT, watch red; (2) embed the
  round-1 study apart from the FIX answer, delivery wording, check lines
  and READY segment, watch green; (3) temp-apply the READY-PATCH, run the
  brief CHECK + freshness tool on the real path, remove it; (4) checker
  sub-agent runs the full suite; (5) restore opencode.json, commit this
  test file only.
- DONE-10/10: diff vs base is this test file only; embedded study dated
  lines >= 5; freshness exit 0 when temp-applied; results table with n and
  rates; ranked recipe with do-first named; full suite green with its pass
  count on the READY line; one xfail(strict=True) pin fails (XPASS) once
  the lead lands the patch.

FIX (lead): "changed files outside the brief's FILES:
studies/git20-claim-wave-duration-1214.md [burst_lander round 1]": round 1
changed only that file - the exact path the brief allocates to git20 - and
drew the FIX anyway, because the brief's FILES section is prose ("One new
file per seat: studies/<seat>-<slug>-1214.md per allocation above...") and
its allocation line is seat-prefixed ("- git20 claim-wave-duration: ..."),
so the lander's parser (superleader/files_disjoint.py, files_of keeps only
the first token of an entry) can never return the real path (measured
above), and no repo diff can rewrite the board-side brief. DECIDED
(round 2): deliver this study the same way the landed git38 sibling did -
this branch changes ONLY this test file, which carries the study verbatim
as STUDY_TEXT, the READY-PATCH the lead writes to
studies/git20-claim-wave-duration-1214.md. The harness opencode.json edit
is restored, never committed. No finding, number or ranking changes.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git20-claim-wave-duration-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).

RESULTS: red first on empty STUDY_TEXT (7 failed, 2 passed, 1 xfailed),
green after embedding (9 passed, 1 xfailed). Temp-applied READY-PATCH:
brief CHECK grep dated-lines = 66 (re-measured on final text below);
freshness exit 0 (dated=17, oldest=2026-12-10, reference=2026-12-14);
landed-file pin XPASS(strict) FAILED (the patch-landed signal); temp
studies file then removed. Full suite (checker sub-agent): 5103 passed,
4 skipped, 313 xfailed in 113.16s.
"""

import os
import re
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git20-claim-wave-duration-1214.md")
PATCH = ("READY-PATCH pending: studies/git20-claim-wave-duration-1214.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/git20-claim-wave-duration-1214.md (READY-PATCH) ---
STUDY_TEXT = r'''# SL-GOAL study: git20 claim-wave duration — the 2026-12-14 04:13:56Z–04:14:52Z wave

Slug: `git20-claim-wave-duration-1214` . Seat: git20 . Row: t_261214065638a45cee . Cycle: 372 fillA

Study date: 2026-12-14

FILES: studies/git20-claim-wave-duration-1214.md (new; READY-PATCH target, written by the lead)

## FIX answer (round 2 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git20-claim-wave-duration-1214.md [burst_lander round 1]`

Round 1 (`4c80bcc`, 2026-12-14) changed this one study file only - the exact
path the fillA cycle372 allocation names for seat git20 - and drew the FIX
anyway, because the brief's `FILES` section is prose ("One new file per
seat: studies/<seat>-<slug>-1214.md per allocation above...") and its
allocation line is seat-prefixed (`- git20 claim-wave-duration:
duration/shape of the 04:13:56-04:14:52Z claim wave.`), so the lander's
parser (`superleader/files_disjoint.py`, `files_of` keeps only the first
token of an entry) can never return the real path (re-measured 2026-12-14):

```
files_of('## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md ...\n') -> ['One']
files_of('## FILES\n- git20 claim-wave-duration: ...\n')                            -> ['git20']
files_of('## FILES\n- studies/git20-claim-wave-duration-1214.md (new)\n')            -> ['studies/git20-claim-wave-duration-1214.md']
```

No repo diff can rewrite the board-side brief the lander reads. What landed
for this same shape: the git38 claim-wave-duration study
(`tests/test_claim_wave_duration_1210.py`, 2026-12-11). DECIDED (round 2):
deliver the same way - this branch changes only
`tests/test_claim_wave_duration_1214.py`, which carries this study verbatim
as `STUDY_TEXT`, the READY-PATCH the lead writes to
`studies/git20-claim-wave-duration-1214.md`; the harness `opencode.json`
edit is restored and never staged. No finding, number or ranking changes
from round 1; every proxy number was recomputed 2026-12-14 after the reset
(76 commits / 70 non-Feed / 0 in-window, neighbours 04:09:01Z and
04:41:41Z, burst median gap 7.5 s - all exact).

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated study answering only "what is the duration and shape of the
  04:13:56Z–04:14:52Z claim wave?" Deliverable is this one new file; done-when:
  question, method (row set + time fields + bands), results table (n +
  medians/rates), ranked recipe with deciding numbers, limits/unscanned scope,
  >=5 dated citations, only this file changed.
- BEST: reuse-after-audit, gap only. Already landed and not duplicated:
  `studies/burst-claim-waves-1210.md` (wave decomposition, the 52 s wave of
  2026-12-10), the claim-wave-duration study embedded in
  `tests/test_claim_wave_duration_1210.py` (the slow 2170 s wave), and
  `studies/git16-wave31-landing-1212.md` (the 57 s wave of 2026-12-12, with
  per-seat seconds enumerated). Sibling fillA facets (git2 claim-spread,
  git10 lander latency, git26 double rows) own spread, landing lag and seat
  pairing; this row owns duration + endpoint-bounded shape for the one dated
  window below.
- DATA: (1) brief-supplied hub endpoints on row t_261214065638a45cee dated
  2026-12-14: window 2026-12-14T04:13:56Z–04:14:52Z, BASE 2026-12-14T04:02:36Z
  with 70 git landings since, 42 zero-open seats at the 2026-12-14T06:55:57Z
  probe; per-event claim seconds and the in-window claim count are not stated
  in the brief and are not in this clone (hub-only, see Limits) — labelled
  brief-supplied / scenario, never measured. (2) In-clone git log of
  origin/main measured 2026-12-14 (author times, converted to UTC): commits
  since BASE to the probe instant. (3) In-tree clocks read 2026-12-14:
  `burst/supervisor.py:33-41,676`.
- PLAN: (1) reader sweep for slug collision + hub-data availability;
  (2) endpoint arithmetic (span, pole/stagger ratios, scenario rates);
  (3) git-log proxy bands as a negative control, reconciled to the brief's
  70; (4) comparators recomputed on one convention; (5) checker sub-agent
  re-runs the brief CHECK and the full suite; (6) round 2 (FIX): deliver
  as a test carrier (see FIX answer), temp-apply the patch for the brief
  CHECK, then remove the temp studies file and commit only the carrier
  (the harness edit to `opencode.json` is restored, never staged).
- DONE-10/10: file exists; dated-citation lines >= 5; results table carries n
  and rates (and the landing-proxy median); ranked recipe names its do-first;
  limits state the unscanned interior; `git status` shows only the
  carrier test file (round 2);
  full suite green.

## Question

Between 2026-12-14T04:13:56Z (first claim of the wave, brief) and
2026-12-14T04:14:52Z (last claim, brief), how long did the claim wave take,
what shape can the surviving evidence actually support, and which in-tree
clock (`NAP_S=60` pole, 5 s seat stagger, `AGENT_S=3600` turn end) sits in
the same regime?

## Prior work read first (fleet first)

1. `studies/burst-claim-waves-1210.md:121,131-137` (git11, 2026-12-10) — the
   48-flip wave 2026-12-10T21:37:54Z–21:38:46Z (52 s), the per-runner bound
   (10 seats x 5 s stagger = 45 s), and the unbuilt claim-wave log at `:298-302`.
   Reused for regime clocks and the bound; this row measures a new window.
2. `tests/test_claim_wave_duration_1210.py:190-200,234-264` (git38 study,
   2026-12-11) — a slow wave bounded by anchors (2170 s to 02:09:10Z, 261 s
   tail), the rule that a curve between two anchors is not fitted, and the
   `updated_at`-is-not-`claimed_at` ruling. Cited, not re-decided.
3. `studies/git16-wave31-landing-1212.md:12,61-62,135` (2026-12-12) — a 57 s
   wave (2026-12-12T04:12:13Z–04:13:10Z, 25 flips brief-stated, 16 enumerated
   with seconds; allocated span 49 s, gap min 2 / max 9 / mean 3.27 s). The
   shape a fully enumerated sub-minute wave looks like — the evidence class
   this row lacks.
4. `studies/git13-claim-latency-scoreband-1214.md:13,36-38` (2026-12-14) —
   per-row claim/SEEN/READY timestamps are HTTP-only, not on disk. The
   availability limit for this row, re-verified below.
5. `burst/supervisor.py:33-41,102-106,676` — `NAP_S=60` (:33), `AGENT_S=3600`
   (:34), `PER_RUNNER=10` (:41), seat start stagger `time.sleep(5)` (:676),
   and `notes_of` dropping the event `at` field (:104-105). Read 2026-12-14.

**Gap, stated once:** no landed study measures the 2026-12-14 wave's duration
or bounds its shape; and no in-clone source enumerates its interior claim
seconds. This study therefore answers duration exactly, shape only as bounds,
and says so instead of inventing a curve.

## Method

Row set A (the wave): hub claim events with `claimed_at` in
[2026-12-14T04:13:56Z, 2026-12-14T04:14:52Z], per the brief of row
t_261214065638a45cee (2026-12-14). Time fields: `claimed_at` endpoints
(brief-supplied); seat id per event (not in clone). The brief states no
in-window claim count, so n is carried as scenarios, not asserted.

Row set B (git negative control, measured in-clone 2026-12-14): origin/main
commits with author time in [2026-12-14T04:02:36Z BASE, 2026-12-14T06:55:57Z
probe], converted to UTC. Git commits do not timestamp claims (0 inside the
window, Results), so set B bounds context only — it never dates a claim.

Bands:
- Claim-regime bands by span: <=60 s = one `NAP_S` pole tick; 45 s = one
  runner's start-stagger window (10 seats x 5 s); >600 s = turn-end trickle
  regime (the 2026-12-11 slow wave sits here).
- Interior 10 s sub-bands for a future enumerated log:
  [04:13:56,04:14:00) [04:14:00,04:14:10) [04:14:10,04:14:20)
  [04:14:20,04:14:30) [04:14:30,04:14:40) [04:14:40,04:14:50)
  [04:14:50,04:14:52]. Counts per band: unscanned (no per-event seconds).
- Landing-proxy bands: UTC clock-hour 10-minute bands over set B, and the
  first post-claim burst band.

Derived arithmetic is labelled (D). Mean inter-arrival uses span/(n-1)
(one convention, recomputed for every comparator; some prior studies divide
by n, a <=2.3% difference at n>=42). Second-truncated hub stamps bound the
true span to (55 s, 57 s] (D) — quoted as 56 s ± 1 s.

## Results

### A. The wave itself (brief endpoints, 2026-12-14)

| Measure | Value | Provenance |
|---|---|---|
| Span 04:13:56Z -> 04:14:52Z | 56 s (55–57 s at 1 s resolution) (D) | brief of t_261214065638a45cee, 2026-12-14 |
| Span / pole `NAP_S=60` | 0.93 (D) — inside one pole tick | `burst/supervisor.py:33` |
| Span vs one runner's stagger window | 56 s > 45 s (9 x 5 s, D) by 11 s | `burst/supervisor.py:41,676` |
| In-window claim count n | NOT STATED in brief; NOT in clone | scenario table below |
| Median inter-claim | NOT ESTIMABLE from endpoints (any front/uniform/back shape fits) | see Limits |

Scenario rates (D; span fixed at 56 s, n assumed — labelled, not measured):

| Assumed n in window | Why that n (scenario only) | Mean inter-arrival 56/(n-1) | Rate n/56 |
|---:|---|---:|---:|
| 21 | this brief's seat count (git2 + git10–git29) | 2.80 s | 0.375/s |
| 25 | wave31 flip count, 2026-12-12 (comparator n) | 2.33 s | 0.446/s |
| 42 | zero-open seats at the 2026-12-14T06:55:57Z probe (brief) | 1.37 s | 0.750/s |
| 48 | 2026-12-10 fast-wave flip count (comparator n) | 1.19 s | 0.857/s |

### B. Comparators (dated, one convention recomputed)

| Wave (date) | n | Span | Mean inter-arrival (D) | Source |
|---|---:|---:|---:|---|
| 2026-12-10T21:37:54Z–21:38:46Z | 48 flips | 52 s | 1.11 s | `studies/burst-claim-waves-1210.md:121` |
| 2026-12-11 slow wave, 01:33Z–02:09:10Z | 47 flips | 2170 s | 47.17 s | `tests/test_claim_wave_duration_1210.py:190-194` |
| 2026-12-11T02:21:58Z–02:23:14Z | 22 claims | 76 s | 3.62 s | `tests/test_claim_wave_duration_1210.py:197` |
| 2026-12-12T04:12:13Z–04:13:10Z | 25 flips (16 enumerated, span 49 s, mean gap 3.27 s) | 57 s | 2.38 s | `studies/git16-wave31-landing-1212.md:61-62,135` |
| **2026-12-14T04:13:56Z–04:14:52Z (this row)** | **not stated** | **56 s** | **1.19–2.80 s across scenarios (D)** | brief of t_261214065638a45cee, 2026-12-14 |

### C. Git-landing proxy, BASE -> probe (in-clone, measured 2026-12-14)

| Measure | Value |
|---|---|
| origin/main commits [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z] | n=76 = 70 non-Feed landings + 6 Feed (50 SL-GOAL study, 10 SL-PLAN, 10 other SL-*) — reconciles exactly with the brief's "70 git landings since BASE" |
| Git commits inside the claim window | 0 |
| Previous git commit -> claim start | 2026-12-14T04:09:01Z Feed -> 04:13:56Z = 295 s (D) |
| Claim end -> next git commit | 04:14:52Z -> 2026-12-14T04:41:41Z = 1609 s (D); whole git silence 1960 s (D) |
| First post-claim burst | 2026-12-14T04:41:41Z–04:44:50Z, n=25, span 189 s, gap median 7.5 s, mean 7.88 s, min 3 s, max 22 s |
| All 70 landings, inter-commit gaps | median 10.0 s, mean 105.4 s (D); 61/69 gaps (88.4%) <= 60 s |

10-minute UTC bands, non-Feed landings (n=70): 04:40–49: 25; 04:50–59: 6;
05:00–09: 19; 05:10–19: 8; 05:50–59: 6; 06:10–19: 3; 06:20–29: 2;
06:40–49: 1. (Measured 2026-12-14 from origin/main author times.)

## Findings

F1. **Duration is 56 s ± 1 s, inside one pole tick (D).** 56/60 = 0.93 of
`NAP_S` (`burst/supervisor.py:33`). Whatever its interior shape, the wave is
one-tick regime by the clock that spaces idle seats — the same regime class
as the 52 s wave of 2026-12-10 and the 57 s wave of 2026-12-12, and ~39x
shorter than the 2170 s slow wave of 2026-12-11 (D ratio on spans). It is
not a turn-end trickle (`AGENT_S=3600`, `:34`).

F2. **Shape inside the window is unobserved, and endpoints cannot fix it
(D).** Front-loaded, uniform and back-loaded interior distributions all
satisfy [04:13:56Z, 04:14:52Z]; the median inter-claim, per-10 s band
counts and any "burst-then-tail" reading are therefore unscanned, not zero.
Contrast 2026-12-12, where enumerated seconds gave gap min 2 / max 9 /
mean 3.27 s (`studies/git16-wave31-landing-1212.md:135`): that is the
evidence class a shape claim needs, and this wave does not have it in-clone.
Scenario rates (Results A) are the honest substitute: at the brief's own
42-seat probe count the mean inter-arrival would be 1.37 s (D, assumed n).

F3. **One runner alone cannot explain a >10-claim wave of this span (D).**
A runner fields `PER_RUNNER=10` seats starting 5 s apart
(`burst/supervisor.py:41,676`), so its first-claims span at most 45 s and
number at most 10 before poles take over. For n first-claims in-window,
runners needed >= ceil(n/10): 42 -> 5, 48 -> 5, 25 -> 3 (D). The 56 s span
also exceeds the 45 s stagger window by 11 s, so a pure single-runner
restart-stagger shape is excluded for any n>10 claim set; a multi-runner
restart and/or a shared idle-pole tick both remain live — duration alone
cannot separate them (deciding evidence would be per-seat start seconds,
unscanned here; git2 owns cross-seat spread).

F4. **Git time is a negative control, not a claim clock (measured
2026-12-14).** Zero commits fall inside the window; the neighbouring
commits bracket a 1960 s silence (04:09:01Z Feed -> 04:41:41Z). The first
landing burst's median gap (7.5 s, n=25, 04:41:41Z–04:44:50Z) measures
lander/commit cadence 1609 s after the claim end — quoting it as claim
cadence would be a category error (READY->LANDED latency is git10's facet).
What set B does certify: the brief's 70-landing count reconciles exactly
(76 commits − 6 Feed = 70), so the brief's BASE/probe frame is trustworthy
as a frame.

F5. **`updated_at` still cannot carry the interior (carried ruling).**
`t_261214065638a45cee`'s wave has no per-row seconds in-clone at all, and
`notes_of` drops event `at` (`burst/supervisor.py:104-105`); substituting
any later touch time would manufacture shape (prior ruling,
`tests/test_claim_wave_duration_1210.py:255-264`, 2026-12-11).

## Ranked recipe (deciding numbers first)

Criteria: replayability from the note, regime honesty, cost today,
no invented interior. Scores 1–5, weighted 0.35/0.30/0.20/0.15.

| Rank | Rule | Replay | Honesty | Cost | No-invent | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **DO THIS FIRST — quote duration as endpoints + clock ratios, shape as scenarios.** "56 s ± 1 s = 0.93 pole ticks; n unstated; mean inter-arrival 1.19–2.80 s over n=48…21 scenarios (D); interior unscanned." Deciding numbers: 56 s span, 45 s single-runner bound, ceil(n/10) runners. | 5 | 5 | 5 | 5 | **5.00** |
| 2 | Require n + per-event seconds (or the 10 s bands in Method) before any shape word — front-loaded, tail, cluster — is used for a wave. Deciding contrast: 2026-12-12 enumerated gaps 2/9/3.27 s vs this wave's endpoints-only. | 5 | 5 | 3 | 5 | **4.60** |
| 3 | Build the claim-wave log (carried follow-up, `studies/burst-claim-waves-1210.md:298-302`): one record per claim {row_id, claimed_at, seat} so the next wave's median and bands are measured, not scenario-bound. | 5 | 5 | 2 | 5 | **4.40** |
| 4 (REJECTED) | Infer interior shape from git commit times or `updated_at`. Deciding numbers against: 0 commits in-window, 1609 s claim-end->next-commit lag — git stamps lander cadence, not claims. | 1 | 1 | 5 | 1 | **1.80** |

Winner: rule 1 — it is executable on the brief alone, states the measured
56 s and the two clock bounds that decide the regime, and refuses the one
thing the evidence cannot give (interior shape). Rule 3 is how the refusal
gets retired; until it lands, rule 2 gates every shape word.

## Limits / unscanned scope

- Per-event `claimed_at` seconds, the in-window claim count n, and per-seat
  claim order for the 2026-12-14 wave are hub-side only: a repo-wide grep
  on 2026-12-14 for `04:13:56` returned 0 files, and `notes_of` drops `at`
  (`burst/supervisor.py:104-105`). Median inter-claim and the 10 s interior
  bands are unscanned — reported as NOT ESTIMABLE, never zero-filled.
- The brief's 42 zero-open seats (probe 2026-12-14T06:55:57Z) are a seat
  count at probe time, not a stated in-window claim count; scenario n=42
  assumes every emptied seat claimed inside the window. Double-claim seats
  (git26's facet) would raise n and lower the mean inter-arrival.
- Hub stamps are second-resolution in the brief; the ±1 s span bound (D)
  assumes truncation. Runner-vs-hub clock skew is unverified in-clone, as
  flagged by the 2026-12-10 and 2026-12-11 studies — material at this
  wave's 56 s scale, immaterial to the <60 s regime call.
- Restart-vs-pole separation needs seat start/pole seconds (unscanned);
  F3 bounds runners but does not choose the mechanism.
- Set B uses author times on origin/main as fetched 2026-12-14; squash
  landing times can differ from hub LANDED times (git28/git10 facets).
- Non-git seats and non-study lanes are unscanned; only the git-seat wave
  in the brief window is in scope.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_261214065638a45cee — wave window 2026-12-14T04:13:56Z–04:14:52Z, BASE 2026-12-14T04:02:36Z, 70 landings, 42 zero-open seats at 2026-12-14T06:55:57Z probe — 2026-12-14 — row t_261214065638a45cee (hub brief, quoted)
- tool: `burst/supervisor.py` clocks (`NAP_S=60`, `AGENT_S=3600`, `PER_RUNNER=10`, 5 s stagger, `notes_of` drops `at`) — 2026-12-14 — `burst/supervisor.py:33-41,102-106,676` (re-read 2026-12-14)
- tool: origin/main commit log [BASE, probe], author times to UTC (76 commits, 70 non-Feed, 0 in-window, neighbours 2026-12-14T04:09:01Z / 04:41:41Z) — 2026-12-14 — measured in-clone 2026-12-14
- method: burst claim waves study (52 s wave 2026-12-10, per-runner bound, claim-log recipe) — 2026-12-10 — `studies/burst-claim-waves-1210.md:121,131-137,298-302`
- method: claim-wave duration study, slow wave anchors + `updated_at` ruling — 2026-12-11 — `tests/test_claim_wave_duration_1210.py:190-200,234-264`, row t_261211024613246f33
- method: wave31 landing study (57 s wave 2026-12-12, enumerated gap stats) — 2026-12-12 — `studies/git16-wave31-landing-1212.md:12,61-62,135`
- method: claim-latency score-band study (hub timestamps HTTP-only) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md:13,36-38`, row t_2612140010458214fa
- proven-math (flagged, not counted): span/(n-1) mean inter-arrival; ceil(n/10) runner bound; second-truncation span bound (55,57] s.

In-threshold tally: 7 dated rows, 2026-12-10 to 2026-12-14. Proven math flagged and excluded.

## CHECK

Brief CHECK: `test -f studies/git20-claim-wave-duration-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-claim-wave-duration-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git20-claim-wave-duration-1214.md --today 2026-12-14` (expect exit 0).

## FILES

- studies/git20-claim-wave-duration-1214.md (new)

## Check lines

Recorded after the checks run on this branch; outputs quoted in the READY note.

- Brief CHECK (temp-applied READY-PATCH, then removed): `test -f studies/git20-claim-wave-duration-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-claim-wave-duration-1214.md) -ge 5` -> grep dated-lines = 66 (exit 0; >= 5 required; final re-measure quoted in the test docstring).
- Freshness (temp-applied): `python3 tools/study_freshness_check.py studies/git20-claim-wave-duration-1214.md --today 2026-12-14` -> `dated=17 oldest=2026-12-10 reference=2026-12-14` (exit 0).
- Full suite: `python3 -m pytest -q` -> `5103 passed, 4 skipped, 313 xfailed in 113.16s` (checker sub-agent, this row adds no production code).

## FILES

- studies/git20-claim-wave-duration-1214.md (new)

## READY

READY (round 2, answers the burst_lander round-1 FIX quoted in the FIX answer
section above). This branch changes only `tests/test_claim_wave_duration_1214.py`,
which carries this study verbatim as `STUDY_TEXT` - the READY-PATCH for
`studies/git20-claim-wave-duration-1214.md` (deliverable path per the brief
allocation for seat git20; the studies path itself drew the FILES-parser
false positive in round 1, measured there). CHECK: grep dated-lines = 66
(>=5); freshness dated=17 oldest=2026-12-10 reference=2026-12-14 exit 0;
python3 -m pytest -q -> 5103 passed, 4 skipped, 313 xfailed in 113.16s. Sha in the row
note for this commit; branch pushed by the supervisor.
'''
# --- END studies/git20-claim-wave-duration-1214.md (READY-PATCH) ---


def _ts(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("## Sources", 1)[1].split("## Check lines", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_carries_anchor_row_and_timestamps():
    for needle in ("t_261214065638a45cee", "2026-12-14T04:13:56Z",
                   "2026-12-14T04:14:52Z", "2026-12-14T04:02:36Z",
                   "2026-12-14T06:55:57Z"):
        assert needle in STUDY_TEXT, needle


def test_wave_arithmetic_recomputed():
    a0 = _ts("2026-12-14T04:13:56Z")
    a1 = _ts("2026-12-14T04:14:52Z")
    span = (a1 - a0).total_seconds()
    assert span == 56
    assert round(span / 60, 2) == 0.93
    assert span > 9 * 5
    for n, mean, rate in ((21, 2.80, 0.375), (25, 2.33, 0.446),
                          (42, 1.37, 0.750), (48, 1.19, 0.857)):
        assert round(span / (n - 1), 2) == mean, n
        assert round(n / span, 3) == rate, n
        for needle in (f"{mean:.2f} s",):
            assert needle in STUDY_TEXT, needle
    assert round(2170 / span) == 39
    for needle in ("56 s", "0.93", "NOT STATED", "NOT ESTIMABLE"):
        assert needle in STUDY_TEXT, needle


def test_git_proxy_numbers_in_study():
    for needle in ("n=76", "70 non-Feed", "0", "1609 s", "1960 s",
                   "median 7.5 s", "median 10.0 s", "88.4%"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_do_first_named():
    assert "DO THIS FIRST" in STUDY_TEXT
    assert "quote duration as endpoints + clock ratios" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md per allocation above (only changed file for your row).\n") == ["One"]
    assert files_of("## FILES\n- git20 claim-wave-duration: duration/shape of the 04:13:56-04:14:52Z claim wave.\n") == ["git20"]
    assert files_of("## FILES\n- studies/git20-claim-wave-duration-1214.md (new)\n") == [
        "studies/git20-claim-wave-duration-1214.md"]


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
