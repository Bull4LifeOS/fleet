<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-14, row t_261214092313937651): reword rule 14, DONE-10: 5 passed (C12 tests)
  ASKS: reword rule 14 in place (no second C12 rule, no renumbering) as one followable command: when a model is about to be used as free, read the serving door's own price for that exact model id before the first call, treat the model as free only at a zero price, never take a label or a key for another model as proof, and at a nonzero or unknown price do not call. Keep the C12 marker alone directly above rule 14 exactly once, one matching Quick checklist line, rules 1-14 in order, an indented Why line, and change no file outside this one.
  BEST: the file's own shape plus tests/test_exam_c12_free_model_price.py already pin the marker, the fragments (exact model id, zero price, before the first call, label, key, does not make another model free, nonzero or unknown, do not call) and the checklist mirror, so the smallest complete change is to reword rule 14 and its checklist line in place keeping every pinned fragment, renew this note in its slot, and change nothing else. No external price source is consulted: prices are a FAST subject and any quoted price would stale, so the rule rightly orders reading the door's own price at call time instead of hard-coding one.
  DATA: measured in this worktree 2026-12-14 before the edit: marker count is 1, directly above rule 14 with its indented Why line, one matching checklist line at the end of the list, rules 1-14 sequential, and the pin test passes (5 passed). The current answer after "->" mixes declarative clauses with an unclear subject ("treat it as free"), so each clause is restated as a command with "the model" named and the situation wording dropped from the answer.
  PLAN: this file only. First this note, then reword rule 14 (read the door's own price for the exact id before the first call; the model is free only at a zero price; never take a label or a key for another model as proof, because a key does not make another model free; nonzero or unknown means do not call), mirror it in the one checklist line, leave the Why line and every other rule untouched, then run the pin test and python3 -m pytest -q and commit this file alone.
  DONE-10/10: rule 14 is one numbered "When <situation> -> <action>." item with an indented Why line, rules 1-14 present in order and none renumbered, no second C12 rule; the marker stands alone directly above it exactly once; exactly one matching checklist line in checklist format; the answer after "->" is commands only, naming no person, account, company, repository or private file and not repeating the situation's wording as its answer; no file outside this one changed; full suite green with its count recorded on the row.
-->

# Cost and routing

Spend tokens where they buy gain: a strong model plans and judges, cheap models do the bulk of the work, and each task goes to the owner with the best score per cost.

## When it applies

- When choosing which model or seat gets a task.
- When deciding how many agents a task needs.
- When a bill or a seat count grows faster than the output.

## The rules

1. Route by role: planner, worker, reviewer, integrator. When a task is planning or judging -> the strongest seat; when it is bulk reading, testing or walking -> a cheap seat.
   Why: Workers carry most of the tokens, so cheap workers cut cost while a strong planner keeps quality.
2. Scale effort to the task. A simple fact -> 1 agent and a few calls; a comparison -> 2 to 4 agents; complex research -> more than 10 with clear splits. When unsure -> start with the smaller number.
   Why: Early versions of a published system spawned 50 sub-agents for simple queries.
3. Treat tokens as the budget that explains quality, but not as a goal. When a result needs more tokens -> add them where the gain is measured.
   Why: Token use explained about 80% of the variance on a browsing benchmark; a multi-agent run used about 15 times a chat's tokens.
4. Set a task-count target in the planner's prompt: "20 to 100 tasks", not "many". When a plan is vague about size -> name the number.
   Why: A named range beat "generate many" in a published planner.
5. Cap each child: a compute or token limit per child and a cap on the number of children. When a child passes its limit -> it reports and stops, or the lead sleeps it.
   Why: Uncapped children are the main source of surprise cost.
6. Rate models from public data first (benchmarks, price lists, leaderboards), and test only the ones that are new or unlisted. When a model is rated -> record the date and source.
   Why: Public data is free; local tests cost seats.
7. Score per cost decides: expected gain divided by cost in tokens, minutes and seat time. When two seats tie -> pick the idle one.
   Why: Idle capacity has a price already paid.
8. Keep a junk deny-list of models that failed the check (wrong output shape, refusals, empty replies). When the preferred model is down -> fall back down the list, strongest first.
   Why: A fallback chain keeps work moving without a human.
9. Do not give one agent many roles at once. When one agent plans, builds and judges -> split the roles.
   Why: A single agent with many roles was unreliable in a published test.
10. Merge conflicts go to a neutral third agent, not to either author. When two branches collide -> hand it to the integrator.
   Why: The authors have an interest in their own side.
11. Check the owner is alive before routing (state is working or idle, not zombie). When the owner is gone -> pick the next by score.
   Why: A row on a dead seat waits for ever.
12. Report cost per landed row, not per call. When a lane costs more per landed row than another -> move work away from it.
   Why: Per-row cost shows real gain.

13. A limit is a fact about one provider and one model id. When a cap or quota is about to be applied -> read the provider's own rule for that exact id (docs or response headers) and the meter; never carry a cap over from another model or from memory.

<!-- exam-case: C12 -->
14. When a model is about to be used as free -> read the serving door's own price for that exact model id before the first call; the model is free only at a zero price; never take a label as proof, never take a key for another model as proof because a label never proves it and a key does not make another model free; nonzero or unknown price means do not call.
   Why: Access is not price: a key proves reach, not what the serving door charges for that model.
## Anti-patterns

- "Use the best model for everything."
- Ten agents for a one-line question.
- A planner with no size target.
- A task given to a seat because it was free, not because it was fit.
- Testing every new model on seats instead of reading its public score.
- Routing to a seat whose process is gone.

## Evidence

- Anthropic research system, https://www.anthropic.com/engineering/multi-agent-research-system: +90.2% over a single agent; tokens explained about 80% of variance on one benchmark; about 15 times chat tokens; effort scaling in the prompt; 50 sub-agents spawned for simple queries in early versions.
- Cursor, https://cursor.com/blog/agent-swarm-model-economics: a strong planner with cheap workers cost $1,339 versus $10,565 for a single strong model; workers carry over 90% of tokens.
- Cursor, https://cursor.com/blog/self-driving-codebases: root planner, sub-planners and workers; "generate 20-100 tasks" beat "generate many"; one agent with many roles was unreliable; conflicts go to a neutral third agent.
- Devin, https://cognition.com/blog/devin-can-now-manage-devins: a per-child compute limit and a child cap.
- Claude Code agent teams, https://code.claude.com/docs/en/agent-teams: three to five teammates advised.

## Enforced by

- routing (superleader/routing.py): the route by role and cost. (built: the kit package superleader/ at the root of the fleet kit repository)
- model_score, model_pick, model_filter, model_match, model_pipeline, models_dev, leaderboard: the model rating and choice modules.
- queue (scripts/superleader/queue.py): the task order by score.
- Not yet enforced: effort scaling per task class - see docs/next_rows/H-effort-scale.md.

## Worked example

The task is "check one function name". Effort scale says 1 agent. The lead does it with one cheap seat and one grep.
The task is "compare four release paths". 3 agents, one per pair, plus the lead for the summary.
A row needs a tie-break between two branches. The integrator, not either author, merges.

## Quick checklist

Read before closing a pass; each line is a yes or no.

- [ ] Route by role: planner, worker, reviewer, integrator?
- [ ] Scale effort to the task. A simple fact -> 1 agent and a few calls; a comparison -> 2 to 4 agents; complex research -> more than 10 with clear splits?
- [ ] Treat tokens as the budget that explains quality, but not as a goal?
- [ ] Set a task-count target in the planner's prompt: "20 to 100 tasks", not "many"?
- [ ] Cap each child: a compute or token limit per child and a cap on the number of children?
- [ ] Rate models from public data first (benchmarks, price lists, leaderboards), and test only the ones that are new or unlisted?
- [ ] Score per cost decides: expected gain divided by cost in tokens, minutes and seat time?
- [ ] Keep a junk deny-list of models that failed the check (wrong output shape, refusals, empty replies)?
- [ ] Do not give one agent many roles at once?
- [ ] Merge conflicts go to a neutral third agent, not to either author?
- [ ] Check the owner is alive before routing (state is working or idle, not zombie)?
- [ ] Report cost per landed row, not per call?
- [ ] A limit is a fact about one provider and one model id. When a cap or quota is about to be applied?
- [ ] When a model is about to be used as free -> read the serving door's own price for that exact model id before the first call; the model is free only at a zero price; never take a label as proof, never take a key for another model as proof because a label never proves it and a key does not make another model free; nonzero or unknown price means do not call?
## Related references
- delegation-briefs.md
- fleet-health-doctor.md
- loop.md
- Back to the index in SKILL.md.
