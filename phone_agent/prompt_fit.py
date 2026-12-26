"""Prompt fit: a long talk, shortened until the model can take it."""


def size(text):
    """Guess the tokens of a text: a quarter of its characters, rounded up."""
    return (len(text) + 3) // 4


def fit(messages, most):
    """Shorten a talk so that what stays takes at most most tokens.

    Returns (kept, left_out); the given list is left untouched.  A first
    message with the role system stays, the last message stays, and between
    them the newest ones stay while all together still fit; the first that
    does not fit ends it, so the kept talk has no hole.  After the system
    message, answers are left out until one of another role comes, but never
    the last message.  When what must stay is too big, ValueError comes up.
    """
    n = len(messages)
    if n == 0:
        return [], 0

    sizes = [size(message["text"]) for message in messages]

    # The messages that can never go: a first system one and the last one.
    forced = {n - 1}
    if messages[0]["role"] == "system":
        forced.add(0)
    must = sum(sizes[i] for i in forced)
    if must > most:
        raise ValueError("what must stay takes more tokens than most allows")

    # The newest of the messages between stay while all together still fit.
    # The first that does not fit ends it, so no hole is left behind.
    first = 1 if 0 in forced else 0
    first_kept = n - 1
    total = must
    for i in range(n - 2, first - 1, -1):
        if total + sizes[i] > most:
            break
        total += sizes[i]
        first_kept = i

    kept = [messages[i] for i in sorted(forced | set(range(first_kept, n)))]

    # A kept talk does not begin with an answer, but the last message stays
    # even when it is one.
    if kept[0]["role"] == "system":
        j = 1
        while j < len(kept) - 1 and kept[j]["role"] == "assistant":
            j += 1
        kept = [kept[0]] + kept[j:]

    return kept, n - len(kept)
