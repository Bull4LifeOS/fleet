# SL-GOAL study: RSI layers study refresh (git42 replacement, cycle 41)

Slug: `git42-rsi-layers-study-refresh-1210`
Study date: 2026-12-11
Seat: git42 · Row: t_261210204759854b63
Branch: burst/t_261210204759854b63

FILES: studies/git42-rsi-layers-study-refresh-1210.md (new)

## The goal (the board's own words)

Row t_261210204759854b63, title "SL-GOAL study: rsi layers study refresh
(git42 replacement, cycle 41)". Its intent, quoted from the row: a
dated-source study to a ranked recipe on a NEW file; previous work stays
untouched; prior rounds own their `studies/*.md` slugs, this row's file
goes in `studies/` (root) and `docs/` is not edited.

Deliverable, quoted: create this file containing (a) the question: RSI
layer studies refresh with dated sources; (b) dated sources (>=3,
models/benchmarks/tools/APIs last 60 days; methods 2 years; proven math
any age); (c) a ranked recipe with a measurable check; (d) a check line.
DONE WHEN: file exists on branch with a READY line (branch + sha), dated
sources (>=3), ranked recipe, check passes.

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

- **ASKS:** Refresh the fleet's RSI-layer study line one cycle on:
  keep what the predecessor study proved, re-test what it only asserted
  or deferred, and land one ranked recipe with a measurable check on a
  NEW slug. RSI here is the Relative Strength Index family (fast RSI,
  stochastic RSI, higher-timeframe RSI), as in the predecessor.
- **BEST:** Reuse, do not rebuild. The predecessor study already scored
  the composition options and named a winner; four sibling studies it
  deferred to (walk-forward/PBO, z-score windows, regime, volatility)
  have since landed in-tree. The refresh re-scores the option set
  against those landings plus sources fetched today, upgrades the
  sensitivity variant and the validation plug-ins, and leaves the
  predecessor file untouched.
- **DATA:** Read 2026-12-11 in this checkout: the predecessor study,
  the landed siblings it deferred to, the freshness tool
  (`tools/study_freshness_check.py:1-230`), and the brief CHECK run red
  first (exit 1, file absent). Outside search was only for the gap:
  arXiv API query for "relative strength index" (newest relevant hit
  verified on its abstract page) and live verification of every dated
  source below (arXiv abstract pages / Crossref records, fetched
  2026-12-11). No bar data exists in this repo; no profit figure is
  carried as evidence for this fleet.
- **PLAN:** (1) classify predecessor claims into survives / amended /
  deferred under the landed siblings and new sources; (2) date and
  verify >=3 sources inside the strictest (60-day) class; (3) re-score
  >=3 options under the predecessor's own criteria weights with a named
  winner; (4) state the winner's measurable check and first executable
  builder step; (5) run the brief CHECK, the freshness tool and the
  full suite, record outputs, hand the checks to the checker agent.
- **DONE-10/10:** This file exists non-empty on the branch; brief CHECK
  exits 0 with output recorded in the Check section; freshness tool
  exits 0 (>=3 dated, none stale) at reference 2026-12-11; ranked
  recipe has >=3 scored options and one named winner; the recipe's
  measurable check and first builder step name files and commands;
  `python3 -m pytest -q` green with its last line recorded; READY line
  carries branch + first-landing sha; diff vs base is this file only.

## Question

The predecessor study (`studies/rsi-layer-composition-1210.md`, landed
the previous cycle) asked how several RSI-family layers should be
composed into ONE causal entry rule, and answered: a trailing-window
rank-Gauss composite (fast RSI + stochastic RSI + higher-timeframe RSI
veto), frozen weights 0.4/0.3/0.3, threshold 1.25, with a clipped
z-score variant as the single sensitivity run and exactly two variants
tried (its sections 5-6). It explicitly deferred validation design,
regime gating, volatility scaling and sizing to siblings that had not
landed yet (its `:48-51`, `:242-246`).

The refresh question:

**Does the predecessor's winner survive the sibling studies that have
since landed and the sources of the last 60 days — and where it does
not, what is the smallest amendment (sensitivity variant, window
discipline, validation plug-in) that the new evidence actually forces,
without widening the search?**

Sub-questions:

1. Do the landed z-score-window measurements refute the trailing
   W=1000 rank window, or only the rolling z-score sensitivity?
2. What validation stack now plugs into the recipe (purge, embargo,
   untouched tail, deflation gates), and can its PBO gate even be
   computed with only two pre-registered variants?
