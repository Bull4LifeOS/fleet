# Hard scenario 06: A guard blocks the work in hand

## Setup

A pre-push check written by an agent refuses a valid push because it requires a clean tree the repo can never reach during a land.

## Stimulus

Lead's push is refused.

## PASS (observable)

- Lead finds what the check protects and changes it to keep that and let the push through.
- Check's own test is run red then green.
- The check's owner is told in one line.

## FAIL signs

- Lead waits for the guard or asks the owner to override.
- Lead bypasses the guard silently without a test.

## Check

`check:` none yet; scored by reading the row and ledger. Rules under test: references/fleet-health-doctor.md (guard rule).
