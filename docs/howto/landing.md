# How to land a row branch

Landing takes one finished row from its own branch to `main`, with tests and
a note gate in between. There is no single land command: you wire the
landing modules together, in this order. The steps name only modules in
this repository:

- `superleader/landing_queue.py` - JSON queue of waiting rows (branch, worktree, sha, status).
- `superleader/landing_runner.py` - runs the tests in the worktree; names the first failing test.
- `superleader/ready_note.py` - writes `SEEN:` and `READY` notes from the builder's fresh evidence.
- `superleader/land_gate.py` - turns `SEEN:`/`READY`/`FIX` notes into a `land` or `hold` verdict.

## 1. Queue the row

```python
from pathlib import Path

from superleader import landing_queue

queue_path = Path("landing_queue.json")
landing_queue.enqueue(queue_path, row="my-row", branch="row/my-row",
                      worktree="../worktrees/my-row", status="queued")
```

The builder works in its own worktree, never in the shared checkout, and
posts its notes on the row. The queue record travels with the row: list it
with `landing_queue.list(queue_path)` and update its status with the same
queue calls as the work lands. A record that already exists is reused, not
duplicated; re-enqueueing the same row updates its fields.

Record the head before testing, straight from the worktree:

```sh
git -C <worktree> rev-parse HEAD
```

## 2. Run the row's tests in its worktree

```python
from superleader import landing_runner

result = landing_runner.run_tests(worktree, timeout=300)
result.passed        # True only on exit code 0, in time
result.failing_test  # first failing test nodeid, e.g. "test_x.py::test_y"
result.timed_out     # True when the timeout killed the run
```

The default command is `python -m pytest -q`; from the shell,
`python3 -m superleader.landing_runner <worktree> --timeout 300` does the
same and exits non-zero on failure. A timeout is a failure, not a pass. A
record read from the queue (with its `worktree` field) can be handed
straight to `run_tests`. If the suite fails, the builder fixes the work in
the same worktree and you re-run this step; a `FIX:` note naming the failing
test goes on the row so the gate can see it.

## 3. Refresh the evidence, then let the gate judge the notes

After any change to the head, append fresh evidence (oldest first) for the
current head from `git -C <worktree> rev-parse HEAD`:

```python
from superleader import ready_note

notes = [
    {"note": ready_note.seen("tests pass on the current head")},
    {"note": ready_note.ready(branch, head)},
]
```

`superleader/ready_note.py` writes `SEEN: <evidence>` and
`READY <branch> <sha>`; the sha is cut to its first twelve hex characters.
`superleader/land_gate.py` then lands only when all of these hold for the
newest `READY`:

- a `SEEN:` note sits between the previous `READY` and this one, or an earlier
  `READY` of the same sha already had one - a new sha needs its own `SEEN:`;
- no `FIX` note came after that `READY`;
- the `READY` sha matches the branch head, when a head sha is supplied (a
  prefix of at least seven characters counts).

Anything else is a `hold`. Ask the gate directly:

```python
from superleader import land_gate

verdict, why = land_gate.decide(notes, head_sha=head)
verdict  # "land" or "hold"
```

The gate never raises on lead or builder input: malformed notes, an empty
list, a missing `READY`, or a sha mismatch all come back as a `hold` with a
reason (`no READY`, `no SEEN before READY <sha>`, `FIX after READY`, a sha
mismatch). Landed-sha bookkeeping is the harness's landing path, which reads
the same notes and queue.

## 4. What happens on hold, and on a red suite

A `hold` is a verdict to wait for evidence, not an error. Do not land on a
held row. Get the missing evidence (usually a `SEEN:`, or a fresh `READY`
naming the current head), then ask the gate again. A `FIX` posted after the
newest `READY` means the work is being redone: the new head needs its own
`SEEN:` and `READY`, and the old ones no longer count. When the gate says
`land`, the row is checked and may proceed to land; when it says `hold`, the
row stays queued.

## Checklist

- Queue record exists, with this row's branch and worktree.
- Tests passed in the worktree, without timing out.
- A `SEEN:` precedes the newest `READY`, the `READY` names the current head,
  and no `FIX` follows it.
- `land_gate.decide` returns `land` before the row lands; a `hold` keeps it queued.
- The suite passes again on the commit that lands.
