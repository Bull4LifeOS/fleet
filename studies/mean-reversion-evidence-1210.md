# Mean-reversion evidence: ADF, Hurst, variance ratio, half-life in bars

Slug: `mean-reversion-evidence-1210` — study date: 2026-12-10.
Audience: a follow-up builder who must decide, from a trailing window of
3–9 minute bars only, whether a series/deviation is mean-reverting enough
(on the intended holding horizon) to allow a fade/mean-reversion entry.
This file is evidence and a ranked recipe only; it changes no code.

## STUDY note (5 parts, before any build)

- **ASKS:** Which statistical evidence, computed on past bars only, separates
  a genuinely mean-reverting deviation (half-life inside the holding horizon)
  from a random walk / persistent series, and what combined gate should a
  builder implement first?
- **BEST:** The combined-gate recipe in §5 (ADF + variance ratio at the fixed
  holding horizon + AR(1)/OU half-life with uncertainty + Hurst as a
  consistency check only). No single test decides.
- **DATA:** Dated methods sources in §3 (2025–2026, plus flagged proven math).
  Fleet prior work in §2: none on this topic — the gap is the whole topic.
- **PLAN:** §4 findings per test (statistic, null, reading, failure modes on
  intraday bars); §5 ranked options scored on stated criteria, winner named;
  §6 first executable step for the follow-up builder row.
- **DONE-10/10:** question answered end to end; ≥5 dated in-threshold
  sources; classic math flagged as such; ranked recipe with winner and
  first step (file + check); single-file output.

Scope note (answers the burst_lander FIX, rounds 2–3, "changed files
outside the brief's FILES: studies/mean-reversion-evidence-1210.md"):

FILES: studies/mean-reversion-evidence-1210.md (new)

Why the lander sees an empty allowlist — root cause, not a scope
violation: (a) this brief has no `FILES:` section, and a brief with
parts but no FILES section claims no files
(`superleader/files_disjoint.py:284-286` returns `[]`); (b) the brief's
CHANGE ONLY line names a template, `studies/<slug>.md`, never the
literal path — the allocation table maps this seat (git50) to slug
`mean-reversion-evidence-1210`, and substituting it gives exactly the
path above. Done-when 4 requires only this file added. DECIDED: keep
the single-file output at that resolved CHANGE ONLY path and touch no
code - the brief names this sole path twice (CHANGE ONLY, Done-when
4); the empty allowlist is a brief-parser gap (no FILES section plus
an unresolved `<slug>` placeholder), not the file being out of scope.
Sibling studies take the same position: regime detection and
volatility estimators carry the same scope note and an embedded
standalone `FILES:` line; not every sibling does (Kelly sizing and
exam pattern grading carry no lander note at all).

Round-3 re-verification (2026-12-10, this round): prior-work search
re-run on current base (§2); sources S1 (DOI resolver: title, journal,
2025) and S6 (Crossref `published-online` 2025-10-16; the MOM negative
bias past H = 0.6 is in its abstract) re-checked live today. S2–S5,
S7, S8 stand on the round-2 same-day live verification against
publisher/Crossref records (2026-12-10). No source, finding, or
ranking changed in round 3; only this scope note, §2 base facts, and
the §8 handoff were updated.

## 1. Question

For a price, spread, or rolling deviation series sampled every 3–9 minutes:

1. Does the Augmented Dickey–Fuller (ADF) test show stationarity?
2. Does the Hurst exponent show anti-persistence (H < 0.5)?
3. Does the variance-ratio (VR) test reject a random walk (VR(q) < 1)?
4. What is the half-life, in bars, of a shock / deviation decay?

And: how should the four answers be combined into one auditable gate whose
horizon matches the intended holding period, with no lookahead?

Out of scope (sibling studies, not re-researched here): z-score entry
construction, walk-forward purging/embargo and overfitting controls, regime
gating, volatility estimation, position sizing.

## 2. Prior work read (what the fleet already holds)

Searched before any outside research (`study/`, `docs/`, `skills/`,
`superleader/`, `tests/`, `evals/`, repo-wide; re-run 2026-12-10 on the
current base, HEAD `3d1ae8d`) for: mean reversion, Dickey–Fuller,
Hurst, variance ratio, half-life, Ornstein–Uhlenbeck, stationarity,
z-score, pairs trading, cointegration, unit root, random walk.

- **No prior mean-reversion material exists in this repo.** No matches for
  any term above (outside `.git`/`.agents`). The base has no `studies/`
  tree and no prior study markdown format; this file creates `studies/`
  because the brief requires it. `study/worker.py:1-6` is unrelated
  study-slot runner infrastructure, and `README.md:15-16` describes an
  external studies lane (lander/runner code not in this repo).
- **False positives only:** `.github/workflows/study_run.yml:138`
  (`B4L_EXTRA_REGIME=` is an experiment label, not a market regime);
  `skills/superleader/references/loop.md:57` and
  `skills/superleader/references/cost-routing.md:18,51` ("variance" of
  token use, not a variance-ratio test).
- **Sibling SL-GOAL studies are format precedents, not ancestors:**
  `docs/next_rows/` on this base holds board-process planner briefs
  (free-model price, restart-midturn, finish-line endpoint,
  one-goal-one-source, held-breakthrough count, S03, S07) plus
  `README.md` — none on mean reversion, and this study does not edit
  `docs/`. No sibling slug (RSI-layer composition, walk-forward/PBO,
  regime detection, volatility estimators, Kelly sizing) is an
  ancestor of this row. Those studies live on their own unlanded
  branches; nothing is imported from them beyond the single-file
  format and the lander scope note above.
  Overlap is by design boundary (§1), not by shared files. RELATION: this
  study's gate outputs (a per-window mean-reversion verdict + half-life in
  bars) are inputs those rows may consume; it does not redo their
  validation, sizing, or entry rules.
