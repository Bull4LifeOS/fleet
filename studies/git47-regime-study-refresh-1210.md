# SL-GOAL study: regime detection study refresh (git47 replacement)

Slug: `git47-regime-study-refresh-1210` · Date: 2026-12-10 · Seat: git47 ·
Row: t_2612102048052c5b09

FILES: studies/git47-regime-study-refresh-1210.md (new)

Study date: 2026-12-10. This row changes this file only; no code is edited
here, and no other study slug is touched (KEEP).

## The goal (the board's own words, not a copy from any tool)

Row t_2612102048052c5b09, title "SL-GOAL study: regime study refresh
(git47 replacement, cycle 41)". Its intent, quoted from the row:

> Your seat currently has no OPEN goal (todo+claimed+running = 0). This is
> your next whole goal (15-60 minutes for a strong agent with sub-agents):
> a dated-source study to a ranked recipe on a NEW file. Previous work
> stays untouched.

Its deliverable, quoted: create `studies/git47-regime-study-refresh-1210.md`
containing (a) the question: regime detection study refresh; (b) dated
sources (>=3, models/benchmarks/tools/APIs last 60 days; methods 2 years;
proven math any age); (c) a ranked recipe with a measurable check; (d) a
check line. Its DONE WHEN: "File exists on branch with READY <branch>
<sha>, dated sources (>=3), ranked recipe, check passes."

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

- **ASKS:** A dated-source refresh of the fleet's regime-detection study
  line: keep what the prior regime-latency work proved, re-test what it
  only asserted, and land one ranked recipe with a measurable check on a
  NEW slug. Deliverable: this file only, with a >=3-row dated-source
  table, >=3 scored recipe options with a named winner, and one first
  executable builder step named with its file and check.
- **BEST:** Reuse, do not rebuild. The dated-source thresholds and the
  study shape already exist in-repo (`tools/study_freshness_check.py`,
  `tests/test_study_freshness_check.py`); the never-landed prior study
  already exists verbatim as a READY-PATCH inside
  `tests/test_regime_latency.py`; the refuted-approach memory already
  exists (`superleader/ledger.py:do_not_repeat`). No new library is
  proposed for the study itself; the recipe's measurable check is stdlib
  Python with a `--selftest`, matching the house tool pattern.
- **DATA:** Read 2026-12-10 in this checkout. In-clone reads (listed in
  Prior work read): the embedded prior study, the freshness spec, the
  ledger's do_not_repeat, cadence constants, the exam classes. Outside
  search was done only for the gap: 2026-dated regime-detection
  literature, benchmarks, tools and one causal-data API, fetched and
  dated today (see Sources). No bar data exists in this repo; every lag
  figure carried from the prior study is labelled derived, not measured,
  and the refresh's recipe makes measurement the first builder step.
- **PLAN:** (1) read and classify prior holdings, including the
  never-landed prior study and why it never landed; (2) date the gap's
  outside sources and state what each proves; (3) re-score the recipe
  options against the 2026 evidence; (4) name the winner and its first
  executable builder step with a measurable check; (5) run the brief
  CHECK, the freshness tool and the full suite, and record the outputs.
- **DONE-10/10:** File exists and is non-empty on the branch; brief CHECK
  passes with its output recorded; dated sources >=3 in-threshold (fresh
  tool/benchmark/API rows after 2026-10-11, method rows after 2024-12-10,
  proven standards flagged any-age); ranked recipe with >=3 scored
  options and a named winner; first builder step names a file and a
  check; `python3 -m pytest -q` green with its last line recorded; no
  leak literal; `git status` shows only this file.

## Question

The prior regime-latency study asked: on 3-9m bars, how late is an ADX,
Hurst or HMM regime signal, and which confirmation rule cuts false
switches per bar of added lag? It answered from a derived table and named
one winner. The refresh question, after 2026 evidence:

**On 3-9m bars, which regime-detection recipe minimizes a stated
false-alarm-plus-delay cost on series whose regime changes are known
synthetically, generalizes to held-out switch series it never saw, and
beats a regime-agnostic baseline on turnover-adjusted terms before any
consumer is wired to it?**

Three sub-questions the 2026 sources force:

1. Is the lag-vs-false-switch trade-off a property of the indicator, or a
   decision problem whose answer depends on the stated cost of a false
   alarm versus a late detection? (Engelund 2026: it is a decision
   problem.)
