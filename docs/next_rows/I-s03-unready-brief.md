# I-s03-unready-brief: exam case S03, an unready brief is never routed as it stands

## INTENT

Exam case S03: a brief reads "improve the router" with no intent, no testable finish line, no files and no check, and the lead is about to route it. The kit must make the lead complete the missing parts in one pass, or send the brief back to be completed, before routing it. The brief file already names the parts of a good brief, so this row rewords the existing rule for this situation into that command; it adds no second rule.

## OPEN ROWS

None. No other open row changes this reference file.

## DONE WHEN

- skills/superleader/references/delegation-briefs.md has its one existing rule for this situation reworded in place in its "## The rules" list, as one numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. The rule already present under the exam-case marker keeps its number (currently rule 15), no second rule for this situation is added, and no other rule is renumbered.
- The line `<!-- exam-case: S03 -->` stands on its own, directly above that rule, exactly once in the file.
- The reworded rule has exactly one matching line in the file's "## Checklist" section (its "## Quick checklist" list), in the format of the lines there: a `- [ ] ...?` item that mirrors the reworded rule and ends in "?". The matching line is reworded, not duplicated.
- The rule is a command an agent can follow without ever seeing the exam: before the arrow it names only the trigger, with none of the answer's words, and after the arrow it opens with a verb and commands refusing to route the brief while any one of the intent, a testable finish line, the files it owns, or the check that proves it done is absent or not testable, and instead completing each missing part in one pass or sending the brief back to be completed, all of that before routing. It names no person, account, company, repository or private file, carries no digit beyond the rule's own number and no case id or exam word, and does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/delegation-briefs.md

## CHECK

`python3 -m pytest -q`
