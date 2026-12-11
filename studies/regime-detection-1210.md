# Regime detection for intraday bars: dated sources and a ranked recipe

- Slug: `regime-detection-1210` (allocation: git47 -> regime gating for intraday bars)
- Date: 2026-12-10
- Row: t_2612101130123bac2a (SL-GOAL study)

## Question

For intraday bars (minutes-scale candles, e.g. 3-15 minute bars), which regime
detection method should gate a strategy — trailing ATR / Bollinger-band-width
percentile, ADX trend strength, Hurst exponent on returns, or a hidden Markov
model (HMM) — such that the gate is computable with past data only (no
lookahead), stable enough not to whipsaw, and provable on weeks no test saw?
The deliverable is a ranked, executable recipe, not a survey.

## Prior work read (what the fleet already holds)

Read before any outside search. Finding: **no in-repo prior work exists on any
of the four named methods.** Grep of `docs/`, `superleader/`, `tests/`,
`.agents/skills/`, `skills/`, `evals/`, `study/` finds no regime detection,
ATR, Bollinger width, ADX, Hurst, HMM, volatility-regime, or mean-reversion
content. The only near hit is an unrelated label:
`.github/workflows/study_run.yml:138` (`B4L_EXTRA_REGIME=`, an experiment-env
key, not a market regime). No `studies/` directory or study index/catalog file
exists in this repo (`README.md:15` references an engine-side
`studies/land_check.py` that is not in this checkout).

Adjacent infrastructure that this study does reuse (named, so the follow-up
builder does not re-derive it):

| Prior item | Location | What it decides for this recipe |
|---|---|---|
| Study lane dependencies | `.github/workflows/study_run.yml:102` | The study lane installs `numpy pandas matplotlib scipy ccxt optuna==5.0.0` only. No statsmodels, hmmlearn, or arch. Any recipe needing those pays a workflow dependency change. |
| Candle fetching for studies | `.github/workflows/study_run.yml:111-120`, `study/worker.py:46,125-132` | Intraday candles arrive per shard from `MANIFEST.json`; bar counts are capped by `CANDLE_CAP`. Regime windows must be sized in bars that fit the capped candle set. |
| Unseen-weeks finish line | `burst/KIT_PREAMBLE.txt:8-9`; `docs/next_rows/G-c14-held-breakthrough-count.md:1-6` | A regime gate counts only if the downstream strategy beats baseline on weeks no test saw, out of weeks old enough to read. Regime labels attracts no credit by themselves. |
| Selftest convention | `tests/test_study_worker.py:1-13` (asserts `study/worker.py --selftest` prints `selftest: 14 of 14`) | Follow-up code ships a `--selftest` with a printed `N of N` count; that is the check format for the first executable step below. |
| Closest document formats | `docs/next_rows/*.md` (INTENT/DONE WHEN/FILES/CHECK); `skills/superleader/references/verification-landing.md` (rules + Evidence list) | Section shape of this study. |

Gap researched outside the repo: dated methods and tool releases for the four
candidate detectors (percentiles, ADX, Hurst, HMM) and their intraday failure
modes. Everything load-bearing below is in the sources table.

## Sources

