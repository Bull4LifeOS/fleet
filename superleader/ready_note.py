"""superleader.ready_note - one parser and one writer for the SEEN and READY notes.

Builders post ``READY <branch> <sha>`` when a branch is pushed and tested; landers and leads read those lines back, along
with ``SEEN:``, ``FIX`` and ``LANDED`` notes on the same row. Keeping the spelling in one place means every tool that
scans a row's notes agrees on what a line means.
"""


def ready(branch, sha):
    """Format a READY note: ``READY <branch> <sha12>``.

    ``sha`` must be at least seven hexadecimal characters (a short git sha); it is
    cut to its first twelve characters. Anything shorter or non-hex raises
    ``ValueError`` so a malformed sha can never be posted as READY.
    """
    if not isinstance(sha, str):
        raise ValueError("sha must be a string")
    sha = sha.strip()
    if len(sha) < 7 or not all(c in "0123456789abcdefABCDEF" for c in sha):
        raise ValueError("sha must be at least 7 hex characters")
    return "READY %s %s" % (branch, sha[:12])


def seen(evidence):
    """Format a SEEN note: ``SEEN: <evidence>`` on a single line.

    Newlines in the evidence become ``"; "`` so the note stays one line, and evidence
    longer than 300 characters is cut to 297 plus ``"..."``.
    """
    if evidence is None:
        text = ""
    elif isinstance(evidence, str):
        text = evidence
    else:
        text = str(evidence)
    one_line = text.replace("\r\n", "\n").replace("\r", "\n").replace("\n", "; ")
    if len(one_line) > 300:
        one_line = one_line[:297] + "..."
    return "SEEN: %s" % one_line


def _kind_of(note):
    """Return the kind string for a note, or None when unrecognised.

    A ``None`` or non-string note is coerced to text first so this helper never
    raises; recognition is based on the first whitespace-delimited token, which
    also covers tab-separated and extra-spaced lines.
    """
    if note is None:
        note = ""
    elif not isinstance(note, str):
        note = str(note)
    text = note.strip()
    parts = text.split()
    first = parts[0] if parts else ""

    if first == "READY":
        return "READY"
    if first == "LANDED":
        return "LANDED"
    if first == "SEEN" or text.startswith("SEEN:") or text.startswith("SEEN "):
        return "SEEN"
    if first == "FIX" or text.startswith("FIX:") or text.startswith("FIX "):
        return "FIX"
    return None


def parse(note):
    """Parse one note into ``{"kind", "branch", "sha", "text"}``.

    ``kind`` is ``READY``, ``SEEN``, ``FIX``, ``LANDED`` or ``None`` (anything not
    recognised). ``branch`` and ``sha`` are filled only for ``READY`` and
    ``LANDED`` notes that carry them; otherwise they are ``None``. ``text`` is the
    original note.
    """
    if note is None:
        note = ""
    elif not isinstance(note, str):
        note = str(note)

    kind = _kind_of(note)
    branch = None
    sha = None

    if kind in ("READY", "LANDED"):
        parts = note.split()
        # parts[0] is the kind token
        if len(parts) >= 2:
            branch = parts[1]
        if len(parts) >= 3:
            sha = parts[2]

    return {"kind": kind, "branch": branch, "sha": sha, "text": note}


def latest_ready(notes):
    """The ``parse`` of the newest READY note in a list of ``{"note": ...}``, or None."""
    if not notes:
        return None
    try:
        iterable = list(notes)
    except TypeError:
        return None
    found = None
    for item in iterable:
        if isinstance(item, dict):
            raw = item.get("note")
            if raw is None:
                raw = item.get("text")
        else:
            raw = item
        parsed = parse(raw)
        if parsed["kind"] == "READY":
            found = parsed
    return found
