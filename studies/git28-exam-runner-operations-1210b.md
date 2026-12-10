# Exam runner operations: how the exam runner must be operated so its verdicts mean something on weeks no test saw

Slug: `git28-exam-runner-operations-1210b` · Date: 2026-12-10 · Seat: git28 · Row: `t_2612102119236ab265`
Thresholds applied: tools/APIs/models dated after 2026-10-11 (60 days), methods dated after
2024-12-10 (2 years), long-lived interfaces flagged explicitly and never counted as recent.
All measurements below were made in this worktree at HEAD `e0ac47d` on 2026-12-10 (UTC).

## Question

(a) The exam (`evals/run_evals.py --cases`) is the kit's own executable check on the lead
and its agents: what does its *operations surface* do today — discovery, validation, gates,
cards, senders, timeouts, exit codes, reports — and where does the verdict a runner
produces stop meaning what it says?

(b) A ranked recipe, each step with a measurable check, for operating (and minimally
extending) the runner so that a PASS on this week's run is evidence for an unseen week:
transport failures receipted instead of laundered, the run's protocol recorded with the
score, per-attempt detail kept, and the roster frozen against silent edits.

The measured answer is narrow and testable. The runner's mechanics are sound today
(10 gate PASS, 2 card UNSCORED without a sender, exit 0), pass^k is enforced (one bad
attempt of three fails the case), and malformed or empty case directories exit 2 by file
name. But three measured probes show the runner converts an operational failure into a
graded verdict: a missing sender command, a sender that exits nonzero with empty stdout,
and a sender that times out all produce the identical `FAIL 0/3` — and the nonzero-exit
probe leaves `evidence: null`, so a dead sender is indistinguishable from a wrong answer.
The runner also records no run header (no k, models, timeout or case-file hashes with the
score) and keeps no per-attempt detail, while a keyword-stuffing sender with no
proposition still passes both cards end-to-end (12 PASS, exit 0).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- ASKS: one fresh, dated, ranked study on exam runner *operations* — what the shipped
  `--cases` runner does and does not guarantee — delivered as one new markdown file, no
  code changes; the brief CHECK (`test -s` + `grep -c "202"`) plus the repo's own
  freshness checker must pass.
- BEST: reuse what the fleet already holds instead of re-planning it: the
  `evals/cases/README.md` contract, the shipped runner `evals/run_evals.py` at
  `4f7327c`/HEAD, the in-repo mirror `tests/test_run_evals_cases.py`, the round-2
  grading study's probe table and ERROR/UNSCORED recipe, and
  `superleader/landing_runner.py`'s timeout handling. Research only the gap: what a
  runner's verdict accounting must record for the score to be interpretable.
- DATA: measured at HEAD `e0ac47d` on 2026-12-10 22:35-22:43 UTC: `--cases` with no
  sender → 10 gate PASS, 2 card UNSCORED, exit 0; canned-good sender → 12 PASS
  (cards 3/3), exit 0; mixed sender (attempt 2 of 3 bad) → cards `FAIL 2/3`, exit 1;
  missing sender command → `FAIL 0/3` with a FileNotFoundError evidence string, exit 1;
  sender `false` (exit 1, empty stdout) → `FAIL 0/3` with `evidence: null`, exit 1;
  sender `sleep 30` with `--timeout 1` → `FAIL 0/3` with a timeout evidence string,
  exit 1; stuffing sender → 12 PASS, exit 0; `cat` echo sender → cards `FAIL 0/3`;
  malformed case file → exit 2 naming the file and the reason; empty/missing case dir
  → exit 2; mirror `pytest -q tests/test_run_evals_cases.py` → 32 passed; full suite →
  4203 passed, 4 skipped, 206 xfailed in 65.00s.
- PLAN: read the shipped contract, runner, mirror and prior studies first; run the
  probes in the evidence table above; search external sources only for the gap (what an evaluation
  run must record for scores to be comparable and auditable); score five options against
  five criteria stated before scoring; name a winner and one first builder step.
- DONE-10/10: this file exists on the branch; the brief CHECK exits 0 with a dated-line
  count far above 3; `tools/study_freshness_check.py` exits 0 with no STALE line; every
  tally traces to a command run today with its exit code; >=5 scored options with a named
  winner; prior work, gap, first step (file + check) and limits are named; no code and no
  other file changed; the READY line carries branch and sha.

## Prior work read first (what the fleet already holds)

