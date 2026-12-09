# Choose an agent by its registry name

`superleader/agent_registry.py` is the one place a config or a command line
names an agent. It maps each known name to that agent's adapter module, so
naming an agent in one place is enough to build its command line or run it,
with no adapter module imported at the call site. A name the registry does
not know fails with a message that lists the names it does know, which is
the whole point of naming them here.

## The known names

Read them from the registry; never write them down as a fixed count. The
list is what to trust, because a new adapter adds a name to it and any page
that pins the count goes stale the day that lands:

```python
from superleader import agent_registry

agent_registry.list_names()
# ['opencode', 'claude', 'codex', 'aider']
```

`get_adapter(name)` turns a name into the adapter module behind it, and it
is the resolver every other entry point goes through. An unknown name
raises `ValueError`:

```
unknown agent 'codeex': known agents are opencode, claude, codex, aider
```

The message quotes the name that was tried and lists every known one, so
the typo is fixable from the error itself.

## How a name matches

A name is matched after surrounding whitespace is stripped, and
case-insensitively, so `  Claude  ` and `CLAUDE` resolve just like `claude`.
Hyphens and underscores count as the same separator and are then dropped,
so the hyphenated spellings people actually type are aliases:

- `claude-code`, `claude_code` and `Claude-Code` all resolve to `claude`.
- `open-code`, `open_code` and `Open-Code` all resolve to `opencode`.
- `codex` and `aider` are canonical; each is also its own alias.

## What a name buys you

With a name in hand, the registry's pair of entry points pass straight
through to the adapter that name resolved to:

- `build_command(name, target, executable=None, extra_args=())` returns the
  adapter's argv for `target`, which may be a board row (a mapping with
  `id`, `title` and `body`) or a plain prompt string.
- `run(name, target, ...)` hands the same arguments to the adapter's run,
  which starts the command with a `timeout` and returns its status.

A `None` executable is left out of the forwarded call, so the adapter's
default executable applies instead of `None` reaching argv. `executable`,
`timeout`, `cwd`, `env` and `extra_args` are forwarded unchanged, so the
per-adapter behaviour stays the adapter's own. Use `run` when you want the
agent actually executed; the adapter hands the command to the shared runner
that starts the process and reads the status, and a checkout without that
runner raises `RuntimeError` naming it.

## Worked example: build with a fake executable

This example starts no real agent. It writes a small fake executable into a
temporary folder, checks that it can be found, and builds the command line
that a hyphenated alias selects:

```python
import shutil
import sys
import tempfile
from pathlib import Path

from superleader import agent_registry

with tempfile.TemporaryDirectory() as tmp:
    fake = Path(tmp) / "fake_agent"
    fake.write_text(
        "#!" + sys.executable + "\n"
        "print('fake agent ran')\n",
        encoding="utf-8",
    )
    fake.chmod(0o755)

    assert shutil.which(str(fake)) is not None
    command = agent_registry.build_command(
        "claude-code", "do work", executable=str(fake)
    )
    print(command)
```

```
['<the temp folder>/fake_agent', '-p', 'do work']
```

The alias `claude-code` resolved to the `claude` adapter, so everything
after the fake executable is that adapter's shape, `-p <prompt>`. Dropping
`executable=` puts the adapter's own default name first instead.

## Checklist

- Hard-code no name list; read `agent_registry.list_names()`.
- Type the hyphenated alias if you like it — matching is lenient by design.
- On a `ValueError`, correct the name against the list it printed.
- Pass an explicit `timeout` on every run so a hung agent cannot wait
  forever.