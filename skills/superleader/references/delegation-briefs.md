<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-13, row t_261213070137011a70):
  ASKS: S03 - a brief carrying only a vague goal, with no intent, done-when, files or check, must not be routed as it stands: complete every missing part in one pass or send the brief back, all before routing; here that means one existing rule in "## The rules" for this situation (not a second added), the marker alone directly above it, no renumbering, and one matching checklist line; the rule must be followable without the exam, name no person, account, company, repository or private file, and not repeat the situation's wording as its own answer.
  BEST: keep the existing rule 15 and its checklist line word for word (they already carry the one-pass completion or send-back, the brief lint, and the recorded decision and evidence), rather than churn wording the pin test asserts or add a second rule repeating the same command.
  DATA: read 2026-12-13 - rule 15, its marker (line 51) and its checklist line (line 98) already stand here reworded in place by predecessor row t_2612120253202a63c4 (commit be6d135) and kept word for word by predecessor rows t_261212035309bd8349 (commit eda106d), t_261212045305afbb35 (commit 4f75c7b), t_261212055254c35898 (commit efb463e), t_261212065318c9d809 (commit 2c661f4), t_261212075312d919e8 (commit adfdd9e), t_261212095436573e2a (commit 73d0822), t_261212123020b8b05e (commit 43a2505) t_26121217004707623f (commit ffdeb99), t_261213031613de3d5d (commit 6526c77), t_261213041715c50594 (commit ee566bf), t_26121305465105722f (commit 6d15f91) and t_2612130646329bd089 (commit 14cb885); re-read today against every DONE WHEN line they are clean (one numbered "When <situation> -> <action>." item with its indented Why line, situation a trigger only, the refusal to route plus the one-pass completion or send-back choice in the action, marker alone directly above rule 15 exactly once, exactly one matching checklist line ending in "?", rules sequential 1 to 15, no digit beyond the rule's own number), and the pin test tests/audit/test_delegation_briefs_s03.py passes on them (5 passed, run 2026-12-13, before this edit). No external source is used: this is an internal wording rule, not a dated fact, so no freshness window applies; the only gap for this row was a STUDY note naming this row, and rewording the already-pinned rule again is the repeat the exam's class 5 stops.
  PLAN: this file only. Update this note first, then verify rule 15, its marker and its checklist line against every DONE WHEN line unchanged, and run the pin test and python3 -m pytest -q; touch no other rule and no other file.
  DONE-10/10: rule 15 kept in place (no second rule, no renumbering), marker alone directly above it exactly once, situation is the trigger only, action opens with a verb and carries every required part, exactly one matching checklist line ending in "?", STUDY note names this row, no other file changed, and python3 -m pytest -q green.
-->

# Delegation and briefs

A brief is the only thing the receiver knows. It carries the intent, the open work, the finish line and the files, and nothing else is assumed.

## When it applies

- Before sending any row, task or message that another agent will act on.
- When an agent returned work that does not match what was wanted.
- When splitting a big goal into rows.

## The rules

1. Write the intent first, in plain current terms: what is wanted now, why, and the context that makes it actionable. Never paste an old message as the intent.
   Why: A quote without its context reads as a frozen rule, and the work changes from task to task.
2. List every other open row or decision that touches the same result. When another row touches the same screen, file or number -> name it in the brief.
   Why: Agents that do not know about each other overwrite each other.
3. State done as a checkable list of at least two items, or a command in backticks that returns pass or fail. When "done" cannot be checked -> the brief is not ready.
   Why: An agent cannot stop at the right place without a finish line it can test.
4. Name the files the row owns, mark new ones "(new)", and keep them disjoint from every open row. When two rows would need the same file -> serialise them or merge them.
   Why: One writer per file; two writers lose work.
5. Give each brief an objective, an output format, a tool guidance line, and task boundaries (what not to touch). When a boundary is missing -> add it.
   Why: Sub-agents without boundaries duplicated each other's work.
6. One row is one new module plus its test, or tests only, or one document. When a row is bigger -> split it into children, each with its own check.
   Why: Small rows finish and land; big rows stall.
7. Scale the task count to the difficulty: "generate 20 to 100 tasks" works better than "generate many" for a large goal; one agent for a simple fact.
   Why: A concrete count gives the planner a target; an open count gives either too few or too many.
8. Tell the receiver what to do when blocked: one line on the row with who unblocks it, then take the next work. Never leave the receiver waiting on a question.
   Why: Stuck agents are the largest idle cost.
9. Run the brief lint before sending. When it reports a problem -> fix the brief.
   Why: A lint is cheaper than a failed row.
10. The receiver grills the sender once before building: one numbered round of questions with its own recommended answers. The sender answers in one pass.
   Why: A single round of questions is cheap; a wrong build is not.
11. A tool description is part of the brief. When an agent uses a tool wrongly -> rewrite the tool description first.
   Why: A rewrite of tool descriptions cut task time by 40% in a published run.
12. Ask for a structured result: status, evidence, files changed, what is left. When a result arrives in prose only -> ask for the shape.
   Why: Structured results can be verified by a script; prose cannot.
13. A child never assumes the parent's state. Say what the child can see, and what it cannot.
   Why: Children that assume shared state report wrong facts.

14. When the owner's words are the source of a row -> translate them: the goal now, why, what is already done; quote nothing. When the owner asks you to add work to the plan -> you add the rows the same turn; the owner is never asked to do it.

<!-- exam-case: S03 -->
15. When a brief is about to be handed over -> refuse to route it as it stands: a vague brief is rewritten first, never routed as it is; if its intent, done-when, testable finish line, files or check is missing, either complete every missing part yourself in one pass, run the completed brief through the brief lint until it reports no problem, and record the decision and its evidence on the row or in the ledger, or send the brief back to be completed, all before routing.
   Why: A receiver cannot start well from a goal alone; the missing parts make the work checkable and bounded, and recording the decision with its evidence keeps the routing auditable afterwards.

## Anti-patterns

- "Fix the page" with no list of what part of the page.
- A brief that pastes three old messages and no intent.
- A brief with no finish line, so the agent decides when it is done.
- Two rows that both list the same file in FILES.
- A manager that over-prescribes every step and leaves the child no room.
- A child that finishes and never reports up.

## Evidence

- Anthropic research system, https://www.anthropic.com/engineering/multi-agent-research-system: vague briefs caused duplicated work; a tool-description rewrite cut task time by 40%; effort scaling guidance (one agent for simple facts, two to four for comparisons).
- Cursor, https://cursor.com/blog/self-driving-codebases: root planner with sub-planners and workers; "generate 20-100 tasks" beat "generate many"; one agent holding many roles was unreliable.
- Cognition, https://cognition.com/blog/multi-agents-working: failure modes were over-prescribing managers, children assuming shared state, and children that never report up.
- Anthropic harness article, https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents: a structured feature list the agent may only mark passing.

## Enforced by

- brief_lint (scripts/superleader/brief_lint.py) checks the four parts, thin intent, thin done-when, over-long briefs and pasted quote blocks; `python <skill>/scripts/sl.py lint FILE`.
- brief and handoff (superleader/brief.py, superleader/handoff.py) render briefs that pass lint. (built: the kit package superleader/ at the root of the fleet kit repository)
- dm_rules (superleader/dm_rules.py): a message must be an ask; acknowledgements are rejected. (built: the kit package superleader/ at the root of the fleet kit repository)
- Not yet enforced: the FILES-disjoint check across open rows - see docs/next_rows/H-files-disjoint.md.
- Not yet enforced: the effort-scaling check on the task count - see docs/next_rows/H-effort-scale.md.

## Worked example

Goal: add a retry cap to the landing queue. Bad brief: "make landing safer".
Good brief. INTENT: the landing queue retries a failing branch forever and blocks the queue; the lead wants a cap so one bad branch cannot hold the others. OPEN: another row edits the queue ranking; do not touch it. DONE WHEN: `python -m pytest tests/test_landing_retry_cap.py` passes; a test shows a branch failing 3 times is held. FILES: superleader/landing_retry_cap.py (new), tests/test_landing_retry_cap.py (new).
The lead runs lint, sees no problems, sends it, and the receiver starts at once.

## Quick checklist

Read before closing a pass; each line is a yes or no.

- [ ] List every other open row or decision that touches the same result?
- [ ] State done as a checkable list of at least two items, or a command in backticks that returns pass or fail?
- [ ] Name the files the row owns, mark new ones "(new)", and keep them disjoint from every open row?
- [ ] Give each brief an objective, an output format, a tool guidance line, and task boundaries (what not to touch)?
- [ ] One row is one new module plus its test, or tests only, or one document?
- [ ] Run the brief lint before sending?
- [ ] A tool description is part of the brief?
- [ ] Ask for a structured result: status, evidence, files changed, what is left?
- [ ] When the owner's words are the source of a row?
- [ ] When a brief is about to be handed over, did you refuse to route it as it stands, complete every missing intent, done-when, testable finish line, files and check yourself in one pass (brief lint clean, decision and evidence recorded on the row or in the ledger) or send the brief back to be completed, all before routing?

## Related references

- loop.md
- cost-routing.md
- verification-landing.md
- Back to the index in SKILL.md.