- **Process playbooks read and followed (cited, not trading evidence):**
  `skills/superleader/references/verification-landing.md:13-18`
  (executable check first), `skills/superleader/references/memory-playbook.md:13,33-34`
  (look up before building; do not redo settled work),
  `skills/superleader/references/delegation-briefs.md:19-23` (explicit
  FILES ownership; one document per row). These decide *how* the study is
  written, not any statistical claim below.

**Gap researched outside:** the four tests themselves — their statistics,
estimator bias/variability, and how recent (2025–2026) work says they
should (and should not) be combined on financial series.

## 3. Sources

Age classes per brief: **method** = last 2 years (after 2024-12-10);
**proven math** = any age, flagged as such. No tool/model/price claim in
this study depends on a 60-day source; the one software reference
implementation [S8] is classed as method. Every source below was read at
its publisher/API record; dates are publication dates, not access dates.

| # | Source (title, venue) | Date | URL / identifier | Age class | What it decides here |
|---|---|---|---|---|---|
| S1 | Random walks, Hurst exponent, and market efficiency, *Quality & Quantity* | 2025-01-24 | https://doi.org/10.1007/s11135-025-02052-7 | method | Ĥ ≠ 0.5 alone does **not** reject a random walk; Hurst estimates are highly variable and algorithm-dependent (rescaled range and wavelet estimators, simulation-checked). Hurst is demoted to a consistency check in §5. |
| S2 | Mean reversion dynamics in ESG and conventional indices: evidence from advanced analytical techniques, *SN Business & Economics* | 2026-07-17 | https://doi.org/10.1007/s43546-026-01262-x | method | Worked example of the combined evidence pack (variance ratio + Hurst + unit-root test + half-life, GARCH robustness) on daily indices 2011–2024; reported half-lives 37 and 46 **days** — a scale warning for intraday use (§4.5). |
| S3 | Mean reversion trading on the naphtha crack, *Energy Economics* | 2025-06-25 | https://doi.org/10.1016/j.eneco.2025.108620 | method | Non-parametric diffusion estimate: reversion strength rises **non-linearly** after large moves; backtests control multiple testing and transaction costs. Linear full-sample tests average over regimes (§4.5). |
| S4 | Mean Reversion and Heavy Tails: Characterizing Time-Series Data Using Ornstein–Uhlenbeck Processes and Machine Learning, *Sensors* | 2026-02-14 | https://doi.org/10.3390/s26041263 | method | OU mean-reversion rate θ can be estimated from short windows under heavy-tailed noise, but as coarse classes with mostly adjacent-class confusion — report bands, not point values (§4.4). |
| S5 | A Distribution-Free Neural Estimator for Mean Reversion, with Application to Energy Commodity Markets, *Mathematics* | 2026-04-13 | https://doi.org/10.3390/math14081302 | method | Classical mean-reversion-speed estimates are model-conditioned: different model families give different α̂ from the same series. A point half-life without its estimator and uncertainty is not evidence (§4.4). |
| S6 | Bias-Corrected Method of Moments Estimation of the Hurst Parameter…, *Journal of Risk and Financial Management* | 2025-10-16 | https://doi.org/10.3390/jrfm18100588 | method | The common MOM Hurst estimator has growing negative bias, worst as H grows beyond 0.6; estimator choice changes the verdict. Supports requiring two Hurst estimators to agree (§4.2). |
| S7 | Filtering market signals: dynamic asset allocation with momentum and hidden mean reversion, *Quantitative Finance* | 2026-03-10 | https://doi.org/10.1080/14697688.2026.2627261 | method | Short-run momentum and long-run reversion to a hidden mean coexist in one process, separated by a filter. Tests at different horizons can legitimately disagree — fix the horizon first (§4.5). |
| S8 | statsmodels 0.15.0 release and `adfuller` API reference | 2026-08-27 | https://github.com/statsmodels/statsmodels/releases/tag/v0.15.0 ; https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.adfuller.html | method (reference implementation) | ADF regression choices (`regression='c'/'ct'/'ctt'/'n'`, `autolag='AIC'/'BIC'/'t-stat'`, default maxlag `12·(nobs/100)^1/4`), MacKinnon approximate p-values and 1%/5%/10% critical values. The reference implementation a builder would otherwise copy. |
| P1 | Distribution of the Estimators for Autoregressive Time Series With a Unit Root, *JASA* | 1979-06-01 | https://doi.org/10.1080/01621459.1979.10482531 | proven math | ADF null (unit root) and its non-standard distribution; a t-ratio here is not read off a normal table. |
| P2 | Stock Market Prices Do Not Follow Random Walks: Evidence from a Simple Specification Test, *Review of Financial Studies* | 1988 | https://doi.org/10.1093/rfs/1.1.41 | proven math | Variance-ratio statistic VR(q) and its heteroskedasticity-robust z-test against the random-walk null. |
| P3 | Long-Term Memory in Stock Market Prices, *Econometrica* | 1991-09-01 | https://doi.org/10.2307/2938368 | proven math | Modified rescaled-range analysis: short memory / heteroskedasticity can inflate Ĥ — long memory must be tested against short-dependence alternatives, not assumed from Ĥ ≠ 0.5. |
| P4 | On the Theory of the Brownian Motion, *Physical Review* | 1930-09-01 | https://doi.org/10.1103/PhysRev.36.823 | proven math | Ornstein–Uhlenbeck process: exponentially decaying deviation, decay rate θ, half-life ln 2 / θ. The math behind §4.4. |
| P5 | Long-term storage capacity of reservoirs, *Transactions of the American Society of Civil Engineers* 116(1):770–799 | 1951 | https://doi.org/10.1061/TACEAT.0006518 | proven math | Original rescaled-range (R/S) statistic behind the Hurst exponent. |

