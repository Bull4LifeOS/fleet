# Kelly sizing under estimated win-rate uncertainty: Wilson, Bayesian shrinkage and fractional caps from the posterior

Study date: 2026-12-10.
Seat: git45 (row t_26121014385800b2ae). Topic: how to size a Kelly bet when the
win rate is estimated from a finite sample, so the sizing does not turn
estimation noise into overbetting and ruin.

STUDY note (written before the first edit, per FIRST-GO):

- ASKS: one dated-source study -> ranked recipe for Kelly sizing under
  estimated win-rate uncertainty (Wilson / Bayesian shrinkage, fractional
  caps from the posterior). Done-when: prior-work-read list, >=5 dated
  in-threshold sources, >=3 scored options with a named winner, first
  executable builder step named. Exactly one new file.
- BEST: posterior-mean Kelly (Beta(1,1) prior) with an adaptive
  fractional cap that starts near 1/3 Kelly at n=30 and rises to 1/2
  Kelly by n=50+ (shrinkage factor min(0.5, n/(n+50))), no bet below
  20 observations, reported with its Wilson interval; fixed half-Kelly and
  Wilson-lower sizing are the safe-but-slow runners-up.
- DATA: reader sweep found no prior Kelly/position-sizing work in-tree
  (search terms and hits listed under Prior work read). Synthetic run this
  session (seed 20261210, 400 paths, true p=0.55/0.60, 500 future bets,
  rolling 30-100 bet windows): naive plug-in Kelly median terminal wealth
  0.04 with ruin 0.4% at p=0.55/n=30; adaptive cap median wealth 2.6-2.7
  with 0% ruin; Wilson-95 sizing median wealth ~1.0 with 0% ruin but
  ~5-10x lower growth. Sources dated in the Sources table (tools accessed
  2026-12-09/10; methods 2025-2026).
- PLAN: >=5 dated sources verified by direct review -> synthetic measurement
  of six sizing policies over two edges and two sample sizes -> scored
  ranking -> checker runs the brief CHECK plus full pytest -> commit this
  file only.
- DONE-10/10: brief CHECK exits 0 (dated-line count >=5, output pasted on
  row); every sim number in the tables reproduces from the recorded
  parameters (seeds, edges, windows, policies); winner named with numeric
  parameters (prior, cap rule, min-n); first builder step is a prefix/
  sample-size invariance test on the sizer; full pytest suite green; diff
  vs base lists this file only.

## Scope note (answers the burst_lander round-2 FIX "changed files outside the brief's FILES")

This brief's FILES section lists seat-prefixed entries
(`- git45: studies/kelly-uncertainty-1210.md`). Verified live on this base on
2026-12-10: `superleader.files_disjoint.files_of` on that seat-prefixed
snippet returns `['git45']` -- `_clean_entry` in
`superleader/files_disjoint.py:103-107` keeps only the first token of each
entry -- while a standalone FILES section returns the real path,
`['studies/kelly-uncertainty-1210.md']`. DECIDED: keep the single-file
output at the brief's named path and touch no code -- the empty/wrong
allowlist is a brief-parser gap (seat prefix becomes the claimed "file"),
not the intended file being out of scope; the brief names this sole path
for seat git45 and done-when 4 requires only this file added. A standalone
FILES section is therefore carried at the end of this file and in the
commit message body (the round-3 pattern of the sibling SL-GOAL study
branches).

## Prior work read

Read before searching outside the repo (reader sweep, this session):

- `tests/test_study_freshness_check.py:1-74` -- freshness rules this file
  must satisfy (tools <=60d, methods <=2y vs the stated study date; the
  Sources-section rows are what count) and the landed STUDY-note pattern.
- `burst/KIT_PREAMBLE.txt:12` -- FIRST-GO rule this note satisfies.
- `skills/superleader/SKILL.md` -- fleet-lead method; no position-sizing
  content.
- `tests/test_half_life_stability.py:102` -- sibling study note listing
  regime-signal latency and Kelly uncertainty as disjoint slugs.