Age classes per the row brief: tools/models/APIs must be from the last 60 days
(after 2026-10-11); methods from the last 2 years (after 2024-12-10); proven
math any age, flagged as such. "Inside" means the source satisfies its class
threshold as of 2026-12-10.

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | Graph-Based Stock Volatility Forecasting with Effective Transfer Entropy and Hurst-Based Regime Adaptation (Fractal and Fractional 9(6):339) | 2025-05-24 | https://doi.org/10.3390/fractalfract9060339 | method (2y) - inside |
| 2 | Identifying market dynamics through the Hurst exponent (Data Science in Finance and Economics 6(1):85-120) | 2026-02-27 | https://doi.org/10.3934/DSFE.2026004 | method (2y) - inside |
| 3 | Markov and Hidden Markov Models for Regime Detection in Cryptocurrency Markets: Evidence from Bitcoin (2024-2026) (preprint) | 2026-03-11 | https://doi.org/10.20944/preprints202603.0831.v1 | method (2y) - inside; grey literature, not peer-reviewed |
| 4 | A Bollinger-Band Mean-Reversion Long Strategy on 15-Minute Perpetual Futures: Signal Construction, Quality Tiers, and Out-of-Sample Decay (preprint) | 2026-12-04 | https://doi.org/10.5281/zenodo.24807120 | method (2y) - inside; grey literature, not peer-reviewed |
| 5 | Advanced GARCH Specifications for Cryptocurrency Volatility Incorporating Asymmetry, Regime-Switching, and Long-Memory Effects (Virtual Economics) | 2025-07-31 | https://doi.org/10.34021/ve.2025.08.02(5) | method (2y) - inside |
| 6 | Cross-Asset Market Regime Detection Using Hidden Markov Models: A Framework for Real-Time Regime-Aware Risk Management (working paper) | 2026-07-29 | https://doi.org/10.2139/ssrn.6539358 | method (2y) - inside; weak source, used only as a caution (see Findings) |
| 7 | arch 9.0.0 release | 2026-11-11 | https://pypi.org/project/arch/ | tool (60d) - inside |
| 8 | scikit-learn 1.10.0 release | 2026-12-09 | https://pypi.org/project/scikit-learn/ | tool (60d) - inside |
| 9 | pandas 3.1.2 release | 2026-11-30 | https://pypi.org/project/pandas/ | tool (60d) - inside |
| 10 | numpy 2.5.5 release | 2026-11-15 | https://pypi.org/project/numpy/ | tool (60d) - inside |
| 11 | statsmodels 0.15.0 release | 2026-08-27 | https://pypi.org/project/statsmodels/ | tool - outside 60d (>60d old), inside 2y; do not count toward the 60d class |
| 12 | ruptures 1.1.10 release | 2025-09-10 | https://pypi.org/project/ruptures/ | tool - outside 60d, inside 2y; change-point alternative, not in the winning recipe |
| 13 | hmmlearn 0.3.3 release | 2024-10-31 | https://pypi.org/project/hmmlearn/ | tool - **stale** (>2y at 2026-12-10); flagged, must not be counted as fresh |
| 14 | Trend-strength and true-range definitions (ADX/ATR), New Concepts in Technical Trading Systems, 1978 | 1978 | (book) | proven math - any age, flagged |
| 15 | Markov-switching regime filter, Econometrica, 1989 | 1989 | (journal article) | proven math - any age, flagged |
| 16 | Long-range dependence in stock returns (modified rescaled-range statistic), Econometrica, 1991 | 1991 | (journal article) | proven math - any age, flagged |
| 17 | Long-term storage capacity of reservoirs (rescaled-range law), Transactions ASCE, 1951 | 1951 | (journal article) | proven math - any age, flagged |

Notes on sources: #1 and #2 are peer-reviewed and were read at the publisher
page (publication dates above). #3, #4 are preprints: their claims are used
only where the abstract states them, and #4 is used as decay evidence, not as
proof of edge. #6 makes a strong in-sample early-warning claim (a stress
signal months before a crash) of exactly the shape a smoothed, full-sample
fit produces; it is included to name the trap, not to support HMM efficacy.
Release dates #7-#13 are the PyPI `upload_time` of the current release at
research time (2026-12-10).

## Findings

### 1. Trailing percentiles of ATR and Bollinger width (the volatility level)

- ATR (source #14) and band width `(upper-lower)/mid` are both volatility
  *levels*. Raw levels are not comparable across instruments or across years
  of a 24/7 crypto market; a trailing percentile makes them comparable:
  `ATR_pct[t] = rank of ATR[t] within ATR[t-499..t]`.
- The percentile window must end at `t`. A whole-sample percentile (rank over
  all bars, past and future) is lookahead and silently inflates every
  backtest that uses it. This is the single most common defect in percentile
  gates and is a construction error, not a tuning choice.
- Two correlated vol levels are worth more than one: ATR percentile and band-width
  percentile together separate "quiet range" from "wide but calm" bars that
  either alone conflates. Source #4's intraday design (15-minute bars, ATR-ratio
  band as one of several gates) is consistent with using ATR as a *filter*
  variable rather than a signal, and its headline lesson is decay: the same
  rules that were positive for years went negative in the most recent 90 days,
  and the independent validation sample was not significant. A vol-percentile
  gate does not fix signal decay; it only stops trading a signal in the vol
  states where it historically failed.
