# How to read the landing event log

Every land, send-back and rollback the fleet performs is one event in the
shared append-only log, so a lead reads what happened, in order, instead of
re-deriving it from the queue afterwards. Three modules write to the log and
the rest of the kit only reads it:

- `superleader/events.py` - the log itself: one JSON line per event, appended
  in order and read back in file order.
- `superleader/landing_events.py` - records the outcome of one landing pass:
  a `row_done` per landed row, a `note` per send-back, conflict, hold or error.
- `superleader/loop.py` - records each wake: a `start` when it claims a row,
  an `idle` when it has nothing to take.
- `superleader/notice_log.py` - records each outbound notice as a `notice`
  event (that kind is registered on the log at import).

The readers - `superleader/meter.py`, `superleader/fleet_rate.py` and
`superleader/fleet_data.py` - turn that same log into the fleet reports; they
never write to it.

## The log format

`events.append(path, kind, agent, row=None, t=None, **extra)` writes one line
and `events.read(path, since=None)` returns the events in file order (a
missing file reads as `[]`, a malformed line is skipped). An unknown kind is
refused with a `ValueError` naming the allowed kinds.

```json
{"t": 1765000000.0, "agent": "agent-a", "kind": "row_done", "row": "r1"}
{"t": 1765000060.0, "agent": "agent-a", "kind": "note", "row": "r2", "outcome": "send_back", "reason": "FIX: test_row.py::test_fix"}
{"t": 1765000120.0, "agent": "agent-a", "kind": "notice", "row": "r2", "status": "sent", "text": "HELP review row r2", "reason": null}
```

Every event carries `t` (epoch seconds, current time by default), `agent`,
`kind` and `row` (the row id, `null` when the event belongs to no row). Any
further fields ride along per kind, as tabled below. The file order is the
event order.

## Each event kind, its module and its fields

| kind | emitted by | when | extra fields |
| --- | --- | --- | --- |
| `start` | `superleader/loop.py` | the wake claimed a row | none; `row` is the claimed row id |
| `end` | reserved - no kit module appends it | counted as agent activity by `meter.busy_no_gain` | - |
| `idle` | `superleader/loop.py` | the wake found nothing to take | none; `row` is `null` |
| `row_done` | `superleader/landing_events.py` | one landing result came back `landed` | none; `row` is the landed row id |
| `note` | `superleader/landing_events.py` | the result was `send_back`, `conflict`, `hold` or `error` | `outcome`, `reason` |
| `notice` | `superleader/notice_log.py` | one outbound notice was sent or refused | `status`, `text`, `reason` |

## Recording one landing pass

`landing_events.process_and_record` runs `landing_process.process_queue`
exactly as a lander would, then appends its results to the log:

```python
from superleader import landing_events

process_result, counts = landing_events.process_and_record(
    queue_path, repo, agent, events_path=events_path)
counts  # {"row_done": <landed>, "note": <send_back/conflict/hold/error>}
```

A `landed` result becomes one `row_done` event. When you already hold the
results yourself, `landing_events.record_results(results, events_path, agent)`
writes the same events without running a pass. Every other outcome becomes
one `note` event whose `outcome` is the normalised status word and whose
`reason` names the cause: `FIX: <failing test>` on a send-back, the
conflicting files on a conflict, gate wording on a hold. A result with no row
id or no outcome is skipped, a missing events path writes nothing, and an I/O
failure raises - the outcome was not recorded.

Rollbacks are in the same stream as the outcome that caused them; no kind of
their own exists. A conflicting or failed apply aborts its own merge and
leaves `main` unchanged, and the row is logged as a `note` with `outcome`
`conflict` or `error` and the reason; `landing_process` keeps such a row
queued for a retry. `superleader/landing_recover.py` is the way back from a
merge already stuck in a row worktree: it aborts the merge, returns the
worktree to its pre-merge head and sets the row back to `queued`, so the row
restarts clean on the next pass.

## Reading the stream

Point `events_path` at the log (the loaded configuration's `events_path`, or
the `SUPERLEADER_EVENTS` environment variable) and read it through the fleet
views rather than by hand:

```python
from superleader import fleet_rate, meter

meter.summary(events_path, now)                          # "agent-a: idle 12m, rows 3"
meter.busy_no_gain(events_path, now, hours=2)            # busy agents with no landed row
fleet_rate.landed_per_hour(events_path, now, hours=2)    # rows landed per hour
fleet_rate.per_agent(events_path, now, hours=2)          # the same, per agent
```

`fleet_data.collect` derives all of these once for the fleet renderers
(`fleet_markdown`, `fleet_html`, `fleet_files`, `fleet_command`), so one event
log feeds every report. From the shell, `python3 -m superleader meter --events
events.jsonl` prints the per-agent summary and the busy-no-gain line.

## Checklist

- `events_path` names the log; `landing_events.process_and_record` was called
  with it, so every pass outcome reached the log.
- One `row_done` per landed row; a `note` with `outcome` and `reason` for
  every send-back, conflict, hold and error.
- Read through `meter`, `fleet_rate` or `fleet_data`; never re-parse the file
  by hand.
- `end` is reserved: no wake closes it, so busy activity is read from `start`.