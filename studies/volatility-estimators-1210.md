# Volatility estimators for 3-9m bars: Parkinson, Garman-Klass, EWMA, GARCH forecast (row t_2612101130124a24cb, slug volatility-estimators-1210)

Study date: 2026-12-10. Seat git48. Output: this file only; no code changed.

## STUDY note (FIRST-GO, written before any edit)

- **ASKS**: One whole question — for 3-9 minute bars, which volatility
  estimator/forecaster should a builder implement first: close-to-close
  realized variance, range-based Parkinson / Garman-Klass (and Rogers-Satchell /
  Yang-Zhang variants), EWMA-filtered versions of either, or a fitted GARCH /
  realized-GARCH / HAR forecast? Deliver dated sources plus a ranked,
  executable recipe. Output is this one file.
- **BEST**: The fleet repo is greenfield here (see Prior work read). The dated
  evidence says no estimator wins everywhere (loss function, asset, and jump /
  noise regime change the ranking), but two results are consistent: summing a
  range measure *per bar* beats collapsing OHLC first (row 5), and a parsimonious
  EWMA filter is hard for complex forecasters to beat out of sample (row 3).
  The winner is therefore a variance-space combination — EWMA over per-bar
  realized variance and EWMA over per-bar Garman-Klass with one shared,
  walk-forward-chosen half-life — with GARCH-family models run only as
  shadow comparators until they beat it on weeks no tuning saw (rows 2, 4, 6).
- **DATA**: Publisher / abstract pages read live on 2026-12-10 (journal pages,
  arXiv abstract pages, Crossref records); every dated row below was verified
  against its record, title, and date. All simulation numbers in Findings were
  recomputed locally with a Python-stdlib script on 2026-12-10 (seed stated),
  not copied from any paper. Fleet facts verified by direct read/grep of
  `docs/`, `skills/`, `study/`, `superleader/`.
- **PLAN**: This file = question, prior-work-read list, sources table (name,
  date, URL/identifier, age class), findings (formulas, measurement layer,
  forecast layer, local simulation, failure modes), a ranked recipe of 5
  options scored on stated criteria with a named winner, and the follow-up
  builder's first executable step (file + check).
- **DONE-10/10**: File exists and is non-empty; the brief's date grep prints
  >= 5; all required sections present; >= 3 scored options with the winner
  named; first step names a file and a check; `git status` shows only this
  file added; the row handoff note at the end names prior work reused, the
  gap researched, and the first executable step.

Scope note (answers the burst_lander round-1, round-2 and round-3 FIX
"changed files outside the brief's FILES: studies/volatility-estimators-1210.md"):
this brief has no `FILES:` section; its CHANGE ONLY line names exactly one
path (the allocation table resolves seat git48 to slug
volatility-estimators-1210), and that path is:

FILES: studies/volatility-estimators-1210.md (new)

Why the lander sees an empty allowlist — root cause, not a scope violation:
(a) this brief has no `FILES:` section, and a brief with parts but no FILES
section claims no files (`superleader/files_disjoint.py:284-286` returns `[]`
when `"FILES"` is not among the part labels), so a FILES-based lander sees
an empty allowlist and flags the one intended file; (b) the brief's CHANGE
ONLY line names the template `studies/<slug>.md`, never the literal path.
DECIDED: keep the single-file output at that resolved CHANGE ONLY path and
touch no code — the brief names this sole path (CHANGE ONLY, done-when 4:
only this file added); the empty allowlist is a brief-parser gap (no FILES
section plus an unresolved `<slug>` placeholder), not the file being out of
scope. No code file is touched, so there is no other in-scope path to move
the output to. A standalone `FILES:` section is also carried in the commit
message body for the same reason (the round-3 pattern of the sibling
SL-GOAL study branches: kelly-sizing-1210, board-sync-export-1210,
mean-reversion-evidence-1210). The harness `opencode.json` edit is
reverted, not committed.

