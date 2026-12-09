# See the fleet as one report

`superleader/fleet_command.py` turns the board and the event log into a static
fleet report: one markdown file and one self-contained HTML file. The report
answers the lead's questions without reading source or running a server: who
works on what, what waits on the lead, how long each agent sat idle, and how
much work landed. There is no JavaScript and no network call.

## What the report reads

Two inputs feed the report:

- **Board rows** - the tasks in their current state. A row needs `id` and
  `status` (`open`, `claimed` or `landed`). `assignee` names the worker;
  `claimed_by` and `owner` are accepted too. `title` and `notes` add context,
  where a note is `{"note": "...", "at": <epoch seconds>}`.
- **Event log** - what happened over time, as `{"t": <epoch>, "agent":
  "<name>", "kind": "<kind>", "row": "<id>"}` entries. The kinds are `start`,
  `end`, `idle`, `row_done` and `note`. Idle minutes run from an `idle` event
  to that agent's next `start` (or to now), and the landed figure counts
  `row_done` events.

The rows file is a JSON list, or an object with a `rows`, `tasks`, `items` or
`data` list. The event file is a JSON list, an object holding `events`,
`items`, `data` or `log`, or one JSON object per line (JSONL). A missing
event log is not an error: assignments and lead waits still come from the
rows, while idle and landed figures come out empty or zero.

A row whose newest note starts with `READY ` and is older than 30 minutes is
reported as waiting on the lead. That threshold matches
`superleader/status.py`.

## Generate from files

```bash
python3 -m superleader.fleet_command \
  --rows rows.json \
  --events events.json \
  --out fleet-report
```

This writes `fleet-report/fleet.md` and `fleet-report/fleet.html`. The output
directory is created if it does not exist, and existing report files are
replaced. `--out` defaults to the current directory, so `--out fleet-report`
keeps the generated files together.

## Generate from a configured board

```bash
python3 -m superleader.fleet_command \
  --board \
  --config .superleader/config.json \
  --events events.json \
  --out fleet-report
```

`--board` reads the rows through the board chosen in configuration, so the
same command works for the file board and the issue-tracker board described
in `docs/howto/boards.md`. If you omit `--events` in this mode, the command
uses the events path from the loaded configuration. `--rows` and `--board`
are alternatives; pass one, not both.

## Pin the clock and the roster

By default the report uses the current time. Pass `--now EPOCH` to fix the
clock in epoch seconds, which makes ages, idle minutes and output repeat
exactly. Pass `--agents a,b` to set the agent roster for the report. Both
flags are useful when you want a stable snapshot instead of a moving view.

## Run the offline example

```bash
python3 -m examples.howto_fleet
```

The example needs no board and no files: it builds a small set of rows and
events, then prints the markdown report followed by the HTML version. It
shows the same three calls a script can use:

```python
from superleader import fleet_data, fleet_html, fleet_markdown

report = fleet_data.collect(rows, events, now=1_700_000_000)
markdown = fleet_markdown.render(report)
page = fleet_html.render(report)
```

`fleet_data.collect` accepts plain lists or paths to JSON files and returns
one normalized report dict. `fleet_markdown.render` and `fleet_html.render`
are pure functions of that dict, so the same input always gives the same
text. To write both files in one call, pass the report to
`superleader.fleet_files.write(report, directory)`; it returns the paths of
`fleet.md` and `fleet.html`.

## Read the report

Both outputs carry the same four sections:

- **Who works on what** - each agent and the row ids assigned to it.
- **What waits on the lead** - rows whose newest `READY` note is older than
  the wait threshold.
- **Idle minutes** - time each agent spent idle, from the event log.
- **Rows landed per hour** - the work counted from `row_done` events.

The markdown file reads well in a terminal or a diff. The HTML file has its
styles inline and no external resources, so you can open it directly in a
browser or attach it to a report without breaking when the machine moves.

## Check the example

```bash
python3 -m pytest -q tests/test_howto_fleet.py
```

A passing run confirms the example still prints both reports, names the
sample agent and row in each, and exits without a traceback.
