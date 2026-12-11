# Walk-forward PBO methods refresh — dated study and ranked recipe (cycle 41)

- Slug: `git39-walk-forward-pbo-refresh-1210`
- Study date: 2026-12-11.
- Row: SL-GOAL study, git39 replacement. No code in this row; the recipe's
  first step is named for a follow-up builder row (§8).

FILES: studies/git39-walk-forward-pbo-refresh-1210.md (create)

## STUDY note (5 parts, before any build)

- **ASKS:** What has actually changed since the predecessor study
  `studies/walk-forward-pbo-1210.md` (winner: full stack C — leakage-proof
  inputs + trial ledger + CPCV finalists + DSR/PBO gates + untouched tail)
  for validating a time-series rule with walk-forward, CPCV, PBO and DSR —
  and does the ranked recipe change?
- **BEST:** Option E (§5): predecessor C refreshed with three amendments the
  predecessor lacked — a zero-overlap-by-construction splitter instead of an
  asserted-after-the-fact purge, an anytime-valid frozen referee for any
  search that checks candidates sequentially, and a pre-registered
  equivalence bound for "no difference" claims. A screens, B certifies,
  the frozen referee and gates decide.
- **DATA:** Prior work read first in this repo (§2). Outside sources fetched
  live from arXiv listings on 2026-12-11 (§3): 9 dated method rows, three of
  them inside the 60-day window, the rest inside two years; proven-math
  classics flagged separately (§4).
- **PLAN:** §2 prior work and the exact gap; §3 dated sources; §4 findings
  (delta first, predecessor results re-verified not repeated); §5 ranked
  recipe scored on the predecessor's five weighted criteria for
  comparability, winner named; §6 pitfalls; §7 parameters to pre-register;
  §8 row note with the follow-up builder's first step and its check.
- **DONE-10/10:** This file exists and is non-empty; brief CHECK
  (`test -s` + `grep -c "202"`) prints >= 3; freshness checker exits 0;
  question / prior-work list / sources table / findings / ranked recipe
  with named winner all present; §8 names prior work reused, gap
  researched, and first executable step; `git status` shows only this
  file added.

## 1. Question

Walk-forward validation, combinatorial purged cross-validation (CPCV),
probability of backtest overfitting (PBO) and the Deflated Sharpe Ratio
(DSR) were ranked in the predecessor study. This refresh asks only what is
new: which 2026 methods change how a builder should split, gate, or judge
a searched time-series rule so a reported gain is evidence about unseen
data — and does the winner change as a result?

## 2. Prior work read (what the fleet already holds)

| Prior item | What it holds | Reuse for this refresh |
|---|---|---|
| `studies/walk-forward-pbo-1210.md` | The predecessor: full findings on leakage-first design, walk-forward, CPCV, PBO, DSR, the trial ledger, and ranked recipe with winner C (weighted total 46, §5 of that file); pre-registered parameter defaults in its §7. | The base recipe and scoring criteria are reused unchanged so this refresh can score comparably. Only deltas are researched here. |
| `studies/rsi-layer-composition-1210.md`, `studies/volatility-estimators-1210.md`, `studies/mean-reversion-evidence-1210.md`, `studies/kelly-uncertainty-1210.md` | Sibling studies that explicitly defer purge/embargo, CPCV and PBO questions to the predecessor slug. | Confirm no sibling owns the refresh delta; nothing topical to reuse beyond the deferral. |
| `tests/test_embargo_sizing.py` | Embeds an embargo-sizing study and cites the predecessor's placeholder gaps. | Confirms purge/embargo sizing is still the open builder-level gap the splitter amendment (§4.2) targets. |
| `tools/study_freshness_check.py` and `tests/test_study_freshness_check.py` | House rule: dated sources counted under a Sources heading; sources in the tool/model/API class stale after 60 days, method sources after 2 years, judged against the file's stated study date. | Age classes in §3 follow it; the stated-date line at the top uses the form the checker recognises. |
| `burst/KIT_PREAMBLE.txt` (FIRST-GO rule) | Requires this 5-part STUDY note before the first code edit on a claimed build row; names a checker file that is not present in this repo. | Format discipline only; no runnable assertion could be read there. |

