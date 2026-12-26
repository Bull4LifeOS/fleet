"""Notices: which events are worth a sound on the phone."""

HOUR = 3600        # told again only after this many seconds
DAY = 86400        # an event older than this is not told
URGENT = ("stopped", "failed", "question", "done")  # the most urgent first
MOST = 3           # at most this many messages, then one says "n more"


def pick(events, sent, now):
    """Which messages a person gets, the most urgent first.

    events holds what happened: dicts with kind, task, text and at (seconds),
    in any order. sent holds what was told before: dicts with kind, task and
    at. Events of a kind and task told less than an hour ago stay silent,
    a question never does, and yesterday's events are forgotten. Events of
    the same kind and task become one message with the newest text and their
    count. After three messages one last one says how many more there are.
    """
    told = {(s["kind"], s["task"]) for s in sent if now - s["at"] < HOUR}
    fresh = [ev for ev in events
             if ev["kind"] in URGENT
             and now - ev["at"] <= DAY
             and (ev["kind"] == "question" or (ev["kind"], ev["task"]) not in told)]

    newest = {}
    for ev in sorted(fresh, key=lambda ev: ev["at"], reverse=True):
        key = (ev["kind"], ev["task"])
        if key in newest:
            newest[key][1] += 1
        else:
            newest[key] = [ev["at"], 1, ev["text"]]

    ranked = sorted(newest.items(),
                    key=lambda item: (URGENT.index(item[0][0]), -item[1][0]))
    messages = [{"kind": kind, "task": task, "text": text, "count": count}
                for (kind, task), (_, count, text) in ranked]

    if len(messages) > MOST:
        rest = len(messages) - 2
        messages = messages[:2] + [{
            "kind": "more", "task": "", "text": f"{rest} more", "count": rest,
        }]
    return messages
