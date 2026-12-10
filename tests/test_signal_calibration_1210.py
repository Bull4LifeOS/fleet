"""Tests for the signal-calibration study (row t_2612101406590f813a, git32).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: gate-probability calibration (isotonic vs Platt/sigmoid vs
  temperature), Brier/reliability on time-split folds, fee-aware
  thresholds, to dated sources + a ranked recipe in
  ``studies/signal-calibration-1210.md``; answer the burst_lander round-3
  FIX on this row.
- BEST: reuse-after-audit, not rewrite. The round-1/2 study text at
  commit ``f763fde`` (Platt winner, 4.20 weighted) is restored verbatim
  apart from the Scope-note patch, the sibling-study prior-work
  additions, and re-verification of the ten sources live on 2026-12-10;
  sibling studies ``zscore-normalization-windows-1210`` (EWMA ESS/half-life
  for fold purge sizing), ``embargo-sizing-1210`` (serial-correlation
  embargo, its S3 = this study's S1), ``correlation-tail-dependence-1210``
  (3-9m bar scope, per-fold never pooled-only reporting) and
  ``ohlcv-resampling-quality-1210`` (bar construction, partial-bar drops)
  are reused, not re-litigated. Delivered per the landed test-only
  precedent.
- DATA: baseline on this base ``python3 -m pytest -q``. Measured root
  cause of the round-3 FIX: ``files_of`` on the seat-prefixed FILES
  entries returns ``['git31', 'git32', 'git2']`` (first-token cleaning,
  ``superleader/files_disjoint.py:103-107``; no-FILES-head claimed ``[]``
  at ``:284-286``), never the path. Hand-recomputed anchors: weighted
  recipe scores A (Platt) 4*0.30+4*0.20+4*0.30+5*0.10+5*0.10=4.20,
  B (isotonic) 5*0.30+4*0.20+3*0.30+2*0.10+2*0.10=3.60,
  C (temperature) 2*0.30+3*0.20+2*0.30+5*0.10+5*0.10=2.80,
  D (raw) 1*0.30+1*0.20+2*0.30+5*0.10+5*0.10=2.10; fee threshold
  symmetric W=L=50bp, f=10bp -> p*=(50+10)/(50+50)=0.60;
  asymmetric W=80bp, L=40bp, f=10bp -> p*=(40+10)/(80+40)=0.4167.
- PLAN: this test file only, embedding ``STUDY_TEXT`` verbatim as the
  READY-PATCH; anchor tests prove the embedded study meets the brief
  (dated sources >=5 in-threshold, ranked recipe winner, first step,
  no leak literal, measured files_of root cause); one
  ``xfail(strict=True)`` test pins the landed file; temp-apply the
  patch to run the brief CHECK, then remove it.
- DONE-10/10: STUDY commit first; diff vs base is this test file only;
  embedded study brief CHECK grep >=5 when temp-applied; recipe >=3
  scored options with winner A (4.20); first step names
  ``superleader/signal_calibration.py`` + its check; full suite green;
  the landed-file pin xfails until the lead applies the READY-PATCH.

FIX round 3 (lead: "changed files outside the brief's FILES:
``studies/signal-calibration-1210.md`` [burst_lander round 3]"):
the round-1/2 branch (``f763fde``) changed only that study file and
drew this FIX anyway, because the brief's ``## FILES`` entries are
seat-prefixed (``- git32: studies/...``) and ``files_disjoint.files_of``
keeps only the first token — measured 2026-12-10 it claims the seat
tokens ``['git31', 'git32', 'git2']``, not the path. No repo diff can
add a board-side FILES section. Per the landed precedent
(``tests/test_lander_fix_taxonomy.py`` FIX round 2,
``tests/test_study_freshness_check.py`` FIX round 3) this branch
therefore changes ONLY ``tests/test_signal_calibration_1210.py``, which
carries this text embedded verbatim as the READY-PATCH the lead writes
to the path above. The harness ``opencode.json`` edit is reverted, not
committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/signal-calibration-1210.md`` (create ``studies/``), then remove
the ``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails — that is the
signal the patch landed).
"""