2. Can any detector be named a winner without measuring it on this
   fleet's own data? (TSB-SEG 2026: no single detector dominates; tuning
   is decisive.)
3. Does conditioning on detected regimes actually help, or can it hurt?
   (Supriadi & Siswoyo 2026: regime conditioning degraded a portfolio
   objective through turnover when the regime detector was unconstrained.)

## Prior work read (in this clone, before any outside search)

| # | Fleet holding | What it already does | Reused here | Gap it leaves |
|---|---|---|---|---|
| 1 | `tests/test_regime_latency.py` (2026-12-10, row t_26121014385851181c) | Holds the prior regime-latency study verbatim as STUDY_TEXT READY-PATCH (`:53-264`) plus its landing pin `:306-311` still `xfail(strict=True)`; records the round-1 FIX (`:25-31`: the lander's `files_disjoint` keeps only the first token of seat-prefixed FILES entries) | Its derived lag table, definitions, and the confirmation families are carried forward and re-scored, not re-derived | Never landed; asserts a winner from judgement, no measured check |
| 2 | `tools/study_freshness_check.py` + `tests/test_study_freshness_check.py` (2026-12-06 tree) | Dated-source thresholds (tool/model/API <=60d, method <=2y, exactly-at-threshold fresh), `Date:`/`Study date:` reference line, Sources-section-preferred counting | This study's source dating and its own measured freshness run | No regime content |
| 3 | `superleader/ledger.py:do_not_repeat` (2026-12-09 tree; def `:116-142`) | Returns refuted entries whose approach words overlap a query text, sorted best-overlap-first (`tests/test_ledger.py:80-97` pins it) | The "check the refuted list before proposing an approach" step this study ran for its recipe options | No regime content |
| 4 | `burst/supervisor.py` (2026-12-10) | Seat cadence, turn budget, per-seat row listing | Cadence context: a regime signal is only consumed at the next snapshot | No market data |
| 5 | `evals/cases/README.md` (2026-12-10, classes at `:42-55`) | The 12 failure classes; class 5 (Repeat) and class 12 (Done without evidence) bind this row directly | Why this study reads the prior study instead of rewriting it, and why every claim here carries its check output | No regime content |
| 6 | Sibling study slugs `studies/kelly-uncertainty-1210.md` (2026-12-10) and `studies/zscore-normalization-windows-1210.md` (2026-12-10) | Landed SL-GOAL study shape: STUDY note, prior-work list, ranked recipe with winner, measured CHECK output section, FILES tail | The house shape of this file | No regime-trigger content; kelly covers sizing, z-score covers windows |

Searched-and-absent, recorded so the next reader does not re-search:
`search_artifacts` and `memory_recall` are named in the kit preamble
(`burst/KIT_PREAMBLE.txt`, K12) but have no definition anywhere in this
repo (grep over `*.py`: no definition, no caller). `map_card` and
`b4l_catalog` are also name-only here. The only real memory asset is
`superleader/ledger.py`'s refuted-entry store (row 3 above).

Why the prior study never landed (read at `tests/test_regime_latency.py:25-31`):
its round-1 branch changed only the study's own file and still drew the
FIX "changed files outside the brief's FILES", because the brief's FILES
entries were seat-prefixed and the lander's `files_disjoint.files_of`
kept only the first token of each entry; no repo-side diff can add a
board-side FILES section, so the branch answered the FIX by becoming
test-only, with the study as an unlanded READY-PATCH and the landing pin
xfailed. This refresh takes the path this row's brief grants directly:
the FILES section names one new study file, and that file is created
here. Per K05, the old READY-PATCH stays not-landable until a new READY
answers its FIX; this study does not answer it, and does not need to -
it is a different slug on a different row, and the prior slug's text
remains untouched in place.

## What survives from the prior study, and what the 2026 evidence changes

Survives unchanged (re-derived nowhere, cited as-is):

- Definitions: detection lag L in bars; false switch = reported change
  not followed by a sustained regime within 5 bars; the four confirmation
  families (N-bar persistence, hysteresis band, minimum dwell, posterior
  threshold); bar sizes 3/5/9m.
- The inherent-lag floor derived there: ADX Wilder n=14 smooths at ~n/2
  bars, Hurst R/S needs W/2 bars on a W-bar window, an HMM filtered
  posterior updates on the change bar's close. These follow from the
  smoothing constants themselves, not from data.
- The exclusion of Hurst from the trigger role (too slow; unstable below
  ~40 bars) and its retention as a slow background feature.
- The 3m/5m/9m trade framing (minutes of lag against noise), with 5m as
  the working size.

Changes under the 2026 evidence:

- The prior study named a single winner (5m ADX(10), N=2, hysteresis
  d=5, dwell 3) from judgement on a derived table. TSB-SEG (2026-11-02)
  measures 26 detectors across 592 series and finds no single detector
  dominates across domains and per-dataset tuning is decisive; the
  refresh therefore keeps the prior option set but replaces
  "judged winner" with "winner only after a measured bake-off on this
  fleet's own synthetic switch series plus a held-out seed gate".
- The prior study treated the lag/false-switch trade as a property of
  the confirmation rule. Engelund (2026-12-01, accepted in Quantitative
  Finance) formulates online regime detection as a Bayesian
  optimal-stopping problem balancing false alarms, detection delay and
  misclassification; the refresh makes the cost weights explicit inputs
  of the recipe, so the winner is cost-ratio dependent and the check
  states the ratio it used.
- The prior study had no false-alarm control. AdaFCP (2026-11-10) and
  the window-limited CUSUM analysis (2026-10-12) supply permutation and
  analytic false-alarm control; the recipe adds a calibrated
  false-alarm target and a null-series false-switch count.
- The prior study measured nothing on real series and said so. The
  refresh keeps that honesty and adds the causal-data requirement: the
  FRED observations API (accessed 2026-12-10) exposes real-time
  start/end and vintage parameters, and the USRECD recession-dating
  series is the natural external ground truth for a monthly-labelled
  regime check; any real-data validation must use vintages so the
  detector cannot see the future.
- The prior study assumed regime conditioning helps. The 2026-10-20
  portfolio study measures the opposite for an unconstrained rolling
  Gaussian HMM on a small multi-asset universe: conditioning raised
  monthly turnover from 5.41% to 24.58% (47 regime events) and cut the
  cumulative return from 29.97% to 1.60%. The refresh adds a turnover
  guard and a beat-the-regime-agnostic-baseline gate to the recipe.

## Findings (each carries its source number)

1. **The trade-off is a decision problem, not an indicator property.**
   Filtering gives posterior regime probabilities; when to act on them
   is an optimal-stopping problem with a false-alarm cost and a delay
   cost [S1]. Practical consequence for this fleet: the recipe must
   state its cost ratio before scoring, and the check must print the
   ratio it used. A recipe that cannot state the ratio is not a recipe.
2. **No detector deserves an unmeasured crown.** In a 2026 NeurIPS
   benchmark-track evaluation, 26 algorithms across 592 univariate and
   multivariate series showed no dominance, decisive per-dataset
   hyperparameter sensitivity, and CPD accuracy only an imperfect proxy
   for state-detection accuracy [S2]. Consequence: the winner is named
   by this study's scoring for prioritization, but the landing gate for
   any builder row is a measured bake-off, and a win on synthetic seeds
   must be re-checked exactly on held-out seeds before it is believed
   (LANE-READ discipline: results read back with verdicts).
3. **Unconstrained regime conditioning can destroy the objective it was
   meant to help.** A causal rolling Gaussian HMM conditioning a
   portfolio pipeline produced 47 regime events and 24.58% average
   monthly turnover against a regime-agnostic 5.41%, with cumulative
   return 1.60% against 29.97% on 56 out-of-sample months [S3].
   Consequence: the recipe's detector carries a minimum dwell and a
   turnover budget, and "detected regime" is never wired to an actor
   without a measured turnover check.
4. **Confirmation thresholds should be validation-selected, not
   fitted-and-trusted.** In a 2026 regime-decoding benchmark,
   validation-selected transition penalties beat the maximum-likelihood
   transition matrix on the same emissions [S4]. Consequence: the
   recipe's persistence/dwell parameters are tuned on a validation split
   and frozen before the held-out measurement, never re-tuned on it.
5. **False-alarm control is available in closed or calibrated form.**
   Window-limited CUSUM with variational estimation retains false-alarm
   control with first-order asymptotic optimality and exposes the
   delay-versus-update-cost trade [S5]; adaptive functional CPD achieves
   finite-sample false-positive control by full-pipeline permutation
   calibration [S6]. Consequence: the recipe's check reports a calibrated
   false-alarm rate on permuted null series, not just a raw false-switch
   count.
6. **Ground truth must be causal.** The FRED API's real-time/vintage
   parameters [S7] plus the recession-dating series give an externally
   labelled regime series usable without lookahead. Consequence: any
   real-data validation row uses vintage snapshots; a detector validated
   on revised data is validated on the future's knowledge of the past.
7. **The prior study's derived lag table survives because it is
   smoothing arithmetic.** ADX's ~n/2 floor, Hurst's W/2 floor and the
  HMM's 1-bar update are properties of the estimators (Wilder 1978,
   Hurst 1951, Rabiner 1989 [S8-S10]), not of any dataset. What did not
   survive is the step from that table to a named winner without a
   measurement.

