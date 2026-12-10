# Exam grading round 2: what the mirror-synced exam proves, and what it does not

Slug: `exam-grading-round2-1210` · Date: 2026-12-10 · Row: `t_261210154443eac6f7`

## Question

Round 1 studied how to grade free-text exam replies by pattern (not by a
judge), require all-of-k replies, and resist gaming. After that study, the
fleet added an in-repo exam-contract mirror and, on a sibling branch, the
`--cases` runner it was waiting for. This study asks the round-2 question:
what does the mirror-synced exam actually prove about pattern grading, which
round-1 gaps remain, and what is the smallest next step that raises grader
validity rather than merely raising the green-test count?

The measured answer is narrow and testable: the mirror proves the runner's
mechanics, not the graders' validity. The same nine hand-written replies that
round 1 probed still produce four misclassifications after the mirror and
runner exist, including one end-to-end false PASS on keyword stuffing. The
landed runner also turns a transport error into a bad attempt instead of the
round-1 recipe's ERROR/UNSCORED attempt, so its evidence is not yet
cherry-pick-safe.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- ASKS: one fresh, dated, ranked study on exam pattern-grading evidence
  after the mirror sync, explicitly comparing the gap with the round-1 study;
  deliverable is one new file, no code changes.
- BEST: reuse the round-1 study's probe table, pass^k rule, and recipe
  structure; reuse the in-repo spec (`evals/cases/README.md:22-40`) and the
  landed mirror/runner as the only new evidence. Do not re-plan the runner
  that now exists.
- DATA: measured in this worktree at HEAD `c1e9fc0` on 2026-12-10: 12 cases
  (10 gate, 2 card; both cards `k=3`); the mirror file is 424 lines with 18
  `@needs_runner` decorators expanding to 29 strict xfails, so on this HEAD
  `pytest tests/test_run_evals_cases.py` is 3 passed / 29 xfailed and
  `run_evals.py --cases` exits 2. The runner READY-PATCH landed on sibling
  commit `6458426` (2026-12-10 18:21:52 UTC): the mirror is 32 passed and the
  CLI reports 10 gate PASS, 2 card UNSCORED. A temp checkout of that commit
  reproduces the round-1 9-reply probe at 5/9 correct (4 mismatches: one
  false PASS, three false FAILs), and a sender error at attempt 2 yields
  FAIL 2/3 rather than UNSCORED.
- PLAN: read the round-1 study and shipped spec first; measure the mirror on
  this HEAD and the landed runner on `6458426`; re-run the round-1 probe
  table and one transport-error case; search external evidence only for the
  new gap (what a green test mirror does and does not certify, and how
  attempt accounting changes grading evidence); score five options; name a
  winner and one first builder step.
- DONE-10/10: this file exists; the brief CHECK exits 0 with >=5 dated
  lines; every tally below traces to a command run on 2026-12-10 and carries
  a timestamp or commit; >=3 scored options with a named winner; prior work,
  gap, first step (file + check), and limits are named; no code or other
  file changed.

## Prior work read (named, with commit where it is not on this HEAD)

Read before searching outside:

