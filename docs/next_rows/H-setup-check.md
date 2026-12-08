# H-setup-check: Build the seven-check setup meter S1 to S7 so a lead's setup is a row of booleans read from its files.

## INTENT

Build the seven-check setup meter S1 to S7 so a lead's setup is a row of booleans read from its files. It builds on the modules already in superleader/ and repeats none of them. Standard library only; no network except 127.0.0.1.

## OPEN ROWS

None open touch these files. Reason it is needed: The setup standard names seven checks but nothing computes them.

## DONE WHEN

- `superleader.setup_check.run(root)` returns a dict of S1 to S7 booleans.
- Each check reads files only and makes no network call.
- A fixture with a missing rules import gives S1 false and the rest unchanged.
- S7 is false when more than 3 synchronous Stop hooks or any over 20 seconds exist.
- The test file passes with the pytest command in CHECK.

## FILES

- superleader/setup_check.py (new)
- tests/test_setup_check.py (new)

## CHECK

`python -m pytest -q tests/test_setup_check.py`
