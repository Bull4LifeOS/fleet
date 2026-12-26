"""The family tree of the phone's processes."""


def read(text):
    """Read what "ps -A -o PID,PPID,RSS,ARGS" prints.

    Gives a list of dicts with pid, ppid, rss_kb and args, in the order
    ps printed them; a line that is no process is left out.
    """
    procs = []
    for line in text.splitlines():
        parts = line.split(None, 3)
        if len(parts) < 3:
            continue
        try:
            pid, ppid, rss = int(parts[0]), int(parts[1]), int(parts[2])
        except ValueError:
            continue                                    # header, notices, junk
        procs.append({"pid": pid, "ppid": ppid, "rss_kb": rss, "args": parts[3] if len(parts) > 3 else ""})
    return procs


def family(procs, pid):
    """The pids of pid and everything below it, children before their parents.

    Ending the processes in this order leaves no orphan. An unknown pid
    gives an empty list; a ring among the processes ends the walk.
    """
    if not any(p["pid"] == pid for p in procs):
        return []
    children = {}
    for p in procs:
        children.setdefault(p["ppid"], []).append(p["pid"])

    out = []
    seen = {pid}
    stack = [(pid, iter(children.get(pid, [])))]
    while stack:                                        # an explicit stack, so a long chain cannot exhaust the recursion limit
        node, kids = stack[-1]
        for child in kids:
            if child not in seen:
                seen.add(child)
                stack.append((child, iter(children.get(child, []))))
                break
        else:
            out.append(node)                            # after everything below it
            stack.pop()
    return out


def count_children(procs, pid):
    """How many processes are below pid (not counting pid itself).

    Android ends the processes of an app that has more than 32.
    """
    below = family(procs, pid)
    return len(below) - 1 if below else 0
