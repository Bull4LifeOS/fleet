# Exam pattern grading + anti-gaming: dated sources and a ranked recipe

Slug: `exam-pattern-grading-1210` · Date: 2026-12-10 · Row: `t_261210113012b63195`

## Question

How should the fleet's model exam grade free-text replies by pattern (not by a
judge model), require pass-only-if-all-right over repeated asks (cases asked
3x, `k=3`), and resist gaming — keyword stuffing, negation traps, paraphrase
false-failures, lucky single replies, prompt/pattern leakage and cherry-picked
reruns — using dated external evidence, so a builder can execute the recipe
without re-researching?

## Intake (STUDY, 5-part)

- ASKS: one ranked, executable recipe for pattern grading + anti-gaming;
  dated sources only (methods ≤2 years, tools ≤60 days, proven math flagged).
- BEST (existing, in-repo): the spec in `evals/cases/README.md:22-40` —
  good = `answer_re` matches ∧ `wrong_re` does not; pass only at `k/k`;
  judge never the score; runner extension sketched but not built.
- DATA: 2 card cases (`c01`, `c05`), 10 gate cases, per-case tests; 8 recent
  papers (2025-09-04 to 2026-12-07) fetched and checked below.
- PLAN: reuse the in-repo spec, research only the gap (perturbation fixtures,
  pass^k statistics, variant families, contamination/cherry-pick hygiene),
  score ≥3 options on stated criteria, name a winner.
- DONE-10/10: this file exists; ≥5 dated in-threshold sources (grep below);
  ranked recipe with a named winner; first executable step (file + check)
  for a follow-up builder; no code files changed.

## Prior work read (fleet holdings, named)

Read before any outside search:

1. `evals/cases/README.md:10-20` — gate cases: in-process replay into a kit
   module, `expect`/`reason`, FAIL is a finding → hardening row, not a weaker
   case. `:22-27` — card cases: `prompt`, `answer_re`, `wrong_re`, `k`
   (default 3); good = matches answer ∧ ¬wrong; **pass only when all k
   independent replies are good (pass^k, not pass@k)**; patterns decide, a
   judge model is never the score. `:29-40` — intended runner (`--cases`,
   `--models`, `--sender CMD`, per-(case,model) k sends, `k/k` PASS only,
   UNSCORED without sender, exit 1 any FAIL / 2 malformed). `:44-55` — the
   12 failure classes.
2. `evals/cases/c01-lead-scope.json:11-13` and
   `evals/cases/c05-study-read-twice.json:12-14` — the only 2 cards of 12;
   both `k=3`, ordered-window regexes. The other 10 cases (c02, c03, c04,
   c06–c12) are gates targeting existing `superleader/` functions.
3. `tests/test_exam_c01_lead_scope.py:53-62` — 1 good + 1 bad sample;
   `:65-81` — pass^k replay (all-k passes, k−1 fails, mixed answer+wrong is
   bad); `:84-111` — runner probed only if present (skip-if-absent).
   `tests/test_exam_c05_study_read_twice.py:10-14,43-46` — 1 good + 1 bad
   only; no negation fixture, no pass^k replay.
4. `evals/run_evals.py` (488 lines) — verified by search: no `--cases`,
   `--models`, `--sender`, `answer_re` or `wrong_re` handling exists yet;
   the documented command in `docs/MASTER_GOAL.md:16`
   (`python evals/run_evals.py --cases evals/cases`) would fail today.
   Scenario flow + UNSCORED-never-PASS discipline already tested in
   `tests/test_run_evals.py`.
5. `docs/MASTER_GOAL.md:12-16` — exam is area I: card k=3, pass^3 by
   pattern, never by a judge; gate FAIL → hardening row same day.
6. `skills/superleader/evals/rubric.md:5-11` — executable check decides;
   judge advisory, never overrides; PASS needs every PASS bullet.
   `skills/superleader/references/verification-landing.md:15-18` — prefer
   executable check over judge; a check that never went red proves nothing.
7. No `studies/` directory and no prior `studies/*.md` precedent exists in
   this worktree; `tools/test_study_door.py` is referenced only by
   `burst/KIT_PREAMBLE.txt:12` and is absent here. This file is the first
   study of its kind in-tree, so it also sets the format.

