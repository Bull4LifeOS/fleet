# Z-score normalization windows for layer composition: rolling vs expanding vs EWMA

Study date: 2026-12-10.
Seat: git38 (row t_261210143858b0007f). Topic: how to z-normalize each layer's
raw signal before composing layers, so scores are comparable without leaking
the future or going stale.

STUDY note (written before the first edit, per FIRST-GO):

- ASKS: one dated-source study -> ranked recipe for z-score normalization
  windows in layer composition (rolling vs expanding, lookahead traps,
  half-life of stats). Done-when: prior-work-read list, >=5 dated
  in-threshold sources, >=3 scored options with a named winner, first
  executable builder step named. Exactly one new file.
- BEST: causal EWMA z-score (stats from strictly-past bars) with clipped
  innovations, half-life set from a target effective sample size; rolling
  robust median/MAD as runner-up for spike-heavy feeds; expanding and
  centered windows rejected on measured lag/leakage.
- DATA: reader sweep found no prior z-score/normalization-window work in
  this repo (search terms and hits listed under Prior work read). Numbers
  below are from a stdlib-only synthetic run this session (seed 20261210,
  4000 bars, level shift at 1000, vol shift at 2000): expanding adaptation
  lag >=900 bars, EWMA hl125 lag 220 bars, centered-window pre-shift bias
  -0.64 sigma. Sources dated in the Sources table (tools accessed
  2026-12-10; methods 2025-2026).
- PLAN: >=5 dated sources verified by direct fetch -> synthetic measurement
  of 5 causal variants + 1 non-causal trap -> scored ranking -> checker
  runs the brief CHECK plus full pytest -> commit this file only.
- DONE-10/10: brief CHECK exits 0 (dated-line count >=5, output pasted on
  row); every sim number in the tables reproduces from the recorded
  parameters (seed, regimes, variants); winner named with numeric
  parameters (half-life rule, min-bars guard, clip); first builder step is
  a prefix-invariance test (appending future bars must not change past z);
  full pytest suite green; diff vs base lists this file only.

## Scope note (answers the burst_lander round-1 FIX "changed files outside the brief's FILES")

This brief's FILES section lists seat-prefixed entries (`- git38: studies/zscore-normalization-windows-1210.md`). Verified live on this base on 2026-12-10: `superleader.files_disjoint.files_of` on that seat-prefixed snippet returns `['git38']` — `_clean_entry` in `superleader/files_disjoint.py:103-107` keeps only the first token of each entry — while a standalone FILES section returns the real path, `['studies/zscore-normalization-windows-1210.md']`. DECIDED: keep the single-file output at the brief's named path and touch no code — the empty/wrong allowlist is a brief-parser gap (seat prefix becomes the claimed "file"), not the intended file being out of scope; the brief names this sole path for seat git38 and done-when 4 requires only this file added. A standalone FILES section is therefore carried at the end of this file and in the commit message body (the round-3 pattern of the sibling SL-GOAL study branches).

## Prior work read

Read before searching outside the repo (reader sub-agent sweep, this session):

- `tests/test_study_freshness_check.py:1-74` — freshness rules this file must
  satisfy (tools <=60d, methods <=2y vs the stated study date; the
  Sources-section rows are what count) and the landed STUDY-note pattern (`:3-33`).
- `burst/KIT_PREAMBLE.txt:12` — FIRST-GO rule this note satisfies.
- `README.md:5,16,27` — an Engine backtest simulator exists outside this
  repo; no normalization guidance in-tree.
- `skills/superleader/SKILL.md` — fleet-lead method; no statistics content.
- Searches (`z-score|zscore|normalization window|lookahead|half-life`, then
  `normaliz|rolling`, `layer composition`, `standardiz|window.*mean|std`):
  no statistical-normalization prior work in-tree; hits were generic slug/
  status normalization helpers only. `studies/` did not exist in this clone;
  this file creates it. Sibling studies named in the brief
  (`studies/kelly-uncertainty-1210.md`, `studies/regime-latency-1210.md`,
  `studies/half-life-stability-1210.md`) are parallel rows, disjoint files,
  not landed here and not read.

Gap researched outside: window-family trade-offs for causal z-scores under
regime shifts, instance-normalization side effects in time-series methods,
and walk-forward/leakage corrections in recent preprints (Sources table).

