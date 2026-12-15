<!--
STUDY note (FIRST-GO, written before any content edit on this row, 2026-12-15, row t_26121511394953adbe, next renewal turn on this file):
ASKS: The existing rule 14 for this situation reworded in place in "## The rules" (never a second rule, never a renumber) as one numbered item starting "When <situation> -> <action>." with an indented "Why:" line, the exam-case marker on its own directly above it exactly once, one matching line in the Quick checklist section updated in place rather than duplicated, a command an agent can follow without ever seeing the exam (the situation states only the trigger and carries none of "copy"/"source"/"home"/"displaying"/"drift"; the action opens with a verb and commands the single-origin read instead of restating the situation; it names no person, account, company, repository or private file), and python3 -m pytest -q green with no file other than this one changed.
BEST: Predecessor row t_2612150939420a3ed6's renewal commit 27f9abe (2026-12-15) renewed this note in its slot and kept rule 14, its marker, its Why line, its number and its checklist line byte-identical; this clone's HEAD blob 75d9bfdeebb11b8639edcf30f16288c0efaec68e carries the same rule block and the whole body below this note is byte-identical to that renewal (diff of lines 9-106 empty, measured this run); the in-tree pin tests/audit/test_memory_playbook_c13.py passes 5 tests at HEAD, measured this run; the landed renewal precedent on this reference family is the P1 reword arm: the marker already landed on main, so the row's edit is reword/pin - renew this note in its slot and keep the rule text, its marker, its Why line, its number and its checklist line byte-identical, never a re-add, see the verification-landing.md rule 14, loop.md rule 17 and delegation-briefs.md renewals and tests/test_reference_conflicts_1210.py P1.
DATA: Read and measured 2026-12-15 in this clone before this edit (file sha256 a42f2e0b8e08798ab6a1bbb1d55214bd2952eb793db1bf92628bbcf16b096b4d at HEAD blob 75d9bfdeebb11b8639edcf30f16288c0efaec68e, with the rule, marker, Why line and checklist line byte-identical to the predecessor renewal 27f9abe and to every renewal since this line's short form landed): the marker stands alone on line 49 directly above rule 14 on line 50 with its indented Why line on line 51 (exactly once in the file, the pin's line count is 1), the situation carries only the trigger, the action opens with "read" and carries the single-origin read including the board's own goal title and rule lines, rules stay 1-14 in order, and exactly one matching checklist line (line 99) ends in "?"; the pin passes 5 tests before this edit; git status --porcelain shows only the harness's own opencode.json unstaged. Mutation proof this run, each applied to its target line only and restored byte-identical after (final sha256 verified equal, pin green after restore): dropping "each time it is shown" from rule 14 red (1 failed, 4 passed); a blank line between the marker and rule 14 red (1 failed, 4 passed); "copy" inside the situation red (2 failed, 3 passed); renumbering 14 to 15 red (4 failed, 1 passed); the checklist line losing "one home source" red (1 failed, 4 passed); duplicating the marker red (1 failed, 4 passed); the pin came back to 5 passed after every restore. No external source decides this row - the brief (2026-12-15) and the in-tree pin are the deciding sources - and no FAST subject (a model, a price, an API, a free tier or an outside provider's rule) is involved, so no 60-day or 2-year freshness window supplies a source.
PLAN: Renew this note in place for this turn; keep the rule text, the marker, the Why line, the number 14, the checklist line and every other line unchanged; run the pin test and python3 -m pytest -q and record the pass count; leave the harness's own opencode.json edit unstaged; commit this one file under the row id.
DONE-10/10: rule 14 kept in place with its number, one numbered When-to-action item with an indented Why line stating the reason only, no second rule and no renumbering (rules 1-14 in order); the marker exactly once on its own directly above rule 14; the situation the trigger only (carrying none of "copy", "source", "home", "displaying" or "drift") and the action opening with "read", commanding the single-origin read and not repeating the situation's wording as its own answer; exactly one matching checklist line ending in "?"; no person, account, company, repository, exam-case id or private file in the rule; the pin green on this file's state before and after the edit with no net edit to the rule, red on each scratch mutation this run and green again after every restore (final sha256 verified equal); python3 -m pytest -q green with its pass count on the row result; the diff limited to this one file.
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
14. When a tool shows a fact to a reader -> read from its one home source each time it is shown, never carry a copy in the displaying tool.
   Why: A copy kept in a tool's code drifts stale, so the owner sees two goals where there is one.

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
- [ ] Does a tool that shows a fact to a reader read everything the owner sees from its one home source each time it is shown, including the board's own goal title and rule lines, and never carry a copy in the displaying tool?

## Related references

- self-improvement-retro.md
- setup-standard.md
- loop.md
- Back to the index in SKILL.md.
