# Check your board settings before the first wake

`superleader/board_config_check.py` answers one question offline: do the board
settings you just wrote look usable? Run it right after
`superleader board init`, after editing `.superleader/config.json`, or after
naming a new token variable. A typo in the backend name, or a token variable
that is not exported, otherwise shows up as a silent fallback to the hosted
board or as a failed call on the first wake; the check names it first.

## What the check looks at

`board_config_check.problems(settings, environ=None)` returns one plain string
per problem it can prove offline, and an empty list when the selection looks
usable. It reads the settings and the mapping passed as `environ` (which
defaults to `os.environ`), stats at most the SQLite path, writes no files, and
never contacts a board. It also never puts a token value in a problem: for the
issue-tracker backend it names the environment variable, not its contents.

Because the check describes the selection, it covers each backend family by
the settings that family needs:

- `hosted` needs a board URL and an agent.
- `sqlite` needs a `db_path` a database file can be created at: not a
  directory, and not sitting under a file.
- `github` needs an owner and a repo, either as separate settings or as `repo`
  in `owner/repo` form, plus a `token_env` naming a variable that is set.

A backend name that is none of the three is reported as unknown, spelling and
all. New problems land in this same function over time, so read its docstring
for the current list rather than treating the examples on this page as the
whole of it.

## Runnable example

The example below writes a settings file in a temporary folder, the way
`board init` writes one, then checks it against an environment where the token
variable is not set. Run it from the repository root:

```python
import json
import tempfile
from pathlib import Path

from superleader import board_config_check, config

# 1. A typo in the backend name is caught before anything tries to use it.
print(board_config_check.problems(config.Settings(backend="githubb"), environ={}))

# 2. The settings `superleader board init` writes for you.
with tempfile.TemporaryDirectory() as name:
    folder = Path(name)
    (folder / "config.json").write_text(
        json.dumps(
            {"backend": "github", "repo": "owner/repo", "token_env": "MY_TOKEN"}
        ),
        encoding="utf-8",
    )
    settings = config.load(path=folder / "config.json")

    # 3. An empty mapping stands for a shell where MY_TOKEN is not exported.
    for problem in board_config_check.problems(settings, environ={}):
        print(problem)
```

It prints the problems it found: here the unknown backend, then the unset token
variable. Fix what it names and run it again. Once `MY_TOKEN` is exported in
your shell, drop the `environ` argument so the check reads that shell, and the
same call returns an empty list.

## What it does not do

The check does not open the board, does not test whether the token works, and
does not build a backend. For the five backend calls and how to choose between
them, see `docs/howto/boards.md`; `docs/QUICKSTART.md` starts the hosted demo
board.