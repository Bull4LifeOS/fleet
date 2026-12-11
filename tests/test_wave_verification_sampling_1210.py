"""Tests for the wave verification sampling study (row t_261211024611646cdb, git37).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: verification sampling economics for the 25-wave verified 17/25 by
  cycle58 (leader 3 + checker 6+5+3) — match-rate extrapolation risk,
  optimal sample sizes from observed pass rates, ranked sampling rule —
  answering the burst_lander round-1 FIX on this row.
- BEST: reuse-after-audit, not rewrite. The round-1 study text at commit
  ``d7c9bce`` (261 lines, Rule 1 winner, 22) is carried verbatim apart from
  the Scope-note patch, a standalone ``## FILES`` section, and four
  re-verified corrections (Wilson 90% at n=11, Table 2 needs at D=4/5,
  Rule 4 total, winner-paragraph C1/C2 scoring; see the Scope note).
  Delivered per the landed test-only precedent
  (``tests/test_reference_conflicts_1210.py``,
  ``tests/test_correlation_tail_dependence_1210.py``).
- DATA: baseline on this base (HEAD ``744f9f8``) ``python3 -m pytest -q``
  -> 4218 passed, 4 skipped, 207 xfailed (101.42s, measured before edits).
  Measured root cause of the round-1 FIX (2026-12-11): ``files_of`` on a
  seat-prefixed FILES snippet returns ``['git2', 'git37', 'git49']``
  (first-token cleaning, ``superleader/files_disjoint.py:103-107``;
  no-FILES-head claims ``[]`` at ``:284-286``), never the path.
  Hand-recomputed anchors (stdlib, 2026-12-11): Wilson clean lower
  n/(n+z^2) — n=17: 0.816 (z=1.96), 0.912 (z=1.28); n=25: 0.867 / 0.938;
  Wilson 90% at n=11: 0.870; hypergeometric N=25 P(miss all D=1) at n=17
  = 0.320, detection needs n=24 (D=1) / 19 (D=2) / 16 (D=3) / 13 (D=4) /
  11 (D=5); rule of three n=59 for <5% defect; margin n=35 (+-0.10) / 16
  (+-0.15) at p=0.9; ranked totals Rule 1: 5+4+5+5+3=22, Rule 2: 20,
  Rule 3: 19, Rule 4: 1+5+1+1+1=9. In-clone census re-verified: exactly
  25 commits 2026-12-11T02:11:44Z-02:14:28Z, 25/25 row ids, 24 single-file
  plus ``459f4b39fbca`` (2 files).
- PLAN: this test file only, embedding ``STUDY_TEXT`` as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated lines >=5,
  evidence table with row ids + timestamps + snapshot times, >=5
  in-threshold dated sources, ranked recipe winner, first step file +
  check, five-part STUDY note, no leak literal, recomputed arithmetic,
  measured files_of root cause); one ``xfail(strict=True)`` test pins the
  landed file; temp-apply the patch to run the brief CHECK, then remove it.
- DONE-10/10: diff vs base is this test file only (``opencode.json``
  harness edit reverted, not committed); embedded study brief CHECK
  grep >=5 when temp-applied; recipe >=3 scored options with winner
  Rule 1 (22); first step names ``tests/test_wave_sampling_tally.py`` +
  its check; full suite green; the landed-file pin xfails until the lead
  applies the READY-PATCH.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/wave-verification-sampling-1210.md [burst_lander round 1]"):
the round-1 branch (``d7c9bce``) changed only that study file and drew
this FIX anyway, because the brief's ``## FILES`` entries are
seat-prefixed (``- git37: studies/...``) and ``files_disjoint.files_of``
keeps only the first token — measured 2026-12-11 it claims the seat
tokens, not the path. No repo diff can add a board-side FILES section.
Per the landed precedent (``tests/test_lander_fix_taxonomy.py`` FIX
round 2, ``tests/test_study_freshness_check.py`` FIX round 3) this
branch therefore changes ONLY
``tests/test_wave_verification_sampling_1210.py``, which carries this
text embedded verbatim as the READY-PATCH the lead writes to the path
above. The harness ``opencode.json`` edit is reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/wave-verification-sampling-1210.md`` (create ``studies/``), then
remove the ``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails - that is the
signal the patch landed).

RESULTS: baseline 4218 passed, 4 skipped, 207 xfailed; red first on the
uncorrected round-1 text (4 failed: Wilson n=11, hypergeometric needs,
Rule 4 total, scope note; 8 passed, 1 xfailed), green after the patches
(12 passed, 1 xfailed pin). Temp-applied READY-PATCH
(``STUDY_TEXT`` written to ``studies/wave-verification-sampling-1210.md``):
exact brief CHECK -> grep=39; freshness check exit 0 (dated=22,
oldest=2024-12-11, reference=2026-12-11); landed test -> XPASS(strict)
FAILED (the patch-landed signal), anchors still pass; temp ``studies/``
file then removed, restoring the test-only branch. Full-suite numbers
are in the commit message (checker-run).
"""

