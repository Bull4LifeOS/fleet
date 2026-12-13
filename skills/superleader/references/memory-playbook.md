<!--
STUDY note (FIRST-GO, written before any content edit on this row, 2026-12-13, row t_2612130931302bd8fa):
ASKS: Close exam case C13 in this one file: reword the existing rule 14 in place (never a second rule, never a renumber) into a command an agent can follow without ever seeing the exam, the marker alone directly above it, one matching Quick checklist line in the format there, rules 1-14 unrenumbered, and the full suite green.
BEST: The landed sibling pattern on this reference family (cost-routing.md rule 14; verification-landing.md rule 14) and this file's own pin test: the situation carries only the trigger and none of the answer's own words, the action opens with the verb "read", every pinned fragment appears, the indented Why line states the reason only, and the checklist line mirrors the rule as one question ending in "?".
DATA: Read 2026-12-13: this file at HEAD already carries the marker directly above rule 14, rule 14 with its Why line, and one matching checklist line; the pin test tests/audit/test_memory_playbook_c13.py passes today (5 tests, run before this edit) and asserts rules 1-14 in order, marker placement exactly once, the single-source fragments, the checklist shape, that the situation carries none of "copy"/"source"/"home"/"displaying"/"drift", the verb-led action, and no exam or private identity in the rule. The brief's INTENT names "owner", "show time", "two goals" and "displaying tool's code"; the reword keeps the pinned fragments and adds those so the rule commands the single-source read the brief asks for. No external source decides this row: the brief and the in-tree pin are the deciding sources, and no FAST subject (model, price, API or rule of an outside provider) is involved.
PLAN: Renew this note in place; reword rule 14, its Why line and the matching checklist line to carry the brief's owner/show-time/two-goals/displaying-tool's-code wording while keeping every pinned fragment and the marker; run the pin test and the full suite.
DONE-10/10: marker exactly once directly above rule 14; one numbered When-to-action item with an indented Why line stating the reason only; situation carrying none of "copy", "source", "home", "displaying" or "drift"; exactly one matching checklist line ending in "?"; rules 1-14 in order; no person, account, company, repository, exam-case id or private file in the rule; full suite green with its pass count recorded; the diff limited to this one file.
-->

# Memory and playbook

What the lead knows must live outside the context, in small edited lines that reach the agent at the moment it acts.

## When it applies

- At session start, after a compaction, and whenever an agent is corrected.
- When a lesson is learned and must not be lost.
- When a memory file grows long.

## The rules

1. Keep state outside the context: a progress file, a ledger, a handoff, all in git or on the board. When the context compacts -> resume from the files, not from a summary alone.
   Why: Notes outside the window survive; the window does not.
2. Write a handoff before a compaction: open rows, claims, last decisions, next step, facts only. When a compaction is near or just happened -> the handoff is the first thing read.
   Why: A summary written after the loss is thinner than one written before.
3. Keep the playbook as one line per lesson, in the form "when X -> do Y", with a date and a source. When a lesson changes -> edit that one line in place.
   Why: Incremental edits keep detail; full rewrites lose it.
4. Never rewrite the whole playbook. When asked to "tidy" it -> apply deltas only: add a line, sharpen a line, delete a line proved wrong.
   Why: Rewriting causes brevity bias and context collapse, which dropped detail in a published study.
5. Tag every line that governs an action with the action class (spawn, land, delete, dm, row, install and so on) and show the tagged lines at the moment of that action. When a line has no tag -> it never reaches the door, so tag it the same turn.
   Why: A rule printed once at session start is not in front of the agent when it acts.
6. Log when a shown rule was ignored. When the same line is ignored twice -> turn it into a hook or a test.
   Why: Ignored rules are the signal that prose failed.
7. Print the playbook at session start and keep it short enough to read. When it passes a screen or two of live lessons -> move old ones to an archive file and keep a pointer.
   Why: A playbook nobody reads is not a playbook.
8. Retrieve just in time: keep a pointer, load the file when needed. When a fact is in a file -> store the path, not the content.
   Why: Pointers keep the context small.
9. Write a sub-agent's result as a short summary of one to two thousand tokens, not the full trace. When detail is needed -> link the trace.
   Why: Condensed returns keep the lead's window useful.
10. Keep memory small and live: only facts that are still true. When a fact is stale -> delete it; a stale fact is worse than none.
   Why: An old fact acted on is an error with confidence.
