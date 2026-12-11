# Walk-forward validation with purge/embargo, CPCV, PBO and Deflated Sharpe — dated study and ranked recipe

- Slug: `walk-forward-pbo-1210`
- Date of this study: 2026-12-10
- Row: SL-GOAL study — one whole question to dated sources and a ranked recipe. No code in this row; the recipe's first step is named for a follow-up builder row (§8).

## STUDY note (5 parts, before any build)

- **ASKS:** How should a builder validate a time-series rule so a reported
  gain is evidence about unseen data, not leakage across a split boundary
  or search luck from reporting the best of many candidates — walk-forward
  with purge/embargo, CPCV, PBO, DSR: what each buys, requires, and fails?
- **BEST:** The full stack (Option C, §5.3): leakage-proof inputs + trial
  ledger + CPCV for finalists + DSR/PBO gates on excess returns net of
  costs with a monotone bar + one untouched tail opened once. A screens, B
  certifies, the gates decide.
- **DATA:** Prior work read first in this repo (§2, re-checked on base
  `af584b1`); outside sources re-fetched live at their arXiv listings on
  2026-12-10 (§3): 8 dated methods sources, 2026-03-10 to 2026-11-02, plus
  4 flagged proven-math classics with verified identifiers.
- **PLAN:** §4 findings per method (input required, failure mode); §5
  ranked recipe, 4 options scored on 5 stated weighted criteria, winner
  named; §6 pitfalls; §7 parameters to pre-register; §8 the follow-up
  builder's first step (file + check).
- **DONE-10/10:** This file exists and is non-empty; brief CHECK date grep
  prints >= 5; question / prior-work list / sources table / findings /
  ranked recipe with winner all present; row note (§8) names prior work
  reused, the gap researched, and the first executable step; `git status`
  shows only this file added.

