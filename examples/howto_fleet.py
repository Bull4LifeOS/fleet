"""examples.howto_fleet - see the fleet in markdown and HTML, offline.

A new user runs ``python -m examples.howto_fleet`` and sees a fleet report
without setting up a board or an event log. A small in-memory set of rows
and events is collected with ``superleader.fleet_data.collect`` (which takes
plain lists, so no board needed), then the same report is printed twice:
once as markdown through ``superleader.fleet_markdown`` and once as one
self-contained HTML document through ``superleader.fleet_html``. Both
formats answer the lead's two questions -- who works on what, and what
waits on the lead -- plus idle minutes and rows landed per hour.

Only the standard library and the landed kit modules are used. No network,
no files, and the clock is fixed, so the output is the same on every run.
"""

import copy
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from superleader import fleet_data, fleet_html, fleet_markdown

# Fixed "now" (epoch seconds) so the example is deterministic: ages and
# idle minutes come out the same every time it runs.
NOW = 1_700_000_000

SAMPLE_AGENT = "builder-one"
SECOND_AGENT = "builder-two"
SAMPLE_ROW_ID = "row-fleet-demo"
WAITING_ROW_ID = "row-waiting-on-lead"
LANDED_ROW_ID = "row-landed-demo"

# One row per situation a lead checks: a claimed row the sample agent is
# working on, a READY row waiting on the lead (its newest note starts with
# "READY " and is older than the ready-wait threshold), and a landed row.
ROWS = [
    {
        "id": SAMPLE_ROW_ID,
        "title": "build the demo widget",
        "status": "claimed",
        "assignee": SAMPLE_AGENT,
        "notes": [{"note": "claimed by builder-one", "at": NOW - 3600}],
    },
    {
        "id": WAITING_ROW_ID,
        "title": "review the demo widget",
        "status": "open",
        "assignee": SECOND_AGENT,
        "notes": [{"note": "READY builder-two demo-sha", "at": NOW - 5400}],
    },
    {
        "id": LANDED_ROW_ID,
        "title": "ship the demo widget",
        "status": "landed",
        "assignee": SAMPLE_AGENT,
        "notes": [{"note": "landed demo-sha", "at": NOW - 1800}],
    },
]

# Event-log shape: {"t": epoch, "agent": name, "kind": ..., "row": id}.
# builder-one sat idle for 15 minutes before starting the sample row, and
# landed a row a little later; builder-two went idle near the end.
EVENTS = [
    {"t": NOW - 7200, "agent": SAMPLE_AGENT, "kind": "idle", "row": None},
    {"t": NOW - 6300, "agent": SAMPLE_AGENT, "kind": "start", "row": SAMPLE_ROW_ID},
    {"t": NOW - 6000, "agent": SECOND_AGENT, "kind": "start", "row": WAITING_ROW_ID},
    {"t": NOW - 1800, "agent": SAMPLE_AGENT, "kind": "row_done", "row": LANDED_ROW_ID},
    {"t": NOW - 900, "agent": SECOND_AGENT, "kind": "idle", "row": None},
]


def sample_rows():
    """Return a fresh copy of the sample board rows.

    A copy keeps the module-level sample data pristine when a caller (or
    the collector) holds onto the dicts it is given.
    """
    return copy.deepcopy(ROWS)


def sample_events():
    """Return a fresh copy of the sample event log."""
    return copy.deepcopy(EVENTS)


def build_report():
    """Collect the sample rows and events into one fleet report dict."""
    return fleet_data.collect(sample_rows(), sample_events(), now=NOW)


def main():
    """Collect the sample data and print the markdown and HTML reports.

    Returns 0 on success. The markdown is printed first because it reads
    well in a terminal; the HTML document follows so a user can save the
    second half of the output as a self-contained page (inline CSS, no
    external scripts).
    """
    report = build_report()
    print(fleet_markdown.render(report))
    print("HTML version of the same report:")
    print(fleet_html.render(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
