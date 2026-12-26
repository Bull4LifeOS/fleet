"""A diary of the agent that survives a sudden end: one JSON object a line.

A sudden end can only cut the line being written, so every earlier line can
still be read and the text can be repaired by keeping its good lines.
"""
import json


def line(record):
    """Write one record as one compact line: sorted keys, every language's
    letters as they are, and its line end.

    What is no dict, or holds a number that JSON does not know (not a number,
    infinity), raises ValueError.
    """
    if not isinstance(record, dict):
        raise ValueError(f"a diary line holds a dict, not {type(record).__name__}")
    return json.dumps(record, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False) + "\n"


def _no_number(word):
    """json reads NaN and Infinity, though JSON does not know them."""
    raise ValueError(word)


def _object(piece):
    """The dict one finished line holds, or None when it is no JSON object."""
    try:
        record = json.loads(piece, parse_constant=_no_number)
    except (ValueError, RecursionError):
        return None
    return record if isinstance(record, dict) else None


def _pieces(text):
    """The lines that were finished: a last piece without a line end was cut
    off while writing and is left out."""
    pieces = text.split("\n")
    if pieces[-1]:
        pieces = pieces[:-1]
    return pieces


def read(text):
    """Read a diary text as (records, damaged).

    A last piece without a line end is left out without counting, even when it
    can be read; any other line that is no JSON object counts as damaged; empty
    lines count as nothing.
    """
    records, damaged = [], 0
    for piece in _pieces(text):
        if not piece:
            continue
        record = _object(piece)
        if record is None:
            damaged += 1
        else:
            records.append(record)
    return records, damaged


def repair(text):
    """The text with only its good lines, each unchanged."""
    return "".join(piece + "\n" for piece in _pieces(text)
                   if piece and _object(piece) is not None)
