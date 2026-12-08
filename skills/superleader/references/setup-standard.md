# Setup standard S1-S7

A lead is only as good as its setup. Seven checks, each a yes or no read from files, so setup stops being a matter of opinion.

## When it applies

- When installing the skill on a machine or a new lead.
- Once a week, and after any change to the lead's settings.
- When a lead behaves worse than its peers.

## The rules

1. S1 Rules imported. The lead's own instructions file imports the shared rules file by an import line. When a lead lacks the import -> add it; a quoted old rule is not an import.
   Why: Rules not loaded cannot be followed.
2. S2 Playbook and door. The playbook prints at session start, and a door hook shows the tagged lessons for the action about to run. When either is missing -> install both; one without the other leaves lessons out of sight at action time.
   Why: A rule printed once is not in front of the agent when it acts.
3. S3 Pre-compaction handoff. A hook writes the handoff (open rows, claims, decisions, next step) before the context compacts. When absent -> add it.
   Why: A summary written after the loss is thinner.
4. S4 Per-prompt state line. Each prompt carries one line of live state: time, open rows, reds. When absent -> add a prompt hook that prints it.
   Why: State read fresh beats state remembered.
5. S5 Model and effort pinned. The settings name the model and the effort level, per model if they differ. When unpinned -> pin them; a default may change silently.
   Why: A silent default change is an untracked change of behaviour.
6. S6 Fresh session at the boundary. A session that passed 3 compactions or 300 MB of transcript restarts from the handoff at the next task boundary. When over -> restart.
   Why: Old sessions drift and slow.
7. S7 Stop hooks are few and short: at most 3 synchronous Stop hooks of 20 seconds or less each. When over -> make one async, merge two, or delete one.
   Why: Stop hooks run at every turn end; their cost multiplies.
8. Run the seven checks as one command and read the result as 7 booleans. When fewer than 7 are true -> fix the first false at once.
   Why: A meter is read; a list is skimmed.
9. Hold the score for 7 days before calling the setup good. When it dips -> find the cause that day.
   Why: One green read can be luck.
10. Hard limits stay few. When a hook refuses work -> its refusal text says how to change the hook and how to prove the change.
   Why: Rules that block improvements stop the loop.
11. Install the skill by copying the folder into the lead's skills path. When the install is done -> run `python <skill>/scripts/sl.py status` to confirm the package imports.
   Why: The installed copy must run.
12. Re-run the checks after every skill update. When a check regresses -> revert the update.
   Why: Updates are changes; changes need a meter.

## Anti-patterns

- Saying "setup is fine" without running the checks.
- A rules import that is a pasted copy.
- A playbook with no door hook.
- Five slow synchronous stop hooks.
- An unpinned model on a lead.
- A lead on its ninth compaction.

## Evidence

- Anthropic harness article, https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents: startup steps of git log, progress file and a baseline test.
- Anthropic context engineering, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents: compaction and notes outside the context.
- Claude Code agent teams, https://code.claude.com/docs/en/agent-teams: hooks that block a step by exit code 2.
- ACE, https://arxiv.org/abs/2510.04618: a playbook edited in deltas.

## Enforced by

- Not yet enforced: a seven-check setup command in the package - see docs/next_rows/H-setup-check.md.
- Not yet enforced: the pre-compaction writer - see docs/next_rows/H-precompact.md.
- status (scripts/superleader/status.py): the package check used by install step 11.

## Worked example

S1 true, S2 true, S3 false, S4 true, S5 true, S6 true, S7 false: the lead fixes S3 first (adds the handoff hook), then merges two Stop hooks for S7, then re-runs.
Weekly read: seven true for seven days. The setup is kept; no change.

## Quick checklist

Read before closing a pass; each line is a yes or no.

- [ ] S1 Rules imported. The lead's own instructions file imports the shared rules file by an import line?
- [ ] S2 Playbook and door. The playbook prints at session start, and a door hook shows the tagged lessons for the action about to run?
- [ ] S3 Pre-compaction handoff. A hook writes the handoff (open rows, claims, decisions, next step) before the context compacts?
- [ ] S4 Per-prompt state line. Each prompt carries one line of live state: time, open rows, reds?
- [ ] S5 Model and effort pinned. The settings name the model and the effort level, per model if they differ?
- [ ] S6 Fresh session at the boundary. A session that passed 3 compactions or 300 MB of transcript restarts from the handoff at the next task boundary?
- [ ] S7 Stop hooks are few and short: at most 3 synchronous Stop hooks of 20 seconds or less each?
- [ ] Run the seven checks as one command and read the result as 7 booleans?
- [ ] Hold the score for 7 days before calling the setup good?
- [ ] Hard limits stay few?
- [ ] Install the skill by copying the folder into the lead's skills path?
- [ ] Re-run the checks after every skill update?

## Related references

- memory-playbook.md
- fleet-health-doctor.md
- self-improvement-retro.md
- Back to the index in SKILL.md.