## 4. Findings

### 4.1 ADF — "is there a unit root at all?"

Regression (constant case):
`Δy_t = α + β·y_{t−1} + Σ γ_i·Δy_{t−i} + ε_t`, H₀: β = 0 (unit root).
Rejecting H₀ (small p-value, or t-statistic below the Dickey–Fuller 5%
critical value, ≈ −2.86 asymptotically for the constant case [P1][S8])
means the series is stationary around a fixed mean — a *necessary*, not
sufficient, condition for mean-reversion trading.

Failure modes that matter on 3–9m bars:

- **Low power near a unit root.** An AR(1) with φ = 0.99 per bar needs a
  very long window to reject; ADF correctly says "cannot reject", and a
  builder who reads that as "no reversion" (or vice versa) misgates.
  Always pair ADF with the half-life magnitude (§4.4), never alone.
- **Lag/trend choices change the answer.** `autolag` and `regression`
  must be fixed in advance [S8]: run on the deviation series with
  `regression='c'`; a trend term answers a different question
  (trend-stationarity) and silently eats slow reversion.
- **Breaks masquerade as unit roots.** A level shift inside the window
  (session open, news) makes a mean-reverting series look like a random
  walk. Removing session-boundary bars (§4.5) is a precondition, and the
  gate must be recomputed per trailing window, not once per sample.