- Intraday specifics: compute percentiles within the trading session/day, or
  exclude the first bars after a gap from the window. An overnight gap bar
  inflates one ATR value and then pollutes the trailing rank for the whole
  window (500 bars at 3-minute spacing is over a day of contamination).
  Warm-up: emit no label until the window has at least 100 bars.

### 2. ADX (trend strength, not direction)

- ADX (source #14) measures trend *strength* regardless of direction. The
  classic `ADX > 25` line is a 1978 daily-bar convention; nothing makes 25
  correct on 3-15 minute bars, where ADX(14) spans only 42-210 minutes and is
  dominated by the intraday U-shape. Treat ADX as a continuous feature
  (e.g. trend-on needs ADX in its own trailing upper band), not as a magic
  constant.
- ADX is lagging by construction (Wilder smoothing of smoothed ±DM). On short
  bars it confirms a trend that is already old. Its correct role in a gate is
  *permission* ("trend-following entries allowed"), never *trigger*
  ("enter now").
- ADX and ATR percentile are not redundant: high ADX with low ATR percentile
  is a quiet grind; low ADX with high ATR percentile is a violent range. The
  regime label needs both axes (see recipe).

### 3. Hurst exponent on returns (persistence)

- Theory (sources #16, #17): for log returns over a window, H ≈ 0.5 is a
  random walk, H > 0.5 persistent/trending, H < 0.5 anti-persistent/
  mean-reverting. Source #2 (2026-02-27) uses exactly this mapping: realized
  volatility clustered into low/moderate/high regimes, with the Hurst
  exponent as the predictor of regime persistence. Source #1 (2025-05-24)
  uses a Hurst-based regime adaptation inside a volatility-forecasting model
  and reports gains over non-adaptive variants on daily ETF data.
- The estimator is the problem on intraday bars. Rescaled-range and DFA
  estimates on 100-250 bars have wide sampling error; the #16 correction
  exists because plain R/S reads short-memory autocorrelation as long memory.
  On 3-15 minute bars, session gaps and the intraday vol U-shape further
  contaminate any window that crosses them. A Hurst value of 0.55 vs 0.45 on
  150 bars is not a reliable trend/range distinction.
- Verdict: Hurst is a *slow feature to log*, updated infrequently (e.g. every
  16 bars on a 256-bar window), with a neutral band (0.45-0.55 = undecided).
  As a standalone intraday gate it flips on estimator noise. Both dated
  peer-reviewed uses (#1, #2) are daily-bar studies; neither supports
  standalone use on minute bars.

### 4. Hidden Markov models (probabilistic regimes)

- Model (source #15): latent discrete states with a transition matrix;
  emissions here are Gaussian over features. Source #3 (2026-03-11, Bitcoin,
  grey literature) fits homogeneous and time-varying-transition HMMs and
  separates low-volatility consolidation from high-volatility turbulence;
  sources #5 (2025-07-31) similarly find regime-switching ahead of symmetric
  single-regime volatility models on cryptoasset daily returns.
- The lookahead trap is filtered vs smoothed probabilities. *Smoothed*
  probabilities at bar t use bars after t (the smoother runs backward); they
  are for labeling history, never for a live or backtested gate. The gate must
  use *filtered* (forward-only) probabilities, and the state labels must be
  assigned from training-window statistics only (e.g. "state with highest
  training emission variance = high-vol"), because EM label order is arbitrary
  and can permute between refits. Source #6's months-early crash call is the
  shape of a full-sample smoothed fit and should be read as that trap, not as
  evidence.
- Tooling reality at research time: statsmodels 0.15.0 (2026-08-27, source
  #11) exposes Markov switching with filtered and smoothed marginal
  probabilities; hmmlearn's current release is stale (source #13, 2024-10-31)
  and neither is in the study lane (`study_run.yml:102`). Using an HMM costs a
  dependency decision plus a refit/label-stability harness. That cost is only
  worth paying after a dependency-free gate exists to beat.
- Refit discipline: fit on a training window only; select state count (2-3)
  by BIC on training data with multiple seeds and reject micro-states that
  appear in <1% of training bars; refit on a fixed schedule (e.g. monthly),
  never bar-by-bar; require the winning filtered probability to clear a
  threshold (e.g. 0.6) before the gate changes state.

### Cross-cutting constraints for intraday bars

1. **Windows are in bars, regimes are in hours.** At 3-minute bars a 500-bar
   percentile window is 25 hours; at 15-minute bars it is 5 days. State the
   window in both units for the instrument in use, or the same code means
   different regimes on different feeds.
2. **Dwell beats responsiveness.** Any per-bar labeler whipsaws. Require
   hysteresis: the label changes only after 3 consecutive bars disagree, with
   a minimum dwell (e.g. 10 bars), unless the new state is extreme
   (vol percentile >= 90), which may switch immediately for risk-off.
3. **A gate is judged downstream, on unseen weeks** (`KIT_PREAMBLE.txt:8-9`).
   Report per-regime downstream PnL, label coverage, dwell-time distribution,
   and the transition matrix — on weeks no tuning test saw. A regime label
   with no downstream effect is decoration.
4. **Decay is the norm.** Source #4 is the cautionary template: years of
   positive results, then a negative trailing 90 days and an insignificant
   independent sample. The gate must be re-read on recent unseen weeks, not
   grandfathered from its tuning period.

## Ranked recipe

Criteria (each scored 1-5, higher is better; unweighted, total /30):
no-lookahead safety, intraday fit (3-15m bars, session gaps), study-lane fit
(existing numpy/pandas/scipy deps per `study_run.yml:102`; current releases
sources #9, #10), stability/dwell, interpretability/audit, validation ease.

| Option | No-lookahead | Intraday fit | Lane fit | Stability | Interpretability | Validation | Total |
|---|---|---|---|---|---|---|---|
| A. Trailing-percentile + ADX rule gate (3-state: trend / range / high-vol) | 5 | 4 | 5 | 4 | 5 | 5 | **28** |
| C. Gaussian HMM on [log-return, ATR pct, BBW pct, ADX], filtered probabilities only | 3 | 4 | 2 | 5 | 3 | 4 | **21** |
| B. Hurst-on-returns standalone gate (rolling R/S or DFA, H vs 0.5) | 4 | 2 | 5 | 2 | 4 | 3 | **20** |

**Winner: Option A, shipped first.** Option C is the challenger to build
second against A's labels on the same unseen-weeks readout. Option B is not a
gate: log `hurst_256` as a feature column from day one so a later fusion can
use the logged history without re-running the past.

### Option A specification (build this)

Per bar `t`, past data only (shift nothing into the future; every rolling
statistic ends at `t`):

1. `atr14` — Wilder-smoothed average true range, period 14.
2. `atr_pct` — percentile rank of `atr14[t]` in trailing 500 bars (min 100
   bars before any label; window computed within session, gap bars excluded).
3. `bbw` — Bollinger width (20, 2): `(upper-lower)/mid`. `bbw_pct` — same
   trailing-500 percentile construction.
4. `adx14` — Wilder ADX, period 14. `di_signed` — sign of (+DI − −DI) carries direction; ADX alone does not.
5. `hurst_256` — DFA or modified-R/S Hurst on log returns, window 256 bars,
   recomputed every 16 bars, clipped to [0, 1]. Logged only in v1.
6. Labels (before hysteresis):
   - `high_vol` if `atr_pct >= 80` and `bbw_pct >= 80`;
   - `trend` if `adx14 >= 25` and `atr_pct >= 50` and not `high_vol`;
   - `range` otherwise (`adx14 < 20` is the typical member).
   `high_vol` is a risk flag orthogonal to trend/range entries: trend and
   range strategies both stand down (or halve size) under `high_vol` unless
   their own unseen-weeks readout says otherwise.
7. Hysteresis: a label change needs 3 consecutive bars of the new label;
   minimum dwell 10 bars; exception: entering `high_vol` at percentile >= 90
   switches immediately.
8. Log every bar: timestamp, instrument, bar size, all five features, raw
   label, gated label. The log is the audit surface for the readout.

Downstream use: trend-following entries only in `trend`; mean-reversion
entries only in `range`; both blocked or size-capped in `high_vol`. The gate
never generates entries by itself.

### Option C specification (challenger, build second)

- Features: `[log_return, atr_pct-50, bbw_pct-50, adx14-25]`, scaled with
  training-window mean/std only.
- Fit: Gaussian HMM, diagonal covariance, K in {2, 3} chosen by BIC on the
  training window, 5 seeds; reject any run with a state under 1% of training
  bars. Or statsmodels Markov switching with switching variance on returns —
  pick one, not both. (Neither library is in the study lane today; adding one
  is a separate, explicit dependency row. Prefer statsmodels: release
  2026-08-27 (source #11) is fresher than hmmlearn 2024-10-31 (source #13).)
- Gate signal: **filtered** probabilities only; smoothed probabilities may be
  written to the log for post-hoc labeling but must never feed entries. Label
  states from training statistics (highest emission variance = high-vol).
  Gate changes only when the top filtered probability >= 0.6, with the same
  dwell rule as Option A.
- Refit on a fixed monthly schedule on a trailing training window; between
  refits parameters are frozen.

### Option B disposition

Do not build as a gate. Log `hurst_256` (spec above) so the fusion question —
"does H add anything inside trend/range labels?" — can be answered from
recorded history on unseen weeks instead of by re-derivation.

### Validation protocol (applies to A, then C against A)

1. Split by time: tune thresholds on the first portion only; report on later
   weeks no tuning step saw, old enough to read (per
   `docs/next_rows/G-c14-held-breakthrough-count.md`).
2. Readouts per regime: downstream PnL by label, label coverage (% bars),
   dwell-time median/p90, transition counts, and flip rate per day.
3. Ablations: gate on vs gate off for the same downstream strategy; A vs C
   labels on the same downstream strategy. A gate that does not change
   unseen-weeks PnL is removed, however plausible its labels look.
4. Re-read monthly: a regime whose downstream effect decays (source #4
   pattern) is demoted, not defended.

## Row-note equivalents (prior work / gap / first step)

- **Prior work reused:** study-lane dependency set and candle caps
  (`.github/workflows/study_run.yml:102,111-120`; `study/worker.py:46,125-132`);
  unseen-weeks finish line (`burst/KIT_PREAMBLE.txt:8-9`;
  `docs/next_rows/G-c14-held-breakthrough-count.md:1-6`); `--selftest` check
  convention (`tests/test_study_worker.py:1-13`). No in-repo regime method
  existed to reuse.
- **Gap researched:** dated evidence for percentile/ADX/Hurst/HMM regime
  gating on intraday bars, current tool release freshness, and the
  filtered-vs-smoothed and whole-sample-percentile lookahead traps
  (sources #1-#17 above).
- **First executable step (follow-up builder row, in the study/engine tree):**
  create `studies/regime_gate.py` implementing Option A exactly as specified
  (features 1-8), deterministic on fixture candles.
  Check: `python3 studies/regime_gate.py --selftest` prints
  `selftest: N of N` with N >= 6, covering at least: trailing-percentile
  no-lookahead (appending future bars does not change past labels), warm-up
  (no label before 100 bars), hysteresis/dwell, high-vol immediate switch at
  percentile >= 90, session-gap exclusion, and label stability under bar
  append. Second check for that row: the gate-off vs gate-on readout on held
  unseen weeks from the Validation protocol.

## Risks and non-goals

- Whole-sample percentiles and smoothed HMM probabilities are the two
  lookahead traps; both produce beautiful, worthless backtests.
- `ADX > 25` and `H > 0.5` are conventions, not constants of nature; every
  threshold here is a tuning parameter that must earn its place on unseen
  weeks.
- This study changes no code. The recipe names code for a follow-up row;
  landing the gate is that row's job, judged by the validation protocol
  above, not by label plausibility.
- Grey-literature sources (#3, #4, #6) are marked as such wherever relied on;
  no load-bearing claim rests on them alone.
