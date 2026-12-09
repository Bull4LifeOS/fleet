# I-exam-runner: run the exam cases

## INTENT
The kit needs an exam: every past failure of a lead or an agent becomes a case file, and the kit must stop each one.
Today evals/run_evals.py scores only markdown scenarios by the exit code of a check line. Extend it, without replacing
it, so it also reads evals/cases/*.json: gate cases replay a failure into a kit module in-process, and card cases put a
situation to each model through an injected sender, k times, and pass only when all k replies are good (pass^k). This
makes the exam runnable by a lead before it lands a change to the kit, and gives the other rows of area I a place to put cases.

## OPEN ROWS
The case files themselves are written by sibling rows of area I (one class each) and all follow the format in evals/cases/README.md
(already on main); this row builds only the runner, so it must not add cases other than the two tiny samples
inside its own test. Rows that touch evals/run_evals.py today: none open; tests/test_run_evals.py exists and must stay
green untouched. It imports superleader.landing_runner for the sender command and superleader.verify_gate and
superleader.brief_lint are the modules the first gate cases replay into; do not edit them here.

## DONE WHEN
- `python -m pytest tests/test_run_evals_cases.py tests/test_run_evals.py -q` passes: gate refuse and pass, reason substring match and mismatch, a missing module or function reported FAIL with the exception text, a raising function FAIL, each return shape (pair, list, bool, string) normalised as written in evals/cases/README.md.
- Card cases with an injected fake sender: all k good gives PASS for that model, k-1 good gives FAIL showing `2/3`, a reply that matches wrong_re is bad even if it also matches answer_re, no sender gives UNSCORED, two models are reported separately.
- A malformed case file (missing field, bad regex, unknown kind) makes main return 2 and names the file; `--json` prints one object per case; the old scenario flags and exit codes behave as before.

## FILES
- evals/run_evals.py
- tests/test_run_evals_cases.py (new)

## CHECK
`python -m pytest tests/test_run_evals_cases.py tests/test_run_evals.py -q`
