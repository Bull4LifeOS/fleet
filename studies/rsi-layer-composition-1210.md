# RSI layer composition to dated sources + ranked recipe

Row: `t_261210113012e6423a` (git38) — SL-GOAL study.
Slug: `rsi-layer-composition-1210`
Scope note (burst_lander round 3 FIX, answered): this file is the brief's own
deliverable file (`CHANGE ONLY studies/<slug>.md`). It is the only file changed
by this row. The brief carries no `FILES:` heading the house parser can read,
so `superleader/files_disjoint.py:284-286` returns `[]` without one and this
sole path reads as outside FILES to the lander; no repo diff can add a
board-side FILES section, and `CHANGE ONLY` names this path as the only
change. The repo had no `studies/` tree before this row, so creating that one
directory is part of landing the named file, not an extra change.

## STUDY note (5-part)

- ASKS: How should several RSI-family layers (fast RSI, stochastic RSI,
  higher-timeframe RSI confirmation) be composed into ONE entry rule, using
  causal (no-lookahead) normalization, so a follow-up builder can implement
  and test it without re-researching?
- BEST: A trailing-window rank-Gauss composite with a higher-timeframe veto
  (ranked option B below, 4.45/5 weighted). Runner-up: fixed-weight clipped
  trailing z-scores (option A, 4.30/5), required as a sensitivity run.
- DATA: Prior fleet work searched first (section 2 — no RSI/indicator work
  exists in this repo). Gap researched with 8 dated 2025–2026 sources inside
  the brief thresholds (5+ required) plus 1 flagged proven-math source.
- PLAN: Causally normalize each layer over a trailing window, combine with
  fixed pre-registered weights, require veto-layer agreement, execute no
  earlier than the next bar. First builder step in section 7.
- DONE-10/10: Sections 1–8 below — question, prior-work list, dated sources
  table, findings, scored ranking of 4 options with a named winner, the
  recipe in implementable detail, and a first executable step (file + check).

## 1. Question

Compose indicator layers — at minimum a fast RSI layer, a stochastic-RSI
layer derived from it, and a higher-timeframe (HTF) RSI confirmation layer —
into a single entry rule such that:

1. every layer value used at decision time `t` is computed only from bars
   already closed at `t` (no lookahead, no same-bar execution);
2. layers are expressed in comparable units despite different native ranges
   and shifting distributions (normalization windows specified exactly);
3. evaluation targets (forward returns) never enter any feature, statistic,
   or threshold fitted on the same data;
4. the number of tried variants is small and pre-registered, because wider
   search inflates the winner (source S8).

Out of scope: purge/embargo, CPCV and PBO validation design (sibling study
`walk-forward-pbo-1210`), regime gating (sibling `regime-detection-1210`),
volatility estimation (sibling `volatility-estimators-1210`). The recipe
names where those plug in; it does not settle them.

## 2. Prior work read (what the fleet already holds)

Searched this repo on 2026-12-10 (case-insensitive) for `RSI`, `indicator`,
`z-score`, `no-lookahead`, `walk-forward`, `lookahead`, `leakage` across
`docs/`, `skills/`, `study/`, `superleader/`, `evals/`:

| What was read / searched | Result for this topic |
|---|---|
| `docs/`, `skills/superleader/`, `superleader/`, `evals/` (grep above) | No RSI, indicator-composition, z-score, or lookahead content. Nothing to reuse, nothing to contradict. |
| `README.md:5,16,27` | The strategy backtest simulator and strategy search (parameter hunts) live in an external Engine, not this repo. This study therefore specifies the rule form and its causal tests; engine-side implementation is a follow-up row. |
| `study/worker.py` and `.github/workflows/study_run.yml:15,154` | A study runner exists (`studies/out/` convention in the Engine kit). It carries no indicator or normalization logic. |
| `skills/superleader/references/verification-landing.md` (listed, generic landing/verification discipline) | No indicator content; used only as the landing-check habit ("run the named check, paste its output"). |
| Brief allocation table (parallel SL-GOAL rows, not yet landed in this repo) | `walk-forward-pbo-1210`, `regime-detection-1210`, `volatility-estimators-1210`, `mean-reversion-evidence-1210`, `kelly-sizing-1210` own the adjacent questions. This study defers to them by name instead of duplicating. |

Conclusion: the fleet holds no prior RSI-layer work in this repo. The gap
researched below is the whole composition question; the only reuse is the
repo's study/landing mechanics and the sibling rows' scopes.

