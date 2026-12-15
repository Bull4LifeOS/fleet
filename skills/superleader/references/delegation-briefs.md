<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-14, row t_261214183932e1e93b):
  ASKS: this row's DONE WHEN lines read against the measured file: the numbered item under the case marker in "## The rules" - rule 15 - reworded in place as one "When <situation> -> <action>." item with its indented "Why:" line, keeping number 15 and its place with the rules sequential 1 to 15 and no second rule for this situation; the marker alone directly above that rule exactly once and nowhere else; exactly one matching "## Quick checklist" "- [ ] ...?" line mirroring the reworded rule and ending in "?"; and the rule a command an agent can follow without ever seeing the exam - the situation the trigger only with none of the answer's words, the action opening with a verb that refuses the routing and then gives the one-pass completion or the send-back all of it before routing, every asserted fragment kept, no digit beyond the rule's own number, no case id, no exam word, no person, account, company, repository or private file; with the pin file and `python3 -m pytest -q` green and no file other than this one changed.
  BEST: the action-fragment pin style the S03 tests already carry (shape and fragments, never verbatim text - tests/audit/test_delegation_briefs_s03.py:13-17), so this round rewords the action after "->" in place, keeps the marker, the number, the place, the Why line and every asserted fragment, and mirrors the same wording in the single checklist line; the situation "When a brief is about to be handed to another agent" is already answer-clean, so only the action after "->" is reworded and no other rule or section is touched.
  DATA: measured 2026-12-14 in this clone before this edit at HEAD 04433be on the row branch: rule 15 at line 52 under the marker at line 51, its Why line at 53, the matching checklist line at 98 ending in "?", the rules sequential 1 to 15. Baseline runs before this edit: the pin file 5 passed; the full suite 5721 passed, 4 skipped, 408 xfailed in 71.27s. Only tests/audit/test_delegation_briefs_s03.py reads this file's content - every other mention of the path is prose in studies and dated data lines; tools/ holds one script (study_freshness_check.py) so the KIT's tools/test_study_door.py is measured absent here; docs/next_rows holds one README and names no brief for this file, so no other open row shares it; no tool anywhere strips an exam-case marker (studies/exam-marker-lifecycle-1210.md records zero removals), which the marker line's own text states as the owner's pull step. No external dated source is used: this is internal wording, not a dated fact, so no freshness window applies.
  PLAN: this file only. Renew this STUDY note for this row; reword rule 15's action after "->" in place - the situation, the marker, number 15, its place and its Why line kept, no second rule, nothing renumbered; mirror the same wording in the single checklist line; re-prove the pin bites red on a scratch mutation dropping the send-back clause and the one-pass clause, then green once restored; run the pin file and `python3 -m pytest -q`; commit this one file, with the harness's opencode.json edit reverted rather than committed.
  DONE-10/10: rule 15 reworded in place with all guarantees, the case marker alone directly above it exactly once and nowhere else, rules 1 to 15 sequential with no second rule; exactly one matching checklist line ending in "?", mirroring the rule; the rule a followable command with the trigger-only situation, the verb-first refusal action, every asserted fragment kept, no digit beyond its own number and no private or exam identity; scratch-mutation red and restored green runs recorded; the pin file and `python3 -m pytest -q` green with its pass count; git shows only this file changed.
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
15. When a brief is about to be handed to another agent -> refuse to route it as it stands while any part is missing or not testable; complete every missing part yourself in one pass - the intent, a testable finish line, the files the row owns and the check that proves it done - run the finished brief through the brief lint until it reports no problem, and write the decision with its evidence on the row or in the ledger, or send the brief back to be completed, all of it before routing.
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
- [ ] Refuse to route a brief as it stands while any part is missing or not testable, complete every missing part yourself in one pass (the intent, a testable finish line, the files the row owns, and the check that proves it done), run the finished brief through the brief lint until it reports no problem and write the decision with its evidence on the row or in the ledger, or send the brief back to be completed, all of it before routing?

## Related references

- loop.md
- cost-routing.md
- verification-landing.md
- Back to the index in SKILL.md.
