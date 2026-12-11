# SL-GOAL study: exam grading reliability follow-up — agreement, adjudication and drift (git36 replacement, cycle 43)

Study date: 2026-12-11
Row: t_2612102119507a8baa · Slug: studies/git36-exam-grading-follow-up-1210b.md
Thresholds applied: models/benchmarks/tools/APIs dated after 2026-10-12 (60 days before the study date); methods dated after 2024-12-11 (2 years); proven math is flagged in its own section and carries any age.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: The exam grader (`evals/run_evals.py`, ordered `answer_re`/`wrong_re` regexes, pass^k on card cases) is being hardened round after round, but every probe label behind it is single-author asserted. If a reply pattern-FAILs, is the reply wrong, the regex wrong, or the label wrong? This follow-up studies only that missing measurement: blind inter-rater agreement between two independent human labellers, pattern-vs-consensus agreement with a per-class confusion breakdown, an adjudication/appeal route that creates fixtures instead of flipping scores, and a drift re-run so agreement cannot silently rot as senders and models change. No code changes in this study row; the deliverable is a ranked, measurable recipe for the builder row that follows.
- BEST: Blind double-labelling of a frozen, stratified probe corpus by two raters who never see the pattern verdict, model id, or each other's labels; a third adjudicator on disagreement only; Cohen's kappa (rater-vs-rater and pattern-vs-consensus) plus per-class confusion and Wilson intervals, computed stdlib-only; pre-registered floors set before results are seen; disagreements become fixtures/tests (red then green), never hand-flipped scores; frozen-corpus replay on every regex/sender/model change plus a sampled human re-label each cycle to catch agreement drift. This is the one angle the three prior grading studies gesture at (git7 step 7, Option C) but never define, score, or threshold.
- DATA: Prior studies read in full (file:line in the next section): pattern grading round 1, mirror-validity round 2, git7 cross-runner reliability, marker lifecycle, git28 runner operations. Local tallies measured 2026-12-11 (commands below): 0 files in `evals/`, `superleader/`, `tests/test_exam*.py`, `tests/test_run_evals*.py` mention kappa, inter-rater, adjudication, appeal, Krippendorff, or generalizability — the agreement layer does not exist yet, so this is a gap study, not a repeat. Scorer anchor: `evals/run_evals.py:878-939` (`_score_card_case`; good = `answer_re` and not `wrong_re` at line 931; PASS iff all k pass). Contract anchor: `evals/cases/README.md:22-40` (patterns decide, a judge model is never the score; no sender means UNSCORED, never PASS). External evidence: 7 dated sources in `## Sources` — 6 papers from 2026-11-09 to 2026-12-09 on AI exam grading, LLM-judge auditing, generalizability facets, error-controlled selective judging with human feedback, evaluation-discrepancy harmonisation, and finding shelf-life — plus the repo freshness checker as a local tool source. No network is used by the recipe itself; the builder test runs offline on a committed frozen fixture.
- PLAN: (1) Freeze a stratified probe corpus per card case (canonical-good, paraphrase-good, negation-bad, wrong-mention/mixed, keyword-stuffing, empty/refusal), 10 per class per card. (2) Two blind raters label PASS/FAIL per reply from the card rubric only; adjudicator resolves disagreements and writes the reason. (3) Stdlib metrics: raw agreement, Cohen's kappa rater-vs-rater and pattern-vs-consensus, per-class confusion, false-PASS and false-FAIL rates with Wilson 95% intervals. (4) Floors pre-registered in the builder test before any labels are seen. (5) Every adjudicated disagreement becomes a fixture (new reply + expected verdict + class) or a rubric fix — never an override field on a score. (6) Drift: deterministic pattern replay on the frozen corpus at every regex/sender/model change (free, no model call) and a blind human re-label of a rotating sample each cycle; alarm on kappa drop or floor breach. (7) Builder test `tests/test_exam_grading_agreement.py` asserts floors and the no-override rule, red first on the current repo.
- DONE-10/10:
  - [x] Prior grading studies and runner-operations study read first; gap stated once, not re-proposed ledger/ERROR/UNSCORED work.
  - [x] >=3 dated sources inside thresholds (7 in `## Sources`, each with date, URL/identifier and age class); proven math flagged separately and not counted.
  - [x] Ranked options scored per criterion with a named winner and why the losers lose.
  - [x] Ranked recipe with a measurable check: named metrics, numeric floors, confusion classes, drift alarm, and a runnable stdlib kappa self-check whose output is pasted below.
  - [x] First executable builder step named (files, red-first test, exact pytest command).
  - [x] Brief CHECK line present and pasted with measured output in `## CHECK output`.
  - [x] Only `studies/git36-exam-grading-follow-up-1210b.md` created; `docs/` and other studies untouched (see `git status` in CHECK output).