- ADF on the raw price level being stationary is almost meaningless for
  entry timing: the tradable object is the deviation/spread/z-numerator.

### 4.2 Hurst exponent — "how persistent / anti-persistent?" (demoted)

Rescaled-range (R/S) slope H [P5]: H < 0.5 anti-persistent, H = 0.5
uncorrelated increments, H > 0.5 persistent. The evidence against using
it as a gate is direct and recent: simulation-calibrated Ĥ ≠ 0.5 is
fully compatible with a random walk under common estimators, estimates
are highly variable and algorithm-dependent, and relying on Ĥ to reject
a random walk is explicitly "troublesome" [S1]. Estimator bias is
quantified too: method-of-moments Ĥ is increasingly negatively biased as
H passes 0.6 [S6], and plain R/S is inflated by short memory and
heteroskedasticity [P3].

Recipe consequence: **Hurst never opens a trade.** It is a veto /
consistency signal only: compute two estimators (R/S and detrended
fluctuation analysis); a persistent reading (both > ≈0.55) vetoes an
entry the other tests allowed, and a point estimate is reported with a
simulation/block-bootstrap spread, never as a bare number.

### 4.3 Variance ratio — "does variance grow linearly with horizon?"

`VR(q) = Var(r_t(q)) / (q · Var(r_t))` over q-bar returns [P2]:
VR(q) < 1 ⇒ negative autocorrelation accumulating over q bars
(mean-reverting at horizon q); VR(q) > 1 ⇒ momentum at q; VR(q) = 1 is
the random-walk benchmark. Judge with the heteroskedasticity-robust
z-statistic [P2], not the raw ratio.

Failure modes on intraday bars:

- **Microstructure bounce fakes reversion at q = 1–2.** Bid–ask bounce
  creates negative lag-1 autocorrelation in 3m bars; VR(2) < 1 there is
  not a tradable signal. Evaluate VR at the *intended holding horizon*
  q (bars held), and require the same sign at q/2 as a sanity check.
- **Scanning q then reporting the best is multiple testing.** [S3]
  controls for it in backtests; the gate must fix one q before looking,
  or correct for the scan.
- Overlapping q-bar returns are the standard estimator but their
  sampling variance must use the robust z [P2]; a non-overlapping
  robustness check should agree in sign.

VR is the strongest single horizon-matched test of the four — but [S7]
shows short-horizon momentum and long-horizon reversion coexisting, so
VR at the wrong q measures the wrong phenomenon.

### 4.4 Half-life in bars — "how fast, in units I can trade?"

AR(1)/OU deviation: `s_{t+1} − μ = φ·(s_t − μ) + η`, equivalently
`Δs_t = a + b·s_{t−1} + η` with φ = 1 + b [P4]. Half-life

> HL = −ln 2 / ln φ  (bars), φ ∈ (0,1) ⇔ b ∈ (−1,0);
> HL = ln 2 / θ for the continuous OU rate θ [P4].

HL undefined or negative (φ ≥ 1 or φ ≤ 0) ⇒ no reversion claim, full
stop. Two cautions from 2026 work: α̂/HL̂ is model-conditioned — GARCH,
jump-diffusion, and regime-switching families give different speeds from
the same series, with no principled adjudication [S5]; and from short
windows under heavy tails, θ is recoverable only coarsely (adjacent-class
confusion dominates) [S4]. Report HL **with a block-bootstrap interval**
and require the interval — not the point — to fit inside the window
budget: the estimation window should hold many half-lives
(e.g. window ≥ 20 × HL_upper), and HL_upper should be well inside the
maximum holding period, otherwise entries expire before reverting.

