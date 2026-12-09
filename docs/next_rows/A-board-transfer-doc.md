# A-board-transfer-doc: show how to move rows between owned boards

## INTENT
`superleader.board_transfer` can export every row to JSON and import it into
another backend through the same five calls, but a user who owns a board has no
page that names the module or the file shape. Moving work from a local SQLite
file to an issue-tracker board must be possible without reading the source.
This row adds that how-to page with a runnable, offline example and a test.

## OPEN ROWS
- A-board-check-doc is the sibling settings page a user reads before moving.
- A-board-doctor inspects a stored board file that a transfer may read.
- A-sqlite-duplicate-id guarantees an import into a target board cannot reuse
  an existing id by overwriting a row.

## DONE WHEN
- `python3 -m pytest -q tests/test_docs_board_transfer.py` passes, checking the page names `export_rows` and `import_rows` and shows a runnable example.
- The page contains no external URL and a word count between 250 and 700.
- `python3 -m pytest -q` stays green.

## FILES
- docs/howto/board-transfer.md (new)
- tests/test_docs_board_transfer.py (new)

## CHECK
`python3 -m pytest -q tests/test_docs_board_transfer.py && python3 -m pytest -q`