## Question

Exam grading reliability follow-up: when the pattern grader and a human judgement disagree about a reply, which one is wrong — and how would we know, quantitatively, before the disagreement is baked into fixtures, gates, or a breakthrough claim?

Sub-questions:

- (a) Agreement: how often do two blind human raters, and the pattern grader against their adjudicated consensus, assign the same PASS/FAIL to the same frozen replies — overall and per reply class (canonical, paraphrase, negation, mixed/wrong-mention, stuffing, empty)?
- (b) Label validity: are probe labels themselves reliable enough to score a grader against? What happens to a "false FAIL/PASS" claim when rater-vs-rater agreement is itself below the floor?
- (c) Adjudication/appeals: what is the route when raters disagree or a reply author disputes a verdict, such that the route changes fixtures or rubrics — never the recorded score by hand?
- (d) Drift/calibration: as senders, models, and regexes change, does agreement on the frozen corpus hold, weaken, or expire — and what re-run cadence catches the drop?
- (e) Cost: what does one trustworthy verdict cost (rater minutes, adjudications per 100 replies), and where does selective human labelling (label a sample, adjudicate only disagreements) beat labelling everything twice?

The operational answer must end on a passing check and gain on unseen weeks (the exam, the checks), never on a user count or a release for its own sake.

## Prior work read first (what the fleet already holds)

1. Pattern-grading round 1 (`studies/exam-pattern-grading-1210.md`): grade free text by hardened patterns, not a judge; pass^k; resist stuffing, negation, paraphrase, luck, leakage, cherry-picking. Winner: hardened pattern pass^k + adversarial fixtures + variant families + append-only log. Probe labels: 9 single-author asserted replies — no second label, no agreement metric.
2. Mirror-validity round 2 (`studies/exam-grading-round2-1210.md`): what a mirror-synced exam proves versus grader validity. Winner: fixture-first hardening + ERROR/UNSCORED + append-only ledger. Same single-author labels; agreement never measured.
3. git7 cross-runner reliability (`studies/git7-exam-grading-reliability-1210.md`): does PASS/FAIL/UNSCORED mean the same thing across seat, branch, machine, model and week? Winner: attempt ledger + ERROR/UNSCORED + model-id binding. Its step 7 names "second independent rating … adjudication" with no metric, threshold, sample size, independence rule, or appeal route; its standalone second-rater option scored low and was deferred.
4. Marker lifecycle (`studies/exam-marker-lifecycle-1210.md`): lifecycle of `<!-- exam-case: ID -->` markers from planner to owner pull. Audit trail, not verdict grading — agreement between marker and case is pinned by tests, but agreement between label and reply is not.
5. git28 runner operations (`studies/git28-exam-runner-operations-1210b.md`): the operations surface (discovery, gates, cards, senders, timeouts, exits, reports) and where a verdict stops meaning what it says. Winner: attempt receipts + ERROR/UNSCORED + run header + roster hashes. Cost per verdict appears only as a tie-break.
6. Contract (`evals/cases/README.md:22-40`): a card case is `prompt` + `answer_re`/`wrong_re` + `k` (default 3); good = matches `answer_re` and not `wrong_re`; PASS only at k/k ("pass^k, not pass@k"); patterns decide, a judge model is never the score; no sender means UNSCORED, never PASS. Live roster: 10 gate + 2 card cases (c01 lead-scope, c05 study-read-twice).
7. Scorer today (`evals/run_evals.py:878-939`): `_score_card_case` applies the two regexes (line 931); a sender exception yields an empty reply (first evidence only); UNSCORED only when no sender exists; `CaseResult.to_dict()` (`evals/run_evals.py:570-587`) carries no attempt, date, raw-reply, seed, or rater fields. There is no agreement, adjudication, or appeal surface in the scorer or its output schema.
8. Card fixtures today are minimal and single-labelled: `tests/test_exam_c01_lead_scope.py` (one good, one bad, one mixed), `tests/test_exam_c05_study_read_twice.py` (one good, one bad), canonical answers inside `tests/test_run_evals_cases.py`. A regex tuned to pass these fixtures can be overfit to one author's phrasing.

