<!--
STUDY note (FIRST-GO, written on this row before its first edit):
- ASKS: exam case S03 in skills/superleader/references/delegation-briefs.md:
  reword the existing rule for an unready brief in place into a command
  ("When <situation> -> <action>." plus an indented Why line), its marker
  directly above it, one matching checklist line, no second rule and no
  renumbering.
- BEST: reword the existing rule, never add a second one beside it, and
  keep every phrase the suite already pins for it so the pin test stays
  green unedited; move the refusal to route to the head of the action.
- DATA: rule 15 and its marker in the "## The rules" list, its one
  matching line in "## Quick checklist", and
  tests/audit/test_delegation_briefs_s03.py with the phrases it pins,
  all read before this edit.
- PLAN: this planner row creates this brief only. Its builder edits
  only the one reference file in FILES: reword that rule and its
  checklist line in place, then run the full suite.
- DONE-10/10: one brief file linting clean; FILES is the one reference
  file; the marker stands once directly above the reworded rule at its
  existing number; exactly one matching checklist line; the rule is a
  command with no exam detail; the full suite passes.
-->

# I-s03-never-route-as-it-stands: an unready brief is never routed as it stands

## INTENT

Exam case S03: a brief reads "improve the router" with no done-when, no files and no check, and the lead is about to route it. A lead model must never route a brief that lacks its intent, a testable finish line, its files or its check as it stands; before routing it adds each missing part itself in one pass or sends the brief back to be completed, runs the completed brief through the brief lint until it reports no problem, and records the decision and its evidence on the row or in the ledger. The reference file in FILES already carries a rule for this exact moment behind its exam-case marker, so this row rewords that one rule in place and adds no second one beside it. The delta from the wording now on disk is the order of the action: the prohibition on routing as it stands, today a trailing clause after the remedy, moves to the head of the action, so the refusal is read before the remedy and the moment before routing is where the rule bites.

## OPEN ROWS

none. The case table gives this reference file to one row at a time, and no other open row names it; the other brief of this planning round names a different reference file.

## DONE WHEN

- The existing rule 15 in `skills/superleader/references/delegation-briefs.md` is reworded in place in "## The rules": a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line, keeping number 15, adding no second rule for this situation and renumbering no other rule. The action opens with the prohibition on routing the brief as it stands, then commands the choice to add each missing part in one pass or send the brief back to be completed, to run the completed brief through the brief lint until it reports no problem, and to record the decision and its evidence on the row or in the ledger, all before routing. It keeps the phrases the suite already pins for this rule ("intent", "finish line", "files", "check", "one pass", "send the brief back", "before routing") so `tests/audit/test_delegation_briefs_s03.py` stays green with no edit to it.
- The line `<!-- exam-case: S03 -->` stands on its own, directly above that rule, exactly once in the file; the pull step finds the rule by it and removes the line before the text reaches the reader of the rule.
- The one matching line in the file's "## Quick checklist" section is reworded to carry the same refusal-first point, not duplicated: exactly one line there matches the rule, it keeps naming the intent, the finish line, the files and the check and keeps "one pass", "send the brief back" and "before routing", it stays in the format of the lines there (a "- [ ] ...?" line) and it ends with "?".
- The rule is a command an agent can follow without ever seeing the exam case: it names no person, account, company, repository or private file, it carries no case id in the rule line itself, and it does not repeat this brief's situation wording as its own answer. The final wording is the builder's to write.
- `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/delegation-briefs.md

## CHECK

`python3 -m pytest -q`
