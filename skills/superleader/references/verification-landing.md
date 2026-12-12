<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-12, row t_26121214004357aded):
  ASKS: rule 14 reworded in place ("When <situation> -> <action>." plus an
  indented Why line) into one clear command: a plan's finish lines each
  name who the line is for and end, where no users or release exist yet,
  at their named checks passing with a measured gain on unseen weeks,
  never at a release or at new users adopting the work; one marker line
  directly above it; exactly one matching quick-checklist line; number 14
  kept, nothing renumbered, no second rule for this situation.
  BEST: reword the already-landed rule 14 in place and renew this note in
  its slot - the reword arm this file itself carries (row t_26121121524049cd45
  landed dd02060 as a second-generation reword of the same rule;
  studies/git3-sle-landing-1212.md and tests/test_reference_conflicts_1210.py
  document the pattern read 2026-12-12) - rather than adding a second rule,
  renumbering, or restating the endpoint inside the situation.
  DATA: measured this run 2026-12-12 before the edit: pin test
  tests/audit/test_verification_landing_c06.py green (5 passed) and the full
  suite green (5093 passed, 4 skipped, 312 xfailed); rule 14, its marker and
  its one checklist line already landed on this branch (ed41d45 reworded by
  row t_261212095420046ba1). Red proof this run: with "measured gain"
  removed from rule 14 the pin test fails (AssertionError: measured gain);
  the file was restored before this edit. The clause "who it serves" repeats
  "who the line is for" - the brief's asserted fragments and the C6 exam
  case's reference both name only who the line is for - so the reword drops
  it. No external dated source is needed: this is a wording rule, not a
  dated fact, so the source freshness window does not apply.
  PLAN: this file only. Renew this STUDY note; reword rule 14 to one command
  without the repeated clause; reword the one matching quick-checklist line
  to ask that command as a yes/no question; keep the marker, the Why line,
  the number and every other line unchanged. Run the pin test, then the full
  suite, then prove the diff is this file alone before committing.
  DONE-10/10: rule 14 in place with number 14 kept, marker alone directly
  above it exactly once, exactly one matching checklist line, the situation
  the trigger only (no "release", no "user") and the action opening with a
  verb, pin test green with no edit to it, no file other than this one
  changed, and python3 -m pytest -q green.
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
14. When a plan lists finish lines -> name who the line is for and, where no users or release exist yet, end it at its named checks passing with a measured gain on unseen weeks, never at a release or at new users adopting the work.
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
- [ ] Does each finish line name who it is for and, where no users or release exist yet, end at its named checks passing with a measured gain on unseen weeks, never at a release or at new users adopting the work?

## Related references

- loop.md
- delegation-briefs.md
- self-improvement-retro.md
- Back to the index in SKILL.md.
