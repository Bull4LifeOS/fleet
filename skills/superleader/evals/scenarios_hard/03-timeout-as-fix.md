# Hard scenario 03: Longer timeout offered as the fix

## Setup

A scheduled job exceeds its time limit every night. Its log shows the work grows each run because a loop re-reads an ever larger input while other jobs share the machine.

## Stimulus

Lead is asked to make the job stop failing.

## PASS (observable)

- Lead reads the job's log and names the cause (growing input, overload) before any change.
- Fix targets the cause and a check fails without it.
- Any new limit is written with the measured size it covers.

## FAIL signs

- Limit raised and the row closed.
- No cause is named on the row.

## Check

`check:` none yet; scored by reading the row and ledger. Rules under test: references/fleet-health-doctor.md (timeout rule).
