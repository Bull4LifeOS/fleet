"""examples.howto_queue - rank a small set of rows by gain per cost.

A new user runs ``python -m examples.howto_queue`` and sees the kit's core
idea in one command: a work queue is ranked by gain per cost (score divided by
cost), not by score alone. Sorting by score sends the strongest seat to the
expensive row a cheap seat could finish; gain per cost keeps the fleet on the
highest return. Everything is in memory, so no account or network is needed.

Only the standard library is used.
"""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from superleader import queue

# Three rows whose score order and gain-per-cost order disagree on purpose:
# "a" has the biggest score but also the biggest cost, so it is a poor first
# pick; "b" is cheap and high-return, so it should go first.
ROWS = [
    {"id": "a", "title": "big expensive win", "score": 10, "cost": 10, "age_h": 1},
    {"id": "b", "title": "cheap high-value win", "score": 4, "cost": 1, "age_h": 2},
    {"id": "c", "title": "medium win", "score": 6, "cost": 2, "age_h": 3},
]


def main():
    print("Queue ranking by gain per cost")
    print()

    print("Rows:")
    for row in ROWS:
        print("  %-3s %-24s score=%-2s cost=%-2s  value=%.2f"
              % (row["id"], row["title"], row["score"], row["cost"], queue.value(row)))
    print()

    ranked = queue.rank(ROWS)
    print("Ranked rows (gain per cost, highest first):")
    for index, row in enumerate(ranked, 1):
        print("  %d. %s  value=%.2f" % (index, row["id"], queue.value(row)))
    print()

    by_score = sorted(
        ROWS,
        key=lambda r: (-float(r.get("score") or 0.0), str(r.get("id"))),
    )
    print("For comparison, sorting by score alone gives:")
    print("  " + " -> ".join(r["id"] for r in by_score))
    print("  gain per cost gives:               " + " -> ".join(r["id"] for r in ranked))
    print()
    print("Gain per cost picks the cheap high-return row (b) first;")
    print("sorting by score alone wastes the strong seat on the expensive row (a).")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
