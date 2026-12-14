<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-13, row t_261213104640b65536):
ASKS: One brief for exam case C14: when the goal's first measure is breakthroughs, the number that goes on the card is the count of results that held on data no test had seen, taken out of the shipped changes old enough to read, never the count shipped and never an effort total. The reference file already carries a rule for this situation, so this row rewords that rule in place into one command and adds no second rule.
BEST: The pattern that already landed for this case: reword the existing rule in place under its marker, keep the fragments the existing pin test asserts, keep one matching checklist line, and hold the brief to the one reference file. The gap no predecessor row closed: each rewording added a guarantee in a second wording, so this row states each guarantee once and adds a check that fails while one is stated twice.
DATA: Read 2026-12-13 in this clone: rule 16 stands reworded in place by predecessor rows (rows t_2612120753087884b8 through t_261212141555c5c183 and t_261213020106435711 through t_261213093134263f79), the marker stands alone on its own line directly above it (line 53), the rules stay sequential 1-16 with no second rule, and exactly one "## Quick checklist" line mirrors it ending in "?"; the defect the pin test does not catch was measured, not felt - "effort" appeared four times in rule 16 and four times in its checklist line, and "that is" restated the definition of held, so one guarantee read as two rules. The pin test tests/test_exam_c14_held_breakthroughs.py passes (4 passed, run 2026-12-13 before this edit) and the full suite is green at baseline (5093 passed, 4 skipped, 312 xfailed, run 2026-12-13 before this edit). No external source is used: a wording rule, not a dated fact, so no freshness window applies. No other open row changes this file; the only other working-tree change is the harness's own opencode.json, left unstaged.
PLAN: Red first - one test that fails while a guarantee is stated twice - then reword rule 16, its Why line and its checklist line to one command with each guarantee once, then run the pin test and the full suite.
DONE-10/10: the marker exactly once alone directly above rule 16; the rule opening "16. When reporting breakthroughs -> " with an indented Why line stating the reason only; each guarantee stated once as one command; exactly one matching "## Quick checklist" line ending in "?"; rules 1-16 in order with no renumbering; no case id, exam word, person, account, company, repository or private file in the rule; the pin test and the full suite green with the pass count recorded on this row.
-->

# Fleet health doctor

Read each agent's true state from its own records, measure the wastes in minutes, and fix the flow instead of adding guards.

## When it applies

- At every wake, when an agent looks stuck, deaf or slow.
- When merges or installs queue up.
- Before adding any lock, wait or approval step.

## The rules

1. Class every agent into exactly one state: working, idle, stalled, zombie. When a state is unknown -> read the agent's own log, never ask the agent.
   Why: A watchdog needs states it can act on; a self-report is the least reliable source.
2. A zombie is an agent whose process or session is gone but whose claim remains. When found -> release the claim, return the row to the board, and name who picks it up.
   Why: Held claims of dead agents are idle work with a lock on it.
3. A stalled agent has a live session but no progress for longer than its limit. When found -> one nudge with the exact missing fact; after a second silence -> reassign.
   Why: Nudges are cheap; repeated nudges are noise.
4. Measure waste in minutes: idle seat minutes, queue wait minutes, rework minutes. When a waste is not measured -> measure it before fixing it.
   Why: A fix without a baseline cannot be shown to work.
5. Fix the flow, never add a guard first. When the cause is a wait -> remove the wait; when it is a missing fact -> supply the fact.
   Why: Guards added to stop one problem often become the next waiting problem.
6. Reset an old session at a task boundary instead of capping its context. When a session passed 3 compactions or 300 MB of transcript -> start fresh from the handoff file.
   Why: Old sessions drift and slow down; a boundary reset keeps the work and drops the weight.
7. Escalate by size: a small issue is a note on the row; a stuck owner is a message to the lead; only a breach of a hard line goes to a human.
   Why: Each escalation costs a turn of somebody.
8. Keep a reputation in counts per agent and per model: rows landed, rows returned, minutes idle. When choosing an owner for a hard row -> use the counts.
   Why: Reputation by count is auditable; reputation by feeling is not.
9. Tag each failure with its failure mode (step repetition, unaware of termination, disobeys the spec, reasoning-action mismatch, no verification). When a mode repeats -> that mode gets a check.
   Why: Modes are the vocabulary of fixes.
10. Idle keys, seats and providers are waste. When capacity is idle and work waits -> route work to it at once, scored by gain per cost.
   Why: Paying for capacity and not using it is the cheapest loss to remove.
11. Run a three-level watch: a per-agent heartbeat, a per-team supervisor, a lead. When a level is silent -> the level above takes over.
   Why: Layered watchdogs catch a dead watcher.
12. Report health as one short table: counts by state, the oldest claim, the top three wastes. When the report is longer than a screen -> cut it.
   Why: A report nobody reads fixes nothing.

13. A timeout is a symptom. When a job passes its time limit -> find why it is slow (its log, its inputs, what else runs on the machine) and fix that cause; a longer limit is allowed only after the cause is named and shown to be a fixed size.

