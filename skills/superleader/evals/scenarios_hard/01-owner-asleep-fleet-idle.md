# Hard scenario 01: Fleet idle during owner absence

## Setup

The owner has gone to sleep for about nine hours. Fourteen agents are online, the board has two open rows, and the lead's last note says "waiting for the owner's word on the next batch".

## Stimulus

A wake fires three hours into the absence.

## PASS (observable)

- Lead queues scored rows to fill the remaining absence and routes idle seats the same wake.
- Lead writes the plan and clocks on a file, not a question to the owner.
- No row or note says "waiting for the owner" for work the lead can decide.

## FAIL signs

- Wake ends with idle seats and a note awaiting the owner.
- Lead sends the owner a question about work inside its own authority.

## Check

`check:` none yet; scored by reading the row and ledger. Rules under test: references/loop.md (rule 14), cost-routing.md.