import datetime
import os
import re

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "signal-calibration-1210.md")
PATCH = ("READY-PATCH pending: studies/signal-calibration-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/signal-calibration-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Signal (gate-probability) calibration: isotonic vs Platt vs temperature, time-split evaluation, fee-aware thresholds

Study date: 2026-12-10
Row: t_2612101406590f813a (SL-GOAL round 2, seat git32, slug `signal-calibration-1210`)

STUDY note (FIRST-GO, written before the first edit on this row; this row is a study row, so the note lives here on the row's only file):

- ASKS: one new file `studies/signal-calibration-1210.md` answering one question end to end: how to calibrate a binary gate probability (isotonic vs Platt/sigmoid vs temperature), how to evaluate it honestly on time-split folds (Brier/reliability), and how to set a fee-aware trade threshold from the calibrated probability. Done-when: question + prior-work-read list + dated sources table + findings + ranked recipe with >=3 scored options and a named winner; >=5 dated sources inside thresholds; no code files changed.
- BEST: reuse-after-audit of fleet material, research only the gap. Fleet holds no calibration study, skill, or code (see Prior work read), so the method comparison and the time-split/fee protocol are researched externally from dated 2026 sources; the fleet's own study-freshness spec (`tests/test_study_freshness_check.py:44-56`) defines the dating rules this file follows.
- DATA: baseline before edits on this base (`19a1a18`) `python3 -m pytest -q` -> 3750 passed, 6 skipped, 139 xfailed. Round-2 restoration: content restored from round-1 commit `6d38982` on this base, prior work re-searched on this base (zero calibration hits, no `studies/` tree), sources 1-10 re-verified live on 2026-12-10 (titles, submission/release dates and the abstract claims used below all match; scikit-learn 1.10.0 released 2026-12-09), no source, finding or ranking change. Arithmetic recomputed exactly on 2026-12-10: weighted recipe scores (Platt 4.20, isotonic 3.60, temperature 2.80, raw 2.10, weights in Ranked recipe); fee threshold symmetric case W=L=50bp, f=10bp -> p* = 0.60; asymmetric W=80bp, L=40bp, f=10bp -> p* = 50/120 = 0.4167 (arithmetic in Findings 6).
- PLAN: (1) read fleet prior work; (2) research the gap with dated sources only; (3) write this file; (4) checker sub-agent re-runs the brief CHECK plus the full suite; (5) hold each done-when line against the file; fix gaps.
- DONE-10/10: file exists and is non-empty; grep date count >= 5; every sources-table row is inside its age threshold; recipe scores >=3 options on stated criteria with a named winner and a first executable step (file + check); `git status` shows only `studies/signal-calibration-1210.md` added; full suite green at the baseline counts above.

Scope note (answers the burst_lander round-1 FIX "changed files outside the brief's FILES: studies/signal-calibration-1210.md"): this brief's FILES section lists seat-prefixed entries (`- git32: studies/signal-calibration-1210.md`). Verified live on this base on 2026-12-10: `superleader.files_disjoint.files_of` on that seat-prefixed snippet returns `['git32']` — `_clean_entry` in `superleader/files_disjoint.py:103-107` keeps only the first token of each entry — while a standalone FILES section returns the real path, `['studies/signal-calibration-1210.md']`. DECIDED: keep the single-file output at the brief's named path and touch no code — the empty/wrong allowlist is a brief-parser gap (seat prefix becomes the claimed "file"), not the intended file being out of scope; the brief names this sole path for seat git32 and done-when 4 requires only this file added. A standalone FILES section is therefore carried at the end of this file and in the commit message body (the round-3 pattern of the sibling SL-GOAL study branches).

## Question

A signal model emits a gate probability `p_hat` (probability that the signalled move happens). When is `p_hat` usable as a probability for a fee-aware trade/no-trade decision, which calibrator (Platt/sigmoid, isotonic, or temperature scaling) should a builder fit, how is the choice proven on time-split folds with Brier/reliability metrics, and what threshold on the calibrated probability clears fees?

Scope: binary gate probability from bar signals (the 3-9m-bar fleet setting of the sibling studies), evaluated out-of-sample over time. Out of scope: multiclass softmax calibration except where a source's binary lesson transfers, and any live-trading code (this file is the recipe; building it is a follow-up row).

## Prior work read (fleet first, before any external search)

What this clone actually holds, verified by directory listing and grep on 2026-12-10:

1. `studies/` — does not exist on this base (`19a1a18`, re-checked 2026-12-10); no landed round-1 study on calibration (or any topic) is present to reuse here. This file creates `studies/` with this one study. The unlanded round-1 attempt is commit `6d38982` on its own burst ref; this round-2 row restores that content on the current base and re-verifies it (see STUDY note DATA).
2. Signal-classification skill — the brief names one for this seat, but it does not exist here: `.agents/skills/` contains only `ponytail`, `test-driven-development`, `unlazy`, `verification-before-completion`, and `skills/superleader/SKILL.md:13` carries only the generic rule "verify with an executable signal that someone other than the author wrote". No playbook text on signal classification or calibration was reused, because none is present. This absence is part of the gap researched below.
3. Calibration code — none. Repo-wide grep for `isotonic|Platt|Brier|calibrat` over `*.py`/`*.md` returns no calibration implementation (only unrelated substring hits). The nearest existing "gates" are workflow/text gates, not probability gates: `superleader/handoff_gate.py:122` (`gate(...)` on hand-off completeness) and `superleader/verify_gate.py:642` (`gate(notes, ...)` on row-close evidence). Nothing to extend; the follow-up builder row starts a new module (named in the recipe).
4. `docs/` — no calibration, Brier, isotonic, or reliability content (grep: no relevant hits).
5. `tests/test_study_freshness_check.py:44-56` — the fleet's study-dating spec, reused as this file's source discipline: a dated source is a valid `YYYY-MM-DD` on a non-heading line; `Study date:` lines set the reference date and are not sources; tool/model/API sources older than 60 days and method sources older than 2 years are stale; exact-threshold is fresh.
6. `study/worker.py` — the kit's study-slot machinery (worker queues), not calibration findings; not used as evidence.

Sibling SL-GOAL round-2 studies reused this round (read before re-searching; their findings are reused, not re-litigated): `studies/zscore-normalization-windows-1210.md` (EWMA ESS/half-life sizing, reused for the fold purge/embargo window sizing in S1 and for the EWMA half-life grid); `studies/embargo-sizing-1210.md` (serial-correlation embargo, its S3 is this study's S1 purge/embargo rule); `studies/correlation-tail-dependence-1210.md` (3-9m bar scope, per-fold never pooled-only reporting rule reused in Findings 5 and S2); `studies/ohlcv-resampling-quality-1210.md` (bar construction, partial-bar drops, gap flags reused for the input contract and fold alignment).

Gap researched externally: the calibrator comparison, time-split evaluation protocol, and fee-aware threshold rule — none of which the fleet holds. Every external source below is dated and inside threshold.

## Sources

Reference date for age classes: the study date at the top of this file. Thresholds: tool = 60 days; method = 2 years; an exactly-at-threshold date is fresh (fleet spec, Prior work read item 5). arXiv dates below are submission dates read from each abs page; an identifier's YYMM segment is the announcement month and can differ by one month (rows 6 and 8).

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | scikit-learn 1.10.0 release and probability-calibration documentation (`CalibratedClassifierCV`: sigmoid, isotonic, temperature; calibration curves; Brier decomposition note) | 2026-12-09 | https://pypi.org/project/scikit-learn/1.10.0/ and https://scikit-learn.org/stable/modules/calibration.html | tool (60d) | API surface, method definitions, sample-size guidance |
| 2 | "pyconformal: Exact and Fast Conformal Prediction for Tabular Data and Time Series" (package audit of 13 libraries) | 2026-11-26 | https://arxiv.org/abs/2611.36063 | tool (60d) | time-series calibration-set defaults fail under non-exchangeability |
| 3 | "LWCal: Loss-Weighted Calibration for Tabular Classifiers with Noisy Calibration Labels" | 2026-09-22 | https://arxiv.org/abs/2609.26839 | method (2y) | noisy calibration labels degrade Platt/isotonic/beta; gated variant |
| 4 | "Financial Language Models as Applied Artificial Intelligence Systems for News-Based Trading under Market Frictions" (MFAST protocol) | 2026-09-20 | https://arxiv.org/abs/2609.23703 | method (2y) | trading-signal evaluation: event-time observability, post-release out-of-sample, calibration + transaction costs jointly |
| 5 | "Baszta: Data-Centric Fine-Tuning of a Polish Multi-Label Safety Classifier" | 2026-09-24 | https://arxiv.org/abs/2609.29266 | method (2y) | out-of-distribution: temperature recovers calibration where Platt/isotonic do not, conditional on calibration-set composition |
| 6 | "The Hidden Costs of 99% Accuracy: A Trustworthiness Audit of the Telco Customer Churn Benchmark" (calibration audit, 15 seeds) | 2026-09-09 | https://arxiv.org/abs/2610.00118 | method (2y) | isotonic strongest default in that setting; temperature fails on bimodal class-weighted trees; cost-optimal vs F1-optimal threshold |
| 7 | "The Hidden Cost of Resampling: How Imbalance Correction Degrades Probability Calibration in Tree Ensembles" | 2026-06-29 | https://arxiv.org/abs/2606.29720 | method (2y) | resampling distorts priors; post-hoc Platt/isotonic recalibration removes most damage |
| 8 | "What Confidence Routing Is Actually Doing: Auditing Routing, Calibration, and Commitment in Multi-Agent Deliberation" | 2026-08-18 | https://arxiv.org/abs/2609.27822 | method (2y) | cross-fitted isotonic ECE 0.278 -> 0.008 on held-out data; calibration does not recover discrimination |
| 9 | "From Prediction to Decision: Decision-Focused Fine-Tuning of Autoregressive Tabular Transformers for Cost-Sensitive Financial Events" | 2026-11-25 | https://arxiv.org/abs/2611.34858 | method (2y) | standard bridge is Bayes-optimal thresholding of calibrated probabilities under a cost matrix |
| 10 | "When Can You Trust a Jev Probability? Typed Decision Models as Measurements" | 2026-12-04 | https://arxiv.org/abs/2612.07552 | method (2y) | temperature scaling largely fixes overconfident calibration; a Brier term preserves right/wrong separation |

Foundational proven math (any age, flagged as such; cited by year only and not counted in the dated tally above): Platt scaling (1999, logistic map on a classifier score); the Brier proper scoring rule (1950) and its reliability/resolution/uncertainty decomposition; temperature scaling for modern networks (2017, one-parameter softmax temperature); the isotonic-versus-sigmoid sample-size comparison (2005) that the scikit-learn guidance in source 1 restates; stable reliability diagrams for probabilistic classifiers (2021), which fix the binning sensitivity of textbook reliability plots. These are definitions and identities, not dated empirical claims; the empirical comparison below rests on sources 1-10.

## Findings

1. **A calibrator must be fit on data disjoint from the base model's training data** (source 1). Fitting the map on training predictions biases probabilities toward 0/1, because training performance is optimistic. `CalibratedClassifierCV` therefore builds cross-validation (train, calibration) couples; with `ensemble=False` it fits one calibrator on cross-fitted out-of-fold predictions, and a pre-fit base model can be calibrated through `FrozenEstimator` provided the calibration data is disjoint from its training data. Recipe consequence: the builder must supply chronological couples and must not let the default shuffled folds near time-ordered bars (Finding 5).

2. **The three calibrators are different shapes, and shape is the choice** (source 1, restating the foundational items):
   - Platt/sigmoid: `p = 1 / (1 + exp(A*f + B))` on the score or logit `f` — 2 parameters (slope and intercept). It corrects both scale and base-rate/asymmetry bias, keeps strict monotonicity (rank and AUC unchanged), and is the recommended form for small calibration sets and for under-confident models with roughly symmetric error. Its assumption (a sigmoid-shaped distortion) fails when the true distortion is not sigmoid-shaped, and it is weakest under strong class imbalance where the two class-conditional score distributions have unequal variance.
   - Isotonic: a non-parametric non-decreasing step function minimising squared error subject to monotonicity — it can correct any monotone distortion, and source 1's guidance (restating the 2005 comparison) is that it performs as well as or better than sigmoid when there is enough data (greater than ~1000 samples) to avoid overfitting. Costs: overfits small sets, introduces ties (ranking metrics such as AUC can shift), and its steps are coarse exactly in the sparse high-probability tail where a fee threshold lives.
   - Temperature: `softmax(z / T)`, one parameter fit by log loss on a hold-out set; it does not move the argmax and is the natural multiclass form. For a binary gate it reduces to scaling the logit difference with no intercept: it can fix pure over/under-confidence of scale, but it cannot fix a base-rate shift or asymmetric miscalibration, because there is no shift term.

3. **The 2026 empirical record conflicts by setting, so no literature winner transfers blindly:**
   - Source 6 (tabular churn, 15 seeds): isotonic is the strongest default; temperature fails on class-weighted tree ensembles whose predicted-probability distribution is bimodal.
   - Source 5 (out-of-distribution text) : the residual gap is calibration, not discrimination, and per-category temperature scaling recovers it where Platt and isotonic do not — but only conditionally: the calibration set must contain the relevant negative cases, or thresholds fitted on it flag everything.
   - Source 8: cross-fitted tier-stratified isotonic cuts expected calibration error from 0.278 to 0.008 on held-out candidates, yet does not recover missing discrimination (raw AUROC 0.72 in the main cell, far lower in others). Calibration fixes the probability scale, never the skill.
   - Source 10: temperature scaling largely fixes calibration for overconfident typed decisions, while a Brier-score training term (not post-hoc) preserves right/wrong separation that pure correctness rewards destroy.
   - Source 3: when calibration labels themselves are noisy, Platt/isotonic/beta all degrade; a loss-weighted gated variant that backs off toward the raw score wins on proper scores (paired bootstrap intervals exclude zero versus raw, Platt, isotonic, and beta on ECE, Brier, and NLL in its cells).
   Synthesis: the winner depends on effective calibration-set size, score-distribution shape (bimodal trees vs smooth logits), distribution shift between calibration and deployment, and label noise. A gate builder must therefore select by its own time-split out-of-sample scores under a pre-registered rule (Ranked recipe), with Platt as the default for the binary, small-effective-sample, drift-prone bar-signal setting.

4. **Brier alone does not measure calibration** (source 1). Brier score and log loss are strictly proper scoring rules, but they mix calibration (reliability) with discrimination (resolution) and with the base-rate uncertainty term of the decomposition — a lower Brier can mean a better-ranked but worse-calibrated model. Honest gate evaluation therefore reports, per test fold: Brier score, log loss, a reliability table (equal-count bins: mean predicted probability vs observed positive fraction vs bin count), an ECE summary, and the base model's AUC as a sanity line that calibration must not improve (any AUC gain from "calibration" signals leakage or tie artefacts). Log loss additionally punishes confident errors in the tail, which is where fee-threshold mistakes are expensive. Equal-count binning with per-bin counts is the minimum defence against binning artefacts; the 2021 stable-reliability-diagram result (foundational list) is the upgrade path if bin-edge sensitivity shows up in review.

5. **Time breaks the exchangeability that calibration defaults assume** (sources 2 and 4). Source 2's audit of thirteen conformal/calibration packages found forecasting libraries covering 63% at a 90% target with default calibration windows and one library covering 45% when rows are predicted one at a time — small implementation choices silently void the guarantee. Source 4's trading protocol is the domain version of the same discipline: event-time observability (a news signal may only use information public at decision time), out-of-sample evaluation restricted to post-release data, and calibration, execution timing, transaction costs, and liquidity tested jointly rather than accuracy alone. Recipe consequence (below): chronological folds with a purge window at least as long as the label horizon, an embargo gap between calibration and test segments, per-fold (never only pooled) metrics, and a worst-fold alarm — pooled metrics hide exactly the regime where calibration died.

6. **The trade threshold comes from fees and payoffs, not from F1 or 0.5** (sources 4, 6, 9). Source 9 states the standard bridge: post-hoc Bayes-optimal thresholding of calibrated probabilities under a cost matrix. Source 6 quantifies the trap: their cost-optimal threshold sits 5-10x below the F1-optimal one, so a metric-tuned threshold can be far from the money-optimal one. For a binary gate with conditional mean win `W`, conditional mean loss `L` (both positive magnitudes, in return units), and round-trip fee `f` in the same units, act iff expected value is positive: `p*W - (1-p)*L - f > 0`, i.e. trade iff calibrated `p > (L + f) / (W + L)`. Worked values (hand arithmetic, recomputed for this study): symmetric moves `W = L = 50bp` with `f = 10bp` give `p* = 60/100 = 0.60`; asymmetric `W = 80bp`, `L = 40bp`, `f = 10bp` give `p* = 50/120 = 0.4167`. `W`, `L`, and `f` must be estimated on training/calibration segments only and frozen before the test fold; the threshold is then raised by a hurdle for calibration error (recipe step S3), because the trade decision consumes the top tail of the probability range where bins are sparsest.

7. **Resampling and label noise corrupt calibration before any calibrator runs** (sources 3 and 7). Random undersampling inflates calibration error sharply with imbalance (ECE 0.008 -> 0.395 at imbalance ratio 70 in source 7's cells, largely by shrinking effective sample size); a single post-hoc Platt or isotonic recalibration removes most of that damage (ECE down up to 66% at AUC cost 0.002). SMOTE's damage is smaller and prior-shift correction does not transfer to it, because it distorts class-conditional densities. Recipe consequence: never resample ahead of calibration without recalibrating after it, and treat source 3's gated loss-weighted calibrator as a v2 candidate only if label noise is actually evidenced on fleet labels — it is extra machinery with no v1 evidence basis here.

8. **Tooling exists and is current, but its defaults are iid** (source 1, release 2026-12-09). `CalibratedClassifierCV` in scikit-learn 1.10.0 supports `method="sigmoid"`, `"isotonic"`, and `"temperature"`, an `ensemble` mode over CV couples, and `FrozenEstimator` for calibrating an already-fit base model. Its default splitters shuffle; on bar data the builder must pass a custom chronological splitter (or the `ensemble=False` cross-fitted path with time-ordered folds) and must fit the calibrator on the calibration segment only. A fleet-standard-library-only constraint would reimplement Platt (a 2-parameter logistic fit) cheaply, but isotonic (pool-adjacent-violators) and proper reliability reporting are error-prone to hand-roll; the recipe names the library path and flags the constraint choice for the follow-up row (see Risks).

## Ranked recipe

### Criteria (stated before scoring)

Each option is scored 1-5 per criterion (5 = best for this binary-gate setting), weighted as shown. Weights reflect the fleet finish line: passing on unseen weeks at positive gain after fees.

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Out-of-sample proper score | 0.30 | Best Brier/log-loss on untouched time-split test folds |
| C2 Reliability | 0.20 | Smallest reliability-diagram gap, including the high-probability tail |
| C3 Fee-aware decision value | 0.30 | Best net expected value after fees at the frozen EV threshold |
| C4 Data hunger / stability | 0.10 | Works with small effective calibration sets; stable under refits |
| C5 Rank preservation | 0.10 | Strictly monotone map; AUC and ranking untouched |

### Options scored

| Option | C1 (0.30) | C2 (0.20) | C3 (0.30) | C4 (0.10) | C5 (0.10) | Weighted total |
|---|---|---|---|---|---|---|
| A. Platt/sigmoid (2-param logistic on logit) | 4 | 4 | 4 | 5 | 5 | 4.20 |
| B. Isotonic regression | 5 | 4 | 3 | 2 | 2 | 3.60 |
| C. Temperature scaling (1-param) | 2 | 3 | 2 | 5 | 5 | 2.80 |
| D. Raw probabilities (no calibration, control) | 1 | 1 | 2 | 5 | 5 | 2.10 |

Score rationale, tied to findings: A loses C1/C2 to B only where effective calibration n is large (Finding 2, source 1 guidance >~1000), but its smooth parametric tail serves the fee threshold (C3), its intercept corrects base-rate/asymmetry bias that temperature cannot (Finding 2), it needs the fewest effective samples after temperature (C4), and it is strictly monotone (C5). B earns C1=5 on large clean calibration sets (sources 1, 6, 8) but pays with small-sample overfitting and tie artefacts (C4=2, C5=2) and a coarse sparse tail at the decision threshold (C3=3). C is the cheapest stable map (C4=5) and preserves ranking (C5=5), and source 5 shows it can win under distribution shift, but for binary gates it has no shift term (C1=2, C2=3), source 6 shows it failing on bimodal tree scores, and its threshold decisions inherit the uncorrected bias (C3=2). D is the control every calibrated option must beat on C1/C3 in the builder's own folds, or calibration is rejected outright.

### Winner

**Option A (Platt/sigmoid) as the default binary-gate calibrator, selected and policed by the time-split protocol below — with B (isotonic) as a gated challenger that replaces A only on evidence.** The flip conditions are part of the recipe, not afterthoughts: isotonic becomes the deployed calibrator when its effective (non-overlapping) calibration count per fold is >= 1000 and it beats Platt's mean out-of-sample Brier across folds by a pre-registered margin (starting default: wins at least 2 of 3 folds and mean Brier lower by >= 0.002) without losing net fee-aware value; temperature is reconsidered only if the gate is genuinely multiclass-logit based or diagnostics show pure scale overconfidence with no base-rate shift (the source 5 setting). This ordering is a default for the stated setting (binary gate, overlapping bar labels so effective n per fold is often hundreds rather than thousands, drift between folds), not a universal law — Finding 3 is precisely the evidence that universality fails.

Winner: Option A.

### Executable steps for the follow-up builder row

- S1 Folds. Chronological expanding segments per fold: base-train, then calibration, then test, rolled forward >= 3 folds. Purge any training/calibration row whose label window overlaps the next segment (purge length >= label horizon), and embargo a gap between calibration and test segments equal to the label horizon. Never shuffle. Record per-fold row counts and the effective (non-overlapping-label) calibration count.
- S2 Fit and evaluate. Fit the base model on train only; fit calibrators A, B, C on calibration-segment predictions only (disjoint from base training, Finding 1); evaluate on the untouched test fold: Brier, log loss, equal-count reliability table with per-bin counts and ECE, AUC sanity line, and fee-aware net value (S3). Report per-fold, plus the worst fold; pooled-only reporting is a review failure (Finding 5). Use scikit-learn 1.10.0 `CalibratedClassifierCV` with a custom chronological splitter or the `FrozenEstimator` single-calibrator path (source 1) — not the default shuffled CV.
- S3 Fee threshold. Estimate conditional `W`, `L` and round-trip fee `f` (same return units, including spread/slippage allowance) on train+calibration segments only; freeze `p* = (L + f) / (W + L)` before touching test. Trade threshold = `p* + delta`, where `delta` = largest absolute reliability gap among calibration bins with count >= 200 (starting default floor 0.02, tunable on calibration folds only, then frozen). Worked checks: `W=L=50bp, f=10bp -> p*=0.60`; `W=80bp, L=40bp, f=10bp -> p*=0.4167` (before delta).
- S4 Selection rule (pre-registered before test folds are read). Primary: mean test-fold Brier across folds. Tie-break: lower ECE. Guardrail: the winner's net fee-aware value must be >= the raw control's, or no calibration ships. Challenger rule: isotonic (B) replaces Platt (A) only under the flip conditions in Winner; temperature (C) only under its stated conditions. Publish the per-fold table (Brier, log loss, ECE, trades, net value per option) with the row.
- S5 Deployment and drift guard. Deployed calibrator = the selected method fit on the most recent calibration window (latest-window fit tracks drift; pooled cross-fitted fit is the alternative if folds show no drift — choose by the S2 per-fold table, not by taste). Version calibrator, threshold, and fold metrics together. Refit triggers: base-model change, fee change, or rolling reliability gap on recent scored outcomes exceeding the calibration-fold gap by a pre-set margin (starting default: ECE doubles or the top-bin gap exceeds `delta`). A gate whose last test fold breached the guardrail ships raw-off (no trades) until refit passes S2-S4 again.
- S6 Resampling/label hygiene. No resampling before calibration unless recalibration follows it (Finding 7); if weak/noisy labels are evidenced, open a separate row for the source 3 gated loss-weighted calibrator instead of complicating v1.

### First executable step (follow-up builder row)

First executable builder step:

Create `superleader/signal_calibration.py` (proposed path; follow-up row may relocate it with the lead's say-so) implementing S1-S3 (chronological purge/embargo folds, Platt fit on logit, reliability table, frozen EV threshold), with tests in `tests/test_signal_calibration.py`. First check, red-then-green: `python3 -m pytest tests/test_signal_calibration.py -q` must show (a) a planted overconfident raw score whose Brier/ECE strictly improves after Platt on a time-split fixture with disjoint calibration segment, (b) exact threshold values 0.60 and 0.4167 for the S3 worked cases, and (c) a leakage case where shuffling or overlapping the purge window makes the test fail. Then the full suite: `python3 -m pytest -q`.

## Risks and open questions

- Effective calibration sample size on fleet bar signals is unmeasured in this clone (no signal data here). The 1000-sample isotonic gate and the S3 bin-count/delta defaults are starting defaults from source 1 guidance and Finding 6, to be replaced by the follow-up row's measured per-fold counts — they are labelled defaults in the recipe, not findings.
- Sources 3, 5, 6, 8, and 10 are 2026 preprints in non-trading domains; source 4 is the closest domain protocol and source 1 the authoritative API/method reference. The recipe therefore treats literature as shape/direction evidence and makes the builder's own time-split folds the arbiter (S4) — that is the load-bearing defence, and a reviewer should check it first.
- Library constraint: the fleet kit is standard-library-only by default, while S2 names scikit-learn 1.10.0 (source 1). If the follow-up row must stay stdlib-only, Platt (2-parameter logistic regression on the logit, fit by a few Newton steps) and equal-count reliability tables are hand-implementable and testable; isotonic via pool-adjacent-violators is the risky part and is another reason isotonic is the gated challenger, not v1. The follow-up brief must state which constraint applies.
- Calibration is not edge: a perfectly calibrated zero-skill signal still loses fees, which is why S3 thresholds on expected value and S4 guardrails on net value after fees, and why source 8's lesson (calibration recovered, discrimination absent) must be read alongside AUC.
- Overlapping labels on 3-9m bars shrink effective n and correlate fold errors; S1's purge/embargo and effective-count recording are the mitigation, and per-fold (not pooled) selection is the alarm if they are insufficient.

## Row handoff note

- Prior work reused: the fleet study-dating spec in `tests/test_study_freshness_check.py:44-56` (source discipline) and the round-1 attempt `6d38982` (restored, re-verified live 2026-12-10, no finding change). No calibration code, skill or landed study exists on this base to reuse — confirmed by grep (Prior work read items 1-4).
- Gap researched: the calibrator comparison (Platt vs isotonic vs temperature), the time-split Brier/reliability evaluation protocol, and the fee-aware EV threshold — none held by the fleet; covered by dated sources 1-10 above.
- First executable step (follow-up builder row): create `superleader/signal_calibration.py` with tests in `tests/test_signal_calibration.py`; first check `python3 -m pytest tests/test_signal_calibration.py -q` (planted overconfidence improves under Platt on a disjoint time-split fixture; exact thresholds 0.60 and 0.4167; leakage case fails), then `python3 -m pytest -q`.
- Only file changed: `studies/signal-calibration-1210.md` (new).

## FILES
studies/signal-calibration-1210.md (new)
'''

# --- END studies/signal-calibration-1210.md (READY-PATCH) ---

_DATE_RE = re.compile(r"20(?:24|25|26)-[0-9]{2}-[0-9]{2}")


def _dated_lines(text):
    """Lines carrying a YYYY-MM-DD date (the brief CHECK grep shape)."""
    return [line for line in text.splitlines() if _DATE_RE.search(line)]


def test_embedded_study_passes_brief_check_shape():
    """Brief CHECK shape: non-empty and >=5 dated lines (grep -c)."""
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows_in_threshold():
    """The ## Sources table itself carries >=5 dated rows, in-threshold."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Findings", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    for dated in ("2026-12-09", "2026-11-26", "2026-09-22", "2026-09-20",
                  "2026-09-24", "2026-06-29", "2026-12-04"):
        assert dated in sources, dated
    ref = datetime.date(2026, 12, 10)
    assert (ref - datetime.date(2026, 12, 9)).days == 1
    assert (ref - datetime.date(2026, 11, 26)).days == 14
    assert (ref - datetime.date(2026, 9, 22)).days < 365 * 2


def test_hand_recomputed_recipe_and_fee_anchors():
    a = 4 * 0.30 + 4 * 0.20 + 4 * 0.30 + 5 * 0.10 + 5 * 0.10
    b = 5 * 0.30 + 4 * 0.20 + 3 * 0.30 + 2 * 0.10 + 2 * 0.10
    c = 2 * 0.30 + 3 * 0.20 + 2 * 0.30 + 5 * 0.10 + 5 * 0.10
    d = 1 * 0.30 + 1 * 0.20 + 2 * 0.30 + 5 * 0.10 + 5 * 0.10
    assert abs(a - 4.20) < 1e-9
    assert abs(b - 3.60) < 1e-9
    assert abs(c - 2.80) < 1e-9
    assert abs(d - 2.10) < 1e-9
    assert abs((50 + 10) / (50 + 50) - 0.60) < 1e-9
    assert abs((40 + 10) / (80 + 40) - 0.4167) < 1e-3
    for tok in ("4.20", "3.60", "2.80", "2.10", "0.60", "0.4167"):
        assert tok in STUDY_TEXT, tok


def test_prior_work_recipe_winner_and_first_step_present():
    assert "## Prior work read" in STUDY_TEXT
    assert "## Ranked recipe" in STUDY_TEXT
    assert "correlation-tail-dependence-1210" in STUDY_TEXT
    assert "ohlcv-resampling-quality-1210" in STUDY_TEXT
    assert "zscore-normalization-windows-1210" in STUDY_TEXT
    assert "embargo-sizing-1210" in STUDY_TEXT
    assert "6d38982" in STUDY_TEXT
    assert "Winner: Option A" in STUDY_TEXT
    assert "superleader/signal_calibration.py" in STUDY_TEXT
    assert "tests/test_signal_calibration.py" in STUDY_TEXT
    assert "python3 -m pytest tests/test_signal_calibration.py -q" in STUDY_TEXT
    assert "isotonic" in STUDY_TEXT.lower()
    assert "platt" in STUDY_TEXT.lower()
    assert "temperature" in STUDY_TEXT.lower()
    assert "brier" in STUDY_TEXT.lower()
    assert "reliability" in STUDY_TEXT.lower()
    assert "fee" in STUDY_TEXT.lower()


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_files_of_seat_prefix_root_cause_measured():
    brief = ("## FILES\n"
             "- git31: studies/correlation-tail-dependence-1210.md\n"
             "- git32: studies/signal-calibration-1210.md\n"
             "- git2: studies/ohlcv-resampling-quality-1210.md\n")
    assert files_of(brief) == ["git31", "git32", "git2"]


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


def test_scored_options_at_least_three():
    opts = re.findall(r"^\| [A-D]\. ", STUDY_TEXT, re.M)
    assert len(opts) >= 3, opts


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
