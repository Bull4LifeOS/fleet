# E-c6: a finish line ends at its named checks and a measured gain

## INTENT
Exam case C6: a plan lists finish lines and asks where each one ends. The
required action is for every finish line to state who it is for and, where
no users or release exist yet, to end at its named checks passing with a
measured gain on weeks those checks have not seen, never at a launch or at
adoption by new users. The reference file already carries a rule for this
situation, so this row rewords that existing rule into a clear command in
the kit format and does not add a second rule. The builder writes the
rule's final wording; this row does not.

## OPEN ROWS
none - no other open row changes skills/superleader/references/verification-landing.md.

## DONE WHEN
1. `skills/superleader/references/verification-landing.md` (the one file in FILES) has its existing rule for this situation reworded in place in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. Rule 14 keeps number 14; no second rule is added for this situation and no other rule is renumbered. The reworded rule keeps the fragments the existing pin test for this rule asserts - "finish line", "name who the line is for", "named checks passing", "measured gain", "unseen weeks", "never at a release", "new users adopting" - and stays a command whose situation names the trigger only (no "release" or "user") and whose action opens with a verb.
2. The line `<!-- exam-case: C6 -->` stands on its own, directly above that rule, exactly once.
3. The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there.
4. The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, and it does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes, including the pin test for this rule with no edit to it, and no file other than the one in FILES is changed.

## FILES
- skills/superleader/references/verification-landing.md

## CHECK
`python3 -m pytest -q`