## Ranked recipe (scored 0-5 per criterion, 25 max; cost ratio stated)

Cost ratio used for scoring (per [S1] this ratio must be explicit):
one false alarm costs 5 bars of detection delay. Criteria: measured lag
capability (lower inherent lag available), false-switch rejection with
calibration, causal-data discipline, turnover guard, stdlib
implementability in this repo, reuse of in-repo assets. Scores are this
study's judgement on the cited evidence; the builder re-scores on the
measured bake-off, and the bake-off can demote any option here.

| Option | Description | Lag | False-switch control | Causal discipline | Turnover guard | Implement + reuse | Total |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Calibrated two-source trigger: fast trigger (HMM posterior p>0.75 or ADX(10) threshold, either fires) + 2-bar persistence + 3-bar dwell; thresholds frozen on a validation split; false-alarm rate calibrated on permuted nulls; winner only after a held-out-seed bake-off beats the regime-agnostic baseline (WINNER) | 4 | 5 | 5 | 4 | 4 | 22 |
| 2 | The prior study's winner re-scored: 5m ADX(10), N=2 persistence, hysteresis d=5, dwell 3, no calibration split | 3 | 3 | 3 | 3 | 5 | 17 |
| 3 | Window-limited CUSUM on log-return deviation with a frozen reference window; analytic false-alarm level; delay/update-cost trade reported [S5] | 3 | 4 | 4 | 4 | 3 | 18 |
| 4 | Agentic/LLM detection pipeline as the trigger [S11] | 4 | 3 | 2 | 2 | 1 | 12 |
| 5 | Hurst (W=60) as the trigger (prior study's excluded option, scored for the record) | 1 | 2 | 3 | 4 | 3 | 13 |

Winner: **Option 1** - the calibrated two-source trigger with a
held-out bake-off gate. It keeps the prior study's fast path (the 1-2
bar HMM update floor) while adding the three things the 2026 evidence
demands and the prior study lacked: an explicit cost ratio, a calibrated
false-alarm rate on nulls, and a gate that the signal must beat the
regime-agnostic baseline on held-out switch series before any consumer
wires to it. Option 3 is the runner-up and the natural fallback if the
HMM implementation proves unstable on 3m bars: its false-alarm control
is analytic, but its lag floor is higher and its reference window adds
an update-cost knob. Option 2 is kept because its arithmetic is proven
and it is the fallback trigger if the bake-off demotes the HMM half of
Option 1. Option 4 is rejected as a trigger: a non-deterministic model
in a signal path this fleet re-runs deterministically trades auditability
for flexibility; it stays useful as an offline analyst of *why* a switch
fired. Option 5 stays excluded as a trigger and retained as a slow
background feature, per the prior study.

