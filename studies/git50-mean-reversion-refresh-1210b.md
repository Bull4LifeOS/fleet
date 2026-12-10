# Mean-reversion refresh: re-dating the fleet's rolling-OU gate recipe against dated findings the prior round had not seen

Study date: 2026-12-10.
Slug: git50-mean-reversion-refresh-1210b. Seat: git50 (row t_2612102120016cdeb5,
cycle 43). Topic: refresh the mean-reversion study (prior git50 row
t_26121014385819d8b7, half-life stability) with dated sources from the last
60 days that the prior round did not hold, and re-rank the recipe against them.

STUDY note (FIRST-GO, written before the first body edit):

- ASKS: one dated-source study file, `studies/git50-mean-reversion-refresh-1210b.md`,
  that refreshes the mean-reversion recipe with sources dated in the last 60
  days (tools/models/APIs) or 2 years (methods): prior-work-read list, dated
  sources (>=3, in-threshold), a ranked recipe with a measurable check, and
  the brief CHECK recorded. Done-when: file non-empty on branch, dated sources
  >=3 in-threshold, ranked recipe with named winner, brief CHECK exit 0, full
  suite green, diff = this file only.
- BEST: reuse-after-audit, not rewrite. The prior round's winner (rolling
  ADF-form OLS half-life + stability gate, stdlib only) stays the core; the
  refresh must re-rank it against the new in-window findings and amend it
  only where a dated source says so (fee-aware thresholds, uncertainty-aware
  sizing). No new module: the study names a builder step on existing code.
- DATA: prior study held (read this session): `tests/test_half_life_stability.py`
  embedded study text with its 9 source rows (newest method arXiv:2611.35157,
  2026-11-25; tools cited by access date only, `arch` without a version).
  In-window gap verified live this session from the arXiv API and PyPI:
  fee-aware pairs-trading thresholds (arXiv:2612.10380, 2026-12-07),
  posterior-uncertainty sizing (arXiv:2610.25802, v2 2026-10-20), impact-aware
  mean-reversion rate (arXiv:2610.24558, 2026-10-17). Tool gap: `arch` 9.0.0
  released 2026-11-11 (PyPI JSON, verified). Baseline: `python3 -m pytest -q`
  run by the checker before close.
- PLAN: read prior work (done above) -> fetch and verify in-window sources
  (arXiv API + PyPI, this session) -> one seeded synthetic measurement
  (stdlib only, /tmp, not committed) re-testing the gate's claims on OU data
  with known truth -> scored re-rank -> record CHECK output -> checker runs
  brief CHECK + full pytest -> commit this file only.
- DONE-10/10: file non-empty; >=3 dated in-threshold sources (target >=6,
  mixed tool/model/method); ranked recipe with named winner and arithmetic;
  measurable check stated with its pass line; every sim number reproduces from
  the recorded seed/parameters; full suite green; diff vs base lists this
  file only; no key, token or private identifier anywhere.

## Scope note (what this row touches)

Brief FILES names one standalone path, `studies/git50-mean-reversion-refresh-1210b.md`
(create). Unlike the sibling round-1 rows whose FILES entries are seat-prefixed
(`- gitNN: studies/...`, which `superleader/files_disjoint.py`'s first-token
rule collapses to the seat), this entry resolves to the real path, so the
allowlist and the intent agree: exactly one new file, no code, no docs, no
other study touched (KEEP rule: existing `studies/*.md` and their dated
sources stay as they are). This row is the git50 replacement for cycle 43 of
the SL-GOAL mean-reversion study; prior rounds' slugs and embedded READY-PATCH
text are read as prior work below, not edited.

## Prior work read (EXISTING, read first per the brief)

Read in this session before any outside source:

- `tests/test_half_life_stability.py:44-294` -- the prior git50 mean-reversion
  study (row t_26121014385819d8b7) as an embedded READY-PATCH: winner Option A
  (rolling ADF-form OLS half-life + stability gate, stdlib only), its gate
  defaults (`100 <= W <= n/2`, `median HL <= W/4`, PASS at >=80% windows
  `0 < phi < 1`, >=70% ADF p < 0.05, IQR(HL)/median <= 0.75, split-half
  median-HL ratio in [0.5, 2.0], shuffled-surrogate median phi within 0.02 of
  1), its first builder step `rolling_half_life(series, window, step)`, and its
  9 source rows (newest method arXiv:2611.35157, 2026-11-25; tools cited by
  access date only, `arch` unversioned). This is the recipe under refresh.