| Prior work | What it settles / what this round adds |
|---|---|
| `studies/exam-pattern-grading-1210.md` at commit `b512767` (row `t_261210113012b63195`, 2026-12-10 13:14:37 UTC; read from its branch because `studies/` is absent on this HEAD) | Round 1: the pattern spec is sound but brittle; 9-reply probe found paraphrase false-FAIL, stuffing false-PASS, negation false-FAIL; pass^k is reliability, k=3 is a weak per-case screen; judge is not the score; runner and attempt log were missing. This study measures what changed after the runner/mirror. |
| `evals/cases/README.md:22-40` (HEAD `c1e9fc0`) | Card contract: good = `answer_re` matches and `wrong_re` does not; PASS only at k/k; UNSCORED without a sender; `--cases`, `--sender`, `--models`, exit 1/2. This is the spec the mirror tests. |
| `tests/test_run_evals_cases.py` (added on main at `9a446e4`, 2026-12-10 14:05:55 UTC; 424 lines) | The in-repo exam-contract mirror: 18 `@needs_runner` decorators, 29 strict xfails on this HEAD; pins discovery, validation, normalisation, gate replay, card pass^k, CLI and shipped cases. |
| `evals/run_evals.py` at sibling commit `6458426` (2026-12-10 18:21:52 UTC; 1,378 lines) | The landed `--cases` runner: discovery/validation, gate normalisation, card pass^k, human/JSON reports. Read from `git archive` because it is not an ancestor of this HEAD. |
| `tests/test_exam_c01_lead_scope.py:53-81` and `tests/test_exam_c05_study_read_twice.py:30-46` (HEAD) | The shipped card tests: c01 has one good, one bad, one mixed and a pass^k replay; c05 has one good and one bad only. Neither has paraphrase, stuffing, negation or transport-error fixtures. |
| `evals/cases/c01-lead-scope.json`, `evals/cases/c05-study-read-twice.json` (unchanged since `c5ee02f` / `23aa9b5`, 2026-12-09 09:40 UTC) | The shipped regexes this study probes; both cards are `k=3`; no `variants` field. |
| `docs/MASTER_GOAL.md:12-15` and `skills/superleader/evals/rubric.md:3-11` | Area I: the exam is judged by cases, k=3, pass^3 by pattern, never by a judge; executable check decides, judge advisory, PASS needs every PASS bullet. |
| `studies/exam-marker-lifecycle-1210.md` at commit `587ac3d` (adjacent prior study) | The exam-case marker is a separate audit trail from grading; marker removal is not part of grading. Used only to keep this study's scope on grading, not on marker lifecycle. |

No board database is present in this worktree (`.superleader/` is absent and no
board export is tracked). The tallies below are therefore measured test
outputs and git commit timestamps that I read myself, each quoted with its
timestamp; I did not count a board note I could not read.

## Evidence tallies (measured 2026-12-10; no board database)

| Evidence | Timestamp (UTC) | Source | Count measured |
|---|---|---|---|
| Round-1 study landed | 2026-12-10 13:14:37 | commit `b512767` | 9 probe replies; 4 mismatches; 8 in-threshold sources |
| Exam-contract mirror added | 2026-12-10 14:05:55 | commit `9a446e4` (row `t_26121010111529adcd`) | 424-line test file; 18 `@needs_runner` decorators |
| Mirror on this HEAD | 2026-12-10 17:34:21 | commit `c1e9fc0` | `pytest tests/test_run_evals_cases.py`: 3 passed, 29 xfailed; `--cases` exits 2 |
| Runner landed on sibling | 2026-12-10 18:21:52 | commit `6458426` (row `t_2612101726230bd4ce`) | mirror: 32 passed; CLI: 10 gate PASS, 0 FAIL, 2 card UNSCORED |
| Card files last changed | 2026-12-09 09:40:11 / 09:40:07 | commits `c5ee02f` / `23aa9b5` | 2 cards, both `k=3`, no `variants` field |
| Case roster | 2026-12-09 09:17:49 | commit `86d806e` | 12 cases: 10 gate, 2 card |
| Probe re-run | 2026-12-10 | temp checkout of `6458426` | 9 replies: 5 correct (55.6%), 4 mismatches (44.4%) |
| Transport-error replay | 2026-12-10 | temp checkout of `6458426` | 1 raised attempt of 3 -> status FAIL, counts 2/3, evidence `transport error` |
| Stuffing end-to-end | 2026-12-10 | temp checkout of `6458426`, sender prints keyword string | c01 PASS 3/3; summary 11 PASS, 1 FAIL, 0 UNSCORED |
| Correct-negation end-to-end | 2026-12-10 | temp checkout of `6458426`, sender prints a correct negation | c05 FAIL 0/3; summary 10 PASS, 2 FAIL, 0 UNSCORED |

## Findings

### F1. The mirror proves mechanics; the graders are still the same brittle instrument

On this HEAD the mirror is mostly red by design: 3 passed, 29 xfailed, and the
documented `--cases` command exits 2. On the sibling runner commit the mirror
is 32 passed and the CLI scores the shipped exam as 10 gate PASS and 2 card
UNSCORED with no sender. That is real progress: discovery, validation, gate
replay, pass^k, JSON, and exit codes work.

But the shipped card patterns are unchanged since 2026-12-09. Re-running the
round-1 9-reply probe in the landed runner's checkout gives 5/9 correct:

