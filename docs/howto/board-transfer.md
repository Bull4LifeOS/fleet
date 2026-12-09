# Move rows between boards you own

`superleader/board_transfer.py` moves every row off a board you own and onto
another one. Export writes the rows to one JSON file; import recreates them on
the target board through the same five calls the rest of the kit uses, so you
move work without reading either backend's source. Read
`docs/howto/boards.md` first to pick the backends; this page is the move.

## The two calls

- `export_rows(board, path)` - writes every row from `board.rows()` to `path`
  as a top-level JSON list and returns the count. Parent folders are created
  when needed, so a nested backup path works.
- `import_rows(board, path)` - reads such a file and returns the new row ids,
  in file order. Each row is recreated through the target board's `create`
  call without its source id, so the target backend generates fresh ids, and
  then its note texts are replayed through `board.note`.

Only `rows`, `create` and `note` from the shared contract in
`superleader/board_backend.py` are used, so any backend offering the five
calls is a valid source and a valid target. A backend with no `create` call
cannot receive an import.

## The file shape

One JSON list of row objects, each with a non-empty `title`, written as the
backend reported them:

```json
[
  { "title": "write the guide", "body": "cover export and import", "notes": ["started"] },
  { "title": "fix the queue", "body": "rank by gain per cost" }
]
```

Import checks the whole file before it creates anything: a file that is not a
list, an item that is not an object, or a row with no `title` raises
`ValueError` and leaves the target board untouched.

## Run the example

The example below is the whole move offline: it seeds a local SQLite board,
exports it to a nested JSON file, prints the file shape, and imports it into a
second board that already holds a row, so the new ids cannot collide. It needs
no network, no account and no token, and removes its temporary files on exit.

```python
import tempfile
from pathlib import Path

from superleader import board_transfer, sqlite_board

with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp)

    # 1. The source board: one local SQLite file you own.
    with sqlite_board.SqliteBoard(str(work / "source.db"), agent="a1") as source:
        first = source.create(title="write the guide", body="cover export and import")
        second = source.create(title="fix the queue", body="rank by gain per cost")
        source.note(first["id"], "started exploring")
        source.note(second["id"], "claimed by a1")

        # 2. Export every row to one JSON file; parents are created as needed.
        export_path = work / "backups" / "board.json"
        count = board_transfer.export_rows(source, export_path)

    print("exported %d rows to %s" % (count, export_path.name))
    print(export_path.read_text(encoding="utf-8"))

    # 3. Import into any other board that offers the five calls.
    with sqlite_board.SqliteBoard(str(work / "target.db"), agent="a1") as target:
        target.create(title="already on the target board")
        new_ids = board_transfer.import_rows(target, export_path)
        print("new ids on the target board: %s" % new_ids)
        for new_id in new_ids:
            row = target.row(new_id)
            notes = row.get("notes") or []
            print("- %s: %s (%d notes)" % (row["id"], row["title"], len(notes)))
```

Save the block as a script or paste it into a shell and run it with `python3`
from the repository root. The export file is plain JSON: keep it as a backup or
hand it to another owner.

## What travels and what does not

Note texts travel through `note`, not inside the created row, because not every
backend stores a note given to `create`. The source row's id, its tracker
number and its URL never travel: the target board assigns its own, which is
what makes an import safe against a board that already holds rows. Body,
status, assignee, score and cost are passed to `create` as they are, and labels
given as objects with a `name` are flattened to plain names. Re-running the same
`import_rows` against the same target creates a new set of rows rather than
overwriting the ones already there.

## Checklist

- Export first and read the file back; it is the contract for the import.
- Import into a board whose backend implements `create` and `note`.
- Check that `import_rows` returned the new ids before assuming the move landed.
- Keep the export file until the target board has been checked row by row.