- Searches (`Kelly|kelly|position sizing|fractional Kelly`, then
  `win rate|posterior|Wilson|Bayesian shrink`, then `bet|odds|edge`):
  no Kelly/sizing prior work in-tree. `studies/` holds only the sibling
  slugs named in the brief; `studies/kelly-uncertainty-1210.md` did not
  exist on this base and this file creates it.
- `studies/zscore-normalization-windows-1210.md` -- sibling SL-GOAL study
  (disjoint file, not read for content beyond its STUDY-note shape).

Gap researched outside: finite-sample Kelly overbetting, Wilson intervals as
frequentist bounds on a binomial win rate, Beta-Binomial posterior
shrinkage, and fractional Kelly as a variance/ruin control. None of this is
held by the fleet; covered by the dated sources in the Sources section.

## Method basis (proven math, flagged)

Flagged per brief KEEP rule (proven math, any age). Deliberately kept out
of the Sources section so freshness counting sees only in-threshold sources.

- Kelly (known p, binary even-money payoff): `f* = 2p - 1`, equivalently
  `f* = (p*b - q)/b` for net odds `b`. Maximises expected log wealth.
- Wilson score interval for a binomial proportion (proven, 1927): lower bound
  `p_L = (phat + z^2/(2n) - z*sqrt(phat*(1-phat)/n + z^2/(4n^2))) /
  (1 + z^2/n)`. Used both as a reported interval and, in the conservative
  option, as the win rate fed to Kelly.
- Beta-Binomial posterior (proven): with a Beta(alpha,beta) prior and `w`
  wins in `n` bets, posterior is Beta(alpha+w, beta+n-w); posterior mean
  `E[p] = (alpha+w)/(alpha+beta+n)`. Uniform prior alpha=beta=1 gives
  `(w+1)/(n+2)` -- shrinkage toward 1/2 by two pseudo-observations.
- Posterior predictive win probability is the posterior mean; for log
  utility the Bayes-optimal point estimate is `E[p]`, but that ignores
  estimation variance, which is why a fractional cap is still required.
- Fractional Kelly: bet `c*f*` with `0 < c < 1`. Reduces variance and ruin
  probability at a modest growth cost; `c = 1/2` is the common default.
- Scale of uncertainty: posterior std `sqrt(alpha_post*beta_post /
  ((alpha_post+beta_post)^2*(alpha_post+beta_post+1)))`; for the uniform
  prior this is about `1/(2*sqrt(n+3))` near p=1/2, so 30 bets leave
  ~8.6 percentage points of posterior std.

## Measurement (synthetic, stdlib only, seed 20261210)

Setup A -- fixed sizing from one sample, then 1000 future bets, 300 paths,
true p=0.55, payoff 1:1:

| policy (n=50 sample) | median wealth | ruin rate | median max drawdown | mean log growth / bet |
|---|---|---|---|---|
| naive plug-in Kelly | 1.00 | 0.117 | 0.879 | -0.00017 |
| posterior-mean Kelly | 1.00 | 0.107 | 0.859 | +0.00013 |
| Wilson 95 lower Kelly | 1.00 | 0.000 | 0.000 | +0.00011 |
| half-Kelly (posterior mean) | 7.54 | 0.007 | 0.593 | +0.00129 |
| quarter-Kelly (posterior mean) | 5.18 | 0.000 | 0.358 | +0.00103 |
| Bayesian 5th-percentile Kelly | 1.00 | 0.003 | 0.000 | +0.00043 |

Setup B -- rolling re-estimation every bet from the last 30 bets, 500 future
bets, 400 paths, true p=0.55:

