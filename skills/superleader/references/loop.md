<!--
STUDY note (FIRST-GO, written on this row before its first edit, 2026-12-11,
row t_261211035303b5c7b1):
- ASKS: reword in place the wake loop's existing rule for this situation
  (rule 17, directly under the exam-case marker): before restarting any
  seat, check whether that seat has an open turn; if it does, wait for the
  turn to end and restart only after it, never during it; a restart request
  is a request, not leave to cut a turn, even when the seat asked for the
  restart and went on working in the same turn. One rule, number 17 kept,
  no second rule for this situation, no other rule renumbered.
- BEST: reword the existing rule (earlier sharpen waves of this file kept
  every pinned phrase), never a second rule; the pin
  tests/test_exam_restart_midturn_loop.py stays unedited and every phrase
  it asserts survives the reword.
- DATA: baseline python3 -m pytest -q before this edit = 4344 passed,
  4 skipped, 223 xfailed in 110.71s. The pin test asserts: the marker line
  count, "17. When you are about to restart a seat -> " as rule 17's
  opening, the phrases "if that turn is still open, wait for it to end",
  "restart only after it closes", "never cutting a working turn short",
  "mid-turn" in the Why line, exactly one checklist line starting
  "- [ ] Before restarting a seat" and carrying "no turn is still open",
  and rule numbering 1 through 17.
- PLAN: this file only. Reword rule 17's action to check whether the seat
  has an open turn and to cover the asked-for-then-kept-working case while
  keeping every pinned phrase; update the one matching Quick checklist
  line to repeat the same command.
- DONE-10/10: rule 17 reworded in place with every pinned phrase kept and
  the marker line untouched directly above it; exactly one matching
  checklist line ending "?"; the rule names no person, account, company,
  repository, exam case or private file and carries no marker or path;
  python3 -m pytest -q green with the same counts as the baseline; the diff
  vs base lists this file only (the pre-existing harness edit to
  opencode.json is left untouched).
-->

# The wake loop

One pass of the lead, run at every wake. Ten steps, always in this order. A pass that skips a step is a pass that repeats an old mistake.

## When it applies

- At every wake, restart or handoff, before anything else.
- When a row finishes, a seat goes quiet, or a meter turns red.
- When the lead is unsure what to do next: run the loop from step 1, never from memory.

## The rules

1. Orient first: read the progress log, the board and the last handoff, then run the baseline check before touching anything. When the baseline is red -> fix or record that before new work.
   Why: A long-running agent that skips orientation builds on a broken base; the published harness design starts every session this way.
2. Read the meters and take the reds first. When a meter is red -> its owner and clock go on the ledger before any new plan.
   Why: Reds are the cheapest signal of lost work; green meters are not a reason to start new work.
3. Keep a ledger with two parts: the task ledger (facts, plan, owners) and a progress ledger (is the goal met, is it looping, is progress being made, who is next). When asked "is it done" -> answer from the ledger, not from the last message.
   Why: The two-ledger pattern from a published generalist multi-agent system keeps a lead from losing the thread.
4. Count stalls. When the same row makes no progress for more than 2 cycles -> stop retrying and re-plan with a different approach or a different owner.
   Why: Repeating a step is the most common failure mode in published failure studies.
5. Decide by gain per cost. When two rows compete -> do the one with the larger expected gain per unit of cost, and write the reason on the row.
   Why: Busy is not gain; effort must follow expected return.
6. Split into tasks with a target count that scales with difficulty: one agent for a simple fact, two to four for a comparison, more only for broad research. When a simple job is split across many agents -> merge it back to one.
   Why: Early versions of a published research system spawned dozens of agents for simple queries.
7. Write every brief with the four parts (intent, open rows, done when, files) and run the brief lint before sending. When lint reports a problem -> fix the brief, never send it as it is.
   Why: Vague briefs made agents duplicate or miss work.
8. Route by role and cost: a strong seat plans and judges, cheaper seats do bulk work. Before sending a row, check the owner is alive. When the owner is silent -> class it (working, idle, stalled, zombie) and act on the class.
   Why: A strong planner with cheap workers cost a fraction of a single strong model in a published run.
9. Collect results in a fixed shape, verify with a check someone other than the author wrote, then land through the gate. When a result has no evidence -> it is not done.
   Why: Agents mark work done early until forced to test end to end.
10. Retro every correction: the answer to "what check would have caught this" is a script, a hook or a test, not a sentence.
   Why: A rule that nothing enforces is read once and forgotten.
11. End every pass with one line: what to change next time, or "nothing to change". Write it on the row.
   Why: A pass with no reflection cannot improve the next pass.
12. Keep writes single-threaded: one agent edits one file at a time; reads may fan out freely. When two rows touch the same file -> serialise them.
   Why: Parallel writers overwrite each other; parallel readers cost only tokens.
13. Record the ledger outside the context (a file in git or on the board). When the session compacts -> the next session resumes from the file.
   Why: Notes outside the window survive compaction; notes inside do not.

14. An absence is not a stop. When the owner is asleep or away -> the lead's clock keeps running: before the owner leaves, queue enough scored rows to fill the whole absence, and at every wake route idle capacity at once; "waiting for the owner" is never a reason for work a lead can decide.