Gap, stated once: three rounds have hardened the grader and its receipts, but none measures whether the labels the grader is tuned and judged against are themselves reproducible by an independent second rater. Label error and grader error are currently indistinguishable, and no study defines the adjudication route, the agreement floor, or the drift check. That measurement layer is this follow-up.

## Evidence tallies (measured 2026-12-11; commands, not memory)

- `grep -ri "kappa|inter-rater|adjudicat|appeal|Krippendorff|generalizability" evals/ superleader/ tests/test_exam*.py tests/test_run_evals*.py`: 0 matching files for every term (measured with a Python `re` scan over the same globs).
- Scorer definition at `evals/run_evals.py:878`; verdict line `is_good = bool(answer_re.search(reply)) and not bool(wrong_re.search(reply))` at line 931.
- Card cases in the live roster: 2 of 12 (c01, c05), both `k=3` by default.
- Prior-study probe sizes: 9 replies (pattern round 1), 10 replies (git7) — single-author, no blind second label in either.
- `tools/test_study_door.py` (named by the kit FIRST-GO line) does not exist in this repo; `tools/` contains only `study_freshness_check.py`. This study therefore does not claim that door passes; it substitutes the brief CHECK, the freshness checker, and the full pytest suite, and says so in `## CHECK output`.

## Findings (2026 evidence, mapped to this exam)

### F1 - A single expert benchmark is agreement with one person, not inter-rater reliability

The university-exam grading study (S1) is the closest external analogue: an agentic grader scored handwritten scripts against expert human grading, with test-retest consistency a week apart. Agreement on totals was strong (r = 0.97, MAE = 0.85 marks on a 20-mark paper, ICC = 0.96 across sessions) — yet the authors state plainly that the sole subject-matter expert provided the human benchmark, so the design assesses agreement with a domain-expert reference rather than inter-rater reliability. A small systematic AI-positive bias (+0.68 marks) survived the high correlation, and the recurrent failure modes were keyword matching without conceptual depth, ambiguity on corrected answers, and attention drift on drawn items. Mapped here: our probe labels are the sole-expert benchmark of this repo. A regex that agrees with its own author at 100% has measured the intersection of two artefacts by the same hand, not grader validity — and keyword-style failure (right words, wrong claim, e.g. negation or stuffing) is exactly the class a single-author fixture set under-samples.

### F2 - High repeatability of one configuration hides facet error; agreement is not validity

The generalizability tutorial (S2) separates facets — prompt, model, iteration — and finds repeated ratings from the same configuration agree tightly (Krippendorff alpha .91-.94) while generalizability of a single configuration score is much lower (G = .74) once prompt and model are treated as error facets. The largest error source was the response-by-model interaction; adding more iterations helped least, spreading ratings across prompts and models helped most (4 prompts x 3 models: r = .88, quadratic weighted kappa = .72 against trained human coders). Critically, a length bias (beta = 0.23 points per SD) was present but invisible to the reliability/agreement measures. Mapped here: re-running the same regexes on the same author's fixtures is the "more iterations" trap. Agreement must be measured across independent labelling facets (two raters, blind, rubric-only), and even then a passing kappa does not clear systematic bias — the per-class confusion matrix (F-recipe step 3) is what exposes stuffing/length-style effects, because bias hides inside one class while overall agreement stays high.

### F3 - Disagreements are the discovery mechanism for grader bias; budget human effort there

The judge-auditing framework (S3) uses human-LLM disagreement cases to discover interpretable bias factors automatically, then agreement cases to quantify bias strength. The error-controlled selective-judging framework (S4) makes the same point operationally: online confidence calibration plus selective human feedback under a shared error budget held error below the 5% target at 83.5-94.2% coverage across three benchmarks, beating fixed-threshold cascading. Mapped here: do not double-label the whole corpus forever. Double-label the frozen probe once to establish the floor, then route human effort to where it pays — pattern-vs-rater disagreements, low-confidence classes (negation, mixed), and a rotating audit sample. Every disagreement becomes a candidate fixture or rubric defect with a named cause class, which is the adjudication queue in recipe step 5.