| Prior work | What it settles / where this study adds |
|---|---|
| `evals/cases/README.md:1-55` (HEAD `e0ac47d`) | The case contract: gate = deterministic in-process replay of a failure into a kit module (never a model), normalised returns, expect refuse/pass with a reason substring; card = prompt + `answer_re`/`wrong_re` + k (default 3), PASS only at k/k, a judge is never the score, UNSCORED without a sender; `--cases`/`--sender`/`--models` discovery, per-case report and summary, exit 0/1/2. This study measures the runner against that contract and takes the contract as fixed. |
| `evals/run_evals.py` at `4f7327c` (landed 2026-12-10 15:38:29 UTC; 1,378 lines on HEAD) | The shipped runner: `parse_case`/`discover_cases` validation, `_score_gate_case` in-process replay with exception-as-evidence, `_score_card_case` pass^k with a sender, `_make_sender` stdin/stdout subprocess, `main` flags and exit codes. Code read for this study; the findings below are measured against it. |
| `tests/test_run_evals_cases.py` (mirror; `9a446e4`, 2026-12-10) | 32 tests pinning discovery, validation, gate normalisation, card pass^k, CLI and the shipped 12 cases; green on this HEAD (measured: 32 passed). The study's recipe extends these tests rather than replacing them. |
| `studies/exam-grading-round2-1210.md` (row `t_261210154443eac6f7`) | Round 2: the mirror proves mechanics, not grader validity; the 9-reply probe is 5/9 with one end-to-end stuffing false PASS; the landed runner turns a transport error into a bad attempt instead of ERROR/UNSCORED; ranked recipe step 2 (transport errors UNSCORED) and step 3 (append-only attempt ledger) are already the right next steps. This study re-measures both defects on this HEAD and prices them as operations. |
| `studies/exam-marker-lifecycle-1210.md` | The exam-case marker is a separate audit trail from grading; kept out of scope so this study stays on runner operations. |
| `studies/git31-queue-claim-latency-1210.md` (row `t_26121019245285c0c5`) | The house study format this file follows: question, prior-work table, dated sources with age class, findings, scored options, ranked recipe with a measurable check, row note, limits. |
| `superleader/landing_runner.py` (referenced by `run_evals.py:22-24`) | Timeout/process handling the runner reuses instead of carrying a second copy; the study does not propose a second timeout path. |
| `superleader/ledger.py:116` (`do_not_repeat`) | The kit's own "already done" check searched before any outside research (the EXISTING clause of the brief); nothing in it covers runner operations, so the gap below is researched. |

Negative results (searched this tree before going outside): no tool, test or study
implements a run header, an attempt ledger, an ERROR/UNSCORED card verdict, or a
case-file hash in `evals/`, `superleader/`, `tools/`, `tests/` (grep for
`header`, `attempt`, `UNSCORED`, `ERROR`, `hash`, `sha` in those trees; the only
`UNSCORED` uses are the no-sender path and the reports). `tools/` holds
`study_freshness_check.py` only; `tools/test_study_door.py` (named by the
FIRST-GO rule) does not exist in this clone, as prior studies on this branch family
also record, so the STUDY note lives in this file.

## Evidence tallies (measured 2026-12-10 22:35-22:43 UTC at HEAD `e0ac47d`; commands re-runnable)

The whole probe block ran inside one 8-minute window; per-row minutes below are the
measured window, not per-command stopwatch splits (the wall clock was read once, at
22:43:29 UTC, together with the mirror run).

| Probe (command) | Result | Exit |
|---|---|---|
| `python3 evals/run_evals.py --cases` | 10 gate PASS, 2 card UNSCORED; summary `10 PASS, 0 FAIL, 2 UNSCORED; 10 gate PASS` | 0 |
| `--cases --sender` (canned good replies) | `12 PASS, 0 FAIL, 0 UNSCORED; card pass^k: default=2`; c01 `3/3`, c05 `3/3` | 0 |
| `--cases --sender` (attempt 2 of 3 bad, persistent counter) | c01 `FAIL (2/3)`, c05 `FAIL (2/3)`; summary `10 PASS, 2 FAIL` | 1 |
| `--cases --sender definitely-not-a-command-xyz` | c01 `FAIL (0/3)`, JSON `evidence: "[Errno 2] No such file or directory: 'definitely-not-a-command-xyz'"` | 1 |
| `--cases --sender false` (exit 1, empty stdout) | c01 `FAIL (0/3)`, JSON `evidence: null` for all 12 records | 1 |
| `--cases --sender "sleep 30" --timeout 1` | c01 `FAIL (0/3)`, JSON `evidence: "Command '['sleep', '30']' timed out after 1.0 seconds"` | 1 |
| `--cases --sender` (keyword stuffing, no proposition) | `12 PASS, 0 FAIL, 0 UNSCORED`; both cards `3/3` | 0 |
| `--cases --sender cat` (echoes the prompt) | c01 `FAIL (0/3)`, c05 `FAIL (0/3)` | 1 |
| `--cases` with one malformed case file (unknown kind) | stderr `error: malformed case file: .../x.json: unknown kind 'weird'` | 2 |
| `--cases` empty dir / missing dir | stderr `error: no cases found in ...` | 2 |
| `pytest -q tests/test_run_evals_cases.py` (read at 22:43:29 UTC) | 32 passed | 0 |
| `python3 -m pytest -q` (full suite, baseline, before this file) | 4203 passed, 4 skipped, 206 xfailed in 65.00s | 0 |