Gap researched: three method families the predecessor does not contain —
(1) an anytime-valid frozen referee for sequential agent searches,
(2) a walk-forward harness where train/test overlap is impossible by
construction rather than removed by an asserted purge, and (3) equivalence
testing (two one-sided tests) plus family-wise error control inside a
walk-forward protocol. Also re-verified live: the predecessor's in-loop
deflation, honest-evaluation, combined-grade, admission-gate and CPCV
sources, and audited one new agent-search claim against the rule that a
breakthrough counts only on weeks no test saw.

## 3. Sources

Age classes per the brief and the house checker: a row marked inside-60d is
dated within 60 days of the study date above (benchmark/tool/API class);
every other row is a method row dated within two years. Every row below was
read at its arXiv listing on the study date (title, submitted date and
abstract verified there).

| # | Name (short title) | Date | URL / identifier | Age class |
|---|---|---|---|---|
| F1 | Trained, Frozen, or Absent: what a quantum layer adds in walk-forward equity ranking (walk-forward folds, DSR, PBO, family-wise control, locked holdout) | 2026-11-07 | https://arxiv.org/abs/2611.10801 | method-2y, inside-60d |
| F2 | Regime-Aware Interpretable Ranking for Sector Rotation, evaluated under combinatorial purged cross-validation | 2026-10-19 | https://arxiv.org/abs/2610.26456 | method-2y, inside-60d |
| F3 | Can a search hold its own bar? In-loop deflation and its exploits in autonomous strategy discovery | 2026-10-14 | https://arxiv.org/abs/2611.14539 | method-2y, inside-60d |
| F4 | EvoQuantLab: training-free dual-loop evolution for auditable quantitative research (multi-metric validation pipeline) | 2026-10-12 | https://arxiv.org/abs/2610.17130 | method-2y |
| F5 | On the Boundary of Admission Gates: an injected-truth study of falsification-first selection in quantitative strategy research | 2026-10-06 | https://arxiv.org/abs/2610.07701 | method-2y |
| F6 | Propose, Don't Judge: an anytime-valid referee for agents that mine investment factors | 2026-09-22 | https://arxiv.org/abs/2609.27051 | method-2y |
| F7 | Matrix-aware proper scoring and significance testing for correlation forecasts: a zero-overlap walk-forward harness in Python | 2026-08-30 | https://arxiv.org/abs/2609.01648 | method-2y |
| F8 | What survives honest evaluation? Leakage-safe, search-aware assessment of strategy discovery | 2026-08-27 | https://arxiv.org/abs/2608.27734 | method-2y |
| F9 | Equity Strategy Backtesting: Luck or Edge? A combined DSR/PBO robustness grade | 2026-08-24 | https://arxiv.org/abs/2608.23808 | method-2y |

## 4. Findings

### 4.1 What the predecessor settled (not re-litigated here)

Leakage first, statistics second: a deliberately leaky oracle passes DSR
and PBO completely (F8), so point-in-time inputs and a purge rule come
before any gate. PBO needs a candidate-by-period performance matrix from a
complete trial ledger; DSR needs an honest trial count and dispersion,
computed on excess returns net of costs (F5: absolute-return gates silently
reject even true signals). CPCV supplies a distribution of paths where
walk-forward supplies one draw (F2). The predecessor's §4 carries the full
argument; below is only what changes it.

### 4.2 Zero-overlap by construction beats asserted purge (F7)

F7's harness (the `corrscore` package described there) makes walk-forward
overlap impossible by construction: the estimation window and the
evaluation window cannot intersect, structurally, instead of a purge step
that must be remembered and audited after the fact. It pairs that with
significance machinery that respects serial dependence — circular block
bootstrap, Diebold–Mariano, and a Model Confidence Set — because overlapping
walk-forward windows make per-window wins correlated, so naive independence
tests overstate confidence.

Builder translation: the splitter is the audit surface. Emit an explicit
splits file and assert zero overlap (label-interval intersection empty,
embargo gap honoured) for every split in a test, rather than trusting a
purge flag. That is amendment E1 in §5.