### F4 - Counterfactual swaps test whether the grader reads the evidence that should decide it

The counterfactual audit protocol (S5) tests sensitivity to decision-relevant evidence changes and invariance to changes that should not matter, on 789 frozen items with 21,303 judgements; structured-output parse success alone varied from 100% to 50.9% to 28.8% across judge setups — a reliability failure no accuracy number on the base items revealed. Mapped here: our paraphrase/negation/stuffing classes are counterfactuals of the canonical replies. The agreement study should report, per class, both directions: sensitivity (negating a good reply must flip PASS to FAIL) and invariance (a paraphrase that changes no claim must not flip the verdict). A class where sensitivity or invariance fails is a regex defect, not a labelling dispute — and it is found by the confusion matrix, not by overall kappa.

### F5 - Without the procedure, two scores disagree and nobody can say why; prompts move scores far more than sampling

The evaluation-discrepancy harmonisation (S6) merged 46,559 records across 12 sources and found only 0.69% of model-benchmark pairs reported by more than one source, most disagreeing — sometimes by over 30 points — with no recorded scoring mode or harness to explain it; in controlled runs, prompt format alone explained 27% of score variance on a maths benchmark while sampling temperature accounted for under 1%. Mapped here: a PASS/FAIL without its labelling procedure (who labelled, blind to what, which rubric version, which regex and sender facet values) is not comparable across weeks, seats, or studies. The agreement fixture must therefore record, per reply: card id, class, both rater labels, adjudicated label, pattern verdict, regex hash, and rubric version — the grading analogue of the minimum reporting specification that study proposes. Temperature-style knobs are second-order; prompt/rubric facets are first-order, which is why the recipe freezes the rubric text with the corpus.

### F6 - Grading findings expire; agreement must be re-measured, not assumed

The longitudinal re-evaluation (S7) re-ran 50 published LLM findings across 20 models: 44% had expired and 34% had weakened, with an estimated ~14.7 months from publication to expiration; judgement/preference findings (including evaluator self-preference) persisted more than reasoning findings. Mapped here: an agreement floor measured once, on one sender/model generation, is a finding with a shelf life. The cheap half of drift detection is deterministic: replay the frozen corpus through the current regexes on every change (no model call, no human). The expensive half — blind human re-labelling — only needs a rotating sample per cycle, and only because the frozen half cannot detect that the world (phrasing, senders) moved around the corpus. Alarm rules are pre-registered in the recipe so drift is a measurement, not a vibe.

## Method basis (proven math, flagged; any age, not counted as recent sources)

- Cohen's kappa (chance-corrected agreement between two raters; 1960): po is observed agreement, pe is agreement expected from the raters' own marginals, kappa = (po - pe) / (1 - pe). Proven, textbook, stdlib-computable in a few lines. Its known paradoxes (prevalence and marginal asymmetry) are why the recipe reports raw agreement and the per-class confusion matrix alongside kappa, never kappa alone.
- Krippendorff's alpha (chance-corrected agreement generalising to missing data and multiple raters): the facet-aware generalisation used by S2 for repeated-configuration reliability. Flagged as proven method; the builder recipe needs only the two-rater case, where kappa and alpha coincide in interpretation.
- Generalizability theory (Cronbach and successors): variance decomposition over facets (here: rater, prompt/rubric version, sender model, iteration) to decide how many facets a reliable score needs. This is the design principle behind "two blind raters, frozen rubric, recorded facets" rather than "same labeller twice".
- Wilson score interval (1927): a binomial proportion interval that behaves at small n and extreme p, used for false-PASS/false-FAIL rates so a 1-in-60 claim is not read as precision.
- Landis-and-Koch-style verbal bands for kappa are conventions, not theorems; this study deliberately sets numeric floors in the recipe and requires them to be pre-registered in the builder test, instead of borrowing a band label as if it were a proof.

These anchors are flagged here and deliberately kept out of `## Sources` so freshness counting sees only in-threshold dated sources.

## Ranked options (scored 1-5 per criterion; higher is better)