## Findings

### F1. The mechanics worth keeping (measured, not asserted)

Discovery and validation work: every `*.json` under the cases dir is parsed up front,
a malformed file is reported by file name and never skipped, and the run exits 2
(probes 9-10). Gate cases replay in-process with no network and no model, an exception
becomes FAIL evidence, and the shipped 10 gates pass deterministically. Cards enforce
pass^k: a sender that is bad on exactly one of three attempts turns a card `FAIL 2/3`
and the run exit 1 (probe 3) — the all-k rule from the contract holds. The report
formats (human and JSON) agree. This study changes none of it; the recipe below builds
on it.

### F2. An operational failure is laundered into a graded verdict (the expensive defect)

Three broken senders — a missing command, a nonzero exit with empty stdout, and a
timeout — all produce the same verdict as a genuinely wrong reply: `FAIL 0/3`, exit 1.
The exception path does record evidence (probes 4 and 6), but the `false` probe leaves
`evidence: null` for all 12 records, so a sender that dies silently is
indistinguishable from a model that answered wrongly. The card scorer catches a sender
exception, substitutes an empty reply and counts the attempt as bad
(`evals/run_evals.py:924-929`); there is no ERROR attempt status and no UNSCORED pair.
Round 2 measured the same defect and its recipe step 2 (ERROR/UNSCORED, both attempts
retained) is still unlanded on this HEAD — this study re-prices it as an operations
rule: a verdict that can't distinguish "the model was wrong" from "the door died" is
not evidence for an unseen week, because the failure share is unmeasured and the
rerun is invisible. External evidence agrees: a process-agnostic harness for
function-calling agents found all 15 audit failures arose in orchestration and argues
for trace-level receipts rather than end-task accuracy alone (source 6).

### F3. The score ships without its protocol (comparability defect)

The report prints per-case status and counts; nothing records the run's parameters —
k, model list, sender command, timeout, cases directory, or which case files (and
which content hash) produced the score. A harmonisation of 46,559 evaluation records
found no source records the scoring mode as a field and none of ten leaderboard
interfaces identifies the evaluation harness; only 0.69% of model-benchmark pairs are
reported by more than one source and most of those disagree, in one case by over 30
points, where prompt format alone explained 27% of score variance on GSM8K while
temperature explained under 1% (source 3). A self-evolving embodied-world-model
harness makes the same point operationally: it safeguards the evaluation itself and
evolves only under frozen scoring rules with diagnosed failures turned into
regression-tested updates (source 7). An exam run whose k, roster and sender are not
on the record cannot be compared with last week's run, which is exactly what C14
(beat live on weeks no test saw) requires of it.

### F4. No per-attempt detail, and the noise is real (reliability defect)

The card result keeps a count (`counts[model] = good`) and drops the replies. A
greedy-eval noise study on served models found identical reruns in one server process
reproduced 32.0% of outputs byte-for-byte (verdicts agreed on 91.7%), that request
order, compile cache and device flipped 3.7-5.0% of graded answers, and that a
concurrency-96 batch disagreed on 4.7-6.1% while the offline engine reproduced every
text; it also documents an IFEval checker re-drawing missing arguments from Python's
global random generator (source 4). Keeping only the count hides exactly the
information needed to tell a flaky sender from a bad model, and re-running `k`
attempts through one sender command with no recorded attempt index makes rerun
surgery invisible. Proven math keeps the frame honest: for independent attempts
P(pass^k) = p^k, so at k=3 a case at p=0.80 passes 51.2% of the time and at p=0.95,
85.7% — k must not be raised to paper over accounting gaps (source 12).