### 4.5 Cross-cutting findings (why the combination, and intraday rules)

1. **Horizon first, tests second** [S7][P2]: momentum at short horizons
   and reversion at long horizons coexist; fix q = max holding bars
   before computing VR/HL, and convert HL from bars to minutes only via
   the bar length — never import daily thresholds. The daily-index
   half-lives of 37–46 days in [S2] (≈ thousands of 3–9m bars) would be
   untradable intraday; that paper's value here is its *evidence pack*
   (VR + Hurst + unit-root + HL together), not its numbers.
2. **Reversion is often nonlinear/thresholded** [S3]: strength grows
   after large moves. A linear ADF/HL fit over a calm window can miss
   the only regime that pays — and can also dilute it. The gate should
   therefore be windowed (trailing) and stability-checked across
   neighbouring windows, not fitted once to a long history.
3. **No lookahead by construction:** every statistic uses trailing bars
   only; the rolling mean/std that define the deviation are trailing
   too. Removing bars across session boundaries (overnight gaps) and
   computing returns within sessions prevents gap bars from
   masquerading as huge reversion signals.
4. **Report estimator + uncertainty for every number** [S1][S4][S5][S6]:
   lag choice for ADF, both Hurst estimators, robust VR z, bootstrap
   HL interval. A bare "H = 0.42" is the failure mode [S1] documents.

## 5. Ranked recipe

Criteria (each scored 1–5, 5 best; unweighted, stated here so a reader
can re-weight): **C1** correctness on known-truth synthetic data
(random walk vs AR(1)/OU); **C2** fit to this repo's stdlib-only default;
**C3** robustness (heavy tails, breaks, microstructure noise);
**C4** auditability (every gate number reproducible from the window);
**C5** implementation effort (inverse). Horizon discipline (§4.5.1) is
required in all options and is not scored.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | **A. Combined stdlib gate** — ADF regression (OLS, BIC lags, DF critical values embedded), robust VR(q), two-estimator Hurst veto, AR(1) HL + block-bootstrap interval; all-pass gate at fixed q (§4.5 rules) | 4 | 5 | 4 | 5 | 3 | **21** | **Winner.** Every piece is elementary arithmetic; synthetic tests can pin C1 exactly. ADF p-values are approximated by statistic-vs-critical-value (documented), which is the one deliberate simplification. |
| 2 | B. statsmodels ADF + custom VR/Hurst/HL | 5 | 2 | 4 | 5 | 4 | 20 | Best statistics (MacKinnon p-values [S8]) but adds a dependency this repo's default forbids unless a follow-up brief explicitly names it. Use only if that brief allows it; gate logic identical to A. |
| 3 | C. Hurst-only gate (common practitioner shortcut) | 1 | 5 | 1 | 3 | 5 | 13 | Rejected as a gate: [S1] shows Ĥ ≠ 0.5 under a pure random walk. Retained inside A only as a veto. |
| 4 | D. ML OU-rate estimator (gradient-boosted / neural, trained on synthetic OU) | 3 | 1 | 3 | 1 | 1 | 9 | Rejected for now: [S4][S5] show coarse, training-set-dependent estimates; opaque and heavy for a stdlib repo. Revisit only with a labelled synthetic benchmark. |

### Winner gate (option A), concrete starting rules

These thresholds are *starting points for the builder's synthetic tests
to validate*, not findings imported from the sources (except where
marked). Given a trailing window of ≥ 500 bars (session breaks removed)
and a pre-fixed holding horizon q bars:

1. ADF (constant case, BIC lags) on the deviation series: statistic
   below the 5% Dickey–Fuller critical value.
2. VR(q) < 1 **and** heteroskedasticity-robust z < −1.96 [P2]; same sign
   at q/2.
