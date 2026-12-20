# How to write a hand-off brief

A hand-off brief is the short message a lead sends when it hands a row to a
builder. It carries four parts so the receiver never has to ask what is wanted,
what else is open, when it counts as done, or which files to touch. Write the
brief in current terms; do not paste a quoted block and call it intent.

## The four parts

- **INTENT** - what is wanted and why, stated in current terms. A pasted quote
  is not an intent. It needs at least twelve words to pass the linter.
- **OPEN** - the other rows and facts that touch this work, including rows in
  progress and modules that already exist. Saying a module does not exist when
  `superleader/<name>.py` is present is flagged.
- **DONE WHEN** - the exact checks that make the row done. List at least two
  checkable items (lines starting `- `, `* `, or a number with `.` or `)` such as `1.` or `2)`), or name a command in
  backticks.
- **FILES** - the files to touch. Mark a brand new file with `(new)`; a path
  marked `(new)` that already exists is flagged. End with a `CHECK:` line naming
  the command that decides the row.

`superleader/handoff.py` builds a brief from these fields in a shape that passes
`superleader/brief_lint.py` by construction, and parses that brief back into the
same fields, so every brief a lead sends is well-formed. `handoff.build` raises
`ValueError` naming the field when `intent`, `done_when`, `files` or `check` is
empty.

## The lint checks

`superleader/brief_lint.py` returns a list of problems; an empty list means the
brief is fine. A brief must carry all four parts, and each part needs at least
twenty characters of text. The linter also flags:

- an intent with fewer than twelve words (`intent is thin`);
- a `DONE WHEN` with fewer than two checkable items and no backtick command
  (`done when is thin`);
- a brief over six thousand characters (`too long: split the row`);
- a contiguous run of lines starting with `>` longer than three hundred
  characters (`a pasted quote: say the intent in current terms`);
- a `FILES` entry marked `(new)` whose path already exists, when `repo_root` is
  given (`claims new but exists: <path>`);
- an `INTENT` or `OPEN` line claiming `no <name> module exists` while
  `superleader/<name>.py` exists, when `repo_root` is given.

Run the check with:

    python3 -m superleader.brief_lint brief.md

or pass `repo_root` from code to enable the file-existence checks:

    superleader.brief_lint.lint(text, repo_root=".")

## Worked example

The following brief is the shape a lead sends. It passes `superleader.brief_lint.lint`.

```
INTENT: teach handoff.py to render a CHECK line so briefs always carry their test command
OPEN: brief_lint.py already validates the four parts; no other row touches handoff.py
DONE WHEN:
- tests/test_handoff.py passes
- the rendered brief lints clean
FILES: superleader/handoff.py, tests/test_handoff.py
CHECK: python3 -m pytest tests/test_handoff.py -q
```

## Example brief

```
INTENT: teach handoff.py to render a CHECK line so briefs always carry their test command
OPEN: brief_lint.py already validates the four parts; no other row touches handoff.py
DONE WHEN:
- tests/test_handoff.py passes
- the rendered brief lints clean
FILES: superleader/handoff.py, tests/test_handoff.py
CHECK: python3 -m pytest tests/test_handoff.py -q
```

Both forms are accepted: a heading such as `INTENT:` or a line that starts with
the label. `superleader/handoff.py` renders the colon form, which is what most
leads send.