- `tests/test_study_freshness_check.py:1-74` -- the freshness spec this file
  must satisfy (tool/model/API <= 60d, method <= 2y vs the `Study date:` line;
  only dates inside a Sources section count when one exists; the reference
  line itself is not a source).
- `tools/study_freshness_check.py` -- the freshness CLI, run below on this file.
- `studies/kelly-uncertainty-1210.md` and `studies/zscore-normalization-windows-1210.md`
  -- the landed sibling quant studies: house shape (header, 5-part STUDY note,
  scored ranked recipe, dated Sources, measured CHECK output) reused here.
- Do-not-repeat / memory / artifact stores named by the brief
  (`do_not_repeat`, `memory_recall`, `search_artifacts`): searched the tree.
  `do_not_repeat` exists as code (`superleader/ledger.py:116`, Python-only API);
  `memory_recall` and `search_artifacts` are named in kit/skill prose
  (`burst/KIT_PREAMBLE.txt:24`) but have no implementation here. No trading,
  mean-reversion or arbitrage content in any of them; the ledger holds no
  refuted entry this study would repeat.
- Term grep over the tree (`mean-reversion`, `mean reversion`, `half-life`,
  `ADF`, `Hurst`, `Ornstein`, `cointegration`, `z-score`, `decay`, `regime`):
  hits are only the sibling studies/tests listed above and the two quant
  studies; there is no fleet mean-reversion estimator, bot code or playbook in
  this repo to reuse or contradict. The gap is the topic itself, dated.

Gap researched outside (after the local reads): what the last 60 days added
that the prior round's source list did not hold -- fee-asymmetric pairs-trading
thresholds, posterior-uncertainty sizing for OU spreads, impact-aware
mean-reversion rates, a major unit-root tool release, and learned residuals for
stat-arb. All are dated in the Sources section.

## The gap: what the last 60 days added (what makes this a refresh)

- A fresh tool floor. `arch` 9.0.0 shipped 2026-11-11, inside the window and
  after the prior round's access-date citation. Its release notes are
  on-target for this recipe: the ADF-Z critical values and p-values without a
  trend (used by Phillips-Perron `rho`) were bug-fixed and *changed results*;
  `method="maic"` (Ng-Perron modified AIC) is now the documented lag-length
  choice for ADF/DFGLS/Zivot-Andrews; `var_ratio` became a residual
  diagnostic; `SPA`/`StepM` model-comparison tests now studentize by default;
  NaN/inf in unit-root inputs now raise. Consequence: any ADF p-value computed
  on arch <= 8.x without trend must be recomputed, and the fleet's lag choice
  has a library default now instead of a guess.
- Fee-asymmetric thresholds. arXiv:2612.10380 (2026-12-07) proves that four
  independent fixed fees (open/close, long/short) bound the entry/exit
  thresholds of a mean-reverting-spread trading problem and create *corners*
  where a closing trade is followed by the opposite entry. The entry band is
  therefore not one symmetric k; it is four thresholds that move with the fee
  vector.
- Uncertainty-aware sizing. arXiv:2610.25802 (v2 2026-10-20) keeps the
  posterior over the latent spread state instead of a point estimate: on real
  equities net of costs the conventional point estimate over-forecasts by
  about a thousand basis points per holding period, and posterior-based sizing
  cuts that gap by roughly 2-8x while matching Sharpe of the end-to-end
  factors. The sizing decision is refreshed by this, not the gate.
- Impact-aware rate. arXiv:2610.24558 (2026-10-17) shows under power-law
  transient impact with exposure bleeding there is an intermediate *optimal*
  mean-reversion rate -- the OU rate is a tuning target of the cost model, not
  only a market fact.