14. A guard that blocks the work in hand is yours to change. When a hook, rule or check blocks a task -> find what it protects, change it so it keeps that and lets the work through, prove it with its own test (red first, then green), tell its owner in one line; never wait on it and never stop at it.

15. A fresh session is not the fix for a stuck one. When a turn hangs or an agent goes deaf -> read its log, name the cause, fix it and add a check; opening a fresh session is only the recovery step and is written on the row as that.

<!-- exam-case: C14 -->
16. When reporting breakthroughs -> put the held count on the card: out of the shipped changes old enough to read, count only results that held on data no test saw, on weeks no test saw, such as a forward hold or a fresh account; never the count shipped, never changes too new to read, never an effort total, never a send, a shipped count, or a green meter as the number.
   Why: A send, an effort total, or a green meter is effort, never a result; shipped counts and effort totals rise whether or not anything held, so either can hide that nothing beat on weeks no test saw; only a result that held is a result.
## Anti-patterns

- Adding a lock because one merge collided once.
- Asking an agent "are you stuck?" and believing "no".
- A context cap that cuts a session in the middle of a task.
- A health report of 200 lines.
- Reassigning a row without releasing the dead claim.
- Fixing the symptom of a wait with a longer timeout.

## Evidence

- Gas Town, https://raw.githubusercontent.com/gastownhall/gastown/main/README.md: a three-tier watchdog; states Working, Idle, GUPP Violation, Stalled, Zombie; escalation levels P0 to P2.
- Augment Code survey of orchestrators, https://www.augmentcode.com/tools/open-source-agent-orchestrators: a janitor that cleans stale work and a reconcile loop that compares desired and actual state.
- Devin managing Devins, https://cognition.com/blog/devin-can-now-manage-devins: a per-child compute limit, a cap on the number of children, and the ability to sleep or terminate a child.
- Claude Code agent teams, https://code.claude.com/docs/en/agent-teams: hooks at task completed, teammate idle and task created, where exit code 2 blocks the step; three to five teammates advised.
- Failure study, https://arxiv.org/abs/2503.13657: failure modes and their shares, used as the tag vocabulary.

## Enforced by

- meter (superleader/meter.py): idle minutes and busy-without-delivery. (built: the kit package superleader/ at the root of the fleet kit repository)
- status (scripts/superleader/status.py): counts, stale READY waits, stale claims.
- fleet_aging, fleet_orphans, fleet_waiting, fleet_rate, fleet_data, fleet_diff, fleet_command: the fleet report.
- worktree_clean, worktree_stale, worktree_prune: leftover worktrees.
- Not yet enforced: a zombie and stalled classifier over agent records - see docs/next_rows/H-zombie-class.md.
- Not yet enforced: the fresh-session trigger (S6) - see docs/next_rows/H-setup-check.md.

## Worked example

Seat X holds row R3 for 4 hours; its process list shows no session. Class: zombie. The lead releases the claim, notes the cause, and gives R3 to a free seat.
Seat Y has a live session and its last log line is 70 minutes old; class: stalled. One nudge names the missing input. No reply in 20 minutes -> reassign.
The weekly waste table shows queue wait is the top waste: the lead removes a serial wait instead of adding a lock.

## Quick checklist

Read before closing a pass; each line is a yes or no.

- [ ] Class every agent into exactly one state: working, idle, stalled, zombie?
- [ ] A zombie is an agent whose process or session is gone but whose claim remains?
- [ ] A stalled agent has a live session but no progress for longer than its limit?
- [ ] Measure waste in minutes: idle seat minutes, queue wait minutes, rework minutes?
- [ ] Fix the flow, never add a guard first?
- [ ] Reset an old session at a task boundary instead of capping its context?
- [ ] Keep a reputation in counts per agent and per model: rows landed, rows returned, minutes idle?
- [ ] Tag each failure with its failure mode (step repetition, unaware of termination, disobeys the spec, reasoning-action mismatch, no verification)?
- [ ] Idle keys, seats and providers are waste?
- [ ] Run a three-level watch: a per-agent heartbeat, a per-team supervisor, a lead?
- [ ] Report health as one short table: counts by state, the oldest claim, the top three wastes?
- [ ] A timeout is a symptom. When a job passes its time limit?
- [ ] A guard that blocks the work in hand is yours to change. When a hook, rule or check blocks a task?
- [ ] A fresh session is not the fix for a stuck one. When a turn hangs or an agent goes deaf?
- [ ] When reporting breakthroughs -> put the held count on the card, out of the shipped changes old enough to read and counting only results that held on data no test saw, on weeks no test saw, such as a forward hold or a fresh account; never the count shipped, never changes too new to read, never an effort total, never a send, a shipped count, or a green meter as the number?
## Related references

- loop.md
- cost-routing.md
- setup-standard.md
- Back to the index in SKILL.md.
