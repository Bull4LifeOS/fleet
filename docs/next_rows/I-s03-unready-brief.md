<!--
STUDY note (FIRST-GO, written before this brief's first content edit):
  ASKS: exam case S03 - a lead about to route a vague brief with no intent, done-when, files or check must not route it as it stands; the reference file already carries a rule for this situation, so the builder row rewords that existing rule in place into one command, adds no second rule, keeps the exam marker directly above it and one matching checklist line, and names no person, account, company, repository or private file in the rule.
  BEST: reword the existing rule for this situation once, cleanly, keeping every fragment an existing test asserts for that rule, rather than adding a second rule that repeats the same command.
  DATA: read the reference file named in FILES - rule 15 stands there with the exam marker directly above it and an indented Why line, and one matching line stands in its checklist section (the section headed "## Quick checklist" in that file); the pin test tests/audit/test_delegation_briefs_s03.py asserts the marker position, the fragments named in DONE WHEN, and rules 1-14 in order. No other open row changes that file.
  PLAN: write this one brief only, holding its FILES to the one reference file; run the brief lint on it with repo_root set, then the full test suite, and hand both checks to the checker.
  DONE-10/10: lint clean, INTENT names the case, its situation and the required action without giving the rule's final wording, every DONE WHEN item is checkable, FILES names the one reference file only, and the full suite is green.
-->

## INTENT

S03: a brief reads "improve the router" with no done-when, no files and no check, and the lead is about to route it; the lead must never route a brief that lacks its intent, its done-when, its files or its check, but must write the missing parts first in one pass or send the brief back before routing.

## OPEN ROWS

none - no other open row changes skills/superleader/references/delegation-briefs.md.

## DONE WHEN

- the one reference file in FILES has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. The rule keeps number 15; no second rule is added for this situation and no other rule is renumbered. The reworded rule keeps the fragments the existing pin test for this rule asserts: it contains "intent", "finish line", "files", "check", "one pass", "send the brief back" and "before routing"; the situation before the arrow carries none of the answer's wording; and the action opens with a verb.
- the line `<!-- exam-case: S03 -->` stands on its own, directly above that rule, exactly once in the file. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
- the same rule has exactly one matching line in the file's checklist section (the section headed "## Quick checklist" in this file), in the format of the lines there: a "- [ ] ...?" line carrying the intent, finish line, files and check. The existing matching checklist line is reworded to match the rule, not duplicated.
- the rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes, including the existing pin test for this rule (`tests/audit/test_delegation_briefs_s03.py`) with no edit to it, and no file other than the one in FILES is changed.

## FILES

skills/superleader/references/delegation-briefs.md

## CHECK

`python3 -m pytest -q`