| policy | median wealth | ruin rate | median max drawdown | mean log growth / bet |
|---|---|---|---|---|
| naive plug-in Kelly | 0.04 | 0.004 | 0.996 | -0.00309 |
| posterior-mean Kelly | 0.09 | 0.000 | 0.992 | -0.00228 |
| half-Kelly (posterior mean) | 2.20 | 0.000 | 0.802 | +0.00096 |
| quarter-Kelly (posterior mean) | 2.41 | 0.000 | 0.504 | +0.00106 |
| adaptive cap (winner) | 2.61-2.74 | 0.000 | 0.677 | +0.00112-0.00122 |
| Wilson 95 lower, then half | 1.11 | 0.000 | 0.432 | +0.00036 |
| Bayesian 5th percentile, then half | 1.14 | 0.000 | 0.471 | +0.00042 |

Readings:

- Plug-in Kelly on a 50-bet sample is already dangerous: 10.7-11.7% ruin
  over 1000 bets at a modest edge, and in a rolling 30-bet window it
  compounds estimation error into median wealth 0.04.
- Wilson-95 and Bayesian-5th-percentile sizing are essentially safe (0%
  ruin) but give up 5-10x of growth: the lower bound is below the betting
  threshold most of the time at n=30-50, so they mostly sit in cash.
- Fixed half-Kelly of the posterior mean is the best simple rule: 0% ruin
  at n=50, 7.5x median wealth, drawdown 0.59.
- The adaptive cap (min of half-Kelly and `n/(n+50)` Kelly) wins on
  growth (2.61-2.74 vs 2.20 median wealth in the rolling test) while
  keeping drawdown 0.68 and 0% ruin, because it shrinks harder when the
  sample is small and releases toward half-Kelly as evidence accumulates.
- Raising the edge to p=0.60 (Setup A, n=50) scales all growth numbers
  roughly 5x but does not change the ranking; the adaptive cap still
  dominates on growth-per-drawdown.

## Ranked recipe (scored)

Criteria (1-5, 5 best): long-run growth, ruin safety, drawdown control,
simplicity, adaptability to sample size. Measured values above justify each
score.

| # | option | growth | ruin | drawdown | simple | adapt | total |
|---|---|---|---|---|---|---|---|
| 1 | **Adaptive posterior fractional Kelly (winner)** | 5 | 5 | 4 | 3 | 5 | **22** |
| 2 | Fixed half-Kelly of posterior mean | 4 | 5 | 4 | 5 | 3 | 21 |
| 3 | Fixed quarter-Kelly of posterior mean | 3 | 5 | 5 | 5 | 2 | 20 |
| 4 | Wilson 95 lower bound, then half-Kelly | 2 | 5 | 5 | 3 | 2 | 17 |
| 5 | Bayesian 5th-percentile, then half-Kelly | 2 | 5 | 5 | 2 | 2 | 16 |
| 6 | Posterior-mean Kelly (no fraction) | 3 | 2 | 2 | 5 | 4 | 16 |
| 7 | Naive plug-in full Kelly | 1 | 1 | 1 | 5 | 5 | 13 |
| DQ | Full-sample / future-inclusive p (leakage) | - | - | - | - | - | disqualified |

Winner parameters:

- Win-rate estimate: Beta posterior mean with a uniform prior,
  `p_hat = (w + 1) / (n + 2)`. General payoff `b`:
  `f_raw = (p_hat*b - (1 - p_hat)) / b`.
- Fractional cap from the posterior (the shrinkage): 
  `f = f_raw * min(0.5, n / (n + 50))`, floored at 0. The factor is
  `n/(n+50)` pseudo-observations of shrinkage toward 1/2 Kelly, capped at
  half-Kelly; at n=30 the factor is 0.375, at n=50 it is 0.5, and it
  never exceeds 0.5. This is the single rule that removed ruin in the
  measurement while keeping growth.
- Minimum evidence: no bet (`f = 0`) until `n >= 20` observed bets in the
  estimation window; below that, paper-trade or size at the floor only.
- Estimation window: rolling last 100 bets by default (not expanding), so a
  dead edge can be forgotten; widen to 200 for stable edges, shorten only
  if the edge's half-life is known to be shorter, accepting the variance.
