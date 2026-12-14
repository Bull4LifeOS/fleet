## INTENT

Exam case C6: a plan lists finish lines; each finish line names who it is for, and where the project has no users or release yet the finish line ends at its named checks passing with a measured gain, never at a release, an install, or new users adopting the work. The action: reword the existing rule for this situation in skills/superleader/references/verification-landing.md into a single command "When <situation> -> <action>." with an indented "Why:" line, keep its number with rules 1-14 sequential and no second rule for this case, place the exam-case marker on its own line directly above the rule, and add one matching "- [ ] ...?" line to the "## Quick checklist" section - so any lead can follow the rule without ever seeing the exam.

## OPEN ROWS

none: no other open row changes skills/superleader/references/verification-landing.md, and this row's FILES name only that file.

## DONE WHEN

- skills/superleader/references/verification-landing.md carries one rule for this situation in its "## The rules" list: a numbered item starting "When <situation> -> <action>." followed by an indented "Why:" line; the existing rule is reworded in place, keeps its number, rules stay 1-14 sequential with no renumbering, and no second rule for this case is added. Check: `python3 -m pytest -q tests/audit/test_verification_landing_c06.py` passes.
- The line `<!-- exam-case: C6 -->` stands on its own line directly above that rule and occurs exactly once in the file. Check: `grep -c "^<!-- exam-case: C6 -->$" skills/superleader/references/verification-landing.md` returns 1.
- The "## Quick checklist" section has exactly one "- [ ] ...?" line matching this rule (finish line, who it is for, named checks passing, measured gain, unseen weeks, never a release, an install, or new users adopting), reworded in place and not duplicated. Check: `python3 -m pytest -q tests/audit/test_verification_landing_c06.py` passes.
- The rule is a command an agent can follow without ever seeing the exam: its situation is the trigger only (no "release" or "user" in the situation), its action opens with a verb naming who the finish line is for and ends at its named checks passing with a measured gain, it names no person, account, company, repository, private file or exam id, and it does not repeat the situation's wording as its own answer.
- `python3 -m pytest -q` passes with no file other than skills/superleader/references/verification-landing.md changed.

## FILES

skills/superleader/references/verification-landing.md

## CHECK

python3 -m pytest -q