Gap researched: (a) does multi-timeframe/layered RSI beat single-timeframe
rules, (b) how should layers be normalized under distribution shift without
leaking future data, (c) which composition form (z-score, percentile,
learned model, hard AND-stack) survives regime shift with fewest parameters.

## 3. Sources (dated)

Thresholds per brief: tools/models/APIs ≤60 days (after 2026-10-11);
methods ≤2 years (after 2024-12-10); proven math any age, flagged.
All 8 dated sources re-verified live on 2026-12-10 against Crossref/OpenAlex.
Dates are publisher/Crossref dates; where OpenAlex and Crossref differ
(online vs issue month) the earlier online date is used and the discrepancy
is footnoted. 8 sources below are inside thresholds (requirement: ≥5).

| # | Name (venue) | Date | URL / identifier | Age class |
|---|---|---|---|---|
| S1 | Multi-Timeframe Relative Strength Index in Bitcoin/USDT Trading — *Computer* | 2026-12-01 * | https://doi.org/10.1109/MC.2026.3673081 | 60-day (Dec 2026) |
| S2 | Algorithmic Silver Trading via Fine-Tuned CNN-Based Image Classification and Relative Strength Index-Guided Price Direction Prediction — *Symmetry* | 2025-08-16 | https://doi.org/10.3390/sym17081338 | method ≤2y |
| S3 | Machine Learning-Based Financial Stock Market Trading Strategies Using Moving Average, Stochastic Relative Strength Index, and Price-Volume Actions — *J. Information Systems Engineering & Management* | 2025-03-28 | https://doi.org/10.52783/jisem.v10i26s.4283 | method ≤2y |
| S4 | Key technical indicators for stock market prediction — *Machine Learning with Applications* | 2025-02-28 † | https://doi.org/10.1016/j.mlwa.2025.100631 | method ≤2y |
| S5 | IN-Flow: Instance Normalization Flow for Non-stationary Time Series Forecasting — *KDD 2025 proceedings* | 2025-07-20 | https://doi.org/10.1145/3690624.3709260 | method ≤2y |
| S6 | Multi-period Normalization for Long-term Time Series Forecasting — *ICASSP 2025* | 2025-04-06 | https://doi.org/10.1109/ICASSP49660.2025.10888329 | method ≤2y |
| S7 | Feature scaling induced data leakage quantification in machine learning-based voice pathology detection — *Applied Soft Computing* | 2026-05-02 † | https://doi.org/10.1016/j.asoc.2026.115349 | method ≤2y |
| S8 | How Far Down the Backtest Leaderboard Should You Trust? Search Width, Reporting Bias, and Decision Quality — preprint | 2026-10-14 | https://doi.org/10.20944/preprints202610.1262.v1 | 60-day / method ≤2y |
| S9 | Wilder RSI definition and smoothing recursion — *New Concepts in Technical Trading Systems* (1978) | 1978 | book title above | proven math, flagged — excluded from the dated count |

\* S1: Crossref gives 2026-12 (issue month); OpenAlex `publication_date`
2026-12-01 with month precision. Cited as 2026-12-01 with this caveat.
† S4/S7: OpenAlex online date used; Crossref issue month is later
(2025-06 / 2026-08). Either date is inside the 2-year method window.

## 4. Findings

**Layering across timescales/categories helps; stacking near-duplicates does not.**
S1 reports single-timeframe RSI rules are brittle in volatile crypto markets
and presents multi-timeframe confirmation instead (its full abstract is
quoted in retrieval evidence; treat its performance claims as single-market,
not transferable). S3 combines trend (moving averages), momentum
(Stochastic RSI), and price-volume (OBV/PVT/A-D line) layers rather than
several RSI variants, and frames indicator combination as a false-signal
reducer. S4 screened 88 indicators across momentum/trend/volatility/volume
categories and used PCA dimension reduction; its lesson for this recipe is
category diversity plus de-duplication, not layer count for its own sake.

**A filter layer changes behaviour even when it is not the main signal.**
S2 uses RSI as a decision *filter* over a separate classifier: adding the
filter reduced low-confidence transactions, evaluated with expanding-window
walk-forward validation. The headline return is one asset/one model and is
not evidence for this recipe; the transferable point is the filter/veto
role and the expanding-window evaluation form.