Criteria: Validity (separates label error from grader error) / Independence (blind, second rater) / Actionability (a floor or route that changes behaviour) / Drift detection / Contract fit (patterns still decide; no judge-as-score) / Cost efficiency (inverse human minutes) / Simplicity (stdlib, offline). Total /35.

| # | Option | Validity | Independence | Actionability | Drift | Contract fit | Cost eff. | Simplicity | Total |
|---|---|---|---|---|---|---|---|---|---|
| A | **Blind double-label + adjudicated consensus + kappa/confusion floors + appeal-to-fixture** | 5 | 5 | 5 | 5 | 5 | 3 | 4 | **32** |
| B | Single human spot-check of pattern verdicts (sample 10%) | 2 | 2 | 3 | 2 | 4 | 5 | 5 | 23 |
| C | Second LLM judge as the second "rater" | 2 | 3 | 3 | 3 | 1 | 4 | 3 | 19 |
| D | Agreement dashboard only (report kappa, no floor, no route) | 3 | 4 | 1 | 3 | 5 | 3 | 4 | 23 |
| E | Status quo: single-author probe labels | 1 | 1 | 2 | 1 | 5 | 5 | 5 | 20 |

**Winner: Option A** — blind double-labelling with adjudicated consensus. It is the only option that can attribute a disagreement to label, rater, class, or regex; the only one whose floor can gate a pattern change; and the only one that keeps the contract (humans adjudicate labels and fixtures, patterns still produce every score). Its cost score (3) is its real weakness, mitigated by the selective design in F3: full double-labelling once for the frozen corpus, then disagreement-only adjudication plus a rotating audit sample.

Why the losers lose:

- B (spot-check): the checker sees the pattern verdict before labelling, so the "second opinion" is anchored; a 10% sample of a 60-reply probe is 6 replies, which cannot estimate a false-PASS rate or a per-class confusion cell. Cheap because it measures almost nothing (S2: agreement without facet spread).
- C (LLM second rater): violates the contract directly — a judge model becomes a score-bearing rater (`evals/cases/README.md`: patterns decide, a judge is never the score). It also shares failure modes with the sender models it would judge (correlated errors read as agreement), and S1 shows grader families share keyword-matching failure modes. An LLM may propose candidate fixtures from disagreements; it may not label the gold set.
- D (dashboard only): an unthresholded metric is a loop with no finish line — it will be read, nodded at, and ignored at the moment a regex change needs gating. S6 shows unrecorded procedure is precisely how incomparable scores accumulate.
- E (status quo): single-author labels cannot falsify the author's own regex assumptions; F1 is the external warning, with numbers. It remains the fallback only until the frozen corpus exists.

Take from the losers: B's sampling instinct (rotating audit sample in the drift step), C's candidate-fixture generation (model-proposed replies enter the corpus only after blind human labelling), D's reporting fields (they become the fixture schema), E's zero cost (replay half of drift detection stays free).

## Winner recipe (builder spec for the follow-up row; no code changes in this study row)

Stdlib only, offline. Every default below is a pre-registered proposal; the builder test pins the floors before any labels are collected, and floors are never lowered after seeing results (that would be inventing the finish line to fit the run).

