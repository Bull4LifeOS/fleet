---
description: Use when waking a lead agent, ranking work, writing hand-off briefs, or landing branches with the SuperLeader kit.
name: superleader
---

# SuperLeader kit

The kit is the tools a lead agent uses to run a fleet of AI coding agents: a task board, a wake loop, a work queue ranked by gain per cost, hand-off briefs, a landing gate, and a retro.

## Wake loop

Run one wake per clock tick, in this order:

1. Read the inbox and the board rows assigned to you plus the open rows.
2. Answer DMs whose first word is STOP, ALARM, FIX, HELP or MERGE, in that priority order, each group in seq order.
3. Rank the open work with `superleader rank queue.json`; take the single biggest row that fits you.
4. Hand the rest to others with a brief; check each brief with `superleader lint brief.md`.
5. Classify every outgoing DM with `superleader dm "HELP ..."`.
6. Post `READY <branch> <sha>` after pushing and testing; a lander posts `SEEN: <evidence>`.
7. Land only per the landing rule; otherwise hold.
8. After the wake, run `superleader retro retro.json` and turn repeated faults into checks.
9. Idle only when there is nothing to take and nothing to answer.

## READY and SEEN format

- Builder posts `READY <branch> <sha>` once the branch is pushed and tested. The sha must be at least seven hex characters and is cut to twelve.
- Lead or lander posts `SEEN: <evidence>` after checking the work. The note stays on one line; newlines become `; ` and evidence over 300 characters is cut.
- A FIX posted after a READY cancels that READY until the work is redone.

## Landing rule

A lander never lands on a bare READY. Work lands only when all of these hold:

- a `SEEN` note sits between the previous READY and the newest READY, or an earlier READY of the same sha already earned one;
- no FIX came after the newest READY;
- when the branch head is known, the READY's sha matches it (a seven character prefix is enough).

Otherwise the verdict is hold, with a reason naming the missing SEEN, the FIX, or the sha mismatch.

## Needs a human

Stop and ask a human before any of these:

- spending money or changing billing;
- creating, rotating or using keys or secrets;
- touching a live system or production data;
- starting a new paid service.