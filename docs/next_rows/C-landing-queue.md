# Landing queue for rows awaiting land

INTENT: Provide a small local landing queue that records which row branches are waiting to land, their branch names, worktree paths and status, so a lander can process them in order without losing track between wakes. The queue is plain JSON on disk and uses only the standard library.

OPEN ROWS: other C briefs build on this one; area D may later replace worktree handling with its own module.

DONE WHEN:
- tests/test_landing_queue.py covers enqueue, dequeue, list and persistence
- `python3 -m pytest -q tests/test_landing_queue.py` passes

FILES: superleader/landing_queue.py (new), tests/test_landing_queue.py (new)

CHECK: python3 -m pytest -q tests/test_landing_queue.py
