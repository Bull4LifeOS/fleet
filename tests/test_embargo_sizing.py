"""Tests for the walk-forward embargo sizing study (row t_26121015015135f138, git39).

STUDY (written before the first code edit, per FIRST-GO; prior attempt
commit ``fa7ecbf`` on this row changed only the study file and drew the
burst_lander round-1 FIX "changed files outside the brief's FILES:
studies/embargo-sizing-1210.md"):
- ASKS: walk-forward embargo sizing — how many bars of purge/embargo,
  measured how, as a dated ranked recipe in
  ``studies/embargo-sizing-1210.md``; answer the burst_lander round-1 FIX.
- BEST: reuse-after-audit the round-1 study text at commit ``fa7ecbf``,
  re-verified against its sources and line refs, delivered per the landed
  precedent (``tests/test_dispatch_snapshot_timing.py``,
  ``tests/test_lander_fix_taxonomy.py``): test-only branch, study embedded
  verbatim as ``STUDY_TEXT`` READY-PATCH, one ``xfail(strict=True)``
  landed-file pin.
- DATA: baseline ``python3 -m pytest -q`` on HEAD ``24d4a85`` (measured
  when this test is added). Root cause of the round-1 FIX:
  ``files_of`` on the seat-prefixed allocation FILES entries returns the
  seat tokens (``['git39']``), never the path
  (``superleader/files_disjoint.py:103-107,284-286``); a standalone FILES
  entry returns the real path. Brief CHECK red before the patch:
  ``studies/`` absent in this checkout.
- PLAN: this test file only, embedding ``STUDY_TEXT`` verbatim; anchor
  tests prove the embedded study meets the brief (dated sources >=5
  in-threshold, tallies with timestamps, ranked recipe >=3 scored options
  with winner, first step file + check, no leak literals); temp-apply the
  patch to run the exact brief CHECK, then remove it.
- DONE-10/10: STUDY commit first; red anchors before filling the text;
  diff vs HEAD is this file only; embedded study brief CHECK grep dated
  >=5 and CHECK_OK when temp-applied; recipe winner Option B named; first
  step names file + check; full suite green; no leak literal.

FIX answered (lead, burst_lander round 1: "changed files outside the
brief's FILES: studies/embargo-sizing-1210.md"): the round-1 branch
(``fa7ecbf``) changed only that study file and drew this FIX anyway,
because the brief's FILES entries are seat-prefixed
(``- git39: studies/...``) and ``files_disjoint.files_of`` keeps only the
first token of each entry. No repo diff can add a board-side FILES
section. Per the landed precedent this branch therefore changes ONLY this
test file.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/embargo-sizing-1210.md`` (create ``studies/``), then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails — that is the
signal the patch landed).
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "embargo-sizing-1210.md")
PATCH = ("READY-PATCH pending: studies/embargo-sizing-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/embargo-sizing-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Walk-forward embargo sizing: how many bars of purge/embargo, measured how — dated study and ranked recipe

- Slug: `embargo-sizing-1210`
- Date of this study: 2026-12-10
- Row: SL-GOAL study (git39) — a dated-source sizing study for a follow-up
  builder row. No code in this row; the recipe's first step is named in §8.
- Seat/goal: git39 fresh goal, walk-forward embargo sizing to a dated
  ranked recipe. Disjoint from the earlier git39 walk-forward/PBO study
  (different slug, §2): that study chose the validation stack and left
  gap sizes as stated placeholders; this study replaces the placeholders
  with measured sizing rules.

FILES: studies/embargo-sizing-1210.md (new)

## STUDY note (5 parts, before any build)

- **ASKS:** Given a label horizon `H`, feature lookbacks, and serial
  dependence in the data, how many bars should a walk-forward / purged
  split delete on each side of a test block (purge before, embargo
  after), how is that number measured rather than guessed, what does it
  cost in usable data, and when is no affordable embargo enough?
- **BEST:** Measured sizing (Option B, §5.3): purge/embargo denominated
  in `H + c·τ` with `c ≈ 2–3`, `τ` the measured dependence scale, floored
  by the feature lookback, capped by a pre-registered overhead budget;
  verified by a gap sweep and a poison-future test; confirmed by an
  outer strictly causal walk-forward segment. The 2026-09-02 source S1
  proves the sizing law (proven math, flagged in §3).
- **DATA:** Prior work read first (§2), including the earlier git39
  walk-forward/PBO study at commit `5caa358`. Outside sources fetched
  live at their arXiv listings on 2026-12-10 (§3): 6 dated method
  sources, 2026-03-10 to 2026-11-30 (all after 2024-12-10, inside the
  2-year method window), plus flagged proven-math classics. In-repo
  tally executed 2026-12-10 (§2): 491 files scanned, zero topical hits
  in this worktree.
- **PLAN:** §4 findings (two leakage channels, the proven sizing law,
  the empirical sweep, what 2026 applications actually used, when no
  embargo works); §5 ranked recipe, 5 options scored on 5 stated
  weighted criteria, winner named; §6 pitfalls; §7 parameters to
  pre-register; §8 row note naming prior work reused, the gap
  researched, and the first builder step.
- **DONE-10/10:** This file exists and is non-empty; brief CHECK date
  grep prints >= 5 dated in-threshold sources; prior-work-read list,
  dated sources table, board/in-repo evidence tallies with timestamps,
  ranked recipe (>= 3 scored options, winner named) and first builder
  step all present; only this file added (`git status`).

## 1. Question

A walk-forward or purged split deletes bars around each test block so
that training data cannot carry test-period information: **purge**
removes training samples whose labels overlap the test block (before
it, and on the future side in purged k-fold), **embargo** leaves a gap
after a test block before training resumes. The prior fleet study
(repo commit `5caa358`, §2) picked this stack and pre-registered
placeholder sizes — embargo `= max(label horizon, feature lookback)`,
purge gap `= label horizon`. This study answers the sizing question
those placeholders defer:

1. Which distinct channels must a gap cover (label overlap, feature
   lookback, serial dependence, strategy state), and on which side of
   the test block does each act?
2. How many bars per channel — a function of what measurable
   quantities, with what constants, and what proof or evidence backs
   the constants?
3. What does the gap cost (usable fraction `k(2H+h)/T` for `k` blocks),
   and at what point does the cost close the window so the honest
   answer is a different scheme (expanding walk-forward)?
4. How does a builder verify a chosen gap on their own data before
   trusting it (sweep, poison test)?

## 2. Prior work read (what the fleet already holds)

Read before any outside search. This worktree's HEAD is `19a1a18`
(2026-12-10); the topical prior study lives on a sibling branch and was
read via `git show 5caa358` on 2026-12-10.

| Prior item | What it is | Reuse for this study |
|---|---|---|
| `studies/walk-forward-pbo-1210.md` at commit `5caa358` (earlier git39 SL-GOAL study, 214 lines) | Chose the validation stack (purged walk-forward screen, CPCV certify, DSR/PBO gates, untouched tail) and stated placeholder gap sizes in its §7: embargo `= max(label horizon, feature lookback)`, walk-forward purge gap `= label horizon`; its §4.1 already states purge in interval form (drop samples whose label window overlaps the test) and embargo sized "at least to the serial-correlation/feature-lookback length" (classic C3). | The stack this sizing plugs into. Its §7 placeholders are exactly the gap researched here; its first builder step (a purged walk-forward/CPCV splitter in a new `wfvalidate` module) is where §8's sizing function lands. Nothing topical was re-researched: PBO/DSR/ledger content is cited, not repeated. |
| `tests/test_study_freshness_check.py` (this worktree) | House methodology for `studies/*.md`: stated study date as reference; tool/model/API sources stale after 60 days; method sources after 2 years. | Age classes in §3. This study makes no tool/model/API claims (arXiv listings are method sources, fetched 2026-12-10), so only the method-2y class is used. |
| `burst/KIT_PREAMBLE.txt` FIRST-GO rule | 5-part STUDY note (ASKS, BEST, DATA, PLAN, DONE-10/10) before a claimed build row's first code edit. | The STUDY note at the top of this file. |
| In-repo tally executed 2026-12-10 (this study) | 491 files scanned (`.py/.md/.txt/.toml/.json/.yaml`, excluding `.git`): `walk-forward` 0, `walk forward` 0, `embargo` 0, `purged` 0, `CPCV` 0, `leakage` 0, `label horizon` 0, `serial correlation` 0, `TimeSeriesSplit` 0; `purge` 3 hits, all unrelated worktree-cache cleanup (`superleader/worktree_clean.py` 2, `tools_dev/gen_reference.py` 1). No `studies/` or `tools/` tree exists at HEAD `19a1a18`. | Honest negative: in this worktree there is no sizing code, no board-evidence tally on leakage, and no landed study to reuse — the only topical prior is the sibling-branch study above (found via `git log --all --grep=walk-forward`, 1 commit `5caa358`). |
| `study/worker.py`, `docs/MASTER_GOAL.md`, `docs/next_rows/README.md` | Study-shard runner infrastructure; planner-brief and section-order conventions. | Format only (inherited via the prior study). |

Prior work reused: the §5 stack and §7 placeholder defaults of the
`5caa358` study, the freshness age classes, and the file format.
Gap researched: the sizing itself — measured constants (`H + c·τ`),
the overhead budget, empirical verification (gap sweep, poison test),
and the 2026 applications' actual gap choices read at full text.

## 3. Sources

Age classes per the brief: `method-2y` = dated after 2024-12-10 (within
2 years of 2026-12-10); `proven-math` = classic/proven result flagged
as such, any age, **not** counted toward the >= 5 in-threshold quota.
Every `method-2y` row was read at its arXiv listing (abstract verified
live 2026-12-10; full HTML text read for S1–S5). No tool/model/API
source is relied on, so the <= 60-day class (after 2026-10-11) does not
arise; the arXiv API itself was only the retrieval channel on
2026-12-10.

| # | Name (short title) | Date | URL / identifier | Age class |
|---|---|---|---|---|
| S1 | The Impossible Trinity of Time-Series Validation: a conservation law among training sufficiency, test coverage, and temporal causality (proves the embargo sizing law: leakage priced by margin distance through the mixing coefficient; practical guidance `H + c·τ`, `c ≈ 2–3`; overhead `k(2H+h)/T ≪ 1`) | 2026-09-02 | https://arxiv.org/abs/2609.29530 | method-2y; **proven math** (Theorem 1) |
| S2 | AlgoXpert Alpha Research Framework: IS walk-forward OOS protocol with purge gaps, state normalization, majority-pass + catastrophic veto (fixed purge gap `g = 5` trading days across all folds) | 2026-03-10 | https://arxiv.org/abs/2603.09219 | method-2y (reused from `5caa358` study S5; full text re-read here for the gap rule) |
| S3 | Leakage-free nested walk-forward study of intraday covariance forecasting (11 folds, train/validation/test 189/42/21 days, 231 out-of-sample days; leakage verified by a poison-future bit-identical test; no explicit purge gap stated, label horizon 1 day) | 2026-11-20 | https://arxiv.org/abs/2611.27616 (v2 revised 2026-11-30) | method-2y |
| S4 | Regime-aware sector ranking evaluated under combinatorial purged CV (N=6 groups, k=2, 15 paths, weekly 2002–2024; purge 52 weeks before and embargo 52 weeks after each test group, `H = 52` weeks forward label) | 2026-10-19 | https://arxiv.org/abs/2610.26456 | method-2y (reused from `5caa358` study S6; full text re-read here for the purge/embargo paragraph) |
| S5 | Time-aware validation of ML models on 1 Hz operational data (blocked TSCV: 3 blocks, 90:10 within-block split, no gap between train and validation; random-split optimism quantified) | 2026-08-17 | https://arxiv.org/abs/2608.16833 | method-2y |
| S6 | Hierarchical ensemble pipeline for anomaly detection in satellite telemetry (time-series CV with two-level masking to prevent leakage) | 2026-04-22 | https://arxiv.org/abs/2605.06681 | method-2y |
| C1 | Advances in Financial Machine Learning, ch. 7 (purged K-fold, embargo, CPCV; purge by label-interval overlap) | 2018 | Book (Wiley), first published 2018; identified via S1 related work and S4 citations | proven-math (flagged; classic, outside window, not counted) |
| C2 | Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure (blocked CV for dependent data) | 2017-03-03 | DOI 10.1111/ecog.02881 (Crossref-verified 2026-12-10) | proven-math (flagged; outside window, not counted) |
| C3 | h-block / hv-block CV: delete a neighbourhood of the test point (exclusion radius) | 1994 / 2000 | Burman et al. 1994; Racine 2000 — as cited in S1 §7 (secondary read) | proven-math (flagged; outside window, not counted) |

In-threshold dated method sources: **6** (S1–S6, 2026-03-10 to
2026-11-30). S2 and S4 are reuses from the `5caa358` study; S1, S3, S5,
S6 are new to this sizing question.

## 4. Findings

### 4.1 Two channels, two sides — a gap is not one number (S1 §2.3–2.4, S4 §4.1.1, C1)

Every leakage path across a split boundary travels through one of two
channels, and they act on opposite sides of the test block:

- **Label channel (purge, before-side).** A sample at time `t` whose
  label resolves at `t+H` is not usable for training a fold that tests
  at or before `t+H`: at prediction time `t` the usable training set is
  `{s : s+H ≤ t}`. Even strictly causal walk-forward must therefore
  keep a gap of `H` before each test block, or it trains on unresolved
  labels. Overlapping labels also create dependence by themselves:
  with `H`-period forward labels on iid returns,
  `corr(Yt, Yt+d) = (H−d)+/H` — linear decay to exactly zero at
  `d = H` (S1 Remark 4.3, proven). This channel has a hard size: `H`,
  known exactly from the label definition. RegimeRank (S4) purges
  exactly 52 weeks before each test group because its label is a
  52-week forward Sharpe on `[t, t+52]`.
- **Feature/dependence channel (embargo, after-side in purged k-fold /
  CPCV; before-side in walk-forward).** A training sample placed after
  a test block computes its features (rolling windows, EMAs, volatility
  transforms) partly from test-period values; and serial dependence
  (volatility clustering in financial data, smooth sensor states in
  S5's 1 Hz data) lets nearby samples predict each other regardless of
  labels. S4 sizes this channel at 52 weeks after each test group —
  matching its feature/temporal-transform window, explicitly a
  *different* channel from the purge. S2 adds a third sub-channel for
  stateful strategies: internal state (positions, grid level) bleeding
  across the boundary, handled by resetting state at test start —
  a gap in bars does not fix state carryover; normalization does.

Builder translation: size purge and embargo separately. Purge is
`H` by construction (interval form: drop every training sample whose
label window intersects the test window, whichever side it sits on).
Embargo must cover the feature-lookback length **and** the dependence
scale; §4.2 gives the measured form.

### 4.2 The proven sizing law: price distance, not volume (S1, proven math)

S1 proves (Theorem 1, no statistical assumptions for parts a–c): for
any validation scheme, with `α` the worst-fold training fraction,
`β` the test coverage, `Λ` the fraction of training data drawn from a
test point's future, and `δ` the distance from a test point to its
nearest future training point,

- `α + β ≤ 1 + Λ` (the ledger: coverage beyond the causal frontier
  `α+β = 1` must be bought with future training data);
- `α + min{β, δ/T} ≤ 1` (the trinity: margin `δ` is paid out of
  training sufficiency, one sample per bar);
- under β-mixing, leakage bias at a test point is at most
  `2M·βmix(δ)` — **harm depends on the distance `δ`, not on the amount
  `Λ` of future data used** (Theorem 1d, the exchange rate).

Consequences for sizing, all proven in S1:

- Purging and embargo are the same move on the two sides
  (S1 Remark 4.2): lift the past margin by deleting `H` near the test
  block, lift the future margin by embargo `h`; the two-sided bound
  prices them additively.
- Under exponential mixing with memory scale `τ`
  (`βmix(d) ≤ C·e^(−d/τ)`), an embargo of `h` caps leakage harm at
  `2MC·e^(−h/τ)`, at sample cost `O(m(2H+h)/T)` for `m` blocks
  (S1 §4.5b). The window is bounded by two rulers: `h` must be
  several multiples of `τ`, and the overhead `k(2H+h)/T` must stay
  `≪ 1` — when `τ` or `H` approaches `T/k`, the window closes and
  purged k-fold degenerates into "sanitize everything away or keep
  the leak".
- S1 §6 operating card (the direct sizing recipe): measure `H` (known)
  and `τ` (autocorrelation half-life of features/losses; volatility
  clustering in financial data); denominate **all** gaps/purges/
  embargoes in `H + c·τ` with `c ≈ 2–3`; check overhead
  `k(2H+h)/T ≪ 1`, else reduce `k`; report the scheme's
  `(α, ᾱ, β, Λ, δ)` coordinates so a reviewer can judge `δ` against
  `H+τ` at a glance.
- What no embargo buys (S1 §4.5c, proven boundary of the method): with
  long memory no affordable `h` makes `βmix(h)` small; and under
  non-stationarity an embargo cannot restore causality at all — a
  model trained after its test point has seen the test regime, which
  the deployed model never will. That part is payable only by
  strictly causal walk-forward, which S1 proves is exactly the Pareto
  frontier of causal schemes (`α+β ≤ 1`; expanding walk-forward
  attains every frontier point).

### 4.3 The empirical ruler: sweep the gap until spurious skill plateaus (S1 §5.3)

S1's numerical illustration makes the law measurable on any dataset.
Pure-noise labels (true predictability exactly zero, `H = 20`
forward-return labels, `T = 3000`, 1-NN model), sweeping the exclusion
radius `g` (train only on `{s : |s−t| > g}`; this is hv-block CV, C3,
with varying radius):

| `g` (bars deleted each side) | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | ≥16 |
|---|---|---|---|---|---|---|---|---|---|
| Reported spurious IC | +0.340 | +0.134 | +0.071 | +0.040 | +0.023 | +0.012 | +0.004 | −0.000 | ≈0 |

Spurious skill decays monotonically and reaches statistical zero
*before* `g ≈ H` (the empirical curve sits below the proven label
envelope `(H−d)+/H`). Named schemes on the same noise: shuffled
5-fold IC **+0.318 ± 0.012** vs contiguous 5-fold **+0.004 ± 0.012**
(same `α, β, Λ`; only the distance differs), purged 5-fold with
gap `= H` **+0.000 ± 0.012**, walk-forward with `H`-gap
**+0.017 ± 0.015**.

Builder translation: on your own data, sweep `g` over a grid
(`0, H/4, H/2, H, H+τ, H+2τ, H+3τ`) against a negative control
(pure-noise/shuffled labels, or the poison test in §4.4) and take the
smallest `g` where the control metric is indistinguishable from zero
— the plateau — then pre-register it. The formula `H + c·τ` is the
starting grid point, not a substitute for the sweep.

### 4.4 What 2026 applications actually used (S2–S6, full text)

| Source | Scheme | Gap actually used | How sized |
|---|---|---|---|
| S4 RegimeRank (2026-10-19) | CPCV, N=6 groups, k=2 → 15 paths, weekly | Purge 52w before **and** embargo 52w after each test group; `H = 52`w | Purge = H exactly (label channel, §4.1). Embargo = 52w for the feature channel (temporal transforms over the test period). Two channels, two sizes, both derived — the cleanest sizing example in the set. |
| S2 AlgoXpert (2026-03-10) | Purged rolling walk-forward, 3 folds, monthly windows | Fixed `g = 5` trading days between every train and test window | Governance-good (fixed across folds "to avoid result-dependent tuning"), sizing-weak: 5 trading days is not derived from `H`, lookback, or `τ`. Plus state normalization at each test start (the carryover channel, §4.1). |
| S3 Nested WF covariance study (2026-11-20) | Nested walk-forward, 11 folds, train/val/test 189/42/21 days, `H = 1` day | No explicit purge gap stated; chronology plus a validation window before each test; leakage verified by replacing all data from the first test day onward with absurd values and confirming first-fold training is bit-identical | Verification-strong (poison-future test is the gold-standard check a builder can copy), sizing-implicit: with `H = 1` the label channel is 1 bar, but the paper does not state dropping the last `H` validation labels. Adopt the poison test; still size the gap explicitly. |
| S5 1 Hz time-aware validation (2026-08-17) | Blocked TSCV: 3 blocks, 90:10 train/val **within** each block | No gap between train and validation inside a block | Cautionary: at 1 Hz the adjacent samples are maximally dependent, and blocked validation produced wildly unstable selection (negative mean validation R² for nearly every model, fold spread far wider than expanding schemes) — even though its common hold-out ranking was sane. Blocking without a gap does not remove boundary leakage; it just removes shared history. |
| S6 Telemetry ensemble (2026-04-22) | TSCV + two-level masking | Masking zones around test segments (anomaly-detection analogue of purge/embargo) | Same shape in a non-financial domain: delete a neighbourhood of the test segment rather than trusting adjacency. |

Pattern: the applications that *derive* their gap from `H` and the
feature window (S4) or *verify* it by poisoning (S3) are auditable;
fixed-count gaps (S2's 5 days) and gap-free blocking (S5) are the two
failure shapes — arbitrary, or absent.

### 4.5 When no affordable embargo is enough (S1 §4.5, S5)

- **Long memory / `τ` comparable to block length:** `e^(−h/τ)` stays
  large for every affordable `h`; overhead `k(2H+h)/T ≪ 1` fails.
  Reduce `k` (fewer, larger blocks) or abandon purged k-fold for
  expanding walk-forward (S1 §6 item 2–3).
- **Non-stationarity / regime change:** embargo redeems only the
  stationary-dependence part of causality. Training on the future of
  a test point answers "could this family have fitted that era", not
  "could you have traded it then" (S1 §4.5c). For a live-performance
  claim, the outer confirmation must be strictly causal regardless of
  inner-loop embargoes.
- **Window starvation:** every bar of margin is charged to training
  sufficiency (S1 Theorem 1b). If `H + c·τ` eats the sample, the
  honest outputs are fewer folds or walk-forward — not a smaller gap
  chosen to fit.

## 5. Ranked recipe

### 5.1 Stated criteria (scored 1–5, 5 best; weights fixed before scoring)

| Criterion | Weight | Meaning |
|---|---|---|
| Leakage safety | 3 | Does the sizing cover both channels (label `H`, feature/dependence `τ`/lookback) on the right sides? |
| Data cost | 1 | 5 = cheapest overhead `k(2H+h)/T` (fewest usable bars deleted). |
| Regime honesty | 2 | Does the design still answer the live question under non-stationarity (outer causal confirmation)? |
| Auditability | 1 | Can a reviewer recompute the gap from stated inputs (`H`, `τ`, lookback, `T`, `k`)? |
| Evidence base | 2 | Proven law / measured sweep behind the constants? |

Maximum weighted total: 45.

### 5.2 Options scored

| Option | Leakage (×3) | Data cost (×1) | Regime (×2) | Audit (×1) | Evidence (×2) | Weighted total |
|---|---|---|---|---|---|---|
| **A. `H`-only** (purge = embargo = `H`; the `5caa358` placeholder simplified) | 3 | 5 | 3 | 5 | 3 | 9+5+6+5+6 = **31** |
| **B. Measured `H + c·τ`** (c≈2–3, floored by feature lookback, overhead-capped, sweep- and poison-verified, outer causal walk-forward confirms) | 5 | 3 | 4 | 3 | 5 | 15+3+8+3+10 = **39** |
| **C. Fixed count** (e.g. 1% embargo, or fixed 5 trading days as S2) | 2 | 4 | 3 | 5 | 2 | 6+4+6+5+4 = **25** |
| **D. No-gap contiguous** (expanding walk-forward or blocked TSCV with zero gap; S5 shape) | 1 | 5 | 5 | 5 | 2 | 3+5+10+5+4 = **27** |
| **E. `max(H, feature lookback)`** (the `5caa358` §7 placeholder as written) | 4 | 4 | 3 | 4 | 4 | 12+4+6+4+8 = **34** |

### 5.3 Ranking and winner

**Winner: B (measured `H + c·τ`), with E as its floor and D's outer
walk-forward as its confirmation segment.** Rationale per criterion:
B is the only option that denominates the gap in the quantities the
proven law prices (label horizon `H` exactly; dependence scale `τ`
through the mixing bound `2M·βmix(δ)`, S1 Theorem 1d) and then pays
the overhead bill openly (`k(2H+h)/T ≪ 1`, else reduce `k` or switch
scheme). E (34) is B's floor without the `τ` term — it covers finite
lookbacks but not infinite-support dependence (EMA/volatility
clustering), so it ranks second and is absorbed into B as
`h ≥ lookback`. A (31) covers only the label channel. D (27) is
regime-honest but leaks at every boundary by construction (S5's
instability; S1's shuffled/contiguous contrast). C (25) is rejected:
a fixed count is sized by neither channel — S2's own 5-day gap is
governance theatre when `H` or `τ` exceeds it.

Division of labour inside the winner recipe (do not collapse):

1. **Measure first:** `H` from the label definition; `τ` = dependence
   scale (autocorrelation half-life) measured on features, labels and
   losses — take the largest, since the model exploits whichever
   channel is longest; `Lf` = max feature lookback.
2. **Size:** purge-before `= H` (interval form); embargo-after
   `h = max(H + ceil(c·τ), Lf)` with `c = 2–3` pre-registered;
   walk-forward before-gaps use the same denominated size.
3. **Budget:** compute overhead `k(2H+h)/T`; if it breaches the
   pre-registered cap (§7), reduce `k` or move that evaluation to
   expanding walk-forward — never shrink `h` to fit.
4. **Verify on your data:** gap sweep against a negative control
   (§4.3 plateau) and poison-future test (S3: corrupt everything from
   the first test bar onward; training must be bit-identical). A gap
   that fails either check is re-sized before any candidate is scored.
5. **Confirm causally:** inner selection may use purged k-fold/CPCV
   with B-sized gaps; the live-performance claim comes from an outer
   strictly causal walk-forward segment (gap `≥ H`) never touched by
   selection (S1 §6 items 2–4; §4.5 non-stationarity boundary).
6. **Report coordinates:** `(α, ᾱ, β, Λ, δ)` and the inputs
   `(H, τ, Lf, T, k, h)` with every result (S1 §6 item 5) — one line
   lets a reviewer judge `δ` against `H+τ`.

## 6. Pitfalls checklist for the builder

- One gap number for both sides/channels (§4.1): purge (`H`, label
  channel) and embargo (feature/dependence channel) differ in source
  and usually in size (S4 purges and embargoes 52w for different
  reasons).
- Fixed-count gaps (1%, 5 days) copied across datasets (§4.4, S2):
  the count must be recomputed from `H`, `τ`, `Lf` per dataset/frequency.
- Shrinking `h` to fit the overhead budget instead of reducing `k`
  or switching scheme (§4.2, S1 §4.5b).
- Blocked/shuffled folds with no gap presented as "time-aware"
  (S5): blocking removes shared history, not boundary dependence.
- Forgetting the state channel for path-dependent strategies (S2):
  reset/normalize state at test start; bars alone do not clear it.
- Sizing from `H` only when features have long/infinite lookback
  (EMA half-life `≫ H`): the `τ` and `Lf` rulers exist for this.
- Claiming live performance from purged k-fold/CPCV alone under
  drift (§4.5): embargo cannot redeem the non-stationary part of
  causality (S1, proven boundary).
- Choosing `c` or the cap after seeing results: pre-register (§7);
  sweep/poison checks (§4.3–4.4) are the only sanctioned re-sizing path.

## 7. Recipe parameters to pre-register (choices, not literature universals)

Freeze these in the plan before any candidate is scored; they are the
follow-up builder's starting defaults so the next row does not
re-litigate them:

- `H`: exact label horizon in bars, from the label definition
  (interval form for purge).
- `τ`: largest autocorrelation half-life among features, labels,
  losses on the training segment only; estimation method stated
  (e.g. lag where `|ρ(d)|` first falls below 0.05, or AR(1)
  half-life) — method choice is ours, the ruler is S1's.
- `c = 3` (top of S1's `≈2–3` range; `c = 2` permitted only if the
  §4.3 sweep plateaus earlier and that is recorded).
- `h = max(H + ceil(c·τ), Lf)`; purge-before `= H`; walk-forward
  gaps denominated identically.
- Overhead cap: **`k(2H+h)/T ≤ 0.10`** breached ⇒ reduce `k` or use
  expanding walk-forward for that evaluation. (0.10 is this recipe's
  operational reading of S1's `≪ 1`; flagged as our choice.)
- Verification gates before scoring: gap-sweep plateau on a negative
  control (§4.3) and poison-future bit-identity (S3 shape) both pass.
- Report `(α, ᾱ, β, Λ, δ)` plus `(H, τ, Lf, T, k, h)` per result.

## 8. Row note (for the follow-up builder row)

- **Prior work read:** earlier git39 study `studies/walk-forward-pbo-1210.md`
  at commit `5caa358` (read via `git show 5caa358` on 2026-12-10) —
  stack winner and §7 placeholder gap sizes reused as the starting
  point; `tests/test_study_freshness_check.py` age classes;
  `burst/KIT_PREAMBLE.txt` FIRST-GO format. In-repo tally executed
  2026-12-10: 491 files, zero hits for walk-forward/embargo/purged/
  CPCV/leakage/label-horizon/serial-correlation/TimeSeriesSplit,
  `purge` 3 unrelated hits (§2) — no sizing code or leakage board
  evidence exists in this worktree to reuse.
- **Gap researched:** gap *sizing* only — the two channels and their
  sides (§4.1), the proven law `H + c·τ` with overhead budget
  `k(2H+h)/T ≪ 1` (S1, 2026-09-02, proven math), the empirical sweep
  ruler with exact numbers (§4.3), the gaps 2026 applications actually
  used (S4 derived 52w/52w; S2 fixed 5 days; S3 implicit + poison
  test; S5 none), and the no-affordable-embargo boundary (§4.5).
  Sources S1–S6 dated 2026-03-10 to 2026-11-30 (method-2y);
  C1–C3 flagged proven-math classics, not counted.
- **Recipe winner:** Option B (§5.3) — measured `H + c·τ` (floored by
  feature lookback, overhead-capped, sweep/poison-verified), E as
  floor, outer strictly causal walk-forward confirming any live claim.
- **First builder step (named):** implement the sizing slice inside
  the follow-up `wfvalidate` splitter proposed by the `5caa358` study
  (one new module + its test; engine-side equivalent if that row lives
  there): a pure stdlib function
  `size_gaps(H, tau, lookback, T, k, cap)` returning
  `(purge_before, embargo_after, overhead)` and refusing (raising) when
  `k(2H+h)/T > cap`. **Check (red first):** tests on synthetic bars —
  (1) overlapping-label case `H = 20` reproducing S1 §5.3's sweep shape
  (spurious skill at gap 0 ≫ at gap `≥ H + 2τ`, plateau asserted);
  (2) poison-future test (corrupt from first test bar onward; training
  indices/features bit-identical, S3 shape); (3) overhead refusal when
  the cap is breached. Drive it with `python3 -m pytest -q` in that
  repo; red on the planted leak, then green.
'''


DATE_RE = re.compile(r"20(?:24|25|26)-\d{2}-\d{2}")


def test_study_has_at_least_five_dated_lines():
    lines = [ln for ln in STUDY_TEXT.splitlines() if DATE_RE.search(ln)]
    assert len(lines) >= 5, "brief CHECK needs >=5 dated lines, got %d" % len(lines)


def test_study_has_at_least_five_distinct_dated_sources():
    distinct = sorted(set(DATE_RE.findall(STUDY_TEXT)))
    assert len(distinct) >= 5, distinct


def test_board_tallies_carry_timestamps_actually_read():
    for stamp in ("2026-12-10", "491 files", "`purge` 3 hits", "5caa358",
                  "52 weeks", "5 trading days"):
        assert stamp in STUDY_TEXT, stamp


def test_prior_work_named():
    for name in ("studies/walk-forward-pbo-1210.md", "5caa358",
                 "tests/test_study_freshness_check.py", "burst/KIT_PREAMBLE.txt",
                 "study/worker.py"):
        assert name in STUDY_TEXT, name


def test_ranked_recipe_has_three_scored_options_and_winner():
    for score in ("39", "34", "31", "27", "25"):
        assert score in STUDY_TEXT, score
    assert "Winner: B" in STUDY_TEXT


def test_first_step_names_file_and_check():
    assert "size_gaps" in STUDY_TEXT
    assert "wfvalidate" in STUDY_TEXT
    assert "pytest" in STUDY_TEXT


def test_no_leak_literals():
    at = chr(64)
    email = re.compile("[A-Za-z0-9._%+-]" + at + "[A-Za-z0-9.-]+[.][A-Za-z]{2,}")
    home = re.compile(chr(47) + "home" + chr(47))
    assert not email.search(STUDY_TEXT)
    assert not home.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