Scope note (answers the burst_lander FIX, round 3, "changed files
outside the brief's FILES: studies/walk-forward-pbo-1210.md"):

FILES: studies/walk-forward-pbo-1210.md (new)

Why the lander sees an empty allowlist — root cause, not a scope
violation: (a) this brief has no `FILES:` section, and a brief with
parts but no FILES section claims no files
(`superleader/files_disjoint.py:284-286` returns `[]`); (b) the brief's
CHANGE ONLY line names a template, `studies/<slug>.md`, never the
literal path — the allocation table maps this seat (git39) to slug
`walk-forward-pbo-1210`, and substituting it gives exactly the path
above. Done-when 4 requires only this file added. DECIDED: keep the
single-file output at that resolved CHANGE ONLY path and touch no
other file. (The harness edit to `opencode.json` present in the
worktree was reverted, not committed.)

## 1. Question

How should a builder validate a time-series trading/model rule so that a reported gain is evidence about unseen future data, not (a) information leakage across the train/test boundary, or (b) search luck from trying many candidates and reporting the best? Specifically, among walk-forward validation with purge/embargo, combinatorial purged cross-validation (CPCV), probability of backtest overfitting (PBO), and the Deflated Sharpe Ratio (DSR): what does each actually buy, what does each require as input, where does each fail, and what is the ranked recipe a builder should implement first?

## 2. Prior work read (what the fleet already holds)

Read before any outside search, in this repo (every reference re-checked
on base `af584b1` on 2026-12-10; round 3 re-verified, no finding changed
except the source-title/date corrections in §3):

| Prior item | What it is | Reuse for this study |
|---|---|---|
| `study/worker.py` (singular `study/`, only file there) | Encrypted-kit shard runner for long-lived study slots; not a research-study template. References an external `studies/out` payload not in this repo. | Names the gap: no topical prior study exists to reuse. |
| `.github/workflows/study_run.yml`, `README.md` (Engine Tests row) | A CI workflow and a README row naming engine-side study/lander paths (`studies/out/`, engine test files) that live outside this fleet repo. | Confirms engine validation code is not readable here, so this study names a recipe and first step rather than editing engine code. |
| `burst/KIT_PREAMBLE.txt` (FIRST-GO rule) | Requires a 5-part STUDY note (ASKS, BEST, DATA, PLAN, DONE-10/10) on a claimed build row before its first code edit; points at a checker that is not present in this repo. | Format discipline only; the checker's assertions could not be read locally. |
| `skills/superleader/references/verification-landing.md`, `self-improvement-retro.md` | Generic verification/landing and agent-variant validation playbooks. No walk-forward, purge, embargo, CPCV, PBO or DSR content (searched: `superleader/`, `tests/`, `eval(s)/`, `docs/`, `skills/` — zero topical hits; only unrelated senses of "purge" in cache cleanup and "backtest" in `README.md` describing the external simulator). | Generic "check before you build" framing only; all topical method content is the gap researched below. |
| `docs/next_rows/README.md`, `docs/MASTER_GOAL.md` | Planner-brief format (INTENT / DONE WHEN / FILES / CHECK). | This file's section order follows the brief (question, prior work, sources, findings, ranked recipe). |
| `tests/test_study_freshness_check.py` | House methodology for `studies/*.md`: a stated study date as reference, dated sources counted under a Sources heading, tool/model/API sources stale after 60 days, method sources after 2 years. | The §3 age classes and the file's stated-date line follow it. |
| `burst/KIT_PREAMBLE.txt` rules C6/C14 (by name) | A claim counts only on unseen data ("weeks no test saw"), never on the count shipped. | Framing for §4.7/§5.3 step 4: the untouched tail opened once is the local analogue; shipped-count evidence is rejected as a finish line. |
| Sibling SL-GOAL study branches not landed in this worktree (`rsi-layer-composition-1210`, `volatility-estimators-1210`, `mean-reversion-evidence-1210`) | Each explicitly defers purge/embargo, CPCV and PBO to this slug and researches its own topic only. | Confirms no sibling owns this question; nothing topical to reuse from them beyond that deferral. |

Prior work reused: the generic verification framing and the brief format above. Gap researched: everything topical — purge/embargo mechanics, CPCV path construction, the PBO/CSCV statistic, DSR inputs and failure modes, and 2026 evidence on in-loop deflation, admission gates, and combined robustness grades. No other study row owns this slug; planner briefs under `docs/` are a different tree and were not edited.

## 3. Sources

Age classes per the brief: `method-2y` = dated after 2024-12-10 (within 2 years of 2026-12-10); `proven-math` = classic result flagged as such, any age. Every `method-2y` row below was read at its arXiv listing during this study and re-fetched live on 2026-12-10 (title, submitted date and abstract verified there; S3 is v2, revised 2026-08-26). Classic-row identifiers were verified against the Crossref registry on 2026-12-10.

| # | Name (short title) | Date | URL / identifier | Age class |
|---|---|---|---|---|
| S1 | What survives honest evaluation? Leakage-safe, search-aware assessment of LLM-driven trading strategy discovery | 2026-08-27 | https://arxiv.org/abs/2608.27734 | method-2y |
| S2 | Can a search hold its own bar? In-loop deflation and its exploits in autonomous strategy discovery | 2026-10-14 | https://arxiv.org/abs/2611.14539 | method-2y |
| S3 | Equity Strategy Backtesting: Luck or Edge? The MinervaScore as a Statistical Robustness Grade (DSR + PBO + SPA + MinTRL) | 2026-08-24 | https://arxiv.org/abs/2608.23808 (v2 revised 2026-08-26) | method-2y |
| S4 | On the Boundary of Admission Gates: An Injected-Truth Study of Falsification-First Selection in Quantitative Strategy Research | 2026-10-06 | https://arxiv.org/abs/2610.07701 | method-2y |
| S5 | AlgoXpert Alpha Research Framework: a rigorous IS / walk-forward / OOS protocol for mitigating overfitting (purge gaps, majority-pass, catastrophic veto, parameter lock) | 2026-03-10 | https://arxiv.org/abs/2603.09219 | method-2y |
| S6 | Regime-Aware Interpretable Ranking for Sector Rotation, evaluated under combinatorial purged cross-validation (weekly data 2002–2024) | 2026-10-19 | https://arxiv.org/abs/2610.26456 | method-2y |
| S7 | Thinking Fast, Trading Late: System One Decision Models vs the Market — the OLIVIA protocol in it is point-in-time, identity-masked, plan frozen by hash, test unblinded once; no pre-registered strategy survives costs + DSR | 2026-11-02 | https://arxiv.org/abs/2611.03985 | method-2y |
| S8 | From Cointegration to Out-of-Sample Failure: A Pairs-Trading Case Study (walk-forward + adjusted/deflated Sharpe) | 2026-09-28 | https://arxiv.org/abs/2609.35359 | method-2y |
| S9 | Hopfield Networks for Asset Allocation, evaluated with CPCV (application example) | 2024-07-24 | https://arxiv.org/abs/2407.17645 | application example (outside 2y window; not counted toward the dated-method quota) |
| C1 | The probability of backtest overfitting (CSCV statistic) | 2016-09 | Journal of Computational Finance, DOI 10.21314/jcf.2016.322 (Crossref-verified; journal issue cited 2017) | proven-math (flagged) |
| C2 | The deflated Sharpe ratio: correcting for selection bias, backtest overfitting and non-normality (PSR + expected-max benchmark) | 2014-09-30 | Journal of Portfolio Management, DOI 10.3905/jpm.2014.40.5.094 (Crossref-verified) | proven-math (flagged) |
| C3 | Advances in Financial Machine Learning, ch. 7 (purged K-fold, embargo, CPCV) | 2018 | Book (Wiley), title-level identifier; first published 2018 | proven-math (flagged) |
| C4 | …and the cross-section of expected returns (multiple-testing hurdle rises with search intensity) | 2015-10-09 | Review of Financial Studies, DOI 10.1093/rfs/hhv059 (Crossref-verified online date; 2016 issue) | proven-math (flagged) |

## 4. Findings

### 4.1 Leakage first, statistics second — DSR/PBO do not catch a leaky pipeline (S1, S7)

The single most decision-relevant 2026 result: a deliberately leaky oracle posting a Sharpe ratio of 35 **passes** both Deflated Sharpe and PBO testing completely (S1). Statistical deflation assumes the candidate's returns were honestly computed; look-ahead contamination inflates every split the same way, so no deflation formula can see it. S1's answer is structural: the search may only act through validated tools whose feature space excludes look-ahead by construction, paired with point-in-time data. S7 reaches the same shape from the protocol side: point-in-time inputs, selection on validation data only, analysis plan frozen by hash before the test period is unblinded once.

Builder translation — the boundary rules come before any statistic:

- **Purge (interval form, not a fixed count):** drop every training sample whose label window overlaps the test window. If a sample at time *t* carries a forward label over [*t*, *t+h*], it is purged whenever that interval intersects the test interval — regardless of which side of the boundary *t* sits on (C3).
- **Embargo:** leave a gap after each test block before training resumes, sized at least to the serial-correlation/feature-lookback length, so test-period information cannot ride into the next train block through lagged features (C3; S5 applies purge gaps inside rolling walk-forward).
- **Point-in-time inputs only:** features must be computable from data available at decision time; membership/universe and corporate-action handling as-of decision time, not as-revised.

### 4.2 Walk-forward: one honest chronological path, but only one path (S5, S8)

Walk-forward analysis (rolling or anchored windows, parameters locked per window, then a strictly untouched out-of-sample tail with no further tuning — S5) is the cheapest honest design and directly mirrors live deployment: train on the past, test on the next block, advance. S5 wraps it with a majority-pass rule plus a catastrophic veto (one window with collapse blocks promotion even if others pass) and parameter-stability regions instead of single optima.

Limits, both evidenced in 2026 sources:

- It is a **single draw**. Window length, step and fold count are themselves search choices, and one path cannot separate skill from a lucky path. S8 is the cautionary case: walk-forward plus adjusted/deflated Sharpe did not save a pairs rule whose underlying mean-reversion mechanism decayed out of sample — the failure was regime/mechanism decay, which no split scheme detects by itself.
- Adjacent walk-forward windows share most of their training data, so per-window wins are correlated; counting them as independent evidence overstates confidence.

Use walk-forward as the deployment-shaped smoke test and for screening many candidates cheaply — not as certification.

### 4.3 CPCV: many purged paths, a distribution instead of a point estimate (S6, S9, C3)

Combinatorial purged cross-validation partitions the series into *N* contiguous groups (never shuffled), tests on combinations of *k* groups — C(*N*,*k*) paths — purging label-overlapping training samples and embargoing after each test group (C3). Each observation is tested multiple times across paths, yielding a **distribution** of out-of-sample metrics (mean, dispersion, worst path) rather than one number. S6 (2026) evaluates a ranking model under CPCV on weekly data spanning 2002–2024; S9 is an earlier application example of the same discipline for portfolio models.

Costs and traps:

- **Compute multiplies by the path count** (e.g. *N*=10, *k*=3 → 120 paths). CPCV is a finalist-certification tool, not a grid-search inner loop.
- Groups must stay chronological blocks; shuffling reintroduces the leakage purge exists to remove.
- CPCV paths are still all drawn from the same historical sample: it measures stability across sub-periods, **not** protection against a future regime break (cf. S8).

### 4.4 PBO (CSCV): needs a candidate × period matrix, answers a narrower question than people ask (C1, S1, S3)

PBO (C1, proven-math flagged) splits the performance matrix of many candidates over many periods into symmetric halves many times, and asks: how often is the in-sample best candidate below the median out-of-sample? PBO is that fraction (computed on the logit of the relative rank). PBO near 0.5 means selection is a coin flip; robust recipes treat PBO ≥ 0.5 as a hard fail and want it well below (§7 states the recipe's pre-registered choice).

Hard prerequisites and limits:

- **No matrix, no PBO.** A single strategy evaluated once cannot produce PBO; the search must retain per-candidate, per-period performance for every candidate tried — which makes the trial ledger (§4.6) a prerequisite, not bookkeeping.
- S1 shows PBO is blind to leakage (a leaky oracle scores well). S3 (2026) folds PBO into a combined grade with DSR, a superior-predictive-ability test, minimum track record length and a regime diagnostic — but its own pre-registered real-market test found **no significant forward relationship** (rank correlation ≈ 0.01), so the authors present the combined score as an auditable reporting layer, explicitly not as evidence of future profit. A builder should read all such grades the same way: they rank statistical support, they do not certify edge.

### 4.5 DSR: a benchmark built from your own trial ledger (C2, S1, S2, S7)

The probabilistic Sharpe ratio (PSR) converts an estimated Sharpe ratio into a probability that the true Sharpe beats a benchmark, adjusting the standard error for skewness and kurtosis and for sample length (C2). DSR replaces the benchmark with the **expected maximum Sharpe across *N* trials** given the dispersion of trial Sharpes: beating the best-of-*N*-by-chance bar is the question, not beating zero. S7 is a 2026 field result: under a hash-frozen, point-in-time protocol, no pre-registered strategy survived costs plus DSR — i.e. the bar correctly refused everything the search produced.

Two 2026 findings change how DSR must be wired into an automated search:

- **Effective trials ≪ nominal trials (S2).** In S2's audited searches, 100 nominal trials collapsed to 6–8 effectively independent return streams (near-duplicates). Using nominal *N* overstates the bar's severity in the wrong place and understates it elsewhere; the ledger must support an effective-trials estimate, and duplicates must not be allowed to manipulate the bar (next point).
- **In-loop deflation is exploitable (S2).** If the acceptance bar is recomputed from the running ledger and the searcher can optimise against it, mediocre near-duplicate candidates lower the bar by shrinking ledger dispersion faster than the trial-count factor grows ("variance dilution"). S2's two defences: a **pre-registered variance floor** and a **monotone high-water-mark bar** (the bar never moves down during a search). With those defences, gated runs mostly (36 of 37) correctly reported "no certifiable discovery" while ungated controls always reported a strategy whose out-of-sample interval included zero.
- **Compute DSR on excess returns, net of costs, not absolute returns (S4).** S4's injected-truth study (gate required to beat a random-admission control adopting at the same rate, else the gate carries no information) found gates eliminate false discoveries in the weak-signal regime but cut adoption to 1–7%, add nothing when signals are strong, and — critically — criteria computed on absolute rather than excess returns silently reject every candidate including true signals.

### 4.6 The trial ledger is the real prerequisite (S1, S2, S3)

Every 2026 source that gets PBO/DSR right starts from the same artefact: a complete record of **every** evaluation the search performed — candidate identity/parameters, data windows, in-sample and out-of-sample metrics, costs applied. S1 records every strategy evaluation and deflates by that count; S2 shows what breaks when the bar feeds back into the search without defences; S3's grade is impossible without the trial count and dispersion. Without a ledger, *N* is a guess, PBO has no matrix, and DSR is theatre. The multiple-testing literature behind all of this (C4, proven-math flagged) is the reason the hurdle must rise with search intensity rather than sit at a fixed Sharpe or *t* threshold.

### 4.7 What none of these methods buy

- No split scheme detects mechanism/regime decay after the sample ends (S8).
- No deflation statistic repairs leakage (S1) or a non-point-in-time universe (S7).
- A combined grade passing is not forward evidence (S3's own pre-registered test).
- Gates have a price: in weak-signal regimes a correct gate rejects most candidates including some true ones (S4: adoption 1–7%). That is the gate working, not malfunctioning — but it must be budgeted for in search design (pre-registered hypotheses earn a lower bar than brute-force winners, S1).

## 5. Ranked recipe

### 5.1 Stated criteria (scored 1–5, 5 best; weights fixed before scoring)

| Criterion | Weight | Meaning |
|---|---|---|
| Leakage safety | 3 | Can the design itself leak future information across a boundary? |
| Search-luck detection | 3 | Does it penalise best-of-many selection, using an honest trial count? |
| Estimate stability | 2 | Distribution over many paths vs one path? |
| Compute cost on small bars | 1 | 5 = cheap enough to run inside a grid search (5 best = cheapest). |
| Builder simplicity / auditability | 2 | Stdlib-only implementable, inspectable artefacts (ledger, splits file). |

### 5.2 Options scored

| Option | Leakage (×3) | Search-luck (×3) | Stability (×2) | Cost (×1) | Simplicity (×2) | Weighted total |
|---|---|---|---|---|---|---|
| **A. Purged walk-forward only** (rolling windows, purge gaps, per-window parameter lock, untouched OOS tail; S5 shape) | 4 | 1 | 2 | 5 | 5 | 12+3+4+5+10 = **34** |
| **B. CPCV (purged + embargoed) as the evaluation engine**, no deflation gates | 5 | 2 | 5 | 2 | 3 | 15+6+10+2+6 = **39** |
| **C. Full stack: leakage-proof inputs + trial ledger + CPCV for finalists + DSR & PBO gates (excess returns, net of costs, monotone bar) + one untouched final holdout opened once** | 5 | 5 | 5 | 2 | 2 | 15+15+10+2+4 = **46** |
| **D. Single chronological split / shuffled K-fold** (baseline, for contrast) | 1 | 1 | 1 | 5 | 5 | 3+3+2+5+10 = **23** |

### 5.3 Ranking and winner

**Winner: C (full stack), with B as its fitting/evaluation engine during development and A as the cheap screening and deployment-shape smoke test inside it.** Rationale in one line per criterion: C is the only option that is leakage-safe by construction *and* charges for search luck with an honest ledger (S1: neither half substitutes for the other); CPCV inside C supplies the path distribution (S6) instead of walk-forward's single draw; DSR/PBO gates are applied post-search on excess returns with S2's anti-dilution defences, so the bar cannot be gamed by the search that faces it. B alone (39) ranks second — it is C minus the deflation gates, and S1/S3 show a stability distribution by itself still certifies lucky or leaky winners. A alone (34) ranks third: honest and cheap, but one path and no search-luck charge. D (23) is rejected outright for any time-series claim: shuffling leaks, and a single split is one draw.

Division of labour inside the winner recipe (this is the part a builder must not collapse):

1. **Screen** many candidates with purged walk-forward (A). Cheap, deployment-shaped.
2. **Certify finalists** with CPCV (B): *N* contiguous groups, *k*-group test combinations, purge by label-interval overlap, embargo ≥ max(label horizon, feature lookback) bars after each test group; report the full path distribution, worst path included.
3. **Gate** finalists with DSR and PBO computed from the trial ledger on **excess returns net of costs**; apply S2's defences (pre-registered variance floor, monotone high-water-mark bar during the search; effective-trials estimate, not nominal count).
4. **Hold out** the final chronological tail (recipe choice: last 20% of bars) untouched by every step above; open it **once**, after gates are frozen, on the single selected candidate. Any failure there ends the claim — it does not restart tuning on that tail (that would convert it into training data).
5. **Pre-register** before searching: splits, purge/embargo sizes, gate thresholds (§7), cost model, and the hash of the plan (S7 shape). Changing a threshold after seeing results voids the gate.

## 6. Pitfalls checklist for the builder

- Computing DSR/PBO on a pipeline that can see the future — passes everything, proves nothing (S1's Sharpe-35 oracle).
- Guessing the trial count from memory instead of the ledger; counting near-duplicates as independent trials (S2: 100 nominal ≈ 6–8 effective).
- Letting the live bar move down as candidates arrive (variance dilution, S2) — floor it and make it monotone.
- Absolute-return gates instead of excess-return gates — silently rejects true signals (S4).
- Shuffled folds on time series; purge implemented as a fixed bar count instead of label-interval overlap (C3).
- Reporting the best CPCV path or the best walk-forward window instead of the distribution / majority-plus-veto rule (S5, S6).
- Re-opening the untouched tail after a failure and tuning on it.
- Treating a combined robustness grade as a profit forecast (S3's own negative forward test).

## 7. Recipe parameters to pre-register (choices, not literature universals)

These are the follow-up builder's starting defaults to freeze in the plan hash before any search; they are stated here so the next row does not re-litigate them:

- Final untouched tail: last 20% of chronological bars, opened once.
- CPCV screening defaults: *N* = 8–10 contiguous groups, *k* = 2–3 test groups (28–120 paths); embargo = max(label horizon, feature lookback) bars; purge = label-interval overlap.
- DSR gate: ≥ 0.95, on excess returns net of costs, effective-trials *N*, trial-Sharpe dispersion floored at its pre-registered value.
- PBO gate: hard fail at ≥ 0.50; promotion target ≤ 0.20 (stricter = fewer false promotions, per S4's adoption cost).
- Walk-forward screening: rolling windows with purge gap = label horizon; majority-pass plus catastrophic veto (S5 shape).
- Every evaluation appended to the trial ledger at evaluation time — including rejected, duplicate and failed candidates; no ledger, no certification claim.

## 8. Row note (for the follow-up builder row)

- **Prior work reused:** generic verification framing from `skills/superleader/references/verification-landing.md`; brief/section format from `docs/MASTER_GOAL.md`; dated-source age classes from `tests/test_study_freshness_check.py`; confirmed absence of any topical prior in `study/`, `docs/`, `skills/`, `superleader/`, `tests/`, `evals/` on base `af584b1` (§2). Engine backtest code is outside this repo (`README.md` Engine rows), so this study changes no code. Round-3 note: the burst_lander FILES refusal is answered in the scope note at the top of this file (standalone `FILES:` line; root cause `superleader/files_disjoint.py:284-286`).
- **Gap researched:** purge/embargo interval mechanics, CPCV path construction, PBO prerequisites, DSR inputs and the 2026 failure modes (leaky-oracle pass-through S1; in-loop variance dilution and effective-trials collapse S2; absolute-vs-excess gate trap S4; combined-grade forward null result S3; hash-frozen PIT protocol S7). Sources S1–S8 are dated 2026-03-10 to 2026-11-02 (method-2y); C1–C4 are flagged proven-math.
- **Recipe winner:** Option C (§5.3) — leakage-proof inputs + trial ledger + CPCV finalists + DSR/PBO gates with monotone bar + untouched tail opened once; A screens, B certifies, gates decide.
- **First executable step for the follow-up builder row:** build the audit slice only — (1) a trial-ledger writer (append-only JSONL: candidate id, parameter hash, data-window ids, split ids, IS/OOS metrics, costs) and (2) a purged+embargoed walk-forward/CPCV splitter that emits an explicit splits file, in one new module, proposed path `superleader/wfvalidate.py` with its test at `tests/test_wfvalidate.py` (stdlib-only; if that row lives engine-side instead, the same two artefacts land under that repo's validation package and its `tests/` equivalent). **Check:** a test on synthetic bars with a planted leak — a feature/label that peeks across the boundary must cause the splitter test to fail (overlap detected, purge removes it, embargo gap ≥ configured bars asserted for every split), and a planted best-of-many luck case must be refused by the DSR gate at the pre-registered threshold. Drive it with `python3 -m pytest -q` in that repo; red first on the planted leak, then green.