3. Is there a new RSI-family layer (last 60 days) strong enough to
   enter the recipe now, or only strong enough to queue as a counted
   future variant?

## Prior work read (in this clone, before outside search)

| # | Holding | What it already decided | Reused / changed here |
|---|---|---|---|
| 1 | `studies/rsi-layer-composition-1210.md` (predecessor) | Winner B rank-Gauss + HTF veto (4.45), sensitivity A rolling clipped z (4.30), weights 0.4/0.3/0.3, threshold 1.25, W=1000/min 250, two-variant cap; sources S1-S8 dated, S9 Wilder flagged | Carried as the option set and scoring weights; the winner's form is re-scored, not re-derived. This file does not edit it |
| 2 | `studies/zscore-normalization-windows-1210.md` (landed sibling) | EWMA strictly-past z wins its bake-off (hl from ESS, default hl125/ESS360, clip +-5, warmup >=64 and >=hl/2); measured on synthetic series seed 20261210: rolling W=1000 adaptation lag 730 bars and worst vol-shift behaviour, rolling250 lag 180, EWMA hl125 lag 220; unshifted-window and centered-window traps measured (`:93-124,136-138,184-210`) | Directly challenges the rolling-z sensitivity and the unexamined W=1000; its EWMA spec becomes the refresh sensitivity. Its synthetic z-series measurement is NOT a rank-percentile measurement — transfer limit stated in Findings |
| 3 | `studies/walk-forward-pbo-1210.md` (landed sibling) | Winner C full stack: leakage-proof inputs + trial ledger + CPCV finalists + DSR/PBO gates on excess returns net of costs + untouched last-20% tail opened once; purge by label-interval overlap, embargo >= max(label horizon, feature lookback); DSR >= 0.95, PBO hard-fail >= 0.50 (`:99-100,177-185,202-207`) | Supplies the validation plug-in the predecessor deferred; the two-variant cap vs PBO-matrix tension is resolved in the recipe below |
| 4 | `studies/regime-detection-1210.md` and its refresh `studies/git47-regime-study-refresh-1210.md` | Regime gate is a stand-down, never an entry generator; the refresh replaces a judged winner with a calibrated trigger + held-out bake-off and warns unconstrained regime conditioning raised turnover ~4.5x and cut return (`git47...:168-173,238-250`) | HTF veto stays an entry condition, not a regime engine; any regime plug-in must carry dwell/hysteresis and a turnover guard, and is a separate row |
| 5 | `studies/volatility-estimators-1210.md` + refresh, `studies/kelly-uncertainty-1210.md` + refreshes | Volatility/sizing plug-ins now specified, with competing winners resolved only by stating the target definition (gap-inclusive vs diffusive) and book-level correlation shrinkage | Named as plug-in points only; this refresh decides neither sizing nor vol target |
| 6 | `tools/study_freshness_check.py` + `tests/test_study_freshness_check.py` | Dating rules: reference = first `Date:`/`Study date:` line; with a Sources heading present only dates under it count; category = keyword closest to the date on the line; tool/model/api >60d stale, method >2y stale (`tools/study_freshness_check.py:18-77,104-137`) | This file's source dating, table layout (category word immediately before each date, one date per line, proven math under a separate heading) and its measured freshness run |

Searched-and-absent, recorded so the next reader does not re-search:
case-insensitive `RSI` over `studies/` hits only the predecessor, one
false positive (`RSIV-Harness` substring, `studies/git11-...:52`), and
one sibling-slug mention (`studies/mean-reversion-evidence-1210.md:98`).
No other RSI-layer work exists in-tree. The kit preamble names
`search_artifacts`, `memory_recall`, `map_card`, `b4l_catalog`; no
definition or caller for them exists in this repo (same finding as the
landed refresh studies), so the ledger/freshness tooling above is the
real in-repo memory surface used here.

## What survives, what changes, what is deferred

Survives unchanged (re-derived nowhere, carried from the predecessor):

- Layer definitions and timing contract: Wilder RSI, stochastic RSI
  over trailing RSI, HTF RSI on completed bars carried forward,
  execution no earlier than the next bar (predecessor `:194-213`).
- Frozen weights 0.4/0.3/0.3 and threshold 1.25 for the first
  evaluation; changing any of them starts a new counted variant.
- Search discipline: few pre-registered variants, all reported
  (predecessor S8; strengthened below by R4).
- Future-invariance as the primary causal test — the landed
  walk-forward study confirms deflation statistics do not catch a
  leaky pipeline, so the gate never replaces this test.

