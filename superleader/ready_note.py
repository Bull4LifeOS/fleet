"""superleader.ready_note - one parser and one writer for the SEEN and READY notes.

Builders post ``READY <branch> <sha>`` when a branch is pushed and tested; landers and leads read those lines back, along
with ``SEEN:``, ``FIX`` and ``LANDED`` notes on the same row. Keeping the spelling in one place means every tool that
scans a row's notes agrees on what a line means.
"""

# Translation tables for note text. In SEEN evidence every line boundary
# (not just CR/LF) becomes "; " so the note stays one line, other C0/C1
# control characters become "?" (tab is kept readable), and a branch gets
# the same control-character scrubbing without the separator.
_SEEN_TABLE = {code: "?" for code in (*range(0x20), *range(0x7F, 0xA0))}
del _SEEN_TABLE[0x09]  # keep tab
for _break in "\n\v\f\x1c\x1d\x1e\x85\u2028\u2029":
    _SEEN_TABLE[ord(_break)] = "; "
del _break
_BRANCH_TABLE = {code: "?" for code in (*range(0x20), *range(0x7F, 0xA0))}


def _to_text(value, none_text=""):
    """Coerce messy input to text without raising.

    ``None`` becomes ``none_text``; bytes are decoded as UTF-8 with invalid
    sequences replaced; anything else goes through ``str()``, and an object
    whose ``__str__`` raises also becomes ``none_text``. Lone surrogates are
    replaced so the result is always encodable as UTF-8.
    """
    if value is None:
        return none_text
    if isinstance(value, (bytes, bytearray)):
        try:
            text = bytes(value).decode("utf-8", "replace")
        except Exception:
            return none_text
    elif isinstance(value, str):
        text = value
    else:
        try:
            text = str(value)
        except Exception:
            return none_text
    try:
        return text.encode("utf-8", "replace").decode("utf-8")
    except Exception:
        return none_text


def ready(branch, sha):
    """Format a READY note: ``READY <branch> <sha12>``.

    ``sha`` must be at least seven hexadecimal characters (a short git sha); it is
    cut to its first twelve characters. Anything shorter or non-hex raises
    ``ValueError`` so a malformed sha can never be posted as READY. Whitespace
    in ``branch`` is folded to ``_`` so the note stays a single ``READY`` line
    with exactly one branch token.
    """
    if not isinstance(sha, str):
        raise ValueError("sha must be a string")
    sha = sha.strip()
    if len(sha) < 7 or not all(c in "0123456789abcdefABCDEF" for c in sha):
        raise ValueError("sha must be at least 7 hex characters")
    branch_text = _to_text(branch, "None")
    branch_text = "_".join(branch_text.split()).replace("\ufeff", "")
    branch_text = branch_text.translate(_BRANCH_TABLE)
    return "READY %s %s" % (branch_text, sha[:12])


def seen(evidence):
    """Format a SEEN note: ``SEEN: <evidence>`` on a single line.

    Newlines in the evidence become ``"; "`` so the note stays one line, and evidence
    longer than 300 characters is cut to 297 plus ``"..."``. Other line
    boundaries (VT, FF, NEL, LS, PS, ...) fold the same way, and remaining
    control characters become ``"?"``.
    """
    text = _to_text(evidence)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    one_line = text.translate(_SEEN_TABLE)
    if len(one_line) > 300:
        one_line = one_line[:297] + "..."
    return "SEEN: %s" % one_line


def _kind_of(note):
    """Return the kind string for a note, or None when unrecognised.

    A ``None`` or non-string note is coerced to text first so this helper never
    raises; recognition is based on the first whitespace-delimited token, which
    also covers tab-separated and extra-spaced lines. A leading UTF-8 BOM, as
    written by Windows editors, is ignored.
    """
    text = _to_text(note).strip().lstrip("\ufeff").strip()
    parts = text.split()
    first = parts[0] if parts else ""

    if first == "READY" or text.startswith("READY:"):
        return "READY"
    if first == "LANDED" or text.startswith("LANDED:"):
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
    original note, coerced to text first when it arrives as bytes or another
    non-string type.
    """
    note = _to_text(note)

    kind = _kind_of(note)
    branch = None
    sha = None

    if kind in ("READY", "LANDED"):
        parts = note.strip().lstrip("\ufeff").strip().split()
        # parts[0] is the kind token
        if len(parts) >= 2:
            branch = parts[1]
        if len(parts) >= 3:
            sha = parts[2]

    return {"kind": kind, "branch": branch, "sha": sha, "text": note}


def latest_ready(notes):
    """The ``parse`` of the newest READY note in a list of ``{"note": ...}``, or None.

    A single note (string, bytes or one dict) is accepted as a one-item list.
    Items that cannot be read, and an iterable that fails part-way through,
    stop the scan gracefully: the newest READY seen so far is returned (or
    ``None``) instead of raising.
    """
    if notes is None:
        return None
    if isinstance(notes, (str, bytes, bytearray, dict)):
        candidates = [notes]
    else:
        candidates = notes
    try:
        iterator = iter(candidates)
    except Exception:
        return None
    found = None
    while True:
        try:
            item = next(iterator)
        except StopIteration:
            break
        except Exception:
            break
        try:
            if isinstance(item, dict):
                raw = item.get("note")
                if raw is None:
                    raw = item.get("text")
            else:
                raw = item
            parsed = parse(raw)
        except Exception:
            continue
        if parsed["kind"] == "READY":
            found = parsed
    return found
