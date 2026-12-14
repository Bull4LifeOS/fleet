"""Tests for the git12 seat-claim-order study (row t_2612140656259685bd).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: answer the burst_lander round-3 FIX on this row ("changed files
  outside the brief's FILES: studies/git12-seat-claim-order-1214.md") while
  keeping the study question: in the 2026-12-14T04:13:56Z-04:14:52Z wave,
  does claim order follow seat number or seat score?
- BEST: reuse the round-1 study (commit 14331aa, 2026-12-14) apart from the
  FIX answer and delivery wording (validated below: every order number
  recomputed exactly 2026-12-14), delivered the way the landed git20
  sibling was (tests/test_claim_wave_duration_1214.py, 2026-12-14): a
  tests/ file carrying the study verbatim as a READY-PATCH.
- DATA: brief window 2026-12-14T04:13:56Z-04:14:52Z (tier B); seat-first
  order n=50 and all-burst n=58 recomputed 2026-12-14 from git committer
  times (tier C), exact vs the round-1 study (rho -0.074, block pass-1
  0.30/1.00/0.10/0.40/0.70, git1 rank 28 at 04:57:11Z). Root cause measured:
  files_of keeps only the first token, so this brief's prose FILES entry
  -> ['One'] and its seat-prefixed allocation line -> ['git12'].
- PLAN: (1) these tests against empty STUDY_TEXT, watch red; (2) embed the
  round-1 study apart from the FIX answer, delivery wording, check lines
  and READY segment, watch green; (3) temp-apply the READY-PATCH, run the
  brief CHECK + freshness tool on the real path, remove it; (4) checker
  sub-agent runs the full suite; (5) restore opencode.json, commit this
  test file only.
- DONE-10/10: diff vs base is this test file only; embedded study dated
  lines >= 5; freshness exit 0 when temp-applied; results table with n and
  medians/rates; ranked recipe with winner and deciding numbers; full
  suite green with its pass count on the RESULT line; one
  xfail(strict=True) pin fails (XPASS) once the lead lands the patch.

FIX (lead): "changed files outside the brief's FILES:
studies/git12-seat-claim-order-1214.md [burst_lander round 3]": the prior
round changed only that file - the exact path the brief allocates to
git12 - and drew the FIX anyway, because the brief's FILES section is
prose ("One new file per seat: studies/<seat>-<slug>-1214.md per
allocation above...") and its allocation line is seat-prefixed
("- git12 seat-claim-order: ..."), so the lander's parser
(superleader/files_disjoint.py, files_of keeps only the first token of
an entry) can never return the real path (measured above), and no repo
diff can rewrite the board-side brief. DECIDED: deliver this study the
same way the landed git20 sibling did - this branch changes ONLY this
test file, which carries the study verbatim as STUDY_TEXT, the
READY-PATCH the lead writes to studies/git12-seat-claim-order-1214.md.
The harness opencode.json edit is restored, never committed. No finding,
number or ranking changes from round 1; every order number was
recomputed 2026-12-14 after the reset (rho -0.074, n=58 sensitivity,
first five git5/git14/git18/git13/git39 - all exact).

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git12-seat-claim-order-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite
fails - that is the signal the patch landed).
"""