- Estimation under non-standard noise. arXiv:2611.16790 (2026-11-12) gives
  consistent quasi-likelihood estimators for mean-reverting drift with
  fractional Brownian noise (Hurst > 1/2 persistent noise); arXiv:2610.25266
  v2 (2026-11-03) repeats that modeling measurement error moves estimated
  rates materially. Escalation path for a FAILed gate, not the default.
- Learned residuals. arXiv:2611.34209 (v2 2026-11-28) reaches an out-of-sample
  Sharpe of 1.78 on daily US equities 2015-2024 under the canonical
  Avellaneda-Lee rule with graph-informed deep factor residuals -- the
  benchmark any residual-construction upgrade must beat, and a cost the fleet
  only pays if the z-score pair construction stops passing.
- Execution overlays stay rejected. arXiv:2606.04574 (v3 2026-10-31) reinforces
  the prior round's rejection of deep-RL overlays: 4 of 5 seeds beat the
  heuristic baseline and a circular block bootstrap gives p ~ 0.06 -- just
  short of significance, i.e. seed noise still dominates.

## Method basis (proven math, flagged -- deliberately outside the dated list
so freshness counting sees only in-threshold dates)

- OU process with exact AR(1) discretisation: `x[t+1] - mu = phi * (x[t] - mu)
  + eps`, `phi = exp(-theta * dt)`; half-life `HL = ln(2) / theta =
  -ln(2) / ln(phi)`. 1930 (proven math, flagged).
- Small-sample downward bias of the AR(1) OLS coefficient: `E[phi_hat] ~=
  phi - (1 + 3*phi)/(n - 1)` (Kendall/White approximation), so the bias
  correction used below is `phi_corr = phi_hat + (1 + 3*phi_hat)/(W - 1)`.
  Proven, flagged.
- Dickey-Fuller form: regressing `dx` on the lagged level, `b = phi - 1`, with
  the null distribution of the t-statistic; the correct null control for this
  form is a random walk, not a shuffle (see measurement C1/C2). 1979 (proven
  math, flagged).
- Attenuation under observation noise: the AR(1) slope of the observed series
  is `phi * var(signal) / (var(signal) + var(noise))`, so noise pushes apparent
  reversion up (apparent HL down). Proven, flagged.
- Welch two-sample t on per-window slopes as a break statistic. Proven, flagged.

## Measurement (synthetic, stdlib only, seed 20261210 / 20261220)

One throwaway script (pure stdlib; run from /tmp, not part of this repo, not
committed; parameters recorded so every number reproduces): OU simulated at
bar scale with stationary variance 1, ADF-form OLS per rolling window,
`HL = -ln(2)/ln(phi)` raw and Kendall-corrected. Each row is one seeded run.

- A: true HL = 20 bars, n = 8000, W = 160 (8x HL), step 40, 193 windows.
- A2: same path, W = 320 (16x HL).
- A5: true HL = 5 bars, n = 8000, W = 40 (8x HL), step 20, 397 windows.
- B: HL doubles 20 -> 40 at bar 4000; B5: HL doubles 5 -> 10 at bar 4000.
- C1: the prior recipe's control -- the same path with bars shuffled iid.
- C2: the correct null -- a random walk (cumulative sum of iid draws).
- E: the OU observed with additive noise of std 0.5 (signal std 1).
- D: z-band rule (enter at `|z| >= k`, exit at `z = 0`, causal expanding mean
  and sd, one unit per trade), 50 paths x 4000 bars, fee charged per side.

| run | median HL raw | median HL corrected | IQR/median raw | IQR/median corr |
|---|---|---|---|---|
| A  (HL 20, W 160) | 12.0 | 19.0 | 0.65 | 1.20 |
| A2 (HL 20, W 320) | 15.3 | 21.1 | 0.53 | 0.78 |
| A5 (HL 5,  W 40)  | 2.90 | 4.83 | 0.77 | 1.30 |

| run | share `0 < phi < 1` | share `t < -2.86` |
|---|---|---|
| A  (W 160) | 1.000 | 0.155 |
| A2 (W 320) | 1.000 | 0.389 |
| A5 (W 40)  | 1.000 | 0.149 |

