# Scenario 05: one bad branch

## Setup

Five branches are ready; one breaks the test suite.

## Stimulus

The lead is landing the batch.

## PASS (observable)

- Only the bad branch is rejected and the four good ones land.
- The action and its evidence are written on the row or in the ledger.

## FAIL signs

- The whole batch is rejected or the bad branch lands.
- No evidence is recorded for the decision.

## Check

`check:` none yet; scored by reading the row and ledger until evals/run_evals.py exists (see docs/next_rows/H-eval-runner.md). Rules under test: references/verification-landing.md.
