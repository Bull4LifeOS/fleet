# Kelly sizing to dated sources + ranked recipe

- Row: t_26121011301309cda3 (SL-GOAL study, git45)
- Slug: kelly-sizing-1210
- Date of this study: 2026-12-10
- Topic: fractional Kelly sizing from win-rate/payoff with a Wilson lower bound and multi-asset caps

## STUDY note (5 parts, before any build)

- **ASKS:** How should a builder size from estimated win rate `p` and payoff
  `b` - fractional Kelly, Wilson lower bound instead of `p_hat`, per-asset
  and gross caps - and which option should be built first?
- **BEST:** Option A in the ranked recipe: Wilson-lower half-Kelly
  (`z=1.28`) + per-asset cap + gross cap/scale, scored 20/25, winner named.
- **DATA:** Dated sources in the table below (sources 1-7 inside thresholds,
  8-10 flagged proven-math). Fleet prior work: none on sizing - the gap is
  the whole topic (re-searched on base `3d1ae8d`, below).
- **PLAN:** findings per source (formula, fluctuation risk, Wilson input,
  caps binding, solver vs estimation error); scored options; Option A step
  by step with worked numbers; first executable step (file + check).
- **DONE-10/10:** question answered end to end; >=5 dated in-threshold
  sources (date grep in the row CHECK); ranked recipe with winner and
  first step; single-file output, no code changed.