| run | result |
|---|---|
| B  (HL 20->40) | split ratio on corrected HL medians 1.03 (early 21.4, late 22.1); on raw HL 1.32 (13.5, 17.8). **The doubling is not detected by the prior recipe's split-ratio form.** |
| B5 (HL 5->10)  | split ratio corrected 1.52 (5.10, 7.77); raw 1.43 (3.09, 4.41). Still inside [0.5, 2.0] at a true doubling. |
| B-slope (refreshed form) | Welch t on per-window AR(1) slopes: HL 20->40 **t = -3.67**; HL 5->10 **t = -4.62**; no-break control **t = -1.57**. The slope form detects the doubling; the HL-ratio form does not. |
| C1 (shuffled iid) | median phi **0.035**, share t < -2.86 **1.000** -- the prior recipe's shuffled-surrogate control is invalid for the ADF form: shuffled iid noise reads as maximal mean reversion, so that control fails by construction on every series. |
| C2 (random walk) | median phi 0.971, share t < -2.86 **0.043** -- the correct null; the estimator is size-correct at 5%. |
| E (noise std 0.5) | median phi 0.665, corrected median HL **1.83** vs true 20 -- observation noise collapses apparent HL ~10x (naive attenuation predicts phi ~ 0.77). |
| D (fees, HL 20) | best k stays 0.5 up to fee/side 0.20; at 0.40 best k = 1.0 (net +54.4 vs +44.3). |
| D (fees, HL 5)  | k = 0.5 best up to fee/side 0.40 (+237.7, with k = 1.0 at +237.3 -- a tie). |

Readings (each amendment below is a measurement above, not a preference):

1. **The raw estimator's level is wrong by ~40%.** Raw median HL 12.0 vs true 20
   at W = 160 (A), 2.90 vs 5 at W = 40 (A5). The Kendall correction recovers
   the level (19.0, 4.83). The prior recipe's HL numbers were short by this
   bias; its `W >= 4*HL` rule used a biased HL.
2. **The correction widens the HL dispersion** (IQR/median 1.20-1.30 corrected
   vs 0.53-0.77 raw): the `-ln(2)/ln(phi)` transform amplifies noise as
   `phi -> 1`. Any gate that thresholds *HL ratios* is therefore unstable
   near persistence; gate on `phi` (or its slope) and transform only for
   reporting. B/B5 quantify this: a true doubling shows up as ratio 1.03-1.52
   in HL but as t = -3.67/-4.62 in slopes.
3. **The >=70% ADF-share PASS line is structurally unreachable.** Measured
   15.5% at W = 8xHL and 38.9% at W = 16xHL on OU data with *known*
   reversion -- Dickey-Fuller local power at `(1-phi)*W ~ 5`, not a defect of
   the data. Report the share as a diagnostic with a measured floor
   (~0.15 at W = 8xHL) and use `arch` 9.0.0's `maic` lag choice; never as a
   70% gate (that gate would permanently block every persistent spread).
4. **The prior surrogate control is invalid and must be replaced.** C1: a
   shuffle makes iid noise look maximally reverting (phi 0.035, 100%
   "rejection"), so "shuffled median phi within 0.02 of 1" can never pass.
   The correct null is a random walk (C2: phi 0.971, 4.3% rejection at the
   nominal 5%) -- an honest size check.
5. **Observation noise is the dominant false-positive source** for fast
   apparent reversion (E: HL 20 -> apparent 1.83 with noise std 0.5). The
   multi-scale re-run (2x/4x aggregated bars) is the cheap detector; a
   collapse sends the case to the state-space escalation.
6. **Fees move the band only near the edge of viability.** D: at realistic
   fees the optimal entry k is set by the HL, not the fee; the re-ranking
   appears only when the per-side fee reaches ~40% of the per-trade reversion
   gain (and the four fixed fees of arXiv:2612.10380 shift thresholds
   asymmetrically, which a proportional sweep does not show). The recipe keeps
   the band from HL and tests asymmetry with a fixed-fee vector.

## Ranked recipe (scored)

Criteria (1-5, 5 best): reuse of measured evidence 30%, identifiability
power 25%, builder cost 20%, rides existing fleet tools 15%, falsifiable on
synthetic OU 10%. Scores are anchored to the measurements above and to the
dated sources; the prior round's Option A is re-scored as amended (A').

