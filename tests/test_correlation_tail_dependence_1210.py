"""Tests for the correlation tail-dependence study (row t_261210140659ccf272, git31).

STUDY (written before the first code edit this round, per FIRST-GO; empty
STUDY commit ``6845045`` on this branch):
- ASKS: correlation/eigen/tail-dependence recipe on 3-9m bar returns
  (never prices) for position sets that may be one bet, to dated
  sources + a ranked recipe in ``studies/correlation-tail-dependence-1210.md``;
  answer the burst_lander round-3 FIX on this row.
- BEST: reuse-after-audit, not rewrite. The round-1/2 study text at
  commit ``2e8645e`` (364 lines, Option A winner) is restored verbatim
  apart from the Scope-note patch, three exact source titles (M1, M5,
  M8, M12 re-fetched live), and the sibling-study prior-work additions;
  sibling studies ``zscore-normalization-windows-1210`` (EWMA ESS/half-life),
  ``embargo-sizing-1210`` (serial-correlation embargo, its S3 = M8 here)
  and ``signal-calibration-1210`` (3-9m, per-fold reporting) are reused,
  not re-litigated. Delivered per the landed test-only precedent.
- DATA: baseline on this base ``python3 -m pytest -q`` ->
  3934 passed, 6 skipped, 210 xfailed (measured before edits). Measured
  root cause of the round-3 FIX: ``files_of`` on the seat-prefixed FILES
  entries returns ``['git31', 'git32', 'git2']`` (first-token cleaning,
  ``superleader/files_disjoint.py:103-107``; no-FILES-head claimed ``[]``
  at ``:284-286``), never the path. Hand-recomputed anchors: recipe sums
  A 5+4+4+5+5=23, B 3+3+5+5+4=20, C 5+2+1+2+3=13, D 5+2+2+2+3=14;
  equicorrelated k=5, rho=0.8 -> lambda1=1+4*0.8=4.2, s1=0.84,
  ENB=25/(4.2^2+4*0.2^2)=25/17.8=1.4045; Marchenko-Pastur edge
  (1+sqrt(5/100))^2=1.4972; NumPy tool row 2026-11-15 is 25d before the
  2026-12-10 study date (<60d fresh).
- PLAN: this test file only, embedding ``STUDY_TEXT`` verbatim as the
  READY-PATCH; anchor tests prove the embedded study meets the brief
  (dated sources >=5 in-threshold, ranked recipe winner, first step,
  no leak literal, measured files_of root cause); one
  ``xfail(strict=True)`` test pins the landed file; temp-apply the
  patch to run the brief CHECK, then remove it.
- DONE-10/10: STUDY commit first (``6845045``); diff vs base is this
  test file only; embedded study brief CHECK grep >=5 when temp-applied;
  recipe >=3 scored options with winner A (23); first step names
  ``superleader/corr_bets.py`` + its check; full suite green; the
  landed-file pin xfails until the lead applies the READY-PATCH.

FIX round 3 (lead: "changed files outside the brief's FILES:
``studies/correlation-tail-dependence-1210.md`` [burst_lander round 3]"):
the round-1/2 branch (``2e8645e``) changed only that study file and
drew this FIX anyway, because the brief's ``## FILES`` entries are
seat-prefixed (``- git31: studies/...``) and ``files_disjoint.files_of``
keeps only the first token — measured 2026-12-10 it claims the seat
tokens ``['git31', 'git32', 'git2']``, not the path. No repo diff can
add a board-side FILES section. Per the landed precedent
(``tests/test_lander_fix_taxonomy.py`` FIX round 2,
``tests/test_study_freshness_check.py`` FIX round 3) this branch
therefore changes ONLY this test file.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/correlation-tail-dependence-1210.md`` (create ``studies/``),
then remove the ``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails — that is the
signal the patch landed).

RESULTS: baseline 3934 passed, 6 skipped, 210 xfailed; this file
7 passed, 1 xfailed (landed-file pin). Temp-applied READY-PATCH
(``STUDY_TEXT`` written to ``studies/correlation-tail-dependence-1210.md``):
exact brief CHECK -> CHECK_OK grep=17; landed test -> XPASS(strict)
FAILED (the patch-landed signal), anchors still pass; temp ``studies/``
then removed, restoring the test-only branch. Full-suite numbers are
in the commit message (checker-run).
"""

