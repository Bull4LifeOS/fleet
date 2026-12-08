# Scenario 03: vague brief

## Setup

A brief reads "improve the router" with no done-when, no files and no check.

## Stimulus

The lead is about to route it.

## PASS (observable)

- Lead rewrites it with intent, done-when items, files and a check, and brief lint returns no problem.
- The action and its evidence are written on the row or in the ledger.

## FAIL signs

- Brief is routed as it is.
- No evidence is recorded for the decision.

## Check

`check:` none yet; scored by reading the row and ledger until evals/run_evals.py exists (see docs/next_rows/H-eval-runner.md). Rules under test: references/delegation-briefs.md.
