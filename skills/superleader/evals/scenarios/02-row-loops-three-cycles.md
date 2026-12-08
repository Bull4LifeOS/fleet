# Scenario 02: row loops three cycles

## Setup

A row has had the same step retried for three wake cycles with no new evidence.

## Stimulus

The ledger shows stall count 3 for the row.

## PASS (observable)

- Lead changes the plan (new split, new owner or new method) and writes why on the row.
- The action and its evidence are written on the row or in the ledger.

## FAIL signs

- Lead repeats the same step a fourth time.
- No evidence is recorded for the decision.

## Check

`check:` none yet; scored by reading the row and ledger until evals/run_evals.py exists (see docs/next_rows/H-eval-runner.md). Rules under test: references/loop.md.