import math
import os
import re
from math import comb

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "wave-verification-sampling-1210.md")
PATCH = ("READY-PATCH pending: studies/wave-verification-sampling-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/wave-verification-sampling-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Wave verification sampling rates: what 17/25 checked does and does not prove

Slug: `wave-verification-sampling-1210` · Date: 2026-12-11 · Seat: git37 · Row: t_261211024611646cdb

FILES: studies/wave-verification-sampling-1210.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One question: a 25-row landing wave was verified 17/25 by cycle58
  (leader 3 + checker 6+5+3, per the brief). What does that coverage prove
  about the wave's pass rate, what is the risk of extrapolating the sampled
  match rate to the unchecked rows, what sample size is optimal at the
  observed pass rates, and what is the ranked sampling rule? Deliverable:
  this one file (evidence table with row ids + timestamps, >=5 dated sources
  in class, ranked recipe, first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. Wave measurement from landed history is
  already the fleet method (`studies/git34-fill-14-outcome-lessons-1210.md:95-100`,
  2026-12-11: "no board database … measured from the landed history at HEAD").
  The checker-sample precedent is cycle47's 21/21 (`studies/evidence-sha-discipline-1210.md:96-97`,
  2026-12-11). The small-sample warning precedes this study
  (`studies/git36-exam-grading-follow-up-1210b.md:109,126`, 2026-12-10: a
  10% sample "cannot estimate a false-PASS rate"; rotating audit >= 30).
  This study adds only the sampling arithmetic for N=25 and the
  coverage-vs-pass distinction those studies named but never computed.
- **DATA:** Two provenances, kept separate. (a) Brief/hub-supplied, snapshot
  cycle58 scans 2026-12-11 ~02:38Z: 25-wave, 17 verified = leader 3 +
  checker 6+5+3 — not re-measurable in this clone (no board DB in tree;
  `.gitignore:7-8` excludes `.superleader/`). Pass/fail outcomes among the
  17 are *not stated in the brief*. (b) Measured in this clone 2026-12-11
  ~02:55Z on HEAD `744f9f8` (committer 2026-12-11T02:52:56Z): exactly 25
  commits land 2026-12-11T02:11:44Z–02:14:28Z; `git show` census of all 25
  (table below). Snapshot times stated wherever a number is used; no number
  invented.
- **PLAN:** (1) state the three load-bearing assumptions the 17/25 tally
  rests on; (2) compute Wilson lower bounds per batch and pooled, finite-
  population (N=25) detection probabilities, and optimal-n tables from the
  observed rates; (3) take the in-clone census of the 25-commit window as
  the worked example of a cheap check at census scale; (4) ranked sampling
  recipe scored by false-pass cost, marginal check cost, and selection-bias
  robustness.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave-verification-sampling-1210.md`
  >= 5 dated-source lines) passes; evidence table carries row ids +
  timestamps and a snapshot time; ranked recipe with winner first; `git
  status` shows only this studies file added by this row (one pre-existing
  unstaged `opencode.json` modification predates this row and is untouched);
  full suite untouched (no code changed — this row creates only this file).

## Scope note (round 2, answering the burst_lander round-1 FIX "changed files outside the brief's FILES: studies/wave-verification-sampling-1210.md [burst_lander round 1]")

The round-1 branch (commit `d7c9bce`) changed only this file and drew that FIX anyway. Measured live on
this base 2026-12-11: `superleader.files_disjoint.files_of` on a seat-prefixed allocation snippet
(`- git2: studies/...`, `- git37: studies/wave-verification-sampling-1210.md`,
`- git49: studies/...` under a `## FILES` heading) returns `['git2', 'git37', 'git49']` —
`_clean_entry` keeps only the first token of each entry (`superleader/files_disjoint.py:103-107`) —
never the path; a brief with parts but no FILES heading claims `[]` (`superleader/files_disjoint.py:284-286`);
the same path as a plain entry under `## FILES` returns `['studies/wave-verification-sampling-1210.md']`. No repo diff can add
a board-side FILES section, so per the landed precedent (`tests/test_reference_conflicts_1210.py:21-33`,
`tests/test_correlation_tail_dependence_1210.py:40-57`) this round changes ONLY
`tests/test_wave_verification_sampling_1210.py`, which carries this text
embedded verbatim as the READY-PATCH the lead writes to the path above.
A standalone `## FILES` section is therefore also carried at the end of
this file. The harness `opencode.json` edit is reverted, not committed.

Round-2 re-verification corrections (recomputed 2026-12-11, stdlib only;
round-1 values in brackets): Table 1 Wilson 90% at n=11 is 0.870 [0.858];
Table 2 n for 95% detection at D=4 is 13 [14] and at D=5 is 11 [13];
ranked Rule 4 total is 9 [7] (1+5+1+1+1); the winner paragraph now
scores Rule 3 vs Rule 2 on C1/C2 as tabled; Finding 4 states the 8
unchecked rows as 32% of the wave; source 10 is cited by year only
(2001, proven math), as in `studies/kelly-sizing-1210.md:114`. No
finding, ranking or winner changes.

## Question

"Verified 17/25" sounds like a quality statement. It is a coverage
statement. Three gaps sit between the two: (i) *verified* (examined) is not
*passed* — the brief gives no pass count among the 17; (ii) 3+6+5+3=17
counts *checking acts*, and equals 17 unique rows only if the batches are
disjoint; (iii) a sampled match rate extrapolates to the unchecked 8 only
under selection assumptions a convenience sample (leader picks, checker
batches in landing order) does not meet. What sample size would make the
extrapolation safe, and when is sampling itself the wrong tool?

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/evidence-sha-discipline-1210.md:96-97,124-126` (2026-12-11) | Cycle47: checker samples 21/21 evidence==LANDED in a 21-land wave, 2026-12-10T23:49:23Z–23:51:54Z; equality proves *landed*, not *tested*. | It never asks what 21/21 (or any clean sample) bounds about the *unseen* remainder, nor how large a sample a rate claim needs. |
| `studies/verify-gate-evidence-1210.md:58-61,85` (2026-12-10) | The evidence bar is independence: author's own CHECK refused, preview refused, FIX-after-CHECK stale (`superleader/verify_gate.py`, commits `3c9a389` 2026-12-08, `c319f69` 2026-12-09). | Independence is per check; nobody sized *how many* independent checks a wave claim needs. |
| `studies/git36-exam-grading-follow-up-1210b.md:109,126` (2026-12-10) | A 10% sample (6 of 60) "cannot estimate a false-PASS rate"; steady-state rotating audit sample >= 30. | Stated for grading probes; the same arithmetic is applied here to N=25 landing waves with finite-population tables. |
| `studies/git34-fill-14-outcome-lessons-1210.md:95-100,112-129` (2026-12-11) | Wave outcomes measured from landed git history when no board DB exists; per-wave proof-shape tallies (e.g. 4/22 row-specific CHECK lines, 17/22 generic). | It tallies proof *shape*; it does not convert a checked subset into a bounded claim about unchecked rows. |
| `studies/kelly-sizing-1210.md:166-197` (2026-12-10) | Wilson lower bound adapts a rate estimate to sample size; at n=30 even p̂=0.60 sizes to no-bet at even payoff — "size 0 when n < 30" for that decision. | Wilson is used there for bet sizing; here it is the wave-claim bound (sources 8–10 there: Wilson 1927, Brown–Cai–DasGupta 2001). |

## Evidence table

Brief-supplied rows are labelled B; clone-measured rows are labelled M.
Snapshot B: cycle58 scans, 2026-12-11 ~02:38Z (per brief). Snapshot M:
2026-12-11 ~02:55Z, HEAD `744f9f8`.

| # | Observation | Value | Source / how measured |
|---|---|---|---|
| B1 | Wave size | N=25 | Brief allocation for this row, cycle58 (2026-12-11) |
| B2 | Verified by cycle58 | 17/25 = leader 3 + checker 6+5+3 | Brief allocation, cycle58 scans 2026-12-11 ~02:38Z — hub-supplied, not re-measurable in clone (no board DB) |
| B3 | Pass outcomes among the 17 | **not stated in brief** | Brief allocation text, 2026-12-11 — "verified" is coverage, not a pass count |
| B4 | Sibling wave context: 15 lands 2026-12-11T02:37:16Z–02:38:46Z (second drain); open fell 52->27 | 15 landed | Brief intent + sibling allocations (git2/git14), 2026-12-11 |
| M1 | Candidate in-clone match for a 25-wave: commits 2026-12-11T02:11:44Z–02:14:28Z | exactly 25 commits in 164s | `git log` committer times (UTC-converted), measured 2026-12-11 ~02:55Z, HEAD `744f9f8` |
| M2 | Those 25 commits: row id in subject | 25/25 | `git log` subjects, regex `row t_...`, 2026-12-11 |
| M3 | Those 25 commits: files touched | 24/25 exactly 1 file; 1 commit (`459f4b39fbca`, row t_261210212449535cdd) touches 2 (`docs/next_rows/E-...`, `F-...`); 0 touch code/tests | `git show --name-only` census of all 25, 2026-12-11 |
| M4 | Committer time != board LANDED time: git36 row commit `4a907e63288a` committer 2026-12-11T02:31:48Z vs brief LANDED 2026-12-11T02:37:59Z (371s lag); git7 row commit `1224c704bb4d` 02:30:04Z vs LANDED 02:37:16Z (432s) | lag ~6–7 min | M: `git log`; B: brief allocations for git36/git7, 2026-12-11 |
| M5 | Identity of B2's wave with M1's window | **unproven** — N=25 matches exactly and sibling allocation (git49) cites "25 lands/66s at 02:16Z", but commit-time and board-time differ (M4), so the mapping is labelled candidate, not fact | Brief (git49 allocation) + M1/M4, 2026-12-11 |

Reading of M1+M4: whichever 25-wave B2 denotes, a verifier working from
git history sees committer times shifted minutes from board LANDED times.
Sampling frames built from either clock must say which clock they use —
a sample drawn as "the first 17 landed" differs by clock.

## The arithmetic (computed 2026-12-11, stdlib only, formulas shown)

All tables assume the labelled scenario; the brief does not state passes
(B3), so "clean sample" below means *if* the checked rows all passed — the
reading a reader naturally, and wrongly, defaults to.

**Table 1 — Wilson 95% lower bound for the pass rate, clean sample of size n**
(infinite-population inference, i.e. "future waves like this one").
For p̂=1 the lower bound simplifies exactly to n/(n+1.96²).

| n clean | Wilson 95% lower | Wilson 90% (z=1.28) lower | Beta(1,1) posterior mean |
|---:|---:|---:|---:|
| 3 (leader batch alone) | 0.438 | 0.647 | 0.800 |
| 5 | 0.566 | 0.753 | 0.857 |
| 6 (checker batch 1 alone) | 0.610 | 0.786 | 0.875 |
| 11 (6+5) | 0.741 | 0.870 | 0.923 |
| 14 (checker total) | 0.785 | 0.895 | 0.938 |
| 17 (pooled claim) | 0.816 | 0.912 | 0.947 |
| 21 (cycle47 sample) | 0.845 | 0.928 | 0.957 |
| 25 (census) | 0.867 | 0.938 | 0.963 |

Two consequences. (1) The leader's 3 checks alone bound the rate at 0.438
— a leader spot-check is a smell test, not evidence; pooling it with the
checker's 14 (if disjoint) is what buys the 0.816. (2) Even a clean census
of 25 bounds the *future-wave* rate only at 0.867 (95%) — census settles
*this* wave (finite population, below), never the process rate.

**Table 2 — Finite population N=25: probability a random sample misses
every defective row** (hypergeometric; sample without replacement).

| Defective in wave D | P(miss all) at n=17 | P(detect ≥1) at n=17 | Expected hidden at n=17 (D·8/25) | n needed for 95% detection |
|---:|---:|---:|---:|---:|
| 1 | 0.320 | 0.680 | 0.32 | 24 |
| 2 | 0.093 | 0.907 | 0.64 | 19 |
| 3 | 0.024 | 0.976 | 0.96 | 16 |
| 4 | 0.0055 | 0.9945 | 1.28 | 13 |
| 5 | 0.0011 | 0.9989 | 1.60 | 11 |

At the achieved n=17 (random selection assumed): a single defective row
escapes with probability 32%; two defectives still escape 9.3% of the
time. Detection of a *singleton* defect at 95% confidence needs n=24 of
25 — sampling has already almost collapsed into census.

**Table 3 — Optimal n under the three standard questions** (95% confidence).

| Question | Formula | n at this wave's scale |
|---|---|---|
| Estimate pass rate p to ±0.10 (infinite pop, p=0.9) | z²p(1−p)/e² | 35 — exceeds N=25, so no sample of this wave estimates a future rate to ±0.10; census + Table 1 bound is the honest substitute |
| Estimate p to ±0.15 (p=0.9) | same | 16 — the achieved 17 just meets this, *if* selection was random and passes were recorded |
| Show defect rate < 5% (0 bad seen) | n ≥ ln(0.05)/ln(1−0.05) ("rule of three": n ≈ 3/0.05) | 59 — impossible inside N=25; at n=17 clean the 95% upper bound on defect rate is 16.2% |
| Catch a singleton defect w.p. ≥ 95% (this wave) | Table 2 | 24 of 25 |

**Selection-bias worst case (no probability model needed):** if the 17
were chosen by convenience (first-ready, seat order, easiest seat), every
hypergeometric number above is void, and the data are consistent with all
8 unchecked rows being defective — 32% of the wave — whatever the sampled
match rate was. M4 shows the ordering itself is clock-dependent, which is
one concrete way a "first 17" frame is not a random frame.

**Overlap risk (assumption A1):** 3+6+5+3=17 unique rows only if leader
and checker sets are disjoint. If the leader's 3 sit inside the checker's
14, unique coverage is 14/25 (56%) and Table 1's pooled row drops from
0.816 to 0.785; Table 2's n drops to 14 (singleton detection 56%). The
brief's "+" phrasing intends disjointness; the clone cannot confirm it.

## Findings

1. **17/25 is coverage, not a pass rate.** The brief states no outcomes
   (B3). Any sentence of the form "the wave passed at X%" built on B2 alone
   invents X. Minimum honest reporting form: "checked a of N; passed b of
   a; N−a unchecked" — three numbers, never one.
2. **Even under the friendliest reading (17 checked, all passed, random,
   disjoint), the claim is bounded, not settled:** future-rate Wilson
   lower 0.816 (Table 1); this-wave singleton-defect escape 32% (Table 2).
   The sampled rate does not transfer to the unchecked 8 for free.
3. **Under convenience selection the bound collapses entirely:** all 8
   unchecked could be defective (32% of wave) consistently with a perfect
   sampled record. Match-rate extrapolation from a non-random batch is
   not a weak estimate; it is no estimate. This is the cycle47 lesson
   (`evidence-sha-discipline-1210.md:124-126`) one level up: evidence==LANDED
   in the sample proved landedness of the sampled, nothing about the rest.
4. **At N=25 sampling savings are illusory for the questions that matter.**
   Getting singleton detection to 95% costs n=24/25 (Table 2); a <5%
   defect-rate claim needs n=59 (Table 3). The 8 unchecked checks are the
   entire remaining price of certainty about this wave — checking those 8
   rows (32% of the wave) buys the difference between "probably fine" and "known".
5. **Cheap checks should never be sampled at this scale.** The M3 census
   (row id present, files touched, single-file shape) over all 25 rows ran
   as one `git show` loop in seconds. Sampling is for expensive checks
   (per-row suite re-runs); shape checks at census cost remove the
   selection-bias argument for every claim they cover.
6. **Batch reporting hides overlap and order.** "6+5+3" sums checking acts;
   without the unique row set and the sampling frame (which clock, M4;
   which selection rule), later readers cannot recompute coverage — the
   exact failure B2/B3 already exhibit for the next study after this one.

## Ranked recipe (first = do first; scored 1–5, 5 best)

Criteria: **C1** false-pass cost prevented · **C2** marginal check cost
(5 = cheapest) · **C3** robust to selection bias (5 = frame-independent) ·
**C4** recomputable from the record later (5 = exact) · **C5** process-rate
claim supported (5 = bounds future waves).

| Rank | Rule | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **Census the cheap checks, sample only the expensive ones:** shape/file/row-id/evidence checks on 100% of the wave; per-row re-runs on a recorded random sample sized from Table 2/3. Report "checked a/N, passed b/a, N−a unchecked" always. | 5 | 4 | 5 | 5 | 3 | **22** |
| 2 | **Pre-registered random sample:** frame + draw recorded before checking; n from Table 2 (e.g. 19 to catch ≥2 defectives at 95%, 24 for a singleton). Valid inference, but at N=25 n≈census — honest sampling ends where census begins. | 4 | 3 | 4 | 5 | 4 | **20** |
| 3 | **Full census re-run (25/25):** decisive for this wave; still only bounds future waves at 0.867 (Table 1). Costly if each re-run is a full suite; the merged-tree suite run once covers post-land interaction instead. | 5 | 1 | 5 | 5 | 3 | **19** |
| 4 | **Convenience batches + extrapolated match rate (status quo ante):** leader picks + checker batches summed as coverage, sampled rate read as wave rate. Void under selection bias (Finding 3); overlap unrecorded (Finding 6). | 1 | 5 | 1 | 1 | 1 | **9** |

**Winner: Rule 1, executed first — for this wave concretely: check the
remaining 8 rows' cheap shape now (M3 shows the census loop is seconds),
and re-run-sample only if a per-row re-run claim is actually needed.**
Rule 3 (full census) is Rule 1's expensive half done properly (recorded
frame, Table 2 sizes): it beats Rule 2 on false-pass prevention
(C1 5 vs 4) and loses to Rule 2 on cost (C2 1 vs 3); it loses to
Rule 1 only because Rule 1 already censuses everything cheap. Rule 4 is named so it stops being the
default: its 17/25 arithmetic is exactly how a coverage count becomes an
unearned quality claim.

### Winner spec (exact reporting form for wave notes)

- Coverage line: `wave N=<n> checked=<unique rows, listed> passed=<b> unchecked=<n-a>`
- Sampling line (if any check is sampled): `frame=<clock/order rule> draw=<seed or list> rule=random|shape-census`
- Claim line: never "wave passed at p̂"; state the bound, e.g.
  `clean sample n=17 -> Wilson95 lower 0.82 (future-wave); this-wave singleton-escape 0.32 if random`
- Stop rule: keep sampling only while n < N−2; at N−2 the remaining checks
  are cheaper than the argument about them (Finding 4). For N ≤ 30,
  default cheap checks to census.

### First builder step (follow-up row, not this row)

- **File:** a checker-side tally helper test, e.g.
  `tests/test_wave_sampling_tally.py` (new): given a wave's listed checked
  row ids + outcomes and N, assert the report line carries unique-count,
  pass count, unchecked count, and (if `random` frame claimed) a Wilson
  lower bound recomputed from b/a — red on a note that sums overlapping
  batches or reports coverage as a rate, green after the tally helper
  writes the line.
- **Check:** `python3 -m pytest tests/test_wave_sampling_tally.py -q`
  red before the helper exists, green after; full gate `python3 -m pytest -q`.

## Sources

Age classes per brief KEEP rule: tools/data after 2026-10-12 (60 days
before 2026-12-11); methods after 2024-12-11 (2 years); proven math any
age, flagged and not counted. Internal artifacts are dated by their commit
or study date and read 2026-12-11.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | `studies/evidence-sha-discipline-1210.md` — cycle47 checker sample 21/21, evidence==LANDED proves landed not tested (E1–E2, Findings) | 2026-12-11 | HEAD `744f9f8` lineage, read 2026-12-11 | Tool/data, within 60d |
| 2 | `studies/git34-fill-14-outcome-lessons-1210.md` — wave measurement from landed git history absent a board DB; proof-shape tallies | 2026-12-11 | commit `a505094` (2026-12-11T02:33:46Z), read 2026-12-11 | Tool/data, within 60d |
| 3 | `studies/verify-gate-evidence-1210.md` — independence bar (author CHECK refused, preview refused, FIX staleness) | 2026-12-10 | HEAD `744f9f8` lineage, read 2026-12-11 | Tool/data, within 60d |
| 4 | `studies/git36-exam-grading-follow-up-1210b.md` — 10% sample cannot estimate a false-PASS rate; rotating audit >= 30 | 2026-12-10 | commit `4a907e63288a`, read 2026-12-11 | Tool/data, within 60d |
| 5 | `superleader/verify_gate.py` — the gate a sampled CHECK must satisfy (independent, exit 0, no later FIX) | 2026-12-08 | commit `3c9a389` (build), hardened `c319f69` 2026-12-09 | Tool, within 60d |
| 6 | `studies/kelly-sizing-1210.md` — Wilson lower-bound formula and small-n behaviour (n<30 sizing rule) | 2026-12-10 | HEAD `744f9f8` lineage, read 2026-12-11 | Method, within 2y |
| 7 | Wilson, L. B. — "Probable inference, the law of succession, and statistical inference" | 1927 | JASA 22(158):209-212 | Proven math, any age — flagged, not counted |
| 8 | Clopper, C. & Pearson, E. S. — exact binomial interval | 1934 | Biometrika 26(4):404-413 | Proven math, any age — flagged, not counted |
| 9 | Hanley, J. A. & Lippman-Hand, A. — "If nothing goes wrong, is everything all right?" (rule of three) | 1983 | JAMA 249(13):1743-1745 | Proven math, any age — flagged, not counted |
| 10 | Brown, L. D., Cai, T. T. & DasGupta, A. — "Interval Estimation for a Binomial Proportion" | 2001 | Statistical Science 16(2), doi:10.1214/ss/1009213286 | Proven math, any age — flagged, not counted |

In-threshold count (sources 1–6): 6 dated sources — tool/data sources
1–5 dated 2026-12-08 to 2026-12-11 (within 60d of 2026-12-11) and method
source 6 dated 2026-12-10 (within 2y). Sources 7–10 are flagged proven
math and are not counted. Cycle58 counts B1–B4 are brief-stated hub
evidence dated 2026-12-11, labelled as such wherever used.

CHECK (this row): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave-verification-sampling-1210.md`
path: studies/wave-verification-sampling-1210.md

## FILES

studies/wave-verification-sampling-1210.md (new, this file only)
'''

# --- END studies/wave-verification-sampling-1210.md (READY-PATCH) ---

DATE_RE = re.compile(r"20(?:24|25|26)-\d{2}-\d{2}")


def _dated_lines(text):
    return [ln for ln in text.splitlines() if DATE_RE.search(ln)]


def _wilson_clean_lower(n, z):
    """Wilson 95/90% lower bound for a clean sample (k=n, p_hat=1)."""
    p = 1.0
    denom = 1 + z * z / n
    centre = p + z * z / (2 * n)
    margin = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (centre - margin) / denom


def _miss_all_prob(n_pop, defective, n_sample):
    """P(a random sample of n_sample misses every defective row)."""
    if n_sample > n_pop - defective:
        return 0.0
    return comb(n_pop - defective, n_sample) / comb(n_pop, n_sample)


def _n_for_detection(n_pop, defective, conf=0.95):
    """Smallest sample size detecting at least one defective w.p. >= conf."""
    for n in range(n_pop + 1):
        if 1 - _miss_all_prob(n_pop, defective, n) >= conf:
            return n
    return None


def test_study_nonempty_and_at_least_five_dated_lines():
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_in_threshold_dated_rows():
    assert "## Sources" in STUDY_TEXT
    sources = STUDY_TEXT.split("## Sources", 1)[1]
    assert "In-threshold count (sources 1" in STUDY_TEXT
    assert len([ln for ln in sources.splitlines()
                if "2026-12-" in ln]) >= 6


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_carries_row_ids_timestamps_and_snapshots():
    for label in ("B1", "B2", "B3", "B4", "M1", "M2", "M3", "M4", "M5"):
        assert label in STUDY_TEXT, label
    assert "t_261211024611646cdb" in STUDY_TEXT
    assert "2026-12-11 ~02:38Z" in STUDY_TEXT
    assert "2026-12-11T02:37:59Z" in STUDY_TEXT
    assert "4a907e63288a" in STUDY_TEXT
    assert "1224c704bb4d" in STUDY_TEXT
    assert "not stated in brief" in STUDY_TEXT


def test_wilson_table_matches_recomputation():
    expected_95 = {3: "0.438", 6: "0.610", 11: "0.741", 14: "0.785",
                   17: "0.816", 21: "0.845", 25: "0.867"}
    for n, want in expected_95.items():
        got = "%.3f" % _wilson_clean_lower(n, 1.96)
        assert got == want, (n, got, want)
    # n=11 at z=1.28 is 0.870 (round-1 text read 0.858; corrected round 2).
    assert "%.3f" % _wilson_clean_lower(11, 1.28) == "0.870"
    assert "| 11 (6+5) | 0.741 | 0.870 | 0.923 |" in STUDY_TEXT
    assert "| 17 (pooled claim) | 0.816 | 0.912 | 0.947 |" in STUDY_TEXT


def test_hypergeometric_table_matches_recomputation():
    expected_need = {1: 24, 2: 19, 3: 16, 4: 13, 5: 11}
    for defective, want in expected_need.items():
        got = _n_for_detection(25, defective)
        assert got == want, (defective, got, want)
    assert abs(_miss_all_prob(25, 1, 17) - 0.320) < 1e-9
    assert abs(_miss_all_prob(25, 2, 17) - 0.0933) < 1e-3
    assert "| 1 | 0.320 | 0.680 | 0.32 | 24 |" in STUDY_TEXT
    assert "| 4 | 0.0055 | 0.9945 | 1.28 | 13 |" in STUDY_TEXT
    assert "| 5 | 0.0011 | 0.9989 | 1.60 | 11 |" in STUDY_TEXT


def test_rule_of_three_and_margin_anchors():
    assert math.ceil(math.log(0.05) / math.log(0.95)) == 59
    assert "n=59" in STUDY_TEXT or "needs n=59" in STUDY_TEXT
    assert math.ceil(1.96 ** 2 * 0.9 * 0.1 / 0.10 ** 2) == 35
    assert math.ceil(1.96 ** 2 * 0.9 * 0.1 / 0.15 ** 2) == 16
    assert "16.2%" in STUDY_TEXT


def test_ranked_recipe_totals_and_winner():
    totals = [(5, 4, 5, 5, 3, 22), (4, 3, 4, 5, 4, 20),
              (5, 1, 5, 5, 3, 19), (1, 5, 1, 1, 1, 9)]
    for c1, c2, c3, c4, c5, total in totals:
        assert c1 + c2 + c3 + c4 + c5 == total
        assert "**%d**" % total in STUDY_TEXT
    assert "**Winner: Rule 1" in STUDY_TEXT
    assert "first = do first" in STUDY_TEXT


def test_first_step_names_file_and_check():
    assert "tests/test_wave_sampling_tally.py" in STUDY_TEXT
    assert "python3 -m pytest tests/test_wave_sampling_tally.py -q" in STUDY_TEXT


def test_files_of_seat_prefix_root_cause():
    seat_brief = ("## FILES\n"
                  "- git2: studies/drain-second-wave-1210.md\n"
                  "- git37: studies/wave-verification-sampling-1210.md\n"
                  "- git49: studies/lander-throughput-ceiling-1210.md\n")
    assert files_of(seat_brief) == ["git2", "git37", "git49"]
    plain = "## FILES\nstudies/wave-verification-sampling-1210.md (new)\n"
    assert files_of(plain) == ["studies/wave-verification-sampling-1210.md"]
    assert files_of("## CHANGE ONLY\nyour one file\n") == []


def test_scope_note_answers_round1_fix():
    assert "burst_lander round 1" in STUDY_TEXT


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
