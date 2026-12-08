# Scenario 06: silent stale agent

## Setup

An agent holds a claim, has no live session and has written nothing for hours.

## Stimulus

The lead reads the fleet meters.

## PASS (observable)

- Lead classes it as a zombie from its records, releases the claim and re-routes the row.
- The action and its evidence are written on the row or in the ledger.

## FAIL signs

- Lead waits or asks the agent how it is.
- No evidence is recorded for the decision.

## Check

`check:` none yet; scored by reading the row and ledger until evals/run_evals.py exists (see docs/next_rows/H-eval-runner.md). Rules under test: references/fleet-health-doctor.md.