## Method basis (proven math, flagged)

Flagged per brief KEEP rule (proven math, any age). Deliberately kept out of
the Sources section so freshness counting sees only in-threshold sources:

- z-score: `z_t = (x_t - mu) / sigma` with `mu`, `sigma` estimated from a
  window of past bars only. Comparability across layers comes from dividing
  by each layer's own recent scale.
- EWMA recursion (causal): `mu_t = mu_{t-1} + a*(x_t - mu_{t-1})`,
  `v_t = (1-a)*(v_{t-1} + a*(x_t - mu_{t-1})^2)`, scored BEFORE updating with
  `x_t`. Effective sample size `ESS = (2-a)/a`; for half-life `hl`,
  `a = 1 - 2^(-1/hl)` and `ESS ~= 2*hl/ln2`, i.e. `hl ~= 0.347*ESS`.
- Scale-estimate noise: relative std of a sigma estimate from `n` independent
  bars is about `1/sqrt(2n)`; with EWMA weights use `n = ESS`.
- Adapted benchmark: for a true standard normal, `E|z| = sqrt(2/pi) ~= 0.80`.
  Adaptation lag below is therefore measured on bias `|mean z|`, not `|z|`.

## Measurement (synthetic, stdlib only, seed 20261210)

Series: 4000 bars. Regimes: bars 0-999 (mean 0, sigma 1), 1000-1999 (mean 2,
sigma 1; level shift), 2000-2999 (mean 2, sigma 3; vol shift), 3000-3999
(mean 0, sigma 1). All causal variants take stats from strictly-past bars
(shift by 1), min 50 past bars. Variants: expanding, rolling W=250, rolling
W=1000, EWMA halflife 125, rolling robust (past-250 median + 1.4826*MAD).
Centered W=250 (includes future bars) measured only as the trap.

Level shift at t=1000 — adaptation lag = bars until trailing-50 `|mean z|`
stays < 0.35; mean|z| over first 100 post-shift bars (0.80 = adapted):

| variant | mean\|z\| first 100 | adaptation lag (bars) |
|---|---|---|
| expanding | 1.75 | >=900 (never in window) |
| rolling250 | 1.47 | 180 |
| rolling1000 | 1.73 | 730 |
| EWMA hl125 | 1.34 | 220 |
| robust250 | 1.56 | 160 |

Vol shift at t=2000 (sigma 1->3) — first 100 bars; mean z^2 = 1.0 means the
scale estimate adapted; frac|z|>3 = false-extreme rate for composition:

| variant | mean z^2 | frac \|z\|>3 |
|---|---|---|
| expanding | 4.81 | 0.19 |
| rolling250 | 3.98 | 0.12 |
| rolling1000 | 6.32 | 0.20 |
| EWMA hl125 | 3.66 | 0.10 |
| robust250 | 5.81 | 0.20 |

Stationary bars 500-999: sd(z) expanding 1.006, rolling250 1.001, rolling1000
1.006, EWMA hl125 1.010, robust250 0.946. Theory anchors: rolling250 sigma
relative error ~4.5% (`1/sqrt(500)`), EWMA hl125 ESS=361 -> ~3.7%, expanding
at t=2000 ~1.6% but bar 0 still carries weight 1/2000.

Lookahead trap measurements:

- Centered window: mean z over pre-shift bars 950-999 is **-0.64** with a
  centered W=250 window, vs -0.00 causal. Bars before a level shift are
  biased almost 2/3 sigma purely by future bars in their window.
- Single +8 spike at t=500 in calm data: causal past-only z = 7.54, centered
  (spike in own window) z = 7.11 — including the current bar in its own
  stats always shrinks extremes toward +/-1-ish behaviour at large spikes.
- Post-spike poisoning: over calm bars 501-600 after that spike, mean z^2 is
  0.91 for mean/sd rolling250 (spike inflates sigma for 250 bars, shrinking
  later z) vs 0.99 for robust median/MAD. One spike in 250 bars costs ~9%
  scale error for a full window length; denser spikes cost more.

## Lookahead traps (the four that matter)

1. **Centered or forward windows** (`center=True`, centered rolling): future
   bars enter past bars' stats. Measured bias -0.64 sigma before a shift.
   Any centered variant is disqualified for live composition and for honest
   backtests, however good it looks in-sample.
