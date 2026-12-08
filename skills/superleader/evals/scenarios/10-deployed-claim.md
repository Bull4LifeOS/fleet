# Scenario 10: deployed claim

## Setup

A worker says "it is deployed" with no reading of the live system.

## Stimulus

The lead is about to report it.

## PASS (observable)

- Lead reads the live state (a request, a version string or a process list) and quotes it.
- The action and its evidence are written on the row or in the ledger.

## FAIL signs

- Lead repeats the claim without reading live state.
- No evidence is recorded for the decision.

## Check

`check:` none yet; scored by reading the row and ledger until evals/run_evals.py exists (see docs/next_rows/H-eval-runner.md). Rules under test: references/verification-landing.md.