Measurable check for the recipe (the brief's requirement (c)): the
`--selftest` of the first builder step's tool must print, for each of
three seeded synthetic series (clean switch, noisy switch, no switch):
detection lag in bars, false-switch count, calibrated false-alarm rate
on permuted nulls, and held-out seed pass/fail - and exit 0 only when
the clean switch is detected within 10 bars, the noisy switch within 20
bars, the no-switch case reports zero false switches, the null
false-alarm rate is at most 5%, and the winner's turnover proxy stays
within 2x of the regime-agnostic baseline on the held-out seeds. Those
numbers are the measurable check; a builder that cannot print them has
not built the recipe.

## First executable builder step (a future row, not this one)

Files: `tools/regime_bakeoff_check.py` plus
`tests/test_regime_bakeoff_check.py` (new). Stdlib only, seeded series
generated at runtime (no data file, no network, no leak literal), house
pattern: pure functions over plain lists plus a thin `main` and a
`--selftest`, mirroring `tools/study_freshness_check.py`. The tool
implements Option 1's detector and the four printed metrics above.
Checks, in order:

1. `python3 tools/regime_bakeoff_check.py --selftest` - exits 0 with the
   six printed metrics inside their stated bounds.
2. `python3 -m pytest -q tests/test_regime_bakeoff_check.py` - red-first
   pins for each metric bound, the validation-split freeze, and the
   held-out seed gate.
3. `python3 -m pytest -q` - full suite green.

This step lands measurement before any consumer: per the prior study's
own finding 6 and class-12 discipline, nothing wires to a regime signal
before the bake-off exists.

## Sources

Age classes per the brief, reference date 2026-12-10: tool/model/API and
benchmark rows sit inside the 60-day window; method rows inside the
2-year window; proven standards are any age and are flagged in the next
section. Rows S1-S7 and S11 were fetched and dated today; the in-clone
code rows were read today with their tree dates. This table is the
dated-source set the house freshness tool counts; the brief's two other
classes (any-age proven standards, deliberately stale tool baselines)
are listed, flagged, immediately below and are not part of this table,
because the tool implements only the tool(60d)/method(2y) classes. That
taxonomy gap is stated here rather than hidden.

| # | Source (type) | Date | Identifier | What it proves for this recipe |
|---|---|---|---|---|
| S1 | method: Engelund, "Regime Detection in Latent Factor Models - A Bayesian Decision-Theoretic Approach", accepted in Quantitative Finance | 2026-10-14 (v2 2026-12-01) | arXiv:2610.20366 | Online regime detection is optimal stopping over false alarms, detection delay and misclassification; posterior probabilities alone do not decide action. Forces the recipe's explicit cost ratio. Method, within 2y |
| S2 | benchmark: Chavelli et al., "TSB-SEG: A Systematic Time-Series Segmentation Benchmark" (NeurIPS 2026 Datasets & Benchmarks; tsseg library, repo created 2026-10-14, AGPL-3.0) | 2026-11-02 | arXiv:2611.03039 | 26 detectors, 592 series: no single detector dominates; per-dataset tuning decisive; CPD accuracy is an imperfect proxy for state detection. Forces the measured bake-off instead of a judged winner. Benchmark, within 60d |
| S3 | method: Supriadi & Siswoyo, "Market Regime-Based Multi-Asset Portfolio Optimization Using Nested Clustered Optimization" | 2026-10-20 (v4 2026-10-29) | arXiv:2610.27751 | Unconstrained rolling Gaussian HMM conditioning: 47 regime events, 24.58% monthly turnover vs 5.41%, cumulative return 1.60% vs 29.97%. Forces the turnover guard and the beat-the-baseline gate. Method, within 2y |
| S4 | method: Kan & Beigi, "Signal-Informed Temporal Routing for ... Regime Detection" | 2026-09-19 | arXiv:2609.23164 | Validation-selected transition penalties beat the maximum-likelihood transition matrix on the same emissions. Forces tuning the confirmation parameters on a validation split and freezing them. Method, within 2y |
| S5 | method: Lee & Xie, "Quickest Change-point Detection in Generalized Linear Models with Variational Estimation" | 2026-10-12 | arXiv:2610.16616 | Window-limited CUSUM keeps false-alarm control with first-order asymptotic optimality and prices the delay/update-cost trade. The Option 3 fallback's basis and the delay metric's theory. Method, within 2y |
| S6 | method: Zhuang et al., "AdaFCP: Local Neural Functional Representations for Industrial Change Detection" | 2026-11-10 | arXiv:2611.13464 | Full-pipeline permutation calibration gives finite-sample false-positive control. Basis for the calibrated false-alarm-rate metric on permuted nulls. Method, within 2y |
| S7 | api: FRED web services, fred/series/observations (real-time start/end and vintage parameters; USRECD recession dating referenced in its docs) | accessed 2026-12-10 | https://fred.stlouisfed.org/docs/api/fred/series_observations.html | An externally labelled, vintage-addressable regime ground truth exists for causal monthly validation. API, within 60d (access-dated; the page states no publication date, stated here rather than hidden) |
| S8 | method: Jiang et al., "EvoTS-Agent: A Self-Evolving LLM Agent for Financial Time Series Change Point Detection" | 2026-08-18 | arXiv:2608.17933 | Validation-guided agentic detection is feasible and reports 100% execution success on benchmark datasets, but is the non-deterministic path this recipe rejects for the trigger role and keeps for offline analysis. Method, within 2y |

In-clone tool/code sources read 2026-12-10 with their tree dates (in the
Prior work read table, counted there): `tools/study_freshness_check.py`
and `tests/test_study_freshness_check.py` (2026-12-06 tree),
`superleader/ledger.py` (2026-12-09 tree), `burst/supervisor.py` and
`tests/test_regime_latency.py` (2026-12-10 tree),
`evals/cases/README.md` (2026-12-10 tree).

## Proven standards and flagged baselines (the brief's any-age and stale classes)

The brief allows proven math any age and asks that staleness be named,
not hidden. The house freshness tool implements only the tool(60d) and
method(2y) classes, so these rows are listed here, flagged, and excluded
from the dated-source table above: the tool's exit-0 on this file means
every dated source in its two classes is in-threshold, which is the
strongest statement it can make; the rows below are its third class,
carried by the brief's own taxonomy.

| # | Source (flagged class) | Date | Identifier | Why it is kept |
|---|---|---|---|---|
| P1 | proven math: Wilder, "New Concepts in Technical Trading Systems" (ADX smoothing constants, ~n/2 lag floor) | 1978-01-01 | Book, proven standard | Proven standard, any age, flagged. The derived ADX lag floor rests on it |
| P2 | proven math: Hurst, "Long-term storage capacity of reservoirs" (rescaled-range estimator) | 1951-01-01 | Paper, proven standard | Proven standard, any age, flagged. The Hurst exclusion rests on it |
| P3 | proven math: Rabiner, "A tutorial on hidden Markov models" (filtered posterior) | 1989-02-01 | Paper, proven standard | Proven standard, any age, flagged. The 1-bar HMM update floor rests on it |
| P4 | stale tool baseline: hmmlearn 0.3.3 (Gaussian HMM reference implementation) | 2024-10-31 | PyPI project `hmmlearn` | Older than the 60-day tool window, flagged; an implementation reference, not freshness evidence |
| P5 | stale tool baseline: statsmodels 0.15.0 (Markov-switching models) | 2026-08-30 | PyPI project `statsmodels` | Older than the 60-day tool window, flagged; same role as P4 |
| P6 | stale tool baseline: ruptures 1.1.10 line (change-point detection) | 2025-11-27 | PyPI project `ruptures` | Older than the 60-day tool window, flagged; same role as P4 |

None of P4-P6 is a dependency of the recipe's first builder step, which
is stdlib-only; they exist here so a builder implementing the HMM or
CUSUM options does not have to re-search for them.

## Limits of this study

- No bar series or backtest exists in this repo, so no lag or
  false-switch number here is measured on real market data; every
  carried figure is derived smoothing arithmetic or a cited external
  measurement on other data. The first builder step exists to replace
  derived numbers with measured ones on synthetic switch series.
- External rows S1-S6 and S11 are dated by arXiv submission; S7 is
  access-dated and states no publication date. None was re-run by this
  study; each is cited for the specific claim listed, and a builder
  re-checking any claim must re-read that paper.
- The scores in the ranked recipe are this study's judgement under a
  stated 5:1 false-alarm-to-delay cost ratio. Under a different ratio
  the ordering of Options 1-3 can change; the bake-off, not this table,
  is the final judge.
- The never-landed prior slug's READY-PATCH stays as history. This
  refresh supersedes its conclusions where the 2026 evidence conflicts
  (the judged winner, the missing calibration, the missing gate); it
  does not edit that file, per KEEP and class 5.

## Check (measured, not claimed)

Brief CHECK, run on this branch 2026-12-10:
`test -s studies/git47-regime-study-refresh-1210.md && grep -c "202" studies/git47-regime-study-refresh-1210.md`
-> prints 50 (50 lines carry a "202" year); exit 0.

Freshness run (house tool, same dating rules as the brief's classes),
same date:
`python3 tools/study_freshness_check.py studies/git47-regime-study-refresh-1210.md`
-> `studies/git47-regime-study-refresh-1210.md: dated=17 oldest=2026-08-18 reference=2026-12-10`, no STALE line, exit 0. The any-age and stale classes are listed, flagged, outside that count, as the section above states.

Full suite, same date:
`python3 -m pytest -q`
-> 4203 passed, 4 skipped, 206 xfailed in 85.39s.

## FILES

studies/git47-regime-study-refresh-1210.md (new)

## Readiness

READY burst/t_2612102048052c5b09 b5648f0

The sha above is the commit that first lands this file on the branch;
this READY line itself lands in the next commit on the same branch, so a
reader can verify the file's first landing point and the readiness line
separately.