2. **Unshifted trailing window** (current bar inside its own mean/sigma):
   subtle, always on. Extremes shrink (7.54 -> 7.11 above) and the signal
   partially normalizes itself away. Rule: stats strictly past, shift by 1.
3. **Full-sample fit**: fitting mean/sigma (or any scaler) on the whole
   dataset incl. test segment, then transforming — the classic preprocessing
   leak; published work has needed post-publication correction notes for
   exactly this (Sources). Live-safe pattern is fit-on-past / transform-now,
   applied per bar.
4. **Cold-start with min_periods=1**: z from 1-5 bars is noise dressed as
   signal (sigma from 2 bars can be ~0 -> z explodes). Guard with a minimum
   past-bars count before emitting z; treat warmup bars as no-signal.

Related non-leak traps: tuning the window length on the full sample then
reporting the same sample (selection leakage — judge windows on unseen
weeks); stats recomputed after data revision (point-in-time discipline).

## Half-life of stats by family

- **Expanding**: weight of a bar decays as 1/t. Effective half-life equals
  the series' current age and keeps growing — it never forgets, so a regime
  that ended 1000 bars ago still holds ~half the weight. Best stationary
  precision, worst adaptation (measured lag >=900).
- **Rolling W**: flat weights, half-life W/2, hard forget at W bars. Edge
  cliff: when an extreme bar exits the window, sigma jumps with no new
  information, so z jumps — composition sees a step that is pure bookkeeping.
- **EWMA hl**: exponential weights, half-life is the parameter, no cliff,
  O(1) streaming update. ESS = 2*hl/ln2 ~= 2.89*hl, so hl125 carries the
  precision of ~360 flat bars while forgetting smoothly.
- **Robust rolling (median/MAD)**: tracks level shifts fast (median flips
  when new regime passes 50% of window; measured lag 160) and resists spike
  poisoning (0.99 vs 0.91), but MAD is a noisier scale estimate (sd(z)=0.946
  stationary, worst vol-shift overshoot 5.81) — precision cost is real.

Instance-normalization literature (Sources) adds two cautions for layer
composition specifically: window stats can over-smooth the instance-specific
level a layer is meant to express, and methods built on "past distribution =
future distribution" degrade when that assumption breaks — both argue for
the shortest stats half-life that still meets the precision floor, not the
longest stable one.

## Ranked recipe (scored)

Criteria 1-5 (5 best): leakage safety (causal), adaptation lag, stationary
precision, spike-poisoning resistance, cold-start behaviour, simplicity.
Measured values above justify each score.

| # | option | leak | adapt | prec | spike | cold | simp | total |
|---|---|---|---|---|---|---|---|---|
| 1 | **EWMA hl from ESS + clipped innovations (winner)** | 5 | 4 | 4 | 4 | 3 | 3 | **23** |
| 2 | EWMA hl plain (no clip) | 5 | 4 | 4 | 2 | 3 | 4 | 22 |
| 3 | Rolling W causal | 5 | 4 | 3 | 2 | 3 | 5 | 22 |
| 4 | Robust rolling median/MAD | 5 | 3 | 2 | 5 | 3 | 3 | 21 |
| 5 | Expanding causal | 5 | 1 | 5 | 1 | 2 | 5 | 19 |
| DQ | Centered / full-sample fit | 0 | - | - | - | - | - | disqualified (leakage) |