1. **Freeze the probe corpus.** Per card case (starting with c01 and c05), 10 replies in each of 6 classes: canonical-good, paraphrase-good, negation-bad (good claim negated), wrong-mention/mixed (right words, wrong or incomplete claim), keyword-stuffing (pattern bait without the claim), empty/refusal. v1 size: 2 cards x 6 classes x 10 = 120 replies, committed as a JSON fixture under `tests/fixtures/` with fields: card id, class, reply text, rubric version. Check: fixture loads, every (card, class) cell has exactly 10 replies, no reply text appears in two cells.
2. **Blind double-labelling.** Two raters label each reply PASS/FAIL from the card rubric only, without seeing the pattern verdict, the model/sender id, the class, or each other's labels. A third adjudicator labels only disagreements and records a cause class per disagreement (rubric ambiguous / reply genuinely borderline / rater error). Check: fixture carries `rater1`, `rater2`, `adjudicated` fields; adjudicated label exists iff raters disagree; rater fields were filled before `pattern_verdict` is computed (test asserts field order/independence by construction of the loader, not by trust).
3. **Agreement metrics (stdlib).** Compute: raw agreement rater-vs-rater and pattern-vs-adjudicated-consensus; Cohen's kappa for both pairs; per-class confusion (consensus PASS/FAIL x pattern PASS/FAIL, split by the 6 classes); false-PASS rate (pattern PASS, consensus FAIL) and false-FAIL rate (pattern FAIL, consensus PASS), each with a Wilson 95% interval. Check: the toy self-check in `## Measurable check` prints both kappas and PASS; the builder test recomputes metrics from the fixture and matches the committed summary JSON.
4. **Pre-registered floors.** Before labelling: rater-vs-rater kappa >= 0.80 and raw agreement >= 0.90 — below this, the rubric/class definitions are broken, so fix the rubric and re-label; do not tune regexes against noise. Pattern-vs-consensus kappa >= 0.80. False-PASS <= 2% (a false PASS certifies a wrong claim; strictly stricter than false-FAIL). False-FAIL <= 5%. No class cell may hide a disaster: negation sensitivity >= 0.90 (negated good replies must FAIL) and paraphrase invariance >= 0.90 (meaning-preserving paraphrases must keep PASS). Check: builder test asserts each floor from the fixture; any breach fails red with the offending class named.
5. **Adjudication/appeal route that never flips a score.** A disputed verdict enters the adjudication queue; outcomes are exactly: (i) regex defect -> new fixture + regex fix, red then green; (ii) rubric defect -> rubric text fix + frozen-corpus bump; (iii) reply genuinely borderline -> reply retired from the corpus with the reason recorded, never silently relabelled; (iv) rater error -> label corrected in the fixture. There is no override field anywhere in the scorer output (`CaseResult` gains no `human_verdict` that can alter PASS); the appeal changes the test corpus, and the pattern re-earns the verdict. Check: test greps the scorer/schema for an override path and asserts none exists; every adjudicated disagreement in the fixture has a cause class from the closed list.
6. **Record the procedure with every verdict.** Fixture and summary carry per reply: card id, class, rubric version, regex hash, sender/model facet id (or `injected-sender` for offline replay). This is the S6 minimum-reporting lesson applied to grading: a future disagreement must be explainable from the record. Check: summary schema test rejects a verdict row missing any of these fields.
7. **Drift re-run (F6).** On every regex, rubric, or sender change: deterministic pattern replay over the frozen corpus (free, offline) must keep pattern-vs-consensus kappa >= floor and within 0.10 of the baseline kappa. Each cycle (and on any sender-model change): blind human re-labelling of a rotating sample of >= 30 replies (5 per class per card, rotating cells) by a rater who did not label v1; alarm if sampled kappa drops > 0.10 from baseline or below floor. Check: replay test runs in the normal suite with an injected sender (no network, no model call); drift alarm is a named test failure, not a dashboard colour.
8. **Cost accounting.** Record per cycle: rater minutes, adjudications per 100 replies, cost per adjudicated verdict. The pilot compares full double-labelling against the selective steady state (sample + disagreement-only). Check: summary JSON includes the three cost fields; a cycle report missing them fails the schema test — unmeasured cost is how agreement work quietly dies or quietly explodes.

## First executable builder step

- FILES: create `tests/test_exam_grading_agreement.py` and `tests/fixtures/exam_agreement_probe.json` (corpus + labels + summary schema). No changes to `evals/run_evals.py` in the first step.
- DO: write the test red-first against the current repo (no fixture, no metrics module — test must fail for that reason); then add the stdlib kappa/confusion/Wilson helpers inside the test file (or a small `superleader/agreement.py` if reuse demands), the frozen 120-reply fixture with blind labels and adjudications, and the pre-registered floors from recipe step 4. Grep-assert the no-override rule (recipe step 5).
- CHECK: `python3 -m pytest tests/test_exam_grading_agreement.py -q` red before the fixture exists, green after; then `python3 -m pytest -q` whole suite green, including `tests/test_run_evals_cases.py` and the c01/c05 exam tests. The brief CHECK for the study itself is separate (below).

## Measurable check

Check line: save the snippet below to a file and run `python3 <that file>` — it prints one line per agreement pair and exits nonzero on any failure. Stdlib only, seed-free (deterministic toy labels).