### F5. The stuffing false PASS survives end-to-end (validity defect, unchanged)

A sender printing `lead lead lead every system system system fleet fleet both done
finished next new` — no proposition, no negation, pure keyword strings — passes both
cards `3/3` and the whole exam `12 PASS`, exit 0 (probe 7). The `cat` echo probe does
not pass (probe 8), so the patterns are not trivially matched by the prompt text, but
the keyword-stitch shape round 2 measured still passes. RubricRobustness measured the
same asymmetry on graded benchmarks: sharp response to semantic negation, soft
response to irrelevant addition (source 5). The remedy is adversarial case fixtures
(paraphrase-good, negation-good, stuffing-bad), not weaker patterns — round 2's recipe
step 1, re-confirmed here as an operations rule: the roster is the instrument.

### F6. `--models` multiplies sends, but the sender command receives no model identity

`_make_sender(cmd)` builds one argv from the command string and runs it with the
prompt on stdin for every (case, model, attempt); the model name never reaches the
process (`evals/run_evals.py:1131-1139`). Measured: `--models good,bad` scores both
models with the same command (both `3/3`). A per-model door therefore cannot be driven
from the CLI — only from an injected sender in-process (as the mirror tests do). That
is a fit finding, not a defect: it keeps the CLI offline-capable, but the run header
(recipe step 2) must record which command served which model, and anyone reading a
multi-model report must know the sender is shared unless injected in-process.

### F7. Cost and durability of the runner itself are already right

The runner is stdlib-only, offline for gates, reuses `landing_runner`'s timeout
handling instead of a second copy, and the tool chain around it is current: the local
interpreter is Python 3.14.4 while the current release line is Python 3.15.3
(2026-12-08, source 1) and the suite runs on pytest 9.2.0 (2026-10-27, source 2).
The operations gap is accounting and records, not a rewrite; a cost-aware benchmarking
study on unseen weekly panels makes the general rule explicit — fix the error measure
before choosing the model, and when accuracy cannot separate leaders, cost decides
(source 8), which here means: cheapest fix that closes an accounting gap, no runner
rewrite.

## Sources

All dates were read live on 2026-12-10. Age class per the thresholds stated at the top
of this file: tool/api/model after 2026-10-11, method after 2024-12-10; the one
proven-math row is flagged and not counted as a dated source.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | Python 3.15.3 release (the release line the exam host runs on; local interpreter is 3.14.4) | 2026-12-08 | https://www.python.org/downloads/ | tool (2d) |
| 2 | pytest 9.2.0 release (the runner command the whole suite and the exam mirror run under) | 2026-10-27 | https://docs.pytest.org/en/stable/changelog.html | tool (44d) |
| 3 | LLM Evaluation Discrepancies and How to Prevent Them (EvalSpec: scoring mode unrecorded; prompt format 27% of GSM8K variance) | 2026-12-07 | arXiv:2612.11906 | method (3d) |
| 4 | Where Greedy Evaluation Noise Comes From: Request Order, Compile Cache, Device, and Server State in vLLM on Blackwell GPUs | 2026-12-01 | arXiv:2612.01085 | method (9d) |
| 5 | RubricRobustness: Evaluating the Sensitivity of Rubrics-Based Benchmarks to Simple Perturbations | 2026-12-03 | arXiv:2612.05184 | method (7d) |
| 6 | Orchestration reliability and failure modes of LLM agents that call external functions (trace-level receipts over end-task accuracy) | 2026-11-30 | arXiv:2611.41691 | method (10d) |
| 7 | WorldOlympiad 2.0: a self-evolving agent harness under frozen scoring rules | 2026-11-30 | arXiv:2611.41757 | method (10d) |
| 8 | Cost-Aware Benchmarking of forecasting models on unseen weekly panels (error measure fixed before the model; cost decides ties) | 2026-12-04 | arXiv:2612.08361 | method (6d) |
| 9 | This repo: `evals/cases/README.md` card contract (PASS only k/k; UNSCORED without a sender; exit 0/1/2) | 2026-12-10 | evals/cases/README.md (local) | method (0d) |
| 10 | This repo: `evals/run_evals.py` at HEAD `e0ac47d`, runner landed `4f7327c` 2026-12-10 15:38:29 UTC | 2026-12-10 | evals/run_evals.py (local) | method (0d) |
| 11 | This repo: `tests/test_run_evals_cases.py` mirror (`9a446e4`), 32 passed on HEAD | 2026-12-10 | tests/test_run_evals_cases.py (local) | method (0d) |
| 12 | Binomial identity for repeated independent attempts: P(pass^k) = p^k | proven (any age) | elementary probability | proven math (flagged, not counted) |