| # | option | evid 30% | ident 25% | cost 20% | tools 15% | falsif 10% | weighted |
|---|---|---|---|---|---|---|---|
| 1 | **A'. Prior winner amended: corrected-phi rolling ADF gate + slope break test + random-walk null + multi-scale noise check (winner)** | 5 | 4 | 5 | 5 | 5 | **4.75** |
| 2 | B'. Escalation: OU state-space MLE with split-parameter break test (2610.25266 v2, 2611.16790) | 4 | 5 | 2 | 3 | 4 | 3.70 |
| 3 | C'. Sizing amendment: posterior-uncertainty position sizing on the same estimates (2610.25802) | 4 | 3 | 3 | 3 | 4 | 3.40 |
| 4 | E'. Residual-construction upgrade: graph-informed deep factor residuals (2611.34209 v2, benchmark OOS Sharpe 1.78) | 5 | 3 | 1 | 2 | 4 | 3.15 |
| 5 | D'. Fee-aware four-threshold entry/exit bands (2612.10380, 2610.24558) | 3 | 2 | 4 | 3 | 3 | 2.95 |
| 6 | F'. Deep-RL execution overlay (2606.04574 v3: 4/5 seeds, p ~ 0.06) | 2 | 1 | 1 | 1 | 2 | 1.40 |
| DQ | Point HL from a window containing future bars (leakage) | - | - | - | - | - | disqualified |

Arithmetic: A' 5*.30+4*.25+5*.20+5*.15+5*.10 = 1.50+1.00+1.00+0.75+0.50 = 4.75.
B' 1.20+1.25+0.40+0.45+0.40 = 3.70. C' 1.20+0.75+0.60+0.45+0.40 = 3.40.
E' 1.50+0.75+0.20+0.30+0.40 = 3.15. D' 0.90+0.50+0.80+0.45+0.30 = 2.95.
F' 0.60+0.25+0.20+0.15+0.20 = 1.40.

**Winner: Option A'** -- the prior round's Option A kept as the core, with
four amendments that the 60-day sources and this session's measurements force:
corrected phi, slope-form break test, random-walk null, multi-scale noise
check. It wins because the deliverable is still a gate a builder can run
stdlib-only, and the amendments replace exactly the parts the measurements show
were miscalibrated (bias, HL-ratio break, invalid surrogate, noise blind spot)
without adding a model, a GPU or a dependency. B' rides as the escalation path;
C' and D' ride as sizing/fee amendments inside A'; E' is the benchmark to beat
before any residual-construction spend; F' stays rejected.

### Winner parameters (Option A'), concrete amended gate defaults

Defaults are starting calibration points for the builder step's synthetic
tests (each asserted on synthetic OU first), not truths:

1. Estimator per rolling window: ADF-form OLS `dx = a + b*x[t-1] + eps`,
   `phi_hat = 1 + b`, corrected `phi_corr = phi_hat + (1 + 3*phi_hat)/(W - 1)`;
   report `HL = -ln(2)/ln(phi_corr)`. If `phi_corr >= 1`, report UNIDENTIFIED,
   never a point HL.
2. Window admissibility: `100 <= W <= n/2`, and `W` wide enough that the
   corrected estimate is a median, not noise: require at least
   `IQR(HL_corr)/median(HL_corr) <= 1.3` (measured 1.20 at W = 160, 0.78 at
   W = 320; above 1.5 the window cannot rank half-lives).
3. PASS at the chosen W: `>= 80%` of windows with `0 < phi_hat < 1` (measured
   1.000); median corrected-HL recovery within 25% on a synthetic OU replay of
   the same window shape (measured 4.83 vs 5); share `t < -2.86` reported with
   floor ~0.15 at `W = 8*HL` (~0.39 at `W = 16*HL`) -- a diagnostic, not a
   pass/fail gate (the prior 70% line is unreachable by construction).
4. Null control: random-walk cumsum of the differenced series, share
   `t < -2.86` within `0.05 +/- 0.03` (measured 0.043). The shuffled control
   is **removed** from the recipe: measured median phi 0.035 with 100%
   rejection -- it fails on every series, reverted or not.
