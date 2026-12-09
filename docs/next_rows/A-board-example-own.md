# A-board-example-own: a runnable walkthrough of an owned board

## INTENT
The shipped board example talks to the hosted demo server, so a user who wants
a board they own sees no end-to-end walkthrough of the SQLite file, the config
switch, or export and import. This row adds one runnable example that creates a
temporary SQLite board, exercises the five calls, checks the settings offline,
and moves the rows as JSON, all without a network or an account.

## OPEN ROWS
- A-board-check-doc and A-board-transfer-doc explain the same steps in prose;
  the example must call the real modules those pages name.
- A-board-doctor inspects a board file, and this example is a natural place to
  show the doctor output when that module has landed.
- A-sqlite-duplicate-id changes create behaviour the example relies on.

## DONE WHEN
- `python3 -m pytest -q tests/test_example_own_board.py` passes, running the example as a subprocess with no traceback.
- The same test proves the output names all five calls and shows an exported row count.
- `python3 -m pytest -q` stays green.

## FILES
- examples/howto_own_board.py (new)
- tests/test_example_own_board.py (new)

## CHECK
`python3 -m pytest -q tests/test_example_own_board.py && python3 -m pytest -q`