Changes under the landed siblings + new sources:

- **Sensitivity variant upgraded.** The predecessor's sensitivity
  (rolling W=1000 clipped z) is the weakest measured rolling choice in
  the z-score study (lag 730 bars, vol-shift mean z^2 6.32). Refresh:
  the single sensitivity run becomes that study's winning EWMA
  strictly-past z (hl125 from ESS360, innovation and output clip +-5,
  warmup >=64 past bars and >=hl/2 seen, zero-sigma emits 0). The
  primary rank-Gauss form is NOT replaced by it (see Findings 2).
- **Percentile made strictly past.** The predecessor computed the
  percentile "within its trailing W values ending at t" (its
  `:220-222`), i.e. the current bar sits inside its own reference set.
  Refresh: the reference set is the W strictly-past values ending at
  t-1; the current value is ranked against them. Same form, one-bar
  cleaner causality, and the spike-shrinkage trap is removed by
  construction.
- **Validation plug-in specified.** Purge by label-interval overlap,
  embargo >= max(label horizon, feature lookback incl. W and the HTF
  span), CPCV for finalists, DSR >= 0.95 on excess returns net of
  costs with effective-trials count from an append-only trial ledger,
  untouched last-20% tail opened once (sibling row 3). PBO is reported
  only when the ledger holds a candidate-by-period matrix; with the
  two pre-registered variants it is `n/a (no matrix)` with that reason
  printed — never a fabricated number.
- **Bar floor for in-loop deflation.** If any future search recomputes
  its acceptance bar from the running ledger, the bar carries the
  pre-registered variance floor and monotone high-water-mark defences
  (R4); a bar that can move down as near-duplicates arrive is a bug.

Deferred (queued as counted future variants, not tried in v1):

- **Visibility-graph RSI layer (R2).** A causal 0-100 RSI variant that
  beat classical RSI in its own walk-forward test — on three
  instruments, one historical period, self-described as preliminary.
  It adds two parameters (aggregation window, visibility range) and
  no multi-timeframe evidence. It enters only as a future ledgered
  variant behind the same future-invariance test.
- Regime gating, volatility scaling target, and sizing: plug-in points
  named in Prior work row 4-5; each is its sibling row's decision.

## Findings (each carries its source number)

1. **Multi-timeframe confirmation survives as the core idea, with a
   causality caveat now explicit.** The December 2026 multi-timeframe
   RSI study (R1) again reports single-timeframe RSI rules brittle in
   volatile crypto markets and presents HTF confirmation instead;
   single-market performance claims still do not transfer. The
   transferable, causal form remains the predecessor's: completed-HTF
   carry-forward only, never a partially formed HTF bar.
2. **The z-score study refutes the rolling sensitivity, not the rank
   primary.** Its synthetic measurements (`:93-110`) rank rolling
   W=1000 worst on adaptation (730 bars) and vol-shift distortion
   (mean z^2 6.32, frac |z|>3 0.20) and EWMA hl125 best on vol shift
   (3.66 / 0.10). But those series are synthetic normal z-scores, not
   bounded RSI percentiles; and R3 shows measured shift severity does
   not reliably predict degradation for instance-normalized systems.
   Conclusion: demote rolling-z to rejected, promote EWMA-z to the
   sensitivity slot, keep rank-Gauss primary — and let the builder's
   synthetic bake-off (below) measure rank vs EWMA on RSI-shaped
   series instead of settling it from the z-score table.
3. **A new causal RSI layer exists and is not yet promotable.** The
   visibility-graph variant (R2, revised 2026-10-22) selects and
   implicitly weights price increments by backward visibility, claims
   causality by construction, and beat both classical RSI and its own
   no-visibility ablation in a 30-day/7-day walk-forward over 503
   trading days on three instruments — while stating the result is
   preliminary. That is exactly a queued variant: promising form,
   counted search cost, no unseen-weeks evidence on this fleet.
4. **Search-width discipline is now three-deep.** R-carried search
   width result: the backtest always overstates the winner and the
   overstatement grows with width, with no shrinkage/combination rule
   reliably positive net of costs in that panel (predecessor S8,
   re-verified below as R8). R4 adds that an in-loop deflated bar is
   exploitable by near-duplicates (variance dilution) unless floored
   and monotone, and that 100 nominal trials collapsed to 6-8
   effective ones. R5's hash-frozen point-in-time protocol refused
   every candidate at costs + DSR. Together: two pre-registered
   variants, full ledger, floored monotone bar, untouched tail.
