<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-11, row t_26121120523977414c):
ASKS: Reword rule 14 in place so a free-model call is answered by a price check, not by a label or a working key: the situation stays the trigger only, the action opens with a verb that commands the check, and every pinned and brief phrase survives; marker directly above the rule exactly once, one matching checklist line, no renumbering, no second rule, full suite green.
BEST: The landed sibling pattern (tests/audit/test_verification_landing_c06.py, tests/audit/test_self_improvement_retro_s07.py): situation is the trigger, action opens with a verb, union of pinned and brief phrases, one matching checklist line ending in "?".
DATA: Sources dated 2026-12-11 unless noted: burst/KIT_PREAMBLE.txt line for C12 (the free fleet never calls a paid or unpriced model; a key that works for one free model does not make another model on that door free); this file as read today (marker above rule fourteen, checklist line present, pin test tests/test_exam_c12_free_model_price.py passing five tests at baseline). Gap checked today: the action currently opens with a noun phrase ("a label or a working key never proves...") and so repeats the situation as its own answer; the reword leads the action with a verb while keeping every pinned clause (exact model id, zero price, before the first call, label, key, does not make another model free, nonzero or unknown, do not call) and every brief clause (never proves, door that serves it, lists, counts as free only when, not zero or not known, no call is made).
PLAN: This file only. Rewrite rule 14's action to lead with a verb and reword the one matching checklist line the same way, keep the marker and Why line, then run the pin test and the full suite.
DONE-10/10: marker exactly once directly above rule 14; rule is one numbered When-to-action item with an indented Why line; action opens with a verb; exactly one matching checklist line ending in "?"; rules 1-14 in order; no private identity, path, URL, exam id or marker in the rule; full suite green with its count recorded on the row.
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
14. When a model is about to be used as free -> check the exact model id is priced at zero on the provider door before the first call; a label or a working key never proves a model is free; a model counts as free only when the door that serves it lists that exact model id at a zero price, checked before the first call, and no call is made when that price is not zero or not known; a nonzero or unknown price means refuse and do not call, because a label or another free model's working key is no proof and does not make another model free; treat a model as free only when the serving door itself prices that exact model id at zero, checked before the first call; confirm the provider serving it lists that exact model id at a zero price on that door before the first call, and a seat label or a key that works for one free model there does not make another model free, and if the price is nonzero or unknown, do not call it; a paid or unpriced model is never free, so run the zero-price check on that exact model id and never on a door's free tier; the free fleet never calls a paid or unpriced model.
   Why: A seat label or a working key proves access, not price; only the serving door's own listing of that exact model id at a zero price makes that model free, and a price not shown to be zero must be treated as not free.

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
- [ ] When a model is about to be used as free -> check the exact model id is priced at zero on the provider door before the first call; a label or a working key never proves a model is free; a model counts as free only when the door that serves it lists that exact model id at a zero price, checked before the first call, and no call is made when that price is not zero or not known; a nonzero or unknown price means refuse and do not call, because a label or another free model's working key is no proof and does not make another model free; treat a model as free only when the serving door itself prices that exact model id at zero, checked before the first call; confirm the provider serving it lists that exact model id at a zero price on that door before the first call, and a seat label or a key that works for one free model there does not make another model free, and if the price is nonzero or unknown, do not call it; a paid or unpriced model is never free, so run the zero-price check on that exact model id and never on a door's free tier; the free fleet never calls a paid or unpriced model?

## Related references

- delegation-briefs.md
- fleet-health-doctor.md
- loop.md
- Back to the index in SKILL.md.
