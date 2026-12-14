<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-14, row t_261214120749c7d6f7):
  ASKS: exam case C6 in this file's "## The rules": the one existing rule for this situation reworded in place into one numbered command ("When <situation> -> <action>." plus an indented Why line), keeping its number 14 with rules 1-14 sequential and no second rule for this situation, the exam-case C6 marker alone directly above it exactly once, one matching "## Quick checklist" line updated not duplicated and ending in "?", a rule an agent can follow without ever seeing the exam (its situation states only the trigger and carries none of "release" or "user"; its action opens with a verb that names who the line is for and ends it at its named checks passing with a measured gain, never a release, an install, or new users adopting; beyond its own number it carries no digit, no case id and no exam word; it names no person, account, company, repository or private file; and it does not repeat the situation's wording as its own answer), and python3 -m pytest -q green with no file other than this one changed.
  BEST: the rule's content already landed and passes the pin tests/audit/test_verification_landing_c06.py at this row's HEAD 2d36206 (5 passed), and the P1 arm recorded in tests/test_reference_conflicts_1210.py (marker already on main: the row's "add" is really reword or pin, and a re-add duplicates the marker and the rule). For this row renew the note in its slot and re-prove the pin bites red on scratch mutations rather than re-applying a patch - rule 4 below: "If a check already exists, point at it."
  DATA: measured 2026-12-14 in this clone: rule 14 (line 50) reads "When a plan lists completion conditions -> name who the line is for and, where the project has no users or release yet, end the finish line at its named checks passing with a measured gain on unseen weeks, never at a release, an install, or new users adopting the work." with the marker alone on line 49 directly above it (exactly once in the file), an indented Why on line 51, rules numbered 1-14 in order, and exactly one matching checklist line (line 102) ending in "?" carrying each guarantee once. The pin measured 5 passed at 2d36206 before this edit. Mutation proof this run, each mutation applied to its target line only in a scratch pass - the note's own quote of rule 14 above is NOT the rule, so a whole-file replace hit the quote first and proved nothing until the drop-no-users-clause mutation was re-anchored to the "14. When" line itself: dropping ", where the project has no users or release yet" from rule 14 turns test_c06_rule_14_commands_finish_line_endpoint red (1 failed, 4 passed); a blank line between the marker and rule 14 turns test_c06_marker_directly_above_rule_14_with_why red (1 failed, 4 passed); the checklist line losing "unseen weeks" turns test_c06_exactly_one_matching_quick_checklist_line red (1 failed, 4 passed); endpoint wording in the situation ("...that end at a release") turns test_c06_situation_is_the_trigger_not_the_answer red (1 failed, 4 passed); renumbering 14 to 15 turns 4 tests red (4 failed, 1 passed); restoring the backup byte-identical after every mutation brought the pin back to 5 passed (md5 b243e6213f0ae6183b87189deef4428b, file unmodified per git diff). No external dated source is needed: a wording rule, not a dated fact, so the FAST and 2-year windows do not apply. git status before this edit showed only the pre-existing harness edit " M opencode.json", which stays unstaged.
  PLAN: renew this STUDY note for this row; keep the rule text, the marker, the Why line, the number 14, the checklist line and every other line unchanged; prove the pin bites red on scratch mutations, restore byte-identical and confirm green; have the checker run the pin test and the full suite; commit this file only and leave opencode.json unstaged.
  DONE-10/10: rule 14 unchanged with number 14 kept, the marker alone directly above it exactly once, exactly one matching checklist line ending in "?", the situation the trigger only (no "release", no "user") and the action opening with a verb, the pin red on each mutation and green after every restore, the pin green with no edit to it, python3 -m pytest -q green, and the diff this one file only.
-->

# Verification and landing

Done means landed and checked by something the author did not write. Evidence comes before the claim.

## When it applies

- Before any agent reports done, before a row closes, before a branch lands.
- When a result says "deployed", "fixed" or "passing" about something outside the repo.
- When a batch of branches is ready together.

## The rules

1. An agent never marks its own work done on its own word. When a result arrives -> run the row's check yourself, or have a different seat run it.
   Why: Agents mark features done early until forced to test end to end.
2. Prefer an executable check (a test, a command, a diff) over a judge model. When only a judge is possible -> treat its verdict as advice.
   Why: Judges from the same model family share biases with the author.
3. Write the check before the build and have it fail first. When a check has never failed -> it proves nothing.
   Why: A check that cannot go red is decoration.
4. For a claim about state outside the repo (deployed, running, current) read the live state. When the claim came from a log or a message -> go read the thing itself.
   Why: Messages describe the past; the thing itself is the present.
5. Review with a clean-context reviewer who has only the diff and the brief. When the author reviews its own diff -> add a second pair of eyes.
   Why: A fresh reviewer found about two bugs per change in a published run, over half severe.
6. Land READY branches through one gate: a branch needs a SEEN note and no later FIX note. When a FIX arrives after SEEN -> the branch is held.
   Why: The gate is the single door; nothing lands around it.
7. Merge the newest base into the branch, run the tests, then land. When the merge conflicts -> hand the conflict to a neutral third agent, not to either author.
   Why: Neither author is neutral about the other's change.
8. Land a batch as a queue: gate each branch, test, land the good, reject only the bad one. When a batch fails -> bisect it to find the one branch and keep the rest.
   Why: One bad branch must not block ten good ones.
9. A role with final say on termination exists: one seat decides when a row is closed. When two seats disagree -> that seat decides and writes the reason.
   Why: Termination without an owner is a known failure mode.
10. Close the row only after the landing is confirmed on the main line. When "pushed" is the only evidence -> the row stays open.
   Why: Done means landed, not "on a branch".
11. Keep the untracked-files and temp-folder check before done: the tree is clean, nothing of yours is left behind.
   Why: Leftovers cost every later agent time.
12. On a failed verification, record the failed approach in the ledger with the cause. When the same approach comes up again -> the ledger answers first.
   Why: Do not repeat what was refuted.

13. Answer the question asked first, from the instrument. When the owner asks about a machine state (did it crash or restart, is the card idle) -> read the instrument (boot time, uptime, process list, log), put the fact and its source in the first line, then the rest.

<!-- exam-case: C6 -->
14. When a plan lists completion conditions -> name who the line is for and, where the project has no users or release yet, end the finish line at its named checks passing with a measured gain on unseen weeks, never at a release, an install, or new users adopting the work.
   Why: A finish line no check in the present state can verify lets work stop at a wish instead of at evidence; gain seen only on weeks the checks saw proves nothing on unseen weeks.

## Anti-patterns

- "Tests pass" with no output pasted.
- An author who also writes the judge prompt for its own work.
- Closing a row because the branch exists.
- Landing around the gate "just this once".
- A batch rejected whole for one bad branch.
- Trusting a status message about a deploy.

## Evidence

- Anthropic harness article, https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents: agents marked features done early until made to test end to end.
- Failure study, https://arxiv.org/abs/2503.13657: verification failures about 23.5% of failures (incorrect verification 9.1%, none or incomplete 8.2%, premature termination 6.2%); a role with final say on termination gave +9.4% and a verification step +15.6%, though the authors call the gains inconsistent.
- Cognition, https://cognition.com/blog/multi-agents-working: a clean-context reviewer averaged 2 bugs per change, about 58% severe.
- Gas Town, https://raw.githubusercontent.com/gastownhall/gastown/main/README.md: a merge queue that batches, gates and bisects on failure.
- Cursor, https://cursor.com/blog/self-driving-codebases: merge conflicts handled by a neutral third agent; a separate judge and central integrator were dropped as bottlenecks.
- Judge reliability: only abstracts were read; same-family judges share bias, so use executable checks and treat the judge as advisory.

## Enforced by

- land_gate (superleader/land_gate.py): READY needs SEEN and no later FIX; verdict land or hold. (built: the kit package superleader/ at the root of the fleet kit repository)
- ready_note (superleader/ready_note.py): the READY, SEEN, FIX, LANDED notes. (built: the kit package superleader/ at the root of the fleet kit repository)
- landing_branch, landing_merge, landing_runner, landing_decide, landing_apply, landing_process, landing_queue, landing_recover: one branch per row, merge the base in, test, decide, apply, a whole queue pass, abort a stuck merge.
- review (superleader/review.py): scans a diff for faults; clean (superleader/clean.py): clean-before-done. (built: the kit package superleader/ at the root of the fleet kit repository)
- Not yet enforced: the verify gate that blocks a close without a passing check - see docs/next_rows/H-verify-gate.md.
- Not yet enforced: bisecting a failed batch - see docs/next_rows/H-lander-bisect.md.

## Worked example

Three branches are READY. The gate shows branch B has a FIX after its SEEN, so B is held; A and C land.
Row A says "deployed". The lead does not accept the message: it reads the live version from the running service and compares it with the sha on the row. They match, so the row closes.
Row C had no failing check before the fix. The lead sends it back: "show the check red first".

## Quick checklist

Read before closing a pass; each line is a yes or no.

- [ ] An agent never marks its own work done on its own word?
- [ ] Prefer an executable check (a test, a command, a diff) over a judge model?
- [ ] Write the check before the build and have it fail first?
- [ ] For a claim about state outside the repo (deployed, running, current) read the live state?
- [ ] Review with a clean-context reviewer who has only the diff and the brief?
- [ ] Land READY branches through one gate: a branch needs a SEEN note and no later FIX note?
- [ ] Merge the newest base into the branch, run the tests, then land?
- [ ] Land a batch as a queue: gate each branch, test, land the good, reject only the bad one?
- [ ] A role with final say on termination exists: one seat decides when a row is closed?
- [ ] Close the row only after the landing is confirmed on the main line?
- [ ] On a failed verification, record the failed approach in the ledger with the cause?
- [ ] Answer the question asked first, from the instrument. When the owner asks about a machine state (did it crash or restart, is the card idle)?
- [ ] Does each finish line name who it is for and, where the project has no users or release yet, end at its named checks passing with a measured gain on unseen weeks, never at a release, an install, or new users adopting the work?

## Related references

- loop.md
- delegation-briefs.md
- self-improvement-retro.md
- Back to the index in SKILL.md.