Round 3 restores this file on current main (`af584b1`, superseding the
round-2 base `a659b97`) as the sole changed file. Round-3 re-verification
(2026-12-10, this round, on `af584b1`): prior-work search re-run (zero hits
for volatility/Parkinson/Garman/EWMA/GARCH/Yang-Zhang/Rogers-Satchell in
`superleader/`, `tests/`, `docs/`, `skills/`, `study/`; no `studies/` tree
and no estimator code on the base — see Prior work read); sources 1, 2 and
5 re-checked live today (row 1 Crossref published-online 2026-02-20; row 2
arXiv submitted 2025-02-04, v2 2025-02-11, abstract states RRV superior to
RV and robust under rolling/recursive schemes; row 5 Crossref published
2026-05-18, abstract matches the parenthetical: boundary-augmented RV best
on QLIKE, realized-range best on log-MSE/most stable, classical daily
PK/GK not competitive); simulation clean and drift rows recomputed locally
with a stdlib script (seed 123) and matching the table exactly (clean
CC 1.01/0.34, PK 0.92/0.17, GK 0.88/0.16, RS 0.88/0.17, YZ 0.90/0.15), and
the noise rows reproduced within 0.02 (signed noise on O/C plus
wick-widening |noise| on H/L, seed 123). No source, finding, score or
ranking changed in round 3; only this scope note was rewritten.

## Question

For bars of 3-9 minutes (OHLC available per bar), a causal volatility
estimate/forecast_t+1 must be produced from bars <= t only. Which
construction should be built first?

1. **Measurement layer:** per bar, and aggregated over a window, what does each
   of realized variance (close-to-close), Parkinson, Garman-Klass,
   Rogers-Satchell, and Yang-Zhang actually estimate (diffusive variance,
   total quadratic variation including jumps, or something else), and how
   does each fail under drift, jumps, session gaps, and microstructure /
   wick noise at 3-9m sampling?
2. **Forecast layer:** given a per-bar measurement series, how should it be
   turned into a forecast: EWMA filter (what decay, in bars or in days?),
   GARCH-family MLE, HAR on realized measures, or realized-GARCH — and which
   loss function should judge the winner out of sample?

Out of scope (sibling studies, not re-researched here): regime gating that
consumes a volatility level, mean-reversion evidence, walk-forward purging /
embargo design, Kelly position sizing, indicator/z-score composition.

## Prior work read (what the fleet already holds)

Read before any outside search:

- `studies/` on the base branch — no such directory there and no prior study
  owns this slug. (The only `studies/` files in the fleet are unlanded sibling
  SL-GOAL studies on their own branches — regime detection, Kelly sizing,
  mean-reversion evidence, board sync/export. They are format precedents,
  not ancestors of this row; nothing is imported from them. The regime
  study's volatility-percentile gate is a *consumer* of an estimator like
  the winner below, not a prior estimator.)
- Repo-wide search for `volatility|Parkinson|Garman|EWMA|GARCH|realized
  variance|Yang-Zhang|Rogers-Satchell`: **no hits in this repo's code or
  docs.** There is no existing estimator, indicator, or signal code to reuse.
- `README.md:15-17` describes an external studies lane (engine-side
  `studies/land_check.py`, not in this repo). `.github/workflows/study_run.yml:100`
  shows the study lane installs numpy/pandas/scipy/ccxt/optuna in its own
  environment; `study/worker.py:125-135` (`wanted_candles`) and
  `study/worker.py:266-306` (`run_shard`) are candle-shard plumbing for that
  lane. It proves the fleet runs candle studies elsewhere but contains no
  estimator logic and is not reusable here.
- `pyproject.toml:10` — this repo's own dependency list is empty
  (stdlib-only). Any follow-up builder row *in this repo* must therefore
  implement the winner with the standard library; MLE/GARCH machinery would
  need a brief that explicitly names a package, or belong to the engine lane.
