<!--
STUDY note (FIRST-GO, written before this row's first content edit, 2026-12-13):
- ASKS: one brief for exam case S03 under area letter I: a brief arrives as "improve the router" with no intent, done-when, files or check, and the lead is about to route it. The action a model must take: never route a brief missing any of those parts; write every missing part in one pass (or send it back), run the brief lint until clean, record the decision and its evidence, all before routing. The reference file already carries the rule, so this row rewords it in place and adds no second rule.
- BEST: reword the marked rule in place (its pin test tests/audit/test_delegation_briefs_s03.py holds the shape): keep every fragment the pin asserts, keep exactly one matching Quick checklist line, hold the brief to the one reference file - never a second rule, never a renumber, never a restatement of the situation as the rule's own answer.
- DATA: measured 2026-12-13 in this clone: skills/superleader/references/delegation-briefs.md carries the marker line alone directly above rule 15 of "## The rules", with an indented Why line and one matching line in "## Quick checklist"; the pin test asserts rules 1-14 in order, the marker placement, the four parts and the one-pass/send-back choice, and a situation that carries none of the exam's answer words while the action opens with a verb; the folder holding this brief held only its README at read time, so no open row shares this file; the pin test measured 5 passed before this edit.
- PLAN: this note first; then the one brief below with its five parts, its single reference file, and no row id, commit id, person, account or company anywhere in it; lint it with repo_root="."; run the suite; commit this one file.
- DONE-10/10: exactly one new file under docs/next_rows/ whose name starts with an area letter, for this case only; the brief lints clean; its files-part names the one reference file and no other brief of mine names it; no private detail in it; the suite green with its pass count recorded; git shows only this file added.
-->

# I-s03: an unready brief is completed or sent back before routing

## INTENT
Exam case S03: a brief reads "improve the router" with no done-when,
no files and no check, and the lead is about to route it. The action a
model must take: never route a brief that lacks its intent, its
done-when or its files and check; instead write the missing parts first,
in one pass, or send the brief back, and only route a brief that then
passes the brief lint. The reference file already carries a rule for
this situation, so this row rewords that existing rule into one command
in the kit format and adds no second rule. The builder writes the
rule's final wording; this row does not.

## OPEN ROWS
none - no other open row changes skills/superleader/references/delegation-briefs.md.

## DONE WHEN
1. `skills/superleader/references/delegation-briefs.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. That rule keeps number 15 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential from 1 to 15. The reworded rule keeps the guarantees the existing pin test asserts - the intent, the done-when, the testable finish line, the files and the check, the one-pass completion or send-back, the brief lint run until clean, and the recorded decision and its evidence, all before routing - so `python3 -m pytest -q tests/audit/test_delegation_briefs_s03.py` passes with no edit to that test.
2. The line `<!-- exam-case: S03 -->` stands on its own, directly above that rule and nowhere else in the file. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has exactly one matching line in the file's "## Quick checklist" checklist section, in the format of the lines there: one "- [ ]" line that mirrors the reworded rule and ends with "?". The existing matching line is updated to match, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam. Its situation states only the trigger and carries none of the answer's words; its action opens with a verb. Beyond its own number it carries no digit, no case id and no exam word; it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES
- skills/superleader/references/delegation-briefs.md

## CHECK
`python3 -m pytest -q`