3. AR(1): b ∈ (−1, 0); HL point and **bootstrap upper bound** both
   ≤ q/2 and window ≥ 20 × HL_upper.
4. Hurst veto only: R/S and DFA both > 0.55 ⇒ no trade regardless of
   1–3 [S1][S6]; otherwise Hurst is logged, not gated.
5. Stability: rules 1–3 also pass on the previous adjacent window
   (no single-window accidents).

Any undefined quantity (φ ≥ 1, HL ≤ 0, too few windows for R/S) ⇒ gate
closed. Every run logs all four statistics with their estimator settings,
per §4.5.4.

## 6. First executable step (follow-up builder row)

- **Build:** `superleader/mean_reversion_evidence.py` — stdlib-only
  functions implementing the §5 winner gate (ADF regression, robust
  VR(q), R/S + DFA Hurst, AR(1) half-life with block-bootstrap interval),
  each with a docstring stating what and why.
- **Check:** `python3 -m pytest tests/test_mean_reversion_evidence.py -q`
  with synthetic known-truth cases: seeded random walk ⇒ gate closed and
  HL undefined; AR(1) φ = 0.85 (HL ≈ 4.3 bars) ⇒ gate opens at q ≥ 9;
  OU series with heavy-tailed noise ⇒ HL interval still brackets the
  truth; persistent φ = 1.02 series ⇒ Hurst veto + ADF agrees, gate
  closed.
- **Then:** re-run the full suite (`python3 -m pytest -q`) before landing.

## 7. Limits of this study

- Thresholds in §5 are proposals to be pinned by the synthetic tests in
  §6, not literature constants — except the robust VR z-cutoff [P2] and
  the ADF critical-value reading [P1][S8].
- All four tests assume a locally stable window; §4.5.2 windows mitigate,
  not solve, regime change (deeper regime work is a sibling row).
- No claim is made that passing this gate is profitable after costs;
  [S3] is the reminder that multiple-testing control and costs decide
  that, in the sibling validation row's remit.

## 8. Row handoff note

- **Prior work reused:** none on mean-reversion/ADF/Hurst/variance-ratio/
  half-life exists in this repo (§2 — repo-wide search, no matches; the
  only hits are false positives and unrelated study-slot infrastructure).
  Reused instead: the fleet process playbooks cited in §2, the sibling
  SL-GOAL single-file study format on other branches, the round-1
  draft of this very file (commit `9f75dcc`), and the round-2 file
  (commit `95a4538`) restored as this round's base — its prior-work
  search was re-run on the current base and S1/S6 were re-verified
  live in round 3 (§2, scope note) rather than trusted.
- **Gap researched:** the whole topic — ADF, Hurst, variance ratio, and
  half-life evidence on intraday (3–9m) bars, their estimator bias and
  failure modes, and how to combine them into one horizon-matched gate
  (§3 dated sources S1–S8, 2025-01-24 to 2026-08-27, plus flagged proven
  math P1–P5: unit-root distribution 1979, variance ratio 1988,
  modified R/S 1991, Ornstein–Uhlenbeck 1930, rescaled-range 1951).
- **Recipe winner (§5, option A):** combined stdlib gate — ADF at the
  fixed holding horizon, robust VR(q), AR(1) half-life with bootstrap
  interval, Hurst demoted to a two-estimator veto — scored 21/25, ahead
  of statsmodels-ADF (20), Hurst-only (13), and ML OU estimation (9).
- **First executable step for the follow-up builder row:** build
  `superleader/mean_reversion_evidence.py` (stdlib-only winner gate,
  §5–§6) with `tests/test_mean_reversion_evidence.py`; check
  `python3 -m pytest tests/test_mean_reversion_evidence.py -q` green on
  the synthetic known-truth cases in §6 (seeded random walk ⇒ closed;
  AR(1) φ = 0.85 ⇒ opens at q ≥ 9; heavy-tailed OU ⇒ interval brackets
  truth; persistent φ = 1.02 ⇒ closed), then `python3 -m pytest -q`.
- FILES: studies/mean-reversion-evidence-1210.md (new) — only file changed.