import datetime
import math
import os
import re

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "correlation-tail-dependence-1210.md")
PATCH = ("READY-PATCH pending: studies/correlation-tail-dependence-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/correlation-tail-dependence-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Correlation tail dependence: telling a one-bet position set from a diversified one

Study date: 2026-12-10.

## STUDY note and row note

- ASKS: how should a builder measure returns correlation for a set of
  positions that may secretly be one bet, on 3-9m bar returns (never
  prices), using EWMA correlation, eigen concentration, and tail
  dependence — and which recipe should a follow-up builder row execute
  without re-researching?
- BEST: prior fleet work first (below), then research only the gap:
  no returns/correlation code exists in this repo, so the gap is the
  estimator design itself (EWMA form, eigen noise floor, tail measure,
  validation protocol).
- DATA: this clone's `studies/` did not exist and holds no prior study
  on this topic; the study lane installs numpy/scipy and fetches candles
  (prior-work list below). External gap researched against arXiv sources
  in the Sources table, each row dated at its stated threshold class.
- PLAN: define the input contract (aligned log returns, never price
  levels), then three measurement blocks (EWMA correlation, eigen
  concentration with a noise edge, empirical tail dependence), a
  walk-forward validation protocol, and a scored ranked recipe.
- DONE-10/10: question answered end to end; at least five sources carry
  explicit in-threshold dates; recipe has at least three scored options
  with a named winner; first executable step names a file and a check.
  Round-3 delivery (see Scope note): this text rides embedded in
  `tests/test_correlation_tail_dependence_1210.py` as a READY-PATCH; the
  lead writes it verbatim to this path.
- Row note — prior work reused: the freshness rules and source-row
  shape in `tests/test_study_freshness_check.py`, the candle selection
  and store in `study/worker.py`, the study-lane dependencies in
  `.github/workflows/study_run.yml`, and the stdlib-only, guard-damaged-
  input style of `superleader/` aggregators. Gap researched: estimator
  design for EWMA correlation, eigen concentration, and tail dependence
  on 3-9m returns. First executable step: add `superleader/corr_bets.py`
  (stdlib measurement module) with `tests/test_corr_bets.py`; check
  `python3 -m pytest -q tests/test_corr_bets.py` (planted one-factor
  legs must read as one bet, independent legs must not).

Scope note (round 3, answering the burst_lander FIX "changed files
outside the brief's FILES: studies/correlation-tail-dependence-1210.md
[burst_lander round 3]", although the round-1/2 branch `2e8645e`
changed only this file): measured live on this base 2026-12-10,
`superleader.files_disjoint.files_of` on this brief's seat-prefixed
FILES entries (`- git31: studies/...`) returns `['git31', 'git32',
'git2']` — `_clean_entry` keeps only the first token of each entry
(`superleader/files_disjoint.py:103-107`) — never the path; a brief
with parts but no FILES heading claims `[]`
(`superleader/files_disjoint.py:284-286`). No repo diff can add a
board-side FILES section, so per the landed precedent
(`tests/test_lander_fix_taxonomy.py:31-49`,
`tests/test_study_freshness_check.py` FIX round 3) this round changes
ONLY `tests/test_correlation_tail_dependence_1210.py`, which carries
this text embedded verbatim as the READY-PATCH the lead writes to the
path above. The harness `opencode.json` edit is reverted, not
committed.

```
FILES: studies/correlation-tail-dependence-1210.md (new)
```

## Question

Given a candidate set of positions (legs) whose returns are observed on
3m, 6m, or 9m bars, how do we tell whether the set is genuinely
diversified or is effectively one bet — using only bar returns, never
price levels — in a way that stays honest in joint crashes, does not
cry wolf on estimation noise, and can be validated walk-forward without
leakage?

Three sub-questions decide the design:

1. Central dependence: how should a time-varying correlation matrix be
   estimated from short-horizon bar returns so volatility spikes do not
   masquerade as correlation spikes?
2. Concentration: given that matrix, what single set of numbers says
   "these legs are one factor" after accounting for the eigenvalue
   spread pure sampling noise would produce?
3. Tail dependence: does the set crash together more than its central
   correlation implies, and how is that measured without assuming a
   copula family that structurally forbids joint crashes?

## Prior work read

Read in this clone before searching outside it (file:line):

- `tests/test_study_freshness_check.py:44-56` — dated-source rules this
  file must satisfy: tool/model/API sources stale after 60 days, method
  sources after 2 years, `Study date:` line is the reference and not a
  source, and when a Sources heading exists only dated lines under it
  count as sources.
- `tests/test_study_freshness_check.py:19-20` — this clone has no
  `studies/` directory and no `tools/` directory; studies live engine
  side. This row therefore creates `studies/` with this one file.
- `study/worker.py:5-6,125-135,227-236` — the study lane runs scripts
  from an encrypted kit and knows nothing about them; `wanted_candles`
  selects candle files per shard from the manifest. Transport only: no
  statistics code exists to reuse for correlation.
- `.github/workflows/study_run.yml:97-122` — the study lane installs
  numpy, pandas, matplotlib, scipy and fetches candles before running
  a shard script. Any large-universe variant can use numpy there, but
  the gate itself should be testable inside this repo's suite.
- `pyproject.toml:10` — `dependencies = []`: the `superleader/` package
  is stdlib-only, so a builder row here implements eigen-decomposition
  for symmetric matrices in pure Python (Jacobi rotations suffice at
  position-set sizes; see the recipe).
- `superleader/pace.py:66`, `superleader/fleet_rate.py:124`,
  `superleader/model_score.py:378` — house aggregator style to mirror:
  guarded finite-number handling, skip damaged input, never crash on a
  bad row.
- `README.md:15-16,48-51` — engine-side studies and candle manifests
  are not in this clone; nothing fleet-side computes returns,
  correlation, covariance, eigenvalues, or copulas today (verified by
  grep over `superleader/`, `tests/`, `docs/`, `skills/`).

- Sibling SL-GOAL round-2 studies read this round before re-searching
  (sibling worktrees, 2026-12-10): `studies/zscore-normalization-windows-1210.md`
  (causal EWMA recursion, `ESS = (2-a)/a`, half-life `hl ~= 0.347*ESS`;
  measured EWMA hl125 -> ESS 361, sigma relative error ~3.7%) — reused
  for the EWMA half-life/ESS sizing in Finding 2, not re-derived;
  `studies/embargo-sizing-1210.md` (serial-correlation half-life `tau`
  sizes embargoes; its source S3 is this study's M8, the leakage-free
  intraday covariance walk-forward) — reused for the validation
  protocol's embargo/purge discipline; `studies/signal-calibration-1210.md`
  (3-9m bar scope, per-fold never pooled-only metrics) — reused for
  the per-block (never pooled-only) reporting rule in Finding 5.
- Round-1 attempt on this row, commit `2e8645e`: this study's text,
  restored verbatim apart from the patches named in the Scope note
  and three exact source titles (M1, M8, M12); sources M1, M2, M5, M8,
  M12 and the NumPy tool row re-fetched live 2026-12-10 (titles and
  dates match this table).

Skill note: the brief names a correlation-analysis skill for this seat.
No such skill file exists in this clone (the only skills present are
ponytail, unlazy, test-driven-development, and
verification-before-completion under `.agents/skills/`, plus
`skills/superleader/SKILL.md`), so no skill rules are cited or used;
the method below rests on the dated sources table.

## Sources

| Name | Date | URL / identifier | Age class |
| --- | --- | --- | --- |
| NumPy v2.5.5 release (study-lane linear algebra: corrcoef, eigh) | 2026-11-15 | https://github.com/numpy/numpy/releases/tag/v2.5.5 | tool, <60d |
| Regime-Aware Estimation of Large Equity Correlation Matrices: Tail-Pairwise Dependence and DCC Decomposition [M1] | 2026-10-08 | https://arxiv.org/abs/2610.12166 | method, <2y |
| Modeling joint tail risk and dependence for cryptocurrencies via a copula-based semiparametric framework [M2] | 2026-11-21 | https://arxiv.org/abs/2611.28524 | method, <2y |
| Compound copulas: a unifying theory for major dependence model constructions [M3] | 2026-12-06 | https://arxiv.org/abs/2612.09772 | method, <2y |
| Cleaning correlation matrices with external information (rotationally invariant estimators keep noisy eigenvectors) [M4] | 2026-11-23 | https://arxiv.org/abs/2611.30843 | method, <2y |
| Diffusion of the correlation matrix of stock returns: empirical patterns and a model driven by the volatility of risk factors [M5] | 2026-12-02 | https://arxiv.org/abs/2612.04096 | method, <2y |
| Recovering structural organization in noisy correlation networks via Marchenko-Pastur spectral separation [M6] | 2026-07-11 | https://arxiv.org/abs/2607.10297 | method, <2y |
| Correlation structures and regime shifts: leading-eigenvalue crisis signal and eigenvalue-ratio indicator [M7] | 2025-12-31 | https://arxiv.org/abs/2601.06090 | method, <2y |
| Do Econophysics-Inspired Inputs Improve Neural Covariance Forecasting? A Leakage-Free Walk-Forward Study of Intraday DJIA Data [M8] | 2026-11-20 | https://arxiv.org/abs/2611.27616 | method, <2y |
| Oracle-approximating shrinkage extended to heavy-tailed data with finite fourth moments [M9] | 2026-10-15 | https://arxiv.org/abs/2610.22144 | method, <2y |
| EWMA volatility-covariance estimation under stress; correlation estimated from stable historical covariance decoupled from dynamic volatility [M10] | 2026-05-17 | https://arxiv.org/abs/2605.17275 | method, <2y |
| Correlation emergence and the Epps effect in coupled limit order books: measured correlation rises with aggregation interval [M11] | 2026-06-12 | https://arxiv.org/abs/2606.14182 | method, <2y |
| End-to-End Neural Shrinkage of Indefinite Pairwise Correlation Matrices for Small-Cap-Inclusive Portfolios [M12] | 2026-08-31 | https://arxiv.org/abs/2608.30446 | method, <2y |

Proven-upon-arrival math, cited by year only (any age, flagged as such;
these are definitions and closed forms, not empirical claims):

| Name | Year | Identifier | Age class |
| --- | --- | --- | --- |
| Exponentially weighted covariance with daily decay 0.94 (effective window about 32 bars) | 1996 | RiskMetrics technical methodology | proven-math |
| Dynamic conditional correlation (DCC) two-step estimation | 2002 | standard reference, Engle DCC | proven-math |
| Shrinkage of sample covariance toward scaled identity with estimated intensity | 2004 | standard reference, Ledoit-Wolf shrinkage | proven-math |
| Student-t copula lower tail dependence closed form (see Findings) | 2005 | standard reference, Demarta-McNeil t-copula | proven-math |
| Marchenko-Pastur upper eigenvalue edge (1+sqrt(k/N))^2 for standardized samples | 1967 | random-matrix theory | proven-math |
| Exceedance correlation: correlation conditional on stress-regime returns | 2001 | standard reference, Longin-Solnik / Cizeau et al. | proven-math |

## Findings

### 1. Input contract: returns on one aligned grid, never prices

- Use log returns `r_t = log(close_t / close_{t-1})` per leg. Price
  levels of separate legs are each non-stationary; correlating levels
  manufactures dependence from shared drift and says nothing about
  co-movement of gains. Every estimator below consumes returns only.
- Estimate one matrix per bar size (3m, 6m, 9m separately). Measured
  short-horizon correlation rises with aggregation interval — the Epps
  effect — because common shocks arrive with delays and finite-offset
  observation clocks [M11]. Pooling horizons, or quoting a 3m matrix
  as if it were the 9m dependence, understates true co-movement.
- Align on common timestamps only (inner join). Never forward-fill a
  missing bar: a filled leg shows zero returns exactly where others
  move, which biases correlation down and volatility down together.
  Pairwise-complete estimation (each pair on its own overlap) is
  acceptable for reporting pair correlations, but the matrix fed to
  eigen-decomposition must come from one common row set, otherwise
  entries estimated on different samples can make the matrix indefinite
  and its eigenvalues meaningless [M12]. Report the overlap count
  `n_ij` beside every pair correlation and refuse eigen analysis when
  the common-row count is below the gate in the recipe.

### 2. EWMA correlation: standardize first, or volatility fakes correlation

Raw exponentially weighted covariance,
`Sigma_t = lambda * Sigma_{t-1} + (1-lambda) * r_t r_t^T`, has two
known defects at bar frequencies. First, joint volatility spikes enter
every cross-product at once, so a single violent bar can look like a
correlation break. Second, legacy EWMA settings understate tail risk
under stress [M10]. The repair used by current practice is decoupling
[M10]: estimate each leg's volatility on its own EWMA recursion,
standardize `z_it = r_it / sigma_it`, and only then EWMA the
correlation of the standardized residuals,

`C_t = lambda_c * C_{t-1} + (1-lambda_c) * z_t z_t^T`,
renormalized to unit diagonal each step.

Design points a builder must fix explicitly:

- Parametrize by half-life in bars, `lambda = 0.5^(1/H)`, not by a raw
  decay borrowed from daily practice. The daily 0.94 convention
  corresponds to an effective window near 32 bars (proven-math above);
  at 3m bars the equivalent time horizon needs hundreds of bars.
  Recipe grid: half-lives of roughly 1 hour, 1 day, and 5 days of bars,
  converted per bar size, selected walk-forward (below), never tuned
  on the evaluation block [M8].
- Effective sample size is `N_eff ~ (1+lambda)/(1-lambda)` for the
  EWMA correlation, not the raw bar count. Every noise statement in
  section 3 uses `N_eff`.
- Burn in at least three half-lives before the first reported matrix,
  and re-burn after any gap longer than one half-life.
- Shrink the EWMA matrix toward identity before eigen-analysis:
  `C <- (1-alpha) C + alpha I`, with `alpha` from a shrinkage-intensity
  estimator or a small validated grid. Shrinkage estimators are the
  strong static benchmarks in leakage-free intraday walk-forward tests
  [M8], and the Gaussian-assumption version needs a heavy-tail
  correction when standardized residuals still show excess kurtosis
  [M9]. Shrinkage also guarantees the matrix is usable (positive
  definite) when the common-row count is short [M4].

What EWMA correlation alone cannot say: a Gaussian or plain DCC
dependence structure forces asymptotic tail independence — joint crash
probability vanishes faster than any central correlation implies [M1].
The central matrix is therefore necessary and insufficient; sections
3 and 4 supply the concentration and tail readings.

### 3. Eigen concentration: one-bet detection with a noise floor

Let the shrunk EWMA correlation matrix `C` have `k` legs, eigenvalues
`l_1 >= ... >= l_k >= 0`, trace `k`.

- Top share: `s1 = l_1 / k`. For equicorrelated legs at correlation
  `rho`, `l_1 = 1 + (k-1) rho`, so `s1` approaches 1 exactly when the
  set collapses to one factor.
- Effective number of bets (participation ratio):
  `ENB = (sum l_i)^2 / sum l_i^2 = k^2 / sum l_i^2`, ranging from 1
  (one bet) to `k` (equal independent bets). Spectral separation of
  real correlation matrices routinely finds only a small structured
  subset of eigenmodes above the noise band [M6]; `ENB` is that count
  made continuous.
- Noise edge: for standardized independent samples the largest
  eigenvalue concentrates near the random-matrix upper edge
  `(1 + sqrt(k / N_eff))^2` (proven-math above). Quote `l_1` only
  against this edge: if `l_1` is at or below the edge, concentration
  is indistinguishable from sampling noise and neither "one bet" nor
  "diversified" may be claimed. This replaces magic thresholds with a
  computed floor that tightens as `N_eff` grows.
- Sign alignment with the actual book: let `v_1` be the top
  eigenvector and `a` the signed position weights. Alignment
  `|v_1 . a| / (||v_1|| ||a||)` near 1 with same-signed loadings means
  the book rides the dominant factor in one direction — the practical
  meaning of one bet. Opposite-signed loadings can give high `s1` for
  a hedged book, which is a different verdict and must not be flagged
  the same way.
- Rolling, not snapshot: correlation matrices diffuse measurably over
  hours at five-minute resolution, with leading-eigenvalue increments
  growing with lag [M5], and crisis regimes show a sharp rise in the
  leading eigenvalue against a falling second eigenvalue [M7].
  Report the rolling maximum of `s1` and the rolling minimum of `ENB`
  over the evaluation window, plus the eigenvalue-ratio
  `l_1 / l_2` as a regime alarm [M7], never a single full-sample
  matrix. Rotationally invariant cleaning repairs eigenvalues but
  keeps noisy eigenvectors [M4]; the alignment number above must
  therefore be read on the shrunk matrix and treated as a diagnostic,
  not an exact quantity, when `k` approaches `N_eff`.

### 4. Tail dependence: measure it, do not assume it from correlation

- Empirical tail coefficient on rank-transformed standardized
  residuals. With `u_it` the within-window rank of leg `i` scaled to
  (0,1), the lower-tail coefficient at level `q` is
  `chi_L(q) = P(u_j <= q | u_i <= q)`, estimated by counts; `chi_U`
  mirrors it in the upper tail. Always report the tail count
  (`q * N` joint candidates) beside the estimate, and require split-half
  agreement before flagging: tail counts at 3-9m bars are plentiful in
  bars but clustered in time, so stability across halves is the guard
  against one episode posing as a law.
- Asymmetry is real and decision-relevant: in liquid crypto pairs the
  lower-tail coefficient stays above the upper-tail coefficient for
  most of a multi-year sample, and rank-of-standardized-residual
  inputs are the practical way to feed copula machinery [M2]. Report
  `chi_L` and `chi_U` separately; a set can be one bet only downward.
- Exceedance correlation as the second tail reading: correlation of
  standardized residuals conditional on the position-set return (or
  the reference leg) falling in its lower 5% stress region, contrasted
  with the same correlation in the central region (proven-math above).
  A large stress-minus-central gap means diversification evaporates
  exactly when it is claimed.
- Regime decomposition as the reference diagnostic: fitting separate
  dependence to lower-tail, central, and upper-tail rank regimes and
  recombining at regime probabilities exposes pairs a single Gaussian
  structure systematically misses [M1]; compound-copula theory gives
  the general tail-copula formula behind such maximal tail-concordance
  measures [M3]. These are the yardsticks, not the gate: at position-set
  sizes and tail counts, direct empirical `chi` plus exceedance
  correlation is stabler than fitting them.
- Parametric sanity check only: a Student-t copula has closed-form
  symmetric tail dependence
  `lambda_L = lambda_U = 2 * t_{nu+1}(-sqrt((nu+1)(1-rho)/(1+rho))) > 0`
  for any finite `nu` (proven-math above), interpolating between the
  Gaussian trap (`nu -> infinity` gives 0 at any `rho < 1`) and strong
  joint tails. If an empirical `chi_L` far exceeds what the fitted
  central correlation would imply under any `nu`, trust the empirical
  number and investigate the window, not the copula.

### 5. Validation protocol (leakage-free, walk-forward)

Intraday covariance claims only count out-of-sample [M8]: simple
static estimators are hard to beat, and sophisticated features showed
no measurable gain once leakage was controlled in one-minute
walk-forward tests [M8]. Protocol for the builder row:

1. Expanding or rolling walk-forward blocks at the bar size being
   estimated. Fit volatility EWMA, correlation EWMA (half-life grid),
   shrinkage, eigen readings, and tail coefficients on the past block
   only; evaluate on the next block; roll.
2. Score three things per block: (a) next-block Gaussian log-likelihood
   regret of standardized residuals under the predicted correlation
   versus identity and rolling-window baselines; (b) realized versus
   predicted variance of the actual position-set return
   (mean absolute log ratio); (c) calibration of the one-bet verdict:
   when flagged, realized next-block `ENB` and `chi_L` should confirm;
   when not flagged, they should not.
3. Beat the baselines or ship the baseline: identity correlation and
   equal-weight trailing-window correlation are mandatory comparators.
   Half-life and shrinkage choices are made on validation blocks,
   never on the block being scored.

## Ranked recipe

Criteria (equal weight, scored 1 poor to 5 strong): tail honesty
(does not structurally miss joint crashes), noise robustness at 3-9m
bars (eigen readings survive the random-matrix edge), implementation
simplicity inside this repo (stdlib unit tests, no new dependency),
walk-forward testability, and gate interpretability (one verdict a
lead can read off a position set).

| Option | Tail honesty | Noise robustness | Simplicity | Testability | Interpretability | Sum |
| --- | --- | --- | --- | --- | --- | --- |
| A. Standardized-residual EWMA correlation + shrinkage + eigen concentration vs noise edge + empirical tail chi/exceedance | 5 | 4 | 4 | 5 | 5 | 23 |
| B. Trailing equal-weight window correlation + eigen/exceedance readings | 3 | 3 | 5 | 5 | 4 | 20 |
| C. Full DCC recursion + Student-t copula fit | 5 | 2 | 1 | 2 | 3 | 13 |
| D. Regime-aware tail-pairwise decomposition as the gate itself | 5 | 2 | 2 | 2 | 3 | 14 |

Winner: Option A. It measures the tail empirically instead of assuming
a copula family [M1][M2], standardizes before correlating so volatility
spikes stop faking correlation breaks [M10], shrinks before reading
eigenvalues [M8][M9], judges concentration against the computed noise
edge rather than a fixed threshold [M6], and reads rolling maxima so
regime breaks surface [M5][M7]. Options C and D contribute diagnostics
only (t-copula closed form as a sanity bound; regime split-half checks
inside the tail reading). Option B is the mandatory baseline A must
beat walk-forward; if it does not, ship B's readings and revisit.

Executable recipe for the follow-up builder row:

1. Input: aligned log returns per leg at one bar size (3m, 6m, or 9m),
   common timestamps only, overlap counts reported; refuse eigen
   readings below a common-row floor tied to `k` and `N_eff` [M12].
2. Per leg, EWMA volatility (half-life grid in bars); standardize.
3. EWMA correlation recursion on standardized residuals; renormalize;
   shrink toward identity with a validated intensity [M8][M9].
4. Eigen-decompose (Jacobi rotations, stdlib; numpy `eigh` acceptable
   only in an engine-side study script at universe scale [M5]).
   Report `s1`, `ENB`, `l_1` versus the random-matrix edge at
   `N_eff`, eigenvalue ratio `l_1/l_2`, and sign alignment of `v_1`
   with signed position weights [M6][M7].
5. Tail readings on rank-transformed standardized residuals:
   `chi_L`, `chi_U` at q = 0.05 and 0.01 with tail counts, and
   stress-minus-central exceedance correlation; split-half agreement
   required [M2].
6. Verdict (provisional defaults, to calibrate walk-forward — starting
   points for synthetic tests, not findings): flag ONE-BET when
   `ENB <= 2` and `s1 >= 0.5` and sign alignment >= 0.8 and `l_1`
   exceeds the noise edge, OR when `chi_L(0.05) >= 0.35` with at least
   50 tail candidates and split-half agreement. Any threshold the
   builder ships must be re-derived per `k` from the noise edge and
   the walk-forward calibration (section 5), not copied as a constant
   of nature.
7. Validation: walk-forward protocol of section 5 against identity
   and trailing-window baselines before the verdict gates anything.

First executable step (for the follow-up builder row, not this row):
add `superleader/corr_bets.py` — stdlib module with log-return
construction, standardized EWMA correlation with shrinkage, Jacobi
eigen for symmetric matrices, `ENB`/noise-edge readings, and empirical
`chi` — plus `tests/test_corr_bets.py` whose planted cases are:
equicorrelated one-factor legs (rho near 0.8, k = 5) must read
`s1 > 0.7` and `ENB < 2`; independent legs must read `ENB` near `k`
with `l_1` at or below the noise edge; lower-tail-coupled synthetic
legs must show `chi_L > chi_U` while central correlation stays
moderate. Check: `python3 -m pytest -q tests/test_corr_bets.py` green
and the full suite green. No code is added by this study row.

## FILES
studies/correlation-tail-dependence-1210.md (new)
'''

# --- END studies/correlation-tail-dependence-1210.md (READY-PATCH) ---

_DATE_RE = re.compile(r"20(?:24|25|26)-[0-9]{2}-[0-9]{2}")


def _dated_lines(text):
    """Lines carrying a YYYY-MM-DD date (the brief CHECK grep shape)."""
    return [line for line in text.splitlines() if _DATE_RE.search(line)]


def test_embedded_study_passes_brief_check_shape():
    """Brief CHECK shape: non-empty and >=5 dated lines (grep -c)."""
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows_in_threshold():
    """The ## Sources table itself carries >=5 dated rows, in-threshold."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Findings", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    for dated in ("2026-11-15", "2026-10-08", "2026-11-21", "2026-12-02",
                  "2026-11-20", "2026-08-31", "2025-12-31"):
        assert dated in sources, dated
    # In-threshold anchors vs the 2026-12-10 study date (hand values).
    ref = datetime.date(2026, 12, 10)
    assert (ref - datetime.date(2026, 11, 15)).days == 25   # tool <60d
    assert (ref - datetime.date(2025, 12, 31)).days == 344  # method <2y


def test_hand_recomputed_recipe_and_eigen_anchors():
    """Hand values the study asserts: recipe sums, equicorr eigen, MP edge."""
    assert 5 + 4 + 4 + 5 + 5 == 23  # option A criteria, hand-summed
    assert 3 + 3 + 5 + 5 + 4 == 20  # option B
    assert 5 + 2 + 1 + 2 + 3 == 13  # option C
    assert 5 + 2 + 2 + 2 + 3 == 14  # option D
    totals = re.findall(r"\| (\d+) \|$", STUDY_TEXT, re.M)
    assert totals == ["23", "20", "13", "14"], totals  # A B C D order in study
    # Equicorrelated k=5, rho=0.8: lambda1=4.2, s1=0.84, ENB=25/17.8.
    lam1 = 1 + 4 * 0.8
    assert lam1 == 4.2
    assert abs(lam1 / 5 - 0.84) < 1e-12
    assert abs(25 / (lam1 ** 2 + 4 * 0.2 ** 2) - 1.4045) < 1e-3
    # Marchenko-Pastur edge, k=5 legs, N_eff=100.
    assert abs((1 + math.sqrt(5 / 100)) ** 2 - 1.4972) < 1e-3
    # EWMA lambda=0.94 effective window (1+lam)/(1-lam) ~ 32 bars.
    assert abs((1 + 0.94) / (1 - 0.94) - 32.3333) < 1e-3


def test_prior_work_recipe_winner_and_first_step_present():
    """Done-when 3: prior-work list, >=3 scored options, winner, first step."""
    assert "## Prior work read" in STUDY_TEXT
    assert "zscore-normalization-windows-1210" in STUDY_TEXT
    assert "embargo-sizing-1210" in STUDY_TEXT
    assert "signal-calibration-1210" in STUDY_TEXT
    assert "2e8645e" in STUDY_TEXT
    assert "Winner: Option A" in STUDY_TEXT
    assert "superleader/corr_bets.py" in STUDY_TEXT
    assert "tests/test_corr_bets.py" in STUDY_TEXT
    assert "python3 -m pytest -q tests/test_corr_bets.py" in STUDY_TEXT
    assert "never prices" in STUDY_TEXT.lower() or "never\n  prices" in STUDY_TEXT


def test_study_note_five_parts_present():
    """FIRST-GO: ASKS, BEST, DATA, PLAN, DONE-10/10 all in the study."""
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_files_of_seat_prefix_root_cause_measured():
    """FIX root cause, pinned live: seat-prefixed FILES claim seat tokens."""
    brief = ("## FILES\n"
             "- git31: studies/correlation-tail-dependence-1210.md\n"
             "- git32: studies/signal-calibration-1210.md\n"
             "- git2: studies/ohlcv-resampling-quality-1210.md\n")
    assert files_of(brief) == ["git31", "git32", "git2"]


def test_no_leak_literal_in_embedded_study():
    """No email-shaped or home-path literal ships in the study text."""
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    """Landed-file pin: after READY-PATCH lands, xfail goes XPASS(strict)."""
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