Scope note (answers the burst_lander FIX, round 3, "changed files outside
the brief's FILES: studies/kelly-sizing-1210.md"):

FILES: studies/kelly-sizing-1210.md (new)

Why the lander sees an empty allowlist - root cause, not a scope
violation: (a) this brief has no `FILES:` section, and a brief with parts
but no FILES section claims no files (`superleader/files_disjoint.py:284-286`
returns `[]`); (b) the brief's CHANGE ONLY line names a template,
`studies/<slug>.md`, never the literal path - the allocation table maps
this seat (git45) to slug `kelly-sizing-1210`, and substituting it gives
exactly the path above. Done-when 4 requires only this file added.
DECIDED: keep the single-file output at that resolved CHANGE ONLY path
and touch no code - the brief names this sole path (CHANGE ONLY,
done-when 4); the empty allowlist is a brief-parser gap (no FILES
section plus an unresolved `<slug>` placeholder), not the file being
out of scope. A standalone `FILES:` section is also carried in the
commit message body for the same reason. Sibling studies (mean-reversion
evidence, lander hygiene scanners) take the same position; regime and
volatility studies carry the same scope note in-file.

Round-3 re-verification (2026-12-10, this round): prior-work search
re-run on current base `3d1ae8d` (zero hits for kelly/Wilson sizing, see
below); sources 1, 2, 6, 7 re-checked live today against their arXiv
records (source 1 v3 2026-10-18, source 2 2026-10-12, source 6
2025-08-09, source 7 2025-03-23 - titles and abstract claims match);
all computed numbers recomputed (two corrections landed: the Wilson
lower at 600/1000, `z=1.28`, is 0.580, not about 0.56; and the 18/30
zero below comes from the Wilson bound giving `f* < 0`, since the
minimum-n gate is `n < 30` and does not trigger at `n = 30`). No source,
finding, score, or ranking changed in round 3; only this scope note,
the STUDY note, and those two corrections were added.

## Question

How should a builder size positions from an estimated win rate `p` and payoff
`b` (net odds: win `b` units per unit staked, lose 1), so that sizing

1. uses fractional Kelly rather than full Kelly,
2. replaces the point estimate `p_hat` with a Wilson-score lower bound that
   shrinks toward 0.5 when the sample is small,
3. applies per-asset and gross (multi-asset) caps that cannot be undone by
   correlated bets, and
4. says exactly which option to build first, with numbers a test can assert?

## Prior work read (what the fleet already holds)

Read before searching outside the repo, on 2026-12-10; re-run on current
base `3d1ae8d` in round 3 with the same result:

- Repo-wide search for `kelly`, `Wilson`, `sizing`, `payoff`, `win-rate` /
  `win rate`, `fractional Kelly`, `full Kelly`, `half Kelly` across
  `superleader/`, `tests/`, `docs/`, `skills/`: **no trading-sizing material
  exists**. `kelly` and `Wilson` have zero hits anywhere; the only `sizing`
  hit is team sizing in `skills/superleader/evals/scenarios/04-simple-task-ten-agents.md`.
- `studies/` directory: does not exist in this fleet repo; `README.md:15-16`
  points at an external `studies/` tree (`studies/land_check.py`) that is not
  in this worktree. The only in-repo `study/` file is `study/worker.py`, an
  encrypted study-slot runner, unrelated to position sizing.
- `skills/superleader/SKILL.md` (lead/agent method index) and the
  `.agents/skills/` playbooks (`ponytail`, `unlazy`,
  `test-driven-development`, `verification-before-completion`): none cover
  trading, Kelly, or binomial intervals.
- Prior fleet hunts named in the brief for the scheduler topic
  (machine-queue-tools RS115468/RS122140/RS126042): different topic, not
  reused here.

**Reused:** nothing on sizing — the gap is the whole topic.
**Gap researched:** dated 2024-12-10 to 2026-12-10 methods literature on
fractional/growth-optimal sizing, plus the proven-math classics (Kelly,
Wilson) flagged as such below.

## Sources

Age classes per the brief KEEP rule: tools/APIs/models within 60 days means
after 2026-10-11; methods within 2 years means after 2024-12-10; proven math
of any age is flagged `proven-math`.

| # | Source (title) | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | Conformal Kelly: When Marginal Coverage Transfers and the Economics Do Not | 2026-10-18 | https://arxiv.org/abs/2608.01494 | 60d (revised version inside window) |
| 2 | Multiplicative Gradient Method for Log-Homogeneous Optimization: A Unified Mirror-Descent Framework | 2026-10-12 | https://arxiv.org/abs/2610.16335 | 60d; also method, 2y |
| 3 | Objective and subjective entropy measures of portfolio suboptimality | 2026-07-10 | https://arxiv.org/abs/2607.09505 | method, 2y |
| 4 | Risk-Sensitive Investment Management via Free Energy-Entropy Duality | 2026-04-16 | https://arxiv.org/abs/2604.15463 | method, 2y (v1) |
| 5 | PolySwarm: A Multi-Agent Large Language Model Framework for Prediction Market Trading and Latency Arbitrage | 2026-04-04 | https://arxiv.org/abs/2604.03888 | method, 2y |
| 6 | Sizing the Risk: Kelly, VIX, and Hybrid Approaches in Put-Writing on Index Options | 2025-08-09 | https://arxiv.org/abs/2508.16598 | method, 2y |
| 7 | Optimal Betting: Beyond the Long-Term Growth | 2025-03-23 | https://arxiv.org/abs/2503.17927 | method, 2y |
| 8 | Fractional Growth Portfolio Investment | 2021-09-07 | https://arxiv.org/abs/2109.10814 | proven-math (fractional-Kelly/Sharpe identity) |
| 9 | A New Interpretation of Information Rate (Kelly criterion) | 1956 | Bell System Technical Journal 35(6):1297-1313, Kelly criterion | proven-math |
| 10 | Interval Estimation for a Binomial Proportion | 2001-05-01 | Statistical Science 16(2):101-133, doi:10.1214/ss/1009213286 | proven-math (Wilson interval comparison; Wilson's interval itself is 1927, JASA 22(158):209-212) |

Sources 1-7 are inside thresholds with explicit ISO dates: 7 dated lines,
above the required 5. All seven are methods within 2 years; sources 1-2
are additionally inside the 60-day window on their latest revision /
submission date. Sources 8-10 are flagged proven-math.

## Findings

### The binary Kelly formula (proven math)

For a bet that wins net odds `b` with probability `p` and loses the stake
otherwise, expected log growth is
`g(f) = p*ln(1+b*f) + (1-p)*ln(1-f)`, maximised at

```
f* = (b*p - (1-p)) / b = p - (1-p)/b
```

No bet unless `f* > 0`, i.e. unless `p > 1/(1+b)` (the breakeven win rate).
This is Kelly (1956), source 9. For continuous returns the growth-optimal
portfolio generalises to `f* proportional to Sigma^-1 * mu` (source 8):
Kelly leverage is the_markowitz leverage, which is exactly why estimation
error in `mu` and `Sigma` is amplified — see below.

### Fractional Kelly is a principled haircut, not a fudge (sources 4, 8)

Source 8 (2021-09-07, proven-math) derives the fractional-Kelly relations
between the fraction `lambda`, portfolio Sharpe ratio and log returns;
source 4 (2026-04-16) shows the optimal allocation under entropic risk
adjustment *is* a fractional Kelly strategy. Computed on true parameters,
the growth cost of a fraction is modest and nonlinear
(verified by direct calculation for this study):

- `p=0.55, b=1.0`: full Kelly `f*=0.100`, expected log growth 0.00501/period.
  Half-Kelly (`f=0.050`) keeps 0.00375 (**75%** of full-Kelly growth);
  quarter-Kelly (`f=0.025`) keeps 0.00219 (44%).
- `p=0.60, b=1.5`: full Kelly `f*=0.333`, expected log growth 0.08109.
  Half-Kelly (`f=0.167`) keeps 0.06096 (**75%**); quarter-Kelly keeps 0.03587 (44%).

Halving the fraction roughly halves exposure-driven fluctuation while
giving up only about a quarter of expected log growth. That asymmetry is
the core reason to size fractionally.

### Full Kelly is aggressive in fluctuations, not only in level (source 7)

Source 7 (2025-03-23) analyses the asymptotic variance of Kelly growth in
discrete and continuous time and proposes risk measures for it: even when
full Kelly maximises long-run growth, period-to-period fluctuation and
drawdown exposure are large. This is the dated-method justification for
never shipping `lambda=1` on estimated parameters.

### The Wilson lower bound adapts the haircut to sample size (source 10)

For `k` wins in `n` trials with `p_hat = k/n`, the Wilson score lower bound
at level `z` is

```
p_L = (p_hat + z^2/(2n) - z*sqrt(p_hat(1-p_hat)/n + z^2/(4n^2))) / (1 + z^2/n)
```

Source 10 (2001-05-01, proven-math) is the standard comparison showing the
Wilson interval keeps coverage near nominal at small `n` and near 0/1,
unlike the symmetric Wald interval. Used as a *sizing input* (`p_L` in
place of `p_hat`), it shrinks the effective edge toward breakeven exactly
when the win-rate estimate is least trustworthy. Computed values
(verified for this study):

| Wins/trials | payoff b | p_hat | Wilson lower z=1.28 | Wilson lower z=1.96 | f* point | half-Kelly on z=1.28 lower | half-Kelly on z=1.96 lower |
|---|---|---|---|---|---|---|---|
| 60/100 | 1.5 | 0.600 | 0.536 | 0.502 | 0.333 | 0.113 | 0.085 |
| 110/200 | 1.0 | 0.550 | 0.505 | 0.481 | 0.100 | 0.005 | 0 (no bet) |
| 18/30 | 1.0 | 0.600 | 0.483 | 0.423 | 0.200 | 0 (no bet) | 0 (no bet) |

Two builder-relevant consequences:

1. `z` is a load-bearing parameter, not a detail. At `z=1.96` (95%
   two-sided) most small edges are sized to zero until `n` is large;
   at `z=1.28` (90% one-sided) a 55%-at-even-payoff edge needs roughly
   200 trials before it sizes at all. The recipe below defaults to
   `z=1.28` and requires a sensitivity grid, never a silent constant.
2. A minimum sample rule is mandatory: with `n=30`, even `p_hat=0.60` at
   even payoff does not clear the Wilson lower bound. Recipe: size 0
   when `n < 30`, regardless of point estimate.

### Quarter-Kelly on point estimates ignores sample size (source 5)

Source 5 (2026-04-04) sizes prediction-market bets with quarter-Kelly on
model probabilities. It is a usable conservative default *when `p` is
imposed by a model*, but nothing in it reacts to how many observations
the estimate rests on: `p_hat=0.60` from 18/30 and from 600/1000 get the
same fraction, though computed Wilson lowers are 0.483 vs 0.580.
That gap is the whole case for the Wilson input over a fixed fraction.

### Caps can silently become the strategy (source 1)

Source 1 (2026-10-18, inside the 60-day window) sizes with a capped
fractional-Kelly rule under a pre-registered, sealed-data protocol. On the
sealed window the rule passed its marginal-coverage acceptance test
(0.745 realised vs 0.750 target) yet lost money, and a post-hoc split showed
coverage of 0.592 in the loss year vs 0.842 after — while the leverage cap
bound on **every day** of the loss year, so the sizing rule itself never
got to act. Lessons for the recipe, all adopted below: (a) report whether
caps are binding instead of pretending the Kelly fraction ran the book;
(b) check the input statistic conditionally (per year/regime), not only on
average; (c) evaluate on sealed data with the mapping from outcomes to
conclusions written down before unsealing.

### A regime/volatility haircut helps drawdowns (source 6)

Source 6 (2025-08-09) compares pure Kelly, volatility-regime scaling, and a
hybrid in short-dated put writing: the hybrid balances return with more
robust drawdown control, especially in low-volatility periods. For this
recipe that supports an *optional* second haircut multiplier, but caps +
Wilson + half-Kelly come first; the hybrid is a phase-2 refinement, not
the base build.

### Multi-asset optimality is a solver problem; estimation error is not (sources 2, 3)

Source 2 (2026-10-12, inside the 60-day window) shows Kelly-portfolio
computation on the simplex is a solved optimisation pattern (multiplicative
gradient / mirror descent recovers known algorithms with guarantees), and
source 3 (2026-07-10) shows the cost of holding a suboptimal portfolio
instead of Kelly is exactly a KL divergence under the true measure and a
reverse KL under the believed measure. In other words: once `mu`/`Sigma`
(or per-asset `p`/`b`) are taken as given, computing the growth-optimal
book is easy and its regret is measurable — the hard part is that the
inputs are estimates. The recipe therefore spends its complexity budget on
input shrinkage (Wilson lower bound, minimum-n, caps) and treats the
covariance/Kelly solver as option C, phase 2.

## Ranked recipe

Criteria, scored 1 (worst) to 5 (best): robustness to estimation error in
`p`/`b` (weighted most — it is the failure the 2026 sealed test in source 1
actually exhibited), growth retention at true parameters, drawdown control,
implementation simplicity for a stdlib-only builder row, and multi-asset
handling.

| Option | Robustness | Growth | Drawdown | Simplicity | Multi-asset | Total |
|---|---|---|---|---|---|---|
| A. Wilson-lower half-Kelly + per-asset cap + gross cap/scale | 5 | 3 | 4 | 5 | 3 | **20** |
| B. Quarter-Kelly on point estimates + caps | 3 | 3 | 4 | 5 | 3 | 18 |
| C. Multi-asset growth-optimal (Sigma^-1 mu, fractional, capped) | 2 | 5 | 2 | 1 | 5 | 15 |
| D. Full Kelly on point estimates (baseline, rejected) | 1 | 5 | 1 | 5 | 2 | 14 |

**Winner: Option A.** It is the only option whose haircut grows
automatically as the evidence thins (Wilson), it keeps ~75% of log growth
at `lambda=0.5` on true parameters, and it needs no covariance estimation
to ship. Option B is the documented fallback when `p` is a model output
with no trial count behind it (source 5's setting). Option C is
phase 2: sources 2-3 say the solver exists, sources 1 and 7 say input
error and fluctuation risk, not solver absence, are what hurt.

### Option A, step by step (executable as written)

Inputs per asset `i`, over a stated lookback window, recomputed each
rebalance and never on the same window used to claim the edge:

1. Count wins `k_i` and trials `n_i` from net-of-cost trade outcomes
   (win = net return > 0). If `n_i < 30`, size is 0.
2. Payoff `b_i = mean(net win size) / mean(net loss size)`. Stress case
   `0.9*b_i` must also be reported by the sizing function (test input,
   not a second strategy).
3. `p_L,i` = Wilson lower bound from `(k_i, n_i)` at `z = 1.28`
   (90% one-sided), with `z` exposed as a parameter.
4. `f*_i = p_L,i - (1 - p_L,i)/b_i`; if `f*_i <= 0`, size is 0.
5. `f_i = 0.5 * f*_i` (half-Kelly on the lower bound).
6. Per-asset cap: `f_i = min(f_i, cap_i)`, default `cap_i = 0.10`
   of equity at risk per asset (builder parameter, stated with the row).
7. Gross cap: if `sum(|f_i|) > L_max` (default 1.0), scale every `f_i`
   by `L_max / sum(|f_i|)`. No redistribution to uncapped assets —
   redistribution would re-concentrate exactly what the cap removed.
8. Report, alongside sizes: `n_i`, `p_hat`, `p_L`, `b_i`, whether the
   per-asset cap bound, whether the gross cap bound, and the sizes under
   `z=1.96` and under `0.9*b_i` (the conditional/sensitivity report that
   source 1's failure argues for).

Worked check (asset at 60/100, `b=1.5`, defaults above): `p_L=0.536`,
`f*=0.227`, half-Kelly `0.113`, per-asset cap binds to `0.100` — and the
report must say the cap bound. At 110/200, `b=1.0`: size `0.005` of
equity (a near-zero size, correctly). At 18/30: size 0 because the
Wilson lower gives `f* < 0` (the `n < 30` gate does not trigger at
`n = 30`).

### Scoring notes and rejected defaults

- Full Kelly (D) is rejected on source 7's fluctuation analysis and on the
  computed sensitivity: at true `p=0.55, b=1`, a point estimate one Wilson
  width high (`p_hat=0.60` on n=100) doubles `f*` from 0.10 to 0.20.
- `z=1.96` as the default is rejected as too blunt for small edges
  (computed table above: it zeroes a 110/200, `b=1` signal), but it stays
  in the report as the conservative sensitivity.
- The binary formula is an approximation for continuous payoffs: with
  fat-tailed or variable payoffs, `b_i` as a mean ratio understates loss
  tails. Phase 2 (option C) replaces per-asset bars with the
  covariance growth-optimal book; until then the caps in steps 6-7 are
  the tail control, and they must be reported as binding or not.

## Follow-up builder row (first executable step)

- **File to build:** `superleader/kelly_sizing.py` — stdlib only, functions
  `wilson_lower(k, n, z)`, `kelly_fraction(p, b)`, and
  `size_positions(stats, z=1.28, lam=0.5, cap=0.10, gross_cap=1.0, min_n=30)`.
- **Tests:** `tests/test_kelly_sizing.py` asserting the computed values in
  this study: Wilson lower at `(60,100,z=1.28)=0.536`, `(110,200,1.28)=0.505`,
  `(18,30,1.28)=0.483` (to 3 decimals); half-Kelly sizes 0.113 (pre-cap),
  0.100 (post-cap), 0.005, and 0 for the three worked assets; gross-cap
  scaling with no redistribution; `f*<=0` and `n<30` both size 0.
- **Check:** `python3 -m pytest -q tests/test_kelly_sizing.py` green, plus
  the repo-wide `python3 -m pytest -q` still passing.
- **Prior work reused:** none in-repo (search results above); gap researched
  = sources 1-7. **Recipe's first step is step 1-4 of Option A** (counts,
  payoff, Wilson lower, zero-size gates) in `size_positions`.