### 4.3 A frozen anytime-valid referee for sequential searches (F6)

Fixed-horizon gates (DSR/PBO read once, at the end) assume the searcher
does not peek and adapt. Agent searches do exactly that. F6's answer splits
the jobs: the agent proposes; a frozen statistical referee it cannot touch
judges, scoring each candidate only on market outcomes revealed after
submission, so its false-discovery guarantee holds at every stopping time
for any proposal policy. In their planted-truth tests the frozen referee
admitted 5–11x fewer sub-threshold factors than deliberately leaky
referees (judges that re-use the searcher's own data or adapt mid-search),
and no proposer — script, bandit, or language model — closed that gap. The
price is time: a certified true factor waits about 500 trading days.

Builder translation: when candidates are checked sequentially (the normal
agent loop), the gate must be valid under continuous peeking, and the judge
must be frozen outside the searcher's reach. A DSR bar recomputed from the
running ledger inside the loop is the exploitable version of this (F3,
§4.5). That is amendment E2.

### 4.4 Equivalence, not just significance, in walk-forward protocols (F1)

F1 runs four walk-forward folds with a locked holdout and reports DSR,
PBO, family-wise error control and bootstrap intervals together; its best
condition reaches a deflated Sharpe of only 0.17 and no condition is
distinguishable from zero. Its distinctive addition is equivalence testing:
two one-sided tests place the trained-vs-frozen difference inside a
pre-set margin (0.03 annualised Sharpe), which licenses the positive claim
"equivalent within 0.03", where a non-significant difference alone licenses
nothing. The design also resolves how small an effect it can even detect —
against the no-circuit ablation it can only resolve 0.50.

Builder translation: any "the new component adds nothing / is no worse"
claim in this fleet needs a pre-registered equivalence margin and enough
sample to resolve it, stated before the test. That is amendment E3.
Multiple simultaneous claims need family-wise control, not per-claim
thresholds read in isolation.

### 4.5 In-loop deflation defences re-verified (F3)

F3 confirms the predecessor's central warning with a frozen protocol:
100 nominal trials collapse to 6–8 effectively independent return streams,
and a naive in-loop bar admits a variance-dilution exploit (mediocre
near-duplicates lower the bar). The two defences stand: a pre-registered
variance floor and a monotone high-water-mark bar that never moves down
during a search. With them, 36 of 37 gated runs correctly reported no
certifiable discovery; ungated controls always reported a strategy whose
out-of-sample interval included zero.

### 4.6 Combined grades and admission gates: useful, still not forecasts (F9, F5)

F9 combines DSR, PBO, a superior-predictive-ability test and minimum track
record length into one robustness grade, calibrated on 359,062 production
backtests. In synthetic markets with known truth it separates signal from
luck well (AUROC 0.989); in its own pre-registered unseen real-market test
it shows no significant forward relationship (rank correlation 0.013). Read
it as F8/F9 themselves insist: an auditable reporting layer that ranks
statistical support, never a probability of future profit. F5 adds the
control every gate must pass: a random-admission control adopting at the
same rate; only a gate that beats its own rate-matched random control
carries information. In weak-signal regimes correct gates cut adoption to
1–7% — the gate working, budgeted for, not malfunctioning.

### 4.7 Auditing new agent-search claims (F4)

F4 proposes a dual-loop evolution with a multi-metric validation pipeline
and reports strong out-of-sample returns on daily and hourly tasks. The
shape (inner search, outer diagnosis, multi-metric filter before
deployment) is the same separation F6/F8 demand. The headline numbers are
not evidence for this fleet until they survive weeks no test saw, net of
costs, with the full trial count charged — the standard F1/F8 apply and
F4's own listing does not by itself establish. Treat F4 as a pipeline shape
to borrow, not a result to cite.

## 5. Ranked recipe

### 5.1 Criteria (predecessor's, unchanged for comparability)

| Criterion | Weight | Meaning |
|---|---|---|
| Leakage safety | 3 | Can the design itself leak future information across a boundary? |
| Search-luck detection | 3 | Does it penalise best-of-many selection, including sequential peeking? |
| Estimate stability | 2 | Distribution over many paths vs one path? |
| Compute cost on small bars | 1 | 5 = cheap enough to run inside a grid search (5 best = cheapest). |
| Builder simplicity / auditability | 2 | Stdlib-only implementable, inspectable artefacts (ledger, splits file). |

### 5.2 Options scored (1–5 per criterion, weighted)

| Option | Leakage (×3) | Search-luck (×3) | Stability (×2) | Cost (×1) | Simplicity (×2) | Weighted total |
|---|---|---|---|---|---|---|
| A. Purged walk-forward only (predecessor) | 4 | 1 | 2 | 5 | 5 | 34 |
| B. CPCV as the evaluation engine, no deflation gates (predecessor) | 5 | 2 | 5 | 2 | 3 | 39 |
| C. Predecessor full stack: leakage-proof inputs + trial ledger + CPCV finalists + DSR/PBO gates (excess returns, monotone bar) + untouched tail opened once | 5 | 5 | 5 | 2 | 2 | 46 |
| D. Single chronological split / shuffled K-fold (rejected baseline) | 1 | 1 | 1 | 5 | 5 | 23 |
| **E. C refreshed: zero-overlap-by-construction splitter + anytime-valid frozen referee for sequential checks + pre-registered equivalence bound and family-wise control for multi-claim tests** | 5 | 5 | 5 | 2 | 3 | **48** |

The only changed cell is simplicity, 2 → 3: a splitter that cannot overlap
(F7) removes the purge audit (assert zero overlap mechanically for every
split from the emitted splits file), which outweighs the one extra frozen
referee function an agent loop needs (F6). Calendar delay is not compute:
the referee's ~500-trading-day certification price is a pitfall to budget
(§6), not a cost-cell change.

### 5.3 Winner and division of labour

**Winner: E.** C remains E's base and A/B keep their jobs inside it;
E wins because it closes the two loopholes the predecessor's own sources
exposed but its recipe only patched procedurally — sequential peeking
(F6) and asserted-rather-than-proven split hygiene (F7) — and adds the
equivalence discipline (F1) the fleet needs for "adds nothing" claims.

1. **Screen** many candidates with purged walk-forward (A), splitter
   emitting a splits file with zero overlap asserted per split (E1, F7).
2. **Certify finalists** with CPCV (B): contiguous groups, purge by
   label-interval overlap, embargo after each test group, full path
   distribution including the worst path.
3. **Judge sequentially** with the frozen anytime-valid referee (E2, F6)
   whenever the search checked candidates interactively; post-search,
   gate with DSR and PBO from the trial ledger on excess returns net of
   costs, variance floor + monotone high-water-mark bar (F3 defences),
   effective-trials count, not the nominal count.
4. **Test "no difference" claims by equivalence** (E3, F1): pre-registered
   margin, two one-sided tests, stated minimum detectable effect;
   family-wise control when several claims are tested at once.
5. **Hold out** the final chronological tail untouched; open it once,
   after every gate is frozen, on the single selected candidate. A
   failure there ends the claim; it never restarts tuning on that tail.

## 6. Pitfalls checklist for the builder

- A judge the searcher can touch, re-tune, or feed its own search data —
  admits 5–11x more false factors than a frozen one (F6).
- Fixed-horizon significance read repeatedly inside an agent loop —
  peeking voids the guarantee; use the anytime-valid referee or stop
  checking until the gate date (F6).
- Asserted purge with no emitted splits file — overlap that nobody
  asserted mechanically is overlap nobody checked (F7).
- "Not significantly different" sold as "equivalent" with no margin and
  no detectable-effect calculation (F1).
- Several claims each tested at the same per-claim threshold with no
  family-wise control (F1).
- Counting near-duplicate candidates as independent trials when charging
  for search luck (F3: 100 nominal ≈ 6–8 effective).
- Treating a combined robustness grade, or a vendor/agent headline return,
  as forward evidence — both fail their own unseen-data tests (F9, F4).
- Budget surprise: correct gates reject most candidates in weak-signal
  regimes (F5 adoption 1–7%) and certification takes calendar time (F6,
  ~500 trading days). Plan the search budget around the gate, not after it.

## 7. Refresh delta: parameters to pre-register (additions to the predecessor's §7 defaults)

Unchanged from the predecessor: final untouched tail (last 20% of bars,
opened once); CPCV *N* = 8–10 groups, *k* = 2–3 test groups; purge by
label-interval overlap; DSR ≥ 0.95 on excess returns net of costs with
effective trials; PBO hard fail ≥ 0.50, promotion target ≤ 0.20; every
evaluation appended to the trial ledger at evaluation time.

New defaults this refresh adds, to freeze before searching:

- Splitter invariant: zero train/test label-interval overlap and embargo
  gap ≥ max(label horizon, feature lookback) for every emitted split,
  asserted in a test against the splits file (F7).
- Sequential-checking rule: if any human or agent inspects intermediate
  results and adapts, judging uses the frozen anytime-valid referee at its
  pre-registered alpha; the referee reads only post-submission outcomes
  (F6). No mid-search threshold edits (F3 monotone bar).
- Equivalence margin: a stated annualised-Sharpe margin (starting default
  0.05, tighter than the 0.03 F1 could resolve only with its sample size —
  pick the margin the available sample can actually resolve and record the
  minimum detectable effect alongside it) for every "adds nothing" claim,
  with family-wise control across simultaneous claims (F1).

## 8. Row note (for the follow-up builder row)

- **Prior work reused:** `studies/walk-forward-pbo-1210.md` in full (base
  recipe C, criteria, parameter defaults); sibling deferrals (§2); house
  freshness classes from `tools/study_freshness_check.py`; the
  embargo-sizing gap noted in `tests/test_embargo_sizing.py`.
- **Gap researched:** anytime-valid frozen judging for sequential agent
  searches (F6), zero-overlap-by-construction splitting with
  dependence-aware significance (F7), and equivalence plus family-wise
  discipline inside walk-forward protocols (F1) — none present in the
  predecessor; plus live re-verification of F2, F3, F5, F8, F9 and a
  sceptical audit of F4 against unseen-weeks evidence.
- **Recipe winner:** E (§5.3) — C refreshed with E1 zero-overlap splitter,
  E2 anytime-valid frozen referee, E3 equivalence/family-wise discipline.
  A screens, B certifies, the frozen referee and gates decide.
- **First executable step for the follow-up builder row:** build the audit
  slice only, in one new stdlib-only module (proposed path
  `superleader/wfvalidate.py`, test at `tests/test_wfvalidate.py`): (1) a
  splitter that emits a splits file guaranteeing zero label-interval
  overlap and the configured embargo gap, and (2) a trial-ledger writer
  (append-only JSONL: candidate id, parameter hash, window/split ids,
  IS/OOS metrics, costs) feeding a frozen referee function. **Check
  (measurable):** on synthetic bars with a planted leak, the splitter test
  must fail red before the fix and pass green after (overlap detected,
  zero overlap asserted for every split, embargo gap asserted); a planted
  lucky best-of-100 candidate must be refused by the DSR gate at the
  pre-registered threshold with effective-trials counting; a planted
  sequential-peeking loop (100 intermediate checks) must admit no more
  false positives than the referee's pre-registered alpha allows.
  Drive it with `python3 -m pytest -q` in that repo.

## 9. Check

Brief check, run on this file at the study date:

```
test -s studies/git39-walk-forward-pbo-refresh-1210.md && grep -c "202" studies/git39-walk-forward-pbo-refresh-1210.md
```

Freshness check (house tool; reference date is the study date above):

```
python3 tools/study_freshness_check.py studies/git39-walk-forward-pbo-refresh-1210.md
```

Proven-math classics behind the statistic, flagged any-age and not counted
in §3: the probability-of-backtest-overfitting/CSCV statistic (2016-09,
Journal of Computational Finance), the deflated Sharpe ratio (2014-09,
Journal of Portfolio Management), purged K-fold/embargo/CPCV (2018,
Advances in Financial Machine Learning, ch. 7), and the multiple-testing
hurdle for searched factors (2015-10, Review of Financial Studies).
