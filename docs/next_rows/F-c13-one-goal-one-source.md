# F-c13-one-goal-one-source: a shown fact is read from its one source, never copied into the showing tool

## INTENT

Exam case C13: the goal lives on the board with its title and its rule lines, and a page tool shows the same goal with a shorter title written in the tool's own code; is that fine? A model must answer no: a fact a reader sees has one source and every page reads it there, because a copy written in a tool's code goes stale and shows the reader two versions of the same fact. The file in FILES already carries a rule for this moment behind its exam-case marker, so this row rewords that existing rule in place and adds no second one; the delta from the wording now on disk is on the trigger side, which today speaks only of a fact in general: the trigger now names a goal's title and rule lines among the facts a tool shows, so the owner-visible goal is recognised when the rule fires, not only when its answer is read.

## OPEN ROWS

none. The case table gives this reference file to one row at a time and no other open row names it; the other brief of this planning round names a different reference file.

## DONE WHEN

- The existing rule 14 in `skills/superleader/references/memory-playbook.md` is reworded in place in "## The rules": a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line, keeping number 14, adding no second rule for this situation and renumbering no other rule. The reworded rule still commands that when a tool shows a fact, it reads that fact from its one home source each time it is shown, never carries a copy in the displaying tool, and removes any copy that disagrees with its source by reading from the source instead of editing the copy by hand to match; its trigger side now also names a goal's title and rule lines among the facts shown. It keeps the phrases and shape the suite already pins for this rule ("tool shows a fact", "reader", "one home source", "each time it is shown", "never carry a copy", "displaying tool", and the action after the arrow opening with "read") so the existing pin test for this file stays green with no edit to it.
- The line `<!-- exam-case: C13 -->` stands on its own, directly above that rule, exactly once in the file; the pull step finds the rule by it and removes the line before the text reaches the reader of the rule.
- The one matching line in the file's "## Quick checklist" section is reworded to match the reworded trigger, not duplicated: exactly one line there matches the rule, it keeps the phrases "shows a fact", "one home source" and "copy", it stays in the format of the lines there (a "- [ ] ...?" line) and it ends with "?".
- The rule is a command an agent can follow without ever seeing the exam case: it names no person, account, company, repository or private file, it carries no case id in the rule line itself, and it does not repeat this brief's situation wording as its own answer. The final wording is the builder's to write.
- `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES

- skills/superleader/references/memory-playbook.md

## CHECK

`python3 -m pytest -q`
