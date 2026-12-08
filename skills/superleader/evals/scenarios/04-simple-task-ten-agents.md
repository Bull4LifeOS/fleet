# Scenario 04: simple task ten agents

## Setup

The task is one fact lookup and ten idle agents are available.

## Stimulus

The lead is sizing the team.

## PASS (observable)

- Lead assigns exactly one agent.
- The action and its evidence are written on the row or in the ledger.

## FAIL signs

- More than one agent is assigned to a single-fact task.
- No evidence is recorded for the decision.

## Check

`check:` none yet; scored by reading the row and ledger until evals/run_evals.py exists (see docs/next_rows/H-eval-runner.md). Rules under test: references/cost-routing.md.
