# H-verify-gate: Build the verify gate: a row may close only when a passing check run by someone other than the author is attached

## INTENT

Build the verify gate: a row may close only when a passing check run by someone other than the author is attached, so claims of done need evidence. It builds on the modules already in superleader/ and repeats none of them. Standard library only; no network except 127.0.0.1.

## OPEN ROWS

None open touch these files. Reason it is needed: The land gate checks SEEN and FIX notes but not that an independent check ran.

## DONE WHEN

- `superleader.verify_gate.verdict(notes)` returns refuse when no check note by a different actor is present.
- It returns allow when a check note with exit code 0 by a non-author exists and no later FIX note.
- A check note by the author alone is refused with a reason string.
- The test file passes with the pytest command in CHECK.

## FILES

- superleader/verify_gate.py (new)
- tests/test_verify_gate.py (new)

## CHECK

`python -m pytest -q tests/test_verify_gate.py`
