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
`board init` are `hosted` (the value). To switch backends, change the setting — in the config file or with `SUPERLEADER_BACKEND` — not the callers.

Run ``superleader board init`` to create a board configuration file. Build the
configured board and list its rows to check the choice took effect:

```python
from superleader import board_factory, config

settings = config.load(path=".superleader/config.json")
board = board_factory.build(settings)
print(type(board).__name__)
print(board.rows())
```

Note: the ``sqlite`` and ``github`` backends have been retired; they now build
the hosted board. Use the ``hosted`` backend for the kit's default board
implementation.