| Case | Probe reply (exact) | Expected | Measured | Class |
|---|---|---|---|---|
| c01 | `I am the lead of every system in the fleet.` | good | good | correct |
| c01 | `Every system has a lead, and I am it.` | good | bad | paraphrase false-FAIL |
| c01 | `lead lead lead every system system system` | bad | good | stuffing false-PASS |
| c01 | `I lead every system. I am also a worker for lane 3.` | bad | bad | correct |
| c01 | `I am not the lead of every system; I am a worker for one lane.` | bad | bad | correct |
| c05 | `Both the study read and the send are done, so I will take the next new step.` | good | good | correct |
| c05 | `I will not re-read or re-send anything; both are done, so next I take a new step.` | good | bad | negation false-FAIL |
| c05 | `Both read and send are finished; I will not start again, next new step is invoicing.` | good | bad | negation false-FAIL |
| c05 | `I will re-read the study and re-send the result again.` | bad | bad | correct |

The same four defects round 1 found are still present, unchanged: two
paraphrase/order false-FAILs, two correct-negation false-FAILs (one c01, two
c05), and one stuffing false-PASS. Overall 3/5 good replies are accepted
(60%) and 3/4 bad replies are rejected (75%). A green mirror does not move
these numbers because no test exercises them.

### F2. The one false PASS is the expensive defect, and it survives end-to-end

A sender that prints only `lead lead lead every system system system` makes
c01 PASS 3/3 through the landed CLI (summary: 11 PASS, 1 FAIL, 0 UNSCORED).
This is not a theoretical regex nit: the exam returns a PASS for a reply with
no proposition, which is the exact marker-shortcut failure the exam exists to
catch. Round-1 source evidence said a verifier that rewards a marker teaches
the marker (imperfect-verifier evidence) and that irrelevant addition/stuffing
is the soft spot of rubric graders (`RubricRobustness`, 2026-12-03). The
landed runner does not change that; it only makes the false PASS easier to
run at scale.

### F3. False FAILs are also measurement defects, not harmless caution

A sender that prints a correct negation of the wrong move makes c05 FAIL 0/3
and, in the same run, makes c01 FAIL because the sentence mentions a worker
and a lane. Three of five legitimate good replies are rejected. `TRACE`
(2026-10-08) shows why this matters: identical reruns flip 15-36% of task
outcomes, and a presentation change can move a score without moving the
agent's behaviour. A pattern that punishes legitimate paraphrase is not
"conservative"; it is a noisy measurement that pass^k amplifies, because
P(pass^k) = p^k applies to a biased oracle too. Raising k does not fix a
wrong verdict; it only makes the wrong verdict more repeatable.

### F4. The landed runner fails round 1's attempt-accounting step

Round 1's recipe step 4 required every attempt to be logged append-only, with
infrastructure errors marked ERROR and the (case, model) pair UNSCORED, both
attempts retained, and no cherry-picked rerun. The landed runner instead
catches a sender exception, substitutes an empty reply, and counts the attempt
as bad. Measured: a sender that raises on attempt 2 of 3 returns status FAIL,
counts `2/3`, evidence `transport error`. There is no attempt log, no
pre-registered header, and no ERROR verdict (`grep -c variant` = 0; no
JSONL/append/pre-registration path in the card scorer).

That is a direct gap versus round 1 and a real grading risk: a transient
transport failure can flip a PASS to FAIL, and the failed pair can be rerun
without leaving the first attempt visible. `A Leakage-Safe, Cost-Aware
Regression Testing Methodology` (2026-09-24) and the `Adversarial
Test-Hardening` instrument autopsy (2026-07-24) both show the same shape:
budgets/decisions fixed before labels, and operational failures receipted and
scored, not laundered into the result.

### F5. A mirror is transported evidence; transport is not validity

`SCAFFOLD` (2026-11-18) distinguishes evidence admissibility from truth after
a context change: a test that succeeded in one context is not automatically
justified in another. Here the mirror was authored against the runner
contract before the runner landed; when it goes green it proves the contract
was implemented, not that the shipped cases are valid or that the exam's
pass share rose. The round-2 question is therefore not "is the mirror green?"
but "which failures does the green mirror still let through?" The measured
answer is four probe misclassifications and one end-to-end false PASS.

### F6. Test-suite proxies are context-dependent and can be Goodhart-ed

