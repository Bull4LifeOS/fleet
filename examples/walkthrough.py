"""examples.walkthrough - one script showing the whole SuperLeader kit on a demo board.

A new user runs ``python -m examples.walkthrough`` and watches a lead's wake end
to end: the open work is ranked by gain per cost, two hand-off briefs are
linted, two leads (``a1`` and ``a2``) each wake and claim their biggest row,
and the notes they leave on those rows are printed. Everything runs against the
in-memory demo board from :mod:`examples.demo_board`, so no account or network
is needed and the whole thing finishes in well under ten seconds.

Only the standard library is used.
"""

import json
import os
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from superleader import board, brief_lint, loop, queue
from examples.demo_board import serve


DEMO_TOKEN = "demo"

# Six rows of work: three for each agent, with varied score and cost so the
# queue ranking is not trivial.
ROWS = [
    ("a1 row high", "a1", 9, 1),
    ("a1 row mid", "a1", 4, 2),
    ("a1 row low", "a1", 1, 1),
    ("a2 row high", "a2", 8, 1),
    ("a2 row mid", "a2", 3, 3),
    ("a2 row low", "a2", 2, 1),
]

GOOD_BRIEF = (
    "INTENT: add a rank() tie-break test so seats order waiting rows alike when gain per cost ties exactly on the board\n"
    "OPEN: queue.py already ranks rows by gain per cost with age and id tie-breaks in place\n"
    "DONE WHEN: tests/test_queue.py covers the tie-break and `python3 -m pytest -q tests/test_queue.py` passes green\n"
    "FILES: superleader/queue.py, tests/test_queue.py\n"
)

BAD_BRIEF = (
    "INTENT: x\n"
    "DONE WHEN: tests pass\n"
    "FILES: a.py\n"
)


def _create_row(base_url, title, assignee, score, cost):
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


def main():
    server, base_url = serve(0)
    try:
        # --- create the demo board's rows ---------------------------------
        rows = []
        for title, assignee, score, cost in ROWS:
            task = _create_row(base_url, title, assignee, score, cost)
            rows.append(task)

        # --- 1. Rank ------------------------------------------------------
        print("1. Rank")
        ranked = queue.rank(rows)
        for item in ranked:
            print("  %s  %s  value=%.2f" % (item.get("id"), item.get("title"), queue.value(item)))

        # --- 2. Lint ------------------------------------------------------
        print("2. Lint")
        good_problems = brief_lint.lint(GOOD_BRIEF)
        print("good brief problems: %s" % good_problems)
        bad_problems = brief_lint.lint(BAD_BRIEF)
        print("bad brief problems:")
        for problem in bad_problems:
            print("  " + str(problem))

        # --- 3. Wake ------------------------------------------------------
        print("3. Wake")
        board_a1 = board.Board(base_url, "a1", DEMO_TOKEN)
        board_a2 = board.Board(base_url, "a2", DEMO_TOKEN)

        claimed = []
        for agent, b in (("a1", board_a1), ("a2", board_a2)):
            result = loop.run_once(b, agent, inbox=())
            claimed_id = result.get("claimed")
            title = None
            if claimed_id is not None:
                try:
                    title = b.row(claimed_id).get("title")
                except Exception:  # noqa: BLE001 - never let a read abort the demo
                    title = None
            claimed.append((agent, claimed_id, title))
            print("%s claimed row %s: %s" % (agent, claimed_id, title))

        # --- 4. Notes -----------------------------------------------------
        print("4. Notes")
        for agent, claimed_id, title in claimed:
            if claimed_id is None:
                continue
            # read with a neutral board; notes are public to any token holder
            reader = board.Board(base_url, agent, DEMO_TOKEN)
            try:
                task = reader.row(claimed_id)
            except Exception:  # noqa: BLE001 - never let a read abort the demo
                task = {}
            notes = task.get("notes", []) if isinstance(task, dict) else []
            print("row %s (%s):" % (claimed_id, title))
            for entry in notes:
                if isinstance(entry, dict):
                    note_text = entry.get("note", entry)
                else:
                    note_text = entry
                print("  - %s" % note_text)

        return 0
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    raise SystemExit(main())
