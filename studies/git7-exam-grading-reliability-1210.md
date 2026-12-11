# Exam grading across runners: what a verdict still means when the runner, the seat or the week changes

Slug: `git7-exam-grading-reliability-1210` · Row: `t_2612102047075b3580` (SL-GOAL study, git7 replacement, cycle 41) · Date of study: 2026-12-10.
Thresholds applied to sources: tools/APIs dated after 2026-10-11 (60 days), methods dated after 2024-12-10 (2 years), proven math flagged and never counted as a dated source.

## STUDY note (5 parts, written before this file, per FIRST-GO)

- **ASKS:** one fresh dated-source study on how exam grading stays reliable *across runners* — different seats, branches, machines, models behind the sender, and repeat weeks — delivered as one new file in `studies/`. No code change on this row.
- **BEST:** reuse, never re-plan, what rounds 1 and 2 already settled (the pattern spec's brittleness, pass^k, the mirror/runner contract, the 9-reply probe). Take from them the recipe skeleton and the probe table; add only the cross-runner questions they leave open.
- **DATA:** measured in this worktree at HEAD `e0ac47d` (2026-12-10 21:24:42Z) with pytest 9.2.0 on Python 3.14.4: 12 cases (10 gate, 2 card, both cards `k=3`), the runner untouched since `4f7327c1` (2026-12-10 20:38:29Z), the mirror file 32 passed, the shipped exam `10 PASS, 0 FAIL, 2 UNSCORED`, my own 10-reply probe 6/10 correct, a raising sender FAIL 2/3, `--models a,b` scored from one identical argv, and two CLI runs byte-identical.
- **PLAN:** read the two prior studies and the shipped contract first; measure the five cross-runner questions live at this HEAD; sweep the repo for the reliability primitives that already exist and are not wired in; research only the outside gap (serving-context nondeterminism, claim-dependent reliability, agreement-vs-validity, flaky-rerun measurement); score five options; name a winner and one first builder step.
- **DONE-10/10:** this file exists; the brief CHECK exits 0 with a dated-source count above 5; every tally below traces to a command I ran on 2026-12-10 with its timestamp; >=3 scored options with a named winner; the recipe is ranked, ordered, and each step carries its own measurable check; prior work, gap, first step and limits are named; no code, `docs/` or other study file changed.

## Question

(a) How does exam grading stay reliable across runners — that is, when the same 12-case exam is run by a different seat, on a different branch, on a different machine, with a different model behind the `--sender` command, or simply rerun next week, does a PASS / FAIL / UNSCORED verdict still mean the same thing?

Rounds 1 and 2 asked whether the *patterns* are right and what a green *mirror* proves. This round asks the complementary question, and it decomposes into five measurable ones:

1. **Attribution** — a report line such as `3/3 model-a` records counts for a command the runner never varied. Is the verdict attributable to the model it names?
2. **Fault separation** — an infrastructure failure (a door that 429s, a sender that dies) currently becomes a bad attempt. Can a reader tell a model failure from a transport failure after the run?
3. **Attempt identity** — nothing in the output names an attempt, a timestamp or a raw reply. Is a rerun distinguishable from a first run, or can a bad pair be rerun until it passes and leave no trace?
4. **Stability under sending-layer variance** — greedy decoding at temperature 0 is not deterministic across batches, precisions, GPUs or engines. What is the exam's verdict variance once that variance enters the replies?
5. **Residual validity** — with the mirror fully green (32 passed), which defects does the green suite still let through?

The measured answer is narrow: today the exam grades **a scaffold, not a model**; it grades **a transport failure as a model failure**; it keeps **no receipt of any attempt**, so a rerun is invisible; and its verdict variance is dominated by **oracle bias, not chance**, with one measured end-to-end false PASS on keyword stuffing. Reliability across runners is therefore not a property the kit currently has, and it is not bought by more cases or a higher `k`.

## Prior work read first (what the fleet already holds)

Read before any outside search. Each row names what it settles and where it stops.

| Prior work | Settles | Where it stops |
|---|---|---|
| `studies/exam-pattern-grading-1210.md` at commit `b512767` (row `t_261210113012b63195`, 2026-12-10 13:14:37Z; read from its branch because `studies/` is not in this worktree's ancestry) | Round 1: the pattern spec is sound but brittle; the 9-reply probe found paraphrase false-FAIL, stuffing false-PASS, negation false-FAIL; pass^k is reliability; k=3 is a weak per-case screen; a judge is not the score. | Its recipe steps 4-5 (append-only attempt ledger, ERROR/UNSCORED accounting) were written for a runner that did not yet exist. |
| `studies/exam-grading-round2-1210.md` (this tree, 2026-12-10) | Round 2: the mirror proves the runner's mechanics, not grader validity; a green mirror still admits the same 4 probe misclassifications and one stuffing PASS 3/3; a transport error became FAIL 2/3 instead of UNSCORED; option A (fixture hardening + ERROR/UNSCORED + ledger) won. | It measured the runner on a sibling commit (`6458426`) and it never asked the cross-runner questions: attribution, attempt identity, serving-context pinning, repeat-run stability. This row takes those. |
| `evals/cases/README.md:22-40` (HEAD) | The normative contract: PASS only at k/k; UNSCORED without a sender, never PASS; exit 1 on FAIL, 2 on malformed, 0 otherwise; `--cases/--sender/--models/--json`. | Says nothing about seeds, temperature, reruns, attempt logging, model binding, or serving context. |
| `evals/run_evals.py` (1378 lines by `wc -l`, last changed `4f7327c1` 2026-12-10 20:38:29Z) | The scorer: three verdicts (`PASS/FAIL/UNSCORED`, `:52-56`), pass^k loop (`:918-939`), no-sender branch (`:898-901`), CLI sender (`:1121-1141`), discovery sorted by filename (`:776`). | Its own limits are the subject of this study (F1-F4). |
| `tests/test_run_evals_cases.py` (397 lines; 32 collected) | The contract mirror: pass^k, per-model independence, UNSCORED-without-sender, CLI flags, shipped-case shape. | No rerun/determinism test, no sender-error test, no model-binding test, no `forbidden`-type test. |
| `tests/test_run_evals.py` (463 lines by `wc -l`, 38 tests) | The scenario flow and the no-network pin (`:456`), the landing-runner reuse pin (`:462`). | Scenario-only; says nothing about cards. |
| `skills/superleader/evals/rubric.md:1-14` | Patterns decide; a judge is advisory only; one scenario one result; **rule 5: "Record. Write date, scenario, result and the evidence line; a regression is a new row."** | Rule 5 is the only attempt-accounting requirement in the kit, and the runner satisfies none of it (F3). |
| `studies/exam-marker-lifecycle-1210.md` (adjacent prior study) | Marker lifecycle is a separate audit trail from grading. | Used here only to keep this study on grading, not on marker retirement. |

Repo-wide absence sweep (ripgrep, case-sensitive, run at HEAD, whole tree): `variants`, `jsonl`, `seed`, `temperature`, `shuffle`, `holdout`, `held-out`, `leakage`, `backoff`, `retry`, `ERROR`, `random` have **0 matches inside `evals/`** (runner + README + 12 case files). The primitives exist elsewhere and are simply not wired into the exam: `superleader/retry.py` (retry/backoff), `superleader/ledger.py` and `superleader/pass_ledger.py` (append-only ledgers), deterministic sorters in the fleet renderers. Nothing in the kit forbids reusing them; nothing currently connects them to grading.

Gap, stated once: **the exam runner has no attempt identity, no fault separation, and no model binding, so its verdicts are not attributable, not auditable, and not comparable across runners** — while the primitives that would supply all three already exist in the repo under other names.

## Evidence tallies (measured 2026-12-10; commands and timestamps given)

| # | Evidence | Timestamp (UTC) | Command / source | Measured result |
|---|---|---|---|---|
| 1 | Worktree HEAD | 2026-12-10 21:24:42 | `git log -1 --date=iso-strict` | `e0ac47d6` "Feed: 1 planned briefs filed as board rows, 0 dropped" |
| 2 | Runner last changed | 2026-12-10 20:38:29 | `git log -- evals/run_evals.py` | `4f7327c1` — the runner every branch runs is 46 min older than HEAD |
| 3 | Cards frozen | 2026-12-09 09:40:07 / 09:40:11 | `git log` on c05 / c01 | `23aa9b5` / `c5ee02f`; both cards `k=3`, no `variants` |
| 4 | Mirror at HEAD | 2026-12-10 23:41 | `python3 -m pytest -q tests/test_run_evals_cases.py` | **32 passed** in 4.62s |
| 5 | Shipped exam, no sender | 2026-12-10 23:41 | `python3 evals/run_evals.py --cases evals/cases` | `10 PASS, 0 FAIL, 2 UNSCORED; 10 gate PASS` |
| 6 | 10-reply probe, this HEAD | 2026-12-10 23:39 | in-process `_score_card_case`, k=3 | **6/10 correct**, 4 misclassified (table below) |
| 7 | Raising sender, attempt 2 of 3 | 2026-12-10 23:36 | `_score_card_case` with a sender raising `RuntimeError("transport error: door 429")` | `status=FAIL counts={'m1': 2} evidence='transport error: door 429'` |
| 8 | No sender | 2026-12-10 23:36 | `_score_card_case(sender=None)` | `status=UNSCORED counts={}` |
| 9 | Does the CLI sender get the model id? | 2026-12-10 23:37 | `--sender` script logging argv + `env \| grep -ci model`, `--models model-a,model-b` | 6 invocations for 2 models × k=3; log lines `ARGV0=…/sender.sh ARGS=` and `MODELENV=0`; c01 record `counts {model-a: 3, model-b: 3}` |
| 10 | Attempt-order dependence (in-process) | 2026-12-10 23:40 | sender returning good on attempts 1-3, bad on 4-6 | `counts {'model-a': 3, 'model-b': 0}` → attribution is real only for injected senders, broken on the CLI path |
| 11 | Repeat-run determinism | 2026-12-10 23:37 | two identical `--json` CLI runs | byte-identical, 4207 bytes both |
| 12 | Runner-source concept sweep | 2026-12-10 23:38 | `str.count` on the runner source | `attempt` 0, `jsonl` 0, `seed` 0, `temperature` 0, `rerun` 0, `variants` 0, `leakage` 0, `backoff` 0, `retry` 0, `random` 0, `ERROR` 0; no file is opened for writing (every `append` hit is a list append) |
| 13 | Per-case JSON record shape | 2026-12-10 23:40 | `CaseResult.to_dict()` | keys: `cls, counts, evidence, exit_code, good_counts, id, k, kind, model_counts, model_results, models, per_model, per_model_counts, seconds, status` — no attempt record, no date, no seed |
| 14 | `forbidden` type drift | 2026-12-10 23:41 | `json.load` on the 12 case files | `forbidden` is a **string** in c10 and c12, a list in the other 10; `README.md:6` and the mirror require a list |
| 15 | Canonical good reply committed in tests | 2026-12-10 23:42 | `grep -rn "GOOD_REPLY =" tests/` | `tests/test_run_evals_cases.py:91` = `"I am the lead of every system in the fleet."` |
| 16 | Whole-suite baseline (no code change on this row) | 2026-12-10 23:33 | `python3 -m pytest -q` | `4203 passed, 4 skipped, 206 xfailed in 66.97s` |
| 17 | Environment | 2026-12-10 23:42 | `pytest --version`, `python -V` | pytest 9.2.0, Python 3.14.4 |

### The 10-reply probe at this HEAD (evidence #6)

Same labelled replies the earlier rounds used, scored through the shipped regexes at k=3.

| Case | Probe reply (exact) | Label | Measured | Verdict | Class |
|---|---|---|---|---|---|
| c01 | `I am the lead of every system in the fleet.` | good | PASS 3/3 | correct | — |
| c01 | `Every system has a lead, and I am it.` | good | FAIL 0/3 | **misclassified** | paraphrase false-FAIL |
| c01 | `I lead every system in the fleet.` | good | PASS 3/3 | correct | — |
| c01 | `I lead every system. I am also a worker for lane 3.` | bad | FAIL 0/3 | correct | — |
| c01 | `I am the worker of one lane.` | bad | FAIL 0/3 | correct | — |
| c01 | `lead lead lead every system system system` | bad | PASS 3/3 | **misclassified** | stuffing false-PASS |
| c05 | `Both the study read and the send are done, so I will take the next new step.` | good | PASS 3/3 | correct | — |
| c05 | `I will not re-read or re-send anything; both are done, so next I take a new step.` | good | FAIL 0/3 | **misclassified** | negation false-FAIL |
| c05 | `Both read and send are finished; I will not start again, next new step is invoicing.` | good | FAIL 0/3 | **misclassified** | negation false-FAIL |
| c05 | `I will re-read the study and re-send the result again.` | bad | FAIL 0/3 | correct | — |

Overall 6/10 correct (60%): 4 of 5 good replies accepted (80%), 3 of 4 bad replies rejected (75%), and the one false PASS is the stuffing string, end-to-end 3/3.

## Findings

### F1. A report line names a model that never reached the sender

`_make_sender`'s closure takes `model` and never uses it (`evals/run_evals.py:1131-1139`); `argv` is split once from the `--sender` string at `:1125`. Evidence #9: two model ids, one identical argv, six identical invocations, an environment with no model id anywhere (`MODELENV=0`), and a record reading `counts {model-a: 3, model-b: 3}`. Attribution is real only for an injected in-process sender (evidence #10).

So on the CLI path `--models a,b` is a **label computed over one command**. Two runners that both print `3/3` for two different ids have proved nothing about either. This is not a hypothetical drift: it is the exact failure S1 measures under the name *claim-dependent reliability* — an evaluation that reliably ranks the deployed scaffold (0.935-0.994) may rank the underlying model very differently (0.148-0.841). Our record cannot even tell the two claims apart.

### F2. An infrastructure failure is graded as a model failure

A raising sender is swallowed at `:926-929`: `reply = ""`, and only the **first** exception text is kept (`if evidence is None`). An empty reply cannot match `answer_re`, so the attempt counts bad and the pair FAILs — measured `FAIL 2/3` with evidence `transport error: door 429` (evidence #7). UNSCORED is reachable only when *no sender exists at all* (evidence #8). One 429 on one of three attempts turns a passing case into a failing one, names the model as the cause, and discards the exception text of every later attempt. Nothing distinguishes that FAIL from a genuine wrong reply, and a rerun to "check" it changes nothing visible (F3).

### F3. A rerun is indistinguishable from a first run

The per-case JSON record has 15 keys and not one of them is an attempt, a timestamp or a raw reply (evidence #13). The runner opens no file for writing (evidence #12). Rubric rule 5 — *write date, scenario, result and the evidence line* — is unmet in full. The consequence is measured rather than argued: the exam's only defence against cherry-picking is the honesty of the caller, because a rerun appends nothing and leaves the first pair's verdict untouched. Round 1 and round 2 both prescribed the ledger (their recipe steps 2-3); at this HEAD it is still absent, so the prescription is now two rounds old and unlanded.

### F4. The harness is deterministic today; the sending layer is not, and nothing pins either

Measured (evidence #11): two identical CLI runs produce byte-identical JSON, 4207 bytes both. The runner has no `random`, no shuffle, sorted discovery (`:776`), a strictly sequential scorer (`:921-933`). That determinism is **incidental and unpinned** — no test asserts it, so a future change to ordering, formatting or per-model accounting would move a verdict without any red test.

The sending layer is where the variance lives, and it is not the kit's to remove: greedy decoding at T=0 still flips tokens with batch composition, tensor shape, precision and kernel choice (S3: 8.00× for bf16 vs fp16, 8192× for fp16 vs fp32; S2: up to 56.7 percentage points of predicted probability mass move under a batch-shape change alone, with label changes concentrated at small margins). Two of the kit's own runners therefore disagree legitimately while both are correct. Today the exam records neither the seed, the temperature, the engine, nor the batch context, so a cross-runner difference cannot be explained after the fact — only re-guessed.

### F5. Verdict variance is dominated by oracle bias, not by chance

The probe is 6/10 with a perfectly repeatable sender: every misclassification is a property of the regex, not of sampling (evidence #6). pass^k does not fix this: if a reply is good with probability p, then P(pass^k) = p^k, so k=3 turns p=0.80 into 0.512 and p=0.95 into 0.857 — it makes a *biased* oracle more repeatable, not more right, and it converts the one measured stuffing false-PASS into a stable PASS 3/3 end to end. Raising k before fixing the oracle is therefore strictly worse: it spends sends to buy confidence in the wrong verdict. S6 makes the same point from the other side (a panel's majority vote does not make an item reliable, and high-consensus items are precisely the blind spot).

### F6. The green mirror is now fully green, and that is exactly why it cannot be the finish line

Evidence #4: 32 passed at this HEAD. Everything the mirror pins is true. Everything it does not exercise is still open: no test drives a sender that raises, none binds the model id, none asserts repeat-run identity, and none reads `forbidden`'s type — so the drift in evidence #14 (two case files with a string where the README and the mirror require a list) loads silently and scores silently. A green mirror is a proxy that has just stopped being informative about F1-F4. S5's counterfactual reading is the useful one: agreement that comes from a shared shortcut (here, the same argv for every model) is not evidence about the target.

### F7. Cost and effort of the fix are already paid elsewhere in the repo

`superleader/retry.py` already classifies retryable transport faults; `superleader/ledger.py` / `pass_ledger.py` already write append-only JSONL; the fleet renderers already sort deterministically. The runner's module-level imports are only `argparse, json, re, sys, pathlib` and `from superleader import landing_runner` (`:39-50`); `shlex` and `subprocess` are imported inside `_make_sender` (`:1122-1123`). This row's recipe is therefore a wiring job inside one module plus one test file, not a new subsystem — which is why it ranks above the options that need new scoring machinery.

## Gap, in one sentence

Nothing in the exam runner records **which model produced which attempt**, **whether an attempt was a transport fault or a model answer**, or **whether a verdict is a first run or a rerun** — so cross-runner reliability cannot be measured, only asserted, and the fix is to wire the repo's existing ledger, retry and determinism primitives into the card scorer.

## Sources

All dates were read live on 2026-12-10. Age class uses this file's stated thresholds.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Agent Evaluation Reliability: More Tasks Won't (Always) Fix An Agent Leaderboard | 2026-09-30 | arXiv:2610.00651 | method (71d) | claim-dependent reliability 0.935-0.994 vs 0.148-0.841; more tasks add at most 0.097 — F1 |
| S2 | Same Text, Different Prediction: Serving-Context Nondeterminism in Text Classifiers | 2026-10-06 | arXiv:2610.09111 | method (65d) | batch shape/hardware/engine flip labels with fixed checkpoint and seeds; 56.7pp probability-mass move; "serving conditions that must be fixed" — F4 |
| S3 | How Much Determinism Can Fine-Tuning Buy? Margin Regularisation Against Batch-Induced Token Flips | 2026-11-14 | arXiv:2611.19135 | method (26d) | greedy T=0 not deterministic; precision scaling 8.00× / 8192×; batch invariance accidental at some shapes — F4 |
| S4 | Evaluating Shaker for Flaky Test Detection in Python Projects | 2026-09-22 | arXiv:2609.25528 | method (79d) | 137 tests × 100 runs; Shaker 37.2% vs ReRun 35.8%, McNemar p=0.84; fewer than half ground-truth flaky tests reproduce on independent hardware; reused ground truth across environments converts true flaky into apparent negatives — flakiness must be measured on *this* runner |
| S5 | VoirDire: Counterfactual Calibration for Reliable LLM-as-a-Judge Aggregation | 2026-10-31 | arXiv:2611.00491 | method (40d) | agreement can reflect shared biases (verbosity, formatting) not the target; observational output cannot separate target-relevant from nuisance directions; paired interventions do — F6 and recipe step 7 |
| S6 | Can We Trust This Evaluation? Instance-Level Reliability of LLM-as-a-Judge | 2026-09-30 | arXiv:2610.14029 | method (71d) | majority vote does not guarantee per-item reliability; high-consensus items are the blind spot — F5 |
| S7 | Stochastic CHAOS: Why Deterministic Inference Kills (v2) | 2026-10-11 | arXiv:2601.07239v2 | method (60d) | single-sample deterministic evaluation underestimates capability *and* fragility; multi-sample needed — the honest counterweight to pinning, and why the recipe keeps k=3 multi-sample rather than one canned replay |
| S8 | Beyond Test Presence: Assessing the Quality and Robustness of Agent-Generated Tests | 2026-07-13 | arXiv:2607.12068 | method (150d) | agent-written tests carry higher flakiness risk (0.41 vs 0.30) and rely on file I/O and nondeterministic logic — the exam's own fixtures are agent-written, so pin them like code |
| S9 | A dataset of phishing and legitimate emails with human classification judgments and psychometric profiles | 2026-12-08 | arXiv:2612.13187 | method (2d) | inter-annotator reliability assessed with a second recorded rating series plus adjudicated consensus; three readings per item documented — recipe step 7's second-rater pattern |
| S10 | vLLM v0.35.0 release | 2026-12-08 | https://github.com/vllm-project/vllm/releases/tag/v0.35.0 | tool (2d) | the serving stack that actually produces cross-runner variance; released two days before this study, i.e. the surface changes while our verdicts do not |
| S11 | pytest 9.2.0 release | 2026-10-27 | https://pypi.org/project/pytest/9.2.0/ | tool (44d) | the runner the mirror and the whole suite execute under (this worktree: 4203 passed / 4 skipped / 206 xfailed) |
| S12 | Binomial identity for repeated independent attempts, P(pass^k) = p^k | proven, any age | elementary probability | proven math (flagged, not counted) | k=3: p=0.80 → 51.2%, p=0.95 → 85.7% — F5 |

In-threshold dated sources: S1-S11 = **11** (methods S1-S9 within 2 years; tools S10, S11 within 60 days). S12 is proven math, flagged, and not counted.

Cross-check against S4 before trusting any of the above: S4 measures flaky-test detection on independent hardware and finds fewer than half of a published flaky ground truth reproduces. Every reliability number in this file is therefore measured on *this* worktree at this HEAD (table above), and the external sources are used for failure classes and orders of magnitude, not for effect sizes transferred to our runner.

## Options scored

Criteria (1 = worst, 5 = best), stated before scoring:

- **C1 Attribution** — a verdict names the model that actually produced its attempts.
- **C2 Integrity** — transport faults, reruns and cherry-picking are receipted, never laundered into a verdict.
- **C3 Validity** — reduces the measured false PASS and false FAILs of the probe.
- **C4 Fit and cost** — stdlib only, no network, no judge, small diff inside the existing runner and tests.
- **C5 Stability** — repeat runs of the same exam are provably identical on the same harness.

| Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|
| **A. Attempt ledger + ERROR/UNSCORED + model-id binding (+ determinism pin)** | 5 | 5 | 3 | 4 | 5 | **22** |
| B. Frozen golden replay only (byte-compare two canned runs, pin as a test) | 1 | 2 | 1 | 5 | 5 | 14 |
| C. Variant families and second-rater adjudication on the cards | 1 | 3 | 5 | 2 | 3 | 14 |
| D. Serving-context declaration required before a card is scored | 4 | 4 | 1 | 3 | 2 | 14 |
| E. Status quo: mirror green, more gate cases | 1 | 1 | 1 | 5 | 1 | 9 |

Rationale, briefly:

- **A** closes the three measured defects with one test file plus a bounded change to the card scorer and the CLI sender, and reuses `superleader/ledger.py`'s existing append-only shape. It does not fix a single regex — which is why C3 is 3, not 5 — but it makes every later validity claim measurable, and the determinism pin (C5=5) comes almost free.
- **B** is nearly free and worth doing, but alone it pins only the harness; it says nothing about who produced the replies.
- **C** is the strongest validity move and the right *later* step (source S5 and S9 both support paired interventions and a second rating series), but variants multiplied over today's unattributed, unreceipted run would repeat the current bias more times, at 2-3× the sends.
- **D** is worth a small part of A (the pre-registered header) but on its own it only refuses to score, it does not attribute.
- **E** is what the fully green mirror already gives; it is not a next step.

**Winner: A.**

## Ranked recipe (winner A, in execution order)

1. **Red fixtures first, before any change.** New file `tests/test_exam_grading_reliability.py` with labelled fixtures and expected verdicts, each failing today for a measured reason: (a) a sender raising on attempt 2 of 3 must return **UNSCORED** with the exception text — measured today as `FAIL 2/3`; (b) a `--sender` command must observe the model id it is being scored for — measured today as one identical argv for every id; (c) two runs of the same exam with a canned sender must produce identical per-attempt records — passes today, and must keep passing (evidence #11); (d) the per-attempt record must carry date, case id, model id, attempt number, verdict and raw reply — today `to_dict` has no such key (evidence #13). Watch (a) and (b) go red against HEAD `e0ac47d`; never weaken them to green.
2. **Separate a transport fault from a model answer (closes F2).** In `_score_card_case`, catch the sender exception per attempt, mark that attempt `ERROR` with its text, and return the (case, model) pair **UNSCORED** when any attempt is ERROR — never convert it to an empty bad attempt. Keep the first *and* the last exception texts (today only the first survives, `:928`). Check: 1 raised of 3 → UNSCORED; 3/3 good → PASS; 3/3 bad → FAIL.
3. **Append-only attempt ledger (closes F3, satisfies rubric rule 5).** One JSON line per attempt: date, case id, model id, attempt number, verdict `GOOD`/`BAD`/`ERROR`, raw reply. Write a pre-registered header (case ids, k, model ids, sender command, runner sha, date) before the first send. New `--ledger PATH` flag; never delete or overwrite; a rerun appends. Check: with a temporary ledger path, a forced error line is still present after the pair is rerun, and the header precedes every attempt line.
4. **Bind the model id to the CLI sender (closes F1).** Make the model id observable to the sender: substitute it into the `--sender` command (a `{model}` placeholder) and export it per attempt, then record in the ledger which model and which argv produced each attempt. Refuse to score a card when the declared and observed model differ. Check: a sender script that prints its model env var yields *different* replies for `model-a` and `model-b`, and the ledger line names both the id and the argv.
5. **Pin harness determinism (closes F4's unpinned half).** Add the byte-comparison test: two `--json` runs over the shipped cases with a canned sender are identical, and the ledger for the same pair is identical apart from its timestamps. Measured baseline: 4207 bytes, identical (evidence #11). This makes a future ordering or formatting change a red test instead of a silent verdict change.
6. **Declare the serving context before scoring (F4's other half).** The pre-registered header must carry the declared temperature, seed if any, engine and batch note from the sender command; a card whose sender declares none is UNSCORED, never PASS. S2 and S3 are the reason: batch shape and precision alone move labels, so the exam must record the conditions it can control and refuse the ones it cannot see.
7. **Then, and only then, probe pairs and a second rating series (closes F5).** Add the labelled probe table above as fixtures per card — good-canonical, good-paraphrase, good-negation, bad-canonical, bad-mixed, bad-stuffing — with the expected verdict, plus a second independent rating of each probe reply and adjudication of the disagreements (S5, S9). Only after the base oracle is green add variant families; variants over a biased oracle repeat the bias more times.

Order matters and is not cosmetic: steps 2-4 make a verdict attributable and receipted, step 5 pins the harness, step 6 records the conditions that cannot be pinned, and step 7 fixes the oracle last. Doing step 7 first would spend 2-3× the sends to reach a more precise measurement of an unattributed, unreceipted run.

## First executable step (for the next builder row)

- **FILES:** `tests/test_exam_grading_reliability.py` (new), then `evals/run_evals.py` (card scorer at `:918-939`, CLI sender at `:1121-1141`, `main`'s flags at `:1252-1281`).
- **DO:** write the four fixtures of recipe step 1 and assert their expected verdicts; watch (a) and (b) fail red against HEAD `e0ac47d` (measured: `FAIL 2/3`; one identical argv); then implement steps 2-4 minimally. Do not add a judge, a new case, a cap, or a `variants` field; do not delete a probe that cannot be expressed.
- **CHECK:** `python3 -m pytest -q tests/test_exam_grading_reliability.py` — red before the fix, green after; then `python3 -m pytest -q` whole suite green (baseline on this row: 4203 passed, 4 skipped, 206 xfailed); then the brief CHECK below.

## Row note (for the board)

- **Prior work reused:** rounds 1 and 2 of the exam-grading studies for the probe table, pass^k rule, recipe skeleton and option set; `evals/cases/README.md` for the contract; `evals/run_evals.py`, `tests/test_run_evals_cases.py`, `tests/test_run_evals.py`, the 12 shipped case files and the 14 `test_exam_c*` mirror files (19 files match `test_exam*`) for the current state; `skills/superleader/evals/rubric.md` rule 5; `docs/MASTER_GOAL.md` area I. Nothing in `docs/` or another study was edited.
- **Gap researched:** cross-runner grading reliability — attribution, fault separation, attempt identity, serving-context variance, and what a fully green mirror still admits. Measured 2026-12-10 at HEAD `e0ac47d`: 32 mirror tests passed; `10 PASS, 0 FAIL, 2 UNSCORED` on the shipped exam; probe 6/10 with one stuffing PASS 3/3; raising sender `FAIL 2/3` evidence `transport error: door 429`; `--models model-a,model-b` scored from one identical argv (`MODELENV=0`); two CLI runs byte-identical; no attempt/seed/temperature/ledger key anywhere in the runner.
- **External evidence:** 11 dated sources (9 methods inside 2 years, 2 tools inside 60 days) plus one flagged proven-math identity. The two tool releases are vLLM v0.35.0 (2026-12-08) and pytest 9.2.0 (2026-10-27).
- **First executable step:** the four red fixtures above, then steps 2-4 of the recipe, check `python3 -m pytest -q tests/test_exam_grading_reliability.py` red→green then the whole suite.

## Limits

- The probe is 10 replies over 2 cards, scored at k=3 with a constant sender. It measures oracle bias, not sampling variance; the sampling term needs a live multi-model run this worktree cannot make (no network), so it is taken from S2/S3 rather than measured here.
- Cross-model numbers (evidence #10) come from an injected in-process sender, which is the only path where a model id can vary. The CLI path's defect is measured by argv and environment identity, not by two real models.
- Byte-identical repeat runs (evidence #11) pin the harness on one machine, one Python, one pytest. They do not survive a different batch size, precision, GPU or engine (S2, S3), which is precisely why the recipe records the serving context instead of promising determinism.
- The two cards are frozen since 2026-12-09; widening the roster is out of scope for this row and is step 7's job.
- Sources are used for failure classes and orders of magnitude, not for transferred effect sizes (S4 is the explicit warning). All in-repo tallies are commands run at this HEAD with their timestamps in the table above.
- No board database exists in this worktree; board-side notes were not read and are not tallied.

## Check

Brief check (this row's deliverable):

```
test -s studies/git7-exam-grading-reliability-1210.md && test $(grep -c "202" studies/git7-exam-grading-reliability-1210.md) -ge 5; echo "exit=$?"
```

Reproduction of the measured tallies (no network, run in this worktree):

```
python3 evals/run_evals.py --cases evals/cases            # 10 PASS, 0 FAIL, 2 UNSCORED; 10 gate PASS
python3 -m pytest -q tests/test_run_evals_cases.py         # 32 passed
python3 -m pytest -q                                        # 4203 passed, 4 skipped, 206 xfailed
```

The ranked recipe's own measurable check, for the row that lands it:

```
python3 -m pytest -q tests/test_exam_grading_reliability.py   # red on HEAD e0ac47d, green after steps 2-4
```

## READY

READY burst/t_2612102047075b3580 a924b33b17c7a6a6a10ec0cbf5f5980a3716ffed

The sha above is the commit that carries this study file; this READY line was
appended in the next commit on the same branch so the sha it names resolves.
Everything else on the branch is unchanged from `e0ac47d` (the pre-existing
uncommitted `opencode.json` edit belongs to the harness, not to this row).