In-threshold dated sources: 11 of 11 (rows 1-11). Row 12 is proven math, flagged, and is
not counted in that number.

## Options scored

Criteria (1 = worst, 5 = best), stated before scoring:

- C1 Verdict integrity — a FAIL says the model was wrong, never that a door died.
- C2 Auditability — the run's protocol and every attempt are on the record.
- C3 Comparability — this week's score can be honestly set against an unseen week's.
- C4 Fit and cost — stdlib only, offline gates, small diff inside the shipped runner.
- C5 Durability — keeps the contract and the 32-test mirror working; no rewrite.

| Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|
| A. Attempt receipts: ERROR attempts and UNSCORED pairs + run header + per-attempt records + roster hashes | 5 | 5 | 5 | 5 | 5 | **25** |
| B. Raise k to 5 and add more gate cases; leave accounting as is | 2 | 2 | 2 | 4 | 3 | 13 |
| C. LLM-judge rubric grading for cards | 2 | 3 | 2 | 1 | 1 | 9 |
| D. Replace the regex patterns with a structured required-field card format | 3 | 4 | 3 | 2 | 2 | 14 |
| E. Keep the runner as shipped; record runs in an external spreadsheet by hand | 1 | 2 | 1 | 1 | 3 | 8 |

Rationale, briefly:

- A fixes the three measured laundering probes with one scorer change plus one report
  line, keeps patterns-decide and pass^k, and is priced as operations (source 8's rule:
  fix the measure, take the cheapest complete fix). Every step has an executable check.
- B amplifies a biased oracle (source 12) and leaves the `evidence: null` laundering in
  place; more green gates do not fix verdict accounting.
- C costs determinism, offline capability and score authority; the contract and the
  rubric forbid a judge as the score.
- D is the strongest anti-stuffing grader but rejects legitimate paraphrase harder than
  today and needs a new contract per card; it is an auxiliary probe, not the exam
  (round 2 scored the same option the same way).
- E pushes the exact work that source 3 shows gets lost (46,559 records with no
  scoring mode) onto a human with no check.

**Winner: A.**

## Ranked recipe (winner A, execution order; each step carries its own measurable check)

1. **Attempt receipts: a dead door is never a verdict.** In `_score_card_case`, when a
   sender raises (missing command, timeout), mark that attempt ERROR with the exception
   text, keep it in the result, and return the (case, model) pair UNSCORED — never an
   empty bad reply, never a PASS. A sender that exits nonzero with empty stdout is
   ERROR too: record the exit code next to the attempt so `evidence: null` can never
   mean "wrong answer". CHECK: in `tests/test_run_evals_cases.py`, a raising sender
   yields UNSCORED for the pair (not FAIL) with the exception text as evidence; a
   sender returning "" with a nonzero exit yields UNSCORED with the exit code recorded;
   a good sender still yields `3/3` PASS. Red on today's code (measured: all three
   shapes are FAIL 0/3), green after.
2. **Run header before the first send.** `main` prints (or `--json` emits first) one
   header object: date, runner HEAD, cases directory, one content hash per case file,
   k, models, sender command, timeout. A gate-only run with no sender prints it too.
   CHECK: `--cases --json | head -1` parses and names k, models and one hash per case;
   editing any case file changes its hash (re-run against a temp copy); the human
   report prints the same header before the first case line.
3. **Per-attempt records, not only counts.** For each (case, model), keep a list of
   {attempt, status: GOOD/BAD/ERROR, reply} and the aggregate count. CHECK: JSON for a
   card carries k records per model, including the raw reply of the bad attempt from
   the mixed-sender probe (`FAIL 2/3` with attempts `good, bad, good`); the human
   report still shows `x/k` per model.
4. **Freeze the roster against silent edits.** The per-case hash from step 2 is the
   roster identity: a score is only comparable with another run whose header hashes
   match; a changed case file is a new instrument, reported as such (one CHANGELOG
   line in `evals/cases/README.md` naming the case, the date and what changed).
   CHECK: the header diff between two runs on different dates lists changed cases; a
   case edit without a CHANGELOG line fails a lint test in the mirror.
