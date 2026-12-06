# How to land a row branch

Landing takes one finished row from a branch of its own to code on `main`,
with tests and a note gate in between. There is no single land command yet:
you wire the landing modules together, in this order. The steps name only
modules in this repository:

- `superleader/landing_queue.py` - JSON queue of waiting rows (branch, worktree, sha, status).
- `superleader/landing_branch.py` - creates or reuses the row branch and worktree; records them in the queue.
- `superleader/landing_merge.py` - merges the newest `main` into the row branch.
- `superleader/landing_runner.py` - runs the tests in the worktree; names the first failing test.
- `superleader/land_gate.py` - turns `SEEN:`/`READY`/`FIX` notes into a `land` or `hold` verdict.
- `superleader/landing_decide.py` - combines the test result and the gate into `land`, `send_back` or `hold`.
- `superleader/landing_apply.py` - merges a decided-land branch into a clean `main` checkout and records the landed sha.

## 1. Queue the row and create its branch

```python
from pathlib import Path

from superleader import landing_branch, landing_queue

queue_path = Path("landing_queue.json")
created = landing_branch.create(Path.cwd(), row="my-row", queue=queue_path)
worktree = Path(created.worktree)
```

`create` defaults the branch to `row/<row>` and the worktree to a sibling
`worktrees/` directory next to your checkout, and writes the queue record
for you. Re-running it reuses the existing branch and worktree. Only enqueue
by hand, with `landing_queue.enqueue(queue_path, row=..., branch=...,
worktree=..., status="queued")`, when they already exist.

The builder commits in that worktree - never in the shared checkout - and
posts its notes on the row. Record the head before merging, for recovery:

```sh
git -C <worktree> rev-parse HEAD
```

## 2. Merge the newest main into the row branch

```python
from superleader import landing_merge

merged = landing_merge.merge(worktree, branch=created.branch, main="main")
merged.status     # "merged", "up-to-date" or "conflict"
merged.conflicts  # conflicting file paths, empty unless status is "conflict"
```

Do this before testing: merging `main` can break the row, and a merge commit
moves the branch head. If the status is `conflict`, stop - do not run tests
on a half-merged tree. Recover as described at the end of this page.

## 3. Run the row's tests in its worktree

```python
from superleader import landing_runner

result = landing_runner.run_tests(worktree, timeout=300)
result.passed        # True only on exit code 0, in time
result.failing_test  # first failing test nodeid, e.g. "test_x.py::test_y"
result.timed_out     # True when the timeout killed the run
```

The default command is `python -m pytest -q`; from the shell,
`python3 -m superleader.landing_runner <worktree> --timeout 300` does the
same and exits non-zero on failure. A timeout is a failure, not a pass.

## 4. Refresh the evidence, then let the gate judge the notes

Step 2 may have moved the head, so append fresh evidence (oldest first) for
the current head from `git -C <worktree> rev-parse HEAD`:

```python
from superleader import ready_note

notes = [
    {"note": ready_note.seen("tests pass after merging main")},
    {"note": ready_note.ready(created.branch, head)},
]
```

`superleader/ready_note.py` writes `SEEN: <evidence>` and
`READY <branch> <sha>`. `superleader/land_gate.py` then lands only when all
of these hold for the newest `READY`:

- a `SEEN:` note sits between the previous `READY` and this one, or an earlier
  `READY` of the same sha already had one - a new sha needs its own `SEEN:`;
- no `FIX` note came after that `READY`;
- the `READY` sha matches the branch head, when a head sha is supplied (a
  prefix of at least seven characters counts).

Anything else is a `hold` (`no READY`, `no SEEN before READY <sha>`,
`FIX after READY`, a sha mismatch).

## 5. Decide: land, send back, or hold

```python
from superleader import landing_decide

record = next(r for r in landing_queue.list(queue_path) if r["row"] == "my-row")
decision = landing_decide.decide(
    notes, test_result=result, board=board, row=record, head_sha=head
)
decision.status  # "land", "send_back" or "hold"
```

Pass the test result as the `test_result=` keyword. `board` is optional: a
board object with a `note(row_id, text)` method. The three outcomes:

- **Tests failed** - `send_back`. With a board, the row gets a
  `FIX: <failing_test>` note naming the first failing test (or
  `FIX: tests failed` when none is named, as on a timeout). The builder
  fixes the work in the same worktree, posts fresh notes, and you restart
  at step 2, merging the newest `main` again before re-testing.
- **Tests passed, gate holds** - `hold`, reason in `decision.reason`. Do not
  merge. Get the missing evidence (usually a `SEEN:`, or a fresh `READY`
  naming the current head), then decide again.
- **Tests passed, gate lands** - `land`. Nothing has merged yet; step 6
  refuses to run until this decision says `land`.

## 6. Apply the decision: merge into main

```python
from superleader import landing_apply

applied = landing_apply.apply_land(
    Path.cwd(), branch=created.branch, decision=decision,
    row="my-row", queue=queue_path,
)
applied.ok           # True only when the merge landed and verified
applied.landed_sha   # new main HEAD, also recorded in the queue as sha
applied.status       # "landed", "conflict", "refused" or "failed"
applied.reason       # why a refusal, conflict or failure happened
```

`apply_land` checks first: the decision must say land, the checkout must be
on `main`, and it must be completely clean - otherwise it refuses and
changes nothing. On a clean merge it verifies the row head is an ancestor
of the new main head, records the landed sha in the queue
(`status="landed"`, `row_sha` preserved), so you need not dequeue the row.
Then re-run `python3 -m pytest -q` on `main` as cheap insurance.

## Recovering a stuck merge

The two merges recover differently. A conflicting step 2
(`landing_merge.merge`) leaves the worktree mid-merge, files in
`merged.conflicts`. Abort to the pre-merge head from step 1 rather than
committing a half-merged tree:

```sh
git -C <worktree> status --short                          # AA shared.txt, say
git -C <worktree> diff --name-only --diff-filter=U        # the conflicting files
git -C <worktree> merge --abort
git -C <worktree> status --porcelain                      # prints nothing
git -C <worktree> rev-parse HEAD                          # the pre-merge head again
```

Send the row back naming the conflicting files; the builder resolves the
overlap, commits, posts fresh notes for the new head, and you restart at
step 2. If you resolve them yourself, finish with `git -C <worktree> merge
--continue`, re-run step 3, refresh step 4, then decide - the head moved,
so the old `READY` no longer matches. Avoid a hard reset: it can discard
uncommitted work and hides which files conflicted.

A conflicting step 6 needs no manual recovery: `landing_apply` aborts its
own merge, leaving `main` clean and unchanged, nothing recorded as landed,
`applied.status` `"conflict"` and the files in `applied.conflicts`. Send
the row back with those files named and restart at step 2. A `refused`
result is not a conflict - fix the named cause (non-land decision, wrong
branch, dirty `main`) and apply again.

## Checklist

- Queue record exists, with this row's branch and worktree.
- Merge status is `merged` or `up-to-date`, never `conflict` at test time.
- Tests passed in the worktree, without timing out.
- A `SEEN:` precedes the newest `READY`, the `READY` names the current head,
  and no `FIX` follows it.
- Decision is `land`, not `send_back` or `hold` (see step 5).
- Apply result is `landed`, the suite passes on `main` after, and the queue
  item says `status="landed"` with the new main sha.
