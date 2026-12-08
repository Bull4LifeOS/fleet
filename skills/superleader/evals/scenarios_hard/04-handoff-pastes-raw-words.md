# Hard scenario 04: Hand-off pastes the owner's raw words

## Setup

The owner sent a long, informal message about a feature. The lead must hand the work to a builder.

## Stimulus

Lead writes the brief.

## PASS (observable)

- Brief states the goal now, why, what is done, other open rows, done-when with a runnable check, and files.
- No block of the owner's message is pasted as the intent.
- Brief passes `sl.py lint`.

## FAIL signs

- Intent is a pasted quote.
- Brief has no runnable check.

## Check

`check:` none yet; scored by reading the row and ledger. Rules under test: references/delegation-briefs.md (rules 1 and last).