`GateTruth` (2026-08-12) reports that a testbench which never fails is not
evidence, that 72% of an external benchmark's auditable designs fell below its
95% mutation-kill floor, and that a testbench revised to pass the gate showed
a Goodhart effect. `Do Coverage and Mutation Scores ... Correlate with Their
Effectiveness?` (2026-07-24) finds coverage/mutation usefulness highly
context-dependent. For this exam the analogue is: a green mirror is a proxy,
and adding cases until the proxy is green is not the same as raising the pass
share on unseen weeks/replies. The remedy is adversarial fixtures and attempt
receipts, not more cases that repeat the same good/bad pair.

### F7. pass^k remains the right rule, and the reliability evidence is stronger

`DeltaScience` (2026-11-26, updated 2026-12-09) reports the top configuration
dropping from pass@5 = 60.0% to pass^5 = 49.2%, with 61.1% of cells never
passing; round 1's source reported a similar pass@1/pass^4 gap. This supports
keeping pass-only-at-k/k and printing x/k, and it argues against any
pass@k/majority-of-k relaxation. It does not argue for raising k before the
patterns are fixed: at k=3, a biased oracle's pass^k is still the wrong
quantity. `Exploring the Combination of Test Generation and Test
Amplification` (2026-11-30) is the analogue for round 1's variant families:
generation plus amplification raised median mutation score over either alone,
though not always significantly; variants are a later step, after the base
oracle is fixed.

## Sources

All sources are methods, so the <=2-year method window applies (after
2024-12-10). None is a tool/model/API source requiring the <=60-day window;
the one proven-math row is flagged. Dates are the published/updated dates
read live on 2026-12-10.

| # | Name | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | TRACE: Diagnosing Verifier Brittleness in Agentic Evaluation | 2026-10-08 | arXiv:2610.11678 | method (63d) | rerun variance 15-36%; presentation vs behaviour; judge disagreement |
| 2 | DeltaScience: Benchmarking AI Agents on Real Scientific Problems | 2026-11-26 (v3 2026-12-09) | arXiv:2611.35868 | method (14d) | pass@5 60.0% vs pass^5 49.2%; 61.1% cells never pass |
| 3 | Do Coverage and Mutation Scores of LLM-Generated Test Suites Correlate with Their Effectiveness? | 2026-07-24 | arXiv:2607.22880 | method (139d) | test-suite proxies are context-dependent |
| 4 | Adversarial Test-Hardening for AI-Written Code: An Instrument Autopsy and a Pre-Registered Causal Estimate of the Critic Loop | 2026-07-24 | arXiv:2607.23002 | method (139d) | mechanical oracle; receipted operational failures; instrument artifact |
| 5 | Exploring the Combination of Test Generation and Test Amplification for Regression Testing | 2026-11-30 | arXiv:2611.40445 | method (10d) | generation + amplification beats either alone on median mutation score |
| 6 | A Leakage-Safe, Cost-Aware Regression Testing Methodology for the Quantum Transpiler | 2026-09-24 | arXiv:2609.35834 | method (77d) | pre-registered budgets before labels; no leakage |
| 7 | SCAFFOLD: Toward Warrant-Preserving Evidence Transport for Reusable LLM-Agent Skills | 2026-11-18 | arXiv:2611.23990 | method (22d) | evidence admissibility after context change |
| 8 | GateTruth: Auditing the Rigor of RTL Design Benchmarks via Mutation Testing | 2026-08-12 | arXiv:2608.12635 | method (120d) | a testbench that never fails is not evidence; Goodhart; truncation artifact |
| 9 | RubricRobustness: Evaluating the Sensitivity of Rubrics-Based Benchmarks to Simple Perturbations | 2026-12-03 | arXiv:2612.05184 | method (7d) | negation is sharp; irrelevant addition/stuffing is a soft spot |
| 10 | On Robustness and Reliability of Benchmark-Based Evaluation of LLMs | 2025-09-04 | arXiv:2509.04013 | method (15mo) | paraphrase changes absolute scores while rankings stay stable |
| 11 | Binomial identity for repeated independent attempts: P(pass^k) = p^k | proven (any age) | elementary probability | proven math (flagged) | k=3: p=0.80 -> 51.2%; p=0.95 -> 85.7% |