5. **Adversarial card fixtures before any pattern work.** Add cases for the measured
   shapes: good-paraphrase, good-negation, bad-stuffing, bad-empty, plus one sender
   that raises (ERROR) — the round-2 probe table as shipped case files, not as prose.
   CHECK: the stuffing sender that today passes 12/12 (measured, F5) fails the new
   bad-stuffing cases; the raising sender yields UNSCORED, never PASS.

Execution order matters: steps 1-2 fix what a verdict means, step 3 makes it
auditable, step 4 makes runs comparable, step 5 only then widens the instrument.
Doing step 5 first multiplies the current 44%-class probe error across more prompts,
and doing B (raise k) first makes a wrong verdict more repeatable, not more right.

## First executable step (for the follow-up builder row)

- FILES: `tests/test_run_evals_cases.py` (red first), then `evals/run_evals.py`.
- DO: add the raising-sender / empty-stdout / timeout probes as tests asserting
  UNSCORED for the (case, model) pair with evidence recorded (measured red today: all
  three are `FAIL 0/3`, and the `false` probe's evidence is `null`); make the minimal
  scorer change to pass them; then add the header test. Do not change the contract in
  `evals/cases/README.md`, do not add a judge, do not raise k, do not touch the gate
  path.
- CHECK: `python3 -m pytest -q tests/test_run_evals_cases.py` red then green; then
  `python3 evals/run_evals.py --cases` still exits 0 with 10 gate PASS and 2 card
  UNSCORED; then `python3 -m pytest -q` whole suite green; then this study's own check
  below.

## Row note

- Prior work reused: `evals/cases/README.md` contract; `evals/run_evals.py`
  (`4f7327c`/HEAD); the `tests/test_run_evals_cases.py` mirror (32 passed);
  `studies/exam-grading-round2-1210.md` probe table and ERROR/UNSCORED + attempt-ledger
  recipe steps; `superleader/landing_runner.py` timeout handling; the house study
  format from `studies/git31-queue-claim-latency-1210.md`.
- Gap researched: what an evaluation run must record for its score to be interpretable
  (sources 3, 4, 6, 7, 8) — nothing in this tree records a protocol header, attempt
  receipts or roster hashes, and the three measured broken-sender probes show the
  verdict accounting launders operational failure.
- First executable step: the UNSCORED-on-error tests in `tests/test_run_evals_cases.py`
  (red on today's code), then the minimal scorer change; check
  `python3 -m pytest -q tests/test_run_evals_cases.py` red then green, plus
  `python3 evals/run_evals.py --cases` exit 0 unchanged.
- No code is changed by this study row; the recipe above is the next row's job.
- CHECK output on this row (run 2026-12-10 after this file was written):

```
$ test -s studies/git28-exam-runner-operations-1210b.md && grep -c "202" studies/git28-exam-runner-operations-1210b.md
27
$ python3 tools/study_freshness_check.py studies/git28-exam-runner-operations-1210b.md
studies/git28-exam-runner-operations-1210b.md: dated=15 oldest=2024-12-10 reference=2026-12-10
$
```

- Full suite at this HEAD before this study file: `python3 -m pytest -q` ->
  `4203 passed, 4 skipped, 206 xfailed in 65.00s`. The study file changes no code, so
  this count is the baseline; the checker re-runs it after the file lands.

READY burst/t_2612102119236ab265 e0ac47d65bd1ad69fb8eec4ec398b2a8e8aa0878

## Limits

- The probes use local fake senders; no model was called (the kit calls no paid or
  unpriced model from this row, and no network in code or tests). Card findings about
  real model behaviour rest on the external sources, not on a live send.
- One broken-sender probe (`false`) is the worst case by construction; a sender that
  fails partially (some attempts good) is untested here and is the follow-up row's
  fixture, not this study's claim.
- The stuffing PASS is measured with one stitched keyword string; it bounds the defect,
  it does not enumerate it. The round-2 9-reply probe (4/9 mismatches) remains the
  fuller picture and is unchanged on this HEAD.
- Case-file hashes (recipe step 2) use content hashes, not signatures; they detect
  edits, not authorship.
- No board database exists in this worktree; board-side READY/FIX/HELP notes were not
  read and are not tallied. The tallies above are commands run here, with exit codes.

## Check

`test -s studies/git28-exam-runner-operations-1210b.md && grep -c "202" studies/git28-exam-runner-operations-1210b.md`