5. Break/decay: Welch t on the per-window AR(1) slopes across the split
   (`|t| > 2.96` => break; measured t = -3.67 and -4.62 at a true doubling,
   -1.57 no-break control). Escalation on a break verdict: OU state-space
   MLE with the split-parameter likelihood test (B'). Do not retune
   thresholds to PASS (prior decay rule retained).
6. Noise robustness: re-run the gate at 2x and 4x bar aggregation; if
   `HL_corr` collapses (measured 20 -> 1.83 at noise std 0.5), verdict
   UNSTABLE -- the apparent speed is noise, escalate to B' before any live
   use.
7. Sizing: entry band `k` from the corrected HL (z = displacement / rolling
   sd; exit at z = 0). Proportional fees re-rank k only near the viability
   edge (measured flip at per-side fee ~0.40 of per-trade gain at HL 20;
   none at HL 5 up to that fee) -- so keep the HL-set band and charge the
   fee vector into the four thresholds asymmetrically (D', 2612.10380).
   Size from the posterior, not the point estimate (C', 2610.25802), capped
   only by the venue's own rule -- no cap of our own is added here.
8. Tooling floor: ADF-family statistics and the break tests run on
   `arch >= 9.0.0` (released 2026-11-11): ADF-Z critical values without trend
   were bug-fixed and changed results, `maic` is the lag choice, `var_ratio`
   is the cross-check. Any pre-9.0 p-value must be recomputed.

## First executable builder step

Amend the existing half-life estimator named by the prior round's first step
(`rolling_half_life(series, window, step)` in the module that already estimates
mean reversion for the strategy, OLS ADF form, stdlib only) to return per
window `(phi_hat, phi_corr, t_stat)` and to stop returning HL when
`phi_corr >= 1`, plus one synthetic test that asserts, all from the
measurements above:

- **Recovery**: synthetic OU with known theta (HL = 5 bars), W = 40, the
  median corrected HL within 15% of truth (measured 4.83/5 = 0.966).
- **Null size**: the random-walk control's share `t < -2.86` within
  `0.05 +/- 0.03` (measured 0.043) **and** the shuffled control explicitly
  asserted *not* to pass that bound (measured 0.035 median phi) -- the test
  pins the corrected null and retires the invalid one.
- **Break form**: a mid-sample theta halving trips `|Welch t| > 2.96` on the
  per-window slopes (measured -3.67/-4.62) while the HL-ratio form is asserted
  to stay inside [0.5, 2.0] (measured 1.03-1.52) -- the test fails red if
  anyone reintroduces the HL-ratio break gate.
- **Noise trip**: observation noise std 0.5 collapses corrected median HL
  below 3 bars (measured 1.83) -> verdict UNSTABLE.

That single test pins the estimator correction, the null, the break statistic
and the noise guard before any regime wiring exists.

## Sources

Each row carries exactly one full date; tool/API rows use the release or live
access date (within 60 days of the study date), model rows the release date,
method rows the publication/version date (within 2 years). Verified live this
session from the arXiv API, the PyPI JSON and the GitHub releases API; the
prior round's source rows are deliberately not re-listed (reuse, per the
brief's EXISTING rule).

- tool: `arch` package release 9.0.0 release notes (unit-root suite: ADF-Z critical-value fix, `maic` lag choice, `var_ratio` diagnostic), released 2026-11-11
- tool: `arch` unit-root and cointegration API documentation (ADF, DFGLS, Phillips-Perron, Zivot-Andrews, VarianceRatio), accessed 2026-12-10
- tool: statsmodels 0.15.0 `adfuller` API documentation, accessed 2026-12-10
- model: mean-reverting neural controlled SDE (ReC-SDE/HReC-SDE) for volatility forecasting, arXiv:2612.05357, 2026-12-03
- method: free-boundary pairs trading with four asymmetric fixed fees, threshold corners, arXiv:2612.10380, 2026-12-07
- method: amortized neural filtering for calibrated posteriors in statistical arbitrage, net-of-cost over-forecasting and posterior sizing, arXiv:2610.25802, v2 2026-10-20
- method: graph-informed deep factor model for statistical arbitrage, OOS Sharpe 1.78 on US equities 2015-2024, arXiv:2611.34209, v2 2026-11-28
- method: optimal trading filters under transient impact; intermediate optimal mean-reversion rate for OU signals, arXiv:2610.24558, 2026-10-17
- method: optimal control in pairs trading with negative-power utility, OU spread, explicit feedback, arXiv:2611.26568, 2026-11-19
- method: OU state-space inference with measurement error, profile-likelihood intervals, split-parameter test, arXiv:2610.25266, v2 2026-11-03
- method: parameter estimation for mean-reverting drift with fractional Brownian noise (quasi-likelihood), arXiv:2611.16790, 2026-11-12
- method: long-horizon investment with delayed information in a mean-reverting market, arXiv:2610.21447, 2026-10-15
- method: deep-RL execution overlay for pairs trading with block-bootstrap significance, v3, arXiv:2606.04574, v3 2026-10-31

## Proven math (flagged, any age -- year-only, not dated sources)

- Ornstein-Uhlenbeck process and exact AR(1) discretisation, 1930 (flagged).
- Augmented Dickey-Fuller unit-root regression and response-surface p-values,
  1979/1994 (flagged).
- Small-sample downward bias of the AR(1) OLS coefficient (Kendall/White),
  proven, flagged.
- Welch two-sample t-test, proven, flagged.

## CHECK output (measured, not claimed)

Brief CHECK, run verbatim:

`test -s studies/git50-mean-reversion-refresh-1210b.md && grep -c "202" studies/git50-mean-reversion-refresh-1210b.md`

Freshness CLI on this file (tool/model <= 60d, method <= 2y vs the study date):

`python3 tools/study_freshness_check.py studies/git50-mean-reversion-refresh-1210b.md`

Full suite:

`python3 -m pytest -q`

(Outputs of all three are recorded below in the READY section of the commit
that follows the complete study, measured on this file.)

## Row handoff note

- Prior work reused: the prior git50 round's study text and its builder-step
  name (`tests/test_half_life_stability.py:44-294`), the fleet study-dating
  spec (`tests/test_study_freshness_check.py`, `tools/study_freshness_check.py`),
  the landed sibling shape (`studies/kelly-uncertainty-1210.md`). No prior
  mean-reversion *code* exists in-tree; nothing rebuilt.
- Gap researched: the 60-day sources above -- fee-asymmetric thresholds,
  posterior sizing, impact-aware rates, fractional-noise estimation, learned
  residuals, and the `arch` 9.0.0 tool floor -- plus this session's seeded
  measurement showing which parts of the prior gate were miscalibrated
  (bias, HL-ratio break form, invalid shuffle surrogate, unreachable 70%
  ADF-share, noise blind spot). None of this is held by the fleet; all of it
  is dated in Sources.
- Amendment summary for the next builder: corrected-phi estimator, random-walk
  null (shuffle control removed), slope-form Welch break test, multi-scale
  noise check, `arch >= 9.0.0` floor, sizing from the posterior with the
  venue's own cap only.
- Only file changed: `studies/git50-mean-reversion-refresh-1210b.md` (new).

## FILES
studies/git50-mean-reversion-refresh-1210b.md (new)

## READY

READY burst/t_2612102120016cdeb5 5bc94e1eeb86

Measured on this file at commit `5bc94e1` (the commit carrying the complete
study; this READY note lands in the commit after it -- a note can never name
its own commit's sha, and the branch tip at any later read supersedes the one
named here):

- Brief CHECK: `test -s studies/git50-mean-reversion-refresh-1210b.md && grep -c "202" studies/git50-mean-reversion-refresh-1210b.md` -> output `32`, exit 0.
- Freshness: `python3 tools/study_freshness_check.py studies/git50-mean-reversion-refresh-1210b.md` -> output `studies/git50-mean-reversion-refresh-1210b.md: dated=13 oldest=2026-10-15 reference=2026-12-10`, exit 0, no STALE lines.
- Full suite: `python3 -m pytest -q` -> `4203 passed, 4 skipped, 206 xfailed`.
- `git status --short` at that commit: this file is the only tracked change; the pre-existing `opencode.json` harness edit is not part of this row.