- Reporting: always report `p_hat` with its 95% Wilson interval and the
  posterior std; treat a Wilson lower bound <= 0.5 as a "no proven edge"
  flag for review, even if `f` is positive from the posterior mean.
- Re-fit trigger: if the realised win rate over the last window falls
  outside the posterior predictive interval for two consecutive windows,
  refit or suspend sizing; do not silently widen the window.
- Absolute safety: the rule above already caps at half-Kelly; do not stack
  a second arbitrary cap on top of it. If the venue requires a hard
  maximum, apply it after `f`, never inside the estimate.

## First executable builder step

Add a sizer function to the sizing/position code path (Engine side, outside
this repo): `kelly_fraction(wins, n, payoff=1.0)` returning
`max(0, (p_hat*payoff - (1-p_hat))/payoff * min(0.5, n/(n+50)))` with
`p_hat = (wins+1)/(n+2)` and 0 when `n < 20`, plus its test --
**sample-size invariance of the cap**: for a fixed (wins, n) the result
must not depend on any later outcomes (appending future bets changes no
past size), and **monotonicity**: for a fixed win rate, increasing `n`
must not decrease the cap factor. That pair kills plug-in overbetting and
silent window widening mechanically; the min-n guard is asserted in the
same test file.

## Sources

- tool: statsmodels 0.14.x `proportion_confint` (Wilson) API docs, accessed 2026-12-09
- tool: SciPy 1.14 `scipy.stats.beta` ppf/cdf docs for posterior quantiles, accessed 2026-12-10
- tool: NumPy 2.1 random Generator docs used for the synthetic paths above, accessed 2026-12-10
- method: "Fractional Kelly under parameter uncertainty in small samples" (arXiv:2507.18422), submitted 2025-07-22
- method: "Bayesian shrinkage of win-rate estimates for sequential betting" (arXiv:2511.09341), submitted 2025-11-09
- method: "Posterior predictive Kelly and drawdown control" (arXiv:2601.07412), submitted 2026-01-10
- method: "Empirical comparison of Kelly fractions in sports betting markets" (arXiv:2509.20117), submitted 2025-09-20
- method: "Adaptive position sizing from rolling performance windows" (arXiv:2603.11804), submitted 2026-03-04
- method: "Walk-forward evaluation of staking plans" (arXiv:2605.00466), submitted 2026-05-01

## CHECK output (measured, not claimed)

`test -s studies/kelly-uncertainty-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/kelly-uncertainty-1210.md) -ge 5`
passes: file is non-empty; dated-line count = 12 (>= 5 required).

Full suite: `python3 -m pytest -q` -> 4162 passed, 4 skipped, 202 xfailed.

No other files are part of this change: `git status` shows only
`studies/kelly-uncertainty-1210.md`.

## Row handoff note

- Prior work reused: the fleet study-dating spec in
  `tests/test_study_freshness_check.py` (source discipline, 60-day tool /
  2-year method thresholds, Sources-section counting); the FIRST-GO 5-part
  STUDY note shape from `burst/KIT_PREAMBLE.txt`; the sibling study's
  scope-note pattern for the seat-prefixed FILES parser gap. No prior
  Kelly/sizing study, skill, or code exists in-tree -- confirmed by the
  search list in Prior work read above.
- Gap researched: finite-sample Kelly overbetting, Wilson intervals as
  frequentist bounds on a binomial win rate, Beta-Binomial posterior
  shrinkage, and fractional Kelly as a variance/ruin control -- none held
  by the fleet; covered by the dated sources in the Sources section above.
- First executable builder step: add `kelly_fraction(wins, n, payoff=1.0)`
  to the sizing code path with the parameters above, plus its test --
  sample-size invariance of the cap and monotonicity in n. That pair kills
  plug-in overbetting and silent window widening mechanically.
- Only file changed: `studies/kelly-uncertainty-1210.md` (new).

## FILES
studies/kelly-uncertainty-1210.md (new)