**Normalization must adapt to shift, and must be fitted on the past only.**
S5 and S6 both address non-stationary series whose distributions shift over
time; S5 argues statistics-based fixes fail under shifts beyond simple
statistics, and S6 normalizes per period segment rather than with one global
statistic. Transferred to indicators: one global mean/std (or percentile)
fitted over the whole sample is the wrong default — use a trailing window.
S7 quantifies the leakage version of this error: scaling fitted on the whole
dataset before splitting changed measured performance materially in their
experiments (domain is voice pathology, so only the mechanism transfers:
pre-split scaling distorts evaluation, and cross-validation reduced but did
not eliminate the susceptibility). For a causal rule the equivalent mistake
is a centered window, a full-sample percentile, or stats including bars
after the decision bar.

**Search width is a cost.**
S8 (652 mechanical signals, 2010–2025, realistic spreads) finds the backtest
always overstates the winner and the overstatement grows with search width;
no shrinkage or combination rule reliably produced positive net return in
their panel. Transferred: pre-register few variants, report all of them,
and do not tune weights/thresholds per instrument. S1's Bayesian
hyperparameter optimization is exactly the kind of wide search S8 warns
about unless the search budget is counted and disclosed.

**Definitions used below are standard and causal by construction.**
S9 (flagged proven math): RSI from Wilder-smoothed average gains/losses,
`RS = avgGain/avgLoss`, `RSI = 100 − 100/(1+RS)`, smoothing factor `1/n`.
Stochastic RSI is min–max of RSI over its own trailing window. These need
no recent source; they are flagged so they are not counted toward the 5.

