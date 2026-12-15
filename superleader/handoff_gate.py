"""superleader.handoff_gate - the gaps a hand-off still carries before it is sent on.

``handoff.build`` renders a hand-off and ``handoff.parse`` reads one back, but neither
says whether the hand-off actually tells the receiver anything. A hand-off handed on with
no intent, an intent that only points back at an earlier message, no open rows stated (an
unstated field reads as "nothing else is open"), no finish line and no command that proves
it reaches the receiver as a hole to fill with a guess: the receiver builds the wrong
thing, or spends a round of questions asking for what the sender already knew. That is
failure class 9, the thin hand-off.

This module lists those gaps in front of ``handoff.build``. It does not build, parse,
render or refuse on its own: ``gate`` answers a list of short problems, empty when the
hand-off carries every part a receiver needs, so a sender reads the list and closes it
before the hand-off leaves. ``handoff.py`` stays the builder, and ``brief_lint`` stays the
lint of a written brief; this is the one question neither of them answers.

The problems come in the order a sender can close them without reading the goal again:
the open rows (a fact the sender holds), the finish line, the command that proves it, the
files, and the intent last, because that is the one part that needs the goal restated.
"""

import re

#: An intent shorter than this many words says too little to act on.
INTENT_MIN_WORDS = 8

#: Phrases that point at an earlier message instead of stating the goal. An intent made
#: of one of these hands the receiver a search, not a goal.
_POINTERS = (
    "earlier message",
    "previous message",
    "earlier note",
    "previous note",
    "message above",
    "note above",
    "see above",
    "as discussed",
    "as we discussed",
    "as i said",
    "what i said",
    "what you said",
    "same as before",
    "as before",
    "do what the",
)

#: Text that states, in words, that no other row is open. ``build`` renders an explicit
#: list as bullets and an unstated field as "none", so "none" alone is a statement too -
#: what is NOT a statement is the field being absent (``None``).
_NONE_STATED = ("none", "none open", "nothing", "nothing open", "no other rows",
                "no other open rows", "none other", "nothing else open")

_WORD_RE = re.compile(r"[^\s]+")


def _text(value):
    """Return ``value`` as stripped text without ever raising on a strange shape."""
    if value is None:
        return ""
    if isinstance(value, (list, tuple)):
        # A list is judged item by item by the caller; here it is its words joined.
        return " ".join(_text(item) for item in value).strip()
    if isinstance(value, bytes):
        return value.decode("utf-8", "replace").strip()
    try:
        return str(value).strip()
    except Exception:  # pragma: no cover - a str() that fails is no text at all
        return ""


def _words(text):
    """The words of ``text``, punctuation kept: only the count matters here."""
    return [w for w in _WORD_RE.findall(_text(text)) if w.strip()]


def _is_blank(value):
    """True when ``value`` carries nothing: None, blank text, or only blank items.

    An empty list is NOT blank: a sender that writes an empty list has stated that no
    other row is open, which is exactly what the open-rows part asks for.
    """
    if value is None:
        return True
    if isinstance(value, (list, tuple)):
        return all(_is_blank(item) for item in value)
    return _text(value) == ""


def _open_rows_gap(open_rows):
    """True when the open-rows part says nothing at all.

    ``None`` is the unstated field - and ``handoff.build`` prints it as "none", which the
    receiver reads as a statement that nothing else is open. A list - empty or not - and
    the words "none open" are statements and are no gap.
    """
    if open_rows is None:
        return True
    if isinstance(open_rows, (list, tuple)):
        # An empty list is the explicit "I looked, nothing else is open" statement; a
        # non-empty list whose every item is blank says nothing at all, which is the
        # unstated field in the shape a board round-trip emits (``null`` in a list), so
        # it reads blank with the same test the other four fields already use.
        return bool(open_rows) and all(_is_blank(item) for item in open_rows)
    return _text(open_rows).lower() not in _NONE_STATED and _is_blank(open_rows)


def _intent_gap(intent):
    """Why the intent part cannot be acted on, or "" when it can.

    Two shapes give the receiver nothing to build: an intent too short to say what the
    owner wants, and an intent that only points at an earlier message.
    """
    content = _text(intent)
    if not content:
        return "empty"
    lowered = content.lower()
    for pointer in _POINTERS:
        if pointer in lowered:
            return "points at an earlier message"
    count = len(_words(content))
    if count < INTENT_MIN_WORDS:
        return "%d words of %d" % (count, INTENT_MIN_WORDS)
    return ""


def gate(intent, open_rows, done_when, files, check):
    """List the gaps a hand-off carries, empty when it is complete.

    Every part a receiver needs is asked for: the intent (``INTENT_MIN_WORDS`` words at
    least, and not a pointer at an earlier message), the other open rows (stated, or the
    words "none open"), at least one finish line, at least one file, and the command that
    proves the finish line. Each gap is one short line naming the field and what to write;
    a complete hand-off answers an empty list.
    """
    problems = []

    if _open_rows_gap(open_rows):
        problems.append(
            'open_rows: unstated - name every other open row that touches this, or '
            'write "none open" (an unstated field reads as "nothing else is open")')

    if _is_blank(done_when):
        problems.append(
            "done_when: no finish line - write the line that is true when this is done")

    if _is_blank(check):
        problems.append(
            "check: no command - write the command that proves the finish line, such as "
            "`python -m pytest -q`")

    if _is_blank(files):
        problems.append(
            "files: no file - name the files this hands over, so the receiver knows where "
            "it lives")

    why_intent = _intent_gap(intent)
    if why_intent == "empty":
        problems.append(
            "intent: unstated - say what the owner wants achieved now, and why")
    elif why_intent:
        problems.append(
            "intent: %s - say the goal itself, in current terms a receiver can build from"
            % why_intent)

    return problems