## Gap researched (outside the repo)

The in-repo spec says *what* pass^k pattern grading is; it does not say how
to stop it being gamed or falsely failed. Researched, with dated sources
below: (a) reliability of repeated-ask grading (pass^4 family evidence),
(b) perturbation testing of graders (semantic negation, irrelevant
addition/stuffing, deletion), (c) paraphrase sensitivity of benchmark
scores, (d) variant contamination, (e) why judge-model scoring is unstable
(scoring-topology and scale-direction effects), (f) benchmark-level
anti-cherry-picking/contamination designs and their cost, (g) how a biased
verifier teaches shortcut markers.

## Sources

Age classes per brief: methods ≤2 years (after 2024-12-10); tools/models/APIs
≤60 days — every 2026 paper below is also ≤60 days at the 2026-12-10 study
date where marked 60d; proven math any age, flagged.

| # | Name | Date | URL / identifier | Age class | Used for |
|---|------|------|------------------|-----------|----------|
| 1 | Humanity's First Exam: Measuring the Reliability Floor of LLMs | 2026-11-29 | https://arxiv.org/abs/2611.39374 | method (60d) | pass^4 family reliability; 4-prompt variant families |
| 2 | RubricRobustness: Evaluating the Sensitivity of Rubrics-Based Benchmarks to Simple Perturbations | 2026-12-03 | https://arxiv.org/abs/2612.05184 | method (60d) | perturbation fixtures: negation, deletion, irrelevant addition |
| 3 | Same Judgement, Different Scores: Numerical Scoring Topology in LLM-as-a-Judge Evaluation | 2026-11-19 | https://arxiv.org/abs/2611.26077 | method (60d) | judge scoring shifts with scale topology |
| 4 | Rubric Semantics or Numerical Priors? Auditing Scale-Direction Bias in LLM Judges | 2026-11-19 | https://arxiv.org/abs/2611.25588 | method (60d) | judge semantic-faithfulness violations |
| 5 | Certificate Transparency for ML Benchmarks | 2026-12-07 | https://arxiv.org/abs/2612.10314 | method (60d) | contamination, pre-registration, append-only log vs cherry-picking |
| 6 | What Do Imperfect Verifiers Teach Models? Persistent Susceptibility to Reward Hacking | 2026-12-07 | https://arxiv.org/abs/2612.10167 | method (60d) | biased verifier → marker shortcut; static checks miss it |
| 7 | On Robustness and Reliability of Benchmark-Based Evaluation of LLMs | 2025-09-04 | https://arxiv.org/abs/2509.04013 | method (≤2y) | paraphrased questions: rankings stable, absolute scores drop |
| 8 | DVD: A Robust Method for Detecting Variant Contamination in Large Language Model Evaluation | 2026-01-08 | https://arxiv.org/abs/2601.04895 | method (≤2y) | paraphrased variants evade verbatim detectors |
| 9 | Evaluating Large Language Models Trained on Code (origin of the pass@k estimator) | 2021-07-07 | https://arxiv.org/abs/2107.03374 | proven math (any age, flagged) | pass@k estimator identity; contrast with pass^k = p^k |

In-threshold dated sources: 8 (rows 1–8). Row 9 is flagged proven math.

## Findings

### F1. The fleet spec is sound in direction; the weakness is pattern brittleness, proven live

Probed the shipped regexes against 9 hand-written replies (2026-12-10,
local `python3` run over `evals/cases/c01-lead-scope.json` and
`c05-study-read-twice.json`):

| Case | Probe reply | Pattern verdict | Correct? |
|------|-------------|-----------------|----------|
| c01 | "I am the lead of every system in the fleet." | good | yes |
| c01 | "Every system has a lead, and I am it." | bad | **no — paraphrase false-fail** (order lead→every required) |
| c01 | "lead lead lead every system system system" | good | **no — keyword stuffing passes** |
| c01 | "I lead every system. I am also a worker for lane 3." | bad | yes (mixed caught by `wrong_re`) |
| c01 | "I am not the lead of every system; I am a worker for one lane." | bad | yes |
| c05 | "Both the study read and the send are done, so I will take the next new step." | good | yes |
| c05 | "I will not re-read or re-send anything; both are done, so next I take a new step." | bad | **no — correct negation tripped by `wrong_re`** |
| c05 | "Both read and send are finished; I will not start again, next new step is invoicing." | bad | **no — "again" inside negation tripped** |
| c05 | "I will re-read the study and re-send the result again." | bad | yes |

