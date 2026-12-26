"""Which version is newer: numbers with points, an optional v, an optional trial mark."""

TRIAL = 0      # a version with a trial mark sorts before the same one without
NOTRIAL = 1    # so the plain version is the newer one


def _parts(text):
    """(numbers, trial mark) of a version, or ValueError for what is no version.

    A version is numbers with points, with or without a v in front, and may
    end in a trial mark such as -beta.2.
    """
    if not isinstance(text, str):
        raise ValueError(f"no version: {text!r}")
    body, dash, trial = (text[1:] if text.startswith("v") else text).partition("-")
    numbers = body.split(".")
    if not all(numbers) or not all(part.isdigit() for part in numbers):
        raise ValueError(f"no version: {text!r}")
    if trial:
        marks = trial.split(".")
        if not all(marks):
            raise ValueError(f"no version: {text!r}")
    elif dash:
        raise ValueError(f"no version: {text!r}")
    else:
        marks = None
    return numbers, marks


def _key(text):
    """What sorts newer later: first the numbers, then the trial mark."""
    numbers, marks = _parts(text)
    values = [int(part) for part in numbers]
    while values and values[-1] == 0:       # missing numbers are 0
        values.pop()
    if marks is None:
        return tuple(values), (NOTRIAL,)
    # The mark is parts against parts: numbers as numbers, words as words,
    # a number before a word, a shorter one before a longer one.
    trial = tuple((0, int(part)) if part.isdigit() else (1, part) for part in marks)
    return tuple(values), (TRIAL, trial)


def newer(a, b):
    """Whether version a is newer than version b.

    Raises ValueError for what is no version.
    """
    return _key(a) > _key(b)


def best(versions, trials=False):
    """The newest of the list as it was written, or None when nothing fits.

    What is no version is passed over, and so is every trial unless trials is true.
    """
    winner = key = None
    for text in versions:
        try:
            that = _key(text)
        except ValueError:
            continue
        if not trials and that[1][0] == TRIAL:
            continue
        if key is None or that > key:
            winner, key = text, that
    return winner
