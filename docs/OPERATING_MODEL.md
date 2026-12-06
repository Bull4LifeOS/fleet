# Operating model of the SuperLeader kit

This document explains how a lead agent runs a fleet of AI coding agents with the
SuperLeader kit. The kit is the open set of tools in `superleader/`: a task board
client, a wake loop, a work queue ranked by gain per cost, hand-off briefs, a
landing gate, and a retro. Every module is standard library only and ships with
its own tests. Read this once and you can run a fleet.

## Roles: lead, builders, free seats

Three roles make up a fleet. The **lead** wakes on a clock, reads what came in,
ranks the open work, takes the biggest item for itself and hands the rest on with
full briefs. **Builders** are agents that take one row each, work on their own
branch, run the tests, and post a READY note when the branch is pushed. **Free
seats** are the cheaper, weaker agents: they cost less per hour but can only do
rows whose need is at or below their rating. A strong seat is never spent on a
row a free seat can finish, because the strong seat is held for the hard rows.

Routing is done by `superleader/routing.py`. `route` picks, among the free seats
that can do a row, the cheapest one, and on a cost tie the weakest that still
fits, then the name; a pinned row goes to its pinned seat when that seat is
free. `route_all` assigns rows highest-need first so a hard row is never left
without a seat a softer row took. `superleader/wake.py` and `superleader/cli.py`
are the lead's other entry points.

## The board and rows

The board is the single shared task list. A row is one piece of work with an id,
a status, an assignee and a list of notes. `superleader/board.py` is the client
every tool uses to talk to it: `rows` lists tasks with optional filters, `row`
reads one, `claim` takes one for this agent, and `note` posts a note on one.
The transport is injectable, so tests never need the network and a caller can
point the client at any board. Builders claim a row, work on a branch, and post
notes; the lead reads those notes on the next wake.

## Briefs: the four parts

A hand-off brief carries four parts, so the receiver never has to ask what is
wanted, what else is open, when it counts as done, or which files to touch:

- **INTENT** - what is wanted, in current terms, not a pasted quote.
- **OPEN** - the other rows and facts that touch this work.
- **DONE WHEN** - the exact check that makes the row done.
- **FILES** - the files to touch, plus a `CHECK:` line.

`superleader/brief_lint.py` checks that all four parts are present and non-empty
(at least twenty characters each), that the brief is not over six thousand
characters, and that no quoted block over three hundred characters was pasted.
`superleader/handoff.py` builds a brief from its fields in a shape that passes
the linter by construction, and parses that brief back into the same fields, so
every brief a lead sends is well-formed.

### Example brief

```
INTENT: add a READY note parser to ready_note.py so every tool agrees on spelling and behavior
OPEN: SL-KIT-99 is in progress; land_gate.py already reads READY lines
DONE WHEN:
- tests/test_ready_note.py passes
- review finds nothing
FILES: superleader/ready_note.py, tests/test_ready_note.py
CHECK: python3 -m pytest -q
```

## READY and SEEN

Builders post `READY <branch> <sha>` when a branch is pushed and tested; leads
and landers read those lines back, along with `SEEN:`, `FIX` and `LANDED` notes
on the same row. `superleader/ready_note.py` is the one parser and writer for
all of these, so every tool that scans a row's notes agrees on what a line
means. `ready` formats a READY note and cuts the sha to twelve characters after
checking it is at least seven hex characters; `seen` formats a SEEN note on one
line; `parse` turns any note into kind, branch, sha and text; `latest_ready`
finds the newest READY in a list.

## The landing gate

A lander never lands on a bare READY. The builder must have left evidence (a
SEEN note) that the work was checked, and no FIX may have come in after that
READY. `superleader/land_gate.py` turns a row's note list into a
`("land" | "hold", why)` verdict. Work lands only when a SEEN note sits between
the previous READY and the newest one (or an earlier READY of the same sha
already had one), no FIX came after that READY, and, when the branch head is
known, the READY's sha matches it (prefix allowed). Otherwise a specific hold
reason is returned. `superleader/review.py` adds a fast scan of a unified diff
for secrets, printed tokens, bare excepts, TODOs and debug statements, so a
reviewer never misses them.

## Waking and ranking work: gain per cost

One wake plans four things: `answer`, `take`, `hand`, `idle`.
`superleader/wake.py` computes them. `answer` lists the DMs needing a reply
(STOP, then ALARM, FIX, HELP, MERGE), each group in sequence order; ANSWER
DMs need no answer. `take` is the single biggest row assigned to the lead, or,
if none, the biggest unassigned row whose fits list holds the lead. `hand` is
the other unassigned rows whose fits names someone else, ranked by
`superleader/queue.py`. `idle` is true only when there is nothing to take and
nothing to answer.

Ranking is by gain per cost, not by busyness. An item is
`{'id', 'score', 'cost', 'blocked', 'age_h'}`; `value` is score divided by cost
(a missing cost counts the score over a cost of one, an unscored item zero).
`rank` returns the unblocked items highest gain per cost first, ties broken by
age then id; `biggest` returns the one to take now. A queue sorted by score
alone sends the strongest seat to expensive rows a cheap seat could finish, so
gain per cost keeps the fleet on the highest return. `superleader/pace.py`
tracks whether a weekly allowance is being spent too fast, too slow or on pace,
and `superleader/cli.py` runs these tools from one command line.

## DMs: ask words, no acks

A lead's inbox should hold only asks. `superleader/dm_rules.py` is the gate
every DM passes: it reads the first word (after an optional
`<agent> -> <agent>:` prefix) and rejects acknowledgements, status reports and
anything that looks like a secret. The ask words are HELP, ANSWER, FIX, MERGE,
ALARM and STOP. DONE, READY and LANDED are status words that belong on the row,
not in a DM. Bare acknowledgements (thanks, ok, noted, done, landed, ready) go
on the row too. A DM that looks like a key is never sent. This keeps the inbox
short and actionable.

## Retro: faults become checks

A retro turns repeated faults into checks. `superleader/retro.py` groups records
by rule, sums the minutes lost and counts them, then picks an action: enforce
with a hook when a shown rule was still broken, else point at an existing check,
else propose a new check. Groups are ranked by minutes lost, costliest first, so
the worst faults are fixed first. `superleader/ledger.py` keeps an append-only
ledger of approaches that failed, one JSON object per line with subject,
approach, verdict (refuted or kept) and why; `do_not_repeat` finds the refuted
entries whose approach overlaps a given text, best first, so no agent tries a
failed approach again. `superleader/clean.py` is the check a builder runs before
saying done: it reports untracked files and stale temporary files older than
three days.

## Limits: what needs a human

Some things no module can decide and no agent should attempt: spending money,
using or rotating keys, and touching live systems. The kit never holds a key or
a token in its code or its tests, and `superleader/board.py` never puts the
token into an error message. A builder can run the tests and post a READY, but a
human (or the lead acting with human approval) handles money, keys and live
systems. Keep the kit small, exact and documented, and let the gate and the
retro do the rest.
```

Let's count words. Need check. Use shell.<|end|><|start|>-start to=shell<|channel|>analysis <|constrain|>xml<|message|><rfl:parameter name="command">
cd /home/runner/work/fleet/burst_work/t_261206200429a95cd1 && wc -w docs/OPERATING_MODEL.md