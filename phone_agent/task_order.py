"""The task order: which task goes first when some need others."""
import collections


def _needs(task):
    """The ids a task needs, empty when the field is missing or None."""
    return task.get("needs") or ()


def _rank(task):
    """The rank of a task, 0 when the field is missing or None."""
    rank = task.get("rank", 0)
    return 0 if rank is None else rank


def _positions(tasks):
    """id -> place in the list; ValueError when an id is there twice."""
    positions = {}
    for place, task in enumerate(tasks):
        tid = task["id"]
        if tid in positions:
            raise ValueError(f"the id {tid} is there twice")
        positions[tid] = place
    return positions


def _check_needs(tasks, ids):
    """ValueError when a task needs an id that belongs to no task."""
    for task in tasks:
        for need in _needs(task):
            if need not in ids:
                raise ValueError(
                    f"{task['id']} needs {need}, but no task has the id {need}"
                )


def _ring_ids(tasks, emitted):
    """ids of the waiting tasks that sit in a ring of needs, in list order."""
    waiting = [task for task in tasks if task["id"] not in emitted]
    waiting_ids = {task["id"] for task in waiting}
    needs_of = {
        task["id"]: [n for n in _needs(task) if n in waiting_ids]
        for task in waiting
    }
    ring = []
    for task in waiting:                       # on a ring iff it is reachable from itself
        tid = task["id"]
        frontier = list(needs_of[tid])
        seen = set()
        while frontier:
            nxt = frontier.pop()
            if nxt == tid:
                ring.append(tid)
                break
            if nxt not in seen:
                seen.add(nxt)
                frontier.extend(needs_of[nxt])
    return ring


def order(tasks):
    """All task ids, each after everything it needs.

    Among the tasks that could come next the smallest rank goes first,
    then the one that stands first in the list.
    """
    positions = _positions(tasks)
    _check_needs(tasks, positions)
    emitted = set()
    left = list(tasks)
    result = []
    while left:
        best = None
        for task in left:
            if all(need in emitted for need in _needs(task)):
                key = (_rank(task), positions[task["id"]])
                if best is None or key < best[0]:
                    best = (key, task)
        if best is None:                       # every one left waits on a ring
            raise ValueError(
                "these tasks need each other in a ring: "
                + ", ".join(_ring_ids(tasks, emitted))
            )
        task = best[1]
        result.append(task["id"])
        emitted.add(task["id"])
        left.remove(task)
    return result


def ready(tasks, done, running):
    """The ids that may begin now: not done, not running, every need done.

    They come by rank, then by their place in the list.
    """
    finished = set(done)
    busy = set(running)
    may = [
        (task, place)
        for place, task in enumerate(tasks)
        if task["id"] not in finished
        and task["id"] not in busy
        and all(need in finished for need in _needs(task))
    ]
    may.sort(key=lambda pair: (_rank(pair[0]), pair[1]))
    return [task["id"] for task, _ in may]