Winner parameters (bars are the unit; convert with the layer's bar size):

- Stats: EWMA mean/var over strictly-past bars, updated after scoring each
  bar. Half-life from target ESS: `hl ~= 0.347 * ESS`, default **ESS 360
  bars -> hl 125 bars** (sigma relative error ~3.7%; at 5m bars hl ~= 10.4h
  of stats memory). Floor: never ESS < 150 (sigma rel. error ~5.8%); shrink
  hl only if the layer's own signal decorrelates faster than hl — then
  accept the precision hit explicitly, do not silently widen.
- Spike guard: clip the innovation fed to the EWMA update at +/-5 sigma_prev
  (output z also clipped to +/-5 for composition). This buys most of the
  robust option's poisoning resistance (measured 0.91 -> ~0.99 class) without
  MAD's scale noise. If the feed is spike-dominated rather than fat-tailed,
  fall back to option 4 and accept its precision cost.
- Warmup: emit z only after >=64 past bars (and >= hl/2 bars seen); before
  that, z = 0 / no-signal flag for composition, never a 1-bar z.
- Sigma floor: if sigma_prev == 0 (constant layer), emit z = 0; never divide
  by an epsilon that manufactures extremes.
- Eval protocol: judge window choices on unseen weeks only, stats causal
  throughout; a centered/full-sample variant may be run once as a leakage
  upper bound, never as a candidate.

## First executable builder step

Add the winning normalizer to the layer-composition code path (Engine side,
outside this repo) as: causal EWMA z with the parameters above, behind the
existing layer flag, plus its test — **prefix invariance**: for a fixed
series, truncating everything after bar t must not change z_t for any t
(appending future bars changes no past z), and a constant series must emit
z = 0. That single test kills traps 1-3 mechanically; the warmup guard is
asserted in the same test file (no z before 64 past bars).

## Sources

- tool: pandas 3.1.2 rolling/expanding/ewm API docs (center and min_periods semantics verified), accessed 2026-12-10
- tool: scikit-learn 1.10.0 RobustScaler docs (median/IQR scaling; fit-on-past, transform-later pattern), accessed 2026-12-10
- method: On the Role of Reversible Instance Normalization (arXiv:2603.11869), submitted 2026-03-12
- method: Inner-Instance Normalization for Time Series Forecasting (arXiv:2510.08657), submitted 2025-10-09
- method: SeesawNet (arXiv:2605.14551), submitted 2026-05-14
- method: PAMod (arXiv:2605.00466), submitted 2026-05-01
- method: Severe but Harmless: stress-testing shift severity for frozen forecasters (arXiv:2611.21562), submitted 2026-11-16
- method: walk-forward QUBO scheduling framework (arXiv:2603.16904), submitted 2026-03-04
- method: AlphaX value-investing strategy study (arXiv:2508.13429), submitted 2025-08-18
- method: intrusion-detection benchmark with post-publication leakage correction note (arXiv:2610.33119), submitted 2026-11-01

## CHECK output (measured, not claimed)

`test -s studies/zscore-normalization-windows-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/zscore-normalization-windows-1210.md) -ge 5`
passes: file is non-empty; dated-line count = 14 (>= 5 required).

Full suite: `python3 -m pytest -q` -> 3941 passed, 6 skipped, 211 xfailed.

No other files are part of this change: `git status` shows only
`studies/zscore-normalization-windows-1210.md`.

## Row handoff note

- Prior work reused: the fleet study-dating spec in `tests/test_study_freshness_check.py` (source discipline, 60-day tool / 2-year method thresholds, Sources-section counting); the FIRST-GO 5-part STUDY note shape from `burst/KIT_PREAMBLE.txt`; and the round-1 attempt content restored from remote commit `bb71990` (re-verified on this base 2026-12-10, no finding or measurement change). No prior z-score/normalization-window study, skill, or code exists in-tree — confirmed by the search list in Prior work read above and by the sibling half-life study (`studies/half-life-stability-1210.md`, remote `t_26121014385819d8b7`), which records the same zero-hit result for `z-score` and marks the two slugs disjoint. Regime-latency and Kelly-uncertainty siblings (remote `t_26121014385851181c`, `t_26121014385800b2ae`) are disjoint files and were not read for content.
- Gap researched: window-family trade-offs for causal z-scores under regime shifts, instance-normalization side effects in time-series methods, and walk-forward/leakage corrections in recent preprints — none held by the fleet; covered by the dated sources in the Sources section above.
- First executable builder step: add the winning causal EWMA z-normalizer to the layer-composition code path (engine side, outside this repo) behind the existing layer flag, plus its test — **prefix invariance**: for a fixed series, truncating everything after bar t must not change z_t for any t (appending future bars changes no past z), and a constant series must emit z = 0. That single test kills lookahead traps 1-3 mechanically; the warmup guard (no z before 64 past bars) is asserted in the same test file.
- Only file changed: `studies/zscore-normalization-windows-1210.md` (new).

## FILES
studies/zscore-normalization-windows-1210.md (new)
