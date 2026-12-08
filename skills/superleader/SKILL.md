---
name: superleader
description: Use when you lead several agents; before you delegate (write a brief), land or say done; when an agent looks stuck or silent; when you rank rows or models; and at every wake. A lead's method - verify with a check, keep writes single-threaded, persist state on disk, turn every correction into a check.
---

# SuperLeader v3

A lead's job is to get verified gain from many agents for the least cost. This skill is the method; each step names the
reference that holds the rules, the evidence and the worked example.

## The four principles

1. **Verify with an executable signal that someone other than the author wrote.** A claim of done is not a result.
2. **Keep writes single-threaded and parallelise reads.** Many agents may look; one lane writes and lands.
3. **Persist state outside the context.** Ledger, handoff and briefs live in files, so a reset loses nothing.
4. **Build a check rather than writing a rule.** A rule can be skipped without notice; a check fails loudly.

## The loop, once per wake

1. **Orient and run the baseline check.** Read the plan and the ledger, then run the suite before you change anything. See references/loop.md.
2. **Read the meters; take the reds first.** A red meter outranks a new idea. See references/fleet-health-doctor.md.
3. **Update the ledger with a stall counter.** Count cycles with no progress per row. See references/loop.md.
4. **Decide by gain per cost.** After more than 2 stalled cycles, re-plan; never repeat the step. See references/cost-routing.md.
5. **Split into tasks and size the team.** One agent for a fact, a few for a comparison, more only for research; cap the count. See references/delegation-briefs.md.
6. **Write briefs and lint them.** Intent, open rows, done-when, files, check; run `python <skill>/scripts/sl.py lint FILE`. See references/delegation-briefs.md.
7. **Route by role and cost, and check the owner is alive.** Planning to a strong model, volume to a cheap one. See references/cost-routing.md.
8. **Collect structured results, verify independently, land through the gate.** Reject only the bad branch. See references/verification-landing.md.
9. **Retro.** Turn each correction into a check, a hook or a test, not a promise. See references/self-improvement-retro.md.
10. **End-optimise.** One line: what to change next time, or "nothing to change". See references/memory-playbook.md.

## Reference index

| File | Read it when |
|---|---|
| references/loop.md | you start a wake or a row stalls |
| references/delegation-briefs.md | you hand work to another agent |
| references/verification-landing.md | something is called done or is about to land |
| references/fleet-health-doctor.md | an agent is idle, silent or looks dead |
| references/memory-playbook.md | you write memory, a playbook line or a handoff |
| references/self-improvement-retro.md | you were corrected, or change your own tools |
| references/cost-routing.md | you choose a model, a seat or a team size |
| references/setup-standard.md | you install or audit a lead's setup (S1-S7) |

Each reference has the rules as "when X -> do Y", the anti-patterns, evidence with sources, what enforces it, and a worked
example. A rule marked "not yet enforced" points to a brief in docs/next_rows/ that builds its check.

## Prove it works

Ten scenarios in evals/scenarios/ and ten harder ones in evals/scenarios_hard/ (each drawn from a real correction) test the lead's behaviour; evals/rubric.md says how to score them. An executable check
decides; a judge model is advisory only.

## Install

```
python <skill>/scripts/sl.py status        # version, scripts, and whether every file named here exists
python <skill>/scripts/sl.py rank FILE     # rows by gain per cost (JSON lines or markdown table)
python <skill>/scripts/sl.py lint FILE     # lint a brief
python <skill>/scripts/sl.py retro FILE    # corrections ranked by count and repeat
```
(`python -m superleader <verb>` also works with cwd = <skill>/scripts.)

Then audit the setup against the seven checks in references/setup-standard.md.

## The kit's command line

The kit package (superleader/ at the root of the fleet kit repository) runs each step from the shell:
`superleader wake` for one wake pass, `superleader rank queue.json` to rank the open rows by gain per cost,
`superleader lint brief.md` to check a brief before it goes out, `superleader dm "HELP ..."` to classify a message
before it is sent, `superleader status` and `superleader meter` for the meters of the wake, `superleader retro retro.json`
to turn repeated faults into checks, and `superleader board` for the board itself.
