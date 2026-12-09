# Hand one row to one agent with run_row

`docs/howto/agents.md` shows the direct adapter calls. This page shows the
one call that ties a whole agent run to one board row:
`superleader/agent_run.py` claims the row, builds the prompt the agent
reads, runs a named adapter with an explicit timeout, and posts the result
back on that same row. One run, one row, one status note.

## The loop in one call

`run_row(board, row_id, agent, timeout=...)` does the loop in order:

1. The agent name is checked against `superleader/agent_registry.py`
   first, so a bad name raises before any row is claimed.
   `agent_registry.list_names()` lists the names a run may use; choosing
   the right one is the registry's job, not this call's.
2. `board.claim(row_id)` claims the row, so no other run picks up the
   same work while this one is in flight.
3. The prompt is built by `superleader/agent_prompt.py` from the row's id,
   title, body and the optional `brief` you pass, and it ends with one
   instruction: print exactly one `RESULT:` line.
4. The named adapter runs headless with your `timeout` passed explicitly,
   so a hung agent cannot wait forever.
5. The run's status is posted on the row with `board.note`, and the result
   object is returned to you.

## What lands on the row

The note is the status of this run, in the kit's spelling:

- `done` becomes a READY note. Pass `branch=` and `sha=` when the agent
  pushed a branch, and the note is the `READY <branch> <sha>` line that
  `superleader/ready_note.py` writes and the landing tools read back.
- `blocked` is posted as-is: the agent needs something, and the row says
  so.
- `failed` is posted as-is too, including when the runner itself could
  not finish. A failed run is never posted as READY.

Read the row's notes after the run: READY means check and land the work,
`blocked` means read what the agent asked for, and `failed` means read the
captured output and fix the cause. Keep one row per run: the claim, the
timeout and the status note then belong to a single piece of work, which
is what makes a headless fleet easy to check afterwards.

## Worked example

The example starts no real agent. A fake board records the claim and the
note, and a fake executable stands in for the agent CLI: it prints a
`RESULT:` line, which is how a real agent reports its outcome.

```python
import sys
import tempfile
from pathlib import Path

from superleader import agent_run


class FakeBoard:
    """A board that records claims and notes instead of talking to a server."""

    def __init__(self, rows):
        self.rows, self.claimed, self.notes = rows, [], []

    def claim(self, row_id):
        self.claimed.append(row_id)
        return dict(self.rows[row_id])

    def row(self, row_id):
        return dict(self.rows[row_id])

    def note(self, row_id, text):
        self.notes.append((row_id, text))
        return dict(self.rows[row_id])


board = FakeBoard({"r1": {"id": "r1", "title": "Fix the test", "body": "Run the tests."}})

with tempfile.TemporaryDirectory() as tmp:
    fake_agent = Path(tmp) / "fake_agent"
    fake_agent.write_text(
        "#!" + sys.executable + "\nprint('fake agent ran')\nprint('RESULT: done')\n",
        encoding="utf-8",
    )
    fake_agent.chmod(0o755)
    result = agent_run.run_row(board, "r1", "opencode", executable=str(fake_agent), timeout=30)

print("claimed:", board.claimed)
print("notes:", board.notes)
print("status:", result.status)
print(result.stdout)
```

The example prints the row the kit claimed, the note it posted, and what
the fake agent said:

```
claimed: ['r1']
notes: [('r1', 'READY')]
status: done
fake agent ran
RESULT: done
```

Had the fake printed `RESULT: blocked`, the note would be `blocked`; a
`RESULT: failed` line, or a non-zero exit with no `RESULT:` line, posts
`failed`. With a real agent installed, replace the fake path with the
executable name and keep the explicit `timeout=`.