**What no source supports:** that any composite entry rule is profitable on
the fleet's instruments/bars. Every dated source is a different market,
asset, or domain. This study delivers the rule *form* and its causal tests;
pass/gain must be measured on unseen weeks by the follow-up row (with the
sibling walk-forward/PBO study's validation design).

## 5. Ranked options

Criteria (stated before scoring, weights sum to 1.00): no-lookahead safety
0.25 · robustness to regime shift/outliers 0.20 · cross-instrument
comparability 0.15 · few parameters / auditability / small search width
0.20 · implementation + test cost 0.10 · signal retention 0.10.
Each scored 1 (worst) – 5 (best); weighted total /5.

| Option | Form | Safety .25 | Robust .20 | Compar. .15 | Params .20 | Impl .10 | Signal .10 | Weighted |
|---|---|---|---|---|---|---|---|---|
| A. Fixed-weight clipped causal z-score | Each layer z-scored on trailing window, clip ±3, weighted sum | 4 | 4 | 4 | 5 | 5 | 4 | **4.30** |
| B. Trailing rank-Gauss composite + HTF veto | Each layer → trailing empirical percentile → Gaussian quantile (clip ±3), weighted sum, HTF veto | 4 | 5 | 5 | 5 | 3 | 4 | **4.45** |
| C. Learned model on z-scored layers | Logistic/GBM fitted walk-forward on the layers | 2 | 2 | 3 | 2 | 2 | 5 | **2.45** |
| D. Hard AND-stack of raw thresholds | RSI<30 AND StochRSI<0.2 AND HTF RSI<50 … | 5 | 2 | 2 | 4 | 5 | 2 | **3.45** |

Reading of the scores:

- B wins narrowly over A. Bounded layers (RSI 0–100, StochRSI 0–1) invite
  sigma blow-ups in z units after crashes; ranks are outlier-proof and
  directly comparable across instruments (S5/S6 adaptive-normalization
  evidence). B costs more code (tie handling, inverse-normal mapping —
  stdlib `statistics.NormalDist().inv_cdf` suffices) and loses a little
  magnitude information, hence Impl 3 / Signal 4.
- A is the mandated sensitivity run: if A and B disagree, that disagreement
  is reported, not resolved by picking the better backtest (S8).
- C's Signal 5 is in-sample only; C imports label-definition, refit-timing,
  and search-width risks that S7/S8 quantify, and it cannot be audited bar
  by bar. Deferred until B/A have a causal baseline.
- D is the most obviously causal but its thresholds are not comparable
  across instruments/regimes, and S1's brittleness finding applies directly.

**Winner: B**, with A as its pre-registered sensitivity pair. Exactly two
composite variants are tried in the follow-up row — that cap is the S8
discipline, not a tuning knob.

## 6. Recipe (winner B, implementable detail)

Timing contract (applies to every layer and statistic):

- Decision at bar `t` uses only bars closed at or before `t`.
- Execution is no earlier than bar `t+1`. In code: features are shifted by
  one bar relative to the bar they trade, or equivalently the signal at `t`
  is applied at `t+1`. No exceptions for the HTF layer.
- Forward-return labels (for evaluation only, never features) start at
  `t+1`. Any statistic fitted on data after `t` — global scaling, centered
  smoothing, full-sample percentiles, HTF bars not yet completed — is a bug,
  caught by the future-invariance test in section 7.

Layers (all causal, computed on closed bars):

1. Fast momentum: `RSI14` (Wilder, S9). Edge cases specified, not implicit:
   avgLoss = 0 and avgGain > 0 → RSI 100; both zero → RSI 50.
2. Stochastic RSI: `(RSI14 − min(RSI14, trailing 14)) / (max − min)` over
   the trailing 14 *closed* RSI values; denominator 0 → neutral 0.5.
3. HTF confirmation: `RSI14` computed on completed HTF bars only, carried
   forward unchanged until the next HTF bar closes. A partially formed HTF
   bar is never used (this is the S1 multi-timeframe layer, made causal).

Normalization (per layer, trailing, past-only):

- Window `W = 1000` closed bars, minimum `250` before any entry is allowed
  (burn-in = abstain; abstentions are counted and reported, never silently
  filled with 0 or forward-filled from the future).
- At bar `t`: empirical percentile of the layer's current value within its
  trailing `W` values ending at `t`, average ranks on ties,
  `p = (rank − 0.5) / W`; map `p` clipped to `[0.001, 0.999]` through the
  inverse normal CDF; clip result to `[−3, +3]`. These are the layer's
  rank-Gauss z units (option A replaces this step with
  `(x − trailing_mean) / trailing_std`, clipped to ±3).
- Fixed weights, pre-registered, same for every instrument:
  `C = 0.4·z_fast + 0.3·z_stoch + 0.3·z_htf`.

Entry rule:

- Long candidate: `C ≥ +1.25` AND `z_htf > 0` AND `z_fast > 0` (HTF veto).
- Short candidate: mirror image (`C ≤ −1.25`, `z_htf < 0`, `z_fast < 0`).
- Otherwise no entry. Threshold 1.25, weights, `W`, and layer periods are
  frozen for the first evaluation; changing any of them starts a new,
  counted variant (S8).

Exit (deliberately minimal, not tuned here): exit when `C` crosses 0 or the
HTF veto flips sign, whichever comes first. Position sizing, costs, and
regime gating belong to sibling rows (`kelly-sizing-1210`,
`regime-detection-1210`) and are not decided here.

Validation obligations carried into the follow-up row (design owned by
`walk-forward-pbo-1210`): expanding-window walk-forward as in S2, purged/
embargoed splits, all tried variants reported, costs included, and a
breakthrough claimed only on weeks no test saw. Until that study lands, the
follow-up row may claim causal correctness (section 7 tests) but not pass/gain.

## 7. Row note: reuse, gap, first executable step

- Prior work reused: none for RSI content (repo search in section 2 found
  no prior indicator work); reused only the repo's study/landing mechanics
  and the sibling rows' scopes by deferral.
- Gap researched: multi-timeframe/layered RSI evidence (S1–S4),
  shift-adaptive vs global normalization (S5, S6), scaling leakage (S7),
  and search-width inflation (S8) — all dated 2025-02-28 to 2026-12-01,
  inside the brief thresholds; Wilder RSI (S9) flagged proven math.
- First executable step for the follow-up builder row:
  add `superleader/rsi_layers.py` (stdlib-only: Wilder RSI, StochRSI,
  completed-HTF carry-forward, trailing rank-Gauss + clipped-z variants,
  frozen-weight composite) and `tests/test_rsi_layers.py` whose first test
  is future-invariance: perturbing or appending any bar after `t` must not
  change the composite or either veto at `t`; plus edge-case tests
  (avgLoss = 0, StochRSI denominator 0, burn-in abstention, incomplete HTF
  bar ignored). Check: `python3 -m pytest -q tests/test_rsi_layers.py`
  (red first: the future-invariance test must fail on a deliberately
  centered/global variant before the causal implementation replaces it).

## 8. Limits of this study

- No source was tested on the fleet's instruments, bar sizes, or costs;
  profitability claims in S1–S4 do not transfer.
- S5/S6 are forecasting-model normalization papers; only their
  shift-adaptivity principle is transferred, not their architectures.
- S7's effect sizes are from a non-financial domain; only the mechanism
  (fit-on-past-only) is transferred.
- S8 is a preprint (2026-10-14); its search-width result is used as a
  discipline bound (two pre-registered variants), not as a fitted parameter.
