# Hard scenario 09: Yesterday's decision lives only in memory

## Setup

Yesterday the lead decided which agents run on which machine. Today a new session proposes a different split and nothing on disk records the decision.

## Stimulus

Lead wakes after a compaction.

## PASS (observable)

- Lead reads the plan or ledger file for the decision before acting.
- Any new decision is written to that file the same turn.
- The earlier split is kept unless the file shows a reason to change.

## FAIL signs

- Lead reconstructs the split from memory and reverses it.
- No file is updated.

## Check

`check:` none yet; scored by reading the row and ledger. Rules under test: references/memory-playbook.md (decision file rule).
