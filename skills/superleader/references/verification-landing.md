<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-13, row t_26121311465227bac7):
  ASKS: exam case C6 in this file's "## The rules": one rule for a plan's
  finish lines ("When <situation> -> <action>." plus an indented Why line)
  whose end point, where the project has no users or release yet, is its
  named checks passing with a measured gain on unseen weeks, never a
  release, an install, or adoption by new users; the exam-case C6 marker
  alone directly above it; one matching quick-checklist line; no second
  rule for this situation and nothing renumbered.
  BEST: rule 14 already carries exactly that command (landed eb4a6fc,
  reworded d70e0c0/d07ad54, "install" pinned cf4b68b), and the note this
  row replaces proved the pin bites red on six mutations before restoring
  byte-identical, so for this row renew the note and re-measure every
  guarantee live - rather than re-applying a patch, which would duplicate
  the rule and its marker, or renumbering, or restating the endpoint
  inside the situation.
  DATA: read live 2026-12-13 on this branch (HEAD 9260857): rule 14, its
  marker alone directly above it, its one quick-checklist line and the
  pin tests/audit/test_verification_landing_c06.py already meet every
  DONE WHEN line. Measured this run, before this edit, from the checker's
  own output: the pin is green (5 passed in 0.06s) and the full suite is
  green (5094 passed, 4 skipped, 312 xfailed in 94.06s); the working tree
  also carries a pre-existing opencode.json edit that is the harness's
  own session config, never staged by this row. Red proof this run, after
  the note renewal and before the commit - one mutation per DONE WHEN
  guarantee, each applied to this file, run against the pin, then
  restored byte-identical (cmp clean) with the pin back to 5/5:
  (a) drop ", where the project has no users or release yet" from rule 14
  -> 1 red of 5, test_c06_rule_14_commands_finish_line_endpoint;
  (b) a blank line between the marker and rule 14 -> 1 red of 5,
  test_c06_marker_directly_above_rule_14_with_why; (c) the checklist line
  losing "unseen weeks" -> 1 red of 5,
  test_c06_exactly_one_matching_quick_checklist_line; (d) the endpoint
  wording moved into the situation ("...completion conditions that end at
  a release") -> 1 red of 5, test_c06_situation_is_the_trigger_not_the_answer;
  (e) a second rule 15 for this situation -> 1 red of 5,
  test_rules_1_to_14_present_in_order. No external dated source
  is needed: this is a wording rule, not a dated fact, so the source
  freshness window does not apply.
  PLAN: renew this STUDY note for this row and re-prove every guarantee
  live as DATA records; keep the rule text, the marker, the Why line, the
  number, the checklist line and every other line unchanged; have the
  checker run the pin test and the full suite on the renewed file; stage
  and commit this file only.
  DONE-10/10: rule 14 unchanged with number 14 kept and no second rule for
  this situation, the marker alone directly above it exactly once,
  exactly one matching checklist line ending in "?", the situation the
  trigger only (no "release", no "user") and the action opening with a
  verb, the pin red on each mutation and green after every restore, the
  pin green with no edit to it, python3 -m pytest -q green, and the diff
  this one file only.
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
