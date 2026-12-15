# I S07 repeated fault gets a check

INTENT: Close exam case S07: the same fault was corrected twice this week and the lead is running the retro, where the weak answer is another sentence written into a file. The action a model must take is to make the change a check, a hook or a test that fails when the fault returns, shown red before the fix and green after it, and to record that evidence.

OPEN ROWS: none - no other open row changes this reference file. The file already carries a rule for this situation, found by its exam-case marker, so this row rewords that rule in place and adds no second rule.

DONE WHEN:
- The one reference file in FILES carries exactly one rule for this situation in its "## The rules" list, in the kit's own format: a numbered item that starts "When <situation> -> <action>." followed by an indented "Why:" line. Search the file for the exam marker first: when the marker is present, reword that rule in place and keep its number; when it is absent, add the rule as the next number. Add no second rule for the situation and renumber no other rule.
- The line `<!-- exam-case: S07 -->` stands on its own, directly above that rule, and appears exactly once in the reference file.
- The same rule has exactly one matching line in the file's "## Quick checklist" section, in the format of the lines there and ending in "?"; reword the existing line in place rather than adding a second one.
- The rule is a command an agent can follow without ever seeing the exam. It names no person, account, company, repository or private file, carries no case id in the rule text, and does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes.

FILES: skills/superleader/references/self-improvement-retro.md

CHECK: `python3 -m pytest -q`