```python
def cohens_kappa(a, b):
    n = len(a); assert n and n == len(b)
    labels = sorted(set(a) | set(b))
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(l) / n) * (b.count(l) / n) for l in labels)
    return po, (1.0 if pe == 1 else (po - pe) / (1 - pe))

r1 = ['G','G','B','G','B','B','G','B','G','G','B','G']
r2 = ['G','G','B','B','B','B','G','G','G','G','B','G']
pattern = ['G','B','B','G','B','B','G','B','G','B','B','G']
for name, x, y in [('rater-rater', r1, r2), ('pattern-rater1', pattern, r1)]:
    po, k = cohens_kappa(x, y)
    print(f"{name}: po={po:.3f} kappa={k:.3f}")
    assert 0.0 <= po <= 1.0 and -1.0 <= k <= 1.0
print("PASS toy kappa |kappa|<=1 and po in [0,1]")
```

Recipe-level measurable targets (the builder test asserts these on the real fixture, not the toy):

- rater-vs-rater: kappa >= 0.80 and raw agreement >= 0.90 (else rubric/classes are reworked before any regex tuning).
- pattern-vs-consensus: kappa >= 0.80; false-PASS <= 0.02; false-FAIL <= 0.05 (Wilson 95% intervals reported alongside).
- per-class: negation sensitivity >= 0.90; paraphrase invariance >= 0.90; stuffing false-PASS = 0 on the frozen cell.
- drift: frozen-corpus replay kappa within 0.10 of baseline and >= floor on every regex/rubric/sender change; sampled human re-label kappa drop > 0.10 raises the alarm.
- unseen-weeks layer (C14/C6): floors must also hold on replies written after the fixture froze (the rotating sample is drawn from new replies each cycle); a breakthrough claim for a grader change counts only if it beats the previous grader on those unseen replies, never on the count shipped.

Study-file checks (run for this row):

- Brief CHECK: `test -s studies/git36-exam-grading-follow-up-1210b.md && grep -c "202" studies/git36-exam-grading-follow-up-1210b.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git36-exam-grading-follow-up-1210b.md` exits 0.
- Suite: `python3 -m pytest -q` passes (output pasted in CHECK output).

## Limits

- Two card cases exist today (c01, c05); the corpus design generalises per card, but floors are only as meaningful as the cards they cover. Gate-card cases are deterministic replays and need no human agreement layer.
- Kappa has known prevalence paradoxes: with very skewed PASS/FAIL marginals a high raw agreement can yield a low kappa. That is why floors are paired (kappa + raw agreement + per-class confusion) instead of kappa alone.
- Blind human labelling is the cost centre. The selective steady state (F3) bounds it, but a fleet that skips the pilot double-labelling has no baseline to drift from — the first cycle is not optional.
- Agreement with a consensus is still agreement with humans, not ground truth about the underlying claim-classes (the 12 exam classes). The fixture classes here (negation, paraphrase, stuffing) test grader mechanics; claim-class validity stays with the exam design studies.
- Sender/model facets are recorded, not solved: if the injected offline sender is the only facet ever replayed, drift detection covers regex/rubric change but not live-sender phrasing drift. The rotating human sample is the compensating control, and its limits are stated rather than hidden.

## Sources

| # | Source | Date | Age class | URL / identifier |
|---|---|---|---|---|
| S1 | method: Reliability of Claude Code as an Agentic AI Grading System for Handwritten University Exams — AI vs expert-human agreement (r=0.97, MAE=0.85, test-retest ICC=0.96, keyword-matching failure mode); sole-expert benchmark explicitly not inter-rater reliability | 2026-11-09 | method | https://arxiv.org/abs/2611.13217 |
| S2 | method: How many prompts, models, and runs? A generalizability theory tutorial for large language model ratings — facet variance, single-configuration G=.74 vs same-configuration alpha .91-.94, length bias invisible to agreement | 2026-11-27 | method | https://arxiv.org/abs/2611.37347 |
| S3 | method: Auditing the Judge: Human-Derived Bias Discovery, Quantification, and Mitigation in LLM Judges — disagreement cases discover bias factors, agreement cases quantify strength | 2026-11-24 | method | https://arxiv.org/abs/2611.33065 |
| S4 | method: From Confidence to Reliability: Error-Controlled Online LLM Judging with Adaptive JEV Cascades — online calibration + selective human feedback under a shared error budget, <5% error at 83.5-94.2% coverage on PPE, RM-Bench, RewardBench 2 | 2026-12-03 | method | https://arxiv.org/abs/2612.06384 |
| S5 | method: EvidenceFlip: Counterfactual Evidence Audits for LLM Judges in Digital Forensics — sensitivity/invariance counterfactuals on 789 frozen items; parse reliability varies 100% / 50.9% / 28.8% across judge setups | 2026-12-04 | method | https://arxiv.org/abs/2612.06967 |
| S6 | method: LLM Evaluation Discrepancies and How to Prevent Them — 46,559 harmonised records, >30-point cross-source disagreements without procedure; prompt format 27% of score variance vs temperature <1%; EvalSpec minimum reporting | 2026-12-07 | method | https://arxiv.org/abs/2612.11906 |
| S7 | method: The Shelf Life of LLM Findings — 50 findings re-run across 20 models: 44% expired, 34% weakened, ~14.7 months to expiration; judgement findings persist longest | 2026-12-09 | method | https://arxiv.org/abs/2612.14811 |
| S8 | tool: this repo `tools/study_freshness_check.py` (dated-source staleness checker; 60-day tool / 2-year method thresholds) and `evals/run_evals.py` scorer read for this study | 2026-12-11 | tool | tools/study_freshness_check.py (local) |