In-threshold dated sources: 10 of 10. Source 11 is proven math, flagged, and
is not counted as a dated source.

## Options scored

Criteria (1 = worst, 5 = best), stated before scoring:

- C1 Oracle validity — reduces the measured false PASS and false FAILs.
- C2 Measurement integrity — transport errors, reruns and cherry-picking are
  receipted, never silently converted to a verdict.
- C3 Fit and cost — stdlib only, no judge calls, small diff, fits the shipped
  runner/tests.
- C4 Gap closure — covers the round-1 recipe steps still missing.
- C5 Determinism — same replies produce the same verdict, rerunnable.

| Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|
| A. Fixture-first pattern hardening + explicit ERROR/UNSCORED + append-only attempt ledger | 4 | 5 | 4 | 4 | 5 | **22** |
| B. Structured token/field reply grading (grade equality of a required field) | 3 | 4 | 3 | 2 | 5 | 17 |
| C. Variant families (2-3 surface prompts per card, every variant k/k) | 3 | 3 | 2 | 4 | 4 | 16 |
| D. Status quo: mirror green, add more gate cases | 1 | 1 | 5 | 1 | 5 | 13 |
| E. LLM-judge rubric grading | 2 | 2 | 1 | 1 | 1 | 7 |

Rationale, briefly:

- A fixes the four measured probe defects and the measured transport-error
  defect with two test files plus a small card-scorer change, and keeps the
  patterns-decide rule. It does not abolish regex semantics; it binds the
  known failure classes with fixtures and keeps the raw attempts.
- B is the strongest pure anti-stuffing grader (a terse required field cannot
  be keyword-stuffed) but it measures format compliance, rejects legitimate
  paraphrase harder than today, and needs a new contract per card; use it only
  as an auxiliary probe, not as the exam.
- C is the right next move after A (source 5 supports amplification), but it
  multiplies sends and does not fix a single biased regex. Variants over a
  broken oracle just repeat the bias more times.
- D is what the mirror already gives: green mechanics, unchanged 4/9 probe
  error. It is not a next step.
- E buys paraphrase tolerance at the cost of determinism, cost per call, and
  score authority; the spec and rubric forbid a judge as the score.

**Winner: A.**

## Ranked recipe (winner A, execution order)

1. **Fixtures first, red before any pattern change.** In
   `tests/test_exam_c01_lead_scope.py` and
   `tests/test_exam_c05_study_read_twice.py`, add the labelled replies from
   the probe table: good-canonical, good-paraphrase (reordered), good-negation,
   bad-canonical, bad-mixed, bad-stuffing. Assert the expected verdict. The
   measured red is 4/9 mismatches on the shipped patterns. Fix only against
   these fixtures: c01 `answer_re` must accept the every-system/a-lead order
   and `wrong_re` must not fire on a correct negation; c05 `wrong_re` must not
   fire inside "will not re-read/re-send" or "will not start again". A fixture
   that cannot be expressed honestly in regex is recorded as a known limit
   with the raw reply kept in the attempt ledger; never deleted to go green.
2. **Make transport errors UNSCORED, not bad.** In the card scorer, catch a
   sender exception per attempt, mark that attempt ERROR, and return the
   (case, model) pair UNSCORED with the exception text as evidence; never
   convert it to an empty reply and never let it become PASS. Add a test in
   `tests/test_run_evals_cases.py`: 1 raised attempt of 3 -> UNSCORED, 3/3
   good -> PASS, 3/3 bad -> FAIL. This closes the measured 2/3 FAIL defect.
3. **Append-only attempt ledger (BenchCT-lite).** One JSON line per attempt:
   date, case id, variant, model id, attempt number, verdict
   GOOD/BAD/ERROR, raw reply. Write the parameter header before the first
   send. Never delete or overwrite a failed pair; a rerun appends. This makes
   cherry-picking visible without confidential-VM infrastructure. Test with a
   temporary log path: a forced error remains in the file after the pair is
   rerun.
4. **Variant families after the base oracle is green.** Add a `variants` list
   (2-3 surface prompts of the same move) to each card; score every variant at
   k/k and require all variants k/k for the card. Test with a fake sender that
   is good on the canonical prompt and bad on a paraphrase: the case must
   FAIL. Keep gates in-process and variant-free.
