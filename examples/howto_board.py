"""examples.howto_board - a runnable walkthrough of the five board client calls.

A new user runs ``python -m examples.howto_board`` and watches the board client
exercise its five calls against the in-memory demo board from
:mod:`examples.demo_board`: ``rows``, ``row``, ``claim``, ``note`` and ``create``.
No account or network is needed and the whole thing finishes in well under ten
seconds.

Only the standard library is used.
"""

import json
import os
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from superleader import board
from examples.demo_board import serve


DEMO_TOKEN = "demo"


def _create_row(base_url, title, assignee=None, score=0, cost=0):
    """POST one task to the demo board and return the created task dict."""
    payload = {
        "title": title,
        "assignee": assignee,
        "score": score,
        "cost": cost,
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        base_url + "/api/v2/tasks",
        data=data,
        headers={
            "Authorization": "Bearer " + DEMO_TOKEN,
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        body = json.loads(resp.read())
    task = body.get("task", body) if isinstance(body, dict) else body
    return task if isinstance(task, dict) else {}


def _unwrap(result):
    """Return the task dict hidden inside a board response, if any."""
    if isinstance(result, dict) and isinstance(result.get("task"), dict):
        return result["task"]
    return result if isinstance(result, dict) else {}


def main():
    server, base_url = serve(0)
    try:
        client = board.Board(base_url, "demo-agent", DEMO_TOKEN)

        # Seed two rows so the read/claim/note steps have something to work on.
        first = _create_row(base_url, "first task", assignee="demo-agent", score=5, cost=1)
        _create_row(base_url, "second task", assignee="demo-agent", score=3, cost=2)
        row_id = first.get("id")

        # --- 1. rows ------------------------------------------------------
        print("1. rows")
        all_rows = client.rows()
        print("   %d rows on the board" % len(all_rows))
        for task in all_rows:
            print("   - %s: %s" % (task.get("id"), task.get("title")))

        # --- 2. row -------------------------------------------------------
        print("2. row")
        one = client.row(row_id)
        print("   %s -> %s (status=%s)" % (row_id, one.get("title"), one.get("status")))

        # --- 3. claim -----------------------------------------------------
        print("3. claim")
        claimed = _unwrap(client.claim(row_id))
        print("   claimed row %s (status=%s)" % (row_id, claimed.get("status")))
        after_claim = client.row(row_id)
        print("   row status is now %s" % after_claim.get("status"))

        # --- 4. note ------------------------------------------------------
        print("4. note")
        client.note(row_id, "hello from howto_board")
        after_note = client.row(row_id)
        notes = after_note.get("notes", [])
        print("   posted a note; row now has %d note(s)" % len(notes))
        for entry in notes:
            text = entry.get("note", entry) if isinstance(entry, dict) else entry
            print("   - %s" % text)

        # --- 5. create ----------------------------------------------------
        print("5. create")
        created = _create_row(base_url, "created via create", assignee="demo-agent", score=1, cost=1)
        print("   created row %s: %s" % (created.get("id"), created.get("title")))

        return 0
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    raise SystemExit(main())
