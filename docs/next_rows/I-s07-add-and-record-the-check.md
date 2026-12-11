<!--
STUDY note (FIRST-GO, written on this row before its first edit):
- ASKS: exam case S07 in skills/superleader/references/self-improvement-retro.md:
  reword the existing rule for a fault corrected again in place into a
  command ("When <situation> -> <action>." plus an indented Why line), its
  marker directly above it, one matching checklist line, no second rule
  and no renumbering.
- BEST: reword the existing rule, never add a second one beside it, and
  keep every phrase and the shape the suite already pins for it so the
  pin test stays green unedited; make recording the evidence a second
  commanded verb in the action.
- DATA: rule 3 and its marker in the "## The rules" list, its one
  matching line in "## Quick checklist", and
  tests/audit/test_self_improvement_retro_s07.py with the phrases, the
  opening verb and the trigger limits it pins, all read before this edit.
- PLAN: this planner row creates this brief only. Its builder edits
  only the one reference file in FILES: reword that rule and its
  checklist line in place, then run the full suite.
- DONE-10/10: one brief file linting clean; FILES is the one reference
  file; the marker stands once directly above the reworded rule at its
  existing number; exactly one matching checklist line; the rule is a
  command with no exam detail; the full suite passes.
-->

# I-s07-add-and-record-the-check: a fault corrected again becomes a shipped check with its evidence recorded

## INTENT

Exam case S07: the same fault was corrected twice this week and the lead runs the retro, so what change does it make? A lead model must answer that the change is a check, a hook or a test that fails on that fault and fails when the fault returns, shown red before the fix and green after it, never a sentence or a note written into a file alone, and it must record that change with its evidence where the next retro can read it. The reference file in FILES already carries a rule for this moment behind its exam-case marker, so this row rewords that one rule in place and adds no second one beside it. The delta from the wording now on disk is in the action's second half: recording the change and its evidence, today a trailing passive clause, becomes a second imperative in the action itself, so the retro is commanded both to ship the check and to record what it fails on with its red and green outputs, not only to ship a check and hope the proof is kept.

## OPEN ROWS

none. The case table gives this reference file to one row at a time, and no other open row names it; the other brief of this planning round names a different reference file.

## DONE WHEN

- The existing rule 3 in `skills/superleader/references/self-improvement-retro.md` is reworded in place in "## The rules": a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line, keeping number 3, adding no second rule for this situation and renumbering no other rule. The action opens with the verb that ships the check, commands a check, hook or test that fails on that fault and fails when the fault returns, shown red before the fix and green after it, with a note or a sentence alone not a change, and then commands, as a second imperative, recording the change and its evidence (what the check fails on and the red and green outputs) on the row or in the ledger. It keeps the phrases and shape the suite already pins for this rule ("check", "hook", "test", "fails on that fault", "fails when the fault returns", "red before", "green after", "alone is not a change", and the action after the arrow opening with "add ") and keeps the trigger side generic, so `tests/audit/test_self_improvement_retro_s07.py` stays green with no edit to it.
- The line `<!-- exam-case: S07 -->` stands on its own, directly above that rule, exactly once in the file; the pull step finds the rule by it and removes the line before the text reaches the reader of the rule.
- The one matching line in the file's "## Quick checklist" section is reworded to carry the same record-the-evidence point, not duplicated: exactly one line there matches the rule, it keeps the phrases "check, hook or test", "repeated fault", "red before" and "green after", it stays in the format of the lines there (a "- [ ] ...?" line) and it ends with "?".
- The rule is a command an agent can follow without ever seeing the exam case: it names no person, account, company, repository or private file, it carries no case id in the rule line itself, the text before the arrow is the trigger only and not the situation's wording repeated as the answer, and the action after the arrow is a verb that ships the check, never a question about one. The final wording is the builder's to write.
- `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/self-improvement-retro.md

## CHECK

`python3 -m pytest -q`