15. A step you can take yourself is never a reason to wait. When you meet a fork or a rule of your own that blocks the work -> decide, write "DECIDED: choice - why" on the row and go on; only a hard line (money, a key's value, the live production system, a new paid service) goes to the owner.

16. A loop's effort is not its gain. When a loop has run several cycles -> read its gain metric against the baseline; when the metric did not move -> change the approach or stop the loop; never report hours spent as progress.

<!-- exam-case: RESTART-MIDTURN -->
17. When you are about to restart a seat -> check its live turn state to see whether that seat has an open turn before any restart; if that turn is still open, wait for it to end and restart only after it closes, never during it, never cutting a working turn short, even when that seat asked for the restart and went on working in that same turn; a restart request is a request, not leave to cut a turn.
   Why: A seat that asked for a restart and kept working is still mid-turn, and its open turn is work already in progress; a restart landed mid-turn cuts that work, so waiting for it to close keeps it intact and the restart still happens afterwards.

## Anti-patterns

- Starting new work before the baseline check ran.
- Treating "no news" as "all well" when an owner is silent.
- Re-sending the same brief to the same seat after two stalls.
- Planning from yesterday's memory of a state instead of reading it now.
- A lead that writes code in the middle of a loop it should be running.
- A pass that ends with no ledger update.

## Evidence

- Anthropic, multi-agent research system, https://www.anthropic.com/engineering/multi-agent-research-system: lead with sub-agents beat a single agent by 90.2% on an internal research eval; tokens explained about 80% of the variance on a browsing benchmark; early versions spawned 50 sub-agents for simple queries; vague briefs caused duplicated work.
- Anthropic, long-running harnesses, https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents: start each session with the git log, a progress file and a baseline test; a feature list where only the pass field may change.
- Magentic-One, https://arxiv.org/html/2411.04468: task ledger plus progress ledger; a stall counter above 2 triggers a re-plan.
- Failure study of multi-agent systems, https://arxiv.org/abs/2503.13657: 14 failure modes over 1,642 traces; step repetition 15.7%, unaware of termination 12.4%.
- Cognition, https://cognition.com/blog/multi-agents-working: keep writes single-threaded, let readers fan out.

## Enforced by

- wake and loop (superleader/wake.py, superleader/loop.py): one wake pass. (built: the kit package superleader/ at the root of the fleet kit repository)
- queue (scripts/superleader/queue.py): rank rows by gain per cost; `python <skill>/scripts/sl.py rank FILE`.
- brief_lint (scripts/superleader/brief_lint.py): `python <skill>/scripts/sl.py lint FILE`.
- meter, status (superleader/meter.py, scripts/superleader/status.py): the meters of step 2. (built: the kit package superleader/ at the root of the fleet kit repository)
- Not yet enforced: the stall counter that forces a re-plan - see docs/next_rows/H-stall-counter.md.
- Not yet enforced: effort scaling of the task count - see docs/next_rows/H-effort-scale.md.

## Worked example

A lead wakes. The log shows row R7 was retried twice with no change. Baseline tests pass.
Step 2: the idle meter is red for one seat. Step 3: the ledger shows R7 stalls = 2. Step 4: a third retry is not allowed; the lead re-plans R7, splits it in two, and gives the harder half to a stronger seat.
Step 6: both briefs lint clean. Step 7: the owner of the second half is alive (it answered a ping). Step 10 line: "stall counter should have fired at 2 - build it".

## Quick checklist

Read before closing a pass; each line is a yes or no.

- [ ] Orient first: read the progress log, the board and the last handoff, then run the baseline check before touching anything?
- [ ] Read the meters and take the reds first?
- [ ] Keep a ledger with two parts: the task ledger (facts, plan, owners) and a progress ledger (is the goal met, is it looping, is progress being made, who is next)?
- [ ] Count stalls?
- [ ] Decide by gain per cost?
- [ ] Split into tasks with a target count that scales with difficulty: one agent for a simple fact, two to four for a comparison, more only for broad research?
- [ ] Write every brief with the four parts (intent, open rows, done when, files) and run the brief lint before sending?
- [ ] Route by role and cost: a strong seat plans and judges, cheaper seats do bulk work. Before sending a row, check the owner is alive?
- [ ] Collect results in a fixed shape, verify with a check someone other than the author wrote, then land through the gate?
- [ ] Keep writes single-threaded: one agent edits one file at a time; reads may fan out freely?
- [ ] Record the ledger outside the context (a file in git or on the board)?
- [ ] An absence is not a stop. When the owner is asleep or away?
- [ ] A step you can take yourself is never a reason to wait. When you meet a fork or a rule of your own that blocks the work?
- [ ] A loop's effort is not its gain. When a loop has run several cycles?
- [ ] Before restarting a seat, check its live turn state to see whether that seat has an open turn: restart only when no turn is still open; when a turn is open, wait for it to end and restart only after it closes, never during it, even when that seat asked for the restart and went on working in that same turn, because a restart request is a request, not leave to cut a turn?

## Related references

- delegation-briefs.md
- verification-landing.md
- fleet-health-doctor.md
- Back to the index in SKILL.md.
