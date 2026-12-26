"""Leases over tasks: two agents never work on the same task at once.

A book of leases maps a task's id to {"who": agent, "until": seconds}.
"""


def take(book, task, who, now, seconds):
    """Try to hold a task until now + seconds; returns (ok, new book).

    It works when nobody holds the task, when the lease has run out
    (until is now or earlier), or when who already holds it, whose time
    then never gets shorter. The book handed in is left untouched.
    """
    if seconds <= 0:
        raise ValueError("a lease needs a positive number of seconds")

    lease = book.get(task)
    if lease is not None and lease["who"] != who and lease["until"] > now:
        return False, book

    until = now + seconds
    if lease is not None and lease["who"] == who:
        until = max(lease["until"], until)
    new_book = dict(book)
    new_book[task] = {"who": who, "until": until}
    return True, new_book


def give_back(book, task, who):
    """Give a task back; only the one who holds it can, even out of time."""
    lease = book.get(task)
    if lease is None or lease["who"] != who:
        return False, book
    new_book = dict(book)
    del new_book[task]
    return True, new_book


def holders(book, now):
    """Say who holds what: a dict from task to agent for leases that still run."""
    return {task: lease["who"] for task, lease in book.items() if lease["until"] > now}