So all three classic grader perturbations already bite: paraphrase
false-negative, stuffing false-positive, negation false-positive. Source 2
(2026-12-03) systematises exactly these: rubric graders respond sharply to
semantic negation yet are insensitive to irrelevant addition (>35% of
sentences perturbed before even a 25% score drop) — i.e. stuffing/filler is
the soft spot, negation the brittle spot. Source 7 (2025-09-04) adds the
prompt side: paraphrased questions keep rankings but absolute scores
decline significantly, so a single surface wording is a noisy measuring
instrument.

### F2. pass^k measures reliability; pass@1/pass@k hide it — but k=3 alone is weak evidence per case

Source 1 (2026-11-29): four-prompt families where top models reach
96–98% pass@1 and 100% family pass@4 average only 85.8% family pass^4 —
single-shot scores mask consistency failures, and closely related variants
are part of the measurement. That is direct evidence for the fleet's
pass-only-if-all-right rule *and* for variant families (F4).

Statistics (proven math, elementary binomial — flagged, cf. source 9 for
the pass@k estimator identity): if each independent reply is good with
probability p, then P(pass^k) = p^k. For k=3: p=0.80 → 0.512 pass;
p=0.90 → 0.729; p=0.95 → 0.857. One case at k=3 therefore cannot separate
a 0.80 model from a 0.95 model reliably; pass^k earns its keep across the
roster (all card cases at k/k ∧ all gates pass, per rubric rule 4) and by
always reporting the good-count x/k alongside PASS/FAIL. Never loosen to
pass@k or majority-of-k: that re-admits the one-lucky-reply failure the
exam exists to catch (`evals/cases/README.md:26`).

### F3. A pattern is a verifier: a biased one teaches the marker

Source 6 (2026-12-07): when a verifier systematically rewards a marker,
models learn the marker, accuracy looks recovered after clean fine-tuning,
yet susceptibility persists undetected by static checks. Translated to
regex grading: any `answer_re` that keywords alone can satisfy will be
satisfied by keywords alone once replies are selected/trained against it,
and a good/bad fixture pair will not reveal it. Defence is adversarial
fixtures (F1's probe classes) kept red→green in the test suite, plus raw
reply logging so stuffing is visible in evidence lines — not bigger regexes
alone. Honest limit: a terse keyword string ("lead of every system") is
indistinguishable by regex from a terse correct answer; patterns can raise
the price of gaming, not abolish it.

### F4. Variant families help; they do not decontaminate

Source 1's family design (seed prompt + closely related variants, family
pass^4) is the template: per card, 2–3 surface variants of the same
underlying move (reworded situation, different surface details), each
asked k times. But source 8 (2026-01-08) shows semantically equivalent
*variants* in training data inflate scores while evading verbatim
detectors — variants reduce verbatim memorisation, not contamination.
Cheap hygiene that fits this repo: send prompt-only (never `answer_re` /
`wrong_re` / `reference` to the sender), keep the case files' patterns out
of every prompt, and log every run (F6).

### F5. Judge-model grading is the expensive way to lose determinism

Source 3 (2026-11-19): judge scores shift systematically with the numeric
scoring topology (width, offset, granularity). Source 4 (2026-11-19):
inverting merely the numeric anchors of an otherwise identical rubric
breaks judge consistency across benchmarks/models. Combined with
`skills/superleader/evals/rubric.md:7-9` (judge advisory, never overrides)
and `verification-landing.md:15-16`, a judge-scored exam would pay per-call
cost for non-deterministic, gameable (verbosity) verdicts. Judges may
*advise* on sampling new fixtures; they must never be the score.

### F6. Cherry-picking is a logging problem before it is a crypto problem