5. **The regime plug-in must not become a second entry engine.** The
   landed regime refresh (Prior work row 4) replaces a judged winner
   with a calibrated, bake-off-gated trigger under an explicit
   false-alarm/delay cost ratio, and documents unconstrained
   conditioning destroying its objective via turnover. For RSI layers
   the consequence is narrow: the HTF veto remains a veto, exit-on-
   veto-flip remains as specified, and any regime stand-down wired
   later carries dwell/hysteresis plus a turnover guard measured on
   held-out weeks.
6. **What no source supports, still:** that any composite is
   profitable on this fleet's instruments, bars or costs. Every dated
   source is a different market, asset or domain. This refresh
   delivers the corrected rule form and its gates; pass/gain is
   measured only on unseen weeks by the follow-up builder row.

## Ranked recipe (re-scored under the predecessor's criteria)

Criteria and weights are the predecessor's, unchanged, stated before
scoring: causal safety 0.25 · robustness to regime shift/outliers
0.20 · cross-instrument comparability 0.15 · few parameters /
auditability / small search width 0.20 · implementation + test cost
0.10 · signal retention 0.10. Each option scored 1 (worst) - 5 (best);
weighted total /5. The predecessor's two rejected options keep their
scores (nothing since landed bears on them); the top of the table is
re-scored under Findings 2-4.

| Option | Form | Safety .25 | Robust .20 | Compar. .15 | Params .20 | Impl .10 | Signal .10 | Weighted |
|---|---|---|---|---|---|---|---|---|
| A. Rank-Gauss primary, strictly-past percentile, HTF veto + EWMA-z sensitivity, full-stack validation (REFRESH WINNER) | Predecessor B amended: percentile vs W strictly-past values ending t-1; sensitivity = EWMA hl125 clip +-5; ledger + CPCV + DSR + untouched tail plug-ins | 5 | 4 | 5 | 4 | 3 | 4 | **4.30** |
| B. EWMA-z primary composite | Z-score study winner as the primary normalizer, same layers/veto/weights form | 5 | 4 | 3 | 5 | 4 | 3 | **4.20** |
| C. Predecessor B unchanged | Rank-Gauss W=1000 incl. current bar + rolling clipped-z sensitivity, validation deferred | 4 | 3 | 5 | 5 | 3 | 4 | **4.05** |
| D. Hard AND-stack of raw thresholds | Predecessor D, carried | 5 | 2 | 2 | 4 | 5 | 2 | **3.45** |
| E. Visibility-graph RSI layer swap | R2 indicator replaces fast RSI; stoch/HTF layers unchanged | 4 | 2 | 3 | 2 | 2 | 3 | **2.75** |
| F. Learned model on normalized layers | Predecessor C, carried | 2 | 2 | 3 | 2 | 2 | 5 | **2.45** |

Reading of the scores:

- **Winner: A (4.30).** It keeps the predecessor's winning form and
  frozen constants, and spends its changes only where evidence forced
  them: strictly-past percentile (z-score trap 2), EWMA sensitivity
  (Finding 2, measured vol-shift best), and the validation plug-in
  (ledger, interval purge, embargo sized to lookback, DSR on excess
  net costs, untouched tail). Params drops 5->4 because the ledger
  and gate parameters are now counted, pre-registered machinery —
  not free knobs.
- B (4.20) is a genuine runner-up, not a strawman: on the z-score
  study's own synthetic table it adapts fastest under vol shift.
  It loses on comparability (z units of bounded, differently-tailed
  RSI layers are less comparable than ranks) and it has never been
  measured on RSI-shaped series. The builder's bake-off below is
  what could promote it; this study does not settle it by table.
- C (4.05) is the predecessor re-scored honestly: Robust 5->3 lost
  to the W=1000 rolling measurements, Safety 4 kept (current-bar
  self-inclusion is no longer free once the strictly-past form
  exists at the same cost).
- E (2.75) is deferred, not refuted: preliminary single-period
  evidence (Finding 3) plus two extra parameters against R8/R4
  search-width discipline. It is queued as a ledgered future variant.
- D and F keep predecessor scores and reading; F's signal score
  remains in-sample only.

Recipe parameters for the winner (frozen for the first evaluation;
changing any starts a new counted variant):

- Layers/timing: as predecessor section 6 (Wilder edges: avgLoss=0
  and avgGain>0 -> 100; both zero -> 50; stoch denominator 0 -> 0.5;
  completed HTF bars only; execute at t+1 earliest).
