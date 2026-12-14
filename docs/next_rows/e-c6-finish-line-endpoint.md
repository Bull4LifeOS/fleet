## INTENT

Exam case C6: a plan lists finish lines; each finish line names who it is for, and where the project has no users and no
release yet the end point of a finish line is that its named checks pass and a measured gain exists, never a release or an
install adopted by new users. The action: make the one reference file carry a rule for this situation in its "## The rules"
list, in the kit's own numbered "When <situation> -> <action>." format with an indented "Why:" line, reworded in place when
a rule for the situation already exists so no second rule is added, with the exam-case marker alone on its own line directly
above that rule and one matching "- [ ] ...?" line in the "## Quick checklist" section - so a lead ends every finish line at
its checks passing and a measured gain, and a builder refuses a done-when with no checkable item, without ever seeing the
exam.

## OPEN ROWS

none: no other open row changes skills/superleader/references/verification-landing.md, and this row's FILES name only that
file.

## DONE WHEN

- skills/superleader/references/verification-landing.md carries one rule for this situation in its "## The rules" list: a
  numbered item starting "When <situation> -> <action>." followed by an indented "Why:" line. When the file already carries
  a rule for the situation it is reworded in place and keeps its number; otherwise a new rule takes the next number. No
  other rule is renumbered and no second rule for this case is added. Check:
  `python3 -m pytest -q tests/audit/test_verification_landing_c06.py` passes.
- The line `<!-- exam-case: C6 -->` stands on its own line, directly above that rule, and occurs exactly once in the file.
  Check: `grep -c "^<!-- exam-case: C6 -->$" skills/superleader/references/verification-landing.md` returns 1.
- The "## Quick checklist" section has exactly one "- [ ] ...?" line matching that rule - naming the finish line and who it
  is for, its named checks passing, a measured gain, and never a release, an install or new users adopting - reworded in
  place and not duplicated. Check: `python3 -m pytest -q tests/audit/test_verification_landing_c06.py` passes.
- The rule is a command an agent can follow without ever seeing the exam: its situation is the trigger only (no "release"
  or "user" in the situation), its action opens with a verb, it names no person, account, company, repository or private
  file, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes with no file other than the one in FILES changed.

## FILES

skills/superleader/references/verification-landing.md

## CHECK

python3 -m pytest -q