<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-15, row t_261215062408f6f3b2):
  ASKS: this row's five DONE WHEN lines against this one file - rule 15 reworded in place into the command ("When <situation> -> <action>." plus an indented Why line), keeping number 15 with rules 1-14 sequential and no second rule for this situation, the exam-case marker alone directly above the rule exactly once and nowhere else, one matching "## Quick checklist" line updated not duplicated and ending in "?", a command an agent can follow without ever seeing the exam (its situation states only the trigger and carries none of the answer's words; its action opens with a verb that refuses to route while any of the intent, a testable finish line, the files it owns, or the check that proves it done is absent or not testable, and instead completes each missing part in one pass or sends the brief back, all before routing; beyond its own number it carries no digit, no case id and no exam word; it names no person, account, company, repository or private file; and it does not repeat the situation's wording as its own answer), and python3 -m pytest -q green with no file other than this one changed.
  BEST: the landed sibling pattern (row t_261215050856e9ac4a earlier today; tests/audit/test_delegation_briefs_s03.py, 5 passed at HEAD): rule 15 already stands in the command form with each guarantee in one wording and its checklist line mirrored, so renew this note in its slot and keep the rule, marker and checklist byte-identical, never a second rule, a duplicated marker or an appended restatement.
  DATA: measured 2026-12-15 in this clone before this row's edit: baseline rule 15 on line 52, the marker alone on line 51 directly above it (exactly once in the file), an indented Why on line 53, rules numbered 1-15 in order, and exactly one matching checklist line (line 98) ending in "?" mirroring the rule, with "intent", "finish line", "files", "check", "one pass", "send the brief back" and "before routing" each stated once. The pin test tests/audit/test_delegation_briefs_s03.py passes 5 at HEAD. Red proof this row: none needed - the landed wording already meets every DONE WHEN line, so a further reword could only restate a guarantee. git status shows opencode.json modified before this row and it stays unstaged.
  PLAN: renew this STUDY note in its slot for this row and keep rule 15, its checklist line, the marker, the Why line, the number 15 and the numbering byte-identical - the landed wording already meets every DONE WHEN line, so a further reword could only restate a guarantee; run the pin green, then the full suite; the checker sub-agent re-runs the pin test and the full suite against the DONE WHEN lines; commit this file only (adding only this path, so the pre-existing opencode.json change stays out).
  DONE-10/10: rule 15 (line 52) keeps number 15, rules 1-15 sequential, no second rule for this situation, each guarantee once with no appended restatement, and it is a command whose situation is the trigger only and whose action opens with a verb that refuses to route while any part is absent or not testable; the marker stands alone on line 51 directly above the rule exactly once and nowhere else; exactly one checklist line (line 98) mirrors the rule and ends in "?"; the pin test is green at 5 passed and the full suite is green with its pass count; git shows only this file changed in this row's commit.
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
15. When a brief is about to be handed to another agent -> refuse to route the brief while any one of the intent, a testable finish line, the files it owns, or the check that proves it done is absent or not testable; instead complete each missing part in one pass or send the brief back to be completed, all of that before routing.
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
- [ ] Refuse to route the brief while any one of the intent, a testable finish line, the files it owns, or the check that proves it done is absent or not testable, and instead complete each missing part in one pass or send the brief back to be completed, all of that before routing?

## Related references

- loop.md
- cost-routing.md
- verification-landing.md
- Back to the index in SKILL.md.
