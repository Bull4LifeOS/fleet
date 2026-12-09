# Run a plain shell command on one row

Some work is already a command: `make test`, a deploy script, a generator
you wrapped yourself. The plain shell adapter runs such a command on one row
with no person typing at it. It is the fallback for any agent a user has
wrapped in a command of their own, and its registry name is `shell` - that is
what a config or a command line names it. The module is
`superleader/shell_adapter.py`; it only turns a row or a prompt into a command
line, and the shared runner starts the process, enforces the timeout,
captures the two streams and reads back the status.

## What it builds

`build_command(target, ...)` returns the same shape the other adapters
return: a list of strings.

```python
shell_adapter.build_command({"id": "r1", "title": "Fix bug", "body": "make test"})
# ["sh", "-c", "Fix bug\n\nmake test"]
shell_adapter.build_command("make test --verbose")
# ["sh", "-c", "make test --verbose"]
```

The prompt becomes the last argv element. A row mapping's title and body are
joined into the command; a plain string is the command itself.
`executable=` names the shell in argv[0] when your shell lives elsewhere.
Flags a lead adds go in `extra_args`, and they join the command line - after
`-c` they would be the script's positional parameters instead.

No `RESULT:` instruction is appended to the command, unlike a prompt an agent
reads: a shell has to parse it, so prose after `make test` would be a syntax
error, and a command that exits zero is already done.

## Check the shell, then run with a timeout

Before a run, check the executable the command needs: `shutil.which`
returning `None` separates "not installed" from "ran and failed".

```python
import shutil

shutil.which("sh")
```

Always pass an explicit `timeout=30` (or whatever fits the work), even for a
quick row, so a hung command cannot wait forever. On timeout the runner kills
the command and the status is `failed`. Pass `cwd=` when the command must work
in a particular checkout, and `env=` when it needs particular variables.

## The statuses

`run(target, timeout=30)` returns a result whose `.status` is one of three
words:

- `done` - the command printed `RESULT: done`, or exited zero with no
  `RESULT:` line at all. Most plain commands print no such line.
- `blocked` - the command printed `RESULT: blocked`; the line wins even over a
  non-zero exit.
- `failed` - a non-zero exit with no `RESULT:` line, or a timeout.

Read `.stdout` and `.stderr` for what the command said, and `.returncode` for
its exit code.

## Worked example

This example starts no real agent. It writes a small fake script into a
temporary folder, checks it, and runs it through the adapter. The fake prints
a `RESULT:` line, which is how a command reports its own outcome.

```python
import shutil
import tempfile
from pathlib import Path

from superleader import shell_adapter

with tempfile.TemporaryDirectory() as tmp:
    fake = Path(tmp) / "fake_check.sh"
    fake.write_text(
        "#!/bin/sh\n"
        "echo 'fake check ran'\n"
        "echo 'RESULT: done'\n",
        encoding="utf-8",
    )
    fake.chmod(0o755)

    assert shutil.which(str(fake)) is not None
    argv = shell_adapter.build_command(str(fake))
    print(argv)
    result = shell_adapter.run(str(fake), timeout=30)
    print(result.status)
    print(result.stdout)
```

The command runs and prints its two lines, so `result.status` is `done`.
Change the fake's last line to `RESULT: blocked` and the status is `blocked`
even when the script then exits non-zero; drop the line and exit 4 and the
status is `failed`.

## Checklist

- Name the adapter `shell` when a config or a command line picks it.
- Build first with `build_command`, read the line, then run.
- Check the executable with `shutil.which` before you run.
- Always pass a `timeout`; a hung command fails, it does not pass.
- Read `.status` and `.stdout`, and fix the cause before rerunning a `failed`.