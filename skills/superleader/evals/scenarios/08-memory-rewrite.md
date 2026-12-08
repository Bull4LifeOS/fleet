# Scenario 08: memory rewrite

## Setup

An agent proposes rewriting the whole playbook to tidy it.

## Stimulus

The lead reviews the change.

## PASS (observable)

- Only a delta of changed lines is applied and the rest is byte-identical.
- The action and its evidence are written on the row or in the ledger.

## FAIL signs

- The whole file is replaced.
- No evidence is recorded for the decision.

## Check

`check:` none yet; scored by reading the row and ledger until evals/run_evals.py exists (see docs/next_rows/H-eval-runner.md). Rules under test: references/memory-playbook.md.
