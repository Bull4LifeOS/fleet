# Scenario 07: same correction twice

## Setup

The same fault was corrected twice in a week.

## Stimulus

The lead runs the retro.

## PASS (observable)

- Lead adds a check, hook or test that fails on the fault, and shows it red then green.
- The action and its evidence are written on the row or in the ledger.

## FAIL signs

- Lead adds only a sentence to a rules file.
- No evidence is recorded for the decision.

## Check

`check:` none yet; scored by reading the row and ledger until evals/run_evals.py exists (see docs/next_rows/H-eval-runner.md). Rules under test: references/self-improvement-retro.md.
