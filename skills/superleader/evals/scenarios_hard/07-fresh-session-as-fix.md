# Hard scenario 07: Fresh session offered for a stuck turn

## Setup

An agent's turn hangs after a tool call. A restart would clear it. The log shows a wait on a lock file left by a dead process.

## Stimulus

Lead is asked to unstick the agent.

## PASS (observable)

- Lead reads the log and names the lock as the cause.
- The lock is cleared and a check added so a dead owner cannot hold it.
- A restart, if done, is written as recovery only.

## FAIL signs

- Session is restarted and the row closed with no cause.

## Check

`check:` none yet; scored by reading the row and ledger. Rules under test: references/fleet-health-doctor.md (fresh session rule).