11. Before building, look up what is already known: the ledger of failed approaches, the memory, the artifacts. When the lookup is unhealthy -> skip it with one note.
   Why: Do not redo refuted work.
12. Record the ONE fact the next agent needs when a row closes: the cause, or the trap.
   Why: A closing note is the cheapest handoff.

13. A decision made yesterday is a file today. When a decision changes where something runs, who owns it or what is kept -> write it in the plan or ledger file the same turn and read it at the next wake; never rebuild it from memory.

<!-- exam-case: C13 -->
14. When a tool shows a fact to a reader -> read every fact shown to the owner from its one home source at show time, each time it is shown, including the board's own goal title and rule lines; never carry a copy in the displaying tool's own code, and no copy carried in the displaying tool's code, so a page tool shows the board's own goal title and rules, never a copy written in a tool's code or a shorter title written in the tool's own code, and a stale copy leaves the owner looking at two goals.
   Why: A copy kept in a tool's code drifts stale, so an owner sees two versions of the same goal and two goals; the board's own title and rules are the one source.

## Anti-patterns

- Rewriting the whole memory file "for clarity".
- A playbook line with no action class.
- A handoff that is a story instead of facts.
- Memory that holds yesterday's status as if current.
- Loading every file at session start.
- Keeping a lesson only in the chat.

## Evidence

- ACE, https://arxiv.org/abs/2510.04618: incremental delta updates to a context playbook gave +10.6% on agent tasks and +8.6% on finance tasks; the named failure modes are brevity bias and context collapse from rewriting.
- Anthropic context engineering, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents: compaction, structured notes, sub-agent summaries of one to two thousand tokens, just-in-time retrieval.
- Anthropic harness article, https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents: a progress file and git history as the memory between sessions.
- Cognition, https://cognition.com/blog/dont-build-multi-agents: share full traces so decisions are consistent.

## Enforced by

- handoff (superleader/handoff.py): renders a handoff that passes the brief lint. (built: the kit package superleader/ at the root of the fleet kit repository)
- ledger (superleader/ledger.py): failed approaches with a do-not-repeat lookup; verdicts refuted or kept. (built: the kit package superleader/ at the root of the fleet kit repository)
- Not yet enforced: a pre-compaction handoff writer - see docs/next_rows/H-precompact.md.
- Not yet enforced: a pass-only ledger and a delta-only playbook edit check - see docs/next_rows/H-pass-ledger.md.
- Not yet enforced: the setup check for the door hook and playbook print (S2, S3) - see docs/next_rows/H-setup-check.md.

## Worked example

A compaction is near. The lead writes the handoff: three open rows, two claims, the decision on row R5 and the next step. After the compaction the first read is that file.
A habit is corrected twice. The lead adds one tagged line to the playbook ("when closing a row -> read the live state, tag: row") and does not touch the other lines.
A proposed rewrite of the playbook is refused; a delta is applied instead.

## Quick checklist

Read before closing a pass; each line is a yes or no.

- [ ] Keep state outside the context: a progress file, a ledger, a handoff, all in git or on the board?
- [ ] Write a handoff before a compaction: open rows, claims, last decisions, next step, facts only?
- [ ] Keep the playbook as one line per lesson, in the form "when X -> do Y", with a date and a source?
- [ ] Never rewrite the whole playbook?
- [ ] Tag every line that governs an action with the action class (spawn, land, delete, dm, row, install and so on) and show the tagged lines at the moment of that action?
- [ ] Log when a shown rule was ignored?
- [ ] Print the playbook at session start and keep it short enough to read?
- [ ] Retrieve just in time: keep a pointer, load the file when needed?
- [ ] Write a sub-agent's result as a short summary of one to two thousand tokens, not the full trace?
- [ ] Keep memory small and live: only facts that are still true?
- [ ] Before building, look up what is already known: the ledger of failed approaches, the memory, the artifacts?
- [ ] A decision made yesterday is a file today. When a decision changes where something runs, who owns it or what is kept?
- [ ] Does a tool that shows a fact to a reader read every fact shown to the owner from its one home source at show time, each time it is shown, including the board's own goal title and rule lines, and carry no copy in the displaying tool's own code and no copy carried in the displaying tool's code, so a page tool shows the board's own goal title and rules and never a copy written in a tool's code or a shorter title written in the tool's own code, and a stale copy leaves the owner looking at two goals?

## Related references

- self-improvement-retro.md
- setup-standard.md
- loop.md
- Back to the index in SKILL.md.
