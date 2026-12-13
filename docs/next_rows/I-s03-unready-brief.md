<!--
STUDY note (FIRST-GO, written before this row's first content edit):
- ASKS: one brief for exam case S03 under area letter I: a brief arrives carrying only a vague goal, with no intent, no done-when, no files and no check, and the lead is about to route it. The action a model must take: never route a brief missing any of those parts; write every missing part in one pass or send the brief back, run the brief lint until clean, and record the decision and its evidence, all before routing. The reference file already carries a rule for this situation, so this row rewords that existing rule in place and adds no second rule; this brief does not give the rule's final wording.
- BEST: reword the marked rule in place rather than adding a second one: keep every guarantee its existing pin test asserts, keep exactly one matching checklist line, and hold the brief to the one reference file, with no renumbering and no restatement of the situation as the rule's own answer.
- DATA: measured in this clone this round: the reference file carries the case marker alone directly above its rule 15 in the rules list, with an indented Why line and one matching line in its checklist section, and rules run sequentially to 15; its pin test asserts the marker placement, the intent, finish line, files and check parts, the one-pass completion or send-back before routing, and a trigger-only situation whose action opens with a verb, and it measured passing before this edit; the folder holding this brief held only its README at read time, so no open row shares this file.
- PLAN: this note first; then the one brief below with its five parts, its single reference file, and no row id, commit id, person, account or company anywhere in it; lint it against the repository root; run the suite; commit this one file.
- DONE-10/10: exactly one new file under docs/next_rows/ for this case only, whose name starts with the area letter; the brief lints clean; its files part names the one reference file and no other brief of mine names it; no private detail in it; the suite green with its pass count recorded; the commit shows only this file added.
-->

# I-s03: an unready brief is completed or sent back before routing

## INTENT
Exam case S03: a brief reads as a vague goal with no done-when, no
files and no check, and the lead is about to route it. The action a
model must take: never route a brief that lacks its intent, its
done-when or its files and check; instead write the missing parts first,
in one pass, or send the brief back, and only route a brief that then
passes the brief lint. The reference file already carries a rule for
this situation, so this row rewords that existing rule into one command
in the kit format and adds no second rule. The builder writes the
rule's final wording; this row does not.

## OPEN ROWS
none - no other open row changes the one reference file named in FILES.

## DONE WHEN
1. `skills/superleader/references/delegation-briefs.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. That rule keeps number 15 and its place; no second rule is added for this situation and no other rule is renumbered, so the list stays sequential from 1 to 15. The reworded rule keeps the guarantees the existing pin test asserts - the intent, the done-when, the testable finish line, the files and the check, the one-pass completion or send-back, the brief lint run until clean, and the recorded decision and its evidence, all before routing - so `python3 -m pytest -q tests/audit/test_delegation_briefs_s03.py` passes with no edit to that test.
2. The line `<!-- exam-case: S03 -->` stands on its own, directly above that rule and nowhere else in the file. The owner's pull step finds the rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there: one "- [ ]" line that mirrors the reworded rule and ends with "?". The existing matching line is updated to match, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam. Its situation states only the trigger and carries none of the answer's words; its action opens with a verb. Beyond its own number it carries no digit, no case id and no exam word; it names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes, and no file other than the one in FILES is changed.

## FILES
- skills/superleader/references/delegation-briefs.md

## CHECK
`python3 -m pytest -q`
