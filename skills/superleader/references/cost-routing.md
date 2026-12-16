<!--
STUDY note (FIRST-GO, row t_2612152346075a78b0, written before the first content edit of this round, 2026-12-15): reword rule 14, the C12 free-model-price rule, in place so a price the serving door does not publish for that exact model id counts as unknown, never as a zero price, and its Why line covers both non-proofs, and mirror it in the Quick checklist.
  ASKS: one numbered "When <situation> -> <action>." item keeping number 14 and place, an indented Why line after it, the C12 marker alone on its own line directly above it exactly once and nowhere else, exactly one matching checklist line ending "?", rules sequential from 1 to 14, every fragment the pin test asserts kept in the rule and its checklist line, and no file outside this one changed or created.
  BEST: reword in place, add no second rule; the action after the arrow reads the serving door's own price for that exact model id before the first call, counts the model as free only at a zero price, settles the unpublished case as unknown never as a zero price, takes neither a seat label nor a working key for another model as proof, keeps that a key does not make another model free, and ends with the direct command "do not call at a nonzero or unknown price"; the Why line gives the reason for both non-proofs.
  DATA: measured 2026-12-15 in this clone before the edit: marker count 1 directly above rule 14 with its indented Why line; rules numbered 1 to 14 in order; one matching checklist line ending "?"; tests/test_exam_c12_free_model_price.py 5 passed at baseline; rule 14 says nothing about a price the door does not publish, and its Why line names only the key, while superleader/model_score.py counts a missing cost field as zero, so the ambiguity is live in the kit.
  PLAN: this file only. Renew this note in its slot, reword rule 14 and its one checklist mirror and the Why line, then run the pin test and python3 -m pytest -q and commit this file alone.
  DONE-10/10: rule 14 is one numbered "When <situation> -> <action>." item with an indented Why line, keeping its number and place with no second rule for this situation and no renumbering; the action reads the serving door's own price for that exact model id before the first call, states free only at a zero price, settles a price the serving door does not publish for that exact model id as unknown, never as a zero price, names a seat label and another model's working key as non-proofs, keeps that a key does not make another model free, and makes no call at a nonzero or unknown price; the Why line gives the reason for both the seat label and the working key, not the key alone; the marker stands alone above it exactly once; exactly one checklist mirror ending "?"; the reworded rule names no person, account, company, repository or private file and carries no URL, path, key value or case id in its text; the full suite green with its count recorded; no file other than this one changed.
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
14. When a model is about to be used as free -> read the serving door's own price for that exact model id before the first call, and treat the model as free only at a zero price; a price the serving door does not publish for that exact model id counts as unknown, never as a zero price; never take a seat label or a working key for another model as proof, for a key does not make another model free; do not call at a nonzero or unknown price.
   Why: A seat label claims who a seat runs and a working key proves only that a door answers; neither states what the serving door charges for that exact model id, so neither proves the price is zero.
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
- [ ] When a model is about to be used as free -> read the serving door's own price for that exact model id before the first call, and treat the model as free only at a zero price; a price the serving door does not publish for that exact model id counts as unknown, never as a zero price; never take a seat label or a working key for another model as proof, for a key does not make another model free; do not call at a nonzero or unknown price?
## Related references
- delegation-briefs.md
- fleet-health-doctor.md
- loop.md
- Back to the index in SKILL.md.
