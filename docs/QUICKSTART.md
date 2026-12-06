# Quickstart

This page gets a new user from a fresh checkout to a running fleet in a few
minutes. The SuperLeader kit is standard library only, so all you need is
Python 3.10 or newer and this repository.

## Install

Install the kit into your environment:

```bash
pip install .
```

After this, the `superleader` command is on your path and the demo board is
available as `python -m examples.demo_board`.

## Start the demo board

The demo board is an in-memory task board that speaks the same protocol as a
real board. It runs on `127.0.0.1` only, needs no account and no network.
Start it with four example rows:

```bash
python -m examples.demo_board --port 8765 --seed
```

Leave that running in its own terminal. The `--seed` flag creates four rows,
two assigned to `a1` and two to `a2`, each with a score and a cost so the
queue ranking is not trivial. Press Ctrl-C to stop the board.

## Configure the kit

Point the kit at the demo board and pick an agent identity:

```bash
export SUPERLEADER_BOARD_URL=http://127.0.0.1:8765
export SUPERLEADER_AGENT=a1
export SUPERLEADER_TOKEN=demo
```

`SUPERLEADER_TOKEN` is the demo credential `demo`; a real board uses its own
token, named by `SUPERLEADER_TOKEN_ENV` if you prefer a different variable.

## Rank the open work

```bash
cat > queue.json <<'EOF'
[{"id": "a", "score": 10, "cost": 10}, {"id": "b", "score": 4, "cost": 1}]
EOF
superleader rank queue.json
```

```
b 4.0
a 1.0
```

Rows are sorted by gain per cost, highest first; the number is that value.

## Lint a hand-off brief

```bash
cat > brief.txt <<'EOF'
INTENT: add a READY note parser to ready_note.py so every tool agrees on spelling and behavior
OPEN: SL-KIT-99 is in progress; land_gate.py already reads READY lines
DONE WHEN:
- tests/test_ready_note.py passes
- review finds nothing
FILES: superleader/ready_note.py, tests/test_ready_note.py
EOF
superleader lint brief.txt
```

A clean brief prints nothing and exits zero. A broken brief prints one problem
per line and exits one.

## Retro on a wake

```bash
cat > retro.json <<'EOF'
[{"rule": "a", "minutes_lost": 3, "ignored": false, "check": ""},
 {"rule": "b", "minutes_lost": 2, "ignored": false, "check": ""},
 {"rule": "c", "minutes_lost": 1, "ignored": false, "check": ""}]
EOF
superleader retro retro.json
```

```
check 3.0 a
check 2.0 b
check 1.0 c
```

The top three repeated faults come back, worst first, so you can turn them
into checks.

## Classify a direct message

```bash
superleader dm HELP need a hand
```

```json
{"ok": true, "kind": "HELP", "why": ""}
```

Only ask words (HELP, ANSWER, FIX, MERGE, ALARM, STOP) are allowed; status
and acknowledgements are rejected, and anything key-like is blocked.

## Read the board status

```bash
superleader status --board
```

This prints counts per status, rows waiting for a READY note too long, stale
claims, and agents with nothing assigned. Add `--agents a1,a2` to include the
no-work check.

## Use your own board

The kit talks to any board that implements the five endpoints the demo board
implements:

- `GET /api/v2/tasks` (optional `assignee` and `status` query filters)
- `GET /api/v2/tasks/{id}`
- `POST /api/v2/tasks`
- `POST /api/v2/tasks/{id}/claim`
- `POST /api/v2/tasks/{id}/update`

Set `SUPERLEADER_BOARD_URL` to that board's base URL and provide its token
through the variable named by `SUPERLEADER_TOKEN_ENV`. Everything else in this
quickstart works unchanged.
EOF