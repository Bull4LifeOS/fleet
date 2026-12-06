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

## The switch: config and factory

`superleader/config.py` loads settings from a JSON file (the file named by
`SUPERLEADER_CONFIG`, or the path you pass to `config.load`). Environment
variables then override the file, including `SUPERLEADER_BACKEND`,
`SUPERLEADER_AGENT`, and the backend-specific variables below. The token
itself is never stored in the file: `token_env` only names the variable that
holds it (default `SUPERLEADER_TOKEN`), and `config.token(settings)` reads it.

`superleader/board_factory.py` turns the chosen `backend` setting into a board
instance (`config.board_from` delegates to it). The values written by
`board init` are `sqlite`, `github`, and `hosted`. To switch backends, change
the setting — in the config file or with `SUPERLEADER_BACKEND` — not the callers.

## Option 1: local file board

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

## Option 2: issue-tracker board

`superleader/github_board.py` stores each row as an issue in a repository you
own. Labels carry the status (`open`, `claimed`, or `done` for a closed
issue), `claim` adds the `claimed` label, and `note` posts a comment. Set
the variable named by `token_env` (default `SUPERLEADER_TOKEN`) in your
shell; never paste its value into `config.json` or code. Then run:

```bash
superleader board init --backend github --repo OWNER/REPO --agent a1
```

This creates `.superleader/config.json` with `"backend": "github"` and the
`owner` and `repo` split from `OWNER/REPO`. The environment switch is
`SUPERLEADER_BACKEND=github` with `SUPERLEADER_REPO=OWNER/REPO` (or
`SUPERLEADER_OWNER` plus `SUPERLEADER_REPO=REPO`). Direct construction reads
the token from `SUPERLEADER_TOKEN` when you do not pass one:

```python
from superleader.github_board import GithubBoard

board = GithubBoard(owner="OWNER", repo="REPO")
row = board.create(title="First row", body="details")
board.claim(row["id"])
board.note(row["id"], "started")
print(board.row(row["id"]))
print(board.rows(status="open"))
```

## Switch and check

Re-run `superleader board init` with the other `--backend`, edit `"backend"`
in `.superleader/config.json`, or set `SUPERLEADER_BACKEND`; environment
values win over the file. Switching away does not delete the SQLite file, so
switching back reuses `.superleader/board.db`. Build the configured board and
list its rows to check the choice took effect:

```python
from superleader import board_factory, config

settings = config.load(path=".superleader/config.json")
board = board_factory.build(settings)
print(type(board).__name__)
print(board.rows())
```

Pick the local file board for an offline, single-file board you can copy with
your repository. Pick the issue-tracker board when you want rows visible in a
tracker you already use. To return to the hosted demo board, see
`docs/QUICKSTART.md`.