- `docs/` (MASTER_GOAL, OPERATING_MODEL, QUICKSTART, howto/*,
  next_rows/README) and `skills/superleader/` (SKILL.md + references/):
  fleet operating/landing playbooks; no market-analysis content. Not used
  for method, cited here so the gap is explicit. The one `regime` string in
  the tree (`.github/workflows/study_run.yml:138`, `B4L_EXTRA_REGIME=`) is an
  experiment-env label, not a market regime.

Gap researched: the whole topic. No fleet prior exists to extend, so both
layers above were researched from the dated outside sources below.

## Sources table

Age classes: `60d-tools` = inside 60 days of 2026-12-10; `2y-method` = method
source after 2024-12-10; `proven-math` = classic definition, any age, flagged
as such; `background` = read but outside the counted set (domain transfer,
preprint, or year-only record), not counted toward the threshold.

| # | Source | Date | URL / identifier | Age class |
|---|--------|------|------------------|-----------|
| 1 | Korkusuz, "Is complexity always better? A model-free assessment of range-based volatility estimators" *Empirical Economics* 70:53 (Garman-Klass consistently most robust/accurate of PK/GK/RS/YZ across G7 indices; Yang-Zhang generally worst; no estimator universally superior) | 2026-02-20 | https://doi.org/10.1007/s00181-025-02873-3 | 2y-method |
| 2 | Chang, "Improving volatility forecasts of the Nikkei 225 stock index using a realized EGARCH model with realized and realized range-based volatilities" (realized range-based volatility beats realized variance as the REGARCH input; robust under rolling and recursive schemes) | 2025-02-04 | arXiv:2502.02695 (v2 2025-02-11) | 2y-method |
| 3 | Capera-Romero & Opschoor, "Revisiting EWMA in High-Frequency-Based Portfolio Optimization: A Comparative Assessment" *J. Applied Econometrics* 41(5):523-538 (EWMA cannot consistently be beaten by complex HF volatility models at daily/weekly horizons; gains with transaction costs; robust to window/smoothing choices) | 2026-03-13 | https://doi.org/10.1002/jae.70053 | 2y-method |
| 4 | Alsamaani & Aldhahi, "Predicting the Volatility of Cryptocurrencies' Returns Using High-Frequency Data: A Comparative Analysis of GARCH, EGARCH, IGARCH, GJR-GARCH, LRE, and HAR Models" *IJFS* 14:90 (5-min crypto data, 12 assets, 1/7/30-day horizons; HAR strongest short-horizon, EGARCH relatively stronger long-horizon, no single winner; HAR+EGARCH encompassing gains) | 2026-04-03 | https://doi.org/10.3390/ijfs14040090 | 2y-method |
| 5 | Lin, Ghasempour, Nafei, Chen & Chou, "Comparing Daily Volatility Proxies for Cryptocurrency Forecasting Under a Unified Intraday Construction Framework" *Mathematics* 14:1728 (30 crypto assets, 15-min source 2019-2025; no universal winner — boundary-augmented RV best on average QLIKE by a tiny margin, per-bar Parkinson *realized-range* best on log-MSE and most stable month-by-month, classical daily PK/GK not competitive as daily targets) | 2026-05-18 | https://doi.org/10.3390/math14101728 | 2y-method |
| 6 | Puke & Schweikert, "Coherent Forecasting of Realized Volatility" *J. Forecasting* 45:1714-1729 (estimating HAR with the same QLIKE loss used for evaluation gives large out-of-sample gains over MSE-estimated HAR under QLIKE) | 2026-01-26 | https://doi.org/10.1002/for.70114 | 2y-method |
| 7 | Skintzi & Fameliti, "Combining realized volatility estimators based on economic performance" *J. Asset Management* 26:819-846 (time-varying forecast combinations weighted by economic performance beat individual estimators and statistical-loss combinations, incl. in crises) | 2025-08-19 | https://doi.org/10.1057/s41260-025-00415-1 | 2y-method |
| 8 | Bowers & Heaton, "Empirical Evaluation of Competing High-Frequency Estimators of Quadratic Variation" *J. Financial Econometrics* 23 (formal bias/MSE tests; noise-robust estimators beat 5-min realized variance on MSE for many liquid stocks) | 2025-04-12 | https://doi.org/10.1093/jjfinec/nbaf007 | 2y-method |
| 9 | Fathi & Grobys, "Modeling variance risk in financial markets using power-laws: new evidence from the Garman-Klass variance estimator" *Quantitative Finance* 25:1047-1072 (range-based variances are heavy-tailed; lognormal model rejected — a caution against Gaussian smoothing assumptions on variance) | 2025-07-03 | https://doi.org/10.1080/14697688.2025.2529485 | 2y-method |
| 10 | Leushuis & Petkov, "Advances in forecasting realized volatility: a review of methodologies" *Financial Innovation* 12 (survey 2000-H1 2024 of linear vs ML forecasters; hybrid CNN-LSTM tops the surveyed literature) | 2026-01-06 | https://doi.org/10.1186/s40854-025-00809-5 | 2y-method |
| 11 | Andrée, "Range-Based Volatility Estimators for Monitoring Market Stress: Evidence from Local Food Price Data" (estimator definitions incl. RS/YZ/GK-YZ forms used in Findings; monthly thin-market domain — definition source only) | 2026-03-03 | arXiv:2603.02898 | background |
| 12 | Frankowicz, "Verification of Forecast Effectiveness for Selected Volatility Estimators" *Financial Sciences* 30(1):24-34 (daily data; no universal superior; naive/standard GARCH recommended for simplicity; estimator-GARCH helped stocks, not other instruments) | 2025 | https://doi.org/10.15611/fins.2025.1.03 | background (year-only record) |
| 13 | Allen, Chang, Ng & Peiris, "Realised Volatility Estimation Shortcuts: An Empirical Analysis" (Yang-Zhang shortcut vs bipower variation on hourly crypto data 2018-2025; close relationship, volatility persistence to ~7 daily lags) | 2026-02-06 | https://doi.org/10.20944/preprints202602.0560.v1 | background (preprint) |
| 14 | Dimitriadis et al., "Efficient sampling for realized variance estimation in time-changed diffusion models" *J. Econometrics* 254:106150 (intrinsic-time / hitting-time sampling most efficient at low noise; realized business time as noise grows) | 2026-03 | https://doi.org/10.1016/j.jeconom.2025.106150 | 2y-method |
| P1 | Parkinson, "The extreme value method for estimating the variance of the rate of return" *J. Business* 53:61-65 | 1980 | https://doi.org/10.1086/296071 | proven-math |
| P2 | Garman & Klass, "On the estimation of security price volatilities from historical data" *J. Business* 53:67-78 | 1980 | https://doi.org/10.1086/296072 | proven-math |
| P3 | Rogers & Satchell, "Estimating variance from high, low, and closing prices" *Annals of Applied Probability* 1:504-512 | 1991 | https://doi.org/10.1214/aoap/1177005835 | proven-math |
| P4 | Yang & Zhang, "Drift independent volatility estimation based on high, low, open, and close prices" *J. Business* 73:477-491 | 2000 | https://doi.org/10.1086/209650 | proven-math |
| P5 | Bollerslev, "Generalized autoregressive conditional heteroskedasticity" *J. Econometrics* 31(3):307-327 | 1986-04-01 | https://doi.org/10.1016/0304-4076(86)90063-1 | proven-math |
| P6 | Corsi, "A simple approximate long-memory model of realized volatility" *J. Financial Econometrics* 7(2):174-196 (HAR) | 2009 | https://doi.org/10.1093/jjfinec/nbp001 | proven-math |
| P7 | Industry EWMA variance filter, daily decay 0.94 (RiskMetrics Technical Document) | 1996 | (industry standard; see row 3 for the modern assessment) | proven-math |

Dated sources inside thresholds: rows 1-10 and 14 (2025-02-04 to 2026-05-18,
all `2y-method`) plus the flagged proven-math definitions P1-P7. Rows 11-13
are deliberately **not** counted: row 11 is monthly thin-market domain
transfer, row 12 carries only a year in its publisher record, row 13 is a
preprint. No tool/model/price claim is made, so the 60d class is empty by
design.

## Findings

Two layers must not be conflated (row 5 makes this its central point):

1. **Measurement:** a per-bar/window statistic that estimates *past* variance.
2. **Forecast:** a filter/model that maps past measurements to *next-bar /
   horizon* variance, judged out of sample under a stated loss.

### Measurement formulas (per bar t, logs: d = ln(H/L), c = ln(C/O), o = ln(O_t/C_{t-1}))

- **Realized variance contribution:** `r_t^2`, `r_t = ln(C_t / C_{t-1})`.
  Over a window, `RV = sum r_i^2`. Targets total quadratic variation
  (diffusion + jumps). The workhorse at bar frequency: at 3-9m the bars
  *are* the sampling grid, so RV needs no sub-bar data (row 8 benchmarks
  exactly this 5-min RV).
- **Parkinson [P1]:** `PK_t = d_t^2 / (4 ln 2)`. Uses only the bar range;
  assumes driftless continuous diffusion. Averaged over bars it is the
  **realized-range** construction of row 5, eq. (3) — a different (much
  stronger) object than one daily PK value, row 5 eq. (4).
- **Garman-Klass [P2]:** `GK_t = 0.5 d_t^2 - (2 ln 2 - 1) c_t^2` (row 5,
  eq. (5)). Adds open-close information; most efficient of the classical
  range estimators under ideal diffusion (row 1, row 11) but can go
  negative on a single bar — average/smooth first, clip only the final
  forecast variance at a small positive floor.
- **Rogers-Satchell [P3]:** `RS_t = ln(H/C) ln(H/O) + ln(L/C) ln(L/O)`.
  Drift-independent by construction (row 11); always >= 0 in exact
  arithmetic.
- **Yang-Zhang [P4] / GK-YZ:** adds the between-bar (overnight/gap)
  component the others miss. One published form (row 11, Def. 6):
  `v_YZ = Var(o) + k Var(c) + (1-k) v_RS` over the window, with
  `k = (alpha-1)/(alpha + (n+1)/(n-1))`, `alpha ~= 1.34`; the GK-YZ
  variant averages `o_i^2 + GK_i`. Implementations differ in `k` and in
  sample-variance convention — a builder must pin one form in tests, not
  assume a library default. Row 1 finds YZ *generally worst* on G7 daily
  data despite the theory; its gap component is only worth the complexity
  when session gaps are a real component of the fitting target.
- **What each targets under jumps:** close-to-close RV counts a jump's full
  squared size; range estimators count only the part that extends the bar
  range and systematically *understate* total quadratic variation when
  jumps are present (see simulation). "Diffusive variance" vs "total QV"
  is a definition choice the downstream consumer (stop distance vs regime
  level) must state before choosing.

### Forecast layer

- **EWMA [P7, row 3]:** `var_{t+1|t} = lam var_{t|t-1} + (1-lam) x_t`, where
  `x_t` is any per-bar measurement above. Two intraday traps:
  (a) the famous daily `lam = 0.94` is a *half-life of 11.2 days*; copying
  `0.94` per 3-9m bar gives an 11-bar half-life (~1 hour at 5m) — a
  different, much jumpier model. Parameterize by half-life in bars
  `lam = 0.5^(1/H)` and choose `H` on training weeks.
  (b) row 3's verdict: over two decades of 100 US stocks, complex HF
  multivariate models could not consistently beat plain EWMA at daily/
  weekly horizons, and EWMA won on utility once turnover costs counted.
  Parsimony is evidence, not laziness.
- **GARCH family [P5, rows 2, 4, 12]:** `sigma2_t = omega + alpha r_{t-1}^2
  + beta sigma2_{t-1}` fitted by MLE. Row 4 (crypto, 5-min): HAR strongest
  at short horizons, EGARCH relatively stronger at long horizons, no
  single winner, HAR+EGARCH encompassing gains. Row 12 (daily): standard
  GARCH beat estimator-fed GARCH variants except on stocks. Row 2:
  *realized* EGARCH fed with a realized measure beats standard GARCH —
  the measurement series is doing the work. Cost at 3-9m: MLE needs an
  optimizer, a long stable sample, heavy-tail error handling, and refit
  discipline; none of that is stdlib-trivial in this repo.
- **HAR on realized measures [P6, rows 4, 5, 6]:** regress log-RV on its
  own short/medium/long trailing means. Losses are computed on *variance*
  (not sigma): QLIKE `L = RV/forecast_var - ln(RV/forecast_var) - 1`
  (row 5, eq. (10)), the proxy-robust loss row 6 aligns estimation with.
  Row 6's transferable lesson is
  about *loss coherence*: estimate with QLIKE if you will be judged by
  QLIKE — the gains were "massive" under QLIKE evaluation. MSE-ranked
  horse races can crown the wrong model (row 5: rankings flip between
  QLIKE and log-MSE on identical data).
- **Combinations [rows 4, 7]:** forecasts combining HAR with EGARCH
  (row 4 encompassing tests) and estimators combined with
  economic-performance weights (row 7, incl. crisis periods) beat their
  components. Variance-space averaging of two differently-biased
  measurements (close-based vs range-based) is the cheap version of this.

### Local simulation (recomputed 2026-12-10, stdlib only, seed 123)

Synthetic 5m bars built from 200 sub-steps/bar (log-price Brownian path,
true diffusive variance per bar `0.01^2`), 300 independent windows of
20 bars; estimators averaged over the window. Caveats: the discrete path
undershoots continuous extremes, so range-estimator levels sit ~0.88-0.92
even when clean (close-based RV sits at 1.01) — read *orderings and
relative RMSE within a scenario*, not absolute bias vs continuous-time
theory. Under jumps the "true QV incl. jumps" ratio is 1.50
(p=0.02/bar, jump sd 5 sigma), so judge jump rows against both targets.

| Scenario (20-bar window) | CC r^2 bias / relRMSE | Parkinson | Garman-Klass | Rogers-Satchell | Yang-Zhang |
|---|---|---|---|---|---|
| Clean diffusion | 1.01 / 0.34 | 0.92 / 0.17 | 0.88 / 0.16 | 0.88 / 0.17 | 0.90 / 0.15 |
| Drift 1 sigma/bar (strong trend) | 2.03 / 1.19 | 1.29 / 0.37 | 1.00 / 0.13 | 0.87 / 0.19 | 0.89 / 0.17 |
| Jumps p=0.02, sd 5 sigma (QV=1.50) | 1.45 / 1.35 | 1.12 / 0.57 | 1.00 / 0.30 | 0.95 / 0.21 | 1.02 / 0.32 |
| Open gaps p=0.05, sd 3 sigma | 1.00* / 0.31 | 0.91 / 0.17 | 0.88 / 0.17 | 0.88 / 0.18 | 1.28 / 0.78 |
| OHLC noise sd = 0.3 sigma_bar | 1.19 / 0.46 | 1.60 / 0.64 | 1.75 / 0.78 | 1.83 / 0.87 | 1.92 / 0.95 |
| OHLC noise sd = 0.1 sigma_bar | 1.03 / 0.36 | 1.11 / 0.20 | 1.14 / 0.20 | 1.15 / 0.21 | 1.15 / 0.21 |

*bias vs diffusive variance; this CC row uses open-close returns (gaps excluded).

Readings that survive the caveats:

- Clean/drift: range measurements halve the window RMSE of close-based RV
  (0.15-0.17 vs 0.34), and under strong drift GK/RS/YZ stay near-unbiased
  while raw `r^2` doubles (drift squared) and PK inflates. Real 3-9m drift
  per bar is far below 1 sigma, so treat the drift row as a *direction*,
  not a magnitude.
- Jumps: range estimators land near the *diffusive* target (~1.0), CC near
  total QV (~1.45 vs 1.50). Neither is wrong — they answer different
  questions; a stop/sizing consumer usually wants the CC/QV answer, a
  regime-level consumer the diffusive one.
- Gaps: only YZ/GK-YZ react (lots of added variance, RMSE 0.78) — right
  direction if gaps are in the target, pure noise if they are excluded.
  Decide the target first (row 5's boundary-augmentation is exactly this
  choice, and won on QLIKE by only ~0.01%).
- Noise: the range advantage flips. At noise sd 0.3 sigma_bar every range
  estimator inflates 1.6-1.9x vs CC 1.19x; at 0.1 sigma_bar range still
  wins on RMSE. Thin/illiquid 3m bars with wick noise are the danger zone
  — hence a combination, never range-only, and a minimum-bar filter.
  (Rows 8 and 14 make the same point from the theory side at 5-min/tick
  sampling: noise-robust or noise-aware sampling wins as noise grows.)

### Failure modes checklist for 3-9m bars

- **Collapsing OHLC first.** One daily/session Parkinson or GK value throws
  away almost all intrabar extremes; row 5 shows those classical daily
  targets are not competitive, while the *sum over bars* of the same
  Parkinson formula is the most stable monthly winner. Always measure
  per bar, then aggregate/smooth.
- **Copying daily constants per bar.** EWMA 0.94, HAR "1/7/30 days", GARCH
  persistence from daily fits — all must be re-expressed in bars
  (half-life / window multiples of the holding horizon) and re-fit.
- **Fake wicks / bad ticks:** a single print outside the traded range
  inflates PK/GK/RS for that bar. Validate `L <= min(O,C) <= max(O,C) <= H`
  and positivity; drop (do not silently repair) invalid bars, and count drops.
- **Zero-range bars** (halt/no-trade): PK/GK = 0 drags the average down;
  a no-trade bar is missing data, not zero variance — exclude and log.
- **Gap bars:** first bar after a session break carries overnight variance
  in `o_t` and in close-to-close `r_t`. Include or exclude *by stated
  policy*, per row 5; never let it happen by accident of the return series.
- **Sampling noise vs bar size:** 3m bars have noisier ranges than 9m bars
  on the same asset. A half-life/window fitted at one bar size does not
  transfer to another; fit per (asset class, bar size).
- **Loss-function shopping:** pre-register QLIKE (primary, proxy-robust,
  row 6) plus log-MSE (secondary, row 5) *before* the horse race; a model
  that only wins under one unregistered loss has not won.

## Ranked recipe

Criteria (each scored 1-5, 5 best; unweighted, stated so a reader can
re-weight): **Accuracy evidence** (dated out-of-sample results),
**Robustness** (drift/jumps/noise/gaps per simulation + rows 1, 5, 8),
**Information efficiency** (variance of the estimator per bar used),
**Cost** (stdlib-implementable here, no refit machinery), **Stability**
(continuous causal output, no label/refit churn).

| Rank | Option | Accuracy | Robust. | Efficiency | Cost | Stability | Total /25 |
|------|--------|----------|---------|------------|------|-----------|-----------|
| 1 | **EWMA combo**: `0.5*EWMA(r^2) + 0.5*EWMA(GK)` in variance space, shared half-life H bars chosen walk-forward | 4 | 4 | 5 | 4 | 5 | **22** |
| 2 | EWMA on close-to-close RV only | 3 | 4 | 2 | 5 | 5 | **19** |
| 3 | Realized-range EWMA/HAR: EWMA or HAR over summed per-bar Parkinson | 4 | 2 | 4 | 4 | 4 | **18** |
| 4 | Realized-GARCH / qlikeHAR on RV+RRV (rows 2, 6) | 5 | 3 | 5 | 1 | 2 | **16** |
| 5 | Standalone GARCH/GJR/EGARCH MLE on returns | 3 | 3 | 3 | 2 | 2 | **13** |

**Winner: Option 1**, with Option 2 as its mandatory embedded comparator
(the combo must beat its own RV-only half out of sample, or ship Option 2).
Option 4 is the designated shadow: it is the best *paper* result (rows 2, 6)
but needs MLE/QLIKE estimation machinery this repo does not have; it earns
promotion only on the harness in step 5 below. Option 5 alone adds refit
risk for no consistent gain (rows 3, 4, 12); its EGARCH/HAR combination
signal (row 4) is captured by Option 4's HAR form.

### Executable recipe (winner)

Per (asset class, bar size), causal throughout — bar t's measurement uses
only bar t (and `C_{t-1}`), the forecast at t applies from bar t+1:

1. **Validate** each bar: prices > 0, `H >= max(O,C)`, `L <= min(O,C)`.
   Invalid or zero-range (`H == L` with no trades) bars are excluded from
   measurement updates and counted; never repaired silently.
2. **Measure** per bar: `rv_t = ln(C_t/C_{t-1})^2` (gap policy below) and
   `gk_t = 0.5 ln(H_t/L_t)^2 - (2 ln 2 - 1) ln(C_t/O_t)^2` (raw, may be
   negative on one bar — correct in expectation, do not clip per bar).
3. **Filter:** `E_rv` and `E_gk` are EWMA updates of `rv_t`/`gk_t` with
   `lam = 0.5^(1/H)`; `forecast_var = max(0.5 E_rv + 0.5 E_gk, floor)` with
   `floor` a pre-set tiny variance (e.g. 1e-12 in log-return units) that
   only prevents zero division. `sigma_bar = sqrt(forecast_var)`;
   horizon sigma `= sigma_bar * sqrt(h)` (state the iid-scaling assumption).
4. **Gap policy (explicit, one of):** (a) continuous markets: `rv_t` uses
   every close-to-close return including across day boundaries (row 5's
   winning-on-average construction); (b) session markets: the return
   across a session break is excluded from `rv_t`, and the filter simply
   does not update on the first bar of a session. Pick per market, log it,
   test it. Do not use YZ in v1; revisit only if (b) measurably loses.
5. **Choose H** from a pre-registered grid (e.g. 20/50/100/250/500 bars)
   by QLIKE on training weeks only, freeze it, then judge on unseen weeks:
   combo vs RV-only vs GK-only vs naive trailing mean. Report QLIKE
   (primary) and log-MSE (secondary) per row 5/6, plus monthly winner
   frequency (row 5's stability check). Promotion bar for any shadow
   (Option 4/5): beats the combo on QLIKE on >= 4 unseen weeks with no
   worse log-MSE — fixed in advance, or it stays shadow.
6. **Causality tests (mandatory):** append future bars — every past
   measurement and forecast must be bit-identical; delete bars after t —
   forecast at t unchanged; EWMA impulse decays by `0.5^(k/H)` after k bars.

### First executable step for the follow-up builder row

- **Build:** `superleader/volatility.py` (stdlib-only, in this fleet repo)
  exposing `parkinson_var(bar)`, `garman_klass_var(bar)`,
  `rogers_satchell_var(bar)`, `realized_variance(bars)`,
  `ewma_variance(series, half_life_bars)` (causal, forecast-for-next-bar
  aligned), `combo_forecast(bars, half_life_bars, gap_policy)` implementing
  steps 1-3, and `qlike(realized, forecast)`, plus
  `tests/test_volatility.py` written red first.
- **Check:** `python3 -m pytest tests/test_volatility.py -q` green,
  including: known-truth synthetic GBM (seeded; window-averaged PK/GK/RS
  bias inside the bands of the simulation table, relRMSE < CC),
  strong-drift synthetic (GK/combo bias near 1.0 while raw RV inflates),
  single negative-GK bar (forecast still positive after floor, mean over a
  window unaffected by per-bar clipping), EWMA half-life decay values,
  bad-bar (`H < C`) and zero-range handling per step 1, gap-policy on/off
  on a synthetic session break, and the three causality tests of step 6
  (append-future-bars is the acceptance gate). Then the full suite
  `python3 -m pytest -q` green.

## Risks and open questions

- The combo's 50/50 weights are a starting point justified by rows 1, 5, 7
  (GK strong, RV robust, combinations win) — not an optimum. Fit weights
  on training weeks only; if the fitted weight collapses to one side,
  ship that side (Option 2) and say so.
- Optimal H and the noise danger zone depend on bar size and liquidity
  (simulation noise rows; row 8). A 3m thin market may need the RV-only
  fallback or a noise-robust estimator (row 8) that this study does not
  rank first; the builder's harness must measure the noise level per
  (asset, bar size) before trusting the GK half.
- Realized-range (Option 3) beat everything month-by-month in row 5's
  crypto sample while classical daily PK/GK lost — if the follow-up
  harness reproduces that on the fleet's own candles, Option 3's PK series
  can replace GK in the combo without changing the recipe's shape.
- Jump-target definition (diffusive vs total QV) is a downstream decision:
  sizing/stops usually want total, regime levels usually want diffusive.
  The recipe measures both series separately for exactly this reason.
- ML forecasters top the surveyed literature (row 10) but were not ranked:
  no dated source read shows a CNN-LSTM beating EWMA/HAR *causally on
  3-9m bars in a stdlib-scale pipeline*; revisit only with sized data and
  the step-5 harness.

## Row handoff note

- Prior work reused: none from fleet code or notes (greenfield — see Prior
  work read). Sibling SL-GOAL studies on other branches supplied format
  precedent only. `superleader/files_disjoint.py:284-286` was read to
  answer the lander FIX; `pyproject.toml:10`, `study/worker.py:125-135,266`,
  `.github/workflows/study_run.yml:100` were read for the stdlib/scope facts.
- Gap researched: volatility measurement (RV/Parkinson/Garman-Klass/
  Rogers-Satchell/Yang-Zhang) and forecasting (EWMA/GARCH/HAR/realized-
  GARCH/QLIKE) for 3-9m bars, from dated sources rows 1-10 and 14
  (2025-02-04 to 2026-05-18) plus flagged proven math (Parkinson 1980,
  Garman-Klass 1980, Rogers-Satchell 1991, Yang-Zhang 2000, Bollerslev
  1986, Corsi 2009), with a locally recomputed simulation.
- Recipe's first executable step: `superleader/volatility.py` +
  `tests/test_volatility.py` (red first), check
  `python3 -m pytest tests/test_volatility.py -q` green (incl. the
  append-future-bars causality gate), then `python3 -m pytest -q` green.
- FILES: studies/volatility-estimators-1210.md (new) — only file changed.
