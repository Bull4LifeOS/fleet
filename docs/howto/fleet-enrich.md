# Enrich a fleet report with the missing slices

`superleader/fleet_enrich.py` takes the collected fleet report from
`superleader/fleet_data.py` and joins four slices onto it that otherwise
stay unwired: the true windowed landed rate, who waits on the lead with
branch and sha, which rows are overdue, and which rows no live agent can
own. It also keeps the busy-without-landing list the collector already
produces. One call returns one report dict; `render_sections` turns it
into deterministic markdown whose six headings are listed below.

The module is pure: no network, no I/O beyond what `collect` does, and
the same input always gives the same text.

## The slices and the functions that produce them

Each slice has one owner module and one function. `enrich` calls them in
this order and stores the result on the report under the key named:

| section heading | slice | produced by |
| --- | --- | --- |
| `## Landed per hour` | windowed landed rate (overall) | `superleader/fleet_rate.py` - `landed_per_hour` |
| `## Landed per hour per agent` | landed rate per agent | `superleader/fleet_rate.py` - `per_agent` |
| `## Waiting on the lead` | waiting rows with branch, sha and age | `superleader/fleet_waiting.py` - `waiting` (rendered via `text`) |
| `## Overdue rows` | rows past the age limit | `superleader/fleet_aging.py` - `overdue` |
| `## Orphan rows` | rows no live agent can own | `superleader/fleet_orphans.py` - `orphans` |
| `## Busy without landing` | agents busy without a landed row | `superleader/fleet_data.py` - `collect` (`busy_agents`) |

`superleader/fleet_rate.landed_per_hour` counts `row_done` events inside
`[now - hours, now]` and divides by `hours`; `per_agent` does the same per
agent. `superleader/fleet_waiting.waiting` finds rows whose newest note is
a `READY` line older than the wait threshold and pulls the branch and sha
from it. `superleader/fleet_aging.overdue` ages every unfinished row and
keeps those past the limit (a day by default). `superleader/fleet_orphans.orphans`
compares each claimed or open row against the live agent roster. The
collector already derives `busy_agents`, so `enrich` only carries it
through.

## Enrich one report

`enrich(rows=None, events=None, now=None, agents=None, hours=2)` runs
`superleader/fleet_data.collect` first, then overwrites
`rows_landed_per_hour` (and its alias `landed_per_hour`) with the
windowed rate, adds `landed_per_agent`, `lead_wait_details`,
`overdue_rows` and `orphans`. `now`, `agents` and `hours` mean what they
mean for `collect`, including resolving `now` to the latest event time when
it is omitted.

```python
from superleader import fleet_enrich

report = fleet_enrich.enrich(rows, events, now=1_700_000_000, agents=["agent-a", "agent-b"])
markdown = fleet_enrich.render_sections(report)
print(markdown)
```

`report["rows_landed_total"]` keeps the raw count of `row_done` events,
so the windowed rate and the total are both available. Bad timestamps in
the event log are ignored rather than raising.

## The six section headings

`render_sections(report)` emits these six headings in this order, each
followed by its sorted entries, or `none` when the slice is empty:

```
## Landed per hour
## Landed per hour per agent
## Waiting on the lead
## Overdue rows
## Orphan rows
## Busy without landing
```

They are also exposed as `superleader.fleet_enrich.SECTION_HEADINGS`, so a
reader or a test can check them without hard-coding the strings. Rendering
is a pure function of the report, so equal reports always produce equal
text and a missing report renders empty sections instead of raising.

## Check the join

```bash
python3 -m pytest -q tests/test_fleet_enrich.py
```

A passing run pins the windowed rate, per-agent rates, lead waits with
branch and sha, overdue rows, orphan rows, the markdown order, the
`none` output for empty slices, and tolerance of a missing report.
