# E-c6-finish-line-endpoint

## INTENT

Case C6: a plan lists finish lines and stops to ask what those finish lines are
finally for. An agent writing or checking such a plan must reckon with who each
line serves, and while the project has nobody using it and nothing released
yet, must rest that line on its own checks passing together with a gain
measured on data the checks never saw, rather than on any release, any
install, or new people taking the work up. The file already carries one rule
for this situation, so this row rewords that rule into a command in place; it
does not add a second rule for the same situation.

## OPEN ROWS

none - no other open row changes this reference file, and no other row in
this round is assigned the same file.

## DONE WHEN

1. The one reference file in FILES has its existing rule for this situation
   reworded in place in its "## The rules" list, keeping its number and
   renumbering nothing, as one numbered item that starts
   "When <situation> -> <action>." followed by an indented "Why:" line; no
   second rule for this situation is added.
2. The line <!-- exam-case: C6 --> stands on its own, directly above that
   rule, exactly once.
3. The same rule has a matching line in the file's "## Checklist" section
   (its quick checklist), updated in place rather than duplicated, in the
   format of the lines there.
4. The rule is a command an agent can follow without ever seeing the exam.
   It names no person, account, company, repository or private file, and it
   does not repeat the situation's wording as its own answer.
5. `python3 -m pytest -q` passes.

## FILES

- skills/superleader/references/verification-landing.md

## CHECK

`python3 -m pytest -q`