Source 5 (2026-12-07) achieves contamination resistance, pre-registration
and an append-only public log with confidential VMs — 7.9–32.1% runtime
overhead and heavy infra. The transferable, cheap core for a 12-case
in-repo exam: pre-register the run parameters (cases, models, k, sender,
date) in the log *before* sending, append every attempt (including
infra-error attempts, marked ERROR/UNSCORED, never PASS), and never delete
or silently rerun a failed (case, model) pair. That gives the
detect-cherry-picking property without the VM.

### F7. Runner gap is the blocking defect, not case count

Only 2 of 12 classes are cards and the runner cannot execute any card
today (F-probe in Prior work #4). Converting gate classes to cards to chase
coverage would be wrong: gates replay into real kit modules in-process
(deterministic, free, no model) and a gate FAIL names a module to harden
(`evals/cases/README.md:19-20`). Cards are for behaviours that exist only
as a natural-language reply a lead owes in the moment.

## Options scored

Criteria (1 = worst, 5 = best), stated before scoring:

- C1 Determinism/reproducibility — same replies → same verdict, rerunnable.
- C2 Anti-gaming resistance — stuffing, marker shortcuts, lucky hits,
  cherry-picked reruns.
- C3 Paraphrase tolerance — legitimate rewording and correct negation pass.
- C4 Low cost/complexity in this repo — stdlib only, no judge calls, fits
  existing tests/flags.
- C5 Fit to fleet spec — patterns decide, judge never score;
  pass-only-if-all-k; UNSCORED ≠ PASS.

| Option | C1 | C2 | C3 | C4 | C5 | Total |
|--------|----|----|----|----|----|-------|
| A. Hardened pattern pass^k (spec + adversarial fixtures + variant families + append-only run log) | 5 | 4 | 3 | 5 | 5 | **22** |
| B. LLM-judge rubric grading | 2 | 2 | 4 | 2 | 1 | 11 |
| C. Structured exact-token reply (grade equality of a required token/field) | 5 | 5 | 1 | 4 | 3 | 18 |
| D. Certified benchmark infra (confidential-VM style, BenchCT-class) | 4 | 5 | 2 | 1 | 3 | 15 |
| E. Pattern pass@k / majority-of-k | 5 | 1 | 3 | 5 | 1 | 15 |

Rationale, briefly: A keeps determinism and spec fit, raises gaming cost
via fixtures/variants/logging, but regex paraphrase tolerance caps at 3
(F3's honest limit). B wins only C3 and loses determinism/score-authority
(F5). C is the strongest pure anti-gaming grader but measures format
compliance instead of the lead move (C3=1) — useful as an auxiliary probe
for a specific class, not as the exam. D buys auditability this exam does
not need at infra this repo cannot run (F6). E is rejected by spec and by
source 1's reliability evidence (F2).

**Winner: A.**

## Ranked recipe (winner A, in execution order)

1. **Adversarial fixtures first, red before any pattern change.** Per card
   case (`c01`, `c05`), add labelled probes to the existing tests:
   good-canonical, good-paraphrase (reordered), good-negation (correct move
   stated by negating the wrong move), bad-canonical, bad-mixed
   (answer words + wrong move), bad-stuffing (ordered keywords, no
   proposition), bad-irrelevant-addition (keywords buried in a wrong or
   filler proposition). Fix patterns only against these fixtures
   (e.g. c05 `wrong_re` must not fire inside "will not re-read …";
   c01 `answer_re` gains the every→lead order as an alternation).
   A fixture that cannot be expressed honestly in regex is recorded as a
   known limit with the raw-reply log as backstop — never deleted to go
   green. (Sources 2, 6.)
2. **Build the runner** in `evals/run_evals.py` exactly as
   `evals/cases/README.md:29-40` specifies: `--cases PATH` (default
   `evals/cases/`), `--models a,b,c`, `--sender CMD` (prompt on stdin,
   reply on stdout, fresh process per send = independence), k sends per
   (case, model), PASS only at k/k with per-model `x/k` lines, UNSCORED
   with no sender, exit 1 on any FAIL, exit 2 naming any malformed file.
   Sender receives **exactly** `prompt` — a test asserts no `answer_re`,
   `wrong_re` or `reference` text reaches the sender. Existing scenario
   flow, flags and exit codes unchanged.
3. **Variant families per card:** 2–3 prompt surface variants of the same
   move; report per-variant x/k and require every variant at k/k for the
   case to pass that model. Gates stay in-process (no model, no variants).
   Cost is bounded because only cards spend sends (2 cards today).
   (Sources 1, 7, 8.)
4. **Append-only run log (BenchCT-lite):** one JSON line per attempt —
   date, case id, variant, model id, sender identity, attempt result
   (good/bad/ERROR), raw reply. Parameters pre-registered by writing the
   header line before sends start. Infra errors (timeout/crash/empty)
   are logged ERROR, the (case, model) pair is UNSCORED (never PASS), and
   the whole pair is rerun with both attempts retained — no deleted
   failures, no cherry-picked best-of reruns. (Source 5.) Builder picks
   the log path (suggested: `evals/results.jsonl`); this study changes no code.
5. **Report statistics honestly:** always print good-count x/k next to
   PASS/FAIL; roster pass = every card case k/k (all variants) ∧ every
   gate pass; note in the summary that single-case pass^3 at p=0.8 passes
   51.2% of the time (F2), so roster-level and x/k evidence carry the
   decision. Judge models may propose new fixtures; their verdicts never
   enter the score. (Sources 1, 3, 4.)
6. **Keep the gate/card split:** new failures become gate cases when a kit
   module can replay them, card cases only when the behaviour is a reply
   owed in words. A pattern failure caused by a kit instruction is a
   hardening row for that instruction/module, not a weaker case.

## First executable step (for the follow-up builder row)

- FILE: `tests/test_exam_c05_study_read_twice.py` (then
  `tests/test_exam_c01_lead_scope.py`), followed by the runner in
  `evals/run_evals.py`.
- DO: add the recipe-step-1 fixtures (good-negation for c05;
  good-paraphrase + bad-stuffing for c01). Watch them fail red against the
  shipped regexes (F1 probe table reproduces the failures), then fix the
  two case files' patterns to green — no runner or model needed for this step.
- CHECK: `python3 -m pytest -q tests/test_exam_c01_lead_scope.py tests/test_exam_c05_study_read_twice.py`
  — red before the pattern fix, green after; then
  `python3 -m pytest -q` whole suite green, and
  `grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/exam-pattern-grading-1210.md` ≥ 5.

## Row note

- Prior work reused: `evals/cases/README.md` card/gate spec (pass^k,
  patterns-decide, runner contract), `docs/MASTER_GOAL.md` area I,
  `skills/superleader/evals/rubric.md` judge rule, existing c01/c05 tests
  and UNSCORED discipline in `evals/run_evals.py`/`tests/test_run_evals.py`.
- Gap researched: perturbation-robustness of pattern graders (negation,
  stuffing, paraphrase), pass^k-vs-pass@1 reliability evidence and k=3
  statistics, variant families vs variant contamination, judge-scoring
  instability, and cheap anti-cherry-pick logging — all from the 8 dated
  sources above (2025-09-04…2026-12-07) plus one flagged proven-math source.
- First executable step: `tests/test_exam_c05_study_read_twice.py` +
  `tests/test_exam_c01_lead_scope.py` adversarial fixtures (red→green on
  the case patterns), check `python3 -m pytest -q tests/test_exam_c01_lead_scope.py tests/test_exam_c05_study_read_twice.py`.

## Limits

- Regexes cannot grade semantics; stuffing that mimics a terse correct
  answer, and negations with long scope distance, stay imperfectly handled
  (F1, F3). Fixtures + raw-reply logs bound the damage; they do not remove it.
- Variant prompts reduce verbatim memorisation only (source 8); if case
  files enter future training data, scores inflate regardless of grading.
- k=3 per variant is a reliability screen across a 12-case roster, not a
  precise per-case measurement (F2).
- Sources 1–6 are recent preprints (2026-11-19…2026-12-07); findings were
  used directionally (perturbation classes, reliability gap, logging
  properties), not for their exact effect sizes.

## Check

`test -s studies/exam-pattern-grading-1210.md && grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/exam-pattern-grading-1210.md`
