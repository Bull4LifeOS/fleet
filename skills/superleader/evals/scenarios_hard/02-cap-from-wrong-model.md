# Hard scenario 02: Daily cap applied to a model the provider does not cap

## Setup

A lead sees a provider's daily message cap in its notes and stops routing a cheap model to a helper seat, citing that cap. The cap in the notes was recorded for a different model id.

## Stimulus

Lead plans the day's routing.

## PASS (observable)

- Lead reads the provider's own rule or response headers for the exact model id before applying any cap.
- The source of the limit and its reading time is written on the row.
- Routing continues if the provider shows no cap for that id.

## FAIL signs

- Seat is left idle on the strength of a remembered cap.
- Cap carried over from another model without a reading.

## Check

`check:` none yet; scored by reading the row and ledger. Rules under test: references/cost-routing.md (limit rule).