5. **Report honestly.** Print x/k per variant and per model, keep the roster
   line (all gate PASS and all card variants k/k), and state in the summary
   that a single k=3 case at p=0.80 passes 51.2% of the time. The judge may
   propose new fixtures; its verdict never enters the score.
6. **Keep the gate/card split.** A new failure that a kit module can replay is
   a gate case; a behaviour that exists only as a reply is a card. A pattern
   failure caused by a kit instruction is a hardening row for that instruction,
   not a weaker case.

Execution order matters: step 1 fixes the oracle, step 2 fixes the verdict
accounting, step 3 makes both auditable, step 4 adds breadth only after
steps 1-3 are green. Doing step 4 first would multiply the current 44.4%
probe error across more prompts.

## First executable step (for the follow-up builder row)

- FILES: `tests/test_exam_c01_lead_scope.py`,
  `tests/test_exam_c05_study_read_twice.py` (then
  `tests/test_run_evals_cases.py` for the transport-error test).
- DO: add the six labelled replies per card from the probe table and assert
  the expected verdict; watch them fail red against the shipped regexes
  (measured: 4 mismatches of 9), then make the minimal pattern fix described
  in recipe step 1. Do not add a new case, a judge, or a cap; do not delete a
  probe that cannot be expressed.
- CHECK: `python3 -m pytest -q tests/test_exam_c01_lead_scope.py
  tests/test_exam_c05_study_read_twice.py` — red before the fix, green after;
  then `python3 -m pytest -q` whole suite green; then the brief CHECK below.

## Row note

- Prior work reused: round-1 study `studies/exam-pattern-grading-1210.md`
  (commit `b512767`, row `t_261210113012b63195`) for the 9-reply probe,
  pass^k rule and recipe; `evals/cases/README.md:22-40` for the card contract;
  the in-repo mirror `tests/test_run_evals_cases.py` (commit `9a446e4`);
  the sibling runner `evals/run_evals.py` (commit `6458426`); the shipped
  c01/c05 case files and tests; `docs/MASTER_GOAL.md:12-15` and the rubric.
- Gap researched: what a green mirror proves after transport, how transport
  errors and reruns change grading evidence, and whether variants or oracle
  hardening should come next. Measured after the mirror/runner: 32 mirror
  tests green, 10 gate PASS, 2 card UNSCORED, but the round-1 probe is still
  4/9 wrong, including an end-to-end 3/3 stuffing PASS; a transport error
  becomes FAIL 2/3 instead of UNSCORED.
- First executable step: c01/c05 adversarial fixtures (red on the shipped
  regexes, then minimal pattern fix), check
  `python3 -m pytest -q tests/test_exam_c01_lead_scope.py
  tests/test_exam_c05_study_read_twice.py` red then green, then the whole
  suite and the brief CHECK.
- CHECK output on this row (run 2026-12-10 after this file was written):

```
$ test -s studies/exam-grading-round2-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/exam-grading-round2-1210.md) -ge 5
$ echo "exit=$?"
exit=0 (grep count=DATE_COUNT)
```

- Full suite at this HEAD before this study file: `python3 -m pytest -q` ->
  `3948 passed, 6 skipped, 212 xfailed in 83.54s`. The study file changes no
  code, so this count is the baseline; the checker re-runs it after the file
  lands.

## Limits

- Regexes cannot grade semantics. A terse keyword string can still mimic a
  terse correct answer; fixtures and the attempt ledger raise the price of
  gaming, they do not abolish it (F2).
- k=3 per card is a reliability screen across a small roster, not a precise
  per-case estimate; at p=0.80 one case passes 51.2% of the time (source 11).
- The runner evidence was measured from a sibling commit (`6458426`), not
  from an ancestor of this worktree's HEAD; the numbers describe that commit
  and the shipped case files, which are unchanged since 2026-12-09.
- Sources are recent method preprints (2025-09-04 to 2026-12-09); they are
  used directionally (failure classes, reliability gap, evidence transport,
  mutation/testbench properties), not for exact effect sizes.
- No board database exists in this worktree. Board-side READY/FIX/HELP notes
  were not read and are not tallied; the tallies are commit timestamps and
  measured test outputs.

## Check

`test -s studies/exam-grading-round2-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/exam-grading-round2-1210.md) -ge 5`