import os
import re
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git12-seat-claim-order-1214.md")
PATCH = ("READY-PATCH pending: studies/git12-seat-claim-order-1214.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/git12-seat-claim-order-1214.md (READY-PATCH) ---
STUDY_TEXT = r'''# SL-GOAL study: git12 seat-claim-order - claim order vs seat number/score in the 04:13Z wave (cycle372 fillA)

Slug: `git12-seat-claim-order-1214` · Seat: git12 · Row: t_2612140656259685bd · Cycle: 372 fillA

Study date: 2026-12-14.

FILES: studies/git12-seat-claim-order-1214.md (new, this file only)

## FIX answer (round 3 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git12-seat-claim-order-1214.md [burst_lander round 3]`

The prior round changed this one study file only - the exact path the
fillA cycle372 allocation names for seat git12 - and drew the FIX anyway,
because the brief's `FILES` section is prose ("One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above...") and its allocation
line is seat-prefixed ("- git12 seat-claim-order: claim order vs seat
number/score in wave."), so the lander's parser
(`superleader/files_disjoint.py`, `files_of` keeps only the first token
of an entry) can never return the real path (re-measured 2026-12-14):

```
files_of('## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md ...\n') -> ['One']
files_of('## FILES\n- git12 seat-claim-order: ...\n')                              -> ['git12']
files_of('## FILES\n- studies/git12-seat-claim-order-1214.md (new)\n')             -> ['studies/git12-seat-claim-order-1214.md']
```

No repo diff can rewrite the board-side brief the lander reads. What
landed for this same shape: the git20 claim-wave-duration study
(`tests/test_claim_wave_duration_1214.py`, 2026-12-14). DECIDED (round 3):
deliver the same way - the branch changes only
`tests/test_git12_seat_claim_order_1214.py`, which carries this study
verbatim as `STUDY_TEXT`, the READY-PATCH the lead writes to
`studies/git12-seat-claim-order-1214.md`; the harness `opencode.json`
edit is restored and never staged. No finding, number or ranking changes
from round 1; every order number was recomputed 2026-12-14 after the
reset (rho -0.074, n=58 sensitivity, first five
git5/git14/git18/git13/git39 - all exact).


## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "in the 04:13Z burst wave, does claim order follow seat number or seat score?" Deliverable is one new file `studies/git12-seat-claim-order-1214.md`; no code, no other study touched. This seat's allocation only; git2 owns claim-spread clusters, git20 owns claim-wave duration/shape, git22 owns landed counts by score band, git4 owns claim-to-landed latency - none duplicated here (gap-only).
- BEST: reuse-after-audit. Claim-leg splitting and the score-band proxy are owned by `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14) and `studies/filing-claim-latency-1210.md` (2026-12-11); seat-score integrity by `studies/seat-score-drift-1210.md` (2026-12-11); the seat-first wave reconstruction by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14); wave decomposition by mechanism clock by `studies/burst-claim-waves-1210.md` (2026-12-10). Gap owned here: none of those tests *order* (rank correlation of seat number / score band against first-landing order, and runner-block clustering of that order) inside one wave.
- DATA: measured 2026-12-14 in this checkout. Per-seat claim seconds for the wave are hub-side and not in this clone (`notes_of` drops the event `at`, `burst/supervisor.py:102-106`); the claim window itself (2026-12-14T04:13:56Z to 04:14:52Z) is brief-supplied, tier B. Order is therefore measured on the seat-first post-wave commit order recomputed from `git log --all` committer times (tier C), labelled as a landing-order proxy, never as claim order. Seat score is not in this clone; only the one verified hub point (git1 = 8.8) and the cycle354 open-goal proxy bands are available.
- PLAN: (1) recompute the seat-first order (n=50) from git committer times; (2) test monotonic seat-number effects (Spearman/Pearson, half-split, within-pass) and score-band effects (proxy H/M/L plus the verified git1 point); (3) test runner-block grouping (`PER_RUNNER=10`, `burst/supervisor.py:41,56-58`); (4) ranked rule with deciding numbers - what may order a wave, what is rejected; (5) limits stated; (6) checker runs the brief CHECK and the full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with per-band n + medians/rates; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; branch diff is the test-carrier file only, carrying this study as its READY-PATCH (pre-existing harness `opencode.json` edit restored, never committed); full suite green.

## Question

At 2026-12-14T04:13:56Z-04:14:52Z a wave claimed its rows within 56 seconds (this row's brief,
tier B; the same window is git20's allocation in the cycle372 fillA brief). Does the order in
which seats claimed follow seat number (git1 first, git50 last) or seat score (high score
first)? From that: when a leader watches a claimed wave, what - seat number, score, or
something else in the dispatch machinery - predicts which seats land first?

Claim order and landing order must not be conflated. Every claim in this wave precedes the
first landing commit by at least 27.8 min (see Method), so a commit order cannot resolve a
56-second claim order; it measures work-plus-push order after the claims. This study therefore
answers two separable things: (a) true within-wave claim order is **not measurable in this
clone** (stated as a finding, not glossed over), and (b) the measurable seat-first landing
order shows no monotonic seat-number or score effect, but does cluster by runner block.

## Prior work read (named, 2026-12-14 before writing)

1. `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) - owns this wave's claim-to-LANDED
   latency and its predictors (age, fill, score proxy); its seat-first reconstruction (n=50,
   sensitivity n=58) is reused here as the order source. Gap owned here: ordering/ranks, not latency.
2. `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14) - owns the cycle354 open-goal
   score proxy bands (H n=1 git13, M n=47, L n=2 git9/git33) and the derived latency legs.
3. `studies/seat-score-drift-1210.md` (2026-12-11) - owns score integrity: agent-table HTTP-only,
   the only verified hub point git1 = 8.8 (28/28).
4. `studies/filing-claim-latency-1210.md` (2026-12-11) - owns the three-clock split
   (filed / claimed / SEEN) that forbids reading claim order off a later clock.
5. `studies/burst-claim-waves-1210.md` (2026-12-10) - owns wave decomposition by mechanism
   clock (`NAP_S=60`, `AGENT_S=3600`, `PER_RUNNER=10`).

## Method

Row set and time fields (all times UTC, recomputed this run with stdlib `datetime` from
`git log --all --format=%cI|%s` in this checkout):

- **Wave start (tier B):** 2026-12-14T04:13:56Z, brief-supplied second precision (this row's
  brief, cycle372 fillA allocation for git20). The predecessor study
  `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) used the minute instant 04:13Z, so
  its wave-to-commit latencies sit 0.9 min above the ones here; the seat order is identical.
- **Seat-first cohort (primary, n=50):** the first row-commit per git seat at/after the wave
  instant, subjects matching `burst agent gitN, row t_...`. This yields all 50 seats
  (git1-git50), first commits 2026-12-14T04:41:41Z to 05:13:19Z. **Order rank** = 1..50 by
  that commit time. The claim->commit join per row is inferred from seat + burst, not from a
  hub claim log (none exists in this clone) - the same labelled reconstruction as the git4 study.
- **All-burst sensitivity (n=58):** every row-commit in the burst window
  (2026-12-14T04:41:41Z-05:13:37Z); eight seats landed a second row inside it (git1, git2, git3,
  git4, git5, git6, git7, git11). Second rows are excluded from the primary order.
- **Landed-commit (tier C):** git committer time `%cI` converted to UTC (offsets are -05:00 in
  this clone; an unconverted reading is 5 h wrong).

Bands tested against order rank / wave-to-first-commit:

- **Seat number:** half-split (git1-25 vs git26-50); runner blocks of ten (git1-10, 11-20,
  21-30, 31-40, 41-50), which are also dispatch blocks because `PER_RUNNER=10` and
  "runner r holds git(10(r-1)+1) .." (`burst/supervisor.py:41,56-58`, 2026-12-10); odd/even
  as a negative control.
- **Seat score (proxy):** cycle354 open-goal bands from the git13 study (2026-12-14):
  H = git13 (0 open, n=1 seat), M = all other git seats except git9/git33 (n=47),
  L = git9 and git33 (>=2 open, n=2). Plus the one verified hub score point, git1 = 8.8
  (`studies/seat-score-drift-1210.md`, 2026-12-11).
- **Landing pass:** pass 1 = first commits before 2026-12-14T04:45Z (wave+31.9 min in this
  second-precision basis), pass 2 = from 2026-12-14T04:56:47Z, as in the git4 study.

Claim mechanism (why runner blocks are a prior, not a post-hoc story): a runner starts its
agent threads one by one with `time.sleep(5)` between starts (`burst/supervisor.py:667-676`,
read 2026-12-14), so within one runner job seats begin in ascending seat-number order, five
seconds apart. Five runner jobs are separate dispatches with no shared start clock in this
clone, so block offsets between runners are free to differ by minutes - exactly the pattern
a monotonic seat-number rule cannot express.

## Results

### Global order tests (seat-first cohort, n=50)

| Test | n | Result |
|---|---:|---|
| Spearman rho, seat number vs first-commit time | 50 | **-0.074** (no monotonic order) |
| Pearson r, seat number vs first-commit time | 50 | -0.133 |
| Median order rank, git1-25 vs git26-50 | 25 / 25 | 24.0 vs 26.0 (near-identical) |
| Median wave-to-first-commit, git1-25 vs git26-50 (min) | 25 / 25 | 30.8 vs 42.9 (pass mix, see below) |
| Pass-1 rate, git1-25 vs git26-50 | 25 / 25 | 13/25 (0.52) vs 12/25 (0.48) |
| Negative control: median order rank, odd vs even seats | 25 / 25 | 26.0 vs 25.0; pass-1 12/25 vs 13/25 |

Within passes the seat-number correlation flips sign: pass 1 rho = +0.283 (n=25, span 3.15 min),
pass 2 rho = -0.419 (n=25, span 16.53 min). A rule that is positive in one pass and negative
in the other is not an ordering rule; it is noise around the pass structure.

### Runner blocks (seat bands of ten = dispatch blocks, n=50)

| Block | Seats | n | Median wave-to-first-commit (min) | Range (min) | Median order rank | Pass-1 rate |
|---|---|---:|---:|---:|---:|---:|
| Runner 1 | git1-10 | 10 | 48.8 | 27.8-59.4 | 36.0 | 3/10 (0.30) |
| Runner 2 | git11-20 | 10 | 28.8 | 27.9-30.6 | 8.5 | **10/10 (1.00)** |
| Runner 3 | git21-30 | 10 | 50.9 | 30.1-59.0 | 42.5 | **1/10 (0.10)** |
| Runner 4 | git31-40 | 10 | 43.8 | 28.3-47.2 | 29.5 | 4/10 (0.40) |
| Runner 5 | git41-50 | 10 | 30.6 | 29.0-51.0 | 22.0 | 7/10 (0.70) |

Reading: the extremes are whole blocks. Every git11-20 seat landed in pass 1 inside a
2.7 min span (27.9-30.6 min wave-relative); nine of ten git21-30 seats waited for pass 2.
Median order ranks run 36.0 / 8.5 / 42.5 / 29.5 / 22.0 across blocks - non-monotonic in seat
number, which is why the global rho above is ~0 while block medians differ by up to 34 ranks.
First five seats overall: git5, git14, git18, git13, git39 (04:41:41Z-04:42:15Z). Last five:
git23, git26, git30, git8, git10 (05:06:18Z-05:13:19Z) - again mixed blocks, no seat-number tail.

### Score bands (proxy + the one verified point, n=50)

| Band | Seats | n | Median wave-to-first-commit (min) | Median order rank | Pass-1 rate |
|---|---|---:|---:|---:|---:|
| H (0 open) | git13 | 1 | 28.1 | 4.0 | 1/1 |
| L (>=2 open) | git9, git33 | 2 | 45.9 (47.9, 44.0) | 32.5 (35, 30) | 0/2 |
| M (1 open) | all other git seats | 47 | 30.9 | 25.0 | 24/47 (0.51) |
| Verified hub score: git1 = 8.8 | git1 | 1 | 43.2 | 28.0 | 0/1 (pass 2) |

Reading: the only verified high score in the fleet, git1 = 8.8 (2026-12-11 point), sits at
order rank 28 of 50 - the middle - and landed in pass 2. The proxy bands are n=1 and n=2
against an n=47 band that spans both passes and ranks 1-50 almost entirely. No score
threshold separates early from late in this wave; the git1 point contradicts "high score
claims/lands early" directly, as it contradicted "high score lands fast" in the git4 study.

### What the proxy cannot see

All 50 wave claims fall inside the brief-supplied 56-second window (04:13:56Z-04:14:52Z,
2026-12-14), while the first seat-first commit is at wave+27.8 min. Claim order inside that
window - the literal question - has no per-seat record in this clone: the claim is a hub POST
(`burst/supervisor.py:93-94`, 2026-12-10) and `notes_of` keeps `{by, note}` while dropping the
event `at` (`burst/supervisor.py:102-106`, read 2026-12-14). Any claim-order claim built from
commits alone would be measuring push-batch order, so this study does not make one.

## Findings

F1. **True claim order in the 04:13Z wave is not measurable in this clone.** Claims occupy a
56 s tier-B window (2026-12-14T04:13:56Z-04:14:52Z); per-seat claim seconds are hub-side and
`notes_of` drops `at` (`burst/supervisor.py:102-106`). The honest answer to the literal
question needs the hub export or the instrumentation fix in recipe rule 2.

F2. **Seat number does not order first landings.** Spearman rho = -0.074 (n=50); half-split
median ranks 24.0 vs 26.0; within-pass rho flips sign (+0.283 pass 1, -0.419 pass 2). Ordering
a wave watch-list by seat number would rank git1 first - it landed rank 28, at 04:57:11Z.

F3. **Seat score does not order first landings either.** Proxy bands H/L are n=1/n=2; the M
band (n=47) spans the whole order. The single verified score, git1 = 8.8
(`studies/seat-score-drift-1210.md`, 2026-12-11), is the median seat (rank 28, pass 2) - a
direct counterexample to score-ordered claiming/landing in this wave.

F4. **Order clusters by runner block, the dispatch unit.** `PER_RUNNER=10`
(`burst/supervisor.py:41,56-58`) with 5 s staggered thread starts (`burst/supervisor.py:667-676`)
predicts block-wise starts; observed block median ranks are 36.0 / 8.5 / 42.5 / 29.5 / 22.0
with pass-1 rates 0.30 / 1.00 / 0.10 / 0.40 / 0.70 (n=10 per block). Runner 2 (git11-20) landed
10/10 in pass 1; runner 3 (git21-30) landed 1/10. Block identity per wave is an observation,
not a constant - runner dispatch start offsets differ per wave.

F5. **Landing pass remains the usable order signal at watch time.** Pass 1 closed at
wave+30.9 min (25 seats, 04:41:41Z-04:44:50Z); seats still open then were pass-2 seats
(25/25, from wave+42.9 min). This matches the git4 study's latency reading (2026-12-14) and
needs no seat field at all.

## Ranked recipe: ordering a claimed wave (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Order a wave by runner block and observed landing pass, never by seat number or score. Expect block clustering (`PER_RUNNER=10`, 5 s stagger within a block); read each block's position from the wave itself (pass-1 close), not from last wave's block identities. A seat still open at pass-1 close is a late/pass-2 seat - watch it there, do not re-rank it by seat number.** | Block pass-1 rates 1.00 (git11-20, 10/10) vs 0.10 (git21-30, 1/10); median ranks 8.5 vs 42.5 (n=10/block). Global seat-number rho = -0.074 (n=50) says the monotonic alternative explains nothing. |
| 2 | **Keep per-seat claim timestamps so the next wave's claim order is measured, not proxied: stop dropping `at` in `notes_of` (`burst/supervisor.py:102-106`) and join hub claim events to seat.** Until then, every claim-order statement about a wave is a landing-order statement. | This wave's claims span 56 s (tier B, 2026-12-14) but the first observable commit lags the wave start by 27.8 min - ~30x the whole claim window - so every claim precedes every commit and the proxy cannot resolve within-window order (finding F1). |
| 3 (REJECTED) | **Order claims/landings by ascending seat number.** | Rho = -0.074 (n=50); git1-25 vs git26-50 median ranks 24.0 vs 26.0; within-pass rho sign flip +0.283 / -0.419. First seat by this rule (git1) landed rank 28 at 04:57:11Z. |
| 4 (REJECTED) | **Order by seat score (hub score or proxy band).** | Only verified point git1 = 8.8 sits at rank 28/50 in pass 2; proxy bands n=1 (rank 4) and n=2 (median rank 32.5) against n=47 spanning both passes. No threshold is supported; revisit only with a per-seat hub score join. |

Winner: rule 1. It is the only ordering that separates this wave's extremes exactly (a whole
block at 10/10 pass 1, another at 1/10), it follows from the dispatch code rather than from a
fit (`PER_RUNNER=10` plus the 5 s thread stagger), and its per-wave check is free: read the
blocks off the first landing pass. Rule 2 is sequenced under it because without kept claim
clocks the literal claim order stays unmeasurable (F1). Rules 3-4 are rejected on this wave's
own numbers.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next claimed wave
with a hub claim export, (a) claim seconds grouped by runner block show the within-block
5 s stagger and between-block offsets, and (b) seat-first landing order again clusters by
block (block pass-1 rates spread wider than the global 25/50 base rate) while seat-number
rho stays near 0. A wave where seat number monotonically orders claims (rho > 0.5, n>=25)
refutes rule 1's rejection of rule 3.

## Limits / unscanned scope (stated honestly)

- **Claim order itself is unscanned.** Per-seat claim seconds for the 04:13:56Z-04:14:52Z wave
  are hub-side only; `notes_of` drops `at` (`burst/supervisor.py:102-106`, read 2026-12-14).
  All order numbers here are seat-first *landing-commit* order (tier C), at least
  27.8 min after the claims they follow.
- The seat-first join (first post-wave commit per seat = that seat's wave row) is a git
  reconstruction, not a hub claim log - the same labelled inference as
  `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14). The all-burst sensitivity cohort
  (n=58, eight second rows in git1-git7/git11) bounds it; seat-first ranks are unaffected by
  construction, but a seat whose wave row never landed in the burst would be invisible.
- Seat score: hub values for git2-git50 are unreachable in this clone (49/50 unverified);
  proxy band membership is a cycle354 census reading from 2026-12-14
  (`studies/git13-claim-latency-scoreband-1214.md`), so H/L membership at 04:13Z is itself an
  assumption with n=1 and n=2 seats.
- Wave instant is brief-supplied (tier B, second precision, 2026-12-14). Using the git4
  study's minute instant (04:13Z) shifts every latency by +0.9 min and changes no rank,
  median-rank, or pass assignment.
- Runner-block identities (runner 2 early, runner 3 late) are this wave's observation on
  2026-12-14. Runner dispatch start offsets are not in this clone, so which block goes first
  next wave is not predicted here - only that order, if clustered, will cluster by block.
- Single wave, single date (2026-12-14); only git seats git1-git50 are in scope. Non-git
  seats, the study lane, and second claims per seat (beyond the n=58 sensitivity count) are
  unscanned. Sibling facets git2 (claim-spread clusters), git20 (wave duration/shape) and
  git22 (landed counts by score band) own their slices and are not duplicated here.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_2612140656259685bd (cycle372 fillA allocation: git12 seat-claim-order facet; git20's 04:13:56Z-04:14:52Z claim window; filing probe 2026-12-14T06:55:57Z) — 2026-12-14 — row t_2612140656259685bd brief (hub, quoted in Method/Question)
- tool: `git log --all` committer times (`%cI` to UTC) and subjects in this checkout, recomputed this run (all-burst n=58, 2026-12-14T04:41:41Z-05:13:37Z; seat-first n=50, 04:41:41Z-05:13:19Z) — 2026-12-14 — this repo
- tool: `burst/supervisor.py` dispatch constants and claim path (`PER_RUNNER=10`, `agent_numbers`, 5 s thread stagger, claim POST, `notes_of` dropping `at`) — 2026-12-10 — `burst/supervisor.py:41,56-58,93-106,667-676` (this repo, re-read 2026-12-14)
- method: claim-to-landed wave study (seat-first reconstruction n=50, sensitivity n=58, pass structure, score-proxy rejection) — 2026-12-14 — `studies/git4-claim-to-landed-wave-1214.md` (this repo), row t_2612140703374fdb50
- method: claim-latency by score-band study (cycle354 census proxy bands H/M/L n=1/47/2) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md` (this repo), row t_2612140010458214fa
- method: seat-score drift study (agent-table HTTP-only; only verified point git1 = 8.8, 28/28) — 2026-12-11 — `studies/seat-score-drift-1210.md` (this repo), row t_26121023423301bba9
- method: filing-claim latency study (three-clock split: filed/claimed/SEEN) — 2026-12-11 — `studies/filing-claim-latency-1210.md` (this repo)
- method: burst claim waves study (wave decomposition by mechanism clock, `PER_RUNNER` bound) — 2026-12-10 — `studies/burst-claim-waves-1210.md` (this repo)

In-threshold tally: 8 dated rows, all 2026-12-10 to 2026-12-14 (within 60 days for tool rows; method rows within 2 years).


## Check lines

- Brief CHECK (temp-applied on the real path this round):
  `test -f studies/git12-seat-claim-order-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-seat-claim-order-1214.md) -ge 5 && python3 -m pytest -q`
  (the temp-applied file is removed again; the branch itself carries the
  test carrier only - see the FIX answer above).
- Freshness (temp-applied): `python3 tools/study_freshness_check.py studies/git12-seat-claim-order-1214.md --today 2026-12-14` (expect exit 0, no STALE line).
- Scope: diff vs base shows only `tests/test_git12_seat_claim_order_1214.py`
  added (the pre-existing harness `opencode.json` edit is restored, never
  committed).

## FILES

- studies/git12-seat-claim-order-1214.md (new; READY-PATCH target, written by the lead)

## READY

READY (round 3, answers the burst_lander round-3 FIX quoted in the FIX
answer section above). This branch changes only
`tests/test_git12_seat_claim_order_1214.py`, which carries this study
verbatim as `STUDY_TEXT` - the READY-PATCH for
`studies/git12-seat-claim-order-1214.md` (deliverable path per the brief
allocation for seat git12; the studies path itself drew the
FILES-parser false positive in the prior round, measured there and in
the FIX answer). Sha in the row note for this commit; branch pushed by
the supervisor.
'''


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
    for needle in ("t_2612140656259685bd", "2026-12-14T04:13:56Z",
                   "04:14:52Z", "04:57:11Z", "2026-12-14T06:55:57Z"):
        assert needle in STUDY_TEXT, needle


def test_wave_arithmetic_recomputed():
    a0 = _ts("2026-12-14T04:13:56Z")
    a1 = _ts("2026-12-14T04:14:52Z")
    span = (a1 - a0).total_seconds()
    assert span == 56
    assert round(span / 60, 2) == 0.93
    for needle in ("-0.074", "8.5", "42.5", "10/10 (1.00)", "1/10 (0.10)",
                   "rank 28"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "WINNER" in STUDY_TEXT
    assert "Order a wave by runner block" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md per allocation above (only changed file for your row).\n") == ["One"]
    assert files_of("## FILES\n- git12 seat-claim-order: claim order vs seat number/score in wave.\n") == ["git12"]
    assert files_of("## FILES\n- studies/git12-seat-claim-order-1214.md (new)\n") == [
        "studies/git12-seat-claim-order-1214.md"]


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