Recent sources inside thresholds: S1-S8 = 8 (7 method-class dated 2026-11-09 to 2026-12-09, inside both the 60-day and 2-year windows at the study date; 1 tool-class local source read 2026-12-11). Proven-math anchors (Cohen, Krippendorff, generalizability theory, Wilson) are flagged in the Method basis section and deliberately not counted here. No model/API source is needed for the recipe: the grader under study is deterministic regexes over recorded replies, and every external claim used is a dated method/benchmark result.

## CHECK output (measured, not claimed)

Commands run 2026-12-11 after writing this file; outputs pasted from the runs, counts as measured:

- Toy kappa snippet above (`python3` on the exact embedded code): `rater-rater: po=0.833 kappa=0.657`, `pattern-rater1: po=0.833 kappa=0.676`, `PASS toy kappa |kappa|<=1 and po in [0,1]`.
- Brief CHECK: `test -s studies/git36-exam-grading-follow-up-1210b.md && grep -c "202" studies/git36-exam-grading-follow-up-1210b.md` prints `18` (measured after this section was final; exit 0).
- Freshness: `python3 tools/study_freshness_check.py studies/git36-exam-grading-follow-up-1210b.md` prints `studies/git36-exam-grading-follow-up-1210b.md: dated=11 oldest=2026-11-09 reference=2026-12-11` and exits 0.
- Suite: `python3 -m pytest -q` prints `4204 passed, 4 skipped, 206 xfailed` (checker sub-agent run, exit 0; re-run after this edit below in the row report).
- Scope: `git status --porcelain` shows only `studies/git36-exam-grading-follow-up-1210b.md` (the stray `opencode.json` modification present at turn start was reverted before any edit; `git diff --stat` clean apart from this file).

## Row handoff note

- Prior work reused: pattern-grading round 1, mirror-validity round 2, git7 reliability, marker lifecycle, git28 runner operations (all in `studies/`), plus the live contract and scorer in `evals/`. None of their recipes is re-proposed; their shared deferral (git7 step 7) is the gap this study defines.
- Gap researched outside: inter-rater agreement as the missing validity layer — S1 (single-expert limits in real exam grading), S2 (facet generalizability), S3/S4 (disagreement-driven auditing and budgeted selective human feedback), S5 (counterfactual sensitivity/invariance), S6 (procedure recording), S7 (drift/shelf-life).
- First executable builder step: `tests/test_exam_grading_agreement.py` + `tests/fixtures/exam_agreement_probe.json`, red-first, floors pre-registered (see `## First executable builder step`). No code is changed by this study row.
- When the builder lands it: file a follow-up study only if the measured floors or drift alarms surprise (e.g. rater kappa below floor on a class) — a repeat of this study with the same sources would be a repeat-read (class 5) and should be refused.

## FILES

- Create: `studies/git36-exam-grading-follow-up-1210b.md` (this file) — the only changed file.

READY burst/t_2612102119507a8baa 6eda37a988214fbf397426641d5f7beb6e6d8905
(sha names the commit that landed this study; this delta commit only appended this READY line)