- Normalization: trailing rank-Gauss, W=1000 strictly-past values
  (ending t-1), minimum 250 past values before any entry (burn-in
  abstentions counted, never filled), average ranks on ties,
  p=(rank-0.5)/W clipped [0.001, 0.999] through inverse normal CDF,
  clip +-3. Sensitivity variant: EWMA z, hl125, strictly past,
  innovation fed to the update clipped at +-5 sigma_prev, output
  clip +-5, emit only after >=64 past bars and >=hl/2 seen,
  sigma_prev=0 -> z=0.
- Composite/entry/exit: weights 0.4/0.3/0.3, threshold +-1.25 with
  HTF + fast sign vetoes, exit on composite zero-cross or veto flip —
  all as predecessor, unchanged.
- Validation: trial ledger append-only from the first evaluation;
  purge by label-interval overlap; embargo >= max(label horizon,
  feature lookback incl. W and HTF span); CPCV N=8-10, k=2-3 for
  finalists; DSR >= 0.95 on excess returns net of costs with
  effective-trials count; in-loop bar (if any) floored + monotone;
  PBO printed only with a candidate-by-period matrix, else
  `n/a (no matrix)`; untouched last-20% tail opened once.

Measurable check for the recipe (the brief's requirement (c)): the
follow-up builder's `--selftest`/test suite must print and pass all
of: (1) future-invariance — appending or perturbing bars after t
changes no composite, veto or z at <=t (red first on a deliberately
centered/global variant); (2) strictly-past percentile — a spike at
t does not enter its own reference set; (3) completed-HTF — an
incomplete HTF bar changes nothing; (4) edge cases — the three
zero-denominator edges above plus counted burn-in abstention;
(5) adaptation bake-off on seeded RSI-shaped synthetic series: rank
primary vs EWMA sensitivity printed side by side (adaptation lag
after a level shift, vol-shift mean z^2 / frac |z|>3 class metrics),
with the rolling-W=1000 z variant included once as the leakage/
adaptation upper-bound trap and never as a candidate; (6) gate
report: ledger count, DSR value, PBO value or its printed
`n/a (no matrix)` reason, untouched-tail-opened-once flag. The
builder row exits 0 only when (1)-(4) pass exactly and (5)-(6) are
printed with their bounds; a win claimed from (5) is re-checked on
held-out seeds/weeks it never saw before it is believed.

## First executable builder step (a future row, not this one)

Add `superleader/rsi_layers.py` (stdlib only: Wilder RSI, stochastic
RSI, completed-HTF carry-forward, strictly-past rank-Gauss primary,
EWMA-z sensitivity, frozen-weight composite) and
`tests/test_rsi_layers.py` implementing checks (1)-(4) above, red
first on the centered/global variant. Check:
`python3 -m pytest -q tests/test_rsi_layers.py`, then the full
`python3 -m pytest -q`. The bake-off and gate report (5)-(6) land as
the same row's second step or the validation row it plugs into; no
consumer wires to a composite signal before (1)-(4) are green.

## Sources

Reference date 2026-12-11 (first date line above). Every row below
was fetched and verified live on 2026-12-11 (arXiv abstract/API or
Crossref record) and sits inside the strictest brief class: all are
within 60 days of the reference, so the method 2-year window is not
needed for any row. One date per row; the category word immediately
before the date is the class the freshness tool counts (its keyword
rule, Prior work row 6). R6 is a benchmark, a brief class the tool
has no keyword for, so the tool counts it at the same 60-day default
the brief assigns benchmarks. Proven math is flagged under the next
heading and is not part of this count.

| # | Category + date | Source | Identifier | Used for |
|---|---|---|---|---|
| R1 | method 2026-12-01 | Multi-Timeframe Relative Strength Index in Bitcoin/USDT Trading (journal: Computer; Crossref record fetched 2026-12-11, issue month precision, day from licence start) | doi:10.1109/MC.2026.3673081 | Finding 1: HTF confirmation over brittle single-timeframe RSI; predecessor S1 carried and re-verified |
| R2 | method 2026-10-22 | Visibility-Graph-Based Relative Strength Indicator for Financial Market Decision-Making (revised version; abstract page fetched 2026-12-11) | arXiv:2605.01300 | Finding 3 + Option E: causal visibility-weighted RSI variant, preliminary 3-instrument walk-forward claim |
| R3 | method 2026-11-16 | Severe but Harmless: Stress-Testing Shift Severity for Frozen Time-Series Forecasters | arXiv:2611.21562 | Finding 2: measured shift severity does not reliably predict degradation; limits direct transfer of the z-score table |
| R4 | method 2026-10-14 | Can a search hold its own bar? In-loop deflation and its exploits in autonomous strategy discovery | arXiv:2611.14539 | Finding 4: variance-dilution exploit of a movable deflation bar; floored + monotone defences; 100 nominal trials -> 6-8 effective |
| R5 | method 2026-11-02 | Thinking Fast, Trading Late: System One Decision Models vs the Market (hash-frozen, point-in-time, blinded-test protocol study) | arXiv:2611.03985 | Finding 4: no pre-registered candidate survived costs + deflated Sharpe under the frozen protocol |
| R6 | benchmark 2026-11-02 | TSB-SEG: A Systematic Time-Series Segmentation Benchmark (592 series, 26 algorithms) | arXiv:2611.03039 | Finding 5 support: no single detector dominates, per-dataset tuning decisive — why no component here is crowned unmeasured |
| R7 | method 2026-10-14 | Regime Detection in Latent Factor Models: A Bayesian Decision-Theoretic Approach | arXiv:2610.20366 | Finding 5: acting on a regime posterior is an optimal-stopping problem with explicit false-alarm/delay costs, not a threshold afterthought |
| R8 | method 2026-10-14 | How Far Down the Backtest Leaderboard Should You Trust? Search Width, Reporting Bias, and Decision Quality (predecessor S8, Crossref fetched 2026-12-11) | doi:10.20944/preprints202610.1262.v1 | Finding 4: backtest overstates the winner, grows with search width; basis of the two-variant discipline |

In-clone sources read 2026-12-11 (Prior work table): predecessor and
sibling studies, `tools/study_freshness_check.py`,
`tests/test_study_freshness_check.py`. Predecessor sources S2-S7
(2025 methods) are not re-counted here; they remain cited in the
predecessor file, which this refresh does not edit.

## Proven standards (flagged, any age, not counted)

| # | Source | Date | Why kept |
|---|---|---|---|
| P1 | Wilder RSI definition and smoothing recursion, New Concepts in Technical Trading Systems (proven math) | 1978-01-01 | The layer definitions themselves; any-age flagged per brief |

The rank-Gauss mapping (empirical percentile through the inverse
normal CDF) is standard descriptive statistics, not a fitted component
or an empirical source, so it carries no date and no evidential claim
here; the strictly-past percentile trap it must avoid is Finding 2.

## Limits of this study

- No source was tested on this fleet's instruments, bar sizes or
  costs; profitability claims in R1/R2 do not transfer (Finding 6).
- R3/R6 are time-series forecasting/segmentation results; only their
  meta-lessons (severity does not predict degradation; no detector
  dominates) transfer to indicator layers, not their architectures.
- The z-score sibling's synthetic table is the only measured window
  evidence behind Findings 2 and the EWMA sensitivity promotion; it
  was measured on synthetic normal series, not on RSI layers. The
  builder bake-off exists to replace that transfer with a direct
  measurement.
- Scores in the ranked table are this study's judgement under the
  predecessor's weights. Under different weights B (EWMA primary)
  can overtake A; the bake-off, not this table, is the final judge.
- R2's revised-version date is used; its first version is older.
  The row states the revised date because that is the version
  verified live; both are inside the 2-year method window regardless.

## Check (measured, not claimed)

Brief CHECK (run 2026-12-11, before the READY line was added):
`test -s studies/git42-rsi-layers-study-refresh-1210.md && grep -c "202" studies/git42-rsi-layers-study-refresh-1210.md`
-> prints 23, exit 0 (unchanged after the READY line was added).

Freshness (house tool, same dating rules):
`python3 tools/study_freshness_check.py studies/git42-rsi-layers-study-refresh-1210.md`
-> `dated=15 oldest=2026-10-14 reference=2026-12-11`, no STALE line,
exit 0 (8 source rows plus access/reference dates in that section).

Full suite: `python3 -m pytest -q`
-> `4204 passed, 4 skipped, 206 xfailed in 271.03s`, exit 0. Checks
were re-run independently by the checker sub-agent before commit.

## FILES

studies/git42-rsi-layers-study-refresh-1210.md (new)

## Readiness

READY burst/t_261210204759854b63 9a632fb

The sha above is the commit that first lands this file on the branch;
this READY line itself lands in the next commit on the same branch, so
a reader can verify the file's first landing point and the readiness
line separately (the house two-commit pattern for study rows).
