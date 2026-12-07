# Run one agent headless on one row

Run a single agent on a single board row, with no person typing at it.
Pick the adapter for the command-line agent you have installed, build the
command from the row, check the executable exists, run it with an explicit
timeout, and read the result status. Each adapter hands its command to a
shared runner, which starts the process, enforces the timeout, captures
stdout and stderr separately, and reports `done`, `blocked` or `failed`.
You drive it all from Python, one row at a time.

## Pick an adapter

- `superleader/opencode_adapter.py` builds `[executable, "run", prompt]`.
- `superleader/claude_adapter.py` builds `[executable, "-p", prompt]`.
- `superleader/codex_adapter.py` builds `[executable, "exec", prompt]`.
- `superleader/aider_adapter.py` builds
  `[executable, "--message", prompt, "--yes"]`.

Every adapter shares the same shape: `build_command(target, ...)` turns a
row or a plain prompt string into an argv list, and `run(target, ...)`
runs that command headless. A row is a mapping with `id`, `title` and
`body` keys; its title and body become the prompt. Using a plain string
works too, when one prompt is all you have.

## Build, check, then run

Building the command first lets you inspect exactly what will run before
anything starts. Checking with `shutil.which` separates "not installed"
from "ran and failed": if `shutil.which` returns `None`, stop and fix the
installation instead of launching a run that cannot start.

```python
import shutil

found = shutil.which("opencode")
command = opencode_adapter.build_command(row, executable=found or "opencode")
```

Then pass an explicit timeout to `run`. Always pass one, even for a quick
row, so a hung agent cannot wait forever. On timeout the runner kills the
process and the status is `failed`, not a pass.

## Worked example

This example starts no real agent. It writes a small fake executable into
a temporary folder, points the adapter at that file, and runs it. The
fake prints a `RESULT:` line, which is how a real agent reports its
outcome; the runner reads that line from the captured output.

```python
import shutil
import sys
import tempfile
from pathlib import Path

from superleader import opencode_adapter

row = {"id": "r1", "title": "Fix the failing test", "body": "Run the tests first."}

with tempfile.TemporaryDirectory() as tmp:
    fake = Path(tmp) / "fake_agent"
    fake.write_text(
        "#!" + sys.executable + "\n"
        "print('fake agent ran')\n"
        "print('RESULT: done')\n",
        encoding="utf-8",
    )
    fake.chmod(0o755)

    assert shutil.which(str(fake)) is not None
    command = opencode_adapter.build_command(row, executable=str(fake))
    print(command)
    result = opencode_adapter.run(row, executable=str(fake), timeout=30)
    print(result.status)
    print(result.stdout)
```

The fake prints these lines, and the runner turns the last one into the
status:

```
fake agent ran
RESULT: done
```

So `result.status` is `"done"`. Had the fake printed `RESULT: blocked`,
the status would be `"blocked"` even on a non-zero exit. Had it printed
`RESULT: failed`, timed out, or exited non-zero with no `RESULT:` line,
the status would be `"failed"`. With no `RESULT:` line and exit code
zero, the status falls back to `"done"`. Read `result.stdout` and
`result.stderr` for what the agent actually said.

## Running a real agent

Replace the fake path with the real executable name, keep the
`shutil.which` check first, and give the row a timeout that fits the
work: short for a small fix, longer for a large one. Pass `cwd=` when the
agent must work in a particular checkout. Then act on `result.status`:

- `done` — read the output, then check and land the work as usual.
- `blocked` — read the output for what it needs, and resend or unblock it.
- `failed` — read stderr, fix the cause, and only then run it again.

Keep one row per run. That keeps the timeout, the output and the status
tied to a single piece of work, which is what makes a headless fleet
easy to check afterwards.
