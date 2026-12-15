<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-15, row t_2612150939396598ec):
  ASKS: exam case C6 in this file's "## The rules". Reword the one existing rule for this situation in place into one command (no second rule, nothing renumbered): a numbered item "When <situation> -> <action>." with an indented "Why:" line, the exam-case marker alone on its own line directly above it exactly once, and exactly one matching "- [ ] ...?" line in "## Quick checklist" reworded in place, so each finish line names who it is for and, where the project has no users or release yet, ends at its named checks passing with a measured gain on unseen weeks, never at a release, an install, or new users adopting the work; the situation states only the trigger (no "release", no "user") and the action wording does not repeat the situation's wording as its own answer, the action opens with a verb and its "where the project has no users or release yet" clause qualifies the ending rather than the naming, and the rule names no person, account, company, repository or private file. The kit preamble names tools/test_study_door.py as this note's check; that tool is absent in this clone (measured 2026-12-15: tools/ holds only study_freshness_check.py), so this embedded note is the FIRST-GO record, as for every earlier row on this file.
  BEST: the landed pin tests/audit/test_verification_landing_c06.py (added by row t_261210141928ae3933, reworded in place by row t_261210193942c56807, renewed by rows t_261214120749c7d6f7, t_2612150308532e18b6, t_2612150508480ae6f1 and t_2612150623563fc22a). Its five tests measure every line of DONE WHEN: rules 1-14 in order, the marker alone directly above rule 14 with its Why line under it, the finish-line endpoint wording with an action opening "name", exactly one matching checklist line ending in "?", and the situation the trigger only with no private identity or exam marker in the rule. Rule 14 already stands on main, so this row rewords it and its checklist line in place (never re-adds them, which would duplicate the marker and the rule) and keeps every pin substring, rather than editing the pin.
  DATA: measured 2026-12-15 in this clone at branch head 85dc534 (burst/t_2612150939396598ec, HEAD == origin/main), before this row's first content edit: file 109 lines, md5 443d342ddc0dff0e5cd33975e1f1b334; rule 14 at line 50 - "When a plan sets out how its work will be judged done -> name who the line is for and, where the project has no users or release yet, end each finish line at its named checks passing with a measured gain on unseen weeks, never at a release, an install, or new users adopting the work." - marker alone on line 49 directly above it (full-line grep count = 1), indented Why on line 51, rules 1-14 in order, exactly one matching checklist line at line 102 ending in "?"; its "where the project has no users or release yet" clause sits after "and,", so it reads as a condition on naming who the line is for rather than on the ending - the one DONE WHEN-4 ambiguity this row's reword fixes; baseline pin = 5 passed (0.08s); git status shows only the harness's pre-existing opencode.json edit, which this row leaves unstaged. No dated external source decides this wording rule, so none is cited; the pin is the deciding check.
  PLAN: first renew this note in its slot with this row's id and these measurements; then reword rule 14's join to ";" so its "where the project has no users or release yet" clause qualifies the ending ("name who the line is for; where the project has no users or release yet, end each finish line at its named checks passing with a measured gain on unseen weeks, never at a release, an install, or new users adopting the work.") keeping its number, place, marker, Why line, situation and every pin substring, and reword the one checklist line in place to mirror it; re-run the pin green plus the full-line marker grep; spot-check the pin goes red on a scoped mutation of rule 14 and green again on restore; then python3 -m pytest -q green; have the checker sub-agent re-run the pin and the full suite; commit this file only (git add this file, leaving the pre-existing opencode.json edit unstaged).
  DONE-10/10: rule 14 reworded in place with its number kept and rules 1-14 in order, no second rule for this situation; the marker alone directly above it exactly once and nowhere else as a line; exactly one matching checklist line ending in "?" and mirroring the rule; the situation the trigger only (no "release", no "user", and not repeated as the action's answer) and the action opening with "name", its "where" clause qualifying the ending, naming who the finish line is for and ending it at its named checks passing with a measured gain on unseen weeks, never at a release, an install, or new users adopting the work; no person, account, company, repository or private file named in the rule; the pin green with no edit to that test; python3 -m pytest -q green; and git diff/commit showing this one file only.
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
14. When a plan sets out how its work will be judged done -> name who the line is for; where the project has no users or release yet, end each finish line at its named checks passing with a measured gain on unseen weeks, never at a release, an install, or new users adopting the work.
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
- [ ] Does each finish line name who it is for, and where the project has no users or release yet end at its named checks passing with a measured gain on unseen weeks, never at a release, an install, or new users adopting the work?

## Related references

- loop.md
- delegation-briefs.md
- self-improvement-retro.md
- Back to the index in SKILL.md.
