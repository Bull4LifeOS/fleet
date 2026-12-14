# I-s03-unready-brief: an unready brief is completed or sent back before routing

## INTENT

Exam case S03: a brief reads "improve the router" with no done-when, no files and no
check, and the lead is about to route it as it stands. The kit must make the lead
refuse to route a brief that is missing its intent, its done-when, the files it owns
or the check that proves it done: the lead completes every missing part itself in
one pass, runs the completed brief through the brief lint until it reports no
problem and records the decision with its evidence, or sends the brief back to be
completed, all before routing. The reference file already carries one rule for this
situation, so this row rewords that rule into a command in place; it does not add
a second rule for the same situation. The builder writes the rule's final wording.

## OPEN ROWS

none - no other open row changes the one reference file named in FILES.

## DONE WHEN

1. The one file in FILES, `skills/superleader/references/delegation-briefs.md`, has
   its existing rule for this situation reworded in place inside "## The rules": a
   numbered item that starts "When <situation> -> <action>." followed by an indented
   "Why:" line. That rule keeps number 15 and its place; no second rule is added for
   this situation and no other rule is renumbered, so the list stays sequential from
   1 to 15. The reworded rule keeps the guarantees already pinned for it: it names
   the intent, the finish line, the files and the check, and the choice to complete
   them in one pass or send the brief back, all before routing.
2. The line `<!-- exam-case: S03 -->` stands on its own line, directly above that
   rule and nowhere else in the file, exactly once. The owner's pull step finds the
   rule by it and removes the line before the text reaches the owner's kit.
3. The same rule has exactly one matching line in the file's checklist section
   (its "## Quick checklist" heading), in the format of the lines there: one
   "- [ ]" line that mirrors the reworded rule and ends with "?". The existing
   matching line is updated to match, not duplicated.
4. The rule is a command an agent can follow without ever seeing the exam: its
   situation states only the trigger and carries none of the answer's words; its
   action opens with a verb and states the refusal to route, the completion in one
   pass or the send-back, and the before-routing timing. Beyond its own number it
   carries no digit, no case id and no exam word; it names no person, account,
   company, repository or private file; and it does not repeat the situation's
   wording as its own answer.
5. `python3 -m pytest -q tests/audit/test_delegation_briefs_s03.py` passes with no
   edit to that test, and `python3 -m pytest -q` passes with no file other than
   the one in FILES changed.

## FILES

- skills/superleader/references/delegation-briefs.md

## CHECK

`python3 -m pytest -q`
