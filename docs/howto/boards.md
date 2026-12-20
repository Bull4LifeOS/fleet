# Run the kit on a board you own

`docs/QUICKSTART.md` starts the hosted demo board. This page adds the next
step: run the kit on a board you own, with no hosted service in between. You
choose a backend once in configuration, and the rest of the kit keeps calling
the same five calls.

## The five calls

`superleader/board_backend.py` declares the shared contract, `BoardBackend`.
Every backend implements the same five calls, so a lead or an agent never
changes its code when the board changes:

- `create(...)` — add a new row and return it.
- `rows(...)` — list rows, optionally filtered by assignee or status.
- `row(id)` — return one row by its id.
- `claim(id)` — claim a row for the current agent.
- `note(id, text)` — add a note to a row.

## The switch: config

`superleader/config.py` loads settings from a JSON file (the file named by
`SUPERLEADER_CONFIG`, or the path you pass to `config.load`). Environment
variables then override the file, including `SUPERLEADER_BACKEND`,
`SUPERLEADER_AGENT`, and the backend-specific variables below. The token
itself is never stored in the file: `token_env` only names the variable that
holds it (default `SUPERLEADER_TOKEN`), and `config.token(settings)` reads it.

`config.board_from` turns the chosen `backend` setting into a board instance,
keeping the kit with the same five calls regardless of the board. The values
written by `board init` are `sqlite` and `hosted` (the retired `github` value builds
the hosted board). Unavailable optional backends and unknown backend names both
fall back to the hosted board. To switch backends, change the setting — in the
config file or with `SUPERLEADER_BACKEND` — not the callers.

## The local file board

`superleader/sqlite_board.py` stores the whole board in one SQLite file,
created on first use along with its parent folder. It needs no server, no
network, and no token. Start with the shipped init command:

```bash
superleader board init --backend sqlite --agent a1
```

This creates `.superleader/config.json` with `"backend": "sqlite"`, your
agent, and `"db_path": ".superleader/board.db"` (the default; pass
`--db-path PATH` to choose another file). The same five calls then work
directly:

```python
from superleader.sqlite_board import SqliteBoard

board = SqliteBoard(".superleader/board.db", agent="a1")
row = board.create(title="First row", assignee="a1", score=10, cost=2)
board.claim(row["id"])
board.note(row["id"], "started")
print(board.row(row["id"]))
print(board.rows(assignee="a1"))
```

Without `board init`, the environment switch is equivalent:
`SUPERLEADER_BACKEND=sqlite`, `SUPERLEADER_DB_PATH=.superleader/board.db`,
and `SUPERLEADER_AGENT=a1`. Copying that one database file copies the board.

## Switch and check

Re-run `superleader board init` with the other `--backend`, edit `"backend"`
in `.superleader/config.json`, or set `SUPERLEADER_BACKEND`; environment
values win over the file. Switching away does not delete the SQLite file, so
switching back reuses `.superleader/board.db`. Build the configured board and
list its rows to check the choice took effect:

```python
from superleader import config

settings = config.load(path=".superleader/config.json")
board = config.board_from(settings)
print(type(board).__name__)
print(board.rows())
```

Pick the local file board for an offline, single-file board you can copy with
your repository. To return to the hosted demo board, see
`docs/QUICKSTART.md`.
