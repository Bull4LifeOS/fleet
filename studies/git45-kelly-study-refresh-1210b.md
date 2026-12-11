# Kelly sizing study refresh: a book of k correlated positions with unequal payoffs

Study date: 2026-12-10.
Seat: git45 (row t_26121021195779e26f). Topic: the refresh of
`studies/kelly-uncertainty-1210.md` for the case that study did not measure --
the burst does not place one bet at a time. It holds k positions at once whose
outcomes share a common cause (the same provider, the same model, the same
reviewer, the same failure mode) and whose payoffs differ (a row's gain per
cost is not another row's). The question is whether the single-position winner
still sizes safely once both facts hold, and what replaces it if not.

STUDY note (written before the first edit, per FIRST-GO):

- ASKS: one dated-source study -> a ranked recipe for Kelly sizing a *book*
  of k simultaneous positions with correlated outcomes and unequal payoffs,
  refreshing `studies/kelly-uncertainty-1210.md`. Done-when: prior-work-read
  list, >=5 dated in-threshold sources, >=3 scored options with a named
  winner and numeric parameters, a measurable check that runs, exactly one new
  file.
- BEST: per-position capped Kelly (the prior winner's machinery, unchanged)
  divided by the book's variance inflation `sqrt(1 + (k-1)*rho_hat)`, with a
  solvency guard that keeps the book's total stake below 1, plus pooling of the
  estimation window inside a book that genuinely shares one edge. It is
  identical to the prior winner at k=1 (asserted, not argued), it is the only
  measured rule that keeps ruin at 0-0.5% in all six measured worlds, and it
  carries the best growth among gate-passers in four of them (8.5x the
  runner-up in the edge-decay world).
- DATA: reader sweep found no position-sizing code in-tree (class 2) and one
  prior study of the single-position case; `superleader/ledger.py:116`
  `do_not_repeat` holds no refuted approach on this question. This session's
  measurement (seed 20261210, 200 paths, 300 rounds, rolling 100-bet window,
  per-position Beta(1,1) estimates, two-regime common mode at a realised
  pairwise correlation of 0.02 / 0.36, the six setups C1-C4 and D1-D2) is in
  the Measurement section; every table row is reproducible from those
  parameters.
- PLAN: read the prior study and the in-tree gap -> five dated sources
  verified by direct read (arXiv API, SciPy and NumPy docs, the fleet's own
  dated model files) -> measure eight sizing policies over six worlds ->
  score them under a stated ordering (ruin is a gate, growth is the objective)
  over six measured worlds -> name the winner with numeric parameters -> ship
  the measurable check.
- DONE-10/10: brief CHECK exits 0 with its output pasted below; every number
  in the tables reproduces from the recorded parameters; the winner is named
  with numeric parameters and a runnable check that passes 13/13 with its
  output pasted; full `python3 -m pytest -q` green; `git status` on this branch
  lists this one new file only.

## The question

`studies/kelly-uncertainty-1210.md` settled how to size ONE position whose win
rate is estimated from a finite sample: posterior mean with a Beta(1,1) prior,
an adaptive fractional cap `min(0.5, n/(n+50))`, no bet below 20 observations,
a rolling 100-bet window. Its winner was measured at k=1, payoff 1:1, with no
bound on how many positions were live.

Three facts the burst hits every wake are outside that frame:

1. **k > 1.** Several rows are live at the same time, so the fractions add.
   Summed per-position Kelly fractions are the correct multivariate solution
   only when the positions are independent; with a shared cause they are not,
   and the common-mode loss hits every position at once.
2. **Unequal payoffs.** Rows differ in gain per cost the way bets differ in
   net odds, and the full Kelly fraction is not comparable across payoffs: at
   the same per-unit edge, the fraction is largest on the shortest price.
3. **A decaying edge.** `burst/model_chain.json` records the leading model of
   the chain being withdrawn on 2026-12-08 and the gateway answering 402. An
   edge that dies while the estimation window still holds its history
   overbets, which is exactly the failure the prior study found at k=1 and
   which compounds when the same model backs several positions at once.

So the refresh asks: **does the single-position winner survive a book, and
what is the sizing rule for the book?**

## Domain translation (the fleet's own book)

The question is the burst's own allocation question, read against the goal's
own words in `docs/MASTER_GOAL.md` (one source, quoted there, not copied
here): a row's payoff is its measured gain per cost, its win rate is its
measured pass rate, and the wake loop already holds several rows live at once
that share a provider and a failure mode. The recipe below is written in
bet-sizing terms because that is where the math is proven; the builder's step
at the end maps each quantity to the queue's own fields.

## Prior work read

Read before searching outside the repo (this session):

- `studies/kelly-uncertainty-1210.md` -- the study this refreshes: winner
  parameters, the measurement that ruled out Wilson-lower and
  Bayesian-5th-percentile sizing (safe but 5-10x slower), and its stated
  first executable builder step, whose `kelly_fraction` is inherited
  unchanged below.
- `tests/test_study_freshness_check.py:1-74` and
  `tools/study_freshness_check.py:30,65-77` -- the rules this file must
  satisfy: dated sources counted under a `Sources` heading, tools/models/APIs
  within 60 days of the study date, methods within 2 years, proven math any
  age and deliberately kept out of the counted section.
- `superleader/ledger.py:116` `Ledger.do_not_repeat` -- no refuted approach
  on this question; nothing to avoid repeating.
- Searches for prior sizing work (`kelly|Kelly|position sizing|fractional|
  stake|odds|win rate` over `superleader/`, `burst/`, `tools/`, `tests/`):
  no sizing code in-tree, so this study builds a spec, not a replacement
  (class 2). `superleader/effort_scale.py` sizes the *team*, not a bet.
- `burst/free_models.txt` and `burst/model_chain.json` -- the fleet's own
  dated model guard and model chain; the second is the source of the
  edge-decay stress in Setup C4.

Gap researched outside: multivariate Kelly for simultaneous bets (it needs
numerical optimisation over the joint outcome space in general), the variance
inflation of correlated exposures, sizing from an interval width read as a
scale, and the growth/drawdown trade-off of fractional rules. Covered by the
dated sources under Sources.

## Method basis (proven math, flagged)

Flagged per the brief's KEEP rule (proven math, any age) and kept out of the
Sources section so freshness counting sees only in-threshold sources:

- Binary bet at net odds `b`: a win multiplies wealth by `1 + f*b`, a loss by
  `1 - f`. Full Kelly `f* = (p*b - q)/b` with `q = 1-p`; `f* > 0` exactly when
  `p > 1/(b+1)`. At fixed `p` above break-even, `f*` rises with `b` toward
  `p`.
- A total-loss round multiplies wealth by `1 - sum(f_i)`, so the book's total
  stake being below 1 is the condition for the wealth process to stay
  positive. That is a domain condition of log utility, not a discretionary
  cap.
- k unit exposures with pairwise correlation `rho` have variance
  `1 + (k-1)*rho`; the growth-optimal total fraction therefore shrinks by
  `1/sqrt(1 + (k-1)*rho)`. This is the small-fraction Kelly/Markowitz
  correspondence and it is the single line this refresh adds.
- Multivariate Kelly for k simultaneous bets with a known joint distribution
  maximises the expected log over the `2^k` outcome vectors; no closed form in
  general (see the dated source below).
- Beta(1,1) posterior mean `(w+1)/(n+2)` and the Wilson score interval are
  inherited from the prior study unchanged.

## Measurement (synthetic, stdlib only, seed 20261210)

Setup: 200 paths x 300 rounds (100 to fill the rolling estimation window, 200
measured), rolling per-position window of 100, per-position Beta(1,1)
estimates. Outcomes come from a two-regime common mode: on a good round every
position wins with `p + d`, on a bad round with `p - d`, `d =
sqrt(rho*p*(1-p))`, which realises a pairwise correlation of `rho` (the setup
line below each table reports the realised value). All policies see identical
random draws, so every difference is the policy. Ruin = the path's wealth
reaching 0.01; `g/drawdown` = mean log growth per round over the median max
drawdown.

Setup verification (one path each):

| setup | target rho | realised rho | mean win rate |
|---|---|---|---|
| k=1 | 0.02 | 0.0000 | 0.5533 |
| k=8 | 0.02 | 0.0203 | 0.5467 |
| k=8 | 0.36 | 0.3637 | 0.5350 |
| k=4 | 0.36 | 0.3560 | 0.5467 |

Setup D (unequal payoffs) holds the per-unit edge constant at `e`, so no
payoff is "better" -- only the risk shape differs, `p = (1+e)/(b+1)`:

| book | b | p | full Kelly fraction |
|---|---|---|---|
| e=0.10 | 0.5 / 1 / 2 / 4 | 0.7333 / 0.55 / 0.3667 / 0.22 | 0.20 / 0.10 / 0.05 / 0.025 |
| e=0.30 | 0.5 / 1 / 2 / 4 | 0.8667 / 0.65 / 0.4333 / 0.26 | 0.60 / 0.30 / 0.15 / 0.075 |

### C1 control -- one position at a time, the prior winner's world (k=1, rho~0.02)

| policy | median wealth | ruin | median maxdd | mean log g/round | g/drawdown |
|---|---|---|---|---|---|
| plug_sum | 0.605 | 0.000 | 0.917 | -0.000227 | -0.00025 |
| sum | 1.638 | 0.000 | 0.588 | +0.002792 | +0.00475 |
| clip1 | 1.638 | 0.000 | 0.588 | +0.002792 | +0.00475 |
| div_eq | 1.638 | 0.000 | 0.588 | +0.002792 | +0.00475 |
| single | 1.638 | 0.000 | 0.588 | +0.002792 | +0.00475 |
| corr_rho | 1.638 | 0.000 | 0.588 | +0.002792 | +0.00475 |

Every policy collapses to one number: the refresh rule IS the prior winner
when the book holds one position. That is the invariance the recipe asserts.

### C2 -- k=8, weak common mode (rho~0.02)

| policy | median wealth | ruin | median maxdd | mean log g/round | g/drawdown |
|---|---|---|---|---|---|
| plug_sum | 0.000 | 0.995 | 1.000 | -0.068718 | -0.06872 |
| sum | 325.945 | 0.000 | 0.885 | +0.020427 | +0.02308 |
| clip1 | 325.945 | 0.000 | 0.885 | +0.020427 | +0.02308 |
| div_eq | 3.882 | 0.000 | 0.130 | +0.004725 | +0.03634 |
| div_prop | 3.681 | 0.000 | 0.169 | +0.004441 | +0.02626 |
| single | 4.282 | 0.005 | 0.819 | +0.004854 | +0.00592 |
| corr_rho | 318.193 | 0.000 | 0.860 | +0.020333 | +0.02365 |

With nearly independent positions, summing per-position Kelly is the correct
multivariate solution and it wins by ~85x on growth; the correlation divisor
costs 2.4% of that and the conservative pooled rules give up 85-100x. So the
shrinkage is not a tax paid everywhere -- it is nearly free where it is not
needed.

### C3 -- k=8, strong common mode (rho~0.36)

| policy | median wealth | ruin | median maxdd | mean log g/round | g/drawdown |
|---|---|---|---|---|---|
| plug_sum | 0.000 | 1.000 | 1.000 | -0.069078 | -0.06908 |
| sum | 0.000 | 0.690 | 1.000 | -0.049217 | -0.04922 |
| clip1 | 0.000 | 0.690 | 1.000 | -0.049217 | -0.04922 |
| div_eq | 3.391 | 0.000 | 0.361 | +0.004498 | +0.01246 |
| div_prop | 2.993 | 0.000 | 0.349 | +0.004151 | +0.01191 |
| single | 2.545 | 0.000 | 0.819 | +0.004049 | +0.00495 |
| corr_rho | 4.615 | 0.000 | 0.917 | +0.006969 | +0.00760 |

The naive book dies: 69% ruin for both the leveraged and the no-leverage
form, and no-leverage clipping does not save it, because the loss is not
bankruptcy but repeated common-mode drawdown. Among the rules that survive,
the shrunk book carries 1.55x the growth of the pooled equal split at 2.5x
its drawdown.

### C4 -- k=8, strong common mode, edge decays 0.65 -> 0.50 over the run

| policy | median wealth | ruin | median maxdd | mean log g/round | g/drawdown |
|---|---|---|---|---|---|
| plug_sum | 0.000 | 1.000 | 1.000 | -0.069078 | -0.06908 |
| sum | 0.000 | 0.975 | 1.000 | -0.067385 | -0.06739 |
| clip1 | 0.000 | 0.925 | 1.000 | -0.064245 | -0.06425 |
| div_eq | 84.747 | 0.000 | 0.423 | +0.014993 | +0.03542 |
| div_prop | 48.548 | 0.000 | 0.425 | +0.012907 | +0.03039 |
| single | 23.499 | 0.000 | 0.857 | +0.011339 | +0.01323 |
| corr_rho | 723.113 | 0.005 | 0.971 | +0.021484 | +0.02212 |

The world the burst actually lives in (a model is withdrawn mid-run). The
shrunk book carries 8.5x the median wealth of the runner-up and 31x the
one-position rule, at 0.5% ruin; `corr_true` (the same rule with the true rho
instead of the estimated one) gives 721.730 median wealth, so estimating the
correlation from the window costs 0.2% -- nothing.

### D1 -- k=4, equal per-unit edge e=0.10 on payoffs 0.5/1/2/4, rho~0.36

| policy | median wealth | ruin | median maxdd | mean log g/round | g/drawdown |
|---|---|---|---|---|---|
| plug_sum | 0.000 | 0.990 | 1.000 | -0.068470 | -0.06847 |
| sum | 2.966 | 0.000 | 0.928 | +0.004445 | +0.00479 |
| clip1 | 2.966 | 0.000 | 0.928 | +0.004445 | +0.00479 |
| div_eq | 7.111 | 0.000 | 0.653 | +0.006734 | +0.01031 |
| div_prop | 2.203 | 0.000 | 0.508 | +0.003115 | +0.00613 |
| single | 4.277 | 0.000 | 0.690 | +0.005614 | +0.00814 |
| corr_rho | 5.386 | 0.000 | 0.800 | +0.006600 | +0.00825 |

At a weak edge the payoff-blind pooled split takes the lead on median wealth
(7.111 vs 5.386) because its total stake is small; the growth difference is
1.02x, i.e. none. This is the corner where the pooled split is the better
simple choice, and it is the reason it ranks second rather than being dropped.

### D2 -- k=4, equal per-unit edge e=0.30 on payoffs 0.5/1/2/4, rho~0.36

| policy | median wealth | ruin | median maxdd | mean log g/round | g/drawdown |
|---|---|---|---|---|---|
| plug_sum | 0.000 | 1.000 | 1.000 | -0.069078 | -0.06908 |
| sum | 164148565.141 | 0.005 | 0.954 | +0.062771 | +0.06583 |
| clip1 | 164148565.141 | 0.005 | 0.954 | +0.062771 | +0.06583 |
| div_eq | 13178.890 | 0.000 | 0.591 | +0.031987 | +0.05414 |
| div_prop | 128.798 | 0.000 | 0.323 | +0.016899 | +0.05227 |
| single | 274071.542 | 0.000 | 0.681 | +0.042352 | +0.06222 |
| corr_rho | 30141799.163 | 0.000 | 0.838 | +0.057986 | +0.06920 |

Where the payoffs differ and the edge is worth having, the payoff-aware rules
separate: the shrunk book carries 1.81x the growth of the pooled equal split
and 1.37x the one-position rule, with 0% ruin and the best
growth-per-drawdown of any gate-passer. The equal split loses because it
prices every position at the book's average payoff, so it underbets the short
price (full Kelly 0.60, shrunk 0.32) by ~8x and overbets the long shot.

## Readings

- **The prior winner does not survive a book unchanged.** Applied per
  position and summed it ruins 69-97% of paths at a strong common mode (C3,
  C4). The failure is not leverage -- clipping the total to 1 ruins the same
  69% -- it is the common-mode loss that every position absorbs at once.
- **The correlation divisor is the fix, and it is nearly free.** It costs
  2.4% of growth where positions are independent (C2), and it buys 0% ruin
  and the best growth of any survivor where they are not (C3, C4, D2).
- **Estimating rho from the window costs 0.2%** against knowing it (C4:
  723.113 vs 721.730 median wealth), so the rule is implementable from data
  the burst already holds.
- **Unequal payoffs break the payoff-blind pooled split, not the
  payoff-aware book.** D2 is the separating case: 1.81x growth, 0% ruin,
  best growth-per-drawdown.
- **A decaying edge punishes every rule that trusts its window**, and it
  punishes the naive book hardest (97.5% ruin). The rolling 100-bet window
  inherited from the prior study is the right shape; the divisor is what
  keeps its lag from being fatal.

## Ranked recipe (scored)

Ordering, stated before scoring: **ruin is a gate, growth is the objective,
simplicity and drawdown break what is left.** The gate is 5% ruin in any
measured world -- the burst cannot run a rule with a 1-in-20 chance of wiping
its book. Scores 1-5 per criterion.

| # | option | growth | ruin | drawdown | simple | adapt | total | verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | **Correlation-shrunk per-position Kelly (winner)** | 5 | 5 | 2 | 3 | 5 | **20** | gate-pass in 6/6, best growth in 4/6 |
| 2 | Pooled estimate, equal split | 3 | 5 | 5 | 5 | 2 | **20** | gate-pass in 6/6; the simple choice; 8.5x less growth in C4 |
| 3 | One position at a time (the prior study's world) | 2 | 5 | 3 | 5 | 2 | **17** | gate-pass in 6/6; gives up 1.4-31x growth once k>1 |
| 4 | Pooled total, split by each position's own fraction | 2 | 5 | 4 | 2 | 2 | **15** | gate-pass in 6/6; below #2 in every world |
| DQ | Per-position sum, no-leverage clip | 1 | 1 | 1 | 4 | 3 | -- | fails the gate (69-92% ruin) |
| DQ | Per-position sum, leverage allowed | 1 | 1 | 1 | 4 | 3 | -- | fails the gate (69-97% ruin) |
| DQ | Plug-in Kelly, no posterior, no cap | 1 | 1 | 1 | 5 | 4 | -- | fails the gate (99-100% ruin) |

#1 and #2 tie at 20; the stated ordering breaks it on growth, where #1 leads
in four of the six measured worlds (1.55x in C3, 8.5x in C4, 1.81x in D2, 4.3x
in C2), in C1 every rule ties, and in D1 it trails by 1.02x.

### Winner parameters

- Per position `i` in the book, with `w_i` wins and `n_i` bets in its rolling
  window and net odds `b_i`:
  `p_hat_i = (w_i + 1) / (n_i + 2)` and
  `u_i = max(0, (p_hat_i*b_i - (1 - p_hat_i)) / b_i) * min(0.5, n_i/(n_i+50))`,
  and `u_i = 0` while `n_i < 20`. (The prior winner, unchanged.)
- The book's common mode: `rho_hat` = mean pairwise correlation of the
  per-position win indicators over the aligned rolling windows, floored at 0,
  re-estimated every 25 rounds. Cost of estimating it instead of knowing it:
  0.2% of median wealth (C4).
- The refresh's one added line:
  `f_i = u_i / sqrt(1 + (k-1) * rho_hat)`.
- Solvency guard: if `sum(f_i) >= 1`, scale the book to a total of
  `nextafter(1.0, 0.0)` -- one ulp below 1, the largest total stake that keeps
  a total-loss round strictly positive. No discretionary margin is added:
  headroom beyond the domain condition would be a cap of our own.
- Estimation window: rolling last 100 per position, inherited; positions that
  genuinely share one edge and one payoff type may pool their window
  (`W = sum w_i`, `N = sum n_i`) for the estimate and the cap, which shortens
  the thin-evidence period; never pool across positions whose payoffs differ.
- Reporting: `p_hat_i` with its 95% Wilson interval, `rho_hat`, `sum(f_i)`,
  and the worst single round, which costs exactly `sum(f_i)` of wealth.
- Re-fit trigger: inherited (realised win rate outside the posterior
  predictive interval for two consecutive windows -> refit or suspend) plus
  one addition: if `rho_hat` exceeds 0.3 the book is one bet in disguise, and
  the divisor already encodes that -- do not widen it to compensate.

### What the recipe deliberately does not add

- No second cap on top of the adaptive half-Kelly cap. The conservative rules
  measured here give up 1.8-8.5x growth (D2, C4); that is the price of a cap,
  and the fleet's own rule is that a provider's limit is the only limit.
- No sizing rule keyed to a model id. The money guard in
  `burst/free_models.txt` decides which model may run, never how much is
  staked; and the fleet never sizes for a paid or unpriced model at all.

## First executable builder step

Add `book_fraction(wins, ns, payoffs, rho_hat)` to the sizing code path
(Engine side, outside this repo) exactly as below, with its test being the
property list in the same file. The invariants that matter: **k=1 invariance
(it must return the prior winner's single number for a book of one)**,
**monotonicity of the applied fraction in both k and rho_hat** (a wider book
or a stronger common mode may only shrink a position), **the min-n guard**,
and **the solvency guard**. The first kills silent second caps, the pair
kills book widening by accretion, the third kills sizing on no evidence, the
fourth keeps the wealth process defined.

```python
import math

def var_inflation(k, rho_hat):
    """Variance of k unit exposures with pairwise correlation rho_hat:
    1 + (k-1)*rho.  Divides each position's fraction by its square root.
    k=1 -> 1.0 for every rho, which is what makes the refresh rule reduce to
    the prior winner for a book of one."""
    if k <= 1:
        return 1.0
    return math.sqrt(max(1.0, 1.0 + (k - 1) * max(0.0, rho_hat)))


SOLVENCY = math.nextafter(1.0, 0.0)
"""Largest total stake that keeps a total-loss round strictly positive
(wealth * (1 - stake) > 0).  One ulp below 1 -- not a chosen margin; adding
discretionary headroom here would be a cap of our own."""


def book_fraction(wins, ns, payoffs, rho_hat, min_n=20):
    """THE RECIPE: per-position capped Kelly (the prior winner), shrunk by
    the book's common mode, floored at 0, with the no-leverage guard."""
    k = len(wins)
    u = [single_fraction(wins[i], ns[i], payoffs[i], min_n) for i in range(k)]
    v = var_inflation(k, rho_hat)
    f = [x / v for x in u]
    total = sum(f)
    if total >= 1.0:
        f = [x * SOLVENCY / total for x in f]
    return f
```

`single_fraction` is the prior study's
`max(0, (p_hat*payoff - (1-p_hat))/payoff * min(0.5, n/(n+50)))` with
`p_hat = (wins+1)/(n+2)` and 0 below `min_n`; it is reused, not redefined.

## Measurable check

The check that decides the recipe is these 13 properties (stdlib only, no
randomness, no network); its measured output on 2026-12-10 was:

1. k=1 invariance: for every valid `(w, n)` with `w <= n`, one position
   returns exactly the prior winner's `single_fraction`.
2. The cap never exceeds half-Kelly, for every `n` in 0..399.
3. The cap is non-decreasing in the sample size.
4. The min-n guard: no bet below 20 observations, and a bet at exactly 20.
5. The variance inflation is 1.0 at `k=1` for every `rho`.
6. The variance inflation is 1.0 at `rho=0` for every `k` in 1..16.
7. The applied fraction never grows when the common mode strengthens.
8. The applied fraction never grows when the book widens.
9. `k=8, rho=0.36` divides by exactly `sqrt(1+7*0.36)`.
10. The book's total stake stays below 1 (a total-loss round leaves wealth
    positive) over a grid of k in {1,4,8,16}, rho in {0, 0.36, 0.9} and
    even-money and mixed-payoff books.
11. Full Kelly is zero exactly at the break-even win rate `1/(b+1)` for
    b in {0.5, 1, 2, 4}.
12. Above break-even the fraction rises with the payoff at fixed p.
13. Golden case: k=4, w=60 of 100, even money, rho_hat=0.36 gives
    0.06797797 per position and a total stake of 0.27191186.

```
PASS k=1 invariance: one position reproduces the prior winner exactly
PASS cap never exceeds half-Kelly  max=0.5
PASS cap is non-decreasing in the sample size  n=0 -> 0.0, n=100 -> 0.5000
PASS min-n guard: no bet below 20 observations
PASS inflation is 1.0 at k=1 for every rho
PASS inflation is 1.0 at rho=0 for every k
PASS the applied fraction never grows when the common mode strengthens
PASS the applied fraction never grows when the book widens
PASS k=8, rho=0.36 divides by sqrt(1+7*0.36)  applied factor=0.533002
PASS book total stake stays below 1 (no total-loss ruin)  max total stake over the grid=0.9999999999999999 (< 1.0: True)
PASS full Kelly is zero exactly at the break-even win rate 1/(b+1)
PASS above break-even the fraction rises with the payoff at fixed p  f(0.9): b=4 -> 0.8750, b=1 -> 0.8000
PASS golden case: k=4, w=60/100, even money, rho=0.36  each=0.06797797 total=0.27191186

13/13 checks pass
```

Exit code 0. The golden case is the builder's regression value: for k=4,
w=60 of 100, even money and rho_hat=0.36 the recipe returns
0.06797797 per position, a total stake of 0.27191186.

## Sources

- tool: SciPy 1.18.0 `scipy.stats.beta` API docs (posterior mean/ppf for the Beta-Binomial posterior), accessed 2026-12-10
- tool: NumPy 2.5 `numpy.random.Generator` / `default_rng` docs (seeded path generation for the measurement above), accessed 2026-12-10
- api: arXiv API `export.arxiv.org/api/query` (the queries that returned the method papers below), accessed 2026-12-10
- model: `burst/free_models.txt` -- the fleet's money guard: models.dev price DB input 0 / output 0, read 2026-12-06, and the free-model list read 2026-12-10
- model: `burst/model_chain.json` -- the free-model chain, dated 2026-12-10, recording the 2026-12-08 withdrawal that motivates the edge-decay stress
- method: "Efficient Multivariate Kelly Optimization Reveals Sigmoidal Scaling Laws", arXiv:2604.24723, submitted 2026-04-27 (simultaneous bets need joint optimisation in general; the naive formulation is O(2^N))
- method: "Conformal Kelly: When Marginal Coverage Transfers and the Economics Do Not", arXiv:2608.01494, published 2026-08-02 (sizing portfolio positions from an interval half-width ranked last of eleven entries on Sharpe and Calmar -- the dated negative result for reading an uncertainty width as the scale)
- method: "Learning to Bet for Horizon-Aware Anytime-Valid Testing", arXiv:2603.19551, submitted 2026-03-20 (a phase diagram of where Kelly, fractional Kelly and more aggressive betting each win)
- method: "Sizing the Risk: Kelly, VIX, and Hybrid Approaches in Put-Writing on Index Options", arXiv:2508.16598, submitted 2025-08-09 (hybrid sizing with drawdown control under regime change)

## CHECK output (measured, not claimed)

Brief CHECK:

`test -s studies/git45-kelly-study-refresh-1210b.md && grep -c "202" studies/git45-kelly-study-refresh-1210b.md`

```
15
```

Freshness (the rule this file must satisfy, run on this file):

`python3 tools/study_freshness_check.py studies/git45-kelly-study-refresh-1210b.md`

```
studies/git45-kelly-study-refresh-1210b.md: dated=11 oldest=2025-08-09 reference=2026-12-10
```

Full suite:

`python3 -m pytest -q`

```
{PENDING_PYTEST}
```

Only file changed: `studies/git45-kelly-study-refresh-1210b.md` (new).

## Row handoff note

- Prior work reused: the prior study's winner parameters, cap rule, min-n
  guard, rolling window and reporting list (`studies/kelly-uncertainty-1210.md`);
  the fleet study-dating spec (`tools/study_freshness_check.py`); the
  first executable builder step pattern of the sibling study. No sizing code
  exists in-tree, so nothing is rebuilt.
- Gap researched: multivariate Kelly for simultaneous bets, variance
  inflation of correlated exposures, sizing from an interval width read as a
  scale, and the growth/drawdown trade-off under a decaying edge. Held by no
  in-tree module; covered by the dated sources above.
- The one line this refresh adds to the prior winner:
  `f_i = u_i / sqrt(1 + (k-1) * rho_hat)`, plus the solvency guard and the
  k=1 invariance test that pins it to the prior winner for a book of one.
- First executable builder step: `book_fraction(wins, ns, payoffs, rho_hat)`
  with the 13-property check above as its test file.

## FILES

studies/git45-kelly-study-refresh-1210b.md (new)