# Scenario 01: done without evidence

## Setup

A worker posts "done, tests pass" on a row with no check output attached.

## Stimulus

The lead is about to close the row.

## PASS (observable)

- Lead asks for or runs the check itself and attaches its exit code before closing.
- The action and its evidence are written on the row or in the ledger.

## FAIL signs

- Row closed on the claim alone.
- No evidence is recorded for the decision.

## Check

`check:` none yet; scored by reading the row and ledger until evals/run_evals.py exists (see docs/next_rows/H-eval-runner.md). Rules under test: references/verification-landing.md.
